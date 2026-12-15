"""Persistent SQLite publishing history for TikTok (via Buffer).

One row per video file (identified by its SHA-256). YouTube and TikTok status are stored separately,
so a failure on one platform never changes the other. No secrets are stored here.
"""
import datetime as dt
import json
import sqlite3
from pathlib import Path

from . import config

DB_PATH = config.STATE_DIR / 'tiktok_publish.sqlite3'

# TikTok status flow:
#   pending → uploading → uploaded → (scheduled | draft) → sent | error
#   uncertain  = createPost outcome unknown → must be reconciled before any retry
#   skipped    = not eligible (not vertical / QA failed / duplicate / too long)
#   failed     = gave up after max attempts (needs a human)
ACTIVE = ('pending', 'uploading', 'uploaded', 'uncertain')
DONE = ('scheduled', 'draft', 'sent')
SCHEMA = """
CREATE TABLE IF NOT EXISTS videos (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  sha256 TEXT NOT NULL UNIQUE,
  item_id TEXT NOT NULL,
  item_date TEXT,
  publish_at TEXT,
  mp4_name TEXT,
  title TEXT,
  width INTEGER, height INTEGER, duration REAL,
  qa_json TEXT,
  youtube_video_id TEXT,
  youtube_status TEXT,
  tiktok_status TEXT NOT NULL DEFAULT 'pending',
  caption TEXT,
  organization_id TEXT,
  channel_id TEXT,
  asset_id TEXT,
  post_id TEXT,
  due_at TEXT,
  attempts INTEGER NOT NULL DEFAULT 0,
  last_error TEXT,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS videos_status ON videos(tiktok_status);
CREATE INDEX IF NOT EXISTS videos_item ON videos(item_id);
CREATE TABLE IF NOT EXISTS events (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  video_id INTEGER,
  at TEXT NOT NULL,
  level TEXT NOT NULL,
  message TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS meta (k TEXT PRIMARY KEY, v TEXT);
"""
# columns added after the first version (migrated in place, old databases keep working)
EXTRA_COLUMNS = {'tiktok_url': 'TEXT', 'scheduling_type': 'TEXT', 'sent_at': 'TEXT', 'recovered_from_sha': 'TEXT'}
MIRROR = config.STATE_DIR / 'tiktok_history.json'


def norm_item(item_id):
    """'2026-12-15-flag-duel-21' and 'flag-duel-21' are the same queue item."""
    s = str(item_id or '')
    return s[11:] if len(s) > 11 and s[:4].isdigit() and s[4] == '-' and s[7] == '-' and s[10] == '-' else s


def now_iso():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')


class Store:
    def __init__(self, path=DB_PATH):
        self.path = Path(path)
        if str(path) != ':memory:':
            self.path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(str(path))
        self.db.row_factory = sqlite3.Row
        self.db.executescript(SCHEMA)
        have = {r['name'] for r in self.db.execute('PRAGMA table_info(videos)')}
        for col, typ in EXTRA_COLUMNS.items():
            if col not in have:
                self.db.execute(f'ALTER TABLE videos ADD COLUMN {col} {typ}')
        self.db.commit()
        self.mirror = None if str(path) == ':memory:' else Path(path).with_name(MIRROR.name)
        if self.mirror and not self.all() and self.mirror.exists():
            self.import_json(self.mirror)  # database lost (e.g. merge accident) → rebuild from the text mirror

    def close(self):
        self.db.close()

    # ---------------------------------------------------------------- videos
    def by_sha(self, sha):
        return self.db.execute('SELECT * FROM videos WHERE sha256=?', (sha,)).fetchone()

    def get(self, vid):
        return self.db.execute('SELECT * FROM videos WHERE id=?', (vid,)).fetchone()

    def item_published(self, item_id):
        """True if this queue item already reached Buffer (other file hash, e.g. a re-render)."""
        q = 'SELECT item_id FROM videos WHERE tiktok_status IN (%s)' % ','.join('?' * len(DONE + ('uncertain',)))
        want = norm_item(item_id)
        return any(norm_item(r['item_id']) == want for r in self.db.execute(q, (*DONE, 'uncertain')))

    def add(self, *, sha256, item_id, status='pending', **fields):
        t = now_iso()
        cols = dict(fields, sha256=sha256, item_id=item_id, tiktok_status=status, created_at=t, updated_at=t)
        if isinstance(cols.get('qa_json'), (dict, list)):
            cols['qa_json'] = json.dumps(cols['qa_json'], ensure_ascii=False)
        keys = ','.join(cols)
        cur = self.db.execute(f'INSERT INTO videos ({keys}) VALUES ({",".join("?" * len(cols))})', tuple(cols.values()))
        self.db.commit()
        self.export_json()
        return cur.lastrowid

    def update(self, vid, **fields):
        fields['updated_at'] = now_iso()
        sets = ','.join(f'{k}=?' for k in fields)
        self.db.execute(f'UPDATE videos SET {sets} WHERE id=?', (*fields.values(), vid))
        self.db.commit()
        self.export_json()

    # ---------------------------------------------------------------- text mirror (git-friendly backup)
    def export_json(self):
        if not self.mirror:
            return
        data = {'videos': [dict(r) for r in self.all()],
                'meta': {r['k']: r['v'] for r in self.db.execute('SELECT k, v FROM meta')}}
        self.mirror.write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding='utf-8')

    def import_json(self, path):
        data = json.loads(Path(path).read_text(encoding='utf-8'))
        cols = {r['name'] for r in self.db.execute('PRAGMA table_info(videos)')}
        for v in data.get('videos', []):
            v = {k: x for k, x in v.items() if k in cols}
            self.db.execute(f'INSERT OR IGNORE INTO videos ({",".join(v)}) VALUES ({",".join("?" * len(v))})', tuple(v.values()))
        for k, v in (data.get('meta') or {}).items():
            self.db.execute('INSERT OR IGNORE INTO meta (k, v) VALUES (?, ?)', (k, v))
        self.db.commit()

    def with_status(self, *statuses):
        q = 'SELECT * FROM videos WHERE tiktok_status IN (%s) ORDER BY item_date, publish_at, id' % ','.join('?' * len(statuses))
        return self.db.execute(q, statuses).fetchall()

    def all(self):
        return self.db.execute('SELECT * FROM videos ORDER BY id').fetchall()

    # ---------------------------------------------------------------- events / meta
    def event(self, vid, level, message):
        self.db.execute('INSERT INTO events (video_id, at, level, message) VALUES (?,?,?,?)', (vid, now_iso(), level, message[:1000]))
        self.db.commit()

    def events(self, vid=None, limit=50):
        if vid is None:
            return self.db.execute('SELECT * FROM events ORDER BY id DESC LIMIT ?', (limit,)).fetchall()
        return self.db.execute('SELECT * FROM events WHERE video_id=? ORDER BY id DESC LIMIT ?', (vid, limit)).fetchall()

    def set_meta(self, k, v):
        self.db.execute('INSERT INTO meta (k, v) VALUES (?, ?) ON CONFLICT(k) DO UPDATE SET v=excluded.v', (k, str(v)))
        self.db.commit()
        self.export_json()

    def get_meta(self, k, default=None):
        r = self.db.execute('SELECT v FROM meta WHERE k=?', (k,)).fetchone()
        return r['v'] if r else default
