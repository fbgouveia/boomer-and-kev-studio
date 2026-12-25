"""Imagem-chave gratuita (US$0): recorte local do personagem sobre a placa vazia do rig v1.
Uso: python compose_keyframe.py <boomer|kev> <recorte.png RGBA> <saida.jpg>
Recorte = rembg/u2net sobre public/assets/master_<personagem>.png.
ponytail: posições fixas por personagem para o MCU 9:16; se o rig mudar, reajustar aqui."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import binary_erosion, binary_fill_holes, gaussian_filter, label

who, cut, out = sys.argv[1:4]
CFG = {  # escala, topo e centro-x na placa 1080x1920
    "boomer": dict(plate="CAM_MCU_L_9x16_empty.png", scale=1.5, top=455, cx=545),
    "kev": dict(plate="CAM_MCU_R_9x16_empty.png", scale=1.3, top=500, cx=590),
}[who]
plate = Image.open(f"design/rig-v1/plates/{CFG['plate']}").convert("RGB")
im = Image.open(cut).convert("RGBA")
orig = Image.open(f"public/assets/master_{who}.png").convert("RGB")
a = np.array(im.getchannel("A")) > 128
lab, n = label(a)
a = lab == (np.bincount(lab.ravel())[1:].argmax() + 1)  # só o corpo principal
filled = binary_fill_holes(a)
filled[a.shape[0] // 2:] = a[a.shape[0] // 2:]  # fecha furo só na cabeça/orelhas
if who == "kev":
    d = Image.new("1", (a.shape[1], a.shape[0]))
    ImageDraw.Draw(d).polygon([(540, 570), (650, 570), (900, 768), (540, 768)], fill=1)
    filled &= ~np.array(d)  # tablet com logo de terceiros
a = binary_erosion(filled, iterations=2)
alpha = np.clip(gaussian_filter(a.astype(float), 1.0) * 255, 0, 255).astype("uint8")
orig.putalpha(Image.fromarray(alpha))
fg = orig.crop(orig.getbbox())
fg = fg.resize((round(fg.width * CFG["scale"]), round(fg.height * CFG["scale"])), Image.LANCZOS)
layer = Image.new("RGBA", plate.size)
layer.paste(fg, (CFG["cx"] - fg.width // 2, CFG["top"]))
res = plate.copy()
if who == "boomer":  # sombra de contato na bancada
    sh = layer.getchannel("A").transform(plate.size, Image.AFFINE, (1, 0, 0, 0, 1, -22)).filter(ImageFilter.GaussianBlur(16))
    sh = np.array(sh).astype(float) * 0.55
    sh[:1220] = 0
    res.paste((20, 10, 5), mask=Image.fromarray(sh.astype("uint8")))
res.paste(layer, mask=layer.getchannel("A"))
if who == "kev":  # bancada na frente do corpo
    px = np.array(plate)  # a cadeira da placa corta o friso: refaz com as colunas vizinhas
    for x in range(355, 680):
        dy = round(330 * 33 / 1080)
        src = px[1190 - dy:1236 - dy, x + 330].astype(float)
        gain = px[1240:1256, x].mean(0) / px[1240 - dy:1256 - dy, x + 330].mean(0)  # iguala o brilho local
        px[1190:1236, x] = np.clip(src * gain, 0, 255).astype("uint8")
    plate = Image.fromarray(px)
    m = Image.new("L", plate.size)
    ImageDraw.Draw(m).polygon([(0, 1240), (1080, 1207), (1080, 1920), (0, 1920)], fill=255)
    res.paste(plate, mask=m.filter(ImageFilter.GaussianBlur(1)))
res.save(out, quality=95)
