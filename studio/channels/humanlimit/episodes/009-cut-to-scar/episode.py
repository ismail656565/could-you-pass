"""HUMAN LIMIT #009 — How a cut becomes a scar (stylised X-ray / thermal skin cross-section, numpy + Pillow; no blood).
Facts (StatPearls 'Wound Healing Phases', NCBI NBK470443; Wikipedia 'Scar' / 'Wound healing'): healing runs in
overlapping phases – haemostasis (platelets form a plug within minutes), inflammation (white blood cells clear debris
and bacteria, roughly the first days), proliferation (fibroblasts lay down new collagen, about day 4 to 3 weeks),
remodelling (months, up to a year or more). Scar tissue reaches at best about 80 % of the tensile strength of unwounded
skin, its collagen lies in parallel bundles instead of a basket weave, and it has no hair follicles or sweat glands.
Science story only, no advice."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1440, 2560
FONT = str(Path(__file__).resolve().parents[4] / 'fonts' / 'Anton-400.woff')
NAVY = (8, 14, 32)
BLUE, HOT, GOLD, WHITE = (120, 200, 255), (255, 120, 80), (255, 210, 90), (230, 240, 255)
TOP, EPI, DER, BOT = 1000, 1080, 1700, 2050                        # skin layers (world y)


def font(px):
    return ImageFont.truetype(FONT, px)


def bg():
    y = np.linspace(0, 1, H)[:, None, None]
    a = np.array(NAVY, np.float32) + np.array([10, 14, 26], np.float32) * (1 - np.abs(y - 0.5) * 2)
    return Image.fromarray(np.repeat(a, W, axis=1).clip(0, 255).astype(np.uint8)).convert('RGBA')


def glowy(base, lay, blur=12):
    base.alpha_composite(lay.filter(ImageFilter.GaussianBlur(blur))); base.alpha_composite(lay)


def skin(x0, x1, col, scar=False, wound=None, rng=None, nohair=(0, 0)):
    """cross-section between x0 and x1. scar: parallel collagen, no hair/glands. wound=(cx, depth01) V-cut gap"""
    rng = rng or np.random.default_rng(1)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rectangle((x0, TOP, x1, EPI), fill=col + (120,))                            # epidermis
    d.rectangle((x0, EPI, x1, DER), fill=col + (40,))                             # dermis
    for _ in range(int((x1 - x0) / 9)):                                           # fat lobules
        x, y, r = rng.uniform(x0 + 30, x1 - 30), rng.uniform(DER + 40, BOT - 40), rng.uniform(28, 48)
        d.ellipse((x - r, y - r, x + r, y + r), outline=col + (150,), width=5)
    if scar:
        for k in range(22):                                                       # dense parallel collagen
            y = EPI + 20 + k * 27
            d.line([(x0 + 10, y), (x1 - 10, y)], fill=col + (210,), width=7)
    else:
        for _ in range(int((x1 - x0) / 5)):                                       # basket-weave collagen
            x, y = rng.uniform(x0 + 10, x1 - 10), rng.uniform(EPI + 20, DER - 20)
            a = rng.uniform(0, np.pi); L = rng.uniform(30, 70)
            d.line([(x, y), (x + L * np.cos(a), y + L * np.sin(a))], fill=col + (150,), width=5)
        for hx in np.arange(x0 + 110, x1 - 60, 260):                              # hair follicles + hairs
            if nohair[0] < hx < nohair[1]: continue
            d.line([(hx, DER - 60), (hx + 80, TOP - 160)], fill=col + (255,), width=9)
            d.ellipse((hx - 34, DER - 90, hx + 34, DER - 30), fill=col + (230,))
        for gx in np.arange(x0 + 230, x1 - 60, 260):                              # sweat glands (coil + duct)
            if nohair[0] < gx < nohair[1]: continue
            d.line([(gx, DER - 20), (gx, TOP)], fill=col + (200,), width=6)
            for k in range(4):
                d.arc((gx - 40 + (k % 2) * 16, DER - 50 + k * 22, gx + 40 + (k % 2) * 16, DER + 10 + k * 22), 0, 360,
                      fill=col + (220,), width=6)
    if wound:
        cx, dep = wound
        yb = TOP + (DER - TOP) * dep
        d.polygon([(cx - 140, TOP - 5), (cx + 140, TOP - 5), (cx, yb)], fill=NAVY + (255,))
    return lay


def label(im, text, x, y, px, col):
    ImageDraw.Draw(im).text((x, y), text, font=font(px), fill=col, anchor='mm')


def wound_plate(step):
    rng = np.random.default_rng(4)
    im = bg()
    glowy(im, skin(0, W, BLUE, wound=None if step >= 3 else (720, 0.85), nohair=(500, 940) if step >= 3 else (0, 0)))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    yb = TOP + (DER - TOP) * 0.85
    if step == 0:                                                                 # platelets plug the cut
        for _ in range(90):
            t = rng.uniform(0, 1); y = TOP + (yb - TOP) * t; hw = 140 * (1 - t)
            x = rng.uniform(720 - hw, 720 + hw); r = rng.uniform(9, 16)
            d.ellipse((x - r, y - r * .6, x + r, y + r * .6), fill=GOLD + (255,))
        d.rectangle((560, TOP - 40, 880, TOP + 10), fill=GOLD + (200,))           # the plug / scab
    if step == 1:                                                                 # white blood cells clean up
        d.rectangle((560, TOP - 40, 880, TOP + 10), fill=GOLD + (140,))
        for _ in range(26):
            t = rng.uniform(0.05, 0.95); y = TOP + (yb - TOP) * t; hw = 140 * (1 - t)
            x = rng.uniform(720 - hw, 720 + hw); r = 26
            d.ellipse((x - r, y - r, x + r, y + r), fill=WHITE + (230,)); d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=BLUE + (255,))
    if step == 2:                                                                 # collagen fills the gap
        for k in range(16):
            t = k / 16; y = TOP + (yb - TOP) * t; hw = 140 * (1 - t)
            d.line([(720 - hw, y), (720 + hw, y)], fill=HOT + (255,), width=12)
    if step >= 3:                                                                 # remodelled scar band
        for k in range(22):
            y = EPI + 20 + k * 27
            d.line([(560, y), (880, y)], fill=HOT + (255,), width=8)
        d.rectangle((560, TOP, 880, EPI), fill=HOT + (150,))
    glowy(im, lay, 10)
    names = ['SECONDS: PLATELETS PLUG IT', 'DAYS 1–3: WHITE CELLS CLEAN', 'DAY 4–21: NEW COLLAGEN', 'UP TO A YEAR: REMODELLING']
    label(im, names[min(step, 3)], 720, 760, 78, GOLD if step == 0 else (200, 225, 255) if step == 1 else HOT)
    if step == 4:
        label(im, '~80%', 720, 330, 240, HOT); label(im, 'OF THE OLD STRENGTH', 720, 520, 80, (255, 190, 160))
    return im


def paint(work):
    out = Path(work); (out / 'split').mkdir(parents=True, exist_ok=True); (out / 'heal').mkdir(exist_ok=True)
    a = bg()
    left = skin(0, W, BLUE); right = skin(0, W, HOT, scar=True)
    a = bg()
    l2 = Image.new('RGBA', (W, H), (0, 0, 0, 0)); l2.paste(left.crop((0, 0, 720, H)), (0, 0))
    r2 = Image.new('RGBA', (W, H), (0, 0, 0, 0)); r2.paste(right.crop((720, 0, W, H)), (720, 0))
    glowy(a, l2); glowy(a, r2)
    ImageDraw.Draw(a).line([(720, 700), (720, 2150)], fill=(255, 255, 255, 200), width=5)
    label(a, 'SKIN', 360, 600, 120, BLUE); label(a, 'SCAR', 1080, 600, 120, HOT)
    label(a, 'HAIR · SWEAT GLANDS', 360, 740, 54, BLUE); label(a, 'NONE. EVER.', 1080, 740, 54, HOT)
    a.convert('RGB').save(out / 'split' / '00_split.png')
    for s in range(5):
        wound_plate(s).convert('RGB').save(out / 'heal' / ('%02d.png' % s))


A = ['split/00_split.png']
B = ['heal/%02d.png' % s for s in range(5)]
PH = 2560

EPISODE = dict(
    chapter='Cut to Scar',
    title="How a Cut Becomes a Scar. It Never Fully Heals. 🩹 #shorts",
    description=("A cut starts a repair job in overlapping phases: platelets plug it within minutes, white blood cells "
                 "clean the wound over the first days, from about day four fibroblasts fill the gap with new collagen, "
                 "and remodelling goes on for months – up to a year or more. But the patch is never the original: scar "
                 "tissue reaches at best about 80 % of the strength of unwounded skin, its collagen lies in parallel "
                 "bundles instead of a woven mesh, and it grows no hair follicles or sweat glands.\n"
                 "Sources: StatPearls 'Wound Healing Phases' (NCBI); Wikipedia 'Scar'.\n\n"
                 "Science story, not a challenge – no medical advice. Illustrations painted with code (no photos), "
                 "narration is synthetic."),
    tags=['how scars form', 'wound healing', 'scar tissue', 'human body', 'skin', 'collagen', 'body facts',
          'science shorts'],
    voice='af_heart',
    lines=["Cut your skin, and a repair crew arrives in seconds.",
           "But the patch they build is weaker. Forever.",
           "First, platelets plug the cut. Then white blood cells clean it out for days.",
           "From about day four, new collagen fills the gap, in tight straight bundles.",
           "Remodelling takes up to a year. And the scar reaches only about eighty percent of the old strength.",
           "No hair. No sweat glands. Your skin keeps every cut."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.4, 0.45],
    display=[(4, 'eighty', '80%'), (4, 'percent', '')],
    plates=[dict(stages=A, show=[(0, 0)]),
            dict(stages=B, show=[(0, 0), ('L2:then', 1), ('L3', 2), ('L4', 3), ('L4:and', 4)])],
    camera=[(0, 720, 1380, 2300), ('L1', 720, 1380, 2400), ('L1.end', 720, 1380, 2560),
            ('L2', 720, PH + 1340, 2400), ('L4', 720, PH + 1300, 2500), ('L4.end', 720, PH + 1300, 2500), ('L5', 720, 1380, 2400), ('END', 720, 1380, 2300)],
    cards=[dict(at=0, until='L1-0.2', text='NEVER THE SAME', font='AlfaSlabOne-400', size=96, ink=(150, 34, 26),
                x=540, y=1420, rot=-3)],
    caption=dict(y=0.86),
    stamps=[dict(at='L5', text='SCARRED', size=110, color=(220, 60, 40), x=540, y=1420, rot=-6)],
    music=dict(sections=[(0, 'L2', ['Esus', 'Am9'], dict(bright=(0.2, 0.35), ticks=True)),
                         ('L2', 'L4', ['Dm9', 'Esus'], dict(bright=(0.35, 0.55), pulse=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
