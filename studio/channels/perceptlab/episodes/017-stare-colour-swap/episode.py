"""Percept Lab #017 — Stare Test #6: the colour swap. An own, code-painted square split into glowing red (left) and
cyan (right) halves pulses gently on pure black while the viewer stares at the dot in the middle for ~20 s; then the
screen cuts to a pale wall with an empty outlined square and the same dot. Cells tuned to red tire on the left, cells
tuned to cyan on the right, so the afterimage shows the complementary colours: cyan-ish left, reddish right – the
halves seem to swap (negative afterimage; UNSW Physics 'Complementary colours'; Wikipedia 'Afterimage').
The pulse loop ends exactly at line 4 (show cues counted backwards from 'L4')."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

W, H = 1440, 2560
CX, CY, S = 720, 1180, 520          # square centre / half size; fixation dot at (CX, CY)
N = 16
RED = np.array([255, 40, 40], np.float32)
CYAN = np.array([0, 230, 255], np.float32)


def square(phase):
    k = 0.5 + 0.5 * np.sin(2 * np.pi * phase)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dx = np.clip(np.abs(xx - CX) - S, 0, None); dy = np.clip(np.abs(yy - CY) - S, 0, None)
    d = np.hypot(dx, dy)
    inside = (d == 0)[..., None]
    left = (xx < CX)[..., None]
    col = np.where(left, RED, CYAN)
    t = (1 / (1 + np.exp(-(xx - CX) / 90)))[..., None]                       # soft blend for the glow only
    gcol = RED * (1 - t) + CYAN * t
    glow = np.exp(-d / (60 + 40 * k))[..., None] * (0.35 + 0.25 * k)
    rgb = gcol * glow
    rgb = np.where(inside, col * (0.88 + 0.12 * k), rgb)
    im = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), 'RGB')
    dr = ImageDraw.Draw(im)
    dr.ellipse((CX - 26, CY - 26, CX + 26, CY + 26), fill=(255, 255, 255))
    dr.ellipse((CX - 16, CY - 16, CX + 16, CY + 16), fill=(10, 10, 10))
    return im


def wall():
    rng = np.random.default_rng(17)
    base = np.array([236, 234, 228], np.float32)
    n = rng.normal(0, 3, (H // 4, W // 4, 1)).repeat(4, 0).repeat(4, 1)
    im = Image.fromarray(np.clip(base + n, 0, 255).astype(np.uint8), 'RGB')
    d = ImageDraw.Draw(im)
    d.rectangle((CX - S, CY - S, CX + S, CY + S), outline=(150, 150, 150), width=6)
    d.ellipse((CX - 16, CY - 16, CX + 16, CY + 16), fill=(10, 10, 10))
    return im


def paint(work):
    out = Path(work) / 'sq'; out.mkdir(parents=True, exist_ok=True)
    for i in range(N):
        square(i / N).save(out / f'{i:02d}.png')
    wall().save(out / 'wall.png')


ST = [f'sq/{i:02d}.png' for i in range(N)] + ['sq/wall.png']
LOOP = [(f'L4-{k / 8:.4f}', (-k) % N) for k in range(1, 8 * 22)] + [('L4', N)]

EPISODE = dict(
    chapter='The Colour Swap',
    title="Stare for 20 Seconds and the Colours Swap. Stare Test #6 🔴 #shorts",
    description=("Stare Test #6. Keep your eyes on the dot between the red and the cyan half for 20 seconds, then look "
                 "at the pale wall: the left side now looks bluish-green and the right side pinkish-red – the colours "
                 "seem to swap. It's a negative afterimage: staring tires the cells in your eyes that respond to each "
                 "colour, so on a pale surface you briefly see the complementary colour instead (red → cyan, "
                 "cyan → red). Blink and it fades.\n"
                 "Sources: UNSW Physics 'Complementary colours' (animations.physics.unsw.edu.au); Wikipedia 'Afterimage'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['afterimage', 'optical illusion', 'stare test', 'colour illusion', 'complementary colours', 'brain test',
          'stare at the dot', 'negative afterimage', 'perception'],
    voice='af_nicole',
    lines=["Stare at the dot between the colours. Don't blink.",
           "Twenty seconds. Keep your eyes right on the dot.",
           "Your eyes are getting tired of red and blue.",
           "Almost there. Keep staring.",
           "Now look at the wall. The colours swapped sides, right?",
           "Your eyes filled in the opposite colours. Blink. Now look again."],
    gaps=[0.15, 1.5, 2.5, 3.0, 2.2, 1.0],
    display=[(1, 'twenty', '20')],
    fade=0, bg=(0, 0, 0), tail=1.4, cache=30,
    plates=[dict(stages=ST, show=LOOP)],
    camera=[(0, 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1', text='STARE TEST #6', font='AlfaSlabOne-400', size=84, paper=(255, 255, 255),
                ink=(20, 20, 20), tape=False, x=540, y=1500, rot=-2)],
    counter=dict(start=0.3, full='L4-0.2', until='L4', n=20, fmt='{n}s', x=540, y=200, rot=-3, size=120),
    stamps=[dict(at='L5:blink', text='IT WAS NEVER THERE', size=64, color=(220, 30, 30), x=540, y=260, rot=-5)],
    caption=dict(y=0.86),
    music=dict(sections=[(0, 'L4', ['Am9', 'Esus'], dict(bright=(0.15, 0.3), ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L4', 'chime', dict(f=880.0))]),
)
