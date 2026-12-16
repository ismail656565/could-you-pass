"""Percept Lab #024 — Spin Test #6: the ferris wheel. An own, code-painted ferris wheel (rim, spokes, eight hanging
cabins, a symmetric support frame) as a flat black silhouette on pale grey, seen from an angle in orthographic
projection (no perspective, no shading). A wheel seen from the left turning clockwise projects to exactly the same
images as one seen from the right turning anticlockwise, so the direction is ambiguous and perception flips (kinetic
depth effect, Wallach & O'Connell 1953; bistable perception). Eight cabins = 45-degree symmetry -> 24 stages over
45 degrees loop seamlessly at 20 fps. Two voice lines, then a silent loop tail. No camera punch."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw

N = 24
ST = ['wheel/%02d.png' % i for i in range(N)]
W, H, CX, CY, R_ = 1440, 2560, 720, 1250, 620
XS = 0.55                     # horizontal squash: the wheel plane is seen at an angle
BG = (230, 232, 236)
INK = (14, 14, 18)


def P(u, v, S):
    """wheel-plane coords (unit radius) -> image"""
    return ((CX + u * R_ * XS) * S, (CY + v * R_) * S)


def paint(work):
    out = Path(work) / 'wheel'; out.mkdir(parents=True, exist_ok=True)
    S = 2
    for i in range(N):
        a0 = (math.pi / 4) * i / N
        im = Image.new('RGB', (W * S, H * S), BG)
        d = ImageDraw.Draw(im)
        # support frame: symmetric A-legs from the hub to the ground (in the wheel plane, no depth cue)
        for sx in (-1, 1):
            d.line([P(0, 0, S), ((CX + sx * 300) * S, 2180 * S)], fill=INK, width=34 * S)
        d.rectangle((300 * S, 2170 * S, 1140 * S, 2215 * S), fill=INK)
        # rim: outer and inner ring
        for rr, wd in ((1.0, 30), (0.9, 14)):
            pts = [P(rr * math.cos(t), rr * math.sin(t), S) for t in np.linspace(0, 2 * math.pi, 240)]
            d.line(pts + [pts[0]], fill=INK, width=wd * S, joint='curve')
        # spokes + cabins
        for k in range(8):
            a = a0 + k * math.pi / 4
            u, v = math.cos(a), math.sin(a)
            d.line([P(0, 0, S), P(u, v, S)], fill=INK, width=12 * S)
            for b in (a + math.pi / 8,):                                    # cross bracing between spokes
                d.line([P(0.9 * u, 0.9 * v, S), P(0.45 * math.cos(b), 0.45 * math.sin(b), S)], fill=INK, width=7 * S)
            x, y = P(u, v, S)
            d.line([(x, y), (x, y + 70 * S)], fill=INK, width=10 * S)       # hanger
            d.rounded_rectangle((x - 62 * S, y + 60 * S, x + 62 * S, y + 170 * S), 26 * S, fill=INK)  # cabin
            d.polygon([(x - 74 * S, y + 66 * S), (x + 74 * S, y + 66 * S), (x, y + 30 * S)], fill=INK)  # roof
        hub = [P(0.11 * math.cos(t) / XS * 0.55, 0.11 * math.sin(t), S) for t in np.linspace(0, 2 * math.pi, 60)]
        d.polygon(hub, fill=INK)
        im.resize((W, H), Image.LANCZOS).save(out / ('%02d.png' % i))


FPS_SPIN = 20
EPISODE = dict(
    chapter='The Ferris Wheel',
    title="Can You Make the Ferris Wheel Spin Backwards? Spin Test #6 🎡 #shorts",
    description=("Spin Test #6. Which way is the ferris wheel turning? Now make it turn the other way – only with "
                 "your mind. The animation never changes: it is a flat silhouette with no perspective and no shading, "
                 "so every frame fits a wheel seen from one side turning one way AND a wheel seen from the other side "
                 "turning the opposite way. Your brain has to pick one reading – and it can flip between them, which "
                 "is called bistable perception. Seeing 3D shape and rotation from a moving outline is the kinetic "
                 "depth effect, described by Hans Wallach and D. N. O'Connell in 1953.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['spin test', 'ferris wheel illusion', 'spinning illusion', 'which way is it spinning',
          'kinetic depth effect', 'bistable illusion', 'optical illusion', 'brain test', 'perception', 'mind trick'],
    voice='af_nicole',
    lines=["Make the wheel spin the other way. Just with your mind.",
           "Don't blink. Just decide."],
    gaps=[0.15, 0.4],
    fade=0, cache=N + 1, bg=BG, tail=9,
    plates=[dict(stages=ST, show=[(i / FPS_SPIN, i % N) for i in range(FPS_SPIN * 30)])],
    camera=[(0, 720, 1280, 2480), ('END', 720, 1280, 2480)],
    cards=[dict(at=0, until='END', text='SPIN TEST #6', font='AlfaSlabOne-400', size=66,
                paper=(14, 14, 18), ink=(255, 255, 255), tape=False, x=540, y=230, rot=0),
           dict(at=0, until='END', text='LEVEL: HARD', font='AlfaSlabOne-400', size=54,
                paper=(235, 40, 50), ink=(255, 255, 255), tape=False, x=540, y=380, rot=-2),
           dict(at='L1.end+0.2', until='END', text='COMMENT IF YOU DID IT', font='AlfaSlabOne-400', size=56,
                paper=(14, 14, 18), ink=(255, 255, 255), tape=False, x=540, y=1640, rot=0)],
    caption=dict(y=0.84),
    music=dict(sections=[(0, 'L1.end', ['Am9', 'Esus'], dict(bright=(0.3, 0.45), ticks=True, pulse=True)),
                         ('L1.end', 'END', ['Fmaj7', 'Cmaj9', 'Am9', 'Esus'], dict(bright=(0.45, 0.5), pulse=True))]),
)
