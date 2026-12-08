"""Myth Dug Up #031 (DISCOVERY NEWS #7) — the brass combination padlock from the 1583 wreck of the Ann Francis
(Margam Beach, Wales): Cardiff University micro-CT scans revealed its four-letter code, ANCE.
Title pattern: discovery (setback/old belief + what was still found).
Plates: a two-colour wood-type poster with one huge padlock and four letter rings (letterpress), and a drafting sheet
with the CT cross-section of the rings, the timeline and the small chest (blueprint).
Generic objects only, no people, not a copy of the real photos.
Facts (Cardiff University / Amgueddfa Cymru release via ScienceDaily, 5 Dec 2026; Fox Weather; Around Prague):
- The Ann Francis, returning from Spain, was driven off course by a storm and wrecked on 28 Dec 1583 on Margam Beach
  near Port Talbot, Wales.
- Its treasure hoard was recovered by a metal detectorist between 1996 and 2017, exposed by shifting sand after
  dredging and storms; Amgueddfa Cymru (Museum Wales) acquired it with Welsh Government support.
- Among it: a brass combination padlock whose moving parts still worked; found near Spanish silver coins and two
  coin weights; probably secured a small chest, contents unknown.
- Micro-CT scanning (Dr David Williams, Cardiff University Musculoskeletal Biomechanics Research Facility) built a
  3D image of the mechanism without damaging it; the notches line up with the letters A-N-C-E.
- Why the owner chose ANCE is unexplained. On show at the National Waterfront Museum, Swansea ("Tides of Treasure")
  until Sept 2027.
Facts as of 8 Dec 2026."""
from pathlib import Path
import numpy as np
from letterpress import Letterpress, RED, BLACK
from blueprint import Blueprint

W, H = 1440, 2560


def press(lp, name):
    lp.press(RED); lp.press(BLACK); lp.stage(name)


RINGS = (450, 630, 810, 990)


def paint_poster(out):
    lp = Letterpress(W, H, seed=311)
    lp.paper()
    lp.border(60, 60, W - 60, H - 60, weight=5)
    lp.stage('paper')
    # the shackle: a thick arch plus two legs
    arch = np.clip(lp.ellipse(720, 1020, 330, 330) - lp.ellipse(720, 1020, 230, 230), 0, 1) * lp.rect(0, 0, W, 1020)
    legs = lp.rect(390, 1010, 490, 1200) + lp.rect(950, 1010, 1050, 1200)
    shackle = np.clip(arch + legs, 0, 1)
    lp.hatch(shackle * lp.ramp((390, 700), (1050, 1200)), angle=60, spacing=10)
    lp.key(shackle, width=6, heavy=11)
    # the lock body
    body = lp.shape([(300, 1170), (1140, 1170), (1170, 1230), (1170, 1880), (1110, 1950), (330, 1950), (270, 1880),
                     (270, 1230)])
    lp.tint(body, ink=RED)
    lp.hatch(body * lp.ramp((300, 1200), (1150, 1950)), angle=30, spacing=12)
    drums = np.zeros_like(body)
    for x in RINGS:
        drums = drums + lp.rect(x - 72, 1300, x + 72, 1790)
    drums = np.clip(drums, 0, 1)
    lp.clear(drums, ink=RED)
    lp.clear(drums, ink=BLACK)
    lp.key(body, width=6, heavy=12)
    lp.key(drums, width=5, heavy=8)
    for x in RINGS:
        for y in (1360, 1730):
            lp.line([(x - 70, y), (x + 70, y)], width=4, ink=BLACK)
    lp.solid(lp.ellipse(720, 1870, 26, 26), ink=BLACK)              # rivet
    press(lp, 'lock')
    lp.type_line('SHIPWRECK  1583', 170, W - 170, 300, 150, face='clarendon', ink=BLACK, shade=(8, 6, RED, 3))
    lp.rule(160, W - 160, 370, kind='double', weight=4)
    lp.type_line('THE  ANN  FRANCIS', 300, W - 300, 470, 70, face='gothic', ink=RED)
    press(lp, 'names')
    for x, ch in zip(RINGS, 'ANCE'):
        lp.text(ch, x, 1625, 190, face='clarendon', ink=RED, anchor='ms')
    press(lp, 'code')
    lp.type_line('CODE CRACKED', 180, W - 180, 2230, 150, face='clarendon', ink=RED, shade=(9, 7, BLACK, 4))
    lp.type_line('MARGAM BEACH  ·  WALES', 260, W - 260, 2380, 62, face='gothic', ink=BLACK)
    press(lp, 'place')
    lp.fold('h', 1280, depth=0.4); lp.tone_edges(); lp.foxing(n=70); lp.tack(110, 110); lp.tack(W - 110, 110)
    lp.stage('aged')
    lp.save(str(out / 'poster.png'), stages_dir=str(out / 'poster'))


def paint_sheet(out):
    bp = Blueprint(W, H, seed=3102)
    bp.border(50, 50, W - 50, H - 50, zones=(4, 8), size=18)
    bp.text('MICRO-CT SCAN', W / 2, 200, 70, 'ms', pen=2.4, spacing=0.2)
    bp.text('BRASS PADLOCK, ANN FRANCIS (SKETCH)', W / 2, 265, 28, 'ms')
    bp.stage('sheet')
    # four letter rings in section, notches on top
    for x in (390, 610, 830, 1050):
        bp.circle(x, 700, 100, 'heavy')
        bp.circle(x, 700, 52, 'thin')
        bp.hatch([[(x - 100, 700), (x - 52, 700), (x - 52, 750), (x - 92, 750)]], angle=45, spacing=8)
        bp.box(x - 16, 584, x + 16, 624, 'heavy')
    bp.centerline([(270, 700), (1170, 700)])
    bp.text('4 LETTER RINGS', 720, 900, 46, 'ms', pen=2.0)
    bp.stage('rings')
    bp.red([(300, 574), (1140, 574)], width=8)
    bp.red_text('NOTCHES LINE UP', 720, 470, 70, anchor='ms')
    bp.red_text('A  N  C  E', 720, 1080, 130, anchor='ms')
    bp.stage('code')
    x = 260
    pts = ((1180, '1583', 'STORM WRECKS THE SHIP IN WALES'),
           (1300, '1996-2017', 'HOARD RECOVERED FROM THE SAND'),
           (1420, '2026', 'CT SCAN REVEALS THE CODE'))
    bp.line([(x, 1140), (x, 1460)], 'thick')
    for y, d, t in pts:
        bp.box(x - 18, y - 18, x + 18, y + 18, 'heavy')
        bp.text(d, x + 60, y - 6, 52, 'ls', pen=2.2)
        bp.text(t, x + 60, y + 44, 32, 'ls', pen=1.6)
    bp.stage('timeline')
    # the small chest, contents unknown, with silver coins below it
    bp.box(420, 1800, 1020, 2140, 'heavy')
    bp.arc(720, 1800, 300, 180, 360, 'heavy', ry=90)
    bp.box(685, 1880, 755, 1970, 'medium')
    bp.red_text('?', 720, 2110, 130, anchor='ms')
    for cx in (600, 720, 840):
        bp.circle(cx, 2225, 38, 'medium'); bp.circle(cx, 2225, 27, 'fine')
    bp.text('SPANISH SILVER', 720, 2330, 30, 'ms', pen=1.8)
    bp.cloud([(440, 2380), (1000, 2380), (1000, 2490), (440, 2490)])
    bp.red_text('WHAT WAS INSIDE?', 720, 2462, 46, anchor='ms')
    bp.stage('chest')
    bp.fold(xs=(720,), ys=(1280,), wear=0.7)
    bp.stain(1250, 1500, 70, 0.6)
    bp.save(str(out / 'sheet.png'), str(out / 'sheet'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_poster(out)
    paint_sheet(out)


PH = 2560
A = ['poster/%s.png' % n for n in ('00_paper', '01_lock', '02_names', '03_code', '04_place', '05_aged', '06_final')]
B = ['sheet/%s.png' % n for n in ('00_sheet', '01_rings', '02_code', '03_timeline', '04_chest', '05_final')]

EPISODE = dict(
    chapter='The shipwreck lock code',
    title="This Lock Sank in 1583. Scientists Just Cracked Its Code #shorts",
    description=("On 28 December 1583 the Ann Francis, sailing home from Spain, was driven onto Margam Beach near Port Talbot "
                 "in Wales. Its treasure was recovered from the sand between 1996 and 2017 and is now owned by Amgueddfa Cymru "
                 "- Museum Wales. One piece is a brass combination padlock with four letter rings that still move. Researchers "
                 "at Cardiff University scanned it with micro-CT, built a 3D image of the hidden mechanism without opening it, "
                 "and saw which letters the notches line up with: A-N-C-E. The lock lay next to Spanish silver coins and "
                 "probably secured a small chest - what was in it is unknown. It is on show in 'Tides of Treasure' at the "
                 "National Waterfront Museum in Swansea until September 2027.\n\n"
                 "Proven: the 1583 wreck, the lock and its code ANCE.\n"
                 "Debated: why the owner chose ANCE, and what the chest held.\n\n"
                 "Sources: Cardiff University / Amgueddfa Cymru announcement (ScienceDaily), Fox Weather.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 8 Dec 2026.\n"
                 "(Discovery news #7, concrete find + contrast)"),
    tags=['shipwreck', 'ann francis', 'padlock', 'combination lock', 'cardiff university', 'museum wales',
          'margam', 'wales', 'ct scan', 'archaeology', 'treasure', 'discovery', 'news'],
    voice='bm_george',
    punch=0.08,
    say={'Margam': 'Mar-gam'},
    lines=["This padlock went down with a treasure ship.",
           "The Ann Francis sank off Wales in fifteen eighty-three. For over four hundred years the lock lay in the sand. Its code was lost.",
           "Then Cardiff University scanned it with a micro CT scanner and saw where the hidden notches line up. The code: A, N, C, E.",
           "It lay beside Spanish silver coins and probably locked a small chest. What was inside, nobody knows.",
           "Proven: the wreck, the lock and its code. Debated: why the owner chose those four letters."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    plates=[dict(stages=A, show=[(0, 1), ('L1', 2), ('L2:code', 3), ('L3', 4), ('L4', 6)]),
            dict(stages=B, show=[(0, 1), ('L2:notches', 2), ('L2:code', 3), ('L3', 4)])],
    camera=[(0, 720, 1450, 1500), ('L0.end', 720, 1450, 1650),
            ('L1+0.1', 720, 900, 1900), ('L1:four', 720, 1250, 2560), ('L1:code', 720, 1500, 1600),
            ('L1.end', 720, 1500, 1650),
            ('L2-0.1', 720, PH + 850, 1700), ('L2:notches', 720, PH + 860, 1680), ('L2:code', 720, 1500, 1500),
            ('L2.end', 720, 1520, 1550),
            ('L3-0.1', 720, PH + 2015, 1090), ('L3:small', 720, PH + 1990, 1000), ('L3:nobody', 720, PH + 2015, 1090),
            ('L3.end', 720, PH + 2015, 1090),
            ('L4-0.1', 720, 1280, 2560), ('L4:debated', 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1-0.1', text='NEW FIND', font='AlfaSlabOne-400', size=72, paper=(178, 30, 24), ink=(250, 246, 238),
                tape=False, x=540, y=230, rot=0),
           dict(at=0, until='L1-0.1', text='LOCKED SINCE 1583', font='AlfaSlabOne-400', size=68, paper=(252, 250, 246),
                x=540, y=370, rot=-2)],
    stamps=[dict(at='L4:proven', text='PROVEN', size=84, color=(30, 70, 52), x=300, y=700, rot=-5),
            dict(at='L4:debated', text='DEBATED', size=84, color=(160, 32, 24), x=800, y=760, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
