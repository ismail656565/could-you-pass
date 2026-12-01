"""Myth Dug Up #018 (news) — Cyber Monday heads for a record, and AI shopping assistants change how people spend.
Update #1 to #016 (Black Friday record). Title pattern (a)-style twist with a number.
Plates: a cut-and-paste collage with a halftone phone showing a chat bubble and a shopping bag, ransom letters
(newscollage), and a drafting-sheet chart: Adobe's 5 p.m. tally vs the projected record, plus the Salesforce AI figures
(blueprint). No logos, no likeness, no private individuals.
Facts (AP, Anne D'Innocenzio / Wyatte Grantham-Philips, 30 Nov 2026, citing Adobe Analytics and Salesforce;
Finimize / mlq.ai 30 Nov-1 Dec 2026 citing Adobe):
- Adobe: $8.7 billion spent online in the US on Cyber Monday (30 Nov) as of 5 p.m. EST, up 8.7% year over year.
- Adobe expects the full day at $15.2-15.6 billion, which would be a record (earlier forecast $15.1 billion).
- Adobe raised its Cyber Week (Thanksgiving to Cyber Monday) forecast to $48.2-48.6 billion, +9-10%.
- Salesforce: traffic from links in external AI tools such as ChatGPT more than doubled (Tue-Sun vs 2025); shoppers using
  AI assistants on large retailers' sites spent up to 50% more on average; AI-assisted search visitors spent ~20% more per visit.
- Black Friday online: $13.1 billion (Adobe).
Facts as of 1 Dec 2026 (Cyber Monday final tally not yet published when written)."""
from pathlib import Path
from newscollage import NewsCollage, Photo, RED, INK, MUSTARD
from blueprint import Blueprint

W, H = 1440, 2560


def phone_photo():
    p = Photo(620, 1060, seed=181)
    p.poly([(50, 20), (570, 20), (600, 60), (600, 1000), (570, 1040), (50, 1040), (20, 1000), (20, 60)],
           height=10, bevel=6, albedo=0.12, metal=0.5, gloss=0.7)
    p.poly([(60, 80), (560, 80), (560, 980), (60, 980)], z=10, height=2, bevel=1, albedo=0.9, metal=0.0, gloss=0.8)
    # chat bubbles
    p.poly([(100, 140), (430, 140), (430, 260), (160, 260), (110, 300), (120, 260), (100, 260)], z=12, height=4, bevel=3, albedo=0.55, gloss=0.5)
    p.text('GIFT IDEAS?', 265, 205, 44, font='didone', tone=0.1)
    p.poly([(190, 330), (520, 330), (520, 560), (190, 560)], z=12, height=4, bevel=3, albedo=0.25, gloss=0.5)
    p.text('AI', 355, 470, 150, font='didone', tone=0.92)
    # shopping bag in the chat
    p.poly([(170, 640), (450, 640), (480, 920), (140, 920)], z=12, height=10, bevel=4, albedo=0.7, gloss=0.3)
    p.ring(310, 640, 60, 76, z=20, albedo=0.4, metal=0.3)
    p.text('BUY', 310, 820, 90, font='didone', tone=0.1)
    p.glare(200, 250, 60, 260, 200, 250, strength=0.4)
    return p


def paint_collage(out):
    nc = NewsCollage(W, H, seed=1801)
    nc.board()
    for (w, h, x, y, r, sides) in ((980, 1300, 470, 760, -4, 'rb'), (900, 1200, 1010, 1650, 5, 'lt'), (820, 900, 430, 2160, -2, 'rt')):
        s = nc.newsprint(w, h, columns=3); s.tear(sides); nc.paste(s, x, y, rot=r)
    nc.stage('board')
    nc.disc(720, 1250, 640, RED)
    s = nc.print_photo(phone_photo()); s.cutout(14); nc.paste(s, 720, 1260, rot=-4)
    nc.stage('phone')
    nc.ransom('$8.7B', 330, 420, 130, rot=2)
    nc.ransom('BY 5 PM', 240, 640, 110, rot=-2)
    nc.tape(240, 320, 200, rot=-12); nc.tape(1250, 300, 200, rot=10)
    nc.stage('ransom')
    nc.label('CYBER MONDAY. ONLINE.', 110, 2000, 60, face='typewriter_bold', rot=3)
    nc.stage('label')
    nc.label('AI TRAFFIC x2', 110, 2280, 72, face='typewriter_bold', block=MUSTARD, rot=-2)
    nc.tape(130, 2270, 160, rot=70)
    nc.stage('ai')
    nc.stamp(1110, 2330, [('UP TO', 56), ('+50%', 110), ('SPEND', 56)], rot=-10)
    nc.stage('stamp')
    nc.save(str(out / 'collage.png'), stages_dir=str(out / 'collage'))


def paint_sheet(out):
    bp = Blueprint(W, H, seed=1802)
    bp.border(50, 50, W - 50, H - 50, zones=(4, 8), size=18)
    bp.text('US CYBER MONDAY · ONLINE', W / 2, 190, 50, 'ms', pen=2.2, spacing=0.2)
    bp.text('ADOBE ANALYTICS · BILLION USD · 30 NOV', W / 2, 250, 28, 'ms')
    bp.stage('sheet')
    base, scale = 1150, 45.0
    bp.line([(250, base), (1190, base)], pen='heavy')
    bars = (('BLACK FRI', 13.1, 290), ('BY 5 PM', 8.7, 610), ('EXPECTED', 15.6, 930))
    for i, (lab, v, x) in enumerate(bars):
        top = base - v * scale
        if lab == 'EXPECTED':
            bp.dashed([(x, base), (x, top), (x + 220, top), (x + 220, base)], pen='heavy', dash=(22, 12))
            bp.text('15.2-15.6', x + 110, top - 24, 50, 'ms', pen=2.2)
        else:
            bp.box(x, top, x + 220, base, 'heavy')
            bp.hatch([[(x, top), (x + 220, top), (x + 220, base), (x, base)]], angle=45, spacing=10, pen='thin')
            bp.text('%.1f' % v, x + 110, top - 24, 54, 'ms', pen=2.2)
        bp.text(lab, x + 110, base + 60, 36, 'ms', pen=2.0)
        if i == 1:
            bp.stage('bars')
    bp.red_text('RECORD?', 1030, 760, 52, rot=-4, anchor='ms')
    bp.stage('record')
    bp.view_title(720, 1240, 'SALESFORCE: AI SHOPPING', size=34)
    bp.cloud([(170, 1330), (1270, 1330), (1270, 1620), (170, 1620)])
    bp.text('AI-TOOL TRAFFIC', W / 2, 1440, 50, 'ms', pen=2.2)
    bp.red_text('MORE THAN x2', W / 2, 1560, 80, anchor='ms')
    bp.stage('traffic')
    bp.cloud([(170, 1720), (1270, 1720), (1270, 2010), (170, 2010)])
    bp.text('AI-ASSISTANT SHOPPERS SPENT', W / 2, 1830, 46, 'ms', pen=2.2)
    bp.red_text('UP TO +50%', W / 2, 1950, 80, anchor='ms')
    bp.stage('spend')
    bp.text('CYBER WEEK FORECAST: 48.2-48.6 BN', W / 2, 2200, 40, 'ms', pen=2.0)
    bp.fold(xs=(720,), ys=(1280,), wear=0.7)
    bp.stain(1220, 2420, 70, 0.6)
    bp.save(str(out / 'sheet.png'), str(out / 'sheet'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_collage(out)
    paint_sheet(out)


PH = 2560
A = ['collage/%s.png' % n for n in ('00_board', '01_phone', '02_ransom', '03_label', '04_ai', '05_stamp', '06_final')]
B = ['sheet/%s.png' % n for n in ('00_sheet', '01_bars', '02_record', '03_traffic', '04_spend', '05_final')]

EPISODE = dict(
    chapter='Cyber Monday and AI shoppers',
    title="Record Cyber Monday. AI Shoppers Spent Up to 50% More #shorts",
    description=("Update #1 to our Black Friday short. By 5 p.m. on Cyber Monday, Americans had already spent $8.7 billion "
                 "online, up 8.7%, according to Adobe Analytics - and Adobe expected the full day to reach $15.2-15.6 billion, "
                 "a record. Adobe raised its Cyber Week forecast to $48.2-48.6 billion. The twist comes from Salesforce: "
                 "traffic from AI tools such as ChatGPT to shopping sites more than doubled versus last year, and shoppers "
                 "who used AI assistants on large retailers' sites spent up to 50% more on average.\n\n"
                 "Proven: record-level online holiday spending, per Adobe Analytics.\n"
                 "Debated: whether AI shopping assistants save people money or push them to spend more.\n\n"
                 "Sources: AP, Adobe Analytics, Salesforce.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 1 Dec 2026.\n"
                 "(Title pattern a)"),
    tags=['cyber monday', 'cyber monday 2026', 'online shopping', 'adobe analytics', 'salesforce', 'chatgpt',
          'ai shopping', 'ai assistant', 'black friday', 'holiday shopping', 'news'],
    voice='bm_george',
    punch=0.08,
    lines=["Your next deal may come from a chatbot.",
           "By evening on Cyber Monday, Adobe had counted almost nine billion dollars spent online, on track for a record of over fifteen billion.",
           "But here's the twist. Salesforce says shopping traffic from AI tools like ChatGPT more than doubled from last year.",
           "And shoppers who used AI helpers on big store websites spent up to fifty percent more.",
           "Proven: record online spending. Debated: do AI helpers save us money, or make us spend more?"],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    display=[(1, 'nine', '$9'), (1, 'billion', 'BILLION'), (1, 'dollars', ''),
             (1, 'fifteen', '$15'), (3, 'fifty', '50%'), (3, 'percent', '')],
    plates=[dict(stages=A, show=[(0, 1), ('L1', 2), ('L1:track', 3), ('L2:salesforce', 4), ('L3', 5)]),
            dict(stages=B, show=[(0, 1), ('L1:record', 2), ('L2', 3), ('L3', 4), ('L4', 5)])],
    camera=[(0, 720, 1250, 1900), ('L0.end', 720, 1250, 2000),
            ('L1+0.1', 720, PH + 860, 1700), ('L1:record', 720, PH + 840, 1660), ('L1.end', 720, PH + 860, 1740),
            ('L2-0.1', 720, PH + 1400, 1980), ('L2:salesforce', 720, PH + 1450, 1960), ('L2.end', 720, PH + 1500, 2000),
            ('L3-0.1', 720, PH + 1580, 1960), ('L3.end', 720, PH + 1540, 2040),
            ('L4', 720, 1700, 2450), ('END', 720, 1650, 2500)],
    cards=[dict(at=0, until='L1-0.1', text='BREAKING', font='AlfaSlabOne-400', size=78, paper=(178, 30, 24), ink=(250, 246, 238),
                tape=False, x=540, y=95, rot=0),
           dict(at=0, until='L1-0.1', text='AI DOES SHOPPING', font='AlfaSlabOne-400', size=76, paper=(252, 250, 246), x=540, y=1640, rot=-2),
           dict(at='L2', until='L3-0.1', text='AI TRAFFIC x2', font='AlfaSlabOne-400', size=84, x=540, y=1640, rot=2)],
    stamps=[dict(at='L4:proven', text='PROVEN', size=100, color=(30, 70, 52), x=540, y=560, rot=-6),
            dict(at='L4:debated', text='DEBATED', size=100, color=(160, 32, 24), x=560, y=780, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
