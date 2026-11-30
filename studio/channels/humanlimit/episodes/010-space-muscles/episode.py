"""HUMAN LIMIT #010 — In space, your muscles start vanishing (stylised X-ray figure, numpy + Pillow).
Facts (Canadian Space Agency 'What happens to muscles in space?'; NASA 'Muscle Atrophy' information sheet): studies
show astronauts lose up to 20 % of muscle mass on spaceflights lasting five to eleven days; the antigravity muscles –
calves (gastrocnemius), quadriceps, back and neck muscles – are the ones affected, because in weightlessness they no
longer have to hold the body up; ISS astronauts must spend about two and a half hours a day exercising.
Science story only, no advice."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1440, 2560
FONT = str(Path(__file__).resolve().parents[4] / 'fonts' / 'Anton-400.woff')
NAVY = (8, 14, 32)
BLUE, HOT, RED, GOLD = (120, 200, 255), (255, 140, 90), (255, 60, 60), (255, 210, 90)


def font(px):
    return ImageFont.truetype(FONT, px)


def bg():
    y = np.linspace(0, 1, H)[:, None, None]
    a = np.array(NAVY, np.float32) + np.array([10, 14, 26], np.float32) * (1 - np.abs(y - 0.5) * 2)
    return Image.fromarray(np.repeat(a, W, axis=1).clip(0, 255).astype(np.uint8)).convert('RGBA')


def glowy(base, lay, blur=14):
    base.alpha_composite(lay.filter(ImageFilter.GaussianBlur(blur))); base.alpha_composite(lay)


def cap(d, a, b, r, col):
    d.line([a, b], fill=col, width=int(2 * r))
    for p in (a, b):
        d.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=col)


def figure(col, groups=(), k=1.0, mcol=RED):
    """outline-ish X-ray body; groups = muscle groups to light up, k = muscle size factor"""
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    c = col + (90,); e = col + (255,)
    d.ellipse((620, 640, 820, 860), fill=c, outline=e, width=8)                       # head
    cap(d, (720, 860), (720, 930), 40, c)                                              # neck
    d.rounded_rectangle((560, 920, 880, 1460), 70, fill=c, outline=e, width=8)        # torso
    for s in (-1, 1):
        cap(d, (720 + s * 175, 970), (720 + s * 230, 1250), 42, c)                    # upper arm
        cap(d, (720 + s * 230, 1250), (720 + s * 250, 1500), 36, c)                   # forearm
        cap(d, (720 + s * 85, 1460), (720 + s * 95, 1780), 70, c)                     # thigh
        cap(d, (720 + s * 95, 1780), (720 + s * 100, 2080), 52, c)                    # shin
        d.ellipse((720 + s * 100 - 60, 2070, 720 + s * 100 + 60, 2120), fill=c)       # foot
    for y in range(960, 1440, 40):                                                     # spine
        d.rounded_rectangle((706, y, 734, y + 28), 6, fill=e)
    m = Image.new('RGBA', (W, H), (0, 0, 0, 0)); md = ImageDraw.Draw(m)
    mc = mcol + (230,)
    for s in (-1, 1):
        x = 720 + s * 98
        if 'calf' in groups:
            md.ellipse((x - 48 * k, 1900 - 130 * k, x + 48 * k, 1900 + 130 * k), fill=mc)
        if 'thigh' in groups:
            md.ellipse((x - 62 * k, 1620 - 150 * k, x + 62 * k, 1620 + 150 * k), fill=mc)
        if 'back' in groups:
            md.ellipse((720 + s * 80 - 50 * k, 1180 - 230 * k, 720 + s * 80 + 50 * k, 1180 + 230 * k), fill=mc)
    if 'neck' in groups:
        md.ellipse((720 - 48 * k, 895 - 40 * k, 720 + 48 * k, 895 + 40 * k), fill=mc)
    lay.alpha_composite(m)
    return lay


def label(im, text, x, y, px, col):
    ImageDraw.Draw(im).text((x, y), text, font=font(px), fill=col, anchor='mm')


ALL = ('calf', 'thigh', 'back', 'neck')


def split(k):
    im = bg()
    l = figure(BLUE, ALL, 1.0, (90, 160, 255)); r = figure(HOT, ALL, k)
    l2 = Image.new('RGBA', (W, H), (0, 0, 0, 0)); l2.paste(l.crop((0, 0, 720, H)), (0, 0))
    r2 = Image.new('RGBA', (W, H), (0, 0, 0, 0)); r2.paste(r.crop((720, 0, W, H)), (720, 0))
    glowy(im, l2); glowy(im, r2)
    ImageDraw.Draw(im).line([(720, 560), (720, 2160)], fill=(255, 255, 255, 200), width=5)
    label(im, 'EARTH', 235, 760, 110, BLUE); label(im, 'SPACE', 1205, 760, 110, HOT)
    return im


def stage(i):
    im = bg()
    groups = [('calf',), ('calf', 'thigh'), ('calf', 'thigh', 'back'), ALL, ALL, ALL][i]
    k = [1, 1, 1, 1, 0.72, 0.72][i]
    glowy(im, figure(BLUE, groups, k))
    names = ['CALVES', 'THIGHS', 'BACK', 'NECK']
    if i <= 3:
        label(im, ' · '.join(names[:i + 1]), 720, 440, 96, RED)
        label(im, 'THE MUSCLES THAT FIGHT GRAVITY', 720, 560, 56, (200, 225, 255))
    elif i == 4:
        label(im, 'UP TO 20%', 720, 400, 190, RED); label(im, 'GONE IN 5–11 DAYS', 720, 560, 76, (255, 190, 160))
    else:
        label(im, '2.5 HOURS', 720, 400, 190, GOLD); label(im, 'OF EXERCISE. EVERY DAY.', 720, 560, 76, (255, 230, 170))
    return im


def paint(work):
    out = Path(work); (out / 'split').mkdir(parents=True, exist_ok=True); (out / 'body').mkdir(exist_ok=True)
    for j, k in enumerate((0.78, 0.64, 0.5)):
        split(k).convert('RGB').save(out / 'split' / ('%02d.png' % j))
    for i in range(6):
        stage(i).convert('RGB').save(out / 'body' / ('%02d.png' % i))


A = ['split/%02d.png' % j for j in range(3)]
B = ['body/%02d.png' % i for i in range(6)]
PH = 2560

EPISODE = dict(
    chapter='Vanishing Muscles',
    title="In Space, Your Muscles Start Vanishing. Up to 20% in 11 Days 💪 #shorts",
    description=("In weightlessness, the muscles that normally hold you up against gravity – calves, thighs, back and "
                 "neck – barely have to work, and the body starts breaking them down. Studies have shown that "
                 "astronauts lose up to 20 % of their muscle mass on spaceflights lasting just five to eleven days. "
                 "That's why crews on the International Space Station have to spend about two and a half hours a day "
                 "exercising.\n"
                 "Sources: Canadian Space Agency 'What happens to muscles in space?' "
                 "(asc-csa.gc.ca/eng/sciences/osm/muscles.asp); NASA 'Muscle Atrophy' information sheet.\n\n"
                 "Science story, not a challenge – no medical advice. Illustrations painted with code (no photos), "
                 "narration is synthetic."),
    tags=['muscles in space', 'muscle atrophy', 'astronaut body', 'what space does to your body', 'human body',
          'space science', 'body facts', 'science shorts'],
    voice='af_heart',
    lines=["Go to space, and your muscles start disappearing.",
           "Up to a fifth of them. In under two weeks.",
           "Without gravity, your legs and back don't have to hold you up anymore.",
           "So your body breaks down the muscles that fought gravity: calves, thighs, back, and neck.",
           "Studies found losses of up to twenty percent on flights of just five to eleven days.",
           "That's why station crews must exercise two and a half hours. Every single day."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.4, 0.45],
    display=[(4, 'twenty', '20%'), (4, 'percent', ''), (4, 'five', '5'), (4, 'eleven', '11'),
             (5, 'two', '2.5'), (5, 'and', ''), (5, 'a', ''), (5, 'half', '')],
    plates=[dict(stages=A, show=[(0, 0), ('L0@0.5', 1), ('L1', 2)]),
            dict(stages=B, show=[(0, 0), ('L3:calves', 0), ('L3:thighs', 1), ('L3:back', 2), ('L3:and', 3),
                                 ('L4', 4), ('L5', 5)])],
    camera=[(0, 720, 1380, 2400), ('L1', 720, 1330, 2500), ('L1.end', 720, 1300, 2560),
            ('L2', 720, PH + 1300, 2560), ('L3', 720, PH + 1300, 2500), ('L4', 720, PH + 1280, 2560),
            ('END', 720, PH + 1280, 2560)],
    cards=[dict(at=0, until='L1.end', text='SHRINKING', font='AlfaSlabOne-400', size=96, ink=(150, 34, 26),
                x=540, y=200, rot=-3)],
    caption=dict(y=0.86),
    stamps=[dict(at='L4:twenty', until='L5', text='-20%', size=120, color=(230, 60, 50), x=780, y=1020, rot=-8)],
    music=dict(sections=[(0, 'L2', ['Esus', 'Am9'], dict(bright=(0.2, 0.35), ticks=True)),
                         ('L2', 'L4', ['Dm9', 'Esus'], dict(bright=(0.35, 0.55), pulse=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
