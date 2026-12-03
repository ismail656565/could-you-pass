"""What-if-3D: Sprechertext Satz für Satz mit Kokoro → public/audio/<name>.mp3 + stories/<name>.json (Beats mit Zeiten, Wortzeiten).
Aufruf: python3 scripts/whatif_voice.py stories/<name>.src.json"""
import io, json, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'autopilot'))
import autopilot as A  # noqa: E402

src = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
name = src['id']
voice, speed = src.get('voice', 'am_michael:60+am_onyx:40'), float(src.get('speed', 1.05))
pieces, t, beats, words = [], 0.25, [], []
sr = 24000
pieces.append(np.zeros(int(0.25 * sr), dtype='float32'))
for b in src['beats']:
    a, sr = sf.read(io.BytesIO(A.kokoro_wav(b['text'], voice, speed)), dtype='float32')
    # Stille an den Rändern kappen
    idx = np.where(np.abs(a) > 0.01)[0]
    a = a[max(0, idx[0] - 600): idx[-1] + 1200] if len(idx) else a
    dur = len(a) / sr
    toks = b['text'].split()
    wts = [1 + len(w) * 0.12 + (0.8 if w[-1] in '.!?,' else 0) for w in toks]
    acc = t
    for w, wt in zip(toks, wts):
        d = dur * wt / sum(wts)
        words.append({'word': w, 'start': round(acc, 3), 'end': round(acc + d, 3)})
        acc += d
    beats.append({**b, 'start': round(t, 3), 'end': round(t + dur, 3)})
    pause = float(b.get('pause', 0.25))
    pieces += [a, np.zeros(int(pause * sr), dtype='float32')]
    t += dur + pause
audio = np.concatenate(pieces)
wav = ROOT / 'out' / f'{name}.wav'
wav.parent.mkdir(exist_ok=True)
sf.write(wav, audio, sr)
mp3 = ROOT / 'public' / 'audio' / f'{name}.mp3'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(wav), '-af', 'loudnorm=I=-14:TP=-1.5', '-b:a', '192k', str(mp3)], check=True)
story = {**{k: v for k, v in src.items() if k != 'beats'}, 'beats': beats, 'captions': words,
         'audio': f'audio/{name}.mp3', 'durationInSeconds': round(t + float(src.get('tail', 1.0)), 2)}
(ROOT / 'stories' / f'{name}.json').write_text(json.dumps(story, indent=1, ensure_ascii=False), encoding='utf-8')
print(name, story['durationInSeconds'], 's', [(b['scene'], b['start']) for b in beats])
