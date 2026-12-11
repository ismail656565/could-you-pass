"""Myth Dug Up #037 (LEGEND PROVEN) — Homer's "Mycenae, rich in gold": in 1876 Heinrich Schliemann dug inside the
citadel walls of Mycenae and opened the royal shaft graves of Grave Circle A - gold vessels, jewellery and gold death
masks. The famous "Mask of Agamemnon" is real but 300-400 years older than the supposed Trojan War.
Plates: a stone mosaic of one huge generic gold funeral mask (own simplified design, not a copy of the museum piece)
on a red ground (mosaic), and a field-notebook plan of the grave circle with its shafts, grave V marked in red chalk
(codex via kit.plan). Objects only, no remains shown, no real-person likeness.
Facts (Wikipedia "Mask of Agamemnon"; World History Encyclopedia "Grave Circle A, Mycenae"; Brown University
Joukowsky Institute course pages; National Archaeological Museum, Athens holds the mask):
- 1876: Heinrich Schliemann excavates the shaft graves of Grave Circle A inside the citadel of Mycenae (Peloponnese),
  supervised by Panagiotis Stamatakis of the Greek Archaeological Society.
- Grave Circle A dates to about 1600 BC; the gold mask from Shaft Grave V to the 16th century BC (c. 1550-1500 BC).
- Schliemann took the mask as proof of Agamemnon / the Trojan War; modern research: the mask predates the mythical
  war by 300-400 years. Authenticity was questioned (Calder, Traill); modern research considers it genuine.
- Homer's epithet for Mycenae: "rich in gold" (polychrysos, Iliad) - general reference.
Facts as of 11 Dec 2026."""
from pathlib import Path
import numpy as np
from mosaic import Mosaic
from codex import Codex
from core import blob_pts
import kit

W, H = 1440, 2560
CX = 720


def mask_parts(m):
    """a broad beaten-gold funeral mask (own design): wide face sheet with ears, closed eyes, long nose, thin mouth,
    moustache and a short beard"""
    U = lambda *ms: np.clip(sum(ms), 0, 1)
    face = m.poly_mask([(CX - 380, 700), (CX - 250, 520), (CX, 470), (CX + 250, 520), (CX + 380, 700),
                        (CX + 400, 1050), (CX + 360, 1420), (CX + 270, 1700), (CX + 120, 1880), (CX, 1920),
                        (CX - 120, 1880), (CX - 270, 1700), (CX - 360, 1420), (CX - 400, 1050)])
    ears = U(m.ellipse(CX - 420, 1120, 70, 150), m.ellipse(CX + 420, 1120, 70, 150))
    beard = m.poly_mask([(CX - 270, 1560), (CX - 120, 1640), (CX, 1650), (CX + 120, 1640), (CX + 270, 1560),
                         (CX + 230, 1760), (CX + 110, 1900), (CX, 2010), (CX - 110, 1900), (CX - 230, 1760)])
    brows = U(m.band([(CX - 300, 900), (CX - 200, 850), (CX - 70, 880)], 34),
              m.band([(CX + 70, 880), (CX + 200, 850), (CX + 300, 900)], 34))
    eyes = U(m.band([(CX - 290, 1000), (CX - 190, 1030), (CX - 90, 1000)], 26),
             m.band([(CX + 90, 1000), (CX + 190, 1030), (CX + 290, 1000)], 26))
    nose = U(m.band([(CX - 20, 900), (CX - 30, 1150), (CX - 60, 1300)], 30),
             m.band([(CX - 70, 1310), (CX + 60, 1310)], 26))
    moust = U(m.band([(CX - 260, 1460), (CX - 120, 1420), (CX, 1440)], 30),
              m.band([(CX, 1440), (CX + 120, 1420), (CX + 260, 1460)], 30))
    mouth = m.band([(CX - 130, 1520), (CX + 130, 1520)], 22)
    return U(face, beard), ears, brows, eyes, nose, moust, mouth, beard


def paint_mosaic(out):
    m = Mosaic(W, H, seed=371, tile=14)
    m.paint(np.ones((H, W), np.float32), 'red')
    face, ears, brows, eyes, nose, moust, mouth, beard = mask_parts(m)
    feat = np.clip(brows + eyes + nose + moust + mouth, 0, 1)
    gold = np.clip(face + ears, 0, 1)
    m.shade(gold, 'gold', 'ochre', (CX - 300, 500), (CX + 300, 2000))
    m.shade(beard * (1 - feat), 'ochre', 'yellow', (CX, 1600), (CX, 2000))
    m.paint(feat, 'umber')
    m.sinopia(gold, width=3.4)
    m.stage('sinopia')
    m.frame(40, 40, W - 40, H - 40, 90, size=12, stones=['black'])
    m.frame(130, 130, W - 130, H - 130, 30, size=11, stones=['gold', 'ochre'])
    m.outline(gold, 'umber', 1, 8)
    m.fill(feat * gold, 6, colour='umber')
    m.fill(ears * (1 - face), 8, stones=['ochre', 'gold'])
    m.fill(face * (1 - feat), 8)
    m.stage('mask')
    # beard curls as rows of dark stones
    for k in range(5):
        y = 1700 + k * 55
        half = 200 - k * 32
        m.line([(CX - half, y), (CX, y + 25), (CX + half, y)], 'brown', 7)
    m.stage('beard')
    inner = m.rect(160, 160, W - 160, H - 160)
    m.halo(inner, rows=2, size=12, stones=['black', 'umber'])
    m.rows(inner * (1 - m.everything()), size=13, wobble=5, stones=['red', 'brick', 'red'])
    m.rows(np.clip(1 - m.everything(), 0, 1), size=12, stones=['black', 'umber'])
    m.stage('ground')
    m.lacuna(m.poly_mask(blob_pts(1200, 2300, 80, 70, rough=0.3, seed=7)))
    m.crack([(1440, 600), (1330, 640), (1250, 610)])
    m.patina(0.7)
    m.save(str(Path(out) / 'mosaic.png'), stages_dir=str(Path(out) / 'mosaic'))


def ring(c):
    """the double ring of upright slabs around the graves, and a few slab ticks"""
    for r in (560, 610):
        c.contour(Codex.arc(720, 1300, r, 0, 360), width=2.6, closed=True)
    for a in np.linspace(0, 2 * np.pi, 40, endpoint=False):
        p = (720 + 560 * np.cos(a), 1300 + 560 * np.sin(a))
        q = (720 + 610 * np.cos(a), 1300 + 610 * np.sin(a))
        c.ruled(p, q, width=1.3)
    c.write(['circle of slabs'], 900, 2000, size=30, mirror=False, ink=0.85)


SHAFTS = [(330, 880, 560, 1120), (640, 820, 880, 1060), (960, 900, 1140, 1140),
          (340, 1300, 600, 1560), (700, 1230, 1000, 1520), (560, 1630, 860, 1800)]
LABELS = [('I', 420, 1020, 46), ('II', 725, 960, 46), ('III', 1015, 1040, 46),
          ('IV', 430, 1450, 46), ('V', 820, 1395, 56), ('VI', 680, 1740, 46),
          ('gold mask', 1020, 1600, 36), ('1876', 160, 2330, 44)]


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_mosaic(out)
    return kit.plan(out, 'plan', 'GRAVE CIRCLE A', 'Mycenae · shaft graves (sketch) · c. 1600 BC', SHAFTS,
                    labels=LABELS, seed=3701, hatch_rooms=(), red=(4,), extra=ring,
                    scale_text='0        5       10 m', box=(150, 640, 1290, 1980))


PH = 2560
A = ['mosaic/%s.png' % n for n in ('00_sinopia', '01_mask', '02_beard', '03_ground')] + ['mosaic.png']
B = ['plan/%s.png' % n for n in ['00_sheet', '01_title', '02_grid'] + ['%02d_rooms_%02d' % (3 + i, i) for i in range(6)] +
                                 ['09_notes']] + ['plan.png']

EPISODE = dict(
    chapter="Mycenae, rich in gold",
    title="Mycenae's Gold Was 'Just a Poem'. Then the Graves Opened. #shorts",
    description=("Homer called Mycenae 'rich in gold' - the city of King Agamemnon, who led the Greeks against Troy. "
                 "For a long time Homer's kings were treated as legend. In 1876 Heinrich Schliemann dug inside the "
                 "citadel walls of Mycenae in Greece and opened a ring of royal shaft graves (Grave Circle A, about "
                 "1600 BC): gold cups, gold jewellery and gold masks laid over the faces of the dead. He called one of "
                 "them the 'Mask of Agamemnon'. Today it is in the National Archaeological Museum in Athens - and it is "
                 "about 300 to 400 years older than the war Homer describes.\n\n"
                 "Proven: Bronze Age Mycenae really was rich in gold.\n"
                 "Debated: whose face the mask shows - it is centuries too old for Agamemnon.\n\n"
                 "Sources: National Archaeological Museum Athens, World History Encyclopedia, Brown University "
                 "(Joukowsky Institute), Wikipedia 'Mask of Agamemnon'.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 11 Dec 2026.\n"
                 "(Legend proven)"),
    tags=['mycenae', 'mask of agamemnon', 'agamemnon', 'schliemann', 'homer', 'iliad', 'trojan war',
          'grave circle a', 'bronze age', 'archaeology', 'legend', 'history shorts'],
    voice='bm_george',
    punch=0.08,
    say={'Mycenae': 'my seeny', 'Agamemnon': 'ag-a-MEM-non'},
    lines=["Homer called Mycenae rich in gold.",
           "For almost three thousand years, that was just a line in a poem. King Agamemnon's city of gold sounded like a legend.",
           "Then, in eighteen seventy-six, Heinrich Schliemann dug inside its walls and opened a ring of royal shaft graves.",
           "Inside: gold cups, gold jewelry, and gold masks laid over the faces of the dead. He named one the mask of Agamemnon.",
           "Proven: Mycenae really was rich in gold. Debated: whose face that is. The mask is centuries older than Homer's war."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    display=[(2, 'eighteen', '1876,'), (2, 'seventy-six,', '')],
    plates=[dict(stages=A, show=[(0, 4)]),
            dict(stages=B, show=[(0, 1), ('L2', 3), ('L2:eighteen', 5), ('L2:heinrich', 7), ('L2:dug', 8),
                                 ('L2:opened', 9), ('L3', 10)])],
    camera=[(0, 720, 1200, 1500), ('L0.end', 720, 1230, 1650),
            ('L1+0.1', 720, 1280, 2300), ('L1:king', 720, 1300, 2100), ('L1.end', 720, 1280, 2500),
            ('L2-0.1', 720, PH + 1280, 2560), ('L2:dug', 720, PH + 1300, 2100), ('L2:opened', 720, PH + 1330, 1700),
            ('L2.end', 760, PH + 1380, 1450),
            ('L3-0.1', 720, 1250, 1900), ('L3:masks', 720, 1200, 1500), ('L3:named', 720, 1250, 1800),
            ('L3.end', 720, 1280, 2200),
            ('L4-0.1', 720, 1280, 2560), ('L4:debated', 720, PH + 1280, 2560), ('END', 720, PH + 1280, 2560)],
    cards=[dict(at=0, until='L1-0.1', text='MYCENAE?', font='AlfaSlabOne-400', size=110, paper=(24, 20, 18),
                ink=(229, 176, 57), tape=False, x=540, y=160, rot=-2),
           dict(at='L2:eighteen', until='L3-0.1', text='1876', font='AlfaSlabOne-400', size=110,
                paper=(252, 250, 246), ink=(150, 34, 26), x=820, y=250, rot=3)],
    stamps=[dict(at='L1:legend', until='L2-0.1', text='LEGEND', size=84, color=(160, 32, 24), x=540, y=1640, rot=-6),
            dict(at='L4:proven', text='PROVEN', size=84, color=(30, 70, 52), x=300, y=1000, rot=-5),
            dict(at='L4:debated', text='DEBATED', size=84, color=(160, 32, 24), x=780, y=1130, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
