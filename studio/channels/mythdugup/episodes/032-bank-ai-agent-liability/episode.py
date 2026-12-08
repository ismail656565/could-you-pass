"""Myth Dug Up #032 (TECH "affects YOU") — big US banks rewrote their terms so customers who let an AI agent into
their accounts carry the losses; California's consumer protection agency is now reviewing whether that is fair.
Title pattern: tech "affects YOU" (consequence + why).
Plates: a cut-and-paste collage with a halftone generic bank card and a small robot head (newscollage), and a drafting
sheet with the money flow YOU -> AI AGENT -> ACCOUNT, the four banks' clauses and the $500 rule (blueprint).
Generic objects only, no logos, no people.
Facts (Reuters, 7 Dec 2026, via The Star; American Banker; Fox News; National Law Review / Hunton):
- Wells Fargo (Nov 2026) revised its online access agreement: customers who give an AI agent access are "solely
  responsible" for its actions; the bank is not responsible for investigating AI-related losses.
- JPMorgan Chase (Oct 2026): customers must certify they have not shared logins with unapproved AI apps and bear any
  "cost or expense of any kind" from unauthorized AI use.
- Bank of America (Nov 2026): web page says customers who give AI agents their credentials are responsible for the
  resulting activity; the only major bank in the report still allowing AI agents to make credit card purchases.
- Citi updated its online banking terms: customers using AI agents may not be reimbursed if their account is hacked,
  even when the hack does not involve the agent; Citi says it won't investigate whether a transaction came from a
  rogue agent. Citi: the update informs customers of AI risks.
- Regulation E generally caps consumer liability for unauthorized electronic transfers at $500 (per Reuters); whether
  it covers AI agents is a regulatory gray area.
- California's consumer protection agency (Business and Consumer Services Agency, secretary Rohit Chopra, former CFPB
  director) is examining whether the banks unfairly hold customers liable; "Other states are going to look at this too."
- BofA and JPMorgan declined to comment, Wells Fargo did not respond (to Reuters).
Facts as of 8 Dec 2026."""
from pathlib import Path
from newscollage import NewsCollage, Photo, RED, MUSTARD
from blueprint import Blueprint

W, H = 1440, 2560


def card_photo():
    p = Photo(1100, 1000, seed=321)
    # a generic bank card, tilted, with chip and number dots
    p.poly([(120, 300), (900, 180), (980, 650), (200, 770)], z=4, height=10, bevel=18, albedo=0.3, metal=0.5, gloss=0.6)
    p.poly([(240, 400), (370, 380), (390, 490), (260, 510)], z=16, height=3, bevel=3, albedo=0.8, metal=1.0, gloss=0.8)
    for k in range(4):
        x = 260 + k * 160
        p.poly([(x, 610 - k * 24), (x + 110, 594 - k * 24), (x + 114, 624 - k * 24), (x + 4, 640 - k * 24)], z=16,
               height=2, bevel=2, albedo=0.85, metal=0.0)
    # a small robot head reaching in from the top right (the AI agent)
    p.dome(860, 220, 150, 130, z=20, albedo=0.88, gloss=0.4)
    p.disc(810, 210, 26, z=40, height=6, albedo=0.1, metal=0.0, gloss=0.9)
    p.disc(910, 210, 26, z=40, height=6, albedo=0.1, metal=0.0, gloss=0.9)
    p.poly([(850, 60), (870, 60), (870, 100), (850, 100)], z=30, height=6, albedo=0.7, metal=0.8)
    p.disc(860, 50, 22, z=34, height=8, albedo=0.7, metal=0.9, gloss=0.6)
    p.glare(400, 330, 30, 300, 160, 260, strength=0.3)
    return p


def paint_collage(out):
    nc = NewsCollage(W, H, seed=3201)
    nc.board()
    for (w, h, x, y, r, sides) in ((980, 1300, 470, 760, -4, 'rb'), (900, 1200, 1010, 1650, 5, 'lt'), (820, 900, 430, 2160, -2, 'rt')):
        s = nc.newsprint(w, h, columns=3); s.tear(sides); nc.paste(s, x, y, rot=r)
    nc.stage('board')
    nc.disc(720, 1250, 660, RED)
    s = nc.print_photo(card_photo()); s.cutout(14); nc.paste(s, 720, 1250, rot=-3)
    nc.stage('card')
    nc.ransom('AI SPENDS,', 290, 520, 100, rot=3)
    nc.ransom('YOU  PAY', 420, 690, 100, rot=-2)
    nc.tape(260, 330, 200, rot=-12); nc.tape(1190, 350, 200, rot=10)
    nc.stage('ransom')
    nc.label('4 BIG US BANKS', 260, 2050, 68, face='typewriter_bold', block=MUSTARD, rot=-3)
    nc.label('NEW TERMS', 340, 2220, 68, face='typewriter_bold', rot=2)
    nc.stage('labels')
    nc.stamp(1040, 2400, [('YOUR RISK', 60)], rot=-9)
    nc.stage('stamp')
    nc.save(str(out / 'collage.png'), stages_dir=str(out / 'collage'))


def paint_sheet(out):
    bp = Blueprint(W, H, seed=3202)
    bp.border(50, 50, W - 50, H - 50, zones=(4, 8), size=18)
    bp.text('WHO PAYS WHEN', W / 2, 200, 66, 'ms', pen=2.4, spacing=0.2)
    bp.text('THE AI AGENT ERRS?', W / 2, 290, 66, 'ms', pen=2.4, spacing=0.2)
    bp.stage('sheet')
    # flow: YOU -> AI AGENT -> ACCOUNT
    for (y, t) in ((420, 'YOU'), (760, 'AI AGENT'), (1100, 'BANK ACCOUNT')):
        bp.box(400, y, 1000, y + 200, 'heavy')
        bp.text(t, 700, y + 125, 60, 'ms', pen=2.4)
    for y in (620, 960):
        bp.line([(700, y), (700, y + 140)], 'thick')
        bp.arrowhead((700, y + 140), (0, 1), size=26)
    bp.stage('flow')
    bp.red([(1010, 1200), (1120, 1200), (1120, 520), (1010, 520)], width=8)
    bp.red([(1070, 810), (1170, 910)], width=10); bp.red([(1170, 810), (1070, 910)], width=10)
    bp.red_text('NO REFUND?', 720, 1420, 72, anchor='ms')
    bp.stage('refund')
    rows = (('CHASE', 'YOU BEAR "ANY" COST'), ('WELLS FARGO', 'YOU ARE "SOLELY RESPONSIBLE"'),
            ('CITI', 'MAYBE NO REFUND, EVEN IF HACKED'), ('BANK OF AMERICA', 'YOU OWN THE ACTIVITY'))
    y = 1560
    for name, t in rows:
        bp.text(name, 380, y, 46, 'ls', pen=2.4)
        bp.text(t, 380, y + 50, 27, 'ls', pen=1.6)
        bp.line([(370, y + 76), (1080, y + 76)], 'thin')
        y += 120
    bp.stage('banks')
    bp.cloud([(380, 2060), (1060, 2060), (1060, 2250), (380, 2250)])
    bp.red_text('USUAL CAP: $500', 720, 2180, 62, anchor='ms')
    bp.stage('cap')
    bp.fold(xs=(720,), ys=(1280,), wear=0.7)
    bp.stain(1250, 1500, 70, 0.6)
    bp.save(str(out / 'sheet.png'), str(out / 'sheet'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_collage(out)
    paint_sheet(out)


PH = 2560
A = ['collage/%s.png' % n for n in ('00_board', '01_card', '02_ransom', '03_labels', '04_stamp', '05_final')]
B = ['sheet/%s.png' % n for n in ('00_sheet', '01_flow', '02_refund', '03_banks', '04_cap', '05_final')]

EPISODE = dict(
    chapter='AI agents and your bank',
    title="Your Bank Won't Cover Your AI Agent Now. Here's Why. #shorts",
    description=("AI agents that shop and pay for you are coming - and America's biggest banks have rewritten their terms. "
                 "According to Reuters, Wells Fargo now says customers who give an AI agent access are 'solely responsible' "
                 "for what it does. JPMorgan Chase makes customers bear 'any cost or expense of any kind' from unauthorized AI "
                 "use. Bank of America says customers who hand AI agents their login are responsible for the activity. And "
                 "Citi's terms say customers using AI agents may not be reimbursed if their account is hacked - even when the "
                 "hack has nothing to do with the agent. Federal rules (Regulation E) generally cap consumer losses from "
                 "unauthorized transfers at $500, but whether that covers AI agents is unclear. California's consumer "
                 "protection agency is now reviewing whether the banks' clauses are fair; other states may follow. Citi says "
                 "the update informs customers of AI risks; BofA and JPMorgan declined to comment.\n\n"
                 "Proven: the new terms at four big US banks, and California's review.\n"
                 "Debated: whether the clauses are fair - and whether they survive regulators.\n\n"
                 "Sources: Reuters (via The Star), American Banker, Fox News, National Law Review.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 8 Dec 2026.\n"
                 "(Tech: affects you)"),
    tags=['ai agents', 'banks', 'jpmorgan chase', 'wells fargo', 'citi', 'bank of america', 'regulation e',
          'california', 'consumer protection', 'agentic ai', 'personal finance', 'tech news', 'news'],
    voice='bm_george',
    punch=0.08,
    lines=["Let an AI into your bank account? You pay.",
           "Four of America's biggest banks rewrote their terms. If your AI agent loses money, the loss is yours.",
           "Citi's terms reportedly say you may not get refunded even if a hack has nothing to do with the agent.",
           "Normally, federal rules cap your loss at five hundred dollars. Now California is reviewing whether these clauses are fair.",
           "Proven: the new terms. Debated: whether they survive the regulators."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    plates=[dict(stages=A, show=[(0, 2), ('L1', 3), ('L1:if', 4)]),
            dict(stages=B, show=[(0, 1), ('L2', 2), ('L2:hack', 3), ('L3', 4)])],
    camera=[(0, 720, 1150, 1900), ('L0.end', 720, 1150, 2100),
            ('L1+0.1', 720, 1500, 2000), ('L1:if', 720, 1700, 1900), ('L1.end', 720, 1650, 2100),
            ('L2-0.1', 720, PH + 900, 1800), ('L2:refunded', 760, PH + 1150, 1400), ('L2:hack', 720, PH + 1680, 1750),
            ('L2.end', 720, PH + 1680, 1750),
            ('L3-0.1', 720, PH + 1800, 1500), ('L3:five', 720, PH + 1950, 1200), ('L3:california', 720, PH + 1940, 1220),
            ('L3.end', 720, PH + 1940, 1220),
            ('L4-0.1', 720, 1280, 2560), ('L4:debated', 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1-0.1', text='BREAKING', font='AlfaSlabOne-400', size=78, paper=(178, 30, 24), ink=(250, 246, 238),
                tape=False, x=540, y=95, rot=0)],
    stamps=[dict(at='L4:proven', text='PROVEN', size=90, color=(30, 70, 52), x=300, y=230, rot=-5),
            dict(at='L4:debated', text='DEBATED', size=90, color=(160, 32, 24), x=790, y=330, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
