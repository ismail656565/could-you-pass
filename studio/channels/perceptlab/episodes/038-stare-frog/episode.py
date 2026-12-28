"""Percept Lab #038 — Stare Test #19: the green frog afterimage. An own, code-painted chunky SOLID frog sitting front-on
(saturated green body, lighter green belly and eye bumps, no outlines, no black) fills most of the frame on pure black,
pulsing slowly (16 cycled stages) while the viewer stares at the magenta dot on its belly for ~20 s; then the screen cuts
to white with a small dot. The cones that respond most to green adapt, so a pink/magenta frog seems to float on the white:
a negative afterimage (opponent-process; Britannica 'Afterimage'). Never a photo."""
import math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
N = 16
S = 2
CX, CY = 720, 1500          # fixation dot on the frog's belly
GREEN, LIGHT = (0, 205, 60), (110, 245, 120)
DOT = (255, 0, 200)


def frog(phase):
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
    for s in (-1, 1):
        E(CX + s * 470, 1760, 250, 300, GREEN)      # back legs
        E(CX + s * 560, 2020, 170, 75, GREEN)       # back feet
    E(CX, 1560, 470, 520, GREEN)                    # body
    E(CX, 940, 560, 330, GREEN)                     # head
    for s in (-1, 1):
        E(CX + s * 330, 700, 175, 175, GREEN)       # eye mounts
        E(CX + s * 330, 690, 110, 110, LIGHT)       # eye bumps (no black)
        E(CX + s * 250, 1990, 110, 150, GREEN)      # front legs
        E(CX + s * 290, 2110, 140, 60, LIGHT)       # front toes
    E(CX, 1620, 330, 380, LIGHT)                    # belly
    E(CX, 1040, 300, 60, LIGHT)                     # wide smile band
    im = big.resize((W, H), Image.LANCZOS)
    mk = mask.resize((W, H), Image.LANCZOS)
    glow = np.asarray(mk.filter(ImageFilter.GaussianBlur(80 + 30 * k))).astype(np.float32)[..., None] / 255
    m = np.asarray(mk).astype(np.float32)[..., None] / 255
    rgb = np.array([40, 230, 90], np.float32) * glow * (0.45 + 0.3 * k)
    rgb = rgb * (1 - m) + np.asarray(im).astype(np.float32) * m * (0.93 + 0.07 * k)
    out = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), 'RGB')
    ImageDraw.Draw(out).ellipse((CX - 30, CY - 30, CX + 30, CY + 30), fill=DOT)
    return out


def white():
    im = Image.new('RGB', (W, H), (250, 250, 250))
    ImageDraw.Draw(im).ellipse((CX - 16, CY - 16, CX + 16, CY + 16), fill=(10, 10, 10))
    return im


def paint(work):
    out = Path(work) / 'frog'; out.mkdir(parents=True, exist_ok=True)
    for i in range(N):
        frog(i / N).save(out / f'{i:02d}.png')
    white().save(out / 'white.png')


ST = [f'frog/{i:02d}.png' for i in range(N)] + ['frog/white.png']

LOOP = [(f'L4-{k / 8:.4f}', (-k) % N) for k in range(1, 8 * 22)] + [('L4', N)]

EPISODE = dict(
    chapter='The Green Frog Afterimage',
    title="Stare at This Green Frog for 20 Seconds. Then Look at the White 🐸 #shorts",
    description=("Stare Test #19. Keep your eyes on the pink dot on the green frog's belly for 20 seconds, "
                 "then look at the white screen: a pink-magenta frog seems to appear. It's a negative afterimage – "
                 "the cone cells that respond most to the green adapt while you stare, so for a moment "
                 "the white looks tinted in the opposite colour (opponent-process theory). Blink and it fades.\n"
                 "Source: Britannica 'Afterimage'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['afterimage', 'optical illusion', 'stare test', 'frog illusion', 'brain test', 'stare at the dot',
          'negative afterimage', 'perception'],
    voice='af_nicole',
    lines=["Stare at the pink dot on the frog. Don't blink.",
           "Twenty seconds. Keep your eyes locked on the dot.",
           "Your eyes are soaking up all this green.",
           "Almost done. Don't look away.",
           "Now look at the white. What colour is the frog now?",
           "Your eyes painted that frog. Blink. Now look again."],
    gaps=[0.15, 1.5, 2.5, 3.0, 2.2, 1.0],
    display=[(1, 'twenty', '20')],
    fade=0, bg=(0, 0, 0), tail=1.4, cache=30,
    plates=[dict(stages=ST, show=LOOP)],
    camera=[(0, 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1', text='STARE TEST #19', font='AlfaSlabOne-400', size=64, paper=(255, 255, 255),
                ink=(20, 20, 20), tape=False, x=340, y=140, rot=-2)],
    counter=dict(start=0.3, full='L4-0.2', until='L4', n=20, fmt='{n}s', x=880, y=150, rot=-3, size=110),
    stamps=[dict(at='L5:blink', text='THE FROG WAS GREEN', size=52, color=(0, 170, 60), x=540, y=200, rot=-5)],
    caption=dict(y=0.9),
    music=dict(sections=[(0, 'L4', ['Emaj9', 'Bsus'], dict(bright=(0.15, 0.3), ticks=True)),
                         ('L4', 'END', ['Amaj7', 'Emaj9'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L4', 'chime', dict(f=880.0))]),
)
