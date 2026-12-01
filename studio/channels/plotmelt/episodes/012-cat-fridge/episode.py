"""PlotMelt #012 — the cat that waits at the fridge every night (original fiction, exploit format).
Plate 1: night kitchen, big fridge, my cat sitting in front of it, me shocked in the doorway; stages: clock at 3:00,
fridge glowing at the seams. Plate 2: the freezer door open, a tiny snowman climbing out with a deck of cards.
Plate 3: cat and snowman playing cards on a cardboard box; then the cat with a pile of ice-cube winnings.
Hand-inked cartoon (claude-drawing-skill: cartoon). No real brands or known characters."""
from pathlib import Path
import numpy as np
from cartoon import Cartoon

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
WALL, WALL_D, FLOOR, FLOOR_D = '#b9d3f0', '#9bbbe0', '#e8c99a', '#cfae7c'
FRIDGE, FRIDGE_D = '#f4f7fa', '#c9d3dd'
CAT, CAT_D, CAT_W = '#f0a04b', '#cc7d2e', '#fff3e0'
SKIN, SKIN_D = '#f2c49a', '#d9a477'
SHIRT, SHIRT_D = '#7fc28a', '#5ea56a'
GLOW = '#fff3a6'
SNOW, SNOW_D = '#ffffff', '#cfe3f5'
BOX, BOX_D = '#d9a066', '#b47c45'


def kitchen(c):
    c.paper()
    c.fill(np.array([(0, 0), (W, 0), (W, 1950), (0, 1950)], np.float32), WALL, knock=False)
    c.fill(np.array([(0, 1950), (W, 1950), (W, PH), (0, PH)], np.float32), FLOOR, knock=False)
    for y in (2120, 2320, 2520):
        c.line([(0, y), (W, y)], 3, taper=(0, 0))


def fridge(c, x0, x1, y0, y1, glow=False):
    if glow:
        c.fill(np.array([(x1 - 10, y0 + 40), (x1 + 160, y0 - 60), (x1 + 160, y1 + 60), (x1 - 10, y1 - 40)], np.float32),
               GLOW, knock=False)
    c.shape(R(x0, y0, x1, y1, 50), FRIDGE, shade=(FRIDGE_D, 10, 10), width=9)
    split = y0 + (y1 - y0) * 0.33
    c.line([(x0 + 10, split), (x1 - 10, split)], 7, taper=(0, 0))
    for yy in (split - 170, split + 60):
        c.shape(R(x1 - 90, yy, x1 - 55, yy + 150, 16), '#9aa7b4')
    c.glint(E(x0 + 90, y0 + 300, 30, 160, a0=150, a1=230), 6)


def cat(c, x, y, s=1.0, mood='wow', front=True):
    """sitting cat, (x, y) = centre of the head"""
    c.shape(np.array([(x + 140 * s, y + 380 * s), (x + 300 * s, y + 340 * s), (x + 330 * s, y + 200 * s),
                      (x + 360 * s, y + 220 * s), (x + 330 * s, y + 380 * s), (x + 150 * s, y + 430 * s)], np.float32),
            CAT, shade=(CAT_D, 4, 4), width=8)                                            # tail
    c.shape(E(x, y + 260 * s, 190 * s, 210 * s), CAT, shade=(CAT_D, 10, 10), width=9)    # body
    c.shape(E(x, y + 300 * s, 90 * s, 120 * s), CAT_W)                                   # belly
    for a in (-1, 1):
        c.shape(E(x + a * 80 * s, y + 455 * s, 55 * s, 32 * s), CAT_W, width=7)          # paws
        c.shape(np.array([(x + a * 60 * s, y - 120 * s), (x + a * 150 * s, y - 200 * s), (x + a * 145 * s, y - 50 * s)],
                         np.float32), CAT, shade=(CAT_D, 4, 4), width=8)                  # ears
    c.shape(E(x, y, 160 * s, 140 * s), CAT, shade=(CAT_D, 8, 8), width=9)                # head
    for a in (-1, 1):
        for k in (-1, 1):
            c.line([(x + a * 70 * s, y + 40 * s + k * 12 * s), (x + a * 190 * s, y + 30 * s + k * 30 * s)], 4, taper=(2, 6))
    c.face(x, y + 10 * s, 170 * s, mood, blush=True)


def me(c, x, y, mood='wow'):
    c.shape(R(x - 150, y + 150, x + 150, y + 1100, 60), SHIRT, shade=(SHIRT_D, 8, 8))
    c.shape(E(x, y, 140, 150), SKIN, shade=(SKIN_D, 8, 8))
    c.shape(np.array([(x - 140, y - 40), (x - 110, y - 160), (x - 10, y - 200), (x + 100, y - 170), (x + 145, y - 40),
                      (x + 60, y - 120), (x - 40, y - 110)], np.float32), '#3b2a20')
    c.face(x, y + 20, 180, mood)


def snowman(c, x, y, s=1.0, mood='happy', cards=True):
    """(x, y) = centre of the head"""
    c.shape(E(x, y + 230 * s, 150 * s, 140 * s), SNOW, shade=(SNOW_D, 8, 8), width=8)
    c.shape(E(x, y, 110 * s, 100 * s), SNOW, shade=(SNOW_D, 6, 6), width=8)
    c.shape(np.array([(x - 10 * s, y + 20 * s), (x + 90 * s, y + 40 * s), (x - 10 * s, y + 50 * s)], np.float32), '#f08a24')
    c.face(x, y - 10 * s, 120 * s, mood, blush=True)
    c.shape(R(x - 90 * s, y - 130 * s, x + 90 * s, y - 85 * s, 10), '#3a3f6b')           # hat brim
    c.shape(R(x - 60 * s, y - 250 * s, x + 60 * s, y - 100 * s, 12), '#3a3f6b')
    c.shape(R(x - 120 * s, y + 85 * s, x + 120 * s, y + 125 * s, 14), '#e0485a')        # scarf
    for k in range(3):
        c.dot(x, y + 190 * s + k * 55 * s, 10 * s)
    if cards:
        for k in range(3):
            c.shape(R(x + 120 * s + k * 34 * s, y + 140 * s - k * 12 * s, x + 200 * s + k * 34 * s,
                      y + 250 * s - k * 12 * s, 8), '#ffffff', width=5)
        c.note('A', x + 245 * s, y + 210 * s, 50 * s, anchor='m', colour='#d0302a')


def cards_fan(c, x, y, s=1.0):
    for k in range(3):
        c.shape(R(x + k * 40 * s, y - k * 14 * s, x + 90 * s + k * 40 * s, y + 125 * s - k * 14 * s, 8), '#ffffff', width=5)
    c.note('K', x + 135 * s, y + 70 * s, 54 * s, anchor='m', colour='#1d1d1d')


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    # plate 1: the night watch
    c = Cartoon(W, PH, seed=121, boil=2.0)
    kitchen(c)
    c.shape(R(1010, 380, W + 40, 1960, 20), '#7d5a3c', shade=('#5e4229', 6, 6))           # doorway
    c.fill(np.array([(1050, 420), (W, 420), (W, 1950), (1050, 1950)], np.float32), '#33405e', knock=False)
    me(c, 1190, 820, 'wow')
    fridge(c, 90, 760, 380, 1980)
    cat(c, 760, 1530, 1.05, 'wow')
    c.stage('cat')
    c.shape(E(880, 230, 110, 110), '#ffffff', width=8)                                  # wall clock 3:00
    c.line([(880, 230), (880, 150)], 9, taper=(0, 4)); c.line([(880, 230), (945, 230)], 9, taper=(0, 4))
    c.stage('clock')
    fridge(c, 90, 760, 380, 1980, glow=True)
    c.fill(np.array([(30, 330), (820, 330), (820, 380), (30, 380)], np.float32), GLOW, knock=False)
    cat(c, 760, 1530, 1.05, 'happy')
    c.stage('glow')
    c.save(str(out / 'night.png'), stages_dir=str(out / 'night'))

    # plate 2: the freezer opens
    f = Cartoon(W, PH, seed=122, boil=2.0)
    f.paper()
    f.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), WALL, knock=False)
    f.shape(R(60, 300, 1380, 2300, 60), FRIDGE, shade=(FRIDGE_D, 10, 10), width=10)       # freezer box, open
    f.fill(np.array([(150, 400), (1290, 400), (1290, 2200), (150, 2200)], np.float32), '#e6f6ff', knock=False)
    f.shape(R(150, 400, 1290, 2200, 40), '#dff2ff', width=8)
    f.fill(np.array([(150, 400), (1290, 400), (1290, 560), (150, 560)], np.float32), GLOW, knock=False)
    for y in (1450, 2050):
        f.shape(R(170, y, 1270, y + 40, 10), '#b7cbe0')
    for k, x in enumerate((300, 460, 1050, 1180)):                                      # ice trays / cubes
        f.shape(R(x - 60, 1340, x + 60, 1450, 16), '#c9ecff', width=6)
    snowman(f, 720, 980, 1.25, 'wow')
    f.stage('snowman')
    f.save(str(out / 'freezer.png'), stages_dir=str(out / 'freezer'))

    # plate 3: the card game
    g = Cartoon(W, PH, seed=123, boil=2.0)
    kitchen(g)
    g.fill(np.array([(0, 300), (300, 300), (300, 1950), (0, 1950)], np.float32), FRIDGE, knock=False)
    g.fill(np.array([(240, 300), (420, 200), (420, 2050), (240, 1950)], np.float32), GLOW, knock=False)
    g.shape(R(330, 1650, 1110, 2150, 20), BOX, shade=(BOX_D, 10, 10), width=9)            # cardboard box table
    g.line([(330, 1760), (1110, 1760)], 5, taper=(0, 0))
    cat(g, 1040, 1250, 1.1, 'happy')
    cards_fan(g, 870, 1330, 1.0)
    snowman(g, 470, 1300, 1.0, 'wow')
    g.stage('play')
    for k, (x, y) in enumerate([(700, 1580), (790, 1580), (880, 1580), (745, 1500), (835, 1500), (790, 1420)]):
        g.shape(R(x - 42, y - 42, x + 42, y + 42, 14), '#c9ecff', shade=('#93c8ea', 4, 4), width=6)
    g.stage('ice')
    g.save(str(out / 'game.png'), stages_dir=str(out / 'game'))


A = ['night/00_cat.png', 'night/01_clock.png', 'night/02_glow.png']
B = ['freezer/00_snowman.png']
C = ['game/00_play.png', 'game/01_ice.png']

EPISODE = dict(
    chapter='The Fridge',
    title='My Cat Waits at the Fridge Every Night. So I Opened It. #shorts',
    description="Every night at 3 AM, my cat sits in front of the fridge. Seven nights in a row. "
                "So I stayed up and watched…\n\nAn original animated story, drawn with code. Narration is synthetic.",
    tags=['animated story', 'funny story', 'cat', 'plot twist', 'cartoon', 'short story', 'wholesome', 'snowman', 'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["Every night at three AM, my cat sits in front of the fridge.",
           "Seven nights in a row. She isn't hungry. She's waiting.",
           "So last night, I stayed up. At three sharp, the fridge light turned on. By itself.",
           "The freezer door creaked open, and a tiny snowman climbed out. With a deck of cards.",
           "They play every night on an old box.",
           "And now I know where my ice cubes go. She's winning."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.4, 0.4],
    display=[(0, 'three', '3'), (0, 'am,', 'AM,')],
    plates=[dict(stages=A, show=[(0, 0), ('L2:three', 1), ('L2:turned', 2)]),
            dict(stages=B),
            dict(stages=C, show=[(0, 0), ('L5:ice', 1)])],
    camera=[(0, 720, 1300, 2300), ('L0.end', 720, 1350, 2050), ('L1', 760, 1500, 1900), ('L1.end', 760, 1450, 2100),
            ('L2', 740, 1150, 2250), ('L2:turned', 700, 1150, 2350), ('L3-0.2', 700, 1150, 2350),
            ('L3+0.3', 720, PH + 1250, 2300), ('L3.end', 720, PH + 1150, 1900),
            ('L4-0.2', 720, 2 * PH + 1450, 2400), ('L5', 740, 2 * PH + 1450, 2250), ('END', 720, 2 * PH + 1400, 2400)],
    cards=[dict(at=0, until='L1-0.1', text="3 AM. EVERY NIGHT.", font='AlfaSlabOne-400', size=78,
                paper=(255, 255, 255), ink=(20, 20, 20), x=540, y=200, rot=-2)],
    caption=dict(y=0.88),
    stamps=[dict(at='L5:winning', text='WINNING', size=96, color=(200, 40, 30), x=540, y=230, rot=-6)],
    music=dict(sections=[(0, 'L2', ['Am9', 'Fmaj7'], dict(bright=(0.25, 0.35), ticks=True)),
                         ('L2', 'L4', ['Dm9', 'Esus'], dict(bright=(0.35, 0.55), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.35), gain=(1, 0.0), plucks=0.6))],
               events=[('L2:turned', 'impact', dict(level=0.4))]),
)
