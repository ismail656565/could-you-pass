"""HUMAN LIMIT #025 — "becomes part of you" #2: about 8% of your DNA came from ancient viruses (endogenous
retroviruses, HERVs), and one virus-born gene, syncytin, helps build the placenta.
X-ray look on dark navy (numpy + Pillow). Plate 0 = a huge glowing DNA helix; stage 1 lights two virus segments red.
Plate 1 = an ancient virus particle next to an egg cell; stage 1 = the virus has written a red strand into the nucleus.
Plate 2 = womb, baby and the gold placenta (stage 1 = placenta glowing).
Facts: Tufts University School of Medicine (HERVs make up around 8% of the human genome, left by infections of primate
ancestors millions of years ago; some retroviruses infected germ cells – egg or sperm – and so became part of the
ancestral genome; syncytin, a gene derived from an ancient retrovirus, plays an important role in forming the
placenta); de Parseval & Heidmann / Review 'Human endogenous retroviruses and the placenta' (PubMed 19474286: up to 8%
of the human genome is of retroviral origin); NIH NIGMS Biomedical Beat 2016 (syncytin, an ERV-derived gene, key role
in placenta development). Science story, not medical advice."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
PH = H
BG, CYAN, BLUE, GOLD, RED, PINK = (8, 16, 38), (90, 210, 255), (90, 150, 255), (255, 200, 70), (255, 60, 80), (255, 120, 190)


def base(seed):
    rng = np.random.default_rng(seed)
    y = np.linspace(-1, 1, H)[:, None, None]; x = np.linspace(-1, 1, W)[None, :, None]
    a = np.array(BG, np.float32)[None, None] * (1.25 - 0.35 * np.hypot(x, y)) + rng.normal(0, 3, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGB')


def glow_add(im, g, k=0.9):
    return Image.fromarray(np.clip(np.asarray(im, np.int16) + np.asarray(g, np.int16) * k, 0, 255).astype(np.uint8))


def neon(im, fn, col, w=14, blur=24):
    g = Image.new('RGB', im.size, (0, 0, 0)); fn(ImageDraw.Draw(g), col, w * 3)
    im = glow_add(im, g.filter(ImageFilter.GaussianBlur(blur)), 0.8)
    fn(ImageDraw.Draw(im), tuple(min(255, c + 90) for c in col), w)
    return im


def helix(im, cx, y0, y1, A, P, w, lit=(), phase=0.0):
    """two glowing strands + rungs; rungs whose index falls in a lit range are red (virus DNA)"""
    ys = np.arange(y0, y1, 4)
    sA = [(cx + A * math.sin(2 * math.pi * (y - y0) / P + phase), y) for y in ys]
    sB = [(cx - A * math.sin(2 * math.pi * (y - y0) / P + phase), y) for y in ys]
    rung_y = np.arange(y0 + 20, y1 - 10, P / 10)
    def rungs(d, c, ww, red):
        for i, y in enumerate(rung_y):
            on = any(a <= i < b for a, b in lit)
            if on != red:
                continue
            xa = cx + A * math.sin(2 * math.pi * (y - y0) / P + phase)
            d.line((xa, y, 2 * cx - xa, y), fill=c, width=ww)
    im = neon(im, lambda d, c, ww: rungs(d, c, ww, False), BLUE, max(6, w // 2), 14)
    if lit:
        im = neon(im, lambda d, c, ww: rungs(d, c, int(ww * 1.6), True), RED, max(6, w // 2), 30)
    im = neon(im, lambda d, c, ww: (d.line(sA, fill=c, width=ww, joint='curve'), d.line(sB, fill=c, width=ww, joint='curve')),
              CYAN, w, 26)
    return im


def plate_dna(lit):
    im = base(251)
    return helix(im, 720, -60, H + 60, 330, 980, 18, lit=((5, 9), (24, 28)) if lit else ())


def virus(im, cx, cy, r):
    def f(d, c, w):
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=c, width=w)
        for k in range(14):
            a = 2 * math.pi * k / 14
            x0, y0 = cx + r * math.cos(a), cy + r * math.sin(a)
            x1, y1 = cx + (r + 70) * math.cos(a), cy + (r + 70) * math.sin(a)
            d.line((x0, y0, x1, y1), fill=c, width=w)
            d.ellipse((x1 - 18, y1 - 18, x1 + 18, y1 + 18), fill=c)
    im = neon(im, f, RED, 12, 30)
    return neon(im, lambda d, c, w: d.arc((cx - r * 0.55, cy - r * 0.55, cx + r * 0.55, cy + r * 0.55), 20, 320, fill=c, width=w),
                RED, 9, 16)


def plate_egg(inside):
    im = base(252)
    ex, ey, er = 720, 1500, 520
    lay = Image.new('L', im.size, 0); ImageDraw.Draw(lay).ellipse((ex - er, ey - er, ex + er, ey + er), fill=40)
    im = Image.composite(Image.new('RGB', im.size, CYAN), im, lay.filter(ImageFilter.GaussianBlur(8)))
    im = neon(im, lambda d, c, w: d.ellipse((ex - er, ey - er, ex + er, ey + er), outline=c, width=w), CYAN, 14, 30)
    im = neon(im, lambda d, c, w: d.ellipse((ex - 190, ey - 150, ex + 210, ey + 230), outline=c, width=w), BLUE, 10, 20)
    if inside:
        im = virus(im, 1010, 870, 120)
        pts = [(ex - 120 + 240 * t, ey + 40 + 70 * math.sin(t * 9)) for t in np.linspace(0, 1, 60)]
        im = neon(im, lambda d, c, w: d.line(pts, fill=c, width=w, joint='curve'), RED, 14, 26)
        tr = [(1010 - 190 * t, 870 + 560 * t + 40 * math.sin(t * 12)) for t in np.linspace(0, 1, 60)]
        im = neon(im, lambda d, c, w: d.line(tr, fill=c, width=w // 2, joint='curve'), RED, 8, 18)
    else:
        im = virus(im, 1080, 760, 150)
    return im


def plate_womb(glow):
    im = base(253)
    wx, wy = 720, 1350
    im = neon(im, lambda d, c, w: d.ellipse((wx - 520, wy - 560, wx + 520, wy + 560), outline=c, width=w), PINK, 14, 30)
    im = neon(im, lambda d, c, w: d.arc((wx - 300, wy - 260, wx + 240, wy + 330), 60, 330, fill=c, width=w * 2), CYAN, 10, 20)
    im = neon(im, lambda d, c, w: d.ellipse((wx - 110, wy - 280, wx + 110, wy - 70), outline=c, width=w), CYAN, 10, 20)
    pc = (wx + 300, wy - 280)
    if glow:
        g = Image.new('RGB', im.size, (0, 0, 0))
        ImageDraw.Draw(g).ellipse((pc[0] - 260, pc[1] - 260, pc[0] + 260, pc[1] + 260), fill=GOLD)
        im = glow_add(im, g.filter(ImageFilter.GaussianBlur(90)), 0.7)
    im = neon(im, lambda d, c, w: d.ellipse((pc[0] - 170, pc[1] - 150, pc[0] + 150, pc[1] + 170), outline=c, width=w), GOLD, 14, 26)
    cord = [(pc[0] - 120 - 260 * t, pc[1] + 140 + 340 * t + 30 * math.sin(t * 14)) for t in np.linspace(0, 1, 50)]
    im = neon(im, lambda d, c, w: d.line(cord, fill=c, width=w, joint='curve'), GOLD, 9, 16)
    if glow:   # a little red virus-born helix inside the placenta
        im = helix(im, pc[0] - 10, pc[1] - 110, pc[1] + 130, 50, 160, 6, lit=((0, 20),))
    return im


def paint(work):
    out = Path(work)
    for sub in ('dna', 'egg', 'womb'):
        (out / sub).mkdir(parents=True, exist_ok=True)
    plate_dna(False).save(out / 'dna/00.png'); plate_dna(True).save(out / 'dna/01.png')
    plate_egg(False).save(out / 'egg/00.png'); plate_egg(True).save(out / 'egg/01.png')
    plate_womb(False).save(out / 'womb/00.png'); plate_womb(True).save(out / 'womb/01.png')


def C(*keys, plates=3):
    out = []
    for t, x, y, h in keys:
        hw = h * 9 / 32 + 12
        out.append((t, min(max(x, hw), W - hw), min(max(y, h / 2 + 12), plates * PH - h / 2 - 12), h))
    return out


YEL = dict(font='AlfaSlabOne-400', paper=(255, 214, 40), ink=(20, 20, 20), tape=False)
EPISODE = dict(
    chapter='Virus Inside',
    title="About 8% of Your DNA Came From Ancient Viruses. 🧬 #shorts",
    description=("Around 8% of the human genome is made of endogenous retroviruses: leftovers of virus infections in our "
                 "primate ancestors millions of years ago. Some of those viruses infected egg or sperm cells, so their genes "
                 "were passed down through every generation. One of them became syncytin, a gene that plays an important "
                 "role in forming the placenta.\n"
                 "Sources: Tufts University School of Medicine – 'How DNA from ancient pandemics plays a role in human disease "
                 "and development'; 'Review: human endogenous retroviruses and the placenta' (PubMed 19474286); "
                 "NIH NIGMS Biomedical Beat – 'Our complicated relationship with viruses' (2016).\n"
                 "Science story, not a challenge, not medical advice.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['endogenous retrovirus', 'virus dna', 'human genome', 'syncytin', 'placenta', 'dna facts', 'human body',
          'body facts', 'science', 'shorts'],
    voice='af_heart',
    punch=0.06,
    lines=["Part of your DNA isn't really yours.",
           "About eight percent of it came from viruses.",
           "Millions of years ago, viruses infected the eggs and sperm of our ancestors.",
           "Their genes got copied into every generation after, all the way to you.",
           "And one of those virus genes, called syncytin, helps build the placenta.",
           "So an ancient virus helped build the place where you grew."],
    gaps=[0.15, 0.35, 0.4, 0.35, 0.4, 0.45],
    display=[(1, 'eight percent', '8%')],
    plates=[dict(stages=['dna/00.png', 'dna/01.png'], show=[(0, 1)]),
            dict(stages=['egg/00.png', 'egg/01.png'], show=[(0, 0), ('L2@0.6', 1)]),
            dict(stages=['womb/00.png', 'womb/01.png'], show=[(0, 0), ('L4:syncytin', 1)])],
    camera=C((0, 720, 1100, 2000), ('L0.end', 720, 1150, 2100), ('L1', 720, 900, 1500), ('L1.end', 720, 950, 1700),
            ('L2', 720, PH + 1300, 2400), ('L2.end', 760, PH + 1250, 2200),
            ('L3', 720, 1400, 2500), ('L3.end', 720, 1300, 2500),
            ('L4', 720, 2 * PH + 1250, 2450), ('L4.end', 900, 2 * PH + 1100, 1700),
            ('L5', 720, 2 * PH + 1250, 2300), ('END', 720, 2 * PH + 1250, 2450)),
    cards=[dict(at=0, until='L2', text="8% VIRUS", size=120, x=540, y=960, rot=-3, **YEL),
           dict(at='L4:syncytin', until='L5', text="SYNCYTIN", size=84, x=540, y=330, rot=-2, **YEL)],
    caption=dict(y=0.86),
    stamps=[dict(at='L5', text="STILL INSIDE YOU", size=80, color=(255, 214, 40), x=540, y=1500, rot=-6)],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Esus', 'Dm9'], dict(bright=(0.4, 0.6), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Am9'], dict(bright=(0.4, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L4:syncytin', 'impact', dict(level=0.5))]),
)
