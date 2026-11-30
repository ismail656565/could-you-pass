"""HiddenFrontlines #010 — Format A deception: the sack paratroopers of D-Day (painted night sky + woods, numpy + Pillow).
Facts (Wikipedia 'Operation Titanic'; The War Zone 'Explosive-filled dummies and other ruses helped clear the way for
real paratroopers on D-Day'; Atlas Obscura 'Object of Intrigue: The Dummy Paratroopers of WWII'): Operation Titanic,
night of 5–6 June 1944, part of the Operation Bodyguard deception; roughly 400–450 dummy paratroopers ("Ruperts")
made of hessian/burlap sacks, just under three feet tall, dropped by the RAF with strips of firecrackers and 'pintail'
devices simulating rifle fire; small SAS teams landed with them and played recordings of men shouting and weapons
fire; a Kampfgruppe of the 915th Grenadier Regiment (352nd Infantry Division reserve) was diverted away from the
Omaha and Gold beaches. Eight SAS men did not return. Generic silhouettes, no insignia, no gore."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
SACK, SACK_D, NIGHT = (176, 140, 92), (120, 92, 58), (14, 20, 40)


def sky():
    y = np.linspace(0, 1, H)[:, None]
    top, low = np.array([8, 12, 30]), np.array([30, 44, 74])
    a = top + (low - top) * np.clip(y / 0.8, 0, 1)
    im = Image.fromarray(np.repeat(a[:, None, :], W, axis=1).astype(np.uint8)).convert('RGBA')
    rng = np.random.default_rng(3); d = ImageDraw.Draw(im)
    for _ in range(160):
        x, yy, r = rng.uniform(0, W), rng.uniform(0, 1800), rng.uniform(1, 3)
        d.ellipse((x - r, yy - r, x + r, yy + r), fill=(230, 230, 210, 200))
    return im


def moon(im, x, y, r):
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((x - r * 1.3, y - r * 1.3, x + r * 1.3, y + r * 1.3), fill=(255, 240, 190, 90))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(60)))
    d = ImageDraw.Draw(im); d.ellipse((x - r, y - r, x + r, y + r), fill=(246, 236, 196))
    for cx, cy, cr in ((-120, -80, 60), (90, 60, 80), (-40, 160, 40), (150, -150, 35)):
        d.ellipse((x + cx - cr, y + cy - cr, x + cx + cr, y + cy + cr), fill=(228, 216, 176))


def dummy(d, x, y, s, col=SACK, dark=SACK_D, chute=(70, 74, 82), lines=(40, 40, 46)):
    """a sack dummy under a canopy; (x, y) = centre of the sack body"""
    cy = y - 470 * s
    d.chord((x - 330 * s, cy - 190 * s, x + 330 * s, cy + 190 * s), 180, 360, fill=chute)
    for k in range(-3, 4):
        d.line([(x + k * 95 * s, cy), (x + k * 8 * s, y - 150 * s)], fill=lines, width=max(2, int(5 * s)))
    for k in range(-2, 3):
        d.arc((x + k * 130 * s - 65 * s, cy - 40 * s, x + k * 130 * s + 65 * s, cy + 40 * s), 0, 180, fill=dark, width=max(2, int(5 * s)))
    d.ellipse((x - 55 * s, y - 210 * s, x + 55 * s, y - 100 * s), fill=col)                  # sack head
    d.rounded_rectangle((x - 85 * s, y - 115 * s, x + 85 * s, y + 140 * s), int(40 * s), fill=col)   # body
    for k in (-1, 1):
        d.rounded_rectangle((x + k * 70 * s - 28 * s, y - 100 * s, x + k * 70 * s + 28 * s, y + 90 * s), int(14 * s), fill=dark)
        d.rounded_rectangle((x + k * 40 * s - 30 * s, y + 120 * s, x + k * 40 * s + 30 * s, y + 300 * s), int(14 * s), fill=col)
    d.line([(x - 80 * s, y), (x + 80 * s, y + 10 * s)], fill=dark, width=max(2, int(8 * s)))  # sack seam / strap
    d.line([(x - 80 * s, y - 60 * s), (x + 80 * s, y - 50 * s)], fill=dark, width=max(2, int(6 * s)))


def flash(d, x, y, r):
    pts = []
    for k in range(16):
        a = np.pi * k / 8; rr = r if k % 2 == 0 else r * 0.4
        pts.append((x + rr * np.cos(a), y + rr * np.sin(a)))
    d.polygon(pts, fill=(255, 220, 120))


def ground(d, top=2150):
    d.polygon([(0, top), (300, top - 40), (700, top + 10), (1100, top - 50), (1440, top), (1440, H), (0, H)], fill=(8, 12, 14))
    rng = np.random.default_rng(5)
    for x in range(-30, 1500, 70):                                                        # hedgerow bumps
        r = rng.uniform(40, 80); d.ellipse((x - r, top - r * 0.8, x + r, top + r * 0.6), fill=(8, 12, 14))


def soldier(d, x, foot, h, col=(10, 12, 14)):
    u = h / 100
    d.ellipse((x - 9 * u, foot - 100 * u, x + 9 * u, foot - 84 * u), fill=col)              # helmet/head
    d.rounded_rectangle((x - 11 * u, foot - 86 * u, x + 11 * u, foot - 40 * u), int(5 * u), fill=col)
    d.line([(x - 5 * u, foot - 42 * u), (x - 8 * u, foot)], fill=col, width=int(8 * u))
    d.line([(x + 5 * u, foot - 42 * u), (x + 9 * u, foot)], fill=col, width=int(8 * u))


def paint(work):
    out = Path(work); (out / 'sky').mkdir(parents=True, exist_ok=True); (out / 'woods').mkdir(exist_ok=True)
    rng = np.random.default_rng(11)
    a = sky(); moon(a, 720, 1050, 420); d = ImageDraw.Draw(a)
    for x, y, s in ((230, 1650, 0.28), (1180, 1500, 0.3), (380, 450, 0.2), (1180, 380, 0.22)):
        dummy(d, x, y, s, (60, 54, 46), (40, 36, 30), (38, 42, 52), (30, 30, 36))
    dummy(d, 720, 1130, 1.0)
    ground(d)
    a.convert('RGB').save(out / 'sky' / '00_one.png')
    for _ in range(14):                                                                   # the whole drop
        x, y = rng.uniform(80, 1360), rng.uniform(300, 1950)
        if abs(x - 720) < 420 and 500 < y < 1500: continue
        dummy(d, x, y, rng.uniform(0.12, 0.2), (60, 54, 46), (40, 36, 30), (38, 42, 52), (30, 30, 36))
    for x in (180, 520, 900, 1260):
        flash(d, x, 2160 + rng.uniform(-20, 40), 70)
    a.convert('RGB').save(out / 'sky' / '01_many.png')

    b = sky(); moon(b, 1150, 420, 200); d = ImageDraw.Draw(b)
    for x in (80, 320, 1100, 1360):                                                       # tree trunks + crowns
        d.rectangle((x - 40, 900, x + 40, 2300), fill=(16, 18, 20))
        d.ellipse((x - 260, 500, x + 260, 1150), fill=(14, 22, 20))
    d.rectangle((0, 2050, W, H), fill=(10, 14, 14))
    d.line([(700, 1000), (900, 940)], fill=(16, 18, 20), width=36)                         # branch
    dummy(d, 820, 1450, 0.6, chute=(90, 92, 98))                                          # dummy caught in a tree
    sp = (560, 1930)                                                                      # loudspeaker on the ground
    d.rounded_rectangle((sp[0] - 120, sp[1] - 70, sp[0] + 40, sp[1] + 110), 16, fill=(60, 64, 60))
    d.polygon([(sp[0] + 40, sp[1] - 40), (sp[0] + 160, sp[1] - 120), (sp[0] + 160, sp[1] + 160), (sp[0] + 40, sp[1] + 80)], fill=(84, 88, 82))
    for k in range(3):
        r = 220 + k * 120
        d.arc((sp[0] + 160 - r, sp[1] + 20 - r, sp[0] + 160 + r, sp[1] + 20 + r), -40, 40, fill=(255, 220, 120), width=12)
    flash(d, 360, 1700, 60); flash(d, 1180, 1820, 50)
    b.convert('RGB').save(out / 'woods' / '00_noise.png')
    beams = Image.new('RGBA', (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(beams)
    for x0, y0, x1, y1 in ((120, 2080, 760, 1300), (1380, 2100, 900, 1350), (300, 2120, 620, 1800)):
        bd.polygon([(x0, y0), (x1 - 90, y1), (x1 + 90, y1 + 40)], fill=(255, 245, 200, 70))
    b.alpha_composite(beams.filter(ImageFilter.GaussianBlur(10))); d = ImageDraw.Draw(b)
    for x, h in ((230, 400), (380, 360), (1180, 410), (1310, 370)):
        soldier(d, x, 2200, h, (46, 52, 50))
    b.convert('RGB').save(out / 'woods' / '01_hunt.png')


PH = 2560
EPISODE = dict(
    chapter='The Sack Paratroopers',
    title="On D-Day, Britain Dropped Fake Soldiers From the Sky. #shorts",
    description=("On the night of 5–6 June 1944, as part of the D-Day deception plan, the RAF dropped roughly 400 to "
                 "450 dummy paratroopers over Normandy – Operation Titanic. The dummies, nicknamed 'Ruperts', were made "
                 "of hessian sacks and stood just under three feet tall. Firecrackers and 'pintail' devices dropped with "
                 "them imitated rifle fire, and a few small SAS teams landed alongside, playing recordings of men "
                 "shouting and weapons firing. German troops – among them a battle group of the 915th Grenadier "
                 "Regiment – went hunting in the woods, away from the Omaha and Gold beaches. Eight of the SAS men did "
                 "not return.\n"
                 "Sources: Wikipedia 'Operation Titanic'; The War Zone (twz.com); Atlas Obscura.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['operation titanic', 'd-day', 'paradummies', 'dummy paratroopers', 'ww2 deception', 'ww2 stories',
          'military history', 'normandy 1944', 'sas'],
    voice='am_michael',
    lines=["These paratroopers were made of sacks.",
           "They fell with firecrackers that sounded like rifle fire.",
           "Hundreds of them dropped through the night. Each one just under three feet tall.",
           "A few real soldiers landed with them, blasting recordings of shouting and gunfire.",
           "Enemy troops rushed into the woods to hunt them. Away from the beaches.",
           "It was the night of D-Day. The fake army cleared the way for the real one."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.4, 0.45],
    display=[(2, 'three', '3'), (2, 'feet', 'feet')],
    plates=[dict(stages=['sky/00_one.png', 'sky/01_many.png'], show=[(0, 0), ('L1:firecrackers', 1)]),
            dict(stages=['woods/00_noise.png', 'woods/01_hunt.png'], show=[(0, 0), ('L4', 1)])],
    camera=[(0, 720, 1000, 1900), ('L1', 720, 1050, 2100), ('L2', 720, 1300, 2560), ('L2.end', 720, 1300, 2560),
            ('L3', 720, PH + 1500, 2200), ('L4', 720, PH + 1420, 2400), ('L5', 720, 1300, 2560), ('END', 720, 1250, 2400)],
    cards=[dict(at=0, until='L1-0.2', text='MADE OF SACKS', font='AlfaSlabOne-400', size=92, paper=(250, 248, 240),
                ink=(20, 20, 20), tape=False, x=540, y=1560, rot=-2)],
    caption=dict(y=0.88),
    stamps=[dict(at='L4:away', text='IT WORKED', size=110, color=(190, 40, 30), x=540, y=330, rot=-7, until='L5')],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.2, 0.35), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Esus', 'Dm9'], dict(bright=(0.35, 0.5), pulse=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.45, 0.3), gain=(1, 0.0)))]),
)
