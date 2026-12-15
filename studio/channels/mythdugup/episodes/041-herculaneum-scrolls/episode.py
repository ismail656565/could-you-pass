"""Myth Dug Up #041 (LEGEND PROVEN variant) — the Herculaneum scrolls: the only library surviving from the ancient
world, carbonised by Vesuvius in AD 79 and long thought unreadable; since 2023 X-ray scans plus machine learning
(the Vesuvius Challenge) read text from inside still-rolled scrolls.
Plates: a lab-notebook page with a big pencil-drawn charred scroll, a red-pen spiral on its end, red X-ray scan lines
and a sticky note with the first word (notebook), and a field-notebook section through the volcanic layers above
the Villa of the Papyri (codex via kit.section; schematic). Objects only, no people.
Facts (University of Kentucky news 2023/2024; Smithsonian Magazine 2024 and May 2025; Scientific American 2024;
NEH 2024; scrollprize.org):
- More than 1,800 carbonised papyrus scrolls were found in the 1750s in the Villa of the Papyri at Herculaneum,
  buried by the eruption of Vesuvius in AD 79. Unrolling attempts destroyed or damaged many.
- Brent Seales' team (University of Kentucky) developed X-ray CT "virtual unwrapping"; the Vesuvius Challenge
  (launched March 2023) offered prizes for reading ink with machine learning.
- Oct 2023: a 21-year-old student found the first word inside a rolled scroll: Greek "porphyras" = "purple".
- Feb 2024: Grand Prize ($700,000) for about 2,000 characters / four passages (~5 % of one scroll).
- May 2025: the title of PHerc. 172 was read — Philodemus, "On Vices" (Bodleian Libraries, Oxford).
- Large parts of the villa are still unexcavated; whether more scrolls lie there is open (hoped, not proven).
Facts as of 15 Dec 2026."""
from pathlib import Path
import numpy as np
from notebook import Notebook, RED, HI
from core import polygon_mask
import kit

W, H = 1440, 2560
# the scroll: a cylinder lying diagonally, near end (the spiral) lower left
A0, A1, R = np.array([470., 1560.]), np.array([1060., 760.]), 250.


def scroll_poly():
    d = (A1 - A0) / np.linalg.norm(A1 - A0)
    n = np.array([-d[1], d[0]])
    t = np.linspace(0, np.pi, 40)
    far = [A1 + n * R * np.cos(a) + d * R * 0.42 * np.sin(a) for a in t]
    near = [A0 - n * R * np.cos(a) - d * R * 0.42 * np.sin(a) for a in t]
    return np.array(far + near, np.float32), d, n


def end_ellipse(k=1.0, n_pts=80):
    _, d, n = scroll_poly()
    t = np.linspace(0, 2 * np.pi, n_pts)
    return np.array([A0 + n * R * k * np.cos(a) + d * R * 0.42 * k * np.sin(a) for a in t], np.float32)


def paint_page(out):
    nb = Notebook(W, H, seed=411)
    nb.desk()
    nb.notebook(70, 150, 1370, 2470, margin=120)
    nb.stage('page')
    poly, d, n = scroll_poly()
    body = polygon_mask(H, W, poly, ss=2)
    endm = polygon_mask(H, W, end_ellipse(), ss=2)
    rng = np.random.default_rng(41)
    # outline
    nb.pencil(list(poly) + [poly[0]], width=4.5, pressure=0.95, smooth=False)
    nb.stage('outline')
    # charred: dense hatching in several directions, darker toward the lower side
    side = polygon_mask(H, W, np.array([A0 - n * R, A1 - n * R, A1 - n * R * 0.2, A0 - n * R * 0.2], np.float32), ss=2)
    for ang, sp, p in ((32, 6, 0.85), (-58, 7, 0.8), (78, 9, 0.7)):
        nb.hatch(body * (1 - endm), angle=ang, spacing=sp, pressure=p, width=2.2, colour='#2a2622')
    nb.hatch(side * body * (1 - endm), angle=10, spacing=5, pressure=0.95, width=2.4, colour='#1c1917')
    # cracks across the burnt surface (paper-white is not possible in pencil: dark grooves instead)
    for k in range(9):
        s = rng.uniform(0.1, 0.9)
        p0 = A0 + (A1 - A0) * s
        pts = [p0 + n * R * v + d * rng.uniform(-14, 14) for v in np.linspace(-0.95, 0.95, 6)]
        nb.pencil(pts, width=4.0, pressure=1.0, colour='#14110f')
    nb.stage('char')
    # the end: rolled layers as a pencil spiral
    tt = np.linspace(0, 2 * np.pi * 6, 700)
    rr = 1 - tt / tt[-1] * 0.92
    spiral = [A0 + n * R * 0.95 * r * np.cos(a) + d * R * 0.4 * r * np.sin(a) + rng.normal(0, 1.2, 2) for a, r in zip(tt, rr)]
    nb.pencil(spiral, width=3.0, pressure=0.9, colour='#2a2622')
    nb.pencil(list(end_ellipse()), width=4.5, pressure=0.95)
    nb.stage('layers')
    # X-ray scan: red ruled lines through the scroll + label tape
    for k in range(7):
        y = 900 + k * 110
        nb.pen([(200, y), (1240, y - 60)], width=4.0, colour=RED, alpha=0.75)
    nb.label_tape('X-RAY SCAN', 230, 430, size=48, rot=-1.5)
    nb.stage('scan')
    # the word: highlighter on the scroll + sticky note
    nb.highlight(600, 980, 1190, h=80, tilt=-14, alpha=1.0)
    nb.highlight(610, 970, 1195, h=70, tilt=-14, alpha=1.0)
    f = nb.sticky(1050, 1500, 480, 300, rot=3.0, colour='#f7e96b')
    nb.text('ΠΟΡΦΥΡΑΣ', *f.pt(30, 130), 74, rot=f.rot, font='sans_bold')
    nb.text('= "purple"', *f.pt(36, 235), 62, rot=f.rot, colour=RED, font='sans_bold')
    nb.stage('word')
    nb.pen_loop(800, 1170, 290, 110, rot=-38, width=6.0)
    nb.stage('ring')
    nb.save(str(Path(out) / 'page.png'), stages_dir=str(Path(out) / 'page'))
    return ['page/%02d_%s.png' % (i, s[0]) for i, s in enumerate(nb.stages)] + ['page.png']


LAYERS = [('topsoil', 'today'), ('volcanic rock', 'AD 79 flows'), ('volcanic ash', 'AD 79 surges'),
          ('villa floor', '1,800+ scrolls'), ('older ground', '')]


def find(c, bounds, xs):
    yc = float((np.interp(640, xs, bounds[3]) + np.interp(640, xs, bounds[4])) / 2)
    for k in range(5):
        x = 470 + k * 80
        c.contour([(x - 22, yc - 14), (x + 22, yc - 14), (x + 22, yc + 14), (x - 22, yc + 14)], width=2.4, closed=True)
        c.quill(kit.Codex.arc(x - 22, yc, 14, 90, 270), width=2.2)
    c.sanguines([kit.Codex.arc(630, yc, 230 + 8 * k, 0, 350) for k in range(2)], width=4.0)


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    a = paint_page(out)
    b, _ = kit.section(out, 'villa', 'HERCULANEUM', 'Villa of the Papyri · section (sketch)', LAYERS, seed=4101,
                       hump=120, note=('found in the 1750s', 3), highlight=(3,), extra=find)
    return a + b


PH = 2560
A = ['page/%s.png' % s for s in ('00_page', '01_outline', '02_char', '03_layers', '04_scan', '05_word', '06_ring')] + ['page.png']
B = ['villa/%s.png' % s for s in ('00_sheet', '01_title', '02_surface', '03_layer_00', '04_layer_01', '05_layer_02',
                                  '06_layer_03', '07_layer_04', '08_notes')] + ['villa.png']

EPISODE = dict(
    chapter="The Scrolls of Herculaneum",
    title="Vesuvius Burned These Scrolls to Coal. Now AI Is Reading Them. #shorts",
    description=("In AD 79, Vesuvius buried the Roman town of Herculaneum - and a villa with a whole library. In the "
                 "1750s, diggers found more than 1,800 papyrus scrolls there, burned into lumps of carbon. Every "
                 "attempt to unroll them crumbled them. Then researchers scanned scrolls with X-rays, and the "
                 "Vesuvius Challenge asked people to find the hidden ink with machine learning. In October 2023 a "
                 "student read the first word from inside a still-rolled scroll: 'porphyras' - purple. In 2024 "
                 "whole passages followed, and in 2025 even the title of a scroll: Philodemus, 'On Vices'.\n\n"
                 "Proven: text inside the burned, unopened scrolls can be read.\n"
                 "Debated: whether more of the library still lies buried in the unexcavated villa.\n\n"
                 "Sources: University of Kentucky, Smithsonian Magazine, Scientific American, NEH, scrollprize.org.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 15 Dec 2026.\n"
                 "(Legend proven)"),
    tags=['herculaneum', 'herculaneum scrolls', 'vesuvius challenge', 'vesuvius', 'pompeii', 'villa of the papyri',
          'ai', 'ancient rome', 'archaeology', 'philodemus', 'history shorts'],
    voice='bm_george',
    punch=0.08,
    
    lines=["Vesuvius burned these scrolls to coal.",
           "Over eighteen hundred of them were dug up at Herculaneum in the seventeen-fifties. Try to unroll one, and it crumbles.",
           "So researchers scanned them with X-rays, and a contest set A.I. hunting for the hidden ink.",
           "In twenty twenty-three, a student read the first word inside a rolled scroll: purple. Then whole passages. Even a title.",
           "Proven: the burned scrolls can be read. Debated: how much more of the library is still buried."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    display=[(1, 'eighteen', '1,800'), (1, 'hundred', ''), (1, 'seventeen-fifties.', '1750s.'),
             (3, 'twenty', '2023,'), (3, 'twenty-three,', '')],
    plates=[dict(stages=A, show=[(0, 3), ('L2', 4), ('L3:purple', 5), ('L3:purple+0.5', 6)]),
            dict(stages=B, show=[(0, 5), ('L1:herculaneum', 7), ('L1:seventeen', 8)])],
    camera=[(0, 760, 1250, 1500), ('L0.end', 720, 1250, 1800),
            ('L1-0.1', 720, PH + 1280, 2560), ('L1:herculaneum', 640, PH + 1500, 2000), ('L1:try', 640, PH + 1800, 1400),
            ('L1.end', 640, PH + 1750, 1600),
            ('L2-0.1', 720, 1300, 2300), ('L2:scanned', 720, 1150, 1900), ('L2.end', 760, 1250, 1600),
            ('L3:purple', 820, 1400, 1700), ('L3:purple+0.6', 900, 1500, 1500), ('L3.end', 720, 1350, 2100),
            ('L4-0.1', 720, 1280, 2560), ('L4:debated', 720, PH + 1280, 2560), ('END', 720, PH + 1280, 2560)],
    cards=[dict(at=0, until='L1-0.1', text='UNREADABLE?', font='AlfaSlabOne-400', size=92, paper=(24, 20, 18),
                ink=(229, 176, 57), tape=False, x=540, y=170, rot=-2),
           dict(at='L3:twenty', until='L3:purple', text='2023', font='AlfaSlabOne-400', size=110,
                paper=(252, 250, 246), ink=(150, 34, 26), x=270, y=250, rot=3)],
    stamps=[dict(at='L0:coal', until='L1-0.1', text='BURNED', size=84, color=(160, 32, 24), x=540, y=380, rot=-6),
            dict(at='L3:purple', until='L4-0.1', text='READ', size=96, color=(30, 70, 52), x=300, y=330, rot=-6),
            dict(at='L4:proven', text='PROVEN', size=84, color=(30, 70, 52), x=300, y=1000, rot=-5),
            dict(at='L4:debated', text='DEBATED', size=84, color=(160, 32, 24), x=780, y=1130, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
