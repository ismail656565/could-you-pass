"""PlotMelt #021 — RULE STORY #2: every window has a lantern (original fiction, kid-friendly creepy, no gore).
Yellow = safe, blue = danger.
Plate 1: night street, a lantern in every window, the girl in front; stage: her lantern flickers blue.
Plate 2: her window up close — lantern blue, then dark; stage: every lantern on the street turns toward the house.
Plate 3: the cupboard — KNOCK from inside; stage: Grandma with a match: "Light it. Now."
Hand-inked cartoon (claude-drawing-skill: cartoon). No real brands or known characters."""
from pathlib import Path
import numpy as np
from cartoon import Cartoon

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
NIGHT, NIGHT2 = '#141a33', '#1f2a4d'
HOUSE, HOUSE_D = '#3a3554', '#2a2640'
SKIN, SKIN_D = '#f2c49a', '#d9a477'
HAIR = '#2b1d1a'
COAT, COAT_D = '#d64545', '#a83232'
GLOW_Y = ['#3a3a40', '#6b5a2a', '#b88a2a', '#ffcc4d', '#fff2b0']
GLOW_B = ['#1f2a4d', '#24477a', '#2f6fc0', '#5fb0ff', '#d8f0ff']


def night(c, ground=2250):
    c.paper()
    c.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), NIGHT, knock=False)
    c.fill(np.array([(0, ground), (W, ground), (W, PH), (0, PH)], np.float32), '#232033', knock=False)
    c.line([(0, ground), (W, ground)], 8, taper=(0, 0))


def glow(c, x, y, r, cols):
    for k, col in enumerate(cols):
        f = 1.0 - k / len(cols)
        c.fill(E(x, y, r * f, r * f), col, knock=False)


def lantern(c, x, y, s=1.0, cols=GLOW_Y, tilt=0.0, lit=True):
    if lit:
        glow(c, x, y, 150 * s, cols)
    c.line([(x, y - 120 * s), (x, y - 80 * s)], 8 * s, taper=(0, 0))
    c.shape(E(x, y - 125 * s, 22 * s, 16 * s), '#2a2a2e', width=5)
    body = R(x - 55 * s, y - 80 * s, x + 55 * s, y + 80 * s, 16)
    c.shape(Cartoon.place(body - np.array([x, y], np.float32), x, y, 1.0, tilt), cols[-2] if lit else '#2a2a30',
            width=7)
    c.line([(x - 70 * s, y - 80 * s), (x + 70 * s, y - 80 * s)], 10 * s, taper=(0, 0))
    c.line([(x - 70 * s, y + 80 * s), (x + 70 * s, y + 80 * s)], 10 * s, taper=(0, 0))
    if lit:
        c.shape(E(x, y + 10 * s, 18 * s, 32 * s), cols[-1], width=4)


def house(c, x0, y0, x1, y1, roof=180):
    c.shape(R(x0, y0, x1, y1, 10), HOUSE, shade=(HOUSE_D, 10, 10), width=8)
    c.shape(np.array([(x0 - 30, y0 + 5), ((x0 + x1) / 2, y0 - roof), (x1 + 30, y0 + 5)], np.float32), '#5a3a4a',
            width=8)


def girl(c, x, y, mood='wow', s=1.0):
    c.shape(R(x - 170 * s, y + 140 * s, x + 170 * s, y + 900 * s, 70), COAT, shade=(COAT_D, 8, 8))
    c.shape(E(x, y - 10 * s, 170 * s, 175 * s), HAIR)                                 # bob hair
    c.shape(E(x, y + 10 * s, 140 * s, 150 * s), SKIN, shade=(SKIN_D, 8, 8))
    c.shape(np.array([(x - 150 * s, y - 20 * s), (x - 110 * s, y - 150 * s), (x, y - 175 * s),
                      (x + 110 * s, y - 150 * s), (x + 150 * s, y - 20 * s), (x + 30 * s, y - 80 * s),
                      (x - 60 * s, y - 60 * s)], np.float32), HAIR)                   # fringe
    c.face(x, y + 25 * s, 175 * s, mood)


def gran(c, x, y, s=1.0):
    c.shape(R(x - 170 * s, y + 150 * s, x + 170 * s, y + 950 * s, 70), '#5b6b8a', shade=('#44516b', 8, 8))
    c.shape(E(x, y - 190 * s, 85 * s, 70 * s), '#d8d8e0', width=7)
    c.shape(E(x, y, 145 * s, 155 * s), SKIN, shade=(SKIN_D, 8, 8))
    c.shape(np.array([(x - 150 * s, y - 20 * s), (x - 120 * s, y - 130 * s), (x, y - 165 * s),
                      (x + 120 * s, y - 130 * s), (x + 150 * s, y - 20 * s), (x, y - 95 * s)], np.float32),
            '#d8d8e0')
    c.face(x, y + 20 * s, 175 * s, 'wow')


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    # plate 1: the street, the girl in front
    c = Cartoon(W, PH, seed=211, boil=2.0)
    night(c)
    c.shape(E(1180, 330, 110, 110), '#f4f0d8', width=6)                               # moon
    for (x0, x1, top, lx) in [(-40, 420, 900, 190), (500, 940, 760, 720), (1020, 1480, 920, 1250)]:
        house(c, x0, top, x1, 2250)
        c.shape(R(lx - 120, top + 240, lx + 120, top + 600, 12), '#0d1020', width=7)  # window
        lantern(c, lx, top + 420, 1.05)
    girl(c, 720, 1600, 'smile', 1.15)
    lantern(c, 1060, 1960, 0.8)                                                        # her own lantern in hand
    c.line([(980, 1900), (1060, 1830)], 8, taper=(0, 0))
    c.stage('street')
    glow(c, 1060, 1960, 150 * 0.8, GLOW_B)
    lantern(c, 1060, 1960, 0.8, GLOW_B)
    c.face(720, 1600 + 25 * 1.15, 175 * 1.15, 'wow')
    c.stage('blue')
    c.save(str(out / 'street.png'), stages_dir=str(out / 'street'))

    # plate 2: her window up close: blue, then dark; then the street turns
    w = Cartoon(W, PH, seed=212, boil=2.0)
    w.paper()
    w.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), HOUSE, knock=False)
    w.shape(R(220, 400, 1220, 2100, 20), '#0d1020', width=10)                          # window frame
    w.line([(720, 400), (720, 2100)], 12, taper=(0, 0)); w.line([(220, 1250), (1220, 1250)], 12, taper=(0, 0))
    lantern(w, 720, 1250, 2.2, GLOW_B)
    w.note('flicker...', 720, 2300, 90, anchor='m', colour='#5fb0ff', rot=-3)
    w.stage('flicker')
    w.fill(R(230, 410, 1210, 2090, 20), '#0d1020', knock=False)
    w.line([(720, 400), (720, 2100)], 12, taper=(0, 0)); w.line([(220, 1250), (1220, 1250)], 12, taper=(0, 0))
    lantern(w, 720, 1250, 2.2, lit=False)
    w.fill(R(160, 2200, 1280, 2420, 20), HOUSE, knock=False)
    w.stage('dark')
    w.save(str(out / 'window.png'), stages_dir=str(out / 'window'))

    t = Cartoon(W, PH, seed=213, boil=2.0)
    night(t, 2300)
    for row, (y, s) in enumerate([(700, 0.7), (1250, 0.95), (1900, 1.25)]):
        for k in range(3):
            x = 260 + k * 460 + (row % 2) * 40
            lantern(t, x, y, s, tilt=(720 - x) / 900)
            for sx in (-1, 1):                                                         # eyes in the flame
                t.shape(E(x + sx * 18 * s, y + 5 * s, 9 * s, 13 * s), '#1a1a1a', width=3)
    t.stage('watching')
    t.save(str(out / 'watch.png'), stages_dir=str(out / 'watch'))

    # plate 3: the cupboard, then Grandma
    k = Cartoon(W, PH, seed=214, boil=2.0)
    k.paper()
    k.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), '#191c2e', knock=False)
    k.shape(R(320, 500, 1120, 2300, 20), '#5a3a2a', shade=('#3e281c', 12, 12), width=9)
    k.line([(720, 510), (720, 2290)], 8, taper=(0, 0))
    k.shape(E(660, 1400, 22, 22), '#c9a24a', width=5); k.shape(E(780, 1400, 22, 22), '#c9a24a', width=5)
    k.burst(720, 1000, 300, 170, colour='#ffffff', spikes=12)
    k.note('KNOCK', 720, 1000, 120, anchor='m', colour='#c0331f')
    k.speed_lines((560, 1700), (880, 1700), angle=0, n=5)
    k.stage('knock')
    k.save(str(out / 'cupboard.png'), stages_dir=str(out / 'cupboard'))

    g = Cartoon(W, PH, seed=215, boil=2.0)
    g.paper()
    g.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), '#141a33', knock=False)
    glow(g, 1040, 1620, 420, GLOW_Y)
    gran(g, 620, 1100, 1.25)
    g.line([(1000, 1760), (1080, 1560)], 12, taper=(0, 0))                             # match
    g.shape(E(1084, 1540, 26, 44), '#ffcc4d', width=5)
    g.note('"LIGHT IT. NOW."', 720, 520, 110, anchor='m', colour='#ffcc4d', rot=-2)
    g.stage('gran')
    g.save(str(out / 'gran.png'), stages_dir=str(out / 'gran'))


EPISODE = dict(
    chapter='Never Let It Go Out',
    title="In My Town, Every Window Has a Lantern. Ours Just Went Out. #shorts",
    description="In my town, every window has a lantern – and there is one rule: never let yours go out. Tonight ours "
                "flickered blue… and then the whole street turned to look.\n\nShould she light it? Comment YELLOW "
                "for part two 💛\n\nAn original animated story (fiction), drawn with code. Narration is synthetic.",
    tags=['rule story', 'creepy story', 'animated story', 'lantern', 'kid friendly creepy', 'plot twist', 'cartoon',
          'short story', 'shorts'],
    voice='am_puck',
    punch=0.06,
    lines=["In my town, every window has a lantern.",
           "And one rule: never let yours go out.",
           "Tonight, ours flickered blue. Then it went dark.",
           "One by one, every lantern on the street turned to face our house.",
           "Then someone knocked. From inside the cupboard.",
           "Grandma struck a match and whispered: Light it. Now."],
    gaps=[0.15, 0.3, 0.35, 0.35, 0.4, 0.45],
    plates=[dict(stages=['street/00_street.png', 'street/01_blue.png'], show=[(0, 0), ('L2', 1)]),
            dict(stages=['window/00_flicker.png', 'window/01_dark.png', 'watch/00_watching.png'],
                 show=[(0, 0), ('L2:then', 1), ('L3', 2)]),
            dict(stages=['cupboard/00_knock.png', 'gran/00_gran.png'], show=[(0, 0), ('L5', 1)])],
    camera=[(0, 720, 1450, 2200), ('L0.end', 720, 1400, 2350),
            ('L1', 720, 1500, 2100), ('L1.end', 760, 1600, 1900),
            ('L2', 900, 1750, 1500), ('L2@0.4', 720, PH + 1250, 2100), ('L2.end', 720, PH + 1250, 1900),
            ('L3', 720, PH + 1300, 2400), ('L3.end', 720, PH + 1350, 2200),
            ('L4', 720, 2 * PH + 1300, 2100), ('L4.end', 720, 2 * PH + 1100, 1700),
            ('L5', 720, 2 * PH + 1200, 2200), ('END', 720, 2 * PH + 1150, 2050)],
    cards=[dict(at=0, until='L2-0.1', text="NEVER LET IT GO OUT", font='AlfaSlabOne-400', size=80,
                paper=(255, 214, 80), ink=(20, 20, 20), x=540, y=330, rot=-2)],
    caption=dict(y=0.88),
    stamps=[],
    music=dict(sections=[(0, 'L2', ['Am9', 'Fmaj7'], dict(bright=(0.3, 0.35), ticks=True)),
                         ('L2', 'L4', ['Dm9', 'Esus'], dict(bright=(0.25, 0.4), pulse=True)),
                         ('L4', 'END', ['Esus', 'Am9'], dict(bright=(0.4, 0.2), gain=(1, 0.0), plucks=0.4))],
               events=[('L4:knocked', 'impact', dict(level=0.5))]),
)
