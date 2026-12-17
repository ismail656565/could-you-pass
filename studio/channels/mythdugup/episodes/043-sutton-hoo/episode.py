"""Myth Dug Up #043 (LEGEND PROVEN, "'Just a Poem'" skeleton) — Sutton Hoo: the Old English epic Beowulf opens with
a dead king (Scyld Scefing) sent off in a ship piled with treasure. In 1939 Basil Brown dug the largest mound at
Sutton Hoo (Suffolk, England) and found the imprint of a buried ship, its iron rivets still in rows, with a burial
chamber full of royal treasure.
Plates: a Roman-style floor mosaic of one huge generic face-mask war helmet (own design: iron cap with crest, gold
brows with red garnet stones, nose-and-moustache piece, cheek guards) on a blue ground, and a field-notebook plan of
the ship imprint (codex): hull outline, rows of rivets, ribs, the burial chamber rubbed with red chalk (schematic).
Objects only, no people.
Facts (National Trust "History of archaeology at Sutton Hoo"; National Geographic "The ghostly treasure ship of
Sutton Hoo"; British Museum "The Sutton Hoo ship burial" / "Who was buried at Sutton Hoo"):
- Landowner Edith Pretty hired Basil Brown, a self-taught local archaeologist; he dug Mounds 2-4 in 1938 and from
  May 1939 the largest mound, Mound 1 (the Great Ship Burial). He found rivets in position at the prow, and the
  ship's imprint in the sand with iron rivets/nails at regular intervals; the wood had rotted away.
- The ship imprint is more than 80 feet (about 27 m) long; the mounds date to about 625 AD (~1,400 years ago).
- Finds: 263 objects incl. the iron helmet with face mask (found in fragments), gold belt buckle, gold shoulder
  clasps inlaid with garnet and glass, silver bowls and spoons, a shield, a sword with jewelled hilt, coins.
- Edith Pretty donated the treasure to the British Museum in 1939.
- Beowulf (Old English epic) opens with Scyld Scefing's ship funeral with treasure; National Geographic notes
  "almost certainly no direct link" between poem and site - so the episode says only that such royal ship burials
  were real, not that Sutton Hoo is the poem's grave.
- Debated: who was buried; the mainstream theory is Raedwald, king of East Anglia, who died about 624.
Facts as of 17 Dec 2026."""
from pathlib import Path
import numpy as np
from mosaic import Mosaic
from codex import Codex
from core import blob_pts

W, H = 1440, 2560
CX = 720


def helmet_parts(m):
    """an own-design face-mask war helmet seen from the front"""
    U = lambda *ms: np.clip(sum(ms), 0, 1)
    cap = m.poly_mask([(CX - 430, 1060), (CX - 410, 820), (CX - 330, 640), (CX - 190, 520), (CX, 480),
                       (CX + 190, 520), (CX + 330, 640), (CX + 410, 820), (CX + 430, 1060)])
    crest = m.band([(CX, 470), (CX, 1000)], 54)
    crest_head = m.ellipse(CX, 1010, 60, 44)
    face = m.poly_mask([(CX - 330, 1040), (CX + 330, 1040), (CX + 300, 1500), (CX + 210, 1820), (CX, 1880),
                        (CX - 210, 1820), (CX - 300, 1500)])
    cheeks = U(m.poly_mask([(CX - 450, 1040), (CX - 330, 1040), (CX - 300, 1500), (CX - 230, 1800), (CX - 420, 1700),
                            (CX - 470, 1350)]),
               m.poly_mask([(CX + 450, 1040), (CX + 330, 1040), (CX + 300, 1500), (CX + 230, 1800), (CX + 420, 1700),
                            (CX + 470, 1350)]))
    neck = m.poly_mask([(CX - 470, 1060), (CX - 560, 1250), (CX - 600, 1600), (CX - 470, 1560), (CX - 450, 1060)]) + \
        m.poly_mask([(CX + 470, 1060), (CX + 560, 1250), (CX + 600, 1600), (CX + 470, 1560), (CX + 450, 1060)])
    brows = U(m.band([(CX - 330, 1170), (CX - 220, 1090), (CX - 60, 1110)], 46),
              m.band([(CX + 60, 1110), (CX + 220, 1090), (CX + 330, 1170)], 46))
    eyes = U(m.ellipse(CX - 185, 1230, 105, 58), m.ellipse(CX + 185, 1230, 105, 58))
    nose = m.poly_mask([(CX - 40, 1120), (CX + 40, 1120), (CX + 75, 1480), (CX - 75, 1480)])
    moust = U(m.band([(CX - 260, 1600), (CX - 140, 1530), (CX, 1500)], 50),
              m.band([(CX, 1500), (CX + 140, 1530), (CX + 260, 1600)], 50))
    mouth = m.band([(CX - 120, 1660), (CX + 120, 1660)], 22)
    garnets = U(*[m.ellipse(x, y, 20, 20) for x, y in
                  [(CX - 300, 1148), (CX - 230, 1102), (CX - 150, 1094), (CX - 80, 1106),
                   (CX + 300, 1148), (CX + 230, 1102), (CX + 150, 1094), (CX + 80, 1106)]])
    return cap, U(crest, crest_head), face, np.clip(cheeks + neck, 0, 1), brows, eyes, nose, moust, mouth, garnets


def paint_mosaic(out):
    m = Mosaic(W, H, seed=431, tile=14)
    m.shade(np.ones((H, W), np.float32), 'sky', 'navy', (CX, 300), (CX, 2400))
    cap, crest, face, guards, brows, eyes, nose, moust, mouth, garnets = helmet_parts(m)
    metal = np.clip(cap + face + guards, 0, 1)
    gold = np.clip(brows + nose + moust + crest, 0, 1)
    m.shade(metal, 'white', 'slate', (CX - 300, 500), (CX + 300, 1900))
    m.shade(gold, 'gold', 'ochre', (CX, 1000), (CX, 1700))
    m.paint(eyes, 'black')
    m.paint(mouth, 'black')
    m.sinopia(metal, width=3.4)
    m.stage('sinopia')
    m.frame(40, 40, W - 40, H - 40, 90, size=12, stones=['black'])
    m.frame(130, 130, W - 130, H - 130, 30, size=11, stones=['gold', 'ochre'])
    m.outline(np.clip(metal + gold, 0, 1), 'black', 1, 8)
    m.fill(eyes, 8, colour='black')
    m.fill(mouth, 7, colour='black')
    m.fill(np.clip(metal - gold - eyes - mouth, 0, 1), 8)
    m.stage('helmet')
    m.outline(gold * (1 - garnets), 'umber', 1, 7)
    m.fill(np.clip(gold - garnets, 0, 1), 7)
    m.stage('gold')
    for k in range(8):
        cx, cy = [(CX - 300, 1148), (CX - 230, 1102), (CX - 150, 1094), (CX - 80, 1106),
                  (CX + 300, 1148), (CX + 230, 1102), (CX + 150, 1094), (CX + 80, 1106)][k]
        m.fill(m.ellipse(cx, cy, 20, 20), 8, colour='scarlet')
    # panel lines on the cap (rows of small dark stones)
    for x in (CX - 260, CX + 260):
        m.line([(x, 640 if x < CX else 640), (x * 0.9 + CX * 0.1, 1030)], 'slate', 7)
    m.line([(CX - 420, 1040), (CX + 420, 1040)], 'black', 8)
    m.stage('garnets')
    inner = m.rect(160, 160, W - 160, H - 160)
    m.halo(inner, rows=2, size=12, stones=['black', 'navy'])
    m.rows(inner * (1 - m.everything()), size=13, wobble=5, stones=['blue', 'navy', 'blue'])
    m.rows(np.clip(1 - m.everything(), 0, 1), size=12, stones=['black', 'umber'])
    m.stage('ground')
    m.lacuna(m.poly_mask(blob_pts(1200, 2250, 80, 70, rough=0.3, seed=7)))
    m.crack([(1440, 700), (1330, 740), (1250, 710)])
    m.patina(0.6)
    m.save(str(Path(out) / 'mosaic.png'), stages_dir=str(Path(out) / 'mosaic'))


def hull_half(t):
    """half-width of the ship at t in [0, 1] (bow at 0, stern at 1)"""
    return 300 * np.sin(np.pi * np.clip(t, 0, 1)) ** 0.65


def paint_plan(out):
    c = Codex(W, H, seed=4301)
    c.sheet(stains=[(1250, 2300, 160)], lost_corner='bl', foxing=0.8)
    c.stage('sheet')
    c.write(['MOUND 1'], 120, 140, size=96, mirror=False, ink=1.0)
    c.write(['Sutton Hoo · the ship imprint · 1939 (sketch)'], 125, 205, size=34, mirror=False, ink=0.8)
    c.stage('title')
    Y0, Y1 = 420, 2200
    ts = np.linspace(0, 1, 160)
    ys = Y0 + (Y1 - Y0) * ts
    left = np.stack([CX - hull_half(ts), ys], 1)
    right = np.stack([CX + hull_half(ts), ys], 1)
    hullpoly = np.vstack([left, right[::-1]])
    sand = np.clip(c.poly_mask([(110, 330), (1330, 330), (1330, 2290), (110, 2290)]) - c.poly_mask(hullpoly), 0, 1)
    c.hatch(sand, shade=0.3, angle=55, spacing=9, levels=(0.2,), cross=None)
    c.contour(hullpoly, width=5.0, closed=True)
    c.stage('hull')
    # ribs
    for t in np.linspace(0.06, 0.94, 26):
        y, hw = Y0 + (Y1 - Y0) * t, hull_half(t)
        c.ruled((CX - hw + 8, y), (CX + hw - 8, y), width=1.6, ink=0.7)
    # rows of rivets along the strakes
    for f in (0.28, 0.55, 0.8, 0.97):
        for t in np.linspace(0.02, 0.98, 70):
            hw = hull_half(t) * f
            y = Y0 + (Y1 - Y0) * t
            for x in (CX - hw, CX + hw):
                if hw > 6:
                    c.quill(Codex.arc(x, y, 6.5, 0, 360), width=3.4)
    c.ruled((CX, Y0 + 10), (CX, Y1 - 10), width=2.0)
    c.stage('rivets')
    ch = [(CX - 230, 1150), (CX + 230, 1150), (CX + 230, 1560), (CX - 230, 1560)]
    for p, q in zip(ch, ch[1:] + ch[:1]):
        c.ruled(p, q, width=3.4)
    c.rub(c.poly_mask(ch), amount=0.55)
    c.hatch(c.poly_mask(ch), shade=0.35, angle=35, spacing=8, levels=(0.2,), cross=None)
    c.stage('chamber')
    c.write(['BOW'], CX - 50, Y0 - 40, size=40, mirror=False)
    c.write(['STERN'], CX - 75, Y1 + 80, size=40, mirror=False)
    c.write(['burial chamber'], CX - 150, 1640, size=34, mirror=False, ink=1.0)
    c.write(['helmet · gold · garnets'], CX - 190, 1100, size=30, mirror=False, ink=0.95)
    c.write(['iron rivets'], 1080, 760, size=32, mirror=False, ink=0.9)
    c.arrow([(1090, 780), (CX + hull_half(0.2) * 0.97 + 12, Y0 + (Y1 - Y0) * 0.2)], width=1.8, head=14)
    c.write(['over 80 ft'], 120, 1300, size=36, mirror=False, ink=0.95)
    c.arrow([(260, 1250), (260, Y0 + 20)], width=1.8, head=14)
    c.arrow([(260, 1340), (260, Y1 - 20)], width=1.8, head=14)
    c.stage('notes')
    c.save(str(Path(out) / 'plan.png'), stages_dir=str(Path(out) / 'plan'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_mosaic(out)
    paint_plan(out)


PH = 2560
A = ['mosaic/%s.png' % n for n in ('00_sinopia', '01_helmet', '02_gold', '03_garnets', '04_ground')] + ['mosaic.png']
B = ['plan/%s.png' % n for n in ('00_sheet', '01_title', '02_hull', '03_rivets', '04_chamber', '05_notes')] + ['plan.png']

EPISODE = dict(
    chapter="Sutton Hoo",
    title="Beowulf's Ship Burial Was 'Just a Poem'. Then Sutton Hoo. #shorts",
    description=("The Old English epic Beowulf opens with a dead king sent off in a ship piled with treasure. "
                 "It sounded like pure poetry. In 1939, landowner Edith Pretty had the self-taught archaeologist "
                 "Basil Brown dig the largest burial mound at Sutton Hoo in Suffolk, England. The wood had rotted "
                 "away, but rows of iron rivets in the sand showed a ship more than 80 feet (about 27 m) long. In its "
                 "burial chamber: 263 objects, among them an iron helmet with a face mask, a gold belt buckle and "
                 "gold shoulder clasps set with garnets, buried around 625 AD. Edith Pretty gave the treasure to the "
                 "British Museum.\n\n"
                 "Proven: kings really were buried in ships with gold.\n"
                 "Debated: who this king was - the leading theory is Raedwald of East Anglia (died about 624). "
                 "The site is not the grave described in the poem.\n\n"
                 "Sources: British Museum, National Trust, National Geographic.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 17 Dec 2026.\n"
                 "(Legend proven)"),
    tags=['sutton hoo', 'beowulf', 'ship burial', 'anglo-saxon', 'sutton hoo helmet', 'basil brown',
          'edith pretty', 'raedwald', 'british museum', 'archaeology', 'legend', 'history shorts'],
    voice='bm_george',
    punch=0.08,
    say={'Raedwald': 'Red-wald', 'Beowulf': 'Bay-o-wulf'},
    lines=["Beowulf's gold ship? Just a poem.",
           "The old English epic opens with a dead king sent out in a ship piled with treasure. For centuries, it sounded like pure legend.",
           "Then, in nineteen thirty-nine, Basil Brown dug the biggest mound at Sutton Hoo, in England, and found rows of iron rivets from a buried ship.",
           "Inside: a helmet, gold buckles, garnet clasps. Two hundred sixty-three objects, about fourteen hundred years old.",
           "Proven: kings really were buried in ships with gold. Debated: who this king was. Maybe Raedwald."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    display=[(2, 'nineteen', '1939,'), (2, 'thirty-nine,', ''), (3, 'two', '263'), (3, 'hundred', ''),
             (3, 'sixty-three', ''), (3, 'fourteen', '1,400')],
    plates=[dict(stages=A, show=[(0, 5)]),
            dict(stages=B, show=[(0, 1), ('L2', 2), ('L2:biggest', 3), ('L2:buried', 4), ('L2:ship', 6)])],
    camera=[(0, 720, 1180, 1500), ('L0.end', 720, 1200, 1700),
            ('L1+0.1', 720, 1230, 900), ('L1:dead', 720, 1230, 1000), ('L1:ship', 720, 760, 1100),
            ('L1:treasure', 720, 1120, 800), ('L1:for', 720, 1200, 1300), ('L1:legend', 720, 1280, 2560),
            ('L1.end', 720, 1280, 2560),
            ('L2-0.1', 720, PH + 1280, 2560), ('L2:basil', 720, PH + 1250, 2300), ('L2:sutton', 720, PH + 800, 1300),
            ('L2:rows', 720, PH + 1100, 1300), ('L2:buried', 720, PH + 1350, 1700), ('L2.end', 720, PH + 1300, 2300),
            ('L3-0.1', 720, 1180, 1500), ('L3:gold', 720, 1150, 1150), ('L3:garnet', 720, 1120, 900),
            ('L3:two', 720, 1250, 1900), ('L3.end', 720, 1280, 2400),
            ('L4-0.1', 720, PH + 1300, 2560), ('L4:debated', 720, PH + 1300, 2400), ('END', 720, PH + 1300, 2560)],
    cards=[dict(at=0, until='L1-0.1', text='JUST A POEM?', font='AlfaSlabOne-400', size=100, paper=(24, 20, 18),
                ink=(229, 176, 57), tape=False, x=540, y=170, rot=-2),
           dict(at='L2:nineteen', until='L3-0.1', text='1939', font='AlfaSlabOne-400', size=110,
                paper=(252, 250, 246), ink=(150, 34, 26), x=840, y=260, rot=3),
           dict(at='L3:two', until='L3.end', text='263 OBJECTS', font='AlfaSlabOne-400', size=72,
                paper=(252, 250, 246), ink=(150, 34, 26), x=760, y=250, rot=3)],
    stamps=[dict(at='L1:legend', until='L2-0.1', text='LEGEND', size=84, color=(160, 32, 24), x=540, y=1620, rot=-6),
            dict(at='L4:proven', text='PROVEN', size=84, color=(30, 70, 52), x=300, y=950, rot=-5),
            dict(at='L4:debated', text='DEBATED', size=84, color=(160, 32, 24), x=780, y=1080, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
