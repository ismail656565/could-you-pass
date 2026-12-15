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
    sub.add_parser('stop')
    sub.add_parser('resume')
    c = sub.add_parser('cancel-scheduled')
    c.add_argument('--yes', action='store_true')
    a = ap.parse_args(argv)
    fn = {'check': cmd_check, 'schema': cmd_schema, 'plan': lambda x: cmd_run(x, True), 'run': cmd_run, 'draft': cmd_draft,
          'status': cmd_status, 'stop': cmd_stop, 'resume': cmd_resume, 'cancel-scheduled': cmd_cancel}[a.cmd]
    return fn(a)


if __name__ == '__main__':
    sys.exit(main())
