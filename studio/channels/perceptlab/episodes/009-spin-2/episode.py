"""Percept Lab #009 — Spin Test #2: a spinning tower of dots. 8 rings of 24 identical dots on a cylinder, drawn in
orthographic projection with no size, brightness or occlusion cues and the axis tilted slightly, so the flat motion fits
a tower spinning either way (front and back rows are interchangeable): bistable perception. 3D shape from 2D motion =
kinetic depth effect, Hans Wallach and D. N. O'Connell, 1953 (J. Exp. Psychol. 45; Wikipedia 'Kinetic depth effect').
24 dots per ring -> 24 stages of 15/24 degrees loop seamlessly; cycled as an animation (fade=0 = hard cuts)."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

N = 24
ST = ['spin/%02d.png' % i for i in range(N)]
W, H, CX, CY, R = 1440, 2560, 720, 1300, 470
TILT = math.radians(16)
RINGS, M = 8, 24


def paint(work):
    out = Path(work) / 'spin'; out.mkdir(parents=True, exist_ok=True)
    S = 2
    hs = np.linspace(-1.25, 1.25, RINGS)
    for i in range(N):
        a = (2 * math.pi / M) * i / N
        pts = []
        for k, h in enumerate(hs):
            ph = (k % 2) * math.pi / M
            for j in range(M):
                lon = a + ph + 2 * math.pi * j / M
                x, z = math.cos(lon), math.sin(lon)
                y = h * math.cos(TILT) - z * math.sin(TILT)
                pts.append((CX + R * x, CY - R * y))
        im = Image.new('RGB', (W * S, H * S), (4, 4, 8))
        glow = Image.new('RGB', (W * S, H * S), (0, 0, 0))
        g = ImageDraw.Draw(glow)
        for px, py in pts:
            g.ellipse((px * S - 26, py * S - 26, px * S + 26, py * S + 26), fill=(30, 200, 170))
        glow = glow.filter(ImageFilter.GaussianBlur(14))
        im = Image.fromarray(np.clip(np.asarray(im, np.int16) + np.asarray(glow, np.int16) * 0.8, 0, 255).astype(np.uint8))
        d = ImageDraw.Draw(im)
        for px, py in pts:
            d.ellipse((px * S - 13, py * S - 13, px * S + 13, py * S + 13), fill=(235, 255, 248))
        d.ellipse((CX * S - 30, CY * S - 30, CX * S + 30, CY * S + 30), fill=(235, 40, 50))   # red fixation dot
        im.resize((W, H), Image.LANCZOS).save(out / ('%02d.png' % i))


FPS_SPIN = 30
EPISODE = dict(
    chapter='The Spinning Tower',
    title="Can You Make the Dots Spin the Other Way? Spin Test #2 🧠 #shorts",
    description=("Spin Test #2. Which way is the tower of dots turning? Now flip it – only with your mind. The "
                 "animation never changes: every dot is the same size and brightness, so there is no depth "
                 "information, and the motion fits a tower spinning either way. Your brain has to pick one – and it "
                 "can switch. Seeing a 3D shape from flat motion is called the kinetic depth effect, described by the "
                 "psychologists Hans Wallach and D. N. O'Connell in 1953.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['spin test', 'spinning illusion', 'which way is it spinning', 'kinetic depth effect', 'bistable illusion',
          'optical illusion', 'brain test', 'perception'],
    voice='af_nicole',
    lines=["Which way is this tower spinning?",
           "Got it? Now make it spin the other way. No blinking.",
           "Stare at the red dot. Picture the top row moving left.",
           "Nothing changed. The dots have no depth, so your brain picks a side.",
           "It's the kinetic depth effect, first described in nineteen fifty-three.",
           "Now look again. Which way?"],
    gaps=[0.15, 0.4, 0.5, 1.0, 0.4, 0.5],
    display=[(4, 'nineteen', '1953.'), (4, 'fifty-three.', '')],
    fade=0, cache=N + 1, bg=(4, 4, 8), tail=1.6,
    plates=[dict(stages=ST, show=[(i / FPS_SPIN, i % N) for i in range(FPS_SPIN * 40)])],
    camera=[(0, 720, 1280, 2480), ('L1', 720, 1280, 2480), ('L1:now', 720, 1280, 2360), ('L3', 720, 1280, 2360),
            ('L3@0.5', 720, 1280, 2480), ('END', 720, 1280, 2480)],
    cards=[dict(at=0, until='L3-0.1', text='SPIN TEST #2 · LEVEL 2', font='AlfaSlabOne-400', size=72,
                paper=(255, 255, 255), ink=(10, 70, 60), x=540, y=250, rot=-2)],
    stamps=[dict(at='L3', text='YOUR BRAIN CHOSE', size=78, color=(80, 230, 200), x=540, y=260, rot=-4)],
    caption=dict(y=0.84),
    music=dict(sections=[(0, 'L2', ['Am9', 'Esus'], dict(bright=(0.25, 0.4), ticks=True, pulse=True)),
                         ('L2', 'L4', ['Fmaj7', 'Cmaj9'], dict(bright=(0.4, 0.55), pulse=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
