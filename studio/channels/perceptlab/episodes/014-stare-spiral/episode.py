"""Percept Lab #014 — Stare Test #5: the spiral aftereffect. An own, code-painted neon cyan/white two-arm spiral on
pure black rotates from frame 0 so its bands seem to stream inward towards the centre dot (24 stages over a half
turn, cycled at 20 fps). After ~20 s the screen cuts to black and the viewer looks at their hand: motion-sensitive
neurons adapted to the inward stream, so still things seem to swell outwards for a few seconds — the motion
aftereffect, first described as the 'waterfall illusion' by Robert Addams in 1834 (Falls of Foyers).
Sources: Wikipedia 'Motion aftereffect'; The Scientist 'Falling Water, Rising Rocks, 1834'; Britannica story."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

W, H = 1440, 2560
CX, CY, RMAX = 720, 1180, 700
N = 24
ARMS = 2
FPS = 20


def spiral(phase):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dx, dy = xx - CX, yy - CY
    r = np.hypot(dx, dy)
    th = np.arctan2(dy, dx)
    # bands: advancing the phase makes the bands travel radially inward
    v = np.sin(ARMS * th + r / 38.0 + 2 * np.pi * phase)
    band = np.clip((v - 0.15) * 3.0, 0, 1)
    edge = np.clip((RMAX - r) / 40.0, 0, 1)
    glow = np.exp(-np.clip(r - RMAX, 0, None) / 60.0) * 0.25
    t = np.clip(r / RMAX, 0, 1)[..., None]
    col = np.array([255, 255, 255], np.float32) * (1 - t) + np.array([30, 220, 255], np.float32) * t
    rgb = col * (band * edge)[..., None] + np.array([20, 160, 220], np.float32) * (glow * (1 - edge))[..., None]
    im = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), 'RGB')
    d = ImageDraw.Draw(im)
    d.ellipse((CX - 34, CY - 34, CX + 34, CY + 34), fill=(0, 0, 0))
    d.ellipse((CX - 20, CY - 20, CX + 20, CY + 20), fill=(255, 40, 60))
    return im


def paint(work):
    out = Path(work) / 'spiral'; out.mkdir(parents=True, exist_ok=True)
    for i in range(N):
        spiral(i / N).save(out / f'{i:02d}.png')
    Image.new('RGB', (W, H), (0, 0, 0)).save(out / 'black.png')


ST = [f'spiral/{i:02d}.png' for i in range(N)] + ['spiral/black.png']
LOOP = [(f'L4-{k / FPS:.3f}', (-k) % N) for k in range(1, FPS * 24)] + [('L4', N)]

EPISODE = dict(
    chapter='The Spiral Aftereffect',
    title="Stare at the Spiral for 20 Seconds. Then Look at Your Hand 🌀 #shorts",
    description=("Stare Test #5. Keep your eyes on the red dot while the spiral streams inward for 20 seconds, then "
                 "look at your hand: for a few seconds it seems to swell and move. It's the motion aftereffect – the "
                 "motion-sensitive cells in your visual system adapt to the constant inward flow, so when you look at "
                 "something still, the balance tips the other way and it seems to drift outward. Robert Addams "
                 "described it in 1834 after staring at the Falls of Foyers in Scotland: the rocks beside the "
                 "waterfall seemed to move upward – that's why it's also called the waterfall illusion.\n"
                 "Sources: Wikipedia 'Motion aftereffect'; The Scientist 'Falling Water, Rising Rocks, 1834'; "
                 "Britannica 'Waterfall illusion'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['spiral illusion', 'stare test', 'motion aftereffect', 'waterfall illusion', 'look at your hand',
          'optical illusion', 'brain test', 'stare at the dot', 'perception', 'trippy illusion'],
    voice='af_nicole',
    lines=["Stare at the red dot. Don't look away.",
           "Twenty seconds. Keep your eyes right on the dot.",
           "Your brain is getting used to this motion.",
           "Almost there. Keep staring.",
           "Now look at your hand. Is it moving?",
           "Your brain is still fighting the spin. Blink. Now look again."],
    gaps=[0.15, 1.5, 2.5, 3.0, 2.2, 1.6],
    display=[(1, 'twenty', '20')],
    fade=0, bg=(0, 0, 0), tail=1.4, cache=N + 2,
    plates=[dict(stages=ST, show=LOOP)],
    camera=[(0, 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1', text='STARE TEST #5', font='AlfaSlabOne-400', size=84, paper=(255, 255, 255),
                ink=(20, 20, 20), tape=False, x=540, y=1560, rot=-2),
           dict(at='L4', until='END', text='LOOK AT\nYOUR HAND', font='AlfaSlabOne-400', size=96,
                paper=(30, 220, 255), ink=(10, 10, 14), tape=False, x=540, y=820, rot=-2)],
    counter=dict(start=0.3, full='L4-0.2', until='L4', n=20, fmt='{n}s', x=540, y=200, rot=-3, size=120),
    caption=dict(y=0.86),
    music=dict(sections=[(0, 'L4', ['Am9', 'Esus'], dict(bright=(0.15, 0.3), ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L4', 'chime', dict(f=880.0))]),
)
