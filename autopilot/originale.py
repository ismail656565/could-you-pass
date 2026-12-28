"""Hebt jedes hochgeladene Quiz-Original dauerhaft auf: genau eine Kopie je Video, als Datei im Release-Entwurf
quiz-originale-JJJJ-MM (Entwürfe sind nur mit Schreibrecht sichtbar). Kein Artefakt, keine zweite Kopie im Repo.
Verzeichnis: autopilot/originale.json (Video-ID, Prüfsumme, Größe). Läuft nach dem Upload in einem eigenen Schritt;
ein Fehler hier hält weder YouTube noch TikTok auf. Aufruf: python autopilot/originale.py [--plan]"""
import datetime as dt, hashlib, json, os, shutil, subprocess, sys, tempfile, time
from pathlib import Path
ROOT = Path(os.environ.get('ORIGINALE_ROOT') or Path(__file__).resolve().parent.parent)
REPO = os.environ.get('GITHUB_REPOSITORY', 'ismail656565/could-you-pass')


def gh(*a, ok=True):
    r = subprocess.run(['gh', *a], capture_output=True, text=True)
    if ok and r.returncode:
        raise RuntimeError(f"gh {' '.join(a[:3])}: {r.stderr[-200:]}")
    return r.stdout.strip()


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def offen(index):
    """(Name, Video-ID, Datei) aller Folgen, die in diesem Lauf gerendert UND hochgeladen wurden und noch nicht gesichert sind"""
    have = {x['videoId'] for x in index}
    out = []
    for p in sorted((ROOT / 'autopilot/queue/done').glob('*.json')):
        try:
            d = json.loads(p.read_text(encoding='utf-8'))
        except ValueError:
            continue
        vid, mp4 = (d.get('uploaded') or {}).get('videoId'), ROOT / 'out' / f"{d.get('id')}.mp4"
        if vid and vid not in have and mp4.exists():
            out.append((d['id'], vid, mp4))
    return out


def assets(tag):
    """Dateien des Entwurfs mit Größe; None, wenn es den Entwurf noch nicht gibt"""
    r = json.loads(gh('api', f'repos/{REPO}/releases?per_page=100', '--jq', f'[.[]|select(.tag_name=="{tag}")|[.assets[]|select(.state=="uploaded")|{{(.name):.size}}]|add // {{}}]') or '[]')
    return r[0] if r else None


def sichern(name, vid, mp4, tag):
    ziel, size = f'{name}__{vid}.mp4', mp4.stat().st_size
    have = assets(tag)
    if have is None:
        gh('release', 'create', tag, '-R', REPO, '--draft', '--title', tag, '--notes', 'Interne Originale der Quiz-Videos. Entwurf, nicht veröffentlichen.')
        have = {}
    if have.get(ziel) != size:
        with tempfile.TemporaryDirectory() as t:
            f = Path(t) / ziel
            try:
                os.link(mp4, f)
            except OSError:
                shutil.copy2(mp4, f)
            for n in range(3):
                gh('release', 'upload', tag, str(f), '-R', REPO, '--clobber', ok=False)
                if (assets(tag) or {}).get(ziel) == size:
                    break
                time.sleep(3 * (n + 1))
            else:
                raise RuntimeError(f'{ziel} nicht vollständig übertragen')
    return {'name': name, 'videoId': vid, 'release': tag, 'datei': ziel, 'bytes': size, 'sha256': sha(mp4), 'gesichertAm': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')}


def main(plan=False):
    p = ROOT / 'autopilot/originale.json'
    index = json.loads(p.read_text(encoding='utf-8')) if p.exists() else []
    tag, bad = os.environ.get('ORIGINALE_TAG') or f"quiz-originale-{dt.date.today():%Y-%m}", 0
    todo = offen(index)
    print(len(todo), 'Original(e) zu sichern')
    for name, vid, mp4 in [] if plan else todo:
        try:
            index.append(sichern(name, vid, mp4, tag))
            p.write_text(json.dumps(index, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
            print('gesichert:', name, vid)
        except Exception as ex:
            bad += 1
            print(f'::warning::Original {name} NICHT gesichert: {str(ex)[:200]}')
    return bool(bad)


if __name__ == '__main__':
    sys.exit(main('--plan' in sys.argv))
