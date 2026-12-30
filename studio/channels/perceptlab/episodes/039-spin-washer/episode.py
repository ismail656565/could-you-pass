"""Percept Lab #039 — Spin Test #9: the washing machine drum. An own, code-painted front-loader drum (a flat disc of six
alternating black/white segments with one sock shape in each white segment, a thick door ring and a small control panel
with two knobs above it) in orthographic projection, tilted. Orthographic + flat face + no shading: every frame fits a drum seen slightly from above
turning one way AND one seen slightly from below turning the other way (kinetic depth effect, Wallach & O'Connell 1953;
bistable perception). Six segments = 120-degree symmetry -> 40 stages over 120 degrees loop seamlessly at 20 fps
(3 degrees per frame, segments are 60 degrees wide, so no aliasing). Two voice lines, then a silent loop tail."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw

N = 40
ST = ['washer/%02d.png' % i for i in range(N)]
W, H, CX, CY = 1440, 2560, 720, 1220
R_, KY = 600, 0.42                       # drum radius, tilt
PANEL = 700                              # control panel centre y
BG, INK, WHITE = (240, 242, 246), (12, 12, 16), (255, 255, 255)


def paint(work):
    out = Path(work) / 'washer'; out.mkdir(parents=True, exist_ok=True)
    S = 2
    P = lambda x, y: (x * S, y * S)
    # sock in local (radial, tangential) coordinates, inside a white segment
    SOCK = [(0.30, -0.10), (0.62, -0.10), (0.62, 0.18), (0.80, 0.18), (0.80, -0.20), (0.30, -0.20)]
    for i in range(N):
        a0 = (2 * math.pi / 3) * i / N
        im = Image.new('RGB', (W * S, H * S), BG)
        d = ImageDraw.Draw(im)
        # control panel (static): rounded bar with two knobs, a thin stand-off line to the drum
        d.rounded_rectangle([P(CX - 560, PANEL - 110), P(CX + 560, PANEL + 110)], radius=60 * S, outline=INK, width=26 * S, fill=WHITE)
        for kx in (-330, 330):
            d.ellipse([P(CX + kx - 55, PANEL - 55), P(CX + kx + 55, PANEL + 55)], fill=INK)
        d.rounded_rectangle([P(CX - 150, PANEL - 40), P(CX + 150, PANEL + 40)], radius=20 * S, fill=INK)
        # drum face: six segments
        for k in range(6):
            ts = np.linspace(a0 + k * math.pi / 3, a0 + (k + 1) * math.pi / 3, 60)
            poly = [P(CX, CY)] + [P(CX + R_ * math.cos(t), CY + KY * R_ * math.sin(t)) for t in ts]
            d.polygon(poly, fill=INK if k % 2 == 0 else WHITE)
            if k % 2 == 1:
                ph = a0 + (k + 0.5) * math.pi / 3
                er, et = (math.cos(ph), math.sin(ph)), (-math.sin(ph), math.cos(ph))
                pts = []
                for r, t in SOCK:
                    u = R_ * (r * er[0] + t * et[0]); v = R_ * (r * er[1] + t * et[1])
                    pts.append(P(CX + u, CY + KY * v))
                d.polygon(pts, fill=INK)
        # door ring
        for w_, rr in ((44, R_ + 40), (24, R_ - 6)):
            rim = [P(CX + rr * math.cos(t), CY + KY * rr * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 300)]
            d.line(rim + [rim[0]], fill=INK, width=w_ * S, joint='curve')
        d.ellipse([P(CX - 46, CY - 46 * KY * 2), P(CX + 46, CY + 46 * KY * 2)], fill=INK)
        im.resize((W, H), Image.LANCZOS).save(out / ('%02d.png' % i))


FPS_SPIN = 20
EPISODE = dict(
    chapter='The Washing Machine',
    title="Can You Make the Washing Machine Spin Backwards? Spin Test #9 🌀 #shorts",
    description=("Spin Test #9. Which way is the washing machine drum turning? Now make it turn the other way – only "
                 "with your mind. The animation never changes: there is no perspective and no shading, so every frame "
                 "fits a drum seen from slightly above turning one way AND a drum seen from slightly below turning the "
                 "other way. Your brain has to pick one reading – and it can flip between them, which is called bistable "
                 "perception. Seeing 3D shape and rotation from a moving outline is the kinetic depth effect, "
                 "described by Hans Wallach and D. N. O'Connell in 1953.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['spin test', 'washing machine illusion', 'spinning illusion', 'which way is it spinning',
          'kinetic depth effect', 'bistable illusion', 'optical illusion', 'brain test', 'perception', 'mind trick'],
    voice='af_nicole',
    lines=["Make it spin the other way. Just with your mind.",
           "Watch the socks. Now flip it."],
    gaps=[0.15, 0.4],
    fade=0, cache=N + 1, bg=BG, tail=8,
    plates=[dict(stages=ST, show=[(i / FPS_SPIN, i % N) for i in range(FPS_SPIN * 30)])],
    camera=[(0, 720, 1290, 2440), ('END', 720, 1290, 2440)],
    cards=[dict(at=0, until='END', text='SPIN TEST #9', font='AlfaSlabOne-400', size=84,
                paper=(255, 214, 40), ink=(12, 12, 16), tape=False, x=540, y=270, rot=0),
           dict(at='L1.end+0.2', until='END', text='LEFT OR RIGHT?', font='AlfaSlabOne-400', size=66,
                paper=(14, 14, 18), ink=(255, 255, 255), tape=False, x=540, y=1640, rot=0)],
    caption=dict(y=0.84),
    music=dict(sections=[(0, 'L1.end', ['Am9', 'Esus'], dict(bright=(0.3, 0.45), ticks=True, pulse=True)),
                         ('L1.end', 'END', ['Fmaj7', 'Cmaj9', 'Am9', 'Esus'], dict(bright=(0.45, 0.5), pulse=True))]),
)
