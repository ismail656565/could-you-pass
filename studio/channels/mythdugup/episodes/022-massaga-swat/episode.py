"""Myth Dug Up #022 (DISCOVERY NEWS) — an ancient city under a sports ground in Mingora (Swat Valley, Pakistan) that
some scholars identify with Massaga, the city Alexander the Great besieged.
Title pattern: discovery / "lost city" (Troy pattern).
Plates: a two-colour wood-type poster with a generic crested ancient helmet (letterpress), and a hand-drawn site plan
collage of halftone finds (coins, beads, bracelet) and a 1959-style aerial street grid (newscollage). Generic objects only, no people.
Facts (Arkeonews 2 Dec 2026; WE News "Ancient city emerges beneath Mingora's Grassy Ground"; Al Qamar curator
interview 30 Nov 2026; E. Iori, East and West, 2023):
- Excavation at "Grassy Ground", Mingora, Swat Valley, Khyber Pakhtunkhwa, Pakistan, by the Italian Archaeological
  Mission in Pakistan / KhyberPATH project with the provincial Directorate General of Archaeology and Museums;
  about 50 m2 opened behind the stadium pavilion, two-month permit.
- Finds: building foundations, traces of roads and defensive walls, pottery, coins, beads, bracelets, jewelry,
  sculpture fragments. Some architecture dated to the 3rd-4th century AD (Late Kushan).
- A 1959 aerial photograph shows a north-south main street about 6 m wide, east-west roads 4-6 m, rectangular
  buildings, and traces ~6 m wide read as possible defensive walls. The city may have covered 100-120 hectares.
- Ancient writers (Arrian, Curtius Rufus) describe Alexander's siege of Massaga, capital of the Assakenoi, c. 327 BC;
  its location has long been debated. Mingora is a scholarly identification, not confirmed; the excavation has found
  no direct evidence linking the new structures to Alexander's campaign.
Facts as of 3 Dec 2026."""
from pathlib import Path
import math
import numpy as np
from letterpress import Letterpress, RED, BLACK
from newscollage import NewsCollage, Photo, RED as NRED, MUSTARD

W, H = 1440, 2560


def press(lp, name):
    lp.press(RED); lp.press(BLACK); lp.stage(name)


def paint_poster(out):
    lp = Letterpress(W, H, seed=221)
    lp.paper()
    lp.border(60, 60, W - 60, H - 60, weight=5)
    lp.stage('paper')
    # crested helmet, big, centre of the sheet (generic ancient bronze helmet)
    cx, cy = 720, 1440
    dome = lp.ellipse(cx, cy - 60, 330, 380)
    lower = lp.poly([(cx - 330, cy - 60), (cx + 330, cy - 60), (cx + 300, cy + 330), (cx + 250, cy + 520),
                     (cx + 70, cy + 470), (cx - 70, cy + 470), (cx - 250, cy + 520), (cx - 300, cy + 330)])
    helm = np.clip(dome + lower, 0, 1)
    eyes = np.clip(lp.ellipse(cx - 135, cy + 40, 105, 48, rot=-12) + lp.ellipse(cx + 135, cy + 40, 105, 48, rot=12), 0, 1)
    slot = lp.poly([(cx - 70, cy + 60), (cx + 70, cy + 60), (cx + 50, cy + 480), (cx - 50, cy + 480)])
    nose = lp.poly([(cx - 26, cy - 10), (cx + 26, cy - 10), (cx + 22, cy + 230), (cx - 22, cy + 230)])
    opening = np.clip(np.clip(eyes + slot, 0, 1) - nose, 0, 1)
    body = np.clip(helm - opening, 0, 1)
    lp.tint(body, ink=RED)
    lp.clear(body, ink=BLACK)
    lp.key(body, width=6, heavy=13)
    lp.hatch(body, angle=35, spacing=12)
    lp.solid(opening, ink=BLACK)
    shine = lp.ellipse(cx - 150, cy - 250, 50, 120, rot=-30)
    lp.clear(shine, ink=BLACK); lp.clear(shine, ink=RED)
    pts = [(cx + 385 * math.cos(math.radians(a)), cy - 60 - 435 * math.sin(math.radians(a))) for a in range(180, -1, -10)]
    crest = lp.tube(pts, w0=120, w1=120)
    lp.tint(crest, ink=RED)
    lp.key(crest, width=5, heavy=10)
    lp.hatch(crest, angle=90, spacing=8)
    press(lp, 'helmet')
    lp.type_line('NEW FIND', 330, W - 330, 250, 90, face='gothic', ink=RED)
    lp.type_line('MASSAGA?', 140, W - 140, 560, 250, face='clarendon', ink=BLACK, shade=(8, 6, RED, 3))
    lp.rule(140, W - 140, 640, kind='double', weight=4)
    press(lp, 'names')
    lp.rule(140, W - 140, 2000, kind='double', weight=4)
    lp.type_line('BESIEGED 327 BC', 170, W - 170, 2200, 150, face='clarendon', ink=RED, shade=(9, 7, BLACK, 4))
    press(lp, 'date')
    lp.type_line('SWAT VALLEY  ·  PAKISTAN', 230, W - 230, 2380, 62, face='gothic', ink=BLACK)
    press(lp, 'place')
    lp.fold('h', 1280, depth=0.6); lp.tone_edges(); lp.foxing(n=90); lp.tack(110, 110); lp.tack(W - 110, 110)
    lp.stage('aged')
    lp.save(str(out / 'poster.png'), stages_dir=str(out / 'poster'))


def finds_photo():
    p = Photo(900, 900, seed=223)
    for k, (x, y, r) in enumerate(((250, 260, 120), (470, 200, 100), (330, 470, 110), (600, 420, 95))):   # coins
        p.disc(x, y, r, z=6 + 2 * k, height=10, bevel=6, albedo=0.55, metal=0.9, gloss=0.5)
        p.ring(x, y, r - 22, r - 14, z=17 + 2 * k, albedo=0.4, metal=0.9)
    p.ring(620, 690, 150, 190, z=12, albedo=0.7, metal=0.95, gloss=0.7)                                  # bracelet
    for k in range(14):                                                                                  # bead string
        t = k / 13.0
        p.disc(120 + 420 * t, 760 - 90 * math.sin(t * math.pi), 26, z=10, height=14, albedo=0.25 + 0.5 * (k % 2), gloss=0.8)
    p.glare(250, 230, 20, 80, 200, 260, strength=0.4)
    return p


def aerial_photo():
    p = Photo(1000, 760, seed=224)
    p.poly([(0, 0), (1000, 0), (1000, 760), (0, 760)], height=1, bevel=1, albedo=0.45, gloss=0.0)
    for (y0, y1) in ((60, 210), (260, 410), (460, 610)):
        for (x0, x1) in ((80, 400), (560, 900)):
            p.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z=2, height=6, bevel=3, albedo=0.2, gloss=0.1)
    p.poly([(440, 0), (520, 0), (520, 760), (440, 760)], z=3, height=1, bevel=1, albedo=0.95, gloss=0.0)   # main street
    p.poly([(940, 0), (985, 0), (985, 760), (940, 760)], z=3, height=8, bevel=2, albedo=0.1, gloss=0.0)   # wall trace
    return p


def paint_collage(out):
    nc = NewsCollage(W, H, seed=2202)
    nc.board()
    for (w, h, x, y, r, sides) in ((980, 1200, 450, 700, -4, 'rb'), (900, 1250, 1020, 1600, 5, 'lt'), (900, 900, 430, 2150, -2, 'rt')):
        sh = nc.newsprint(w, h, columns=3); sh.tear(sides); nc.paste(sh, x, y, rot=r)
    nc.stage('board')
    nc.disc(720, 900, 600, NRED)
    sh = nc.print_photo(finds_photo()); sh.cutout(14); nc.paste(sh, 720, 900, rot=-3)
    nc.stage('finds')
    nc.ransom('COINS', 200, 300, 110, rot=3)
    nc.ransom('JEWELRY', 640, 1500, 100, rot=-3)
    nc.tape(260, 230, 200, rot=-12)
    nc.stage('words')
    sh = nc.print_photo(aerial_photo()); sh.cut_rect(); nc.paste(sh, 740, 1960, rot=3)
    nc.label('1959 AERIAL PHOTO', 300, 1530 + 160, 56, face='typewriter_bold', block=MUSTARD, rot=2)
    nc.tape(330, 1600, 170, rot=60); nc.tape(1170, 1640, 170, rot=-50)
    nc.stage('aerial')
    nc.label('6 m STREETS', 260, 2420, 60, face='typewriter_bold', rot=-2)
    nc.label('WALLS?', 950, 2420, 60, face='typewriter_bold', block=MUSTARD, rot=3)
    nc.stage('labels')
    nc.stamp(1060, 330, [('100+ HECTARES?', 56)], rot=-8)
    nc.stage('stamp')
    nc.save(str(out / 'collage.png'), stages_dir=str(out / 'collage'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_poster(out)
    paint_collage(out)


PH = 2560
B = ['collage/%s.png' % n for n in ('00_board', '01_finds', '02_words', '03_aerial', '04_labels', '05_stamp', '06_final')]
A = ['poster/%s.png' % n for n in ('00_paper', '01_helmet', '02_names', '03_date', '04_place', '05_aged', '06_final')]

EPISODE = dict(
    chapter='The lost city of Massaga?',
    title="The City Alexander Besieged Vanished. It May Be Under a Field #shorts",
    description=("Ancient writers say Alexander the Great besieged Massaga, capital of the Assakenoi, around 327 BC. "
                 "Where it stood has been debated ever since. Now archaeologists from the Italian Archaeological Mission in "
                 "Pakistan and the Khyber Pakhtunkhwa archaeology directorate are excavating under 'Grassy Ground', a sports "
                 "ground in Mingora in the Swat Valley. They report building foundations, traces of roads and walls, coins, "
                 "beads, bracelets, pottery and sculpture fragments. A 1959 aerial photo shows a main street about 6 m wide, "
                 "side roads and possible defensive walls; the city may have covered 100-120 hectares. Some remains date to "
                 "the 3rd-4th century AD, and so far no direct evidence links them to Alexander.\n\n"
                 "Proven: an ancient city lies under the sports ground.\n"
                 "Debated: whether it is Massaga, the city Alexander besieged.\n\n"
                 "Sources: Arkeonews, WE News, Al Qamar; Iori (East and West, 2023); Arrian, Curtius Rufus.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 3 Dec 2026.\n"
                 "(Discovery news, Troy pattern)"),
    tags=['alexander the great', 'massaga', 'swat valley', 'mingora', 'pakistan', 'archaeology', 'lost city',
          'ancient city', 'gandhara', 'discovery', 'news'],
    voice='bm_george',
    punch=0.08,
    lines=["Alexander's lost city may be found.",
           "Ancient historians say he stormed a city called Massaga. For millennia, no one could find it.",
           "Now, under a sports ground in Pakistan's Swat Valley, archaeologists are digging up foundations, coins and jewelry.",
           "An old aerial photo shows six metre streets and possible walls. The city may have covered over a hundred hectares.",
           "Proven: an ancient city lies here. Debated: whether it is Massaga. So far, no direct link to Alexander."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    plates=[dict(stages=A, show=[(0, 2), ('L1:massaga', 3), ('L2', 4), ('L2.end', 5)]),
            dict(stages=B, show=[(0, 1), ('L2:digging', 2), ('L3', 3), ('L3:six', 4), ('L3:city', 5)])],
    camera=[(0, 720, 1250, 2150), ('L0.end', 720, 1300, 2250),
            ('L1+0.1', 720, 1000, 2000), ('L1:massaga', 720, 1450, 2100), ('L1:for', 720, 1480, 2150),
            ('L1.end', 720, 1400, 2250),
            ('L2-0.1', 720, PH + 900, 1900), ('L2:digging', 720, PH + 950, 1800), ('L2:coins', 720, PH + 1000, 1900),
            ('L2.end', 720, PH + 1050, 1950),
            ('L3', 720, PH + 1700, 1650), ('L3:possible', 720, PH + 1720, 1650), ('L3:city', 720, PH + 1500, 2100),
            ('L3.end', 720, PH + 1480, 2150),
            ('L4-0.1', 720, 1050, 1950), ('L4:debated', 720, 1050, 2000), ('END', 720, 1050, 2000)],
    cards=[dict(at=0, until='L1-0.1', text='NEW FIND', font='AlfaSlabOne-400', size=72, paper=(178, 30, 24), ink=(250, 246, 238),
                tape=False, x=540, y=420, rot=0),
           dict(at=0, until='L1-0.1', text="ALEXANDER'S LOST CITY?", font='AlfaSlabOne-400', size=66, paper=(252, 250, 246),
                x=540, y=545, rot=-2)],
    stamps=[dict(at='L4:proven', text='PROVEN', size=84, color=(30, 70, 52), x=280, y=700, rot=-5),
            dict(at='L4:debated', text='DEBATED', size=84, color=(160, 32, 24), x=790, y=720, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
