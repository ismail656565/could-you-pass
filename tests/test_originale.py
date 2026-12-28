import json, sys, tempfile, unittest
from pathlib import Path
from unittest import mock
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'autopilot'))
import originale as o


class T(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory(); r = Path(self.t.name); o.ROOT = r
        (r / 'autopilot/queue/done').mkdir(parents=True); (r / 'out').mkdir()
        self.done('a', 'VID1'); self.done('b', None); self.done('c', 'VID3')
        for n in 'ab': (r / f'out/{n}.mp4').write_bytes(b'film' + n.encode())
        self.cloud, self.calls = {}, []
        def gh(*a, ok=True):
            self.calls.append(a)
            if a[0] == 'api': return json.dumps([self.cloud['x']] if 'x' in self.cloud else [])
            if a[1] == 'create': self.cloud['x'] = {}
            if a[1] == 'upload' and not self.kaputt: self.cloud['x'][Path(a[3]).name] = Path(a[3]).stat().st_size
            return ''
        self.kaputt = False; self.m = mock.patch.object(o, 'gh', gh); self.m.start(); self.s = mock.patch.object(o.time, 'sleep'); self.s.start()
    def tearDown(self): self.m.stop(); self.s.stop(); self.t.cleanup()
    def done(self, n, vid): (o.ROOT / f'autopilot/queue/done/{n}.json').write_text(json.dumps({'id': n, **({'uploaded': {'videoId': vid}} if vid else {})}))
    def up(self): return [c for c in self.calls if c[:2] == ('release', 'upload')]
    def test_nur_hochgeladene_mit_datei(self): self.assertEqual([x[0] for x in o.offen([])], ['a'])
    def test_eine_kopie_auch_bei_zweitem_lauf(self):
        self.assertFalse(o.main()); self.assertFalse(o.main()); self.assertEqual(len(self.up()), 1)
        x = json.loads((o.ROOT / 'autopilot/originale.json').read_text()); self.assertEqual((len(x), x[0]['videoId'], x[0]['datei']), (1, 'VID1', 'a__VID1.mp4'))
    def test_entwurf(self): o.main(); self.assertIn('--draft', next(c for c in self.calls if c[1] == 'create'))
    def test_fehler_wird_gemeldet_und_nicht_als_gesichert_gefuehrt(self):
        self.kaputt = True; self.assertTrue(o.main()); self.assertFalse((o.ROOT / 'autopilot/originale.json').exists())


if __name__ == '__main__': unittest.main()
