"""Percept Lab #010 — Spin Test #3 (short-loop format): a spinning wireframe cube. Drawn in orthographic projection
(no perspective), with no shading and no occlusion (every edge has the same width and brightness), so the 2D motion
fits a cube turning left or right: the Necker-cube ambiguity (Louis Albert Necker, 1832) set in motion. A cube has
90-degree symmetry about its vertical axis -> 24 stages over 90 degrees loop seamlessly; cycled as an animation
(fade=0 = hard cuts). Two voice lines, then a silent loop tail."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

N = 24
ST = ['cube/%02d.png' % i for i in range(N)]
W, H, CX, CY, S_ = 1440, 2560, 720, 1300, 330
TILT = math.radians(22)
V = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
EDGES = [(i, j) for i in range(8) for j in range(i + 1, 8) if sum(a != b for a, b in zip(V[i], V[j])) == 1]


def paint(work):
    out = Path(work) / 'cube'; out.mkdir(parents=True, exist_ok=True)
    S = 2
    for i in range(N):
        a = (math.pi / 2) * i / N + math.radians(20)
        pts = []
        for x, y, z in V:
            x1, z1 = x * math.cos(a) - z * math.sin(a), x * math.sin(a) + z * math.cos(a)
            y1 = y * math.cos(TILT) - z1 * math.sin(TILT)
            pts.append(((CX + S_ * x1) * S, (CY - S_ * y1) * S))
        glow = Image.new('RGB', (W * S, H * S), (0, 0, 0))
        g = ImageDraw.Draw(glow)
        for p, q in EDGES:
            g.line([pts[p], pts[q]], fill=(40, 190, 255), width=44)
        glow = glow.filter(ImageFilter.GaussianBlur(22))
        im = Image.fromarray(np.clip(np.asarray(glow, np.int16) * 0.9 + 2, 0, 255).astype(np.uint8))
        d = ImageDraw.Draw(im)
        for p, q in EDGES:
            d.line([pts[p], pts[q]], fill=(225, 248, 255), width=16)
        for px, py in pts:
            d.ellipse((px - 18, py - 18, px + 18, py + 18), fill=(235, 250, 255))
        d.ellipse((CX * S - 28, CY * S - 28, CX * S + 28, CY * S + 28), fill=(235, 40, 50))   # red fixation dot
        im.resize((W, H), Image.LANCZOS).save(out / ('%02d.png' % i))


FPS_SPIN = 20
EPISODE = dict(
    chapter='The Flipping Cube',
    title="Can You Flip This Cube With Your Mind? Spin Test #3 🧠 #shorts",
    description=("Spin Test #3. Which way is the cube turning? Now make it turn the other way – only with your mind. "
                 "The animation never changes: it has no perspective, no shading and no hidden edges, so every frame "
                 "fits a cube turning left AND a cube turning right. Your brain picks one – and with a little practice "
                 "you can flip it. It's the famous Necker cube, described by the Swiss scientist Louis Albert Necker "
                 "in 1832, set in motion.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['spin test', 'necker cube', 'spinning cube illusion', 'which way is it spinning', 'bistable illusion',
          'optical illusion', 'brain test', 'perception', 'mind trick'],
    voice='af_nicole',
    lines=["Make the cube spin the other way.",
           "Don't blink. Just decide."],
    gaps=[0.15, 0.4],
    fade=0, cache=N + 1, bg=(0, 0, 0), tail=9,
    plates=[dict(stages=ST, show=[(i / FPS_SPIN, i % N) for i in range(FPS_SPIN * 30)])],
    camera=[(0, 720, 1280, 2480), ('END', 720, 1280, 2480)],
    cards=[dict(at=0, until='END', text='FLIP THE SPIN\nWITH YOUR MIND', font='AlfaSlabOne-400', size=62,
                paper=(255, 255, 255), ink=(12, 12, 16), tape=False, x=540, y=240, rot=0),
           dict(at=0, until='END', text='LEVEL 3 – HARD', font='AlfaSlabOne-400', size=50,
                paper=(235, 40, 50), ink=(255, 255, 255), tape=False, x=540, y=420, rot=-2),
           dict(at='L1.end+0.2', until='END', text='COMMENT IF YOU DID IT', font='AlfaSlabOne-400', size=56,
                paper=(255, 255, 255), ink=(12, 12, 16), tape=False, x=540, y=1690, rot=0)],
    caption=dict(y=0.84),
    music=dict(sections=[(0, 'L1.end', ['Am9', 'Esus'], dict(bright=(0.3, 0.45), ticks=True, pulse=True)),
                         ('L1.end', 'END', ['Fmaj7', 'Cmaj9', 'Am9', 'Esus'], dict(bright=(0.45, 0.5), pulse=True))]),
)
