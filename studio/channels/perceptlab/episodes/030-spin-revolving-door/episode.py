"""Percept Lab #030 — Spin Test #7: the revolving door. An own, code-painted four-wing revolving door (centre post, four
framed glass wings, round top and bottom rings, housing posts) in orthographic projection, tilted slightly. NOT top-down
(as first planned): a flat cross turning in the picture plane has only one direction, so the test would not work. Here
the same images fit a door seen slightly from above turning one way AND a door seen slightly from below turning the
other way (kinetic depth effect, Wallach & O'Connell 1953; bistable perception). All wings carry the same ink and the
same transparent tint (order does not matter) and the rings are open outlines, so there is no depth cue. Four wings =
90-degree symmetry -> 40 stages over 90 degrees loop seamlessly at 20 fps. Two voice lines, then a silent loop tail."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw

N = 40
ST = ['door/%02d.png' % i for i in range(N)]
W, H, CX = 1440, 2560, 720
R_, TOP, BOT, KY = 560, 800, 1890, 0.2     # wing radius, wing top and bottom, tilt
BG, INK = (240, 242, 246), (12, 12, 16)
TINT = np.array((0.66, 0.86, 0.97), np.float32)     # each glass wing multiplies the light (commutative = no depth order)


def paint(work):
    out = Path(work) / 'door'; out.mkdir(parents=True, exist_ok=True)
    S = 2
    ell = [(CX + (R_ + 46) * math.cos(t), KY * (R_ + 46) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 300)]
    for i in range(N):
        a0 = (math.pi / 2) * (i + 0.5) / N
        ends = [(CX + R_ * math.cos(a0 + k * math.pi / 2), KY * R_ * math.sin(a0 + k * math.pi / 2)) for k in range(4)]
        lum = np.ones((H, W, 3), np.float32) * np.array(BG, np.float32)
        for x, dy in ends:                                                     # glass
            m = Image.new('L', (W, H), 0)
            ImageDraw.Draw(m).polygon([(CX, TOP), (x, TOP + dy), (x, BOT + dy), (CX, BOT)], fill=255)
            lum *= 1 - (np.asarray(m, np.float32) / 255)[..., None] * (1 - TINT)
        im = Image.fromarray(lum.astype(np.uint8)).resize((W * S, H * S))
        d = ImageDraw.Draw(im)
        def line(p, w):
            d.line([(x * S, y * S) for x, y in p], fill=INK, width=int(w * S), joint='curve')
            for x, y in (p[0], p[-1]): d.ellipse([(v + o * w / 2) * S for v, o in ((x, -1), (y, -1), (x, 1), (y, 1))], fill=INK)
        for x, dy in ends:
            line([(CX, TOP), (x, TOP + dy)], 34); line([(CX, BOT), (x, BOT + dy)], 34)           # rails
            line([(CX, 1370), (x, 1370 + dy)], 22)                                                # push bar
            line([(x, TOP + dy), (x, BOT + dy)], 34)                                              # outer stile
        line([(CX, TOP - 150), (CX, BOT + 20)], 58)                                               # centre post
        for y0 in (TOP - 20, BOT + 20):                                                           # open rings
            line([(x, y0 + dy) for x, dy in ell], 26)
        im.resize((W, H), Image.LANCZOS).save(out / ('%02d.png' % i))


FPS_SPIN = 20
EPISODE = dict(
    chapter='The Revolving Door',
    title="Can You Make the Revolving Door Spin Backwards? Spin Test #7 #shorts",
    description=("Spin Test #7. Which way is the revolving door turning? Now make it turn the other way – only with "
                 "your mind. The animation never changes: there is no perspective and no shading, "
                 "so every frame fits a door seen from slightly above turning one way AND a door seen from slightly "
                 "below turning the other way. Your brain has to "
                 "pick one reading – and it can flip between them, which is called bistable perception. Seeing 3D "
                 "shape and rotation from a moving outline is the kinetic depth effect, described by Hans Wallach and "
                 "D. N. O'Connell in 1953.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['spin test', 'revolving door illusion', 'spinning illusion', 'which way is it spinning',
          'kinetic depth effect', 'bistable illusion', 'optical illusion', 'brain test', 'perception', 'mind trick'],
    voice='af_nicole',
    lines=["Make it spin the other way. Just with your mind.",
           "Look at the middle. Now flip it."],
    gaps=[0.15, 0.4],
    fade=0, cache=N + 1, bg=BG, tail=8,
    plates=[dict(stages=ST, show=[(i / FPS_SPIN, i % N) for i in range(FPS_SPIN * 30)])],
    camera=[(0, 720, 1290, 2440), ('END', 720, 1290, 2440)],
    cards=[dict(at=0, until='END', text='SPIN TEST #7', font='AlfaSlabOne-400', size=84,
                paper=(255, 214, 40), ink=(12, 12, 16), tape=False, x=540, y=270, rot=0),
           dict(at='L1.end+0.2', until='END', text='LEFT OR RIGHT?', font='AlfaSlabOne-400', size=66,
                paper=(14, 14, 18), ink=(255, 255, 255), tape=False, x=540, y=1640, rot=0)],
    caption=dict(y=0.84),
    music=dict(sections=[(0, 'L1.end', ['Am9', 'Esus'], dict(bright=(0.3, 0.45), ticks=True, pulse=True)),
                         ('L1.end', 'END', ['Fmaj7', 'Cmaj9', 'Am9', 'Esus'], dict(bright=(0.45, 0.5), pulse=True))]),
)
