"""Myth Dug Up #020 (news) — A proposed class action says six US gas chains used one AI pricing tool (Kalibrate) to
push pump prices up without ever talking to each other.
Title pattern (b) number contrast.
Plates: a cut-and-paste collage with a halftone fuel pump and a price sign (newscollage), and a drafting-sheet
"case file" of the claims and the replies (blueprint). Generic objects only, no logos, no people.
Facts (Philadelphia Inquirer 1 Dec 2026; Gizmodo 30 Nov/1 Dec 2026; earlier California case: Fortune 25 Jun 2026,
ABC7 Los Angeles, Courthouse News):
- A Vineland (N.J.) woman and an Ohio man filed a proposed class action in the US District Court for the Eastern
  District of Pennsylvania (filed the day before Thanksgiving 2026) against six retailers: Wawa, Speedway, Kwik Trip,
  EG Retail, Murphy Oil USA and Quick Check.
- It alleges an "illegal algorithmic price-fixing scheme": the retailers used Kalibrate Fuel Pricing software, which
  uses data from nearby stations, to coordinate higher prices without communicating directly.
- Proposed class: everyone who bought gas from those retailers using Kalibrate in every US state except California,
  since November 2022.
- Kalibrate CEO Charles Wetzel says the allegations misunderstand the industry and that no software he knows of
  coordinates prices between competing networks. The retailers did not comment. Nothing has been proven in court.
- A similar suit over California gas prices (naming other chains) was filed in June 2026.
Facts as of 2 Dec 2026."""
from pathlib import Path
from newscollage import NewsCollage, Photo, RED, INK, MUSTARD
from blueprint import Blueprint

W, H = 1440, 2560


def pump_photo():
    p = Photo(820, 1180, seed=201)
    p.poly([(120, 1060), (700, 1060), (740, 1160), (80, 1160)], height=12, bevel=5, albedo=0.5, gloss=0.2)       # island
    p.poly([(170, 120), (650, 120), (650, 1070), (170, 1070)], z=10, height=16, bevel=8, albedo=0.86, gloss=0.35)  # body
    p.poly([(170, 120), (650, 120), (650, 250), (170, 250)], z=30, height=6, bevel=4, albedo=0.2, gloss=0.4)        # top band
    p.poly([(230, 320), (590, 320), (590, 560), (230, 560)], z=30, height=4, bevel=3, albedo=0.08, gloss=0.7)       # screen
    p.text('$ ?.??', 410, 445, 110, font='didone', tone=0.95)
    for k in range(3):                                                                                               # buttons
        p.disc(290 + k * 120, 660, 38, z=30, height=8, albedo=0.25, gloss=0.5)
    p.poly([(250, 760), (570, 760), (570, 980), (250, 980)], z=30, height=5, bevel=3, albedo=0.6, gloss=0.3)        # panel
    p.text('AI', 410, 880, 120, font='didone', tone=0.1)
    p.rod((650, 420), (760, 470), 22, z=40, albedo=0.15, metal=0.2, gloss=0.5)                                      # hose
    p.rod((760, 470), (770, 900), 22, z=40, albedo=0.15, metal=0.2, gloss=0.5)
    p.poly([(700, 300), (800, 300), (790, 430), (720, 430)], z=50, height=12, bevel=5, albedo=0.3, metal=0.6, gloss=0.6)  # nozzle
    p.glare(260, 300, 30, 180, 200, 250, strength=0.3)
    return p


def sign_photo():
    p = Photo(560, 460, seed=202)
    p.poly([(20, 20), (540, 20), (540, 440), (20, 440)], height=10, bevel=5, albedo=0.1, gloss=0.5)
    p.text('REGULAR', 280, 110, 60, font='didone', tone=0.95)
    p.poly([(60, 170), (500, 170), (500, 400), (60, 400)], z=12, height=4, bevel=2, albedo=0.04, gloss=0.6)
    p.text('UP ↑', 280, 300, 130, font='didone', tone=0.95)
    return p


def paint_collage(out):
    nc = NewsCollage(W, H, seed=2001)
    nc.board()
    for (w, h, x, y, r, sides) in ((980, 1300, 470, 760, -4, 'rb'), (900, 1200, 1010, 1650, 5, 'lt'), (820, 900, 430, 2160, -2, 'rt')):
        s = nc.newsprint(w, h, columns=3); s.tear(sides); nc.paste(s, x, y, rot=r)
    nc.stage('board')
    nc.disc(720, 1250, 660, RED)
    s = nc.print_photo(pump_photo()); s.cutout(14); nc.paste(s, 720, 1230, rot=-3)
    nc.stage('pump')
    nc.ransom('6 GAS', 500, 420, 120, rot=2)
    nc.ransom('CHAINS SUED', 290, 600, 76, rot=-2)
    nc.tape(240, 300, 200, rot=-12); nc.tape(1250, 300, 200, rot=10)
    nc.stage('ransom')
    s = nc.print_photo(sign_photo()); s.cutout(10); nc.paste(s, 990, 1900, rot=7)
    nc.label('ONE AI PRICING TOOL', 270, 2130, 56, face='typewriter_bold', rot=3)
    nc.stage('sign')
    nc.label('PENNSYLVANIA COURT', 270, 2290, 52, face='typewriter_bold', block=MUSTARD, rot=-2)
    nc.tape(290, 2280, 160, rot=70)
    nc.stage('court')
    nc.stamp(1170, 2430, [('ALLEGED', 58), ('CARTEL', 52)], rot=-10)
    nc.stage('stamp')
    nc.save(str(out / 'collage.png'), stages_dir=str(out / 'collage'))


def paint_sheet(out):
    bp = Blueprint(W, H, seed=2002)
    bp.border(50, 50, W - 50, H - 50, zones=(4, 8), size=18)
    bp.text('CASE FILE: THE AI PUMP PRICE', W / 2, 190, 50, 'ms', pen=2.2, spacing=0.2)
    bp.text('CONSUMERS v. 6 GAS RETAILERS (PROPOSED CLASS)', W / 2, 250, 28, 'ms')
    bp.stage('sheet')
    steps = (('THE TOOL', 'KALIBRATE FUEL PRICING', 'USES NEARBY RIVALS\' PRICES', 420),
             ('THE CLAIM', 'RIVALS ALL USE IT', 'PRICES RISE, NO PHONE CALL', 820),
             ('THE CLASS', 'EVERY STATE BUT CALIFORNIA', 'GAS BOUGHT SINCE NOV 2022', 1220))
    for i, (tag, a, b, y) in enumerate(steps):
        bp.box(180, y - 120, 1260, y + 140, 'heavy')
        bp.text(tag, 230, y - 50, 44, 'ls', pen=2.2)
        bp.text(a, 230, y + 30, 46, 'ls', pen=2.0)
        bp.text(b, 230, y + 100, 38, 'ls', pen=1.8)
        if i < 2:
            bp.line([(720, y + 140), (720, y + 260)], pen='heavy')
            bp.arrowhead((720, y + 278), (0, 1), size=26)
        bp.stage('step%d' % i)
    bp.view_title(720, 1560, 'THE REPLIES', size=38)
    for t, y in (('KALIBRATE: NO SOFTWARE', 1700), ('COORDINATES RIVALS', 1790), ('RETAILERS: NO COMMENT', 1920)):
        bp.text(t, 230, y, 50, 'ls', pen=2.0)
    bp.stage('replies')
    bp.cloud([(200, 2210), (1240, 2210), (1240, 2470), (200, 2470)])
    bp.text('JUNE 2026: SIMILAR SUIT', W / 2, 2315, 46, 'ms', pen=2.2)
    bp.red_text('CALIFORNIA TOO', W / 2, 2420, 64, anchor='ms')
    bp.stage('calif')
    bp.fold(xs=(720,), ys=(1280,), wear=0.7)
    bp.stain(1250, 1500, 70, 0.6)
    bp.save(str(out / 'sheet.png'), str(out / 'sheet'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_collage(out)
    paint_sheet(out)


PH = 2560
A = ['collage/%s.png' % n for n in ('00_board', '01_pump', '02_ransom', '03_sign', '04_court', '05_stamp', '06_final')]
B = ['sheet/%s.png' % n for n in ('00_sheet', '01_step0', '02_step1', '03_step2', '04_replies', '05_calif', '06_final')]

EPISODE = dict(
    chapter='The AI gas price lawsuit',
    title="Six Gas Chains. One AI Pricing Tool. One Lawsuit. #shorts",
    description=("A proposed class action filed in federal court in Pennsylvania accuses six US gas retailers - Wawa, "
                 "Speedway, Kwik Trip, EG Retail, Murphy Oil USA and Quick Check - of an \"algorithmic price-fixing scheme\". "
                 "The suit alleges they used the same AI pricing software, Kalibrate Fuel Pricing, which draws on nearby "
                 "stations' prices, to push prices up without ever talking to each other. The proposed class covers gas "
                 "bought in every state except California since November 2022. Kalibrate's CEO says the claims misunderstand "
                 "the industry and that no software he knows of coordinates prices between competitors; the retailers did "
                 "not comment. A similar suit over California gas prices was filed in June 2026.\n\n"
                 "Proven: the proposed class action was filed in federal court.\n"
                 "Alleged (not proven): that the software let rival chains fix prices.\n\n"
                 "Sources: Philadelphia Inquirer, Gizmodo, Fortune, ABC7 Los Angeles, Courthouse News.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 2 Dec 2026.\n"
                 "(Title pattern b)"),
    tags=['gas prices', 'kalibrate', 'wawa', 'speedway', 'price fixing', 'algorithmic pricing', 'ai pricing',
          'class action', 'antitrust', 'lawsuit', 'news'],
    voice='bm_george',
    punch=0.08,
    lines=["AI may have set your gas price.",
           "A new lawsuit says six gas chains, including Wawa and Speedway, used one AI pricing tool to push prices up, since twenty twenty two.",
           "The tool, called Kalibrate, uses nearby stations' prices. The suit alleges it let rivals act like a cartel, without ever talking.",
           "Kalibrate's boss says no software he knows of coordinates competitors' prices. A similar case hit California in June.",
           "Proven: the lawsuit was filed in federal court. Alleged: an algorithm quietly fixed your price."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    display=[(1, 'twenty', '2022'), (1, 'two.', '')],
    plates=[dict(stages=A, show=[(0, 1), ('L1', 2), ('L1+1.2', 3), ('L1:wawa', 4), ('L1:since', 5)]),
            dict(stages=B, show=[(0, 1), ('L2-0.1', 2), ('L2:suit', 3), ('L3', 4), ('L3:similar', 5)])],
    camera=[(0, 720, 1180, 1950), ('L0.end', 720, 1200, 2050),
            ('L1+0.1', 720, 1000, 1950), ('L1:wawa', 720, 1540, 2000), ('L1:pricing', 720, 1530, 2050),
            ('L1:since', 720, 1400, 2300), ('L1.end', 720, 1400, 2320),
            ('L2-0.1', 720, PH + 960, 1950), ('L2:suit', 720, PH + 1100, 1980),
            ('L2:without', 720, PH + 1150, 2020), ('L2.end', 720, PH + 1170, 2050),
            ('L3-0.1', 720, PH + 1500, 1980), ('L3:similar', 720, PH + 1560, 2000), ('L3.end', 720, PH + 1555, 2010),
            ('L4', 720, 1350, 2200), ('END', 720, 1350, 2300)],
    cards=[dict(at=0, until='L1-0.1', text='BREAKING', font='AlfaSlabOne-400', size=78, paper=(178, 30, 24), ink=(250, 246, 238),
                tape=False, x=540, y=95, rot=0),
           dict(at=0, until='L1-0.1', text='AI SET YOUR GAS?', font='AlfaSlabOne-400', size=80, paper=(252, 250, 246), x=540, y=300, rot=-2)],
    stamps=[dict(at='L4:proven', text='PROVEN', size=100, color=(30, 70, 52), x=520, y=1040, rot=-6),
            dict(at='L4:alleged', text='ALLEGED', size=100, color=(160, 32, 24), x=560, y=1290, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
