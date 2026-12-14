"""Myth Dug Up #039 (LEGEND PROVEN) — the labyrinth of King Minos: Greek myth put a half-man, half-bull monster in a
maze on Crete. From March 1900 Arthur Evans excavated Knossos and uncovered a huge Bronze Age palace with winding
corridors and many rooms, and frescoes of bull-leaping. No Minotaur - and Evans rebuilt parts of the palace.
Plates: a stone mosaic of a generic bull's head (own design) on a Minoan-blue ground (mosaic), and a field-notebook
sketch plan of a maze of rooms around a central court (codex via kit.plan; schematic, not to scale). No people.
Facts (World History Encyclopedia "Knossos"; EBSCO Research Starters "Evans Discovers Crete's Minoan Civilization";
Wikipedia "Knossos"):
- Arthur Evans began digging at Knossos, Crete, in March 1900 (EBSCO: 23 March 1900; WHE: 1900).
- First palace c. 1900 BC, destroyed c. 1700 BC; rebuilt grander; destroyed c. 1450 BC, abandoned c. 1375 BC (WHE).
- WHE: the palace's dark, winding corridors may have inspired the labyrinth story; bull-leaping frescoes suggest the
  Minotaur myth may have grown out of the sport. Evans named the culture "Minoan" after King Minos (EBSCO).
- Evans's reconstruction is controversial: large portions rebuilt (architect Theodore Fyfe, EBSCO), in reinforced
  concrete (Wikipedia). No room count is used (sources disagree).
Facts as of 14 Dec 2026."""
from pathlib import Path
import numpy as np
from mosaic import Mosaic
from core import blob_pts
import kit

W, H = 1440, 2560
CX = 720


def bull_parts(m):
    """a frontal bull's head (own design): broad skull, ears, long face, wide muzzle, two upswept horns"""
    U = lambda *ms: np.clip(sum(ms), 0, 1)
    head = m.poly_mask([(CX - 300, 820), (CX - 170, 720), (CX, 700), (CX + 170, 720), (CX + 300, 820),
                        (CX + 290, 1080), (CX + 220, 1350), (CX + 200, 1600), (CX + 250, 1800), (CX + 200, 1960),
                        (CX, 2010), (CX - 200, 1960), (CX - 250, 1800), (CX - 200, 1600), (CX - 220, 1350),
                        (CX - 290, 1080)])
    ears = U(m.poly_mask([(CX - 290, 900), (CX - 520, 860), (CX - 600, 960), (CX - 470, 1040), (CX - 280, 1020)]),
             m.poly_mask([(CX + 290, 900), (CX + 520, 860), (CX + 600, 960), (CX + 470, 1040), (CX + 280, 1020)]))
    horns = U(m.band([(CX - 250, 790), (CX - 430, 700), (CX - 540, 520), (CX - 560, 330), (CX - 500, 200)], 110, 26),
              m.band([(CX + 250, 790), (CX + 430, 700), (CX + 540, 520), (CX + 560, 330), (CX + 500, 200)], 110, 26))
    muzzle = m.ellipse(CX, 1820, 240, 170)
    eyes = U(m.ellipse(CX - 175, 1110, 62, 40, rot=-15), m.ellipse(CX + 175, 1110, 62, 40, rot=15))
    nostr = U(m.ellipse(CX - 95, 1860, 42, 56, rot=20), m.ellipse(CX + 95, 1860, 42, 56, rot=-20))
    blaze = m.poly_mask([(CX - 60, 820), (CX + 60, 820), (CX + 40, 1300), (CX, 1380), (CX - 40, 1300)])
    return head, ears, horns, muzzle, eyes, nostr, blaze


def paint_mosaic(out):
    m = Mosaic(W, H, seed=391, tile=14)
    m.paint(np.ones((H, W), np.float32), 'blue')
    head, ears, horns, muzzle, eyes, nostr, blaze = bull_parts(m)
    body = np.clip(head + ears, 0, 1)
    feat = np.clip(eyes + nostr, 0, 1)
    m.shade(body, 'black', 'slate', (CX - 300, 700), (CX + 300, 2000))
    m.paint(np.clip(muzzle - feat, 0, 1), 'pink')
    m.paint(np.clip(blaze * head, 0, 1), 'white')
    m.shade(np.clip(horns - body, 0, 1), 'white', 'cream', (CX, 200), (CX, 800))
    m.paint(feat, 'scarlet')
    m.sinopia(np.clip(body + horns + muzzle, 0, 1), width=3.4)
    m.stage('sinopia')
    m.frame(40, 40, W - 40, H - 40, 90, size=12, stones=['black'])
    m.frame(130, 130, W - 130, H - 130, 30, size=11, stones=['gold', 'ochre'])
    m.outline(np.clip(horns - body, 0, 1), 'umber', 1, 8)
    m.fill(np.clip(horns - body, 0, 1), 8, stones=['white', 'cream'])
    m.stage('horns')
    m.outline(np.clip(body + muzzle, 0, 1), 'gold', 1, 9)
    m.fill(feat, 7, colour='scarlet')
    m.fill(np.clip(muzzle - feat, 0, 1), 8, stones=['pink', 'rose'])
    m.fill(np.clip(blaze * head - muzzle, 0, 1), 8, stones=['white', 'bone'])
    m.fill(np.clip(body - muzzle - feat - blaze, 0, 1), 9, stones=['black', 'slate'])
    m.stage('head')
    inner = m.rect(160, 160, W - 160, H - 160)
    m.halo(inner, rows=2, size=12, stones=['gold', 'ochre'])
    # Minoan spirals in the corners of the ground
    for (sx, sy) in ((330, 2250), (1110, 2250), (300, 1500), (1140, 1500)):
        t = np.linspace(0, 4 * np.pi, 60)
        r = 12 + 9 * t
        m.line([(sx + rr * np.cos(tt), sy + rr * np.sin(tt)) for rr, tt in zip(r, t)], 'gold', 9)
    m.rows(inner * (1 - m.everything()), size=13, wobble=5, stones=['blue', 'sky', 'blue'])
    m.rows(np.clip(1 - m.everything(), 0, 1), size=12, stones=['black', 'navy'])
    m.stage('ground')
    m.lacuna(m.poly_mask(blob_pts(1230, 430, 70, 60, rough=0.3, seed=9)))
    m.crack([(0, 1900), (140, 1960), (210, 1920)])
    m.patina(0.6)
    m.save(str(Path(out) / 'mosaic.png'), stages_dir=str(Path(out) / 'mosaic'))


def maze_rooms():
    """a schematic maze of rooms around a long central court (sketch, not to scale)"""
    rooms = []
    rng = np.random.default_rng(39)
    court = (560, 900, 880, 1700)
    # west wing: many narrow storerooms
    for k in range(8):
        y = 700 + k * 130
        rooms.append((170, y, 520, y + 110))
    # east wing: irregular rooms
    for k in range(6):
        y = 700 + k * 170
        w = int(rng.integers(150, 300))
        rooms.append((920, y, 920 + w, y + 150))
        if 920 + w < 1180:
            rooms.append((940 + w, y, 1270, y + 150))
    # north and south blocks
    for k in range(4):
        x = 560 + k * 82
        rooms.append((x, 720, x + 72, 860))
        rooms.append((x, 1740, x + 72, 1900))
    rooms.append(court)
    return rooms


def corridors(c):
    """winding corridors threaded through the wings"""
    for path in ([(540, 640), (540, 1960), (300, 1960), (300, 1890), (170, 1890)],
                 [(900, 640), (900, 1960), (1270, 1960), (1270, 1890), (1060, 1890)],
                 [(150, 660), (1290, 660)]):
        for p, q in zip(path[:-1], path[1:]):
            c.ruled(p, q, width=3.0)
    c.write(['corridors'], 180, 2040, size=34, mirror=False, ink=0.9)


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_mosaic(out)
    rooms = maze_rooms()
    labels = [('central court', 600, 1320, 34), ('storerooms', 200, 1830, 30), ('throne room', 935, 1835, 28),
              ('1900', 160, 2330, 44)]
    return kit.plan(out, 'plan', 'KNOSSOS', 'Crete · palace of "King Minos" (sketch, not to scale)', rooms,
                    labels=labels, seed=3901, hatch_rooms=(), red=(len(rooms) - 1,), extra=corridors,
                    scale_text='schematic', box=(150, 640, 1290, 1980))


PH = 2560
A = ['mosaic/%s.png' % n for n in ('00_sinopia', '01_horns', '02_head', '03_ground')] + ['mosaic.png']
B = ['plan/%s.png' % n for n in ['00_sheet', '01_title', '02_grid'] + ['%02d_rooms_%02d' % (3 + i, 5 + 6 * i) for i in range(4)] +
                                 ['07_notes']] + ['plan.png']

EPISODE = dict(
    chapter="The labyrinth of King Minos",
    title="Everyone Said the Minotaur's Maze Was a Myth. Then They Dug. #shorts",
    description=("Greek myth says King Minos of Crete kept the Minotaur - half man, half bull - inside a labyrinth. "
                 "For a long time the whole story was treated as pure legend. In March 1900 the archaeologist Arthur "
                 "Evans began digging at Knossos on Crete and uncovered a huge Bronze Age palace: winding corridors, a "
                 "maze of rooms around a central court, and frescoes of athletes leaping over bulls. He named the "
                 "civilisation 'Minoan' after King Minos.\n\n"
                 "Proven: a giant, maze-like Bronze Age palace stood at Knossos.\n"
                 "Debated: there was no Minotaur - and Evans rebuilt parts of the palace in concrete.\n\n"
                 "Sources: World History Encyclopedia ('Knossos'), EBSCO Research Starters ('Evans Discovers Crete's "
                 "Minoan Civilization'), Wikipedia 'Knossos'.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 14 Dec 2026.\n"
                 "(Legend proven)"),
    tags=['knossos', 'minotaur', 'labyrinth', 'king minos', 'crete', 'arthur evans', 'minoan', 'greek mythology',
          'bronze age', 'archaeology', 'legend', 'history shorts'],
    voice='bm_george',
    punch=0.08,
    say={'Knossos': 'Nossos', 'Minotaur': 'MY-no-tor', 'Minos': 'MY-noss'},
    lines=["The Minotaur's maze was just a myth.",
           "Greek legend said King Minos of Crete hid a monster, half man, half bull, inside a labyrinth. Nobody thought the palace was real.",
           "Then, in nineteen hundred, the British archaeologist Arthur Evans started digging at Knossos, on the island of Crete.",
           "He uncovered a giant Bronze Age palace. Winding corridors, a maze of rooms, and paintings of athletes leaping over bulls.",
           "Proven: a huge maze-like palace. Debated: there was no Minotaur, and Evans rebuilt parts of it in concrete."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    display=[(2, 'nineteen', '1900,'), (2, 'hundred,', '')],
    plates=[dict(stages=A, show=[(0, 4)]),
            dict(stages=B, show=[(0, 1), ('L2', 4), ('L2:evans', 5), ('L2:digging', 6), ('L2:knossos', 7),
                                 ('L3', 8)])],
    camera=[(0, 720, 1150, 1500), ('L0.end', 720, 1180, 1650),
            ('L1+0.1', 720, 1250, 2300), ('L1:monster', 720, 1350, 1900), ('L1:labyrinth', 720, 1280, 2500),
            ('L2-0.1', 720, PH + 1280, 2560), ('L2:digging', 720, PH + 1300, 2100), ('L2:knossos', 720, PH + 1300, 1900),
            ('L3-0.1', 720, PH + 1300, 1900), ('L3:winding', 720, PH + 1300, 1500), ('L3:maze', 600, PH + 1250, 1400),
            ('L3:paintings', 720, 1150, 1700), ('L3.end', 720, 1200, 2000),
            ('L4-0.1', 720, 1280, 2560), ('L4:debated', 720, PH + 1280, 2560), ('END', 720, PH + 1280, 2560)],
    cards=[dict(at=0, until='L1-0.1', text='MINOTAUR?', font='AlfaSlabOne-400', size=100, paper=(24, 20, 18),
                ink=(229, 176, 57), tape=False, x=540, y=170, rot=-2),
           dict(at='L2:nineteen', until='L3-0.1', text='1900', font='AlfaSlabOne-400', size=110,
                paper=(252, 250, 246), ink=(150, 34, 26), x=820, y=250, rot=3)],
    stamps=[dict(at='L1:legend', until='L2-0.1', text='LEGEND', size=84, color=(160, 32, 24), x=540, y=330, rot=-6),
            dict(at='L4:proven', text='PROVEN', size=84, color=(30, 70, 52), x=300, y=1000, rot=-5),
            dict(at='L4:debated', text='DEBATED', size=84, color=(160, 32, 24), x=780, y=1130, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
