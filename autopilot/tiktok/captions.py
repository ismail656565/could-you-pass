"""TikTok captions + hashtags, built from the queue item that produced the Short."""
import re

LIMIT_UTF16 = 2200  # Buffer character-limits guide: TikTok caption with video
MAX_TAGS = 6

FLAG_TYPES = ('flagduel', 'flagzoom', 'flagblitzshort', 'flashlight', 'flagblitz', 'flagladder')
BASE = ['#quiz', '#trivia']
FLAG = ['#flagquiz', '#flags', '#geography', '#guesstheflag']
NON_TIKTOK = {'#shorts', '#short', '#youtubeshorts', '#ytshorts', '#youtube'}


def utf16_len(s):
    return len(s.encode('utf-16-le')) // 2


def clean_title(title):
    t = re.sub(r'#[A-Za-z]\w*', '', title or '')          # strip #shorts etc.
    t = re.sub(r'\s{2,}', ' ', t).strip(' -–|')
    return t.strip()


def hashtags(item):
    st = item.get('story') or {}
    yt = item.get('youtube') or {}
    tags = []
    if st.get('type') in FLAG_TYPES or 'flag' in (yt.get('title') or '').lower():
        tags += FLAG
    for h in re.findall(r'#[A-Za-z]\w*', yt.get('description') or ''):
        h = h.lower()
        if h not in NON_TIKTOK:
            tags.append(h)
    tags += BASE + ['#fyp']
    out = []
    for h in tags:
        if h not in out and h not in NON_TIKTOK:
            out.append(h)
    # keep the most specific ones, always end with #quiz/#trivia/#fyp
    core = [h for h in out if h not in BASE + ['#fyp']][:MAX_TAGS - 3]
    return core + BASE + ['#fyp']


def build_film(item):
    """Shorts that are not a quiz (stories, comparisons): title, the opening sentences of the description, its own hashtags"""
    yt = item.get('youtube') or {}
    d = re.split(r'\n\s*(?:Sources?|Quellen?)\b', yt.get('description') or '')[0]
    text = ' '.join(l.strip() for l in d.splitlines() if l.strip() and not re.search(r'https?://|^#', l.strip()))
    lead = ''
    for sent in re.split(r'(?<=[.!?])\s+', text):
        if len(lead) + len(sent) > 180 or re.search(r'subscribe|youtube|\bpart \d', sent, re.I):
            break
        lead = (lead + ' ' + sent).strip()
    tags = []
    for h in re.findall(r'#[A-Za-z]\w*', f"{yt.get('title') or ''} {yt.get('description') or ''}"):
        if h.lower() not in tags and h.lower() not in NON_TIKTOK:
            tags.append(h.lower())
    tags = tags[:MAX_TAGS - 1] + ['#fyp']
    return '\n\n'.join(x for x in (clean_title(yt.get('title')), lead, 'Follow for more! 👇', ' '.join(dict.fromkeys(tags))) if x)


def build(item):
    if (item.get('story') or {}).get('type') == 'film':
        return build_film(item)
    title = clean_title((item.get('youtube') or {}).get('title') or (item.get('story') or {}).get('title') or 'Quiz')
    cta = 'Comment your score 👇 Follow for a new quiz every day!'
    text = f'{title}\n\n{cta}\n\n' + ' '.join(hashtags(item))
    while utf16_len(text) > LIMIT_UTF16 and len(title) > 20:
        title = title[:-10]
        text = f'{title}…\n\n{cta}\n\n' + ' '.join(hashtags(item))
    return text
