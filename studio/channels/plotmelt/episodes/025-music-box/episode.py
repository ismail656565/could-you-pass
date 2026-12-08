"""PlotMelt #025 — Grandma's music box plays one extra note at midnight (original fiction, OBJECT MYSTERY with a new
ending verb "Followed"). Plate 1: bedroom at midnight, open music box, a glowing note drifts to the wall. Plate 2: the
bookshelf, a hidden little drawer glows; stage: it is open, a second music box inside. Plate 3: the boy hugging both
boxes + Grandma's note. Hand-inked cartoon (claude-drawing-skill: cartoon). No brands/songs/known characters, warm."""
from pathlib import Path
import math
import numpy as np
from cartoon import Cartoon

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
WALL, FLOOR = '#33407a', '#7d5236'
BOX, BOX_D = '#e07a9a', '#b8577a'
GOLD, GLOW = '#f2c14e', '#ffe27a'
SKIN, SKIN_D = '#c98f62', '#a8703f'
TOP, TOP_D = '#f08a3c', '#c96a22'
HAIR = '#1e1410'
SHELF, SHELF_D = '#a8693a', '#7d4a24'


def kid(c, x, y, mood='wow', s=1.0):
    c.shape(R(x - 150 * s, y + 170 * s, x + 150 * s, y + 900 * s, 60 * s), TOP, shade=(TOP_D, 8, 8))
    c.shape(E(x, y, 140 * s, 150 * s), SKIN, shade=(SKIN_D, 8, 8))
    c.shape(np.array([(x - 145 * s, y - 40 * s), (x - 120 * s, y - 150 * s), (x - 30 * s, y - 200 * s), (x + 60 * s, y - 190 * s),
                      (x + 140 * s, y - 120 * s), (x + 145 * s, y - 40 * s), (x + 60 * s, y - 100 * s), (x - 60 * s, y - 95 * s)],
                     np.float32), HAIR)
    c.face(x, y + 20 * s, 180 * s, mood)


def music_box(c, x, y, s=1.0, glow=True):
    if glow:
        c.shape(E(x, y - 120 * s, 420 * s, 360 * s), GLOW, width=0)
    c.shape(R(x - 260 * s, y - 120 * s, x + 260 * s, y + 160 * s, 30 * s), BOX, shade=(BOX_D, 10, 10), width=8)
    c.shape(np.array([(x - 260 * s, y - 120 * s), (x + 260 * s, y - 120 * s), (x + 230 * s, y - 470 * s),
                      (x - 230 * s, y - 470 * s)], np.float32), BOX_D, width=8)                         # open lid
    c.shape(R(x - 200 * s, y - 430 * s, x + 200 * s, y - 160 * s, 20 * s), '#cfe6f5', width=6)           # lid mirror
    c.line([(x, y - 120 * s), (x, y - 220 * s)], 7, taper=(0, 0))
    c.shape(E(x, y - 260 * s, 70 * s, 40 * s), GOLD, width=6)                                              # tiny spinning star base
    c.sparkle(x, y - 330 * s, int(46 * s), GLOW)
    c.shape(R(x - 70 * s, y + 20 * s, x + 70 * s, y + 70 * s, 10), GOLD, width=5)


def note_sym(c, x, y, s=1.0):
    c.shape(E(x, y, 40 * s, 30 * s, rot=-20), GLOW, width=5)
    c.line([(x + 36 * s, y - 6 * s), (x + 36 * s, y - 150 * s)], 9, taper=(0, 0))
    c.line([(x + 36 * s, y - 150 * s), (x + 100 * s, y - 110 * s)], 9, taper=(0, 0))


def room(c):
    c.paper()
    c.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), WALL, knock=False)
    c.fill(np.array([(0, 2150), (W, 2150), (W, PH), (0, PH)], np.float32), FLOOR, knock=False)
    c.line([(0, 2150), (W, 2150)], 8, taper=(0, 0))


def clock(c, x, y, r):
    c.shape(E(x, y, r, r), '#fff6dc', width=8)
    c.line([(x, y), (x, y - r * 0.75)], 12, taper=(0, 4))
    c.line([(x, y), (x + 4, y - r * 0.55)], 16, taper=(0, 6))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    # plate 1: midnight, the box plays
    c = Cartoon(W, PH, seed=251, boil=2.0)
    room(c)
    clock(c, 1110, 560, 120)
    c.shape(R(120, 1500, 1320, 1600, 20), SHELF_D, width=8)
    music_box(c, 520, 1400, 1.0)
    kid(c, 1080, 1050, 'wow', 0.9)
    c.stage('box')
    note_sym(c, 250, 800, 1.1); note_sym(c, 120, 560, 0.8)
    c.arrow([(420, 900), (230, 700), (60, 520)], width=6, head=30)
    c.stage('note')
    c.save(str(out / 'room.png'), stages_dir=str(out / 'room'))

    # plate 2: the bookshelf with a hidden drawer
    f = Cartoon(W, PH, seed=252, boil=2.0)
    room(f)
    f.shape(R(140, 300, 1300, 2150, 20), SHELF, shade=(SHELF_D, 12, 12), width=9)
    cols = ['#d94a4a', '#4a8ad9', '#5fb36a', '#e0b23a', '#8a5fd9']
    for row, y0 in enumerate((420, 900, 1380)):
        f.shape(R(180, y0 + 360, 1260, y0 + 400, 6), SHELF_D, width=6)
        for k in range(9):
            x = 200 + k * 115
            f.shape(R(x, y0 + 80 + (k * 37 % 60), x + 95, y0 + 360, 8), cols[(k + row) % 5], width=6)
    f.shape(R(520, 1900, 920, 2080, 12), SHELF_D, width=8)                                                # small drawer front
    f.shape(E(720, 1990, 24, 24), GOLD, width=5)
    note_sym(f, 980, 1800, 0.8)
    f.stage('closed')
    f.shape(E(720, 1900, 420, 260), GLOW, width=0)
    f.shape(R(480, 1820, 960, 2120, 12), '#5a3518', width=8)                                              # drawer pulled out
    music_box(f, 720, 2010, 0.55, glow=False)
    f.shape(R(520, 1760, 760, 1840, 6), '#fff8e6', width=5, )                                             # folded note
    f.stage('open')
    f.save(str(out / 'shelf.png'), stages_dir=str(out / 'shelf'))

    # plate 3: Grandma's note, the kid happy with both boxes
    g = Cartoon(W, PH, seed=253, boil=2.0)
    room(g)
    g.shape(R(160, 260, 1280, 1000, 14), '#fff8e6', shade=('#e8dcc0', 10, 10), width=8)
    g.note('For when you are old enough', 720, 470, 66, anchor='m', colour='#2a3a8c')
    g.note('to stay up till midnight.', 720, 610, 66, anchor='m', colour='#2a3a8c')
    g.note('Love, Grandma', 720, 820, 80, anchor='m', colour='#c0392b')
    kid(g, 720, 1350, 'happy', 0.95)
    music_box(g, 290, 1850, 0.42, glow=True); music_box(g, 1150, 1850, 0.42, glow=True)
    g.burst(1170, 1150, 70, 60, '#f39ab5', spikes=10, depth=0.2)
    g.stage('warm')
    g.save(str(out / 'warm.png'), stages_dir=str(out / 'warm'))


EPISODE = dict(
    chapter='One Note Too Many',
    title="Grandma's Music Box Plays One Extra Note. So I Followed It. #shorts",
    description="Grandma's music box plays one extra note – but only at midnight. The note came from behind the "
                "bookshelf…\n\nAn original animated story, drawn with code. Narration is synthetic.",
    tags=['animated story', 'wholesome story', 'grandma', 'music box', 'plot twist', 'cartoon', 'short story', 'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["Grandma's music box plays one extra note. Only at midnight.",
           "The tune ends, then, plink. One note too many, from behind the wall.",
           "So I followed it.",
           "Behind the bookshelf: a tiny drawer I'd never seen. Still humming.",
           "Inside was a second music box, and a note in Grandma's handwriting.",
           "For when you're old enough to stay up till midnight. Love, Grandma."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.35, 0.4],
    plates=[dict(stages=['room/00_box.png', 'room/01_note.png'], show=[(0, 0), ('L1:plink', 1)]),
            dict(stages=['shelf/00_closed.png', 'shelf/01_open.png'], show=[(0, 0), ('L4', 1)]),
            dict(stages=['warm/00_warm.png'])],
    camera=[(0, 760, 1150, 1900), ('L0.end', 760, 1150, 2000), ('L1', 720, 1100, 2300), ('L1.end', 560, 1000, 2100),
            ('L2', 720, PH + 1300, 2500), ('L3', 720, PH + 1800, 1500), ('L3.end', 720, PH + 1850, 1300),
            ('L4', 720, PH + 1850, 1400), ('L4.end', 720, PH + 1700, 1700),
            ('L5', 720, 2 * PH + 900, 1900), ('END', 720, 2 * PH + 1280, 2560)],
    cards=[dict(at=0, until='L1-0.1', text="12:00", font='AlfaSlabOne-400', size=130,
                paper=(255, 255, 255), ink=(20, 20, 20), x=540, y=300, rot=-3)],
    caption=dict(y=0.88),
    stamps=[],
    music=dict(sections=[(0, 'L2', ['Am9', 'Fmaj7'], dict(bright=(0.25, 0.35), ticks=True)),
                         ('L2', 'L4', ['Dm9', 'Esus'], dict(bright=(0.35, 0.55), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.35), gain=(1, 0.0), plucks=0.6))],
               events=[('L1:plink', 'chime', dict(f=1320.0)), ('L3', 'impact', dict(level=0.35))]),
)
