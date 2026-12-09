"""PlotMelt #027 — My late uncle's compass points at our house, not north (original fiction, OBJECT MYSTERY exploit).
Plate 1: a big brass compass in the girl's hands on a country road, needle pointing away from the N; stage: a tiny
         house far away on the hill with a dotted path.
Plate 2: the hallway at home, the needle pointing straight down at a floorboard; stage: the board lifted, a tin inside.
Plate 3: the open tin: a photo of her and her uncle fishing + a note; she hugs the compass, warm light.
Hand-inked cartoon (claude-drawing-skill: cartoon). No real brands or known characters. Warm, no ghosts."""
from pathlib import Path
import math
import numpy as np
from cartoon import Cartoon

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
SKY, GRASS, GRASS_D = '#f6c27a', '#8cc46a', '#6a9e4c'
BRASS, BRASS_D = '#e2b04a', '#b8862a'
FACEC = '#fff6dc'
SKIN, SKIN_D = '#f2c49a', '#d9a477'
TOP, TOP_D = '#e0604a', '#b8443a'
HAIR = '#3a2418'
WALL, FLOOR, FLOOR_D = '#5a7fa8', '#b07a4a', '#8a5a30'
TIN, TIN_D = '#7fb3c8', '#5a8ea4'
PAPER = '#fffaf0'


def girl(c, x, y, mood='wow', s=1.0):
    c.shape(np.array([(x - 175 * s, y - 60 * s), (x - 150 * s, y - 190 * s), (x, y - 235 * s), (x + 150 * s, y - 190 * s),
                      (x + 175 * s, y - 60 * s), (x + 190 * s, y + 300 * s), (x - 190 * s, y + 300 * s)], np.float32), HAIR)
    c.shape(R(x - 150 * s, y + 190 * s, x + 150 * s, y + 900 * s, 60), TOP, shade=(TOP_D, 8, 8))
    c.shape(E(x, y, 140 * s, 150 * s), SKIN, shade=(SKIN_D, 8, 8))
    c.shape(np.array([(x - 140 * s, y - 50 * s), (x - 100 * s, y - 165 * s), (x, y - 190 * s), (x + 100 * s, y - 165 * s),
                      (x + 140 * s, y - 50 * s), (x + 40 * s, y - 120 * s), (x - 60 * s, y - 115 * s)], np.float32), HAIR)
    c.face(x, y + 20 * s, 180 * s, mood)


def compass(c, x, y, r, needle_deg):
    """brass compass; needle_deg = direction the red tip points (0 = up/N, 90 = right, 180 = down)"""
    c.shape(E(x, y - r - 40, 50, 40), BRASS, shade=(BRASS_D, 5, 5), width=7)                 # ring on top
    c.shape(E(x, y, r, r), BRASS, shade=(BRASS_D, 12, 12), width=9)
    c.shape(E(x, y, r * 0.84, r * 0.84), FACEC, width=7)
    for k in range(16):
        a = math.radians(k * 22.5); l = 0.12 if k % 4 == 0 else 0.06
        c.line([(x + r * 0.8 * math.sin(a), y - r * 0.8 * math.cos(a)),
                (x + r * (0.8 - l) * math.sin(a), y - r * (0.8 - l) * math.cos(a))], 6, taper=(0, 0))
    c.note('N', x, y - r * 0.55, int(r * 0.26), anchor='m', colour='#2a2a2a')
    a = math.radians(needle_deg)
    tip = (x + r * 0.62 * math.sin(a), y - r * 0.62 * math.cos(a))
    tail = (x - r * 0.5 * math.sin(a), y + r * 0.5 * math.cos(a))
    side = (math.cos(a) * r * 0.09, math.sin(a) * r * 0.09)
    c.shape(np.array([tip, (x + side[0], y + side[1]), (x - side[0], y - side[1])], np.float32), '#e0303a', width=5)
    c.shape(np.array([tail, (x + side[0], y + side[1]), (x - side[0], y - side[1])], np.float32), '#4a4a5a', width=5)
    c.shape(E(x, y, r * 0.07, r * 0.07), BRASS_D, width=4)
    c.glint([(x - r * 0.55, y - r * 0.45), (x - r * 0.35, y - r * 0.62)], 10)


def house(c, x, y, s=1.0):
    c.shape(R(x - 90 * s, y - 60 * s, x + 90 * s, y + 80 * s, 6), '#f4e4c4', width=6)
    c.shape(np.array([(x - 115 * s, y - 55 * s), (x, y - 150 * s), (x + 115 * s, y - 55 * s)], np.float32), '#c0443a', width=6)
    c.shape(R(x - 20 * s, y + 10 * s, x + 20 * s, y + 80 * s, 4), '#7a4a24', width=4)


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    # plate 1: not north
    c = Cartoon(W, PH, seed=271, boil=2.0)
    c.paper()
    c.fill(np.array([(0, 0), (W, 0), (W, 1000), (0, 1000)], np.float32), SKY, knock=False)
    c.fill(np.array([(0, 1000), (W, 1000), (W, PH), (0, PH)], np.float32), GRASS, knock=False)
    c.shape(np.array([(0, 1000), (400, 880), (900, 950), (1440, 860), (1440, 1100), (0, 1100)], np.float32), GRASS_D, width=6)
    girl(c, 1060, 1350, 'wow', 0.9)
    compass(c, 600, 1750, 380, 322)
    c.arm((1000, 1700), (880, 1800), bend=0.2, width=8, hand=34, glove=SKIN)
    c.stage('compass')
    house(c, 230, 800, 1.2)
    for k in range(6):                                           # dotted path from the needle to the house
        t = k / 5
        c.dot(400 - t * 150, 1330 - t * 330, 16)
    c.stage('house')
    c.save(str(out / 'road.png'), stages_dir=str(out / 'road'))

    # plate 2: the hallway floorboard
    f = Cartoon(W, PH, seed=272, boil=2.0)
    f.paper()
    f.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), WALL, knock=False)
    f.fill(np.array([(0, 1700), (W, 1700), (W, PH), (0, PH)], np.float32), FLOOR, knock=False)
    for yy in (1850, 2050, 2280):
        f.line([(0, yy), (W, yy)], 5, taper=(0, 0))
    f.shape(R(160, 400, 520, 900, 12), '#f4e4c4', width=7)            # picture frame on the wall
    f.shape(E(340, 650, 110, 140), '#9fd3f0', width=5)
    girl(f, 1080, 950, 'wow', 0.85)
    compass(f, 700, 1350, 250, 180)
    f.arm((1000, 1300), (900, 1340), bend=0.2, width=8, hand=30, glove=SKIN)
    f.shape(R(420, 1880, 980, 2030, 6), FLOOR_D, width=7)            # the loose board
    f.arrow([(700, 1640), (700, 1840)], width=9, head=40)
    f.stage('board')
    f.shape(R(420, 1880, 980, 2030, 6), '#2a1a10', width=7)           # board lifted: dark gap + tin
    f.shape(R(470, 1900, 930, 2010, 20), TIN, shade=(TIN_D, 6, 6), width=7)
    f.shape(R(1000, 1760, 1400, 1880, 6), FLOOR_D, width=7)            # the board, set aside
    f.sparkle(960, 1880, 26, '#fff3a6')
    f.stage('tin')
    f.save(str(out / 'hall.png'), stages_dir=str(out / 'hall'))

    # plate 3: the tin
    g = Cartoon(W, PH, seed=273, boil=2.0)
    g.paper()
    g.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), WALL, knock=False)
    g.fill(np.array([(0, 1900), (W, 1900), (W, PH), (0, PH)], np.float32), FLOOR, knock=False)
    girl(g, 1090, 900, 'happy', 0.85)
    g.shape(R(160, 1500, 1000, 2250, 40), TIN, shade=(TIN_D, 10, 10), width=9)          # open tin
    g.shape(R(220, 1220, 640, 1700, 10), PAPER, width=7, kind=('flat', 'ink'))          # the photo
    g.shape(R(250, 1250, 610, 1580, 6), '#9fd3f0', width=5)
    g.fill(np.array([(250, 1480), (610, 1480), (610, 1580), (250, 1580)], np.float32), '#4a8ee0', knock=False)
    for px, ps in ((360, 1.0), (500, 0.75)):                                             # uncle + kid with rods
        g.shape(E(px, 1380, 34 * ps, 34 * ps), SKIN, width=4)
        g.line([(px, 1414), (px, 1480)], 7, taper=(0, 0))
        g.line([(px + 10, 1440), (px + 90 * ps, 1300)], 4, taper=(0, 0))
    g.shape(R(660, 1300, 1080, 1620, 10), PAPER, width=7)                                # the note
    g.note('You always', 870, 1400, 56, anchor='m', colour='#2a3a8c')
    g.note('find your', 870, 1480, 56, anchor='m', colour='#2a3a8c')
    g.note('way back.', 870, 1560, 56, anchor='m', colour='#2a3a8c')
    compass(g, 1220, 2050, 150, 225)
    g.burst(1240, 470, 70, 60, '#f39ab5', spikes=10, depth=0.2)
    g.stage('warm')
    g.save(str(out / 'tin.png'), stages_dir=str(out / 'tin'))


EPISODE = dict(
    chapter='Not North',
    title="My Late Uncle's Compass Points at Our House. Not North. #shorts",
    description="My uncle left me his old compass. It never points north – it points at our house, even three towns "
                "away. So I followed it home…\n\nAn original animated story, drawn with code. Narration is synthetic.",
    tags=['animated story', 'wholesome story', 'uncle', 'old compass', 'plot twist', 'cartoon', 'short story', 'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["My late uncle's compass never points north.",
           "It points at our house. Even from three towns away.",
           "So I followed it home, room by room.",
           "It stopped over one loose floorboard in the hall.",
           "Under it was a tin, with my name on the lid.",
           "Inside, a photo of us fishing, and a note: you always find your way back."],
    gaps=[0.15, 0.35, 0.4, 0.35, 0.35, 0.45],
    plates=[dict(stages=['road/00_compass.png', 'road/01_house.png'], show=[(0, 0), ('L1', 1)]),
            dict(stages=['hall/00_board.png', 'hall/01_tin.png'], show=[(0, 0), ('L4', 1)]),
            dict(stages=['tin/00_warm.png'])],
    camera=[(0, 760, 1500, 1900), ('L0.end', 760, 1450, 2100), ('L1', 820, 1300, 2300), ('L1.end', 760, 1300, 2560),
            ('L2', 720, PH + 1300, 2300), ('L3', 720, PH + 1500, 2000), ('L3.end', 720, PH + 1450, 2100),
            ('L4', 720, PH + 1650, 1700), ('L4.end', 720, PH + 1550, 2000),
            ('L5', 640, 2 * PH + 1450, 1900), ('L5:note', 760, 2 * PH + 1400, 1700), ('END', 720, 2 * PH + 1350, 2300)],
    cards=[dict(at=0, until='L1-0.1', text="NOT NORTH", font='AlfaSlabOne-400', size=120,
                paper=(255, 255, 255), ink=(20, 20, 20), x=540, y=330, rot=-3)],
    caption=dict(y=0.88),
    stamps=[],
    music=dict(sections=[(0, 'L2', ['Am9', 'Fmaj7'], dict(bright=(0.25, 0.35), ticks=True)),
                         ('L2', 'L4', ['Dm9', 'Esus'], dict(bright=(0.35, 0.55), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.35), gain=(1, 0.0), plucks=0.6))],
               events=[('L4', 'impact', dict(level=0.4))]),
)
