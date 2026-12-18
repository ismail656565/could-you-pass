"""Myth Dug Up #044 (LEGEND PROVEN variant, "Everyone Said" skeleton + AGE-CONTRAST first frame) — Göbekli Tepe:
the textbook order was farming first, then towns, then monuments. On a hill in south-east Turkey, excavations from
1995 found giant carved T-shaped stone pillars put up by hunter-gatherers about 11,600 years ago.
Plates: a lab-notebook page with one huge pencil-drawn T-pillar (own design, schematic) carrying relief carvings of
a fox, a bull's head, a crane and snakes, plus label tape; and a notebook page with a vertical to-scale timeline
(Göbekli Tepe c. 9600 BC, Stonehenge c. 3000 BC, today) and a red-pen bracket over the gap. Objects only, no people.
Facts (UNESCO World Heritage List no. 1572 "Göbekli Tepe"; Deutsches Archäologisches Institut, "The Tepe
Telegrams", Part 1: A (Re-)Discovery 1994-1996; English Heritage "Building Stonehenge"):
- UNESCO: monumental round-oval and rectangular megalithic enclosures erected by groups of hunter-gatherers in the
  Pre-Pottery Neolithic, 9600-8200 BC; limestone T-shaped pillars up to 5.5 m tall, carved with wild animals in
  relief; probably used for social events / rituals (possibly funerary - not confirmed). Inscribed 2018.
- DAI: Klaus Schmidt (DAI) recognised the site in October 1994 (a 1963 survey had missed its importance);
  excavation began in 1995. Builders: "the last hunter-gatherers of southwest Asia". Pillar 2 shows a bull, a fox
  and a crane; Pillar 1 a net of snakes and a ram.
- English Heritage: the first monument at Stonehenge was built about 3000 BC (stone settings about 2500 BC).
- Computed from the sourced dates: 9600 BC = about 11,600 years ago; 9600 BC - 3000 BC = 6,600 years, so the
  pillars are more than 6,000 years older than the first Stonehenge.
- Debated: what the enclosures were used for (temple / ritual site vs. communal or domestic buildings).
Facts as of 18 Dec 2026."""
from pathlib import Path
import numpy as np
from notebook import Notebook, RED, HI
from core import polygon_mask

W, H = 1440, 2560
CX = 700
# the pillar (front face) and its side face, in page px
HEAD = [(290, 560), (1130, 560), (1130, 900), (290, 900)]
SHAFT = [(500, 900), (900, 900), (900, 2230), (500, 2230)]
DX, DY = 90, -55          # depth offset of the side faces


def face(poly):
    return np.array(poly, np.float32)


def paint_pillar(out):
    nb = Notebook(W, H, seed=441)
    nb.desk()
    nb.notebook(70, 150, 1370, 2470, margin=120)
    nb.stage('page')
    head, shaft = face(HEAD), face(SHAFT)
    # side faces (to the right) and top face
    head_side = face([(1130, 560), (1130 + DX, 560 + DY), (1130 + DX, 900 + DY), (1130, 900)])
    head_top = face([(290, 560), (290 + DX, 560 + DY), (1130 + DX, 560 + DY), (1130, 560)])
    shaft_side = face([(900, 900), (900 + DX, 900), (900 + DX, 2230 + DY), (900, 2230)])
    m_head, m_shaft = polygon_mask(H, W, head, ss=2), polygon_mask(H, W, shaft, ss=2)
    m_hs, m_ht = polygon_mask(H, W, head_side, ss=2), polygon_mask(H, W, head_top, ss=2)
    m_ss = polygon_mask(H, W, shaft_side, ss=2) * (1 - m_head)
    # earth at the foot of the pillar
    ground = polygon_mask(H, W, face([(190, 2150), (1250, 2150), (1250, 2400), (190, 2400)]), ss=2) * (1 - m_shaft)
    for poly in (head, shaft, head_side, head_top, shaft_side):
        nb.pencil(list(poly) + [poly[0]], width=5.0, pressure=1.0, smooth=False, colour='#1e2630')
    nb.stage('outline')
    # stone: light front, darker sides, dark top edge
    nb.hatch(m_head + m_shaft, angle=70, spacing=13, pressure=0.35, width=1.6)
    nb.hatch(m_hs + m_ss, angle=20, spacing=6, pressure=0.9, width=2.2, colour='#1e2630')
    nb.hatch(m_hs + m_ss, angle=-40, spacing=8, pressure=0.8, width=2.0, colour='#1e2630')
    nb.hatch(m_ht, angle=0, spacing=7, pressure=0.6, width=1.8)
    nb.hatch(ground, angle=35, spacing=7, pressure=0.85, width=2.0, colour='#3b2f25')
    nb.hatch(ground, angle=-55, spacing=11, pressure=0.6, width=1.8, colour='#3b2f25')
    rng = np.random.default_rng(44)
    for k in range(14):                                     # weathering cracks
        x, y = rng.uniform(520, 880), rng.uniform(940, 2150)
        pts = [(x, y)]
        for s in range(4):
            x, y = x + rng.uniform(-18, 18), y + rng.uniform(10, 30)
            pts.append((x, y))
        nb.pencil(pts, width=2.0, pressure=0.7)
    nb.stage('stone')
    # relief carvings: filled silhouettes in red-brown so they read from far away
    C = '#7a2a1c'

    def relief(poly):
        P = face(poly)
        m = polygon_mask(H, W, P, ss=2)
        nb.hatch(m, angle=40, spacing=4, pressure=1.0, width=2.6, colour=C)
        nb.hatch(m, angle=-50, spacing=5, pressure=1.0, width=2.4, colour=C)
        nb.pencil(list(P) + [P[0]], width=6.5, pressure=1.0, smooth=False, colour=C)

    def limb(pts, w=13):
        nb.pencil(pts, width=w, pressure=1.0, smooth=False, colour=C)
    # crane on the head: body, tail, long neck, head, beak, legs
    relief([(540, 815), (600, 770), (710, 750), (800, 760), (845, 790), (790, 818), (660, 830)])
    relief([(545, 812), (470, 845), (500, 815), (455, 818), (560, 790)])
    limb([(815, 770), (850, 700), (870, 640), (890, 612)], 16)
    relief([(870, 600), (915, 592), (930, 615), (890, 630)])
    limb([(925, 606), (1030, 650)], 8)
    limb([(660, 828), (645, 890)], 9); limb([(720, 826), (735, 890)], 9)
    # bull's head at the top of the shaft: face + two horns
    relief([(650, 990), (750, 990), (742, 1100), (718, 1165), (682, 1165), (658, 1100)])
    relief([(655, 1000), (600, 985), (560, 940), (552, 880), (585, 930), (625, 960), (660, 975)])
    relief([(745, 1000), (800, 985), (840, 940), (848, 880), (815, 930), (775, 960), (740, 975)])
    # fox leaping down the shaft (head left): body, head with two ears and snout, bushy tail, legs
    relief([(600, 1262), (700, 1240), (800, 1250), (850, 1282), (842, 1322), (760, 1334), (650, 1328), (592, 1302)])
    relief([(602, 1258), (588, 1192), (568, 1230), (546, 1196), (538, 1238), (476, 1270), (535, 1288), (594, 1304)])
    relief([(840, 1288), (878, 1300), (896, 1350), (884, 1392), (866, 1350), (838, 1322)])
    limb([(625, 1320), (592, 1425)]); limb([(665, 1326), (645, 1428)])
    limb([(775, 1328), (808, 1422)]); limb([(822, 1316), (862, 1402)])
    # snakes: wavy bodies running down the shaft, triangular heads
    for x in (575, 665, 755, 845):
        ys = np.linspace(1530, 2080, 50)
        pts = [(x + 26 * np.sin((y - 1530) / 55 + x), y) for y in ys]
        nb.pencil(pts, width=12, pressure=1.0, colour=C)
        relief([(pts[0][0] - 20, 1500), (pts[0][0] + 20, 1500), (pts[0][0], 1538)])
    nb.stage('carvings')
    # label tape (reveal of the place name)
    nb.label_tape('GÖBEKLI TEPE · TURKEY', 220, 330, size=50, rot=-1.5)
    nb.pen_arrow([(1150, 1180), (1060, 1260), (930, 1300)], width=5.0, head=24)
    nb.text('up to 5.5 m', 980, 1150, 52, colour=RED, font='sans_bold', rot=4)
    nb.stage('tape')
    nb.save(str(Path(out) / 'pillar.png'), stages_dir=str(Path(out) / 'pillar'))
    return ['pillar/%02d_%s.png' % (i, s[0]) for i, s in enumerate(nb.stages)] + ['pillar.png']


def ya(y_ago):
    """years ago -> page y on the timeline"""
    return 2250 - y_ago / 11600 * 1700


def paint_timeline(out):
    nb = Notebook(W, H, seed=442)
    nb.desk()
    nb.notebook(70, 150, 1370, 2470, margin=120)
    nb.text('WHAT CAME FIRST?', 260, 330, 84, font='sans_bold')
    nb.stage('page')
    AX = 360
    nb.rule(AX, ya(11600) - 40, AX, ya(0) + 20, width=5.0, pressure=0.95)
    for k in range(0, 12001, 2000):
        y = ya(k)
        if y < ya(11600) - 20: continue
        nb.rule(AX - 22, y, AX + 22, y, width=3.0, pressure=0.9)
        nb.text(f'{k:,}' if k else '0', AX - 40, y + 14, 34, font='sans', anchor='rs', colour='#3a4758')
    nb.text('years ago', AX - 40, ya(0) + 70, 32, font='sans', anchor='rs', colour='#3a4758')
    nb.text('TODAY', AX + 60, ya(0) + 22, 64, font='sans_bold')
    nb.stage('axis')
    # the textbook order on a sticky note
    f = nb.sticky(860, 1060, 600, 470, rot=2.5, colour='#f7e96b')
    nb.text('THE TEXTBOOK ORDER', *f.pt(40, 80), 44, rot=f.rot, font='sans_bold', colour='#3a4758')
    for k, w in enumerate(('1. FARMING', '2. TOWNS', '3. MONUMENTS')):
        nb.text(w, *f.pt(45, 185 + k * 105), 60, rot=f.rot, font='sans_bold')
    nb.stage('order')
    # Stonehenge: a small trilithon sketch + label
    y = ya(5000)
    nb.pencil([(AX, y), (AX + 50, y)], width=4, pressure=1.0)
    for x in (AX + 90, AX + 230):
        nb.pencil([(x, y + 90), (x, y - 70), (x + 50, y - 70), (x + 50, y + 90)], width=4.5, pressure=1.0, smooth=False)
        nb.hatch(polygon_mask(H, W, face([(x, y - 70), (x + 50, y - 70), (x + 50, y + 90), (x, y + 90)]), ss=2),
                 angle=60, spacing=7, pressure=0.7, width=1.6)
    nb.pencil([(AX + 70, y - 70), (AX + 300, y - 70), (AX + 300, y - 115), (AX + 70, y - 115), (AX + 70, y - 70)],
              width=4.5, pressure=1.0, smooth=False)
    nb.text('STONEHENGE', AX + 340, y - 20, 64, font='sans_bold')
    nb.text('first monument ~3000 BC', AX + 342, y + 40, 38, font='sans')
    nb.stage('stonehenge')
    # Göbekli Tepe: a small T-pillar + highlighted label
    y = ya(11600)
    nb.pencil([(AX, y), (AX + 50, y)], width=4, pressure=1.0)
    tp = face([(AX + 80, y - 80), (AX + 260, y - 80), (AX + 260, y - 20), (AX + 205, y - 20), (AX + 205, y + 140),
               (AX + 135, y + 140), (AX + 135, y - 20), (AX + 80, y - 20)])
    nb.pencil(list(tp) + [tp[0]], width=4.5, pressure=1.0, smooth=False)
    nb.hatch(polygon_mask(H, W, tp, ss=2), angle=60, spacing=7, pressure=0.7, width=1.6)
    nb.highlight(AX + 330, AX + 870, y - 40, h=70, alpha=1.0)
    nb.text('GÖBEKLI TEPE', AX + 340, y - 20, 64, font='sans_bold')
    nb.text('~9600 BC · hunter-gatherers', AX + 342, y + 40, 38, font='sans')
    nb.stage('gobekli')
    # the gap: red bracket + note
    y0, y1 = ya(11600) + 10, ya(5000) - 10
    nb.pen([(AX - 150, y0), (AX - 185, y0), (AX - 185, y1), (AX - 150, y1)], width=6.0, smooth=False)
    nb.text('6,600 YEARS', AX - 215, (y0 + y1) / 2 + 160, 64, colour=RED, font='sans_bold', rot=90)
    nb.pen_loop(AX + 600, ya(11600) + 10, 330, 120, rot=-2, width=6.0)
    nb.pen([f.pt(30, 160), f.pt(570, 440)], width=9.0, smooth=False)
    nb.pen([f.pt(570, 160), f.pt(30, 440)], width=9.0, smooth=False)
    nb.stage('gap')
    nb.save(str(Path(out) / 'timeline.png'), stages_dir=str(Path(out) / 'timeline'))
    return ['timeline/%02d_%s.png' % (i, s[0]) for i, s in enumerate(nb.stages)] + ['timeline.png']


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    return paint_pillar(out) + paint_timeline(out)


PH = 2560
A = ['pillar/%s.png' % s for s in ('00_page', '01_outline', '02_stone', '03_carvings', '04_tape')] + ['pillar.png']
B = ['timeline/%s.png' % s for s in ('00_page', '01_axis', '02_order', '03_stonehenge', '04_gobekli', '05_gap')] + ['timeline.png']

EPISODE = dict(
    chapter="Göbekli Tepe",
    title="Everyone Said Farmers Came First. Then Göbekli Tepe Was Dug. #shorts",
    description=("The textbook order went like this: first farming, then towns, then monuments. Stonehenge's first "
                 "monument is about 5,000 years old. Then, in 1995, the German Archaeological Institute under Klaus "
                 "Schmidt began digging a hill in south-east Turkey: Göbekli Tepe. Under it stood giant T-shaped "
                 "limestone pillars, up to 5.5 m tall, carved with foxes, bulls, cranes and snakes. They were put up "
                 "between about 9600 and 8200 BC - roughly 11,600 years ago - by groups of hunter-gatherers. That is "
                 "more than 6,000 years before the first Stonehenge.\n\n"
                 "Proven: hunter-gatherers built monuments before farming towns existed.\n"
                 "Debated: what the enclosures were for - temple, ritual meeting place, or something more domestic.\n\n"
                 "Sources: UNESCO World Heritage Centre, German Archaeological Institute (DAI), English Heritage.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 18 Dec 2026.\n"
                 "(Legend proven)"),
    tags=['gobekli tepe', 'göbekli tepe', 'oldest temple', 'stonehenge', 'neolithic', 'hunter-gatherers',
          'klaus schmidt', 'turkey', 'archaeology', 'ancient history', 'legend', 'history shorts'],
    voice='bm_george',
    punch=0.08,
    say={'Göbekli': 'Gur-beck-lee', 'Tepe': 'Teppeh'},
    lines=["Everyone said farmers built the first temples.",
           "First farming, then towns, then monuments. That was the textbook order. Stonehenge? About five thousand years old.",
           "Then, in nineteen ninety-five, researchers dug a hill in Turkey, Göbekli Tepe, and hit rings of giant stone pillars.",
           "Carved with foxes, bulls, cranes and snakes. Put up about eleven thousand six hundred years ago, by hunters and gatherers.",
           "Proven: hunters built monuments first. Debated: what they used them for."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    display=[(1, 'five', '5,000'), (1, 'thousand', ''), (2, 'nineteen', '1995,'), (2, 'ninety-five,', ''),
             (3, 'eleven', '11,600'), (3, 'thousand', ''), (3, 'six', ''), (3, 'hundred', '')],
    plates=[dict(stages=A, show=[(0, 3), ('L2:göbekli', 4)]),
            dict(stages=B, show=[(0, 1), ('L1-0.1', 2), ('L1:stonehenge', 3), ('L3:put', 4), ('L3:hunters', 5)])],
    camera=[(0, 720, 1300, 2000), ('L0.end', 720, 1250, 2300),
            ('L1-0.1', 720, PH + 1500, 2000), ('L1:stonehenge', 720, PH + 1400, 1900), ('L1.end', 720, PH + 1380, 1800),
            ('L2-0.1', 720, 1350, 2400), ('L2:göbekli', 720, 1000, 1700), ('L2:giant', 720, 1350, 2400),
            ('L2.end', 720, 1350, 2300),
            ('L3-0.1', 720, 1150, 1300), ('L3:bulls', 700, 1100, 1000), ('L3:snakes', 700, 1750, 1100),
            ('L3:put', 720, PH + 1250, 2100), ('L3:hunter', 720, PH + 1250, 2400), ('L3.end', 720, PH + 1280, 2560),
            ('L4-0.1', 720, 1280, 2560), ('L4:debated', 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1-0.1', text='11,600 YEARS OLD', font='AlfaSlabOne-400', size=88, paper=(24, 20, 18),
                ink=(229, 176, 57), tape=False, x=540, y=170, rot=-2),
           dict(at='L2:nineteen', until='L2:göbekli', text='1995', font='AlfaSlabOne-400', size=110,
                paper=(252, 250, 246), ink=(150, 34, 26), x=820, y=260, rot=3)],
    stamps=[dict(at='L1:textbook', until='L2-0.1', text='TEXTBOOK', size=80, color=(160, 32, 24), x=540, y=1720, rot=-6),
            dict(at='L4:proven', text='PROVEN', size=84, color=(30, 70, 52), x=300, y=1720, rot=-5),
            dict(at='L4:debated', text='DEBATED', size=84, color=(160, 32, 24), x=780, y=1830, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
