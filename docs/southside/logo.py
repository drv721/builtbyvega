"""Draws the Southside Drops logo (direction B, Daniel, Dec 17, 2026) as outlined vector paths.

Output: public/southside-drops/logo.svg (no background; made for the black tile on the case study).
Needs fontTools and brotli, kept out of the project (use a throwaway venv), and two font files
from Google Fonts saved beside this script:
  anton.woff2  Anton, with at least the letters S O U T H I D E R P
  noto.woff2   Noto Sans JP 900, with at least 南 and 側
Run: python3 docs/southside/logo.py
"""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

HERE = Path(__file__).parent
OUT = HERE.parent.parent / "public" / "southside-drops" / "logo.svg"
# The Shogun palette, as in public/southside-drops/concept.css
SILVER, WHITE, RED = "#c3c6cb", "#f7f7f5", "#e03a3e"

A = TTFont(HERE / "anton.woff2")
N = TTFont(HERE / "noto.woff2")

def path(font, s, x, base, size, track=0):
    gs, cm, hm = font.getGlyphSet(), font.getBestCmap(), font["hmtx"]
    k = size / font["head"].unitsPerEm
    pen = SVGPathPen(gs)
    for ch in s:
        g = cm[ord(ch)]
        gs[g].draw(TransformPen(pen, (k, 0, 0, -k, x, base)))
        x += hm[g][0] * k + track
    return pen.getCommands()

def width(font, s, size, track=0):
    cm, hm = font.getBestCmap(), font["hmtx"]
    return sum(hm[cm[ord(c)]][0] for c in s) * size / font["head"].unitsPerEm + track * (len(s) - 1)

def cap(font, size):
    gs, cm = font.getGlyphSet(), font.getBestCmap()
    bp = BoundsPen(gs)
    gs[cm[ord("H")]].draw(bp)
    return bp.bounds[3] * size / font["head"].unitsPerEm

s1 = 150
ch1, w = cap(A, s1), width(A, "SOUTHSIDE", s1, 3)
s2 = s1 * w / width(A, "DROPS", s1, 3)  # DROPS set to the same width as SOUTHSIDE
ch2 = cap(A, s2)
lead = 26
seal = ch1 + lead + ch2
k = seal * 0.40
kx = seal / 2 - k / 2
kanji = path(N, "南", kx, seal * 0.07 + k * 0.88, k) + " " + path(N, "側", kx, seal * 0.52 + k * 0.88, k)
tx = seal + 48
south = path(A, "SOUTHSIDE", tx, ch1, s1, 3)
drops = path(A, "DROPS", tx, ch1 + lead + ch2, s2, 3)
W, H = tx + w, seal
svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" role="img" aria-labelledby="t">'
    f'<title id="t">Southside Drops</title>'
    f'<rect width="{seal:.1f}" height="{seal:.1f}" fill="{RED}"/>'
    f'<path fill="{WHITE}" d="{kanji}"/><path fill="{WHITE}" d="{south}"/><path fill="{SILVER}" d="{drops}"/></svg>\n'
)
OUT.write_text(svg)
print("wrote", OUT)
