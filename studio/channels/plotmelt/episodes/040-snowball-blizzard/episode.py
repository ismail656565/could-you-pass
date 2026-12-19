"""PlotMelt #040 — SCHOOL CHAOS #3 (seasonal, hold_until 2026-12-21, own story): one kid throws one tiny snowball.
Escalation: it hits the teacher, who slowly makes her own -> the whole playground joins, then the bus driver -> then the
snowplough -> by lunch the school is a giant snow fort; the principal announces "snow day" from inside a snowman (loop
to frame 0: the kid with the next tiny snowball). Cosy, nobody hurt.
Frame 0: the kid's face huge with a tiny snowball, one painted phrase "JUST ONE" (ONE in cyan).
Hand-inked cartoon (claude-drawing-skill: cartoon). Original characters only."""
from pathlib import Path
import numpy as np
from cartoon import Cartoon

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
SKY, SNOW, SNOW_D = '#a9c6e4', '#ffffff', '#cfdcec'
SKIN, SKIN_D, HAIR = '#f2c9a0', '#d9a67a', '#4a2e1f'
COAT, COAT_D = '#e0485a', '#b02f40'
HAT, HAT_D = '#2f8f6a', '#1f6a4d'
CYAN = '#18c6e8'


def poly(*p): return np.array(p, np.float32)


def yard(c, school=True):
    c.paper()
    c.fill(poly((0, 0), (W, 0), (W, PH), (0, PH)), SKY, knock=False)
    if school:
        c.shape(R(160, 700, 1280, 1500, 10), '#d4a373', shade=('#a87a4c', 10, 10), width=9)
        c.shape(poly((120, 740), (720, 420), (1320, 740)), '#b5483a', width=9)
        c.shape(poly((150, 735), (720, 450), (1290, 735), (1290, 700), (720, 420), (150, 700)), SNOW, width=6)
        for wx in (330, 590, 850, 1110):
            c.shape(R(wx - 70, 900, wx + 70, 1060, 6), '#bfe4f2', width=6)
    c.fill(poly((0, 1500), (W, 1460), (W, PH), (0, PH)), SNOW, knock=False)
    c.line([(0, 1500), (W, 1460)], 8, taper=(0, 0))
    rng = np.random.default_rng(3)
    for _ in range(40):                                                   # falling flakes
        x, y = rng.uniform(0, W), rng.uniform(80, 2400)
        c.shape(E(x, y, 9, 9), SNOW, width=3)


def beanie(c, x, y, s):
    c.shape(E(x, y - 150 * s, 290 * s, 190 * s, a0=180, a1=360), HAT, shade=(HAT_D, 8, 8), width=8)
    c.shape(R(x - 300 * s, y - 170 * s, x + 300 * s, y - 100 * s, 20), '#ffffff', width=7)
    c.shape(E(x, y - 360 * s, 60 * s, 60 * s), '#ffffff', width=6)


def snowball(c, x, y, r):
    c.shape(E(x, y, r, r), SNOW, shade=(SNOW_D, 6, 6), width=6)


def kid_big(c, x, y, s=1.0):
    """the kid's face huge: grin, rosy cheeks, beanie; mitten holding a tiny snowball up"""
    c.shape(E(x, y + 520 * s, 360 * s, 240 * s), COAT, shade=(COAT_D, 10, 10), width=9)
    c.shape(E(x, y, 300 * s, 320 * s), SKIN, shade=(SKIN_D, 12, 12), width=9)
    for sx in (-1, 1):
        c.shape(E(x + sx * 300 * s, y + 20 * s, 50 * s, 80 * s), SKIN, width=7)
    beanie(c, x, y, s)
    c.face(x, y + 40 * s, 420 * s, 'grin')
    c.shape(E(x + 380 * s, y + 330 * s, 95 * s, 85 * s), HAT, shade=(HAT_D, 6, 6), width=8)    # mitten
    snowball(c, x + 380 * s, y + 220 * s, 60 * s)


def kid_small(c, x, y, s=1.0, mood='happy', col=(COAT, COAT_D)):
    c.shape(R(x - 110 * s, y + 120 * s, x + 110 * s, y + 420 * s, 50), col[0], shade=(col[1], 8, 8), width=7)
    c.shape(E(x, y, 130 * s, 140 * s), SKIN, shade=(SKIN_D, 8, 8), width=7)
    c.shape(E(x, y - 60 * s, 135 * s, 90 * s, a0=180, a1=360), HAT, width=6)
    c.face(x, y + 20 * s, 150 * s, mood)


def teacher(c, x, y, s=1.0):
    c.shape(R(x - 200 * s, y + 230 * s, x + 200 * s, y + 1000 * s, 70), '#7a4fa0', shade=('#573a75', 10, 10), width=9)
    c.shape(E(x, y, 190 * s, 210 * s), SKIN, shade=(SKIN_D, 8, 8), width=8)
    c.shape(E(x, y - 120 * s, 200 * s, 120 * s, a0=180, a1=360), '#c0703a', width=7)          # hair bun
    c.shape(E(x, y - 260 * s, 80 * s, 70 * s), '#c0703a', width=6)
    c.face(x, y + 30 * s, 220 * s, 'wink')
    c.puff(x + 120 * s, y - 120 * s, 70 * s, colour=SNOW, bumps=5)                         # the snow splat
    c.arm((x + 180 * s, y + 420 * s), (x + 380 * s, y + 330 * s), bend=0.2, width=7, hand=30)
    snowball(c, x + 420 * s, y + 300 * s, 75 * s)


def plough(c, x, y, s=1.0):
    c.shape(R(x - 260 * s, y - 220 * s, x + 200 * s, y + 120 * s, 30), '#f2a83a', shade=('#c27c1a', 10, 10), width=9)
    c.shape(R(x - 200 * s, y - 420 * s, x + 60 * s, y - 220 * s, 20), '#f2a83a', width=9)
    c.shape(R(x - 170 * s, y - 390 * s, x + 30 * s, y - 250 * s, 12), '#bfe4f2', width=6)
    for wx in (-160, 110):
        c.shape(E(x + wx * s, y + 140 * s, 80 * s, 80 * s), '#2b2b33', width=8)
    c.shape(poly((x + 200 * s, y - 260 * s), (x + 330 * s, y - 300 * s), (x + 330 * s, y + 200 * s), (x + 200 * s, y + 150 * s)),
            '#9aa4b2', width=8)
    c.puff(x + 450 * s, y - 40 * s, 180 * s, colour=SNOW, bumps=7)                         # wave of snow


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    scenes = []
    # A: frame 0 - the kid, one tiny snowball
    a = Cartoon(W, PH, seed=401, boil=2.0); yard(a)
    kid_big(a, 680, 1650, 1.1)
    a.letter('JUST', 720, 520, 130, fill='#ffffff', depth=(5, 6), depth_colour='#1a1a22', anchor='m')
    a.letter('ONE', 720, 700, 170, fill=CYAN, depth=(6, 7), depth_colour='#0a3a48', anchor='m')
    scenes.append(('one', a))
    # B: it hit the teacher - she slowly makes her own
    b = Cartoon(W, PH, seed=402, boil=2.0); yard(b)
    teacher(b, 640, 1250, 1.2)
    kid_small(b, 1180, 1900, 0.8, 'wow')
    scenes.append(('teacher', b))
    # C: the whole playground + the bus driver
    p = Cartoon(W, PH, seed=403, boil=2.0); yard(p)
    p.shape(R(860, 1250, 1400, 1560, 30), '#ffd23a', shade=('#d9a81a', 8, 8), width=8)       # school bus
    for wx in (920, 1060, 1200, 1330):
        p.shape(R(wx - 45, 1300, wx + 45, 1400, 8), '#bfe4f2', width=5)
    kid_small(p, 1180, 1550, 0.55, 'grin', ('#3f5a8a', '#2c4166'))                         # the driver
    rng = np.random.default_rng(9)
    for i, (kx, ky) in enumerate(((220, 1750), (500, 1950), (800, 1800), (1100, 2000), (330, 2150), (980, 2250))):
        kid_small(p, kx, ky, 0.75, ('happy', 'grin', 'wow')[i % 3],
                  ((COAT, COAT_D), ('#3f8ad9', '#2a64a3'), ('#ffd23a', '#d9a81a'))[i % 3])
    for _ in range(14):
        snowball(p, rng.uniform(100, 1340), rng.uniform(1000, 1700), rng.uniform(30, 50))
    p.speed_lines((400, 1200), (1000, 1100), angle=10, n=6, length=(80, 160))
    scenes.append(('yard', p))
    # D: the snowplough joins
    s = Cartoon(W, PH, seed=404, boil=2.0); yard(s)
    plough(s, 620, 1900, 1.4)
    kid_small(s, 230, 2150, 0.6, 'wow')
    scenes.append(('plough', s))
    # E: the school is a snow fort; the principal inside a snowman: SNOW DAY
    f = Cartoon(W, PH, seed=405, boil=2.0); yard(f, school=False)
    f.shape(R(140, 900, 1300, 1600, 30), SNOW, shade=(SNOW_D, 12, 12), width=9)            # the snow fort
    for k in range(6):
        f.shape(R(160 + k * 190, 780, 300 + k * 190, 920, 10), SNOW, shade=(SNOW_D, 6, 6), width=7)
    f.shape(R(620, 1300, 820, 1600, 90), '#5a6a80', width=7)                                 # gate
    f.shape(E(720, 2120, 330, 300), SNOW, shade=(SNOW_D, 10, 10), width=9)                   # snowman
    f.shape(E(720, 1720, 240, 220), SNOW, shade=(SNOW_D, 10, 10), width=9)
    f.shape(E(720, 1720, 150, 160), SKIN, shade=(SKIN_D, 6, 6), width=7)                     # the principal's face
    f.shape(E(720, 1610, 140, 55, a0=180, a1=360), '#8a8a8a', width=6)
    f.face(720, 1740, 170, 'happy')
    f.burst(1080, 1450, 260, 120, '#ffd23a', spikes=12, depth=0.25)
    f.letter('SNOW DAY!', 1080, 1470, 80, fill='#1a1a22', anchor='m')
    for kx in (260, 1180):
        kid_small(f, kx, 2050, 0.7, 'grin')
    scenes.append(('fort', f))
    for name, c in scenes:
        c.stage(name)
        c.save(str(out / f'{name}.png'), stages_dir=str(out / name))


EPISODE = dict(
    chapter='Just One Snowball',
    title="ONE Snowball Hit the Teacher. Then the BLIZZARD. 🤣 #shorts",
    description="It was just one tiny snowball. Nobody got hurt. Nobody went home, either...\n\n"
                "An original animated story with our own characters. "
                "Illustrations painted with code (no photos), narration is synthetic.",
    tags=['snowball fight', 'funny story', 'snow day', 'school', 'teacher', 'funny animation', 'cartoon',
          'school chaos', 'winter', 'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["He threw just one tiny snowball.",
           "It hit the teacher. She turned around, and slowly made her own.",
           "Then the whole playground joined in. Then the bus driver.",
           "Then the giant snow truck.",
           "By lunch, the school was a giant snow fort.",
           "And from inside a snowman, the principal announced: snow day."],
    gaps=[0.15, 0.4, 0.5, 0.4, 0.5, 0.6],
    tail=1.2,
    plates=[dict(stages=['one/00_one.png', 'teacher/00_teacher.png', 'yard/00_yard.png', 'plough/00_plough.png',
                         'fort/00_fort.png', 'one/00_one.png'],
                 show=[(0, 0), ('L1', 1), ('L2', 2), ('L3', 3), ('L4', 4), ('L5.end+0.4', 5)])],
    camera=[(0, 720, 1300, 2100), ('L0.end', 720, 1350, 2250),
            ('L1', 720, 1350, 2300), ('L1.end', 720, 1350, 2400),
            ('L2', 720, 1380, 2300), ('L2.end', 720, 1400, 2300),
            ('L3', 720, 1500, 2100), ('L3.end', 720, 1500, 2050),
            ('L4', 720, 1350, 2400), ('L4.end', 720, 1400, 2300),
            ('L5', 720, 1400, 2300), ('L5.end+0.4', 720, 1300, 2100), ('END', 720, 1300, 2100)],
    cards=[],
    caption=dict(y=0.88),
    stamps=[],
    music=dict(sections=[(0, 'L1', ['Cmaj9', 'Fmaj7'], dict(bright=(0.4, 0.45), ticks=True)),
                         ('L1', 'L4', ['Dm9', 'Esus', 'Cmaj9'], dict(bright=(0.5, 0.6), pulse=True, plucks=0.6)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.45, 0.4), plucks=0.5))],
               events=[('L1', 'impact', dict(level=0.5)), ('L3', 'whoosh', dict(level=0.6)),
                       ('L5:snow#2', 'impact', dict(level=0.4))]),
)
