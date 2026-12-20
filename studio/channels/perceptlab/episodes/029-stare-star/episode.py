"""Percept Lab #029 — Stare Test #15: the purple star afterimage. An own, code-painted fat FILLED five-point star
(saturated purple with a magenta inner star) fills most of the frame on pure black, pulsing slowly (16 cycled stages)
while the viewer stares at the white dot in its centre for ~20 s; then the screen cuts to white with the same dot.
The cones that respond most to purple/magenta adapt, so a yellow-green star seems to float on the white:
a negative afterimage (opponent-process; Britannica 'Afterimage'). Never a photo. Seasonal: hold_until 2026-12-24."""
import math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
N = 16
S = 2
CX, CY = 720, 1330          # fixation dot in the star's centre
PURPLE, MAGENTA = (150, 0, 255), (235, 0, 210)


def star_pts(r_out, r_in, z):
    pts = []
    for i in range(10):
        r = (r_out if i % 2 == 0 else r_in) * z
        a = -math.pi / 2 + i * math.pi / 5
        pts.append(((CX + r * math.cos(a)) * S, (CY + 40 + r * math.sin(a)) * S))
    return pts


def star(phase):
    k = float(0.5 + 0.5 * np.sin(2 * np.pi * phase))
    z = 1 + 0.03 * k
    big = Image.new('RGB', (W * S, H * S), (0, 0, 0))
    mask = Image.new('L', (W * S, H * S), 0)
    d, dm = ImageDraw.Draw(big), ImageDraw.Draw(mask)
    outer = star_pts(700, 330, z)
    d.polygon(outer, fill=PURPLE); dm.polygon(outer, fill=255)
    d.polygon(star_pts(420, 200, z), fill=MAGENTA)
    im = big.resize((W, H), Image.LANCZOS)
    mk = mask.resize((W, H), Image.LANCZOS)
    glow = np.asarray(mk.filter(ImageFilter.GaussianBlur(80 + 30 * k))).astype(np.float32)[..., None] / 255
    m = np.asarray(mk).astype(np.float32)[..., None] / 255
    rgb = np.array([170, 40, 255], np.float32) * glow * (0.45 + 0.3 * k)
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
    out = Path(work) / 'star'; out.mkdir(parents=True, exist_ok=True)
    for i in range(N):
        star(i / N).save(out / f'{i:02d}.png')
    white().save(out / 'white.png')


ST = [f'star/{i:02d}.png' for i in range(N)] + ['star/white.png']

LOOP = [(f'L4-{k / 8:.4f}', (-k) % N) for k in range(1, 8 * 22)] + [('L4', N)]

EPISODE = dict(
    chapter='The Purple Star Afterimage',
    title="Stare at This Purple Star for 20 Seconds. Then Look at the White ⭐ #shorts",
    description=("Stare Test #15. Keep your eyes on the dot in the middle of the purple star for 20 seconds, "
                 "then look at the white screen: a yellow-green star seems to appear. It's a negative afterimage – "
                 "the cone cells that respond most to the purple and magenta adapt while you stare, so for a moment "
                 "the white looks tinted in the opposite colours (opponent-process theory). Blink and it fades.\n"
                 "Source: Britannica 'Afterimage'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['afterimage', 'optical illusion', 'stare test', 'star illusion', 'brain test', 'stare at the dot',
          'negative afterimage', 'perception', 'christmas illusion'],
    voice='af_nicole',
    lines=["Stare at the dot in the star. Don't blink.",
           "Twenty seconds. Keep your eyes locked on the dot.",
           "Your eyes are soaking up all this purple.",
           "Almost done. Don't look away.",
           "Now look at the white. What colour is the star now?",
           "Your eyes painted that star. Blink. Now look again."],
    gaps=[0.15, 1.5, 2.5, 3.0, 2.2, 1.0],
    display=[(1, 'twenty', '20')],
    fade=0, bg=(0, 0, 0), tail=1.4, cache=30,
    plates=[dict(stages=ST, show=LOOP)],
    camera=[(0, 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1', text='STARE TEST #15', font='AlfaSlabOne-400', size=64, paper=(255, 255, 255),
                ink=(20, 20, 20), tape=False, x=340, y=140, rot=-2)],
    counter=dict(start=0.3, full='L4-0.2', until='L4', n=20, fmt='{n}s', x=880, y=150, rot=-3, size=110),
    stamps=[dict(at='L5:blink', text='THE STAR WAS PURPLE', size=52, color=(170, 40, 255), x=540, y=200, rot=-5)],
    caption=dict(y=0.9),
    music=dict(sections=[(0, 'L4', ['Emaj9', 'Bsus'], dict(bright=(0.15, 0.3), ticks=True)),
                         ('L4', 'END', ['Amaj7', 'Emaj9'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L4', 'chime', dict(f=880.0))]),
)
