"""Monetization Guard für COULD YOU PASS? – interne Prüfung, KEINE Freigabe oder Aussage von YouTube.

    python autopilot/monetization/guard.py --queue            alle geplanten Folgen prüfen
    python autopilot/monetization/guard.py --plan DATEI ...   einzelne Dateien prüfen (vor dem Einreihen)
    python autopilot/monetization/guard.py --report           autopilot/analytics/monetization.md schreiben

Beobachtungsmodus (Besitzer 25.12.2026):
- SPERREN nur diese drei Regeln: ungeklärte Nutzungsrechte, unbelegte Statistiken, eindeutige Duplikate.
- Alles andere (Textähnlichkeit, Look-Anteil, Erklärwörter …) ist ein interner WARNWERT und sperrt nie.
- Ein Quiz braucht keine Handlung. Fehlende Handlung ist weder Sperre noch Warnung.
Es gibt absichtlich keinen Schalter, der Warnwerte zu Sperren macht: Das kommt erst nach Kalibrierung und Freigabe.
"""
import datetime as dt
import fnmatch
import json
import re
import sys
import unicodedata
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import audio_db  # noqa: E402

AP = HERE.parent
ROOT = AP.parent
QUEUE = AP / 'queue'
DONE = QUEUE / 'done'
PUB = ROOT / 'public'
LEDGER = HERE / 'ledger.jsonl'
REPORT = AP / 'analytics' / 'monetization.md'
DISCLAIMER = ('Interne Einschätzung von COULD YOU PASS?. Keine Freigabe, Prüfung oder Zusage von YouTube. '
              'Über die Monetarisierung entscheidet allein YouTube.')
OK, WARN, BLOCK = 'intern unauffällig', 'interner Hinweis', 'gesperrt'


def load(name):
    return json.loads((HERE / name).read_text(encoding='utf-8'))


def config():
    return load('config.json')


# ------------------------------------------------------------------ Inhalte lesen
def _rows(story):
    return [r for r in (story.get('rounds') or []) + (story.get('segments') or []) if isinstance(r, dict)]


def spoken(item):
    """alles, was gesprochen wird, in Reihenfolge"""
    s, out = item.get('story') or {}, []
    hook = s.get('hook')
    out.append(s.get('hookLine'))
    if isinstance(hook, dict):
        out.append(hook.get('spoken'))
    for l in item.get('lines') or []:
        out += [l.get('q'), l.get('a')] if isinstance(l, dict) else [l]
    for r in _rows(s):
        l = r.get('lines') or {}
        out += [l.get('q'), l.get('a')] + [r.get(k) for k in ('q', 'a', 'line', 'fact')]
        out += [g.get('text') for g in r.get('guesses') or []]
    out += [b.get('text') for b in s.get('beats') or [] if isinstance(b, dict)]  # Flag Story: Satz je Szene
    out += [s.get('outroLine'), item.get('outroLine')]
    return [t for t in out if isinstance(t, str) and t.strip()]


def headline_texts(item):
    """Titel, Hook, Thumbnail & Co. – hier braucht jede Zahl über das Publikum einen Beleg"""
    y, s = item.get('youtube') or {}, item.get('story') or {}
    hook = s.get('hook')
    out = [y.get('title'), s.get('title'), s.get('kicker'), s.get('teaser'), s.get('header'), s.get('hookText'),
           s.get('ctaText'), s.get('outroText'), s.get('outroSub'), s.get('thumbText'), s.get('thumbBadge')]
    out += [hook.get('text'), hook.get('spoken')] if isinstance(hook, dict) else [hook]
    out += list(s.get('thumbTexts') or [])
    tp = item.get('thumbProps')
    if tp:
        out.append(json.dumps(tp, ensure_ascii=False))
    return [t for t in out if isinstance(t, str) and t.strip()]


def tasks(item):
    """Aufgaben-Schlüssel: Flaggenpaar, Kartenpaar, Flagge je Mechanik oder Fragetext"""
    s, k = item.get('story') or {}, set()
    typ = f"{s.get('type')}:{s.get('mode') or ''}"
    for r in _rows(s):
        a, b = r.get('a'), r.get('b')
        if isinstance(a, dict) and isinstance(b, dict) and 'flag' in a:
            k.add('paar:' + '|'.join(sorted([a['flag'], b.get('flag', '')])) + ':' + str(r.get('target', '')).lower())
        elif isinstance(a, dict) and isinstance(b, dict) and 'shape' in a:
            k.add('karte:' + '|'.join(sorted([a['shape'], b.get('shape', '')])))
        elif r.get('flags'):
            k.add('paar:' + '|'.join(sorted(map(str, r['flags']))) + ':' + str(r.get('target', '')).lower())
        elif r.get('flag'):
            k.add(f"{typ}:{r['flag']}")
    if s.get('type') == 'flagstory':  # Flag Story: Aufgabe = Flagge + gezeigter Zustand (z. B. Rückseite)
        for b in s.get('beats') or []:
            st = b.get('state') or {} if isinstance(b, dict) else {}
            if b.get('question') and st.get('flag'):
                k.add(f"{typ}:{st['flag']}:{st.get('side') or ''}{':flipY' if st.get('flipY') else ''}")
    for q in s.get('questions') or []:
        ans, c = [norm(a) for a in q.get('answers') or []], q.get('correct')
        # gleiche Frage zählt nur mit gleicher Lösung als gleiche Aufgabe (Vergleichsquiz: gleiche Frage, andere Länder)
        sol = '|'.join(sorted(ans)) if len(ans) <= 2 else ans[c] if isinstance(c, int) and 0 <= c < len(ans) else ''
        k.add('frage:' + norm(q.get('q', '')) + '=' + sol)
    return k


def look(item):
    s = item.get('story') or {}
    t = s.get('type') or s.get('layout') or 'unbekannt'
    if t == 'quiz':
        t = f"quiz/{s.get('layout') or 'standard'}"
    return 'zwei-flaggen-duell' if t == 'flagduel' else t + ('/' + s['mode'] if s.get('mode') else '')


def norm(t):
    t = unicodedata.normalize('NFKD', str(t or '')).lower().replace('**', '')
    t = re.sub(r'#\w+', lambda m: m.group() if m.group()[1:].isdigit() else ' ', t)
    return re.sub(r'[^\w]+', ' ', t).strip()


# ------------------------------------------------------------------ SPERRE 1: Rechte
ASSET = re.compile(r'^(?:public/)?((?:sfx|music|bilder|broll|balls|audio|longv3|wt|video|voice|flags)/[^\s"]+\.(?:svg|png|jpe?g|webp|gif|mp4|webm|mov|wav|mp3|m4a|ogg))$', re.I)
MEDIA = re.compile(r'\.(?:svg|png|jpe?g|webp|gif|mp4|webm|mov|wav|mp3|m4a|ogg)$', re.I)


def _strings(o):
    if isinstance(o, dict):
        for v in o.values():
            yield from _strings(v)
    elif isinstance(o, (list, tuple)):
        for v in o:
            yield from _strings(v)
    elif isinstance(o, str):
        yield o


def _values(o, keys):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in keys:
                yield k, v
            yield from _values(v, keys)
    elif isinstance(o, (list, tuple)):
        for v in o:
            yield from _values(v, keys)


def rights_problems(item, assets=None, credits=None):
    assets = assets or load('assets.json')
    if credits is None:
        credits = json.loads((AP / 'image-credits.json').read_text(encoding='utf-8'))
    s, y, bad = item.get('story') or {}, item.get('youtube') or {}, []
    files = set()
    for t in _strings(s):
        m = ASSET.match(t.strip())
        if m:
            files.add(m.group(1))
        elif MEDIA.search(t.strip()) and ' ' not in t.strip():
            bad.append(f'Datei ohne Rechte-Eintrag: {t.strip()[:90]}')
    for k, v in _values(s, ('flag', 'realFlag', 'flags')):
        for f in ([v] if isinstance(v, str) else v if isinstance(v, list) else []):
            if isinstance(f, str) and f:
                files.add(f'flags/{f}.svg')
                if not (PUB / 'flags' / f'{f}.svg').exists():
                    bad.append(f'Flagge fehlt: {f}')
    files |= set((assets.get('engineAssets') or {}).get(s.get('type'), []))
    desc = y.get('description') or ''
    for f in sorted(files):
        if f.startswith('bilder/'):
            if f not in credits:
                bad.append(f'Bild ohne Nachweis: {f}')
            elif credits[f] not in desc:
                bad.append(f'Bildnachweis fehlt in der Beschreibung: {credits[f]}')
            continue
        if f.startswith(('sfx/', 'longv3/', 'music/')):  # Ton: zentrale Audio-Lizenzdatenbank mit Prüfsumme
            why = audio_db.problem(f, PUB)
            if why:
                bad.append(why)
            elif audio_db.credit_needed(f) and audio_db.credit_needed(f) not in desc:
                bad.append(f'Ton-Nachweis fehlt in der Beschreibung: {audio_db.credit_needed(f)}')
            continue
        hit = next((a for a in assets['assets'] if fnmatch.fnmatch(f, a['match'])
                    and (not a.get('noSubdirs') or f.count('/') == a['match'].count('/'))), None)
        if not hit:
            bad.append(f'Datei ohne Rechte-Eintrag: {f}')
        elif hit.get('status') != 'belegt' or not hit.get('source'):
            bad.append(f"Nutzungsrecht ungeklärt: {f}" + (f" ({hit['note']})" if hit.get('note') else ''))
        elif hit.get('credit') and hit['credit'] not in desc:
            bad.append(f"Nachweis fehlt in der Beschreibung: {hit['credit']}")
    if any(v for _, v in _values(s, ('broll',))):
        bad.append('Fremdclip-Suche (broll) ist gesperrt, bis jeder Clip einzeln geprüft ist')
    if (item.get('tts') or 'kokoro') != 'kokoro':
        bad.append(f"Stimme {item['tts']}: Lizenz nicht belegt / kostenpflichtig – nur Kokoro")
    if s.get('layout') == 'stick':
        bad.append('Layout stick nutzt einen kostenpflichtigen KI-Clip-Dienst (LTX)')
    if item.get('thumbFile') and not any(a.get('match') == item['thumbFile'] and a.get('status') == 'belegt' for a in assets['assets']):
        bad.append(f"Vorschaubild ohne Rechte-Eintrag: {item['thumbFile']}")
    return bad


# ------------------------------------------------------------------ SPERRE 2: unbelegte Statistiken
_NUM = r'(?:\d+|two|three|four|five|six|seven|eight|nine|ten|twenty|fifty|a hundred|hundred|a thousand|thousand)'
_WHO = r'(?:people|adults|viewers|players|humans|americans|europeans|students|kids|of you|of us|everyone)'
CLAIMS = [
    re.compile(rf'\b(?:only\s+)?(?:1|one)\s+(?:in|out of)\s+(?!(?:1\d|20)\d\d\b){_NUM}\b', re.I),
    re.compile(rf'\b\d+(?:[.,]\d+)?\s*(?:%|percent)\s*(?:of\s+)?(?:all\s+)?(?:{_WHO}|get|gets|fail|fails|miss|wrong|can.?t|cannot|don.?t|will)\b', re.I),
    re.compile(rf'\b{_NUM}(?:[ -]\w+)?\s+percent\s+(?:of\s+)?(?:{_WHO}|get|fail|miss|can.?t)\b', re.I),
    re.compile(r'\bmost\s+(?:people|adults|viewers|players|americans|of you|say|get|fail|miss|can.?t)\b', re.I),
    re.compile(r'\b(?:almost|nearly|practically)\s+(?:everyone|everybody|nobody|no one|all of you)\b', re.I),
    re.compile(r'\b(?:nobody|no one|everyone|everybody)\s+(?:gets?|fails?|misses?|knows?|can)\b', re.I),
    re.compile(r'\bonly\s+(?:a\s+)?genius(?:es)?\b', re.I),
    re.compile(r'\b(?:your\s+)?iq\b(?=.*\b(?:above|average|over|is|test|\d{2,3})\b)|\b(?:test|check)\s+your\s+iq\b', re.I),
    re.compile(r'\b(?:your\s+)?memory\s+is\s+(?:excellent|perfect|above)\b', re.I),
]
PERCENT = re.compile(r'\b\d+(?:[.,]\d+)?\s*(?:%|percent\b)', re.I)


def claim_problems(item):
    """Belegbar über item["evidence"]["claims"] = [{"text": "<Aussage wörtlich>", "source": "https://…"}]"""
    y = item.get('youtube') or {}
    proof = [norm(c.get('text')) for c in (item.get('evidence') or {}).get('claims') or []
             if str(c.get('source', '')).startswith(('https://', 'http://')) and len(norm(c.get('text'))) >= 6]
    found = {}
    heads = headline_texts(item)
    for t in heads + [y.get('description') or '', y.get('comment') or ''] + spoken(item):
        pats = CLAIMS + ([PERCENT] if t in heads else [])
        for p in pats:
            for m in p.finditer(t):
                hit = m.group().strip()
                if not any(norm(hit) in c for c in proof):
                    found.setdefault(norm(hit), f'Unbelegte Aussage: „{hit}“ in „{t.strip()[:80]}“')
    return list(found.values())


# ------------------------------------------------------------------ SPERRE 3: eindeutige Duplikate
def duplicate_problems(item, history):
    """Nur exakte Fälle, ohne Ähnlichkeitsschwelle: gleiche ID, gleicher Titel, gleicher Sprechtext, gleiche Aufgaben"""
    bad, tit = [], norm((item.get('youtube') or {}).get('title'))
    text, ts = norm(' '.join(spoken(item))), tasks(item)
    if item.get('uploaded', {}).get('videoId'):
        bad.append(f"Folge wurde schon hochgeladen ({item['uploaded']['videoId']})")
    for h in history:
        if item.get('id') and item['id'] == h['id']:
            bad.append(f"Gleiche Folgen-ID wie {h['name']}")
        if tit and tit == h['titleNorm']:
            bad.append(f"Gleicher Titel wie {h['name']}")
        if len(text.split()) >= 8 and text == h['textNorm']:
            bad.append(f"Gleicher Sprechtext wie {h['name']}")
        if ts and ts <= h['tasks'] and (len(ts) >= 2 or next(iter(ts)).startswith('frage:')):
            bad.append(f"Alle {len(ts)} Aufgaben kommen schon in {h['name']} vor")
    return list(dict.fromkeys(bad))


# ------------------------------------------------------------------ Verlauf
def entry(name, item, day=None):
    return {'name': name, 'id': item.get('id'), 'item': item, 'look': look(item), 'tasks': tasks(item),
            'titleNorm': norm((item.get('youtube') or {}).get('title')), 'textNorm': norm(' '.join(spoken(item))),
            'day': day or (item.get('uploaded') or {}).get('at', '')[:10] or name[:10]}


def history(done=DONE, with_titles=True):
    out, ids = [], set()
    for f in sorted(Path(done).glob('*.json')):
        try:
            it = json.loads(f.read_text(encoding='utf-8'))
        except (OSError, ValueError):
            continue
        if (it.get('uploaded') or {}).get('videoId'):
            out.append(entry(f.stem, it))
            ids.add(it['uploaded']['videoId'])
    if with_titles:  # Hand-Uploads: nur der Titel ist bekannt
        try:
            for v in json.loads((AP / 'analytics' / 'report.json').read_text(encoding='utf-8')).get('videos', []):
                if v['id'] not in ids:
                    e = entry(f"Video {v['id']}", {'youtube': {'title': v['title']}}, v.get('published', '')[:10])
                    e['look'] = 'hand-upload'
                    out.append(e)
        except (OSError, ValueError, KeyError):
            pass
    return out


# ------------------------------------------------------------------ Warnwerte (sperren nie)
_COL = set('red white blue green yellow black orange gold golden purple brown pink crimson grey gray saffron'.split())
_NUMW = set('one two three four five six seven eight nine ten eleven twelve twenty thirty forty fifty hundred first second third'.split())
_DIR = set('left right top bottom upper lower'.split())
_STOP = set('the a an of is it its in on and to you your this that with got get did for by which who real flag what can s all at are was not go again follow like last country name'.split())


def vocabulary(items):
    v = set()
    for it in items:
        for r in _rows(it.get('story') or {}):
            for o in (r, r.get('a'), r.get('b')):
                if isinstance(o, dict):
                    for k in ('name', 'target'):
                        v |= set(re.findall(r"[a-z']+", str(o.get(k) or '').lower()))
            for o in r.get('options') or []:
                v |= set(re.findall(r"[a-z']+", str(o).lower()))
    return v - {'the', 'and', 'of', 'a', 'is'}


def mask(text, voc):
    out = []
    for w in re.findall(r"[a-z']+|\d+", text.lower()):
        w = '<land>' if w in voc else '<farbe>' if w in _COL else '<zahl>' if w in _NUMW or w.isdigit() else '<seite>' if w in _DIR else w
        if not out or out[-1] != w:
            out.append(w)
    return out


def shingles(lines, voc, n=3):
    s = set()
    for l in lines:
        m = mask(l, voc)
        s |= {tuple(m[i:i + n]) for i in range(max(1, len(m) - n + 1))} if m else set()
    return s


def explain_words(item, voc):
    s, ans = item.get('story') or {}, []
    ans += [l.get('a', '') for l in item.get('lines') or [] if isinstance(l, dict)]
    for r in _rows(s):
        if r.get('kind') and r['kind'] != 'question':
            continue
        ans.append(' '.join(x for x in [(r.get('lines') or {}).get('a'), r.get('a'), r.get('fact')] if isinstance(x, str)))
    n = [len([w for w in mask(a, voc) if w[0] != '<' and w not in _STOP]) for a in ans]
    return round(sum(n) / len(n), 1) if n else None


_GENERIC = set("""flag flags quiz shorts short guess country countries look closer could pass round time first last
quizzes zoomed flashlight shape why does like different same meaning hides reason every with from that than they them
their there these those this into only other again never ever before after where when what which while would changed
moved beat until""".split())


def owner_keywords(item):
    """Stichwörter (≥ 4 Buchstaben) aus Titel und Rundennamen, ohne Quiz-Allerweltswörter"""
    yt = item.get('youtube') or {}
    words = set(re.findall(r"[a-z]+", norm(yt.get('title')).replace('-', ' ')))
    for r in _rows(item.get('story') or {}):  # gelöste Länder der Runden; keine Antwortoptionen, keine Moderator-Bälle
        for o in (r, r.get('a'), r.get('b')):
            if isinstance(o, dict):
                for k in ('name', 'target'):
                    words |= set(re.findall(r"[a-z]+", str(o.get(k) or '').lower()))
    return {w for w in words if len(w) >= 4 and w not in _GENERIC and w not in _STOP}


def warnings(item, hist, cfg, day=None):
    w, m = cfg['warnings'], {}
    day = dt.date.fromisoformat(day) if day else dt.date.today()

    def age(h):
        try:
            return (day - dt.date.fromisoformat(h['day'])).days
        except ValueError:
            return 9999
    recent = [h for h in hist if 0 <= age(h) <= 90 and h['look'] != 'hand-upload']
    voc = vocabulary([h['item'] for h in recent] + [item])
    mine = shingles(spoken(item), voc)
    notes = []
    if mine and recent:
        per = [(len(mine & o) / len(mine | o), h['name'], o) for h in recent for o in [shingles(spoken(h['item']), voc)]]
        best = max(per, key=lambda x: x[0])
        m['textaehnlichkeit'], m['aehnlichsteFolge'] = round(best[0], 2), best[1]
        m['neuheit'] = round(len(mine - set().union(*[p[2] for p in per])) / len(mine), 2)
        if m['textaehnlichkeit'] >= w['textSimilarity']:
            notes.append(f"Textähnlichkeit {m['textaehnlichkeit']} zu {best[1]}")
        if m['neuheit'] < w['novelty']:
            notes.append(f"wenig neue Formulierungen ({m['neuheit']})")
    ts = tasks(item)
    if ts:
        used = set().union(*[h['tasks'] for h in recent]) if recent else set()
        m['bereitsBenutzteAufgaben'] = round(len(ts & used) / len(ts), 2)
        if m['bereitsBenutzteAufgaben'] >= w['reusedTaskShare']:
            notes.append(f"{int(m['bereitsBenutzteAufgaben'] * 100)} % der Aufgaben liefen in den letzten 90 Tagen")
    last = [h for h in recent if age(h) <= 14]
    if len(last) >= 6:
        m['lookAnteil14Tage'] = round(sum(h['look'] == look(item) for h in last) / len(last), 2)
        if m['lookAnteil14Tage'] > w['lookShare14Days']:
            notes.append(f"Look „{look(item)}“ hat {int(m['lookAnteil14Tage'] * 100)} % der letzten 14 Tage")
    m['erklaerwoerterJeRunde'] = explain_words(item, voc)
    if m['erklaerwoerterJeRunde'] is not None and m['erklaerwoerterJeRunde'] < w['explainWordsPerRound']:
        notes.append(f"kurze Auflösungen ({m['erklaerwoerterJeRunde']} Inhaltswörter je Runde)")
    words = set(re.findall(r'[a-z]+', ' '.join(spoken(item) + headline_texts(item)).lower()))
    sens = sorted(words & set(cfg.get('sensitiveTerms') or []))
    if sens:
        notes.append('sensibles Thema, Werbeeignung ansehen: ' + ', '.join(sens))
    hand = [h for h in hist if h['look'] == 'hand-upload' and 0 <= age(h) <= 7]
    if hand:  # Plan 30.12.: Besitzer-Shorts der letzten 7 Tage nicht wiederholen (nur Hinweis)
        mine_kw = owner_keywords(item)
        for h in hand:
            common = sorted(mine_kw & owner_keywords(h['item']))
            if common:
                m.setdefault('besitzerUeberschneidung', []).append({'video': h['name'], 'woerter': common})
                notes.append(f"Überschneidung mit Besitzer-Short {h['name']} (≤ 7 T): {', '.join(common)} – Kern vergleichen")
    if not (item.get('differentiator') or {}).get('coreIdea'):
        notes.append('eigener Kern der Folge ist nicht beschrieben (differentiator.coreIdea)')
    return notes, m


# ------------------------------------------------------------------ Urteil
def check(item, hist=None, cfg=None, day=None, assets=None, credits=None):
    """Ergebnis: {'status', 'blocks': [...], 'warnings': [...], 'metrics': {...}, 'disclaimer'}.
    Fällt eine der drei Sperr-Prüfungen aus, wird NICHT veröffentlicht (Rechte/Duplikat wären sonst ungeprüft)."""
    blocks, notes, metrics = [], [], {}
    try:
        cfg = cfg or config()
        hist = history() if hist is None else hist
    except Exception as ex:
        return {'status': BLOCK, 'blocks': [f'Prüfung nicht möglich: {type(ex).__name__}: {ex}'], 'warnings': [], 'metrics': {}, 'disclaimer': DISCLAIMER}
    if not isinstance(item, dict) or not isinstance(item.get('story'), dict) or not (item.get('youtube') or {}).get('title'):
        blocks.append('Prüfung nicht möglich: Story oder Titel fehlt')
    else:
        for label, fn in (('Rechte', lambda: rights_problems(item, assets, credits)), ('Statistik', lambda: claim_problems(item)),
                          ('Duplikat', lambda: duplicate_problems(item, hist))):
            try:
                blocks += [f'{label}: {b}' for b in fn()]
            except Exception as ex:
                blocks.append(f'{label}: Prüfung nicht möglich ({type(ex).__name__}: {ex})')
        try:
            notes, metrics = warnings(item, hist, cfg, day)
        except Exception as ex:  # Warnwerte dürfen nie etwas aufhalten
            notes = [f'Warnwerte nicht berechnet ({type(ex).__name__})']
    return {'status': BLOCK if blocks else WARN if notes else OK, 'blocks': blocks, 'warnings': notes, 'metrics': metrics, 'disclaimer': DISCLAIMER}


def record(name, stage, res, path=None):
    with open(path or LEDGER, 'a', encoding='utf-8') as f:
        f.write(json.dumps({'at': dt.datetime.now().isoformat(timespec='seconds'), 'name': name, 'stage': stage, 'status': res['status'],
                            'blocks': res['blocks'], 'warnings': res['warnings'], 'metrics': res['metrics']}, ensure_ascii=False) + '\n')


def day_of(path):
    m = re.match(r'(\d{4}-\d{2}-\d{2})', Path(path).name)
    return m.group(1) if m else None


def check_queue(queue=QUEUE, hist=None, cfg=None):
    """geplante Folgen in Reihenfolge; jede zählt für die folgenden als Verlauf"""
    hist = list(history() if hist is None else hist)
    out = []
    for f in sorted(Path(queue).glob('*.json')):
        try:
            it = json.loads(f.read_text(encoding='utf-8'))
        except ValueError as ex:
            out.append((f, None, {'status': BLOCK, 'blocks': [f'Datei nicht lesbar: {ex}'], 'warnings': [], 'metrics': {}, 'disclaimer': DISCLAIMER}))
            continue
        out.append((f, it, check(it, hist, cfg, day_of(f))))
        hist.append(entry(f.stem, it, day_of(f)))
    return out


def write_report(path=REPORT):
    import collections
    cfg, hist = config(), history()
    q = check_queue(hist=hist, cfg=cfg)
    today = dt.date.today()

    def share(days):
        l = [h['look'] for h in hist if h['look'] != 'hand-upload' and h['day'] >= (today - dt.timedelta(days=days)).isoformat()]
        return len(l), collections.Counter(l).most_common()
    per = collections.Counter(day_of(f) for f, _, _ in q)
    L = ['# Interner Qualitätsbericht – COULD YOU PASS?', '', f'> **{DISCLAIMER}**', '',
         f"Stand {dt.datetime.now(ZoneInfo('Europe/Berlin')):%d.%m.%Y %H:%M} (Berlin) · Modus: Beobachtung · Automatisch erstellt von `autopilot/monetization/guard.py`", '',
         'Gesperrt wird nur bei ungeklärten Rechten, unbelegten Statistiken und eindeutigen Duplikaten. Alle anderen Werte sind Hinweise.', '',
         '## Looks der veröffentlichten Folgen', '']
    for d in (14, 30):
        n, c = share(d)
        L += [f'**Letzte {d} Tage ({n} Folgen):** ' + (' · '.join(f'{k} {round(v * 100 / n)} %' for k, v in c) if n else 'keine'), '']
    L += ['## Warteschlange', '', f"{len(q)} Folgen · gesperrt: {sum(r['status'] == BLOCK for *_, r in q)} · mit Hinweis: {sum(r['status'] == WARN for *_, r in q)}"
          + f" · Tage mit mehr als {cfg['shortsPerDayMax']} Shorts: {sum(v > cfg['shortsPerDayMax'] for v in per.values())}", '',
          '| Folge | Stand | Gründe und Hinweise |', '|---|---|---|']
    for f, _, r in q:
        L.append(f"| {f.stem} | {r['status']} | " + ('; '.join(r['blocks'] + r['warnings']).replace('|', '/') or '–') + ' |')
    rv = sorted((QUEUE / 'review').glob('*.json'))
    pk = [p for p in sorted((QUEUE / 'parked').glob('*.json')) if p.name != 'manifest.json']
    L += ['', f'Zur Klärung zurückgelegt: {len(rv)}' + (' (' + ', '.join(p.stem for p in rv) + ')' if rv else '') + f' · geparkt: {len(pk)}', '']
    Path(path).write_text('\n'.join(L), encoding='utf-8')
    return q


def _show(name, r):
    print(f"[{r['status']}] {name}")
    for b in r['blocks']:
        print('   SPERRE  ', b)
    for n in r['warnings']:
        print('   hinweis ', n)


def main(argv):
    if argv[:1] == ['--report']:
        print(f'{len(write_report())} Folgen geprüft → {REPORT.relative_to(ROOT)}')
        return 0
    if argv[:1] == ['--plan'] and argv[1:]:
        hist, bad = history(), 0
        for a in argv[1:]:
            r = check(json.loads(Path(a).read_text(encoding='utf-8')), [h for h in hist if h['name'] != Path(a).stem], day=day_of(a))
            _show(a, r)
            bad += r['status'] == BLOCK
        print(DISCLAIMER)
        return 1 if bad else 0
    if argv[:1] == ['--queue']:
        res = check_queue()
        for f, _, r in res:
            _show(f.name, r)
        print(DISCLAIMER)
        return 1 if any(r['status'] == BLOCK for *_, r in res) else 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
