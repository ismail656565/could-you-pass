"""Percept Lab #040 — Stare Test #21: the blue whale afterimage. An own, code-painted chunky SOLID cartoon whale seen from
the side (saturated blue body, lighter blue belly, eye bump and spout, no outlines, no black) fills most of the frame on pure
black, pulsing slowly (16 cycled stages) while the viewer stares at the yellow dot on its side for ~20 s; then the screen cuts
to white with a small dot. The cones that respond most to blue adapt, so a yellow/orange whale seems to float on the white:
a negative afterimage (opponent-process; Britannica 'Afterimage'). Never a photo."""
import math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
N = 16
S = 2
CX, CY = 760, 1430          # fixation dot on the whale's side
BLUE, LIGHT = (0, 95, 255), (110, 175, 255)
DOT = (255, 225, 0)


def whale(phase):
    k = float(0.5 + 0.5 * np.sin(2 * np.pi * phase))
    z = 1 + 0.03 * k
    big = Image.new('RGB', (W * S, H * S), (0, 0, 0))
    mask = Image.new('L', (W * S, H * S), 0)
    d, dm = ImageDraw.Draw(big), ImageDraw.Draw(mask)

    def E(cx, cy, rx, ry, col, m=True):
        x0, y0 = (CX + (cx - CX) * z - rx * z) * S, (1400 + (cy - 1400) * z - ry * z) * S
        x1, y1 = (CX + (cx - CX) * z + rx * z) * S, (1400 + (cy - 1400) * z + ry * z) * S
        d.ellipse((x0, y0, x1, y1), fill=col)
        if m:
            dm.ellipse((x0, y0, x1, y1), fill=255)
    # tail stalk curling up on the right, then two big flukes
    for i in range(9):
        t = i / 8
        E(930 + 110 * t, 1380 - 560 * t, 230 - 110 * t, 230 - 110 * t, BLUE)
    E(880, 690, 220, 105, BLUE)
    E(1200, 690, 220, 105, BLUE)
    E(700, 1560, 620, 500, BLUE)                    # body
    E(820, 1980, 170, 90, BLUE)                     # side fin
    E(600, 1800, 470, 230, LIGHT)                   # belly
    E(360, 1380, 60, 60, LIGHT)                     # eye bump (no black)
    E(330, 1580, 190, 34, LIGHT)                    # smile band
    for (x, y, r) in [(520, 930, 55), (450, 830, 60), (590, 830, 60), (400, 730, 50), (640, 730, 50)]:
        E(x, y, r, r, LIGHT)                        # spout drops
    im = big.resize((W, H), Image.LANCZOS)
    mk = mask.resize((W, H), Image.LANCZOS)
    glow = np.asarray(mk.filter(ImageFilter.GaussianBlur(80 + 30 * k))).astype(np.float32)[..., None] / 255
    m = np.asarray(mk).astype(np.float32)[..., None] / 255
    rgb = np.array([40, 120, 255], np.float32) * glow * (0.45 + 0.3 * k)
    rgb = rgb * (1 - m) + np.asarray(im).astype(np.float32) * m * (0.93 + 0.07 * k)
    out = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), 'RGB')
    ImageDraw.Draw(out).ellipse((CX - 30, CY - 30, CX + 30, CY + 30), fill=DOT)
    return out


def white():
    im = Image.new('RGB', (W, H), (250, 250, 250))
    ImageDraw.Draw(im).ellipse((CX - 16, CY - 16, CX + 16, CY + 16), fill=(10, 10, 10))
    return im


def paint(work):
    out = Path(work) / 'whale'; out.mkdir(parents=True, exist_ok=True)
    for i in range(N):
        whale(i / N).save(out / f'{i:02d}.png')
    white().save(out / 'white.png')


ST = [f'whale/{i:02d}.png' for i in range(N)] + ['whale/white.png']

LOOP = [(f'L4-{k / 8:.4f}', (-k) % N) for k in range(1, 8 * 22)] + [('L4', N)]

EPISODE = dict(
    chapter='The Blue Whale Afterimage',
    title="Stare at This Blue Whale for 20 Seconds. Then Look at the White 🐋 #shorts",
    description=("Stare Test #21. Keep your eyes on the yellow dot on the blue whale's side for 20 seconds, "
                 "then look at the white screen: a yellow-orange whale seems to appear. It's a negative afterimage – "
                 "the cone cells that respond most to the blue adapt while you stare, so for a moment "
                 "the white looks tinted in the opposite colour (opponent-process theory). Blink and it fades.\n"
                 "Source: Britannica 'Afterimage'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['afterimage', 'optical illusion', 'stare test', 'whale illusion', 'brain test', 'stare at the dot',
          'negative afterimage', 'perception'],
    voice='af_nicole',
    lines=["Stare at the yellow dot on the whale. Don't blink.",
           "Twenty seconds. Keep your eyes locked on the dot.",
           "Your eyes are soaking up all this blue.",
           "Almost done. Don't look away.",
           "Now look at the white. What colour is the whale now?",
           "Your eyes painted that whale. Blink. Now look again."],
    gaps=[0.15, 1.5, 2.5, 3.0, 2.2, 1.0],
    display=[(1, 'twenty', '20')],
    fade=0, bg=(0, 0, 0), tail=1.4, cache=30,
    plates=[dict(stages=ST, show=LOOP)],
    camera=[(0, 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1', text='STARE TEST #21', font='AlfaSlabOne-400', size=64, paper=(255, 255, 255),
                ink=(20, 20, 20), tape=False, x=340, y=140, rot=-2)],
    counter=dict(start=0.3, full='L4-0.2', until='L4', n=20, fmt='{n}s', x=880, y=150, rot=-3, size=110),
    stamps=[dict(at='L5:blink', text='THE WHALE WAS BLUE', size=52, color=(0, 90, 230), x=540, y=200, rot=-5)],
    caption=dict(y=0.9),
    music=dict(sections=[(0, 'L4', ['Emaj9', 'Bsus'], dict(bright=(0.15, 0.3), ticks=True)),
                         ('L4', 'END', ['Amaj7', 'Emaj9'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L4', 'chime', dict(f=880.0))]),
)
