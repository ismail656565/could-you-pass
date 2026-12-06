"""Percept Lab #015 — Spin Test #5: the ceiling fan. An own, code-painted four-blade ceiling fan as a flat black
silhouette on pale grey, seen from below at a steep angle in orthographic projection (no perspective, no shading).
A fan plane tilted one way turning clockwise projects to exactly the same images as one tilted the other way turning
anticlockwise, so the direction is ambiguous and perception flips (kinetic depth effect, Wallach & O'Connell 1953;
bistable perception). Four blades = 90-degree symmetry -> 24 stages over 90 degrees loop seamlessly at 20 fps.
Two voice lines, then a silent loop tail. No camera punch."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw

N = 24
ST = ['fan/%02d.png' % i for i in range(N)]
W, H, CX, CY, R_ = 1440, 2560, 720, 1330, 660
SQ = 0.36                     # vertical squash of the blade plane (steep view from below)
ROLL = math.radians(-8)
BG = (230, 232, 236)
INK = (14, 14, 18)


def blade(a):
    """one paddle blade in fan-plane coordinates (unit radius), rotated by a"""
    pts = [(0.16, -0.06), (0.30, -0.15)]
    pts += [(0.30 + 0.62 * t, -0.15 - 0.03 * t) for t in np.linspace(0, 1, 6)]
    pts += [(0.92 + 0.10 * math.cos(t), 0.10 * math.sin(t) * 1.8) for t in np.linspace(-math.pi / 2, math.pi / 2, 12)]
    pts += [(0.92 - 0.62 * t, 0.18 - 0.03 * t) for t in np.linspace(0, 1, 6)]
    pts += [(0.30, 0.15), (0.16, 0.06)]
    return [(u * math.cos(a) - v * math.sin(a), u * math.sin(a) + v * math.cos(a)) for u, v in pts]


def proj(u, v, S):
    x, y = u * R_, v * R_ * SQ
    x, y = x * math.cos(ROLL) - y * math.sin(ROLL), x * math.sin(ROLL) + y * math.cos(ROLL)
    return ((CX + x) * S, (CY + y) * S)


def paint(work):
    out = Path(work) / 'fan'; out.mkdir(parents=True, exist_ok=True)
    S = 2
    for i in range(N):
        a0 = (math.pi / 2) * i / N
        im = Image.new('RGB', (W * S, H * S), BG)
        d = ImageDraw.Draw(im)
        # ceiling canopy + down rod (symmetric, gives no depth cue)
        d.rectangle(((CX - 18) * S, 560 * S, (CX + 18) * S, (CY - 60) * S), fill=INK)
        d.rounded_rectangle(((CX - 90) * S, 520 * S, (CX + 90) * S, 600 * S), 30 * S, fill=INK)
        for k in range(4):
            d.polygon([proj(u, v, S) for u, v in blade(a0 + k * math.pi / 2)], fill=INK)
        hub = [proj(0.2 * math.cos(t), 0.2 * math.sin(t), S) for t in np.linspace(0, 2 * math.pi, 60)]
        d.polygon(hub, fill=INK)
        d.rounded_rectangle(((CX - 120) * S, (CY - 110) * S, (CX + 120) * S, (CY + 10) * S), 50 * S, fill=INK)
        im.resize((W, H), Image.LANCZOS).save(out / ('%02d.png' % i))


FPS_SPIN = 20
EPISODE = dict(
    chapter='The Ceiling Fan',
    title="Can You Make the Fan Spin Backwards? Spin Test #5 🧠 #shorts",
    description=("Spin Test #5. Which way is the ceiling fan spinning? Now make it spin the other way – only with "
                 "your mind. The animation never changes: it is a flat silhouette with no perspective and no shading, "
                 "so every frame fits a fan seen from one side turning one way AND a fan seen from the other side "
                 "turning the opposite way. Your brain has to pick one reading – and it can flip between them, which "
                 "is called bistable perception. Seeing 3D shape and rotation from a moving outline is the kinetic "
                 "depth effect, described by Hans Wallach and D. N. O'Connell in 1953.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['spin test', 'ceiling fan illusion', 'spinning illusion', 'which way is it spinning',
          'kinetic depth effect', 'bistable illusion', 'optical illusion', 'brain test', 'perception', 'mind trick'],
    voice='af_nicole',
    lines=["Make the fan spin the other way. Just with your mind.",
           "Don't blink. Just decide."],
    gaps=[0.15, 0.4],
    fade=0, cache=N + 1, bg=BG, tail=9,
    plates=[dict(stages=ST, show=[(i / FPS_SPIN, i % N) for i in range(FPS_SPIN * 30)])],
    camera=[(0, 720, 1280, 2480), ('END', 720, 1280, 2480)],
    cards=[dict(at=0, until='END', text='SPIN TEST #5', font='AlfaSlabOne-400', size=66,
                paper=(14, 14, 18), ink=(255, 255, 255), tape=False, x=540, y=230, rot=0),
           dict(at=0, until='END', text='LEVEL: HARD', font='AlfaSlabOne-400', size=54,
                paper=(235, 40, 50), ink=(255, 255, 255), tape=False, x=540, y=380, rot=-2),
           dict(at='L1.end+0.2', until='END', text='COMMENT IF YOU DID IT', font='AlfaSlabOne-400', size=56,
                paper=(14, 14, 18), ink=(255, 255, 255), tape=False, x=540, y=1600, rot=0)],
    caption=dict(y=0.84),
    music=dict(sections=[(0, 'L1.end', ['Am9', 'Esus'], dict(bright=(0.3, 0.45), ticks=True, pulse=True)),
                         ('L1.end', 'END', ['Fmaj7', 'Cmaj9', 'Am9', 'Esus'], dict(bright=(0.45, 0.5), pulse=True))]),
)
