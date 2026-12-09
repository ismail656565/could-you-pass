"""HUMAN LIMIT #018 — "becomes part of you" experiment: your mom's cells are still living inside you (microchimerism).
X-ray look on dark navy (numpy + Pillow). Plate 0 = a glowing translucent body ("you") with gold cells scattered
inside; stage 1 adds mom's silhouette beside it carrying blue cells. Plate 1 = pregnancy: mother's body, womb and
placenta, gold and blue cells crossing both ways (stage 1 = cells settled in both bodies).
Facts: Scientific American 'Your Cells Are My Cells' (the placenta is not an impenetrable barrier; maternal cells reach
the fetus and fetal cells reach the mother; maternal cells found in the blood of a 46-year-old with a normal immune
system; "many, perhaps all, people" carry maternal cells); Bianchi et al. 1996, PNAS (PubMed 8570620: male fetal
progenitor cells persist in maternal blood for as long as 27 years postpartum); Fred Hutch 2008 (cells pass between
mother and fetus and can be found in both, even decades later). No health claims. Science story, not medical advice."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
PH = H
BG, CYAN, BLUE, GOLD, PINK = (8, 16, 38), (90, 210, 255), (90, 150, 255), (255, 200, 70), (255, 120, 190)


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


def body_pts(cx, top, s):
    """front-view body outline (without head), top = shoulder line"""
    P = [(-0.0, -0.05), (0.22, 0.0), (0.42, 0.05), (0.52, 0.2), (0.56, 0.55), (0.6, 0.95), (0.48, 0.97), (0.42, 0.62),
         (0.38, 0.9), (0.36, 1.25), (0.33, 1.95), (0.12, 1.97), (0.05, 1.3), (0.0, 1.2)]
    right = [(cx + x * s, top + y * s) for x, y in P]
    left = [(cx - x * s, top + y * s) for x, y in reversed(P)]
    return right + left


def person(im, cx, top, s, col, fill_alpha=40):
    pts = body_pts(cx, top, s)
    head = (cx - 0.17 * s, top - 0.42 * s, cx + 0.17 * s, top - 0.04 * s)
    lay = Image.new('L', im.size, 0); d = ImageDraw.Draw(lay)
    d.polygon(pts, fill=fill_alpha); d.ellipse(head, fill=fill_alpha)
    im = Image.composite(Image.new('RGB', im.size, col), im, lay.filter(ImageFilter.GaussianBlur(6)))
    im = neon(im, lambda d, c, w: [d.line(pts + [pts[0]], fill=c, width=w, joint='curve'), d.ellipse(head, outline=c, width=w)],
              col, 10, 22)
    return im, pts, head


def cells(im, pts, head, col, n, seed, r=(9, 16)):
    m = Image.new('L', im.size, 0); d = ImageDraw.Draw(m); d.polygon(pts, fill=255); d.ellipse(head, fill=255)
    mask = np.asarray(m) > 0
    rng = np.random.default_rng(seed)
    ys, xs = np.nonzero(mask)
    idx = rng.choice(len(xs), n, replace=False)
    g = Image.new('RGB', im.size, (0, 0, 0)); dg = ImageDraw.Draw(g)
    for i in idx:
        x, y, rr = xs[i], ys[i], rng.uniform(*r)
        dg.ellipse((x - rr * 2.4, y - rr * 2.4, x + rr * 2.4, y + rr * 2.4), fill=col)
    g = g.filter(ImageFilter.GaussianBlur(14))
    im = Image.fromarray(np.clip(np.asarray(im, np.int16) + np.asarray(g, np.int16), 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    for i in idx:
        x, y, rr = xs[i], ys[i], rng.uniform(*r)
        d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=tuple(min(255, c + 60) for c in col), outline=(255, 255, 240), width=3)
        d.ellipse((x - rr * 0.35, y - rr * 0.35, x + rr * 0.35, y + rr * 0.35), fill=tuple(c // 2 for c in col))
    return im


def plate_you(with_mom):
    im = base(181)
    if with_mom:
        im, mp, mh = person(im, 1080, 1150, 700, PINK, 30)
        im = cells(im, mp, mh, BLUE, 26, 7)
        cx = 520
    else:
        cx = 720
    im, yp, yh = person(im, cx, 900, 880 if not with_mom else 760, CYAN, 40)
    im = cells(im, yp, yh, GOLD, 40, 5)
    return im


def plate_womb(settled):
    im = base(182)
    im, mp, mh = person(im, 720, 700, 1000, PINK, 30)
    wx, wy = 720, 1500                                                    # womb
    im = neon(im, lambda d, c, w: d.ellipse((wx - 300, wy - 280, wx + 300, wy + 280), outline=c, width=w), PINK, 12, 26)
    im = neon(im, lambda d, c, w: d.arc((wx - 170, wy - 170, wx + 140, wy + 170), 60, 330, fill=c, width=w * 2), CYAN, 9, 18)
    im = neon(im, lambda d, c, w: d.ellipse((wx - 60, wy - 170, wx + 60, wy - 50), outline=c, width=w), CYAN, 9, 18)  # baby head
    im = neon(im, lambda d, c, w: d.ellipse((wx + 150, wy - 250, wx + 290, wy - 60), outline=c, width=w), GOLD, 10, 20)  # placenta
    d = ImageDraw.Draw(im)
    rng = np.random.default_rng(9)
    for k in range(9):                                                     # cells crossing both ways
        t = k / 8
        x1, y1 = wx + 220 - t * 230, wy - 160 + t * 150
        d.ellipse((x1 - 14, y1 - 14, x1 + 14, y1 + 14), fill=(255, 220, 110), outline=(255, 255, 240), width=3)
        x2, y2 = wx + 40 + t * 380, wy - 40 - t * 520
        d.ellipse((x2 - 12, y2 - 12, x2 + 12, y2 + 12), fill=(140, 190, 255), outline=(255, 255, 240), width=3)
    if settled:
        im = cells(im, mp, mh, BLUE, 30, 11)
        lay = Image.new('L', im.size, 0); ImageDraw.Draw(lay).ellipse((wx - 170, wy - 170, wx + 140, wy + 170), fill=255)
        pts = [(wx - 150 + 280 * a, wy - 140 + 280 * b) for a, b in rng.random((14, 2))]
        d = ImageDraw.Draw(im)
        for x, y in pts:
            if (x - wx + 15) ** 2 + (y - wy) ** 2 < 150 ** 2:
                d.ellipse((x - 11, y - 11, x + 11, y + 11), fill=(255, 220, 110), outline=(255, 255, 240), width=3)
    return im


def paint(work):
    out = Path(work); (out / 'you').mkdir(parents=True, exist_ok=True); (out / 'womb').mkdir(parents=True, exist_ok=True)
    plate_you(False).save(out / 'you/00_you.png'); plate_you(True).save(out / 'you/01_mom.png')
    plate_womb(False).save(out / 'womb/00_cross.png'); plate_womb(True).save(out / 'womb/01_settled.png')


def C(*keys, plates=2):
    """clamp camera keyframes so the 9:16 view never leaves the plates"""
    out = []
    for t, x, y, h in keys:
        hw = h * 9 / 32 + 12
        out.append((t, min(max(x, hw), W - hw), min(max(y, h / 2 + 12), plates * PH - h / 2 - 12), h))
    return out


YEL = dict(font='AlfaSlabOne-400', paper=(255, 214, 40), ink=(20, 20, 20), tape=False)
EPISODE = dict(
    chapter='Still Inside',
    title="Your Mom's Cells Are Still Living Inside You. 🧬 #shorts",
    description=("During pregnancy, the placenta is not a perfect wall: some of the mother's cells cross to the baby, "
                 "and some of the baby's cells cross to the mother. A few of them can stay for decades. This is called "
                 "microchimerism. Researchers have found a mother's cells in the blood of a 46-year-old, and cells "
                 "from sons in their mothers' blood as long as 27 years after birth. Scientific American: many, perhaps "
                 "all, people carry some of their mother's cells.\n"
                 "Sources: Scientific American 'Your Cells Are My Cells'; Bianchi et al. 1996, PNAS – 'Male fetal "
                 "progenitor cells persist in maternal blood for as long as 27 years postpartum' (PubMed 8570620); "
                 "Fred Hutchinson Cancer Center (2008) 'The ties that bind'.\n"
                 "Science story, not a challenge, not medical advice.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['microchimerism', "mom's cells", 'mother and baby cells', 'placenta', 'pregnancy science', 'human body',
          'body facts', 'science', 'shorts'],
    voice='af_heart',
    punch=0.06,
    lines=["Some of your mom's cells never left you.",
           "And your mom may still carry some of yours.",
           "Before you were born, cells crossed the placenta, in both directions.",
           "Some of hers settled in your body. Some of yours settled in hers.",
           "Scientists have found a mother's cells in the blood of a forty-six-year-old.",
           "And a son's cells in his mother's blood, twenty-seven years after birth.",
           "Many, perhaps all of us, carry a little bit of mom."],
    gaps=[0.15, 0.35, 0.4, 0.35, 0.35, 0.35, 0.45],
    display=[(4, 'forty-six-year-old.', '46-year-old.'), (5, 'twenty-seven', '27')],
    plates=[dict(stages=['you/00_you.png', 'you/01_mom.png'], show=[(0, 0), ('L1', 1), ('L6', 0)]),
            dict(stages=['womb/00_cross.png', 'womb/01_settled.png'], show=[(0, 0), ('L3', 1)])],
    camera=C((0, 720, 1300, 2000), ('L0.end', 720, 1300, 2200), ('L1', 760, 1350, 2400), ('L1.end', 760, 1300, 2500),
            ('L2', 720, PH + 1300, 2300), ('L2@0.6', 900, PH + 1450, 1500), ('L2.end', 880, PH + 1450, 1600),
            ('L3', 720, PH + 1350, 2300), ('L3.end', 720, PH + 1300, 2450),
            ('L4', 560, 1350, 2200), ('L4.end', 560, 1300, 2300),
            ('L5', 1000, 1500, 2100), ('L5.end', 900, 1400, 2400),
            ('L6', 720, 1300, 2100), ('END', 720, 1300, 2300)),
    cards=[dict(at=0, until='L1', text="STILL INSIDE", size=110, x=540, y=1000, rot=-3, **YEL),
           dict(at='L2', until='L3', text="PLACENTA", size=80, x=540, y=330, rot=-2, **YEL)],
    caption=dict(y=0.86),
    stamps=[dict(at='L5:twenty', text="27 YEARS", size=110, color=(255, 214, 40), x=540, y=1450, rot=-6)],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True, ticks=True)),
                         ('L2', 'L5', ['Esus', 'Dm9'], dict(bright=(0.4, 0.6), pulse=True, ticks=True)),
                         ('L5', 'END', ['Fmaj7', 'Am9'], dict(bright=(0.4, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L5:twenty', 'impact', dict(level=0.5))]),
)
