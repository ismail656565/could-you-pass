"""Retention-Auswertung + Länder-Check der Warteschlange → autopilot/analytics/retention.md

    python autopilot/growth/retention.py

1. Je Short: Ø angesehen und Verlust pro Runde (aus den Retention-Kurven in report*.json).
2. Test E60: hängen bekannte Länder in Runde 1–3 mit den Views zusammen? (laufend neu berechnet)
3. Warnt vor Folgen in der Warteschlange ohne bekanntes Land in Runde 1–3.
Nur lesen/berichten, ändert keine Videos und bricht nie einen Lauf ab.
"""
import json
import statistics as st
from pathlib import Path

AP = Path(__file__).resolve().parent.parent
AN, QUEUE = AP / 'analytics', AP / 'queue'
# Länder, deren Flagge viele kennen (Festlegung 22.12.; nicht nachträglich an Ergebnisse anpassen)
KNOWN = set('in cn br us pk mx jp ph de gb tr fr it es ar ca co ua kr id ng bd eg vn th pl za sa'.split())


def flag_of(r):
    side = r[r['winner']] if isinstance(r.get('winner'), str) and isinstance(r.get(r['winner']), dict) else r
    return (side.get('flag') or '').replace('fake/', '')[:2]


def known(story):
    return sum(flag_of(r) in KNOWN for r in (story.get('rounds') or [])[:3])


def load():
    items, vids = {}, {}
    for f in (QUEUE / 'done').glob('*.json'):
        try:
            d = json.loads(f.read_text(encoding='utf-8'))
        except ValueError:
            continue
        if (d.get('uploaded') or {}).get('videoId'):
            items[d['uploaded']['videoId']] = d
    for f in sorted(AN.glob('report-2*.json')) + [AN / 'report.json']:
        try:
            rep = json.loads(f.read_text(encoding='utf-8'))
        except (ValueError, OSError):
            continue
        for v in rep.get('videos', []):
            o = vids.setdefault(v.get('id'), {})
            o.update({k: x for k, x in v.items() if x not in (None, [], {})})
    return [(v, items[i]) for i, v in vids.items() if i in items]


def views(v):
    return int(v.get('publicViews') or 0)


def losses(v, story):
    """Verlust je Runde in Prozentpunkten (Kurve hat 1-%-Schritte)"""
    c, total = [p[1] for p in v.get('retention') or []], story.get('durationInSeconds')
    if len(c) < 97 or not total:
        return []
    at = lambda t: c[min(96, max(0, round(t / total * 100) - 1))]  # noqa: E731 – letztes Stück bricht technisch ein
    return [round((at(r['start']) - at(r['end'])) * 100) for r in story['rounds'] if 'start' in r and 'end' in r]


def table(title, groups):
    out = [f'## {title}', '', '| Gruppe | Shorts | Median Views | Ø angesehen | ≥ 4.000 Views |', '|---|---|---|---|---|']
    for k, l in groups:
        if l:
            out.append(f"| {k} | {len(l)} | {st.median(views(v) for v, _ in l):.0f} | {st.mean(v['averageViewPercentage'] for v, _ in l):.0f} % | {sum(views(v) >= 4000 for v, _ in l)} |")
    return out + ['']


def main():
    data = [(v, d) for v, d in load() if d['story'].get('rounds') and (v.get('durationSec') or 99) < 61
            and v.get('averageViewPercentage') and views(v) > 100]
    out = ['# Retention (automatisch)', '', 'Nur Shorts mit Analytics-Daten (2–3 Tage Verzug). Zusammenhang ist kein Beweis für die Ursache.', '']
    out += table('Ø angesehen → Views', [(n, [x for x in data if lo <= x[0]['averageViewPercentage'] < hi]) for n, lo, hi in
                 (('< 75 %', 0, 75), ('75–82 %', 75, 82), ('82–88 %', 82, 88), ('≥ 88 %', 88, 999))])
    duel = [x for x in data if x[1]['story'].get('type') == 'flagduel']
    out += table('E60: bekannte Länder in Runde 1–3 (Duelle)', [(str(n), [x for x in duel if known(x[1]['story']) == n]) for n in range(4)])
    new = [x for x in data if (x[0].get('published') or '') >= '2026-12-22' and x[1]['story'].get('type') in ('flagzoom', 'flagblitzshort', 'flagduel') and x[1]['story'].get('mode') != 'shape']
    if new:
        out += table('E60 ab 22.12. (alle Formate)', [('mind. 2 bekannte', [x for x in new if known(x[1]['story']) >= 2]), ('0–1 bekannte', [x for x in new if known(x[1]['story']) < 2])])
    out += ['## Letzte 15 Shorts: Verlust je Runde (Prozentpunkte)', '', '| Datum | Titel | Views | Ø angesehen | Verlust R1 / R2 / … |', '|---|---|---|---|---|']
    for v, d in sorted(data, key=lambda x: x[0].get('published') or '')[-15:]:
        out.append(f"| {(v.get('published') or '')[:10]} | {v['title'][:50].replace('|', '/')} | {views(v)} | {v['averageViewPercentage']:.0f} % | {' / '.join(map(str, losses(v, d['story']))) or '–'} |")
    out += ['', '## Warteschlange: kein bekanntes Land in Runde 1–3', '']
    for f in sorted(QUEUE.glob('2*.json')):
        s = json.loads(f.read_text(encoding='utf-8'))['story']
        if s.get('type') in ('flagzoom', 'flagblitzshort', 'flagduel') and s.get('mode') != 'shape' and known(s) == 0:
            out.append(f'- {f.stem}')
    (AN / 'retention.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
    print('retention.md geschrieben,', len(data), 'Shorts')


if __name__ == '__main__':
    main()
