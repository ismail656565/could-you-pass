"""HiddenFrontlines #017 — B tiny animal vs. giant threat: Cher Ami, the wounded messenger pigeon of the Lost Battalion
(painted smoky sky + forest ravine + the note, numpy + Pillow). Facts (Britannica 'Cher Ami'; History.com 'The Heroic
Pigeons of World War I / Cher Ami'; U.S. Army army.mil 'Animals in War and Peace: Signal Corps pigeon recognition'):
October 1918, Argonne Forest; about 550 men of the 77th Division ("Lost Battalion") cut off; on 4 October American
artillery shelled their own position; the pigeon Cher Ami carried the note "Our own artillery is dropping a barrage
directly on us. For heaven's sake, stop it."; shot down, it flew on with a chest wound, a blinded eye and a shattered
leg (later amputated), about 25 miles; the barrage stopped; History.com credits the rescue with 194 survivors ("nearly
200"); France awarded it the Croix de Guerre; preserved at the Smithsonian. Flight time differs by source -> left out.
Generic soldiers in back view, no insignia, no gore (no blood)."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1440, 2560
FD = Path(__file__).resolve().parents[4] / 'fonts'
GREY, WHITE, DARK = (150, 156, 170), (236, 236, 240), (40, 40, 48)


def F(name, px):
    return ImageFont.truetype(str(FD / name), px)


def pigeon(d, cx, cy, s, eye_closed=True):
    """flying pigeon seen from the side, wings up, facing right"""
    E = lambda x, y, rx, ry, c: d.ellipse((cx + (x - rx) * s, cy + (y - ry) * s, cx + (x + rx) * s, cy + (y + ry) * s), fill=c)
    d.polygon([(cx - 60 * s, cy - 10 * s), (cx - 320 * s, cy - 380 * s), (cx - 120 * s, cy - 420 * s),
               (cx + 60 * s, cy - 30 * s)], fill=(120, 126, 142))                                   # far wing
    d.polygon([(cx - 170 * s, cy + 10 * s), (cx - 330 * s, cy + 70 * s), (cx - 330 * s, cy - 30 * s)], fill=(90, 94, 108))  # tail
    E(0, 0, 190, 95, GREY)                                                                           # body
    E(40, 30, 120, 70, (176, 180, 192))                                                              # chest
    E(170, -70, 80, 74, (110, 116, 132))                                                             # head
    E(130, -20, 60, 40, (110, 150, 130))                                                             # green neck sheen
    d.polygon([(cx + 240 * s, cy - 80 * s), (cx + 300 * s, cy - 62 * s), (cx + 240 * s, cy - 52 * s)], fill=(60, 50, 50))  # beak
    if eye_closed:
        d.line([(cx + 180 * s, cy - 88 * s), (cx + 214 * s, cy - 88 * s)], fill=DARK, width=max(3, int(8 * s)))
    else:
        E(196, -88, 14, 14, (230, 120, 40)); E(196, -88, 6, 6, DARK)
    d.polygon([(cx + 20 * s, cy - 40 * s), (cx - 180 * s, cy - 470 * s), (cx + 40 * s, cy - 500 * s),
               (cx + 140 * s, cy - 40 * s)], fill=(196, 200, 212))                                  # near wing
    for k in range(4):                                                                               # feather lines
        d.line([(cx + (60 + k * 22) * s, cy - 60 * s), (cx + (-110 + k * 40) * s, cy - (440 - k * 12) * s)],
               fill=(160, 164, 180), width=max(2, int(5 * s)))
    d.line([(cx - 10 * s, cy + 80 * s), (cx - 60 * s, cy + 170 * s)], fill=(200, 90, 80), width=max(4, int(12 * s)))  # good leg
    d.line([(cx + 40 * s, cy + 80 * s), (cx + 50 * s, cy + 120 * s)], fill=(200, 90, 80), width=max(4, int(12 * s)))  # hurt leg stub
    d.rounded_rectangle((cx - 90 * s, cy + 120 * s, cx - 30 * s, cy + 190 * s), int(10 * s), fill=(214, 200, 150))  # message tube


def sky_plate():
    rng = np.random.default_rng(17)
    y = np.linspace(0, 1, H)[:, None]
    top, low = np.array([70, 64, 66]), np.array([200, 140, 90])
    sky = top + (low - top) * np.clip(y / 0.9, 0, 1)
    im = Image.fromarray(np.repeat(sky[:, None, :], W, axis=1).astype(np.uint8)).convert('RGBA')
    sm = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sm)
    for _ in range(40):                                                                              # smoke clouds
        x, yy, r = rng.uniform(-100, W + 100), rng.uniform(900, 2500), rng.uniform(120, 300)
        g = int(rng.uniform(40, 90))
        ds.ellipse((x - r, yy - r * 0.7, x + r, yy + r * 0.7), fill=(g, g, g + 6, 170))
    im.alpha_composite(sm.filter(ImageFilter.GaussianBlur(30)))
    fl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); df = ImageDraw.Draw(fl)
    for x, yy in ((260, 2050), (1180, 1900), (760, 2350)):                                           # distant shell bursts
        df.ellipse((x - 150, yy - 150, x + 150, yy + 150), fill=(255, 190, 90, 150))
    im.alpha_composite(fl.filter(ImageFilter.GaussianBlur(50)))
    d = ImageDraw.Draw(im)
    d.polygon([(0, 2300)] + [(x, 2230 - 60 * np.sin(x / 140)) for x in range(0, W + 1, 40)] + [(W, H), (0, H)], fill=(30, 30, 30))
    for x in range(20, W, 110):                                                                      # broken tree stumps
        h = rng.uniform(80, 260); d.rectangle((x, 2240 - h, x + 22, 2300), fill=(26, 26, 26))
    pigeon(d, 720, 1240, 1.25)
    return im


def ravine_plate():
    rng = np.random.default_rng(5)
    im = Image.new('RGB', (W, H), (46, 56, 44)).convert('RGBA'); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 900), fill=(120, 116, 104))
    for _ in range(30):                                                                              # dense trees
        x = rng.uniform(-50, W + 50); h = rng.uniform(700, 1300)
        d.rectangle((x, 900 - h * 0.4, x + 34, 1700), fill=(36, 40, 32))
        d.ellipse((x - 160, 900 - h * 0.55, x + 190, 900 - h * 0.1), fill=(52, 66, 44))
    d.polygon([(0, 1500), (420, 1700), (1020, 1700), (W, 1500), (W, H), (0, H)], fill=(70, 60, 44))   # ravine floor
    for px in range(140, 1340, 120):                                                                  # trapped men, back view
        top = 1820 + rng.uniform(-30, 40)
        d.rounded_rectangle((px, top + 80, px + 84, top + 330), 26, fill=(34, 34, 30))
        d.ellipse((px + 10, top + 10, px + 74, top + 90), fill=(34, 34, 30))
        d.ellipse((px - 6, top, px + 90, top + 44), fill=(50, 54, 44))                               # helmets
    for x, yy in ((330, 700), (1050, 540), (720, 860)):                                              # incoming shells (glow only)
        g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((x - 140, yy - 140, x + 140, yy + 140), fill=(255, 170, 70, 170))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(45)))
    d = ImageDraw.Draw(im)
    for x, yy in ((330, 700), (1050, 540), (720, 860)):
        d.line([(x, yy), (x - 120, yy - 360)], fill=(255, 220, 160), width=6)
    return im


def note_plate():
    im = Image.new('RGB', (W, H), (60, 52, 44)).convert('RGBA'); d = ImageDraw.Draw(im)
    d.rounded_rectangle((120, 560, 1320, 1900), 20, fill=(238, 228, 200))
    for k in range(18): d.line([(170, 660 + k * 66), (1270, 660 + k * 66)], fill=(200, 190, 166), width=3)
    f = F('Kalam-700.woff', 92)
    for k, txt in enumerate(['Our own artillery', 'is dropping a barrage', 'directly on us.', 'For heaven\'s sake,', 'stop it.']):
        d.text((200, 760 + k * 190), txt, font=f, fill=(34, 40, 80))
    pigeon(d, 1120, 2080, 0.42, eye_closed=False)
    return im


def paint(work):
    out = Path(work)
    for sub in ('sky', 'ravine', 'note'): (out / sub).mkdir(parents=True, exist_ok=True)
    sky_plate().convert('RGB').save(out / 'sky' / '00_sky.png')
    ravine_plate().convert('RGB').save(out / 'ravine' / '00_ravine.png')
    note_plate().convert('RGB').save(out / 'note' / '00_note.png')


PH = 2560
EPISODE = dict(
    chapter='The Wounded Messenger',
    title="The Wounded Pigeon Who Stopped an Artillery Barrage #shorts",
    description=("October 1918, Argonne Forest. About 550 American soldiers of the 'Lost Battalion' were cut off – and "
                 "their own artillery was shelling them. Their last hope was a homing pigeon called Cher Ami, carrying the "
                 "note: 'Our own artillery is dropping a barrage directly on us. For heaven's sake, stop it.' Shot down, "
                 "the pigeon took off again with a chest wound, a blinded eye and a shattered leg, and flew about 25 "
                 "miles. The message got through and the barrage stopped. Nearly 200 men of the battalion survived. "
                 "France awarded Cher Ami the Croix de Guerre; the bird is preserved at the Smithsonian.\n"
                 "Sources: Britannica 'Cher Ami'; History.com 'Cher Ami'; U.S. Army (army.mil) 'Animals in War and "
                 "Peace: Signal Corps pigeon recognition'.\n\n"
                 "Illustrations painted with code (no photos), narration is synthetic."),
    tags=['cher ami', 'cher ami pigeon', 'lost battalion', 'ww1 pigeon', 'messenger pigeon', 'animals in war',
          'ww1 stories', 'military history', 'war animals'],
    voice='am_michael',
    say={'Cher Ami': 'Share Ah-mee'},
    lines=["A tiny pigeon flew straight through enemy fire.",
           "Shot in the chest, blind in one eye, one leg shattered. It kept flying.",
           "Behind it, hundreds of soldiers were trapped, and their own artillery was shelling them.",
           "The note on its leg said: for heaven's sake, stop it.",
           "About twenty-five miles later, the message got through. The shelling stopped.",
           "The pigeon was called Cher Ami. In the Argonne Forest, nearly two hundred trapped men made it out alive."],
    gaps=[0.15, 0.35, 0.4, 0.4, 0.4, 0.4],
    display=[(4, 'twenty-five', '25'), (5, 'two', '200'),
             (5, 'hundred', '')],
    plates=[dict(stages=['sky/00_sky.png']), dict(stages=['ravine/00_ravine.png']), dict(stages=['note/00_note.png'])],
    camera=[(0, 760, 1180, 1900), ('L0.end', 760, 1150, 1700), ('L1', 820, 1120, 1500), ('L1.end', 720, 1250, 2300),
            ('L2', 720, PH + 1500, 2300), ('L2.end', 720, PH + 1450, 2000),
            ('L3', 720, 2 * PH + 1280, 2560), ('L3.end', 720, 2 * PH + 1280, 2500),
            ('L4', 720, 1280, 2500), ('L5', 720, 1280, 2400), ('END', 760, 1200, 1900)],
    cards=[dict(at=0, until='L1-0.2', text='SHOT. STILL FLYING.', font='AlfaSlabOne-400', size=88, paper=(255, 255, 255),
                ink=(20, 20, 20), tape=False, x=540, y=330, rot=-2)],
    caption=dict(y=0.88),
    stamps=[dict(at='L4:The#2', text='IT WORKED', size=110, color=(170, 30, 24), x=540, y=380, rot=-7, until='L5:Nearly')],
    music=dict(sections=[(0, 'L2', ['Dm9', 'Am9'], dict(bright=(0.25, 0.4), pulse=True, ticks=True)),
                         ('L2', 'L4', ['Esus', 'Dm9'], dict(bright=(0.4, 0.55), pulse=True, ticks=True)),
                         ('L4', 'END', ['Fmaj7', 'Cmaj9'], dict(bright=(0.45, 0.3), gain=(1, 0.0)))],
               events=[('L4:The#2', 'impact', dict(level=0.5))]),
)
