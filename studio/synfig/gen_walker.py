"""Synfig-Test: erzeugt per Code eine .sif-Datei (eigene Cartoonfigur läuft, bleibt stehen, winkt).

Aufruf:  python studio/synfig/gen_walker.py out.sif [--landscape]
Render:  synfig out.sif -t png -o frames/f.png  &&  ffmpeg -framerate 24 -i frames/f.%04d.png ...
Synfig 1.5 (apt install synfig) rendert headless – läuft auch auf GitHub-Actions-Runnern (ubuntu-24.04).
"""
import sys

FPS = 24
DUR = 5.0
WAVE_FROM = 2.6  # ab hier bleibt die Figur stehen und winkt


def lin(c):  # sRGB-Hex -> Synfig-Farbe (linear, Gamma 2.2)
    c = c.lstrip('#')
    r, g, b = (int(c[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return f'<color><r>{r**2.2:.6f}</r><g>{g**2.2:.6f}</g><b>{b**2.2:.6f}</b><a>1.000000</a></color>'


def vec(x, y):
    return f'<vector><x>{x:.6f}</x><y>{y:.6f}</y></vector>'


def anim(kind, keys):
    """keys = [(t, value)], value = Zahl (angle/real) oder (x, y) (vector)"""
    wps = []
    for t, v in keys:
        if kind == 'vector':
            val = vec(*v)
        else:
            val = f'<{kind} value="{v:.6f}"/>'
        wps.append(f'<waypoint time="{t:.6f}s" before="clamped" after="clamped">{val}</waypoint>')
    return f'<animated type="{kind}">{"".join(wps)}</animated>'


def common(z=0):
    return ('<param name="z_depth"><real value="0"/></param>'
            '<param name="amount"><real value="1"/></param>'
            '<param name="blend_method"><integer value="0"/></param>')


def circle(x, y, r, color, desc='circle'):
    return (f'<layer type="circle" active="true" version="0.2" desc="{desc}">{common()}'
            f'<param name="color">{lin(color)}</param>'
            f'<param name="radius"><real value="{r:.6f}"/></param>'
            f'<param name="feather"><real value="0"/></param>'
            f'<param name="origin">{vec(x, y)}</param>'
            f'<param name="invert"><bool value="false"/></param></layer>')


def rect(x1, y1, x2, y2, color, desc='rect'):
    return (f'<layer type="rectangle" active="true" version="0.2" desc="{desc}">{common()}'
            f'<param name="color">{lin(color)}</param>'
            f'<param name="point1">{vec(x1, y1)}</param>'
            f'<param name="point2">{vec(x2, y2)}</param>'
            f'<param name="expand"><real value="0"/></param>'
            f'<param name="invert"><bool value="false"/></param></layer>')


def capsule(length, width, color, desc):
    """senkrechte Gliedmaße, hängt vom Gelenk (0,0) nach unten (−y)"""
    w = width / 2
    return [rect(-w, 0, w, -length, color, desc), circle(0, 0, w, color, desc + '-top'),
            circle(0, -length, w, color, desc + '-end')]


def group(desc, inner, offset=(0, 0), angle=0.0, scale=(1, 1)):
    """inner: Layer-XML (von unten nach oben; in .sif liegt der letzte Layer oben)"""
    off = offset if isinstance(offset, str) else vec(*offset)
    ang = angle if isinstance(angle, str) else f'<angle value="{angle:.6f}"/>'
    sc = scale if isinstance(scale, str) else vec(*scale)
    layers = ''.join(inner)
    return (f'<layer type="group" active="true" version="0.3" desc="{desc}">{common()}'
            f'<param name="origin">{vec(0, 0)}</param>'
            f'<param name="transformation"><composite type="transformation">'
            f'<offset>{off}</offset><angle>{ang}</angle><skew_angle><angle value="0"/></skew_angle>'
            f'<scale>{sc}</scale></composite></param>'
            f'<param name="canvas"><canvas>{layers}</canvas></param>'
            f'<param name="time_offset"><time value="0s"/></param>'
            f'<param name="children_lock"><bool value="true"/></param>'
            f'<param name="outline_grow"><real value="0"/></param>'
            f'<param name="z_range"><bool value="false"/></param>'
            f'<param name="z_range_position"><real value="0"/></param>'
            f'<param name="z_range_depth"><real value="0"/></param>'
            f'<param name="z_range_blur"><real value="0"/></param></layer>')


def swing(amp, phase=0.0, period=0.6, rest=0.0, until=WAVE_FROM, step=None):
    """Pendel-Keyframes bis `until`, dann Ruhewinkel"""
    step = step or period / 4
    keys, t = [], 0.0
    import math
    while t <= until + 1e-6:
        keys.append((t, amp * math.sin(2 * math.pi * (t / period) + phase)))
        t += step
    keys.append((until + 0.25, rest))
    return keys


def build(landscape=False):
    W, H = (1920, 1080) if landscape else (1080, 1920)
    ux = 8.0 if landscape else 4.5
    uy = ux * H / W
    INK, CREAM, SKIN = '#1b1b1b', '#f3e6c4', '#f6d7b0'
    ground_y = -3.2 if not landscape else -2.6

    L = []  # von unten (Hintergrund) nach oben
    L.append(rect(-ux, uy, ux, -uy, CREAM, 'bg'))
    L.append(rect(-ux, ground_y, ux, -uy, '#e2cf9f', 'ground'))
    # Boden-Striche scrollen nach links, solange die Figur läuft
    ticks = [rect(i * 1.6 - 0.35, ground_y - 0.35, i * 1.6 + 0.35, ground_y - 0.45, '#b99c5c', f'tick{i}')
             for i in range(-12, 13)]
    L.append(group('ticks', ticks, offset=anim('vector', [(0, (0, 0)), (WAVE_FROM, (-1.6 * 5, 0)),
                                                         (WAVE_FROM + 0.3, (-1.6 * 5 - 0.25, 0))])))
    # Schatten
    L.append(group('shadow', [circle(0, 0, 1.1, '#cbb37f')], offset=(0, ground_y), scale=(1, 0.18)))

    # Eigene Figur „Professor Pip“ (Mütze, Brille, Senf-Pullover) – bewusst KEINE bekannte Cartoonfigur
    PANTS, SHOE, SWEATER, CAP, HAIR = '#2b3a67', '#6b3e1f', '#e0a82e', '#1f7a6d', '#c0521e'
    hip_y = ground_y + 2.0
    body = []
    # Beine (hinter dem Körper)
    for d, ph in (('legL', 0.0), ('legR', 3.14159)):
        x = -0.28 if d == 'legL' else 0.28
        parts = capsule(1.7, 0.4, PANTS, d) + [group(d + '-shoe', [circle(0.22, 0, 0.42, SHOE, 'shoe')],
                                                    offset=(0, -1.78), scale=(1.3, 0.6))]
        body.append(group(d, parts, offset=(x, hip_y), angle=anim('angle', swing(28, ph))))
    # hinterer Arm
    sh_y = hip_y + 1.6
    armL = capsule(1.35, 0.32, SWEATER, 'armL') + [circle(0, -1.45, 0.26, SKIN, 'handL')]
    body.append(group('armL', armL, offset=(-0.7, sh_y), angle=anim('angle', swing(32, 3.14159, rest=-8))))
    # Rumpf: Hose + Pullover (abgerundetes Rechteck aus Kapsel-Teilen)
    body.append(rect(-0.72, hip_y + 0.25, 0.72, hip_y - 0.2, PANTS, 'pants'))
    body.append(rect(-0.8, sh_y + 0.15, 0.8, hip_y + 0.15, SWEATER, 'sweater'))
    body.append(circle(-0.62, sh_y, 0.3, SWEATER, 'shoulderL'))
    body.append(circle(0.62, sh_y, 0.3, SWEATER, 'shoulderR'))
    body.append(rect(-0.8, hip_y + 0.3, 0.8, hip_y + 0.12, '#b8861f', 'hem'))
    body.append(group('collar', [circle(0, 0, 0.36, SKIN, 'neck')], offset=(0, sh_y + 0.2), scale=(1, 0.5)))
    # Kopf: ovales Gesicht, Haarbüschel, Mütze, runde Brille, Schnurrbart
    hy = sh_y + 1.2
    face = [circle(-0.55, 0.55, 0.32, HAIR, 'hairL'), circle(0.6, 0.5, 0.3, HAIR, 'hairR'),
            group('faceoval', [circle(0, 0, 0.95, SKIN, 'faceskin')], scale=(0.9, 1.08)),
            group('cap', [circle(0, 0, 0.95, CAP, 'capdome')], offset=(0, 0.75), scale=(0.95, 0.45)),
            rect(-0.2, 0.68, 1.25, 0.52, CAP, 'capbrim'),
            circle(0, 1.12, 0.14, '#145a50', 'capbutton'),
            circle(0.08, -0.22, 0.2, '#e8b48c', 'nose')]
    # Augen blinzeln (scale y), mit runder Brille
    blink = anim('vector', [(0, (1, 1)), (1.4, (1, 1)), (1.48, (1, 0.1)), (1.56, (1, 1)),
                            (3.9, (1, 1)), (3.98, (1, 0.1)), (4.06, (1, 1))])
    for ex in (-0.33, 0.37):
        face.append(circle(ex, 0.12, 0.27, INK, 'rim'))
        face.append(circle(ex, 0.12, 0.21, '#fbf3e0', 'lens'))
        face.append(group('eye', [circle(0.03, 0, 0.09, INK, 'pupil')], offset=(ex, 0.12), scale=blink))
    face.append(rect(-0.06, 0.15, 0.1, 0.09, INK, 'bridge'))
    # Schnurrbart + kleines Lächeln
    face.append(group('moustache', [circle(-0.17, 0, 0.2, HAIR, 'mL'), circle(0.29, 0, 0.2, HAIR, 'mR')],
                      offset=(0, -0.45), scale=(1, 0.55)))
    face.append(group('smile', [circle(0, 0, 0.16, '#8e2b1a', 'mouth')], offset=(0.06, -0.68), scale=(1.2, 0.6)))
    body.append(group('head', face, offset=(0, hy),
                      angle=anim('angle', [(0, 0), (WAVE_FROM, 0), (WAVE_FROM + 0.3, 7), (DUR, 7)])))
    # vorderer Arm: schwingt, dann heben und winken
    wave = swing(32, 0.0, rest=-20)[:-1]
    wave += [(WAVE_FROM + 0.3, 150)]
    t = WAVE_FROM + 0.3
    while t < DUR:
        t += 0.25
        wave.append((min(t, DUR), 125 if len(wave) % 2 else 160))
    armR = capsule(1.35, 0.32, SWEATER, 'armR') + [circle(0, -1.45, 0.28, SKIN, 'handR')]
    body.append(group('armR', armR, offset=(0.7, sh_y), angle=anim('angle', wave)))

    # ganzer Körper wippt beim Laufen
    bob = [(0.0, (0, 0))]
    t = 0.0
    while t < WAVE_FROM:
        t += 0.15
        bob.append((t, (0, 0.12 if len(bob) % 2 else 0)))
    bob.append((WAVE_FROM + 0.2, (0, 0)))
    L.append(group('character', body, offset=anim('vector', bob)))

    layers = ''.join(L)
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<canvas version="1.2" width="{W}" height="{H}" xres="2834.645669" yres="2834.645669" '
            f'gamma-r="2.2" gamma-g="2.2" gamma-b="2.2" view-box="{-ux} {uy} {ux} {-uy}" antialias="1" '
            f'fps="{FPS}" begin-time="0f" end-time="{int(DUR * FPS)}f" bgcolor="0.5 0.5 0.5 1.0">'
            f'<name>synfig walker test</name>{layers}</canvas>\n')


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'walker.sif'
    open(out, 'w', encoding='utf-8').write(build('--landscape' in sys.argv))
    print('geschrieben:', out)
