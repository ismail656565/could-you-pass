"""Shorts → Long Zuordnung (Growth Update V1).

Ergebnis:
- autopilot/growth/related_videos.json  – {Short-ID: {short, long, family, done}} mit echten YouTube-IDs
- autopilot/growth/RELATED_TASKS.md     – manuelle Liste für YouTube Studio

Prüfung API (07.12.2026): In der offiziellen YouTube Data API v3 (videos-Ressource: snippet, status,
contentDetails, …) gibt es kein Feld für das „Related video“ eines Shorts; YouTube beschreibt das Setzen nur in
YouTube Studio / der YouTube-App (support.google.com/youtube/answer/14075157). Deshalb: keine Automatik,
keine Umgehung – nur Aufgabenliste. Erledigte Einträge bitte in related_videos.json auf "done": true setzen.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DONE = HERE.parent / 'queue' / 'done'
OUT = HERE / 'related_videos.json'
TASKS = HERE / 'RELATED_TASKS.md'

# Format-Familie → passendes, öffentliches 16:9-Long (echte IDs aus queue/done)
LONG_FOR = {
    'missingsymbol': '-3u73GL9nC4',   # V3: Spot the Missing Symbol – 50 Rounds
    'upsidedown': '-3u73GL9nC4',
    'wrongcolor': '-3u73GL9nC4',
    'realfake': '-3u73GL9nC4',
    'flagduel': 'gBT-go8jH8M',        # Flag Quiz: 100 Flags in 3 Seconds (16:9)
    'flagladder': 'gBT-go8jH8M',
    'flashlight': 'gBT-go8jH8M',
    'blackwhite': 'gBT-go8jH8M',
    'flagblitzshort': 'gBT-go8jH8M',
    'countryshape': 'gBT-go8jH8M',
    'flagzoom': '-3u73GL9nC4',        # V3 enthält eine Zoom-Bonusrunde
}
# NICHT als Ziel: -rRvYCmBA9Q („Can You Pass the Flag Test? … 40 Rounds“) – wurde im Hochformat gerendert (Bug 5.12.)


def build(since='2026-12-01'):
    import sys
    sys.path.insert(0, str(HERE.parent))
    from growth.analytics_v2 import family
    old = {}
    try:
        old = json.loads(OUT.read_text(encoding='utf-8'))
    except Exception:
        pass
    titles = {}
    rows = {}
    for f in sorted(DONE.glob('*.json')):
        if f.name[:10] < since:
            continue
        it = json.loads(f.read_text(encoding='utf-8'))
        vid = it.get('uploaded', {}).get('videoId')
        if not vid:
            continue
        titles[vid] = it['youtube']['title']
        st = it.get('story', {})
        if st.get('format') == 'long':
            continue
        fam = family(it.get('id'))
        lid = LONG_FOR.get(fam)
        if not lid:
            continue
        rows[vid] = {'short': vid, 'long': lid, 'family': fam, 'date': f.name[:10],
                     'done': bool(old.get(vid, {}).get('done'))}
    OUT.write_text(json.dumps(rows, indent=1, ensure_ascii=False), encoding='utf-8')
    lines = ['# Related Video – manuelle Aufgaben (YouTube Studio)', '',
             'Die YouTube Data API kann das „Related video“ von Shorts nicht setzen → bitte manuell:',
             'YouTube Studio → Inhalte → Shorts → Short öffnen → Details → „Related video“ → Long auswählen → Speichern.',
             'Danach in related_videos.json „done“: true setzen (oder mir Bescheid geben).', '',
             '| Datum | Short | Short-ID | → Long-ID | Long |', '|---|---|---|---|---|']
    longs = {}
    for f in DONE.glob('*.json'):
        it = json.loads(f.read_text(encoding='utf-8'))
        if it.get('uploaded', {}).get('videoId'):
            longs[it['uploaded']['videoId']] = it['youtube']['title']
    for vid, r in sorted(rows.items(), key=lambda x: x[1]['date'], reverse=True):
        if r['done']:
            continue
        lines.append(f"| {r['date']} | {titles[vid][:48]} | `{vid}` | `{r['long']}` | {longs.get(r['long'], '')[:45]} |")
    TASKS.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    return rows


if __name__ == '__main__':
    r = build()
    print(len(r), 'Shorts zugeordnet →', OUT, TASKS)
