"""Eigene, synthetisch erzeugte Soundeffekte für Flag Zoom / Flag Blitz Short (keine Fremdrechte).
Aufruf: python scripts/make_growth_sfx.py  →  public/sfx/growth/*.wav"""
import numpy as np, wave
from pathlib import Path
SR = 44100
OUT = Path(__file__).resolve().parent.parent / 'public' / 'sfx' / 'growth'
OUT.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(7)

def save(name, x):
    x = np.clip(x / (np.max(np.abs(x)) + 1e-9) * 0.8, -1, 1)
    with wave.open(str(OUT / name), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())

def env(n, a, r):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / r)

def lowpass(x, k):
    return np.convolve(x, np.ones(k) / k, mode='same')

# Zoom-out: weiches Rauschen, das von hell zu dunkel fällt (3,4 s), dazu leiser fallender Ton
n = int(SR * 3.4); t = np.arange(n) / SR
noise = rng.standard_normal(n)
bright = noise - lowpass(noise, 6)
dark = lowpass(noise, 60)
mix = np.linspace(1, 0, n)
sweep = np.sin(2 * np.pi * np.cumsum(np.linspace(900, 180, n)) / SR) * 0.25
z = (bright * mix + dark * (1 - mix)) * 0.5 + sweep
z *= np.minimum(1, t / 0.15) * np.minimum(1, (3.4 - t) / 0.4)
save('zoom-out.wav', z)

# Reveal: zwei kurze Glockentöne (Quinte)
n = int(SR * 0.7); t = np.arange(n) / SR
r = (np.sin(2 * np.pi * 880 * t) + 0.6 * np.sin(2 * np.pi * 1320 * t) + 0.25 * np.sin(2 * np.pi * 2640 * t)) * env(n, 0.004, 0.18)
save('zoom-reveal.wav', r)

# Blitz-Flip: kurzer Luftzug + Klick
n = int(SR * 0.22); t = np.arange(n) / SR
f = lowpass(rng.standard_normal(n), 8) * env(n, 0.01, 0.05) + np.sin(2 * np.pi * 1800 * t) * env(n, 0.001, 0.008)
save('blitz-flip.wav', f)

# Blitz-Pop: Ton mit kurzem Aufwärts-Glissando
n = int(SR * 0.35); t = np.arange(n) / SR
p = np.sin(2 * np.pi * np.cumsum(np.linspace(520, 1040, n)) / SR) * env(n, 0.003, 0.09)
save('blitz-pop.wav', p)
print('ok', sorted(x.name for x in OUT.iterdir()))
