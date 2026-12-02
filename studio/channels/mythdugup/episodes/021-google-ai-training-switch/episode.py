"""Myth Dug Up #021 (news) — Google backtracks: users can now keep their search history but opt out of it being used
to train Google's generative AI.
Title pattern (a) brand did something unexpected.
Plates: a cut-and-paste collage with a halftone search bar + magnifier and a big on/off switch (newscollage), and a
drafting-sheet timeline + "after the change" settings sketch (blueprint). Generic objects only, no logos, no people.
Facts (TechCrunch 30 Nov 2026; NewsBytes 1 Dec 2026; The AI Insider 1 Dec 2026; Google blog post):
- Google's Search Services History setting let it use search activity to train its AI models; the only way to
  keep it out of AI training was to turn the history off entirely.
- Google is adding a control so users can keep Search Services History on while opting out of their FUTURE activity
  in Google Search, Maps and Shopping being used to train generative AI models.
- The change followed criticism from the Electronic Frontier Foundation and the Consumer Federation of America, and
  an investigation opened on 26 Aug 2026 by consumer law firm Migliaccio & Rathod LLP.
- Google did not say the opt-out removes activity that was already used.
Facts as of 2 Dec 2026."""
from pathlib import Path
from newscollage import NewsCollage, Photo, RED, INK, MUSTARD
from blueprint import Blueprint

W, H = 1440, 2560


def search_photo():
    p = Photo(860, 1150, seed=211)
    p.poly([(60, 120), (800, 120), (800, 300), (60, 300)], height=10, bevel=14, albedo=0.95, gloss=0.3)          # search bar
    p.text('my searches...', 380, 215, 64, font='didone', tone=0.35)
    p.ring(690, 200, 42, 58, z=14, albedo=0.25, metal=0.4)
    p.rod((728, 238), (760, 272), 10, z=14, albedo=0.25, metal=0.4)
    p.ring(400, 680, 230, 290, z=20, albedo=0.3, metal=0.9, gloss=0.6)                                             # big magnifier
    p.disc(400, 680, 232, z=10, height=3, albedo=0.92, gloss=0.8)
    p.text('AI', 400, 690, 200, font='didone', tone=0.1)
    p.rod((605, 885), (800, 1090), 48, z=30, albedo=0.15, metal=0.3, gloss=0.5)
    p.glare(330, 590, 30, 150, 200, 250, strength=0.35)
    return p


def switch_photo():
    p = Photo(560, 380, seed=212)
    p.poly([(40, 90), (520, 90), (520, 290), (40, 290)], height=10, bevel=90, albedo=0.12, gloss=0.6)
    p.disc(150, 190, 82, z=14, height=12, albedo=0.95, gloss=0.5)
    p.text('OFF', 370, 195, 90, font='didone', tone=0.95)
    return p


def paint_collage(out):
    nc = NewsCollage(W, H, seed=2101)
    nc.board()
    for (w, h, x, y, r, sides) in ((980, 1300, 470, 760, -4, 'rb'), (900, 1200, 1010, 1650, 5, 'lt'), (820, 900, 430, 2160, -2, 'rt')):
        s = nc.newsprint(w, h, columns=3); s.tear(sides); nc.paste(s, x, y, rot=r)
    nc.stage('board')
    nc.disc(720, 1250, 660, RED)
    s = nc.print_photo(search_photo()); s.cutout(14); nc.paste(s, 720, 1230, rot=-3)
    nc.stage('search')
    nc.ransom('YOUR SEARCH', 280, 420, 82, rot=2)
    nc.ransom('= AI FOOD?', 340, 600, 82, rot=-2)
    nc.tape(240, 320, 200, rot=-12); nc.tape(1250, 320, 200, rot=10)
    nc.stage('ransom')
    s = nc.print_photo(switch_photo()); s.cutout(10); nc.paste(s, 1000, 1900, rot=6)
    nc.label('SEARCH  MAPS  SHOPPING', 260, 2320, 54, face='typewriter_bold', rot=3)
    nc.stage('switch')
    nc.label('NEW OPT-OUT', 270, 2460, 56, face='typewriter_bold', block=MUSTARD, rot=-2)
    nc.tape(290, 2450, 160, rot=70)
    nc.stage('optout')
    nc.stamp(1040, 2190, [('U-TURN', 64)], rot=-8)
    nc.stage('stamp')
    nc.save(str(out / 'collage.png'), stages_dir=str(out / 'collage'))


def toggle(bp, x, y, on):
    bp.box(x, y - 45, x + 160, y + 45, 'heavy')
    if on:
        bp.circle(x + 115, y, 32, pen='heavy')
        bp.hatch([[(x + 4, y - 41), (x + 70, y - 41), (x + 70, y + 41), (x + 4, y + 41)]], spacing=8)
    else:
        bp.circle(x + 45, y, 32, pen='heavy')


def paint_sheet(out):
    bp = Blueprint(W, H, seed=2102)
    bp.border(50, 50, W - 50, H - 50, zones=(4, 8), size=18)
    bp.text('HOW GOOGLE CHANGED COURSE', W / 2, 190, 50, 'ms', pen=2.2, spacing=0.2)
    bp.text('SEARCH HISTORY vs. GENERATIVE AI TRAINING', W / 2, 250, 28, 'ms')
    bp.stage('sheet')
    steps = (('BEFORE', 'ONE SWITCH FOR BOTH', 'NO AI = NO HISTORY', 420),
             ('PUSHBACK', 'EFF + CONSUMER FED.', 'LAW FIRM PROBE: AUG 26', 820),
             ('NOV 30', 'GOOGLE BACKS DOWN', 'TWO SEPARATE CHOICES', 1220))
    for i, (tag, a, b, y) in enumerate(steps):
        bp.box(180, y - 120, 1260, y + 140, 'heavy')
        bp.text(tag, 230, y - 50, 44, 'ls', pen=2.2)
        bp.text(a, 230, y + 30, 46, 'ls', pen=2.0)
        bp.text(b, 230, y + 100, 38, 'ls', pen=1.8)
        if i < 2:
            bp.line([(720, y + 140), (720, y + 260)], pen='heavy')
            bp.arrowhead((720, y + 278), (0, 1), size=26)
        bp.stage('step%d' % i)
    bp.view_title(720, 1540, 'AFTER THE CHANGE', size=38)
    bp.text('SEARCH HISTORY', 230, 1715, 50, 'ls', pen=2.0); toggle(bp, 1020, 1700, True)
    bp.text('AI TRAINING', 230, 1885, 50, 'ls', pen=2.0); toggle(bp, 1020, 1870, False)
    bp.red([(990, 1930), (1200, 1810)], width=6)
    bp.stage('after')
    bp.cloud([(200, 2210), (1240, 2210), (1240, 2470), (200, 2470)])
    bp.text('OLD DATA ALREADY USED?', W / 2, 2315, 46, 'ms', pen=2.2)
    bp.red_text('FUTURE ONLY', W / 2, 2420, 64, anchor='ms')
    bp.stage('future')
    bp.fold(xs=(720,), ys=(1280,), wear=0.7)
    bp.stain(1250, 1500, 70, 0.6)
    bp.save(str(out / 'sheet.png'), str(out / 'sheet'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_collage(out)
    paint_sheet(out)


PH = 2560
A = ['collage/%s.png' % n for n in ('00_board', '01_search', '02_ransom', '03_switch', '04_optout', '05_stamp', '06_final')]
B = ['sheet/%s.png' % n for n in ('00_sheet', '01_step0', '02_step1', '03_step2', '04_after', '05_future', '06_final')]

EPISODE = dict(
    chapter='Google\'s AI training U-turn',
    title="Your Google Searches Could Train Its AI. Now You Can Say No #shorts",
    description=("Google is backtracking on a controversial setting. Until now, activity saved in Search Services History "
                 "could be used to train Google's AI models, and the only way out was to switch your history off. Google "
                 "says it will add a separate control: keep your history, but opt out of future activity in Google Search, "
                 "Maps and Shopping being used to train its generative AI. The U-turn followed criticism from the "
                 "Electronic Frontier Foundation and the Consumer Federation of America, and a law-firm investigation "
                 "opened in August.\n\n"
                 "Proven: Google announced a separate opt-out from AI training.\n"
                 "Debated: what happens to activity that was already used for training.\n\n"
                 "Sources: TechCrunch, NewsBytes, The AI Insider, Google blog.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 2 Dec 2026.\n"
                 "(Title pattern a)"),
    tags=['google', 'google search', 'ai training', 'privacy', 'search history', 'opt out', 'generative ai',
          'eff', 'data privacy', 'tech news', 'news'],
    voice='bm_george',
    punch=0.08,
    lines=["Your searches can train Google's AI.",
           "Until now, the only way to stop it was to switch off your whole search history, across Search, Maps and Shopping.",
           "Then came pushback from two consumer groups, and a law firm probe opened in August. Now Google is backing down.",
           "A new switch lets you keep your history, but stop future activity from training its generative AI.",
           "Proven: Google is adding the opt-out. Debated: what happens to data it already used."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    plates=[dict(stages=A, show=[(0, 1), ('L1', 2), ('L1+1.4', 3), ('L1:search#2', 4), ('L3', 5)]),
            dict(stages=B, show=[(0, 1), ('L1-0.1', 1), ('L2-0.1', 2), ('L2:now', 3), ('L3', 4), ('L4', 5)])],
    camera=[(0, 720, 1180, 1950), ('L0.end', 720, 1200, 2050),
            ('L1+0.1', 720, 1000, 1950), ('L1:switch', 720, 1300, 2000), ('L1:search#2', 720, 1555, 2000),
            ('L1.end', 720, 1555, 2010),
            ('L2-0.1', 720, PH + 960, 1950), ('L2:law', 720, PH + 1000, 1980),
            ('L2:now', 720, PH + 1150, 2020), ('L2.end', 720, PH + 1170, 2050),
            ('L3-0.1', 720, 1400, 2300), ('L3:history', 720, 1555, 2000), ('L3.end', 720, 1555, 2010),
            ('L4', 720, PH + 1560, 2000), ('L4:debated', 720, PH + 1560, 2000), ('END', 720, PH + 1555, 2010)],
    cards=[dict(at=0, until='L1-0.1', text='BREAKING', font='AlfaSlabOne-400', size=78, paper=(178, 30, 24), ink=(250, 246, 238),
                tape=False, x=540, y=95, rot=0),
           dict(at=0, until='L1-0.1', text='YOUR SEARCHES?', font='AlfaSlabOne-400', size=80, paper=(252, 250, 246), x=540, y=300, rot=-2)],
    stamps=[dict(at='L4:proven', text='PROVEN', size=100, color=(30, 70, 52), x=540, y=560, rot=-6),
            dict(at='L4:debated', text='DEBATED', size=100, color=(160, 32, 24), x=560, y=820, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
