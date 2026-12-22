"""PlotMelt #043 — GAME-TROPE #12 (SOLD KEY): "When the final door needs the key you sold 40 hours ago" (original meme).
Own characters: Sir Bun and the slime shopkeeper. Six stages: Sir Bun before a giant final door with a glowing keyhole ->
flashback card "40 HOURS AGO": he sells a rusty key to the shopkeeper for 1 gold -> now: the key on a velvet stand,
price 999,999 -> Sir Bun opens his pouch: exactly one coin -> the shopkeeper slowly polishes the key. Permanent white
top card. Hand-inked cartoon (claude-drawing-skill: cartoon)."""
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



BLADE, BLADE_D, BUTTER = '#e9f3ff', '#9fb4cc', '#ffe27a'


def big_sword(c, x0, y0, x1, y1, w=70):
    """a huge glowing greatsword from hilt (x0, y0) to tip (x1, y1)"""
    dx, dy = x1 - x0, y1 - y0
    n = math.hypot(dx, dy); ux, uy = dx / n, dy / n; px, py = -uy, ux
    hx, hy = x0 + ux * 200, y0 + uy * 200
    c.shape(poly((hx + px * w, hy + py * w), (x1 - ux * 160 + px * w, y1 - uy * 160 + py * w), (x1, y1),
                 (x1 - ux * 160 - px * w, y1 - uy * 160 - py * w), (hx - px * w, hy - py * w)),
            BLADE, shade=(BLADE_D, 10, 10), width=9)
    c.line([(hx + ux * 40, hy + uy * 40), (x1 - ux * 200, y1 - uy * 200)], 8, taper=(0, 4))
    c.shape(poly((hx + px * 170, hy + py * 170), (hx + px * 170 + ux * 50, hy + py * 170 + uy * 50),
                 (hx - px * 170 + ux * 50, hy - py * 170 + uy * 50), (hx - px * 170, hy - py * 170)), GOLD, shade=(GOLD_D, 6, 6), width=8)
    c.shape(poly((x0 + px * 34, y0 + py * 34), (hx + px * 34, hy + py * 34), (hx - px * 34, hy - py * 34),
                 (x0 - px * 34, y0 - py * 34)), WOOD, shade=(WOOD_D, 5, 5), width=7)
    for t in (0.35, 0.6, 0.85):
        c.sparkle(hx + dx * t * 0.8 + px * 120, hy + dy * t * 0.8 + py * 120, 40, '#ffffff')


def butter_knife(c, x0, y0, s=1.0):
    """a small round-tipped butter knife held at (x0, y0), pointing up-right, with a blob of butter"""
    c.shape(R(x0 - 18 * s, y0 - 10 * s, x0 + 18 * s, y0 + 110 * s, 12), WOOD, shade=(WOOD_D, 4, 4), width=6)
    c.shape(R(x0 - 26 * s, y0 - 210 * s, x0 + 26 * s, y0 - 4 * s, 26), BLADE, shade=(BLADE_D, 5, 5), width=6)
    c.shape(E(x0, y0 - 180 * s, 30 * s, 20 * s), BUTTER, width=5)


def crown(c, x, y, s=1.0):
    c.shape(poly((x - 130 * s, y), (x - 150 * s, y - 180 * s), (x - 70 * s, y - 80 * s), (x, y - 210 * s),
                 (x + 70 * s, y - 80 * s), (x + 150 * s, y - 180 * s), (x + 130 * s, y)), GOLD, shade=(GOLD_D, 6, 6), width=8)
    c.sparkle(x + 190 * s, y - 190 * s, 40 * s, '#fff3a6')


def patch_bar(c, frac, y=820):
    c.shape(R(170, y - 120, 1270, y + 120, 30), '#ffffff', width=9)
    c.letter('PATCH 1.2', 720, y - 40, 90, fill='#22222a', anchor='m')
    c.shape(R(230, y + 30, 1210, y + 90, 16), '#d9dde6', width=6)
    c.shape(R(230, y + 30, 230 + 980 * frac, y + 90, 16), '#e0485a', width=6)



RUST, RUST_D, DOOR, DOOR_D, STONE, STONE_D = '#c2723a', '#8a4a22', '#6b4a8a', '#4a3266', '#9a97ad', '#6e6b82'
VELVET, VELVET_D, POUCH, POUCH_D = '#c0304a', '#8a1f33', '#b07a45', '#7d5330'
SHOPWALL, COUNTER, COUNTER_D = '#e9c98f', '#a5683a', '#7a4a25'


def key(c, x, y, s=1.0, rot=0.0):
    """a big old rusty key: ring at (x, y), shaft along angle rot"""
    ca, sa = math.cos(rot), math.sin(rot)
    P = lambda u, v: (x + u * s * ca - v * s * sa, y + u * s * sa + v * s * ca)
    c.shape(E(x, y, 90 * s, 90 * s), RUST, shade=(RUST_D, 6, 6), width=8)
    c.shape(E(x, y, 40 * s, 40 * s), '#fffbea', width=6)
    c.shape(poly(P(80, -22), P(420, -22), P(420, 22), P(80, 22)), RUST, shade=(RUST_D, 5, 5), width=7)
    c.shape(poly(P(330, 22), P(330, 110), P(370, 110), P(370, 22)), RUST, width=6)
    c.shape(poly(P(390, 22), P(390, 80), P(420, 80), P(420, 22)), RUST, width=6)


def coin(c, x, y, r=60):
    c.shape(E(x, y, r, r), GOLD, shade=(GOLD_D, 5, 5), width=7)
    c.letter('1', x, y, int(r * 1.1), fill='#7a4a00', anchor='m')


def final_door(c):
    c.paper()
    c.fill(poly((0, 0), (W, 0), (W, PH), (0, PH)), '#2a2140', knock=False)
    c.shape(poly((120, 2150), (120, 900), (300, 560), (720, 380), (1140, 560), (1320, 900), (1320, 2150)), STONE, shade=(STONE_D, 10, 10), width=10)
    c.shape(poly((230, 2150), (230, 960), (380, 680), (720, 530), (1060, 680), (1210, 960), (1210, 2150)), DOOR, shade=(DOOR_D, 12, 12), width=10)
    c.line([(720, 540), (720, 2150)], 9, taper=(0, 0))
    for y in (1000, 1500, 1950):
        c.line([(240, y), (1200, y)], 10, taper=(0, 0))
    c.shape(E(720, 1260, 190, 190), '#fff3a6', width=0)                         # keyhole glow
    c.shape(E(720, 1200, 60, 60), '#1a1426', width=6)
    c.shape(poly((690, 1220), (750, 1220), (780, 1380), (660, 1380)), '#1a1426', width=6)
    for a in (0.3, 1.9, 3.4, 5.0):
        c.sparkle(720 + 240 * math.cos(a), 1260 + 240 * math.sin(a), 34, '#fff3a6')
    c.fill(poly((0, 2150), (W, 2150), (W, PH), (0, PH)), '#3a3050', knock=False)
    c.line([(0, 2150), (W, 2150)], 8, taper=(0, 0))


def shop(c):
    c.paper()
    c.fill(poly((0, 0), (W, 0), (W, PH), (0, PH)), SHOPWALL, knock=False)
    for x in range(0, W, 180):
        c.line([(x, 0), (x, 1700)], 4, taper=(0, 0))
    for y0 in (700, 1100):                                                      # shelves with potions
        c.shape(R(80, y0, 1360, y0 + 40, 8), COUNTER, shade=(COUNTER_D, 4, 4), width=6)
        for kx in range(160, 1300, 190):
            c.shape(E(kx, y0 - 60, 45, 60), ['#5fe3ff', '#ff8ac4', '#7fe07a'][(kx // 190) % 3], width=6)
    c.shape(R(-20, 1700, W + 20, PH, 0), COUNTER, shade=(COUNTER_D, 10, 10), width=10)
    c.line([(0, 1780), (W, 1780)], 8, taper=(0, 0))


def price_tag(c, x, y, text, size=110):
    w = size * (0.5 * len(text) + 0.5)
    c.shape(R(x - w / 2, y - size * 0.7, x + w / 2, y + size * 0.7, 20), '#ffffff', width=8)
    c.letter(text, x, y, size, fill='#c0304a', anchor='m')


def pouch(c, x, y, s=1.0):
    c.shape(E(x, y, 180 * s, 150 * s), POUCH, shade=(POUCH_D, 8, 8), width=8)
    c.shape(E(x, y - 120 * s, 150 * s, 50 * s), POUCH_D, width=7)
    c.shape(E(x, y - 120 * s, 110 * s, 30 * s), '#3a2a1a', width=4)


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    scenes = []
    # A (frame 0): Sir Bun small before the giant final door, keyhole glowing
    a = Cartoon(W, PH, seed=431, boil=2.0); final_door(a)
    sir_bun(a, 720, 1880, 'wow', 0.95)
    scenes.append(('door', a))
    # B: close on the keyhole, the rusty key's ghost outline in a thought bubble
    b = Cartoon(W, PH, seed=432, boil=2.0); final_door(b)
    b.shape(E(1060, 760, 300, 210), '#ffffff', width=8)
    b.shape(E(830, 1000, 40, 30), '#ffffff', width=6)
    key(b, 900, 760, 0.85)
    sir_bun(b, 520, 1800, 'smile', 1.15)
    scenes.append(('need', b))
    # C: flashback - he sells the rusty key for one gold
    k = Cartoon(W, PH, seed=433, boil=2.0); shop(k)
    slime(k, 1040, 1560, 1.5, 'grin', hat=True)
    sir_bun(k, 400, 1470, 'happy', 1.15)
    key(k, 640, 1640, 0.6)
    coin(k, 860, 1420, 70)
    badge(k, 720, 870, '40 HOURS AGO', 90)
    scenes.append(('sell', k))
    # D: now - the key on velvet, 999,999
    d = Cartoon(W, PH, seed=434, boil=2.0); shop(d)
    d.shape(R(360, 1480, 1080, 1700, 30), VELVET, shade=(VELVET_D, 8, 8), width=8)
    key(d, 520, 1520, 0.95, rot=-0.08)
    for a_ in (0.4, 2.2, 4.2):
        d.sparkle(720 + 420 * math.cos(a_), 1450 + 200 * math.sin(a_), 40, '#ffffff')
    price_tag(d, 720, 1080, '999,999 G', 120)
    slime(d, 1180, 1560, 1.0, 'grin', hat=True)
    scenes.append(('price', d))
    # E: Sir Bun opens his pouch: exactly one coin
    e = Cartoon(W, PH, seed=435, boil=2.0); shop(e)
    sir_bun(e, 720, 1180, 'wow', 1.25)
    pouch(e, 720, 1900, 1.4)
    coin(e, 720, 1700, 90)
    e.sparkle(830, 1610, 36, '#fff3a6')
    scenes.append(('pouch', e))
    # F: the shopkeeper slowly polishes the key; Sir Bun stares at the camera
    f = Cartoon(W, PH, seed=436, boil=2.0); shop(f)
    slime(f, 1040, 1600, 1.5, 'grin', hat=True)
    key(f, 640, 1560, 0.75, rot=-0.35)
    f.shape(E(860, 1470, 110, 75, rot=20), '#ffffff', width=7)                    # polishing cloth
    f.sparkle(760, 1330, 44, '#ffffff')
    sir_bun(f, 380, 1600, 'sleepy', 1.1)
    scenes.append(('polish', f))
    for name, c in scenes:
        c.stage(name)
        c.save(str(out / f'{name}.png'), stages_dir=str(out / name))


EPISODE = dict(
    chapter='The Key You Sold',
    title="When the Final Door Needs the Key You Sold 40 Hours Ago #shorts",
    description="Sir Bun finally reached the last door. It needs one key: the rusty one. "
                "The one he sold to the slime shopkeeper forty hours ago. For one gold.\n\n"
                "An original animated meme with our own characters (no real games). "
                "Illustrations painted with code (no photos), narration is synthetic.",
    tags=['gaming meme', 'rpg humor', 'game logic', 'final boss door', 'sold the key', 'funny animation',
          'cartoon', 'relatable gaming', 'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["The final door. Forty hours of playing.",
           "It needs one key. The rusty one.",
           "Forty hours ago, I sold it. For one gold.",
           "The shop still has it. Almost a million gold.",
           "I have one gold.",
           "He's polishing it. Slowly."],
    display=[(0, 'Forty', '40'), (2, 'Forty', '40')],
    gaps=[0.15, 0.6, 0.6, 0.7, 0.8, 0.9],
    tail=1.6,
    plates=[dict(stages=['door/00_door.png', 'need/00_need.png', 'sell/00_sell.png', 'price/00_price.png',
                         'pouch/00_pouch.png', 'polish/00_polish.png'],
                 show=[(0, 0), ('L1', 1), ('L2', 2), ('L3', 3), ('L4', 4), ('L5', 5)])],
    camera=[(0, 720, 1420, 2100), ('L0.end', 720, 1420, 2200),
            ('L1', 720, 1420, 2100), ('L1.end', 720, 1420, 2250),
            ('L2', 720, 1420, 2150), ('L2.end', 720, 1420, 2250),
            ('L3', 720, 1420, 2150), ('L3.end', 720, 1420, 2250),
            ('L4', 720, 1420, 2150), ('L4.end', 720, 1420, 2250),
            ('L5', 720, 1420, 2100), ('END', 720, 1420, 2250)],
    cards=[dict(at=0, until='END', text="WHEN THE FINAL DOOR NEEDS\nTHE KEY YOU SOLD 40 HOURS AGO", font='AlfaSlabOne-400',
                size=46, paper=(255, 255, 255), ink=(12, 12, 16), tape=False, x=540, y=240, rot=0)],
    caption=dict(y=0.86),
    stamps=[],
    music=dict(sections=[(0, 'L2', ['Cmaj9', 'Fmaj7'], dict(bright=(0.55, 0.6), ticks=True, plucks=0.6)),
                         ('L2', 'L4', ['Dm9', 'Esus'], dict(bright=(0.45, 0.5), pulse=True, plucks=0.5)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.45), plucks=0.7))],
               events=[('L2', 'whoosh', dict(level=0.4)), ('L3:Almost', 'impact', dict(level=0.5)),
                       ('L4', 'impact', dict(level=0.35))]),
)
