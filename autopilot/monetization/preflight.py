"""Preflight für Hand-Uploads: prüft ein fertiges Video VOR dem Upload. Lädt nichts hoch und ändert nichts am Video.

    python3 autopilot/monetization/preflight.py neu VIDEO.mp4        Fragebogen VIDEO.preflight.json anlegen
    python3 autopilot/monetization/preflight.py VIDEO.mp4            prüfen, Bericht in VIDEO.preflight.md

Ergebnis:
  STOPP     klares Problem nach unseren eigenen Regeln (Rechte, unbelegte Statistik, eindeutiges Duplikat, defekte Datei)
  ANSEHEN   Hinweise oder fehlende Angaben
  BEREIT    unsere interne Prüfung hat nichts gefunden. Das ist KEINE Freigabe durch YouTube.
Rückgabewert: 0 BEREIT, 1 STOPP, 2 ANSEHEN. Braucht Python 3.9+ und ffmpeg/ffprobe.
"""
import datetime as dt
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import audio_db  # noqa: E402
import guard  # noqa: E402

VORLAGE = {
    '_hilfe': 'Bitte ausfüllen und speichern. „ton“ und „material“ müssen ALLES enthalten, was im Video zu hören und zu sehen ist.',
    'titel': '', 'beschreibung': '', 'kommentar': '',
    'kern': '', '_kern': 'Ein Satz: Was gibt es nur in diesem Video? Muss ohne Ländernamen und Titel stimmen. Ein gutes Quiz braucht keine Handlung.',
    'drehbuch': [], '_drehbuch': 'Gesprochene Zeilen in Reihenfolge, oder unten eine Textdatei angeben', 'drehbuchDatei': '',
    'stimmen': [{'name': '', 'quelle': '', 'urheber': '', 'lizenz': ''}],
    '_stimmen': 'Beispiel: name "Kokoro-82M", quelle "https://huggingface.co/hexgrad/Kokoro-82M", lizenz "Apache-2.0". Eigene Aufnahme: lizenz "eigenes Werk". Keine Stimme: []',
    'ton': [{'datei': '', 'quelle': '', 'urheber': '', 'lizenz': ''}],
    '_ton': 'Entweder „datei“ aus der Audio-Lizenzdatenbank (z. B. longv3/bed2.wav) oder quelle + urheber + lizenz. Ganz ohne Musik/Effekte: []',
    'material': [{'was': '', 'quelle': '', 'urheber': '', 'lizenz': ''}],
    '_material': 'Figuren, Hintergründe, Schriften, 3D-Modelle, Fotos. Beispiel: was "Figuren", quelle "selbst gezeichnet", lizenz "eigenes Werk"',
    'belege': [], '_belege': 'Für Aussagen wie „most people“ oder Prozentzahlen: {"text": "…", "source": "https://…"}',
    'realistischeKI': None, '_realistischeKI': 'true, wenn realistisch wirkende KI-Bilder/-Stimmen echter Personen oder Ereignisse vorkommen. Gezeichnete Figuren: false',
}
STOP, LOOK = 'STOPP', 'ANSEHEN'


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=1800)


def tech(video):
    """[(Stufe, Text)], Messwerte"""
    out, m = [], {}
    if not shutil.which('ffprobe') or not shutil.which('ffmpeg'):
        return [(LOOK, 'ffmpeg/ffprobe fehlt: Technik nicht geprüft (Mac: brew install ffmpeg)')], m
    r = run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', str(video)])
    try:
        j = json.loads(r.stdout)
        v = next(s for s in j['streams'] if s['codec_type'] == 'video')
    except (ValueError, KeyError, StopIteration):
        return [(STOP, 'Datei ist kein lesbares Video')], m
    a = next((s for s in j['streams'] if s['codec_type'] == 'audio'), None)
    dur, w, h = float(j['format'].get('duration') or 0), int(v['width']), int(v['height'])
    n, _, d = (v.get('avg_frame_rate') or '0/1').partition('/')
    fps = round(float(n) / float(d or 1), 2) if float(d or 1) else 0
    kind = 'short' if h >= w and dur <= 180 else 'long'
    m.update(art=kind, sekunden=round(dur, 1), bild=f'{w}x{h}', fps=fps, codec=v.get('codec_name'), ton=a and a.get('codec_name'))
    if dur < 5:
        out.append((STOP, f'nur {dur:.1f} s lang'))
    if min(w, h) < 1080:
        out.append((LOOK, f'Auflösung {w}x{h}, empfohlen 1080p'))
    if kind == 'short' and abs(w / h - 9 / 16) > .01:
        out.append((LOOK, f'Hochformat ist nicht genau 9:16 ({w}x{h})'))
    if kind == 'long' and abs(w / h - 16 / 9) > .01:
        out.append((LOOK, f'Longvideo ist nicht 16:9 ({w}x{h})'))
    if fps and fps < 24:
        out.append((LOOK, f'nur {fps} Bilder pro Sekunde'))
    if v.get('codec_name') not in ('h264', 'hevc', 'vp9', 'av1', 'prores'):
        out.append((LOOK, f"ungewöhnlicher Video-Codec {v.get('codec_name')}"))
    if v.get('pix_fmt') not in (None, 'yuv420p', 'yuvj420p', 'yuv420p10le', 'yuv422p10le'):
        out.append((LOOK, f"Farbformat {v['pix_fmt']} kann auf Handys Probleme machen"))
    if not a:
        return out + [(STOP, 'keine Tonspur')], m
    e = run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(video), '-vf', 'fps=10,scale=240:-2,blackdetect=d=0.5:pix_th=0.10,freezedetect=n=-55dB:d=5',
             '-af', 'ebur128=peak=true,silencedetect=n=-50dB:d=2', '-f', 'null', '-'])
    if e.returncode:
        return out + [(STOP, 'Video lässt sich nicht vollständig abspielen')], m
    t, summ = e.stderr, e.stderr[e.stderr.rfind('Summary:'):]
    g = lambda p, s: (lambda x: float(x.group(1)) if x else None)(re.search(p, s))
    m['lufs'], m['truePeak'] = g(r'I:\s*(-?[\d.]+) LUFS', summ), g(r'Peak:\s*(-?[\d.]+) dBFS', summ)
    black = [(float(x), float(y)) for x, y in re.findall(r'black_start:([\d.]+).*?black_duration:([\d.]+)', t)]
    sil = [float(x) for x in re.findall(r'silence_duration:\s*([\d.]+)', t)]
    frz = [float(x) for x in re.findall(r'freeze_duration:\s*([\d.]+)', t)]
    m.update(schwarzMaxSek=max([b for _, b in black], default=0), stilleMaxSek=max(sil, default=0), standbildMaxSek=max(frz, default=0))
    if m['lufs'] is None or m['lufs'] < -50:
        out.append((STOP, 'Tonspur ist stumm'))
    elif abs(m['lufs'] + 14) > 2:
        out.append((LOOK, f"Lautheit {m['lufs']} LUFS, Ziel −14"))
    if m['truePeak'] is not None and m['truePeak'] > -1:
        out.append((LOOK, f"Spitzenpegel {m['truePeak']} dBTP, Ziel höchstens −1"))
    if m['schwarzMaxSek'] >= 4:
        out.append((LOOK, f"{m['schwarzMaxSek']} s schwarzes Bild"))
    if black and black[0][0] < .1:
        out.append((LOOK, 'Video beginnt mit schwarzem Bild'))
    if m['stilleMaxSek'] >= 5:
        out.append((LOOK, f"{m['stilleMaxSek']} s Stille"))
    if m['standbildMaxSek']:
        out.append((LOOK, f"Bild steht {m['standbildMaxSek']} s still"))
    return out, m


def rights(meta, db=None):
    out, db = [], db or audio_db.load()
    idx, desc = audio_db.index(db)[0], meta.get('beschreibung') or ''
    allowed = [x for x in db['rules']['allowed'] if not x.startswith('eigenes')] + ['Apache-2.0', 'OFL-1.1']

    def ext(e, what):
        q, l, u = (str(e.get(k) or '').strip() for k in ('quelle', 'lizenz', 'urheber'))
        if l.lower().startswith('eigenes werk'):
            if not q:
                out.append((STOP, f'{what}: „eigenes Werk“ ohne Angabe, wie es entstanden ist (quelle)'))
        elif l not in allowed:
            out.append((STOP, f"{what}: Lizenz {'fehlt' if not l else l + ' ist nicht erlaubt'}. Erlaubt: {', '.join(allowed)}"))
        elif not q.startswith('https://'):
            out.append((STOP, f'{what}: Link zur Quelle fehlt'))
        elif 'freesound.org' in q and not audio_db.FREE.match(q):
            out.append((STOP, f'{what}: Link muss auf die einzelne Freesound-Aufnahme zeigen'))
        elif l in audio_db.NEEDS_CREDIT and (not u or u not in desc):
            out.append((STOP, f"{what}: {l} verlangt den Namen {u or '(Urheber fehlt)'} in der Beschreibung"))
    ton = meta.get('ton')
    if ton is None or ton == VORLAGE['ton']:
        out.append((STOP, 'Musik und Effekte sind nicht angegeben (ganz ohne: "ton": [])'))
    for e in ton if ton and ton != VORLAGE['ton'] else []:
        f = str(e.get('datei') or '').replace('public/', '')
        if f in idx:
            if idx[f]['status'] != 'belegt':
                out.append((STOP, f'Ton {f}: Herkunft ungeklärt'))
            elif audio_db.credit_needed(f, db) and audio_db.credit_needed(f, db) not in desc:
                out.append((STOP, f'Ton {f}: Nachweis fehlt in der Beschreibung: {audio_db.credit_needed(f, db)}'))
        else:
            ext(e, f"Ton {f or e.get('quelle') or '?'}")
    if meta.get('stimmen') is None or meta['stimmen'] == VORLAGE['stimmen']:
        out.append((STOP, 'Stimmen sind nicht angegeben (ganz ohne: "stimmen": [])'))
    for e in meta['stimmen'] if meta.get('stimmen') and meta['stimmen'] != VORLAGE['stimmen'] else []:
        ext(e, f"Stimme {e.get('name') or '?'}")
    if not meta.get('material') or meta['material'] == VORLAGE['material']:
        out.append((STOP, 'Bildmaterial ist nicht angegeben'))
    for e in meta['material'] if meta.get('material') and meta['material'] != VORLAGE['material'] else []:
        ext(e, f"Material {e.get('was') or '?'}")
    if meta.get('realistischeKI') is None:
        out.append((LOOK, 'Angabe fehlt, ob realistisch wirkende KI-Inhalte vorkommen'))
    elif meta['realistischeKI']:
        out.append((LOOK, 'Realistische KI-Inhalte: beim Upload die Kennzeichnung in YouTube Studio setzen'))
    return out


def originality(meta, base, hist=None):
    out, lines = [], [l for l in meta.get('drehbuch') or [] if str(l).strip()]
    if meta.get('drehbuchDatei'):
        try:
            lines += [l.strip() for l in (base / meta['drehbuchDatei']).read_text(encoding='utf-8').splitlines() if l.strip()]
        except OSError:
            out.append((LOOK, f"Drehbuch-Datei nicht gefunden: {meta['drehbuchDatei']}"))
    if not str(meta.get('titel') or '').strip():
        return out + [(STOP, 'Titel fehlt')], {}
    if len(meta['titel']) > 100:
        out.append((STOP, f"Titel hat {len(meta['titel'])} Zeichen, YouTube erlaubt 100"))
    item = {'youtube': {'title': meta['titel'], 'description': meta.get('beschreibung') or '', 'comment': meta.get('kommentar') or ''},
            'lines': [{'q': l, 'a': ''} for l in lines], 'story': {'type': 'hand-upload'}, 'evidence': {'claims': meta.get('belege') or []}}
    hist = guard.history() if hist is None else hist
    out += [(STOP, x) for x in guard.claim_problems(item)] + [(STOP, 'Duplikat: ' + x) for x in guard.duplicate_problems(item, hist)]
    if len(str(meta.get('kern') or '').split()) < 5:
        out.append((LOOK, 'Der eigene Kern des Videos ist nicht beschrieben'))
    metrics = {}
    if not lines:
        out.append((LOOK, 'Kein Drehbuch angegeben: Ähnlichkeit zu früheren Videos nicht geprüft'))
    else:
        notes, metrics = guard.warnings(item, hist, guard.config())
        out += [(LOOK, 'Hinweis: ' + n) for n in notes if n.startswith(('Textähnlichkeit', 'wenig neue', 'sensibles'))]
    return out, metrics


def preflight(video, meta, hist=None):
    video = Path(video)
    t, mt = tech(video)
    o, mo = originality(meta, video.parent, hist)
    groups = [('Technik', t), ('Audio- und Bildrechte', rights(meta)), ('Originalität und Aussagen', o)]
    levels = [l for _, g in groups for l, _ in g]
    return {'ergebnis': STOP if STOP in levels else LOOK if LOOK in levels else 'BEREIT', 'gruppen': groups, 'technik': mt, 'text': mo}


def report(video, meta, r):
    L = [f"# Preflight: {meta.get('titel') or Path(video).name}", '', f"## Ergebnis: {r['ergebnis']}", '', f'> {guard.DISCLAIMER}', '',
         f"Geprüft am {dt.datetime.now():%d.%m.%Y %H:%M} · Datei `{Path(video).name}` · SHA-256 `{audio_db.sha(video)[:16]}…`", '']
    for n, g in r['gruppen']:
        L += [f'## {n}', ''] + ([f'- **{l}** {t}' for l, t in sorted(g, key=lambda x: x[0] != STOP)] or ['- nichts gefunden']) + ['']
    L += ['## Messwerte', ''] + [f'- {k}: {v}' for k, v in {**r['technik'], **r['text']}.items()]
    L += ['', '## Nicht automatisch prüfbar', '', '- Ob die Angaben zu Rechten vollständig und wahr sind', '- Ob Bilder, Figuren oder Melodien fremden Werken ähneln',
          '- Ob das Video gut ist: bitte einmal komplett mit Ton ansehen']
    return '\n'.join(L) + '\n'


def main(a):
    if len(a) == 2 and a[0] == 'neu':
        f = Path(a[1]).with_suffix('.preflight.json')
        if f.exists():
            print('Gibt es schon:', f)
            return 2
        f.write_text(json.dumps(VORLAGE, ensure_ascii=False, indent=1), encoding='utf-8')
        print('Fragebogen angelegt:', f, '\nAusfüllen, dann:', 'python3', Path(__file__).name, a[1])
        return 0
    if len(a) != 1 or a[0].startswith('-'):
        print(__doc__)
        return 2
    v = Path(a[0])
    f = v.with_suffix('.preflight.json')
    if not v.is_file():
        print('Datei nicht gefunden:', v)
        return 1
    if not f.exists():
        main(['neu', a[0]])
        return 2
    try:
        meta = json.loads(f.read_text(encoding='utf-8'))
    except ValueError as ex:
        print('Fragebogen ist kein gültiges JSON:', ex)
        return 1
    r = preflight(v, meta)
    v.with_suffix('.preflight.md').write_text(report(v, meta, r), encoding='utf-8')
    print(f"\n{r['ergebnis']}: {v.name}\n")
    for n, g in r['gruppen']:
        for l, t in g:
            print(f'  {l:8} [{n}] {t}')
    print(f"\nBericht: {v.with_suffix('.preflight.md')}\n{guard.DISCLAIMER}")
    return {'BEREIT': 0, STOP: 1, LOOK: 2}[r['ergebnis']]


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
