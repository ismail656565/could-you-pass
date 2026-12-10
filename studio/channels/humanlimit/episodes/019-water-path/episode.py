"""HUMAN LIMIT #019 — PATH format: where one sip of water goes (X-ray look on dark navy, numpy + Pillow).
World = three plates: 0 = head profile, oesophagus and stomach (painter from 014-swallowed-gum), 1 = small intestine
coils + large intestine (stage 1: water crosses the gut wall into red capillaries), 2 = kidneys, big vessels, ureters
and bladder (stage 1: bladder filling). A glowing blue droplet stays at screen centre while the camera chases it.
Facts: StatPearls 'Physiology, Small Bowel' (about 9 litres of fluid reach the GI tract daily, the small intestine
absorbs 7-8 litres, the colon the rest); Colorado State 'Absorption of Water and Electrolytes' (about 80 % of the fluid
is absorbed before the large intestine; water follows solutes by osmosis into capillary blood); NIDDK 'Your Kidneys &
How They Work' (about a million nephrons per kidney; kidneys filter about 150 quarts of blood a day; only 1-2 quarts
leave as urine, the rest returns to the blood; ureters carry urine to the bladder).
Science story, not a challenge, no hydration advice."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
BG, CYAN, BLUE, PINK, GREEN, ORANGE = (8, 16, 38), (90, 210, 255), (90, 130, 255), (255, 110, 190), (120, 255, 150), (255, 170, 80)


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


def bag(cx, cy, rx, ry, tilt=0.0, n=90):
    pts = []
    for t in np.linspace(0, 2 * math.pi, n):
        r = 1 + 0.10 * math.sin(2 * t + 0.6)
        x, y = rx * r * math.cos(t), ry * r * math.sin(t)
        pts.append((cx + x * math.cos(tilt) - y * math.sin(tilt), cy + x * math.sin(tilt) + y * math.cos(tilt)))
    return pts


def upper(acid=False):
    im = base(141)
    # head profile looking right, mouth open
    head = [(420, 120), (560, 40), (760, 40), (930, 120), (1000, 260), (1080, 330), (1010, 380), (1060, 420),
            (920, 440), (1050, 480), (990, 560), (900, 620), (800, 660), (800, 900)]
    back = [(420, 120), (360, 300), (420, 520), (560, 640), (600, 900)]
    im = neon(im, lambda d, c, w: [d.line(head, fill=c, width=w, joint='curve'), d.line(back, fill=c, width=w, joint='curve')],
              CYAN, 12)
    im = neon(im, lambda d, c, w: [d.line([(780, 140), (850, 260)], fill=c, width=w)], (60, 140, 200), 8, 14)  # eye socket hint
    # throat / oesophagus
    oes = [(860, 430), (760, 520), (700, 700), (700, 1100), (720, 1350)]
    im = neon(im, lambda d, c, w: d.line(oes, fill=c, width=w * 3, joint='curve'), BLUE, 10, 20)
    # stomach
    st = bag(820, 1680, 340, 300, 0.35)
    if acid:
        lay = Image.new('L', im.size, 0); ImageDraw.Draw(lay).polygon(st, fill=150)
        cut = Image.new('L', im.size, 0); ImageDraw.Draw(cut).rectangle((0, 1720, W, H), fill=255)
        m = Image.fromarray(np.minimum(np.asarray(lay), np.asarray(cut)).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10))
        im = Image.composite(Image.new('RGB', im.size, (40, 150, 70)), im, m)
        d = ImageDraw.Draw(im); rng = np.random.default_rng(3)
        for _ in range(40):
            x, y, r = rng.uniform(600, 1050), rng.uniform(1760, 1930), rng.uniform(6, 16)
            d.ellipse((x - r, y - r, x + r, y + r), outline=(180, 255, 190), width=3)
    im = neon(im, lambda d, c, w: d.line(st + [st[0]], fill=c, width=w), ORANGE, 14, 26)
    im = neon(im, lambda d, c, w: d.line([(1080, 1880), (1000, 2150), (900, 2400), (860, H)], fill=c, width=w * 2,
                                         joint='curve'), ORANGE, 10, 20)        # exit to small intestine
    return im


def lower():
    im = base(142)
    # large intestine frame (up right, across, down left)
    colon = [(1180, 1950), (1200, 1200), (1180, 300), (720, 220), (260, 300), (240, 1200), (300, 1900), (600, 2100),
             (720, 2300), (720, H)]
    im = neon(im, lambda d, c, w: d.line(colon, fill=c, width=w * 4, joint='curve'), CYAN, 12, 26)
    # small intestine coils
    pts = [(860, 0)]
    rows = [450, 620, 790, 960, 1130, 1300, 1470, 1640]
    for k, y in enumerate(rows):
        xs = (420, 1000) if k % 2 == 0 else (1000, 420)
        for t in np.linspace(0, 1, 18):
            pts.append((xs[0] + (xs[1] - xs[0]) * t, y + 40 * math.sin(t * math.pi * 3)))
    pts += [(500, 1780), (900, 1880), (1180, 1950)]
    im = neon(im, lambda d, c, w: d.line(pts, fill=c, width=w * 2, joint='curve'), PINK, 8, 18)
    return im



def lower_wet():
    im = lower()
    rng = np.random.default_rng(7)
    def caps(d, c, w):
        for y in (535, 705, 875, 1045, 1215, 1385, 1555):
            for x in np.linspace(470, 950, 7):
                d.line([(x, y - 30), (x + 25, y + 10), (x + 5, y + 50)], fill=c, width=max(3, w // 3), joint='curve')
    im = neon(im, caps, (255, 70, 80), 8, 12)
    d = ImageDraw.Draw(im)
    for _ in range(70):
        x, y, r = rng.uniform(430, 990), rng.uniform(420, 1680), rng.uniform(7, 15)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(120, 200, 255), outline=(220, 245, 255), width=3)
    return im


def kidney_pts(cx, cy, flip):
    pts = []
    for t in np.linspace(0, 2 * math.pi, 120):
        x, y = 190 * math.cos(t), 300 * math.sin(t)
        if flip * x > 0:                                   # notch (hilum) on the inner side
            x -= flip * 110 * math.exp(-(y / 110) ** 2) * (flip * x / 190)
        pts.append((cx + x, cy + y))
    return pts


def kidneys(full=False):
    im = base(151)
    Lk, Rk = kidney_pts(400, 950, 1), kidney_pts(1040, 950, -1)
    im = neon(im, lambda d, c, w: [d.line([(650, 0), (650, 1700)], fill=c, width=w * 3)], (255, 70, 80), 10, 20)   # aorta
    im = neon(im, lambda d, c, w: [d.line([(790, 0), (790, 1700)], fill=c, width=w * 3)], BLUE, 10, 20)           # vena cava
    im = neon(im, lambda d, c, w: [d.line([(650, 900), (530, 930)], fill=c, width=w * 2),
                                   d.line([(650, 900), (910, 930)], fill=c, width=w * 2)], (255, 70, 80), 8, 16)
    for k in (Lk, Rk):
        im = neon(im, lambda d, c, w, k=k: d.line(k + [k[0]], fill=c, width=w), ORANGE, 14, 28)
    d = ImageDraw.Draw(im)
    for cx, s in ((400, 1), (1040, -1)):                  # filter units hint
        for a in np.linspace(-1.2, 1.2, 9):
            x, y = cx - s * 60 + s * 0 + 120 * math.cos(a) * -s, 950 + 220 * math.sin(a)
            d.ellipse((x - 9, y - 9, x + 9, y + 9), outline=(255, 210, 150), width=3)
    ure = [[(500, 1050), (560, 1400), (620, 1800), (660, 2000)], [(940, 1050), (880, 1400), (820, 1800), (780, 2000)]]
    im = neon(im, lambda d, c, w: [d.line(u, fill=c, width=w * 2, joint='curve') for u in ure], CYAN, 8, 16)
    bl = bag(720, 2150, 260, 190, 0.0)
    if full:
        lay = Image.new('L', im.size, 0); ImageDraw.Draw(lay).polygon(bl, fill=170)
        cut = Image.new('L', im.size, 0); ImageDraw.Draw(cut).rectangle((0, 2110, W, H), fill=255)
        m = Image.fromarray(np.minimum(np.asarray(lay), np.asarray(cut)).astype(np.uint8)).filter(ImageFilter.GaussianBlur(8))
        im = Image.composite(Image.new('RGB', im.size, (200, 170, 40)), im, m)
    im = neon(im, lambda d, c, w: d.line(bl + [bl[0]], fill=c, width=w), CYAN, 14, 26)
    return im


def drop_png(work):
    S = 260; g = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    d.ellipse((30, 40, S - 30, S - 20), fill=(80, 170, 255, 190)); g = g.filter(ImageFilter.GaussianBlur(26))
    d = ImageDraw.Draw(g)
    pts = [(130 + 62 * math.sin(t), 150 - 62 * math.cos(t)) for t in np.linspace(-2.2, 2.2, 40)] + [(130, 40)]
    d.polygon(pts, fill=(120, 200, 255, 255), outline=(230, 248, 255, 255), width=7)
    d.ellipse((100, 130, 124, 160), fill=(240, 250, 255, 230))
    g.save(Path(work) / 'drop.png')


def paint(work):
    out = Path(work)
    for s in ('up', 'low', 'kid'): (out / s).mkdir(parents=True, exist_ok=True)
    upper().save(out / 'up/00.png')
    lower().save(out / 'low/00.png'); lower_wet().save(out / 'low/01.png')
    kidneys().save(out / 'kid/00.png'); kidneys(True).save(out / 'kid/01.png')
    drop_png(work)


PH = 2560


def C(*keys, plates=3):
    """clamp camera keyframes so the 9:16 view never leaves the plates"""
    out = []
    for t, x, y, h in keys:
        hw = h * 9 / 32 + 12
        out.append((t, min(max(x, hw), W - hw), min(max(y, h / 2 + 12), plates * PH - h / 2 - 12), h))
    return out


YEL = dict(font='AlfaSlabOne-400', paper=(255, 214, 40), ink=(20, 20, 20), tape=False)
EPISODE = dict(
    chapter='One Sip',
    title="You Drink One Sip of Water. Here's Where It Goes. 💧 #shorts",
    description=("Follow one sip of water: down your esophagus, through your stomach and into the coils of your small "
                 "intestine. That is where most water is absorbed – it follows dissolved salts and nutrients through "
                 "the gut wall into tiny blood vessels (StatPearls: of about 9 litres of fluid that reach the gut each "
                 "day, the small intestine absorbs 7 to 8). Your blood then passes through your kidneys, each with "
                 "about a million filtering units (nephrons). In a single day your kidneys filter about 150 quarts of "
                 "blood, but only about 1 to 2 quarts leave as urine – the rest of the water goes back into your blood. "
                 "Ureters carry the urine down to your bladder.\n"
                 "Sources: NIDDK 'Your Kidneys & How They Work' (niddk.nih.gov); StatPearls 'Physiology, Small Bowel' "
                 "(NCBI Bookshelf); Colorado State University 'Absorption of Water and Electrolytes'.\n"
                 "Science story, not a challenge, not medical or hydration advice.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['where does water go', 'how kidneys work', 'water path', 'small intestine', 'human body',
          'how the body works', 'anatomy', 'body facts', 'science', 'shorts'],
    voice='af_heart',
    punch=0.08,
    lines=["Take a sip of water. Now follow it.",
           "It slides down your esophagus and splashes into your stomach.",
           "Then it moves on, into the coils of your small intestine.",
           "That's where most of the water is pulled through the wall, into your blood.",
           "Your blood carries it to your kidneys. Each has about a million tiny filters.",
           "Each day, they filter about one hundred fifty quarts of blood.",
           "Most of that water goes back into you. Only one to two quarts reach your bladder."],
    gaps=[0.15, 0.35, 0.35, 0.35, 0.35, 0.35, 0.4],
    plates=[dict(stages=['up/00.png']),
            dict(stages=['low/00.png', 'low/01.png'], show=[(0, 0), ('L3:pulled', 1)]),
            dict(stages=['kid/00.png', 'kid/01.png'], show=[(0, 0), ('L6:bladder', 1)])],
    camera=C((0, 900, 500, 1500), ('L0.end', 860, 470, 1600), ('L1', 780, 650, 1800), ('L1@0.6', 720, 1150, 1900),
             ('L1.end', 820, 1700, 1700), ('L2', 1000, 2200, 1800), ('L2@0.5', 860, PH + 400, 1900),
             ('L2.end', 720, PH + 1000, 2200), ('L3', 720, PH + 1000, 2000), ('L3.end', 720, PH + 1100, 1500),
             ('L4', 700, 2 * PH + 600, 1900), ('L4@0.6', 720, 2 * PH + 950, 2200), ('L4.end', 420, 2 * PH + 950, 1300),
             ('L5', 720, 2 * PH + 1000, 2000), ('L5.end', 1000, 2 * PH + 950, 1500),
             ('L6', 720, 2 * PH + 1500, 2000), ('L6@0.6', 720, 2 * PH + 2000, 1700), ('END', 720, 2 * PH + 1800, 2200)),
    sprites=[dict(img='drop.png', trail=3, streak=(120, 200, 255),
                  path=[(0, 540, 960, 0, 1.2), ('L3', 540, 960, 0, 1.0), ('L6', 540, 960, 0, 0.9),
                        ('END', 540, 960, 0, 0.9)])],
    cards=[dict(at=0, until='L1-0.1', text="ONE SIP", size=120, x=540, y=1300, rot=-3, **YEL),
           dict(at='L1:esophagus', until='L1:stomach', text="ESOPHAGUS", size=80, x=540, y=330, rot=-2, **YEL),
           dict(at='L1:stomach', until='L2', text="STOMACH", size=80, x=540, y=330, rot=2, **YEL),
           dict(at='L2', until='L3.end', text="SMALL INTESTINE", size=72, x=540, y=330, rot=-2, **YEL),
           dict(at='L4:kidneys', until='L5', text="KIDNEYS", size=80, x=540, y=330, rot=2, **YEL),
           dict(at='L6:bladder', until='END', text="BLADDER", size=80, x=540, y=330, rot=-2, **YEL)],
    caption=dict(y=0.86),
    stamps=[dict(at='L5:fifty', text='150 QUARTS A DAY', size=84, color=(255, 214, 40), x=540, y=360, rot=-6)],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True, ticks=True)),
                         ('L2', 'L5', ['Esus', 'Dm9'], dict(bright=(0.4, 0.6), pulse=True, ticks=True)),
                         ('L5', 'END', ['Fmaj7', 'Am9'], dict(bright=(0.4, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L5:fifty', 'impact', dict(level=0.5))]),
)
