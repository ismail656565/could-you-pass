"""Mocked tests of the channel sync – no network.   python -m unittest autopilot.tiktok.tests.test_sync"""
import datetime as dt
from unittest import mock

from autopilot.tiktok import captions, publisher, sync
from autopilot.tiktok.store import Store
from autopilot.tiktok.tests.test_tiktok import Base, FakeBuffer

NOW = dt.datetime(2026, 12, 26, 9, 0, tzinfo=dt.timezone.utc)
V = {'id': 'P_CJFcCBiLc', 'title': 'Which Country Has the Most Time Zones? 🌍 #shorts', 'publishedAt': '2026-12-25T20:11:41+00:00',
     'description': 'Which country spans the most time zones?\n\nSources:\nhttps://example.org\n\n#Geography #Shorts'}


def yt(i='a' * 11, at='2026-12-25T20:00:00Z', dur='PT46S', w=1080, h=1920, privacy='public'):
    return {'id': i, 'snippet': {'title': 'T ' + i, 'publishedAt': at}, 'status': {'privacyStatus': privacy}, 'contentDetails': {'duration': dur},
            'fileDetails': {'videoStreams': [{'widthPixels': w, 'heightPixels': h}]}}


class SyncBase(Base):
    def setUp(self):
        super().setUp()
        self.main = Store(':memory:')
        self.data = b'film' * 100
        self.fail = False
        for p in (mock.patch.object(sync, 'PENDING', self.tmp / 'sync'), mock.patch.object(sync, 'sources', lambda: {}),
                  mock.patch.object(sync, 'fetch', self.fetch), mock.patch.object(sync, 'is_public', lambda t: True)):
            p.start()
            self.addCleanup(p.stop)

    def fetch(self, v, src, plan=False, backfill=False):
        if self.fail or v['id'] in getattr(self, 'broken', ()):
            return None, 'no file'
        self.data = v['id'].encode() * 50   # every film has its own bytes
        sync.PENDING.mkdir(exist_ok=True)
        (sync.PENDING / f"yt-{v['id']}.mp4").write_bytes(self.data)
        return 'test', {'id': v['id'], 'youtube': v, 'qa': {'hasAudio': True}, 'story': {'type': 'film', 'format': 'short'}}

    def go(self, fb, now=NOW, shorts=(V,), **kw):
        return sync.one_pass(list(shorts), main=self.main, store=self.store, client=fb, now=now, settings=self.settings(), **kw)


class TestSync(SyncBase):

    def test_select(self):
        good = yt()
        bad = [yt(dur='PT5M41S'), yt(w=1920, h=1080), yt(privacy='private'), yt(at='2026-12-18T08:00:00Z'), yt(at='2026-12-26T08:50:00Z')]
        self.assertEqual([v['id'] for v in sync.select([good] + bad, NOW)], ['a' * 11])

    def test_posts_once_and_only_once(self):
        fb = FakeBuffer()
        self.go(fb)
        self.go(fb)
        self.assertEqual(len(fb.created), 1)

    def test_known_to_autopilot_is_not_posted(self):
        self.main.add(sha256='x', item_id='q', status='sent', youtube_video_id=V['id'], title='other')
        fb = FakeBuffer()
        self.go(fb)
        self.main.update(1, youtube_video_id=None, title=V['title'])   # id unknown: the title still matches
        self.go(fb)
        self.assertEqual((fb.created, fb.requests_made), ([], 0))

    def test_autopilot_error_is_taken_over(self):
        self.main.add(sha256='x', item_id='q', status='error', youtube_video_id=V['id'], title=V['title'])
        fb = FakeBuffer()
        self.go(fb)
        self.assertEqual(len(fb.created), 1)

    def test_backfill_is_staggered(self):
        fb = FakeBuffer()
        other = dict(V, id='b' * 11, title='Second film #shorts')
        real = self.fetch
        with mock.patch.object(sync, 'fetch', lambda v, s, plan=False, backfill=False: (setattr(self, 'data', v['id'].encode() * 50), real(v, s))[1]):
            self.go(fb, shorts=(V, other))
        self.assertEqual(len({p['dueAt'] for p in fb.posts_db}), 2)

    def test_error_is_retried_three_times_without_second_row(self):
        fb = FakeBuffer()
        now = NOW
        for i in range(6):
            self.data = b'render%d' % i * 50   # a new render has other bytes
            self.go(fb, now=now)
            for p in fb.posts_db:
                p['status'] = 'error'
            now += dt.timedelta(days=1)
        self.assertEqual((len(fb.created), len(self.store.all())), (3, 1))

    def test_missing_file_is_reported(self):
        self.fail = True
        fb = FakeBuffer()
        self.assertIn('no file', self.go(fb)['problems'][0])
        self.assertEqual(fb.created, [])

    def test_link_is_saved(self):
        fb = FakeBuffer()
        self.go(fb)
        fb.posts_db[0].update(status='sent', externalLink='https://www.tiktok.com/@couldyoupass.quiz/video/7723272564008602913')
        r = self.go(fb, now=NOW + dt.timedelta(days=1))
        self.assertEqual((r['live'][0]['tiktokVideoId'], r['live'][0]['public']), ('7723272564008602913', True))

    def test_plan_writes_nothing(self):
        fb = FakeBuffer()
        self.go(fb, plan=True)
        self.assertEqual((fb.created, len(self.store.all())), ([], 0))

    def test_film_caption(self):
        c = captions.build({'youtube': V, 'story': {'type': 'film'}})
        self.assertNotIn('http', c)
        self.assertNotIn('#shorts', c.lower())
        self.assertIn('#geography', c)
        self.assertNotIn('quiz', c.lower())


OLD = [dict(V, id=c * 11, title=f'Old film {c} #shorts', publishedAt='2026-12-05T15:00:00+00:00', views=v) for c, v in
       (('c', 500), ('d', 9000), ('e', 40), ('f', 3000))]


class TestBackfill(SyncBase):
    def go(self, fb, now=NOW, shorts=(), **kw):
        return super().go(fb, now=now, shorts=shorts, older=kw.pop('older', OLD), **kw)

    def test_select_splits_recent_and_older(self):
        old = yt(i='o' * 11, at='2026-11-01T08:00:00Z')
        old['statistics'] = {'viewCount': '1234'}
        self.assertEqual([v['id'] for v in sync.select([yt(), old], NOW)], ['a' * 11])
        self.assertEqual([(v['id'], v['views']) for v in sync.select([yt(), old], NOW, days=None)], [('o' * 11, 1234)])

    def test_two_a_day_most_viewed_first(self):
        fb = FakeBuffer()
        r = self.go(fb)
        self.assertEqual([b['youtube'] for b in r['backfill']], ['d' * 11, 'f' * 11])
        self.go(fb, now=NOW + dt.timedelta(hours=5))          # same day: nothing more
        self.assertEqual(len(fb.created), 2)
        r = self.go(fb, now=NOW + dt.timedelta(days=1))
        self.assertEqual([b['youtube'] for b in r['backfill']], ['c' * 11, 'e' * 11])
        self.assertEqual(len(fb.created), 4)
        self.assertEqual(self.go(fb, now=NOW + dt.timedelta(days=2))['backfill'], [])

    def test_failure_is_recorded_once_and_not_a_red_problem(self):
        self.broken = {'d' * 11}
        fb = FakeBuffer()
        r = self.go(fb)
        self.assertEqual(r['problems'], [])
        self.assertEqual(len(r['backfillSkipped']), 1)
        self.assertEqual([b['youtube'] for b in r['backfill']], ['f' * 11, 'c' * 11])
        r = self.go(fb, now=NOW + dt.timedelta(days=1))
        self.assertEqual(r['backfillSkipped'], [])
        self.assertNotIn('d' * 11, [b['youtube'] for b in r['backfill']])

    def test_reserve_for_new_shorts(self):
        fb = FakeBuffer()
        r = self.go(fb, rate_left=sync.BACKFILL_RESERVE - 1)
        self.assertEqual((r['backfill'], fb.created), ([], []))
        self.assertIn('paused', r['backfillNote'])

    def test_already_on_tiktok_is_not_posted_again(self):
        self.main.add(sha256='x', item_id='q', status='sent', youtube_video_id='d' * 11, title='other')
        r = self.go(FakeBuffer())
        self.assertNotIn('d' * 11, [b['youtube'] for b in r['backfill']])

    def test_plan_writes_nothing(self):
        fb = FakeBuffer()
        r = self.go(fb, plan=True)
        self.assertEqual((fb.created, len(self.store.all()), len(r['backfill'])), ([], 0, 2))


class TestPrepareBackfill(Base):
    def test_unproven_music_replaced_and_guard_runs(self):
        import json
        root = self.tmp / 'root'
        (root / 'stories').mkdir(parents=True)
        story = {'type': 'flashlight', 'music': sync.UNPROVEN_MUSIC, 'rounds': []}
        (root / 'stories' / 'flashlight-3.json').write_text(json.dumps(story))
        q = {'id': 'flashlight-3', 'youtube': {'title': 'Flashlight #3'}, 'story': dict(story)}
        with mock.patch.object(sync.config, 'ROOT', root), mock.patch.object(sync, 'guard_problems', lambda it: []) as g:
            out, why = sync.prepare_backfill('2026-12-10-flashlight-3', q)
        self.assertIsNone(why)
        self.assertEqual(out['story']['music'], 'longv3/bed4.wav')
        self.assertEqual(json.loads((root / 'stories' / 'flashlight-3.json').read_text())['music'], 'longv3/bed4.wav')
        self.assertEqual(q['story']['music'], sync.UNPROVEN_MUSIC)   # the queue file itself stays untouched
        with mock.patch.object(sync.config, 'ROOT', root), mock.patch.object(sync, 'guard_problems', lambda it: ['statistics: "90%"']):
            out, why = sync.prepare_backfill('2026-12-10-flashlight-3', q)
        self.assertIsNone(out)
        self.assertIn('guard', why)

    def test_real_guard_blocks_unproven_music_and_claims(self):
        it = {'youtube': {'title': 'Only Geniuses Get 4/4 #shorts'}, 'story': {'type': 'flagduel', 'music': sync.UNPROVEN_MUSIC, 'rounds': []}}
        why = ' '.join(sync.guard_problems(it))
        self.assertIn('statistics', why)

    def test_other_unproven_music_replaced_too(self):
        import json
        root = self.tmp / 'root'
        (root / 'stories').mkdir(parents=True)
        (root / 'stories' / 'missing-symbol-1.json').write_text(json.dumps({'type': 'flagduel', 'music': 'sfx/brain-pulse.wav', 'rounds': []}))
        q = {'youtube': {'title': 'Missing Symbol #1'}, 'story': {'type': 'flagduel', 'music': 'sfx/brain-pulse.wav', 'rounds': []}}
        with mock.patch.object(sync.config, 'ROOT', root):
            out, why = sync.prepare_backfill('2026-11-27-missing-symbol-1', q)
        self.assertEqual(out['story']['music'], 'longv3/bed.wav')

    def test_shape_bed(self):
        self.assertEqual(sync.licensed_bed({'type': 'flagzoom', 'mode': 'shape'}), 'longv3/bed3.wav')
        self.assertEqual(sync.licensed_bed({'type': 'flagduel'}), 'longv3/bed.wav')
