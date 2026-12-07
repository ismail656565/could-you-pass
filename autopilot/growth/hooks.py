"""Hook-Engine (Growth Update V1).

Wählt pro Short einen Bild-Hook (≤ 5 Wörter, ab Frame 0) und einen gesprochenen Hook (≤ 8 Wörter),
die zum tatsächlichen Format passen, vermeidet Wiederholungen und wertet Hooks später gegen die Analytics aus.

    from growth import hooks
    h = hooks.pick('flagzoom', item_id='flag-zoom-1')      # {'text': ..., 'spoken': ..., 'key': ...}
    hooks.report()                                          # Tabelle Hook → Ø Views / stayed

Log: autopilot/growth/hook_log.json (wird nur beim echten Produzieren geschrieben, record=True).
Keine erfundenen Statistiken in Hooks ("Only 3% …" ist verboten).
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOG = HERE / 'hook_log.json'
REPORT = HERE.parent / 'analytics' / 'report.json'
DONE = HERE.parent / 'queue' / 'done'

# Formate → passende Mechanik-Tags
FORMAT_TAGS = {
    'flagduel': {'pick', 'real', 'generic'},
    'missingsymbol': {'pick', 'real', 'missing', 'detail', 'generic'},
    'upsidedown': {'pick', 'real', 'detail', 'generic'},
    'wrongcolor': {'pick', 'real', 'detail', 'generic'},
    'realfake': {'pick', 'real', 'detail', 'generic'},
    'flagzoom': {'zoom', 'generic'},
    'flagblitzshort': {'speed', 'generic'},
    'flagtrap': {'truefalse', 'detail', 'generic'},
    'oddflagout': {'odd', 'detail', 'generic'},
}

# Haupt-Mechanik je Format: Hooks mit diesem Tag werden bevorzugt
PRIMARY = {'missingsymbol': 'missing', 'flagzoom': 'zoom', 'flagblitzshort': 'speed', 'flagtrap': 'truefalse', 'oddflagout': 'odd',
           'upsidedown': 'detail', 'wrongcolor': 'detail', 'realfake': 'real', 'flagduel': 'pick'}

# (Schlüssel, Bild-Hook, gesprochener Hook, Tags) – Liste des Besitzers (Master-Prompt 07.12.) + Format-eigene
HOOKS = [
    ('spot-mistake', 'SPOT THE MISTAKE', 'One detail is wrong. Find it!', {'detail'}),
    ('which-real', 'WHICH ONE IS REAL?', 'Which flag actually belongs to this country?', {'real'}),
    ('trust-eyes', 'TRUST YOUR EYES', 'Look closely. Which one is correct?', {'real', 'pick'}),
    ('one-detail', 'ONE DETAIL IS WRONG', 'Can you spot the missing detail?', {'detail', 'missing'}),
    ('easy-look-again', 'EASY? LOOK AGAIN.', 'This looks easy. Look again!', {'detail', 'truefalse', 'real'}),
    ('beat-five', 'BEAT ALL FIVE', 'Can you get all five right?', {'generic'}),
    ('dont-rush', "DON'T PICK TOO FAST", 'Look carefully before you choose.', {'pick', 'real'}),
    ('missing-symbol', 'FIND THE MISSING SYMBOL', 'Which symbol belongs on this flag?', {'missing'}),
    ('how-good', 'HOW GOOD ARE YOU?', "Let's test your flag knowledge!", {'generic'}),
    ('no-second', 'NO SECOND CHANCES', "You've got three seconds to decide!", {'pick', 'real'}),
    # Flag Zoom
    ('zoom-before', 'GUESS BEFORE IT ZOOMS OUT', 'Name this flag before it zooms out!', {'zoom'}),
    ('zoom-close', 'TOO CLOSE TO TELL?', "It's zoomed in. Which flag is it?", {'zoom'}),
    ('zoom-tiny', 'ONE TINY PIECE', 'One tiny piece. Can you name it?', {'zoom'}),
    # Flag Blitz Short
    ('blitz-ten', 'ALL 10 IN 30 SECONDS', 'Ten flags, thirty seconds. Go!', {'speed'}),
    ('blitz-fast', 'NAME THEM FAST', 'Name every flag before it flips!', {'speed'}),
    ('blitz-score', 'HOW MANY OUT OF 10?', 'Keep count. How many can you name?', {'speed'}),
]


def _words(s):
    return len(re.findall(r"[A-Za-z0-9/?'’]+", s))


def validate():
    errs = []
    keys = set()
    for k, text, spoken, tags in HOOKS:
        if k in keys:
            errs.append(f'doppelter Schlüssel {k}')
        keys.add(k)
        if _words(text) > 5:
            errs.append(f'{k}: Bild-Hook > 5 Wörter')
        if _words(spoken) > 8:
            errs.append(f'{k}: gesprochener Hook > 8 Wörter')
        if re.search(r'\d+\s*%|only\s+\d|1 in \d', (text + ' ' + spoken).lower()):
            errs.append(f'{k}: unbelegte Statistik')
    for fmt, tags in FORMAT_TAGS.items():
        if not candidates(fmt):
            errs.append(f'kein Hook für {fmt}')
    return errs


def candidates(fmt):
    tags = FORMAT_TAGS.get(fmt, {'generic'})
    return [h for h in HOOKS if h[3] & tags]


def load_log():
    try:
        return json.loads(LOG.read_text(encoding='utf-8'))
    except Exception:
        return []


def pick(fmt, item_id=None, avoid_last=6, record=False, log=None):
    """bevorzugt format-spezifische Hooks, nie einen der letzten `avoid_last` Hooks, sonst den am seltensten genutzten"""
    log = load_log() if log is None else log
    recent = [e['key'] for e in log[-avoid_last:]]
    uses = {}
    for e in log:
        uses[e['key']] = uses.get(e['key'], 0) + 1
    cands = candidates(fmt)
    specific = [h for h in cands if 'generic' not in h[3]]
    pool = [h for h in specific if h[0] not in recent] or [h for h in cands if h[0] not in recent] or cands
    prim = PRIMARY.get(fmt)
    pool.sort(key=lambda h: (prim not in h[3], uses.get(h[0], 0), HOOKS.index(h)))
    k, text, spoken, _ = pool[0]
    if record:
        log.append({'key': k, 'format': fmt, 'item': item_id, 'text': text, 'spoken': spoken})
        LOG.write_text(json.dumps(log, indent=1, ensure_ascii=False), encoding='utf-8')
    return {'key': k, 'text': text, 'spoken': spoken}


def report():
    """Hook → Anzahl, Ø publicViews, Ø stayed (engagedShare) – nur Videos mit Daten; fehlende Werte = unavailable"""
    try:
        vids = {v['id']: v for v in json.loads(REPORT.read_text(encoding='utf-8'))['videos']}
    except Exception:
        vids = {}
    items = {}
    for d in DONE.glob('*.json'):
        try:
            it = json.loads(d.read_text(encoding='utf-8'))
        except Exception:
            continue
        items[it.get('id')] = it.get('uploaded', {}).get('videoId')
    rows = {}
    for e in load_log():
        vid = items.get(e.get('item'))
        v = vids.get(vid) if vid else None
        r = rows.setdefault(e['key'], {'n': 0, 'views': [], 'stayed': []})
        r['n'] += 1
        if v:
            if v.get('publicViews') not in (None, ''):
                r['views'].append(int(v['publicViews']))
            if v.get('engagedShare') is not None:
                r['stayed'].append(v['engagedShare'])
    out = {}
    for k, r in rows.items():
        out[k] = {
            'uses': r['n'],
            'avgViews': round(sum(r['views']) / len(r['views'])) if r['views'] else 'unavailable',
            'avgStayed': round(sum(r['stayed']) / len(r['stayed']), 3) if r['stayed'] else 'unavailable',
        }
    return out


if __name__ == '__main__':
    print(validate() or 'Hooks ok')
    print(json.dumps(report(), indent=1))
