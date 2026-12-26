"""Percept Lab #036 — Stare Test #18: the red apple afterimage. An own, code-painted fat FILLED apple
(saturated red, small solid green leaf, short brown stem) fills most of the frame on pure black, pulsing slowly
(16 cycled stages) while the viewer stares at the black-and-white dot in its centre for ~20 s; then the screen cuts
to white with the same dot. The cones that respond most to red adapt, so a cyan-green apple seems to float on the
white: a negative afterimage (opponent-process; Emory psych notes, CUNY Sensation & Perception ch. 6). Never a photo."""
import math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
N = 16
S = 2
CX, CY = 720, 1360          # fixation dot in the apple's centre
RED, LIGHT, GREEN, BROWN = (235, 0, 20), (255, 90, 90), (40, 190, 40), (110, 60, 20)


def apple_pts(z, r=520):
    """Apple outline: a fat heart-ish round body with a dimple on top and a slight dent at the bottom."""
    pts = []
    for i in range(360):
        a = 2 * math.pi * i / 360
        s, c = math.sin(a), math.cos(a)
        d = math.atan2(math.sin(a + math.pi / 2), math.cos(a + math.pi / 2))
        rr = r * (1 - 0.16 * math.exp(-(d / 0.32) ** 2) - 0.06 * max(0.0, s) ** 10 + 0.05 * abs(c) * (1 - abs(s)))
        x, y = rr * c * 1.0, rr * s * 1.0
        pts.append(((CX + x * z) * S, (CY + 20 + y * z) * S))
    return pts


def leaf_pts(z):
    """Small solid leaf right of the stem."""
    bx, by = CX + 20 * z, CY - 440 * z
    dx, dy = 230, -150
    nx, ny = 0.55, 0.83
    pts = []
    for i in range(60):
        t = i / 59
        w = 70 * math.sin(math.pi * t)
        pts.append((bx + (dx * t + nx * w) * z, by + (dy * t + ny * w) * z))
    for i in range(60):
        t = 1 - i / 59
        w = 60 * math.sin(math.pi * t)
        pts.append((bx + (dx * t - nx * w) * z, by + (dy * t - ny * w) * z))
    return [(x * S, y * S) for x, y in pts]


def star(phase):
    k = float(0.5 + 0.5 * np.sin(2 * np.pi * phase))
    z = 1 + 0.03 * k
    big = Image.new('RGB', (W * S, H * S), (0, 0, 0))
    mask = Image.new('L', (W * S, H * S), 0)
    d, dm = ImageDraw.Draw(big), ImageDraw.Draw(mask)
    stem = [((CX - 22 * z) * S, (CY - 400 * z) * S), ((CX + 10 * z) * S, (CY - 400 * z) * S),
            ((CX + 60 * z) * S, (CY - 590 * z) * S), ((CX + 30 * z) * S, (CY - 600 * z) * S)]
    d.polygon(stem, fill=BROWN); dm.polygon(stem, fill=255)
    outer = apple_pts(z)
    d.polygon(outer, fill=RED); dm.polygon(outer, fill=255)
    d.ellipse(((CX - 330 * z) * S, (CY - 280 * z) * S, (CX - 150 * z) * S, (CY - 170 * z) * S), fill=LIGHT)
    lf = leaf_pts(z)
    d.polygon(lf, fill=GREEN); dm.polygon(lf, fill=255)
    im = big.resize((W, H), Image.LANCZOS)
    mk = mask.resize((W, H), Image.LANCZOS)
    glow = np.asarray(mk.filter(ImageFilter.GaussianBlur(80 + 30 * k))).astype(np.float32)[..., None] / 255
    m = np.asarray(mk).astype(np.float32)[..., None] / 255
    rgb = np.array([255, 20, 30], np.float32) * glow * (0.45 + 0.3 * k)
    rgb = rgb * (1 - m) + np.asarray(im).astype(np.float32) * m * (0.93 + 0.07 * k)
    out = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), 'RGB')
    dd = ImageDraw.Draw(out)
    dd.ellipse((CX - 28, CY - 28, CX + 28, CY + 28), fill=(255, 255, 255))
    dd.ellipse((CX - 18, CY - 18, CX + 18, CY + 18), fill=(10, 10, 10))
    return out


def white():
    im = Image.new('RGB', (W, H), (250, 250, 250))
    ImageDraw.Draw(im).ellipse((CX - 16, CY - 16, CX + 16, CY + 16), fill=(10, 10, 10))
    return im


def paint(work):
    out = Path(work) / 'star'; out.mkdir(parents=True, exist_ok=True)
    for i in range(N):
        star(i / N).save(out / f'{i:02d}.png')
    white().save(out / 'white.png')


ST = [f'star/{i:02d}.png' for i in range(N)] + ['star/white.png']

LOOP = [(f'L4-{k / 8:.4f}', (-k) % N) for k in range(1, 8 * 22)] + [('L4', N)]

EPISODE = dict(
    chapter='The Red Apple Afterimage',
    title="Stare at This Red Apple for 20 Seconds. Then Look at the White 🍎 #shorts",
    description=("Stare Test #18. Keep your eyes on the black dot in the middle of the red apple for 20 seconds, "
                 "then look at the white screen: a cyan-green apple seems to appear. It's a negative afterimage – "
                 "the cone cells that respond most to the red adapt while you stare, so for a moment "
                 "the white looks tinted in the opposite colour (opponent-process theory). Blink and it fades.\n"
                 "Sources: Emory University 'Color vision' notes (faculty.college.emory.edu/sites/wyttenbach/psycog/vis/color); "
                 "CUNY 'Sensation and Perception', ch. 6 Opponent Process.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['afterimage', 'optical illusion', 'stare test', 'apple illusion', 'brain test', 'stare at the dot',
          'negative afterimage', 'perception', 'colour illusion'],
    voice='af_nicole',
    lines=["Stare at the black dot on the apple. Don't blink.",
           "Twenty seconds. Keep your eyes locked on the dot.",
           "Your eyes are soaking up all this red.",
           "Almost done. Don't look away.",
           "Now look at the white. What colour is the apple now?",
           "Your eyes painted that apple. Blink. Now look again."],
    gaps=[0.15, 1.5, 2.5, 3.0, 2.2, 1.0],
    display=[(1, 'twenty', '20')],
    fade=0, bg=(0, 0, 0), tail=1.4, cache=30,
    plates=[dict(stages=ST, show=LOOP)],
    camera=[(0, 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1', text='STARE TEST #18', font='AlfaSlabOne-400', size=64, paper=(255, 255, 255),
                ink=(20, 20, 20), tape=False, x=340, y=140, rot=-2)],
    counter=dict(start=0.3, full='L4-0.2', until='L4', n=20, fmt='{n}s', x=880, y=150, rot=-3, size=110),
    stamps=[dict(at='L5:blink', text='THE APPLE WAS RED', size=56, color=(220, 0, 20), x=540, y=200, rot=-5)],
    caption=dict(y=0.9),
    music=dict(sections=[(0, 'L4', ['Emaj9', 'Bsus'], dict(bright=(0.15, 0.3), ticks=True)),
                         ('L4', 'END', ['Amaj7', 'Emaj9'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L4', 'chime', dict(f=880.0))]),
)
