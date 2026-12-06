"""PlotMelt #020 — Dad set up the smart home (original fiction, CHAOS exploit format).
Plate 1: living room — Dad tangled in cables; stage: the lamp that needs a clap and a please.
Plate 2: kitchen — the fridge locked at nine; then the hall: polka doorbell + a vacuum following Dad like a puppy.
Plate 3: the smart speaker; then Grandma with the tablet, the real admin.
Hand-inked cartoon (claude-drawing-skill: cartoon). No real brands or known characters."""
from pathlib import Path
import numpy as np
from cartoon import Cartoon

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
WALL, FLOOR = '#7cc4b8', '#a86b3c'
KITCHEN = '#f2d36b'
SKIN, SKIN_D = '#f2c49a', '#d9a477'
SHIRT, SHIRT_D = '#e0553f', '#b03e2c'
CABLE = ['#2b2b33', '#3f8fd6', '#5cc45a', '#ffb020']
GRAN, GRAN_D = '#9b6bd1', '#7448a8'


def bg(c, colour, floor, fy=2250):
    c.paper()
    c.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), colour, knock=False)
    c.fill(np.array([(0, fy), (W, fy), (W, PH), (0, PH)], np.float32), floor, knock=False)
    c.line([(0, fy), (W, fy)], 8, taper=(0, 0))


def dad(c, x, y, mood='wow', s=1.0):
    c.shape(R(x - 160 * s, y + 150 * s, x + 160 * s, y + 900 * s, 60), SHIRT, shade=(SHIRT_D, 8, 8))
    c.shape(E(x, y, 145 * s, 155 * s), SKIN, shade=(SKIN_D, 8, 8))
    c.shape(np.array([(x - 145 * s, y - 40 * s), (x - 100 * s, y - 165 * s), (x, y - 185 * s),
                      (x + 105 * s, y - 160 * s), (x + 148 * s, y - 40 * s), (x + 40 * s, y - 115 * s)],
                     np.float32), '#6b4a2e')                                         # messy hair
    c.face(x, y + 10 * s, 180 * s, mood)
    c.shape(R(x - 75 * s, y + 92 * s, x + 75 * s, y + 118 * s, 12), '#6b4a2e', width=5)  # moustache


def cables(c, x, y, s=1.0):
    for k in range(8):
        a = k * 0.8
        pts = [(x + np.cos(a + t) * (130 + 70 * np.sin(3 * t + k)) * s,
                y + np.sin(a + t * 1.3) * (100 + 50 * np.cos(2 * t)) * s) for t in np.linspace(0, 5.5, 16)]
        c.line(pts, 12 * s, taper=(4, 4))
    for k, col in enumerate(CABLE):
        c.shape(R(x - 260 * s + k * 140 * s, y + 200 * s, x - 180 * s + k * 140 * s, y + 270 * s, 10), col,
                width=5)


def gran(c, x, y, s=1.0):
    c.shape(R(x - 170 * s, y + 150 * s, x + 170 * s, y + 950 * s, 70), GRAN, shade=(GRAN_D, 8, 8))
    c.shape(E(x, y - 190 * s, 85 * s, 70 * s), '#d8d8e0', width=7)                 # bun
    c.shape(E(x, y, 145 * s, 155 * s), SKIN, shade=(SKIN_D, 8, 8))
    c.shape(np.array([(x - 150 * s, y - 20 * s), (x - 120 * s, y - 130 * s), (x, y - 165 * s),
                      (x + 120 * s, y - 130 * s), (x + 150 * s, y - 20 * s), (x, y - 95 * s)], np.float32),
            '#d8d8e0')
    c.face(x, y + 20 * s, 175 * s, 'wink')
    for sx in (-1, 1):
        c.outline(E(x + sx * 60 * s, y + 12 * s, 44 * s, 38 * s), width=6)          # glasses
    # tablet
    c.shape(R(x + 140 * s, y + 330 * s, x + 480 * s, y + 590 * s, 24), '#2a2a2e', width=8)
    c.shape(R(x + 165 * s, y + 355 * s, x + 455 * s, y + 565 * s, 14), '#7fe0ff', width=4)


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    # plate 1: living room
    c = Cartoon(W, PH, seed=201, boil=2.0)
    bg(c, WALL, FLOOR, 2200)
    dad(c, 720, 1080, 'wow', 1.2)
    cables(c, 720, 1820, 1.5)
    c.speed_lines((470, 800), (970, 800), angle=90, n=5)
    c.stage('tangle')
    c.line([(1150, 0), (1150, 330)], 8, taper=(0, 0))                               # lamp
    c.shape(np.array([(1030, 330), (1270, 330), (1340, 520), (960, 520)], np.float32), '#ffe08a', width=8)
    for k in range(5):
        a = np.radians(215 + k * 27)
        c.line([(1150 + np.cos(a) * 230, 560 - np.sin(a) * 130),
                (1150 + np.cos(a) * 330, 560 - np.sin(a) * 230)], 7, taper=(2, 2))
    c.note('CLAP CLAP', 640, 700, 100, anchor='m', colour='#c0331f', rot=-6)
    c.note('...PLEASE', 660, 850, 90, anchor='m', colour='#1f4fa8', rot=-3)
    c.stage('lamp')
    c.save(str(out / 'room.png'), stages_dir=str(out / 'room'))

    # plate 2a: kitchen, fridge locked
    k = Cartoon(W, PH, seed=202, boil=2.0)
    bg(k, KITCHEN, '#c9d4dc')
    k.shape(R(330, 560, 1110, 2240, 50), '#e9eef2', shade=('#b9c2cc', 12, 12), width=9)   # fridge
    k.line([(340, 1150), (1100, 1150)], 8, taper=(0, 0))
    k.face(720, 860, 260, 'sleepy')
    k.line([(330, 1330), (720, 1450), (1110, 1330)], 16, taper=(0, 0))                    # chain
    k.shape(E(720, 1450, 75, 85, a0=180, a1=360), '#ffffff', width=12)                     # shackle
    k.shape(R(610, 1440, 830, 1660, 30), '#ffb020', shade=('#c98a10', 8, 8), width=8)     # padlock
    k.dot(720, 1540, 16)
    k.shape(R(500, 220, 940, 450, 30), '#1d1d24', width=7)                                # clock
    k.note('9:00', 720, 335, 120, anchor='m', colour='#ff5a2a')
    k.stage('fridge')
    k.save(str(out / 'kitchen.png'), stages_dir=str(out / 'kitchen'))

    # plate 2b: hall, polka doorbell + puppy vacuum
    h = Cartoon(W, PH, seed=203, boil=2.0)
    bg(h, '#f6a6b2', FLOOR)
    h.shape(R(1080, 440, 1320, 720, 30), '#ffffff', width=8)                               # doorbell
    h.shape(E(1200, 580, 70, 70), '#ffb020', width=7)
    h.note('OOM-PA-PA!', 720, 900, 110, anchor='m', colour='#c0331f', rot=-5)
    for xx, yy in [(330, 600), (560, 660), (860, 600)]:                                     # music notes
        h.dot(xx, yy, 24)
        h.line([(xx + 20, yy), (xx + 20, yy - 100)], 7, taper=(0, 0))
    dad(h, 520, 1250, 'wow', 1.0)
    h.shape(E(1030, 2080, 230, 110), '#5a5f6a', shade=('#3c4048', 8, 8), width=8)        # vacuum
    h.face(1030, 2060, 190, 'happy')
    h.line([(1255, 2050), (1340, 1980), (1300, 1930)], 12, taper=(2, 6))                 # wagging cable
    h.speed_lines((1260, 1880), (1400, 1880), angle=0, n=4)
    h.stage('polka')
    h.save(str(out / 'hall.png'), stages_dir=str(out / 'hall'))

    # plate 3a: the speaker
    g = Cartoon(W, PH, seed=204, boil=2.0)
    g.paper()
    g.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), '#26324a', knock=False)
    g.shape(R(470, 900, 970, 1900, 120), '#3a3f4c', shade=('#2a2e38', 10, 10), width=9)
    g.shape(E(720, 960, 230, 60), '#7fe0ff', width=7)
    g.face(720, 1380, 300, 'smile')
    g.note('WHO IS IN CHARGE?', 720, 560, 96, anchor='m', colour='#ffe08a')
    g.stage('speaker')
    g.save(str(out / 'speaker.png'), stages_dir=str(out / 'speaker'))

    # plate 3b: Grandma, the admin
    q = Cartoon(W, PH, seed=205, boil=2.0)
    bg(q, '#fff1c9', FLOOR)
    q.shape(R(150, 1750, 1290, 2260, 80), '#c0563c', shade=('#923e2a', 10, 10), width=9)   # armchair
    gran(q, 620, 1080, 1.2)
    q.badge(1080, 560, 160, 'ADMIN', colour='#ffd23f', size=64)
    q.sparkle(1320, 380, 40); q.sparkle(840, 380, 28)
    q.stage('gran')
    q.save(str(out / 'gran.png'), stages_dir=str(out / 'gran'))


EPISODE = dict(
    chapter='Ten Minutes',
    title="He Let His Dad Set Up the Smart Home. Big Mistake. #shorts",
    description="Dad promised the smart home would take ten minutes. Three days later the lamp needs a clap and a "
                "please, the fridge locks at nine and the vacuum follows him like a puppy…\n\nAn original animated "
                "story, drawn with code. Narration is synthetic.",
    tags=['animated story', 'funny story', 'smart home', 'dad', 'grandma', 'plot twist', 'cartoon',
          'short story', 'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["Dad said the smart home would take ten minutes.",
           "Day three: the lights only turn on if you clap twice and say please.",
           "At nine every night, the fridge locks itself.",
           "The doorbell plays polka, and the vacuum follows Dad like a puppy.",
           "So Dad shouted: Computer, who is in charge here?",
           "It answered: Grandma. She set it all up while he read the manual."],
    gaps=[0.15, 0.3, 0.3, 0.3, 0.35, 0.4],
    plates=[dict(stages=['room/00_tangle.png', 'room/01_lamp.png'], show=[(0, 0), ('L1', 1)]),
            dict(stages=['kitchen/00_fridge.png', 'hall/00_polka.png'], show=[(0, 0), ('L3', 1)]),
            dict(stages=['speaker/00_speaker.png', 'gran/00_gran.png'], show=[(0, 0), ('L5:grandma', 1)])],
    camera=[(0, 720, 1380, 2050), ('L0.end', 720, 1420, 2300),
            ('L1', 760, 900, 1500), ('L1.end', 740, 1000, 1800),
            ('L2', 720, PH + 1150, 2000), ('L2.end', 720, PH + 1250, 2200),
            ('L3', 720, PH + 1350, 2350), ('L3:vacuum', 820, PH + 1650, 1800), ('L3.end', 820, PH + 1650, 1900),
            ('L4', 720, 2 * PH + 1150, 2000), ('L4.end', 720, 2 * PH + 1250, 2200),
            ('L5', 720, 2 * PH + 1300, 2300), ('L5:grandma', 720, 2 * PH + 1200, 2200),
            ('END', 720, 2 * PH + 1250, 2350)],
    cards=[dict(at=0, until='L1-0.1', text="10 MINUTES", font='AlfaSlabOne-400', size=100,
                paper=(255, 255, 255), ink=(20, 20, 20), x=540, y=330, rot=-3)],
    caption=dict(y=0.88),
    stamps=[],
    music=dict(sections=[(0, 'L2', ['Cmaj7', 'Am7'], dict(bright=(0.4, 0.5), ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'G7'], dict(bright=(0.5, 0.6), pulse=True, ticks=True)),
                         ('L4', 'END', ['Dm9', 'Cmaj9'], dict(bright=(0.5, 0.35), gain=(1, 0.0), plucks=0.6))],
               events=[('L5:grandma', 'impact', dict(level=0.45))]),
)
