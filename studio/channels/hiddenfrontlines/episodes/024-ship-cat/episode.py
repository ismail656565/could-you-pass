"""HiddenFrontlines #024 — B tiny animal #2: Simon, ship's cat of HMS Amethyst, Yangtze 1949 (painted ship deck with the cat
huge, the frigate trapped on the river, the food store with rats, the Dickin Medal; numpy + Pillow). Facts: PDSA 'Simon'
(Dickin Medal 1949; HMS Amethyst hit by PLA artillery on the Yangtze; shrapnel wounds to his legs, burns to back and face;
ship stranded mid-river for weeks; hunted the rats attacking crew and food stores; lifted morale on daily rounds;
citation: "Served on HMS Amethyst during the Yangtse Incident, disposing of many rats though wounded by shell blast");
Veterans Affairs Canada 'Simon's story' (kept doing his job though injured; caught at least one rat a day, protecting the
food supply; visited wounded sailors in sick bay; the only Dickin Medal ever given to a cat; died November 1949 before
it was presented). Duration of the entrapment differs by source (PDSA ~10 weeks, VAC 101 days) -> narration says "for
weeks". The shelling itself is not shown; no gore, no people's likeness."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1440, 2560
PH = H
FD = Path(__file__).resolve().parents[4] / 'fonts'
BLACK, WHITE, NOSE = (28, 28, 32), (244, 244, 240), (226, 140, 140)
GREY, GREY_D = (150, 158, 166), (110, 118, 128)


def F(name, px): return ImageFont.truetype(str(FD / name), px)


def grad(top, low, k=0.8):
    y = np.linspace(0, 1, H)[:, None]
    a, b = np.array(top), np.array(low)
    s = a + (b - a) * np.clip(y / k, 0, 1)
    return Image.fromarray(np.repeat(s[:, None, :], W, axis=1).astype(np.uint8)).convert('RGBA')


def glow(im, cx, cy, r, col, a=150, blur=60):
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (a,))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(blur)))


def cat(d, cx, cy, s, bandage=True):
    """black-and-white (tuxedo) cat sitting, three-quarter view facing right; cy = chest centre"""
    E = lambda x, y, rx, ry, c: d.ellipse((cx + (x - rx) * s, cy + (y - ry) * s, cx + (x + rx) * s, cy + (y + ry) * s), fill=c)
    d.line([(cx - 230 * s, cy + 300 * s), (cx - 420 * s, cy + 250 * s), (cx - 470 * s, cy + 60 * s)], fill=BLACK,
           width=int(60 * s), joint='curve')                                                          # tail
    E(-470, 60, 30, 30, BLACK)
    E(-60, 170, 260, 230, BLACK)                                                                      # body / haunch
    E(60, 0, 170, 230, BLACK)                                                                         # chest
    E(110, 40, 90, 180, WHITE)                                                                        # white bib
    d.rounded_rectangle((cx + 40 * s, cy + 120 * s, cx + 120 * s, cy + 400 * s), int(40 * s), fill=BLACK)   # front legs
    d.rounded_rectangle((cx + 140 * s, cy + 120 * s, cx + 220 * s, cy + 400 * s), int(40 * s), fill=BLACK)
    E(80, 395, 55, 30, WHITE); E(180, 395, 55, 30, WHITE)                                            # white paws
    if bandage:
        d.rectangle((cx + 136 * s, cy + 220 * s, cx + 224 * s, cy + 290 * s), fill=(236, 230, 214))
        d.line([(cx + 136 * s, cy + 245 * s), (cx + 224 * s, cy + 265 * s)], fill=(200, 192, 176), width=int(6 * s))
    E(150, -240, 150, 135, BLACK)                                                                     # head
    for ex, sgn in ((60, -1), (240, 1)):                                                             # ears
        d.polygon([(cx + (ex - 60) * s, cy - 300 * s), (cx + (ex + sgn * 10) * s, cy - 440 * s), (cx + (ex + 60) * s, cy - 310 * s)], fill=BLACK)
        d.polygon([(cx + (ex - 30) * s, cy - 315 * s), (cx + (ex + sgn * 8) * s, cy - 405 * s), (cx + (ex + 30) * s, cy - 320 * s)], fill=(120, 80, 90))
    d.polygon([(cx + 150 * s, cy - 300 * s), (cx + 105 * s, cy - 180 * s), (cx + 195 * s, cy - 180 * s)], fill=WHITE)   # blaze
    E(150, -165, 80, 55, WHITE)                                                                       # muzzle
    d.polygon([(cx + 135 * s, cy - 205 * s), (cx + 165 * s, cy - 205 * s), (cx + 150 * s, cy - 185 * s)], fill=NOSE)
    for ex in (95, 205):                                                                              # eyes
        E(ex, -250, 30, 24, (150, 200, 90)); E(ex, -250, 9, 20, BLACK); E(ex + 8, -258, 6, 6, WHITE)
    for k in (-1, 1):                                                                                 # whiskers
        for j in range(3):
            d.line([(cx + (150 + k * 50) * s, cy - (165 - j * 12) * s), (cx + (150 + k * 220) * s, cy - (185 - j * 30) * s)],
                   fill=(230, 230, 230), width=max(2, int(4 * s)))


def ship(d, x, y, s, col=GREY, col2=GREY_D):
    """grey frigate, side view facing right"""
    d.polygon([(x - 620 * s, y - 60 * s), (x + 560 * s, y - 60 * s), (x + 680 * s, y - 120 * s), (x + 600 * s, y + 80 * s),
               (x - 600 * s, y + 80 * s)], fill=col)                                                  # hull
    d.rectangle((x - 600 * s, y + 40 * s, x + 600 * s, y + 80 * s), fill=col2)
    d.rectangle((x - 220 * s, y - 190 * s, x + 180 * s, y - 60 * s), fill=col)                        # superstructure
    d.rectangle((x - 120 * s, y - 280 * s, x + 80 * s, y - 190 * s), fill=col)                        # bridge
    d.rectangle((x - 30 * s, y - 330 * s, x + 50 * s, y - 230 * s), fill=col2)                        # funnel
    d.line([(x - 260 * s, y - 190 * s), (x - 260 * s, y - 500 * s)], fill=col2, width=int(12 * s))    # mast
    d.line([(x - 330 * s, y - 420 * s), (x - 190 * s, y - 420 * s)], fill=col2, width=int(8 * s))
    for gx in (-480, 400):                                                                            # turrets
        d.rounded_rectangle((x + (gx - 50) * s, y - 120 * s, x + (gx + 50) * s, y - 60 * s), int(20 * s), fill=col2)
        d.line([(x + gx * s, y - 95 * s), (x + (gx + 120) * s, y - 110 * s)], fill=col2, width=int(10 * s))
    for k in range(10): d.ellipse((x + (-160 + k * 30) * s, y - 150 * s, x + (-145 + k * 30) * s, y - 135 * s), fill=(60, 64, 70))


def deck_plate():
    im = grad((150, 190, 220), (240, 226, 200))
    glow(im, 1100, 500, 300, (255, 236, 190), 160, 100)
    d = ImageDraw.Draw(im)
    d.polygon([(0, 1250), (W, 1200), (W, 1320), (0, 1360)], fill=(176, 150, 110))                     # far river bank
    d.rectangle((0, 1300, W, 1560), fill=(168, 140, 96))                                               # muddy river
    d.rectangle((0, 300, 520, 1500), fill=GREY)                                                        # superstructure left
    d.rectangle((0, 300, 520, 360), fill=GREY_D)
    for k in range(3): d.ellipse((90 + k * 140, 520, 170 + k * 140, 600), fill=(60, 66, 74))           # portholes
    d.line([(0, 1420), (W, 1380)], fill=(90, 96, 104), width=12)                                       # guard rail
    d.line([(0, 1480), (W, 1440)], fill=(90, 96, 104), width=8)
    for x in range(40, W, 200): d.line([(x, 1380 - x * 0.03), (x, 1560)], fill=(90, 96, 104), width=10)
    d.polygon([(0, 1540), (W, 1500), (W, H), (0, H)], fill=(186, 150, 110))                            # wooden deck
    for k in range(14):
        y = 1560 + k * 75 + k * k * 2; d.line([(0, y), (W, y - 40)], fill=(160, 126, 90), width=5)
    d.ellipse((260, 2140, 1340, 2320), fill=(150, 120, 88))                                            # shadow
    cat(d, 700, 1500, 1.85)
    return im


def river_plate():
    im = grad((170, 186, 196), (226, 214, 190), 0.6)
    d = ImageDraw.Draw(im)
    d.polygon([(0, 1050), (300, 860), (620, 990), (980, 820), (W, 1000), (W, 1250), (0, 1250)], fill=(110, 140, 100))
    d.polygon([(0, 1150), (420, 1060), (900, 1120), (W, 1080), (W, 1280), (0, 1280)], fill=(90, 120, 84))
    d.rectangle((0, 1260, W, H), fill=(160, 128, 86))                                                  # wide brown river
    for k in range(16):
        y = 1400 + k * 70; x0 = (k * 173) % 900
        d.line([(x0, y), (x0 + 380, y)], fill=(182, 150, 108), width=6)
    for k in range(5):                                                                                 # drifting smoke, no fire
        glow(im, 520 + k * 60, 1000 - k * 120, 90 + 20 * k, (120, 120, 126), 110, 30)
    d = ImageDraw.Draw(im)
    ship(d, 700, 1500, 0.95)
    d.line([(1220, 1530), (1300, 1760)], fill=(60, 60, 66), width=10)                                  # anchor chain
    for k in range(8): d.ellipse((1215 + k * 10, 1530 + k * 29, 1235 + k * 10, 1552 + k * 29), outline=(60, 60, 66), width=5)
    return im


def rat(d, x, y, s, flip=1):
    c = (96, 86, 80)
    d.ellipse((x - 70 * s, y - 40 * s, x + 70 * s, y + 40 * s), fill=c)
    d.ellipse((x + flip * 50 * s - 40 * s, y - 50 * s, x + flip * 50 * s + 40 * s, y + 20 * s), fill=c)
    d.polygon([(x + flip * 80 * s, y - 30 * s), (x + flip * 130 * s, y - 5 * s), (x + flip * 80 * s, y + 10 * s)], fill=c)
    d.ellipse((x + flip * 40 * s - 18 * s, y - 70 * s, x + flip * 40 * s + 18 * s, y - 40 * s), fill=(170, 130, 130))
    d.line([(x - flip * 70 * s, y), (x - flip * 200 * s, y - 40 * s)], fill=(170, 130, 130), width=max(3, int(8 * s)))


def store_plate():
    im = Image.new('RGB', (W, H), (92, 80, 66)).convert('RGBA')
    glow(im, 720, 700, 500, (255, 226, 160), 130, 120)                                                # lamp light
    d = ImageDraw.Draw(im)
    for row in range(3):                                                                               # shelves with tins
        y = 520 + row * 380
        d.rectangle((60, y + 260, 1380, y + 290), fill=(70, 54, 40))
        for k in range(9):
            x = 110 + k * 140
            d.rectangle((x, y + 110, x + 110, y + 260), fill=(176, 60, 50) if (k + row) % 3 else (200, 190, 160))
            d.rectangle((x, y + 150, x + 110, y + 190), fill=(236, 226, 200))
    for k, x in enumerate((140, 470, 820, 1150)):                                                      # flour sacks
        d.rounded_rectangle((x, 1720, x + 290, 2150), 90, fill=(222, 208, 176))
        d.polygon([(x + 90, 1720), (x + 145, 1650), (x + 200, 1720)], fill=(206, 190, 156))
    d.rectangle((0, 2150, W, H), fill=(120, 96, 70))
    rat(d, 1120, 2200, 1.3, 1); rat(d, 1150, 1660, 1.0, 1); rat(d, 260, 1650, 0.9, -1)
    d.ellipse((300, 2420, 1300, 2520), fill=(96, 76, 56))
    cat(d, 640, 2080, 0.95, bandage=True)
    return im


def medal_plate():
    im = grad((30, 40, 60), (70, 60, 70))
    glow(im, 720, 1300, 620, (255, 220, 150), 120, 120)
    d = ImageDraw.Draw(im)
    for k, c in enumerate([(40, 120, 70), (80, 56, 40), (140, 190, 220), (80, 56, 40), (40, 120, 70)]):   # ribbon
        d.polygon([(520 + k * 80, 380), (600 + k * 80, 380), (600 + k * 80 * 0.6 + 32, 1000), (520 + k * 80 * 0.6 + 32, 1000)], fill=c)
    d.rectangle((520, 360, 920, 400), fill=(170, 140, 80))
    d.ellipse((370, 960, 1070, 1660), fill=(150, 104, 52))                                             # bronze medallion
    d.ellipse((420, 1010, 1020, 1610), fill=(186, 134, 70))
    d.ellipse((470, 1060, 970, 1560), outline=(140, 96, 48), width=12)
    d.polygon([(720, 1140), (880, 1310), (720, 1480), (560, 1310)], fill=(160, 112, 58))
    cat(d, 680, 1850, 0.65, bandage=False)
    return im


def paint(work):
    out = Path(work)
    for sub in ('deck', 'river', 'store', 'medal'): (out / sub).mkdir(parents=True, exist_ok=True)
    deck_plate().convert('RGB').save(out / 'deck' / '00.png')
    river_plate().convert('RGB').save(out / 'river' / '00.png')
    store_plate().convert('RGB').save(out / 'store' / '00.png')
    medal_plate().convert('RGB').save(out / 'medal' / '00.png')


YEL = dict(font='AlfaSlabOne-400', paper=(255, 214, 40), ink=(20, 20, 20), tape=False)
EPISODE = dict(
    chapter='The Ship\'s Cat',
    title="A Wounded Cat Kept a Trapped Warship Going. He Got a Medal. #shorts",
    description=("In 1949 the British frigate HMS Amethyst was shelled on China's Yangtze River and trapped there for weeks. "
                 "Her ship's cat, Simon, was wounded too – shrapnel in his legs, burns to his back and face. He went back "
                 "to work anyway: hunting the rats that were raiding the food stores, at least one a day, and visiting "
                 "wounded sailors in sick bay. He was awarded the PDSA Dickin Medal – \"disposing of many rats though "
                 "wounded by shell blast\" – and is still the only cat ever to receive it. He died in November 1949, "
                 "before it could be presented.\n"
                 "Sources: PDSA, Dickin Medal recipients, 'Simon'; Veterans Affairs Canada, Tales of Animals in War, "
                 "'Simon's story'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['simon the cat', 'hms amethyst', 'dickin medal', 'ship cat', 'yangtze incident', 'animals in war',
          'royal navy', 'war animals', 'military history', 'shorts'],
    voice='am_michael',
    punch=0.08,
    lines=["A wounded cat. A trapped warship.",
           "Burns on his face, shrapnel in his legs. He went back to work anyway.",
           "Rats were raiding the food stores, and the shelled ship was stuck on the river for weeks.",
           "He hunted them, day after day, and visited the wounded sailors in sick bay.",
           "His name was Simon, the ship's cat of HMS Amethyst, on China's Yangtze River in nineteen forty-nine.",
           "He was awarded the Dickin Medal for animal bravery. He is still the only cat ever to receive it."],
    gaps=[0.15, 0.3, 0.4, 0.35, 0.4, 0.4],
    display=[(4, 'nineteen', '1949.'), (4, 'forty-nine.', '')],
    plates=[dict(stages=['deck/00.png']), dict(stages=['river/00.png']), dict(stages=['store/00.png']),
            dict(stages=['medal/00.png'])],
    camera=[(0, 880, 1250, 1700), ('L0.end', 820, 1350, 2000),
            ('L1', 960, 1550, 1500), ('L1.end', 900, 1500, 1800),
            ('L2', 720, PH + 1300, 2300), ('L2@0.8', 720, PH + 1400, 1900),
            ('L3', 760, 2 * PH + 1650, 1900), ('L3.end', 760, 2 * PH + 1750, 1650),
            ('L4', 720, 1300, 2500), ('L4.end', 760, 1350, 2200),
            ('L5', 720, 3 * PH + 1300, 2450), ('END', 720, 3 * PH + 1250, 2000)],
    cards=[dict(at=0, until='L1-0.1', text='MEDAL?', size=170, x=540, y=300, rot=-4, **YEL)],
    caption=dict(y=0.86),
    stamps=[dict(at='L5:Dickin', text='DICKIN MEDAL', size=100, color=(170, 30, 24), x=540, y=300, rot=-5, until='END')],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Esus', 'Dm9'], dict(bright=(0.35, 0.5), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.45, 0.3), gain=(1, 0.0)))],
               events=[('L5:Dickin', 'impact', dict(level=0.45))]),
)
