"""HiddenFrontlines #029 — B REGRET-QUOTE ending: Mikhail Kalashnikov, designer of the AK-47, said in 2002 (Germany,
Berlin exhibition) he would rather have invented something to help farmers – a lawnmower, for example – and before his
death wrote to Patriarch Kirill that the pain in his soul was unbearable (letter reported by Izvestia, January 2014).
Respectful: no portrait, figure only from behind; NO gun in action, no kill numbers – the blueprint is abstract technical
linework. Plates: workshop with the figure from behind and a huge blueprint (frame 0, yellow box HIS REGRET), a push
lawnmower on sunny grass, a farm field at sunrise, a letter on a desk under a lamp with a church dome in the window.
Facts: Christian Science Monitor 31.07.2002 ("I'd have preferred to invent something that helps people and makes life
easier – a lawn mower, for example", said to journalists at an exhibition in Berlin); Business Insider 2013 ("I would
prefer to have invented a machine that people could use and that would help farmers with their work", 2002 visit to
Germany); Al Jazeera 13.01.2014 (letter to Patriarch Kirill, "The pain in my soul is unbearable", asked whether he was
guilty for people's deaths; died December 2013 aged 94); The Moscow Times 13.01.2014 ("My spiritual pain is
unbearable", same letter cited by Izvestia)."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
PH = H
SNOW, SNOW_S = (226, 232, 244), (176, 188, 210)
NIGHT_T, NIGHT_L = (14, 22, 48), (52, 66, 104)
WARM = (255, 196, 110)
SIL = (22, 24, 32)
WOOD, WOOD_D = (96, 66, 44), (70, 46, 30)


def grad(top, low, k=0.8):
    y = np.linspace(0, 1, H)[:, None]
    a, b = np.array(top), np.array(low)
    s = a + (b - a) * np.clip(y / k, 0, 1)
    return Image.fromarray(np.repeat(s[:, None, :], W, axis=1).astype(np.uint8)).convert('RGBA')


def glow(im, cx, cy, r, col, a=150, blur=60):
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (a,))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(blur)))


COAT = (24, 26, 32)
GREY_T, GREY_L = (150, 156, 166), (206, 210, 216)


def figure(d, x, y, s, cap=True):
    """a man in a long coat, seen from behind: rounded shoulders, neck, head, flat cap"""
    d.polygon([(x - 95 * s, y + 40 * s), (x + 95 * s, y + 40 * s), (x + 160 * s, y + 620 * s), (x - 160 * s, y + 620 * s)], fill=COAT)
    d.ellipse((x - 150 * s, y + 20 * s, x + 150 * s, y + 200 * s), fill=COAT)                  # shoulders
    d.rectangle((x - 110 * s, y + 600 * s, x - 30 * s, y + 820 * s), fill=COAT)
    d.rectangle((x + 30 * s, y + 600 * s, x + 110 * s, y + 820 * s), fill=COAT)
    d.rectangle((x - 32 * s, y - 20 * s, x + 32 * s, y + 40 * s), fill=COAT)                   # neck
    d.ellipse((x - 62 * s, y - 150 * s, x + 62 * s, y), fill=COAT)
    if cap:
        d.chord((x - 70 * s, y - 175 * s, x + 70 * s, y - 60 * s), 180, 360, fill=COAT)
        d.ellipse((x - 85 * s, y - 128 * s, x + 85 * s, y - 100 * s), fill=COAT)




BLUE_T, BLUE_L, LINE = (22, 58, 110), (34, 82, 150), (210, 228, 255)


def blueprint(im, box):
    x0, y0, x1, y1 = box
    d = ImageDraw.Draw(im)
    d.rectangle(box, fill=BLUE_L)
    for gx in range(x0, x1, 60): d.line([(gx, y0), (gx, y1)], fill=(52, 100, 170), width=2)
    for gy in range(y0, y1, 60): d.line([(x0, gy), (x1, gy)], fill=(52, 100, 170), width=2)
    d.rectangle((x0 + 20, y0 + 20, x1 - 20, y1 - 20), outline=LINE, width=6)
    # abstract mechanism drawing: gears, springs, dimension lines (no weapon silhouette)
    cx, cy = x0 + (x1 - x0) * 0.32, y0 + (y1 - y0) * 0.42
    for r in (150, 100, 40): d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=LINE, width=6)
    for k in range(12):
        a = k * np.pi / 6
        d.line([(cx + 150 * np.cos(a), cy + 150 * np.sin(a)), (cx + 185 * np.cos(a), cy + 185 * np.sin(a))], fill=LINE, width=10)
    sx, sy = x0 + (x1 - x0) * 0.62, y0 + (y1 - y0) * 0.30
    pts = [(sx + 24 * k, sy + (40 if k % 2 else -40)) for k in range(14)]
    d.line(pts, fill=LINE, width=6)
    d.rectangle((sx - 10, sy + 120, sx + 330, sy + 240), outline=LINE, width=6)
    d.line([(x0 + 60, y1 - 90), (x1 - 60, y1 - 90)], fill=LINE, width=4)
    for xx in (x0 + 60, x1 - 60): d.line([(xx, y1 - 115), (xx, y1 - 65)], fill=LINE, width=4)
    for k in range(5): d.line([(sx, sy + 320 + 36 * k), (sx + 260 - 40 * (k % 3), sy + 320 + 36 * k)], fill=LINE, width=5)


def workshop_plate():
    im = Image.new('RGB', (W, H), (52, 44, 40)).convert('RGBA')
    glow(im, 820, 1150, 700, (255, 214, 160), 150, 150)
    blueprint(im, (300, 520, 1380, 1460))
    d = ImageDraw.Draw(im)
    d.line([(300, 520), (1380, 520)], fill=(30, 30, 34), width=12)
    for px in (330, 1350): d.ellipse((px - 18, 500, px + 18, 540), fill=(170, 40, 40))       # pins
    d.rectangle((0, 1720, W, H), fill=WOOD)                                                  # workbench
    for k in range(6): d.line([(0, 1780 + k * 140), (W, 1760 + k * 150)], fill=WOOD_D, width=6)
    figure(d, 420, 1360, 1.0, cap=False)                                                     # from behind
    d.rectangle((0, 1720, W, H), fill=WOOD)
    for k in range(6): d.line([(0, 1780 + k * 140), (W, 1760 + k * 150)], fill=WOOD_D, width=6)
    for k, (x, y) in enumerate(((900, 1820), (1100, 1880), (1240, 1800))):                   # tools: ruler, compass
        d.line([(x, y), (x + 160, y - 40)], fill=(200, 200, 205), width=14)
    return im


def mower_plate():
    im = grad((140, 200, 240), (250, 240, 200), 0.6)
    glow(im, 1100, 600, 260, (255, 236, 150), 230, 60)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 1500, W, H), fill=(92, 168, 72))
    for k in range(40):
        x = (k * 37) % W
        d.line([(x, 1500 + (k * 53) % 900), (x + 10, 1470 + (k * 53) % 900)], fill=(70, 140, 56), width=5)
    d.rectangle((0, 1880, W, H), fill=(120, 196, 92))                                       # freshly cut strip
    # push reel mower
    d.line([(980, 1000), (640, 1720)], fill=(60, 60, 66), width=26)
    d.line([(880, 960), (1080, 1040)], fill=(60, 60, 66), width=26)
    d.ellipse((380, 1600, 700, 1920), fill=(196, 40, 40)); d.ellipse((470, 1690, 610, 1830), fill=(230, 220, 200))
    d.rectangle((520, 1700, 960, 1840), fill=(176, 34, 34))
    for k in range(5): d.line([(560 + 80 * k, 1710), (600 + 80 * k, 1830)], fill=(230, 220, 200), width=10)
    d.ellipse((800, 1640, 1080, 1920), fill=(196, 40, 40)); d.ellipse((880, 1720, 1000, 1840), fill=(230, 220, 200))
    return im


def field_plate():
    im = grad((250, 190, 140), (255, 236, 190), 0.5)
    glow(im, 720, 1100, 300, (255, 230, 160), 240, 70)
    d = ImageDraw.Draw(im)
    d.ellipse((620, 1000, 820, 1200), fill=(255, 236, 170))
    d.rectangle((0, 1200, W, H), fill=(150, 120, 70))
    for k in range(14):                                                    # furrows to the horizon
        d.line([(720, 1200), (-1600 + k * 330, H)], fill=(110, 86, 50), width=10)
    for k in range(7):                                                     # young plants
        for j in range(5):
            x = 200 + k * 180 + j * 10; y = 1500 + j * 220
            d.ellipse((x - 26 - j * 6, y - 18 - j * 4, x + 26 + j * 6, y + 18 + j * 4), fill=(96, 160, 70))
    figure(d, 1120, 1500, 0.55, cap=True)                                  # a farmer from behind
    return im


def letter_plate():
    im = Image.new('RGB', (W, H), (34, 30, 40)).convert('RGBA')
    d = ImageDraw.Draw(im)
    d.rectangle((300, 280, 1140, 1180), fill=(70, 90, 130))                  # window, evening sky
    d.rectangle((300, 280, 1140, 1180), outline=(20, 18, 24), width=30); d.line([(720, 280), (720, 1180)], fill=(20, 18, 24), width=24)
    d.ellipse((520, 760, 920, 1100), fill=(26, 26, 36)); d.rectangle((520, 930, 920, 1180), fill=(26, 26, 36))   # church dome
    d.polygon([(700, 760), (740, 760), (720, 640)], fill=(26, 26, 36)); d.line([(720, 600), (720, 660)], fill=(26, 26, 36), width=10)
    d.line([(700, 620), (740, 620)], fill=(26, 26, 36), width=8)
    glow(im, 820, 1700, 600, (255, 200, 130), 170, 140)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 1400, W, H), fill=WOOD)
    d.polygon([(380, 1560), (1100, 1500), (1180, 2100), (430, 2180)], fill=(246, 238, 218))   # the letter
    for k in range(12):
        y = 1610 + k * 44
        d.line([(450 + k * 4, y + 30 - k * 4), (1060 - (k % 4) * 60 + k * 4, y - 20 - k * 4)], fill=(50, 50, 80), width=5)
    d.line([(1150, 1900), (1300, 1640)], fill=(20, 20, 26), width=18)                          # pen
    return im


def paint(work):
    out = Path(work)
    for sub in ('shop', 'mower', 'field', 'letter'): (out / sub).mkdir(parents=True, exist_ok=True)
    workshop_plate().convert('RGB').save(out / 'shop' / '00.png')
    mower_plate().convert('RGB').save(out / 'mower' / '00.png')
    field_plate().convert('RGB').save(out / 'field' / '00.png')
    letter_plate().convert('RGB').save(out / 'letter' / '00.png')


YEL = dict(font='AlfaSlabOne-400', paper=(255, 214, 40), ink=(20, 20, 20), tape=False)
EPISODE = dict(
    chapter='A Lawnmower Instead',
    title="He Designed the AK-47. He Wished It Had Been a Lawnmower. #shorts",
    description=("Mikhail Kalashnikov designed the rifle that carries his name, the AK-47. On a visit to Germany in 2002 "
                 "he told journalists he would have preferred to invent something that helps people – a machine "
                 "that would help farmers with their work, a lawn mower, for example. Before his death in December 2013, "
                 "aged 94, he wrote to Patriarch Kirill, head of the Russian Orthodox Church, asking whether he was "
                 "guilty for the deaths caused by his rifle; as reported, he wrote that the pain in his soul was "
                 "unbearable. The letter was published by the Russian newspaper Izvestia in January 2014.\n"
                 "Sources: Christian Science Monitor (31 July 2002); Business Insider (2013); Al Jazeera, 'Kalashnikov "
                 "felt guilt for AK-47 victims' (13 Jan 2014); The Moscow Times (13 Jan 2014).\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['kalashnikov', 'mikhail kalashnikov', 'ak-47 history', 'inventor regret', 'cold war history',
          'true story', 'history', 'ww2 veterans', 'shorts'],
    voice='am_michael',
    punch=0.08,
    lines=["He wished his rifle had been a lawnmower.",
           "His design became the AK-forty-seven.",
           "Years later, he told reporters he would rather have invented something to help farmers.",
           "A lawnmower, for example.",
           "Before he died, Mikhail Kalashnikov wrote to the head of his church.",
           "He asked if he was guilty for the lives his rifle had taken.",
           "The pain in my soul, he wrote, is unbearable."],
    say={'Kalashnikov': 'Kuh-lash-nih-kov'},
    gaps=[0.15, 0.35, 0.4, 0.35, 0.45, 0.4, 0.45],
    display=[(1, 'ak-forty-seven.', 'AK-47.')],
    plates=[dict(stages=['shop/00.png']), dict(stages=['mower/00.png']), dict(stages=['field/00.png']),
            dict(stages=['letter/00.png'])],
    camera=[(0, 800, 1250, 2100), ('L0.end', 820, 1200, 1800),
            ('L1', 900, 1000, 1500), ('L1.end', 760, 1250, 2000),
            ('L2', 720, 2 * PH + 1350, 2300), ('L2.end', 820, 2 * PH + 1500, 1900),
            ('L3', 720, PH + 1450, 2200), ('L3.end', 700, PH + 1650, 1700),
            ('L4', 720, 3 * PH + 1300, 2300), ('L4.end', 760, 3 * PH + 1700, 1800),
            ('L5', 720, 3 * PH + 1060, 1900), ('L5.end', 720, 3 * PH + 1100, 1700),
            ('L6', 760, 3 * PH + 1850, 1500), ('END', 740, 3 * PH + 1550, 2200)],
    cards=[dict(at=0, until='L1.end', text='HIS REGRET', size=110, x=540, y=1500, rot=-3, **YEL)],
    caption=dict(y=0.86),
    stamps=[dict(at='L6:unbearable', text='UNBEARABLE', size=100, color=(170, 30, 24), x=540, y=330, rot=-5)],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.2, 0.35), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Cmaj9'], dict(bright=(0.4, 0.5), plucks=0.4)),
                         ('L4', 'END', ['Dm9', 'Esus'], dict(bright=(0.3, 0.2), gain=(1, 0.0), pulse=True))],
               events=[('L3:lawnmower', 'whoosh', dict(level=0.4))]),
)
