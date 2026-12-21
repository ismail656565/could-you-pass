"""Analytics Engine V2 (Growth Update V1) – baut aus den vorhandenen Tages-Reports eine vergleichbare Auswertung.

Quelle: autopilot/analytics/report-YYYY-MM-DD.json (vom Autopiloten über die offizielle YouTube Data/Analytics API).
Was die API heute liefert (geprüft im Report): publicViews, views, engagedViews, engagedShare (= stayed to watch),
averageViewPercentage, averageViewDuration, likes, comments, subscribersGained, trafficSources, retention.
NICHT verfügbar: impressions / CTR (HttpError 400 im bestehenden Abruf), shares (nicht abgefragt) → "unavailable".
Fehlende Werte werden nie als 0 gespeichert.

    python autopilot/growth/analytics_v2.py   → autopilot/analytics/analytics_v2.json (+ Konsolenübersicht)
"""
import datetime as dt
import glob
import json
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
AN = HERE.parent / 'analytics'
DONE = HERE.parent / 'queue' / 'done'
OUT = AN / 'analytics_v2.json'
U = 'unavailable'
AGES = {'24h': 1.0, '72h': 3.0, '7d': 7.0, '14d': 14.0}

FAMILIES = [
    ('missing-symbol', 'missingsymbol'), ('flag-duel', 'flagduel'), ('upside-down', 'upsidedown'),
    ('wrong-color', 'wrongcolor'), ('real-fake-flag', 'realfake'), ('flashlight', 'flashlight'),
    ('flag-ladder', 'flagladder'), ('bw-flag', 'blackwhite'), ('flag-zoom', 'flagzoom'), ('country-shape', 'countryshape'),
    ('flag-blitz-short', 'flagblitzshort'), ('guess-language', 'guesslanguage'), ('flag-blitz', 'flagblitz'),
    ('spot-real-flag', 'realfake'), ('map-lie', 'truesize'),
]


def family(item_id):
    for pre, fam in FAMILIES:
        if (item_id or '').startswith(pre):
            return fam
    return 'other'


def _val(v):
    return U if v is None or v == '' else v


def load_items():
    items = {}
    for f in DONE.glob('*.json'):
        try:
            it = json.loads(f.read_text(encoding='utf-8'))
        except Exception:
            continue
        vid = it.get('uploaded', {}).get('videoId')
        if not vid:
            continue
        st = it.get('story', {})
        flags = set()
        for r in st.get('rounds', []) or []:
            for k in ('a', 'b'):
                if isinstance(r.get(k), dict) and r[k].get('flag'):
                    flags.add(r[k]['flag'].replace('fake/', '').split('-')[0])
            if r.get('flag'):
                flags.add(r['flag'].replace('fake/', '').split('-')[0])
        items[vid] = {
            'item': it.get('id'),
            'family': family(it.get('id')),
            'format': 'long' if st.get('format') == 'long' or it.get('format') == 'long' else 'short',
            'publishAt': it.get('publishAt') or U,
            'hook': (st.get('hook') or {}).get('key') if isinstance(st.get('hook'), dict) else U,
            'countries': sorted(flags) or U,
            'thumbVariant': (it.get('thumbTest') or {}).get('current', U),
        }
    return items


def snapshots():
    """{videoId: [(alter_in_tagen, video_dict), …]} aus allen Tages-Reports"""
    snaps = {}
    for f in sorted(glob.glob(str(AN / 'report-*.json'))):
        try:
            r = json.loads(Path(f).read_text(encoding='utf-8'))
            fetched = dt.datetime.fromisoformat(r['fetched'])
        except Exception:
            continue
        for v in r.get('videos', []):
            try:
                pub = dt.datetime.fromisoformat(v['published'].replace('Z', '+00:00')).replace(tzinfo=None) + dt.timedelta(hours=1)
            except Exception:
                continue
            age = (fetched - pub).total_seconds() / 86400
            snaps.setdefault(v['id'], []).append((age, v))
    return snaps


def at_age(series, days, tol=0.6):
    """Views zum Alter `days` (nächster Report innerhalb ±tol·days), sonst unavailable"""
    best = None
    for age, v in series:
        if abs(age - days) <= max(0.5, tol * days) and (best is None or abs(age - days) < abs(best[0] - days)):
            best = (age, v)
    if not best or best[1].get('publicViews') in (None, ''):
        return U
    return int(best[1]['publicViews'])


def build():
    items = load_items()
    snaps = snapshots()
    latest = {}
    try:
        for v in json.loads((AN / 'report.json').read_text(encoding='utf-8'))['videos']:
            latest[v['id']] = v
    except Exception:
        pass
    rows = []
    for vid, meta in items.items():
        v = latest.get(vid)
        if not v:
            continue
        views = v.get('views')
        subs = v.get('subscribersGained')
        row = {
            'videoId': vid, **meta, 'title': v.get('title'), 'published': v.get('published'),
            'lengthSec': _val(v.get('durationSec')),
            'publicViews': _val(v.get('publicViews')), 'views': _val(views), 'engagedViews': _val(v.get('engagedViews')),
            'stayedToWatch': _val(v.get('engagedShare')), 'avgPercentViewed': _val(v.get('averageViewPercentage')),
            'avgViewDurationSec': _val(v.get('averageViewDuration')), 'likes': _val(v.get('likes')), 'comments': _val(v.get('comments')),
            'shares': U, 'subscribersGained': _val(subs),
            'subsPer1k': round(subs * 1000 / views, 2) if isinstance(views, int) and views > 0 and isinstance(subs, int) else U,
            'impressions': U, 'ctr': U,
            'trafficSources': v.get('trafficSources') or U,
            'viewsAt': {k: at_age(snaps.get(vid, []), d) for k, d in AGES.items()},
        }
        if meta['format'] == 'long':
            avd = v.get('averageViewDuration')
            # Schätzung öffentliche Long-Stunden (zählen für YPP, Shorts nicht) – Analytics-Views × Ø-Dauer
            row['watchHoursEstimate'] = round(views * avd / 3600, 2) if isinstance(views, int) and isinstance(avd, (int, float)) else U
        rows.append(row)
    fam = {}
    for r in rows:
        if r['format'] != 'short':
            continue
        f = fam.setdefault(r['family'], {'n': 0, '72h': [], 'stayed': [], 'subs1k': []})
        f['n'] += 1
        if isinstance(r['viewsAt']['72h'], int):
            f['72h'].append(r['viewsAt']['72h'])
        if isinstance(r['stayedToWatch'], float):
            f['stayed'].append(r['stayedToWatch'])
        if isinstance(r['subsPer1k'], float):
            f['subs1k'].append(r['subsPer1k'])
    summary = {
        k: {
            'uploads': f['n'],
            'median72h': statistics.median(f['72h']) if len(f['72h']) >= 3 else U,
            'median72hN': len(f['72h']),
            'avgStayed': round(statistics.mean(f['stayed']), 3) if f['stayed'] else U,
            'subsPer1k': round(statistics.mean(f['subs1k']), 2) if f['subs1k'] else U,
        }
        for k, f in fam.items()
    }
    longs = [r for r in rows if r['format'] == 'long']
    out = {
        'built': dt.datetime.now().isoformat(timespec='minutes'),
        'notes': {
            'impressions/ctr': 'unavailable – YouTube Analytics liefert im bestehenden Abruf HttpError 400; Werte nur aus Studio-Screenshots (learnings.md)',
            'shares': 'unavailable – wird im bestehenden Abruf nicht abgefragt',
            'watchHoursEstimate': 'nur Longs; Schätzung views × Ø-Wiedergabedauer. Die qualifizierte Zahl für YPP steht nur in YouTube Studio (Monetarisierung).',
            'median72h': 'erst ab 3 Videos mit vergleichbarem Alter, sonst unavailable',
        },
        'formatSummary': summary,
        'longWatchHoursEstimate': round(sum(r['watchHoursEstimate'] for r in longs if isinstance(r.get('watchHoursEstimate'), float)), 1),
        'videos': rows,
    }
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding='utf-8')
    return out


if __name__ == '__main__':
    o = build()
    print('Videos:', len(o['videos']), '| Long-Stunden (Schätzung):', o['longWatchHoursEstimate'])
    for k, v in sorted(o['formatSummary'].items(), key=lambda x: -(x[1]['median72h'] if isinstance(x[1]['median72h'], (int, float)) else 0)):
        print(f"{k:16} n={v['uploads']:2}  72h-Median={v['median72h']} (n={v['median72hN']})  stayed={v['avgStayed']}  Abos/1k={v['subsPer1k']}")
