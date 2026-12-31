"""GitHub Actions, one run: makes ONE existing private upload public (thumbnail, metadata, status). --check changes nothing. Never uploads or deletes a film."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); import studio
from googleapiclient.http import MediaFileUpload
o = json.loads(Path('finalize.json').read_text(encoding='utf-8')); y = studio.yt(o['channel']); mine = studio.guard(o['channel'], y)['id']; V = o['video']
get = lambda: y.videos().list(part='snippet,status,contentDetails,processingDetails', id=V).execute()['items'][0]
v = get(); s = v['status']; assert v['snippet']['channelId'] == mine, 'video belongs to another channel'
up = y.channels().list(part='contentDetails', id=mine).execute()['items'][0]['contentDetails']['relatedPlaylists']['uploads']; dup = []; tok = None
while True:
    r = y.playlistItems().list(part='snippet,status', playlistId=up, maxResults=50, pageToken=tok).execute()
    dup += [(i['snippet']['resourceId']['videoId'], i['snippet']['title'], i['status']['privacyStatus']) for i in r['items'] if i['snippet']['resourceId']['videoId'] != V and any(w in i['snippet']['title'].lower() for w in ('airlock', 'trapped underwater', 'detected 7'))]
    tok = r.get('nextPageToken')
    if not tok: break
caps = [(c['snippet']['language'], c['snippet']['trackKind'], c['snippet']['status']) for c in y.captions().list(part='snippet', videoId=V).execute()['items']]
print('CHECK', json.dumps(dict(now=v['snippet']['title'], status=s, processing=v['processingDetails'].get('processingStatus'), details=v['contentDetails'], captions=caps, duplicates=dup)), flush=True)
assert s['privacyStatus'] == 'private' and s['uploadStatus'] == 'processed', 'unexpected state'
assert not dup, 'possible duplicate'; assert any(c[0].startswith('en') and c[1] != 'asr' for c in caps), 'english captions missing'
assert not v['contentDetails'].get('regionRestriction') and len(o['title']) <= 100 and Path('thumb.jpg').stat().st_size < 2_000_000
if '--check' in sys.argv: sys.exit()
y.thumbnails().set(videoId=V, media_body=MediaFileUpload('thumb.jpg', mimetype='image/jpeg')).execute(); print('thumbnail ok', flush=True)
y.videos().update(part='snippet', body={'id': V, 'snippet': {'title': o['title'], 'description': o['description'], 'tags': o['tags'], 'categoryId': o['categoryId'], 'defaultLanguage': 'en', 'defaultAudioLanguage': 'en'}}).execute(); print('metadata ok', flush=True)
n = {'privacyStatus': 'public', 'selfDeclaredMadeForKids': False, 'license': s.get('license', 'youtube'), 'embeddable': s.get('embeddable', True), 'publicStatsViewable': s.get('publicStatsViewable', True)}
if 'containsSyntheticMedia' in s: n['containsSyntheticMedia'] = s['containsSyntheticMedia']
y.videos().update(part='status', body={'id': V, 'status': n}).execute()
v = get(); print('RESULT=' + json.dumps(dict(title=v['snippet']['title'], description=v['snippet']['description'] == o['description'], tags=len(v['snippet'].get('tags', [])), status=v['status'], publishedAt=v['snippet']['publishedAt'], thumbs=list(v['snippet']['thumbnails']))), flush=True)
