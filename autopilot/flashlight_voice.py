"""Stimmen + Zeitplan für „Flashlight Flag Quiz“ (story.type "flashlight", Remotion-Komposition "FlashlightFlag").
Aufruf:  python autopilot/flashlight_voice.py stories/flashlight-1.json
Ablauf je Runde: Sprecher (Kanalstimme) → Lichtkegel wandert über die dunkle Flagge (sweep s) →
die drei Länder-Bälle (cast, je eigene Kokoro-Stimme) raten → Auflösung (oder bei "open": „Comment your answer!“).
Schreibt Audio nach public/audio/<id>/ und die Zeiten (Sekunden) + Wortzeiten für die Untertitel zurück in die Story."""
import json, subprocess, sys
from pathlib import Path
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
AP = Path(__file__).parent
sys.path.insert(0, str(AP))
ap = None


def clip(text, voice, out, speed=1.05):
    wav = out.with_suffix('.wav')
    wav.write_bytes(ap.kokoro_wav(text, voice, speed))
    subprocess.run([FF, '-y', '-loglevel', 'error', '-i', str(wav), '-af',
                    'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-15:TP=-1.5:LRA=11',
                    '-ar', '44100', '-b:a', '160k', str(out)], check=True)
    wav.unlink()
    r = subprocess.run([FF, '-i', str(out)], capture_output=True, text=True).stderr
    h, m, s = r.split('Duration: ')[1].split(',')[0].split(':')
    return int(h) * 3600 + int(m) * 60 + float(s)


def words(text, start, dur):
    """Wortzeiten grob nach Zeichenlänge verteilen (für 1-Wort-Untertitel)"""
    ws = text.split()
    tot = sum(len(w) + 2 for w in ws)
    t, out = start, []
    for w in ws:
        d = dur * (len(w) + 2) / tot
        out.append({'w': w, 's': round(t, 2), 'e': round(t + d, 2)})
        t += d
    return out


def main(path, autopilot_module=None):
    global ap
    if autopilot_module is not None:
        ap = autopilot_module
    else:
        import autopilot as ap_mod
        ap = ap_mod
    p = Path(path)
    st = json.loads(p.read_text(encoding='utf8'))
    sid = st['id']
    d = ap.ROOT / 'public' / 'audio' / sid
    d.mkdir(parents=True, exist_ok=True)
    narrator = st.get('voice') or ap.DEFAULT_VOICE
    tm = st.get('timing') or {}
    sweep, gap, tail = tm.get('sweep', 3.4), tm.get('gap', 0.12), tm.get('tail', 0.5)
    t, caps, n = 0.0, [], 0
    for i, r in enumerate(st['rounds']):
        r['start'] = round(t, 2)
        n += 1
        dq = clip(r['lines']['q'], narrator, d / f'q{i + 1}.mp3')
        r['qAudio'] = f'audio/{sid}/q{i + 1}.mp3'
        caps += words(r['lines']['q'], t, dq)
        r['lightStart'] = round(t + dq + 0.1, 2)
        r['lightEnd'] = round(r['lightStart'] + r.get('sweep', sweep), 2)
        t = r['lightEnd'] + 0.15
        for k, g in enumerate(r.get('guesses', [])):
            who = st['cast'][g['who']]
            dg = clip(g['text'], who['voice'], d / f'g{i + 1}-{k + 1}.mp3', 1.1)
            g['audio'], g['start'], g['end'] = f'audio/{sid}/g{i + 1}-{k + 1}.mp3', round(t, 2), round(t + dg, 2)
            caps += [dict(c, who=g['who']) for c in words(g['text'], t, dg)]
            t += dg + gap
        r['reveal'] = round(t + 0.15, 2)
        da = clip(r['lines']['a'], narrator, d / f'a{i + 1}.mp3')
        r['aAudio'] = f'audio/{sid}/a{i + 1}.mp3'
        r['aStart'] = round(r['reveal'] + (0.1 if r.get('open') else 0.45), 2)
        caps += words(r['lines']['a'], r['aStart'], da)
        r['end'] = round(r['aStart'] + da + (tm.get('outro', 1.2) if r.get('open') else tail), 2)
        t = r['end']
    st['captions'] = caps
    st['durationInSeconds'] = round(t, 2)
    p.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding='utf8')
    print('Dauer', st['durationInSeconds'], 's')


if __name__ == '__main__':
    main(sys.argv[1])
