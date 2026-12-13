"""HUMAN LIMIT #021 — HUMAN vs ANIMAL: a horse wins the sprint, but over ~35 km you can win (thermal look, numpy + Pillow).
World = four plates: plate 0 = thermal horse vs. runner (sprint -> long race); plate 1 = skin cross-section, sweat
glands -> sweat on the surface, heat rising off; plate 2 = galloping animal heating up; plate 3 = Welsh hills with
the race course, then five glowing runner icons (five human wins).
Facts: Harvard Gazette 'Humans hot, sweaty, natural-born runners' (2007, Daniel Lieberman: heat-dumping adaptations
are our ability to sweat and our hairlessness; animals 'can't pant when they gallop'; most animals would develop
hyperthermia over long distances); National Geographic 'Can a human outrun a horse?' ('humans are better than most
animals at shedding heat, due to our unique ability to sweat'; Huw Lobb outran a horse); Visit Wales (wales.com)
'Man v Horse' (started 1980 in Llanwrtyd Wells as a pub wager, about 22 miles ~ 35 km; human winners Huw Lobb 2004,
Florian Holzinger 2007, Ricky Lightfoot 2022, Daniel Connolly 2023, Dewi Griffiths 2025); Wikipedia 'Man versus
Horse Marathon' (same five human wins, first held 1980). Science story, not a challenge."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
BG, CYAN, GOLD, BLUE = (8, 12, 34), (90, 210, 255), (255, 214, 110), (90, 130, 255)
STOPS = [(0.0, (14, 10, 50)), (0.3, (100, 20, 150)), (0.52, (225, 40, 70)), (0.72, (255, 140, 25)),
         (0.88, (255, 230, 80)), (1.0, (255, 255, 240))]


def cmap(v):
    v = np.clip(v, 0, 1)
    out = np.zeros(v.shape + (3,), np.float32)
    for (a, ca), (b, cb) in zip(STOPS, STOPS[1:]):
        m = (v >= a) & (v <= b)
        u = ((v - a) / (b - a))[..., None]
        out[m] = (np.array(ca, np.float32) * (1 - u) + np.array(cb, np.float32) * u)[m]
    return out


def base(seed):
    rng = np.random.default_rng(seed)
    y = np.linspace(-1, 1, H)[:, None, None]; x = np.linspace(-1, 1, W)[None, :, None]
    a = np.array(BG, np.float32)[None, None] * (1.25 - 0.35 * np.hypot(x, y)) + rng.normal(0, 3, (H, W, 1))
    return np.clip(a, 0, 255)


def thermal(a, mask, hot=1.0, halo=0.55):
    """paint a white-on-black mask as a glowing thermal-camera figure onto float array a"""
    m = np.asarray(mask, np.float32) / 255
    core = np.asarray(mask.filter(ImageFilter.GaussianBlur(45)), np.float32) / 255
    v = (0.3 + 0.7 * core) * hot
    a = a * (1 - m[..., None]) + cmap(v) * m[..., None]
    g = np.asarray(mask.filter(ImageFilter.GaussianBlur(60)), np.float32) / 255 * halo
    return np.clip(a + cmap(np.full(m.shape, 0.55 * hot)) * g[..., None] * (1 - m[..., None]), 0, 255)


def neon(a, fn, col, w=10, blur=20):
    im = Image.fromarray(a.astype(np.uint8))
    g = Image.new('RGB', im.size, (0, 0, 0)); fn(ImageDraw.Draw(g), col, w * 3)
    g = g.filter(ImageFilter.GaussianBlur(blur))
    out = np.clip(np.asarray(im, np.float32) + np.asarray(g, np.float32) * 0.8, 0, 255).astype(np.uint8)
    out = Image.fromarray(out); fn(ImageDraw.Draw(out), tuple(min(255, c + 90) for c in col), w)
    return np.asarray(out, np.float32)


def horse(d, cx, cy, s):
    P = lambda x, y: (cx + s * x, cy + s * y)
    d.ellipse((cx - 1.05 * s, cy - 0.42 * s, cx + 0.98 * s, cy + 0.36 * s), fill=255)           # barrel
    d.polygon([P(0.35, -0.3), P(0.92, -1.05), P(1.15, -1.0), P(1.02, -0.55), P(0.97, 0.05)], fill=255)  # neck
    d.polygon([P(0.92, -1.05), P(1.02, -1.25), P(1.1, -1.08), P(1.55, -0.72), P(1.57, -0.58),
               P(1.36, -0.5), P(1.05, -0.62)], fill=255)                                      # head + ear
    lw = int(0.14 * s)
    for leg in ([(0.75, 0.15), (1.2, 0.45), (1.48, 0.8)], [(0.62, 0.15), (0.92, 0.58), (0.86, 0.98)],
                [(-0.82, 0.12), (-1.12, 0.55), (-1.55, 0.78)], [(-0.68, 0.15), (-0.82, 0.6), (-1.08, 0.95)]):
        d.line([P(*p) for p in leg], fill=255, width=lw, joint='curve')
        x, y = P(*leg[-1]); d.ellipse((x - lw * 0.6, y - lw * 0.6, x + lw * 0.6, y + lw * 0.6), fill=255)
    d.line([P(-0.98, -0.25), P(-1.3, -0.15), P(-1.6, 0.18)], fill=255, width=int(0.13 * s), joint='curve')  # tail


def runner(d, cx, cy, s):
    P = lambda x, y: (cx + s * x, cy + s * y)
    lw = int(0.15 * s)
    d.line([P(0, 0), P(0.16, -0.75)], fill=255, width=int(0.26 * s))
    hx, hy = P(0.24, -1.02); r = 0.17 * s
    d.ellipse((hx - r, hy - r, hx + r, hy + r), fill=255)
    for limb in ([(0.14, -0.7), (0.45, -0.42), (0.68, -0.62)], [(0.14, -0.7), (-0.18, -0.42), (-0.36, -0.18)],
                 [(0, 0), (0.45, 0.32), (0.36, 0.82)], [(0, 0), (-0.28, 0.44), (-0.66, 0.58)]):
        d.line([P(*p) for p in limb], fill=255, width=lw, joint='curve')
        for p in limb:
            x, y = P(*p); d.ellipse((x - lw / 2, y - lw / 2, x + lw / 2, y + lw / 2), fill=255)


def fig(fn, *args):
    m = Image.new('L', (W, H), 0); fn(ImageDraw.Draw(m), *args); return m


def race_plate(stage):
    a = base(210)
    a = neon(a, lambda d, c, w: d.line([(0, 1560 if not stage else 2010), (W, 1540 if not stage else 1990)], fill=c, width=w), BLUE, 6, 14)
    if stage == 0:
        a = thermal(a, fig(runner, 235, 1430, 150), 0.8)
        a = thermal(a, fig(horse, 790, 1250, 320), 1.0)
    else:
        a = thermal(a, fig(horse, 420, 1000, 170), 0.7, 0.3)
        a = thermal(a, fig(runner, 700, 1420, 540), 0.95)
    return a


def skin_plate(stage):
    a = base(211)
    y = np.arange(H)[:, None]
    v = np.where(y > 950, 0.75 - 0.35 * (y - 950) / 1600, 0) * (1.0 if stage == 0 else 0.62)
    sk = cmap(np.broadcast_to(v, (H, W)).copy())
    m = (y > 950).astype(np.float32)[..., None]
    a = a * (1 - m) + sk * m * 0.85
    pores = [220, 520, 820, 1120]
    def glands(d, c, w):
        for x in pores:
            d.line([(x, 950), (x + 20, 1250), (x - 15, 1500), (x + 10, 1700)], fill=c, width=w, joint='curve')
            for k in range(4):
                d.ellipse((x - 70 + k * 12, 1690 + k * 28, x + 80 - k * 12, 1800 + k * 28), outline=c, width=w)
    a = neon(a, glands, CYAN, 9, 18)
    a = neon(a, lambda d, c, w: d.line([(0, 950), (W, 950)], fill=c, width=w), (255, 120, 90), 10, 24)
    if stage:
        def drops(d, c, w):
            for x in pores:
                d.ellipse((x - 55, 840, x + 55, 950), fill=c)
                d.polygon([(x - 38, 860), (x + 38, 860), (x, 760)], fill=c)
        a = neon(a, drops, CYAN, 6, 22)
        def waves(d, c, w):
            for x in [370, 670, 970, 1270]:
                d.line([(x + 40 * math.sin(yy / 70), yy) for yy in range(250, 800, 10)], fill=c, width=w)
        a = neon(a, waves, (255, 150, 40), 9, 20)
    return a


def gallop_plate(stage):
    a = base(212)
    a = neon(a, lambda d, c, w: d.line([(0, 1740), (W, 1720)], fill=c, width=w), BLUE, 6, 14)
    a = thermal(a, fig(horse, 730, 1340, 370), 0.8 if not stage else 1.25, 0.6 if not stage else 0.9)
    if stage:
        def haze(d, c, w):
            for x in [380, 620, 860, 1100]:
                d.line([(x + 35 * math.sin(yy / 60 + x), yy) for yy in range(250, 760, 10)], fill=c, width=w)
        a = neon(a, haze, (255, 110, 40), 8, 20)
    return a


def wales_plate(stage):
    a = base(213)
    def ridges(d, c, w):
        for k, yb in enumerate([700, 1050, 1400]):
            d.line([(x, yb + 120 * math.sin(x / 260 + k * 1.7) + 60 * math.sin(x / 90 + k)) for x in range(0, W + 20, 20)],
                   fill=c, width=w)
    a = neon(a, ridges, (120, 90, 220), 8, 18)
    course = [(260, 2000), (520, 1780), (1050, 1650), (1150, 1380), (620, 1200), (420, 930), (900, 720), (1150, 520)]
    def dots(d, c, w):
        for (x0, y0), (x1, y1) in zip(course, course[1:]):
            n = int(math.hypot(x1 - x0, y1 - y0) / 60)
            for i in range(n):
                x, y = x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n
                d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=c)
    a = neon(a, dots, GOLD, 4, 14)
    if not stage:
        a = thermal(a, fig(horse, 640, 1950, 150), 0.95, 0.4)
        a = thermal(a, fig(runner, 1020, 1920, 170), 0.95, 0.4)
    else:
        for i in range(5):
            a = thermal(a, fig(runner, 330 + i * 200, 1960, 140), 1.05, 0.5)
    return a


def paint(work):
    out = Path(work)
    for name, fn, n in (('race', race_plate, 2), ('skin', skin_plate, 2), ('gallop', gallop_plate, 2), ('wales', wales_plate, 2)):
        (out / name).mkdir(parents=True, exist_ok=True)
        for i in range(n):
            Image.fromarray(fn(i).astype(np.uint8)).save(out / f'{name}/{i:02d}.png')


P1, P2, P3 = 2560, 5120, 7680
EPISODE = dict(
    chapter='Outrun a Horse',
    title="A Horse Beats You in a Sprint. Over 35 km, You Can Win. 🐎 #shorts",
    description=("Over a short distance a horse is far faster than any human. But over long distances in the heat, "
                 "people have a weapon: sweat. Humans are better than most animals at shedding heat because we sweat "
                 "over almost hairless skin – while galloping animals can't pant to cool off, and most animals "
                 "overheat if forced to run far. Since 1980, the Man v Horse race in Llanwrtyd Wells, Wales, has "
                 "pitted runners against horses and riders over about 22 miles (around 35 km) of hills. Humans have "
                 "won only five times: Huw Lobb (2004), Florian Holzinger (2007), Ricky Lightfoot (2022), Daniel "
                 "Connolly (2023) and Dewi Griffiths (2025).\n"
                 "Sources: Harvard Gazette 'Humans hot, sweaty, natural-born runners' (Daniel Lieberman); National "
                 "Geographic 'Can a human outrun a horse?'; Visit Wales 'Man v Horse'; 'Man versus Horse Marathon' "
                 "race history.\n"
                 "Science story, not a challenge.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['man vs horse', 'man versus horse marathon', 'can a human outrun a horse', 'sweat', 'endurance running',
          'human vs animal', 'human body', 'science', 'human limit', 'shorts'],
    voice='af_heart',
    punch=0.08,
    lines=["A horse beats you in any sprint.",
           "But over thirty-five kilometers, you can win.",
           "Your secret is sweat. It pours over almost bare skin and dumps heat as you run.",
           "A galloping animal can't pant to cool down. Push it far enough, and it overheats.",
           "In Wales, runners have raced horses over these hills since nineteen eighty.",
           "Humans have won just five times. The first was in two thousand four."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.4, 0.4],
    display=[(1, 'thirty-five', '35'), (1, 'kilometers,', 'KM,'), (4, 'nineteen', ''), (4, 'eighty.', '1980.'),
             (5, 'five', '5'), (5, 'two', ''), (5, 'thousand', ''), (5, 'four.', '2004.')],
    plates=[dict(stages=['race/00.png', 'race/01.png'], show=[(0, 0), ('L1', 1)]),
            dict(stages=['skin/00.png', 'skin/01.png'], show=[(0, 0), ('L2:pours', 1)]),
            dict(stages=['gallop/00.png', 'gallop/01.png'], show=[(0, 0), ('L3:push', 1)]),
            dict(stages=['wales/00.png', 'wales/01.png'], show=[(0, 0), ('L5', 1)])],
    camera=[(0, 720, 1250, 2250), ('L0.end', 720, 1250, 2050), ('L1', 720, 1350, 2200), ('L1.end', 720, 1420, 1950),
            ('L2', 720, P1 + 1300, 2300), ('L2:pours', 720, P1 + 1100, 2100), ('L2.end', 720, P1 + 900, 1950),
            ('L3', 720, P2 + 1200, 2250), ('L3.end', 720, P2 + 1150, 2050),
            ('L4', 720, P3 + 1250, 2350), ('L4.end', 720, P3 + 1400, 2200), ('L5', 720, P3 + 1420, 2100),
            ('END', 720, P3 + 1400, 2050)],
    cards=[dict(at=-0.4, until='L1-0.1', text="SPRINT", font='AlfaSlabOne-400', size=130, paper=(255, 214, 40),
                ink=(20, 20, 20), tape=False, x=540, y=300, rot=-3),
           dict(at='L1:you', until='L2', text="YOU WIN", font='AlfaSlabOne-400', size=130, paper=(255, 214, 40),
                ink=(20, 20, 20), tape=False, x=540, y=300, rot=2),
           dict(at='L4', until='L5', text="WALES · SINCE 1980", font='AlfaSlabOne-400', size=70,
                paper=(255, 255, 255), ink=(20, 20, 20), tape=False, x=540, y=260, rot=-2),
           dict(at='L5', until='END', text="5 HUMAN WINS", font='AlfaSlabOne-400', size=90,
                paper=(255, 214, 40), ink=(20, 20, 20), tape=False, x=540, y=260, rot=2)],
    caption=dict(y=0.86),
    stamps=[dict(at='L3:overheats', until='L4', text='TOO HOT', size=100, color=(230, 60, 40), x=540, y=300, rot=-6)],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Esus', 'Dm9'], dict(bright=(0.4, 0.6), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.45, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
