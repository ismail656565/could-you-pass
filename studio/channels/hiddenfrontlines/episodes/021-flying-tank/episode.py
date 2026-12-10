"""HiddenFrontlines #021 — format A (absurd object): the Antonov A-40 'flying tank' (blueprint).
Facts (Wikipedia 'Antonov A-40', citing Winchester, The World's Worst Aircraft, 2005, and Gunston, Osprey Encyclopedia
of Russian Aircraft, 1995; War History Online 'The Tank That Flew (Once)'; SlashGear 'The Remarkable Story Of The 1940s
Flying Tank'): a Soviet T-60 light tank fitted with biplane glider wings and a twin-boom tail; on its only flight,
2 September 1942 (near Monino), a TB-3 bomber towed it, with test/glider pilot Sergei Anokhin inside the tank; the
ammunition, headlights and most of the fuel were removed to save weight; the bomber's engines overheated from the
weight and drag, so the tank was released early; Anokhin glided it to a landing in a field, the wings were detached
and he drove it back to base. No aircraft was powerful enough to tow it, so the project was abandoned."""
from pathlib import Path
from blueprint import Blueprint

ST = ['print/%s.png' % n for n in ('00_tank', '01_callouts', '02_tow', '03_field')]


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    W, H = 1440, 2560
    bp = Blueprint(W, H, seed=71)
    bp.border(50, 50, W - 50, H - 50, zones=(4, 8), size=18)
    bp.text('LIGHT TANK WITH GLIDER WINGS', W / 2, 200, 40, 'ms', pen=2.2, spacing=0.16)
    bp.text('SIDE ELEVATION', W / 2, 256, 28, 'ms')
    # wings (biplane) + struts + twin-boom tail
    bp.box(366, 560, 1088, 620, 'heavy'); bp.box(398, 760, 1056, 815, 'heavy')
    bp.hatch([[(366, 560), (1088, 560), (1088, 620), (366, 620)]], angle=45, spacing=16, pen='fine')
    for x in (440, 600, 832, 980):
        bp.line([(x, 620), (x, 760)], 'medium'); bp.line([(x, 620), (x + 48, 760)], 'thin')
    bp.line([(1056, 690), (1190, 690)], 'heavy'); bp.line([(1056, 740), (1190, 740)], 'heavy')
    bp.box(1170, 570, 1220, 800, 'heavy')
    bp.line([(656, 815), (640, 880)], 'medium'); bp.line([(800, 815), (816, 880)], 'medium')
    # the tank
    bp.line([(496, 1010), (528, 900), (936, 900), (960, 1010)], 'heavy', closed=True)
    bp.line([(592, 900), (612, 830), (776, 830), (796, 900)], 'heavy', closed=True)
    bp.line([(776, 860), (912, 855)], 'heavy')                              # gun barrel (empty)
    bp.box(480, 1010, 976, 1110, 'heavy')
    for k in range(6):
        bp.circle(528 + k * 80, 1060, 32, 'medium'); bp.circle(528 + k * 80, 1060, 10, 'thin')
    bp.ground([(200, 1120), (1240, 1120)])
    bp.stage('tank')
    bp.leader([(420, 590), (360, 400), (390, 400)], 'GLIDER WINGS', size=30)
    bp.leader([(1200, 640), (1130, 400), (1100, 400)], 'TAIL', size=30)
    bp.leader([(720, 960), (560, 1300), (590, 1300)], 'REAL TANK — NO AMMO', size=30)
    bp.stage('callouts')
    bp.view_title(720, 1560, 'TEST FLIGHT', 'NOT TO SCALE', size=30)
    bp.box(150, 1620, 1290, 2420, 'heavy')
    # bomber (left, side view)
    bp.line([(200, 1760), (560, 1740), (600, 1760), (560, 1790), (200, 1790)], 'heavy', closed=True)
    bp.line([(200, 1760), (180, 1680), (240, 1680), (260, 1760)], 'heavy', closed=True)
    bp.box(330, 1745, 470, 1765, 'medium')
    for x in (380, 450):
        bp.circle(x, 1735, 14, 'thin')
    # winged tank (small)
    bp.box(860, 1820, 1060, 1840, 'heavy'); bp.box(880, 1870, 1040, 1910, 'heavy')
    bp.line([(900, 1840), (900, 1870)], 'thin'); bp.line([(1020, 1840), (1020, 1870)], 'thin')
    bp.line([(1060, 1850), (1120, 1850)], 'medium'); bp.box(1110, 1815, 1125, 1870, 'medium')
    bp.dashed([(600, 1775), (860, 1860)], 'medium')
    bp.text('TOW', 700, 1790, 24, 'ms')
    bp.red([(705, 1790), (755, 1840)], width=5.0); bp.red([(755, 1790), (705, 1840)], width=5.0)
    bp.red_text('ENGINES OVERHEAT — LET GO', 230, 1900, 34, rot=-3)
    bp.stage('tow')
    field = [(150, 2290), (1290, 2290)]
    bp.ground(field)
    glide = [(960, 1920), (1050, 2050), (1130, 2200), (1180, 2270)]
    bp.dashed(glide, 'medium')
    bp.arrowhead(glide[-1], (50, 70), size=20)
    bp.line([(1150, 2270), (450, 2270)], 'medium')
    bp.arrowhead((450, 2270), (-1, 0), size=22)
    bp.red_text('LANDS IN A FIELD', 820, 2200, 34, rot=-3)
    bp.red_text('DRIVES BACK TO BASE', 300, 2370, 34, rot=-2)
    bp.stage('field')
    bp.fold(xs=(720,), ys=(1280,), wear=0.8)
    bp.stain(1220, 1450, 70, 0.5)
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
    chapter='The Flying Tank',
    title="The Soviets Built a Flying Tank. It Flew Once. #shorts",
    description=("In 1942 Soviet designer Oleg Antonov's team fitted a T-60 light tank with biplane glider wings and a "
                 "tail: the A-40, or 'Krylya Tanka' (tank wings). On its only flight, on 2 September 1942, a TB-3 "
                 "bomber towed it into the air with test pilot Sergei Anokhin inside. To save weight, the ammunition, "
                 "the headlights and most of the fuel had been removed. The bomber's engines overheated from the "
                 "weight and drag, so the tank was released early. Anokhin glided it down to a field, the wings came "
                 "off, and he drove the tank back to base. No aircraft was powerful enough to tow it, so the project "
                 "was abandoned.\n"
                 "Sources: War History Online 'The Tank That Flew (Once)'; SlashGear 'The Remarkable Story Of The "
                 "1940s Flying Tank'; Jim Winchester, 'The World's Worst Aircraft' (2005).\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['flying tank', 'antonov a-40', 'krylya tanka', 'weird war tech', 'ww2 weapons', 'soviet tank',
          'military history', 'ww2 history', 'shorts'],
    voice='am_michael',
    punch=0.08,
    lines=["The Soviets built a tank with wings.",
           "And it actually flew, towed into the sky behind a bomber.",
           "A test pilot sat inside the tank, steering it like a glider.",
           "To save weight, they took out the ammunition, the headlights and most of the fuel.",
           "Still, the bomber's engines began to overheat. So it let the tank go.",
           "The pilot glided down into a field, dropped the wings, and drove back to base.",
           "No plane was strong enough to tow it into battle. It flew only once."],
    gaps=[0.15, 0.35, 0.35, 0.35, 0.35, 0.35, 0.4],
    plates=[dict(stages=ST, show=[(0, 0), ('L1:towed', 2), ('L5', 3)])],
    camera=C((0, 720, 1000, 1900), ('L0.end', 720, 960, 1800), ('L1', 720, 1500, 2300), ('L1:towed', 720, 1780, 1500),
            ('L2', 720, 900, 1700), ('L2.end', 720, 960, 1300), ('L3', 700, 1000, 1500), ('L3.end', 760, 1000, 1200),
            ('L4', 560, 1800, 1500), ('L4.end', 720, 1860, 1300), ('L5', 820, 2050, 1500), ('L5.end', 720, 2150, 1400),
            ('L6', 720, 1280, 2360), ('END', 720, 1280, 2360)),
    cards=[dict(at=0, until='L1-0.2', text='FLYING TANK', font='AlfaSlabOne-400', size=100, paper=(255, 214, 40),
                ink=(20, 20, 20), tape=False, x=540, y=1380, rot=-3)],
    caption=dict(y=0.88),
    stamps=[dict(at='L6:once', text='FLEW ONCE', size=110, color=(170, 30, 24), x=540, y=300, rot=-7)],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.2, 0.35), pulse=True)),
                         ('L2', 'L5', ['Esus', 'Dm9'], dict(bright=(0.35, 0.5), pulse=True, ticks=True)),
                         ('L5', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.4, 0.25), gain=(1, 0.0)))]),
)
