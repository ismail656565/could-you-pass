"""PlotMelt #028 — OBJECT MYSTERY: Mom's old film camera has one photo left on the roll; developed, it is dated
tomorrow – twelve years ago – and shows us as tiny kids hiding behind the sofa with her birthday cake (original
fiction, warm twist, no ghosts). Plate 1: me holding the big retro camera (close-up). Plate 2: the print – stage 0 the
date stamp, stage 1 the photo. Plate 3: today, us (grown) hiding behind the same sofa with a cake.
Hand-inked cartoon (claude-drawing-skill: cartoon). No real brands or known characters."""
from pathlib import Path
import math
import numpy as np
from cartoon import Cartoon

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
WALL, FLOOR = '#f2b866', '#9c6a3c'
BODY, BODY_D, SILVER = '#3a3f4a', '#262a33', '#d9dde3'
SKIN, SKIN_D = '#f2c49a', '#d9a477'
SHIRT, SHIRT_D = '#3fa7a0', '#2c7f79'
SOFA, SOFA_D = '#d4565e', '#a83c44'
CAKE, ICING = '#f6e1b0', '#f39ab5'
STAMP = '#ff8a1e'


def head(c, x, y, s, mood, hair='#3b2a20', shirt=SHIRT):
    c.shape(R(x - 150 * s, y + 150 * s, x + 150 * s, y + 900 * s, 60), shirt, shade=(SHIRT_D, 8, 8))
    c.shape(E(x, y, 140 * s, 150 * s), SKIN, shade=(SKIN_D, 8, 8))
    c.shape(np.array([(x - 140 * s, y - 40 * s), (x - 110 * s, y - 160 * s), (x - 10 * s, y - 200 * s),
                      (x + 100 * s, y - 170 * s), (x + 145 * s, y - 40 * s), (x + 60 * s, y - 120 * s),
                      (x - 40 * s, y - 110 * s)], np.float32), hair)
    c.face(x, y + 20 * s, 180 * s, mood)


def camera(c, x, y, s=1.0):
    c.shape(R(x - 420 * s, y - 250 * s, x + 420 * s, y + 250 * s, 50 * s), BODY, shade=(BODY_D, 10, 10), width=10)
    c.shape(R(x - 420 * s, y - 250 * s, x + 420 * s, y - 120 * s, 40 * s), SILVER, width=9)
    c.shape(R(x + 170 * s, y - 330 * s, x + 360 * s, y - 230 * s, 16 * s), SILVER, width=8)   # flash
    c.shape(R(x + 195 * s, y - 310 * s, x + 335 * s, y - 250 * s, 10 * s), '#fff6c8', width=5)
    c.shape(E(x, y + 40 * s, 230 * s, 230 * s), SILVER, width=10)
    c.shape(E(x, y + 40 * s, 170 * s, 170 * s), '#1b1e26', width=8)
    c.shape(E(x, y + 40 * s, 95 * s, 95 * s), '#3d5a8c', width=6)
    c.shape(E(x - 35 * s, y, 30 * s, 22 * s), '#cfe3ff', width=4)
    c.shape(R(x - 380 * s, y - 330 * s, x - 260 * s, y - 250 * s, 14 * s), '#e0485a', width=7)  # shutter
    c.shape(R(x - 380 * s, y + 120 * s, x - 260 * s, y + 200 * s, 10 * s), '#1b1e26', width=5)  # counter
    c.note('1', x - 320 * s, y + 182 * s, int(70 * s), anchor='m', colour=STAMP)


def room(c, floor_y=2150):
    c.paper()
    c.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), WALL, knock=False)
    c.fill(np.array([(0, floor_y), (W, floor_y), (W, PH), (0, PH)], np.float32), FLOOR, knock=False)
    c.line([(0, floor_y), (W, floor_y)], 8, taper=(0, 0))


def cake(c, x, y, s=1.0):
    c.shape(R(x - 200 * s, y - 120 * s, x + 200 * s, y + 120 * s, 20 * s), CAKE, width=8)
    c.shape(np.array([(x - 200 * s, y - 120 * s), (x + 200 * s, y - 120 * s), (x + 200 * s, y - 40 * s),
                      (x + 120 * s, y - 70 * s), (x + 40 * s, y - 30 * s), (x - 60 * s, y - 75 * s),
                      (x - 200 * s, y - 40 * s)], np.float32), ICING, width=6)
    for k in (-100, 0, 100):
        c.shape(R(x + k * s - 12 * s, y - 230 * s, x + k * s + 12 * s, y - 120 * s, 6 * s), '#7fc8f8', width=4)
        c.shape(E(x + k * s, y - 260 * s, 18 * s, 30 * s), '#ffd23a', width=4)


def sofa_scene(c, kids_s, faces, top=900):
    xs = [380, 720, 1060]
    for x, (mood, hair, shirt) in zip(xs, faces):
        head(c, x, top + 470, kids_s, mood, hair, shirt)          # peeking over the back
    c.shape(R(120, top + 520, 1320, top + 1100, 60), SOFA, shade=(SOFA_D, 12, 12), width=10)   # sofa back hides them
    c.shape(R(80, top + 800, 1360, top + 1250, 60), SOFA_D, width=10)                           # seat front
    c.shape(R(60, top + 680, 220, top + 1250, 50), SOFA, width=9)
    c.shape(R(1220, top + 680, 1380, top + 1250, 50), SOFA, width=9)
    cake(c, 720, top + 330, 0.9)                                                                # held up high


FACES = [('happy', '#3b2a20', SHIRT), ('wow', '#7a4a1f', '#e0485a'), ('happy', '#2a2a2a', '#8f6ad8')]


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    # plate 1: me + the camera close-up
    c = Cartoon(W, PH, seed=281, boil=2.0)
    room(c, 2300)
    head(c, 720, 600, 1.15, 'wow')
    camera(c, 720, 1480, 1.35)
    c.shape(E(160, 1260, 80, 55), SKIN, width=7); c.shape(E(1280, 1260, 80, 55), SKIN, width=7)   # hands
    c.speed_lines((720, 1480), (720, 900), angle=0, n=4)
    c.stage('cam')
    c.save(str(out / 'cam.png'), stages_dir=str(out / 'cam'))

    # plate 2: the print
    p = Cartoon(W, PH, seed=282, boil=2.0)
    p.paper()
    p.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), '#2b2f3a', knock=False)
    p.shape(R(90, 380, 1350, 2300, 20), '#fbf7ee', width=9)                                       # white border
    p.shape(R(160, 450, 1280, 2050, 10), '#4a3a2e', width=7)                                      # dark (unseen)
    p.note("12 11 '14", 900, 1960, 110, anchor='m', colour=STAMP)
    p.stage('date')
    p.shape(R(160, 450, 1280, 2050, 10), '#f0c27a', width=7)
    sofa_scene(p, 0.7, FACES, top=700)
    p.note("12 11 '14", 900, 1960, 110, anchor='m', colour=STAMP)
    p.stage('photo')
    p.save(str(out / 'print.png'), stages_dir=str(out / 'print'))

    # plate 3: today
    g = Cartoon(W, PH, seed=283, boil=2.0)
    room(g, 2250)
    sofa_scene(g, 1.0, [('happy', '#3b2a20', SHIRT), ('happy', '#7a4a1f', '#e0485a'), ('wow', '#2a2a2a', '#8f6ad8')],
               top=820)
    g.shape(R(980, 200, 1320, 520, 14), '#e6c24a', width=8)                                       # the old photo on the wall
    g.shape(R(1010, 230, 1290, 490, 8), '#f0c27a', width=5)
    g.burst(1150, 360, 60, 50, ICING, spikes=10, depth=0.2)
    g.stage('today')
    g.save(str(out / 'today.png'), stages_dir=str(out / 'today'))


EPISODE = dict(
    chapter='The Last Photo',
    title="Mom's Old Camera Had One Photo Left. It Was Dated Tomorrow. #shorts",
    description="Mom's old film camera had one last photo on the roll. Nobody had developed it in twelve years. So I "
                "did – and the date in the corner was tomorrow…\n\nAn original animated story, drawn with code. "
                "Narration is synthetic.",
    tags=['animated story', 'wholesome story', 'mom', 'old camera', 'plot twist', 'cartoon', 'short story', 'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["Mom's old film camera had one photo left on the roll.",
           "Nobody had developed it in twelve years. So I did.",
           "The date in the corner said tomorrow. Twelve years ago.",
           "And the photo: all of us as tiny kids, hiding behind the sofa with a cake.",
           "It was Mom's birthday. Her favourite one, she always says.",
           "So tomorrow, we're hiding behind the sofa again."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.35, 0.4],
    plates=[dict(stages=['cam/00_cam.png']),
            dict(stages=['print/00_date.png', 'print/01_photo.png'], show=[(0, 0), ('L3', 1)]),
            dict(stages=['today/00_today.png'])],
    camera=[(0, 720, 1150, 2000), ('L0.end', 720, 1300, 1600), ('L1', 720, 1100, 2100), ('L1.end', 720, 1450, 1500),
            ('L2', 1000, PH + 1900, 1100), ('L2.end', 900, PH + 1700, 1500), ('L3', 720, PH + 1300, 2100),
            ('L3.end', 720, PH + 1450, 1700), ('L4', 720, PH + 1300, 2200), ('L4.end', 720, PH + 1250, 2000),
            ('L5', 720, 2 * PH + 1300, 2300), ('END', 720, 2 * PH + 1300, 2000)],
    cards=[dict(at=0, until='L1-0.1', text="TOMORROW?", font='AlfaSlabOne-400', size=96,
                paper=(255, 255, 255), ink=(20, 20, 20), x=540, y=180, rot=-2)],
    caption=dict(y=0.88),
    stamps=[],
    music=dict(sections=[(0, 'L2', ['Am9', 'Fmaj7'], dict(bright=(0.25, 0.35), ticks=True)),
                         ('L2', 'L4', ['Dm9', 'Esus'], dict(bright=(0.35, 0.55), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.35), gain=(1, 0.0), plucks=0.6))],
               events=[('L3', 'impact', dict(level=0.4))]),
)
