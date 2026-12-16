"""Myth Dug Up #042 (LEGEND PROVEN, "Everyone Said" skeleton) — the Flood Tablet: in 1872 George Smith at the British
Museum read Tablet XI of the Epic of Gilgamesh (from the library of the Assyrian king Ashurbanipal at Nineveh) and
found a flood story with a boat and birds, much older than the biblical text.
Plates: a two-colour wood-type poster with one huge generic broken clay tablet covered in cuneiform wedges and a red
boat on the waves below it (letterpress), and a field-notebook sketch chart of the Tigris with Nineveh marked (codex
via kit.chart; schematic, not to scale). Objects only, no people, no religious judgement.
Facts (British Museum "The Flood Tablet" (K.3375) via Google Arts & Culture; National Geographic "The discovery of
the Epic of Gilgamesh" (2018); Biblical Archaeology Society "George Smith's other find"; Linda Hall Library
"George Smith"; World History Encyclopedia "The Atrahasis Epic"):
- The tablets were dug up at Nineveh (northern Iraq) in the 1840s/1850s and shipped to the British Museum; the
  Flood Tablet comes from the library of Ashurbanipal (reigned 668-631 BC), i.e. copied over 2,600 years ago.
- In 1872 George Smith, working on the tablets at the British Museum, recognised a flood story on Tablet XI:
  Utnapishtim is told by a god to build a huge boat, survives the flood, and releases a dove, a swallow and a raven
  to find dry land. Smith presented it on 3 Dec 1872 to the Society of Biblical Archaeology.
- An older Mesopotamian flood story, the Atrahasis epic, survives on Old Babylonian tablets of the 18th/17th
  century BC (about 3,700 years old).
- Debated: whether a real (local) flood in Mesopotamia inspired the stories; how the biblical and Mesopotamian
  texts are related in detail.
Facts as of 16 Dec 2026."""
from pathlib import Path
import numpy as np
from letterpress import Letterpress, RED, BLACK
import kit

W, H = 1440, 2560


def press(lp, name):
    lp.press(RED); lp.press(BLACK); lp.stage(name)


def broken_tablet(rng):
    """a rounded clay tablet with the upper right corner broken off (jagged)"""
    x0, y0, x1, y1, r = 190, 560, 1250, 1720, 80
    pts = [(x0, y0 + r)]
    pts += [(x0 + r - r * np.cos(np.radians(a)), y1 - r + r * np.sin(np.radians(a))) for a in np.linspace(0, 90, 8)]
    pts += [(x1 - r + r * np.sin(np.radians(a)), y1 - r + r * np.cos(np.radians(a))) for a in np.linspace(0, 90, 8)]
    pts += [(x1, 1180)]
    # the jagged break from the right edge to the top edge
    for t in np.linspace(0, 1, 14)[1:-1]:
        x = x1 + (840 - x1) * t + rng.uniform(-28, 28)
        y = 1180 + (y0 - 1180) * t + rng.uniform(-28, 28)
        pts.append((x, y))
    pts += [(840, y0)]
    pts += [(x0 + r - r * np.sin(np.radians(a)), y0 + r - r * np.cos(np.radians(a))) for a in np.linspace(0, 90, 8)]
    return pts


def paint_poster(out):
    lp = Letterpress(W, H, seed=421)
    rng = np.random.default_rng(42)
    lp.paper()
    lp.border(60, 60, W - 60, H - 60, weight=5)
    lp.stage('paper')
    lp.type_line('THE FLOOD', 170, W - 170, 330, 170, face='clarendon', ink=BLACK)
    lp.type_line('A STORY OLDER THAN NOAH', 220, W - 220, 430, 50, face='gothic', ink=RED)
    press(lp, 'head')
    tb = lp.poly(broken_tablet(rng))
    lp.tint(tb, ink=RED)
    lp.hatch(tb * lp.ramp((190, 560), (1250, 1720)), angle=35, spacing=12)
    lp.key(tb, width=6, heavy=11)
    press(lp, 'tablet')
    wedges = np.zeros((H, W), np.float32)
    for y in range(660, 1640, 92):
        yy = y + 66
        xe = 1190 if yy > 1150 else min(1190, 840 + (yy - 560) / 620 * 410 - 40)
        lp.rule(250, xe, yy, weight=2.0)
        x = 270 + rng.uniform(0, 30)
        while x < 1160:
            k = rng.random()
            if k < 0.5:
                wedges = np.maximum(wedges, lp.poly([(x, y + 8), (x + 26, y + 22), (x, y + 36)]))
                wedges = np.maximum(wedges, lp.poly([(x + 20, y + 19), (x + 60, y + 20), (x + 60, y + 24), (x + 20, y + 25)]))
                x += 72
            elif k < 0.85:
                wedges = np.maximum(wedges, lp.poly([(x, y), (x + 28, y), (x + 14, y + 22)]))
                wedges = np.maximum(wedges, lp.poly([(x + 11, y + 18), (x + 17, y + 18), (x + 16, y + 56), (x + 12, y + 56)]))
                x += 42
            else:
                wedges = np.maximum(wedges, lp.poly([(x, y + 20), (x + 30, y + 6), (x + 30, y + 34)]))
                x += 44
            if rng.random() < 0.12:
                x += 40
    lp.solid(wedges * tb, ink=BLACK)
    press(lp, 'wedges')
    # the boat on the waves under the tablet: red hull, black house, black wave rules
    hull = lp.poly([(330, 1900), (1110, 1900), (1010, 2030), (430, 2030)])
    house = lp.poly([(520, 1790), (920, 1790), (920, 1900), (520, 1900)])
    roof = lp.poly([(490, 1795), (720, 1730), (950, 1795)])
    lp.solid(hull, ink=RED)
    lp.solid(np.maximum(house, roof), ink=BLACK)
    for k in range(3):
        y = 2060 + k * 44
        pts = [(x, y + 14 * np.sin(x / 55.0 + k)) for x in np.linspace(160, W - 160, 90)]
        band = np.zeros((H, W), np.float32)
        for (ax, ay), (bx, by) in zip(pts[:-1], pts[1:]):
            band = np.maximum(band, lp.poly([(ax, ay - 5), (bx, by - 5), (bx, by + 5), (ax, ay + 5)]))
        lp.solid(band, ink=BLACK)
    # a bird above the boat (dove), simple V
    for (bx, by) in ((1120, 1820),):
        lp.solid(np.maximum(lp.poly([(bx - 70, by - 30), (bx, by + 10), (bx - 10, by + 24)]),
                            lp.poly([(bx + 70, by - 34), (bx, by + 10), (bx + 10, by + 24)])), ink=BLACK)
    press(lp, 'boat')
    lp.type_line('1872', 420, W - 420, 2340, 150, face='clarendon', ink=RED, shade=(9, 7, BLACK, 4))
    lp.type_line('READ IN LONDON  ·  TABLET XI', 300, W - 300, 2450, 48, face='gothic', ink=BLACK)
    press(lp, 'type')
    lp.fold('h', 1280, depth=0.4); lp.tone_edges(); lp.foxing(n=60); lp.tack(110, 110); lp.tack(W - 110, 110)
    lp.stage('aged')
    lp.save(str(out / 'poster.png'), stages_dir=str(out / 'poster'))


def library(c):
    c.write(['NINEVEH'], 820, 880, size=72, mirror=False, ink=1.0)
    c.write(['TIGRIS'], 110, 1560, size=56, mirror=False, ink=0.8)
    for r in range(3):
        for k in range(5):
            x, y = 640 + k * 110, 1120 + r * 120
            c.contour([(x, y), (x + 80, y), (x + 80, y + 95), (x, y + 95)], width=2.4, closed=True)
            for j in range(3):
                c.quill([(x + 12, y + 22 + j * 24), (x + 68, y + 22 + j * 24)], width=1.6)


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_poster(out)
    return kit.chart(out, 'chart', 'NINEVEH', 'on the Tigris · today northern Iraq (sketch, not to scale)', seed=4201,
                     land='right', coast_x=420, amp=120,
                     places=[('Mosul (today)', 820, 1700), ('Babylon (far south)', 700, 2200)],
                     find=(760, 980, 'royal library'), extra=library)


PH = 2560
A = ['poster/%s.png' % n for n in ('00_paper', '01_head', '02_tablet', '03_wedges', '04_boat', '05_type', '06_aged')] + ['poster.png']
B = ['chart/%s.png' % n for n in ('00_sheet', '01_title', '02_coast', '03_land', '04_sea', '05_places', '06_find')] + ['chart.png']

EPISODE = dict(
    chapter="The Flood Tablet",
    title="Everyone Said Noah's Flood Was Unique. Then a Tablet Was Read. #shorts",
    description=("For centuries, the flood story of Noah was thought to be one of a kind. Then, in 1872, George Smith "
                 "of the British Museum was working through clay tablets dug up at Nineveh, in today's northern Iraq. "
                 "On one he read of a great flood, a man told by a god to build a huge boat, and birds sent out to "
                 "find dry land. It was Tablet XI of the Epic of Gilgamesh, copied for the library of the Assyrian "
                 "king Ashurbanipal more than 2,600 years ago. An even older Mesopotamian flood story, Atrahasis, "
                 "survives on tablets about 3,700 years old.\n\n"
                 "Proven: a much older flood story existed.\n"
                 "Debated: whether a real flood inspired it.\n\n"
                 "Sources: British Museum, National Geographic, Biblical Archaeology Society, Linda Hall Library, "
                 "World History Encyclopedia.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 16 Dec 2026.\n"
                 "(Legend proven)"),
    tags=['gilgamesh', 'epic of gilgamesh', 'flood tablet', 'noah', 'great flood', 'george smith', 'nineveh',
          'british museum', 'atrahasis', 'cuneiform', 'mesopotamia', 'archaeology', 'legend', 'history shorts'],
    voice='bm_george',
    punch=0.08,
    say={'Nineveh': 'Ninnevah', 'Atrahasis': 'Atra-hasis'},
    lines=["A flood story older than Noah's.",
           "In eighteen seventy-two, George Smith at the British Museum was sorting clay tablets from Nineveh, in today's Iraq.",
           "On one, he read of a great flood, a man told to build a huge boat, and birds sent out to find dry land.",
           "It was the Epic of Gilgamesh, copied for an Assyrian king over twenty-six hundred years ago. An older version, Atrahasis, is about thirty-seven hundred years old.",
           "Proven: a much older flood story existed. Debated: whether a real flood inspired it."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    display=[(1, 'eighteen', '1872,'), (1, 'seventy-two,', ''), (3, 'twenty-six', '2,600'), (3, 'thirty-seven', '3,700'),
             (3, 'hundred', '')],
    plates=[dict(stages=A, show=[(0, 4), ('L1:george', 5), ('L2:boat', 6)]),
            dict(stages=B, show=[(0, 5), ('L1:clay', 6)])],
    camera=[(0, 720, 1300, 1900), ('L0.end', 720, 1250, 2100),
            ('L1-0.1', 720, PH + 1200, 2300), ('L1:george', 780, PH + 1200, 1700), ('L1:clay', 780, PH + 1150, 1450),
            ('L1.end', 780, PH + 1100, 1300),
            ('L2-0.1', 720, 1150, 1500), ('L2:flood', 720, 1250, 1700), ('L2:boat', 720, 1850, 1300),
            ('L2:birds', 860, 1850, 1200), ('L2.end', 720, 1800, 1500),
            ('L3-0.1', 720, 1280, 2560), ('L3:copied', 720, 1150, 1800), ('L3:older', 720, 1300, 2200),
            ('L3.end', 720, 1280, 2560),
            ('L4-0.1', 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L0.end', text='ONLY ONE?', font='AlfaSlabOne-400', size=110, paper=(24, 20, 18),
                ink=(214, 120, 64), tape=False, x=540, y=150, rot=-2),
           dict(at='L3:older', until='L4-0.1', text='3,700 YEARS', font='AlfaSlabOne-400', size=66,
                paper=(252, 250, 246), ink=(150, 34, 26), x=800, y=420, rot=4)],
    stamps=[dict(at='L4:proven', text='PROVEN', size=84, color=(30, 70, 52), x=300, y=1230, rot=-5),
            dict(at='L4:debated', text='DEBATED', size=84, color=(160, 32, 24), x=780, y=1350, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
