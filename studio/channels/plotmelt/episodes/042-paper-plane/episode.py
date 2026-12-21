"""PlotMelt #042 — SCHOOL CHAOS #4 (own story): one kid throws one paper plane. It never comes down.
Escalation: it circles the class and the teacher has to duck -> it flies into the hallway, the janitor waves it in with
two mops like an airport marshaller -> the loudspeaker clears "Flight Homework" for landing and the whole school lines
the hallway as a runway -> it lands on the teacher's desk; she unfolds it: his homework, late by forty minutes.
Frame 0: the kid's face huge with the plane, painted phrase "JUST ONE THROW" (ONE in yellow). Loop back to the kid.
Hand-inked cartoon (claude-drawing-skill: cartoon). Original characters only."""
from pathlib import Path
import numpy as np
from cartoon import Cartoon

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
SKIN, SKIN_D, HAIR, HAIR_D = '#f2c9a0', '#d9a67a', '#d9622b', '#a8431a'
HOOD, HOOD_D = '#2f7fd0', '#1f5a99'
PAPER, PAPER_D, INKB = '#ffffff', '#c9d6e8', '#1a1a22'
YEL = '#ffd23a'


def poly(*p): return Cartoon.densify(np.array(p, np.float32), 8)


def room(c, wall, floor, y=1750):
    c.paper()
    c.fill(poly((0, 0), (W, 0), (W, PH), (0, PH)), wall, knock=False)
    c.fill(poly((0, y), (W, y), (W, PH), (0, PH)), floor, knock=False)
    c.line([(0, y), (W, y)], 8, taper=(0, 0))


def plane(c, x, y, s, rot=0):
    """paper dart flying to the right (rot in degrees, counter-clockwise)"""
    def P(*pts):
        q = Cartoon.place(np.array(pts, np.float32), x, y, s, rot)
        return Cartoon.densify(q, 6) if len(q) > 2 else q
    c.shape(P((-230, -60), (260, 0), (-150, 40)), PAPER, width=8)                  # far wing
    c.shape(P((-150, 40), (260, 0), (-120, 130)), PAPER_D, width=8)                # keel
    c.shape(P((-280, 90), (260, 0), (-150, 40)), PAPER, width=8)                   # near wing
    for k in (0.3, 0.55):                                                          # ruled worksheet lines
        c.line(P((-215 + 330 * k, 66 - 45 * k), (-130 + 260 * k, 38 - 22 * k)), 4, rough=False)


def hair(c, x, y, s):
    c.shape(E(x, y - 110 * s, 320 * s, 260 * s, a0=180, a1=360), HAIR, shade=(HAIR_D, 8, 8), width=8)
    for k in range(5):
        hx = x + (-230 + k * 115) * s
        c.shape(poly((hx - 80 * s, y - 280 * s), (hx + 20 * s, y - 440 * s), (hx + 90 * s, y - 270 * s)), HAIR, width=7)
    c.fill(E(x, y - 200 * s, 270 * s, 120 * s), HAIR)


def kid_big(c, x, y, s=1.0, mood='grin'):
    c.shape(E(x, y + 560 * s, 400 * s, 260 * s), HOOD, shade=(HOOD_D, 10, 10), width=9)
    c.shape(E(x, y, 310 * s, 330 * s), SKIN, shade=(SKIN_D, 12, 12), width=9)
    for sx in (-1, 1): c.shape(E(x + sx * 312 * s, y + 20 * s, 50 * s, 80 * s), SKIN, width=7)
    hair(c, x, y, s)
    c.face(x, y + 50 * s, 430 * s, mood)


def kid_small(c, x, y, s=1.0, mood='happy', col=(HOOD, HOOD_D), hc=HAIR, torch=0):
    if torch:                                                                       # raised torch with a light cone
        c.shape(R(x + torch * 170 * s - 22 * s, y - 150 * s, x + torch * 170 * s + 22 * s, y - 20 * s, 8), '#3a3a46', width=5)
        c.fill(poly((x + torch * 170 * s - 22 * s, y - 150 * s), (x + torch * 170 * s + 22 * s, y - 150 * s),
                    (x + torch * 230 * s + 60 * s, y - 420 * s), (x + torch * 230 * s - 100 * s, y - 420 * s)), '#fff2a0')
        c.arm((x + torch * 90 * s, y + 180 * s), (x + torch * 170 * s, y + 0 * s), bend=0.2 * torch, width=6, hand=24 * s)
    c.shape(R(x - 110 * s, y + 120 * s, x + 110 * s, y + 420 * s, 50), col[0], shade=(col[1], 8, 8), width=7)
    c.shape(E(x, y, 130 * s, 140 * s), SKIN, shade=(SKIN_D, 8, 8), width=7)
    c.shape(E(x, y - 50 * s, 138 * s, 105 * s, a0=180, a1=360), hc, width=6)
    c.face(x, y + 25 * s, 160 * s, mood)


def teacher(c, x, y, s=1.0, mood='wow'):
    c.shape(R(x - 210 * s, y + 220 * s, x + 210 * s, y + 900 * s, 80), '#1f9a80', shade=('#136b58', 10, 10), width=9)
    c.shape(E(x, y - 250 * s, 100 * s, 90 * s), '#6a6a78', width=7)                # bun
    c.shape(E(x, y, 210 * s, 230 * s), SKIN, shade=(SKIN_D, 10, 10), width=9)
    c.shape(E(x, y - 70 * s, 220 * s, 170 * s, a0=180, a1=360), '#6a6a78', width=7)
    c.face(x, y + 40 * s, 260 * s, mood)
    for sx in (-1, 1): c.outline(E(x + sx * 78 * s, y + 20 * s, 66 * s, 62 * s), 7)     # glasses
    c.line([(x - 14 * s, y + 20 * s), (x + 14 * s, y + 20 * s)], 7)


def janitor(c, x, y, s=1.0):
    for sx in (-1, 1):                                                                # two mops, crossed out wide
        hx, hy = x + sx * 310 * s, y + 60 * s
        tx, ty = x + sx * 400 * s, y - 420 * s
        c.line([(hx - sx * 50 * s, hy + 170 * s), (tx, ty)], 20 * s, taper=(0, 0))
        for k in range(5):
            c.shape(E(tx + (k - 2) * 38 * s, ty - 50 * s - (2 - abs(k - 2)) * 22 * s, 32 * s, 90 * s), '#ffffff', width=6)
        c.shape(R(tx - 95 * s, ty - 10 * s, tx + 95 * s, ty + 40 * s, 10), '#e0485a', width=6)
        c.arm((x + sx * 190 * s, y + 330 * s), (hx, hy), bend=-0.2 * sx, width=8, hand=44 * s)
    c.shape(R(x - 230 * s, y + 220 * s, x + 230 * s, y + 950 * s, 80), '#5a7a9a', shade=('#3d566f', 10, 10), width=9)
    c.shape(R(x - 130 * s, y + 420 * s, x + 130 * s, y + 940 * s, 20), '#3d566f', width=7)
    c.shape(E(x, y, 210 * s, 220 * s), '#c98f66', shade=('#a86f48', 10, 10), width=9)
    c.shape(E(x, y - 90 * s, 215 * s, 150 * s, a0=180, a1=360), '#e0485a', width=8)      # cap
    c.shape(R(x - 60 * s, y - 120 * s, x + 270 * s, y - 80 * s, 16), '#b02f40', width=7)
    for sx in (-1, 1): c.shape(E(x + sx * 222 * s, y + 10 * s, 52 * s, 72 * s), YEL, width=7)   # ear protection
    c.face(x, y + 50 * s, 250 * s, 'grin')


def lockers(c, y0, y1, xs, col, col_d):
    for x in xs:
        c.shape(R(x, y0, x + 170, y1, 8), col, shade=(col_d, 6, 6), width=6)
        for k in range(3): c.line([(x + 45, y0 + 70 + k * 30), (x + 125, y0 + 70 + k * 30)], 5, rough=False)


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    sc = []
    # A: frame 0 - the kid's face huge, the plane in his hand
    a = Cartoon(W, PH, seed=421, boil=2.0); room(a, '#8fd3c4', '#e8b878', 2100)
    kid_big(a, 640, 1480, 1.25)
    a.arm((930, 2130), (1090, 1960), bend=0.3, width=9, hand=70)
    plane(a, 1030, 1870, 1.05, 18)
    a.letter('JUST', 370, 560, 150, fill='#ffffff', depth=(6, 7), depth_colour=INKB, anchor='m')
    a.letter('ONE', 900, 560, 200, fill=YEL, depth=(7, 8), depth_colour='#a8431a', anchor='m')
    a.letter('THROW', 720, 770, 160, fill='#ffffff', depth=(6, 7), depth_colour=INKB, anchor='m')
    sc.append(('one', a))
    # B: the plane circles the classroom; the teacher ducks
    b = Cartoon(W, PH, seed=422, boil=2.0); room(b, '#ffe2a8', '#c98f5a', 1900)
    b.shape(R(140, 760, 1300, 1380, 16), '#2f6a52', shade=('#1f4a38', 10, 10), width=14)       # board
    b.note('2 + 2 = ?', 330, 950, 90, colour='#ffffff')
    t = np.linspace(-0.4, 5.2, 60)                                                             # loop trail
    b.line(np.stack([720 + 520 * np.cos(t), 1130 + 210 * np.sin(t)], 1), 9, taper=(40, 10))
    plane(b, 980, 960, 1.35, 12)
    teacher(b, 640, 1700, 1.15, 'wow')
    b.shape(R(60, 2060, 1380, PH + 20, 20), '#a8652f', shade=('#7d4820', 10, 10), width=9)     # her desk, she ducks behind it
    for sx in (-1, 1): b.shape(E(640 + sx * 330, 2060, 80, 60), SKIN, width=8)                 # hands on the edge
    b.shape(E(1190, 1980, 70, 80), '#e0485a', width=7)                                         # apple
    b.speed_lines((640, 960), (560, 1060), angle=0, n=5, length=(80, 150))
    sc.append(('duck', b))
    # C: hallway - the janitor waves it in with two mops
    j = Cartoon(W, PH, seed=423, boil=2.0); room(j, '#bfe0f2', '#e6d3ae', 2050)
    lockers(j, 1050, 2050, (20, 200, 1070, 1250), '#7a9ad0', '#5a76a8')
    janitor(j, 720, 1500, 1.15)
    plane(j, 700, 800, 1.5, -10)
    j.speed_lines((360, 720), (340, 860), angle=0, n=5, length=(90, 170))
    sc.append(('mops', j))
    # D: loudspeaker
    l = Cartoon(W, PH, seed=424, boil=2.0); room(l, '#e0485a', '#b02f40', 2560)
    star = [(720 + 690 * k * np.cos(t), 1360 + 700 * k * np.sin(t)) for t, k in
            zip(np.linspace(0, 2 * np.pi, 36, endpoint=False), (1, 0.8) * 18)]
    l.shape(poly(*star), '#ff8a5a', width=9)
    l.shape(R(660, 1500, 780, 1900, 20), '#5a5a68', width=9)
    l.shape(poly((470, 1240), (1130, 890), (1130, 1710), (470, 1420)), '#d8dde6', shade=('#9aa4b2', 12, 12), width=11)
    l.shape(E(1130, 1300, 130, 410), '#7d8796', width=11)
    l.shape(E(1140, 1300, 70, 230), '#4a5260', width=8)
    l.shape(R(330, 1230, 480, 1430, 24), '#5a6472', width=10)
    l.pop_lines(1150, 1300, 180, 270, (-40, -20, 0, 20, 40), width=12)
    l.letter('FLIGHT', 720, 520, 170, fill='#ffffff', depth=(6, 7), depth_colour=INKB, anchor='m')
    l.letter('HOMEWORK', 720, 720, 170, fill=YEL, depth=(6, 7), depth_colour=INKB, anchor='m')
    sc.append(('speaker', l))
    # E: the whole school is a runway
    r = Cartoon(W, PH, seed=425, boil=2.0); room(r, '#35427a', '#4a5270', 1050)
    r.fill(poly((610, 1050), (830, 1050), (1330, PH), (110, PH)), '#2a2f48', knock=False)
    for k in range(5):
        y0 = 1130 + 90 * k * (1 + k * 0.42); h = 40 + 34 * k; w0 = 12 + 9 * k
        r.shape(poly((720 - w0, y0), (720 + w0, y0), (720 + w0 * 1.3, y0 + h), (720 - w0 * 1.3, y0 + h)), '#ffffff', width=4)
    cols = ((HOOD, HOOD_D), ('#e0485a', '#b02f40'), ('#1f9a80', '#136b58'), ('#f2a83a', '#c27c1a'))
    hcs = (HAIR, '#4a2e1f', '#f2d06a', '#2b2b33')
    for k, (y, s, dx) in enumerate(((1130, 0.42, 250), (1330, 0.62, 340), (1640, 0.88, 440), (2080, 1.2, 540))):
        for sx in (-1, 1):
            kid_small(r, 720 + sx * dx, y, s, ('grin', 'wow', 'happy', 'grin')[(k + (sx > 0)) % 4], cols[(k + (sx > 0) * 2) % 4],
                      hcs[(k * 2 + (sx > 0)) % 4], torch=-sx)
    plane(r, 700, 760, 1.6, -14)
    r.speed_lines((330, 700), (300, 850), angle=0, n=5, length=(90, 170))
    sc.append(('runway', r))
    # F: unfolded on the desk: his homework
    f = Cartoon(W, PH, seed=426, boil=2.0); room(f, '#ffe2a8', '#a8652f', 1950)
    teacher(f, 720, 960, 1.15, 'sleepy')
    f.shape(Cartoon.place(R(-430, -480, 430, 480, 10), 720, 1800, 1.0, 4), PAPER, shade=(PAPER_D, 10, 10), width=10)
    f.line([(560, 1330), (890, 2270)], 4, rough=False); f.line([(900, 1350), (520, 2250)], 4, rough=False)       # fold creases
    f.note('MY HOMEWORK', 720, 1510, 86, colour='#1f5a99', anchor='m', rot=4)
    for k in range(3): f.line([(400, 1650 + k * 90), (1040, 1605 + k * 90)], 6, rough=False)
    for sx in (-1, 1): f.shape(E(720 + sx * 430, 1790 - sx * 30, 85, 70), SKIN, width=8)
    sc.append(('sheet', f))
    for name, c in sc:
        c.stage(name)
        if name == 'sheet':
            c.letter('LATE!', 720, 2080, 230, fill='#e0485a', depth=(8, 9), depth_colour=INKB, anchor='m', rot=8)
            c.stage('late')
        c.save(str(out / f'{name}.png'), stages_dir=str(out / name))


EPISODE = dict(
    chapter='Flight Homework',
    title="My Paper Plane Flew ONCE. Now It Needs a RUNWAY. 🤣 #shorts",
    description="Just one throw. Then the janitor picked up two mops, and the whole school became a runway...\n\n"
                "An original animated story with our own characters. "
                "Illustrations painted with code (no photos), narration is synthetic.",
    tags=['paper plane', 'funny story', 'school', 'homework', 'teacher', 'funny animation', 'cartoon',
          'school chaos', 'janitor', 'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["I threw one paper plane. Just once.",
           "It never came down. My teacher had to duck.",
           "It flew into the hallway. The janitor waved it in with two mops.",
           "Then the loudspeaker: Flight Homework, cleared for landing.",
           "So the whole school became a runway.",
           "It landed on my teacher's desk. She unfolded it. My homework.",
           "Late, she said. By forty minutes."],
    display=[(6, 'forty', '40')],
    gaps=[0.15, 0.35, 0.35, 0.4, 0.4, 0.45, 0.45],
    tail=1.2,
    plates=[dict(stages=['one/00_one.png', 'duck/00_duck.png', 'mops/00_mops.png', 'speaker/00_speaker.png',
                         'runway/00_runway.png', 'sheet/00_sheet.png', 'sheet/01_late.png'],
                 show=[(0, 0), ('L1', 1), ('L2', 2), ('L3', 3), ('L4', 4), ('L5', 5), ('L6', 6), ('L6.end+0.6', 0)])],
    camera=[(0, 720, 1330, 2300), ('L0.end', 720, 1330, 2450),
            ('L1', 760, 1300, 2100), ('L1.end', 720, 1450, 2300),
            ('L2', 720, 1250, 2200), ('L2.end', 720, 1350, 2400),
            ('L3', 720, 1250, 2200), ('L3.end', 720, 1250, 2350),
            ('L4', 720, 1350, 2300), ('L4.end', 720, 1340, 2400),
            ('L5', 720, 1370, 2340), ('L5.end', 720, 1540, 1950),
            ('L6', 720, 1540, 1950), ('L6.end+0.4', 720, 1480, 2100), ('L6.end+0.6', 720, 1330, 2300), ('END', 720, 1330, 2300)],
    cards=[],
    caption=dict(y=0.88),
    stamps=[],
    music=dict(sections=[(0, 'L1', ['Cmaj9', 'Fmaj7'], dict(bright=(0.4, 0.45), ticks=True)),
                         ('L1', 'L5', ['Dm9', 'Esus', 'Cmaj9'], dict(bright=(0.5, 0.65), pulse=True, plucks=0.6)),
                         ('L5', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.45, 0.4), plucks=0.5))],
               events=[('L0:threw', 'whoosh', dict(level=0.5)), ('L1', 'whoosh', dict(level=0.6)),
                       ('L4', 'whoosh', dict(level=0.6)), ('L6:late', 'impact', dict(level=0.5))]),
)
