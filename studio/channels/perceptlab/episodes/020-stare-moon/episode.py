"""Percept Lab #020 — Stare Test #9: the blue moon afterimage. An own, code-painted flat saturated-blue crescent on pure
black pulses and rocks slowly (16 cycled stages) while the viewer stares at the white dot on the crescent for ~20 s;
then the screen cuts to pure white with the same dot. The cones that respond most to the strong blue adapt, so a pale
yellow-orange crescent seems to float on the white: a negative afterimage (opponent-process; Britannica 'Afterimage').
Never a photo of the real moon. The loop ends exactly at line 4 (show cues counted backwards from 'L4')."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
CX, CY = 540, 1180          # fixation dot, on the thick part of the crescent
R = 520                     # moon disc radius
N = 16


def moon_mask(phase, k):
    m = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(m)
    r = R * (1 + 0.035 * k)
    dx, dy = CX + 0.62 * r, CY
    d.ellipse((dx - r, dy - r, dx + r, dy + r), fill=255)
    a = 0.18 * math.sin(2 * math.pi * phase)            # the shadow disc rocks gently -> the crescent "breathes"
    ox, oy = dx + 0.55 * r * math.cos(a), dy - 0.55 * r * math.sin(a) - 0.12 * r
    rc = 0.86 * r
    d.ellipse((ox - rc, oy - rc, ox + rc, oy + rc), fill=0)
    return m.filter(ImageFilter.GaussianBlur(2))


def moon(phase):
    k = float(0.5 + 0.5 * np.sin(2 * np.pi * phase))
    mk = moon_mask(phase, k)
    m = np.asarray(mk).astype(np.float32)[..., None] / 255
    glow = np.asarray(mk.filter(ImageFilter.GaussianBlur(80 + 30 * k))).astype(np.float32)[..., None] / 255
    blu = np.array([20, 90, 255], np.float32) * (0.92 + 0.08 * k)
    rgb = np.array([10, 70, 255], np.float32) * glow * (0.5 + 0.3 * k)
    rgb = rgb * (1 - m) + blu * m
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
    out = Path(work) / 'moon'; out.mkdir(parents=True, exist_ok=True)
    for i in range(N):
        moon(i / N).save(out / f'{i:02d}.png')
    white().save(out / 'white.png')


ST = [f'moon/{i:02d}.png' for i in range(N)] + ['moon/white.png']
LOOP = [(f'L4-{k / 8:.4f}', (-k) % N) for k in range(1, 8 * 22)] + [('L4', N)]

EPISODE = dict(
    chapter='The Blue Moon Afterimage',
    title="Stare at the Blue Moon for 20 Seconds. Then Look at the White 🌙 #shorts",
    description=("Stare Test #9. Keep your eyes on the dot on the blue moon for 20 seconds, then look "
                 "at the white screen: a pale yellow-orange moon seems to float there. It's a negative afterimage – the "
                 "cone cells that respond most to the blue adapt while you stare, so for a moment the white looks "
                 "tinted in the opposite colour (opponent-process theory). Blink and it fades.\n"
                 "Source: Britannica 'Afterimage'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['afterimage', 'optical illusion', 'stare test', 'moon illusion', 'brain test', 'stare at the dot',
          'negative afterimage', 'perception'],
    voice='af_nicole',
    lines=["Stare at the dot on the moon. Don't blink.",
           "Twenty seconds. Keep your eyes right on the dot.",
           "Your eyes are getting tired of all this blue.",
           "Almost there. Keep staring.",
           "Now look at the white. What colour is the moon now?",
           "Your eyes made that colour. Blink. Now look again."],
    gaps=[0.15, 1.5, 2.5, 3.0, 2.2, 1.0],
    display=[(1, 'twenty', '20')],
    fade=0, bg=(0, 0, 0), tail=1.4, cache=30,
    plates=[dict(stages=ST, show=LOOP)],
    camera=[(0, 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1', text='STARE TEST #9', font='AlfaSlabOne-400', size=84, paper=(255, 255, 255),
                ink=(20, 20, 20), tape=False, x=540, y=1450, rot=-2)],
    counter=dict(start=0.3, full='L4-0.2', until='L4', n=20, fmt='{n}s', x=540, y=200, rot=-3, size=120),
    stamps=[dict(at='L5:blink', text='IT WAS NEVER YELLOW', size=60, color=(200, 130, 0), x=540, y=260, rot=-5)],
    caption=dict(y=0.86),
    music=dict(sections=[(0, 'L4', ['Dmaj9', 'Asus'], dict(bright=(0.15, 0.3), ticks=True)),
                         ('L4', 'END', ['Gmaj7', 'Dmaj9'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L4', 'chime', dict(f=880.0))]),
)
