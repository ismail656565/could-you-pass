"""Myth Dug Up #029 (DISCOVERY NEWS #5) — the real burial chamber of Pharaoh Sahura (5th Dynasty, ~4,400 years ago)
at Abusir, Egypt: the room long called his burial chamber turns out to be an antechamber; the real chamber lay behind
a doorway in its west wall.
Title pattern: discovery (Maya pattern: old belief -> what was found).
Plates: a two-colour wood-type poster with a huge cut-away pyramid, the "wrong" room and the hidden red chamber next
to it (letterpress), and the excavator's notebook plan of the chambers with the broken sarcophagus (kit.plan).
Generic shapes only, no people.
Facts (Archaeology News / archaeologymag.com 4 Dec 2026; Arkeonews 5 Dec 2026; paper: M. I. Khaled 2026, "The discovery
of the burial chamber of Sahura's pyramid at Abusir", Journal of Egyptian Archaeology, doi:10.1177/03075133261496303):
- Abusir Project led by Egyptologist Mohamed Ismail Khaled; work inside the pyramid since 2019 (eight storerooms
  reported 2023; a second, larger room found 2022).
- The central room long thought to be Sahura's burial chamber was an antechamber (mortar traces, masonry marks);
  the actual burial chamber lies behind a doorway in the antechamber's west wall.
- Chamber 8.85 x 3.65 m (~32.3 m2) — per Khaled the largest securely documented royal chamber of these pyramids
  (Userkaf 7.87 x 3.13 m; Pepi I, Merenre I, Pepi II ~24-25 m2).
- Basalt sarcophagus fragments: main chest piece 1.37 x 1.06 x 0.62 m found upside down; lid fragment; ~10 more
  fragments. Canopic chest pit 0.72 m. Chisel marks and a floor hole show looting.
- An ~80-ton limestone beam hung overhead; a ~7 m supporting wall had to be built.
- Uncertain: date/purpose of the floor hole; the "deliberately enlarged design" is Khaled's interpretation.
Facts as of 7 Dec 2026."""
from pathlib import Path
import numpy as np
from letterpress import Letterpress, RED, BLACK
import kit

W, H = 1440, 2560


def press(lp, name):
    lp.press(RED); lp.press(BLACK); lp.stage(name)


def paint_poster(out):
    lp = Letterpress(W, H, seed=291)
    lp.paper()
    lp.border(60, 60, W - 60, H - 60, weight=5)
    lp.stage('paper')
    apex, base_y, x0, x1 = (720, 560), 2050, 100, 1340
    pyr = lp.poly([apex, (x1, base_y), (x0, base_y)])
    lit = lp.poly([apex, (720, base_y), (x0, base_y)])
    lp.tint(pyr, ink=RED)
    lp.clear(pyr, ink=BLACK)
    lp.hatch(np.clip(pyr - lit, 0, 1), angle=35, spacing=11)
    lp.hatch(lit, angle=-35, spacing=22)
    for k in range(1, 9):                                    # stone courses
        y = 560 + k * (base_y - 560) / 9
        half = (y - 560) / (base_y - 560) * 620
        lp.line([(720 - half + 10, y), (720 + half - 10, y)], width=4, ink=BLACK)
    lp.line([(x0, base_y), (x1, base_y)], width=10, ink=BLACK)
    press(lp, 'pyramid')
    # the cut-away: corridor from the north face down to the antechamber (the "wrong room")
    cut = lp.rect(560, 1450, 1060, 1760)
    lp.clear(cut, ink=BLACK); lp.clear(cut, ink=RED)
    lp.solid(np.clip(lp.rect(546, 1436, 1074, 1774) - cut, 0, 1), ink=BLACK)
    corr = lp.poly([(1180, 1250), (1215, 1275), (1074, 1590), (1040, 1570)])
    lp.clear(corr, ink=BLACK); lp.clear(corr, ink=RED)
    lp.text('?', 810, 1700, 230, face='clarendon', ink=BLACK, anchor='ms')
    press(lp, 'room')
    # the real chamber behind the west wall
    real = lp.rect(170, 1450, 530, 1760)
    lp.clear(real, ink=BLACK)
    lp.solid(real, ink=RED)
    lp.solid(np.clip(lp.rect(156, 1436, 546, 1774) - real, 0, 1), ink=BLACK)
    lp.solid(lp.rect(230, 1610, 470, 1700), ink=BLACK)     # the sarcophagus
    lp.clear(lp.rect(524, 1560, 552, 1700), ink=BLACK)     # the doorway
    press(lp, 'chamber')
    lp.type_line('NEW FIND', 330, W - 330, 230, 90, face='gothic', ink=RED)
    lp.type_line('THE WRONG ROOM', 120, W - 120, 440, 150, face='clarendon', ink=BLACK, shade=(8, 6, RED, 3))
    press(lp, 'names')
    lp.type_line('4,400 YEARS', 220, W - 220, 2280, 160, face='clarendon', ink=RED, shade=(9, 7, BLACK, 4))
    lp.type_line('ABUSIR  ·  EGYPT', 330, W - 330, 2420, 64, face='gothic', ink=BLACK)
    press(lp, 'date')
    lp.fold('h', 1280, depth=0.4); lp.tone_edges(); lp.foxing(n=70); lp.tack(110, 110); lp.tack(W - 110, 110)
    lp.stage('aged')
    lp.save(str(out / 'poster.png'), stages_dir=str(out / 'poster'))


def paint_plan(out):
    rooms = [(170, 900, 640, 1260),                 # 0 burial chamber (west)
             (700, 900, 1080, 1260),                # 1 antechamber
             (1080, 1040, 1270, 1120),              # 2 passage east
             (840, 1260, 920, 1700)]                # 3 corridor north
    rooms += [(900 + (k % 2) * 180, 1720 + (k // 2) * 120, 1060 + (k % 2) * 180, 1820 + (k // 2) * 120) for k in range(8)]

    def extra(c):
        # the broken basalt sarcophagus, upside down, + scattered fragments
        for p, q in (((260, 1100), (500, 1100)), ((500, 1100), (500, 1200)), ((500, 1200), (260, 1200)), ((260, 1200), (260, 1100))):
            c.quill([p, q], width=4.0)
        c.hatch(c.poly_mask([(262, 1102), (498, 1102), (498, 1198), (262, 1198)]), shade=0.2, angle=20, spacing=6)
        for (x, y) in ((330, 980), (420, 1010), (560, 1000), (760, 1000), (860, 1120), (980, 980)):
            c.hatch(c.poly_mask([(x, y), (x + 34, y + 8), (x + 26, y + 34), (x - 4, y + 26)]), shade=0.2, angle=60, spacing=5)
        c.sanguines([[(140, 870), (670, 870), (670, 1290), (140, 1290), (140, 870)]], width=5.0)
        c.arrow([(640, 1400), (560, 1290)], width=2.4, head=18)

    return kit.plan(out, 'plan', 'SAHURA', 'Abusir, pyramid chambers — notes 2026', rooms, seed=2902,
                    red=(0,), hatch_rooms=(),
                    labels=[('REAL CHAMBER', 180, 850, 62), ('8.85 m long', 250, 1060, 48),
                            ('ANTECHAMBER', 710, 850, 52), ('the old "burial chamber"', 600, 1470, 42),
                            ('broken sarcophagus', 170, 1350, 50), ('8 storerooms', 880, 2150, 44)],
                    scale_text='0      2      4 m', box=(150, 820, 1290, 2180), extra=extra)


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_poster(out)
    paint_plan(out)


PH = 2560
B = ['plan/00_sheet.png', 'plan/01_title.png', 'plan/02_grid.png'] + ['plan/%02d_rooms_%02d.png' % (3 + k, i) for k, i in enumerate([2, 5, 8, 11])] + ['plan/07_notes.png', 'plan.png']
A = ['poster/%s.png' % n for n in ('00_paper', '01_pyramid', '02_room', '03_chamber', '04_names', '05_date', '06_aged', '07_final')]

EPISODE = dict(
    chapter='The chamber behind the wall',
    title="They Had the Wrong Room. The Pharaoh's Chamber Was Next Door #shorts",
    description=("Inside the ~4,400-year-old pyramid of Pharaoh Sahura at Abusir, Egypt, the room long thought to be his burial "
                 "chamber turned out to be an antechamber. The real burial chamber lay behind a doorway in its west wall, "
                 "reports Egyptologist Mohamed Ismail Khaled, director of the Abusir Project, in the Journal of Egyptian "
                 "Archaeology. It measures 8.85 x 3.65 metres - by his count the largest securely documented royal chamber of "
                 "these pyramids. Inside: fragments of a basalt sarcophagus (the main piece found upside down), a canopic "
                 "chest pit, and chisel marks left by ancient robbers. To work safely, the team had to build a ~7 m wall under "
                 "an ~80-ton limestone beam.\n\n"
                 "Proven: the hidden chamber, its size, the broken sarcophagus.\n"
                 "Debated: why it was built so large, and when the robbers came.\n\n"
                 "Sources: Journal of Egyptian Archaeology (Khaled 2026), Archaeology News, Arkeonews.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 7 Dec 2026.\n"
                 "(Discovery news #5, Maya pattern)"),
    tags=['sahura', 'pyramid', 'abusir', 'egypt', 'pharaoh', 'burial chamber', 'egyptology', 'archaeology',
          'discovery', 'news', 'ancient egypt'],
    voice='bm_george',
    punch=0.08,
    say={'Sahura': 'Sah-hoo-rah', "Sahura's": "Sah-hoo-rah's", 'Khaled': 'Kha-led'},
    lines=["Experts had the wrong room.",
           "Inside Pharaoh Sahura's pyramid, about forty-four centuries old, the room long called his burial chamber was only an antechamber. The real one was behind its west wall.",
           "Egyptologist Mohamed Ismail Khaled has now published it: almost nine metres long, bigger than the chambers of later kings.",
           "Inside: pieces of a smashed basalt sarcophagus, and chisel marks. Robbers got there first.",
           "Proven: the hidden chamber and the broken coffin. Debated: why Sahura's builders made it so big."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    plates=[dict(stages=A, show=[(0, 2), ('L1:real', 3), ('L4', 6)]),
            dict(stages=B, show=[(0, 8)])],
    camera=[(0, 720, 1500, 1500), ('L0.end', 720, 1500, 1650),
            ('L1+0.1', 720, 1280, 2560), ('L1:antechamber', 810, 1600, 1300), ('L1:real', 430, 1600, 1300),
            ('L1.end', 560, 1600, 1500),
            ('L2-0.1', 720, PH + 1250, 2100), ('L2:nine', 620, PH + 1150, 1800), ('L2:later', 720, PH + 1300, 2000),
            ('L2.end', 720, PH + 1300, 2050),
            ('L3-0.1', 720, PH + 1180, 1750), ('L3:chisel', 720, PH + 1200, 1850), ('L3:robbers', 720, PH + 1350, 1900),
            ('L3.end', 720, PH + 1350, 1950),
            ('L4-0.1', 720, 1280, 2560), ('L4:debated', 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1-0.1', text='NEW FIND', font='AlfaSlabOne-400', size=72, paper=(178, 30, 24), ink=(250, 246, 238),
                tape=False, x=540, y=230, rot=0),
           dict(at=0, until='L1-0.1', text='WRONG ROOM', font='AlfaSlabOne-400', size=84, paper=(252, 250, 246),
                x=540, y=370, rot=-2)],
    stamps=[dict(at='L4:proven', text='PROVEN', size=84, color=(30, 70, 52), x=300, y=640, rot=-5),
            dict(at='L4:debated', text='DEBATED', size=84, color=(160, 32, 24), x=790, y=1120, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
