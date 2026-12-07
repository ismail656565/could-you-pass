"""HiddenFrontlines #018 — B one man, one unbelievable act: Desmond Doss, the unarmed medic on the Maeda Escarpment,
Okinawa 1945 (painted cliff, rope litter and medal, numpy + Pillow). Facts: Medal of Honor citation (National WWII
Museum 'Private First Class Desmond Thomas Doss Medal of Honor'): 'a jagged escarpment 400 feet high'; fire 'inflicting
approximately 75 casualties and driving the others back'; 'Pfc. Doss refused to seek cover and remained in the
fire-swept area with the many stricken, carrying them one by one to the edge of the escarpment and there lowering them
on a rope-supported litter down the face of a cliff to friendly hands'. U.S. Army (army.mil 'Pfc. Desmond Doss: the
unlikely hero behind Hacksaw Ridge'): conscientious objector who chose not to bear arms, medic; 'by nightfall he had
rescued 75 soldiers'; reportedly said 'Dear God, let me get just one more man'; President Truman presented the Medal of
Honor in October 1945. Lone medic in back view, no likeness, no film imagery, no gore."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
OLIVE, DARK, ROCK = (58, 62, 44), (22, 22, 24), (96, 84, 70)


def sky(top, low):
    y = np.linspace(0, 1, H)[:, None]
    a, b = np.array(top), np.array(low)
    s = a + (b - a) * np.clip(y / 0.8, 0, 1)
    return Image.fromarray(np.repeat(s[:, None, :], W, axis=1).astype(np.uint8)).convert('RGBA')


def smoke(im, seed, n, y0, y1, alpha=150):
    rng = np.random.default_rng(seed)
    sm = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(sm)
    for _ in range(n):
        x, y, r = rng.uniform(-100, W + 100), rng.uniform(y0, y1), rng.uniform(120, 300)
        g = int(rng.uniform(50, 95)); d.ellipse((x - r, y - r * .7, x + r, y + r * .7), fill=(g, g - 4, g - 8, alpha))
    im.alpha_composite(sm.filter(ImageFilter.GaussianBlur(32)))


def glow(im, pts, col, r, blur):
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for x, y in pts: d.ellipse((x - r, y - r, x + r, y + r), fill=col)
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(blur)))


def medic(d, x, y, s, kneel=False):
    """lone medic in back view: helmet, pack, white armband – no face"""
    C = OLIVE
    if kneel:
        d.rounded_rectangle((x - 70 * s, y - 200 * s, x + 70 * s, y), int(30 * s), fill=C)
        d.rounded_rectangle((x - 80 * s, y - 40 * s, x + 110 * s, y + 20 * s), int(20 * s), fill=C)
    else:
        d.rounded_rectangle((x - 70 * s, y - 330 * s, x + 70 * s, y - 60 * s), int(30 * s), fill=C)
        d.rounded_rectangle((x - 60 * s, y - 80 * s, x - 10 * s, y + 140 * s), int(18 * s), fill=C)
        d.rounded_rectangle((x + 10 * s, y - 80 * s, x + 60 * s, y + 140 * s), int(18 * s), fill=C)
    top = y - (200 if kneel else 330) * s
    d.ellipse((x - 48 * s, top - 90 * s, x + 48 * s, top + 6 * s), fill=(52, 40, 32))           # back of head (hair)
    d.ellipse((x - 70 * s, top - 120 * s, x + 70 * s, top - 30 * s), fill=(70, 76, 52))           # helmet
    d.rectangle((x - 70 * s, top - 76 * s, x + 70 * s, top - 30 * s), fill=(70, 76, 52))
    d.rounded_rectangle((x - 55 * s, top + 30 * s, x + 55 * s, top + 140 * s), int(14 * s), fill=(78, 70, 50))  # pack
    d.rectangle((x + 58 * s, top + 40 * s, x + 74 * s, top + 100 * s), fill=(240, 240, 236))       # white armband


def cliff_plate():
    im = sky((60, 46, 50), (214, 130, 70)); smoke(im, 3, 40, 300, 1500)
    glow(im, [(300, 700), (1150, 500), (900, 1100)], (255, 170, 70, 170), 150, 55)
    d = ImageDraw.Draw(im)
    # the escarpment: a huge wall falling away to the lower right, medic tiny at its top edge
    top = [(x, 1250 + 30 * math.sin(x / 90)) for x in range(0, 1001, 40)]
    d.polygon(top + [(1000, 1250), (1060, H), (0, H)], fill=ROCK)
    for k in range(26):                                                                            # rock strata
        yy = 1320 + k * 48
        d.line([(0, yy), (1000 + (yy - 1250) * 0.05, yy + 8)], fill=(76, 66, 56), width=5)
    d.polygon([(1000, 1250), (1060, H), (1180, H), (1040, 1300)], fill=(60, 52, 44))
    d.rectangle((1060, 2300, W, H), fill=(40, 40, 36))                                               # friendly ground far below
    medic(d, 760, 1250, 1.15)
    rp = [(840, 1180), (980, 1250), (1040, 1600)]                                                    # rope over the edge
    d.line(rp, fill=(220, 200, 150), width=8)
    return im


def rope_plate(k):
    im = sky((40, 34, 40), (150, 96, 64)); smoke(im, 9, 22, 100, 900, 120)
    d = ImageDraw.Draw(im)
    d.polygon([(0, 640), (900, 600), (980, 680), (1010, H), (0, H)], fill=ROCK)                     # cliff face, edge on top
    for j in range(30):
        yy = 720 + j * 62; d.line([(0, yy), (990, yy + 10)], fill=(78, 68, 58), width=5)
    medic(d, 760, 600, 1.0, kneel=True)
    ly = [1050, 1500, 1950][k]
    d.line([(880, 520), (1010, 640), (1100, ly - 40)], fill=(225, 205, 150), width=8)                # rope
    d.line([(1100, ly - 40), (1010, ly), (1190, ly)], fill=(225, 205, 150), width=5)
    d.rounded_rectangle((1000, ly, 1300, ly + 70), 14, fill=(120, 110, 84))                         # litter
    d.ellipse((1020, ly - 40, 1100, ly + 30), fill=(70, 76, 52))                                    # wounded man's helmet
    d.rounded_rectangle((1090, ly - 30, 1290, ly + 20), 18, fill=(90, 96, 70))                      # blanket
    d.rectangle((1180, 2380, W, H), fill=(40, 40, 36))
    for x in (1240, 1330):                                                                           # friendly hands below
        d.rounded_rectangle((x, 2200, x + 60, 2380), 20, fill=(46, 50, 38)); d.ellipse((x - 4, 2140, x + 64, 2210), fill=(66, 72, 50))
    return im


def medal_plate():
    im = sky((14, 20, 44), (40, 52, 96)); d = ImageDraw.Draw(im)
    glow(im, [(720, 1710)], (255, 220, 140, 120), 420, 90); d = ImageDraw.Draw(im)
    O = 260
    d.polygon([(560, 500 + O), (880, 500 + O), (800, 1060 + O), (640, 1060 + O)], fill=(80, 140, 210))               # light-blue ribbon
    for j in range(13):
        a = math.pi / 2 + 2 * math.pi * j / 13
        d.ellipse((720 + 110 * math.cos(a) - 14, 760 + O - 110 * math.sin(a) - 14 + 40, 720 + 110 * math.cos(a) + 14,
                   760 + O - 110 * math.sin(a) + 14 + 40), fill=(245, 245, 245))                          # 13 white stars
    pts = []
    for j in range(10):
        r = 420 if j % 2 == 0 else 170; a = -math.pi / 2 + j * math.pi / 5
        pts.append((720 + r * math.cos(a), 1500 + O + r * math.sin(a)))
    d.polygon(pts, fill=(212, 170, 70)); d.polygon([(720 + (x - 720) * .8, 1500 + O + (y - 1500 - O) * .8) for x, y in pts], fill=(232, 196, 96))
    d.ellipse((600, 1380 + O, 840, 1620 + O), fill=(196, 150, 56))
    d.line([(720, 1060 + O), (720, 1080 + O)], fill=(212, 170, 70), width=16)
    return im


def paint(work):
    out = Path(work)
    for sub in ('cliff', 'rope', 'medal'): (out / sub).mkdir(parents=True, exist_ok=True)
    cliff_plate().convert('RGB').save(out / 'cliff' / '00.png')
    for k in range(3): rope_plate(k).convert('RGB').save(out / 'rope' / ('%02d.png' % k))
    medal_plate().convert('RGB').save(out / 'medal' / '00.png')


PH = 2560
EPISODE = dict(
    chapter='The Medic Without a Gun',
    title="He Refused to Carry a Gun. He Saved 75 Men. #shorts",
    description=("Okinawa, 1945. Private First Class Desmond Doss was a U.S. Army medic and a conscientious objector who "
                 "chose not to bear arms. On the Maeda Escarpment – described in his Medal of Honor citation as 'a jagged "
                 "escarpment 400 feet high' – heavy fire caused about 75 casualties and drove the others back. Doss "
                 "refused to seek cover, carried the wounded one by one to the edge and lowered them on a "
                 "rope-supported litter down the cliff to friendly hands. He reportedly prayed: 'Dear God, let me get "
                 "just one more man.' The U.S. Army credits him with rescuing 75 soldiers. In October 1945 President "
                 "Truman presented him the Medal of Honor.\n"
                 "Sources: Medal of Honor citation (National WWII Museum); U.S. Army, army.mil 'Pfc. Desmond Doss: The "
                 "unlikely hero behind Hacksaw Ridge'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['desmond doss', 'unarmed medic', 'medal of honor', 'okinawa 1945', 'maeda escarpment', 'ww2 stories',
          'conscientious objector', 'military history', 'ww2 medic', 'true war stories'],
    voice='am_michael',
    lines=["He refused to touch a rifle.",
           "Then he climbed a four-hundred-foot cliff into heavy fire, with no weapon at all.",
           "His unit was driven back. The wounded were left behind. He stayed.",
           "One by one, he dragged them to the edge and lowered them down on a rope.",
           "He kept praying for just one more.",
           "He was Desmond Doss, an army medic on Okinawa. About seventy-five men got down alive. He received the Medal of Honor."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.4, 0.4],
    display=[(1, 'four-hundred-foot', '400-foot'), (5, 'seventy-five', '75')],
    plates=[dict(stages=['cliff/00.png']),
            dict(stages=['rope/00.png', 'rope/01.png', 'rope/02.png'], show=[(0, 0), ('L3:lowered', 1), ('L3:rope', 2), ('L4', 0), ('L4@0.5', 1), ('L4.end', 2)]),
            dict(stages=['medal/00.png'])],
    camera=[(0, 760, 1250, 1500), ('L0.end', 760, 1300, 1900), ('L1', 720, 1280, 2560), ('L1.end', 720, 1350, 2400),
            ('L2', 760, 1250, 1300), ('L2.end', 760, 1250, 1100),
            ('L3', 720, PH + 1280, 2560), ('L3.end', 820, PH + 1200, 2000), ('L4', 760, PH + 1100, 1900),
            ('L4.end', 720, PH + 1280, 2560),
            ('L5', 720, 2 * PH + 1280, 2560), ('L5:About', 720, 2 * PH + 1400, 2300), ('END', 720, 2 * PH + 1450, 2200)],
    punch=0.05,
    cards=[dict(at=0, until='L1-0.2', text='NO WEAPON.', font='AlfaSlabOne-400', size=110, paper=(255, 214, 40),
                ink=(20, 20, 20), tape=False, x=540, y=230, rot=-2)],
    caption=dict(y=0.86),
    stamps=[dict(at='L5:About', text='75 SAVED', size=110, color=(170, 30, 24), x=540, y=120, rot=-4, until='END')],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Esus', 'Dm9'], dict(bright=(0.4, 0.55), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.45, 0.3), gain=(1, 0.0)))],
               events=[('L5:About', 'impact', dict(level=0.5))]),
)
