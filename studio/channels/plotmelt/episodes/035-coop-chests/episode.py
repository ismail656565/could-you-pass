"""PlotMelt #035 — GAME-TROPE #7, CO-OP sub-type: "When your co-op partner opens every chest first" (original meme).
Own characters: Sir Bun (round-faced little knight) and NEW co-op partner Wick (a fast little knight with a lantern head).
One dungeon plate, five stages: Wick snatches chest #1 in front of Bun -> chests #2 and #3, Bun's hand always late ->
a giant golden chest, Bun dives first -> it's a mimic, gulp (cartoon, no gore) -> Wick opens the mimic like a chest and
pulls out Bun + loot. Permanent white top card = the only on-screen text besides captions.
Hand-inked cartoon (claude-drawing-skill: cartoon)."""
from pathlib import Path
import numpy as np
from cartoon import Cartoon

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
WALL, FLOOR = '#7d7bb8', '#8a6a4a'
BUN, BUN_D = '#f6d7a4', '#dcb47a'
STEEL, STEEL_D = '#c3ccd8', '#97a2b3'
PLUME = '#e0485a'
LAMP, LAMP_D, FLAME = '#f2b838', '#c98f1c', '#fff3a6'
CRY, CRY_D, CRY_GLOW = '#5fe3ff', '#2fa9d6', '#c8f6ff'
BOSS, BOSS_D = '#9a4fd0', '#713a9e'
HP, HP_D = '#4fd65a', '#2f9a3a'
SKY, GRASS = '#9fd8f2', '#6cc05a'
WOOD, WOOD_D = '#c98a4a', '#9a6430'


def poly(*p): return np.array(p, np.float32)


def hall(c):
    c.paper()
    c.fill(poly((0, 0), (W, 0), (W, PH), (0, PH)), WALL, knock=False)
    for y in range(500, 2100, 200):                                             # stone courses
        c.line([(0, y), (W, y)], 4, taper=(0, 0))
        off = 0 if (y // 200) % 2 else 120
        for x in range(off, W, 240):
            c.line([(x, y), (x, y + 200)], 4, taper=(0, 0))
    c.fill(poly((0, 2100), (W, 2100), (W, PH), (0, PH)), FLOOR, knock=False)
    c.line([(0, 2100), (W, 2100)], 8, taper=(0, 0))


def sir_bun(c, x, y, mood='smile', s=1.0, sword=True, spoon=False):
    c.shape(E(x, y + 260 * s, 130 * s, 150 * s), STEEL, shade=(STEEL_D, 8, 8), width=8)   # armour body
    for sx in (-1, 1):
        c.shape(R(x + sx * 70 * s - 35 * s, y + 380 * s, x + sx * 70 * s + 35 * s, y + 520 * s, 16), STEEL_D, width=6)
    if sword:
        c.line([(x + 140 * s, y + 220 * s), (x + 250 * s, y + 20 * s)], 16 * s, taper=(0, 4))
        c.line([(x + 110 * s, y + 210 * s), (x + 175 * s, y + 245 * s)], 14 * s, taper=(0, 0))
    if spoon:                                                                   # the wooden spoon
        c.line([(x + 140 * s, y + 240 * s), (x + 230 * s, y + 40 * s)], 14 * s, taper=(0, 0))
        c.shape(E(x + 245 * s, y + 0 * s, 42 * s, 60 * s, rot=25), WOOD, shade=(WOOD_D, 5, 5), width=6)
    c.shape(E(x, y, 200 * s, 170 * s), BUN, shade=(BUN_D, 10, 10), width=8)    # the bun face
    c.shape(poly((x - 200 * s, y - 20 * s), (x - 170 * s, y - 120 * s), (x - 80 * s, y - 175 * s),
                 (x + 80 * s, y - 175 * s), (x + 170 * s, y - 120 * s), (x + 200 * s, y - 20 * s),
                 (x + 120 * s, y - 70 * s), (x - 120 * s, y - 70 * s)), STEEL, shade=(STEEL_D, 6, 6), width=8)
    c.shape(poly((x - 20 * s, y - 170 * s), (x - 60 * s, y - 320 * s), (x + 60 * s, y - 300 * s),
                 (x + 30 * s, y - 170 * s)), PLUME, width=7)
    c.face(x, y + 30 * s, 210 * s, mood)


GOLD, GOLD_D, CHEST, CHEST_D = '#f5c431', '#c9931a', '#b8733a', '#8a5226'
MIMIC_IN, TEETH = '#5a1a2a', '#fffbea'


def wick(c, x, y, mood='happy', s=1.0, zoom=False):
    """our co-op partner: small steel knight body, lantern head"""
    c.shape(E(x, y + 300 * s, 110 * s, 120 * s), STEEL, shade=(STEEL_D, 8, 8), width=8)
    for sx in (-1, 1):
        c.shape(R(x + sx * 55 * s - 28 * s, y + 390 * s, x + sx * 55 * s + 28 * s, y + 500 * s, 14), STEEL_D, width=6)
    lantern(c, x, y, mood, s)
    if zoom:
        c.speed_lines((x + 200 * s, y - 100 * s), (x + 200 * s, y + 400 * s), angle=0, n=5, length=(120, 260))


def chest(c, x, y, s=1.0, gold=False):
    body, dark = (GOLD, GOLD_D) if gold else (CHEST, CHEST_D)
    c.shape(R(x - 200 * s, y - 40 * s, x + 200 * s, y + 200 * s, 16), body, shade=(dark, 10, 10), width=8)
    c.shape(E(x, y - 40 * s, 200 * s, 120 * s, a0=180, a1=360), body, shade=(dark, 8, 8), width=8)
    for bx in (-120, 120):
        c.shape(R(x + bx * s - 22 * s, y - 150 * s, x + bx * s + 22 * s, y + 200 * s, 6), dark, width=6)
    c.shape(R(x - 38 * s, y - 20 * s, x + 38 * s, y + 60 * s, 10), '#f4efe0', width=6)
    if gold:
        for dx, dy in ((-260, -200), (250, -160), (0, -300)):
            c.sparkle(x + dx * s, y + dy * s, 40 * s, '#fff3a6')


def mimic(c, x, y, s=1.0, lid=0.55, legs=True):
    """the golden chest with its mouth open: teeth, tongue, two eyes on the lid"""
    c.shape(R(x - 200 * s, y - 40 * s, x + 200 * s, y + 200 * s, 16), GOLD, shade=(GOLD_D, 10, 10), width=8)
    c.fill(R(x - 175 * s, y - 40 * s, x + 175 * s, y + 40 * s, 10), MIMIC_IN, knock=False)
    top = y - 40 * s - 330 * s * lid
    c.shape(poly((x - 210 * s, y - 60 * s), (x + 210 * s, y - 60 * s), (x + 200 * s, top), (x - 200 * s, top - 40 * s)),
            GOLD, shade=(GOLD_D, 8, 8), width=8)
    c.fill(poly((x - 190 * s, y - 70 * s), (x + 190 * s, y - 70 * s), (x + 180 * s, top + 60 * s), (x - 180 * s, top + 30 * s)),
           MIMIC_IN, knock=False)
    for i in range(6):                                                         # teeth, top + bottom
        tx = x - 160 * s + i * 64 * s
        c.shape(poly((tx, y - 40 * s), (tx + 54 * s, y - 40 * s), (tx + 27 * s, y - 110 * s)), TEETH, width=5)
        c.shape(poly((tx, y - 70 * s), (tx + 54 * s, y - 70 * s), (tx + 27 * s, y - 0 * s)), TEETH, width=5)
    c.shape(E(x + 40 * s, y + 10 * s, 120 * s, 40 * s, rot=-8), '#ef6b5d', width=6)  # tongue
    for ex in (-150, 150):                                                     # eyes on the lid
        c.shape(E(x + ex * s, top + 10 * s, 44 * s, 42 * s), '#ffffff', width=6)
        c.dot(x + ex * s + 10 * s, top + 16 * s, 18 * s)
    if legs:                                                                   # Bun's little steel legs sticking out
        for lx, rot in ((-45, 25), (40, -20)):
            c.shape(R(x + lx * s - 30 * s, top - 120 * s, x + lx * s + 30 * s, top + 130 * s, 14), STEEL_D, width=6)


def room(c):
    hall(c)
    c.fill(E(720, 2130, 600, 60), '#6e5238', knock=False)


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    scenes = []
    # A: Wick snatches chest #1 right in front of Bun
    a = Cartoon(W, PH, seed=351, boil=2.0); room(a)
    sir_bun(a, 380, 1500, 'wow', 0.95)
    a.arm((560, 1700), (720, 1760), bend=0.1, width=6, hand=30)
    wick(a, 1030, 1150, 'happy', 1.15, zoom=True)
    chest(a, 960, 1560, 0.6)
    a.arm((1150, 1480), (1110, 1560), bend=0.2, width=6, hand=30)
    scenes.append(('grab1', a))
    # A2: gone - only dust and speed lines where Wick and the chest were
    z = Cartoon(W, PH, seed=356, boil=2.0); room(z)
    sir_bun(z, 520, 1480, 'wow', 1.05)
    z.arm((720, 1700), (930, 1640), bend=0.1, width=6, hand=32)
    for px, py, r in ((1120, 1900, 110), (1260, 1820, 80), (1010, 1960, 70)):
        z.puff(px, py, r)
    z.speed_lines((1150, 1200), (1150, 1750), angle=0, n=6, length=(160, 320))
    scenes.append(('gone', z))
    # B: chests 2 and 3 - Wick holds both, Bun's hand grabs air
    b = Cartoon(W, PH, seed=352, boil=2.0); room(b)
    wick(b, 1020, 1120, 'grin', 1.1, zoom=True)
    chest(b, 830, 1560, 0.45); chest(b, 1210, 1560, 0.45)
    sir_bun(b, 420, 1480, 'smile', 0.95)
    b.arm((600, 1680), (760, 1600), bend=0.1, width=6, hand=30)
    b.speed_lines((700, 1520), (700, 1720), angle=0, n=3)
    scenes.append(('grab2', b))
    # C: the giant golden chest, Bun dives first
    g = Cartoon(W, PH, seed=353, boil=2.0); room(g)
    chest(g, 820, 1800, 1.35, gold=True)
    sir_bun(g, 480, 1150, 'happy', 0.85)
    g.speed_lines((260, 900), (260, 1300), angle=-30, n=4)
    wick(g, 1240, 1500, 'wow', 0.6)
    scenes.append(('gold', g))
    # D: it's a mimic - gulp
    m = Cartoon(W, PH, seed=354, boil=2.0); room(m)
    mimic(m, 760, 1800, 1.35, lid=0.75)
    m.burst(1080, 1000, 250, 120, '#ffffff', spikes=12, depth=0.2)
    m.letter('GULP!', 1080, 1000, 110, fill='#e0303a', depth=(5, 6), depth_colour='#5a0a10', anchor='m')
    wick(m, 1220, 1500, 'wow', 0.6)
    scenes.append(('mimic', m))
    # E: Wick opens the mimic like a chest and pulls out Bun + loot
    f = Cartoon(W, PH, seed=355, boil=2.0); room(f)
    mimic(f, 620, 1850, 1.15, lid=0.9, legs=False)
    sir_bun(f, 900, 1250, 'sleepy', 0.7)
    wick(f, 1150, 1450, 'happy', 0.85)
    f.arm((1060, 1700), (960, 1520), bend=0.2, width=6, hand=28)
    for dx, dy in ((-180, -60), (160, -200), (-60, -260)):
        f.shape(E(620 + dx, 1500 + dy, 46, 46), GOLD, shade=(GOLD_D, 5, 5), width=5)
        f.sparkle(660 + dx, 1440 + dy, 26, '#fff3a6')
    scenes.append(('found', f))
    for name, c in scenes:
        c.stage(name)
        c.save(str(out / f'{name}.png'), stages_dir=str(out / name))


def lantern(c, x, y, mood='happy', s=1.0):
    c.line([(x - 50 * s, y - 150 * s), (x, y - 220 * s), (x + 50 * s, y - 150 * s)], 10 * s, taper=(0, 0))
    c.shape(R(x - 110 * s, y - 150 * s, x + 110 * s, y + 150 * s, 30), LAMP, shade=(LAMP_D, 8, 8), width=8)
    c.shape(R(x - 75 * s, y - 110 * s, x + 75 * s, y + 110 * s, 26), FLAME, width=6)
    c.face(x, y + 5 * s, 120 * s, mood)
    c.shape(R(x - 130 * s, y + 140 * s, x + 130 * s, y + 185 * s, 12), LAMP_D, width=7)
    c.sparkle(x - 170 * s, y - 120 * s, 26 * s, FLAME)


EPISODE = dict(
    chapter='Ooh, Shiny',
    title="When Your Co-op Partner Opens Every Chest First #shorts",
    description="Sir Bun finally has a co-op partner: Wick. Wick is fast. Wick loves chests. Every chest. "
                "Every single chest.\n\n"
                "An original animated meme with our own characters (no real games). "
                "Illustrations painted with code (no photos), narration is synthetic.",
    tags=['co-op', 'gaming meme', 'treasure chest', 'mimic', 'game logic', 'funny animation', 'cartoon',
          'relatable gaming', 'gaming with friends', 'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["My first treasure chest. Finally.",
           "Wick zoomed right past me. Oh, shiny! Gone.",
           "Chest two. Chest three. My hand was always one second late.",
           "Then: a giant golden chest. This one is mine!",
           "It was a mimic. Gulp.",
           "Wick opened it like a chest. Oh, found something!"],
    gaps=[0.15, 0.5, 0.6, 0.6, 0.5, 0.8],
    tail=1.3,
    plates=[dict(stages=['grab1/00_grab1.png', 'gone/00_gone.png', 'grab2/00_grab2.png', 'gold/00_gold.png', 'mimic/00_mimic.png',
                         'found/00_found.png'],
                 show=[(0, 0), ('L1:gone', 1), ('L2', 2), ('L3', 3), ('L4', 4), ('L5', 5)])],
    camera=[(0, 720, 1420, 2100), ('L0.end', 720, 1420, 2200),
            ('L1', 760, 1420, 2100), ('L1.end', 720, 1420, 2250),
            ('L2', 720, 1420, 2150), ('L2.end', 720, 1420, 2250),
            ('L3', 720, 1420, 2150), ('L3.end', 720, 1400, 2250),
            ('L4', 720, 1420, 2150), ('L4.end', 720, 1420, 2250),
            ('L5', 720, 1420, 2150), ('END', 720, 1420, 2250)],
    cards=[dict(at=0, until='END', text="WHEN YOUR CO-OP PARTNER\nOPENS EVERY CHEST FIRST", font='AlfaSlabOne-400',
                size=52, paper=(255, 255, 255), ink=(12, 12, 16), tape=False, x=540, y=240, rot=0)],
    caption=dict(y=0.86),
    stamps=[],
    music=dict(sections=[(0, 'L3', ['Cmaj9', 'Fmaj7'], dict(bright=(0.5, 0.55), ticks=True, plucks=0.6)),
                         ('L3', 'L5', ['Dm9', 'Esus'], dict(bright=(0.45, 0.5), pulse=True, plucks=0.5)),
                         ('L5', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.55, 0.45), plucks=0.7))],
               events=[('L1:zoomed', 'whoosh', dict(level=0.5)), ('L4:gulp', 'impact', dict(level=0.55)),
                       ('L5:found', 'impact', dict(level=0.3))]),
)
