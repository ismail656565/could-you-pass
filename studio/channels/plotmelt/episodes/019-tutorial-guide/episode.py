"""PlotMelt #019 — When the tutorial guy won't let you leave (original game-trope meme, EXPERIMENT format).
Own characters: Sir Bun (round-faced little knight) and a tiny floating lantern guide. No real games or brands.
Plate 1: castle hall, exit door, the lantern guide blocking it — three states (pop-up, Bun unimpressed, guide closer).
Plate 2: Bun jumps over the guide; then the next door — the guide is already there, beaming.
Permanent white top card = the only on-screen text besides captions (plan rule). Hand-inked cartoon."""
from pathlib import Path
import numpy as np
from cartoon import Cartoon

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
WALL, WALL_D, FLOOR = '#6c6a9e', '#58568a', '#8a6a4a'
BUN, BUN_D = '#f6d7a4', '#dcb47a'
STEEL, STEEL_D = '#c3ccd8', '#97a2b3'
PLUME = '#e0485a'
LAMP, LAMP_D, FLAME = '#f2b838', '#c98f1c', '#fff3a6'
DOOR, DOOR_D = '#7a4a2a', '#5c351c'
GLOWG = '#9cf28a'


def hall(c, door_x=1060):
    c.paper()
    c.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), WALL, knock=False)
    for y in range(500, 2100, 200):                                             # stone courses
        c.line([(0, y), (W, y)], 4, taper=(0, 0))
        off = 0 if (y // 200) % 2 else 120
        for x in range(off, W, 240):
            c.line([(x, y), (x, y + 200)], 4, taper=(0, 0))
    c.fill(np.array([(0, 2100), (W, 2100), (W, PH), (0, PH)], np.float32), FLOOR, knock=False)
    c.line([(0, 2100), (W, 2100)], 8, taper=(0, 0))
    c.shape(R(door_x - 40, 1340, door_x + 360, 2100, 60), GLOWG, width=8)     # glowing exit
    c.shape(R(door_x, 1400, door_x + 320, 2100, 20), DOOR, shade=(DOOR_D, 10, 10), width=8)
    c.shape(E(door_x + 270, 1760, 22, 22), LAMP, width=5)                       # door knob


def sir_bun(c, x, y, mood='smile', s=1.0, rot=0.0):
    c.shape(E(x, y + 260 * s, 130 * s, 150 * s), STEEL, shade=(STEEL_D, 8, 8), width=8)   # armour body
    for sx in (-1, 1):
        c.shape(R(x + sx * 70 * s - 35 * s, y + 380 * s, x + sx * 70 * s + 35 * s, y + 520 * s, 16), STEEL_D, width=6)
    c.line([(x + 140 * s, y + 220 * s), (x + 250 * s, y + 20 * s)], 16 * s, taper=(0, 4))     # sword
    c.line([(x + 110 * s, y + 210 * s), (x + 175 * s, y + 245 * s)], 14 * s, taper=(0, 0))
    c.shape(E(x, y, 200 * s, 170 * s), BUN, shade=(BUN_D, 10, 10), width=8)    # the bun face
    c.shape(np.array([(x - 200 * s, y - 20 * s), (x - 170 * s, y - 120 * s), (x - 80 * s, y - 175 * s),
                      (x + 80 * s, y - 175 * s), (x + 170 * s, y - 120 * s), (x + 200 * s, y - 20 * s),
                      (x + 120 * s, y - 70 * s), (x - 120 * s, y - 70 * s)], np.float32), STEEL,
            shade=(STEEL_D, 6, 6), width=8)                                     # helmet
    c.shape(np.array([(x - 20 * s, y - 170 * s), (x - 60 * s, y - 320 * s), (x + 60 * s, y - 300 * s),
                      (x + 30 * s, y - 170 * s)], np.float32), PLUME, width=7)  # plume
    c.face(x, y + 30 * s, 210 * s, mood)


def lantern(c, x, y, mood='happy', s=1.0):
    c.line([(x - 50 * s, y - 150 * s), (x, y - 220 * s), (x + 50 * s, y - 150 * s)], 10 * s, taper=(0, 0))
    c.shape(R(x - 110 * s, y - 150 * s, x + 110 * s, y + 150 * s, 30), LAMP, shade=(LAMP_D, 8, 8), width=8)
    c.shape(R(x - 75 * s, y - 110 * s, x + 75 * s, y + 110 * s, 26), FLAME, width=6)
    c.face(x, y + 5 * s, 120 * s, mood)
    c.shape(R(x - 130 * s, y + 140 * s, x + 130 * s, y + 185 * s, 12), LAMP_D, width=7)
    c.sparkle(x - 170 * s, y - 120 * s, 26 * s, FLAME)
    c.sparkle(x + 170 * s, y - 40 * s, 20 * s, FLAME)


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    states = [('hall0', dict(bun='smile', lamp='happy', lx=830, ls=0.9)),
              ('hall1', dict(bun='sleepy', lamp='happy', lx=830, ls=0.9)),
              ('hall2', dict(bun='sleepy', lamp='grin', lx=820, ls=1.1))]
    for k, (name, st) in enumerate(states):
        c = Cartoon(W, PH, seed=191 + k, boil=2.0)
        hall(c)
        sir_bun(c, 400, 1520, st['bun'], 1.0)
        lantern(c, st['lx'], 1500, st['lamp'], st['ls'])
        if k == 2:
            c.pop_lines(820, 1500, 230, 300, [200, 240, 300, 340])
        c.stage(name)
        c.save(str(out / f'{name}.png'), stages_dir=str(out / name))

    # plate 2a: the jump
    j = Cartoon(W, PH, seed=195, boil=2.0)
    hall(j, door_x=1200)
    lantern(j, 560, 1800, 'wow', 0.9)
    for k in range(5):                                                          # jump arc
        a = 0.25 + k * 0.13
        j.line([(150 + k * 30, 2000 - k * 160), (300 + k * 40, 1700 - k * 170)], 6, taper=(2, 6))
    sir_bun(j, 820, 820, 'happy', 1.0)
    j.speed_lines((560, 1250), (1080, 1250), angle=90, n=6)
    j.stage('jump')
    j.save(str(out / 'jump.png'), stages_dir=str(out / 'jump'))

    # plate 2b: the next door — he is already there
    d = Cartoon(W, PH, seed=196, boil=2.0)
    hall(d)
    sir_bun(d, 400, 1520, 'wow', 1.0)
    lantern(d, 830, 1500, 'happy', 0.9)
    d.burst(830, 1180, 120, 60, FLAME, spikes=12, depth=0.25)
    d.stage('again')
    d.save(str(out / 'again.png'), stages_dir=str(out / 'again'))


EPISODE = dict(
    chapter='Press A',
    title="When the Tutorial Guy Won't Let You Leave #shorts",
    description="Sir Bun has jumped all morning. The tutorial lantern does not care.\n\n"
                "An original animated meme with our own characters, drawn with code. Narration is synthetic.",
    tags=['tutorial', 'gaming meme', 'game logic', 'funny animation', 'cartoon', 'relatable gaming', 'short story',
          'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["Press the A button to jump!",
           "I know how to jump.",
           "Press the A button to jump!",
           "I have jumped all morning.",
           "Please, please press the A button!",
           "Fine. I'll jump.",
           "Great job! Next lesson: walking!"],
    gaps=[0.15, 0.35, 0.35, 0.35, 0.35, 0.4, 0.45],
    tail=0.8,
    plates=[dict(stages=['hall0/00_hall0.png', 'hall1/00_hall1.png', 'hall2/00_hall2.png'],
                 show=[(0, 0), ('L1', 1), ('L2', 2)]),
            dict(stages=['jump/00_jump.png', 'again/00_again.png'], show=[(0, 0), ('L6', 1)])],
    camera=[(0, 720, 1380, 2300), ('L0.end', 760, 1420, 2100), ('L1', 560, 1500, 1800), ('L1.end', 560, 1500, 1900),
            ('L2', 800, 1450, 1700), ('L2.end', 780, 1450, 1800), ('L3', 540, 1500, 1800),
            ('L3.end', 600, 1450, 2000),
            ('L4', 760, 1450, 1600), ('L4.end', 740, 1450, 1900),
            ('L5', 720, PH + 1300, 2300), ('L5.end', 720, PH + 1250, 2200),
            ('L6', 720, PH + 1380, 2300), ('END', 720, PH + 1340, 2400)],
    cards=[dict(at=0, until='END', text="WHEN THE TUTORIAL GUY\nWON'T LET YOU LEAVE", font='AlfaSlabOne-400',
                size=62, paper=(255, 255, 255), ink=(12, 12, 16), tape=False, x=540, y=240, rot=0)],
    caption=dict(y=0.86),
    stamps=[],
    music=dict(sections=[(0, 'L5', ['Cmaj9', 'Fmaj7'], dict(bright=(0.45, 0.55), ticks=True, plucks=0.5)),
                         ('L5', 'END', ['Dm9', 'Esus', 'Cmaj9'], dict(bright=(0.55, 0.45), pulse=True, plucks=0.6))],
               events=[('L5:jump', 'impact', dict(level=0.4))]),
)
