#!/usr/bin/env python3
"""Tiles de suelo Cap1: convierte las texturas generadas en tiles repetibles
sin costuras (mezcla toroidal con la copia desplazada media tile) de 256px."""
from PIL import Image, ImageDraw
import pathlib
import numpy as np

d = pathlib.Path(__file__).resolve().parent.parent
raw = d / "assets/cap1-game/tiles-raw"
SRC = {
    "hierba": "media-generation-seamless-tileable-texture-top-0-22de432b-917d-4868-87db-ebf013757d0d.webp",
    "tierra": "media-generation-seamless-tileable-texture-top-0-a0637c77-e470-491d-a958-77fcb5610255.webp",
    "arena": "media-generation-seamless-tileable-texture-top-0-b9105588-5f2b-4be5-92c2-0454813ce559.webp",
    "agua": "media-generation-seamless-tileable-texture-top-0-793b28be-a776-49a1-ae0e-04e8d7f8a06d.webp",
}
S = 256
yy, xx = np.mgrid[0:S, 0:S]
# peso: 1 en los bordes (manda la copia desplazada -> costura continua), 0 en el centro
wx = np.abs(xx - S / 2) / (S / 2)
wy = np.abs(yy - S / 2) / (S / 2)
m = np.maximum(wx, wy) ** 3
m = m[:, :, None]

for slug, f in SRC.items():
    im = Image.open(raw / f).convert("RGB")
    w, h = im.size
    crop = im.crop((w // 2 - 512, h // 2 - 512, w // 2 + 512, h // 2 + 512)).resize((S, S), Image.LANCZOS)
    a = np.asarray(crop).astype(np.float32)
    b = np.roll(a, (S // 2, S // 2), axis=(0, 1))
    out = np.clip(a * (1 - m) + b * m, 0, 255).astype(np.uint8)
    tile = Image.fromarray(out).quantize(colors=96, method=Image.MEDIANCUT)
    p = d / f"assets/cap1-game/tile-{slug}.png"
    tile.save(p, optimize=True)
    print(p.name, p.stat().st_size)

sheet = Image.new("RGB", (4 * 384, 420), (255, 255, 255))
dr = ImageDraw.Draw(sheet)
for i, slug in enumerate(SRC):
    tile = Image.open(d / f"assets/cap1-game/tile-{slug}.png").convert("RGB").resize((128, 128))
    for j in range(3):
        for k in range(3):
            sheet.paste(tile, (i * 384 + k * 128, j * 128))
    dr.text((i * 384 + 8, 392), f"tile-{slug} 3x3", fill=(0, 0, 0))
sheet.save("/tmp/tiles-mosaico-check.jpg", quality=90)
print("mosaico ok")
