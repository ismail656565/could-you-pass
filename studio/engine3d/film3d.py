"""STUDIO 3D film engine – real 3D scenes with animated characters (three.js, rendered on the CPU in headless Chrome).

  python studio/engine3d/film3d.py <episode dir> --work /tmp/ep --sheet           contact sheet (look at it!) + motion check
  python studio/engine3d/film3d.py <episode dir> --work /tmp/ep --stills 0,1.5,8  single pictures
  python studio/engine3d/film3d.py <episode dir> --work /tmp/ep                   full video -> <work>/final.mp4
  add --novoice to test the pictures without the voice model (line lengths are estimated)

An episode is a folder with meta.json (title, description, tags, lines ...) and scene.js. How to write them: studio/engine3d/README.md
Voice, word timing, pronunciation, music and mix are the same as in engine/film.py.
"""
import argparse, base64, http.server, json, math, os, re, subprocess, sys, threading, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
STUDIO = HERE.parent
sys.path.insert(0, str(STUDIO / 'engine'))
FPS, W, H = 30, 1080, 1920


def timeline(man, meta):
    """line + word times on the film's clock (same rules as engine/film.py)"""
    gaps = meta.get('gaps') or [0.1] + [0.28] * (len(man) - 1)
    t, L = 0.0, []
    for i, m in enumerate(man):
        t += gaps[i] if i < len(gaps) else 0.28
        L.append(dict(text=m['text'], file=m.get('file'), t0=round(t, 3), t1=round(t + m['dur'], 3),
                      words=[dict(w=w['w'], t0=round(t + w['t0'], 3), t1=round(t + w['t1'], 3)) for w in m['words']]))
        t += m['dur']
    return dict(lines=L, T=round(t + meta.get('tail', 0.9), 3))


def fake_voice(lines):
    """estimated timing (about 2.9 words per second, like the real voices) for quick picture tests"""
    man = []
    for s in lines:
        ws = s.split(); t, out = 0.0, []
        for w in ws:
            d = 0.79 * (0.13 + 0.047 * len(w) + (0.22 if w[-1] in '.!?' else 0.1 if w[-1] in ',:;' else 0))
            out.append(dict(w=w, t0=t, t1=t + d * 0.92)); t += d
        man.append(dict(text=s, dur=t, words=out))
    return man


class Server:
    """serves the kit, the fonts, the episode's scene.js (and pictures next to it) and the timeline"""
    def __init__(self, ep, tl):
        ep = Path(ep).resolve(); data = json.dumps(tl).encode()

        class Hd(http.server.SimpleHTTPRequestHandler):
            def log_message(self, *a): pass
            def do_GET(self):
                p = self.path.split('?')[0]
                if p == '/timeline.json': body, ty = data, 'application/json'
                else:
                    f = (STUDIO / 'fonts' / p[7:]) if p.startswith('/fonts/') else (HERE / 'web' / p.lstrip('/'))
                    if not f.is_file(): f = ep / p.lstrip('/')
                    f = f.resolve()
                    if not f.is_file() or not any(str(f).startswith(str(r)) for r in (HERE / 'web', STUDIO / 'fonts', ep)): self.send_error(404); return
                    body = f.read_bytes(); ty = {'.js': 'text/javascript', '.html': 'text/html', '.png': 'image/png', '.jpg': 'image/jpeg', '.woff': 'font/woff', '.json': 'application/json'}.get(f.suffix, 'application/octet-stream')
                self.send_response(200); self.send_header('Content-Type', ty); self.send_header('Content-Length', str(len(body))); self.end_headers(); self.wfile.write(body)
        self.s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Hd)
        self.url = f'http://127.0.0.1:{self.s.server_address[1]}/index.html'
        threading.Thread(target=self.s.serve_forever, daemon=True).start()

    def close(self): self.s.shutdown()


ARGS = ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--disable-dev-shm-usage']


def browser(p):
    err = None
    for kw in ({}, dict(channel='chrome'), dict(executable_path=os.environ.get('CHROME_PATH') or '/usr/bin/google-chrome')):
        try: return p.chromium.launch(args=ARGS, **kw)
        except Exception as e: err = e
    raise RuntimeError(f'no Chrome/Chromium found: {err}')


def page(b, url):
    pg = b.new_page(viewport=dict(width=600, height=1000))
    log = []
    pg.on('console', lambda m: log.append(m.text) if m.type in ('error', 'warning') else None)
    pg.goto(url); pg.wait_for_function('window.ready || window.err', timeout=120000)
    e = pg.evaluate('window.err')
    sh = [x for x in log if 'Shader Error' in x]
    if sh: raise RuntimeError('shader: ' + sh[0][:1500])
    if e: raise RuntimeError('scene.js: ' + e + ('\n' + '\n'.join(x for x in log if 'GPU stall' not in x and 'GL Driver' not in x)[:1500]))
    return pg


def grab(pg, t):
    d = pg.evaluate('(t) => { try { return window.shot(t) } catch (e) { return "ERR" + (e.stack || e) } }', t)
    if d.startswith('ERR'): raise RuntimeError(f'scene.js at {t:.2f} s: {d[3:]}')
    return base64.b64decode(d)


def _worker(url, jobs, out, k, n):
    """own process: renders every n-th block of frames"""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = browser(p); pg = page(b, url)
        for f in jobs[k::n]:
            Path(out, f'f{f:05d}.jpg').write_bytes(grab(pg, f / FPS))
        b.close()


# ------------------------------------------------------------------ motion check: does something happen in the first seconds?
def motion(frames):
    """frames: [(t, PIL image)] sorted. Returns the mean picture change per second inside the film (0-100) and the longest still stretch"""
    import numpy as np
    A = [(t, np.asarray(im.convert('L').resize((108, 192)).crop((0, 0, 108, 138))).astype('float32')) for t, im in frames]
    d = [(b[0], float(abs(b[1] - a[1]).mean()) / 2.55 / max(1e-3, b[0] - a[0])) for a, b in zip(A, A[1:])]
    head = [x for t, x in d if t <= 3.05]
    still, cur, last = 0.0, 0.0, A[0][0]
    for t, x in d:
        cur = cur + (t - last) if x < 1.2 else 0.0; last = t; still = max(still, cur)
    return dict(first3s=round(sum(head) / max(1, len(head)), 2), all=round(sum(x for _, x in d) / max(1, len(d)), 2), longest_still=round(still, 2))


def motion_of_video(mp4):
    """same check for any finished mp4 (used by produce.py for every engine)"""
    import io
    from PIL import Image
    r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', str(mp4), '-vf', 'fps=5,scale=108:192', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True, check=True).stdout
    n = len(r) // (108 * 192)
    return motion([(i / 5, Image.frombytes('L', (108, 192), r[i * 108 * 192:(i + 1) * 108 * 192])) for i in range(n)])


def cue(tl, c):
    """same cue syntax as in scene.js (2.5, 'L2', 'L2.end', 'L2:word#2', 'L2@0.5', 'END', each with +0.3 / -0.2)"""
    if isinstance(c, (int, float)): return float(c)
    m = re.match(r'^\s*(.+?)\s*((?:[+-]\s*[\d.]+\s*)*)$', str(c)); base = m.group(1); off = sum(float(x.replace(' ', '')) for x in re.findall(r'[+-]\s*[\d.]+', m.group(2)))
    if base == 'END': return tl['T'] + off
    if re.match(r'^[\d.]+$', base): return float(base) + off
    f = re.match(r'^L(\d+)(?:@([\d.]+)|(\.end)|:([^#]+)(?:#(\d+))?)?$', base); ln = tl['lines'][int(f.group(1))]
    if f.group(2): return ln['t0'] + (ln['t1'] - ln['t0']) * float(f.group(2)) + off
    if f.group(3): return ln['t1'] + off
    if f.group(4):
        n = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
        return [w['t0'] for w in ln['words'] if n(w['w']).startswith(n(f.group(4)))][int(f.group(5) or 1) - 1] + off
    return ln['t0'] + off


def check(tl, info, mo, man):
    """retention rules as text; every line with !! should be fixed"""
    T, sh = tl['T'], sorted(set(info['shots'])); L = [(round(b - a, 1), round(a, 1)) for a, b in zip(sh, sh[1:] + [T])]; out = []
    out.append(f"check: {len(sh)} shots, first cut {sh[1] if len(sh) > 1 else T:.1f} s, longest shot {max(L)[0]} s (from {max(L)[1]} s)")
    if mo['first3s'] < 6: out.append('!! too little moves in the first 3 s: start in the middle of the action')
    if len(sh) < 2 or sh[1] > 2.6: out.append('!! first new shot later than 2.6 s')
    long = [f'{a} s ({d} s)' for d, a in L if d > 4.2]
    if long: out.append('!! shots longer than 4 s, add a cut or a big move: from ' + ', '.join(long))
    short = [f'{a} s ({d} s)' for d, a in L if d < 0.6]
    if short: out.append('!! shots shorter than 0.6 s (nobody can read them): at ' + ', '.join(short))
    from sfx3d import SFX
    bad = sorted({s['kind'] for s in info['sounds']} - set(SFX))
    if bad: out.append(f'!! unknown sfx {bad}: use {" ".join(sorted(SFX))}')
    if T > 36: out.append(f'!! {T:.0f} s is long: cut words (best 15-30 s)')
    for m in man:
        if m.get('match', 1) < 0.75 and m.get('asr'): out.append(f"!! voice line {m['i']} heard as \"{m['asr']}\" - if a name is wrong use \"say\" in meta.json")
    return out + [('' if str(w).startswith('note') else '!! ') + str(w) for w in info.get('warn', [])]


def build(ep, work, out_mp4, voice=None, stills=None, sheet=False, novoice=False, log=print):
    """narrate (cached) -> render frames in Chrome -> sound -> mp4. Returns an object with T, L (like film.Film) and motion"""
    from types import SimpleNamespace
    from playwright.sync_api import sync_playwright
    ep, work = Path(ep), Path(work); work.mkdir(parents=True, exist_ok=True)
    meta = json.loads((ep / 'meta.json').read_text())
    if novoice: man = fake_voice(meta['lines'])
    else:
        from voice import narrate
        man = narrate(meta['lines'], work / 'vo', meta.get('voice') or voice or 'bm_george', meta.get('speed', 1.06), meta.get('say'))
    tl = timeline(man, meta); tl['meta'] = {k: meta[k] for k in ('display', 'caption', 'ink') if k in meta}; tl['stamp'] = int(time.time() * 1000)
    mu = meta.get('music'); tl['stops'] = [[cue(tl, a), cue(tl, b)] for a, b in (mu.get('stop', []) if isinstance(mu, dict) else [])]
    film = SimpleNamespace(T=tl['T'], L=[dict(t0=l['t0'], t1=l['t1']) for l in tl['lines']], lines=meta['lines'], motion=None)
    srv = Server(ep, tl)
    try:
        if stills or sheet:
            from PIL import Image, ImageDraw
            import io
            with sync_playwright() as p:
                b = browser(p); pg = page(b, srv.url); info = pg.evaluate('window.info()')
                if stills:
                    for s in stills:
                        (work / f'still_{s}.jpg').write_bytes(grab(pg, float(s)))
                if sheet:
                    T = tl['T']; ts = sorted(set([0, 0.3, 0.7, 1.2, 1.8, 2.5] + [round(3.2 + i * max(0.8, (T - 3.6) / 17), 2) for i in range(18)])); ts = [t for t in ts if t < T - 0.25] + [round(T - 0.05, 2)]
                    ims = [(t, Image.open(io.BytesIO(grab(pg, t))).convert('RGB')) for t in ts]
                    fine = [(i / 5, Image.open(io.BytesIO(grab(pg, i / 5)))) for i in range(int(3.2 * 5))]
                    film.motion = motion(fine)
                    w, h, c = 270, 480, 8; r = math.ceil(len(ims) / c); S = Image.new('RGB', (w * c, (h + 22) * r), (18, 18, 22)); d = ImageDraw.Draw(S)
                    for i, (t, im) in enumerate(ims):
                        x, y = (i % c) * w, (i // c) * (h + 22); S.paste(im.resize((w, h), Image.LANCZOS), (x, y + 22)); li = next((k for k, l in enumerate(tl['lines']) if l['t0'] <= t <= l['t1'] + 0.3), None); d.text((x + 6, y + 5), f'{t:.1f} s' + (f'  L{li}' if li is not None else ''), fill=(255, 220, 90))
                    S.save(work / 'sheet.jpg', quality=88); log(f"  sheet: {work / 'sheet.jpg'}  length {T:.1f} s  motion first 3 s: {film.motion['first3s']} (good >= 6)")
                    for x in check(tl, info, film.motion, man if not novoice else []): log('  ' + x)
                    for k, l in enumerate(tl['lines']): log(f"  L{k} {l['t0']:.2f}-{l['t1']:.2f}  " + ' '.join(f"{q['w']}@{q['t0']:.2f}" for q in l['words']))
                b.close()
            return film
        frames = work / 'frames'; frames.mkdir(exist_ok=True)
        for f in frames.glob('*.jpg'): f.unlink()
        with sync_playwright() as p:
            b = browser(p); pg = page(b, srv.url); info = pg.evaluate('window.info()'); b.close()
        import multiprocessing as mp
        N = int(tl['T'] * FPS); jobs = list(range(N)); n = max(1, int(os.environ.get('STUDIO3D_WORKERS') or min(4, os.cpu_count() or 2)))
        ctx = mp.get_context('spawn'); ps = [ctx.Process(target=_worker, args=(srv.url, jobs, str(frames), k, n)) for k in range(n)]
        t0 = time.time(); [q.start() for q in ps]
        while any(q.is_alive() for q in ps):
            time.sleep(10); done = len(list(frames.glob('*.jpg'))); log(f'  3D {done}/{N} frames  {time.time() - t0:.0f} s', flush=True)
        if any(q.exitcode for q in ps) or len(list(frames.glob('*.jpg'))) < N: raise RuntimeError('3D render failed (see the log above)')
        wav = work / 'audio.wav'
        from sfx3d import soundtrack
        soundtrack(meta, tl, info['sounds'], str(wav))
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', str(frames / 'f%05d.jpg'), '-i', str(wav), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
                        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', str(out_mp4)], check=True)
        film.motion = motion_of_video(out_mp4)
        for f in frames.glob('*.jpg'): f.unlink()
        log(f'  3D finished: {out_mp4}  {tl["T"]:.1f} s, {time.time() - t0:.0f} s render time, motion {film.motion}', flush=True)
        return film
    finally:
        srv.close()


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('episode'); ap.add_argument('--work', required=True); ap.add_argument('--out', default=None); ap.add_argument('--voice', default=None)
    ap.add_argument('--stills', default=None); ap.add_argument('--sheet', action='store_true'); ap.add_argument('--novoice', action='store_true')
    a = ap.parse_args()
    v = a.voice
    if not v:
        cj = Path(a.episode).resolve().parents[1] / 'channel.json'
        if cj.exists(): v = json.loads(cj.read_text()).get('voice')
    build(a.episode, a.work, a.out or str(Path(a.work) / 'final.mp4'), voice=v, stills=a.stills.split(',') if a.stills else None, sheet=a.sheet, novoice=a.novoice)
