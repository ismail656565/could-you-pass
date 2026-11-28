"""Tonspur für den Kalt-Opener der langen exam-Videos (src/ExamIntro.tsx) -> public/sfx/exam-intro.wav

Nur Geräusche, die es am Tisch wirklich gibt (keine Blips, kein Bumm):
  - Rotstift kratzt über Papier: gefiltertes Rauschen mit körniger Reibung, Lautstärke folgt dem Strich
  - kurzes Antippen beim Punkt des "?"
  - Papier wird über den Tisch weggezogen: weiches, tiefes Rascheln mit Abfall
Die Zeiten müssen zu STROKES / DOT_T / whisk in ExamIntro.tsx passen. Neu erzeugen: python scripts/make_exam_intro_sfx.py
"""
import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile

SR = 48000
DUR = 4.5
rng = np.random.default_rng(7)
out = np.zeros(int(SR * DUR))


def band(x, lo, hi, order=4):
    return sosfilt(butter(order, [lo, hi], btype='band', fs=SR, output='sos'), x)


def scratch(t0, t1, gain=1.0, bright=1.0):
    """Stiftstrich: Reibungsrauschen 1.5–7 kHz, körnig durch schnelle Mikro-Aussetzer (Papierfaser)."""
    n = int((t1 - t0) * SR) + int(0.04 * SR)
    noise = rng.standard_normal(n)
    x = band(noise, 1500 * bright, 7000 * bright) * 0.8 + band(noise, 400, 1500) * 0.35
    grain = np.clip(band(rng.standard_normal(n), 30, 180, 2) * 6 + 0.75, 0.15, 1.3)  # Faser-Ruckeln
    t = np.arange(n) / SR
    env = np.minimum(1, t / 0.012) * np.minimum(1, (n / SR - t) / 0.03)               # weicher Ein-/Ausstieg
    env *= 0.75 + 0.25 * np.sin(np.pi * np.clip(t / (n / SR), 0, 1))                  # Druck in der Strichmitte
    i0 = int(t0 * SR)
    out[i0:i0 + n] += x * grain * env * 0.16 * gain


def tap(t0, gain=1.0):
    """Stiftspitze tippt aufs Papier: kurzer dumpfer Klick."""
    n = int(0.06 * SR)
    t = np.arange(n) / SR
    x = band(rng.standard_normal(n), 300, 2500) * np.exp(-t * 90) + np.sin(2 * np.pi * 180 * t) * np.exp(-t * 60) * 0.5
    i0 = int(t0 * SR)
    out[i0:i0 + n] += x * 0.5 * gain


def slide(t0, t1, gain=1.0):
    """Blatt wird über Holz gezogen: tiefes Rascheln, das schneller wird und ausläuft."""
    n = int((t1 - t0) * SR)
    t = np.arange(n) / SR
    k = t / (n / SR)
    noise = rng.standard_normal(n)
    x = band(noise, 250, 3500) * 0.9 + band(noise, 3500, 9000) * 0.25
    flutter = 0.7 + 0.3 * np.abs(band(rng.standard_normal(n), 8, 40, 2)) * 8
    env = np.minimum(1, k / 0.15) * np.exp(-np.maximum(0, k - 0.35) * 4.5)
    i0 = int(t0 * SR)
    out[i0:i0 + n] += x * np.clip(flutter, 0, 1.4) * env * 0.22 * gain


# Striche (wie STROKES in ExamIntro.tsx)
scratch(0.15, 0.45)          # Haken 1
scratch(0.78, 1.05)          # Haken 2
scratch(1.38, 1.50, 1.15)    # Kreuz, erster Strich (fester)
scratch(1.56, 1.68, 1.15)    # Kreuz, zweiter Strich
scratch(2.42, 2.84, 0.9, 1.1)  # Fragezeichen
tap(2.95, 1.2)               # Punkt (DOT_T)
slide(3.86, 4.5)             # Bogen wird weggezogen (whisk ab 3.9)

out /= max(1e-9, np.abs(out).max()) / 0.7
wavfile.write('public/sfx/exam-intro.wav', SR, (out * 32767).astype(np.int16))
print('public/sfx/exam-intro.wav', round(DUR, 2), 's')
