"""WATCH – feste Messpunkte (24 h, 48 h, 7 und 28 Tage) für alle Kanäle mit Zugang. Nur lesend: ändert oder löscht kein Video.

  python autopilot/watch.py            alle Kanäle (eigener Schritt in studio-intel.yml, zweimal täglich)

Was:      studio/analytics/watchlist.json (dauerhaft, z. B. Exit 13) plus jedes öffentliche Video der letzten 30 Tage
Ergebnis: studio/analytics/watch/<video-id>.json   je Messpunkt genau ein Eintrag, der nie überschrieben wird
          studio/analytics/watch/profile-<kanal>.md  Messwerte, Rechnung und Hypothesen getrennt
          studio/analytics/watch/reach-<kanal>.json  Impressionen und Klickrate je Tag (YouTube Reporting API, kostenlos)

live      = Aufrufe/Likes/Kommentare aus der Data-API; nur wenn der Lauf nah genug am Messpunkt war, sonst "liveMissed".
analytics = Werte und Kurve vom Tag der Veröffentlichung bis zum Messpunkt. Analytics rechnet in ganzen Tagen und hängt nach,
            deshalb wird erst LAG Tage später abgefragt. Fehlt etwas, bleibt es leer ("open"); es wird nichts geschätzt.
reach     = Impressionen und CTR. Die Analytics-API liefert sie nicht (HTTP 400), nur die Reach-Berichte der Reporting-API.
            YouTube erzeugt sie erst, seit der Berichtsauftrag besteht, plus 30 Tage rückwirkend."""
import csv
import datetime as dt
import io
import json
import re
import statistics
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'studio' / 'analytics'
POINTS = {'24h': 1, '48h': 2, '7d': 7, '28d': 28}
LIVE_SLACK = 18                # Stunden: ein Live-Wert, der später kommt, gehört nicht mehr zu diesem Messpunkt
AUTO_DAYS, BUDGET = 30, 75     # automatisch beobachtetes Alter in Tagen; Sekunden je Kanal, der Rest kommt im nächsten Lauf
MIN_VIEWS, MIN_N = 100, 5      # darunter gilt eine Zahl im Profil nicht als belastbar
REACH = 'channel_reach_basic_a1'
LAG, GIVE_UP = 3, 21          # Tage: so lange warten; danach gilt eine fehlende Kurve als "nicht geliefert"
METRICS = 'views,engagedViews,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,likes,comments,shares,subscribersGained,subscribersLost'


def _iso(s):
    return dt.datetime.fromisoformat(s.replace('Z', '+00:00'))


def _rows(a, vid, start, end, metrics, **kw):
    r = a.reports().query(ids='channel==MINE', startDate=start, endDate=end, metrics=metrics, filters=f'video=={vid}', **kw).execute()
    return [h['name'] for h in r.get('columnHeaders', [])], r.get('rows') or []


def measure(rec, live, a, now):
    """ergänzt rec['points'] um alles, was jetzt fällig ist; gibt True zurück, wenn etwas neu ist"""
    pub, new = _iso(rec['published']), False
    for name, days in POINTS.items():
        age = (now - pub).total_seconds() / 3600
        if age < days * 24:
            continue
        p = rec['points'].setdefault(name, {})
        if 'live' not in p and 'liveMissed' not in p:
            if age > days * 24 + LIVE_SLACK:
                p['liveMissed'] = True
            else:
                p['live'] = dict(live, ageHours=round(age, 1), taken=now.strftime('%Y-%m-%dT%H:%MZ'))
            new = True
        end = (pub + dt.timedelta(days=days)).date()
        late = (now.date() - end).days
        if a is None or late < LAG or p.get('state') in ('complete', 'no curve delivered'):
            continue
        s, e = pub.date().isoformat(), end.isoformat()
        try:
            if 'analytics' not in p:
                h, r = _rows(a, rec['id'], s, e, METRICS)
                if r:
                    p['analytics'] = dict(zip(h, r[0]), startDate=s, endDate=e)
                    new = True
            if 'curve' not in p:
                _, r = _rows(a, rec['id'], s, e, 'audienceWatchRatio,relativeRetentionPerformance', dimensions='elapsedVideoTimeRatio')
                if len(r) >= 10:
                    p['curve'] = [[round(x[0], 4), round(x[1], 4), round(x[2], 4) if len(x) > 2 and x[2] is not None else None] for x in sorted(r)]
                    new = True
            if 'traffic' not in p:
                _, r = _rows(a, rec['id'], s, e, 'views', dimensions='insightTrafficSourceType', sort='-views')
                if r:
                    p['traffic'] = {x[0]: x[1] for x in r}
                    new = True
        except Exception as ex:                                             # nächster Lauf versucht es wieder
            print(f"watch {rec['id']} {name}: {_clean(ex)}")
        st = 'complete' if 'analytics' in p and 'curve' in p else 'no curve delivered' if late > GIVE_UP else 'open'
        if p.get('state') != st:
            p['state'], new = st, True
    return new


def _said(lines, sec):
    """Satz, der bei dieser Sekunde läuft (Satz-Zeiten speichert produce.py beim Upload)"""
    for t0, t1, text in reversed(lines or []):
        if sec >= t0 - 0.2:
            return text
    return ''


def _seconds(iso):
    m = re.match(r'P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', iso or '')
    d, h, mi, s = (int(x or 0) for x in m.groups()) if m else (0, 0, 0, 0)
    return d * 86400 + h * 3600 + mi * 60 + s


def drops(curve, sec, lines=None, top=2):
    """steilste Verluste ab Sekunde 1, mindestens 3 s auseinander: [(Sekunde, Punkte, Satz)] – Rechnung aus der Kurve"""
    out = []
    for loss, t in sorted(((100 * (a[1] - b[1]), b[0] * sec) for a, b in zip(curve, curve[1:]) if b[0] * sec >= 1 and b[0] < 0.97), reverse=True):
        if loss <= 0 or len(out) == top:
            break
        if all(abs(t - o[0]) >= 3 for o in out):
            out.append((round(t, 1), round(loss, 1), _said(lines, t)))
    return out


def studio_lines(cid, root=ROOT):
    f = root / 'studio' / 'channels' / cid / 'state.json'
    ups = json.loads(f.read_text(encoding='utf-8')).get('uploads', {}) if f.exists() else {}
    return {u['video_id']: u['lines'] for u in ups.values() if u.get('video_id') and u.get('lines')}


# ---------------------------------------------------------------- Impressionen und Klickrate
def reach(cid, rp, fetch, out=OUT):
    """legt einmalig den kostenlosen Berichtsauftrag an und liest neue Tagesberichte; gibt {video: {tag: [impressionen, ctr]}} zurück"""
    f = out / 'watch' / f'reach-{cid}.json'
    d = json.loads(f.read_text(encoding='utf-8')) if f.exists() else {'seen': [], 'videos': {}}
    job = next((j for j in rp.jobs().list().execute().get('jobs', []) if j['reportTypeId'] == REACH), None)
    if not job:
        job = rp.jobs().create(body={'reportTypeId': REACH, 'name': 'watch reach'}).execute()
        print(f'{cid}: Berichtsauftrag für Impressionen/CTR angelegt, erste Daten nach 1–2 Tagen')
    reps, tok = [], None
    while True:
        r = rp.jobs().reports().list(jobId=job['id'], pageToken=tok).execute()
        reps += r.get('reports', [])
        tok = r.get('nextPageToken')
        if not tok:
            break
    new = sorted((r for r in reps if r['id'] not in d['seen']), key=lambda r: r['createTime'])      # neuere Fassung ersetzt ältere
    for r in new:
        for row in csv.DictReader(io.StringIO(fetch(r['downloadUrl']))):
            d['videos'].setdefault(row['video_id'], {})[row['date']] = [int(float(row['video_thumbnail_impressions'] or 0)), float(row['video_thumbnail_impressions_ctr'] or 0)]
    d['seen'] = [r['id'] for r in reps]
    if new or not f.exists():
        f.write_text(json.dumps(d, separators=(',', ':')), encoding='utf-8')
    print(f'{cid}: Reach-Berichte {len(new)} neu, {len(reps)} vorhanden')
    return d['videos']


def add_reach(rec, days):
    """Impressionen/CTR bis zum Messpunkt, nur wenn die Tagesberichte den ganzen Zeitraum abdecken; CTR nach Impressionen gewichtet"""
    new = False
    pub = _iso(rec['published']).date()
    have = {dt.datetime.strptime(k, '%Y%m%d').date() if '-' not in k else dt.date.fromisoformat(k): v for k, v in days.items()}
    for name, n in POINTS.items():
        p, end = rec['points'].get(name), pub + dt.timedelta(days=n)
        if p is None or 'reach' in p or not have or max(have) < end or min(have) > pub + dt.timedelta(days=1):
            continue
        w = [v for k, v in have.items() if k <= end]
        imp = sum(v[0] for v in w)
        p['reach'] = {'impressions': imp, 'ctr': round(sum(v[0] * v[1] for v in w) / imp, 5) if imp else None}
        new = True
    return new


# ---------------------------------------------------------------- Profil je Kanal
def profile(cid, recs, lines):
    """Messwerte und Rechnung; Ursachen stehen nur als offene Hypothese da, nie als Ergebnis"""
    L = [f'# Messprofil {cid}', '', 'Automatisch von `autopilot/watch.py`. Gemessen = YouTube-Zahl, Rechnung = daraus abgeleitet, Hypothese = ungeprüft.', '', '## Gemessen (Median je Messpunkt)', '',
         f'Belastbar erst ab {MIN_N} Videos mit je {MIN_VIEWS} Aufrufen. Je Punkt zählen andere Videos, deshalb die Zeilen nicht als Verlauf lesen.', '', '| Art | Punkt | Videos | Aufrufe | Ø gesehen % | Ø Sekunden | Abos netto | Impressionen | CTR (wie geliefert) | Belastbar |', '|---|---|---:|---:|---:|---:|---:|---:|---:|---|']
    med = lambda x: f'{statistics.median(x):.4g}' if x else '–'
    for kind, test in (('Short', lambda s: s <= 180), ('Lang', lambda s: s > 180)):
        for name in POINTS:
            P = [r['points'][name] for r in recs if test(_seconds(r['duration'])) and r['points'].get(name, {}).get('analytics')]
            if not P:
                continue
            g = lambda k: [p['analytics'][k] for p in P if p['analytics'].get(k) is not None]
            R = [p['reach'] for p in P if p.get('reach')]
            ok = sum(v >= MIN_VIEWS for v in g('views')) >= MIN_N
            net = [p['analytics'].get('subscribersGained', 0) - p['analytics'].get('subscribersLost', 0) for p in P]
            L.append(f"| {kind} | {name} | {len(P)} | {med(g('views'))} | {med(g('averageViewPercentage'))} | {med(g('averageViewDuration'))} | {med(net)} | {med([r['impressions'] for r in R])} | {med([r['ctr'] for r in R if r['ctr'] is not None])} | {'ja' if ok else 'nein'} |")
    src = {}
    for r in recs:
        p = next((r['points'][n] for n in reversed(POINTS) if r['points'].get(n, {}).get('traffic')), None)
        for k, v in (p['traffic'] if p else {}).items():
            src[k] = src.get(k, 0) + v
    if src:
        L += ['', '**Zugriffsquellen** (Anteil der Aufrufe, neuester Messpunkt je Video): ' + ', '.join(f'{k} {100 * v / sum(src.values()):.0f} %' for k, v in sorted(src.items(), key=lambda x: -x[1])[:6])]
    L += ['', '## Rechnung: steilste Abbrüche', '', '| Video | Punkt | Aufrufe | Abbruch | gesprochen |', '|---|---|---:|---|---|']
    n = len(L)
    for r in sorted(recs, key=lambda r: r['published'], reverse=True):
        name = next((n for n in reversed(POINTS) if r['points'].get(n, {}).get('curve')), None)
        if name and len(L) < n + 40:
            p = r['points'][name]
            for t, loss, said in drops(p['curve'], _seconds(r['duration']), lines.get(r['id'])):
                L.append(f"| {r['title'][:50].replace('|', '/')} | {name} | {int(p.get('analytics', {}).get('views', 0))} | {t} s (−{loss}) | {said.replace('|', '/') or '–'} |")
    if len(L) == n:
        L.append('| noch keine Kurve | – | – | – | – |')
    L += ['', '## Hypothesen', '', 'Die Zahlen zeigen, wo Zuschauer gehen, nicht warum. Eine Ursache gilt erst, wenn ein weiteres Video sie bestätigt.', '']
    return '\n'.join(L)


def run(cid, y, a, now=None, out=OUT, ids=(), reach_days=None, budget=BUDGET):
    """ids = neueste Uploads des Kanals; davon zählen automatisch alle öffentlichen der letzten AUTO_DAYS Tage"""
    now, t0 = now or dt.datetime.now(dt.timezone.utc), time.monotonic()
    f = out / 'watchlist.json'
    fixed = {w['id']: w for w in (json.loads(f.read_text(encoding='utf-8')) if f.exists() else []) if w['channel'] == cid}
    want = list(fixed) + [i for i in ids if i not in fixed]
    if not want:
        return 0
    n, late = 0, 0
    (out / 'watch').mkdir(parents=True, exist_ok=True)
    items = {}
    for i in range(0, len(want), 50):
        r = y.videos().list(part='snippet,statistics,status,contentDetails', id=','.join(want[i:i + 50])).execute()
        items.update({v['id']: v for v in r.get('items', [])})
    for vid in want:
        v = items.get(vid)
        if not v or v['status']['privacyStatus'] != 'public':               # geplant oder privat: die Uhr läuft noch nicht
            continue
        q = out / 'watch' / f'{vid}.json'
        if vid not in fixed and not q.exists() and (now - _iso(v['snippet']['publishedAt'])).days > AUTO_DAYS:
            continue
        rec = json.loads(q.read_text(encoding='utf-8')) if q.exists() else {'id': vid, 'channel': cid, 'episode': fixed.get(vid, {}).get('episode', ''), 'points': {}}
        rec.update(title=v['snippet']['title'], published=v['snippet']['publishedAt'], duration=v['contentDetails']['duration'])
        st = v['statistics']
        live = {'views': int(st.get('viewCount', 0)), 'likes': int(st.get('likeCount', 0)), 'comments': int(st.get('commentCount', 0))}
        if time.monotonic() - t0 > budget:                                 # Live-Werte trotzdem sichern, Analytics später
            late += 1
            new = measure(rec, live, None, now)
        else:
            new = measure(rec, live, a, now)
        new = add_reach(rec, (reach_days or {}).get(vid, {})) or new
        if new:
            tmp = q.with_suffix('.tmp')
            tmp.write_text(json.dumps(rec, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
            tmp.replace(q)
            n += 1
    print(f'{cid}: {len(want)} Videos geprüft, {n} mit neuen Messpunkten' + (f', {late} auf den nächsten Lauf verschoben' if late else ''))
    return n


def channel(ch, token):
    """ein Kanal mit eigener Verbindung; gibt False zurück, wenn er nicht gelesen werden konnte"""
    import intel
    import studio as S
    cid = ch['id']
    try:
        c = S.creds(refresh_token=token)
        y = S._build('youtube', 'v3', c)
        item = y.channels().list(part='snippet,contentDetails', mine=True).execute()['items'][0]
        if not S.matches(ch, item['snippet']['title']):
            print(f'{cid}: falscher Kanal, übersprungen')
            return True
        days = {}
        try:
            from google.auth.transport.requests import AuthorizedSession
            http = AuthorizedSession(c)

            def fetch(url):
                r = http.get(url, timeout=60)
                r.raise_for_status()
                return r.text
            days = reach(cid, S._build('youtubereporting', 'v1', c), fetch)
        except Exception as ex:
            print(f'{cid}: Impressionen/CTR nicht verfügbar: {_clean(ex)}')
        run(cid, y, S._build('youtubeAnalytics', 'v2', c), ids=intel._uploads(y, item, 60), reach_days=days)
        recs = [r for r in (json.loads(p.read_text(encoding='utf-8')) for p in (OUT / 'watch').glob('*.json') if not p.name.startswith('reach-') and p.stat().st_size) if r['channel'] == cid]
        (OUT / 'watch' / f'profile-{cid}.md').write_text(profile(cid, recs, studio_lines(cid)), encoding='utf-8')
        return True
    except Exception as ex:
        print(f'{cid}: Fehler {type(ex).__name__} {_clean(ex)}')
        return False


def _clean(ex):
    t = str(ex)
    if 'has not been used in project' in t or 'accessNotConfigured' in t or 'SERVICE_DISABLED' in t:
        return 'die Schnittstelle ist im Google-Cloud-Projekt nicht eingeschaltet'
    return re.sub(r'\d{9,}', '…', re.sub(r'https?://[^ ]+', '', t)).replace('\n', ' ')[:200]


def main():
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import studio as S
    toks = S.tokens()
    (OUT / 'watch').mkdir(parents=True, exist_ok=True)
    todo = [ch for ch in S.registry() if ch['id'] in toks]
    print('ohne Zugang: ' + (', '.join(ch['id'] for ch in S.registry() if ch['id'] not in toks) or 'keiner'))
    with ThreadPoolExecutor(3) as ex:
        ok = list(ex.map(lambda ch: channel(ch, toks[ch['id']]), todo))
    return 0 if all(ok) else 1


if __name__ == '__main__':
    sys.exit(main())
