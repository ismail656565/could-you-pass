"""Myth Dug Up #045 (MYTH BUSTED #1) — Viking horned helmets: almost everyone pictures Vikings in horned helmets.
No horned helmet from the Viking Age has ever been found; the best preserved Viking helmet (Gjermundbu, Norway,
made c. 950-975, found 1943) is a rounded iron cap with a spectacle guard. The horns were popularised in the 19th
century, above all by Carl Emil Doepler's costumes for Wagner's "Ring" cycle (first staged in full at Bayreuth, 1876).
Plates: (A) a two-colour letterpress poster of the MYTH — one huge horned helmet (own design), a big red X printed
over it at the bust; (B) a letterpress poster of the REAL thing — a rounded cap with spectacle guard and mail (own
Gjermundbu-type drawing, schematic) above a little opera stage (curtains, footlights, a horned-helmet silhouette)
dated 1876. Objects only, no people, no portraits.
Facts (National Museum of Denmark, "Helmets" (Viking Age weapons); Museum of Cultural History, Univ. of Oslo,
"A powerful chieftain with a helmet" (Gjermundbu); History.com, "Did Vikings really wear horned helmets?"):
- NatMus DK: "There is only one preserved helmet from the Viking Age and this does not have horns"; it comes from a
  warrior's grave at Gjermundbu, Norway. "None of the contemporary sources mention Vikings wearing horned
  headgear"; in battle horns "would get in the way". (Horned figures exist in ritual art, e.g. on the Oseberg
  tapestry - so ritual horned headgear is not ruled out.)
- KHM Oslo: the Gjermundbu helmet was made between 950 and 975, with a metal frame around the eyes "like glasses".
- History.com: archaeologists "have yet to uncover a Viking-era helmet embellished with horns"; the Gjermundbu
  helmet was found in Norway in 1943 (rounded iron cap, eye-and-nose guard, no horns); the image grew in the 1800s
  (painter Gustav Malmström) and was cemented when costume designer Carl Emil Doepler made horned helmets for
  Wagner's Ring cycle in the 1870s (premiere of the full cycle: Bayreuth, 1876).
- Older horned helmets do exist, from the Nordic Bronze Age (e.g. Veksø, Denmark) - long before the Vikings.
Wording note: a second, partial Viking-Age helmet (Yarm, England) has been identified, so the script says "best
preserved", not "only".
Facts as of 19 Dec 2026."""
from pathlib import Path
import numpy as np
from letterpress import Letterpress, RED, BLACK

W, H = 1440, 2560
CX = 720


def press(lp, name):
    lp.press(RED); lp.press(BLACK); lp.stage(name)


def dome(cx, cy, rx, ry, n=40):
    """upper half-ellipse from left to right (y down)"""
    return [(cx - rx * np.cos(a), cy - ry * np.sin(a)) for a in np.linspace(0, np.pi, n)]


def horn(side, x0, y0, s=1.0):
    """a curved horn growing out of the side of the cap, as a polygon (side=-1 left, +1 right)"""
    t = np.linspace(0, 1, 30)
    # centre line: out sideways, then sweeping up and slightly inward to the tip
    cx = x0 + side * s * (330 * np.sin(t * np.pi * 0.62) - 40 * t)
    cy = y0 - s * (40 * t + 640 * t ** 1.6)
    w = s * (95 * (1 - t) ** 0.8 + 6)
    dx, dy = np.gradient(cx), np.gradient(cy)
    nl = np.hypot(dx, dy) + 1e-6
    nx, ny = -dy / nl, dx / nl
    left = list(zip(cx + nx * w / 2, cy + ny * w / 2))
    right = list(zip(cx - nx * w / 2, cy - ny * w / 2))
    return left + right[::-1]


def paint_myth(out):
    lp = Letterpress(W, H, seed=451)
    lp.paper()
    lp.border(60, 60, W - 60, H - 60, weight=5)
    lp.type_line('AS EVERYONE PICTURES IT', 230, W - 230, 2380, 60, face='gothic', ink=BLACK)
    press(lp, 'paper')
    # the cap: dome + brim band + nose guard
    capy = 1500
    cap = lp.poly(dome(CX, capy, 400, 470) + [(CX + 400, capy), (CX - 400, capy)])
    band = lp.poly([(CX - 425, capy - 20), (CX + 425, capy - 20), (CX + 425, capy + 95), (CX - 425, capy + 95)])
    nose = lp.poly([(CX - 38, capy + 90), (CX + 38, capy + 90), (CX + 30, capy + 360), (CX - 30, capy + 360)])
    lp.hatch(cap * lp.ramp((CX - 400, capy - 470), (CX + 400, capy)), angle=30, spacing=11)
    lp.key(cap, width=6, heavy=12)
    lp.tint(band, ink=RED)
    lp.key(band, width=5, heavy=9)
    lp.solid(nose, ink=BLACK)
    for k in range(9):                                  # rivets on the band
        x = CX - 360 + k * 90
        lp.solid(lp.ellipse(x, capy + 38, 14, 14), ink=BLACK)
    # a ridge down the middle of the dome
    lp.solid(lp.poly([(CX - 18, capy - 470), (CX + 18, capy - 470), (CX + 22, capy - 20), (CX - 22, capy - 20)]), ink=BLACK)
    press(lp, 'cap')
    for side in (-1, 1):
        hm = lp.poly(horn(side, CX + side * 330, capy - 170))
        lp.tint(hm, ink=RED)
        lp.hatch(hm, angle=60 * side, spacing=10, lo=0.3)
        lp.key(hm, width=6, heavy=11)
        # ring bands on the horn
        for t in (0.25, 0.45, 0.65):
            P = horn(side, CX + side * 330, capy - 170)
            i = int(t * 30)
            a, b = P[i], P[59 - i]
            lp.line([a, b], width=7)
    press(lp, 'horns')
    # the bust: a huge red X over the whole helmet
    xm = np.maximum(lp.tube([(230, 700), (1210, 2050)], w0=95), lp.tube([(1210, 700), (230, 2050)], w0=95))
    lp.solid(xm, ink=RED)
    press(lp, 'cross')
    lp.save(str(out / 'myth.png'), stages_dir=str(out / 'myth'))


def paint_real(out):
    lp = Letterpress(W, H, seed=452)
    lp.paper()
    lp.border(60, 60, W - 60, H - 60, weight=5)
    lp.type_line('THE REAL ONE', 170, W - 170, 330, 150, face='clarendon', ink=BLACK)
    lp.type_line('GJERMUNDBU  ·  NORWAY  ·  10TH CENTURY', 190, W - 190, 430, 46, face='gothic', ink=RED)
    press(lp, 'head')
    capy = 1180
    cap = lp.poly(dome(CX, capy, 360, 600) + [(CX + 360, capy), (CX - 360, capy)])
    lp.hatch(cap * lp.ramp((CX - 360, capy - 600), (CX + 360, capy)), angle=25, spacing=10)
    lp.key(cap, width=6, heavy=12)
    # iron bands: brow band, front-to-back band, side-to-side band
    brow = lp.poly([(CX - 372, capy - 50), (CX + 372, capy - 50), (CX + 372, capy + 20), (CX - 372, capy + 20)])
    vert = lp.poly([(CX - 32, capy - 600), (CX + 32, capy - 600), (CX + 32, capy), (CX - 32, capy)])
    ring = lp.poly([(CX - 345, capy - 230), (CX + 345, capy - 230), (CX + 330, capy - 175), (CX - 330, capy - 175)])
    bands = np.maximum(np.maximum(brow, vert), ring)
    lp.clear(bands)
    lp.hatch(bands, angle=-30, spacing=6, lo=0.6)
    lp.key(bands, width=5, heavy=9)
    for k in range(8):                                  # rivets on the brow band
        lp.solid(lp.ellipse(CX - 315 + k * 90, capy - 15, 11, 11), ink=BLACK)
    lp.solid(lp.ellipse(CX, capy - 600, 30, 24), ink=BLACK)       # spike knob on top
    press(lp, 'cap')
    # spectacle guard: two eye rings + nose bar
    guard = np.zeros((H, W), np.float32)
    for ex in (CX - 135, CX + 135):
        guard = np.maximum(guard, lp.ellipse(ex, capy + 120, 118, 92) - lp.ellipse(ex, capy + 125, 82, 60))
    guard = np.maximum(guard, lp.poly([(CX - 26, capy + 10), (CX + 26, capy + 10), (CX + 20, capy + 260), (CX - 20, capy + 260)]))
    guard = np.clip(guard, 0, 1)
    lp.solid(guard, ink=BLACK)
    press(lp, 'guard')
    # the opera stage: proscenium, red curtains, footlights, a horned helmet silhouette on stage
    sx0, sx1, sy0, sy1 = 210, 1230, 1820, 2330
    lp.type_line('BAYREUTH 1876', 220, W - 220, 1780, 120, face='clarendon', ink=RED, shade=(8, 6, BLACK, 4))
    lp.border(sx0, sy0, sx1, sy1, weight=8)
    cur_l = lp.poly([(sx0 + 15, sy0 + 15), (sx0 + 300, sy0 + 15), (sx0 + 160, sy0 + 260), (sx0 + 210, sy1 - 60),
                     (sx0 + 15, sy1 - 60)])
    cur_r = lp.poly([(sx1 - 15, sy0 + 15), (sx1 - 300, sy0 + 15), (sx1 - 160, sy0 + 260), (sx1 - 210, sy1 - 60),
                     (sx1 - 15, sy1 - 60)])
    for c in (cur_l, cur_r):
        lp.tint(c, ink=RED)
        lp.hatch(c, angle=90, spacing=22, lo=0.3)
    sil_cap = lp.poly(dome(CX, 2190, 120, 140) + [(CX + 120, 2190), (CX - 120, 2190)])
    sil = np.maximum(sil_cap, lp.poly([(CX - 130, 2180), (CX + 130, 2180), (CX + 130, 2215), (CX - 130, 2215)]))
    for side in (-1, 1):
        sil = np.maximum(sil, lp.poly(horn(side, CX + side * 100, 2140, s=0.33)))
    lp.solid(np.clip(sil, 0, 1), ink=BLACK)
    lp.rule(sx0 + 20, sx1 - 20, sy1 - 45, weight=6)
    for k in range(10):
        lp.solid(lp.ellipse(sx0 + 110 + k * 90, sy1 - 22, 18, 10), ink=RED)
    lp.type_line("WAGNER'S RING  ·  COSTUMES: C. E. DOEPLER", 200, W - 200, 2430, 44, face='gothic', ink=BLACK)
    press(lp, 'opera')
    lp.fold('h', 1600, depth=0.4); lp.tone_edges(); lp.foxing(n=60); lp.tack(110, 110); lp.tack(W - 110, 110)
    lp.stage('aged')
    lp.save(str(out / 'real.png'), stages_dir=str(out / 'real'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_myth(out)
    paint_real(out)


PH = 2560
A = ['myth/%s.png' % n for n in ('00_paper', '01_cap', '02_horns', '03_cross')] + ['myth.png']
B = ['real/%s.png' % n for n in ('00_head', '01_cap', '02_guard', '03_opera', '04_aged')] + ['real.png']

EPISODE = dict(
    chapter="Viking Horns",
    title="Vikings Never Wore Horned Helmets. Blame an Opera. #shorts",
    description=("Almost everyone pictures Vikings in horned helmets. But archaeologists have never found a horned "
                 "helmet from the Viking Age. The best preserved Viking helmet, found in a warrior's grave at "
                 "Gjermundbu in Norway in 1943 and made around 950-975, is a rounded iron cap with a guard around the "
                 "eyes like a pair of glasses - and no horns. No writer of the Viking Age mentions horned helmets. "
                 "The image grew in the 1800s and was fixed for good when costume designer Carl Emil Doepler put "
                 "horns on the helmets for Richard Wagner's Ring cycle, staged at Bayreuth in 1876. (Real horned "
                 "helmets do exist - from the Nordic Bronze Age, long before the Vikings.)\n\n"
                 "Busted: Vikings in horned battle helmets.\n"
                 "Still true: Vikings crossed the Atlantic.\n"
                 "Debated: whether horned headgear was ever worn in rituals (horned figures appear in Viking-Age art).\n\n"
                 "Sources: National Museum of Denmark, Museum of Cultural History (University of Oslo), History.com.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 19 Dec 2026.\n"
                 "(Myth busted)"),
    tags=['vikings', 'viking helmet', 'horned helmet', 'myth busted', 'gjermundbu helmet', 'wagner', 'ring cycle',
          'carl emil doepler', 'norse', 'history myths', 'ancient history', 'history shorts'],
    voice='bm_george',
    punch=0.08,
    say={'Doepler': 'Derpler', 'Wagner\'s': 'Vahgner\'s'},
    lines=["Picture a Viking. Horns, right?",
           "But archaeologists have never found a single horned helmet from the Viking Age.",
           "The best preserved one, dug up in Norway in nineteen forty-three, is a round iron cap with a guard around the eyes. No horns.",
           "And no writer of the Viking Age ever mentions them.",
           "The horns came from opera. For Wagner's Ring, staged in eighteen seventy-six, designer Carl Emil Doepler put horns on the helmets.",
           "Busted: horned helmets. Still true: Vikings crossed the Atlantic."],
    gaps=[0.15, 0.3, 0.35, 0.3, 0.35, 0.4],
    display=[(2, 'nineteen', '1943,'), (2, 'forty-three,', ''), (4, 'eighteen', '1876,'), (4, 'seventy-six,', '')],
    plates=[dict(stages=A, show=[(0, 2), ('L1:never', 3)]),
            dict(stages=B, show=[(0, 0), ('L2-0.1', 1), ('L2:guard', 2), ('L4-0.1', 3), ('L4:doepler', 4)])],
    camera=[(0, 720, 1290, 2520), ('L0.end', 720, 1300, 2480),
            ('L1-0.1', 720, 1300, 2400), ('L1:never', 720, 1380, 2560), ('L1.end', 720, 1350, 2400),
            ('L2-0.1', 720, PH + 1000, 1900), ('L2:norway', 720, PH + 1050, 1750), ('L2:iron', 720, PH + 1000, 1500), ('L2:guard', 720, PH + 1150, 1600),
            ('L2:horns', 720, PH + 1050, 2000), ('L2.end', 720, PH + 1000, 2050),
            ('L3-0.1', 720, PH + 1100, 2300), ('L3.end', 720, PH + 1150, 2400),
            ('L4-0.1', 720, PH + 1560, 2000), ('L4:eighteen', 720, PH + 1580, 1960), ('L4:doepler', 720, PH + 1500, 2100),
            ('L4.end', 720, PH + 1400, 2300),
            ('L5-0.1', 720, PH + 1280, 2560), ('END', 720, PH + 1280, 2560)],
    cards=[dict(at=0, until='L1:never', text='MYTH', font='AlfaSlabOne-400', size=130, paper=(24, 20, 18),
                ink=(214, 60, 44), tape=False, x=540, y=170, rot=-3)],
    stamps=[dict(at='L2:horns', until='L4-0.1', text='REAL', size=96, color=(30, 70, 52), x=820, y=1720, rot=-6),
            dict(at='L5:busted', text='BUSTED', size=66, color=(160, 32, 24), x=215, y=1000, rot=-8),
            dict(at='L5:still', text='TRUE', size=72, color=(30, 70, 52), x=870, y=1010, rot=6)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L5', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L5', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
