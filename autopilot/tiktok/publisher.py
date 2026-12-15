"""TikTok cross-posting via Buffer: intake → eligibility → upload → schedule → reconcile.

Entry points
  stash(mp4, item, name)  called by autopilot.py right after a Short passed QA (never raises)
  run(settings)           one publishing pass (CLI `run`, GitHub workflow step)
  make_draft(...)         upload one video as a Buffer draft (approval test, never publishes)
"""
import datetime as dt
import hashlib
import json
import shutil
import subprocess
from pathlib import Path

from . import buffer_client as bc
from . import captions, config, slots
from .store import Store

CHUNK = 1024 * 1024


# ------------------------------------------------------------------ logging (redacted)
def log(*a):
    line = f"[{dt.datetime.now():%Y-%m-%d %H:%M:%S}] TikTok: " + ' '.join(str(x) for x in a)
    key = config.api_key()
    if key and key in line:
        line = line.replace(key, '***')
    print(line, flush=True)
    try:
        with open(config.LOG_FILE, 'a', encoding='utf-8') as f:
            f.write(line + '\n')
    except OSError:
        pass


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(CHUNK), b''):
            h.update(b)
    return h.hexdigest()


def probe(mp4):
    """width/height/duration/codec via ffprobe (falls back to imageio-ffmpeg's ffmpeg)."""
    exe = shutil.which('ffprobe')
    if exe:
        r = subprocess.run([exe, '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                            'stream=width,height,codec_name:format=duration', '-of', 'json', str(mp4)],
                           capture_output=True, text=True, timeout=120)
        j = json.loads(r.stdout or '{}')
        s = (j.get('streams') or [{}])[0]
        return {'width': int(s.get('width') or 0), 'height': int(s.get('height') or 0),
                'duration': float((j.get('format') or {}).get('duration') or 0), 'codec': s.get('codec_name')}
    import re
    try:
        import imageio_ffmpeg
        ff = imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        ff = 'ffmpeg'
    err = subprocess.run([ff, '-hide_banner', '-i', str(mp4)], capture_output=True, text=True).stderr
    m = re.search(r'Video: (\w+).*?, (\d{2,5})x(\d{2,5})', err)
    d = re.search(r'Duration: (\d+):(\d+):([\d.]+)', err)
    return {'width': int(m.group(2)) if m else 0, 'height': int(m.group(3)) if m else 0,
            'duration': (int(d.group(1)) * 3600 + int(d.group(2)) * 60 + float(d.group(3))) if d else 0.0,
            'codec': m.group(1) if m else None}


def eligibility(item, info, settings):
    """Reasons why this video must NOT go to TikTok (empty list = eligible)."""
    why = []
    st = item.get('story') or {}
    if st.get('format') == 'long':
        why.append('long video, not a Short')
    qa = item.get('qa')
    if not isinstance(qa, dict) or not qa:
        why.append('no QA result')
    elif qa.get('blocked'):
        why.append('QA blocked: ' + '; '.join(qa['blocked']))
    elif qa.get('hasAudio') is False:
        why.append('QA: no audio')
    if not info.get('width') or not info.get('height'):
        why.append('could not read video size')
    elif info['height'] <= info['width']:
        why.append(f"not vertical ({info['width']}x{info['height']})")
    if info.get('duration', 0) <= 0:
        why.append('unknown duration')
    elif info['duration'] > settings.max_duration_sec:
        why.append(f"too long ({info['duration']:.0f} s)")
    return why


# ------------------------------------------------------------------ intake
def stash(mp4, item, name):
    """Copy a QA-passed Short into the pending folder. Never raises (must not affect YouTube)."""
    try:
        if (item.get('story') or {}).get('format') == 'long':
            return None
        config.PENDING_DIR.mkdir(parents=True, exist_ok=True)
        dst = config.PENDING_DIR / f'{name}.mp4'
        shutil.copy2(str(mp4), str(dst))
        meta = {'name': name, 'date': name[:10] if name[:4].isdigit() else dt.date.today().isoformat(),
                'item': {k: item.get(k) for k in ('id', 'publishAt', 'youtube', 'qa')},
                'story': {k: (item.get('story') or {}).get(k) for k in ('type', 'format', 'title')},
                'stashedAt': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')}
        dst.with_suffix('.json').write_text(json.dumps(meta, indent=1, ensure_ascii=False), encoding='utf-8')
        log(f'{name}: für TikTok vorgemerkt')
        return dst
    except Exception as ex:  # pragma: no cover - defensive
        try:
            log(f'{name}: Vormerken fehlgeschlagen ({type(ex).__name__})')
        except Exception:
            pass
        return None


def _item_from_meta(meta):
    it = dict(meta.get('item') or {})
    it['story'] = meta.get('story') or {}
    return it


def ingest(store, settings, pending_dir=None):
    """Register new pending MP4s in the database (SHA-256 duplicate check, eligibility)."""
    pending_dir = Path(pending_dir or config.PENDING_DIR)
    added = []
    for mp4 in sorted(pending_dir.glob('*.mp4')):
        meta_p = mp4.with_suffix('.json')
        if not meta_p.exists():
            continue
        sha = sha256_file(mp4)
        known = store.by_sha(sha)
        if known:
            if known['tiktok_status'] not in ('pending', 'uploading', 'uploaded', 'uncertain'):
                _drop_pending(mp4)  # already handled (e.g. stale copy restored from the Actions cache)
            elif known['mp4_name'] != mp4.name:  # identical bytes under another name → duplicate copy
                log(f'{mp4.stem}: identisches Video schon bekannt ({known["item_id"]}) – Kopie verworfen')
                _drop_pending(mp4)
            continue
        meta = json.loads(meta_p.read_text(encoding='utf-8'))
        item = _item_from_meta(meta)
        info = probe(mp4)
        why = eligibility(item, info, settings)
        item_id = meta.get('name') or mp4.stem
        if not why and store.item_published(item_id):
            why = ['duplicate: this queue item is already on Buffer']
        stashed = slots.parse_iso(meta.get('stashedAt'))
        age_days = (dt.datetime.now(dt.timezone.utc) - stashed).total_seconds() / 86400 if stashed else None
        if not why and (age_days is None or age_days > settings.max_age_days):
            why = [f'not newly produced (older than {settings.max_age_days:g} days) – no backfill']
        vid = store.add(sha256=sha, item_id=item_id, status='skipped' if why else 'pending',
                        item_date=meta.get('date'), publish_at=(item.get('publishAt') or ''), mp4_name=mp4.name,
                        title=(item.get('youtube') or {}).get('title'), width=info['width'], height=info['height'],
                        duration=info['duration'], qa_json=item.get('qa') or {},
                        youtube_video_id=(meta.get('youtube') or {}).get('videoId'),
                        caption=captions.build(item), last_error='; '.join(why) or None)
        store.event(vid, 'warn' if why else 'info', ('skipped: ' + '; '.join(why)) if why else 'queued for TikTok')
        log(f"{item_id}: {'übersprungen – ' + '; '.join(why) if why else 'in der TikTok-Warteschlange'}")
        if why:
            _drop_pending(mp4)
        added.append(vid)
    return added


def _drop_pending(mp4):
    for p in (Path(mp4), Path(mp4).with_suffix('.json')):
        try:
            p.unlink()
        except OSError:
            pass


def sync_youtube_status(store, done_dir=None):
    """Copy YouTube upload status from queue/done into the DB (read-only on the YouTube side)."""
    done_dir = Path(done_dir or (config.AP / 'queue' / 'done'))
    for r in store.all():
        if r['youtube_video_id']:
            continue
        cands = [done_dir / f"{r['item_id']}.json"] + sorted(done_dir.glob(f"????-??-??-{r['item_id']}.json"))
        p = next((c for c in cands if c.exists()), None)
        if p:
            try:
                up = json.loads(p.read_text(encoding='utf-8')).get('uploaded') or {}
                if up.get('videoId'):
                    store.update(r['id'], youtube_video_id=up['videoId'], youtube_status='uploaded')
            except Exception:
                pass


# ------------------------------------------------------------------ Buffer side
def discover(client, settings, store):
    """Organization + TikTok channel (cached in the DB meta table; pins via env win)."""
    org = settings.organization_id or store.get_meta('organization_id')
    ch = settings.channel_id or store.get_meta('channel_id')
    if org and ch:
        return org, ch
    orgs = client.organizations()
    if not orgs:
        raise bc.BufferError('no Buffer organization on this account', code='NO_ORG')
    found = []
    for o in ([{'id': org}] if org else orgs):
        for c in client.channels(o['id']):
            if str(c.get('service', '')).lower() == 'tiktok':
                found.append((o['id'], c))
    if not found:
        raise bc.BufferError('no TikTok channel connected in Buffer', code='NO_TIKTOK')
    if len(found) > 1 and not ch:
        names = ', '.join(f"{c.get('name') or c.get('displayName')} ({c['id']})" for _, c in found)
        raise bc.BufferError(f'several TikTok channels – set BUFFER_TIKTOK_CHANNEL_ID: {names}', code='MANY_TIKTOK')
    for o, c in found:
        if not ch or c['id'] == ch:
            store.set_meta('organization_id', o)
            store.set_meta('channel_id', c['id'])
            store.set_meta('channel_name', c.get('name') or c.get('displayName') or '')
            if c.get('isQueuePaused'):
                log('Hinweis: Die Buffer-Warteschlange des TikTok-Kanals ist pausiert.')
            return o, c['id']
    raise bc.BufferError('pinned TikTok channel not found', code='NO_TIKTOK')


def find_post_by_text(client, org, channel, text, statuses=('scheduled', 'draft', 'sent', 'error')):
    """Reconciliation: was this caption already created on Buffer? Each status queried separately so
    one unsupported status value cannot hide the others."""
    for s in statuses:
        try:
            for p in client.posts(org, statuses=(s,), channel_ids=[channel]):
                if (p.get('text') or '').strip() == text.strip():
                    return p, s
        except bc.RateLimited:
            raise
        except bc.BufferError as ex:
            log(f'Abgleich: Status {s} nicht abfragbar ({ex.code})')
    return None, None


def build_post_input(channel_id, caption, asset_id, *, mode, due=None, thumbnail_offset_ms=0, scheduling_type='automatic'):
    video = {'id': asset_id}
    if thumbnail_offset_ms:
        video['metadata'] = {'thumbnailOffset': int(thumbnail_offset_ms)}
    inp = {'text': caption, 'channelId': channel_id, 'schedulingType': bc.Enum(scheduling_type), 'assets': [{'video': video}]}
    if mode == 'draft':
        inp.update(mode=bc.Enum('addToQueue'), saveToDraft=True)
    else:
        inp.update(mode=bc.Enum('customScheduled'), dueAt=slots.to_buffer(due))
    return inp


def asset_alive(client, org, asset_id):
    """Unattached Buffer assets are deleted after 7 days – reuse one only if Buffer still has it."""
    try:
        nodes = client.assets(org, [asset_id])
    except bc.RateLimited:
        raise
    except bc.BufferError:
        return False
    return bool(nodes) and nodes[0].get('status') in ('ready', 'processing')


def _ensure_asset(client, store, row, org, pending_dir):
    if row['asset_id']:
        if asset_alive(client, org, row['asset_id']):
            return row['asset_id']  # no second upload
        store.update(row['id'], asset_id=None)
        store.event(row['id'], 'warn', f"asset {row['asset_id']} no longer on Buffer – upload again")
    mp4 = Path(pending_dir) / row['mp4_name']
    if not mp4.exists():
        raise bc.BufferError(f"MP4 {row['mp4_name']} not available on this machine", code='NO_FILE')
    if sha256_file(mp4) != row['sha256']:
        raise bc.BufferError('MP4 changed since intake (SHA-256 mismatch)', code='SHA_MISMATCH')
    store.update(row['id'], tiktok_status='uploading', organization_id=org)
    asset = client.upload_file(mp4, org)
    client.wait_asset_ready(org, asset['id'])
    store.update(row['id'], tiktok_status='uploaded', asset_id=asset['id'])
    store.event(row['id'], 'info', f"asset {asset['id']} uploaded")
    return asset['id']


def publish_one(client, store, row, org, channel, settings, *, due=None, mode='live', pending_dir=None,
                scheduling_type='automatic'):
    """Upload (if needed) + createPost. Returns new status. Uncertain outcomes are reconciled first."""
    pending_dir = pending_dir or config.PENDING_DIR
    store.update(row['id'], attempts=row['attempts'] + 1, channel_id=channel)
    asset_id = _ensure_asset(client, store, row, org, pending_dir)
    inp = build_post_input(channel, row['caption'], asset_id, mode=mode, due=due,
                           thumbnail_offset_ms=settings.thumbnail_offset_ms, scheduling_type=scheduling_type)
    target = 'draft' if mode == 'draft' else 'scheduled'
    try:
        post = client.create_post(inp)
    except bc.UncertainError as ex:
        store.update(row['id'], tiktok_status='uncertain', last_error=f'uncertain: {ex.code}',
                     due_at=slots.to_buffer(due) if due else None)
        store.event(row['id'], 'warn', f'createPost outcome unknown ({ex.code}) – reconciling')
        return reconcile_row(client, store, store.get(row['id']), org, channel)
    except bc.MutationFailed as ex:
        store.update(row['id'], tiktok_status='uploaded', last_error=str(ex)[:500])
        store.event(row['id'], 'error', f'createPost rejected: {ex}')
        log(f"{row['item_id']}: Buffer lehnt den Post ab – {str(ex)[:200]}")
        if row['attempts'] + 1 >= 3:
            store.update(row['id'], tiktok_status='failed')
            return 'failed'
        return 'uploaded'
    store.update(row['id'], tiktok_status=target, post_id=post.get('id'), scheduling_type=post.get('schedulingType'),
                 due_at=post.get('dueAt') or (slots.to_buffer(due) if due else None), last_error=None)
    if post.get('schedulingType') and post['schedulingType'] != 'automatic':
        store.event(row['id'], 'error', f"post uses {post['schedulingType']} publishing – manual step needed")
        log(f"{row['item_id']}: WARNUNG – Buffer plant mit {post['schedulingType']} statt automatic")
    store.event(row['id'], 'info', f"{target}: post {post.get('id')} {post.get('dueAt') or ''}")
    log(f"{row['item_id']}: Buffer-{'Entwurf' if mode == 'draft' else 'Post'} angelegt"
        + (f" für {slots.parse_iso(post.get('dueAt') or slots.to_buffer(due)).astimezone(_berlin()):%d.%m. %H:%M}" if mode != 'draft' else ''))
    if Path(pending_dir).resolve() == config.PENDING_DIR.resolve():
        _drop_pending(Path(pending_dir) / row['mp4_name'])  # only our own copy, never a source render
    return target


def _berlin():
    from zoneinfo import ZoneInfo
    return ZoneInfo(config.TZ)


def reconcile_row(client, store, row, org, channel):
    """Never create a post again before checking whether the uncertain one exists."""
    post, status = find_post_by_text(client, org, channel, row['caption'])
    if post:
        new = 'draft' if status == 'draft' else ('sent' if status == 'sent' else 'scheduled')
        if status == 'error':
            new = 'error'
        store.update(row['id'], tiktok_status=new, post_id=post.get('id'), due_at=post.get('dueAt'), last_error=None)
        store.event(row['id'], 'info', f"reconciled: found post {post.get('id')} ({status})")
        log(f"{row['item_id']}: Abgleich – Post existiert bereits ({status})")
        return new
    store.update(row['id'], tiktok_status='uploaded', last_error='reconciled: not created, will retry')
    store.event(row['id'], 'info', 'reconciled: post not found, safe to retry')
    return 'uploaded'


def refresh_sent(client, store, org, channel, now):
    """Scheduled rows whose time has passed → sent / error according to Buffer."""
    due_rows = [r for r in store.with_status('scheduled')
                if r['due_at'] and slots.parse_iso(r['due_at']) < now - dt.timedelta(minutes=30)]
    if not due_rows:
        return
    for status in ('sent', 'error'):
        try:
            ids = {p['id']: p for p in client.posts(org, statuses=(status,), channel_ids=[channel])}
        except bc.RateLimited:
            raise
        except bc.BufferError:
            continue
        for r in due_rows:
            if r['post_id'] in ids:
                store.update(r['id'], tiktok_status=status)
                store.event(r['id'], 'info' if status == 'sent' else 'error', f'Buffer reports {status}')
                if status == 'error':
                    log(f"{r['item_id']}: Buffer meldet Fehler beim Veröffentlichen auf TikTok")


# ------------------------------------------------------------------ one pass
def run(settings=None, *, client=None, store=None, now=None, pending_dir=None):
    settings = settings or config.load()
    store = store or Store()
    now = now or dt.datetime.now(dt.timezone.utc)
    pending_dir = Path(pending_dir or config.PENDING_DIR)
    report = {'at': now.isoformat(timespec='seconds'), 'mode': settings.mode, 'stopped': settings.stopped,
              'ingested': 0, 'created': [], 'planned': [], 'queued': None, 'errors': []}
    if settings.mode == 'off':
        report['note'] = 'TIKTOK_MODE=off'
        return report
    report['ingested'] = len(ingest(store, settings, pending_dir))
    sync_youtube_status(store)
    if settings.stopped:
        log('NOT-AUS aktiv – nichts wird an Buffer gesendet')
        report['note'] = 'emergency stop active'
        return report
    key = config.api_key()
    if client is None and not key:
        pend = store.with_status('pending', 'uploaded')
        planned = slots.next_free_slots(now, [slots.parse_iso(r['due_at']) for r in store.with_status('scheduled')],
                                        len(pend), slots=settings.slots, tz=settings.tz, lead_minutes=settings.min_lead_minutes)
        report['planned'] = [{'item': r['item_id'], 'dueAt': slots.to_buffer(t)} for r, t in zip(pend, planned)]
        report['note'] = 'no BUFFER_API_KEY – offline plan only'
        log(f"kein API-Schlüssel – nur Planung ({len(report['planned'])} Videos)")
        return report
    client = client or bc.BufferClient(key, rate_floor=settings.rate_floor, log=log)
    try:
        org, channel = discover(client, settings, store)
        for r in store.with_status('uncertain'):
            if settings.writes_allowed:
                reconcile_row(client, store, r, org, channel)
        refresh_sent(client, store, org, channel, now)
        scheduled = client.posts(org, statuses=('scheduled',), channel_ids=[channel])
        taken = [slots.parse_iso(p.get('dueAt')) for p in scheduled]
        taken += [slots.parse_iso(r['due_at']) for r in store.with_status('scheduled', 'uncertain', 'dryrun') if r['due_at']]
        sim = sum(1 for r in store.with_status('dryrun') if r['due_at'] and slots.parse_iso(r['due_at']) > now)
        queued = max(len(scheduled), sum(1 for r in store.with_status('scheduled')
                                         if r['due_at'] and slots.parse_iso(r['due_at']) > now)) + sim
        if settings.writes_allowed:
            ch = client.channel(channel) or {}
            report['channel'] = {k: ch.get(k) for k in ('isDisconnected', 'isLocked', 'isQueuePaused')}
            if ch.get('isDisconnected') or ch.get('isLocked'):
                raise bc.BufferError('TikTok channel disconnected or locked in Buffer – reconnect it there', code='CHANNEL')
        report['queued'] = queued
        free = max(0, settings.max_queued - queued)
        if settings.writes_allowed:
            recover_missing(client, store, org, pending_dir, settings)
        existing = {(p.get('text') or '').strip(): (p, 'scheduled') for p in scheduled}
        for stt in ('sent', 'draft'):
            try:
                existing.update({(p.get('text') or '').strip(): (p, stt)
                                 for p in client.posts(org, statuses=(stt,), channel_ids=[channel])})
            except bc.RateLimited:
                raise
            except bc.BufferError:
                pass
        waiting = []
        for r in store.with_status('uploaded', 'pending'):
            hit = existing.get((r['caption'] or '').strip())
            if hit:  # already on Buffer (e.g. history lost) → adopt, never create a second post
                p, stt = hit
                store.update(r['id'], tiktok_status=stt, post_id=p.get('id'), due_at=p.get('dueAt'), last_error=None)
                store.event(r['id'], 'info', f"adopted existing Buffer post {p.get('id')} ({stt})")
                log(f"{r['item_id']}: schon auf Buffer ({stt}) – übernommen, kein neuer Post")
                continue
            waiting.append(r)
        candidates = waiting[:free]
        due_list = slots.next_free_slots(now, taken, len(candidates), slots=settings.slots, tz=settings.tz,
                                         lead_minutes=settings.min_lead_minutes)
        for row, due in zip(candidates, due_list):
            entry = {'item': row['item_id'], 'dueAt': slots.to_buffer(due)}
            if settings.mode == 'dryrun' or not settings.writes_allowed:
                report['planned'].append(entry)
                log(f"Probelauf: {row['item_id']} → {due.astimezone(_berlin()):%d.%m. %H:%M}")
                if settings.mode == 'dryrun' and not settings.stopped:
                    # terminal: a dry-run Short is never posted later (no backfill when switching to live)
                    store.update(row['id'], tiktok_status='dryrun', due_at=slots.to_buffer(due))
                    store.event(row['id'], 'info', f'dry run: would schedule {slots.to_buffer(due)}')
                    if pending_dir.resolve() == config.PENDING_DIR.resolve():
                        _drop_pending(pending_dir / row['mp4_name'])
                continue
            try:
                st = publish_one(client, store, row, org, channel, settings, due=due,
                                 mode='draft' if settings.mode == 'draft' else 'live', pending_dir=pending_dir)
                entry['status'] = st
                report['created'].append(entry)
            except bc.RateLimited:
                raise
            except bc.BufferError as ex:
                store.update(row['id'], last_error=f'{ex.code}: {str(ex)[:300]}')
                store.event(row['id'], 'error', f'{ex.code}: {ex}')
                report['errors'].append({'item': row['item_id'], 'code': ex.code, 'message': str(ex)[:300]})
                log(f"{row['item_id']}: Fehler {ex.code} – {str(ex)[:200]}")
        if len(due_list) < len(candidates):
            report['errors'].append({'code': 'NO_SLOT', 'message': 'no free slot found within horizon'})
    except bc.RateLimited as ex:
        report['errors'].append({'code': 'RATE_LIMIT', 'message': str(ex), 'retryAfter': ex.retry_after})
        log(f'Rate-Limit – Lauf beendet, erneut nach {ex.retry_after} s')
    except bc.BufferError as ex:
        report['errors'].append({'code': ex.code, 'message': str(ex)[:300]})
        log(f'Fehler {ex.code}: {str(ex)[:200]}')
    report['rate'] = {k: {'remaining': v[0], 'resetSec': v[1]} for k, v in client.rate.items()}
    report['requests'] = client.requests_made
    return report


def make_draft(mp4, item, *, client=None, store=None, settings=None, item_id=None):
    """Approval test: upload one existing Short and save it as a Buffer DRAFT (never published)."""
    settings = settings or config.load()
    store = store or Store()
    if settings.stopped:
        raise bc.BufferError('emergency stop active', code='STOPPED')
    mp4 = Path(mp4)
    info = probe(mp4)
    why = eligibility(item, info, settings)
    if why:
        raise bc.BufferError('not eligible: ' + '; '.join(why), code='NOT_ELIGIBLE')
    sha = sha256_file(mp4)
    row = store.by_sha(sha)
    if row and row['tiktok_status'] in ('draft', 'scheduled', 'sent', 'uncertain'):
        return {'status': row['tiktok_status'], 'postId': row['post_id'], 'duplicate': True}
    client = client or bc.BufferClient(config.api_key(), rate_floor=settings.rate_floor, log=log)
    org, channel = discover(client, settings, store)
    if not row:
        vid = store.add(sha256=sha, item_id=item_id or mp4.stem, item_date=(item_id or mp4.stem)[:10],
                        publish_at=item.get('publishAt') or '', mp4_name=mp4.name,
                        title=(item.get('youtube') or {}).get('title'), width=info['width'], height=info['height'],
                        duration=info['duration'], qa_json=item.get('qa') or {}, caption=captions.build(item),
                        youtube_video_id=(item.get('uploaded') or {}).get('videoId'),
                        youtube_status='uploaded' if (item.get('uploaded') or {}).get('videoId') else None)
        row = store.get(vid)
    st = publish_one(client, store, row, org, channel, settings, mode='draft', pending_dir=mp4.parent)
    row = store.get(row['id'])
    return {'status': st, 'postId': row['post_id'], 'assetId': row['asset_id'], 'caption': row['caption']}


# ------------------------------------------------------------------ recovery of missing cached videos
def _load_autopilot():
    """autopilot/autopilot.py as a module (for the production qa_check), without touching its behaviour."""
    import importlib.util
    import sys
    if str(config.AP) not in sys.path:
        sys.path.insert(0, str(config.AP))
    spec = importlib.util.spec_from_file_location('autopilot_main', config.AP / 'autopilot.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def render_from_repo(item_id):
    """Re-render a Short from the committed story + audio (no new voice, no new API cost) and run the
    production QA. Returns (mp4_path, item) or raises BufferError."""
    from .store import norm_item
    name = norm_item(item_id)
    story = config.ROOT / 'stories' / f'{name}.json'
    done = sorted((config.AP / 'queue' / 'done').glob(f'*{name}.json'))
    if not story.exists() or not done:
        raise bc.BufferError(f'cannot recover {name}: story or queue/done file missing', code='NO_SOURCE')
    if not shutil.which('node') or not (config.ROOT / 'node_modules').exists():
        raise bc.BufferError('cannot recover: node/remotion not installed in this run', code='NO_RENDERER')
    r = subprocess.run(['node', 'scripts/render.mjs', f'stories/{name}.json'], cwd=config.ROOT,
                       capture_output=True, text=True, timeout=1800)
    mp4 = config.ROOT / 'out' / f'{name}.mp4'
    if r.returncode != 0 or not mp4.exists():
        raise bc.BufferError('re-render failed', code='RENDER_FAILED')
    item = json.loads(done[-1].read_text(encoding='utf-8'))
    try:
        _load_autopilot().qa_check(mp4, item)
    except RuntimeError as ex:
        raise bc.BufferError(f'QA failed after re-render: {str(ex)[:200]}', code='QA_FAILED')
    return mp4, item


def recover_missing(client, store, org, pending_dir, settings, *, renderer=None, max_items=3):
    """Rows waiting for TikTok whose MP4 vanished (Actions cache evicted). Order of preference:
    1) asset still on Buffer → nothing to do (no upload, no render)
    2) re-render from the repository + production QA → new file, same history row (no duplicate)
    3) otherwise mark failed with the reason."""
    renderer = renderer or render_from_repo
    pending_dir = Path(pending_dir)
    done = 0
    for row in store.with_status('pending', 'uploaded'):
        if (pending_dir / row['mp4_name']).exists():
            continue
        if row['asset_id'] and asset_alive(client, org, row['asset_id']):
            continue
        if done >= max_items:
            break
        done += 1
        try:
            mp4, item = renderer(row['item_id'])
            info = probe(mp4)
            why = eligibility(item, info, settings)
            if why:
                raise bc.BufferError('not eligible after re-render: ' + '; '.join(why), code='NOT_ELIGIBLE')
            new_sha = sha256_file(mp4)
            other = store.by_sha(new_sha)
            if other and other['id'] != row['id']:
                raise bc.BufferError('re-rendered file equals another history entry', code='DUPLICATE')
            pending_dir.mkdir(parents=True, exist_ok=True)
            shutil.copy2(str(mp4), str(pending_dir / row['mp4_name']))
            store.update(row['id'], sha256=new_sha, recovered_from_sha=row['sha256'], asset_id=None,
                         width=info['width'], height=info['height'], duration=info['duration'],
                         qa_json=json.dumps(item.get('qa') or {}, ensure_ascii=False), last_error=None)
            store.event(row['id'], 'info', f"recovered by re-render (sha {row['sha256'][:12]} → {new_sha[:12]})")
            log(f"{row['item_id']}: fehlendes Video neu gerendert und geprüft")
        except bc.BufferError as ex:
            store.update(row['id'], tiktok_status='failed', last_error=f'recovery: {ex.code}: {str(ex)[:200]}')
            store.event(row['id'], 'error', f'recovery failed: {ex.code}')
            log(f"{row['item_id']}: Video fehlt und ist nicht wiederherstellbar ({ex.code})")


# ------------------------------------------------------------------ production readiness: verify + one test post
def tiktok_video_id(url):
    import re
    m = re.search(r'/video/(\d{8,})', url or '')
    return m.group(1) if m else None


def publish_test(client, store, settings, *, minutes=6, poll=True, sleep=None, now=None, max_wait_min=30):
    """Exactly ONE authorised public test post: turn the existing draft into a scheduled post (same post id,
    same asset – no duplicate). Refuses if a test publication was already made."""
    import time
    sleep = sleep or time.sleep
    now = now or dt.datetime.now(dt.timezone.utc)
    if settings.stopped:
        raise bc.BufferError('emergency stop active', code='STOPPED')
    if store.get_meta('test_publication_post_id'):
        raise bc.BufferError('a test publication was already made – refusing a second one', code='ALREADY_DONE')
    drafts = store.with_status('draft')
    if len(drafts) != 1 or not drafts[0]['post_id']:
        raise bc.BufferError(f'expected exactly one draft in the history, found {len(drafts)}', code='NO_DRAFT')
    row = drafts[0]
    org, channel = discover(client, settings, store)
    ch = client.channel(channel)
    if ch.get('isDisconnected') or ch.get('isLocked'):
        raise bc.BufferError('TikTok channel disconnected or locked in Buffer', code='CHANNEL')
    post = client.get_post(row['post_id'])
    if not post or post.get('status') != 'draft':
        raise bc.BufferError(f"Buffer post is not a draft (status {post and post.get('status')})", code='NOT_DRAFT')
    for stt in ('scheduled', 'sent', 'sending'):
        try:
            for p in client.posts(org, statuses=(stt,), channel_ids=[channel]):
                if (p.get('text') or '').strip() == (row['caption'] or '').strip():
                    raise bc.BufferError(f"same caption already {stt} on TikTok ({p.get('id')})", code='DUPLICATE')
        except bc.RateLimited:
            raise
        except bc.BufferError as ex:
            if ex.code == 'DUPLICATE':
                raise
    due = now + dt.timedelta(minutes=minutes)
    inp = {'id': row['post_id'], 'mode': bc.Enum('customScheduled'), 'dueAt': slots.to_buffer(due),
           'schedulingType': bc.Enum('automatic'), 'saveToDraft': False}
    store.set_meta('test_publication_post_id', row['post_id'])  # set BEFORE the write: never a second attempt
    method = 'editPost(draft → scheduled)'
    try:
        res = client.edit_post(inp)
        post_id = res.get('id') or row['post_id']
    except bc.UncertainError:
        res = client.get_post(row['post_id']) or {}
        post_id = row['post_id']
        if res.get('status') == 'draft':
            raise bc.BufferError('editPost outcome unknown and post is still a draft – not retried', code='UNCERTAIN')
    store.update(row['id'], tiktok_status='scheduled', post_id=post_id, due_at=res.get('dueAt') or slots.to_buffer(due),
                 scheduling_type=res.get('schedulingType'))
    store.event(row['id'], 'info', f"TEST: {method} {post_id} due {res.get('dueAt')} schedulingType {res.get('schedulingType')}")
    log(f"{row['item_id']}: Test-Post geplant ({res.get('schedulingType')}) für {slots.to_buffer(due)}")
    result = {'method': method, 'postId': post_id, 'scheduledFor': res.get('dueAt'), 'afterEdit': res}
    if not poll:
        return result
    final = None
    deadline = max_wait_min * 60 + minutes * 60
    waited = 0
    while waited <= deadline:
        sleep(60)
        waited += 60
        final = client.get_post(post_id) or {}
        if final.get('status') in ('sent', 'error'):
            break
    final = final or {}
    url = final.get('externalLink')
    status = final.get('status') or 'unknown'
    store.update(row['id'], tiktok_status=status if status in ('sent', 'error') else 'scheduled',
                 tiktok_url=url, sent_at=final.get('sentAt'), scheduling_type=final.get('schedulingType'),
                 last_error=(final.get('error') or {}).get('message'))
    store.event(row['id'], 'info' if status == 'sent' else 'warn', f'TEST final status {status} {url or ""}')
    result.update(final={k: final.get(k) for k in ('status', 'sentAt', 'externalLink', 'schedulingType',
                                                    'notificationStatus', 'via', 'error', 'shareMode')},
                  tiktokVideoId=tiktok_video_id(url))
    return result


def post_now(mp4, item, *, client=None, store=None, settings=None, item_id=None, minutes=6, poll=True, sleep=None):
    """Owner-approved single post of one specific Short (outside the slots). Same safety as the pipeline:
    eligibility, SHA-256 + item duplicate check, Buffer caption check, automatic publishing, no blind retry."""
    import time
    sleep = sleep or time.sleep
    settings = settings or config.load()
    store = store or Store()
    if settings.stopped:
        raise bc.BufferError('emergency stop active', code='STOPPED')
    mp4 = Path(mp4)
    info = probe(mp4)
    why = eligibility(item, info, settings)
    if why:
        raise bc.BufferError('not eligible: ' + '; '.join(why), code='NOT_ELIGIBLE')
    item_id = item_id or mp4.stem
    sha = sha256_file(mp4)
    if store.by_sha(sha) or store.item_published(item_id):
        raise bc.BufferError(f'{item_id} is already in the TikTok history – not posted twice', code='DUPLICATE')
    client = client or bc.BufferClient(config.api_key(), rate_floor=settings.rate_floor, log=log)
    org, channel = discover(client, settings, store)
    ch = client.channel(channel) or {}
    if ch.get('isDisconnected') or ch.get('isLocked'):
        raise bc.BufferError('TikTok channel disconnected or locked in Buffer', code='CHANNEL')
    caption = captions.build(item)
    hit, stt = find_post_by_text(client, org, channel, caption, statuses=('scheduled', 'sent', 'draft'))
    if hit:
        raise bc.BufferError(f'same caption already {stt} on Buffer ({hit.get("id")})', code='DUPLICATE')
    up = item.get('uploaded') or {}
    vid = store.add(sha256=sha, item_id=item_id, item_date=item_id[:10], publish_at=item.get('publishAt') or '',
                    mp4_name=mp4.name, title=(item.get('youtube') or {}).get('title'), width=info['width'],
                    height=info['height'], duration=info['duration'], qa_json=item.get('qa') or {}, caption=caption,
                    youtube_video_id=up.get('videoId'), youtube_status='uploaded' if up.get('videoId') else None)
    store.event(vid, 'info', 'owner-approved single post (post-now)')
    due = dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=minutes)
    st = publish_one(client, store, store.get(vid), org, channel, settings, due=due, mode='live', pending_dir=mp4.parent)
    row = store.get(vid)
    res = {'status': st, 'postId': row['post_id'], 'dueAt': row['due_at'], 'schedulingType': row['scheduling_type'],
           'caption': caption}
    if not poll or st != 'scheduled':
        return res
    final, waited = {}, 0
    while waited <= (minutes + 30) * 60:
        sleep(60)
        waited += 60
        final = client.get_post(row['post_id']) or {}
        if final.get('status') in ('sent', 'error'):
            break
    status = final.get('status') or 'scheduled'
    url = final.get('externalLink')
    store.update(vid, tiktok_status=status if status in ('sent', 'error') else 'scheduled', tiktok_url=url,
                 sent_at=final.get('sentAt'), scheduling_type=final.get('schedulingType') or row['scheduling_type'],
                 last_error=(final.get('error') or {}).get('message'))
    store.event(vid, 'info' if status == 'sent' else 'warn', f'post-now final status {status} {url or ""}')
    res.update(final={k: final.get(k) for k in ('status', 'sentAt', 'externalLink', 'schedulingType', 'notificationStatus', 'error')},
               tiktokVideoId=tiktok_video_id(url))
    return res
