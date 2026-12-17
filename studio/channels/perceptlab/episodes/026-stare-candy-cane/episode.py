"""Percept Lab #026 — Stare Test #13: the red candy-cane afterimage. An own, code-painted thick candy cane with
saturated red stripes on a warm yellow-white base lies huge and diagonal on pure black, pulsing and rocking slowly
(16 cycled stages) while the viewer stares at the white dot on the hook bend for ~20 s; then the screen cuts to white
with the same dot. The cones that respond most to the red adapt, so cyan stripes seem to float on the white: a negative
afterimage (opponent-process; Britannica 'Afterimage'). Never a photo. Seasonal: hold_until 2026-12-22."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
N = 16
S = 2
R = 250            # hook radius
HC = (860, 900)    # hook centre
CX, CY = HC[0], HC[1] - R   # fixation dot on top of the hook bend
TH = 105           # half thickness


def path_pts(phase):
    rot = 0.06 * math.sin(2 * math.pi * phase)
    pts = []
    # hook arc: from the shaft top (left side of the circle) over the top to the right and down
    for t in np.linspace(math.pi, 2.15 * math.pi, 260):
        pts.append((HC[0] + R * math.cos(t), HC[1] + R * math.sin(t)))
    # shaft: straight down-left from the left end of the arc
    x0, y0 = pts[0]
    ang = math.radians(112)
    for s in np.linspace(0, 1300, 520)[1:]:
        pts.insert(0, (x0 + s * math.cos(ang), y0 + s * math.sin(ang)))
    c, s_ = math.cos(rot), math.sin(rot)
    return [(CX + (x - CX) * c - (y - CY) * s_, CY + (x - CX) * s_ + (y - CY) * c) for x, y in pts]


def cane(phase):
    k = float(0.5 + 0.5 * np.sin(2 * np.pi * phase))
    z = 1 + 0.025 * k
    pts = [(CX + (x - CX) * z, CY + (y - CY) * z) for x, y in path_pts(phase)]
    big = Image.new('RGB', (W * S, H * S), (255, 240, 170))
    mask = Image.new('L', (W * S, H * S), 0)
    d, dm = ImageDraw.Draw(big), ImageDraw.Draw(mask)
    r = TH * z * S
    for x, y in pts:
        dm.ellipse((x * S - r, y * S - r, x * S + r, y * S + r), fill=255)
    # arc length + unit normals
    L = [0.0]
    for i in range(1, len(pts)):
        L.append(L[-1] + math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]))
    def at(sv):
        i = int(np.searchsorted(L, min(max(sv, 0), L[-1])))
        i = min(max(i, 1), len(pts) - 1)
        (x0, y0), (x1, y1) = pts[i - 1], pts[i]
        dx, dy = x1 - x0, y1 - y0; n = math.hypot(dx, dy) or 1
        return x1, y1, -dy / n, dx / n
    PER, SL, ww = 170.0, 70.0, TH * z * 1.25
    sv = -PER
    while sv < L[-1] + PER:
        poly = []
        for u in np.linspace(sv, sv + PER * 0.45, 8):          # one side of the stripe (left edge)
            x, y, nx, ny = at(u + SL); poly.append(((x + nx * ww) * S, (y + ny * ww) * S))
        for u in np.linspace(sv + PER * 0.45, sv, 8):
            x, y, nx, ny = at(u - SL); poly.append(((x - nx * ww) * S, (y - ny * ww) * S))
        d.polygon(poly, fill=(235, 10, 30))
        sv += PER
    big = Image.composite(big, Image.new('RGB', big.size, (0, 0, 0)), mask)
    im = big.resize((W, H), Image.LANCZOS)
    mk = mask.resize((W, H), Image.LANCZOS)
    glow = np.asarray(mk.filter(ImageFilter.GaussianBlur(80 + 30 * k))).astype(np.float32)[..., None] / 255
    m = np.asarray(mk).astype(np.float32)[..., None] / 255
    rgb = np.array([255, 30, 40], np.float32) * glow * (0.45 + 0.3 * k)
    rgb = rgb * (1 - m) + np.asarray(im).astype(np.float32) * m * (0.93 + 0.07 * k)
    out = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), 'RGB')
    dd = ImageDraw.Draw(out)
    dd.ellipse((CX - 26, CY - 26, CX + 26, CY + 26), fill=(10, 10, 10))
    dd.ellipse((CX - 16, CY - 16, CX + 16, CY + 16), fill=(255, 255, 255))
    return out


def white():
    im = Image.new('RGB', (W, H), (250, 250, 250))
    ImageDraw.Draw(im).ellipse((CX - 16, CY - 16, CX + 16, CY + 16), fill=(10, 10, 10))
    return im


def paint(work):
    out = Path(work) / 'cane'; out.mkdir(parents=True, exist_ok=True)
    for i in range(N):
        cane(i / N).save(out / f'{i:02d}.png')
    white().save(out / 'white.png')


ST = [f'cane/{i:02d}.png' for i in range(N)] + ['cane/white.png']

LOOP = [(f'L4-{k / 8:.4f}', (-k) % N) for k in range(1, 8 * 22)] + [('L4', N)]

EPISODE = dict(
    chapter='The Red Candy Cane Afterimage',
    title="Stare at This Red Candy Cane for 20 Seconds. Then Look at the White 🍬 #shorts",
    description=("Stare Test #13. Keep your eyes on the dot on the bend of the red candy cane for 20 seconds, "
                 "then look at the white screen: cyan stripes seem to float there. It's a negative afterimage – "
                 "the cone cells that respond most to the red adapt while you stare, so for a moment the white looks "
                 "tinted in the opposite colour (opponent-process theory). Blink and it fades.\n"
                 "Source: Britannica 'Afterimage'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['afterimage', 'optical illusion', 'stare test', 'candy cane illusion', 'brain test', 'stare at the dot',
          'negative afterimage', 'perception', 'christmas illusion'],
    voice='af_nicole',
    lines=["Stare at the dot on the candy cane. Don't blink.",
           "Twenty seconds. Keep your eyes locked on the dot.",
           "Your eyes are soaking up all this red.",
           "Almost done. Don't look away.",
           "Now look at the white. What colour are the stripes now?",
           "Your eyes painted those stripes. Blink. Now look again."],
    gaps=[0.15, 1.5, 2.5, 3.0, 2.2, 1.0],
    display=[(1, 'twenty', '20')],
    fade=0, bg=(0, 0, 0), tail=1.4, cache=30,
    plates=[dict(stages=ST, show=LOOP)],
    camera=[(0, 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1', text='STARE TEST #13', font='AlfaSlabOne-400', size=84, paper=(255, 255, 255),
                ink=(20, 20, 20), tape=False, x=640, y=1300, rot=-2)],
    counter=dict(start=0.3, full='L4-0.2', until='L4', n=20, fmt='{n}s', x=540, y=200, rot=-3, size=120),
    stamps=[dict(at='L5:blink', text='THE STRIPES WERE RED', size=56, color=(220, 20, 40), x=540, y=260, rot=-5)],
    caption=dict(y=0.86),
    music=dict(sections=[(0, 'L4', ['Emaj9', 'Bsus'], dict(bright=(0.15, 0.3), ticks=True)),
                         ('L4', 'END', ['Amaj7', 'Emaj9'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L4', 'chime', dict(f=880.0))]),
)
