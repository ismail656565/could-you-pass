"""Percept Lab #023 — Stare Test #11 (seasonal): the green tree afterimage. An own, code-painted flat saturated green
fir-tree silhouette (three stacked triangles + trunk) with a saturated blue star on pure black pulses slowly (16 cycled
stages, the star twinkles) while the viewer stares at the white dot on the tree for ~20 s; then the screen cuts to pure
white with the same dot. The cones that respond most to the strong green and blue adapt, so a pink/magenta tree with a
yellowish star seems to stand on the white: a negative afterimage (opponent-process; Britannica 'Afterimage').
Never a photo. The loop ends exactly at line 4 (cues counted back from 'L4')."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
CX, CY = 720, 1430          # fixation dot, in the middle of the tree
N = 16
S = 2


def masks(phase, k):
    tree = Image.new('L', (W * S, H * S), 0); star = Image.new('L', (W * S, H * S), 0)
    dt, ds = ImageDraw.Draw(tree), ImageDraw.Draw(star)
    z = 1 + 0.03 * k

    def P(x, y):                                    # scale around the dot
        return ((CX + (x - CX) * z) * S, (CY + (y - CY) * z) * S)
    for top, bot, half in [(620, 1150, 330), (930, 1580, 470), (1250, 2040, 610)]:
        dt.polygon([P(720, top), P(720 - half, bot), P(720 + half, bot)], fill=255)
    dt.rectangle((*P(630, 2020), *P(810, 2250)), fill=255)                    # trunk
    r1 = 150 * (1 + 0.08 * math.sin(2 * math.pi * phase * 2))                 # twinkling star
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        r = r1 if i % 2 == 0 else r1 * 0.45
        pts.append(P(720 + r * math.cos(a), 520 + r * math.sin(a)))
    ds.polygon(pts, fill=255)
    f = lambda m: m.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.5))
    return f(tree), f(star)


def tree(phase):
    k = float(0.5 + 0.5 * np.sin(2 * np.pi * phase))
    mt, ms = masks(phase, k)
    a = np.asarray(mt).astype(np.float32)[..., None] / 255
    b = np.asarray(ms).astype(np.float32)[..., None] / 255
    gt = np.asarray(mt.filter(ImageFilter.GaussianBlur(80 + 30 * k))).astype(np.float32)[..., None] / 255
    gs = np.asarray(ms.filter(ImageFilter.GaussianBlur(70 + 30 * k))).astype(np.float32)[..., None] / 255
    grn = np.array([0, 230, 60], np.float32) * (0.92 + 0.08 * k)
    blu = np.array([20, 90, 255], np.float32) * (0.92 + 0.08 * k)
    rgb = np.array([0, 200, 50], np.float32) * gt * (0.45 + 0.3 * k) + np.array([20, 80, 255], np.float32) * gs * (0.6 + 0.3 * k)
    rgb = rgb * (1 - a) + grn * a
    rgb = rgb * (1 - b) + blu * b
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
    out = Path(work) / 'tree'; out.mkdir(parents=True, exist_ok=True)
    for i in range(N):
        tree(i / N).save(out / f'{i:02d}.png')
    white().save(out / 'white.png')


ST = [f'tree/{i:02d}.png' for i in range(N)] + ['tree/white.png']
LOOP = [(f'L4-{k / 8:.4f}', (-k) % N) for k in range(1, 8 * 22)] + [('L4', N)]

EPISODE = dict(
    chapter='The Green Tree Afterimage',
    title="Stare at This Green Tree for 20 Seconds. Then Look at the White 🎄 #shorts",
    description=("Stare Test #11. Keep your eyes on the dot on the green tree for 20 seconds, then look "
                 "at the white screen: a pink-magenta tree with a pale yellow star seems to stand there. It's a negative "
                 "afterimage – the cone cells that respond most to the green and blue adapt while you stare, so for a moment the white looks "
                 "tinted in the opposite colour (opponent-process theory). Blink and it fades.\n"
                 "Source: Britannica 'Afterimage'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['afterimage', 'optical illusion', 'stare test', 'christmas tree illusion', 'brain test', 'stare at the dot',
          'negative afterimage', 'perception'],
    voice='af_nicole',
    lines=["Stare at the dot on the tree. Don't blink.",
           "Twenty seconds. Keep your eyes locked on the dot.",
           "Your eyes are soaking up all this green.",
           "Almost done. Don't look away.",
           "Now look at the white. What colour is the tree now?",
           "Your eyes painted that tree. Blink. Now look again."],
    gaps=[0.15, 1.5, 2.5, 3.0, 2.2, 1.0],
    display=[(1, 'twenty', '20')],
    fade=0, bg=(0, 0, 0), tail=1.4, cache=30,
    plates=[dict(stages=ST, show=LOOP)],
    camera=[(0, 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1', text='STARE TEST #11', font='AlfaSlabOne-400', size=84, paper=(255, 255, 255),
                ink=(20, 20, 20), tape=False, x=540, y=1450, rot=-2)],
    counter=dict(start=0.3, full='L4-0.2', until='L4', n=20, fmt='{n}s', x=540, y=200, rot=-3, size=120),
    stamps=[dict(at='L5:blink', text='THE TREE WAS GREEN', size=60, color=(200, 130, 0), x=540, y=260, rot=-5)],
    caption=dict(y=0.86),
    music=dict(sections=[(0, 'L4', ['Emaj9', 'Bsus'], dict(bright=(0.15, 0.3), ticks=True)),
                         ('L4', 'END', ['Amaj7', 'Emaj9'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L4', 'chime', dict(f=880.0))]),
)
