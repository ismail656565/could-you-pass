"""Myth Dug Up #047 (MYTH BUSTED #3) — Napoleon's height: almost everyone pictures a tiny emperor. He was about average
for a Frenchman of his time, or slightly above. "5 feet 2" was written in French units, whose inch (pouce) was longer
than the English inch; British caricaturists, above all James Gillray, spread "Little Boney".
Plates (notebook style, own designs, generic cartoon figures, no portrait likeness): (A) the MYTH — a tiny emperor under
a giant hat between the legs of two towering guardsmen, red X at the bust, a crown for the ending; (B) the REAL thing —
an ordinary-sized officer between a French and an English measuring stick, both "5 ft 2", drawn TO SCALE
(62 pouces x 2.707 cm = 168 cm; 62 inches x 2.54 cm = 157 cm); (C) a giant quill drawing a tiny emperor, "LONDON 1803".
Facts:
- Fondation Napoleon (napoleon.org, "La taille de Napoleon"): Marchand's memoirs give the total height taken after death
  by Dr Antommarchi, assisted by Marchand, as "5 pieds, 2 pouces, 4 lignes" = about 1.686 m; the author concludes "not
  less than 1.686 m". The small-man legend came from British propaganda and caricaturists after the Peace of Amiens
  broke down ("le petit Boney"); tall bearskins and plumes around him also made him look small.
- History.com ("Was Napoleon short?" / Napoleon complex, Una McIlvenna): French inch 2.7 cm vs English 2.54 cm; three
  French sources (Constant, Gourgaud, Antommarchi) say just over 5 pieds 2 pouces = about 1.67 m, just under 5 ft 6 -
  "a little above average" for a Frenchman of the early 1800s. Gillray's 1803 "Maniac-raving's-or-Little Boney in a
  strong fit" shows a tiny raging Napoleon; the nickname stuck.
- Napoleon crowned himself emperor in Notre-Dame, 2 December 1804 (History.com, This Day in History; World History
  Encyclopedia, "Coronation of Napoleon I").
Facts as of 21 Dec 2026."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from notebook import Notebook, INK, RED, HI

W, H = 1440, 2560
NAVY, WHITE, CREAM, SKIN = '#2b4a86', '#fbfaf4', '#f3ead2', '#f2c9a4'
BLACK, GOLD, REDC, GREY = '#262a33', '#f2b81f', '#d23b30', '#c9ced6'


def mask(pts):
    s = 2
    im = Image.new('L', (W * s, H * s), 0)
    ImageDraw.Draw(im).polygon([(x * s, y * s) for x, y in pts], fill=255)
    return np.asarray(im.resize((W, H), Image.BOX), np.float32) / 255


def ell(cx, cy, rx, ry, a0=0, a1=360, n=60):
    return [(cx + rx * np.cos(a), cy + ry * np.sin(a)) for a in np.deg2rad(np.linspace(a0, a1, n))]


def R(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


class Page:
    """graph paper filling the whole plate + flat marker fills with a pen outline"""
    def __init__(self, seed):
        self.nb = nb = Notebook(W, H, seed=seed)
        paper = np.array([0.972, 0.972, 0.945], np.float32)[None, None] * (0.965 + 0.05 * nb.tooth)[..., None]
        minor, major = nb._grid((slice(0, H), slice(0, W)), 0, 0, 40, 5)
        ink = np.array([0.25, 0.56, 0.72], np.float32)
        g = np.clip(minor * 0.30 + major * 0.28, 0, 1)[..., None]
        nb.img = (paper * (1 - g) + ink * g).astype(np.float32)

    def fill(self, pts, colour, width=9, shade=None):
        nb = self.nb
        m = mask(pts)
        rgb = np.array([int(colour[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255
        tone = rgb[None, None] * (0.95 + 0.07 * nb.tooth)[..., None]
        nb.img = nb.img * (1 - m[..., None]) + tone * m[..., None]
        if shade:                                              # hatching on the right-hand side of the shape
            xs = [p[0] for p in pts]
            cut = min(xs) + (max(xs) - min(xs)) * shade
            nb.hatch(m * (nb.XX > cut), angle=55, spacing=13, pressure=0.7, width=3)
        if width:
            P = []
            q = list(pts) + [pts[0]]
            for a, b in zip(q[:-1], q[1:]):
                k = max(2, int(np.hypot(b[0] - a[0], b[1] - a[1]) / 12))
                P += [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for t in np.linspace(0, 1, k, endpoint=False)]
            nb.pen(P + [P[0], P[1]], width, INK, alpha=1.0, jitter=0.4, smooth=False)

    def line(self, pts, width=8, colour=INK):
        self.nb.pen(pts, width, colour, alpha=1.0, jitter=0.3, smooth=len(pts) > 2)


def bicorne(p, cx, y, s):
    """a very wide hat worn side to side; y = brim line"""
    top = [(cx - 400 * s, y - 10 * s), (cx - 330 * s, y - 120 * s), (cx - 200 * s, y - 235 * s), (cx - 60 * s, y - 300 * s),
           (cx + 60 * s, y - 300 * s), (cx + 200 * s, y - 235 * s), (cx + 330 * s, y - 120 * s), (cx + 400 * s, y - 10 * s),
           (cx + 250 * s, y + 35 * s), (cx, y + 55 * s), (cx - 250 * s, y + 35 * s)]
    p.fill(top, BLACK, 9)
    p.line([(cx - 385 * s, y - 14 * s), (cx - 240 * s, y + 10 * s), (cx, y + 28 * s), (cx + 240 * s, y + 10 * s), (cx + 385 * s, y - 14 * s)],
           13 * s, GOLD)
    for r, c in ((62, '#2f5fb3'), (42, WHITE), (22, REDC)):     # cockade
        p.fill(ell(cx + 150 * s, y - 110 * s, r * s, r * s), c, 4)


def emperor(p, cx, foot, s, crown=False):
    """the tiny cartoon emperor of the myth: huge hat, big head, small body, oversized boots (generic face)"""
    X = lambda x: cx + x * s
    Y = lambda y: foot + y * s
    P = lambda *q: [(X(a), Y(b)) for a, b in q]
    for d in (-1, 1):                                          # breeches + oversized boots
        p.fill(P((d * 15, -330), (d * 125, -330), (d * 120, -190), (d * 20, -190)), WHITE, 7)
        p.fill(P((d * 5, -235), (d * 150, -235), (d * 140, -60), (d * 225, -30), (d * 225, 0), (d * 8, 0)), BLACK, 8)
    p.fill(P((-165, -640), (165, -640), (195, -330), (120, -290), (-120, -290), (-195, -330)), NAVY, 9, shade=0.7)
    p.fill(P((-70, -640), (70, -640), (95, -330), (-95, -330)), WHITE, 7)
    p.fill(P((-120, -470), (60, -640), (110, -640), (-105, -420)), REDC, 5)    # sash
    for k in range(3):
        p.fill(ell(X(45), Y(-540 + k * 75), 11 * s, 11 * s), GOLD, 4)
    for d in (-1, 1):                                          # epaulettes
        p.fill(P((d * 110, -655), (d * 235, -640), (d * 240, -585), (d * 120, -600)), GOLD, 7)
    if crown:                                                  # both arms up, holding the crown over his own hat
        for d in (-1, 1):
            p.fill(P((d * 175, -620), (d * 225, -590), (d * 395, -860), (d * 340, -890)), NAVY, 8)
            p.fill(ell(X(d * 372), Y(-890), 48 * s, 48 * s), SKIN, 7)
    else:                                                      # fists on hips, stamping mad
        for d in (-1, 1):
            p.fill(P((d * 180, -625), (d * 225, -590), (d * 330, -470), (d * 215, -365), (d * 175, -405), (d * 250, -470)), NAVY, 8)
            p.fill(ell(X(d * 190), Y(-380), 42 * s, 42 * s), SKIN, 7)
    p.fill(ell(X(0), Y(-800), 210 * s, 190 * s), SKIN, 9)
    for d in (-1, 1):
        p.fill(ell(X(d * 78), Y(-795), 40 * s, 44 * s), WHITE, 6)
        p.fill(ell(X(d * 70), Y(-790), 17 * s, 19 * s), BLACK, 0)
        if not crown:
            p.line(P((d * 135, -862), (d * 30, -828)), 17 * s)
        p.fill(ell(X(d * 135), Y(-725), 32 * s, 20 * s), '#eb9a86', 0)
    p.line(P((-12, -770), (16, -745), (-10, -735)), 8 * s)
    if crown:
        p.line(P((-65, -700), (0, -665), (65, -700)), 11 * s)
    else:
        p.line(P((-60, -668), (0, -695), (60, -668)), 11 * s)
    if crown:                                                  # no hat: hair, and a golden crown above
        p.fill(P((-212, -815), (-190, -930), (-90, -1005), (40, -1010), (160, -960), (212, -815), (120, -900), (20, -905), (-40, -860), (-80, -905)), '#4a3424', 8)
        p.fill(P((-250, -1040), (-300, -1330), (-150, -1190), (0, -1390), (150, -1190), (300, -1330), (250, -1040)), GOLD, 11, shade=0.72)
        p.fill(P((-262, -1050), (262, -1050), (262, -985), (-262, -985)), '#ffd75a', 9)
        for x, y in ((-300, -1340), (0, -1400), (300, -1340)):
            p.fill(ell(X(x), Y(y), 34 * s, 34 * s), REDC, 7)
        for k in range(5):
            p.fill(ell(X(-200 + k * 100), Y(-1018), 20 * s, 20 * s), REDC if k % 2 else '#2f5fb3', 5)
    else:
        bicorne(p, X(0), Y(-905), s * 1.0)


def giant_legs(p, x):
    """breeches, gaiters and shoes of a towering guardsman, coat tails cut off by the top of the page"""
    p.fill([(x - 215, -30), (x + 215, -30), (x + 205, 560), (x + 120, 640), (x - 120, 640), (x - 205, 560)], NAVY, 11, shade=0.72)
    p.fill([(x - 85, -30), (x + 85, -30), (x + 60, 520), (x - 60, 520)], WHITE, 8)
    for k in range(4):
        p.fill(ell(x, 60 + k * 125, 20, 20), GOLD, 5)
    for d in (-1, 1):
        p.fill([(x + d * 6, 620), (x + d * 175, 620), (x + d * 160, 1330), (x + d * 22, 1330)], WHITE, 9)
        p.fill([(x + d * 14, 1290), (x + d * 178, 1290), (x + d * 150, 2120), (x + d * 28, 2120)], BLACK, 9)
        for k in range(6):
            p.fill(ell(x + d * 130, 1380 + k * 120, 12, 12), GOLD, 3)
        p.fill([(x + d * 14, 2100), (x + d * 158, 2100), (x + d * 215, 2180), (x + d * 215, 2220), (x + d * 10, 2220)], BLACK, 9)


def paint_myth(out):
    p = Page(471); nb = p.nb
    p.fill(R(-40, 2215, W + 40, H + 40), '#e8c98f', 9)
    for k in range(5):
        nb.rule(-20, 2275 + k * 62, W + 20, 2275 + k * 62, 3)
    giant_legs(p, 175); giant_legs(p, W - 175)
    base = nb.img.copy()
    emperor(p, 720, 2230, 1.12)
    nb.stage('myth')
    for a, b in (((250, 960), (1190, 2200)), ((1190, 960), (250, 2200))):
        p.line([a, b], 78, RED)
    nb.stage('cross')
    nb.img = base
    emperor(p, 720, 2230, 1.12, crown=True)
    nb.stage('crown')
    nb.save(str(out / 'myth.png'), stages_dir=str(out / 'myth'))


FOOT, PX = 2260, 10.0                                          # floor line and px per cm: both sticks are to scale
FR, EN = 62 * 2.707 * PX, 62 * 2.54 * PX


def stick(p, x, unit_cm, colour, side):
    """a 62-inch measuring stick standing on the floor; ticks every inch, long tick every foot"""
    nb = p.nb
    u = unit_cm * PX
    top = FOOT - 62 * u
    p.fill(R(x - 75, top, x + 75, FOOT), colour, 9)
    for k in range(1, 62):
        L = 105 if k % 12 == 0 else (62 if k % 6 == 0 else 36)
        y = FOOT - k * u
        xs = (x - 75, x - 75 + L) if side < 0 else (x + 75 - L, x + 75)
        p.line([(xs[0], y), (xs[1], y)], 7 if k % 12 == 0 else 4)
        if k % 12 == 0:
            nb.text(str(k // 12), x + (42 if side < 0 else -42), y + 62, 66, anchor='ms')
    return top


def officer(p, cx, top, foot):
    """an ordinary man, normal proportions, hat under his arm (generic face)"""
    h = foot - top
    Y = lambda t: top + t * h
    s = h / 1680
    X = lambda x: cx + x * s
    P = lambda *q: [(X(a), Y(b)) for a, b in q]
    for d in (-1, 1):
        p.fill(P((d * 6, .50), (d * 118, .50), (d * 100, .76), (d * 14, .76)), WHITE, 8)
        p.fill(P((d * 8, .72), (d * 112, .72), (d * 95, .955), (d * 150, .98), (d * 150, 1), (d * 8, 1)), BLACK, 8)
    p.fill(P((-195, .175), (195, .175), (165, .40), (185, .66), (110, .67), (62, .48), (-62, .48), (-110, .67), (-185, .66), (-165, .40)), NAVY, 10, shade=0.7)
    p.fill(P((-62, .165), (62, .165), (70, .49), (-70, .49)), WHITE, 7)
    p.fill(P((-160, .37), (75, .17), (118, .18), (-155, .41)), REDC, 5)
    for k in range(4):
        p.fill(ell(X(30), Y(.27 + .055 * k), 11, 11), GOLD, 4)
    for d in (-1, 1):
        p.fill(P((d * 165, .19), (d * 215, .21), (d * 235, .36), (d * 215, .50), (d * 160, .50), (d * 172, .36)), NAVY, 8)
        p.fill(ell(X(d * 188), Y(.515), 34, 38), SKIN, 7)
        p.fill(P((d * 100, .163), (d * 222, .178), (d * 228, .212), (d * 110, .197)), GOLD, 7)
    p.fill(P((-45, .13), (45, .13), (52, .18), (-52, .18)), WHITE, 6)
    p.fill(ell(X(0), Y(.077), 100 * s, 0.075 * h), SKIN, 8)
    p.fill(P((-102, .075), (-95, .02), (-40, .0), (40, .0), (95, .02), (102, .075), (60, .045), (10, .05), (-20, .035), (-60, .048)), '#4a3424', 7)
    for d in (-1, 1):
        p.fill(ell(X(d * 38), Y(.078), 9, 12), BLACK, 0)
        p.line([(X(d * 56), Y(.060)), (X(d * 22), Y(.062))], 7)
    p.line(P((-4, .085), (12, .102), (-4, .105)), 6)
    p.line(P((-34, .120), (0, .127), (34, .120)), 7)


def paint_real(out):
    p = Page(472); nb = p.nb
    nb.text('5 FEET 2', 720, 340, 150, anchor='ms')
    nb.pen_underline(400, 1040, 378, 11)
    p.fill(R(-40, FOOT, W + 40, H + 40), '#e8c98f', 9)
    nb.stage('head')
    tf = stick(p, 235, 2.707, '#9cc3f0', -1)
    nb.text('FRENCH', 235, FOOT + 72, 54, anchor='ms')
    officer(p, 720, tf, FOOT)
    nb.stage('man')
    te = stick(p, 1205, 2.54, '#f0a79c', 1)
    nb.text('ENGLISH', 1205, FOOT + 72, 54, anchor='ms')
    nb.stage('english')
    nb.highlight(320, 1330, (tf + te) / 2, te - tf, tilt=0, alpha=0.75)
    nb.rule(150, tf, 1390, tf, 7, 1.0, colour=RED); nb.rule(1000, te, 1390, te, 7, 1.0, colour=RED)
    nb.pen_arrow([(1330, te - 6), (1332, (te + tf) / 2), (1330, tf + 8)], 9, 26)
    nb.stage('gap')
    nb.text('= 5 FT 6 ENGLISH', 720, 500, 84, colour=RED, anchor='ms')
    nb.stage('answer')
    nb.save(str(out / 'real.png'), stages_dir=str(out / 'real'))


def paint_cartoon(out):
    p = Page(473); nb = p.nb
    nb.text('LONDON, 1803', 680, 350, 122, anchor='ms')
    nb.pen_underline(290, 1070, 390, 10)
    p.fill([(110, 480), (1330, 455), (1345, 2330), (95, 2350)], CREAM, 9)      # the printed sheet
    for k in range(2):
        d = 34 * (k + 1)
        nb.rule(110 + d, 480 + d, 1330 - d, 460 + d, 3)
    emperor(p, 560, 2130, 0.98)
    nb.text('"LITTLE BONEY"', 640, 2280, 100, anchor='ms')
    nb.stage('print')
    # a giant quill finishing the hat's edge
    tip = np.array([905., 1130.]); end = np.array([1420., 420.])
    d = (end - tip) / np.linalg.norm(end - tip); n = np.array([-d[1], d[0]])
    L = np.linalg.norm(end - tip)
    at = lambda t, o: tuple(tip + d * L * t + n * o)
    p.fill([at(.24, 14), at(.32, 95), at(.6, 150), at(1.0, 160), at(1.2, 60), at(1.2, -60), at(1.0, -125), at(.55, -120), at(.34, -70), at(.24, -14)], WHITE, 10)
    for t in np.linspace(.36, 1.1, 12):
        p.line([at(t, 8), at(t + .07, 105)], 4); p.line([at(t, -8), at(t + .07, -88)], 4)
    p.fill([at(0, 0), at(.09, 17), at(1.15, 13), at(1.15, -13), at(.09, -17)], GOLD, 7)
    p.fill([at(0, 0), at(.09, 17), at(.09, -17)], BLACK, 5)
    p.fill(ell(890, 1155, 24, 18), BLACK, 0)
    nb.stage('quill')
    nb.save(str(out / 'cartoon.png'), stages_dir=str(out / 'cartoon'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_myth(out); paint_real(out); paint_cartoon(out)


PH = 2560
A = ['myth/%s.png' % n for n in ('00_myth', '01_cross', '02_crown')]
B = ['real/%s.png' % n for n in ('00_head', '01_man', '02_english', '03_gap', '04_answer')]
C = ['cartoon/%s.png' % n for n in ('00_print', '01_quill')]

EPISODE = dict(
    chapter="Napoleon's Height",
    title="Napoleon Wasn't Short. Blame French Inches. #shorts",
    description=("Almost everyone pictures Napoleon as a tiny man. He was not. After his death in 1821 his doctor, "
                 "Francesco Antommarchi, measured him at 5 feet 2 inches and 4 lines - in French units. The French inch "
                 "(pouce) was about 2.7 cm, longer than the English inch of 2.54 cm, so that is about 1.68 m, or about "
                 "5 ft 6 in English units: average, or a little above, for a Frenchman of his time. The tiny emperor "
                 "was spread by British caricaturists. In 1803 James Gillray drew him as a small, raging 'Little "
                 "Boney', and the nickname stuck.\n\n"
                 "Busted: tiny Napoleon.\n"
                 "Still true: he crowned himself emperor at Notre-Dame on 2 December 1804.\n"
                 "Debated: his exact height - surviving measurements range from about 1.67 to 1.70 m.\n\n"
                 "Sources: Fondation Napoleon (napoleon.org), History.com, World History Encyclopedia.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 21 Dec 2026.\n"
                 "(Myth busted)"),
    tags=['napoleon', 'napoleon height', 'napoleon bonaparte', 'was napoleon short', 'myth busted', 'napoleon complex',
          'james gillray', 'little boney', 'french history', 'history myths', 'history shorts'],
    voice='bm_george',
    punch=0.08,
    say={'Gillray': 'Gilray', 'Boney': 'Bony'},
    lines=["Picture Napoleon. Tiny, right?",
           "Wrong. He was average for his time, or a little above.",
           "His doctor measured him at five foot two. But those were French inches, and French inches were longer.",
           "In English units, he stood about five foot six. Perfectly normal.",
           "So who shrank him? British cartoonists. In eighteen oh three, James Gillray drew a tiny, raging Little Boney. The name stuck.",
           "Busted: tiny Napoleon. Still true: he crowned himself."],
    gaps=[0.15, 0.3, 0.35, 0.3, 0.35, 0.4],
    display=[(4, 'eighteen', '1803,'), (4, 'oh', ''), (4, 'three,', '')],
    plates=[dict(stages=A, show=[(0, 0), ('L1', 1), ('L4', 0), ('L5:still', 2)]),
            dict(stages=B, show=[(0, 1), ('L2:french', 2), ('L2:french#2', 3), ('L3:about', 4)]),
            dict(stages=C, show=[(0, 0), ('L4:british', 1)])],
    camera=[(0, 720, 1420, 2280), ('L0.end', 720, 1500, 1950),
            ('L1-0.1', 720, 1500, 2050), ('L1:average-0.3', 720, 1450, 2250), ('L1:average+0.25', 720, PH + 1300, 2450), ('L1.end', 720, PH + 1050, 1900),
            ('L2-0.1', 720, PH + 1000, 1700), ('L2:five', 700, PH + 900, 1500), ('L2:french', 720, PH + 1300, 2450),
            ('L2:french#2', 720, PH + 1290, 2420), ('L2.end', 720, PH + 1290, 2360),
            ('L3-0.1', 720, PH + 1280, 2360), ('L3:about', 720, PH + 1180, 2300), ('L3.end', 720, PH + 1000, 1850),
            ('L4-0.1', 720, 2 * PH + 1300, 2500), ('L4:british', 700, 2 * PH + 1200, 2200), ('L4:james', 660, 2 * PH + 1300, 1950),
            ('L4:raging', 620, 2 * PH + 1330, 1500), ('L4.end', 660, 2 * PH + 1470, 2130),
            ('L5-0.1', 720, 1400, 2300), ('L5:still', 720, 1280, 2350), ('END', 720, 1400, 2280)],
    cards=[dict(at=0, until='L1:average', text='MYTH', font='AlfaSlabOne-400', size=130, paper=(24, 20, 18),
                ink=(214, 60, 44), tape=False, x=540, y=170, rot=-3),
           dict(at='L3:about', until='L4-0.1', text='REAL', font='AlfaSlabOne-400', size=110, paper=(34, 128, 72),
                ink=(255, 255, 250), tape=False, x=540, y=1130, rot=-5)],
    stamps=[dict(at='L5:busted', until='L5:still', text='BUSTED', size=90, color=(160, 32, 24), x=540, y=330, rot=-6),
            dict(at='L5:still', text='TRUE', size=100, color=(30, 110, 62), x=540, y=190, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L5', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L5', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
