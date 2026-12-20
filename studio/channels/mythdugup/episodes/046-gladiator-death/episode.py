"""Myth Dug Up #046 (MYTH BUSTED #2) — Gladiators and death: almost everyone pictures every gladiator fight ending
with one man dead. Most did not: gladiators were trained, expensive professionals; a referee (summa rudis) could stop
a bout, a beaten fighter could ask for mercy by raising a finger, and a sponsor who wanted a death had to compensate
the owner (lanista) for the lost fighter. Bones from the gladiator graveyard at Ephesus show healed wounds (medical
care). The "every fight to the death" image is mostly Hollywood.
Plates: (A) a Roman-style floor mosaic of two generic gladiators (own design: crested helmet with grille, big red
shield, raised sword) facing each other in the arena, a heap of gold coins below; (B) a two-colour letterpress poster:
a raised hand with one finger up and a referee's staff ("MISSIO"), a bone with a healed lump ("EPHESUS"), and a film
clapperboard ("HOLLYWOOD"). Generic figures, no portraits.
Facts (History.com, "Did gladiators always fight to the death?"; Live Science, "Did Roman gladiators really fight to
the death?" (Alfonso Manas, UC Berkeley; Virginia Campbell, The Open University); Big Think, "3 myths about
gladiators"):
- History.com: Hollywood shows fights ending in death, but gladiators did not always fight to the death; they were
  trained professionals, expensive to prepare and keep, so killing them was bad business for the lanistae; sponsors
  occasionally paid extra for a fight to the death and compensated the lanista. 2007: a ~1,800-year-old gladiator
  graveyard at Ephesus (Turkey); some skeletons show healed wounds, suggesting medical care; others fatal wounds.
- Live Science: a gladiator could surrender by dropping his shield and raising an index finger; a referee, the
  "summa rudis", could stop a fight; a host who insisted on a death had to pay the provider a large sum (a lease
  became a sale, price could rise ~50x). Death rates varied by century (Manas: c. 1 in 5 fights in the 1st c. AD,
  1 in 2 in the 3rd c.) - single-source estimates, so NOT used as a number in the script.
- Big Think: fights only rarely, or accidentally, to the death; months of training, top medical care; referees
  (summa rudis / secunda rudis).
- Still true: some fights did end in death, and condemned prisoners (noxii) sent into the arena were expected to die.
Facts as of 20 Dec 2026."""
from pathlib import Path
import numpy as np
from mosaic import Mosaic
from letterpress import Letterpress, RED, BLACK

W, H = 1440, 2560
CX = 720
GROUND = 1900


def U(*ms):
    return np.clip(sum(ms), 0, 1)


def gladiator(m, cx, side):
    """a generic gladiator facing `side` (+1 right, -1 left); returns dict of masks"""
    s = side
    helmet = U(m.ellipse(cx, 820, 125, 135), m.ellipse(cx, 905, 165, 32))
    grille = m.ellipse(cx + s * 55, 840, 62, 70)
    crest = m.band([(cx - s * 110, 760), (cx - s * 40, 650), (cx + s * 70, 640), (cx + s * 130, 700)], 46, 30)
    torso = m.poly_mask([(cx - 125, 960), (cx + 125, 960), (cx + 95, 1350), (cx - 95, 1350)])
    neck = m.rect(cx - 45, 920, cx + 45, 975)
    belt = m.band([(cx - 110, 1360), (cx + 110, 1360)], 42)
    cloth = m.poly_mask([(cx - 112, 1375), (cx + 112, 1375), (cx + 80, 1530), (cx - 80, 1530)])
    legs = U(m.band([(cx - 55, 1500), (cx - 80, GROUND - 20)], 64, 54),
             m.band([(cx + 55, 1500), (cx + 85, GROUND - 20)], 64, 54))
    greaves = U(m.band([(cx - 70, 1700), (cx - 82, GROUND - 25)], 70, 62),
                m.band([(cx + 72, 1700), (cx + 87, GROUND - 25)], 70, 62))
    arm = m.band([(cx - s * 110, 990), (cx - s * 190, 900), (cx - s * 170, 760)], 56, 48)
    blade = m.band([(cx - s * 165, 740), (cx + s * 40, 470)], 34, 14)
    hilt = U(m.band([(cx - s * 215, 790), (cx - s * 120, 700)], 26), m.ellipse(cx - s * 175, 755, 34, 34))
    sx0 = cx + s * 30
    shield = m.poly_mask([(min(sx0, sx0 + s * 270), 1000), (max(sx0, sx0 + s * 270), 1000),
                          (max(sx0, sx0 + s * 270), 1640), (min(sx0, sx0 + s * 270), 1640)])
    boss = m.ellipse(sx0 + s * 135, 1320, 48, 48)
    rim = np.clip(shield - m.poly_mask([(min(sx0, sx0 + s * 270) + 26, 1026), (max(sx0, sx0 + s * 270) - 26, 1026),
                                        (max(sx0, sx0 + s * 270) - 26, 1614), (min(sx0, sx0 + s * 270) + 26, 1614)]), 0, 1)
    return dict(helmet=helmet, grille=grille, crest=crest, skin=U(torso, neck, legs, arm), belt=belt, cloth=cloth,
                greaves=greaves, blade=blade, hilt=hilt, shield=shield, boss=boss, rim=rim)


def paint_arena(out):
    m = Mosaic(W, H, seed=461, tile=14)
    gs = [gladiator(m, 400, 1), gladiator(m, 1040, -1)]
    coins = [(CX + dx, 2330) for dx in (-340, -170, 0, 170, 340)] + [(CX + dx, 2180) for dx in (-255, -85, 85, 255)] + \
        [(CX + dx, 2030) for dx in (-170, 0, 170)]
    coin = U(*[m.ellipse(x, y, 72, 62) for x, y in coins])
    coin_in = U(*[m.ellipse(x, y, 30, 24) for x, y in coins])
    for g in gs:
        m.shade(g['skin'], 'rose', 'brick', (0, 900), (0, 1900))
        m.shade(g['helmet'], 'white', 'slate', (0, 700), (0, 930))
        m.paint(g['shield'], 'scarlet')
    m.sinopia(U(*[U(g['helmet'], g['skin'], g['shield']) for g in gs]), width=3.4)
    m.stage('sinopia')
    m.frame(40, 40, W - 40, H - 40, 90, size=12, stones=['black'])
    m.frame(130, 130, W - 130, H - 130, 30, size=11, stones=['red', 'brick'])
    for g in gs:
        body = U(g['skin'], g['cloth'], g['belt'], g['greaves']) * (1 - g['shield'])
        m.outline(body, 'black', 1, 8)
        m.fill(g['skin'] * (1 - g['shield']) * (1 - g['greaves']) * (1 - g['belt']) * (1 - g['cloth']), 8,
               stones=['rose', 'pink', 'pink'])
        m.fill(g['cloth'] * (1 - g['shield']), 8, colour='white')
        m.fill(g['belt'] * (1 - g['shield']), 8, colour='gold')
        m.fill(g['greaves'] * (1 - g['shield']), 8, stones=['ochre', 'yellow'])
        hel = np.clip(g['helmet'] - g['grille'], 0, 1)
        m.outline(U(g['helmet'], g['crest']), 'black', 1, 8)
        m.fill(g['grille'], 7, colour='black')
        m.fill(hel * (1 - m.everything()), 8, stones=['white', 'grey', 'white'])
        m.fill(g['crest'] * (1 - m.everything()), 8, stones=['scarlet', 'red'])
    m.stage('fighters')
    for g in gs:
        m.outline(g['shield'], 'black', 1, 9)
        m.fill(g['rim'] * (1 - m.everything()), 8, colour='gold')
        m.fill(g['boss'] * (1 - m.everything()), 8, stones=['gold', 'yellow'])
        m.fill(g['shield'] * (1 - m.everything()), 9, stones=['scarlet', 'red', 'scarlet'])
        m.outline(U(g['blade'], g['hilt']), 'black', 1, 7)
        m.fill(g['hilt'] * (1 - m.everything()), 7, colour='umber')
        m.fill(g['blade'] * (1 - m.everything()), 7, stones=['white', 'pale'])
    m.stage('arms')
    m.outline(coin, 'umber', 1, 8)
    m.fill(coin_in * (1 - m.everything()), 7, colour='ochre')
    m.fill(coin * (1 - m.everything()), 8, stones=['gold', 'yellow', 'gold'])
    inner = m.rect(160, 160, W - 160, H - 160)
    sand = m.rect(160, GROUND, W - 160, H - 160)
    wall = m.rect(160, GROUND - 330, W - 160, GROUND)
    m.halo(inner, rows=2, size=12, stones=['bone', 'white'])
    m.rows(sand * (1 - m.everything()), size=13, wobble=4, stones=['cream', 'buff', 'cream'])
    m.rows(wall * (1 - m.everything()), size=13, stones=['bone', 'white'])
    m.rows(inner * (1 - m.everything()), size=13, wobble=5, stones=['sky', 'pale', 'sky'])
    m.rows(np.clip(1 - m.everything(), 0, 1), size=12, stones=['black', 'umber'])
    m.stage('arena')
    m.crack([(0, 2000), (120, 2040), (210, 2010)])
    m.patina(0.6)
    m.save(str(Path(out) / 'arena.png'), stages_dir=str(Path(out) / 'arena'))


def press(lp, name):
    lp.press(RED); lp.press(BLACK); lp.stage(name)


def paint_mercy(out):
    lp = Letterpress(W, H, seed=462)
    lp.paper()
    lp.border(60, 60, W - 60, H - 60, weight=5)
    lp.type_line('MISSIO', 260, W - 260, 300, 170, face='clarendon', ink=BLACK)
    lp.type_line('ONE FINGER UP  =  I ASK FOR MERCY', 190, W - 190, 400, 48, face='gothic', ink=RED)
    press(lp, 'head')
    # the hand: a fist with the index finger raised, a sleeve below
    fist = np.clip(lp.ellipse(640, 1060, 230, 190) + lp.rect(420, 1000, 860, 1180), 0, 1)
    finger = lp.tube([(560, 960), (565, 640), (575, 520)], w0=118, w1=100)
    tip = lp.ellipse(575, 520, 50, 52)
    thumb = lp.tube([(470, 1110), (620, 1080), (740, 1030)], w0=86, w1=70)
    hand = np.clip(fist + finger + tip, 0, 1)
    lp.hatch(hand * lp.ramp((420, 500), (860, 1200)), angle=35, spacing=11)
    lp.key(hand, width=6, heavy=11)
    lp.clear(thumb)
    lp.key(thumb, width=5, heavy=9)
    for y in (1000, 1075, 1150):
        lp.line([(700, y), (850, y - 10)], width=6)
    sleeve = lp.poly([(470, 1230), (830, 1230), (870, 1650), (430, 1650)])
    lp.tint(sleeve, ink=RED)
    lp.key(sleeve, width=5, heavy=9)
    lp.solid(lp.rect(450, 1200, 850, 1250), ink=BLACK)
    press(lp, 'hand')
    # the referee's staff, leaning across
    staff = lp.tube([(1060, 520), (1160, 1580)], w0=34)
    lp.solid(staff, ink=BLACK)
    lp.solid(lp.ellipse(1058, 505, 30, 30), ink=RED)
    press(lp, 'staff')
    # a bone with a healed lump
    by = 1790
    bone = np.clip(lp.tube([(380, by), (1060, by)], w0=70)
                   + lp.ellipse(360, by - 35, 55, 50) + lp.ellipse(360, by + 35, 55, 50)
                   + lp.ellipse(1080, by - 35, 55, 50) + lp.ellipse(1080, by + 35, 55, 50), 0, 1)
    lump = lp.ellipse(760, by, 75, 62)
    lp.clear(np.clip(bone + lump, 0, 1))
    lp.hatch(np.clip(bone + lump, 0, 1) * lp.ramp((300, by - 80), (300, by + 80)), angle=-20, spacing=7, lo=0.5)
    lp.key(np.clip(bone + lump, 0, 1), width=6, heavy=10)
    lp.tint(lump, ink=RED)
    lp.type_line('EPHESUS  ·  HEALED WOUND', 300, W - 300, 1950, 54, face='gothic', ink=RED)
    press(lp, 'bone')
    # a film clapperboard
    cb = lp.rect(470, 2330, 970, 2440)
    lp.solid(cb, ink=BLACK)
    arm = lp.poly([(470, 2315), (970, 2250), (975, 2295), (475, 2362)])
    lp.solid(arm, ink=BLACK)
    for k in range(5):
        x = 520 + k * 95
        lp.clear(lp.poly([(x, 2305 - k * 12), (x + 45, 2299 - k * 12), (x + 25, 2345 - k * 12), (x - 20, 2351 - k * 12)]))
    lp.type_line('HOLLYWOOD', 470, 970, 2190, 100, face='gothic', ink=RED)
    press(lp, 'film')
    lp.fold('h', 1780, depth=0.4); lp.tone_edges(); lp.foxing(n=60); lp.tack(110, 110); lp.tack(W - 110, 110)
    lp.stage('aged')
    lp.save(str(Path(out) / 'mercy.png'), stages_dir=str(Path(out) / 'mercy'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_arena(out)
    paint_mercy(out)


PH = 2560
A = ['arena/%s.png' % n for n in ('00_sinopia', '01_fighters', '02_arms', '03_arena')] + ['arena.png']
B = ['mercy/%s.png' % n for n in ('00_head', '01_hand', '02_staff', '03_bone', '04_film', '05_aged')] + ['mercy.png']

EPISODE = dict(
    chapter="Gladiator Deaths",
    title="Gladiators Rarely Fought to the Death. They Cost Too Much. #shorts",
    description=("Almost everyone pictures every gladiator fight ending with one man dead. Most did not. Gladiators "
                 "were trained professionals, and they were expensive to train and keep - killing them was bad "
                 "business for their owners (lanistae). A referee, the summa rudis, could stop a bout, and a beaten "
                 "fighter could ask for mercy by raising a finger. A sponsor who insisted on a death had to pay the "
                 "owner for the lost fighter. Bones from a gladiator graveyard at Ephesus in Turkey, about 1,800 "
                 "years old, show healed wounds - signs of medical care. The image of every fight ending in death "
                 "owes a lot to Hollywood.\n\n"
                 "Busted: every gladiator fight was to the death.\n"
                 "Still true: some fights did end in death, and condemned prisoners in the arena were expected to die.\n"
                 "Debated: how often fights were fatal - estimates change from century to century.\n\n"
                 "Sources: History.com, Live Science (Alfonso Manas, UC Berkeley; Virginia Campbell, The Open "
                 "University), Big Think.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 20 Dec 2026.\n"
                 "(Myth busted)"),
    tags=['gladiators', 'gladiator', 'ancient rome', 'roman history', 'myth busted', 'colosseum', 'summa rudis',
          'missio', 'ephesus', 'history myths', 'ancient history', 'history shorts'],
    voice='bm_george',
    punch=0.08,
    say={'Ephesus': 'Effa-sus'},
    lines=["Picture two gladiators. One must die, right?",
           "Mostly not. Gladiators were trained professionals, and they cost a fortune to keep.",
           "A referee could stop the fight. A beaten fighter raised one finger to ask for mercy.",
           "If a sponsor wanted a death, he had to pay the owner for the lost man. And bones from a gladiator graveyard at Ephesus show healed wounds.",
           "Where did the myth come from? Mostly Hollywood.",
           "Busted: every fight to the death. Still true: some never walked out."],
    gaps=[0.15, 0.3, 0.35, 0.35, 0.35, 0.4],
    plates=[dict(stages=A, show=[(0, 4)]),
            dict(stages=B, show=[(0, 0), ('L2-0.1', 1), ('L2:referee', 2), ('L3:bones', 3), ('L4-0.1', 4), ('L4:mostly', 6)])],
    camera=[(0, 720, 1280, 2560), ('L0.end', 720, 1250, 2250),
            ('L1-0.1', 720, 1250, 2100), ('L1:trained', 720, 1100, 1500), ('L1:fortune', 720, 1960, 1150),
            ('L1.end', 720, 1990, 1100),
            ('L2-0.1', 720, PH + 950, 1600), ('L2:referee', 760, PH + 1050, 1900), ('L2:beaten', 720, PH + 900, 1500),
            ('L2:finger', 650, PH + 800, 1200), ('L2.end', 680, PH + 850, 1400),
            ('L3-0.1', 720, 1300, 2560), ('L3:owner', 720, 1700, 1700), ('L3:bones', 720, PH + 1735, 1650),
            ('L3:healed', 720, PH + 1810, 1500), ('L3.end', 720, PH + 1785, 1550),
            ('L4-0.1', 720, PH + 1880, 1360), ('L4:mostly', 720, PH + 1940, 1240), ('L4.end', 720, PH + 1860, 1400),
            ('L5-0.1', 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1:trained', text='MYTH', font='AlfaSlabOne-400', size=130, paper=(24, 20, 18),
                ink=(214, 60, 44), tape=False, x=540, y=170, rot=-3)],
    stamps=[dict(at='L2:finger', until='L3-0.1', text='REAL', size=96, color=(30, 70, 52), x=800, y=860, rot=-6),
            dict(at='L5:busted', text='BUSTED', size=66, color=(160, 32, 24), x=250, y=330, rot=-8),
            dict(at='L5:still', text='TRUE', size=72, color=(30, 70, 52), x=850, y=330, rot=6)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L5', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L5', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
