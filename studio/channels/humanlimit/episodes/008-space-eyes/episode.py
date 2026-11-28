"""HUMAN LIMIT #008 — In space, your eyeballs get squashed (X-ray / thermal split eye, numpy + Pillow).
Facts: Mader et al., 'Optic disc edema, globe flattening, choroidal folds, and hyperopic shifts observed in astronauts
after long-duration space flight', Ophthalmology 2011 (PubMed 21849212): after 6 months of spaceflight, 7 astronauts had
eye findings – disc edema in 5, globe flattening in 5 (MRI), choroidal folds in 5, decreased near vision in 6; authors
hypothesise cephalad (headward) fluid shifts in microgravity; in the ~300-astronaut questionnaire 'some of these vision
changes remain unresolved years after flight'. NASA calls it SANS, spaceflight associated neuro-ocular syndrome (NASA
Human Research Program; Lee et al., npj Microgravity 2020). Science story only, no advice."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, S = 1440, 2560, 2
FONT = str(Path(__file__).resolve().parents[4] / 'fonts' / 'Anton-400.woff')
NAVY = (8, 14, 32)
BLUE, HOT = (120, 200, 255), (255, 120, 80)
CX, CY, R = 720, 1180, 470


def font(px):
    return ImageFont.truetype(FONT, px)


def bg():
    y = np.linspace(0, 1, H)[:, None, None]
    a = np.array(NAVY, np.float32) + np.array([10, 14, 26], np.float32) * (1 - np.abs(y - 0.45) * 2)
    im = Image.fromarray(np.repeat(a, W, axis=1).clip(0, 255).astype(np.uint8)).convert('RGBA')
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((CX - 700, CY - 700, CX + 700, CY + 700), fill=(40, 70, 130, 90))
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(160)))
    return im


def eye(col, flat):
    """side cross-section, cornea up, optic nerve down; flat=True squashes the back (bottom)"""
    m = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(m)
    c = lambda x, y: (x * S, y * S)
    pts = []
    for t in np.linspace(0, 2 * np.pi, 400):
        x, y = CX + R * np.sin(t), CY - R * np.cos(t)
        if flat and y > CY + R * 0.45:
            y = CY + R * 0.45 + (y - CY - R * 0.45) * 0.1          # pressed-in back of the eye
        pts.append(c(x, y))
    d.polygon(pts, fill=col + (60,), outline=col + (255,), width=16 * S)
    d.ellipse((*c(CX - 200, CY - R - 90), *c(CX + 200, CY - R + 150)), outline=col + (255,), width=12 * S)  # cornea
    d.ellipse((*c(CX - 170, CY - 330), *c(CX + 170, CY - 200)), fill=col + (150,), outline=col + (255,), width=8 * S)  # lens
    back = CY + (R * 0.48 if flat else R)
    nw = 140 if flat else 110                                             # optic nerve (swollen in space)
    d.rectangle((*c(CX - nw / 2, back - 10), *c(CX + nw / 2, back + 700)), fill=col + (190,))
    if flat:
        d.ellipse((*c(CX - 110, back - 70), *c(CX + 110, back + 40)), fill=col + (230,))   # swollen disc
        for k in range(5):                                                                 # choroidal folds
            x = CX - 330 + k * 165
            d.line([c(x - 40, back - 40), c(x, back - 70), c(x + 40, back - 40)], fill=col + (255,), width=6 * S)
    m = m.resize((W, H), Image.LANCZOS)
    g = m.filter(ImageFilter.GaussianBlur(14))
    out = Image.new('RGBA', (W, H), (0, 0, 0, 0)); out.alpha_composite(g); out.alpha_composite(m)
    return out


def label(im, text, x, y, px, col):
    ImageDraw.Draw(im).text((x, y), text, font=font(px), fill=col, anchor='mm')


def arrows(im):
    d = ImageDraw.Draw(im)
    for x in (900, 1050, 1180):
        for y0 in (1660, 1840):
            d.line([(x, y0 + 120), (x, y0)], fill=HOT + (255,), width=16)
            d.polygon([(x - 34, y0 + 20), (x + 34, y0 + 20), (x, y0 - 30)], fill=HOT + (255,))


def paint(work):
    out = Path(work); (out / 'eye').mkdir(parents=True, exist_ok=True); (out / 'study').mkdir(exist_ok=True)
    a = bg()
    left, right = eye(BLUE, False), eye(HOT, True)
    a.alpha_composite(left.crop((0, 0, CX, H)), (0, 0)); a.alpha_composite(right.crop((CX, 0, W, H)), (CX, 0))
    ImageDraw.Draw(a).line([(CX, 420), (CX, 2300)], fill=(255, 255, 255, 200), width=5)
    label(a, 'EARTH', 360, 420, 104, BLUE); label(a, 'SPACE', 1080, 420, 104, HOT)
    a.convert('RGB').save(out / 'eye' / '00_split.png')
    arrows(a); label(a, 'FLUID PRESSURE', 1080, 1560, 66, HOT)
    a.convert('RGB').save(out / 'eye' / '01_fluid.png')

    b = bg(); d = ImageDraw.Draw(b)
    label(b, 'AFTER 6 MONTHS IN SPACE', 720, 330, 84, (200, 225, 255))
    for i in range(7):                                                    # 7 astronauts, 5 flattened
        x, y = 260 + (i % 4) * 307, 640 + (i // 4) * 380
        col = HOT if i < 5 else BLUE
        if i < 5:
            d.chord((x - 120, y - 120, x + 120, y + 120), 20, 160, fill=None, outline=col, width=12)
            d.line([(x - 113, y + 40), (x + 113, y + 40)], fill=col, width=12)
            d.arc((x - 120, y - 120, x + 120, y + 120), 160, 380, fill=col, width=12)
        else:
            d.ellipse((x - 120, y - 120, x + 120, y + 120), outline=col, width=12)
        d.ellipse((x - 40, y - 110, x + 40, y - 60), fill=col)
    label(b, '5 OF 7: FLATTENED EYES', 720, 1250, 104, HOT)
    b.convert('RGB').save(out / 'study' / '00_five.png')
    label(b, 'SWOLLEN OPTIC NERVE', 720, 1420, 76, (255, 190, 160)); label(b, 'BLURRY CLOSE-UP VISION', 720, 1530, 76, (255, 190, 160))
    b.convert('RGB').save(out / 'study' / '01_nerve.png')
    d = ImageDraw.Draw(b)
    d.rounded_rectangle((140, 1680, 1300, 1960), 30, fill=(40, 16, 20), outline=(240, 120, 100), width=5)
    label(b, 'YEARS LATER: SOME STILL', 720, 1770, 78, (255, 180, 160)); label(b, 'NOT RESOLVED', 720, 1880, 78, (255, 180, 160))
    b.convert('RGB').save(out / 'study' / '02_years.png')


A = ['eye/00_split.png', 'eye/01_fluid.png']
B = ['study/00_five.png', 'study/01_nerve.png', 'study/02_years.png']
PH = 2560

EPISODE = dict(
    chapter='Eyes in Space',
    title="In Space, Your Eyeballs Get Squashed. Some Stay That Way. 👁️ #shorts",
    description=("Without gravity, body fluid drifts up into your head – and presses on the back of your eyes. In a "
                 "NASA-linked study of seven astronauts after six months in space, five had flattened eyeballs on MRI, "
                 "five had a swollen optic disc and five had folds in the layer behind the retina; six said their "
                 "close-up vision got worse. In a survey of about 300 astronauts, some of these vision changes were "
                 "still unresolved years after flight. NASA calls it SANS – spaceflight associated neuro-ocular "
                 "syndrome.\nSources: Mader et al., Ophthalmology, 2011; NASA Human Research Program (SANS).\n\n"
                 "Science story, not a challenge – no medical advice. Illustrations painted with code (no photos), "
                 "narration is synthetic."),
    tags=['SANS', 'astronaut eyes', 'eyes in space', 'space vision', 'human body', 'body in space', 'nasa',
          'science shorts'],
    voice='af_heart',
    lines=["Go to space, and the backs of your eyes get squashed flat.",
           "Fluid floats up into your head and presses on them, for months.",
           "Of seven astronauts checked after six months, five had flattened eyeballs.",
           "Their optic nerves swelled. Their close-up vision blurred.",
           "And for some astronauts, the vision changes were still there years after landing."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.45],
    display=[(2, 'seven', '7'), (2, 'six', '6'), (2, 'five', '5')],
    plates=[dict(stages=A, show=[(0, 0), ('L1', 1)]),
            dict(stages=B, show=[(0, 0), ('L3', 1), ('L4', 2)])],
    camera=[(0, 720, 1250, 2200), ('L1', 720, 1300, 2300), ('L1.end', 720, 1320, 2560),
            ('L2', 720, PH + 1050, 2200), ('L3', 720, PH + 1180, 2400), ('END', 720, PH + 1180, 2400)],
    cards=[dict(at=0, until='L1-0.2', text='SQUASHED', font='AlfaSlabOne-400', size=104, ink=(150, 34, 26), x=540,
                y=1500, rot=-3)],
    caption=dict(y=0.86),
    stamps=[dict(at='L4:years', text='SANS', size=110, color=(220, 60, 40), x=760, y=1810, rot=-6)],
    music=dict(sections=[(0, 'L2', ['Esus', 'Am9'], dict(bright=(0.2, 0.35), ticks=True)),
                         ('L2', 'L4', ['Dm9', 'Esus'], dict(bright=(0.35, 0.55), pulse=True)),
                         ('L4', 'END', ['Am9', 'Fmaj7'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))]),
)
