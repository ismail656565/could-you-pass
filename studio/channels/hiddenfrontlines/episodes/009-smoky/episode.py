"""HiddenFrontlines #009 — One Soldier, One Decision: the four-pound dog who ran a wire through a buried pipe
(painted airfield + cut-away pipe, numpy + Pillow). Facts (Wikipedia 'Smoky (war dog)'; National Geographic 2014
'Dogs of war … Smoky'; Military.com 'The World's First Therapy Dog Was a WWII Pacific Veteran'): Smoky, a Yorkshire
terrier of about 4 lb, owned by Cpl. William Wynne; at an airfield at Lingayen Gulf, Luzon (Philippines), 1945,
a telegraph wire had to run through a 70-ft pipe, 8 inches in diameter, partly filled with soil; a string tied to her
collar, she crawled through and the wire was pulled after; this spared the men about three days of digging that
would have exposed them and the aircraft to enemy fire. Generic aircraft silhouettes, no insignia, no gore."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1440, 2560
FD = Path(__file__).resolve().parents[4] / 'fonts'
SIL = (30, 30, 34)
TAN, STEEL, DARK = (196, 150, 92), (86, 94, 110), (40, 34, 30)


def F(name, px):
    return ImageFont.truetype(str(FD / name), px)


def dog(d, x, foot, h, face=1):
    """small terrier seen from the side, facing right if face=1; (x, foot) = between the feet"""
    u = h / 100.0
    X = lambda v: x + face * v * u
    def E(cx, cy, rx, ry, col):
        a, b = sorted((X(cx - rx), X(cx + rx)))
        d.ellipse((a, foot - (cy + ry) * u, b, foot - (cy - ry) * u), fill=col)
    for lx in (-28, -16, 18, 30):                                                      # legs
        a, b = sorted((X(lx - 5), X(lx + 5)))
        d.rounded_rectangle((a, foot - 30 * u, b, foot), int(3 * u), fill=TAN)
    E(0, 42, 44, 22, STEEL)                                                            # body (blue-grey coat)
    E(-30, 38, 18, 20, STEEL)
    d.polygon([(X(-42), foot - 52 * u), (X(-60), foot - 82 * u), (X(-48), foot - 50 * u)], fill=STEEL)   # tail
    E(44, 62, 22, 20, TAN)                                                             # head
    E(62, 56, 14, 10, TAN)                                                             # muzzle
    E(74, 58, 4, 4, DARK)                                                              # nose
    E(50, 66, 3.5, 3.5, DARK)                                                          # eye
    for ex in (34, 50):                                                                # pointed ears
        d.polygon([(X(ex - 7), foot - 76 * u), (X(ex), foot - 100 * u), (X(ex + 7), foot - 76 * u)], fill=TAN)
    a, b = sorted((X(26), X(36)))
    d.rectangle((a, foot - 58 * u, b, foot - 50 * u), fill=(170, 40, 34))              # collar


def plane(d, x, y, s, col):
    d.ellipse((x - 160 * s, y - 22 * s, x + 160 * s, y + 22 * s), fill=col)            # fuselage
    d.polygon([(x - 30 * s, y), (x + 40 * s, y), (x + 10 * s, y + 70 * s), (x - 60 * s, y + 70 * s)], fill=col)  # wing
    d.polygon([(x - 150 * s, y), (x - 120 * s, y), (x - 160 * s, y - 70 * s), (x - 185 * s, y - 70 * s)], fill=col)  # tail


def field():
    rng = np.random.default_rng(9)
    y = np.linspace(0, 1, H)[:, None]
    top, low = np.array([120, 140, 150]), np.array([226, 200, 150])
    sky = top + (low - top) * np.clip(y / 0.55, 0, 1)
    im = Image.fromarray(np.repeat(sky[:, None, :], W, axis=1).astype(np.uint8)).convert('RGBA')
    d = ImageDraw.Draw(im)
    d.polygon([(0, 1150), (300, 1040), (640, 1120), (1000, 1000), (1440, 1100), (1440, 1400), (0, 1400)], fill=(96, 116, 92))
    for px in range(-40, 1500, 95):                                                    # palm silhouettes
        if rng.random() < 0.45:
            ph = rng.uniform(140, 240)
            d.line([(px, 1260), (px + 12, 1260 - ph)], fill=(60, 74, 58), width=10)
            for a in range(6):
                ang = np.pi * (0.1 + a * 0.16)
                d.line([(px + 12, 1260 - ph), (px + 12 + 70 * np.cos(ang), 1260 - ph + 40 - 70 * np.sin(ang) * 0.6)],
                       fill=(60, 74, 58), width=12)
    d.polygon([(0, 1250), (W, 1220), (W, H), (0, H)], fill=(170, 146, 104))           # airstrip ground
    d.polygon([(380, 1240), (1060, 1240), (1440, 1560), (0, 1560)], fill=(150, 140, 124))  # runway
    plane(d, 1080, 1160, 1.1, SIL); plane(d, 360, 1190, 0.8, (52, 56, 62))
    for k in range(10):
        yy = 1600 + k * 80
        d.line([(0, yy + rng.uniform(-10, 10)), (W, yy - 20 + rng.uniform(-10, 10))], fill=(156, 132, 94), width=4)
    return im, d


def paint(work):
    out = Path(work); (out / 'pipe').mkdir(parents=True, exist_ok=True); (out / 'under').mkdir(exist_ok=True)
    im, d = field()
    # huge pipe mouth in the foreground (perspective: dark opening, rim)
    d.ellipse((540, 1420, 1500, 2380), fill=(120, 116, 110))
    d.ellipse((600, 1480, 1440, 2320), fill=(18, 16, 16))
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(glow).ellipse((60, 1700, 820, 2500), fill=(255, 230, 170, 110))
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(80)))
    d = ImageDraw.Draw(im)
    d.ellipse((240, 2250, 640, 2300), fill=(120, 96, 66))                              # shadow
    dog(d, 420, 2270, 330)
    # the string from the collar into the pipe
    d.line([(560, 2085), (700, 2050), (860, 2000)], fill=(250, 245, 230), width=6)
    im.convert('RGB').save(out / 'pipe' / '00_mouth.png')

    # cut-away: soil with the long pipe, the dog inside, the wire following
    rng = np.random.default_rng(3)
    u = Image.new('RGB', (W, H), (92, 70, 48)).convert('RGBA'); d = ImageDraw.Draw(u)
    d.rectangle((0, 0, W, 700), fill=(170, 146, 104))
    plane(d, 1000, 560, 1.0, SIL)
    for _ in range(260):
        x, y, r = rng.uniform(0, W), rng.uniform(720, H), rng.uniform(6, 22)
        d.ellipse((x - r, y - r * .7, x + r, y + r * .7), fill=(78, 58, 40))
    d.line([(0, 710), (W, 690)], fill=(60, 46, 32), width=10)
    top, bot = 1180, 1520
    d.rectangle((0, top, W, bot), fill=(110, 108, 104)); d.rectangle((0, top + 26, W, bot - 26), fill=(22, 20, 20))
    for k, x0 in enumerate((180, 860)):                                                # soil plugs inside the pipe
        d.polygon([(x0, bot - 26), (x0 + 60, bot - 120), (x0 + 220, bot - 140), (x0 + 300, bot - 26)], fill=(96, 74, 50))
    dog(d, 720, bot - 30, 230)
    d.line([(0, bot - 140), (300, bot - 150), (560, bot - 160), (600, bot - 170)], fill=(250, 245, 230), width=6)
    t = F('Anton-400.woff', 96)
    d.text((720, 1840), '70 FEET LONG', font=t, fill=(240, 226, 196), anchor='mm')
    d.text((720, 1960), '8 INCHES WIDE', font=t, fill=(240, 226, 196), anchor='mm')
    u.convert('RGB').save(out / 'under' / '00_cut.png')


PH = 2560
EPISODE = dict(
    chapter='The Dog in the Pipe',
    title="The 4-Pound Dog Who Saved Soldiers 3 Days of Digging #shorts",
    description=("One Soldier, One Decision. In 1945, at an airfield at Lingayen Gulf on Luzon in the Philippines, US "
                 "engineers had to run a telegraph wire through a buried pipe 70 feet long and 8 inches wide, partly "
                 "filled with soil. Instead of digging it up under enemy fire, they tied a string to the collar of "
                 "Smoky – a Yorkshire terrier of about four pounds, owned by Cpl. William Wynne – and she crawled "
                 "through. The wire was pulled after her, sparing the men about three days of digging.\n"
                 "Sources: Wikipedia 'Smoky (war dog)'; National Geographic (2014); Military.com.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['smoky the dog', 'smoky war dog', 'yorkshire terrier', 'ww2 dog', 'animals in war', 'ww2 stories',
          'military history', 'war dog'],
    voice='am_michael',
    lines=["Engineers sent a tiny dog into a buried pipe.",
           "Seventy feet long. Eight inches wide. Partly filled with dirt.",
           "They tied a string to her collar, and she crawled into the dark.",
           "She came out the other end. The wire could follow the string.",
           "No digging under fire. She was Smoky. A four-pound Yorkshire terrier.",
           "Luzon, nineteen forty-five. She saved the men about three days of digging."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.4, 0.4],
    display=[(1, 'Seventy', '70'), (1, 'Eight', '8'), (4, 'four-pound', '4-pound'),
             (5, 'nineteen', '1945.'), (5, 'forty-five.', '')],
    plates=[dict(stages=['pipe/00_mouth.png'], show=[(0, 0)]), dict(stages=['under/00_cut.png'], show=[(0, 0)])],
    camera=[(0, 720, 1800, 2000), ('L1', 720, 1760, 2100), ('L2', 720, PH + 1300, 2300), ('L3.end', 720, PH + 1330, 1900),
            ('L4', 720, 1400, 2500), ('END', 720, 1360, 2500)],
    cards=[dict(at=0, until='L1-0.2', text='SHE WENT IN', font='AlfaSlabOne-400', size=96, paper=(250, 248, 240),
                ink=(20, 20, 20), tape=False, x=540, y=1500, rot=-2)],
    caption=dict(y=0.88),
    stamps=[dict(at='L3:the', text='CONNECTED', size=110, color=(170, 30, 24), x=540, y=360, rot=-7, until='L4')],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.2, 0.35), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Esus', 'Dm9'], dict(bright=(0.35, 0.5), pulse=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.45, 0.3), gain=(1, 0.0)))]),
)
