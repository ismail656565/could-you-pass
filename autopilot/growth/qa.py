"""Automatische Qualitätsprüfung für Growth-V1-Formate (vor Render bzw. Upload).

    python autopilot/growth/qa.py stories/growth/flag-zoom-demo.json [out/flag-zoom-demo.mp4]

Prüft: Rundenzahl, keine doppelten Flaggen, genau eine richtige Antwort, Antwort-Optionen eindeutig, Flaggen-/Audio-
Dateien vorhanden, Zoom-Fokus im gültigen Bereich, Zeitachse monoton (Auflösung nicht vom Abspann abgeschnitten),
Textlängen (Safe Zone), Titel ≤ 60 Zeichen (Longs), Thumbnail 1280×720, Video vorhanden + abspielbar + Audio ohne Clipping.
Gibt eine Fehlerliste zurück; leer = ok. Fehlerhafte Videos dürfen nicht hochgeladen werden.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
PUB = ROOT / 'public'


def _exists(rel):
    return (PUB / rel).exists()


def check_story(st):
    e = []
    rounds = st.get('rounds') or []
    typ = st.get('type')
    want = {'flagzoom': (4, 5), 'flagblitzshort': (8, 10)}.get(typ)  # Zoom: 4 Runden (≤ 30-s-Regel E51) oder 5; Blitz: 8 (≈ 26 s, E51) oder 10
    if want and len(rounds) not in want:
        e.append(f'{len(rounds)} Runden statt {"/".join(map(str, want))}')
    flags = [r.get('flag') for r in rounds]
    if len(set(flags)) != len(flags):
        e.append('doppelte Flagge im Video')
    t_prev = 0
    for i, r in enumerate(rounds, 1):
        if not _exists(f"flags/{r.get('flag')}.svg"):
            e.append(f'R{i}: Flagge fehlt {r.get("flag")}')
        for k in ('qAudio', 'aAudio'):
            if r.get(k) and not _exists(r[k]):
                e.append(f'R{i}: Audio fehlt {r[k]}')
        if typ == 'flagzoom':
            opts = r.get('options') or []
            if len(opts) != 4 or len(set(o.lower() for o in opts)) != 4:
                e.append(f'R{i}: 4 eindeutige Antworten nötig')
            if not (0 <= r.get('correct', -1) < len(opts)) or opts[r['correct']].lower() != r['name'].lower():
                e.append(f'R{i}: richtige Antwort passt nicht zum Namen')
            if any(len(o) > 18 for o in opts):
                e.append(f'R{i}: Antworttext zu lang (Safe Zone)')
            z = r.get('zoom', 7)
            lo = 1 / (2 * z)
            fx, fy = r.get('focus', [0.5, 0.5])
            if not (lo <= fx <= 1 - lo and lo <= fy <= 1 - lo):
                e.append(f'R{i}: Zoom-Fokus außerhalb der Flagge')
            seq = [r.get('start'), r.get('zoomEnd'), r.get('reveal'), r.get('aStart'), r.get('end')]
        else:
            seq = [r.get('start'), r.get('reveal'), r.get('end')]
        if any(x is None for x in seq) or seq != sorted(seq) or seq[0] < t_prev - 1e-6:
            e.append(f'R{i}: Zeitachse ungültig {seq}')
        else:
            t_prev = seq[-1]
        if len(r.get('a', '')) > 90:
            e.append(f'R{i}: Antworttext > 90 Zeichen')
    out = st.get('outro', {})
    if rounds and out.get('start', 0) < rounds[-1].get('end', 0) - 1e-6:
        e.append('Abspann schneidet letzte Auflösung ab')
    if st.get('durationInSeconds', 0) < out.get('start', 0):
        e.append('Dauer kürzer als Abspann-Start')
    hook = (st.get('hook') or {}).get('text', '')
    if len(re.findall(r"[A-Za-z0-9/?']+", hook)) > 5:
        e.append('Hook > 5 Wörter')
    return e


def check_title(title, long=True):
    e = []
    if long and len(title) > 60:
        e.append(f'Titel {len(title)} Zeichen > 60')
    if re.search(r'\d+\s*%|only\s+\d|1 in \d', title, re.I):
        e.append('Titel mit unbelegter Statistik')
    return e


def check_thumb(path):
    from PIL import Image
    try:
        return [] if Image.open(path).size == (1280, 720) else [f'Thumbnail nicht 1280×720: {path}']
    except Exception as ex:
        return [f'Thumbnail fehlt/defekt: {ex}']


def check_video(mp4, expect_sec=None):
    import imageio_ffmpeg
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    e = []
    p = Path(mp4)
    if not p.exists() or p.stat().st_size < 10000:
        return ['Videodatei fehlt']
    r = subprocess.run([ff, '-i', str(p), '-af', 'volumedetect', '-f', 'null', '-'], capture_output=True, text=True).stderr
    if 'Video:' not in r or 'Audio:' not in r:
        e.append('Video- oder Tonspur fehlt')
    m = re.search(r'Duration: (\d+):(\d+):([\d.]+)', r)
    dur = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3)) if m else 0
    if expect_sec and abs(dur - expect_sec) > 0.6:
        e.append(f'Dauer {dur:.1f}s ≠ erwartet {expect_sec:.1f}s')
    mx = re.search(r'max_volume: (-?[\d.]+) dB', r)
    if mx and float(mx.group(1)) >= -0.1:
        e.append(f'Audio-Clipping (max {mx.group(1)} dB)')
    if 'Error' in r and 'error while decoding' in r.lower():
        e.append('Dekodierfehler')
    return e


if __name__ == '__main__':
    st = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    errs = check_story(st)
    if len(sys.argv) > 2:
        errs += check_video(sys.argv[2], st.get('durationInSeconds'))
    print('\n'.join(errs) if errs else 'QA ok')
    sys.exit(1 if errs else 0)
