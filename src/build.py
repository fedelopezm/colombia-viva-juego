#!/usr/bin/env python3
"""Genera index.html, src/index.html y el widget desde aventura-template.html,
embebiendo el sprite y las ilustraciones de personajes en base64."""
import base64, pathlib, re
d = pathlib.Path(__file__).resolve().parent.parent
s = (d / "src/aventura-template.html").read_text()
def b64(path, mime):
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()
full = s.replace("__SPRITE__", b64(d / "assets/exploradora-sprite-sheet.png", "image/png"))
for slug in re.findall(r"__IMG_([a-z0-9-]+)__", s):
    full = full.replace(f"__IMG_{slug}__", b64(d / f"assets/personajes/{slug}-web.jpg", "image/jpeg"))
(d / "src/aventura-widget.html").write_text(full)
page = full
for a, b in [("var(--hatch-widget-text)","#1c2733"),("var(--hatch-widget-surface-muted)","#eef4ea"),("var(--hatch-widget-surface)","#ffffff"),("var(--hatch-widget-border)","#cfd8c9"),("var(--hatch-widget-accent)","#2e7d4f"),("var(--hatch-widget-on-accent)","#ffffff"),("var(--hatch-widget-muted)","#5c6b5c")]:
    page = page.replace(a, b)
html = '<!DOCTYPE html>\n<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Colombia Viva — Aventura Pixel</title></head><body style="margin:0;padding:12px;background:#dff0d8;max-width:860px;margin-inline:auto">\n' + page + '\n</body></html>'
(d / "index.html").write_text(html); (d / "src/index.html").write_text(html)
landing = (d / "src/landing-template.html").read_text()
for slug in re.findall(r"__IMG_([a-z0-9-]+)__", landing):
    landing = landing.replace(f"__IMG_{slug}__", b64(d / f"assets/personajes/{slug}-web.jpg", "image/jpeg"))
(d / "landing.html").write_text(landing)
print("build ok", len(html), "landing", len(landing))
