"""Stimme + Zeitplan für „Flag Story“ (story.type "flagstory", Remotion-Komposition "FlagStory", src/FlagStory.tsx).
Aufruf:  python autopilot/flagstory_voice.py stories/<id>.json
Je Szene ("beat") spricht die Kanalstimme (Kokoro) den Satz `text`; die Szene dauert Sprechzeit + `hold`
(Standard 0,35 s, bei `question: true` die Denkpause `think`, Standard 2,0 s). Danach folgt der Abspann (`outroSec`).
Schreibt Audio nach public/audio/<id>/b<n>.mp3 sowie start/end/audio je Szene, Wortzeiten (captions) und
durationInSeconds zurück in die Story. Wortzeiten wie flashlight_voice.py (nach Zeichenlänge verteilt)."""
import json, sys
from pathlib import Path

AP = Path(__file__).parent
sys.path.insert(0, str(AP))
import flashlight_voice as fv  # clip() + words() wiederverwenden


def main(path, autopilot_module=None):
    if autopilot_module is not None:
        fv.ap = autopilot_module
    else:
        import autopilot as ap_mod
        fv.ap = ap_mod
    ap = fv.ap
    p = Path(path)
    st = json.loads(p.read_text(encoding='utf8'))
    sid = st['id']
    d = ap.ROOT / 'public' / 'audio' / sid
    d.mkdir(parents=True, exist_ok=True)
    narrator = st.get('voice') or ap.DEFAULT_VOICE
    tm = st.get('timing') or {}
    lead = tm.get('lead', 0.15)  # Sprechbeginn nach Szenenstart (Übergang 0,6 s läuft parallel)
    t, caps = 0.0, []
    for i, b in enumerate(st['beats']):
        b['start'] = round(t, 2)
        text = (b.get('text') or '').strip()
        dur = 0.0
        if text:
            dur = fv.clip(text, narrator, d / f'b{i + 1}.mp3', b.get('speed', tm.get('speed', 1.05)))
            b['audio'] = f'audio/{sid}/b{i + 1}.mp3'
            caps += fv.words(text, t + lead, dur)
        pause = b.get('think', tm.get('think', 2.0)) if b.get('question') else b.get('hold', tm.get('hold', 0.35))
        b['end'] = round(t + lead + dur + pause, 2)
        t = b['end']
    # Audio startet in FlagStory.tsx bei beat.start → Vorlauf in die Datei verschieben
    for b in st['beats']:
        b['audioDelay'] = lead
    st['captions'] = caps
    st['durationInSeconds'] = round(t + (tm.get('outroSec', 1.2) if st.get('outro') else 0.2), 2)
    p.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding='utf8')
    print('Dauer', st['durationInSeconds'], 's')
    return st


if __name__ == '__main__':
    main(sys.argv[1])
