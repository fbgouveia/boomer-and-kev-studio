"""Montagem do mini-episódio de Natal (US$0): telas, enquadramento, legenda por palavra, trilha.
Uso: python assemble_episode.py <saida.mp4>   (na raiz do app; precisa numpy, scipy, pillow, ffmpeg)
Entrada: design/rig-v1/pilot/xmas_*.mp4 + .json (tempos de palavra do qc_speech.py).
ponytail: episódio fixo no SHOTS; vira dado quando houver o 2º episódio."""
import json, os, subprocess, sys, tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.ndimage import binary_opening, gaussian_filter

W, H, FPS = 1080, 1920, 24
P = Path("design/rig-v1/pilot")
rig = json.loads(Path("design/rig-v1/rig.json").read_text())
FONT = next(f for f in [os.path.expanduser("~/Library/Fonts/Montserrat-Black.ttf"),
                        "/System/Library/Fonts/Supplemental/Arial Black.ttf"] if os.path.exists(f))
# janela de corte (x, y, largura) no quadro 1080x1920
BOX = {"boomer": (95, 235, 890), "kev": (175, 330, 830)}
# clipe, texto da legenda ('|' = quebra; mesma contagem de palavras do QC), destaque, corte extra a partir da palavra n
SHOTS = [
    ("xmas_01_boomer", "Merry Christmas, legends! | It's boiling outside, | and Nan is roasting | a TURKEY!", {"TURKEY!"}, None),
    ("xmas_02_kev", "The oven is on. | The air con | is not.", {"not."}, None),
    ("xmas_03_boomer", "Mate, the pavlova | is sweating | more than I am!", {"pavlova"}, None),
    ("xmas_04_kev", "Uncle Gary | was in charge | of the ice.", {"ice."}, None),
    ("xmas_05_boomer", "Gary brought | PRAWNS, mate! | WARM prawns!", {"PRAWNS,", "WARM", "prawns!"}, 4),
]


def audio(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "24000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, "f4")


def onset(f):
    a = audio(f); n = 480
    r = np.sqrt((a[:len(a) // n * n].reshape(-1, n) ** 2).mean(1))
    return float(np.argmax(r > r.max() * 0.12)) * n / 24000


def lights(seed):
    """Tela de TV: luzes de Natal desfocadas, sem marca nem texto."""
    rng = np.random.default_rng(seed)
    im = Image.new("RGB", (W, H), (9, 24, 30)); d = ImageDraw.Draw(im)
    for _ in range(260):
        x, y, r = rng.integers(0, W), rng.integers(350, 1050), rng.integers(9, 26)
        c = [(255, 170, 60), (230, 60, 40), (60, 170, 90), (255, 215, 140)][rng.integers(4)]
        d.ellipse((x - r, y - r, x + r, y + r), fill=tuple(int(v * rng.uniform(.35, .9)) for v in c))
    return np.array(im.filter(ImageFilter.GaussianBlur(7))).astype("f4")


def quads(who):
    key = f"CAM_MCU_{'L' if who == 'boomer' else 'R'}_9x16"
    m = Image.new("L", (W, H)); d = ImageDraw.Draw(m)
    for s in rig["screens"]:
        c = s["per_camera"][key]
        if c["visible"]: d.polygon([tuple(p) for p in c["corners_px"]], fill=255)
    return np.array(m) > 0


def key_screens(fr, q, bg):
    y0, y1 = 420, 980
    a = fr[y0:y1].astype("f4"); qq = q[y0:y1]
    ref = np.median(a[qq], axis=0)
    c = qq & (np.abs(a - ref).max(2) < 26) & (np.ptp(a - ref, axis=2) < 14)
    c = binary_opening(c, iterations=3)
    m = gaussian_filter(c.astype("f4"), 1.0)[..., None]
    fr[y0:y1] = (a * (1 - m) + bg[y0:y1] * m).astype("u1")
    return fr


def caption(words, active):
    """words: [(texto, destaque)]; quebra em até 2 linhas, palavra ativa/destaque em laranja."""
    im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im); size = 88
    while True:
        f = ImageFont.truetype(FONT, size); sp = d.textlength(" ", font=f)
        ws = [d.textlength(w, font=f) for w, _ in words]
        if sum(ws) + sp * (len(ws) - 1) <= W * .86 or size < 50: break
        size -= 4
    x = (W - sum(ws) - sp * (len(ws) - 1)) / 2
    for i, ((w, k), l) in enumerate(zip(words, ws)):
        d.text((x, 1565), w, font=f, fill="#FF5F1F" if (k and i <= active) else "white", stroke_width=6, stroke_fill="black")
        x += l + sp
    return im


def render(job):
    i, clip, start, end, cues, who, zoomt, out = job
    q, bg = quads(who), lights(7 if who == "boomer" else 11)
    small = ImageFont.truetype(FONT, 26)
    label = Image.new("RGBA", (W, H))
    ImageDraw.Draw(label).text((54, 150), "AI-GENERATED CHARACTERS", font=small, fill=(255, 255, 255, 205), stroke_width=2, stroke_fill=(0, 0, 0, 160))
    rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(P / f"{clip}.mp4"), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    f0, f1, cache = round(start * FPS), round(end * FPS), {}
    for n in range(f1):
        b = rd.stdout.read(W * H * 3)
        if len(b) < W * H * 3: raise SystemExit(f"{clip}: acabou no quadro {n} de {f1}")
        if n < f0: continue
        t = n / FPS
        im = Image.fromarray(key_screens(np.frombuffer(b, "u1").reshape(H, W, 3).copy(), q, bg))
        x, y, w = BOX[who]
        if zoomt and t >= zoomt: x, y, w = x + 95, y + 95, w - 190
        h = w * H / W
        im = im.resize((W, H), Image.LANCZOS, box=(x, y, x + w, y + h))
        im.paste(label, mask=label)
        for ci, (cs, ce, ws, ts) in enumerate(cues):
            if cs <= t < ce:
                act = sum(t >= z for z in ts) - 1
                if (ci, act) not in cache: cache[ci, act] = caption(ws, act)
                im.paste(cache[ci, act], mask=cache[ci, act])
        wr.stdin.write(im.tobytes())
    rd.kill(); wr.stdin.close()
    if wr.wait(): raise SystemExit(f"{clip}: ffmpeg falhou")
    return (f1 - f0) / FPS


def main(out):
    tmp = Path(tempfile.mkdtemp()); jobs = []
    for i, (clip, text, keys, zoomw) in enumerate(SHOTS):
        qc = json.loads((P / f"{clip}.json").read_text())["words"]; groups = [g.split() for g in text.split('|')]; tw = sum(groups, [])
        assert len(tw) == len(qc), f"{clip}: legenda {len(tw)} palavras, QC {len(qc)}"
        on = onset(str(P / f"{clip}.mp4"))
        ts = [max(on, w["start"]) for w in qc]
        start, end = max(0, on - .12), min(5.0, qc[-1]["end"] + .3)
        cues, a = [], 0
        for g in groups:
            cues.append([ts[a], None, [(w.upper(), w in keys) for w in g], ts[a:a + len(g)]]); a += len(g)
        for c, nx in zip(cues, cues[1:] + [[end]]): c[1] = nx[0]
        who = clip.split("_")[-1]
        jobs.append((i, clip, start, end, cues, who, ts[zoomw] - .05 if zoomw else None, str(tmp / f"{i}.mp4")))
    # reação final muda do Kev: fim do clipe 4, já em silêncio
    jobs.append((5, "xmas_04_kev", 4.15, 5.0, [], "kev", 0.01, str(tmp / "5.mp4")))
    with ProcessPoolExecutor(4) as ex: durs = list(ex.map(render, jobs))
    starts = np.cumsum([0] + durs); total = starts[-1]
    lst = tmp / "l.txt"; lst.write_text("".join(f"file '{j[-1]}'\n" for j in jobs))
    A = Path("public/assets/audio"); inp, f = ["-f", "concat", "-safe", "0", "-i", str(lst)], []
    for k, j in enumerate(jobs):
        inp += ["-i", str(P / f"{j[1]}.mp4")]
        mute = ",volume=0" if k == 5 else ""
        f.append(f"[{k+1}:a]atrim={round(j[2]*FPS)/FPS}:{round(j[3]*FPS)/FPS},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,"
                 f"afade=t=in:d=0.02,afade=t=out:st={durs[k]-.04:.3f}:d=0.04{mute}[a{k}]")
    for n in ("Funny_Song", "Joke_Comedy_Drums", "Hilarious_Laugh"): inp += ["-i", str(A / f"{n}.mp3")]
    b = len(jobs) + 1
    f += ["".join(f"[a{k}]" for k in range(len(jobs))) + f"concat=n={len(jobs)}:v=0:a=1,asplit=2[voice][key]",
          # receita da rota pipeline/run (BK): trilha 0.22 com ducking, bateria e risada, -14 LUFS
          f"[{b}:a]atrim=duration={total:.3f},aresample=48000,volume=0.22[bed]",
          "[bed][key]sidechaincompress=threshold=0.025:ratio=10:attack=15:release=350[duck]",
          f"[{b+1}:a]atrim=duration=2.0,aresample=48000,volume=0.6,adelay={int((starts[5]-.12)*1000)}:all=1[drums]",
          f"[{b+2}:a]atrim=duration=1.3,aresample=48000,volume=0.3,afade=t=out:st=0.8:d=0.5,adelay={int((starts[2]-.35)*1000)}:all=1[laugh]",
          f"[voice][duck][drums][laugh]amix=inputs=4:duration=longest:normalize=0,atrim=duration={total:.3f},loudnorm=I=-14:LRA=7:TP=-2,aresample=48000[out]"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(f), "-map", "0:v", "-map", "[out]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
    print(f"ok {out} {total:.1f}s", [round(d, 2) for d in durs])


if __name__ == "__main__":
    main(sys.argv[1])
