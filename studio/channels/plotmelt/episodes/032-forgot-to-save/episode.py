"""PlotMelt #032 — GAME-TROPE #6 (SAVE / BOSS): "When you skip the save point right before the boss" (original meme).
Own characters: Sir Bun (round-faced little knight), a smug save crystal and the lantern tutorial guide (callback #019).
Plate 1: Bun strolls past the glowing save crystal -> boss door with a giant boss -> GAME OVER -> the crystal, alone, winks.
Plate 2: Bun respawns in the very first village, tiny, level one, wooden spoon; the lantern guide waves.
Permanent white top card = the only on-screen text besides captions (and the painted GAME OVER).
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


def crystal(c, x, y, s=1.0, mood='smile'):
    for r, col in ((330, CRY_GLOW), (250, '#e6fbff')):                          # glow
        c.fill(E(x, y, r * s, r * 1.15 * s), col, knock=False)
    c.shape(R(x - 170 * s, y + 300 * s, x + 170 * s, y + 380 * s, 20), '#8d8aa8', width=7)   # pedestal
    c.shape(poly((x, y - 330 * s), (x + 170 * s, y - 60 * s), (x + 110 * s, y + 300 * s),
                 (x - 110 * s, y + 300 * s), (x - 170 * s, y - 60 * s)), CRY, shade=(CRY_D, 10, 10), width=9)
    c.line([(x, y - 330 * s), (x - 40 * s, y - 60 * s), (x, y + 300 * s)], 4, taper=(0, 0))
    c.shape(E(x - 80 * s, y - 120 * s, 20 * s, 40 * s, rot=20), '#ffffff', width=0)
    c.face(x, y + 40 * s, 190 * s, mood)
    c.sparkle(x - 260 * s, y - 220 * s, 34 * s, '#ffffff'); c.sparkle(x + 250 * s, y - 280 * s, 26 * s, '#ffffff')


def boss(c, x, y, s=1.0, mood='grin'):
    c.shape(E(x, y, 420 * s, 460 * s), BOSS, shade=(BOSS_D, 14, 14), width=10)
    for sx in (-1, 1):                                                          # horns
        c.shape(poly((x + sx * 230 * s, y - 330 * s), (x + sx * 380 * s, y - 640 * s), (x + sx * 330 * s, y - 280 * s)),
                '#f4efe0', width=8)
        c.shape(E(x + sx * 400 * s, y + 120 * s, 110 * s, 160 * s), BOSS_D, width=8)   # fists
    c.shape(poly((x - 160 * s, y - 380 * s), (x - 120 * s, y - 520 * s), (x - 50 * s, y - 430 * s), (x, y - 540 * s),
                 (x + 50 * s, y - 430 * s), (x + 120 * s, y - 520 * s), (x + 160 * s, y - 380 * s)), LAMP, width=7)
    c.face(x, y - 60 * s, 360 * s, mood)
    for sx in (-1, 1):                                                          # angry brows
        c.line([(x + sx * 190 * s, y - 200 * s), (x + sx * 50 * s, y - 140 * s)], 18 * s, taper=(0, 0))


def hp_bar(c, x, y, frac):
    c.shape(R(x - 200, y - 34, x + 200, y + 34, 20), '#1a1a22', width=7)
    if frac > 0:
        c.shape(R(x - 188, y - 22, x - 188 + 376 * frac, y + 22, 14), HP, shade=(HP_D, 4, 4), width=5)
    c.shape(poly((x - 260, y - 20), (x - 240, y - 40), (x - 220, y - 20), (x - 240, y + 10)), PLUME, width=5)  # heart


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    # plate 1, stage A: strolling past the save crystal
    c = Cartoon(W, PH, seed=321, boil=2.0)
    hall(c)
    crystal(c, 540, 1480, 0.95, 'smile')
    sir_bun(c, 1000, 1480, 'happy', 0.95)
    c.speed_lines((700, 1700), (700, 1950), angle=0, n=4)
    c.stage('skip')
    c.save(str(out / 'skip.png'), stages_dir=str(out / 'skip'))
    # stage B/C: the boss, then GAME OVER
    for k, (name, over) in enumerate([('door', False), ('over', True)]):
        b = Cartoon(W, PH, seed=322 + k, boil=2.0)
        b.paper()
        b.fill(poly((0, 0), (W, 0), (W, PH), (0, PH)), '#3b2f5c', knock=False)
        b.fill(poly((0, 2100), (W, 2100), (W, PH), (0, PH)), '#5a4a6a', knock=False)
        b.line([(0, 2100), (W, 2100)], 8, taper=(0, 0))
        boss(b, 820, 1450, 1.0, 'grin' if not over else 'happy')
        if not over:
            sir_bun(b, 420, 1640, 'smile', 0.85)
            hp_bar(b, 480, 1250, 1.0)
        else:
            b.shape(E(470, 2060, 230, 45), BUN, shade=(BUN_D, 6, 6), width=8)   # flattened bun
            b.face(470, 2055, 120, 'sleepy')
            for sx in (-120, 0, 120):
                b.sparkle(470 + sx, 1900, 26, LAMP)
            hp_bar(b, 480, 1250, 0.0)
            b.burst(720, 980, 560, 170, '#ffffff', spikes=16, depth=0.18)
            b.letter('GAME OVER', 720, 980, 135, fill='#e0303a', depth=(6, 8), depth_colour='#5a0a10', anchor='m')
        b.stage(name)
        b.save(str(out / f'{name}.png'), stages_dir=str(out / name))
    # stage D: the crystal alone, winking
    d = Cartoon(W, PH, seed=325, boil=2.0)
    hall(d)
    crystal(d, 720, 1480, 1.25, 'wink')
    d.stage('smug')
    d.save(str(out / 'smug.png'), stages_dir=str(out / 'smug'))
    # plate 2: the first village
    v = Cartoon(W, PH, seed=326, boil=2.0)
    v.paper()
    v.fill(poly((0, 0), (W, 0), (W, PH), (0, PH)), SKY, knock=False)
    v.fill(poly((0, 2000), (W, 2000), (W, PH), (0, PH)), GRASS, knock=False)
    v.line([(0, 2000), (W, 2000)], 8, taper=(0, 0))
    v.shape(E(260, 700, 160, 80), '#ffffff', width=6); v.shape(E(1180, 560, 130, 65), '#ffffff', width=6)
    for hx in (80, 1180):                                                       # cottages
        v.shape(R(hx - 140, 1150, hx + 140, 1550, 10), '#f2e2c0', width=7)
        v.shape(poly((hx - 190, 1170), (hx, 960), (hx + 190, 1170)), '#d4553f', width=7)
    sir_bun(v, 560, 1640, 'wow', 0.62, sword=False, spoon=True)
    v.badge(560, 1250, 90, 'LV 1', colour=LAMP, size=64)
    v.stage('village')
    lantern(v, 1060, 1500, 'happy', 1.25)
    v.arm((1200, 1500), (1330, 1300), bend=0.2, width=6, hand=30)                # waving
    v.stage('guide')
    v.save(str(out / 'village.png'), stages_dir=str(out / 'village'))


def lantern(c, x, y, mood='happy', s=1.0):
    c.line([(x - 50 * s, y - 150 * s), (x, y - 220 * s), (x + 50 * s, y - 150 * s)], 10 * s, taper=(0, 0))
    c.shape(R(x - 110 * s, y - 150 * s, x + 110 * s, y + 150 * s, 30), LAMP, shade=(LAMP_D, 8, 8), width=8)
    c.shape(R(x - 75 * s, y - 110 * s, x + 75 * s, y + 110 * s, 26), FLAME, width=6)
    c.face(x, y + 5 * s, 120 * s, mood)
    c.shape(R(x - 130 * s, y + 140 * s, x + 130 * s, y + 185 * s, 12), LAMP_D, width=7)
    c.sparkle(x - 170 * s, y - 120 * s, 26 * s, FLAME)


EPISODE = dict(
    chapter='Told You',
    title="When You Skip the Save Point Right Before the Boss #shorts",
    description="A glowing save crystal, right before the boss door. Sir Bun walked straight past it. "
                "What could possibly go wrong?\n\n"
                "An original animated meme with our own characters (no real games). "
                "Illustrations painted with code (no photos), narration is synthetic.",
    tags=['save point', 'gaming meme', 'boss fight', 'game over', 'game logic', 'funny animation', 'cartoon',
          'relatable gaming', 'short story', 'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["Save point before the boss? Nah, I'm fine.",
           "Boss door. Full health. Let's go.",
           "One hit. Game over.",
           "Back in the very first village. Level one. With a spoon.",
           "And the tutorial guy: Welcome, hero! Let's learn walking!",
           "Behind me, the save crystal whispered: told you."],
    display=[(3, 'one.', '1.')],
    gaps=[0.15, 0.7, 0.6, 0.8, 0.6, 0.8],
    tail=1.4,
    plates=[dict(stages=['skip/00_skip.png', 'door/00_door.png', 'over/00_over.png', 'smug/00_smug.png'],
                 show=[(0, 0), ('L1', 1), ('L2:game', 2), ('L5', 3)]),
            dict(stages=['village/00_village.png', 'village/01_guide.png'], show=[(0, 0), ('L4', 1)])],
    camera=[(0, 740, 1500, 1900), ('L0.end', 720, 1480, 2000),
            ('L1', 720, 1450, 2100), ('L1.end', 640, 1550, 1800),
            ('L2', 720, 1450, 2100), ('L2:game', 720, 1400, 2200), ('L2.end', 720, 1450, 2100),
            ('L3', 620, PH + 1400, 1700), ('L3.end', 640, PH + 1450, 1800),
            ('L4', 760, PH + 1400, 2100), ('L4.end', 760, PH + 1420, 2000),
            ('L5', 720, 1500, 2000), ('L5.end', 720, 1450, 1850), ('END', 760, 1500, 1900)],
    cards=[dict(at=0, until='END', text="WHEN YOU SKIP THE SAVE POINT\nRIGHT BEFORE THE BOSS", font='AlfaSlabOne-400',
                size=50, paper=(255, 255, 255), ink=(12, 12, 16), tape=False, x=540, y=240, rot=0)],
    caption=dict(y=0.86),
    stamps=[],
    music=dict(sections=[(0, 'L2', ['Cmaj9', 'Fmaj7'], dict(bright=(0.45, 0.55), ticks=True, plucks=0.5)),
                         ('L2', 'L5', ['Dm9', 'Esus', 'Cmaj9'], dict(bright=(0.4, 0.5), pulse=True, plucks=0.6)),
                         ('L5', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.55, 0.45), plucks=0.7))],
               events=[('L2', 'impact', dict(level=0.55)), ('L5:told', 'impact', dict(level=0.35))]),
)
