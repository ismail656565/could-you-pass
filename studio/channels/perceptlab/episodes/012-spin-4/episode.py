"""Percept Lab #012 — Spin Test #4 (short-loop format): a four-blade windmill rotor as a flat white silhouette with a
cyan rim, seen at a steep angle in orthographic projection (no perspective, no shading, no tower). A rotor tilted
towards you turning clockwise projects to exactly the same images as one tilted away turning anticlockwise, so the
direction is ambiguous (kinetic depth effect, Wallach & O'Connell 1953). Four blades = 90-degree symmetry ->
24 stages over 90 degrees loop seamlessly; cycled as an animation (fade=0). Two voice lines, then a silent loop tail."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

N = 24
ST = ['mill/%02d.png' % i for i in range(N)]
W, H, CX, CY, R_ = 1440, 2560, 720, 1300, 640
SQ = 0.42                     # vertical squash of the rotor plane (steep viewing angle)
ROLL = math.radians(-12)      # the whole ellipse slightly rolled


def blade(a):
    """one blade outline in rotor-plane coordinates, rotated by a"""
    pts = [(0.10, -0.05), (0.30, -0.13), (1.0, -0.17), (1.0, 0.17), (0.30, 0.13), (0.10, 0.05)]
    return [(u * math.cos(a) - v * math.sin(a), u * math.sin(a) + v * math.cos(a)) for u, v in pts]


def proj(u, v, S):
    x, y = u * R_, v * R_ * SQ
    x, y = x * math.cos(ROLL) - y * math.sin(ROLL), x * math.sin(ROLL) + y * math.cos(ROLL)
    return ((CX + x) * S, (CY + y) * S)


def paint(work):
    out = Path(work) / 'mill'; out.mkdir(parents=True, exist_ok=True)
    S = 2
    for i in range(N):
        a0 = (math.pi / 2) * i / N
        polys = [[proj(u, v, S) for u, v in blade(a0 + k * math.pi / 2)] for k in range(4)]
        hub = [proj(0.13 * math.cos(t), 0.13 * math.sin(t), S) for t in np.linspace(0, 2 * math.pi, 40)]
        glow = Image.new('RGB', (W * S, H * S), (0, 0, 0))
        g = ImageDraw.Draw(glow)
        for p in polys + [hub]:
            g.polygon(p, outline=(40, 190, 255), width=60)
        glow = glow.filter(ImageFilter.GaussianBlur(26))
        im = Image.fromarray(np.clip(np.asarray(glow, np.int16) * 0.95, 0, 255).astype(np.uint8))
        d = ImageDraw.Draw(im)
        for p in polys + [hub]:
            d.polygon(p, fill=(240, 250, 255), outline=(60, 210, 255), width=14)
        im.resize((W, H), Image.LANCZOS).save(out / ('%02d.png' % i))


FPS_SPIN = 20
EPISODE = dict(
    chapter='The Windmill',
    title="Can You Make the Windmill Turn Backwards? Spin Test #4 🧠 #shorts",
    description=("Spin Test #4. Which way is the windmill turning? Now make it turn the other way – only with your "
                 "mind. The animation never changes: it is a flat silhouette with no perspective and no shading, so "
                 "every frame fits a windmill tilted towards you turning one way AND a windmill tilted away turning the "
                 "other way. Your brain picks one – and with practice you can flip it. Recovering 3D shape from motion "
                 "is called the kinetic depth effect, described by Hans Wallach and D. N. O'Connell in 1953.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['spin test', 'windmill illusion', 'spinning illusion', 'which way is it spinning', 'kinetic depth effect',
          'bistable illusion', 'optical illusion', 'brain test', 'perception', 'mind trick'],
    voice='af_nicole',
    lines=["Make the windmill turn the other way.",
           "Don't blink. Just decide."],
    gaps=[0.15, 0.4],
    fade=0, cache=N + 1, bg=(0, 0, 0), tail=9,
    plates=[dict(stages=ST, show=[(i / FPS_SPIN, i % N) for i in range(FPS_SPIN * 30)])],
    camera=[(0, 720, 1280, 2480), ('END', 720, 1280, 2480)],
    cards=[dict(at=0, until='END', text='FLIP THE SPIN\nWITH YOUR MIND', font='AlfaSlabOne-400', size=62,
                paper=(255, 255, 255), ink=(12, 12, 16), tape=False, x=540, y=240, rot=0),
           dict(at=0, until='END', text='LEVEL 4 – HARDER', font='AlfaSlabOne-400', size=50,
                paper=(235, 40, 50), ink=(255, 255, 255), tape=False, x=540, y=420, rot=-2),
           dict(at='L1.end+0.2', until='END', text='COMMENT IF YOU DID IT', font='AlfaSlabOne-400', size=56,
                paper=(255, 255, 255), ink=(12, 12, 16), tape=False, x=540, y=1690, rot=0)],
    caption=dict(y=0.84),
    music=dict(sections=[(0, 'L1.end', ['Am9', 'Esus'], dict(bright=(0.3, 0.45), ticks=True, pulse=True)),
                         ('L1.end', 'END', ['Fmaj7', 'Cmaj9', 'Am9', 'Esus'], dict(bright=(0.45, 0.5), pulse=True))]),
)
