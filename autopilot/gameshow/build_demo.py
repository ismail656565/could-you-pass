"""Baut die Props für eine Gameshow-Demo: Kokoro-Stimme (Kanalstimme), Zeitplan wie engine.buildTimeline, Levelkarten.
python autopilot/gameshow/build_demo.py autopilot/gameshow/<demo>.src.json → stories/gameshow/<id>.json"""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import subprocess
import imageio_ffmpeg
ROOT = HERE.parent.parent
FF = imageio_ffmpeg.get_ffmpeg_exe()


def clip(text, out, speed=1.05):
    """Kanalstimme (Kokoro, kostenlos) → mp3, Stille getrimmt, Lautheit −15 LUFS; gibt Dauer in s zurück"""
    import autopilot as ap
    wav = out.with_suffix('.wav')
    wav.write_bytes(ap.kokoro_wav(text, ap.DEFAULT_VOICE, speed))
    subprocess.run([FF, '-y', '-loglevel', 'error', '-i', str(wav), '-af',
                    'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-15:TP=-1.5:LRA=11',
                    '-ar', '44100', '-b:a', '160k', str(out)], check=True)
    wav.unlink()
    r = subprocess.run([FF, '-i', str(out)], capture_output=True, text=True).stderr
    h, m, sec = r.split('Duration: ')[1].split(',')[0].split(':')
    return int(h) * 3600 + int(m) * 60 + float(sec)


def build(src):
    spec = json.loads(Path(src).read_text(encoding='utf-8'))
    out = build_props(spec)
    p = ROOT / 'stories' / 'gameshow' / f"{spec['id']}.json"
    p.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding='utf-8')
    print(p, out['durationInSeconds'], 's')
    return out


def build_props(spec):
    """Spec (theme, format, timing, outro, rounds mit q/a) → fertige Props für GSDemoShort/GSDemoLong"""
    spec = json.loads(json.dumps(spec))
    sid = spec['id']
    d = ROOT / 'public' / 'audio' / sid
    d.mkdir(parents=True, exist_ok=True)
    tm = spec['timing']
    t, rounds, levels, prev = 0.0, [], [], None
    for i, r in enumerate(spec['rounds'], 1):
        if prev and r['level'] != prev and spec.get('levelCards', True):
            dl = clip(f"Level up! {r['level'].capitalize()}.", d / f'level{i}.mp3')
            dur = max(2.0, dl + 0.9)
            levels.append({'at': round(t, 2), 'dur': round(dur, 2), 'level': r['level'], 'audio': f'audio/{sid}/level{i}.mp3'})
            t += dur
        prev = r['level']
        q, a = r.pop('q'), r.pop('a')
        dq = clip(q, d / f'q{i}.mp3')
        da = clip(a, d / f'a{i}.mp3')
        start = t
        think_start = start + tm['enter']
        reveal_at = max(think_start + tm['think'], start + dq + 0.4)
        end = reveal_at + max(tm['reveal'], da + 0.45) + tm['out']
        rounds.append({**r, 'round': i, 'total': len(spec['rounds']), 'start': round(start, 2), 'thinkStart': round(think_start, 2),
                       'revealAt': round(reveal_at, 2), 'end': round(end, 2), 'qAudio': f'audio/{sid}/q{i}.mp3', 'aAudio': f'audio/{sid}/a{i}.mp3',
                       'qDur': round(dq, 2), 'aDur': round(da, 2)})
        t = end
    return {'id': sid, 'type': 'gameshow', 'theme': spec['theme'], 'format': spec['format'], 'timing': tm, 'rounds': rounds, 'levels': levels,
            'outro': {**spec['outro'], 'start': round(t, 2)}, 'durationInSeconds': round(t + spec['outro'].get('dur', 1.5), 2)}


if __name__ == '__main__':
    build(sys.argv[1])
