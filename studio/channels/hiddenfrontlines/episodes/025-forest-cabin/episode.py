"""HiddenFrontlines #025 — B CHOICE-PARADOX, seasonal (hold_until 2026-12-23): the Vincken cabin, Christmas Eve 1944.
Painted night forest, snow, a tiny cabin with warm window light; figures only from behind as silhouettes (no likeness, no
insignia, no violence). Plates: the door (three Americans, then four Germans), the rifles left outside by the woodpile,
seven young soldiers at one table, dawn: the groups part.
Facts (son Fritz Vincken's account, Reader's Digest, January 1973 'Truce in the Forest', as retold by the American
Battle Monuments Commission 'Christmas Eve 1944: A Brief Moment of Peace' and Stars and Stripes / Washington Post,
24 Dec 2022): Christmas Eve 1944, a small cabin in the Hürtgen Forest near the Belgian border; Elisabeth Vincken and
her son Fritz (12); three American soldiers arrived, one badly wounded; then four German soldiers; she said there would be
no shooting here on the Holy Night; the Germans left their weapons outside (by the door / woodpile) and she took the
Americans' guns as well; they shared one dinner; next morning the German corporal showed the Americans the way back to
their lines and the groups parted. Meal details differ between retellings -> not narrated."""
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


def fir(d, x, y, s, col=(18, 34, 40)):
    for k in range(4):
        w, top = (260 - k * 50) * s, y - (220 + k * 170) * s
        d.polygon([(x - w, top + 260 * s), (x, top), (x + w, top + 260 * s)], fill=col)
    d.rectangle((x - 25 * s, y, x + 25 * s, y + 80 * s), fill=col)


def soldier(d, x, y, s, helmet='round', lean=0):
    """silhouette from behind: coat, shoulders, helmet (round = M1-like dome, flared = brimmed with side flare)"""
    d.polygon([(x - 120 * s + lean, y), (x + 120 * s + lean, y), (x + 150 * s, y + 520 * s), (x - 150 * s, y + 520 * s)], fill=SIL)
    d.rectangle((x - 110 * s, y + 500 * s, x - 30 * s, y + 700 * s), fill=SIL)
    d.rectangle((x + 30 * s, y + 500 * s, x + 110 * s, y + 700 * s), fill=SIL)
    d.ellipse((x - 75 * s + lean, y - 150 * s, x + 75 * s + lean, y + 20 * s), fill=SIL)              # head
    if helmet == 'round':
        d.chord((x - 100 * s + lean, y - 190 * s, x + 100 * s + lean, y + 10 * s), 180, 360, fill=SIL)
    else:
        d.chord((x - 95 * s + lean, y - 195 * s, x + 95 * s + lean, y + 5 * s), 180, 360, fill=SIL)
        d.polygon([(x - 95 * s + lean, y - 95 * s), (x - 130 * s + lean, y - 40 * s), (x + 130 * s + lean, y - 40 * s),
                   (x + 95 * s + lean, y - 95 * s)], fill=SIL)


def cabin(im, d, x, y, s, door=True):
    d.polygon([(x - 420 * s, y - 380 * s), (x, y - 700 * s), (x + 420 * s, y - 380 * s)], fill=(60, 44, 36))      # roof
    d.polygon([(x - 460 * s, y - 370 * s), (x, y - 730 * s), (x + 460 * s, y - 370 * s), (x + 420 * s, y - 330 * s),
               (x, y - 640 * s), (x - 420 * s, y - 330 * s)], fill=SNOW)                                          # snow on roof
    d.rectangle((x - 380 * s, y - 380 * s, x + 380 * s, y + 120 * s), fill=WOOD)
    for k in range(8): d.line([(x - 380 * s, y - 330 * s + k * 60 * s), (x + 380 * s, y - 330 * s + k * 60 * s)], fill=WOOD_D, width=int(6 * s))
    glow(im, x + 200 * s, y - 180 * s, 220 * s, WARM, 150, 60)
    d = ImageDraw.Draw(im)
    d.rectangle((x + 110 * s, y - 280 * s, x + 290 * s, y - 100 * s), fill=WARM)                                  # window
    d.line([(x + 200 * s, y - 280 * s), (x + 200 * s, y - 100 * s)], fill=WOOD_D, width=int(10 * s))
    if door:
        glow(im, x - 150 * s, y - 60 * s, 260 * s, WARM, 160, 70)
        d = ImageDraw.Draw(im)
        d.rectangle((x - 260 * s, y - 260 * s, x - 60 * s, y + 120 * s), fill=(255, 210, 140))                    # open door
    d.rectangle((x - 460 * s, y + 110 * s, x + 460 * s, y + 160 * s), fill=SNOW_S)
    return d


def door_plate(stage):
    im = grad(NIGHT_T, NIGHT_L, 0.7)
    d = ImageDraw.Draw(im)
    for fx, fs in ((120, 1.2), (1320, 1.4), (300, 0.8), (1150, 0.9)): fir(d, fx, 1250, fs)
    d.rectangle((0, 1350, W, H), fill=SNOW)
    d = cabin(im, d, 720, 1300, 1.25)
    d.ellipse((150, 2250, 1300, 2420), fill=SNOW_S)
    soldier(d, 200, 1640, 0.75, 'round'); soldier(d, 360, 1660, 0.75, 'round', lean=-20)
    soldier(d, 300, 1820, 0.7, 'round', lean=25)                                                      # helping the wounded one
    if stage:
        for k, (x, yy) in enumerate(((960, 1660), (1100, 1640), (1240, 1680), (1360, 1720))):
            soldier(d, x, yy, 0.68, 'flared')
    snowfall(im, 11 + stage)
    return im


def guns_plate():
    im = grad(NIGHT_T, NIGHT_L, 0.6)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 1300, W, H), fill=SNOW)
    d.rectangle((0, 300, 700, 1700), fill=WOOD)                                                         # cabin wall
    for k in range(20): d.line([(0, 330 + k * 70), (700, 330 + k * 70)], fill=WOOD_D, width=7)
    glow(im, 520, 1100, 360, WARM, 170, 90)
    d = ImageDraw.Draw(im)
    d.rectangle((380, 650, 660, 1700), fill=(255, 210, 140))                                          # the warm doorway
    for k in range(6):                                                                                # woodpile logs
        for j in range(4 - k // 2):
            cx, cy = 1120 + j * 120 + (k % 2) * 60, 1660 - k * 110
            d.ellipse((cx - 65, cy - 55, cx + 65, cy + 55), fill=WOOD_D); d.ellipse((cx - 40, cy - 34, cx + 40, cy + 34), fill=(176, 130, 86))
    for k in range(7):                                                                                # rifles leaning, snowy
        x = 700 + k * 52
        d.line([(x, 1760), (x + 70, 1020)], fill=(40, 34, 30), width=22)
        d.polygon([(x - 20, 1760), (x + 30, 1760), (x + 26, 1560), (x - 6, 1560)], fill=(88, 60, 40))
        d.ellipse((x + 50, 1010, x + 100, 1040), fill=SNOW)
    d.ellipse((700, 1720, 1440, 1840), fill=SNOW_S)
    snowfall(im, 21)
    return im


def table_plate():
    im = Image.new('RGB', (W, H), (52, 36, 28)).convert('RGBA')
    glow(im, 720, 1250, 650, WARM, 170, 140)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 1900, W, H), fill=(40, 28, 22))
    d.rectangle((140, 1380, 1300, 1460), fill=(150, 104, 66))                                          # table top
    d.rectangle((180, 1460, 240, 1900), fill=(110, 76, 48)); d.rectangle((1200, 1460, 1260, 1900), fill=(110, 76, 48))
    d.ellipse((560, 1250, 880, 1400), fill=(90, 90, 96))                                              # one big pot
    d.rectangle((700, 1080, 740, 1300), fill=(240, 230, 200))                                         # candle
    glow(im, 720, 1050, 110, (255, 230, 150), 230, 30)
    d = ImageDraw.Draw(im)
    d.ellipse((704, 1020, 736, 1080), fill=(255, 240, 180))
    for k in range(7):                                                                                # seven heads, from behind
        x = 220 + k * 166
        y = 1560 + (k % 2) * 40
        d.rounded_rectangle((x - 80, y, x + 80, y + 420), 60, fill=SIL)
        d.ellipse((x - 58, y - 120, x + 58, y + 10), fill=SIL)
    return im


def dawn_plate():
    im = grad((150, 170, 205), (250, 220, 196), 0.55)
    glow(im, 1080, 900, 300, (255, 236, 200), 170, 100)
    d = ImageDraw.Draw(im)
    for fx, fs in ((140, 1.3), (380, 0.9), (1100, 1.0), (1330, 1.3)): fir(d, fx, 1300, fs, (60, 80, 96))
    d.rectangle((0, 1380, W, H), fill=SNOW)
    d.polygon([(600, 1380), (840, 1380), (1300, H), (140, H)], fill=(206, 214, 230))                 # the path
    soldier(d, 520, 1750, 0.8, 'flared'); soldier(d, 380, 1800, 0.8, 'flared')
    d.line([(600, 1830), (900, 1650)], fill=SIL, width=40)                                           # the corporal points the way
    for k, x in enumerate((900, 1040, 1180)):
        soldier(d, x, 1900 + k * 30, 0.75, 'round')
    snowfall(im, 31, 120)
    return im


def paint(work):
    out = Path(work)
    for sub in ('door', 'guns', 'table', 'dawn'): (out / sub).mkdir(parents=True, exist_ok=True)
    for i in range(2): door_plate(i).convert('RGB').save(out / 'door' / f'{i:02d}.png')
    guns_plate().convert('RGB').save(out / 'guns' / '00.png')
    table_plate().convert('RGB').save(out / 'table' / '00.png')
    dawn_plate().convert('RGB').save(out / 'dawn' / '00.png')


YEL = dict(font='AlfaSlabOne-400', paper=(255, 214, 40), ink=(20, 20, 20), tape=False)
EPISODE = dict(
    chapter='Truce in the Forest',
    title="Enemy Soldiers Knocked on Her Door. She Let Them ALL In. #shorts",
    description=("Christmas Eve 1944, a small cabin in Germany's Hürtgen Forest near the Belgian border. Elisabeth Vincken "
                 "and her 12-year-old son Fritz opened the door to three lost American soldiers, one of them badly wounded. "
                 "Then four German soldiers knocked. According to Fritz's later account, she told them there would be no "
                 "shooting on the Holy Night: the Germans left their weapons outside, and she took the Americans' guns too. "
                 "The seven young soldiers shared one dinner. The next morning the German corporal showed the Americans the "
                 "way back to their lines, and the two groups parted.\n"
                 "Sources: Fritz Vincken, 'Truce in the Forest', Reader's Digest, January 1973 (as retold by the American "
                 "Battle Monuments Commission, 'Christmas Eve 1944: A Brief Moment of Peace'); Stars and Stripes / The "
                 "Washington Post, 24 December 2022.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['christmas truce', 'christmas eve 1944', 'vincken', 'hurtgen forest', 'ww2 stories', 'battle of the bulge',
          'military history', 'true story', 'history', 'shorts'],
    voice='am_michael',
    punch=0.08,
    lines=["Three American soldiers. Then four Germans. One tiny cabin.",
           "Her son later said she told them: no shooting here tonight. Weapons stay outside.",
           "And they listened. One of the Americans was badly wounded.",
           "It was Christmas Eve, nineteen forty-four, in Germany's Hürtgen Forest.",
           "Seven young enemies sat down to one Christmas dinner.",
           "At dawn, the German corporal showed the Americans the way back to their lines."],
    say={'Hürtgen': 'Hurtgen'},
    gaps=[0.15, 0.35, 0.4, 0.4, 0.4, 0.4],
    display=[(3, 'nineteen', '1944,'), (3, 'forty-four,', '')],
    plates=[dict(stages=['door/00.png', 'door/01.png'], show=[(0, 1)]), dict(stages=['guns/00.png']),
            dict(stages=['table/00.png']), dict(stages=['dawn/00.png'])],
    camera=[(0, 760, 1360, 2300), ('L0.end', 760, 1340, 2400),
            ('L1', 900, PH + 1350, 1900), ('L1.end', 900, PH + 1400, 2100),
            ('L2', 720, 1500, 1700), ('L2.end', 700, 1500, 1900),
            ('L3', 720, 1380, 2400), ('L3.end', 720, 1380, 2500),
            ('L4', 720, 2 * PH + 1400, 1900), ('L4.end', 720, 2 * PH + 1350, 2200),
            ('L5', 760, 3 * PH + 1600, 1900), ('END', 760, 3 * PH + 1500, 2100)],
    cards=[dict(at=0, until='L1-0.1', text='CHRISTMAS EVE', size=90, x=540, y=280, rot=-3, font='AlfaSlabOne-400',
                paper=(255, 255, 255), ink=(20, 20, 20), tape=False),
           dict(at=0, until='L1-0.1', text='ENEMIES AT THE DOOR', size=72, x=540, y=1480, rot=2, **YEL)],
    caption=dict(y=0.86),
    stamps=[dict(at='L1:weapons', until='L2.end', text='NO GUNS INSIDE', size=90, color=(170, 30, 24), x=540, y=300, rot=-5)],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Cmaj9'], dict(bright=(0.35, 0.5), pulse=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.35), gain=(1, 0.0), plucks=0.4))],
               events=[('L1:weapons', 'impact', dict(level=0.4))]),
)
