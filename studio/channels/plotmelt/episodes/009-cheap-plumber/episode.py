"""PlotMelt #009 — the five-dollar plumber (original fiction, exploit-adjacent format).
Plate 1: a kitchen with a leaking sink; a tiny plumber with a cap and a giant spoon, the homeowner shocked next to him;
then the flood stage (water to the knees, a fish swimming past the fridge). Plate 2: the kitchen fully underwater –
an octopus doing the dishes, the homeowner in a snorkel, the sink finally dry-tight; then the front door: the plumber
knocking again (loop). Hand-inked cartoon (claude-drawing-skill: cartoon). No real brands or known characters."""
from pathlib import Path
import numpy as np
from cartoon import Cartoon, WHITE, RED, YELLOW

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
WALL, WALL_D, FLOOR, FLOOR_D = '#f3e3b3', '#dcc68e', '#c98f5a', '#a87140'
SKIN, SKIN_D = '#f2c49a', '#d9a477'
CAP, OVR, OVR_D = '#2f9e8f', '#e08a2e', '#b86a1c'
SHIRT, SHIRT_D = '#7cc48a', '#5aa36a'
WATER, WATER_D = '#5fb8e6', '#3f98c8'
STEEL, STEEL_D = '#c9d2db', '#9aa6b2'


def kitchen(c, floor_y=1900):
    c.paper()
    c.fill(np.array([(0, 0), (W, 0), (W, floor_y), (0, floor_y)], np.float32), WALL, knock=False)
    c.shape(np.array([(0, floor_y), (W, floor_y), (W, PH), (0, PH)], np.float32), FLOOR, shade=(FLOOR_D, 0, 12))
    c.shape(R(60, 1200, 760, 1900, 12), '#e9e2d4', shade=('#cfc6b4', 8, 8))           # counter cabinet
    c.shape(R(40, 1150, 780, 1220, 10), '#8d6b4a')                                     # worktop
    c.shape(R(220, 1150, 600, 1210, 8), STEEL, shade=(STEEL_D, 4, 4))                  # sink
    c.line([(420, 1150), (420, 1010), (500, 1010), (500, 1060)], 16, taper=(0, 0))      # tap
    c.shape(R(1100, 700, 1400, 1900, 30), '#eef3f6', shade=('#c9d5dd', 10, 10))         # fridge
    c.line([(1110, 1150), (1390, 1150)], 6, taper=(0, 0))
    c.shape(R(1130, 900, 1150, 1080, 6), STEEL_D); c.shape(R(1130, 1200, 1150, 1400, 6), STEEL_D)
    c.shape(R(150, 420, 650, 820, 16), '#a9d8f0', width=7)                               # window
    c.line([(400, 420), (400, 820)], 6, taper=(0, 0)); c.line([(150, 620), (650, 620)], 6, taper=(0, 0))


def plumber(c, x, y, mood='grin', s=1.0):
    """tiny plumber, (x, y) = face centre"""
    c.shape(R(x - 95 * s, y + 90 * s, x + 95 * s, y + 470 * s, 40), OVR, shade=(OVR_D, 8, 8))
    c.shape(R(x - 85 * s, y + 470 * s, x - 15 * s, y + 620 * s, 20), OVR_D)
    c.shape(R(x + 15 * s, y + 470 * s, x + 85 * s, y + 620 * s, 20), OVR_D)
    c.shape(E(x, y, 100 * s, 105 * s), SKIN, shade=(SKIN_D, 8, 8))
    c.shape(R(x - 115 * s, y - 120 * s, x + 105 * s, y - 50 * s, 30), CAP)               # cap
    c.shape(E(x - 5 * s, y - 130 * s, 30 * s, 30 * s), '#f4f0e6')                        # beanie bobble
    c.shape(R(x - 60 * s, y + 160 * s, x + 60 * s, y + 230 * s, 10), '#f4f0e6')        # pocket with a tag
    c.face(x, y - 5 * s, 130 * s, mood, blush=False)


def spoon(c, x, y, s=1.0):
    """giant spoon held upright; (x, y) = bottom of the handle"""
    c.shape(R(x - 22 * s, y - 520 * s, x + 22 * s, y, 18), STEEL, shade=(STEEL_D, 4, 4))
    c.shape(E(x, y - 640 * s, 95 * s, 140 * s), STEEL, shade=(STEEL_D, 8, 8))
    c.glint(E(x - 30 * s, y - 660 * s, 25 * s, 60 * s, a0=110, a1=250), 6)


def owner(c, x, y, mood='wow', snorkel=False):
    c.shape(R(x - 130, y + 130, x + 130, y + 760, 50), SHIRT, shade=(SHIRT_D, 8, 8))
    c.shape(E(x, y, 125, 135), SKIN, shade=(SKIN_D, 8, 8))
    c.shape(np.array([(x - 125, y - 30), (x - 80, y - 150), (x + 20, y - 175), (x + 120, y - 110), (x + 128, y - 30),
                      (x + 40, y - 100), (x - 50, y - 85)], np.float32), '#4b3426')
    c.face(x, y + 20, 160, mood)
    if snorkel:
        c.shape(R(x - 115, y - 60, x + 115, y + 30, 30), '#ffd84a', width=7)            # mask
        c.shape(R(x + 120, y - 260, x + 150, y + 40, 12), '#ff7a3a')                     # snorkel tube


def fish(c, x, y, s=1.0, col='#ff9f3a', flip=False):
    k = -1 if flip else 1
    c.shape(E(x, y, 90 * s, 55 * s), col)
    c.shape(np.array([(x - k * 80 * s, y), (x - k * 160 * s, y - 55 * s), (x - k * 160 * s, y + 55 * s)], np.float32), col)
    c.dot(x + k * 45 * s, y - 12 * s, 9 * s)


def water(c, top):
    c.shape(np.array([(0, top), (W, top - 20), (W, PH), (0, PH)], np.float32), WATER, shade=(WATER_D, 0, 14))
    for k in range(4):
        c.line([(60 + k * 360, top + 30), (200 + k * 360, top + 10)], 5, taper=(4, 4))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    c = Cartoon(W, PH, seed=91, boil=2.0)
    kitchen(c)
    for k in range(3):                                                                  # the drip
        c.shape(E(410, 1260 + k * 120, 16, 24), WATER)
    c.shape(E(410, 1880, 90, 22), WATER)
    owner(c, 1000, 1150, 'wow')
    plumber(c, 400, 1360, 'grin', 0.95)
    spoon(c, 620, 1950, 0.9)
    c.note('$5', 690, 1120, 120, anchor='m', colour=RED, rot=-6)
    c.stage('spoon')
    water(c, 1600)
    fish(c, 1150, 1760, 1.1)
    fish(c, 300, 2150, 0.8, '#ffd84a', flip=True)
    c.speed_lines((1300, 1700), (1300, 1820), angle=0, n=3)
    c.stage('flood')
    c.save(str(out / 'kitchen.png'), stages_dir=str(out / 'kitchen'))

    k = Cartoon(W, PH, seed=92, boil=2.0)
    kitchen(k)
    water(k, 120)
    owner(k, 1000, 1150, 'happy', snorkel=True)
    k.shape(E(380, 980, 170, 150), '#c96bc4', shade=('#a64ea1', 8, 8))                  # octopus doing dishes
    k.face(380, 990, 150, 'happy', blush=True)
    for a in range(6):
        ang = np.radians(200 + a * 28)
        k.line([(380 + 120 * np.cos(ang), 1050 - 60 * np.sin(ang)), (380 + 260 * np.cos(ang), 1180 - 140 * np.sin(ang)),
                (380 + 300 * np.cos(ang), 1260 - 120 * np.sin(ang))], 26, taper=(2, 12))
    k.shape(E(160, 1250, 80, 20), WHITE); k.shape(E(600, 1240, 80, 20), WHITE)          # plates
    fish(k, 1120, 600, 1.0); fish(k, 300, 1700, 0.9, '#ffd84a', flip=True); fish(k, 800, 2100, 0.7)
    for bx, by in ((700, 400), (760, 300), (680, 220), (1250, 1600), (1290, 1480)):
        k.shape(E(bx, by, 22, 22), '#bfe6f7', width=4)
    k.note('NO LEAK!', 420, 1500, 90, anchor='m', colour=RED, rot=-4)
    k.stage('aquarium')
    k.shape(R(1000, 300, 1440, 2100, 10), '#7a4b2a', shade=('#5e381e', 8, 8))           # front door opens
    k.shape(R(1040, 360, 1440, 2080, 6), '#fff2c2')
    plumber(k, 1230, 1320, 'grin', 0.95)
    spoon(k, 1420, 1900, 0.8)
    k.note('KNOCK KNOCK', 1190, 560, 54, anchor='m', colour='#2a2a40', rot=-3)
    k.stage('knock')
    k.save(str(out / 'sea.png'), stages_dir=str(out / 'sea'))


A = ['kitchen/00_spoon.png', 'kitchen/01_flood.png']
B = ['sea/00_aquarium.png', 'sea/01_knock.png']

EPISODE = dict(
    chapter='The Plumber',
    title="He Hired the Cheapest Plumber in Town. Big Mistake. #shorts",
    description="The plumber cost five dollars. He showed up with a spoon. The sink did stop leaking… sort of.\n\n"
                "An original animated story, drawn with code. Narration is synthetic.",
    tags=['animated story', 'funny story', 'plumber', 'plot twist', 'cartoon', 'short story', 'shorts'],
    voice='am_puck',
    lines=["The plumber cost five dollars. He brought a spoon.",
           "He looked at the leaking sink and said: stand back.",
           "Water to the knees. Then a fish swam past the fridge.",
           "By evening, the kitchen was full. An octopus was doing the dishes.",
           "But hey. The sink stopped leaking. He lives in an aquarium now.",
           "Next morning: knock knock. I hear your shower drips."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45, 0.5],
    display=[(0, 'five', '$5.'), (0, 'dollars.', '')],
    plates=[dict(stages=A, show=[(0, 0), ('L2', 1)]),
            dict(stages=B, show=[(0, 0), ('L5', 1)])],
    camera=[(0, 720, 1450, 2000), ('L1', 720, 1420, 2200), ('L1.end', 720, 1380, 2440), ('L2', 720, 1500, 2300),
            ('L2.end', 720, 1500, 2300), ('L3', 720, PH + 1200, 2300), ('L4', 720, PH + 1250, 2440),
            ('L5', 820, PH + 1250, 2200), ('END', 820, PH + 1250, 2100)],
    cards=[dict(at=0, until='L1-0.1', text="THE $5 PLUMBER", font='AlfaSlabOne-400', size=80,
                paper=(255, 255, 255), ink=(20, 20, 20), x=540, y=230, rot=-2)],
    caption=dict(y=0.88),
    stamps=[dict(at='L4:aquarium', text='FIXED?', size=90, color=(200, 40, 30), x=540, y=260, rot=-6, until='L5')],
    music=dict(sections=[(0, 'L2', ['Cmaj9', 'Fmaj7'], dict(bright=(0.3, 0.4), ticks=True)),
                         ('L2', 'L4', ['Dm9', 'G6'], dict(bright=(0.4, 0.55), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.6))],
               events=[('L5:knock', 'impact', dict(level=0.4))]),
)
