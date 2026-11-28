#!/usr/bin/env python3
"""PERCEPT LAB v2 – nächste Folge aus perceptlab/queue rendern, prüfen und geplant hochladen.

  python perceptlab/publish.py            1 Folge pro Tag (Slot SLOT Berlin), Stand in perceptlab/state.json
  python perceptlab/publish.py --dry      nur rendern + QA, kein Upload

Ablauf: tts_mix (Stimme/Timing) → Remotion (src/perceptlab) → autopilot.qa_check (Upload-Sperre bei Defekt)
→ studio/produce.upload (Kanal-Schutz, privat + publishAt). Folgen mit "hold": true werden übersprungen.
Läuft unabhängig von den alten PERCEPT-LAB-Episoden (studio/produce.py, Slot 16:30).
"""
import argparse
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'perceptlab'))
sys.path.insert(0, str(ROOT / 'studio'))
sys.path.insert(0, str(ROOT / 'autopilot'))
import produce as P  # noqa: E402  (studio/produce.py)
import tts_mix  # noqa: E402

CID = 'perceptlab'
SLOT = (20, 30)  # Berlin – anderer Slot als die alten Episoden (16:30)
QUEUE = ROOT / 'perceptlab' / 'queue'
BUILD = ROOT / 'public' / 'perceptlab' / 'build'


STATE = ROOT / 'perceptlab' / 'state.json'  # eigene Datei → keine Git-Konflikte mit studio-produce


def load_state():
    return json.loads(STATE.read_text()) if STATE.exists() else {'v2': {}}


def save_state(st):
    STATE.write_text(json.dumps(st, indent=1, ensure_ascii=False) + '\n')


def next_when(st):
    now = dt.datetime.now(P.BERLIN)
    when = now.replace(hour=SLOT[0], minute=SLOT[1], second=0, microsecond=0)
    if when < now + dt.timedelta(minutes=90):
        when += dt.timedelta(days=1)
    taken = {u['publish_at'][:10] for u in st.get('v2', {}).values()}
    while when.date().isoformat() in taken:
        when += dt.timedelta(days=1)
    return when


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dry', action='store_true')
    a = ap.parse_args()
    c, st = P.cfg(CID), load_state()
    st.setdefault('v2', {})
    today = dt.datetime.now(dt.timezone.utc).date().isoformat()
    if not a.dry and any(u.get('uploaded', '').startswith(today) for u in st['v2'].values()):
        print('perceptlab v2: heute schon hochgeladen'); return
    eps = []
    for p in sorted(QUEUE.glob('*.json')):
        e = json.loads(p.read_text(encoding='utf-8'))
        if e.get('hold') or e['id'] in st['v2'] or not e.get('youtube', {}).get('title'):
            continue
        eps.append(e)
    if not eps:
        print('::warning::perceptlab v2: keine Folge mehr in perceptlab/queue'); return
    if len(eps) < 3:
        print(f'::warning::perceptlab v2: nur noch {len(eps)} Folgen im Vorrat')
    ep = eps[0]
    eid = ep['id']
    tts_mix.main(str(QUEUE / f'{eid}.json'), str(BUILD))
    out = ROOT / 'out' / f'perceptlab_{eid}.mp4'
    out.parent.mkdir(exist_ok=True)
    subprocess.run(['npx', 'remotion', 'render', 'src/perceptlab/index.ts', 'PerceptLabShort', str(out),
                    f'--props={BUILD / f"ep_{eid}_props.json"}', '--codec=h264', '--crf=18'], cwd=ROOT, check=True)
    import autopilot as ap_  # noqa: E402
    qa = ap_.qa_check(out, {'format': 'short', 'id': f'perceptlab-{eid}'})  # wirft bei Defekt → kein Upload
    print('QA:', qa)
    if a.dry:
        print('(dry) fertig:', out); return
    when = next_when(st)
    Y = ep['youtube']
    vid = P.upload(CID, out, {'title': Y['title'], 'description': Y['description'], 'tags': Y.get('tags', [])}, c, when)
    st['v2'][eid] = dict(video_id=vid, publish_at=when.isoformat(), title=Y['title'],
                         uploaded=dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'))
    save_state(st)
    print(f'hochgeladen: {vid} → {when:%d.%m. %H:%M} Berlin')


if __name__ == '__main__':
    main()
