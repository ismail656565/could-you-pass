"""Tests Gameshow Redesign V1:  python -m unittest tests/test_gameshow.py -v"""
import json
import re
import unittest
import wave
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
THEMES = ['flagcade', 'grand-quiz', 'passport-quest', 'flag-league', 'flag-investigators']
FILES = {'flagcade': 'Flagcade', 'grand-quiz': 'GrandQuiz', 'passport-quest': 'PassportQuest', 'flag-league': 'FlagLeague', 'flag-investigators': 'Investigators'}
DEMOS = {'gs-demo-investigators': (25, 30.5), 'gs-demo-grand-quiz': (45, 60)}


class Themes(unittest.TestCase):
    def test_exports_and_determinism(self):
        for t, f in FILES.items():
            src = (ROOT / f'src/gameshow/themes/{f}.tsx').read_text(encoding='utf-8')
            self.assertIn('export const Short', src, t)
            self.assertIn('export const Long', src, t)
        for p in (ROOT / 'src/gameshow').rglob('*.tsx'):
            txt = p.read_text(encoding='utf-8')
            self.assertIsNone(re.search(r'Math\.random\(', txt), p)
            self.assertIsNone(re.search(r'setTimeout\(|setInterval\(', txt), p)
            self.assertIsNone(re.search(r'https?://', txt), f'Netzadresse in {p}')

    def test_fonts_local(self):
        eng = (ROOT / 'src/gameshow/engine.tsx').read_text(encoding='utf-8')
        for name in re.findall(r"'([a-z-]+-\d00)'", eng):
            self.assertTrue((ROOT / f'public/fonts/gameshow/{name}.woff2').exists(), name)

    def test_style_frames(self):
        for t in THEMES:
            self.assertEqual(Image.open(ROOT / f'design-previews/{t}-short.png').size, (1080, 1920), t)
            self.assertEqual(Image.open(ROOT / f'design-previews/{t}-long.png').size, (1920, 1080), t)
        self.assertTrue((ROOT / 'design-previews/comparison-board.png').exists())


class Demos(unittest.TestCase):
    def test_props(self):
        for d, (lo, hi) in DEMOS.items():
            p = json.loads((ROOT / f'stories/gameshow/{d}.json').read_text(encoding='utf-8'))
            self.assertTrue(lo <= p['durationInSeconds'] <= hi, (d, p['durationInSeconds']))
            self.assertGreaterEqual(len(p['rounds']), 5)
            t = 0
            for r in p['rounds']:
                if r['mode'] == 'duel':
                    self.assertEqual(len(r['flags']), 2)
                    self.assertNotIn('options', r)
                    self.assertIn(r['correct'], (0, 1))
                else:
                    self.assertEqual(len(r['flags']), 1)
                    self.assertEqual(len(r['options']), 4)
                    self.assertTrue(0 <= r['correct'] < 4)
                for f in r['flags']:
                    self.assertTrue((ROOT / f'public/flags/{f}.svg').exists(), f)
                for k in ('qAudio', 'aAudio'):
                    self.assertTrue((ROOT / 'public' / r[k]).exists(), r[k])
                self.assertTrue(t <= r['start'] < r['thinkStart'] < r['revealAt'] < r['end'])
                t = r['end']
            self.assertGreaterEqual(p['outro']['start'], t)
        duels = [r['correct'] for r in json.loads((ROOT / 'stories/gameshow/gs-demo-investigators.json').read_text())['rounds'] if r['mode'] == 'duel']
        self.assertNotIn(''.join(map(str, duels)), ('0101', '1010'))

    def test_sounds_no_clipping(self):
        demo = (ROOT / 'src/gameshow/Demo.tsx').read_text(encoding='utf-8')
        for src in re.findall(r"src: '(sfx/[^']+)'", demo):
            p = ROOT / 'public' / src
            self.assertTrue(p.exists(), src)
            if p.suffix == '.wav':
                with wave.open(str(p)) as w:
                    x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)
                self.assertLess(np.abs(x).max(), 32700, src)


if __name__ == '__main__':
    unittest.main()
