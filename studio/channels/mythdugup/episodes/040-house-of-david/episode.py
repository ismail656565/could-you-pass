"""Myth Dug Up #040 (LEGEND PROVEN) — King David: before 1993 no ancient inscription outside the Bible was known to
name him, and some historians treated him as legend. In July 1993 Gila Cook, a member of Avraham Biran's team at
Tel Dan (northern Israel), found a basalt stele fragment in the rubble of a wall; its Old Aramaic inscription (9th
century BC) contains "bytdwd", read by most scholars as "House of David".
Plates: a two-colour wood-type poster of a generic broken basalt slab with rows of incised strokes (own simplified
glyphs, not a copy of the real text), one group marked in red (letterpress), and a field-notebook sketch chart of the
coast with Tel Dan marked (codex via kit.chart; schematic). Objects only, no people, no religious judgement.
Facts (Wikipedia "Tel Dan stele"; World History Encyclopedia "Tel Dan Inscription"; Israel Museum holds it):
- Fragment A found July 1993 by Gila Cook of Avraham Biran's team at Tel Dan; fragments B1/B2 found June 1994.
- Basalt; Old Aramaic in Phoenician script; generally dated to the 9th century BC (WHE: mid-9th to 8th c. BC).
- Consensus reading of "bytdwd" = "House of David"; a minority disputes it (no word divider). Most scholars think
  Hazael of Aram-Damascus set it up (his name is not in the text). Forgery claims were rejected by most scholars
  (controlled excavation).
- On display at the Israel Museum, Jerusalem.
- How large David's kingdom was remains debated (general scholarly debate; not claimed as settled).
Facts as of 14 Dec 2026."""
from pathlib import Path
import numpy as np
from letterpress import Letterpress, RED, BLACK
import kit

W, H = 1440, 2560
CX = 720
STONE = [(260, 520), (560, 430), (880, 470), (1150, 600), (1240, 900), (1200, 1300), (1260, 1600),
         (1120, 1950), (840, 2080), (620, 1990), (420, 2100), (230, 1850), (180, 1400), (220, 1000)]
ROWS = [(700 + k * 150) for k in range(9)]
RED_ROW, RED_COLS = 5, (2, 3, 4, 5, 6, 7)


def glyph(lp, x, y, kind, s=46, w=13):
    """one simple incised sign (own invented shapes)"""
    shapes = {0: [[(x - s, y - s), (x + s, y - s), (x, y + s)]],
              1: [[(x - s, y - s), (x - s, y + s)], [(x - s, y), (x + s, y - s)]],
              2: [[(x - s, y - s), (x + s, y + s)], [(x + s, y - s), (x - s, y + s)]],
              3: [[(x - s, y + s), (x - s * 0.3, y - s), (x + s * 0.3, y + s), (x + s, y - s)]],
              4: [[(x, y - s), (x, y + s)], [(x - s, y - s), (x, y - s * 0.2)]],
              5: [[(x - s, y - s), (x + s, y - s), (x + s, y + s)], [(x - s, y), (x + s * 0.4, y)]]}
    for pts in shapes[kind % 6]:
        for p, q in zip(pts[:-1], pts[1:]):
            lp.line([p, q], width=w, taper=(0.1, 0.1))


def press(lp, name):
    lp.press(RED); lp.press(BLACK); lp.stage(name)


def paint_poster(out):
    lp = Letterpress(W, H, seed=401)
    lp.paper()
    lp.border(60, 60, W - 60, H - 60, weight=5)
    lp.stage('paper')
    body = lp.poly(STONE)
    lp.key(body, width=7, heavy=15)
    lp.hatch(body, angle=28, spacing=9, gain=1.15)
    # the broken edge: a few heavy crack lines
    lp.line([(560, 430), (600, 560), (560, 700)], width=9)
    lp.line([(1240, 900), (1120, 980), (1180, 1100)], width=8)
    lp.line([(420, 2100), (470, 1950), (430, 1850)], width=8)
    press(lp, 'stone')
    rng = np.random.default_rng(40)
    for r, y in enumerate(ROWS):
        if r == RED_ROW:
            continue
        for c in range(9):
            x = 300 + c * 105
            if not body[int(y), int(x)] > 0.5 or not body[int(y - 50), int(x)] > 0.5 or not body[int(y + 50), int(x)] > 0.5:
                continue
            glyph(lp, x, y, int(rng.integers(0, 6)), s=34, w=11)
        if r == 3:
            press(lp, 'text')
    press(lp, 'text2')
    y = ROWS[RED_ROW]
    xs = [300 + c * 105 for c in RED_COLS]
    box = lp.rect(xs[0] - 70, y - 70, xs[-1] + 70, y + 70)
    lp.clear(box, ink=BLACK)
    lp.solid(box, ink=RED)
    lp.clear(box, ink=RED)  # re-lock below with glyph holes
    lp.solid(box, ink=RED)
    for k, x in enumerate(xs):
        glyph(lp, x, y, (1, 4, 0, 3, 5, 3)[k], s=38, w=13)
    lp.key(box, width=5, heavy=8)
    press(lp, 'house')
    lp.type_line('TEL DAN  ·  1993', 260, W - 260, 2330, 110, face='clarendon', ink=BLACK, shade=(7, 5, RED, 3))
    press(lp, 'date')
    lp.fold('h', 1280, depth=0.5); lp.tone_edges(); lp.foxing(n=80); lp.tack(110, 110); lp.tack(W - 110, 110)
    lp.stage('aged')
    lp.save(str(Path(out) / 'poster.png'), stages_dir=str(Path(out) / 'poster'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_poster(out)
    return kit.chart(out, 'chart', 'TEL DAN', 'northern Israel · 1993 (sketch, not to scale)', seed=4001,
                     land='right', coast_x=380, amp=110,
                     places=[('Damascus', 1060, 620), ('Jerusalem', 760, 1950), ('Sea of Galilee', 860, 1180)],
                     find=(680, 820, 'Tel Dan'))


PH = 2560
A = ['poster/%s.png' % n for n in ('00_paper', '01_stone', '02_text', '03_text2', '04_house', '05_date', '06_aged')] + ['poster.png']
B = ['chart/%s.png' % n for n in ('00_sheet', '01_title', '02_coast', '03_land', '04_sea', '05_places', '06_find')] + ['chart.png']

EPISODE = dict(
    chapter="The House of David",
    title="King David Was 'Just a Legend'. Then This Stone Turned Up. #shorts",
    description=("Outside the Bible, no ancient inscription was known to name King David - and some historians "
                 "treated him as a legend. In July 1993, at Tel Dan in northern Israel, a member of archaeologist "
                 "Avraham Biran's team spotted a broken basalt stone in the rubble of an old wall. Its Old Aramaic "
                 "inscription, generally dated to the 9th century BC, contains the words most scholars read as "
                 "'House of David' - a royal line named after him. More pieces turned up in 1994. Today the stone "
                 "is in the Israel Museum in Jerusalem.\n\n"
                 "Proven: about 2,800 years ago, a royal house was known by David's name.\n"
                 "Debated: how big his kingdom really was - and a minority of scholars read the words differently.\n\n"
                 "Sources: World History Encyclopedia ('Tel Dan Inscription'), Israel Museum, Wikipedia 'Tel Dan "
                 "stele'.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 14 Dec 2026.\n"
                 "(Legend proven)"),
    tags=['king david', 'house of david', 'tel dan stele', 'tel dan', 'biblical archaeology', 'aramaic',
          'israel museum', 'iron age', 'archaeology', 'legend', 'history shorts'],
    voice='bm_george',
    punch=0.08,
    say={'Aramaic': 'Arra-MAY-ik', 'Biran': 'Bee-RAN'},
    lines=["Many scholars called King David a legend.",
           "Outside the Bible, not one ancient inscription was known to name him. Some historians said he never existed.",
           "Then, in nineteen ninety-three, at Tel Dan in northern Israel, an archaeologist spotted a broken stone in an old wall.",
           "Its Aramaic text, carved around twenty-eight hundred years ago, mentions the House of David. A royal line, named after him.",
           "Proven: a royal house bore David's name. Debated: how big his kingdom really was."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    display=[(2, 'nineteen', '1993,'), (2, 'ninety-three,', ''), (3, 'twenty-eight', '2,800'), (3, 'hundred', '')],
    plates=[dict(stages=A, show=[(0, 4), ('L4', 7)]),
            dict(stages=B, show=[(0, 1), ('L2', 2), ('L2+0.4', 3), ('L2:tel', 5), ('L2:northern', 6), ('L2:archaeologist', 7)])],
    camera=[(0, 720, 1260, 1550), ('L0.end', 720, 1300, 1750),
            ('L1+0.1', 720, 1280, 2300), ('L1:never', 720, 1250, 1900), ('L1.end', 720, 1280, 2450),
            ('L2-0.1', 720, PH + 1280, 2560), ('L2:tel', 760, PH + 1000, 2000), ('L2:archaeologist', 760, PH + 900, 1500),
            ('L2.end', 760, PH + 880, 1350),
            ('L3-0.1', 720, 1300, 2000), ('L3:house', 760, ROWS[RED_ROW] + 60, 1300), ('L3.end', 720, 1300, 1900),
            ('L4-0.1', 720, 1280, 2560), ('L4:debated', 720, PH + 1280, 2560), ('END', 720, PH + 1280, 2560)],
    cards=[dict(at=0, until='L1-0.1', text='KING DAVID?', font='AlfaSlabOne-400', size=96, paper=(24, 20, 18),
                ink=(229, 176, 57), tape=False, x=540, y=170, rot=-2),
           dict(at='L2:nineteen', until='L3-0.1', text='1993', font='AlfaSlabOne-400', size=110,
                paper=(252, 250, 246), ink=(150, 34, 26), x=820, y=250, rot=3),
           dict(at='L3:house', until='L4-0.1', text='"HOUSE OF DAVID"', font='AlfaSlabOne-400', size=72,
                paper=(252, 250, 246), ink=(150, 34, 26), x=540, y=300, rot=-2)],
    stamps=[dict(at='L0:legend', until='L2-0.1', text='LEGEND', size=84, color=(160, 32, 24), x=540, y=380, rot=-6),
            dict(at='L4:proven', text='PROVEN', size=84, color=(30, 70, 52), x=300, y=1000, rot=-5),
            dict(at='L4:debated', text='DEBATED', size=84, color=(160, 32, 24), x=780, y=1130, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
