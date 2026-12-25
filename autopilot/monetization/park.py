"""Folgen umkehrbar parken: verschiebt Dateien, ändert und löscht nichts.

    python autopilot/monetization/park.py park "Grund" DATEI ...
    python autopilot/monetization/park.py list
    python autopilot/monetization/park.py restore DATEI [--date JJJJ-MM-TT]

Ohne --date kommt die Datei mit altem Namen zurück. Liegt ihr Datum in der Vergangenheit, würde sie sofort hochgeladen –
dann ist --date Pflicht.
"""
import datetime as dt
import hashlib
import json
import re
import sys
from pathlib import Path

QUEUE = Path(__file__).resolve().parent.parent / 'queue'


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _man(q):
    f = q / 'parked' / 'manifest.json'
    return f, (json.loads(f.read_text(encoding='utf-8')) if f.exists() else {})


def _save(f, m):
    f.write_text(json.dumps(m, indent=1, ensure_ascii=False, sort_keys=True), encoding='utf-8')


def park(names, reason, q=QUEUE, day=None):
    q = Path(q)
    (q / 'parked').mkdir(parents=True, exist_ok=True)
    f, m = _man(q)
    names = [Path(n).name for n in names]
    for n in names:  # erst alles prüfen, dann verschieben
        if not (q / n).is_file():
            raise FileNotFoundError(f'nicht in der Warteschlange: {n}')
        if (q / 'parked' / n).exists():
            raise FileExistsError(f'schon geparkt: {n}')
    for n in names:
        m[n] = {'grund': reason, 'geparktAm': day or dt.date.today().isoformat(), 'sha256': sha(q / n)}
        (q / n).rename(q / 'parked' / n)
    _save(f, m)
    return names


def restore(name, q=QUEUE, date=None, today=None):
    q, name = Path(q), Path(name).name
    f, m = _man(q)
    src = q / 'parked' / name
    if name not in m or not src.is_file():
        raise FileNotFoundError(f'nicht geparkt: {name}')
    if sha(src) != m[name]['sha256']:
        raise ValueError(f'Datei wurde seit dem Parken verändert: {name}')
    new = re.sub(r'^\d{4}-\d{2}-\d{2}', dt.date.fromisoformat(date).isoformat(), name) if date else name
    if new[:10] < (today or dt.date.today().isoformat()):
        raise ValueError('Datum liegt in der Vergangenheit, bitte --date angeben')
    if (q / new).exists():
        raise FileExistsError(f'gibt es schon: {new}')
    src.rename(q / new)
    m.pop(name)
    _save(f, m)
    return q / new


def main(a):
    if a[:1] == ['park'] and len(a) > 2:
        print('geparkt:', len(park(a[2:], a[1])))
    elif a[:1] == ['list']:
        for n, i in sorted(_man(QUEUE)[1].items()):
            print(n, '–', i['grund'])
    elif a[:1] == ['restore'] and len(a) in (2, 4):
        print('zurück:', restore(a[1], date=a[3] if len(a) == 4 and a[2] == '--date' else None))
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
