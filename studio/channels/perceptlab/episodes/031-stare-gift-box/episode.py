"""Percept Lab #031 — Stare Test #16: the green gift box afterimage. An own, code-painted SOLID gift box
(saturated green box and lid, thick saturated magenta ribbon and bow, all filled shapes) fills most of the frame on
pure black, pulsing slowly (16 cycled stages) while the viewer stares at the white dot on the ribbon knot for ~20 s;
then the screen cuts to white with the same dot. The cones adapt to green and magenta, so a pinkish-red box with a
green ribbon seems to float on the white: a negative afterimage (opponent-process; Britannica 'Afterimage').
Never a photo. Seasonal: hold_until 2026-12-25."""
import math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
N = 16
S = 2
CX, CY = 720, 1500          # fixation dot on the ribbon knot (front face)
GREEN, DGREEN, MAGENTA = (0, 220, 60), (0, 170, 45), (240, 0, 200)


def box(phase):
    k = float(0.5 + 0.5 * np.sin(2 * np.pi * phase))
    z = 1 + 0.03 * k
    big = Image.new('RGB', (W * S, H * S), (0, 0, 0))
    mask = Image.new('L', (W * S, H * S), 0)
    d, dm = ImageDraw.Draw(big), ImageDraw.Draw(mask)

    def P(x, y):   # scale around the knot
        return ((CX + (x - CX) * z) * S, (CY + (y - CY) * z) * S)

    def rect(x0, y0, x1, y1, col, r=0):
        a, b = P(x0, y0), P(x1, y1)
        d.rounded_rectangle((a[0], a[1], b[0], b[1]), radius=r * S, fill=col)
        dm.rounded_rectangle((a[0], a[1], b[0], b[1]), radius=r * S, fill=255)

    def ell(x0, y0, x1, y1, col):
        a, b = P(x0, y0), P(x1, y1)
        d.ellipse((a[0], a[1], b[0], b[1]), fill=col); dm.ellipse((a[0], a[1], b[0], b[1]), fill=255)

    # bow loops behind the lid
    ell(330, 640, 720, 1000, MAGENTA)
    ell(720, 640, 1110, 1000, MAGENTA)
    rect(170, 1080, 1270, 2200, GREEN, 24)        # box body
    rect(110, 900, 1330, 1120, DGREEN, 24)        # lid
    rect(615, 900, 825, 2200, MAGENTA)            # vertical ribbon
    rect(170, 1395, 1270, 1605, MAGENTA)          # horizontal ribbon on the body
    ell(600, 820, 840, 1000, MAGENTA)             # bow centre on the lid
    ell(610, 1390, 830, 1610, MAGENTA)            # knot on the front face
    im = big.resize((W, H), Image.LANCZOS)
    mk = mask.resize((W, H), Image.LANCZOS)
    glow = np.asarray(mk.filter(ImageFilter.GaussianBlur(80 + 30 * k))).astype(np.float32)[..., None] / 255
    m = np.asarray(mk).astype(np.float32)[..., None] / 255
    rgb = np.array([40, 255, 110], np.float32) * glow * (0.4 + 0.3 * k)
    rgb = rgb * (1 - m) + np.asarray(im).astype(np.float32) * m * (0.93 + 0.07 * k)
    out = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), 'RGB')
    dd = ImageDraw.Draw(out)
    dd.ellipse((CX - 26, CY - 26, CX + 26, CY + 26), fill=(10, 10, 10))
    dd.ellipse((CX - 16, CY - 16, CX + 16, CY + 16), fill=(255, 255, 255))
    return out


def white():
    im = Image.new('RGB', (W, H), (250, 250, 250))
    ImageDraw.Draw(im).ellipse((CX - 16, CY - 16, CX + 16, CY + 16), fill=(10, 10, 10))
    return im


def paint(work):
    out = Path(work) / 'box'; out.mkdir(parents=True, exist_ok=True)
    for i in range(N):
        box(i / N).save(out / f'{i:02d}.png')
    white().save(out / 'white.png')


ST = [f'box/{i:02d}.png' for i in range(N)] + ['box/white.png']

LOOP = [(f'L4-{k / 8:.4f}', (-k) % N) for k in range(1, 8 * 22)] + [('L4', N)]

EPISODE = dict(
    chapter='The Green Gift Box Afterimage',
    title="Stare at This Green Gift Box for 20 Seconds. Then Look at the White 🎁 #shorts",
    description=("Stare Test #16. Keep your eyes on the white dot on the ribbon knot for 20 seconds, "
                 "then look at the white screen: a pinkish-red box with a green ribbon seems to appear. It's a negative "
                 "afterimage – the cone cells that respond most to the green and magenta adapt while you stare, so for "
                 "a moment the white looks tinted in the opposite colours (opponent-process theory). Blink and it fades.\n"
                 "Source: Britannica 'Afterimage'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['afterimage', 'optical illusion', 'stare test', 'gift box illusion', 'brain test', 'stare at the dot',
          'negative afterimage', 'perception', 'christmas illusion'],
    voice='af_nicole',
    lines=["Stare at the dot on the gift. Don't blink.",
           "Twenty seconds. Keep your eyes locked on the dot.",
           "Your eyes are soaking up all this green.",
           "Almost done. Don't look away.",
           "Now look at the white. What colour is the gift now?",
           "Your eyes wrapped a new present. Blink. Now look again."],
    gaps=[0.15, 1.5, 2.5, 3.0, 2.2, 1.0],
    display=[(1, 'twenty', '20')],
    fade=0, bg=(0, 0, 0), tail=1.4, cache=30,
    plates=[dict(stages=ST, show=LOOP)],
    camera=[(0, 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1', text='STARE TEST #16', font='AlfaSlabOne-400', size=64, paper=(255, 255, 255),
                ink=(20, 20, 20), tape=False, x=340, y=140, rot=-2)],
    counter=dict(start=0.3, full='L4-0.2', until='L4', n=20, fmt='{n}s', x=880, y=150, rot=-3, size=110),
    stamps=[dict(at='L5:blink', text='THE BOX WAS GREEN', size=52, color=(0, 200, 70), x=540, y=200, rot=-5)],
    caption=dict(y=0.9),
    music=dict(sections=[(0, 'L4', ['Emaj9', 'Bsus'], dict(bright=(0.15, 0.3), ticks=True)),
                         ('L4', 'END', ['Amaj7', 'Emaj9'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L4', 'chime', dict(f=880.0))]),
)
