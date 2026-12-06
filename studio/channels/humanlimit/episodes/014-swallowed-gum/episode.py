"""HUMAN LIMIT #014 — PATH format: where a swallowed piece of gum goes (X-ray look on dark navy, numpy + Pillow).
World = two plates: plate 0 = head profile, oesophagus and stomach; plate 1 = small intestine coils and the large
intestine. A glowing pink gum sprite stays at screen centre while the camera chases it along the route.
Facts: Mayo Clinic 'Swallowing gum: Is it harmful?' (the body can't digest gum, but it does not stay in the stomach –
it moves relatively intact through the digestive system and leaves in stool; on very rare occasions large amounts plus
constipation have blocked intestines in children); Cleveland Clinic 'What happens when you swallow gum?' (the 7-year
claim is false; gum base is synthetic and nondigestible and does not break down; it comes out about 40 hours later,
whole; swallowing it repeatedly, e.g. daily, can cause an intestinal blockage).
Science story, not medical advice."""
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


def gum_png(work):
    S = 260; g = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    d.ellipse((30, 40, S - 30, S - 40), fill=PINK + (190,)); g = g.filter(ImageFilter.GaussianBlur(26))
    d = ImageDraw.Draw(g)
    blob = bag(130, 130, 78, 58, 0.3, 40)
    d.polygon(blob, fill=(255, 120, 200, 255), outline=(255, 220, 240, 255), width=7)
    d.ellipse((92, 98, 124, 120), fill=(255, 235, 245, 230))
    g.save(Path(work) / 'gum.png')


def paint(work):
    out = Path(work); (out / 'up').mkdir(parents=True, exist_ok=True); (out / 'low').mkdir(parents=True, exist_ok=True)
    upper().save(out / 'up/00_plain.png'); upper(True).save(out / 'up/01_acid.png')
    lower().save(out / 'low/00_gut.png'); gum_png(work)


PH = 2560


def C(*keys, plates=2):
    """clamp camera keyframes so the 9:16 view never leaves the plates"""
    out = []
    for t, x, y, h in keys:
        hw = h * 9 / 32 + 12
        out.append((t, min(max(x, hw), W - hw), min(max(y, h / 2 + 12), plates * PH - h / 2 - 12), h))
    return out


YEL = dict(font='AlfaSlabOne-400', paper=(255, 214, 40), ink=(20, 20, 20), tape=False)
EPISODE = dict(
    chapter='The Gum',
    title="You Swallowed Your Gum. Here's Where It Goes. 🫧 #shorts",
    description=("Swallowed chewing gum does not stay in your stomach for seven years. Your body can't digest the gum "
                 "base, so stomach acid doesn't break it down – but the gut keeps moving it along: from the stomach "
                 "through the small intestine and the large intestine, and out in the stool, still in one piece. "
                 "Cleveland Clinic puts it at about 40 hours.\n"
                 "Safety (Mayo Clinic, Cleveland Clinic): on rare occasions, large amounts of swallowed gum, especially "
                 "combined with constipation, have blocked the intestines in children, and swallowing gum often can "
                 "cause a blockage – so gum is for chewing, not swallowing.\n"
                 "Sources: Mayo Clinic 'Swallowing gum: Is it harmful?' (mayoclinic.org); Cleveland Clinic 'What "
                 "happens when you swallow gum?' (health.clevelandclinic.org).\n"
                 "Science story, not a challenge, not medical advice.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['swallowed gum', 'gum 7 years myth', 'what happens when you swallow gum', 'digestive system',
          'human body', 'how the body works', 'body facts', 'science', 'shorts'],
    voice='af_heart',
    punch=0.06,
    lines=["You just swallowed your gum.",
           "Stuck for seven years? No. But your body can't digest it either.",
           "It slides down your esophagus, into a pool of stomach acid.",
           "The acid breaks down your food, but the gum stays whole.",
           "So your stomach pushes it on, through the coils of your small intestine.",
           "Then your large intestine moves it along, still in one piece.",
           "About forty hours later, it leaves your body. Completely intact."],
    gaps=[0.15, 0.35, 0.35, 0.35, 0.35, 0.35, 0.4],
    display=[(6, 'forty', '40')],
    plates=[dict(stages=['up/00_plain.png', 'up/01_acid.png'], show=[(0, 0), ('L2:stomach', 1)]),
            dict(stages=['low/00_gut.png'])],
    camera=C((0, 730, 600, 1800), ('L0.end', 720, 680, 1900), ('L1', 710, 760, 2000), ('L1.end', 720, 1250, 2000),
            ('L2', 720, 1300, 2000), ('L2.end', 820, 1720, 1900), ('L3', 820, 1760, 1800), ('L3.end', 1000, 2150, 1900),
            ('L4', 900, PH + 200, 2000), ('L4@0.5', 720, PH + 960, 2100), ('L4.end', 1000, PH + 1600, 2000),
            ('L5', 1060, PH + 1300, 2000), ('L5@0.5', 720, PH + 1000, 2200), ('L5.end', 500, PH + 1600, 2000),
            ('L6', 720, PH + 1560, 2000), ('END', 720, PH + 1560, 2000)),
    sprites=[dict(img='gum.png', trail=3, streak=(255, 120, 200),
                  path=[(0, 540, 960, 0, 1.1), ('L3', 540, 960, 40, 1.0), ('L6', 540, 960, 120, 0.9),
                        ('END', 540, 960, 160, 0.9)])],
    cards=[dict(at=0, until='L1.end', text="7 YEARS?", size=120, x=540, y=1260, rot=-3, **YEL),
           dict(at='L2', until='L2:stomach', text="ESOPHAGUS", size=80, x=540, y=330, rot=-2, **YEL),
           dict(at='L2:stomach', until='L3.end', text="STOMACH", size=80, x=540, y=330, rot=2, **YEL),
           dict(at='L4', until='L4.end', text="SMALL INTESTINE", size=72, x=540, y=330, rot=-2, **YEL),
           dict(at='L5', until='L5.end', text="LARGE INTESTINE", size=72, x=540, y=330, rot=2, **YEL)],
    caption=dict(y=0.86),
    stamps=[dict(at='L6:forty', text='~40 HOURS', size=110, color=(255, 214, 40), x=540, y=360, rot=-6)],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True, ticks=True)),
                         ('L2', 'L5', ['Esus', 'Dm9'], dict(bright=(0.4, 0.6), pulse=True, ticks=True)),
                         ('L5', 'END', ['Fmaj7', 'Am9'], dict(bright=(0.4, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L6:forty', 'impact', dict(level=0.5))]),
)
