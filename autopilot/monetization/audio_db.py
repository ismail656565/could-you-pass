"""Zentrale Audio-Lizenzdatenbank (audio-licenses.json).

    python autopilot/monetization/audio_db.py check                     Prüfsummen und neue, nicht eingetragene Dateien
    python autopilot/monetization/audio_db.py list [Musik|Effekt]       was in neuen Produktionen erlaubt ist
    python autopilot/monetization/audio_db.py add DATEI --kind Effekt --license CC0-1.0 --author NAME --source https://freesound.org/people/…/sounds/ID/
    python autopilot/monetization/audio_db.py doc                       AUDIO-LIZENZEN.md neu schreiben

Es wird nichts synthetisiert und nichts heruntergeladen. „add“ trägt nur eine vorhandene Aufnahme mit Nachweis ein.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
PUB = ROOT / 'public'
DB = HERE / 'audio-licenses.json'
EXT = ('.wav', '.mp3', '.ogg', '.m4a', '.flac', '.aac', '.aif', '.aiff')
FREE = re.compile(r'^https://(?:www\.)?freesound\.org/(?:people/[^/]+/sounds|s)/\d+/?$')
NEEDS_CREDIT = ('CC-BY-3.0', 'CC-BY-4.0')


def load(path=DB):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def index(db=None):
    db = db or load()
    return {e['file']: e for e in db['files']}, {e['sha256']: e for e in db['files']}


def problem(rel, pub=PUB, db=None):
    """None = darf verwendet werden, sonst Grund. rel = Pfad unter public/"""
    db = db or load()
    e = index(db)[0].get(rel)
    if not e:
        return f'Ton nicht in der Audio-Lizenzdatenbank: {rel}'
    if e['status'] != 'belegt' or e.get('license') not in db['rules']['allowed'] or not e.get('source'):
        return f"Tonrechte ungeklärt: {rel}"
    f = Path(pub) / rel
    if not f.is_file():
        return f'Tondatei fehlt: {rel}'
    if sha(f) != e['sha256']:
        return f'Tondatei wurde seit dem Lizenz-Eintrag verändert: {rel}'
    return None


def credit_needed(rel, db=None):
    e = index(db)[0].get(rel) or {}
    return e.get('attribution') if e.get('license') in NEEDS_CREDIT else ''


def on_disk(pub=PUB):
    return sorted(str(p.relative_to(pub)).replace('\\', '/') for d in ('sfx', 'longv3', 'music') for p in (Path(pub) / d).rglob('*') if p.suffix.lower() in EXT)


def check(pub=PUB, db=None):
    db = db or load()
    idx, bad = index(db)[0], []
    for r in on_disk(pub):
        if r not in idx:
            bad.append(f'nicht eingetragen: {r}')
        elif sha(Path(pub) / r) != idx[r]['sha256']:
            bad.append(f'Prüfsumme passt nicht: {r}')
    bad += [f'eingetragen, aber fehlt: {r}' for r in idx if not (Path(pub) / r).is_file()]
    return bad


def add(file, kind, license, author, source, title='', pub=PUB, path=DB, today=None):
    import datetime as dt
    db, f = load(path), Path(file).resolve()
    rel = str(f.relative_to(Path(pub).resolve())).replace('\\', '/')
    if license not in db['rules']['allowed'] or license.startswith('eigenes'):
        raise ValueError(f"Lizenz nicht erlaubt: {license}. Erlaubt: {', '.join(x for x in db['rules']['allowed'] if not x.startswith('eigenes'))}")
    if not author.strip() or not source.startswith('https://'):
        raise ValueError('Urheber und https-Quelle sind Pflicht')
    if 'freesound.org' in source and not FREE.match(source):
        raise ValueError('Bitte den Link zur einzelnen Freesound-Aufnahme angeben: https://freesound.org/people/NAME/sounds/NUMMER/')
    if rel in index(db)[0]:
        raise ValueError(f'schon eingetragen: {rel}')
    e = {'file': rel, 'sha256': sha(f), 'seconds': seconds(f), 'kind': kind, 'status': 'belegt', 'license': license, 'author': author.strip(), 'source': source,
         'original': title, 'evidence': f'Lizenz auf der Quellseite vom Eintragenden geprüft am {today or dt.date.today().isoformat()}',
         'attribution': f'Sound: {title or f.name} – {author.strip()} ({license}), {source}' if license in NEEDS_CREDIT else ''}
    db['files'] = sorted(db['files'] + [e], key=lambda x: x['file'])
    Path(path).write_text(json.dumps(db, ensure_ascii=False, indent=1), encoding='utf-8')
    return e


def seconds(f):
    try:
        r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)], capture_output=True, text=True).stdout
        return round(float(r), 2)
    except (OSError, ValueError):
        return None


def doc(path=HERE / 'AUDIO-LIZENZEN.md'):
    db = load()
    ok = [e for e in db['files'] if e['status'] == 'belegt']
    no = [e for e in db['files'] if e['status'] != 'belegt']
    L = ['# Audio-Lizenzen', '', 'Automatisch erstellt aus `audio-licenses.json` (`python autopilot/monetization/audio_db.py doc`). Interne Dokumentation, keine Rechtsberatung.', '',
         f'**Erlaubt in neuen Produktionen: {len(ok)} · gesperrt, weil ungeklärt: {len(no)}**', '',
         'Bereits veröffentlichte Videos bleiben unverändert. Neue Klänge: zuerst vorhandene Freesound-Aufnahmen, dann vorhandene CC0-Aufnahmen. Es werden keine neuen Effekte synthetisiert.', '',
         '## Ungeklärt, nicht verwenden', '', '| Datei | Art | Was wir wissen |', '|---|---|---|']
    L += [f"| {e['file']} | {e['kind']} | {e['evidence']} |" for e in no]
    L += ['', '## Belegt', '', '| Datei | Art | Lizenz | Urheber | Quelle | Nachweis |', '|---|---|---|---|---|---|']
    L += [f"| {e['file']} | {e['kind']} | {e['license']} | {e['author']} | {e['source']} | {e['evidence']} |" for e in ok]
    L += ['', '## Stimme', ''] + [f"- {v['name']}: {v['license']}, {v['source']} ({v['use']})" for v in db['voices']]
    Path(path).write_text('\n'.join(L) + '\n', encoding='utf-8')


def main(a):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest='cmd', required=True)
    s.add_parser('check')
    s.add_parser('doc')
    s.add_parser('list').add_argument('kind', nargs='?')
    x = s.add_parser('add')
    x.add_argument('file')
    for k in ('kind', 'license', 'author', 'source'):
        x.add_argument('--' + k, required=True, **({'choices': ['Musik', 'Effekt']} if k == 'kind' else {}))
    x.add_argument('--title', default='')
    o = p.parse_args(a)
    if o.cmd == 'check':
        bad = check()
        print('\n'.join(bad) or 'Alle Tondateien sind eingetragen und unverändert.')
        return 1 if bad else 0
    if o.cmd == 'list':
        for e in load()['files']:
            if e['status'] == 'belegt' and o.kind in (None, e['kind']):
                print(f"{e['kind']:7} {e['seconds']:>7} s  {e['file']}  [{e['license']}]")
    if o.cmd == 'add':
        try:
            e = add(o.file, o.kind, o.license, o.author, o.source, o.title)
        except ValueError as ex:
            print('Nicht eingetragen:', ex)
            return 1
        print('Eingetragen:', e['file'], '| Nachweis in der Beschreibung:', e['attribution'] or 'nicht nötig')
        doc()
    if o.cmd == 'doc':
        doc()
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
