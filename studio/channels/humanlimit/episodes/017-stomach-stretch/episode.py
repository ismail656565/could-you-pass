"""HUMAN LIMIT #017 — SMALL -> HUGE #2: how far your stomach stretches (X-ray look on dark navy, numpy + Pillow).
World = three plates: plate 0 = torso outline with a small, folded stomach that inflates (3 stages); plate 1 = close-up
of the stomach wall, folds (rugae) crumpled -> flattened, nerve line glowing up to the brain; plate 2 = fist vs. full
stomach with a 4-litre bottle scale.
Facts: OpenStax Anatomy & Physiology 2e, 23.4 'The Stomach' ('The empty stomach is only about the size of your fist,
but can stretch to hold as much as 4 liters of food and fluid'; empty stomach mucosa falls into folds called rugae;
contents emptied into the duodenum within 2 to 4 hours after a meal); Live Science 'How much can your stomach expand
after a big meal?' (Mayo Clinic's Dr Arthur Beyder: it 'will quadruple or more in size'; typical capacity 1–2 litres,
about 4 litres seen in competitive eaters; the vagus nerve relays stomach tension/fullness to the brain);
Cleveland Clinic 'Stomach' (rugae let it expand when you eat). Science story, not a challenge, no eating advice."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
BG, CYAN, BLUE, PINK, GOLD = (8, 16, 38), (90, 210, 255), (90, 130, 255), (255, 110, 160), (255, 214, 110)


def base(seed):
    rng = np.random.default_rng(seed)
    y = np.linspace(-1, 1, H)[:, None, None]; x = np.linspace(-1, 1, W)[None, :, None]
    a = np.array(BG, np.float32)[None, None] * (1.25 - 0.35 * np.hypot(x, y)) + rng.normal(0, 3, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGB')


def neon(im, fn, col, w=14, blur=24):
    g = Image.new('RGB', im.size, (0, 0, 0)); fn(ImageDraw.Draw(g), col, w * 3)
    g = g.filter(ImageFilter.GaussianBlur(blur))
    out = Image.fromarray(np.clip(np.asarray(im, np.int16) + np.asarray(g, np.int16) * 0.8, 0, 255).astype(np.uint8))
    fn(ImageDraw.Draw(out), tuple(min(255, c + 90) for c in col), w)
    return out


SHAPE = [(0.15, -0.75), (0.15, -0.5), (0.1, -0.1), (0.25, 0.25), (0.55, 0.35), (0.8, 0.28), (0.95, 0.18),
         (1.1, 0.2), (1.1, 0.45), (0.85, 0.55), (0.5, 0.8), (0.0, 0.85), (-0.45, 0.6), (-0.7, 0.1), (-0.65, -0.5),
         (-0.45, -0.85), (-0.15, -1.0), (0.08, -0.92)]


def stomach(cx, cy, s, wob=0.0, seed=1):
    """J-shaped stomach: fundus top left, oesophagus joins at the top, pylorus/duodenum exits lower right"""
    P = [(cx + s * x, cy + s * y * 0.9) for x, y in SHAPE]
    for _ in range(3):                                                                      # Chaikin smoothing (closed)
        Q = []
        for i in range(len(P)):
            (x0, y0), (x1, y1) = P[i], P[(i + 1) % len(P)]
            Q += [(0.75 * x0 + 0.25 * x1, 0.75 * y0 + 0.25 * y1), (0.25 * x0 + 0.75 * x1, 0.25 * y0 + 0.75 * y1)]
        P = Q
    return P


def torso_plate(stage):
    im = base(170)
    def body(d, c, w):
        d.line([(330, 0), (300, 700), (250, 1600), (300, H)], fill=c, width=w)
        d.line([(1110, 0), (1140, 700), (1190, 1600), (1140, H)], fill=c, width=w)
    im = neon(im, body, (50, 90, 150), 8, 16)
    def ribs(d, c, w):
        for k in range(5):
            y = 520 + k * 120
            d.arc((260, y - 200, 1180, y + 260), 200, 340, fill=c, width=w)
    im = neon(im, ribs, (60, 110, 170), 7, 12)
    s = [250, 420, 600][stage]
    cx, cy = 620, 1300
    im = neon(im, lambda d, c, w: d.line([(cx + 0.15 * s, 0), (cx + 0.15 * s, cy - 0.68 * s)], fill=c, width=w), BLUE, 12, 18)
    sp = stomach(cx, cy, s)
    im = neon(im, lambda d, c, w: d.polygon(sp, fill=(70, 30, 60) if stage else (60, 24, 52), outline=c, width=w), PINK, 14, 30)
    if stage == 0:
        im = neon(im, lambda d, c, w: [d.arc((cx - 140 + k * 30, cy - 150 + k * 55, cx + 60 + k * 30, cy - 50 + k * 55), 200, 340, fill=c, width=w)
                                       for k in range(4)], PINK, 5, 10)
    return im


def wall_plate(stage):
    im = base(171)
    def folds(d, c, w):
        for k in range(9):
            y0 = 900 + k * 120
            amp = [70, 30, 4][stage]
            pts = [(x, y0 + amp * math.sin(x / 55 + k)) for x in range(120, 1330, 20)]
            d.line(pts, fill=c, width=w)
    im = neon(im, lambda d, c, w: d.rectangle((120, 820, 1320, 1980), outline=c, width=w), PINK, 12, 26)
    im = neon(im, folds, PINK, 8, 16)
    if stage == 2:
        nerve = [(1100, 900), (1150, 700), (1050, 480), (900, 300)]
        im = neon(im, lambda d, c, w: d.line(nerve, fill=c, width=w, joint='curve'), GOLD, 10, 26)
        im = neon(im, lambda d, c, w: d.ellipse((620, 60, 1080, 380), outline=c, width=w), CYAN, 10, 22)   # brain
        im = neon(im, lambda d, c, w: [d.ellipse((x - 18, y - 18, x + 18, y + 18), fill=c) for x, y in nerve[1:]], GOLD, 6, 20)
    return im


def fist(d, c, w, cx, cy, s):
    d.rounded_rectangle((cx - 150 * s, cy - 120 * s, cx + 150 * s, cy + 130 * s), int(70 * s), outline=c, width=w)
    for k in range(4):
        x = cx - 150 * s + k * 75 * s
        d.arc((x, cy - 160 * s, x + 75 * s, cy - 60 * s), 180, 360, fill=c, width=w)
    d.rounded_rectangle((cx - 110 * s, cy + 130 * s, cx + 110 * s, cy + 420 * s), int(40 * s), outline=c, width=w)  # wrist


def size_plate(stage):
    im = base(172)
    im = neon(im, lambda d, c, w: fist(d, c, w, 380, 900, 0.9), CYAN, 10, 22)
    if not stage:
        im = neon(im, lambda d, c, w: d.polygon(stomach(330, 1360, 190), outline=c, width=w), PINK, 8, 18)
    if stage:
        im = neon(im, lambda d, c, w: d.polygon(stomach(820, 1650, 480), fill=(70, 30, 60), outline=c, width=w), PINK, 14, 30)
        def bottles(d, c, w):
            for k in range(4):
                x = 140 + k * 150
                d.rounded_rectangle((x, 2050, x + 110, 2400), 30, outline=c, width=w)
                d.rectangle((x + 35, 1990, x + 75, 2050), outline=c, width=w)
        im = neon(im, bottles, CYAN, 8, 16)
    return im


def paint(work):
    out = Path(work)
    for sub in ('torso', 'wall', 'size'): (out / sub).mkdir(parents=True, exist_ok=True)
    for i in range(3): torso_plate(i).save(out / f'torso/{i:02d}.png')
    for i in range(3): wall_plate(i).save(out / f'wall/{i:02d}.png')
    for i in range(2): size_plate(i).save(out / f'size/{i:02d}.png')


P1, P2 = 2560, 5120
EPISODE = dict(
    chapter='The Stretching Stomach',
    title="Your Stomach Starts the Size of a Fist. Then It Stretches. 🎈 #shorts",
    description=("An empty stomach is only about the size of your fist. When it's empty, its inner lining falls into "
                 "folds called rugae. As you eat and drink, those folds flatten out and the stomach expands – a Mayo "
                 "Clinic physiologist says it 'will quadruple or more in size'. Typical capacity is about 1 to 2 litres; "
                 "anatomy textbooks give up to about 4 litres at the extreme. The vagus nerve carries signals about "
                 "this stretch to your brain, part of how fullness is sensed. Within about 2 to 4 hours after a meal "
                 "the stomach has emptied into the small intestine.\n"
                 "Sources: OpenStax Anatomy & Physiology 2e, 23.4 'The Stomach'; Live Science 'How much can your "
                 "stomach expand after a big meal?' (with Mayo Clinic); Cleveland Clinic 'Stomach'.\n"
                 "Science story, not a challenge, not medical or diet advice.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['stomach', 'how big is your stomach', 'stomach stretch', 'rugae', 'human body', 'how the body works',
          'anatomy', 'digestion', 'science', 'shorts'],
    voice='af_heart',
    punch=0.08,
    lines=["Your empty stomach is about the size of your fist.",
           "But it can stretch to hold up to four litres.",
           "Empty, its lining is crumpled into deep folds called rugae.",
           "You eat, and the folds flatten out as the stomach balloons.",
           "Nerves report the stretch to your brain. That's part of feeling full.",
           "A few hours later it has emptied. And it's back to the size of a fist."],
    gaps=[0.15, 0.35, 0.4, 0.35, 0.35, 0.4],
    display=[(1, 'four', '4')],
    say={'rugae': 'roo-gee'},
    plates=[dict(stages=['torso/00.png', 'torso/01.png', 'torso/02.png'],
                 show=[(0, 0), ('L1:stretch', 1), ('L1:four', 2)]),
            dict(stages=['wall/00.png', 'wall/01.png', 'wall/02.png'],
                 show=[(0, 0), ('L3:folds', 1), ('L3:balloons', 2)]),
            dict(stages=['size/00.png', 'size/01.png'], show=[(0, 0), ('L5', 1)])],
    camera=[(0, 650, 1280, 1300), ('L0.end', 650, 1280, 1450), ('L1', 720, 1260, 2200), ('L1.end', 720, 1280, 2560),
            ('L2', 720, P1 + 1400, 1500), ('L2.end', 720, P1 + 1400, 1700), ('L3', 720, P1 + 1400, 1800),
            ('L3.end', 720, P1 + 1280, 2400), ('L4', 760, P1 + 1100, 2400), ('L4.end', 720, P1 + 1280, 2560),
            ('L5', 500, P2 + 1200, 1800), ('L5@0.5', 720, P2 + 1280, 2560), ('END', 720, P2 + 1280, 2560)],
    cards=[dict(at=0, until='L1-0.2', text="FIST", font='AlfaSlabOne-400', size=130, paper=(255, 214, 40),
                ink=(20, 20, 20), tape=False, x=540, y=300, rot=-3),
           dict(at='L1:four', until='L2', text="UP TO 4 LITRES", font='AlfaSlabOne-400', size=80,
                paper=(255, 255, 255), ink=(20, 20, 20), tape=False, x=540, y=280, rot=2),
           dict(at='L2', until='L3:balloons', text="RUGAE", font='AlfaSlabOne-400', size=90,
                paper=(255, 255, 255), ink=(20, 20, 20), tape=False, x=540, y=280, rot=-2)],
    caption=dict(y=0.86),
    stamps=[dict(at='L4:brain', until='L5', text='FULL', size=110, color=(220, 40, 40), x=540, y=300, rot=-6)],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True, ticks=True)),
                         ('L2', 'L5', ['Esus', 'Dm9'], dict(bright=(0.4, 0.6), pulse=True, ticks=True)),
                         ('L5', 'END', ['Fmaj7', 'Am9'], dict(bright=(0.4, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[]),
)
