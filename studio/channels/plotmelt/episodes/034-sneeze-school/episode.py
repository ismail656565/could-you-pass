"""PlotMelt #034 — SCHOOL CHAOS (experiment, own story): the new kid sneezes once in a silent classroom.
Escalation: the sneeze -> every worksheet flies -> the paper storm sets off the fire alarm + sprinklers -> the whole school
stands outside in raincoats -> the principal hands him a tissue... "ah... ah..." (loop to frame 0).
Frame 0: the new kid's face huge, mid "ah-", one painted phrase "COMPLETELY QUIET" (QUIET in cyan).
Hand-inked cartoon (claude-drawing-skill: cartoon). Original characters only."""
from pathlib import Path
import numpy as np
from cartoon import Cartoon

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
WALL, FLOOR, BOARD = '#f4e3b5', '#c98a4a', '#2f6b4f'
SKIN, SKIN_D, HAIR = '#f2c9a0', '#d9a67a', '#4a2e1f'
SHIRT, SHIRT_D = '#e0485a', '#b02f40'
CYAN = '#18c6e8'
COAT, COAT_D = '#ffd23a', '#d9a81a'
PAPER_C = '#ffffff'


def poly(*p): return np.array(p, np.float32)


def classroom(c):
    c.paper()
    c.fill(poly((0, 0), (W, 0), (W, PH), (0, PH)), WALL, knock=False)
    c.shape(R(120, 560, 1320, 1180, 18), BOARD, shade=('#245540', 8, 8), width=9)
    c.fill(poly((0, 2150), (W, 2150), (W, PH), (0, PH)), FLOOR, knock=False)
    c.line([(0, 2150), (W, 2150)], 8, taper=(0, 0))


def hair(c, x, y, s):
    c.shape(E(x, y - 150 * s, 270 * s, 150 * s, a0=180, a1=360), HAIR, width=8)
    for dx in (-200, -110, -20, 80, 170):
        c.shape(poly((x + dx * s, y - 260 * s), (x + (dx + 40) * s, y - 360 * s), (x + (dx + 90) * s, y - 250 * s)),
                HAIR, width=6)


def kid_sneeze(c, x, y, s=1.0, phase='ah', coat=False):
    """the new kid's face, huge: squeezed eyes, nose up, mouth open ('ah') or wide burst ('choo')"""
    body, dark = (COAT, COAT_D) if coat else (SHIRT, SHIRT_D)
    c.shape(E(x, y + 500 * s, 330 * s, 220 * s), body, shade=(dark, 10, 10), width=9)     # shoulders
    c.shape(E(x, y, 300 * s, 330 * s), SKIN, shade=(SKIN_D, 12, 12), width=9)
    for sx in (-1, 1):
        c.shape(E(x + sx * 300 * s, y + 20 * s, 50 * s, 80 * s), SKIN, width=7)                     # ears
    hair(c, x, y, s)
    for sx in (-1, 1):                                                          # squeezed eyes  > <
        ex = x + sx * 120 * s
        c.line([(ex - sx * 55 * s, y - 80 * s), (ex + sx * 30 * s, y - 50 * s), (ex - sx * 55 * s, y - 20 * s)], 14 * s, taper=(0, 0))
        c.line([(ex - 60 * s, y - 150 * s), (ex + 60 * s, y - 130 * s + sx * 0)], 12 * s, taper=(0, 0))  # brows
    c.shape(E(x, y + 40 * s, 60 * s, 50 * s), SKIN_D, width=7)                  # nose
    if phase == 'ah':
        c.shape(E(x, y + 190 * s, 80 * s, 70 * s), '#6b2723', width=8)
    else:
        c.shape(E(x, y + 200 * s, 150 * s, 100 * s), '#6b2723', width=8)
    c.blush(x - 190 * s, y + 90 * s, 45 * s, 24 * s); c.blush(x + 190 * s, y + 90 * s, 45 * s, 24 * s)


def kid_small(c, x, y, s=1.0, mood='wow', coat=False):
    body, dark = (COAT, COAT_D) if coat else (SHIRT, SHIRT_D)
    c.shape(R(x - 110 * s, y + 120 * s, x + 110 * s, y + 420 * s, 50), body, shade=(dark, 8, 8), width=7)
    c.shape(E(x, y, 130 * s, 140 * s), SKIN, shade=(SKIN_D, 8, 8), width=7)
    if coat:
        c.shape(E(x, y - 40 * s, 160 * s, 130 * s, a0=180, a1=360), COAT, shade=(COAT_D, 6, 6), width=7)   # hood
    else:
        c.shape(E(x, y - 70 * s, 125 * s, 70 * s, a0=180, a1=360), HAIR, width=6)
    c.face(x, y + 20 * s, 150 * s, mood)


def sheet(c, x, y, rot, s=1.0):
    pts = Cartoon.place(R(-60, -80, 60, 80, 6), x, y, s, rot)
    c.shape(pts, PAPER_C, width=5)
    for k in range(3):
        c.line(Cartoon.place(np.array([(-40, -40 + k * 30), (40, -40 + k * 30)], np.float32), x, y, s, rot), 3, taper=(0, 0))


def rain(c, x0, x1, y0, y1, n, seed):
    rng = np.random.default_rng(seed)
    for _ in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        c.line([(x, y), (x - 12, y + 70)], 5, taper=(0, 0))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    scenes = []
    # A: frame 0 - the face, mid "ah-", in a silent room
    a = Cartoon(W, PH, seed=341, boil=2.0); classroom(a)
    kid_sneeze(a, 720, 1500, 1.25, 'ah')
    a.letter('COMPLETELY', 720, 700, 120, fill='#ffffff', depth=(5, 6), depth_colour='#1a1a22', anchor='m')
    a.letter('QUIET', 720, 860, 150, fill=CYAN, depth=(6, 7), depth_colour='#0a3a48', anchor='m')
    scenes.append(('ah', a))
    # B: ACHOO - every worksheet takes off
    b = Cartoon(W, PH, seed=342, boil=2.0); classroom(b)
    kid_sneeze(b, 720, 1650, 0.8, 'choo')
    b.burst(720, 1900, 330, 120, '#ffffff', spikes=14, depth=0.25)
    rng = np.random.default_rng(7)
    for _ in range(26):
        sheet(b, rng.uniform(120, 1320), rng.uniform(620, 1350), rng.uniform(-60, 60), rng.uniform(0.9, 1.4))
    b.speed_lines((720, 1250), (720, 1350), angle=90, n=6, length=(100, 220))
    scenes.append(('choo', b))
    # C: the paper storm hits the fire alarm - sprinklers everywhere
    f = Cartoon(W, PH, seed=343, boil=2.0); classroom(f)
    f.shape(E(1080, 820, 150, 150), '#e0303a', shade=('#a01820', 8, 8), width=9)    # the alarm bell
    f.shape(E(1080, 820, 60, 60), '#f4efe0', width=6)
    f.pop_lines(1080, 820, 190, 290, [-150, -110, -70, -30, 10, 50])
    for sx in (300, 720):                                                       # sprinkler heads
        f.shape(R(sx - 30, 240, sx + 30, 320, 8), '#9aa4b2', width=6)
    rain(f, 80, 1360, 330, 2100, 140, 3)
    for kx, mood in ((330, 'wow'), (720, 'wow'), (1110, 'sleepy')):
        kid_small(f, kx, 1650, 0.95, mood)
    scenes.append(('sprinkle', f))
    # D: the whole school outside in raincoats
    o = Cartoon(W, PH, seed=344, boil=2.0)
    o.paper()
    o.fill(poly((0, 0), (W, 0), (W, PH), (0, PH)), '#9bb3c9', knock=False)
    o.shape(R(140, 560, 1300, 1450, 10), '#d4a373', shade=('#a87a4c', 10, 10), width=9)    # the school
    o.shape(poly((100, 600), (720, 280), (1340, 600)), '#b5483a', width=9)
    for wx in (300, 560, 880, 1140):
        o.shape(R(wx - 70, 800, wx + 70, 960, 6), '#bfe4f2', width=6)
    o.fill(poly((0, 1450), (W, 1450), (W, PH), (0, PH)), '#7cae5a', knock=False)
    o.line([(0, 1450), (W, 1450)], 8, taper=(0, 0))
    for row, (yy, ss) in enumerate(((1500, 0.6), (1780, 0.8))):
        for i in range(5 - row):
            kid_small(o, 180 + i * (270 + row * 60) + row * 90, yy, ss, 'sleepy' if (i + row) % 2 else 'smile', coat=True)
    rain(o, 0, W, 60, 2400, 160, 5)
    scenes.append(('outside', o))
    # E: the principal hands him a tissue... ah... ah...
    p = Cartoon(W, PH, seed=345, boil=2.0)
    p.paper()
    p.fill(poly((0, 0), (W, 0), (W, PH), (0, PH)), '#9bb3c9', knock=False)
    p.fill(poly((0, 2000), (W, 2000), (W, PH), (0, PH)), '#7cae5a', knock=False)
    p.line([(0, 2000), (W, 2000)], 8, taper=(0, 0))
    p.shape(R(880, 1050, 1280, 2000, 60), '#3f5a8a', shade=('#2c4166', 10, 10), width=9)   # the principal, tall
    p.shape(E(1080, 820, 170, 190), SKIN, shade=(SKIN_D, 8, 8), width=8)
    p.face(1080, 840, 190, 'smile')
    p.shape(E(1080, 680, 160, 60, a0=180, a1=360), '#8a8a8a', width=6)
    p.arm((900, 1250), (700, 1300), bend=0.2, width=7, hand=32)
    p.puff(650, 1280, 70, colour='#ffffff', bumps=5)                            # the tissue
    kid_sneeze(p, 420, 1450, 0.62, 'ah', coat=True)
    p.shape(E(420, 1300, 225, 140, a0=180, a1=360), COAT, shade=(COAT_D, 6, 6), width=7)   # hood over the hair
    rain(p, 0, W, 60, 1900, 90, 9)
    scenes.append(('tissue', p))
    for name, c in scenes:
        c.stage(name)
        c.save(str(out / f'{name}.png'), stages_dir=str(out / name))


EPISODE = dict(
    chapter='Bless You',
    title="The New Kid Sneezed ONCE. School Got EVACUATED. 🤣 #shorts",
    description="First day at a new school. A completely silent classroom. And then his nose started to tickle...\n\n"
                "An original animated story with our own characters. "
                "Illustrations painted with code (no photos), narration is synthetic.",
    tags=['school', 'funny story', 'sneeze', 'new kid', 'fire alarm', 'funny animation', 'cartoon',
          'school chaos', 'short story', 'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["Silent classroom. And the new kid had to sneeze.",
           "Achoo! Every worksheet in the room took off.",
           "The paper storm hit the fire alarm. Sprinklers. Everywhere.",
           "Five minutes later, the whole school stood outside in raincoats.",
           "The principal walked over and handed him a tissue.",
           "He said thank you. And then his nose started to tickle again."],
    say={'Achoo': 'Ah-choo'},
    gaps=[0.15, 0.4, 0.6, 0.6, 0.6, 0.6],
    tail=1.2,
    plates=[dict(stages=['ah/00_ah.png', 'choo/00_choo.png', 'sprinkle/00_sprinkle.png', 'outside/00_outside.png',
                         'tissue/00_tissue.png', 'ah/00_ah.png'],
                 show=[(0, 0), ('L1', 1), ('L2', 2), ('L3', 3), ('L4', 4), ('L5:tickle', 5)])],
    camera=[(0, 720, 1300, 2100), ('L0.end', 720, 1350, 2250),
            ('L1', 720, 1300, 2200), ('L1.end', 720, 1300, 2300),
            ('L2', 720, 1300, 2200), ('L2.end', 720, 1300, 2300),
            ('L3', 720, 1300, 2300), ('L3.end', 720, 1300, 2400),
            ('L4', 720, 1300, 2200), ('L4.end', 720, 1350, 2100),
            ('L5', 720, 1300, 2200), ('END', 720, 1300, 2100)],
    cards=[],
    caption=dict(y=0.86),
    stamps=[],
    music=dict(sections=[(0, 'L1', ['Cmaj9', 'Fmaj7'], dict(bright=(0.4, 0.45), ticks=True)),
                         ('L1', 'L4', ['Dm9', 'Esus', 'Cmaj9'], dict(bright=(0.5, 0.6), pulse=True, plucks=0.6)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.45, 0.4), plucks=0.5))],
               events=[('L1', 'impact', dict(level=0.5)), ('L1:worksheet', 'whoosh', dict(level=0.6)),
                       ('L2:sprinklers', 'impact', dict(level=0.35))]),
)
