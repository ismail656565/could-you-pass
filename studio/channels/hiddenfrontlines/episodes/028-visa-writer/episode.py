"""HiddenFrontlines #028 — B CHOICE-PARADOX "told NO, did it anyway": Chiune Sugihara, Japan's consul in Kaunas
(Kovno), Lithuania, wrote transit visas by hand for refugees in summer 1940 against Tokyo's instructions.
Respectful: no portraits, figures only from behind as silhouettes. Plates: the figure from behind at a desk, pen + stack
of papers huge under a lamp (frame 0, yellow box TOLD NO), families waiting at a consulate gate, a departing train at a
station, a young tree (Yad Vashem's Righteous Among the Nations).
Facts (Yad Vashem, 'Visas to Japan' – Righteous Among the Nations story: consul in Kovno from Nov 1939; asked Tokyo,
by his wife's account three times, each answer the same – no visas; issued between 2,100 and 3,500 transit visas;
"it is said that he was stamping passports even at the railway station, as he was leaving Lithuania"; recognised by
Yad Vashem in 1984. USHMM Holocaust Encyclopedia, 'Chiune (Sempo) Sugihara': visas issued in summer 1940 to 2,140
people, covering about 300 more, mostly children; Tokyo cabled not to give visas without entry papers and funds; Japan
the only transit route out of the Soviet Union; gave visas until closing the consulate before leaving in early
September 1940; title conferred 1984, ceremony January 1985). Numbers kept to "more than two thousand"."""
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


def snowfall(im, seed, n=260):
    d = ImageDraw.Draw(im); rng = np.random.default_rng(seed)
    for _ in range(n):
        x, y, r = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(3, 9)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(240, 244, 255, 210))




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


def wire(d, y0, y1, x0=0, x1=W, posts=(160, 560, 880, 1280), col=(40, 42, 48)):
    for px in posts:
        d.rectangle((px - 18, y0 - 60, px + 18, y1), fill=col)
        d.polygon([(px - 18, y0 - 60), (px + 18, y0 - 60), (px + 70, y0 - 150), (px + 40, y0 - 160)], fill=col)
    for k in range(9):
        yy = y0 + k * (y1 - y0) / 9
        d.line([(x0, yy), (x1, yy + 6)], fill=col, width=5)
        for bx in range(int(x0) + 30, int(x1), 90):
            d.line([(bx - 10, yy - 10), (bx + 10, yy + 12)], fill=col, width=4)


def lamp_glow(im, cx, cy, r, a=170):
    glow(im, cx, cy, r, (255, 206, 140), a, 140)


def desk_plate():
    im = Image.new('RGB', (W, H), (44, 32, 26)).convert('RGBA')
    lamp_glow(im, 760, 1450, 700, 190)
    d = ImageDraw.Draw(im)
    figure(d, 430, 1080, 1.05, cap=False)                                      # the consul, from behind
    d.line([(540, 1160), (600, 1400)], fill=COAT, width=70)                     # his writing arm
    d.rectangle((0, 1560, W, H), fill=WOOD)                                    # desk top (hides the legs)
    for k in range(6): d.line([(0, 1620 + k * 150), (W, 1600 + k * 160)], fill=WOOD_D, width=6)
    for k in range(9):                                                         # stack of visa papers
        y = 1800 - k * 22
        d.polygon([(620, y), (1180, y - 30), (1230, y + 120), (660, y + 150)], fill=(244, 236, 214) if k % 2 else (232, 222, 196))
    d.polygon([(700, 1560), (1240, 1520), (1290, 1720), (740, 1760)], fill=(250, 244, 226))   # the page he writes
    for k in range(7):
        d.line([(760, 1590 + k * 22), (1180 - (k % 3) * 70, 1555 + k * 22)], fill=(60, 60, 80), width=5)
    d.ellipse((1010, 1620, 1110, 1680), outline=(170, 40, 40), width=8)                    # a stamp mark
    d.line([(600, 1420), (900, 1690)], fill=(20, 20, 26), width=24)                         # the pen in the hand
    d.line([(900, 1690), (930, 1720)], fill=(200, 170, 90), width=8)
    d.ellipse((550, 1350, 670, 1470), fill=(214, 178, 146))
    d.polygon([(1180, 600), (1320, 600), (1400, 900), (1100, 900)], fill=(52, 64, 54))      # desk lamp
    d.rectangle((1240, 900, 1262, 1540), fill=(40, 40, 44))
    return im


def queue_plate():
    im = grad((150, 184, 214), (236, 226, 196), 0.7)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 1700, W, H), fill=(196, 182, 150))
    d.rectangle((760, 700, 1440, 1720), fill=(214, 200, 176))                  # the consulate house
    d.polygon([(720, 720), (1100, 480), (1480, 720)], fill=(150, 90, 70))
    for wx in (860, 1080, 1280):
        d.rectangle((wx - 60, 880, wx + 60, 1060), fill=(90, 104, 120))
    d.rectangle((560, 1300, 620, 1760), fill=(40, 42, 48)); d.rectangle((560, 1300, 1440, 1330), fill=(40, 42, 48))  # fence
    for bx in range(600, 1440, 60): d.rectangle((bx, 1330, bx + 14, 1740), fill=(40, 42, 48))
    rng = np.random.default_rng(28)
    for k in range(9):                                                          # waiting families from behind
        x = 520 - k * 70 + rng.uniform(-15, 15); y = 1500 + k * 90; s = 0.42 + k * 0.05
        figure(d, x, y, s, cap=bool(k % 2))
        if k % 3 == 1: figure(d, x + 120 * s, y + 230 * s, s * 0.55, cap=False)  # a child
    return im


def train_plate():
    im = grad((70, 78, 96), (170, 166, 156), 0.7)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 1780, W, H), fill=(110, 104, 96))                            # platform
    d.rectangle((0, 1000, W, 1740), fill=(46, 52, 44))                           # carriage
    for wx in (180, 560, 940, 1320):
        d.rectangle((wx - 140, 1120, wx + 140, 1380), fill=(214, 196, 150))
    d.rectangle((0, 1740, W, 1790), fill=(24, 24, 28))
    for wx in (300, 700, 1100): d.ellipse((wx - 90, 1700, wx + 90, 1880), fill=(24, 24, 28))
    figure(d, 560, 1180, 0.55, cap=False)                                         # in the window, from behind
    d.rectangle((0, 1380, W, 1740), fill=(46, 52, 44))                            # carriage wall hides the legs
    for k, (x, y, r) in enumerate(((700, 1300, 10), (790, 1240, -14), (880, 1330, 6))):   # papers handed out
        p = Image.new('RGBA', (150, 110), (244, 236, 214, 255)).rotate(r, expand=True)
        im.alpha_composite(p, (x, y))
    for k in range(5):
        figure(d, 900 + k * 110, 1850 + (k % 2) * 30, 0.5, cap=bool(k % 2))
    glow(im, 720, 700, 500, (240, 240, 250), 90, 120)                             # steam
    return im


def tree_plate():
    im = grad((206, 222, 214), (246, 240, 222), 0.7)
    glow(im, 720, 1100, 600, (255, 240, 200), 160, 140)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 1800, W, H), fill=(176, 160, 126))
    d.polygon([(700, 1810), (740, 1810), (750, 1300), (690, 1300)], fill=(96, 70, 46))
    for (x, y, r) in ((720, 1150, 260), (560, 1280, 180), (880, 1280, 180), (720, 960, 170)):
        d.ellipse((x - r, y - r, x + r, y + r), fill=(84, 130, 76))
    d.rectangle((560, 1800, 880, 1900), fill=(150, 146, 138))                    # plaque stone, no text
    return im


def paint(work):
    out = Path(work)
    for sub in ('desk', 'queue', 'train', 'tree'): (out / sub).mkdir(parents=True, exist_ok=True)
    desk_plate().convert('RGB').save(out / 'desk' / '00.png')
    queue_plate().convert('RGB').save(out / 'queue' / '00.png')
    train_plate().convert('RGB').save(out / 'train' / '00.png')
    tree_plate().convert('RGB').save(out / 'tree' / '00.png')


YEL = dict(font='AlfaSlabOne-400', paper=(255, 214, 40), ink=(20, 20, 20), tape=False)
EPISODE = dict(
    chapter='He Kept Writing',
    title="His Government Said No. He Wrote Visas for Thousands Anyway. #shorts",
    description=("In summer 1940, refugees, many of them Jewish families from Poland, lined up outside the Japanese "
                 "consulate in Kaunas (Kovno), Lithuania. Consul Chiune Sugihara asked Tokyo for permission to give them "
                 "transit visas through Japan, and was told no. He wrote the visas anyway, by hand – for more than two "
                 "thousand people, with many more covered on family visas – and it is said he was still stamping "
                 "passports at the railway station as he left Lithuania. The visas let many of them cross the Soviet "
                 "Union to Japan and get out of Europe. Yad Vashem recognised him as Righteous Among the Nations in 1984.\n"
                 "Sources: Yad Vashem, 'Visas to Japan' (Righteous Among the Nations); United States Holocaust Memorial "
                 "Museum, Holocaust Encyclopedia, 'Chiune (Sempo) Sugihara'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['chiune sugihara', 'sugihara visas', 'righteous among the nations', 'ww2 stories', 'ww2 history',
          'true story', 'holocaust rescuer', 'history', 'shorts'],
    voice='am_michael',
    punch=0.08,
    lines=["His government said no. He kept writing.",
           "By hand, he wrote visas for more than two thousand refugees.",
           "Lithuania, summer nineteen forty. Families lined up outside the Japanese consulate.",
           "The consul, Chiune Sugihara, asked Tokyo for permission. The answer was no.",
           "He kept writing anyway, until the day he had to leave the country.",
           "His visas let many families cross Russia to Japan, and get out of Europe.",
           "Israel's Yad Vashem later named him Righteous Among the Nations."],
    say={'Sugihara': 'Soo-ghee-hah-rah', 'Chiune': 'Chee-oo-neh', 'Vashem': 'Vah-shem'},
    gaps=[0.15, 0.35, 0.4, 0.35, 0.4, 0.4, 0.4],
    display=[(1, 'two', '2,000+'), (1, 'thousand', ''), (2, 'nineteen', '1940.'), (2, 'forty.', '')],
    plates=[dict(stages=['desk/00.png']), dict(stages=['queue/00.png']), dict(stages=['train/00.png']),
            dict(stages=['tree/00.png'])],
    camera=[(0, 760, 1450, 2000), ('L0.end', 800, 1550, 1700),
            ('L1', 900, 1640, 1300), ('L1.end', 760, 1500, 1900),
            ('L2', 720, PH + 1350, 2300), ('L2.end', 560, PH + 1600, 1900),
            ('L3', 760, 1450, 2200), ('L3.end', 800, 1550, 1800),
            ('L4', 720, 2 * PH + 1400, 2300), ('L4.end', 760, 2 * PH + 1350, 1800),
            ('L5', 640, PH + 1500, 2200), ('L5.end', 720, PH + 1400, 2400),
            ('L6', 720, 3 * PH + 1350, 2300), ('END', 720, 3 * PH + 1300, 2450)],
    cards=[dict(at=0, until='L1.end', text='TOLD NO', size=110, x=540, y=560, rot=-3, **YEL)],
    caption=dict(y=0.86),
    stamps=[dict(at='L4:anyway', until='L5', text='HE KEPT WRITING', size=84, color=(170, 30, 24), x=540, y=300, rot=-6),
            dict(at='L6:righteous', text='RIGHTEOUS', size=100, color=(170, 30, 24), x=540, y=300, rot=-5)],
    music=dict(sections=[(0, 'L3', ['Dm9', 'Am9'], dict(bright=(0.2, 0.35), pulse=True, ticks=True)),
                         ('L3', 'L5', ['Esus', 'Dm9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L5', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.45, 0.3), gain=(1, 0.0), plucks=0.3))],
               events=[('L3:no', 'impact', dict(level=0.4)), ('L4:anyway', 'impact', dict(level=0.4))]),
)
