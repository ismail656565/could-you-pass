"""Percept Lab #028 — Stare Test #14: the orange penguin afterimage. An own, code-painted chunky FILLED penguin
silhouette (saturated orange body, saturated yellow belly) fills most of the frame on pure black, pulsing slowly
(16 cycled stages) while the viewer stares at the white dot on the belly for ~20 s; then the screen cuts to white with
the same dot. The cones that respond most to orange/yellow adapt, so a bluish penguin seems to float on the white:
a negative afterimage (opponent-process; Britannica 'Afterimage'). Never a photo."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
N = 16
S = 2
CX, CY = 720, 1500          # fixation dot on the belly
ORANGE, YELLOW = (255, 110, 0), (255, 215, 0)


def shapes(d, z, k, layer):
    """layer 'body' -> orange silhouette parts, 'belly' -> yellow parts (coords in 1x space around CX, CY)."""
    def E(x0, y0, x1, y1):
        return tuple(v * S for v in (CX + (x0 - CX) * z, CY + (y0 - CY) * z, CX + (x1 - CX) * z, CY + (y1 - CY) * z))
    if layer == 'body':
        return [('e', E(330, 900, 1110, 2230)),        # body
                ('e', E(450, 420, 990, 1000)),         # head
                ('p', [(250, 1200), (380, 1080), (430, 1700), (300, 1820)]),   # left flipper
                ('p', [(1190, 1200), (1060, 1080), (1010, 1700), (1140, 1820)]),  # right flipper
                ('e', E(420, 2120, 680, 2290)),        # feet
                ('e', E(760, 2120, 1020, 2290))]
    return [('e', E(470, 1080, 970, 2150)),            # belly
            ('p', [(720, 730), (870, 790), (720, 850)])]  # beak (yellow, pointing right)


def penguin(phase):
    k = float(0.5 + 0.5 * np.sin(2 * np.pi * phase))
    z = 1 + 0.03 * k
    big = Image.new('RGB', (W * S, H * S), (0, 0, 0))
    mask = Image.new('L', (W * S, H * S), 0)
    d, dm = ImageDraw.Draw(big), ImageDraw.Draw(mask)
    for layer, col in (('body', ORANGE), ('belly', YELLOW)):
        for kind, g in shapes(d, z, k, layer):
            if kind == 'e':
                d.ellipse(g, fill=col); dm.ellipse(g, fill=255)
            else:
                pts = [((CX + (x - CX) * z) * S, (CY + (y - CY) * z) * S) for x, y in g]
                d.polygon(pts, fill=col); dm.polygon(pts, fill=255)
    im = big.resize((W, H), Image.LANCZOS)
    mk = mask.resize((W, H), Image.LANCZOS)
    glow = np.asarray(mk.filter(ImageFilter.GaussianBlur(80 + 30 * k))).astype(np.float32)[..., None] / 255
    m = np.asarray(mk).astype(np.float32)[..., None] / 255
    rgb = np.array([255, 120, 0], np.float32) * glow * (0.4 + 0.3 * k)
    rgb = rgb * (1 - m) + np.asarray(im).astype(np.float32) * m * (0.93 + 0.07 * k)
    out = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), 'RGB')
    dd = ImageDraw.Draw(out)
    ex, ey = CX + 80 * z, CY - 820 * z
    dd.ellipse((ex - 22, ey - 22, ex + 22, ey + 22), fill=(25, 12, 0))
    dd.ellipse((CX - 26, CY - 26, CX + 26, CY + 26), fill=(10, 10, 10))
    dd.ellipse((CX - 16, CY - 16, CX + 16, CY + 16), fill=(255, 255, 255))
    return out


def white():
    im = Image.new('RGB', (W, H), (250, 250, 250))
    ImageDraw.Draw(im).ellipse((CX - 16, CY - 16, CX + 16, CY + 16), fill=(10, 10, 10))
    return im


def paint(work):
    out = Path(work) / 'peng'; out.mkdir(parents=True, exist_ok=True)
    for i in range(N):
        penguin(i / N).save(out / f'{i:02d}.png')
    white().save(out / 'white.png')


ST = [f'peng/{i:02d}.png' for i in range(N)] + ['peng/white.png']

LOOP = [(f'L4-{k / 8:.4f}', (-k) % N) for k in range(1, 8 * 22)] + [('L4', N)]

EPISODE = dict(
    chapter='The Orange Penguin Afterimage',
    title="Stare at This Orange Penguin for 20 Seconds. Then Look at the White 🐧 #shorts",
    description=("Stare Test #14. Keep your eyes on the dot on the orange penguin's belly for 20 seconds, "
                 "then look at the white screen: a blue penguin seems to appear. It's a negative afterimage – "
                 "the cone cells that respond most to the orange and yellow adapt while you stare, so for a moment "
                 "the white looks tinted in the opposite colours (opponent-process theory). Blink and it fades.\n"
                 "Source: Britannica 'Afterimage'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['afterimage', 'optical illusion', 'stare test', 'penguin illusion', 'brain test', 'stare at the dot',
          'negative afterimage', 'perception', 'winter illusion'],
    voice='af_nicole',
    lines=["Stare at the dot on the penguin. Don't blink.",
           "Twenty seconds. Keep your eyes locked on the dot.",
           "Your eyes are soaking up all this orange.",
           "Almost done. Don't look away.",
           "Now look at the white. What colour is the penguin now?",
           "Your eyes painted that penguin. Blink. Now look again."],
    gaps=[0.15, 1.5, 2.5, 3.0, 2.2, 1.0],
    display=[(1, 'twenty', '20')],
    fade=0, bg=(0, 0, 0), tail=1.4, cache=30,
    plates=[dict(stages=ST, show=LOOP)],
    camera=[(0, 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1', text='STARE TEST #14', font='AlfaSlabOne-400', size=64, paper=(255, 255, 255),
                ink=(20, 20, 20), tape=False, x=340, y=140, rot=-2)],
    counter=dict(start=0.3, full='L4-0.2', until='L4', n=20, fmt='{n}s', x=880, y=150, rot=-3, size=110),
    stamps=[dict(at='L5:blink', text='THE PENGUIN WAS ORANGE', size=52, color=(255, 110, 0), x=540, y=200, rot=-5)],
    caption=dict(y=0.9),
    music=dict(sections=[(0, 'L4', ['Emaj9', 'Bsus'], dict(bright=(0.15, 0.3), ticks=True)),
                         ('L4', 'END', ['Amaj7', 'Emaj9'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L4', 'chime', dict(f=880.0))]),
)
