"""HUMAN LIMIT #020 — role reversal: your bones are eating themselves, right now (glowing X-ray look on dark navy,
numpy + Pillow; no gore). Facts: osteoclasts seal onto the bone surface and secrete acid and enzymes into the pocket
underneath – the acid dissolves the mineral, the enzymes break down collagen; osteoblasts build new bone right behind
them; this removes micro-fractures and keeps bone healthy, throughout life (Stanford Medicine magazine 'The hidden life
of bones'); osteoclasts secrete hydrogen ions and cathepsin; "at any one spot on the surface the resorption lasts about
two weeks"; osteoblasts slowly refill the cavity; bone is continuously remodelling (University of Washington, Bone
Physiology 'Bone remodeling'). Science story only, no medical advice."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1440, 2560
FONT = str(Path(__file__).resolve().parents[4] / 'fonts' / 'Anton-400.woff')
NAVY = (8, 14, 32)
CYAN, HOT, GOLD, WHITE, GREY = (110, 210, 255), (255, 110, 60), (255, 210, 90), (230, 240, 255), (110, 120, 140)


def font(px): return ImageFont.truetype(FONT, px)


def bg():
    y = np.linspace(0, 1, H)[:, None, None]
    a = np.array(NAVY, np.float32) + np.array([12, 18, 34], np.float32) * (1 - np.abs(y - 0.5) * 2)
    return Image.fromarray(np.repeat(a, W, axis=1).clip(0, 255).astype(np.uint8)).convert('RGBA')


def glowy(base, lay, blur=14):
    base.alpha_composite(lay.filter(ImageFilter.GaussianBlur(blur))); base.alpha_composite(lay)


def label(im, text, x, y, px, col):
    ImageDraw.Draw(im).text((x, y), text, font=font(px), fill=col, anchor='mm')


BONE, BONE_D = (170, 225, 255), (90, 150, 200)


def femur_mask():
    m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
    d.rounded_rectangle((600, 650, 860, 1950), 120, fill=255)                      # shaft
    d.ellipse((470, 330, 830, 690), fill=255)                                       # head
    d.polygon([(640, 560), (760, 520), (880, 760), (700, 800)], fill=255)           # neck
    d.ellipse((780, 560, 1000, 820), fill=255)                                      # greater trochanter
    d.ellipse((460, 1820, 760, 2180), fill=255)                                     # condyles
    d.ellipse((700, 1820, 1000, 2180), fill=255)
    return m.filter(ImageFilter.GaussianBlur(22)).point(lambda v: 255 if v > 128 else 0)


def eater(d, x, y, r, a=255):
    d.ellipse((x - r, y - r * 0.7, x + r, y + r * 0.7), fill=HOT + (min(255, a),), outline=GOLD + (255,), width=6)
    for k in range(4):                                                                     # several nuclei
        d.ellipse((x - r * 0.6 + k * r * 0.38 - 12, y - 12, x - r * 0.6 + k * r * 0.38 + 12, y + 12), fill=WHITE + (255,))


def femur_plate(work):
    out = work / 'femur'; out.mkdir(parents=True, exist_ok=True)
    m = femur_mask()
    edge = Image.fromarray(np.asarray(m) - np.asarray(m.filter(ImageFilter.MinFilter(27))))
    im = bg()
    body = Image.new('RGBA', (W, H), BONE + (0,)); body.putalpha(m.point(lambda v: v * 0.30))
    im.alpha_composite(body)
    ring = Image.new('RGBA', (W, H), BONE + (0,)); ring.putalpha(edge)
    glowy(im, ring, 20)
    base = im.copy()
    pits = [(730, 1000), (700, 1250), (770, 1480), (720, 1700), (640, 520)]
    for n, name in ((2, '00_eat'), (5, '01_more')):
        im = base.copy()
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for (x, y) in pits[:n]:
            d.ellipse((x - 60, y - 40, x + 60, y + 40), fill=NAVY + (255,), outline=HOT + (255,), width=8)
            eater(d, x + 120, y - 10, 105)
        glowy(im, lay, 12)
        im.convert('RGB').save(out / f'{name}.png')


def surface_plate(work):
    out = work / 'zoom'; out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(4)

    def slab(pit, fill_frac=0.0, crack=True):
        im = bg()
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.rectangle((0, 1500, W, H), fill=BONE + (110,))
        for k in range(10):                                                         # bone layers
            y = 1560 + k * 95
            d.line([(x, y + 14 * np.sin(x / 120 + k)) for x in range(0, W + 20, 20)], fill=BONE_D + (200,), width=6)
        if crack:
            d.line([(300, 1520), (360, 1700), (330, 1880), (400, 2050)], fill=NAVY + (255,), width=14)
        if pit:
            d.ellipse((220, 1500 - pit * 0.2, 1220, 1500 + pit), fill=NAVY + (255,))
            if fill_frac:
                top = 1500 + pit * (1 - fill_frac)
                fl = Image.new('L', (W, H), 0); fd = ImageDraw.Draw(fl)
                fd.ellipse((220, 1500 - pit * 0.2, 1220, 1500 + pit), fill=255); fd.rectangle((0, 0, W, top), fill=0)
                fresh = Image.new('RGBA', (W, H), (200, 245, 255, 0)); fresh.putalpha(fl.point(lambda v: v * 0.75))
                lay.alpha_composite(fresh)
        glowy(im, lay, 10)
        return im

    def acid(d, pit):
        for _ in range(45):
            x, y, r = rng.uniform(320, 1120), rng.uniform(1480, 1480 + pit * 0.8), rng.uniform(10, 26)
            d.ellipse((x - r, y - r, x + r, y + r), outline=GOLD + (255,), width=6)

    im = slab(140)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    acid(d, 140); eater(d, 720, 1320, 420, 200)
    glowy(im, lay, 12); label(im, 'ACID', 720, 900, 220, GOLD)
    im.convert('RGB').save(out / '00_acid.png')
    im = slab(380)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    acid(d, 380); eater(d, 720, 1320, 420, 200)
    glowy(im, lay, 12); label(im, 'DISSOLVED', 720, 900, 200, HOT)
    im.convert('RGB').save(out / '01_deep.png')
    im = slab(380, 0.55)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(7):
        x = 330 + k * 125
        d.rounded_rectangle((x, 1560 + (k % 2) * 40, x + 100, 1660 + (k % 2) * 40), 26, fill=GOLD + (230,), outline=WHITE + (255,), width=5)
    eater(d, 1250, 1300, 150, 220)
    glowy(im, lay, 12); label(im, 'BUILDERS', 720, 900, 200, GOLD)
    im.convert('RGB').save(out / '02_build.png')
    im = slab(0, crack=False)
    label(im, 'NO CRACKS', 720, 900, 200, WHITE)
    im.convert('RGB').save(out / '03_strong.png')
    im = slab(0, crack=False)
    label(im, '2 WEEKS', 720, 900, 260, GOLD)
    im.convert('RGB').save(out / '04_weeks.png')


def paint(work):
    work = Path(work); femur_plate(work); surface_plate(work)


A = ['femur/00_eat.png', 'femur/01_more.png']
B = ['zoom/00_acid.png', 'zoom/01_deep.png', 'zoom/02_build.png', 'zoom/03_strong.png', 'zoom/04_weeks.png']
PH = 2560

EPISODE = dict(
    chapter='Bone Eaters',
    title='Your Bones Are Eating Themselves. Right Now. 🦴 #shorts',
    description=("Special cells called osteoclasts seal themselves onto your bone and release acid and enzymes into the "
                 "pocket underneath: the acid dissolves the hard mineral, the enzymes break down the collagen. Right "
                 "behind them, osteoblasts move in and slowly fill the hole with new bone. This constant remodelling "
                 "clears out tiny cracks and keeps bone healthy – and it goes on your whole life. At any one spot, the "
                 "'eating' lasts about two weeks.\n"
                 "Sources: Stanford Medicine magazine 'The hidden life of bones'; University of Washington, Bone "
                 "Physiology – 'Bone remodeling'.\n"
                 "Science story, not a challenge – and not medical advice.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['bones', 'osteoclasts', 'bone remodeling', 'human body', 'skeleton', 'biology', 'science facts',
          'human limit', 'shorts'],
    voice='af_heart',
    punch=0.08,
    lines=["Your bones are eating themselves. Right now.",
           "Tiny cells seal onto the bone and pour acid onto it.",
           "The acid dissolves the hard mineral. Enzymes chew up what's left.",
           "Right behind them, builder cells move in and fill the hole with fresh bone.",
           "That's how your skeleton clears out tiny cracks and stays strong.",
           "And it never stops. At any one spot, the eating lasts about two weeks."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.4, 0.4],
    display=[(5, 'two', '2')],
    plates=[dict(stages=A, show=[(0, 0), ('L0:right', 1)]),
            dict(stages=B, show=[(0, 0), ('L2', 1), ('L3', 2), ('L4', 3), ('L5:about', 4)])],
    camera=[(0, 740, 1200, 2000), ('L0.end', 740, 1250, 2300), ('L1', 720, PH + 1300, 2300),
            ('L1.end', 720, PH + 1400, 2000), ('L2', 720, PH + 1350, 2200), ('L2.end', 720, PH + 1450, 1900),
            ('L3', 720, PH + 1350, 2300), ('L4', 720, PH + 1300, 2400), ('L5', 720, PH + 1250, 2300),
            ('END', 720, PH + 1250, 2200)],
    cards=[dict(at=0, until='L1-0.1', text="EATING", font='AlfaSlabOne-400', size=130, paper=(255, 214, 40),
                ink=(20, 20, 20), tape=False, x=540, y=600, rot=-3)],
    caption=dict(y=0.88),
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True)),
                         ('L2', 'L4', ['Esus', 'Dm9'], dict(bright=(0.4, 0.55), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.45, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
