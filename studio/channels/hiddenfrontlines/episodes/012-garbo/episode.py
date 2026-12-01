"""HiddenFrontlines #012 — One Man, One Unbelievable Act: the double agent whose 27 spies never existed (painted
newsroom-collage look, numpy + Pillow). Facts (MI5 'Agent GARBO'; National WWII Museum 'Secret Agents, Secret Armies:
The D-Day Misfit Spies'): Juan Pujol Garcia was rebuffed by the British three times in 1941, offered himself to German
intelligence, and from Lisbon wrote 'London' reports using a Blue Guide to England and other reference books. With MI5
case officer Tomas Harris he built a network of no fewer than 27 fictitious sub-agents by 1944; he sent over 500 radio
messages between January 1944 and D-Day, helping to convince the Germans that Normandy was a diversion and the main
attack would come at the Pas de Calais, where two armoured and 19 infantry divisions stayed through July and August.
On 29 July 1944 he was told he had been awarded the Iron Cross; in December 1944 he received an MBE.
Silhouettes from behind, no likeness, no symbols on the medal."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1440, 2560
ROOT = Path(__file__).resolve().parents[4]
INK, PAPER, RED, NAVY = (28, 26, 30), (240, 230, 206), (196, 36, 30), (36, 60, 98)


def font(name, size): return ImageFont.truetype(str(ROOT / 'fonts' / (name + '.woff')), size)


def paper(seed, col=PAPER):
    rng = np.random.default_rng(seed)
    a = np.array(col, np.float32)[None, None] + rng.normal(0, 5, (H, W, 1))
    y = np.linspace(-1, 1, H)[:, None, None]; x = np.linspace(-1, 1, W)[None, :, None]
    a = a * (1 - 0.10 * np.clip(np.hypot(x, y) - 0.7, 0, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')


def shadowed(im, box, fill, r=18, off=14):
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((box[0] + off, box[1] + off, box[2] + off, box[3] + off), r, fill=(0, 0, 0, 90))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10)))
    ImageDraw.Draw(im).rounded_rectangle(box, r, fill=fill, outline=INK, width=6)


def agent_card(im, x, y, k, rng):
    """a pinned file card with a hat-and-coat silhouette and a big question mark (an agent who never existed)"""
    w, h = 220, 270
    shadowed(im, (x - w / 2, y - h / 2, x + w / 2, y + h / 2), (250, 246, 234), r=8, off=8)
    d = ImageDraw.Draw(im)
    d.ellipse((x - 42, y - 80, x + 42, y + 4), fill=INK)                         # head
    d.polygon([(x - 70, y - 62), (x + 70, y - 62), (x + 46, y - 92), (x - 46, y - 92)], fill=INK)   # hat
    d.pieslice((x - 90, y + 10, x + 90, y + 190), 180, 360, fill=INK)            # shoulders
    d.text((x, y - 30), '?', font=font('AlfaSlabOne-400', 70), fill=(250, 246, 234), anchor='mm')
    d.text((x, y + 112), f'AGENT {k}', font=font('Anton-400', 34), fill=INK, anchor='mm')
    d.ellipse((x - 12, y - h / 2 - 4, x + 12, y - h / 2 + 20), fill=RED)          # pin


def man_from_behind(d, x, y, s=1.0):
    """seated man seen from behind (hat, coat), (x, y) = top of the head"""
    d.ellipse((x - 85 * s, y, x + 85 * s, y + 170 * s), fill=INK)
    d.polygon([(x - 150 * s, y + 40 * s), (x + 150 * s, y + 40 * s), (x + 95 * s, y - 20 * s), (x - 95 * s, y - 20 * s)], fill=INK)
    d.ellipse((x - 70 * s, y - 120 * s, x + 70 * s, y + 10 * s), fill=INK)
    d.polygon([(x - 230 * s, y + 230 * s), (x + 230 * s, y + 230 * s), (x + 270 * s, y + 800 * s), (x - 270 * s, y + 800 * s)], fill=INK)
    d.ellipse((x - 240 * s, y + 160 * s, x + 240 * s, y + 330 * s), fill=INK)


def network(work):
    out = work / 'net'; out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(5)
    im = paper(11, (214, 196, 160))
    d = ImageDraw.Draw(im)
    pos = [(250 + 315 * (i % 4) - 20 * ((i // 4) % 2), 330 + 300 * (i // 4)) for i in range(20)]
    for i, (x, y) in enumerate(pos):
        agent_card(im, x, y + rng.uniform(-12, 12), i + 1, rng)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 1830, W, H), fill=(120, 82, 52))                              # desk
    d.rectangle((0, 1830, W, 1860), fill=(90, 60, 38))
    shadowed(im, (860, 1700, 1300, 2000), (70, 74, 70), r=20)                     # radio set
    d = ImageDraw.Draw(im)
    for k in range(3):
        d.ellipse((900 + k * 130, 1780, 990 + k * 130, 1870), fill=(220, 220, 200), outline=INK, width=5)
    d.line([(1080, 1700), (1180, 1380)], fill=INK, width=10)
    man_from_behind(d, 560, 1560, 1.15)
    im.convert('RGB').save(out / '00_agents.png')
    # stage 2: red string between all of them + the guidebook on the desk
    d = ImageDraw.Draw(im)
    for i in range(len(pos) - 1):
        a, b = pos[i], pos[(i * 7 + 3) % len(pos)]
        d.line([(a[0], a[1] - 135), (b[0], b[1] - 135)], fill=RED, width=6)
    shadowed(im, (1000, 2100, 1380, 2420), (52, 92, 160), r=10)
    d = ImageDraw.Draw(im)
    d.text((1190, 2210), 'GUIDE', font=font('AlfaSlabOne-400', 70), fill=(240, 230, 206), anchor='mm')
    d.text((1190, 2310), 'TO ENGLAND', font=font('Anton-400', 52), fill=(240, 230, 206), anchor='mm')
    im.convert('RGB').save(out / '01_string.png')


def channel_map(work):
    out = work / 'map'; out.mkdir(parents=True, exist_ok=True)
    im = paper(21, (188, 214, 226))                                                # sea
    d = ImageDraw.Draw(im)
    england = [(0, 0), (W, 0), (W, 520), (1180, 640), (980, 760), (760, 800), (520, 860), (300, 880), (0, 960)]
    france = [(0, 1760), (260, 1700), (420, 1620), (560, 1660), (700, 1560), (900, 1400), (1120, 1280), (1300, 1180),
              (W, 1120), (W, H), (0, H)]
    d.polygon(england, fill=(222, 210, 170), outline=INK); d.line(england[2:] + [england[-1]], fill=INK, width=8)
    d.polygon(france, fill=(222, 210, 170)); d.line(france[:-2], fill=INK, width=8)
    f = font('AlfaSlabOne-400', 90)
    d.text((720, 330), 'ENGLAND', font=f, fill=INK, anchor='mm')
    d.text((720, 2020), 'FRANCE', font=f, fill=INK, anchor='mm')
    for k in range(6):                                                             # radio waves
        r = 90 + k * 70
        d.arc((360 - r, 600 - r, 360 + r, 600 + r), 300, 60, fill=RED, width=10)
    shadowed(im, (200, 1080, 700, 1260), (250, 248, 240), r=10)
    d = ImageDraw.Draw(im)
    d.text((450, 1170), '500+ MESSAGES', font=font('Anton-400', 70), fill=INK, anchor='mm')
    im.convert('RGB').save(out / '00_radio.png')
    # stage 2: the fake target – a huge arrow to Calais, troops waiting there
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.polygon([(1000, 700), (1180, 700), (1180, 1020), (1280, 1020), (1090, 1240), (900, 1020), (1000, 1020)], fill=RED + (235,))
    im.alpha_composite(lay)
    d = ImageDraw.Draw(im)
    for i in range(21):                                                            # waiting divisions (blocks)
        x, y = 900 + (i % 7) * 62, 1420 + (i // 7) * 70 - (i % 7) * 18
        d.rectangle((x, y, x + 48, y + 40), fill=NAVY, outline=INK, width=3)
    shadowed(im, (860, 1700, 1300, 1860), (250, 248, 240), r=10)
    d = ImageDraw.Draw(im)
    d.text((1080, 1780), 'CALAIS', font=font('AlfaSlabOne-400', 80), fill=INK, anchor='mm')
    d.text((520, 1900), 'Normandy', font=font('Kalam-700', 64), fill=INK, anchor='mm')
    im.convert('RGB').save(out / '01_calais.png')


def medal_cross(d, x, y, r, fill, edge):
    """plain cross pattee, no symbols"""
    def arm(rot):
        c, s = np.cos(rot), np.sin(rot)
        pts = [(0.18, 0.15), (1.0, 0.55), (1.0, -0.55), (0.18, -0.15)]
        return [(x + r * (px * c - py * s), y + r * (px * s + py * c)) for px, py in pts]
    for k in range(4):
        d.polygon(arm(k * np.pi / 2), fill=edge)
    d.rectangle((x - 0.2 * r, y - 0.2 * r, x + 0.2 * r, y + 0.2 * r), fill=edge)
    for k in range(4):
        pts = arm(k * np.pi / 2)
        cx, cy = x, y
        d.polygon([(cx + (px - cx) * 0.86, cy + (py - cy) * 0.86) for px, py in pts], fill=fill)
    d.rectangle((x - 0.17 * r, y - 0.17 * r, x + 0.17 * r, y + 0.17 * r), fill=fill)


def medals(work):
    out = work / 'medals'; out.mkdir(parents=True, exist_ok=True)
    im = paper(31, (236, 226, 200))
    d = ImageDraw.Draw(im)
    d.rectangle((330, 520, 530, 900), fill=(30, 30, 30)); d.rectangle((370, 520, 410, 900), fill=(240, 240, 240))
    d.rectangle((450, 520, 490, 900), fill=(200, 40, 40))
    medal_cross(d, 430, 1180, 300, INK, (235, 235, 235))
    shadowed(im, (170, 1580, 690, 1720), (250, 248, 240), r=10)
    d = ImageDraw.Draw(im)
    d.text((430, 1650), 'FROM GERMANY', font=font('Anton-400', 66), fill=INK, anchor='mm')
    im.convert('RGB').save(out / '00_iron.png')
    d.rectangle((910, 520, 1110, 900), fill=(214, 120, 150)); d.rectangle((960, 520, 975, 900), fill=(150, 150, 160))
    d.rectangle((1045, 520, 1060, 900), fill=(150, 150, 160))
    medal_cross(d, 1010, 1180, 280, (196, 196, 204), (110, 110, 120))
    d.ellipse((930, 1100, 1090, 1260), fill=(214, 186, 100), outline=(110, 110, 120), width=6)
    shadowed(im, (750, 1580, 1270, 1720), (250, 248, 240), r=10)
    d = ImageDraw.Draw(im)
    d.text((1010, 1650), 'FROM BRITAIN', font=font('Anton-400', 66), fill=INK, anchor='mm')
    im.convert('RGB').save(out / '01_both.png')


def paint(work):
    work = Path(work); network(work); channel_map(work); medals(work)


A = ['net/00_agents.png', 'net/01_string.png']
B = ['map/00_radio.png', 'map/01_calais.png']
C = ['medals/00_iron.png', 'medals/01_both.png']
PH = 2560

EPISODE = dict(
    chapter='The Spy With No Spies',
    title='He Invented 27 Fake Spies. Both Sides Gave Him a Medal. #shorts',
    description=("One Man, One Unbelievable Act. Juan Pujol Garcia, codename GARBO, offered himself to German "
                 "intelligence – while really working against them. At first he wrote his 'London' reports from Lisbon "
                 "with a tourist guide to England. Later, with MI5, he built a network of at least 27 sub-agents who "
                 "never existed. Between January 1944 and D-Day he sent over 500 radio messages, helping convince "
                 "Germany that Normandy was a diversion and the real attack would hit Calais – where German divisions "
                 "kept waiting for weeks. In July 1944 Germany told him he had been awarded the Iron Cross. In December "
                 "1944 Britain gave him an MBE.\n"
                 "Sources: MI5 'Agent GARBO' (mi5.gov.uk); The National WWII Museum 'Secret Agents, Secret Armies: "
                 "The D-Day Misfit Spies'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['agent garbo', 'juan pujol garcia', 'double agent', 'd-day', 'operation fortitude', 'ww2 spies',
          'ww2 stories', 'military history', 'shorts'],
    voice='am_michael',
    punch=0.08,
    lines=["He ran twenty-seven spies. None of them existed.",
           "He invented every one, and at first wrote their reports from a tourist guidebook.",
           "Before D-Day, he sent over five hundred radio messages. The real invasion, he said, would hit Calais.",
           "So German divisions kept waiting in the wrong place.",
           "Germany thanked him with the Iron Cross.",
           "Months later, Britain gave him a medal too. His codename was Garbo."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.4, 0.4],
    display=[(0, 'twenty-seven', '27'), (2, 'five', '500+'), (2, 'hundred', '')],
    plates=[dict(stages=A, show=[(0, 0), ('L1:tourist', 1)]), dict(stages=B, show=[(0, 0), ('L2:the', 1)]),
            dict(stages=C, show=[(0, 0), ('L5', 1)])],
    camera=[(0, 720, 1150, 2300), ('L0.end', 720, 1250, 2450), ('L1', 720, 1450, 2200), ('L1:tourist', 760, 1700, 2100),
            ('L1.end', 760, 1700, 2100), ('L2', 720, PH + 1250, 2400), ('L2:the', 720, PH + 1300, 2400),
            ('L3', 760, PH + 1450, 2100), ('L3.end', 760, PH + 1450, 2100),
            ('L4', 560, 2 * PH + 1180, 2000), ('L4.end', 600, 2 * PH + 1180, 2050), ('L5', 720, 2 * PH + 1180, 2450),
            ('END', 720, 2 * PH + 1200, 2500)],
    cards=[dict(at=0, until='L1-0.2', text="27 SPIES. 0 REAL.", font='AlfaSlabOne-400', size=84, paper=(250, 248, 240),
                ink=(20, 20, 20), tape=False, x=540, y=250, rot=-2)],
    caption=dict(y=0.9),
    stamps=[dict(at='L5:medal', text='BOTH SIDES', size=110, color=(170, 30, 24), x=540, y=330, rot=-7)],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Esus', 'Dm9'], dict(bright=(0.4, 0.55), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.45, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
