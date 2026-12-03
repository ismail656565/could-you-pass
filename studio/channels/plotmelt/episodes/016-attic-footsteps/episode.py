"""PlotMelt #016 — twelve footsteps in my attic every midnight, so I climbed up (original fiction, exploit format).
Plate 1: my bedroom at night, me sitting up in bed staring at the ceiling hatch; stage: twelve tiny footprints.
Plate 2: the dark attic, my head through the hatch, a flashlight beam; stage: an old wind-up toy soldier with a lamp.
Plate 3: close-up — three mice turning the soldier's key, warming their paws at its lamp; stage: a tiny heater.
Hand-inked cartoon (claude-drawing-skill: cartoon). No real brands or known characters. Cosy, no horror."""
from pathlib import Path
import numpy as np
from cartoon import Cartoon

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
WALL, WALL_D = '#5b5fa8', '#474b8c'
CEIL, CEIL_D = '#8e92cf', '#7176b4'
WOOD, WOOD_D = '#a8703f', '#83542c'
ATTIC = '#3d2f45'
SKIN, SKIN_D = '#f2c49a', '#d9a477'
PJ, PJ_D = '#7fd0c0', '#5aae9e'
BLANKET, BLANKET_D = '#f0c33c', '#cfa024'
RED, RED_D, BLUE = '#e0485a', '#b8323f', '#3b5bc4'
MOUSE, MOUSE_D, PINKY = '#b9b4c4', '#958fa3', '#f3a6b8'
GLOW, MOON = '#ffe27a', '#fff3a6'


def me(c, x, y, mood='wow', s=1.0, body=True):
    if body:
        c.shape(R(x - 170 * s, y + 140 * s, x + 170 * s, y + 800 * s, 70), PJ, shade=(PJ_D, 8, 8))
    c.shape(E(x, y, 140 * s, 150 * s), SKIN, shade=(SKIN_D, 8, 8))
    c.shape(np.array([(x - 140 * s, y - 40 * s), (x - 110 * s, y - 160 * s), (x - 10 * s, y - 200 * s),
                      (x + 100 * s, y - 170 * s), (x + 145 * s, y - 40 * s), (x + 60 * s, y - 120 * s),
                      (x - 40 * s, y - 110 * s)], np.float32), '#3b2a20')
    c.face(x, y + 20 * s, 180 * s, mood)


def soldier(c, x, y, s=1.0, lamp=True):
    """(x, y) = feet centre"""
    c.shape(R(x - 70 * s, y - 260 * s, x - 10 * s, y, 14), BLUE, width=7)
    c.shape(R(x + 10 * s, y - 260 * s, x + 70 * s, y, 14), BLUE, width=7)
    c.shape(R(x - 100 * s, y - 560 * s, x + 100 * s, y - 240 * s, 30), RED, shade=(RED_D, 8, 8), width=8)
    c.line([(x - 90 * s, y - 540 * s), (x + 90 * s, y - 280 * s)], 14, taper=(0, 0), kind='flat')
    c.shape(E(x, y - 650 * s, 95 * s, 95 * s), SKIN, shade=(SKIN_D, 6, 6), width=7)
    c.face(x, y - 640 * s, 120 * s, 'smile')
    c.shape(R(x - 85 * s, y - 900 * s, x + 85 * s, y - 720 * s, 20), '#2a2a3a', width=7)       # tall hat
    for k in range(3):                                                                         # wind-up key
        pass
    c.shape(R(x + 100 * s, y - 430 * s, x + 170 * s, y - 400 * s, 8), '#c9a227', width=6)
    c.shape(E(x + 200 * s, y - 470 * s, 45 * s, 32 * s, rot=20), '#e6c24a', width=6)
    c.shape(E(x + 200 * s, y - 360 * s, 45 * s, 32 * s, rot=-20), '#e6c24a', width=6)
    if lamp:
        c.arm((x - 100 * s, y - 470 * s), (x - 230 * s, y - 380 * s), bend=0.2, width=6, hand=24)
        c.fill(E(x - 250 * s, y - 330 * s, 110 * s, 110 * s), GLOW, knock=False)
        c.shape(R(x - 290 * s, y - 380 * s, x - 210 * s, y - 260 * s, 14), MOON, width=6)
        c.sparkle(x - 250 * s, y - 440 * s, 26 * s, GLOW)


def mouse(c, x, y, s=1.0, rot=0, mood='happy'):
    c.line([(x + 80 * s, y + 40 * s), (x + 170 * s, y + 10 * s), (x + 230 * s, y + 60 * s)], 7, taper=(2, 6))
    c.shape(E(x + 30 * s, y + 30 * s, 100 * s, 75 * s, rot=rot), MOUSE, shade=(MOUSE_D, 5, 5), width=6)
    for a in (-1, 1):
        c.shape(E(x - 40 * s + a * 50 * s, y - 70 * s, 40 * s, 40 * s), MOUSE, width=6)
        c.fill(E(x - 40 * s + a * 50 * s, y - 70 * s, 22 * s, 22 * s), PINKY, knock=False)
    c.shape(E(x - 40 * s, y - 15 * s, 70 * s, 60 * s), MOUSE, shade=(MOUSE_D, 4, 4), width=6)
    c.face(x - 40 * s, y - 15 * s, 80 * s, mood, blush=True)


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    # plate 1: bedroom
    c = Cartoon(W, PH, seed=161, boil=2.0)
    c.paper()
    c.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), WALL, knock=False)
    c.fill(np.array([(0, 0), (W, 0), (W, 620), (0, 620)], np.float32), CEIL, knock=False)
    c.line([(0, 620), (W, 620)], 9, taper=(0, 0))
    c.shape(R(470, 150, 970, 500, 12), WOOD, shade=(WOOD_D, 8, 8), width=9)                  # hatch
    c.shape(R(530, 200, 910, 450, 8), WOOD_D, width=6)
    c.shape(E(890, 330, 16, 16), '#c9a227', width=5)
    c.shape(R(1060, 760, 1380, 1180, 16), '#2e3f75', width=8)                                # window + moon
    c.shape(E(1250, 880, 60, 60), MOON, width=6)
    c.shape(R(60, 1900, 1380, 2560, 40), BLANKET, shade=(BLANKET_D, 12, 12))                   # bed
    c.shape(R(160, 1500, 820, 1760, 60), '#ffffff', width=8)                                     # pillow
    me(c, 720, 1350, 'wow', 1.25)
    c.shape(R(60, 1950, 1380, 2560, 40), BLANKET, shade=(BLANKET_D, 12, 12))                   # blanket over body
    c.speed_lines((560, 1080), (880, 1080), angle=90, n=4)
    c.stage('bed')
    for k in range(12):                                                                       # 12 footprints
        x, y = 150 + k * 100, 560 - 40 * np.sin(k * 0.55) - (30 if k % 2 else 0)
        if 440 < x < 1000: y = 560 - (20 if k % 2 else 0) + 0
        c.fill(E(x, y, 22, 14, rot=-10), '#2a2a3a', knock=False)
    c.stage('steps')
    c.save(str(out / 'bed.png'), stages_dir=str(out / 'bed'))

    # plate 2: attic
    a = Cartoon(W, PH, seed=162, boil=2.0)
    a.paper()
    a.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), ATTIC, knock=False)
    for (x0, x1) in ((0, 720), (W, 720)):                                                      # roof beams
        a.line([(x0, 1300), (x1, 200)], 40, taper=(0, 0), kind='flat')
    a.fill(np.array([(0, 1800), (W, 1800), (W, PH), (0, PH)], np.float32), WOOD, knock=False)
    for y in (1950, 2150, 2350):
        a.line([(0, y), (W, y)], 6, taper=(0, 0))
    a.fill(np.array([(300, 2150), (700, 2150), (1380, 1300), (1380, 2000)], np.float32), '#fff0a0', knock=False)  # beam
    a.shape(R(140, 2150, 520, 2560, 10), '#1c1424', width=8)                                     # hatch hole
    me(a, 330, 2250, 'wow', 0.9, body=False)
    a.shape(R(380, 2260, 560, 2330, 16), '#4a4a5a', width=6)                                     # flashlight
    a.stage('dark')
    soldier(a, 1080, 1900, 1.0)
    a.stage('soldier')
    a.save(str(out / 'attic.png'), stages_dir=str(out / 'attic'))

    # plate 3: mice at the key
    m = Cartoon(W, PH, seed=163, boil=2.0)
    m.paper()
    m.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), ATTIC, knock=False)
    m.fill(np.array([(0, 1900), (W, 1900), (W, PH), (0, PH)], np.float32), WOOD, knock=False)
    soldier(m, 520, 2050, 1.55)
    mouse(m, 1000, 1220, 1.0)
    mouse(m, 1180, 1500, 0.9, mood='smile')
    mouse(m, 1100, 1900, 1.0, mood='sleepy')
    m.stage('mice')
    m.shape(R(900, 2050, 1300, 2400, 30), '#d6dde4', width=8)                                    # tiny heater
    for k in range(3):
        m.line([(950, 2120 + k * 90), (1250, 2120 + k * 90)], 14, taper=(0, 0), kind='flat')
        m.line([(950, 2120 + k * 90), (1250, 2120 + k * 90)], 8, taper=(0, 0))
    m.steam(1100, 2000, h=120)
    m.stage('heater')
    m.save(str(out / 'mice.png'), stages_dir=str(out / 'mice'))


EPISODE = dict(
    chapter='Twelve Steps',
    title='I Hear Footsteps in My Attic Every Night. So I Climbed Up. #shorts',
    description="Every night at midnight, something walks across my attic. Twelve steps. Always twelve. Then it "
                "stops. So last night I climbed up with a flashlight…\n\nAn original animated story, drawn with "
                "code. Narration is synthetic.",
    tags=['animated story', 'funny story', 'attic', 'plot twist', 'cartoon', 'short story', 'wholesome', 'mice',
          'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["Every night at midnight, something walks across my attic.",
           "Always the same twelve steps. Then it stops.",
           "So last night, I climbed up with a flashlight.",
           "There stood my old wind-up toy soldier, its tiny lamp glowing.",
           "And three mice were winding its key, warming their paws by the light.",
           "Now there's a tiny heater up there. And every midnight, still: twelve steps."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.35, 0.4],
    display=[(1, 'twelve', '12'), (5, 'twelve', '12')],
    plates=[dict(stages=['bed/00_bed.png', 'bed/01_steps.png'], show=[(0, 0), ('L1', 1)]),
            dict(stages=['attic/00_dark.png', 'attic/01_soldier.png'], show=[(0, 0), ('L3', 1)]),
            dict(stages=['mice/00_mice.png', 'mice/01_heater.png'], show=[(0, 0), ('L5', 1)])],
    camera=[(0, 720, 1050, 2000), ('L0.end', 720, 1100, 2100), ('L1', 720, 700, 1400), ('L1.end', 720, 1000, 1900),
            ('L2', 720, PH + 1500, 2200), ('L2.end', 600, PH + 1700, 1800), ('L3', 900, PH + 1500, 1800),
            ('L3.end', 900, PH + 1450, 2000), ('L4', 760, 2 * PH + 1400, 2200), ('L4.end', 820, 2 * PH + 1450, 2000),
            ('L5', 720, 2 * PH + 1400, 2300), ('END', 720, 2 * PH + 1300, 2500)],
    cards=[dict(at=0, until='L1-0.1', text="12 STEPS.", font='AlfaSlabOne-400', size=90,
                paper=(255, 255, 255), ink=(20, 20, 20), x=540, y=1000, rot=-2)],
    caption=dict(y=0.88),
    stamps=[],
    music=dict(sections=[(0, 'L2', ['Am9', 'Fmaj7'], dict(bright=(0.25, 0.35), ticks=True)),
                         ('L2', 'L4', ['Dm9', 'Esus'], dict(bright=(0.35, 0.55), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.35), gain=(1, 0.0), plucks=0.6))],
               events=[('L3', 'impact', dict(level=0.4))]),
)
