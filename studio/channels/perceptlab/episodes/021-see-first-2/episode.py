"""Percept Lab #021 — What Did You See First? #2: an own, code-drawn duck-rabbit style ambiguous head (own geometry,
not the linework of the 1892 drawing). A round head with one eye and two long lobes pointing left: read them as a bill
and the head is a duck looking left; read them as ears and it is a rabbit looking right (the notch on the right is
its mouth). A slow two-colour pulse alternates duck-yellow and rabbit-lilac. 24 stages over one 4-second cycle ->
seamless silent loop after one line. History (Fliegende Blaetter 1892, Jastrow 1899) only in the description."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

N = 24
ST = ['duck/%02d.png' % i for i in range(N)]
W, H = 1440, 2560
BG = (8, 8, 12)
DUCK = np.array((255, 200, 30), float)
RABBIT = np.array((190, 150, 255), float)
S = 2


def lobe(cx, cy, rx, ry, rot, tip=1.0):
    """Points of a rotated ellipse-like lobe (sharper towards the left tip)."""
    pts = []
    a = math.radians(rot)
    for t in np.linspace(0, 2 * math.pi, 200):
        x, y = rx * math.cos(t), ry * math.sin(t)
        if x < 0:
            y *= (1 - 0.35 * tip * (-x / rx) ** 2)       # taper the far tip
        pts.append(((cx + x * math.cos(a) - y * math.sin(a)) * S, (cy + x * math.sin(a) + y * math.cos(a)) * S))
    return pts


def mask():
    m = Image.new('L', (W * S, H * S), 0)
    d = ImageDraw.Draw(m)
    hx, hy = 900, 1300
    d.ellipse(((hx - 300) * S, (hy - 270) * S, (hx + 300) * S, (hy + 280) * S), fill=255)
    d.polygon(lobe(500, 1125, 380, 74, 6, tip=0.3), fill=255)   # upper lobe: duck's upper bill / rabbit's back ear
    d.polygon(lobe(510, 1255, 360, 70, -4, tip=0.3), fill=255)     # lower lobe: duck's lower bill / rabbit's front ear
    # small V notch on the right: rabbit's mouth / back of the duck's head
    d.polygon([((hx + 310) * S, 1355 * S), ((hx + 250) * S, 1392 * S), ((hx + 300) * S, 1430 * S)], fill=0)
    return m.resize((W, H), Image.LANCZOS)


def paint(work):
    out = Path(work) / 'duck'; out.mkdir(parents=True, exist_ok=True)
    mk = mask()
    m = np.asarray(mk).astype(np.float32)[..., None] / 255
    glow = np.asarray(mk.filter(ImageFilter.GaussianBlur(70))).astype(np.float32)[..., None] / 255
    edge = np.asarray(mk.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.GaussianBlur(2))).astype(np.float32)[..., None] / 255
    for i in range(N):
        c = 0.5 + 0.5 * math.cos(2 * math.pi * i / N)          # 1: duck favoured, 0: rabbit favoured
        col = DUCK * c + RABBIT * (1 - c)
        rgb = np.array(BG, np.float32) + col * glow * 0.45
        rgb = rgb * (1 - m) + col * m
        rgb = rgb + 255 * np.clip(edge * 2, 0, 1) * 0.6
        im = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), 'RGB')
        d = ImageDraw.Draw(im)
        ex, ey = 830, 1190                                     # the one eye
        d.ellipse((ex - 46, ey - 46, ex + 46, ey + 46), fill=(14, 14, 20))
        d.ellipse((ex - 4, ey - 30, ex + 22, ey - 4), fill=(255, 255, 255))
        im.save(out / ('%02d.png' % i))


FPS_P = 6     # 24 stages / 6 fps = 4 s per pulse cycle
EPISODE = dict(
    chapter='The Duck or the Rabbit',
    title="What Did You See First? A Duck or a Rabbit? #2 👀 #shorts",
    description=("What Did You See First? #2. A duck looking left – or a rabbit looking right? Comment A or B. "
                 "The picture never changes: the two long shapes are either a bill or a pair of ears, and your "
                 "brain can only hold one reading at a time, so it flips. This is the rabbit–duck illusion: the "
                 "earliest known version is an unsigned drawing in the German humour magazine Fliegende Blätter "
                 "(October 1892), and the psychologist Joseph Jastrow made it famous in 1899 ('The Mind's Eye'). "
                 "Our figure is our own drawing.\n"
                 "Source: Wikipedia 'Rabbit–duck illusion'; Kihlstrom, 'Joseph Jastrow and His Duck'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['what did you see first', 'duck or rabbit', 'rabbit duck illusion', 'ambiguous image', 'optical illusion',
          'jastrow', 'brain test', 'perception test', 'personality test illusion', 'mind trick'],
    voice='af_nicole',
    lines=["What did you see first? A duck, or a rabbit?"],
    gaps=[0.15],
    fade=0, cache=N + 1, bg=BG, tail=9,
    plates=[dict(stages=ST, show=[(i / FPS_P, i % N) for i in range(FPS_P * 20)])],
    camera=[(0, 690, 1270, 2300), ('END', 690, 1270, 2300)],
    cards=[dict(at=0, until='END', text='WHAT DID YOU SEE FIRST?', font='AlfaSlabOne-400', size=62,
                paper=(255, 255, 255), ink=(14, 14, 18), tape=False, x=540, y=200, rot=0),
           dict(at=0, until='END', text='COMMENT  A: DUCK  B: RABBIT', font='AlfaSlabOne-400', size=50,
                paper=(235, 40, 50), ink=(255, 255, 255), tape=False, x=540, y=1560, rot=-1)],
    caption=dict(y=0.9),
    music=dict(sections=[(0, 'END', ['Dm9', 'Bbmaj7', 'Fmaj9', 'Asus'], dict(bright=(0.35, 0.5), pulse=True))]),
)
