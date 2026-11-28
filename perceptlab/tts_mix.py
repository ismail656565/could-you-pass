#!/usr/bin/env python3
"""PERCEPT LAB – Stimme + Timing (+ Shepard-Ton) für eine Folge.

Nutzt die vorhandene Kokoro-Einrichtung aus autopilot/ (kokoro-onnx, Modelle in models/).
Aufruf: python perceptlab/tts_mix.py perceptlab/queue/001.json public/perceptlab/build
Schreibt ep_<id>.wav, ep_<id>_timings.json und ep_<id>_props.json (Queue + echte Länge) für Remotion.
"""
import io
import json
import math
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'autopilot'))
import autopilot as ap  # noqa: E402

VOICE = 'af_bella:55+af_sarah:30+af_sky:15'  # eigene Kanalstimme (nicht af_heart/af_nicole pur)
SPEED = 1.05
GAP = 0.35   # Pause zwischen den Sätzen
TAIL = 0.6   # Luft am Ende vor dem Loop
KEYS = ['hook', 'interaction', 'reveal', 'loop']


def speak(text):
    data, sr = sf.read(io.BytesIO(ap.kokoro_wav(text, VOICE, SPEED)), dtype='float32')
    if data.ndim > 1:
        data = data.mean(axis=1)
    return data, sr


def shepard(n, sr, gain=0.12, octaves=6, period=6.5, base=55.0):
    """Echter Shepard-Glissando-Ton: jede Teilfrequenz steigt, oben blendet sie aus und
    taucht (bei Hüllkurve 0) unten wieder auf – kein hörbarer Sprung."""
    t = np.arange(n, dtype=np.float64) / sr
    out = np.zeros(n)
    for k in range(octaves):
        pos = (k + t / period) % octaves            # 0..octaves (log2-Lage)
        freq = base * 2.0 ** pos
        env = 0.5 * (1 - np.cos(2 * np.pi * pos / octaves))  # 0 an beiden Rändern
        phase = 2 * np.pi * np.cumsum(freq) / sr
        out += env * np.sin(phase)
    out /= max(1e-9, np.max(np.abs(out)))
    return (out * gain).astype(np.float32)


def main(queue_path, out_dir):
    ep = json.loads(Path(queue_path).read_text(encoding='utf-8'))
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    chunks, segs, cur, sr = [], [], 0.0, 24000
    for key in KEYS:
        audio, sr = speak(ep['script'][key])
        dur = len(audio) / sr
        segs.append({'key': key, 'text': ep['script'][key], 'start_sec': round(cur, 3), 'end_sec': round(cur + dur, 3)})
        chunks += [audio, np.zeros(int(GAP * sr), dtype=np.float32)]
        cur += dur + GAP
    voice = np.concatenate(chunks + [np.zeros(int(TAIL * sr), dtype=np.float32)])
    if ep.get('effect_type') == 'shepard_tone':
        voice = np.clip(voice + shepard(len(voice), sr), -0.98, 0.98)
    total = len(voice) / sr
    sf.write(out / f"ep_{ep['id']}.wav", voice, sr)
    (out / f"ep_{ep['id']}_timings.json").write_text(json.dumps({'id': ep['id'], 'duration_sec': round(total, 3), 'segments': segs}, indent=2), encoding='utf-8')
    props = dict(ep, duration_sec=math.ceil(total * 10) / 10, segments=segs)
    (out / f"ep_{ep['id']}_props.json").write_text(json.dumps(props, indent=2, ensure_ascii=False), encoding='utf-8')
    print(f"ep_{ep['id']}: {total:.2f} s")


if __name__ == '__main__':
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
