"""Long V3 (Entwicklung, nicht in der Produktion): Stimme + Zeitplan.
Aufruf: python autopilot/longv3/voice.py autopilot/longv3/demo.json  -> public/audio/<id>/*.mp3 + <datei>.timed.json
Nutzt die Kanalstimme (Kokoro, kostenlos) aus autopilot.py."""
import json, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import autopilot as ap  # noqa: E402
import imageio_ffmpeg  # noqa: E402

FF = imageio_ffmpeg.get_ffmpeg_exe()


def clip(text, out, speed):
    wav = out.with_suffix('.wav')
    wav.write_bytes(ap.kokoro_wav(text, ap.DEFAULT_VOICE, speed))
    subprocess.run([FF, '-y', '-loglevel', 'error', '-i', str(wav), '-af',
                    'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-15:TP=-1.5:LRA=11',
                    '-ar', '44100', '-b:a', '160k', str(out)], check=True)
    wav.unlink()
    r = subprocess.run([FF, '-i', str(out)], capture_output=True, text=True).stderr
    h, m, s = r.split('Duration: ')[1].split(',')[0].split(':')
    return int(h) * 3600 + int(m) * 60 + float(s)


def main(path):
    p = Path(path)
    st = json.loads(p.read_text())
    sid, sp = st['id'], st.get('voiceSpeed', 1.05)
    d = ap.ROOT / 'public' / 'audio' / sid
    d.mkdir(parents=True, exist_ok=True)
    t, qn = 0.0, 0
    for i, s in enumerate(st['segments']):
        s['start'] = round(t, 2)
        if s['kind'] == 'question':
            qn += 1
            s['index'] = qn
            dq = clip(s['q'], d / f'q{i}.mp3', sp)
            da = clip(s['a'], d / f'a{i}.mp3', sp)
            s['qAudio'], s['aAudio'] = f'audio/{sid}/q{i}.mp3', f'audio/{sid}/a{i}.mp3'
            s['qAt'] = round(t + 0.15, 2)
            s['thinkStart'] = round(s['qAt'] + dq + 0.2, 2)
            s['reveal'] = round(s['thinkStart'] + s['think'], 2)
            s['aAt'] = round(s['reveal'] + 0.35, 2)
            s['end'] = round(max(s['reveal'] + 2.4, s['aAt'] + da + 0.55), 2)
        else:
            dl = clip(s['line'], d / f'l{i}.mp3', sp)
            s['lineAudio'] = f'audio/{sid}/l{i}.mp3'
            s['lineAt'] = round(t + 0.25, 2)
            extra = {'end': 14.0 if s.get('tiers') else 1.4, 'checkpoint': 0.9}.get(s['kind'], 0)
            s['end'] = round(t + max(1.7, dl + 0.6) + extra, 2)
        t = s['end']
    st['durationInSeconds'] = round(t, 2)
    out = p.with_suffix('.timed.json')
    out.write_text(json.dumps(st, indent=1))
    print('Dauer', st['durationInSeconds'], 's ->', out)


if __name__ == '__main__':
    main(sys.argv[1])
