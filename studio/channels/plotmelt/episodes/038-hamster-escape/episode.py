"""PlotMelt #038 — SCHOOL CHAOS #2 (own story): Mia opens the class hamster's cage door one tiny crack.
Escalation: Peanut is gone -> the whole class searches under the desks -> by lunch the whole school has flashlights and
the janitor brings a net -> the principal finds Peanut asleep in his own hat... lifts it to show everyone: empty again
(loop to frame 0). Frame 0: Mia's face huge + the cage with the door ajar, one painted phrase "ONE TINY DOOR"
(TINY in cyan). Hand-inked cartoon (claude-drawing-skill: cartoon). Original characters only."""
from pathlib import Path
import numpy as np
from cartoon import Cartoon

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
WALL, FLOOR, BOARD = '#f4e3b5', '#c98a4a', '#2f6b4f'
SKIN, SKIN_D, HAIR = '#f2c9a0', '#d9a67a', '#7a3b1f'
SHIRT, SHIRT_D = '#3f8fd8', '#2a6aa8'
CYAN = '#18c6e8'
HAM, HAM_D, BELLY = '#e8a04a', '#c07a2a', '#fff3dc'
DESK, DESK_D = '#b9773c', '#8a5426'
SUIT, SUIT_D = '#3f5a8a', '#2c4166'
HAT, HAT_D = '#5a4636', '#3e2f22'


def poly(*p): return np.array(p, np.float32)


def classroom(c, board=True):
    c.paper()
    c.fill(poly((0, 0), (W, 0), (W, PH), (0, PH)), WALL, knock=False)
    if board:
        c.shape(R(120, 380, 1320, 1000, 18), BOARD, shade=('#245540', 8, 8), width=9)
    c.fill(poly((0, 2150), (W, 2150), (W, PH), (0, PH)), FLOOR, knock=False)
    c.line([(0, 2150), (W, 2150)], 8, taper=(0, 0))


def hamster(c, x, y, s=1.0, mood='smile'):
    for sx in (-1, 1):
        c.shape(E(x + sx * 70 * s, y - 85 * s, 30 * s, 30 * s), HAM, shade=(HAM_D, 4, 4), width=5)        # ears
    c.shape(E(x, y, 120 * s, 100 * s), HAM, shade=(HAM_D, 8, 8), width=6)
    c.shape(E(x, y + 40 * s, 70 * s, 50 * s), BELLY, width=4)
    c.face(x, y - 10 * s, 95 * s, mood)


def cage(c, x0, y0, x1, y1, door_open=True):
    c.shape(R(x0 - 20, y1 - 30, x1 + 20, y1 + 30, 10), '#e0485a', shade=('#b02f40', 6, 6), width=7)     # tray
    for xx in np.linspace(x0, x1, 9):
        c.line([(xx, y0), (xx, y1 - 30)], 6, taper=(0, 0))
    c.line([(x0, y0), (x1, y0)], 8, taper=(0, 0))
    c.shape(E((x0 + x1) / 2, y0, (x1 - x0) / 2, 90, a0=180, a1=360), '#c9ced8', width=7)               # dome
    if door_open:                                       # the tiny door, swung out a crack
        dx = x0 + (x1 - x0) * 0.62
        c.shape(poly((dx, y1 - 200), (dx + 150, y1 - 230), (dx + 150, y1 - 60), (dx, y1 - 40)), '#dfe3ea', width=6)


def kid_big(c, x, y, s=1.0, mood='wow'):
    c.shape(E(x, y + 520 * s, 340 * s, 220 * s), SHIRT, shade=(SHIRT_D, 10, 10), width=9)
    for sx in (-1, 1):                                                               # pigtails
        c.shape(E(x + sx * 330 * s, y - 40 * s, 80 * s, 140 * s), HAIR, width=7)
    c.shape(E(x, y, 300 * s, 330 * s), SKIN, shade=(SKIN_D, 12, 12), width=9)
    c.shape(E(x, y - 150 * s, 290 * s, 170 * s, a0=180, a1=360), HAIR, width=8)
    c.face(x, y + 40 * s, 420 * s, mood)


def kid_small(c, x, y, s=1.0, mood='wow', crouch=False, torch=False):
    if crouch:
        c.shape(R(x - 140 * s, y + 90 * s, x + 140 * s, y + 260 * s, 60), SHIRT, shade=(SHIRT_D, 8, 8), width=7)
    else:
        c.shape(R(x - 110 * s, y + 120 * s, x + 110 * s, y + 420 * s, 50), SHIRT, shade=(SHIRT_D, 8, 8), width=7)
    c.shape(E(x, y, 130 * s, 140 * s), SKIN, shade=(SKIN_D, 8, 8), width=7)
    c.shape(E(x, y - 70 * s, 125 * s, 70 * s, a0=180, a1=360), HAIR, width=6)
    c.face(x, y + 20 * s, 150 * s, mood)
    if torch:
        c.shape(R(x + 120 * s, y + 160 * s, x + 260 * s, y + 220 * s, 12), '#3a3a44', width=6)
        c.fill(poly((x + 260 * s, y + 170 * s), (x + 620 * s, y + 40 * s), (x + 620 * s, y + 360 * s),
                    (x + 260 * s, y + 210 * s)), '#fff4a8', knock=False)


def desk(c, x, y, w=420):
    c.shape(R(x - w / 2, y, x + w / 2, y + 50, 8), DESK, shade=(DESK_D, 6, 6), width=7)
    for sx in (-1, 1):
        c.shape(R(x + sx * (w / 2 - 40) - 15, y + 50, x + sx * (w / 2 - 40) + 15, y + 300, 6), DESK_D, width=6)


def principal(c, x, y, mood='smile', hat_up=False, hamster_in=True):
    c.shape(R(x - 220, y + 230, x + 220, y + 1100, 60), SUIT, shade=(SUIT_D, 10, 10), width=9)
    c.shape(E(x, y, 190, 210), SKIN, shade=(SKIN_D, 8, 8), width=8)
    c.face(x, y + 20, 210, mood)
    c.shape(E(x, y - 150, 170, 60, a0=180, a1=360), '#8a8a8a', width=6)
    hx, hy = (x + 330, y - 260) if hat_up else (x + 360, y + 420)
    c.arm((x + 200, y + 400), (hx - 40, hy + 120), bend=0.2, width=7, hand=30)
    if hat_up:                                    # the hat lifted high, upside down: nothing inside
        c.shape(R(hx - 170, hy - 20, hx + 170, hy + 20, 10), HAT, width=7)
        c.shape(R(hx - 110, hy + 20, hx + 110, hy + 220, 30), HAT, shade=(HAT_D, 8, 8), width=8)
    else:                                         # the hat held upside down like a bowl, Peanut asleep inside
        if hamster_in:
            hamster(c, hx, hy - 80, 0.95, 'sleepy')
        c.shape(R(hx - 150, hy - 10, hx + 150, hy + 170, 40), HAT, shade=(HAT_D, 8, 8), width=8)
        c.shape(R(hx - 200, hy - 30, hx + 200, hy + 10, 10), HAT, width=7)


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    scenes = []
    # A: frame 0 - Mia's face huge, the cage door open a crack, Peanut peeking out
    a = Cartoon(W, PH, seed=381, boil=2.0); classroom(a, board=False)
    a.letter('ONE', 720, 560, 130, fill='#ffffff', depth=(5, 6), depth_colour='#1a1a22', anchor='m')
    a.letter('TINY', 720, 720, 170, fill=CYAN, depth=(6, 7), depth_colour='#0a3a48', anchor='m')
    a.letter('DOOR', 720, 890, 130, fill='#ffffff', depth=(5, 6), depth_colour='#1a1a22', anchor='m')
    kid_big(a, 470, 1400, 0.85, 'wow')
    cage(a, 800, 1500, 1230, 1980)
    hamster(a, 1080, 1860, 0.6, 'smile')
    scenes.append(('door', a))
    # B: the class searches under every desk
    b = Cartoon(W, PH, seed=382, boil=2.0); classroom(b)
    b.letter('?', 720, 640, 260, fill='#ffffff', depth=(6, 7), depth_colour='#1a1a22', anchor='m')
    for i, (dx, dy) in enumerate(((330, 1280), (1110, 1280), (330, 1820), (1110, 1820))):
        desk(b, dx, dy)
        kid_small(b, dx + (90 if i % 2 else -90), dy + 140, 0.7, 'wow', crouch=True)
    cage(b, 600, 1050, 840, 1240)
    scenes.append(('search', b))
    # C: by lunch, the whole school with flashlights, the janitor with a net
    f = Cartoon(W, PH, seed=383, boil=2.0)
    f.paper()
    f.fill(poly((0, 0), (W, 0), (W, PH), (0, PH)), '#2c3550', knock=False)            # dark hallway
    for lx in (200, 620, 1040):
        f.shape(R(lx, 500, lx + 200, 1400, 10), '#3c4766', width=7)                     # lockers
    f.fill(poly((0, 2050), (W, 2050), (W, PH), (0, PH)), '#5b4a3a', knock=False)
    f.line([(0, 2050), (W, 2050)], 8, taper=(0, 0))
    for i, x in enumerate((200, 520)):
        kid_small(f, x, 1500 - i * 80, 0.75, 'wow', torch=True)
    # the janitor, tall, holding a net high
    f.shape(R(920, 1250, 1200, 2050, 50), '#5f8a4a', shade=('#476b36', 8, 8), width=8)
    f.shape(E(1060, 1080, 150, 165), SKIN, shade=(SKIN_D, 8, 8), width=8)
    f.face(1060, 1100, 170, 'wow')
    f.shape(E(1060, 940, 160, 60, a0=180, a1=360), '#e0485a', width=6)                  # cap
    f.arm((1180, 1420), (1150, 1000), bend=0.2, width=7, hand=26)
    f.line([(1150, 1100), (1150, 620)], 12, taper=(0, 0))
    f.shape(E(1150, 520, 130, 110), '#e8e8f0', width=6)
    f.hatch(E(1150, 520, 130, 110), angle=45, spacing=22)
    scenes.append(('hallway', f))
    # D: the principal finds Peanut asleep in his own hat
    p = Cartoon(W, PH, seed=384, boil=2.0); classroom(p)
    principal(p, 560, 1050, 'happy', hat_up=False)
    p.sparkle(1050, 1250, 40); p.sparkle(820, 1380, 28)
    scenes.append(('hat', p))
    # E: he lifts the hat to show everyone... empty again
    e = Cartoon(W, PH, seed=385, boil=2.0); classroom(e)
    principal(e, 560, 1150, 'wow', hat_up=True, hamster_in=False)
    for i, x in enumerate((180, 420, 1180)):
        kid_small(e, x, 1900, 0.55, 'wow')
    e.pop_lines(890, 900, 150, 250, [-160, -120, -60, -20])
    scenes.append(('empty', e))
    for name, c in scenes:
        c.stage(name)
        c.save(str(out / f'{name}.png'), stages_dir=str(out / name))


EPISODE = dict(
    chapter='The Tiny Door',
    title="The Hamster Got Out ONCE. The Whole School Is LOOKING. 🤣 #shorts",
    description="One tiny crack in a cage door. One very small hamster named Peanut. And one very big search...\n\n"
                "An original animated story with our own characters. "
                "Illustrations painted with code (no photos), narration is synthetic.",
    tags=['school', 'funny story', 'class hamster', 'hamster escape', 'principal', 'funny animation', 'cartoon',
          'school chaos', 'short story', 'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["Mia opened the hamster cage. Just a tiny crack.",
           "Peanut was gone. The whole class searched under every desk.",
           "By lunch, the whole school had flashlights. The janitor brought a net.",
           "Then the principal found Peanut, asleep in his own hat.",
           "He lifted the hat to show everyone. It was empty again."],
    gaps=[0.15, 0.4, 0.6, 0.6, 0.6],
    tail=1.2,
    plates=[dict(stages=['door/00_door.png', 'search/00_search.png', 'hallway/00_hallway.png', 'hat/00_hat.png',
                         'empty/00_empty.png', 'door/00_door.png'],
                 show=[(0, 0), ('L1', 1), ('L2', 2), ('L3', 3), ('L4', 4), ('L4:empty', 5)])],
    camera=[(0, 720, 1300, 2100), ('L0.end', 720, 1350, 2250),
            ('L1', 720, 1300, 2200), ('L1.end', 720, 1300, 2300),
            ('L2', 720, 1300, 2200), ('L2.end', 720, 1300, 2300),
            ('L3', 720, 1300, 2200), ('L3.end', 720, 1350, 2100),
            ('L4', 720, 1300, 2200), ('END', 720, 1300, 2100)],
    cards=[],
    caption=dict(y=0.86),
    stamps=[],
    music=dict(sections=[(0, 'L1', ['Cmaj9', 'Fmaj7'], dict(bright=(0.4, 0.45), ticks=True)),
                         ('L1', 'L3', ['Dm9', 'Esus', 'Cmaj9'], dict(bright=(0.5, 0.6), pulse=True, plucks=0.6)),
                         ('L3', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.45, 0.4), plucks=0.5))],
               events=[('L1', 'whoosh', dict(level=0.5)), ('L3:asleep', 'chime', dict(f=880.0)),
                       ('L4:empty', 'impact', dict(level=0.5))]),
)
