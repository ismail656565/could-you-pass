"""HiddenFrontlines #032 — B CHOICE: Lt. (j.g.) Thomas Hudner, US Navy, 4 December 1950, near the Chosin Reservoir, Korea.
His squadron mate and wingman partner Ensign Jesse L. Brown was hit by ground fire and crash-landed his F4U Corsair on a
snow-covered mountainside behind enemy lines; he was trapped in the cockpit, the engine was burning. Hudner deliberately
crash-landed wheels-up nearby, packed snow around the fire with his bare hands, radioed for an axe and extinguisher;
a rescue helicopter came, but Brown could not be freed and died there. Hudner received the Medal of Honor from
President Truman on 13 April 1951.
Respectful: figures from behind, no portrait, no injury details, no gore.
Facts: Naval History and Heritage Command 'Thomas Hudner' (namesake page: hit, snowy mountainside behind enemy lines,
deliberate wheels-up crash landing, snow packed with bare hands, axe + extinguisher, helicopter, Brown died, Medal of
Honor 13 April 1951 from Truman); PBS 'American Valor – Thomas Hudner' (deliberate wheels-up landing, bare hands,
helicopter, first Navy Medal of Honor of the Korean War)."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
JACK, JACK_L = (96, 84, 58), (200, 184, 140)
RNG = np.random.default_rng(32)


def grad(stops):
    ys = np.linspace(0, 1, H)
    a = np.stack([np.interp(ys, [s[0] for s in stops], [s[1][k] for s in stops]) for k in range(3)], 1)
    return Image.fromarray(np.repeat(a[:, None, :], W, axis=1).astype(np.uint8)).convert('RGBA')


def layer(im, fn, blur=0):
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); fn(ImageDraw.Draw(g))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(blur)) if blur else g)


def glow(im, x, y, r, col=(255, 236, 170), k=1.0):
    """additive light"""
    Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
    f = np.exp(-((X - x) ** 2 + (Y - y) ** 2) / (2 * (r * 0.5) ** 2))[..., None] * k
    a = np.asarray(im.convert('RGB')).astype(np.float32)
    a = a + f * np.array(col, np.float32)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert('RGBA')


def smoke(im, pts, col=(226, 226, 224), a=120, blur=50):
    layer(im, lambda d: [d.ellipse((x - r, y - r * 0.75, x + r, y + r * 0.75), fill=col + (a,)) for x, y, r in pts], blur)


def put(im, lay, x, y, rot=0, s=1.0):
    if s != 1: lay = lay.resize((int(lay.width * s), int(lay.height * s)), Image.LANCZOS)
    lay = lay.rotate(rot, expand=True, resample=Image.BICUBIC)
    full = Image.new('RGBA', (W, H), (0, 0, 0, 0)); full.paste(lay, (int(x - lay.width / 2), int(y - lay.height / 2)))
    im.alpha_composite(full)


def airman(im, x, y, s, reach=0):
    """from behind: leather flying helmet, sheepskin collar, jacket; reach=1: both arms toward the light on the right"""
    def f(d):
        P = lambda *p: [(x + a * s, y + b * s) for a, b in p]
        O = (34, 22, 16, 255)
        for lx in (-110, 30):
            d.polygon(P((lx, 640), (lx + 100, 640), (lx + 110, 1150), (lx - 10, 1150)), fill=(74, 70, 52, 255), outline=O)
            d.rounded_rectangle([*P((lx - 24, 1120))[0], *P((lx + 122, 1230))[0]], 30 * s, fill=(40, 28, 22, 255))
        d.polygon(P((-215, 110), (215, 110), (190, 690), (-190, 690)), fill=JACK + (255,), outline=O, width=int(10 * s))
        d.polygon(P((150, 130), (215, 110), (190, 690), (120, 690)), fill=JACK_L + (255,))              # rim light
        d.line(P((0, 150), (0, 680)), fill=O, width=int(8 * s))
        d.rounded_rectangle([*P((-200, 650))[0], *P((200, 735))[0]], 30 * s, fill=(222, 206, 170, 255), outline=O, width=int(8 * s))
        for sx, tip in ((-1, (150, 470)), (1, (400, 400))) if reach else ((-1, (-270, 560)), (1, (330, 470))):
            p = P((sx * 185, 170), ((sx * 185 + tip[0]) / 2 + sx * 70, 420), tip)
            d.line(p, fill=O, width=int(132 * s), joint='curve'); d.line(p, fill=JACK + (255,) if sx < 0 else JACK_L + (255,), width=int(112 * s), joint='curve')
            hx, hy = p[-1]; d.ellipse((hx - 56 * s, hy - 52 * s, hx + 56 * s, hy + 52 * s), fill=(232, 184, 146, 255), outline=O, width=int(8 * s))
        d.rounded_rectangle([*P((-170, 60))[0], *P((170, 190))[0]], 60 * s, fill=(236, 220, 186, 255), outline=O, width=int(8 * s))
        d.ellipse([*P((-130, -190))[0], *P((130, 110))[0]], fill=(104, 64, 38, 255), outline=O, width=int(10 * s))
        d.arc([*P((-120, -180))[0], *P((120, 100))[0]], -60, 60, fill=JACK_L + (255,), width=int(22 * s))
        d.line(P((0, -185), (0, 70)), fill=O, width=int(7 * s))
        d.ellipse([*P((90, -70))[0], *P((160, 30))[0]], fill=(40, 34, 30, 255))
        d.ellipse([*P((-160, -70))[0], *P((-90, 30))[0]], fill=(40, 34, 30, 255))
        d.line(P((-128, -100), (128, -100)), fill=(40, 34, 30, 255), width=int(26 * s))
    layer(im, f)



NAVY, NAVY_D, NAVY_L = (40, 62, 104, 255), (24, 38, 68, 255), (96, 126, 170, 255)
SNOW, SNOW_S = (238, 244, 250, 255), (170, 190, 214, 255)


def corsair(L=1200, gear=False):
    """dark-blue F4U Corsair, side view, nose to the right, inverted gull wing seen from the side as a bent strip"""
    im = Image.new('RGBA', (L + 300, 800), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    k = L / 1200; O = (14, 20, 34, 255)
    P = lambda *p: [(150 + a * k, 400 + b * k) for a, b in p]
    d.polygon(P((20, -40), (10, -250), (90, -270), (190, -60)), fill=NAVY, outline=O, width=9)            # fin
    d.polygon(P((0, -40), (300, -80), (800, -110), (1080, -110), (1130, -60), (1130, 60), (1060, 100), (700, 90),
                (300, 40), (0, 10)), fill=NAVY, outline=O, width=10)
    d.polygon(P((0, 5), (300, 34), (700, 80), (1060, 92), (1100, 70), (700, 60), (300, 20)), fill=NAVY_D)
    d.line(P((320, -78), (800, -104), (1060, -104)), fill=NAVY_L, width=int(12 * k))
    d.polygon(P((560, -100), (610, -190), (760, -200), (820, -108)), fill=(160, 196, 220, 255), outline=O, width=8)  # canopy
    d.line(P((690, -196), (700, -104)), fill=O, width=7)
    d.rectangle([*P((1110, -100))[0], *P((1150, 90))[0]], fill=NAVY_D, outline=O, width=6)                   # cowling ring
    d.ellipse([*P((1145, -20))[0], *P((1185, 20))[0]], fill=(60, 60, 60, 255))
    for a in (-70, 70): d.line(P((1165, 0), (1175, a * 3.6)), fill=(30, 30, 34, 255), width=int(26 * k))    # propeller
    d.polygon(P((620, 20), (720, 120), (980, 120), (1010, 20)), fill=NAVY, outline=O, width=9)              # wing root
    d.polygon(P((30, -20), (220, -30), (190, 30), (20, 20)), fill=NAVY_L, outline=O, width=7)               # tailplane
    d.text(P((380, -40))[0], '', fill=(255, 255, 255, 255))
    return im


def mountains(im, horizon=1500, dusk=False):
    def f(d):
        far = (150, 166, 196, 255) if not dusk else (120, 110, 150, 255)
        d.polygon([(-50, horizon), (200, horizon - 420), (420, horizon - 250), (700, horizon - 560), (980, horizon - 300),
                   (1200, horizon - 470), (1500, horizon - 200), (1500, horizon + 50), (-50, horizon + 50)], fill=far)
        d.polygon([(700, horizon - 560), (640, horizon - 440), (720, horizon - 470), (780, horizon - 420)], fill=(240, 244, 250, 255))
        d.polygon([(200, horizon - 420), (150, horizon - 330), (230, horizon - 350)], fill=(240, 244, 250, 255))
        d.polygon([(-50, horizon + 40), (500, horizon - 120), (1000, horizon + 20), (1500, horizon - 60), (1500, H), (-50, H)], fill=SNOW)
        for kk in range(26):
            x, y = RNG.uniform(0, W), RNG.uniform(horizon + 40, H)
            w = RNG.uniform(120, 420)
            d.arc((x - w, y - 40, x + w, y + 40), 200, 340, fill=SNOW_S, width=int(RNG.integers(6, 14)))
        for kk in range(16):                                                         # dark rocks / pines
            x, y = RNG.uniform(0, W), RNG.uniform(horizon + 60, horizon + 500)
            s = RNG.uniform(30, 70)
            d.polygon([(x, y - s * 2.2), (x - s, y), (x + s, y)], fill=(40, 60, 70, 255))
    layer(im, f)


def crashed(im, x, y, s, rot, fire=True):
    put(im, corsair(int(1200 * s)), x, y, rot)
    layer(im, lambda d: d.ellipse((x - 700 * s, y + 60 * s, x + 700 * s, y + 200 * s), fill=SNOW), 6)  # half buried
    if fire:
        fx, fy = x + 520 * s * math.cos(math.radians(-rot)), y - 520 * s * math.sin(math.radians(-rot)) - 40 * s
        smoke(im, [(fx + 40 * kk * s, fy - 170 * kk * s, (90 + 30 * kk) * s) for kk in range(9)], (70, 70, 76), 200, 22)
        smoke(im, [(fx + 60 * kk * s, fy - 190 * kk * s, (60 + 26 * kk) * s) for kk in range(8)], (140, 140, 146), 150, 30)
        return fx, fy
    return None


def sky(top, bot):
    return grad([(0, top), (1, bot)])


def runner(im, x, y, s):
    airman(im, x, y, s)


def scene_crash():
    im = sky((96, 126, 168), (206, 216, 230))
    mountains(im, 1250)
    fx, fy = crashed(im, 700, 1480, 0.72, 4)
    im = glow(im, fx, fy, 260, (255, 150, 60), 0.9)
    crashed(im, 330, 1300, 0.36, -6, fire=False)
    airman(im, 560, 1760, 0.6)
    return im


def scene_run():
    im = sky((110, 136, 176), (214, 222, 236))
    mountains(im, 1050)
    fx, fy = crashed(im, 700, 1380, 0.9, 3)
    im = glow(im, fx, fy, 320, (255, 140, 50), 1.0)
    airman(im, 430, 1560, 0.85, reach=1)
    return im


def scene_hit():
    im = sky((70, 100, 150), (190, 206, 226))
    mountains(im, 1900)
    put(im, corsair(1150), 760, 1050, -16)
    smoke(im, [(200 + 70 * kk, 1330 - 20 * kk, 60 + 8 * kk) for kk in range(8)][::-1], (60, 60, 66), 210, 22)
    im = glow(im, 860, 1100, 200, (255, 150, 60), 0.9)
    smoke(im, [(1100, 500, 90), (300, 620, 70), (1250, 760, 60)], (90, 90, 96), 200, 16)     # flak puffs
    return im


def scene_snow():
    im = sky((130, 150, 180), (222, 230, 240))
    layer(im, lambda d: d.rectangle((0, 1300, W, H), fill=SNOW))
    put(im, corsair(1900), 560, 1050, 4)                                            # close: nose + cockpit
    layer(im, lambda d: d.rectangle((0, 1380, W, H), fill=SNOW), 4)
    smoke(im, [(1150 + 30 * kk, 1000 - 160 * kk, 120 + 40 * kk) for kk in range(8)], (70, 70, 76), 200, 26)
    im = glow(im, 1150, 1080, 360, (255, 140, 50), 0.9)
    def arms(d):
        for sx in (-1, 1):
            p = [(720 + sx * 480, H), (720 + sx * 330, 2050), (720 + sx * 170, 1720)]
            d.line(p, fill=(34, 22, 16, 255), width=220, joint='curve'); d.line(p, fill=JACK + (255,), width=194, joint='curve')
            hx, hy = p[-1]
            d.ellipse((hx - 92, hy - 80, hx + 92, hy + 92), fill=(240, 186, 142, 255), outline=(70, 34, 18, 255), width=9)
        d.ellipse((450, 1560, 990, 1780), fill=(250, 252, 255, 255), outline=SNOW_S, width=10)       # snow in both hands
        for kk in range(30):
            x, y = RNG.uniform(400, 1050), RNG.uniform(1380, 1600)
            d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=(255, 255, 255, 255))
    layer(im, arms)
    return im


def heli(L=900):
    im = Image.new('RGBA', (L + 400, 700), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    k = L / 900; O = (20, 24, 30, 255); C = (52, 60, 70, 255)
    P = lambda *p: [(200 + a * k, 350 + b * k) for a, b in p]
    d.line(P((-150, -170), (1050, -170)), fill=O, width=int(16 * k))                 # rotor
    d.line(P((450, -170), (450, -110)), fill=O, width=int(20 * k))
    d.ellipse([*P((500, -110))[0], *P((900, 130))[0]], fill=(170, 200, 220, 200), outline=O, width=10)   # bubble
    d.polygon(P((0, -30), (520, -40), (520, 40), (0, 10)), fill=C, outline=O, width=8)       # tail boom
    d.ellipse([*P((-40, -70))[0], *P((40, 10))[0]], outline=O, width=8)
    d.line(P((520, 170), (900, 170)), fill=O, width=int(12 * k)); d.line(P((560, 120), (560, 170)), fill=O, width=8)
    d.line(P((860, 120), (860, 170)), fill=O, width=8)
    return im


def scene_heli():
    im = sky((60, 70, 110), (230, 170, 140))
    mountains(im, 1400, dusk=True)
    crashed(im, 760, 1750, 0.7, 3)
    put(im, heli(760), 760, 820, -4)
    airman(im, 380, 1820, 0.5)
    return im


def scene_medal():
    im = grad([(0, (14, 22, 40)), (1, (34, 50, 84))])
    im = glow(im, 720, 1300, 1100, (120, 150, 210), 0.5)
    def medal(d):
        d.polygon([(560, 300), (880, 300), (820, 820), (620, 820)], fill=(110, 170, 230, 255), outline=(20, 30, 50, 255), width=10)
        for kk in range(13):
            x, y = 630 + (kk % 5) * 45, 420 + (kk // 5) * 110
            d.polygon([(x, y - 20), (x + 8, y - 6), (x + 22, y - 6), (x + 10, y + 4), (x + 14, y + 20), (x, y + 10),
                       (x - 14, y + 20), (x - 10, y + 4), (x - 22, y - 6), (x - 8, y - 6)], fill=(255, 255, 255, 255))
        d.line([(720, 820), (720, 980)], fill=(200, 170, 60, 255), width=30)
        cx, cy, R, r = 720, 1380, 420, 180
        pts = []
        for i in range(10):
            a = -math.pi / 2 + i * math.pi / 5; rr = R if i % 2 == 0 else r
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        d.polygon(pts, fill=(226, 190, 80, 255), outline=(110, 80, 20, 255), width=14)
        d.ellipse((cx - 110, cy - 110, cx + 110, cy + 110), fill=(240, 210, 110, 255), outline=(110, 80, 20, 255), width=10)
    layer(im, medal)
    im = glow(im, 720, 1380, 500, (255, 230, 150), 0.35)
    return im


SC = ['crash', 'run', 'hit', 'snow', 'heli', 'medal']


def paint(work):
    out = Path(work)
    for n, f in zip(SC, (scene_crash, scene_run, scene_hit, scene_snow, scene_heli, scene_medal)):
        f().convert('RGB').save(out / (n + '.png'))


YEL = dict(font='AlfaSlabOne-400', paper=(255, 214, 40), ink=(20, 20, 20), tape=False)
EPISODE = dict(
    chapter='The Wingman Who Crashed On Purpose',
    title="His Wingman Was Trapped. He Crash-Landed On Purpose. #shorts",
    description=("On 4 December 1950, near the Chosin Reservoir in Korea, US Navy Ensign Jesse L. Brown was hit by ground "
                 "fire and crash-landed his F4U Corsair on a snow-covered mountainside behind enemy lines. He was trapped "
                 "in the cockpit and the engine was burning. His squadron mate, Lt. (j.g.) Thomas Hudner, deliberately "
                 "crash-landed his own plane wheels-up nearby, packed snow around the fire with his bare hands and radioed "
                 "for an axe and a fire extinguisher. A rescue helicopter arrived, but Brown could not be freed and died "
                 "there. Hudner received the Medal of Honor from President Truman on 13 April 1951.\n"
                 "Sources: Naval History and Heritage Command, 'Thomas Hudner'; PBS 'American Valor – Thomas Hudner'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['thomas hudner', 'jesse brown', 'korean war', 'medal of honor', 'corsair', 'navy pilot', 'true story',
          'wingman', 'history', 'shorts'],
    voice='am_michael',
    punch=0.08,
    lines=["His friend was trapped. So he crashed on purpose.",
           "Then he ran to the smoking plane.",
           "Korea, nineteen fifty. Jesse Brown's fighter was hit, and came down on a frozen mountain behind enemy lines.",
           "Thomas Hudner packed snow around the fire with his bare hands.",
           "A helicopter brought an axe. But Brown was trapped in the wreck, and he died there.",
           "Hudner had risked everything for his friend. He received the Medal of Honor."],
    display=[(2, 'nineteen', '1950'), (2, 'fifty', '')],
    gaps=[0.15, 0.3, 0.4, 0.4, 0.45, 0.5],
    tail=1.2,
    plates=[dict(stages=[n + '.png' for n in SC], show=[(0, 0), ('L1', 1), ('L2', 2), ('L3', 3), ('L4', 4), ('L5', 5)])],
    camera=[(0, 720, 1380, 2420), ('L0.end', 740, 1420, 2200),
            ('L1', 720, 1350, 2350), ('L1.end', 690, 1420, 2000),
            ('L2', 720, 1300, 2400), ('L2.end', 760, 1200, 2050),
            ('L3', 720, 1350, 2350), ('L3.end', 720, 1450, 2000),
            ('L4', 720, 1300, 2400), ('L4.end', 760, 1250, 2100),
            ('L5', 720, 1280, 2400), ('END', 720, 1350, 2100)],
    cards=[dict(at=0, until='L1', text='ON PURPOSE', size=120, x=540, y=330, rot=-3, **YEL)],
    caption=dict(y=0.88),
    stamps=[dict(at='L5:medal', text='MEDAL OF HONOR', size=96, color=(170, 30, 24), x=540, y=330, rot=-5)],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Esus', 'Dm9'], dict(bright=(0.4, 0.5), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.4, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L1', 'whoosh', dict(level=0.6))]),
)
