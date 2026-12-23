"""Percept Lab #033 — What Did You See First? #4: an own, code-drawn hawk/goose silhouette. One solid flying bird seen
from below, wings spread, a SHORT stub on one end and a LONG end on the other: read to the left it is a goose with a
long neck, read to the right it is a hawk with a short head and a long tail. The shape glides slowly left and right
(sine) over a sky that pulses between two colours. 48 stages over one 6-second cycle -> seamless silent loop after one
line. History (Lorenz & Tinbergen experiments, 1930s) only in the description."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

N = 48
ST = ['bird/%02d.png' % i for i in range(N)]
W, H = 1440, 2560
BG = (10, 14, 30)
SKY_A = (70, 170, 255)
SKY_B = (255, 150, 60)
INK = (14, 16, 26)
S = 2
CX, CY = 790, 1270


def ell(x, y, rx, ry):
    return [(x - rx, y - ry), (x + rx, y + ry)]


def bez(p0, p1, p2, n=24):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in [i / n for i in range(n + 1)]]


def wing(dx, sgn):
    """smooth pointed wing; base on the body, tip far up (sgn -1) or down (sgn 1), slightly toward the short end"""
    x0 = CX + dx
    tip = (x0 + 70, CY + sgn * 640)
    lead = bez((x0 + 120, CY + sgn * 30), (x0 + 190, CY + sgn * 420), tip)
    trail = bez(tip, (x0 - 170, CY + sgn * 420), (x0 - 110, CY + sgn * 30))
    return lead + trail


def sc(pts): return [(x * S, y * S) for x, y in pts]


def frame(i):
    t = i / N
    dx = 70 * math.sin(2 * math.pi * t)
    c = 0.5 + 0.5 * math.cos(2 * math.pi * t)
    sky = tuple(int(SKY_A[k] * c + SKY_B[k] * (1 - c)) for k in range(3))
    yy = np.linspace(0, 1, H)[:, None, None]
    top = np.array(BG, float); mid = np.array(sky, float)
    grad = top + (mid - top) * np.clip(1 - np.abs(yy - 0.5) * 1.6, 0, 1)
    im = Image.fromarray(np.repeat(grad, W, axis=1).astype(np.uint8)).resize((W * S, H * S))
    d = ImageDraw.Draw(im)
    x0 = CX + dx
    d.polygon(sc(wing(dx, -1)), fill=INK)
    d.polygon(sc(wing(dx, 1)), fill=INK)
    d.ellipse([(x * S, y * S) for x, y in ell(x0, CY, 200, 80)], fill=INK)          # body
    d.ellipse([(x * S, y * S) for x, y in ell(x0 + 190, CY, 85, 58)], fill=INK)     # short end (goose tail / hawk head)
    neck = bez((x0 - 150, CY - 62), (x0 - 330, CY - 34), (x0 - 480, CY - 30)) + bez((x0 - 480, CY + 30), (x0 - 330, CY + 34), (x0 - 150, CY + 62))
    d.polygon(sc(neck), fill=INK)                                                    # long end (goose neck / hawk tail)
    d.ellipse([(x * S, y * S) for x, y in ell(x0 - 520, CY, 78, 44)], fill=INK)
    im = im.resize((W, H), Image.LANCZOS)
    return im.filter(ImageFilter.GaussianBlur(0.6))


def paint(work):
    out = Path(work) / 'bird'; out.mkdir(parents=True, exist_ok=True)
    for i in range(N):
        frame(i).save(out / ('%02d.png' % i))


FPS_P = 8     # 48 stages / 8 fps = 6 s per glide cycle
EPISODE = dict(
    chapter='Goose or Hawk',
    title="A Goose or a Hawk? What Did You See First? #4 👀 #shorts",
    description=("What Did You See First? #4. One flying bird, seen from below. Is it a goose with a long neck, flying "
                 "LEFT – or a hawk with a long tail, flying RIGHT? Comment GOOSE or HAWK. The shape never changes: "
                 "your brain decides which end is the head. Shapes like this are known as the hawk/goose figure, "
                 "from classic animal-behaviour experiments by Konrad Lorenz and Niko Tinbergen in the 1930s. "
                 "Our bird is our own drawing.\n"
                 "Sources: Schleidt, Shalter & Moura-Neto, 'The hawk/goose story' (Journal of Comparative "
                 "Psychology, 2011); Wikipedia 'Hawk/goose effect'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['what did you see first', 'hawk goose', 'ambiguous image', 'optical illusion', 'bird illusion',
          'brain test', 'perception test', 'goose or hawk', 'mind trick', 'shorts'],
    voice='af_nicole',
    lines=["Goose or hawk? Which way is it flying?"],
    gaps=[0.15],
    fade=0, cache=N + 1, bg=BG, tail=9,
    plates=[dict(stages=ST, show=[(i / FPS_P, i % N) for i in range(FPS_P * 16)])],
    camera=[(0, 720, 1270, 2300), ('END', 720, 1270, 2300)],
    cards=[dict(at=0, until='END', text='WHAT DID YOU SEE FIRST?', font='AlfaSlabOne-400', size=62,
                paper=(255, 255, 255), ink=(14, 14, 18), tape=False, x=540, y=200, rot=0),
           dict(at=0, until='END', text='COMMENT  GOOSE  OR  HAWK', font='AlfaSlabOne-400', size=50,
                paper=(235, 40, 50), ink=(255, 255, 255), tape=False, x=540, y=1600, rot=-1)],
    caption=dict(y=0.9),
    music=dict(sections=[(0, 'END', ['Dm9', 'Bbmaj7', 'Fmaj9', 'Asus'], dict(bright=(0.35, 0.5), pulse=True))]),
)
