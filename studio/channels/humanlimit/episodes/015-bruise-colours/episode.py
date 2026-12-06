"""HUMAN LIMIT #015 — PROCESS format: how a bruise changes colour, day by day (glowing arm on dark navy, numpy + Pillow).
One plate, six stages: the same forearm close-up, the bruise repainted for each colour stage; the camera breathes and
punches on every line, a yellow card names the day range.
Facts: Healthline 'Bruise Colors' (medically reviewed): pink/red right after the injury; blue to dark purple within
about a day, through about day 5; pale green around day 6; yellow to light brown after day 7; a bruise typically lasts
2 to 3 weeks. The Scientist 'What Makes Bruises Change Color Over Time?': immune-cell enzymes break haemoglobin down
into green biliverdin, which is further metabolised into yellow bilirubin; leftover iron gives the last brown.
Medical News Today 'Bruise color: What does it mean?' gives the same sequence. Day ranges are approximate and vary.
Science story, not medical advice."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
BG, CYAN = (8, 16, 38), (90, 210, 255)
# bruise core / rim colours per stage
STAGES = [((235, 40, 50), (255, 120, 120)),     # 0 bump: fresh red, leaking
          ((230, 60, 70), (255, 140, 150)),     # 1 red
          ((80, 40, 170), (40, 60, 200)),       # 2 blue/purple
          ((70, 190, 90), (120, 90, 170)),      # 3 green, purple rim
          ((225, 190, 60), (170, 140, 70)),     # 4 yellow-brown
          None]                                 # 5 gone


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


ARM_L = [(330, 0), (300, 700), (320, 1400), (380, 2000), (430, H)]
ARM_R = [(1110, 0), (1140, 700), (1120, 1400), (1060, 2000), (1010, H)]
CX, CY = 720, 1280


def blot(col, rx, ry, seed, alpha=235):
    """irregular soft-edged colour patch as RGBA layer"""
    rng = np.random.default_rng(seed)
    y = np.linspace(0, H - 1, H)[:, None]; x = np.linspace(0, W - 1, W)[None, :]
    ang = np.arctan2(y - CY, x - CX)
    wob = 1 + 0.12 * np.sin(3 * ang + rng.uniform(0, 6)) + 0.07 * np.sin(5 * ang + rng.uniform(0, 6))
    r = np.hypot((x - CX) / rx, (y - CY) / ry) / wob
    a = np.clip(1.25 - r, 0, 1) ** 0.8 * alpha
    noise = rng.normal(0, 18, (H, W))
    a = np.clip(a + noise * (a > 5), 0, 255)
    lay = np.zeros((H, W, 4), np.uint8); lay[..., :3] = col; lay[..., 3] = a.astype(np.uint8)
    return Image.fromarray(lay, 'RGBA').filter(ImageFilter.GaussianBlur(6))


def arm(stage):
    im = base(150 + stage)
    # skin fill (faint translucent) + outline
    skin = Image.new('L', im.size, 0)
    ImageDraw.Draw(skin).polygon(ARM_L + ARM_R[::-1], fill=60)
    im = Image.composite(Image.new('RGB', im.size, (60, 90, 130)), im, skin.filter(ImageFilter.GaussianBlur(20)))
    im = neon(im, lambda d, c, w: [d.line(ARM_L, fill=c, width=w, joint='curve'),
                                   d.line(ARM_R, fill=c, width=w, joint='curve')], CYAN, 12)
    # faint veins
    im = neon(im, lambda d, c, w: [d.line([(560, 0), (600, 900), (560, 1700), (600, H)], fill=c, width=w, joint='curve'),
                                   d.line([(900, 0), (860, 800), (920, 1800), (880, H)], fill=c, width=w, joint='curve')],
              (70, 110, 220), 6, 14)
    col = STAGES[stage]
    if col is None:
        return im
    core, rim = col
    rgba = im.convert('RGBA')
    glow = blot(rim, 400, 470, 7, 200); rgba.alpha_composite(glow.filter(ImageFilter.GaussianBlur(40)))
    rgba.alpha_composite(blot(rim, 360, 430, 7, 210))
    rgba.alpha_composite(blot(core, 270, 330, 8, 240))
    d = ImageDraw.Draw(rgba)
    if stage == 0:            # broken capillaries leaking: little burst lines + droplets
        rng = np.random.default_rng(2)
        for k in range(14):
            a = k / 14 * 2 * math.pi
            x0, y0 = CX + 120 * math.cos(a), CY + 140 * math.sin(a)
            x1, y1 = CX + 330 * math.cos(a), CY + 380 * math.sin(a)
            d.line([(x0, y0), (x1, y1)], fill=(255, 200, 200, 230), width=8)
            r = rng.uniform(14, 26); d.ellipse((x1 - r, y1 - r, x1 + r, y1 + r), fill=(255, 70, 70, 255))
    return rgba.convert('RGB')


def paint(work):
    out = Path(work); (out / 'arm').mkdir(parents=True, exist_ok=True)
    for s in range(len(STAGES)):
        arm(s).save(out / 'arm' / ('%02d.png' % s))


PH = 2560
YEL = dict(font='AlfaSlabOne-400', paper=(255, 214, 40), ink=(20, 20, 20), tape=False)
EPISODE = dict(
    chapter='The Bruise',
    title="How a Bruise Changes Colour. Day by Day. 🟣 #shorts",
    description=("A bump breaks tiny blood vessels and blood leaks under the skin. Then the bruise runs through a colour "
                 "sequence: red right after the injury, blue to dark purple within about a day (through about day 5), "
                 "pale green around day 6 – immune cells break haemoglobin down into the green pigment biliverdin – and "
                 "after day 7 yellow to light brown, as biliverdin becomes yellow bilirubin and leftover iron stays "
                 "behind. A bruise typically lasts 2 to 3 weeks. Day ranges are approximate and vary from person to "
                 "person.\n"
                 "Safety (Healthline, medically reviewed): a bruise that hasn't improved after 2 weeks, or one that "
                 "becomes firm, grows or gets more painful, is a reason to see a doctor.\n"
                 "Sources: Healthline 'Bruise Colors'; The Scientist 'What Makes Bruises Change Color Over Time?'; "
                 "Medical News Today 'Bruise color: What does it mean?'.\n"
                 "Science story, not a challenge, not medical advice.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['bruise colors', 'why bruises change color', 'bruise healing', 'biliverdin', 'bilirubin', 'human body',
          'how the body works', 'body facts', 'science', 'shorts'],
    voice='af_heart',
    punch=0.07,
    lines=["Bump your arm. Blood leaks under your skin.",
           "At first, the spot turns red.",
           "Within about a day, it darkens to blue and purple.",
           "Around day six, it turns green, as your body breaks the old blood down into a green pigment.",
           "After a week, that pigment becomes yellow, then light brown.",
           "Two to three weeks after the bump, the bruise is gone."],
    gaps=[0.15, 0.35, 0.35, 0.35, 0.4, 0.4],
    plates=[dict(stages=['arm/%02d.png' % s for s in range(6)],
                 show=[(0, 0), ('L1', 1), ('L2:darkens', 2), ('L3:turns', 3), ('L4:becomes', 4), ('L5:bruise', 5)])],
    camera=[(0, 720, 1280, 2000), ('L0.end', 720, 1280, 2150), ('L1', 720, 1280, 2250), ('L2', 720, 1280, 2350),
            ('L3', 720, 1280, 2250), ('L4', 720, 1280, 2350), ('L5', 720, 1280, 2450), ('END', 720, 1280, 2500)],
    cards=[dict(at=0, until='L1-0.1', text="BUMP!", size=130, x=540, y=330, rot=-3, **YEL),
           dict(at='L1', until='L2:darkens', text="DAY 1", size=100, x=540, y=330, rot=2, **YEL),
           dict(at='L2:darkens', until='L3:turns', text="DAY 1–5", size=100, x=540, y=330, rot=-2, **YEL),
           dict(at='L3:turns', until='L4:becomes', text="DAY 6", size=100, x=540, y=330, rot=2, **YEL),
           dict(at='L4:becomes', until='L5', text="DAY 7+", size=100, x=540, y=330, rot=-2, **YEL),
           dict(at='L5', until='END', text="2–3 WEEKS", size=100, x=540, y=330, rot=2, **YEL)],
    caption=dict(y=0.86),
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Esus', 'Dm9'], dict(bright=(0.4, 0.6), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Am9'], dict(bright=(0.4, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L0:blood', 'impact', dict(level=0.4))]),
)
