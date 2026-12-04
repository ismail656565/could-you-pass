"""Stimme + Zeitplan für ein Short im Layout "atlas" (Remotion-Komposition "TrueSize").
Aufruf:  python autopilot/atlas_voice.py stories/map-lie-1.json
Liest hookLine und rounds[].lines aus der Story, spricht sie mit der Kanalstimme (Kokoro, kostenlos),
legt die Clips in public/audio/<id>/ ab und schreibt die Zeiten (Sekunden) zurück in die Story."""
import json, subprocess, sys
from pathlib import Path
import imageio_ffmpeg
ap = None  # Modul autopilot (wird von produce_one übergeben; beim direkten Aufruf importiert)

FF = imageio_ffmpeg.get_ffmpeg_exe()
THINK, MOVE, TAIL, HOOK_PAD, OUTRO = 2.4, 1.5, 0.55, 0.25, 2.2


def clip(text, out):
    wav = out.with_suffix('.wav')
    wav.write_bytes(ap.kokoro_wav(text, ap.DEFAULT_VOICE, 1.04))
    # Stille an den Rändern kappen, auf einheitliche Lautheit bringen
    subprocess.run([FF, '-y', '-loglevel', 'error', '-i', str(wav), '-af',
                    'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-15:TP=-1.5:LRA=11',
                    '-ar', '44100', '-b:a', '160k', str(out)], check=True)
    wav.unlink()
    r = subprocess.run([FF, '-i', str(out)], capture_output=True, text=True).stderr
    h, m, s = r.split('Duration: ')[1].split(',')[0].split(':')
    return int(h) * 3600 + int(m) * 60 + float(s)


def main(path, autopilot_module=None):
    global ap
    if autopilot_module is not None:
        ap = autopilot_module
    elif ap is None:
        sys.path.insert(0, str(Path(__file__).parent))
        import autopilot as ap_mod
        ap = ap_mod
    p = Path(path)
    story = json.loads(p.read_text(encoding='utf8'))
    sid = story['id']
    d = ap.ROOT / 'public' / 'audio' / sid
    d.mkdir(parents=True, exist_ok=True)
    tm = story.get('timing') or {}
    think, move, tail = tm.get('think', THINK), tm.get('move', MOVE), tm.get('tail', TAIL)
    outro = tm.get('outro', OUTRO)  # Schlusskarte: kurz halten, sonst wischen alle am Ende weg (Retention-Kurve flag-duel-1)
    long = story.get('format') == 'long'
    t = 0.0
    if story.get('type') == 'flagladder':
        # Flag Ladder (FlagLadder.tsx): Hook-Satz ab 0 s, je Runde optional q (ab Start) + a (ab Auflösung)
        lt = story.get('timing') or {}
        l_think, l_rev = lt.get('think', 2.2), lt.get('reveal', 1.5)
        if (story.get('hookLine') or '').strip():
            dur = clip(story['hookLine'], d / 'hook.mp3')
            story['hook'] = {'audio': f'audio/{sid}/hook.mp3', 'end': round(dur + 0.1, 2)}
            t = dur + 0.1
        else:
            t = lt.get('intro', 1.6)
        for i, r in enumerate(story['rounds']):
            r['start'] = round(t, 2)
            dq = 0.0
            if (r.get('q') or '').strip():
                dq = clip(r['q'], d / f'q{i + 1}.mp3')
                r['qAudio'] = f'audio/{sid}/q{i + 1}.mp3'
            r['reveal'] = round(t + max(0.35 + r.get('think', l_think), dq + 0.9), 2)
            end = r['reveal'] + l_rev
            if (r.get('a') or '').strip():
                da = clip(r['a'], d / f'a{i + 1}.mp3')
                r['aAudio'] = f'audio/{sid}/a{i + 1}.mp3'
                end = max(end, r['reveal'] + da + 0.25)
            r['end'] = round(end, 2)
            t = end
        story['durationInSeconds'] = round(t + 0.5, 2)
        p.write_text(json.dumps(story, indent=1, ensure_ascii=False), encoding='utf8')
        print('Dauer', story['durationInSeconds'], 's')
        return
    if story.get('type') == 'flagduel' and not (story.get('hookLine') or '').strip():
        # Flag Duel ohne Vorrede: erste gesprochene Worte = Frage 1 (Retention in Sekunde 1)
        story['hook'] = {'start': 0.0, 'end': 0.0}
    else:
        dur = clip(story['hookLine'], d / 'hook.mp3')
        story['hook'] = {'audio': f'audio/{sid}/hook.mp3', 'start': 0.0, 'end': round(dur + HOOK_PAD, 2)}
    t = story['hook']['end']
    for i, r in enumerate(story['rounds']):
        dq = clip(r['lines']['q'], d / f'q{i + 1}.mp3')
        da = clip(r['lines']['a'], d / f'a{i + 1}.mp3')
        last = i == len(story['rounds']) - 1
        r['start'] = round(t, 2)
        r['qAudio'], r['aAudio'] = f'audio/{sid}/q{i + 1}.mp3', f'audio/{sid}/a{i + 1}.mp3'
        r['thinkStart'] = round(t + dq + 0.1, 2)
        r['reveal'] = round(r['thinkStart'] + r.get('think', think), 2)  # optional pro Runde kürzer (schwerer)
        r['moveEnd'] = round(r['reveal'] + move, 2)
        # Antwort wird gesprochen, sobald die Form unterwegs ist
        r['aStart'] = round(r['reveal'] + 0.55, 2)
        r['end'] = round(max(r['moveEnd'] + 1.6, r['aStart'] + da) + (outro if last and not long else tail), 2)
        t = r['end']
    if long and story.get('outroLine'):
        # Abspann: Auswertung + Abo-Zeile, danach Standzeit für die YouTube-Endkarten
        do = clip(story['outroLine'], d / 'outro.mp3')
        story['outro'] = {'start': round(t, 2), 'audio': f'audio/{sid}/outro.mp3'}
        t = t + do + float(story.get('outroHold', 6.0))
    story['durationInSeconds'] = round(t, 2)
    p.write_text(json.dumps(story, indent=1, ensure_ascii=False), encoding='utf8')
    print('Dauer', story['durationInSeconds'], 's')


if __name__ == '__main__':
    main(sys.argv[1])
