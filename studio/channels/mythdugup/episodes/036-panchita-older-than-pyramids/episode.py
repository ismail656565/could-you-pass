"""Myth Dug Up #036 (FAMOUS-NAME DISCOVERY NEWS) — "Panchita", a mummy found in 2018 in a temple mound in Lima, Peru,
is radiocarbon-dated to about 4800 BC: thousands of years older than thought, older than Caral and the Egyptian pyramids.
Title pattern: famous comparison first ("Older Than the Pyramids") + the concrete number.
Plates: a two-colour wood-type poster with a generic wrapped mummy lying in front of a big generic pyramid
(letterpress), and a field-notebook section through the temple mound with the burial
under the stone fill (codex via kit.section). Objects only, no faces, no remains shown.
Facts (Euronews 9 Dec 2026, two reports; ANSA Latina 9 Dec 2026; Latin American Antiquity, late Nov 2026):
- Found 2018 at huaca La Florida (Rimac district, Lima) by archaeologist Jose Luis Fuentes Sadowski and Grupo Kuntur
  (National University of San Marcos); 17 pre-Hispanic burials in that excavation.
- Previously estimated at ~3,500 years; radiocarbon on scalp tissue (with Prof. Richard Burger): about 4800 BC -
  more than 3,000 years older than expected ("nearly 7,000 years old"). Published in Latin American Antiquity.
- Other dated mummies of the Lima area: 2500-3000 BC. Caral (oldest civilisation in the Americas, 3000-1800 BC) is
  younger by ~1,800 years. (Great Pyramid of Giza: c. 2560 BC - general reference.)
- A young woman; skull deliberately shaped from childhood (widened sideways); reasons unknown.
- Lay ~1.20 m deep, head under a stone fill, in the upper right wing of La Florida, a U-shaped Manchay temple
  (complex ~4,000 years old); no grave goods; covered by at least five textiles from different periods. Researchers
  suggest the Manchay found and reburied her, possibly as an offering - no evidence confirms this.
Facts as of 10 Dec 2026."""
from pathlib import Path
import numpy as np
from letterpress import Letterpress, RED, BLACK
import kit

W, H = 1440, 2560


def press(lp, name):
    lp.press(RED); lp.press(BLACK); lp.stage(name)


def mummy_pts():
    """a wrapped body lying on its back, seen from the side: round head left, shoulders, tapering to the feet right"""
    top = [(230, 1600), (300, 1540), (380, 1545), (430, 1580), (520, 1560), (700, 1555), (900, 1580), (1080, 1620),
           (1200, 1650), (1250, 1690)]
    bot = [(1250, 1760), (1180, 1790), (1000, 1810), (800, 1830), (560, 1840), (420, 1830), (330, 1820), (240, 1790),
           (200, 1700)]
    return top + bot


def paint_poster(out):
    lp = Letterpress(W, H, seed=361)
    lp.paper()
    lp.border(60, 60, W - 60, H - 60, weight=5)
    lp.stage('paper')
    # a big pyramid behind, a sun
    pyr = lp.poly([(200, 1500), (760, 520), (1320, 1500)])
    lp.solid(lp.ellipse(1150, 420, 110, 110), ink=RED)
    lp.tint(pyr, ink=BLACK)
    lp.hatch(pyr * lp.ramp((760, 520), (1320, 1500)), angle=30, spacing=12)
    lp.key(pyr, width=5, heavy=9)
    for y in range(640, 1500, 80):
        half = (y - 520) * 560 / 980
        lp.rule(760 - half + 12, 760 + half - 12, y, weight=2.0)
    lp.rule(120, W - 120, 1500, weight=4)
    press(lp, 'pyramid')
    # the wrapped mummy lying in front, huge
    b = lp.poly(mummy_pts())
    lp.tint(b, ink=RED, grow=0.0)
    lp.hatch(b * lp.ramp((200, 1550), (1250, 1840)), angle=60, spacing=11)
    lp.key(b, width=7, heavy=12)
    press(lp, 'mummy')
    # crossing wrappings
    wr = np.zeros((H, W), np.float32)
    for x in range(420, 1220, 110):
        wr = np.maximum(wr, lp.poly([(x, 1520), (x + 26, 1520), (x - 54, 1860), (x - 80, 1860)]) * b)
        wr = np.maximum(wr, lp.poly([(x - 60, 1520), (x - 34, 1520), (x + 46, 1860), (x + 20, 1860)]) * b)
    lp.solid(wr, ink=BLACK)
    lp.solid(lp.rect(140, 1870, 1300, 1900), ink=BLACK)
    press(lp, 'bands')
    lp.type_line('6,800 YEARS', 170, W - 170, 2310, 170, face='clarendon', ink=RED, shade=(9, 7, BLACK, 4))
    lp.type_line('LIMA  ·  PERU', 360, W - 360, 2440, 60, face='gothic', ink=BLACK)
    press(lp, 'type')
    lp.fold('h', 1280, depth=0.4); lp.tone_edges(); lp.foxing(n=60); lp.tack(110, 110); lp.tack(W - 110, 110)
    lp.stage('aged')
    lp.save(str(out / 'poster.png'), stages_dir=str(out / 'poster'))


LAYERS = [('TOPSOIL', ''), ('STONE FILL', 'over her head'), ('TEMPLE WING', 'Manchay · c. 2000 BC'),
          ('OLDER GROUND', '')]


def burial(c, bounds, xs):
    """the wrapped bundle lying in the stone fill, five wrappings, a depth marker"""
    a, b = bounds[1], bounds[2]
    y = float((np.interp(640, xs, a) + np.interp(640, xs, b)) / 2) + 20
    t = np.linspace(0, 2 * np.pi, 60)
    ell = np.stack([640 + 230 * np.cos(t), y + 85 * np.sin(t)], 1)
    c.contour(ell, width=3.2, closed=True)
    for k in range(5):
        x = 470 + k * 85
        c.quill([(x, y - 70 + 8 * (k in (0, 4)) * 2), (x + 20, y + 70 - 8 * (k in (0, 4)) * 2)], width=2.2)
    top = float(np.interp(640, xs, bounds[0]))
    c.arrow([(960, top), (960, y)], width=1.8)
    c.write(['1.20 m'], 985, (top + y) / 2, size=34, mirror=False, ink=1.0)
    c.write(['c. 4800 BC'], 470, y + 150, size=44, mirror=False, ink=1.0)


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_poster(out)
    kit.section(out, 'mound', 'LA FLORIDA', 'section through the temple mound · Lima', LAYERS, seed=36, hump=200,
                note=('found 2018 · 17 burials', 2), highlight=(1,), extra=burial)


PH = 2560
A = ['poster/%s.png' % n for n in ('00_paper', '01_pyramid', '02_mummy', '03_bands', '04_type', '05_aged')] + ['poster.png']
SEC = ['mound/%s.png' % n for n in ['00_sheet', '01_title', '02_surface'] +
       ['%02d_layer_%02d' % (3 + i, i) for i in range(len(LAYERS))] + ['%02d_notes' % (3 + len(LAYERS))]] + ['mound.png']

EPISODE = dict(
    chapter="Panchita, older than the pyramids",
    title="Older Than the Pyramids: Lima's Mummy Is 6,800 Years Old #shorts",
    description=("In 2018, archaeologists of San Marcos University (Jose Luis Fuentes Sadowski, Grupo Kuntur) found a "
                 "mummy nicknamed 'Panchita' in the La Florida temple mound in Lima, Peru. She was thought to be about "
                 "3,500 years old. New radiocarbon dating of her scalp tissue, published in Latin American Antiquity, "
                 "puts her at about 4800 BC - more than 3,000 years older than expected, older than Caral (the oldest "
                 "civilisation in the Americas) and older than Egypt's great pyramids. She lay about 1.2 m deep under a "
                 "stone fill, wrapped in at least five textiles from different periods, inside a Manchay temple built "
                 "thousands of years after her death. Her skull was deliberately shaped in childhood.\n\n"
                 "Proven: the radiocarbon date - about 4800 BC.\n"
                 "Debated: who reburied her in the temple, and why her skull was shaped.\n\n"
                 "Sources: Euronews, ANSA, Latin American Antiquity.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 10 Dec 2026.\n"
                 "(Discovery news, famous comparison)"),
    tags=['mummy', 'panchita', 'peru', 'lima', 'pyramids', 'caral', 'radiocarbon', 'archaeology', 'la florida',
          'discovery', 'news'],
    voice='bm_george',
    punch=0.08,
    say={'Caral': 'ka-RAL', 'Panchita': 'pan-CHEE-ta'},
    lines=["This mummy is older than the pyramids.",
           "Found in twenty eighteen in a temple mound in Lima, Peru, she was thought to be three thousand five hundred years old.",
           "Then a carbon test on her scalp: almost seven thousand years old. Older than anyone expected.",
           "Older than Caral, the oldest known civilization in the Americas. Older than the temple she lay in. Researchers think later people reburied her, wrapped in five cloths.",
           "Proven: her age. Debated: who reburied her, and why."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    plates=[dict(stages=A, show=[(0, 6)]),
            dict(stages=SEC, show=[(0, 2), ('L1+0.3', 5), ('L1:lima', 7), ('L2', 8)])],
    camera=[(0, 720, 1480, 2100), ('L0.end', 720, 1450, 2250),
            ('L1+0.1', 720, PH + 1180, 2300), ('L1:lima', 720, PH + 1150, 2100), ('L1.end', 720, PH + 1100, 1900),
            ('L2-0.1', 640, PH + 1000, 1250), ('L2:almost', 640, PH + 1000, 1150), ('L2.end', 640, PH + 1050, 1300),
            ('L3-0.1', 760, 1050, 1500), ('L3:older#2', 720, 1250, 2000), ('L3:researchers', 720, 1700, 1300),
            ('L3.end', 720, 1650, 1500),
            ('L4-0.1', 720, PH + 1280, 2560), ('END', 720, PH + 1280, 2560)],
    cards=[dict(at=0, until='L1-0.1', text='OLDER THAN THE PYRAMIDS', font='AlfaSlabOne-400', size=62, paper=(178, 30, 24),
                ink=(250, 246, 238), tape=False, x=540, y=150, rot=-2),
           dict(at='L2:almost', until='L3-0.1', text='c. 4800 BC', font='AlfaSlabOne-400', size=72,
                paper=(252, 250, 246), x=540, y=230, rot=2)],
    stamps=[dict(at='L4:proven', text='PROVEN', size=84, color=(30, 70, 52), x=300, y=900, rot=-5),
            dict(at='L4:debated', text='DEBATED', size=84, color=(160, 32, 24), x=780, y=1030, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
