#!/usr/bin/env python3
"""Procesa assets Cap1 para el juego: PNG transparente (flood fill fondo
blanco conectado a bordes), retratos 3D y escenario reducido.
Salida: assets/cap1-game/"""
import pathlib
import numpy as np
from PIL import Image
from scipy import ndimage

d = pathlib.Path(__file__).resolve().parent.parent
out = d / "assets/cap1-game"
out.mkdir(parents=True, exist_ok=True)

NPCS = ["abuela", "mercader", "pescador", "agricultora", "tejedora",
        "orfebre", "nino-mensajero", "cacique"]
COMPS = ["bohio", "chagra", "balsa-laguna", "puesto-trueque",
         "canasta-alimentos", "arbol-andino"]


def transparent(src, dst, maxdim, protect_white=False, hole_thresh=240):
    """Recorte limpio sin halo blanco:
    1) fondo = blanco conectado al borde + huecos blancos encerrados
       pequeños (entre ramas/brazos; <2% del área, no toca ropa/sal);
    2) crecimiento del fondo por la franja JPEG casi-blanca de bajo
       color (defringe, máx. unas iteraciones desde el fondo);
    3) alfa suave en la banda de borde según blancura + desmezcla
       del blanco en píxeles semitransparentes (unmultiply)."""
    im = Image.open(src).convert("RGB")
    im.thumbnail((maxdim * 3, maxdim * 3), Image.LANCZOS)
    a = np.asarray(im).astype(np.int16)
    mn, mx = a.min(2), a.max(2)
    sat = mx - mn
    near_white = (mn > hole_thresh) & (sat < 30)
    lab, n = ndimage.label(near_white)
    border = set(np.unique(np.concatenate(
        [lab[0, :], lab[-1, :], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(border))
    # huecos encerrados: componentes casi-blancos pequeños no conectados
    total_px = lab.size
    for i in range(1, n + 1):
        if i in border:
            continue
        comp = lab == i
        if not protect_white and comp.sum() < total_px * 0.06:
            bg |= comp
    # defringe: expandir fondo por píxeles claros de bajo color
    fringe = (mn > (236 if protect_white else 208)) & (sat < 42)
    for _ in range(6):
        grown = ndimage.binary_dilation(bg) & fringe
        if (grown == bg).all():
            break
        bg = grown
    # erosión leve del objeto: 1px extra donde el borde sigue muy claro
    if not protect_white:
        bg |= ndimage.binary_dilation(bg) & (mn > 225) & (sat < 55)
    # alfa: 0 en fondo, suave en banda de 2px según blancura
    band = ndimage.binary_dilation(bg, iterations=2) & ~bg
    alpha = np.full(mn.shape, 255.0)
    white_score = np.clip((mn - 170) / 85.0, 0, 1) * np.clip(1 - sat / 90.0, 0, 1)
    alpha[band] = 255 * (1 - 0.85 * white_score[band])
    alpha[bg] = 0
    # unmultiply: quitar el blanco mezclado en semitransparentes
    rgb = np.asarray(im).astype(np.float32)
    af = (alpha / 255.0)[..., None]
    semi = (af > 0.03) & (af < 0.99)
    rgb = np.where(semi, np.clip((rgb - (1 - af) * 255) / np.maximum(af, 0.03), 0, 255), rgb)
    rgba = np.dstack([rgb, alpha]).astype(np.uint8)
    img = Image.fromarray(rgba, "RGBA")
    bbox = img.getbbox()
    if bbox:
        img = img.crop(bbox)
    img.thumbnail((maxdim, maxdim), Image.LANCZOS)
    # tras reducir, rematar alfa residual casi invisible y halo claro
    arr = np.asarray(img).astype(np.int16)
    kill = (arr[:, :, 3] < 40) | ((arr[:, :, 3] < 200) & (arr[:, :, :3].min(2) > 238))
    arr[kill, 3] = 0
    img = Image.fromarray(arr.astype(np.uint8), "RGBA")
    img = img.quantize(colors=128, method=Image.FASTOCTREE).convert("RGBA")
    img.save(dst, optimize=True)
    return img.size, dst.stat().st_size


total = 0
for slug in NPCS:
    size, n = transparent(d / f"assets/cap1-npcs/npc-{slug}-fondo-blanco.jpg",
                          out / f"npc-{slug}.png", 168,
                          protect_white=(slug == "mercader"))  # bloque de sal
    total += n
    print(f"npc-{slug}.png", size, n)
    # retrato 3D para diálogos: recorte cuadrado superior (cara/torso)
    im = Image.open(d / f"assets/cap1-npcs/npc-{slug}-modelado-3d.jpg").convert("RGB")
    w, h = im.size
    side = min(w, int(h * 0.72))
    im = im.crop(((w - side) // 2, 0, (w - side) // 2 + side, side))
    im = im.resize((176, 176), Image.LANCZOS)
    p = out / f"npc-{slug}-3d.jpg"
    im.save(p, quality=76, optimize=True)
    total += p.stat().st_size
    print(f"npc-{slug}-3d.jpg", im.size, p.stat().st_size)

ANIMALS = ["oso-anteojos", "condor", "venado", "puma", "armadillo", "colibri"]
for slug in ANIMALS:
    size, n = transparent(d / f"assets/cap1-animales/animal-{slug}-fondo-blanco.jpg",
                          out / f"animal-{slug}.png", 168)
    total += n
    print(f"animal-{slug}.png", size, n)
    # foto 3D para la ficha: imagen completa reducida
    im = Image.open(d / f"assets/cap1-animales/animal-{slug}-modelado-3d.jpg").convert("RGB")
    im.thumbnail((320, 320), Image.LANCZOS)
    p = out / f"animal-{slug}-3d.jpg"
    im.save(p, quality=78, optimize=True)
    total += p.stat().st_size
    print(f"animal-{slug}-3d.jpg", im.size, p.stat().st_size)

for slug in COMPS:
    size, n = transparent(d / f"assets/cap1-componentes/{slug}-fondo-blanco.jpg",
                          out / f"{slug}.png", 208,
                          protect_white=(slug == "canasta-alimentos"),  # sal
                          hole_thresh=222 if slug == "puesto-trueque" else 240)
    total += n
    print(f"{slug}.png", size, n)

esc = Image.open(d / "assets/escenarios/cap1-aldea-muisca-pixel.jpg").convert("RGB")
esc.thumbnail((960, 960), Image.LANCZOS)
p = out / "escenario-cap1.jpg"
esc.save(p, quality=74, optimize=True)
total += p.stat().st_size
print("escenario-cap1.jpg", esc.size, p.stat().st_size)
print("TOTAL bytes", total, "base64 aprox", total * 4 // 3)
