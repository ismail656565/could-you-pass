"""Stimme + Zeitplan für die neuen Shorts-Formate (Growth Update V1), Kanalstimme Kokoro (kostenlos).

    python autopilot/growth/voice.py stories/growth/flag-zoom-demo.src.json  → schreibt <name>.json daneben
Audio landet in public/audio/<id>/. Typ wird aus story.type gelesen ("flagzoom" | "flagblitzshort").
"""
import json
import subprocess
import sys
from pathlib import Path

import imageio_ffmpeg

HERE = Path(__file__).resolve().parent
AP = HERE.parent
ROOT = AP.parent
FF = imageio_ffmpeg.get_ffmpeg_exe()
sys.path.insert(0, str(AP))


def _ap():
    import autopilot  # noqa: WPS433 – Kanalstimme/Kokoro aus dem bestehenden Autopiloten
    return autopilot


def clip(text, out, voice=None, speed=1.05):
    ap = _ap()
    voice = voice or ap.DEFAULT_VOICE
    wav = out.with_suffix('.wav')
    wav.write_bytes(ap.kokoro_wav(text, voice, speed))
    subprocess.run([FF, '-y', '-loglevel', 'error', '-i', str(wav), '-af',
                    'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-15:TP=-1.5:LRA=11',
                    '-ar', '44100', '-b:a', '160k', str(out)], check=True)
    wav.unlink()
    return duration(out)


def duration(p):
    r = subprocess.run([FF, '-i', str(p)], capture_output=True, text=True).stderr
    h, m, s = r.split('Duration: ')[1].split(',')[0].split(':')
    return int(h) * 3600 + int(m) * 60 + float(s)


def build_zoom(st, voice=None):
    """Runde: Frage gesprochen (Runde 1 = gesprochener Hook) während der Zoom läuft → Auflösung → Antwort/Fakt"""
    sid = st['id']
    d = ROOT / 'public' / 'audio' / sid
    d.mkdir(parents=True, exist_ok=True)
    tm = st.get('timing') or {}
    zoom_len, gap, tail = tm.get('zoom', 3.4), tm.get('gap', 0.2), tm.get('tail', 0.25)
    t = 0.0
    for i, r in enumerate(st['rounds']):
        r['start'] = round(t, 2)
        dq = clip(r['q'], d / f'q{i + 1}.mp3', voice)
        r['qAudio'] = f'audio/{sid}/q{i + 1}.mp3'
        r['zoomEnd'] = round(t + max(zoom_len, dq + 0.6), 2)
        r['reveal'] = round(r['zoomEnd'] + gap, 2)
        da = clip(r['a'], d / f'a{i + 1}.mp3', voice)
        r['aAudio'] = f'audio/{sid}/a{i + 1}.mp3'
        r['aStart'] = round(r['reveal'] + 0.15, 2)
        r['end'] = round(r['aStart'] + da + tail, 2)
        t = r['end']
    st['hook']['start'] = 0
    st['hook']['end'] = round(min(1.8, st['rounds'][0]['zoomEnd'] - 0.4), 2)
    st['outro']['start'] = round(t, 2)
    st['durationInSeconds'] = round(t + tm.get('outro', 1.0), 2)
    return st


def build_blitz(st, voice=None):
    """feste Taktung: je Flagge `per` s, Name wird bei der Auflösung gesprochen; Runde 1 wartet auf den Hook"""
    sid = st['id']
    d = ROOT / 'public' / 'audio' / sid
    d.mkdir(parents=True, exist_ok=True)
    tm = st.get('timing') or {}
    per, think = tm.get('per', 3.0), tm.get('think', 2.0)
    dh = clip(st['hook']['spoken'], d / 'hook.mp3', voice, 1.1)
    st['hook'].update({'audio': f'audio/{sid}/hook.mp3', 'start': 0, 'end': round(dh, 2)})
    t = 0.0
    for i, r in enumerate(st['rounds']):
        da = clip(r['name'] + '!', d / f'a{i + 1}.mp3', voice, 1.1)
        r['aAudio'] = f'audio/{sid}/a{i + 1}.mp3'
        r['start'] = round(t, 2)
        rv = t + think
        if i == 0:
            rv = max(rv, dh + 0.15)  # Hook nicht überlappen
        r['reveal'] = round(rv, 2)
        r['end'] = round(max(t + per, rv + da + 0.2), 2)
        t = r['end']
    st['outro']['start'] = round(t, 2)
    st['durationInSeconds'] = round(t + tm.get('outro', 1.2), 2)
    return st


def main(src, out=None):
    p = Path(src)
    st = json.loads(p.read_text(encoding='utf-8'))
    st = build_zoom(st) if st['type'] == 'flagzoom' else build_blitz(st)
    out = Path(out) if out else p.with_name(p.name.replace('.src.json', '.json'))
    out.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding='utf-8')
    print(out, 'Dauer', st['durationInSeconds'], 's')
    return out


if __name__ == '__main__':
    main(*sys.argv[1:])
