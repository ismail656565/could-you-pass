"""Myth Dug Up #038 (LEGEND PROVEN) — the Hittites, for centuries little more than a people named in the Bible
(and in Egyptian records), until Hugo Winckler dug at Bogazkoy in Turkey in 1906 and found thousands of clay tablets:
Hattusa, the Hittite capital. One tablet carried the peace treaty with Ramesses II.
Plates: a two-colour wood-type poster with one huge generic clay tablet covered in cuneiform wedges (letterpress),
and a field-notebook sketch plan of storerooms with the tablet room in red chalk (codex via kit.plan, schematic). Objects only, no people.
Facts (Britannica "Hugo Winckler"; National Geographic "The Hittite empire ... disappeared"; World History Encyclopedia
"The Hittites"; Biblical Archaeology Society "How we know what we know: the Hittite archives"):
- Winckler excavated Bogazkoy from 1906 and found "thousands of hardened clay tablets" in storage chambers (royal
  archives); the site proved to be Hattusa, the Hittite capital (Britannica).
- Most tablets were in the language later identified as Hittite; a few in Akkadian, among them a version of the
  peace treaty between Ramesses II and the Hittite king Hattusili (Britannica). The 1259 BC accord: "the world's oldest
  known parity treaty" (National Geographic).
- "More than 30,000 remnants of clay tablets have been recovered from Hattusa and other Hittite cities" (NatGeo).
- Around 1180 BC the Hittites abandoned their capital; why the empire fell is still debated (NatGeo).
- Before the finds, scholars knew the Hittites mainly from the Bible and from Egyptian / Assyrian records.
Facts as of 11 Dec 2026."""
from pathlib import Path
import numpy as np
from letterpress import Letterpress, RED, BLACK
import kit

W, H = 1440, 2560


def press(lp, name):
    lp.press(RED); lp.press(BLACK); lp.stage(name)


def tablet_pts(x0, y0, x1, y1, r=90):
    pts = []
    for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        for a in np.linspace(a0, a0 + 90, 8):
            pts.append((cx + r * np.cos(np.radians(a)), cy + r * np.sin(np.radians(a))))
    return pts


def paint_poster(out):
    lp = Letterpress(W, H, seed=381)
    lp.paper()
    lp.border(60, 60, W - 60, H - 60, weight=5)
    lp.stage('paper')
    lp.type_line('HATTUSA', 170, W - 170, 330, 170, face='clarendon', ink=BLACK)
    lp.type_line('CAPITAL OF THE HITTITES', 230, W - 230, 430, 50, face='gothic', ink=RED)
    press(lp, 'head')
    # the clay tablet, huge, slightly tilted
    tb = lp.poly(tablet_pts(200, 560, 1240, 2080))
    lp.tint(tb, ink=RED)
    lp.hatch(tb * lp.ramp((200, 560), (1240, 2080)), angle=35, spacing=12)
    lp.key(tb, width=6, heavy=11)
    press(lp, 'tablet')
    # cuneiform: rows of wedges (a head triangle + a tail), ruled lines between rows
    rng = np.random.default_rng(38)
    wedges = np.zeros((H, W), np.float32)
    for row, y in enumerate(range(680, 1980, 100)):
        lp.rule(270, 1170, y + 70, weight=2.0)
        x = 290 + rng.uniform(0, 30)
        while x < 1130:
            kind = rng.random()
            if kind < 0.5:      # horizontal wedge
                wedges = np.maximum(wedges, lp.poly([(x, y + 8), (x + 26, y + 22), (x, y + 36)]))
                wedges = np.maximum(wedges, lp.poly([(x + 20, y + 19), (x + 62, y + 20), (x + 62, y + 24), (x + 20, y + 25)]))
                x += 74
            elif kind < 0.85:   # vertical wedge
                wedges = np.maximum(wedges, lp.poly([(x, y), (x + 28, y), (x + 14, y + 22)]))
                wedges = np.maximum(wedges, lp.poly([(x + 11, y + 18), (x + 17, y + 18), (x + 16, y + 58), (x + 12, y + 58)]))
                x += 42
            else:               # corner wedge
                wedges = np.maximum(wedges, lp.poly([(x, y + 20), (x + 30, y + 6), (x + 30, y + 34)]))
                x += 44
            if rng.random() < 0.12:
                x += 40
    lp.solid(wedges * tb, ink=BLACK)
    press(lp, 'wedges')
    lp.type_line('1906', 400, W - 400, 2310, 170, face='clarendon', ink=RED, shade=(9, 7, BLACK, 4))
    lp.type_line('BOGAZKOY  ·  TURKEY', 340, W - 340, 2440, 56, face='gothic', ink=BLACK)
    press(lp, 'type')
    lp.fold('h', 1280, depth=0.4); lp.tone_edges(); lp.foxing(n=60); lp.tack(110, 110); lp.tack(W - 110, 110)
    lp.stage('aged')
    lp.save(str(out / 'poster.png'), stages_dir=str(out / 'poster'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_poster(out)
    rooms = [(200 + c * 270, 700 + r * 330, 200 + c * 270 + 230, 700 + r * 330 + 290) for r in range(4) for c in range(4)]
    return kit.plan(out, 'plan', 'HATTUSA', 'Bogazkoy · storerooms (sketch) · dug 1906', rooms,
                    labels=[('clay tablets', 752, 1160, 36), ('thousands', 760, 1210, 30)], seed=3801,
                    hatch_rooms=(0, 3, 12, 15), red=(6,), scale_text='0       10      20 m', box=(150, 640, 1290, 2060))


PH = 2560
A = ['poster/%s.png' % n for n in ('00_paper', '01_head', '02_tablet', '03_wedges', '04_type', '05_aged')] + ['poster.png']
B = ['plan/%s.png' % n for n in ['00_sheet', '01_title', '02_grid'] + ['03_rooms_03', '04_rooms_07', '05_rooms_11', '06_rooms_15'] +
                                 ['07_notes']] + ['plan.png']

EPISODE = dict(
    chapter="The Hittites turn up",
    title="Hittites Were 'Just a Legend'. Then 30,000 Tablets Turned Up #shorts",
    description=("For centuries the Hittites were little more than a name in the Bible (and in a few Egyptian records). "
                 "No capital, no readable language. In 1906 the German scholar Hugo Winckler dug at Bogazkoy in Turkey and "
                 "found thousands of clay tablets in the ruins of royal storerooms: the site was Hattusa, the Hittite "
                 "capital. One tablet carried a version of the peace treaty between Egypt's Ramesses II and the Hittite "
                 "king Hattusili (1259 BC) - the oldest known treaty between equals. More than 30,000 tablet pieces have "
                 "since been recovered from Hattusa and other Hittite cities.\n\n"
                 "Proven: a real empire that dealt with Egypt as an equal.\n"
                 "Debated: why it collapsed - around 1180 BC the Hittites abandoned their capital.\n\n"
                 "Sources: Britannica, National Geographic, World History Encyclopedia, Biblical Archaeology Society.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 11 Dec 2026.\n"
                 "(Legend proven)"),
    tags=['hittites', 'hattusa', 'bogazkoy', 'hugo winckler', 'clay tablets', 'cuneiform', 'ramesses ii',
          'kadesh', 'peace treaty', 'bible', 'archaeology', 'legend', 'history shorts'],
    voice='bm_george',
    punch=0.08,
    say={'Hattusa': 'hat-toosa', 'Winckler': 'Vinkler', 'Ramesses': 'Ramseez'},
    lines=["This empire was just a Bible name.",
           "For three thousand years, the Hittites had vanished. No capital, no language anyone could read, almost no trace.",
           "Then, in nineteen oh six, Hugo Winckler dug at a village in Turkey and found thousands of clay tablets.",
           "It was Hattusa, their capital. One tablet held a peace treaty with Egypt's pharaoh Ramesses. Over thirty thousand tablet pieces have turned up since.",
           "Proven: a real empire, equal to Egypt. Debated: why it collapsed, around eleven eighty B C."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    display=[(2, 'nineteen', '1906,'), (2, 'oh', ''), (2, 'six,', ''), (4, 'eleven', '1180'), (4, 'eighty', ''),
             (4, 'B', 'BC.'), (4, 'C.', '')],
    plates=[dict(stages=A, show=[(0, 6)]),
            dict(stages=B, show=[(0, 1), ('L2-0.1', 2), ('L2:hugo', 3), ('L2:dug', 4), ('L2:village', 5),
                                 ('L2:turkey', 6), ('L2:found', 7), ('L2:clay', 8)])],
    camera=[(0, 720, 1330, 1800), ('L0.end', 720, 1330, 2000),
            ('L1+0.1', 720, 1150, 1300), ('L1:no', 860, 1500, 1300), ('L1:almost', 720, 1330, 2200),
            ('L1.end', 720, 1280, 2560),
            ('L2-0.1', 720, PH + 1280, 2560), ('L2:dug', 720, PH + 1350, 2000), ('L2:found', 740, PH + 1300, 1500),
            ('L2.end', 740, PH + 1300, 1400),
            ('L3-0.1', 720, 1330, 1900), ('L3:one', 720, 1300, 1600), ('L3:ramesses', 720, 1300, 1900),
            ('L3:over', 720, 1330, 1900), ('L3.end', 720, 1330, 2050),
            ('L4-0.1', 720, PH + 1280, 2560), ('END', 720, PH + 1280, 2560)],
    cards=[dict(at=0, until='L1-0.1', text='HITTITES?', font='AlfaSlabOne-400', size=110, paper=(24, 20, 18),
                ink=(214, 120, 64), tape=False, x=540, y=150, rot=-2),
           dict(at='L3:over', until='L4-0.1', text='30,000+ PIECES', font='AlfaSlabOne-400', size=70,
                paper=(252, 250, 246), ink=(150, 34, 26), x=540, y=230, rot=2)],
    stamps=[dict(at='L1:vanished', until='L2-0.1', text='LEGEND', size=84, color=(160, 32, 24), x=540, y=1400, rot=-6),
            dict(at='L4:proven', text='PROVEN', size=84, color=(30, 70, 52), x=300, y=1230, rot=-5),
            dict(at='L4:debated', text='DEBATED', size=84, color=(160, 32, 24), x=780, y=1350, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
