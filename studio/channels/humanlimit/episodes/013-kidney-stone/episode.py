"""HUMAN LIMIT #013 — SMALL -> HUGE build-up: how a kidney stone grows (X-ray look on dark navy, numpy + Pillow).
World = three plates: plate 0 = kidney close-up, a crystal grows layer by layer (3 stages); plate 1 = kidney,
ureter and bladder, the stone slides into the ureter and gets stuck (pain waves); plate 2 = size range
(grain of sand -> golf ball).
Facts: Mayo Clinic 'Kidney stones – Symptoms & causes' (stones form when urine has more crystal-forming substances
than the fluid can dilute; minerals form crystals and stick together; usually no symptoms until the stone moves
or passes into a ureter, the thin tube to the bladder; sharp pain in the side and back below the ribs that comes in
waves); Cleveland Clinic 'Kidney Stones' (as small as a grain of sand or, rarely, larger than a golf ball; about
1 in 10 people get a kidney stone during their lifetime). Science story, not medical advice."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
BG, CYAN, BLUE, RED, GOLD = (8, 16, 38), (90, 210, 255), (90, 130, 255), (255, 60, 60), (255, 214, 110)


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


def bean(cx, cy, s):
    pts = []
    for t in np.linspace(0, 2 * math.pi, 120):
        x, y = 0.62 * math.cos(t), 1.0 * math.sin(t)
        if x > 0.25: x = 0.25 + (x - 0.25) * (1 - 0.9 * math.exp(-(y / 0.35) ** 2))   # the notch (hilum)
        pts.append((cx + s * x, cy + s * y))
    return pts


def crystal(cx, cy, r, layers, seed):
    rng = np.random.default_rng(seed)
    n = 13
    def poly(rr):
        return [(cx + rr * (0.75 + 0.45 * rng.random()) * math.cos(2 * math.pi * k / n),
                 cy + rr * (0.75 + 0.45 * rng.random()) * math.sin(2 * math.pi * k / n)) for k in range(n)]
    def fn(d, c, w):
        d.polygon(poly(r), fill=(150, 110, 40), outline=c, width=w)
        for i in range(1, layers + 1):
            d.polygon(poly(r * (1 - i / (layers + 1.5))), outline=c, width=max(4, w // 2))
    return fn


KID = (720, 1250)


def kidney_plate(r, layers):
    im = base(130)
    im = neon(im, lambda d, c, w: d.line(bean(*KID, 1050) + [bean(*KID, 1050)[0]], fill=c, width=w), CYAN, 14)
    def inner(d, c, w):
        for k in range(7):
            a = -1.2 + k * 0.4
            x0, y0 = KID[0] + 180, KID[1] + 120 * a
            d.line([(x0, y0), (KID[0] - 230 + 40 * abs(a), KID[1] + 560 * a)], fill=c, width=w)
    im = neon(im, inner, (60, 120, 190), 8, 14)
    im = neon(im, lambda d, c, w: d.line([(KID[0] + 300, KID[1]), (1440, KID[1] + 120)], fill=c, width=w * 2), BLUE, 10, 18)
    im = neon(im, crystal(KID[0] - 60, KID[1] + 80, r, layers, 7), GOLD, 10, 34)
    return im


URE = [(640, 880), (700, 1150), (690, 1450), (720, 1750), (720, 1980)]


def tract_plate(stage):
    im = base(131)
    im = neon(im, lambda d, c, w: d.line(bean(440, 650, 520) + [bean(440, 650, 520)[0]], fill=c, width=w), CYAN, 12)
    im = neon(im, lambda d, c, w: d.line([(560, 650), (640, 880)] + URE, fill=c, width=w, joint='curve'), BLUE, 12, 20)
    im = neon(im, lambda d, c, w: d.ellipse((470, 1980, 970, 2380), outline=c, width=w), CYAN, 12)   # bladder
    pos = [(400, 700), (690, 1400), (690, 1400)][stage]
    if stage == 2:
        for k, rr in enumerate((180, 300, 430)):
            im = neon(im, lambda d, c, w, rr=rr: d.ellipse((pos[0] - rr, pos[1] - rr, pos[0] + rr, pos[1] + rr),
                                                           outline=c, width=w), RED, 10 - 2 * k, 24)
    im = neon(im, crystal(*pos, 60, 2, 9), GOLD, 8, 26)
    return im


def size_plate(stage):
    im = base(132)
    im = neon(im, crystal(720, 700, 22, 0, 11), GOLD, 6, 20)                       # grain of sand
    if stage:
        def ball(d, c, w):
            d.ellipse((290, 1050, 1150, 1910), fill=(120, 90, 35), outline=c, width=w)
            rng = np.random.default_rng(3)
            for _ in range(60):
                a, rr = rng.uniform(0, 2 * math.pi), 380 * math.sqrt(rng.random())
                x, y = 720 + rr * math.cos(a), 1480 + rr * math.sin(a)
                d.ellipse((x - 14, y - 14, x + 14, y + 14), outline=c, width=4)
        im = neon(im, ball, GOLD, 10, 30)
    return im


def paint(work):
    out = Path(work)
    for sub in ('kid', 'tract', 'size'): (out / sub).mkdir(parents=True, exist_ok=True)
    for i, (r, l) in enumerate(((70, 0), (180, 3), (300, 6))):
        kidney_plate(r, l).save(out / f'kid/{i:02d}.png')
    for i in range(3): tract_plate(i).save(out / f'tract/{i:02d}.png')
    for i in range(2): size_plate(i).save(out / f'size/{i:02d}.png')


P1, P2 = 2560, 5120
EPISODE = dict(
    chapter='The Kidney Stone',
    title="A Kidney Stone Starts as One Tiny Crystal. Then It Grows. 💎 #shorts",
    description=("A kidney stone starts when your urine carries more crystal-forming minerals than its water can "
                 "dilute. Crystals form and stick together, layer after layer. Often you feel nothing – until the "
                 "stone moves into a ureter, the thin tube to the bladder. If it gets stuck there, it causes sharp "
                 "pain in the side and back, below the ribs, that comes in waves. Stones can be as small as a grain "
                 "of sand or, rarely, larger than a golf ball. About 1 in 10 people get a kidney stone during their "
                 "lifetime.\n"
                 "Sources: Mayo Clinic 'Kidney stones – Symptoms & causes' (mayoclinic.org); Cleveland Clinic "
                 "'Kidney Stones' (clevelandclinic.org).\n"
                 "Science story, not a challenge, not medical advice. Severe pain, fever or blood in the urine: see a "
                 "doctor.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['kidney stone', 'kidney stones', 'how kidney stones form', 'human body', 'how the body works', 'anatomy',
          'science', 'shorts'],
    voice='af_heart',
    punch=0.08,
    lines=["A tiny crystal just formed inside your kidney.",
           "Too many minerals, too little water. More crystals stick to it. Layer after layer.",
           "And for a long time, you feel nothing at all.",
           "Then it breaks loose and slides into the ureter, the thin tube to your bladder.",
           "It gets stuck. Sharp pain hits your side and back, in waves.",
           "Some stones stay as small as a grain of sand. Rarely, one grows bigger than a golf ball.",
           "About one in ten people will get a kidney stone in their lifetime."],
    gaps=[0.15, 0.35, 0.35, 0.35, 0.35, 0.4, 0.4],
    display=[(6, 'one', '1'), (6, 'ten', '10')],
    plates=[dict(stages=['kid/00.png', 'kid/01.png', 'kid/02.png'],
                 show=[(0, 0), ('L1:more', 1), ('L1:layer#2', 2)]),
            dict(stages=['tract/00.png', 'tract/01.png', 'tract/02.png'],
                 show=[(0, 0), ('L3:slides', 1), ('L4', 2)]),
            dict(stages=['size/00.png', 'size/01.png'], show=[(0, 0), ('L5:rarely', 1)])],
    camera=[(0, 660, 1300, 2000), ('L0.end', 680, 1300, 2100), ('L1', 680, 1300, 1900), ('L1.end', 700, 1280, 2300),
            ('L2', 720, 1280, 2500), ('L2.end', 720, 1280, 2560),
            ('L3', 560, P1 + 800, 1500), ('L3:slides', 640, P1 + 1100, 1700), ('L3.end', 690, P1 + 1300, 1500),
            ('L4', 690, P1 + 1400, 1300), ('L4.end', 720, P1 + 1300, 2300),
            ('L5', 720, P2 + 800, 1300), ('L5:rarely', 720, P2 + 1250, 2200), ('L6', 720, P2 + 1280, 2500),
            ('END', 720, P2 + 1280, 2560)],
    cards=[dict(at=0, until='L1-0.2', text="CRYSTAL", font='AlfaSlabOne-400', size=110, paper=(255, 255, 255),
                ink=(20, 20, 20), tape=False, x=540, y=300, rot=-3),
           dict(at='L5', until='L5:rarely', text="GRAIN OF SAND", font='AlfaSlabOne-400', size=80,
                paper=(255, 255, 255), ink=(20, 20, 20), tape=False, x=540, y=260, rot=-2),
           dict(at='L5:rarely', until='L6', text="GOLF BALL", font='AlfaSlabOne-400', size=90,
                paper=(255, 255, 255), ink=(20, 20, 20), tape=False, x=540, y=260, rot=2)],
    caption=dict(y=0.86),
    stamps=[dict(at='L4', until='L5', text='STUCK', size=110, color=(220, 40, 40), x=540, y=330, rot=-6)],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True, ticks=True)),
                         ('L2', 'L5', ['Esus', 'Dm9'], dict(bright=(0.4, 0.6), pulse=True, ticks=True)),
                         ('L5', 'END', ['Fmaj7', 'Am9'], dict(bright=(0.4, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[]),
)
