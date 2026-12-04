"""HUMAN LIMIT #014 — PROCESS: how your stomach stretches (X-ray look on dark navy, numpy + Pillow).
World = four plates: plate 0 = the stomach, fist-sized and folded -> stretched (3 stages); plate 1 = wall close-up,
the rugae flatten, stretch sensors fire (3 stages); plate 2 = torso outline, the vagus nerve carries the signal to
the brain, the brain lags (3 stages); plate 3 = volume: 1-2 L bottle -> 4 L (2 stages).
Facts: OpenStax Anatomy & Physiology 2e, 23.4 'The Stomach' (empty stomach about the size of your fist; rugae;
can stretch to hold as much as 4 litres); Cleveland Clinic 'Stomach' (small ridges called rugae let it expand when
you eat); Live Science 2024 'How much can your stomach expand after a big meal?' (Mayo Clinic physiologist A. Beyder:
tension in the stomach reaches the brain via the vagus nerve, hormones take time to act; typical meal capacity
1-2 litres; extreme cases about 4 litres). Science story, not a challenge, not advice."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
BG, CYAN, BLUE, RED, GOLD, PINK = (8, 16, 38), (90, 210, 255), (90, 130, 255), (255, 60, 60), (255, 214, 110), (255, 120, 170)


def base(seed):
    rng = np.random.default_rng(seed)
    y = np.linspace(-1, 1, H)[:, None, None]; x = np.linspace(-1, 1, W)[None, :, None]
    a = np.array(BG, np.float32)[None, None] * (1.25 - 0.35 * np.hypot(x, y)) + rng.normal(0, 3, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGB')


def neon(im, fn, col, w=14, blur=24):
    g = Image.new('RGB', im.size, (0, 0, 0)); fn(ImageDraw.Draw(g), col, w * 3)
    g = g.filter(ImageFilter.GaussianBlur(blur))
    out = Image.fromarray(np.clip(np.asarray(im, np.int16) + np.asarray(g, np.int16) * 0.8, 0, 255).astype(np.uint8))
    fn(ImageDraw.Draw(out), tuple(min(255, c + 90) for c in col), w)
    return out


def stomach_outline(cx, cy, s, fat):
    """J-shaped pouch: centre line from the oesophagus (top right) down-left and back up right to the duodenum."""
    cl, wd = [], []
    for t in np.linspace(0, 1, 60):
        a = math.pi * (0.15 + 1.15 * t)
        cl.append((cx + s * 0.55 * math.cos(a) * -1 + s * 0.1, cy - s * 0.15 + s * 0.6 * math.sin(a) - s * 0.35 * (1 - t)))
        wd.append(s * (0.08 + fat * math.sin(math.pi * min(1, t * 1.25)) ** 0.8))
    left, right = [], []
    for i in range(len(cl)):
        p0, p1 = cl[max(0, i - 1)], cl[min(len(cl) - 1, i + 1)]
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]; n = math.hypot(dx, dy) or 1
        nx, ny = -dy / n, dx / n
        left.append((cl[i][0] + nx * wd[i], cl[i][1] + ny * wd[i]))
        right.append((cl[i][0] - nx * wd[i], cl[i][1] - ny * wd[i]))
    return left + right[::-1], cl, wd


def stomach_plate(stage):
    im = base(140)
    s, fat, folds = [(520, 0.20, 9), (640, 0.30, 5), (760, 0.42, 0)][stage]
    poly, cl, wd = stomach_outline(720, 1300, s, fat)
    top, out = cl[-1], cl[0]
    im = neon(im, lambda d, c, w: d.line([(top[0] - 60, 250), (top[0] - 20, top[1] - 80), top], fill=c, width=w * 2,
                                         joint='curve'), BLUE, 10, 18)                                # oesophagus
    im = neon(im, lambda d, c, w: d.line([out, (out[0] - 40, out[1] - 160), (out[0] + 20, out[1] - 300)], fill=c,
                                         width=w * 2, joint='curve'), BLUE, 10, 18)                   # duodenum
    im = neon(im, lambda d, c, w: d.polygon(poly, fill=(40, 30, 70), outline=c, width=w), PINK, 14, 30)

    def rugae(d, c, w):
        for k in range(folds):
            i = 10 + int(k * 40 / max(1, folds))
            x, y = cl[i]; r = wd[i] * 0.7
            pts = [(x - r + 2 * r * j / 12, y + (18 if j % 2 else -18)) for j in range(13)]
            d.line(pts, fill=c, width=w, joint='curve')
    if folds:
        im = neon(im, rugae, (200, 90, 150), 7, 10)
    return im


def wall_plate(stage):
    im = base(141)
    amp = [160, 40, 40][stage]

    def wall(d, c, w):
        for row, y0 in enumerate((900, 1300, 1700)):
            pts = [(x, y0 + amp * math.sin(x / 1440 * 6 * math.pi + row)) for x in range(-20, 1461, 20)]
            d.line(pts, fill=c, width=w, joint='curve')
    im = neon(im, wall, PINK, 16, 26)
    if stage >= 1:
        def arrows(d, c, w):
            for y in (700, 2000):
                d.line([(300, y), (1140, y)], fill=c, width=w)
                d.polygon([(1180, y), (1100, y - 45), (1100, y + 45)], fill=c)
                d.polygon([(260, y), (340, y - 45), (340, y + 45)], fill=c)
        im = neon(im, arrows, CYAN, 12, 20)
    if stage == 2:
        rng = np.random.default_rng(4)
        def sparks(d, c, w):
            for x in (260, 560, 880, 1180):
                for y0 in (900, 1300, 1700):
                    y = y0 + 40 * math.sin(x / 1440 * 6 * math.pi)
                    for k in range(8):
                        a = 2 * math.pi * k / 8 + rng.random() * 0.3
                        d.line([(x + 25 * math.cos(a), y + 25 * math.sin(a)), (x + 70 * math.cos(a), y + 70 * math.sin(a))],
                               fill=c, width=w)
        im = neon(im, sparks, GOLD, 7, 16)
    return im


def body_plate(stage):
    im = base(142)

    def body(d, c, w):
        d.ellipse((520, 260, 920, 760), outline=c, width=w)                      # head
        d.line([(640, 760), (620, 900), (300, 1000), (240, 2500)], fill=c, width=w, joint='curve')
        d.line([(800, 760), (820, 900), (1140, 1000), (1200, 2500)], fill=c, width=w, joint='curve')
    im = neon(im, body, (60, 120, 190), 10, 16)

    def brain(d, c, w):
        for k in range(5):
            d.arc((580 + k * 8, 330 + k * 20, 860 - k * 8, 610 - k * 10), 180 + k * 10, 360 - k * 10, fill=c, width=w)
    im = neon(im, brain, GOLD if stage == 2 else (110, 110, 150), 8, 18 if stage == 2 else 8)
    poly, _, _ = stomach_outline(760, 1700, 420, 0.36)
    im = neon(im, lambda d, c, w: d.polygon(poly, fill=(40, 30, 70), outline=c, width=w), PINK, 12, 26)
    path = [(700, 1450), (660, 1200), (690, 950), (700, 640)]
    col = CYAN if stage >= 1 else (50, 70, 110)
    im = neon(im, lambda d, c, w: d.line(path, fill=c, width=w, joint='curve'), col, 9, 14 if stage else 4)
    if stage >= 1:
        for (x, y) in path[1:3]:
            im = neon(im, lambda d, c, w, x=x, y=y: d.ellipse((x - 30, y - 30, x + 30, y + 30), fill=c), CYAN, 4, 26)
    return im


def bottle(d, c, w, x0, y0, s=1.0, fill=0.0):
    bw, bh = 300 * s, 760 * s
    d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), radius=int(70 * s), outline=c, width=w)
    d.rectangle((x0 + bw * 0.35, y0 - 140 * s, x0 + bw * 0.65, y0), outline=c, width=w)
    if fill:
        d.rounded_rectangle((x0 + 20, y0 + bh * (1 - fill), x0 + bw - 20, y0 + bh - 20), radius=int(50 * s), fill=(140, 60, 100))


def volume_plate(stage):
    im = base(143)
    poly, _, _ = stomach_outline(720, 1000, 330, 0.2)                              # the fist-sized start, top
    im = neon(im, lambda d, c, w: d.polygon(poly, fill=(40, 30, 70), outline=c, width=w), PINK, 10, 22)
    if stage == 0:
        im = neon(im, lambda d, c, w: bottle(d, c, w, 570, 1550, 1.0, 0.6), CYAN, 12, 22)
    else:
        im = neon(im, lambda d, c, w: (bottle(d, c, w, 320, 1550, 1.0, 0.95), bottle(d, c, w, 820, 1550, 1.0, 0.95)),
                  GOLD, 12, 26)
    return im


def paint(work):
    out = Path(work)
    for sub in ('sto', 'wall', 'body', 'vol'): (out / sub).mkdir(parents=True, exist_ok=True)
    for i in range(3):
        stomach_plate(i).save(out / f'sto/{i:02d}.png')
        wall_plate(i).save(out / f'wall/{i:02d}.png')
        body_plate(i).save(out / f'body/{i:02d}.png')
    for i in range(2): volume_plate(i).save(out / f'vol/{i:02d}.png')


P1, P2, P3 = 2560, 5120, 7680
CARD = dict(font='AlfaSlabOne-400', paper=(255, 255, 255), ink=(20, 20, 20), tape=False, x=540)
EPISODE = dict(
    chapter='The Stretching Stomach',
    title="Your Stomach Starts the Size of a Fist. Then It Stretches. 🎈 #shorts",
    description=("Empty, your stomach is only about the size of your fist. Its inner wall lies in folds called "
                 "rugae. When you eat, those folds flatten out so the wall can stretch. Tension in the stomach wall is "
                 "reported to your brain through the vagus nerve, but the hormones behind feeling full take time to "
                 "act. A typical meal fills about 1 to 2 litres; in extreme cases a stomach can hold about 4 litres.\n"
                 "Sources: OpenStax Anatomy & Physiology 2e, ch. 23.4 'The Stomach' (openstax.org); Cleveland Clinic "
                 "'Stomach' (my.clevelandclinic.org); Live Science, 'How much can your stomach expand after a big "
                 "meal?' (Mayo Clinic physiologist Arthur Beyder).\n"
                 "Science story, not a challenge – never try to test your limits.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['stomach', 'how big is your stomach', 'stomach stretch', 'rugae', 'vagus nerve', 'human body',
          'how the body works', 'anatomy', 'science', 'shorts'],
    voice='af_heart',
    punch=0.08,
    lines=["Empty, your stomach is about the size of a fist.",
           "Eat, and its folds start to unfold.",
           "Those ridges, called rugae, flatten out so the wall can stretch.",
           "Then stretch sensors fire, and the vagus nerve carries the message to your brain.",
           "But the fullness hormones take time, so the feeling lags behind.",
           "A normal meal fills about one to two liters.",
           "At its limit, the same stomach can hold about four liters."],
    gaps=[0.15, 0.3, 0.35, 0.35, 0.35, 0.4, 0.4],
    display=[(5, 'one', '1'), (5, 'two', '2'), (6, 'four', '4')],
    plates=[dict(stages=['sto/00.png', 'sto/01.png', 'sto/02.png'],
                 show=[(0, 0), ('L1:folds', 1), ('L1.end', 2)]),
            dict(stages=['wall/00.png', 'wall/01.png', 'wall/02.png'],
                 show=[(0, 0), ('L2:flatten', 1), ('L3:sensors', 2)]),
            dict(stages=['body/00.png', 'body/01.png', 'body/02.png'],
                 show=[(0, 0), ('L3:vagus', 1), ('L4:feeling', 2)]),
            dict(stages=['vol/00.png', 'vol/01.png'], show=[(0, 0), ('L6', 1)])],
    camera=[(0, 720, 1250, 1900), ('L0.end', 720, 1250, 2050), ('L1', 720, 1280, 2300), ('L1.end', 720, 1280, 2560),
            ('L2', 720, P1 + 1300, 2000), ('L2.end', 720, P1 + 1300, 2300),
            ('L3', 720, P1 + 1300, 2400), ('L3:vagus', 720, P2 + 1200, 2300),
            ('L4', 720, P2 + 1150, 2300), ('L4.end', 720, P2 + 1250, 2500),
            ('L5', 720, P3 + 1300, 2400), ('L6', 720, P3 + 1280, 2560), ('END', 720, P3 + 1280, 2560)],
    cards=[dict(at=0, until='L1-0.1', text="FIST SIZE", size=110, y=300, rot=-3, **CARD),
           dict(at='L2', until='L2.end', text="RUGAE", size=100, y=300, rot=2, **CARD),
           dict(at='L5', until='L6', text="1–2 LITRES", size=90, y=280, rot=-2, **CARD),
           dict(at='L6', until='END', text="4 LITRES", size=110, y=280, rot=2, **CARD)],
    caption=dict(y=0.86),
    stamps=[dict(at='L4:feeling', until='L5', text='DELAYED', size=100, color=(220, 40, 40), x=540, y=1450, rot=-6)],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True, ticks=True)),
                         ('L2', 'L5', ['Esus', 'Dm9'], dict(bright=(0.4, 0.6), pulse=True, ticks=True)),
                         ('L5', 'END', ['Fmaj7', 'Am9'], dict(bright=(0.4, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[]),
)
