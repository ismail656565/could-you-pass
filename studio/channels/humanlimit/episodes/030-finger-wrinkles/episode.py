"""HUMAN LIMIT #030 — CHECK YOURSELF #2: bath fingers. The wrinkles are not soaked skin – your nerves switch them on.
Stages of one plate (glowing X-ray look on navy): a huge wrinkled fingertip with water drops (frame 0), the nerve
lighting up into the fingertip, a cross-section where the blood vessels under the skin narrow and the skin is pulled
into folds, a finger with a damaged nerve that stays smooth, wrinkled fingers holding wet marbles, then smooth vs
wrinkled fingertip with a question mark.
Facts: Smithsonian Magazine 'Ask Smithsonian: Why do we get prune fingers?' (involuntary reaction of the sympathetic
nervous system, not osmosis; blood vessels under the skin constrict; studies since the 1930s: fingers with damaged nerves
did not wrinkle; Newcastle study: wrinkled fingers moved wet marbles more efficiently; 2014 Max Delbrück Center study:
no difference; still debated); Newcastle University press release 2013 (blood vessels constrict, controlled by the
autonomic nervous system; Kareklas, Nettle & Smulders, Biology Letters: wrinkled fingers faster with wet marbles);
PubMed 24416318 (Haseleu et al. 2014, PLoS One: wrinkles do not affect dexterity with wet objects);
PubMed 907018 (finger wrinkling test used in peripheral nerve injury). Only observing."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
BG, CYAN, BLUE, PINK, GREEN, ORANGE, YELL = (8, 16, 38), (90, 210, 255), (90, 130, 255), (255, 110, 190), (120, 255, 150), (255, 170, 80), (255, 236, 170)


def base(seed):
    rng = np.random.default_rng(seed)
    y = np.linspace(-1, 1, H)[:, None, None]; x = np.linspace(-1, 1, W)[None, :, None]
    a = np.array(BG, np.float32)[None, None] * (1.25 - 0.35 * np.hypot(x, y)) + rng.normal(0, 3, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGB')


def neon(im, fn, col, w=14, blur=24, k=0.8):
    g = Image.new('RGB', im.size, (0, 0, 0)); fn(ImageDraw.Draw(g), col, w * 3)
    g = g.filter(ImageFilter.GaussianBlur(blur))
    out = Image.fromarray(np.clip(np.asarray(im, np.int16) + np.asarray(g, np.int16) * k, 0, 255).astype(np.uint8))
    fn(ImageDraw.Draw(out), tuple(min(255, c + 90) for c in col), w)
    return out



FX, FTOP, FW = 720, 620, 760          # fingertip: centre x, top y, width


def finger_outline(x=FX, top=FTOP, w=FW, bottom=H + 100):
    r = w / 2
    pts = [(x - r, bottom), (x - r, top + r)]
    pts += [(x + r * math.cos(t), top + r - r * math.sin(t)) for t in np.linspace(math.pi, 0, 50)]
    pts += [(x + r, bottom)]
    return pts


def fingertip(im, wrinkled=True, x=FX, top=FTOP, w=FW, col=CYAN, nail=True):
    pts = finger_outline(x, top, w)
    lay = Image.new('L', im.size, 0); ImageDraw.Draw(lay).polygon(pts, fill=110)
    im = Image.composite(Image.new('RGB', im.size, (40, 90, 150)), im, lay.filter(ImageFilter.GaussianBlur(10)))
    im = neon(im, lambda d, c, ww: d.line(pts, fill=c, width=ww, joint='curve'), col, 16, 30)
    r = w / 2
    if wrinkled:
        for k in range(9):
            y = top + r * 0.55 + k * w * 0.13
            half = r * (0.82 if k > 1 else 0.62)
            amp = w * 0.022
            p = [(x + t, y + amp * math.sin(t / (w * 0.05)) + 8 * math.sin(k + t / 90)) for t in np.linspace(-half, half, 60)]
            im = neon(im, lambda d, c, ww, p=p: d.line(p, fill=c, width=ww, joint='curve'), ORANGE, 11, 16, 0.9)
    else:
        for k in range(5):                                                      # soft fingerprint arcs only
            rr = w * (0.12 + 0.06 * k)
            im = neon(im, lambda d, c, ww, rr=rr: d.arc((x - rr, top + r * 1.3 - rr, x + rr, top + r * 1.3 + rr), 200, 340, fill=c, width=ww), BLUE, 6, 10, 0.6)
    return im


def drops(im, pts):
    for x, y, s in pts:
        im = neon(im, lambda d, c, w, x=x, y=y, s=s: d.polygon([(x, y - 70 * s), (x - 40 * s, y), (x, y + 40 * s), (x + 40 * s, y)], outline=c, width=w), CYAN, 8, 14, 0.8)
        im = neon(im, lambda d, c, w, x=x, y=y, s=s: d.ellipse((x - 40 * s, y - 32 * s, x + 40 * s, y + 42 * s), outline=c, width=w), CYAN, 8, 14, 0.8)
    return im


def nerve_line(x=FX, top=FTOP, w=FW, cut=False):
    p = [(x - 60, H), (x - 30, 1900), (x + 20, 1500), (x - 20, 1200), (x + 10, top + w * 0.45)]
    branches = [[(x + 10, top + w * 0.6), (x - 200, top + w * 0.35)], [(x + 10, top + w * 0.6), (x + 220, top + w * 0.38)],
                [(x - 20, 1200), (x - 230, 1060)], [(x - 20, 1200), (x + 210, 1080)]]
    return p, branches


def tip_scene(wr=True, nerve=False, cut=False):
    im = base(300 + wr)
    im = fingertip(im, wr)
    if nerve:
        p, br = nerve_line()
        if cut:
            p = p[:3]
            im = neon(im, lambda d, c, w: d.line(p, fill=c, width=w, joint='curve'), YELL, 14, 26, 1.0)
            cx, cy = p[-1]
            im = neon(im, lambda d, c, w: (d.line([(cx - 90, cy - 90), (cx + 90, cy + 90)], fill=c, width=w), d.line([(cx - 90, cy + 90), (cx + 90, cy - 90)], fill=c, width=w)), (255, 60, 60), 22, 30, 1.2)
        else:
            im = neon(im, lambda d, c, w: d.line(p, fill=c, width=w, joint='curve'), YELL, 14, 26, 1.2)
            for b in br: im = neon(im, lambda d, c, w, b=b: d.line(b, fill=c, width=w), YELL, 9, 20, 1.0)
            for x, y in [p[-1]] + [b[-1] for b in br]:
                im = neon(im, lambda d, c, w, x=x, y=y: d.ellipse((x - 26, y - 26, x + 26, y + 26), fill=c), (255, 250, 200), 4, 40, 1.3)
    else:
        im = drops(im, [(300, 520, 1.3), (1150, 760, 1.0), (980, 360, 0.8), (260, 1250, 0.9)])
    return im


def section():
    """cross-section of the fingertip pad: skin surface folded on top, narrowed blood vessels below, nerve fibre"""
    im = base(310)
    surf = [(x, 980 + 110 * math.sin(x / 120)) for x in np.linspace(-40, W + 40, 120)]
    lay = Image.new('L', im.size, 0); ImageDraw.Draw(lay).polygon(surf + [(W + 40, 2300), (-40, 2300)], fill=90)
    im = Image.composite(Image.new('RGB', im.size, (60, 70, 140)), im, lay.filter(ImageFilter.GaussianBlur(8)))
    im = neon(im, lambda d, c, w: d.line(surf, fill=c, width=w, joint='curve'), CYAN, 18, 30)
    for k in range(10):                                                         # arrows: skin pulled down in the valleys
        x = 120 * math.pi * (2 * k + 1.5) / 2
        if 60 < x < W - 60:
            y = 980 + 110 * math.sin(x / 120) + 70
            im = neon(im, lambda d, c, w, x=x, y=y: (d.line([(x, y), (x, y + 150)], fill=c, width=w), d.polygon([(x - 34, y + 130), (x + 34, y + 130), (x, y + 190)], fill=c)), YELL, 9, 16, 0.9)
    for y0 in (1500, 1850):                                                     # vessels: wide on the left, squeezed on the right
        top = [(x, y0 - (90 if x < 520 else 36 if x > 760 else 90 - (x - 520) * 54 / 240)) for x in np.linspace(0, W, 80)]
        bot = [(x, y0 + (90 if x < 520 else 36 if x > 760 else 90 - (x - 520) * 54 / 240)) for x in np.linspace(W, 0, 80)]
        l2 = Image.new('L', im.size, 0); ImageDraw.Draw(l2).polygon(top + bot, fill=170)
        im = Image.composite(Image.new('RGB', im.size, (200, 50, 110)), im, l2.filter(ImageFilter.GaussianBlur(6)))
        im = neon(im, lambda d, c, w, top=top: d.line(top, fill=c, width=w, joint='curve'), PINK, 10, 20)
        im = neon(im, lambda d, c, w, bot=bot: d.line(bot, fill=c, width=w, joint='curve'), PINK, 10, 20)
    nerve = [(-40, 2150), (500, 2080), (900, 2150), (W + 40, 2060)]
    im = neon(im, lambda d, c, w: d.line(nerve, fill=c, width=w, joint='curve'), YELL, 12, 24, 1.1)
    for x in (640, 900, 1150):
        im = neon(im, lambda d, c, w, x=x: d.line([(x, 2120), (x, 1900)], fill=c, width=w), YELL, 7, 16, 0.9)
    return im


def marbles():
    im = base(320)
    for x, top, w in ((470, 900, 420), (930, 820, 420)):
        im = fingertip(im, True, x, top, w, nail=False)
    for x, y, r in ((700, 760, 150), (300, 540, 110), (1130, 520, 120), (760, 360, 90)):
        im = neon(im, lambda d, c, w, x=x, y=y, r=r: d.ellipse((x - r, y - r, x + r, y + r), outline=c, width=w), GREEN, 14, 26, 1.0)
        im = neon(im, lambda d, c, w, x=x, y=y, r=r: d.arc((x - r * 0.6, y - r * 0.6, x + r * 0.3, y + r * 0.3), 190, 260, fill=c, width=w), (230, 255, 230), 8, 12, 0.9)
    im = drops(im, [(560, 1000, 0.7), (1040, 980, 0.6)])
    return im


def compare():
    im = base(330)
    im = fingertip(im, False, 400, 900, 520)
    im = fingertip(im, True, 1040, 900, 520)
    im = neon(im, lambda d, c, w: d.arc((620, 240, 820, 440), 180, 400, fill=c, width=w), YELL, 22, 30, 1.0)
    im = neon(im, lambda d, c, w: d.line([(720, 440), (720, 540)], fill=c, width=w), YELL, 22, 30, 1.0)
    im = neon(im, lambda d, c, w: d.ellipse((700, 610, 740, 650), fill=c), YELL, 10, 30, 1.0)
    return im


def paint(work):
    out = Path(work)
    tip_scene(True).save(out / 'tip.png')
    tip_scene(True, nerve=True).save(out / 'nerve.png')
    section().save(out / 'section.png')
    tip_scene(False, nerve=True, cut=True).save(out / 'cut.png')
    marbles().save(out / 'marbles.png')
    compare().save(out / 'compare.png')


YEL = dict(font='AlfaSlabOne-400', paper=(255, 214, 40), ink=(20, 20, 20), tape=False)
EPISODE = dict(
    chapter='Why Your Fingers Wrinkle',
    title="Your Fingers Don't Wrinkle Because They're Soaked. 🛁 #shorts",
    description=("Your fingertips wrinkle in the bath – but not simply because the skin soaks up water. The wrinkling is "
                 "an involuntary reaction controlled by your nervous system: the blood vessels under the skin of the "
                 "fingertips narrow, and the skin is pulled into folds. Doctors have known for decades that fingers "
                 "whose nerves are damaged often do not wrinkle in water. Why we have it is still debated: a 2013 study "
                 "(Kareklas, Nettle & Smulders, Biology Letters) found people moved wet marbles faster with wrinkled "
                 "fingers; a 2014 study (Haseleu et al., PLoS One) found no such difference.\n"
                 "Sources: Smithsonian Magazine, 'Why do we get prune fingers?'; Newcastle University press office (2013); "
                 "PubMed 24416318.\n"
                 "Science story, not a challenge, not medical advice.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['wrinkly fingers', 'prune fingers', 'bath fingers', 'nervous system', 'human body', 'body facts',
          'science', 'why do fingers wrinkle', 'shorts'],
    voice='af_heart',
    punch=0.08,
    lines=["Your fingers wrinkle in the bath. It's not the water.",
           "Your nerves switch it on.",
           "Signals from your nervous system squeeze the blood vessels in your fingertips.",
           "The skin gets pulled in, into folds.",
           "Doctors noticed: when a finger's nerve is damaged, it often stays smooth.",
           "Why? One study found wrinkled fingers grip wet marbles faster. Another didn't. Scientists still argue."],
    gaps=[0.15, 0.3, 0.4, 0.35, 0.4, 0.45],
    tail=1.0,
    plates=[dict(stages=['tip.png', 'nerve.png', 'section.png', 'cut.png', 'marbles.png', 'compare.png'],
                 show=[(0, 0), ('L1', 1), ('L2', 2), ('L4', 3), ('L5', 4), ('L5:another', 5)])],
    camera=[(0, 720, 1160, 2300), ('L0.end', 720, 1150, 2100),
            ('L1', 720, 1300, 2450), ('L1.end', 720, 1250, 2200),
            ('L2', 720, 1500, 2300), ('L2.end', 720, 1700, 1900),
            ('L3', 720, 1250, 1800), ('L3.end', 720, 1150, 1600),
            ('L4', 720, 1300, 2450), ('L4.end', 720, 1250, 2200),
            ('L5', 720, 1180, 2300), ('L5:another', 720, 1240, 2450), ('END', 720, 1200, 2250)],
    cards=[dict(at=0, until='L1', text="NOT THE WATER", size=88, x=540, y=300, rot=-3, **YEL),
           dict(at='L1', until='L2', text="NERVES", size=120, x=540, y=300, rot=2, **YEL),
           dict(at='L4', until='L5', text="STAYS SMOOTH", size=88, x=540, y=300, rot=-2, **YEL)],
    caption=dict(y=0.86),
    music=dict(sections=[(0, 'L2', ['Cmaj9', 'Am9'], dict(bright=(0.4, 0.5), pulse=True, ticks=True)),
                         ('L2', 'L5', ['Esus', 'Dm9'], dict(bright=(0.4, 0.6), pulse=True, ticks=True)),
                         ('L5', 'END', ['Fmaj7', 'Am9'], dict(bright=(0.45, 0.35), gain=(1, 0.0), plucks=0.4))],
               events=[('L1', 'impact', dict(level=0.5)), ('L3', 'whoosh', dict(level=0.4))]),
)
