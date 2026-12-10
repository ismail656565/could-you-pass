"""PlotMelt #029 — GAME-TROPE #4 PROMISE vs REALITY: "When the loading screen tip lies to you" (original meme).
Own characters: Sir Bun (round-faced little knight) and a tiny green slime. No real games or brands, no Zealot gag.
Plate 1 stages: the loading screen with the tip "Slimes are harmless." -> Bun meets a tiny slime -> it has eaten his
sword -> his helmet. Plate 2: the now huge slime chewing the loading bar; Bun in shock.
Permanent white top card = the only on-screen text besides captions (and the tip on the painted screen).
Hand-inked cartoon (claude-drawing-skill: cartoon)."""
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


def loading_bar(c, x0, y, x1, frac, bitten=False):
    c.shape(R(x0, y - 60, x1, y + 60, 30), '#15122b', width=8)
    xe = x0 + 14 + (x1 - x0 - 28) * frac
    pts = [(x0 + 14, y - 46), (xe, y - 46), (xe, y + 46), (x0 + 14, y + 46)]
    if bitten:
        pts = [(x0 + 14, y - 46), (xe - 60, y - 46), (xe - 20, y - 20), (xe - 70, y), (xe - 20, y + 20), (xe - 60, y + 46),
               (x0 + 14, y + 46)]
    c.shape(np.array(pts, np.float32), BAR, shade=(BAR_D, 6, 6), width=6)


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    # stage A: the loading screen
    c = Cartoon(W, PH, seed=291, boil=2.0)
    c.paper()
    c.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), SCREEN, knock=False)
    slime(c, 720, 1250, 1.6, 'happy')
    c.sparkle(470, 1050, 30, '#fff3a6'); c.sparkle(990, 1120, 24, '#fff3a6')
    c.shape(R(260, 1560, 1180, 1800, 30), '#fbf7ee', width=8)
    c.note('TIP: Slimes are harmless.', 720, 1710, 64, anchor='m', colour='#2a2350')
    loading_bar(c, 200, 2060, 1240, 0.62)
    c.stage('load')
    c.save(str(out / 'load.png'), stages_dir=str(out / 'load'))
    # stages B-D: the field
    st = [('meet', dict(bun='happy', sword=True, helmet=True, ss=0.8, sm='happy', eat=None)),
          ('sword', dict(bun='wow', sword=False, helmet=True, ss=1.1, sm='grin', eat='sword')),
          ('helmet', dict(bun='wow', sword=False, helmet=False, ss=1.5, sm='grin', eat='helmet'))]
    for k, (name, o) in enumerate(st):
        f = Cartoon(W, PH, seed=292 + k, boil=2.0)
        field(f)
        sir_bun(f, 420, 1480, o['bun'], 1.0, sword=o['sword'], helmet=o['helmet'])
        sx, sy = 1030, 2000 - 110 * o['ss']
        if o['eat'] == 'sword':
            f.line([(sx + 10, sy - 100 * o['ss']), (sx + 120, sy - 360)], 18, taper=(0, 4))
            f.line([(sx - 30, sy - 120 * o['ss']), (sx + 50, sy - 90 * o['ss'])], 14, taper=(0, 0))
        slime(f, sx, sy, o['ss'], o['sm'])
        if o['eat'] == 'helmet':
            f.shape(np.array([(sx - 120, sy - 150), (sx - 90, sy - 230), (sx, sy - 260), (sx + 90, sy - 230),
                              (sx + 120, sy - 150), (sx + 60, sy - 190), (sx - 60, sy - 190)], np.float32), STEEL,
                    shade=(STEEL_D, 6, 6), width=8)
            f.shape(np.array([(sx - 15, sy - 255), (sx - 50, sy - 380), (sx + 50, sy - 360), (sx + 20, sy - 255)],
                             np.float32), PLUME, width=7)
            f.pop_lines(sx, sy - 60, 260, 300, [200, 250, 300, 340])
        f.stage(name)
        f.save(str(out / f'{name}.png'), stages_dir=str(out / name))
    # plate 2: chewing the loading bar
    g = Cartoon(W, PH, seed=296, boil=2.0)
    g.paper()
    g.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), SCREEN, knock=False)
    loading_bar(g, 120, 1500, 1100, 0.9, bitten=True)
    slime(g, 1060, 1350, 2.4, 'grin')
    g.shape(R(1050, 1450, 1250, 1550, 20), BAR, width=6)                         # a chunk of bar in its mouth
    sir_bun(g, 400, 1900, 'wow', 0.9, sword=False, helmet=False)
    g.burst(1060, 1000, 140, 70, '#fff3a6', spikes=12, depth=0.25)
    g.stage('bar')
    g.save(str(out / 'bar.png'), stages_dir=str(out / 'bar'))


EPISODE = dict(
    chapter='Harmless',
    title="When the Loading Screen Tip Lies to You #shorts",
    description="The loading screen promised: slimes are harmless. Sir Bun believed it.\n\n"
                "An original animated meme with our own characters, drawn with code. Narration is synthetic.",
    tags=['loading screen', 'gaming meme', 'game logic', 'slime', 'funny animation', 'cartoon', 'relatable gaming',
          'short story', 'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["Loading tip: slimes are completely harmless.",
           "Oh, hello there, little guy. You're so cute.",
           "Hey! Give that back! That's my sword!",
           "Wait. Is that my helmet in there?",
           "And now it's eating the loading bar. Why is it eating the loading bar?",
           "Completely harmless, they said."],
    gaps=[0.15, 0.8, 0.8, 0.7, 0.7, 0.9],
    tail=1.5,
    plates=[dict(stages=['load/00_load.png', 'meet/00_meet.png', 'sword/00_sword.png', 'helmet/00_helmet.png'],
                 show=[(0, 0), ('L1', 1), ('L2', 2), ('L3', 3)]),
            dict(stages=['bar/00_bar.png'])],
    camera=[(0, 720, 1550, 1900), ('L0.end', 720, 1500, 2000), ('L1', 720, 1550, 1900), ('L1.end', 800, 1650, 1700),
            ('L2', 720, 1500, 2000), ('L2.end', 760, 1600, 1900), ('L3', 720, 1450, 2100), ('L3.end', 760, 1550, 1800),
            ('L4', 720, PH + 1350, 2300), ('L4.end', 760, PH + 1400, 1900), ('L5', 720, PH + 1350, 2200),
            ('END', 720, PH + 1350, 2300)],
    cards=[dict(at=0, until='END', text="WHEN THE LOADING SCREEN\nTIP LIES TO YOU", font='AlfaSlabOne-400',
                size=62, paper=(255, 255, 255), ink=(12, 12, 16), tape=False, x=540, y=240, rot=0),
           dict(at='L5', until='END', text="HARMLESS.", font='AlfaSlabOne-400', size=110, paper=(255, 214, 40),
                ink=(12, 12, 16), tape=False, x=660, y=1460, rot=-4)],
    caption=dict(y=0.86),
    stamps=[],
    music=dict(sections=[(0, 'L2', ['Cmaj9', 'Fmaj7'], dict(bright=(0.45, 0.55), ticks=True, plucks=0.5)),
                         ('L2', 'END', ['Dm9', 'Esus', 'Cmaj9'], dict(bright=(0.55, 0.45), pulse=True, plucks=0.6))],
               events=[('L2', 'impact', dict(level=0.4)), ('L4', 'impact', dict(level=0.5))]),
)
