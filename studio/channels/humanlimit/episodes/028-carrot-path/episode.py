"""HUMAN LIMIT #028 — PATH format: where the orange of a carrot goes (X-ray look on dark navy, numpy + Pillow).
World = four plates: 0 = head profile with a glowing carrot, oesophagus and stomach (painter from 019-water-path),
1 = small intestine coils + large intestine (stage 1: orange pigment crosses the gut wall), 2 = liver (stage 1: it
glows orange) and a cross-section of an eye (stage 2: the retina lights up), 3 = an open hand (stage 1: orange palm).
A glowing orange dot (beta-carotene) stays at screen centre while the camera chases it.
Facts: NIH ODS 'Vitamin A and Carotenoids' (carotenoids absorbed by duodenal cells; converted into vitamin A; most
vitamin A stored in the liver; vitamin A is part of rhodopsin, the light-sensitive protein in the retina;
carotenodermia = harmless yellow-orange skin); MedlinePlus 'Vitamin A' (body converts beta-carotene into vitamin A;
stored in the liver; produces the pigments in the retina); StatPearls 'Carotenemia' (absorbed in the proximal small
intestine; palms and soles); Cleveland Clinic (about 10 carrots a day for a few weeks can cause carotenemia, most
common on palms and soles). Science story, not a challenge, no diet advice."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
BG, CYAN, BLUE, PINK, GREEN, ORANGE = (8, 16, 38), (90, 210, 255), (90, 130, 255), (255, 110, 190), (120, 255, 150), (255, 170, 80)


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


def bag(cx, cy, rx, ry, tilt=0.0, n=90):
    pts = []
    for t in np.linspace(0, 2 * math.pi, n):
        r = 1 + 0.10 * math.sin(2 * t + 0.6)
        x, y = rx * r * math.cos(t), ry * r * math.sin(t)
        pts.append((cx + x * math.cos(tilt) - y * math.sin(tilt), cy + x * math.sin(tilt) + y * math.cos(tilt)))
    return pts


def upper(acid=False):
    im = base(141)
    # head profile looking right, mouth open
    head = [(420, 120), (560, 40), (760, 40), (930, 120), (1000, 260), (1080, 330), (1010, 380), (1060, 420),
            (920, 440), (1050, 480), (990, 560), (900, 620), (800, 660), (800, 900)]
    back = [(420, 120), (360, 300), (420, 520), (560, 640), (600, 900)]
    im = neon(im, lambda d, c, w: [d.line(head, fill=c, width=w, joint='curve'), d.line(back, fill=c, width=w, joint='curve')],
              CYAN, 12)
    im = neon(im, lambda d, c, w: [d.line([(780, 140), (850, 260)], fill=c, width=w)], (60, 140, 200), 8, 14)  # eye socket hint
    # throat / oesophagus
    oes = [(860, 430), (760, 520), (700, 700), (700, 1100), (720, 1350)]
    im = neon(im, lambda d, c, w: d.line(oes, fill=c, width=w * 3, joint='curve'), BLUE, 10, 20)
    # stomach
    st = bag(820, 1680, 340, 300, 0.35)
    if acid:
        lay = Image.new('L', im.size, 0); ImageDraw.Draw(lay).polygon(st, fill=150)
        cut = Image.new('L', im.size, 0); ImageDraw.Draw(cut).rectangle((0, 1720, W, H), fill=255)
        m = Image.fromarray(np.minimum(np.asarray(lay), np.asarray(cut)).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10))
        im = Image.composite(Image.new('RGB', im.size, (40, 150, 70)), im, m)
        d = ImageDraw.Draw(im); rng = np.random.default_rng(3)
        for _ in range(40):
            x, y, r = rng.uniform(600, 1050), rng.uniform(1760, 1930), rng.uniform(6, 16)
            d.ellipse((x - r, y - r, x + r, y + r), outline=(180, 255, 190), width=3)
    im = neon(im, lambda d, c, w: d.line(st + [st[0]], fill=c, width=w), ORANGE, 14, 26)
    im = neon(im, lambda d, c, w: d.line([(1080, 1880), (1000, 2150), (900, 2400), (860, H)], fill=c, width=w * 2,
                                         joint='curve'), ORANGE, 10, 20)        # exit to small intestine
    return im


def lower():
    im = base(142)
    # large intestine frame (up right, across, down left)
    colon = [(1180, 1950), (1200, 1200), (1180, 300), (720, 220), (260, 300), (240, 1200), (300, 1900), (600, 2100),
             (720, 2300), (720, H)]
    im = neon(im, lambda d, c, w: d.line(colon, fill=c, width=w * 4, joint='curve'), CYAN, 12, 26)
    # small intestine coils
    pts = [(860, 0)]
    rows = [450, 620, 790, 960, 1130, 1300, 1470, 1640]
    for k, y in enumerate(rows):
        xs = (420, 1000) if k % 2 == 0 else (1000, 420)
        for t in np.linspace(0, 1, 18):
            pts.append((xs[0] + (xs[1] - xs[0]) * t, y + 40 * math.sin(t * math.pi * 3)))
    pts += [(500, 1780), (900, 1880), (1180, 1950)]
    im = neon(im, lambda d, c, w: d.line(pts, fill=c, width=w * 2, joint='curve'), PINK, 8, 18)
    return im



def lower_wet():
    im = lower()
    rng = np.random.default_rng(7)
    def caps(d, c, w):
        for y in (535, 705, 875, 1045, 1215, 1385, 1555):
            for x in np.linspace(470, 950, 7):
                d.line([(x, y - 30), (x + 25, y + 10), (x + 5, y + 50)], fill=c, width=max(3, w // 3), joint='curve')
    im = neon(im, caps, (255, 70, 80), 8, 12)
    d = ImageDraw.Draw(im)
    for _ in range(70):
        x, y, r = rng.uniform(430, 990), rng.uniform(420, 1680), rng.uniform(7, 15)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(120, 200, 255), outline=(220, 245, 255), width=3)
    return im


def kidney_pts(cx, cy, flip):
    pts = []
    for t in np.linspace(0, 2 * math.pi, 120):
        x, y = 190 * math.cos(t), 300 * math.sin(t)
        if flip * x > 0:                                   # notch (hilum) on the inner side
            x -= flip * 110 * math.exp(-(y / 110) ** 2) * (flip * x / 190)
        pts.append((cx + x, cy + y))
    return pts


def kidneys(full=False):
    im = base(151)
    Lk, Rk = kidney_pts(400, 950, 1), kidney_pts(1040, 950, -1)
    im = neon(im, lambda d, c, w: [d.line([(650, 0), (650, 1700)], fill=c, width=w * 3)], (255, 70, 80), 10, 20)   # aorta
    im = neon(im, lambda d, c, w: [d.line([(790, 0), (790, 1700)], fill=c, width=w * 3)], BLUE, 10, 20)           # vena cava
    im = neon(im, lambda d, c, w: [d.line([(650, 900), (530, 930)], fill=c, width=w * 2),
                                   d.line([(650, 900), (910, 930)], fill=c, width=w * 2)], (255, 70, 80), 8, 16)
    for k in (Lk, Rk):
        im = neon(im, lambda d, c, w, k=k: d.line(k + [k[0]], fill=c, width=w), ORANGE, 14, 28)
    d = ImageDraw.Draw(im)
    for cx, s in ((400, 1), (1040, -1)):                  # filter units hint
        for a in np.linspace(-1.2, 1.2, 9):
            x, y = cx - s * 60 + s * 0 + 120 * math.cos(a) * -s, 950 + 220 * math.sin(a)
            d.ellipse((x - 9, y - 9, x + 9, y + 9), outline=(255, 210, 150), width=3)
    ure = [[(500, 1050), (560, 1400), (620, 1800), (660, 2000)], [(940, 1050), (880, 1400), (820, 1800), (780, 2000)]]
    im = neon(im, lambda d, c, w: [d.line(u, fill=c, width=w * 2, joint='curve') for u in ure], CYAN, 8, 16)
    bl = bag(720, 2150, 260, 190, 0.0)
    if full:
        lay = Image.new('L', im.size, 0); ImageDraw.Draw(lay).polygon(bl, fill=170)
        cut = Image.new('L', im.size, 0); ImageDraw.Draw(cut).rectangle((0, 2110, W, H), fill=255)
        m = Image.fromarray(np.minimum(np.asarray(lay), np.asarray(cut)).astype(np.uint8)).filter(ImageFilter.GaussianBlur(8))
        im = Image.composite(Image.new('RGB', im.size, (200, 170, 40)), im, m)
    im = neon(im, lambda d, c, w: d.line(bl + [bl[0]], fill=c, width=w), CYAN, 14, 26)
    return im



def upper_carrot():
    im = upper()
    car = [(1010, 400), (1330, 300), (1350, 345), (1040, 470)]
    im = neon(im, lambda d, c, w: d.polygon(car, outline=c, width=w), ORANGE, 12, 26)
    lay = Image.new('L', im.size, 0); ImageDraw.Draw(lay).polygon(car, fill=120)
    im = Image.composite(Image.new('RGB', im.size, (255, 120, 20)), im, lay.filter(ImageFilter.GaussianBlur(4)))
    im = neon(im, lambda d, c, w: [d.line([(1330, 315), (1420, 240)], fill=c, width=w),
                                   d.line([(1340, 330), (1430, 330)], fill=c, width=w)], GREEN, 10, 18)
    return im


def lower_orange():
    im = lower()
    rng = np.random.default_rng(8)
    def caps(d, c, w):
        for y in (535, 705, 875, 1045, 1215, 1385, 1555):
            for x in np.linspace(470, 950, 7):
                d.line([(x, y - 30), (x + 25, y + 10), (x + 5, y + 50)], fill=c, width=max(3, w // 3), joint='curve')
    im = neon(im, caps, (255, 70, 80), 8, 12)
    d = ImageDraw.Draw(im)
    for _ in range(80):
        x, y, r = rng.uniform(430, 990), rng.uniform(420, 1680), rng.uniform(7, 15)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 140, 30), outline=(255, 230, 170), width=3)
    return im


LIVER = [(180, 520), (420, 330), (820, 300), (1180, 330), (1300, 430), (1220, 560), (960, 760), (640, 1000),
         (420, 1040), (240, 900), (170, 700)]


def organs(liver_glow=False, retina=False):
    im = base(161)
    if liver_glow:
        lay = Image.new('L', im.size, 0); ImageDraw.Draw(lay).polygon(LIVER, fill=170)
        im = Image.composite(Image.new('RGB', im.size, (255, 120, 20)), im, lay.filter(ImageFilter.GaussianBlur(30)))
        d = ImageDraw.Draw(im); rng = np.random.default_rng(5)
        for _ in range(45):
            x, y, r = rng.uniform(320, 1100), rng.uniform(430, 860), rng.uniform(8, 15)
            d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 200, 90), outline=(255, 245, 210), width=3)
    im = neon(im, lambda d, c, w: d.line(LIVER + [LIVER[0]], fill=c, width=w, joint='curve'), (200, 90, 255), 14, 28)
    im = neon(im, lambda d, c, w: d.line([(760, 1040), (740, 1250), (720, 1400)], fill=c, width=w * 2), (255, 70, 80), 8, 16)
    # eye cross-section, looking right
    cx, cy, r = 700, 1900, 430
    ball = [(cx + r * math.cos(t), cy + r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 120)]
    im = neon(im, lambda d, c, w: d.line(ball + [ball[0]], fill=c, width=w), CYAN, 14, 28)
    im = neon(im, lambda d, c, w: d.arc((cx + 250, cy - 260, cx + 520, cy + 260), -70, 70, fill=c, width=w), CYAN, 12, 22)
    im = neon(im, lambda d, c, w: d.ellipse((cx + 240, cy - 150, cx + 330, cy + 150), outline=c, width=w), BLUE, 10, 20)
    im = neon(im, lambda d, c, w: [d.line([(cx + 300, cy - 300), (cx + 330, cy - 160)], fill=c, width=w),
                                   d.line([(cx + 300, cy + 300), (cx + 330, cy + 160)], fill=c, width=w)], GREEN, 8, 16)
    im = neon(im, lambda d, c, w: d.line([(cx - r - 10, cy), (cx - r - 260, cy + 120), (cx - r - 300, cy + 500)],
                                         fill=c, width=w * 3, joint='curve'), (255, 214, 40), 8, 18)   # optic nerve
    col = PINK if retina else (110, 70, 140)
    im = neon(im, lambda d, c, w: d.arc((cx - r + 30, cy - r + 30, cx + r - 30, cy + r - 30), 120, 240, fill=c, width=w * 2),
              col, 12 if retina else 6, 30 if retina else 10)
    if retina:
        im = neon(im, lambda d, c, w: [d.line([(cx + 600, cy + 40 * k), (cx + 320, cy + 20 * k), (cx - r + 60, cy + 120 * k)],
                                              fill=c, width=w) for k in (-1, 0, 1)], (255, 245, 200), 5, 12)
    return im


def hand(orange=False):
    im = base(171)
    palm = bag(720, 1500, 380, 440, 0.0)
    fingers = [(330, 1240, 420, 640, -0.35), (520, 1100, 560, 380, -0.12), (720, 1070, 720, 330, 0.0),
               (920, 1100, 880, 380, 0.12), (1080, 1600, 1330, 1150, 0.9)]
    if orange:
        lay = Image.new('L', im.size, 0); dl = ImageDraw.Draw(lay)
        dl.polygon(palm, fill=200)
        for x0, y0, x1, y1, _ in fingers: dl.line([(x0, y0), (x1, y1)], fill=200, width=150)
        im = Image.composite(Image.new('RGB', im.size, (255, 135, 25)), im, lay.filter(ImageFilter.GaussianBlur(40)))
    def draw(d, c, w):
        d.line(palm + [palm[0]], fill=c, width=w, joint='curve')
        for x0, y0, x1, y1, _ in fingers:
            d.line([(x0, y0), (x1, y1)], fill=c, width=w * 9)
    im = neon(im, draw, ORANGE if orange else CYAN, 8, 30)
    d = ImageDraw.Draw(im)
    for x0, y0, x1, y1, _ in fingers:                          # bones inside the fingers
        d.line([(x0, y0), (x1, y1)], fill=(20, 30, 60), width=46)
        d.line([(x0, y0), (x1, y1)], fill=(230, 240, 255) if not orange else (255, 235, 200), width=26)
    for x in (480, 620, 760, 900):
        d.line([(x, 1250), (x + (x - 720) * 0.1, 1750)], fill=(230, 240, 255) if not orange else (255, 235, 200), width=24)
    d.line([(720, 1940), (720, H)], fill=(230, 240, 255), width=60)
    return im


def dot_png(work):
    S = 260; g = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    d.ellipse((30, 30, S - 30, S - 30), fill=(255, 140, 20, 200)); g = g.filter(ImageFilter.GaussianBlur(28))
    d = ImageDraw.Draw(g)
    d.ellipse((75, 75, S - 75, S - 75), fill=(255, 150, 30, 255), outline=(255, 240, 200, 255), width=8)
    d.ellipse((100, 100, 122, 122), fill=(255, 250, 230, 230))
    g.save(Path(work) / 'dot.png')


def paint(work):
    out = Path(work)
    for s in ('up', 'low', 'org', 'hand'): (out / s).mkdir(parents=True, exist_ok=True)
    upper_carrot().save(out / 'up/00.png')
    lower().save(out / 'low/00.png'); lower_orange().save(out / 'low/01.png')
    organs().save(out / 'org/00.png'); organs(True).save(out / 'org/01.png'); organs(True, True).save(out / 'org/02.png')
    hand().save(out / 'hand/00.png'); hand(True).save(out / 'hand/01.png')
    dot_png(work)


PH = 2560


def C(*keys, plates=4):
    """clamp camera keyframes so the 9:16 view never leaves the plates"""
    out = []
    for t, x, y, h in keys:
        hw = h * 9 / 32 + 12
        out.append((t, min(max(x, hw), W - hw), min(max(y, h / 2 + 12), plates * PH - h / 2 - 12), h))
    return out


YEL = dict(font='AlfaSlabOne-400', paper=(255, 214, 40), ink=(20, 20, 20), tape=False)
EPISODE = dict(
    chapter='The Orange Route',
    title="You Eat a Carrot. Here's Where the Orange Goes. 🥕 #shorts",
    description=("Follow the orange of one carrot. The colour is a pigment called beta-carotene. It travels down to "
                 "your stomach and on into your small intestine, where it is absorbed through the gut wall. Your body "
                 "converts some of it into vitamin A, and most of the body's vitamin A is stored in the liver. Your "
                 "eyes need vitamin A for rhodopsin, the light-sensitive pigment in the retina. And people who eat a "
                 "lot of carrots – Cleveland Clinic gives the example of about 10 a day for a few weeks – can get "
                 "carotenemia: yellow-orange skin, most often on the palms and soles. It is harmless and fades once "
                 "beta-carotene intake goes down.\n"
                 "Sources: NIH Office of Dietary Supplements 'Vitamin A and Carotenoids' (ods.od.nih.gov); MedlinePlus "
                 "'Vitamin A'; StatPearls 'Carotenemia' (NCBI Bookshelf); Cleveland Clinic 'Can Eating Too Many Carrots "
                 "Turn Your Skin Orange?'.\n"
                 "Science story, not a challenge, not medical or diet advice.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['carrot', 'beta carotene', 'carotenemia', 'orange skin', 'vitamin a', 'human body',
          'how the body works', 'anatomy', 'body facts', 'science', 'shorts'],
    voice='af_heart',
    punch=0.08,
    lines=["You eat a carrot. Now follow the orange.",
           "The orange is a pigment called beta-carotene. It slides down into your stomach.",
           "Then into your small intestine, where it's absorbed through the wall.",
           "Your body turns some of it into vitamin A, and stores it in your liver.",
           "Your eyes use vitamin A to build the light-catching pigment in your retina.",
           "And people who eat about ten carrots a day for weeks can get orange palms."],
    display=[(5, 'ten', '10')],
    gaps=[0.15, 0.35, 0.35, 0.35, 0.35, 0.4],
    tail=1.2,
    plates=[dict(stages=['up/00.png']),
            dict(stages=['low/00.png', 'low/01.png'], show=[(0, 0), ('L2:absorbed', 1)]),
            dict(stages=['org/00.png', 'org/01.png', 'org/02.png'], show=[(0, 0), ('L3:liver', 1), ('L4:retina', 2)]),
            dict(stages=['hand/00.png', 'hand/01.png'], show=[(0, 0), ('L5:orange', 1)])],
    camera=C((0, 1050, 560, 1500), ('L0.end', 980, 520, 1600), ('L1', 820, 700, 1800), ('L1@0.6', 720, 1200, 1900),
             ('L1.end', 820, 1700, 1700), ('L2', 900, PH + 300, 1900), ('L2@0.6', 720, PH + 1000, 2200),
             ('L2.end', 720, PH + 1100, 1600),
             ('L3', 720, 2 * PH + 650, 1700), ('L3.end', 720, 2 * PH + 700, 1400),
             ('L4', 720, 2 * PH + 1700, 1800), ('L4.end', 680, 2 * PH + 1900, 1400),
             ('L5', 720, 3 * PH + 1300, 2200), ('L5@0.6', 720, 3 * PH + 1300, 2000), ('END', 720, 3 * PH + 1350, 1800)),
    sprites=[dict(img='dot.png', trail=3, streak=(255, 150, 40),
                  path=[(0, 540, 960, 0, 1.1), ('L3', 540, 960, 0, 0.9), ('L4', 540, 960, 0, 0.7),
                        ('L5', 540, 960, 0, 0.6), ('END', 540, 960, 0, 0.6)])],
    cards=[dict(at=0, until='L1-0.1', text="ORANGE", size=120, x=540, y=1250, rot=-3, **YEL),
           dict(at='L1:stomach', until='L2', text="STOMACH", size=80, x=540, y=330, rot=2, **YEL),
           dict(at='L2', until='L3', text="SMALL INTESTINE", size=72, x=540, y=330, rot=-2, **YEL),
           dict(at='L3:liver', until='L4', text="LIVER", size=80, x=540, y=330, rot=2, **YEL),
           dict(at='L4:retina', until='L5', text="RETINA", size=80, x=540, y=330, rot=-2, **YEL),
           dict(at='L5:orange', until='END', text="ORANGE PALMS", size=76, x=540, y=330, rot=2, **YEL)],
    caption=dict(y=0.86),
    stamps=[dict(at='L5:ten', text='10 A DAY, FOR WEEKS', size=72, color=(255, 255, 255), x=540, y=560, rot=-6)],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True, ticks=True)),
                         ('L2', 'L5', ['Esus', 'Dm9'], dict(bright=(0.4, 0.6), pulse=True, ticks=True)),
                         ('L5', 'END', ['Fmaj7', 'Am9'], dict(bright=(0.4, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L5:orange', 'impact', dict(level=0.5))]),
)
