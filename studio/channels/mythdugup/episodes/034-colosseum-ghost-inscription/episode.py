"""Myth Dug Up #034 (DISCOVERY NEWS #8) — laser scans of the Colosseum's "ghost inscription" (the peg holes of lost
bronze letters on a marble block) suggest a new reading: the arena and Emperor Domitian instead of "built from the
spoils of war".
Title pattern: discovery with a famous name ("[the famous thing's lost part]. [what the new scan reads]").
Plates: a two-colour wood-type poster with a generic three-tier arena facade and a huge marble block full of peg
holes (letterpress), and a cut-and-paste collage with a halftone print of a scanner arm over the holed stone
(newscollage). Buildings/objects only, no people.
Facts (University of Warwick press release 3 Dec 2026; EurekAlert; Gizmodo 2 Dec 2026; Greek Reporter 3 Dec 2026;
Archaeology Magazine / archaeologymag.com Dec 2026; HeritageDaily 4 Dec 2026; Focus.it):
- A marble block of the Colosseum (Flavian amphitheatre) carries the fixing holes of a lost bronze-letter
  inscription; a later inscription was carved over it and 5th-century alterations removed up to half of the holes.
- 1990s reconstruction by epigraphist Geza Alfoldy (1995): the building was paid for "ex manubiis" (from the spoils
  of war), widely linked to Titus's capture of Jerusalem.
- Warwick team (Alison Cooley, Mark Williams, Paula Wilson, Mike Donnelly): high-resolution 3D laser scanner on a
  portable measuring arm, points 0.035 mm apart; some holes only ~1 mm deep.
- Proposed reading: "harenam" (arena) instead of "manubiis", and "Domitianus Augustus" - possibly celebrating
  Domitian's remodelling of the arena. Published in the Journal of Roman Archaeology (30 Nov 2026).
- Cooley: "We may never be able to establish the original wording with certainty"; the Domitian reading is
  presented as "just as likely", not confirmed.
Facts as of 9 Dec 2026."""
from pathlib import Path
import numpy as np
from letterpress import Letterpress, RED, BLACK
from newscollage import NewsCollage, Photo, RED as NRED, MUSTARD

W, H = 1440, 2560


def press(lp, name):
    lp.press(RED); lp.press(BLACK); lp.stage(name)


def holes_xy():
    rng = np.random.default_rng(34)
    pts = []
    for row, y in enumerate((1700, 1830, 1960)):
        x = 230
        while x < 1210:
            for _ in range(int(rng.integers(2, 4))):
                pts.append((x + rng.uniform(-6, 6), y + rng.uniform(-30, 30)))
                x += rng.uniform(26, 44)
            x += rng.uniform(30, 60)
    return pts


def paint_poster(out):
    lp = Letterpress(W, H, seed=341)
    lp.paper()
    lp.border(60, 60, W - 60, H - 60, weight=5)
    lp.stage('paper')
    # three-tier arena facade
    tiers = [(700, 940), (950, 1190), (1200, 1440)]
    facade = np.zeros((H, W), np.float32)
    for k, (y0, y1) in enumerate(tiers):
        band = lp.rect(130, y0, W - 130, y1)
        holes = np.zeros((H, W), np.float32)
        for i in range(6):
            x0 = 175 + i * 185
            holes = np.maximum(holes, lp.rect(x0, y0 + 90, x0 + 110, y1 - 10))
            holes = np.maximum(holes, lp.ellipse(x0 + 55, y0 + 90, 55, 55))
        facade = np.maximum(facade, np.clip(band - holes, 0, 1))
    attic = lp.rect(130, 620, W - 130, 690)
    facade = np.clip(facade + attic, 0, 1)
    lp.tint(facade, ink=RED)
    lp.hatch(facade, angle=0, spacing=14)
    lp.key(facade, width=4, heavy=8)
    for y in (695, 945, 1195, 1445):
        lp.solid(lp.rect(120, y - 6, W - 120, y + 6), ink=BLACK)
    press(lp, 'arena')
    # the marble block with the peg holes of the lost bronze letters
    block = lp.rect(150, 1560, W - 150, 2110)
    lp.tint(block, ink=RED, grow=0.0)
    lp.clear(block, ink=BLACK)
    lp.hatch(block * lp.ramp((150, 1560), (1290, 2110)), angle=60, spacing=13)
    lp.key(block, width=7, heavy=12)
    press(lp, 'block')
    m = np.zeros((H, W), np.float32)
    for (x, y) in holes_xy():
        m = np.maximum(m, lp.ellipse(x, y, 9, 9))
    lp.solid(m, ink=BLACK)
    press(lp, 'holes')
    lp.type_line('NEW SCAN', 330, W - 330, 250, 90, face='gothic', ink=RED)
    lp.type_line('MISSING LETTERS', 130, W - 130, 520, 150, face='clarendon', ink=BLACK, shade=(8, 6, RED, 3))
    lp.rule(140, W - 140, 590, kind='double', weight=4)
    press(lp, 'names')
    lp.type_line('DOMITIAN?', 230, W - 230, 2310, 170, face='clarendon', ink=RED, shade=(9, 7, BLACK, 4))
    lp.type_line('COLOSSEUM  ·  ROME', 260, W - 260, 2440, 60, face='gothic', ink=BLACK)
    press(lp, 'place')
    lp.fold('h', 1280, depth=0.4); lp.tone_edges(); lp.foxing(n=70); lp.tack(110, 110); lp.tack(W - 110, 110)
    lp.stage('aged')
    lp.save(str(out / 'poster.png'), stages_dir=str(out / 'poster'))


def scan_photo():
    p = Photo(1100, 900, seed=342)
    # the stone slab
    p.poly([(40, 380), (1060, 380), (1060, 860), (40, 860)], z=2, height=14, bevel=6, albedo=0.82, metal=0.0, gloss=0.2)
    rng = np.random.default_rng(5)
    for row, y in enumerate((470, 600, 730)):
        x = 90
        while x < 1020:
            for _ in range(int(rng.integers(2, 4))):
                p.disc(x, y + rng.uniform(-20, 20), 10, z=40, height=1, albedo=0.04)
                x += rng.uniform(22, 36)
            x += rng.uniform(26, 50)
    # the measuring arm with the scanner head
    p.disc(900, 120, 70, z=30, height=20, albedo=0.25, metal=0.8, gloss=0.5)
    p.rod((900, 120), (650, 250), 26, z=60, albedo=0.6, metal=0.9)
    p.disc(650, 250, 40, z=70, height=12, albedo=0.3, metal=0.8, gloss=0.5)
    p.rod((650, 250), (520, 420), 22, z=80, albedo=0.6, metal=0.9)
    p.poly([(470, 400), (570, 400), (580, 470), (460, 470)], z=90, height=16, albedo=0.15, metal=0.5, gloss=0.6)
    p.glare(520, 440, 10, 90, 200, 340, strength=0.35)
    return p


def paint_collage(out):
    nc = NewsCollage(W, H, seed=3402)
    nc.board()
    for (w, h, x, y, r, sides) in ((980, 1200, 450, 700, -4, 'rb'), (900, 1250, 1020, 1600, 5, 'lt'), (900, 900, 430, 2150, -2, 'rt')):
        sh = nc.newsprint(w, h, columns=3); sh.tear(sides); nc.paste(sh, x, y, rot=r)
    nc.stage('board')
    nc.disc(720, 1300, 700, NRED)
    sh = nc.print_photo(scan_photo()); sh.cut_rect(snip=0.3); nc.paste(sh, 720, 1300, rot=-3)
    nc.stage('scan')
    nc.ransom('LASER SCAN', 260, 430, 130, rot=3)
    nc.ransom('0.035 MM', 330, 620, 100, rot=-2)
    nc.tape(240, 320, 200, rot=-12)
    nc.stage('words')
    nc.label('1995: WAR LOOT', 390, 1980, 70, face='typewriter_bold', rot=2)
    nc.label('2026: THE ARENA', 390, 2140, 70, face='typewriter_bold', block=MUSTARD, rot=-3)
    nc.stage('labels')
    nc.stamp(1080, 2380, [('DOMITIAN?', 64)], rot=-8)
    nc.stage('stamp')
    nc.save(str(out / 'collage.png'), stages_dir=str(out / 'collage'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_poster(out)
    paint_collage(out)


PH = 2560
A = ['poster/%s.png' % n for n in ('00_paper', '01_arena', '02_block', '03_holes', '04_names', '05_place', '06_aged', '07_final')]
B = ['collage/%s.png' % n for n in ('00_board', '01_scan', '02_words', '03_labels', '04_stamp', '05_final')]

EPISODE = dict(
    chapter="The Colosseum's lost letters",
    title="The Colosseum's Missing Letters. Laser Scans Read a New Name. #shorts",
    description=("A marble block of Rome's Colosseum still shows the peg holes of a lost bronze-letter inscription. Since a 1995 "
                 "reconstruction by epigraphist Geza Alfoldy, it has usually been read as saying the amphitheatre was built "
                 "'ex manubiis' - from the spoils of war, often linked to the sack of Jerusalem. A University of Warwick team has "
                 "now scanned the stone with a 3D laser scanner (points 0.035 mm apart). In the Journal of Roman Archaeology they "
                 "propose 'harenam' (the arena) and the name of Emperor Domitian - possibly celebrating his remodelling of the "
                 "arena. Up to half of the holes were lost in 5th-century alterations, and the team itself says the original "
                 "wording may never be known for certain.\n\n"
                 "Proven: the peg holes and the new high-resolution scan.\n"
                 "Debated: what the lost letters said - war spoils, or Domitian and the arena.\n\n"
                 "Sources: University of Warwick press release, Journal of Roman Archaeology, Gizmodo, Greek Reporter, "
                 "HeritageDaily.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 9 Dec 2026.\n"
                 "(Discovery news #8, famous name)"),
    tags=['colosseum', 'rome', 'domitian', 'vespasian', 'inscription', 'laser scan', 'roman empire',
          'archaeology', 'university of warwick', 'discovery', 'news'],
    voice='bm_george',
    punch=0.08,
    say={'Domitian': 'Doh-MISH-ee-un', 'Colosseum': 'Colla-see-um'},
    lines=["The Colosseum's oldest words are missing.",
           "Only the peg holes of lost bronze letters remain. Since nineteen ninety-five, experts read them as: built from the spoils of war.",
           "Now Warwick researchers scanned the stone with a laser, measuring points less than a twentieth of a millimeter apart.",
           "The new reading: not war loot, but the arena itself, remodelled by the emperor Domitian.",
           "Proven: the holes and the scan. Debated: the words. Even the team says we may never know for sure."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    plates=[dict(stages=A, show=[(0, 3), ('L1', 4), ('L3', 6), ('L4', 7)]),
            dict(stages=B, show=[(0, 1), ('L2:laser', 2), ('L3', 4)])],
    camera=[(0, 720, 1400, 1500), ('L0.end', 720, 1420, 1650),
            ('L1+0.1', 720, 1830, 900), ('L1:since', 720, 1500, 1400), ('L1:spoils', 720, 1700, 1600),
            ('L1.end', 720, 1700, 1650),
            ('L2-0.1', 720, PH + 1300, 1500), ('L2:measuring', 720, PH + 900, 1700), ('L2.end', 720, PH + 1100, 2000),
            ('L3-0.1', 720, PH + 1900, 1300), ('L3:emperor', 720, 1900, 1300),
            ('L3.end', 720, 1900, 1350),
            ('L4-0.1', 720, 1280, 2560), ('L4:debated', 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1-0.1', text='NEW SCAN', font='AlfaSlabOne-400', size=72, paper=(178, 30, 24), ink=(250, 246, 238),
                tape=False, x=540, y=230, rot=0),
           dict(at=0, until='L1-0.1', text='MISSING LETTERS', font='AlfaSlabOne-400', size=64, paper=(252, 250, 246),
                x=540, y=360, rot=-2)],
    stamps=[dict(at='L4:proven', text='PROVEN', size=84, color=(30, 70, 52), x=300, y=700, rot=-5),
            dict(at='L4:debated', text='DEBATED', size=84, color=(160, 32, 24), x=800, y=760, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
