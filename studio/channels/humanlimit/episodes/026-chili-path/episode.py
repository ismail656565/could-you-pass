"""HUMAN LIMIT #026 — PATH format: where the burn of one hot chili goes (X-ray look on dark navy, numpy + Pillow).
World = three plates: 0 = head profile, oesophagus and stomach (painter from 019-water-path; stage 1: tongue alarm glow),
1 = liver with the portal vein (stage 1: capsaicin broken into fragments), 2 = intestines down to the exit
(stage 1: heat sensors light up along the lower gut). A glowing chili stays at screen centre while the camera chases it.
Facts: Frias & Merighi 2016 'Capsaicin, Nociception and Pain' (PMC4882656 / Molecules) and Sun et al. 2016 Nutrients
(PMC6273518): TRPV1 is activated by capsaicin and by noxious heat above about 43 °C; Sun et al.: capsaicin is passively
absorbed with >80 % efficiency in the stomach and upper small intestine; PMC10609899: 50-90 % absorbed in the stomach,
first-pass metabolism in the liver by cytochrome P450; Chan et al. 2003 (Lancet) TRPV1 sensory fibres in human rectum.
Science story, not a challenge, no eating or medical advice."""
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





RED, FIRE = (255, 60, 50), (255, 150, 40)


def upper_fire():
    im = upper()
    def flames(d, c, w):
        for k, (x, y, h) in enumerate(((1090, 470, 260), (1190, 430, 360), (1290, 480, 230), (1220, 560, 180))):
            fl = [(x - 60 + 120 * t + 18 * math.sin(t * 9), y - h * math.sin(t * math.pi) ** 0.7) for t in np.linspace(0, 1, 30)]
            d.line(fl + [fl[0]], fill=c, width=w, joint='curve')
    im = neon(im, flames, FIRE, 10, 22)
    im = neon(im, lambda d, c, w: d.line([(900, 440), (1040, 455)], fill=c, width=w * 2), RED, 10, 20)   # tongue
    return im


def liver(broken=False):
    im = base(161)
    lv = [(220, 900), (520, 640), (900, 560), (1260, 640), (1300, 860), (1120, 1150), (760, 1380), (420, 1400), (220, 1200)]
    im = neon(im, lambda d, c, w: d.line(lv + [lv[0]], fill=c, width=w, joint='curve'), (200, 90, 60), 16, 30)
    im = neon(im, lambda d, c, w: d.line([(760, H), (760, 2000), (720, 1600), (700, 1200)], fill=c, width=w * 3,
                                         joint='curve'), BLUE, 10, 20)          # portal vein from the gut
    im = neon(im, lambda d, c, w: [d.line([(700, 1200), (x, y)], fill=c, width=max(3, w // 2))
                                   for x, y in ((420, 1000), (560, 820), (820, 800), (1050, 900))], BLUE, 8, 14)
    im = neon(im, lambda d, c, w: d.line(bag(560, 1470, 90, 60, 0.4) + [bag(560, 1470, 90, 60, 0.4)[0]], fill=c, width=w),
              GREEN, 8, 16)                                                     # gallbladder hint
    if broken:
        d = ImageDraw.Draw(im); rng = np.random.default_rng(11)
        for _ in range(60):
            x, y, r = rng.uniform(380, 1150), rng.uniform(760, 1250), rng.uniform(6, 14)
            d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 120, 60), outline=(255, 220, 160), width=3)
    return im


def lower_hot():
    im = lower()
    colon = [(1180, 1950), (1200, 1200), (1180, 300), (720, 220), (260, 300), (240, 1200), (300, 1900), (600, 2100),
             (720, 2300), (720, H)]
    def sensors(d, c, w):
        for (x0, y0), (x1, y1) in zip(colon[4:], colon[5:]):
            for t in np.linspace(0, 1, 5):
                x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
                d.ellipse((x - 16, y - 16, x + 16, y + 16), outline=c, width=w)
    im = neon(im, sensors, RED, 8, 18)
    return im


def chili_png(work):
    S = 340; g = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    d.ellipse((50, 50, S - 50, S - 50), fill=(255, 80, 40, 170)); g = g.filter(ImageFilter.GaussianBlur(30))
    d = ImageDraw.Draw(g)
    top = [(110 + 150 * t + 40 * math.sin(t * math.pi), 110 + 130 * t + 30 * t * t) for t in np.linspace(0, 1, 24)]
    bot = [(x - 34 * (1 - t) - 4, y + 50 * (1 - t) + 4) for t, (x, y) in zip(np.linspace(0, 1, 24), top)]
    d.polygon(top + bot[::-1], fill=(235, 35, 35, 255), outline=(255, 210, 190, 255), width=6)
    d.line([(100, 125), (92, 80), (125, 55)], fill=(80, 200, 90, 255), width=16, joint='curve')
    d.line([(130, 140), (190, 175)], fill=(255, 190, 180, 230), width=8)
    g.save(Path(work) / 'chili.png')


def paint(work):
    out = Path(work)
    for s in ('up', 'liv', 'low'): (out / s).mkdir(parents=True, exist_ok=True)
    upper().save(out / 'up/00.png'); upper_fire().save(out / 'up/01.png')
    liver().save(out / 'liv/00.png'); liver(True).save(out / 'liv/01.png')
    lower().save(out / 'low/00.png'); lower_hot().save(out / 'low/01.png')
    chili_png(work)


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
    chapter='One Hot Chili',
    title="You Eat a Hot Chili. Here's Where the Burn Goes. 🌶️ #shorts",
    description=("Follow the burn of one hot chili. Its capsaicin switches on TRPV1, the same nerve sensor that "
                 "normally fires at painful heat above about 43 °C (109 °F) – so your mouth reports fire although "
                 "nothing is actually hot. Most of the capsaicin is absorbed in your stomach and upper small intestine "
                 "(studies report 50 to more than 80–90 %), and your liver breaks it down with its cytochrome P450 "
                 "enzymes. Some passes on through the gut – and TRPV1 sensors also sit in the lower gut, all the way "
                 "to the rectum, which is why the burn can return.\n"
                 "Sources: Frias & Merighi 2016, 'Capsaicin, Nociception and Pain', Molecules (PMC4882656); "
                 "Sun et al. 2016, 'Dietary Capsaicin Protects Cardiometabolic Organs from Dysfunction', Nutrients "
                 "(PMC6273518); capsaicin pharmacology review, PMC10609899; Chan et al. 2003, 'Sensory fibres "
                 "expressing capsaicin receptor TRPV1 in patients with rectal hypersensitivity and faecal urgency', "
                 "The Lancet.\n"
                 "Science story, not a challenge – no eating challenge, not medical advice.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['capsaicin', 'why chili burns', 'spicy food', 'trpv1', 'human body', 'how the body works',
          'digestion', 'body facts', 'science', 'shorts'],
    voice='af_heart',
    punch=0.08,
    lines=["You bite a hot chili.",
           "Its capsaicin trips the heat sensors on your tongue. The ones that fire at forty-three degrees.",
           "But nothing is really hot. It's a fake fire alarm.",
           "It slides down into your stomach. Most of it is absorbed here and just past it.",
           "Your blood carries it to your liver, which breaks it down.",
           "But some slips on through your gut. And the same heat sensors line the way to the exit.",
           "So the fake fire can strike twice."],
    display=[(1, 'forty-three', '43'), (1, 'degrees.', '°C.')],
    gaps=[0.15, 0.35, 0.35, 0.35, 0.35, 0.35, 0.4],
    plates=[dict(stages=['up/00.png', 'up/01.png'], show=[(0, 1), ('L3', 0)]),
            dict(stages=['liv/00.png', 'liv/01.png'], show=[(0, 0), ('L4:breaks', 1)]),
            dict(stages=['low/00.png', 'low/01.png'], show=[(0, 0), ('L5:same', 1)])],
    camera=C((0, 960, 520, 1400), ('L0.end', 960, 480, 1300), ('L1', 960, 470, 1200), ('L1.end', 900, 500, 1500),
             ('L2', 900, 520, 1700), ('L2.end', 820, 700, 1900),
             ('L3', 760, 1100, 1900), ('L3@0.5', 820, 1650, 1600), ('L3.end', 820, 1800, 1800),
             ('L4', 760, PH + 1000, 2000), ('L4@0.6', 760, PH + 1000, 1600), ('L4.end', 760, PH + 1050, 1800),
             ('L5', 720, 2 * PH + 1000, 2200), ('L5@0.6', 720, 2 * PH + 1800, 2000), ('L5.end', 720, 2 * PH + 2050, 1700),
             ('L6', 720, 2 * PH + 2050, 1600), ('END', 720, 2 * PH + 1900, 2100)),
    sprites=[dict(img='chili.png', trail=3, streak=(255, 120, 60),
                  path=[(0, 620, 1180, -20, 1.9), ('L0.end', 560, 1000, 0, 1.3), ('L1', 540, 960, 0, 1.0), ('L4', 540, 960, 0, 0.9),
                        ('END', 540, 960, 0, 0.9)])],
    cards=[dict(at=0, until='L1-0.1', text="FAKE HEAT", size=120, x=540, y=1440, rot=-3, **YEL),
           dict(at='L1', until='L3', text="TONGUE", size=80, x=540, y=330, rot=-2, **YEL),
           dict(at='L3', until='L4', text="STOMACH", size=80, x=540, y=330, rot=2, **YEL),
           dict(at='L4', until='L5', text="LIVER", size=80, x=540, y=330, rot=-2, **YEL),
           dict(at='L5:exit', until='END', text="THE EXIT", size=80, x=540, y=330, rot=2, **YEL)],
    caption=dict(y=0.86),
    stamps=[dict(at='L1:forty', text='43 °C ALARM', size=84, color=(255, 214, 40), x=540, y=1350, rot=-6, until='L3')],
    music=dict(sections=[(0, 'L3', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True, ticks=True)),
                         ('L3', 'L5', ['Esus', 'Dm9'], dict(bright=(0.4, 0.55), pulse=True, ticks=True)),
                         ('L5', 'END', ['Fmaj7', 'Am9'], dict(bright=(0.45, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L6:twice', 'impact', dict(level=0.55))]),
)
