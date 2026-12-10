"""Percept Lab #019 — Stare Test #8: the yellow sun afterimage. An own, code-painted flat yellow sun (disc + rays) on
pure black pulses and turns slowly (16 cycled stages) while the viewer stares at the white dot in its centre for ~20 s;
then the screen cuts to pure white with the same dot. The cones that respond most to the strong yellow adapt, so a pale
blue-violet sun seems to float on the white: a negative afterimage (opponent-process; Britannica 'Afterimage').
Never a photo of the real sun. The loop ends exactly at line 4 (show cues counted backwards from 'L4')."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
CX, CY = 720, 1180          # sun centre = fixation dot
R = 330                     # disc radius
N = 16
RAYS = 12


def sun_mask(phase, k):
    m = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(m)
    r = R * (1 + 0.035 * k)
    d.ellipse((CX - r, CY - r, CX + r, CY + r), fill=255)
    rot = 2 * math.pi * phase / RAYS          # one ray-step per loop -> seamless slow turn
    for i in range(RAYS):
        a = rot + 2 * math.pi * i / RAYS
        r0, r1, hw = r + 50, r + 230 + 25 * k, 0.11
        pts = [(CX + r0 * math.cos(a - hw), CY + r0 * math.sin(a - hw)),
               (CX + r1 * math.cos(a), CY + r1 * math.sin(a)),
               (CX + r0 * math.cos(a + hw), CY + r0 * math.sin(a + hw))]
        d.polygon(pts, fill=255)
    return m.filter(ImageFilter.GaussianBlur(2))


def sun(phase):
    k = float(0.5 + 0.5 * np.sin(2 * np.pi * phase))
    mk = sun_mask(phase, k)
    m = np.asarray(mk).astype(np.float32)[..., None] / 255
    glow = np.asarray(mk.filter(ImageFilter.GaussianBlur(80 + 30 * k))).astype(np.float32)[..., None] / 255
    yel = np.array([255, 214, 10], np.float32) * (0.92 + 0.08 * k)
    rgb = np.array([255, 190, 0], np.float32) * glow * (0.5 + 0.3 * k)
    rgb = rgb * (1 - m) + yel * m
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
    out = Path(work) / 'sun'; out.mkdir(parents=True, exist_ok=True)
    for i in range(N):
        sun(i / N).save(out / f'{i:02d}.png')
    white().save(out / 'white.png')


ST = [f'sun/{i:02d}.png' for i in range(N)] + ['sun/white.png']
LOOP = [(f'L4-{k / 8:.4f}', (-k) % N) for k in range(1, 8 * 22)] + [('L4', N)]

EPISODE = dict(
    chapter='The Yellow Sun Afterimage',
    title="Stare at This Sun for 20 Seconds. Then Look at the White ☀️ #shorts",
    description=("Stare Test #8. Keep your eyes on the dot in the middle of the yellow sun for 20 seconds, then look "
                 "at the white screen: a pale blue-violet sun seems to float there. It's a negative afterimage – the "
                 "cone cells that respond most to the yellow adapt while you stare, so for a moment the white looks "
                 "tinted in the opposite colour (opponent-process theory). Blink and it fades.\n"
                 "This is a drawing on a screen. Never stare at the real sun – it can damage your eyes.\n"
                 "Source: Britannica 'Afterimage'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['afterimage', 'optical illusion', 'stare test', 'sun illusion', 'brain test', 'stare at the dot',
          'negative afterimage', 'perception'],
    voice='af_nicole',
    lines=["Stare at the dot in the sun. Don't blink.",
           "Twenty seconds. Keep your eyes right on the dot.",
           "Your eyes are getting tired of all this yellow.",
           "Almost there. Keep staring.",
           "Now look at the white. What colour is the sun now?",
           "Your eyes made that colour. Blink. Now look again."],
    gaps=[0.15, 1.5, 2.5, 3.0, 2.2, 1.0],
    display=[(1, 'twenty', '20')],
    fade=0, bg=(0, 0, 0), tail=1.4, cache=30,
    plates=[dict(stages=ST, show=LOOP)],
    camera=[(0, 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1', text='STARE TEST #8', font='AlfaSlabOne-400', size=84, paper=(255, 255, 255),
                ink=(20, 20, 20), tape=False, x=540, y=1450, rot=-2)],
    counter=dict(start=0.3, full='L4-0.2', until='L4', n=20, fmt='{n}s', x=540, y=200, rot=-3, size=120),
    stamps=[dict(at='L5:blink', text='IT WAS NEVER BLUE', size=64, color=(40, 60, 200), x=540, y=260, rot=-5)],
    caption=dict(y=0.86),
    music=dict(sections=[(0, 'L4', ['Dmaj9', 'Asus'], dict(bright=(0.15, 0.3), ticks=True)),
                         ('L4', 'END', ['Gmaj7', 'Dmaj9'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L4', 'chime', dict(f=880.0))]),
)
