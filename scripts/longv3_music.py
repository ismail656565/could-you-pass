"""Long V3 – eigene Gameshow-Musik, komplett im Code erzeugt (keine Lizenzfragen, 0 €).
Aufruf: python scripts/longv3_music.py  -> public/longv3/bed.wav (Level 1-3, nahtlose Schleife)
                                         -> public/longv3/final.wav (Finalrunde, Spannung)
Stil: leichter Game-Show-Groove 118 BPM (Kick, Hi-Hat, Clap, Bass, Pluck-Arpeggio, Pad), Finale in Moll mit
pulsierendem Bass. Bewusst zurückhaltend gemischt, damit die Moderation immer vorne bleibt."""
import numpy as np
import soundfile as sf
from pathlib import Path

SR = 44100
OUT = Path(__file__).resolve().parent.parent / 'public' / 'longv3'
rng = np.random.default_rng(7)


def note(n):  # MIDI -> Hz
    return 440.0 * 2 ** ((n - 69) / 12)


def env(n, a=0.005, d=0.2, s=0.0, r=0.05, total=None):
    total = total or n
    t = np.arange(total) / SR
    e = np.ones(total)
    ai = int(a * SR)
    if ai:
        e[:ai] = np.linspace(0, 1, ai)
    e[ai:] = s + (1 - s) * np.exp(-(t[ai:] - a) / max(d, 1e-3))
    ri = int(r * SR)
    if ri and ri < total:
        e[-ri:] *= np.linspace(1, 0, ri)
    return e


def kick(len_s=0.35):
    n = int(len_s * SR)
    t = np.arange(n) / SR
    f = 48 + 110 * np.exp(-t * 32)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 9) * 0.9 + np.sin(ph * 2) * np.exp(-t * 40) * 0.1


def hat(len_s=0.06, open_=False):
    n = int((0.22 if open_ else len_s) * SR)
    t = np.arange(n) / SR
    x = rng.standard_normal(n)
    x = np.diff(np.concatenate([[0], x]))  # Hochpass grob
    return x * np.exp(-t * (14 if open_ else 70)) * 0.18


def clap():
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    x = rng.standard_normal(n)
    e = np.exp(-t * 22)
    for k in (0.0, 0.011, 0.022):
        i = int(k * SR)
        e[i:i + 200] += 0.6
    return np.convolve(x, np.ones(6) / 6, 'same') * e * 0.32


def pluck(freq, len_s, bright=1.0):
    n = int(len_s * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for h, amp in ((1, 1.0), (2, 0.45 * bright), (3, 0.22 * bright), (4, 0.12 * bright), (5, 0.06 * bright)):
        x += amp * np.sin(2 * np.pi * freq * h * t) * np.exp(-t * (6 + 5 * h))
    return x * env(n, 0.003, 0.35, 0, 0.02) * 0.22


def bass(freq, len_s):
    n = int(len_s * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * freq * t) + 0.35 * np.sin(2 * np.pi * freq * 2 * t) + 0.12 * np.sign(np.sin(2 * np.pi * freq * t)) * 0.5
    return x * env(n, 0.004, 0.18, 0.35, 0.03) * 0.34


def pad(freqs, len_s):
    n = int(len_s * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f in freqs:
        for det in (-0.12, 0.0, 0.13):
            x += np.sin(2 * np.pi * f * (1 + det / 100) * t + rng.random() * 6)
    a = int(0.4 * SR)
    e = np.ones(n)
    e[:a] = np.linspace(0, 1, a)
    e[-a:] = np.linspace(1, 0, a)
    return x / (len(freqs) * 3) * e * 0.10


def place(buf, x, at):
    i = int(at * SR)
    j = min(len(buf), i + len(x))
    if i < len(buf):
        buf[i:j] += x[: j - i]


def delay(x, t=0.38, fb=0.28, mix=0.22):
    d = int(t * SR)
    y = x.copy()
    for k in range(1, 5):
        y[d * k:] += x[: len(x) - d * k] * (fb ** k)
    return x * (1 - mix) + y * mix


def build(chords, bpm, bars_per_chord, final=False):
    beat = 60 / bpm
    bar = beat * 4
    total = len(chords) * bars_per_chord * bar
    n = int(total * SR)
    drums, bas, plk, pd = (np.zeros(n) for _ in range(4))
    K, H, HO, CL = kick(), hat(), hat(open_=True), clap()
    for b in range(int(round(total / bar))):
        t0 = b * bar
        for q in range(4):
            place(drums, K, t0 + q * beat)
        for e8 in range(8):
            place(drums, HO if (e8 % 2 == 1 and final) else H, t0 + e8 * beat / 2)
        if not final:
            place(drums, CL, t0 + beat)
            place(drums, CL, t0 + 3 * beat)
        else:
            place(drums, CL * 0.8, t0 + 3 * beat)
    step = 0
    for ci, (root, tones) in enumerate(chords):
        t0 = ci * bars_per_chord * bar
        L = bars_per_chord * bar
        place(pd, pad([note(x) for x in tones], L + 0.4), t0)
        if final:  # pulsierender 16tel-Bass
            for s in range(int(L / (beat / 4))):
                place(bas, bass(note(root - 12), beat / 4 * 0.9) * (1.0 if s % 4 == 0 else 0.7), t0 + s * beat / 4)
        else:
            pattern = [0, 0.75, 1.5, 2, 2.75, 3.5]
            for barI in range(bars_per_chord):
                for p in pattern:
                    place(bas, bass(note(root - 12 + (12 if p in (1.5, 3.5) else 0)), beat * 0.45), t0 + barI * bar + p * beat)
        arp = tones + [tones[1] + 12]
        for s in range(int(L / (beat / 2))):
            f = note(arp[(step) % len(arp)] + 12)
            place(plk, pluck(f, 0.45, 0.8 if final else 1.0) * (0.8 if s % 2 else 1.0), t0 + s * beat / 2)
            step += 1
    plk = delay(plk, beat * 0.75)
    # Sidechain: Bass/Pad ducken auf der Kick
    sc = np.ones(n)
    for q in range(int(total / beat)):
        i = int(q * beat * SR)
        m = int(0.18 * SR)
        sc[i:i + m] = np.minimum(sc[i:i + m], np.linspace(0.45, 1, min(m, n - i)))
    mix = drums * 0.9 + (bas + pd) * sc + plk * 0.8
    # nahtlose Schleife: Hall-Ende vorne einmischen
    tail = int(0.5 * SR)
    mix[:tail] += mix[-tail:] * np.linspace(0.6, 0, tail) * 0
    mix /= np.max(np.abs(mix)) + 1e-9
    return (mix * 0.85).astype(np.float32)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    # Pro Level ein eigenes Bett (Tonart/Tempo/Akkordfolge), damit 10 Minuten nicht nach einer Schleife klingen
    beds = {
        'bed': ([(48, [60, 64, 67]), (45, [57, 60, 64]), (41, [57, 60, 65]), (43, [59, 62, 67])], 118),      # L1 C-Dur, hell
        'bed2': ([(50, [62, 66, 69]), (47, [59, 62, 66]), (43, [59, 62, 67]), (45, [61, 64, 69])], 120),     # L2 D-Dur
        'bed3': ([(45, [57, 60, 64]), (41, [57, 60, 65]), (48, [60, 64, 67]), (43, [59, 62, 67])], 122),     # L3 a-Moll/C
        'bed4': ([(40, [55, 59, 64]), (36, [55, 60, 64]), (43, [55, 59, 62]), (38, [57, 62, 66])], 120),     # L4 e-Moll, gespannt
    }
    for name, (ch, bpm) in beds.items():
        x = build(ch, bpm, 2)
        sf.write(OUT / f'{name}.wav', np.stack([x, x], 1), SR)
    fin = build([(45, [57, 60, 64]), (41, [57, 60, 65]), (38, [57, 62, 65]), (40, [56, 59, 64])], 124, 2, final=True)
    sf.write(OUT / 'final.wav', np.stack([fin, fin], 1), SR)
    print('ok')


if __name__ == '__main__':
    main()
