"""STUDIO long videos — 16:9 animated long-form (ReachMora 2D long-form kit, encrypted in studio/kits).

  python studio/longform.py <channel> [--dry] [--res 1080]

A long video project lives in studio/channels/<channel>/longs/NNN-slug/:
  script.txt   the narration, one paragraph per line; chapter cards as lines starting with "# "
  story.json   the storyboard for the kit (see the kit's references/story-format.md)
  meta.json    {"title": ..., "description": ..., "tags": [...]}  (+ optional "voice")
               + "thumb": {"text": "2-4 HUGE WORDS", "hl": "accent word(s)", "shot": N, "side": "left|right"}
                 (custom thumbnail, studio/thumb.py; without it: first 3 title words, auto-picked frame)

  python studio/longform.py <channel> --retro-thumbs   thumbnails for already uploaded longs without one
The oldest project that is not yet in state.json "longs_done" is voiced (Kokoro), aligned, rendered and
uploaded as a scheduled video (channel.json "long_time", default 17:00 Berlin, today if ≥ 2 h ahead, else tomorrow).
"""
import argparse, datetime as dt, json, os, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'studio'))
sys.path.insert(0, str(ROOT / 'studio' / 'engine'))
import produce as P
import thumb as T

KIT = ROOT / 'studio' / 'kits' / '_unpacked' / 'reachmora-2d-longform'


def voice_wav(script, out, voice):
    import numpy as np, soundfile as sf
    from voice import models
    from kokoro_onnx import Kokoro
    k = Kokoro(*models())
    paras = [l.strip() for l in script.read_text().splitlines() if l.strip() and not l.strip().startswith('#')]
    parts, sr = [], 24000
    for p in paras:
        a, sr = k.create(p, voice=voice, speed=1.0, lang='en-us')
        parts += [a, np.zeros(int(sr * 0.45), np.float32)]
    sf.write(out, np.concatenate(parts), sr)


def run(*args):
    print('$', ' '.join(map(str, args)), flush=True)
    subprocess.run([sys.executable, '-m', 'engine', *map(str, args)], cwd=KIT, check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('channel'); ap.add_argument('--dry', action='store_true'); ap.add_argument('--res', default='1080')
    ap.add_argument('--project', default=None, help='a project folder to render instead of the queue (tests)')
    ap.add_argument('--retro-thumbs', action='store_true')
    a = ap.parse_args()
    cid = a.channel
    c, st = P.cfg(cid), P.load_state(cid)
    st.setdefault('longs_done', {})
    if a.retro_thumbs:
        return retro_thumbs(cid, c, st)
    today = dt.datetime.now(dt.timezone.utc).date().isoformat()
    if not a.project and not a.dry and any(u.get('uploaded', '').startswith(today) for u in st['longs_done'].values()):
        print(f'{cid}: heute schon ein langes Video hochgeladen'); return
    if a.project:
        projects = [Path(a.project)]
    else:
        d = P.STUDIO / 'channels' / cid / 'longs'
        # kit projects (story.json + script.txt) and cinematic projects (cinematic/script.json + meta.json)
        projects = sorted(p for p in d.iterdir() if ((p / 'story.json').exists() and (p / 'script.txt').exists()) or (p / 'cinematic' / 'script.json').exists()) if d.exists() else []
        if not KIT.exists():
            projects = [p for p in projects if (p / 'cinematic' / 'script.json').exists()]
        projects = [p for p in projects if p.name not in st['longs_done']]
        if not a.dry:  # meta.json "hold": true = nur Probelauf, kein Upload bis zur Freigabe
            projects = [p for p in projects if not ((p / 'meta.json').exists() and json.loads((p / 'meta.json').read_text()).get('hold'))]
    if not projects:
        print(f'{cid}: kein langes Video in der Warteschlange'); return
    src = projects[0]
    meta = json.loads((src / 'meta.json').read_text()) if (src / 'meta.json').exists() else {}
    if (src / 'cinematic' / 'script.json').exists():
        return cinematic_long(cid, c, st, src, meta, a.dry)
    if not KIT.exists():
        print('::error::Kit nicht entpackt (studio/kits/unpack.sh, Secret STUDIO_KIT_KEY)'); sys.exit(1)
    work = Path(os.environ.get('STUDIO_WORK', '/tmp/studio')) / cid / f'long-{src.name}'
    if work.exists(): shutil.rmtree(work)
    work.mkdir(parents=True)
    for f in ('script.txt', 'story.json'):
        shutil.copy(src / f, work / f)
    print(f'== {cid}: langes Video {src.name}', flush=True)
    voice_wav(work / 'script.txt', work / 'voice.wav', meta.get('voice') or c.get('voice', 'bm_george'))
    run('align', work)
    run('plan', work)
    run('all', work, '--res', a.res)
    mp4 = sorted((work / 'out').glob('*.mp4'))[-1]
    print('fertig:', mp4, flush=True)
    thumb = make_thumb(work, meta, a.res, mp4)
    if a.dry:
        return
    now = dt.datetime.now(P.BERLIN)
    h, m = map(int, c.get('long_time', '17:00').split(':'))
    when = now.replace(hour=h, minute=m, second=0, microsecond=0)
    if when < now + dt.timedelta(hours=2):
        when += dt.timedelta(days=1)
    E = dict(title=meta.get('title') or json.loads((work / 'story.json').read_text()).get('title', src.name),
             description=meta.get('description', ''), tags=meta.get('tags', []))
    vid = P.upload(cid, mp4, E, {**c, **c.get('long_meta', {})}, when)   # channel.json "long_meta": own tags/footer/category for long videos
    ok = bool(thumb) and T.set_thumbnail(cid, vid, thumb)
    st['longs_done'][src.name] = dict(video_id=vid, publish_at=when.isoformat(), title=E['title'], thumb=ok,
                                      uploaded=dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'))
    P.save_state(cid, st)
    print(f'OK langes Video https://youtu.be/{vid}  (öffentlich ab {when:%d.%m. %H:%M})')


def schedule(c):
    now = dt.datetime.now(P.BERLIN)
    h, m = map(int, c.get('long_time', '17:00').split(':'))
    when = now.replace(hour=h, minute=m, second=0, microsecond=0)
    return when + dt.timedelta(days=1) if when < now + dt.timedelta(hours=2) else when


def cinematic_long(cid, c, st, src, meta, dry):
    """Evidence-wall documentary in 16:9 (studio/cinematic.py, cinematic-film engine)."""
    import cinematic
    work = Path(os.environ.get('STUDIO_WORK', '/tmp/studio')) / cid / f'long-{src.name}'
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True)
    mp4 = work / 'out' / 'final.mp4'
    print(f'== {cid}: langes Video (cinematic) {src.name}', flush=True)
    cinematic.build(src / 'cinematic', work, mp4, voice=meta.get('voice') or c.get('voice', 'bm_george'), size='1920x1080', meta=meta)
    thumb = None
    try:
        t = meta.get('thumb') or {}
        thumb = work / 'out' / 'thumb.jpg'
        T.make(mp4, t.get('text') or T.default_text(meta.get('title') or 'WATCH THIS'), thumb, t.get('hl', ''), t.get('color', '#FFD400'), t.get('side', 'left'))
    except Exception as ex:
        print(f'::warning::Thumbnail fehlgeschlagen: {ex}'); thumb = None
    if dry:
        print('fertig (dry):', mp4); return
    when = schedule(c)
    E = dict(title=meta['title'], description=meta.get('description', ''), tags=meta.get('tags', []))
    vid = P.upload(cid, mp4, E, {**c, **c.get('long_meta', {})}, when)   # channel.json "long_meta": own tags/footer/category for long videos
    ok = bool(thumb) and T.set_thumbnail(cid, vid, thumb)
    st['longs_done'][src.name] = dict(video_id=vid, publish_at=when.isoformat(), title=E['title'], thumb=ok, kind='cinematic',
                                      uploaded=dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'))
    P.save_state(cid, st)
    print(f'OK langes Video https://youtu.be/{vid}  (öffentlich ab {when:%d.%m. %H:%M})')


def _segs(work, res):
    return work / 'work' / ('segs' if str(res) == '1080' else f'segs{res}')


def _thumb_shots(work, meta):
    t = meta.get('thumb') or {}
    if 'shot' in t:
        return [int(t['shot'])]
    shots = json.loads((work / 'story.json').read_text()).get('shots', [])
    good = [i for i, s in enumerate(shots) if s.get('kind') in ('closeup', 'versus', 'wide', 'crowd', 'skyline', 'map')]
    return good[:8] or list(range(min(6, len(shots))))


def make_thumb(work, meta, res, mp4=None):
    """Thumbnail from the chosen/auto shots of the rendered segments (fallback: whole video)."""
    try:
        t = meta.get('thumb') or {}
        text = t.get('text') or T.default_text(meta.get('title') or 'WATCH THIS')
        segs = _segs(work, res)
        tmp = work / 'thumbsrc'
        shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir()
        for i in _thumb_shots(work, meta):
            f = segs / f'{i:04d}.mp4'
            if f.exists():
                shutil.copy(f, tmp / f.name)
        src = tmp if any(tmp.iterdir()) else mp4
        out = work / 'out' / 'thumb.jpg'
        out.parent.mkdir(exist_ok=True)
        T.make(src, text, out, t.get('hl', ''), t.get('color', '#FFD400'), t.get('side', 'left'))
        print('Thumbnail:', out, flush=True)
        return out
    except Exception as ex:
        print(f'::warning::Thumbnail fehlgeschlagen: {ex}')
        return None


def retro_thumbs(cid, c, st):
    d = P.STUDIO / 'channels' / cid / 'longs'
    for name, info in st['longs_done'].items():
        if info.get('thumb') or not (d / name / 'story.json').exists():
            continue
        src = d / name
        meta = json.loads((src / 'meta.json').read_text()) if (src / 'meta.json').exists() else {}
        work = Path(os.environ.get('STUDIO_WORK', '/tmp/studio')) / cid / f'thumb-{name}'
        shutil.rmtree(work, ignore_errors=True); work.mkdir(parents=True)
        for f in ('script.txt', 'story.json'):
            shutil.copy(src / f, work / f)
        print(f'== {cid}: Thumbnail nachträglich für {name}', flush=True)
        voice_wav(work / 'script.txt', work / 'voice.wav', meta.get('voice') or c.get('voice', 'bm_george'))
        run('align', work); run('plan', work)
        run('render', work, '--res', '720', '--shots', ','.join(map(str, _thumb_shots(work, meta))))
        th = make_thumb(work, meta, 720)
        if th and T.set_thumbnail(cid, info['video_id'], th):
            info['thumb'] = True
            P.save_state(cid, st)


if __name__ == '__main__':
    main()
