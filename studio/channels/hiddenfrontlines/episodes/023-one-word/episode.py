"""HiddenFrontlines #023 — B choice-paradox, seasonal: Bastogne, 22 December 1944 – Brig. Gen. Anthony McAuliffe answers
a German surrender demand with one word, "NUTS!" (painted snowy town + GI in back view, white flags in the snow, the typed
reply, tanks on the relief road; numpy + Pillow). Facts: U.S. Army (army.mil) 'The story of the NUTS! reply' (22 Dec
1944 ~11:30, four Germans – two officers, two enlisted – under two white flags; typed reply "To the German Commander,
N U T S ! The American Commander"; Col. Bud Harper, 327th Glider Infantry, delivered it and told them it meant "Go to
Hell"); National Archives press release NR15-16 (2015: demand under a flag of truce on 22 Dec; "Aw, nuts!" became the
one-word answer; an American officer explained it meant "Go to hell!"; 4th Armored Division's 37th Tank Battalion
relieved Bastogne on 26 Dec); DVIDS/U.S. Army 'Relieving Bastogne (26 DEC 1944)' (encircled 20 Dec, relieved late
afternoon 26 Dec). Figures in back view / far distance only, no likeness, no insignia, no violence shown."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1440, 2560
PH = H
FD = Path(__file__).resolve().parents[4] / 'fonts'
SNOW, SNOW_S = (236, 240, 248), (196, 206, 224)
COAT, COAT_D, HELM = (98, 92, 70), (70, 66, 50), (78, 84, 62)


def F(name, px): return ImageFont.truetype(str(FD / name), px)


def sky(top, low):
    y = np.linspace(0, 1, H)[:, None]
    a, b = np.array(top), np.array(low)
    s = a + (b - a) * np.clip(y / 0.75, 0, 1)
    return Image.fromarray(np.repeat(s[:, None, :], W, axis=1).astype(np.uint8)).convert('RGBA')


def glow(im, cx, cy, r, col, a=150, blur=60):
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (a,))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(blur)))


def snowfall(im, seed, n=260, y0=0, y1=H):
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g); rng = np.random.default_rng(seed)
    for _ in range(n):
        x, y, r = rng.uniform(0, W), rng.uniform(y0, y1), rng.uniform(3, 9)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, int(rng.uniform(120, 230))))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(1)))


def house(d, x, base, w, h, col, roof=(60, 52, 56)):
    d.rectangle((x, base - h, x + w, base), fill=col)
    d.polygon([(x - 20, base - h), (x + w / 2, base - h - w * 0.55), (x + w + 20, base - h)], fill=roof)
    d.polygon([(x - 10, base - h - 6), (x + w / 2, base - h - w * 0.55 + 10), (x + w + 10, base - h - 6),
               (x + w / 2, base - h - w * 0.4)], fill=SNOW)
    for k in range(int(w // 90)):
        wx = x + 30 + k * 90
        d.rectangle((wx, base - h * 0.7, wx + 40, base - h * 0.7 + 60), fill=(40, 40, 52))


def town(d, base, scale=1.0):
    cols = [(150, 140, 136), (128, 122, 126), (170, 160, 150), (120, 116, 124)]
    xs = [-40, 200, 400, 640, 900, 1120, 1300]
    for j, x in enumerate(xs):
        w = (200 + (j * 53) % 90) * scale; h = (260 + (j * 71) % 160) * scale
        house(d, x, base, w, h, cols[j % 4])
    cx = 760                                                                          # church tower + steeple
    d.rectangle((cx - 70, base - 760 * scale, cx + 70, base), fill=(110, 104, 112))
    d.polygon([(cx - 90, base - 760 * scale), (cx, base - 1100 * scale), (cx + 90, base - 760 * scale)], fill=(56, 50, 60))
    d.line([(cx, base - 1100 * scale), (cx, base - 1170 * scale)], fill=(56, 50, 60), width=8)
    d.line([(cx - 26, base - 1140 * scale), (cx + 26, base - 1140 * scale)], fill=(56, 50, 60), width=8)
    d.ellipse((cx - 40, base - 640 * scale, cx + 40, base - 560 * scale), fill=(230, 220, 190))


def gi_back(d, x, y, s):
    """American GI seen from behind: helmet over the back of the head, greatcoat collar, shoulders"""
    d.rounded_rectangle((x - 330 * s, y + 150 * s, x + 330 * s, y + 900 * s), int(160 * s), fill=COAT)   # shoulders/coat
    for k in range(7):                                                                                       # snow on shoulders
        d.chord((x - 320 * s + k * 92 * s, y + 140 * s, x - 200 * s + k * 92 * s, y + 200 * s), 180, 360, fill=SNOW)
    d.rectangle((x - 70 * s, y + 40 * s, x + 70 * s, y + 160 * s), fill=(150, 112, 90))                     # neck
    d.polygon([(x - 140 * s, y + 120 * s), (x + 140 * s, y + 120 * s), (x + 220 * s, y + 250 * s), (x - 220 * s, y + 250 * s)],
              fill=COAT_D)                                                                                    # turned-up collar
    d.line([(x, y + 260 * s), (x, y + 900 * s)], fill=COAT_D, width=int(14 * s))                             # back seam
    d.chord((x - 210 * s, y - 250 * s, x + 210 * s, y + 210 * s), 180, 360, fill=HELM)                       # helmet dome
    d.rounded_rectangle((x - 225 * s, y - 30 * s, x + 225 * s, y + 70 * s), int(40 * s), fill=(64, 70, 50))  # helmet rim
    d.line([(x - 140 * s, y - 170 * s), (x + 60 * s, y - 205 * s)], fill=(110, 118, 92), width=int(10 * s))  # highlight
    d.chord((x - 210 * s, y - 250 * s, x + 210 * s, y + 210 * s), 205, 245, fill=SNOW)                       # snow on helmet


def town_plate():
    im = sky((92, 108, 140), (196, 204, 222))
    glow(im, 1080, 700, 300, (255, 214, 170), 120, 120)
    d = ImageDraw.Draw(im)
    town(d, 1560, 1.0)
    d.polygon([(0, 1540), (W, 1500), (W, H), (0, H)], fill=SNOW)
    for j in range(9):
        x = j * 170; d.ellipse((x - 40, 1520 + (j % 3) * 30, x + 220, 1600 + (j % 3) * 30), fill=(250, 252, 255))
    gi_back(d, 640, 1720, 1.05)
    snowfall(im, 4, 320)
    return im


def walker(d, x, y, s, flag=False):
    d.rounded_rectangle((x - 22 * s, y, x + 22 * s, y + 110 * s), int(14 * s), fill=(70, 72, 74))
    d.ellipse((x - 18 * s, y - 40 * s, x + 18 * s, y + 4 * s), fill=(70, 72, 74))
    d.chord((x - 30 * s, y - 52 * s, x + 30 * s, y + 8 * s), 180, 360, fill=(84, 90, 80))                      # field cap / helmet
    d.line([(x - 34 * s, y - 22 * s), (x + 34 * s, y - 22 * s)], fill=(84, 90, 80), width=int(8 * s))
    d.line([(x - 12 * s, y + 100 * s), (x - 16 * s, y + 170 * s)], fill=(60, 62, 64), width=int(14 * s))
    d.line([(x + 12 * s, y + 100 * s), (x + 18 * s, y + 170 * s)], fill=(60, 62, 64), width=int(14 * s))
    if flag:
        d.line([(x + 30 * s, y + 70 * s), (x + 50 * s, y - 200 * s)], fill=(60, 46, 34), width=int(8 * s))
        d.polygon([(x + 50 * s, y - 200 * s), (x + 190 * s, y - 180 * s), (x + 175 * s, y - 100 * s), (x + 44 * s, y - 115 * s)],
                  fill=(255, 255, 255))


def flags_plate():
    im = sky((120, 136, 166), (214, 220, 232))
    d = ImageDraw.Draw(im)
    for j in range(26):                                                               # dark tree line
        x = j * 60 - 20; h = 220 + (j * 37) % 120
        d.polygon([(x - 50, 1080), (x + 10, 1080 - h), (x + 70, 1080)], fill=(52, 70, 66))
    d.polygon([(0, 1060), (W, 1040), (W, H), (0, H)], fill=SNOW)
    for j in range(6):
        d.arc((-200 + j * 300, 1200 + j * 40, 400 + j * 300, 1400 + j * 40), 190, 340, fill=SNOW_S, width=8)
    for j, (x, fl) in enumerate(((470, True), (640, False), (810, True), (980, False))):   # four men, two white flags
        walker(d, x, 1250 + (j % 2) * 20, 1.9, fl)
    d.polygon([(0, 1900), (380, 1820), (760, 1880), (1100, 1800), (W, 1860), (W, H), (0, H)], fill=(250, 252, 255))
    snowfall(im, 9, 220)
    return im


def reply_plate():
    im = Image.new('RGB', (W, H), (52, 58, 70)).convert('RGBA')
    glow(im, 720, 1280, 700, (255, 236, 190), 110, 120)
    d = ImageDraw.Draw(im)
    d.polygon([(170, 520), (1290, 480), (1320, 2060), (140, 2100)], fill=(246, 242, 228))
    f1, f2 = F('Poppins-800.woff', 64), F('AlfaSlabOne-400.woff', 180)
    d.text((250, 640), 'December 22, 1944', font=f1, fill=(50, 50, 60))
    d.text((250, 820), 'To the German Commander,', font=f1, fill=(40, 40, 50))
    bb = d.textbbox((0, 0), 'N U T S !', font=f2); d.text(((W - bb[2]) / 2 + 10, 1120), 'N U T S !', font=f2, fill=(24, 24, 30))
    d.text((330, 1700), 'The American Commander', font=f1, fill=(40, 40, 50))
    d.text((180, 2160), 'RECREATION', font=F('Poppins-800.woff', 44), fill=(150, 156, 170))
    return im


def tank(d, x, y, s, lights=True):
    c, c2 = (62, 70, 50), (44, 50, 36)
    d.rounded_rectangle((x - 300 * s, y - 40 * s, x + 300 * s, y + 90 * s), int(50 * s), fill=c2)          # tracks
    for k in range(7): d.ellipse((x - 270 * s + k * 90 * s, y - 5 * s, x - 210 * s + k * 90 * s, y + 55 * s), fill=(30, 34, 26))
    d.polygon([(x - 280 * s, y - 40 * s), (x - 220 * s, y - 170 * s), (x + 220 * s, y - 170 * s), (x + 290 * s, y - 40 * s)], fill=c)
    d.polygon([(x - 220 * s, y - 170 * s), (x + 220 * s, y - 170 * s), (x + 200 * s, y - 150 * s), (x - 200 * s, y - 150 * s)], fill=SNOW)
    d.rounded_rectangle((x - 120 * s, y - 290 * s, x + 130 * s, y - 140 * s), int(50 * s), fill=c)          # turret
    d.rectangle((x + 120 * s, y - 250 * s, x + 420 * s, y - 220 * s), fill=c2)                              # gun
    d.chord((x - 110 * s, y - 300 * s, x + 120 * s, y - 230 * s), 180, 360, fill=SNOW)


def relief_plate():
    im = sky((120, 118, 150), (250, 196, 140))
    glow(im, 720, 1150, 380, (255, 220, 160), 170, 90)
    d = ImageDraw.Draw(im)
    town(d, 1250, 0.8)
    d.polygon([(0, 1240), (W, 1220), (W, H), (0, H)], fill=SNOW)
    d.polygon([(640, 1240), (800, 1240), (1300, H), (140, H)], fill=(206, 200, 196))                       # road into town
    for k in range(12): d.line([(720, 1300 + k * 110), (720, 1350 + k * 110)], fill=(240, 236, 230), width=10)
    tank(d, 980, 1700, 0.7)
    tank(d, 560, 2260, 1.15)
    snowfall(im, 12, 180)
    return im


def paint(work):
    out = Path(work)
    for sub in ('town', 'flags', 'reply', 'relief'): (out / sub).mkdir(parents=True, exist_ok=True)
    town_plate().convert('RGB').save(out / 'town' / '00.png')
    flags_plate().convert('RGB').save(out / 'flags' / '00.png')
    reply_plate().convert('RGB').save(out / 'reply' / '00.png')
    relief_plate().convert('RGB').save(out / 'relief' / '00.png')


YEL = dict(font='AlfaSlabOne-400', paper=(255, 214, 40), ink=(20, 20, 20), tape=False)
EPISODE = dict(
    chapter='One Word',
    title="The Germans Demanded Surrender. He Answered With One Word. #shorts",
    description=("Bastogne, Belgium, December 1944. The U.S. 101st Airborne Division and other units were surrounded in the "
                 "snow during the Battle of the Bulge. On 22 December, four German soldiers walked up under white flags "
                 "with a typed demand to surrender. Brigadier General Anthony McAuliffe's written reply was a single word: "
                 "\"To the German Commander, NUTS! The American Commander.\" When the Germans asked what it meant, Colonel "
                 "Bud Harper told them it meant \"Go to hell.\" The town held out until tanks of the 4th Armored Division "
                 "broke through on 26 December.\n"
                 "Sources: U.S. Army (army.mil), 'The story of the NUTS! reply'; U.S. National Archives, Battle of the Bulge "
                 "document display (press release NR15-16); U.S. Army/DVIDS, 'Relieving Bastogne (26 DEC 1944)'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['bastogne', 'nuts', 'mcauliffe', 'battle of the bulge', '101st airborne', 'ww2 christmas', 'ww2 stories',
          'world war 2', 'true war stories', 'military history', 'shorts'],
    voice='am_michael',
    punch=0.08,
    say={'McAuliffe': 'Mack Awliff', 'Bastogne': 'Bastone'},
    lines=["Surrounded. Freezing. Asked to surrender.",
           "His answer was one word. Nuts!",
           "Four Germans had walked up under white flags, carrying a typed demand.",
           "When they asked what it meant, an American colonel told them: go to hell.",
           "The general was Anthony McAuliffe. The town was Bastogne, three days before Christmas.",
           "The town held, until American tanks broke through on December twenty-sixth."],
    gaps=[0.15, 0.3, 0.4, 0.35, 0.4, 0.4],
    display=[(5, 'twenty-sixth.', '26.')],
    plates=[dict(stages=['town/00.png']), dict(stages=['flags/00.png']), dict(stages=['reply/00.png']),
            dict(stages=['relief/00.png'])],
    camera=[(0, 700, 1560, 1750), ('L0.end', 720, 1350, 2300),
            ('L1', 720, 1300, 2100), ('L1.end', 720, 1280, 2450),
            ('L2', 720, PH + 1350, 2000), ('L2.end', 760, PH + 1300, 1650),
            ('L3', 720, 2 * PH + 1300, 2450), ('L3.end', 720, 2 * PH + 1250, 2250),
            ('L4', 720, 3 * PH + 960, 1850), ('L4.end', 720, 3 * PH + 1000, 1950),
            ('L5', 720, 3 * PH + 1560, 1900), ('END', 720, 3 * PH + 1400, 2300)],
    cards=[dict(at=0, until='L1:Nuts-0.1', text='SURROUNDED', size=110, x=540, y=250, rot=-2, font='AlfaSlabOne-400',
                paper=(255, 255, 255), ink=(20, 20, 20), tape=False),
           dict(at='L1:Nuts', until='L2-0.1', text='NUTS!', size=230, x=540, y=820, rot=-4, **YEL)],
    caption=dict(y=0.86),
    stamps=[dict(at='L5:held', text='IT HELD', size=120, color=(170, 30, 24), x=540, y=300, rot=-5, until='END')],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.45), pulse=True, ticks=True)),
                         ('L2', 'L5', ['Esus', 'Dm9'], dict(bright=(0.35, 0.5), pulse=True, ticks=True)),
                         ('L5', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.45, 0.3), gain=(1, 0.0)))],
               events=[('L1:Nuts', 'impact', dict(level=0.5)), ('L5:held', 'impact', dict(level=0.4))]),
)
