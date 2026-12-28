"""Runs in GitHub Actions on a film-upload-* branch. Uploads a batch of finished films; every film is checked on its own and one failure never stops the others.
python autopilot/publish_batch.py batch.json <film dir> [--check]      Reuses studio.yt (exits if a token belongs to another channel). Never deletes or changes existing videos."""
import datetime as dt, hashlib, json, sys, unicodedata
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import studio
CACHE = {}


def norm(t):
    t = unicodedata.normalize('NFKD', t).lower().replace('#shorts', '')
    return ''.join(c for c in t if c.isalnum())


def open_channel(o):
    """client plus the normalised titles of EVERY upload of the channel (public, private, scheduled)"""
    if o['channel'] not in CACHE:
        y = studio.yt(o['channel']); me = studio.guard(o['channel'], y); pl = me['contentDetails']['relatedPlaylists']['uploads']; have, tok = {}, None
        while True:
            r = y.playlistItems().list(part='snippet', playlistId=pl, maxResults=50, pageToken=tok).execute()
            for it in r.get('items', []): have[norm(it['snippet']['title'])] = it['snippet']['resourceId']['videoId']
            tok = r.get('nextPageToken')
            if not tok: break
        CACHE[o['channel']] = (y, me, have)
    return CACHE[o['channel']]


def one(o, films, check):
    f = Path(films) / (o['episode'] + '.mp4')
    if hashlib.sha256(f.read_bytes()).hexdigest() != o['sha256']: raise SystemExit('film checksum differs from the approved file')
    y, me, have = open_channel(o)
    if me['snippet']['title'].strip().lower() != o['channelTitle'].lower(): raise SystemExit(f"wrong channel {me['snippet']['title']!r}")
    if norm(o['title']) in have: raise SystemExit('already uploaded as ' + have[norm(o['title'])])
    when = None if o.get('privat') is True else dt.datetime.fromisoformat(o['publishAt'])   # privat = stays private, no date
    if when and when < dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=20): raise SystemExit('publishAt is not in the future')
    if len(o['title']) > 100 or len(o['description'].encode()) > 5000 or '<' in o['title'] + o['description']: raise SystemExit('title or description not allowed')
    if check: return {'episode': o['episode'], 'check': 'ok', 'channel': me['snippet']['title'], 'compared': len(have)}
    from googleapiclient.http import MediaFileUpload
    body = {'snippet': {'title': o['title'], 'description': o['description'], 'tags': o.get('tags', []), 'categoryId': o['categoryId'], 'defaultLanguage': 'en', 'defaultAudioLanguage': 'en'},
            'status': {'privacyStatus': 'private', **({'publishAt': when.astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')} if when else {}), 'selfDeclaredMadeForKids': False}}
    req = y.videos().insert(part='snippet,status', body=body, media_body=MediaFileUpload(str(f), mimetype='video/mp4', chunksize=-1, resumable=True)); resp = None
    while resp is None: _, resp = req.next_chunk()
    print(f"VIDEO_ID {o['episode']} {resp['id']}", flush=True); have[norm(o['title'])] = resp['id']
    extra = {}                                           # long videos bring a thumbnail and captions; a failure here never repeats the upload
    for key, ext, call in (('thumbnail', '.jpg', lambda p: y.thumbnails().set(videoId=resp['id'], media_body=MediaFileUpload(p, mimetype='image/jpeg'))),
                           ('captions', '.srt', lambda p: y.captions().insert(part='snippet', body={'snippet': {'videoId': resp['id'], 'language': 'en', 'name': 'English', 'isDraft': False}}, media_body=MediaFileUpload(p, mimetype='application/octet-stream')))):
        p = f.with_suffix(ext)
        if p.exists():
            try: call(str(p)).execute(); extra[key] = 'ok'
            except Exception as e: extra[key] = 'failed: ' + str(e)[:160]
    v = y.videos().list(part='snippet,status', id=resp['id']).execute()['items'][0]
    return {'episode': o['episode'], 'video_id': resp['id'], 'channel': v['snippet']['channelTitle'], 'channel_id': v['snippet']['channelId'], 'title': v['snippet']['title'], 'privacy': v['status']['privacyStatus'], 'publishAt': v['status'].get('publishAt'), **extra}


def main(batch, films, check=False):
    bad = 0
    for o in json.loads(Path(batch).read_text(encoding='utf-8')):
        try: print('RESULT=' + json.dumps(one(o, films, check), ensure_ascii=False), flush=True)
        except (SystemExit, Exception) as e: bad += 1; print('FAILED=' + json.dumps({'episode': o['episode'], 'why': str(e)[:300]}, ensure_ascii=False), flush=True)
    return bad


if __name__ == '__main__': sys.exit(1 if main(sys.argv[1], sys.argv[2], '--check' in sys.argv) else 0)
