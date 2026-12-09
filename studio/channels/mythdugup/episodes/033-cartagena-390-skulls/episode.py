"""Myth Dug Up #033 (DISCOVERY NEWS #7) — a pit with about 390 human skulls and 22 horses found under the Roman
amphitheatre of Cartagena (ancient Carthago Nova / New Carthage), Spain, dated to the Second Punic War era.
Title pattern: discovery ("[old belief / known place]. [what lay under it + number]").
Plates: a two-colour wood-type poster with a Roman arcade and one huge generic skull (letterpress), and a
cut-and-paste collage with a halftone print of a pit of skulls, a horse skull and a coin (newscollage).
Generic objects only, no people, not a copy of the real photos.
Facts (Cartagena City Council statement 2 Dec 2026; Live Science; Euronews 3 Dec 2026; The Olive Press 3 Dec 2026;
Ara 3 Dec 2026; Archaeology Magazine 7 Dec 2026):
- Pit about 5 x 4 m under the Roman amphitheatre of Cartagena, three layers of bones: ~390 human skulls,
  22 horses (mostly skulls), some limb bones and animal bones. Excavation since June 2026.
- Directed by Jose Miguel Noguera Celdran (University of Murcia); skeleton analysis led by Maria Haber Uriarte.
- Dating: pottery late 3rd - early 2nd century BC; a Carthaginian coin minted 220-215 BC; radiocarbon of the horse
  bones fits the Second Punic War. Human bones not yet radiocarbon-dated.
- Initial analysis: mostly men aged 20-35; two populations with distinct traits (possibly Romans and Carthaginians);
  no clear signs of decapitation yet. DNA samples going to the Max Planck Institute (Leipzig).
- Hypotheses: Scipio's capture of New Carthage in 209 BC, or the punishment of mutinous Roman troops in 206 BC.
  Noguera: "an episode of immense violence". Mayor Noelia Arroyo: a "buried army".
Facts as of 9 Dec 2026."""
from pathlib import Path
import numpy as np
from letterpress import Letterpress, RED, BLACK
from newscollage import NewsCollage, Photo, RED as NRED, MUSTARD

W, H = 1440, 2560


def press(lp, name):
    lp.press(RED); lp.press(BLACK); lp.stage(name)


def paint_poster(out):
    lp = Letterpress(W, H, seed=331)
    lp.paper()
    lp.border(60, 60, W - 60, H - 60, weight=5)
    lp.stage('paper')
    # Roman arcade (amphitheatre wall) across the upper sheet
    wall = lp.rect(120, 660, W - 120, 1010)
    holes = np.zeros((H, W), np.float32)
    for i in range(6):
        x0 = 170 + i * 190
        holes = np.maximum(holes, lp.rect(x0, 790, x0 + 120, 1010))
        holes = np.maximum(holes, lp.ellipse(x0 + 60, 790, 60, 60))
    arc = np.clip(wall - holes, 0, 1)
    lp.tint(arc, ink=RED)
    lp.hatch(arc, angle=0, spacing=14)
    lp.key(arc, width=4, heavy=8)
    lp.solid(lp.rect(110, 1010, W - 110, 1030), ink=BLACK)
    press(lp, 'arena')
    # one huge skull below the arena floor
    cran = lp.ellipse(720, 1450, 420, 390)
    jaw = lp.poly([(420, 1560), (1020, 1560), (930, 1990), (510, 1990)])
    eyes = lp.ellipse(560, 1600, 120, 105) + lp.ellipse(880, 1600, 120, 105)
    nose = lp.poly([(720, 1690), (660, 1820), (780, 1820)])
    mouth = lp.rect(560, 1885, 880, 1905)
    skull = np.clip(np.clip(cran + jaw, 0, 1) - eyes - nose - mouth, 0, 1)
    lp.tint(skull, ink=RED, grow=0.0)
    lp.clear(skull, ink=BLACK)
    lp.hatch(skull * lp.ramp((600, 1200), (1100, 2000)), angle=35, spacing=11)
    lp.key(skull, width=7, heavy=13)
    lp.solid(np.clip(eyes + nose, 0, 1), ink=BLACK)
    for x in range(590, 870, 40):
        lp.line([(x, 1915), (x, 1975)], width=6, ink=BLACK)
    lp.line([(720, 1080), (760, 1200), (700, 1300)], width=6, ink=BLACK)      # crack
    press(lp, 'skull')
    lp.type_line('NEW FIND', 330, W - 330, 250, 90, face='gothic', ink=RED)
    lp.type_line('UNDER THE ARENA', 130, W - 130, 520, 150, face='clarendon', ink=BLACK, shade=(8, 6, RED, 3))
    lp.rule(140, W - 140, 590, kind='double', weight=4)
    press(lp, 'names')
    lp.type_line('390 SKULLS', 200, W - 200, 2290, 170, face='clarendon', ink=RED, shade=(9, 7, BLACK, 4))
    lp.type_line('CARTAGENA  ·  SPAIN', 260, W - 260, 2430, 60, face='gothic', ink=BLACK)
    press(lp, 'place')
    lp.fold('h', 1280, depth=0.4); lp.tone_edges(); lp.foxing(n=70); lp.tack(110, 110); lp.tack(W - 110, 110)
    lp.stage('aged')
    lp.save(str(out / 'poster.png'), stages_dir=str(out / 'poster'))


def pit_photo():
    p = Photo(1100, 900, seed=332)
    rng = np.random.default_rng(7)
    pts = []
    for row in range(5):
        for col in range(6):
            x = 110 + col * 175 + (60 if row % 2 else 0) + rng.uniform(-20, 20)
            y = 120 + row * 150 + rng.uniform(-15, 15)
            if x < 1040:
                pts.append((x, y))
    for (x, y) in pts:
        p.dome(x, y, 72, 64, z=2, albedo=0.86, gloss=0.3)
        p.disc(x - 27, y + 4, 20, z=40, height=1, albedo=0.04)
        p.disc(x + 27, y + 4, 20, z=40, height=1, albedo=0.04)
        p.poly([(x, y + 26), (x - 9, y + 42), (x + 9, y + 42)], z=40, height=1, albedo=0.04)
        p.poly([(x - 30, y + 52), (x + 30, y + 52), (x + 30, y + 57), (x - 30, y + 57)], z=40, height=1, albedo=0.1)
    # a long horse skull across the front
    p.dome(560, 800, 260, 62, z=30, rot=-6, albedo=0.8, gloss=0.3)
    p.disc(400, 790, 22, z=80, height=1, albedo=0.06)
    # the coin
    p.disc(960, 800, 70, z=40, height=8, bevel=5, albedo=0.6, metal=0.9, gloss=0.5, turned=1.0)
    p.glare(300, 200, 20, 120, 200, 260, strength=0.3)
    return p


def paint_collage(out):
    nc = NewsCollage(W, H, seed=3302)
    nc.board()
    for (w, h, x, y, r, sides) in ((980, 1200, 450, 700, -4, 'rb'), (900, 1250, 1020, 1600, 5, 'lt'), (900, 900, 430, 2150, -2, 'rt')):
        sh = nc.newsprint(w, h, columns=3); sh.tear(sides); nc.paste(sh, x, y, rot=r)
    nc.stage('board')
    nc.disc(720, 1300, 700, NRED)
    sh = nc.print_photo(pit_photo()); sh.cut_rect(snip=0.3); nc.paste(sh, 720, 1300, rot=-3)
    nc.stage('pit')
    nc.ransom('390 SKULLS', 260, 430, 130, rot=3)
    nc.ransom('22 HORSES', 300, 620, 96, rot=-2)
    nc.tape(240, 320, 200, rot=-12)
    nc.stage('words')
    nc.label('MEN AGED 20-35', 340, 1980, 70, face='typewriter_bold', block=MUSTARD, rot=2)
    nc.label('COIN: 220-215 BC', 340, 2140, 62, face='typewriter_bold', rot=-3)
    nc.stage('labels')
    nc.stamp(1080, 2380, [('209 BC?', 70)], rot=-8)
    nc.stage('stamp')
    nc.save(str(out / 'collage.png'), stages_dir=str(out / 'collage'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_poster(out)
    paint_collage(out)


PH = 2560
A = ['poster/%s.png' % n for n in ('00_paper', '01_arena', '02_skull', '03_names', '04_place', '05_aged', '06_final')]
B = ['collage/%s.png' % n for n in ('00_board', '01_pit', '02_words', '03_labels', '04_stamp', '05_final')]

EPISODE = dict(
    chapter='The pit under the arena',
    title="Romans Built an Arena Here. 390 Skulls Lay Underneath. #shorts",
    description=("Under the Roman amphitheatre of Cartagena in south-east Spain - the city Carthage founded as New Carthage - "
                 "archaeologists of the University of Murcia found a pit about 5 x 4 m holding roughly 390 human skulls and 22 "
                 "horses. Pottery, a Carthaginian coin minted 220-215 BC and radiocarbon dates of the horse bones point to the "
                 "Second Punic War. Most of the dead were men aged about 20 to 35. The leading ideas: victims of Scipio's capture "
                 "of the city in 209 BC, or Roman mutineers punished in 206 BC. DNA tests in Leipzig and radiocarbon dates of the "
                 "human bones are still to come.\n\n"
                 "Proven: the pit, about 390 skulls, 22 horses, and Punic-War-era pottery, coin and horse dates.\n"
                 "Debated: who the dead were, and whether they died in 209 BC or after the 206 BC mutiny.\n\n"
                 "Sources: Cartagena City Council statement, Live Science, Euronews, The Olive Press, Archaeology Magazine.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 9 Dec 2026.\n"
                 "(Discovery news #7, famous name + number)"),
    tags=['cartagena', 'punic wars', 'scipio', 'carthage', 'new carthage', 'roman amphitheatre', 'skulls',
          'archaeology', 'spain', 'discovery', 'news'],
    voice='bm_george',
    punch=0.08,
    say={'Cartagena': 'Car-ta-hay-na', 'Scipio': 'Skip-ee-oh', 'Carthaginian': 'Car-tha-jinn-ee-an'},
    lines=["Under a Roman arena: a pit of skulls.",
           "Nearly four hundred human skulls, and twenty-two horses, under the arena of Cartagena in Spain, once called New Carthage.",
           "Most were young men, twenty to thirty-five. A Carthaginian coin and the pottery point to the Second Punic War.",
           "The leading idea: Scipio storming the city in two hundred and nine B.C. Or his own mutinous soldiers, punished later.",
           "Proven: the pit, the skulls, the coin from the war. Debated: who these men were, and why they died."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    plates=[dict(stages=A, show=[(0, 2), ('L1', 5), ('L4', 6)]),
            dict(stages=B, show=[(0, 1), ('L1:twenty', 2), ('L2-0.1', 3), ('L3:scipio', 4)])],
    camera=[(0, 720, 1500, 1500), ('L0.end', 720, 1560, 1650),
            ('L1+0.1', 720, PH + 1250, 1900), ('L1:twenty', 720, PH + 900, 1500), ('L1:arena', 720, 900, 1300),
            ('L1.end', 720, 1000, 1400),
            ('L2-0.1', 720, PH + 2000, 1300), ('L2:carthaginian', 720, PH + 2050, 1250), ('L2:second', 720, PH + 1400, 2100),
            ('L2.end', 720, PH + 1400, 2150),
            ('L3-0.1', 720, 1300, 2500), ('L3:scipio', 720, PH + 2100, 1400), ('L3:mutinous', 720, 1450, 1300),
            ('L3.end', 720, 1450, 1350),
            ('L4-0.1', 720, 1280, 2560), ('L4:debated', 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1-0.1', text='NEW FIND', font='AlfaSlabOne-400', size=72, paper=(178, 30, 24), ink=(250, 246, 238),
                tape=False, x=540, y=230, rot=0),
           dict(at=0, until='L1-0.1', text='UNDER THE ARENA', font='AlfaSlabOne-400', size=64, paper=(252, 250, 246),
                x=540, y=360, rot=-2)],
    stamps=[dict(at='L4:proven', text='PROVEN', size=84, color=(30, 70, 52), x=300, y=700, rot=-5),
            dict(at='L4:debated', text='DEBATED', size=84, color=(160, 32, 24), x=800, y=760, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
