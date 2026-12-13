"""PlotMelt #033 — RULE STORY #3: "Nobody in our building presses 7. My brother did." (original, kid-friendly creepy).
Colour code: warm yellow = safe (our elevator, our floor), red = danger (button 7, floor seven's doors).
Plate 1: elevator panel close-up, button 7 taped over with "NEVER" -> the brother peels the tape, 7 glows red.
Plate 2: floor seven through the open elevator doors: looks like ours -> every door red, ours open -> Mom waving us in.
Plate 3: inside the elevator: the real Mom, right next to us, holding my hand. Open ending.
Hand-inked cartoon (claude-drawing-skill: cartoon). No gore."""
from pathlib import Path
import numpy as np
from cartoon import Cartoon

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
WARM, WARM_D = '#f6d98a', '#e0b85a'
STEEL, STEEL_D = '#cfc8b4', '#a9a18a'
REDC, RED_D = '#e0342e', '#a81f1a'
TAPE = '#f1e4b0'
SKIN, SKIN_D = '#f3c9a0', '#d9a77c'
HAIR = '#6a3e22'
DOOR_Y, DOOR_Y_D = '#e8b24a', '#c08a2a'


def poly(*p): return Cartoon.densify(np.array(p, np.float32))


def bg(c, col):
    c.paper()
    c.fill(poly((0, 0), (W, 0), (W, PH), (0, PH)), col, knock=False)


def button(c, x, y, n, lit=None):
    c.shape(E(x, y, 118, 118), STEEL_D, width=8)
    c.shape(E(x, y, 92, 92), lit or '#f4f0e4', width=6)
    c.note(str(n), x, y + 6, 110, anchor='m', colour='#ffffff' if lit else '#2a2620')


def mom(c, x, y, s=1.0, mood='smile', dress=WARM, wave=False, hand=None):
    c.shape(E(x, y - 10 * s, 140 * s, 135 * s), HAIR, width=7)                   # hair
    c.shape(poly((x - 120 * s, y + 110 * s), (x + 120 * s, y + 110 * s), (x + 190 * s, y + 560 * s),
                 (x - 190 * s, y + 560 * s)), dress, shade=(darker(dress), 8, 8), width=8)   # dress
    if wave:
        c.arm((x + 110 * s, y + 170 * s), (x + 260 * s, y - 60 * s), bend=0.2, width=14 * s, hand=34 * s, glove=SKIN)
    if hand:
        c.arm((x - 110 * s, y + 170 * s), hand, bend=-0.2, width=16 * s, hand=34 * s, glove=SKIN)
    c.shape(E(x, y + 10 * s, 100 * s, 110 * s), SKIN, shade=(SKIN_D, 6, 6), width=7)  # face
    c.shape(poly((x - 105 * s, y - 20 * s), (x - 60 * s, y - 95 * s), (x + 60 * s, y - 95 * s),
                 (x + 105 * s, y - 20 * s), (x, y - 60 * s)), HAIR, width=6)    # bangs
    c.face(x, y + 30 * s, 130 * s, mood)


def darker(h):
    h = h.lstrip('#'); r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return '#%02x%02x%02x' % (int(r * .78), int(g * .78), int(b * .78))


def brother(c, x, y, s=1.0, mood='grin'):
    c.shape(R(x - 120 * s, y + 100 * s, x + 120 * s, y + 420 * s, 50 * s), '#4f8fd8', width=8)   # shirt
    for k in range(3):
        c.line([(x - 115 * s, y + (170 + 80 * k) * s), (x + 115 * s, y + (170 + 80 * k) * s)], 10 * s, taper=(0, 0))
    c.shape(poly(*[(x - 110 * s + 22 * s * k, y - (60 if k % 2 else 130) * s) for k in range(11)],
                 (x + 110 * s, y), (x - 110 * s, y)), '#2a1c14', width=6)        # spiky hair
    c.shape(E(x, y + 10 * s, 105 * s, 100 * s), SKIN, shade=(SKIN_D, 6, 6), width=7)
    c.shape(poly((x - 100 * s, y - 20 * s), (x - 40 * s, y - 85 * s), (x + 60 * s, y - 85 * s), (x + 100 * s, y - 20 * s)),
            '#2a1c14', width=6)
    c.face(x, y + 30 * s, 140 * s, mood)


def corridor(c, red=False, open_=False):
    bg(c, '#f2e6c8')
    bw = (420, 900, 1020, 1700)                                                   # back wall
    c.fill(poly((0, 0), (W, 0), (bw[2], bw[1]), (bw[0], bw[1])), '#fbf3dc', knock=False)          # ceiling
    c.fill(poly((0, PH), (W, PH), (bw[2], bw[3]), (bw[0], bw[3])), '#b98a5a', knock=False)        # floor
    c.line([(0, 0), (bw[0], bw[1])], 6, taper=(0, 0)); c.line([(W, 0), (bw[2], bw[1])], 6, taper=(0, 0))
    c.line([(0, PH), (bw[0], bw[3])], 6, taper=(0, 0)); c.line([(W, PH), (bw[2], bw[3])], 6, taper=(0, 0))
    c.shape(R(bw[0], bw[1], bw[2], bw[3], 4), '#f6ead0', width=6)
    for y0 in (300, 650):                                                          # ceiling lights
        k = y0 / 900
        c.shape(R(720 - 260 * (1 - k) - 60, y0 - 30, 720 + 260 * (1 - k) + 60, y0 + 30, 14), '#fff6c8', width=5)
    dc, dcd = (REDC, RED_D) if red else (DOOR_Y, DOOR_Y_D)
    for side in (-1, 1):                                                           # side doors in perspective
        for a, b in ((60, 190), (260, 350)):
            def top(x): return 0 + 900 * x / 420 + 0.22 * ((PH - 800 * x / 420) - 900 * x / 420)
            def bot(x): return PH - 860 * x / 420
            xs = [(a, top(a)), (b, top(b)), (b, bot(b)), (a, bot(a))]
            if side == 1: xs = [(W - x, y) for x, y in xs]
            c.shape(poly(*xs), dc, shade=(dcd, 6, 6), width=7)
    d = (580, 1130, 860, 1700)                                                    # our door, at the end
    if open_:
        c.shape(R(*d, 4), '#3a2418', width=7)
        c.shape(poly((d[0], d[1]), (d[0] - 70, d[1] - 40), (d[0] - 70, d[3] + 30), (d[0], d[3])), dc, width=6)
    else:
        c.shape(R(*d, 4), dc, shade=(dcd, 6, 6), width=7)
        c.shape(E(d[2] - 40, 1430, 14, 14), '#c9a24a', width=4)
    for x0, x1 in ((0, 170), (W - 170, W)):                                       # the elevator door frame
        c.shape(R(x0, -20, x1, PH + 20, 4), STEEL, shade=(STEEL_D, 8, 8), width=8)


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    # plate 1: the panel
    c = Cartoon(W, PH, seed=331, boil=2.0)
    bg(c, WARM)
    c.shape(R(250, 380, 1190, 1660, 40), STEEL, shade=(STEEL_D, 12, 12), width=10)
    nums = {(0, 0): 7, (0, 1): 8, (1, 0): 5, (1, 1): 6, (2, 0): 3, (2, 1): 4, (3, 0): 1, (3, 1): 2}
    for (r, col), n in nums.items():
        if n != 7: button(c, 500 + col * 440, 600 + r * 280, n)
    button(c, 500, 600, 7)
    c.shape(poly(*Cartoon.place(np.array([(-240, -80), (240, -80), (240, 80), (-240, 80)], np.float32), 600, 600, 1.0, -8)), TAPE, width=5)
    c.note('NEVER', 600, 612, 120, anchor='m', colour=REDC, rot=-8)
    c.stage('taped')
    c.save(str(out / 'panel.png'), stages_dir=str(out / 'panel'))
    p = Cartoon(W, PH, seed=332, boil=2.0)
    bg(p, WARM)
    p.shape(R(250, 380, 1190, 1660, 40), STEEL, shade=(STEEL_D, 12, 12), width=10)
    for (r, col), n in nums.items():
        if n != 7: button(p, 500 + col * 440, 600 + r * 280, n)
    p.fill(E(500, 600, 190, 190), '#ff9a8a', knock=False)                         # red glow
    button(p, 500, 600, 7, lit=REDC)
    p.shape(poly(*Cartoon.place(np.array([(-240, -55), (240, -55), (240, 55), (-240, 55)], np.float32), 740, 860, 1.0, -55)), TAPE, width=5)                                  # peeled tape hanging
    brother(p, 960, 1700, 1.5, 'grin')
    p.arm((830, 1980), (620, 690), bend=0.15, width=10, hand=44, glove=SKIN)
    p.pop_lines(500, 600, 210, 270, [200, 240, 280, 320])
    p.stage('peeled')
    p.save(str(out / 'peeled.png'), stages_dir=str(out / 'peeled'))
    # plate 2: floor seven
    for k, (name, red, op, who) in enumerate([('same', False, False, False), ('red', True, True, False),
                                               ('mom', True, True, True)]):
        f = Cartoon(W, PH, seed=333 + k, boil=2.0)
        corridor(f, red, op)
        if who:
            mom(f, 720, 1290, 0.55, 'happy', dress=REDC, wave=True)
        f.stage(name)
        f.save(str(out / f'{name}.png'), stages_dir=str(out / name))
    # plate 3: inside the elevator, the real Mom
    g = Cartoon(W, PH, seed=337, boil=2.0)
    bg(g, WARM)
    for x in (360, 1080):
        g.line([(x, 0), (x, PH)], 5, taper=(0, 0))
    g.shape(R(1250, 700, 1440, 1300, 20), STEEL, width=7)
    g.fill(E(1345, 1000, 70, 70), '#ff9a8a', knock=False)
    g.shape(E(1345, 1000, 48, 48), REDC, width=5)
    mom(g, 560, 1100, 1.6, 'wow', dress=WARM, hand=(380, 2350))
    brother(g, 1060, 1650, 1.25, 'wow')
    g.stage('inside')
    g.save(str(out / 'inside.png'), stages_dir=str(out / 'inside'))


EPISODE = dict(
    chapter='Floor Seven',
    title="Nobody in Our Building Presses 7. My Brother Did. #shorts",
    description="In our building there is one rule: nobody presses seven. Then my little brother peeled off the "
                "tape… and the doors opened on a floor that looks exactly like ours.\n\nWould you go in? "
                "Comment RED or YELLOW.\n\nAn original animated story (fiction). "
                "Illustrations painted with code (no photos), narration is synthetic.",
    tags=['rule story', 'creepy story', 'kid friendly creepy', 'elevator', 'floor seven', 'animated story',
          'plot twist', 'cartoon', 'short story', 'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["In our building, nobody presses seven.",
           "My little brother just peeled off the tape.",
           "Ding. Floor seven. It looks exactly like our floor.",
           "Except every door is red. And ours is wide open.",
           "Mom is standing in it, smiling, waving us in.",
           "But Mom is right here in the elevator, holding my hand.",
           "So who's waving?"],
    display=[(0, 'seven.', '7.'), (2, 'seven.', '7.')],
    gaps=[0.15, 0.5, 0.6, 0.6, 0.6, 0.6, 1.0],
    tail=2.0,
    plates=[dict(stages=['panel/00_taped.png', 'peeled/00_peeled.png'], show=[(0, 0), ('L1:peeled', 1)]),
            dict(stages=['same/00_same.png', 'red/00_red.png', 'mom/00_mom.png'],
                 show=[(0, 0), ('L3', 1), ('L4', 2)]),
            dict(stages=['inside/00_inside.png'])],
    camera=[(0, 730, 1000, 1700), ('L0.end', 720, 1050, 1800),
            ('L1', 720, 1400, 2200), ('L1.end', 740, 1420, 2150),
            ('L2', 720, PH + 1300, 2400), ('L2.end', 720, PH + 1320, 2200),
            ('L3', 720, PH + 1350, 2300), ('L3:ours', 720, PH + 1420, 1500), ('L3.end', 720, PH + 1420, 1400),
            ('L4', 720, PH + 1420, 1250), ('L4.end', 720, PH + 1440, 1100),
            ('L5', 720, 2 * PH + 1350, 2400), ('L5.end', 720, 2 * PH + 1300, 2200),
            ('L6', 720, PH + 1440, 1000), ('END', 720, PH + 1460, 850)],
    cards=[],
    caption=dict(y=0.88),
    stamps=[],
    music=dict(sections=[(0, 'L2', ['Am9', 'Fmaj7'], dict(bright=(0.35, 0.35), ticks=True)),
                         ('L2', 'L5', ['Dm9', 'Esus'], dict(bright=(0.3, 0.4), pulse=True)),
                         ('L5', 'END', ['Esus', 'Am9'], dict(bright=(0.4, 0.2), gain=(1, 0.0), plucks=0.4))],
               events=[('L2:ding', 'impact', dict(level=0.35)), ('L5:but', 'impact', dict(level=0.5)),
                       ('L6', 'impact', dict(level=0.4))]),
)
