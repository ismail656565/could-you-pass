"""PlotMelt #039 — GAME-TROPE #10 (LEVEL-UP): "When you level up and every enemy levels up too" (original meme).
Own characters: Sir Bun, the tiny slime, the slime shopkeeper, a chicken, a flower and the tutorial dummy.
Outdoor field plate, six stages: Sir Bun flexes LV 50 -> tiny slime glows LV 50 -> shopkeeper + chicken LV 50 ->
even the flower LV 50 -> Sir Bun tiptoes back to the tutorial dummy -> the dummy wears "LV 51". Permanent white top card.
Hand-inked cartoon (claude-drawing-skill: cartoon)."""
import math
from pathlib import Path
import numpy as np
from cartoon import Cartoon

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
WALL, FLOOR = '#7d7bb8', '#8a6a4a'
BUN, BUN_D = '#f6d7a4', '#dcb47a'
STEEL, STEEL_D = '#c3ccd8', '#97a2b3'
PLUME = '#e0485a'
CRY, CRY_D = '#5fe3ff', '#2fa9d6'
BOSS, BOSS_D = '#9a4fd0', '#713a9e'
HORN, HORN_D = '#fff1c9', '#d9c48f'
SHORTS, SHORTS_D = '#ff8a3d', '#d0661f'
WOOD, WOOD_D = '#c98a4a', '#9a6430'
GLASS = '#c8f6ff'


def poly(*p): return np.array(p, np.float32)


def room(c):
    c.paper()
    c.fill(poly((0, 0), (W, 0), (W, PH), (0, PH)), WALL, knock=False)
    for y in range(500, 2100, 200):
        c.line([(0, y), (W, y)], 4, taper=(0, 0))
        off = 0 if (y // 200) % 2 else 120
        for x in range(off, W, 240):
            c.line([(x, y), (x, y + 200)], 4, taper=(0, 0))
    c.fill(poly((0, 2100), (W, 2100), (W, PH), (0, PH)), FLOOR, knock=False)
    c.line([(0, 2100), (W, 2100)], 8, taper=(0, 0))


def helmet(c, x, y, s=1.0):
    """Sir Bun's steel helmet with the red plume; (x, y) = centre of the face it sits on"""
    c.shape(poly((x - 200 * s, y - 20 * s), (x - 170 * s, y - 120 * s), (x - 80 * s, y - 175 * s),
                 (x + 80 * s, y - 175 * s), (x + 170 * s, y - 120 * s), (x + 200 * s, y - 20 * s),
                 (x + 120 * s, y - 70 * s), (x - 120 * s, y - 70 * s)), STEEL, shade=(STEEL_D, 6, 6), width=8)
    c.shape(poly((x - 20 * s, y - 170 * s), (x - 60 * s, y - 320 * s), (x + 60 * s, y - 300 * s),
                 (x + 30 * s, y - 170 * s)), PLUME, width=7)


def sword(c, x0, y0, x1, y1, s=1.0):
    c.line([(x0, y0), (x1, y1)], 18 * s, taper=(0, 4))
    mx, my = x0 + (x1 - x0) * 0.18, y0 + (y1 - y0) * 0.18
    dx, dy = (y1 - y0), -(x1 - x0)
    n = (dx * dx + dy * dy) ** 0.5 or 1
    c.line([(mx - dx / n * 60 * s, my - dy / n * 60 * s), (mx + dx / n * 60 * s, my + dy / n * 60 * s)], 16 * s, taper=(0, 0))


def sir_bun(c, x, y, mood='smile', s=1.0, armour=True, spoon=False, helm=True, tiptoe=False):
    if armour:
        c.shape(E(x, y + 260 * s, 130 * s, 150 * s), STEEL, shade=(STEEL_D, 8, 8), width=8)
    else:                                                                       # bare bun body + orange shorts
        c.shape(E(x, y + 250 * s, 120 * s, 140 * s), BUN, shade=(BUN_D, 8, 8), width=8)
        c.shape(R(x - 125 * s, y + 300 * s, x + 125 * s, y + 400 * s, 20), SHORTS, shade=(SHORTS_D, 6, 6), width=7)
    for sx in (-1, 1):
        lift = (-60 * s if (tiptoe and sx == 1) else 0)
        c.shape(R(x + sx * 70 * s - 30 * s, y + 380 * s + lift, x + sx * 70 * s + 30 * s, y + 520 * s + lift, 16),
                STEEL_D if armour else BUN_D, width=6)
    if spoon:
        c.line([(x + 140 * s, y + 240 * s), (x + 230 * s, y + 40 * s)], 14 * s, taper=(0, 0))
        c.shape(E(x + 245 * s, y + 0 * s, 42 * s, 60 * s, rot=25), WOOD, shade=(WOOD_D, 5, 5), width=6)
    c.shape(E(x, y, 200 * s, 170 * s), BUN, shade=(BUN_D, 10, 10), width=8)
    if helm:
        helmet(c, x, y, s)
    c.face(x, y + 30 * s, 210 * s, mood)


STRAW, STRAW_D, SACK, SACK_D = '#f2cf5b', '#c9a33a', '#e8d2a6', '#c4a878'
GOLD, GOLD_D, PAPER = '#f5c431', '#c9931a', '#fffbea'


def dummy(c, x, y, s=1.0, mood='smile', crown=False, scroll=False, hit=False):
    """a straw training dummy: post, sack body, round sack head with stitched face"""
    c.shape(R(x - 26 * s, y + 300 * s, x + 26 * s, y + 900 * s, 8), WOOD, shade=(WOOD_D, 5, 5), width=7)
    c.shape(R(x - 260 * s, y + 360 * s, x + 260 * s, y + 420 * s, 14), WOOD, shade=(WOOD_D, 5, 5), width=7)
    c.shape(E(x, y + 470 * s, 200 * s, 250 * s), SACK, shade=(SACK_D, 8, 8), width=8)
    for sx in (-1, 1):
        for k in range(3):
            c.line([(x + sx * (250 + 20 * k) * s, y + 390 * s), (x + sx * (300 + 30 * k) * s, y + (350 + 40 * k) * s)], 6 * s, taper=(0, 2))
    c.shape(E(x, y + 120 * s, 190 * s, 180 * s), SACK, shade=(SACK_D, 8, 8), width=8)
    for dx in (-120, 0, 120):
        c.line([(x + dx * s, y - 50 * s), (x + dx * s * 1.4, y - 130 * s)], 8 * s, taper=(0, 2))
    c.line([(x - 150 * s, y + 360 * s), (x + 150 * s, y + 360 * s)], 6 * s, taper=(0, 0))
    c.face(x, y + 140 * s, 220 * s, mood)
    c.shape(E(x - 110 * s, y + 520 * s, 60 * s, 60 * s), '#e0485a', width=6)       # target patch
    c.shape(E(x - 110 * s, y + 520 * s, 26 * s, 26 * s), '#ffffff', width=4)
    if crown:
        c.shape(poly((x - 130 * s, y - 40 * s), (x - 150 * s, y - 220 * s), (x - 70 * s, y - 120 * s), (x, y - 250 * s),
                     (x + 70 * s, y - 120 * s), (x + 150 * s, y - 220 * s), (x + 130 * s, y - 40 * s)), GOLD, shade=(GOLD_D, 6, 6), width=8)
        c.sparkle(x + 190 * s, y - 230 * s, 40 * s, '#fff3a6')
    if scroll:                                                                  # the very long list
        c.shape(R(x + 170 * s, y + 250 * s, x + 470 * s, y + 900 * s, 10), PAPER, width=7)
        for k in range(9):
            yy = y + (300 + k * 64) * s
            c.line([(x + 210 * s, yy), (x + (420 - 60 * (k % 3)) * s, yy)], 5 * s, taper=(0, 0))
    if hit:
        c.burst(x - 260 * s, y + 200 * s, 150 * s, 90 * s, '#ffffff', spikes=10, depth=0.2)



SKY, GRASS, GRASS_D = '#9fd8f2', '#6cc05a', '#4f9a40'
SLIME, SLIME_D = '#7fe07a', '#4fb24a'
GLOW = '#fff3a6'
HAT, HAT_D = '#e0485a', '#a8303e'
HEN, HEN_D, COMB, BEAK = '#ffffff', '#d9d4c8', '#e0303a', '#ffa41b'
PETAL, LEAF, CORE = '#ff8ac4', '#4fb24a', '#f5c431'


def field(c):
    c.paper()
    c.fill(poly((0, 0), (W, 0), (W, PH), (0, PH)), SKY, knock=False)
    c.fill(poly((0, 2050), (W, 2050), (W, PH), (0, PH)), GRASS, knock=False)
    c.line([(0, 2050), (W, 2050)], 8, taper=(0, 0))
    c.shape(E(260, 640, 170, 80), '#ffffff', width=6); c.shape(E(1180, 520, 130, 65), '#ffffff', width=6)


def glow(c, x, y, r):
    """level-up aura: soft yellow halo + rays + sparkles"""
    c.shape(E(x, y, r, r), GLOW, width=0)
    for k in range(10):
        a = 2 * math.pi * k / 10
        c.line([(x + math.cos(a) * r * 1.05, y + math.sin(a) * r * 1.05),
                (x + math.cos(a) * r * 1.3, y + math.sin(a) * r * 1.3)], 10, taper=(0, 4))
    for a in (0.6, 2.4, 4.0):
        c.sparkle(x + math.cos(a) * r * 0.85, y + math.sin(a) * r * 0.85, 34, '#ffffff')


def badge(c, x, y, text='LV 50', size=110):
    w = size * (0.36 * len(text) + 0.4)
    c.shape(R(x - w / 2, y - size * 0.62, x + w / 2, y + size * 0.62, 24), GOLD, shade=(GOLD_D, 6, 6), width=8)
    c.letter(text, x, y, size, fill='#ffffff', depth=(4, 5), depth_colour='#7a4a00', anchor='m')


def slime(c, x, y, s=1.0, mood='happy', hat=False):
    c.shape(poly((x - 160 * s, y + 110 * s), (x - 150 * s, y - 10 * s), (x - 90 * s, y - 110 * s),
                 (x, y - 140 * s), (x + 90 * s, y - 110 * s), (x + 150 * s, y - 10 * s),
                 (x + 160 * s, y + 110 * s)), SLIME, shade=(SLIME_D, 10, 10), width=8)
    c.shape(E(x - 70 * s, y - 70 * s, 22 * s, 14 * s), '#e8ffe6', width=0)
    c.face(x, y + 10 * s, 170 * s, mood)
    if hat:                                                                     # shopkeeper's little cap + apron
        c.shape(poly((x - 90 * s, y - 120 * s), (x - 60 * s, y - 230 * s), (x + 60 * s, y - 230 * s),
                     (x + 90 * s, y - 120 * s)), HAT, shade=(HAT_D, 5, 5), width=7)
        c.shape(R(x - 80 * s, y + 60 * s, x + 80 * s, y + 110 * s, 10), '#ffffff', width=6)


def chicken(c, x, y, s=1.0, mood='wow'):
    c.shape(E(x, y + 120 * s, 150 * s, 120 * s), HEN, shade=(HEN_D, 8, 8), width=8)
    c.shape(E(x + 40 * s, y - 40 * s, 100 * s, 100 * s), HEN, shade=(HEN_D, 6, 6), width=8)
    c.shape(poly((x + 10 * s, y - 130 * s), (x + 30 * s, y - 190 * s), (x + 60 * s, y - 140 * s),
                 (x + 90 * s, y - 185 * s), (x + 100 * s, y - 120 * s)), COMB, width=6)
    c.shape(poly((x + 135 * s, y - 40 * s), (x + 200 * s, y - 20 * s), (x + 135 * s, y + 5 * s)), BEAK, width=6)
    c.face(x + 40 * s, y - 40 * s, 110 * s, mood, blush=False)
    for sx in (-40, 40):
        c.line([(x + sx * s, y + 230 * s), (x + sx * s, y + 300 * s)], 9, taper=(0, 0))


def flower(c, x, y, s=1.0, mood='happy'):
    c.line([(x, y), (x, y + 420 * s)], 14, taper=(2, 4))
    c.shape(E(x + 70 * s, y + 250 * s, 70 * s, 30 * s, rot=-30), LEAF, width=6)
    for k in range(6):
        a = 2 * math.pi * k / 6
        c.shape(E(x + 120 * s * math.cos(a), y + 120 * s * math.sin(a), 80 * s, 55 * s, rot=math.degrees(a)), PETAL, width=6)
    c.shape(E(x, y, 90 * s, 90 * s), CORE, width=7)
    c.face(x, y + 5 * s, 120 * s, mood)


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    scenes = []
    # A (frame 0): LEVEL 50 - Sir Bun huge, glowing, sword raised
    a = Cartoon(W, PH, seed=391, boil=2.0); field(a)
    glow(a, 720, 1560, 640)
    sir_bun(a, 640, 1420, 'happy', 1.4)
    sword(a, 380, 1760, 170, 1000, 1.3)
    badge(a, 1010, 900, 'LV 50', 120)
    scenes.append(('flex', a))
    # B: the tiny slime outside glows too
    b = Cartoon(W, PH, seed=392, boil=2.0); field(b)
    glow(b, 720, 1560, 520)
    slime(b, 720, 1600, 2.3, 'wow')
    badge(b, 720, 1040, 'LV 50', 140)
    sir_bun(b, 1230, 1900, 'wow', 0.42)
    scenes.append(('slime', b))
    # C: the shopkeeper and a chicken
    s = Cartoon(W, PH, seed=393, boil=2.0); field(s)
    s.shape(R(80, 1500, 760, 2050, 20), WOOD, shade=(WOOD_D, 8, 8), width=8)          # shop counter
    glow(s, 420, 1350, 330); slime(s, 420, 1360, 1.5, 'grin', hat=True); badge(s, 420, 1000, 'LV 50', 110)
    glow(s, 1050, 1720, 330); chicken(s, 1030, 1640, 1.5, 'wow'); badge(s, 1060, 1260, 'LV 50', 110)
    scenes.append(('shop', s))
    # D: even the flower
    f = Cartoon(W, PH, seed=394, boil=2.0); field(f)
    glow(f, 720, 1330, 470)
    flower(f, 720, 1330, 1.9, 'grin')
    badge(f, 720, 820, 'LV 50', 140)
    scenes.append(('flower', f))
    # E: Sir Bun tiptoes back to the tutorial
    e = Cartoon(W, PH, seed=395, boil=2.0); field(e)
    dummy(e, 1050, 1150, 0.85, 'sleepy')
    sir_bun(e, 470, 1400, 'sleepy', 1.05, tiptoe=True)
    e.speed_lines((180, 1350), (180, 1700), angle=0, n=4, length=(60, 140))
    scenes.append(('walk', e))
    # F: the dummy is now LV 51
    g = Cartoon(W, PH, seed=396, boil=2.0); field(g)
    glow(g, 720, 1500, 600)
    dummy(g, 720, 1200, 1.1, 'wink')
    badge(g, 720, 905, 'LV 51', 140)
    sir_bun(g, 1220, 1880, 'wow', 0.4)
    scenes.append(('dummy', g))
    for name, c in scenes:
        c.stage(name)
        c.save(str(out / f'{name}.png'), stages_dir=str(out / name))


EPISODE = dict(
    chapter='Everyone Is Level Fifty',
    title="When You Level Up and Every Enemy Levels Up Too #shorts",
    description="Sir Bun finally hit level fifty. Then the tiny slime hit level fifty. And the shopkeeper. "
                "And a chicken. And a flower. There was only one place left to go.\n\n"
                "An original animated meme with our own characters (no real games). "
                "Illustrations painted with code (no photos), narration is synthetic.",
    tags=['level up', 'level scaling', 'gaming meme', 'rpg humor', 'game logic', 'funny animation', 'cartoon',
          'relatable gaming', 'tutorial', 'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["I finally hit level fifty!",
           "Then the tiny slime outside started glowing. Level fifty.",
           "The shopkeeper. Level fifty. A chicken. Level fifty.",
           "Even the flower. Level fifty.",
           "So I tiptoed back to the tutorial dummy.",
           "Level fifty-one."],
    display=[(0, 'fifty!', '50!'), (1, 'fifty.', '50.'), (2, 'fifty.', '50.'),
             (3, 'fifty.', '50.'), (5, 'fifty-one.', '51.')],
    gaps=[0.15, 0.4, 0.4, 0.4, 0.5, 0.5],
    tail=1.3,
    plates=[dict(stages=['flex/00_flex.png', 'slime/00_slime.png', 'shop/00_shop.png', 'flower/00_flower.png',
                         'walk/00_walk.png', 'dummy/00_dummy.png'],
                 show=[(0, 0), ('L1', 1), ('L2', 2), ('L3', 3), ('L4', 4), ('L5', 5)])],
    camera=[(0, 720, 1420, 2100), ('L0.end', 720, 1420, 2200),
            ('L1', 720, 1420, 2100), ('L1.end', 720, 1420, 2250),
            ('L2', 720, 1420, 2150), ('L2.end', 720, 1420, 2250),
            ('L3', 720, 1420, 2150), ('L3.end', 720, 1420, 2250),
            ('L4', 720, 1420, 2150), ('L4.end', 720, 1420, 2250),
            ('L5', 720, 1420, 2100), ('END', 720, 1420, 2250)],
    cards=[dict(at=0, until='END', text="WHEN YOU LEVEL UP AND\nEVERY ENEMY LEVELS UP TOO", font='AlfaSlabOne-400',
                size=50, paper=(255, 255, 255), ink=(12, 12, 16), tape=False, x=540, y=240, rot=0)],
    caption=dict(y=0.86),
    stamps=[],
    music=dict(sections=[(0, 'L1', ['Cmaj9', 'Fmaj7'], dict(bright=(0.55, 0.6), ticks=True, plucks=0.6)),
                         ('L1', 'L4', ['Dm9', 'Esus'], dict(bright=(0.45, 0.5), pulse=True, plucks=0.5)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.45), plucks=0.7))],
               events=[('L0:level', 'impact', dict(level=0.35)), ('L1:started', 'whoosh', dict(level=0.4)),
                       ('L5:Level', 'impact', dict(level=0.55))]),
)
