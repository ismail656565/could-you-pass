"""HUMAN LIMIT #011 — Your stomach is digesting itself, right now (glowing X-ray / thermal style on dark navy,
numpy + Pillow; no gore). Facts: gastric acid is hydrochloric acid, lumen around pH 2 (Britannica 'Gastric mucosa':
mucus layer pH 7 next to the epithelium, pH 2 at the luminal side; gastric acid pH 1.5-3.5); the epithelium is coated
with mucus and secretes bicarbonate that keeps the surface near neutral (Colorado State University 'Pathophysiology of
the Digestive System – Gastrointestinal Barrier'); the surface cells die within a few days and are constantly replaced
– 'it completely replaces itself in three days' (University of Alaska Fairbanks, Alaska Science Forum 'Why doesn't
the stomach digest itself?'); new cells take about 3-6 days to migrate up (CSU). Said as 'every few days'.
Science story only, no medical advice."""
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


def stomach_mask():
    m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
    d.ellipse((330, 640, 1250, 1900), fill=255)                                    # body
    d.ellipse((520, 560, 1130, 1100), fill=255)                                    # fundus
    d.polygon([(560, 120), (700, 120), (760, 760), (600, 760)], fill=255)          # oesophagus
    d.polygon([(380, 1500), (520, 1820), (300, 2100), (160, 2000)], fill=255)      # pylorus / duodenum start
    return m.filter(ImageFilter.GaussianBlur(18)).point(lambda v: 255 if v > 128 else 0)


def stomach_plate(work):
    out = work / 'belly'; out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(3)
    m = stomach_mask()
    edge = Image.fromarray(np.asarray(m) - np.asarray(m.filter(ImageFilter.MinFilter(25))))
    im = bg()
    body = Image.new('RGBA', (W, H), CYAN + (0,)); body.putalpha(m.point(lambda v: v * 0.22))
    im.alpha_composite(body)
    ring = Image.new('RGBA', (W, H), CYAN + (0,)); ring.putalpha(edge)
    glowy(im, ring, 18)
    acid = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(acid)
    d.rectangle((0, 1250, W, H), fill=HOT + (210,))
    for _ in range(60):
        x, y, r = rng.uniform(300, 1250), rng.uniform(1280, 1880), rng.uniform(10, 34)
        d.ellipse((x - r, y - r, x + r, y + r), outline=GOLD + (255,), width=6)
    am = Image.fromarray(np.minimum(np.asarray(m), np.asarray(m.filter(ImageFilter.MinFilter(31)))))
    acid.putalpha(Image.fromarray((np.asarray(acid.getchannel('A')).astype(np.float32) * (np.asarray(am) / 255)).astype(np.uint8)))
    glowy(im, acid, 16)
    im.convert('RGB').save(out / '00_acid.png')
    label(im, 'pH 2', 800, 1020, 300, GOLD)
    im.convert('RGB').save(out / '01_ph.png')


def cells(d, y0, state, rng):
    """a row of lining cells along the bottom; state: ok / dead / new"""
    for k in range(9):
        x0 = 20 + k * 158
        col = CYAN if state == 'ok' else GREY if state == 'dead' else GOLD
        if state == 'dead' and k % 2:
            d.rounded_rectangle((x0, y0 + 40, x0 + 140, y0 + 330), 40, outline=col + (255,), width=10)
            d.line([(x0 + 30, y0 + 80), (x0 + 110, y0 + 260)], fill=col + (255,), width=8)
        else:
            d.rounded_rectangle((x0, y0, x0 + 140, y0 + 330), 40, fill=col + (70,), outline=col + (255,), width=10)
            d.ellipse((x0 + 45, y0 + 170, x0 + 95, y0 + 220), fill=col + (255,))


def lining_plate(work):
    out = work / 'wall'; out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(8)
    base = bg()
    ac = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ac)
    d.rectangle((0, 0, W, 1250), fill=HOT + (150,))
    for _ in range(70):
        x, y, r = rng.uniform(0, W), rng.uniform(200, 1180), rng.uniform(10, 30)
        d.ellipse((x - r, y - r, x + r, y + r), outline=GOLD + (230,), width=6)
    glowy(base, ac, 14)
    mu = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(mu)
    for k in range(14):
        y = 1270 + k * 28
        d.line([(x, y + 18 * np.sin(x / 90 + k)) for x in range(0, W + 20, 20)], fill=(150, 200, 255, 170), width=10)
    glowy(base, mu, 10)
    im = base.copy()
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); cells(ImageDraw.Draw(lay), 1720, 'ok', rng); glowy(im, lay)
    label(im, 'MUCUS', 720, 1230, 120, WHITE)
    im.convert('RGB').save(out / '00_mucus.png')
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for _ in range(40):
        x, y = rng.uniform(40, W - 40), rng.uniform(1280, 1680)
        d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=WHITE + (255,))
    glowy(im, lay, 8)
    label(im, 'NEUTRAL', 720, 2130, 140, WHITE)
    im.convert('RGB').save(out / '01_bicarb.png')
    im = base.copy()
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); cells(ImageDraw.Draw(lay), 1720, 'dead', rng); glowy(im, lay)
    label(im, 'WORN OUT', 720, 2130, 140, GREY)
    im.convert('RGB').save(out / '02_dead.png')
    im = base.copy()
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); cells(ImageDraw.Draw(lay), 1720, 'new', rng); glowy(im, lay, 18)
    label(im, 'BRAND NEW', 720, 2130, 140, GOLD)
    im.convert('RGB').save(out / '03_new.png')


def paint(work):
    work = Path(work); stomach_plate(work); lining_plate(work)


A = ['belly/00_acid.png', 'belly/01_ph.png']
B = ['wall/00_mucus.png', 'wall/01_bicarb.png', 'wall/02_dead.png', 'wall/03_new.png']
PH = 2560

EPISODE = dict(
    chapter='Acid Inside',
    title='Your Stomach Is Digesting Itself. Right Now. 🔥 #shorts',
    description=("Your stomach is full of hydrochloric acid – around pH 2 – strong enough to break down the proteins in "
                 "food. The only thing between that acid and your stomach wall is a thin coat of mucus, kept neutral "
                 "by bicarbonate your own cells pump out. Even so, the surface cells wear out and die within days, so "
                 "your body keeps replacing them: the lining renews itself every few days.\n"
                 "Sources: University of Alaska Fairbanks – Alaska Science Forum 'Why doesn't the stomach digest "
                 "itself?'; Colorado State University – Pathophysiology of the Digestive System 'Gastrointestinal "
                 "Barrier'; Encyclopaedia Britannica 'Human digestive system – Gastric mucosa'.\n"
                 "Science story, not a challenge – and not medical advice.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['stomach acid', 'human body', 'digestion', 'stomach lining', 'biology', 'science facts', 'human limit',
          'shorts'],
    voice='af_heart',
    punch=0.08,
    lines=["Right now, your stomach is trying to digest itself.",
           "It's full of acid, around pH two. The same acid that breaks down your food.",
           "Only a thin coat of mucus stands between that acid and you.",
           "Your cells pump out bicarbonate, to keep that thin layer neutral.",
           "Even so, the lining keeps wearing out. Its cells die within days.",
           "So your body never stops rebuilding. Every few days, you get a brand-new stomach lining."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.4, 0.4],
    display=[(1, 'two.', '2.')],
    say={'pH': 'P H'},
    plates=[dict(stages=A, show=[(0, 0), ('L1:around', 1)]),
            dict(stages=B, show=[(0, 0), ('L3', 1), ('L4', 2), ('L5:brand', 3)])],
    camera=[(0, 720, 1250, 2200), ('L0.end', 720, 1280, 2350), ('L1', 720, 1300, 2400), ('L1.end', 740, 1250, 2200),
            ('L2', 720, PH + 1400, 2300), ('L2.end', 720, PH + 1450, 2100), ('L3', 720, PH + 1450, 2200),
            ('L4', 720, PH + 1500, 2000), ('L5', 720, PH + 1400, 2300), ('END', 720, PH + 1440, 2200)],
    cards=[dict(at=0, until='L1-0.1', text="ACID", font='AlfaSlabOne-400', size=120, paper=(255, 240, 210),
                ink=(160, 30, 20), tape=False, x=540, y=240, rot=-3)],
    caption=dict(y=0.88),
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True)),
                         ('L2', 'L4', ['Esus', 'Dm9'], dict(bright=(0.4, 0.55), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.45, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
