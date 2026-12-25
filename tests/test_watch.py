import datetime as dt, json, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'autopilot'))
import watch

PUB = dt.datetime(2026, 12, 25, 12, 52, tzinfo=dt.timezone.utc)


class Ex:
    def __init__(s, r): s.r = r
    def execute(s): return s.r


class YT:
    def __init__(s, views, privacy='public'): s.v, s.p = views, privacy
    def videos(s): return s
    def list(s, part, id): return Ex({'items': [{'id': i, 'snippet': {'title': 'T', 'publishedAt': '2026-12-25T12:52:00Z'}, 'status': {'privacyStatus': s.p}, 'contentDetails': {'duration': 'PT5M41S'}, 'statistics': {'viewCount': str(s.v)}} for i in id.split(',')]})


class AN:
    def __init__(s, curve=True): s.c, s.q = curve, []
    def reports(s): return s
    def query(s, **k):
        s.q.append(k)
        if k.get('dimensions') == 'elapsedVideoTimeRatio': return Ex({'rows': [[i / 100, 1 - i / 200, .5] for i in range(1, 101)] if s.c else []})
        if k.get('dimensions'): return Ex({'rows': [['SUBSCRIBER', 5]]})
        return Ex({'columnHeaders': [{'name': 'views'}, {'name': 'averageViewPercentage'}], 'rows': [[50, 24.0]]})


class Watch(unittest.TestCase):
    def setUp(s):
        s.d = tempfile.TemporaryDirectory(); s.o = Path(s.d.name); (s.o / 'watchlist.json').write_text(json.dumps([{'id': 'v1', 'channel': 'c', 'episode': 'exit13'}, {'id': 'v2', 'channel': 'other'}]))
    def tearDown(s): s.d.cleanup()
    def go(s, h, y=None, a=None): return watch.run('c', y or YT(100), a or AN(), PUB + dt.timedelta(hours=h), s.o)
    def rec(s): return json.loads((s.o / 'watch/v1.json').read_text())
    def test_before_first_point_and_private(s):
        s.assertEqual(s.go(5), 0); s.assertEqual(s.go(99, YT(1, 'private')), 0); s.assertFalse((s.o / 'watch/v1.json').exists())
    def test_points_are_taken_once_and_kept(s):
        s.go(25, YT(100)); s.go(37, YT(900)); s.assertEqual(s.rec()['points']['24h']['live']['views'], 100); s.assertNotIn('analytics', s.rec()['points']['24h'])
        s.go(24 * 40, YT(5000)); p = s.rec()['points']; s.assertEqual(set(p), {'24h', '48h', '7d', '28d'}); s.assertTrue(p['7d']['liveMissed']); s.assertEqual(p['24h']['live']['views'], 100); s.assertEqual(len(p['7d']['curve']), 100); s.assertEqual(p['7d']['analytics']['endDate'], '2027-01-01'); s.assertEqual(s.go(24 * 41), 0)
    def test_missing_curve_stays_open_then_is_named(s):
        a = AN(False); s.go(24 * 5, a=a); s.assertEqual(s.rec()['points']['24h']['state'], 'open'); s.assertNotIn('curve', s.rec()['points']['24h']); s.go(24 * 30, a=a); s.assertEqual(s.rec()['points']['24h']['state'], 'no curve delivered')

    def test_new_uploads_join_automatically_old_ones_do_not(s):
        now = PUB + dt.timedelta(hours=25); watch.run('c', YT(5), AN(), now, s.o, ids=['n1']); s.assertTrue((s.o / 'watch/n1.json').exists())
        watch.run('c', YT(5), AN(), PUB + dt.timedelta(days=31), s.o, ids=['old']); s.assertFalse((s.o / 'watch/old.json').exists())
    def test_budget_keeps_live_values(s):
        a = AN(); watch.run('c', YT(7), a, PUB + dt.timedelta(hours=25), s.o, budget=-1); s.assertEqual(s.rec()['points']['24h']['live']['views'], 7); s.assertEqual(a.q, [])
    def test_reach_job_once_and_weighted(s):
        class RP:
            made = 0
            def jobs(r): return r
            def reports(r): return r
            def list(r, jobId=None, pageToken=None):
                if jobId: return Ex({'reports': [{'id': 'r1', 'createTime': '1', 'downloadUrl': 'u'}]})
                return Ex({'jobs': [{'id': 'j', 'reportTypeId': watch.REACH}] if r.made else []})
            def create(r, body): r.made += 1; return Ex({'id': 'j'})
        rp = RP(); (s.o / 'watch').mkdir(); csvt = 'date,channel_id,video_id,video_thumbnail_impressions,video_thumbnail_impressions_ctr\n20261225,x,v1,100,0.1\n20261226,x,v1,300,0.02\n'
        d = watch.reach('c', rp, lambda u: csvt, s.o); watch.reach('c', rp, lambda u: 1 / 0, s.o); s.assertEqual(rp.made, 1)
        watch.run('c', YT(9), AN(), PUB + dt.timedelta(hours=49), s.o, reach_days=d); p = s.rec()['points']; s.assertEqual(p['24h']['reach'], {'impressions': 400, 'ctr': .04}); s.assertNotIn('reach', p['48h'])
    def test_drops_name_the_sentence(s):
        c = [[i / 100, 1 - (.3 if i >= 50 else 0), None] for i in range(1, 101)]; s.assertEqual(watch.drops(c, 20, [[0, 8, 'first'], [9, 19, 'second']])[0], (10.0, 30.0, 'second'))
    def test_profile_separates_and_flags_small_samples(s):
        s.go(24 * 10); t = watch.profile('c', [s.rec()], {}); s.assertIn('| nein |', t); s.assertIn('## Hypothesen', t)
    def test_log_hides_project_number_and_links(s):
        s.assertNotIn('648', watch._clean(Exception('API has not been used in project 648123456789 before'))); s.assertEqual(watch._clean(Exception('x https://a.b/c?id=1 123456789012')), 'x  …')
    def test_read_only(s):
        src = Path(watch.__file__).read_text(); s.assertFalse([w for w in ('.delete(', '.update(part', '.insert(part', '.set(') if w in src])


if __name__ == '__main__': unittest.main()
