"""HiddenFrontlines #013 — One Man, One Unbelievable Act: the officer who took 42 prisoners with a sword (painted
linocut-poster look, numpy + Pillow). Facts (Wikipedia 'Jack Churchill' citing Parker, Commandos, pp. 133-137 and The
London Gazette; HistoryNet 'The Daring Exploits of Mad Jack Churchill'): at Salerno in 1943, Lt Col John 'Jack'
Churchill, with the help of a corporal, infiltrated the town of Molina and took 42 German prisoners including a mortar
squad, armed with his sword; he was appointed a Companion of the Distinguished Service Order for leading that action.
He went ashore in Sicily (July 1943) with a broadsword, a longbow, arrows and bagpipes.
Figure from behind, no likeness, no symbols."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
INK, PAPER, RED, NAVY, STEEL = (24, 22, 28), (240, 230, 206), (196, 36, 30), (30, 44, 80), (225, 232, 240)


def bg(seed, top, bottom):
    rng = np.random.default_rng(seed)
    t = np.linspace(0, 1, H)[:, None, None]
    a = np.array(top, np.float32) * (1 - t) + np.array(bottom, np.float32) * t + rng.normal(0, 5, (H, W, 1))
    return Image.fromarray(np.clip(np.broadcast_to(a, (H, W, 3)), 0, 255).astype(np.uint8)).convert('RGBA')


def glow(im, poly, col, r=40):
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).polygon(poly, fill=col + (150,))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(r)))


def sword(im, x, y, L, s=1.0, rot_dx=0):
    """broadsword pointing up; (x, y) = centre of the cross-guard"""
    d = ImageDraw.Draw(im)
    tip = (x + rot_dx, y - L)
    blade = [(x - 34 * s, y), (x + 34 * s, y), (tip[0] + 18 * s, tip[1] + 120 * s), tip, (tip[0] - 18 * s, tip[1] + 120 * s)]
    glow(im, blade, (200, 230, 255), 50)
    d = ImageDraw.Draw(im)
    d.polygon(blade, fill=STEEL, outline=INK, width=8)
    d.line([(x, y - 20), (tip[0], tip[1] + 60)], fill=(150, 165, 185), width=int(8 * s))
    d.ellipse((x - 110 * s, y - 20 * s, x + 110 * s, y + 150 * s), fill=(190, 160, 70), outline=INK, width=8)  # basket hilt
    for k in range(-2, 3):
        d.line([(x + k * 40 * s, y), (x + k * 30 * s, y + 140 * s)], fill=INK, width=6)
    d.rectangle((x - 26 * s, y + 140 * s, x + 26 * s, y + 330 * s), fill=(90, 40, 30), outline=INK, width=6)
    d.ellipse((x - 40 * s, y + 315 * s, x + 40 * s, y + 380 * s), fill=(190, 160, 70), outline=INK, width=6)


def officer_back(d, x, y, s=1.0, col=INK):
    """standing figure from behind, beret; (x, y) = top of the head"""
    d.ellipse((x - 95 * s, y - 10 * s, x + 105 * s, y + 70 * s), fill=col)                    # beret
    d.ellipse((x - 80 * s, y + 20 * s, x + 80 * s, y + 200 * s), fill=col)                    # head
    d.rectangle((x - 45 * s, y + 180 * s, x + 45 * s, y + 250 * s), fill=col)
    d.polygon([(x - 250 * s, y + 280 * s), (x + 250 * s, y + 280 * s), (x + 230 * s, y + 900 * s),
               (x - 230 * s, y + 900 * s)], fill=col)
    d.ellipse((x - 260 * s, y + 220 * s, x + 260 * s, y + 380 * s), fill=col)
    d.polygon([(x - 200 * s, y + 900 * s), (x - 20 * s, y + 900 * s), (x - 40 * s, y + 1500 * s), (x - 190 * s, y + 1500 * s)], fill=col)
    d.polygon([(x + 20 * s, y + 900 * s), (x + 200 * s, y + 900 * s), (x + 190 * s, y + 1500 * s), (x + 40 * s, y + 1500 * s)], fill=col)


def soldier(d, x, y, s=1.0, col=(60, 66, 58)):
    """small walking prisoner silhouette, hands up; (x, y) = top of the helmet"""
    d.chord((x - 50 * s, y, x + 50 * s, y + 80 * s), 180, 360, fill=col)
    d.ellipse((x - 32 * s, y + 25 * s, x + 32 * s, y + 90 * s), fill=col)
    d.rectangle((x - 45 * s, y + 95 * s, x + 45 * s, y + 230 * s), fill=col)
    d.line([(x - 40 * s, y + 110 * s), (x - 70 * s, y - 10 * s)], fill=col, width=int(22 * s))
    d.line([(x + 40 * s, y + 110 * s), (x + 70 * s, y - 10 * s)], fill=col, width=int(22 * s))
    d.rectangle((x - 40 * s, y + 230 * s, x - 6 * s, y + 340 * s), fill=col)
    d.rectangle((x + 6 * s, y + 230 * s, x + 40 * s, y + 340 * s), fill=col)


def hook(work):
    out = Path(work) / 'hook'; out.mkdir(parents=True, exist_ok=True)
    im = bg(131, (36, 52, 92), (120, 110, 120))
    d = ImageDraw.Draw(im)
    d.ellipse((1020, 260, 1300, 540), fill=(250, 236, 190))
    for k, (x0, h) in enumerate([(0, 700), (260, 560), (520, 820), (860, 600), (1120, 760)]):   # town rooftops
        d.polygon([(x0, 1500), (x0, 1500 - h + 200), (x0 + 130, 1500 - h), (x0 + 270, 1500 - h + 200), (x0 + 270, 1500)],
                  fill=(58, 60, 84))
        d.rectangle((x0 + 90, 1500 - h + 330, x0 + 150, 1500 - h + 400), fill=(240, 200, 110))
    d.rectangle((0, 1500, W, H), fill=(70, 62, 60))
    officer_back(d, 560, 1000, 1.05)
    sword(im, 900, 1560, 1250, 1.25, rot_dx=60)
    d = ImageDraw.Draw(im)
    d.line([(820, 1700), (700, 1400)], fill=INK, width=70)                                        # arm to the hilt
    im.convert('RGB').save(out / '00_sword.png')


def prisoners(work):
    out = Path(work) / 'pris'; out.mkdir(parents=True, exist_ok=True)
    im = bg(132, PAPER, (214, 200, 170))
    d = ImageDraw.Draw(im)
    pos = [(150 + c * 190, 380 + r * 330) for r in range(6) for c in range(7)]   # 42
    for x, y in pos:
        soldier(d, x, y, 0.78)
    im.convert('RGB').save(out / '00_42.png')
    d = ImageDraw.Draw(im)
    for x, y in pos[35:]:                                                            # the mortar crew row in red
        soldier(d, x, y, 0.78, RED)
    d.rectangle((60, 2290, 1380, 2350), fill=RED)
    im.convert('RGB').save(out / '01_mortar.png')


def kit(work):
    out = Path(work) / 'kit'; out.mkdir(parents=True, exist_ok=True)
    im = bg(133, (52, 70, 60), (28, 40, 34))
    d = ImageDraw.Draw(im)
    d.arc((260, 300, 900, 2300), 100, 260, fill=(150, 100, 50), width=34)                # longbow
    d.line([(560, 400), (560, 2200)], fill=(230, 220, 190), width=6)                      # bowstring
    d.ellipse((760, 900, 1260, 1500), fill=(150, 40, 40), outline=INK, width=10)          # bagpipe bag
    for k, (dx, h) in enumerate([(-120, 500), (0, 600), (120, 500)]):                     # drones
        d.rectangle((1010 + dx - 22, 900 - h, 1010 + dx + 22, 960), fill=(60, 40, 30), outline=INK, width=6)
        d.ellipse((1010 + dx - 40, 900 - h - 30, 1010 + dx + 40, 900 - h + 30), fill=(230, 220, 190), outline=INK, width=6)
    d.rectangle((860, 1480, 900, 1900), fill=(60, 40, 30), outline=INK, width=6)          # chanter
    im.convert('RGB').save(out / '00_kit.png')
    im = bg(134, (52, 70, 60), (28, 40, 34))
    d = ImageDraw.Draw(im)
    cx, cy, r = 720, 1350, 400                                                            # plain medal on a ribbon
    d.rectangle((cx - 230, 380, cx + 230, cy - r + 60), fill=(170, 30, 40), outline=INK, width=10)
    d.rectangle((cx - 60, 380, cx + 60, cy - r + 60), fill=(40, 60, 120))
    glow(im, [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], (255, 240, 180), 60)
    d = ImageDraw.Draw(im)
    q = r / 3
    d.polygon([(cx, cy - r), (cx + q, cy - q), (cx + r, cy), (cx + q, cy + q), (cx, cy + r), (cx - q, cy + q),
               (cx - r, cy), (cx - q, cy - q)], fill=(225, 225, 230), outline=INK, width=12)
    d.ellipse((cx - 140, cy - 140, cx + 140, cy + 140), fill=(200, 170, 70), outline=INK, width=10)
    im.convert('RGB').save(out / '01_medal.png')


def paint(work):
    work = Path(work); hook(work); prisoners(work); kit(work)


A = ['hook/00_sword.png']
B = ['pris/00_42.png', 'pris/01_mortar.png']
C = ['kit/00_kit.png', 'kit/01_medal.png']
PH = 2560

EPISODE = dict(
    chapter='The Sword at Salerno',
    title='He Captured 42 Soldiers in WWII. With a Sword. #shorts',
    description=("One Man, One Unbelievable Act. At Salerno, Italy, in 1943, British commando officer Lt Col "
                 "John 'Jack' Churchill – helped by a single corporal – got into the town of Molina and took 42 German "
                 "prisoners, among them a mortar squad, armed with his sword. He was appointed a Companion of the "
                 "Distinguished Service Order for leading that action. Earlier that year he had gone ashore in Sicily "
                 "with a broadsword, a longbow and his bagpipes.\n"
                 "Sources: Wikipedia 'Jack Churchill' (citing Parker, 'Commandos', and The London Gazette); HistoryNet "
                 "'The Daring Exploits of Mad Jack Churchill'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['jack churchill', 'mad jack churchill', 'ww2 commando', 'sword in ww2', 'salerno 1943', 'ww2 stories',
          'military history', 'hidden history', 'shorts'],
    voice='am_michael',
    punch=0.08,
    lines=["In nineteen forty-three, one British officer went into battle with a sword.",
           "He came back with forty-two prisoners.",
           "Only one corporal went with him into the enemy-held town.",
           "Among the prisoners was an entire mortar crew.",
           "His name was Jack Churchill. He also went to war with a longbow and bagpipes.",
           "For that action at Salerno, he received the Distinguished Service Order."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.4, 0.4],
    display=[(0, 'nineteen', '1943,'), (0, 'forty-three,', ''), (1, 'forty-two', '42')],
    plates=[dict(stages=A), dict(stages=B, show=[(0, 0), ('L3', 1)]), dict(stages=C, show=[(0, 0), ('L5', 1)])],
    camera=[(0, 760, 1150, 2200), ('L0.end', 720, 1250, 2450), ('L1-0.1', 720, 1250, 2450),
            ('L1+0.2', 720, PH + 1300, 2500), ('L2', 720, PH + 1250, 2300), ('L2.end', 720, PH + 1300, 2450),
            ('L3', 720, PH + 1700, 1800), ('L3.end', 720, PH + 1650, 2000),
            ('L4', 720, 2 * PH + 1250, 2450), ('L4.end', 760, 2 * PH + 1200, 2200),
            ('L5', 720, 2 * PH + 1300, 2300), ('END', 720, 2 * PH + 1300, 2450)],
    cards=[dict(at=0, until='L1-0.2', text="WITH A SWORD.", font='AlfaSlabOne-400', size=86, paper=(250, 248, 240),
                ink=(20, 20, 20), tape=False, x=540, y=300, rot=-2),
           dict(at='L1', until='L2-0.2', text="42 PRISONERS", font='AlfaSlabOne-400', size=86, paper=(250, 248, 240),
                ink=(20, 20, 20), tape=False, x=540, y=210, rot=2)],
    caption=dict(y=0.9),
    stamps=[dict(at='L5:Distinguished', text='WITH A SWORD', size=100, color=(170, 30, 24), x=540, y=1500, rot=-7)],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Esus', 'Dm9'], dict(bright=(0.4, 0.55), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.45, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
