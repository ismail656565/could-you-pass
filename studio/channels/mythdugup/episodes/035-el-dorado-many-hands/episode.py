"""Myth Dug Up #035 (FAMOUS-NAME DISCOVERY NEWS) — the gold offerings behind the El Dorado legend were made by many
different hands, not one elite workshop: a new analysis of Muisca gold figures from the Divino Nino site, Colombia.
Title pattern: famous name first ("El Dorado's Gold ...") + the twist of the new study.
Plates: a stone mosaic of one huge generic gold votive figure (tunjo-like, own design) with emeralds on a dark ground
(mosaic), and a blue analysis print with an offering jar, five small figure outlines and the two radiocarbon ranges
(blueprint). Objects only, no people.
Facts (Benzonelli et al. 2026, Archaeological and Anthropological Sciences, doi 10.1007/s12520-026-02583-6;
IFLScience 3 Dec 2026; HeritageDaily 7 Dec 2026; Archaeology Magazine 9 Dec 2026; Phys.org Dec 2026):
- Team led by Agnese Benzonelli, University of Cambridge; site: Divino Nino, a Muisca votive site in Colombia.
- 15 human-like figurines of precious metal; offerings in phallus-shaped ceramic vessels, some about 1 m tall,
  with emeralds; one offering: five human-like gold figures, two gold snakes, a spear-thrower and a tray.
- Optical microscopy + X-ray fluorescence (gold, silver, copper): different alloys / batches, different craftsmanship
  -> "no single craftsperson dominated the production of objects for individual offerings"; metals from multiple sources.
- Charcoal dates: AD 1304-1365 and AD 1437-1522 -> deposits at least 72, at most 218 years apart.
- Authors: "the product of collective rather than elite-controlled practice".
- El Dorado: Spanish chroniclers' accounts of a Muisca ruler covered in gold dust at Lake Guatavita; the city of
  gold almost certainly never existed (IFLScience, HeritageDaily: no evidence for such a city).
Facts as of 10 Dec 2026."""
from pathlib import Path
import math
import numpy as np
from mosaic import Mosaic
from blueprint import Blueprint
from core import blob_pts

W, H = 1440, 2560
CX = 720


def figure_masks(m, cx=CX, s=1.0, y0=0):
    """a flat votive figure: crest, head, wide shoulders, arms folded on the chest, short legs (own design)"""
    U = lambda *ms: np.clip(sum(ms), 0, 1)
    Y = lambda y: y0 + y * s
    X = lambda x: cx + x * s
    crest = m.poly_mask([(X(-200), Y(560)), (X(-360), Y(330)), (X(-250), Y(380)), (X(-180), Y(270)), (X(-90), Y(350)),
                         (X(0), Y(250)), (X(90), Y(350)), (X(180), Y(270)), (X(250), Y(380)), (X(360), Y(330)),
                         (X(200), Y(560))])
    head = m.poly_mask([(X(-190), Y(540)), (X(190), Y(540)), (X(170), Y(900)), (X(-170), Y(900))])
    body = m.poly_mask([(X(-300), Y(930)), (X(300), Y(930)), (X(250), Y(1780)), (X(-250), Y(1780))])
    neck = m.rect(X(-90), Y(880), X(90), Y(960))
    legs = U(m.rect(X(-210), Y(1760), X(-70), Y(2120)), m.rect(X(70), Y(1760), X(210), Y(2120)))
    feet = U(m.rect(X(-250), Y(2080), X(-50), Y(2150)), m.rect(X(50), Y(2080), X(250), Y(2150)))
    fig = U(crest, head, body, neck, legs, feet)
    arms = U(m.band([(X(-270), Y(1000)), (X(-230), Y(1300)), (X(0), Y(1330))], 70, 60),
             m.band([(X(270), Y(1000)), (X(230), Y(1300)), (X(0), Y(1330))], 70, 60))
    eyes = U(m.band([(X(-130), Y(690)), (X(-40), Y(700))], 26), m.band([(X(40), Y(700)), (X(130), Y(690))], 26))
    nose = m.band([(X(0), Y(650)), (X(0), Y(800))], 30)
    mouth = m.band([(X(-70), Y(845)), (X(70), Y(845))], 22)
    return fig, arms, eyes, nose, mouth


def paint_mosaic(out):
    m = Mosaic(W, H, seed=351, tile=14)
    m.paint(np.ones((H, W), np.float32), 'navy')
    fig, arms, eyes, nose, mouth = figure_masks(m)
    face = np.clip(eyes + nose + mouth, 0, 1)
    m.shade(fig, 'gold', 'ochre', (CX, 300), (CX, 2150))
    m.paint(arms * fig, 'yellow'); m.paint(face, 'umber')
    gems = [(300, 1500), (1140, 1450), (260, 1900), (1180, 1950), (420, 2300), (1020, 2320)]
    gm = np.zeros((H, W), np.float32)
    for (x, y) in gems:
        gm = np.maximum(gm, m.poly_mask([(x, y - 70), (x + 48, y), (x, y + 70), (x - 48, y)]))
    m.paint(gm, 'teal')
    m.sinopia(fig, width=3.4); m.sinopia(gm, width=2.4)
    m.stage('sinopia')
    m.frame(40, 40, W - 40, H - 40, 90, size=12, stones=['black'])
    m.frame(130, 130, W - 130, H - 130, 30, size=11, stones=['gold', 'ochre'])
    m.outline(fig, 'umber', 1, 8)
    m.outline(arms * fig, 'brown', 1, 7)
    m.fill(face * fig, 6, colour='umber')
    m.fill(arms * fig * (1 - face), 8, stones=['yellow', 'gold'])
    m.fill(fig * (1 - arms) * (1 - face), 8)
    m.stage('figure')
    for (x, y) in gems:
        g1 = m.poly_mask([(x, y - 70), (x + 48, y), (x, y + 70), (x - 48, y)])
        m.outline(g1, 'black', 1, 7); m.fill(g1, 7, stones=['teal', 'green'])
    m.stage('emeralds')
    inner = m.rect(160, 160, W - 160, H - 160)
    m.halo(inner, rows=2, size=12, stones=['black', 'navy'])
    m.rows(inner * (1 - m.everything()), size=13, wobble=5, stones=['navy', 'blue', 'navy'])
    m.rows(np.clip(1 - m.everything(), 0, 1), size=12, stones=['navy', 'black'])
    m.stage('ground')
    m.lacuna(m.poly_mask(blob_pts(1180, 380, 70, 90, rough=0.3, seed=3)))
    m.crack([(0, 1150), (120, 1180), (210, 1150)])
    m.patina(0.8)
    m.save(str(Path(out) / 'mosaic.png'), stages_dir=str(Path(out) / 'mosaic'))


def small_fig(bp, cx, cy, s, var):
    """outline of a small figure for the analysis sheet; var changes eyes/arms so each looks hand-made"""
    pts = [(-30, -90), (30, -90), (28, -40), (50, -36), (44, 70), (24, 70), (24, 120), (-24, 120), (-24, 70), (-44, 70),
           (-50, -36), (-28, -40)]
    bp.line([(cx + x * s, cy + y * s) for x, y in pts], 'heavy', closed=True)
    dy = (0, 6, -4, 3, -6)[var]
    bp.line([(cx - 18 * s, cy + (-66 + dy) * s), (cx - 6 * s, cy - 66 * s)], 'medium')
    bp.line([(cx + 6 * s, cy - 66 * s), (cx + 18 * s, cy + (-66 - dy) * s)], 'medium')
    k = (1, 2, 1, 3, 2)[var]
    for j in range(k):
        yy = cy + (10 + 12 * j) * s
        bp.line([(cx - 40 * s, yy), (cx + 40 * s, yy)], 'thin')


def paint_print(out):
    bp = Blueprint(W, H, seed=352)
    bp.border(50, 50, W - 50, H - 50, zones=(4, 8), size=18)
    bp.text('MUISCA OFFERING  ·  DIVINO NINO', W / 2, 190, 40, 'ms', pen=2.2, spacing=0.16)
    bp.text('COLOMBIA  ·  ANALYSIS 2026', W / 2, 250, 28, 'ms')
    # the offering jar (tall vessel)
    jar = []
    for k in range(0, 41):
        t = k / 40
        y = 420 + 1050 * t
        r = 150 + 210 * math.sin(math.pi * min(1, t * 1.15)) ** 0.8
        if t < 0.08: r = 130
        jar.append((CX + r, y))
    jar = jar + [(2 * CX - x, y) for x, y in reversed(jar)]
    bp.line(jar, 'heavy', closed=True)
    bp.circle(CX, 420, 130, 'medium', ry=26)
    bp.hatch([jar], angle=45, spacing=22, pen='fine')
    for i, (x, y) in enumerate([(CX - 150, 1150), (CX - 30, 1110), (CX + 90, 1150), (CX - 90, 1330), (CX + 40, 1330)]):
        bp.erase([(x - 60, y - 105), (x + 60, y - 105), (x + 60, y + 130), (x - 60, y + 130)])
        small_fig(bp, x, y, 0.9, i)
    bp.stage('jar')
    bp.dim((CX + 420, 420), (CX + 420, 1470), 0, 'ABOUT 1 M', size=28)
    bp.leader([(CX - 40, 1130), (300, 800), (330, 800)], 'GOLD FIGURES', size=28)
    bp.leader([(CX + 200, 1300), (1120, 1620), (1150, 1620)], 'EMERALDS', size=28)
    for (x, y) in ((CX + 190, 1260), (CX + 220, 1320), (CX - 210, 1260)):
        bp.line([(x, y - 18), (x + 12, y), (x, y + 18), (x - 12, y)], 'medium', closed=True)
    bp.stage('callouts')
    # five figures side by side: same type, different hands
    bp.view_title(CX, 1620, 'FIVE FIGURES  ·  FIVE HANDS?', 'X-RAY FLUORESCENCE: GOLD · SILVER · COPPER', size=30)
    for i in range(5):
        small_fig(bp, 380 + i * 170, 1800, 0.8, i)
    bp.stage('figures')
    # the two radiocarbon ranges
    x0, x1 = 360, 1080
    yr = lambda y: x0 + (y - 1300) / (1550 - 1300) * (x1 - x0)
    bp.line([(x0, 2060), (x1, 2060)], 'medium')
    for y in (1300, 1350, 1400, 1450, 1500, 1550):
        bp.line([(yr(y), 2050), (yr(y), 2070)], 'thin')
    bp.box(yr(1304), 1990, yr(1365), 2040, 'heavy')
    bp.box(yr(1437), 1990, yr(1522), 2040, 'heavy')
    bp.text('1304-1365', yr(1334), 1975, 24, 'ms')
    bp.text('1437-1522', yr(1480), 1975, 24, 'ms')
    bp.red([(yr(1365), 2015), (yr(1437), 2015)], width=5.0)
    bp.red_text('72+ YEARS APART', 470, 2130, 44, rot=-2)
    bp.stage('dates')
    bp.fold(xs=(720,), ys=(1280,), wear=0.7)
    bp.stain(1220, 560, 60, 0.4)
    bp.save(str(Path(out) / 'print.png'), str(Path(out) / 'print'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_mosaic(out)
    paint_print(out)


PH = 2560
A = ['mosaic/%s.png' % n for n in ('00_sinopia', '01_figure', '02_emeralds', '03_ground')] + ['mosaic.png']
B = ['print/%s.png' % n for n in ('00_jar', '01_callouts', '02_figures', '03_dates')]

EPISODE = dict(
    chapter="El Dorado's many hands",
    title="El Dorado's Gold Wasn't Just for Kings, Scientists Say #shorts",
    description=("The legend of El Dorado grew from Spanish accounts of a Muisca ruler covered in gold dust at Lake "
                 "Guatavita in Colombia - Europeans turned it into a lost city of gold that almost certainly never existed. "
                 "A new study led by Agnese Benzonelli (University of Cambridge) analysed the real Muisca gold: 15 human-like "
                 "metal figures from offerings at the Divino Nino site, buried in ceramic vessels (some about a metre tall) "
                 "with emeralds. Microscopes and X-ray fluorescence showed different alloys and different craftsmanship - no "
                 "single workshop made an offering. Charcoal dates (AD 1304-1365 and 1437-1522) show the offerings were left "
                 "at least 72 years apart. The authors call it 'collective rather than elite-controlled practice'.\n\n"
                 "Proven: many different makers and metal batches in the same offerings.\n"
                 "Debated: how widely Muisca society took part in these gold rituals.\n\n"
                 "Sources: Archaeological and Anthropological Sciences (Benzonelli et al. 2026), IFLScience, HeritageDaily, "
                 "Archaeology Magazine, Phys.org.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 10 Dec 2026.\n"
                 "(Discovery news, famous name)"),
    tags=['el dorado', 'muisca', 'gold', 'colombia', 'lake guatavita', 'city of gold', 'archaeology',
          'university of cambridge', 'discovery', 'news', 'legend'],
    voice='bm_george',
    punch=0.08,
    say={'Muisca': 'MWEES-ka', 'Dorado': 'doh-RAH-doh'},
    lines=["El Dorado's city of gold never existed.",
           "But the gold did. Cambridge researchers just analyzed fifteen gold figures from Colombia, buried with emeralds in jars about a meter tall.",
           "X-rays found different metal recipes and different hands. No single workshop made them.",
           "The offerings were left at least seventy-two years apart. So these gold rituals weren't only for kings, the team says.",
           "Proven: many hands made this gold. Debated: how many people really took part."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    plates=[dict(stages=A, show=[(0, 4)]),
            dict(stages=B, show=[(0, 0), ('L1:buried', 1), ('L2', 2), ('L3', 3)])],
    camera=[(0, 720, 1080, 1700), ('L0.end', 720, 1150, 1950),
            ('L1+0.1', 720, PH + 1000, 1700), ('L1:buried', 720, PH + 1000, 1800), ('L1.end', 720, PH + 1050, 1900),
            ('L2-0.1', 720, PH + 1630, 1500), ('L2:workshop', 720, PH + 1650, 1520), ('L3-0.1', 720, PH + 1800, 1500),
            ('L3:left', 720, PH + 1800, 1520),
            ('L3:so', 720, 1280, 2000), ('L3.end', 720, 1280, 2300),
            ('L4-0.1', 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1-0.1', text='CITY OF GOLD?', font='AlfaSlabOne-400', size=84, paper=(229, 176, 57),
                ink=(28, 22, 16), tape=False, x=540, y=120, rot=-2),
           dict(at='L1:fifteen', until='L2-0.1', text='15 GOLD FIGURES', font='AlfaSlabOne-400', size=64,
                paper=(252, 250, 246), x=540, y=230, rot=2)],
    stamps=[dict(at='L4:proven', text='PROVEN', size=84, color=(30, 70, 52), x=300, y=1000, rot=-5),
            dict(at='L4:debated', text='DEBATED', size=84, color=(160, 32, 24), x=780, y=1130, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
