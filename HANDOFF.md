## ▶ 25/12/2026 (tarde) — STUDIO RENDERIZA PELA HIGGSFIELD, teto US$5 (Claude Opus 5.6)

- **Atualizações:** o app lê o preço `type=description` (passo 3 dos 50). O episódio inteiro é cotado antes do 1º envio; a 1ª falha suspende
  novos envios, mas o que já foi pago é baixado. Revisão independente final **93/100** (68 → 85 → 93). 244/244, tsc, eslint e `next build` OK.
  `.env.local`: `VIDEO_PROVIDER=higgsfield`, `HIGGSFIELD_INITIAL_TEST_CAP_USD=5`. **Nenhum render pago ainda por esta rota** (só provedor simulado,
  `tests/higgsfield-route.test.ts`). Layout intocado. Voltar ao Replicate: apagar `VIDEO_PROVIDER` e reiniciar.
- **Roteiro do supermercado APROVADO por Felipe (25/12)**, com reuso das imagens do Natal. Storyboard pronto em `public/assets/storyboard/supermercado_2026-12-25/storyboard.jpg`,
  **aguardando aprovação antes do render**. Falas intactas; gestos/planos ajustados às imagens no JSON do roteiro (já com `characterReference`).
- **Achado antes do render:** `getDetailedPrompt` põe "HUGE SPONSOR LOGO" e latas com marca nas cenas 4 e 5 de QUALQUER roteiro (só faz sentido no formato de 8 cenas), e
  "satirical SPONSORS led screens" em todas. Corrigir (com OK) antes de renderizar este episódio.
- **Pendências do Felipe:** (1) Gemini: "Set up prepay" na conta de faturamento **"N8N Youtube"** (é a do projeto "Boomer and Kev"; a recarga não caiu nela);
  (2) aprovar o storyboard do supermercado; (3) OK para tirar o patrocinador falso do prompt;
  (4) 6 cenas de 5 s = US$4,329, acima do teto diário se for em 25/12; (5) autorizar mudança do texto "US$3–6" na aprovação (`page.tsx:908`).
- **Atenção:** o teto de US$5 é **acumulado**, não por episódio (depois de um episódio sobram ~US$0,67); não soma o ledger do piloto. Não apagar `.tmp/`
  (teto + retomada). Se um render falhar, retomar **sem recarregar a página** (o ID do job só vive na memória dela).
- **Só no Mac, sem cópia no GitHub** (repo é PÚBLICO; episódio não publicado e trilhas sem licença conferida): `04_Delivery/episodes/`, clipes e pedidos de
  `design/rig-v1/pilot/`, roteiro e storyboard do supermercado. Estão no `.gitignore`. Decidir um backup privado.
- **Próximo passo:** com o OK de Felipe ao storyboard → tirar o patrocinador do prompt em roteiros sem bloco de anúncio + teste → conferir teto e cotação →
  render das 6 cenas no Studio (9:16, `kling_native`), acompanhando cena a cena → QC de fala → Felipe assiste. Nada é publicado sem OK.
- **Dívidas conhecidas (baixas):** erro ao preparar cena/voz na retomada pula o download naquela rodada (a próxima recupera); `failureStage` pode dizer `mux`
  quando a falha foi no polling da cena seguinte; cena com status permanentemente ilegível exige ajuste manual.

## ▶ 25/12/2026 — 1º MINI-EPISÓDIO MONTADO (Claude Opus 5.6): Natal, 22 s, US$4,33

**Arquivo:** `04_Delivery/episodes/BK_XMAS_2026-12-25_v1.mp4` (1080×1920, 24 fps, -14,5 LUFS). **Não publicado; aguarda Felipe ver/ouvir.**

- **Atualizações:** API Higgsfield tem saldo (6 clipes Kling 3.0 Pro 5 s com som, US$0,7215 cada pelo ledger do piloto;
  acumulado **US$4,329 de US$10**; teto diário US$5 praticamente usado em 25/12). Passos 8, 9 e 13 dos 50 feitos; 6 e 7 feitos com
  recorte gratuito (rembg local) em vez do Gemini. `tools/pilot/pilot.ts` lê a taxa pelo `sound` enviado (o preço de 24/11,
  0,0962/s, é o de som **desligado**; com som é 0,1443/s ⇒ 60 s ≈ US$8,66). Novos: `tools/pilot/compose_keyframe.py` (imagem-chave US$0) e
  `tools/pilot/assemble_episode.py` (telas, corte, legenda por palavra, trilha; ~30 s). UI do Studio intocada. 230/230, tsc OK.
- **Pendências:** (1) Felipe ouvir "pavlova" e "prawns" (o transcritor escreveu "pavalova"/"prongs") e aprovar vozes/look; (2) Gemini segue sem
  crédito pré-pago; (3) passo 3: o app ainda não lê `type=description` (só o piloto lê); (4) passo 5: conferir a fatura Higgsfield (US$4,33 é cotação/ledger,
  não fatura); (5) antes de publicar: permissão comercial do Kling e licença das 3 trilhas de `public/assets/audio`; (6) texto na luva do Boomer e
  franja laranja na orelha direita do Kev vêm da imagem-base; (7) commit do código: só com "salvar".
- **Descobertas:** Kling 3.0 aceita o recorte colado sobre a placa 3D e mantém cenário e câmera parados; gesto acima do peito deforma o tronco
  (clipe `boomer_mcu_b`) ⇒ prompt "arms never raised above the chest"; falas de 7 a 13 palavras cabem em 5 s; telas cinza dão para trocar na montagem pelos
  cantos do `rig.json`; no MCU vertical as TVs saem cortadas (patrocinador não fica legível: usar plano aberto ou inserto de TV).
- **Refazer:** recorte com `rembg` (u2net) de `master_*.png` → `compose_keyframe.py` → `pilot.ts video` → `qc_speech.py` (JSON ao lado do clipe) → `assemble_episode.py`.

## ▶ PRÓXIMA SESSÃO — 50 PASSOS PARA A PERFEIÇÃO (Felipe pediu em 24/11, noite)

Estado ao parar (24/11 ~22h30): piloto pago autorizado **até US$10**, gasto real **US$0**
(4 chamadas recusadas antes de gerar: Gemini sem crédito pré-pago; API Higgsfield
`not_enough_credits` — conta da API é separada dos 44,93 créditos do plugin). Felipe ficou de
recarregar ~US$5 em cada (`ai.studio/projects` e `open.higgsfield.ai`). Retomar no passo 1.
Script do piloto: `tools/pilot/pilot.ts` (teto US$10 somando `design/rig-v1/pilot/spend.jsonl` +
ledger `.tmp/pilot-ledger`). Estúdio 3D: `design/rig-v1/` (README). Visão e diagnóstico:
`docs/programa/REVISAO_COMPLETA_2026-11-24.md` + `docs/programa/pesquisa/`.
**Preço oficial Higgsfield 24/11 (USD/s):** Kling 3.0 Pro 1080p 0,0962 (60 s ≈ US$5,77);
Seedance 2.5 480p 0,1177 / 720p 0,2647 / 1080p 0,6518. O `/estimate` agora devolve
`type=description` (texto), não `usd` — o app bloqueia; o piloto lê o texto de forma estrita.

**Fase A — Fechar e proteger o que existe**
1. Felipe confirma as recargas (Gemini ~US$5, API Higgsfield ~US$5); conferir saldo antes/depois.
2. ~~"Salvar"~~ ✅ feito em 24/11: commit `16aec5b` na branch `restore-engine` (push OK). Fora do commit, de propósito: `graphify-out/`, `supabase/.temp/`, `public/latest_episode.mp4`, `public/assets/generated/*.jpg` (preexistentes) e placas/composições do rig (regeneráveis, no `.gitignore`).
3. Ensinar o app a ler o preço `type=description` (taxa USD/s por resolução, estrito, arredonda para cima) + testes + revisão independente — código de dinheiro.
4. Resolução de saída explícita no payload (1080p) para o preço lido bater com o cobrado.
5. Conferir na fatura Higgsfield/Gemini o custo real do 1º clipe vs reserva.

**Fase B — Piloto pago (até US$10)**
6. Imagem-chave Boomer (MCU 9:16) via Gemini com placa vazia + master; comparar com o recorte gratuito.
7. Imagem-chave Kev (MCU 9:16) idem.
8. Clipe Kling 3.0 1080p 5 s do Boomer com fala (câmera travada).
9. Clipe Kling do Kev.
10. Mesma cena do Boomer no Seedance 720p (comparação de identidade/boca/custo).
11. Medir deriva do fundo e das TVs quadro a quadro (as telas ficam nos cantos do rig.json?).
12. Encaixar "Your sponsor here" nos clipes com os cantos fixos; se derivar, homografia.
13. Montar um mini-episódio de 2 planos + reação e mostrar ao Felipe com custo real por segundo.

**Fase C — DNA de câmera e cenário definitivos**
14. Felipe aprova o look do estúdio 3D (cores, espuma, bancada, luz, TVs, logo).
15. Refinar o cenário: bancada menor no quadro, espuma em cunha, luz 5600K real, sem estourar.
16. Rig final pela pesquisa: aberto + médio e close de cada um + reação + inserto de TV; sem sobre-o-ombro; contra-plongée opcional.
17. 9:16 nativo para todos os planos; plano a dois vertical (empilhado/"dirty single") aprovado.
18. Gravar no `rig.json`: lado de cada um, direção do olhar, cantos das TVs, focal, regra dos 180°.
19. Impressão digital (hash) das placas aprovadas; render recusa placa diferente.
20. Tirar do código os 6 nomes de plano "de mentira" e os movimentos de câmera sem efeito; o plano vem do rig.
21. Corrigir o encadeamento: troca de plano do mesmo personagem usa a placa nova, não o último quadro.

**Fase D — Identidade dos personagens e voz**
22. Imagens-base limpas (sem QANTAS/VEGEMITE/GUMTREE/OUTBACK/AUSSIE/Apple, texto da luva) aprovadas por Felipe.
23. Testar Kling 3.0 Elements tipo "Animal" (2-4 imagens por personagem) para consistência.
24. Folha de modelo (model sheet) de cada personagem: frente, ¾, perfil, expressões, mãos/luvas.
25. Identity Lock gravado no projeto (não no navegador) e bloqueando o render.
26. Felipe escuta os pilotos de voz e escolhe a referência de cada um.
27. Voz exclusiva (Voice Design ou clone ElevenLabs) para Boomer e Kev; confirmar plano/permissão da chave (`user_read`).
28. Teste de repetibilidade de voz (mesmas frases várias vezes) e decisão: voz fixa vs nativa do Kling.
29. Fazer a fala nascer na geração do vídeo (lipsync pós não suporta animais — doc Sync).

**Fase E — Patrocínio e conformidade**
30. Etapa de composição do patrocinador no render (cantos do rig + máscara), peça padrão "Your sponsor here".
31. Ficha do patrocinador (nome, logo, frase, alegações permitidas/proibidas, categoria).
32. Remover do prompt o "HUGE SPONSOR LOGO" e o conflito com o negativo.
33. Rótulo "Gerado por IA" sempre e "#ad / parceria paga" quando patrocinado (UK/EUA; verificar AU).
34. Relatório de entrega ao anunciante: segundos de marca na tela, recortes, timestamps.
35. Filtro de segurança de marca nas pautas (tragédia, eleição, apostas, álcool, saúde, menores).
36. Conformidade antes do render e bloqueando risco ALTO; laudo salvo com o episódio.
37. Pedir por escrito a liberação de uso comercial (Kling via Higgsfield, Seedance, ElevenLabs) — Kling proíbe sem permissão.

**Fase F — Episódio diário e publicação**
38. Roteiro com gramática de corte da pesquisa (reação logo após a piada, aberto no gancho e no fechamento, 2,5-4 s por plano).
39. Legendas sincronizadas por palavra (hoje são distribuídas linearmente).
40. Variar a estrutura entre episódios (YouTube pune conteúdo em massa por template).
41. Título, legenda do post, hashtags e capa por episódio.
42. Publicar os 10 primeiros episódios (BK-10) como rascunho no Postiz, com rótulo de IA.
43. Medir visualizações, conclusão e retenção por episódio (BK-22) — sem número inventado.
44. Custo real por episódio aprovado no painel.

**Fase G — Motor viral**
45. Pauta por velocidade (últimas horas), agrupando por história, não só nº de veículos em 7 dias.
46. Ligar sinais de TikTok/YouTube/Instagram (chave do Radar YouTube; fontes do last30days).
47. Ciclo de aprendizado: desempenho real volta para a escolha da pauta e do gancho.

**Fase H — Comercial e white label**
48. Pacote comercial: nome do programa, empresa, tabela, categorias proibidas, reel de 30-45 s, contrato.
49. ShowProfile + CameraRig + tom em dados (sem `boomer|kev`, Austrália e bordões fixos no código).
50. Multi-cliente (login, orçamento, storage e chaves por cliente/BYOK) e revisão jurídica de revenda e autoria dos personagens.

## ▶ 24/11/2026 (tarde) — sessão Claude Opus 5.5: P0/P1, tela roteiro+storyboard, revisão completa

- **Pesquisa profunda na web (24/11, 4 frentes, com fontes):** `docs/programa/pesquisa/` — conclusões
  na seção 9 da revisão. Mudanças-chave: rig = aberto + singles (sem sobre-o-ombro), 9:16 nativo,
  cenário 3D próprio (pacotes NoAI proibidos), Kling 3.0 Elements (tipo Animal) como candidato,
  voz fixa ElevenLabs, Sync lipsync não suporta animais, **Kling proíbe uso comercial sem permissão
  escrita** (Higgsfield não restringe), YouTube pune conteúdo em massa por template.
- **Leia primeiro:** `docs/programa/REVISAO_COMPLETA_2026-11-24.md` (visão do Felipe: estúdio
  profissional multicâmera, personagens/cenário idênticos para sempre, receita = patrocínio nas TVs,
  white label depois; diagnóstico de câmera, patrocínio, viral, white label; fases e decisões).
- **Feito (sem commit — Felipe não pediu "salvar"):** P0 Higgsfield (95/100 após 4 rodadas) e P1
  aplicado (render segue Replicate); tela DIRECTOR com roteiro + storyboard na mesma tela, aprovada
  por Felipe com a condição "todas as funções funcionando" — revisão independente 95/100 PASS
  (E2E mockado 1440/390, todas as funções antigas OK). Quadro aprovado vira `characterReference`
  (imagem inicial do Kling); editar personagem/plano/ação/emoção ou gerar outro roteiro invalida o
  quadro. 230/230, tsc, build OK; lint = 13 antigos.
- **Gasto da sessão:** sentinela rodada 2× (chamadas reais Gemini + ElevenLabs, centavos). Nenhum
  vídeo/imagem gerado.
- **Pendências desta sessão (decisão do Felipe):** orçamento diário (US$5 não cobre 1 min em Kling:
  ~US$8-11 extrapolado de US$0,714/5 s); piloto de preço real Kling 3.0 vs Seedance (Seedance
  = 35 créditos/5 s vs 10 do Kling, sem preço em USD na API; saldo plugin 44,93 créditos);
  ângulos do rig v1; voz fixa vs nativa; cenário IA vs 3D; nome comercial/entidade.
- **Descobertas:** imagens-base com marcas reais e geometria de cenário divergente entre as 3;
  só 3 placas reais para 6 nomes de plano; movimentos de câmera da UI sem efeito; 9:16 sem
  plano a dois; encadeamento ignora troca de plano; Escape não fecha o cinema (preexistente);
  botão de render não aparece abaixo de `lg` (preexistente); `DraftingTable` modal sem uso
  (lógica no hook `useDrafting`); Gemini 3 Pro Image = US$0,134/imagem (página oficial 24/11).
- **Ferramentas que funcionaram:** Open Design local (agente Claude Code, Sonnet) para mockup;
  Playwright com `channel:'chrome'` para conferência; voz `fgss-voice-local` só falando (Felipe
  dita pelo Wispr Flow).

## ▶ 24/11/2026 — DIRETRIZ DO DONO (vinda da sessão FGSS): 1 episódio por dia, qualidade máxima

- **Ritmo:** 1 episódio **todo dia**, sobre os trends do dia (entrou na pauta das 5:30 do Felipe como meta diária).
- **Exigência:** maior qualidade possível — produção e **consistência** de personagem (Boomer expansivo, Kev contido).
- **Teto de crédito Higgsfield:** **US$5 por dia** (decisão do dono, 24/11). Referência de preço publicado (não cotação autenticada): Restyle ≈ US$0,318/s em 480p, US$0,681/s em 720p, US$1,632/s em 1080p; o episódio local atual tem 12,3 s.
- **Caminho sugerido:** base do episódio no render local (grátis) e IA paga onde dá ganho visível; medir custo real por episódio aprovado; entregar como rascunho no Postiz da FGSS com rótulo de IA.

## ▶ FICHA DE EVOLUÇÃO — Fábrica de Conteúdo Sempre Ligada (24/11/2026)

> Pedido do Felipe (24/11): máquinas de criação sempre ligadas, principalmente UGC; cada projeto indica seus próximos passos de atualização e absorve o conhecimento de SFX/UGC/motion. Documento-mãe: `Felipe Portfolio/docs/social/FABRICA_CONTEUDO_SEMPRE_LIGADA_2026-11-24.md`. Este bloco é a ficha deste projeto; atualizar a cada sessão.

- **Papel na fábrica:** motor de UGC/personagem **contínuo** da FGSS — gera lote semanal de vídeos curtos 9:16 para Instagram/Reels e Shorts.
- **Estado (24/11):** Studio com render próprio; integração Higgsfield/Genjutsu por API (`HF_API_KEY`, teto inicial US$30) estudada em 08/11; biblioteca Higgsfield baixada (138 modelos, 80 receitas). Candidato anterior reprovado; nada em produção contínua ainda.
- **Próximas atualizações (em ordem):**
  1. Definir o **lote semanal** (ex.: 5 vídeos/semana) e o roteiro-modelo por formato (gancho 3 s, mecanismo, CTA), puxando ideias da fila de insights da FGSS.
  2. Aplicar a ordem já proposta do Genjutsu (Object Swap → Motion Transfer → Restyle) num lote-piloto de 3 vídeos, com custo medido por vídeo.
  3. Padronizar trilha e SFX com licença registrada e mixagem a -14 LUFS (padrão DarkChannels).
  4. Entregar o lote toda segunda na fila de aprovação (Postiz como rascunho) com rótulo de IA.
  5. Registrar cada aprovação/reprovação com motivo (skill Veredito) para melhorar o próximo lote.
- **Conhecimento a importar:** `APRENDIZADOS.json` do UGC comercial (A004 fala+boca no mesmo job, A006 EN-first, A007 sala travada), regras NLE e SFX do DarkChannels, modelos de motion da FGSS (HyperFrames) para endcards/CTA.
- **Conhecimento a exportar (para a biblioteca compartilhada no CÉREBRO):** receitas Higgsfield/Genjutsu que funcionaram, custo real por vídeo, padrões de personagem que retêm.
- **Dependências e travas:** conta Higgsfield compartilhada com DarkChannels (conferir saldo antes de cada lote); aprovação do Felipe em lote; distribuição via Postiz da FGSS.
- **Regras da fábrica:** estoque aprovado ≥ 10 dias úteis na fila do Postiz; avatar/voz de IA sempre rotulados, nunca como cliente real; música/SFX só com licença registrada; teto de crédito por semana e saldo conferido antes de cada lote; nenhum número ou cliente inventado.

<!-- CONTINUIDADE_ATUAL_INICIO -->
# Boomer & Kev — continuidade única

Atualizado em **08/11/2026** (fechamento detalhado de continuidade solicitado por Felipe). Este bloco é a fonte operacional atual.
Detalhes e estados anteriores foram preservados no histórico abaixo do marcador.
Documentos de direção artística não substituem esta continuidade.

## Continuidade Higgsfield e Genjutsu — fechamento de 08/11/2026

Este registro consolida **atualizações, pendências e descobertas** por pedido de
Felipe, para a próxima sessão. “Randolph” foi entendido no contexto como handoff.
Os estados abaixo substituem as anotações intermediárias desta etapa.

### Atualizações e decisões já tomadas

- **Objetivo:** adquirir conhecimento do Higgsfield/Genjutsu e aplicar o que melhorar
  a qualidade de Boomer & Kev, com integração direta no render existente do Studio.
  Felipe escolheu **API direta** e **até US$30 no total para os primeiros testes**.
  Não perguntar novamente plugin versus API nem orçamento. O pedido de registro
  desta mensagem é documental; não reabre o candidato reprovado nem autoriza deploy.
- **Chave já configurada e autenticada:** `HF_API_KEY` em `.env.local` do aplicativo,
  somente no servidor, arquivo ignorado pelo Git e modo 600. A chave completa do
  clipboard foi gravada por autorização do Felipe e corrigida após detectar um
  caractere extra na colagem. Consultas de estimativa responderam **HTTP 200**.
  Não pedir nova chave, imprimir `.env.local`, copiar a credencial para o chat,
  documentação, logs, patch ou worktree. Saldo disponível da API não foi confirmado.
- **Biblioteca baixada:** `docs/higgsfield/library/2026-11-08/`, manifesto com hashes;
  138 modelos (60 de vídeo), 80 receitas completas e 824 entradas de galerias:
  Marketing 649, Viral 87, Genjutsu 35, Styles 20 e Soul 33. Pacote
  `docs/higgsfield/higgsfield-library-2026-11-08.zip`, 13 arquivos, integridade
  conferida. São metadados/instruções; não são pesos de modelos nem vídeos-demo,
  e não se presume cobertura de todo catálogo privado ou de todas as superfícies.
- **Estudo aplicado concluído:** `docs/higgsfield/GENJUTSU.md`, com fontes oficiais,
  contratos REST, limites, custos publicados e proposta de comparação. Evidências
  do plugin em `docs/higgsfield/research/2026-11-08-genjutsu.json`. Ordem proposta:
  Object Swap para correção pontual → Motion Transfer para biblioteca própria de
  atuação → Restyle para especiais com direção artística aprovada.
- **Integração ainda NÃO entregue:** GLM pago construiu candidato isolado; Gemini
  3.8 fez revisão independente e encontrou sete achados materiais, incluindo um
  crítico. Codex confirmou os mecanismos nos arquivos e reproduziu duas falhas.
  O candidato ficou **BLOQUEADO**, sem incorporação no aplicativo, sem ativar
  `VIDEO_PROVIDER=higgsfield`, sem geração de vídeo nem consumo do orçamento de
  render nesta etapa. O orçamento US$30 é para testes Higgsfield; custos das
  chamadas dos modelos de desenvolvimento não foram medidos aqui.
- **Provas registradas:** base do app com 131/131 unitários e TypeScript aprovados
  na revisão desta sessão; candidato com 212/212 unitários simulados reportados
  por builder/verifier e TypeScript aprovado pelo builder. Esses testes não
  cobrem as falhas financeiras encontradas e não comprovam render real.
  Lint global preexistente segue com 9 erros/4 avisos. Nenhum build/E2E completo,
  prova audiovisual Genjutsu, deploy ou publicação foi concluído nesta etapa.
- **Estado preservado:** raiz Git/app em `BOOMER AND KEV/boomer-and-kev-studio`,
  branch `restore-engine`, base observada `c6b7ca8f99b330746b4a52b6505db8c72996fa9e`.
  O backend de pipeline da raiz foi comparado ao HEAD e estava idêntico.
  Preservar mudanças preexistentes em `design/LOG.md`, `DNAPanel.tsx`,
  `IdentityLock.tsx`, áudios de referência, JPGs gerados, vídeo local, grafo e
  `supabase/.temp/`. O layout permanece congelado.

### P0 — fechamento de 24/11/2026 (Claude Opus 5.5; sem gasto, sem rede paga)

- **Patch final:** `architecture/higgsfield-review-20261108/candidate-P0-fixed-20261124.patch`
  (199.933 bytes, SHA256 `28b823b28dcc32ece80391f2f2f4f24325d4693b0a7e8244c97d4f5fdffe06bd`),
  sobre a base `c6b7ca8`; `git apply --check` OK; sem segredo (só `HF_API_KEY=` vazio no
  `.env.example`). Substitui o `candidate-BLOCKED.patch` (preservado como histórico).
  **Não aplicado** ao app; `VIDEO_PROVIDER` segue sem higgsfield. Aplicar = P1.
- **Correções:** ledger com lock de diretório (`mkdir`) em toda mutação; admissão
  (soma + teto + criação) numa só seção crítica; lock abandonado bloqueia com erro e
  nunca libera verba; leitura estrita (inteiro seguro positivo, estado enumerado,
  sha256, motivo de liberação, arquivo = chave) e qualquer corrupção bloqueia e zera
  o saldo livre; teto do ambiente só reduz (≤ US$30); só o modelo
  `kling-video/v3.0/pro/image-to-video` (também em retomada); dinheiro arredonda para
  cima (string e número); RELEASED nunca apagado; 4xx no reenvio após POST incerto
  **mantém** reserva e chave; chave RELEASED na retomada → nova tentativa (lançamento
  pula tentativas liberadas, qualquer payload, até 20).
- **Provas:** 230/230 unitários (várias rodadas) e `tsc` limpo na worktree. Os testes
  novos falham 17 vezes no candidato antigo (reprodução). 3 testes antigos foram
  reescritos porque exigiam os comportamentos errados (soma com a própria reserva,
  poda de 7 dias, teto 30,50).
- **Revisão independente:** Sonnet (verifier sem raciocínio do builder; desvio do
  papel Gemini 3.8 Flash do roteiro de 08/11, assumido por ser código de dinheiro feito
  pelo Opus). Rodadas: 82 FAIL → 86 FAIL → 88 FAIL → **95 PASS**, sem crítico/maior.
  Todos os achados das rodadas foram de recuperabilidade (cena travada), nenhum de
  cobrança dupla ou estouro do teto.
- **Limites conhecidos (conservadores, aceitos):** ledger é por máquina (`cwd/.tmp`);
  lock abandonado exige remoção manual de `.tmp/budget.lock`; reserva órfã com payload
  diferente (falha de gravação entre reserva e POST) segura verba até limpeza manual;
  `LedgerLockError`/`RESERVE_CONFLICT` aparecem na rota como falha genérica de job.
- **Worktree temporária:** scratchpad da sessão (`bk-hf-p0`); pode sumir. Fonte durável
  é o patch acima.

### Pendências prioritárias para a retomada

| Ordem | Trabalho pendente | Critério de saída |
|---|---|---|
| ~~P0~~ ✅ 24/11 | Corrigido e aprovado em revisão independente (ver "P0 — fechamento de 24/11" abaixo). Patch **não aplicado** ao app | — |
| ~~P1~~ ✅ 24/11 (sem commit) | `candidate-P0-fixed-20261124.patch` aplicado na árvore do app (`restore-engine`), sem conflito com DNAPanel/IdentityLock/LOG/HANDOFF. 230/230 unitários, `tsc` limpo, lint sem problema novo (mesmos 13 antigos, nenhum nos arquivos do patch), `next build` OK, `test-idempotency-standalone` e `test-security-standalone` OK (provedores desligados). UI intocada. `.env.local` **sem** `VIDEO_PROVIDER`/`HIGGSFIELD_*` ⇒ render segue no Replicate; ledger `.tmp/budget_*` vazio. Ativar Higgsfield = decisão do Felipe + cotação | — |
| P2 | Preparar comparação Genjutsu curta, preferindo Object Swap da corrente de Boomer | Fonte e master preservadas; cotação real do modo escolhido; comparar correção, rosto, corpo, luvas, cenário, áudio e boca |
| P3 | Construir biblioteca própria de atuação com Motion Transfer | Primeiro um personagem; Boomer expansivo, Kev contido; medir repetibilidade e custo por resultado aprovado |
| P4 | Avaliar complementos apenas quando necessários | Cinema Studio/Elements para referências; Intone como hipótese para voz; upscale/deflicker após identidade aprovada; Restyle para especiais |

O teto já autorizado de US$30 continua válido; não comprar saldo nem aumentar o
limite automaticamente. Pesquisa de presets não equivale a geração aprovada em
qualquer preset. Confirmar mídia/objetivo e cotação antes de cada envio pago, sem
transformar o estudo em execução automática de todos os modelos. Aprovação de
identidade audiovisual, novas telas e publicação continuam separadas.

### Bloqueio técnico: o que precisa ser corrigido

Relatório completo: `architecture/higgsfield-review-20261108/gemini-review.md`.
Reconciliação e remediação do Codex: `architecture/higgsfield-review-20261108/REMEDIATION.md`.
Recibo e hashes: `architecture/higgsfield-review-20261108/receipt.json`.

1. **Replay após POST desconhecido:** um 401/409/422 na repetição não prova que
   o primeiro POST não foi aceito. A implementação libera a reserva indevidamente
   e pode deixar o job preso em `RESERVE_CONFLICT`. Manter reserva, payload e a
   MESMA chave até reconciliação. Não seguir a alternativa genérica do resumo do
   verifier de limpar o registro/incrementar tentativa sem confirmação terminal.
2. **Admissão da reserva:** a criação antes da soma permite outra chamada adotar
   reserva ainda não validada. Codex reproduziu US$29 + US$2, retorno `existing`
   e soma US$31 com teto US$30. Proteger criação/admissão/adoção como uma operação.
3. **Transições concorrentes:** renomear JSON atomicamente não protege a operação
   ler/modificar/gravar. `releaseCost` pode sobrescrever `CHARGED`. Proteger as
   transições entre processos e tratar morte do processo sem liberar verba por
   suposição. Um lock abandonado não autoriza retomada paga automaticamente.
4. **Corrupção semântica:** quantia negativa foi ignorada como zero na reprodução.
   Exigir inteiro seguro positivo, estados enumerados e hash válido. Registro
   inválido ou falha de leitura deve bloquear novas reservas, não criar saldo.
5. **Limite efetivo:** configuração aceita mais de US$30 (inclusive teste com
   `30.50`). Nesta fase o ambiente pode reduzir o teto, nunca aumentá-lo.
6. **Modelo suportado:** o payload é específico de
   `kling-video/v3.0/pro/image-to-video`; regex genérica aceita outros modelos.
   Restringir ao contrato implementado, sem fallback silencioso para outro pago.
7. **Refinamentos adicionais do Codex:** reservar frações monetárias arredondando
   para cima; preservar histórico de idempotência, sem apagar registros liberados
   após sete dias. Não confundir reserva estimada com custo faturado já conferido.

O Gauntlet canônico (`CÉREBRO/FGSS brain/instrucoes_de_funcionamento/GAUNTLET_LOOP.md`)
exige parar ao surgir achado crítico. Avaliador retornou `action=block`,
`stop_reason=critical_finding`, rodada 1. Não houve lapidação final de um candidato
aceito. Contrato `20261108T124030469321-d85b10`: `verify` saiu **1**, veredito `fail`,
critério faltante `requested_result_verified`. Não declarar integração pronta nem
reiniciar rodadas silenciosamente para contornar esse resultado. Uma retomada
expressa de correção deve preservar esse registro e seguir o roteamento vigente.

### Descobertas reutilizáveis

- **API e plugin têm contas/valores distintos.** O plugin mostrou 37,43 créditos
  no plano Starter na consulta da sessão; isso é observação datada, não saldo
  atual garantido nem saldo da REST. Créditos do plugin não se convertem aqui
  em dólares. Consultas MCP: Kling 5 s/720p = 10 créditos; Seedance = 35 créditos;
  Intone sem áudio retornou 422, sem cotação. Nenhuma dessas consultas gerou vídeo.
- **REST autenticada:** base `https://api.higgsfield.ai`, header
  `Authorization: Key <HF_API_KEY completa>`. Kling 3.0 Pro image-to-video cotou
  `type=estimate`, `usd=0.714` para 5 s, `sound=on`, `cfg_scale=0.5`,
  `multi_shots=false`, com URL ilustrativa de entrada. Não comprova saldo,
  mídia pronta nem preço fixo do episódio. Seedance retornou HTTP 200 com
  descrição de preço, sem `usd`; nesse caso bloquear geração, sem adivinhar valor.
- **Submissão recuperável:** preparar payload real, cotar, reservar e persistir
  payload/chave antes do POST; gravar `request_id/status_url` imediatamente.
  Ambiguidade conserva a reserva. Credencial só vai à origem HTTPS oficial;
  uploads de bytes e downloads de mídia não recebem a autorização da API.
- **Genjutsu tem contratos diferentes por modo e superfície:** Motion Transfer
  reconstrói a cena a partir do movimento; Object Swap mira uma alteração local;
  Restyle muda o tratamento visual. REST Motion/Object aceitam 1–8 referências,
  fonte mínima 4 s, acima de 30 s usa os primeiros 30. Não transportar os limites
  maiores de imagens do site para a API. IDs de modelos MCP não são caminhos REST.
- **Namespace:** usar `higgsfield/genjutsu/...`; `higgsfiled/...` aparece como
  legado em exemplo. Restyle precisa de UUID do catálogo atual de presets, aceita
  0–5 referências, fonte até 200 MiB, preserva áudio, mas FPS/duração podem variar.
  Light Motion Transfer usa os primeiros 15 s e tem contrato/custo próprios.
- **Restyle, planejamento aproximado:** US$0,318/0,681/1,632 por segundo de fonte
  em 480p/720p/1080p; duração arredondada para cima em segundos inteiros. 5 s/720p
  ≈ US$3,405; fonte local de 12,3 s conta 13 s, ≈ US$8,853 em 720p ou US$21,216
  em 1080p. Não são cotações autenticadas nem preços de Object Swap/Motion/Lite.
- **Prova visual local:** `public/latest_episode.mp4` mede 12,3 s, 1080×1920,
  com vídeo e áudio. Quadros mostram corrente dourada em Boomer; a master
  `public/assets/master_boomer.png` e a ficha atual não têm corrente. Kev aparece
  com folha/microfone. Áudio não foi reavaliado. O clipe é candidato a comparação,
  não master homologada. Nenhuma edição visual foi aplicada ao original.
- **Ordem proposta de processamento:** roteiro/áudio aprovados → clipe-base →
  Genjutsu quando indicado → QC de identidade/atuação/áudio → montagem → legendas
  e gráficos finais. Não esperar que Genjutsu corrija timbre, fala ou legendas.
  Intone e lipsync de animais continuam sem prova no nosso elenco.
- **Browser:** MCP listou abas, mas comandos de página falharam nas duas conexões
  com `Cannot read properties of undefined (reading 'timeoutMs')`. Extensão e
  host passaram nas verificações; causa interna não determinada. Não repetir
  reinstalação como correção comprovada. Playwright direto, explicitamente pedido
  por Felipe, funcionou usando Chrome instalado (`channel: 'chrome'`) e perfil
  próprio da tarefa; abriu login Higgsfield com HTTP 200. Não comprovou login.
  A chave local permite seguir pela API sem depender desse login do navegador.
- **Grafo:** original de 31.165 nós preservado após atualização incremental recusar
  redução do corpus para 1.576. Mapa focado por AST em `.tmp/higgsfield-code-map/`
  tem 336 nós/736 arestas em 47 arquivos. Não usar `--force` para apagar o original.

### Retomada detalhada: arquivos, sequência e provas

**Leia primeiro:** este bloco, `docs/higgsfield/README.md`,
`docs/higgsfield/GENJUTSU.md`, `architecture/higgsfield-api.md` e o diretório de
revisão indicado acima. O guia de correções não substitui a continuidade atual.

**Candidato preservado:** worktree detached em
`/private/tmp/bk-higgsfield-integration-20261108`, base `c6b7ca8`.
Como `/private/tmp` pode ser limpo, foi preservado no projeto o arquivo
`architecture/higgsfield-review-20261108/candidate-BLOCKED.patch` (178.268 bytes,
SHA256 `44ee5055577f47a184c7ede8fdf5f6f2d9327cc02aa7f93aee5a62f268086907`).
O patch cobre 17 arquivos de código/configuração-exemplo/testes, sem `.env.local`
nem credenciais reais. Não contém a arquitetura, que está no caminho próprio.
`git apply --check` passou na base local; **o patch não foi aplicado**. Preservação
não equivale a aprovação. Se a worktree sumir, restaurar esse patch somente em
outra worktree isolada da base indicada, nunca direto no aplicativo em uso.
O recibo registra SHA256 dos 18 arquivos revistos, incluindo a arquitetura da
worktree, e o hash agregado `bafc49b88d6f38afe423a1af27eac75595363fe7594682f13eb4fd055bafc9d7`.

**Sequência para uma retomada de correção autorizada:**

1. Revalidar Git/arquivos preexistentes e disponibilidade da worktree/patch; não
   copiar `.env.local`. Ler leis/roteador atuais e manter o candidato anterior
   marcado reprovado. A persistência do orçamento em disco foi pensada para a
   instância local; não assumir durabilidade/globalidade em múltiplas máquinas.
2. Usar os papéis canônicos já designados: GLM 5.3 Flash pago como executor,
   Gemini 3.8 Flash como verifier independente e Codex como arquiteto/lapidação.
   Modelo executor `openrouter/z-ai/glm-5.3-flash`, sem `:free` ou fallback.
   Contextos provedor/runtime foram verificados em 1.048.576 na sessão; revalidar
   o mínimo exigido antes de novo despacho. O verifier recebe tarefa/diff/critérios,
   sem raciocínio do builder. Não presumir gate artístico do Gestor já aprovado.
3. Reproduzir e corrigir os pontos P0 com transporte simulado: admissão/adoção
   concorrente; morte entre persistência e validação; charge versus release;
   registro negativo/fracionário/estado desconhecido; replay incerto seguido de
   401/409/422 e posterior sucesso mantendo a mesma chave. Preço ilegível deve
   impedir POST e falha de gravação crítica também. Não executar rede paga em teste.
4. Validar regressão do fluxo Replicate/hash legado e todos os caminhos HF:
   launch comum, última imagem de cena encadeada, polling, falha/retomada e GET
   após reinício. Verificar limite cumulativo US$30 entre jobs/processos/reinícios,
   modelo permitido, URLs e ausência de segredos. Após nova revisão independente,
   a LLM principal precisa lapidar de fato e validar/hashar a versão final.
5. Só incorporar e ativar configuração após passar os gates. Rodar unitários,
   TypeScript e checks proporcionais; `node --import tsx --test tests/*.test.ts`
   evita a falha de IPC do CLI tsx no sandbox. Não atribuir os erros antigos do
   lint ao patch. Se mudar código após revisão, devolver a versão final ao verifier.
6. Depois, preparar um trecho curto para o teste Object Swap proposto; cotar
   especificamente esse modo e essas mídias, conferir saldo e saldo do teto,
   preservar original e registrar custo por tentativa/resultado aprovado. A prova
   de remoção da corrente ainda NÃO existe. Não aumentar gastos só para usar toda
   a verba. Sem deploy/publicação ou mudança de layout por inferência.

Logs temporários: `/tmp/bk-higgsfield-builder.jsonl`,
`/tmp/bk-higgsfield-verifier.jsonl`, `/tmp/bk-hf-baseline-unit.log`.
Playwright: `/private/tmp/bk-playwright-diagnostic.cjs`, perfil
`/private/tmp/bk-api-playwright-profile-20261108`; handles de processos/abas desta
conversa são temporários, não prometer sua disponibilidade na próxima sessão.
Relatórios duráveis ficam no projeto; não depender desses logs para reconstruir
os achados. Nenhum segredo do clipboard deve ser recuperado ou exibido.

**Fechamento documental:** continuidade salva localmente, link `HANDOFF.md` da raiz
preservado e histórico abaixo do marcador intacto. Sem commit/push neste pedido:
Felipe pediu registro de continuidade; a política do Orquestrador reserva esses
comandos ao CEO ou a uma ordem explícita. Nenhum novo teste de core foi executado
para esta edição documental. Integridade do patch, dez caminhos locais, link da
raiz, histórico e alterações preexistentes foram conferidos sem divergência.
A governança canônica é validada no encerramento; falha impede declarar conclusão.

### Sincronização cross-projeto FGSS — 22/11/2026 (memória apenas; sem código, layout ou gasto)

> **Origem:** ponte de inteligência entre subprojetos (`Felipe Portfolio/docs/social/CROSS_PROJECT_MEDIA_INTELLIGENCE_2026-11-22.md`). **Preservados intactos:** layout congelado do Studio, bloqueio do candidato Higgsfield/Genjutsu (`P0`–`P4`), teto US$30 e todos os arquivos locais.

- **Novos ativos do hub `Felipe Portfolio` reaproveitáveis após destravar P0–P4:**
  - **Catálogo `16 Bibliotecas de Motion` (`Felipe Portfolio/tools/video-studio/bibliotecas-de-motion/`) + `hyperframes@0.8.206` (validado no M5 em `PROJETO DARKCHANNELS` a 0 crédito):** ideal para compor telas das TVs de sponsor, lower-thirds, carrosséis e peças `9:16` com tipografia controlada por código (zero dependência de texto gerado por IA).
  - **Skill `Veredito (ar-board)` (`Felipe Portfolio/.agent/skills/veredito/`):** painel local 1 por 1 (`A/R/M/S/C`) para revisar roteiros, legendas e variações de cena sem perder o motivo de cada rejeição.
  - **`React Viral` (`Felipe Portfolio/tools/video-studio/react-viral/`):** referência local de busca YouTube + composição vertical `9:16` útil para o Radar YouTube assim que a `YOUTUBE_API_KEY` for criada.
  - **Postiz Agent (`@postiz/mcp-agent`) + `postiz.fgss.io`:** distribuição multi-rede (YouTube Shorts, IG Reels, Stories/Carrosséis) quando `BK-10` for autorizado pelo Felipe.
- **Inteligência exportada deste projeto para o ecossistema FGSS:**
  - Catálogo Higgsfield/Genjutsu (`docs/higgsfield/library/2026-11-08/` + `GENJUTSU.md`: 138 modelos, 80 receitas, 824 galerias, REST `https://api.higgsfield.ai`) e padrão de orçamento/idempotência documentados no hub central.
  - **Trava jurídica aplicada na vitrine FGSS:** clipes locais antigos (`latest_episode.mp4`, `final_c05a674c...`) ficaram **BLOQUEADOS para publicação pública no Instagram da FGSS** até eliminação das marcas reais nos masters (`Gumtree`, `Outback`, `Aussie`, `Qantas`, `Vegemite`) e remoção da corrente dourada em Boomer (Object Swap `P2`).

## Revisão local — 08/11/2026 (Codex)

Esta seção atualiza os estados de 27–29/10 abaixo. Não houve alteração de código,
layout ou mídias, geração paga, publicação, commit ou push nesta revisão.

- **Prova atual:** 131/131 testes unitários passaram; TypeScript passou com
  `tsc --noEmit --incremental false`. `npm run lint` continua falhando: **9 erros e
  4 avisos**, em `.agent/skills/`, `tests/trends-region.test.ts` e
  `tools/free-episode.mjs`. Governança canônica: exit 0. A primeira tentativa dos
  unitários recebeu `listen EPERM` no sandbox; repetição autorizada fora dele passou.
  Build, navegador, E2E, APIs externas, produção, banco e n8n não foram revalidados.
- **Identity Lock já existe no Studio:** o `design/LOG.md` local registra aprovação
  de Felipe em 29/10 e implementação na ENGINE DNA. `DNAPanel.tsx` e o log estão
  modificados; `IdentityLock.tsx` e `public/assets/voice-ref/` não estão rastreados.
  A aprovação do desenho não comprova aprovação dos eixos de identidade; decisões
  do navegador não foram consultadas nesta revisão.
- **Pendência funcional confirmada:** o Identity Lock só grava decisões em
  `BK_IDENTITY_LOCK` no navegador. Nem `renderProject` nem a API de pipeline
  consultam essas decisões. A promessa da tela de impedir render final sem todos
  os eixos aprovados ainda não é implementada. Aprovação de ocasião também não
  configura o figurino enviado ao pipeline.
- **Radar YouTube:** `YOUTUBE_API_KEY` ausente ou vazia em `.env.local`; nenhum
  valor de credencial foi exibido. Configuração fora desse arquivo não foi verificada.
- **Engine parcialmente entregue:** commit `ebcb3cd` já contém as correções de
  corte seco, câmera travada, ficha original e figurino ignorado do brainstorm;
  portanto o rótulo antigo “não commitado” não descreve mais essas correções.
  Ainda falta validar o resultado audiovisual num novo render autorizado.
- **Continuam confirmados no código:** sponsor obrigatório nos geradores e por
  índice no pipeline; TVs recebem texto de geração; custo calculado pela duração
  do roteiro (`totalDuration * 0.14`); progresso fixo em 10/25/40/85/100; seis campos
  sem efeito ainda na Production; regiões fora de AU/US/BR/GB caem em AU;
  legendas dividem o tempo do clipe sem alinhamento com a fala real; roteiro em
  memória, sem persistência para F5. A mesa de criação usa `/api/ai/brainstorm`.
- **Próxima sequência:** homologar identidade e masters sem marcas reais, incluindo
  referências nativas 9:16; concluir as correções de qualidade/custo/roteiro;
  definir custo e autorizar o piloto; confirmar contas e autorizar publicação.
  Radar segue em paralelo após a chave. BK-31 permanece sem revalidação externa;
  BK-17 continua adiado. Preservar todos os arquivos preexistentes e revisar o
  conjunto de código/mídias fora de commit antes de incorporá-lo.

## Comece aqui

**Prioridade do Felipe: consolidar a identidade audiovisual antes de publicar.**
Em 27/10 ele definiu o programa multiformato e autorizou começar a preparação
da bíblia e do painel de revisão ("O que a gente está esperando?").

0. **PENDÊNCIA IMEDIATA (Felipe, 29/10): criar a chave da API do YouTube** para o
   Radar YouTube (plano aprovado; ver tabela de pendências). ~5 min, grátis, sem cartão:
   1. https://console.cloud.google.com/projectcreate → projeto novo `boomer-kev-radar`
      (novo para fugir do bloqueio de cobrança do projeto atual).
   2. https://console.cloud.google.com/apis/library/youtube.googleapis.com → conferir
      projeto no topo → **Ativar**.
   3. https://console.cloud.google.com/apis/credentials → **+ Criar credenciais → Chave de API**.
   4. **Editar chave → Restringir chave → YouTube Data API v3 → Salvar.**
   5. Adicionar `YOUTUBE_API_KEY=<chave>` ao fim do `.env.local` do Studio
      (`! open -e ".../boomer-and-kev-studio/.env.local"`). Nunca colar a chave no chat.
   Depois dizer "chave pronta": a IA testa sem exibir a chave e pesquisa 20–30 canais
   candidatos nos 4 nichos para Felipe aprovar.
1. Na ENGINE DNA do Studio, usar o Identity Lock existente para conferir elenco,
   ouvir referências e registrar escolhas; o painel avulso é só rascunho de conteúdo.
2. Aprovar/corrigir figurino original candidato, vozes, pacotes de ocasião e storyboard.
3. Com o briefing artístico fechado, definir custo e autorizar o piloto pago (BK-07).
4. Confirmar contas e autorizar a primeira publicação (BK-10); medir audiência.
5. BK-31 continua aberto: corrigir alertas Telegram no n8n quando autorizado.

## LAYOUT CONGELADO — Felipe, 29/10/2026

Nenhuma LLM altera o layout do Studio sem ordem explícita (regra também em `AGENTS.md`).
Raiz apurada: sessão Claude Code `543a1001` (27/10, ~22:03 local) inseriu o bloco
"STORYBOARD 9:16 · N/4 APROVADOS" e os cartões "Quadro-chave" (Aprovar/Refazer/Gerar)
em `src/app/page.tsx`, via scripts Python no Bash, após um "sim" genérico. A proposta
falava em "a visão E-Konte ganha as imagens"; não apresentou mudança de tela nem passou
pelo Open Design/Chairman. Ficou sem commit. `DraftingTable.tsx` mudou só lógica.
**Painel "Bíblia Audiovisual 0.1" também é fora da plataforma e Felipe nunca o pediu
assim:** criado por sessão **Codex** de 27/10 (16:08 local, rollout `01a17bf9`) após
"O que a gente está esperando?", como página avulsa no Open Design. Felipe pedia
consistência de personagens/vozes/storyboard **dentro do Studio**. Não abrir esse painel
como entrega; usar só como rascunho de conteúdo. Integrar ao Studio exige design no
Open Design + aprovação do Felipe (layout congelado).
Nenhuma sessão Codex/Gemini tocou no storyboard. **Revertido em 29/10 por ordem do Felipe:**
`page.tsx` voltou ao commit; só a correção de figurino (onAssemble ignora o figurino
do brainstorm) foi reaplicada. tsc OK, 131/131 unitários, home 200. Sobra sem uso:
`src/lib/storyboard.ts`, `tests/storyboard.test.ts` e o campo `keyframes` em `types`.

## Direção confirmada por Felipe em 27/10

- Entregas **16:9 e 9:16**, incluindo YouTube. Distribuição em TikTok,
  Instagram Reels e YouTube Shorts ainda em estudo; duração e cadência abertas.
- Instagram também deve ser estudado para Stories, carrosséis, apresentação
  do elenco e relacionamento com audiência/patrocinadores.
- Personagens e vozes reconhecíveis entre cenas, episódios e formatos.
  Figurino original predominante; jogos, Natal e Halloween permitem variações
  planejadas e consistentes ao longo de cada episódio.
- **Mesmo estúdio**, com mudanças localizadas de decoração e adereços.
  Preservar bancada, arquitetura, posições e identidade.
- TVs de sponsor são permanentes. Sem parceiro: "Sponsor"/"Seu sponsor aqui"
  ou equivalente em inglês. Com parceiro: marca/mensagem aprovadas.
- **Todo bloco deve respeitar a personalidade de Boomer e Kev**, incluindo
  pauta, humor, sponsor e ocasiões. Critério: isso é algo que diriam/fariam?
  “Agregador de blocos” é a função editorial entendida; não presumir módulo técnico.
- O contraste de atuação permanece: Boomer expansivo/físico; Kev seco/contido.
  Figurino variável não autoriza mudança involuntária de rosto, anatomia ou voz.

## Entregas locais desta sessão

- `docs/programa/BIBLIA_AUDIOVISUAL.md`: versão 0.1 para aprovação, com fichas,
  ocasiões, protocolo vocal, roteiro/storyboard candidato de 7 cenas e fontes
  oficiais para o estudo inicial de distribuição. Não é o episódio 1 aprovado.
- `docs/programa/REVISAO_FGSS.json`: Gestor de Motion Design aprovou o gate
  **documental** `design_review`. Não equivale a homologação estética/vocal,
  render aprovado ou prontidão de produção. Preflight do gestor: 28 testes OK.
- `docs/programa/VERIFICACAO_PAINEL.md`: evidências de navegador, exportação e limites.
- Painel criado no **Open Design / Local Codex**, com referências reais,
  players, troca de ocasião, storyboard 16:9/9:16 e decisões por eixo.
  Projeto: `boomer-kev-biblia-audiovisual-20261027`.
  Run concluída: `a1c25158-14b8-47c0-bf1a-d7b495371fd8`.
  Studio: http://127.0.0.1:49476/projects/boomer-kev-biblia-audiovisual-20261027/conversations/d0c73501-59b1-4e31-ab37-673dc0d16e83/files/index.html
  Prévia: http://127.0.0.1:49439/api/projects/boomer-kev-biblia-audiovisual-20261027/raw/index.html
  Links valem para esta sessão do Open Design; após reinício, atualizar com get_run.
- Ajuste posterior via Open Design: incorporados os três trechos existentes de
  Kev e corrigida a referência ausente; README atualizado. Não iniciar duplicata.
- Chrome: conferido em 1440px e 390px, sem overflow horizontal do documento;
  imagens e 7 mídias carregadas sem erro; ocasião/formato e decisão testados.
  Todos os eixos devolvidos a **Sem decisão**. JSON de teste baixado em Downloads.
  Não houve nova avaliação auditiva de timbre ou homologação de sincronismo.
- Bíblia/painel permanecem candidatos. Não houve nova mídia paga, publicação
  ou alteração do core. Felipe solicitou **salvar tudo**, incluindo commit/push.
- `docs/programa/painel-fonte/`: fonte do painel versionada, caminhos locais
  adaptados e ASSETS.json com hashes. Mídias preservadas nos locais originais.

## Estado técnico verificado em 27/10

- Git: `restore-engine`, HEAD `b26b0db` antes desta sessão; preservados
  `graphify-out/`, `public/latest_episode.mp4` e `supabase/.temp/` não rastreados.
- **124/124 unitários passaram**. TypeScript passou após iniciar dev e regenerar
  cache de tipos de rotas arquivadas. **Lint: 9 erros/4 avisos**, ainda aberto.
  Achados em `.agent/skills/`, `tests/trends-region.test.ts`, `tools/free-episode.mjs`.
  Build e E2E completos não repetidos nesta sessão.
- Leituras de Anthropic/Gemini/Replicate/Supabase OK. ElevenLabs LIMITED na
  consulta de assinatura por escopo; geração de fala não testada.
- Banco: **15 episódios** (11 assembled, 3 failed, 1 draft), **0 marcados
  publicados**, **0 contas sociais**; não verifica publicações manuais externas.
  Anon continua vendo 0 episódios. `pipeline_jobs`/`scene_jobs`: 404 (BK-17 adiado).
- Produção: home 401 sem auth/200 com auth; Library 200 com auth.
  Última sentinela registrada: GREEN em 26/10 UTC (24 e 25/10 também GREEN).
  `/api/cron/agent`: 404, divergindo do antigo registro 501.
- Produção manual pelo Studio; orquestrador n8n estava inativo desde 19/07,
  conforme revisão de 12/10. Estado do workflow não revalidado nesta sessão.
- Voz da conversa: Kokoro iniciado em `127.0.0.1:8880`; ferramenta confirmou
  reprodução com `pm_alex`. Dev do Studio iniciado em `127.0.0.1:3000`.

## Pendências atuais

| ID | Trabalho/decisão | Dependência |
|---|---|---|
| Higgsfield/Genjutsu (08/11) | Estudo e biblioteca entregues; integração reprovada em isolamento, sem ativação/gasto. Seguir P0–P4 e a retomada detalhada no início deste bloco | Correção de orçamento/recuperação, nova revisão independente e prova visual; manter US$30 acumulados |
| Teste de estresse 27/10 | Autorizado até US$15. Ep. 9:16 (4 cenas, 39,4 s) COMPLETED: job `c05a674c`, Supabase público. Ep. 16:9 COMPLETED: job `89de9a8b` (39,4 s). Gasto estimado ~US$11,20 (8 clipes de 10 s com áudio; conferir fatura). No 16:9, TVs do Kev mostram QANTAS e VEGEMITE (marcas reais, vindas de `master_kev.png`); gravata-borboleta do Kev repetiu nos 2 formatos; recarregar a página perde o roteiro montado. Achados: Kev ganha gravata-borboleta e corte com texto embaralhado na cena 2; legenda fora de sincronia; barra presa em 40%; radar com regiões fora de AU/US/BR/GB cai em AU; botão Start usa Gemini sem travas; estimativa de custo abaixo do real. Voz: Felipe precisa ouvir | Ver item 8 do plano |
| Engine 27/10–29/10 | Correções de corte seco, câmera travada e figurino original já commitadas em `ebcb3cd`; storyboard visual foi revertido em 29/10 (ver seção de layout). Não tratar helpers/testes de storyboard como integração ativa. Falas curtas e regra de sentado ainda sem nova prova audiovisual | Próximo render precisa de autorização; reconferir estimativa antes do gasto |
| Identity Lock v1 (29/10; conferido 08/11) | Implementado localmente na ENGINE DNA; aprovação do desenho registrada no `design/LOG.md`. Código, log e áudios ainda fora de commit. Decisões ficam no navegador; não há bloqueio de render ligado aos eixos | Homologação de identidade por Felipe; concluir ligação funcional e revisar arquivos antes de incorporar |
| Radar YouTube (aprovado 29/10) | Relatório semanal "receita de formato": 4 nichos (animação/mascotes, duplas de comédia, notícias com humor, animais em shorts); Claude propõe canais, Felipe aprova; Gemini analisa só top 5/semana via link (sem download; preço conferido antes); manual primeiro; não copiar, não baixar, não mexer no Studio, todo número com fonte+data. Nunca existiu antes (Radar = 4 refs estáticas). Etapa 1: Felipe cria `YOUTUBE_API_KEY` em projeto Google novo | Chave do Felipe |
| Correções engine | Plano em `docs/programa/PLANO_CORRECOES_20261027.md` parcialmente atendido: ficha original e travas de câmera/corte no código; faltam sponsor opcional, campos mortos, custo, progresso, persistência, sincronia e pauta conforme revisão de 08/11 acima | Mudanças visuais continuam sob layout congelado; sem novo render nesta revisão |
| Identidade | Aprovar referência original, voz, ocasiões e continuidade multiformato na ENGINE DNA; masters sem marcas reais e nativas 9:16 ainda pendentes | Felipe; repetibilidade exige prova adicional |
| BK-07 | Escolher roteiro e autorizar primeiro piloto/render pago | Briefing artístico, custo definido |
| BK-10 | Confirmar contas e autorizar publicação | Entrega aprovada |
| BK-31 | Corrigir Telegram n8n: HTML + escape nos 2 nós | Workflow compartilhado; não alterado nesta sessão |
| QA local | Corrigir escopo e achados do lint | 9 erros/4 avisos observados |
| BK-17 | Migração e worker durável em pipeline_jobs/scene_jobs; orçamento/reserva | **Adiado por Felipe em 12/10** até haver volume |
| BK-19 | ShowProfile e 2 elencos adicionais homologados | Depois da identidade do programa; arte via Open Design/Gestor |
| BK-20 | Credenciais/endpoint/quotas GLM-5.3-Flash | Sem adaptador/benchmark antes disso |
| BK-21 | SaaS/white label, tenants, quotas e cobrança | Após validação de audiência |
| BK-22 | Custo por aprovado, falhas, latência e retenção | Publicação; BK-17 para operação em volume |
| BK-26b | Pautas→roteiro automático | Cadência e local de revisão a definir |
| BK-09 | POC opcional de lipsync animal | Autorização específica |
| BK-11/12/13 | Produto, marca/interface e operação | Histórico, sem execução automática |
| Offer Radar | Coletor nº 4 do Arquiteto, em_pesquisa | Último da fila externa |

Restam as decisões da entrevista: meta 90 dias, receita, horas/semana, público,
contas, origem das pautas, episódio 1, orçamento e titularidade; a decisão de
plataformas avançou com YouTube e estudo das redes verticais. Contagem antiga
de 10 perguntas não foi revalidada após as novas definições.

## Descobertas que afetam a próxima etapa

- **29/10 — Design tem fonte única:** `design/README.md` + `design/LOG.md` no Studio; regra
  também em `LEIS_FGSS.md` (lida por todas as LLMs) e no `AGENTS.md` da raiz. O Codex do
  Open Design roda na pasta do OD e **não lê** o AGENTS.md do projeto — por isso a regra
  precisou ir para a lei central. Conferir projetos OD sem linha no LOG a cada sessão.
- **29/10 — Masters com marcas reais nos dois personagens:** Boomer mostra Gumtree, Outback
  e Aussie; Kev mostra Qantas e Vegemite. Risco jurídico em todo vídeo.
- **29/10 — Studio local sem login:** `STUDIO_AUTH_USER= STUDIO_AUTH_PASSWORD= npx next dev
  -H 127.0.0.1 -p 3000` (o proxy libera fora de produção sem credenciais). `npm run dev`
  normal volta a pedir login; produção não muda.
- **29/10 — Rastreador de canais YouTube nunca existiu** em nenhum log (Claude/Codex/Gemini/
  claude-mem); Studio Labs/trend-hunter arquivados em 12/10 eram simulados.

- **Estado atualizado em 08/11:** a ficha atual de Boomer já exige torso sem camisa
  e sem corrente, coerente com a master conferida. O conflito antigo de cadastro
  não continua aberto nesse formato; a corrente apareceu no clipe local e a
  fidelidade da geração à referência ainda precisa de prova.
- Há gesto de dois dedos descrito para luvas sem dedos; ajustar direção após aprovação.
- Fala nativa usa descrição australiana genérica, sem vincular voiceStyle/voiceId
  por personagem. Fallback TTS pode mudar timbre; som audível não prova identidade.
- `PILOTO-KEV.mp3` citado nas notas não existe; existem os trechos `-c1/-c2/-c3`.
- Roteiro exige WIDE, mas certos planos viram solo no vertical. Sponsor falado
  e produtos são inseridos por índice de cena; separar isso das TVs permanentes.
- Banco já tem render_jobs legada: BK-17 usa **pipeline_jobs** para evitar colisão.
- Marcas reais dos masters não são patrocínios confirmados. Texto/logo final
  deve ser composto com controle; não depender de letras geradas.

## Como retomar e verificar

Raiz com espaço: `Developer/PROJETO Boomer and Kev/`. Git/app em
`BOOMER AND KEV/boomer-and-kev-studio`. O HANDOFF da raiz é link: preservar.
Remote `fbgouveia/boomer-and-kev-studio`. Nunca iniciar outro app na raiz.

Leis: `CÉREBRO/LEIS_FGSS.md` e roteador do FGSS Brain.
Diagnóstico sem gasto: `npm run check:connections`.
Verificação de implementação: `npx tsc --noEmit`, `npm run test:unit`, build,
verify/security/idempotency standalone e test:deploy conforme escopo.
BK-06/18/27/29/30 e correções de 12/10 estão no histórico; não reabrir sem evidência.
Detalhes de antigas descobertas e comandos de rollback ficam no histórico.

## Prompt para a próxima sessão

> Retome pelo bloco atual deste HANDOFF e pela seção “Retomada detalhada:
> arquivos, sequência e provas”. A prioridade é concluir com segurança a API
> Higgsfield e aplicar o estudo Genjutsu ao Boomer & Kev. API direta e US$30
> acumulados já foram escolhidos; a chave já autenticou. A integração ainda está
> bloqueada por revisão crítica e não foi ativada. Preserve layout, mídias e
> alterações preexistentes. Use os relatórios e o patch BLOQUEADO para retomar
> uma correção autorizada em isolamento; não reaplique o candidato reprovado ao
> aplicativo. Primeiro valide orçamento/recuperação e obtenha revisão final;
> depois prepare teste curto de Object Swap com cotação própria. Não repita a
> configuração de chave, a entrevista de orçamento nem o diagnóstico de browser
> sem novo indício. Registre resultados reais e não declare geração/qualidade
> audiovisual comprovada sem assistir e comparar a saída.

O prompt de 27/10 abaixo do marcador é histórico; consultá-lo somente para uma
questão pontual que a continuidade atual não resolva.
<!-- CONTINUIDADE_ATUAL_FIM -->

<a id="sessao-20261027-retomada"></a>
## Sessão de 27/10/2026: revisão, direção audiovisual e salvamento

Este registro preserva o trabalho da sessão. A lista operacional vigente está
no bloco inicial. As propostas artísticas continuam sujeitas à aprovação de Felipe.

### Intenção e decisões confirmadas

Felipe pediu ativação do FGSS e da voz, revisão do projeto e pendências.
Em seguida esclareceu a prioridade: consistência de personagens e vozes,
acabamento profissional e preparação do cenário para patrocinadores.

As correções de escopo foram incorporadas:

- O programa terá versões horizontais 16:9 e verticais 9:16 e incluirá YouTube.
  TikTok, Instagram Reels e YouTube Shorts precisam de estudo, sem plataforma
  vencedora, duração ou cadência presumidas.
- Instagram também deve ser pensado como espaço de relacionamento: Stories,
  carrosséis, apresentação dos personagens, pautas e contato com patrocinadores.
- O figurino original será predominante; jogos, Natal e Halloween permitem
  roupas e acessórios escolhidos para aquele episódio.
- O cenário é sempre o mesmo estúdio, com decoração e adereços localizados.
  Não reconstruir sua arquitetura a cada data comemorativa.
- TVs de sponsor permanecem. Sem parceiro, usar brincadeiras como Sponsor,
  Seu sponsor aqui ou equivalente em inglês; com parceiro, aplicar marca aprovada.
- Todo bloco deve passar pela personalidade de Boomer e Kev. Pauta, roteiro,
  sponsor, humor, ocasião, atuação e montagem devem parecer parte do programa.
  Boomer traz convicção e energia física; Kev traz pausa, observação e resposta seca.
  A personalidade permite emoções e variações coerentes; não obriga a repetir
  a mesma piada nem a humilhar sempre o mesmo personagem.
- O termo “agregador de blocos” foi tratado como função editorial. A busca não
  identificou componente com esse nome literal. A interface tem Global Signal
  Aggregator para pautas em DirectorTerminal e um contador BLOCKS para cenas.
  O termo não prova implementação de fiscalização automática de personalidade.
- “Cav” na conversa foi entendido como Kev, o coala existente; não criar outro elenco.

### Atualizações e entregas

1. Leis FGSS e continuidade foram lidas. A revisão inicial usou busca local e
   verificações proporcionais; não houve alteração do core do Studio.
2. O serviço de voz estava desligado. A primeira tentativa falhou por conexão.
   Kokoro já instalado foi iniciado com bind 127.0.0.1:8880, usando MPS;
   sem reinstalar dependências. Saúde respondeu healthy e a ferramenta confirmou
   geração/reprodução de mensagens em português com pm_alex. Isso não é geração
   das vozes dos personagens, nem confirma que Felipe ouviu cada mensagem.
3. Studio dev iniciado em 127.0.0.1:3000. A primeira checagem TypeScript falhou
   em .next/dev/types/validator.ts por referências a rotas arquivadas. Após o
   dev regenerar os tipos, a mesma checagem passou, sem modificar fonte do app.
4. 124 testes unitários passaram. Lint falhou com 9 erros/4 avisos em skills
   locais, tests/trends-region.test.ts e tools/free-episode.mjs. Não declarar
   QA inteiramente verde. Build e E2E completos não foram repetidos.
5. check:connections confirmou home, imagens e trends locais, Anthropic, Gemini,
   Replicate e Supabase. ElevenLabs retornou LIMITED ao ler assinatura, coerente
   com escopo restrito; isso não prova falha de síntese e não houve teste pago.
6. Leituras do banco confirmaram 15 episódios: 11 assembled, 3 failed, 1 draft;
   nenhum marcado published e nenhuma conta social. Publicações manuais fora
   do Studio não foram auditadas. Anon continuou vendo zero episódios.
7. As tabelas pipeline_jobs e scene_jobs retornaram 404, coerente com BK-17
   adiado por Felipe. Home em produção: 401 sem auth e 200 com auth; Library
   200 autenticada. /api/cron/agent retornou 404. Últimas três sentinelas lidas
   foram GREEN em 24, 25 e 26/10 UTC. Nenhuma nova sonda paga foi disparada.
8. Criada docs/programa/BIBLIA_AUDIOVISUAL.md: versão 0.1 candidata, fichas do
   elenco, ocasiões, regras do set, protocolo de voz, storyboard, sponsor e canais.
   O roteiro de sete cenas sobre Your sponsor here é candidato de teste, com
   Natal leve e aproximadamente 35 s planejados. Não é episódio 1 aprovado.
9. Open Design foi usado com Local Codex autenticado. O painel é um documento
   visual de pré-produção; não altera a interface do Studio. Projeto e run estão
   no bloco atual. O projeto terminou com status succeeded. A biblioteca/skill
   industrial-brutalist-ui organizou a página, preservando as referências do show.
10. Painel reúne três masters, dois clipes nativos, piloto de Boomer, três
    trechos do piloto de Kev e a régua montada. Os originais foram preservados.
    Troca Original/Jogo/Natal/Halloween mostra fichas de direção; não existem
    novas artes sazonais renderizadas. Storyboard alterna 16:9/9:16.
11. O navegador integrado estava indisponível. A conexão Chrome existente foi
    usada para conferir seções, formatos, ocasiões, imagens e metadados de mídia
    em 1440px e 390px. Sem overflow horizontal nesses tamanhos. Isso não substitui
    um teste em telefone nem uma avaliação auditiva de timbre/sincronismo.
12. Os cinco eixos do formulário terminaram Sem decisão. Exportação criou um
    JSON em Downloads com os cinco status null, publication false e engineChanged
    false. O evento de download do controle do browser expirou; o arquivo no disco
    foi conferido independentemente. Não confundir o JSON de teste com aprovação.
13. O Gestor de Motion Design passou no preflight (28 testes) e emitiu
    approved_for_next_gate apenas para o contrato design_review da bíblia.
    A avaliação determinística não julga timbre/estética nem libera produção.
14. A continuidade foi reduzida a menos de 150 linhas, preservando o bloco
    anterior como snapshot e mantendo todo o histórico. O link HANDOFF da raiz
    continuou apontando para o arquivo versionado no Studio.
15. A pedido de salvar tudo, foram preparados fonte HTML do painel, READMEs,
    especificação visual e manifesto de mídias com hashes em painel-fonte/.
    Só caminhos de mídia foram adaptados na cópia Git. Os binários não foram
    movidos nem incluídos no commit. Clone isolado exige as mídias do workspace.
16. Nenhum conteúdo foi publicado, nenhum novo vídeo/áudio de personagem foi
    gerado e não houve alteração de Supabase, n8n ou produção nesta sessão.

### Descobertas com consequência para a execução

- O master original de Boomer o mostra sem camiseta e sem corrente; o cadastro
  exige camiseta preta e corrente. O teste nativo mostra mudança de figurino
  dentro do clipe. É preciso escolher a base oficial e alinhar imagem e instruções.
- Luvas sem dedos conflitam com instruções para apontar dois dedos. Aprovar
  uma linguagem de gestos compatível antes de gerar novas tomadas.
- No modo nativo atual, o comando de fala usa um sotaque australiano genérico;
  voiceStyle e voiceId do cadastro não vinculam a voz gerada pelo Kling.
  O fallback ElevenLabs pode alterar o timbre. Áudio audível não prova que a
  voz é a mesma, que disse o texto correto ou que a boca sincronizou.
- As amostras S13/S14 venceram a régua anterior, preservando a preferência de
  Felipe; uma comparação direcional não comprova repetibilidade entre episódios.
- PILOTO-KEV.mp3 citado nas notas não existe. Os arquivos reais são os trechos
  PILOTO-KEV-c1.mp3, -c2.mp3 e -c3.mp3. Foram incorporados sem eleger um vencedor.
- O roteiro exige um WIDE, mas certos planos são convertidos em solo no
  vertical. Reações e relação espacial precisam de storyboard para cada proporção.
- Produtos/logos de sponsor entram por índice de cena e o roteiro pede um
  fake sponsor break. Separar a TV permanente do set de uma esquete falada,
  que deve ser uma decisão editorial do episódio.
- Os masters têm marcas reais. Não atribuir patrocínio sem confirmação;
  compor texto e marcas com controle na entrega final.
- No Open Design, o workflow inicial ficou vinculado à request da criação.
  Uma tentativa de nova geração com o mesmo workflow e outra request foi
  rejeitada por conflito. Nenhuma segunda run iniciou. O ajuste pontual de
  áudio foi feito pelos recursos normais de arquivo após a primeira run concluir.
  Não repetir start_run às cegas nem alterar payload mantendo requestId.
- As decisões do painel são locais ao navegador e à origem. Copiar o HTML ou
  mudar de porta não transfere as decisões automaticamente. Usar o JSON exportado
  como registro; o painel ainda não tem importação automática de decisões.
- Links de preview/studio dependem da sessão local do Open Design. Projeto,
  run, fonte versionada e manifesto são referências de recuperação.

### Pendências e ordem de execução

1. Revisão artística de Felipe no painel: referência base, vozes, ocasiões,
   storyboard e formatos. Não tratar a aprovação do princípio de personalidade
   como aprovação de cada voz, imagem ou fala candidata.
2. Preparar uma prova de repetibilidade com diferentes falas, emoções e gerações.
   Apresentar custo antes de chamadas pagas. Preservar a preferência vocal anterior
   e comparar alternativas apenas se a prova mostrar falha material.
3. Depois das escolhas, preparar tarefas cirúrgicas para alinhar cadastro,
   instruções de atuação, voiceStyle, fallback e montagem de blocos. Não alterar
   o core automaticamente a partir desta documentação candidata.
4. Definir episódio 1, orçamento e autorizar render (BK-07), depois contas e
   publicação (BK-10). Medir audiência e custo real por entrega aprovada.
5. Continuam abertos o lint e BK-31 Telegram. BK-17 segue adiado; BK-19/20/21,
   BK-22, BK-26b e backlog permanecem na tabela operacional atual.

### Escopo do salvamento e integridade

Versionar somente HANDOFF.md e docs/programa/. Preservar os arquivos preexistentes
graphify-out/, public/latest_episode.mp4 e supabase/.temp/. Não usar git add -A.
Não tocar no root link, no core, nos segredos nem nas mídias originais.
O pedido de salvar autoriza commit/push da documentação no remote já existente.
Não é autorização de deploy, publicação de conteúdo ou render pago.

Antes do commit, a revisão independente do pacote por Gemini 3.8 Flash retornou
PASS. Foi revisão do pacote sanitizado, não inspeção independente do disco ou
produção. Integridade das mídias, equivalência do snapshot, sintaxe JS, JSON,
histórico e limite do bloco atual foram verificados localmente. Dois textos
copiados tinham linha em branco extra no EOF; normalizados antes do commit.

O contrato de dados do backup é ASSETS.json: versão, projeto/run de origem,
hash do HTML e registros por mídia com caminhos relativos, tamanho e sha256.
A prova de restauração deve resolver cada src local e comparar os hashes.
Não são criadas cópias paralelas de pendências: este HANDOFF continua único.

<a id="prompt-proxima-sessao-20261027"></a>
### Prompt detalhado para a próxima sessão

```text
Retome o Boomer & Kev na pasta correta:
/Users/felipegouveia/Developer/PROJETO Boomer and Kev

Acione o FGSS e a voz local, se disponíveis. Leia as leis canônicas e classifique
a tarefa. Leia somente o bloco atual de HANDOFF.md até CONTINUIDADE_ATUAL_FIM;
depois consulte pontualmente o relato desta sessão e este prompt. Não leia o
histórico inteiro nem reabra checkboxes antigos como tarefas atuais.

A prioridade é consolidar a identidade audiovisual antes de publicar.
Leia docs/programa/BIBLIA_AUDIOVISUAL.md, REVISAO_FGSS.json e
VERIFICACAO_PAINEL.md. O parecer FGSS aprova só contrato/procedência;
personagens, figurino, voz e storyboard ainda aguardam aprovação artística.

Abra o painel existente no Open Design, projeto
boomer-kev-biblia-audiovisual-20261027, run
a1c25158-14b8-47c0-bf1a-d7b495371fd8. Use get_run para obter links atuais;
não iniciar outra geração apenas porque o link antigo parou. Há uma cópia
versionada em docs/programa/painel-fonte/index.html e instruções no README.
ASSETS.json permite conferir as mídias originais sem mover nem duplicar binários.

Conduza a revisão com material concreto, começando pelo figurino original e
pelas referências de voz. Preserve a preferência anterior S13/S14. Kev tem
três trechos reais de piloto (-c1/-c2/-c3); não procurar o inexistente arquivo
PILOTO-KEV.mp3 nem marcar um trecho como vencedor sem escuta de Felipe.
Verifique decisões efetivamente dadas pelo usuário ou JSON que ele fornecer;
o JSON exportado em Downloads nesta sessão era um teste com tudo pendente.

Requisitos já confirmados e que não devem ser perguntados novamente:
- versões 16:9 e 9:16, incluindo YouTube;
- estudar TikTok, Instagram Reels e Shorts, ainda sem duração/cadência fechadas;
- Instagram também para Stories, carrosséis, elenco e comunidade;
- figurino original predominante, com variações planejadas para jogos e datas;
- mesmo estúdio com decoração localizada e TVs permanentes de sponsor;
- sem parceiro, brincadeiras Sponsor/Seu sponsor aqui; com parceiro, marca aprovada;
- todo bloco respeita a personalidade de Boomer e Kev: isso é algo que diriam/fariam?

Agregador de blocos significa a função editorial entendida na conversa;
não presuma um componente técnico com esse nome nem validação automática pronta.
Boomer é expansivo/físico/convicto; Kev é seco/contido/observador.
O contraste admite emoções naturais e não obriga a repetir a mesma piada.

Mostre a contradição entre master de Boomer sem camiseta e cadastro que exige
camiseta/corrente; aguarde a escolha da base oficial antes de alinhar o core.
Também há gesto de dedos incompatível com luvas, voz nativa genérica/fallback
com risco de troca de timbre, WIDE convertido em solo vertical e sponsor por índice.
O storyboard de sete cenas é candidato de teste de Natal leve, não episódio 1 aprovado.
Variações sazonais do painel são fichas de direção, não figurinos já renderizados.

Depois das escolhas artísticas, prepare uma prova de repetibilidade vocal e
continuidade visual nas duas proporções, com custo definido antes de geração paga.
Use Open Design com Local Codex para nova arte e revisão do Gestor de Motion Design.
Não trocar silenciosamente para Cloud/BYOK. Não alterar app, produzir mídia paga,
publicar, aplicar migração BK-17 ou editar workflow compartilhado sem o escopo devido.

Estado técnico observado em 27/10: 124 testes unitários passaram; TypeScript
passou após regenerar cache; lint tem 9 erros/4 avisos. Build/E2E não foram
repetidos. Banco tinha 15 episódios, 0 marcados publicados e 0 contas sociais.
Última sentinela consultada: GREEN em 26/10 UTC. Isso é evidência datada,
não uma garantia de saúde futura. BK-31 segue aberto e BK-17 segue adiado.

Preserve alterações preexistentes, mídias e o link HANDOFF da raiz.
Continue autonomamente no que já estiver autorizado; não repita perguntas
resolvidas nem considere preferência geral uma aprovação artística específica.
Ao receber salvar, faça pendências, atualizações, descobertas, HANDOFF, commit e push.
```


## Snapshot do bloco operacional anterior — consolidado em 27/10/2026

Preservado para consulta pontual. Este bloco não é a lista atual de tarefas.

# Boomer & Kev — continuidade única

Atualizado em **29/10/2026** (sessão 29/10: layout, auditoria, Radar YouTube). Este bloco é a única fonte operacional de pendências,
atualizações e descobertas. Meta de tamanho: **≤ ~150 linhas** (BK-23). Ao salvar,
mova o detalhe de sessão para o histórico abaixo do marcador e deixe aqui só o estado.

## ▶ Comece aqui (próxima sessão — salvo 12/10/2026, fim do dia)

Em 27/10, home e Library respondem em produção com autenticação; a última sentinela
registrada é GREEN (26/10 UTC). O gargalo principal continua sendo validar e publicar
o primeiro episódio. **Diretriz posterior do Felipe (27/10): fechar primeiro a
consistência audiovisual do programa multiformato**, conforme abaixo. Há uma
pendência de lint local. A ordem operacional de 12/10 abaixo deve respeitar essa prioridade:

1. **Felipe responde as 10 perguntas ⭐ que restam da entrevista** (eram 11; na conversa saiu "12" por erro de contagem) (objetivo 90 dias, receita,
   horas/semana, público, plataformas, contas, origem dos temas, roteiro do ep. 1,
   teto de gasto, dono legal). Com isso o Orquestrador monta o plano em 3 fases
   (No ar → Ritmo → Escala). As 50 perguntas estão na conversa de 12/10; as ⭐ são
   as nº 1, 2, 4, 9, 15, 16, 23, 26, 37 (✅ resolvida: BK-30), 44, 47.
2. **BK-31** — autorizar o conserto do alerta Telegram no n8n (sem isso, a próxima
   quebra também passa calada). Ou Felipe troca `parse_mode` para HTML nos 2 nós.
3. **BK-07** — escolher roteiro + autorizar o 1º render pago (episódio 1).
4. **BK-10** — confirmar contas e autorizar a 1ª publicação.
5. Só depois: BK-17 (Felipe decidiu adiar em 12/10), BK-20 GLM, BK-21 SaaS.

## Revisão de 27/10/2026 — evidência atual

- Git continua em `b26b0db`, branch `restore-engine`; nenhuma alteração rastreada
  anterior à revisão. Preservados os não rastreados `graphify-out/`,
  `public/latest_episode.mp4` e `supabase/.temp/`.
- Banco consultado somente para leitura: **15 episódios**, sendo 11 `assembled`,
  3 `failed`, 1 `draft`; **0 marcados como publicados** e **0 contas sociais**.
  Isso não verifica publicações manuais fora do Studio. Anon segue vendo 0 episódios.
- Últimas 3 sentinelas registradas: GREEN em 24, 25 e 26/10 UTC. HTTP em produção:
  home 401 sem auth/200 com auth; `/api/episodes` 200 com auth.
  `/api/cron/agent` responde **404**, divergindo do 501 anotado em 12/10.
- **124/124 testes unitários passaram**. TypeScript passou após iniciar o dev server
  e regenerar tipos locais; a primeira tentativa falhou por cache de rotas arquivadas.
  **Lint falhou: 9 erros/4 avisos** em `.agent/skills/`,
  `tests/trends-region.test.ts` e `tools/free-episode.mjs`. Corrigir escopo e achados
  antes de voltar a declarar QA totalmente verde. Build/E2E não repetidos nesta revisão.
- Home, 2 imagens canônicas e trends locais: HTTP 200. Leituras de Anthropic,
  Gemini, Replicate e Supabase: OK. ElevenLabs: LIMITED por escopo de leitura da
  assinatura; geração de fala não foi testada. `pipeline_jobs`/`scene_jobs`: 404,
  coerente com BK-17 adiado. BK-31 não foi revalidado no n8n.
- Voz da conversa: Kokoro estava desligado; iniciado com a instalação existente,
  restrito a `127.0.0.1:8880`, sem instalar dependências. Saúde OK e ferramenta
  confirmou geração/reprodução com `pm_alex`; audição pelo Felipe não confirmada.
  Studio dev iniciado em `127.0.0.1:3000`. Nenhum render pago ou publicação executado.

## Direção editorial de 27/10 — intenção confirmada pelo Felipe

- Programa para **YouTube e distribuição vertical a estudar em TikTok, Instagram
  Reels e YouTube Shorts**, com versões **16:9 e 9:16**. Papel de cada rede,
  duração e cadência ainda não definidos. Instagram inclui estudar também Stories,
  carrosséis, apresentação do elenco e relacionamento com o público/patrocinadores.
- Personagens e vozes devem manter identidade reconhecível entre cenas, episódios
  e formatos. Há **figurino original predominante**, com variações deliberadas para
  jogos, Natal, Halloween e outras datas. Variação escolhida deve manter continuidade.
- **Mesmo estúdio físico de referência**: decoração e adereços mudam conforme a data,
  preservando sua estrutura. TVs com espaço de sponsor são parte permanente do set.
  Sem patrocinador: brincadeiras como "Sponsor"/"Seu sponsor aqui"; com patrocinador:
  inserir marca aprovada. Essas definições substituem a hipótese de figurino invariável.
- Revisão constatou: master do Boomer sem camiseta versus cadastro exigindo camiseta
  e corrente; nos frames do teste nativo o figurino muda dentro do clipe. Há gesto de
  dois dedos descrito para luvas sem dedos; masters têm marcas reais no fundo.
  Fala nativa usa descrição australiana genérica, sem vincular `voiceStyle`/voiceId
  específico de cada personagem; QC de áudio audível não prova identidade vocal.
  Fallback TTS pode mudar timbre. Repetibilidade entre episódios ainda não comprovada.
- Storyboard precisa prever duas composições: roteiro exige WIDE, mas pipeline
  converte certos planos em solo no vertical. Cenas 4/5 recebem sponsor por índice;
  tela "seu sponsor aqui" e eventual esquete de sponsor devem ser decisões distintas.
- **Método proposto, ainda sem aprovação artística final:** bíblia do programa,
  referências visuais/vocais aprovadas, pacote de ocasião por episódio, storyboard
  16:9/9:16 e piloto de continuidade antes de escalar. Arte via Open Design e Gestor
  de Motion Design. Não gerados novos vídeos, vozes de personagem ou designs.
- **Execução autorizada em seguida (27/10, "O que a gente está esperando?"):**
  criada `docs/programa/BIBLIA_AUDIOVISUAL.md`, com fichas, ocasiões, protocolo
  vocal, storyboard candidato de 7 cenas e estudo inicial de distribuição.
  `docs/programa/REVISAO_FGSS.json` registra gate documental `design_review` do
  Gestor de Motion Design; isso não homologa estética, timbres ou produção.
  Painel visual em criação no Open Design, Local Codex, projeto
  `boomer-kev-biblia-audiovisual-20261027`, run
  `a1c25158-14b8-47c0-bf1a-d7b495371fd8`. Não iniciar duplicata enquanto estiver running.

## Como retomar

- Raiz do workspace: `Developer/PROJETO Boomer and Kev/` (**com espaço**). O
  `HANDOFF.md` da raiz é link para `BOOMER AND KEV/boomer-and-kev-studio/HANDOFF.md`
  (aqui chamado **STUDIO**). Código e Git vivem em STUDIO; mídias em `BOOMER AND KEV/0x_*`.
- Git: remote `fbgouveia/boomer-and-kev-studio`, branch de trabalho `restore-engine`.
- Leis: `CÉREBRO/LEIS_FGSS.md` + roteador `CÉREBRO/FGSS brain/tools/route_task.py`.
- Histórico (sessões até 09/09 e auditoria completa): abaixo de `CONTINUIDADE_ATUAL_FIM`.
  Planos antigos em `docs/archive/`. Checkbox antigo não é tarefa atual.
- Verificação padrão: `npx tsc --noEmit` · `npm run test:unit` · `npm run build` ·
  `npm run verify:standalone` · `test:security:standalone` · `test:idempotency:standalone` ·
  `test:deploy`. Diagnóstico sem gasto: `npm run check:connections`.

## Estado em 12/10/2026

- **Engenharia sólida, produto não validado.** Pipeline com retomada sem perder
  cenas pagas, reconciliação de predições (sem cobrança dupla), lease de executor
  único, voz nativa do Kling como padrão (régua BK-18 fechada), legendas burn-in,
  elenco como dado (cast registry). Render real de validação aprovado no QC
  (`review_frames/regua_native_final.mp4`, 9,7s, 9:16, legendas visíveis).
- **Produto:** 6–7 vídeos de validação, **0 publicados, 0 dado de audiência.**
  Último commit de código antes desta revisão: 09/09 (`32ef3dd`).
- **Recomendação do Orquestrador (decisão do Felipe):** BK-07 → BK-10 (render
  autorizado + 1ª publicação) ANTES de BK-17 durável, BK-20 GLM e BK-21 SaaS.
  Fábrica antes de demanda medida é o maior risco do projeto.
- **Verificação 12/10 (executada, após a revisão técnica):** tsc OK · **124/124**
  unitários · **lint 0 erros/0 avisos** · build OK · verify/security/idempotency/deploy
  standalone OK · smoke E2E contra provedores reais: **todas as 13 rotas vivas OK**
  em servidor local e **em produção, 11/11 OK com sentinela GREEN nas 4 sondas**
  (após BK-30, 12/10). Rotas arquivadas → 404.
- **Sem produção automática:** o workflow n8n "Boomer & Kev Production Orchestrator"
  está **inativo desde 19/07**. Produção real = Studio (`/api/pipeline/run`), manual.

## Pendências — decisões do Felipe (bloqueiam o ritmo)

| ID | Decisão | Observação |
|---|---|---|
| BK-07 | Escolher roteiro (`STUDIO/04_Delivery/script_ab`) e autorizar render pago | Validar vídeo, voz nativa, figurino, enquadramento, 9:16 e 16:9. |
| BK-10 | Confirmar contas do Down Under Discourse e autorizar 1ª publicação | Sem publicação não há métrica de retenção. |
| — | Assistir `review_frames/regua_native_final.mp4` | Julgamento visual do render nativo. |
| BK-17 | Migração `20260909000001_durable_jobs.sql` no Supabase remoto | **Adiada por decisão do Felipe (12/10)** até haver volume. Tabela renomeada para `pipeline_jobs` (descoberta 1). |
| BK-20 | Credenciais/endpoint/quotas do GLM-5.3-Flash | Adaptador e benchmark só com isso. |
| BK-31 | **Autorizar correção do alerta Telegram no n8n** (workflow `CmHQvdzX5Sk23n7y`, guard bloqueou alteração de recurso compartilhado) | Ver descoberta 13. Patch: `parse_mode` HTML + texto escapado nos 2 nós de alerta. |
| BK-09 | Lipsync animal: POC opcional | Só com autorização específica. |

### ✅ BK-30 FECHADO (12/10) — roteirista ficou fora do ar em produção de 05/09 a 12/10

- **Causa raiz:** rota migrou para Claude em 07/08 (`dc6b183`); o deploy de 04/09 levou-a à
  VPS sem `ANTHROPIC_API_KEY` no `.env`. Sentinela RED diária de 05/09 a 11/10.
- **Por que ninguém viu (descoberta 13):** o nó "Alertar Deriva" do n8n falhou TODO dia
  com `can't parse entities` — o `_` de `gemini_roteirista` quebra o Markdown do Telegram.
- **Patch (Felipe executa — o guard bloqueou a escrita de segredo pelo agente):** na sessão,
  dentro do STUDIO, rode (lê a chave do `.env.local` sem exibi-la; faz backup do `.env`):
  ```
  ! K=$(grep -E '^ANTHROPIC_API_KEY=' .env.local | cut -d= -f2- | tr -d '"'); printf 'ANTHROPIC_API_KEY=%s\nSCRIPT_MODEL=claude-sonnet-5\n' "$K" | ssh root@2.25.182.106 'F=/var/www/boomerandkev.fgss.io/.env; cp -p $F $F.bak-20261012; cat >> $F; cd /var/www/boomerandkev.fgss.io && npx pm2 restart boomer-engine --update-env'
  ```
  **Executado pelo Felipe em 12/10.** Verificado: chave presente uma vez, sentinela GREEN
  nas 4 sondas, roteiro real em produção (9 cenas, 47s). Rollback: `.env.bak-20261012`.

## Pendências técnicas (sem gasto, executáveis)

| ID | Pendência | Aceite |
|---|---|---|
| QA local | Corrigir lint: 9 erros/4 avisos observados em 27/10 | `npm run lint` passa; separar skills locais do código do aplicativo e corrigir testes/ferramenta. |
| BK-17 | Worker durável sobre `pipeline_jobs`/`scene_jobs`; orçamento/reserva | Só após a migração existir no remoto. |
| BK-19 | ShowProfile por show; 2 elencos adicionais homologados (arte via Open Design/Gestor) | Pack novo roda sem editar engine; Engine DNA com 3+ packs conferido em 1440px. |
| BK-21 | SaaS/white label: identidade, tenants, RLS por dono, quotas, cobrança | Depois de validação de audiência. |
| BK-22 | Lote de aceitação: custo por vídeo aprovado, falhas, latência, retenção real | Depende de BK-10 e BK-17. |
| BK-26b | Agente automático de pautas→roteiro (rota arquivada) | Só quando Felipe definir cadência e onde revisar rascunhos (perguntas 23–25 da entrevista). |
| BK-11/12/13 | Backlog produto, marca/interface, operação | Preservado no histórico; sem execução automática. |
| Offer Radar | Coletor nº 4 da fila do Arquiteto (`IDEIAS/coletor-proposito-extracao/BRIEF.md`) | Último da fila; estado `em_pesquisa`. |

## Atualizações — revisão de 12/10/2026

- **Workspace:** pastas vazias `Developer/PROJETOBoomer and Kev` e `Developer/Boomer and Kev`
  removidas; README/AGENTS/HANDOFF apontam para `PROJETO Boomer and Kev` (com espaço).
  Nota de 14/09 "pasta não é repo git" corrigida (era falsa).
- **BK-23:** este bloco reescrito (era ~1.270 linhas); o bloco anterior foi
  preservado integralmente no histórico, primeira seção abaixo do marcador.
- **BK-24:** `.agent/` removido do índice git (arquivos seguem no disco) e ignorado.
  Arquivos rastreados: 1.703 → 212.
- **BK-25:** scripts mortos (`check-model`, `list-models`, `test-*`, `check_*`),
  `page_legacy_2024.tsx_backup` e planos antigos (`HANDOFF_AMANHA`, `HANDOFF_VLAEG`,
  `PLAN`, `audit-plan`) movidos para `docs/archive/`. `find-model.js` fica na raiz
  (citado pelo `/api/sentinel`). eslint/deriva.yml/README atualizados.
- **BK-26:** `/api/cron/agent` → 501 `not_implemented`.
- **BK-27:** nova `GET /api/episodes` (servidor, service role, atrás do Basic Auth);
  Library lê por ela. Migração de fechamento do RLS criada, **não aplicada**.
- **BK-28:** cópia `FELIPE RESUME/GITHUB_POLISH/boomer-and-kev-studio` avançada
  (fast-forward) de `8c05050` para `32ef3dd` em `restore-engine`; nada perdido.
- **Deploy em produção (autorizado):** `deploy_studio.sh` → VPS Hostinger, `boomerandkev.fgss.io`
  (porta 3001, PM2 `boomer-engine`). Produção estava no build de **04/09**: o deploy levou
  também o trabalho de 09/09 (voz nativa Kling, legendas, retomada). Rollback em
  `/var/www/boomerandkev.fgss.io.rollback`. Verificado: home 401 sem auth/200 com auth,
  `/api/episodes` 401 sem auth e 11 com auth, `/api/cron/agent` 501, `watch.html` 200.
- **BK-27 FECHADO — migração aplicada no Supabase remoto** (`boomer-kev-sydney`, via SQL
  Editor do dashboard, depois do deploy). `pg_policies` conferido antes (nomes idênticos ao
  `schema.sql`). Verificado depois: anon lê **0** episódios (antes 15) e 0 script_lines;
  Library em produção continua com **11**. Rollback: recriar as 2 policies (ver migração).
  Token do Supabase CLI segue expirado (`supabase login` não roda em sessão não-TTY).
- **BK-29 FECHADO — `deriva_runs` sem leitura anônima** (pedido do Felipe). O hook
  SessionStart da raiz (`.claude/deriva-status.sh`, fora do git) lia com a anon key
  embutida no script; agora lê com a service role do `.env.local` do Studio. Verificado:
  anon → 0 linhas, hook segue exibindo o status. Migração `20261012000002_*` (aplicada).
  Hoje só `trends` mantém SELECT público (manchetes RSS).
- **Decisões do Felipe (12/10):** manter `docs/archive/` (não apagar); **não** aplicar
  a fila durável BK-17 agora (publicar e medir primeiro).
- **BK-06:** fechado — legendas burn-in confirmadas no render real nativo (QC 09/09).

- **Revisão técnica completa (pedido "todas as funções funcionando"):** 22 rotas
  inventariadas → 13 vivas e testadas contra provedores reais; 9 arquivadas em
  `docs/archive/api/` (sem chamador vivo, várias fingiam sucesso: sandbox, vídeo de
  exemplo "succeeded", tendências inventadas). Studio Labs (100% simulado) e `TrendsFeed`
  (morto) arquivados. Rotas Gemini num cliente único com JSON validado; roteirista com
  juiz estruturado, travas testadas (`script-gates`) e até 3 rascunhos antes de 422;
  Supabase falha explícito sem config; piloto só com `STUDIO_SANDBOX=1`; ErrorBoundary
  por aba; métricas inventadas rotuladas "estimativa da IA"; deploy não apaga mais
  `public/assets/generated`. Commits `071524a`…`59f5cd9`, deploy feito.

## Descobertas duráveis (não escritas em outro lugar)

1. **Banco remoto já tem `render_jobs` legada** (`schema.sql`: episode_id, voice_status…).
   A migração BK-17 usava `create table if not exists render_jobs` → seria pulada
   em silêncio e o índice/FK cairiam na tabela errada. Renomeada para `pipeline_jobs`.
2. **Anon key lia `episodes` inteiro** (script_json, rascunhos, video_url; 15 linhas) até
   12/10 — fechado (BK-27). A anon key vai no bundle público: nunca dar SELECT público a
   tabela com dado próprio. O SQL Editor do dashboard pede confirmação extra para DDL destrutivo.
3. **Pasta-casca causa erro de agente:** abrir `PROJETOBoomer and Kev` (sem espaço)
   levou um agente a concluir "não é repo git". Sempre abrir a pasta com espaço.
4. **Guard de ações irreversíveis do Claude Code** bloqueia `git rm`/`rm` de arquivos
   versionados mesmo com "execute tudo"; `git mv` para arquivo e `git rm --cached`
   passam. Exclusão definitiva precisa de permissão explícita do Felipe.
5. CRLF em `characters.ts`: editar preservando `\r\n`.
6. `brew install ffmpeg-full` quebra o ffmpeg padrão (libx265); reparo `brew upgrade ffmpeg`.
   ffmpeg padrão não tem libass — burn-in depende do ffmpeg-full (detecção automática).
7. API REST do Replicate exige `version` (422 com `model`); usar o SDK.
8. ElevenLabs "RESTRICTED" na tela de keys = sem permissão de leitura de assinatura; TTS funciona.
9. Turbopack embute `NEXT_PUBLIC_*` no standalone; testes standalone não são herméticos para essas vars.
10. `--amend` após commit encadeado que falhou engole o commit anterior; reparo
    `git reset --soft origin/<branch>` e recommitar.
11. `volumedetect` mean > -60dB é QC confiável de fala audível em clipes Kling.
12. **Não há produção automática:** orquestrador n8n `n6qm9qMxEFvvkU8C` inativo desde 19/07;
    o gerador `tools/n8n_boomer_kev_orchestrator.ts` (arquivado) mandava payloads que as
    rotas rejeitam e sem auth. O texto "produção das 08h cancelada" dos alertas era falso.
13. **Telegram + `parse_mode` vazio no n8n = Markdown:** qualquer `_` (ex.: `gemini_roteirista`,
    `clara_escalations`) derruba o envio com `can't parse entities`. Usar HTML + escape.
14. **Guard do Claude Code** bloqueia: `git rm`, escrita de segredo em servidor e alteração de
    workflow n8n compartilhado — mesmo com "execute tudo". Deploy, SQL via dashboard e
    `git mv` passam. Planejar esses passos como ação do Felipe.
15. `deploy_studio.sh` com `rsync --delete public/` apagava imagens geradas em produção
    (corrigido com `--exclude assets/generated/`).


## Histórico — bloco de continuidade até 12/10/2026 (arquivado na BK-23)

<details>
<summary>Bloco "atual" anterior, preservado integralmente (sessões 05–09/09, auditoria e plano)</summary>

### (arquivado) Boomer & Kev — continuidade única

Atualizado em **09/09/2026, AEST**. Este bloco é a fonte operacional de pendências,
atualizações e descobertas de todo o projeto. Leia até `CONTINUIDADE_ATUAL_FIM`;
o histórico abaixo só precisa ser consultado para investigar uma decisão específica.

## Um projeto, um ponto de retomada

- Abra sempre `PROJETO Boomer and Kev/` (com espaço). O `HANDOFF.md` dessa raiz é um link para
  este mesmo arquivo, versionado em `BOOMER AND KEV/boomer-and-kev-studio/HANDOFF.md`.
  Há **um único conteúdo**, acessível pelos dois caminhos.
- Neste documento, **STUDIO** significa `BOOMER AND KEV/boomer-and-kev-studio`,
  relativo à raiz do workspace. Código e Git vivem em STUDIO; mídias ficam nas
  pastas `00_Legacy_Archives` a `04_Delivery` dentro de `BOOMER AND KEV`.
- Registre novas pendências, atualizações e descobertas **somente neste bloco**.
  Ao consolidar sessões, preserve o registro anterior no histórico deste arquivo.
  Não crie novos `HANDOFF_*.md` nem listas paralelas de continuidade.
- `progress.md`, `findings.md`, `task_plan.md`, `PLAN.md`, `HANDOFF_AMANHA.md` e
  `HANDOFF_VLAEG.md` são referências históricas, consultadas sob demanda. Checkboxes
  antigos não reabrem tarefas. `gemini.md` e `architecture/` continuam como contratos
  técnicos; atualize-os quando o contrato mudar, sem duplicar a lista de pendências.
- Instruções FGSS vêm de `/Users/felipegouveia/Developer/CÉREBRO/LEIS_FGSS.md` e do
  roteamento canônico do FGSS Brain. Hierarquias antigas no histórico estão superadas.

## Estado conhecido e próximo passo

**Estado após sessão de 09/09 (execução autônoma aprovada por Felipe):** o primeiro
pacote executável (BK-05 + parte de BK-16 — recuperação e identidade do job) está
implementado e provado por testes (7/7 cenários de aceite, 97/97 unitários, standalone
verdes; detalhes na seção "Pacote 1" abaixo). **Próximo trabalho:** restante de
BK-16 (fala inteira no mux, polling sem resume automático), depois régua vocal
(BK-18) e BK-17. BK-06 e decisões BK-07..BK-10 permanecem pertinentes.

**Continuidade confirmada por Felipe:** na próxima sessão ele usará
**GLM-5.3-Flash para seguir as recomendações desta auditoria**. Isso confirma o
modelo de trabalho da próxima sessão; não significa que a aplicação já chama
GLM nem que a migração de todos os provedores está concluída. O roteiro de
retomada abaixo é a entrada para esse trabalho.

- **Revisão de usabilidade e pipeline visual concluída (09/09):** BK-01 e BK-02 100%
  resolvidos. O bloqueio Chromium de `user:pass@origin` que impedia o `fetch()` nativo
  foi diagnosticado e superado. Todas as abas, modais, feeds RSS e fluxos foram testados.
- **Pipeline visual ponta-a-ponta comprovado:** gerado episódio vertical 9:16 (1080x1920 @ 30fps)
  com síntese de voz nativa ElevenLabs, predições Replicate Kling v2.6 de Boomer e Kev,
  multiplexação local e beats via FFmpeg, upload bem-sucedido para Supabase Storage
  e liberação do botão de download no Studio (Job `3c5a5f6b-8da6-4072-b452-d39a45e256d8`).
- **Código local inspecionado:** `/api/trends` cancela requisições abortadas ao trocar
  regiões (testado AU e US ao vivo); circuit breaker protege contra loops infinitos;
  seletor de formato 9:16 / 16:9 ajusta proporção e orçamento dinamicamente.
- **Validação:** 76 testes unitários passando, testes de idempotência e conexão
  executando com sucesso, build de produção compilando 25 rotas limpas.

## Revisão geral de 12/10/2026 (somente leitura + correções documentais)

**Verificado agora:** `tsc --noEmit` OK · **124/124 unitários** · lint 36 erros
(22 `no-explicit-any`, 16 no `route.ts`; nenhum bloqueante). Build e testes
standalone NÃO foram rodados nesta revisão. Último commit de código: 09/09
(`32ef3dd`), 33 dias parado; tudo pushado em `restore-engine`.

**Feito nesta revisão:** (1) pastas vazias `Developer/PROJETOBoomer and Kev` e
`Developer/Boomer and Kev` removidas; README/AGENTS/HANDOFF agora apontam para
`PROJETO Boomer and Kev` (com espaço); (2) nota de 14/09 "pasta não é repo git"
marcada como falsa (foi escrita a partir da pasta vazia). Sem mudança de código.

**Leitura de negócio (contra-caso):** a engenharia (fila durável, multi-tenant,
cast registry, GLM) avançou muito à frente do produto: 6–7 vídeos de validação,
0 publicados, 0 dado de audiência. Recomendação: BK-07 → BK-10 (render
autorizado + 1ª publicação) ANTES de BK-17 durável, BK-20 e BK-21. Decisão do Felipe.

| ID | Pendência | Critério de conclusão |
|---|---|---|
| BK-23 | **Enxugar este HANDOFF** — bloco atual tem ~1.250 linhas (arquivo 213 KB); inviável p/ GLM-Flash | Bloco atual ≤ ~150 linhas (estado, pendências, descobertas); seções de sessões 08–09/09 movidas p/ histórico abaixo do marcador. |
| BK-24 | **`.agent/skills` versionado no app** — 1.491 de 1.703 arquivos rastreados (88%), skills alheias ao Studio | Felipe decide: remover do git (manter local/global) ou justificar. |
| BK-25 | **Lixo na raiz do Studio** — `check-model.js`, `find-model.js`, `list-models.js`, `test-*.js`, `check_*.js`, 7 planos/handoffs históricos, `src/app/page_legacy_2024.tsx_backup` | Felipe autoriza remoção/arquivamento; nada apagado sem aprovação. |
| BK-26 | **Endpoints simulados** — `/api/cron/agent` responde "roteiros gerados" sem gerar nada (Studio Labs idem, BK-08) | Implementar de verdade ou retornar 501/rotular como simulação. |
| BK-27 | **RLS `SELECT USING(true)`** em `episodes`/`script_lines`/`trends` no `schema.sql` | Conferir políticas no banco REMOTO e decidir se leitura anônima é intencional (entra em BK-21). |
| BK-28 | **Cópia antiga do repo** em `Developer/FELIPE RESUME/GITHUB_POLISH/boomer-and-kev-studio` (HEAD `8c05050`, desatualizada) | Felipe decide: apagar, ou atualizar com `git pull` se for vitrine de portfólio. |

## Pendências abertas

### Retomada técnica

| ID | Pendência | Critério de conclusão |
|---|---|---|
| BK-01 | **RESOLVIDO (09/09)** — Completar revisão de usabilidade local | Acesso ao browser 100% restabelecido; todas as abas (Director, Drafting HUD, Production, Library, Engine DNA, Studio Labs, Radar, Commercial) e modais (Compliance, Keys, Docs, Support) navegados e validados visualmente com screenshots gravadas. |
| BK-02 | **RESOLVIDO (09/09)** — Validar correção de tendências ao trocar região | Comprovado no browser ao vivo: troca de região (AU → US) cancela requisições pendentes, agrega 78 veículos sem race condition e renderiza o feed sem conflito. |
| BK-03 | **RESOLVIDO (08/09)** — Corrigir polling que continua após erro HTTP | Circuit-breaker no frontend (`page.tsx`): 4 tentativas com erro ou 404 encerram o polling sem travar a interface, emitindo aviso visual e preservando o `jobId` no checkpoint para retomada. |
| BK-04 | **RESOLVIDO (08/09)** — Expor seleção de formato na interface | Seletor 9:16 e 16:9 adicionado na barra inferior; parâmetro `aspect` propagado via `page.tsx` para `runPipelineSchema` e processado em `/api/pipeline/run`. |
| BK-05 | **PARCIAL / REABERTO (auditoria 09/09)** — Checkpoint e retomada por cena | Reuso local e preservação no `finally` existem. Falta preservar intermediários no `GET` após reinício, comparar identidade do conteúdo, impedir workers concorrentes e reconciliar predições externas. Aceite: reinício/retomada sem perda das cenas válidas, mistura de versões ou nova cobrança indevida. |
| BK-06 | Revisar navegação em 1440px e captions do episódio FREE | Controles acessíveis nessa largura e legendas verificadas no vídeo; itens I7/I3 do registro de 04/09. |

### Decisões e validações com Felipe

| ID | Pendência | Resultado necessário |
|---|---|---|
| BK-07 | Escolher roteiro e autorizar validação paga | Roteiro escolhido entre os materiais de `STUDIO/04_Delivery/script_ab`; custo consultado e autorizado; avaliar vídeo, áudio, wardrobe, enquadramento e ambos os formatos. |
| BK-08 | Decidir destino de Studio Labs | Remover a aba ou definir implementação real. Hoje está identificada como simulação; não é fila de produção. |
| BK-09 | Avaliar prova opcional de lipsync animal e voz do Boomer | POC só com autorização específica; ouvir A/B e amostras em `BOOMER AND KEV/04_Delivery/voice_clone`, confirmar voz/`voice_id`. Aceitar sem lipsync segue válido até nova decisão. |
| BK-10 | Confirmar contas sociais e executar primeira publicação | URLs e contas do Down Under Discourse confirmadas; material aprovado e publicação autorizada. Auditorias das plataformas são frente separada, ainda sem conclusão comprovada. |

### Backlog preservado, sem execução automática

- **BK-11 — Produto/comercial:** avaliador visual, analytics real, retenção no prompt;
  decisões do Foundation Pack (contato, entidade, papel público, nome, preços e
  categorias), reel, revisão jurídica, relatórios 7/30 dias e case Bushproof Multi-Tool.
- **BK-12 — Interface/marca:** tokens e dados para white-label, nomes das abas em inglês,
  contatos/canais reais, fonte vetorial da marca, texto e integração da capa,
  unificação de prompts do PDF, refatoração do monolito somente se justificada.
- **BK-13 — Operação:** revalidar pendências antigas de PM2 startup, segredos de
  automação, chamadores com idempotência/aprovação, sonda dedicada, alerta por ausência
  de sonda e pré-voo. Estado atual não medido nesta sessão; não tratar como falha confirmada.
- **BK-14 — Versionamento:** revisar os diffs locais preexistentes antes de qualquer
  commit de código; avaliar merge `restore-engine` → `main` após validação do pipeline.
  O salvamento documental autorizado nesta sessão é independente dessa revisão.
- **BK-15 — Diagnóstico local:** validar o conjunto preexistente de consulta de saldo,
  tratamento de permissões e `tools/check-connections.mjs`, com os testes pertinentes.
  Os arquivos estão locais e não entram no commit documental; ver inventário abaixo.
- O plano de 19/07 de reescrever a orquestração em seis workflows n8n foi superado
  pela decisão de 05/08 de manter o pipeline. Publicação automática e extensões
  especulativas continuam adiadas; não retomar sprints de março como ordens atuais.

## Preparação detalhada da próxima sessão com GLM-5.3-Flash — 09/09/2026

### Pedido mais recente e atualização de decisão

Felipe pediu: “atualize as descobertas atualizacoes pendencias e handoff detalhado
bem explicado.....vou usar o glm 5.3 flash para seguir suas recomendacoes....na
proxima sessao”. Esta atualização organiza a passagem de contexto; a implementação
fica para a próxima sessão. O plano completo, achados, notas e fontes continuam
na seção de auditoria imediatamente abaixo. Não criar outro arquivo de handoff.

Há duas decisões diferentes a preservar:

1. **GLM como agente de desenvolvimento:** escolha confirmada para a próxima
   sessão. Deve ler este documento, conferir o estado local e executar as correções
   incrementais conforme as instruções de Felipe nessa sessão.
2. **GLM como diretor dentro do produto:** objetivo de arquitetura registrado em
   BK-20. Ainda exige implementação, configuração do provedor, avaliação e gates.
   Abrir o projeto com GLM não integra automaticamente esse modelo à aplicação.

Não alterar o modelo desta sessão nem presumir que GLM terá as mesmas ferramentas,
permissões ou contexto. O próximo agente deve verificar suas capacidades reais.

### Como começar sem perder contexto nem reabrir histórico

1. Ler as leis FGSS e o roteador canônico apontados no AGENTS.md; classificar o
   trabalho efetivo. Não reutilizar a classificação documental desta gravação
   para uma futura alteração de recuperação, dinheiro ou autenticação.
2. Ler somente este bloco atual do HANDOFF, até CONTINUIDADE_ATUAL_FIM. As sessões
   antigas abaixo do marcador são evidência histórica, não ordens pendentes.
3. Trabalhar em `BOOMER AND KEV/boomer-and-kev-studio`. A raiz tem um link para
   este arquivo; não criar outro aplicativo nem mover mídias ou repositório.
4. Executar `git status --short`, inspecionar os diffs relevantes e preservar o
   trabalho local. Há correções de checkpoint, formato, polling e conexões ainda
   sem commit; elas pertencem ao estado existente. Não resetar nem reimplementar
   como se o repositório estivesse limpo.
5. Começar pelo contrato de BK-05/BK-16 e seus testes. A revisão de 1440px, vozes,
   integração GLM e SaaS não substitui o conserto da recuperação.
6. Atualizar este mesmo bloco a cada marco com o que foi alterado, como foi
   verificado e o que continua sem prova. Não transformar estimativas em resultados.

### Primeiro pacote executável recomendado: recuperação e identidade do job

**Problema de negócio:** uma oscilação de conexão ou reinício pode perder cenas
pagas, repetir trabalho ou retomar com conteúdo diferente. Isso impede confiar
em lotes e dificulta prometer custo e prazo ao cliente.

**Arquivos de partida:** `src/app/api/pipeline/run/route.ts`,
`src/lib/pipeline-storage.ts`, `src/lib/validations.ts`, `src/app/page.tsx`,
`tests/pipeline-checkpoint.test.ts`, `tests/pipeline-storage.test.ts` e
`tools/test-idempotency-standalone.mjs`. Localizar símbolos; as linhas da auditoria
podem mudar depois das primeiras correções.

**Contrato a definir antes da mudança:**

- Uma cena tem ID único no roteiro. Mesmo job/cena não pode designar conteúdos
  diferentes silenciosamente.
- A retomada usa a versão aprovada: texto, personagem, voz, referências, figurino,
  formato e parâmetros relevantes. Mudança de conteúdo precisa de nova versão ou
  invalidação explícita dos artefatos dependentes.
- Um job ativo tem um único executor autorizado. Novo pedido de retomada não
  inicia outro worker enquanto o primeiro ainda é dono válido do trabalho.
- Perder a conexão do painel não equivale a falha do worker. Primeiro reconectar
  e consultar; retomar somente após reconciliação do estado real.
- Áudio/vídeo completos sobrevivem ao restart. Arquivo não vazio não é garantia
  de mídia íntegra; validar formato/duração e identidade antes do reuso.
- Predição paga com resultado incerto exige consulta/reconciliação. Não fazer
  nova geração apenas porque o resultado ainda não está no disco.

**Cenários de aceite do primeiro pacote:**

| Cenário | Resultado esperado |
|---|---|
| Duas cenas com o mesmo ID | Rejeição antes de chamar qualquer provedor. |
| Reinício após uma cena concluída | Artefato preservado e reutilizado após validação. |
| Dois pedidos de resume simultâneos | No máximo um executor; o outro recebe estado/conflito claro. |
| Resume com texto, voz ou aspecto alterado | Conflito explícito ou nova versão; nunca mistura de cache antigo. |
| Painel perde quatro consultas de status | Job pode continuar; reconexão não cria novo render. |
| Provedor aceitou pedido, processo caiu antes do download | Estado incerto conservado e reconciliado; retry pago não é automático. |
| Falha na montagem ou upload | Estado identifica a etapa; só refaz o necessário. |

Começar com mocks e arquivos de teste isolados, sem gastos. Corrigir o teste
standalone que hoje exige a exclusão do checkpoint ao detectar WORKER_RESTARTED:
o verde atual desse teste confirma um comportamento incompatível com a nova meta.
O pacote não está concluído apenas porque o helper de existência de arquivo passa.
A recuperação distribuída e o ledger de provedor completos continuam BK-17;
separar o que o primeiro patch local prova do que ainda exige persistência durável.

### Ordem seguinte e dependências

| Ordem | Pendências | Entrega esperada |
|---|---|---|
| 1 | BK-05 e parte de BK-16 | Recuperação local correta e identidade/IDs validados. |
| 2 | Restante de BK-16 | Falhas explícitas, ausência de piloto automático, configurações da UI efetivas, entrega verdadeira e fala sem truncamento. |
| 3, em paralelo quando viável | BK-18, BK-09 e BK-06 | Régua vocal com os pilotos, A/B aprovado, captions e enquadramento conferidos. |
| 4 | BK-17 | Worker durável, estado por cena, orçamento e reconciliação de provedores. |
| 5 | BK-19 e BK-20 | Elencos por configuração e direção GLM homologada. |
| 6 | BK-21 e BK-22 | Isolamento comercial, custo reconciliado, lote de aceitação e beta. |

As duas primeiras entregas devem permanecer pequenas e verificáveis. Não iniciar
uma reescrita geral de page.tsx ou migração para n8n antes de resolver o mecanismo
das falhas. Extrair responsabilidades gradualmente quando isso permitir testar
ou corrigir esses caminhos; tamanho de arquivo sozinho não é critério de sucesso.

### Descobertas e preferências que o próximo agente não pode perder

- Felipe sente falta das vozes divertidas e excêntricas dos pilotos gerados com
  áudio do Kling. Esse é um requisito artístico explícito, não um erro de volume.
- A pipeline atual desativa áudio Kling e substitui pela faixa ElevenLabs. As
  duas rotas de lançamento e a montagem precisam de contrato coerente se houver
  opção de áudio nativo; não basta `generate_audio:true`.
- O plano pede recuperar atuação de Boomer e Kev, preservando contraste. Mais
  grito, mais SFX ou mais velocidade não são equivalentes a mais humor.
- A aparência canônica já consta nos prompts. A auditoria anterior registrou
  mudança de figurino durante o vídeo; adicionar mais palavras ao prompt não
  comprova correção. Comparar referência e resultado desde o primeiro frame.
- O render de 12,3s com duas cenas e os testes de software são evidências úteis,
  mas não comprovam temporada, produção de 30–60s em lote ou retenção real.
- Os testes passaram apesar de faltarem cenários de recuperação e identidade.
  Há ainda defeitos reproduzidos de IDs duplicados e referências descartadas.
- A auditoria de arquitetura não repetiu escuta nem inspeção visual; afirmações
  perceptivas antigas continuam registros de outra sessão, não nova aprovação.
- GLM, com sua preferência confirmada, ainda deve demonstrar qualidade no contexto
  do produto. A troca de modelo não resolve falta de fila, estado durável ou tenants.

### Decisões abertas e limites preservados

- Volume inicial: 20 vídeos aprovados/dia de 30–60s foi hipótese do plano, não
  resposta de Felipe. As opções 50/100 também não foram escolhidas.
- Oferta inicial: produção gerenciada para poucos clientes foi recomendação;
  self-service imediato ou white label dedicado continuam escolhas de negócio.
- Faltam orçamento de testes pagos, teto por vídeo/dia, referência vocal final,
  número de clientes iniciais e provedor/credenciais/limites GLM efetivamente usados.
  Confirmar quando essas escolhas forem necessárias; não bloquear inspeção local
  e testes com mocks que independam delas.
- O pedido atual autoriza atualizar a continuidade. Não autoriza render pago,
  publicação social, deploy, merge ou mudanças de banco remoto. A próxima sessão
  deve usar as instruções efetivas de Felipe para execução e autorização financeira.
- Não trocar a referência de voz nem adotar clonagem sem avaliação de amostras e
  origem apropriada. Lipsync animal continua opcional; wav2lip não está aprovado
  para retorno. BK-18 expande a avaliação vocal e não reverte decisões anteriores.
- “Qualquer personagem” é a ambição de extensão. A primeira oferta deve declarar
  elencos/formatos homologados; múltiplos personagens no mesmo plano exigem prova.

### Verificação e persistência desta atualização documental

Esta gravação acrescenta o roteiro de retomada e confirma GLM como modelo da
próxima sessão. Não modifica código, configuração de provedores ou mídia.
Os resultados 76/76, build e standalone registrados abaixo são da auditoria
imediatamente anterior; não foram apresentados como nova execução nesta gravação.
Validação desta atualização: leitura do bloco, diff sem erro, integridade do
histórico/link e conferência de que os diffs de código existentes não mudaram.
Contrato documental: `20260908T150840564745-73a4f6` (small).
Veredito observado: **pass**; governança exit 0. Hashes do histórico e do diff
não documental permaneceram idênticos antes/depois; link da raiz preservado.
Registro fica no arquivo versionado do Studio, acessível pelo link da raiz.
Commit/push não executados nesta atualização local; a revisão dos diffs de código
continua BK-14. Um clone remoto sem esses diffs não reproduz o estado auditado.

## Atualizações — sessão de 09/09/2026 (Pacote 1: recuperação e identidade do job, BK-05 + BK-16)

**Pedido de Felipe:** "comece e não pare até acabar" — aprovação explícita do plano
do primeiro pacote executável (recuperação e identidade do job), executada de forma
autônoma. Sem render pago, deploy ou publicação. Sem gasto em provedores: todos os
testes rodam com mocks/ambiente sem credenciais.

### O que foi implementado (contrato do primeiro pacote, cenário por cenário)

| Cenário de aceite | Estado |
|---|---|
| Duas cenas com o mesmo ID | **Feito.** `runPipelineSchema` rejeita IDs repetidos (refine) antes de qualquer provedor. |
| Reinício após cena concluída | **Feito.** GET reconciliando WORKER_RESTARTED **preserva** intermediários (cleanup removido) e lista predições pagas incertas; checkpoint só é reutilizado após validação ffprobe (`validateSceneArtifacts`). |
| Dois resumes simultâneos | **Feito.** Lease atômico em disco (`acquireResumeLease`, flag 'wx' + renomeação do lease vencido) + `activeRuns` no processo: no máximo um executor; o outro recebe 409 `RESUME_ACTIVE_WORKER`. |
| Resume com conteúdo alterado | **Feito.** `configHash` (sha256 do subconjunto imutável: script/aspect/wardrobe/voiceIds/refs/directorIdea+Snippet/engine) persistido no job; mismatch => 409 `RESUME_CONFIG_CONFLICT`. approval/resumeJobId ficam fora do hash. |
| Painel perde consultas de status | **Feito.** Reconciliação no GET só dispara por `workerInstanceId` diferente (restart real); job ao vivo no mesmo processo não é tocado; lease com TTL 10 min e heartbeat no `updateJob`. |
| Provedor aceitou e processo caiu | **Feito (parcial local, BK-17 continua).** `providerRequests` por cena persistido ANTES do polling; reconciliado como incerto com IDs listados no log. Retry pago não é automático. |
| Falha na montagem/upload | **Feito.** `failureStage` (startup/voice_gate/video_generation/video_poll/download/mux/assembly/delivery/reconciliation); upload com falha => entrega `local` explícita, não "cloud"; pilotos locais não substituem mais falha real quando Replicate está configurado. |

### BK-16 — configuração da interface agora é efetiva

- `characterReference`/`studioReference` por cena deixam de ser descartados pelo
  schema; `characterReference` vira âncora do Kling quando presente (vence a
  canônica), com log explícito quando não canônica. `studioReference` entra no
  `configHash` (identidade da versão), sem mecanismo de geração novo (decisão de
  arte para BK-19/BK-20).
- `voiceIds` (boomer/kev) editados na Engine DNA entram no payload (`page.tsx`) e
  na síntese ElevenLabs; string vazia vira undefined (campo limpo não quebra).
- `page.tsx`: retomada (`failedJobId`) rotaciona a Idempotency-Key (payload de
  resume difere do POST original — antes dava IDEMPOTENCY_CONFLICT em duas cliques).

### Testes

- **Novos:** `tests/resume-policy.test.ts` (hash, decisão de resume, lease entre
  processos, takeover de lease vencido), casos de IDs duplicados/referências/voiceIds
  em `tests/pipeline-checkpoint.test.ts`, validação de mídia real (ffprobe, com
  guard de ausência de ffmpeg p/ CI) em `tests/pipeline-storage.test.ts`.
- **Corrigido o teste que sancionava o comportamento errado:**
  `tools/test-idempotency-standalone.mjs` agora EXIGE checkpoint preservado no
  WORKER_RESTARTED e prova retomada idêntica aceita + conflito de conteúdo 409
  (antes exigia exclusão do checkpoint — verde incompatível com a meta).
- `tools/test-pipeline-idempotency.mjs`: exporta `testedPayload` p/ o standalone.

### Verificação desta sessão (executada, não herdada)

- `npx tsc --noEmit`: OK. `npm run test:unit`: **97/97** (eram 76; +21 novos).
- `npm run build`: OK. `npm run verify:standalone`: OK (91,7 MB, sem .tmp).
- `npm run test:deploy`, `test:security:standalone`, `test:idempotency:standalone`: OK.
- Lint: baseline preexistente mantida (nenhum erro novo; 18 no route.ts eram anteriores).
- Cenários do pacote: 7/7 provados por teste automatizado. NÃO provado aqui: render
  real pago, recuperação com predição incerta contra o Replicate de verdade
  (reconciliação automática é BK-17), carga concorrente real de resumes.

### Arquivos desta sessão

| Arquivo | Alteração |
|---|---|
| `src/lib/resume-policy.ts` | **Novo.** Hash de config, evaluateResume, lease atômico, heartbeat/release. |
| `src/app/api/pipeline/run/route.ts` | Resume com exclusividade/conflito; providerRequests; sem piloto silencioso em produção; failureStage; entrega explícita; GET preserva artefatos. |
| `src/lib/validations.ts` | IDs únicos; characterReference/studioReference/voiceIds efetivos. |
| `src/lib/pipeline-storage.ts` | `validateSceneArtifacts` (ffprobe). |
| `src/app/page.tsx` | voiceIds no payload; rotação de key no resume. |
| `tests/*`, `tools/test-*idempotency*.mjs` | Testes novos e correção do contrato do standalone. |

Escopo do commit desta sessão: apenas os arquivos acima + este HANDOFF. Diffs
preexistentes NÃO tocados por esta sessão (`.env.example`, `package.json`,
`keys/balance`, `video/generate`, `DirectorTerminal`, `architecture/`,
`graphify-out/`, mídias e testes de outras frentes) permanecem fora do commit.
Nos arquivos compartilhados (route.ts, validations.ts, pipeline-storage.ts,
page.tsx, pipeline-checkpoint.test.ts) o commit acumula os diffs preexistentes de
BK-02..BK-05 (já verificados por 76 testes na sessão 08/09) com as mudanças deste
pacote — revisão separada desses diffs continua registrada como BK-14.

### Pendências resultantes

1. **Restante de BK-16:** ~~fala inteira~~ **feito no complemento abaixo**; polling
   com timeout **feito**; falta: fala literal no prompt de vídeo (BK-18).
2. **BK-17:** reconciliação automática de `providerRequests` contra o provedor
   (hoje: IDs conservados e logados, consulta é manual), worker durável, orçamento.
3. **BK-18:** régua vocal (A/B/C cego) — vozes excêntricas dos pilotos são
   requisito artístico do Felipe.
4. BK-06, BK-07..BK-10, BK-19..BK-22 conforme ordem registrada acima.

### Complemento do mesmo turno (trecho aprovado: restante de BK-16)

- **Fala inteira:** `klingDurationForAudio` (editing-policy) dimensiona o clipe
  Kling pela duração REAL do áudio sintetizado (ffprobe): áudio > 5s => clipe de
  10s, com log explícito. O mux `-shortest` deixa de truncar falas longas; sem
  acelerar fala (decisão editorial preservada). Sem medição (legado), cai na
  estimativa do roteiro. Testes incluídos.
- **Polling:** consulta de status no `page.tsx` com `AbortSignal.timeout(15s)` —
  fetch pendurado não acumula consultas sobrepostas nem trava o circuit-breaker.
  Reconexão de job vivo segue sem criar render novo (resume continua manual).
- Fala literal no prompt de vídeo segue em aberto (acoplada à decisão de áudio
  nativo do Kling — BK-18).

### BK-17 — incremento 1 (mesmo turno, sem gasto): reconciliação antes de repetir

- **`src/lib/reconciliation.ts` (novo):** consulta o status da predição paga no
  provedor e decide: SUCESSO => `REUSE` (resultado pago reutilizado, Kling novo
  NÃO lançado); PROCESSING/STARTING => `KEEP_POLLING` (polling retomado sem nova
  cobrança); FAILED/CANCELED => `RELAUNCH` (falha confirmada permite nova
  predição); erro de rede/status estranho => `RECONCILE_UNAVAILABLE`.
- **`route.ts` (Step 1b):** ao retomar um job com `providerRequests` pendentes, a
  reconciliação roda ANTES de qualquer novo lançamento. Resultado incerto
  (indisponível) INTERROMPE o run com `PROVIDER_UNKNOWN` em vez de lançar
  predição nova às cegas — cobrança duplicada evitada por contrato, não por sorte.
- **Ledger de estado por cena:** `sceneStates` (PENDING→AUDIO_READY→VIDEO_READY)
  persistido no job em cada transição; após falha/restart, o estado diz quais
  cenas estão prontas sem depender de varredura de disco.
- **Testes:** `tests/reconciliation.test.ts` (7 casos: REUSE array/string, falha
  confirmada, canceled, keep-polling, rede indisponível, status estranho).
- **Verificação:** tsc OK; **107/107 unitários**; build OK; verify/security/
  idempotency/deploy standalone todos verdes; lint sem erros novos (route.ts
  mantém os 18 preexistentes).
- **Continua em BK-17:** reconciliação na GET de status (hoje só no resume),
  worker durável com fila no banco, orçamento/reserva.

### BK-18 — referência artística do PILOTO integrada à régua (pedido do Felipe)

**Pedido:** revisar os pilotos originais no HD externo (`/Volumes/T5 EVO/BOOMER
AND KEV/Piloto/`) — energia e timbre dos personagens "como deveria ser".

- **Fonte localizada:** `piloto.mp4` (26,4s) + cenas 1–4 (cenas soltas) + projeto
  Premiere. Estrutura mapeada frame a frame: intro → **Boomer solo 2,5–9,5s**
  (gritado, ritmo acelerado, apontando pra câmera, glitch FX) → **Kev solo
  9,5–14,5s** (close estático, deadpan nasal, olhos semicerrados) → two-shot
  banter (Boomer domina, Kev intercala) → logo.
- **Âncoras de referência no player:** `review_frames/regua-vocal/PILOTO-BOOMER.mp3`
  (2,6–9,5s) e `PILOTO-KEV.mp3` (9,6–14,5s), normalizadas -16 LUFS igual às
  amostras cegas, agora em seção própria (verde) no fim do `index.html` para
  comparação direta A/B de ouvido.
- **Perfil objetivo (mix, não voz isolada):** Boomer -34,7 LUFS/LRA 1,7 vs Kev
  -37,3 LUFS/LRA 1,3 no mesmo mix — Boomer ~2,6 dB acima, dinâmica apertada nos
  dois (entrega constante). Limite declarado: piloto NÃO tem pista de voz isolada
  (só `.PRV` do Premiere); timbre piloto-vs-TTS é julgamento de OUVIDO — não
  inventar métrica que a análise não isola.
- **Documento:** `review_frames/regua-vocal/PILOTO_REFERENCIA.md` — perfil de
  energia/timbre por personagem, lei do contraste (Boomer 11/10 vs Kev 2/10) e o
  caminho de fechamento da régua.
- **Ferramenta atualizada:** `regua-vocal.mjs` agora inclui as âncoras do piloto
  no player gerado (seção `REFERENCES`).

### BK-18 — incremento 1 (AUTORIZADO por Felipe, teto US$1–3): amostras da régua geradas

- **Ferramenta:** `tools/regua-vocal.mjs` — gera as amostras da régua de forma
  determinística e idempotente (`--skip-existing` não re-gasta; `--tts-only` pula
  a rota paga). Saída FORA do git: `review_frames/regua-vocal/`.
- **14 amostras geradas e normalizadas (-16 LUFS, julgamento justo sem viés de
  volume):** 12 TTS (6 falas × rotas B/C) + 2 clipes Kling nativo (1 por
  personagem — leitura direcional; o set completo de 6 clipes A custa ~US$3
  adicionais e só com reforço de orçamento).
  - **Rota B (TTS atual):** `voiceSettingsFor` canônico dos packs (idêntico ao
    pipeline em produção).
  - **Rota C (TTS dirigido):** direção revisada por emoção (ex.: EXPLOSIVE
    stability 0.20/style 0.90; RESIGNED 0.70/0.30) — mesmo modelo e voz, muda só
    a direção, isolando a variável.
  - **Rota A (Kling nativo):** `generate_audio:true` + fala literal no prompt +
    âncora canônica. Áudio REAL confirmado (AAC, mean ~-20dB, não silêncio).
- **Julgamento às cegas pronto para o Felipe:** `review_frames/regua-vocal/
  index.html` (player com S01–S14 embaralhados, critérios de julgamento na tela).
  O mapa cego está em `CHAVE.json` — abrir SOMENTE depois do julgamento. Critérios:
  identidade do personagem, excentricidade, humor, inteligibilidade, timing.
- **Gasto real:** 2 clipes Kling + ~500 chars TTS — dentro do teto autorizado.
- **Pendente do BK-18:** julgamento do Felipe escolhe a rota vencedora; repetir a
  vencedora em mais cenas; régua final aprovada entra como parâmetro canônico.

### Descobertas de ambiente desta sessão (não estava escrito em lugar nenhum)

1. **`brew install ffmpeg-full` QUEBRA o ffmpeg/ffprobe padrão do Homebrew:** o
   ffmpeg-full atualiza o x265 e o binário 8.1.2 fica sem `libx265.216.dylib`
   (dyld abort em qualquer invocação). Reparo: `brew upgrade ffmpeg` (8.1.2 →
   9.0.1_1, religado ao x265 atual). O ffmpeg 9.0.1 padrão CONTINUA sem libass —
   o burn-in de legendas usa a detecção por filtro (ffmpeg-full), que segue
   correta. **Correção de registro:** os "2 testes skipped" da sessão anterior
   NÃO eram limitação de CI — era o ffprobe local quebrado por isso. Hoje:
   **121/121, 0 skip**.
2. **API raw do Replicate exige `version`, não `model`:** `predictions.create`
   com `model:` falha com 422 ("version is required") quando se chama a REST
   direta; o SDK oficial resolve model→versão. A régua usa o SDK.
3. **A chave ElevenLabs "RESTRICTED" da tela de keys é só para LEITURA de
   assinatura** — síntese TTS funciona normalmente. O status RESTRICTED na UI
   não significa que o TTS quebrará.

### BK-18 — RÉGUA CANÔNICA FIXADA e provada em render real (09/09)

**Felipe confirmou (2ª resposta): S14 É a voz do Kev — os candidatos c1/c2/c3
ficam supérfluos.** Régua canônica da dupla = **áudio nativo do Kling**
(S13 Boomer + S14 Kev), agora padrão do pipeline (`voiceMode: 'kling_native'`).

**Render real de validação (autorizado, ~US$0,70):** job
`babbc15d-afdf-445b-bc29-bed547807852`, 2 cenas 9:16, modo nativo.
- **QC independente aprovado:** fala do Kling audível nas duas cenas (mean
  -18,8 dB / max -1,9 dB), **-15,3 LUFS** integrado (faixa de plataforma),
  9,73s, **legendas burn-in visíveis em todos os frames** (5 cues, spec
  canônica, quebra em 2 linhas correta), entrega **cloud** confirmada,
  `sceneStates` VIDEO_READY nas duas cenas, sem `failureStage`.
- Artefato: `review_frames/regua_native_final.mp4` (9 MB) para revisão do
  Felipe.
- **Achados de qualidade (conhecidos, BK-16/19):** drift de figurino — texto da
  regata do Boomer saiu ilegível ("IMPALS") e o enquadramento do Kev abriu no
  fim da cena (KEV_CU → wide). Mitigação já documentada: referência canônica por
  tomada + explicitar figurino (ControlNet não disponível no Kling).
- **Status BK-18: FECHADO** — régua canônica fixada (nativo do Kling) e provada
  ponta-a-ponta. A pergunta dos candidatos c1/c2/c3 ficou superada pela resposta
  de Felipe; os arquivos continuam no player como referência inofensiva.

### BK-18 — veredito às cegas e mudança de rota de voz (registro da decisão)

**Julgamento às cegas recebido:** Boomer = **S13**, Kev = **S14** — ambos da
**rota A (áudio NATIVO do Kling)**. Âncora verde do Boomer "certa"; âncora do
Kev "errada" (o close 9,6–14,5s do piloto é tomada de REAÇÃO com voz do Boomer
por cima — a fala real do Kev está no banter).

1. **Régua resolvida: a voz canônica da dupla é o áudio nativo do Kling.** As
   vozes excêntricas que o Felipe sentia falta vêm da atuação nativa do modelo,
   não do TTS.
2. **Âncora do Kev corrigida:** substituída por 3 candidatos do banter
   (`PILOTO-KEV-c1/c2/c3` = 17,3–19,0 / 19,0–20,9 / 20,9–22,9s) no player — o
   Felipe confirma qual contém a voz certa (30 segundos de escuta).
3. **Pipeline implementado (`voiceMode`):**
   - `runPipelineSchema`: `voiceMode: 'kling_native' | 'elevenlabs'`, **default
     `kling_native`** (veredito da régua). Entra no `configHash` (resume com modo
     diferente = conflito explícito; jobs legados conflitam por design).
   - Modo nativo: fala LITERAL no prompt (`SPEECH: ... exactly this line`),
     `generate_audio: true` nos dois lançamentos, VOICE_GATE de TTS não roda
     (US$0 de ElevenLabs), mux preserva o áudio do Kling com `-c copy` (o
     `anullsrc` antigo trocaria a fala por silêncio).
   - **QC de fala audível:** após download, ffprobe+volumedetect exigem áudio
     com mean > -60dB. Clipe mudo = degradação COM AVISO: fallback TTS se
     houver chave; sem chave → `VOICE_MISSING_NATIVE` (fail explícito, resume
     re-renderiza a cena). Nunca entrega muda "com sucesso".
   - `ttsForScene` extrai a síntese (gate + fallback compartilham o mesmo
     contrato); `voiceIds` da UI continuam válidos no modo elevenlabs/fallback.
4. **Correções colaterais provadas pelos testes:**
   - Sem `SUPABASE_SERVICE_ROLE_KEY` o registro do episódio é PULADO com aviso
     (antes: chamada fútil degrada para anon e o RLS rejeita — audit finding 9
     eliminado no caminho do pipeline).
   - Guarda do teste standalone agora mira assinaturas de chamada
     (`api.replicate.com` etc.), não prosa de mensagens de erro.
5. **Verificação:** tsc OK; **122/122 unitários**; build OK; idempotency/
   security/deploy/verify standalone todos verdes; lint na baseline.

**Pendências BK-18:** Felipe confirma qual `PILOTO-KEV-c*` tem a voz certa →
régua canônica fixada nos packs. Primeiro render REAL em modo nativo valida a
fala integral dentro dos clipes (a régua teve 2/2 sucesso, mas consistência em
lote precisa do render autorizado).

### BK-17 — incremento 2 (mesmo turno): reconciliação no GET de status

- **`reconcileProviderRequests` (lib):** lote que reconcilia todas as predições
  pendentes e devolve ação por cena (REUSE/KEEP_POLLING/RELAUNCH/UNAVAILABLE +
  detalhe).
- **GET `/api/pipeline/run?id=`:** na reconciliação de WORKER_RESTARTED, se existe
  `REPLICATE_API_TOKEN`, cada predição paga é consultada AGORA e o resultado entra
  no log do job (`🔎 RECONCILED scene:X => REUSE (url)` etc.). O operador vê o
  destino do dinheiro pago no próprio status, sem retomar. Sem credencial,
  mantém o aviso PREDICTIONS UNCERTAIN. Falha de consulta nunca quebra o status.
- **Testes:** +3 casos (cliente nulo, lote com as 4 ações, entrada sem predictionId).
- **Verificação:** tsc OK; **110/110 unitários**; build OK; verify/security/
  idempotency standalone verdes; route.ts mantém baseline de lint (18 preexistentes).
- Worker durável com fila no banco segue bloqueado para sessões autônomas: exige
  migração no banco remoto (autorização do Felipe).

### BK-06 — 1440px e legendas (mesmo turno; legendas eram o item principal)

**Auditoria 1440px no browser (dev limpo, sem auth trap):** 8 telas + 2 modais
percorridos, capturas em `review_frames/bk06_1440_*.png`. Zero overflow horizontal
(medido). Achados e estado:

1. **Nav truncava "COMMERCIAL"** em 1440px (`COMMER...`) — CORRIGIDO: tipografia
   progressiva (`text-[11px]/xs/sm` + tracking/padding responsivos por breakpoint);
   verificado em captura nova (`bk06_1440_nav_fixed.png`).
2. **Escape não fechava modais** — CORRIGIDO: handler global (ESC fecha modal
   ativo; sem modal, fecha menu mobile), padrão WAI-ARIA; provado no browser.
3. **`grainy-gradients.vercel.app/noise.svg` 404** (dependência externa de textura)
   — MANTIDO (cosmético, sem quebra funcional); pendência menor documentada.
4. Timeline/DNA/Library/Compliance/Keys: layout interno aprovado sem sobreposição.
5. **Legendas: confirmado que NUNCA existiram no render** (nenhum SRT/ASS/drawtext
   no código) — a spec do AGENTS.md (branco, contorno 3px, keyword #FF5F1F,
   centro-inferior) estava só no papel.

**Legendas implementadas (burn-in de verdade):**

- **`src/lib/captions.ts` (novo):** gerador ASS conforme spec — fonte pesada
  (Montserrat Black com fallback), PrimaryColour branco, Outline 3px preto,
  Alignment 2 (bottom-center), margens de safe area mobile (10% lateral, 230px
  inferior em 1080x1920), keyword em override tag laranja, escape de texto.
- **`route.ts`:** cues derivados do roteiro + durações REAIS dos clipes (ffprobe),
  fala dividida em blocos ~7 palavras por intervalo; `.ass` gravado por job;
  burn-in num único passo `subtitles=` sobre a montagem final; legenda é
  acabamento — falha na geração NUNCA quebra o render (log de aviso).
- **Descoberta crítica de ambiente (não estava escrito em lugar nenhum):** o
  ffmpeg padrão do Homebrew (8.1.2, 489 filtros) NÃO TEM libass — filtro
  `subtitles` ausente. `ffmpeg-full` (brew) tem. O código detecta binário capaz
  (FFMPEG_PATH > ffmpeg-full paths > ffmpeg no PATH, cache por processo) e degrada
  com aviso explícito em vez de quebrar o render. `brew install ffmpeg-full`
  executado nesta sessão (binário local 9.0.1 com libass).
- **Prova visual:** MP4 1080x1920 gerado com burn-in real (`review_frames/
  bk06_caption_burnin_sample.png`): legenda centro-inferior, contorno preto,
  keyword destacada — spec cumprida.
- **Testes:** `tests/captions.test.ts` (6 casos: estilo/outline/margens, keyword
  highlight, escape de texto hostil, cue inválido descartado, timestamps).
- **Verificação:** tsc OK; **116/116 unitários (2 skipped: exigem ffprobe
  indisponível em CI)**; build OK; verify/security/idempotency/deploy standalone
  verdes; lint sem erros novos (route.ts mantém 18 preexistentes).
- **Pop-in animado:** ver complemento BK-14 abaixo (implementado depois).

### BK-14 concluída + refinamentos BK-06 (mesmo turno)

**BK-14 — diffs preexistentes revisados e commitados (5 commits, cada frente com
prova):** árvore de trabalho limpa; restam sem commit apenas `graphify-out/`
(mapa local, não precisa de git) e `public/latest_episode.mp4` (mídia, fora do
commit por política).

| Commit | Frente | Prova |
|---|---|---|
| `d468022` | balance: taxonomia RESTRICTED/RATE_LIMITED/OFFLINE + percent null-safe | `tests/balance-connection.test.ts` (na suite verde) |
| `c363ed0` | DirectorTerminal: cancelamento/timeout 20s/toast em trends | `tests/trends-region.test.ts` (na suite verde) |
| `f95f775` | `check:connections` — diagnóstico read-only + `architecture/local-connections.md` | ferramenta revisada (sem segredos na saída; Supabase URL validada) |
| `9a8dabe` | video/generate: webhook não autenticado removido (status via `/api/render/status`, confirmado existente) + `.env.example` documenta `ANTHROPIC_API_KEY`/`SCRIPT_MODEL` (consumidos por `api/ai/script`) | leitura de rotas |
| `6d0ed4c` | `public/watch.html` — player 9:16 standalone | código pequeno, mídia `.mp4` fica fora do git |

**BK-06 refinamentos:**
- **Pop-in das legendas implementado** (por cue: escala 82→100 em 90ms via `\t()`
  — mais simples que karaoke tags por palavra; a leitura anterior que superestimou
  o custo foi corrigida). Teste novo; **117/117**.
- **`noise.svg` 404 eliminado:** asset local `public/assets/noise.svg`
  (feTurbulence, mesma técnica) substitui as 6 referências à URL externa morta;
  console do browser em **0 erros** na verificação. 2 referências restantes estão
  em `page_legacy_2024.tsx_backup` (código morto não compilado — mantido, não
  apagado sem autorização).
- **Verificação:** tsc OK; build OK; verify/security/idempotency/deploy standalone
  verdes; `noise.svg` local responde 200.

### Pendências resultantes (atualizadas)

1. **BK-17 (restante):** worker durável com fila no banco, orçamento/reserva —
   exige migração no banco remoto (autorização do Felipe).
2. **BK-18:** régua vocal (A/B/C cego) — geração paga de amostras + julgamento de
   gosto do Felipe; fala literal no prompt acoplada a essa decisão.
3. **BK-06 residual:** conferir burn-in de legendas num render REAL pago (a prova
   atual é fixture local) — acoplar ao próximo render autorizado.
4. BK-19..BK-22 conforme ordem registrada acima (BK-19 pode começar sem gasto).

### BK-19 inc.2 — UI lendo do registry + voz por pack (mesmo turno)

- **`CAST = castList()`** substitui o import estático `CHARACTERS` em `page.tsx`
  (15 pontos) e `DNAPanel.tsx` (2 pontos) — pack novo registrado aparece em TODA
  a interface (Engine DNA, seletores de personagem, fallbacks de referência)
  sem editar o Studio. Ordem de registro preservada (boomer/kev primeiro).
- **`voiceIds` por pack:** init da UI deriva do registry (localStorage
  `BK_VOICE_<ID>`; boomer/kev mantêm as chaves existentes), payload envia o
  registro completo, schema aceita `z.record` por pack, `ttsForScene` resolve a
  voz do pack dinamicamente (sem cast de duo).
- **Testes:** 124/124 (castList ordenado, voiceIds por pack no schema).
- **Verificação:** tsc OK; build OK; idempotency/security/verify standalone
  verdes.
- **Regressão a observar no próximo uso:** Engine DNA em 1440px com >2 packs
  (layout de duas colunas pode precisar de wrap — não testado visualmente com
  3+ packs; fixture de teste cobre lógica, não layout).

### BK-17 — contrato durável pronto (aguardando autorização de banco remoto)

- **`supabase/migrations/20260909000001_durable_jobs.sql`:** render_jobs +
  scene_jobs (fila transacional no Postgres existente, decisão da auditoria:
  medir antes de adicionar Redis/n8n). Lease com prazo espelhando o lease local,
  provider_request_id persistido antes do polling, índices por status.
  **RLS sem políticas públicas** (service role só — isolamento por tenant é
  BK-21 e ampliará as políticas).
- **NÃO APLICADO** — migração no banco remoto exige autorização explícita do
  Felipe. Aplicável com: `supabase db execute` (ou via MCP com confirmação).
  O worker durável só entra em código após a tabela existir (contrato antes de
  código).

### BK-19 — incremento 1 (mesmo turno): elenco como dado, não código

- **`src/lib/cast-registry.ts` (novo):** registry de `CharacterPack` (contrato do
  personagem: identidade visual, atuação, voz, âncora, figurino) com
  `registerCharacter`/`resolveCharacter`/`isRegisteredCharacter`. Elenco canônico
  (boomer/kev) semeado dos MESMOS objetos de `CHARACTERS` — identidade de
  referência preservada para quem importa `CHARACTERS` direto (page.tsx etc.).
- **Schema validado pelo registry:** `characterIdSchema` deixou de ser
  `z.enum(['boomer','kev'])` — agora aceita qualquer pack registrado (regex de id +
  refine no registry). Vale para `runPipelineSchema`, `renderSchema` e
  `voiceSchema`.
- **`actingStyle` no pack:** o prompt engine não crava mais `boomer/kev` na
  direção de atuação — boomer declara `hyper`, kev declara `deadpan` nos dados;
  pack novo declara o próprio tom. Comportamento idêntico para o elenco atual.
- **`route.ts`:** `CHARACTERS.find` substituído por `resolveCharacter` nos 3 pontos
  (prompt, voice gate, launch).
- **Aceite provado por teste:** um pack `roo_solo` (wombat, deadpan, figurino
  próprio) registrado no teste passa por schema, gera prompt com o DNA/figurino/
  atuação DELE (sem vazamento do Boomer) e é aceito no `voiceSchema` — sem editar
  engine. `tests/cast-registry.test.ts` (4 casos).
- **Verificação:** tsc OK; **121/121 unitários (2 skip)**; build OK; todos os
  standalone verdes; lint na baseline (18 preexistentes no route.ts).
- **BK-19 restante (incrementos seguintes):** UI (DNAPanel/seleção) lendo do
  registry em vez de `CHARACTERS[0]/[1]`; `voiceIds` do schema aberto para ids de
  pack; ShowProfile (estúdio/shot vocabulary por show); dois elencos adicionais
  HOMOLOGADOS (arte nova — passa pelo Open Design/Gestor).

### Pendências resultantes (atualizadas)

1. **BK-18 — DECISÃO DO FELIPE (bloqueia o ritmo):** ouvir `review_frames/regua-vocal/index.html`
   (14 amostras cegas) e escolher a rota vencedora; depois reproduzir a vencedora
   em mais cenas e fixar a régua canônica. Set completo da rota A (6 clipes Kling)
   custa ~US$3 adicionais se a leitura de 2 amostras não bastar.
2. **BK-17 (restante):** worker durável com fila no banco (migração remota —
   autorização), orçamento/reserva. Reconciliação no GET já feita.
3. **BK-19 inc.2:** UI lendo do registry + voiceIds por pack (parado p/ aprovação
   — muda a tela que o Felipe usa).
4. BK-20..BK-22 conforme ordem registrada. Conferir burn-in de legendas no
   próximo render real autorizado (BK-07/BK-06 residual).

## Auditoria e plano de evolução — 09/09/2026

### Objetivo refinado e limites desta sessão

Transformar o Studio em uma fábrica de vídeos com personagens reconhecíveis,
atuação divertida, qualidade verificável e custo controlado; depois oferecer a
mesma engine como produto white label para elencos homologados. GLM-5.3-Flash é
a preferência de Felipe para direção/orquestração em volume. Viralidade deve ser
medida em audiência real; nenhum modelo ou nota interna a garante.

FGSS Brain acionado pela skill `fgss-brain`, classificado `large`, contrato
`20260908T145625560100-373e89`. VLAEG aplicado ao plano, Graphify atualizado sem
LLM e consultado, crítica independente de SaaS realizada. Sem reescrita do core,
render pago, acesso autenticado a provedores, deploy, publicação, commit ou push.
O relógio do contrato produziu ID UTC de 08/09; este registro segue a data de
continuidade do ambiente, 09/09. Não usar a data do ID como prova de ordem entre sessões.

Premissas de planejamento ainda não confirmadas: primeira escala de 20 vídeos
aprovados/dia, 30–60s, 9:16 prioritário e 16:9 homologado; primeira oferta como
produção gerenciada para poucos clientes. Perguntas opcionais sobre volume e
modelo comercial enviadas a Felipe. São cenários, não metas comerciais aprovadas.

### Evidências e descobertas novas

1. **Recuperação contraditória:** `src/app/api/pipeline/run/route.ts:895` detecta
   worker diferente e `:909` chama cleanup, apagando intermediários. O teste
   `tools/test-idempotency-standalone.mjs` exige explicitamente que esse áudio
   desapareça. Isso conflita com a promessa recente de retomada de BK-05.
2. **Retomada sem identidade nem exclusão:** POST aceita job não concluído,
   regrava PROCESSING e dispara worker sem comparar roteiro/aspect/voz/referência
   originais; a reserva exclusiva de idempotência só é criada no ramo de job novo.
   Dois resumes podem concorrer; o código permite esse caminho, carga concorrente
   ainda não foi executada. Checkpoint usa existência/tamanho, não conteúdo válido.
3. **Predições em memória:** IDs das predições Kling ficam em `scenesToProcess`,
   sem persistência estruturada por cena. Uma queda após cobrança e antes do
   download deixa recuperação dependente de reconciliação ainda não implementada.
4. **Falha pode virar vídeo errado:** catches da pipeline copiam pilotos locais
   em caso de falha e continuam para COMPLETED. Upload pode falhar e resultar em
   URL local; o cliente ainda exibe PRODUCTION_READY. Para serviço interno pode
   haver entrega local explícita; para produto cloud isso não prova entrega durável.
5. **Configuração exibida não equivale à executada:** page.tsx envia
   characterReference/studioReference, mas runPipelineSchema os remove. voiceIds
   editados na interface não entram no payload; a execução usa CHARACTERS estático.
   Diagnóstico executável confirmou `customReferenceSurvivesValidation:false`.
6. **IDs repetidos aceitos:** diagnóstico executável confirmou
   `duplicateSceneIdsAccepted:true`. Como os arquivos são endereçados por job/cena,
   colisões podem reutilizar ou sobrescrever material da cena errada.
7. **Voz nativa deliberadamente desativada:** Kling recebe generate_audio:false
   em ambos os lançamentos; a montagem mapeia a faixa ElevenLabs por cima. O prompt
   de vídeo não inclui a fala literal. Restaurar áudio nativo exige contrato próprio
   e direção da fala, não apenas trocar um boolean. Já existe modulação emocional
   ElevenLabs em characters.ts; não presumir que aumentar style resolve a atuação.
8. **SaaS não demonstrado:** schema.sql não possui tenant/proprietário nos episódios
   e define SELECT USING(true) para episódios/cenas; proxy usa Basic Auth global.
   Exclusão por UUID usa service role sem propriedade. São fatos do código/schema
   local; políticas do banco remoto não foram inspecionadas nesta sessão.
9. **Sucesso de persistência ambíguo:** querySupabase retorna null sem configuração,
   e chamadores podem tratar isso como sucesso; delete responde success:true mesmo
   nesse caminho. Credencial privilegiada ausente também degrada para anon.
10. **Automações parcialmente simuladas:** /api/cron/agent afirma geração com passos
    comentados; callback mantém Map e apenas comenta o despacho seguinte. Isso não
    invalida o pipeline real, mas impede vender esses endpoints como automação pronta.
11. **White label restrito à dupla:** validações, roteiro, figurino e enquadramentos
    contêm boomer/kev fixos. CHARACTERS configurável em arquivo não equivale a
    cadastrar outro elenco sem alterar código.
12. **Julgamento editorial incompleto:** LOOP_GATE permite UNJUDGED só em log;
    resposta contendo PASS e FAIL cai no ramo PASS. Prompt ainda mistura contagem
    rígida de oito cenas com instrução final de contagem livre. Texto externo deve
    permanecer dado, e decisões do juiz devem usar resultado estruturado validado.
13. **Duração e fala:** duração Kling é escolhida por estimativa (5/10s) e mux usa
    -shortest. Falas maiores que o vídeo podem ser cortadas. Medir áudio e planejar
    cenas por duração real antes do render; não acelerar fala sem decisão editorial.
14. **Limite da auditoria anterior:** um episódio de duas cenas/12,3s não comprova
    temporada, 30–60s, dois formatos, escala ou retenção. Não houve nova escuta nem
    nova revisão visual nesta sessão. A preferência vocal relatada por Felipe é
    requisito criativo; sua causa perceptiva ainda precisa de comparação controlada.

### Novas pendências — execução ainda proposta

| ID | Escopo | Aceite verificável |
|---|---|---|
| BK-16 | Integridade da pipeline e verdade dos estados | Sem piloto automático em produção; erros explícitos; referências/vozes efetivas; IDs únicos; fala inteira; entrega cloud confirmada separada de render local. |
| BK-17 | Worker e persistência duráveis | Jobs/cenas e IDs de provedor persistidos; lock com prazo e heartbeat; retomada após reinício; custos incertos reconciliados antes de repetir. |
| BK-18 | Identidade vocal e atuação | Comparação cega de Kling nativo, TTS atual e TTS dirigido; régua de Boomer/Kev aprovada por Felipe; manutenção do contraste e das pausas cômicas. |
| BK-19 | Contrato reutilizável de personagem/elenco | Boomer & Kev + dois elencos adicionais, incluindo solo e dupla, operam sem editar engine; preview e render usam mesma versão aprovada. |
| BK-20 | GLM-5.3-Flash como diretor controlado | Endpoint/model ID/limites validados no provedor escolhido; benchmark local; schema validado; ferramentas permitidas; teto de custo; decisões auditáveis; sem autonomia financeira irrestrita. |
| BK-21 | SaaS e oferta white label | Identidade individual, papéis, isolamento de banco/storage/jobs/custos, credenciais protegidas, quotas, cobrança reconciliada, onboarding e suporte testados. |
| BK-22 | Qualidade em lote e aprendizado editorial | Custo por vídeo aprovado, falhas/retries, latência, intervenção e métricas reais de audiência; lote de aceitação e rollback operacional. |

### Plano por fases, dependências e prova

**Fase 0 — baseline e contrato (1–2 dias úteis).** Preservar diffs existentes,
mapear rotas realmente usadas e fixtures dos pilotos; definir sucesso técnico,
aprovação artística e entrega comercial como estados diferentes. Criar casos de
regressão dos achados antes de refatorar. Reconciliação de BK-07: já há um render
pago registrado, mas A/B escolhido e ambos os formatos ainda precisam de prova.

**Fase 1 — corretude e recuperação local (3–5 dias).** BK-05/BK-16: rejeitar IDs
repetidos; impedir resume de worker ativo; comparar hash da configuração imutável;
preservar artefatos válidos após restart; eliminar substituição silenciosa por
pilotos; propagar configuração efetiva da interface; distinguir falha de upload;
retirar respostas de sucesso de automações ainda simuladas já nesta fase.
Aceite: erros injetados em voz, vídeo, download, mux e storage produzem estados
verdadeiros e não publicam material antigo. Corrigir o teste que hoje exige apagar
checkpoint no restart. Polling deve reconectar ao job ativo, sem disparar resume
automaticamente apenas porque o cliente perdeu contato; timeout/cancelamento
evitam fetch pendurado e sobreposição de consultas.

**Fase 2 — atuação e qualidade audiovisual (3–5 dias, sobreposta à fase 1).**
Inventariar pilotos e amostras existentes; Felipe escolhe referências canônicas.
Comparar seis falas, três de cada personagem, cobrindo explosão, sarcasmo,
hesitação, reação e punchline. A = Kling nativo dirigido; B = ElevenLabs atual;
C = ElevenLabs com direção revisada. Fixar texto, normalizar volume de escuta e
cegar rótulos; julgar identidade, excentricidade, humor, inteligibilidade, sotaque,
timing e consistência. Depois repetir a opção vencedora em mais cenas. Gerar
amostras novas apenas com orçamento específico autorizado. Clonagem opcional
depende de origem/permissões apropriadas e não garante reproduzir atuação.
Medir duração real, evitar cortes de fala, verificar figurino desde o primeiro
frame, captions legíveis e ambos os formatos. Gates de arte seguem Open Design
e o Gestor de Motion; aprovação de gosto é de Felipe. Sem restauração de wav2lip.

**Fase 3 — fábrica interna durável (5–8 dias).** Extrair gradualmente submissão,
provedores, montagem e status da rota de 920 linhas. Manter Next.js como painel/API,
worker Node/FFmpeg separado e Postgres/Supabase como estado durável. Primeiro avaliar
fila transacional no banco existente; Redis/n8n/microserviços adicionais só se
medição justificar. Persistir providerRequestId antes de polling, reservar orçamento,
aplicar concorrência limitada por provedor e operação, backoff e reconciliação de
resultados incertos. Object storage guarda checkpoints versionados; disco é cache.
Adicionar expiração e limpeza que preservem trabalho ativo/incerto. Aceite: reinício
do worker e indisponibilidade temporária não exigem repetir cenas já faturadas;
reconciliação suspende jobs ambíguos, em vez de prometer exactly-once externo.

**Fase 4 — configuração reutilizável e GLM (5–8 dias).** Centralizar CharacterPack,
Cast, ShowProfile e RenderSpec; substituir enums e regras específicas por dados
validados. Compartilhar prompt entre preview/PDF/render. Dividir page.tsx (2.678
linhas nesta inspeção) por configuração, timeline e ciclo de job, sem redesign
global. Integrar adaptador GLM e usar contrato estruturado para roteiro, direção e
avaliação. Benchmark proposto: 30 briefs representativos; medir schema, retrabalho,
humor julgado às cegas, latência e custo real. Orquestrador só chama ferramentas
permitidas e nunca fornece credenciais ou comandos shell. Notícias são conteúdo
não confiável, incapaz de mudar políticas. Juiz indisponível = REVIEW_REQUIRED.
Aceite: dois novos elencos sem mudança de engine e GLM atendendo contrato antes
de controlar lotes; manter comparação com a baseline atual durante homologação.

**Fase 5 — SaaS comercial (10–15 dias).** Tenant/membros/papéis; autorização em
cada operação; RLS por tenant; storage privado e URLs temporárias; auditoria;
credenciais de provedor no servidor; quotas, orçamento/reserva/consumo e cobrança
consistentes. Definir branding, domínio, idioma, contrato de suporte e onboarding
da oferta. Remover sucesso simulado de rotas expostas. Aceite: dois clientes não
conseguem consultar, baixar, retomar ou excluir conteúdo um do outro; webhooks e
cobrança repetidos não duplicam créditos/débitos. Verificar restauração de backup.

**Fase 6 — aceitação em volume e beta (5–10 dias, parcialmente sobreposta).**
Começar com simulação de 100 jobs e falhas controladas; depois lote real limitado
ao orçamento autorizado, incluindo roteiro completo e múltiplos elencos. Metas
propostas, não resultados: zero mistura entre clientes, nenhuma cobrança duplicada
detectada/reconciliação de incertezas, >=95% conclusão técnica no lote real e >=90%
aprovação artística sem correção manual. Definir SLA de latência só após medir p50/
p95, limites de provedor e taxa de retrabalho. Fazer observação de sete dias em
volume inicial aprovado. Primeiro publicar com aprovação; automatizar por política
quando operação e aprovação editorial estiverem homologadas.

### Contratos propostos antes de implementação (VLAEG)

- **Visão:** vídeo aprovado e entregue, não apenas arquivo renderizado; régua dos
  pilotos + parâmetros de custo/volume definidos pelo negócio.
- **Link:** provedores atuais identificados no código; acesso, quotas e preços
  vigentes deverão ser medidos com credenciais na fase de implementação. Nesta
  análise não houve handshake autenticado nem consumo de geração.
- **Arquitetura/dados:** Tenant -> Project/Show -> Cast/CharacterPack(version) ->
  Episode/Script(version) -> RenderJob -> SceneJob -> Artifact + CostEvent.
  RenderJob captura tenantId, projectId, scriptVersion, castVersion, aspect,
  voiceMode, budgetLimit/currency, approvalId, inputHash e idempotencyKey.
  SceneJob registra sceneId único, status, inputHash, provider/model/requestId,
  tentativas, lease/heartbeat e artefatos com checksum/duração. Approval identifica
  ator, escopo e orçamento aprovados; não confiar em boolean enviado pelo cliente.
- **Invariantes:** conteúdo aprovado é imutável; mudança cria versão e invalida
  somente dependentes; identidade do tenant vem da sessão autorizada; worker ativo
  tem exclusividade por job; resultados incertos são reconciliados antes de retry;
  dinheiro/estados/permissões são regras de código; GLM decide dentro dessas regras.
- **Estados propostos:** DRAFT -> REVIEW_REQUIRED -> APPROVED -> QUEUED ->
  RUNNING -> QC_PENDING -> READY -> DELIVERED. FAILED_RETRYABLE, FAILED_FINAL,
  CANCELLED e PROVIDER_UNKNOWN têm ações próprias. Falha de rede do painel não
  altera automaticamente estado do worker. READY requer QC; DELIVERED requer
  persistência e acesso confirmados no destino contratado.
- **Estilo:** preservar atuação e identidade; mudanças visuais futuras passam
  pelo fluxo Open Design/Gestor. Esta sessão não produziu nem aprovou UI.
- **Gatilho:** submissão por operador primeiro; batch limitado depois; publicação
  automática somente sob contas, políticas e orçamento autorizados.

### Notas e prazo estimados — julgamento, não garantia

| Dimensão | Nota atual | Fundamentação |
|---|---:|---|
| Engine de vídeo orientada a conteúdo viral | 5/10 | Pipeline existe, mas recuperação, fidelidade de configuração e QA impedem confiança em lote; audiência não medida. |
| SaaS profissional | 3/10 | Basic Auth e schema de operador único; isolamento/cobrança/onboarding não demonstrados. |
| White label para novos elencos | 2/10 | Dados e contratos ainda fixam Boomer/Kev; precisa homologação por perfil. |
| Produção em massa dirigida por GLM | 2/10 | GLM ainda não integrado e worker não durável; não é avaliação da capacidade do modelo. |

10/10 significaria satisfação com critérios de aceite e evidência para um escopo
definido, nunca garantia de viralidade, universalidade ou ausência de incidentes.
Não atribuir nota perceptiva às vozes sem escuta comparativa nesta sessão.

Faixas cumulativas desde início efetivo: produção assistida estabilizada 1–2
semanas; fábrica interna com lotes/GLM homologados 3–5; beta gerenciado white
label 5–7; SaaS self-service comercial 8–12. Cenário: uma pessoa de engenharia
dedicada com agentes, revisão criativa de Felipe, credenciais/orçamento disponíveis,
escopo inicial limitado e sobreposição possível de áudio, integração e QA. Trabalho
intermitente, muitos idiomas/personagens ou aprovação lenta ampliam as faixas.
Prazo comercial não se deriva do tempo de um único render.

Vender primeiro perfis homologados (solo/dupla em formatos validados), não
“qualquer personagem” sem limites. Custear por vídeo aprovado: todas as gerações
incluindo descartes + voz + LLM + compute/storage/transferência + revisão/suporte,
divididos pela quantidade aprovada. Não reutilizar US$3–6 históricos como orçamento
vigente sem conciliação. Medir retenção, conclusão, replays e compartilhamentos
quando houver publicação e acesso real aos dados.

### Fontes e provas desta sessão

- Fonte primária GLM: https://huggingface.co/zai-org/GLM-5.3-Flash confirma o modelo
  e multimodalidade. Guia docs.z.ai específico falhou ao abrir; disponibilidade,
  preço, identificador e quotas da conta ainda não validados. A model card descreve
  reasoning_effort low/high/max com max padrão; configurar explicitamente somente
  após conferir suporte do endpoint e medir qualidade/custo.
- Fonte do provedor: https://replicate.com/kwaivgi/kling-v2.6 documenta áudio
  nativo e fala no prompt. Capacidade declarada não prova consistência nesta dupla.
- `npm run test:unit`: exit 0, 76/76. `npm run build`: exit 0, 25 páginas/rotas
  geradas. `npm run test:idempotency:standalone`: exit 0; o teste reproduz a
  remoção do checkpoint no restart, portanto verde não significa requisito correto.
- `npm run verify:standalone`: exit 0, 91,7 MB, sem .tmp no artefato.
- Diagnóstico de schema: IDs repetidos aceitos e referência removida. Primeira
  tentativa bloqueada por sandbox EPERM do pipe tsx; repetição aprovada passou.
- Graphify atualizado/consultado; avisos de 25 arquivos sem nós e parser SQL
  ausente. Schema SQL e caminhos críticos conferidos diretamente.
- `python3 tools/validate_governanca.py` no CÉREBRO: exit 0.
- Fechamento FGSS: primeiro contrato retornou fail por falta do registro de
  aprovação explícita, e ficou fechado; tentativas de anexar depois retornaram
  erro. Revalidação `20260908T150416349602-d7b850`, mantida large, registrou a
  autorização já dada pelo usuário exclusivamente para análise/plano e retornou
  pass. O detector inclui diffs de código preexistentes; isso não significa que
  esta sessão os implementou. Gauntlet final: accept, critérios da análise/plano
  atendidos, nenhum achado material contra o plano. Não é certificação de produção.
- Crítica independente confirmou isolamento ausente, falso sucesso e restrições
  de personagem. Plano revisado para separar fábrica interna de SaaS, antecipar
  régua vocal e condicionar as estimativas aos gates. Nenhum teste de carga real,
  nova escuta, auditoria de UI ou verificação do banco/deploy remoto nesta sessão.
- Alterações desta sessão: somente este registro de continuidade, metadados locais
  FGSS/Graphify e artefatos de build/teste. Diffs de código preexistentes preservados.
  Commit/push não executados: pedido atual de análise/plano, sem publicação Git.

## Atualizações — sessão de 09/09/2026 (Auditoria Visual, Browser e Geração de Vídeo)

- **BK-01 (Auditoria Completa de Usabilidade e Interface no Browser):**
  - Identificada e superada a causa raiz do erro de rede no Chromium: a injeção de credenciais na URL (`http://user:pass@127.0.0.1:3000`) envenena a origem de segurança do browser, gerando `TypeError: Request cannot be constructed from a URL that includes credentials` em qualquer `fetch()` relativo. Ao acessar de forma limpa com sessão autenticada, 100% da API e comunicação com o frontend funcionam com total fluidez.
  - Auditoria visual e funcional em todas as telas com capturas de tela persistidas em disco:
    - **DIRECTOR:** Input de pautas, feed de tendências RSS ao vivo, seletor de região e gatilho "FEED MACHINE".
    - **NEURAL DRAFTING MODE (HUD):** Geração de ideias em 8 blocos narrativos (Hook, Bridge, Reaction, Fake Sponsor, Sponsor Rebuttal, Dialogues, Closing) e injeção direta na timeline ("COMMIT TO TIMELINE").
    - **PRODUCTION:** Timeline de cenas, modo clássico e visualizador 絵コンテ (E-KONTE) estilo japonês com notas de ação, ângulos de câmera, remoção e adição de cenas.
    - **LIBRARY:** Grid de episódios arquivados sincronizados via Supabase, reprodução e download.
    - **ENGINE DNA:** Fichas técnicas biológicas de Boomer e Kev, parâmetros visuais e links de drive.
    - **STUDIO LABS:** Pré-visualização 3D WebGL interativa e HUD do orquestrador de agentes com avisos honestos de simulação.
    - **RADAR & COMMERCIAL:** Benchmarks competitivos (Superplastic, Nobody Sausage, Flagrant) e mockups comerciais (16:9, 9:16 e 1:1).
    - **Modais de Rodapé:** Compliance Scan (com mitigação e detecção de riscos de difamação na Austrália), Documentação, Status das Chaves de API e Suporte.
- **BK-02 (Validação de Tendências ao Trocar Região):**
  - Verificado em tempo real no browser: a troca de `AU` para `US` dispara a agregação de 78 fontes internacionais de notícias via RSS sem travar a interface e sem respostas sobrepostas.
- **Geração e Montagem de Vídeo Ponta-a-Ponta (Job `3c5a5f6b-8da6-4072-b452-d39a45e256d8`):**
  - Pipeline acionado na Production Timeline após confirmação consciente no modal (`AUTHORIZE PAID RENDER?`).
  - **Áudio:** ElevenLabs sintetizou vozes nativas australianas para as falas de Boomer e Kev.
  - **Vídeo:** Replicate Kling v2.6 gerou os clipes cinemáticos individuais com os prompts de DNA dos personagens.
  - **Pós-produção:** FFmpeg local multiplexou os canais de áudio e vídeo, orquestrou a estrutura de beats (hook → payoff), transições de fade e sound effects (rufo de bateria na cena 1, risada na cena 2).
  - **Entrega:** Vídeo final vertical 9:16 (1080x1920 @ 30fps, 12.30s, 14.0 MB, H.264 High profile / AAC 48kHz stereo) salvo em `.tmp/final_3c5a5f6b-8da6-4072-b452-d39a45e256d8.mp4`, uploaded para o Supabase Storage (`/videos/3c5a5f6b...`), e botão verde `DOWNLOAD COMPLETED EPISODE (MP4)` exibido na timeline.

### Auditoria Audiovisual Profunda do Episódio Gerado (Job `3c5a5f6b-8da6-4072-b452-d39a45e256d8`)

- **Métricas Técnicas de Áudio e Vídeo (Medição Real via `ffprobe`, `ebur128` e `astats`):**
  - **Resolução & Formato:** 1080x1920 (9:16 vertical nativo para TikTok, Instagram Reels e YouTube Shorts).
  - **Taxa de Quadros & Codec de Vídeo:** 30.00 fps progressivo, H.264 / AVC (High Profile, level 4.0), bitrate de 8.91 Mbps. Sem queda de frames ou artefatos de compressão macroblock.
  - **Stream de Áudio:** AAC LC stereo, 48.000 Hz, 194.9 kbps.
  - **Loudness Integrado (ITU-R BS.1770 / EBU R128):** **`-15.5 LUFS`** (Threshold: -25.5 LUFS, Loudness Range: 2.1 LU). Cumpre rigorosamente a faixa padrão exigida por Meta/TikTok (-14 a -16 LUFS).
  - **Pico Real de Áudio (Peak Level dB):** **`-1.65 dBFS`** (RMS level: -18.26 dB). Headroom seguro sem qualquer saturação (*clipping* zero, Flat Factor: 0.000000).
  - **Continuidade Sonora:** Teste com `silencedetect` confirmou áudio contínuo e equilibrado ao longo de todos os 12.30 segundos, sem quedas abruptas ou silêncio indesejado.

- **Análise Visual Cena a Cena (Amostragem de 1 frame por segundo):**
  - **Cena 1 — Boomer (0:00 - 0:06, Hook / Indignação com Preço do Combustível):**
    - *Composição e Caracterização:* Canguru pugilista antropomórfico no estúdio de podcast. Textura realista de pelos, luvas de boxe vermelhas em primeiro plano na mesa, microfone de estúdio (estilo Shure SM7B), fones de monitoramento e painéis acústicos pretos/laranja ao fundo.
    - *Consistência Temporal e Dinâmica:* O modelo Kling v2.6 move o personagem para frente na bancada. *Observação crítica:* entre 1.5s e 2.0s, ocorre o surgimento progressivo da regata preta e da corrente de ouro (inicia com peito descoberto e estabiliza no figurino canônico). É um comportamento típico de interpolação de difusão de vídeo sem máscara fixa de ControlNet.
  - **Cena 2 — Kev (0:06 - 0:12, Payoff / Reação Técnica e Exasperação):**
    - *Composição e Caracterização:* Coala analítico em cadeira de escritório com tablet na bancada, microfone de rádio na pata e headset.
    - *Expressividade e Humor:* Kev reage com olhos semicerrados e leva uma folha de eucalipto à cabeça em sinal de desespero/cansaço cômico com a fala do Boomer. A máscara de dormir repousada na testa reforça visualmente o arquétipo de sonolência/preguiça crônica do personagem.
  - **Edição e Montagem:**
    - Transição de corte seco aos 6.1s sincronizada com o início da resposta do Kev.
    - Sound design integrado com sucesso: rufo de bateria de ênfase na Cena 1 e efeito sonoro de risada na Cena 2.

- **Auditoria Vocal e Sincronia Labial (Lipsync):**
  - *Atuação Vocal (ElevenLabs):* Clareza fonética impecável com sotaque australiano autêntico ("dollarydoos", "ute", "servo", "mate").
  - *Lipsync Animal (Transparência Técnica — BK-09):* O movimento de mandíbula e cabeça acompanha o compasso da fala de forma orgânica, mas não há sincronia fonética estrita (visemas) no focinho dos animais. Ratifica a decisão de manter sem pós-processamento artificial destrutivo (como wav2lip legado), priorizando a credibilidade visual e textura da pelagem.

- **Ambiente de Exibição e Playback:**
  - Criado player dedicado [`public/watch.html`](file:///Users/felipegouveia/Developer/PROJETO%20Boomer%20and%20Kev/BOOMER%20AND%20KEV/boomer-and-kev-studio/public/watch.html) no Studio para validação em proporção vertical 9:16 com controles e loop.
  - Cópia direta do arquivo disponibilizada em `public/latest_episode.mp4`.
  - Disparo de visualização nativa no Google Chrome do macOS via URL pública Supabase Storage (`/videos/3c5a5f6b-8da6-4072-b452-d39a45e256d8.mp4`).

## Atualizações — sessão de 08/09/2026 (Robustez de Engenharia BK-02, BK-03, BK-04, BK-05)

- **BK-04 (Seletor 9:16 / 16:9 na interface):**
  - Implementado seletor visual de aspecto na barra de controle do Studio (`src/app/page.tsx`), posicionado ao lado do seletor de engine.
  - Parâmetro `aspect` propagado no payload de `/api/pipeline/run` e validado pelo `runPipelineSchema` em `src/lib/validations.ts`.
  - Coberto por testes unitários em `tests/pipeline-checkpoint.test.ts` (padrão 9:16, aceitação de 16:9 e rejeição de aspectos inválidos).
- **BK-03 (Fim do polling infinito após falhas HTTP):**
  - Implementado circuit-breaker no frontend (`src/app/page.tsx`): contagem de falhas consecutivas com teto de 4 tentativas ou código 404 para interromper o polling.
  - O loop de carregamento é encerrado de forma limpa, com mensagem de toast e registro em logs, sem perder a referência do `jobId` nem disparar renders repetidos.
- **BK-05 (Checkpoint e retomada por cena na pipeline):**
  - Criado helper nativo e seguro `getSceneCheckpoint` em `src/lib/pipeline-storage.ts`, com validação regex de job e scene ID contra path traversal.
  - Em `/api/pipeline/run/route.ts`, o pipeline verifica a presença de áudio (`audio_${jobId}_${sceneId}.mp3`) e vídeo sincronizado (`sync_${jobId}_${sceneId}.mp4`) antes de disparar chamadas externas. Cenas já processadas são reutilizadas imediatamente, pulando ElevenLabs e Kling/Replicate.
  - O bloco `finally` de `processPipeline` foi atualizado para **não** expurgar intermediários quando o job falha — arquivos só são removidos após status `COMPLETED`.
  - Adicionado suporte a `resumeJobId` em `runPipelineSchema` e no endpoint POST.
  - Adicionado botão e estado visual no Studio para `RESUME FROM CHECKPOINT` ou descarte manual com `Reset Checkpoint`.
- **BK-02 (Validação de cancelamento na troca de região de tendências):**
  - Adicionada suite de testes em `tests/trends-region.test.ts` comprovando que trocas de região abortam requisições pendentes sem permitir sobreposição de dados.
- **Qualidade e Verificação:**
  - 76 testes unitários passando (`npm run test:unit`).
  - Standalone idempotency e standalone verify passando (`npm run test:idempotency:standalone`, `npm run verify:standalone`).
  - Next.js Turbopack build compilando 25 rotas com zero erros de tipo (`npm run build`).
  - Contrato FGSS Brain v4 `20260908T125005888218-2fde4f` verificado com veredito `pass`.

## Atualizações — sessão de consolidação de 05/09

- Continuidade reunida neste bloco; entrada na raiz aponta para o mesmo arquivo
  mantido pelo Git do Studio. Aplicativo e mídias mantêm seus caminhos existentes.
- Handoffs antigos identificados como históricos; regras de entrada alinhadas em
  `AGENTS.md`, `CLAUDE.md` e README. A raiz deixa de apresentar um registro de outro
  componente FGSS como estado deste projeto.
- Histórico original do Studio preservado abaixo, inclusive os diffs de documentação
  que já estavam sem commit. O registro FGSS Brain da antiga raiz foi preservado
  em bloco separado, com valores de segredo removidos desta documentação.
- Reconciliados os registros de 04/09: filtro de recibos, `LOOP_GATE` e pauta RSS já
  implementados; âncoras reais, retirada de wav2lip, nome do botão pago, aviso DEMO,
  modal de compliance e remoção de métricas fictícias já constam como realizados.
  Checkpoint e seleção de formato continuam abertos entre os cinco itens do plano antigo.
- Código, dependências, configuração de execução e mídias não foram alterados por
  esta consolidação. Já havia alterações locais nessas áreas de outras sessões.
- **Verificação desta sessão:** links válidos; raiz e Studio resolvem o mesmo arquivo;
  histórico do Studio preservado integralmente; 328 arquivos preexistentes fora do
  escopo documental conferidos por hash, sem mudanças; `git diff --check` passou.
  Relatório local: `/private/tmp/boomer-continuity-check.json` (exit 0).
  Contrato FGSS `20260905T045724848912-8e4a52`.
- Grafo local atualizado pelo Graphify sem LLM. Houve avisos de arquivos sem nós
  e parser SQL ausente; a conferência documental usou leitura direta e hashes.
- Na primeira etapa não houve commit/push. Em seguida Felipe pediu explicitamente
  a rotina completa de salvar; a execução e o escopo estão registrados a seguir.

## Descobertas duráveis

- Várias pastas com o nome Boomer & Kev não significam vários aplicativos. Só o
  Studio interno contém `src`, dependências e Git; o outro Studio é estrutura vazia.
- Data no cabeçalho não bastava: o handoff dizia agosto, mas continha sessões de
  setembro e listas contraditórias do mesmo dia. Usar fatos/evidências mais recentes,
  sem declarar resolvido o que apenas mudou de plano.
- O handoff antigo da raiz era do FGSS Brain/Portfolio, sem relação com o Studio.
  Suas pendências ficam no histórico de origem externa, fora da lista Boomer & Kev.
- Um link de arquivo permite abrir a continuidade pela raiz sem copiar o documento
  e sem mover o Git ou quebrar caminhos de mídia. Ferramentas que substituem links
  devem editar o destino em STUDIO para manter o acesso único.
- Inspeção não substitui teste real: `LOOP_GATE` pode seguir como `UNJUDGED` quando
  o juiz falha; contagem de veículos não é prova automática de relevância; formato
  do contêiner final não comprova enquadramento dos personagens.
- Diffs sem commit são trabalho existente: não usar restauração global para limpar
  o workspace. Salvar estado e verificar o escopo antes de mexer em arquivos.
- O Git interno não inclui automaticamente arquivos da raiz do workspace. Uma
  cópia de recuperação limitada aos arquivos de entrada preserva a organização
  sem criar outro Git, mover a aplicação ou duplicar o conteúdo do handoff.
- Navegar com `http://user:pass@host` no Chromium envenena a segurança de origem do
  navegador (`window.location.origin`), fazendo chamadas `fetch()` relativas falharem
  com exceção fatal de segurança. Em automação local, manter a barra de endereços limpa
  e autenticar na sessão.
- A medição programática via `ffmpeg -af ebur128` elimina suposições subjetivas sobre
  volume de áudio, permitindo calibrar o loudness integrado exatamente em -15.5 LUFS
  para conformidade prévia com Instagram Reels, TikTok e Shorts.
- A difusão pura do Kling v2.6 sem ControlNet fixo pode apresentar evolução gradual de
  figurino durante movimentos de aproximação de câmera. Para travar o vestuário, os
  prompts de cena devem explicitar roupas em cada tomada ou usar referências canônicas.

## Salvamento detalhado — 09/09/2026

**Pedido:** “salve as atualizacoes pendencias descobertas e handoff detalhado....inclua no handoff a revisao profunda dasua auditoria”.
Aplica-se a rotina canônica FGSS: pendências → atualizações → descobertas → handoff.

### Resumo Executivo e Conclusões
1. **Auditoria de Interface 100% Concluída (BK-01):** Navegação restaurada no browser com superação da armadilha de credenciais do Chromium. Todas as telas (Director, Neural Drafting, Production/E-Konte, Library, Engine DNA, Studio Labs, Radar, Commercial) e modais (Compliance, Keys, Docs, Support) percorridos e validados com 16 capturas de tela.
2. **Validação de Tendências em Tempo Real (BK-02):** Troca dinâmica de região comprovada no browser com cancelamento de requisições pendentes e agregação simultânea de 78 veículos de imprensa internacional via RSS.
3. **Pipeline Visual Ponta-a-Ponta Executado:** Render completo de episódio vertical 9:16 (Job `3c5a5f6b-8da6-4072-b452-d39a45e256d8`) integrando vozes nativas ElevenLabs, geração de vídeo Kling v2.6 na Replicate, multiplexação e sound design local via FFmpeg, upload para o Supabase Storage e liberação de download no Studio.
4. **Revisão Técnica Profunda:** Loudness integrado a -15.5 LUFS (ótimo para Reels/TikTok), True Peak em -1.65 dBFS (sem clipping), 1080x1920 a 30fps progressivo. Avaliação cômica e estética confirmada; preservada a diretriz técnica de aceitar animação orgânica sem lipsync forçado artificial (BK-09).
5. **Próximas Prioridades Abertas:** BK-06 (revisão de layout em 1440px e legendas) e alinhamento das decisões BK-07 a BK-10 com Felipe.

## Salvamento detalhado — 05/09/2026

**Pedido:** “salve entao novas pendencias atualizacoes descobertas e handff detalhado”.
Aplica-se a rotina FGSS: pendências → atualizações → descobertas → handoff → commit → push.
Este bloco reúne o plano, as decisões e a prova documental desta tarefa; não cria
outros diários em `task_plan.md`, `findings.md` ou `progress.md`.

### Resultado e decisões registradas

1. Um único arquivo físico de continuidade permanece dentro do Git do Studio.
   O link da raiz permite retomar todo o workspace por `PROJETOBoomer and Kev`.
2. O bloco atual consolida BK-01 a BK-15, com estado e critério de conclusão.
   Pedidos já implementados foram retirados da fila de construção; validações
   ainda não comprovadas permanecem abertas. Prioridade: BK-01, depois BK-02/BK-03.
3. O histórico anterior do Studio foi preservado integralmente. O registro de
   outro projeto que ocupava a raiz permanece separado e com segredo redigido.
4. Handoffs antigos são históricos; as entradas de agentes e a orientação de
   design passam a apontar para as leis canônicas. Documentos de arquitetura
   continuam técnicos, sem competir com a lista operacional.
5. Não houve reorganização física de aplicativo ou mídia. A opção apresentada
   para reorganizar pastas não recebeu escolha nesta conversa; isso não é tarefa
   aprovada nem condição para usar a continuidade única.

### Arquivos desta consolidação

| Arquivo relativo ao workspace | Alteração | Persistência |
|---|---|---|
| `HANDOFF.md` | Link relativo para o handoff do Studio | Cópia de recuperação guarda o link, não uma segunda cópia do conteúdo |
| `AGENTS.md` | Entrada geral, leitura delimitada e destino correto de salvamento | Cópia de recuperação |
| `README.md` | Instruções de retomada única, comandos e mapa das pastas | Cópia de recuperação |
| `BOOMER AND KEV/CLAUDE.md` | Continuidade única e precedência das leis FGSS | Cópia de recuperação |
| `STUDIO/HANDOFF.md` | Estado consolidado, BK-01 a BK-15, descobertas e histórico | Git do Studio |
| `STUDIO/AGENTS.md` e `STUDIO/CLAUDE.md` | Entrada operacional e regras de leitura alinhadas | Git do Studio |
| `STUDIO/HANDOFF_AMANHA.md` e `STUDIO/HANDOFF_VLAEG.md` | Avisos de arquivo histórico, mantendo conteúdo anterior | Git do Studio |
| `STUDIO/README.md` | Orientação de continuidade e localização da cópia de recuperação | Git do Studio |
| `STUDIO/docs/workspace-entrypoints-2026-09-05.tar.gz` | Cópia limitada dos arquivos externos ao Git | Git do Studio |

### Contrato da cópia de recuperação

- **Entrada:** cinco caminhos explícitos, relativos à raiz: `AGENTS.md`, `README.md`,
  `package.json`, `HANDOFF.md` e `BOOMER AND KEV/CLAUDE.md`.
- **Saída:** `docs/workspace-entrypoints-2026-09-05.tar.gz`, dentro do Git do Studio.
  O `HANDOFF.md` é armazenado como link para
  `BOOMER AND KEV/boomer-and-kev-studio/HANDOFF.md`; o conteúdo continua único.
- **SHA-256:** `87290519050b4bbd95d944b3e52d3d4405da4110e685703227dfb2d67f98a4de`.
- A cópia contém somente esses arquivos de entrada. Não inclui `.env`, credenciais,
  `.claude/settings.local.json`, código pendente, dependências, mídias ou o grafo.
  É um ponto de recuperação datado, não outro local para registrar continuidade.
- **Recuperação:** primeiro posicionar o clone do Studio no caminho interno esperado,
  inspecionar o arquivo com `tar -tzf docs/workspace-entrypoints-2026-09-05.tar.gz`,
  extrair para uma pasta temporária e comparar antes de restaurar arquivos na raiz.
  Nunca extrair sobre um workspace existente sem conferir diferenças.
- Se os arquivos de entrada mudarem, atualizar a cópia no próximo salvamento.
  O `package.json` da raiz já existia; seu `check:connections` depende do trabalho
  local descrito abaixo, que ainda não está incluído no Git remoto.

### Trabalho preexistente preservado no disco

Estes arquivos não foram implementados nesta consolidação e ficam fora do commit
documental. Sua presença não comprova testes, disponibilidade remota ou deploy.

| Arquivo relativo a STUDIO | Estado observado / próximo cuidado |
|---|---|
| `.env.example` | Modificação local preexistente; revisar somente nomes e exemplos, sem publicar valores reais |
| `package.json` e `tools/check-connections.mjs` | Comando e ferramenta de diagnóstico local; validar antes do commit próprio |
| `src/app/api/keys/balance/route.ts` e `tests/balance-connection.test.ts` | Tratamento de limites/permissões e valor ausente como `null`; testes locais presentes, não executados nesta tarefa |
| `src/app/page.tsx` | Ajustes de exibição/consulta do saldo; polling infinito e seleção de formato continuam como BK-03/BK-04 |
| `src/components/studio/DirectorTerminal.tsx` | Cancelamento, timeout e erros de tendências já escritos; falta comprovação visual em BK-02 |
| `src/app/api/video/generate/route.ts` | Remoção local de callback legado; revisão específica antes de salvar como alteração de código |
| `architecture/local-connections.md` | Contrato do diagnóstico da outra frente; mantido local junto dos arquivos correspondentes |
| `graphify-out/` | Mapa gerado localmente e atualizado sem LLM; não precisa acompanhar o commit documental |

### Verificação e publicação do registro

- Antes do salvamento: Git em `restore-engine`, HEAD `8c0d197`; remoto existente
  `https://github.com/fbgouveia/boomer-and-kev-studio.git`; índice sem arquivos staged.
- Critérios: link raiz/Studio resolve o mesmo arquivo, histórico preservado, cópia
  idêntica aos cinco caminhos de origem, nenhum segredo novo na documentação,
  nenhum arquivo da outra frente staged, diff documental válido e SHA remoto igual
  ao commit enviado. O push será normal, sem force e sem merge para `main`.
- A workflow de `restore-engine` executa verificações de qualidade; não contém
  etapa de deploy. Push de documentação não declara aplicação publicada.
- Revisão crítica desta solução: cópia fora do Git perderia os arquivos da raiz;
  duplicar o handoff criaria divergência; incluir todos os diffs salvaria código
  de outra frente sem validação. A cópia limitada e o stage explícito tratam esses pontos.
- **Registro principal salvo e enviado:** commit `0b3bb51`
  (`docs: consolidate project continuity and save workspace recovery`), sete arquivos;
  `git push origin restore-engine` retornou exit 0 e confirmou `8c0d197..0b3bb51`.
  Este adendo registra o resultado observado após o primeiro envio; o HEAD definitivo
  da branch é a referência para recuperar o registro completo, incluindo o adendo.
- **Provas locais:** `/private/tmp/boomer-save-check.json` passou (15 IDs de pendência,
  cópia conferida contra as cinco origens, histórico e link preservados, outros
  arquivos intactos e nenhum padrão de credencial nas linhas adicionadas).
  `git diff --cached --check` e `python3 tools/validate_governanca.py` passaram (exit 0).
- Os testes da aplicação não foram repetidos nesta rotina documental. O workflow
  de qualidade disparado pelo push tem estado próprio no GitHub; envio do registro
  não é afirmação de que esse workflow terminou nem de que a aplicação foi testada.
- Contrato FGSS desta rotina: `20260905T050735218070-d61e8b`. Nenhum deploy, render
  pago, publicação de episódio ou commit dos diffs de código preexistentes ocorreu.

## Salvamento consolidado — turno autônomo de 09/09/2026 (fechamento)

Rotina canônica de salvar executada no fim do turno. O detalhe de cada marco está
nas seções acima; este bloco é o índice de fechamento para retomada.

### 1. Pendências (as 3 portas que dependem do Felipe)

1. **BK-17 durável — autorizar a migração no Supabase remoto.** Contrato pronto:
   `supabase/migrations/20260909000001_durable_jobs.sql` (render_jobs + scene_jobs,
   fila transacional, lease com prazo, RLS sem políticas públicas — service role
   só). NÃO aplicado; worker durável só entra em código depois da tabela existir.
2. **BK-20 — credenciais/conta do GLM-5.3-Flash** (endpoint, quotas, modelo ID).
   Adaptador/benchmark só com isso.
3. **Julgamento visual do render nativo:** assistir
   `review_frames/regua_native_final.mp4` (9,7s, 9:16, voz nativa + legendas).
4. Regressão a observar: Engine DNA em 1440px com 3+ packs (layout de colunas).

### 2. Atualizações — os 16 commits do turno (todos pushados em `restore-engine`)

| Commit | Marco |
|---|---|
| `ab85b32` | Pacote 1 — recuperação e identidade do job (BK-05/BK-16, 7/7 cenários) |
| `66f4830` | Fala inteira (clipe pelo áudio real) + polling com timeout |
| `a630a51` | BK-17 inc.1 — reconciliação de predições pagas antes de repetir |
| `2118c3c` | BK-17 inc.2 — reconciliação no GET de status |
| `95baa87` | BK-06 — nav 1440px, Escape nos modais, legendas burn-in |
| `d468022`…`6d0ed4c` | BK-14 — 5 commits dos diffs preexistentes (balance, trends, check:connections, webhook, watch.html) |
| `703f3b9` | BK-06 refinado — pop-in das legendas + noise.svg local (console limpo) |
| `82f2dd4` | BK-19 inc.1 — cast registry (elenco como dado validado) |
| `37550a3` | BK-18 inc.1 — gerador da régua vocal (14 amostras cegas) |
| `3e3b6c0` | BK-18 — âncoras do PILOTO no player |
| `d77e21c` | BK-18 inc.2 — `voiceMode: kling_native` default + QC de fala audível |
| `7d40d2e` | BK-18 fechado — régua fixada + render real de validação |
| `eeb0683` | BK-19 inc.2 — UI lendo do registry + voiceIds por pack + contrato BK-17 |
| `7d40d2e`…`eeb0683` | (HANDOFF atualizado em cada marco) |

**Gasto real autorizado:** régua vocal (12 TTS + 2 clipes Kling ≈ US$1) + render
de validação 2 cenas ≈ US$0,70 — total dentro dos tetos aprovados.

### 3. Descobertas de ambiente (o ativo mais caro de reconstruir)

1. **Arquivos CRLF:** `characters.ts` é CRLF; `sed`/rewrites em Python convertem
   para LF e geram diff de arquivo inteiro — editar preservando `\r\n` (padrão
   usado: python com `read_bytes/write_bytes` e âncoras CRLF).
2. **`--amend` após `git commit` encadeado falho** engole o commit anterior —
   reparo sem perda: `git fetch` + `git reset --soft origin/<branch>` e recommitar.
3. **API raw do Replicate** (`/v1/predictions`) exige `version`, não `model` —
   422. O SDK oficial resolve model→versão; usar sempre o SDK.
4. **Chave ElevenLabs "RESTRICTED" na UI de keys = falta de PERMISSÃO DE
   LEITURA de assinatura** — síntese TTS funciona normalmente. Status na UI não
   significa TTS quebrado.
5. **`brew install ffmpeg-full` quebra o ffmpeg/ffprobe padrão** (dyld:
   `libx265.216.dylib` some — o full atualiza o x265). Reparo: `brew upgrade
   ffmpeg` (8.1.2 → 9.0.1_1). O ffmpeg 9.0.1 padrão CONTINUA sem libass — o
   burn-in de legendas depende da detecção por filtro (ffmpeg-full).
6. **Turbopack embute `NEXT_PUBLIC_*` nos chunks do standalone** — builds locais
   com `.env.local` carregam credenciais públicas no artefato; testes standalone
   não são herméticos para essas vars (runtime não sobrepõe).
7. **Guarda de teste honesta:** regex de "nenhuma chamada externa" deve mirar
   assinaturas de chamada (`api.replicate.com`, `Requesting ElevenLabs`), não
   prosa de mensagens de erro (que citam nomes de provedores como causa).
8. **`volumedetect` em clipes do Kling:** QC de fala audível confiável (mean >
   -60dB) — base do gate do modo nativo.
9. **Estado de vídeos produzidos:** 6–7 vídeos de VALIDAÇÃO (piloto 26s, régua
   ElevenLabs 12,3s, 4 no Library jul/set, render nativo 9,7s). Nenhuma
   temporada/lote — produção de verdade = BK-22 após BK-17 durável.

### 4. Verificação final do turno

`npx tsc --noEmit` OK · **124/124 unitários (0 skip)** · build OK (25 rotas) ·
`verify:standalone` OK (173,7 MB, sem .tmp) · `test:security:standalone` OK ·
`test:idempotency:standalone` OK (novo contrato: checkpoint preservado no
WORKER_RESTARTED, retomada idêntica aceita, conflito de conteúdo 409) ·
`test:deploy` OK · lint sem erros novos (route.ts mantém 18 preexistentes).
GitHub workflow de checks disparado por cada push (sem deploy nele).

## Consulta eventual ao histórico

O histórico deste arquivo contém as sessões completas do Studio e o registro de
origem externa. Em STUDIO, `HANDOFF_AMANHA.md` (19/07), `HANDOFF_VLAEG.md` e
`task_plan.md` (março), `progress.md`, `findings.md` e `PLAN.md` permanecem disponíveis
para consultas pontuais. Nada disso precisa ser lido inteiro para retomar o projeto.


</details>

## Histórico preservado — não é a lista atual de tarefas

<details>
<summary>Sessões anteriores do Studio — conteúdo preservado em 05/09/2026</summary>

# HANDOFF.md — Registro de Continuidade entre Sessões
# Boomer & Kev Studio | Atualizado: 2026-08-07 AEST (v5.9)

> 🔄 **Este arquivo é o primeiro ponto de leitura de QUALQUER agente novo.**
> Ele contém o estado exato do projeto, o que foi feito, o que falta, e as regras
> que nunca podem ser quebradas. Atualize-o ANTES de encerrar sua sessão.
>
> **Hierarquia de leitura:** HANDOFF.md → GEMINI.md → CLAUDE.md → AGENTS.md

---

## Sessão 05/09/2026 — revisão de usabilidade local iniciada

### Atualizações
- Pedido de Felipe: abrir o Studio no localhost e testar com mouse, corrigindo controles e erros de interface.
- Servidor de desenvolvimento iniciado em `http://127.0.0.1:3000`, escutando somente no loopback. Sonda HTTP retornou 401: Basic Auth está ativo.
- Chrome conectado pela skill Browser, mas a navegação mostrou `ERR_BLOCKED_BY_CLIENT`. Solicitado ao operador abrir a página, fazer login e liberar o acesso local se a extensão solicitar. Nenhum controle da interface foi testado nesta sessão ainda.
- Mapa local de dependências criado em `graphify-out/graph.json`, somente AST, sem chamadas LLM: 1041 nós e 1823 arestas. SQL não indexado por ausência do parser opcional.
- Contrato FGSS Brain aberto: `20260905T043549915891-af074a`, nível medium. Trabalho permanece incompleto.
- Open Design abriu o formulário de direção visual, ainda sem confirmação; nenhuma geração iniciada.

### Descobertas por inspeção do código — ainda sem reprodução visual
- `DirectorTerminal.tsx`: trocar região dispara `fetchTrends` diretamente e também pelo efeito dependente de `geo`; respostas antigas não são canceladas e erros não são apresentados ao operador.
- `page.tsx`: polling de render continua indefinidamente em respostas HTTP de erro, mantendo a tela de processamento; precisa de tratamento que preserve o job pago sem criar outro.
- O formato `aspect` aceito pelo backend não é enviado pela interface.

### Pendências de retomada
- Acesso visual ao localhost e confirmação do formulário Open Design para a direção visual.
- Percorrer navegação, edição de cenas, modais e estados de erro usando mouse e teclado; registrar evidência antes/depois das correções.
- Implementar as correções verificadas e validar TypeScript, testes pertinentes e interface no browser.
- Nenhum código de aplicação alterado, render pago disparado, deploy, commit ou push executado nesta sessão.

## 🚦 COMECE AQUI — estado em 04/09/2026 fim do dia (v6.0)

**Uma linha:** engine reparada e re-deployada (src/ inteira tinha saído do disco, restaurada do
git), 4 defeitos crônicos mortos, Labs honesto. **Continua com zero episódios publicados —
o próximo passo continua sendo escolher 1 dos 8 roteiros e renderizar (US$3–6, seu OK).**

**Estado de infra verificado hoje:**
- `node_modules` estava quebrado (typescript + esbuild com binário de outra plataforma) →
  reparado com `npm install` + `npm rebuild esbuild tsx`. Ritual verde: **tsc limpo, 61/61
  testes, build ok**.
- Deploy executado: **PM2 online, health check HTTP 401 (esperado — Basic Auth)**. Os 33+
  commits pendentes foram à produção.
- Stack de skills instalada em `~/.config/opencode/skills/` (ver bloco 04/09 abaixo):
  holofote AU configurado em `.holofote/`, fact-checker, humanizer v3, Alambique.

**Diffs de hoje (US$0, em produção):**
1. **wav2lip removido** do `pipeline/run/route.ts` — as 8 predictions pagas que falhavam
   sempre em todo episódio não existem mais; áudio TTS multiplexado direto via ffmpeg.
   Economia medida: 8 chamadas + polling + logs de erro por episódio.
2. **`GUIDE_IMAGES` → âncoras reais** (`/assets/master_*.png`) — storyboard não usa mais
   Unsplash quebrada.
3. **Botão pago renomeado**: `RENDER EPISODE · N SCENES · ~US$X` + aria-label explicando que
   renderiza o episódio inteiro (custo vem do total real, não hardcoded).
4. **console.log por tecla removido** (`DirectorTerminal.tsx`) — texto do usuário não vaza
   mais ao console.
5. **Studio Labs com selo obrigatório** `⚠ DEMO — SIMULATED · nothing here is real or
   queued` e header `RENDER: SIMULATED`. **Decisão pendente do Felipe:** remover a aba
   inteira (recomendação) ou torná-la real. Hoje ela não engana mais.

**Honestidade da verificação:** tsc + testes + build + health check verdes; lint segue com
48 erros **preexistentes** (meus diffs reduziram 1 — o console.log era erro). O que o Kling
faz com as âncoras e o comportamento sem wav2lip só o primeiro render real mostra.

## 📋 PLANO DE AMANHÃ — engine para 10/10 (1 sessão por item, em ordem de retorno)

| # | Sessão | Desenho | Critério de aceite |
|---|---|---|---|
| 1 | **Filtro de relevância dos recibos** | No `tools/capture-receipts.mjs`, entre RSS e captura: chamada barata ("esta manchete sustenta esta alegação? sim/não"). Referência de método: skill `fact-checker` | Recibo de afiliado (ex.: 7NEWS "20% off subscription") rejeitado; `MIN_OUTLETS` conta só relevantes |
| 2 | **Loop do roteiro** | Gate na `/api/ai/script`: 2ª chamada barata "a última cena paga a primeira?" | Roteiro NRL que não pagava o hook reprovado |
| 3 | **Checkpoint/retomada** | Persistir estado do job por cena (clipes já salvos em `.tmp/`), permitir "continuar da cena N" | Cena 6 falhando → retoma sem repagar 1–5 |
| 4 | **`aspect` selecionável** | `page.tsx` envia o campo em `/api/pipeline/run` | 16:9 alcançável pela UI (requisito do Felipe de 24/07) |
| 5 | **Pauta real** | Substituir `trend-hunter` teatral pela regra medida: ≥5 veículos confiáveis em 7 dias via Google News RSS | Zero tema `example.com`, zero score inventado |

**Decisões pendentes do Felipe (US$0, uma palavra cada):**
- Studio Labs: **remover a aba** (recomendação) ou torná-la real um dia?
- Escolher 1 dos 8 roteiros (`04_Delivery/script_ab/` — Brisbane Coffee ou NRL) e **renderizar**
  na UI local (US$3–6; tem US$17 no Replicate; gate humano por design).

**Não fazer (registrado):** publicação automática, n8n, P3 exploits — critério de reversão
já gravado (§DECISÃO ARQUITETURAL 05/08).

---

## 🚦 ESTADO 07/08/2026 fim do dia (histórico — supersedido pelo v6.0 acima)

**Uma linha:** a geração de roteiro saiu de morta para verificada, e a camada de prova saiu
do zero para funcionando. **Continua com zero episódios publicados.**

**Commits de hoje (todos em `restore-engine`, remoto sincronizado):**
`dc6b183` migração Gemini→Claude · `ff32a15` cenas livres + RUNTIME_GATE + A/B ·
`8243bd2` desenho da camada de prova · `4528285` captura de recibos funcionando

**O que existe agora e não existia de manhã:**
- Roteiro gerando em `claude-sonnet-5` com structured outputs (zero regex, zero JSON quebrado)
- 8 roteiros aprovados pelo Felipe em `04_Delivery/script_ab/`
- `tools/capture-receipts.mjs` capturando print real de manchete de 5 veículos confiáveis

**PRÓXIMO PASSO, sem rodeio: escolher 1 dos 8 roteiros e renderizar.** O gargalo nunca foi
escrever nem provar — está demonstrado. Candidatos que fecham loop e cabem em qualquer
plataforma: Brisbane Coffee (Opus, 53s) e NRL (Opus, 54s). Render 9:16 custa US$3-6,
há US$17 no Replicate. **Exige OK explícito do Felipe** (incidente de 20-22/07).

**As 3 travas que faltam, em ordem de importância:**
1. **Relevância do recibo** — nada verifica se a manchete sustenta a fala. Hoje captura
   conteúdo de afiliado como se fosse prova. Provável solução: uma chamada barata ao modelo
   ("esta manchete sustenta esta alegação? sim/não") entre a busca e a captura.
2. **Loop do roteiro** — nada verifica se a última cena paga o que a primeira plantou. Foi o
   que separou bom de fraco no A/B.
3. **Pauta real** — `trend-hunter` é teatro (3 temas hardcoded, score inventado). A regra de
   admissão medida já existe no papel: ≥5 veículos confiáveis em 7 dias.

**Não repetir os erros de hoje:** nenhuma URL transcrita à mão (troquei um caractere e quebrou);
`last30days` exige `~/.local/bin/python3.12` e precisa de `--plan`; chamada local à API do
studio exige Basic Auth (401 não é bug).

---

## 🚀 SESSÃO 04/09/2026 (tarde/noite) — MISSÃO 10H: ENGINE DESTRAVADA

**Uma linha:** 4 das 5 travas do handoff morreram em código; primeiro episódio FREE gerado a
US$0; pauta fabricada substituída por sinal medido (44 outlets reais); intel competitiva em docs/.

**Commits:** `2f3e706` episódio FREE · `4588a16` trend agent medido · `69d8674` filtro de
recibos · `e030a64` LOOP_GATE · commit atual (compliance modal + intel doc)

### O que passou a existir
1. **`tools/free-episode.mjs`** — episódio completo US$0: Edge TTS en-AU grátis (Boomer
   WilliamNeural +18%/+12Hz; Kev -14%/-28Hz) + clipes piloto 4K recortados 9:16 + ffmpeg.
   **Prova: .tmp/free_episode/BK_FREE_EPISODE.mp4 — 55s, 8 cenas, 1080×1920, US$0,00.**
2. **`/api/trends` reescrito** — era notícia fabricada (manchetes PT-BR inventadas, domínio
   falso, viralPotential à mão, log "AGENT 24/7 Dynamic" = teatro). Agora: Google News RSS 7d,
   score = contagem REAL de outlets (regra ≥5/7d em código). Prova: housing 44 outlets, fuel 43,
   Coles 42 (ABC/AFR/CommBank reais). Sem dados → 502 honesto, nunca fabrica.
3. **Filtro de relevância dos recibos** (trava nº 1) no capture-receipts: chamada barata
   entre busca e captura. Provado: Bruno Mars → NO; afiliado → NO. 0 relevantes → exit 2
   antes de gastar Playwright.
4. **LOOP_GATE** (trava nº 2) no /api/ai/script. Provado: roteiro REJEITADO ("just vague
   slogans"), regenerado e aprovado com payoff real. Fail-open se juiz indisponível.
5. **Compliance modal consertado** (defeito 06/08): overflow medido (h2 69px fora do painel),
   fix flex-wrap/min-w-0, verificado ao vivo. Scanner devolve análise substantiva
   (EU AI Act: WATERMARK_REQUIRED; right of publicity HIGH).
6. **Métricas inventadas mortas**: sparkline Math.random(), "92% MOMENTUM", "RETENTION GOAL
   90%+" → placeholders honestos.
7. **`docs/competitive-intel-2026-09.md`** — Nobody Sausage (22M, escassez de ad US$33.8k),
   Betoota/Shovel (sátira AU é TEXTO = vazio em vídeo), Glorb (formato replicável), 10
   táticas acionáveis, ondas 2026, análise de ferramentas rivais (HeyGen/Captions/Argil).

### Descobertas
- **Lipsync em animal existe**: Kling Avatar V2 (kwaivgi/kling-avatar-v2) documenta "humans,
  cartoons, animals" — wav2lip falhava por não detectar rosto animal. POC US$1-2 aguarda OK.
- **TikTok é o gargalo do POST**: app não-auditado publica PRIVADO (auditoria = semanas).
  Plano: publicar manual enquanto as auditorias correm em paralelo.
- n8n: `tools/n8n_boomer_kev_orchestrator.ts` (cron seg/qua/sex) e o schema Supabase
  (publish_jobs/social_accounts/pipeline_events) JÁ EXISTEM — POST perfeito = construir
  sobre fundação pronta.
- Edge TTS en-AU = TTS do modo FREE; Piper en_AU-amy-medium (MIT) para comercial.
- **Lição de processo**: `git restore .` com docs não-committados apagou o bloco de handoff
  da sessão anterior. Nunca restaurar sem stash/commit prévio.

### Trava restante (única de código): CHECKPOINT/retomada
- Cenas salvas em `.tmp/sync_*.mp4`; falta manifest por job + "continuar da cena N"
  (último frame via ffmpeg = start_image da retomada). Único buraco que queima dinheiro.

### Stress test — 2ª PASSADA (a que faltava, mesmo dia, US$0 gasto)
| # | Teste | Resultado |
|---|---|---|
| 1 | UI de trends medida no browser | ✅ 6 temas reais: HOT·45/42/41/39/30/17 OUTLETS |
| 2 | **Gate de render pago** | ✅ **PROVADO**: `AUTHORIZE PAID RENDER? US$3–6` disparou → dispensado → **0 POSTs** ao `/api/pipeline/run`. Automação não atravessa |
| 3 | Recibos E2E (housing) | ✅ RBA warning → NO; 3 capturas reais (ABC 163KB / 7NEWS 141KB / Guardian 37KB) com data real; SEM PAUTA honesto (3<5 → exit 2) |
| 4 | Engine DNA | ✅ Master Asset Repository, DNA dos personagens |
| 5 | API Keys modal | ✅ Replicate/ElevenLabs/Gemini + security notice |
| 6 | Trends geo BR | ✅ HOT·56 (Airbnb/aluguel), HOT·53 (custo de vida) — manchetes reais |
| 7 | Trends geo US | ✅ HOT·79 (gas prices), HOT·55 (cost of living) |
| 8 | Mobile 375px | ✅ horizontalScroll: false |
| 9 | Regressão free-episode (2º script) | ✅ 48,3s · 8 cenas · US$0 |
| 10 | Brainstorm→Commit→Render E2E | ✅ loop inteiro; parou só no gate (por design) |

**Balanço das 2 passadas: 20 testes, 20 verdes, US$0,00 gastos, 7 commits (2f3e706→4131fa1).**

### Pendências (estado fim da missão 10H + benchmark)
- [ ] **OK do Felipe — POC lipsync Kling Avatar V2** (`kwaivgi/kling-avatar-v2`, documenta "animals"; 1 cena ≈ US$1–2) — desbloqueia nota 2→8
- [ ] **OK do Felipe — Labs**: remover aba (recomendação) ou torná-la real
- [ ] **V3**: confirmar contas sociais do Down Under Discourse (TikTok/YouTube/IG) — único bloqueador do POST
- [ ] **I1 Checkpoint/retomada** — sessão dedicada no core · **I3** captions no free-episode · **I6** táticas de retenção no prompt · **I7** nav corta em 1440px
- [ ] **W5** submeter auditorias TikTok Content Posting / YouTube Data API / IG Graph (semanas de prazo — submeter cedo)
- [ ] **V1** escolher 1 dos 8 roteiros + render pago (US$3–6, gate humano)
- [ ] **W6** analytics ingest real · **W4** avaliador visual

### Descobertas — MISSÃO 10H + BENCHMARK (o que não estava escrito em lugar nenhum)
1. **`/api/trends` era notícia FABRICADA**: manchetes PT-BR inventadas, domínio falso
   `sydneymorningherald.com.au`, `viralPotential: 96` à mão, log "[AGENT 24/7] Dynamic
   trends" = teatro. A UI do Diretor se alimentava de fake news. Reescrito com RSS medido
   (44 outlets reais em housing).
2. **`rss-parser` entrega `<source>` como objeto custom** (`{_: 'Outlet'}`) — sem
   `customFields`, a contagem de outlets dá sempre 1. A contagem de outlets É o score.
3. **edge-tts CLI exige `--rate=-14%`** (formato `=`): argparse trata valor iniciado em
   `-` como flag. Falha silenciosa com exit 2.
4. **Kling Avatar V2** (`kwaivgi/kling-avatar-v2`) documenta lip sync para "humans,
   cartoons, ANIMALS" — o wav2lip falhava por não detectar rosto animal. Sync.so NÃO
   suporta não-humanos (FAQ oficial) — não gastar crédito lá.
5. **TikTok Content Posting API**: cliente NÃO-auditado publica PRIVADO (auditoria =
   semanas). YouTube: 100 uploads/dia em bucket próprio. IG: App Review Meta. POST
   automático é bloqueio burocrático, não técnico — submeter cedo, publicar manual.
6. **Edge TTS en-AU grátis e suficiente** (NatashaNeural/WilliamNeural) — o modo FREE não
   depende de chave paga. Piper `en_AU-amy-medium` (MIT) para comercial.
7. **Juiz LLM precisa max_tokens ≥300**: com 120 para em `max_tokens` e o veredito vem
   vazio. Gate com LLM deve parsear `/\bPASS\b|\bFAIL\b/` e ter fail-open UNJUDGED
   (juiz morto não incenera roteiro bom).
8. **Compliance scanner devolve análise jurídica REAL**: EU AI Act WATERMARK_REQUIRED +
   right of publicity HIGH (US/BR) — a preocupação de marca d'água já era detectada pela
   engine; ninguém tinha olhado o output.
9. **Estouro de flex vai à ESQUERDA**: header row sem `flex-wrap` empurra o título filho
   para fora do painel (h2 69px fora). Diagnóstico: comparar boundingRect do h2 vs painel.
10. **`npm ci` era obrigatório**: `npm install` pós-corrupção reinstalou só 28 pacotes e
    mascarou esbuild/typescript quebrados. Pânico do Turbopack só sumiu após `npm ci` +
    `rm -rf .next`. **Lição irmã**: `git restore .` com docs não-committados apagou bloco
    de handoff — nunca restaurar sem stash/commit prévio.
11. **Benchmark fechado** (docs/engine-benchmark-vs-competitors.md): B&K 6,4 vs Betoota 7,3
    e Sausage 6,8 (têm audiência); B&K ÚNICO em prova documental (10) e custo FREE (9);
    vazio de mercado AU (sátira da manchete do dia em vídeo) confirmado.
12. **Medições do dia**: pauta 1,5s · roteiro completo com LOOP_GATE 21,4s · sentinela 4/4
    GREEN · episódio FREE 55s/US$0 · PDF real 8 páginas · nenhum gasto disparado.
13. **O gate de render é uma PROPRIEDADE TESTADA**: o `window.confirm` nativo bloqueia o
    processo de automação em si (o run_code trava aguardando o modal) — não é só "dar
    dismiss": um agente não consegue nem registrar o handler antes do processo parar.
    Após dismiss, zero POSTs ao `/api/pipeline/run`. Propriedade desejada, provada.
14. **O filtro de relevância é rigoroso demais quando o claim é vago**: "australia cost of
    living crisis" → só 1/6 PARTIAL (manchetes tangenciais não "sustentam" um claim vago).
    Correção de uso: claims específicos ("grocery prices up", "rent hits record") recebem
    mais YES. O claim no episódio deve ser tão específico quanto a manchete.
15. **Dates dos recibos vieram corretas** (ABC 2026-09-04, 7NEWS 09-01, Guardian 08-29) —
    a extração por URL (`/2026-09-04/`) e meta tag funciona em produção real.
16. **Trends funcionam para qualquer geo com queries localizadas** — BR/US voltaram
    manchetes reais medidas (56/79 outlets). A engine de pauta é multi-mercado de graça
    (fundação do white-label).

### Próximos passos (ordem)
1. Checkpoint/retomada (core — 1 sessão dedicada)
2. POC lipsync Kling Avatar V2 (US$1-2) — **exige OK do Felipe**
3. n8n gates Telegram + auditorias TikTok/YouTube/IG em submissão
4. Analytics ingest real + avaliador visual
5. Pendências do Felipe: Labs remover vs real; OK do POC; contas sociais existem?

---


**Resumo em uma linha:** a geração de roteiro foi migrada de `gemini-2.5-flash` (morto por
cobrança GCP desde 06/08) para Claude com structured outputs, e a busca de pauta ganhou uma
regra escrita. **Nada foi testado contra a API real — falta a chave.**

### Atualizações desta sessão

1. **`src/app/api/ai/script/route.ts` migrado para Claude.** Saiu o `fetch` cru no Gemini,
   entrou o SDK oficial `@anthropic-ai/sdk@0.115.0` com `output_config.format` +
   `json_schema`. Modelo padrão `claude-sonnet-5`, sobrescrevível por `SCRIPT_MODEL` no env
   ou pelo campo `model` no body (existe só para o A/B cego contra `claude-opus-5`).
2. **Morreu o regex que raspava JSON.** A linha `content.match(/\[[\s\S]*\]/)` era ponto de
   falha silenciosa: qualquer variação de formatação quebrava ou entregava lixo. O schema
   agora impede o modelo de sair do formato, e `shotType` virou `enum` derivado de
   `SHOT_TYPES` — validado pela API, não pedido em prosa.
3. **`JSON ONLY. NO MARKDOWN. NO EXPLANATIONS.` removido do prompt** — virou lixo com o
   schema no lugar. O resto do prompt (personagens, slang, gancho, patrocinador falso) ficou
   **intacto de propósito**.
4. **`BALANCE_GATE` preservado.** Structured outputs garante o *formato*, não a contagem 4/4
   Boomer/Kev. A trava do incidente de 19/07 (5x1, Kev sumiu do vídeo) continua necessária.
5. **Regra de pauta escrita** no `CLAUDE.md` do studio: skill `last30days` antes de qualquer
   pauta entrar na fila, com a forma de busca (conflito, não assunto) e o filtro dos 3.

### Descobertas (o que não estava escrito em lugar nenhum)

- **`last30days` pelo CLI cru roda em modo degradado.** A saída avisa: *"If you are the
  reasoning model hosting this skill, YOU ARE the planner"* — sem `--plan` ele cai no
  fallback determinístico (caminho headless/cron). Invocar como skill de verdade, com o
  modelo montando o plano de busca. A medição de cobertura de 07/08 foi feita no modo pior.
- **`last30days` é instável entre execuções.** Mesma query (`Brisbane coffee prices`),
  minutos de diferença: primeira rodada reportou `Reddit: 6 threads / 1.054 upvotes`,
  as seguintes `0 threads`, `Sources: none`, zero URLs extraíveis. Fonte gratuita
  intermitente não sustenta pipeline que precisa de recibo em todo episódio.
- **Chamada local à API do studio exige Basic Auth.** `src/proxy.ts` protege tudo menos
  `/api/radar` e `/api/cron/trend-hunter`. Um 401 em teste local **não é bug** — falta o
  header. Receita: `AUTH=$(printf '%s:%s' "$STUDIO_AUTH_USER" "$STUDIO_AUTH_PASSWORD" | base64)`.
- **Sonnet 5 gera em 15-19s; Opus 5 em 24-27s.** Diferença de latência real, não de preço.

- **A skill `last30days` exige Python 3.12+ e o `python3` do sistema é 3.9.6** — ela nem
  inicia. Rodar com `~/.local/bin/python3.12`. Sem isso parece quebrada.
- **Cobertura real do `last30days` sem chave** (medido pelo `doctor` em 07/08): vivos =
  reddit (público), hackernews, github, web. **Quebrado = polymarket.** Desligados = tiktok,
  instagram, threads, youtube, x, linkedin, pinterest. Ou seja: as plataformas onde o B&K
  vive estão **mudas**. Serve para achar tema de notícia, **não** para ler tendência de
  short-form. Destravar é grátis: `brew install yt-dlp` e `last30days.py setup --github`.
- **Sonnet 5 e Opus 5 rejeitam `temperature`/`top_p`/`top_k` com erro 400.** O código antigo
  não mandava temperature (o Gemini usava o padrão alto dele), então a migração não quebra —
  mas o botão de variedade não existe mais. Para gerar N variantes do MESMO tema, a variação
  tem que ser pedida no prompt ("três ângulos distintos"), não sorteada.
- **O roteiro custa ~1% do episódio.** ~2.500 tokens de entrada + ~1.500 de saída: US$0,02 em
  Sonnet 5, US$0,05 em Opus 5, contra US$3–6 de render. Escolher modelo por preço aqui
  economiza centavos e coloca o risco na única etapa criativa do pipeline.

### ✅ RESOLVIDO ainda em 07/08 — a rota está VERIFICADA de verdade

O commit `dc6b183` foi feito quando a rota ainda era não-verificada. **Isso mudou.** Felipe
adicionou `ANTHROPIC_API_KEY` no `.env.local` e a rota rodou de ponta a ponta:
**8 gerações reais, HTTP 200 em todas, ~US$0,26 no total.**

- Primeira tentativa deu **401** — não era bug: é o Basic Auth do próprio studio
  (`src/proxy.ts`). Toda chamada local à API precisa do header
  `Authorization: Basic base64(STUDIO_AUTH_USER:STUDIO_AUTH_PASSWORD)`.
- Segunda deu **400 "credit balance is too low"** — a chave autenticava, a conta é que não
  tinha crédito. Felipe resolveu e rotacionou a chave.
- **Structured outputs confirmado:** 8 roteiros, zero campo faltando, zero `shotType`
  inválido, zero JSON malformado. Nenhum regex envolvido.

### Resultado do A/B — o modelo NÃO é a variável

4 temas × 2 modelos, julgamento cego (ordem sorteada por tema; gabaritos em
`04_Delivery/script_ab/gabarito*.json`). **Felipe aprovou os 8.**

**Conclusão: fica em `claude-sonnet-5`.** Se os dois são indistinguíveis para o único juiz que
importa, vence o mais barato e mais rápido — US$0,02 vs US$0,05, e 15-19s vs 24-27s por
roteiro. Opus continua a um `SCRIPT_MODEL=claude-opus-5` de distância.
**O que faz o trabalho é o prompt do Felipe, não o modelo.** Não gastar mais tempo comparando
modelo sem dado de retenção.

Artefatos preservados em **`04_Delivery/script_ab/`** (mesmo padrão do `audio_ab`): os 8 JSON,
os dois gabaritos, `roteiros.html` para leitura humana e `build-page.mjs` que o regenera.

### ⚠️ ACHADO GRAVE — `trend-hunter` é teatro, igual à aba Studio Labs

`src/app/api/cron/trend-hunter/route.ts` **não caça tendência nenhuma**:

- Os temas são um **array fixo no código** (linhas 25-29): NRL Grand Final, Aussie Housing
  Crisis, Brisbane Coffee Price. Três, sempre os mesmos.
- As fontes são comentários `TODO`: "Implement Google Trends RSS fetch", "Implement YouTube
  API search", "Implement TikTok Hashtag scrape". Nada implementado.
- O **"Viral Potential Score" é inventado** — `signal: 85 / 70 / 92` digitados à mão. A linha
  diz "INTELLIGENCE PHASE (Gemini 2.5 Flash)" e o código logo abaixo admite: `// Mock
  processing block`.
- URLs são `https://example.com/...`; o `supabase.from('trends').insert(...)` está comentado.
- **E responde `success: true, hunted: 3`.**

**Não existe banco de pautas no projeto.** A regra de pauta gravada hoje no `CLAUDE.md`
pressupõe uma fonte que não existe — é o buraco que o `last30days` deveria tapar.

### Decisão do Felipe: contagem de cenas é LIVRE

7, 8, 9 ou 10 não importa — o critério é **segurar o espectador** e ficar nas boas práticas de
vídeo viral. Consequências já aplicadas:

- Prompt trocou `exactly 8 scenes` por faixa livre (típico 7-10) + alvo de 35-75s.
- **`RUNTIME_GATE` novo**: rejeita acima de **90s** somando `durationEst`. A trava passou a ser
  duração, não contagem. Os 8 roteiros medidos ficaram entre 42s e 58s.
- O 4/4 estrito caiu por consequência. O `BALANCE_GATE` (mínimo 3 por personagem) continua —
  garante que o Kev não vire figurante (incidente 5x1 de 19/07).
- **Nada a jusante quebra com contagem variável** — verificado. Os índices fixos
  (`index === 7 → GOPRO_FISHEYE`) vivem no gerador de template offline do `script-engine.ts`,
  que não toca a saída da IA.
- **Custo:** cada cena é um clipe no Kling. 10 cenas ≈ 40% mais render que 7.

### 🧾 V2 DEFINIDA — CAMADA DE PROVA (recibos de jornal na tela)

**Pedido do Felipe (07/08):** durante a fala, entram na tela **prints de 5-6 veículos
conhecidos e confiáveis** cobrindo o mesmo assunto, **em ordem aleatória a cada vídeo**.
Um print é alegação; cinco veículos é consenso — o espectador não precisa confiar, ele vê.

Já estava registrado como lacuna em `docs/editing-retention-constitution.md`:
*"Captions, B-roll e publicação continuam pendentes"*. Agora tem desenho.

**MECANISMO ENCONTRADO E TESTADO — RSS de busca do Google News (grátis, sem chave):**

```
https://news.google.com/rss/search?q=<tema>&hl=en-AU&gl=AU&ceid=AU:en
```

Teste real com `brisbane coffee price`: **77 matérias, 34 veículos distintos** — SMH,
News.com.au, Nine.com.au, The Courier Mail, Time Out, BeanScene, ABC. Manchetes reais,
mesmo assunto. É exatamente o que o Felipe descreveu.

**ISSO RESOLVE DOIS PROBLEMAS COM UM MECANISMO.** A contagem de veículos **é** a detecção
de viral: 34 veículos cobrindo o tema é sinal **medido**, ao contrário do `signal: 92`
digitado à mão no `trend-hunter`. O mesmo RSS entrega a pauta validada **e** os recibos.
Confirma o instinto do Felipe: pauta vem de jornal, não de rede social.

**CORREÇÃO REGISTRADA:** eu havia recomendado ligar TikTok/Instagram/Threads via
`last30days.py setup --github`. **Não serve para isto** — aquilo traz post de rede social,
não manchete de veículo. Recomendação riscada.

**Atritos reais (medidos, não supostos):**

1. **Paywall.** SMH e Courier Mail (News Corp) são pagos — o print sairia com o muro.
   Livres e famosos, testados com HTTP: The Guardian AU (200), News.com.au (200),
   SBS (200), ABC (301→ok), Nine (301→ok), Time Out, The Conversation. **Allowlist resolve** —
   dá 6 fontes confiáveis sem tocar em paywall.
2. **Link do Google News é redirect** (`news.google.com/rss/articles/CBM...`), não a URL do
   artigo. Precisa resolver antes de printar. **Único risco técnico ainda não verificado.**
3. **Banner de cookie e detecção de bot** sujam o print. Mitigação: printar o **seletor da
   manchete**, não a página — já sai enquadrado para 9:16 e o banner fica fora.

**Desenho:**
```
tema → Google News RSS → filtra allowlist → escolhe 5-6 veículos
     → resolve redirect → print do seletor da manchete
     → embaralha ordem → overlay FFmpeg nos beats do roteiro
```
Embaralhar é uma linha: sorteia a ordem a cada vídeo, dois episódios nunca repetem sequência.

**Uso:** manchete + logo por poucos segundos, como citação em vídeo de comentário, é a
prática padrão do gênero; reproduzir a matéria inteira não é. Ninguém aqui é advogado.

### 🛠️ CONSTRUÍDO E FUNCIONANDO — `tools/capture-receipts.mjs`

```
node tools/capture-receipts.mjs "<tema>" [dias]
```

Playwright + Chromium instalados. Teste real (`"coffee price australia"`, 400d):
**5 de 6 veículos capturados** — Nine, Time Out, ABC, Guardian, 7NEWS.
Saída em `.tmp/receipts/<tema>/` + `receipts.json`.

**Decisões travadas no código, todas medidas e não supostas:**

1. **Recorte do TOPO, não do `<h1>`.** Printar só o h1 devolve **texto pelado** — sem logo,
   sem assinatura, sem data. Vira o mesmo cartão tipografado que a camada de prova existe
   para substituir. O recorte `{0,0,1000,560}` pega masthead + manchete + byline + data.
   **É a diferença entre prova e citação.**
2. **Bloqueio de anúncio na rede** (`page.route` + regex de ad hosts). Sem isso o Nine trouxe
   um banner dos Wallabies colado no logo. Anúncio no recibo confunde o que é a matéria.
3. **Data real do artigo, nunca o `pubDate` do feed.** Extraída da URL (`/2025-01-20/`) ou do
   `article:published_time`. Ver descoberta abaixo — o Google mente na data.
4. **`MIN_OUTLETS = 5`**: abaixo disso o script sai com código 2 e a mensagem "SEM PAUTA".

### ⚠️ DESCOBERTAS QUE MUDAM O DESENHO

**O `pubDate` do Google News não é confiável.** O feed datou como **março/2026** uma matéria
do ABC cuja URL é `/2025-01-20/` — **19 meses mais velha**. Montar recibo pelo `pubDate`
colocaria manchete de um ano e meio atrás na tela como se fosse notícia de hoje.
**Isso é pior que não ter prova.** Por isso a data sai do artigo, não do feed.

**"Várias fontes" e "notícia atual" estão em conflito direto:**

| Busca | Itens | Veículos |
|---|---|---|
| `brisbane coffee price` (sem filtro) | 77 | **34** |
| `brisbane coffee price when:7d` | **1** | **1** |

Os 34 veículos existem porque a busca varreu mais de um ano. **Isso vira a regra de admissão
de pauta, e é o sinal de viral MEDIDO** que substitui o `signal: 92` inventado:

> Se ≥5 veículos confiáveis cobriram o mesmo assunto nos últimos 7 dias, o assunto está
> quente e sustenta camada de prova. Se é preciso voltar 18 meses para achar 5, é tema
> perene, não notícia.

**O café de Brisbane REPROVA nesse critério.** Os 3 temas hardcoded provavelmente reprovam
todos.

### Falhas conhecidas da ferramenta (não resolvidas)

- **News.com.au falha** (`h1` timeout 15s) — provável detecção de bot. 5/6 é o número real.
- **Relevância não é verificada.** O RSS devolve matéria vagamente relacionada: o 7NEWS
  capturado é *"Best coffee subscription service: take 20 per cent off"* (conteúdo de
  afiliado) e o Guardian é um teste às cegas de café moído. **Nenhum dos dois corrobora
  "café está caro".** Recibo que não sustenta a fala é enfeite, não prova — falta um filtro
  de relevância entre a busca e a captura.
- **Espaço vazio do anúncio** fica no recorte depois do bloqueio (placeholder "Advertisement").
- **Nenhuma URL pode ser transcrita à mão.** Copiei um ID do Google News manualmente, troquei
  um caractere e recebi "invalid web address". Tudo por script.

**NÃO CONSTRUIR PROVA PARA PAUTA FALSA.** Os 3 temas do `trend-hunter` têm URL
`https://example.com/...`. Overlay de "prova" sobre notícia inexistente é fabricar
evidência — custo é a credibilidade do canal inteiro. A ordem é: pauta real → print → overlay.

### Pendências / próximos passos

- **A trava que mais importa para retenção não existe:** nada verifica se a última cena
  **paga** o que a primeira plantou. No A/B isso separou bom de fraco — o NRL do Sonnet abriu
  com "os refs roubaram a final" e fechou com "...wait, he said WHAT?", sem pagar nada. Exige
  julgar sentido, não contar campo: ou uma segunda chamada barata ao modelo, ou olho humano
  antes de renderizar.
- **PRÓXIMO PASSO ÓBVIO: escolher 1 dos 8 roteiros e renderizar.** O gargalo nunca foi
  escrever — está provado. Candidatos que fecham loop e cabem em qualquer plataforma:
  Brisbane Coffee (Opus, 53s) e NRL (Opus, 54s). Render 9:16 custa US$3-6; há US$17 no
  Replicate.
- **As outras rotas Gemini seguem no Gemini e seguem mortas**: `brainstorm`, `interview`,
  `mitigation`, `compliance`, `trend-hunter`, `image`, `cover-prompt`. Migrar é decisão do
  Felipe — não foi pedido nesta sessão.
- Continua valendo tudo da sessão 06/08 abaixo: **zero episódios publicados** é a pendência
  real.

---

## 🚀 SESSÃO 06/08/2026 — DUAS TRAVAS CAÍRAM; A ÚNICA PENDÊNCIA REAL É PUBLICAR

**Resumo em uma linha:** o projeto não tem problema técnico de bloqueio — tem **zero episódios
publicados**. Crédito e lipsync saíram do caminho nesta sessão; sobrou o P0a e a falta de
distribuição.

### Atualizações desta sessão

1. **P0b morreu** — Felipe tem **US$17** no Replicate. O handoff dizia "< US$5" desde 24/07 e eu
   repeti isso como fato atual. Era registro datado, não medição. Corrigido em 3 pontos do arquivo.
2. **P0 decidido** — lipsync: **opção 1, aceitar sem** (ver §P0). Decisão fundamentada em frames,
   custo US$0. P0d fechado junto.
3. **Nenhuma chamada paga** foi feita nesta sessão. Nenhum código de engine tocado.

### 🔎 Descobertas desta sessão (o que não estava escrito em lugar nenhum)

1. **A API do Replicate NÃO expõe saldo.** `GET /v1/account` devolve só identidade
   (`{type,username,name,avatar_url,github_url}`) — verificado 06/08, HTTP 200, sem campo de
   crédito. Saldo só no dashboard ou perguntando ao Felipe. **Nunca inferir crédito de documento.**
2. **O episódio original NUNCA teve lipsync.** `oatmilk.mp4` (drive T5 EVO, 3840×2160, 29.8s) —
   a régua de qualidade do Felipe — amostrado inteiro a 1fps: boca praticamente fechada o tempo
   todo, personagens quase estáticos. Nossos clipes crus do Kling **articulam mais** que a régua.
   Isso mata o P0 por evidência, não por opinião.
3. **Não existe rota de publicação.** `src/app/api/` = `ai, cron, episodes, keys, pipeline, radar,
   render, sentinel, trends, video`. Zero TikTok/YouTube/Instagram. Publicar hoje = **upload manual**.
4. **`getDetailedPrompt` (alvo do P3) só existe em `page_legacy_2024.tsx_backup`** — não está no
   código vivo. O P3 como escrito aponta para função morta; precisa ser reancorado antes de valer.
5. **Contradição do próprio handoff:** P0a estava 🔴 numa seção e ✅ em outra. Código confere
   (`4c0fde8`, `aspect` presente em `pipeline/run`, `render`, `video/generate`, `page.tsx`) — está
   **implementado e nunca validado com render pago**. Não é "não feito".

### 🔴 PENDÊNCIAS NOVAS — caminho até vídeo no ar (recomendação 06/08)

**Premissa honesta gravada:** "perfeitamente viral" não é parâmetro ajustável. Viralização é
resultado lido *depois* de publicar, não configuração aplicada antes. A engine hoje está calibrada
contra **zero pontos de dados reais** — todo refinamento adicional é validado contra intuição, não
contra retenção de audiência.

| # | Pendência | Custo | Quem |
|---|---|---|---|
| ~~V0~~ | ✅ **Billing do Google Cloud regularizado em 06/08** — sentinelas GREEN nas duas pontas. Ver §P0f. | — | feito |
| **V1** | **Render de validação, 9:16, 1 episódio.** 9:16 porque é onde o conteúdo vive (TikTok/Reels/Shorts). Valida P0a + encadeamento + wardrobe + camada de áudio de uma vez. **DESTRAVADO.** Autorizado pelo Felipe em 06/08; dispara pela UI local (o gate de aprovação é humano por design, e a produção não tem o fix da âncora do Boomer). | ~US$3–6 | Felipe dispara na UI |
| **V2** | **Felipe assiste e julga se é engraçado.** Limite real: Claude avalia enquadramento, LUFS, continuidade — **não avalia timing cômico**. Se não fizer rir, nenhuma métrica salva. | US$0 | Só Felipe |
| **V3** | **Confirmar se as contas sociais existem** (TikTok/YouTube/Instagram do Down Under Discourse). Se não existirem, isso bloqueia "hoje" e vem ANTES do render. | US$0 | Só Felipe |
| **V4** | **Upload manual dos primeiros ~10 episódios.** Não construir pipeline de publicação ainda. | US$0 | Felipe |
| **V5** | **Cadência > perfeição.** 10 episódios medianos em 2 semanas ensinam e performam mais que 1 perfeito em 2 meses. Custo marginal por episódio já é só US$3–6 + minutos. | — | Política |

### ⛔ O que foi DESRECOMENDADO de propósito (não fazer agora)

1. **Pipeline de publicação automática** — YAGNI. Automatizar distribuição de zero conteúdo é o
   VLAEG ao contrário: automatiza-se o determinístico *depois* de saber que o processo funciona.
   E com o histórico de gasto autônomo de 20/07, é a última coisa que deveria rodar sozinha.
2. **Reativar o n8n** — só depois do gate Telegram PRÉ-render.
3. **P3 (exploits neurológicos nos prompts)** — aplicar teoria de retenção antes de ter **um único
   dado de retenção** é otimizar no vácuo. Vale depois dos primeiros episódios, com números reais.
   (E o alvo está morto — ver Descoberta 4.)
4. **Deploy dos 33 commits** — não bloqueia publicar. Pode esperar.

### ✅ EXECUTADO 06/08 — P0a verificado visualmente pela 1ª vez (US$0) e um buraco fechado

A correção do formato (`4c0fde8`) nunca tinha sido **olhada**, só codada. Renderizei os recortes
reais das 3 âncoras com o filtro de produção (`anchorCropFilter`) e inspecionei:

| Âncora | 9:16 | Veredito |
|---|---|---|
| `master_kev.png` (focus 0.687) | rosto inteiro, centrado, orelhas encostando na borda | ✅ passa |
| `master_boomer.png` (era default **0.5**) | luva esquerda FORA do quadro, terço direito = TV vazia | ❌ **era bug** |
| `master_wide.png` | **decapita os dois** — sobra ombro do Boomer e pata do Kev, meio é TV/mesa | ✅ nunca usado em 9:16 (guarda confirmada) |

- **Buraco fechado:** `characters.ts` → Boomer ganhou `anchorFocusX: 0.44`. Em 30/07 só o Kev foi
  corrigido porque o desvio dele era gritante; o do Boomer é menor e passou batido. Testados
  0.40 (corta a luva direita) e 0.44 (cabeça centrada, as duas luvas inteiras) → **0.44**.
- **Guarda do two-shot CONFIRMADA no código:** `pipeline/run/route.ts:501` só usa `master_wide`
  quando `aspect === '16:9'`; `SOLO_SHOTS_IN_VERTICAL` (linha 200) converte WIDE/OTS/GOPRO em
  enquadramento solo no vertical. O two-shot nunca chega ao 9:16.
- **Regressão protegida:** novo teste em `tests/prompt-aspect.test.ts` exige que **todo** personagem
  declare `anchorFocusX` — cair no centro é o bug, não o padrão seguro (nenhuma âncora tem o
  sujeito centrado). Teste **provado**: removendo o campo do Boomer ele falha com
  `boomer: sem anchorFocusX, cai no centro e deceps`. Suíte 60 → **61**, typecheck limpo.
- **O que isso significa pro V1:** o render pago deixou de ser o primeiro lugar onde o
  enquadramento seria testado. Um defeito que custaria US$3–6 pra descobrir foi achado a US$0.
- **Limite honesto:** validei o recorte da ÂNCORA. O que o Kling faz com ela a partir daí só o
  render real mostra.

### ✅ P0f — GEMINI NEGADO POR COBRANÇA (achado E RESOLVIDO em 06/08, mesma sessão)

**RESOLVIDO:** Felipe regularizou o faturamento no console do Google Cloud. Verificado logo depois:
`GET /v1beta/models` → **HTTP 200**, `gemini-2.5-flash` acessível. Sentinelas **GREEN nas duas
pontas** (local e produção), e a sonda do roteirista valida conteúdo, não só status:
`8 cenas, topico referenciado, balanco boomer/kev 4/4`. **V1 destravado.**
Tempo entre a descoberta e o conserto: minutos. Histórico do incidente abaixo.



**Sintoma:** clicar em START PRODUCTION no Studio devolve `NEURAL_LINK_SEVERED`. No servidor:

```
BRAINSTORM_API_FAIL: Error: Lightning dunning decision is deny
for project: projects/271640987369
   at POST (src/app/api/ai/brainstorm/route.ts:88)
POST /api/ai/brainstorm 500
```

- **Causa: NÃO é bug do Studio.** "Dunning" é cobrança de dívida — o projeto Google Cloud
  `271640987369` está com **faturamento suspenso/inadimplente** e a API do Gemini responde DENY.
- **Impacto: bloqueia tudo.** Brainstorm e roteiro morrem juntos; sem roteiro não há 8 cenas, logo
  não há o que renderizar. **A trava do V1 nunca foi o Replicate** (esse está com US$17 e a sonda
  do Kling está GREEN).
- **Atinge local E produção.** Sentinela local: `RED`. Sentinela de produção verificada em
  06/08 00:18 UTC: `RED` em `gemini_roteirista` (HTTP 500); as outras 3 (ElevenLabs, Kling,
  Supabase) seguem GREEN. Ou seja: só o roteirista caiu, e caiu **dentro das últimas ~11h** —
  o hook de abertura desta sessão ainda reportava as 4 sondas verdes.
- **A sentinela FUNCIONOU.** Não foi deriva silenciosa: a sonda `gemini_roteirista` existe desde
  19/07 exatamente para isso e pegou. O que faltou foi alguém olhar o RED entre a quebra e agora.
- **🔴 AÇÃO — só o Felipe resolve:** regularizar o faturamento do projeto Google Cloud
  `271640987369` (console.cloud.google.com → Billing). Nenhuma mudança de código conserta isso;
  trocar de key só resolve se a key nova estiver em OUTRO projeto com billing em dia.

### ✅ Teste de estresse E2E via browser (06/08) — o que passou e o que não

Percorrido o Studio real no navegador, do login ao gate pago. **Nenhuma chamada paga disparada.**

| Etapa | Resultado |
|---|---|
| Basic Auth + carga da home | ✅ |
| Navegação entre as 7 abas | ✅ |
| Aba COMMERCIAL (nova) | ⚠️ passou depois de corrigida — ver abaixo |
| Botão START PRODUCTION com campo vazio | ✅ corretamente **desabilitado** (não era no-op silencioso) |
| Medidor SIGNAL ao digitar o tema | ✅ |
| Brainstorm / geração de roteiro | 🚨 **HTTP 500 — Gemini negado (§P0f)** |
| Render pago | ⛔ inalcançável: sem roteiro não há cenas |

**Defeito achado e corrigido na galeria:** o preview usava o aspect NATIVO de cada asset, então o
card 9:16 virava uma coluna gigante e o grid saía desalinhado; e `object-cover` **cortava** a arte
— banner cortado não é o banner. Trocado por caixa de proporção fixa (4/3) + `object-contain`.
Continua sem layout shift (a caixa fixa também reserva altura). **Isto só apareceu porque a tela
foi OLHADA:** build, typecheck, 61 testes e lint estavam todos verdes com o grid quebrado.

### 🔎 Achados do E2E conduzido no navegador (06/08, 2ª passada — pós-billing)

Fluxo percorrido inteiro: tema → brainstorm → 8 seções → COMMIT TO TIMELINE → timeline com 8 blocos.
GIF da sessão: `boomer-kev-pipeline-e2e.gif`. **Nada foi gasto.**

1. **🔴 `aspect` NÃO é selecionável na UI.** `page.tsx` nunca envia o campo em `/api/pipeline/run`
   (grep: só há `aspect-video`/`aspect-[9/16]` de CSS). O backend aceita `9:16|16:9`, mas sem
   controle na tela sempre cai no default do schema. **O requisito do Felipe de 24/07 ("formato
   deve ser SELECIONÁVEL, não hardcoded") está METADE feito** — o handoff marcava ✅ cedo demais.
   Não bloqueia hoje (o default 9:16 é o desejado), mas 16:9 é inalcançável pela UI.
2. **🔴 Rótulo perigoso: o botão diz "RENDER SCENE" (singular) e renderiza o EPISÓDIO INTEIRO.**
   `aria-label="Initiate Render Cycle"`, chama `/api/pipeline/run` com as 8 cenas — **US$6.72**
   no orçamento exibido. Um rótulo no singular num botão que gasta 8 cenas é convite a engano.
3. **🟡 Vanity metrics voltaram por outra porta.** No Drafting Mode: "92% MOMENTUM",
   "DIRECTORIAL CONFIDENCE 100%", "RETENTION GOAL 90%+", "ENGAGEMENT VELOCITY: EXTREME",
   "ALGORITHM BIAS: FAVORABLE". São números inventados — não medem nada. Mesmo padrão da "nota
   viral" removida em 30/07 (§"O que foi DESCARTADO do vídeo, de propósito").
4. **🟡 Brainstorm leva ~28s** com esqueleto e sem indicador de progresso — parece travado.
5. **✅ O gate de aprovação usa `window.confirm()`** (`page.tsx:885`). Diálogo NATIVO bloqueia
   automação de navegador: **um agente não consegue atravessar a fronteira paga sozinho.** Isso é
   o gate funcionando como projetado depois do incidente de 20/07 — o clique que gasta é humano
   por construção. Registrado como propriedade desejada, não como limitação.
6. **✅ Qualidade do roteiro gerado (tema: regra sagrada da fila da padaria em Bondi):** on-topic e
   em personagem. Hook = *"Mate, you just don't cut in front of someone eyeing off the sourdough!
   That's a sacred rule at the Bondi bakery, fair dinkum!"*; sponsor falso = "Line Dominator 3000";
   Kev cético no lugar certo. 8 blocos, 0:48.

### 🧪 TESTE DE ESTRESSE DE USUÁRIO — varredura de TODAS as funcionalidades (06/08, via browser)

Percorridas as 7 abas e os controles principais. **Nenhuma chamada paga disparada.**

#### ✅ Funciona como deveria
- **DIRECTOR:** botão desabilitado com campo vazio; medidor SIGNAL; brainstorm gera 8 seções
  coerentes e no tema.
- **PRODUCTION:** timeline com 8 blocos; combos de enquadramento, personagem, ação, movimento de
  câmera e dinâmica de storyboard; orçamento ao vivo (US$6.72).
- **DOWNLOAD FULL SCRIPT (PDF):** exporta de verdade (`BK-MANIFEST-*.pdf`, 41KB).
- **E-KONTE:** layout de storyboard japonês com CUT/PICTURE/ACTION/AUDIO/TIME e durações por cena.
- **LIBRARY:** lista do Supabase, busca filtra corretamente, thumbnails e download.
- **ENGINE DNA:** specs dos personagens e link do repositório.
- **RADAR:** benchmarks com filtro por categoria.
- **COMMERCIAL:** ok após a correção de grid desta sessão.
- **Compliance Scanner:** roda de verdade e devolve análise substantiva (direito de imagem US/BR
  citando Código Civil art. 20, marca d'água do EU AI Act, recomendações).

#### 🚨 STUDIO LABS É INTEIRAMENTE SIMULADO — capacidade fabricada apresentada como real
`LabsPanel.tsx` — os próprios comentários dizem `// Simulated WebGPU Compilation` e
`// Simulated Autonomous Agent logs`:
- **"Compilação WebGPU"** finge carregar pesos do Llama-3-2-3B, compilar shaders e alocar VRAM.
  São `setTimeout` com texto. O header ainda exibe `RENDER: WEBGL_ACTIVE`.
- **"Diálogo local"** sorteia uma de **3 frases hardcoded** (linhas ~197-203).
- **"Orquestrador de agentes autônomos"** imprime logs falsos de caçador/roteirista/jurídico e
  termina com **`[Orquestrador] Enviando storyboard compilado para a fila de renderização no
  Replicate (Kling v2.6)`** — afirma ter enfileirado um render que **não existe**. Confirmado no
  navegador: zero requisições de rede.
- **Por que é grave:** viola a regra de honestidade do projeto (mesma família da "nota viral" e da
  rota `/admin` falsa, removidas em 30/07). Pior: um log que afirma ter enfileirado render no
  Replicate é desinformação perigosa num projeto que **já teve incidente de gasto autônomo**.
- **Decisão pendente do Felipe:** remover a aba, ou rotulá-la explicitamente como DEMO/MOCKUP na
  própria UI. Não corrigido nesta sessão — é escopo de produto, não bug.

#### 🔴 Outros defeitos encontrados
1. **Storyboard usa fotos de banco de imagem quebradas.** `GUIDE_IMAGES` (`characters.ts:167`)
   aponta para **Unsplash** — fotos genéricas que não têm nada a ver com Boomer & Kev, e que no
   teste apareceram **quebradas** (ícone de imagem falha no E-KONTE). O projeto tem as âncoras
   reais (`master_boomer/kev/wide.png`) que deveriam estar ali. Resto de scaffold.
2. **Modal do Compliance estoura horizontalmente.** Título vira "RIO / IANCE / ER" e o
   **nível de risco fica cortado** — uma ferramenta de compliance cujo veredito não se lê. O botão
   `RUN SCANNER` também nasce fora do campo de visão.
3. **Log de cada tecla digitada.** `DirectorTerminal.tsx:191` faz `console.log` a cada caractere
   ("Stream detected: B / Bo / Boo..."). 121 mensagens no console numa sessão curta; o texto do
   usuário vai inteiro para o console.
4. **Brainstorm leva ~28s** sem indicador de progresso (só esqueleto) — parece travado.
5. **Dois controles de câmera com o mesmo propósito** na mesma cena: "MOVIMENTO DE CÂMERA (PRESET)"
   e "DINÂMICA DE CÂMERA (STORYBOARD)", com opções equivalentes. Não verificado qual prevalece.

#### ⛔ Não testado, de propósito
Os 3 caminhos guardados por `window.confirm` nativo — render pago (`page.tsx:885`), síntese de
imagem paga (`DNAPanel.tsx:67`) e deletar episódio (`LibraryViewer.tsx:51`). Diálogo nativo
bloqueia automação; e os dois primeiros gastam. **Isso é o gate funcionando.**

### 🔴 Consequência de código pendente de permissão

`pipeline/run/route.ts:576-598` ainda dispara wav2lip nas 8 cenas de todo episódio — 8 predictions
pagas que **falham sempre** (queimam compute + latência de polling) antes de cair no fallback que
agora é o comportamento oficial. Remover é diff pequeno (apagar o `try/catch`, usar `klingVideoUrl`
direto). **Não aplicado:** regra inviolável #1 exige permissão explícita para tocar no core.

---

## ⚖️ DECISÃO ARQUITETURAL 05/08/2026 — NÃO reescrever o pipeline em n8n

Felipe perguntou se seria mais prudente escrever o projeto inteiro como pipeline n8n para ter
"fluxos robustos de execução". **Decisão: NÃO. Manter a divisão A.N.T. atual.** Registrado aqui
porque decisão de *não fazer* precisa ficar gravada — senão a pergunta volta em dois meses.

### O fato que decide (achado no código, 05/08)

`pipeline/run/route.ts:551` — `for (const scene of scenesToProcess)`. As cenas são **encadeadas**:
a cena N usa o último frame da cena N−1 como `start_image` (WP 1.6). É **dependência de dados
estrita**, não dívida técnica. Paralelizar quebra a continuidade visual.

→ O principal ganho de um orquestrador de fluxo (fan-out paralelo) **não tem onde ser aplicado**.
O pipeline é uma corrente de 8 elos, não um grafo.

### O teste aplicado: das 6 falhas reais documentadas, quantas o n8n teria evitado?

| Falha | n8n evitaria? |
|---|---|
| Sujeitos decepados (âncora 16:9) | ❌ é prompt/âncora |
| Lipsync: wav2lip não detecta rosto animal | ❌ é incompatibilidade de modelo |
| 429 do Replicate (job `b66b3c3b`) | ❌ já corrigido em código |
| `.env` apagado no deploy | ❌ é o rsync do `deploy_studio.sh` |
| Sentinela tomando 401 | ❌ é auth |
| **Render não-autorizado (20/07 e 22/07, US$3–6)** | ❌ **o n8n CAUSOU** |

**Zero de seis.** A mais cara foi causada pela camada n8n rodando com autonomia.

### O que se perderia

- **60 testes unitários + `tsc`**. `editing-policy.ts` é função pura, testável em ms e a $0. Em
  nodes n8n vira JSON de workflow: fora do `npm run test:unit`, fora do CI, **só validável
  executando — e executar custa dólar**. Pior trade possível para um projeto travado em crédito.
- **Visão white-label** ([[white-label-vision]]): um codebase parametrizado escala pra N marcas;
  workflow visual vira N workflows pra manter.

### O que fica valendo (já é o invariante A.N.T. deste arquivo)

```
Camada 2 (n8n) — gatilho, roteamento, APROVAÇÃO HUMANA
Camada 3 (API routes + tools/) — motor determinístico e testável
```

### O que realmente falta de robustez — é código, não orquestrador

1. **🔴 Checkpoint / retomada da cadeia.** Hoje, cena 6 de 8 falhando em produção → `throw`
   derruba o job e as cenas 1–5 **já pagas** vão pro lixo; repaga tudo do zero. Os clipes já
   existem em `.tmp/sync_<jobId>_<sceneId>.mp4`; falta persistir estado do job e permitir
   "continuar da cena 6". **Este é o único buraco de robustez que custa dinheiro de verdade** — e
   não some com n8n: erro no meio da corrente exige a mesma decisão de retomada em qualquer stack.
2. **🔴 Gate de aprovação Telegram PRÉ-render** (hoje o approve é pós — foi assim que gastou
   sozinho). **Esse sim é trabalho de n8n**, pequeno e específico. Condição pra reativar o
   workflow `n6qm9qMxEFvvkU8C`.

### O que reverteria esta decisão (critério falsificável)

- jobs que atravessem **dias** com espera humana no meio (estado durável do n8n ganha do processo Node);
- alguém **não-dev** precisando editar o fluxo;
- muitos episódios concorrentes de clientes distintos, com fila e prioridade.

Nenhum é verdade hoje: **zero episódios validados** e um único usuário.

### Correção de fato

`GEMINI.md` v3.2 invariante 5 dizia "as 8 cenas já disparam em paralelo". **Estava desatualizado** —
foram paralelas, estouraram o 429, e o fix de 24/07 as tornou sequenciais. Reescrito para descrever
o encadeamento como propriedade estrutural.

---

## 🔍 SESSÃO 05/08/2026 — A LACUNA DO VERIFICADOR (só doutrina, zero código)

Felipe trouxe um vídeo sobre *graph engineering* (harness → loop → grafos). Absorvido **apenas o
que sobrevive ao cruzamento com o estado real do projeto**. Nenhum código tocado, nenhuma chamada
paga, nenhum deploy.

### A descoberta

> **A sentinela verifica se a máquina está viva. Nada verifica se o resultado presta.**

Prova, dentro do próprio projeto: **19/07 a sonda deu 4/4 GREEN** contra produção. **24/07 o render
de validação saiu com os personagens decepados e zero lipsync nas 8 cenas.** Verde de infra e
produto quebrado coexistiram — e sempre coexistiram, porque medem coisas diferentes.

O mecanismo da falha tem nome: **quem produziu, conferiu.** O pipeline validou o formato pelo
**container** (`ffprobe` disse 9:16 ✅) — o metadado que ele mesmo tinha produzido — enquanto o
conteúdo dentro do frame estava destruído. Um avaliador sem esse contexto, olhando o frame, pegaria
na primeira cena. Reforça [[analise-rigorosa]]: provar a FONTE, criticar a COMPOSIÇÃO.

### A regra que entrou na constituição (GEMINI.md v3.2)

Bloco novo **"Verificação — produtor ≠ verificador"**, cujo item central é a **fronteira paga**:

| Faixa | O que | O loop de nota pode |
|---|---|---|
| **Acima da linha ($0)** | roteiro, prompt de cena, âncora, plano editorial, prompt de capa | **iterar à vontade** — reprovar e refazer quantas vezes precisar |
| **Abaixo da linha (pago)** | Kling, Replicate, ElevenLabs | **avaliar e PARAR** — dá nota, aponta defeito, devolve pro Felipe. Nunca re-dispara |

**Por quê:** o corte ≥85 com loop automático pressupõe iteração barata. Aqui cada ciclo custa
US$3–6 (o crédito hoje é US$17 — §P0b). Loop automático sobre render pago é incinerador de
dinheiro. Vale o ≥90 do protocolo global ("quando o erro é caro") — aqui o erro é sempre caro.

### O que foi DESCARTADO do vídeo, de propósito

1. **"Nota viral"** — vanity metric inventada. Foi removida da UI em 30/07; não volta por porta
   de trás. Nota só sobre critério observável no artefato.
2. **Escalar paralelismo ("100 de uma vez")** — as 8 cenas **já** disparam em paralelo e foi isso
   que estourou o 429 do Replicate (job `b66b3c3b`). Abaixo da fronteira paga, mais concorrência
   agrava o problema que já existe. O projeto não sofre de lentidão, sofre de **zero episódios
   reais validados** — paralelizar zero validações continua dando zero.
3. **`/ultracode` como comando** — não confirmado neste setup. Adotado o conceito, não o nome.
4. **Reconstruir metodologia** — ~80% do vídeo (loop com nota 0–100, corte ≥85, subagentes em
   paralelo sem contexto compartilhado) **já está** no `CLAUDE.md` global do Felipe, táticas 1 e 3.
   Era confirmação, não novidade.

### Limite honesto — isto NÃO destrava o projeto

Um avaliador de episódio precisa de um episódio. Sobrou **uma** trava na frente crítica:
**validação paga do formato selecionável (P0a — implementado em `4c0fde8`, nunca validado com
render real)**. Crédito deixou de ser trava (§P0b, US$17 em 06/08) e lipsync foi decidido
(§P0, opção 1 em 06/08). Esta sessão impede o *próximo* 24/07; não produz o primeiro episódio bom.

### Próximo passo derivado (não construído)

**Avaliador de episódio** — agente separado, contexto zero, recebe só o MP4 + âncoras dos
personagens e responde: fidelidade Boomer/Kev, algum sujeito cortado no frame, continuidade entre
cenas, e se rufo/risada caem nos beats prometidos pelo `editing-policy.ts`. Nota, defeitos, **e
para**. Só faz sentido depois do primeiro render real.

### Prova

Nenhum teste rodado — mudança é 100% documental (`GEMINI.md`, `HANDOFF.md`). Nenhum arquivo de
código tocado.

---

## 🎬 SESSÃO 31/07/2026 — EBOOKS INTERNALIZADOS COMO CONTRATOS

Felipe aprovou a incorporação complementar dos dois materiais:

1. `Ebook - Criando Thumbnail com IA [Pack Prompts]` → embalagem/capa.
2. `Ebook - Entenda a Estrutura e Como editar Vídeos Virais` → montagem, ritmo e retenção.

O primeiro já estava materializado no gerador de capa (ver seção própria abaixo), mas ainda não
ligado à UI/pipeline e não deployado. O segundo foi incorporado agora sem copiar alegações não
referenciadas como fatos.

### O que mudou

- `docs/editing-retention-constitution.md`: fonte operacional adaptada. Gancho, open loop,
  contraste, mudança de bloco, pico e payoff são princípios; quotas rígidas de cortes/efeitos não.
- `GEMINI.md`: constituição atualizada antes do código. Deadpan do Kev passa a ser explicitamente
  um pattern interrupt; áudio segue beats narrativos.
- `src/lib/editing-policy.ts`: plano puro e determinístico que converte posição da cena,
  personagem e emoção em `beats`, transições e cues de comédia.
- `/api/ai/script`: remove linguagem pseudocientífica/rigidez de “amygdala hijack” e “tom muda
  a cada 4 segundos”; preserva gancho imediato, contraste e payoff.
- `/api/pipeline/run`: substitui percentuais fixos de 42%/72% para rufo/risada por cenas
  escolhidas pelo plano editorial. Transições usam a mesma fonte de verdade. Logs do job agora
  mostram beats, transições e cenas dos SFX.

### Limites honestos

- Nenhuma chamada Gemini/ElevenLabs/Replicate, nenhum render pago e nenhum deploy.
- Captions, B-roll e publicação continuam não construídos; o ebook não altera esse estado.
- O fallback percentual do mix permanece apenas para chamadores sem plano editorial; o pipeline
  normal fornece o plano.
- A qualidade perceptiva ainda exige o primeiro render real e comparação com `oatmilk.mp4`.

### Descobertas duráveis

1. **O segundo ebook não exigia uma nova arquitetura:** roteiro, transições e mix já existiam.
   A menor mudança causal era criar uma fonte de verdade para a intenção editorial e ligar os
   componentes existentes a ela.
2. **O mix estava semanticamente cego:** rufo e risada entravam em 42% e 72% da duração,
   independentemente do que acontecia nessas cenas. Agora seguem sponsor beat e clímax.
3. **Pattern interrupt não significa hiperatividade:** a troca Boomer→Kev, uma pausa ou o
   deadpan já quebram o padrão. Efeito visual sem função pode reduzir clareza e identidade.
4. **Estrutura é contrato; timing é hipótese:** a sequência gancho→payoff é reutilizável, mas
   números universais de segundos/cortes sem fonte devem ser validados em episódios reais.
5. **Os ebooks são complementares:** thumbnail resolve embalagem/clique; edição resolve a
   experiência depois que o espectador entra. Nenhum dos dois substitui roteiro, personagem ou
   medição real de retenção.

### Próximos passos — ordem causal

1. **Ligar o gerador de capa à UI e ao pipeline**, preenchendo `thumbnailUrl` sem ainda gerar
   texto dentro do modelo.
2. **Escolher a composição determinística do título da capa:** recompilar ffmpeg com `drawtext`
   ou aprovar uma dependência Node (`sharp`/canvas). Não escolher silenciosamente.
3. **Adicionar um manifesto de edição ao job/episódio** com beats, transições e cues efetivamente
   usados, para auditoria posterior contra retenção.
4. **Validar o montador a $0 com clipes locais**, verificando no arquivo final se rufo/risada
   coincidem com as cenas planejadas e se os overlaps de transição não deslocam os cues.
5. **Preparar o primeiro render pago de validação 9:16**, somente após crédito Replicate e
   autorização explícita do Felipe; deployar antes os fixes locais já acumulados.
6. **Comparar frame a frame e por áudio com `oatmilk.mp4`**, registrando fidelidade dos
   personagens, enquadramento, continuidade, ritmo, punchline e qualidade do mix.
7. **Só depois do primeiro episódio real:** decidir captions, B-roll e regras de publicação.
   Não construir essas camadas com base apenas no ebook.
8. **Após publicação e dados suficientes:** confrontar as heurísticas do ebook com retenção
   observada; promover para regra apenas o que os resultados sustentarem.

### Prova

`npm run test:unit`: **60/60** · `npx tsc --noEmit`: limpo · `npm run build`: compilou ·
`git diff --check`: limpo.

---

## 🌐 ESTADO ATUAL DA PRODUÇÃO

| Item | Valor |
|------|-------|
| **URL Produção** | **https://boomerandkev.fgss.io** (LIVE; 401 sem auth, 200 com auth) |
| **VPS** | Hostinger `2.25.182.106`, root SSH, Ubuntu, Nginx 1.24.0 |
| **Processo** | PM2 `boomer-engine` na porta `3001` |
| **Reverse Proxy** | Nginx → `http://127.0.0.1:3001` |
| **SSL** | Let's Encrypt, expira 17/10/2026, auto-renew |
| **Deploy** | `./deploy_studio.sh` (build → verify → rsync → PM2 → health check) |
| **GitHub** | `fbgouveia/boomer-and-kev-studio` branch `restore-engine` |
| **n8n** | `https://n8n.fgss.io` (mesmo VPS, porta 5678) |
| **Supabase** | `ktysmnltubbfbvyjphdq` (Sydney ap-southeast-2) |
| **Nameservers** | Hostinger nativos (SEM API de DNS — só via hPanel) |
| **Acesso Studio** | Basic Auth obrigatório em páginas e APIs internas; credenciais apenas no `.env.local`/VPS |

---

## 📂 MAPA DE ARQUIVOS CRÍTICOS

| Arquivo | Função |
|---------|--------|
| `GEMINI.md` | Constituição do projeto (LEI). Leia inteiro. |
| `CLAUDE.md` | Comandos rápidos e filosofia de dev |
| `AGENTS.md` | 26 agentes de produção de conteúdo |
| `COMMERCIAL_CREATIVES.md` | Constituição da linha de anúncios e conteúdo comercial |
| `HANDOFF.md` | **Este arquivo** — estado entre sessões |
| `deploy_studio.sh` | Script de deploy para Hostinger VPS |
| `src/app/page.tsx` | Frontend principal (tabs: Studio, DNA, Library, Labs, Radar) |
| `src/app/api/ai/brainstorm/route.ts` | **Cérebro** — gera roteiros de 8 cenas com compliance/IP |
| `src/app/api/pipeline/run/route.ts` | Motor de renderização (voz → vídeo → ffmpeg) |
| `src/app/api/radar/route.ts` | Receptor de webhook do n8n (benchmarks/tendências) |
| `src/app/api/sentinel/route.ts` | Pré-voo — verifica saúde antes de gastar $ |
| `src/components/studio/IntelligenceRadar.tsx` | UI do radar de benchmarks |
| `src/components/studio/DNAPanel.tsx` | Painel de DNA dos personagens |
| `src/components/studio/LibraryViewer.tsx` | Biblioteca de episódios + X-Ray modal |
| `src/components/studio/LabsPanel.tsx` | Laboratório experimental |
| `src/components/Director/DraftingTable.tsx` | Mesa de direção (roteiro → render) |
| `src/data/radar.json` | Banco de benchmarks do mercado |
| `next.config.ts` | Config Next.js (`output: 'standalone'`) |
| `.env.local` | Chaves de API (dev local) |

---

## 🎨 SESSÃO 30/07/2026 — AUDITORIA DE UI/UX + FASE 1 DA REFATORAÇÃO

**Contexto:** Felipe apontou que a interface é o que trava o lançamento — sem confiança de que
todos os botões funcionam, copy sem linguagem clara para usuário final, UX/UI ruim, e a
preocupação de fundo de exportar como white-label. Pedido: medir tudo e refatorar.

### 📊 Medição da interface (números reais, não impressão)

| Eixo | Achado medido |
|---|---|
| Tipografia | **345** ocorrências entre 5px e 11px; apenas 3 em 12px. Interface inteira abaixo do piso legível |
| Contraste | **223** violações WCAG AA sobre `#000`: `white/20` = 1.66:1, `white/30` = 2.45:1, `white/40` = 3.66:1. O laranja `#FF5F1F` passa (6.91:1) |
| Feedback | **9** `alert()` nativos como sistema de erro/sucesso |
| Botões mortos | 2 sem `onClick` (suporte + 3 canais sociais) |
| Idioma | Labels EN + erros PT no mesmo fluxo |
| Monolito | `app/page.tsx` com **2.635 linhas**, 6 abas dentro |
| Nav | Arrays duplicados mobile/desktop com **ícones divergentes** para a mesma aba |
| White-label | **265** referências hardcoded a Boomer/Kev/Aussie/Roo/Koala em `.ts`/`.tsx` |

### 🚨 Descoberta grave: métricas inventadas na UI

A barra de status exibia telemetria **hardcoded**, violando a lei de honestidade do CLAUDE.md:
`RTX-4090 // ACTIVE`, `VRAM_LOAD 14.8GB / 24GB`, `LATENCY 18ms // OPTIMAL`,
`Confidence: 98.4%`, `ENGINE_STATUS: OPTIMAL`, `RENDER_CORE: TURBOPACK`.
Não existe GPU local — o render roda no Kling/Replicate, na nuvem. Turbopack é o bundler do
Next, não motor de render. Numa demo white-label isso é um comprador técnico derrubando o
produto em 30 segundos. **Tudo removido.** Métricas reais mantidas (duração, contagem de
cenas, custo estimado, saldo ElevenLabs via `balanceData`).

A rota `/admin` inteira era falsa: cenas hardcoded, `handleDownloadAssets()` e
`handleGenerateLocalTTS()` que só chamavam `alert()` descrevendo trabalho que não acontecia,
amarelo `#DFE104` violando o design system, e texto afirmando "montagem final é 100% MANUAL no
Adobe Premiere" — contradizendo o produto. Era órfã (nada linkava). **Removida.**

### ✅ Fase 1 executada (mecânica, sem decisão de design pendente)

- Piso tipográfico de 12px (`text-xs`) + degrau de 14px (`text-sm`) — zero abaixo de 12px
- Contraste: `white/10,/20`→`/50` (5.32:1); `/30,/40`→`/60` (7.37:1) — zero reprovações
- `src/components/ui/Toast.tsx` **novo** (~70 linhas, sem dependência nova — ponytail):
  auto-dismiss 5s, `aria-live="polite"`, ícone + cor (nunca só cor), `role="alert"` em erro.
  Montado no `layout.tsx`. Substituiu os 9 `alert()`
- Mensagens de erro traduzidas para inglês com **causa + caminho de recuperação**
- `TABS` como fonte única das abas (corrige ícones divergentes mobile/desktop)
- Rótulo visível no textarea principal (antes só placeholder)
- 4 imports órfãos criados pela mudança, removidos

**Verificação real:** `tsc --noEmit` limpo · build compila · **25/25 testes** · dev server
inspecionado em 1440px e 375px, `hasHorizontalScroll: false`. Ganho lateral: sem a telemetria
falsa, as métricas reais pararam de quebrar em duas linhas.

**Limite da verificação:** só as telas que renderizam sem autenticar em serviço externo foram
navegadas. Production/Library/Engine DNA/Studio Labs/Radar receberam as mesmas mudanças
mecânicas e compilam, mas **não foram inspecionadas visualmente aba por aba**.

### 🚨 A SENTINELA ESTAVA CEGA HÁ 4 DIAS (achado e corrigido 30/07)

Execuções do workflow `CmHQvdzX5Sk23n7y`: **success** até 26/07, **error** em 27, 28 e 29/07.
Erro no nó `Rodar Sondas`: `Authorization failed — Authentication required.`

**Causa-raiz:** o deploy de segurança de 27/07 (`b58f955`) pôs Basic Auth na borda. A sonda
batia em `https://boomerandkev.fgss.io/api/sentinel` **sem credencial** → 401 diário. Nenhum
alerta disparou, porque o alerta depende justamente do nó que morreu. Quatro dias sem
vigilância de contrato. Só apareceu porque o hook de sessão reclamou de "91h sem sonda".

**Duas correções, camadas diferentes:**
1. **n8n:** credencial `httpBasicAuth` criada (`Z9MEMLwSrFzbK6oe`, restrita ao domínio
   `boomerandkev.fgss.io`) e ligada ao nó `Rodar Sondas`. Backup do workflow anterior tirado
   antes do PUT.
2. **Código (`d9d83ab`):** o probe `gemini_roteirista` faz self-call
   `fetch(${SELF}/api/ai/script)` e também tomava 401. Adicionado `selfAuthHeader()` lendo
   `STUDIO_AUTH_USER/PASSWORD` (ambas já presentes no `.env` da VPS). O assert ganhou dica
   explícita no 401 p/ não re-diagnosticar isso.

**O produto NÃO estava afetado** — o único self-call do código é o da própria sonda.

### 🔥 BUG DE DEPLOY QUE APAGAVA O .ENV DE PRODUÇÃO (achado e corrigido 30/07)

O primeiro deploy dos 33 commits **falhou e reverteu sozinho**. Diagnóstico medido:

- o standalone do Next não contém `.env`
- `rsync -avz --delete .next/standalone/ → DEST_DIR/` portanto **apaga o `.env` remoto**
- o script antigo compensava reenviando `.env.local` incondicionalmente
- `38ec9bd` tornou o envio condicional a `DEPLOY_ENV_FILE`, **mas manteve o `--delete`**
- com `DEPLOY_ENV_FILE` vazio (o padrão): env apagado, nada enviado, app sobe sem variável
  nenhuma → health check vermelho → rollback

A mensagem `🔐 Ambiente remoto preservado` afirmava o oposto do que acontecia. O rollback de
`c83877c` funcionou exatamente como projetado e é o único motivo do site ter continuado no ar.

**Fix (`d8d8b61`):** `--exclude='.env'` no rsync do standalone + regressão em
`tools/test-deploy-script.mjs`, verificada nas duas direções (falha sem o fix, passa com ele).
O contrato anterior dizia "env seguro" e não pegava isto.

### ✅ DEPLOY CONCLUÍDO — produção agora em `d8d8b61`

Segundo deploy passou no health check na tentativa 1. Produção saiu de `21f09ae` e recebeu
**33 commits** de uma vez: toda a linha de robustez represada desde 27/07 + a Fase 1 de UI.

**Sentinela pós-deploy: GREEN nas 4 sondas** (primeira vez desde 26/07):
- `gemini_roteirista` — 8 cenas, tópico referenciado, balanço boomer/kev 5/3
- `elevenlabs_voz` — 18.4KB de áudio
- `replicate_kling` — kwaivgi/kling-v2.6 acessível, versão b13f36d03049
- `supabase_sydney` — escrita OK, RLS bloqueia anon

Verificado também: `401` sem credencial e `200` com credencial na borda pública; interface nova
confirmada visualmente em produção.

⚠️ **`Boomer & Kev Production Orchestrator` (`n6qm9qMxEFvvkU8C`) segue INATIVO** — confirmado
via API antes do deploy. Por isso o contrato novo das APIs pagas (Idempotency-Key + aprovação)
não quebrou chamador nenhum. **Antes de reativar:** adaptar o chamador n8n para enviar
`Idempotency-Key` + aprovação `n8n_manual` só depois do gate humano no Telegram.

### 🔴 Pendências desta frente

1. **Fase 2 (white-label de verdade):** hex cru → tokens semânticos + migrar os 265 hardcodes
   para consumir `src/data/characters.ts`. A fundação existe: o tipo `Character` já é bem
   modelado (voz, motion, wardrobe, âncora). É migração, não arquitetura nova. Ver [[white-label-vision]].
2. **Fase 3 (copy/IA):** renomear abas para linguagem de usuário — `ENGINE DNA` não diz a um
   comprador que é ali que se configuram os personagens. Idioma definido: **inglês só**.
3. **Fase 4:** quebrar o monolito de 2.635 linhas. Refactor puro, não muda nada para o usuário.
4. **Felipe deve fornecer:** URLs reais dos canais (Discord/YouTube/Instagram) e um contato de
   suporte, para os botões removidos voltarem funcionando.
5. **Passada visual aba por aba** nas 5 abas não inspecionadas.
6. **Deployar `672939d`** (fixes de fidelidade de personagem) — de propósito segurado para subir
   junto com o render de validação.
7. **Unificar `getDetailedPrompt`** (duplicado em `page.tsx`, só p/ PDF, sem os fixes de 30/07).
8. **Segredo dedicado para a sonda:** hoje a sentinela usa a Basic Auth humana do studio. O
   padrão mais limpo — já adotado por Radar e trend cron — é um Bearer próprio que falha fechado.
9. **Dead-man's switch:** o buraco de 27–29/07 não foi a sonda falhar, foi ninguém saber por 4
   dias, porque o alerta dependia do nó morto. Falta um alerta que dispare na AUSÊNCIA de sonda.
10. **Pré-voo obrigatório:** com a sentinela verde, torná-la gate antes de qualquer render pago —
    era exatamente para isso que ela foi criada (`deriva.yml`: `frequencia_sentinela: diaria + pre-voo`).
11. **Marca em SVG:** a do header é raster. Felipe decide entre vetorizar no Illustrator e passar
    o arquivo, ou autorizar redesenho do símbolo. Sem isso, a cor da marca não vira token na Fase 2.
12. **Deployar `c68569e`** (marca) — pode ir junto com `672939d` no próximo deploy.
13. **Marca ainda é hardcoded no JSX** (`<img src="/assets/branding/...">`). Em white-label, logo
    fixo no componente é o mesmo problema dos 265 hardcodes de personagem: precisa entrar na
    camada de dados junto com a Fase 2, não virar mais um caminho fixo.
14. **Camada de texto da capa** (passo 6 do workflow do ebook): o título sobre a imagem. **Decisão
    pendente do Felipe** — o ffmpeg desta máquina **não tem o filtro `drawtext`** (descoberto em
    30/07 tentando rotular testes). Ou recompila com libfreetype, ou faz por `sharp`/canvas em
    Node, que seria **dependência nova**. Sem isso a capa sai sem título.
15. **Ligar o gerador de capa na UI e no pipeline.** Ele está pronto e testado, mas ninguém o
    chama. De propósito: plugar junto com o render de validação, para o episódio sair com vídeo
    e capa no mesmo ciclo. Custo marginal baixo (Nano Banana é barato perto do Kling).
16. **Deployar `3eaefff` + `36be9e8`** junto com `672939d` e `c68569e` no próximo deploy.

### 🚦 O QUE REALMENTE TRAVA O LANÇAMENTO

Registrado explícito para não se perder entre as tarefas técnicas: **a engine nunca produziu um
episódio validado.** Pastas `Kling_Renders/`, `TikTok_Renders/`, `Instagram_Renders/`, `Scripts/`
e `Storyboards/` estão VAZIAS. Zero renders de validação pagos.

Todo trabalho de código a partir daqui é polir uma máquina não provada. O portão é:
1. Felipe recarrega crédito Replicate (hoje <US$5 → throttle 6/min bloqueia render de 8 cenas)
2. Autoriza ~US$3–6 por render, 2 renders (9:16 + 16:9)
3. Deployar `672939d` junto
4. Comparar frame a frame contra o `oatmilk.mp4` original do T5 EVO
5. Decidir lipsync animal (aceitar sem sync / testar engine que aceite focinho / Kling nativo)

### 📌 Achado do pipeline registrado nesta sessão (não é UI)

Auditoria do render 9:16 a $0: repliquei `reframeAnchorToAspect()` nas três âncoras.
`master_boomer` → ótimo (personagem inteiro, centrado); `master_kev` → passa mas
descentralizado, corpo cortado na borda direita; `master_wide` → **nenhum personagem**, só
mesa e mixer. O código já protege esse caso (`route.ts` linha ~470 só usa o two-shot em 16:9).
Ver [[analise-rigorosa]] e [[formato-selecionavel]].

### ✅ FIDELIDADE DE PERSONAGEM — 2 CAUSAS CORRIGIDAS (`672939d`, ainda NÃO deployado)

O "risco não provado" acima foi confirmado lendo o código e corrigido. Eram **três** defeitos:

**1. Prompt pedia DOIS personagens com âncora de UM (causa provável do que o Felipe percebeu).**
Em 9:16 a âncora é solo, mas o prompt seguia mandando a `cinematicRule` do `SHOT_TYPES`:
`WIDE` = "shows both characters", `OTS_BOOMER` = "over Kev's shoulder at Boomer". O Kling
recebia "os dois" com referência de um só e **inventava o segundo do zero, sem âncora**.
→ `SOLO_SHOTS_IN_VERTICAL` (WIDE / OTS_BOOMER / GOPRO_FISHEYE) + regra de enquadramento solo
vertical explícita: `no second host in frame`, `never cropped at the top`.

**2. `--ar` cravado em 9:16** mesmo com 16:9 selecionado — o formato era "selecionável" e o
prompt afirmava o contrário. → `--ar ${aspect}`.

**3. Âncora do Kev mal recortada.** O recorte 16:9→9:16 era sempre centrado, mas Kev está à
direita na arte: metade do quadro virava TV/Vegemite e a orelha saía cortada. Comparados
visualmente x=472 (atual) / 650 / 730 / 810 → **730** é o único com rosto centrado e as duas
orelhas inteiras.
→ **`Character.anchorFocusX`** (0..1 normalizado, não pixels — sobrevive a troca de arte em
outra resolução e serve white-label, onde a âncora é de outro personagem). `kev: 0.687`;
Boomer fica no default `0.5`, que já estava correto.
→ `anchorCropFilter()` extraído com `clip()` que prende o recorte dentro da imagem.

**Verificação:** expressão ffmpeg == recorte manual x=729 conferido por md5 (1px do alvo, por
arredondamento); **Boomer byte-idêntico** ao anterior (sem regressão); focus 0.99 / `NaN` /
`Infinity` / negativos não estouram. Suíte 25 → **33 testes**, e confirmei que os novos
**falham sem o fix** e passam com ele (`tests/prompt-aspect.test.ts`).

⚠️ **Não deployado de propósito:** muda o comportamento do render pago. Faz mais sentido subir
junto com o render de validação, para o efeito aparecer já na primeira execução.

📌 **Divergência conhecida:** `getDetailedPrompt` está duplicado em `page.tsx`. A cópia de lá só
alimenta a exportação de PDF (quem renderiza é o pipeline) e **não recebeu estes fixes** — os
manifestos em PDF vão mostrar o prompt antigo até alguém unificar as duas.

### 🎨 MARCA — o logo nunca tinha sido colocado (`c68569e`, NÃO deployado)

**Descoberta:** não era logo errado, era ausência de logo. Os dois pontos de marca ainda
tinham placeholder do scaffold:
- header: ícone genérico `BrainCircuit` da Lucide dentro de um quadrado laranja
- favicon: o **padrão do Next.js** (círculo preto com triângulo), arquivo datado de **04/02** —
  o dia em que o projeto foi criado. Seis meses no ar assim.

O único ativo de marca do projeto era `boomer-kev-commercial-creatives-logo.png`, que traz o
lockup da sub-linha comercial (símbolo + "BOOMER & KEV" + "COMMERCIAL CREATIVES").

**Como a variante Studio foi extraída.** Uma primeira tentativa por crop levou à conclusão
FALSA de que os colchetes de moldura estavam entrelaçados com as orelhas — as coordenadas do
recorte é que estavam erradas. Rotulagem de **componentes conectados** desfez o engano: são 7
componentes, e as 4 molduras são blocos isolados nos cantos, separáveis sem tocar no canguru
(70.566 px), no coala (83.497 px) e no play (19.739 px). Molduras e textos removidos por
componente, não por crop → fidelidade preservada, não é redesenho.

**Dois assets, decisões diferentes:**
- `public/assets/branding/boomer-kev-studio-mark.png` — fundo transparente. O quadrado laranja
  do header saiu junto: a marca já carrega o laranja, o container duplicava.
- `src/app/icon.png` — fundo **preto**, não transparente: o coala é branco e sumiria numa aba
  de tema claro.
- `src/app/favicon.ico` (padrão do Next) removido — tinha precedência sobre o `icon.png`.

**Verificado:** marca renderiza a 40px no header, `<link rel="icon">` emitido para `icon.png`,
build compila, 33/33 testes. Testado a 32px: legível sem as molduras, que eram o ruído.

⚠️ **Limitação:** é **raster**. Para logo, SVG seria melhor (escala e troca de cor por token,
que a Fase 2 vai exigir). Não há vetorizador nesta máquina (sem potrace/imagemagick/inkscape) e
recortar não separa as curvas do tufo do coala com fidelidade — um SVG honesto exigiria
redesenhar o símbolo, o que muda a marca. Decisão do Felipe: vetorizar no Illustrator e passar
o arquivo, ou autorizar redesenho.

### 🖼️ GERADOR DE CAPA / THUMBNAIL (`3eaefff` + `36be9e8`, NÃO deployado, $0 gasto)

**Origem:** Felipe pediu para internalizar o ebook `Ebook - Criando Thumbnail com IA
[Pack Prompts]` (74 páginas, método "Nano Banana Pro") e propor próximos passos.

**Descoberta que mudou a conversa:** `/api/ai/image` **já roda `gemini-3-pro-image`** — o
código tem a string literal `"Nano Banana Pro model"`. O ebook foi escrito exatamente para o
modelo que a engine já tem ligado. E **não existia passo de capa**: `thumbnailUrl` estava em
`src/types/index.ts` mas nada o preenchia. O fluxo ia roteiro → voz → Kling → montagem e parava.
Sem capa não há episódio publicável.

**O que o método entrega, e o que dele NÃO se aplica.** O valor não são os 50 prompts — é a
arquitetura, que é quase idêntica à que o pipeline de vídeo já implementa (`characters.ts` ↔
`subject`, `SHOT_TYPES`/`ANGLE_SPECS` ↔ `camera`, `lightingKey` ↔ `lighting`, `negative_prompt`,
`aspect`). Não se aplica: o ebook é **YouTube-cêntrico** (CTR, clique, 16:9) e o B&K é vertical —
no TikTok/Reels não existe thumbnail nesse sentido, o vídeo já começa tocando. Vale de fato para
YouTube e para a **Commercial Creatives** (peça estática de cliente). E os 50 prompts são para
sujeitos **humanos**: copiar sem ancorar produziria outro canguru a cada capa.

⚠️ **Dois números do ebook não devem ser repetidos como fato:** "90% da decisão de clique" e
"3-5 versões = 35% mais views". Sem fonte citada. Direção plausível, precisão de marketing.

**`src/lib/cover-prompt.ts`** (puro, testável a $0):
- 7 pilares na ordem do método (tokens no início pesam mais)
- personagem SEMPRE de `characters.ts` + âncora mestre como `inlineData`
- tipos `reaction` (1 personagem) e `versus` (Boomer × Kev, formato natural de podcast de debate)
- 9:16 **empilha** o versus — split lado a lado não cabe em vertical, mesma lição do vídeo
- espaço negativo p/ o título: faixa inferior no vertical, terço esquerdo no horizontal
- negativo de texto: modelo generativo escreve letra deformada
- `buildCoverVariations()` p/ o passo "gere 4-6, escolha as 3 melhores"

**`/api/ai/image`:** `aspectRatio` ganhou `9:16` (faltava, bloqueava capa vertical) e
`anchorAsset`, enviado como `inlineData` ANTES do texto.

**🔒 Furo de segurança que eu mesmo escrevi e fechei.** `anchorAsset` vem do cliente e vira
leitura de disco no servidor. O regex inicial **aceitava** `/assets/../../etc/passwd.png` — eu
só havia barrado traversal *sem* extensão de imagem. Fechado com lookahead contra `..` + a
checagem de caminho resolvido como segunda camada. Verificado nas duas direções: sem o
lookahead o teste falha nomeando o payload aceito.

**🐛 Defeito que só apareceu imprimindo o output real.** `defaultOutfit` já começa com "Wearing"
e as descrições já terminam em ponto → o prompt saía com `Wearing Wearing large red boxing
gloves` e `friendly expression..`. Os asserts de presença passavam. **Lição:** para gerador de
prompt, imprimir a saída real é parte do teste — asserção de presença não vê repetição.

Testes: 33 → **54**. Nenhuma chamada paga feita.

### 🧹 Nota de processo: CRLF

Scripts Python de reescrita em massa converteram CRLF→LF em `characters.ts`,
`DraftingTable.tsx` e `TrendsFeed.tsx`, inflando o diff (360 linhas para uma mudança de 11).
Restaurado e conferido com `--ignore-all-space`. **Ao editar em lote neste repo, preservar o
final de linha original** — parte dos arquivos é CRLF.

---

## ▶️ RETOMADA IMEDIATA (estado autoritativo em 29/07/2026)

**HEAD de trabalho consolidado em `95d4196` (`restore-engine`). Linha de robustez até `e5f8488`; estratégia e Foundation Pack comercial até `95d4196`. Último workflow remoto `Quality` do código: run `30449855101`, aprovado em 29/07/2026. Produção permanece nos deploys `f983dd7`, `b58f955` e `21f09ae`; nenhum dos aprimoramentos posteriores foi deployado.**

**Código ainda não deployado (`38ec9bd` → `4f011f2`; 29/07):** higiene/rollback do standalone, fail-fast do deploy, idempotência do pipeline pago, CI, integridade/recuperação do job store, gate financeiro, endurecimento da borda HTTP e testes unitários do roteiro/validações. `.tmp` foi excluído do file tracing; o artefato caiu de 713 MB para 90 MB e ganhou `npm run verify:standalone`. O rsync preserva o `.tmp` runtime da VPS. Jobs terminais agora removem somente seus intermediários (`audio/kling/sync/anchor/lastframe`), preservando estado, idempotência e vídeo final; órfãos reconciliados também são limpos. Os 631 MB históricos locais não foram apagados. Antes do upload, `deploy_studio.sh` cria backup da versão+env atuais; a nova versão só é aceita após health check HTTP 200/401. Falha restaura automaticamente backup+env, reinicia e verifica a recuperação, mantendo o comando como falho para não mascarar o incidente. Env remoto é preservado por padrão e só muda com `DEPLOY_ENV_FILE=/caminho`. `POST /api/pipeline/run` exige `Idempotency-Key` e aprovação explícita com até 10 minutos: concorrência/replay com a mesma chave+payload reutiliza o job; chave igual com payload diferente retorna 409; aprovação ausente/expirada retorna 403 antes de persistência/provedores. O mesmo contrato passou a proteger `/api/render`, `/api/video/generate`, `/api/ai/sync`, `/api/ai/voice` e `/api/ai/image`; respostas concluídas são reproduzidas sem nova cobrança e estado incerto falha fechado. O fallback automático entre Higgsfield/Kling/Luma foi removido para não cobrar dois provedores após timeout ambíguo. Registros pagos ficam no máximo sete dias, com teto de mil entradas. As UIs de render e imagem pedem confirmação humana e preservam chave+aprovação em retries incertos. Toda chamada HTTP das APIs/libs passa por timeout centralizado; 429 respeita `Retry-After`, esperas longas voltam ao chamador e erros de rede mutáveis não são repetidos cegamente. Estado de jobs é gravado atomicamente (`temp → rename`), carrega identidade da instância e jobs órfãos após restart são reconciliados para `FAILED/WORKER_RESTARTED` sem retry automático. IDs de job exigem UUID; IDs de cena aceitam apenas caracteres seguros, bloqueando traversal em caminhos intermediários. O pipeline principal rejeita Higgsfield em vez de cobrar Kling silenciosamente; a opção fica desabilitada até existir worker real. O VOICE_GATE checa configuração antes de persistir, evitando episódio fantasma quando a chave ElevenLabs está ausente. O proxy limita APIs a 60 req/min por cliente, mantém no máximo 10 mil clientes em memória, inclui `Retry-After`, cobre `PATCH` no CSRF e rejeita `Origin`/`Referer` inválidos sem crash. O motor usa UUID, aceita lista vazia ao adicionar a primeira fala e evita classificar `ai` dentro de outra palavra como inteligência artificial. Schemas limitam lote/duração/personagem/enquadramento/texto/chaves antes do fan-out de render. `.github/workflows/quality.yml` executa typecheck, 24 testes unitários, contrato do deploy, build e testes standalone de tamanho, segurança e idempotência sem secrets. Actions oficiais estão na versão corrente e fixadas por SHA imutável. O lint global continua vermelho por débitos preexistentes.

**Correção do contrato de retenção:** o prazo de sete dias vale somente para registros `COMPLETED`. Reservas `RESERVED`, cujo resultado externo é incerto, nunca expiram automaticamente e permanecem bloqueando a chave até reconciliação manual. Um teste regressivo dedicado eleva a suíte a 25 testes.

**Ponto exato de retomada:** a auditoria seguinte começou pela integridade dos arquivos persistidos de idempotência, sem alteração de código. `paid-operation.ts` e o replay do pipeline fazem `JSON.parse` seguido de coerção de tipo, sem schema runtime do conteúdo lido. A próxima rodada deve adicionar validação fail-closed para registro malformado/adulterado e testes que comprovem ausência de nova reserva/chamada paga; revisar também `jobId`, `payloadHash`, `scope`, `status`, datas e resposta persistida. Não houve áudio, provider pago, limpeza histórica nem deploy.

**Estado comercial atual:** `COMMERCIAL_STRATEGY.md` define Boomer & Kev como propriedade intelectual/audiência, com três motores de receita: media/patrocínio, Commercial Creatives e produtos/licenciamento. O pacote operacional está em `commercial/foundation-pack/`: media kit PowerPoint editável de nove slides, one-page, ofertas, briefing, proposta, rate architecture interno, brand-fit score, matriz de direitos, CRM e três campanhas-conceito. O deck é `pre-launch v0`, não inventa métricas e identifica concepts como demonstrações internas.

**Ponto comercial de retomada:** antes de qualquer envio externo, confirmar email comercial, entidade legal/invoicing, papel público do Felipe, naming canônico (`Boomer & Kev` versus `Down Under Discourse`), preços e métricas verificadas. Ainda faltam reel de 30–45 s, contrato revisado juridicamente e templates de relatório de 7/30 dias. Primeiro case recomendado: `Bushproof Multi-Tool`, por permitir prova física imediata com menor risco de claims.

### ✅ Concluído e em produção

- ✅ **Studio fechado com Basic Auth** — home, admin, sentinel e APIs internas retornam 401 sem credencial; assets de campanha seguem públicos. Radar/trend cron exigem Bearer próprio e falham fechados com 503 enquanto seus segredos não forem configurados. Deploys `b58f955` + `21f09ae`, verificados em produção.
- ✅ **Commercial Creatives formalizado e publicado** — linha de produção interna (não nova subsidiária), schema de briefing, formatos, regras de claims, logo e starter kit em `public/assets/commercial-creatives/`.
- ✅ **Double-fire do brainstorm corrigido** — lock síncrono com `useRef`; deployado.
- ✅ **Mix cômico deployado** — bed, ducking, rufo, risada e `loudnorm -14 LUFS`; teste A/B salvo.
- ✅ **WP 1.6/1.7 deployados** — encadeamento de último frame e transições `xfade`; 1.7 aprovado em teste $0, 1.6 ainda exige validação real paga.
- ✅ **Formato selecionável 9:16/16:9** (`4c0fde8`) — corrige sujeitos decepados (Kling herdava aspect 16:9 da âncora; agora reframe + target por formato). Ver §P0a.
- ✅ **wav2lip 404 corrigido** (`7f6f36a`, version hash) — MAS lipsync não detecta rosto animal → sempre non-lipsynced (§P0, decisão de arquitetura pendente).
- ✅ **Throttle Kling (429) + fallback de prod** (`db5011f`) — §P0b/P0c.
- ✅ **Direção de voz por personagem + emoção** (`78ddeca`) — fim do settings hardcoded (§P0e).
- ✅ **DESCOBERTA: vibe cômica = camada de áudio** (trilha+SFX+master do Premiere), ausente no pipeline. SFX absorvidos (`1262bbf`/`38d632a`): Funny_Song+Joke_Comedy_Drums+Hilarious_Laugh. Receita do original extraída (§DESCOBERTA GRANDE).
- ✅ **n8n cron DESATIVADO** — incidente de gasto autônomo (9 renders 20+22/07). §incidente.

### 🔎 Descobertas consolidadas

1. **Segurança:** o Studio estava público e APIs de custo usavam chaves do servidor sem autenticação global. Basic Auth corrigiu a borda; CSRF/rate limit sozinhos não eram autenticação.
2. **Automação fail-closed:** Radar tinha segredo-padrão previsível e `/api/cron/agent` estava público. O padrão foi removido; Radar/trend cron agora retornam 503 sem segredo dedicado.
3. **Áudio é a maior parcela da vibe:** roteiro já tinha estrutura; o salto perceptivo vem de voz dirigida + trilha + SFX + masterização.
4. **Lipsync humano não serve para rostos animais:** Wav2Lip não detecta Boomer/Kev; é decisão de arquitetura, não retry.
5. **Commercial Creatives é capacidade do Studio:** não é nova subsidiária. Os assets são públicos intencionalmente; o painel operacional continua privado.
6. **Deploy inflado:** causa confirmada em `.tmp` (631 MB). Correção local reduz o standalone de 713 MB para 90 MB e preserva separadamente o `.tmp` runtime da VPS; ainda falta deploy.
7. **O ativo comercial é audiência + IP, não “produção com IA”:** tecnologia deve permanecer infraestrutura; o valor público acumula em Boomer & Kev.
8. **Produção e direitos não são o mesmo produto:** publicação, licença de uso, mídia paga e exclusividade precisam ser precificadas separadamente.
9. **Merch deve nascer do conteúdo:** validar bordão/objeto por waitlist e pré-venda antes de estoque.

### 🔴 Pendências reais — ordem atual

0.5 **🧪 DEFEITOS DO TESTE DE ESTRESSE (06/08)** — em ordem de gravidade:
   - **D1 🚨 STUDIO LABS simulado** — decidir: remover a aba OU rotular DEMO/MOCKUP na UI.
     Decisão de produto do Felipe; o log falso "enviando para a fila do Replicate" é o pior item.
   - **D2 🔴 `GUIDE_IMAGES` são fotos do Unsplash e estão quebradas** — trocar pelas âncoras reais
     (`master_boomer/kev/wide.png`), que já existem em `public/assets/`.
   - **D3 🔴 `aspect` não é selecionável na UI** — requisito de 24/07 está metade feito.
   - **D4 🔴 Botão "RENDER SCENE" (singular) renderiza o episódio inteiro por US$6.72** — renomear.
   - **D5 🟡 Modal de Compliance estoura horizontal** e corta o nível de risco; `RUN SCANNER`
     nasce fora da vista.
   - **D6 🟡 Vanity metrics no Drafting Mode** (92% MOMENTUM, CONFIDENCE 100%, RETENTION GOAL 90%+,
     ENGAGEMENT VELOCITY EXTREME) — números inventados, mesma família da "nota viral".
   - **D7 🟡 `console.log` de cada tecla** em `DirectorTerminal.tsx:191`.
   - **D8 🟢 Brainstorm ~28s sem indicador de progresso.**
   - **D9 🟢 Dois controles de câmera redundantes** na mesma cena — verificar qual prevalece.
0. **🚀 PUBLICAR (V1–V5, sessão 06/08 no topo deste arquivo)** — render de validação 9:16 → Felipe
   julga → contas sociais → upload manual → cadência. É a frente que importa; o resto é secundário
   enquanto o número de episódios no ar for zero.
1. **Configurar segredos da automação:** criar `N8N_RADAR_SECRET` e `CRON_SECRET` na VPS e nos chamadores; até lá Radar/trend cron ficam 503 por segurança.
2. **Felipe ouvir os A/B:** `04_Delivery/audio_ab/`, materiais de voz e `voice_clone/candidatos/cand6.mp3`.
3. **Clone do Boomer:** Instant Voice Cloning no ElevenLabs usando o sample preparado; enviar `voice_id` para atualizar `characters.ts`.
4. ~~**Galeria Commercial na UI:**~~ ✅ **FEITO 06/08** — aba `COMMERCIAL` no Studio
   (`src/components/studio/CommercialGallery.tsx`). Lê o `manifest.json` de `public/` em runtime
   (o manifest é a fonte da verdade de quem publica, então não virou import estático).
   `aspect-ratio` vindo do campo `format` reserva a altura antes da imagem carregar (sem CLS),
   `loading="lazy"`, `alt` descritivo, estados de carregando/erro/vazio, e o `disclosure`
   ("concept — demonstração interna, não trabalho de cliente") em destaque, não em rodapé.
   Tipo da aba passou a ser derivado de `TABS` — a união estava escrita à mão em 2 lugares.
   **⚠️ Não confirmado visualmente:** build, typecheck, 61 testes e lint passam, e manifest +
   3 assets + home servem 200 no dev; mas ninguém OLHOU a tela renderizada ainda.
5. **Validação paga:** 2 renders (9:16 + 16:9) para validar chaining, enquadramento, wardrobe, áudio e custo real; exige autorização explícita (~US$3–6 cada).
6. ~~**Lipsync animal:**~~ ✅ **DECIDIDO 06/08** — aceitar a articulação do Kling (opção 1). Ver §P0. Falta só a consequência de código: remover a chamada wav2lip que falha sempre (pende permissão).
7. **Higiene de deploy/F1:** alteração local já exclui `.tmp` do standalone, preserva o estado runtime e aplica PM2 `--update-env`; falta revisar/configurar PM2 startup, adaptar o chamador n8n para enviar `Idempotency-Key` + aprovação `n8n_manual` somente após o gate humano no Telegram, deployar a mudança, arquivar handoffs antigos e apenas então avaliar tools mortos sem apagá-los silenciosamente.
8. **Plano-mestre antigo:** atualizar artifact `7e32cc32-4b8b-4033-b7fb-259f7247270c` se ele continuar sendo usado.
9. **Foundation Pack — decisões do fundador:** confirmar contato comercial, entidade legal, papel público, naming, preços e categorias proibidas antes de distribuição externa.
10. **Ativos comerciais restantes:** produzir reel, obter revisão jurídica do contrato e criar relatórios 7/30 dias.
11. **Primeiro case demonstrativo:** produzir `Bushproof Multi-Tool` quando a direção autorizar a próxima fase visual; manter disclosure de marca fictícia.

## 🎧 DESCOBERTA GRANDE (24/07): a vibe cômica era PÓS-PRODUÇÃO DE ÁUDIO
Drive externo **`/Volumes/T5 EVO/BOOMER AND KEV`** = projeto ORIGINAL (10GB): áudios, arte (`_bk`, Firefly), episódios finalizados (`Videos/1.THE OAT MILK BAN/`, `2.AFL X NRL`), projeto **Adobe Premiere** + pasta **`Epidemic Sound`** (SFX/música licenciada) + `Characters/footy` (SFX de comédia).

**Medição prova:** episódio original (oatmilk.mp4) áudio = **LRA 7.8 / mean -19.8 dB / pico 0dB** (mixado, punchy); nosso gerado = **LRA 1.9 / mean -27.3 dB** (TTS cru, sem trilha). O original tinha **trilha cômica + stingers (rufo/risada) + masterização** feitos à mão no Premiere. O pipeline NÃO faz nada disso → por isso a vibe sai chapada. O fix de voz (feito) é ~20% da vibe; os ~80% são essa camada de áudio.

**Já absorvido (trio completo de SFX):** `Funny_Song.mp3` (bed 73.6s) + `Joke_Comedy_Drums.mp3` (rufo 3s) + `Hilarious_Laugh.mp3` (risada 26.8s, extraída de zip em footy) em `public/assets/audio/`. Demo audível (bed+loudnorm) em `04_Delivery/audio_ab/` — subiu mean pra -16.5dB, mas LRA ainda 2.6 (falta ducking + stingers p/ dinâmica). Toda a arte-âncora no drive é 16:9 (sem vertical) — o fix de reframe por crop já cobre isso.

### ✅ IMPLEMENTADA E DEPLOYADA — Camada de áudio cômico no pipeline
`assembleVideo` agora adiciona: (1) **music bed** sob a voz; (2) **ducking** com `sidechaincompress`; (3) rufo em 42% e risada curta em 72% do episódio; (4) masterização `loudnorm=I=-14:LRA=7:TP=-2`; saída AAC 48 kHz. Teste $0 nos quatro pilotos passou: 30.16s, vídeo+áudio; A = -18.11 LUFS/LRA 3.9, B = -14.01 LUFS/LRA 3.3/pico verdadeiro -0.76 dBTP. A/B em `04_Delivery/audio_ab/`. **Falta Felipe ouvir.**

**RECEITA EXATA do original** (extraída do `boomer and kev.prproj` do OAT MILK BAN — Premiere): bed = **Rhodes.mp3 + Percussion.mp3**; stingers = **Double Hits.mp3 + Logo 01.mp3**; transição = **Transition Complex 14.wav** (whoosh); ambiência = **Flickering Torches.mp3**; voz = **monitor.show.audio.wav**. ⚠️ Esses arquivos NÃO estão no drive (bibliotecas externas Epidemic Sound / Premiere Composer) — re-sourciar equivalentes (temos Funny_Song + Joke_Comedy_Drums absorvidos como começo). Isso é o VLAEG puro: pipeline faz sozinho o que o Premiere fazia à mão.

**CONFIRMADO:** o roteiro NÃO é o problema da vibe — o `ai/script` + `ai/brainstorm` atuais já têm Hook→Conflito→Payoff turbinado (Amygdala Hijack, Anticipation Loops, Payoff Ending). A vibe chapada é 100% ÁUDIO (voz + falta da camada trilha/SFX). Doc criativo original absorvido em `docs/from-original/` (magnetic-storytelling, masterpiece-ui, production-export).

### 🔴 PENDENTE — Clonar a voz ideal do Boomer (ElevenLabs)
cena4 (`Piloto/`) = **voz ideal do Boomer** (confirmado Felipe). Sample de clone montado: **`04_Delivery/voice_clone/boomer_CLONE_cena4+cand2+cand5.wav`** (23.6s, normalizado). Falta: (a) Felipe ouvir `candidatos/cand6.mp3` e dizer se é voz limpa (se sim, adiciono → ~34s); (b) Felipe faz Instant Voice Cloning no ElevenLabs → manda o `voice_id` → troco em `characters.ts` `boomer.voiceId` → deploy. Conta tem eleven_v3 (audio tags) p/ A/B futuro. Ver [[capacidade-audio]].

## 🔴 PENDÊNCIAS ABERTAS (por prioridade)

### 🔴 P0a — SUJEITOS DECEPADOS: Kling sai 16:9, montagem corta p/ 9:16 (achado 24/07, render 393ef799)
- **Cadeia da causa-raiz (confirmada por ffprobe):** âncoras `master_boomer/kev/wide.png` são **16:9 (1376×768)**. Kling é image-to-video → **herda o aspect da `start_image`**, ignora `aspect_ratio:"9:16"` do payload → clipes crus saem **1928×1072 (16:9)**. `assembleVideo` faz `scale ...force_original_aspect_ratio=increase, crop=1080:1920` do CENTRO → mantém só a faixa central (tela/mesa) e **deceps os personagens** nas bordas.
- **Two-shot é impossível em 9:16 lado-a-lado:** `master_wide.png` tem Boomer à esquerda e Kev à direita — crop vertical nunca segura os dois.
- **REQUISITO do Felipe (24/07):** formato deve ser **SELECIONÁVEL** (9:16 **ou** 16:9), não hardcoded. Implementar flexibilidade:
  1. Param de formato no `runPipelineSchema` (ex: `aspect: '9:16'|'16:9'`, default a definir).
  2. Kling: passar `aspect_ratio` correto E usar `start_image` no mesmo aspect (âncora vertical p/ 9:16, landscape p/ 16:9), OU padding/reframe dinâmico da âncora.
  3. `assembleVideo`: `TARGET` derivado do formato escolhido (sem crop que deceps).
  4. 9:16: shots WIDE/OTS (two-shot lado-a-lado) precisam virar solo/OTS/empilhado — não cabem.
- **Lição de processo:** validar aspecto pelo container final é insuficiente — probar a FONTE (clipes crus) e criticar a composição. Ver [[analise-rigorosa]].

### ✅ P0e — Vibe da voz chapada (CORRIGIDO 24/07) — falta A/B com áudio
- **Sintoma (Felipe, ouvindo):** personagens sem ritmo cômico/alegre — entrega morna.
- **Causa:** pipeline + `ai/voice` mandavam `voice_settings` HARDCODED e IGUAIS pros dois (stability 0.5/style 0.5), ignorando o `emotion` da cena. O contraste cômico (Boomer maníaco × Kev deadpan) era apagado.
- **Fix:** `voice` config por personagem em `characters.ts` (Boomer stability 0.30/style 0.70; Kev 0.82/0.15) + `voiceSettingsFor(char, emotion)` que modula (quentes empurram, frias achatam). Pipeline e frontend usam. Build verde, check $0 OK.
- **Próximo nível (opcional):** conta tem **eleven_v3** (audio tags `[excited]`/`[sarcastic]`/`[laughs]`) — alavanca mais forte, mas precisa A/B ouvindo p/ tunar. Eu não ouço áudio → validação é do Felipe.

### ✅ P0d — Lipsync incompatível com rosto animal — DECIDIDO 06/08 (opção 1, aceitar sem lipsync). Ver §P0.

### P1 — Automação n8n → Radar (🔴 ALTA)
- **O quê:** Workflow no n8n que a cada 3 dias busca novas ferramentas/tendências de IA para vídeo
- **Fluxo:** Schedule Trigger → Pesquisa IA → Telegram (preview + aprovação) → POST `https://boomerandkev.fgss.io/api/radar`
- **Blocker:** Precisa configurar `N8N_RADAR_SECRET` no `.env` da VPS
- **Regra:** NADA é adicionado sem aprovação explícita do Felipe via Telegram

### P2 — Validação Financeira do Ciclo de Render (🔴 ALTA)
- **O quê:** Disparar 1 episódio completo (8 cenas) para validar custo real e qualidade
- **Valida:** Atuação antropomórfica, harmonia visual, custo por episódio (Kling + Replicate)
- **Status:** ZERO renderizações de validação foram executadas até agora

### P3 — Refinamento de Prompts com Neurological Exploits (🟡 MÉDIA)
- **O quê:** Aplicar pesquisa de retenção (hooks, pacing, Straight vs Funny Man) ao `getDetailedPrompt`
- **Status:** Relatório de pesquisa já gerado por subagente, NÃO aplicado ao código ainda
- **Referência:** Subagente `77d329fd-73d6-4f28-9d4f-6f55b7278260` (pesquisa de retenção)

### P4 — Wardrobe System E2E (🟡 MÉDIA)
- **O quê:** Pipeline já passa `wardrobe` metadata frontend → backend
- **Falta:** Testar com renderização real se roupas aparecem consistentes entre cenas

### P5 — Verificar .env de Produção na VPS (🟢 BAIXA)
- **O quê:** Confirmar que API keys (Anthropic, Kling, Replicate, Supabase, ElevenLabs) estão corretas
- **Adicionar:** `N8N_RADAR_SECRET` com valor forte
- **Local:** `/var/www/boomerandkev.fgss.io/.env`

### P6 — PM2 Startup Auto-restart (🟢 BAIXA)
- **O quê:** Rodar `npx pm2 startup` na VPS para sobreviver a reboots
- **Comando:** `ssh root@2.25.182.106 "cd /var/www/boomerandkev.fgss.io && npx pm2 startup && npx pm2 save"`

### ✅ P7 — RESOLVIDO (19/07 tarde): infra duplicada Docker vs PM2
- **Problema:** dois deploys do studio rodavam ao mesmo tempo na VPS — o container Docker
  `boomer_kev` (rede `n8n_default`, código VELHO, 6 cenas, sem /api/radar) e o PM2
  `boomer-engine` (produção pública, código novo). Os workflows do n8n (produção
  `n6qm9qMxEFvvkU8C` e sentinelas `CmHQvdzX5Sk23n7y`) apontavam para o container velho —
  o pré-voo vigiava código que não era o de produção.
- **Resolução:** 6 URLs repontadas nos 2 workflows para `https://boomerandkev.fgss.io`
  (mesmo caminho de usuários reais — nginx+SSL); container removido (imagem
  `boomer-kev-studio:latest` + `/root/boomer-kev-studio` preservados p/ rollback);
  sonda verificada 4/4 GREEN contra a produção (confirma código novo: "8 cenas");
  hairpin n8n→URL pública testado OK.
- **🔴 CONFIRMADO (24/07): gasto NÃO-autorizado aconteceu.** O workflow ATIVO disparou
  renders pagos sozinho — exec #122 (20/07): episódio de 8 cenas via Kling v2.6/Replicate
  (~US$3-6); exec #135 (22/07): também disparou o pipeline (n8n errou no Telegram, mas
  disparo é assíncrono → possível 2º gasto). **Workflow DESATIVADO via API 24/07 08:56 UTC**
  (`active:False`), ~3h antes do cron das 12:00 UTC de sexta. Valor exato: dashboard Replicate.
  **Antes de reativar:** por gate de aprovação Telegram PRÉ-render (hoje o approve é pós). Ver [[incidente-render-autonomo]].

### ✅ P0b — Crédito Replicate (RESOLVIDO 06/08 — Felipe confirmou US$17)
- **Era (24/07):** render de validação (job b66b3c3b) deu 429 na 2ª cena: "rate limit reduzido a 6/min, burst 1, enquanto <US$5 de crédito". Pipeline dispara 8 em paralelo → estourava.
- **Estado atual:** Felipe confirmou **US$17 em saldo (06/08)** — acima do limiar de US$5, throttle não se aplica. Deixa de ser trava.
- ✅ FEITO 24/07: `createKlingPrediction` com retry no 429 honrando `retry_after` (deployado) — creates sequenciais pautam na cadência permitida.
- ⚠️ **A API do Replicate NÃO expõe saldo.** `GET /v1/account` retorna só identidade (verificado 06/08, HTTP 200, sem campo de crédito). Saldo só no dashboard ou perguntando ao Felipe — **nunca afirmar nível de crédito a partir deste handoff**, que é registro datado, não medição.

### ✅ P0c — Fallback de prod (CORRIGIDO 24/07, deployado)
- **Era:** ao falhar o Kling em prod, o fallback buscava piloto inexistente → "Pilot video missing" enganoso, job FAILED.
- **Fix:** os 2 fallbacks agora, sem piloto (prod), falham com mensagem acionável nomeando a causa real (crédito/rate-limit Replicate) em vez de mascarar como sandbox. Sandbox segue funcionando em dev (pilotos locais).

### ✅ P0 — LIPSYNC: DECIDIDO 06/08 — aceitar sem lipsync (opção 1), definitivo
- **404 corrigido** (era endpoint por nome; community exige `version:` hash — trocado em `pipeline/run` + `ai/sync`, deployado). MAS ao rodar de verdade apareceu a causa REAL, nas 8 cenas:
  `LipSync failed: Face not detected! Ensure the video contains a face in all the frames.`
- **Causa estrutural:** wav2lip detecta rosto HUMANO; Boomer/Kev são canguru/coala (rosto animal) → nunca detecta. **Todo episódio cai no fallback non-lipsynced** (boca vem da articulação do próprio Kling + TTS multiplexado por cima, sem sync).
- **DECISÃO (Felipe, 06/08): opção 1 — aceitar sem lipsync.** Não é concessão; é paridade com a régua, por cima. Descartadas: (2) latentsync — gasto para resolver problema que a régua prova não existir, e a detecção de focinho tem o mesmo risco (modelos treinados em rosto humano); (3) Kling nativo com fala — custaria o ElevenLabs e o clone do Boomer, ou seja, trocaria o ativo bom (voz, ~80% da vibe) pelo problema falso.
- **EVIDÊNCIA que fundamentou a decisão (US$0, 06/08 — frames, não opinião):**
  - **Clipes crus do Kling** (`.tmp/kling_97b50c39-..._scene-...-0.mp4`, contact sheet de 18 frames do focinho): a boca **abre e fecha visivelmente**, mandíbula ampla, dentes à mostra. O Kling articula — não é boca parada.
  - **Episódio original** (`/Volumes/T5 EVO/.../1.THE OAT MILK BAN/artwork/final/oatmilk.mp4`, 3840×2160, 29.8s — a régua de qualidade do Felipe): amostrado inteiro a 1fps + detalhe no focinho. Boca **praticamente fechada o tempo todo**, personagens quase estáticos. **O original NUNCA teve lipsync.**
  - **Conclusão:** nossa articulação atual é *mais* viva que a do episódio que serve de régua. O P0 era trava documental, não técnica. O que separava nosso output do original sempre foi ÁUDIO (já corrigido), nunca sincronia de boca.
- **Ressalva registrada:** foi avaliada **articulação**, não **sincronia** — o Kling abre a boca fora dos fonemas do TTS. Se incomodar em tela cheia, o ajuste é de ENQUADRAMENTO (planos fechados no ouvinte durante a fala do outro), custo US$0, sem lipsync. Quem julga é o Felipe assistindo.
- **🔴 CONSEQUÊNCIA DE CÓDIGO AINDA NÃO APLICADA:** `pipeline/run/route.ts:576-598` continua disparando wav2lip nas 8 cenas por episódio — 8 predictions pagas que **falham sempre** (queimam compute + latência de polling) antes de cair no fallback. Aceitar a opção 1 implica remover essa chamada. **Não removido:** exige permissão explícita do Felipe (regra inviolável #1 — core da engine).
- Validação prova: 1.6 encadeamento ✅, 1.7 transições ✅, throttle ✅, episódio 8 cenas ✅ (MP4 46.6MB no Supabase, job 393ef799).

---

## ⛔ REGRAS INVIOLÁVEIS (O Felipe disse, está gravado)

1. **"Nenhuma atualização no core da engine (Kling, Replicate, ou dependências) será feita ou aplicada sem a minha permissão."**

2. **"Não estarmos literalmente trazendo os personagens das outras pessoas para dentro desse projeto."** → IP compliance guardrails injetados no brainstorm system prompt.

3. **"O canguru e o coala agirem como seres humanos, porém continuando ser animais."** → Filosofia central dos personagens.

4. **Ação cara ou irreversível exige OK explícito:** render (~US$3-6), publicação, exclusão, credenciais. Reversível e barato → age; caro ou irreversível → pergunta.

---

## 🏗️ ARQUITETURA EM PRODUÇÃO

```
                    ┌─────────────────────────────────────────┐
                    │         https://boomerandkev.fgss.io     │
                    │              (Nginx + SSL)                │
                    └──────────────────┬──────────────────────┘
                                       │ reverse proxy
                                       ▼
                    ┌─────────────────────────────────────────┐
                    │    Node.js PM2 (porta 3001)              │
                    │    Next.js 16 Standalone                 │
                    ├─────────────────────────────────────────┤
                    │  FRONTEND                                │
                    │  └─ page.tsx (Studio/DNA/Library/Labs/   │
                    │     Radar tabs)                           │
                    ├─────────────────────────────────────────┤
                    │  API ROUTES                               │
                    │  ├─ /api/ai/brainstorm (Claude → 8 cenas)│
                    │  ├─ /api/pipeline/run (voz→vídeo→ffmpeg) │
                    │  ├─ /api/radar (n8n webhook receiver)    │
                    │  ├─ /api/sentinel (pré-voo de saúde)     │
                    │  ├─ /api/render (Kling video gen)        │
                    │  ├─ /api/trends (Google Trends)          │
                    │  └─ /api/keys/balance (saldo APIs)       │
                    └──────────────────┬──────────────────────┘
                                       │
                    ┌──────────────────┼──────────────────────┐
                    │                  │                      │
                    ▼                  ▼                      ▼
              ┌──────────┐    ┌──────────────┐     ┌──────────────┐
              │ Supabase │    │  Kling/       │     │  n8n          │
              │ (Sydney) │    │  Replicate    │     │  (fgss.io)   │
              └──────────┘    └──────────────┘     └──────────────┘
```

---

## 🔍 DESCOBERTAS TÉCNICAS (para não repetir erros)

| Descoberta | Contexto |
|------------|----------|
| `pm2` global NÃO funciona via SSH remoto | PATH não carrega em sessão não-interativa. Usar `npx pm2`. |
| Hostinger não tem API de DNS | Registros DNS DEVEM ser criados manualmente no hPanel. |
| `AnimatedAgentList` era import morto | Componente nunca existiu. Removido. |
| Imports duplicados de `lucide-react` | `page.tsx` tinha a mesma lib importada em 2 linhas. |
| ElevenLabs key é escopada | `/v1/user` retorna 401 mesmo com billing OK. Só TTS prova o contrato. |
| Replicate 403 = escopo, não falha | Modelo restrito, não erro de auth. |
| Áudio silencioso = deriva grave | `pipeline/run` pode gerar vídeo MUDO e reportar sucesso. |
| `.env.local` foi copiada para VPS | Verificar se precisa de ajustes para produção. |

---

## 📅 HISTÓRICO DE SESSÕES

### Sessão 2026-07-30 (v4.0 → v5.0)
**Agente:** Claude Opus 5
**Foco:** Auditoria medida da engine + auditoria de UI/UX + Fase 1 da refatoração de interface
**Entregue:** medição do pipeline (pastas de produção vazias, zero renders de validação pagos,
fix de aspecto existe mas nunca foi provado); auditoria de UI com números (345 fontes < 12px,
223 violações de contraste, 9 `alert()`, 265 hardcodes de marca); Fase 1 executada e verificada
(build + 25/25 testes + inspeção visual 1440/375px); remoção de toda métrica inventada da UI e
da rota `/admin` falsa.
**Também nesta sessão:** sentinela estava cega há 4 dias (401 desde o deploy de Basic Auth) —
corrigida no n8n e no código; bug de deploy que apagava o `.env` de produção — achado por um
deploy real que falhou e reverteu sozinho, corrigido com regressão; 3 causas de infidelidade de
personagem corrigidas (`672939d`); marca do Studio colocada no header e no favicon (`c68569e`)
— até então eram placeholders do scaffold, o favicon era o padrão do Next desde 04/02.
**Deployado em 30/07** — produção saiu de `21f09ae` para `d8d8b61` (33 commits).
Sentinela GREEN nas 4 sondas pós-deploy. `672939d` fica NÃO deployado de propósito, para subir
junto com o render de validação. Ver seção "SESSÃO 30/07/2026" acima.
**Em 31/07:** marca do Studio (`c68569e`) e gerador de capa pelo método Nano Banana Pro
(`3eaefff` + `36be9e8`), este último com $0 gasto — nenhuma chamada paga.
**Suíte de testes:** 25 → **54**.

### Sessão 2026-07-19 (v3.0 → v3.1)
**Agente:** Gemini (Antigravity CLI) + Claude Opus 4.6
**Foco:** Deploy para produção + Intelligence Radar

**Feito:**
- Criada rota `/api/radar` (POST, Bearer token auth)
- Criado `deploy_studio.sh` (build + rsync + PM2)
- Deploy completo para VPS Hostinger (2.090 arquivos)
- PM2 `boomer-engine` rodando porta 3001
- Nginx reverse proxy configurado via SSH
- SSL Let's Encrypt gerado via Certbot
- **https://boomerandkev.fgss.io** → LIVE
- Corrigidos 3 erros de build (imports mortos/duplicados)
- Atualizado `GEMINI.md` v3.0 → v3.1

**Não feito:** P1-P6 listados acima.

</details>

<details>
<summary>Registro externo: FGSS Brain/Portfolio, 08/08/2026 — não pertence à fila Boomer & Kev</summary>

Este registro estava na raiz por engano. Preservado para rastreabilidade; não é uma instrução de execução para este projeto. Valores de segredo foram redigidos.

# HANDOFF - FGSS Brain Session (8 de agosto de 2026)

## 1. Pendências
- [ ] Configurar as variáveis `SUPABASE_SERVICE_ROLE_KEY` e `FGSS_MAIN_BRAIN_SECRET` (copiando a chave gerada: `[SEGREDO REMOVIDO DA DOCUMENTAÇÃO]`) no ambiente de produção real do Admin (VPS, Vercel ou Docker).
- [ ] Observar o funcionamento do transporte de telemetria do projeto piloto (`loja-a`) por 7 dias em staging/local antes de conectar os demais subprojetos.
- [ ] Validar a integração global de Claude e Gemini em cada ambiente antes de declarar que todas as LLMs usam o cérebro automaticamente.
- [ ] Decidir se a skill `andrej-karpathy/SKILL.md` (persona, 54 KB) permanece no repositório do cérebro ou migra definitivamente para as skills sob demanda.

## 2. Atualizações
- **Criptografia & Configuração:**
  - Gerado segredo criptográfico seguro de 32 bytes hex (`[SEGREDO REMOVIDO DA DOCUMENTAÇÃO]`) e configurado na variável `FGSS_MAIN_BRAIN_SECRET` no arquivo `.env` local do Felipe Portfolio.
- **Banco de Dados (Supabase):**
  - Aplicada a migração SQL do Supabase [`001_fgss_main.sql`](file:///Users/felipegouveia/Developer/CÉREBRO/FGSS MAIN BRAIN/supabase/001_fgss_main.sql) no projeto ativo `aifgtfwiqodikqhytcuh` (Felipe Portfolio).
  - Executadas com sucesso as consultas do validador SQL [`verify_fgss_main.sql`](file:///Users/felipegouveia/Developer/CÉREBRO/FGSS MAIN BRAIN/supabase/verify_fgss_main.sql) na instância Supabase, retornando zero linhas/anomalias (RLS e permissões ativas em todas as 8 tabelas).
- **Contrato Piloto:**
  - Cadastrado localmente (SQLite) e no banco remoto (Supabase) o contrato do primeiro projeto piloto (`loja-a`), contendo o coletor (`collector-loja-a`), a demanda (`custo-verificado`) e a política de observação (`policy-loja-a-custo`).
- **Testes & Validação:**
  - Executada a suíte com 30 testes unitários e de integração de telemetria no motor do MAIN BRAIN (exit 0).
  - Executados 11 testes unitários (`npm run test:main-brain`) no repositório do Felipe Portfolio (exit 0).
- **Ajustes de Hooks do Claude:**
  - Corrigido o aninhamento inválido de hooks no arquivo [`~/.claude/settings.json`](file:///Users/felipegouveia/.claude/settings.json), movendo os comandos `cat` diretamente para o array de `SessionStart`, garantindo que a injeção do protocolo mestre funcione no início das sessões.
- **Segurança e Versionamento:**
  - Criado arquivo `.gitignore` robusto no diretório de configuração do Claude (`~/.claude/`) para ignorar credenciais, histórico de sessão e caches caso o diretório seja versionado.
  - Adicionado `ignore = dirty` no arquivo `.gitmodules` do cérebro para evitar que o sync de parâmetros dinamizados suje a árvore do git de submódulos como o `code-graph-rag`.
  - Commits e pushes aplicados localmente e no repositório remoto.

## 3. Descobertas
- **Sintaxe de Hooks do Claude:** O hook `SessionStart` do Claude Code exige um array plano de ações de comando (com atributos `"type"` e `"command"`) diretamente sob `SessionStart`. O formato anteriormente usado (`{ "hooks": [ ... ] }`) impedia o correto processamento dos ganchos no início das sessões.
- **Controle de Submódulos Ativos:** Configurar `ignore = dirty` no arquivo `.gitmodules` é o padrão ideal para gerenciar submódulos que contêm arquivos dinamicamente alterados por scripts de sincronização de limites em tempo de execução (como `sync_runtime_config.py` modificando `.env.example` no `code-graph-rag`).

</details>

---

## 14/09/2026 — Handoff: "Offer Radar" registrado como coletor nº 4 deste projeto

### Pendências abertas
- Ideia matriculada no Registry (Arquiteto/IDEIAS
  `coletor-proposito-extracao/BRIEF.md`): coletor **Offer Radar** — varredura
  de ofertas/preços/ângulos de concorrentes para alimentar o competitivo.
  Estado `em_pesquisa`; é o ÚLTIMO da fila (Prospector CMS → DARKCHANNELS →
  UGC → este).
- ~~**Atenção:** esta pasta NÃO é repo git — o hand-off vive só local.
  Criar repo é decisão do CEO (pendência registrada no CÉREBRO/HANDOFF).~~
  **Correção 12/10/2026:** afirmação falsa. O projeto É repo git
  (`boomer-and-kev-studio`, remote `fbgouveia/boomer-and-kev-studio`, branch
  `restore-engine`). A nota foi escrita a partir da pasta vazia
  `PROJETOBoomer and Kev` (sem espaço), removida em 12/10. Nenhum repo novo é
  necessário; a pendência "criar repo" não se aplica.

### Instruções
- Payload: oferta, preço, ângulo, promessa, fonte, data — para o
  `gest-intel` (Inteligência Competitiva).
- Coletor determinístico (Camada 3 VLAEG); alvos públicos, sem login,
  robots.txt respeitado.
- Leis vigentes (CÉREBRO, 14/09): executor GLM 5.3 Flash, verifier Gemini
  3.8 Flash (linhagens cruzadas); dependências novas passam por SkillSpector.
