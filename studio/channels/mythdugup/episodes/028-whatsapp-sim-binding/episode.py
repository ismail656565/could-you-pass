"""Myth Dug Up #028 (TECH "affects YOU") — India's SIM-binding rule: WhatsApp must stop working when the SIM used to
register the account is removed from the phone, and periodically log out users on computers. A government panel
rejected WhatsApp's offer to apply it only to high-risk users and set a 31 December deadline.
Title pattern: tech "affects YOU" (consequence + deadline).
Plates: a cut-and-paste collage with a halftone generic smartphone and a SIM card sliding out (newscollage), and a
drafting sheet with a phone/SIM diagram and the timeline (blueprint). Generic objects only, no logos, no people.
Facts (Reuters 2 Dec 2026 via The Star / TimesLive / Khaleej Times / Deccan Chronicle; Digit; 91mobiles):
- Telecoms ministry (DoT) issued SIM-binding directions in Nov 2025 under the Telecom Cyber Security Rules; they also
  cover Telegram and Signal (and other messaging apps).
- Under the rules WhatsApp must stop working if the SIM used to register the account is no longer in the phone, and
  must periodically log out users on computers.
- A home-ministry-chaired panel met on 16 Nov; WhatsApp offered to apply the rules only to "high-risk users", 3% to 4%
  of its Indian user base; the panel rejected it, saying WhatsApp's risk assessments "may not reflect" India's
  cybercrime threats. Telecoms ministry: "Despite repeated reminders, WhatsApp has not implemented the directions."
- Deadline to comply: 31 December. WhatsApp has more than 500 million users in India.
- India lost $2.5 billion to cyberfraud in 2025; 22,151 "digital arrest" scams reported so far this year.
- WhatsApp and the ministry did not respond to Reuters. Industry bodies and digital-rights activists say the rules
  overreach and will disrupt communication for millions of genuine users.
Facts as of 6 Dec 2026."""
from pathlib import Path
from newscollage import NewsCollage, Photo, RED, MUSTARD
from blueprint import Blueprint

W, H = 1440, 2560


def phone_photo():
    p = Photo(1000, 1200, seed=281)
    p.poly([(170, 60), (690, 60), (690, 1140), (170, 1140)], z=4, height=26, bevel=40, albedo=0.25, metal=0.6, gloss=0.6)
    p.poly([(205, 120), (655, 120), (655, 1080), (205, 1080)], z=30, height=2, bevel=4, albedo=0.06, metal=0.0, gloss=0.9)
    for (x0, y0, x1, y1) in ((240, 220, 520, 320), (380, 370, 620, 450), (240, 500, 560, 600), (420, 650, 620, 730)):
        p.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z=33, height=3, bevel=10, albedo=0.85, metal=0.0, gloss=0.2)
    p.text('NO SIM', 430, 900, 80, font='didone', tone=0.9)
    # the SIM tray sliding out of the right edge, with the card and its gold chip
    p.poly([(640, 760), (960, 760), (960, 900), (640, 900)], z=12, height=8, bevel=4, albedo=0.6, metal=0.9, gloss=0.5)
    p.poly([(700, 600), (930, 600), (930, 980), (740, 980), (700, 940)], z=40, height=6, bevel=3, albedo=0.92, metal=0.0, gloss=0.3)
    p.poly([(760, 680), (880, 680), (880, 800), (760, 800)], z=47, height=3, bevel=2, albedo=0.8, metal=1.0, gloss=0.8)
    p.glare(330, 300, 40, 260, 200, 260, strength=0.35)
    return p


def paint_collage(out):
    nc = NewsCollage(W, H, seed=2801)
    nc.board()
    for (w, h, x, y, r, sides) in ((980, 1300, 470, 760, -4, 'rb'), (900, 1200, 1010, 1650, 5, 'lt'), (820, 900, 430, 2160, -2, 'rt')):
        s = nc.newsprint(w, h, columns=3); s.tear(sides); nc.paste(s, x, y, rot=r)
    nc.stage('board')
    nc.disc(720, 1250, 660, RED)
    s = nc.print_photo(phone_photo()); s.cutout(14); nc.paste(s, 720, 1250, rot=-4)
    nc.stage('phone')
    nc.ransom('NO SIM?', 330, 430, 120, rot=3)
    nc.ransom('NO  WHATSAPP', 250, 610, 78, rot=-2)
    nc.tape(260, 330, 200, rot=-12); nc.tape(1190, 350, 200, rot=10)
    nc.stage('ransom')
    nc.label('500M+ USERS IN INDIA', 250, 2050, 64, face='typewriter_bold', block=MUSTARD, rot=-3)
    nc.label('DEADLINE: DEC 31', 330, 2220, 64, face='typewriter_bold', rot=2)
    nc.stage('labels')
    nc.stamp(1040, 2400, [('SIM BINDING', 54)], rot=-9)
    nc.stage('stamp')
    nc.save(str(out / 'collage.png'), stages_dir=str(out / 'collage'))


def paint_sheet(out):
    bp = Blueprint(W, H, seed=2802)
    bp.border(50, 50, W - 50, H - 50, zones=(4, 8), size=18)
    bp.text("INDIA'S SIM-BINDING RULE", W / 2, 190, 54, 'ms', pen=2.2, spacing=0.2)
    bp.text('MESSAGING APPS, AS ORDERED (SKETCH)', W / 2, 250, 26, 'ms')
    bp.stage('sheet')
    # phone and SIM, big
    bp.box(330, 380, 830, 1260, 'heavy')
    bp.box(370, 450, 790, 1180, 'thin')
    bp.box(910, 640, 1180, 1000, 'heavy')
    bp.box(960, 720, 1080, 840, 'thin')
    bp.text('SIM', 1045, 960, 44, 'ms', pen=2.0)
    bp.dashed([(840, 820), (900, 820)], pen='thick')
    bp.stage('diagram')
    bp.red([(880, 560), (1220, 1080)], width=9)
    bp.red([(1220, 560), (880, 1080)], width=9)
    bp.red_text('SIM OUT = APP STOPS', 720, 1360, 64, anchor='ms')
    bp.stage('rule')
    x = 260
    pts = ((1520, 'NOV 2025', 'RULES ISSUED (+ TELEGRAM, SIGNAL)'),
           (1720, 'NOV 16', 'WHATSAPP: ONLY RISKY USERS, 3-4%'),
           (1920, 'PANEL', 'OFFER REJECTED'),
           (2120, 'DEC 31', 'DEADLINE TO COMPLY'))
    bp.line([(x, 1480), (x, 2160)], 'thick')
    for y, d, t in pts:
        bp.box(x - 18, y - 18, x + 18, y + 18, 'heavy')
        bp.text(d, x + 60, y - 6, 44, 'ls', pen=2.0)
        bp.text(t, x + 60, y + 46, 32, 'ls', pen=1.6)
    bp.stage('timeline')
    bp.cloud([(180, 2280), (1260, 2280), (1260, 2450), (180, 2450)])
    bp.red_text('$2.5B LOST TO FRAUD IN 2025', 720, 2390, 50, anchor='ms')
    bp.stage('fraud')
    bp.fold(xs=(720,), ys=(1280,), wear=0.7)
    bp.stain(1250, 1500, 70, 0.6)
    bp.save(str(out / 'sheet.png'), str(out / 'sheet'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_collage(out)
    paint_sheet(out)


PH = 2560
A = ['collage/%s.png' % n for n in ('00_board', '01_phone', '02_ransom', '03_labels', '04_stamp', '05_final')]
B = ['sheet/%s.png' % n for n in ('00_sheet', '01_diagram', '02_rule', '03_timeline', '04_fraud', '05_final')]

EPISODE = dict(
    chapter='No SIM, no WhatsApp',
    title="Pull Your SIM, Lose WhatsApp? India Set a December 31 Deadline #shorts",
    description=("India's telecoms ministry wants messaging apps 'bound' to the SIM card: WhatsApp must stop working if the SIM "
                 "used to register the account is no longer in the phone, and must periodically log out users on computers. "
                 "Telegram and Signal are covered too. According to Reuters, WhatsApp - which has more than 500 million users in "
                 "India - offered to apply the rule only to high-risk users, 3% to 4% of its Indian user base. A government panel "
                 "chaired by the home ministry rejected that, and WhatsApp has until 31 December to comply. The government points "
                 "to fraud: India lost $2.5 billion to cyberfraud in 2025. Industry bodies and digital-rights activists say the "
                 "rules overreach and will disrupt millions of genuine users. WhatsApp did not respond to Reuters.\n\n"
                 "Proven: the rule, the rejected offer and the 31 December deadline.\n"
                 "Debated: whether SIM binding stops fraud, or mostly locks out real users.\n\n"
                 "Sources: Reuters (via The Star, Khaleej Times, TimesLive), Digit, 91mobiles, India's Department of Telecommunications.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 6 Dec 2026.\n"
                 "(Tech: affects you)"),
    tags=['whatsapp', 'sim binding', 'india', 'telegram', 'signal', 'meta', 'department of telecommunications',
          'cyber fraud', 'privacy', 'tech news', 'news'],
    voice='bm_george',
    punch=0.08,
    lines=["Pull out your SIM, and WhatsApp dies.",
           "That's what India is demanding, for an app with over five hundred million users there. The deadline: December thirty-first.",
           "WhatsApp reportedly offered to apply it only to risky accounts, three to four percent of users. A government panel said no.",
           "The reason: scams. India lost two and a half billion dollars to online fraud last year.",
           "Proven: the rule and the deadline. Debated: whether locking apps to SIM cards stops fraud, or just locks out real users."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    plates=[dict(stages=A, show=[(0, 1), ('L0.end', 2), ('L1:five', 3), ('L1:deadline', 4)]),
            dict(stages=B, show=[(0, 2), ('L2', 3), ('L3', 4)])],
    camera=[(0, 720, 1250, 1700), ('L0.end', 720, 1150, 2000),
            ('L1+0.1', 720, 900, 1800), ('L1:five', 720, 1400, 2200), ('L1:deadline', 720, 1650, 1900),
            ('L1.end', 720, 1700, 2000),
            ('L2-0.1', 720, PH + 1610, 1900), ('L2:panel', 720, PH + 1660, 1800), ('L2.end', 720, PH + 1660, 1800),
            ('L3-0.1', 720, PH + 1600, 1920), ('L3:two', 720, PH + 1800, 1500), ('L3:online', 720, PH + 1800, 1500), ('L3:last', 720, PH + 900, 1700),
            ('L3.end', 720, PH + 950, 1800),
            ('L4-0.1', 720, PH + 1280, 2560), ('L4:debated', 720, PH + 1280, 2560), ('END', 720, PH + 1280, 2560)],
    cards=[dict(at=0, until='L1-0.1', text='BREAKING', font='AlfaSlabOne-400', size=78, paper=(178, 30, 24), ink=(250, 246, 238),
                tape=False, x=540, y=95, rot=0),
           dict(at=0, until='L1-0.1', text='NO SIM, NO WHATSAPP', font='AlfaSlabOne-400', size=76, paper=(252, 250, 246), x=540, y=300, rot=-2)],
    stamps=[dict(at='L4:proven', text='PROVEN', size=90, color=(30, 70, 52), x=440, y=470, rot=-6),
            dict(at='L4:debated', text='DEBATED', size=90, color=(160, 32, 24), x=440, y=780, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
