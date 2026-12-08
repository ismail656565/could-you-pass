"""HiddenFrontlines #019 — two-age experiment: Calvin Graham, who joined the U.S. Navy at 12 (painted dock + battleship,
night sea battle, medals taken and returned; numpy + Pillow). Facts (Smithsonian Magazine 'This 12-Year-Old Boy Fought
on a World War II Battleship and Became the Nation's Youngest Decorated War Hero'; Deseret News 26 May 1994 'Navy
restores medal of 12-year-old hero'): enlisted at 12 in 1942, began shaving at 11, wore his older brother's clothes and
practised talking deep, told the dentist he was 17; served on the battleship USS South Dakota and was wounded by
shrapnel in the Second Naval Battle of Guadalcanal (Nov 1942); received the Bronze Star and Purple Heart; when the Navy
learned his age it stripped his medals and he spent almost three months in the brig (Smithsonian); 1978: honorable
discharge, medals restored except the Purple Heart; died November 1992 aged 62; May 1994 Navy Secretary John Dalton
restored the Purple Heart. Boy in back view only, no likeness, no gore."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
NAVY, GREY, DARK = (28, 40, 64), (110, 118, 128), (20, 22, 28)


def sky(top, low):
    y = np.linspace(0, 1, H)[:, None]
    a, b = np.array(top), np.array(low)
    s = a + (b - a) * np.clip(y / 0.75, 0, 1)
    return Image.fromarray(np.repeat(s[:, None, :], W, axis=1).astype(np.uint8)).convert('RGBA')


def glow(im, pts, col, r, blur):
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for x, y in pts: d.ellipse((x - r, y - r, x + r, y + r), fill=col)
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(blur)))


def battleship(d, x0, y, L, col, deck=(80, 86, 96)):
    """side view, bow to the right: hull, superstructure, turrets, guns"""
    h = L * 0.07
    d.polygon([(x0, y - h), (x0 + L, y - h * 1.6), (x0 + L * 0.96, y), (x0 + L * 0.04, y)], fill=col)
    s = L / 1000
    for tx in (0.2, 0.32, 0.74):                                                                      # turrets + barrels
        cx = x0 + L * tx
        d.rounded_rectangle((cx - 45 * s, y - h - 50 * s, cx + 45 * s, y - h), int(12 * s), fill=deck)
        d.rectangle((cx + (40 if tx > .5 else -150) * s, y - h - 38 * s, cx + (150 if tx > .5 else -40) * s, y - h - 28 * s), fill=deck)
    d.polygon([(x0 + L * .42, y - h), (x0 + L * .62, y - h), (x0 + L * .58, y - h - 170 * s), (x0 + L * .46, y - h - 170 * s)], fill=deck)
    d.rectangle((x0 + L * .49, y - h - 330 * s, x0 + L * .53, y - h - 170 * s), fill=deck)              # mast
    d.rectangle((x0 + L * .44, y - h - 230 * s, x0 + L * .58, y - h - 200 * s), fill=deck)


def boy(d, x, y, s):
    """small boy in back view in an oversized sailor uniform and white cap – no face"""
    W_ = (236, 236, 232)
    d.rounded_rectangle((x - 62 * s, y - 250 * s, x + 62 * s, y - 40 * s), int(26 * s), fill=W_)          # baggy jumper
    d.polygon([(x - 66 * s, y - 250 * s), (x + 66 * s, y - 250 * s), (x + 50 * s, y - 170 * s), (x - 50 * s, y - 170 * s)], fill=NAVY)  # collar
    d.rounded_rectangle((x - 90 * s, y - 240 * s, x - 56 * s, y - 60 * s), int(16 * s), fill=W_)          # sleeves too long
    d.rounded_rectangle((x + 56 * s, y - 240 * s, x + 90 * s, y - 60 * s), int(16 * s), fill=W_)
    d.rounded_rectangle((x - 58 * s, y - 50 * s, x - 6 * s, y + 150 * s), int(14 * s), fill=W_)           # trousers
    d.rounded_rectangle((x + 6 * s, y - 50 * s, x + 58 * s, y + 150 * s), int(14 * s), fill=W_)
    d.ellipse((x - 44 * s, y - 335 * s, x + 44 * s, y - 245 * s), fill=(92, 62, 40))                      # hair
    d.ellipse((x - 52 * s, y - 360 * s, x + 52 * s, y - 300 * s), fill=W_)                                # cap


def dock_plate():
    im = sky((120, 160, 205), (250, 214, 170)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1500, W, H), fill=(60, 86, 112))                                                   # water
    for k in range(14):
        yy = 1540 + k * 46; d.line([(0, yy), (W, yy + 6)], fill=(78, 104, 130), width=4)
    battleship(d, -260, 1520, 1900, (96, 104, 116), (74, 80, 92))                                      # huge ship
    d.rectangle((0, 1980, W, H), fill=(92, 74, 56))                                                    # dock planks
    for k in range(10): d.line([(0, 2000 + k * 62), (W, 2000 + k * 62)], fill=(72, 58, 44), width=5)
    boy(d, 720, 2250, 1.5)
    return im


def battle_plate(k):
    im = sky((10, 12, 26), (34, 30, 48))
    glow(im, [(380, 1100), (1100, 900), (760, 1250)][:k + 1], (255, 150, 60, 200), 110 + 40 * k, 60)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 1560, W, H), fill=(12, 16, 28))
    for j in range(16):
        yy = 1600 + j * 58; d.line([(0, yy), (W, yy + 6)], fill=(26, 34, 52), width=4)
    battleship(d, 80, 1580, 1280, (44, 48, 58), (60, 64, 76))
    for x, y in [(380, 1100), (1100, 900), (760, 1250)][:k + 1]:                                       # flashes, no gore
        d.ellipse((x - 22, y - 22, x + 22, y + 22), fill=(255, 236, 180))
    for j in range(4):                                                                                  # searchlight beams
        d.polygon([(760, 1240), (200 + j * 320, 0), (240 + j * 320, 0)], fill=(70, 70, 90))
    battleship(d, 80, 1580, 1280, (44, 48, 58), (60, 64, 76))
    return im


def bronze_star(d, cx, cy, r, fill=(196, 140, 70), ribbon=(150, 30, 40), outline=False):
    if outline:
        d.rectangle((cx - r * .4, cy - r * 2.0, cx + r * .4, cy - r * 1.1), outline=(150, 150, 150), width=6)
    else:
        d.rectangle((cx - r * .4, cy - r * 2.0, cx + r * .4, cy - r * 1.1), fill=ribbon)
        d.rectangle((cx - r * .08, cy - r * 2.0, cx + r * .08, cy - r * 1.1), fill=(240, 240, 240))
    pts = []
    for j in range(10):
        rr = r if j % 2 == 0 else r * .42; a = -math.pi / 2 + j * math.pi / 5
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    if outline: d.polygon(pts, outline=(150, 150, 150), width=6)
    else: d.polygon(pts, fill=fill)


def heart(d, cx, cy, r, outline=False):
    if outline:
        d.rectangle((cx - r * .4, cy - r * 2.0, cx + r * .4, cy - r * 1.1), outline=(150, 150, 150), width=6)
    else:
        d.rectangle((cx - r * .4, cy - r * 2.0, cx + r * .4, cy - r * 1.1), fill=(100, 30, 120))
        d.rectangle((cx - r * .3, cy - r * 2.0, cx - r * .22, cy - r * 1.1), fill=(240, 240, 240))
    pts = [(cx + r * 16 * math.sin(t) ** 3 / 17, cy - r * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 17)
           for t in np.linspace(0, 2 * math.pi, 120)]
    if outline: d.polygon(pts, outline=(150, 150, 150), width=6)
    else:
        d.polygon(pts, fill=(212, 170, 80)); d.polygon([(cx + (x - cx) * .78, cy + (y - cy) * .78) for x, y in pts], fill=(120, 40, 140))


def medal_plate(state):
    """state 0: both medals; 1: both taken (empty outlines); 2: star back; 3: both back"""
    im = sky((18, 24, 46), (44, 56, 96)) if state != 1 else sky((40, 40, 44), (70, 70, 76))
    if state in (2, 3): glow(im, [(720, 1500)], (255, 220, 140, 110), 520, 100)
    d = ImageDraw.Draw(im)
    bronze_star(d, 460, 1500, 230, outline=state == 1)
    heart(d, 990, 1520, 240, outline=state in (1, 2))
    return im


def paint(work):
    out = Path(work)
    for sub in ('dock', 'battle', 'medal'): (out / sub).mkdir(parents=True, exist_ok=True)
    dock_plate().convert('RGB').save(out / 'dock' / '00.png')
    for k in range(3): battle_plate(k).convert('RGB').save(out / 'battle' / ('%02d.png' % k))
    for k in range(4): medal_plate(k).convert('RGB').save(out / 'medal' / ('%02d.png' % k))


PH = 2560
EPISODE = dict(
    chapter='The Twelve-Year-Old Sailor',
    title="He Went to War at 12. Then the Navy Took His Medals. #shorts",
    description=("Calvin Graham enlisted in the U.S. Navy in 1942 at the age of 12. He had started shaving at 11, wore his "
                 "older brother's clothes, practised a deep voice and told the examining dentist he was 17. He served on "
                 "the battleship USS South Dakota and was wounded by shrapnel in the Naval Battle of Guadalcanal in "
                 "November 1942, earning the Bronze Star and the Purple Heart. When the Navy learned his real age, it "
                 "stripped his medals, and he spent almost three months in the brig. In 1978 he received an honorable "
                 "discharge and his medals back – except the Purple Heart. Graham died in 1992 at 62; in 1994 the Navy "
                 "restored his Purple Heart.\n"
                 "Sources: Smithsonian Magazine 'This 12-Year-Old Boy Fought on a World War II Battleship…'; Deseret News "
                 "(26 May 1994) 'Navy restores medal of 12-year-old hero'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['calvin graham', 'youngest ww2 sailor', 'uss south dakota', 'guadalcanal', 'ww2 stories', 'lied about his age',
          'navy history', 'military history', 'true war stories', 'purple heart'],
    voice='am_michael',
    lines=["He was twelve. He lied his way onto a battleship.",
           "He shaved, wore his big brother's clothes, and told the Navy he was seventeen.",
           "In a night battle his ship was hit, and he was wounded.",
           "He won a Bronze Star and a Purple Heart. Then the Navy learned his age, took them, and jailed him.",
           "His name was Calvin Graham. In nineteen seventy-eight, the Navy finally gave his medals back.",
           "All but one. His Purple Heart came home in nineteen ninety-four. Two years after he died."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.4, 0.35],
    display=[(0, 'twelve.', '12.'), (1, 'seventeen.', '17.'), (4, 'nineteen', '1978,'), (4, 'seventy-eight,', ''), (5, 'nineteen', '1994.'), (5, 'ninety-four.', '')],
    plates=[dict(stages=['dock/00.png']),
            dict(stages=['battle/00.png', 'battle/01.png', 'battle/02.png'], show=[(0, 0), ('L2:his', 1), ('L2:wounded', 2)]),
            dict(stages=['medal/00.png', 'medal/01.png', 'medal/02.png', 'medal/03.png'],
                 show=[(0, 0), ('L3:took', 1), ('L4:finally', 2), ('L5:Purple', 3)])],
    camera=[(0, 720, 1400, 2200), ('L0.end', 720, 1500, 2000), ('L1', 720, 1280, 2560), ('L1.end', 720, 1600, 1900),
            ('L2', 720, PH + 1280, 2560), ('L2.end', 720, PH + 1350, 2000),
            ('L3', 720, 2 * PH + 1400, 2400), ('L3.end', 720, 2 * PH + 1400, 2200),
            ('L4', 720, 2 * PH + 1350, 2500), ('L5', 990, 2 * PH + 1350, 1500), ('END', 720, 2 * PH + 1350, 2300)],
    punch=0.05,
    cards=[dict(at=0, until='L1-0.2', text='AGE 12', font='AlfaSlabOne-400', size=130, paper=(255, 255, 255),
                ink=(20, 20, 20), tape=False, x=540, y=230, rot=-2)],
    caption=dict(y=0.86),
    stamps=[dict(at='L3:took', text='STRIPPED', size=110, color=(170, 30, 24), x=540, y=200, rot=-4, until='L4'),
            dict(at='L4:finally', text='RESTORED', size=110, color=(30, 120, 60), x=540, y=200, rot=-4, until='END')],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Esus', 'Dm9'], dict(bright=(0.4, 0.55), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.45, 0.3), gain=(1, 0.0)))],
               events=[('L3:took', 'impact', dict(level=0.5))]),
)
