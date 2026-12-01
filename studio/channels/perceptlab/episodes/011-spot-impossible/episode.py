"""Percept Lab #011 — Spot the Impossible (experiment): a neon line-drawn room on black; one object, a cube shelf on
the wall, is a Penrose 'impossible triangle' (first drawn by Oscar Reutersvard in 1934, popularised by Lionel and
Roger Penrose in 1958). The shelf is built from isometric cubes along x, then y, then z: in isometric projection the
three moves cancel, so the path closes on paper although it cannot close in 3D. Slow zoom from frame 0 with a 10-second
countdown, then a red ring and the explanation; the last line loops."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
NEON, PINK, LIME, GOLD = (90, 210, 255), (255, 90, 170), (140, 255, 120), (255, 214, 90)


def penrose(d, ox, oy, s, n=4, cols=((235, 245, 255), (80, 200, 255), (30, 90, 170)), outline=(6, 6, 14), ow=6):
    ex = (math.cos(math.pi / 6) * s, math.sin(math.pi / 6) * s); ey = (-ex[0], ex[1]); ez = (0, -s)
    P = lambda x, y, z: (ox + x * ex[0] + y * ey[0] + z * ez[0], oy + x * ex[1] + y * ey[1] + z * ez[1])

    def cube(x, y, z, faces=('t', 'x', 'y')):
        F = {'t': [P(x, y, z + 1), P(x + 1, y, z + 1), P(x + 1, y + 1, z + 1), P(x, y + 1, z + 1)],
             'x': [P(x + 1, y, z), P(x + 1, y + 1, z), P(x + 1, y + 1, z + 1), P(x + 1, y, z + 1)],
             'y': [P(x, y + 1, z), P(x + 1, y + 1, z), P(x + 1, y + 1, z + 1), P(x, y + 1, z + 1)]}
        for f, c in zip(('t', 'x', 'y'), cols):
            if f in faces: d.polygon(F[f], fill=c, outline=outline, width=ow)
    path = [(i, 0, 0) for i in range(n + 1)] + [(n, j, 0) for j in range(1, n + 1)] + [(n, n, k) for k in range(1, n)]
    for c in sorted(path, key=sum): cube(*c)
    cube(0, 0, 0, ('y', 't'))                    # the corner that makes it impossible


def neon(base, draw_fn, col, w=10):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); draw_fn(ImageDraw.Draw(lay), col + (255,), w)
    g = lay.filter(ImageFilter.GaussianBlur(14))
    base.alpha_composite(g); base.alpha_composite(g); base.alpha_composite(lay)


def room(d, c, w):
    d.line([(0, 1900), (W, 1900)], fill=c, width=w)                                        # floor line
    for x in (-400, 200, 720, 1240, 1840):                                                 # floor boards
        d.line([(720 + (x - 720) * 0.35, 1900), (x, H)], fill=c, width=w - 4)


def window(d, c, w):
    d.rounded_rectangle((120, 380, 560, 1000), 16, outline=c, width=w)
    d.line([(340, 380), (340, 1000)], fill=c, width=w - 2); d.line([(120, 690), (560, 690)], fill=c, width=w - 2)


def moon(d, c, w):
    d.ellipse((380, 450, 500, 570), outline=c, width=w)


def sofa(d, c, w):
    d.rounded_rectangle((140, 1560, 1000, 1880), 60, outline=c, width=w)
    d.rounded_rectangle((200, 1400, 940, 1640), 50, outline=c, width=w)
    d.line([(570, 1660), (570, 1870)], fill=c, width=w - 2)
    for x in (200, 940): d.line([(x, 1880), (x, 1960)], fill=c, width=w)


def lamp(d, c, w):
    d.polygon([(1230, 1260), (1410, 1260), (1360, 1120), (1280, 1120)], outline=c, width=w)
    d.line([(1320, 1260), (1320, 1900)], fill=c, width=w); d.line([(1250, 1900), (1390, 1900)], fill=c, width=w)


def plant(d, c, w):
    d.polygon([(1100, 1760), (1220, 1760), (1200, 1900), (1120, 1900)], outline=c, width=w)
    for a in (-50, -20, 10, 40):
        r = math.radians(a - 90)
        d.line([(1160, 1760), (1160 + 170 * math.cos(r), 1760 + 200 * math.sin(r))], fill=c, width=w - 2)


def clock(d, c, w):
    d.ellipse((1020, 420, 1180, 580), outline=c, width=w)
    d.line([(1100, 500), (1100, 440)], fill=c, width=w - 2); d.line([(1100, 500), (1145, 520)], fill=c, width=w - 2)


def frame(d, c, w):
    d.rectangle((640, 420, 860, 660), outline=c, width=w)
    d.polygon([(670, 630), (740, 520), (790, 600), (815, 565), (840, 630)], outline=c, width=w - 4)


def paint(work):
    out = Path(work) / 'room'; out.mkdir(parents=True, exist_ok=True)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    for fn, col in ((room, (70, 90, 140)), (window, NEON), (moon, GOLD), (sofa, PINK), (lamp, GOLD), (plant, LIME),
                    (clock, NEON), (frame, PINK)):
        neon(im, fn, col)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    penrose(ImageDraw.Draw(sh), 880, 980, 52)                                            # the shelf
    glow = Image.new('RGBA', (W, H), NEON + (0,)); glow.putalpha(sh.getchannel('A').filter(ImageFilter.GaussianBlur(20)).point(lambda v: v // 2))
    im.alpha_composite(glow); im.alpha_composite(sh)
    im.convert('RGB').save(out / '00_room.png')
    ring = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ring)
    bx = sh.getchannel('A').getbbox(); cx, cy = (bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2
    d.ellipse((cx - 300, cy - 290, cx + 300, cy + 290), outline=(255, 50, 60, 255), width=16)
    im.alpha_composite(ring.filter(ImageFilter.GaussianBlur(10))); im.alpha_composite(ring)
    im.convert('RGB').save(out / '01_ring.png')


EPISODE = dict(
    chapter='Spot the Impossible',
    title="One Thing in This Room Can't Exist. Find It in 10 Seconds 👀 #shorts",
    description=("Spot the Impossible. One object in this room could never be built. Did you find it before the timer "
                 "ran out? It's the cube shelf: every corner looks fine on its own, but the whole shape is an "
                 "'impossible triangle'. The Swedish artist Oscar Reutersvärd first drew one in 1934; Lionel and Roger "
                 "Penrose made it famous in 1958, which is why it's called the Penrose triangle. In this drawing the "
                 "cubes go right, then back, then up – on paper those three moves cancel out, in 3D they never can.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['impossible triangle', 'penrose triangle', 'spot the difference', 'optical illusion', 'brain test',
          'find it', 'visual puzzle', 'perception', 'shorts'],
    voice='af_nicole',
    lines=["One thing in this room can't exist.",
           "Find it before the timer hits zero.",
           "Time! It's the shelf. Every corner looks fine.",
           "But the whole shape is an impossible triangle. Comment your time."],
    gaps=[0.15, 0.4, 4.25, 0.4],
    bg=(0, 0, 0),
    plates=[dict(stages=['room/00_room.png', 'room/01_ring.png'], show=[(0, 0), ('L2:shelf', 1)])],
    camera=[(0, 720, 1280, 2560), ('L2-0.3', 720, 1250, 2250), ('L2:shelf', 970, 1084, 1500), ('L3.end', 970, 1084, 1450),
            ('END', 760, 1270, 2500)],
    cards=[dict(at=float(i), until=(float(i + 1) if i < 10 else 'L2'), text=str(10 - i), font='AlfaSlabOne-400', size=150,
                paper=(255, 255, 255) if i < 7 else (235, 40, 50), ink=(12, 12, 16) if i < 7 else (255, 255, 255),
                tape=False, x=540, y=250, rot=0) for i in range(11)],
    caption=dict(y=0.86),
    stamps=[dict(at='L3:impossible', text='IMPOSSIBLE', size=96, color=(235, 40, 50), x=540, y=250, rot=-5)],
    music=dict(sections=[(0, 'L2', ['Am9', 'Esus'], dict(bright=(0.3, 0.5), ticks=True, pulse=True)),
                         ('L2', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.35), gain=(1, 0.2), plucks=0.5))],
               events=[('L2', 'impact', dict(level=0.5))]),
)
