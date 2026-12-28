"""Stimme + Zeitplan für „Mistake or Rule?“ (story.type "flagmistake", Remotion-Komposition "FlagMistake").
Aufruf:  python autopilot/mistake_voice.py stories/flagmistake-test-1.json
Je Runde: Sprecher stellt die Frage, während der Ball zeichnet (mind. timing.draw s) → Rate-Zeit (timing.think s)
→ Auflösung + Erklärung. Schreibt Audio nach public/audio/<id>/ und Zeiten + Wortzeiten zurück in die Story."""
import json, sys
from pathlib import Path

AP = Path(__file__).parent
sys.path.insert(0, str(AP))
import flashlight_voice as fv  # clip() und words() wiederverwenden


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
    draw, think, tail = tm.get('draw', 2.6), tm.get('think', 2.4), tm.get('tail', 0.5)
    t, caps = 0.0, []
    for i, r in enumerate(st['rounds']):
        r['start'] = round(t, 2)
        dq = fv.clip(r['lines']['q'], narrator, d / f'q{i + 1}.mp3')
        r['qAudio'] = f'audio/{sid}/q{i + 1}.mp3'
        caps += fv.words(r['lines']['q'], t + 0.05, dq)
        r['drawEnd'] = round(t + max(draw, dq + 0.2), 2)
        r['reveal'] = round(r['drawEnd'] + think, 2)
        da = fv.clip(r['lines']['a'], narrator, d / f'a{i + 1}.mp3')
        r['aAudio'] = f'audio/{sid}/a{i + 1}.mp3'
        r['aStart'] = round(r['reveal'] + 0.35, 2)
        caps += fv.words(r['lines']['a'], r['aStart'], da)
        r['end'] = round(r['aStart'] + da + tail, 2)
        t = r['end']
    st['captions'] = caps
    st['durationInSeconds'] = round(t + (tm.get('outro', 1.0) if st.get('outro') else 0), 2)
    p.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding='utf8')
    return st['durationInSeconds']


if __name__ == '__main__':
    print(main(sys.argv[1]))
