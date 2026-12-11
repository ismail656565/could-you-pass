"""PlotMelt #031 — GAME-TROPE #5 WHOLESOME: "When the slime you spared shows up at the final boss" (original meme).
Own characters: Sir Bun (round-faced little knight) and the tiny green slime from #029 (callback: it ate his sword).
Plate 1 stages: the final boss looming over Sir Bun at 1 HP -> the tiny slime hops in -> flashback: level 1, Bun lets
it go -> the slime army bounces the boss away. Plate 2: the tiny slime gives Sir Bun his sword back.
Permanent white top card = the only on-screen text besides captions (and the painted HP label).
Hand-inked cartoon (claude-drawing-skill: cartoon). No real games, brands or Zealot gags."""
from pathlib import Path
import numpy as np
from cartoon import Cartoon

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
WALL, WALL_D, FLOOR = '#6c6a9e', '#58568a', '#8a6a4a'
BUN, BUN_D = '#f6d7a4', '#dcb47a'
STEEL, STEEL_D = '#c3ccd8', '#97a2b3'
PLUME = '#e0485a'
LAMP, LAMP_D, FLAME = '#f2b838', '#c98f1c', '#fff3a6'
DOOR, DOOR_D = '#7a4a2a', '#5c351c'
GLOWG = '#9cf28a'


def hall(c, door_x=1060):
    c.paper()
    c.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), WALL, knock=False)
    for y in range(500, 2100, 200):                                             # stone courses
        c.line([(0, y), (W, y)], 4, taper=(0, 0))
        off = 0 if (y // 200) % 2 else 120
        for x in range(off, W, 240):
            c.line([(x, y), (x, y + 200)], 4, taper=(0, 0))
    c.fill(np.array([(0, 2100), (W, 2100), (W, PH), (0, PH)], np.float32), FLOOR, knock=False)
    c.line([(0, 2100), (W, 2100)], 8, taper=(0, 0))
    c.shape(R(door_x - 40, 1340, door_x + 360, 2100, 60), GLOWG, width=8)     # glowing exit
    c.shape(R(door_x, 1400, door_x + 320, 2100, 20), DOOR, shade=(DOOR_D, 10, 10), width=8)
    c.shape(E(door_x + 270, 1760, 22, 22), LAMP, width=5)                       # door knob


def sir_bun(c, x, y, mood='smile', s=1.0, rot=0.0, sword=True, helmet=True):
    c.shape(E(x, y + 260 * s, 130 * s, 150 * s), STEEL, shade=(STEEL_D, 8, 8), width=8)   # armour body
    for sx in (-1, 1):
        c.shape(R(x + sx * 70 * s - 35 * s, y + 380 * s, x + sx * 70 * s + 35 * s, y + 520 * s, 16), STEEL_D, width=6)
    if sword:
        c.line([(x + 140 * s, y + 220 * s), (x + 250 * s, y + 20 * s)], 16 * s, taper=(0, 4))     # sword
        c.line([(x + 110 * s, y + 210 * s), (x + 175 * s, y + 245 * s)], 14 * s, taper=(0, 0))
    c.shape(E(x, y, 200 * s, 170 * s), BUN, shade=(BUN_D, 10, 10), width=8)    # the bun face
    if not helmet:
        c.face(x, y + 30 * s, 210 * s, mood); return
    c.shape(np.array([(x - 200 * s, y - 20 * s), (x - 170 * s, y - 120 * s), (x - 80 * s, y - 175 * s),
                      (x + 80 * s, y - 175 * s), (x + 170 * s, y - 120 * s), (x + 200 * s, y - 20 * s),
                      (x + 120 * s, y - 70 * s), (x - 120 * s, y - 70 * s)], np.float32), STEEL,
            shade=(STEEL_D, 6, 6), width=8)                                     # helmet
    c.shape(np.array([(x - 20 * s, y - 170 * s), (x - 60 * s, y - 320 * s), (x + 60 * s, y - 300 * s),
                      (x + 30 * s, y - 170 * s)], np.float32), PLUME, width=7)  # plume
    c.face(x, y + 30 * s, 210 * s, mood)


SLIME, SLIME_D = '#7fe07a', '#4fb24a'
SCREEN, SKY, GRASS = '#2b2350', '#9fd8f2', '#6cc05a'
BAR, BAR_D = '#ffd23a', '#c99a10'


def slime(c, x, y, s=1.0, mood='happy'):
    c.shape(np.array([(x - 160 * s, y + 110 * s), (x - 150 * s, y - 10 * s), (x - 90 * s, y - 110 * s),
                      (x, y - 140 * s), (x + 90 * s, y - 110 * s), (x + 150 * s, y - 10 * s),
                      (x + 160 * s, y + 110 * s)], np.float32), SLIME, shade=(SLIME_D, 10, 10), width=8)
    c.shape(E(x - 70 * s, y - 70 * s, 22 * s, 14 * s), '#e8ffe6', width=0)
    c.face(x, y + 10 * s, 170 * s, mood)


def field(c):
    c.paper()
    c.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), SKY, knock=False)
    c.fill(np.array([(0, 2000), (W, 2000), (W, PH), (0, PH)], np.float32), GRASS, knock=False)
    c.line([(0, 2000), (W, 2000)], 8, taper=(0, 0))
    c.shape(E(260, 700, 160, 80), '#ffffff', width=6); c.shape(E(1180, 560, 130, 65), '#ffffff', width=6)


BOSS, BOSS_D = '#8a4ad0', '#6a2ea8'
ARENA, ARENA_D = '#3a2f5c', '#2a2248'
HP, HP_D = '#e0303a', '#a8202a'


def arena(c):
    c.paper()
    c.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), ARENA, knock=False)
    c.fill(np.array([(0, 2050), (W, 2050), (W, PH), (0, PH)], np.float32), ARENA_D, knock=False)
    c.line([(0, 2050), (W, 2050)], 8, taper=(0, 0))


def boss(c, x, y, s=1.0, mood='grin', rot=0.0):
    pts = []
    for k in range(18):
        a = k / 18 * 2 * np.pi
        r = (1.0 if k % 2 == 0 else 0.82)
        pts.append((x + 430 * s * r * np.cos(a + rot), y + 380 * s * r * np.sin(a + rot)))
    c.shape(np.array(pts, np.float32), BOSS, shade=(BOSS_D, 12, 12), width=9)
    for sx in (-1, 1):                                                           # horns
        c.shape(np.array([(x + sx * 200 * s, y - 300 * s), (x + sx * 330 * s, y - 560 * s), (x + sx * 300 * s, y - 280 * s)],
                         np.float32), '#f4e4c4', width=7)
    c.face(x, y + 20 * s, 330 * s, mood)
    if mood != 'wow':                                                            # angry brows
        for sx in (-1, 1):
            c.shape(np.array([(x + sx * 40 * s, y - 40 * s), (x + sx * 170 * s, y - 110 * s), (x + sx * 160 * s, y - 145 * s),
                              (x + sx * 30 * s, y - 75 * s)], np.float32), '#1a1426', width=4)


def hp_bar(c, x0, y, x1):
    c.shape(R(x0, y - 45, x1, y + 45, 22), '#15122b', width=7)
    c.shape(R(x0 + 12, y - 33, x0 + 70, y + 33, 14), HP, shade=(HP_D, 4, 4), width=5)
    c.note('1 HP', x1 + 30, y + 4, 70, anchor='l', colour='#fbf7ee')


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    stages = []
    # A boss / B tiny slime arrives / D the army
    for k, name in enumerate(['boss', 'tiny', 'army']):
        c = Cartoon(W, PH, seed=311 + k, boil=2.0)
        arena(c)
        if name == 'army':
            boss(c, 980, 700, 0.85, 'wow', rot=0.3)
            c.pop_lines(980, 700, 420, 520, [200, 240, 290, 330, 20, 60])
            c.speed_lines((700, 1250), (1250, 1250), angle=-60, n=6)
        else:
            boss(c, 920, 1250, 0.9, 'smile')
        sir_bun(c, 400, 1680, 'wow', 0.9, sword=False, helmet=True)
        hp_bar(c, 130, 1180, 430)
        if name == 'tiny':
            slime(c, 760, 1960, 0.55, 'smile')
            c.sparkle(640, 1820, 30, '#fff3a6'); c.sparkle(880, 1840, 24, '#fff3a6')
            c.speed_lines((900, 1960), (1200, 1960), angle=0, n=4)
        if name == 'army':
            rng = np.random.default_rng(5)
            for j in range(26):
                sx, sy = rng.uniform(560, 1400), rng.uniform(1500, 2420)
                slime(c, sx, sy, rng.uniform(0.35, 0.6), 'happy' if j % 3 else 'smile')
            slime(c, 640, 1980, 0.55, 'happy')
        c.stage(name)
        c.save(str(out / f'{name}.png'), stages_dir=str(out / name))
    # C flashback: level 1, letting it go
    f = Cartoon(W, PH, seed=315, boil=2.0)
    field(f)
    sir_bun(f, 420, 1480, 'happy', 1.0, sword=True, helmet=True)
    slime(f, 1060, 1900, 0.6, 'happy')
    f.sparkle(1060, 1640, 34, '#fff3a6')
    f.shape(R(140, 380, 640, 540, 20), '#fbf7ee', width=7)
    f.note('LEVEL 1', 390, 470, 80, anchor='m', colour='#2a2350')
    f.stage('spare')
    f.save(str(out / 'spare.png'), stages_dir=str(out / 'spare'))
    # plate 2: the sword comes back
    g = Cartoon(W, PH, seed=316, boil=2.0)
    arena(g)
    sir_bun(g, 430, 1500, 'happy', 1.0, sword=False, helmet=True)
    sx, sy = 1000, 1900
    g.shape(np.array([(sx - 40, sy - 200), (sx - 40, sy - 760), (sx, sy - 840), (sx + 40, sy - 760), (sx + 40, sy - 200)],
                     np.float32), STEEL, shade=(STEEL_D, 6, 6), width=7)        # the sword, held up high
    g.shape(R(sx - 130, sy - 230, sx + 130, sy - 180, 12), LAMP, width=6)
    g.shape(R(sx - 25, sy - 180, sx + 25, sy - 90, 8), DOOR, width=5)
    g.glint([(sx - 15, sy - 700), (sx - 15, sy - 400)], 8)
    slime(g, sx, sy, 0.8, 'happy')
    for (hx, hy, r) in ((1150, 1150, 40), (820, 1050, 30), (1260, 1400, 26)):
        g.sparkle(hx, hy, r, '#fff3a6')
    g.burst(1200, 600, 90, 80, '#f39ab5', spikes=10, depth=0.2)
    g.stage('sword')
    g.save(str(out / 'sword.png'), stages_dir=str(out / 'sword'))


EPISODE = dict(
    chapter='Spared',
    title="When the Slime You Spared Shows Up at the Final Boss #shorts",
    description="Final boss. One HP left. Then a tiny boing… Sir Bun once let a little slime go on level one.\n\n"
                "An original animated meme with our own characters, drawn with code. Narration is synthetic.",
    tags=['gaming meme', 'final boss', 'game logic', 'slime', 'wholesome', 'funny animation', 'cartoon',
          'short story', 'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["Final boss. One HP left. This is it.",
           "Then I hear a tiny boing.",
           "Wait. It's the slime I let go on level one!",
           "Run, buddy! He'll squish you!",
           "Oh. He brought friends. A hundred friends.",
           "And is that my sword? You kept it this whole time?"],
    gaps=[0.15, 0.8, 0.7, 0.7, 0.8, 0.9],
    tail=1.5,
    plates=[dict(stages=['boss/00_boss.png', 'tiny/00_tiny.png', 'spare/00_spare.png', 'army/00_army.png'],
                 show=[(0, 0), ('L1', 1), ('L2', 2), ('L3', 1), ('L4', 3)]),
            dict(stages=['sword/00_sword.png'])],
    camera=[(0, 720, 1500, 2000), ('L0.end', 720, 1450, 2100), ('L1', 660, 1700, 1700), ('L1.end', 680, 1750, 1600),
            ('L2', 720, 1500, 2100), ('L2.end', 760, 1600, 1900), ('L3', 700, 1550, 1900), ('L3.end', 680, 1650, 1700),
            ('L4', 720, 1450, 2100), ('L4.end', 760, 1500, 2000),
            ('L5', 720, PH + 1350, 2200), ('L5:sword', 760, PH + 1300, 1900), ('END', 720, PH + 1400, 2100)],
    cards=[dict(at=0, until='END', text="WHEN THE SLIME YOU SPARED\nSHOWS UP AT THE FINAL BOSS", font='AlfaSlabOne-400',
                size=56, paper=(255, 255, 255), ink=(12, 12, 16), tape=False, x=540, y=240, rot=0)],
    caption=dict(y=0.86),
    stamps=[],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Esus'], dict(bright=(0.35, 0.5), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Cmaj9', 'Fmaj7'], dict(bright=(0.45, 0.55), ticks=True, plucks=0.5)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.6, 0.45), pulse=True, plucks=0.7))],
               events=[('L1:boing', 'impact', dict(level=0.3)), ('L4', 'impact', dict(level=0.5))]),
)
