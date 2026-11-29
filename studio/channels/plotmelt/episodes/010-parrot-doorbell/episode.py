"""PlotMelt #010 — the parrot who says one name every night (original fiction, exploit format: pet + repeated odd
behaviour + cosy twist). Plate 1: living room at night, a big green parrot on its perch shouting 'HELLO, MARGARET!',
the owner (first person) startled; then the owner with old house papers. Plate 2: the front door – a letter, the
doorbell; then a tiny old lady at the door and the parrot going wild with joy (loop to line 1). Hand-inked cartoon
(claude-drawing-skill: cartoon). No real people, brands or known characters."""
from pathlib import Path
import numpy as np
from cartoon import Cartoon, WHITE, RED, YELLOW

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
NIGHT, NIGHT_D, RUG = '#3b4a7a', '#2e3a62', '#b0564a'
DAYWALL, FLOOR, FLOOR_D = '#f6e2b8', '#c98f5a', '#a87140'
SKIN, SKIN_D = '#f2c49a', '#d9a477'
GREEN, GREEN_D, BEAK = '#3fbf5a', '#2a9443', '#ffb52e'
SHIRT, SHIRT_D = '#e86a5a', '#c24f42'


def parrot(c, x, y, s=1.0, wings_up=False):
    """(x, y) = head centre, parrot facing left"""
    c.shape(np.array([(x + 40 * s, y + 380 * s), (x + 180 * s, y + 820 * s), (x + 90 * s, y + 830 * s),
                      (x - 10 * s, y + 400 * s)], np.float32), '#2f7fd6')                          # tail
    c.shape(E(x + 30 * s, y + 260 * s, 150 * s, 230 * s, rot=-12), GREEN, shade=(GREEN_D, 10, 10))  # body
    if wings_up:
        for k in (-1, 1):
            c.shape(E(x + 30 * s + k * 200 * s, y + 120 * s, 70 * s, 220 * s, rot=k * 35), GREEN_D)
    else:
        c.shape(E(x + 80 * s, y + 280 * s, 80 * s, 170 * s, rot=-15), GREEN_D)                     # wing
    c.shape(E(x, y, 120 * s, 115 * s), GREEN, shade=(GREEN_D, 8, 8))                            # head
    c.shape(np.array([(x - 90 * s, y - 30 * s), (x - 200 * s, y + 10 * s), (x - 150 * s, y + 100 * s),
                      (x - 90 * s, y + 60 * s)], np.float32), BEAK)                                # beak (open)
    c.shape(np.array([(x - 90 * s, y + 70 * s), (x - 150 * s, y + 110 * s), (x - 85 * s, y + 110 * s)], np.float32),
            '#e0902a')
    c.shape(E(x - 20 * s, y - 25 * s, 32 * s, 32 * s), WHITE)
    c.dot(x - 28 * s, y - 25 * s, 16 * s)
    for fx in (-30, 50):                                                                           # feet
        c.line([(x + fx * s, y + 480 * s), (x + fx * s, y + 520 * s)], 12 * s, taper=(0, 0))


def bubble(c, x, y, text, size, w, h, tail):
    c.shape(E(x, y, w, h), WHITE, width=8)
    c.shape(np.array([tail, (x + w * 0.1, y + h * 0.7), (x + w * 0.4, y + h * 0.6)], np.float32), WHITE, width=0)
    c.note(text, x, y, size, anchor='m', colour=RED, rot=-3)


def person(c, x, y, mood='wow', hair='#4b3426', shirt=SHIRT, shirt_d=SHIRT_D):
    c.shape(R(x - 140, y + 140, x + 140, y + 800, 50), shirt, shade=(shirt_d, 8, 8))
    c.shape(E(x, y, 130, 140), SKIN, shade=(SKIN_D, 8, 8))
    c.shape(np.array([(x - 130, y - 30), (x - 90, y - 150), (x + 10, y - 180), (x + 120, y - 120), (x + 132, y - 30),
                      (x + 40, y - 100), (x - 50, y - 90)], np.float32), hair)
    c.face(x, y + 20, 165, mood)


def grandma(c, x, y):
    c.shape(R(x - 120, y + 120, x + 120, y + 620, 50), '#9a7fd1', shade=('#7c63b0', 8, 8))        # cardigan
    c.shape(E(x, y, 115, 125), SKIN, shade=(SKIN_D, 8, 8))
    c.shape(E(x, y - 150, 80, 60), '#e8e8ee', shade=('#c4c4cf', 6, 6))                           # grey bun
    c.shape(np.array([(x - 118, y - 10), (x - 80, y - 120), (x + 80, y - 120), (x + 118, y - 10), (x + 60, y - 80),
                      (x - 60, y - 80)], np.float32), '#e8e8ee')
    c.face(x, y + 20, 145, 'happy')
    for gx in (-45, 45):                                                                           # glasses
        c.shape(E(x + gx, y + 5, 36, 30), '#ffffff00' if False else '#f7f2e6', width=6)
    c.line([(x - 9, y + 5), (x + 9, y + 5)], 6, taper=(0, 0))
    c.shape(R(x + 120, y + 300, x + 150, y + 640, 10), '#6b4a2e')                                 # walking stick


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    c = Cartoon(W, PH, seed=101, boil=2.0)
    c.paper()
    c.fill(np.array([(0, 0), (W, 0), (W, 2000), (0, 2000)], np.float32), NIGHT, knock=False)
    c.shape(np.array([(0, 2000), (W, 2000), (W, PH), (0, PH)], np.float32), FLOOR, shade=(FLOOR_D, 0, 12))
    c.shape(R(950, 260, 1350, 760, 16), '#1d2547', width=7)                                       # window + moon
    c.shape(E(1210, 400, 60, 60), '#fff3b0')
    c.shape(E(200, 1150, 100, 100), '#f7f2e6', width=8)                                            # clock at nine
    c.line([(200, 1150), (200, 1080)], 9, taper=(0, 0)); c.line([(200, 1150), (130, 1150)], 9, taper=(0, 0))
    c.line([(380, 1420), (1180, 1420)], 22, taper=(0, 0))                                         # perch
    c.line([(1180, 1420), (1180, 2100)], 20, taper=(0, 0))
    parrot(c, 820, 900, 1.0)
    bubble(c, 520, 640, 'HELLO, MARGARET!', 64, 330, 150, (640, 820))
    person(c, 420, 1820, 'wow')
    c.stage('hello')
    c.shape(R(560, 1880, 1040, 2420, 8), '#f4ead2', shade=('#d8caa8', 6, 6))                       # old house papers
    c.note('HOUSE DEED', 800, 1960, 54, anchor='m', colour='#2a2a40', rot=-2)
    c.note('OWNER:', 700, 2090, 46, anchor='m', colour='#2a2a40', rot=-2)
    c.note('MARGARET', 800, 2210, 74, anchor='m', colour=RED, rot=-3)
    c.stage('papers')
    c.save(str(out / 'night.png'), stages_dir=str(out / 'night'))

    k = Cartoon(W, PH, seed=102, boil=2.0)
    k.paper()
    k.fill(np.array([(0, 0), (W, 0), (W, 2000), (0, 2000)], np.float32), DAYWALL, knock=False)
    k.shape(np.array([(0, 2000), (W, 2000), (W, PH), (0, PH)], np.float32), FLOOR, shade=(FLOOR_D, 0, 12))
    k.shape(R(820, 500, 1400, 2010, 10), '#7a4b2a', shade=('#5e381e', 8, 8))                      # open door
    k.shape(R(860, 560, 1400, 2000, 6), '#bfe6f7')
    k.shape(R(700, 900, 760, 960, 12), '#d9b44a')                                                  # doorbell
    k.note('DING DONG', 560, 760, 70, anchor='m', colour=RED, rot=-5)
    person(k, 360, 1500, 'wow')
    k.shape(R(420, 1720, 640, 1860, 6), WHITE)                                                     # letter in hand
    k.line([(420, 1720), (530, 1800), (640, 1720)], 5, taper=(0, 0))
    k.stage('bell')
    grandma(k, 1130, 1380)
    parrot(k, 640, 520, 0.8, wings_up=True)
    k.sparkle(380, 360, 40); k.sparkle(1000, 330, 34); k.sparkle(860, 1100, 30)
    for hx, hy in ((470, 900), (980, 760)):
        k.shape(np.array([(hx, hy + 40), (hx - 45, hy - 5), (hx - 25, hy - 40), (hx, hy - 20), (hx + 25, hy - 40),
                          (hx + 45, hy - 5)], np.float32), RED)
    k.stage('margaret')
    k.save(str(out / 'door.png'), stages_dir=str(out / 'door'))


A = ['night/00_hello.png', 'night/01_papers.png']
B = ['door/00_bell.png', 'door/01_margaret.png']

EPISODE = dict(
    chapter='Hello, Margaret',
    title="My Parrot Says One Name Every Night. Nobody Here Has It. #shorts",
    description="Every night at nine, my parrot says 'Hello, Margaret.' Nobody in this house is called Margaret. "
                "So I went looking for her.\n\nAn original animated story, drawn with code. Narration is synthetic.",
    tags=['animated story', 'parrot', 'funny story', 'plot twist', 'cartoon', 'wholesome', 'short story', 'shorts'],
    voice='am_puck',
    lines=["Every night at nine, my parrot says: Hello, Margaret.",
           "Nobody in this house is called Margaret. Not me. Not anyone.",
           "So I dug out the old papers for the house. And there she was.",
           "Margaret lived here long ago. She raised this parrot.",
           "I wrote her a letter. One week later, the doorbell rang.",
           "A tiny old lady at the door. The parrot went wild. Hello, Margaret!"],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45, 0.5],
    display=[(0, 'nine,', '9:00,')],
    plates=[dict(stages=A, show=[(0, 0), ('L2:and', 1)]),
            dict(stages=B, show=[(0, 0), ('L5', 1)])],
    camera=[(0, 720, 1250, 2300), ('L1', 720, 1300, 2440), ('L2', 720, 1300, 2440), ('L2:and', 720, 1700, 1900),
            ('L3', 720, 1700, 1900), ('L3.end', 720, 1500, 2400), ('L4', 720, PH + 1300, 2440),
            ('L5', 760, PH + 1100, 2200), ('END', 760, PH + 1150, 2300)],
    cards=[dict(at=0, until='L1-0.1', text="WHO IS MARGARET?", font='AlfaSlabOne-400', size=78,
                paper=(255, 255, 255), ink=(20, 20, 20), x=540, y=170, rot=-2)],
    caption=dict(y=0.88),
    stamps=[dict(at='L5:the', text='SHE CAME BACK', size=84, color=(200, 40, 30), x=540, y=1560, rot=-6)],
    music=dict(sections=[(0, 'L2', ['Am9', 'Fmaj7'], dict(bright=(0.25, 0.35), ticks=True)),
                         ('L2', 'L4', ['Dm9', 'Esus'], dict(bright=(0.35, 0.5), pulse=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.35), gain=(1, 0.0), plucks=0.6))],
               events=[('L4:one', 'impact', dict(level=0.35))]),
)
