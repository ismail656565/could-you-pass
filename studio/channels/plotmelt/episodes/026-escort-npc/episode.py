"""PlotMelt #026 — When the escort NPC walks slower than you can stand still (original game-trope meme, GAME-TROPE #3).
Own characters: Sir Bun (round-faced little knight) and Wick, a tiny hooded lantern guide; a snail.
Plate 1: forest road — Wick inches ahead with his lantern, Bun waits behind (stage 0); a snail overtakes them (stage 1).
Plate 2: same road at night (stage 0, Bun asleep) and the next morning (stage 1, Wick has moved one step).
Plate 3: the castle door at last — Wick points back down the long road ("the shortcut"), Bun's face drops.
Permanent white top card = the only on-screen text besides captions and the final reaction card.
No real games, brands or known characters."""
from pathlib import Path
import math
import numpy as np
from cartoon import Cartoon

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
SKY, SKY_N = '#9fd3f0', '#26305a'
GRASS, GRASS_D = '#7cc46a', '#5a9e4c'
ROAD, ROAD_D = '#e3c48e', '#c4a26a'
BUN, BUN_D = '#f6d7a4', '#dcb47a'
STEEL, STEEL_D = '#c3ccd8', '#97a2b3'
PLUME = '#e0485a'
ROBE, ROBE_D = '#6a5acd', '#4b3e9e'
GLOW = '#ffd45a'
DOOR, DOOR_D = '#a0683a', '#7a4a24'
STONE, STONE_D = '#b9b2a6', '#918a7e'


def sir_bun(c, x, y, mood='smile', s=1.0):
    c.shape(E(x, y + 260 * s, 130 * s, 150 * s), STEEL, shade=(STEEL_D, 8, 8), width=8)
    for sx in (-1, 1):
        c.shape(R(x + sx * 70 * s - 35 * s, y + 380 * s, x + sx * 70 * s + 35 * s, y + 520 * s, 16), STEEL_D, width=6)
    c.line([(x + 140 * s, y + 220 * s), (x + 250 * s, y + 20 * s)], 16 * s, taper=(0, 4))
    c.line([(x + 110 * s, y + 210 * s), (x + 175 * s, y + 245 * s)], 14 * s, taper=(0, 0))
    c.shape(E(x, y, 200 * s, 170 * s), BUN, shade=(BUN_D, 10, 10), width=8)
    c.shape(np.array([(x - 200 * s, y - 20 * s), (x - 170 * s, y - 120 * s), (x - 80 * s, y - 175 * s),
                      (x + 80 * s, y - 175 * s), (x + 170 * s, y - 120 * s), (x + 200 * s, y - 20 * s),
                      (x + 120 * s, y - 70 * s), (x - 120 * s, y - 70 * s)], np.float32), STEEL,
            shade=(STEEL_D, 6, 6), width=8)
    c.shape(np.array([(x - 20 * s, y - 170 * s), (x - 60 * s, y - 320 * s), (x + 60 * s, y - 300 * s),
                      (x + 30 * s, y - 170 * s)], np.float32), PLUME, width=7)
    c.face(x, y + 30 * s, 210 * s, mood)


def wick(c, x, y, mood='happy', s=1.0, point=False):
    """tiny hooded lantern guide; (x, y) = face centre"""
    c.shape(np.array([(x - 190 * s, y + 420 * s), (x - 60 * s, y - 120 * s), (x + 60 * s, y - 120 * s),
                      (x + 190 * s, y + 420 * s)], np.float32), ROBE, shade=(ROBE_D, 10, 10), width=8)   # robe
    c.shape(E(x, y - 40 * s, 150 * s, 140 * s), ROBE_D, width=8)                                         # hood
    c.shape(E(x, y, 105 * s, 95 * s), BUN, shade=(BUN_D, 8, 8), width=7)
    c.face(x, y + 10 * s, 130 * s, mood)
    if point:   # arm pointing back (left)
        c.line([(x - 90 * s, y + 160 * s), (x - 330 * s, y + 80 * s)], 18 * s, taper=(0, 2))
        c.arrow([(x - 360 * s, y + 60 * s), (x - 560 * s, y + 0 * s)], width=10, head=46)
    # lantern on a stick
    c.line([(x + 120 * s, y + 220 * s), (x + 300 * s, y - 120 * s)], 14 * s, taper=(0, 2))
    c.line([(x + 300 * s, y - 120 * s), (x + 300 * s, y - 40 * s)], 6, taper=(0, 0))
    c.shape(R(x + 245 * s, y - 40 * s, x + 355 * s, y + 90 * s, 18), GLOW, width=7)
    c.sparkle(x + 300 * s, y + 25 * s, 30 * s, '#fff3a6')


def road(c, night=False):
    c.paper()
    c.fill(np.array([(0, 0), (W, 0), (W, 1300), (0, 1300)], np.float32), SKY_N if night else SKY, knock=False)
    c.fill(np.array([(0, 1300), (W, 1300), (W, PH), (0, PH)], np.float32), GRASS, knock=False)
    c.fill(np.array([(560, 1300), (880, 1300), (1440, 2560), (0, 2560)], np.float32), ROAD, knock=False)
    c.line([(560, 1300), (0, 2560)], 6, taper=(0, 0)); c.line([(880, 1300), (1440, 2560)], 6, taper=(0, 0))
    for k, tx in enumerate((140, 1300, 320, 1150)):     # trees along the road
        ty = 1200 + (k % 2) * 160
        c.shape(R(tx - 22, ty, tx + 22, ty + 200, 8), DOOR_D, width=5)
        c.shape(E(tx, ty - 40, 120, 140), GRASS_D, width=6)
    if night:
        c.shape(E(1180, 300, 110, 110), '#f4efd2', width=6)          # moon
        for sx, sy in ((200, 250), (420, 520), (760, 200), (980, 640), (300, 900)):
            c.sparkle(sx, sy, 16, '#fff3a6')
    else:
        c.shape(E(1180, 320, 130, 130), '#ffde59', width=7)           # sun
        c.puff(330, 380, 110)


def snail(c, x, y, s=1.0):
    c.shape(E(x, y + 40 * s, 150 * s, 40 * s), '#b8d86a', width=6)
    c.shape(E(x - 30 * s, y - 40 * s, 95 * s, 90 * s), '#e09a5a', shade=('#b8743a', 8, 8), width=7)
    c.line([(x - 30 * s, y - 40 * s), (x - 5 * s, y - 60 * s), (x - 20 * s, y - 85 * s)], 6, taper=(0, 0))
    for d in (0, 40):
        c.line([(x + 110 * s, y + 10 * s), (x + 120 * s + d * s, y - 80 * s)], 6, taper=(0, 0))
        c.dot(x + 120 * s + d * s, y - 85 * s, 9)
    c.face(x + 115 * s, y + 10 * s, 60 * s, 'smile', blush=False)


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    # plate 1: the slow walk (+ the snail overtakes)
    for k in (0, 1):
        c = Cartoon(W, PH, seed=261, boil=2.0)
        road(c)
        wick(c, 920, 1480, 'happy', 1.0)
        sir_bun(c, 380, 1700, 'smile' if k == 0 else 'wow', 0.9)
        c.line([(820, 2020), (900, 2050)], 6, taper=(0, 0)); c.line([(940, 2020), (1010, 2050)], 6, taper=(0, 0))
        if k:
            snail(c, 1120, 2250, 1.0)
            c.speed_lines((900, 2230), (900, 2290), angle=180, n=3)
        c.stage('s%d' % k)
        c.save(str(out / ('walk%d.png' % k)), stages_dir=str(out / ('walk%d' % k)))
    # plate 2: night ... and the next morning
    for k in (0, 1):
        c = Cartoon(W, PH, seed=263, boil=2.0)
        road(c, night=(k == 0))
        wick(c, 880 + 60 * k, 1480, 'happy' if k else 'smile', 1.0)
        sir_bun(c, 380, 1750, 'sleepy', 0.9)
        if k == 0:
            c.note('z', 560, 1420, 90, colour='#ffffff'); c.note('z', 630, 1320, 70, colour='#ffffff')
        else:
            c.line([(1180, 2250), (1180, 2060)], 8, taper=(0, 0))      # the flower he stops to smell
            for a in range(5):
                c.shape(E(1180 + 45 * math.cos(a * 1.2566), 2020 + 45 * math.sin(a * 1.2566), 34, 34), '#f39ab5', width=5)
            c.shape(E(1180, 2020, 26, 26), '#ffde59', width=5)
        c.stage('n%d' % k)
        c.save(str(out / ('night%d.png' % k)), stages_dir=str(out / ('night%d' % k)))
    # plate 3: the door, and the "shortcut"
    for k in (0, 1):
        c = Cartoon(W, PH, seed=265, boil=2.0)
        c.paper()
        c.fill(np.array([(0, 0), (W, 0), (W, 1700), (0, 1700)], np.float32), SKY, knock=False)
        c.fill(np.array([(0, 0), (W, 0), (W, 2200), (0, 2200)], np.float32), STONE, knock=False)   # castle wall
        for yy in range(160, 2200, 180):
            c.line([(0, yy), (W, yy)], 4, taper=(0, 0))
        c.shape(R(820, 900, 1300, 2200, 200), DOOR, shade=(DOOR_D, 10, 10), width=9)                # the door
        c.dot(900, 1600, 18)
        c.fill(np.array([(0, 2200), (W, 2200), (W, PH), (0, PH)], np.float32), ROAD, knock=False)
        wick(c, 880, 1520, 'happy', 0.95, point=bool(k))
        sir_bun(c, 330, 1760, 'happy' if k == 0 else 'wow', 0.9)
        if k == 0:
            c.burst(1060, 760, 120, 70, '#ffde59', spikes=12, depth=0.25)
        c.stage('d%d' % k)
        c.save(str(out / ('door%d.png' % k)), stages_dir=str(out / ('door%d' % k)))


EPISODE = dict(
    chapter='Escort Mission',
    title="When the Escort NPC Walks Slower Than You Can Stand Still #shorts",
    description="Wick the lantern guide knows the way. He just takes his time getting there.\n\n"
                "An original animated meme with our own characters, drawn with code. Narration is synthetic.",
    tags=['escort mission', 'npc', 'gaming meme', 'game logic', 'funny animation', 'cartoon', 'relatable gaming',
          'short story', 'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["Follow me, hero! I know the way.",
           "One step. Two steps. A snail just passed us.",
           "Could we maybe go a little faster? No? Okay.",
           "The sun went down. The sun came back up.",
           "He stopped to smell a flower. For an hour.",
           "We made it! You know, there was a shortcut.",
           "It's back at the start. Follow me!"],
    gaps=[0.15, 0.35, 0.35, 0.35, 0.35, 0.4, 0.35],
    tail=1.0,
    plates=[dict(stages=['walk0/00_s0.png', 'walk1/00_s1.png'], show=[(0, 0), ('L1:snail', 1)]),
            dict(stages=['night0/00_n0.png', 'night1/00_n1.png'], show=[(0, 0), ('L3:came', 1)]),
            dict(stages=['door0/00_d0.png', 'door1/00_d1.png'], show=[(0, 0), ('L6', 1)])],
    camera=[(0, 720, 1450, 2100), ('L0.end', 720, 1400, 2300), ('L1', 820, 1550, 1900), ('L1:snail', 880, 1600, 1900),
            ('L1.end', 760, 1420, 2250), ('L2', 600, 1600, 1900), ('L2.end', 720, 1400, 2300),
            ('L3', 720, PH + 1400, 2300), ('L3:came', 720, PH + 1350, 2300), ('L4', 820, PH + 1500, 2000), ('L4.end', 720, PH + 1400, 2200),
            ('L5', 720, 2 * PH + 1400, 2300), ('L5.end', 640, 2 * PH + 1500, 2100),
            ('L6', 620, 2 * PH + 1500, 2000), ('END', 600, 2 * PH + 1600, 1800)],
    cards=[dict(at=0, until='END', text="WHEN THE ESCORT NPC\nWALKS SLOWER THAN\nYOU CAN STAND STILL", font='AlfaSlabOne-400',
                size=58, paper=(255, 255, 255), ink=(12, 12, 16), tape=False, x=540, y=270, rot=0),
           dict(at='L6:follow', until='END', text="OH NO.", font='AlfaSlabOne-400', size=110, x=540, y=1450, rot=-4)],
    caption=dict(y=0.88),
    stamps=[],
    music=dict(sections=[(0, 'L5', ['Cmaj9', 'Fmaj7'], dict(bright=(0.45, 0.55), ticks=True, plucks=0.5)),
                         ('L5', 'END', ['Dm9', 'Esus', 'Cmaj9'], dict(bright=(0.55, 0.45), pulse=True, plucks=0.6))],
               events=[('L6:follow', 'impact', dict(level=0.4))]),
)
