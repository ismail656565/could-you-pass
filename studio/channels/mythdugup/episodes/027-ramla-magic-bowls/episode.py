"""Myth Dug Up #027 (DISCOVERY NEWS #4) — two ~1,000-year-old clay "magic bowls" from the Abbasid period found side by
side in Ramla, Israel, both inscribed with the Arabic word for "protection"; described as the first of their kind found
in Israel.
Title pattern: discovery (Maya pattern: old belief -> what was found).
Plates: a two-colour wood-type poster with one huge bowl seen from above, a spiral inscription band and a circle in
the middle (letterpress), and a cut-and-paste collage with a halftone print of the two bowls side by side (newscollage).
Generic objects only, no people, no real inscription reproduced.
Facts (Hebrew University of Jerusalem announcement via Jewish News 2 Dec 2026; Archaeology Magazine 4 Dec 2026):
- Salvage excavation summer 2025 in Ramla's Ben-Gurion neighbourhood, led by Dr. Oren Gutfeld and Michal Haber
  (Hebrew University Institute of Archaeology), funded by the Israel Land Development Company; preliminary
  excavation by the Israel Antiquities Authority (Dr. Hagit Torge).
- Two small clay bowls found side by side in an Abbasid-era building (8th-10th c. CE, ~1,000 years old), each missing
  only one or two fragments; described as the first discovery of their kind in Israel.
- Both carry the same Arabic word "hawt" ("protection") inside a circle. Researchers believe they were talismans
  against illness, misfortune and the evil eye ("probably" used in magical practice).
- Prof. Robert Hoyland (NYU): "a rare and exciting find"; metal bowls known from the 12th c. on, ceramic ones from
  Iraq / western Iran from the 4th-8th c. -> these fall in between, raising questions about the tradition's continuity.
- To be shown 17 Dec 2026 at the Hebrew University's "What Did You Do Last Summer?" conference.
Facts as of 6 Dec 2026."""
from pathlib import Path
import math
import numpy as np
from letterpress import Letterpress, RED, BLACK
from newscollage import NewsCollage, Photo, RED as NRED, MUSTARD

W, H = 1440, 2560


def press(lp, name):
    lp.press(RED); lp.press(BLACK); lp.stage(name)


def spiral_pts(cx, cy, r0, r1, turns, sq=1.0, n=500):
    t = np.linspace(0, 1, n)
    a = t * turns * 2 * math.pi
    r = r0 + (r1 - r0) * t
    return [(cx + rr * math.cos(aa), cy + rr * math.sin(aa) * sq) for rr, aa in zip(r, a)]


def paint_poster(out):
    lp = Letterpress(W, H, seed=271)
    lp.paper()
    lp.border(60, 60, W - 60, H - 60, weight=5)
    lp.stage('paper')
    cx, cy, R = 720, 1330, 600
    outer = lp.ellipse(cx, cy, R, R * 0.92)
    inner = lp.ellipse(cx, cy + 20, R - 70, (R - 70) * 0.92)
    rim = np.clip(outer - inner, 0, 1)
    lp.tint(inner, ink=RED)
    lp.clear(inner, ink=BLACK)
    lp.solid(rim, ink=BLACK)
    lp.hatch(inner, angle=30, spacing=14)
    press(lp, 'bowl')
    # spiral inscription band + the word-circle in the middle
    lp.line(spiral_pts(cx, cy + 20, 150, 470, 3.2, 0.92), width=12, ink=BLACK)
    ring = np.clip(lp.ellipse(cx, cy + 20, 120, 112) - lp.ellipse(cx, cy + 20, 96, 88), 0, 1)
    lp.solid(ring, ink=BLACK)
    lp.solid(lp.ellipse(cx, cy + 20, 70, 64), ink=RED)
    # two missing fragments (chips) in the rim
    lp.clear(lp.poly([(cx + 420, cy - 450), (cx + 520, cy - 330), (cx + 560, cy - 420)]), ink=BLACK)
    press(lp, 'spiral')
    lp.type_line('NEW FIND', 330, W - 330, 250, 90, face='gothic', ink=RED)
    lp.type_line('MAGIC BOWLS', 130, W - 130, 520, 190, face='clarendon', ink=BLACK, shade=(8, 6, RED, 3))
    lp.rule(140, W - 140, 600, kind='double', weight=4)
    press(lp, 'names')
    lp.type_line('1,000 YEARS OLD', 170, W - 170, 2250, 150, face='clarendon', ink=RED, shade=(9, 7, BLACK, 4))
    press(lp, 'date')
    lp.type_line('RAMLA  ·  ISRAEL', 330, W - 330, 2400, 64, face='gothic', ink=BLACK)
    press(lp, 'place')
    lp.fold('h', 1280, depth=0.5); lp.tone_edges(); lp.foxing(n=80); lp.tack(110, 110); lp.tack(W - 110, 110)
    lp.stage('aged')
    lp.save(str(out / 'poster.png'), stages_dir=str(out / 'poster'))


def bowls_photo():
    p = Photo(1100, 700, seed=272)
    for cx in (290, 810):
        p.disc(cx, 350, 250, z=4, height=14, bevel=12, albedo=0.72, gloss=0.25)
        p.ring(cx, 350, 222, 250, z=18, height=8, albedo=0.6, metal=0.0, gloss=0.2)
        p.spiral(cx, 350, 70, 200, turns=3, width=7, z=19, height=2, albedo=0.12, metal=0.0, gloss=0.1)
        p.ring(cx, 350, 46, 58, z=19, height=2, albedo=0.1, metal=0.0, gloss=0.1)
    p.glare(250, 260, 30, 150, 200, 260, strength=0.3)
    return p


def paint_collage(out):
    nc = NewsCollage(W, H, seed=2702)
    nc.board()
    for (w, h, x, y, r, sides) in ((980, 1200, 450, 700, -4, 'rb'), (900, 1250, 1020, 1600, 5, 'lt'), (900, 900, 430, 2150, -2, 'rt')):
        sh = nc.newsprint(w, h, columns=3); sh.tear(sides); nc.paste(sh, x, y, rot=r)
    nc.stage('board')
    nc.disc(720, 1250, 660, NRED)
    sh = nc.print_photo(bowls_photo()); sh.cutout(14); nc.paste(sh, 720, 1250, rot=-3)
    nc.stage('bowls')
    nc.ransom('FIRST', 230, 420, 130, rot=3)
    nc.ransom('IN  ISRAEL', 270, 600, 92, rot=-2)
    nc.tape(240, 300, 200, rot=-12)
    nc.stage('words')
    nc.label('ONE WORD: PROTECTION', 290, 1900, 62, face='typewriter_bold', block=MUSTARD, rot=2)
    nc.label('AGAINST THE EVIL EYE', 320, 2060, 60, face='typewriter_bold', rot=-3)
    nc.stage('labels')
    nc.stamp(1060, 2380, [('AD 700-1000', 54)], rot=-8)
    nc.stage('stamp')
    nc.save(str(out / 'collage.png'), stages_dir=str(out / 'collage'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_poster(out)
    paint_collage(out)


PH = 2560
A = ['poster/%s.png' % n for n in ('00_paper', '01_bowl', '02_spiral', '03_names', '04_date', '05_place', '06_aged', '07_final')]
B = ['collage/%s.png' % n for n in ('00_board', '01_bowls', '02_words', '03_labels', '04_stamp', '05_final')]

EPISODE = dict(
    chapter='The bowls that said protection',
    title="No One Had Found a Magic Bowl in Israel. Then Two Turned Up #shorts",
    description=("Archaeologists from the Hebrew University of Jerusalem found two small clay 'magic bowls', about 1,000 years "
                 "old, lying side by side in an Abbasid-period building (8th-10th century) in Ramla, Israel. They are described "
                 "as the first finds of their kind in Israel. Both carry the same Arabic word, 'hawt' - 'protection' - written "
                 "inside a circle. Researchers believe they were talismans meant to guard a home against illness, misfortune and "
                 "the evil eye. NYU historian Robert Hoyland calls them 'a rare and exciting find': similar ceramic bowls are "
                 "known from Iraq and western Iran from the 4th-8th centuries and metal ones from the 12th century on, so these "
                 "fall right in between. The bowls go on display on 17 December.\n\n"
                 "Proven: two inscribed clay bowls, found side by side in Ramla.\n"
                 "Debated: their exact use, and whether the magic-bowl tradition ran unbroken for centuries.\n\n"
                 "Sources: Hebrew University of Jerusalem / Israel Antiquities Authority announcement, Jewish News, Archaeology Magazine.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 6 Dec 2026.\n"
                 "(Discovery news #4, Maya pattern)"),
    tags=['magic bowls', 'incantation bowls', 'ramla', 'israel', 'abbasid', 'hebrew university', 'archaeology',
          'evil eye', 'talisman', 'discovery', 'news'],
    voice='bm_george',
    punch=0.08,
    lines=["Two magic bowls, side by side.",
           "No bowl like this had ever been found in Israel, researchers say. Then a dig in Ramla turned up two, about a thousand years old.",
           "Inside each one, the same Arabic word, written in a circle: protection.",
           "They were probably talismans, meant to guard a home from illness, bad luck, and the evil eye.",
           "Proven: the bowls and the word. Debated: whether this magic tradition ran unbroken for centuries."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    plates=[dict(stages=B, show=[(0, 1), ('L1:then', 2), ('L3', 3), ('L3:evil', 4)]),
            dict(stages=A, show=[(0, 1), ('L2', 2), ('L2:protection', 3), ('L4', 4), ('L4:debated', 6)])],
    camera=[(0, 720, 1250, 1500), ('L0.end', 720, 1250, 1650),
            ('L1+0.1', 720, 1150, 2000), ('L1:then', 720, 820, 1640), ('L1:thousand', 720, 1150, 2100),
            ('L1.end', 720, 1200, 2150),
            ('L2-0.1', 720, PH + 1350, 1500), ('L2:arabic', 720, PH + 1350, 1300), ('L2:protection', 720, PH + 1300, 1900),
            ('L2.end', 720, PH + 1300, 1950),
            ('L3-0.1', 720, 1500, 1900), ('L3:guard', 720, 1700, 1700), ('L3:evil', 720, 1800, 1700),
            ('L3.end', 720, 1800, 1700),
            ('L4-0.1', 720, PH + 1280, 2560), ('L4:debated', 720, PH + 1280, 2560), ('END', 720, PH + 1280, 2560)],
    cards=[dict(at=0, until='L1-0.1', text='NEW FIND', font='AlfaSlabOne-400', size=72, paper=(178, 30, 24), ink=(250, 246, 238),
                tape=False, x=540, y=230, rot=0),
           dict(at=0, until='L1-0.1', text='1,000-YEAR-OLD MAGIC', font='AlfaSlabOne-400', size=64, paper=(252, 250, 246),
                x=540, y=360, rot=-2)],
    stamps=[dict(at='L4:proven', text='PROVEN', size=84, color=(30, 70, 52), x=280, y=700, rot=-5),
            dict(at='L4:debated', text='DEBATED', size=84, color=(160, 32, 24), x=800, y=1250, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
