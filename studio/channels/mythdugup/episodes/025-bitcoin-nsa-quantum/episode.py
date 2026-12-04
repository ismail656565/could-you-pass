"""Myth Dug Up #025 (news) — Bitcoin falls more than 10% to a two-year low after the NSA tells US national-security
systems to "immediately accelerate" the move to quantum-proof (post-quantum) encryption, citing AI "discoveries".
Title pattern (b) number contrast.
Plates: a cut-and-paste collage with a halftone generic gold coin marked BTC and a padlock (newscollage), and a
drafting sheet with a falling price line and the two-day timeline (blueprint). Generic objects only, no logos, no people.
Facts (CoinDesk 3 Dec 2026; Euronews 3 Dec 2026; CNBC 3 Dec 2026 "Bitcoin drops 12% as quantum security worries grow";
Cointelegraph; Unchained):
- Wed 2 Dec 2026: the NSA said AI discoveries and quantum concerns posed "a significant threat" to some cryptographic
  systems and told owners/operators/vendors of US national security systems to "immediately accelerate" the move to
  post-quantum cryptography. A joint statement with ONCD and CISA said the advances "do not present an immediate and
  widespread threat" to that cryptography. No details of which systems were published.
- Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle signed a statement backing the guidance.
- Thu 3 Dec 2026: bitcoin fell more than 10% in 24 hours (CNBC: 12%) to its lowest level since August 2024 (two-year
  low); more than $1 billion in leveraged long positions were liquidated (Wintermute, via CoinDesk). Ether fell over 7%.
- Experts (CoinShares, UK NCSC, Coinbase's Yehuda Lindell, cryptographers): no practical attack on bitcoin's
  cryptography has been publicly demonstrated.
Facts as of 4 Dec 2026."""
from pathlib import Path
import math
from newscollage import NewsCollage, Photo, RED, INK, MUSTARD
from blueprint import Blueprint

W, H = 1440, 2560


def coin_photo():
    p = Photo(1000, 1100, seed=251)
    p.disc(470, 470, 400, z=4, height=22, bevel=16, albedo=0.75, metal=0.95, gloss=0.6)          # coin
    p.ring(470, 470, 330, 352, z=26, height=5, albedo=0.6, metal=0.95, gloss=0.5)
    p.text('BTC', 470, 480, 230, font='didone', tone=0.12)
    # padlock, lower right, overlapping the coin
    p.ring(780, 760, 95, 135, z=40, height=24, albedo=0.55, metal=1.0, gloss=0.6)                  # shackle
    p.poly([(630, 790), (930, 790), (930, 1060), (630, 1060)], z=44, height=26, bevel=14, albedo=0.3, metal=0.9, gloss=0.5)
    p.disc(780, 900, 32, z=70, height=4, albedo=0.05)
    p.poly([(768, 900), (792, 900), (788, 990), (772, 990)], z=70, height=4, bevel=1, albedo=0.05)
    p.glare(330, 300, 40, 260, 200, 260, strength=0.4)
    return p


def paint_collage(out):
    nc = NewsCollage(W, H, seed=2501)
    nc.board()
    for (w, h, x, y, r, sides) in ((980, 1300, 470, 760, -4, 'rb'), (900, 1200, 1010, 1650, 5, 'lt'), (820, 900, 430, 2160, -2, 'rt')):
        s = nc.newsprint(w, h, columns=3); s.tear(sides); nc.paste(s, x, y, rot=r)
    nc.stage('board')
    nc.disc(720, 1250, 650, RED)
    s = nc.print_photo(coin_photo()); s.cutout(14); nc.paste(s, 720, 1250, rot=-4)
    nc.stage('coin')
    nc.ransom('-10%', 360, 470, 170, rot=3)
    nc.ransom('IN A DAY', 330, 650, 100, rot=-2)
    nc.tape(260, 340, 200, rot=-12); nc.tape(1230, 360, 200, rot=10)
    nc.stage('ransom')
    nc.label('LOWEST IN 2 YEARS', 220, 2120, 66, face='typewriter_bold', block=MUSTARD, rot=-3)
    nc.label('$1B+ BETS WIPED OUT', 240, 2290, 60, face='typewriter_bold', rot=2)
    nc.stage('labels')
    nc.stamp(860, 1880, [('QUANTUM SCARE', 58)], rot=-9)
    nc.stage('stamp')
    nc.save(str(out / 'collage.png'), stages_dir=str(out / 'collage'))


def paint_sheet(out):
    bp = Blueprint(W, H, seed=2502)
    bp.border(50, 50, W - 50, H - 50, zones=(4, 8), size=18)
    bp.text('BITCOIN VS. THE NSA WARNING', W / 2, 190, 50, 'ms', pen=2.2, spacing=0.2)
    bp.text('PRICE, 2-3 DEC 2026 (SKETCH, NOT TO SCALE)', W / 2, 250, 26, 'ms')
    bp.stage('sheet')
    x0, x1, y0, y1 = 200, 1240, 380, 1200
    bp.line([(x0, y0), (x0, y1), (x1, y1)], pen='heavy')
    pts = [(200, 520), (300, 500), (380, 540), (460, 510), (540, 530), (600, 600), (660, 580), (720, 700),
           (780, 760), (840, 740), (900, 880), (960, 950), (1020, 930), (1080, 1040), (1140, 1080), (1220, 1100)]
    bp.line(pts, pen='heavy')
    bp.dashed([(600, 380), (600, 1200)], pen='thin')
    bp.text('NSA WARNING', 610, 420, 34, 'ls', pen=1.8)
    bp.stage('chart')
    bp.red([(1220, 1100), (1220, 560)], width=7)
    bp.red_text('-10%', 1080, 520, 110, anchor='ms', rot=-3)
    bp.red_text('2-YEAR LOW', 1000, 1170, 52, anchor='ms')
    bp.stage('drop')
    x = 300
    pts = ((1450, 'WED 2 DEC', 'NSA: SWITCH TO QUANTUM-PROOF'), (1650, '', 'ENCRYPTION, IMMEDIATELY'),
           (1850, '8 TECH GIANTS', 'BACK THE WARNING'), (2070, 'THU 3 DEC', 'BITCOIN -10% IN 24 HOURS'))
    bp.line([(x, 1390), (x, 2130)], 'thick')
    for k, (y, d, t) in enumerate(pts):
        if d:
            bp.box(x - 18, y - 18, x + 18, y + 18, 'heavy')
            bp.text(d, x + 60, y - 6, 44, 'ls', pen=2.0)
            bp.text(t, x + 60, y + 46, 34, 'ls', pen=1.6)
        else:
            bp.text(t, x + 60, 1546, 34, 'ls', pen=1.6)
    bp.stage('timeline')
    bp.cloud([(200, 2280), (1240, 2280), (1240, 2450), (200, 2450)])
    bp.red_text('NO ATTACK ON BITCOIN SHOWN', 720, 2390, 50, anchor='ms')
    bp.stage('next')
    bp.fold(xs=(720,), ys=(1280,), wear=0.7)
    bp.stain(1250, 1500, 70, 0.6)
    bp.save(str(out / 'sheet.png'), str(out / 'sheet'))


def paint(work):
    out = Path(work); out.mkdir(parents=True, exist_ok=True)
    paint_collage(out)
    paint_sheet(out)


PH = 2560
A = ['collage/%s.png' % n for n in ('00_board', '01_coin', '02_ransom', '03_labels', '04_stamp', '05_final')]
B = ['sheet/%s.png' % n for n in ('00_sheet', '01_chart', '02_drop', '03_timeline', '04_next', '05_final')]

EPISODE = dict(
    chapter='Bitcoin vs the quantum warning',
    title="Bitcoin Lost 10% in a Day. Nobody Has Actually Broken It #shorts",
    description=("On Wednesday, 2 December, America's NSA said AI 'discoveries' and quantum concerns pose a significant threat "
                 "to some cryptographic systems and told US national-security systems to 'immediately accelerate' the move to "
                 "post-quantum encryption. Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle backed the "
                 "guidance. On Thursday, bitcoin fell more than 10% in 24 hours to its lowest level since August 2024, and more "
                 "than $1 billion in leveraged bets were reportedly liquidated. But the government's joint statement said the "
                 "advances do not present an immediate and widespread threat, no details were published, and experts say no "
                 "practical attack on bitcoin's cryptography has been demonstrated.\n\n"
                 "Proven: the NSA warning and the price crash.\n"
                 "Debated: whether bitcoin's cryptography is actually at risk.\n\n"
                 "Sources: CoinDesk, Euronews, CNBC, Cointelegraph, NSA / CISA statements.\n"
                 "Illustrations painted with code (no photos), narration is synthetic. Facts as of 4 Dec 2026. Not financial advice.\n"
                 "(Title pattern b)"),
    tags=['bitcoin', 'nsa', 'quantum computing', 'post-quantum cryptography', 'encryption', 'crypto crash', 'btc',
          'cybersecurity', 'tech news', 'news'],
    voice='bm_george',
    punch=0.08,
    lines=["Bitcoin just hit a two year low.",
           "On Thursday it fell over ten percent in a single day. Over a billion dollars in bets were reportedly wiped out.",
           "The trigger: America's NSA told security systems to immediately speed up the switch to quantum-proof encryption, citing new AI discoveries.",
           "Apple, Google, Microsoft and OpenAI backed the call. But no one has shown an actual attack on bitcoin.",
           "Proven: the crash and the warning. Debated: whether bitcoin's code is really at risk."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    plates=[dict(stages=A, show=[(0, 1), ('L1', 2), ('L1:over#2', 3), ('L2', 4)]),
            dict(stages=B, show=[(0, 1), ('L2:nsa', 1), ('L2:immediately', 2), ('L3', 3), ('L3:but', 4)])],
    camera=[(0, 720, 1100, 2000), ('L0.end', 720, 1150, 2100),
            ('L1+0.1', 720, 900, 1800), ('L1:single', 720, 1250, 2300), ('L1:over#2', 720, 1600, 2000),
            ('L1.end', 720, 1650, 2100),
            ('L2-0.1', 720, PH + 800, 1700), ('L2:nsa', 720, PH + 800, 1600), ('L2:immediately', 720, PH + 820, 1700),
            ('L2.end', 720, PH + 850, 1800),
            ('L3-0.1', 720, PH + 1600, 1750), ('L3:but', 720, PH + 1700, 1700),
            ('L3.end', 720, PH + 1710, 1700),
            ('L4-0.1', 720, 1250, 2000), ('L4:debated', 720, 1250, 2050), ('END', 720, 1250, 2100)],
    cards=[dict(at=0, until='L1-0.1', text='BREAKING', font='AlfaSlabOne-400', size=78, paper=(178, 30, 24), ink=(250, 246, 238),
                tape=False, x=540, y=95, rot=0),
           dict(at=0, until='L1-0.1', text='-10% IN A DAY', font='AlfaSlabOne-400', size=96, paper=(252, 250, 246), x=540, y=330, rot=-2)],
    stamps=[dict(at='L4:proven', text='PROVEN', size=90, color=(30, 70, 52), x=400, y=700, rot=-6),
            dict(at='L4:debated', text='DEBATED', size=90, color=(160, 32, 24), x=640, y=1020, rot=5)],
    music=dict(sections=[(0, 'L1', ['Dm9', 'Am9'], dict(bright=(0.3, 0.45), pulse=True)),
                         ('L1', 'L2', ['Esus', 'Dm9'], dict(bright=(0.45, 0.6), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Fmaj7', 'Esus'], dict(bright=(0.5, 0.65), gain=(1, 1.1), pulse=True, ticks=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
