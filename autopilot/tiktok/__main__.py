"""CLI:  python -m autopilot.tiktok <command>

  check                 read-only API check (key, organization, TikTok channel, schema, queue, rate limits)
  plan                  dry run: what would be scheduled where (no writes to Buffer)
  run                   one publishing pass in the configured TIKTOK_MODE (off|dryrun|draft|live)
  draft --item F [--mp4 M]   upload one existing Short as a Buffer DRAFT (approval test, never published)
  status                local history (YouTube + TikTok status side by side)
  stop | resume         emergency stop on/off (file autopilot/tiktok/STOP)
  cancel-scheduled --yes     emergency: delete OUR still-scheduled Buffer posts (keeps history)
Reports go to autopilot/tiktok/reports/*.json (no secrets inside).
"""
import argparse
import datetime as dt
import json
import sys
from pathlib import Path

from . import buffer_client as bc
from . import config, publisher
from .store import Store


def _write_report(name, data):
    config.REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    p = config.REPORTS_DIR / f'{name}.json'
    txt = json.dumps(data, indent=1, ensure_ascii=False, default=str)
    key = config.api_key()
    if key and key in txt:  # belt and braces
        txt = txt.replace(key, '***')
    p.write_text(txt, encoding='utf-8')
    return p


def _unwrap(t):
    while t and t.get('ofType'):
        t = t['ofType']
    return (t or {}).get('name')


def cmd_check(args):
    s = config.load()
    rep = {'at': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'), 'mode': s.mode,
           'emergencyStop': s.stopped, 'keyConfigured': bool(config.api_key()), 'ok': False, 'steps': []}

    def step(name, ok, **kw):
        rep['steps'].append(dict(step=name, ok=ok, **kw))
        print(('OK   ' if ok else 'FAIL ') + name + (f" – {kw}" if kw else ''))

    if not rep['keyConfigured']:
        step('api key', False, hint='set BUFFER_API_KEY (GitHub secret or autopilot/.env)')
        _write_report('check', rep)
        return 1
    c = bc.BufferClient(config.api_key(), log=publisher.log)
    try:
        orgs = c.organizations()
        step('organizations', bool(orgs), count=len(orgs))
        tiktok = []
        for o in orgs:
            chans = c.channels(o['id'])
            step('channels', True, organization=o['id'],
                 channels=[{'service': x.get('service'), 'name': x.get('name') or x.get('displayName'),
                            'id': x.get('id'), 'queuePaused': x.get('isQueuePaused')} for x in chans])
            tiktok += [(o['id'], x) for x in chans if str(x.get('service', '')).lower() == 'tiktok']
        step('tiktok channel', len(tiktok) >= 1, found=len(tiktok),
             hint=None if tiktok else 'connect TikTok in Buffer first')
        sch = c.graphql('query S { __schema { mutationType { fields { name args { name type { name kind ofType { name kind ofType { name kind } } } } } } } }')
        muts = {f['name']: f for f in ((sch.get('__schema') or {}).get('mutationType') or {}).get('fields') or []}
        for m in ('createPost', 'deletePost'):
            f = muts.get(m)
            arg = next((a for a in (f or {}).get('args') or [] if a['name'] == 'input'), None)
            tname = _unwrap(arg['type']) if arg else None
            fields = [x['name'] for x in ((c.type_fields(tname) or {}).get('inputFields') or [])] if tname else []
            need = {'createPost': {'text', 'channelId', 'schedulingType', 'mode', 'dueAt', 'assets', 'saveToDraft'},
                    'deletePost': {'id'}}[m]
            step(f'schema {m}', bool(f) and need <= set(fields), inputType=tname, missing=sorted(need - set(fields)))
        post_t = c.type_fields('Post') or {}
        pf = {x['name'] for x in post_t.get('fields') or []}
        step('schema Post', {'id', 'text', 'dueAt', 'channelId'} <= pf, missing=sorted({'id', 'text', 'dueAt', 'channelId'} - pf))
        svc = c.type_fields('Service') or {}
        step('schema Service enum', True, tiktokValue=[e['name'] for e in svc.get('enumValues') or [] if 'tiktok' in e['name'].lower()])
        dp = c.graphql('query D { __schema { mutationType { fields { name type { name kind ofType { name } } } } } }')
        dtype = next((_unwrap(f['type']) for f in ((dp.get('__schema') or {}).get('mutationType') or {}).get('fields') or []
                      if f['name'] == 'deletePost'), None)
        poss = c.graphql('query P { __type(name: %s) { possibleTypes { name } } }' % bc.gql_literal(dtype or '')).get('__type') or {}
        names = [x['name'] for x in poss.get('possibleTypes') or []]
        step('schema deletePost result', 'DeletePostSuccess' in names or not names, returnType=dtype, members=names)
        if tiktok:
            o, ch = tiktok[0]
            sched = c.posts(o, statuses=('scheduled',), channel_ids=[ch['id']])
            step('tiktok queue (scheduled posts)', True, count=len(sched))
            for stt in ('draft', 'sent', 'error'):  # used by reconciliation / sent tracking
                try:
                    n = len(c.posts(o, statuses=(stt,), channel_ids=[ch['id']], max_pages=1))
                    step(f'posts filter status={stt}', True, count=n)
                except bc.BufferError as ex:
                    step(f'posts filter status={stt}', False, code=ex.code, message=str(ex)[:200])
        rep['ok'] = all(x['ok'] for x in rep['steps'])
    except bc.BufferError as ex:
        step('api', False, code=ex.code, message=str(ex)[:300])
    rep['rate'] = {k: {'remaining': v[0], 'resetSec': v[1]} for k, v in c.rate.items()}
    rep['requests'] = c.requests_made
    p = _write_report('check', rep)
    print('report:', p)
    return 0 if rep['ok'] else 1


def cmd_schema(args):
    """Read-only introspection dump of the types this module relies on → reports/schema.json"""
    c = bc.BufferClient(config.api_key(), log=publisher.log)
    tq = ('fragment T on __Type { name kind ofType { name kind ofType { name kind ofType { name kind } } } } '
          'query X($n: String!) { __type(name: $n) { name kind fields { name args { name type { ...T } } type { ...T } } '
          'inputFields { name type { ...T } } enumValues { name } possibleTypes { name } } }')
    out = {}
    for n in ['Query', 'Mutation', 'Post', 'Channel', 'PostStatus', 'Service', 'EditPostInput', 'CreatePostInput',
              'PostInput', 'PostActionPayload', 'Asset', 'VideoAsset', 'PostAsset', 'SchedulingType', 'ShareMode',
              'PostMetadata'] + (args.types or []):
        try:
            out[n] = c.graphql(tq, {'n': n}).get('__type')
        except bc.BufferError as ex:
            out[n] = {'error': ex.code}
    out['_requests'] = c.requests_made
    print('report:', _write_report('schema', out))
    return 0


def _ffprobe_json(path):
    import shutil as sh
    import subprocess
    exe = sh.which('ffprobe')
    if not exe:
        return {'error': 'ffprobe not installed'}
    r = subprocess.run([exe, '-v', 'error', '-show_entries',
                        'stream=index,codec_type,codec_name,width,height,sample_rate,channels,duration,nb_frames:format=duration,size',
                        '-of', 'json', str(path)], capture_output=True, text=True, timeout=120)
    return json.loads(r.stdout or '{}')


def _loudness(path):
    import re
    import shutil as sh
    import subprocess
    ff = sh.which('ffmpeg')
    if not ff:
        return {}
    e = subprocess.run([ff, '-hide_banner', '-nostats', '-i', str(path), '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True, timeout=600).stderr
    summ = e[e.rfind('Summary:'):]
    out = {}
    for k, rx in (('integratedLUFS', r'I:\s*(-?[\d.]+) LUFS'), ('truePeak', r'Peak:\s*(-?[\d.]+) dBFS')):
        m = re.search(rx, summ)
        if m:
            out[k] = float(m.group(1))
    d = subprocess.run([ff, '-hide_banner', '-i', str(path), '-vf', 'fps=2,scale=120:-1,blackdetect=d=1:pix_th=0.1',
                        '-af', 'silencedetect=n=-50dB:d=2', '-f', 'null', '-'], capture_output=True, text=True, timeout=600).stderr
    out['blackSegments'] = len(re.findall(r'black_start', d))
    out['silentSegments'] = len(re.findall(r'silence_start', d))
    return out


def cmd_verify(args):
    """Read-only: the Buffer post (draft or published) + its stored video, downloaded and measured."""
    import hashlib
    import requests
    s = config.load()
    st = Store()
    row = next((r for r in st.all() if r['post_id'] and (not args.post or r['post_id'] == args.post)), None)
    if not row:
        print('no post in history')
        return 1
    c = bc.BufferClient(config.api_key(), log=publisher.log)
    rep = {'item': row['item_id'], 'postId': row['post_id'], 'history': {k: row[k] for k in row.keys()
           if k in ('tiktok_status', 'sha256', 'width', 'height', 'duration', 'youtube_video_id', 'asset_id', 'due_at')}}
    post = c.get_post(row['post_id']) or {}
    rep['post'] = post
    rep['captionMatches'] = (post.get('text') or '').strip() == (row['caption'] or '').strip()
    org, ch = publisher.discover(c, s, st)
    rep['channel'] = c.channel(ch)
    try:
        rep['dailyLimits'] = c.daily_limits(ch)
    except bc.BufferError as ex:
        rep['dailyLimits'] = {'error': ex.code}
    vids = [a for a in post.get('assets') or [] if a.get('type') == 'video' or a.get('video')]
    rep['videoAssets'] = len(vids)
    if vids and vids[0].get('source'):
        dst = config.ROOT / 'out' / 'buffer-verify.mp4'
        dst.parent.mkdir(exist_ok=True)
        with requests.get(vids[0]['source'], stream=True, timeout=120) as r:  # public CDN URL – no auth header
            r.raise_for_status()
            h = hashlib.sha256()
            with open(dst, 'wb') as f:
                for b in r.iter_content(1 << 20):
                    f.write(b)
                    h.update(b)
        rep['download'] = {'bytes': dst.stat().st_size, 'sha256': h.hexdigest(),
                           'identicalToUploaded': h.hexdigest() == row['sha256']}
        rep['ffprobe'] = _ffprobe_json(dst)
        rep['audio'] = _loudness(dst)
        streams = rep['ffprobe'].get('streams') or []
        v = next((x for x in streams if x.get('codec_type') == 'video'), {})
        a = next((x for x in streams if x.get('codec_type') == 'audio'), {})
        dur = float((rep['ffprobe'].get('format') or {}).get('duration') or 0)
        rep['checks'] = {
            'playableVideoStream': bool(v) and int(v.get('nb_frames') or 1) > 0,
            'vertical': int(v.get('height') or 0) > int(v.get('width') or 0),
            'audioStream': bool(a),
            'audioNotSilent': rep['audio'].get('integratedLUFS', -70) > -40,
            'durationMatches': abs(dur - (row['duration'] or 0)) < 0.5,
            'captionMatches': rep['captionMatches'],
        }
        rep['ok'] = all(rep['checks'].values())
    rep['requests'] = c.requests_made
    print(json.dumps({k: rep.get(k) for k in ('checks', 'ok', 'download')}, indent=1))
    print('report:', _write_report(args.name or 'verify', rep))
    return 0 if rep.get('ok') else 1


def cmd_publish_test(args):
    if not args.i_authorize_one_public_post:
        print('refusing: pass --i-authorize-one-public-post')
        return 1
    s = config.load()
    st = Store()
    c = bc.BufferClient(config.api_key(), log=publisher.log)
    try:
        res = publisher.publish_test(c, st, s, minutes=args.minutes)
    except bc.BufferError as ex:
        res = {'error': ex.code, 'message': str(ex)[:300]}
    res['requests'] = c.requests_made
    print(json.dumps(res, indent=1, ensure_ascii=False, default=str))
    print('report:', _write_report('publish-test', res))
    return 0 if (res.get('final') or {}).get('status') == 'sent' else 1


def cmd_post_now(args):
    if not args.i_authorize_one_public_post:
        print('refusing: pass --i-authorize-one-public-post')
        return 1
    item = json.loads(Path(args.item).read_text(encoding='utf-8'))
    try:
        res = publisher.post_now(Path(args.mp4), item, item_id=args.name)
    except bc.BufferError as ex:
        res = {'status': 'error', 'code': ex.code, 'message': str(ex)[:300]}
    res['item'] = args.name
    print(json.dumps(res, indent=1, ensure_ascii=False, default=str))
    print('report:', _write_report('post-now', res))
    return 0 if (res.get('final') or {}).get('status') == 'sent' else 1


def cmd_stoptest(args):
    """Proves TIKTOK_STOP=1 blocks every write with the REAL key: live mode, one eligible pending Short,
    isolated temp DB/pending folder. Counts HTTP requests (must be 0)."""
    import os
    import shutil as sh
    import subprocess
    import tempfile
    from unittest import mock
    tmp = Path(tempfile.mkdtemp())
    pend = tmp / 'pending'
    pend.mkdir()
    mp4 = tmp / 'stoptest.mp4'
    ff = sh.which('ffmpeg')
    subprocess.run([ff, '-v', 'error', '-y', '-f', 'lavfi', '-i', 'color=c=red:s=108x192:d=6', '-f', 'lavfi', '-i',
                    'sine=f=440:d=6', '-shortest', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-c:a', 'aac', str(mp4)], check=True)
    item = {'id': 'stoptest', 'youtube': {'title': 'STOP TEST – must never be posted'},
            'qa': {'hasAudio': True, 'blocked': []}, 'story': {'type': 'flagduel', 'format': 'short'}}
    calls = []
    real_post = __import__('requests').Session.post

    def spy(self, *a, **kw):
        calls.append(a[0] if a else kw.get('url'))
        return real_post(self, *a, **kw)

    out = {}
    with mock.patch.object(config, 'PENDING_DIR', pend), mock.patch.dict(os.environ, {'TIKTOK_MODE': 'live', 'TIKTOK_STOP': '1'}), \
            mock.patch('requests.Session.post', spy), mock.patch('requests.Session.patch', spy):
        publisher.stash(mp4, item, 'stoptest')
        st = Store(tmp / 'db.sqlite3')
        sett = config.load()
        rep = publisher.run(sett, store=st, pending_dir=pend)
        out['run'] = {k: rep.get(k) for k in ('mode', 'stopped', 'note', 'created', 'planned', 'errors')}
        for name, fn in (('make_draft', lambda: publisher.make_draft(mp4, item, store=st, settings=sett)),
                         ('publish_test', lambda: publisher.publish_test(None, st, sett, poll=False))):
            try:
                fn()
                out[name] = 'NOT BLOCKED'
            except bc.BufferError as ex:
                out[name] = ex.code
        out['historyStatus'] = [r['tiktok_status'] for r in st.all()]
        st.close()
    out['httpRequestsToBuffer'] = len(calls)
    out['ok'] = (out['run']['stopped'] and not out['run']['created'] and out['make_draft'] == 'STOPPED'
                 and out['publish_test'] == 'STOPPED' and not calls)
    sh.rmtree(tmp, ignore_errors=True)
    print(json.dumps(out, indent=1))
    print('report:', _write_report('stop-test', out))
    return 0 if out['ok'] else 1


def cmd_capacity(args):
    """Real Short production per day (queue/done uploads) vs. TikTok slots."""
    from collections import Counter
    done = Counter()
    planned = Counter()
    for p in (config.AP / 'queue' / 'done').glob('*.json'):
        try:
            it = json.loads(p.read_text(encoding='utf-8'))
        except Exception:
            continue
        if (it.get('story') or {}).get('format') == 'long':
            continue
        day = ((it.get('uploaded') or {}).get('at') or '')[:10]
        if day:
            done[day] += 1
    for p in (config.AP / 'queue').glob('????-??-??-*.json'):
        try:
            it = json.loads(p.read_text(encoding='utf-8'))
        except Exception:
            continue
        if (it.get('story') or {}).get('format') != 'long':
            planned[p.name[:10]] += 1
    s = config.load()
    last14 = sorted(done)[-14:]
    rep = {'shortsUploadedPerDay(last14)': {d: done[d] for d in last14},
           'avgLast7': round(sum(done[d] for d in last14[-7:]) / max(1, len(last14[-7:])), 2),
           'shortsQueuedPerDay(upcoming)': dict(sorted(planned.items())),
           'tiktokSlotsPerDay': len(s.slots), 'tiktokSlots': list(s.slots), 'maxQueued': s.max_queued}
    rep['match'] = rep['avgLast7'] >= rep['tiktokSlotsPerDay']
    print(json.dumps(rep, indent=1))
    print('report:', _write_report('capacity', rep))
    return 0


def cmd_run(args, force_dry=False):
    s = config.load()
    if force_dry:
        s.mode = 'dryrun'
    rep = publisher.run(s)
    p = _write_report('plan' if force_dry else 'last-run', rep)
    print(json.dumps({k: rep[k] for k in ('mode', 'ingested', 'queued', 'created', 'planned', 'errors') if k in rep},
                     indent=1, ensure_ascii=False))
    print('report:', p)
    return 1 if rep.get('errors') else 0


def cmd_draft(args):
    item = json.loads(Path(args.item).read_text(encoding='utf-8'))
    name = args.name or Path(args.item).stem
    mp4 = Path(args.mp4) if args.mp4 else config.ROOT / 'out' / f"{item.get('id') or name}.mp4"
    if not mp4.exists():
        print(f'MP4 not found: {mp4}')
        return 1
    try:
        res = publisher.make_draft(mp4, item, item_id=name)
    except bc.BufferError as ex:
        res = {'status': 'error', 'code': ex.code, 'message': str(ex)[:300]}
    res['item'] = name
    p = _write_report('draft-test', res)
    print(json.dumps(res, indent=1, ensure_ascii=False))
    print('report:', p)
    return 0 if res.get('status') == 'draft' else 1


def cmd_status(args):
    st = Store()
    rows = st.all()
    for r in rows:
        print(f"{r['item_id']:<40} YouTube: {r['youtube_status'] or '-':<9} {r['youtube_video_id'] or '':<12} "
              f"TikTok: {r['tiktok_status']:<10} {r['due_at'] or '':<25} {r['last_error'] or ''}")
    if not rows:
        print('no videos in the TikTok history yet')
    print(f"emergency stop: {'ON' if config.load().stopped else 'off'} | mode: {config.load().mode}")
    return 0


def cmd_stop(args):
    config.STOP_FILE.write_text(f'stopped {dt.datetime.now().isoformat(timespec="minutes")}\n', encoding='utf-8')
    publisher.log('NOT-AUS eingeschaltet')
    print('emergency stop ON – nothing will be sent to Buffer (already scheduled posts stay; see cancel-scheduled)')
    return 0


def cmd_resume(args):
    if config.STOP_FILE.exists():
        config.STOP_FILE.unlink()
    publisher.log('NOT-AUS ausgeschaltet')
    print('emergency stop off')
    return 0


def cmd_cancel(args):
    if not args.yes:
        print('refusing without --yes')
        return 1
    st = Store()
    c = bc.BufferClient(config.api_key(), log=publisher.log)
    n = 0
    for r in st.with_status('scheduled'):
        if not r['post_id']:
            continue
        try:
            c.delete_post(r['post_id'])
            st.update(r['id'], tiktok_status='uploaded', post_id=None, due_at=None, last_error='cancelled by emergency stop')
            st.event(r['id'], 'warn', 'scheduled post deleted (emergency)')
            n += 1
        except bc.BufferError as ex:
            print(f"{r['item_id']}: {ex.code} {str(ex)[:200]}")
    print(f'deleted {n} scheduled posts')
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog='python -m autopilot.tiktok', description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('check')
    sc = sub.add_parser('schema')
    sc.add_argument('--types', nargs='*')
    sub.add_parser('plan')
    sub.add_parser('run')
    d = sub.add_parser('draft')
    d.add_argument('--item', required=True, help='queue/done/<name>.json of an uploaded Short')
    d.add_argument('--mp4', help='rendered MP4 (default out/<id>.mp4)')
    d.add_argument('--name', help='history name (default: item file name)')
    sub.add_parser('status')
    v = sub.add_parser('verify')
    v.add_argument('--post')
    v.add_argument('--name')
    pt = sub.add_parser('publish-test')
    pt.add_argument('--i-authorize-one-public-post', action='store_true')
    pt.add_argument('--minutes', type=int, default=6)
    sub.add_parser('stoptest')
    pn = sub.add_parser('post-now')
    pn.add_argument('--item', required=True)
    pn.add_argument('--mp4', required=True)
    pn.add_argument('--name', required=True)
    pn.add_argument('--i-authorize-one-public-post', action='store_true')
    sub.add_parser('capacity')
    sub.add_parser('stop')
    sub.add_parser('resume')
    c = sub.add_parser('cancel-scheduled')
    c.add_argument('--yes', action='store_true')
    a = ap.parse_args(argv)
    fn = {'check': cmd_check, 'schema': cmd_schema, 'verify': cmd_verify, 'publish-test': cmd_publish_test,
          'stoptest': cmd_stoptest, 'post-now': cmd_post_now, 'capacity': cmd_capacity, 'plan': lambda x: cmd_run(x, True), 'run': cmd_run, 'draft': cmd_draft,
          'status': cmd_status, 'stop': cmd_stop, 'resume': cmd_resume, 'cancel-scheduled': cmd_cancel}[a.cmd]
    return fn(a)


if __name__ == '__main__':
    sys.exit(main())
