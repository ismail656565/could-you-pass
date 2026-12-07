"""PlotMelt #023 — When the shopkeeper remembers everything you stole (original game-trope meme, GAME-TROPE #2).
Own characters: Sir Bun (round-faced little knight) and Gloop, a green slime shopkeeper; a tiny frog customer.
Plate 1: potion shop — Bun pockets a potion (stage 0), Gloop's eyes follow him (stage 1).
Plate 2: an endless receipt unrolls from the counter (stage 0 short, stage 1 to the floor) + price tag 999.
Plate 3: Gloop beams at the frog customer, Bun stands outside with a PLEASE LEAVE sign.
Permanent white top card = the only on-screen text besides captions and in-world signs. Hand-inked cartoon.
No real games, brands or known characters."""
from pathlib import Path
import math
import numpy as np
from cartoon import Cartoon

E, R = Cartoon.ellipse_pts, Cartoon.rrect_pts
W, PH = 1440, 2560
WALL, FLOOR = '#7a5c9e', '#8a6a4a'
BUN, BUN_D = '#f6d7a4', '#dcb47a'
STEEL, STEEL_D = '#c3ccd8', '#97a2b3'
PLUME = '#e0485a'
SLIME, SLIME_D = '#7fdc6a', '#56b046'
WOODC, WOODC_D = '#a0683a', '#7a4a24'
POT = ['#e0485a', '#4a8ee0', '#f2b838']
PAPER = '#fffaf0'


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




def shop(c):
    c.paper()
    c.fill(np.array([(0, 0), (W, 0), (W, PH), (0, PH)], np.float32), WALL, knock=False)
    for y in (700, 1050):                                                         # shelves with potions
        c.shape(R(80, y, 700, y + 40, 8), WOODC_D, width=6)
        for k in range(5):
            x = 140 + k * 120
            c.shape(E(x, y - 60, 42, 52), POT[k % 3], width=6)
            c.shape(R(x - 14, y - 140, x + 14, y - 100, 6), '#d8c8a8', width=4)
    c.fill(np.array([(0, 2100), (W, 2100), (W, PH), (0, PH)], np.float32), FLOOR, knock=False)
    c.line([(0, 2100), (W, 2100)], 8, taper=(0, 0))


def gloop(c, x, y, look=0.0, mood='smile', s=1.0):
    """slime shopkeeper; look = pupil offset -1 (left) .. 1 (right)"""
    pts = [(x + 260 * s * math.cos(t), y + (150 * s if math.sin(t) > 0 else 300 * s) * math.sin(t) + 8 * s * math.sin(5 * t))
           for t in np.linspace(0, 2 * math.pi, 70)]
    c.shape(np.array(pts, np.float32), SLIME, shade=(SLIME_D, 10, 10), width=8)
    for sx in (-1, 1):
        ex = x + sx * 90 * s
        c.shape(E(ex, y - 80 * s, 62 * s, 70 * s), '#ffffff', width=6)
        c.shape(E(ex + look * 34 * s, y - 70 * s, 26 * s, 30 * s), '#1c1c1c', width=3)
    if mood == 'smile':
        c.line([(x - 90 * s, y + 40 * s), (x, y + 90 * s), (x + 90 * s, y + 40 * s)], 10, taper=(2, 2))
    elif mood == 'flat':
        c.line([(x - 80 * s, y + 60 * s), (x + 80 * s, y + 60 * s)], 10, taper=(2, 2))
        for sx in (-1, 1):
            c.line([(x + sx * 150 * s, y - 170 * s), (x + sx * 40 * s, y - 140 * s)], 12, taper=(2, 2))   # frown brows
    else:
        c.shape(E(x, y + 60 * s, 80 * s, 50 * s), '#3a1a20', width=6)
        c.blush(x - 170 * s, y + 10 * s, 30, 16); c.blush(x + 170 * s, y + 10 * s, 30, 16)


def counter(c, top=1500):
    c.shape(R(560, top, 1400, 2150, 20), WOODC, shade=(WOODC_D, 10, 10), width=8)


def frog(c, x, y, s=1.0):
    c.shape(E(x, y, 120 * s, 100 * s), '#5fc08a', shade=('#3f9a6a', 8, 8), width=7)
    for sx in (-1, 1):
        c.shape(E(x + sx * 60 * s, y - 90 * s, 40 * s, 40 * s), '#5fc08a', width=6)
        c.shape(E(x + sx * 60 * s, y - 90 * s, 16 * s, 16 * s), '#1c1c1c', width=3)
    c.line([(x - 50 * s, y + 20 * s), (x, y + 45 * s), (x + 50 * s, y + 20 * s)], 7, taper=(2, 2))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    # plate 1: the sneaky potion
    c = Cartoon(W, PH, seed=231, boil=2.0)
    shop(c)
    counter(c)
    gloop(c, 1000, 1250, look=-0.2, mood='smile', s=1.0)
    sir_bun(c, 380, 1520, 'smile', 0.95)
    c.shape(E(170, 1840, 44, 54), POT[0], width=6)                               # potion behind his back
    c.sparkle(120, 1760, 22, '#fff3a6')
    c.stage('sneak')
    c.save(str(out / 'shop0.png'), stages_dir=str(out / 'shop0'))
    c = Cartoon(W, PH, seed=231, boil=2.0)
    shop(c)
    counter(c)
    gloop(c, 1000, 1250, look=-1.0, mood='flat', s=1.0)
    sir_bun(c, 380, 1520, 'wow', 0.95)
    c.shape(E(170, 1840, 44, 54), POT[0], width=6)
    c.speed_lines((700, 1180), (900, 1180), angle=180, n=3)
    c.stage('watch')
    c.save(str(out / 'shop1.png'), stages_dir=str(out / 'shop1'))

    # plate 2: the receipt
    for k, ln in enumerate((900, 1450)):
        r = Cartoon(W, PH, seed=233, boil=2.0)
        shop(r)
        counter(r, 1000)
        gloop(r, 980, 780, look=-0.6, mood='flat', s=0.85)
        r.shape(R(300, 1060, 760, 1060 + ln, 6), PAPER, width=6)                   # receipt strip
        for j in range(int(ln / 70)):
            yy = 1120 + j * 70
            r.line([(340, yy), (560 + (j * 37) % 120, yy)], 5, taper=(0, 0))
            r.line([(640, yy), (720, yy)], 5, taper=(0, 0))
        if k:
            r.shape(R(820, 1700, 1360, 2100, 30), '#ffde59', width=8)             # price tag
            r.letter('999 G', 1090, 1900, 150, fill='#e0485a', anchor='m')
        r.stage('r%d' % k)
        r.save(str(out / ('receipt%d.png' % k)), stages_dir=str(out / ('receipt%d' % k)))

    # plate 3: everyone else is welcome
    g = Cartoon(W, PH, seed=235, boil=2.0)
    shop(g)
    counter(g)
    gloop(g, 1000, 1250, look=1.0, mood='happy', s=1.0)
    frog(g, 760, 1380, 0.9)
    g.burst(880, 1000, 70, 60, '#f39ab5', spikes=10, depth=0.2)
    sir_bun(g, 300, 1560, 'sleepy', 0.85)
    g.shape(R(130, 1830, 470, 2060, 14), PAPER, width=7)                          # the sign on Bun
    g.note('PLEASE', 300, 1900, 64, anchor='m', colour='#c0303a')
    g.note('LEAVE', 300, 1990, 64, anchor='m', colour='#c0303a')
    g.stage('warm')
    g.save(str(out / 'warm.png'), stages_dir=str(out / 'warm'))


EPISODE = dict(
    chapter='Store Credit',
    title="When the Shopkeeper Remembers Everything You Stole #shorts",
    description="Sir Bun thought nobody noticed. Gloop the shopkeeper notices everything.\n\n"
                "An original animated meme with our own characters, drawn with code. Narration is synthetic.",
    tags=['shopkeeper', 'gaming meme', 'game logic', 'rpg shop', 'funny animation', 'cartoon', 'relatable gaming',
          'short story', 'shorts'],
    voice='am_puck',
    punch=0.08,
    lines=["Welcome, hero! Browse all you like.",
           "Don't mind me. Just looking.",
           "That's your fourth potion since Tuesday.",
           "Here's your receipt.",
           "For you, potions now cost everything you own. Each.",
           "Oh, hello, sweetie! Everything's half price for you!"],
    gaps=[0.15, 0.35, 0.35, 0.35, 0.35, 0.45],
    tail=0.8,
    plates=[dict(stages=['shop0/00_sneak.png', 'shop1/00_watch.png'], show=[(0, 0), ('L2', 1)]),
            dict(stages=['receipt0/00_r0.png', 'receipt1/00_r1.png'], show=[(0, 0), ('L3@0.6', 1)]),
            dict(stages=['warm/00_warm.png'])],
    camera=[(0, 720, 1380, 2300), ('L0.end', 800, 1350, 2100), ('L1', 480, 1600, 1700), ('L1.end', 480, 1600, 1800),
            ('L2', 900, 1300, 1500), ('L2.end', 820, 1350, 1900),
            ('L3', 720, PH + 1300, 1900), ('L3.end', 720, PH + 1380, 2300), ('L4', 820, PH + 1850, 1700),
            ('L4.end', 720, PH + 1380, 2400),
            ('L5', 720, 2 * PH + 1400, 2300), ('L5:half', 540, 2 * PH + 1650, 1800), ('END', 620, 2 * PH + 1450, 2200)],
    cards=[dict(at=0, until='END', text="WHEN THE SHOPKEEPER\nREMEMBERS EVERYTHING\nYOU STOLE", font='AlfaSlabOne-400',
                size=58, paper=(255, 255, 255), ink=(12, 12, 16), tape=False, x=540, y=270, rot=0)],
    caption=dict(y=0.88),
    stamps=[],
    music=dict(sections=[(0, 'L3', ['Cmaj9', 'Fmaj7'], dict(bright=(0.45, 0.55), ticks=True, plucks=0.5)),
                         ('L3', 'END', ['Dm9', 'Esus', 'Cmaj9'], dict(bright=(0.55, 0.45), pulse=True, plucks=0.6))],
               events=[('L4:everything', 'impact', dict(level=0.4))]),
)
