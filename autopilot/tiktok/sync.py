"""Channel sync: every public Short of COULD YOU PASS? also goes to TikTok, no matter which way it was uploaded to YouTube.

  python -m autopilot.tiktok.sync                      one pass (missing Shorts of the last 7 days → next free TikTok slots)
  python -m autopilot.tiktok.sync --plan               read only: what is missing and where its file is
  python -m autopilot.tiktok.sync --now <videoId>      post one missing Short now and wait (bounded) for the public TikTok id

Backfill (owner 30.12.2026): older public Shorts follow too, at most TIKTOK_BACKFILL_PER_DAY (default 2) a day, most viewed
first. Quiz Shorts are re-rendered from the repository; old music without proof of origin (sfx/music-tension.wav and any other track the guard flags) is replaced
by the licensed bed of the same format, and the guard's rights and statistics checks must pass. A Short that cannot follow
gets a 'skipped' row with the reason (report: backfillSkipped) and is not tried again.

The Quiz Autopilot hands over only what it renders itself. Films uploaded by other workflows or by hand never reached TikTok.
This pass starts from the YouTube channel instead. It keeps its own history (state/sync/), so it never writes into the
autopilot's files, and it reads the autopilot's history to know what is already on TikTok.
Files are looked for in: draft release "tiktok-inbox" (<videoId>.mp4) → draft releases of the film uploads → re-render of a queue item.
No Buffer request is made when nothing is missing, due or failed (free plan: 1,000 requests per 30 days)."""
import datetime as dt
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import requests

from . import buffer_client as bc
from . import captions, config, publisher, slots
from .store import Store

CHANNEL = 'COULD YOU PASS?'
DAYS, MAX_SEC, MAX_TRIES = 7, 180, 3
MIN_AGE = 45  # minutes: the Quiz Autopilot first saves its own hand-over
BACKFILL_PER_DAY = int(os.environ.get('TIKTOK_BACKFILL_PER_DAY') or 2)
BACKFILL_TRIES = 4        # candidates looked at per pass (renders cost time)
BACKFILL_RESERVE = 150    # Buffer requests left in 30 days that stay reserved for new Shorts
UNPROVEN_MUSIC = 'sfx/music-tension.wav'   # no proof of origin (STRATEGIE Ton 25.12.2026)
REPO = os.environ.get('GITHUB_REPOSITORY', 'ismail656565/could-you-pass')
SYNC_DB = config.STATE_DIR / 'sync' / 'tiktok_publish.sqlite3'
PENDING = Path(os.environ.get('RUNNER_TEMP') or tempfile.gettempdir()) / 'tiktok-sync'
ON_TIKTOK = ('pending', 'uploading', 'uploaded', 'uncertain', 'scheduled', 'sent')
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0 Safari/537.36'
log = publisher.log


def key(title):
    return ''.join(c for c in captions.clean_title(title).lower() if c.isalnum())


def seconds(iso):
    m = re.fullmatch(r'P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', iso or '')
    return sum(int(x or 0) * f for x, f in zip(m.groups(), (86400, 3600, 60, 1))) if m else 0


# ------------------------------------------------------------------ YouTube (read only)
def youtube():
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    c = Credentials(None, refresh_token=os.environ['GOOGLE_REFRESH_TOKEN'], token_uri='https://oauth2.googleapis.com/token',
                    client_id=os.environ['GOOGLE_CLIENT_ID'], client_secret=os.environ['GOOGLE_CLIENT_SECRET'])
    return build('youtube', 'v3', credentials=c, cache_discovery=False)


def channel_shorts(y, now, *, all_pages=False):
    """public vertical videos of at most 3 minutes, oldest first. all_pages=False: only the newest 50 (3 quota units).
    all_pages=True: the whole channel, split into (last 7 days, older); about 2 quota units per 50 videos."""
    ch = y.channels().list(mine=True, part='snippet,contentDetails').execute()['items'][0]
    if ch['snippet']['title'].strip() != CHANNEL:
        raise SystemExit(f"wrong channel: {ch['snippet']['title']}")
    pl = ch['contentDetails']['relatedPlaylists']['uploads']
    items, token = [], None
    while True:
        page = y.playlistItems().list(playlistId=pl, part='contentDetails', maxResults=50, pageToken=token).execute()
        ids = [i['contentDetails']['videoId'] for i in page['items']]
        if ids:
            items += y.videos().list(id=','.join(ids), part='snippet,status,contentDetails,fileDetails,statistics').execute()['items']
        token = page.get('nextPageToken')
        if not (all_pages and token):
            break
    return select(items, now), (select(items, now, days=None) if all_pages else [])


def recent_shorts(y, now):
    return channel_shorts(y, now)[0]


def select(items, now, days=DAYS):
    """days=DAYS: Shorts of the last 7 days. days=None: the older ones (backfill), with their view count"""
    out = []
    for v in items:
        at = slots.parse_iso(v['snippet']['publishedAt'])
        sec = seconds(v['contentDetails'].get('duration'))
        st = ((v.get('fileDetails') or {}).get('videoStreams') or [{}])[0]
        w, h = st.get('widthPixels') or 0, st.get('heightPixels') or 0
        if st.get('rotation') in ('clockwise', 'counterClockwise'):
            w, h = h, w
        fresh = at >= now - dt.timedelta(days=DAYS)
        if v['status']['privacyStatus'] != 'public' or fresh != (days is not None) or at > now - dt.timedelta(minutes=MIN_AGE) or not 0 < sec <= MAX_SEC or (w and h <= w):
            continue
        out.append({'id': v['id'], 'title': v['snippet']['title'], 'description': v['snippet'].get('description', ''), 'publishedAt': at.isoformat(),
                    'views': int((v.get('statistics') or {}).get('viewCount') or 0)})
    return sorted(out, key=lambda v: v['publishedAt'])


def missing(shorts, main, store):
    """not on TikTok or on the way there; whatever this pass already took over is handled by its own row"""
    rows = [r for r in main.all() if r['tiktok_status'] in ON_TIKTOK] + list(store.all())
    ids, titles = {r['youtube_video_id'] for r in rows}, {key(r['title']) for r in rows}
    return [v for v in shorts if v['id'] not in ids and key(v['title']) not in titles]


# ------------------------------------------------------------------ finding the file
def gh(*a):
    r = subprocess.run(['gh', *a], capture_output=True, text=True, timeout=300)
    return r.stdout if r.returncode == 0 else ''


def sources():
    """title key → (release tag, asset name, sha256) of every film that another workflow uploaded to this channel"""
    out = {}
    names = gh('api', f'repos/{REPO}/branches', '--paginate', '--jq', '.[].name').split()
    for b in names:
        kind = 'batch.json' if b.startswith('film-upload-') else 'order.json' if b.startswith('publish-') else None
        if not kind:
            continue
        try:
            d = json.loads(gh('api', f'repos/{REPO}/contents/{kind}?ref={b}', '-H', 'Accept: application/vnd.github.raw'))
        except ValueError:
            continue
        for q in d if isinstance(d, list) else [d]:
            if q.get('channel') == 'couldyoupass':
                out[key(q['title'])] = (('films-' + b[12:], q['episode'] + '.mp4') if kind == 'batch.json' else ('film-' + b[8:], 'film.mp4')) + (q.get('sha256'),)
    return out


def download(tag, asset, dst):
    PENDING.mkdir(parents=True, exist_ok=True)
    rows = gh('api', f'repos/{REPO}/releases', '--paginate', '--jq', f'.[]|select(.tag_name=="{tag}")|.assets[]|select(.name=="{asset}" and .state=="uploaded")|.id').split()
    if not rows:
        return False
    with open(dst, 'wb') as f:
        r = subprocess.run(['gh', 'api', f'repos/{REPO}/releases/assets/{rows[0]}', '-H', 'Accept: application/octet-stream'], stdout=f, stderr=subprocess.DEVNULL, timeout=600)
    if r.returncode or not Path(dst).stat().st_size:
        Path(dst).unlink(missing_ok=True)
        return False
    return True


def queue_item(vid):
    for p in (config.AP / 'queue' / 'done').glob('*.json'):
        try:
            q = json.loads(p.read_text(encoding='utf-8'))
        except ValueError:
            continue
        if (q.get('uploaded') or {}).get('videoId') == vid:
            return p.stem, q
    return None, None


BEDS = {'flagduel': 'longv3/bed.wav', 'flagblitzshort': 'longv3/bed.wav', 'flagblitz': 'longv3/bed.wav', 'flagzoom': 'longv3/bed2.wav',
        'flashlight': 'longv3/bed4.wav'}


def licensed_bed(story):
    if story.get('type') == 'flagzoom' and story.get('mode') == 'shape':
        return 'longv3/bed3.wav'
    return BEDS.get(story.get('type'), 'longv3/bed.wav')


def guard_problems(item):
    """the guard's blocking rights and statistics checks (duplicates do not apply: the Short is already public)"""
    sys.path.insert(0, str(config.AP / 'monetization'))
    import guard  # noqa: E402
    return [f'rights: {x}' for x in guard.rights_problems(item)] + [f'statistics: {x}' for x in guard.claim_problems(item)]


def prepare_backfill(name, q):
    """old Short → (item ready to re-render, None) or (None, reason). Replaces music without proof of origin in the
    committed story (only in this checkout; the workflow never commits stories/) and runs the guard's blocking checks."""
    from .store import norm_item
    story_p = config.ROOT / 'stories' / f'{norm_item(name)}.json'
    try:
        story = json.loads(story_p.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return None, 'story file missing'
    q = json.loads(json.dumps(q))
    music = story.get('music') or (q.get('story') or {}).get('music')
    if music and (music == UNPROVEN_MUSIC or any(music in x for x in guard_problems({'youtube': {'title': 'x'}, 'story': {'music': music}}))):
        for st in (story, q.setdefault('story', {})):   # any music without proof of origin → licensed bed of the format
            st['music'] = licensed_bed(story)
    story_p.write_text(json.dumps(story, ensure_ascii=False, indent=1), encoding='utf-8')
    why = guard_problems(q)
    return (None, 'guard: ' + '; '.join(why)) if why else (q, None)


def fetch(v, src, plan=False, backfill=False):
    """→ (where, item) and the file at PENDING/yt-<id>.mp4, or (None, reason)"""
    dst = PENDING / f"yt-{v['id']}.mp4"
    item = {'id': 'yt-' + v['id'], 'youtube': {'title': v['title'], 'description': v['description']}, 'story': {'type': 'film', 'format': 'short', 'title': v['title']},
            'uploaded': {'videoId': v['id']}}
    tag = src.get(key(v['title']))
    if download('tiktok-inbox', v['id'] + '.mp4', dst):
        where = 'tiktok-inbox'
    elif tag and download(tag[0], tag[1], dst):
        if tag[2] and publisher.sha256_file(dst) != tag[2]:
            dst.unlink()
            return None, 'checksum of the stored film differs'
        where = tag[0]
    else:
        name, q = queue_item(v['id'])
        if not q:
            return None, f"no file: put it into the draft release tiktok-inbox as {v['id']}.mp4"
        if plan:
            return 're-render', q
        if backfill:
            q, why = prepare_backfill(name, q)
            if why:
                return None, why
        try:
            mp4, rq = publisher.render_from_repo(name)
        except bc.BufferError as ex:
            return None, f'{ex.code}: {ex}'
        PENDING.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(Path(mp4).read_bytes())
        q = dict(q, qa=rq.get('qa')) if backfill else rq
        return 're-render', dict(q, uploaded={'videoId': v['id']})
    info = publisher.probe(dst)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(dst), '-t', '5', '-map', '0:a:0', '-f', 'null', '-'], capture_output=True)
    item['qa'] = {'hasAudio': r.returncode == 0, 'source': 'already public on YouTube', 'width': info.get('width'), 'height': info.get('height')}
    return where, item


def put(v, item, store):
    sha = publisher.sha256_file(PENDING / f"yt-{v['id']}.mp4")
    for r in store.with_status('pending', 'uploading', 'uploaded'):
        if r['youtube_video_id'] == v['id'] and r['sha256'] != sha:   # rendered again: same row, never a second post
            store.update(r['id'], sha256=sha, recovered_from_sha=r['sha256'])
    meta = {'name': 'yt-' + v['id'], 'date': v['publishedAt'][:10], 'item': {k: item.get(k) for k in ('id', 'publishAt', 'youtube', 'qa')}, 'youtube': {'videoId': v['id']},
            'story': {k: (item.get('story') or {}).get(k) for k in ('type', 'format', 'title')}, 'stashedAt': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')}
    (PENDING / f"yt-{v['id']}.json").write_text(json.dumps(meta, ensure_ascii=False), encoding='utf-8')


# ------------------------------------------------------------------ result
def is_public(tid):
    """True only if TikTok's own video page delivers this video to a visitor without an account. None = page gave no answer.
    (oEmbed is no proof: it also answers for ids that do not exist.)"""
    try:
        t = requests.get(f'https://www.tiktok.com/@couldyoupass.quiz/video/{tid}', timeout=25, headers={'User-Agent': UA}).text
    except requests.RequestException:
        return None
    if f'"itemStruct":{{"id":"{tid}"' in t:
        return '"privateItem":true' not in t
    return False if '"statusCode":10204' in t else None


def verify(client, store):
    """sent posts → TikTok id and public visibility"""
    for r in store.with_status('sent'):
        if not r['tiktok_url']:
            p = client.get_post(r['post_id']) or {}
            if p.get('externalLink'):
                store.update(r['id'], tiktok_url=p['externalLink'], sent_at=p.get('sentAt'))
    out = []
    for r in store.with_status('sent'):
        t = publisher.tiktok_video_id(r['tiktok_url'])
        out.append({'youtube': r['youtube_video_id'], 'title': r['title'], 'tiktokVideoId': t, 'url': r['tiktok_url'], 'public': is_public(t) if t else None})
    return out[-15:]


def retry_failed(store):
    """Buffer reported an error or a try failed: up to 3 tries per Short, then it stays visible as failed"""
    n = []
    for r in store.with_status('error', 'failed'):
        if r['attempts'] < MAX_TRIES:
            store.update(r['id'], tiktok_status='uploaded' if r['asset_id'] else 'pending', post_id=None, due_at=None)
            store.event(r['id'], 'info', f"new try after {r['tiktok_status']}: {r['last_error'] or ''}")
            n.append(r['item_id'])
    return n


def backfill_key(now):
    return 'backfill:' + now.astimezone(publisher._berlin()).date().isoformat()


def backfill(older, *, main, store, src, rep, now, plan, rate_left):
    """at most BACKFILL_PER_DAY older Shorts a day, most viewed first; failures are recorded once and not tried again"""
    rep['backfill'], rep['backfillSkipped'] = [], []
    if rate_left is not None and rate_left < BACKFILL_RESERVE:
        rep['backfillNote'] = f'paused: only {rate_left} Buffer requests left in 30 days (reserve {BACKFILL_RESERVE} for new Shorts)'
        return
    gone = sorted(missing(older, main, store), key=lambda v: -v.get('views', 0))
    rep['backfillLeft'] = len(gone)
    left = BACKFILL_PER_DAY - int(store.get_meta(backfill_key(now), 0) or 0)
    for v in gone[:BACKFILL_TRIES]:
        if left <= 0:
            break
        where, item = fetch(v, src, plan, backfill=True)
        if where:
            left -= 1
            rep['backfill'].append({'youtube': v['id'], 'title': v['title'], 'views': v.get('views', 0), 'file': where})
            rep['missing'].append({'youtube': v['id'], 'title': v['title'], 'file': where, 'backfill': True})
            if not plan:
                put(v, item, store)
                store.set_meta(backfill_key(now), str(BACKFILL_PER_DAY - left))
        else:
            rep['backfillSkipped'].append(f"{v['id']} ({v['title'][:60]}): {item}")
            if not plan:
                store.add(sha256='skip:' + v['id'], item_id='yt-' + v['id'], status='skipped', youtube_video_id=v['id'], title=v['title'],
                          item_date=v['publishedAt'][:10], last_error=str(item)[:300])


def one_pass(shorts, *, main, store, client=None, now=None, plan=False, only=None, settings=None, older=(), rate_left=None):
    now = now or dt.datetime.now(dt.timezone.utc)
    settings = settings or config.load()
    rep = {'at': now.isoformat(timespec='seconds'), 'checked': len(shorts), 'missing': [], 'problems': []}
    if settings.stopped or settings.mode != 'live':
        rep['note'] = 'TikTok is stopped or not live'
        return rep
    if not plan:
        rep['retried'] = retry_failed(store)
    gone = missing(shorts, main, store)
    open_ = {r['youtube_video_id'] for r in store.with_status('pending', 'uploading', 'uploaded')}
    todo = gone + [v for v in shorts if v['id'] in open_]
    src = sources() if todo or (older and not only) else {}
    for v in todo:
        if only and v['id'] != only:
            continue
        where, item = fetch(v, src, plan)
        rep['missing'].append({'youtube': v['id'], 'title': v['title'], 'file': where})
        if not where:
            rep['problems'].append(f"{v['id']}: {item}")
        elif not plan:
            put(v, item, store)
    if older and not only:
        backfill(older, main=main, store=store, src=src, rep=rep, now=now, plan=plan, rate_left=rate_left)
    if plan:
        return rep
    due = [r for r in store.with_status('scheduled', 'uncertain') if not r['due_at'] or slots.parse_iso(r['due_at']) < now - dt.timedelta(minutes=30)]
    unseen = [r for r in store.with_status('sent') if not r['tiktok_url']]
    if not (rep['missing'] or due or unseen):
        return rep
    client = client or bc.BufferClient(config.api_key(), rate_floor=settings.rate_floor, log=log)
    if only:
        f = PENDING / f'yt-{only}.mp4'
        m = f.with_suffix('.json')
        if not f.exists():
            rep['problems'].append('nothing to post: already on TikTok or no file')
            return rep
        meta = json.loads(m.read_text(encoding='utf-8'))
        m.unlink()  # post_now registers the row itself
        try:
            rep['posted'] = publisher.post_now(f, dict(meta['item'], story=meta['story'], uploaded=meta['youtube']), client=client, store=store, settings=settings, item_id='yt-' + only, minutes=3)
        except bc.BufferError as ex:
            rep['problems'].append(f'{ex.code}: {ex}')
    else:
        r = publisher.run(settings, client=client, store=store, now=now, pending_dir=PENDING)
        rep.update(scheduled=r['created'], rate=r.get('rate'))
        rep['problems'] += [f"{e.get('item', '')} {e.get('code')}: {e.get('message')}" for e in r['errors']]
    rep['live'] = verify(client, store)
    rep['problems'] += [f"{r['item_id']}: gave up after {r['attempts']} tries ({r['last_error']})" for r in store.with_status('failed', 'error') if r['attempts'] >= MAX_TRIES]
    rep['problems'] += [f"{x['tiktokVideoId']}: not publicly visible" for x in rep['live'] if x['public'] is False]
    return rep


def main():
    a = sys.argv[1:]
    only = a[a.index('--now') + 1] if '--now' in a else None
    if only and not re.fullmatch(r'[\w-]{11}', only):
        raise SystemExit('--now needs a YouTube video id')
    now = dt.datetime.now(dt.timezone.utc)
    out = config.REPORTS_DIR / 'sync.json'
    try:
        rate_left = json.loads(out.read_text(encoding='utf-8'))['rate']['30d']['remaining']
    except (OSError, ValueError, KeyError, TypeError):
        rate_left = None
    recent, older = channel_shorts(youtube(), now, all_pages=BACKFILL_PER_DAY > 0 and not only)
    rep = one_pass(recent, main=Store(), store=Store(SYNC_DB), now=now, plan='--plan' in a, only=only, older=older, rate_left=rate_left)
    txt = json.dumps(rep, indent=1, ensure_ascii=False, default=str)
    k = config.api_key()
    txt = txt.replace(k, '***') if k else txt
    print(txt)
    if '--plan' in a:
        if os.environ.get('GITHUB_OUTPUT'):
            with open(os.environ['GITHUB_OUTPUT'], 'a') as f:
                f.write('render=' + str(any(m['file'] == 're-render' for m in rep['missing'])).lower() + '\n')
        return 0
    try:
        before = json.loads(out.read_text(encoding='utf-8')).get('problems', [])
    except (OSError, ValueError):
        before = []
    if rep['missing'] or rep.get('live') or rep.get('retried') or rep.get('backfillSkipped') or rep['problems'] != before or not out.exists():
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(txt + '\n', encoding='utf-8')
    return 1 if set(rep['problems']) - set(before) else 0   # a red run (and GitHub's mail) once per new problem


if __name__ == '__main__':
    sys.exit(main())
