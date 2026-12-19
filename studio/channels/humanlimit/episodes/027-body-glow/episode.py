"""HUMAN LIMIT #027 — SOUNDS FAKE BUT TRUE: your body glows in the dark. The human body emits ultra-weak visible light,
about 1000 times below the sensitivity of the naked eye. Kobayashi, Kikuchi & Okamura (PLoS ONE 2009) filmed five
healthy men in their 20s in total darkness with a cooled CCD camera every 3 hours (10:00–22:00): the face glowed more
than the body, brightest around the mouth and cheeks; emission was lowest in the morning and peaked around 16:00.
The light is linked to free-radical reactions in energy metabolism.
X-ray look on near-black navy. Plate 0 = a translucent body silhouette, stage 1 = glowing (face brightest).
Plate 1 = a camera on a tripod facing a dark figure, photon dots. Plate 2 = a day arc with a dim face (10 am) and a
bright face (4 pm).
Facts: PLoS ONE 2009 (PMC2707605) 'Imaging of ultraweak spontaneous photon emission from human body displaying diurnal
rhythm'; Live Science 2009 'Strange! Humans Glow in Visible Light' (1,000 times less intense than the naked eye can
see, lowest 10 a.m., peak 4 p.m., faces glowed more, five men in their 20s, free radicals / metabolism)."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
PH = H
BG, CYAN, BLUE, GOLD, WHITE = (6, 10, 26), (90, 210, 255), (90, 150, 255), (255, 210, 110), (255, 250, 235)


def base(seed):
    rng = np.random.default_rng(seed)
    y = np.linspace(-1, 1, H)[:, None, None]; x = np.linspace(-1, 1, W)[None, :, None]
    a = np.array(BG, np.float32)[None, None] * (1.25 - 0.35 * np.hypot(x, y)) + rng.normal(0, 3, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGB')


def glow_add(im, g, k=0.9):
    return Image.fromarray(np.clip(np.asarray(im, np.int16) + np.asarray(g, np.int16) * k, 0, 255).astype(np.uint8))


def body_mask(cx, top, s):
    """front-view human silhouette as an L mask (head, neck, torso, arms, legs)"""
    m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
    d.ellipse((cx - 130 * s, top, cx + 130 * s, top + 320 * s), fill=255)                          # head
    d.rectangle((cx - 55 * s, top + 290 * s, cx + 55 * s, top + 400 * s), fill=255)                 # neck
    d.rounded_rectangle((cx - 250 * s, top + 380 * s, cx + 250 * s, top + 1150 * s), int(120 * s), fill=255)  # torso
    for sx in (-1, 1):
        d.polygon([(cx + sx * 230 * s, top + 420 * s), (cx + sx * 330 * s, top + 470 * s),
                   (cx + sx * 400 * s, top + 1250 * s), (cx + sx * 310 * s, top + 1260 * s)], fill=255)  # arms
        d.ellipse((cx + sx * 355 * s - 60 * s, top + 1220 * s, cx + sx * 355 * s + 60 * s, top + 1370 * s), fill=255)
        d.polygon([(cx + sx * 20 * s, top + 1100 * s), (cx + sx * 240 * s, top + 1100 * s),
                   (cx + sx * 210 * s, top + 2050 * s), (cx + sx * 60 * s, top + 2050 * s)], fill=255)   # legs
    return m


def glowing_body(im, cx, top, s, k):
    m = body_mask(cx, top, s)
    # faint translucent fill + rim
    fill = Image.new('RGB', im.size, BLUE)
    im = Image.composite(fill, im, m.point(lambda v: int(v * (0.12 + 0.18 * k))))
    edge = m.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(7))
    g = Image.new('RGB', im.size, (0, 0, 0)); g.paste(CYAN, mask=edge)
    im = glow_add(im, g.filter(ImageFilter.GaussianBlur(18)), 0.9)
    im = glow_add(im, g, 0.7)
    if k > 0:
        # whole-body halo, face much brighter (cheeks + mouth)
        halo = Image.new('RGB', im.size, (0, 0, 0)); halo.paste(GOLD, mask=m)
        im = glow_add(im, halo.filter(ImageFilter.GaussianBlur(70)), 0.35 * k)
        f = Image.new('RGB', im.size, (0, 0, 0)); d = ImageDraw.Draw(f)
        hy = top + 160 * s
        d.ellipse((cx - 120 * s, hy - 150 * s, cx + 120 * s, hy + 150 * s), fill=(160, 120, 60))
        for sx in (-1, 1):
            d.ellipse((cx + sx * 65 * s - 55 * s, hy + 10 * s, cx + sx * 65 * s + 55 * s, hy + 100 * s), fill=WHITE)
        d.ellipse((cx - 50 * s, hy + 80 * s, cx + 50 * s, hy + 130 * s), fill=WHITE)
        im = glow_add(im, f.filter(ImageFilter.GaussianBlur(40 * s)), 1.0 * k)
        im = glow_add(im, f.filter(ImageFilter.GaussianBlur(120 * s)), 0.8 * k)
    return im


def plate_body(lit):
    return glowing_body(base(271), 720, 330, 1.0, 1.0 if lit else 0.0)


def plate_camera():
    im = base(272)
    im = glowing_body(im, 1000, 700, 0.62, 0.6)
    d = ImageDraw.Draw(im)
    # camera on a tripod, facing right
    for x0 in (260, 470):
        d.line((380, 1500, x0 - 80, 2100), fill=(70, 90, 120), width=14)
    d.line((380, 1500, 380, 2100), fill=(70, 90, 120), width=14)
    d.rounded_rectangle((170, 1220, 560, 1500), 30, fill=(40, 52, 76), outline=CYAN, width=6)
    d.rectangle((560, 1290, 690, 1430), fill=(50, 64, 92), outline=CYAN, width=6)
    d.ellipse((650, 1300, 730, 1420), fill=(10, 14, 30), outline=CYAN, width=6)
    # cooling fins
    for k in range(5): d.line((210 + k * 60, 1190, 210 + k * 60, 1225), fill=CYAN, width=8)
    # single photons flying from the figure to the lens
    rng = np.random.default_rng(7)
    g = Image.new('RGB', im.size, (0, 0, 0)); dg = ImageDraw.Draw(g)
    for _ in range(40):
        t = rng.random()
        x = 960 - 260 * t + rng.normal(0, 40); y = 900 + 450 * t + rng.normal(0, 60)
        dg.ellipse((x - 9, y - 9, x + 9, y + 9), fill=GOLD)
    im = glow_add(im, g.filter(ImageFilter.GaussianBlur(10)), 1.0); im = glow_add(im, g, 0.8)
    return im


def face(im, cx, cy, r, k):
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).ellipse((cx - r, cy - 1.2 * r, cx + r, cy + 1.2 * r), fill=255)
    g = Image.new('RGB', im.size, (0, 0, 0)); g.paste(GOLD, mask=m)
    im = glow_add(im, g.filter(ImageFilter.GaussianBlur(30 + 60 * k)), 0.25 + 0.9 * k)
    edge = m.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(5))
    e = Image.new('RGB', im.size, (0, 0, 0)); e.paste(CYAN, mask=edge)
    return glow_add(im, e, 0.9)


def plate_day():
    im = base(273)
    d = ImageDraw.Draw(im)
    d.arc((170, 500, 1270, 1600), 180, 360, fill=(60, 80, 120), width=10)       # sun's path
    for (a, lab) in ((205, '10 AM'), (315, '4 PM')):
        x = 720 + 550 * math.cos(math.radians(a)); y = 1050 + 550 * math.sin(math.radians(a))
        d.ellipse((x - 40, y - 40, x + 40, y + 40), fill=GOLD if lab == '4 PM' else (120, 110, 80))
    im = face(im, 400, 1700, 170, 0.15)
    im = face(im, 1040, 1700, 170, 1.0)
    return im


def paint(work):
    out = Path(work)
    for sub in ('body', 'cam', 'day'):
        (out / sub).mkdir(parents=True, exist_ok=True)
    plate_body(False).save(out / 'body/00.png'); plate_body(True).save(out / 'body/01.png')
    plate_camera().save(out / 'cam/00.png')
    plate_day().save(out / 'day/00.png')


def C(*keys, plates=3):
    out = []
    for t, x, y, h in keys:
        hw = h * 9 / 32 + 12
        out.append((t, min(max(x, hw), W - hw), min(max(y, h / 2 + 12), plates * PH - h / 2 - 12), h))
    return out


YEL = dict(font='AlfaSlabOne-400', paper=(255, 214, 40), ink=(20, 20, 20), tape=False)
EPISODE = dict(
    chapter='You Glow',
    title="Your Body Glows in the Dark. Your Eyes Just Can't See It. ✨ #shorts",
    description=("The human body gives off ultra-weak visible light – about 1,000 times fainter than the naked eye can see. "
                 "In a 2009 study, researchers in Japan filmed five healthy men in their 20s in total darkness with an "
                 "extremely sensitive cooled camera. Their faces glowed more than the rest of the body, brightest around "
                 "the cheeks and mouth. The glow was weakest in the morning and peaked around 4 p.m. The light is linked "
                 "to chemical (free-radical) reactions in the body's energy metabolism.\n"
                 "Sources: Kobayashi, Kikuchi & Okamura, 'Imaging of Ultraweak Spontaneous Photon Emission from Human Body "
                 "Displaying Diurnal Rhythm', PLoS ONE (2009); Live Science, 'Strange! Humans Glow in Visible Light' (2009).\n"
                 "Science story, not a challenge, not medical advice.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['human body glows', 'bioluminescence', 'ultraweak photon emission', 'body facts', 'human body',
          'science facts', 'weird science', 'science', 'shorts'],
    voice='af_heart',
    punch=0.06,
    lines=["Right now, you are glowing.",
           "But the light is about a thousand times too faint for your eyes.",
           "In two thousand nine, scientists in Japan filmed five men in total darkness with a super sensitive camera.",
           "Their faces glowed the most, especially the cheeks and around the mouth.",
           "The glow was weakest in the morning and peaked around four in the afternoon.",
           "It comes from chemical reactions in your cells as they turn food into energy."],
    gaps=[0.15, 0.35, 0.4, 0.35, 0.4, 0.45],
    display=[(1, 'thousand', '1,000'), (2, 'two thousand nine', '2009'), (4, 'four', '4')],
    plates=[dict(stages=['body/00.png', 'body/01.png'], show=[(0, 1), ('L1', 0), ('L1.end', 1)]),
            dict(stages=['cam/00.png']),
            dict(stages=['day/00.png'])],
    camera=C((0, 720, 1250, 2300), ('L0.end', 720, 1100, 1900),
             ('L1', 720, 1300, 2500), ('L1.end', 720, 1250, 2300),
             ('L2', 720, PH + 1350, 2400), ('L2.end', 720, PH + 1250, 2100),
             ('L3', 720, 700, 1300), ('L3.end', 720, 620, 1000),
             ('L4', 720, 2 * PH + 1250, 2450), ('L4.end', 900, 2 * PH + 1600, 1500),
             ('L5', 720, 1250, 2500), ('END', 720, 1100, 2000)),
    cards=[dict(at=0, until='L2', text="YOU GLOW", size=120, x=540, y=1380, rot=-3, **YEL)],
    caption=dict(y=0.9),
    stamps=[dict(at='L4:four', text="PEAK: 4 PM", size=90, color=(255, 214, 40), x=540, y=1450, rot=-6)],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Esus', 'Dm9'], dict(bright=(0.4, 0.6), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Am9'], dict(bright=(0.4, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L3', 'impact', dict(level=0.5))]),
)
