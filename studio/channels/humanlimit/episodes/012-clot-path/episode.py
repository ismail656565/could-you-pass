"""HUMAN LIMIT #012 — PATH format: where a clot from a leg vein goes (X-ray look on dark navy, numpy + Pillow).
World = two plates: plate 0 = chest (lungs, heart, lung arteries), plate 1 = the leg with its deep vein. A glowing
clot sprite rides up the vein while the camera chases it, through the right side of the heart into a lung artery,
where it sticks (stage 'blocked' paints it in and darkens the lung area behind it).
Facts: NHLBI 'Venous Thromboembolism' (a clot in a deep vein can break loose, travel through the bloodstream to the
lungs and block an artery there = pulmonary embolism); CDC 'Data and Statistics on Venous Thromboembolism' (up to
900,000 people in the U.S. affected each year; sudden death is the first symptom in about a quarter of people with PE).
Science story, not medical advice."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
BG, CYAN, BLUE, RED, PINK = (8, 16, 38), (90, 210, 255), (90, 130, 255), (255, 60, 60), (255, 120, 150)


def base(seed):
    rng = np.random.default_rng(seed)
    y = np.linspace(-1, 1, H)[:, None, None]; x = np.linspace(-1, 1, W)[None, :, None]
    a = np.array(BG, np.float32)[None, None] * (1.25 - 0.35 * np.hypot(x, y)) + rng.normal(0, 3, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGB')


def neon(im, fn, col, w=14, blur=24):
    g = Image.new('RGB', im.size, (0, 0, 0)); fn(ImageDraw.Draw(g), col, w * 3)
    g = g.filter(ImageFilter.GaussianBlur(blur))
    out = Image.fromarray(np.clip(np.asarray(im, np.int16) + np.asarray(g, np.int16) * 0.8, 0, 255).astype(np.uint8))
    fn(ImageDraw.Draw(out), tuple(min(255, c + 90) for c in col), w)
    return out


def lobe(cx, cy, rx, ry, flip):
    pts = []
    for t in np.linspace(0, 2 * math.pi, 80):
        r = 1 + 0.08 * math.sin(3 * t)
        x, y = rx * r * math.cos(t), ry * r * math.sin(t)
        if flip * x > rx * 0.55: x = flip * rx * 0.55 + (x - flip * rx * 0.55) * 0.3     # flat inner side
        pts.append((cx + x, cy + y))
    return pts


ART = [(720, 1500), (720, 1300), (600, 1150), (500, 1020), (430, 900)]          # lung artery the clot takes
CLOT_AT = ART[-1]


def chest(work, blocked=False):
    im = base(121)
    L, R = lobe(420, 1050, 330, 700, 1), lobe(1020, 1050, 330, 700, -1)
    im = neon(im, lambda d, c, w: [d.line(p + [p[0]], fill=c, width=w) for p in (L, R)], CYAN, 12)
    def tree(d, c, w):
        d.line([(720, 260), (720, 700)], fill=c, width=w * 2)                     # windpipe
        for sx in (-1, 1):
            d.line([(720, 700), (720 + sx * 260, 900)], fill=c, width=w)
            for k in range(5):
                bx = 720 + sx * (150 + k * 50); by = 820 + k * 40
                d.line([(bx, by), (bx + sx * 140, by - 120 + k * 60)], fill=c, width=max(3, w // 2))
    im = neon(im, tree, (60, 140, 200), 10, 16)
    def arteries(d, c, w):
        d.line(ART, fill=c, width=w * 3, joint='curve')
        d.line([(720, 1300), (900, 1150), (1050, 1000)], fill=c, width=w * 2, joint='curve')
        for (x, y) in ((500, 1020), (600, 1150), (900, 1150), (1050, 1000)):
            d.line([(x, y), (x - 90, y + 160)], fill=c, width=w)
    im = neon(im, arteries, PINK, 10, 18)
    def vena(d, c, w):
        d.line([(720, H), (720, 1820)], fill=c, width=w * 4)
    im = neon(im, vena, BLUE, 12, 22)
    heart = [(720 + 260 * (16 * math.sin(t) ** 3) / 16, 1700 - 230 * (13 * math.cos(t) - 5 * math.cos(2 * t)
              - 2 * math.cos(3 * t) - math.cos(4 * t)) / 16) for t in np.linspace(0, 2 * math.pi, 90)]
    im = neon(im, lambda d, c, w: d.polygon(heart, outline=c, width=w), RED, 14, 26)
    d = ImageDraw.Draw(im)
    d.line([(720, 1480), (720, 1920)], fill=(255, 140, 140), width=6)                   # septum, right side = left on screen
    if blocked:
        dark = Image.new('L', im.size, 0)
        ImageDraw.Draw(dark).polygon([(430, 900), (200, 560), (120, 900), (200, 1250)], fill=200)
        dark = dark.filter(ImageFilter.GaussianBlur(40))
        im = Image.composite(Image.new('RGB', im.size, (60, 0, 10)), im, dark)
        im = neon(im, lambda d, c, w: d.ellipse((CLOT_AT[0] - 55, CLOT_AT[1] - 55, CLOT_AT[0] + 55, CLOT_AT[1] + 55),
                                                fill=c), RED, 10, 30)
    return im


def leg(work):
    im = base(122)
    outline = [(470, 0), (430, 900), (500, 1700), (520, 2250), (420, 2400), (900, 2420), (860, 2250), (880, 1700),
               (980, 900), (970, 0)]
    im = neon(im, lambda d, c, w: d.line(outline, fill=c, width=w, joint='curve'), CYAN, 12)
    im = neon(im, lambda d, c, w: [d.line([(700, 0), (690, 1000)], fill=c, width=w * 3),
                                   d.line([(690, 1050), (700, 2100)], fill=c, width=w * 2)], (200, 220, 235), 8, 18)  # bones
    im = neon(im, lambda d, c, w: d.line([(720, 0), (735, 900), (750, 1700), (740, 2150)], fill=c, width=w * 2,
                                         joint='curve'), BLUE, 10, 20)
    return im


def clot_png(work):
    S = 260; g = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    d.ellipse((40, 40, S - 40, S - 40), fill=RED + (200,)); g = g.filter(ImageFilter.GaussianBlur(26))
    d = ImageDraw.Draw(g)
    d.ellipse((85, 75, S - 80, S - 70), fill=(200, 20, 30, 255), outline=(255, 170, 170, 255), width=8)
    d.ellipse((105, 95, 140, 125), fill=(255, 200, 200, 230))
    g.save(Path(work) / 'clot.png')


def paint(work):
    out = Path(work); (out / 'chest').mkdir(parents=True, exist_ok=True); (out / 'leg').mkdir(parents=True, exist_ok=True)
    chest(work).save(out / 'chest/00_open.png'); chest(work, True).save(out / 'chest/01_blocked.png')
    leg(work).save(out / 'leg/00_leg.png'); clot_png(work)


PH = 2560
EPISODE = dict(
    chapter='The Clot',
    title="A Clot Breaks Off in Your Leg. Here's Where It Goes. 🩸 #shorts",
    description=("A blood clot in a deep leg vein (deep vein thrombosis) can break loose and ride the bloodstream "
                 "up through the veins, through the right side of the heart and into the arteries of the lungs, where "
                 "it can get stuck and block blood flow: a pulmonary embolism. According to the CDC, up to 900,000 "
                 "people in the U.S. are affected by these clots each year, and for about a quarter of people with a "
                 "pulmonary embolism, sudden death is the first symptom.\n"
                 "Sudden shortness of breath, chest pain when breathing, a racing heart or coughing up blood are "
                 "emergencies: call your local emergency number.\n"
                 "Sources: NHLBI 'Venous Thromboembolism' (nhlbi.nih.gov); CDC 'Data and Statistics on Venous "
                 "Thromboembolism' (cdc.gov).\n"
                 "Science story, not a challenge, not medical advice.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['blood clot', 'pulmonary embolism', 'deep vein thrombosis', 'dvt', 'human body', 'how the body works',
          'anatomy', 'science', 'shorts'],
    voice='af_heart',
    punch=0.06,
    lines=["A blood clot just broke off deep in your leg.",
           "Now it rides your bloodstream upward, through bigger and bigger veins.",
           "It slips right through the right side of your heart.",
           "Then your heart pumps it straight into your lungs.",
           "The arteries there get narrower and narrower, until it gets stuck.",
           "Blood can't reach that part of your lung. Doctors call it a pulmonary embolism.",
           "In the U.S., up to nine hundred thousand people get clots like this every year."],
    gaps=[0.15, 0.35, 0.35, 0.35, 0.35, 0.4, 0.4],
    display=[(6, 'nine', '900,000'), (6, 'hundred', ''), (6, 'thousand', '')],
    plates=[dict(stages=['chest/00_open.png', 'chest/01_blocked.png'], show=[(0, 0), ('L4.end', 1)]),
            dict(stages=['leg/00_leg.png'])],
    camera=[(0, 740, PH + 1550, 1900), ('L0.end', 740, PH + 1450, 1900), ('L1+0.3', 740, PH + 1350, 2000),
            ('L1.end', 725, PH + 200, 2200), ('L2', 720, 2050, 2200), ('L2.end', 720, 1650, 2000),
            ('L3', 720, 1520, 2000), ('L3.end', 600, 1150, 1900), ('L4', 560, 1100, 1800),
            ('L4.end', 430, 900, 1500), ('L5', 430, 900, 1500), ('L5:pulmonary', 600, 1200, 2300),
            ('L6', 720, 1260, 2450), ('END', 720, 1260, 2450)],
    sprites=[dict(img='clot.png', trail=3, streak=(255, 90, 90),
                  path=[(0, 540, 960, 90, 1.0), ('L4.end', 540, 960, 123, 0.9)])],
    cards=[dict(at=0, until='L1-0.2', text="CLOT", font='AlfaSlabOne-400', size=110, paper=(255, 255, 255),
                ink=(20, 20, 20), tape=False, x=540, y=300, rot=-3)],
    caption=dict(y=0.86),
    stamps=[dict(at='L4:stuck', text='STUCK', size=110, color=(220, 40, 40), x=540, y=330, rot=-6)],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True, ticks=True)),
                         ('L2', 'L5', ['Esus', 'Dm9'], dict(bright=(0.4, 0.6), pulse=True, ticks=True)),
                         ('L5', 'END', ['Fmaj7', 'Am9'], dict(bright=(0.4, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L4:stuck', 'impact', dict(level=0.5))]),
)
