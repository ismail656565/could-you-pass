"""Myth Dug Up #015 (news) — OpenAI files counterclaims against Apple in their trade-secrets fight over AI devices.
Plates: a cut-and-paste collage with a halftone smartphone and a small round AI gadget facing each other, a gavel and
ransom letters (newscollage), and a case file with the timeline and who claims what (blueprint). No logos, no likeness.
Title pattern (c) question.
Facts (Financial Times 27 Nov 2026, as cited by 9to5Mac 27 Nov 2026 and Gizmodo 27 Nov 2026):
- July 2026: Apple sued OpenAI, its device unit io Products and two former Apple employees, alleging confidential
  hardware/engineering information was taken to help OpenAI's consumer-device effort. OpenAI disputes this.
- Fri 27 Nov 2026: OpenAI filed counterclaims in California federal court, alleging Apple stole OpenAI trade secrets and
  is "coercing and threatening" suppliers working with OpenAI, to block its access to hardware suppliers.
- October 2026: OpenAI said an employee who returned to Apple sent more than 100 confidential files about unreleased
  OpenAI hardware to personal accounts; Apple said (15 Oct) its investigation had not located OpenAI confidential info.
- Apple statement 27 Nov: counterclaims are "a transparent attempt to distract" from its lawsuit.
- Trial scheduled for 19 July 2027. No ruling on the merits; everything is alleged.
- OpenAI bought Jony Ive's firm io; both companies are racing to sell AI personal devices.
Facts as of 29 Nov 2026."""
from pathlib import Path
from newscollage import NewsCollage, Photo, RED, INK, MUSTARD
from blueprint import Blueprint

W, H = 1440, 2560


def phone_photo():
    p = Photo(520, 960, seed=151)
    p.poly([(60, 30), (460, 30), (490, 70), (490, 890), (460, 930), (60, 930), (30, 890), (30, 70)],
           height=10, bevel=5, albedo=0.12, metal=0.5, gloss=0.7)
    p.poly([(60, 80), (460, 80), (460, 880), (60, 880)], z=10, height=2, bevel=1, albedo=0.5, metal=0.1, gloss=0.8)
    for r in range(5):
        for c in range(4):
            x, y = 90 + c * 95, 130 + r * 110
            p.poly([(x, y), (x + 66, y), (x + 66, y + 66), (x, y + 66)], z=12, height=3, bevel=2,
                   albedo=0.25 + 0.15 * ((r + c) % 3), metal=0.1, gloss=0.5)
    p.glare(180, 260, 60, 260, 200, 250, strength=0.45)
    return p


def gadget_photo():
    p = Photo(520, 520, seed=152)
    p.disc(260, 260, 230, height=22, bevel=12, albedo=0.85, metal=0.2, gloss=0.8)
    p.ring(260, 260, 150, 170, z=22, albedo=0.3, metal=0.6)
    p.dome(260, 260, 120, z=22, height=20, albedo=0.15, metal=0.4, gloss=0.9)
    p.disc(260, 260, 26, z=42, height=3, albedo=0.95, gloss=0.9)
    p.glare(200, 190, 40, 140, 200, 250, strength=0.5)
    return p


def gavel_photo():
    p = Photo(620, 360, seed=153)
    p.rod((80, 300), (400, 150), 16, albedo=0.45, metal=0.1, gloss=0.4)
    p.poly([(330, 40), (560, 40), (580, 70), (580, 190), (560, 220), (330, 220), (310, 190), (310, 70)],
           z=10, height=20, bevel=10, albedo=0.4, metal=0.1, gloss=0.5)
    p.glare(420, 90, 30, 120, 200, 250, strength=0.35)
    return p


def paint_collage(out):
    nc = NewsCollage(W, H, seed=1501)
    nc.board()
    for (w, h, x, y, r, sides) in ((980, 1300, 470, 760, -4, 'rb'), (900, 1200, 1010, 1650, 5, 'lt'), (820, 900, 430, 2160, -2, 'rt')):
        s = nc.newsprint(w, h, columns=3); s.tear(sides); nc.paste(s, x, y, rot=r)
    nc.stage('board')
    nc.disc(720, 1230, 600, RED)
    s = nc.print_photo(phone_photo()); s.cutout(14); nc.paste(s, 470, 1230, rot=-8)
    s = nc.print_photo(gadget_photo()); s.cutout(14); nc.paste(s, 1010, 1180, rot=6)
    nc.label('PHONE MAKER', 220, 1800, 44, face='typewriter_bold', rot=-3)
    nc.label('AI LAB', 900, 1560, 44, face='typewriter_bold', rot=4)
    nc.stage('devices')
    nc.ransom('APPLE vs', 220, 400, 96, rot=2)
    nc.ransom('OPENAI', 300, 620, 104, rot=-2)
    nc.tape(240, 320, 200, rot=-12); nc.tape(1250, 300, 200, rot=10)
    nc.stage('ransom')
    s = nc.print_photo(gavel_photo()); s.cutout(10); nc.paste(s, 1030, 1990, rot=-10)
    nc.label('NOW: OPENAI SUES BACK', 110, 2000, 58, face='typewriter_bold', rot=3)
    nc.stage('gavel')
    nc.label('SUPPLIERS "THREATENED"?', 110, 2300, 60, face='typewriter_bold', block=MUSTARD, rot=-2)
    nc.tape(130, 2290, 160, rot=70)
    nc.stage('suppliers')
    nc.stamp(1110, 2280, ['ALL', 'ALLEGED'], rot=-10)
    nc.stage('stamp')
    nc.save(str(out / 'collage.png'), stages_dir=str(out / 'collage'))


def paint_sheet(out):
    bp = Blueprint(W, H, seed=1502)
    bp.border(50, 50, W - 50, H - 50, zones=(4, 8), size=18)
    bp.text('CASE FILE: APPLE v. OPENAI', W / 2, 190, 50, 'ms', pen=2.2, spacing=0.2)
    bp.text('CALIFORNIA FEDERAL COURT · AI DEVICES', W / 2, 250, 28, 'ms')
    bp.stage('sheet')
    bp.view_title(720, 380, 'TIMELINE', size=34)
    rows = (('JUL 26', 'APPLE SUES OPENAI'), ('OCT 26', 'OPENAI: "100+ FILES TAKEN"'),
            ('NOV 27', 'OPENAI SUES BACK'), ('JUL 27', 'TRIAL DATE'))
    bx, by, rh = 130, 440, 150
    bp.table(bx, by, [300, 880], [rh] * 4, pen='thin', outer='heavy')
    for i, (a, v) in enumerate(rows):
        yy = by + i * rh + 98
        bp.text(a, bx + 40, yy, 50, 'ls', pen=2.2)
        bp.text(v, bx + 340, yy, 42, 'ls', pen=2.0)
        if i == 1:
            bp.stage('rows')
    bp.stage('rows2')
    bp.view_title(720, 1150, "OPENAI'S CLAIMS", size=34)
    dem = (('STOLE TRADE SECRETS', 1260), ('PRESSURED SUPPLIERS', 1370), ('BLOCKED ITS HARDWARE', 1480))
    for t, y in dem:
        bp.box(190, y - 50, 250, y + 10, 'heavy')
        bp.red([(198, y - 20), (215, y), (245, y - 48)], width=6)
        bp.text(t, 290, y, 46, 'ls', pen=2.0)
    bp.stage('claims')
    bp.red_text('ALL ALLEGED', 720, 1660, 120, rot=-3, anchor='ms')
    bp.text('NO RULING YET', W / 2, 1740, 32, 'ms')
    bp.stage('alleged')
    bp.cloud([(200, 1810), (1240, 1810), (1240, 2070), (200, 2070)])
    bp.text('APPLE: "A TRANSPARENT', W / 2, 1910, 48, 'ms', pen=2.2)
    bp.text('ATTEMPT TO DISTRACT"', W / 2, 2000, 48, 'ms', pen=2.2)
    bp.stage('apple')
    bp.fold(xs=(720,), ys=(1280,), wear=0.7)
    bp.stain(1220, 2420, 70, 0.6)
    bp.save(str(out / 'sheet.png'), str(out / 'sheet'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_collage(out)
    paint_sheet(out)


PH = 2560
A = ['collage/%s.png' % n for n in ('00_board', '01_devices', '02_ransom', '03_gavel', '04_suppliers', '05_stamp', '06_final')]
B = ['sheet/%s.png' % n for n in ('00_sheet', '01_rows', '02_rows2', '03_claims', '04_alleged', '05_apple', '06_final')]

EPISODE = dict(
    chapter='OpenAI vs Apple',
    title="Why Is OpenAI Suddenly Suing Apple? #shorts",
    description=("OpenAI has filed counterclaims against Apple in California federal court, according to the Financial Times. "
                 "In July, Apple sued OpenAI and its device unit io, alleging former Apple employees took confidential hardware "
                 "information to help OpenAI build AI devices; OpenAI disputes that. Now OpenAI alleges Apple stole its trade "
                 "secrets and is coercing and threatening suppliers that work with OpenAI. Apple calls the counterclaims "
                 "\"a transparent attempt to distract\" from its lawsuit. A trial is scheduled for July 2027. No court has "
                 "ruled on the merits.\n\n"
                 "Proven: both companies are suing each other; a trial date is set.\n"
                 "Debated: who, if anyone, took whose secrets - every claim here is an allegation.\n\n"
                 "Sources: Financial Times, 9to5Mac, Gizmodo, Apple statement.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 29 Nov 2026.\n"
                 "(Title pattern c)"),
    tags=['openai', 'apple', 'lawsuit', 'trade secrets', 'ai devices', 'io', 'chatgpt', 'iphone', 'tech news', 'news'],
    voice='bm_george',
    lines=["Apple just got sued back.",
           "In July, Apple accused OpenAI of poaching its engineers to get iPhone hardware secrets. Now OpenAI has filed counterclaims in a California court.",
           "OpenAI alleges Apple stole its trade secrets, and reportedly threatened suppliers building OpenAI's new AI devices.",
           "Apple calls it a transparent attempt to distract. A trial is set for July twenty twenty-seven.",
           "Proven: both sides are suing. Debated: who, if anyone, stole what."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    display=[(3, 'twenty', '2027'), (3, 'twenty-seven.', '')],
    plates=[dict(stages=A, show=[(0, 2), ('L1:now', 3), ('L2', 4), ('L2:suppliers', 5)]),
            dict(stages=B, show=[(0, 2), ('L2:trade', 3), ('L2.end', 4), ('L3', 6)])],
    camera=[(0, 720, 1150, 2300), ('L0.end', 720, 1200, 2350), ('L1+0.2', 720, 1450, 2300), ('L1:now', 720, 1650, 2200),
            ('L1.end', 720, 1700, 2250),
            ('L2-0.1', 720, 1800, 2150), ('L2:trade', 720, PH + 1250, 2100), ('L2.end', 720, PH + 1400, 2150),
            ('L3-0.1', 720, PH + 1500, 2100), ('L3:trial', 720, PH + 1510, 2100), ('L4', 720, PH + 1300, 2450),
            ('END', 720, PH + 1300, 2500)],
    cards=[dict(at=0, until='L1-0.1', text='BREAKING', font='AlfaSlabOne-400', size=78, paper=(178, 30, 24), ink=(250, 246, 238),
                tape=False, x=540, y=95, rot=0),
           dict(at=0, until='L1-0.1', text='OPENAI SUES BACK', font='AlfaSlabOne-400', size=84, paper=(252, 250, 246), x=540, y=1720, rot=-2),
           dict(at='L2', until='L3-0.1', text='STOLEN SECRETS?', font='AlfaSlabOne-400', size=84, x=540, y=1720, rot=2),
           dict(at='L3', until='L4-0.1', text='TRIAL: JULY 2027', size=80, x=540, y=1720, rot=-2)],
    stamps=[dict(at='L4:proven', text='PROVEN', size=100, color=(30, 70, 52), x=540, y=560, rot=-6),
            dict(at='L4:debated', text='DEBATED', size=100, color=(160, 32, 24), x=560, y=780, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
