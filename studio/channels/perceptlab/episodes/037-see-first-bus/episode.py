"""Percept Lab #037 — What Did You See First? #5: which way is the bus driving? An own, code-drawn city bus seen
exactly from the side; front and back look alike and no doors are visible. Arrows LEFT? / RIGHT? pulse from frame 0,
a 3-2-1 countdown, then the reveal as a top-down street plan: the doors must be on the hidden side, and where traffic
drives on the right the doors face the kerb – so the bus drives LEFT (UK/Japan: the opposite)."""
from pathlib import Path
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1440, 2560
NP = 8                                   # pulse stages
ST = ['bus/%02d.png' % i for i in range(NP + 2)]
SKY = (80, 190, 255)
BUSY = (255, 200, 30)
INK = (16, 18, 26)
FONT = Path(__file__).resolve().parents[4] / 'fonts' / 'AlfaSlabOne-400.woff'
S = 2


def f(size): return ImageFont.truetype(str(FONT), size * S)
def R(b): return [v * S for v in b]


def bus_side(d, cx, cy):
    w, h = 1180, 470
    x0, y0 = cx - w // 2, cy - h // 2
    d.rounded_rectangle(R([x0, y0, x0 + w, y0 + h]), radius=70 * S, fill=BUSY, outline=INK, width=12 * S)
    d.rectangle(R([x0 + 10, y0 + h - 120, x0 + w - 10, y0 + h - 95]), fill=(235, 120, 20))      # stripe
    for i in range(6):                                                                           # windows (symmetric)
        wx = x0 + 70 + i * 180
        d.rounded_rectangle(R([wx, y0 + 60, wx + 140, y0 + 210]), radius=18 * S, fill=INK)
    for wx in (x0 + 250, x0 + w - 250):                                                          # wheels
        d.ellipse(R([wx - 105, y0 + h - 105, wx + 105, y0 + h + 105]), fill=INK)
        d.ellipse(R([wx - 45, y0 + h - 45, wx + 45, y0 + h + 45]), fill=(170, 175, 185))


def arrow(d, cx, cy, sgn, s, col):
    L, T = 150 * s, 70 * s
    pts = [(cx - sgn * L, cy - 28 * s), (cx + sgn * (L - 90 * s), cy - 28 * s), (cx + sgn * (L - 90 * s), cy - T),
           (cx + sgn * L, cy), (cx + sgn * (L - 90 * s), cy + T), (cx + sgn * (L - 90 * s), cy + 28 * s), (cx - sgn * L, cy + 28 * s)]
    d.polygon([(x * S, y * S) for x, y in pts], fill=col, outline=INK, width=8 * S)


def text(d, xy, t, size, fill=(255, 255, 255), anchor='mm'):
    d.text((xy[0] * S, xy[1] * S), t, font=f(size), fill=fill, anchor=anchor, stroke_width=8 * S, stroke_fill=INK)


def side_stage(i):
    im = Image.new('RGB', (W * S, H * S), SKY); d = ImageDraw.Draw(im)
    d.rectangle(R([0, 1580, W, H]), fill=(90, 96, 110))                                 # road
    d.rectangle(R([0, 1560, W, 1590]), fill=(200, 200, 200))
    bus_side(d, 720, 1290)
    p = 0.5 + 0.5 * math.sin(2 * math.pi * i / NP)
    arrow(d, 400, 860, -1, 0.9 + 0.25 * p, (255, 255, 255)); text(d, (400, 990), 'LEFT?', 90)
    arrow(d, 1040, 860, 1, 0.9 + 0.25 * (1 - p), (255, 255, 255)); text(d, (1040, 990), 'RIGHT?', 90)
    return im


def plan_stage(hl):
    im = Image.new('RGB', (W * S, H * S), (60, 64, 76)); d = ImageDraw.Draw(im)
    d.rectangle(R([0, 0, W, 760]), fill=(205, 205, 200))                                  # sidewalk
    d.rectangle(R([0, 740, W, 790]), fill=(240, 240, 235))                                # kerb
    text(d, (720, 560), 'KERB', 80, fill=(255, 255, 255))
    for x in range(0, W, 240): d.rectangle(R([x + 40, 1290, x + 170, 1310]), fill=(255, 255, 255))   # centre line
    bx0, by0, bx1, by1 = 260, 840, 1180, 1200
    d.rounded_rectangle(R([bx0, by0, bx1, by1]), radius=60 * S, fill=BUSY, outline=INK, width=12 * S)
    d.rounded_rectangle(R([bx0 + 20, by0 + 40, bx0 + 110, by1 - 40]), radius=24 * S, fill=INK)  # windscreen = front (left)
    dc = (60, 220, 120) if hl else (240, 150, 40)
    for dx in (bx0 + 190, bx0 + 560):                                                     # doors on the kerb side (top)
        d.rectangle(R([dx, by0 - 22, dx + 150, by0 + 22]), fill=dc, outline=INK, width=6 * S)
    text(d, (bx0 + 450, by0 - 120), 'DOORS', 90, fill=dc)
    d.ellipse(R([620, 1880, 820, 2000]), fill=(255, 255, 255), outline=INK, width=10 * S)    # the viewer's eye
    d.ellipse(R([680, 1900, 760, 1980]), fill=INK)
    text(d, (720, 2090), 'YOU SEE THIS SIDE', 64)
    if hl:
        arrow(d, 720, 1560, -1, 1.6, (255, 220, 40)); text(d, (720, 1730), 'IT DRIVES LEFT', 96, fill=(255, 220, 40))
    return im


def paint(work):
    out = Path(work) / 'bus'; out.mkdir(parents=True, exist_ok=True)
    ims = [side_stage(i) for i in range(NP)] + [plan_stage(False), plan_stage(True)]
    for k, im in enumerate(ims):
        im.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.5)).save(out / ('%02d.png' % k))


FPS_P = 8
EPISODE = dict(
    chapter='Which Way Is the Bus Driving',
    title="Which Way Is the Bus Driving? What Did You See First? #5 🚌 #shorts",
    description=("What Did You See First? #5. A bus seen from the side – front and back look the same and you can't see "
                 "any doors. Is it driving left or right? The doors must be on the side you can't see. Where traffic "
                 "drives on the right, bus doors face the kerb on the right-hand side of the bus – so the side you see "
                 "is the bus's left side and it is driving LEFT. In countries that drive on the left (UK, Japan, "
                 "Australia …) it is the other way round. Comment LEFT or RIGHT – what did you see first? "
                 "A classic logic puzzle; our bus is our own drawing.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['what did you see first', 'bus puzzle', 'which way is the bus going', 'logic puzzle', 'brain test',
          'riddle', 'perception test', 'left or right', 'mind trick', 'shorts'],
    voice='af_nicole',
    lines=["Left or right? Answer in one second.",
           "Three. Two. One.",
           "No doors here. So they must be on the other side.",
           "Where cars drive on the right, doors face the kerb. So it drives left.",
           "UK or Japan? The opposite. Comment what you saw first."],
    gaps=[0.15, 0.4, 0.5, 0.4, 0.5],
    fade=0, cache=NP + 3, bg=(60, 64, 76), tail=1.6,
    plates=[dict(stages=ST, show=[(0, 0)] + [('L2-%.3f' % (j / FPS_P), (-j) % NP) for j in range(1, FPS_P * 9)] + [('L2', NP), ('L3:so', NP + 1)])],
    camera=[(0, 720, 1280, 2300), ('END', 720, 1280, 2300)],
    cards=[dict(at=0, until='L2', text='WHAT DID YOU SEE FIRST?', font='AlfaSlabOne-400', size=62,
                paper=(255, 255, 255), ink=(14, 14, 18), tape=False, x=540, y=200, rot=0),
           dict(at='L1:three', until='L1:two', text='3', font='AlfaSlabOne-400', size=200, paper=(255, 220, 40), ink=(14, 14, 18), tape=False, x=540, y=1500, rot=0),
           dict(at='L1:two', until='L1:one', text='2', font='AlfaSlabOne-400', size=200, paper=(255, 220, 40), ink=(14, 14, 18), tape=False, x=540, y=1500, rot=0),
           dict(at='L1:one', until='L2', text='1', font='AlfaSlabOne-400', size=200, paper=(255, 220, 40), ink=(14, 14, 18), tape=False, x=540, y=1500, rot=0),
           dict(at='L4', until='END', text='COMMENT  LEFT  OR  RIGHT', font='AlfaSlabOne-400', size=50,
                paper=(235, 40, 50), ink=(255, 255, 255), tape=False, x=540, y=200, rot=-1)],
    caption=dict(y=0.9),
    music=dict(sections=[(0, 'END', ['Dm9', 'Bbmaj7', 'Fmaj9', 'Asus'], dict(bright=(0.35, 0.5), pulse=True))]),
)
