"""Percept Lab #018 — Stare Test #7: the red heart afterimage. An own, code-painted glowing red heart on pure black
pulses gently (16 cycled stages) while the viewer stares at the white dot in its centre for ~20 s; then the screen
cuts to pure white with the same dot. Cone cells that adapted to the strong red respond less for a moment, so a
pale cyan-green heart seems to float on the white: a negative afterimage (opponent-process; Britannica 'Afterimage').
The pulse loop ends exactly at line 4 (show cues counted backwards from 'L4')."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
CX, CY, S = 720, 1180, 38          # heart centre / scale; the fixation dot sits at (CX, CY)
N = 16


def heart_pts(scale):
    pts = []
    for i in range(240):
        t = 2 * math.pi * i / 240
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((CX + x * scale, CY - (y + 2.5) * scale))
    return pts


def heart_mask(scale):
    m = Image.new('L', (W, H), 0)
    ImageDraw.Draw(m).polygon(heart_pts(scale), fill=255)
    return m.filter(ImageFilter.GaussianBlur(2))


def heart(phase):
    k = float(0.5 + 0.5 * np.sin(2 * np.pi * phase))   # 0..1 pulse
    sc = S * (1.0 + 0.035 * k)
    m = np.asarray(heart_mask(sc)).astype(np.float32)[..., None] / 255
    glow = np.asarray(heart_mask(sc).filter(ImageFilter.GaussianBlur(70 + 30 * k))).astype(np.float32)[..., None] / 255
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    shine = np.clip(1 - np.hypot(xx - (CX - 170), yy - (CY - 160)) / 420, 0, 1)[..., None]
    red = np.array([235, 18, 40], np.float32) * (0.9 + 0.1 * k) + np.array([20, 40, 40]) * shine ** 2
    rgb = np.array([255, 20, 45], np.float32) * glow * (0.55 + 0.3 * k)
    rgb = rgb * (1 - m) + np.clip(red, 0, 255) * m
    im = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), 'RGB')
    d = ImageDraw.Draw(im)
    d.ellipse((CX - 24, CY - 24, CX + 24, CY + 24), fill=(10, 10, 10))
    d.ellipse((CX - 15, CY - 15, CX + 15, CY + 15), fill=(255, 255, 255))
    return im


def white():
    im = Image.new('RGB', (W, H), (250, 250, 250))
    d = ImageDraw.Draw(im)
    d.ellipse((CX - 15, CY - 15, CX + 15, CY + 15), fill=(10, 10, 10))
    return im


def paint(work):
    out = Path(work) / 'heart'; out.mkdir(parents=True, exist_ok=True)
    for i in range(N):
        heart(i / N).save(out / f'{i:02d}.png')
    white().save(out / 'white.png')


ST = [f'heart/{i:02d}.png' for i in range(N)] + ['heart/white.png']
LOOP = [(f'L4-{k / 8:.4f}', (-k) % N) for k in range(1, 8 * 22)] + [('L4', N)]

EPISODE = dict(
    chapter='The Red Heart Afterimage',
    title="Stare at This Red Heart. Then Look at the White ❤️ #shorts",
    description=("Stare Test #7. Keep your eyes on the dot in the red heart for 20 seconds, then look at the white "
                 "screen: a pale cyan-green heart seems to float there. It's a negative afterimage – the cone cells "
                 "in your eyes that respond most to red adapt while you stare, so for a moment the white looks "
                 "tinted in the opposite colour (opponent-process theory). Blink and it fades.\n"
                 "Source: Britannica 'Afterimage'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['afterimage', 'optical illusion', 'stare test', 'red heart illusion', 'brain test', 'stare at the dot',
          'negative afterimage', 'perception'],
    voice='af_nicole',
    lines=["Stare at the dot in the heart. Don't blink.",
           "Twenty seconds. Keep your eyes right on the dot.",
           "Your eyes are getting tired of all this red.",
           "Almost there. Keep staring.",
           "Now look at the white. What colour is the heart now?",
           "Your eyes made that colour. Blink. Now look again."],
    gaps=[0.15, 1.5, 2.5, 3.0, 2.2, 1.0],
    display=[(1, 'twenty', '20')],
    fade=0, bg=(0, 0, 0), tail=1.4, cache=30,
    plates=[dict(stages=ST, show=LOOP)],
    camera=[(0, 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1', text='STARE TEST #7', font='AlfaSlabOne-400', size=84, paper=(255, 255, 255),
                ink=(20, 20, 20), tape=False, x=540, y=1600, rot=-2)],
    counter=dict(start=0.3, full='L4-0.2', until='L4', n=20, fmt='{n}s', x=540, y=200, rot=-3, size=120),
    stamps=[dict(at='L5:blink', text='IT WAS NEVER GREEN', size=64, color=(220, 30, 30), x=540, y=260, rot=-5)],
    caption=dict(y=0.86),
    music=dict(sections=[(0, 'L4', ['Am9', 'Esus'], dict(bright=(0.15, 0.3), ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L4', 'chime', dict(f=880.0))]),
)
