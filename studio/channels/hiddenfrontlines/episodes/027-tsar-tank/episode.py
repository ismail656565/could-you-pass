"""HiddenFrontlines #027 — format A (absurd giant object): the Russian 'Tsar Tank' (Lebedenko tank), blueprint.
Facts (Military History Matters, David Porter, 'Tsar Tank'; Wikipedia 'Tsar Tank'; National Interest 'Meet Russia's
World War I Lebedenko Tzar Tank'): designed by Nikolay Lebedenko, work began 1914; two main (front) wheels about
9 metres across, a much smaller tail wheel at the back steered; trials in August 1915 about 60 km from Moscow; on soft
ground the small tail wheel bogged down (centre of gravity too far aft); attempts to free it failed, the army judged it
too vulnerable to artillery and refused more funding; the prototype was abandoned where it was stuck and the rusting
remains were scrapped in 1923."""
from pathlib import Path
from blueprint import Blueprint

ST = ['print/%s.png' % n for n in ('00_tank', '01_callouts', '02_stuck', '03_left')]


def soldier(bp, x, ground, h=180):
    """tiny stick soldier for scale"""
    head = h * 0.12
    bp.circle(x, ground - h + head, head, 'medium')
    bp.line([(x, ground - h + 2 * head), (x, ground - h * 0.45)], 'medium')
    bp.line([(x, ground - h * 0.45), (x - h * 0.12, ground)], 'medium')
    bp.line([(x, ground - h * 0.45), (x + h * 0.12, ground)], 'medium')
    bp.line([(x - h * 0.16, ground - h * 0.68), (x + h * 0.16, ground - h * 0.68)], 'medium')


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    W, H = 1440, 2560
    bp = Blueprint(W, H, seed=27)
    bp.border(50, 50, W - 50, H - 50, zones=(4, 8), size=18)
    bp.text('WHEELED TANK, 1915', W / 2, 200, 40, 'ms', pen=2.2, spacing=0.16)
    bp.text('SIDE ELEVATION', W / 2, 256, 28, 'ms')
    GX, GY, R = 620, 1060, 380
    G = GY + R                                                          # ground line
    # giant front wheel: rim, hub, 12 spokes
    bp.circle(GX, GY, R, 'heavy'); bp.circle(GX, GY, R - 26, 'medium'); bp.circle(GX, GY, 46, 'heavy')
    import math
    for k in range(12):
        a = k * math.pi / 6
        bp.line([(GX + 46 * math.cos(a), GY + 46 * math.sin(a)), (GX + (R - 26) * math.cos(a), GY + (R - 26) * math.sin(a))], 'medium')
    # hull across the hub, turret on top, long boom to the small tail wheel
    bp.box(430, GY - 90, 820, GY + 70, 'heavy')
    bp.hatch([[(430, GY - 90), (820, GY - 90), (820, GY + 70), (430, GY + 70)]], angle=45, spacing=16, pen='fine')
    bp.box(540, GY - 210, 680, GY - 90, 'heavy')
    bp.line([(680, GY - 160), (800, GY - 170)], 'heavy')
    bp.line([(820, GY - 30), (1100, G - 70)], 'heavy'); bp.line([(820, GY + 40), (1100, G - 40)], 'heavy')
    bp.circle(1120, G - 55, 55, 'heavy'); bp.circle(1120, G - 55, 14, 'thin')
    bp.ground([(160, G), (1290, G)])
    soldier(bp, 1010, G, 180)
    bp.stage('tank')
    bp.dim((GX - R, G), (GX - R, GY - R), -60, text='9 M', size=40)
    bp.leader([(1120, G - 110), (1130, 820), (1100, 820)], 'TAIL WHEEL', size=30)
    bp.leader([(1010, G - 190), (1060, 1180), (1030, 1180)], 'SOLDIER, 1.8 M', size=26)
    bp.stage('callouts')
    bp.view_title(720, 1470, 'FIRST TRIAL, AUGUST 1915', 'TAIL WHEEL DETAIL', size=30)
    bp.box(150, 1530, 1290, 2170, 'heavy')
    # soft ground with the sunk tail wheel
    mud = [(170, 1950), (1270, 1950), (1270, 2150), (170, 2150)]
    bp.hatch([mud], angle=-30, spacing=14, pen='fine')
    bp.line([(170, 1950), (1270, 1950)], 'thick')
    bp.circle(760, 1980, 150, 'heavy'); bp.circle(760, 1980, 34, 'heavy')
    bp.line([(170, 1650), (690, 1870)], 'heavy'); bp.line([(170, 1710), (690, 1920)], 'heavy')
    for dx in (-200, -120, 120, 200):
        bp.line([(760 + dx, 1940), (760 + dx * 1.2, 1900)], 'thin')
    bp.red_text('STUCK', 520, 1790, 72, rot=-5)
    bp.red([(600, 1980), (920, 1980)], width=5.0)
    bp.stage('stuck')
    bp.red_text('LEFT WHERE IT STOOD', 330, 1640, 36, rot=-3)
    bp.red_text('SCRAPPED 1923', 700, 2110, 44, rot=-4)
    bp.stage('left')
    bp.fold(xs=(720,), ys=(1280,), wear=0.8)
    bp.stain(1230, 1650, 70, 0.5)
    bp.save(str(out / 'print.png'), str(out / 'print'))


def C(*keys):
    """keep the 9:16 view (incl. the 8 % punch zoom) inside the plate"""
    out = []
    for t, x, y, h in keys:
        h = min(h, 2360); e = h * 1.08
        hw = e * 9 / 32 + 8
        out.append((t, min(max(x, hw), 1440 - hw), min(max(y, e / 2 + 8), 2560 - e / 2 - 8), h))
    return out


EPISODE = dict(
    chapter='The Tsar Tank',
    title="Russia Built a Tank With 9-Metre Wheels. It Got Stuck. #shorts",
    description=("In 1914–15 Russian engineer Nikolay Lebedenko built the 'Tsar Tank': a machine on two giant front "
                 "wheels, each about 9 metres across – taller than a house – with a much smaller wheel at the back for "
                 "steering. At its first trial in August 1915, about 60 km from Moscow, it rolled well on firm ground – "
                 "until the small back wheel sank into soft ground. The machine was too heavy at the rear, and every "
                 "attempt to free it failed. The army judged it too vulnerable to artillery and stopped the funding. "
                 "The prototype was left where it stood and was scrapped in 1923.\n"
                 "Sources: Military History Matters, 'Tsar Tank' (David Porter); The National Interest, 'Meet Russia's "
                 "World War I Lebedenko Tzar Tank'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['tsar tank', 'lebedenko tank', 'weird war tech', 'ww1 weapons', 'russian tank', 'military history',
          'ww1 history', 'failed weapons', 'shorts'],
    voice='am_michael',
    punch=0.08,
    lines=["Russia built a tank with wheels taller than a house.",
           "Each front wheel was about nine metres high.",
           "A tiny wheel at the back did all the steering.",
           "In August nineteen fifteen, the giant rolled out for its first trial.",
           "Then that little back wheel sank into soft ground. It was stuck.",
           "Every attempt to pull it free failed, and the army stopped paying.",
           "It was left where it stood, and scrapped in nineteen twenty-three."],
    display=[(1, 'nine', '9'), (3, 'nineteen', '1915,'), (3, 'fifteen,', ''), (6, 'nineteen', '1923.'),
             (6, 'twenty-three.', '')],
    gaps=[0.15, 0.35, 0.35, 0.35, 0.35, 0.35, 0.4],
    plates=[dict(stages=ST, show=[(0, 1), ('L4', 2), ('L6', 3)])],
    camera=C((0, 720, 1050, 2000), ('L0.end', 700, 1060, 1850), ('L1', 600, 1060, 1500), ('L1.end', 560, 1080, 1300),
            ('L2', 1000, 1250, 1300), ('L2.end', 1040, 1300, 1100), ('L3', 720, 1050, 2100), ('L3.end', 720, 1100, 1900),
            ('L4', 720, 1850, 1300), ('L4.end', 760, 1880, 1150), ('L5', 720, 1600, 2300), ('L5.end', 720, 1700, 2100),
            ('L6', 720, 1742, 1500), ('END', 720, 1280, 2360)),
    cards=[dict(at=0, until='L1-0.2', text='9 METRES', font='AlfaSlabOne-400', size=100, paper=(255, 214, 40),
                ink=(20, 20, 20), tape=False, x=540, y=1500, rot=-3)],
    caption=dict(y=0.88),
    stamps=[dict(at='L4:stuck', text='STUCK', size=120, color=(170, 30, 24), x=540, y=300, rot=-7)],
    music=dict(sections=[(0, 'L3', ['Dm9', 'Am9'], dict(bright=(0.2, 0.35), pulse=True)),
                         ('L3', 'L5', ['Esus', 'Dm9'], dict(bright=(0.35, 0.5), pulse=True, ticks=True)),
                         ('L5', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.4, 0.25), gain=(1, 0.0)))]),
)
