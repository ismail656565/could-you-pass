"""PlotMelt #013 — the hundred-year-old diary in my own handwriting (original fiction, uncanny-discovery exploit).
Plate 1: huge open old diary on a table, me peeking in shocked; stage: red circles on the crossed sevens.
Plate 2: old yellow page next to my school notebook — same 7, same spelling mistake; stage: arrows + match.
Plate 3: the diary's last page with a note to me; stage: my pen writing back, me smiling.
Hand-inked cartoon (claude-drawing-skill: cartoon). No real brands or known characters."""
from pathlib import Path
import numpy as np
from cartoon import Cartoon

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
WALL, TABLE, TABLE_D = '#f3d9a4', '#b9733f', '#93562b'
OLD, OLD_D = '#f1dfb0', '#d9be86'
NEW, NEW_D = '#ffffff', '#dfe7f2'
COVER, COVER_D = '#7a3b2e', '#5a271d'
SKIN, SKIN_D = '#f2c49a', '#d9a477'
HAIR = '#6b3a1f'
INKC = '#2a3a8c'
RED = '#d8322a'


def bg(c, top=WALL):
    c.paper()
    c.fill(np.array([(0, 0), (W, 0), (W, 900), (0, 900)], np.float32), top, knock=False)
    c.fill(np.array([(0, 900), (W, 900), (W, PH), (0, PH)], np.float32), TABLE, knock=False)
    for y in (1300, 1800, 2300):
        c.line([(0, y), (W, y + 30)], 3, taper=(0, 0))


def girl(c, x, y, mood='wow', s=1.0):
    """head centre (x, y)"""
    c.shape(E(x, y + 40 * s, 200 * s, 230 * s), HAIR)                                     # hair back
    c.shape(R(x - 190 * s, y + 170 * s, x + 190 * s, y + 520 * s, 70), '#e0485a', shade=('#b8323f', 8, 8))
    c.shape(E(x, y, 150 * s, 160 * s), SKIN, shade=(SKIN_D, 8, 8))
    c.shape(np.array([(x - 160 * s, y - 20 * s), (x - 120 * s, y - 150 * s), (x, y - 190 * s), (x + 120 * s, y - 150 * s),
                      (x + 160 * s, y - 20 * s), (x + 60 * s, y - 120 * s), (x - 60 * s, y - 110 * s)], np.float32), HAIR)
    c.face(x, y + 20 * s, 190 * s, mood)


def scribble(c, x0, x1, y, rows, gap=95, col=INKC, seed=0, skip=()):
    rng = np.random.default_rng(seed)
    for r in range(rows):
        if r in skip: continue
        yy = y + r * gap
        xs = np.linspace(x0, x1 - rng.uniform(0, 160), 40)
        pts = [(xx, yy + 14 * np.sin(xx / 17 + r) + rng.uniform(-3, 3)) for xx in xs]
        c.line(pts, 5, taper=(2, 6), kind='ink')


def seven(c, x, y, s=1.0, col=INKC):
    c.line([(x - 40 * s, y - 60 * s), (x + 40 * s, y - 60 * s), (x - 10 * s, y + 70 * s)], 11 * s, taper=(2, 6))
    c.line([(x - 25 * s, y + 5 * s), (x + 30 * s, y + 5 * s)], 10 * s, taper=(2, 4))


def ring(c, x, y, rx, ry):
    c.line(list(E(x, y, rx, ry, a0=0, a1=340)), 9, taper=(2, 10))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    # plate 1: the diary + me
    c = Cartoon(W, PH, seed=131, boil=2.0)
    bg(c)
    girl(c, 1020, 560, 'wow', 1.2)
    c.shape(R(40, 1050, 1400, 2450, 40), COVER, shade=(COVER_D, 10, 10), width=10)         # open diary
    c.shape(R(80, 1080, 715, 2400, 20), OLD, shade=(OLD_D, 8, 8), width=8)
    c.shape(R(725, 1080, 1360, 2400, 20), OLD, shade=(OLD_D, 8, 8), width=8)
    c.line([(720, 1080), (720, 2400)], 8, taper=(0, 0))
    c.note('1924', 400, 1220, 90, anchor='m', colour=INKC)
    scribble(c, 130, 680, 1360, 11, seed=1, skip=(3, 7))
    scribble(c, 775, 1320, 1220, 12, seed=2, skip=(2, 6, 9))
    for (x, y) in ((260, 1650), (560, 2040), (900, 1420), (1150, 1800), (1000, 2110)):
        seven(c, x, y, 0.9)
    c.stage('diary')
    for (x, y) in ((260, 1650), (560, 2040), (900, 1420), (1150, 1800), (1000, 2110)):
        ring(c, x, y, 85, 95)
    c.stage('circles')
    c.save(str(out / 'diary.png'), stages_dir=str(out / 'diary'))

    # plate 2: old page vs my notebook
    f = Cartoon(W, PH, seed=132, boil=2.0)
    bg(f, '#cfe3f5')
    f.shape(R(60, 400, 700, 2300, 20), OLD, shade=(OLD_D, 10, 10), width=9)
    f.shape(R(740, 440, 1380, 2340, 20), NEW, shade=(NEW_D, 10, 10), width=9)
    for y in range(600, 2300, 110):
        f.line([(760, y), (1360, y)], 2.5, taper=(0, 0))
    f.note('OLD', 380, 560, 80, anchor='m', colour='#7a3b2e')
    f.note('MINE', 1060, 600, 80, anchor='m', colour='#2a3a8c')
    seven(f, 380, 960, 2.2)
    seven(f, 1060, 960, 2.2)
    f.note('definately', 380, 1500, 66, anchor='m', colour=INKC)
    f.note('definately', 1060, 1500, 66, anchor='m', colour=INKC)
    scribble(f, 110, 660, 1750, 4, seed=3)
    scribble(f, 790, 1330, 1750, 4, seed=4)
    f.stage('compare')
    for x in (380, 1060):
        ring(f, x, 960, 170, 220)
        ring(f, x, 1480, 240, 95)
    f.note('=', 720, 1010, 200, anchor='m', colour=RED)
    f.stage('match')
    f.save(str(out / 'compare.png'), stages_dir=str(out / 'compare'))

    # plate 3: the last page
    g = Cartoon(W, PH, seed=133, boil=2.0)
    bg(g)
    g.shape(R(90, 250, 1350, 1900, 30), OLD, shade=(OLD_D, 10, 10), width=10)
    g.note('To the girl', 720, 600, 130, anchor='m', colour=INKC)
    g.note('who writes', 720, 800, 130, anchor='m', colour=INKC)
    g.note('like me:', 720, 1000, 130, anchor='m', colour=INKC)
    g.note('hello.', 720, 1300, 170, anchor='m', colour=INKC)
    girl(g, 300, 2150, 'wow', 0.9)
    g.stage('note')
    g.shape(R(90, 250, 1350, 1900, 30), OLD, shade=(OLD_D, 10, 10), width=10)
    g.note('To the girl', 720, 600, 130, anchor='m', colour=INKC)
    g.note('who writes', 720, 800, 130, anchor='m', colour=INKC)
    g.note('like me:', 720, 1000, 130, anchor='m', colour=INKC)
    g.note('hello.', 720, 1300, 170, anchor='m', colour=INKC)
    g.note('Hello back!', 760, 1650, 140, anchor='m', colour=RED)
    girl(g, 300, 2150, 'happy', 0.9)
    g.shape(np.array([(1020, 1720), (1060, 1700), (1330, 2250), (1290, 2270)], np.float32), '#3a3f6b', width=7)  # pen
    g.stage('reply')
    g.save(str(out / 'last.png'), stages_dir=str(out / 'last'))


A = ['diary/00_diary.png', 'diary/01_circles.png']
B = ['compare/00_compare.png', 'compare/01_match.png']
C = ['last/00_note.png', 'last/01_reply.png']

EPISODE = dict(
    chapter='The Diary',
    title='She Found Her Own Handwriting in a 100-Year-Old Diary. #shorts',
    description="Grandma found a diary from 1924 in the attic. The handwriting in it was mine — "
                "same loops, same crossed sevens, same spelling mistake. Then I turned to the last page…\n\n"
                "An original animated story, drawn with code. Narration is synthetic.",
    tags=['animated story', 'plot twist', 'old diary', 'handwriting', 'great grandmother', 'cartoon',
          'short story', 'wholesome', 'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["The diary was a hundred years old. The handwriting was mine.",
           "Same loops. Same little sevens. Even the same spelling mistake.",
           "Grandma found it in the attic. Her mother wrote it in nineteen twenty-four.",
           "I flipped to the very last page.",
           "In my handwriting, it said: To the girl who writes like me. Hello.",
           "So I picked up a pen and wrote back."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.35, 0.4],
    display=[(2, 'nineteen', '1924.'), (2, 'twenty-four.', '')],
    plates=[dict(stages=A, show=[(0, 0), ('L1:little', 1)]),
            dict(stages=B, show=[(0, 0), ('L1:spelling', 1)]),
            dict(stages=C, show=[(0, 0), ('L5', 1)])],
    camera=[(0, 800, 1150, 2000), ('L0.end', 720, 1400, 2200), ('L1', 720, 1650, 1700),
            ('L1:spelling-0.3', 720, 1650, 1700), ('L1:spelling', 720, PH + 1300, 2300),
            ('L2', 720, PH + 1300, 2400), ('L2.end', 720, PH + 1150, 1900),
            ('L3', 720, 2 * PH + 1100, 2560), ('L4', 720, 2 * PH + 950, 1900),
            ('L4.end', 720, 2 * PH + 1150, 2400), ('L5', 720, 2 * PH + 1280, 2560), ('END', 720, 2 * PH + 1280, 2560)],
    cards=[dict(at=0, until='L1-0.1', text="MY HANDWRITING?", font='AlfaSlabOne-400', size=82,
                paper=(255, 255, 255), ink=(20, 20, 20), x=540, y=190, rot=-2)],
    caption=dict(y=0.88),
    stamps=[],
    music=dict(sections=[(0, 'L2', ['Am9', 'Fmaj7'], dict(bright=(0.25, 0.35), ticks=True)),
                         ('L2', 'L4', ['Dm9', 'Esus'], dict(bright=(0.35, 0.55), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.35), gain=(1, 0.0), plucks=0.6))],
               events=[('L4:hello', 'impact', dict(level=0.4))]),
)
