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


class TestSync(Base):
    def setUp(self):
        super().setUp()
        self.main = Store(':memory:')
        self.data = b'film' * 100
        self.fail = False
        for p in (mock.patch.object(sync, 'PENDING', self.tmp / 'sync'), mock.patch.object(sync, 'sources', lambda: {}),
                  mock.patch.object(sync, 'fetch', self.fetch), mock.patch.object(sync, 'is_public', lambda t: True)):
            p.start()
            self.addCleanup(p.stop)

    def fetch(self, v, src, plan=False):
        if self.fail:
            return None, 'no file'
        sync.PENDING.mkdir(exist_ok=True)
        (sync.PENDING / f"yt-{v['id']}.mp4").write_bytes(self.data)
        return 'test', {'id': v['id'], 'youtube': v, 'qa': {'hasAudio': True}, 'story': {'type': 'film', 'format': 'short'}}

    def go(self, fb, now=NOW, shorts=(V,), **kw):
        return sync.one_pass(list(shorts), main=self.main, store=self.store, client=fb, now=now, settings=self.settings(), **kw)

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
        with mock.patch.object(sync, 'fetch', lambda v, s, plan=False: (setattr(self, 'data', v['id'].encode() * 50), real(v, s))[1]):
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
