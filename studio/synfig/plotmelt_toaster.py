"""PlotMelt-Testszene mit Synfig: „My Toaster Burns One Word Into My Toast“ (≈ 20 s, 1080×1920).

Neu gegenüber gen_walker.py:
- dicke Tinten-Umrisse (PlotMelt-Stil „inked cartoon“)
- Kokoro-Stimme (am_puck) + Mundbewegung aus der Lautstärke der Stimme (pro Frame)
- Kamera = animierte Wurzelgruppe (Zoom/Schwenk), Ereignisse an die Satzanfänge gekoppelt
- Text-Layer (Toast-Wörter), Pop-Sound selbst erzeugt

Aufruf: python studio/synfig/plotmelt_toaster.py <workdir>   (braucht synfig, ffmpeg, kokoro-onnx)
"""
import json, math, subprocess, sys
from pathlib import Path

import numpy as np, soundfile as sf

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / 'engine'))
from gen_walker import lin, vec, anim, circle, rect, group  # noqa: E402

FPS = 24
LINES = ["Every morning, my toaster burns one word into my bread.",
         "Monday: Hello.",
         "Tuesday: Behind.",
         "So I turned around.",
         "A tiny kitchen spirit was hiding behind the bread box.",
         "He just wanted to say good morning.",
         "Next morning, my toast said: Thanks."]
GAP_AFTER = [0.5, 0.6, 0.9, 1.1, 0.5, 0.9, 1.6]   # Pausen nach jeder Zeile (Aktion/Reaktion)
LEAD = 0.5

INK = '#141414'
OW = 0.09  # Umrissbreite


def oc(x, y, r, color, d='c'):
    return [circle(x, y, r + OW, INK, d + '-ink'), circle(x, y, r, color, d)]


def orr(x1, y1, x2, y2, color, d='r'):
    return [rect(min(x1, x2) - OW, max(y1, y2) + OW, max(x1, x2) + OW, min(y1, y2) - OW, INK, d + '-ink'),
            rect(x1, y1, x2, y2, color, d)]


def ocap(x1, y1, x2, y2, color, d='cap'):
    """abgerundetes Rechteck (Ecken = Kreise), mit Umriss"""
    r = min(abs(x2 - x1), abs(y2 - y1)) * 0.22
    lo_x, hi_x, lo_y, hi_y = min(x1, x2), max(x1, x2), min(y1, y2), max(y1, y2)
    corners = [(lo_x + r, lo_y + r), (hi_x - r, lo_y + r), (lo_x + r, hi_y - r), (hi_x - r, hi_y - r)]
    ink = [rect(lo_x - OW, hi_y - r, hi_x + OW, lo_y + r, INK, d), rect(lo_x + r, hi_y + OW, hi_x - r, lo_y - OW, INK, d)]
    ink += [circle(cx, cy, r + OW, INK, d) for cx, cy in corners]
    fill = [rect(lo_x, hi_y - r, hi_x, lo_y + r, color, d), rect(lo_x + r, hi_y, hi_x - r, lo_y, color, d)]
    fill += [circle(cx, cy, r, color, d) for cx, cy in corners]
    return ink + fill


def text(s, x, y, size, color=INK, d='text'):
    return (f'<layer type="text" active="true" version="0.3" desc="{d}">'
            f'<param name="text"><string>{s}</string></param><param name="color">{lin(color)}</param>'
            f'<param name="family"><string>Sans</string></param><param name="style"><integer value="0"/></param>'
            f'<param name="weight"><integer value="900"/></param><param name="compress"><real value="1"/></param>'
            f'<param name="vcompress"><real value="1"/></param><param name="size">{vec(size, size)}</param>'
            f'<param name="orient">{vec(0.5, 0.5)}</param><param name="origin">{vec(x, y)}</param></layer>')


def amount(keys):
    """Sichtbarkeit einer Gruppe über die Zeit: keys [(t, 0/1)] -> eigener <param name="amount">"""
    return anim('real', keys)


def vis_group(desc, inner, keys, **kw):
    g = group(desc, inner, **kw)
    return g.replace('<param name="amount"><real value="1"/></param>',
                     f'<param name="amount">{amount(keys)}</param>', 1)


def step(keys):
    """harte Schnitte: für jedes (t, v) einen Haltepunkt kurz davor"""
    out, prev = [], None
    for t, v in keys:
        if prev is not None:
            out.append((max(0, t - 0.01), prev))
        out.append((t, v)); prev = v
    return out


def narrate(work):
    import voice
    vo = work / 'vo'
    man = voice.synth(LINES, vo, 'am_puck', speed=1.0)
    sr = sf.info(man[0]['file']).samplerate
    t, starts, chunks = LEAD, [], [np.zeros(int(LEAD * sr), dtype='float32')]
    for m, gap in zip(man, GAP_AFTER):
        a, _ = sf.read(m['file'], dtype='float32')
        starts.append(t)
        chunks += [a, np.zeros(int(gap * sr), dtype='float32')]
        t += len(a) / sr + gap
    audio = np.concatenate(chunks)
    return audio, sr, starts, [m['dur'] for m in man], len(audio) / sr


def mouth_keys(audio, sr, dur):
    hop = sr // FPS
    rms = np.array([np.sqrt(np.mean(audio[i:i + hop] ** 2)) for i in range(0, len(audio) - hop, hop)])
    ref = np.percentile(rms[rms > 1e-4], 90) if (rms > 1e-4).any() else 1
    keys, last = [], None
    for f, v in enumerate(rms):
        o = 0.12 if v < ref * 0.08 else min(1.0, 0.3 + 0.9 * v / ref)
        o = round(o, 2)
        if o != last:
            keys.append((f / FPS, (1, o))); last = o
    keys.append((dur, (1, 0.12)))
    return keys


def pop_sfx(sr, at, total):
    out = np.zeros(int(total * sr), dtype='float32')
    n = int(0.12 * sr); tt = np.arange(n) / sr
    blip = (np.sin(2 * np.pi * (900 - 2500 * tt) * tt) * np.exp(-tt * 28) * 0.35).astype('float32')
    ding = (np.sin(2 * np.pi * 1320 * np.arange(int(0.5 * sr)) / sr) * np.exp(-np.arange(int(0.5 * sr)) / sr * 7) * 0.18).astype('float32')
    for a in at:
        i = int(a * sr)
        out[i:i + n] += blip[:len(out[i:i + n])]
        j = i + int(0.05 * sr)
        out[j:j + len(ding)] += ding[:len(out[j:j + len(ding)])]
    return out


def build(starts, durs, total, mkeys):
    W, H, ux = 1080, 1920, 4.5
    uy = ux * H / W
    S = starts
    t_hello, t_behind, t_turn, t_spirit, t_thanks = S[1] - 0.25, S[2] - 0.25, S[3] + 0.4, S[4] + 0.2, S[6] + durs[6] - 0.5
    CAB, WALL, TILE, COUNTER, TOP = '#2f6f8f', '#bfe3d0', '#a9d4bf', '#8a5a2b', '#c98b4a'
    SKIN, SWEATER, PANTS, CAP, HAIR = '#f6d7b0', '#e0a82e', '#2b3a67', '#1f7a6d', '#c0521e'
    TOASTER, BREAD, TOAST = '#d9412b', '#b9824a', '#e9b97a'
    cty = -2.4  # Arbeitsplatte (Oberkante)

    world = []
    world.append(rect(-12, 12, 12, -12, WALL, 'wall'))
    world += [rect(-12, y + 0.04, 12, y - 0.04, TILE, 'tile') for y in np.arange(cty + 0.9, 6, 0.9)]
    world += [rect(x - 0.04, 6, x + 0.04, cty, TILE, 'tile') for x in np.arange(-11, 12, 0.9)]
    world += orr(-12, 7.6, 12, 5.6, CAB, 'cabinet')
    world += orr(-12, cty, 12, cty - 0.5, TOP, 'countertop')
    world += orr(-12, cty - 0.5, 12, -12, COUNTER, 'counter')

    # Toaster links
    tx, ty = -1.9, cty
    toasts = []
    for word, t_up, t_down in (('HELLO', t_hello, t_hello + 2.3), ('BEHIND', t_behind, t_behind + 2.0),
                               ('THANKS', t_thanks, total + 1)):
        pop = anim('vector', [(0, (0, 0)), (t_up - 0.01, (0, 0)), (t_up + 0.12, (0, 1.35)), (t_up + 0.2, (0, 1.2)),
                              (t_down, (0, 1.2)), (t_down + 0.15, (0, 0))])
        slice_ = ocap(-0.95, 0, 0.95, 1.7, TOAST, 'toast') + orr(-0.75, 0.2, 0.75, 1.45, '#f6d6a3', 'crumb')
        slice_.append(text(word, 0, 0.85, 0.27, '#5a2a0a', 'word'))
        toasts.append(vis_group('toast-' + word, [group('pop', slice_, offset=pop)],
                                step([(0, 0), (t_up - 0.02, 1), (t_down + 0.2, 0)])))
    world += [group('toastslot', toasts, offset=(tx, ty + 0.9))]
    world += ocap(tx - 1.5, ty, tx + 1.5, ty + 2.2, TOASTER, 'toaster')
    world += orr(tx - 1.0, ty + 2.2, tx + 1.0, ty + 2.05, INK, 'slot')
    world += orr(tx + 1.5, ty + 1.3, tx + 1.85, ty + 1.05, '#888888', 'lever')
    world.append(rect(tx - 1.1, ty + 1.8, tx - 0.7, ty + 0.5, '#f08a74', 'shine'))

    # Brotkasten rechts mit Geist dahinter
    bx = 3.2
    peek = anim('vector', [(0, (0, -0.8)), (t_spirit - 0.01, (0, -0.8)), (t_spirit + 0.45, (0, 0.95)),
                           (t_spirit + 0.6, (0, 0.8)), (total, (0, 0.8))])
    wavey = anim('angle', [(0, 0)] + [(t_spirit + 0.8 + i * 0.22, 35 if i % 2 else -10) for i in range(14)])
    spirit = oc(0, 0, 0.6, '#eaf6ff', 'spiritbody') + [
        group('sprout', ocap(-0.06, 0, 0.06, 0.45, '#3f9b4b', 'stem') + oc(0.18, 0.5, 0.17, '#57c46a', 'leaf'), offset=(0, 0.5)),
        circle(-0.2, 0.08, 0.09, INK, 'eye'), circle(0.2, 0.08, 0.09, INK, 'eye'),
        circle(-0.33, -0.12, 0.08, '#ffb3c1', 'blush'), circle(0.33, -0.12, 0.08, '#ffb3c1', 'blush'),
        group('smile', [circle(0, 0, 0.1, INK, 'm')], offset=(0, -0.15), scale=(1.4, 0.6)),
        group('arm', ocap(-0.07, -0.35, 0.07, 0, '#eaf6ff', 'arm'), offset=(0.55, 0.0), angle=wavey)]
    world.append(group('spiritpos', [group('spirit', spirit, offset=peek)], offset=(bx, cty + 1.4)))
    world += ocap(bx - 1.4, cty, bx + 1.4, cty + 1.9, BREAD, 'breadbox')
    world += orr(bx - 1.2, cty + 1.5, bx + 1.2, cty + 1.35, '#8f5f31', 'lid')
    world.append(text('BREAD', bx, cty + 0.8, 0.38, '#fff2d6', 'label'))
    # Figur (vorne, Mitte-rechts), schaut zum Toaster; dreht sich zum Brotkasten
    px, foot = 0.9, -7.0
    me = []
    for x in (-0.3, 0.3):
        me += [group('leg', ocap(-0.22, -2.0, 0.22, 0, PANTS, 'leg') + oc(0.15, -2.05, 0.32, '#6b3e1f', 'shoe'), offset=(x, foot + 2.2))]
    me += ocap(-0.95, foot + 2.1, 0.95, foot + 4.0, SWEATER, 'sweater')
    arm_up = anim('angle', [(0, -10), (t_behind + 0.1, -10), (t_behind + 0.3, 40), (t_turn, 40), (t_turn + 0.3, -10),
                            (t_spirit + 1.2, -10), (t_spirit + 1.5, 140), (t_spirit + 1.8, 115), (t_spirit + 2.1, 140),
                            (t_spirit + 2.4, 115), (t_spirit + 2.7, -10)])
    me.append(group('arm', ocap(-0.17, -1.4, 0.17, 0, SWEATER, 'arm') + oc(0, -1.5, 0.25, SKIN, 'hand'),
                    offset=(-0.8, foot + 3.7), angle=arm_up))
    eyes_big = anim('vector', [(0, (1, 1)), (t_hello, (1, 1)), (t_hello + 0.1, (1.3, 1.3)), (t_hello + 1.0, (1, 1)),
                               (t_behind, (1, 1)), (t_behind + 0.1, (1.45, 1.45)), (t_spirit + 0.5, (1.45, 1.45)),
                               (t_spirit + 0.7, (1, 1)), (t_thanks, (1, 1)), (t_thanks + 0.1, (1.3, 1.3))])
    head = oc(-0.75, 0.5, 0.33, HAIR, 'hair') + oc(0.75, 0.45, 0.3, HAIR, 'hair')
    head += [group('faceoval', oc(0, 0, 0.95, SKIN, 'face'), scale=(0.92, 1.08))]
    head += [group('cap', oc(0, 0, 0.95, CAP, 'capdome'), offset=(0, 0.78), scale=(0.95, 0.45))]
    head += orr(-1.3, 0.72, 0.2, 0.55, CAP, 'brim')
    for ex in (-0.35, 0.3):
        head += [group('eye', oc(0, 0, 0.2, '#ffffff', 'white') + [circle(-0.06, 0, 0.1, INK, 'pupil')],
                       offset=(ex, 0.12), scale=eyes_big)]
    head += oc(-0.12, -0.22, 0.18, '#e8b48c', 'nose')
    head += [group('mouth', oc(0, 0, 0.22, '#7a1f12', 'mouth') + [circle(0, -0.1, 0.1, '#e0606a', 'tongue')],
                   offset=(-0.05, -0.62), scale=anim('vector', mkeys))]
    me.append(group('head', head, offset=(0, foot + 5.05)))
    flip = anim('vector', [(0, (1, 1)), (t_turn, (1, 1)), (t_turn + 0.12, (0.2, 1.05)), (t_turn + 0.24, (-1, 1)),
                           (total, (-1, 1))])
    jump = anim('vector', [(0, (px, 0)), (t_behind, (px, 0)), (t_behind + 0.12, (px, 0.45)), (t_behind + 0.3, (px, 0)),
                           (total, (px, 0))])
    world.append(group('me-pos', [group('me', me, scale=flip)], offset=jump))

    # Kamera: Totale -> Toast-Close-up -> Totale -> Brotkasten -> Toast
    def cam(z, x, y):
        return (z, (-x * z, -y * z))
    shots = [(0, cam(1.0, 0.2, -1.6)), (t_hello - 0.1, cam(1.0, 0.2, -1.6)), (t_hello + 0.35, cam(2.1, tx, cty + 2.3)),
             (t_behind + 1.8, cam(2.1, tx, cty + 2.3)), (t_turn - 0.3, cam(1.0, 0.2, -1.6)),
             (t_spirit - 0.1, cam(1.0, 0.2, -1.6)), (t_spirit + 0.5, cam(2.0, bx - 0.4, cty + 1.6)),
             (S[5] + durs[5] + 0.4, cam(2.0, bx - 0.4, cty + 1.6)), (t_thanks - 0.2, cam(1.2, -0.6, -1.0)),
             (t_thanks + 0.3, cam(2.3, tx, cty + 2.4)), (total, cam(2.4, tx, cty + 2.4))]
    zoom = anim('vector', [(t, (z, z)) for t, (z, _) in shots])
    pan = anim('vector', [(t, o) for t, (_, o) in shots])
    root = group('camera-pan', [group('camera-zoom', world, scale=zoom)], offset=pan)

    return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<canvas version="1.2" width="{W}" height="{H}" xres="2834.645669" yres="2834.645669" '
            f'gamma-r="2.2" gamma-g="2.2" gamma-b="2.2" view-box="{-ux} {uy} {ux} {-uy}" antialias="1" '
            f'fps="{FPS}" begin-time="0f" end-time="{int(total * FPS)}f" bgcolor="0.5 0.5 0.5 1.0">'
            f'<name>plotmelt toaster test</name>{root}</canvas>\n'), [t_hello, t_behind, t_thanks]


def main(work):
    work = Path(work); work.mkdir(parents=True, exist_ok=True)
    audio, sr, starts, durs, total = narrate(work)
    sif, pops = build(starts, durs, total, mouth_keys(audio, sr, total))
    (work / 'scene.sif').write_text(sif, encoding='utf-8')
    mix = audio[:int(total * sr)] + pop_sfx(sr, [p + 0.0 for p in pops], total)[:len(audio)]
    sf.write(work / 'audio.wav', np.clip(mix, -1, 1), sr)
    fr = work / 'frames'; fr.mkdir(exist_ok=True)
    subprocess.run(['synfig', str(work / 'scene.sif'), '-t', 'png', '-o', str(fr / 'f.png')], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    out = work / 'plotmelt-toaster-test.mp4'
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-framerate', str(FPS), '-i', str(fr / 'f.%04d.png'),
                    '-i', str(work / 'audio.wav'), '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20',
                    '-c:a', 'aac', '-b:a', '160k', '-shortest', str(out)], check=True)
    print(json.dumps(dict(total=round(total, 2), starts=[round(s, 2) for s in starts], out=str(out))))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'plotmelt_work')
