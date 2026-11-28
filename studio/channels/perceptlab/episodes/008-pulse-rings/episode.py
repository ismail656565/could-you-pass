"""Percept Lab #008 — Stare Test #3: rings that keep moving after they stop (motion aftereffect).
24 stages of own concentric black/white/cyan rings, each shifted a little outward, are cycled as a 12 fps loop for
~15 s while the viewer stares at a red dot; then the loop stops on one still frame. Motion-sensitive neurons that
were adapted to the outward flow are fatigued, so the still rings appear to shrink inward for a few seconds: the
motion aftereffect, also called the waterfall illusion, described by Robert Addams in 1834 after watching the Falls
of Foyers (Wikipedia 'Motion aftereffect'; Britannica 'Waterfall illusion'; The Scientist 'Falling Water, Rising
Rocks, 1834'). The loop ends exactly at line 3 (show cues counted backwards from 'L3')."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

W, H = 1440, 2560
CX, CY = 720, 1240
N, PERIOD = 24, 150.0


def rings(phase):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.hypot(xx - CX, yy - CY)
    s = np.sin(2 * np.pi * (r / PERIOD - phase))
    v = np.clip(s * 3.0, -1, 1) * 0.5 + 0.5                       # soft-edged square wave
    fade = np.clip((r - 40) / 60, 0, 1)                           # calm zone around the dot
    v = v * fade
    tint = np.clip(r / 1500, 0, 1)                                # white centre -> cyan edge
    rgb = np.stack([v * (255 - 175 * tint), v * (255 - 25 * tint), v * 255], -1)
    im = Image.fromarray(rgb.astype(np.uint8), 'RGB')
    d = ImageDraw.Draw(im)
    d.ellipse((CX - 36, CY - 36, CX + 36, CY + 36), fill=(255, 255, 255))
    d.ellipse((CX - 26, CY - 26, CX + 26, CY + 26), fill=(235, 0, 0))
    return im


def paint(work):
    out = Path(work) / 'rings'; out.mkdir(parents=True, exist_ok=True)
    for i in range(N):
        rings(i / N).save(out / f'{i:02d}.png')


ST = [f'rings/{i:02d}.png' for i in range(N)]
LOOP = [(f'L3-{k / 12:.4f}', (-k) % N) for k in range(1, 12 * 24)] + [('L3', 0)]

EPISODE = dict(
    chapter='The Breathing Rings',
    title="Stare at the Red Dot. The Rings Will Start to Breathe 🌀 #shorts",
    description=("Stare Test #3. Keep your eyes on the red dot while the rings flow outward. When they stop, the "
                 "still picture seems to shrink and pull inward – even though nothing moves. It's the motion "
                 "aftereffect (the 'waterfall illusion'), described by Robert Addams in 1834 after staring at a "
                 "waterfall in Scotland: the brain cells that detect outward motion get tired, so for a moment the "
                 "cells for the opposite direction win.\n"
                 "Sources: Britannica 'Waterfall illusion'; The Scientist 'Falling Water, Rising Rocks, 1834'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['motion aftereffect', 'waterfall illusion', 'optical illusion', 'stare at the dot', 'brain test',
          'illusion that moves', 'perception'],
    voice='af_nicole',
    lines=["Stare at the red dot. Only the dot.",
           "Fifteen seconds. Don't follow the rings. Don't blink.",
           "Keep staring. Almost there.",
           "Now. The rings are shrinking. Right?",
           "This picture isn't moving at all.",
           "Your motion cells got tired, so the opposite ones win. Scroll back. Watch again."],
    gaps=[0.15, 1.0, 3.0, 3.2, 1.2, 0.5],
    display=[(1, 'fifteen', '15')],
    fade=0, bg=(0, 0, 0), tail=1.4, cache=30,
    plates=[dict(stages=ST, show=LOOP)],
    camera=[(0, 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1', text='STARE TEST #3', font='AlfaSlabOne-400', size=84, paper=(255, 255, 255),
                ink=(20, 20, 20), tape=False, x=540, y=1420, rot=-2)],
    counter=dict(start=0.3, full='L3-0.2', until='L3', n=15, fmt='{n}s', x=540, y=250, rot=-3, size=120),
    stamps=[dict(at='L4', text='IT NEVER MOVED', size=70, color=(220, 30, 30), x=540, y=260, rot=-5)],
    caption=dict(y=0.86),
    music=dict(sections=[(0, 'L3', ['Am9', 'Esus'], dict(bright=(0.15, 0.3), ticks=True)),
                         ('L3', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L3', 'chime', dict(f=880.0))]),
)
