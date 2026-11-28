"""HiddenFrontlines #008 — One Soldier, One Decision: the fighter pilot who didn't shoot (painted sky, numpy + Pillow).
Facts (Wikipedia 'Charlie Brown and Franz Stigler incident'; Air & Space Forces Magazine 'Valor: When an Enemy Was a
Friend'; e-WV West Virginia Encyclopedia 'Charles Brown'; American Air Museum '42-3167 Ye Olde Pub'): on 20 December 1943
the B-17 'Ye Olde Pub', flown by 21-year-old 2nd Lt Charles 'Charlie' Brown, was badly damaged over Germany; the tail
gunner was killed and others wounded. Luftwaffe pilot Franz Stigler drew up behind it but did not fire; he flew
alongside, escorted it over the coast past flak, saluted and turned back. The two men found each other in 1990 and
stayed friends until both died in 2008. Generic silhouettes, no insignia, no likeness, no gore."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
SIL = (30, 32, 36)


def blobs(im, rng, n, box, rmin, rmax, colour, blur, alpha=1.0):
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for _ in range(n):
        x = rng.uniform(box[0], box[2]); y = rng.uniform(box[1], box[3]); r = rng.uniform(rmin, rmax)
        d.ellipse((x - r, y - r * 0.6, x + r, y + r * 0.6), fill=colour + (int(255 * alpha),))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(blur)))


def sky(seed=3):
    rng = np.random.default_rng(seed)
    y = np.linspace(0, 1, H)[:, None]
    top, low = np.array([70, 80, 92]), np.array([182, 184, 176])
    a = top + (low - top) * np.clip(y / 0.8, 0, 1)
    im = Image.fromarray(np.repeat(a[:, None, :], W, axis=1).astype(np.uint8)).convert('RGBA')
    blobs(im, rng, 40, (-200, 1700, 1640, 2700), 150, 330, (214, 214, 208), 50, 0.85)   # cloud deck below
    blobs(im, rng, 18, (-200, 200, 1640, 900), 100, 250, (120, 128, 138), 60, 0.5)
    return im, rng


def bomber(d, x, y, s, rng, holes=True):
    """generic four-engine bomber, side view heading right; (x, y) = fuselage centre"""
    P = lambda pts: [(x + px * s, y + py * s) for px, py in pts]
    d.polygon(P([(-560, -40), (420, -70), (520, -20), (540, 30), (420, 60), (-560, 40)]), fill=SIL)      # fuselage
    d.polygon(P([(-560, -40), (-640, -260), (-560, -270), (-430, -50)]), fill=SIL)                    # tail fin
    d.polygon(P([(-560, 10), (-700, 40), (-560, 40)]), fill=SIL)                                       # stabiliser
    d.polygon(P([(-80, 10), (160, 10), (60, 200), (-40, 200)]), fill=(44, 46, 52))                     # far wing
    d.polygon(P([(-120, 0), (180, 0), (40, -260), (-60, -260)]), fill=SIL)                             # near wing up
    for ex, ey in ((60, -140), (100, -40), (40, 150), (80, 80)):
        d.ellipse(P([(ex - 40, ey - 26), (ex + 60, ey + 26)])[0] + P([(ex - 40, ey - 26), (ex + 60, ey + 26)])[1], fill=(20, 22, 26))
    d.polygon(P([(400, -66), (470, -100), (500, -40)]), fill=(70, 80, 96))                             # cockpit glass
    d.polygon(P([(500, -30), (545, -10), (545, 25), (500, 30)]), fill=(70, 80, 96))                    # nose glass
    if holes:
        for _ in range(60):
            hx, hy = rng.uniform(-540, 380), rng.uniform(-40, 40)
            r = rng.uniform(5, 13) * s
            d.ellipse((x + hx * s - r, y + hy * s - r, x + hx * s + r, y + hy * s + r), fill=(200, 200, 196))
        d.polygon(P([(-560, -40), (-500, -40), (-520, 40), (-580, 40), (-620, -20)]), fill=(150, 152, 150))  # torn tail
        d.polygon(P([(-80, -230), (-20, -260), (10, -200), (-40, -170)]), fill=(150, 152, 150))         # wing gash


def fighter(d, x, y, s):
    P = lambda pts: [(x + px * s, y + py * s) for px, py in pts]
    d.polygon(P([(-300, -20), (220, -40), (300, 0), (220, 40), (-300, 20)]), fill=SIL)
    d.polygon(P([(-300, -10), (-360, -130), (-300, -130), (-220, -20)]), fill=SIL)
    d.polygon(P([(-40, 0), (120, 0), (60, 120), (-20, 120)]), fill=SIL)
    d.polygon(P([(40, -40), (120, -80), (170, -40)]), fill=(70, 80, 96))
    d.line(P([(300, -70), (300, 70)]), fill=(80, 84, 90), width=max(2, int(8 * s)))


def smoke(im, rng, x, y):
    blobs(im, rng, 22, (x - 700, y - 60, x, y + 80), 30, 90, (90, 92, 96), 25, 0.55)


def paint(work):
    out = Path(work); (out / 'sky').mkdir(parents=True, exist_ok=True); (out / 'later').mkdir(exist_ok=True)
    im, rng = sky()
    smoke(im, rng, 600, 1160)
    d = ImageDraw.Draw(im)
    bomber(d, 740, 1250, 0.98, rng)
    im2 = im.copy()
    fighter(d, 1060, 760, 0.62)                                   # fighter behind and above: the moment
    im.convert('RGB').save(out / 'sky' / '00_kill.png')
    fighter(ImageDraw.Draw(im2), 980, 1700, 0.75)                 # alongside, wingtip to wingtip
    im2.convert('RGB').save(out / 'sky' / '01_escort.png')

    b, rng2 = sky(9); d = ImageDraw.Draw(b)
    d.polygon([(0, 1500), (520, 1420), (760, 1560), (900, 1500), (900, H), (0, H)], fill=(96, 110, 86))  # coast
    d.rectangle((900, 1400, W, H), fill=(80, 104, 124))
    d.polygon([(900, 1400), (W, 1400), (W, H), (900, H)], fill=(80, 104, 124))
    for k in range(10):
        yy = 1480 + k * 100
        d.line([(940, yy), (W, yy - 20)], fill=(100, 124, 146), width=5)
    bomber(d, 1050, 1150, 0.5, rng2, holes=False); fighter(d, 1060, 1350, 0.3)
    b.convert('RGB').save(out / 'later' / '00_coast.png')
    c, _ = sky(12)
    c = Image.blend(c.convert('RGB'), Image.new('RGB', (W, H), (214, 196, 160)), 0.45).convert('RGBA')
    d = ImageDraw.Draw(c)
    for sx, face in ((520, 1), (920, -1)):                        # two old men shaking hands (silhouettes)
        d.ellipse((sx - 85, 900, sx + 85, 1080), fill=SIL)
        d.polygon([(sx - 150, 1110), (sx + 150, 1110), (sx + 130, 1700), (sx - 130, 1700)], fill=SIL)
        d.rectangle((sx - 110, 1700, sx - 30, 2250), fill=SIL); d.rectangle((sx + 30, 1700, sx + 110, 2250), fill=SIL)
        d.line([(sx + face * 120, 1170), (720, 1400)], fill=SIL, width=70)
    d.ellipse((680, 1360, 760, 1440), fill=SIL)
    c.convert('RGB').save(out / 'later' / '01_friends.png')


A = ['sky/00_kill.png', 'sky/01_escort.png']
B = ['later/00_coast.png', 'later/01_friends.png']
PH = 2560

EPISODE = dict(
    chapter="The Shot He Didn't Take",
    title="The German Ace Who Spared a Dying Enemy Bomber #shorts",
    description=("One Soldier, One Decision. On 20 December 1943 the American B-17 'Ye Olde Pub' was shot to pieces over "
                 "Germany. Its tail gunner was dead and several crewmen were wounded. German fighter pilot Franz Stigler "
                 "pulled up behind it – and didn't fire. He flew alongside, escorted the bomber past the guns on the "
                 "coast, saluted and turned back. Its 21-year-old pilot, Charlie Brown, got the plane home to England. "
                 "In 1990 the two men found each other, and they stayed friends until both died in 2008.\n"
                 "Sources: Air & Space Forces Magazine 'Valor: When an Enemy Was a Friend'; e-WV West Virginia "
                 "Encyclopedia; American Air Museum in Britain.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['franz stigler', 'charlie brown', 'ye olde pub', 'b-17', 'a higher call', 'ww2 stories',
          'military history'],
    voice='am_michael',
    say={'Stigler': 'Stigg-ler'},
    lines=["He had the kill. He didn't fire.",
           "The bomber was full of holes. Its tail gunner was dead. Men inside were wounded.",
           "So the German pilot flew alongside it, and guided it past the guns on the coast.",
           "Then he saluted, and turned for home.",
           "The bomber pilot, Charlie Brown, was twenty-one. The German was Franz Stigler.",
           "In nineteen ninety, the two men found each other, and stayed friends for life."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45, 0.45],
    display=[(4, 'twenty-one.', '21.'), (5, 'nineteen', '1990,'), (5, 'ninety,', '')],
    plates=[dict(stages=A, show=[(0, 0), ('L2', 1)]), dict(stages=B, show=[(0, 0), ('L5', 1)])],
    camera=[(0, 720, 1260, 2500), ('L1', 720, 1270, 2540), ('L2', 720, 1280, 2560), ('L3.end', 720, 1280, 2560),
            ('L4', 720, PH + 1280, 2560), ('L5', 720, PH + 1350, 2200), ('END', 720, PH + 1380, 2100)],
    cards=[dict(at=0, until='L1-0.2', text="HE DIDN'T SHOOT", font='AlfaSlabOne-400', size=86, paper=(250, 248, 240),
                ink=(20, 20, 20), tape=False, x=540, y=1560, rot=0)],
    caption=dict(y=0.9),
    stamps=[dict(at='L3', text='SPARED', size=120, color=(170, 30, 24), x=540, y=360, rot=-7, until='L4')],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.2, 0.35), pulse=True)),
                         ('L2', 'L4', ['Esus', 'Dm9'], dict(bright=(0.35, 0.5), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.45, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
