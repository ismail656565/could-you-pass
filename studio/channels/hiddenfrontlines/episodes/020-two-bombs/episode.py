"""HiddenFrontlines #020 — format B: Tsutomu Yamaguchi, the man officially recognised as a survivor of both atomic
bombings (painted dusk road + distant cloud, Nagasaki harbour with shipyard cranes, the 2009 certificate; numpy + Pillow).
Facts: Japan Times 26 Mar 2009 'Man, 93, officially declared survivor of both bombs' (first person officially certified
as a survivor of both bombings; in Hiroshima on a business trip on 6 Aug 1945, burned on the upper body; returned home to
Nagasaki before the second attack on 9 Aug; quote "My double radiation exposure is now an official government record");
CBS News / ABC News Jan 2010 obituaries (engineer on a business trip for a shipbuilding company; Nagasaki bombed three
days after Hiroshima; died aged 93 of stomach cancer). Figure in back view only, no likeness, no injuries shown, no gore."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1440, 2560
PH = H
FONT = Path(__file__).resolve().parents[4] / 'fonts' / 'AlfaSlabOne-400.woff'


def sky(top, low):
    y = np.linspace(0, 1, H)[:, None]
    a, b = np.array(top), np.array(low)
    s = a + (b - a) * np.clip(y / 0.75, 0, 1)
    return Image.fromarray(np.repeat(s[:, None, :], W, axis=1).astype(np.uint8)).convert('RGBA')


def cloud(im, cx, base, s, col=(236, 226, 214)):
    """distant pale cloud column: stem + rounded cap (soft, no fire)"""
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    d.polygon([(cx - 70 * s, base), (cx + 70 * s, base), (cx + 45 * s, base - 520 * s), (cx - 45 * s, base - 520 * s)],
              fill=col + (230,))
    for dx, dy, r in ((0, -640, 230), (-170, -590, 160), (170, -590, 160), (-90, -760, 170), (100, -760, 170), (0, -840, 150)):
        d.ellipse((cx + (dx - r) * s, base + (dy - r) * s, cx + (dx + r) * s, base + (dy + r) * s), fill=col + (240,))
    for dx, r in ((-200, 120), (0, 150), (200, 120)):
        d.ellipse((cx + (dx - r) * s, base - 60 * s, cx + (dx + r) * s, base + 40 * s), fill=col + (200,))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(6)))
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse(
        (cx - 120 * s, base - 900 * s, cx + 250 * s, base - 560 * s), fill=(150, 130, 130, 70))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(50)))


def year(im, text, y, alpha=100):
    f = ImageFont.truetype(str(FONT), 420)
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    bb = d.textbbox((0, 0), text, font=f)
    d.text(((W - bb[2] - bb[0]) / 2, y), text, font=f, fill=(255, 255, 255, alpha))
    im.alpha_composite(g)


def man(d, x, y, s, suit=(46, 50, 58)):
    """man in back view, jacket + trousers + briefcase, no face"""
    d.rounded_rectangle((x - 95 * s, y - 330 * s, x + 95 * s, y - 20 * s), int(30 * s), fill=suit)            # jacket
    d.rounded_rectangle((x - 125 * s, y - 310 * s, x - 80 * s, y - 60 * s), int(20 * s), fill=suit)            # arms
    d.rounded_rectangle((x + 80 * s, y - 310 * s, x + 125 * s, y - 60 * s), int(20 * s), fill=suit)
    d.rounded_rectangle((x - 80 * s, y - 40 * s, x - 8 * s, y + 260 * s), int(14 * s), fill=(34, 36, 42))      # legs
    d.rounded_rectangle((x + 8 * s, y - 40 * s, x + 80 * s, y + 260 * s), int(14 * s), fill=(34, 36, 42))
    d.ellipse((x - 62 * s, y - 455 * s, x + 62 * s, y - 320 * s), fill=(30, 26, 24))                           # hair (back)
    d.rectangle((x + 110 * s, y - 70 * s, x + 230 * s, y + 20 * s), fill=(96, 64, 40))                          # briefcase
    d.rectangle((x + 150 * s, y - 90 * s, x + 190 * s, y - 70 * s), fill=(96, 64, 40))


def road_plate():
    im = sky((60, 72, 110), (236, 170, 120))
    year(im, '1945', 300)
    cloud(im, 1010, 1600, 1.0)
    d = ImageDraw.Draw(im)
    d.polygon([(0, 1560), (380, 1480), (820, 1540), (1200, 1470), (W, 1520), (W, H), (0, H)], fill=(70, 66, 74))   # hills
    d.polygon([(560, 1560), (880, 1560), (1300, H), (140, H)], fill=(150, 132, 112))                            # road
    for k in range(6):
        yy = 1640 + k * 150; d.rectangle((706, yy, 734, yy + 70), fill=(220, 206, 180))
    man(d, 560, 2120, 1.6)
    return im


def harbour_plate(k):
    im = sky((110, 150, 190), (240, 210, 170))
    if k: cloud(im, 760, 1350, 1.0)
    d = ImageDraw.Draw(im)
    d.polygon([(0, 1250), (260, 1050), (520, 1200), (780, 1000), (1100, 1180), (W, 1060), (W, 1500), (0, 1500)], fill=(80, 104, 90))
    d.polygon([(0, 1380), (300, 1300), (700, 1360), (1100, 1290), (W, 1350), (W, 1520), (0, 1520)], fill=(64, 84, 74))
    for j in range(22):                                                                          # houses on the slopes
        x = 60 + j * 62; y = 1400 + (j * 37) % 90
        d.rectangle((x, y, x + 46, y + 40), fill=(210, 200, 186)); d.polygon([(x - 6, y), (x + 23, y - 22), (x + 52, y)], fill=(90, 70, 70))
    d.rectangle((0, 1520, W, H), fill=(52, 82, 112))                                              # harbour water
    for j in range(16):
        yy = 1560 + j * 60; d.line([(0, yy), (W, yy + 6)], fill=(70, 100, 130), width=4)
    for cx in (260, 560, 1180):                                                                   # shipyard cranes
        d.rectangle((cx - 14, 1180, cx + 14, 1560), fill=(40, 40, 46))
        d.rectangle((cx - 180, 1180, cx + 220, 1206), fill=(40, 40, 46))
        d.line([(cx, 1180), (cx - 160, 1206)], fill=(40, 40, 46), width=8); d.line([(cx, 1180), (cx + 200, 1206)], fill=(40, 40, 46), width=8)
        d.line([(cx + 190, 1206), (cx + 190, 1380)], fill=(40, 40, 46), width=5)
    d.polygon([(300, 1700), (1150, 1700), (1080, 1830), (380, 1830)], fill=(70, 70, 80))           # ship hull in the yard
    d.rectangle((560, 1600, 820, 1700), fill=(90, 90, 100))
    d.rectangle((0, 2200, W, H), fill=(110, 96, 80))                                              # quay
    man(d, 400, 2330, 1.3)
    return im


def record_plate():
    im = sky((40, 46, 70), (120, 96, 90))
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((220, 700, 1220, 1900), fill=(255, 220, 150, 90))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(90)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((300, 700, 1140, 1850), 18, fill=(244, 236, 216))                           # the certificate
    d.rectangle((340, 740, 1100, 1810), outline=(150, 120, 80), width=6)
    f = ImageFont.truetype(str(FONT), 150)
    bb = d.textbbox((0, 0), '2009', font=f); d.text(((W - bb[2]) / 2, 820), '2009', font=f, fill=(60, 50, 40))
    for j in range(9):
        yy = 1080 + j * 60; d.rectangle((420, yy, 1020 - (j % 3) * 90, yy + 16), fill=(150, 140, 125))
    d.ellipse((800, 1560, 1000, 1760), fill=(190, 40, 36)); d.ellipse((835, 1595, 965, 1725), outline=(240, 200, 190), width=8)
    d.rectangle((0, 2150, W, H), fill=(70, 56, 50))
    man(d, 720, 2330, 1.1, suit=(70, 70, 76))
    return im


def paint(work):
    out = Path(work)
    for sub in ('road', 'harbour', 'record'): (out / sub).mkdir(parents=True, exist_ok=True)
    road_plate().convert('RGB').save(out / 'road' / '00.png')
    for k in range(2): harbour_plate(k).convert('RGB').save(out / 'harbour' / ('%02d.png' % k))
    record_plate().convert('RGB').save(out / 'record' / '00.png')


YEL = dict(font='AlfaSlabOne-400', paper=(255, 214, 40), ink=(20, 20, 20), tape=False)
EPISODE = dict(
    chapter='Three Days Apart',
    title="He Survived Both Atomic Bombs. Three Days Apart. #shorts",
    description=("Tsutomu Yamaguchi was an engineer on a business trip for a shipbuilding company in Hiroshima when the "
                 "first atomic bomb fell on 6 August 1945. He was burned on the upper body. He went home to Nagasaki – "
                 "and on 9 August, three days later, the second bomb fell there. He survived again. In 2009, at 93, he "
                 "became the first person officially certified by Japan as a survivor of both bombings. He later said: "
                 "\"My double radiation exposure is now an official government record.\" He died in January 2010, aged 93.\n"
                 "Sources: The Japan Times (26 March 2009) 'Man, 93, officially declared survivor of both bombs'; "
                 "CBS News (Jan 2010) 'Survivor of Hiroshima, Nagasaki bombs dies'; ABC News (Jan 2010).\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['tsutomu yamaguchi', 'hiroshima', 'nagasaki', 'survived both atomic bombs', 'ww2 stories', 'world war 2',
          'history', 'true war stories', 'military history', 'shorts'],
    voice='am_michael',
    punch=0.08,
    lines=["He survived the first atomic bomb. Then he went home.",
           "Home was Nagasaki. Three days later, the second bomb fell there.",
           "He was an engineer on a business trip in Hiroshima. The first blast burned his upper body.",
           "In Nagasaki, he survived again.",
           "His name was Tsutomu Yamaguchi.",
           "In two thousand nine, Japan certified him as a survivor of both bombs.",
           "He was the first person ever on that record. He lived to ninety-three."],
    gaps=[0.15, 0.35, 0.4, 0.35, 0.4, 0.3, 0.35],
    display=[(5, 'two', '2009,'), (5, 'thousand', ''), (5, 'nine,', ''), (6, 'ninety-three.', '93.')],
    plates=[dict(stages=['road/00.png']),
            dict(stages=['harbour/00.png', 'harbour/01.png'], show=[(0, 0), ('L1:second', 1)]),
            dict(stages=['record/00.png'])],
    camera=[(0, 720, 1380, 2300), ('L0.end', 760, 1450, 2100),
            ('L1', 720, PH + 1300, 2500), ('L1:second', 740, PH + 1250, 2300), ('L1.end', 720, PH + 1300, 2200),
            ('L2', 720, 1380, 2500), ('L2.end', 680, 1500, 2100),
            ('L3', 720, PH + 1300, 2400), ('L3.end', 700, PH + 1500, 2000),
            ('L4', 720, 2 * PH + 1300, 2500), ('L5', 720, 2 * PH + 1250, 2100), ('L5.end', 720, 2 * PH + 1250, 2000),
            ('L6', 720, 2 * PH + 1400, 2300), ('END', 720, 2 * PH + 1300, 2500)],
    cards=[dict(at=0, until='L1-0.2', text='BOTH BOMBS', size=100, x=430, y=700, rot=-2, **YEL)],
    caption=dict(y=0.86),
    stamps=[dict(at='L3:survived', text='SURVIVED TWICE', size=96, color=(170, 30, 24), x=540, y=240, rot=-4, until='L4')],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Esus', 'Dm9'], dict(bright=(0.35, 0.5), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.4, 0.3), gain=(1, 0.0)))],
               events=[('L1:second', 'impact', dict(level=0.4))]),
)
