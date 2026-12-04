"""Myth Dug Up #024 (DISCOVERY NEWS #2) — two untouched royal Maya tombs under a palace at La Honradez, Guatemala,
a looted city, plus finds at nearby Chochkitam that revive the Teotihuacan debate.
Title pattern: discovery (Troy pattern: the old belief -> the find).
Plates: a two-colour wood-type poster with a generic stepped pyramid cut open to show a narrow shaft and a rope
(letterpress), and a cut-and-paste collage of halftone grave goods: griddle, pendant, shell beads, vessels (newscollage).
Generic objects only, no people.
Facts (Guatemala Ministry of Culture and Sports announcement; National Geographic release; ABC News / GMA 3 Dec 2026;
Euronews 3 Dec 2026; Scientific Inquirer 3 Dec 2026):
- Holmul Archaeological Project led by National Geographic Explorer Francisco Estrada-Belli, ~50 participants from
  Guatemala, Mexico and the US; excavations August 2025 - February 2026.
- La Honradez: two royal burials sealed beneath an ancient palace, dated AD 300-400, survived decades of looting.
  ABC: "more than 1,650 years old".
- One tomb entrance was so narrow that only undergraduate Irene Alvarez Reyes fit; she was lowered by rope and
  excavated it alone.
- Grave goods: jade pendant with the rain god Chaak, shell necklace, 13 ceramic vessels, a comal (griddle) that
  Guatemalan authorities / Estrada-Belli call the earliest known in the Maya lowlands (4th century AD).
- Chochkitam (about 8 km away): a ~9 m shaft in a pyramid; at least 12 skulls with square-shaped modifications
  associated with Teotihuacan. Whether Teotihuacan directly took over Maya power or locals adopted its customs is
  still debated.
Facts as of 4 Dec 2026."""
from pathlib import Path
import math
import numpy as np
from letterpress import Letterpress, RED, BLACK
from newscollage import NewsCollage, Photo, RED as NRED, MUSTARD

W, H = 1440, 2560


def press(lp, name):
    lp.press(RED); lp.press(BLACK); lp.stage(name)


def paint_poster(out):
    lp = Letterpress(W, H, seed=241)
    lp.paper()
    lp.border(60, 60, W - 60, H - 60, weight=5)
    lp.stage('paper')
    # stepped pyramid, big, filling the middle of the sheet
    cx, base, top = 720, 2020, 1100
    steps = 6
    body = np.zeros((H, W), np.float32)
    for k in range(steps):
        y1 = base - k * (base - top - 120) / steps
        y0 = y1 - (base - top - 120) / steps + 8
        half = 620 - k * 80
        body = np.maximum(body, lp.rect(cx - half, y0, cx + half, y1))
    temple = lp.rect(cx - 170, top, cx + 170, top + 140)
    roof = lp.rect(cx - 120, top - 70, cx + 120, top)
    body = np.clip(body + temple + roof, 0, 1)
    door = lp.rect(cx - 50, top + 40, cx + 50, top + 140)
    stair = lp.poly([(cx - 110, base), (cx + 110, base), (cx + 70, top + 140), (cx - 70, top + 140)])
    shaft = lp.rect(cx + 330, 1520, cx + 372, 1960)                     # narrow shaft cut into the side
    tomb = lp.rect(cx + 230, 1840, cx + 470, 1960)                      # chamber at the bottom
    hollow = np.clip(door + shaft + tomb, 0, 1)
    solid = np.clip(body - hollow, 0, 1)
    lp.tint(solid, ink=RED)
    lp.clear(solid, ink=BLACK)
    lp.key(solid, width=6, heavy=13)
    lp.hatch(solid, angle=35, spacing=12)
    lp.hatch(np.clip(stair - hollow, 0, 1), angle=0, spacing=18)
    lp.solid(hollow, ink=BLACK)
    press(lp, 'pyramid')
    # rope down the shaft, and a small gold-red glint in the chamber
    lp.line([(cx + 351, 1400), (cx + 351, 1880)], width=7, ink=RED)
    lp.solid(lp.ellipse(cx + 351, 1905, 46, 30), ink=RED)
    lp.solid(lp.ellipse(cx + 420, 1915, 26, 26), ink=RED)
    lp.solid(lp.ellipse(cx + 285, 1915, 22, 32), ink=RED)
    # ground line
    lp.rule(80, W - 80, base + 20, kind='double', weight=4)
    press(lp, 'shaft')
    lp.type_line('NEW FIND', 330, W - 330, 250, 90, face='gothic', ink=RED)
    lp.type_line('ROYAL TOMBS', 130, W - 130, 520, 200, face='clarendon', ink=BLACK, shade=(8, 6, RED, 3))
    lp.rule(140, W - 140, 600, kind='double', weight=4)
    press(lp, 'names')
    lp.type_line('SEALED AD 300-400', 150, W - 150, 2250, 140, face='clarendon', ink=RED, shade=(9, 7, BLACK, 4))
    press(lp, 'date')
    lp.type_line('LA HONRADEZ  ·  GUATEMALA', 210, W - 210, 2400, 60, face='gothic', ink=BLACK)
    press(lp, 'place')
    lp.fold('h', 1280, depth=0.6); lp.tone_edges(); lp.foxing(n=90); lp.tack(110, 110); lp.tack(W - 110, 110)
    lp.stage('aged')
    lp.save(str(out / 'poster.png'), stages_dir=str(out / 'poster'))


def finds_photo():
    p = Photo(1000, 1000, seed=243)
    p.disc(430, 430, 330, z=4, height=12, bevel=10, albedo=0.6, gloss=0.2)            # comal (griddle)
    p.ring(430, 430, 300, 330, z=16, height=8, albedo=0.5, metal=0.0, gloss=0.2)      # its rim
    p.disc(800, 260, 120, z=10, height=16, bevel=8, albedo=0.35, gloss=0.9)           # jade pendant
    p.ring(800, 260, 70, 82, z=26, height=3, albedo=0.15, metal=0.0, gloss=0.6)
    p.disc(770, 230, 14, z=27, height=3, albedo=0.1); p.disc(830, 230, 14, z=27, height=3, albedo=0.1)
    for k in range(18):                                                               # shell necklace
        a = math.radians(200 + k * 8.5)
        p.dome(560 + 380 * math.cos(a) + 380, 820 + 150 * math.sin(a) + 40, 24, 18, z=8, albedo=0.92, gloss=0.6)
    for (x, y, r) in ((180, 860, 90), (360, 900, 75)):                                # vessels
        p.dome(x, y, r, r * 0.8, z=6, albedo=0.4, gloss=0.4)
    p.glare(330, 300, 30, 160, 200, 260, strength=0.35)
    return p


def paint_collage(out):
    nc = NewsCollage(W, H, seed=2402)
    nc.board()
    for (w, h, x, y, r, sides) in ((980, 1200, 450, 700, -4, 'rb'), (900, 1250, 1020, 1600, 5, 'lt'), (900, 900, 430, 2150, -2, 'rt')):
        sh = nc.newsprint(w, h, columns=3); sh.tear(sides); nc.paste(sh, x, y, rot=r)
    nc.stage('board')
    nc.disc(720, 1150, 640, NRED)
    sh = nc.print_photo(finds_photo()); sh.cutout(14); nc.paste(sh, 720, 1150, rot=-3)
    nc.stage('finds')
    nc.ransom('OLDEST', 170, 330, 120, rot=3)
    nc.ransom('GRIDDLE?', 330, 500, 110, rot=-2)
    nc.tape(240, 260, 200, rot=-12)
    nc.stage('words')
    nc.label('JADE RAIN GOD', 560, 1880, 64, face='typewriter_bold', block=MUSTARD, rot=2)
    nc.label('13 VESSELS', 200, 2030, 64, face='typewriter_bold', rot=-3)
    nc.stage('labels')
    nc.stamp(1080, 2420, [('AD 300-400', 54)], rot=-8)
    nc.stage('stamp')
    nc.save(str(out / 'collage.png'), stages_dir=str(out / 'collage'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_poster(out)
    paint_collage(out)


PH = 2560
A = ['poster/%s.png' % n for n in ('00_paper', '01_pyramid', '02_shaft', '03_names', '04_date', '05_place', '06_aged', '07_final')]
B = ['collage/%s.png' % n for n in ('00_board', '01_finds', '02_words', '03_labels', '04_stamp', '05_final')]

EPISODE = dict(
    chapter='The tombs the looters missed',
    title="Looters Stripped This Maya City. They Missed Two Royal Tombs #shorts",
    description=("For decades, looters dug through La Honradez, an ancient Maya city in the jungle of northeastern Guatemala. "
                 "But beneath an ancient palace, two royal tombs from around AD 300-400 stayed sealed. Guatemala's Ministry of "
                 "Culture and National Geographic announced the finds this week: the Holmul Archaeological Project, led by "
                 "Francisco Estrada-Belli with about 50 researchers, excavated them between August 2025 and February 2026. "
                 "One entrance was so narrow that only one student fit - she was lowered on a rope and excavated the tomb alone. "
                 "Inside: a jade pendant showing the rain god Chaak, a shell necklace, 13 ceramic vessels and a comal (griddle) "
                 "described as the earliest known in the Maya lowlands. At nearby Chochkitam, at least 12 skulls show a "
                 "square-shaped modification associated with Teotihuacan.\n\n"
                 "Proven: two sealed royal tombs, untouched by looters.\n"
                 "Debated: whether distant Teotihuacan took control of these Maya kingdoms, or locals adopted its customs.\n\n"
                 "Sources: Guatemala Ministry of Culture and Sports, National Geographic, ABC News, Euronews, Scientific Inquirer.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 4 Dec 2026.\n"
                 "(Discovery news #2, Troy pattern)"),
    tags=['maya', 'royal tombs', 'guatemala', 'la honradez', 'chochkitam', 'teotihuacan', 'archaeology',
          'national geographic', 'estrada-belli', 'discovery', 'news'],
    voice='bm_george',
    punch=0.08,
    lines=["Looters missed two tombs of kings.",
           "For decades, looters stripped the Maya city of La Honradez in Guatemala. But under its palace, two royal tombs stayed sealed for sixteen hundred years.",
           "One shaft was so narrow, only one student fit. She was lowered on a rope and dug alone.",
           "Inside: a jade rain god, thirteen vessels, and what may be the oldest tortilla griddle in the Maya lowlands.",
           "Proven: the tombs were untouched. Debated: whether distant Teotihuacan ruled these kings."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    plates=[dict(stages=A, show=[(0, 2), ('L1:but', 3), ('L1:sixteen', 4), ('L2', 5), ('L2.end', 6)]),
            dict(stages=B, show=[(0, 1), ('L3:oldest', 2), ('L3:thirteen', 3), ('L3:lowlands', 4)])],
    camera=[(0, 720, 1560, 1700), ('L0.end', 720, 1560, 1850),
            ('L1+0.1', 720, 1300, 2400), ('L1:but', 720, 1200, 2300), ('L1:sixteen', 720, 1400, 2300),
            ('L1.end', 720, 1450, 2300),
            ('L2-0.1', 1000, 1650, 1300), ('L2:lowered', 1000, 1750, 1150), ('L2.end', 1000, 1800, 1150),
            ('L3-0.1', 720, PH + 1150, 2000), ('L3:oldest', 720, PH + 900, 2000), ('L3:lowlands', 720, PH + 1100, 2200),
            ('L3.end', 720, PH + 1150, 2250),
            ('L4-0.1', 720, 1280, 2560), ('L4:debated', 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1-0.1', text='NEW FIND', font='AlfaSlabOne-400', size=72, paper=(178, 30, 24), ink=(250, 246, 238),
                tape=False, x=540, y=290, rot=0),
           dict(at=0, until='L1-0.1', text='LOOTERS MISSED THIS', font='AlfaSlabOne-400', size=66, paper=(252, 250, 246),
                x=540, y=420, rot=-2)],
    stamps=[dict(at='L4:proven', text='PROVEN', size=84, color=(30, 70, 52), x=280, y=560, rot=-5),
            dict(at='L4:debated', text='DEBATED', size=84, color=(160, 32, 24), x=830, y=650, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
