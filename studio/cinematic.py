"""STUDIO cinematic films – evidence-wall documentaries drawn in code (vendor/cinematic = cinematic-film engine, MIT).

A project folder (Short: channels/<ch>/episodes/NNN-slug/cinematic/, long: channels/<ch>/longs/NNN-slug/cinematic/):
  script.json   takes -> lines (text, spoken, hero, typed) – see vendor/cinematic + the engine's story rules
  scene.py      build_film(doc): items on doc.L / doc.W times, camera keys
  map.json      optional, maps for GeoMap;  prep/map_<name>.json may be committed so no download is needed
  photos.json   optional, images in assets/photos/ (only free licences)
and next to it meta.json: {"title", "description", "tags", "music": "public/sfx/....wav" (optional), "captions": "highlighter"}

  python studio/cinematic.py <project> --size 1080x1920 --out /tmp/x.mp4 [--voice bm_george] [--probe 2,8,15]
"""
import argparse, json, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VENDOR = ROOT / 'studio' / 'vendor' / 'cinematic'
S = VENDOR / 'scripts'


def sh(*args, cwd=None):
    print('$', ' '.join(map(str, args)), flush=True)
    subprocess.run([sys.executable, *map(str, args)], check=True, cwd=cwd)


def voice_takes(proj, voice, speed=0.98):
    """One WAV per take: the lines read one by one (Kokoro), 0.9 s of silence between them (split_takes cuts there)."""
    import numpy as np, soundfile as sf
    sys.path.insert(0, str(ROOT / 'studio' / 'engine'))
    from voice import models
    from kokoro_onnx import Kokoro
    kk = Kokoro(*models())
    out = proj / 'audio' / 'takes'
    out.mkdir(parents=True, exist_ok=True)
    say = {}
    pron = ROOT / 'studio' / 'engine' / 'pronunciations.json'
    if pron.exists():
        say = json.loads(pron.read_text())
    for t in json.loads((proj / 'script.json').read_text())['takes']:
        parts, sr = [], 24000
        for l in t['lines']:
            text = l.get('spoken') or l['text']
            for k, v in say.items():
                text = text.replace(k, v)
            a, sr = kk.create(text, voice=voice, speed=speed, lang='en-gb' if voice.startswith('b') else 'en-us')
            parts += [a, np.zeros(int(sr * 0.9))]
        sf.write(out / f"{t['take']}.wav", np.concatenate(parts), sr)


class Result:
    def __init__(self, proj):
        tm = json.loads((proj / 'audio' / 'timing.json').read_text())
        self.T = tm['total_duration']
        self.L = [dict(t0=s['start'], t1=s['end']) for s in tm['segments']]
        self.lines = [s['caption'] for s in tm['segments']]


def build(src, work, mp4, voice='bm_george', size='1080x1920', meta=None, probe=None):
    """Voice, map, assets, sound and render one cinematic project; returns Result (duration, line times)."""
    src, work, mp4 = Path(src), Path(work), Path(mp4)
    meta = meta or {}
    proj = work / 'proj'
    if proj.exists():
        shutil.rmtree(proj)
    shutil.copytree(src, proj, ignore=shutil.ignore_patterns('out', 'audio'))
    (proj / 'fonts').mkdir(exist_ok=True)
    for f in (VENDOR / 'fonts').glob('*.ttf'):
        if not (proj / 'fonts' / f.name).exists():
            shutil.copy(f, proj / 'fonts' / f.name)
    if not (proj / 'photos.json').exists():
        (proj / 'photos.json').write_text('{"photos": []}')
    P = ['--project', proj]
    voice_takes(proj, voice)
    sh(S / 'split_takes.py', *P)
    vertical = int(size.split('x')[1]) > int(size.split('x')[0])
    # Shorts: first word at 0.15 s (hook in second 0), short hold at the end (loop)
    sh(S / 'build_narration.py', *P, *(['--lead', '0.15', '--tail', '1.4'] if vertical else []))
    prep = proj / 'assets' / 'prep'
    if (proj / 'map.json').exists() and not any(prep.glob('map_*.json')):
        sh(S / 'make_map.py', *P)
    sh(S / 'prep_assets.py', *P)
    if probe:
        sh(S / 'render.py', *P, '--probe', probe, '--size', size)
        return Result(proj)
    sh(S / 'render.py', *P, '--cues')
    sh(S / 'build_sfx.py', *P)
    mix = ['--music', ROOT / meta['music']] if meta.get('music') else []
    if mix:  # loop the bed to the film's length
        dur = json.loads((proj / 'audio' / 'timing.json').read_text())['total_duration']
        bed = proj / 'audio' / 'score.wav'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-stream_loop', '-1', '-i', str(mix[1]), '-t', str(dur + 1), str(bed)], check=True)
        mix = ['--music', bed]
    sh(S / 'mix_soundtrack.py', *P, *mix)
    raw = proj / 'out' / 'raw.mp4'
    sh(S / 'render.py', *P, '--size', size, '--out', raw, '--audio', proj / 'audio' / 'mix.m4a')
    mp4.parent.mkdir(parents=True, exist_ok=True)
    sh(S / 'burn_captions.py', *P, '--video', raw, '--audio', proj / 'audio' / 'mix.m4a',
       '--style', meta.get('captions', 'highlighter'), '--crf', '22', '--out', mp4)
    raw.unlink(missing_ok=True)
    return Result(proj)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('project'); ap.add_argument('--size', default='1080x1920'); ap.add_argument('--out', default='/tmp/cinematic/final.mp4')
    ap.add_argument('--voice', default='bm_george'); ap.add_argument('--probe', default=None); ap.add_argument('--work', default='/tmp/cinematic')
    a = ap.parse_args()
    pj = Path(a.project)
    meta = json.loads((pj.parent / 'meta.json').read_text()) if (pj.parent / 'meta.json').exists() else {}
    r = build(pj, a.work, a.out, a.voice, a.size, meta, a.probe)
    print('Dauer', r.T, 's')
