"""Percept Lab #013 — Stare Test #4: the lightbulb afterimage. An own, code-painted glowing bulb on pure black
pulses gently (16 cycled stages) while the viewer stares at a dark dot in its centre for ~20 s; then the screen
cuts to a pale wall with the same dot. Photoreceptors that adapted to the bright yellow glow respond less for a
moment, so a dark, bluish bulb shape seems to float on the wall: a negative afterimage (Britannica 'Afterimage';
Wikipedia 'Afterimage'). The pulse loop ends exactly at line 4 (show cues counted backwards from 'L4')."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1440, 2560
CX, CY, R = 720, 1120, 360          # bulb glass centre / radius; the fixation dot sits at (CX, CY)
N = 16


def bulb_mask():
    m = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(m)
    d.ellipse((CX - R, CY - R, CX + R, CY + R), fill=255)
    d.polygon([(CX - R * 0.78, CY + R * 0.62), (CX + R * 0.78, CY + R * 0.62),
               (CX + 150, CY + R + 150), (CX - 150, CY + R + 150)], fill=255)
    return m.filter(ImageFilter.GaussianBlur(2))


def bulb(phase):
    k = 0.5 + 0.5 * np.sin(2 * np.pi * phase)          # 0..1 pulse
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.hypot(xx - CX, (yy - CY) * 0.95)
    halo = np.exp(-np.clip(r - R * 0.8, 0, None) / (170 + 90 * k)) * (0.55 + 0.35 * k)
    rgb = np.stack([255 * halo, 205 * halo, 60 * halo], -1)
    m = np.asarray(bulb_mask()).astype(np.float32)[..., None] / 255
    core = np.clip(1.0 - r / (R * 1.6), 0, 1)[..., None]
    glass = np.array([255, 236, 120], np.float32) * (0.82 + 0.18 * k) + np.array([0, 19, 135]) * core ** 2
    rgb = rgb * (1 - m) + np.clip(glass, 0, 255) * m
    im = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), 'RGB')
    d = ImageDraw.Draw(im)
    # filament (thin, warm orange) + support wires
    d.line([(CX - 120, CY + 300), (CX - 70, CY + 60), (CX + 70, CY + 60), (CX + 120, CY + 300)], fill=(230, 120, 20), width=9)
    d.line([(CX - 70, CY + 60), (CX - 45, CY + 20), (CX - 20, CY + 60), (CX + 5, CY + 20), (CX + 30, CY + 60),
            (CX + 55, CY + 20), (CX + 70, CY + 60)], fill=(255, 140, 30), width=8)
    # screw base: bright metal bands (high contrast on black)
    top = CY + R + 150
    for i in range(5):
        y = top + i * 58
        w = 150 - i * 6
        d.rounded_rectangle((CX - w, y, CX + w, y + 46), 20, fill=(205, 210, 220) if i % 2 == 0 else (150, 156, 168))
    d.ellipse((CX - 60, top + 285, CX + 60, top + 345), fill=(70, 72, 80))
    # fixation dot
    d.ellipse((CX - 22, CY - 22, CX + 22, CY + 22), fill=(255, 255, 255))
    d.ellipse((CX - 14, CY - 14, CX + 14, CY + 14), fill=(10, 10, 10))
    return im


def wall():
    rng = np.random.default_rng(13)
    base = np.array([238, 235, 226], np.float32)
    n = rng.normal(0, 3, (H // 4, W // 4, 1)).repeat(4, 0).repeat(4, 1)
    im = Image.fromarray(np.clip(base + n, 0, 255).astype(np.uint8), 'RGB')
    d = ImageDraw.Draw(im)
    d.ellipse((CX - 14, CY - 14, CX + 14, CY + 14), fill=(10, 10, 10))
    return im


def paint(work):
    out = Path(work) / 'bulb'; out.mkdir(parents=True, exist_ok=True)
    for i in range(N):
        bulb(i / N).save(out / f'{i:02d}.png')
    wall().save(out / 'wall.png')


ST = [f'bulb/{i:02d}.png' for i in range(N)] + ['bulb/wall.png']
LOOP = [(f'L4-{k / 8:.4f}', (-k) % N) for k in range(1, 8 * 22)] + [('L4', N)]

EPISODE = dict(
    chapter='The Lightbulb Afterimage',
    title="Stare at This Lightbulb for 20 Seconds, Then Look at the Wall 💡 #shorts",
    description=("Stare Test #4. Keep your eyes on the dot in the glowing bulb for 20 seconds, then look at the pale "
                 "wall: a dark bulb seems to float there. It's a negative afterimage – the light-sensitive cells in "
                 "your eyes adapt to the bright yellow glow while you stare, so for a moment they respond less to that "
                 "light and you see a dark, bluish copy of the bulb. Blink and it fades.\n"
                 "Sources: Britannica 'Afterimage'; Wikipedia 'Afterimage'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['afterimage', 'optical illusion', 'stare test', 'lightbulb illusion', 'brain test', 'stare at the dot',
          'negative afterimage', 'perception'],
    voice='af_nicole',
    lines=["Stare at the dot on the bulb. Don't blink.",
           "Twenty seconds. Keep your eyes right on the dot.",
           "Your eyes are slowly getting tired of this light.",
           "Almost there. Keep staring.",
           "Now look at the wall. A dark bulb is floating there, right?",
           "Your eyes got tired of the bright light. Blink. It's gone. Now look again."],
    gaps=[0.15, 1.5, 2.5, 3.0, 2.2, 1.0],
    display=[(1, 'twenty', '20')],
    fade=0, bg=(0, 0, 0), tail=1.4, cache=30,
    plates=[dict(stages=ST, show=LOOP)],
    camera=[(0, 720, 1280, 2560), ('END', 720, 1280, 2560)],
    cards=[dict(at=0, until='L1', text='STARE TEST #4', font='AlfaSlabOne-400', size=84, paper=(255, 255, 255),
                ink=(20, 20, 20), tape=False, x=540, y=1580, rot=-2)],
    counter=dict(start=0.3, full='L4-0.2', until='L4', n=20, fmt='{n}s', x=540, y=200, rot=-3, size=120),
    stamps=[dict(at='L5:blink', text='IT WAS NEVER THERE', size=64, color=(220, 30, 30), x=540, y=260, rot=-5)],
    caption=dict(y=0.86),
    music=dict(sections=[(0, 'L4', ['Am9', 'Esus'], dict(bright=(0.15, 0.3), ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.5, 0.3), gain=(1, 0.0), plucks=0.4))],
               events=[('L4', 'chime', dict(f=880.0))]),
)
