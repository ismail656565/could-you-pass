"""Percept Lab #025 — Stare Test #12: the orange snowflake afterimage. An own, code-painted six-arm snowflake
silhouette in saturated orange on pure black pulses and turns slowly (16 cycled stages) while the viewer stares at the
white dot in its centre for ~20 s; then the screen cuts to pure white with the same dot. The cones that respond most to
the orange adapt, so a cool cyan-blue snowflake seems to float on the white: a negative afterimage (opponent-process;
Britannica 'Afterimage'). Never a photo. The loop ends exactly at line 4 (cues counted back from 'L4')."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
CX, CY = 720, 1330          # fixation dot, in the snowflake's centre
N = 16
S = 2


def flake_mask(phase, k):
    m = Image.new('L', (W * S, H * S), 0)
    d = ImageDraw.Draw(m)
    z = 0.88 * (1 + 0.03 * k)
    rot = 0.10 * math.sin(2 * math.pi * phase)          # slow back-and-forth turn

    def P(r, a):                                       # polar around the dot
        return ((CX + r * z * math.cos(a)) * S, (CY + r * z * math.sin(a)) * S)

    def bar(r0, r1, a, w):
        for t in np.linspace(0, 1, 120):
            x, y = P(r0 + (r1 - r0) * t, a)
            rr = w * S * z
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=255)
    for i in range(6):
        a = rot + i * math.pi / 3 - math.pi / 2
        bar(0, 620, a, 46)                                 # main arm
        for r0, ln in ((220, 210), (400, 170), (540, 100)):    # side branches (V shape)
            for sgn in (-1, 1):
                x0, y0 = CX + r0 * z * math.cos(a), CY + r0 * z * math.sin(a)
                b = a + sgn * math.pi / 3.2
                for t in np.linspace(0, 1, 80):
                    x = (x0 + ln * t * z * math.cos(b)) * S
                    y = (y0 + ln * t * z * math.sin(b)) * S
                    rr = 34 * S * z
                    d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=255)
        x, y = P(640, a); rr = 58 * S * z
        d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=255)       # round arm tip
    hx = [P(170, rot + i * math.pi / 3) for i in range(6)]
    d.polygon(hx, fill=255)                                          # solid hexagon heart
    return m.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.5))


def flake(phase):
    k = float(0.5 + 0.5 * np.sin(2 * np.pi * phase))
    mk = flake_mask(phase, k)
    m = np.asarray(mk).astype(np.float32)[..., None] / 255
    glow = np.asarray(mk.filter(ImageFilter.GaussianBlur(80 + 30 * k))).astype(np.float32)[..., None] / 255
    org = np.array([255, 120, 0], np.float32) * (0.92 + 0.08 * k)
    rgb = np.array([255, 90, 0], np.float32) * glow * (0.5 + 0.3 * k)
    rgb = rgb * (1 - m) + org * m
    im = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), 'RGB')
    d = ImageDraw.Draw(im)
    d.ellipse((CX - 24, CY - 24, CX + 24, CY + 24), fill=(10, 10, 10))
    d.ellipse((CX - 15, CY - 15, CX + 15, CY + 15), fill=(255, 255, 255))
    return im


def white():
    im = Image.new('RGB', (W, H), (250, 250, 250))
    ImageDraw.Draw(im).ellipse((CX - 15, CY - 15, CX + 15, CY + 15), fill=(10, 10, 10))
    return im


def paint(work):
    out = Path(work) / 'flake'; out.mkdir(parents=True, exist_ok=True)
    for i in range(N):
        flake(i / N).save(out / f'{i:02d}.png')
    white().save(out / 'white.png')


ST = [f'flake/{i:02d}.png' for i in range(N)] + ['flake/white.png']
LOOP = [(f'L4-{k / 8:.4f}', (-k) % N) for k in range(1, 8 * 22)] + [('L4', N)]

EPISODE = dict(
    chapter='The Orange Snowflake Afterimage',
    title="Stare at This Orange Snowflake for 20 Seconds. Then Look at the White ❄️ #shorts",
    description=("Stare Test #12. Keep your eyes on the dot in the middle of the orange snowflake for 20 seconds, "
                 "then look at the white screen: a cool blue snowflake seems to float there. It's a negative afterimage – "
                 "the cone cells that respond most to the orange adapt while you stare, so for a moment the white looks "
                 "tinted in the opposite colour (opponent-process theory). Blink and it fades.\n"
                 "Source: Britannica 'Afterimage'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['afterimage', 'optical illusion', 'stare test', 'snowflake illusion', 'brain test', 'stare at the dot',
          'negative afterimage', 'perception', 'winter illusion'],
    voice='af_nicole',
    lines=["Stare at the dot in the snowflake. Don't blink.",
           "Twenty seconds. Keep your eyes locked on the dot.",
           "Your eyes are soaking up all this orange.",
           "Almost done. Don't look away.",
           "Now look at the white. What colour is the snowflake now?",
           "Your eyes made that snow. Blink. Now look again."],
    gaps=[0.15, 1.5, 2.5, 3.0, 2.2, 1.0],
    display=[(1, 'twenty', '20')],
    fade=0, bg=(0, 0, 0), tail=1.4, cache=30,
    plates=[dict(stages=ST, show=LOOP)],
    camera=[(0, 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1', text='STARE TEST #12', font='AlfaSlabOne-400', size=84, paper=(255, 255, 255),
                ink=(20, 20, 20), tape=False, x=540, y=1560, rot=-2)],
    counter=dict(start=0.3, full='L4-0.2', until='L4', n=20, fmt='{n}s', x=540, y=200, rot=-3, size=120),
    stamps=[dict(at='L5:blink', text='THE SNOWFLAKE WAS ORANGE', size=56, color=(230, 110, 0), x=540, y=260, rot=-5)],
    caption=dict(y=0.86),
    music=dict(sections=[(0, 'L4', ['Emaj9', 'Bsus'], dict(bright=(0.15, 0.3), ticks=True)),
                         ('L4', 'END', ['Amaj7', 'Emaj9'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L4', 'chime', dict(f=880.0))]),
)
