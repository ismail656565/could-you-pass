"""Percept Lab #027 — What Did You See First? #3: an own, code-drawn reversible staircase (Schroeder-stairs type,
own geometry and colours). Five steps drawn as plain white lines in oblique projection: it reads either as a staircase
you walk UP (seen from above) or as one hanging DOWN from the ceiling (seen from below). A slow two-colour pulse
alternately fills the tread faces (cyan, favours UP) and the riser faces (orange, favours the underside / DOWN).
24 stages over one 4-second cycle -> seamless silent loop after one line. History (H. G. F. Schroeder, 1858) only in
the description."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

N = 24
ST = ['stairs/%02d.png' % i for i in range(N)]
W, H = 1440, 2560
BG = (8, 8, 12)
UP = (40, 215, 255)
DOWN = (255, 140, 30)
S = 2
STEPS, SW, SH = 5, 170, 170
X0, Y0 = 430, 1820                    # front profile start (bottom-left)
D = (-300, -300)                      # depth direction (receding up-left)


def profile():
    pts = [(X0, Y0)]
    x, y = X0, Y0
    for _ in range(STEPS):
        y -= SH; pts.append((x, y))   # riser
        x += SW; pts.append((x, y))   # tread
    return pts


def sc(p): return (p[0] * S, p[1] * S)


def faces():
    P = profile()
    tr, ri = [], []
    for a, b in zip(P, P[1:]):
        q = [a, b, (b[0] + D[0], b[1] + D[1]), (a[0] + D[0], a[1] + D[1])]
        (ri if a[0] == b[0] else tr).append(q)
    return P, tr, ri


def frame(c):
    """c = 1: treads lit (UP favoured), c = 0: risers lit (DOWN favoured)"""
    P, tr, ri = faces()
    im = Image.new('RGB', (W * S, H * S), BG)
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    side = P + [(P[-1][0], Y0)]                                     # the solid side wall under the steps
    d.polygon([sc(p) for p in side], fill=(40, 40, 60, 255))
    for q in tr:
        d.polygon([sc(p) for p in q], fill=UP + (int(235 * c),))
    for q in ri:
        d.polygon([sc(p) for p in q], fill=DOWN + (int(235 * (1 - c)),))
    im.paste(lay, (0, 0), lay)
    ln = ImageDraw.Draw(im)
    Wd = 11 * S
    Pb = [(x + D[0], y + D[1]) for x, y in P]
    ln.line([sc(p) for p in P], fill=(255, 255, 255), width=Wd, joint='curve')
    ln.line([sc(p) for p in Pb], fill=(255, 255, 255), width=Wd, joint='curve')
    for a, b in zip(P, Pb):
        ln.line([sc(a), sc(b)], fill=(255, 255, 255), width=Wd)
    ln.line([sc(P[0]), sc((P[-1][0], Y0)), sc(P[-1])], fill=(255, 255, 255), width=Wd, joint='curve')
    im = im.resize((W, H), Image.LANCZOS)
    glow = im.filter(ImageFilter.GaussianBlur(40))
    return Image.fromarray(np.clip(np.asarray(im, np.int16) + np.asarray(glow, np.int16) * 0.5, 0, 255).astype(np.uint8))


def paint(work):
    out = Path(work) / 'stairs'; out.mkdir(parents=True, exist_ok=True)
    for i in range(N):
        frame(0.5 + 0.5 * math.cos(2 * math.pi * i / N)).save(out / ('%02d.png' % i))


FPS_P = 6     # 24 stages / 6 fps = 4 s per pulse cycle
EPISODE = dict(
    chapter='Up or Down',
    title="Stairs Going Up or Down? What Did You See First? #3 👀 #shorts",
    description=("What Did You See First? #3. A staircase you could walk UP – or one hanging DOWN from the ceiling, "
                 "seen from below? Comment UP or DOWN. The lines never change: your brain picks one 3D reading and "
                 "then flips to the other. This is a reversible figure of the Schroeder-stairs type, named after the "
                 "German natural scientist Heinrich G. F. Schröder, who published it in 1858. "
                 "Our staircase is our own drawing.\n"
                 "Sources: Wikipedia 'Schroeder stairs'; Scientific American, 'The Ups and Downs of an Impossible "
                 "Staircase'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['what did you see first', 'schroeder stairs', 'staircase illusion', 'ambiguous image', 'optical illusion',
          'reversible figure', 'brain test', 'perception test', 'up or down', 'mind trick'],
    voice='af_nicole',
    lines=["What did you see first? Stairs going up, or hanging down?"],
    gaps=[0.15],
    fade=0, cache=N + 1, bg=BG, tail=9,
    plates=[dict(stages=ST, show=[(i / FPS_P, i % N) for i in range(FPS_P * 20)])],
    camera=[(0, 690, 1270, 2300), ('END', 690, 1270, 2300)],
    cards=[dict(at=0, until='END', text='WHAT DID YOU SEE FIRST?', font='AlfaSlabOne-400', size=62,
                paper=(255, 255, 255), ink=(14, 14, 18), tape=False, x=540, y=200, rot=0),
           dict(at=0, until='END', text='COMMENT  UP  OR  DOWN', font='AlfaSlabOne-400', size=54,
                paper=(235, 40, 50), ink=(255, 255, 255), tape=False, x=540, y=1560, rot=-1)],
    caption=dict(y=0.9),
    music=dict(sections=[(0, 'END', ['Dm9', 'Bbmaj7', 'Fmaj9', 'Asus'], dict(bright=(0.35, 0.5), pulse=True))]),
)
