"""HUMAN LIMIT #024 — PATH #5: a bee stings you, here's where the venom goes (X-ray look on navy, numpy + Pillow).
Plates: 0 = skin cross-section with a honeybee stinger + venom sac stuck in it (frame 0), then venom drops pumping down;
1 = close-up of the barbed lancet, then pulled deeper; 2 = skin cells, then cells with holes + a lit pain nerve;
3 = the skin surface rising into a weal, then the bigger weal with a clock. A glowing venom dot (sprite) runs the route.
Facts: Visscher, Vetter & Camazine, 'Removing bee stings', The Lancet 1996 (UC Riverside summary 'Bee sting removal'):
the detached sting keeps pumping venom (venom sac, ganglion and muscles keep working), recurved barbs give one-way
traction so the sting works itself deeper, weal size grew with time to removal even over a few seconds (0.5-8 s
tested), the weal peaked about 10 minutes after stinging; FAO 'Bee venom' (Krell, Value-added products from beekeeping)
and PMC review (Toxins, bee venom composition): melittin is about half (40-50 %) of the dry venom, histamine is part of
the venom. Melittin disrupts cell membranes. No medical advice; allergy note in the description."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
BG, CYAN, PINK, GOLD, MOON = (8, 14, 36), (90, 210, 255), (255, 110, 160), (255, 214, 110), (200, 220, 255)


def base(seed):
    rng = np.random.default_rng(seed)
    y = np.linspace(-1, 1, H)[:, None, None]; x = np.linspace(-1, 1, W)[None, :, None]
    a = np.array(BG, np.float32)[None, None] * (1.25 - 0.35 * np.hypot(x, y)) + rng.normal(0, 3, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGB')


def neon(im, fn, col, w=12, blur=22):
    g = Image.new('RGB', im.size, (0, 0, 0)); fn(ImageDraw.Draw(g), col, w * 3)
    g = g.filter(ImageFilter.GaussianBlur(blur))
    out = Image.fromarray(np.clip(np.asarray(im, np.int16) + np.asarray(g, np.int16) * 0.8, 0, 255).astype(np.uint8))
    fn(ImageDraw.Draw(out), tuple(min(255, c + 90) for c in col), w)
    return out


def skin(im, top=620):
    def surf(d, c, w): d.line([(x, top + 18 * math.sin(x / 110)) for x in range(0, W + 20, 20)], fill=c, width=w)
    im = neon(im, surf, PINK, 12, 26)
    def layer(d, c, w): d.line([(x, top + 260 + 25 * math.sin(x / 140 + 1)) for x in range(0, W + 20, 20)], fill=c, width=w)
    return neon(im, layer, (150, 70, 140), 6, 14)




GOLD, RED = (255, 200, 90), (255, 90, 80)


def stinger(im, x, tip_y, length=900, w=70, barbs=True, col=GOLD):
    """vertical lancet pointing down with recurved barbs; tip at (x, tip_y)"""
    top = tip_y - length
    def body(d, c, ww):
        d.polygon([(x - w / 2, top), (x + w / 2, top), (x, tip_y)], fill=(90, 70, 30), outline=c, width=ww)
        if barbs:
            for k in range(7):
                y = tip_y - 120 - k * 100
                half = w / 2 * (tip_y - y) / length
                for sg in (-1, 1):
                    d.line([(x + sg * half, y), (x + sg * (half + 34), y - 46)], fill=c, width=ww)
    return neon(im, body, col, 8, 18)


def sac(im, x, y, r=170, pump=0.0):
    def blob(d, c, w):
        d.ellipse((x - r * (1 + pump), y - r, x + r * (1 + pump), y + r * (1 - 0.3 * pump)), fill=(120, 40, 80), outline=c, width=w)
        d.line([(x - r * 0.6, y - r * 0.2), (x + r * 0.6, y - r * 0.2)], fill=c, width=w // 2)
    return neon(im, blob, PINK, 9, 30)


def drops(im, pts, col=GOLD, r=22):
    return neon(im, lambda d, c, w: [d.ellipse((x - r, y - r, x + r, y + r), fill=c) for x, y in pts], col, 3, 20)


def sting_plate(stage):
    im = base(240)
    im = skin(im, top=1150)
    im = stinger(im, 720, 2250, 1450, 150)
    im = sac(im, 720, 620, 260, 0.15 * stage)
    if stage:
        im = drops(im, [(720, 1150), (720, 1400), (700, 1650), (740, 1900), (620, 2150), (820, 2250)])
        im = neon(im, lambda d, c, w: [d.arc((720 - rr, 620 - rr, 720 + rr, 620 + rr), 200, 340, fill=c, width=w)
                                       for rr in (330, 400)], GOLD, 6, 12)
    return im


def barb_plate(stage):
    im = base(241)
    dy = 260 * stage
    im = skin(im, top=700)
    im = stinger(im, 720, 2050 + dy, 1700, 220)
    if stage:
        im = neon(im, lambda d, c, w: [d.line([(1050, 1100 + k * 260), (1050, 1260 + k * 260)], fill=c, width=w) for k in range(3)], CYAN, 8, 16)
        im = neon(im, lambda d, c, w: [d.polygon([(1020, 1260 + k * 260), (1080, 1260 + k * 260), (1050, 1310 + k * 260)], fill=c) for k in range(3)], CYAN, 4, 12)
    return im


def cell_plate(stage):
    im = base(242)
    rng = np.random.default_rng(5)
    cells = [(260 + (k % 3) * 460 + (60 if (k // 3) % 2 else 0), 700 + (k // 3) * 420) for k in range(12)]
    def draw(d, c, w):
        for i, (x, y) in enumerate(cells):
            if stage and i % 2 == 0:
                d.arc((x - 170, y - 150, x + 170, y + 150), 40, 320, fill=c, width=w)       # torn open
            else:
                d.ellipse((x - 170, y - 150, x + 170, y + 150), outline=c, width=w)
    im = neon(im, draw, PINK, 9, 22)
    im = neon(im, lambda d, c, w: [d.ellipse((x - 40, y - 34, x + 40, y + 34), fill=(70, 30, 60), outline=c, width=w // 2) for x, y in cells], (180, 90, 160), 6, 10)
    pts = [(int(rng.uniform(150, 1290)), int(rng.uniform(560, 2100))) for _ in range(40)]
    im = drops(im, pts, GOLD, 12)
    if stage:
        bolt = [(120, 1300), (420, 1220), (560, 1380), (860, 1260), (1000, 1420), (1330, 1330)]
        im = neon(im, lambda d, c, w: d.line(bolt, fill=c, width=w, joint='curve'), (255, 240, 120), 14, 34)
    return im


def bump_plate(stage):
    im = base(243)
    h = 260 + 200 * stage
    surf = [(x, 1500 - h * math.exp(-((x - 720) / (300 + 80 * stage)) ** 2)) for x in range(0, W + 20, 20)]
    im = neon(im, lambda d, c, w: d.line(surf, fill=c, width=w, joint='curve'), PINK, 14, 40)
    im = neon(im, lambda d, c, w: d.line([(x, y + 260) for x, y in surf], fill=c, width=w, joint='curve'), (150, 70, 140), 6, 14)
    rng = np.random.default_rng(9)
    pts = [(int(720 + rng.normal(0, 180 + 60 * stage)), int(1500 - h * 0.5 + rng.normal(0, 120))) for _ in range(26 + 20 * stage)]
    im = drops(im, pts, CYAN, 14)
    im = neon(im, lambda d, c, w: d.point([(0, 0)]), PINK, 1, 1)
    if stage:
        def clock(d, c, w):
            d.ellipse((520, 1900, 920, 2300), outline=c, width=w)
            d.line([(720, 2100), (720, 1960)], fill=c, width=w)
            d.line([(720, 2100), (820, 2060)], fill=c, width=w)
        im = neon(im, clock, GOLD, 10, 24)
    return im


def paint(work):
    out = Path(work)
    for name, fn in (('sting', sting_plate), ('barb', barb_plate), ('cell', cell_plate), ('bump', bump_plate)):
        (out / name).mkdir(parents=True, exist_ok=True)
        for i in range(2): fn(i).save(out / f'{name}/{i:02d}.png')
    g = Image.new('RGBA', (120, 120), (0, 0, 0, 0))                         # glowing venom dot sprite
    ImageDraw.Draw(g).ellipse((30, 30, 90, 90), fill=(255, 210, 100, 255))
    g = g.filter(ImageFilter.GaussianBlur(6))
    ImageDraw.Draw(g).ellipse((44, 44, 76, 76), fill=(255, 245, 200, 255))
    g.save(out / 'venom.png')


P1, P2, P3 = 2560, 5120, 7680
EPISODE = dict(
    chapter='Bee Sting',
    title="A Bee Stings You. Here's Where the Venom Goes. 🐝 #shorts",
    description=("When a honeybee stings, its barbed stinger tears out of the bee together with the venom sac – and keeps "
                 "working on its own: the sac's muscles go on pumping venom into the skin, while one-way barbs work the "
                 "stinger deeper. About half of the dry venom is melittin, a small protein that damages cell membranes – "
                 "that's a big part of the burn. Histamine is in the mix too, and the spot swells into a raised weal that, "
                 "in a 1996 study in The Lancet, peaked about 10 minutes after the sting. The same study found the weal "
                 "grew the longer the stinger stayed in – even over a few seconds.\n"
                 "Sources: Visscher, Vetter & Camazine, 'Removing bee stings', The Lancet (1996), summary at "
                 "bees.ucr.edu/stings.html; FAO 'Value-added products from beekeeping', chapter 7 'Bee venom'.\n"
                 "Science story, not a challenge – and not medical advice. Trouble breathing or swelling of the face or "
                 "throat after a sting is a medical emergency: call your local emergency number.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['bee sting', 'bee venom', 'melittin', 'what happens when a bee stings you', 'human body', 'biology',
          'weird science', 'insects', 'human limit', 'shorts'],
    voice='af_heart',
    punch=0.08,
    lines=["A bee stings you. Its stinger stays in.",
           "The bee is gone, but the stinger keeps pumping venom on its own.",
           "Tiny barbs work it deeper into your skin, like a one-way hook.",
           "About half the venom is melittin. It punches holes in your cells. That's the burn.",
           "Histamine floods the spot, and it swells into a bump that peaks about ten minutes later.",
           "In one study, the longer the stinger stayed in, the bigger the bump, even over a few seconds."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.4, 0.4],
    display=[(4, 'ten', '10')],
    plates=[dict(stages=['sting/00.png', 'sting/01.png'], show=[(0, 0), ('L1:pumping', 1)]),
            dict(stages=['barb/00.png', 'barb/01.png'], show=[(0, 0), ('L2:deeper', 1)]),
            dict(stages=['cell/00.png', 'cell/01.png'], show=[(0, 0), ('L3:punches', 1)]),
            dict(stages=['bump/00.png', 'bump/01.png'], show=[(0, 0), ('L4:peaks', 1)])],
    camera=[(0, 720, 1300, 2100), ('L0.end', 720, 1330, 1950), ('L1', 720, 1450, 2200), ('L1.end', 720, 1500, 1900),
            ('L2', 720, P1 + 1400, 2300), ('L2.end', 720, P1 + 1500, 2000),
            ('L3', 720, P2 + 1350, 2300), ('L3.end', 720, P2 + 1350, 1900),
            ('L4', 720, P3 + 1450, 2300), ('L4.end', 720, P3 + 1500, 2100),
            ('L5', 720, P3 + 1450, 2300), ('END', 720, P3 + 1450, 2400)],
    sprites=[dict(img='venom.png', path=[('L1:venom', 540, 560, 0, 1.0), ('L1.end', 540, 1350, 0, 1.0),
                                         ('L2', 540, 520, 0, 0.9), ('L2.end', 540, 1300, 0, 1.0),
                                         ('L3', 300, 700, 0, 1.0), ('L3.end', 760, 1150, 0, 1.0)], trail=4)],
    cards=[dict(at=-0.4, until='L1-0.1', text="STUNG", font='AlfaSlabOne-400', size=120, paper=(255, 214, 40),
                ink=(20, 20, 20), tape=False, x=540, y=1500, rot=-3),
           dict(at='L3:melittin', until='L4', text="MELITTIN", font='AlfaSlabOne-400', size=90,
                paper=(255, 255, 255), ink=(20, 20, 20), tape=False, x=540, y=220, rot=2),
           dict(at='L4:peaks', until='END', text="10 MINUTES", font='AlfaSlabOne-400', size=90,
                paper=(255, 214, 40), ink=(20, 20, 20), tape=False, x=540, y=220, rot=-2)],
    caption=dict(y=0.86),
    stamps=[dict(at='L1:pumping', until='L2', text='STILL PUMPING', size=90, color=(255, 120, 90), x=540, y=260, rot=-6)],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Esus', 'Dm9'], dict(bright=(0.35, 0.55), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Am9'], dict(bright=(0.4, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
