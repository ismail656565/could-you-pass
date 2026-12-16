"""HiddenFrontlines #026 — B REVERSAL / CHOICE-PARADOX: Witold Pilecki let himself be caught to get into Auschwitz.
Respectful: no camp violence, no victims' images, no camp sign text; figures only from behind as silhouettes, grey snow
light. Plates: the figure from behind at a plain wire gate (frame 0, yellow box ON PURPOSE), two hands passing a tiny
folded note (the secret network + reports), three figures walking away at night (escape), a report on a desk (London).
Facts (Auschwitz-Birkenau State Museum, 'Story of Witold Pilecki, co-founder of resistance in Auschwitz'; Smithsonian
Magazine, 'The Daring Polish Resistance Fighter Who Volunteered to Be Sent to Auschwitz'): chosen for the mission, he
deliberately let himself be caught in a round-up in Warsaw on 19 September 1940 under the false name Tomasz Serafiński;
deported to Auschwitz 21-22 September 1940; built a military-style resistance organisation inside the camp; his first
report left with a released prisoner in October 1940 and reached the Polish government-in-exile in London (arrived in
England 18 March 1941); later reports went out with escapees; he escaped in late April 1943 with Jan Redzej and Edward
Ciesielski."""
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


def gate_plate():
    im = grad(GREY_T, GREY_L, 0.6)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 1700, W, H), fill=SNOW)
    for bx in (60, 1080):                                                     # long low barracks in the haze
        d.rectangle((bx, 1260, bx + 360, 1700), fill=(130, 132, 140))
        d.polygon([(bx - 20, 1260), (bx + 180, 1150), (bx + 380, 1260)], fill=(112, 114, 122))
    wire(d, 1180, 1720, posts=(140, 420, 1020, 1300))
    d.rectangle((520, 1000, 570, 1760), fill=(40, 42, 48)); d.rectangle((870, 1000, 920, 1760), fill=(40, 42, 48))
    d.rectangle((520, 1000, 920, 1040), fill=(40, 42, 48))                    # plain gate frame, no sign
    d.polygon([(560, 1760), (880, 1760), (1300, H), (140, H)], fill=(196, 202, 214))   # path
    figure(d, 720, 1520, 1.25)
    snowfall(im, 7, 200)
    return im


def note_plate():
    im = Image.new('RGB', (W, H), (46, 36, 30)).convert('RGBA')
    glow(im, 720, 1300, 620, (255, 200, 130), 150, 140)
    d = ImageDraw.Draw(im)
    for k in range(9): d.line([(0, 300 + k * 260), (W, 300 + k * 260)], fill=(60, 46, 36), width=10)   # bunk planks
    SK = (214, 178, 146)
    d.rounded_rectangle((-60, 1220, 640, 1420), 90, fill=COAT)               # left sleeve + hand
    d.ellipse((520, 1210, 760, 1420), fill=SK)
    d.rounded_rectangle((800, 1260, 1500, 1460), 90, fill=(70, 64, 60))      # right sleeve + hand
    d.ellipse((680, 1250, 920, 1460), fill=SK)
    d.polygon([(640, 1190), (820, 1160), (840, 1260), (660, 1290)], fill=(244, 236, 214))   # tiny folded note
    for k in range(4): d.line([(665, 1205 + k * 18), (810, 1180 + k * 18)], fill=(120, 120, 130), width=4)
    return im


def escape_plate():
    im = grad((14, 18, 36), (44, 52, 80), 0.7)
    glow(im, 1120, 560, 160, (230, 234, 255), 200, 40)
    d = ImageDraw.Draw(im)
    d.ellipse((1060, 500, 1180, 620), fill=(236, 238, 250))                  # moon
    d.rectangle((0, 1500, W, H), fill=(60, 68, 92))
    wire(d, 1240, 1540, col=(20, 22, 30))
    d.polygon([(620, 1540), (820, 1540), (1400, H), (40, H)], fill=(84, 92, 118))
    for k, (x, y, s) in enumerate(((620, 1900, 0.9), (800, 1950, 0.95), (980, 2000, 1.0))):
        figure(d, x, y, s * 0.55, cap=(k != 1))
    return im


def report_plate():
    im = Image.new('RGB', (W, H), (70, 54, 40)).convert('RGBA')
    glow(im, 720, 1250, 700, (255, 214, 150), 170, 160)
    d = ImageDraw.Draw(im)
    d.polygon([(260, 820), (1200, 760), (1260, 1900), (300, 1960)], fill=(240, 232, 210))      # report page
    for k in range(20):
        y = 900 + k * 50
        d.line([(340, y + 4), (1120 - (k % 4) * 60, y - 50 * 0.064 * 1 + 0)], fill=(70, 70, 80), width=6)
    d.polygon([(920, 1700), (1360, 1640), (1400, 2000), (960, 2060)], fill=(200, 176, 130))    # envelope
    d.line([(920, 1700), (1160, 1880), (1360, 1640)], fill=(150, 126, 90), width=6)
    return im


def paint(work):
    out = Path(work)
    for sub in ('gate', 'note', 'escape', 'report'): (out / sub).mkdir(parents=True, exist_ok=True)
    gate_plate().convert('RGB').save(out / 'gate' / '00.png')
    note_plate().convert('RGB').save(out / 'note' / '00.png')
    escape_plate().convert('RGB').save(out / 'escape' / '00.png')
    report_plate().convert('RGB').save(out / 'report' / '00.png')


YEL = dict(font='AlfaSlabOne-400', paper=(255, 214, 40), ink=(20, 20, 20), tape=False)
EPISODE = dict(
    chapter='The Man Who Went In',
    title="Everyone Tried to Escape Auschwitz. He Got Himself Sent IN. #shorts",
    description=("In September 1940 Polish officer Witold Pilecki did something almost unthinkable: chosen by his "
                 "underground organisation, he let himself be caught in a German round-up in Warsaw on purpose, under a "
                 "false name, to get into Auschwitz. Inside the camp he built a secret resistance network and smuggled "
                 "out reports about what was happening there. His first report left with a released prisoner in "
                 "October 1940 and reached the Polish government-in-exile in London in March 1941. In April 1943 he "
                 "escaped with two fellow prisoners.\n"
                 "Sources: Auschwitz-Birkenau State Museum, 'Story of Witold Pilecki, co-founder of resistance in "
                 "Auschwitz'; Smithsonian Magazine, 'The Daring Polish Resistance Fighter Who Volunteered to Be Sent to "
                 "Auschwitz'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['witold pilecki', 'auschwitz volunteer', 'polish resistance', 'ww2 stories', 'ww2 history', 'true story',
          'military history', 'history', 'shorts'],
    voice='am_michael',
    punch=0.08,
    lines=["Everyone wanted out of Auschwitz. He got himself sent in.",
           "He let himself be caught in a street round-up. On purpose.",
           "Inside, he quietly built a secret resistance network.",
           "His name was Witold Pilecki, and it was September nineteen forty.",
           "His reports were smuggled out, the first one with a released prisoner.",
           "In April nineteen forty-three, he escaped with two fellow prisoners.",
           "By then, his first report had long reached London."],
    say={'Pilecki': 'Pih-letskee', 'Witold': 'Veetold'},
    gaps=[0.15, 0.35, 0.35, 0.4, 0.35, 0.4, 0.4],
    display=[(3, 'nineteen', '1940.'), (3, 'forty.', ''), (5, 'nineteen', '1943,'), (5, 'forty-three,', '')],
    plates=[dict(stages=['gate/00.png']), dict(stages=['note/00.png']), dict(stages=['escape/00.png']),
            dict(stages=['report/00.png'])],
    camera=[(0, 720, 1500, 2200), ('L0.end', 720, 1560, 1900),
            ('L1', 720, 1700, 1500), ('L1.end', 720, 1500, 2100),
            ('L2', 720, PH + 1300, 1700), ('L2.end', 720, PH + 1300, 1300),
            ('L3', 720, 1400, 2400), ('L3.end', 720, 1450, 2200),
            ('L4', 720, PH + 1300, 1300), ('L4.end', 720, PH + 1300, 1100),
            ('L5', 720, 2 * PH + 1500, 2200), ('L5.end', 800, 2 * PH + 1800, 1700),
            ('L6', 760, 3 * PH + 1400, 2000), ('END', 760, 3 * PH + 1400, 2300)],
    cards=[dict(at=0, until='L1.end', text='ON PURPOSE', size=100, x=540, y=1300, rot=-3, **YEL)],
    caption=dict(y=0.86),
    stamps=[dict(at='L5:escaped', until='L6', text='HE GOT OUT', size=100, color=(170, 30, 24), x=540, y=300, rot=-6),
            dict(at='L6:london', text='LONDON', size=100, color=(170, 30, 24), x=540, y=300, rot=-5)],
    music=dict(sections=[(0, 'L3', ['Dm9', 'Am9'], dict(bright=(0.2, 0.35), pulse=True, ticks=True)),
                         ('L3', 'L5', ['Esus', 'Dm9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L5', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.45, 0.3), gain=(1, 0.0), plucks=0.3))],
               events=[('L1:purpose', 'impact', dict(level=0.4)), ('L5:escaped', 'impact', dict(level=0.4))]),
)
