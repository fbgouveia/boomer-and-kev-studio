"""Storyboard gratuito (US$0): enquadramentos das imagens-chave do piloto, com as TVs preenchidas.
Uso (raiz do app): python tools/pilot/storyboard_frames.py <roteiro.json> <pasta em public/>
ponytail: enquadramentos fixos para 6 cenas; vira dado quando houver outro roteiro."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from assemble_episode import FONT, H, W, key_screens, lights, quads

BOX = [(95, 235, 890), (110, 360, 870), (215, 400, 745), (140, 440, 780), (0, 0, 1080), (60, 200, 960)]
script, out = json.loads(Path(sys.argv[1]).read_text()), Path(sys.argv[2])
assert len(script) == len(BOX)
sheet = Image.new("RGB", (3 * 400 + 80, 2 * 800 + 60), "black"); d = ImageDraw.Draw(sheet)
f = ImageFont.truetype(FONT, 20)
for i, (line, (x, y, w)) in enumerate(zip(script, BOX)):
    who = line["characterId"]
    fr = np.array(Image.open(f"design/rig-v1/pilot/kf_{who}_mcu_9x16_v2.jpg").convert("RGB"))
    im = Image.fromarray(key_screens(fr, quads(who), lights(7 if who == "boomer" else 11)))
    im = im.resize((W, H), Image.LANCZOS, box=(x, y, x + w, y + w * H / W))
    im.save(out / f"{line['id']}.jpg", quality=95)
    px, py = 20 + (i % 3) * 420, 20 + (i // 3) * 820
    sheet.paste(im.resize((400, 711), Image.LANCZOS), (px, py))
    rows, cur = [], f"{i + 1}. {who.upper()}:"
    for word in line["text"].split():
        if d.textlength(f"{cur} {word}", font=f) > 400: rows.append(cur); cur = word
        else: cur += " " + word
    d.multiline_text((px, py + 718), "\n".join(rows + [cur]), font=f, fill="white", spacing=2)
sheet.save(out / "storyboard.jpg", quality=92)
