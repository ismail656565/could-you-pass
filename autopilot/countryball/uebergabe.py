#!/usr/bin/env python3
"""Übergabe fertiger Countryball-Filme: privates Repo -> could-you-pass. Vertrag Version 1.

    python3 uebergabe.py bauen FILM.mp4 ORDNER [--vorschaubild BILD] [--repo PFAD]   Paket schnüren (privates Repo / Mac)
    python3 uebergabe.py pruefen ORDNER                                             Paket prüfen (could-you-pass)

Neben FILM.mp4 muss der ausgefüllte Preflight-Fragebogen FILM.preflight.json liegen.
Kennt die Engine nicht und startet sie nicht. Lädt nichts hoch und gibt nichts frei.
Das private Repo holt sich diese Datei über tools/regeln_holen.sh (fester Commit).
"""
import argparse
import datetime as dt
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

VERTRAG = 1
QUELLE = 'ismail656565/countryball-production-studio'
MAX_BYTES = 2 * 1024 ** 3 - 1  # Grenze je Datei in einem GitHub-Release
NAMEN = {'film': 'film.mp4', 'angaben': 'angaben.json'}
BILDER = {'.jpg': 'vorschaubild.jpg', '.jpeg': 'vorschaubild.jpg', '.png': 'vorschaubild.png'}
FELDER = {'vertrag', 'id', 'format', 'quelle', 'commit', 'gebautAm', 'dateien', 'freigabe'}


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def git(repo, *a):
    r = subprocess.run(['git', '-C', str(repo), *a], capture_output=True, text=True)
    if r.returncode:
        raise ValueError(f'git {a[0]}: {r.stderr.strip()[:200]}')
    return r.stdout.strip()


def bauen(film, ziel, bild=None, repo='.', fid=None, fmt=None):
    film, ziel = Path(film), Path(ziel)
    ang = film.with_suffix('.preflight.json')
    if not film.is_file() or film.suffix.lower() != '.mp4':
        raise ValueError('Film fehlt oder ist keine MP4-Datei')
    if not ang.is_file():
        raise ValueError(f'Fragebogen fehlt: {ang.name}. Zuerst den Preflight ausführen')
    json.loads(ang.read_text(encoding='utf-8'))
    if git(repo, 'status', '--porcelain'):
        raise ValueError('Im privaten Repo sind ungespeicherte Änderungen. Erst committen, sonst ist der Film nicht nachvollziehbar')
    if ziel.exists() and any(ziel.iterdir()):
        raise ValueError(f'Zielordner ist nicht leer: {ziel}')
    fid = fid or re.sub(r'[^a-z0-9]+', '-', film.stem.lower()).strip('-')
    ziel.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(film, ziel / NAMEN['film'])
    shutil.copyfile(ang, ziel / NAMEN['angaben'])
    names = list(NAMEN.values())
    if bild:
        b = Path(bild)
        if b.suffix.lower() not in BILDER or not b.is_file():
            raise ValueError('Vorschaubild fehlt oder ist kein JPG/PNG')
        names.append(BILDER[b.suffix.lower()])
        shutil.copyfile(b, ziel / names[-1])
    m = {'vertrag': VERTRAG, 'id': fid, 'format': fmt or 'long', 'quelle': QUELLE, 'commit': git(repo, 'rev-parse', 'HEAD'),
         'gebautAm': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'),
         'dateien': {n: {'sha256': sha(ziel / n), 'bytes': (ziel / n).stat().st_size} for n in names},
         'freigabe': 'offen'}
    (ziel / 'uebergabe.json').write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding='utf-8')
    return m


def struktur(ordner):
    """Fehler im Paket selbst; liest nur Dateien mit festen Namen direkt im Ordner"""
    o, bad = Path(ordner), []
    f = o / 'uebergabe.json'
    if not f.is_file() or f.is_symlink():
        return ['uebergabe.json fehlt'], None
    try:
        m = json.loads(f.read_text(encoding='utf-8'))
    except ValueError:
        return ['uebergabe.json ist kein gültiges JSON'], None
    if not isinstance(m, dict) or set(m) != FELDER:
        return ['uebergabe.json hat fehlende oder unbekannte Felder'], None
    if m['vertrag'] != VERTRAG:
        return [f"Vertrag {m['vertrag']} wird nicht unterstützt (erwartet {VERTRAG})"], None
    if m['quelle'] != QUELLE:
        bad.append('unerwartete Quelle')
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]{2,60}', str(m['id'])):
        bad.append('ungültige Film-ID')
    if m['format'] not in ('long', 'short'):
        bad.append('format muss long oder short sein')
    if not re.fullmatch(r'[0-9a-f]{40}', str(m['commit'])):
        bad.append('voller Commit der Engine fehlt')
    if m['freigabe'] != 'offen':
        bad.append('Eine Freigabe darf nie im Paket stehen, sie wird nur in could-you-pass erteilt')
    erlaubt = set(NAMEN.values()) | set(BILDER.values())
    d = m['dateien'] if isinstance(m['dateien'], dict) else {}
    if not set(NAMEN.values()) <= set(d) or not set(d) <= erlaubt:
        bad.append('Dateiliste ist unvollständig oder enthält unerwartete Namen')
    extra = sorted(p.name for p in o.iterdir() if p.name not in set(d) | {'uebergabe.json'})
    if extra:
        bad.append('nicht angemeldete Dateien im Paket: ' + ', '.join(extra)[:200])
    for n, e in d.items():
        p = o / n
        if n not in erlaubt:
            continue
        if p.is_symlink() or not p.is_file():
            bad.append(f'Datei fehlt: {n}')
        elif not isinstance(e, dict) or p.stat().st_size != e.get('bytes') or sha(p) != e.get('sha256'):
            bad.append(f'Datei wurde nach dem Packen verändert: {n}')
        elif p.stat().st_size > MAX_BYTES:
            bad.append(f'Datei ist zu groß: {n}')
    return bad, m


def pruefen(ordner):
    """{'ergebnis': STOPP|ANSEHEN|BEREIT, 'gruende': [...]} – BEREIT heißt nur: bereit für die Freigabe durch den Besitzer"""
    bad, m = struktur(ordner)
    if bad:
        return {'ergebnis': 'STOPP', 'gruende': bad, 'manifest': m}
    mon = Path(__file__).resolve().parent.parent / 'monetization'
    if not (mon / 'preflight.py').is_file():
        return {'ergebnis': 'ANSEHEN', 'gruende': ['Paket ist unversehrt. Preflight liegt hier nicht vor und lief nicht'], 'manifest': m}
    sys.path.insert(0, str(mon))
    import preflight
    try:
        ang = json.loads((Path(ordner) / NAMEN['angaben']).read_text(encoding='utf-8'))
        if not isinstance(ang, dict):
            raise ValueError
    except ValueError:
        return {'ergebnis': 'STOPP', 'gruende': ['angaben.json ist kein gültiger Fragebogen'], 'manifest': m}
    ang['drehbuchDatei'] = ''  # keine fremden Pfade öffnen
    r = preflight.preflight(Path(ordner) / NAMEN['film'], ang)
    g = [f'{l}: [{n}] {t}' for n, x in r['gruppen'] for l, t in x]
    art = r['technik'].get('art')
    if art and art != m['format']:
        g.append(f"STOPP: angemeldet als {m['format']}, Datei ist aber {art}")
        r['ergebnis'] = 'STOPP'
    return {'ergebnis': r['ergebnis'], 'gruende': g, 'manifest': m}


def main(a=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest='cmd', required=True)
    b = s.add_parser('bauen')
    b.add_argument('film')
    b.add_argument('ordner')
    b.add_argument('--vorschaubild')
    b.add_argument('--repo', default='.')
    b.add_argument('--id')
    b.add_argument('--format', choices=['long', 'short'], default='long')
    s.add_parser('pruefen').add_argument('ordner')
    o = p.parse_args(a)
    if o.cmd == 'bauen':
        try:
            m = bauen(o.film, o.ordner, o.vorschaubild, o.repo, o.id, o.format)
        except ValueError as ex:
            print('Nicht gepackt:', ex)
            return 1
        print(f"Paket {m['id']} aus Commit {m['commit'][:8]}: {len(m['dateien'])} Dateien. Freigabe: offen")
        return 0
    r = pruefen(o.ordner)
    print(r['ergebnis'])
    for g in r['gruende']:
        print('  -', g)
    print('Interne Prüfung. Keine Freigabe durch YouTube und keine Freigabe durch den Besitzer.')
    return {'BEREIT': 0, 'STOPP': 1, 'ANSEHEN': 2}[r['ergebnis']]


if __name__ == '__main__':
    sys.exit(main())
