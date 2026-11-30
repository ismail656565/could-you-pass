"""Myth Dug Up #017 (news) — Gigabyte traces AI servers with banned Nvidia chips found in Shanghai to a Malaysian customer.
Update on the Nvidia export-control thread (see longs 002/004). Title pattern (b) number contrast.
Plates: a cut-and-paste collage with a halftone server rack, ransom letters and a BANNED stamp (newscollage), and a
drafting-sheet route map Taiwan -> Malaysia -> Shanghai with a question mark on the last leg plus the share drop
(blueprint). No logos, no likeness, no private individuals named.
Facts (Reuters via Free Malaysia Today 30 Nov 2026; Investing.com 29/30 Nov 2026; Bloomberg report of 27 Nov 2026):
- Bloomberg reported on 27 Nov that a Gigabyte-made system with 72 Nvidia Blackwell chips - chips under US export
  restrictions for China - was installed at a data centre in Shanghai (reported, not confirmed by Gigabyte).
- On 30 Nov Gigabyte spokesman Vincent Liu said the company traced the servers' serial numbers to shipments made to a
  Malaysian customer in late 2025. The customer was not named.
- Gigabyte said the equipment "should not have ended up in Shanghai" and that it did not know how it got there; it will
  immediately halt shipments to that customer if a breach of their agreement is found.
- Gigabyte shares fell nearly 6% on Monday morning (to about T$255.50) while the Taiwan benchmark rose.
Facts as of 30 Nov 2026."""
from pathlib import Path
from newscollage import NewsCollage, Photo, RED, INK, MUSTARD
from blueprint import Blueprint

W, H = 1440, 2560


def rack_photo():
    p = Photo(760, 1000, seed=171)
    p.poly([(60, 30), (700, 30), (700, 970), (60, 970)], height=14, bevel=5, albedo=0.14, metal=0.6, gloss=0.5)
    for k in range(9):                                     # server trays
        y = 70 + k * 100
        p.poly([(95, y), (665, y), (665, y + 80), (95, y + 80)], z=14, height=6, bevel=2, albedo=0.55, metal=0.9, gloss=0.6)
        for j in range(10):                                 # vents
            x = 130 + j * 34
            p.rod((x, y + 18), (x, y + 62), 4, z=20, albedo=0.12, metal=0.4)
        p.disc(560, y + 40, 11, z=20, height=3, albedo=0.95, metal=0.0, gloss=0.8)   # status light
        p.disc(610, y + 40, 11, z=20, height=3, albedo=0.95, metal=0.0, gloss=0.8)
    p.glare(250, 200, 40, 220, 200, 250, strength=0.35)
    return p


def chip_photo():
    p = Photo(420, 420, seed=172)
    p.poly([(40, 40), (380, 40), (380, 380), (40, 380)], height=8, bevel=4, albedo=0.25, metal=0.3, gloss=0.5)
    p.poly([(120, 120), (300, 120), (300, 300), (120, 300)], z=8, height=6, bevel=3, albedo=0.75, metal=1.0, gloss=0.7)
    for k in range(8):
        x = 70 + k * 40
        p.rod((x, 10), (x, 40), 5, albedo=0.8, metal=1.0); p.rod((x, 380), (x, 410), 5, albedo=0.8, metal=1.0)
    p.glare(180, 160, 20, 100, 200, 250, strength=0.4)
    return p


def paint_collage(out):
    nc = NewsCollage(W, H, seed=1701)
    nc.board()
    for (w, h, x, y, r, sides) in ((980, 1300, 470, 760, -4, 'rb'), (900, 1200, 1010, 1650, 5, 'lt'), (820, 900, 430, 2160, -2, 'rt')):
        s = nc.newsprint(w, h, columns=3); s.tear(sides); nc.paste(s, x, y, rot=r)
    nc.stage('board')
    nc.disc(720, 1250, 600, RED)
    s = nc.print_photo(rack_photo()); s.cutout(14); nc.paste(s, 720, 1280, rot=-4)
    nc.stage('rack')
    nc.ransom('72 CHIPS', 260, 420, 130, rot=2)
    nc.ransom('SHANGHAI', 210, 640, 110, rot=-2)
    nc.tape(240, 320, 200, rot=-12); nc.tape(1250, 300, 200, rot=10)
    nc.stage('ransom')
    s = nc.print_photo(chip_photo()); s.cutout(10); nc.paste(s, 1160, 1950, rot=10)
    nc.label('BANNED FOR CHINA', 110, 1980, 60, face='typewriter_bold', rot=3)
    nc.stage('chip')
    nc.label('TRAIL: MALAYSIA', 110, 2280, 64, face='typewriter_bold', block=MUSTARD, rot=-2)
    nc.tape(130, 2270, 160, rot=70)
    nc.stage('trail')
    nc.stamp(1110, 2330, ['HOW', 'DID IT', 'GET HERE?'], rot=-10)
    nc.stage('stamp')
    nc.save(str(out / 'collage.png'), stages_dir=str(out / 'collage'))


def paint_sheet(out):
    bp = Blueprint(W, H, seed=1702)
    bp.border(50, 50, W - 50, H - 50, zones=(4, 8), size=18)
    bp.text('THE ROUTE OF THE SERVERS', W / 2, 190, 50, 'ms', pen=2.2, spacing=0.2)
    bp.text('PER GIGABYTE (30 NOV) + BLOOMBERG REPORT', W / 2, 250, 28, 'ms')
    bp.stage('sheet')
    pts = {'TAIWAN': (1000, 520), 'MALAYSIA': (420, 1050), 'SHANGHAI': (980, 1450)}
    for name, (x, y) in pts.items():
        bp.circle(x, y, 60, pen='heavy')
        bp.circle(x, y, 18, pen='medium')
        bp.text(name, x, y - 90, 48, 'ms', pen=2.2)
    bp.text('GIGABYTE BUILDS', 1000, 640, 32, 'ms')
    bp.stage('dots')
    bp.line([(960, 570), (470, 1000)], pen='heavy')
    bp.arrowhead((470, 1000), (-490, 430), size=26)
    bp.text('SHIPPED LATE 2025', 560, 760, 36, 'ls', pen=2.0, rot=-41)
    bp.stage('leg1')
    bp.dashed([(470, 1090), (930, 1420)], pen='heavy', dash=(26, 16))
    bp.arrowhead((930, 1420), (460, 330), size=26)
    bp.red_text('?', 640, 1330, 160, anchor='ms')
    bp.text('72 CHIPS (REPORTED)', 840, 1580, 34, 'ms', pen=2.0)
    bp.stage('leg2')
    bp.cloud([(200, 1760), (1240, 1760), (1240, 2030), (200, 2030)])
    bp.text('"SHOULD NOT HAVE ENDED UP', W / 2, 1865, 46, 'ms', pen=2.2)
    bp.text('IN SHANGHAI" - GIGABYTE', W / 2, 1950, 46, 'ms', pen=2.2)
    bp.stage('quote')
    bp.red_text('SHARES -6%', 720, 2250, 110, rot=-4, anchor='ms')
    bp.stage('shares')
    bp.fold(xs=(720,), ys=(1280,), wear=0.7)
    bp.stain(1220, 2420, 70, 0.6)
    bp.save(str(out / 'sheet.png'), str(out / 'sheet'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_collage(out)
    paint_sheet(out)


PH = 2560
A = ['collage/%s.png' % n for n in ('00_board', '01_rack', '02_ransom', '03_chip', '04_trail', '05_stamp', '06_final')]
B = ['sheet/%s.png' % n for n in ('00_sheet', '01_dots', '02_leg1', '03_leg2', '04_quote', '05_shares', '06_final')]

EPISODE = dict(
    chapter='Gigabyte servers in Shanghai',
    title="72 Banned Nvidia Chips in Shanghai. The Trail Led to Malaysia #shorts",
    description=("Update on the Nvidia export story. Bloomberg reported that a Gigabyte-made server system with 72 Nvidia "
                 "Blackwell chips - chips the US restricts for China - was installed at a data centre in Shanghai. On "
                 "30 November Taiwan's Gigabyte said it had traced the servers' serial numbers to shipments to a Malaysian "
                 "customer in late 2025. The company says the equipment \"should not have ended up in Shanghai\", that it "
                 "does not know how it got there, and that it will halt shipments to that customer if a breach is found. "
                 "Gigabyte shares fell nearly 6%.\n\n"
                 "Proven: Gigabyte says the servers were shipped to a customer in Malaysia.\n"
                 "Debated: how and by whom they reached Shanghai - that part is still unexplained.\n\n"
                 "Sources: Reuters, Bloomberg, Investing.com, Free Malaysia Today.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 30 Nov 2026.\n"
                 "(Title pattern b)"),
    tags=['nvidia', 'gigabyte', 'export controls', 'ai chips', 'blackwell', 'china', 'malaysia', 'shanghai',
          'chip smuggling', 'tech news', 'news'],
    voice='bm_george',
    lines=["Forbidden chips, found in Shanghai.",
           "Bloomberg reported a server system with seventy-two Blackwell chips, chips America bans for China, running in a Shanghai data center.",
           "Now its maker, Taiwan's Gigabyte, says the serial numbers lead to a customer in Malaysia, shipped late last year.",
           "Gigabyte says the gear should never have reached Shanghai, and it will cut that customer off if a breach is found. Its shares fell six percent.",
           "Proven: the servers went to Malaysia. Debated: who moved them to China."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    display=[(1, 'seventy-two', '72')],
    plates=[dict(stages=A, show=[(0, 3), ('L1', 4), ('L1:running', 5)]),
            dict(stages=B, show=[(0, 2), ('L3', 4), ('L3:shares', 5), ('L4', 6)])],
    camera=[(0, 720, 1150, 2300), ('L0.end', 720, 1200, 2350), ('L1+0.2', 720, 1500, 2250), ('L1:running', 720, 1450, 2100),
            ('L1.end', 720, 1450, 2150),
            ('L2-0.1', 720, PH + 900, 2000), ('L2:serial', 720, PH + 900, 1900), ('L2.end', 720, PH + 950, 1950),
            ('L3-0.1', 720, PH + 1300, 2300), ('L3:should', 720, PH + 1450, 2200), ('L3:shares', 720, PH + 1490, 2100), ('L4', 720, PH + 1300, 2450),
            ('END', 720, PH + 1300, 2500)],
    cards=[dict(at=0, until='L1-0.1', text='BREAKING', font='AlfaSlabOne-400', size=78, paper=(178, 30, 24), ink=(250, 246, 238),
                tape=False, x=540, y=95, rot=0),
           dict(at=0, until='L1-0.1', text='BANNED CHIPS FOUND', font='AlfaSlabOne-400', size=68, paper=(252, 250, 246), x=540, y=1720, rot=-2),
           dict(at='L2', until='L3-0.1', text='TRACED TO MALAYSIA', font='AlfaSlabOne-400', size=68, x=540, y=1720, rot=2),
           dict(at='L3', until='L3:shares-0.2', text='HOW DID IT MOVE?', size=80, x=540, y=1720, rot=-2)],
    stamps=[dict(at='L4:proven', text='PROVEN', size=100, color=(30, 70, 52), x=540, y=560, rot=-6),
            dict(at='L4:debated', text='DEBATED', size=100, color=(160, 32, 24), x=560, y=780, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
