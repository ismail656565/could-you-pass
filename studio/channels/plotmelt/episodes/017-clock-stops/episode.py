"""PlotMelt #017 — Grandpa's clock stops at 3:17 every night, so I opened it (original fiction, exploit format).
Plate 1: the living room at night, a tall grandfather clock stuck at 3:17, me shocked next to it; stage: tools.
Plate 2: clock face close-up; stage: face swung open, gears + a tiny pressed flower jammed in; stage: the note.
Plate 3: me sitting by the clock, smiling, the flower still in the gears, 3:17 again.
Hand-inked cartoon (claude-drawing-skill: cartoon). No real brands or known characters. Cosy, no ghosts."""
from pathlib import Path
import math
import numpy as np
from cartoon import Cartoon

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
WALL, WALL_D = '#4b6f9e', '#3c5d88'
FLOOR = '#a8703f'
CASE, CASE_D = '#8a4f2a', '#6a3a1e'
FACE = '#fff6dc'
BRASS, BRASS_D = '#e6c24a', '#c49e2a'
SKIN, SKIN_D = '#f2c49a', '#d9a477'
SHIRT, SHIRT_D = '#e0485a', '#b8323f'
PETAL, LEAF = '#f39ab5', '#6fbf5a'


def me(c, x, y, mood='wow', s=1.0):
    c.shape(R(x - 150 * s, y + 150 * s, x + 150 * s, y + 900 * s, 60), SHIRT, shade=(SHIRT_D, 8, 8))
    c.shape(E(x, y, 140 * s, 150 * s), SKIN, shade=(SKIN_D, 8, 8))
    c.shape(np.array([(x - 140 * s, y - 40 * s), (x - 110 * s, y - 160 * s), (x - 10 * s, y - 200 * s),
                      (x + 100 * s, y - 170 * s), (x + 145 * s, y - 40 * s), (x + 60 * s, y - 120 * s),
                      (x - 40 * s, y - 110 * s)], np.float32), '#3b2a20')
    c.face(x, y + 20 * s, 180 * s, mood)


def dial(c, x, y, r):
    c.shape(E(x, y, r + 30, r + 30), BRASS, shade=(BRASS_D, 6, 6), width=8)
    c.shape(E(x, y, r, r), FACE, width=7)
    for k in range(12):
        a = math.radians(k * 30)
        c.line([(x + 0.82 * r * math.sin(a), y - 0.82 * r * math.cos(a)),
                (x + 0.93 * r * math.sin(a), y - 0.93 * r * math.cos(a))], 10 if k % 3 == 0 else 6, taper=(0, 0))
    hm, mm = math.radians((3 + 17 / 60) * 30), math.radians(17 * 6)
    c.line([(x, y), (x + 0.5 * r * math.sin(hm - 0.35), y - 0.5 * r * math.cos(hm - 0.35))], 22, taper=(0, 8))
    c.line([(x, y), (x + 0.8 * r * math.sin(mm), y - 0.8 * r * math.cos(mm))], 12, taper=(0, 6))
    c.shape(E(x, y, 0.07 * r, 0.07 * r), '#2a2a2a', width=4)


def gear(c, x, y, r, col=BRASS):
    n = max(8, int(r / 14))
    pts = []
    for k in range(n * 4):
        a = 2 * math.pi * k / (n * 4)
        rr = r * (1.0 if (k % 4) in (1, 2) else 0.84)
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    c.shape(np.array(pts, np.float32), col, shade=(BRASS_D, 5, 5), width=6)
    c.shape(E(x, y, r * 0.25, r * 0.25), BRASS_D, width=5)


def flower(c, x, y, s=1.0):
    c.line([(x, y), (x + 40 * s, y + 160 * s)], 9, taper=(2, 4), kind='flat')
    c.shape(E(x + 30 * s, y + 90 * s, 34 * s, 16 * s, rot=40), LEAF, width=5)
    for k in range(5):
        a = 2 * math.pi * k / 5
        c.shape(E(x + 36 * s * math.cos(a), y + 36 * s * math.sin(a), 30 * s, 22 * s, rot=math.degrees(a)), PETAL, width=5)
    c.shape(E(x, y, 18 * s, 18 * s), BRASS, width=5)


def room(c):
    c.paper()
    c.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), WALL, knock=False)
    c.fill(np.array([(0, 2150), (W, 2150), (W, PH), (0, PH)], np.float32), FLOOR, knock=False)
    c.line([(0, 2150), (W, 2150)], 8, taper=(0, 0))


def clock(c, x, s=1.0):
    c.shape(R(x - 260 * s, 380, x + 260 * s, 2250, 30), CASE, shade=(CASE_D, 12, 12), width=9)
    c.shape(np.array([(x - 300 * s, 400), (x, 220), (x + 300 * s, 400)], np.float32), CASE_D, width=9)
    dial(c, x, 650, 200 * s)
    c.shape(R(x - 150 * s, 1050, x + 150 * s, 1950, 20), '#3b2414', width=7)              # pendulum window
    c.line([(x, 1060), (x, 1700)], 8, taper=(0, 0))
    c.shape(E(x, 1760, 90 * s, 90 * s), BRASS, shade=(BRASS_D, 6, 6), width=7)


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    # plate 1: the clock
    c = Cartoon(W, PH, seed=171, boil=2.0)
    room(c)
    c.shape(R(1100, 300, 1380, 1000, 16), '#2e3f75', width=8)                                # window
    c.shape(E(1240, 450, 70, 70), '#fff3a6', width=6)
    clock(c, 470, 1.15)
    me(c, 1080, 1250, 'wow', 1.0)
    c.speed_lines((900, 470), (1240, 470), angle=90, n=4)
    c.stage('clock')
    c.shape(R(820, 2200, 1000, 2330, 20), '#9aa6b2', width=7)                                 # oil can
    c.line([(1000, 2230), (1120, 2160)], 12, taper=(0, 4), kind='flat')
    c.line([(1080, 2380), (1380, 2300)], 14, taper=(0, 0))                                     # screwdriver
    c.shape(R(1060, 2350, 1160, 2420, 16), SHIRT, width=6)
    c.stage('tools')
    c.save(str(out / 'room.png'), stages_dir=str(out / 'room'))

    # plate 2: the face, opened
    f = Cartoon(W, PH, seed=172, boil=2.0)
    f.paper()
    f.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), CASE, knock=False)
    f.shape(R(140, 600, 1300, 2000, 40), CASE_D, width=9)
    dial(f, 720, 1300, 520)
    f.stage('face')
    f.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), CASE, knock=False)
    f.shape(R(140, 600, 1300, 2000, 40), '#2a1a10', width=9)
    gear(f, 520, 1100, 260); gear(f, 920, 1350, 200); gear(f, 600, 1650, 170); gear(f, 1020, 1800, 120)
    flower(f, 760, 1330, 1.6)
    f.sparkle(900, 1180, 26, '#fff3a6')
    f.shape(np.array([(1300, 650), (1420, 560), (1420, 2100), (1300, 1960)], np.float32), FACE, width=8)  # swung face
    f.stage('open')
    f.shape(R(260, 2050, 1180, 2450, 14), '#fff8e6', width=7)                                  # the note
    f.note('3:17 - the minute', 720, 2180, 64, anchor='m', colour='#2a3a8c')
    f.note('your grandma said yes', 720, 2300, 60, anchor='m', colour='#2a3a8c')
    f.stage('note')
    f.save(str(out / 'face.png'), stages_dir=str(out / 'face'))

    # plate 3: together
    g = Cartoon(W, PH, seed=173, boil=2.0)
    room(g)
    clock(g, 520, 1.15)
    flower(g, 600, 640, 0.7)
    me(g, 1100, 1350, 'happy', 1.0)
    g.shape(R(950, 380, 1300, 760, 14), BRASS, width=8)                                         # photo frame
    g.shape(R(990, 420, 1260, 720, 8), '#f6e7c8', width=5)
    g.burst(1125, 570, 70, 60, '#f39ab5', spikes=10, depth=0.2)
    g.stage('warm')
    g.save(str(out / 'warm.png'), stages_dir=str(out / 'warm'))


EPISODE = dict(
    chapter='Three Seventeen',
    title="Grandpa's Clock Stops at 3:17 Every Night. So I Opened It. #shorts",
    description="Every night, Grandpa's old clock stops at exactly 3:17. I wound it. I oiled it. Still 3:17. So "
                "last night I opened the clock face…\n\nAn original animated story, drawn with code. Narration is "
                "synthetic.",
    tags=['animated story', 'wholesome story', 'grandpa', 'clock', 'plot twist', 'cartoon', 'short story', 'shorts'],
    voice='am_puck',
    punch=0.08,
    say={'3:17': 'three seventeen'},
    lines=["Every single night, my grandpa's old clock stops at exactly 3:17.",
           "I wound it. I oiled it. Still 3:17.",
           "So last night, I opened the clock face.",
           "Jammed in the gears was a tiny pressed flower.",
           "And a note in Grandpa's handwriting: 3:17, the minute your grandma said yes.",
           "I left the flower in. Every night, it still stops at 3:17."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.35, 0.4],
    plates=[dict(stages=['room/00_clock.png', 'room/01_tools.png'], show=[(0, 0), ('L1', 1)]),
            dict(stages=['face/00_face.png', 'face/01_open.png', 'face/02_note.png'],
                 show=[(0, 0), ('L3', 1), ('L4', 2)]),
            dict(stages=['warm/00_warm.png'])],
    camera=[(0, 760, 1050, 2000), ('L0.end', 740, 1100, 2100), ('L1', 720, 1500, 2100), ('L1.end', 720, 1280, 2500),
            ('L2', 720, PH + 1300, 1900), ('L2.end', 720, PH + 1300, 1700), ('L3', 720, PH + 1350, 1400),
            ('L3.end', 720, PH + 1500, 1900), ('L4', 720, PH + 1900, 1500), ('L4.end', 720, PH + 1700, 2000),
            ('L5', 760, 2 * PH + 1150, 2200), ('END', 720, 2 * PH + 1250, 2500)],
    cards=[dict(at=0, until='L1-0.1', text="3:17. AGAIN.", font='AlfaSlabOne-400', size=90,
                paper=(255, 255, 255), ink=(20, 20, 20), x=600, y=880, rot=-2)],
    caption=dict(y=0.88),
    stamps=[],
    music=dict(sections=[(0, 'L2', ['Am9', 'Fmaj7'], dict(bright=(0.25, 0.35), ticks=True)),
                         ('L2', 'L4', ['Dm9', 'Esus'], dict(bright=(0.35, 0.55), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.35), gain=(1, 0.0), plucks=0.6))],
               events=[('L3', 'impact', dict(level=0.4))]),
)
