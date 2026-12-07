"""Myth Dug Up #030 (DISCOVERY NEWS #6) — two ~40,000-year-old bird figurines carved from mammoth ivory, found in
Hohle Fels Cave (Swabian Jura, Germany), presented by the University of Tuebingen as the smallest figurines of their age.
Title pattern: discovery (concrete object + contrast: 40,000 years old vs. smaller than a coin).
Plates: a two-colour wood-type poster with one huge sitting bird and a coin outline for scale (letterpress), and a
cut-and-paste collage with a halftone print of the two tiny carvings next to a coin (newscollage).
Generic objects only, no people, not a copy of the real photos.
Facts (University of Tuebingen release via ScienceDaily, 1/5 Dec 2026):
- Two bird figurines of mammoth ivory, ~40,000 years old, Aurignacian, Hohle Fels Cave (UNESCO World Heritage
  "Caves and Ice Age Art of the Swabian Jura"); found in 2025, made public Dec 2026, called "find of the year".
- Each roughly 2 x 1 x 0.5 cm; weights 1.3 g and 0.7 g; the smallest figurines known from the period (others 3-9 cm).
- One intact, apparently a bird sitting on its eggs (ptarmigan suspected); the other incomplete, wings spread
  (flight, landing or courtship).
- Same layer, ~1.5 m apart -> possibly one artist (not confirmed). Excavation director Prof. Nicholas Conard.
- Purpose unknown (talisman / identity marker suggested). On show at urmu Blaubeuren until 4 Apr 2027.
Facts as of 7 Dec 2026."""
from pathlib import Path
import numpy as np
from letterpress import Letterpress, RED, BLACK
from newscollage import NewsCollage, Photo, RED as NRED, MUSTARD

W, H = 1440, 2560


def press(lp, name):
    lp.press(RED); lp.press(BLACK); lp.stage(name)


def paint_poster(out):
    lp = Letterpress(W, H, seed=301)
    lp.paper()
    lp.border(60, 60, W - 60, H - 60, weight=5)
    lp.stage('paper')
    # one huge sitting bird (ptarmigan-like): round body, small head, short beak, tail
    body = lp.shape([(260, 1500), (420, 1180), (760, 1080), (1060, 1180), (1220, 1420), (1180, 1700), (900, 1820),
                     (520, 1800), (300, 1700)])
    head = lp.ellipse(470, 1080, 190, 175)
    tail = lp.poly([(1150, 1300), (1330, 1180), (1310, 1420), (1200, 1500)])
    bird = np.clip(body + head + tail, 0, 1)
    lp.tint(bird, ink=RED)
    lp.clear(bird, ink=BLACK)
    lp.hatch(bird * lp.ramp((500, 1100), (1100, 1800)), angle=30, spacing=11)
    lp.key(bird, width=6, heavy=12)
    lp.solid(lp.poly([(290, 1060), (200, 1100), (295, 1120)]), ink=BLACK)        # beak
    lp.solid(lp.ellipse(420, 1050, 30, 30), ink=BLACK)                            # eye
    for k in range(4):                                                            # wing feathers
        lp.line([(640 + k * 90, 1330 + k * 15), (900 + k * 70, 1560 + k * 20)], width=7, ink=BLACK)
    lp.solid(lp.rect(250, 1830, 1190, 1850), ink=BLACK)                           # the nest line
    press(lp, 'bird')
    # coin outline for scale + "2 cm" ruler
    lp.solid(np.clip(lp.ellipse(1080, 2080, 120, 120) - lp.ellipse(1080, 2080, 104, 104), 0, 1), ink=BLACK)
    lp.text('COIN', 1080, 2100, 52, face='gothic', ink=BLACK, anchor='ms')
    lp.solid(lp.rect(200, 2060, 820, 2072), ink=RED)
    for x in (200, 510, 820):
        lp.solid(lp.rect(x - 4, 2030, x + 4, 2100), ink=RED)
    lp.text('REAL SIZE: 2 CM', 510, 2010, 60, face='gothic', ink=RED, anchor='ms')
    press(lp, 'scale')
    lp.type_line('NEW FIND', 330, W - 330, 240, 90, face='gothic', ink=RED)
    lp.type_line('40,000 YEARS', 130, W - 130, 510, 200, face='clarendon', ink=BLACK, shade=(8, 6, RED, 3))
    lp.rule(140, W - 140, 590, kind='double', weight=4)
    press(lp, 'names')
    lp.type_line('MAMMOTH IVORY', 200, W - 200, 2300, 130, face='clarendon', ink=RED, shade=(9, 7, BLACK, 4))
    lp.type_line('HOHLE FELS  ·  GERMANY', 260, W - 260, 2430, 60, face='gothic', ink=BLACK)
    press(lp, 'place')
    lp.fold('h', 1280, depth=0.4); lp.tone_edges(); lp.foxing(n=70); lp.tack(110, 110); lp.tack(W - 110, 110)
    lp.stage('aged')
    lp.save(str(out / 'poster.png'), stages_dir=str(out / 'poster'))


def birds_photo():
    p = Photo(1100, 760, seed=302)
    # the coin (metal) on the right
    p.disc(880, 420, 150, z=2, height=10, bevel=8, albedo=0.7, metal=0.9, gloss=0.5, turned=1.0)
    p.ring(880, 420, 128, 150, z=11, height=4, albedo=0.7, metal=0.9, gloss=0.5)
    # sitting bird (ivory): body dome + head dome
    p.dome(330, 300, 150, 95, z=2, albedo=0.92, gloss=0.35)
    p.dome(205, 230, 62, 58, z=10, albedo=0.92, gloss=0.35)
    p.poly([(150, 225), (110, 240), (150, 250)], z=20, height=4, albedo=0.85, metal=0.0)
    # spread-wing bird (incomplete): body + two wings
    p.dome(380, 590, 70, 50, z=4, albedo=0.9, gloss=0.3)
    p.poly([(330, 580), (120, 470), (160, 560), (320, 620)], z=3, height=8, albedo=0.88, metal=0.0, gloss=0.3)
    p.poly([(430, 580), (640, 480), (600, 570), (440, 620)], z=3, height=8, albedo=0.88, metal=0.0, gloss=0.3)
    p.glare(300, 260, 20, 120, 200, 260, strength=0.3)
    return p


def paint_collage(out):
    nc = NewsCollage(W, H, seed=3002)
    nc.board()
    for (w, h, x, y, r, sides) in ((980, 1200, 450, 700, -4, 'rb'), (900, 1250, 1020, 1600, 5, 'lt'), (900, 900, 430, 2150, -2, 'rt')):
        sh = nc.newsprint(w, h, columns=3); sh.tear(sides); nc.paste(sh, x, y, rot=r)
    nc.stage('board')
    nc.disc(720, 1250, 680, NRED)
    sh = nc.print_photo(birds_photo()); sh.cut_rect(snip=0.3); nc.paste(sh, 720, 1250, rot=-3)
    nc.stage('birds')
    nc.ransom('SMALLER', 230, 420, 130, rot=3)
    nc.ransom('THAN A COIN', 200, 600, 84, rot=-2)
    nc.tape(240, 300, 200, rot=-12)
    nc.stage('words')
    nc.label('0.7 GRAMS', 300, 1900, 72, face='typewriter_bold', block=MUSTARD, rot=2)
    nc.label('1.5 M APART', 330, 2070, 64, face='typewriter_bold', rot=-3)
    nc.stage('labels')
    nc.stamp(1060, 2380, [('ICE AGE', 60)], rot=-8)
    nc.stage('stamp')
    nc.save(str(out / 'collage.png'), stages_dir=str(out / 'collage'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_poster(out)
    paint_collage(out)


PH = 2560
A = ['poster/%s.png' % n for n in ('00_paper', '01_bird', '02_scale', '03_names', '04_place', '05_aged', '06_final')]
B = ['collage/%s.png' % n for n in ('00_board', '01_birds', '02_words', '03_labels', '04_stamp', '05_final')]

EPISODE = dict(
    chapter='The smallest Ice Age birds',
    title="40,000 Years Old. These Two Birds Are Smaller Than a Coin #shorts",
    description=("In Hohle Fels Cave in southwestern Germany, archaeologists of the University of Tuebingen found two tiny bird "
                 "figurines carved from mammoth ivory about 40,000 years ago. Each is roughly 2 x 1 x 0.5 cm and they weigh just "
                 "1.3 g and 0.7 g - the smallest figurines known from this period (most others are 3-9 cm). One seems to show a "
                 "bird sitting on its eggs, possibly a ptarmigan; the other, incomplete, spreads its wings. They lay in the same "
                 "layer about 1.5 m apart, so one artist may have made both. The find, made in 2025 and published now, has been "
                 "called 'find of the year' and is on show at the urmu museum in Blaubeuren until April 2027.\n\n"
                 "Proven: two ivory birds, about 40,000 years old, from Hohle Fels.\n"
                 "Debated: which birds they show, what they were for, and whether one artist carved both.\n\n"
                 "Sources: University of Tuebingen announcement, ScienceDaily.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 7 Dec 2026.\n"
                 "(Discovery news #6, concrete find + contrast)"),
    tags=['ice age', 'hohle fels', 'mammoth ivory', 'figurine', 'tuebingen', 'swabian jura', 'aurignacian',
          'archaeology', 'prehistoric art', 'discovery', 'news'],
    voice='bm_george',
    punch=0.08,
    say={'Hohle': 'Hole-uh', 'Fels': 'Fells', 'Tübingen': 'Tue-bing-en'},
    lines=["Two birds, smaller than a coin.",
           "Carved from mammoth ivory about forty thousand years ago, in Hohle Fels Cave in Germany. The lighter one weighs under a gram.",
           "Each is about two centimetres long, the smallest figurines known from that age, says the University of Tübingen.",
           "One seems to sit on its eggs. The other spreads its wings. They lay just one and a half metres apart.",
           "Proven: their age and the ivory. Debated: which bird they show, and whether one artist carved both."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    plates=[dict(stages=A, show=[(0, 1), ('L1', 2), ('L1:forty', 3), ('L1:cave', 4), ('L4', 6)]),
            dict(stages=B, show=[(0, 1), ('L2-0.1', 3), ('L3:apart', 4)])],
    camera=[(0, 660, 1420, 1550), ('L0.end', 680, 1420, 1700),
            ('L1+0.1', 720, 1280, 2560), ('L1:cave', 720, 1400, 2200), ('L1:lighter', 880, 1980, 1200),
            ('L1.end', 880, 1980, 1250),
            ('L2-0.1', 720, PH + 1250, 1500), ('L2:smallest', 720, PH + 1000, 2000), ('L2:university', 720, PH + 1600, 1900),
            ('L2.end', 720, PH + 1600, 1950),
            ('L3-0.1', 720, 1450, 1500), ('L3:other', 620, 1350, 1300), ('L3:apart', 720, PH + 1900, 1500),
            ('L3.end', 720, PH + 1900, 1550),
            ('L4-0.1', 720, 1280, 2560), ('L4:debated', 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1-0.1', text='NEW FIND', font='AlfaSlabOne-400', size=72, paper=(178, 30, 24), ink=(250, 246, 238),
                tape=False, x=540, y=230, rot=0),
           dict(at=0, until='L1-0.1', text='40,000-YEAR-OLD ART', font='AlfaSlabOne-400', size=64, paper=(252, 250, 246),
                x=540, y=360, rot=-2)],
    stamps=[dict(at='L4:proven', text='PROVEN', size=84, color=(30, 70, 52), x=300, y=700, rot=-5),
            dict(at='L4:debated', text='DEBATED', size=84, color=(160, 32, 24), x=800, y=760, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
