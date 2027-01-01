#!/usr/bin/env python3
"""The NEW Holandés Nawar logo (logo 1, Dec 2026; sources in brand/logo-1/, palette in its LEEME.txt) → assets/img/.

The client's PNGs (3000 px wide, transparent) trimmed of their transparent margins, plus the SVGs next to them in
assets/img/svg/. Never use the old logo-nawar.png of the earlier ads.
  logo-principal-oscuro / -claro    «holandés NAWAR» with the gradient, for dark (navy, photo) / light backgrounds
  logo-principal-fondo-azul         the same on its own navy plate (not trimmed: the plate is the logo)
  logo-principal-blanco             all white (over footage)
  logo-nawar-oscuro / -claro        «NAWAR» only
  logo-n-oscuro / -claro            the N symbol only
The client's «corto-nawar» files have the tip of the N's petal cut off (their SVG viewBox starts at y −190, the petal
reaches −213): those two are rendered here from the SVG with the viewBox of the full logo (y −216, height 220), with
cairosvg, and the fixed SVG is what goes to assets/img/svg/.
Palette: navy #1D0084, background navy #160E70, action blue #2474E5, sky #4DA3FF / #8CC4FF, white #F7FAFF.
"""
import io, os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC, DST = os.path.join(ROOT, "brand", "logo-1"), os.path.join(ROOT, "assets", "img")
LOGOS = {
    "logo-principal-oscuro": "01-principal/holandes-nawar-principal-para-fondo-oscuro",
    "logo-principal-claro": "01-principal/holandes-nawar-principal-para-fondo-claro",
    "logo-principal-fondo-azul": "01-principal/holandes-nawar-principal-con-fondo-azul",
    "logo-principal-blanco": "03-un-solo-color/holandes-nawar-un-solo-color-blanco",
    "logo-nawar-oscuro": "04-corto-nawar/holandes-nawar-corto-nawar-para-fondo-oscuro",
    "logo-nawar-claro": "04-corto-nawar/holandes-nawar-corto-nawar-para-fondo-claro",
    "logo-n-oscuro": "05-solo-la-N/holandes-nawar-solo-la-N-para-fondo-oscuro",
    "logo-n-claro": "05-solo-la-N/holandes-nawar-solo-la-N-para-fondo-claro",
}

os.makedirs(os.path.join(DST, "svg"), exist_ok=True)
CLIPPED_VIEWBOX = ('viewBox="0.00 -190.00 830.09 194.00" width="1000" height="233.7"',
                   'viewBox="0.00 -216.00 830.09 220.00" width="1000" height="265.0"')

for name, src in LOGOS.items():
    svg = open(os.path.join(SRC, src + ".svg"), encoding="utf-8").read()
    if CLIPPED_VIEWBOX[0] in svg:                      # «corto-nawar»: re-render with the petal whole
        import cairosvg
        svg = svg.replace(*CLIPPED_VIEWBOX)
        im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), output_width=3000))).convert("RGBA")
    else:
        im = Image.open(os.path.join(SRC, src + ".png")).convert("RGBA")
    im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 2 else 0).getbbox())
    im.save(os.path.join(DST, name + ".png"), optimize=True)
    open(os.path.join(DST, "svg", name + ".svg"), "w", encoding="utf-8").write(svg)
    print(f"  {name}.png {im.size[0]}×{im.size[1]}")
