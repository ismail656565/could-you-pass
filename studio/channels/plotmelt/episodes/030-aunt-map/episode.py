"""PlotMelt #030 — My late aunt's treasure map has an X on our backyard (original fiction, OBJECT MYSTERY exploit).
Plate 1: a hand-drawn kid's treasure map held up close, a big red X on a house + apple tree; the girl peeks over it;
         stage: a dotted trail from the house to the X.
Plate 2: the backyard apple tree, the girl digging with a shovel; stage: the hole shows a rusty tin + sparkle.
Plate 3: the open tin: marbles, a friendship bracelet and the note; she smiles, warm light.
Hand-inked cartoon (claude-drawing-skill: cartoon). No real brands or known characters. Warm twist, no ghosts."""
from pathlib import Path
import numpy as np
from cartoon import Cartoon

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
SKY, GRASS, GRASS_D = '#9fd3f0', '#8cc46a', '#6a9e4c'
MAP, MAP_D = '#f3dfae', '#d9b87a'
SKIN, SKIN_D = '#f2c49a', '#d9a477'
TOP, TOP_D = '#4a8ee0', '#3a6eb8'
HAIR = '#7a3a1c'
TRUNK, LEAF, LEAF_D = '#8a5a30', '#5aa84a', '#3f8236'
DIRT, DIRT_D = '#9a6a3a', '#6a4424'
TIN, TIN_D = '#c07a4a', '#8a5030'
PAPER = '#fffaf0'
RED = '#e0303a'


def girl(c, x, y, mood='wow', s=1.0):
    c.shape(np.array([(x - 175 * s, y - 60 * s), (x - 150 * s, y - 190 * s), (x, y - 235 * s), (x + 150 * s, y - 190 * s),
                      (x + 175 * s, y - 60 * s), (x + 190 * s, y + 260 * s), (x - 190 * s, y + 260 * s)], np.float32), HAIR)
    c.shape(R(x - 150 * s, y + 190 * s, x + 150 * s, y + 900 * s, 60), TOP, shade=(TOP_D, 8, 8))
    c.shape(E(x, y, 140 * s, 150 * s), SKIN, shade=(SKIN_D, 8, 8))
    c.shape(np.array([(x - 140 * s, y - 50 * s), (x - 100 * s, y - 165 * s), (x, y - 190 * s), (x + 100 * s, y - 165 * s),
                      (x + 140 * s, y - 50 * s), (x + 40 * s, y - 120 * s), (x - 60 * s, y - 115 * s)], np.float32), HAIR)
    c.face(x, y + 20 * s, 180 * s, mood)


def bar(c, p0, p1, w, col):
    d = np.array(p1, np.float32) - np.array(p0, np.float32); n = np.array([-d[1], d[0]]) / (np.hypot(*d) + 1e-6) * w / 2
    c.shape(np.array([p0 + n, p1 + n, p1 - n, p0 - n], np.float32), col, width=5)


def tree(c, x, y, s=1.0):
    c.shape(R(x - 70 * s, y - 300 * s, x + 70 * s, y + 300 * s, 20), TRUNK, width=8)
    for dx, dy, r in ((-220, -480, 260), (200, -500, 270), (0, -720, 300), (-60, -420, 240)):
        c.shape(E(x + dx * s, y + dy * s, r * s, r * 0.85 * s), LEAF, shade=(LEAF_D, 10, 10), width=8)
    for dx, dy in ((-260, -420), (150, -640), (240, -420), (-80, -760), (40, -480)):
        c.shape(E(x + dx * s, y + dy * s, 34 * s, 34 * s), RED, width=5)


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    # plate 1: the map, close up
    c = Cartoon(W, PH, seed=301, boil=2.0)
    c.paper()
    c.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), '#e8c890', knock=False)
    girl(c, 720, 640, 'wow', 1.0)
    c.shape(np.array([(90, 1050), (1350, 990), (1380, 2300), (60, 2360)], np.float32), MAP, shade=(MAP_D, 14, 14), width=10)
    c.arm((260, 1500), (120, 1400), bend=0.2, width=8, hand=40, glove=SKIN)
    c.arm((1180, 1500), (1320, 1400), bend=0.2, width=8, hand=40, glove=SKIN)
    # kid drawing on the map: house, apple tree, river
    c.shape(R(250, 1700, 520, 1950, 6), PAPER, width=7)
    c.shape(np.array([(220, 1710), (385, 1560), (550, 1710)], np.float32), '#c0443a', width=7)
    c.shape(R(350, 1830, 420, 1950, 4), TRUNK, width=5)
    c.shape(R(960, 1500, 1010, 1700, 6), TRUNK, width=6)
    c.shape(E(985, 1440, 150, 120), LEAF, width=7)
    for dx, dy in ((-60, -20), (50, 10), (0, -70)):
        c.shape(E(985 + dx, 1440 + dy, 20, 20), RED, width=4)
    for a, b in (((150, 2200), (500, 2120)), ((500, 2120), (900, 2220)), ((900, 2220), (1300, 2140))):
        bar(c, np.array(a, np.float32), np.array(b, np.float32), 30, '#4a8ee0')
    bar(c, np.array((880, 1680), np.float32), np.array((1090, 1890), np.float32), 44, RED)
    bar(c, np.array((1090, 1680), np.float32), np.array((880, 1890), np.float32), 44, RED)
    c.note('age 9', 1180, 1160, 64, anchor='m', colour='#2a3a8c')
    c.stage('map')
    for k in range(7):                                           # dotted trail from the house to the X
        t = k / 6
        c.dot(560 + t * 300, 1820 - t * 40 + 60 * np.sin(t * 3.1), 14)
    c.stage('trail')
    c.save(str(out / 'map.png'), stages_dir=str(out / 'map'))

    # plate 2: digging under the apple tree
    f = Cartoon(W, PH, seed=302, boil=2.0)
    f.paper()
    f.fill(np.array([(0, 0), (W, 0), (W, 1500), (0, 1500)], np.float32), SKY, knock=False)
    f.fill(np.array([(0, 1500), (W, 1500), (W, PH), (0, PH)], np.float32), GRASS, knock=False)
    tree(f, 420, 1250, 1.1)
    girl(f, 1050, 1250, 'wow', 0.8)
    bar(f, np.array((760, 2000), np.float32), np.array((980, 1500), np.float32), 34, TRUNK)                  # shovel handle
    f.shape(np.array([(700, 1960), (820, 1960), (800, 2120), (720, 2120)], np.float32), '#a8b0b8', width=7)
    f.arm((980, 1480), (930, 1620), bend=0.2, width=8, hand=30, glove=SKIN)
    f.shape(E(560, 2150, 330, 140), DIRT, shade=(DIRT_D, 8, 8), width=8)                 # the hole
    f.shape(E(1080, 2050, 220, 90), DIRT_D, width=6)                                     # dirt pile
    f.stage('dig')
    f.shape(R(400, 2080, 720, 2210, 18), TIN, shade=(TIN_D, 8, 8), width=8)             # rusty tin in the hole
    for dx in (450, 560, 660):
        f.dot(dx, 2120, 10)
    f.sparkle(740, 2060, 40, '#fff3a6')
    f.sparkle(380, 2040, 28, '#fff3a6')
    f.stage('tin')
    f.save(str(out / 'yard.png'), stages_dir=str(out / 'yard'))

    # plate 3: the open tin + the note
    g = Cartoon(W, PH, seed=303, boil=2.0)
    g.paper()
    g.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), GRASS, knock=False)
    girl(g, 1060, 820, 'happy', 0.85)
    g.shape(R(140, 1700, 1000, 2350, 40), TIN, shade=(TIN_D, 10, 10), width=9)           # open tin
    for (mx, my, col) in ((300, 1950, '#4a8ee0'), (420, 2050, '#e0603a'), (560, 1980, '#f6c22a'), (380, 2180, '#5aa84a')):
        g.shape(E(mx, my, 48, 48), col, width=5)
        g.glint([(mx - 18, my - 18), (mx - 6, my - 26)], 6)
    g.shape(E(770, 2150, 110, 80), '#f39ab5', width=6)
    g.shape(E(770, 2150, 80, 52), TIN, width=5)
    g.shape(R(160, 1080, 1100, 1640, 12), PAPER, width=8)                                 # the note
    g.note('Whoever finds this:', 630, 1200, 64, anchor='m', colour='#2a3a8c')
    g.note("it's you,", 630, 1340, 92, anchor='m', colour='#2a3a8c')
    g.note("isn't it?", 630, 1480, 92, anchor='m', colour='#2a3a8c')
    g.burst(1260, 400, 70, 60, '#f39ab5', spikes=10, depth=0.2)
    g.stage('warm')
    g.save(str(out / 'note.png'), stages_dir=str(out / 'note'))


EPISODE = dict(
    chapter='Our Yard',
    title="My Late Aunt's Map Has an X on Our Backyard. So I Dug. #shorts",
    description="My aunt left me a treasure map she drew when she was nine. The X is right under our apple tree. "
                "So I grabbed a shovel…\n\nAn original animated story, drawn with code. Narration is synthetic.",
    tags=['animated story', 'wholesome story', 'treasure map', 'time capsule', 'plot twist', 'cartoon', 'short story', 'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["My late aunt's treasure map has an X on our backyard.",
           "She drew it when she was nine. The X is under our apple tree.",
           "So I grabbed a shovel and dug for an hour.",
           "Two feet down, the shovel hit something metal.",
           "A rusty tin, full of her old marbles, and a note in her handwriting.",
           "The note said: whoever finds this, it is you. Isn't it?"],
    gaps=[0.15, 0.4, 0.45, 0.4, 0.4, 0.5],
    plates=[dict(stages=['map/00_map.png', 'map/01_trail.png'], show=[(0, 0), ('L1', 1)]),
            dict(stages=['yard/00_dig.png', 'yard/01_tin.png'], show=[(0, 0), ('L3:metal', 1)]),
            dict(stages=['note/00_warm.png'])],
    camera=[(0, 720, 1420, 2200), ('L0.end', 760, 1500, 2000), ('L1', 720, 1550, 2100), ('L1:apple', 900, 1650, 1500),
            ('L2', 720, PH + 1500, 2300), ('L3', 760, PH + 1500, 2000), ('L3.end', 580, PH + 1950, 1200),
            ('L4', 640, 2 * PH + 1700, 1900), ('L5', 640, 2 * PH + 1400, 1700), ('END', 720, 2 * PH + 1300, 2300)],
    cards=[dict(at=0, until='L1-0.1', text="OUR YARD?", font='AlfaSlabOne-400', size=120,
                paper=(255, 255, 255), ink=(20, 20, 20), x=540, y=760, rot=-3)],
    caption=dict(y=0.88),
    stamps=[],
    music=dict(sections=[(0, 'L2', ['Am9', 'Fmaj7'], dict(bright=(0.25, 0.35), ticks=True)),
                         ('L2', 'L4', ['Dm9', 'Esus'], dict(bright=(0.35, 0.55), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.35), gain=(1, 0.0), plucks=0.6))],
               events=[('L3:metal', 'impact', dict(level=0.4))]),
)
