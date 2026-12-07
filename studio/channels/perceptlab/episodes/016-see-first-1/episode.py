"""Percept Lab #016 — What Did You See First? #1: an own, code-drawn figure-ground picture in the spirit of Rubin's
vase (Edgar Rubin, doctoral thesis 'Synsoplevede Figurer', Copenhagen 1915). A symmetric cyan vase whose outline is
also two generic magenta face profiles (no likeness). A slow two-colour pulse alternately brightens the vase and the
faces, so each reading is favoured in turn. 24 stages over one 4-second cycle -> seamless silent loop after one line."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw

N = 24
ST = ['vase/%02d.png' % i for i in range(N)]
W, H, CX = 1440, 2560, 720
BG = (8, 8, 12)
VASE = np.array((40, 235, 255), float)
FACE = np.array((255, 45, 170), float)
# (y, half-width of the vase) – narrow where the noses/lips/chins of the two profiles point inwards
KEYS = [(560, 470), (680, 440), (800, 330), (900, 300), (965, 335), (1060, 300), (1150, 205), (1195, 165),
        (1255, 255), (1315, 228), (1365, 268), (1415, 232), (1490, 295), (1580, 222), (1700, 300),
        (1840, 380), (1960, 470)]
Y0, Y1, XL, XR = 560, 1960, 170, 1270


def profile(S):
    ky, kg = zip(*KEYS)
    ys = np.linspace(Y0, Y1, 400)
    g = np.interp(ys, ky, kg)
    g = np.convolve(np.pad(g, 9, mode='edge'), np.ones(19) / 19, mode='valid')   # smooth curves
    return ys, g


def paint(work):
    out = Path(work) / 'vase'; out.mkdir(parents=True, exist_ok=True)
    S = 2
    ys, g = profile(S)
    vase = [((CX - gg) * S, y * S) for y, gg in zip(ys, g)] + [((CX + gg) * S, y * S) for y, gg in zip(ys[::-1], g[::-1])]
    left = [(XL * S, Y0 * S)] + [((CX - gg) * S, y * S) for y, gg in zip(ys, g)] + [(XL * S, Y1 * S)]
    right = [(XR * S, Y0 * S)] + [((CX + gg) * S, y * S) for y, gg in zip(ys, g)] + [(XR * S, Y1 * S)]
    for i in range(N):
        c = math.cos(2 * math.pi * i / N)             # +1: vase favoured, -1: faces favoured
        kv, kf = 0.62 + 0.38 * c, 0.62 - 0.38 * c
        im = Image.new('RGB', (W * S, H * S), BG)
        d = ImageDraw.Draw(im)
        d.polygon(left, fill=tuple(int(v) for v in FACE * kf))
        d.polygon(right, fill=tuple(int(v) for v in FACE * kf))
        d.polygon(vase, fill=tuple(int(v) for v in VASE * kv))
        im.resize((W, H), Image.LANCZOS).save(out / ('%02d.png' % i))


FPS_P = 6     # 24 stages / 6 fps = 4 s per pulse cycle
EPISODE = dict(
    chapter='The Vase or the Faces',
    title="What Did You See First? A Vase or Two Faces? #1 👀 #shorts",
    description=("What Did You See First? #1. A vase – or two faces looking at each other? Comment A or B. "
                 "The picture never changes: the same outline is the edge of the vase AND the edge of both faces. "
                 "Your brain can only treat one side as the 'figure' and the other as the background at a time, "
                 "so the picture flips. This figure-ground illusion is known as Rubin's vase, after the Danish "
                 "psychologist Edgar Rubin, who presented it in his 1915 doctoral thesis 'Synsoplevede Figurer' "
                 "(Visually Experienced Figures) at the University of Copenhagen.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['what did you see first', 'rubin vase', 'vase or faces', 'figure ground illusion', 'optical illusion',
          'ambiguous image', 'brain test', 'perception test', 'personality test illusion', 'mind trick'],
    voice='af_nicole',
    lines=["What did you see first? A vase, or two faces?"],
    gaps=[0.15],
    fade=0, cache=N + 1, bg=BG, tail=9,
    plates=[dict(stages=ST, show=[(i / FPS_P, i % N) for i in range(FPS_P * 20)])],
    camera=[(0, 720, 1260, 2480), ('END', 720, 1260, 2480)],
    cards=[dict(at=0, until='END', text='WHAT DID YOU SEE FIRST?', font='AlfaSlabOne-400', size=62,
                paper=(255, 255, 255), ink=(14, 14, 18), tape=False, x=540, y=200, rot=0),
           dict(at=0, until='END', text='COMMENT  A: VASE  B: FACES', font='AlfaSlabOne-400', size=50,
                paper=(235, 40, 50), ink=(255, 255, 255), tape=False, x=540, y=1640, rot=-1)],
    caption=dict(y=0.9),
    music=dict(sections=[(0, 'END', ['Am9', 'Fmaj7', 'Cmaj9', 'Esus'], dict(bright=(0.35, 0.5), pulse=True))]),
)
