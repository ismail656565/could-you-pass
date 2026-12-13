"""HUMAN LIMIT #022 — MORBID YOU: tiny mites live in your face and come out at night (X-ray look on navy, numpy + Pillow).
World = four plates: plate 0 = glowing skin cross-section with a hair follicle and a mite inside, then night: moon,
mites out on the skin surface; plate 1 = one big clean 8-legged mite with its legs lit up; plate 2 = stylised closed
eyelid with lashes, tiny mites at the lash roots; plate 3 = follicle with oil gland and a feeding mite, then a crowd
of glowing head-and-shoulder outlines (almost every person).
Facts: University of Reading news 'Secret lives of skin mites in our faces' and Bangor University news 'The secret
lives of mites in the skin of our faces' (2022 genome study, Molecular Biology and Evolution: Demodex folliculorum
~0.3 mm long, live in hair follicles on the face and nipples incl. eyelashes, eat the sebum released by cells in the
pores, become active at night and move between follicles to mate, using melatonin from human skin at dusk, carried by
almost every human); DermNet NZ 'Demodex' (0.3–0.4 mm, eight legs, face and eyelashes, move mostly at night as
bright light makes them retreat into the follicle, normal finding in adults, cause no problems when kept in check).
No gore, no skincare or medical advice."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
BG, CYAN, PINK, GOLD, MOON = (8, 14, 36), (90, 210, 255), (255, 110, 160), (255, 214, 110), (200, 220, 255)


def base(seed):
    rng = np.random.default_rng(seed)
    y = np.linspace(-1, 1, H)[:, None, None]; x = np.linspace(-1, 1, W)[None, :, None]
    a = np.array(BG, np.float32)[None, None] * (1.25 - 0.35 * np.hypot(x, y)) + rng.normal(0, 3, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGB')


def neon(im, fn, col, w=12, blur=22):
    g = Image.new('RGB', im.size, (0, 0, 0)); fn(ImageDraw.Draw(g), col, w * 3)
    g = g.filter(ImageFilter.GaussianBlur(blur))
    out = Image.fromarray(np.clip(np.asarray(im, np.int16) + np.asarray(g, np.int16) * 0.8, 0, 255).astype(np.uint8))
    fn(ImageDraw.Draw(out), tuple(min(255, c + 90) for c in col), w)
    return out


def mite_pts(cx, cy, s, ang):
    """clean stylised Demodex: small head, leg region, long tapering striped tail. u=0 head .. 1 tail"""
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    T = lambda u, v: (cx + s * ((u - 0.5) * ca - v * sa), cy + s * ((u - 0.5) * sa + v * ca))
    def wid(u):
        if u < 0.08: return 0.035 + 0.25 * u
        if u < 0.36: return 0.075 + 0.02 * math.sin((u - 0.08) / 0.28 * math.pi)
        return 0.075 * (1 - (u - 0.36) / 0.64) ** 0.7 + 0.012
    us = np.linspace(0, 1, 60)
    outline = [T(u, -wid(u)) for u in us] + [T(u, wid(u)) for u in us[::-1]]
    legs = []
    for u in (0.13, 0.19, 0.25, 0.31):
        for sg in (-1, 1):
            legs.append([T(u, sg * 0.08), T(u - 0.03, sg * 0.14)])
    stripes = [[T(u, -wid(u) * 0.85), T(u, wid(u) * 0.85)] for u in np.arange(0.42, 0.95, 0.045)]
    return outline, legs, stripes, T


def mite(im, cx, cy, s, ang, col=GOLD, glow=1.0):
    outline, legs, stripes, T = mite_pts(cx, cy, s, ang)
    w = max(3, int(s * 0.012))
    im = neon(im, lambda d, c, ww: [d.line(l, fill=c, width=max(ww, int(s * 0.022))) for l in legs], col, w, max(6, int(s * 0.015)))
    im = neon(im, lambda d, c, ww: d.polygon(outline, fill=(135, 110, 70), outline=c, width=ww), col, w, max(8, int(s * 0.025 * glow)))
    im = neon(im, lambda d, c, ww: [d.line(l, fill=c, width=max(2, ww // 2)) for l in stripes], col, max(2, w // 2), 6)
    return im


def skin(im, top=620):
    def surf(d, c, w): d.line([(x, top + 18 * math.sin(x / 110)) for x in range(0, W + 20, 20)], fill=c, width=w)
    im = neon(im, surf, PINK, 12, 26)
    def layer(d, c, w): d.line([(x, top + 260 + 25 * math.sin(x / 140 + 1)) for x in range(0, W + 20, 20)], fill=c, width=w)
    return neon(im, layer, (150, 70, 140), 6, 14)


def follicle(im, x0=550, x1=890, top=620, bot=2150):
    def tube(d, c, w):
        d.line([(x0, top + 10), (x0 + 20, bot - 150)], fill=c, width=w)
        d.line([(x1, top + 10), (x1 - 20, bot - 150)], fill=c, width=w)
        d.arc((x0 - 30, bot - 330, x1 + 30, bot + 20), 0, 180, fill=c, width=w)
    im = neon(im, tube, CYAN, 9, 20)
    return neon(im, lambda d, c, w: d.line([(x0 + 60, bot - 60), (x0 + 55, top), (x0 + 30, 120)], fill=c, width=w, joint='curve'),
                (230, 190, 120), 14, 16)   # hair shaft


def follicle_plate(stage):
    im = base(220)
    im = skin(im); im = follicle(im)
    if stage == 0:
        im = mite(im, 760, 1400, 900, 90)
    else:
        def moon(d, c, w): d.ellipse((1060, 130, 1300, 370), fill=c)
        im = neon(im, moon, MOON, 4, 40)
        im = Image.fromarray(np.asarray(im).copy()); ImageDraw.Draw(im).ellipse((1120, 110, 1340, 330), fill=(9, 15, 38))
        im = mite(im, 1000, 545, 470, 192)
        im = mite(im, 730, 640, 470, -84)
    return im


def big_mite_plate(stage):
    im = base(221)
    im = mite(im, 720, 1250, 1750, -68, GOLD if not stage else (255, 190, 90))
    if stage:
        _, legs, _, _ = mite_pts(720, 1250, 1750, -68)
        im = neon(im, lambda d, c, w: [d.ellipse((l[1][0] - 26, l[1][1] - 26, l[1][0] + 26, l[1][1] + 26), fill=c) for l in legs],
                  CYAN, 4, 26)
    return im


def eye_plate(stage):
    im = base(222)
    lid = [(x, 1150 + 260 * math.sin((x - 180) / 1080 * math.pi)) for x in range(180, 1261, 20)]
    im = neon(im, lambda d, c, w: d.line(lid, fill=c, width=w, joint='curve'), PINK, 14, 30)
    im = neon(im, lambda d, c, w: d.arc((260, 520, 1180, 1000), 200, 340, fill=c, width=w), (150, 70, 140), 10, 20)  # brow
    roots = lid[4:-4:3]
    def lashes(d, c, w):
        for i, (x, y) in enumerate(roots):
            dx = (x - 720) / 540
            d.line([(x, y), (x + 60 * dx + 10, y + 110), (x + 140 * dx + 30, y + 190)], fill=c, width=w, joint='curve')
    im = neon(im, lashes, (230, 190, 120), 9, 14)
    if stage:
        for x, y in roots[1::2]:
            im = mite(im, x, y + 20, 120, 80)
    return im


def oil_plate(stage):
    im = base(223)
    if stage == 0:
        im = skin(im); im = follicle(im)
        def gland(d, c, w):
            for (x, y, r) in [(1050, 1050, 120), (1180, 1180, 90), (1020, 1250, 95), (1150, 960, 70)]:
                d.ellipse((x - r, y - r, x + r, y + r), fill=(90, 70, 20), outline=c, width=w)
            d.line([(890, 1000), (980, 1060)], fill=c, width=w)
        im = neon(im, gland, GOLD, 9, 24)
        im = mite(im, 760, 1250, 760, 80, (255, 200, 140))
    else:
        def heads(d, c, w):
            for r in range(3):
                for k in range(3):
                    x, y = 280 + k * 440, 620 + r * 640
                    d.ellipse((x - 105, y - 140, x + 105, y + 110), outline=c, width=w)
                    d.arc((x - 200, y + 140, x + 200, y + 520), 180, 360, fill=c, width=w)
        im = neon(im, heads, CYAN, 9, 20)
        def dots(d, c, w):
            for r in range(3):
                for k in range(3):
                    x, y = 280 + k * 440, 620 + r * 640
                    d.ellipse((x + 20, y - 10, x + 50, y + 20), fill=c)
        im = neon(im, dots, GOLD, 4, 18)
    return im


def paint(work):
    out = Path(work)
    for name, fn, n in (('follicle', follicle_plate, 2), ('mite', big_mite_plate, 2), ('eye', eye_plate, 2), ('oil', oil_plate, 2)):
        (out / name).mkdir(parents=True, exist_ok=True)
        for i in range(n): fn(i).save(out / f'{name}/{i:02d}.png')


P1, P2, P3 = 2560, 5120, 7680
EPISODE = dict(
    chapter='Face Mites',
    title="Tiny Mites Live in Your Face. They Come Out at Night. 🔬 #shorts",
    description=("Demodex mites are tiny eight-legged animals, about 0.3 mm long, that live in the hair follicles of "
                 "human skin – mostly on the face, including the eyelashes. They feed on the oil (sebum) released in "
                 "the pores and stay hidden in the follicle by day. At night they become active and crawl between "
                 "follicles to mate. A 2022 genome study (University of Reading and Bangor University, published in "
                 "Molecular Biology and Evolution) found they are carried by almost every human, and that they even "
                 "use the melatonin our skin releases at dusk. For most people they cause no problems at all.\n"
                 "Sources: University of Reading / Bangor University, 'The secret lives of mites in the skin of our "
                 "faces' (2022, Molecular Biology and Evolution); DermNet NZ 'Demodex'.\n"
                 "Science story, not a challenge – and not skincare or medical advice.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['face mites', 'demodex', 'demodex mites', 'mites in your face', 'human body', 'microbiology',
          'weird science', 'biology', 'human limit', 'shorts'],
    voice='af_heart',
    punch=0.08,
    lines=["Right now, tiny animals are living in your face.",
           "At night, they crawl out of your pores to mate.",
           "They are Demodex mites, about a third of a millimeter long, with eight stubby legs.",
           "They live inside your hair follicles, even in your eyelashes.",
           "By day they stay hidden, eating the oil in your pores.",
           "And a genome study in twenty twenty-two found almost every human carries them."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.4, 0.4],
    display=[(2, 'eight', '8'), (5, 'twenty', ''), (5, 'twenty-two', '2022')],
    say={'Demodex': 'demmo dex'},
    plates=[dict(stages=['follicle/00.png', 'follicle/01.png'], show=[(0, 0), ('L1', 1)]),
            dict(stages=['mite/00.png', 'mite/01.png'], show=[(0, 0), ('L2:eight', 1)]),
            dict(stages=['eye/00.png', 'eye/01.png'], show=[(0, 0), ('L3:even', 1)]),
            dict(stages=['oil/00.png', 'oil/01.png'], show=[(0, 0), ('L5', 1)])],
    camera=[(0, 720, 1300, 2200), ('L0.end', 720, 1350, 1950), ('L1', 720, 1180, 2100), ('L1.end', 720, 1150, 1900),
            ('L2', 720, P1 + 1280, 2350), ('L2.end', 720, P1 + 1280, 2050),
            ('L3', 720, P2 + 1250, 2200), ('L3.end', 720, P2 + 1350, 1700),
            ('L4', 720, P3 + 1300, 2250), ('L4.end', 720, P3 + 1250, 1950),
            ('L5', 720, P3 + 1300, 2350), ('END', 720, P3 + 1300, 2150)],
    cards=[dict(at=-0.4, until='L1-0.1', text="IN YOUR FACE", font='AlfaSlabOne-400', size=110, paper=(255, 214, 40),
                ink=(20, 20, 20), tape=False, x=540, y=170, rot=-3),
           dict(at='L2:third', until='L3', text="0.3 MM", font='AlfaSlabOne-400', size=100,
                paper=(255, 255, 255), ink=(20, 20, 20), tape=False, x=380, y=330, rot=2),
           dict(at='L5:almost', until='END', text="ALMOST EVERYONE", font='AlfaSlabOne-400', size=90,
                paper=(255, 214, 40), ink=(20, 20, 20), tape=False, x=540, y=220, rot=-2)],
    caption=dict(y=0.86),
    stamps=[dict(at='L1:night', until='L2', text='NIGHT', size=100, color=(120, 170, 255), x=300, y=850, rot=-6)],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Esus', 'Dm9'], dict(bright=(0.35, 0.55), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Am9'], dict(bright=(0.4, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
