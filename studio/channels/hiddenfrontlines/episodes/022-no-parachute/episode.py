"""HiddenFrontlines #022 — format B survival: Nicholas Alkemade, the RAF tail gunner who fell about 18,000 feet without a
parachute in March 1944 and lived (painted night sky + burning bomber, snowy pine wood, the Dulag Luft certificate;
numpy + Pillow). Facts: RAF Museum blog 'The Indestructible Alkemade' (Lancaster DS664 of No. 115 Squadron, Berlin raid
24/25 March 1944; his parachute, stowed outside the cramped rear turret, caught fire; he jumped rather than burn – "If I
stayed I would be burned to death"; young pine branches and ~18 inches of snow broke the fall; burns, cuts, bruising and a
twisted knee, no broken bones; the Germans found the ripcord handle and cable still in their stowage container in the
wreck; Dulag Luft certificate 25/4/44: his claim "is true in all respects", 18,000 ft); Smithsonian Air & Space
'Parachuteless Freaks' (18,000 ft, fir/pine trees and snow, German document corroborating the claim). Figure in back view
only, no likeness, no gore."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1440, 2560
PH = H
FONT = Path(__file__).resolve().parents[4] / 'fonts' / 'AlfaSlabOne-400.woff'
SUIT, SUIT_D, BOOT = (92, 84, 70), (66, 60, 50), (36, 30, 26)


def sky(top, low):
    y = np.linspace(0, 1, H)[:, None]
    a, b = np.array(top), np.array(low)
    s = a + (b - a) * np.clip(y / 0.9, 0, 1)
    return Image.fromarray(np.repeat(s[:, None, :], W, axis=1).astype(np.uint8)).convert('RGBA')


def stars(im, seed=3, n=120):
    d = ImageDraw.Draw(im); rng = np.random.default_rng(seed)
    for _ in range(n):
        x, y, r = rng.uniform(0, W), rng.uniform(0, H * 0.6), rng.uniform(1.5, 4)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(230, 230, 250, int(rng.uniform(90, 220))))


def year(im, text, y, alpha=100, size=300):
    f = ImageFont.truetype(str(FONT), size)
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    bb = d.textbbox((0, 0), text, font=f)
    d.text(((W - bb[2] - bb[0]) / 2, y), text, font=f, fill=(255, 255, 255, alpha))
    im.alpha_composite(g)


def limb(d, p0, p1, w, col):
    d.line([p0, p1], fill=col, width=int(w))
    for p in (p0, p1):
        d.ellipse((p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2), fill=col)


def glow(im, cx, cy, r, col, a=150, blur=60):
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (a,))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(blur)))


def bomber(im, cx, cy, s, fire=True):
    """four-engine bomber silhouette seen from below, burning wing"""
    if fire:
        glow(im, cx + 260 * s, cy, 260 * s, (255, 130, 30), 170, 70)
    d = ImageDraw.Draw(im); col = (22, 22, 30)
    d.polygon([(cx - 640 * s, cy - 20 * s), (cx + 640 * s, cy - 20 * s), (cx + 600 * s, cy + 40 * s), (cx - 600 * s, cy + 40 * s)], fill=col)
    d.rounded_rectangle((cx - 55 * s, cy - 360 * s, cx + 55 * s, cy + 420 * s), int(50 * s), fill=col)   # fuselage
    d.polygon([(cx - 230 * s, cy + 360 * s), (cx + 230 * s, cy + 360 * s), (cx + 210 * s, cy + 410 * s), (cx - 210 * s, cy + 410 * s)], fill=col)
    for ex in (-420, -200, 200, 420):
        d.rounded_rectangle((cx + (ex - 28) * s, cy - 90 * s, cx + (ex + 28) * s, cy + 70 * s), int(20 * s), fill=col)
    if fire:
        rng = np.random.default_rng(7)
        for k in range(14):
            fx, fy = cx + rng.uniform(150, 470) * s, cy + rng.uniform(-30, 20) * s
            h = rng.uniform(80, 220) * s
            c = (255, int(rng.uniform(120, 220)), 40)
            d.polygon([(fx - 26 * s, fy), (fx + 26 * s, fy), (fx + rng.uniform(-20, 20) * s, fy + h)], fill=c)
        for k in range(6):                                                       # smoke trail
            r = (60 + 30 * k) * s
            glow(im, cx + 320 * s + 40 * k * s, cy + 160 * s + 170 * k * s, r, (70, 66, 70), 120, 30)


def falling_man(im, x, y, s):
    d = ImageDraw.Draw(im)
    limb(d, (x - 60 * s, y - 40 * s), (x - 260 * s, y - 220 * s), 70 * s, SUIT)       # arms up and out
    limb(d, (x + 60 * s, y - 40 * s), (x + 270 * s, y - 200 * s), 70 * s, SUIT)
    d.ellipse((x - 300 * s, y - 260 * s, x - 220 * s, y - 180 * s), fill=(60, 44, 34))   # gloves
    d.ellipse((x + 230 * s, y - 240 * s, x + 310 * s, y - 160 * s), fill=(60, 44, 34))
    limb(d, (x - 50 * s, y + 230 * s), (x - 170 * s, y + 470 * s), 80 * s, SUIT_D)    # legs
    limb(d, (x + 50 * s, y + 230 * s), (x + 150 * s, y + 480 * s), 80 * s, SUIT_D)
    limb(d, (x - 170 * s, y + 470 * s), (x - 200 * s, y + 520 * s), 70 * s, BOOT)
    limb(d, (x + 150 * s, y + 480 * s), (x + 170 * s, y + 530 * s), 70 * s, BOOT)
    d.rounded_rectangle((x - 120 * s, y - 90 * s, x + 120 * s, y + 260 * s), int(70 * s), fill=SUIT)   # torso, back
    d.line([(x, y - 60 * s), (x, y + 230 * s)], fill=SUIT_D, width=int(10 * s))
    d.ellipse((x - 85 * s, y - 230 * s, x + 85 * s, y - 70 * s), fill=(70, 52, 38))   # leather helmet, back of head
    d.arc((x - 85 * s, y - 230 * s, x + 85 * s, y - 70 * s), 200, 340, fill=(40, 30, 22), width=int(8 * s))


def pine(d, x, base, h, col=(28, 62, 46), snow=True):
    d.rectangle((x - h * 0.03, base - h * 0.15, x + h * 0.03, base), fill=(60, 40, 28))
    for k in range(4):
        y0 = base - h * 0.12 - k * h * 0.22; w = h * (0.32 - k * 0.06)
        d.polygon([(x - w, y0), (x + w, y0), (x, y0 - h * 0.34)], fill=col)
        if snow:
            d.polygon([(x - w * 0.5, y0 - h * 0.17), (x + w * 0.5, y0 - h * 0.17), (x, y0 - h * 0.3)], fill=(232, 238, 246))


def wood_plate(k):
    im = sky((14, 20, 44), (60, 74, 110))
    stars(im, 5, 80)
    d = ImageDraw.Draw(im)
    for j, x in enumerate((80, 300, 1180, 1380, 560, 940)):
        pine(d, x, 1650 + (j % 2) * 60, 900 + (j * 97) % 300, (22, 48, 40))
    d.polygon([(0, 1600), (W, 1560), (W, H), (0, H)], fill=(214, 224, 238))                     # deep snow
    for j in range(10):
        x = 60 + j * 150; d.ellipse((x, 1600 + (j % 3) * 40, x + 220, 1660 + (j % 3) * 40), fill=(236, 242, 250))
    if k == 0:
        falling_man(im, 760, 900, 1.0)
        d = ImageDraw.Draw(im)
        for j in range(7):                                                       # speed lines above him
            x = 520 + j * 80; d.line([(x, 120), (x, 480 - (j % 3) * 60)], fill=(200, 210, 230), width=5)
    else:
        for x, h in ((420, 1100), (1040, 1150)):
            pine(d, x, 1700, h, (34, 74, 52))
        d.polygon([(560, 1500), (900, 1500), (980, 1640), (480, 1640)], fill=(120, 150, 100))     # bent young branches
        for j in range(8):
            d.line([(520 + j * 60, 1520), (560 + j * 55, 1640)], fill=(40, 80, 50), width=12)
        d.ellipse((380, 1900, 1100, 2140), fill=(196, 206, 222))                                   # the crater in the snow
        limb(d, (500, 1990), (980, 2010), 90, SUIT)
        limb(d, (920, 2010), (1080, 1960), 70, SUIT_D); limb(d, (920, 2020), (1090, 2080), 70, SUIT_D)
        d.ellipse((420, 1940, 560, 2060), fill=(70, 52, 38))
        for j in range(5):
            d.ellipse((400 + j * 160, 1880 + (j % 2) * 30, 520 + j * 160, 1950 + (j % 2) * 30), fill=(240, 244, 250))
    return im


def sky_plate():
    im = sky((10, 12, 30), (52, 40, 70))
    stars(im, 3)
    year(im, 'MARCH 1944', 120, 90, 150)
    bomber(im, 780, 640, 0.95)
    falling_man(im, 680, 1820, 1.2)
    return im


def record_plate():
    im = sky((40, 46, 70), (110, 96, 90))
    glow(im, 720, 1300, 560, (255, 220, 150), 90, 90)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((260, 620, 1180, 1960), 18, fill=(244, 236, 216))
    d.rectangle((300, 660, 1140, 1920), outline=(150, 120, 80), width=6)
    f = ImageFont.truetype(str(FONT), 160)
    bb = d.textbbox((0, 0), '18,000 FT', font=f); d.text(((W - bb[2]) / 2, 760), '18,000 FT', font=f, fill=(60, 50, 40))
    for j in range(10):
        yy = 1040 + j * 62; d.rectangle((380, yy, 1060 - (j % 3) * 110, yy + 16), fill=(150, 140, 125))
    d.ellipse((840, 1640, 1060, 1860), fill=(40, 60, 140)); d.ellipse((875, 1675, 1025, 1825), outline=(200, 210, 240), width=8)
    d.line([(380, 1800), (760, 1780)], fill=(40, 40, 60), width=6)                                 # signature
    d.rectangle((0, 2150, W, H), fill=(70, 56, 50))
    return im


def paint(work):
    out = Path(work)
    for sub in ('sky', 'wood', 'record'): (out / sub).mkdir(parents=True, exist_ok=True)
    sky_plate().convert('RGB').save(out / 'sky' / '00.png')
    for k in range(2): wood_plate(k).convert('RGB').save(out / 'wood' / ('%02d.png' % k))
    record_plate().convert('RGB').save(out / 'record' / '00.png')


YEL = dict(font='AlfaSlabOne-400', paper=(255, 214, 40), ink=(20, 20, 20), tape=False)
EPISODE = dict(
    chapter='No Parachute',
    title="He Fell 18,000 Feet With No Parachute. He Walked Away. #shorts",
    description=("In March 1944, RAF tail gunner Nicholas Alkemade's Lancaster bomber was set on fire during a raid on "
                 "Germany. His parachute, stowed outside the cramped rear turret, was burning too. He later said: \"If I "
                 "stayed I would be burned to death\" – so he jumped without it, from about 18,000 feet. Young pine "
                 "branches and deep snow broke his fall. He had burns, cuts and a twisted knee, but no broken bones. His "
                 "German captors doubted him until the wreck was searched: the parachute's ripcord handle was still in its "
                 "stowage container. A certificate signed at the Dulag Luft camp says his claim is \"true in all respects\".\n"
                 "Sources: RAF Museum, 'The Indestructible Alkemade'; Smithsonian Air & Space Magazine, 'Parachuteless Freaks'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['nicholas alkemade', 'no parachute', 'raf', 'lancaster bomber', 'ww2 stories', 'world war 2', 'survival story',
          'true war stories', 'military history', 'shorts'],
    voice='am_michael',
    punch=0.08,
    lines=["His parachute was on fire. He jumped anyway.",
           "Eighteen thousand feet. Nothing on his back.",
           "The bomber was burning. He later said staying meant burning with it.",
           "He fell through young pine branches, into deep snow.",
           "He woke up with burns and a twisted knee. Not one broken bone.",
           "His captors didn't believe him, until the wreck showed his ripcord still packed away.",
           "They signed a certificate for tail gunner Nicholas Alkemade: true in all respects."],
    gaps=[0.15, 0.35, 0.4, 0.35, 0.4, 0.35, 0.4],
    display=[(1, 'Eighteen', '18,000'), (1, 'thousand', ''), (1, 'feet.', 'feet.')],
    plates=[dict(stages=['sky/00.png']),
            dict(stages=['wood/00.png', 'wood/01.png'], show=[(0, 0), ('L3:snow', 1)]),
            dict(stages=['record/00.png'])],
    camera=[(0, 720, 1300, 2500), ('L0.end', 700, 1450, 2200),
            ('L1', 680, 1600, 1900), ('L1.end', 700, 1500, 2100),
            ('L2', 760, 1000, 1900), ('L2.end', 760, 1100, 2100),
            ('L3', 720, PH + 1200, 2400), ('L3.end', 720, PH + 1600, 2000),
            ('L4', 740, PH + 1800, 1700), ('L4.end', 720, PH + 1700, 2000),
            ('L5', 720, 2 * PH + 1300, 2500), ('L6', 720, 2 * PH + 1250, 2100), ('END', 720, 2 * PH + 1300, 2400)],
    cards=[dict(at=0, until='L1-0.2', text='NO PARACHUTE', size=96, x=540, y=1000, rot=-2, **YEL)],
    caption=dict(y=0.86),
    stamps=[dict(at='L4:not', text='HE LIVED', size=110, color=(170, 30, 24), x=540, y=260, rot=-4, until='L5')],
    music=dict(sections=[(0, 'L3', ['Dm9', 'Am9'], dict(bright=(0.25, 0.45), pulse=True, ticks=True)),
                         ('L3', 'L5', ['Esus', 'Dm9'], dict(bright=(0.35, 0.5), pulse=True, ticks=True)),
                         ('L5', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.45, 0.3), gain=(1, 0.0)))],
               events=[('L3:snow', 'impact', dict(level=0.45))]),
)
