"""HiddenFrontlines #031 — B CHOICE: Staff Sgt. Henry "Red" Erwin, B-29 radio operator, 12 April 1945, Koriyama, Japan.
A faulty phosphorus signal bomb went off in its chute and blew back into the plane; the smoke hid the instruments, the
bomber dived. Blinded, he picked the burning canister up, felt his way forward and threw it out of the cockpit window.
The smoke cleared, the pilot pulled up at 300 feet. Erwin survived against all expectations; Medal of Honor in days.
Respectful: figure from behind, no portrait, no injury details, no gore.
Plates (stages): fuselage tunnel with the blazing canister (frame 0), two hands around the canister, the B-29 diving
through its own smoke, the figure carrying the light forward, the cockpit window with the canister flying out, the B-29
climbing over the sea at sunrise.
Facts: af.mil Medal of Honor citation (chute, smoke, navigator's table, window, 300 feet, "saved the lives of his
comrades"); National Museum of the USAF fact sheet (blinded, picked up the flaming bomb, felt his way, window, dive);
Air & Space Forces Magazine 'Red Erwin's Personal Purgatory' ("in his bare hands", 300 feet, medal approved in hours,
presented on Guam); Tinker AFB history (medal pinned on 19 April 1945, survived, died 2002)."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
JACK, JACK_L = (92, 58, 36), (222, 168, 110)
RNG = np.random.default_rng(31)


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


def canister(L, R):
    """a blazing signal canister, horizontal, on its own transparent layer (length L, radius R)"""
    S = L + 700
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); c = S // 2
    g = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for k in range(26):                                                             # tongues of white fire
        t = RNG.uniform(-0.5, 0.55); x = c + t * L; h = R * RNG.uniform(1.2, 2.7)
        d.polygon([(x - R * 0.55, c), (x + R * 0.55, c), (x + RNG.uniform(-60, 60), c - h)], fill=(255, 196, 70, 230))
        d.polygon([(x - R * 0.35, c), (x + R * 0.35, c), (x + RNG.uniform(-40, 40), c - h * 0.72)], fill=(255, 250, 220, 255))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(9)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((c - L / 2, c - R, c + L / 2, c + R), R * 0.35, fill=(250, 240, 205, 255), outline=(120, 70, 20, 255), width=12)
    d.rounded_rectangle((c - L / 2 + 18, c + R * 0.35, c + L / 2 - 18, c + R - 14), R * 0.2, fill=(232, 170, 80, 255))
    for t in (-0.34, 0.34):
        d.rectangle((c + t * L - 16, c - R, c + t * L + 16, c + R), fill=(150, 84, 30, 255))
    d.ellipse((c + L / 2 - 40, c - R, c + L / 2 + 50, c + R), fill=(255, 255, 245, 255), outline=(120, 70, 20, 255), width=12)
    return im


def put(im, lay, x, y, rot=0, s=1.0):
    if s != 1: lay = lay.resize((int(lay.width * s), int(lay.height * s)), Image.LANCZOS)
    lay = lay.rotate(rot, expand=True, resample=Image.BICUBIC)
    full = Image.new('RGBA', (W, H), (0, 0, 0, 0)); full.paste(lay, (int(x - lay.width / 2), int(y - lay.height / 2)))
    im.alpha_composite(full)


def sparks(im, x, y, n, spread):
    def f(d):
        for _ in range(n):
            a, r = RNG.uniform(0, 2 * math.pi), spread * RNG.uniform(0.35, 1)
            x1, y1 = x + r * math.cos(a), y + r * math.sin(a); l = RNG.uniform(14, 50)
            d.line([(x1, y1), (x1 + l * math.cos(a), y1 + l * math.sin(a))], fill=(255, 236, 160, 255), width=int(RNG.integers(5, 11)))
    layer(im, f)


def tunnel(cx=720, cy=1050):
    """the round fuselage seen along its length: ribs getting smaller toward the bright cockpit window"""
    im = Image.new('RGBA', (W, H), (52, 62, 58, 255)); d = ImageDraw.Draw(im)
    n = 11
    for k in range(n):
        s = 0.84 ** k; rx, ry = 1050 * s, 1500 * s
        yy = cy + 330 * s
        c = 1 - 0.05 * k
        d.ellipse((cx - rx, yy - ry, cx + rx, yy + ry), fill=(int(96 * c), int(116 * c), int(102 * c), 255), outline=(38, 46, 42, 255), width=max(8, int(46 * s)))
        for a in (-150, -120, -90, -60, -30):                                       # rivet rows / pipes
            x, y = cx + rx * 0.93 * math.cos(math.radians(a)), yy + ry * 0.93 * math.sin(math.radians(a))
            d.ellipse((x - 13 * s, y - 13 * s, x + 13 * s, y + 13 * s), fill=(180, 190, 176, 255))
    s = 0.84 ** (n - 1); rx, ry = 1050 * s, 1500 * s
    d.ellipse((cx - rx * 0.8, cy + 330 * s - ry * 0.72, cx + rx * 0.8, cy + 330 * s + ry * 0.5), fill=(214, 232, 236, 255))
    for a in range(-2, 3): d.line([(cx + a * 50, cy - 200), (cx + a * 50, cy + 200)], fill=(60, 70, 66, 255), width=12)
    d.polygon([(cx - 90, cy + 330 * s + 90), (cx + 90, cy + 330 * s + 90), (W + 100, H), (-100, H)], fill=(66, 72, 64, 255))
    for k in range(9):
        t = (k / 9) ** 1.8; y = cy + 170 + (H - cy - 170) * t; w = 90 + (W * 0.55 - 0) * t
        d.line([(cx - w, y), (cx + w, y)], fill=(44, 50, 44, 255), width=int(6 + 16 * t))
    return im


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


def scene_burning():
    im = tunnel()
    smoke(im, [(200, 700, 380), (1250, 800, 380), (700, 560, 340), (150, 1500, 260), (1330, 1500, 300)], a=130, blur=60)
    im = glow(im, 960, 1860, 1250, (255, 214, 130), 0.75)
    airman(im, 440, 1080, 1.0)
    put(im, canister(720, 165), 930, 1960, 14)
    im = glow(im, 960, 1900, 420, (255, 240, 190), 0.5)
    sparks(im, 960, 1880, 60, 620)
    return im


def scene_hands():
    im = grad([(0, (70, 30, 14)), (0.5, (190, 92, 26)), (1, (60, 26, 14))])
    im = glow(im, 720, 1300, 1500, (255, 200, 90), 0.85)
    put(im, canister(1000, 270), 700, 1330, 0)
    def hand(d, sx):
        O, SK, SKD = (70, 34, 18, 255), (240, 186, 142, 255), (206, 140, 96, 255)
        bx = 720 + sx * 300
        d.line([(bx + sx * 90, 1560), (720 + sx * 640, 2250)], fill=O, width=330)                 # sleeve
        d.line([(bx + sx * 90, 1560), (720 + sx * 640, 2250)], fill=JACK + (255,), width=300)
        d.line([(bx + sx * 125, 1640), (bx + sx * 165, 1730)], fill=(236, 220, 186, 255), width=330)
        d.rounded_rectangle((bx - 200, 1430, bx + 200, 1700), 110, fill=SK, outline=O, width=12)
        for k in range(4):                                                                       # fingers over the top
            fx = bx - 150 + k * 100
            d.rounded_rectangle((fx - 48, 1130 + abs(k - 1.5) * 26, fx + 48, 1560), 46, fill=SK, outline=O, width=11)
            d.rounded_rectangle((fx - 26, 1150 + abs(k - 1.5) * 26, fx + 26, 1210 + abs(k - 1.5) * 26), 20, fill=(255, 226, 196, 255))
            d.line([(fx - 28, 1370), (fx + 28, 1370)], fill=SKD, width=9)
        d.rectangle((bx - 130, 1500, bx + 130, 1580), fill=SK)
    layer(im, lambda d: (hand(d, -1), hand(d, 1)))
    im = glow(im, 720, 1180, 520, (255, 236, 180), 0.4)
    sparks(im, 720, 1050, 60, 760)
    smoke(im, [(200, 520, 330), (1240, 560, 330), (720, 380, 300)], a=150, blur=70)
    return im


def b29(L=1500):
    """silver four-engined bomber, side view, nose to the right"""
    im = Image.new('RGBA', (L + 200, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    k = L / 1500; O = (36, 42, 50, 255); SI, SD, SL = (190, 200, 208, 255), (128, 140, 152, 255), (232, 238, 242, 255)
    P = lambda *p: [(100 + a * k, 450 + b * k) for a, b in p]
    d.polygon(P((60, -20), (40, -330), (120, -360), (210, -320), (330, -70)), fill=SI, outline=O, width=10)      # fin
    d.polygon(P((40, -330), (90, -350), (120, -40), (60, -20)), fill=SD)
    d.polygon(P((0, -30), (330, -90), (900, -105), (1330, -100), (1450, -50), (1480, 10), (1440, 70), (1330, 105), (800, 100), (350, 60), (0, 10)),
              fill=SI, outline=O, width=10)
    d.polygon(P((10, 5), (350, 30), (800, 62), (1400, 62), (1440, 70), (1330, 100), (800, 95), (350, 56)), fill=SD)
    d.line(P((340, -78), (900, -92), (1300, -88)), fill=SL, width=int(14 * k))
    d.pieslice([*P((1230, -98))[0], *P((1480, 98))[0]], -90, 60, fill=(120, 170, 196, 255), outline=O, width=9)   # glass nose
    for a in (-60, -20, 20): d.line([*P((1350, 0)), (100 + (1350 + 122 * math.cos(math.radians(a))) * k, 450 + 96 * math.sin(math.radians(a)) * k)], fill=O, width=7)
    d.polygon(P((40, -5), (300, -20), (230, 60), (20, 45)), fill=SL, outline=O, width=8)                          # tailplane
    d.polygon(P((650, 0), (1010, -10), (900, 250), (720, 270)), fill=SL, outline=O, width=10)                     # near wing
    for ex, ey in ((760, 75), (735, 195)):
        d.rounded_rectangle([*P((ex, ey - 42))[0], *P((ex + 330, ey + 48))[0]], 40, fill=SD, outline=O, width=9)
        d.ellipse([*P((ex + 312, ey - 150))[0], *P((ex + 348, ey + 156))[0]], fill=(240, 244, 248, 130), outline=(60, 66, 74, 200), width=5)
    for wx in range(480, 1180, 130): d.ellipse([*P((wx, -52))[0], *P((wx + 34, -18))[0]], fill=(60, 80, 96, 255))
    return im


def sea(im, y0, col, hi):
    def f(d):
        d.rectangle((0, y0, W, H), fill=col)
        for k in range(46):
            t = k / 46; y = y0 + 12 + (H - y0) * t ** 1.4; x = RNG.uniform(0, W); w = 60 + 260 * t
            d.line([(x - w, y), (x, y - 8 - 10 * t), (x + w, y)], fill=hi, width=int(5 + 12 * t), joint='curve')
    layer(im, f)


def scene_dive():
    im = grad([(0, (120, 160, 190)), (0.7, (206, 218, 214)), (1, (150, 170, 176))])
    sea(im, 1980, (38, 82, 104, 255), (150, 190, 200, 255))
    pts = [(60 + 78 * k, 230 + 88 * k, 150 - 5 * k) for k in range(10)]
    smoke(im, pts, (250, 250, 246), 220, 26); smoke(im, [(x - 60, y - 90, r * 0.8) for x, y, r in pts], (190, 194, 196), 170, 24)
    put(im, b29(1420), 760, 1200, -42)
    smoke(im, [(560, 860, 120), (700, 960, 90)], (255, 255, 250), 200, 26)
    return im


def scene_carry():
    im = tunnel()
    smoke(im, [(150, 800, 420), (1300, 800, 420), (700, 500, 420), (300, 1900, 320), (1200, 1950, 320)], a=170, blur=70)
    im = glow(im, 1010, 1330, 1000, (255, 214, 130), 0.8)
    airman(im, 640, 900, 1.12, reach=1)
    put(im, canister(420, 105), 1080, 1330, 24)
    im = glow(im, 1080, 1290, 300, (255, 240, 190), 0.6)
    sparks(im, 1080, 1290, 50, 480)
    smoke(im, [(200, 2300, 380), (1200, 2350, 380)], a=150, blur=70)
    return im


def scene_window():
    im = grad([(0, (92, 160, 206)), (0.6, (196, 226, 236)), (1, (240, 232, 206))])
    smoke(im, [(1050, 500, 170), (300, 1500, 220), (1150, 1500, 160)], (255, 255, 255), 230, 40)
    trail = [(700 - 6 * k, 1900 - 78 * k, 120 - 6 * k) for k in range(12)]
    smoke(im, trail, (255, 255, 250), 230, 26)
    put(im, canister(420, 105), 640, 1000, 38)
    im = glow(im, 640, 980, 480, (255, 236, 170), 0.6)
    sparks(im, 640, 980, 40, 460)
    def frame(d):
        F, O = (58, 70, 64, 255), (26, 32, 30, 255)
        for w, c in ((150, O), (118, F)):
            d.line([(0, 420), (W, 420)], fill=c, width=w); d.line([(0, 1880), (W, 1880)], fill=c, width=w)
            d.line([(130, 0), (130, H)], fill=c, width=w); d.line([(1310, 0), (1310, H)], fill=c, width=w)
        d.rectangle((0, 1930, W, H), fill=F); d.rectangle((0, 0, W, 370), fill=F)
        for x in range(130, 1400, 118):
            for y in (420, 1880): d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=(170, 182, 172, 255))
        for k, x in enumerate((330, 720, 1110)):                                      # instruments
            d.ellipse((x - 150, 2060, x + 150, 2360), fill=(20, 24, 24, 255), outline=(170, 182, 172, 255), width=16)
            a = (2.4, 0.4, 4.0)[k]
            d.line([(x, 2210), (x + 105 * math.cos(a), 2210 + 105 * math.sin(a))], fill=(255, 240, 200, 255), width=13)
    layer(im, frame)
    def arms(d):                                                                       # two arms, just let go
        for sx in (-1, 1):
            p = [(720 + sx * 430, H), (720 + sx * 300, 2050), (720 + sx * 190, 1720)]
            d.line(p, fill=(34, 22, 16, 255), width=220, joint='curve'); d.line(p, fill=JACK + (255,), width=194, joint='curve')
            hx, hy = p[-1]
            for a in (-0.9, -0.45, 0, 0.45):
                q = [(hx, hy), (hx + 135 * math.sin(a * 1.0), hy - 135 * math.cos(a))]
                d.line(q, fill=(70, 34, 18, 255), width=60); d.line(q, fill=(240, 186, 142, 255), width=42)
                d.ellipse((q[1][0] - 21, q[1][1] - 21, q[1][0] + 21, q[1][1] + 21), fill=(240, 186, 142, 255))
            d.ellipse((hx - 88, hy - 78, hx + 88, hy + 90), fill=(240, 186, 142, 255), outline=(70, 34, 18, 255), width=9)
    layer(im, arms)
    return im


def scene_climb():
    im = grad([(0, (58, 92, 150)), (0.45, (246, 178, 110)), (0.62, (255, 222, 150)), (1, (255, 222, 150))])
    im = glow(im, 1000, 1560, 900, (255, 220, 140), 0.7)
    layer(im, lambda d: d.ellipse((850, 1410, 1150, 1710), fill=(255, 246, 210, 255)))
    sea(im, 1640, (44, 88, 116, 255), (246, 204, 150, 255))
    put(im, b29(1330), 720, 1130, 14)
    return im


SC = ['burn', 'hands', 'dive', 'carry', 'window', 'climb']


def paint(work):
    out = Path(work)
    for n, f in zip(SC, (scene_burning, scene_hands, scene_dive, scene_carry, scene_window, scene_climb)):
        f().convert('RGB').save(out / (n + '.png'))


YEL = dict(font='AlfaSlabOne-400', paper=(255, 214, 40), ink=(20, 20, 20), tape=False)
EPISODE = dict(
    chapter='The Burning Bomb',
    title="He Picked Up a Burning Bomb With His Bare Hands. #shorts",
    description=("On 12 April 1945, Staff Sergeant Henry \"Red\" Erwin was the radio operator of a B-29 bomber over "
                 "Koriyama, Japan. A faulty phosphorus signal bomb went off in its launch chute and blew back into the "
                 "plane. Smoke filled the aircraft, the pilot could not see and the bomber went into a dive. Blinded, "
                 "Erwin picked up the burning bomb, felt his way forward past the navigator's table and threw it out of "
                 "the cockpit window. When the smoke cleared, the pilot pulled out of the dive at 300 feet. Erwin "
                 "survived against the medics' expectations and received the Medal of Honor within days. He died in 2002.\n"
                 "Sources: US Air Force, Medal of Honor citation (af.mil); National Museum of the US Air Force; Air & "
                 "Space Forces Magazine, 'Red Erwin's Personal Purgatory'; Tinker Air Force Base history office.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['red erwin', 'henry erwin', 'b-29', 'medal of honor', 'ww2 history', 'world war 2', 'true story',
          'bomber crew', 'history', 'shorts'],
    voice='am_michael',
    punch=0.08,
    lines=["The bomb was burning. Inside the plane.",
           "He picked it up. With his bare hands.",
           "Smoke hid everything. The pilot couldn't see, and the bomber was diving.",
           "Blinded, he felt his way forward, to the cockpit.",
           "And he threw it out of the window.",
           "The smoke cleared. The pilot pulled up, at just three hundred feet.",
           "Red Erwin had saved his crew. He survived, and within days he received the Medal of Honor."],
    display=[(5, 'three', '300'), (5, 'hundred', '')],
    gaps=[0.15, 0.3, 0.35, 0.4, 0.3, 0.45, 0.45],
    tail=1.0,
    plates=[dict(stages=[n + '.png' for n in SC], show=[(0, 0), ('L1', 1), ('L2', 2), ('L3', 3), ('L4', 4), ('L5', 5), ('L6.end+0.4', 0)])],
    camera=[(0, 720, 1340, 2420), ('L0.end', 725, 1420, 2250),
            ('L1', 720, 1330, 2300), ('L1.end', 720, 1330, 1900),
            ('L2', 720, 1250, 2350), ('L2.end', 780, 1350, 2000),
            ('L3', 720, 1300, 2400), ('L3.end', 780, 1300, 1900),
            ('L4', 720, 1350, 2300), ('L4.end', 720, 1250, 2350),
            ('L5', 720, 1280, 2350), ('L5.end', 720, 1200, 2200),
            ('L6', 720, 1220, 2300), ('L6.end+0.35', 720, 1250, 2400), ('L6.end+0.4', 720, 1340, 2420), ('END', 720, 1340, 2420)],
    cards=[dict(at=0, until='L1.end', text='BARE HANDS', size=120, x=540, y=330, rot=-3, **YEL),
           dict(at='L5:three', until='L6-0.1', text='300 FEET', size=110, x=540, y=330, rot=2, **YEL)],
    caption=dict(y=0.88),
    stamps=[dict(at='L6:crew', until='L6.end+0.4', text='CREW SAVED', size=108, color=(170, 30, 24), x=540, y=350, rot=-5)],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True, ticks=True)),
                         ('L2', 'L5', ['Esus', 'Dm9'], dict(bright=(0.4, 0.55), pulse=True, ticks=True)),
                         ('L5', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L4:threw', 'whoosh', dict(level=0.8)), ('L5', 'whoosh', dict(level=0.4))]),
)
