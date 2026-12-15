"""Configuration for the TikTok cross-posting module (Buffer API).

The API key is read in this order and is NEVER written to logs, reports or the database:
  1. environment variable BUFFER_API_KEY (GitHub Actions secret or your shell)
  2. autopilot/.env  (local file, already in .gitignore) – line `BUFFER_API_KEY=...`

Every other setting has a safe default and can be overridden with an environment variable.
"""
import os
from dataclasses import dataclass, field
from pathlib import Path

HERE = Path(__file__).resolve().parent
AP = HERE.parent
ROOT = AP.parent

STATE_DIR = HERE / 'state'            # committed: SQLite history (no secrets inside)
PENDING_DIR = HERE / 'pending'        # gitignored: MP4s waiting for a free slot
REPORTS_DIR = HERE / 'reports'        # committed: redacted run reports
MODE_FILE = HERE / 'mode.txt'         # committed default mode (repo variable TIKTOK_MODE overrides it)
STOP_FILE = HERE / 'STOP'             # emergency stop: if this file exists, nothing is sent to Buffer
LOG_FILE = AP / 'log.txt'             # shared pipeline log
DOTENV = AP / '.env'

API_URL = 'https://api.buffer.com'
UPLOAD_URL = 'https://uploads.buffer.com/uploads'

DEFAULT_SLOTS = ('12:00', '17:00', '21:00')
TZ = 'Europe/Berlin'


def _dotenv_value(name, path=DOTENV):
    try:
        for line in Path(path).read_text(encoding='utf-8').splitlines():
            line = line.strip()
            if not line or line.startswith('#') or '=' not in line:
                continue
            k, v = line.split('=', 1)
            if k.strip() == name:
                return v.strip().strip('"').strip("'")
    except OSError:
        return None
    return None


def api_key():
    """Returns the key or None. Never log the return value."""
    v = os.environ.get('BUFFER_API_KEY') or _dotenv_value('BUFFER_API_KEY')
    return v or None


def _bool(name, default=False):
    v = os.environ.get(name)
    if v is None:
        return default
    return v.strip().lower() in ('1', 'true', 'yes', 'on')


@dataclass
class Settings:
    # off | dryrun | draft | live   (default dryrun: never creates anything on Buffer)
    mode: str = 'dryrun'
    slots: tuple = DEFAULT_SLOTS
    tz: str = TZ
    max_queued: int = 10
    min_lead_minutes: int = 20          # never schedule closer than this to "now"
    max_duration_sec: float = 180.0     # TikTok via Buffer; our Shorts are ≤ 60 s
    organization_id: str = ''           # optional pin; otherwise discovered
    channel_id: str = ''                # optional pin; otherwise the single TikTok channel
    thumbnail_offset_ms: int = 0        # 0 = let TikTok/Buffer choose
    rate_floor: int = 10                # stop before the 15-min quota falls below this
    max_age_days: float = 2.0           # only fresh Shorts: never backfill older videos
    extra: dict = field(default_factory=dict)

    @property
    def stopped(self):
        return STOP_FILE.exists() or _bool('TIKTOK_STOP')

    @property
    def writes_allowed(self):
        return self.mode in ('draft', 'live') and not self.stopped


def mode_from_file():
    try:
        return MODE_FILE.read_text(encoding='utf-8').strip().lower() or None
    except OSError:
        return None


def load():
    mode = (os.environ.get('TIKTOK_MODE') or mode_from_file() or 'dryrun').strip().lower()
    if mode not in ('off', 'dryrun', 'draft', 'live'):
        mode = 'dryrun'
    slots = tuple(s.strip() for s in (os.environ.get('TIKTOK_SLOTS') or ','.join(DEFAULT_SLOTS)).split(',') if s.strip())
    return Settings(
        mode=mode,
        slots=slots,
        max_queued=int(os.environ.get('TIKTOK_MAX_QUEUED') or 10),
        organization_id=os.environ.get('BUFFER_ORGANIZATION_ID', ''),
        channel_id=os.environ.get('BUFFER_TIKTOK_CHANNEL_ID', ''),
        thumbnail_offset_ms=int(os.environ.get('TIKTOK_THUMBNAIL_OFFSET_MS') or 0),
        max_age_days=float(os.environ.get('TIKTOK_MAX_AGE_DAYS') or 2),
    )
