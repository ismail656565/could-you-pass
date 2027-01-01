"""Percept Lab #041 — Stare Test #22: the pink pig afterimage. An own, code-painted chunky SOLID cartoon pig seen front-on
(saturated pink head, ears, body and legs, lighter pink snout disc, no outlines, no black) fills most of the frame on pure
black, pulsing slowly (16 cycled stages) while the viewer stares at the cyan dot on its snout for ~20 s; then the screen cuts
to white with a small dot. The cones that respond most to the pink adapt, so a greenish pig seems to float on the white:
a negative afterimage (opponent-process; Britannica 'Afterimage'). Never a photo."""
import math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
N = 16
S = 2
CX, CY = 720, 1330          # fixation dot on the snout
PINK, LIGHT, DEEP = (255, 60, 170), (255, 150, 210), (225, 30, 140)
DOT = (0, 235, 255)


def pig(phase):
    k = float(0.5 + 0.5 * np.sin(2 * np.pi * phase))
    z = 1 + 0.03 * k
    big = Image.new('RGB', (W * S, H * S), (0, 0, 0))
    mask = Image.new('L', (W * S, H * S), 0)
    d, dm = ImageDraw.Draw(big), ImageDraw.Draw(mask)
    P = lambda x, y: ((CX + (x - CX) * z) * S, (1400 + (y - 1400) * z) * S)

    def E(cx, cy, rx, ry, col):
        x0, y0 = P(cx - rx, cy - ry); x1, y1 = P(cx + rx, cy + ry)
        d.ellipse((x0, y0, x1, y1), fill=col); dm.ellipse((x0, y0, x1, y1), fill=255)

    def T(pts, col):
        q = [P(x, y) for x, y in pts]
        d.polygon(q, fill=col); dm.polygon(q, fill=255)
    E(720, 1900, 470, 430, PINK)                    # body
    for x in (470, 970):
        E(x, 2270, 120, 150, PINK)                  # front legs
    for x in (560, 880):
        E(x, 2330, 105, 110, DEEP)                  # hooves (deeper pink, no black)
    T([(330, 900), (300, 520), (600, 780)], PINK)   # ears
    T([(1110, 900), (1140, 520), (840, 780)], PINK)
    T([(360, 850), (345, 620), (540, 790)], LIGHT)
    T([(1080, 850), (1095, 620), (900, 790)], LIGHT)
    E(720, 1150, 470, 420, PINK)                    # head
    E(520, 1020, 52, 52, LIGHT)                     # eye bumps
    E(920, 1020, 52, 52, LIGHT)
    E(720, 1330, 230, 165, LIGHT)                   # snout disc
    E(630, 1330, 42, 62, DEEP)                      # nostrils
    E(810, 1330, 42, 62, DEEP)
    E(440, 1260, 70, 45, (255, 105, 190))           # cheeks
    E(1000, 1260, 70, 45, (255, 105, 190))
    im = big.resize((W, H), Image.LANCZOS)
    mk = mask.resize((W, H), Image.LANCZOS)
    glow = np.asarray(mk.filter(ImageFilter.GaussianBlur(80 + 30 * k))).astype(np.float32)[..., None] / 255
    m = np.asarray(mk).astype(np.float32)[..., None] / 255
    rgb = np.array([255, 70, 180], np.float32) * glow * (0.45 + 0.3 * k)
    rgb = rgb * (1 - m) + np.asarray(im).astype(np.float32) * m * (0.93 + 0.07 * k)
    out = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), 'RGB')
    ImageDraw.Draw(out).ellipse((CX - 30, CY - 30, CX + 30, CY + 30), fill=DOT)
    return out


def white():
    im = Image.new('RGB', (W, H), (250, 250, 250))
    ImageDraw.Draw(im).ellipse((CX - 16, CY - 16, CX + 16, CY + 16), fill=(10, 10, 10))
    return im


def paint(work):
    out = Path(work) / 'pig'; out.mkdir(parents=True, exist_ok=True)
    for i in range(N):
        pig(i / N).save(out / f'{i:02d}.png')
    white().save(out / 'white.png')


ST = [f'pig/{i:02d}.png' for i in range(N)] + ['pig/white.png']

LOOP = [(f'L4-{k / 8:.4f}', (-k) % N) for k in range(1, 8 * 22)] + [('L4', N)]

EPISODE = dict(
    chapter='The Pink Pig Afterimage',
    title="Stare at This Pink Pig for 20 Seconds. Then Look at the White 🐷 #shorts",
    description=("Stare Test #22. Keep your eyes on the cyan dot on the pink pig's snout for 20 seconds, "
                 "then look at the white screen: a greenish pig seems to appear. It's a negative afterimage – "
                 "the cone cells that respond most to the pink adapt while you stare, so for a moment "
                 "the white looks tinted in the opposite colour (opponent-process theory). Blink and it fades.\n"
                 "Source: Britannica 'Afterimage'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['afterimage', 'optical illusion', 'stare test', 'pig illusion', 'brain test', 'stare at the dot',
          'negative afterimage', 'perception'],
    voice='af_nicole',
    lines=["Stare at the blue dot on the pig's nose. Don't blink.",
           "Twenty seconds. Keep your eyes locked on the dot.",
           "Your eyes are soaking up all this pink.",
           "Almost done. Don't look away.",
           "Now look at the white. What colour is the pig now?",
           "Your eyes painted that pig. Blink. Now look again."],
    gaps=[0.15, 1.5, 2.5, 3.0, 2.2, 1.0],
    display=[(1, 'twenty', '20')],
    fade=0, bg=(0, 0, 0), tail=1.4, cache=30,
    plates=[dict(stages=ST, show=LOOP)],
    camera=[(0, 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1', text='STARE TEST #22', font='AlfaSlabOne-400', size=64, paper=(255, 255, 255),
                ink=(20, 20, 20), tape=False, x=340, y=140, rot=-2)],
    counter=dict(start=0.3, full='L4-0.2', until='L4', n=20, fmt='{n}s', x=880, y=150, rot=-3, size=110),
    stamps=[dict(at='L5:blink', text='THE PIG WAS PINK', size=52, color=(230, 30, 140), x=540, y=200, rot=-5)],
    caption=dict(y=0.9),
    music=dict(sections=[(0, 'L4', ['Emaj9', 'Bsus'], dict(bright=(0.15, 0.3), ticks=True)),
                         ('L4', 'END', ['Amaj7', 'Emaj9'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L4', 'chime', dict(f=880.0))]),
)
