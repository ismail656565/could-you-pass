"""Percept Lab #034 — Spin Test #8: the spinning top. An own, code-painted toy top (a flat disc face of six alternating
black/white segments = three solid black stripes, a centre stem with a knob and an outline cone down to the tip) in
orthographic projection, tilted. Orthographic + flat face + no shading: every frame fits a top seen slightly from above
turning one way AND one seen slightly from below turning the other way (kinetic depth effect, Wallach & O'Connell 1953;
bistable perception). Six segments = 120-degree symmetry -> 40 stages over 120 degrees loop seamlessly at 20 fps
(3 degrees per frame, segments are 60 degrees wide, so no aliasing). Two voice lines, then a silent loop tail."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw

N = 40
ST = ['top/%02d.png' % i for i in range(N)]
W, H, CX, CY = 1440, 2560, 720, 1220
R_, KY = 600, 0.34                       # disc radius, tilt
TIP, STEM = 1960, 760                    # cone tip y, stem top y
BG, INK, WHITE = (240, 242, 246), (12, 12, 16), (255, 255, 255)


def paint(work):
    out = Path(work) / 'top'; out.mkdir(parents=True, exist_ok=True)
    S = 2
    P = lambda x, y: (x * S, y * S)
    for i in range(N):
        a0 = (2 * math.pi / 3) * i / N
        im = Image.new('RGB', (W * S, H * S), BG)
        d = ImageDraw.Draw(im)
        # cone outline (lines only, outside the disc)
        for sx in (-1, 1):
            d.line([P(CX + sx * R_, CY), P(CX, TIP)], fill=INK, width=30 * S)
        d.ellipse([P(CX - 22, TIP - 22), P(CX + 22, TIP + 22)], fill=INK)
        # disc face: six segments
        for k in range(6):
            ts = np.linspace(a0 + k * math.pi / 3, a0 + (k + 1) * math.pi / 3, 60)
            poly = [P(CX, CY)] + [P(CX + R_ * math.cos(t), CY + KY * R_ * math.sin(t)) for t in ts]
            d.polygon(poly, fill=INK if k % 2 == 0 else WHITE)
        rim = [P(CX + R_ * math.cos(t), CY + KY * R_ * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 300)]
        d.line(rim + [rim[0]], fill=INK, width=30 * S, joint='curve')
        # stem + knob
        d.line([P(CX, CY), P(CX, STEM)], fill=INK, width=60 * S)
        d.ellipse([P(CX - 62, STEM - 62), P(CX + 62, STEM + 62)], fill=INK)
        im.resize((W, H), Image.LANCZOS).save(out / ('%02d.png' % i))


FPS_SPIN = 20
EPISODE = dict(
    chapter='The Spinning Top',
    title="Can You Make the Spinning Top Spin Backwards? Spin Test #8 🌀 #shorts",
    description=("Spin Test #8. Which way is the spinning top turning? Now make it turn the other way – only with "
                 "your mind. The animation never changes: there is no perspective and no shading, so every frame fits "
                 "a top seen from slightly above turning one way AND a top seen from slightly below turning the other "
                 "way. Your brain has to pick one reading – and it can flip between them, which is called bistable "
                 "perception. Seeing 3D shape and rotation from a moving outline is the kinetic depth effect, "
                 "described by Hans Wallach and D. N. O'Connell in 1953.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['spin test', 'spinning top illusion', 'spinning illusion', 'which way is it spinning',
          'kinetic depth effect', 'bistable illusion', 'optical illusion', 'brain test', 'perception', 'mind trick'],
    voice='af_nicole',
    lines=["Make it spin the other way. Just with your mind.",
           "Look at the stripes. Now flip it."],
    gaps=[0.15, 0.4],
    fade=0, cache=N + 1, bg=BG, tail=8,
    plates=[dict(stages=ST, show=[(i / FPS_SPIN, i % N) for i in range(FPS_SPIN * 30)])],
    camera=[(0, 720, 1290, 2440), ('END', 720, 1290, 2440)],
    cards=[dict(at=0, until='END', text='SPIN TEST #8', font='AlfaSlabOne-400', size=84,
                paper=(255, 214, 40), ink=(12, 12, 16), tape=False, x=540, y=270, rot=0),
           dict(at='L1.end+0.2', until='END', text='LEFT OR RIGHT?', font='AlfaSlabOne-400', size=66,
                paper=(14, 14, 18), ink=(255, 255, 255), tape=False, x=540, y=1640, rot=0)],
    caption=dict(y=0.84),
    music=dict(sections=[(0, 'L1.end', ['Am9', 'Esus'], dict(bright=(0.3, 0.45), ticks=True, pulse=True)),
                         ('L1.end', 'END', ['Fmaj7', 'Cmaj9', 'Am9', 'Esus'], dict(bright=(0.45, 0.5), pulse=True))]),
)
