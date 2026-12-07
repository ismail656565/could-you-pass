"""HUMAN LIMIT #016 — PATH format: where the oxygen of one breath goes (X-ray look on dark navy, numpy + Pillow).
Plates: 0 = chest (windpipe, bronchial tree, lungs, heart; painter shared with 012-clot-path), 1 = alveoli close-up
(stage 1: capillaries turn red when the red blood cells pick up oxygen), 2 = leg with a thigh muscle. A blue glowing
dot (air) rides the route while the camera chases it; it turns into a red dot (oxygen in a red blood cell).
Facts: NHLBI 'How the Lungs Work' (nose/mouth -> trachea -> bronchi -> bronchioles -> alveoli; oxygen moves from the
air into the blood in the capillaries); American Lung Association 'How Lungs Work' (red blood cells capture the oxygen);
NHLBI/CDC 'How the Heart Works' (oxygen-rich blood from the lungs -> left heart -> body); Ochs et al. 2004, AJRCCM
169:120 (mean about 480 million alveoli, range 274-790 million). Science story, not medical advice."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
BG, CYAN, BLUE, RED, PINK = (8, 16, 38), (90, 210, 255), (90, 130, 255), (255, 60, 60), (255, 120, 150)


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


def lobe(cx, cy, rx, ry, flip):
    pts = []
    for t in np.linspace(0, 2 * math.pi, 80):
        r = 1 + 0.08 * math.sin(3 * t)
        x, y = rx * r * math.cos(t), ry * r * math.sin(t)
        if flip * x > rx * 0.55: x = flip * rx * 0.55 + (x - flip * rx * 0.55) * 0.3     # flat inner side
        pts.append((cx + x, cy + y))
    return pts


ART = [(720, 1500), (720, 1300), (600, 1150), (500, 1020), (430, 900)]          # lung artery
CLOT_AT = ART[-1]


def chest(work, blocked=False):
    im = base(121)
    L, R = lobe(420, 1050, 330, 700, 1), lobe(1020, 1050, 330, 700, -1)
    im = neon(im, lambda d, c, w: [d.line(p + [p[0]], fill=c, width=w) for p in (L, R)], CYAN, 12)
    def tree(d, c, w):
        d.line([(720, 260), (720, 700)], fill=c, width=w * 2)                     # windpipe
        for sx in (-1, 1):
            d.line([(720, 700), (720 + sx * 260, 900)], fill=c, width=w)
            for k in range(5):
                bx = 720 + sx * (150 + k * 50); by = 820 + k * 40
                d.line([(bx, by), (bx + sx * 140, by - 120 + k * 60)], fill=c, width=max(3, w // 2))
    im = neon(im, tree, (60, 140, 200), 10, 16)
    def arteries(d, c, w):
        d.line(ART, fill=c, width=w * 3, joint='curve')
        d.line([(720, 1300), (900, 1150), (1050, 1000)], fill=c, width=w * 2, joint='curve')
        for (x, y) in ((500, 1020), (600, 1150), (900, 1150), (1050, 1000)):
            d.line([(x, y), (x - 90, y + 160)], fill=c, width=w)
    im = neon(im, arteries, PINK, 10, 18)
    def vena(d, c, w):
        d.line([(720, H), (720, 1820)], fill=c, width=w * 4)
    im = neon(im, vena, BLUE, 12, 22)
    heart = [(720 + 260 * (16 * math.sin(t) ** 3) / 16, 1700 - 230 * (13 * math.cos(t) - 5 * math.cos(2 * t)
              - 2 * math.cos(3 * t) - math.cos(4 * t)) / 16) for t in np.linspace(0, 2 * math.pi, 90)]
    im = neon(im, lambda d, c, w: d.polygon(heart, outline=c, width=w), RED, 14, 26)
    d = ImageDraw.Draw(im)
    d.line([(720, 1480), (720, 1920)], fill=(255, 140, 140), width=6)                   # septum, right side = left on screen
    if blocked:
        dark = Image.new('L', im.size, 0)
        ImageDraw.Draw(dark).polygon([(430, 900), (200, 560), (120, 900), (200, 1250)], fill=200)
        dark = dark.filter(ImageFilter.GaussianBlur(40))
        im = Image.composite(Image.new('RGB', im.size, (60, 0, 10)), im, dark)
        im = neon(im, lambda d, c, w: d.ellipse((CLOT_AT[0] - 55, CLOT_AT[1] - 55, CLOT_AT[0] + 55, CLOT_AT[1] + 55),
                                                fill=c), RED, 10, 30)
    return im


def leg(work):
    im = base(122)
    outline = [(470, 0), (430, 900), (500, 1700), (520, 2250), (420, 2400), (900, 2420), (860, 2250), (880, 1700),
               (980, 900), (970, 0)]
    im = neon(im, lambda d, c, w: d.line(outline, fill=c, width=w, joint='curve'), CYAN, 12)
    im = neon(im, lambda d, c, w: [d.line([(700, 0), (690, 1000)], fill=c, width=w * 3),
                                   d.line([(690, 1050), (700, 2100)], fill=c, width=w * 2)], (200, 220, 235), 8, 18)  # bones
    im = neon(im, lambda d, c, w: d.line([(720, 0), (735, 900), (750, 1700), (740, 2150)], fill=c, width=w * 2,
                                         joint='curve'), BLUE, 10, 20)
    return im




def alveoli(stage):
    im = base(131)
    rng = np.random.default_rng(4)
    C = [(720, 1280)] + [(720 + 380 * math.cos(a), 1280 + 380 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 7)[:-1]] + \
        [(720 + 700 * math.cos(a + .3), 1280 + 700 * math.sin(a + .3)) for a in np.linspace(0, 2 * math.pi, 10)[:-1]]
    im = neon(im, lambda d, c, w: d.line([(720, -40), (720, 560)], fill=c, width=w * 4), CYAN, 10, 20)   # bronchiole in
    for x, y in C:
        r = 230 if (x, y) == (720, 1280) else 190
        im = neon(im, lambda d, c, w, x=x, y=y, r=r: d.ellipse((x - r, y - r, x + r, y + r), outline=c, width=w), CYAN, 9, 18)
    col = (255, 70, 80) if stage else BLUE
    def caps(d, c, w):
        for _ in range(26):
            x0, y0 = rng.uniform(150, 1290), rng.uniform(450, 2150)
            pts = [(x0 + 40 * k + rng.uniform(-30, 30), y0 + rng.uniform(-60, 60)) for k in range(6)]
            d.line(pts, fill=c, width=max(3, w // 2), joint='curve')
    im = neon(im, caps, col, 8, 12)
    d = ImageDraw.Draw(im)
    for k in range(9):                                                                   # red blood cells
        x, y = 720 + 300 * math.cos(k * 0.7 + 1), 1280 + 300 * math.sin(k * 0.7 + 1)
        f = (230, 50, 60) if stage else (130, 60, 120)
        d.ellipse((x - 46, y - 30, x + 46, y + 30), fill=f, outline=(255, 170, 170), width=4)
        d.ellipse((x - 18, y - 10, x + 18, y + 10), fill=tuple(max(0, v - 50) for v in f))
    return im


def leg_plate(work):
    im = leg(work)
    thigh = [(560, 600), (520, 900), (560, 1300), (700, 1500), (840, 1300), (900, 900), (860, 600), (720, 480)]
    im = neon(im, lambda d, c, w: d.polygon(thigh, outline=c, width=w), (255, 110, 150), 12, 26)
    im = neon(im, lambda d, c, w: d.line([(780, 0), (790, 900), (800, 1700)], fill=c, width=w * 2, joint='curve'), RED, 10, 20)
    return im


def dot_png(work, name, col):
    S = 220; g = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    d.ellipse((30, 30, S - 30, S - 30), fill=col + (210,)); g = g.filter(ImageFilter.GaussianBlur(24))
    d = ImageDraw.Draw(g)
    d.ellipse((75, 75, S - 75, S - 75), fill=tuple(min(255, c + 60) for c in col) + (255,), outline=(255, 255, 255, 255), width=6)
    g.save(Path(work) / name)


def paint(work):
    out = Path(work)
    for s in ('chest', 'alv', 'leg'): (out / s).mkdir(parents=True, exist_ok=True)
    chest(work).save(out / 'chest/00.png')
    alveoli(0).save(out / 'alv/00.png'); alveoli(1).save(out / 'alv/01.png')
    leg_plate(work).save(out / 'leg/00.png')
    dot_png(work, 'air.png', (90, 200, 255)); dot_png(work, 'oxy.png', (255, 60, 70))


PH = 2560
EPISODE = dict(
    chapter='One Breath',
    title="You Take One Breath. Here's Where the Oxygen Goes. 🫁 #shorts",
    description=("Follow one breath: air goes down your windpipe (trachea), splits into the two bronchi, then into "
                 "thinner and thinner bronchioles that end in clusters of tiny air sacs, the alveoli. Each one is "
                 "wrapped in capillaries: oxygen moves from the air into the blood, where red blood cells capture it. "
                 "The oxygen-rich blood goes to the left side of your heart, which pumps it out to the rest of your "
                 "body – for example to a muscle in your leg. A 2004 study (Ochs et al., American Journal of "
                 "Respiratory and Critical Care Medicine) counted on average about 480 million alveoli in adult human "
                 "lungs (range 274–790 million).\n"
                 "Sources: NHLBI 'How the Lungs Work' and 'How the Heart Works' (nhlbi.nih.gov); American Lung "
                 "Association 'How Lungs Work'; Ochs M. et al. 2004, 'The Number of Alveoli in the Human Lung'.\n"
                 "Science story, not a challenge, not medical advice.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['how breathing works', 'alveoli', 'oxygen path', 'lungs', 'human body', 'how the body works',
          'anatomy', 'respiratory system', 'science', 'shorts'],
    voice='af_heart',
    punch=0.05,
    lines=["Breathe in. Now follow that air.",
           "It rushes down your windpipe, then splits in two, one branch for each lung.",
           "The tubes split again and again, thinner and thinner.",
           "At the very end: tiny air sacs. You have hundreds of millions of them.",
           "Oxygen slips through their walls into your blood, and red blood cells grab it.",
           "Your heart pumps that fresh blood out, all the way to a muscle in your leg.",
           "One study counted almost half a billion air sacs in adult lungs."],
    gaps=[0.15, 0.35, 0.35, 0.35, 0.35, 0.35, 0.4],
    plates=[dict(stages=['chest/00.png']),
            dict(stages=['alv/00.png', 'alv/01.png'], show=[(0, 0), ('L4:red', 1)]),
            dict(stages=['leg/00.png'])],
    camera=[(0, 720, 1000, 2000), ('L0.end', 720, 760, 1500), ('L1', 720, 720, 1400), ('L1:splits', 720, 800, 1500),
            ('L1.end', 460, 900, 1400), ('L2', 460, 900, 1300), ('L2.end', 330, 760, 900),
            ('L3-0.05', 330, 760, 800), ('L3', 720, PH + 1280, 2560), ('L3:hundreds', 720, PH + 1280, 1900),
            ('L4', 720, PH + 1280, 1500), ('L4.end', 720, PH + 1280, 1400),
            ('L5-0.05', 720, PH + 1280, 1400), ('L5', 720, 1700, 1700), ('L5:all-0.05', 720, 1700, 1800),
            ('L5:all', 760, 2 * PH + 300, 2200), ('L5.end', 760, 2 * PH + 1000, 2000),
            ('L6-0.05', 760, 2 * PH + 1000, 2000), ('L6', 720, PH + 1280, 2560), ('END', 720, PH + 1280, 2400)],
    sprites=[dict(img='air.png', trail=3, streak=(90, 200, 255), path=[(0, 540, 960, 0, 1.0), ('L4:red', 540, 960, 0, 1.0)]),
             dict(img='oxy.png', trail=3, streak=(255, 80, 90), path=[('L4:red', 540, 960, 0, 1.1), ('L5.end', 540, 960, 0, 1.1)])],
    cards=[dict(at=0, until='L1-0.2', text="BREATHE IN", font='AlfaSlabOne-400', size=110, paper=(255, 214, 40),
                ink=(20, 20, 20), tape=False, x=540, y=300, rot=-3)],
    caption=dict(y=0.86),
    stamps=[dict(at='L6:half', text='480 MILLION', size=96, color=(255, 214, 40), x=540, y=330, rot=-5)],
    music=dict(sections=[(0, 'L3', ['Fmaj7', 'Cmaj9'], dict(bright=(0.3, 0.45), pulse=True, ticks=True)),
                         ('L3', 'L6', ['Am9', 'Fmaj7'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L6', 'END', ['Cmaj9', 'Esus'], dict(bright=(0.4, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L4:red', 'impact', dict(level=0.4))]),
)
