"""Percept Lab #022 — Stare Test #10: the blue cat afterimage. An own, code-painted flat saturated cyan-blue cat
silhouette (sitting, curled tail) on pure black pulses and sways its tail slowly (16 cycled stages) while the viewer
stares at the white dot on its chest for ~20 s; then the screen cuts to pure white with the same dot. The cones that
respond most to the strong blue adapt, so a warm yellow cat seems to sit on the white: a negative afterimage
(opponent-process; Britannica 'Afterimage'). Never a photo. The loop ends exactly at line 4 (cues counted back from 'L4')."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
CX, CY = 720, 1430          # fixation dot, on the cat's chest
N = 16
S = 2


def cat_mask(phase, k):
    m = Image.new('L', (W * S, H * S), 0)
    d = ImageDraw.Draw(m)
    z = 1 + 0.03 * k

    def P(x, y):                                    # scale around the dot
        return ((CX + (x - CX) * z) * S, (CY + (y - CY) * z) * S)

    def ell(x, y, rx, ry):
        (a, b), (c, e) = P(x - rx, y - ry), P(x + rx, y + ry)
        d.ellipse((a, b, c, e), fill=255)
    ell(700, 1640, 360, 480)                         # sitting body (pear)
    ell(700, 1330, 270, 300)                         # chest / shoulders
    ell(720, 900, 255, 225)                          # head
    d.polygon([P(500, 820), P(520, 560), P(660, 720)], fill=255)    # ears
    d.polygon([P(940, 820), P(920, 560), P(780, 720)], fill=255)
    ell(560, 2080, 150, 60); ell(840, 2080, 150, 60)                  # front paws
    # tail: thick arc from below the right hip curling up the right side; its tip sways with the phase
    sway = 0.12 * math.pi * math.sin(2 * math.pi * phase)
    for t in np.linspace(0, 1, 240):
        ang = -0.55 * math.pi + t * (math.pi + sway)
        x, y = P(1000 + 240 * math.cos(ang), 1900 - 240 * math.sin(ang))
        rr = (40 - 8 * t) * S * z
        d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=255)
    return m.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.5))


def cat(phase):
    k = float(0.5 + 0.5 * np.sin(2 * np.pi * phase))
    mk = cat_mask(phase, k)
    m = np.asarray(mk).astype(np.float32)[..., None] / 255
    glow = np.asarray(mk.filter(ImageFilter.GaussianBlur(80 + 30 * k))).astype(np.float32)[..., None] / 255
    blu = np.array([0, 140, 255], np.float32) * (0.92 + 0.08 * k)
    rgb = np.array([0, 110, 255], np.float32) * glow * (0.5 + 0.3 * k)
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
    out = Path(work) / 'cat'; out.mkdir(parents=True, exist_ok=True)
    for i in range(N):
        cat(i / N).save(out / f'{i:02d}.png')
    white().save(out / 'white.png')


ST = [f'cat/{i:02d}.png' for i in range(N)] + ['cat/white.png']
LOOP = [(f'L4-{k / 8:.4f}', (-k) % N) for k in range(1, 8 * 22)] + [('L4', N)]

EPISODE = dict(
    chapter='The Blue Cat Afterimage',
    title="Stare at This Blue Cat for 20 Seconds. Then Look at the White 🐈 #shorts",
    description=("Stare Test #10. Keep your eyes on the dot on the blue cat for 20 seconds, then look "
                 "at the white screen: a warm yellow cat seems to sit there. It's a negative afterimage – the "
                 "cone cells that respond most to the blue adapt while you stare, so for a moment the white looks "
                 "tinted in the opposite colour (opponent-process theory). Blink and it fades.\n"
                 "Source: Britannica 'Afterimage'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['afterimage', 'optical illusion', 'stare test', 'cat illusion', 'brain test', 'stare at the dot',
          'negative afterimage', 'perception'],
    voice='af_nicole',
    lines=["Stare at the dot on the cat. Don't blink.",
           "Twenty seconds. Keep your eyes locked on the dot.",
           "Your eyes are soaking up all this blue.",
           "Almost done. Don't look away.",
           "Now look at the white. What colour is the cat now?",
           "Your eyes painted that cat. Blink. Now look again."],
    gaps=[0.15, 1.5, 2.5, 3.0, 2.2, 1.0],
    display=[(1, 'twenty', '20')],
    fade=0, bg=(0, 0, 0), tail=1.4, cache=30,
    plates=[dict(stages=ST, show=LOOP)],
    camera=[(0, 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1', text='STARE TEST #10', font='AlfaSlabOne-400', size=84, paper=(255, 255, 255),
                ink=(20, 20, 20), tape=False, x=540, y=1450, rot=-2)],
    counter=dict(start=0.3, full='L4-0.2', until='L4', n=20, fmt='{n}s', x=540, y=200, rot=-3, size=120),
    stamps=[dict(at='L5:blink', text='THE CAT WAS BLUE', size=60, color=(200, 130, 0), x=540, y=260, rot=-5)],
    caption=dict(y=0.86),
    music=dict(sections=[(0, 'L4', ['Emaj9', 'Bsus'], dict(bright=(0.15, 0.3), ticks=True)),
                         ('L4', 'END', ['Amaj7', 'Emaj9'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L4', 'chime', dict(f=880.0))]),
)
