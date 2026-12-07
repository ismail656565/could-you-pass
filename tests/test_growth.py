"""Tests Growth Update V1:  python -m unittest tests/test_growth.py -v"""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'autopilot'))
from growth import analytics_v2, hooks, qa, related, rotation, thumbs_v2, titles  # noqa: E402

ZOOM = json.loads((ROOT / 'stories/growth/flag-zoom-demo.json').read_text(encoding='utf-8'))
BLITZ = json.loads((ROOT / 'stories/growth/flag-blitz-short-demo.json').read_text(encoding='utf-8'))


class Hooks(unittest.TestCase):
    def test_bank_valid(self):
        self.assertEqual(hooks.validate(), [])

    def test_format_fit_and_no_repeat(self):
        log = []
        seen = []
        for _ in range(3):
            h = hooks.pick('flagzoom', log=log)
            log.append({'key': h['key']})
            seen.append(h['key'])
        self.assertEqual(len(set(seen)), 3)
        self.assertTrue(all(k.startswith('zoom-') for k in seen))
        k = hooks.pick('missingsymbol', log=[])['key']
        self.assertIn('missing', dict((h[0], h[3]) for h in hooks.HOOKS)[k])


class Titles(unittest.TestCase):
    def test_rules(self):
        for kw in titles.KEYWORDS:
            for n in (50, 100):
                for t in titles.generate(kw, n):
                    self.assertLessEqual(len(t), 60, t)
                    self.assertTrue(t.lower().startswith(titles.KEYWORDS[kw].lower()), t)
        self.assertTrue(titles.validate('Guess the Flag – Only 1% Can Pass', 'guess the flag'))

    def test_variation(self):
        first = titles.generate('guess the flag', 50)[0]
        nxt = titles.generate('guess the flag', 50, used=[first])[0]
        self.assertNotEqual(titles.template_of(first), titles.template_of(nxt))


class QA(unittest.TestCase):
    def test_demos_pass(self):
        self.assertEqual(qa.check_story(ZOOM), [])
        self.assertEqual(qa.check_story(BLITZ), [])

    def test_detects_errors(self):
        z = copy.deepcopy(ZOOM)
        z['rounds'][1]['flag'] = z['rounds'][0]['flag']
        z['rounds'][2]['correct'] = 3
        z['rounds'][3]['focus'] = [0.01, 0.5]
        z['outro']['start'] = 1
        errs = ' | '.join(qa.check_story(z))
        for part in ('doppelte Flagge', 'richtige Antwort', 'Zoom-Fokus', 'Abspann'):
            self.assertIn(part, errs)

    def test_title_rule(self):
        self.assertTrue(qa.check_title('x' * 61))


class Thumbs(unittest.TestCase):
    def test_dishonest_variant_skipped(self):
        files, skipped = thumbs_v2.make('/tmp/never', {'jp'}, grid=[('EASY', 'jp'), ('MEDIUM', 'br'), ('HARD', 'kz'), ('IMPOSSIBLE', 'bt')], pair=('td', 'ro'), mystery='bt')
        self.assertEqual(files, {})
        self.assertEqual(set(skipped), {'A', 'B', 'C'})

    def test_demo_files_size(self):
        for v in 'ABC':
            p = ROOT / 'autopilot/growth/demo/thumbs' / f'{v}.png'
            self.assertTrue(thumbs_v2.check(p), p)


class AnalyticsRotation(unittest.TestCase):
    def test_unavailable_not_zero(self):
        a = analytics_v2.build()
        self.assertTrue(a['videos'])
        self.assertTrue(all(v['ctr'] == 'unavailable' and v['impressions'] == 'unavailable' for v in a['videos']))

    def test_recommend(self):
        r = rotation.recommend('2026-12-15')
        self.assertIn(r['16:00']['format'], rotation.READY)
        self.assertTrue(r['12:00']['format'])

    def test_related_ids_real(self):
        rows = related.build()
        done_ids = set()
        for f in (ROOT / 'autopilot/queue/done').glob('*.json'):
            done_ids.add(json.loads(f.read_text(encoding='utf-8')).get('uploaded', {}).get('videoId'))
        self.assertTrue(rows)
        self.assertTrue(all(r['long'] in done_ids and r['short'] in done_ids for r in rows.values()))


if __name__ == '__main__':
    unittest.main()
