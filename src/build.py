#!/usr/bin/env python3
"""Genera index.html, src/index.html y el widget desde aventura-template.html,
embebiendo el sprite y las ilustraciones de personajes en base64."""
import base64, pathlib, re
d = pathlib.Path(__file__).resolve().parent.parent
s = (d / "src/aventura-template.html").read_text()
def b64(path, mime):
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()
full = s.replace("__SPRITE__", b64(d / "assets/exploradora-sprite-sheet.png", "image/png")) if "__SPRITE__" in s else s
for slug in re.findall(r"__IMG_([a-z0-9-]+)__", s):
    full = full.replace(f"__IMG_{slug}__", b64(d / f"assets/personajes/{slug}-web.jpg", "image/jpeg"))
for slug in re.findall(r"__ASSET_([a-z0-9-]+)__", s):
    f = d / f"assets/cap1-game/{slug}.png"
    mime = "image/png"
    if not f.exists():
        f = d / f"assets/cap1-game/{slug}.jpg"; mime = "image/jpeg"
    full = full.replace(f"__ASSET_{slug}__", b64(f, mime))
for slug in re.findall(r"__TILE_([a-z0-9-]+)__", s):
    full = full.replace(f"__TILE_{slug}__", b64(d / f"assets/cap1-game/tile-{slug}.png", "image/png"))
for slug in re.findall(r"__ANIMAL3D_([a-z0-9-]+)__", s):
    full = full.replace(f"__ANIMAL3D_{slug}__", b64(d / f"assets/cap1-game/animal-{slug}-3d.jpg", "image/jpeg"))
for slug in re.findall(r"__NPC3D_([a-z0-9-]+)__", s):
    full = full.replace(f"__NPC3D_{slug}__", b64(d / f"assets/cap1-game/npc-{slug}-3d.jpg", "image/jpeg"))
left = re.findall(r"__[A-Z][A-Z0-9_-]*__", full)
assert not left, f"placeholders sin reemplazar: {left}"
(d / "src/aventura-widget.html").write_text(full)
page = full
for a, b in [("var(--hatch-widget-text)","#1c2733"),("var(--hatch-widget-surface-muted)","#eef4ea"),("var(--hatch-widget-surface)","#ffffff"),("var(--hatch-widget-border)","#cfd8c9"),("var(--hatch-widget-accent)","#2e7d4f"),("var(--hatch-widget-on-accent)","#ffffff"),("var(--hatch-widget-muted)","#5c6b5c")]:
    page = page.replace(a, b)
head = ('<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
 '<title>Colombia Viva — Aventura Pixel</title>'
 '<meta name="description" content="Juego educativo en pixel art para que los niños aprendan la historia de Colombia: mapa de aventura, misiones, glosario y personajes históricos.">'
 '<meta name="theme-color" content="#2E7D4F">'
 '<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 100 100\'%3E%3Ctext y=\'.9em\' font-size=\'90\'%3E🇨🇴%3C/text%3E%3C/svg%3E">'
 '<meta property="og:type" content="website"><meta property="og:locale" content="es_CO">'
 '<meta property="og:title" content="Colombia Viva — Aventura Pixel">'
 '<meta property="og:description" content="La historia de Colombia, jugando una aventura para niños. Capítulo 1: los pueblos indígenas.">'
 '<meta property="og:url" content="https://fedelopezm.github.io/colombia-viva-juego/">'
 '<meta name="twitter:card" content="summary">')
html = '<!DOCTYPE html>\n<html lang="es"><head>' + head + '</head><body style="margin:0;padding:12px;background:#dff0d8;max-width:860px;margin-inline:auto">\n' + page + '\n</body></html>'
(d / "index.html").write_text(html); (d / "src/index.html").write_text(html)
landing = (d / "src/landing-template.html").read_text()
for slug in re.findall(r"__IMG_([a-z0-9-]+)__", landing):
    landing = landing.replace(f"__IMG_{slug}__", b64(d / f"assets/personajes/{slug}-web.jpg", "image/jpeg"))
(d / "landing.html").write_text(landing)
print("build ok", len(html), "landing", len(landing))
