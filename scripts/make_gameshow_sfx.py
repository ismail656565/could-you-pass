"""Theme-Sounds für das Gameshow-Redesign (rein synthetisch, NumPy, fester Seed → eigene Rechte).
python scripts/make_gameshow_sfx.py → public/sfx/gameshow/<theme>/*.wav"""
import numpy as np, wave
from pathlib import Path
SR = 44100
ROOT = Path(__file__).resolve().parent.parent / 'public' / 'sfx' / 'gameshow'
rng = np.random.default_rng(20261207)

def save(theme, name, x, peak_db=-6):
    d = ROOT / theme; d.mkdir(parents=True, exist_ok=True)
    x = x / (np.max(np.abs(x)) + 1e-9) * 10 ** (peak_db / 20)
    n = min(len(x) // 2, 200); x[-n:] *= np.linspace(1, 0, n)
    with wave.open(str(d / f'{name}.wav'), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())

def t(d): return np.arange(int(d * SR)) / SR
def env(n, a, r): tt = np.arange(n) / SR; return np.minimum(1, tt / max(a, 1e-4)) * np.exp(-tt / r)
def lp(x, k): return np.convolve(x, np.ones(k) / k, mode='same')
def hp(x, k): return x - lp(x, k)
def place(total, ev):
    out = np.zeros(int(total * SR))
    for s, y in ev:
        i = int(s * SR); n = min(len(y), len(out) - i)
        if n > 0: out[i:i + n] += y[:n]
    return out

# ---------- Flag Investigators ----------
def key_click():
    n = int(0.05 * SR)
    return hp(rng.standard_normal(n), 4) * env(n, 0.0005, 0.006) + np.sin(2 * np.pi * 2400 * t(0.05)) * env(n, 0.0005, 0.003) * 0.6
typing = place(0.9, [(i * 0.075 + rng.uniform(0, 0.02), key_click() * rng.uniform(0.6, 1)) for i in range(11)])
save('investigators', 'typewriter', typing, -9)
n = int(0.25 * SR)
shutter = place(0.25, [(0, hp(rng.standard_normal(int(0.03 * SR)), 3) * env(int(0.03 * SR), 0.0005, 0.008)), (0.09, hp(rng.standard_normal(int(0.05 * SR)), 5) * env(int(0.05 * SR), 0.0005, 0.012))])
save('investigators', 'shutter', shutter, -8)
n = int(0.45 * SR)
thud = np.sin(2 * np.pi * np.cumsum(np.linspace(140, 60, n)) / SR) * env(n, 0.001, 0.07)
slap = lp(rng.standard_normal(n), 3) * env(n, 0.0005, 0.03)
save('investigators', 'stamp', thud + 0.6 * slap, -5)
n = int(0.5 * SR)
rustle = lp(hp(rng.standard_normal(n), 2), 2) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 9 * t(0.5)))) * env(n, 0.03, 0.2)
save('investigators', 'paper', rustle, -12)
n = int(0.07 * SR)
save('investigators', 'clock-tick', np.sin(2 * np.pi * 3200 * t(0.07)) * env(n, 0.0003, 0.006) + 0.4 * hp(rng.standard_normal(n), 3) * env(n, 0.0003, 0.004), -14)
# Mystery-Teppich 30 s (Loop): tiefe Quinte + langsames Pulsieren, leise
d = 30; tt = t(d)
pad = (np.sin(2 * np.pi * 55 * tt) + 0.6 * np.sin(2 * np.pi * 82.5 * tt) + 0.25 * np.sin(2 * np.pi * 110 * tt)) * (0.6 + 0.4 * np.sin(2 * np.pi * tt / 3.75))
pulse = np.zeros_like(tt)
for b in np.arange(0, d, 0.5):
    i = int(b * SR); m = int(0.12 * SR); pulse[i:i + m] += np.sin(2 * np.pi * 220 * t(0.12)) * env(m, 0.001, 0.03) * (0.5 if int(b * 2) % 4 else 1)
save('investigators', 'music-mystery', pad * 0.7 + pulse * 0.3, -20)

# ---------- The Grand Quiz ----------
def snare(a=1):
    n = int(0.09 * SR)
    return (hp(rng.standard_normal(n), 3) * 0.8 + np.sin(2 * np.pi * 190 * t(0.09)) * 0.4) * env(n, 0.0005, 0.03) * a
roll = place(1.6, [(i * 0.045, snare(0.3 + 0.7 * i / 34)) for i in range(34)])
save('grand-quiz', 'drumroll', roll, -9)
claps = []
for i in range(260):
    s = rng.uniform(0, 1.6) ** 1.3
    n = int(0.03 * SR)
    claps.append((s, lp(hp(rng.standard_normal(n), 2), 2) * env(n, 0.0005, 0.007) * rng.uniform(0.3, 1) * np.exp(-s * 0.9)))
save('grand-quiz', 'applause', place(2.2, claps), -12)
n = int(0.6 * SR)
buzz = np.sign(np.sin(2 * np.pi * 110 * t(0.6))) * 0.5 + np.sign(np.sin(2 * np.pi * 116 * t(0.6))) * 0.5
save('grand-quiz', 'buzzer', lp(buzz, 6) * env(n, 0.005, 0.35), -14)
print('ok', sorted(str(p.relative_to(ROOT)) for p in ROOT.rglob('*.wav')))
