"""Uploads ONE finished film to ONE channel. Reuses studio.yt (wrong-channel guard). Never deletes or changes other videos.
python autopilot/publish_film.py order.json film.mp4 [--check]   --check: all checks, no upload"""
import hashlib, json, os, sys, unicodedata
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import studio


def norm(t):
    t = unicodedata.normalize('NFKD', t).lower().replace('#shorts', '')
    return ''.join(c for c in t if c.isalnum())


def existing(y, title):
    """Compare with EVERY upload of the channel (public, private, scheduled), not only today's."""
    ch = y.channels().list(part='contentDetails', mine=True).execute()['items'][0]
    pl, tok, n = ch['contentDetails']['relatedPlaylists']['uploads'], None, 0
    while True:
        r = y.playlistItems().list(part='snippet', playlistId=pl, maxResults=50, pageToken=tok).execute()
        for it in r.get('items', []):
            n += 1
            if norm(it['snippet']['title']) == norm(title):
                return it['snippet']['resourceId']['videoId'], n
        tok = r.get('nextPageToken')
        if not tok:
            return None, n


def main(order, film, check=False):
    o = json.loads(Path(order).read_text(encoding='utf-8'))
    if hashlib.sha256(Path(film).read_bytes()).hexdigest() != o['sha256']:
        raise SystemExit('STOP: film checksum differs from the approved file')
    y = studio.yt(o['channel'])                       # exits if the token belongs to another channel
    me = studio.guard(o['channel'], y)
    if me['snippet']['title'].strip() != o['channelTitle']:
        raise SystemExit(f"STOP: channel is {me['snippet']['title']!r}")
    dup, n = existing(y, o['title'])
    print(f"channel ok: {me['snippet']['title']} ({me['id']}), {n} uploads compared")
    if dup:
        raise SystemExit(f'STOP: already uploaded as {dup}')
    if check:
        print('CHECK OK, nothing uploaded'); return None
    from googleapiclient.http import MediaFileUpload
    body = {'snippet': {'title': o['title'], 'description': o['description'], 'categoryId': o['categoryId'],
                        'defaultLanguage': 'en', 'defaultAudioLanguage': 'en'},
            'status': {'privacyStatus': o['privacy'], 'selfDeclaredMadeForKids': False}}
    req = y.videos().insert(part='snippet,status', body=body,
                            media_body=MediaFileUpload(str(film), mimetype='video/mp4', chunksize=-1, resumable=True))
    resp = None
    while resp is None:
        _, resp = req.next_chunk()
    vid = resp['id']
    print('VIDEO_ID=' + vid, flush=True)
    v = y.videos().list(part='snippet,status', id=vid).execute()['items'][0]
    out = {'video_id': vid, 'channel_id': v['snippet']['channelId'], 'channel': v['snippet']['channelTitle'], 'title': v['snippet']['title'],
           'categoryId': v['snippet']['categoryId'], 'published': v['snippet']['publishedAt'], 'privacy': v['status']['privacyStatus']}
    print('RESULT=' + json.dumps(out, ensure_ascii=False))
    return out


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], '--check' in sys.argv)
