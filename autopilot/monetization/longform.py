"""Countryball-Longfilme: Ziel 1 pro Woche. Automatische Produktion bleibt AUS, bis alle Bedingungen erfüllt sind.

    python autopilot/monetization/longform.py     zeigt, was noch fehlt
"""
import datetime as dt
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def cfg():
    return json.loads((HERE / 'config.json').read_text(encoding='utf-8'))['longform']


def missing(c=None):
    c = cfg() if c is None else c
    m = []
    if c.get('engineTestPassed') is not True or not c.get('engineTestEvidence'):
        m.append('Countryball-Engine noch nicht erfolgreich getestet')
    if not c.get('ownerApprovedAt'):
        m.append('Freigabe des Besitzers für die Automatik fehlt')
    if c.get('automaticProduction') is not True:
        m.append('automatische Produktion ist ausgeschaltet')
    return m


def done_this_week(today, done):
    d = dt.date.fromisoformat(today)
    n = 0
    for f in Path(done).glob('*.json'):
        try:
            it = json.loads(f.read_text(encoding='utf-8'))
            if (it.get('story') or {}).get('format') == 'long' and dt.date.fromisoformat(it['uploaded']['at'][:10]).isocalendar()[:2] == d.isocalendar()[:2]:
                n += 1
        except (ValueError, KeyError, TypeError):
            continue
    return n


def allowed(today, done, c=None):
    c = cfg() if c is None else c
    m = missing(c)
    if m:
        return False, '; '.join(m)
    n = done_this_week(today, done)
    if n >= int(c.get('targetPerWeek', 1)):
        return False, f'diese Woche schon {n} langes Video'
    return True, ''


if __name__ == '__main__':
    m = missing()
    print('Automatische Longfilme:', 'bereit' if not m else 'noch nicht bereit')
    for x in m:
        print(' -', x)
    sys.exit(0)
