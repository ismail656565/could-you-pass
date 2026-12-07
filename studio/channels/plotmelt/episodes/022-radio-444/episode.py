"""PlotMelt #022 — Grandpa's radio only turns on at 4:44 (original fiction, OBJECT MYSTERY exploit).
Plate 1: girl's bedroom at night, the old wooden radio glowing at 4:44, her shocked face next to it; stage: sound.
Plate 2: the radio's back opened: a small tape player wired to an old timer; stage: Grandpa's label.
Plate 3: the girl hugging the radio, music notes, warm light.
Hand-inked cartoon (claude-drawing-skill: cartoon). No real brands, songs or known characters. Warm, no ghosts."""
from pathlib import Path
import math
import numpy as np
from cartoon import Cartoon

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
WALL, FLOOR = '#3d4f86', '#8a5a3a'
WOOD, WOOD_D = '#b0703a', '#8a5226'
GRILLE, GLOW = '#e9d7a8', '#ffe27a'
SKIN, SKIN_D = '#f2c49a', '#d9a477'
TOP, TOP_D = '#5fb7a0', '#3f907c'
HAIR = '#7a3b1e'


def girl(c, x, y, mood='wow', s=1.0):
    c.shape(np.array([(x - 175 * s, y - 60 * s), (x - 150 * s, y - 190 * s), (x, y - 235 * s), (x + 150 * s, y - 190 * s),
                      (x + 175 * s, y - 60 * s), (x + 190 * s, y + 300 * s), (x - 190 * s, y + 300 * s)], np.float32), HAIR)
    c.shape(R(x - 150 * s, y + 190 * s, x + 150 * s, y + 900 * s, 60), TOP, shade=(TOP_D, 8, 8))
    c.shape(E(x, y, 140 * s, 150 * s), SKIN, shade=(SKIN_D, 8, 8))
    c.shape(np.array([(x - 140 * s, y - 50 * s), (x - 100 * s, y - 165 * s), (x, y - 190 * s), (x + 100 * s, y - 165 * s),
                      (x + 140 * s, y - 50 * s), (x + 40 * s, y - 120 * s), (x - 60 * s, y - 115 * s)], np.float32), HAIR)
    c.face(x, y + 20 * s, 180 * s, mood)


def radio(c, x, y, s=1.0, glow=True):
    if glow:
        c.shape(E(x, y, 500 * s, 420 * s), GLOW, width=0)
    c.shape(R(x - 380 * s, y - 300 * s, x + 380 * s, y + 300 * s, 70 * s), WOOD, shade=(WOOD_D, 12, 12), width=9)
    c.shape(E(x - 150 * s, y + 20 * s, 180 * s, 180 * s), GRILLE, width=7)
    for k in range(-3, 4):
        c.line([(x - 150 * s + k * 45 * s, y - 140 * s), (x - 150 * s + k * 45 * s, y + 180 * s)], 5, taper=(0, 0))
    c.shape(R(x + 70 * s, y - 210 * s, x + 320 * s, y - 60 * s, 18), '#2a2018', width=6)        # time window
    c.note('4:44', x + 195 * s, y - 135 * s, int(90 * s), anchor='m', colour=GLOW)
    for k, xx in enumerate((x + 130 * s, x + 260 * s)):
        c.shape(E(xx, y + 120 * s, 55 * s, 55 * s), '#d9a35a', shade=(WOOD_D, 5, 5), width=6)
    c.line([(x - 250 * s, y - 300 * s), (x - 330 * s, y - 520 * s)], 8, taper=(0, 4))            # antenna


def music_note(c, x, y, s=1.0):
    c.shape(E(x, y, 40 * s, 30 * s, rot=-20), '#2a2a2a', width=4)
    c.line([(x + 36 * s, y - 6 * s), (x + 36 * s, y - 150 * s)], 9, taper=(0, 0))
    c.line([(x + 36 * s, y - 150 * s), (x + 100 * s, y - 110 * s)], 9, taper=(0, 0))


def room(c):
    c.paper()
    c.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), WALL, knock=False)
    c.fill(np.array([(0, 2150), (W, 2150), (W, PH), (0, PH)], np.float32), FLOOR, knock=False)
    c.line([(0, 2150), (W, 2150)], 8, taper=(0, 0))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    # plate 1: the radio wakes up
    c = Cartoon(W, PH, seed=221, boil=2.0)
    room(c)
    c.shape(R(80, 300, 380, 800, 16), '#1d2752', width=8)                                     # night window
    c.shape(E(230, 450, 60, 60), '#fff3a6', width=6)
    c.shape(R(200, 1500, 1300, 1600, 20), WOOD_D, width=8)                                    # shelf/desk
    radio(c, 560, 1180, 0.95)
    girl(c, 1120, 1000, 'wow', 0.95)
    c.speed_lines((900, 1180), (1000, 1180), angle=90, n=4)
    c.stage('radio')
    music_note(c, 300, 820, 1.0); music_note(c, 820, 700, 0.8); music_note(c, 220, 1950, 0.9)
    c.stage('sound')
    c.save(str(out / 'room.png'), stages_dir=str(out / 'room'))

    # plate 2: the back of the radio
    f = Cartoon(W, PH, seed=222, boil=2.0)
    f.paper()
    f.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), WOOD, knock=False)
    f.shape(R(120, 500, 1320, 2100, 50), '#2a1a10', width=9)
    f.shape(R(240, 700, 900, 1150, 24), '#cfd3da', width=8)                                   # tape player
    f.shape(R(320, 780, 820, 1060, 18), '#3a3f4a', width=6)
    for xx in (450, 690):
        f.shape(E(xx, 920, 70, 70), '#f2f2f2', width=6); f.shape(E(xx, 920, 22, 22), '#3a3f4a', width=4)
    f.shape(E(1050, 1500, 190, 190), '#fff6dc', shade=('#e0d0a8', 6, 6), width=8)            # old timer dial
    for k in range(12):
        a = math.radians(k * 30)
        f.line([(1050 + 150 * math.sin(a), 1500 - 150 * math.cos(a)), (1050 + 172 * math.sin(a), 1500 - 172 * math.cos(a))], 6, taper=(0, 0))
    f.line([(1050, 1500), (1050 + 100 * math.sin(math.radians(142)), 1500 - 100 * math.cos(math.radians(142)))], 16, taper=(0, 6))
    f.line([(1050, 1500), (1050 + 140 * math.sin(math.radians(264)), 1500 - 140 * math.cos(math.radians(264)))], 10, taper=(0, 4))
    f.line([(900, 950), (1000, 1100), (1050, 1310)], 10, taper=(0, 0))                          # wires
    f.line([(560, 1150), (520, 1500), (860, 1520)], 10, taper=(0, 0))
    f.sparkle(780, 760, 26, GLOW)
    f.stage('open')
    f.shape(R(200, 1700, 1240, 2040, 14), '#fff8e6', width=7)                                  # Grandpa's label
    f.note('For her birthday. 4:44 -', 720, 1820, 62, anchor='m', colour='#2a3a8c')
    f.note('the minute she was born.', 720, 1940, 62, anchor='m', colour='#2a3a8c')
    f.stage('label')
    f.save(str(out / 'back.png'), stages_dir=str(out / 'back'))

    # plate 3: hug
    g = Cartoon(W, PH, seed=223, boil=2.0)
    room(g)
    g.shape(R(150, 1500, 1300, 1600, 20), WOOD_D, width=8)
    radio(g, 520, 1180, 0.9)
    girl(g, 1060, 1050, 'happy', 0.95)
    g.arm((1000, 1350), (820, 1180), bend=0.2, width=8, hand=34, glove=SKIN)
    music_note(g, 300, 650, 1.0); music_note(g, 760, 560, 0.8)
    g.burst(1180, 520, 70, 60, '#f39ab5', spikes=10, depth=0.2)
    g.stage('warm')
    g.save(str(out / 'warm.png'), stages_dir=str(out / 'warm'))


EPISODE = dict(
    chapter='Four Forty-Four',
    title="Grandpa's Radio Only Plays at 4:44. So I Listened. #shorts",
    description="Grandpa's old radio only turns on at 4:44. Tonight it played a song from 1962 – and said my name. "
                "So I opened the back…\n\nAn original animated story, drawn with code. Narration is synthetic.",
    tags=['animated story', 'wholesome story', 'grandpa', 'old radio', 'plot twist', 'cartoon', 'short story', 'shorts'],
    voice='am_puck',
    punch=0.08,
    say={'4:44': 'four forty-four'},
    lines=["Grandpa's old radio only ever turns on at exactly 4:44.",
           "Tonight it played a song from nineteen sixty-two, and then it said my name.",
           "So I opened the back.",
           "Inside was a tiny tape player, wired to an old timer.",
           "And a label in Grandpa's handwriting: for her birthday. 4:44, the minute she was born.",
           "Then his voice crackled: happy birthday, kiddo. I'm still listening."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.35, 0.4],
    display=[(1, 'nineteen', '1962'), (1, 'sixty-two,', '')],
    plates=[dict(stages=['room/00_radio.png', 'room/01_sound.png'], show=[(0, 0), ('L1', 1)]),
            dict(stages=['back/00_open.png', 'back/01_label.png'], show=[(0, 0), ('L4', 1)]),
            dict(stages=['warm/00_warm.png'])],
    camera=[(0, 760, 1150, 1900), ('L0.end', 760, 1150, 2000), ('L1', 720, 1250, 2400), ('L1.end', 720, 1280, 2560),
            ('L2', 720, PH + 1300, 2200), ('L3', 680, PH + 1150, 1700), ('L3.end', 760, PH + 1300, 2000),
            ('L4', 720, PH + 1750, 1500), ('L4.end', 720, PH + 1750, 1600),
            ('L5', 760, 2 * PH + 1150, 2200), ('END', 720, 2 * PH + 1280, 2500)],
    cards=[dict(at=0, until='L1-0.1', text="4:44", font='AlfaSlabOne-400', size=130,
                paper=(255, 255, 255), ink=(20, 20, 20), x=540, y=330, rot=-3)],
    caption=dict(y=0.88),
    stamps=[],
    music=dict(sections=[(0, 'L2', ['Am9', 'Fmaj7'], dict(bright=(0.25, 0.35), ticks=True)),
                         ('L2', 'L4', ['Dm9', 'Esus'], dict(bright=(0.35, 0.55), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.35), gain=(1, 0.0), plucks=0.6))],
               events=[('L3', 'impact', dict(level=0.4))]),
)
