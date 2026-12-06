"""HiddenFrontlines #015 — PATH experiment: the wrong turn in Sarajevo (painted street map seen from above + an open car
sprite driving the route, numpy + Pillow). Facts (History.com 'How a Wrong Turn Started World War I'; NPR 2014 'A Century
Ago In Sarajevo: A Plot, A Farce And A Fateful Shot'; Open University 'The assassination of Franz Ferdinand'):
28 June 1914, Sarajevo; that morning a bomb thrown at the archduke's car on the Appel Quay missed it and hit the following
car; afterwards officials changed the route to leave along the Appel Quay for safety, but the drivers were not told;
the lead car and then the archduke's car turned into Franz Joseph Street; General Potiorek shouted that it was the wrong
way, the car slowed to a stop right in front of Gavrilo Princip, who fired two shots, killing Franz Ferdinand and Sophie;
on 28 July 1914 Austria-Hungary declared war on Serbia. No likenesses, the shooting itself is NOT depicted."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1440, 2560
FD = Path(__file__).resolve().parents[4] / 'fonts'
PAPER, INK, RED = (232, 220, 192), (40, 52, 70), (176, 34, 28)


def F(name, px):
    return ImageFont.truetype(str(FD / name), px)


def grain(im, seed, amt=10):
    rng = np.random.default_rng(seed)
    a = np.asarray(im.convert('RGB')).astype(np.float32)
    a += rng.normal(0, amt, a.shape[:2])[..., None]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


# world coords of the route on the map plate (camera shows the full plate -> screen = world * 0.75)
QUAY_Y = 1700            # Appel Quay runs left-right above the river
TURN_X = 900             # Franz Joseph Street goes up from here
STOP = (TURN_X, 1330)    # where the car stopped


def map_plate():
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    rng = np.random.default_rng(15)
    for x in range(0, W, 60): d.line([(x, 0), (x, H)], fill=(218, 205, 176), width=2)      # blueprint grid
    for y in range(0, H, 60): d.line([(0, y), (W, y)], fill=(218, 205, 176), width=2)
    # blocks of houses
    for bx in range(-40, W, 260):
        for by in range(380, 1560, 250):
            if abs(bx + 110 - TURN_X) < 170: continue
            d.rectangle((bx + 30, by + 30, bx + 210, by + 200), fill=(198, 180, 146), outline=INK, width=4)
    # river below the quay
    d.rectangle((0, QUAY_Y + 120, W, QUAY_Y + 420), fill=(120, 150, 170))
    for k in range(16):
        x = rng.uniform(0, W); y = rng.uniform(QUAY_Y + 150, QUAY_Y + 390)
        d.arc((x - 60, y - 14, x + 60, y + 14), 200, 340, fill=(200, 220, 230), width=4)
    # bridge
    d.rectangle((TURN_X - 300, QUAY_Y + 100, TURN_X - 180, QUAY_Y + 440), fill=(170, 150, 120), outline=INK, width=5)
    # the quay (main road) and the side street
    d.rectangle((0, QUAY_Y - 70, W, QUAY_Y + 70), fill=(250, 244, 228), outline=INK, width=5)
    d.rectangle((TURN_X - 70, 300, TURN_X + 70, QUAY_Y - 70), fill=(250, 244, 228), outline=INK, width=5)
    d.line([(TURN_X - 66, QUAY_Y - 70), (TURN_X + 66, QUAY_Y - 70)], fill=(250, 244, 228), width=8)
    # planned route (dashed, safe) vs. the wrong turn (red)
    for x in range(40, W - 40, 70): d.line([(x, QUAY_Y), (x + 36, QUAY_Y)], fill=(60, 120, 70), width=10)
    d.line([(TURN_X, QUAY_Y), (TURN_X, STOP[1] + 40)], fill=RED, width=14)
    d.polygon([(TURN_X - 40, STOP[1] + 60), (TURN_X + 40, STOP[1] + 60), (TURN_X, STOP[1] - 10)], fill=RED)
    # the corner store (awning) where the car stopped
    d.rectangle((TURN_X + 90, STOP[1] - 110, TURN_X + 300, STOP[1] + 90), fill=(214, 120, 70), outline=INK, width=5)
    for k in range(5):
        d.line([(TURN_X + 90 + k * 52, STOP[1] - 110), (TURN_X + 90 + k * 52, STOP[1] + 90)], fill=(240, 220, 190), width=12)
    t = F('Anton-400.woff', 70)
    d.text((1180, QUAY_Y + 260), 'RIVER', font=t, fill=(230, 240, 244), anchor='mm')
    d.text((300, QUAY_Y - 230), 'PLANNED ROUTE', font=F('Anton-400.woff', 56), fill=(60, 120, 70), anchor='mm')
    d.text((TURN_X - 120, 900), 'SIDE STREET', font=F('Anton-400.woff', 54), fill=INK, anchor='mm')
    d.text((W // 2, 170), 'SARAJEVO · 28 JUNE 1914', font=F('AlfaSlabOne-400.woff', 76), fill=INK, anchor='mm')
    return grain(im, 1)


def car_sprite():
    """open touring car seen from above, nose pointing right (rot 0 = right)"""
    s = Image.new('RGBA', (260, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    for wx in (40, 190):
        for wy in (8, 112): d.rounded_rectangle((wx, wy, wx + 44, wy + 22), 6, fill=(20, 20, 20))
    d.rounded_rectangle((14, 20, 248, 120), 30, fill=(28, 34, 44))
    d.rounded_rectangle((170, 30, 244, 110), 20, fill=(54, 62, 76))                         # bonnet
    d.rounded_rectangle((40, 34, 160, 106), 14, fill=(120, 70, 50))                         # open seats
    for cx, cy in ((70, 52), (70, 88), (130, 70)):
        d.ellipse((cx - 14, cy - 14, cx + 14, cy + 14), fill=(230, 226, 214))               # hats from above
    d.polygon([(250, 70), (262, 60), (262, 80)], fill=(250, 230, 120))
    return s


def street_plate():
    """ground-level: the stopped car from behind at the corner, crowd silhouettes, store awning; nothing else"""
    y = np.linspace(0, 1, H)[:, None]
    top, low = np.array([214, 200, 168]), np.array([150, 130, 104])
    sky = top + (low - top) * np.clip(y, 0, 1)
    im = Image.fromarray(np.repeat(sky[:, None, :], W, axis=1).astype(np.uint8)).convert('RGBA')
    d = ImageDraw.Draw(im)
    d.rectangle((0, 300, 620, 1600), fill=(190, 160, 120)); d.rectangle((820, 200, W, 1600), fill=(176, 150, 112))
    for wx in range(60, 600, 180):
        for wy in range(420, 1200, 260): d.rectangle((wx, wy, wx + 90, wy + 150), fill=(70, 60, 54))
    # awning of the corner store
    d.polygon([(820, 1050), (W, 1050), (W, 1260), (760, 1260)], fill=(200, 96, 56))
    for k in range(8): d.line([(800 + k * 90, 1052), (780 + k * 90, 1258)], fill=(236, 214, 180), width=18)
    d.rectangle((0, 1600, W, H), fill=(120, 108, 94))
    for k in range(18):  # cobbles
        d.line([(0, 1650 + k * 60), (W, 1650 + k * 60)], fill=(104, 94, 82), width=3)
    rng = np.random.default_rng(4)
    for px in list(range(-20, 520, 70)) + list(range(960, 1480, 70)):     # crowd, back view
        h = rng.uniform(330, 400); top_ = 1640 - h
        d.rounded_rectangle((px, top_ + 90, px + 74, 1640), 24, fill=(46, 40, 38))
        d.ellipse((px + 12, top_ + 30, px + 62, top_ + 94), fill=(46, 40, 38))
        d.rectangle((px + 4, top_ + 26, px + 70, top_ + 40), fill=(36, 30, 30))
    # the open car from behind, stopped
    d.rounded_rectangle((330, 1560, 1110, 2100), 70, fill=(28, 34, 44))
    d.rounded_rectangle((380, 1500, 1060, 1700), 40, fill=(120, 70, 50))
    for cx in (520, 720, 920):
        d.ellipse((cx - 62, 1330, cx + 62, 1470), fill=(36, 32, 30))                       # passengers (back view)
        d.rounded_rectangle((cx - 90, 1440, cx + 90, 1640), 40, fill=(56, 60, 70))
    d.ellipse((470, 1300, 570, 1350), fill=(232, 230, 222))                                 # plumed/hat shapes
    for wx in (300, 1040):
        d.rounded_rectangle((wx, 1950, wx + 100, 2240), 30, fill=(16, 16, 16))
    d.rectangle((560, 1960, 880, 2040), fill=(220, 210, 180))                               # plate-blank
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((240, 2150, 1200, 2330), fill=(0, 0, 0, 120))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(30)))
    return grain(im, 2)


def news_plate():
    im = Image.new('RGB', (W, H), (236, 228, 208)); d = ImageDraw.Draw(im)
    d.rectangle((90, 300, W - 90, 2300), fill=(244, 238, 222), outline=(30, 30, 30), width=6)
    d.text((W // 2, 430), 'THE EVENING NEWS', font=F('Cinzel-700.woff', 92), fill=(30, 30, 30), anchor='mm')
    d.line([(140, 520), (W - 140, 520)], fill=(30, 30, 30), width=6)
    d.text((W // 2, 600), '28 JULY 1914', font=F('Anton-400.woff', 64), fill=(30, 30, 30), anchor='mm')
    d.text((W // 2, 860), 'WAR', font=F('Anton-400.woff', 360), fill=(30, 30, 30), anchor='mm')
    d.text((W // 2, 1110), 'DECLARED', font=F('Anton-400.woff', 170), fill=(30, 30, 30), anchor='mm')
    rng = np.random.default_rng(6)
    for col in range(3):
        x0 = 150 + col * 390
        for k in range(36):
            yy = 1290 + k * 26
            d.line([(x0, yy), (x0 + rng.uniform(250, 350), yy)], fill=(120, 116, 104), width=8)
    return grain(im, 3, 7)


def paint(work):
    out = Path(work)
    for sub in ('map', 'street', 'news'): (out / sub).mkdir(parents=True, exist_ok=True)
    map_plate().save(out / 'map' / '00_map.png')
    street_plate().convert('RGB').save(out / 'street' / '00_street.png')
    news_plate().save(out / 'news' / '00_news.png')
    car_sprite().save(out / 'car.png')


PH = 2560
S = 0.75   # map plate shown whole: screen = world * 0.75
EPISODE = dict(
    chapter='The Wrong Turn',
    title="The Wrong Turn That Started World War I #shorts",
    description=("Sarajevo, 28 June 1914. That morning, a bomb thrown at Archduke Franz Ferdinand's car missed it. "
                 "Afterwards the route was changed for safety – but nobody told the drivers. The car turned into Franz "
                 "Joseph Street, was told it was going the wrong way and slowed to a stop right in front of Gavrilo "
                 "Princip. Two shots killed the heir to Austria-Hungary and his wife Sophie. On 28 July 1914, "
                 "Austria-Hungary declared war on Serbia – the start of the First World War.\n"
                 "Sources: History.com 'How a Wrong Turn Started World War I'; NPR (2014) 'A Century Ago In Sarajevo'; "
                 "The Open University 'The assassination of Franz Ferdinand'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['wrong turn ww1', 'franz ferdinand', 'sarajevo 1914', 'start of ww1', 'world war 1', 'ww1 history',
          'history shorts', 'military history', 'assassination of franz ferdinand'],
    voice='am_michael',
    lines=["This car took one wrong turn.",
           "The driver braked to turn back, and stopped right next to a young man with a pistol.",
           "That morning, a bomb thrown at this same car had missed.",
           "The route was changed for safety. Nobody told the driver.",
           "Two shots. Archduke Franz Ferdinand, heir to Austria-Hungary, and his wife Sophie were killed.",
           "Sarajevo, nineteen fourteen. One month later, the First World War began."],
    gaps=[0.15, 0.3, 0.4, 0.35, 0.45, 0.4],
    display=[(5, 'nineteen', '1914.'), (5, 'fourteen.', '')],
    plates=[dict(stages=['map/00_map.png']), dict(stages=['street/00_street.png']), dict(stages=['news/00_news.png'])],
    camera=[(0, 720, 1280, 2560), ('L1.end', 720, 1280, 2560), ('L2', 720, 1280, 2560),
            ('L2+0.5', 720, PH + 1500, 2400), ('L3.end', 720, PH + 1450, 2100),
            ('L4', 720, 1280, 2560), ('L4.end', 720, 1280, 2560),
            ('L5', 720, 2 * PH + 1100, 2200), ('END', 720, 2 * PH + 1050, 2000)],
    sprites=[dict(img='car.png', trail=3, streak=(255, 200, 90), streak_len=420,
                  path=[(0, -60, QUAY_Y * S, 0, 1.8), (1.3, TURN_X * S - 40, QUAY_Y * S, 0, 1.8),
                        ('L0.end', TURN_X * S, QUAY_Y * S - 120, 90, 1.8),
                        ('L1:stopped', STOP[0] * S, STOP[1] * S, 90, 1.8),
                        ('L1.end', STOP[0] * S, STOP[1] * S, 90, 1.8)]),
             dict(img='car.png', path=[('L4', STOP[0] * S, STOP[1] * S, 90, 1.8), ('L4.end', STOP[0] * S, STOP[1] * S, 90, 1.8)])],
    cards=[dict(at=0, until='L1-0.2', text='ONE WRONG TURN', font='AlfaSlabOne-400', size=92, paper=(255, 255, 255),
                ink=(20, 20, 20), tape=False, x=540, y=560, rot=-2)],
    caption=dict(y=0.86),
    stamps=[dict(at='L1:stopped', text='WRONG TURN', size=110, color=(176, 34, 28), x=540, y=420, rot=-7, until='L2'),
            dict(at='L3:Nobody', text='NOT TOLD', size=100, color=(176, 34, 28), x=540, y=330, rot=6, until='L4')],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Esus', 'Dm9'], dict(bright=(0.35, 0.5), pulse=True)),
                         ('L4', 'END', ['Fmaj7', 'Am9'], dict(bright=(0.4, 0.25), gain=(1, 0.0)))],
               events=[('L1:stopped', 'impact', dict(level=0.5))]),
)
