"""Percept Lab #014 — Stare Test #5: the spiral aftereffect. An own, code-painted neon spiral on pure black turns so
its arms crawl inward (16 cycled stages) while the viewer stares at the centre for ~20 s; then the screen cuts to
black with "LOOK AT YOUR HAND". Motion-sensitive neurons adapt to the inward motion, so a still hand seems to swell
or drift outward for a few seconds: the motion aftereffect / waterfall illusion, described by Robert Addams at the
Falls of Foyers (1834); the rotating-spiral version goes back to Joseph Plateau (1849)
(The Scientist 'Falling Water, Rising Rocks, 1834'; Illusions Index 'Waterfall Illusion')."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
CX, CY = 720, 1180
N = 16
ARMS, TWIST = 4, 5.0


class _Down(str):
    """Counter format that counts DOWN (the engine counts 1..n)."""
    def format(self, *a, **k):
        return f"{21 - k['n']}s"


def spiral(i):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dx, dy = xx - CX, yy - CY
    r = np.hypot(dx, dy) + 1.0
    th = np.arctan2(dy, dx)
    ph = -2 * np.pi * i / N                     # arms move inward
    v = np.sin(ARMS * th + TWIST * np.log(r) + ph)
    band = np.clip((v + 0.15) * 3.0, 0, 1)      # crisp stripes
    fade = np.clip((660 - r) / 60, 0, 1) * np.clip((r - 30) / 50, 0, 1)
    k = band * fade
    t = np.clip(r / 640, 0, 1)[..., None]
    col = np.array([40, 235, 255], np.float32) * (1 - t) + np.array([235, 255, 255], np.float32) * t
    rgb = col * k[..., None]
    glow = np.exp(-np.clip(r - 640, 0, None) / 90) * 0.35 * np.clip(r / 640, 0, 1)
    rgb += np.array([0, 160, 200], np.float32) * glow[..., None]
    im = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), 'RGB')
    im = Image.blend(im, im.filter(ImageFilter.GaussianBlur(6)), 0.25)
    d = ImageDraw.Draw(im)
    d.ellipse((CX - 26, CY - 26, CX + 26, CY + 26), fill=(255, 255, 255))
    d.ellipse((CX - 15, CY - 15, CX + 15, CY + 15), fill=(230, 30, 60))
    return im


def paint(work):
    out = Path(work) / 'spiral'; out.mkdir(parents=True, exist_ok=True)
    for i in range(N):
        spiral(i).save(out / f'{i:02d}.png')
    Image.new('RGB', (W, H), (0, 0, 0)).save(out / 'black.png')


ST = [f'spiral/{i:02d}.png' for i in range(N)] + ['spiral/black.png']
LOOP = [(f'L4-{k / 12:.4f}', (-k) % N) for k in range(1, 12 * 24)] + [('L4', N)]

EPISODE = dict(
    chapter='The Spiral Aftereffect',
    title="Stare at the Spiral for 20 Seconds. Then Look at Your Hand 🌀 #shorts",
    description=("Stare Test #5. Keep your eyes on the red dot in the middle of the turning spiral for 20 seconds, "
                 "then look at your hand: for a few seconds it seems to swell or crawl outward. This is the motion "
                 "aftereffect, also called the waterfall illusion. Robert Addams described it in 1834 after staring "
                 "at the Falls of Foyers in Scotland – afterwards the rocks seemed to drift upward. Motion-sensitive "
                 "neurons tuned to the direction you were watching get less responsive, so a still scene appears to "
                 "move the opposite way. The spinning-spiral version goes back to Joseph Plateau in 1849.\n"
                 "Sources: The Scientist 'Falling Water, Rising Rocks, 1834'; Illusions Index 'Waterfall Illusion'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['spiral illusion', 'motion aftereffect', 'waterfall illusion', 'stare test', 'optical illusion',
          'look at your hand', 'brain test', 'perception'],
    voice='af_nicole',
    lines=["Stare at the red dot. Don't look away.",
           "Twenty seconds. Keep your eyes right in the middle.",
           "Your brain is slowly getting used to the motion.",
           "Almost there. Keep staring.",
           "Now look at your hand. Is it growing?",
           "Your brain is still fighting the spin. Blink. Now look again."],
    gaps=[0.15, 1.5, 2.6, 3.2, 2.4, 1.2],
    display=[(1, 'twenty', '20')],
    fade=0, bg=(0, 0, 0), tail=1.6, cache=N + 1,
    plates=[dict(stages=ST, show=LOOP)],
    camera=[(0, 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1', text='STARE TEST #5', font='AlfaSlabOne-400', size=84, paper=(255, 255, 255),
                ink=(20, 20, 20), tape=False, x=540, y=1560, rot=-2),
           dict(at='L4', until='END', text='LOOK AT\nYOUR HAND', font='AlfaSlabOne-400', size=96,
                paper=(255, 255, 255), ink=(12, 12, 16), tape=False, x=540, y=820, rot=-2)],
    counter=dict(start=0.3, full='L4-0.2', until='L4', n=20, fmt=_Down('{n}s'), x=540, y=200, rot=-3, size=120),
    caption=dict(y=0.86),
    music=dict(sections=[(0, 'L4', ['Am9', 'Esus'], dict(bright=(0.15, 0.3), ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L4', 'chime', dict(f=880.0))]),
)
