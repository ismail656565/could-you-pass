"""PlotMelt #037 — GAME-TROPE #9 (BOSS): "When the final boss is the training dummy" (original meme).
Own characters: Sir Bun and an original straw training dummy that comes back as the crowned final boss.
One dungeon plate, six stages: tutorial whacking (tally marks) -> boss door opens -> giant crowned dummy with a list ->
it reads "hit one, hit two..." -> Sir Bun offers a hug -> BONK, "four hundred and one". Permanent white top card.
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


def grumbo(c, x, y, mood='smile', s=1.0, helm=False):
    """the boss: a huge purple blob with two cream horns and stubby arms"""
    c.shape(E(x, y + 380 * s, 360 * s, 400 * s), BOSS, shade=(BOSS_D, 12, 12), width=9)
    for sx in (-1, 1):
        c.shape(R(x + sx * 170 * s - 70 * s, y + 700 * s, x + sx * 170 * s + 70 * s, y + 820 * s, 30), BOSS_D, width=7)
    if not helm:
        for sx in (-1, 1):
            c.shape(poly((x + sx * 180 * s, y + 40 * s), (x + sx * 330 * s, y - 240 * s), (x + sx * 110 * s, y + 10 * s)),
                    HORN, shade=(HORN_D, 5, 5), width=7)
    c.face(x, y + 220 * s, 330 * s, mood)
    if helm:                                                                    # Sir Bun's helmet, far too small
        helmet(c, x, y + 60 * s, 0.75 * s)


def loot(c, x, y, s=1.0):
    """Sir Bun's dropped gear in a little pile"""
    sword(c, x - 260 * s, y + 40 * s, x + 220 * s, y - 20 * s, s)
    c.shape(poly((x - 120 * s, y - 120 * s), (x + 60 * s, y - 120 * s), (x + 60 * s, y + 20 * s),
                 (x - 30 * s, y + 90 * s), (x - 120 * s, y + 20 * s)), PLUME, shade=('#b0303e', 6, 6), width=7)  # shield
    helmet(c, x + 170 * s, y + 70 * s, 0.6 * s)
    for dx in (-200, 260, 40):
        c.sparkle(x + dx * s, y - 170 * s, 30 * s, '#fff3a6')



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


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    scenes = []
    # A (frame 0): tutorial - Sir Bun whacks the small dummy, POW, tally marks on the wall
    a = Cartoon(W, PH, seed=371, boil=2.0); room(a)
    for k in range(5):                                                          # tally marks
        x0 = 220 + k * 230
        for j in range(4):
            a.line([(x0 + j * 36, 760), (x0 + j * 36, 940)], 9, taper=(0, 0))
        a.line([(x0 - 20, 900), (x0 + 140, 790)], 9, taper=(0, 0))
    dummy(a, 1000, 1160, 0.95, 'sleepy', hit=True)
    sir_bun(a, 430, 1430, 'happy', 1.05)
    sword(a, 560, 1650, 820, 1360, 1.0)
    a.speed_lines((760, 1250), (760, 1500), angle=0, n=4, length=(80, 180))
    scenes.append(('tutorial', a))
    # B: the final boss door opens - light pours out
    d = Cartoon(W, PH, seed=372, boil=2.0); room(d)
    d.shape(R(300, 700, 1140, 2100, 40), '#5a4a7a', shade=('#3e3358', 10, 10), width=10)
    d.fill(poly((560, 760), (880, 760), (1240, 2100), (200, 2100)), '#fff3a6', knock=False)
    sir_bun(d, 720, 1520, 'wow', 0.95)
    for sx, sy in ((420, 900), (1020, 940), (700, 820)):
        d.sparkle(sx, sy, 44, '#ffffff')
    scenes.append(('door', d))
    # C: a GIANT dummy with a crown and a list
    g = Cartoon(W, PH, seed=373, boil=2.0); room(g)
    dummy(g, 620, 1000, 1.25, 'smile', crown=True, scroll=True)
    sir_bun(g, 1180, 1720, 'wow', 0.55)
    scenes.append(('giant', g))
    # D: it reads the list - close-up on crown, face, scroll
    r = Cartoon(W, PH, seed=374, boil=2.0); room(r)
    dummy(r, 560, 1060, 1.4, 'wow', crown=True, scroll=True)
    scenes.append(('reading', r))
    # E: Sir Bun offers a hug
    h = Cartoon(W, PH, seed=375, boil=2.0); room(h)
    dummy(h, 980, 1020, 1.05, 'sleepy', crown=True)
    sir_bun(h, 420, 1450, 'happy', 1.0)
    for k, (hx, hy) in enumerate(((560, 1000), (650, 900))):
        h.shape(poly((hx, hy + 20), (hx - 30, hy - 10), (hx - 15, hy - 35), (hx, hy - 20), (hx + 15, hy - 35),
                     (hx + 30, hy - 10)), '#ff6b8a', width=5)
    scenes.append(('hug', h))
    # F: one hit. BONK.
    f = Cartoon(W, PH, seed=376, boil=2.0); room(f)
    dummy(f, 960, 1020, 1.05, 'wink', crown=True)
    sir_bun(f, 420, 1550, 'sleepy', 0.95)
    f.burst(420, 1180, 230, 120, '#ffffff', spikes=12, depth=0.2)
    f.letter('BONK!', 420, 1180, 100, fill='#e0303a', depth=(5, 6), depth_colour='#5a0a10', anchor='m')
    scenes.append(('bonk', f))
    for name, c in scenes:
        c.stage(name)
        c.save(str(out / f'{name}.png'), stages_dir=str(out / name))


EPISODE = dict(
    chapter='Hit Four Hundred and One',
    title="When the Final Boss Is the Training Dummy #shorts",
    description="In the tutorial, Sir Bun hit the training dummy four hundred times. Just to be sure. "
                "The dummy remembered every single one.\n\n"
                "An original animated meme with our own characters (no real games). "
                "Illustrations painted with code (no photos), narration is synthetic.",
    tags=['final boss', 'training dummy', 'gaming meme', 'tutorial', 'game logic', 'funny animation', 'cartoon',
          'relatable gaming', 'rpg humor', 'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["In the tutorial, I hit the training dummy four hundred times.",
           "Then the final boss door opened.",
           "A giant training dummy. With a crown. And a list.",
           "It started reading. Hit one. Hit two. Hit three.",
           "I offered it a hug.",
           "It hit me once. Four hundred and one."],
    display=[(0, 'four', '400'), (0, 'hundred', ''), (3, 'one.', '1.'), (3, 'two.', '2.'), (3, 'three.', '3.'),
             (5, 'four', '401.'), (5, 'hundred', ''), (5, 'and', ''), (5, 'one.', '')],
    gaps=[0.15, 0.5, 0.5, 0.5, 0.6, 0.6],
    tail=1.3,
    plates=[dict(stages=['tutorial/00_tutorial.png', 'door/00_door.png', 'giant/00_giant.png', 'reading/00_reading.png',
                         'hug/00_hug.png', 'bonk/00_bonk.png'],
                 show=[(0, 0), ('L1', 1), ('L2', 2), ('L3', 3), ('L4', 4), ('L5', 5)])],
    camera=[(0, 720, 1420, 2100), ('L0.end', 720, 1420, 2200),
            ('L1', 720, 1420, 2100), ('L1.end', 720, 1420, 2250),
            ('L2', 720, 1420, 2150), ('L2.end', 720, 1420, 2250),
            ('L3', 720, 1420, 2150), ('L3.end', 720, 1400, 2250),
            ('L4', 720, 1420, 2150), ('L4.end', 720, 1420, 2250),
            ('L5', 720, 1420, 2150), ('END', 720, 1420, 2250)],
    cards=[dict(at=0, until='END', text="WHEN THE FINAL BOSS\nIS THE TRAINING DUMMY", font='AlfaSlabOne-400',
                size=52, paper=(255, 255, 255), ink=(12, 12, 16), tape=False, x=540, y=240, rot=0)],
    caption=dict(y=0.86),
    stamps=[],
    music=dict(sections=[(0, 'L1', ['Cmaj9', 'Fmaj7'], dict(bright=(0.5, 0.55), ticks=True, plucks=0.6)),
                         ('L1', 'L4', ['Dm9', 'Esus'], dict(bright=(0.45, 0.5), pulse=True, plucks=0.5)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.55, 0.45), plucks=0.7))],
               events=[('L0:hit', 'impact', dict(level=0.35)), ('L1:opened', 'whoosh', dict(level=0.45)),
                       ('L5:hit', 'impact', dict(level=0.55))]),
)
