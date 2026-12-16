"""PlotMelt #036 — GAME-TROPE #8 (BOSS/RESPAWN): "When all your loot drops next to the boss" (original meme).
Own characters: Sir Bun (round-faced little knight) and Grumbo, an original purple horned boss blob.
One dungeon plate, six stages: loot piles at the boss's feet -> Sir Bun respawns in shorts with a spoon ->
tiptoes back -> the boss wears his helmet in front of a mirror -> they lock eyes -> boss hands the helmet back,
keeps the sword. Permanent white top card = the only on-screen text besides captions.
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


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    scenes = []
    # A (frame 0): boss towers, Sir Bun just went poof, ALL his loot at the boss's feet
    a = Cartoon(W, PH, seed=361, boil=2.0); room(a)
    grumbo(a, 760, 1000, 'happy', 0.95)
    loot(a, 760, 1960, 1.2)
    a.puff(300, 1650, 130)
    a.puff(250, 1800, 80)
    scenes.append(('drop', a))
    # B: respawn crystal, Sir Bun in orange shorts, holding a spoon
    b = Cartoon(W, PH, seed=362, boil=2.0); room(b)
    b.shape(poly((1120, 1000), (1260, 1350), (1120, 1700), (980, 1350)), CRY, shade=(CRY_D, 8, 8), width=8)
    b.sparkle(1250, 980, 50, GLASS); b.sparkle(980, 1150, 34, GLASS)
    sir_bun(b, 560, 1350, 'wow', 1.25, armour=False, spoon=True, helm=False)
    scenes.append(('respawn', b))
    # C: tiptoeing back, boss's big back to us on the right
    t = Cartoon(W, PH, seed=363, boil=2.0); room(t)
    t.shape(E(1240, 1500, 380, 560), BOSS, shade=(BOSS_D, 12, 12), width=9)
    sir_bun(t, 480, 1400, 'sleepy', 1.1, armour=False, spoon=True, helm=False, tiptoe=True)
    t.letter('shh...', 260, 1020, 90, fill='#ffffff', depth=(4, 5), depth_colour='#3a3a60', anchor='m')
    scenes.append(('tiptoe', t))
    # D: the boss wears Sir Bun's helmet and admires itself in a hand mirror
    d = Cartoon(W, PH, seed=364, boil=2.0); room(d)
    grumbo(d, 620, 900, 'happy', 1.2, helm=True)
    d.line([(1080, 1600), (1160, 1350)], 22, taper=(0, 0))
    d.shape(E(1190, 1180, 140, 190), GLASS, shade=('#9fd8f2', 6, 6), width=9)
    d.sparkle(1230, 1100, 40, '#ffffff')
    d.arm((900, 1500), (1090, 1580), bend=0.2, width=7, hand=40)
    scenes.append(('mirror', d))
    # E: they lock eyes - close-up
    e = Cartoon(W, PH, seed=365, boil=2.0); room(e)
    grumbo(e, 960, 1000, 'wow', 0.95, helm=True)
    sir_bun(e, 380, 1500, 'wow', 1.15, armour=False, helm=False)
    e.speed_lines((700, 1250), (700, 1500), angle=0, n=3, length=(80, 160))
    scenes.append(('eyes', e))
    # F: helmet handed back; the sword stays behind the boss's back
    f = Cartoon(W, PH, seed=366, boil=2.0); room(f)
    grumbo(f, 930, 1000, 'wink', 0.95)
    sword(f, 1040, 1720, 1230, 1080, 1.1)
    f.arm((1180, 1500), (1100, 1600), bend=0.2, width=7, hand=40)
    sir_bun(f, 420, 1450, 'smile', 1.1, armour=False, spoon=True, helm=True)
    f.arm((720, 1450), (560, 1260), bend=0.2, width=7, hand=40)
    scenes.append(('kept', f))
    for name, c in scenes:
        c.stage(name)
        c.save(str(out / f'{name}.png'), stages_dir=str(out / name))


EPISODE = dict(
    chapter='Corpse Run',
    title="When All Your Loot Drops Next to the Boss #shorts",
    description="Sir Bun lost to the boss. Every piece of his gear is now lying at the boss's feet. "
                "He respawns with shorts and a spoon. Time to get it back. Quietly.\n\n"
                "An original animated meme with our own characters (no real games). "
                "Illustrations painted with code (no photos), narration is synthetic.",
    tags=['boss fight', 'gaming meme', 'respawn', 'loot', 'game logic', 'funny animation', 'cartoon',
          'relatable gaming', 'rpg humor', 'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["I lost. And all my loot dropped right at the boss.",
           "I respawned in shorts. With a spoon.",
           "So I tiptoed back. Quietly. Very quietly.",
           "The boss was wearing my helmet. Admiring itself in a mirror.",
           "We locked eyes. Slowly, it handed the helmet back.",
           "And kept the sword."],
    gaps=[0.15, 0.5, 0.5, 0.5, 0.6, 0.6],
    tail=1.3,
    plates=[dict(stages=['drop/00_drop.png', 'respawn/00_respawn.png', 'tiptoe/00_tiptoe.png', 'mirror/00_mirror.png',
                         'eyes/00_eyes.png', 'kept/00_kept.png'],
                 show=[(0, 0), ('L1', 1), ('L2', 2), ('L3', 3), ('L4', 4), ('L5', 5)])],
    camera=[(0, 720, 1420, 2100), ('L0.end', 720, 1420, 2200),
            ('L1', 720, 1420, 2100), ('L1.end', 720, 1420, 2250),
            ('L2', 720, 1420, 2150), ('L2.end', 720, 1420, 2250),
            ('L3', 720, 1420, 2150), ('L3.end', 720, 1400, 2250),
            ('L4', 720, 1420, 2150), ('L4.end', 720, 1420, 2250),
            ('L5', 720, 1420, 2150), ('END', 720, 1420, 2250)],
    cards=[dict(at=0, until='END', text="WHEN ALL YOUR LOOT DROPS\nNEXT TO THE BOSS", font='AlfaSlabOne-400',
                size=52, paper=(255, 255, 255), ink=(12, 12, 16), tape=False, x=540, y=240, rot=0)],
    caption=dict(y=0.86),
    stamps=[],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Esus'], dict(bright=(0.45, 0.5), pulse=True, plucks=0.5)),
                         ('L2', 'L4', ['Cmaj9', 'Fmaj7'], dict(bright=(0.4, 0.45), ticks=True, plucks=0.4)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.55, 0.45), plucks=0.7))],
               events=[('L0:dropped', 'impact', dict(level=0.45)), ('L4:locked', 'whoosh', dict(level=0.4)),
                       ('L5:kept', 'impact', dict(level=0.5))]),
)
