"""PlotMelt #024 — the $3 thrift-store mirror whose reflection is one second late (original fiction, CHAOS lane with a
new skeleton). Plate 1: her room, the tall mirror with a $3 tag; stage: the reflection waves late. Plate 2: mirror
close-up – reflection yawns first, eats her sandwich, wears her shoes. Plate 3: a sticky note pressed against the
glass from the other side. Hand-inked cartoon (claude-drawing-skill: cartoon). No brands, no known characters, cosy."""
from pathlib import Path
import numpy as np
from cartoon import Cartoon

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
WALL, FLOOR = '#f3b4a0', '#9b6a45'
FRAME, FRAME_D = '#d9a347', '#a8762a'
GLASS, GLASS_D = '#bfe3f2', '#93c6dc'
SKIN, SKIN_D = '#f2c49a', '#d9a477'
TOP, TOP_D = '#6c63d9', '#4c44b0'
HAIR = '#2b1d14'
NOTE = '#ffe45c'


def girl(c, x, y, mood='smile', s=1.0, wave=None, shoes=False, sandwich=False):
    c.shape(np.array([(x - 170 * s, y - 40 * s), (x - 150 * s, y - 190 * s), (x, y - 235 * s), (x + 150 * s, y - 190 * s),
                      (x + 170 * s, y - 40 * s), (x + 120 * s, y + 160 * s), (x - 120 * s, y + 160 * s)], np.float32), HAIR)
    c.shape(R(x - 150 * s, y + 170 * s, x + 150 * s, y + 760 * s, 60 * s), TOP, shade=(TOP_D, 8, 8))
    for dx in (-80, 80):                                                                                   # legs
        c.shape(R(x + (dx - 45) * s, y + 740 * s, x + (dx + 45) * s, y + 1060 * s, 30 * s), '#3a3f6a')
        c.shape(E(x + (dx + 10) * s, y + 1080 * s, (95 if shoes else 70) * s, (45 if shoes else 32) * s),
                '#e2382f' if shoes else '#f4f1ea', width=6)
    c.shape(E(x, y, 140 * s, 150 * s), SKIN, shade=(SKIN_D, 8, 8))
    c.shape(np.array([(x - 140 * s, y - 50 * s), (x - 100 * s, y - 165 * s), (x, y - 190 * s), (x + 100 * s, y - 165 * s),
                      (x + 140 * s, y - 50 * s), (x + 30 * s, y - 120 * s), (x - 60 * s, y - 110 * s)], np.float32), HAIR)
    c.face(x, y + 20 * s, 180 * s, mood)
    if wave:                                                                                                # raised waving arm
        c.arm((x + wave * 140 * s, y + 260 * s), (x + wave * 300 * s, y - 120 * s), bend=-0.2 * wave, width=8, hand=40 * s, glove=SKIN)
    if sandwich:
        c.arm((x - 140 * s, y + 280 * s), (x - 40 * s, y + 170 * s), bend=0.2, width=8, hand=34 * s, glove=SKIN)
        c.shape(R(x - 150 * s, y + 120 * s, x + 30 * s, y + 200 * s, 16), '#f0d28a', width=6)
        c.shape(R(x - 150 * s, y + 150 * s, x + 30 * s, y + 168 * s, 6), '#6fbf4a', width=4)
        c.crumbs(x - 60 * s, y + 260 * s, n=8, spread=(120, 60))


def mirror(c, x, y, rx, ry):
    c.shape(E(x, y, rx + 60, ry + 60), FRAME, shade=(FRAME_D, 12, 12), width=9)
    c.shape(E(x, y, rx, ry), GLASS, shade=(GLASS_D, 14, 14), width=7)


def room(c):
    c.paper()
    c.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), WALL, knock=False)
    c.fill(np.array([(0, 2200), (W, 2200), (W, PH), (0, PH)], np.float32), FLOOR, knock=False)
    c.line([(0, 2200), (W, 2200)], 8, taper=(0, 0))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    # plate 1: the room, mirror left, her right; reflection copies -> then waves late
    c = Cartoon(W, PH, seed=241, boil=2.0)
    room(c)
    mirror(c, 470, 1250, 330, 760)
    girl(c, 470, 820, 'smile', 0.62)                                                                       # reflection
    girl(c, 1100, 1000, 'wow', 0.95)
    c.stage('buy')
    c.shape(E(470, 1250, 330, 760), GLASS, width=0)
    girl(c, 470, 820, 'happy', 0.62, wave=-1)
    c.speed_lines((250, 780), (330, 640), angle=135, n=3)
    c.stage('wave')
    c.save(str(out / 'room.png'), stages_dir=str(out / 'room'))

    # plate 2: mirror close-up – yawn / sandwich / shoes
    for k, (mood, sw, sh) in enumerate((('sleepy', False, False), ('happy', True, False), ('grin', True, True))):
        m = Cartoon(W, PH, seed=242 + k, boil=2.0)
        room(m)
        mirror(m, 720, 1250, 560, 1080)
        girl(m, 720, 700, mood, 0.95, sandwich=sw, shoes=sh)
        if k == 0:
            m.note('Z', 1000, 420, 110, anchor='m', colour='#2a3a8c'); m.note('z', 1100, 330, 80, anchor='m', colour='#2a3a8c')
        if k == 2:
            m.sparkle(470, 1800, 34); m.sparkle(1010, 1830, 28)
        m.stage('x')
        m.save(str(out / f'close{k}.png'), stages_dir=str(out / f'close{k}'))

    # plate 3: knock, then the sticky note from the other side
    g = Cartoon(W, PH, seed=246, boil=2.0)
    room(g)
    mirror(g, 720, 1250, 560, 1080)
    girl(g, 720, 700, 'wink', 0.95)
    g.stage('knock')
    g.shape(R(260, 1300, 1180, 1950, 10), NOTE, shade=('#e8c53a', 10, 10), width=7)
    g.note('Hi! I live here too.', 720, 1480, 74, anchor='m', colour='#2a3a8c')
    g.note('Split the rent?', 720, 1640, 86, anchor='m', colour='#c0392b')
    g.note(':)', 720, 1810, 80, anchor='m', colour='#2a3a8c')
    g.stage('note')
    g.save(str(out / 'note.png'), stages_dir=str(out / 'note'))


EPISODE = dict(
    chapter='The Late Mirror',
    title="She Paid $3 for a Mirror. It Copies Her One Second Late. #shorts",
    description="The thrift store mirror cost three dollars. Then her reflection waved – one second after she did. "
                "And that was only Monday…\n\nAn original animated story, drawn with code. Narration is synthetic.",
    tags=['animated story', 'funny story', 'plot twist', 'mirror', 'thrift store', 'cartoon', 'short story', 'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["She bought a mirror at the thrift store. Just three bucks.",
           "Then her reflection waved. One second after she did.",
           "Next morning, her reflection yawned first.",
           "By Friday it was eating her sandwich. And wearing her shoes.",
           "So she knocked on the glass. Hello?",
           "A sticky note pressed against it from the other side: Hi, I live here too. Split the rent?"],
    gaps=[0.15, 0.35, 0.4, 0.35, 0.4, 0.4],
    plates=[dict(stages=['room/00_buy.png', 'room/01_wave.png'], show=[(0, 0), ('L1:waved', 1)]),
            dict(stages=['close0/00_x.png', 'close1/00_x.png', 'close2/00_x.png'],
                 show=[(0, 0), ('L3', 1), ('L3:wearing', 2)]),
            dict(stages=['note/00_knock.png', 'note/01_note.png'], show=[(0, 0), ('L5', 1)])],
    camera=[(0, 760, 1150, 2000), ('L0.end', 760, 1150, 2100), ('L1', 560, 1100, 1800), ('L1.end', 720, 1200, 2400),
            ('L2', 720, PH + 900, 1700), ('L2.end', 720, PH + 1000, 1900), ('L3', 720, PH + 1100, 2100),
            ('L3:wearing', 720, PH + 1500, 2300), ('L3.end', 720, PH + 1280, 2560),
            ('L4', 720, 2 * PH + 1000, 2000), ('L5', 720, 2 * PH + 1400, 2000), ('END', 720, 2 * PH + 1350, 2300)],
    cards=[dict(at=0, until='L1-0.1', text="$3", font='AlfaSlabOne-400', size=140,
                paper=(255, 255, 255), ink=(20, 20, 20), x=540, y=260, rot=-3)],
    caption=dict(y=0.88),
    stamps=[dict(at='L1:one', until='L2', text='1 SEC LATE', size=90, color=(200, 40, 40), x=540, y=250, rot=-5)],
    music=dict(sections=[(0, 'L2', ['Am9', 'Fmaj7'], dict(bright=(0.3, 0.4), ticks=True)),
                         ('L2', 'L4', ['Dm9', 'Esus'], dict(bright=(0.4, 0.55), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.35), gain=(1, 0.0), plucks=0.6))],
               events=[('L5', 'impact', dict(level=0.4))]),
)
