"""PlotMelt #018 — He rented the cheapest apartment in town (original fiction, CHAOS exploit format).
Plate 1: tiny apartment, shocked tenant next to a growling radiator (glowing eyes in the grille); stage: burnt toast.
Plate 2: the shower — cold drops; stage: he says thank you, warm steam.
Plate 3: radiator close-up — eyes in the dark; stage: a tiny grumpy dragon on top; stage: the coal bowl = the rent.
Hand-inked cartoon (claude-drawing-skill: cartoon). No real brands or known characters."""
from pathlib import Path
import numpy as np
from cartoon import Cartoon

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
WALL, FLOOR = '#e7b44c', '#8a5a36'
RAD, RAD_D = '#b9c2cc', '#8d97a3'
SKIN, SKIN_D = '#f2c49a', '#d9a477'
SHIRT, SHIRT_D = '#3f8fd6', '#2c6aa6'
DRAG, DRAG_D = '#5cc45a', '#3c9440'
TILE = '#8fd3e0'
GLOW = '#ff5a2a'


def guy(c, x, y, mood='wow', s=1.0):
    c.shape(R(x - 150 * s, y + 150 * s, x + 150 * s, y + 900 * s, 60), SHIRT, shade=(SHIRT_D, 8, 8))
    c.shape(E(x, y, 140 * s, 150 * s), SKIN, shade=(SKIN_D, 8, 8))
    c.shape(np.array([(x - 140 * s, y - 50 * s), (x - 100 * s, y - 170 * s), (x, y - 190 * s),
                      (x + 110 * s, y - 160 * s), (x + 145 * s, y - 50 * s), (x + 40 * s, y - 120 * s)],
                     np.float32), '#2b2b33')
    c.face(x, y + 20 * s, 180 * s, mood)


def radiator(c, x0, y0, x1, y1, n=6):
    c.shape(R(x0, y0, x1, y1, 30), RAD, shade=(RAD_D, 12, 12), width=9)
    w = (x1 - x0) / n
    for k in range(1, n):
        c.line([(x0 + k * w, y0 + 40), (x0 + k * w, y1 - 40)], 9, taper=(0, 0))
    c.shape(R(x0 + 30, y1 - 10, x0 + 90, y1 + 60, 10), RAD_D, width=6)
    c.shape(R(x1 - 90, y1 - 10, x1 - 30, y1 + 60, 10), RAD_D, width=6)


def eyes(c, cx, cy, s=1.0):
    for sx in (-1, 1):
        c.shape(E(cx + sx * 70 * s, cy, 40 * s, 24 * s, rot=-sx * 12), GLOW, width=6)
        c.shape(E(cx + sx * 70 * s, cy + 2, 10 * s, 14 * s), '#1a1a1a', width=3)
        c.line([(cx + sx * 120 * s, cy - 50 * s), (cx + sx * 25 * s, cy - 25 * s)], 12 * s, taper=(2, 2))


def dragon(c, x, y, s=1.0):
    c.line([(x + 120 * s, y + 120 * s), (x + 260 * s, y + 150 * s), (x + 300 * s, y + 60 * s)], 26 * s, taper=(4, 14))
    for sx in (-1, 1):                                                          # wings
        c.shape(np.array([(x + sx * 90 * s, y), (x + sx * 260 * s, y - 160 * s), (x + sx * 230 * s, y + 10 * s),
                          (x + sx * 150 * s, y + 60 * s)], np.float32), DRAG_D, width=7)
    c.shape(E(x, y + 60 * s, 140 * s, 130 * s), DRAG, shade=(DRAG_D, 8, 8), width=8)   # body
    c.shape(E(x, y + 90 * s, 80 * s, 80 * s), '#d9f0a0', width=5)               # belly
    c.shape(E(x, y - 150 * s, 130 * s, 110 * s), DRAG, shade=(DRAG_D, 8, 8), width=8)  # head
    c.shape(E(x, y - 90 * s, 90 * s, 50 * s), DRAG, width=7)                    # snout
    for sx in (-1, 1):
        c.dot(x + sx * 30 * s, y - 100 * s, 7 * s)                              # nostrils
        c.shape(np.array([(x + sx * 70 * s, y - 240 * s), (x + sx * 110 * s, y - 330 * s),
                          (x + sx * 120 * s, y - 230 * s)], np.float32), '#ffe08a', width=6)   # horns
        c.shape(E(x + sx * 55 * s, y - 175 * s, 30 * s, 26 * s), '#ffffff', width=5)
        c.shape(E(x + sx * 50 * s, y - 168 * s, 11 * s, 13 * s), '#1a1a1a', width=3)
        c.line([(x + sx * 100 * s, y - 225 * s), (x + sx * 20 * s, y - 200 * s)], 13 * s, taper=(2, 2))   # brow
    c.line([(x - 40 * s, y - 62 * s), (x + 40 * s, y - 70 * s)], 8 * s, taper=(3, 3))   # grumpy mouth


def coal_bowl(c, x, y, s=1.0):
    c.shape(np.array([(x - 200 * s, y), (x + 200 * s, y), (x + 140 * s, y + 140 * s), (x - 140 * s, y + 140 * s)],
                     np.float32), '#d2483c', shade=('#a8352c', 8, 8), width=8)
    for k in range(7):
        cx = x - 150 * s + k * 50 * s
        c.shape(E(cx, y - 30 * s - 20 * s * (k % 2), 42 * s, 36 * s, rot=k * 20), '#2a2a2e', width=5)


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    # plate 1: the apartment
    c = Cartoon(W, PH, seed=181, boil=2.0)
    c.paper()
    c.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), WALL, knock=False)
    c.fill(np.array([(0, 2150), (W, 2150), (W, PH), (0, PH)], np.float32), FLOOR, knock=False)
    c.line([(0, 2150), (W, 2150)], 8, taper=(0, 0))
    radiator(c, 120, 1350, 760, 2120)
    eyes(c, 440, 1730, 1.1)
    c.speed_lines((300, 1290), (600, 1290), angle=90, n=5)
    c.note('GRRR', 440, 1180, 110, anchor='m', colour='#c0331f', rot=-4)
    guy(c, 1080, 1180, 'wow', 1.05)
    c.stage('room')
    c.shape(E(1180, 1620, 190, 50), '#ffffff', width=7)                         # plate
    c.shape(R(1080, 1460, 1280, 1610, 30), '#1f1a18', width=7)                  # burnt toast
    c.steam(1130, 1430, 160); c.steam(1230, 1430, 140)
    c.stage('toast')
    c.save(str(out / 'flat.png'), stages_dir=str(out / 'flat'))

    # plate 2: the shower
    def bath(f):
        f.paper()
        f.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), TILE, knock=False)
        for y in range(0, PH, 180):
            f.line([(0, y), (W, y)], 4, taper=(0, 0))
        for x in range(0, W, 180):
            f.line([(x, 0), (x, PH)], 4, taper=(0, 0))
        f.line([(200, 300), (720, 300), (720, 520)], 22, taper=(0, 0))          # pipe
        f.shape(E(720, 580, 150, 70), RAD, shade=(RAD_D, 6, 6), width=8)        # shower head
    f = Cartoon(W, PH, seed=182, boil=2.0)
    bath(f)
    guy(f, 720, 1300, 'wow', 1.25)
    for k in range(14):
        xx = 560 + (k * 37) % 330; yy = 720 + (k * 83) % 420
        f.shape(E(xx, yy, 12, 22), '#3b7bd8', width=4)                          # cold drops
    f.note('BRRR', 1160, 1050, 120, anchor='m', colour='#1f4fa8', rot=6)
    f.stage('cold')
    f.save(str(out / 'shower.png'), stages_dir=str(out / 'shower'))
    f = Cartoon(W, PH, seed=184, boil=2.0)
    bath(f)
    guy(f, 720, 1300, 'happy', 1.25)
    for k in range(4):
        f.steam(520 + k * 130, 760, 260)
    f.shape(R(880, 980, 1340, 1200, 40), '#ffffff', width=7)
    f.note('"thank you!"', 1110, 1090, 70, anchor='m', colour='#2a3a8c')
    f.stage('warm')
    f.save(str(out / 'shower2.png'), stages_dir=str(out / 'shower2'))

    # plate 3: the radiator up close
    g = Cartoon(W, PH, seed=183, boil=2.0)
    g.paper()
    g.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), WALL, knock=False)
    g.fill(np.array([(0, 2250), (W, 2250), (W, PH), (0, PH)], np.float32), FLOOR, knock=False)
    radiator(g, 140, 1250, 1300, 2220, n=7)
    g.shape(R(560, 1500, 880, 1960, 20), '#1d1712', width=8)                    # dark gap in the grille
    eyes(g, 720, 1700, 1.0)
    g.stage('eyes')
    g.shape(R(560, 1500, 880, 1960, 20), '#1d1712', width=8)                    # eyes gone: he came out
    dragon(g, 520, 980, 1.25)
    g.steam(450, 700, 180); g.steam(590, 700, 160)
    g.stage('dragon')
    coal_bowl(g, 1060, 1100, 1.0)
    g.shape(R(880, 760, 1260, 940, 14), '#fff8e6', width=6)
    g.note('RENT', 1070, 850, 90, anchor='m', colour='#c0331f')
    g.stage('coal')
    g.save(str(out / 'radiator.png'), stages_dir=str(out / 'radiator'))


EPISODE = dict(
    chapter='Ninety a Month',
    title="He Rented the Cheapest Apartment in Town. Now He Knows Why. #shorts",
    description="The apartment cost $90 a month. Then the radiator growled, the toast came out pre-burnt and the "
                "shower only warmed up after a polite thank you…\n\nAn original animated story, drawn with code. "
                "Narration is synthetic.",
    tags=['animated story', 'funny story', 'cheap apartment', 'dragon', 'plot twist', 'cartoon', 'short story',
          'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["The cheapest apartment in town cost ninety dollars a month.",
           "The radiator growled whenever he walked past.",
           "Even his morning toast came out burnt.",
           "The shower only ran warm after he said thank you.",
           "So he looked inside the radiator. Something looked back.",
           "A tiny, grumpy dragon. The ninety dollars? That was for his coal."],
    gaps=[0.15, 0.3, 0.3, 0.3, 0.35, 0.4],
    plates=[dict(stages=['flat/00_room.png', 'flat/01_toast.png'], show=[(0, 0), ('L2', 1)]),
            dict(stages=['shower/00_cold.png', 'shower2/00_warm.png'], show=[(0, 0), ('L3:thank', 1)]),
            dict(stages=['radiator/00_eyes.png', 'radiator/01_dragon.png', 'radiator/02_coal.png'],
                 show=[(0, 0), ('L5', 1), ('L5:ninety', 2)])],
    camera=[(0, 720, 1450, 2200), ('L0.end', 720, 1450, 2300), ('L1', 560, 1600, 1600), ('L1.end', 600, 1600, 1800),
            ('L2', 900, 1400, 1800), ('L2.end', 860, 1400, 2000),
            ('L3', 720, PH + 1250, 2100), ('L3.end', 720, PH + 1350, 2300),
            ('L4', 720, 2 * PH + 1700, 1500), ('L4.end', 720, 2 * PH + 1650, 1300),
            ('L5', 720, 2 * PH + 1250, 2300), ('L5:ninety', 760, 2 * PH + 1150, 2200),
            ('END', 740, 2 * PH + 1200, 2400)],
    cards=[dict(at=0, until='L1-0.1', text="$90/MONTH", font='AlfaSlabOne-400', size=100,
                paper=(255, 255, 255), ink=(20, 20, 20), x=540, y=330, rot=-3)],
    caption=dict(y=0.88),
    stamps=[],
    music=dict(sections=[(0, 'L2', ['Am9', 'Fmaj7'], dict(bright=(0.3, 0.4), ticks=True)),
                         ('L2', 'L4', ['Dm9', 'Esus'], dict(bright=(0.4, 0.55), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.35), gain=(1, 0.0), plucks=0.6))],
               events=[('L4:something', 'impact', dict(level=0.45))]),
)
