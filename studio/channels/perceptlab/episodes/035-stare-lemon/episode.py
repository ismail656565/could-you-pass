"""Percept Lab #035 — Stare Test #17: the yellow lemon afterimage. An own, code-painted fat FILLED lemon
(saturated yellow, one small solid green leaf) fills most of the frame on pure black, pulsing slowly (16 cycled stages)
while the viewer stares at the red dot in its centre for ~20 s; then the screen cuts to white with the same dot.
The cones that respond most to yellow adapt, so a blue-violet lemon seems to float on the white:
a negative afterimage (opponent-process; Britannica 'Afterimage'). Never a photo."""
import math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
N = 16
S = 2
CX, CY = 720, 1330          # fixation dot in the lemon's centre
YELLOW, LIGHT, GREEN = (255, 222, 0), (255, 240, 90), (40, 190, 40)


def lemon_pts(z, rx=490, ry=420, tip=100):
    """Lemon outline: a fat ellipse with a small pointed nub on both ends (slightly tilted)."""
    pts = []
    rot = math.radians(-14)
    for i in range(360):
        a = 2 * math.pi * i / 360
        x, y = rx * math.cos(a), ry * math.sin(a)
        c = abs(math.cos(a))
        x += math.copysign(tip * c ** 12, math.cos(a))
        y *= 1 - 0.25 * c ** 10
        x, y = x * z, y * z
        X = x * math.cos(rot) - y * math.sin(rot)
        Y = x * math.sin(rot) + y * math.cos(rot)
        pts.append(((CX + X) * S, (CY + Y) * S))
    return pts


def leaf_pts(z):
    """Small solid leaf on the upper right nub."""
    bx, by = CX + 500 * z, CY - 170 * z
    dx, dy = -90, -260
    nx, ny = 0.94, -0.33
    pts = []
    for i in range(60):
        t = i / 59
        w = 75 * math.sin(math.pi * t)
        pts.append((bx + (dx * t + nx * w) * z, by + (dy * t + ny * w) * z))
    for i in range(60):
        t = 1 - i / 59
        w = 65 * math.sin(math.pi * t)
        pts.append((bx + (dx * t - nx * w) * z, by + (dy * t - ny * w) * z))
    return [(x * S, y * S) for x, y in pts]


def star(phase):
    k = float(0.5 + 0.5 * np.sin(2 * np.pi * phase))
    z = 1 + 0.03 * k
    big = Image.new('RGB', (W * S, H * S), (0, 0, 0))
    mask = Image.new('L', (W * S, H * S), 0)
    d, dm = ImageDraw.Draw(big), ImageDraw.Draw(mask)
    outer = lemon_pts(z)
    d.polygon(outer, fill=YELLOW); dm.polygon(outer, fill=255)
    d.ellipse(((CX - 300 * z) * S, (CY - 250 * z) * S, (CX - 110 * z) * S, (CY - 165 * z) * S), fill=LIGHT)
    lf = leaf_pts(z)
    d.polygon(lf, fill=GREEN); dm.polygon(lf, fill=255)
    im = big.resize((W, H), Image.LANCZOS)
    mk = mask.resize((W, H), Image.LANCZOS)
    glow = np.asarray(mk.filter(ImageFilter.GaussianBlur(80 + 30 * k))).astype(np.float32)[..., None] / 255
    m = np.asarray(mk).astype(np.float32)[..., None] / 255
    rgb = np.array([255, 210, 0], np.float32) * glow * (0.45 + 0.3 * k)
    rgb = rgb * (1 - m) + np.asarray(im).astype(np.float32) * m * (0.93 + 0.07 * k)
    out = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), 'RGB')
    dd = ImageDraw.Draw(out)
    dd.ellipse((CX - 26, CY - 26, CX + 26, CY + 26), fill=(10, 10, 10))
    dd.ellipse((CX - 18, CY - 18, CX + 18, CY + 18), fill=(235, 0, 0))
    return out


def white():
    im = Image.new('RGB', (W, H), (250, 250, 250))
    ImageDraw.Draw(im).ellipse((CX - 16, CY - 16, CX + 16, CY + 16), fill=(235, 0, 0))
    return im


def paint(work):
    out = Path(work) / 'star'; out.mkdir(parents=True, exist_ok=True)
    for i in range(N):
        star(i / N).save(out / f'{i:02d}.png')
    white().save(out / 'white.png')


ST = [f'star/{i:02d}.png' for i in range(N)] + ['star/white.png']

LOOP = [(f'L4-{k / 8:.4f}', (-k) % N) for k in range(1, 8 * 22)] + [('L4', N)]

EPISODE = dict(
    chapter='The Yellow Lemon Afterimage',
    title="Stare at This Yellow Lemon for 20 Seconds. Then Look at the White 🍋 #shorts",
    description=("Stare Test #17. Keep your eyes on the red dot in the middle of the yellow lemon for 20 seconds, "
                 "then look at the white screen: a blue-violet lemon seems to appear. It's a negative afterimage – "
                 "the cone cells that respond most to the yellow adapt while you stare, so for a moment "
                 "the white looks tinted in the opposite colour (opponent-process theory). Blink and it fades.\n"
                 "Source: Britannica 'Afterimage'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['afterimage', 'optical illusion', 'stare test', 'lemon illusion', 'brain test', 'stare at the dot',
          'negative afterimage', 'perception', 'colour illusion'],
    voice='af_nicole',
    lines=["Stare at the red dot on the lemon. Don't blink.",
           "Twenty seconds. Keep your eyes locked on the dot.",
           "Your eyes are soaking up all this yellow.",
           "Almost done. Don't look away.",
           "Now look at the white. What colour is the lemon now?",
           "Your eyes painted that lemon. Blink. Now look again."],
    gaps=[0.15, 1.5, 2.5, 3.0, 2.2, 1.0],
    display=[(1, 'twenty', '20')],
    fade=0, bg=(0, 0, 0), tail=1.4, cache=30,
    plates=[dict(stages=ST, show=LOOP)],
    camera=[(0, 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1', text='STARE TEST #17', font='AlfaSlabOne-400', size=64, paper=(255, 255, 255),
                ink=(20, 20, 20), tape=False, x=340, y=140, rot=-2)],
    counter=dict(start=0.3, full='L4-0.2', until='L4', n=20, fmt='{n}s', x=880, y=150, rot=-3, size=110),
    stamps=[dict(at='L5:blink', text='THE LEMON WAS YELLOW', size=52, color=(200, 160, 0), x=540, y=200, rot=-5)],
    caption=dict(y=0.9),
    music=dict(sections=[(0, 'L4', ['Emaj9', 'Bsus'], dict(bright=(0.15, 0.3), ticks=True)),
                         ('L4', 'END', ['Amaj7', 'Emaj9'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L4', 'chime', dict(f=880.0))]),
)
