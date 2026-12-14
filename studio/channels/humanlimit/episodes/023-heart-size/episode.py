"""HUMAN LIMIT #023 — SMALL -> HUGE #3: your heart starts beating in a body smaller than a grain of rice.
X-ray/neon look on dark navy (numpy + Pillow). World = three plates: plate 0 = a rice grain outline with the tiny
C-shaped embryo and its glowing heart tube (dim -> beating rings -> millimetre ruler); plate 1 = the adult heart, glowing,
then a fist outline beside it; plate 2 = an ECG line racing across, then many beat rings.
Facts: University of Minnesota Atlas of Human Cardiac Anatomy, 'Primary heart tube' ('By day 22 of human development,
the heart tube begins to beat'); UNSW Embryology 'Cardiovascular System - Heart Development' (heart begins to beat at
about 22-23 days; Carnegie stage 11, day 24: 2.5-4.5 mm greatest length); Cleveland Clinic 'Heart' (about the same
size as your fist); Cleveland Clinic Health Essentials 'Facts about the heart' (about 100,000 beats per day; more than
2.6 billion beats in an average lifetime). Science story, not a challenge, no medical advice."""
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


def fist(d, c, w, cx, cy, s):
    d.rounded_rectangle((cx - 150 * s, cy - 120 * s, cx + 150 * s, cy + 130 * s), int(70 * s), outline=c, width=w)
    for k in range(4):
        x = cx - 150 * s + k * 75 * s
        d.arc((x, cy - 160 * s, x + 75 * s, cy - 60 * s), 180, 360, fill=c, width=w)
    d.rounded_rectangle((cx - 110 * s, cy + 130 * s, cx + 110 * s, cy + 420 * s), int(40 * s), outline=c, width=w)  # wrist


RED = (255, 70, 110)


def heart_pts(cx, cy, s):
    """classic heart curve, point down; s ~ half width in px"""
    pts = []
    for k in range(120):
        t = 2 * math.pi * k / 120
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((cx + s * x / 16, cy - s * y / 16))
    return pts


def heart(im, cx, cy, s, glow=1.0):
    im = neon(im, lambda d, c, w: d.polygon(heart_pts(cx, cy, s), fill=(80, 20, 40), outline=c, width=w), PINK, 16, int(30 * glow))
    def vessels(d, c, w):                                                        # aorta arch + vessels on top
        d.arc((cx - 0.35 * s, cy - 1.05 * s, cx + 0.35 * s, cy - 0.45 * s), 180, 360, fill=c, width=w)
        for dx in (-0.2, 0.0, 0.2):
            d.line([(cx + dx * s, cy - 1.0 * s), (cx + dx * s * 1.4, cy - 1.25 * s)], fill=c, width=w)
        d.line([(cx - 0.1 * s, cy - 0.5 * s), (cx + 0.25 * s, cy + 0.4 * s)], fill=c, width=max(3, w // 2))
    return neon(im, vessels, RED, 12, 20)


def embryo(d, c, w, cx, cy, s):
    """a simple C-shaped embryo outline (head top, curled tail bottom)"""
    for k in range(60):                                                          # curled body, thick -> thin tail
        a = math.radians(250 - k * 4.6)
        r = s * (0.42 - 0.33 * k / 60)
        x, y = cx + 0.62 * s * math.cos(a), cy - 0.62 * s * math.sin(a)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(18, 70, 95), outline=c, width=max(2, w // 3))
    d.ellipse((cx - 0.75 * s, cy - 1.2 * s, cx + 0.25 * s, cy - 0.25 * s), fill=(18, 70, 95), outline=c, width=w)  # head


def rings(d, c, w, cx, cy, rs):
    for r in rs:
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=c, width=w)


def rice_plate(stage):
    im = base(230)
    im = neon(im, lambda d, c, w: d.ellipse((330, 560, 1110, 2100), outline=c, width=w), GOLD, 12, 26)   # rice grain
    im = neon(im, lambda d, c, w: embryo(d, c, w, 720, 1420, 300), CYAN, 10, 20)
    im = neon(im, lambda d, c, w: d.ellipse((780, 1250, 900, 1370), fill=c), PINK, 6, 30 if stage else 12)   # heart tube
    if stage >= 1:
        im = neon(im, lambda d, c, w: rings(d, c, w, 840, 1310, (110, 170)), PINK, 6, 14)
    if stage >= 2:
        def ruler(d, c, w):
            d.line([(370, 2190), (1070, 2190)], fill=c, width=w)
            for k in range(6):
                x = 370 + k * 140
                d.line([(x, 2140), (x, 2240)], fill=c, width=w)
        im = neon(im, ruler, CYAN, 8, 14)
    return im


def adult_plate(stage):
    im = base(231)
    if stage == 0:
        im = heart(im, 720, 1380, 470)
    else:
        im = heart(im, 920, 1420, 310)
        im = neon(im, lambda d, c, w: fist(d, c, w, 420, 1300, 1.15), CYAN, 10, 22)
    return im


def beat_plate(stage):
    im = base(232)
    im = heart(im, 720, 1180, 300, 1.2)
    def ecg(d, c, w):
        pts, x = [], 60
        while x < 1400:
            pts += [(x, 1900), (x + 80, 1900), (x + 100, 1860), (x + 120, 1900), (x + 140, 1900), (x + 160, 1700),
                    (x + 180, 2040), (x + 200, 1900), (x + 260, 1900), (x + 290, 1850), (x + 320, 1900)]
            x += 340
        d.line(pts, fill=c, width=w, joint='curve')
    im = neon(im, ecg, CYAN, 8, 16)
    if stage:
        im = neon(im, lambda d, c, w: rings(d, c, w, 720, 1180, (420, 520, 620)), PINK, 6, 16)
    return im


def paint(work):
    out = Path(work)
    for sub in ('rice', 'adult', 'beat'): (out / sub).mkdir(parents=True, exist_ok=True)
    for i in range(3): rice_plate(i).save(out / f'rice/{i:02d}.png')
    for i in range(2): adult_plate(i).save(out / f'adult/{i:02d}.png')
    for i in range(2): beat_plate(i).save(out / f'beat/{i:02d}.png')


P1, P2 = 2560, 5120
EPISODE = dict(
    chapter='The Tiny Heart',
    title="Your Heart Started Beating Smaller Than a Rice Grain. ❤️ #shorts",
    description=("Your heart starts beating very early: by about day 22 of development, the primitive heart tube begins "
                 "to beat – at a time when the whole embryo is only a few millimetres long (around day 24 it measures "
                 "about 2.5 to 4.5 mm), smaller than a grain of rice. An adult heart is about the size of a fist. It "
                 "beats about 100,000 times a day – more than 2.6 billion times over an average lifetime.\n"
                 "Sources: University of Minnesota Atlas of Human Cardiac Anatomy 'Primary heart tube'; UNSW Embryology "
                 "'Heart Development'; Cleveland Clinic 'Heart'; Cleveland Clinic 'Facts about the heart'.\n"
                 "Science story, not a challenge, not medical advice.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['heart', 'heartbeat', 'embryo', 'human body', 'how the body works', 'anatomy', 'heart facts',
          'human development', 'science', 'shorts'],
    voice='af_heart',
    punch=0.08,
    lines=["Your heart started beating when you were smaller than a grain of rice.",
           "About twenty-two days in, a tiny tube began to twitch.",
           "Your whole body was less than five millimetres long.",
           "Today, that tube is a muscle about the size of your fist.",
           "It beats about a hundred thousand times every single day.",
           "Over a lifetime, that's more than two point six billion beats."],
    gaps=[0.15, 0.35, 0.35, 0.4, 0.35, 0.35],
    display=[(1, 'twenty-two', '22'), (2, 'five', '5')],
    plates=[dict(stages=['rice/00.png', 'rice/01.png', 'rice/02.png'],
                 show=[(0, 0), ('L1:twitch', 1), ('L2', 2)]),
            dict(stages=['adult/00.png', 'adult/01.png'], show=[(0, 0), ('L3:fist', 1)]),
            dict(stages=['beat/00.png', 'beat/01.png'], show=[(0, 0), ('L5', 1)])],
    camera=[(0, 760, 1340, 1700), ('L0.end', 740, 1340, 1900), ('L1', 820, 1320, 1300), ('L1.end', 800, 1320, 1500),
            ('L2', 720, 1400, 2300), ('L2.end', 720, 1290, 2500),
            ('L3', 720, P1 + 1300, 1900), ('L3:fist', 700, P1 + 1350, 1950), ('L3.end', 700, P1 + 1350, 2100),
            ('L4', 720, P2 + 1350, 2200), ('L4.end', 720, P2 + 1350, 2400), ('L5', 720, P2 + 1300, 2200),
            ('END', 720, P2 + 1300, 2500)],
    cards=[dict(at=0, until='L1-0.2', text="TINY", font='AlfaSlabOne-400', size=130, paper=(255, 214, 40),
                ink=(20, 20, 20), tape=False, x=540, y=300, rot=-3),
           dict(at='L1', until='L2', text="DAY 22", font='AlfaSlabOne-400', size=90,
                paper=(255, 255, 255), ink=(20, 20, 20), tape=False, x=540, y=280, rot=2),
           dict(at='L2', until='L3', text="UNDER 5 MM", font='AlfaSlabOne-400', size=90,
                paper=(255, 255, 255), ink=(20, 20, 20), tape=False, x=540, y=280, rot=-2),
           dict(at='L4', until='L5', text="100,000 A DAY", font='AlfaSlabOne-400', size=80,
                paper=(255, 255, 255), ink=(20, 20, 20), tape=False, x=540, y=280, rot=2)],
    caption=dict(y=0.86),
    stamps=[dict(at='L5:billion', until='END', text='2.6 BILLION', size=110, color=(220, 40, 40), x=540, y=300, rot=-6)],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True, ticks=True)),
                         ('L2', 'L5', ['Esus', 'Dm9'], dict(bright=(0.4, 0.6), pulse=True, ticks=True)),
                         ('L5', 'END', ['Fmaj7', 'Am9'], dict(bright=(0.4, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L1:twitch', 'impact', dict(level=0.3))]),
)
