"""Myth Dug Up #016 (news) — US Black Friday online spending hits a record $13.1 billion (Adobe Analytics).
Plates: a cut-and-paste collage with a halftone shopping cart, a phone and ransom letters (newscollage), and a
drafting-sheet bar chart 2025 vs 2026 vs forecast plus the winning categories (blueprint). No logos, no likeness.
Title pattern (b) number contrast.
Facts (Reuters 28 Nov 2026, reporting by Juveria Tabassum, citing Adobe Analytics; Detroit News 28 Nov 2026):
- US consumers spent $13.1 billion online on Black Friday (27 Nov 2026), per Adobe Analytics - a record,
  up 11.1% from last year (2025: about $11.8 billion), edging past Adobe's forecast of about $12.9 billion.
- Gaming and electronics were standout categories; essentials (household cleaning, pet care, personal hygiene) also sold.
- Retailers discounted apparel and appliances for shoppers weighed down by inflation and high gas prices.
- Adobe's initial forecast: buy now, pay later to contribute $1.09 billion of online spending on Cyber Monday, up 5.3%.
- Adobe figures are US online sales only and are in current dollars.
Facts as of 29 Nov 2026."""
from pathlib import Path
from newscollage import NewsCollage, Photo, RED, INK, MUSTARD
from blueprint import Blueprint

W, H = 1440, 2560


def cart_photo():
    p = Photo(820, 720, seed=161)
    p.rod((40, 90), (170, 90), 12, albedo=0.6, metal=1.0, gloss=0.6)          # handle
    p.rod((170, 90), (240, 470), 10, albedo=0.7, metal=1.0, gloss=0.6)
    basket = [(200, 200), (780, 200), (700, 480), (250, 480)]
    p.poly(basket, z=4, height=6, bevel=3, albedo=0.65, metal=1.0, gloss=0.5)
    for k in range(9):                                                         # wire grid
        x = 230 + k * 62
        p.rod((x, 205), (x - 10 + k * 3, 475), 5, z=10, albedo=0.3, metal=1.0)
    for y in (270, 340, 410):
        p.rod((215, y), (770 - (y - 200) * 0.28, y), 5, z=10, albedo=0.3, metal=1.0)
    p.rod((260, 480), (700, 480), 9, z=6, albedo=0.6, metal=1.0)
    p.rod((300, 480), (280, 600), 8, albedo=0.6, metal=1.0)
    p.rod((660, 480), (690, 600), 8, albedo=0.6, metal=1.0)
    p.rod((250, 600), (720, 600), 8, albedo=0.6, metal=1.0)
    for x in (280, 690):
        p.disc(x, 650, 45, z=4, height=12, albedo=0.15, metal=0.2, gloss=0.4)
        p.disc(x, 650, 14, z=16, height=3, albedo=0.7, metal=1.0)
    # boxes in the basket
    p.poly([(300, 90), (470, 90), (470, 260), (300, 260)], z=14, height=14, bevel=4, albedo=0.75, metal=0.0, gloss=0.2)
    p.poly([(490, 60), (680, 60), (680, 260), (490, 260)], z=14, height=16, bevel=4, albedo=0.4, metal=0.0, gloss=0.2)
    p.poly([(560, 120), (620, 120), (620, 160), (560, 160)], z=30, height=2, albedo=0.9)
    p.glare(420, 150, 40, 200, 200, 250, strength=0.35)
    return p


def phone_photo():
    p = Photo(400, 720, seed=162)
    p.poly([(40, 20), (360, 20), (380, 50), (380, 670), (360, 700), (40, 700), (20, 670), (20, 50)],
           height=10, bevel=5, albedo=0.12, metal=0.5, gloss=0.7)
    p.poly([(50, 70), (350, 70), (350, 650), (50, 650)], z=10, height=2, bevel=1, albedo=0.85, metal=0.0, gloss=0.8)
    p.text('BUY', 200, 300, 110, font='didone', tone=0.1)
    p.poly([(90, 420), (310, 420), (310, 520), (90, 520)], z=12, height=4, bevel=3, albedo=0.2, gloss=0.6)
    p.glare(150, 200, 50, 200, 200, 250, strength=0.4)
    return p


def paint_collage(out):
    nc = NewsCollage(W, H, seed=1601)
    nc.board()
    for (w, h, x, y, r, sides) in ((980, 1300, 470, 760, -4, 'rb'), (900, 1200, 1010, 1650, 5, 'lt'), (820, 900, 430, 2160, -2, 'rt')):
        s = nc.newsprint(w, h, columns=3); s.tear(sides); nc.paste(s, x, y, rot=r)
    nc.stage('board')
    nc.disc(720, 1250, 600, RED)
    s = nc.print_photo(cart_photo()); s.cutout(14); nc.paste(s, 700, 1300, rot=-5)
    nc.stage('cart')
    nc.ransom('$13.1', 330, 420, 130, rot=2)
    nc.ransom('BILLION', 190, 640, 110, rot=-2)
    nc.tape(240, 320, 200, rot=-12); nc.tape(1250, 300, 200, rot=10)
    nc.stage('ransom')
    s = nc.print_photo(phone_photo()); s.cutout(10); nc.paste(s, 1150, 1900, rot=10)
    nc.label('IN ONE DAY. ONLINE.', 110, 1980, 60, face='typewriter_bold', rot=3)
    nc.stage('phone')
    nc.label('+11% vs LAST YEAR', 110, 2280, 64, face='typewriter_bold', block=MUSTARD, rot=-2)
    nc.tape(130, 2270, 160, rot=70)
    nc.stage('growth')
    nc.stamp(1110, 2330, ['NEW', 'RECORD'], rot=-10)
    nc.stage('stamp')
    nc.save(str(out / 'collage.png'), stages_dir=str(out / 'collage'))


def paint_sheet(out):
    bp = Blueprint(W, H, seed=1602)
    bp.border(50, 50, W - 50, H - 50, zones=(4, 8), size=18)
    bp.text('US BLACK FRIDAY · ONLINE', W / 2, 190, 50, 'ms', pen=2.2, spacing=0.2)
    bp.text('SOURCE: ADOBE ANALYTICS · BILLION USD', W / 2, 250, 28, 'ms')
    bp.stage('sheet')
    base, scale = 1000, 45.0                      # px per billion
    bp.line([(150, base), (1290, base)], pen='heavy')
    bars = (('2025', 11.8, 260), ('FORECAST', 12.9, 620), ('2026', 13.1, 980))
    for i, (lab, v, x) in enumerate(bars):
        top = base - v * scale
        bp.box(x, top, x + 200, base, 'heavy')
        if lab == '2026':
            bp.hatch([[(x, top), (x + 200, top), (x + 200, base), (x, base)]], angle=45, spacing=10, pen='thin')
        bp.text('%.1f' % v, x + 100, top - 24, 54 if lab == '2026' else 44, 'ms', pen=2.2)
        bp.text(lab, x + 100, base + 60, 38, 'ms', pen=2.0)
        if i == 0:
            bp.stage('bar25')
    bp.stage('bars')
    bp.red_text('+11.1%', 1080, 760, 80, rot=-4, anchor='ms')
    bp.stage('growth')
    bp.view_title(720, 1150, 'WHAT SOLD', size=34)
    dem = (('GAMING', 1260), ('ELECTRONICS', 1360), ('CLEANING · PET CARE', 1460))
    for t, y in dem:
        bp.box(190, y - 50, 250, y + 10, 'heavy')
        bp.red([(198, y - 20), (215, y), (245, y - 48)], width=6)
        bp.text(t, 290, y, 48, 'ls', pen=2.0)
    bp.stage('sold')
    bp.cloud([(200, 1560), (1240, 1560), (1240, 1810), (200, 1810)])
    bp.text('CYBER MONDAY: PAY-LATER', W / 2, 1665, 46, 'ms', pen=2.2)
    bp.text('EXPECTED 1.09 BILLION USD', W / 2, 1750, 46, 'ms', pen=2.2)
    bp.stage('bnpl')
    bp.fold(xs=(720,), ys=(1280,), wear=0.7)
    bp.stain(1220, 2420, 70, 0.6)
    bp.save(str(out / 'sheet.png'), str(out / 'sheet'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_collage(out)
    paint_sheet(out)


PH = 2560
A = ['collage/%s.png' % n for n in ('00_board', '01_cart', '02_ransom', '03_phone', '04_growth', '05_stamp', '06_final')]
B = ['sheet/%s.png' % n for n in ('00_sheet', '01_bar25', '02_bars', '03_growth', '04_sold', '05_bnpl', '06_final')]

EPISODE = dict(
    chapter='Black Friday record',
    title="$13.1 Billion Online in One Day. Even Adobe Guessed Low. #shorts",
    description=("Americans spent a record $13.1 billion online on Black Friday, according to Adobe Analytics - up 11.1% "
                 "from last year and slightly above Adobe's own forecast of about $12.9 billion. Gaming and electronics were "
                 "standout categories, but shoppers also bought essentials like household cleaning, pet care and personal "
                 "hygiene products, as retailers discounted apparel and appliances for shoppers squeezed by inflation and "
                 "gas prices. Adobe expects buy now, pay later to add $1.09 billion of online spending on Cyber Monday.\n\n"
                 "Proven: a record $13.1 billion online Black Friday in the US, per Adobe Analytics.\n"
                 "Debated: how much of the jump is people buying more versus simply paying higher prices.\n\n"
                 "Sources: Reuters, Adobe Analytics, The Detroit News.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 29 Nov 2026.\n"
                 "(Title pattern b)"),
    tags=['black friday', 'adobe analytics', 'online shopping', 'cyber monday', 'buy now pay later', 'retail',
          'holiday shopping', 'economy', 'news'],
    voice='bm_george',
    lines=["Thirteen billion dollars, in one day.",
           "Adobe Analytics says Black Friday online sales hit thirteen point one billion dollars, up eleven percent, and above its own forecast.",
           "The big winners were gaming and electronics. But people also stocked up on basics, like cleaning supplies and pet care.",
           "And it isn't over. Adobe expects buy now, pay later alone to add over a billion dollars on Cyber Monday.",
           "Proven: a record online Black Friday. Debated: did we buy more, or just pay more?"],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    display=[(0, 'thirteen', '$13'), (0, 'billion', 'BILLION'), (0, 'dollars,', ''),
             (1, 'thirteen', '$13.1'), (1, 'point', ''), (1, 'one', ''), (1, 'billion', 'BILLION'), (1, 'dollars,', ''),
             (1, 'eleven', '11%'), (1, 'percent,', '')],
    plates=[dict(stages=A, show=[(0, 2), ('L0:in', 3), ('L1', 4), ('L1:above', 5)]),
            dict(stages=B, show=[(0, 3), ('L2', 4), ('L3', 5), ('L4', 6)])],
    camera=[(0, 720, 1150, 2300), ('L0.end', 720, 1200, 2350), ('L1+0.2', 720, 1500, 2250), ('L1:above', 720, 1650, 2200),
            ('L1.end', 720, 1700, 2250),
            ('L2-0.1', 720, PH + 1100, 2000), ('L2:people', 720, PH + 1150, 2000), ('L2.end', 720, PH + 1200, 2050),
            ('L3-0.1', 720, PH + 1330, 2100), ('L3:cyber', 720, PH + 1350, 2100), ('L4', 720, PH + 1300, 2450),
            ('END', 720, PH + 1300, 2500)],
    cards=[dict(at=0, until='L1-0.1', text='BREAKING', font='AlfaSlabOne-400', size=78, paper=(178, 30, 24), ink=(250, 246, 238),
                tape=False, x=540, y=95, rot=0),
           dict(at=0, until='L1-0.1', text='$13.1B IN 24H', font='AlfaSlabOne-400', size=92, paper=(252, 250, 246), x=540, y=1720, rot=-2),
           dict(at='L2', until='L3-0.1', text='GAMING WON', font='AlfaSlabOne-400', size=84, x=540, y=1720, rot=2),
           dict(at='L3', until='L4-0.1', text='PAY LATER BOOM', size=80, x=540, y=1720, rot=-2)],
    stamps=[dict(at='L4:proven', text='PROVEN', size=100, color=(30, 70, 52), x=540, y=560, rot=-6),
            dict(at='L4:debated', text='DEBATED', size=100, color=(160, 32, 24), x=560, y=780, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
