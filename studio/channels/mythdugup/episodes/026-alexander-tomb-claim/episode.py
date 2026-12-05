"""Myth Dug Up #026 (DISCOVERY NEWS #3) — a Greek mission in Alexandria claims a huge Ptolemaic foundation under the
Shallalat Gardens is part of the Sema, the lost royal tomb complex that held Alexander the Great.
Title pattern: discovery (old belief -> the claimed find), stamp PROVEN / DEBATED.
Plates: a two-colour wood-type poster with a generic Greek temple-tomb above ground and the deep foundation cut open
below it (letterpress), and a drafting sheet with the foundation plan, wall thickness and the timeline (blueprint).
Generic architecture only, no people, no statue likeness.
Facts (Egypt Ministry of Tourism and Antiquities announcement 24 Nov 2026; Greek Reporter 24 Nov 2026; Greek City Times
25 Nov 2026; ZME Science 2 Dec 2026 citing Live Science interviews with Robert Bianchi and Andrew Chugg):
- Calliope Limneos-Papakosta (Hellenic Research Institute of the Alexandrian Civilization) has excavated at the
  Shallalat Gardens in Alexandria since 2007; limestone foundations reached ~10 m down in 2016.
- Foundations ~41 x 37 m, ~2 m high, walls up to 6 m thick; a tunnel runs at least 30 m beneath the site.
- Coins and pottery placed in the foundations date the building to Ptolemy IV Philopator (late 3rd century BC);
  the ancient writer Zenobius says Philopator built a funerary monument for his ancestors and Alexander.
- Her paper (not peer reviewed) claims it is part of the Sema, with a central core left as a void that may have held a
  burial chamber. Egypt's ministry calls it consistent with a possible royal funerary monument of Ptolemy IV,
  preliminary, and does not name Alexander.
- No inscriptions, sarcophagi or human remains reported. Experts divided (Bianchi: "very strong case"; Chugg cautious).
- Alexander died in 323 BC aged 32; the site of his tomb has been unknown for centuries.
Facts as of 5 Dec 2026."""
from pathlib import Path
import numpy as np
from letterpress import Letterpress, RED, BLACK
from blueprint import Blueprint

W, H = 1440, 2560


def press(lp, name):
    lp.press(RED); lp.press(BLACK); lp.stage(name)


def paint_poster(out):
    lp = Letterpress(W, H, seed=261)
    lp.paper()
    lp.border(60, 60, W - 60, H - 60, weight=5)
    lp.stage('paper')
    cx, gnd = 720, 1260
    # temple-tomb above ground: steps, columns, entablature, pediment
    steps = np.zeros((H, W), np.float32)
    for k in range(3):
        steps = np.maximum(steps, lp.rect(cx - 560 + k * 40, gnd - 40 * (k + 1), cx + 560 - k * 40, gnd - 40 * k))
    cols = np.zeros((H, W), np.float32)
    for k in range(6):
        x = cx - 400 + k * 160
        cols = np.maximum(cols, lp.rect(x - 38, 900, x + 38, gnd - 120))
    ent = lp.rect(cx - 500, 830, cx + 500, 900)
    ped = lp.poly([(cx - 540, 830), (cx + 540, 830), (cx, 640)])
    temple = np.clip(steps + cols + ent + ped, 0, 1)
    lp.tint(temple, ink=RED)
    lp.key(temple, width=6, heavy=12)
    lp.hatch(cols, angle=90, spacing=14)
    press(lp, 'temple')
    # underground strata and the shaft
    soil = lp.rect(90, gnd, W - 90, 2140)
    shaft = lp.rect(cx - 70, gnd, cx + 70, 1720)
    lp.hatch(np.clip(soil - shaft, 0, 1), angle=20, spacing=16)
    lp.rule(80, W - 80, gnd, kind='double', weight=5)
    for y in (1450, 1640, 1960):
        lp.rule(110, W - 110, y, kind='single', weight=2)
    press(lp, 'ground')
    # the foundation block, thick walls, central void
    found = lp.rect(170, 1720, W - 170, 2060)
    void = lp.rect(cx - 230, 1790, cx + 230, 1990)
    walls = np.clip(found - void, 0, 1)
    lp.clear(np.clip(found + shaft, 0, 1), ink=BLACK)
    lp.tint(walls, ink=RED)
    lp.key(walls, width=6, heavy=12)
    lp.hatch(walls, angle=-35, spacing=22)
    lp.key(void, width=5, heavy=9)
    lp.type_line('?', cx - 70, cx + 70, 1965, 160, face='clarendon', ink=BLACK)
    lp.line([(cx - 120, gnd + 30), (cx - 120, 1700)], width=6, ink=RED)
    lp.text('10 M DOWN', 210, 1520, 64, face='gothic', ink=RED)
    press(lp, 'foundation')
    lp.type_line('ALEXANDER?', 120, W - 120, 480, 210, face='clarendon', ink=BLACK, shade=(8, 6, RED, 3))
    lp.type_line('A LOST ROYAL TOMB', 300, W - 300, 230, 80, face='gothic', ink=RED)
    lp.rule(140, W - 140, 560, kind='double', weight=4)
    press(lp, 'names')
    lp.type_line('41 x 37 METRES', 210, W - 210, 2260, 140, face='clarendon', ink=RED, shade=(9, 7, BLACK, 4))
    press(lp, 'size')
    lp.type_line('ALEXANDRIA  ·  EGYPT', 280, W - 280, 2410, 60, face='gothic', ink=BLACK)
    press(lp, 'place')
    lp.fold('h', 1280, depth=0.6); lp.tone_edges(); lp.foxing(n=90); lp.tack(110, 110); lp.tack(W - 110, 110)
    lp.stage('aged')
    lp.save(str(out / 'poster.png'), stages_dir=str(out / 'poster'))


def paint_sheet(out):
    bp = Blueprint(W, H, seed=2602)
    bp.border(50, 50, W - 50, H - 50, zones=(4, 8), size=18)
    bp.text('SHALLALAT GARDENS FOUNDATION', W / 2, 190, 50, 'ms', pen=2.2, spacing=0.2)
    bp.text('PLAN SKETCH, NOT TO SCALE', W / 2, 250, 26, 'ms')
    bp.stage('sheet')
    x0, y0, x1, y1 = 220, 400, 1220, 1300
    t = 150
    bp.box(x0, y0, x1, y1, 'heavy')
    bp.box(x0 + t, y0 + t, x1 - t, y1 - t, 'heavy')
    bp.dim((x0, y1), (x1, y1), 60, text='41 M', size=40)
    bp.dim((x1, y0), (x1, y1), -60, text='37 M', size=40)
    bp.stage('plan')
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    hole = [(x0 + t, y0 + t), (x1 - t, y0 + t), (x1 - t, y1 - t), (x0 + t, y1 - t)]
    bp.hatch([ring], angle=45, spacing=14, holes=[hole])
    bp.red([(x0, y0 + 60), (x0 + t, y0 + 60)], width=6)
    bp.red_text('6 M WALLS', x0 + 20, y0 - 20, 54)
    bp.red_text('VOID?', 720, 880, 120, anchor='ms', rot=-3)
    bp.stage('walls')
    x = 300
    rows = ((1520, '323 BC', 'ALEXANDER DIES, AGED 32'), (1700, 'LATE 200s BC', 'PTOLEMY IV: COINS IN FOUNDATION'),
            (1880, '2016', 'FOUNDATIONS FOUND 10 M DOWN'), (2060, '2026', 'PAPER: "PART OF HIS TOMB"'))
    bp.line([(x, 1460), (x, 2120)], 'thick')
    for (y, d, tx) in rows:
        bp.box(x - 18, y - 18, x + 18, y + 18, 'heavy')
        bp.text(d, x + 60, y - 6, 46, 'ls', pen=2.0)
        bp.text(tx, x + 60, y + 46, 34, 'ls', pen=1.6)
    bp.stage('timeline')
    bp.cloud([(180, 2250), (1260, 2250), (1260, 2440), (180, 2440)])
    bp.red_text('NO BONES.', 720, 2335, 60, anchor='ms')
    bp.red_text('NO INSCRIPTION.', 720, 2415, 60, anchor='ms')
    bp.stage('missing')
    bp.fold(xs=(720,), ys=(1280,), wear=0.7)
    bp.stain(1250, 1500, 70, 0.6)
    bp.save(str(out / 'sheet.png'), str(out / 'sheet'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_poster(out)
    paint_sheet(out)


PH = 2560
A = ['poster/%s.png' % n for n in ('00_paper', '01_temple', '02_ground', '03_foundation', '04_names', '05_size',
                                    '06_place', '07_aged', '08_final')]
B = ['sheet/%s.png' % n for n in ('00_sheet', '01_plan', '02_walls', '03_timeline', '04_missing', '05_final')]

EPISODE = dict(
    chapter="Alexander's lost tomb",
    title="Alexander's Lost Tomb? A Greek Team Says They Found It #shorts",
    description=("Where is Alexander the Great buried? For centuries, nobody has known. Now a Greek mission led by "
                 "archaeologist Calliope Limneos-Papakosta claims a huge foundation under the Shallalat Gardens in "
                 "Alexandria, Egypt, is part of the Sema - the royal tomb complex that once held Alexander. The limestone "
                 "foundations, reached about 10 m down, measure about 41 x 37 m with walls up to 6 m thick. Coins and pottery "
                 "placed in them date the building to King Ptolemy IV, who, according to the ancient writer Zenobius, built a "
                 "funerary monument for his ancestors and Alexander. Egypt's antiquities ministry calls it a possible royal "
                 "funerary monument of Ptolemy IV - preliminary, and without naming Alexander. The paper is not peer "
                 "reviewed, and no inscriptions, sarcophagi or human remains have been reported.\n\n"
                 "Proven: a massive Ptolemaic royal foundation in Alexandria.\n"
                 "Debated: whether it is Alexander's tomb - experts are divided.\n\n"
                 "Sources: Egypt Ministry of Tourism and Antiquities, Greek Reporter, Greek City Times, ZME Science / Live Science.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 5 Dec 2026.\n"
                 "(Discovery news #3)"),
    tags=['alexander the great', 'alexander the great tomb', 'alexandria', 'egypt', 'sema', 'ptolemy iv',
          'archaeology', 'lost tomb', 'discovery', 'ancient greece', 'news'],
    voice='bm_george',
    punch=0.08,
    lines=["Alexander's lost tomb may be found.",
           "For centuries, nobody knew where Alexander the Great was buried. Now a Greek team in Alexandria says: ten meters down, a foundation forty one by thirty seven meters.",
           "Walls up to six meters thick. Coins date it to King Ptolemy the Fourth, who reportedly built a tomb for Alexander.",
           "But the paper isn't peer reviewed. And there are no inscriptions, no coffin, no bones.",
           "Proven: a huge royal monument. Debated: whether Alexander ever lay inside."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    plates=[dict(stages=A, show=[(0, 3), ('L1', 4), ('L1:forty', 5), ('L1.end', 6)]),
            dict(stages=B, show=[(0, 1), ('L2', 2), ('L2:coins', 3), ('L3:and', 4)])],
    camera=[(0, 720, 1200, 2200), ('L0.end', 720, 1250, 2150),
            ('L1+0.1', 720, 1150, 2200), ('L1:now', 720, 1200, 2200), ('L1:ten', 720, 1700, 1500),
            ('L1:forty', 720, 1450, 2200), ('L1.end', 720, 1450, 2200),
            ('L2-0.1', 720, PH + 1050, 2100), ('L2:coins', 720, PH + 1560, 2000), ('L2.end', 720, PH + 1560, 2000),
            ('L3-0.1', 720, PH + 1800, 1500), ('L3:and', 720, PH + 1850, 1400), ('L3.end', 720, PH + 1850, 1400),
            ('L4-0.1', 720, 1280, 2560), ('L4:debated', 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1-0.1', text='NEW FIND', font='AlfaSlabOne-400', size=72, paper=(178, 30, 24), ink=(250, 246, 238),
                tape=False, x=540, y=95, rot=0),
           dict(at=0, until='L1-0.1', text="ALEXANDER'S TOMB?", font='AlfaSlabOne-400', size=84, paper=(252, 250, 246),
                x=540, y=300, rot=-2)],
    stamps=[dict(at='L4:proven', text='PROVEN', size=90, color=(30, 70, 52), x=330, y=760, rot=-6),
            dict(at='L4:debated', text='DEBATED', size=90, color=(160, 32, 24), x=700, y=1080, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
