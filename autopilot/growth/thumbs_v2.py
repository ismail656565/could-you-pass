"""Thumbnail-Engine V2 (Growth Update V1) – drei echte Varianten je Long, 1280×720 PNG.

A = Progression (2×2-Raster EASY/MEDIUM/HARD/IMPOSSIBLE, nur Level-Texte)
B = Persönliche Herausforderung („CAN YOU GET 40/50?“ + zwei sehr ähnliche Flaggen + roter Pfeil)
C = Neugier (COULD YOU PASS? + große, teils verdeckte Flagge + Lupe + Fragezeichen, kein weiterer Text)

Flaggen nur aus public/flags (flag-icons, MIT) – keine gezeichneten/erfundenen Flaggen.
Ehrlichkeit: jede gezeigte Flagge muss im Video vorkommen (video_flags), sonst wird die Variante NICHT erzeugt.
Flacher Gameshow-Stil: Dunkelblau/Gelb/Creme, harte Schatten, kein Neon/Glow/3D/Foto-KI.

    python autopilot/growth/thumbs_v2.py demo   → autopilot/growth/demo/thumbs/A.png, B.png, C.png
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
FLAGS = ROOT / 'public' / 'flags'
FONTS = ROOT / 'public' / 'fonts' / 'longv3'

CSS = f"""
@font-face{{font-family:AB;src:url({(FONTS / 'ArchivoBlack-400.woff2').as_uri()})}}
@font-face{{font-family:IN;font-weight:900;src:url({(FONTS / 'Inter-900.woff2').as_uri()})}}
*{{margin:0;box-sizing:border-box}}
body{{width:1280px;height:720px;overflow:hidden;background:#0B1638;font-family:AB;position:relative}}
.bg{{position:absolute;inset:0;background:repeating-linear-gradient(135deg,rgba(255,255,255,.035) 0 60px,transparent 60px 120px)}}
.logo{{position:absolute;display:flex;align-items:center;gap:14px}}
.q{{width:78px;height:78px;background:#FFC400;border-radius:18px;border:6px solid #0B1020;box-shadow:5px 5px 0 #0B1020;font-size:58px;color:#0B1020;display:flex;align-items:center;justify-content:center}}
.lt{{color:#fff;font-size:32px;line-height:1}} .lt b{{color:#FFC400;font-weight:normal;display:block;font-size:40px}}
.card{{position:absolute;background:#F5F0E4;border:7px solid #0B1020;border-radius:22px;box-shadow:10px 10px 0 #0B1020;overflow:hidden}}
.card h{{display:block;text-align:center;font-size:44px;padding:6px 0 4px;color:#0B1020;border-bottom:6px solid #0B1020}}
.flag{{position:absolute;background-size:100% 100%;border:3px solid rgba(0,0,0,.25)}}
.stroke{{-webkit-text-stroke:12px #0B1020;paint-order:stroke fill}}
"""

LEVEL_COL = {'EASY': '#1FA35B', 'MEDIUM': '#FFC400', 'HARD': '#F28C28', 'EXPERT': '#D7263D', 'IMPOSSIBLE': '#7B2CBF', 'LEGEND': '#7B2CBF'}


def _flag(code):
    p = FLAGS / f'{code}.svg'
    if not p.exists():
        raise FileNotFoundError(f'Flagge fehlt: {p}')
    return p.as_uri()


def _logo(x, y, s=1.0):
    return f'<div class="logo" style="left:{x}px;top:{y}px;transform:scale({s});transform-origin:left top"><div class="q">?</div><div class="lt">COULD YOU<b>PASS?</b></div></div>'


def html_a(grid):
    """grid: 4× (Level, iso2); letzte Karte teils durch ? verdeckt. Flaggenfläche exakt 4:3 (keine Verzerrung)"""
    pos = [(300, 12), (710, 12), (300, 368), (710, 368)]
    cards = ''
    for i, ((lvl, code), (x, y)) in enumerate(zip(grid, pos)):
        txtcol = '#0B1020' if lvl in ('MEDIUM', 'EASY', 'HARD') else '#fff'
        cover = ''
        if i == 3:
            cover = ('<div style="position:absolute;left:18px;top:76px;width:330px;height:248px;background:linear-gradient(115deg,transparent 0 38%,rgba(11,22,56,.92) 38%)"></div>'
                     '<div class="stroke" style="position:absolute;right:30px;top:70px;font-size:240px;color:#fff;line-height:1">?</div>')
        cards += (f'<div class="card" style="left:{x}px;top:{y}px;width:380px;height:340px">'
                  f'<h style="background:{LEVEL_COL.get(lvl, "#FFC400")};color:{txtcol}">{lvl}</h>'
                  f'<div class="flag" style="left:18px;top:76px;width:330px;height:248px;background-image:url({_flag(code)})"></div>{cover}</div>')
    return f'<div class="bg"></div>{_logo(22, 318, 0.78)}{cards}'


def html_b(pair, score='40/50'):
    a, b = pair
    num, den = score.split('/')
    return f'''<div class="bg"></div>
<div style="position:absolute;left:46px;top:70px;width:720px">
  <div class="stroke" style="font-size:92px;color:#fff;line-height:1">CAN YOU GET</div>
  <div class="stroke" style="font-size:212px;color:#FFC400;line-height:1;letter-spacing:-4px;white-space:nowrap">{num}<span style="color:#fff">/{den}?</span></div>
</div>
<div class="card" style="left:860px;top:40px;width:380px;height:300px"><div class="flag" style="left:18px;top:18px;width:330px;height:248px;background-image:url({_flag(a)})"></div></div>
<div class="card" style="left:860px;top:390px;width:380px;height:300px"><div class="flag" style="left:18px;top:18px;width:330px;height:248px;background-image:url({_flag(b)})"></div></div>
<svg style="position:absolute;left:700px;top:330px" width="170" height="260" viewBox="0 0 170 260">
  <path d="M20 30 C 110 40, 150 120, 140 200" fill="none" stroke="#0B1020" stroke-width="34" stroke-linecap="round"/>
  <path d="M20 30 C 110 40, 150 120, 140 200" fill="none" stroke="#E3242B" stroke-width="20" stroke-linecap="round"/>
  <path d="M100 185 L150 250 L168 170 Z" fill="#E3242B" stroke="#0B1020" stroke-width="8" stroke-linejoin="round"/>
</svg>
{_logo(50, 600, 0.9)}'''


def html_c(code):
    # Flagge nur durch die Lupe sichtbar (Maske), Rest dunkel verdeckt
    return f'''<div class="bg"></div>
<div style="position:absolute;left:50px;top:70px;width:520px">
  <div class="q" style="width:150px;height:150px;font-size:118px;border-radius:30px;margin-bottom:26px">?</div>
  <div class="stroke" style="font-size:96px;color:#fff;line-height:1">COULD YOU</div>
  <div class="stroke" style="font-size:150px;color:#FFC400;line-height:1">PASS?</div>
</div>
<div class="card" style="left:600px;top:110px;width:640px;height:480px">
  <div class="flag" style="left:18px;top:18px;width:590px;height:443px;background-image:url({_flag(code)})"></div>
  <div style="position:absolute;left:18px;top:18px;width:590px;height:443px;background:#13224F;
       -webkit-mask:radial-gradient(circle at 37% 47%, transparent 128px, #000 130px);mask:radial-gradient(circle at 37% 47%, transparent 128px, #000 130px)"></div>
  <div class="stroke" style="position:absolute;right:40px;top:40px;font-size:250px;color:#FFC400;line-height:1">?</div>
</div>
<div style="position:absolute;left:687px;top:186px;width:300px;height:300px;border-radius:50%;border:24px solid #0B1020;box-shadow:8px 8px 0 #0B1020"></div>
<div style="position:absolute;left:697px;top:196px;width:280px;height:280px;border-radius:50%;border:12px solid #FFC400"></div>
<div style="position:absolute;left:940px;top:440px;width:62px;height:200px;background:#FFC400;border:9px solid #0B1020;border-radius:20px;transform:rotate(-42deg);transform-origin:top center;box-shadow:8px 8px 0 #0B1020"></div>'''


def render(pages, out_dir):
    from playwright.sync_api import sync_playwright
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    files = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 1280, 'height': 720})
        for name, body in pages.items():
            tmp = out_dir / f'.{name}.html'  # über file:// laden, damit lokale Flaggen/Schriften erlaubt sind
            tmp.write_text(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>', encoding='utf-8')
            pg.goto(tmp.as_uri())
            pg.evaluate('document.fonts.ready')
            pg.wait_for_timeout(400)
            f = out_dir / f'{name}.png'
            pg.screenshot(path=str(f))
            files[name] = f
            tmp.unlink()
        b.close()
    return files


def make(out_dir, video_flags, grid=None, pair=None, score='40/50', mystery=None):
    """erzeugt nur ehrliche Varianten; gibt {Variante: Pfad} und {Variante: Grund fürs Auslassen} zurück"""
    vf = set(video_flags)
    pages, skipped = {}, {}
    if grid and all(c in vf for _, c in grid):
        pages['A'] = html_a(grid)
    elif grid:
        skipped['A'] = 'Raster-Flagge kommt im Video nicht vor: ' + ', '.join(c for _, c in grid if c not in vf)
    if pair and all(c in vf for c in pair):
        pages['B'] = html_b(pair, score)
    elif pair:
        skipped['B'] = 'Flaggenpaar kommt im Video nicht vor'
    if mystery and mystery in vf:
        pages['C'] = html_c(mystery)
    elif mystery:
        skipped['C'] = 'Mystery-Flagge kommt im Video nicht vor'
    files = render(pages, out_dir) if pages else {}
    return files, skipped


def check(path):
    from PIL import Image
    im = Image.open(path)
    return im.size == (1280, 720)


if __name__ == '__main__' and sys.argv[1:] == ['demo']:
    demo_flags = {'jp', 'br', 'kz', 'bt', 'td', 'ro'}
    files, skipped = make(HERE / 'demo' / 'thumbs', demo_flags,
                          grid=[('EASY', 'jp'), ('MEDIUM', 'br'), ('HARD', 'kz'), ('IMPOSSIBLE', 'bt')],
                          pair=('td', 'ro'), mystery='bt')
    print(json.dumps({k: str(v) for k, v in files.items()}), skipped, {k: check(v) for k, v in files.items()})
