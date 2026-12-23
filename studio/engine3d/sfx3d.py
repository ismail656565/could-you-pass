"""Sound for the 3D films: effects that belong to what you see (scene.js reports them), a rhythmic music bed, mix.
Own synthesis with numpy (no samples, no licences). Uses the instruments of studio/engine/audio.py."""
import math, sys
from pathlib import Path
import numpy as np, soundfile as sf
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'engine'))
from audio import SR, mtof, tt, lp, hp, bp, reverb, pan, add, whoosh, impact, riser, chime, blip, tick, tape_rewind, load_mono, loudnorm, pluck

R = np.random.default_rng(7)
def _noise(n, seed=0): return np.random.default_rng(seed).standard_normal(n)
def _env(n, a=0.004, d=8.0): t = tt(n); return (1 - np.exp(-t / max(1e-4, a))) * np.exp(-t * d)
def _sweep(f0, f1, dur, k=1.0):
    n = int(dur * SR); u = tt(n) / dur; f = f0 * (f1 / f0) ** (u ** k); return np.sin(2 * np.pi * np.cumsum(f) / SR)


# ------------------------------------------------------------------ effects: name -> function(event) -> mono signal around -1..1
def pop(e): n = int(0.13 * SR); return _sweep(420, 1150, 0.13, 0.7) * _env(n, 0.002, 30) * 0.8
def boing(e):
    d = 0.5; n = int(d * SR); t = tt(n); f = 190 + 260 * (t / d) ** 0.6 + 38 * np.sin(2 * np.pi * 17 * t) * np.exp(-t * 4)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR); return (x + 0.35 * np.sin(4 * np.pi * np.cumsum(f) / SR)) * _env(n, 0.004, 7) * 0.62
def thud(e): n = int(0.32 * SR); return np.tanh(1.5 * (_sweep(150, 46, 0.32, 0.5) * _env(n, 0.002, 13) + lp(_noise(n, 3), 700) * _env(n, 0.001, 45) * 0.8))
def boom(e):
    d = 1.5; n = int(d * SR); x = _sweep(105, 27, d, 0.45) * _env(n, 0.003, 3.0) + lp(_noise(n, 5), 1500) * _env(n, 0.002, 5.5) * 0.9 + lp(_noise(n, 6), 240) * _env(n, 0.01, 2.6) * 1.2
    return np.tanh(1.7 * x)
def swish(e): d = e.get('dur', 0.28); n = int(d * SR); t = tt(n) / d; return bp(_noise(n, 8), 1400, 6500) * np.sin(np.pi * t) ** 1.6 * 0.75
def splash(e):
    n = int(0.95 * SR); x = bp(_noise(n, 9), 500, 7000) * _env(n, 0.012, 5.5) * 0.8; r = np.random.default_rng(4)
    for i in range(16):
        d = 0.05 + r.random() * 0.05; q = _sweep(600 + r.random() * 900, 1500 + r.random() * 1500, d) * _env(int(d * SR), 0.002, 35) * 0.28; a = int((0.1 + r.random() * 0.7) * SR); b = min(n, a + len(q)); x[a:b] += q[:b - a]
    return x
def step(e): n = int(0.09 * SR); return (_sweep(170, 80, 0.09) * _env(n, 0.001, 42) * 0.7 + bp(_noise(n, 11), 900, 3200) * _env(n, 0.001, 70) * 0.35)
def creak(e):
    d = e.get('dur', 0.7); n = int(d * SR); t = tt(n); f = 62 + 40 * np.sin(2 * np.pi * 0.9 * t + 1) + 9 * np.sin(2 * np.pi * 7 * t); s = 2 * ((np.cumsum(f) / SR) % 1) - 1
    return bp(np.sign(s) * np.abs(s) ** 6, 380, 2600) * np.sin(np.pi * t / d) ** 0.6 * 1.3
def zap(e): d = 0.26; n = int(d * SR); return (np.sign(_sweep(1900, 170, d)) * 0.34 + hp(_noise(n, 12), 3000) * 0.3) * _env(n, 0.001, 13)
def count(e):
    d = e.get('dur', 1.2); n = int((d + 0.4) * SR); x = np.zeros(n); t = 0.0
    while t < d: q = blip(760 + 520 * t / d, 0.06) * 0.42; a = int(t * SR); x[a:a + len(q)] += q[:max(0, n - a)]; t += 0.045 + 0.06 * (t / d) ** 2
    q = chime(988, 0.4) * 0.5; a = int(d * SR); x[a:a + len(q)] += q[:max(0, n - a)]; return x
def ding(e): return chime(e.get('f', 880), 1.6) * 0.55
def heartbeat(e):
    n = int(0.55 * SR); x = np.zeros(n)
    for a, g in ((0, 1), (0.21, 0.7)): q = _sweep(88, 42, 0.2, 0.5) * _env(int(0.2 * SR), 0.004, 17) * g; i = int(a * SR); x[i:i + len(q)] += q
    return np.tanh(1.8 * x)
def engine(e): d = e.get('dur', 2.0); n = int(d * SR); t = tt(n); s = 2 * ((t * 57 * (1 + 0.012 * np.sin(2 * np.pi * 2.3 * t))) % 1) - 1; w = np.clip(np.minimum(t / 0.25, (d - t) / 0.35), 0, 1); return (lp(s, 420) * 0.8 + lp(_noise(n, 13), 700) * 0.35) * (0.85 + 0.15 * np.sin(2 * np.pi * 19 * t)) * w
def wind(e): d = e.get('dur', 2.0); n = int(d * SR); t = tt(n); return bp(_noise(n, 14), 220, 950) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.45 * t + 1)) * np.clip(np.minimum(t / 0.4, (d - t) / 0.5), 0, 1) * 1.1
def alarm(e): d = e.get('dur', 1.0); t = tt(int(d * SR)); return np.tanh(2 * np.sin(2 * np.pi * np.where((t * 3.2) % 1 < 0.5, 780, 600) * t)) * 0.35
def bell(e):
    d = e.get('dur', 1.0); n = int(d * SR); t = tt(n); return sum(a * np.sin(2 * np.pi * f * t) for f, a in ((2093, 0.5), (2637, 0.35), (3951, 0.2))) * (0.55 + 0.45 * np.sign(np.sin(2 * np.pi * 21 * t))) * np.clip((d - t) / 0.1, 0, 1) * 0.5
def sparkle(e):
    n = int(0.9 * SR); x = np.zeros(n)
    for i, m in enumerate((84, 88, 91, 96, 100, 103)): q = pluck(mtof(m), 0.5, 0.4) * 0.35; a = int(i * 0.062 * SR); x[a:a + len(q)] += q[:max(0, n - a)]
    return x
def fail(e):
    n = int(1.75 * SR); x = np.zeros(n)
    for i, (m, d) in enumerate(((58, 0.3), (57, 0.3), (56, 0.3), (55, 0.8))): t = tt(int(d * SR)); f = mtof(m) * (1 + (0.018 * np.sin(2 * np.pi * 6 * t) if i == 3 else 0)); s = 2 * ((np.cumsum(f * np.ones(len(t))) / SR) % 1) - 1; q = lp(s, 1100) * np.clip(np.minimum(t / 0.03, (d - t) / 0.06), 0, 1) * 0.6; a = int(i * 0.32 * SR); x[a:a + len(q)] += q[:max(0, n - a)]
    return x
def tada(e):
    n = int(1.3 * SR); x = np.zeros(n)
    for a, ms, d in ((0, (60, 64, 67), 0.14), (0.17, (65, 69, 72, 77), 1.0)):
        for m in ms: t = tt(int(d * SR)); s = 2 * ((t * mtof(m)) % 1) - 1; q = lp(s, 2600) * np.exp(-t * 2.4) * np.clip(t / 0.01, 0, 1) * 0.24; i = int(a * SR); x[i:i + len(q)] += q[:max(0, n - i)]
    return x
def clock(e): d = e.get('dur', 2.0); x = np.zeros(int(d * SR)); [x.__setitem__(slice(int(i * 0.5 * SR), int(i * 0.5 * SR) + len(q)), q) for i in range(int(d * 2)) for q in [tick(1.0, i % 2) * (1 if i % 2 else 0.7)] if int(i * 0.5 * SR) + len(q) <= len(x)]; return x
def drum(e): n = int(0.5 * SR); return np.tanh(1.6 * (_sweep(130, 58, 0.5, 0.4) * _env(n, 0.002, 8) + bp(_noise(n, 15), 200, 1800) * _env(n, 0.001, 28) * 0.5))

SFX = dict(pop=pop, boing=boing, thud=thud, boom=boom, swish=swish, splash=splash, step=step, creak=creak, zap=zap, count=count, ding=ding, heartbeat=heartbeat, engine=engine, wind=wind, alarm=alarm,
           bell=bell, sparkle=sparkle, fail=fail, tada=tada, clock=clock, drum=drum, tick=lambda e: tick(1.0, 3) * 1.0, blip=lambda e: blip(e.get('f', 988)) * 0.7, chime=ding, impact=lambda e: impact(1.2) * 0.9,
           whoosh=lambda e: whoosh(e.get('dur', 0.6)) * 1.0, riser=lambda e: riser(e.get('dur', 1.2)) * 0.8, rewind=lambda e: tape_rewind(e.get('dur', 0.9)) * 1.1)
# loudness of each effect next to the voice (peak, linear)
LEVEL = dict(pop=0.3, boing=0.3, thud=0.5, boom=0.72, swish=0.24, splash=0.4, step=0.13, creak=0.24, zap=0.24, count=0.22, ding=0.3, heartbeat=0.55, engine=0.24, wind=0.2, alarm=0.2, bell=0.22, sparkle=0.26, fail=0.36,
             tada=0.36, clock=0.22, drum=0.5, tick=0.2, blip=0.24, chime=0.3, impact=0.6, whoosh=0.34, riser=0.3, rewind=0.34)


def effects(T, sounds):
    n = int((T + 3) * SR); fx = np.zeros((n, 2)); cache = {}
    for i, e in enumerate(sorted(sounds, key=lambda e: e['t'])):
        k = e['kind']
        if k not in SFX: raise ValueError(f'sfx "{k}" unknown: {" ".join(sorted(SFX))}')
        key = (k, round(e.get('dur', 0), 2), e.get('f', 0))
        if key not in cache: x = SFX[k](e); cache[key] = x / max(1e-6, np.abs(x).max())
        add(fx, pan(cache[key] * LEVEL[k] * e.get('level', 1.0), max(-0.6, min(0.6, e.get('pan', 0.25 * math.sin(i * 2.1))))), e['t'])
    return 0.88 * fx + 0.12 * reverb(fx, 0.9)


# ------------------------------------------------------------------ music: short loops, 16 steps per bar. '.' = rest
P = {  # style: bpm, chords (root midi, kind) per bar, bass, chord hits, arpeggio, kick, snare, hat
    'comic':   dict(bpm=124, ch=[(48, 'M'), (45, 'm'), (53, 'M'), (55, 'M')], bass='x...x...x...x...', hit='..x...x...x...x.', arp='x..x..x.x..x.x..', kick='x.......x.......', snare='....x.......x...', hat='..x...x...x...x.', inst='pizz', swing=0.12),
    'chase':   dict(bpm=146, ch=[(45, 'm'), (45, 'm'), (53, 'M'), (52, 'M')], bass='x.xxx.xxx.xxx.xx', hit='....x.......x...', arp='x.x.xx.xx.x.xx.x', kick='x...x...x...x...', snare='....x.......x..x', hat='x.x.x.x.x.x.x.x.', inst='pizz', swing=0),
    'tense':   dict(bpm=104, ch=[(38, 'm'), (38, 'm'), (46, 'M'), (45, 'M')], bass='x.x.x.x.x.x.x.x.', hit='................', arp='x...x...x..x..x.', kick='x.......x.......', snare='............x...', hat='x...x...x...x...', inst='pluck', pad=0.8, swing=0),
    'epic':    dict(bpm=92, ch=[(38, 'm'), (46, 'M'), (41, 'M'), (48, 'M')], bass='x.....x.x.......', hit='................', arp='x.x.x.x.x.x.x.x.', kick='x.....x...x.....', snare='............x.xx', hat='................', inst='str', pad=1.0, tom=1, swing=0),
    'mystery': dict(bpm=98, ch=[(45, 'm'), (41, 'M'), (45, 'm'), (52, 'm')], bass='x.......x.......', hit='................', arp='x..x..x...x..x..', kick='x.......x.x.....', snare='................', hat='....x.......x...', inst='bell', pad=0.7, swing=0),
    'wonder':  dict(bpm=100, ch=[(53, 'M7'), (48, 'M7'), (50, 'm7'), (55, 'M')], bass='x.......x...x...', hit='................', arp='x.x.x.x.x.x.x.x.', kick='x.......x.......', snare='....x.......x...', hat='..x...x...x...x.', inst='bell', pad=0.9, soft=1, swing=0),
    'science': dict(bpm=112, ch=[(45, 'm7'), (53, 'M7'), (48, 'M7'), (55, 'M')], bass='x..x..x.x..x..x.', hit='................', arp='xxx.xxx.xxx.xxx.', kick='x...x...x...x...', snare='....x.......x...', hat='..x...x...x...x.', inst='pluck', pad=0.6, soft=1, swing=0),
}
KIND = {'M': (0, 4, 7, 12), 'm': (0, 3, 7, 12), 'M7': (0, 4, 7, 11), 'm7': (0, 3, 7, 10)}


def _inst(kind, m, d):
    f = mtof(m); n = int(d * SR); t = tt(n)
    if kind == 'pizz': return (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(4 * np.pi * f * t) * np.exp(-t * 9) + 0.25 * np.sin(6 * np.pi * f * t) * np.exp(-t * 16)) * np.exp(-t * 11) * (1 - np.exp(-t * 1500))
    if kind == 'bell': return (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-t * 6) + 0.2 * np.sin(2 * np.pi * 5.4 * f * t) * np.exp(-t * 12)) * np.exp(-t * 4.2) * (1 - np.exp(-t * 900))
    if kind == 'str': s = sum(2 * ((t * f * q) % 1) - 1 for q in (0.997, 1.0, 1.004)) / 3; return lp(s, 1900) * np.exp(-t * 7) * (1 - np.exp(-t * 180)) * 1.2
    return pluck(f, d, 0.6)


def groove(T, style='tense', stops=(), seed=0):
    """music bed of length T. stops: [(t0, t1)] silent holes (for a punchline)"""
    if style not in P: raise ValueError(f'music style "{style}" unknown: {" ".join(P)}')
    s = P[style]; n = int((T + 3) * SR); mu = np.zeros((n, 2)); dr = np.zeros((n, 2)); st = 60 / s['bpm'] / 4; soft = 0.6 if s.get('soft') else 1.0; cache = {}
    def note(kind, m, d):
        k = (kind, m, d)
        if k not in cache: cache[k] = _inst(kind, m, d)
        return cache[k]
    kick = _sweep(135, 44, 0.24, 0.45) * _env(int(0.24 * SR), 0.002, 14); sn = (bp(_noise(int(0.2 * SR), 21), 900, 6500) * _env(int(0.2 * SR), 0.001, 24) * 0.8 + _sweep(230, 160, 0.2) * _env(int(0.2 * SR), 0.001, 26) * 0.6); ht = hp(_noise(int(0.05 * SR), 22), 7000) * _env(int(0.05 * SR), 0.0006, 80)
    tom = _sweep(105, 52, 0.5, 0.5) * _env(int(0.5 * SR), 0.003, 7)
    bar = 0
    while bar * 16 * st < T:
        root, kd = s['ch'][bar % len(s['ch'])]; ch = [root + x for x in KIND[kd]]; b0 = bar * 16 * st; r = np.random.default_rng(seed * 100 + bar % 8)
        if s.get('pad'):
            d = 16 * st + 0.5; nn = int(d * SR); t = tt(nn); e = np.clip(np.minimum(t / 0.5, (d - t) / 0.6), 0, 1)
            for i, m in enumerate(ch[:3]):
                f = mtof(m + 12); x = lp(sum(2 * ((t * f * q + i * 0.3) % 1) - 1 for q in (0.996, 1.003)) / 2, 750) * e * 0.05 * s['pad']; add(mu, pan(x, -0.4 + 0.4 * i), b0)
        for i in range(16):
            t = b0 + i * st + (s['swing'] * st if i % 2 else 0)
            if s['bass'][i] == 'x':
                q = note('pluck', root - 12 if root > 47 else root, 0.42); add(mu, np.tanh(1.5 * q) * 0.17, t)
            if s['hit'][i] == 'x':
                for m in ch[1:3]: add(mu, pan(note(s['inst'], m + 12, 0.3) * 0.06, 0.2), t)
            if s['arp'][i] == 'x':
                m = ch[(i * 5 + bar * 3 + int(r.integers(0, 2))) % 4] + (24 if root < 50 else 12); add(mu, pan(note(s['inst'], m, 0.7) * (0.085 if i % 4 else 0.11), 0.45 * (-1) ** i), t)
            if s['kick'][i] == 'x': add(dr, (tom if s.get('tom') else kick) * 0.34 * soft, t)
            if s['snare'][i] == 'x': add(dr, pan((tom if s.get('tom') else sn) * 0.15 * soft, 0.1), t)
            if s['hat'][i] == 'x': add(dr, pan(ht * 0.05 * soft, -0.25), t)
        bar += 1
    x = reverb(mu, 0.22) + dr; g = np.ones(n); t = np.arange(n) / SR
    for a, b in stops: g *= 1 - np.clip(np.minimum((t - a) / 0.05, (b - t) / 0.12), 0, 1)
    g *= np.clip((T - t) / 0.5, 0, 1) ** 0.7
    return (x * g[:, None])[:int(T * SR)]


# ------------------------------------------------------------------ mix: voice in front, music clearly below, effects on the beat
def _rms(x):
    f = int(0.05 * SR); e = np.sqrt(np.mean(x[:len(x) // f * f].reshape(-1, f) ** 2, 1) + 1e-12); g = e[e > e.max() * 0.06]; return float(np.sqrt(np.mean(g ** 2))) if len(g) else 1e-6


def soundtrack(meta, tl, sounds, out_wav):
    """meta.music: "comic" | {"style": "comic", "level": 1.0, "stop": [["L4:wait", "L5"], ...]}  (cues are resolved in scene.js -> tl)"""
    T = tl['T']; n = int(T * SR); vo = np.zeros(n)
    for ln in tl['lines']:
        if not ln.get('file'): continue
        x = load_mono(ln['file']); x = x + 0.25 * bp(x, 2500, 5000) - 0.15 * hp(x, 7500); i = int(ln['t0'] * SR); j = min(n, i + len(x)); vo[i:j] += x[:j - i]
    vr = _rms(vo) if np.abs(vo).max() > 0 else 0.12; mu = meta.get('music') or 'tense'; mu = {'style': mu} if isinstance(mu, str) else mu
    m = groove(T, mu.get('style', 'tense'), [tuple(s) for s in tl.get('stops', [])], seed=mu.get('seed', len(meta.get('title', ''))))
    m *= vr / _rms(m.mean(1)) * 10 ** ((-15.5 + 20 * math.log10(max(0.05, mu.get('level', 1.0)))) / 20)
    # the music steps back a little while somebody speaks
    e = np.abs(vo); w = int(0.12 * SR); e = np.convolve(e, np.ones(w) / w, 'same'); act = np.clip(e / (vr * 0.5), 0, 1); act = np.convolve(act, np.ones(w * 2) / (w * 2), 'same'); m = m * (10 ** (-4.5 * act / 20))[:, None]
    fx = effects(T, sounds)[:n]; pk = max(0.2, float(np.percentile(np.abs(vo), 99.7))) if vr > 1e-5 and np.abs(vo).max() > 0 else 0.5
    x = np.stack([vo, vo], 1) + m + fx * pk * 1.05
    x = np.tanh(x / max(0.6, np.abs(vo).max() * 1.05) * 0.95) * 0.97
    tmp = str(out_wav) + '.raw.wav'; sf.write(tmp, x.astype(np.float32), SR); loudnorm(tmp, str(out_wav)); return out_wav
