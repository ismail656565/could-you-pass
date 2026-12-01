"""Myth Dug Up #019 (news) — An Italian appeal court orders Netflix to pay EUR 420,000 over a joke about Michelangelo's David.
Title pattern (c) question.
Plates: a cut-and-paste collage with a halftone classical marble bust (generic, shoulders up), a film clapperboard and
ransom letters (newscollage), and a drafting-sheet "case file" of what the court ordered (blueprint). No logos, no
likeness of any actor, no film stills; the scene's content is described only in general terms.
Facts (The Telegraph, 30 Nov 2026, via Yahoo News; La Sicilia 30 Nov 2026; further reports Boing Boing, The Brief 30 Nov 2026):
- The Florence court of appeal ruled that a roughly 25-second scene in the 2019 Netflix action film "6 Underground"
  demeaned Michelangelo's David with a crude joke about the statue's anatomy.
- Netflix and the production companies were ordered to pay EUR 420,000 (about GBP 350,000).
- The scene must be removed; the film may not be distributed in Italy with it.
- The case was brought by Italy's culture ministry; Italian cultural-heritage law requires permission (and fees) for
  commercial use of images of works such as the David.
- The statue (1501-1504) stands in Florence's Galleria dell'Accademia.
Facts as of 1 Dec 2026."""
from pathlib import Path
from newscollage import NewsCollage, Photo, RED, INK, MUSTARD
from blueprint import Blueprint

W, H = 1440, 2560


def bust_photo():
    p = Photo(760, 1100, seed=191)
    p.poly([(150, 900), (610, 900), (650, 1080), (110, 1080)], height=14, bevel=6, albedo=0.55, gloss=0.2)   # plinth
    p.dome(380, 860, 330, 170, z=14, albedo=0.92, gloss=0.35)                       # shoulders / chest
    p.rod((380, 560), (380, 760), 95, z=30, albedo=0.92, metal=0.0, gloss=0.35)     # neck
    p.dome(380, 430, 175, 225, z=40, albedo=0.94, gloss=0.4)                        # head
    for k in range(16):                                                             # curls
        a = -2.8 + k * 0.36
        import math
        cx, cy = 380 + 170 * math.cos(a), 330 + 150 * math.sin(a)
        if cy > 420: continue
        p.dome(cx, cy, 52, 46, z=60, albedo=0.88, gloss=0.4)
    p.dome(380, 250, 120, 70, z=62, albedo=0.88, gloss=0.4)
    p.rod((300, 430), (350, 425), 9, z=70, albedo=0.35, metal=0.0)                  # brows
    p.rod((410, 425), (460, 430), 9, z=70, albedo=0.35, metal=0.0)
    p.poly([(372, 440), (395, 440), (405, 530), (365, 530)], z=72, height=6, bevel=3, albedo=0.95, gloss=0.4)   # nose
    p.rod((350, 580), (410, 580), 6, z=72, albedo=0.45, metal=0.0)                  # mouth
    p.glare(300, 350, 40, 200, 200, 250, strength=0.35)
    return p


def clapper_photo():
    p = Photo(520, 420, seed=192)
    p.poly([(30, 140), (490, 140), (490, 400), (30, 400)], height=10, bevel=4, albedo=0.12, gloss=0.5)
    p.poly([(30, 40), (490, 90), (490, 140), (30, 140)], z=6, height=8, bevel=3, albedo=0.85, gloss=0.4)
    for k in range(5):
        x = 60 + k * 90
        p.poly([(x, 52 + k * 9), (x + 45, 56 + k * 9), (x + 20, 140), (x - 25, 140)], z=14, height=2, albedo=0.1)
    p.text('SCENE CUT', 260, 300, 64, font='didone', tone=0.95)
    return p


def paint_collage(out):
    nc = NewsCollage(W, H, seed=1901)
    nc.board()
    for (w, h, x, y, r, sides) in ((980, 1300, 470, 760, -4, 'rb'), (900, 1200, 1010, 1650, 5, 'lt'), (820, 900, 430, 2160, -2, 'rt')):
        s = nc.newsprint(w, h, columns=3); s.tear(sides); nc.paste(s, x, y, rot=r)
    nc.stage('board')
    nc.disc(720, 1250, 640, RED)
    s = nc.print_photo(bust_photo()); s.cutout(14); nc.paste(s, 720, 1240, rot=-3)
    nc.stage('bust')
    nc.ransom('NETFLIX', 250, 420, 130, rot=2)
    nc.ransom('VS DAVID', 230, 640, 110, rot=-2)
    nc.tape(240, 320, 200, rot=-12); nc.tape(1250, 300, 200, rot=10)
    nc.stage('ransom')
    s = nc.print_photo(clapper_photo()); s.cutout(10); nc.paste(s, 990, 1880, rot=8)
    nc.label('"6 UNDERGROUND" (2019)', 260, 2130, 54, face='typewriter_bold', rot=3)
    nc.stage('clapper')
    nc.label('FLORENCE APPEAL COURT', 260, 2290, 54, face='typewriter_bold', block=MUSTARD, rot=-2)
    nc.tape(280, 2280, 160, rot=70)
    nc.stage('court')
    nc.stamp(1170, 2420, [('EUR', 40), ('420,000', 64)], rot=-10)
    nc.stage('stamp')
    nc.save(str(out / 'collage.png'), stages_dir=str(out / 'collage'))


def paint_sheet(out):
    bp = Blueprint(W, H, seed=1902)
    bp.border(50, 50, W - 50, H - 50, zones=(4, 8), size=18)
    bp.text('CASE FILE: THE DAVID JOKE', W / 2, 190, 50, 'ms', pen=2.2, spacing=0.2)
    bp.text('ITALY CULTURE MINISTRY v. NETFLIX + PRODUCERS', W / 2, 250, 28, 'ms')
    bp.stage('sheet')
    steps = (('2019', 'FILM RELEASED ON NETFLIX', 'A 25-SECOND JOKE SCENE', 420),
             ('LAWSUIT', 'CULTURE MINISTRY SUES', 'HERITAGE IMAGE LAW', 820),
             ('APPEAL', 'FLORENCE COURT RULES', 'SCENE "DEMEANED" DAVID', 1220))
    for i, (tag, a, b, y) in enumerate(steps):
        bp.box(180, y - 120, 1260, y + 140, 'heavy')
        bp.text(tag, 230, y - 50, 44, 'ls', pen=2.2)
        bp.text(a, 230, y + 30, 46, 'ls', pen=2.0)
        bp.text(b, 230, y + 100, 38, 'ls', pen=1.8)
        if i < 2:
            bp.line([(720, y + 140), (720, y + 260)], pen='heavy')
            bp.arrowhead((720, y + 278), (0, 1), size=26)
        bp.stage('step%d' % i)
    bp.view_title(720, 1560, 'THE COURT ORDERED', size=38)
    orders = (('PAY EUR 420,000', 1700), ('CUT THE SCENE', 1820), ('NO SCENE IN ITALY', 1940))
    for t, y in orders:
        bp.box(190, y - 50, 250, y + 10, 'heavy')
        bp.red([(198, y - 20), (215, y), (245, y - 48)], width=6)
        bp.text(t, 290, y, 50, 'ls', pen=2.0)
    bp.stage('orders')
    bp.cloud([(200, 2080), (1240, 2080), (1240, 2330), (200, 2330)])
    bp.text('STATUE: 1501-1504', W / 2, 2185, 46, 'ms', pen=2.2)
    bp.red_text('500+ YEARS OLD', W / 2, 2290, 64, anchor='ms')
    bp.stage('age')
    bp.fold(xs=(720,), ys=(1280,), wear=0.7)
    bp.stain(1220, 2420, 70, 0.6)
    bp.save(str(out / 'sheet.png'), str(out / 'sheet'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_collage(out)
    paint_sheet(out)


PH = 2560
A = ['collage/%s.png' % n for n in ('00_board', '01_bust', '02_ransom', '03_clapper', '04_court', '05_stamp', '06_final')]
B = ['sheet/%s.png' % n for n in ('00_sheet', '01_step0', '02_step1', '03_step2', '04_orders', '05_age', '06_final')]

EPISODE = dict(
    chapter='Netflix vs Michelangelo\'s David',
    title="Why Is Netflix Paying Italy €420,000 Over One Joke? #shorts",
    description=("An appeal court in Florence has ordered Netflix and the producers of the 2019 action film \"6 Underground\" "
                 "to pay 420,000 euros (about 350,000 pounds) over a roughly 25-second scene that made a crude joke about "
                 "Michelangelo's David. The court found the scene demeaned the statue; it must be cut, and the film may not "
                 "be distributed in Italy with it. The case was brought by Italy's culture ministry under the country's "
                 "cultural-heritage law, which controls commercial use of images of works like the David.\n\n"
                 "Proven: a Florence appeal court ordered Netflix and the producers to pay and to cut the scene.\n"
                 "Debated: whether protecting a 500-year-old statue's \"dignity\" should limit jokes and free expression.\n\n"
                 "Sources: The Telegraph, La Sicilia, Boing Boing.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 1 Dec 2026.\n"
                 "(Title pattern c)"),
    tags=['netflix', 'michelangelo', 'david', 'statue', 'florence', 'italy', '6 underground', 'court ruling',
          'cultural heritage', 'free speech', 'news'],
    voice='bm_george',
    punch=0.08,
    lines=["Netflix just lost a fight with a statue.",
           "A Florence appeal court ordered Netflix and the film's producers to pay four hundred twenty thousand euros, over one joke.",
           "The scene, in the twenty nineteen action film Six Underground, made fun of Michelangelo's David. Italy's culture ministry took it to court.",
           "The judges said it demeaned the statue. The scene must be cut, and that version can't be shown in Italy.",
           "Proven: Netflix was ordered to pay. Debated: should a five hundred year old statue limit jokes?"],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    display=[(1, 'four', '€420,000'), (1, 'hundred', ''), (1, 'twenty', ''), (1, 'thousand', ''), (1, 'euros,', ''),
             (2, 'twenty', '2019'), (2, 'nineteen', ''), (4, 'five', '500'), (4, 'hundred', ''), (4, 'year', '-YEAR')],
    plates=[dict(stages=A, show=[(0, 1), ('L1', 2), ('L1:pay', 5)]),
            dict(stages=B, show=[(0, 1), ('L2', 2), ('L2:italy', 3), ('L3', 4), ('L4', 5)])],
    camera=[(0, 720, 1230, 1900), ('L0.end', 720, 1250, 2000),
            ('L1+0.1', 720, 1050, 2200), ('L1:pay', 720, 1500, 2300), ('L1.end', 720, 1550, 2350),
            ('L2-0.1', 720, 2030, 1700), ('L2:fun', 720, 2000, 1750),
            ('L2:italy', 720, PH + 900, 2250), ('L2.end', 720, PH + 920, 2300),
            ('L3-0.1', 720, PH + 1350, 2000), ('L3:scene', 720, PH + 1560, 2000), ('L3.end', 720, PH + 1540, 2040),
            ('L4', 720, 1350, 2200), ('END', 720, 1350, 2300)],
    cards=[dict(at=0, until='L1-0.1', text='BREAKING', font='AlfaSlabOne-400', size=78, paper=(178, 30, 24), ink=(250, 246, 238),
                tape=False, x=540, y=95, rot=0),
           dict(at=0, until='L1-0.1', text='FINED OVER A JOKE', font='AlfaSlabOne-400', size=72, paper=(252, 250, 246), x=540, y=1640, rot=-2),
           dict(at='L3', until='L4-0.1', text='SCENE MUST GO', font='AlfaSlabOne-400', size=80, x=540, y=1640, rot=2)],
    stamps=[dict(at='L4:proven', text='PROVEN', size=100, color=(30, 70, 52), x=520, y=1040, rot=-6),
            dict(at='L4:debated', text='DEBATED', size=100, color=(160, 32, 24), x=560, y=1290, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
