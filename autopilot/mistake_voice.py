"""Stimmen + Zeitplan für „Mistake or Rule?“ (story.type "flagmistake", Remotion-Komposition "FlagMistake").
Aufruf:  python autopilot/mistake_voice.py stories/flagmistake-test-1.json
Je Runde (say): Zeichner-Ball gibt beim Zeichnen an (draw) → gezeichneter Ball reagiert kurz (react, optional)
→ Rate-Zeit (timing.think s) → Auflösung durch den gezeichneten Ball (answer) → Zeichner antwortet (after, optional).
Jede Figur hat ihre eigene Kokoro-Stimme. Schreibt Audio nach public/audio/<id>/ und Zeiten in round.lines."""
import json, sys
from pathlib import Path

AP = Path(__file__).parent
sys.path.insert(0, str(AP))
import flashlight_voice as fv  # clip() wiederverwenden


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
    dv = st['drawer'].get('voice') or 'am_puck'
    tm = st.get('timing') or {}
    draw, think, gap, tail = tm.get('draw', 2.4), tm.get('think', 2.2), tm.get('gap', 0.12), tm.get('tail', 0.45)
    t = 0.0
    for i, r in enumerate(st['rounds']):
        ov = r.get('voice') or 'bm_george'
        ok = r['verdict'] == 'rule'
        s = r['say']
        r['start'] = round(t, 2)
        lines = []

        def say(who, text, at, mood, n):
            dur = fv.clip(text, dv if who == 'drawer' else ov, d / f'r{i + 1}-{n}.mp3', 1.08)
            lines.append({'who': who, 'text': text, 'audio': f'audio/{sid}/r{i + 1}-{n}.mp3', 'start': round(at, 2), 'end': round(at + dur, 2), 'mood': mood})
            return at + dur

        e = say('drawer', s['draw'], t + 0.1, 'happy', 'draw')
        r['drawEnd'] = round(max(t + draw, e + 0.1), 2)
        t = r['drawEnd']
        if s.get('react'):
            t = say('owner', s['react'], t + 0.05, 'calm', 'react') + gap
        r['reveal'] = round(t + think, 2)
        t = say('owner', s['answer'], r['reveal'] + 0.3, 'happy' if ok else 'angry', 'answer')
        if s.get('after'):
            t = say('drawer', s['after'], t + gap, 'happy' if ok else 'sad', 'after')
        r['lines'] = lines
        r['end'] = round(t + tail, 2)
        t = r['end']
    st['durationInSeconds'] = round(t + (tm.get('outro', 1.0) if st.get('outro') else 0), 2)
    p.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding='utf8')
    return st['durationInSeconds']


if __name__ == '__main__':
    print(main(sys.argv[1]))
