"""PlotMelt #011 — the toaster that burns words into the toast (original fiction, exploit format).
Plate 1: a kitchen counter, a big toaster popping a slice with a burnt word, me shocked next to it; stages swap the
word (HELLO / BEHIND / BREAD BOX). Plate 2: behind the bread box a tiny shivering kitchen spirit; then the spirit in a
little blanket by the warm toaster, the toast says THANKS (loops to the popping toaster). Hand-inked cartoon
(claude-drawing-skill: cartoon). No real brands or known characters."""
from pathlib import Path
import numpy as np
from cartoon import Cartoon, WHITE, RED

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
WALL, WALL_D, TOP, TOP_D = '#f6e2c0', '#e2c79c', '#9a6a44', '#7a4e2e'
SKIN, SKIN_D = '#f2c49a', '#d9a477'
TOAST, TOAST_D, CRUST, BURN = '#f0c27a', '#d9a35a', '#b9783a', '#5a2e14'
BODY, BODY_D = '#e2574c', '#b83d34'
STEEL, STEEL_D = '#d4dbe2', '#a3adb7'
SHIRT, SHIRT_D = '#6fa8dc', '#4f88bc'
SPIRIT, SPIRIT_D = '#bfe3ff', '#93c6ec'


def room(c):
    c.paper()
    c.fill(np.array([(0, 0), (W, 0), (W, 1700), (0, 1700)], np.float32), WALL, knock=False)
    for x in range(0, W, 180):                                                         # tiles
        c.line([(x, 300), (x, 1600)], 3, taper=(0, 0))
    c.shape(R(-20, 1600, W + 20, 1720, 10), TOP, shade=(TOP_D, 0, 8))                   # worktop
    c.shape(R(-20, 1720, W + 20, PH + 20, 10), '#e9dcc4', shade=('#cdbd9f', 0, 10))     # cabinets
    for x in (240, 720, 1200):
        c.shape(R(x - 60, 1800, x + 60, 1830, 10), STEEL_D)


def toaster(c, x, word, s=1.0, pop=True):
    """toaster centred at x on the worktop with a slice popping out; word burnt into the slice"""
    ty = 1290 - 430 * s if pop else 1100
    c.shape(R(x - 230 * s, ty, x + 230 * s, ty + 560 * s, 40), TOAST, shade=(TOAST_D, 8, 8), width=8)
    c.shape(R(x - 200 * s, ty + 30, x + 200 * s, ty + 540 * s, 30), '#f7d79b')
    lines = word.split('\n')
    for i, ln in enumerate(lines):
        c.note(ln, x, ty + 130 * s + i * 120 * s + (60 * s if len(lines) == 1 else 0), 112 * s if len(ln) < 6 else 88 * s,
               anchor='m', colour=BURN, rot=-3)
    c.shape(R(x - 330 * s, 1250, x + 330 * s, 1610, 60), BODY, shade=(BODY_D, 10, 10), width=8)   # body
    c.shape(R(x - 260 * s, 1230, x + 260 * s, 1275, 18), '#2e2e38')                     # slot
    c.shape(R(x + 300 * s, 1350, x + 360 * s, 1400, 14), STEEL, shade=(STEEL_D, 3, 3))   # lever
    c.glint(E(x - 200 * s, 1340, 30, 50, a0=110, a1=250), 6)
    for k in (-1, 1):
        c.shape(R(x + k * 230 * s - 40, 1600, x + k * 230 * s + 40, 1630, 10), '#2e2e38')


def me(c, x, y, mood='wow'):
    c.shape(R(x - 150, y + 150, x + 150, y + 900, 60), SHIRT, shade=(SHIRT_D, 8, 8))
    c.shape(E(x, y, 140, 150), SKIN, shade=(SKIN_D, 8, 8))
    c.shape(np.array([(x - 140, y - 40), (x - 110, y - 160), (x - 10, y - 200), (x + 100, y - 170), (x + 145, y - 40),
                      (x + 60, y - 120), (x - 40, y - 110)], np.float32), '#3b2a20')
    c.face(x, y + 20, 180, mood)


def spirit(c, x, y, s=1.0, blanket=False, mood='wow'):
    c.shape(E(x, y, 120 * s, 110 * s), SPIRIT, shade=(SPIRIT_D, 6, 6), width=7)
    for a in (-1, 1):                                                                   # tiny feet
        c.shape(E(x + a * 50 * s, y + 105 * s, 28 * s, 16 * s), SPIRIT_D)
    c.face(x, y - 10 * s, 120 * s, mood, blush=True)
    if blanket:
        c.shape(np.array([(x - 140 * s, y + 10 * s), (x + 140 * s, y + 10 * s), (x + 120 * s, y + 120 * s),
                          (x - 120 * s, y + 120 * s)], np.float32), '#e8556a', shade=('#c23b50', 5, 5), width=7)
        for k in range(3):
            c.line([(x - 100 * s + k * 100 * s, y + 20 * s), (x - 80 * s + k * 100 * s, y + 110 * s)], 4, taper=(2, 2))
    else:
        for a in (-1, 1):                                                               # shiver lines
            c.line([(x + a * 150 * s, y - 60 * s), (x + a * 170 * s, y - 20 * s), (x + a * 150 * s, y + 20 * s)], 6,
                   taper=(3, 3))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    c = Cartoon(W, PH, seed=111, boil=2.0)
    room(c)
    me(c, 1100, 950, 'wow')
    toaster(c, 560, 'HELLO')
    c.stage('hello')
    toaster(c, 560, 'BEHIND')
    c.stage('behind')
    toaster(c, 560, 'BREAD\nBOX')
    c.stage('breadbox')
    c.save(str(out / 'kitchen.png'), stages_dir=str(out / 'kitchen'))

    k = Cartoon(W, PH, seed=112, boil=2.0)
    room(k)
    k.shape(R(140, 900, 820, 1610, 120), '#c98f5a', shade=('#a87140', 10, 10), width=8)  # bread box
    k.shape(R(200, 1080, 760, 1120, 12), '#a87140')
    k.note('BREAD', 480, 1300, 120, anchor='m', colour='#5e381e', rot=-2)
    spirit(k, 960, 1480, 1.0)
    k.stage('hiding')
    k.fill(np.array([(830, 300), (W, 300), (W, 1598), (830, 1598)], np.float32), WALL, knock=False)
    for x in (900, 1080, 1260):
        k.line([(x, 300), (x, 1598)], 3, taper=(0, 0))
    toaster(k, 1215, 'THANKS', 0.62, pop=True)
    spirit(k, 915, 1490, 0.85, blanket=True, mood='happy')
    k.stage('thanks')
    k.save(str(out / 'box.png'), stages_dir=str(out / 'box'))


A = ['kitchen/00_hello.png', 'kitchen/01_behind.png', 'kitchen/02_breadbox.png']
B = ['box/00_hiding.png', 'box/01_thanks.png']

EPISODE = dict(
    chapter='The Toaster',
    title="My Toaster Burns One Word Into My Toast. Every Morning. #shorts",
    description="Every morning, one burnt word on my toast. Hello. Behind. Bread box. So I looked behind the bread box…\n\n"
                "An original animated story, drawn with code. Narration is synthetic.",
    tags=['animated story', 'funny story', 'toaster', 'plot twist', 'cartoon', 'short story', 'wholesome', 'shorts'],
    voice='am_puck',
    lines=["Every morning, my toaster burns one word into my bread.",
           "Monday: hello. Tuesday: behind.",
           "Wednesday, the toast just said: bread box.",
           "So I looked behind the bread box. Something tiny was hiding there. Shivering.",
           "A little kitchen spirit. Cold, shy, and too small to knock.",
           "I gave it a blanket and a seat by the toaster. Next morning, the toast said: thanks."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.4, 0.45],
    display=[(1, 'hello.', '"HELLO."'), (1, 'behind.', '"BEHIND."')],
    plates=[dict(stages=A, show=[(0, 0), ('L1:tuesday', 1), ('L2', 2)]),
            dict(stages=B, show=[(0, 0), ('L5', 1)])],
    camera=[(0, 760, 1250, 2000), ('L0.end', 760, 1250, 2150), ('L1', 720, 1250, 2250), ('L2', 720, 1250, 2050),
            ('L2.end', 720, 1250, 2050), ('L3', 640, PH + 1300, 2100), ('L4', 860, PH + 1350, 1800),
            ('L5', 820, PH + 1300, 2150), ('END', 860, PH + 1250, 2050)],
    cards=[dict(at=0, until='L1-0.1', text="IT WROTE THIS?!", font='AlfaSlabOne-400', size=80,
                paper=(255, 255, 255), ink=(20, 20, 20), x=540, y=230, rot=-2)],
    caption=dict(y=0.88),
    stamps=[dict(at='L5:thanks', text='THANKS', size=100, color=(200, 40, 30), x=540, y=260, rot=-6)],
    music=dict(sections=[(0, 'L2', ['Cmaj9', 'Fmaj7'], dict(bright=(0.3, 0.4), ticks=True)),
                         ('L2', 'L4', ['Dm9', 'G'], dict(bright=(0.4, 0.55), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.6))],
               events=[('L0:burns', 'impact', dict(level=0.3))]),
)
