"""Rotation Engine (Growth Update V1) – gegen Format-Ermüdung und Wiederholungen.

    python autopilot/growth/rotation.py 2026-12-15   → Empfehlung für 12:00 (bestes Format) und 16:00 (Experiment)

Regeln:
- Länder/Paare der letzten 14 Tage meiden (Queue + done), kein Land 2× am selben Tag.
- Hooks, die in den letzten 10 Shorts ≥ 3× liefen, sperren (Hook-Engine nutzt dieselbe Log-Datei).
- Ermüdung je Format = Median 72-h-Views der letzten 3 Folgen ÷ Median der ersten 2 Folgen. Bewertet wird erst ab
  3 Folgen mit 72-h-Wert (kleine Stichprobe → keine Überreaktion auf ein einzelnes schwaches Video).
- 12:00 = bestes nicht-ermüdetes Format (72-h-Median); 16:00 = neues Format mit den wenigsten Tests.
"""
import datetime as dt
import json
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
Q = HERE.parent / 'queue'
sys.path.insert(0, str(HERE.parent))
from growth import analytics_v2, hooks  # noqa: E402

NEW_FORMATS = ['flagzoom', 'flagblitzshort', 'flagtrap', 'oddflagout', 'mysterymap']
READY = {'flagzoom', 'flagblitzshort'}  # Renderer vorhanden (Growth V1); Rest = geplant
FATIGUE_LIMIT = 0.45


def _items():
    for f in sorted(list(Q.glob('*.json')) + list((Q / 'done').glob('*.json'))):
        try:
            yield f.name[:10], json.loads(f.read_text(encoding='utf-8'))
        except Exception:
            continue


def recent_usage(day, days=14):
    d0 = dt.date.fromisoformat(day)
    countries, pairs, same_day = {}, set(), set()
    for date, it in _items():
        try:
            d = dt.date.fromisoformat(date)
        except ValueError:
            continue
        if not (d0 - dt.timedelta(days=days) <= d <= d0):
            continue
        for r in (it.get('story') or {}).get('rounds', []) or []:
            cs = []
            for k in ('a', 'b'):
                if isinstance(r.get(k), dict) and r[k].get('flag'):
                    cs.append(r[k]['flag'].replace('fake/', '').split('-')[0])
            if r.get('flag'):
                cs.append(r['flag'].replace('fake/', '').split('-')[0])
            for c in cs:
                countries[c] = max(countries.get(c, date), date)
                if d == d0:
                    same_day.add(c)
            if len(cs) == 2:
                pairs.add(tuple(sorted(cs)))
    return countries, pairs, same_day


def allowed_country(c, day, min_gap=7):
    countries, _, same_day = recent_usage(day)
    if c in same_day:
        return False
    last = countries.get(c)
    return not last or (dt.date.fromisoformat(day) - dt.date.fromisoformat(last)).days >= min_gap


def fatigue():
    a = analytics_v2.build()
    by = {}
    for r in sorted(a['videos'], key=lambda r: r['published'] or ''):
        if r['format'] == 'short' and isinstance(r['viewsAt']['72h'], int):
            by.setdefault(r['family'], []).append(r['viewsAt']['72h'])
    out = {}
    for fam, v in by.items():
        if len(v) < 3:
            out[fam] = {'n': len(v), 'ratio': 'unavailable', 'median72h': 'unavailable'}
            continue
        first, last = statistics.median(v[:2]), statistics.median(v[-3:])
        out[fam] = {'n': len(v), 'ratio': round(last / first, 2) if first else 'unavailable', 'median72h': statistics.median(v), 'last3': last}
    return out


def overused_hooks(window=10, limit=3):
    log = hooks.load_log()[-window:]
    cnt = {}
    for e in log:
        cnt[e['key']] = cnt.get(e['key'], 0) + 1
    return sorted(k for k, n in cnt.items() if n >= limit)


def recommend(day):
    fat = fatigue()
    ok = {k: v for k, v in fat.items() if isinstance(v['median72h'], (int, float)) and k not in ('other', 'truesize')}
    def score(k):  # aktuelle Stärke (letzte 3 Folgen), ermüdete Formate mit Abschlag statt Sperre
        v = ok[k]
        tired = isinstance(v['ratio'], float) and v['ratio'] < FATIGUE_LIMIT
        return v.get('last3', v['median72h']) * (0.7 if tired else 1.0)
    pool = ok
    best = max(pool, key=score) if pool else 'missingsymbol'
    tests = {f: fat.get(f, {}).get('n', 0) for f in NEW_FORMATS if f in READY}
    exp = min(tests, key=lambda f: (tests[f], NEW_FORMATS.index(f))) if tests else None
    return {
        'date': day,
        '12:00': {'format': best, 'why': pool.get(best)},
        '16:00': {'format': exp, 'why': f'neues Format, bisher {tests.get(exp, 0)} Uploads'},
        '21:00': 'pausiert (Testplan 14 Tage)',
        'fatigued': sorted(k for k, v in ok.items() if isinstance(v['ratio'], float) and v['ratio'] < FATIGUE_LIMIT),
        'overusedHooks': overused_hooks(),
    }


if __name__ == '__main__':
    day = sys.argv[1] if len(sys.argv) > 1 else dt.date.today().isoformat()
    print(json.dumps(recommend(day), indent=1, ensure_ascii=False))
    print(json.dumps(fatigue(), indent=1))
