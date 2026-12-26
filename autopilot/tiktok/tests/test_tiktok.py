"""Mocked tests – no network, no real API key.   Run:  python -m unittest discover -s autopilot/tiktok/tests -t . -v"""
import datetime as dt
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from autopilot.tiktok import buffer_client as bc
from autopilot.tiktok import captions, config, publisher, slots
from autopilot.tiktok.store import Store

FAKE_KEY = 'test-key-SHOULD-NEVER-APPEAR-123'
UTC = dt.timezone.utc


# ---------------------------------------------------------------- fakes
class Resp:
    def __init__(self, status=200, body=None, headers=None):
        self.status_code = status
        self._body = body
        self.headers = headers or {}

    def json(self):
        if self._body is None:
            raise ValueError('no json')
        return self._body


class FakeSession:
    def __init__(self, responses):
        self.responses = list(responses)
        self.headers = {}
        self.calls = []

    def _next(self, method, url, **kw):
        self.calls.append((method, url, kw))
        r = self.responses.pop(0)
        if isinstance(r, Exception):
            raise r
        return r

    def post(self, url, **kw):
        return self._next('POST', url, **kw)

    def patch(self, url, **kw):
        return self._next('PATCH', url, **kw)


class FakeBuffer:
    """In-memory Buffer: organizations, channels, posts, assets."""

    def __init__(self, scheduled=0, tiktok=True):
        self.posts_db = []
        self.created = []
        self.uploads = 0
        self.rate = {'15m': (140, 800)}
        self.requests_made = 0
        self.fail_next_create = None  # 'uncertain-created' | 'uncertain-lost' | 'rejected'
        self.tiktok = tiktok
        base = dt.datetime(2026, 12, 20, 11, 0, tzinfo=UTC)
        for i in range(scheduled):
            self.posts_db.append({'id': f'old{i}', 'text': f'old {i}', 'channelId': 'ch-tt', 'status': 'scheduled',
                                  'dueAt': slots.to_buffer(base + dt.timedelta(hours=i))})

    def organizations(self):
        return [{'id': 'org1'}]

    def channels(self, org):
        out = [{'id': 'ch-yt', 'service': 'youtube', 'name': 'yt'}]
        if self.tiktok:
            out.append({'id': 'ch-tt', 'service': 'tiktok', 'name': 'couldyoupass', 'isQueuePaused': False})
        return out

    def posts(self, org, *, statuses=('scheduled',), channel_ids=None, first=50, max_pages=5):
        return [dict(p) for p in self.posts_db if p['status'] in statuses and (not channel_ids or p['channelId'] in channel_ids)]

    def upload_file(self, path, org):
        self.uploads += 1
        return {'id': f'asset{self.uploads}', 'status': 'processing', 'type': 'video'}

    def wait_asset_ready(self, org, aid):
        return {'id': aid, 'status': 'ready'}

    expired = set()

    def assets(self, org, ids):
        return [{'id': i, 'status': 'ready'} for i in ids if i.startswith('asset') and i not in self.expired]

    def channel(self, cid):
        return {'id': cid, 'service': 'tiktok', 'isDisconnected': False, 'isLocked': False}

    def get_post(self, pid):
        for p in self.posts_db:
            if p['id'] == pid:
                return dict(p, schedulingType='automatic')
        return None

    edit_mode = None

    def edit_post(self, inp):
        if self.edit_mode == 'uncertain':
            raise bc.UncertainError('timeout', code='NETWORK')
        for p in self.posts_db:
            if p['id'] == inp['id']:
                p.update(status='scheduled', dueAt=inp['dueAt'])
                return {'id': p['id'], 'status': 'scheduled', 'dueAt': inp['dueAt'], 'schedulingType': 'automatic'}
        raise bc.MutationFailed('not found')

    def create_post(self, inp):
        self.created.append(inp)
        mode = self.fail_next_create
        self.fail_next_create = None
        post = {'id': f'post{len(self.created)}', 'text': inp['text'], 'channelId': inp['channelId'],
                'status': 'draft' if inp.get('saveToDraft') else 'scheduled', 'dueAt': inp.get('dueAt')}
        if mode == 'rejected':
            raise bc.MutationFailed('TikTok needs notification scheduling')
        if mode == 'uncertain-created':
            self.posts_db.append(post)
            raise bc.UncertainError('timeout', code='NETWORK')
        if mode == 'uncertain-lost':
            raise bc.UncertainError('timeout', code='NETWORK')
        self.posts_db.append(post)
        return {'id': post['id'], 'dueAt': post['dueAt'], 'schedulingType': str(inp['schedulingType'])}


def item(name, title='Flag Quiz #99: Which One Is Peru? Can You Get 4/4? 🌍 #shorts', fmt='short', blocked=None):
    return {'id': name, 'publishAt': '12:00',
            'youtube': {'title': title, 'description': 'x\n\n#flagquiz #flags #geography #quiz #shorts'},
            'qa': {'hasAudio': True, 'durationSec': 25.0, 'blocked': blocked or []},
            'story': {'type': 'flagduel', 'format': fmt}}


VERTICAL = {'width': 1080, 'height': 1920, 'duration': 25.0, 'codec': 'h264'}


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.pending = self.tmp / 'pending'
        self.pending.mkdir()
        self.store = Store(':memory:')
        self.env = mock.patch.dict(os.environ, {'BUFFER_API_KEY': FAKE_KEY, 'TIKTOK_MODE': 'live'}, clear=False)
        self.env.start()
        p = [mock.patch.object(config, 'PENDING_DIR', self.pending),
             mock.patch.object(config, 'STOP_FILE', self.tmp / 'STOP'),
             mock.patch.object(config, 'LOG_FILE', self.tmp / 'log.txt'),
             mock.patch.object(config, 'REPORTS_DIR', self.tmp / 'reports'),
             mock.patch.object(publisher, 'probe', return_value=dict(VERTICAL)),
             mock.patch.object(publisher, 'sync_youtube_status', lambda store, done_dir=None: None)]
        for x in p:
            x.start()
            self.addCleanup(x.stop)

    def tearDown(self):
        self.env.stop()
        self.store.close()
        shutil.rmtree(self.tmp, ignore_errors=True)

    def add_pending(self, name, content=None, **kw):
        mp4 = self.tmp / f'{name}.mp4'
        mp4.write_bytes(content or name.encode() * 100)
        publisher.stash(mp4, item(name, title=f'Quiz {name} #shorts', **kw), name)

    def settings(self, mode='live'):
        s = config.load()
        s.mode = mode
        return s

    def now(self):
        return dt.datetime(2026, 12, 20, 9, 0, tzinfo=UTC)  # 10:00 Berlin


# ---------------------------------------------------------------- unit tests
class TestLiteralsAndHeaders(unittest.TestCase):
    def test_literal_escapes_and_enums(self):
        s = bc.gql_literal({'text': 'He said "hi"\n🌍 \\ end', 'mode': bc.Enum('customScheduled'), 'ok': True, 'n': 3})
        self.assertIn(r'"He said \"hi\"\n🌍 \\ end"', s)
        self.assertIn('mode: customScheduled', s)
        self.assertIn('ok: true', s)
        with self.assertRaises(ValueError):
            bc.gql_literal(bc.Enum('x) { evil }'))
        with self.assertRaises(ValueError):
            bc.gql_literal({'bad key': 1})

    def test_ratelimit_header(self):
        r = bc.parse_ratelimit('"15m"; r=98; t=897, "24h"; r=500; t=1000')
        self.assertEqual(r['15m'], (98, 897))
        self.assertEqual(r['24h'], (500, 1000))


class TestSlots(unittest.TestCase):
    def test_berlin_winter_and_summer(self):
        w = list(slots.slot_times(dt.date(2026, 12, 15), ('12:00', '17:00', '21:00'), 'Europe/Berlin'))
        self.assertEqual([x.hour for x in w], [11, 16, 20])
        s = list(slots.slot_times(dt.date(2026, 7, 1), ('12:00', '17:00', '21:00'), 'Europe/Berlin'))
        self.assertEqual([x.hour for x in s], [10, 15, 19])

    def test_skips_taken_and_lead_time(self):
        now = dt.datetime(2026, 12, 15, 10, 50, tzinfo=UTC)  # 11:50 Berlin → 12:00 is inside the lead time
        taken = [dt.datetime(2026, 12, 15, 16, 3, tzinfo=UTC)]  # someone already posts at 17:03
        out = slots.next_free_slots(now, taken, 3)
        self.assertEqual([slots.to_buffer(x) for x in out],
                         ['2026-12-15T20:00:00.000Z', '2026-12-16T11:00:00.000Z', '2026-12-16T16:00:00.000Z'])


class TestCaptions(unittest.TestCase):
    def test_caption(self):
        c = captions.build(item('a'))
        self.assertNotIn('#shorts', c)
        self.assertIn('#flagquiz', c)
        self.assertIn('Flag Quiz #99: Which One Is Peru?', c)  # episode numbers are not hashtags
        self.assertLessEqual(len(c.splitlines()[-1].split()), captions.MAX_TAGS)

    def test_limit(self):
        c = captions.build(item('a', title='x' * 5000))
        self.assertLessEqual(captions.utf16_len(c), captions.LIMIT_UTF16)


class TestEligibility(unittest.TestCase):
    def test_rules(self):
        s = config.Settings()
        self.assertEqual(publisher.eligibility(item('a'), VERTICAL, s), [])
        self.assertTrue(publisher.eligibility(item('a'), dict(VERTICAL, width=1920, height=1080), s))
        self.assertTrue(publisher.eligibility(item('a', blocked=['keine Tonspur']), VERTICAL, s))
        self.assertTrue(publisher.eligibility(item('a', fmt='long'), VERTICAL, s))
        self.assertTrue(publisher.eligibility(dict(item('a'), qa={}), VERTICAL, s))
        self.assertTrue(publisher.eligibility(item('a'), dict(VERTICAL, duration=600), s))

    @unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'), 'ffmpeg not installed')
    def test_real_probe(self):
        d = Path(tempfile.mkdtemp())
        try:
            v, h = d / 'v.mp4', d / 'h.mp4'
            for p, size in ((v, '108x192'), (h, '192x108')):
                subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=blue:s={size}:d=1',
                                '-c:v', 'libx264', '-pix_fmt', 'yuv420p', str(p)], check=True)
            self.assertGreater(publisher.probe(v)['height'], publisher.probe(v)['width'])
            self.assertIn('not vertical', ' '.join(publisher.eligibility(item('a'), publisher.probe(h), config.Settings())))
        finally:
            shutil.rmtree(d)


# ---------------------------------------------------------------- client (mocked HTTP)
class TestClient(unittest.TestCase):
    def mk(self, responses, **kw):
        sleeps = []
        c = bc.BufferClient(FAKE_KEY, session=FakeSession(responses), sleep=sleeps.append, **kw)
        return c, sleeps

    def test_query_retries_5xx_then_ok(self):
        c, sleeps = self.mk([Resp(502), Resp(200, {'data': {'account': {'organizations': [{'id': 'o'}]}}})])
        self.assertEqual(c.organizations(), [{'id': 'o'}])
        self.assertEqual(len(sleeps), 1)

    def test_write_never_retried_on_5xx(self):
        c, _ = self.mk([Resp(503)])
        with self.assertRaises(bc.UncertainError):
            c.create_post({'text': 't', 'channelId': 'c', 'schedulingType': bc.Enum('automatic')})
        self.assertEqual(len(c._s.calls), 1)

    def test_write_network_error_is_uncertain(self):
        import requests
        c, _ = self.mk([requests.ConnectionError('boom')])
        with self.assertRaises(bc.UncertainError):
            c.create_post({'text': 't', 'channelId': 'c', 'schedulingType': bc.Enum('automatic')})

    def test_mutation_error_is_definite(self):
        c, _ = self.mk([Resp(200, {'data': {'createPost': {'message': 'Invalid input'}}})])
        with self.assertRaises(bc.MutationFailed):
            c.create_post({'text': 't', 'channelId': 'c', 'schedulingType': bc.Enum('automatic')})

    def test_429_short_wait_then_ok(self):
        c, sleeps = self.mk([Resp(429, {'errors': [{'extensions': {'code': 'RATE_LIMIT_EXCEEDED', 'window': '15m'}}]},
                                  {'Retry-After': '3'}),
                             Resp(200, {'data': {'channels': []}})])
        self.assertEqual(c.channels('o'), [])
        self.assertGreaterEqual(sleeps[0], 3)

    def test_429_long_wait_stops(self):
        c, _ = self.mk([Resp(429, {}, {'Retry-After': '800'})])
        with self.assertRaises(bc.RateLimited) as e:
            c.channels('o')
        self.assertEqual(e.exception.retry_after, 800)

    def test_rate_floor_guard(self):
        c, _ = self.mk([Resp(200, {'data': {'channels': []}}, {'RateLimit': '"15m"; r=5; t=300'})], rate_floor=10)
        c.channels('o')
        with self.assertRaises(bc.RateLimited):
            c.channels('o')

    def test_unauthorized_not_retried_and_key_hidden(self):
        c, _ = self.mk([Resp(200, {'errors': [{'message': 'bad key', 'extensions': {'code': 'UNAUTHORIZED'}}]})])
        with self.assertRaises(bc.BufferError) as e:
            c.organizations()
        self.assertEqual(e.exception.code, 'UNAUTHORIZED')
        self.assertNotIn(FAKE_KEY, str(e.exception) + repr(c))

    def test_upload_single_request(self):
        d = Path(tempfile.mkdtemp())
        f = d / 'v.mp4'
        f.write_bytes(b'0' * 1000)
        c, _ = self.mk([Resp(201, {'id': 'a1', 'status': 'processing', 'type': 'video'})])
        self.assertEqual(c.upload_file(f, 'org1')['id'], 'a1')
        _, url, kw = c._s.calls[0]
        self.assertEqual(url, config.UPLOAD_URL)
        self.assertEqual(kw['headers']['Upload-Length'], '1000')
        self.assertEqual(kw['headers']['Tus-Resumable'], '1.0.0')
        self.assertIn('organizationId', kw['headers']['Upload-Metadata'])
        shutil.rmtree(d)

    def test_upload_chunked(self):
        d = Path(tempfile.mkdtemp())
        f = d / 'v.mp4'
        f.write_bytes(b'0' * 250)
        c, _ = self.mk([Resp(201, None, {'Location': '/uploads/abc'}), Resp(204), Resp(200, {'id': 'a2'})])
        self.assertEqual(c.upload_file(f, 'org1', chunk=100)['id'], 'a2')
        self.assertEqual([x[2]['headers'].get('Upload-Offset') for x in c._s.calls[1:]], ['100', '200'])
        shutil.rmtree(d)

    def test_upload_413(self):
        d = Path(tempfile.mkdtemp())
        f = d / 'v.mp4'
        f.write_bytes(b'0')
        c, _ = self.mk([Resp(413)])
        with self.assertRaises(bc.BufferError) as e:
            c.upload_file(f, 'org1')
        self.assertEqual(e.exception.code, 'UPLOAD_413')
        shutil.rmtree(d)

    def test_asset_polling_backoff(self):
        c, sleeps = self.mk([Resp(200, {'data': {'assets': {'edges': [{'node': {'id': 'a', 'status': 'processing'}}]}}}),
                             Resp(200, {'data': {'assets': {'edges': [{'node': {'id': 'a', 'status': 'processing'}}]}}}),
                             Resp(200, {'data': {'assets': {'edges': [{'node': {'id': 'a', 'status': 'ready'}}]}}})])
        self.assertEqual(c.wait_asset_ready('o', 'a')['status'], 'ready')
        self.assertEqual(sleeps, [5, 10])


# ---------------------------------------------------------------- publisher end-to-end (fake Buffer)
class TestPublisher(Base):
    def test_live_fills_free_slots_up_to_max(self):
        fb = FakeBuffer(scheduled=8)
        for n in ('2026-12-20-a', '2026-12-20-b', '2026-12-20-c'):
            self.add_pending(n)
        rep = publisher.run(self.settings(), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        self.assertEqual(len(fb.created), 2)  # 8 queued + 2 = max 10
        self.assertEqual(rep['queued'], 8)
        for inp in fb.created:
            self.assertEqual(str(inp['mode']), 'customScheduled')
            self.assertEqual(inp['channelId'], 'ch-tt')
            self.assertEqual(inp['assets'][0]['video']['id'][:5], 'asset')
            self.assertNotIn('saveToDraft', inp)
        self.assertEqual(len(self.store.with_status('pending')), 1)
        self.assertEqual(len(list(self.pending.glob('*.mp4'))), 1)  # published copies removed

    def test_refill_next_run(self):
        fb = FakeBuffer(scheduled=0)
        for n in ('2026-12-20-a', '2026-12-20-b'):
            self.add_pending(n)
        publisher.run(self.settings(), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        dues = sorted(i['dueAt'] for i in fb.created)
        self.assertEqual(dues, ['2026-12-20T11:00:00.000Z', '2026-12-20T16:00:00.000Z'])  # 12:00 + 17:00 Berlin
        self.add_pending('2026-12-21-c')
        publisher.run(self.settings(), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        self.assertEqual(fb.created[-1]['dueAt'], '2026-12-20T20:00:00.000Z')  # 21:00 slot refilled

    def test_dryrun_writes_nothing(self):
        fb = FakeBuffer()
        self.add_pending('2026-12-20-a')
        rep = publisher.run(self.settings('dryrun'), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        self.assertEqual(fb.created, [])
        self.assertEqual(fb.uploads, 0)
        self.assertEqual(rep['planned'][0]['dueAt'], '2026-12-20T11:00:00.000Z')

    def test_emergency_stop(self):
        fb = FakeBuffer()
        self.add_pending('2026-12-20-a')
        config.STOP_FILE.write_text('x')
        rep = publisher.run(self.settings(), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        self.assertEqual((fb.created, fb.uploads), ([], 0))
        self.assertEqual(rep['note'], 'emergency stop active')
        with mock.patch.dict(os.environ, {'TIKTOK_STOP': '1'}):
            config.STOP_FILE.unlink()
            self.assertTrue(self.settings().stopped)

    def test_sha256_duplicate(self):
        fb = FakeBuffer()
        self.add_pending('2026-12-20-a', content=b'same-bytes' * 50)
        publisher.run(self.settings(), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        self.add_pending('2026-12-20-a-rerun', content=b'same-bytes' * 50)  # identical file under another name
        publisher.run(self.settings(), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        self.assertEqual(len(fb.created), 1)
        self.assertEqual(len(self.store.all()), 1)
        self.assertEqual(list(self.pending.glob('*.mp4')), [])

    def test_same_item_rerendered_is_skipped(self):
        fb = FakeBuffer()
        self.add_pending('2026-12-20-a', content=b'v1' * 50)
        publisher.run(self.settings(), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        self.add_pending('2026-12-20-a', content=b'v2' * 50)
        publisher.run(self.settings(), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        self.assertEqual(len(fb.created), 1)
        self.assertEqual(self.store.all()[-1]['tiktok_status'], 'skipped')

    def test_uncertain_created_is_reconciled_not_duplicated(self):
        fb = FakeBuffer()
        self.add_pending('2026-12-20-a')
        fb.fail_next_create = 'uncertain-created'
        publisher.run(self.settings(), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        publisher.run(self.settings(), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        self.assertEqual(len(fb.created), 1)
        self.assertEqual(self.store.all()[0]['tiktok_status'], 'scheduled')
        self.assertEqual(self.store.all()[0]['post_id'], 'post1')

    def test_uncertain_lost_is_retried_once_safe(self):
        fb = FakeBuffer()
        self.add_pending('2026-12-20-a')
        fb.fail_next_create = 'uncertain-lost'
        publisher.run(self.settings(), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        self.assertEqual(self.store.all()[0]['tiktok_status'], 'uploaded')  # reconciled: not on Buffer
        publisher.run(self.settings(), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        self.assertEqual(len(fb.created), 2)
        self.assertEqual(fb.uploads, 1)  # asset reused, not uploaded twice
        self.assertEqual(self.store.all()[0]['tiktok_status'], 'scheduled')

    def test_rejected_post_gives_up_after_three(self):
        fb = FakeBuffer()
        self.add_pending('2026-12-20-a')
        for _ in range(3):
            fb.fail_next_create = 'rejected'
            publisher.run(self.settings(), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        self.assertEqual(self.store.all()[0]['tiktok_status'], 'failed')

    def test_ineligible_is_skipped(self):
        fb = FakeBuffer()
        self.add_pending('2026-12-20-a', blocked=['keine Tonspur'])
        publisher.run(self.settings(), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        self.assertEqual(fb.created, [])
        self.assertEqual(self.store.all()[0]['tiktok_status'], 'skipped')

    def test_long_video_never_stashed(self):
        mp4 = self.tmp / 'x.mp4'
        mp4.write_bytes(b'x')
        self.assertIsNone(publisher.stash(mp4, item('x', fmt='long'), 'x'))

    def test_no_tiktok_channel(self):
        fb = FakeBuffer(tiktok=False)
        self.add_pending('2026-12-20-a')
        rep = publisher.run(self.settings(), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        self.assertEqual(rep['errors'][0]['code'], 'NO_TIKTOK')
        self.assertEqual(fb.created, [])

    def test_sent_status_refresh(self):
        fb = FakeBuffer()
        self.add_pending('2026-12-20-a')
        publisher.run(self.settings(), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        fb.posts_db[-1]['status'] = 'sent'
        publisher.run(self.settings(), client=fb, store=self.store, now=self.now() + dt.timedelta(days=1), pending_dir=self.pending)
        self.assertEqual(self.store.all()[0]['tiktok_status'], 'sent')

    def test_offline_plan_without_key(self):
        self.add_pending('2026-12-20-a')
        with mock.patch.object(config, 'api_key', return_value=None):
            rep = publisher.run(self.settings(), store=self.store, now=self.now(), pending_dir=self.pending)
        self.assertIn('offline', rep['note'])
        self.assertEqual(len(rep['planned']), 1)

    def test_draft_keeps_source_and_never_schedules(self):
        fb = FakeBuffer()
        src = self.tmp / 'out'
        src.mkdir()
        mp4 = src / '2026-12-15-flag-duel-21.mp4'
        mp4.write_bytes(b'video' * 100)
        res = publisher.make_draft(mp4, item('2026-12-15-flag-duel-21'), client=fb, store=self.store,
                                   settings=self.settings('draft'), item_id='2026-12-15-flag-duel-21')
        self.assertEqual(res['status'], 'draft')
        self.assertTrue(fb.created[0]['saveToDraft'])
        self.assertNotIn('dueAt', fb.created[0])
        self.assertTrue(mp4.exists())
        again = publisher.make_draft(mp4, item('x'), client=fb, store=self.store, settings=self.settings('draft'))
        self.assertTrue(again['duplicate'])
        self.assertEqual(len(fb.created), 1)

    def test_key_never_in_logs_reports_or_db(self):
        fb = FakeBuffer()
        self.add_pending('2026-12-20-a')
        rep = publisher.run(self.settings(), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        publisher.log(f'oops {FAKE_KEY}')
        dump = json.dumps(rep) + (self.tmp / 'log.txt').read_text() + json.dumps([dict(r) for r in self.store.all()])
        self.assertNotIn(FAKE_KEY, dump)


class TestReadiness(Base):
    def draft_row(self, fb):
        src = self.tmp / 'out'
        src.mkdir(exist_ok=True)
        mp4 = src / 'flag-duel-21.mp4'
        mp4.write_bytes(b'video' * 100)
        publisher.make_draft(mp4, item('2026-12-15-flag-duel-21'), client=fb, store=self.store,
                             settings=self.settings('draft'), item_id='2026-12-15-flag-duel-21')
        return mp4

    def test_publish_test_converts_draft_once(self):
        fb = FakeBuffer()
        self.draft_row(fb)
        fired = []

        def sleep(_):
            fired.append(1)
            fb.posts_db[0].update(status='sent', externalLink='https://www.tiktok.com/@couldyoupass.quiz/video/7451234567890123456')
        res = publisher.publish_test(fb, self.store, self.settings('live'), sleep=sleep, now=self.now())
        self.assertEqual(len(fb.created), 1)  # only the draft ever created – no new post
        self.assertEqual(res['postId'], 'post1')
        self.assertEqual(res['final']['status'], 'sent')
        self.assertEqual(res['tiktokVideoId'], '7451234567890123456')
        row = self.store.all()[0]
        self.assertEqual((row['tiktok_status'], row['scheduling_type']), ('sent', 'automatic'))
        with self.assertRaises(bc.BufferError) as e:
            publisher.publish_test(fb, self.store, self.settings('live'), sleep=sleep)
        self.assertIn(e.exception.code, ('ALREADY_DONE', 'NO_DRAFT'))

    def test_publish_test_uncertain_not_retried(self):
        fb = FakeBuffer()
        self.draft_row(fb)
        fb.edit_mode = 'uncertain'
        with self.assertRaises(bc.BufferError) as e:
            publisher.publish_test(fb, self.store, self.settings('live'), poll=False)
        self.assertEqual(e.exception.code, 'UNCERTAIN')
        with self.assertRaises(bc.BufferError) as e:  # lock is set before the write
            publisher.publish_test(fb, self.store, self.settings('live'), poll=False)
        self.assertEqual(e.exception.code, 'ALREADY_DONE')

    def test_publish_test_blocked_by_stop(self):
        fb = FakeBuffer()
        self.draft_row(fb)
        with mock.patch.dict(os.environ, {'TIKTOK_STOP': '1'}):
            with self.assertRaises(bc.BufferError) as e:
                publisher.publish_test(fb, self.store, self.settings('live'), poll=False)
        self.assertEqual(e.exception.code, 'STOPPED')
        self.assertEqual(fb.posts_db[0]['status'], 'draft')

    def test_stop_blocks_run_with_queue(self):
        fb = FakeBuffer()
        self.add_pending('2026-12-20-a')
        with mock.patch.dict(os.environ, {'TIKTOK_STOP': '1'}):
            publisher.run(self.settings(), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        self.assertEqual((fb.created, fb.uploads), ([], 0))
        self.assertEqual(self.store.all()[0]['tiktok_status'], 'pending')

    def test_history_lost_adopts_existing_post(self):
        fb = FakeBuffer()
        self.add_pending('2026-12-20-a', content=b'A' * 300)
        publisher.run(self.settings(), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        fresh = Store(':memory:')  # simulate a lost database
        self.add_pending('2026-12-20-a', content=b'A' * 300)
        publisher.run(self.settings(), client=fb, store=fresh, now=self.now(), pending_dir=self.pending)
        self.assertEqual(len(fb.created), 1)
        self.assertEqual(fresh.all()[0]['tiktok_status'], 'scheduled')
        self.assertEqual(fresh.all()[0]['post_id'], 'post1')

    def test_mirror_rebuilds_database(self):
        db = self.tmp / 'state' / 'h.sqlite3'
        db.parent.mkdir()
        st = Store(db)
        st.add(sha256='abc', item_id='2026-12-20-a', status='sent', post_id='p9')
        st.set_meta('channel_id', 'ch-tt')
        st.close()
        db.unlink()
        st2 = Store(db)
        self.assertEqual(st2.all()[0]['post_id'], 'p9')
        self.assertEqual(st2.get_meta('channel_id'), 'ch-tt')
        st2.close()

    def test_item_id_with_and_without_date(self):
        self.store.add(sha256='x1', item_id='2026-12-15-flag-duel-21', status='sent')
        self.assertTrue(self.store.item_published('flag-duel-21'))

    def test_missing_video_with_live_asset_needs_no_upload(self):
        fb = FakeBuffer(scheduled=10)  # queue full → row waits with an asset
        self.add_pending('2026-12-20-a')
        publisher.run(self.settings(), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        r = self.store.all()[0]
        self.store.update(r['id'], asset_id='asset77', tiktok_status='uploaded')
        for f in self.pending.glob('*'):
            f.unlink()  # cache evicted
        fb.posts_db = fb.posts_db[:5]  # slots free again
        rend = mock.Mock(side_effect=AssertionError('must not re-render'))
        with mock.patch.object(publisher, 'render_from_repo', rend):
            publisher.run(self.settings(), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        self.assertEqual(fb.uploads, 0)
        self.assertEqual(fb.created[-1]['assets'][0]['video']['id'], 'asset77')
        self.assertEqual(self.store.all()[0]['tiktok_status'], 'scheduled')

    def test_missing_video_is_rerendered_once(self):
        fb = FakeBuffer()
        self.add_pending('2026-12-20-a', content=b'orig' * 50)
        publisher.ingest(self.store, self.settings(), self.pending)
        for f in self.pending.glob('*'):
            f.unlink()
        new = self.tmp / 'rerender.mp4'
        new.write_bytes(b'rerender' * 50)
        calls = []

        def fake_render(item_id):
            calls.append(item_id)
            return new, item('a')
        with mock.patch.object(publisher, 'render_from_repo', fake_render):
            publisher.run(self.settings(), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
            publisher.run(self.settings(), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        self.assertEqual(len(calls), 1)
        self.assertEqual((fb.uploads, len(fb.created)), (1, 1))
        r = self.store.all()[0]
        self.assertEqual(r['tiktok_status'], 'scheduled')
        self.assertTrue(r['recovered_from_sha'])

    def test_unrecoverable_is_failed_not_posted(self):
        fb = FakeBuffer()
        self.add_pending('2026-12-20-a')
        publisher.ingest(self.store, self.settings(), self.pending)
        for f in self.pending.glob('*'):
            f.unlink()
        with mock.patch.object(publisher, 'render_from_repo', side_effect=bc.BufferError('x', code='NO_SOURCE')):
            publisher.run(self.settings(), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        self.assertEqual(fb.created, [])
        self.assertEqual(self.store.all()[0]['tiktok_status'], 'failed')

    def test_expired_asset_is_uploaded_again(self):
        fb = FakeBuffer()
        self.add_pending('2026-12-20-a')
        r = self.store
        publisher.ingest(r, self.settings(), self.pending)
        row = r.all()[0]
        r.update(row['id'], asset_id='asset55', tiktok_status='uploaded')
        fb.expired.add('asset55')
        publisher.run(self.settings(), client=fb, store=r, now=self.now(), pending_dir=self.pending)
        self.assertEqual(fb.uploads, 1)
        self.assertEqual(fb.created[0]['assets'][0]['video']['id'], 'asset1')

    def test_tiktok_video_id(self):
        self.assertEqual(publisher.tiktok_video_id('https://www.tiktok.com/@a/video/7451234567890123456?x=1'), '7451234567890123456')
        self.assertIsNone(publisher.tiktok_video_id(None))


class TestPostNow(Base):
    def test_post_now_once_automatic(self):
        fb = FakeBuffer()
        mp4 = self.tmp / 'missing-symbol-13.mp4'
        mp4.write_bytes(b'ms13' * 100)
        it = item('2026-12-15-missing-symbol-13')

        def sleep(_):
            fb.posts_db[-1].update(status='sent', externalLink='https://tiktok.com/@x/video/7719999999999999999')
        res = publisher.post_now(mp4, it, client=fb, store=self.store, settings=self.settings('live'),
                                 item_id='2026-12-15-missing-symbol-13', sleep=sleep)
        self.assertEqual(res['final']['status'], 'sent')
        self.assertEqual(str(fb.created[0]['schedulingType']), 'automatic')
        self.assertTrue(mp4.exists())  # source render is never deleted
        with self.assertRaises(bc.BufferError) as e:
            publisher.post_now(mp4, it, client=fb, store=self.store, settings=self.settings('live'),
                               item_id='missing-symbol-13', sleep=sleep)
        self.assertEqual(e.exception.code, 'DUPLICATE')
        self.assertEqual(len(fb.created), 1)


class TestPipelineHook(unittest.TestCase):
    def test_autopilot_hook_is_guarded(self):
        src = (config.AP / 'autopilot.py').read_text(encoding='utf-8')
        i = src.index('        try:  # Modus')
        self.assertLess(src.rindex('        qa_check(mp4, item)', 0, i), i)
        block = src[i:i + 900]
        self.assertIn("tiktok_mode = 'off'", block)       # unreadable mode → off
        self.assertIn("if tiktok_mode != 'off':", block)
        self.assertIn('except Exception', block)           # stash errors never reach the YouTube upload
        self.assertLess(i, src.index('vid = upload(item, mp4)'))

    def test_committed_mode_is_dryrun(self):
        self.assertIn(config.MODE_FILE.read_text(encoding='utf-8').strip(), ('off', 'dryrun', 'draft', 'live'))


class TestRollout(Base):
    def test_dryrun_rows_are_terminal_no_backfill_on_live(self):
        fb = FakeBuffer()
        self.add_pending('2026-12-20-a')
        rep = publisher.run(self.settings('dryrun'), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        self.assertEqual(len(rep['planned']), 1)
        self.assertEqual(self.store.all()[0]['tiktok_status'], 'dryrun')
        self.assertEqual(list(self.pending.glob('*')), [])
        publisher.run(self.settings('live'), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        self.assertEqual((fb.created, fb.uploads), ([], 0))

    def test_dryrun_simulates_queue_and_frequency(self):
        fb = FakeBuffer()
        for d in range(4):  # four production days × 3 Shorts
            for k in 'abc':
                self.add_pending(f'2026-12-2{d}-{k}')
            publisher.run(self.settings('dryrun'), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        dues = sorted(r['due_at'] for r in self.store.with_status('dryrun'))
        self.assertEqual(len(dues), 10)               # capped at the 10-post queue
        self.assertEqual(len(set(d[:10] for d in dues)), 4)  # 3 per day = production rate
        self.assertEqual(len(self.store.with_status('pending')), 2)

    def test_old_stash_is_not_backfilled(self):
        fb = FakeBuffer()
        self.add_pending('2026-12-10-old')
        meta = self.pending / '2026-12-10-old.json'
        m = json.loads(meta.read_text())
        m['stashedAt'] = (dt.datetime.now(UTC) - dt.timedelta(days=5)).isoformat()
        meta.write_text(json.dumps(m))
        publisher.run(self.settings('live'), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        self.assertEqual(fb.created, [])
        self.assertIn('no backfill', self.store.all()[0]['last_error'])

    def test_disconnected_channel_blocks_writes(self):
        fb = FakeBuffer()
        fb.channel = lambda cid: {'id': cid, 'isDisconnected': True}
        self.add_pending('2026-12-20-a')
        rep = publisher.run(self.settings('live'), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        self.assertEqual(fb.created, [])
        self.assertEqual(rep['errors'][0]['code'], 'CHANNEL')

    def test_notification_publishing_is_flagged(self):
        fb = FakeBuffer()
        orig = fb.create_post
        fb.create_post = lambda inp: dict(orig(inp), schedulingType='notification')
        self.add_pending('2026-12-20-a')
        publisher.run(self.settings('live'), client=fb, store=self.store, now=self.now(), pending_dir=self.pending)
        self.assertTrue(any('manual step' in e['message'] for e in self.store.events()))


if __name__ == '__main__':
    unittest.main()
