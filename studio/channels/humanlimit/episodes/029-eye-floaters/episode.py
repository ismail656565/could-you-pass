"""HUMAN LIMIT #029 — CHECK YOURSELF #1: eye floaters. Those squiggles are real: shadows on your retina.
Stages of one plate: bright sky (frame 0, dark translucent squiggles drift as sprites), a bright wall with a gaze ring
the squiggles run away from, then a glowing X-ray cross-section of the eye (strands in the gel; light throwing their
shadows onto the retina; the eye turned, strands swirling; the older, shrunken gel with more strands; flashes).
Facts: National Eye Institute 'Floaters' (strands of the vitreous stick together and cast shadows on the retina; they
seem to dart away when you try to look at them; almost everyone gets them with age; many new ones suddenly / flashes =
get checked right away); Mayo Clinic 'Eye floaters' (clumps of collagen fibres cast tiny shadows on the retina; most
visible against a plain bright background such as a blue sky or white wall; the vitreous liquefies and contracts with
age; contact an eye specialist immediately). Only observing: any bright wall or sky, never the sun."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
BG, CYAN, BLUE, PINK, GREEN, ORANGE, YELL = (8, 16, 38), (90, 210, 255), (90, 130, 255), (255, 110, 190), (120, 255, 150), (255, 170, 80), (255, 236, 170)
CX, CY, RR = 740, 1330, 560                       # eyeball


def base(seed):
    rng = np.random.default_rng(seed)
    y = np.linspace(-1, 1, H)[:, None, None]; x = np.linspace(-1, 1, W)[None, :, None]
    a = np.array(BG, np.float32)[None, None] * (1.25 - 0.35 * np.hypot(x, y)) + rng.normal(0, 3, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGB')


def neon(im, fn, col, w=14, blur=24, k=0.8):
    g = Image.new('RGB', im.size, (0, 0, 0)); fn(ImageDraw.Draw(g), col, w * 3)
    g = g.filter(ImageFilter.GaussianBlur(blur))
    out = Image.fromarray(np.clip(np.asarray(im, np.int16) + np.asarray(g, np.int16) * k, 0, 255).astype(np.uint8))
    fn(ImageDraw.Draw(out), tuple(min(255, c + 90) for c in col), w)
    return out


def curl(seed, n=70, L=1.0):
    """a random curly strand around (0, 0), about 2L wide"""
    rng = np.random.default_rng(seed)
    t = np.linspace(0, 1, n)
    ang = rng.uniform(0, 6.28) + np.cumsum(np.interp(t, np.linspace(0, 1, 7), rng.uniform(-1, 1, 7))) * 0.23
    p = np.cumsum(np.stack([np.cos(ang), np.sin(ang)], 1), 0)
    p -= (p.max(0) + p.min(0)) / 2
    return p / np.abs(p).max() * L


def floater(work, name, seed, size=620, w=30, dots=0):
    """dark translucent squiggle with a soft halo, RGBA sprite"""
    S = size + 160
    m = Image.new('L', (S, S), 0); d = ImageDraw.Draw(m)
    p = [tuple(v) for v in curl(seed, L=size / 2 * 0.92) + S / 2]
    d.line(p, fill=255, width=w, joint='curve')
    for x, y in p[::3]: d.ellipse((x - w * 0.62, y - w * 0.62, x + w * 0.62, y + w * 0.62), fill=255)
    rng = np.random.default_rng(seed + 9)
    for _ in range(dots):
        x, y = rng.uniform(80, S - 80, 2); r = rng.uniform(12, 26); d.ellipse((x - r, y - r, x + r, y + r), fill=230)
    core = np.asarray(m.filter(ImageFilter.GaussianBlur(3)), np.float32) / 255
    inner = np.asarray(m.filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(4)), np.float32) / 255
    a = np.clip(core * 0.86 - inner * 0.30, 0, 1)                                    # paler inside: see-through
    out = np.zeros((S, S, 4), np.uint8); out[..., :3] = (22, 34, 66); out[..., 3] = (a * 255).astype(np.uint8)
    Image.fromarray(out, 'RGBA').save(Path(work) / name)


def sky():
    y = np.linspace(0, 1, H)[:, None]
    a = np.array((70, 160, 240)) + (np.array((206, 238, 255)) - np.array((70, 160, 240))) * y
    im = Image.fromarray(np.repeat(a[:, None, :], W, axis=1).astype(np.uint8)).convert('RGBA')
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for cx, cy, s in ((250, 2150, 1.3), (1200, 2320, 1.5), (1250, 420, 0.8)):
        for dx, dy, r in ((-190, 30, 120), (-60, -30, 165), (110, -10, 140), (230, 40, 100)):
            d.ellipse((cx + (dx - r) * s, cy + (dy - r) * s, cx + (dx + r) * s, cy + (dy + r) * s), fill=(255, 255, 255, 235))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(34)))
    return im.convert('RGB')


def wall():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.hypot(x - 720, y - 1250) / 1500
    a = np.array((255, 244, 206))[None, None] - r[..., None] * np.array((30, 70, 130))
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    for k in range(9):                                                              # quiet tile joints = a plain bright wall
        d.line([(0, 140 + k * 290), (W, 140 + k * 290)], fill=(236, 214, 164), width=6)
        for j in range(4): d.line([(j * 480 + (k % 2) * 240, 140 + k * 290), (j * 480 + (k % 2) * 240, 430 + k * 290)], fill=(236, 214, 164), width=6)
    return im


def ring_png(work):
    S = 420; g = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(g); c = S / 2
    d.ellipse((60, 60, S - 60, S - 60), outline=(230, 40, 50, 255), width=24)
    d.ellipse((c - 30, c - 30, c + 30, c + 30), fill=(230, 40, 50, 255))
    g.save(Path(work) / 'ring.png')


def eye(strands, tilt=0.0, light=False, shrink=False, flash=False):
    """cross-section, looking right (tilt turns the whole ball); strands = [(seed, u, v, size)] in ball units"""
    im = base(290)
    def T(x, y):                                                                    # ball coords -> plate
        c, s = math.cos(tilt), math.sin(tilt)
        return (CX + RR * (x * c - y * s), CY + RR * (x * s + y * c))
    arc = lambda r, a0, a1, n=80: [T(r * math.cos(t), r * math.sin(t)) for t in np.radians(np.linspace(a0, a1, n))]
    # clear gel
    gel = 0.80 if shrink else 0.93
    lay = Image.new('L', im.size, 0)
    ImageDraw.Draw(lay).polygon([(x + (RR * 0.10 if shrink else 0), y) for x, y in arc(gel, 0, 360)], fill=120)
    im = Image.composite(Image.new('RGB', im.size, (36, 96, 150)), im, lay.filter(ImageFilter.GaussianBlur(14)))
    # optic nerve, retina, wall, cornea, lens, iris
    nerve = [T(-0.98, 0.18), T(-1.25, 0.3), T(-1.55, 0.62)]
    im = neon(im, lambda d, c, w: d.line(nerve, fill=c, width=w * 4, joint='curve'), (255, 190, 40), 14, 24)
    im = neon(im, lambda d, c, w: d.line(arc(1, 38, 322), fill=c, width=w, joint='curve'), CYAN, 20, 30)
    im = neon(im, lambda d, c, w: d.line(arc(0.93, 105, 255), fill=c, width=w * 2, joint='curve'), PINK, 16, 34)
    cor = [T(0.78 + 0.42 * math.cos(t), 0.62 * math.sin(t)) for t in np.radians(np.linspace(-88, 88, 50))]
    im = neon(im, lambda d, c, w: d.line(cor, fill=c, width=w, joint='curve'), CYAN, 16, 26)
    lens = [T(0.72 + 0.13 * math.cos(t), 0.36 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 60)]
    l2 = Image.new('L', im.size, 0); ImageDraw.Draw(l2).polygon(lens, fill=150)
    im = Image.composite(Image.new('RGB', im.size, (120, 190, 255)), im, l2.filter(ImageFilter.GaussianBlur(6)))
    im = neon(im, lambda d, c, w: d.line(lens + [lens[0]], fill=c, width=w, joint='curve'), BLUE, 12, 20)
    im = neon(im, lambda d, c, w: [d.line([T(0.86, s * 0.60), T(0.88, s * 0.24)], fill=c, width=w * 2) for s in (-1, 1)], GREEN, 12, 20)
    if light:                                                                       # sunlight-like beam through the pupil
        b = Image.new('RGBA', im.size, (0, 0, 0, 0))
        ImageDraw.Draw(b).polygon([(W + 40, CY - 260), (W + 40, CY + 260), T(0.72, 0.20), T(-0.86, 0.36), T(-0.90, 0.0), T(-0.86, -0.36), T(0.72, -0.20)], fill=(255, 240, 170, 105))
        im = Image.alpha_composite(im.convert('RGBA'), b.filter(ImageFilter.GaussianBlur(10))).convert('RGB')
        im = neon(im, lambda d, c, w: [d.line([(W + 20, CY + k * 110), T(0.74, k * 0.09), T(-0.90, k * 0.17)], fill=c, width=w, joint='curve') for k in (-2, -1, 1, 2)], YELL, 6, 16)
    for seed, u, v, s in strands if light else []:                                  # shadows first: dark band + dark patch on the retina
        b = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(b)
        r = lambda q: T(-0.93 * math.cos(math.radians(q)), 0.93 * math.sin(math.radians(q)))
        q = v * 72
        d.polygon([T(u - s * 0.6, v - s * 0.55), T(u - s * 0.6, v + s * 0.55), r(q + 9), r(q - 9)], fill=(6, 10, 30, 190))
        im = Image.alpha_composite(im.convert('RGBA'), b.filter(ImageFilter.GaussianBlur(5))).convert('RGB')
        d = ImageDraw.Draw(im); d.line([r(q + k) for k in np.linspace(-9, 9, 12)], fill=(4, 6, 18), width=64, joint='curve')
    for seed, u, v, s in strands:                                                   # the strands floating in the gel
        p = [T(u + a * s, v + b * s) for a, b in curl(seed)]
        im = neon(im, lambda d, c, w, p=p: d.line(p, fill=c, width=w, joint='curve'), ORANGE, 15, 20, 1.0)
    if flash:
        for a in (130, 158, 185, 212, 238):
            q = [T(0.86 * math.cos(math.radians(a)), 0.86 * math.sin(math.radians(a))), T(0.70 * math.cos(math.radians(a + 6)), 0.70 * math.sin(math.radians(a + 6))),
                 T(0.66 * math.cos(math.radians(a - 5)), 0.66 * math.sin(math.radians(a - 5))), T(0.42 * math.cos(math.radians(a + 2)), 0.42 * math.sin(math.radians(a + 2)))]
            im = neon(im, lambda d, c, w, q=q: d.line(q, fill=c, width=w), (255, 250, 200), 18, 40, 1.4)
    return im


FEW = [(3, 0.12, -0.28, 0.24), (5, -0.12, 0.30, 0.26), (8, 0.28, 0.16, 0.13)]
SWIRL = [(3, -0.05, -0.42, 0.24), (5, 0.16, 0.12, 0.26), (8, -0.30, 0.22, 0.13)]
MANY = FEW + [(11, -0.32, -0.12, 0.2), (12, 0.02, 0.02, 0.17), (14, -0.30, -0.42, 0.15), (17, 0.28, -0.02, 0.12), (19, -0.40, 0.42, 0.14)]


def paint(work):
    out = Path(work)
    sky().save(out / 'sky.png'); wall().save(out / 'wall.png')
    eye(FEW).save(out / 'gel.png'); eye(FEW, light=True).save(out / 'shadow.png')
    eye(SWIRL, tilt=-0.5).save(out / 'turn.png'); eye(MANY, shrink=True).save(out / 'old.png')
    eye(MANY, shrink=True, flash=True).save(out / 'flash.png')
    floater(out, 'f1.png', 3); floater(out, 'f2.png', 5, 520, 26, 5); floater(out, 'f3.png', 12, 400, 24, 7); floater(out, 'f4.png', 8, 460, 28)
    ring_png(out)


YEL = dict(font='AlfaSlabOne-400', paper=(255, 214, 40), ink=(20, 20, 20), tape=False)
EPISODE = dict(
    chapter='The Squiggles in Your Eye',
    title="Those Squiggles in Your Eye Are Real. You're Seeing Shadows. #shorts",
    description=("Look at a plain bright wall or a blue sky (never at the sun) and you may see tiny squiggles drifting "
                 "by. They are called floaters. Your eye is filled with a clear gel, the vitreous. Tiny strands in it "
                 "clump together and cast shadows on your retina – and those shadows are what you see. They drift when "
                 "your eye moves, so they seem to dart away when you try to look at them. With age the gel shrinks and "
                 "becomes more liquid, and almost everyone gets floaters as they get older.\n"
                 "Important: if many new floaters appear suddenly, if you see flashes of light or a dark curtain, get "
                 "your eyes checked straight away – it can be a sign of a retinal tear or detachment.\n"
                 "Sources: National Eye Institute (NIH), 'Floaters'; Mayo Clinic, 'Eye floaters'.\n"
                 "Science story, not a challenge, not medical advice.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['eye floaters', 'floaters', 'squiggles in eye', 'human eye', 'retina', 'vitreous', 'human body',
          'body facts', 'science', 'shorts'],
    voice='af_heart',
    punch=0.08,
    lines=["Look at something bright. See tiny squiggles floating?",
           "They run away when you look at them.",
           "They're real. Tiny strands, inside the clear gel of your eye.",
           "Light throws their shadows onto your retina. You're seeing the shadows.",
           "When your eye moves, they drift along. So you never catch one.",
           "With age the gel shrinks, so almost everyone gets them.",
           "Suddenly many new ones, or flashes? Get your eyes checked straight away."],
    gaps=[0.15, 0.35, 0.4, 0.35, 0.4, 0.4, 0.45],
    tail=0.9,
    plates=[dict(stages=['sky.png', 'wall.png', 'gel.png', 'shadow.png', 'turn.png', 'old.png', 'flash.png'],
                 show=[(0, 0), ('L1', 1), ('L2', 2), ('L3', 3), ('L4', 4), ('L5', 5), ('L6:flashes', 6)])],
    camera=[(0, 720, 1280, 2400), ('L0.end', 720, 1280, 2200),
            ('L1', 720, 1280, 2300), ('L1.end', 720, 1280, 2300),
            ('L2', 740, 1330, 2450), ('L2.end', 740, 1330, 1900),
            ('L3', 740, 1330, 2400), ('L3@0.55', 700, 1330, 2300), ('L3.end', 500, 1330, 1500),
            ('L4', 740, 1330, 2400), ('L4.end', 740, 1300, 2100),
            ('L5', 740, 1330, 2300), ('L5.end', 740, 1330, 1950),
            ('L6', 740, 1330, 2400), ('END', 700, 1330, 2200)],
    sprites=[dict(img='f1.png', path=[(0, 400, 900, 0, 1.15), ('L0@0.5', 470, 960, 14, 1.15), ('L1', 430, 1080, 30, 1.15)]),
             dict(img='f2.png', path=[(0, 800, 720, 0, 0.95), ('L0@0.6', 730, 640, -16, 0.95), ('L1', 800, 760, -30, 0.95)]),
             dict(img='f3.png', path=[(0, 760, 1290, 0, 0.95), ('L0@0.5', 680, 1330, 20, 0.95), ('L1', 740, 1420, 40, 0.95)]),
             # the gaze ring hunts, the squiggles run
             dict(img='ring.png', path=[('L1', 540, 960, 0, 0.9), ('L1+0.25', 540, 960, 0, 0.9), ('L1+0.6', 330, 720, 0, 0.9), ('L1+1.0', 330, 720, 0, 0.9),
                                        ('L1+1.35', 740, 1130, 0, 0.9), ('L1.end', 740, 1130, 0, 0.9), ('L2-0.05', 740, 1130, 0, 0.9)]),
             dict(img='f4.png', path=[('L1', 340, 720, 0, 1.15), ('L1+0.35', 340, 720, 0, 1.15), ('L1+0.75', 760, 560, 50, 1.15), ('L1+1.1', 770, 540, 55, 1.15),
                                      ('L2-0.05', 700, 470, 80, 1.15)]),
             dict(img='f2.png', path=[('L1', 740, 1130, 0, 1.05), ('L1+1.1', 750, 1110, 8, 1.05), ('L1+1.5', 330, 1250, -50, 1.05), ('L2-0.05', 290, 1300, -70, 1.05)])],
    cards=[dict(at=0, until='L0.end', text="SEE THEM?", size=120, x=540, y=300, rot=-3, **YEL),
           dict(at='L2:gel', until='L3-0.1', text="THE GEL", size=96, x=540, y=300, rot=2, **YEL),
           dict(at='L3:shadows', until='L4-0.1', text="SHADOWS", size=110, x=540, y=300, rot=-2, **YEL),
           dict(at='L6:get', until='END', text="GET CHECKED", size=106, x=540, y=300, rot=2, **YEL)],
    caption=dict(y=0.86),
    music=dict(sections=[(0, 'L2', ['Cmaj9', 'Am9'], dict(bright=(0.4, 0.5), pulse=True, ticks=True)),
                         ('L2', 'L5', ['Esus', 'Dm9'], dict(bright=(0.4, 0.6), pulse=True, ticks=True)),
                         ('L5', 'END', ['Fmaj7', 'Am9'], dict(bright=(0.45, 0.35), gain=(1, 0.0), plucks=0.4))],
               events=[('L1+0.4', 'whoosh', dict(level=0.5)), ('L1+1.1', 'whoosh', dict(level=0.5)), ('L3:shadows', 'impact', dict(level=0.5))]),
)
