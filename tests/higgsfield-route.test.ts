// Rota de render inteira com Higgsfield SIMULADO: nenhum pedido sai da máquina.
// Prova que cena paga é sempre baixada, mesmo quando outra cena não pode ser enviada.
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { existsSync, mkdtempSync, readFileSync, realpathSync, rmSync, symlinkSync } from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { after, before, beforeEach, describe, it } from 'node:test';

const API = 'https://api.higgsfield.ai';
const MODEL = 'kling-video/v3.0/pro/image-to-video';
const repo = process.cwd();
const realFetch = globalThis.fetch;
const savedEnv = { ...process.env };
let dir = '';
let clip: Buffer;
let POST: (req: Request) => Promise<Response>;

// Provedor falso: `outcome` decide o destino de cada cena pelo texto da fala.
let submitted: string[] = [];
let outcome: (scene: string) => 'ok' | 'reject' | 'nsfw' | 'unreachable' | 'lost' = () => 'ok';
const requests = new Map<string, string>();
const json = (body: unknown, status = 200) => new Response(JSON.stringify(body), { status, headers: { 'content-type': 'application/json' } });

const fakeFetch = (async (input: Parameters<typeof fetch>[0], init?: RequestInit) => {
    const url = String(input instanceof Request ? input.url : input);
    if (url.startsWith(`${API}/estimate/`)) return json({ type: 'estimate', usd: '0.70' });
    if (url === `${API}/files/generate-upload-url`) {
        return json({ upload_url: 'https://up.example/x', upload_headers: { 'Content-Type': 'image/jpeg' }, public_url: 'https://cdn.example/a.jpg' });
    }
    if (url === 'https://up.example/x') return new Response(null, { status: 200 });
    if (url === `${API}/${MODEL}`) {
        const scene = /SCENE-(\w+)/.exec(JSON.parse(String(init?.body)).prompt)![1];
        if (outcome(scene) === 'reject') return json({ detail: 'not_enough_credits' }, 403);
        submitted.push(scene);
        if (outcome(scene) === 'lost') return json({}, 502); // resultado do envio desconhecido
        const id = `req-${submitted.length}-${scene}`;
        requests.set(id, scene);
        return json({ request_id: id, status_url: `${API}/requests/${id}/status` });
    }
    const status = /\/requests\/(.+)\/status$/.exec(url);
    if (status) {
        const kind = outcome(requests.get(status[1])!);
        if (kind === 'unreachable') return json({}, 503);
        return kind === 'nsfw' ? json({ status: 'nsfw' }) : json({ status: 'completed', video: { url: `https://cdn.example/${status[1]}.mp4` } });
    }
    if (url.startsWith('https://cdn.example/')) return new Response(new Uint8Array(clip));
    throw new Error(`rede proibida no teste: ${url}`);
}) as typeof fetch;

const scene = (id: string, characterId: 'boomer' | 'kev') => ({
    id, characterId, text: `SCENE-${id} says hi mate`, shotType: characterId === 'boomer' ? 'BOOMER_MCU' : 'KEV_CU',
    action: 'talks', emotion: 'calm', durationEst: 5,
});

async function render(script: ReturnType<typeof scene>[], resumeJobId?: string) {
    const res = await POST(new Request('http://127.0.0.1/api/pipeline/run', {
        method: 'POST',
        headers: { 'content-type': 'application/json', 'idempotency-key': crypto.randomUUID() },
        body: JSON.stringify({ script, resumeJobId, approval: { confirmed: true, source: 'studio_ui', approvedAt: new Date().toISOString() } }),
    }));
    const body = await res.json();
    const jobId: string = body.jobId ?? body.id ?? resumeJobId;
    assert.ok(res.ok && jobId, `POST ${res.status}: ${JSON.stringify(body)}`);
    const file = path.join(dir, '.tmp', `job_${jobId}.json`);
    for (let i = 0; i < 600; i++) {
        const job = JSON.parse(readFileSync(file, 'utf8'));
        // O lease só é solto no finally do worker; um respiro evita retomar antes disso.
        if (job.status !== 'PROCESSING') { await new Promise((r) => setTimeout(r, 150)); return { jobId, job, log: job.logs.join('\n') as string }; }
        await new Promise((r) => setTimeout(r, 100));
    }
    throw new Error('job não terminou em 60 s');
}
const downloaded = (jobId: string, id: string) => existsSync(path.join(dir, '.tmp', `sync_${jobId}_${id}.mp4`));

describe('rota de render — Higgsfield simulado', () => {
    before(async () => {
        dir = realpathSync(mkdtempSync(path.join(os.tmpdir(), 'bk-route-')));
        symlinkSync(path.join(repo, 'public'), path.join(dir, 'public'));
        const mp4 = path.join(dir, 'clip.mp4');
        const ff = spawnSync('ffmpeg', ['-v', 'error', '-f', 'lavfi', '-i', 'color=c=gray:s=270x480:d=1:r=24', '-f', 'lavfi', '-i', 'sine=d=1', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', mp4]);
        assert.equal(ff.status, 0, String(ff.stderr));
        clip = readFileSync(mp4);
        process.chdir(dir);
        for (const key of ['REPLICATE_API_TOKEN', 'ELEVENLABS_API_KEY', 'NEXT_PUBLIC_SUPABASE_URL', 'SUPABASE_URL', 'NEXT_PUBLIC_SUPABASE_ANON_KEY', 'SUPABASE_SERVICE_ROLE_KEY']) delete process.env[key];
        Object.assign(process.env, { VIDEO_PROVIDER: 'higgsfield', HF_API_KEY: 'fake-key' });
        globalThis.fetch = fakeFetch;
        ({ POST } = await import('@/app/api/pipeline/run/route'));
    });
    beforeEach(() => {
        rmSync(path.join(dir, '.tmp'), { recursive: true, force: true });
        submitted = []; requests.clear(); outcome = () => 'ok';
        process.env.HIGGSFIELD_INITIAL_TEST_CAP_USD = '30';
    });
    after(() => {
        globalThis.fetch = realFetch;
        process.chdir(repo);
        process.env = savedEnv;
        rmSync(dir, { recursive: true, force: true });
    });

    it('episódio acima do teto não envia cena nenhuma (encadeada conta)', async () => {
        process.env.HIGGSFIELD_INITIAL_TEST_CAP_USD = '2';
        const { job, log } = await render([scene('a', 'boomer'), scene('b', 'kev'), scene('c', 'kev')]); // 2,10
        assert.notEqual(job.status, 'COMPLETED');
        assert.match(log, /BUDGET_EXCEEDED/);
        assert.deepEqual(submitted, []);
    });

    it('envio recusado no meio: para de enviar, baixa o que foi pago e a retomada completa sem repagar', async () => {
        const script = [scene('a', 'boomer'), scene('b', 'kev'), scene('c', 'boomer')];
        outcome = (s) => (s === 'b' ? 'reject' : 'ok');
        const first = await render(script);
        assert.notEqual(first.job.status, 'COMPLETED');
        assert.deepEqual(submitted, ['a']);
        assert.ok(downloaded(first.jobId, 'a'));

        outcome = () => 'ok';
        const second = await render(script, first.jobId);
        assert.equal(second.job.status, 'COMPLETED', second.log);
        assert.deepEqual(submitted, ['a', 'b', 'c']);
    });

    it('cena reprovada (nsfw) não impede baixar as outras; retomada conta a cena reprovada no orçamento', async () => {
        const script = [scene('a', 'boomer'), scene('b', 'kev'), scene('c', 'boomer')];
        outcome = (s) => (s === 'a' ? 'nsfw' : 'ok');
        const first = await render(script);
        assert.deepEqual(submitted, ['a', 'b', 'c']);
        assert.ok(downloaded(first.jobId, 'b') && downloaded(first.jobId, 'c'));

        process.env.HIGGSFIELD_INITIAL_TEST_CAP_USD = '2'; // 1,40 já cobrado + 0,70 > 2
        const second = await render(script, first.jobId);
        assert.match(second.log, /BUDGET_EXCEEDED/);
        assert.equal(submitted.length, 3, 'nada novo enviado');

        // Com verba de novo, a cena reprovada volta com tentativa nova (não fica presa).
        outcome = () => 'ok';
        process.env.HIGGSFIELD_INITIAL_TEST_CAP_USD = '30';
        const third = await render(script, first.jobId);
        assert.equal(third.job.status, 'COMPLETED', third.log);
        assert.deepEqual(submitted, ['a', 'b', 'c', 'a']);
    });

    it('retomada sem verba ainda baixa a cena paga que ficou pendente', async () => {
        const script = [scene('a', 'boomer'), scene('b', 'kev'), scene('c', 'kev')];
        // 'a' some da rede no download; 'b' é recusada antes de gerar.
        outcome = (s) => (s === 'b' ? 'reject' : 'ok');
        const goodClip = clip;
        globalThis.fetch = (async (input, init) => String(input).endsWith('.mp4') ? new Response(null, { status: 500 }) : fakeFetch(input, init)) as typeof fetch;
        const first = await render(script);
        assert.ok(!downloaded(first.jobId, 'a'));
        globalThis.fetch = fakeFetch; clip = goodClip;

        outcome = () => 'ok';
        process.env.HIGGSFIELD_INITIAL_TEST_CAP_USD = '1'; // 0,70 cobrado; faltam 1,40
        const second = await render(script, first.jobId);
        assert.match(second.log, /BUDGET_EXCEEDED/);
        assert.ok(downloaded(first.jobId, 'a'), 'cena paga recolhida');
        assert.deepEqual(submitted, ['a']);

        process.env.HIGGSFIELD_INITIAL_TEST_CAP_USD = '30';
        const third = await render(script, first.jobId);
        assert.equal(third.job.status, 'COMPLETED', third.log);
        assert.deepEqual(submitted, ['a', 'b', 'c']);
    });

    it('falha no meio do download: a cena encadeada seguinte não é enviada', async () => {
        outcome = (s) => (s === 'a' ? 'nsfw' : 'ok');
        const { jobId, log } = await render([scene('a', 'boomer'), scene('b', 'kev'), scene('c', 'kev')]);
        assert.deepEqual(submitted, ['a', 'b']);
        assert.ok(downloaded(jobId, 'b'));
        assert.match(log, /CRITICAL_PIPELINE_ERROR em video_poll: .*nsfw/, 'erro e etapa originais no estado final');
    });

    it('status inacessível na retomada: nada é enviado nem reenviado, o resto é baixado e depois completa', async () => {
        const script = [scene('a', 'boomer'), scene('b', 'kev'), scene('c', 'boomer'), scene('d', 'kev')];
        outcome = (s) => (s === 'c' ? 'lost' : 'ok');
        globalThis.fetch = (async (input, init) => String(input).endsWith('.mp4') ? new Response(null, { status: 500 }) : fakeFetch(input, init)) as typeof fetch;
        const first = await render(script);
        assert.deepEqual(submitted, ['a', 'b', 'c']);
        globalThis.fetch = fakeFetch;

        outcome = (s) => (s === 'a' ? 'unreachable' : 'ok');
        const second = await render(script, first.jobId);
        assert.deepEqual(submitted, ['a', 'b', 'c'], 'nenhum envio durante a suspensão');
        assert.ok(downloaded(first.jobId, 'b'));
        assert.match(second.log, /CRITICAL_PIPELINE_ERROR em video_generation: PROVIDER_UNKNOWN/);
        assert.equal(second.log.match(/Cabe no teto/g)?.length, 1, 'pré-voo só no 1º run (o log acumula)');

        outcome = (s) => (s === 'c' ? 'lost' : 'ok'); // reenvio também falha: 'a' ainda é baixada
        const third = await render(script, first.jobId);
        assert.ok(downloaded(first.jobId, 'a'));
        assert.match(third.log, /CRITICAL_PIPELINE_ERROR em video_generation: .*resubmit falhou.*SUBMISSION_UNKNOWN/);

        outcome = () => 'ok';
        const fourth = await render(script, first.jobId);
        assert.equal(fourth.job.status, 'COMPLETED', fourth.log);
        assert.deepEqual(submitted, ['a', 'b', 'c', 'c', 'c', 'd'], "'c' só com a MESMA chave; ninguém pago duas vezes");
    });
});
