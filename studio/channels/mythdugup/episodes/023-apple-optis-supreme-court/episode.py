"""Myth Dug Up #023 (news) — The UK Supreme Court overturns the order that Apple pay Optis $502 million for a licence
to 4G patents and sends the case back to the High Court.
Title pattern (b) number contrast.
Plates: a cut-and-paste collage with a halftone generic smartphone and a torn-up bill (newscollage), and a drafting
sheet with the three court amounts and the case timeline (blueprint). Generic objects only, no logos, no people.
Facts (Reuters via The Star / KELO, 2 Dec 2026; Startup Fortune; GSM Global News; UK Supreme Court judgment):
- Wednesday 2 Dec 2026: the UK Supreme Court ruled for Apple and overturned the Court of Appeal's order that Apple pay
  Optis $502 million (plus interest) as a lump sum for a licence covering 2013-2027.
- The court said the Court of Appeal wrongly relied on an Optis-Google licence deal when setting the FRAND rate, wrongly
  assumed patent holders get the top of a FRAND range, and wrongly disregarded the usual six-year limitation period.
- The case goes back to the High Court for a fresh determination (Lord Leggatt).
- The High Court had set $56.43 million plus interest in 2023. Optis sued Apple in London in 2019 over patents it says
  are essential to the 4G standard.
- Apple: decision "important for UK innovation". Optis: Apple must still pay once the rate is set, expects it "in the
  near term".
Facts as of 3 Dec 2026."""
from pathlib import Path
from newscollage import NewsCollage, Photo, RED, INK, MUSTARD
from blueprint import Blueprint

W, H = 1440, 2560


def phone_photo():
    p = Photo(700, 1200, seed=231)
    p.poly([(90, 40), (610, 40), (610, 1160), (90, 1160)], height=14, bevel=60, albedo=0.12, metal=0.3, gloss=0.7)   # body
    p.poly([(120, 80), (580, 80), (580, 1120), (120, 1120)], z=14, height=1, bevel=40, albedo=0.85, gloss=0.9)      # screen
    p.text('4G', 350, 470, 300, font='didone', tone=0.1)
    for k in range(4):                                                                                             # signal bars
        x = 230 + k * 75
        p.poly([(x, 860 - 60 * k), (x + 50, 860 - 60 * k), (x + 50, 900), (x, 900)], z=16, height=3, bevel=2, albedo=0.15)
    p.glare(200, 200, 30, 220, 200, 250, strength=0.35)
    return p


def paint_collage(out):
    nc = NewsCollage(W, H, seed=2301)
    nc.board()
    for (w, h, x, y, r, sides) in ((980, 1300, 470, 760, -4, 'rb'), (900, 1200, 1010, 1650, 5, 'lt'), (820, 900, 430, 2160, -2, 'rt')):
        s = nc.newsprint(w, h, columns=3); s.tear(sides); nc.paste(s, x, y, rot=r)
    nc.stage('board')
    nc.disc(720, 1250, 650, RED)
    s = nc.print_photo(phone_photo()); s.cutout(14); nc.paste(s, 720, 1250, rot=-4)
    nc.stage('phone')
    nc.ransom('$502', 300, 470, 150, rot=3)
    nc.ransom('MILLION', 330, 650, 100, rot=-2)
    nc.tape(260, 340, 200, rot=-12); nc.tape(1230, 360, 200, rot=10)
    nc.stage('ransom')
    nc.label('4G PATENT BILL', 240, 2120, 66, face='typewriter_bold', block=MUSTARD, rot=-3)
    nc.label('UK SUPREME COURT', 300, 2290, 60, face='typewriter_bold', rot=2)
    nc.stage('labels')
    nc.stamp(1000, 1900, [('OVERTURNED', 70)], rot=-9)
    nc.stage('stamp')
    nc.save(str(out / 'collage.png'), stages_dir=str(out / 'collage'))


def paint_sheet(out):
    bp = Blueprint(W, H, seed=2302)
    bp.border(50, 50, W - 50, H - 50, zones=(4, 8), size=18)
    bp.text('OPTIS V. APPLE: THE BILL', W / 2, 190, 52, 'ms', pen=2.2, spacing=0.2)
    bp.text('US DOLLARS · 4G PATENT LICENCE', W / 2, 250, 28, 'ms')
    bp.stage('sheet')
    base = 1150
    bars = (('HIGH COURT 2023', 56.43, '56M', 300), ('APPEAL COURT', 502, '502M', 760))
    for i, (lab, v, txt, x) in enumerate(bars):
        top = base - v * 1.5
        bp.box(x, top, x + 360, base, 'heavy')
        bp.hatch([[(x, top), (x + 360, top), (x + 360, base), (x, base)]], spacing=10 if i else 14)
        bp.text(txt, x + 180, top - 30, 64, 'ms', pen=2.4)
        bp.text(lab, x + 180, base + 60, 34, 'ms', pen=1.8)
        bp.stage('bar%d' % i)
    bp.line([(200, base), (1240, base)], pen='heavy')
    bp.red([(740, top - 120), (1160, base - 20)], width=8)
    bp.red([(1160, top - 120), (740, base - 20)], width=8)
    bp.red_text('THROWN OUT', 960, base + 140, 60, anchor='ms', rot=2)
    bp.stage('cross')
    x = 300
    pts = ((1500, '2019', 'OPTIS SUES APPLE IN LONDON'), (1720, '2023', 'HIGH COURT: 56M DOLLARS'),
           (1940, 'COURT OF APPEAL', 'RAISED TO 502M DOLLARS'), (2160, '2 DEC 2026', 'SUPREME COURT: OVERTURNED'))
    bp.line([(x, 1440), (x, 2420)], 'thick')
    for k, (y, d, t) in enumerate(pts):
        bp.box(x - 18, y - 18, x + 18, y + 18, 'heavy')
        bp.text(d, x + 60, y - 6, 44, 'ls', pen=2.0)
        bp.text(t, x + 60, y + 46, 34, 'ls', pen=1.6)
    bp.stage('timeline')
    bp.cloud([(240, 2300), (1240, 2300), (1240, 2460), (240, 2460)])
    bp.red_text('NEW RATE: HIGH COURT AGAIN', 740, 2405, 50, anchor='ms')
    bp.stage('next')
    bp.fold(xs=(720,), ys=(1280,), wear=0.7)
    bp.stain(1250, 1500, 70, 0.6)
    bp.save(str(out / 'sheet.png'), str(out / 'sheet'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_collage(out)
    paint_sheet(out)


PH = 2560
A = ['collage/%s.png' % n for n in ('00_board', '01_phone', '02_ransom', '03_labels', '04_stamp', '05_final')]
B = ['sheet/%s.png' % n for n in ('00_sheet', '01_bar0', '02_bar1', '03_cross', '04_timeline', '05_next', '06_final')]

EPISODE = dict(
    chapter='Apple vs Optis',
    title="Apple Was Ordered to Pay $502 Million. Then the Bill Was Torn Up #shorts",
    description=("On Wednesday, 2 December, the UK Supreme Court ruled in Apple's favour and overturned a Court of Appeal "
                 "order that Apple pay Optis $502 million, plus interest, for a licence to patents Optis says are essential "
                 "to the 4G standard. The judges said the lower court wrongly relied on an Optis-Google licence deal, wrongly "
                 "assumed the patent holder gets the top of the fair (FRAND) range, and ignored the usual six-year limitation "
                 "period. The case now goes back to the High Court, which had originally set about $56 million in 2023. "
                 "Optis sued Apple in London in 2019.\n\n"
                 "Proven: the $502 million order is overturned (UK Supreme Court judgment).\n"
                 "Debated: how much Apple really owes - the High Court must set a new rate.\n\n"
                 "Sources: Reuters, Startup Fortune, GSM Global News, UK Supreme Court.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 3 Dec 2026.\n"
                 "(Title pattern b)"),
    tags=['apple', 'optis', 'uk supreme court', 'patent', '4g', 'frand', 'iphone', 'court ruling', 'tech news', 'news'],
    voice='bm_george',
    punch=0.08,
    lines=["Apple's half a billion dollar bill just vanished.",
           "A UK court had ordered Apple to pay five hundred and two million dollars for patents behind 4G phones.",
           "On Wednesday, Britain's Supreme Court threw it out, saying the rate was wrongly based on a deal with Google.",
           "The fight began in twenty nineteen. A lower court had once set the bill at just fifty six million.",
           "Proven: the big order is gone. Debated: what Apple really owes. The High Court must decide again."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    plates=[dict(stages=A, show=[(0, 2), ('L1:patents', 3), ('L2', 4), ('L4-0.1', 1)]),
            dict(stages=B, show=[(0, 2), ('L3', 2), ('L3:lower', 1), ('L3:fifty', 2), ('L4', 3), ('L4:high', 5)])],
    camera=[(0, 720, 1100, 2000), ('L0.end', 720, 1150, 2100),
            ('L1+0.1', 720, 900, 1800), ('L1:five', 720, 900, 1600), ('L1:patents', 720, 1500, 2100),
            ('L1.end', 720, 1550, 2150),
            ('L2-0.1', 720, 1700, 1900), ('L2:supreme', 720, 1800, 1700), ('L2:google', 720, 1400, 2400),
            ('L2.end', 720, 1350, 2450),
            ('L3-0.1', 720, PH + 1900, 1900), ('L3:lower', 720, PH + 900, 1800), ('L3:fifty', 720, PH + 850, 1700),
            ('L3.end', 720, PH + 880, 1750),
            ('L4-0.1', 720, 1300, 2200), ('L4:debated', 720, 1300, 2230), ('END', 720, 1300, 2250)],
    cards=[dict(at=0, until='L1-0.1', text='BREAKING', font='AlfaSlabOne-400', size=78, paper=(178, 30, 24), ink=(250, 246, 238),
                tape=False, x=540, y=95, rot=0),
           dict(at=0, until='L1-0.1', text='$502M GONE?', font='AlfaSlabOne-400', size=84, paper=(252, 250, 246), x=540, y=1620, rot=-2)],
    stamps=[dict(at='L4:proven', text='PROVEN', size=90, color=(30, 70, 52), x=330, y=1700, rot=-6),
            dict(at='L4:debated', text='DEBATED', size=90, color=(160, 32, 24), x=640, y=1840, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
