"""GitHub Actions, one run: finalises ONE existing private upload (metadata, thumbnail, playlist, public, comment). --check changes nothing. Never uploads or deletes a film."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); import studio
from googleapiclient.http import MediaFileUpload
o = json.loads(Path('finalize.json').read_text(encoding='utf-8')); y = studio.yt(o['channel']); mine = studio.guard(o['channel'], y)['id']; V = o['video']
get = lambda: y.videos().list(part='snippet,status,contentDetails,processingDetails', id=V).execute()['items'][0]
v = get(); assert v['snippet']['channelId'] == mine, 'video belongs to another channel'; pl = y.playlists().list(part='snippet', id=o['playlist']).execute()['items'][0]; assert pl['snippet']['channelId'] == mine
assert len(o['title']) <= 100 and len(o['description'].encode()) < 5000 and '<' not in o['title'] + o['description'] and sum(len(t) + (2 if ' ' in t else 0) + 1 for t in o['tags']) < 500 and Path('thumb.png').stat().st_size < 2_000_000
print('CHECK', json.dumps(dict(now=v['snippet']['title'], privacy=v['status']['privacyStatus'], processing=v['processingDetails'].get('processingStatus'), caption=v['contentDetails']['caption'], playlist=pl['snippet']['title'])), flush=True)
if '--check' in sys.argv: sys.exit()
y.thumbnails().set(videoId=V, media_body=MediaFileUpload('thumb.png', mimetype='image/png')).execute(); print('thumbnail ok', flush=True)
y.videos().update(part='snippet', body={'id': V, 'snippet': {'title': o['title'], 'description': o['description'], 'tags': o['tags'], 'categoryId': o['categoryId'], 'defaultLanguage': 'en', 'defaultAudioLanguage': 'en'}}).execute(); print('metadata ok', flush=True)
if not y.playlistItems().list(part='id', playlistId=o['playlist'], videoId=V).execute().get('items'): y.playlistItems().insert(part='snippet', body={'snippet': {'playlistId': o['playlist'], 'resourceId': {'kind': 'youtube#video', 'videoId': V}}}).execute()
print('playlist ok', flush=True); s = get()['status']
y.videos().update(part='status', body={'id': V, 'status': {'privacyStatus': 'public', 'selfDeclaredMadeForKids': False, 'license': s.get('license', 'youtube'), 'embeddable': s.get('embeddable', True), 'publicStatsViewable': s.get('publicStatsViewable', True)}}).execute()
v = get(); print('RESULT=' + json.dumps(dict(title=v['snippet']['title'], privacy=v['status']['privacyStatus'], caption=v['contentDetails']['caption'], tags=len(v['snippet'].get('tags', [])))), flush=True)
c = y.commentThreads().insert(part='snippet', body={'snippet': {'videoId': V, 'topLevelComment': {'snippet': {'textOriginal': o['comment']}}}}).execute(); print('comment', c['id'])
