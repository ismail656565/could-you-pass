"""HiddenFrontlines #030 — B CHOICE: Bill Millin, the 21-year-old piper of the 1st Special Service Brigade, landed on
Sword Beach on 6 June 1944 carrying no gun (only a ceremonial knife / "unarmed") and, at Lord Lovat's request, played
the bagpipes while marching up and down the beach. Pipers had been banned from the front line; Lovat said that was the
English War Office and did not apply to two Scots. Captured Germans later said they had not shot at him because they
thought he was mad. Respectful: no portrait likeness (figure from behind), no gore, no swastikas.
Plates: beach with the piper from behind, bagpipe drones over the shoulder, landing craft and smoke (frame 0, yellow box
NO GUN); a landing craft at sea at dawn; a sand-dune line with a concrete bunker slit and the piper small far away.
Facts: History (history.co.uk, 'The bagpiper of D-Day': born 14 July 1922, 21 on D-Day, only a ceremonial dagger, Lovat
quote, pipers banned, captured snipers thought he was mad); Warfare History Network ('The story of Bill Millin, Lord
Lovat's mad piper of Sword Beach': 21-year-old, unarmed, Sword Beach, "marched up and down", Germans assumed he had gone
off his head)."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
PH = H
SIL = (24, 26, 30)
KHAKI = (78, 72, 54)
KILT, KILT_L = (40, 62, 46), (150, 40, 40)
SAND, SAND_D = (214, 192, 150), (176, 152, 112)


def grad(top, low, k=0.8):
    y = np.linspace(0, 1, H)[:, None]
    a, b = np.array(top), np.array(low)
    s = a + (b - a) * np.clip(y / k, 0, 1)
    return Image.fromarray(np.repeat(s[:, None, :], W, axis=1).astype(np.uint8)).convert('RGBA')


def smoke(im, pts, col=(120, 120, 124), a=150, blur=70):
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(g)
    for x, y, r in pts:
        d.ellipse((x - r, y - r, x + r, y + r), fill=col + (a,))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(blur)))


def piper(d, x, y, s):
    """a piper seen from behind: beret, tunic, kilt, bare knees, socks; bag under the left arm, 3 drones over the shoulder"""
    # legs + socks
    for lx in (-70, 30):
        d.rectangle((x + lx * s, y + 760 * s, x + (lx + 44) * s, y + 980 * s), fill=(206, 170, 140))
        d.rectangle((x + (lx - 4) * s, y + 860 * s, x + (lx + 48) * s, y + 1010 * s), fill=(90, 84, 66))
        d.ellipse((x + (lx - 20) * s, y + 990 * s, x + (lx + 70) * s, y + 1040 * s), fill=SIL)
    # kilt with tartan lines
    d.polygon([(x - 150 * s, y + 470 * s), (x + 150 * s, y + 470 * s), (x + 190 * s, y + 780 * s), (x - 190 * s, y + 780 * s)], fill=KILT)
    for k in range(7):
        xx = x + (-160 + k * 54) * s
        d.line([(xx, y + 480 * s), (xx - 10 * s, y + 775 * s)], fill=KILT_L, width=max(2, int(6 * s)))
    for yy in (560, 680):
        d.line([(x - 170 * s, y + yy * s), (x + 175 * s, y + yy * s)], fill=(20, 34, 26), width=max(2, int(10 * s)))
    # tunic
    d.polygon([(x - 120 * s, y + 40 * s), (x + 120 * s, y + 40 * s), (x + 160 * s, y + 490 * s), (x - 160 * s, y + 490 * s)], fill=KHAKI)
    d.ellipse((x - 170 * s, y + 10 * s, x + 170 * s, y + 200 * s), fill=KHAKI)
    d.line([(x - 150 * s, y + 470 * s), (x + 150 * s, y + 470 * s)], fill=(50, 44, 30), width=max(2, int(18 * s)))
    # arms raised to the chanter
    d.polygon([(x - 165 * s, y + 60 * s), (x - 230 * s, y + 330 * s), (x - 170 * s, y + 360 * s), (x - 110 * s, y + 140 * s)], fill=KHAKI)
    d.polygon([(x + 165 * s, y + 60 * s), (x + 230 * s, y + 330 * s), (x + 170 * s, y + 360 * s), (x + 110 * s, y + 140 * s)], fill=KHAKI)
    # bag under the left arm (viewer's left)
    d.ellipse((x - 330 * s, y + 150 * s, x - 120 * s, y + 420 * s), fill=(36, 50, 40))
    d.ellipse((x - 300 * s, y + 180 * s, x - 170 * s, y + 280 * s), fill=(60, 80, 64))
    # three drones over the left shoulder, with ivory rings and tassel cords
    for k, (ex, ey) in enumerate(((-420, -380), (-330, -470), (-230, -520))):
        x0, y0 = x - 170 * s, y + 140 * s
        x1, y1 = x + ex * s, y + ey * s
        d.line([(x0, y0), (x1, y1)], fill=(30, 22, 18), width=max(3, int(26 * s)))
        for t in (0.45, 0.75, 1.0):
            cx, cy = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            r = 22 * s
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(236, 228, 206))
    d.line([(x - 240 * s, y + 20 * s), (x - 360 * s, y - 120 * s)], fill=(170, 30, 40), width=max(2, int(10 * s)))
    # neck, head, beret
    d.rectangle((x - 34 * s, y - 20 * s, x + 34 * s, y + 40 * s), fill=(196, 160, 130))
    d.ellipse((x - 64 * s, y - 150 * s, x + 64 * s, y), fill=(60, 44, 34))
    d.ellipse((x - 95 * s, y - 185 * s, x + 80 * s, y - 95 * s), fill=(28, 34, 60))
    d.ellipse((x + 40 * s, y - 175 * s, x + 80 * s, y - 135 * s), fill=(170, 30, 40))


def craft(d, x, y, s, col=(70, 76, 80)):
    d.polygon([(x - 260 * s, y), (x + 260 * s, y), (x + 220 * s, y + 120 * s), (x - 240 * s, y + 120 * s)], fill=col)
    d.rectangle((x - 230 * s, y - 70 * s, x + 200 * s, y), fill=col)
    d.polygon([(x + 200 * s, y - 70 * s), (x + 300 * s, y - 10 * s), (x + 260 * s, y)], fill=col)


def beach_plate():
    im = grad((176, 178, 176), (226, 212, 180), 0.55)
    smoke(im, [(250, 700, 260), (1200, 600, 300), (800, 900, 200)], (100, 100, 104), 170, 90)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 1050, W, 1250), fill=(96, 120, 128))                               # sea
    for k in range(9): d.line([(k * 180, 1240), (k * 180 + 120, 1236)], fill=(236, 236, 230), width=8)
    craft(d, 300, 1080, 0.9); craft(d, 1150, 1100, 0.7)
    d.rectangle((0, 1250, W, H), fill=SAND)
    for k in range(10): d.line([(0, 1300 + k * 130), (W, 1280 + k * 140)], fill=SAND_D, width=5)
    for hx, hy in ((150, 1400), (1240, 1460), (1050, 1350)):                           # beach obstacles
        d.line([(hx - 70, hy + 70), (hx + 70, hy - 70)], fill=(60, 56, 52), width=18)
        d.line([(hx - 70, hy - 70), (hx + 70, hy + 70)], fill=(60, 56, 52), width=18)
    for k in range(6):                                                                  # soldiers far away, small
        sx = 140 + k * 220; sy = 1330 + (k % 2) * 30
        d.rectangle((sx - 12, sy - 50, sx + 12, sy), fill=SIL); d.ellipse((sx - 14, sy - 76, sx + 14, sy - 48), fill=SIL)
    smoke(im, [(1250, 1300, 160), (100, 1320, 140)], (130, 130, 134), 120, 60)
    d = ImageDraw.Draw(im)
    piper(d, 800, 1250, 1.05)
    return im


def sea_plate():
    im = grad((240, 170, 120), (110, 130, 150), 0.45)
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse((540, 850, 900, 1210), fill=(255, 220, 160, 220))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(40)))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 1150, W, H), fill=(70, 92, 110))
    for k in range(22):
        y = 1200 + k * 60
        d.line([((k * 97) % W - 200, y), ((k * 97) % W + 200, y - 6)], fill=(120, 146, 160), width=6)
    craft(d, 720, 1500, 2.2, (60, 66, 70))
    for k in range(7):                                                                   # helmets in the craft
        hx = 380 + k * 100
        d.chord((hx - 40, 1310, hx + 40, 1380), 180, 360, fill=(48, 54, 44))
    # the piper standing at the bow, small: drones sticking up
    d.rectangle((1070, 1240, 1110, 1360), fill=KHAKI)
    d.ellipse((1068, 1200, 1112, 1244), fill=(28, 34, 60))
    for ex in (-60, -30, 0):
        d.line([(1080, 1270), (1050 + ex, 1150)], fill=(30, 22, 18), width=9)
    craft(d, 220, 1250, 0.45, (80, 86, 90)); craft(d, 1300, 1230, 0.35, (80, 86, 90))
    return im


def dune_plate():
    im = grad((190, 192, 190), (230, 216, 186), 0.5)
    smoke(im, [(1100, 700, 280), (300, 900, 220)], (110, 110, 114), 150, 90)
    d = ImageDraw.Draw(im)
    d.polygon([(0, 1150), (400, 980), (900, 1060), (W, 960), (W, H), (0, H)], fill=SAND_D)
    d.rectangle((760, 900, 1260, 1150), fill=(150, 150, 146))                             # bunker
    d.rectangle((820, 990, 1200, 1040), fill=(30, 30, 30))
    for k in range(8):                                                                    # wire posts
        px = 80 + k * 170
        d.line([(px, 1300), (px, 1180)], fill=(70, 60, 50), width=12)
    for k in range(7):
        px = 80 + k * 170
        d.line([(px, 1200), (px + 170, 1220)], fill=(70, 66, 60), width=4)
        d.line([(px, 1250), (px + 170, 1235)], fill=(70, 66, 60), width=4)
    d.rectangle((0, 1400, W, H), fill=SAND)
    for k in range(8): d.line([(0, 1460 + k * 140), (W, 1450 + k * 150)], fill=SAND_D, width=5)
    piper(d, 420, 1560, 0.55)
    return im


def paint(work):
    out = Path(work)
    for sub in ('beach', 'sea', 'dune'): (out / sub).mkdir(parents=True, exist_ok=True)
    beach_plate().convert('RGB').save(out / 'beach' / '00.png')
    sea_plate().convert('RGB').save(out / 'sea' / '00.png')
    dune_plate().convert('RGB').save(out / 'dune' / '00.png')


YEL = dict(font='AlfaSlabOne-400', paper=(255, 214, 40), ink=(20, 20, 20), tape=False)
EPISODE = dict(
    chapter='The Piper With No Gun',
    title="The 21-Year-Old Piper Who Walked Onto D-Day Beach With No Gun #shorts",
    description=("On 6 June 1944, 21-year-old Bill Millin landed on Sword Beach with the commandos of Lord Lovat's "
                 "1st Special Service Brigade. He carried no gun – only a small ceremonial knife – and, at Lovat's "
                 "request, he played the bagpipes as he waded ashore and marched up and down the beach. Pipers had "
                 "been banned from the front line; as Millin later told it, Lovat answered that this was the English "
                 "War Office and did not apply to two Scots. Captured Germans later said they had not shot at him "
                 "because they thought he was mad.\n"
                 "Sources: History (history.co.uk), 'The bagpiper of D-Day'; Warfare History Network, 'The Story of "
                 "Bill Millin, Lord Lovat's Mad Piper of Sword Beach'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['bill millin', 'd-day piper', 'mad piper', 'sword beach', 'd-day', 'lord lovat', 'ww2 history',
          'true story', 'history', 'shorts'],
    voice='am_michael',
    punch=0.08,
    lines=["His commander told him: play.",
           "So he marched up and down the beach, playing the bagpipes, under fire.",
           "He was twenty-one. No gun, only a small ceremonial knife.",
           "Pipers were banned from the front line. His commander, Lord Lovat, said that was an English rule, and they were both Scots.",
           "The young piper on that beach was Bill Millin.",
           "Later, captured Germans said they hadn't shot him. They thought he was mad."],
    say={'Lovat': 'Luvvat'},
    gaps=[0.15, 0.35, 0.4, 0.4, 0.4, 0.45],
    display=[(2, 'twenty-one.', '21.')],
    plates=[dict(stages=['beach/00.png']), dict(stages=['sea/00.png']), dict(stages=['dune/00.png'])],
    camera=[(0, 720, 1400, 2300), ('L0.end', 740, 1380, 2000),
            ('L1', 720, 1300, 2560), ('L1.end', 720, 1350, 2200),
            ('L2', 760, 1550, 1700), ('L2.end', 640, 1500, 1500),
            ('L3', 720, PH + 1400, 2300), ('L3.end', 760, PH + 1420, 1900),
            ('L4', 720, PH + 1350, 2500), ('L4.end', 720, 1350, 2400),
            ('L5', 720, 2 * PH + 1400, 2300), ('END', 640, 2 * PH + 1700, 1800)],
    cards=[dict(at=0, until='L1.end', text='NO GUN', size=120, x=540, y=330, rot=-3, **YEL)],
    caption=dict(y=0.88),
    stamps=[dict(at='L5:mad', text='HE PLAYED ON', size=100, color=(170, 30, 24), x=540, y=330, rot=-5)],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.2, 0.35), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Cmaj9'], dict(bright=(0.4, 0.5), plucks=0.4)),
                         ('L4', 'END', ['Dm9', 'Esus'], dict(bright=(0.3, 0.2), gain=(1, 0.0), pulse=True))],
               events=[('L5:mad', 'whoosh', dict(level=0.4))]),
)
