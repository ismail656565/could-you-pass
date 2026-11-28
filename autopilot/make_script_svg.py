"""Schrift-Karte als SVG (Text in Pfade umgewandelt) für das Alphabet-Duell im flagduel-Renderer.

Aufruf:  python autopilot/make_script_svg.py <name> <NotoFamilie> "<Text>" [--fake]
Beispiel: python autopilot/make_script_svg.py th NotoSansThai "สวัสดีครับ"
Ergebnis: public/flags/script/<name>.svg (640×480, Papier-Hintergrund, Text als Pfade →
keine Schriftart im Render-Container nötig). In der Queue: "flag": "script/<name>".

Voraussetzung (nur beim Erzeugen): pip install fonttools uharfbuzz --break-system-packages
Schriften: Noto (SIL OFL) von raw.githubusercontent.com/notofonts/notofonts.github.io, z. B.
NotoSansThai, NotoSansLao, NotoSansGeorgian, NotoSansArmenian, NotoSansTamil, NotoSansMalayalam,
NotoSansDevanagari, NotoSansBengali, NotoSansSinhala, NotoSansKhmer, NotoSansMyanmar, NotoSansEthiopic,
NotoSansHebrew, NotoSansArabic, NotoSans (Latein/Kyrillisch/Griechisch).
Texte immer harmlos und überprüft (z. B. „Hello“, „Thank you“, Ländername in der eigenen Schrift).
"""
import sys
import urllib.request
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'public' / 'flags' / 'script'
CACHE = Path('/tmp/noto-fonts')
W, H, PAD_X, MAX_H = 640, 480, 50, 230
PAPER, INK = '#FFFFFF', '#18213A'


def font_file(family):
    CACHE.mkdir(parents=True, exist_ok=True)
    p = CACHE / f'{family}-Bold.ttf'
    if not p.exists():
        url = f'https://raw.githubusercontent.com/notofonts/notofonts.github.io/main/fonts/{family}/hinted/ttf/{family}-Bold.ttf'
        urllib.request.urlretrieve(url, p)
    return p


def make(name, family, text):
    path = font_file(family)
    blob = hb.Blob.from_file_path(str(path))
    face = hb.Face(blob)
    font = hb.Font(face)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf)
    tt = TTFont(str(path))
    gs = tt.getGlyphSet()
    order = tt.getGlyphOrder()
    upm = tt['head'].unitsPerEm
    pieces, x = [], 0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        pieces.append((order[info.codepoint], x + pos.x_offset, pos.y_offset))
        x += pos.x_advance
    total = x or 1
    asc, desc = tt['hhea'].ascent, tt['hhea'].descent
    scale = min((W - 2 * PAD_X) / total, MAX_H / (asc - desc))
    ox = (W - total * scale) / 2
    base = H / 2 + (asc + desc) / 2 * scale
    pen = SVGPathPen(gs)
    for g, gx, gy in pieces:
        tp = TransformPen(pen, (scale, 0, 0, -scale, ox + gx * scale, base - gy * scale))
        gs[g].draw(tp)
    d = pen.getCommands()
    if not d:
        raise SystemExit(f'Keine Glyphen für „{text}“ in {family} – falsche Schrift?')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
           f'<rect width="{W}" height="{H}" fill="{PAPER}"/><path d="{d}" fill="{INK}"/></svg>')
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')
    print(f'OK {OUT / (name + ".svg")} ({len(pieces)} Glyphen, Breite {total * scale:.0f}px)')


if __name__ == '__main__':
    if len(sys.argv) < 4:
        raise SystemExit(__doc__)
    make(sys.argv[1], sys.argv[2], sys.argv[3])
