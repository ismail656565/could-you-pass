"""HiddenFrontlines #014 — One Man, One Absurd Mismatch: the officer who kept fighting WWII for 29 years (painted
jungle-linocut look, numpy + Pillow). Facts (History Hit 'Hiroo Onoda: The Japanese Soldier Who Refused to Surrender';
KCUR/NPR 2014 obituary citing Asahi Shimbun and The New York Times; USNI News 2014): Hiroo Onoda was sent to Lubang
island in the Philippines in December 1944 with orders never to surrender; he believed the 1945 leaflets announcing the
end of the war were an American trick; he stayed in the jungle for 29 years; about 30 islanders were killed in clashes
with him and his companions; on 9 March 1974 his former commander, Major Yoshimi Taniguchi, came to Lubang and ordered
him to cease all combat. Figures from behind, no likeness, no symbols."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
INK, PAPER, RED = (18, 22, 18), (238, 228, 200), (196, 40, 30)
LEAF = [(34, 78, 46), (46, 100, 56), (62, 122, 64), (28, 62, 40)]
RUST, WOOD = (150, 70, 36), (110, 64, 34)


def bg(seed, top, bottom):
    rng = np.random.default_rng(seed)
    t = np.linspace(0, 1, H)[:, None, None]
    a = np.array(top, np.float32) * (1 - t) + np.array(bottom, np.float32) * t + rng.normal(0, 5, (H, W, 1))
    return Image.fromarray(np.clip(np.broadcast_to(a, (H, W, 3)), 0, 255).astype(np.uint8)).convert('RGBA')


def leaf(d, x, y, L, ang, col):
    """pointed jungle leaf from (x, y) in direction ang (rad)"""
    ca, sa = math.cos(ang), math.sin(ang)
    w = L * 0.28
    pts = [(x, y), (x + ca * L * 0.5 - sa * w, y + sa * L * 0.5 + ca * w), (x + ca * L, y + sa * L),
           (x + ca * L * 0.5 + sa * w, y + sa * L * 0.5 - ca * w)]
    d.polygon(pts, fill=col, outline=INK, width=4)
    d.line([(x, y), (x + ca * L * 0.95, y + sa * L * 0.95)], fill=INK, width=3)


def jungle(im, seed, n=150, ymin=0, ymax=H, big=(160, 420)):
    rng = np.random.default_rng(seed)
    d = ImageDraw.Draw(im)
    for _ in range(n):
        x, y = rng.uniform(-100, W + 100), rng.uniform(ymin, ymax)
        leaf(d, x, y, rng.uniform(*big), rng.uniform(0, 2 * math.pi), LEAF[rng.integers(len(LEAF))])


def soldier_back(d, x, y, s=1.0, col=INK):
    """standing figure from behind, field cap with neck flap; (x, y) = top of the head"""
    d.chord((x - 85 * s, y, x + 85 * s, y + 120 * s), 180, 360, fill=col)                     # cap
    d.rectangle((x - 75 * s, y + 55 * s, x + 75 * s, y + 200 * s), fill=col)                  # head + neck flap
    d.rectangle((x - 40 * s, y + 190 * s, x + 40 * s, y + 250 * s), fill=col)
    d.ellipse((x - 240 * s, y + 220 * s, x + 240 * s, y + 380 * s), fill=col)                # shoulders
    d.polygon([(x - 235 * s, y + 290 * s), (x + 235 * s, y + 290 * s), (x + 210 * s, y + 900 * s),
               (x - 210 * s, y + 900 * s)], fill=col)
    d.polygon([(x - 190 * s, y + 900 * s), (x - 20 * s, y + 900 * s), (x - 40 * s, y + 1450 * s), (x - 180 * s, y + 1450 * s)], fill=col)
    d.polygon([(x + 20 * s, y + 900 * s), (x + 190 * s, y + 900 * s), (x + 180 * s, y + 1450 * s), (x + 40 * s, y + 1450 * s)], fill=col)


def rifle(im, x0, y0, x1, y1, w=70):
    """long old rifle from butt (x0, y0) to muzzle (x1, y1), rusty"""
    d = ImageDraw.Draw(im)
    L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L; nx, ny = -uy, ux
    P = lambda a, b: (x0 + ux * a + nx * b, y0 + uy * a + ny * b)
    d.polygon([P(0, -w * 1.3), P(L * 0.33, -w * 0.5), P(L * 0.75, -w * 0.45), P(L * 0.75, w * 0.35),
               P(L * 0.33, w * 0.5), P(0, w * 1.1)], fill=WOOD, outline=INK, width=8)               # stock
    d.polygon([P(L * 0.3, -w * 0.62), P(L, -w * 0.62), P(L, -w * 0.25), P(L * 0.3, -w * 0.25)],
              fill=(80, 70, 64), outline=INK, width=7)                                               # barrel
    d.line([P(L * 0.36, -w * 0.62), P(L * 0.36, -w * 1.15), P(L * 0.42, -w * 1.15)], fill=(80, 70, 64), width=int(w * 0.25))  # bolt
    rng = np.random.default_rng(int(x0 + y0))
    for _ in range(60):                                                                               # rust specks
        a, b = rng.uniform(L * 0.3, L), rng.uniform(-w * 0.6, -w * 0.28)
        r = rng.uniform(4, 13); cx, cy = P(a, b)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=RUST)
    d.line([P(L * 0.5, w * 0.35), P(L * 0.62, w * 0.9), P(L * 0.2, w * 0.95)], fill=(70, 50, 36), width=10)  # sling


def hook(work):
    out = Path(work) / 'hook'; out.mkdir(parents=True, exist_ok=True)
    im = bg(141, (20, 44, 32), (44, 70, 44))
    d = ImageDraw.Draw(im)
    for k, x in enumerate([140, 420, 1010, 1300]):                                            # trunks
        d.rectangle((x - 40 - k * 6, 0, x + 40 + k * 6, H), fill=(54, 46, 36), outline=INK, width=6)
    glow_l = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(glow_l).polygon([(560, 0), (900, 0), (1150, 2000), (380, 2000)], fill=(230, 220, 150, 70))
    im.alpha_composite(glow_l.filter(ImageFilter.GaussianBlur(50)))                            # light shaft
    jungle(im, 1, 90, 0, 1100)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 2050, W, H), fill=(40, 52, 34))
    soldier_back(ImageDraw.Draw(im), 720, 820, 0.95)
    jungle(im, 2, 40, 1900, H, (260, 520))
    rifle(im, 110, 2380, 1400, 1520, 85)
    im.convert('RGB').save(out / '00_jungle.png')
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0))                                             # the commander arrives
    ImageDraw.Draw(lay).ellipse((880, 1100, 1300, 1500), fill=(255, 240, 170, 130))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(60)))
    soldier_back(ImageDraw.Draw(im), 1090, 1180, 0.45, (60, 56, 48))
    im.convert('RGB').save(out / '01_order.png')


def leaflets(work):
    out = Path(work) / 'leaf'; out.mkdir(parents=True, exist_ok=True)
    im = bg(142, (150, 178, 190), (40, 80, 50))
    jungle(im, 3, 110, 1500, H, (200, 460))
    rng = np.random.default_rng(5)
    for i, (x, y, a) in enumerate([(300, 380, -14), (1050, 520, 18), (620, 980, -6), (260, 1420, 22), (1120, 1250, -20),
                                    (760, 1700, 9)]):
        s = 1.0 if i != 2 else 1.6
        sheet = Image.new('RGBA', (int(420 * s), int(300 * s)), PAPER + (255,))
        sd = ImageDraw.Draw(sheet)
        sd.rectangle((0, 0, sheet.width - 1, sheet.height - 1), outline=INK, width=6)
        for k in range(5):
            sd.line([(30, 50 + k * 50 * s), (sheet.width - 30 - rng.integers(0, 120), 50 + k * 50 * s)],
                    fill=(90, 84, 70), width=int(10 * s))
        sheet = sheet.rotate(a, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(sheet, (int(x - sheet.width / 2), int(y - sheet.height / 2)))
    im.convert('RGB').save(out / '00_leaflets.png')
    d = ImageDraw.Draw(im)                                                                     # "a trick" — big red X
    cx, cy = 620, 980
    d.line([(cx - 380, cy - 320), (cx + 380, cy + 320)], fill=RED, width=70)
    d.line([(cx + 380, cy - 320), (cx - 380, cy + 320)], fill=RED, width=70)
    im.convert('RGB').save(out / '01_trick.png')


def island(work):
    out = Path(work) / 'isl'; out.mkdir(parents=True, exist_ok=True)
    im = bg(143, (30, 70, 110), (14, 40, 70))
    d = ImageDraw.Draw(im)
    rng = np.random.default_rng(7)
    pts = []
    for k in range(40):                                                                         # island outline
        a = 2 * math.pi * k / 40
        r = 520 + rng.normal(0, 40) + 120 * math.sin(3 * a)
        pts.append((720 + r * math.cos(a) * 0.9, 1150 + r * math.sin(a) * 1.25))
    d.polygon([(x + (x - 720) * 0.08, y + (y - 1150) * 0.08) for x, y in pts], fill=(220, 200, 150))  # beach
    d.polygon(pts, fill=(40, 96, 52), outline=INK, width=8)
    for _ in range(45):                                                                         # canopy on the island
        a, r = rng.uniform(0, 2 * math.pi), rng.uniform(0, 330)
        leaf(d, 720 + r * math.cos(a) * 0.8, 1150 + r * math.sin(a) * 1.1, rng.uniform(70, 140),
             rng.uniform(0, 2 * math.pi), LEAF[rng.integers(len(LEAF))])
    d = ImageDraw.Draw(im)                                                                      # tally marks: 29 years
    x0, y0 = 170, 2000
    for g in range(6):
        for k in range(min(5, 29 - g * 5)):
            if k < 4:
                d.line([(x0 + g * 200 + k * 34, y0), (x0 + g * 200 + k * 34, y0 + 220)], fill=PAPER, width=16)
            else:
                d.line([(x0 + g * 200 - 14, y0 + 190), (x0 + g * 200 + 120, y0 + 30)], fill=PAPER, width=16)
    im.convert('RGB').save(out / '00_island.png')
    im = bg(144, (236, 180, 110), (60, 70, 44))                                                 # dawn: arms laid down
    d = ImageDraw.Draw(im)
    d.ellipse((470, 700, 970, 1200), fill=(255, 226, 150))
    jungle(im, 9, 50, 1100, 1700, (200, 420))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 1650, W, H), fill=(92, 80, 56))
    rifle(im, 60, 2120, 1400, 1880, 115)
    im.convert('RGB').save(out / '01_down.png')


def paint(work):
    work = Path(work); hook(work); leaflets(work); island(work)


PH = 2560

EPISODE = dict(
    chapter='Twenty-Nine Years',
    title='He Kept Fighting World War II for 29 Years. Nobody Told Him. #shorts',
    description=("One Man, One Absurd Mismatch. In December 1944 Japanese army officer Hiroo Onoda was sent to Lubang "
                 "island in the Philippines with orders never to surrender. When leaflets in 1945 announced the end of "
                 "the war, he believed they were an American trick and stayed hidden in the jungle. Over those years "
                 "about 30 islanders were killed in clashes with him and his companions. Only on 9 March 1974 – 29 years "
                 "after the war ended – did his former commander, Major Yoshimi Taniguchi, come to Lubang and order him "
                 "to stop.\n"
                 "Sources: History Hit 'Hiroo Onoda: The Japanese Soldier Who Refused to Surrender'; NPR/KCUR obituary "
                 "(2014, citing Asahi Shimbun and The New York Times); USNI News (2014).\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['hiroo onoda', 'onoda', 'japanese holdout', 'soldier who never surrendered', 'lubang', 'ww2 stories',
          'military history', 'hidden history', 'shorts'],
    voice='am_michael',
    punch=0.08,
    lines=["“Never surrender.” He obeyed, for twenty-nine years.",
           "He only stopped when his old commander came back to order it.",
           "Leaflets said the war was over. He thought they were an enemy trick.",
           "So he stayed hidden in the jungle of a small island, still waiting for orders.",
           "Around thirty islanders were killed in clashes over those years.",
           "In March nineteen seventy-four, he finally laid down his arms."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45, 0.45],
    display=[(0, 'twenty-nine', '29'), (4, 'thirty', '30'), (5, 'nineteen', '1974'), (5, 'seventy-four,', '')],
    plates=[dict(stages=['hook/00_jungle.png', 'hook/01_order.png'], show=[(0, 0), ('L1', 1)]),
            dict(stages=['leaf/00_leaflets.png', 'leaf/01_trick.png'], show=[(0, 0), ('L2:trick-0.1', 1)]),
            dict(stages=['isl/00_island.png', 'isl/01_down.png'], show=[(0, 0), ('L5', 1)])],
    camera=[(0, 720, 1400, 2300), ('L0.end', 720, 1330, 2450), ('L1', 760, 1300, 2300), ('L1.end-0.15', 900, 1350, 1700),
            ('L1.end+0.15', 720, PH + 1230, 2450), ('L2.end', 680, PH + 1050, 2000),
            ('L2.end+0.2', 720, 2 * PH + 1250, 2450), ('L3.end', 720, 2 * PH + 1200, 2150),
            ('L4', 720, 2 * PH + 1380, 2300), ('L4.end', 720, 2 * PH + 1500, 2000),
            ('L5', 720, 2 * PH + 1320, 2450), ('END', 720, 2 * PH + 1450, 2100)],
    cards=[dict(at=0, until='L1-0.2', text="NEVER SURRENDER.", font='AlfaSlabOne-400', size=82, paper=(250, 248, 240),
                ink=(20, 20, 20), tape=False, x=540, y=300, rot=-2),
           dict(at='L3', until='L4-0.2', text="HIDING. WAITING.", font='AlfaSlabOne-400', size=78, paper=(250, 248, 240),
                ink=(20, 20, 20), tape=False, x=540, y=260, rot=2)],
    counter=dict(start='L0:obeyed', full='L0.end-0.1', until='L1', n=29, fmt='YEAR {n}', x=540, y=520, rot=3, size=100),
    caption=dict(y=0.9),
    stamps=[dict(at='L5:finally', text='29 YEARS', size=120, color=(170, 30, 24), x=540, y=640, rot=-7)],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Esus', 'Dm9'], dict(bright=(0.35, 0.5), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.4, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
