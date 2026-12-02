"""PlotMelt #014 — my dog digs in the same spot every night, so I dug too (original fiction, exploit format).
Plate 1: night garden, my dog nose-deep in a hole, me shocked at the back door; stage: tally marks on the fence.
Plate 2: me with a shovel, a rusty tin box in the hole; stage: box open — old collar, chewed ball, note.
Plate 3: me and my dog playing with the old ball by the hole under the moon.
Hand-inked cartoon (claude-drawing-skill: cartoon). No real brands or known characters. Cosy, no bones/graves."""
from pathlib import Path
import numpy as np
from cartoon import Cartoon

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
SKY, SKY_D = '#3b4f8f', '#2e3f75'
GRASS, GRASS_D = '#6fbf5a', '#4f9a3f'
DIRT, DIRT_D = '#8a5a35', '#6a4226'
DOG, DOG_D, DOG_W = '#e8b06a', '#c48a45', '#fff1d6'
FENCE, FENCE_D = '#f2e2c4', '#d4c09c'
SKIN, SKIN_D = '#f2c49a', '#d9a477'
SHIRT, SHIRT_D = '#f0c33c', '#cfa024'
TIN, TIN_D = '#9aa6b2', '#6f7b88'
BALL = '#e0485a'
MOON = '#fff3a6'


def garden(c, fence=True):
    c.paper()
    c.fill(np.array([(0, 0), (W, 0), (W, 1100), (0, 1100)], np.float32), SKY, knock=False)
    c.shape(E(1180, 260, 120, 120), MOON, width=7)
    for (x, y) in ((200, 200), (520, 120), (760, 300), (950, 150)):
        c.sparkle(x, y, 18, MOON)
    if fence:
        for x in range(0, W + 1, 160):
            c.shape(np.array([(x + 10, 1150), (x + 10, 700), (x + 75, 640), (x + 140, 700), (x + 140, 1150)], np.float32),
                    FENCE, shade=(FENCE_D, 5, 5), width=6)
    c.fill(np.array([(0, 1100), (W, 1100), (W, PH), (0, PH)], np.float32), GRASS, knock=False)


def dog(c, x, y, s=1.0, mood='happy', digging=False):
    """(x, y) = centre of the head"""
    if digging:   # rear end up, head down into the hole at (x, y)
        c.shape(E(x + 260 * s, y - 150 * s, 250 * s, 170 * s, rot=-25), DOG, shade=(DOG_D, 10, 10), width=9)
        c.shape(np.array([(x + 330 * s, y - 290 * s), (x + 300 * s, y - 470 * s), (x + 350 * s, y - 480 * s),
                          (x + 380 * s, y - 290 * s)], np.float32), DOG, width=8)                        # wagging tail
        c.speed_lines((x + 230 * s, y - 520 * s), (x + 420 * s, y - 520 * s), angle=90, n=3)
        for dx in (150, 380):
            c.shape(R(x + dx * s, y - 40 * s, x + (dx + 70) * s, y + 150 * s, 30), DOG, shade=(DOG_D, 4, 4), width=7)
        c.shape(E(x + 40 * s, y + 20 * s, 120 * s, 100 * s), DOG, shade=(DOG_D, 6, 6), width=8)
        c.shape(E(x - 60 * s, y - 40 * s, 60 * s, 110 * s, rot=30), DOG_D, width=7)                     # floppy ear
        return
    c.shape(E(x + 40 * s, y + 280 * s, 220 * s, 200 * s), DOG, shade=(DOG_D, 10, 10), width=9)
    c.shape(E(x + 20 * s, y + 320 * s, 100 * s, 120 * s), DOG_W)
    for a in (-1, 1):
        c.shape(E(x + a * 90 * s + 30 * s, y + 470 * s, 70 * s, 40 * s), DOG_W, width=7)
    c.shape(E(x, y, 170 * s, 150 * s), DOG, shade=(DOG_D, 8, 8), width=9)
    for a in (-1, 1):
        c.shape(E(x + a * 165 * s, y + 20 * s, 55 * s, 120 * s, rot=-a * 15), DOG_D, width=7)
    c.shape(E(x, y + 60 * s, 30 * s, 22 * s), '#2a2a2a')
    c.face(x, y + 5 * s, 170 * s, mood, blush=True)


def me(c, x, y, mood='wow', s=1.0):
    c.shape(R(x - 150 * s, y + 150 * s, x + 150 * s, y + 900 * s, 60), SHIRT, shade=(SHIRT_D, 8, 8))
    c.shape(E(x, y, 140 * s, 150 * s), SKIN, shade=(SKIN_D, 8, 8))
    c.shape(np.array([(x - 140 * s, y - 40 * s), (x - 110 * s, y - 160 * s), (x - 10 * s, y - 200 * s),
                      (x + 100 * s, y - 170 * s), (x + 145 * s, y - 40 * s), (x + 60 * s, y - 120 * s),
                      (x - 40 * s, y - 110 * s)], np.float32), '#3b2a20')
    c.face(x, y + 20 * s, 180 * s, mood)


def hole(c, x, y, rx=260, ry=110):
    c.shape(E(x, y - 20, rx + 120, ry + 60), DIRT, shade=(DIRT_D, 6, 6), width=7)           # dirt pile ring
    c.shape(E(x, y, rx, ry), '#3a2414', width=8)


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    # plate 1: the digging
    c = Cartoon(W, PH, seed=141, boil=2.0)
    garden(c)
    c.shape(R(1000, 900, 1440, 1900, 20), '#c46a3c', shade=('#9c4f2a', 6, 6))              # house wall + door
    c.shape(R(1080, 1000, 1400, 1900, 16), MOON, width=8)
    hole(c, 420, 1900)
    dog(c, 360, 1840, 1.25, digging=True)
    me(c, 1240, 1250, 'wow', 0.9)
    c.crumbs(250, 1700, n=12, spread=(220, 120), size=(10, 22), colour=DIRT)
    c.stage('dig')
    for k in range(6):
        x0 = 120 + k * 150
        for j in range(4):
            c.line([(x0 + j * 24, 820), (x0 + j * 24, 950)], 7, taper=(2, 4), kind='ink')
        c.line([(x0 - 12, 930), (x0 + 90, 840)], 7, taper=(2, 4), kind='ink')
    c.stage('tally')
    c.save(str(out / 'yard.png'), stages_dir=str(out / 'yard'))

    # plate 2: the tin box
    f = Cartoon(W, PH, seed=142, boil=2.0)
    garden(f, fence=False)
    f.fill(np.array([(0, 1300), (W, 1300), (W, PH), (0, PH)], np.float32), DIRT, knock=False)
    f.shape(E(720, 1850, 640, 420), '#4a2e18', width=9)
    f.shape(R(380, 1600, 1060, 2050, 30), TIN, shade=(TIN_D, 10, 10), width=9)              # closed tin
    f.shape(R(350, 1560, 1090, 1680, 26), TIN_D, width=8)
    for (x, y) in ((470, 1760), (900, 1900), (640, 1980)):
        f.shape(E(x, y, 40, 26), '#b5652e')                                              # rust spots
    me(f, 1150, 650, 'wow', 0.85)
    f.shape(np.array([(830, 600), (860, 590), (640, 1500), (610, 1500)], np.float32), '#8a5a35', width=6)  # shovel
    f.shape(R(560, 1450, 700, 1560, 20), '#b8c2cc', width=6)
    f.stage('box')
    f.shape(R(380, 1600, 1060, 2050, 30), '#d6dde4', shade=(TIN_D, 10, 10), width=9)        # open tin
    f.shape(np.array([(380, 1600), (1060, 1600), (1120, 1250), (440, 1250)], np.float32), TIN, width=8)  # lid up
    f.line(list(E(560, 1820, 130, 90)), 26, taper=(0, 0))                                      # collar
    f.line(list(E(560, 1820, 130, 90)), 14, taper=(0, 0), kind='ink')
    f.shape(E(560, 1910, 26, 26), MOON, width=5)
    f.shape(E(880, 1830, 110, 110), BALL, shade=('#b8323f', 8, 8), width=8)                 # chewed ball
    f.line([(800, 1780), (830, 1810)], 5); f.line([(930, 1880), (960, 1850)], 5)
    f.shape(R(620, 1330, 980, 1560, 10), '#fff8e6', width=6, kind=('flat', 'ink'))            # note on the lid
    f.note('Please play', 800, 1420, 52, anchor='m', colour='#2a3a8c')
    f.note('with the next one', 800, 1500, 40, anchor='m', colour='#2a3a8c')
    f.stage('open')
    f.save(str(out / 'tin.png'), stages_dir=str(out / 'tin'))

    # plate 3: playing
    g = Cartoon(W, PH, seed=143, boil=2.0)
    garden(g)
    hole(g, 300, 2250, 200, 80)
    me(g, 1050, 1250, 'happy', 1.0)
    g.arm((930, 1550), (700, 1300), bend=0.2, width=7, hand=34)
    g.shape(E(640, 1000, 80, 80), BALL, shade=('#b8323f', 6, 6), width=8)
    g.speed_lines((560, 1080), (720, 1080), angle=135, n=4)
    dog(g, 430, 1600, 1.15, 'happy')
    g.line(list(E(470, 1790, 120, 40)), 18, taper=(0, 0))                                    # old collar on the dog
    g.stage('play')
    g.save(str(out / 'play.png'), stages_dir=str(out / 'play'))


A = ['yard/00_dig.png', 'yard/01_tally.png']
B = ['tin/00_box.png', 'tin/01_open.png']
C = ['play/00_play.png']

EPISODE = dict(
    chapter='The Hole',
    title='My Dog Digs in the Same Spot Every Night. Tonight I Dug Too. #shorts',
    description="Every night, my dog digs in the exact same spot in the garden. Thirty nights. He never buries "
                "anything. So tonight I grabbed a shovel…\n\nAn original animated story, drawn with code. "
                "Narration is synthetic.",
    tags=['animated story', 'funny story', 'dog', 'plot twist', 'cartoon', 'short story', 'wholesome', 'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["Every night, my dog digs in the exact same spot.",
           "Thirty nights. Same hole. He never buries anything.",
           "So tonight, I grabbed a shovel and dug too.",
           "Two feet down, I hit a rusty tin box.",
           "Inside: an old collar, a chewed ball, and a note. Please play with the next one.",
           "So now we play. Every night. Same spot."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.35, 0.4],
    display=[(1, 'thirty', '30')],
    plates=[dict(stages=A, show=[(0, 0), ('L1', 1)]),
            dict(stages=B, show=[(0, 0), ('L4', 1)]),
            dict(stages=C)],
    camera=[(0, 780, 1480, 2100), ('L0.end', 760, 1450, 2250), ('L1', 640, 1250, 2000), ('L1.end', 720, 1300, 2450),
            ('L2-0.1', 720, 1300, 2450), ('L2+0.3', 760, PH + 1100, 2200), ('L3', 720, PH + 1550, 2000),
            ('L4', 720, PH + 1650, 1700), ('L4.end', 720, PH + 1600, 1900),
            ('L5', 720, 2 * PH + 1380, 2300), ('END', 720, 2 * PH + 1300, 2500)],
    cards=[dict(at=0, until='L1-0.1', text="SAME SPOT.", font='AlfaSlabOne-400', size=90,
                paper=(255, 255, 255), ink=(20, 20, 20), x=540, y=200, rot=-2)],
    caption=dict(y=0.88),
    stamps=[],
    music=dict(sections=[(0, 'L2', ['Am9', 'Fmaj7'], dict(bright=(0.25, 0.35), ticks=True)),
                         ('L2', 'L4', ['Dm9', 'Esus'], dict(bright=(0.35, 0.55), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.35), gain=(1, 0.0), plucks=0.6))],
               events=[('L3:rusty', 'impact', dict(level=0.4))]),
)
