"""Vertrag zwischen den Repos:  python -m unittest tests/test_countryball_uebergabe.py"""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'autopilot' / 'countryball'))
import uebergabe as u  # noqa: E402

ANG = {'titel': 'Countryballs vs. the Test Pattern Machine', 'beschreibung': 'Test.', 'kern': 'Ein Testbild wird lebendig und verwechselt alle Figuren', 'drehbuch': ['Who turned on the colours?'],
       'ton': [], 'stimmen': [], 'material': [{'was': 'Testbild', 'quelle': 'mit ffmpeg erzeugt', 'lizenz': 'eigenes Werk'}], 'realistischeKI': False}


@unittest.skipUnless(shutil.which('ffmpeg'), 'ffmpeg fehlt')
class Uebergabe(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.t = Path(t.name)
        self.repo = self.t / 'privat'
        self.repo.mkdir()
        for c in (['init', '-q'], ['commit', '-q', '--allow-empty', '-m', 'x']):
            subprocess.run(['git', '-C', str(self.repo), '-c', 'user.name=x', '-c', 'user.email=x@example.org', *c], check=True, capture_output=True)
        self.film = self.t / 'Test Film.mp4'
        subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'testsrc2=s=1920x1080:r=30:d=6', '-f', 'lavfi', '-i', 'sine=f=300:d=6,volume=2.4',
                        '-pix_fmt', 'yuv420p', '-preset', 'ultrafast', '-c:a', 'aac', str(self.film)], check=True)
        self.film.with_suffix('.preflight.json').write_text(json.dumps(ANG), encoding='utf-8')
        self.p = self.t / 'paket'

    def paket(self, **k):
        return u.bauen(self.film, self.p, repo=self.repo, **k)

    def aendern(self, **k):
        f = self.p / 'uebergabe.json'
        f.write_text(json.dumps({**json.loads(f.read_text()), **k}))

    def test_gutes_paket(self):
        m = self.paket()
        self.assertEqual((m['id'], m['freigabe'], len(m['commit'])), ('test-film', 'offen', 40))
        r = u.pruefen(self.p)
        self.assertNotEqual(r['ergebnis'], 'STOPP', r['gruende'])

    def test_veraendert_oder_zusatzdatei(self):
        self.paket()
        (self.p / 'angaben.json').write_text('{}')
        self.assertTrue(any('verändert' in x for x in u.struktur(self.p)[0]))
        (self.p / 'engine.js').write_text('geheim')
        self.assertTrue(any('nicht angemeldete' in x for x in u.struktur(self.p)[0]))

    def test_manifest_wird_streng_geprueft(self):
        self.paket()
        gut = (self.p / 'uebergabe.json').read_text()
        for k in ({'freigabe': 'erteilt'}, {'vertrag': 2}, {'quelle': 'jemand/anders'}, {'commit': 'main'}, {'id': '../x'}, {'zusatz': 1}, {'dateien': {'../../.env': {}}}):
            (self.p / 'uebergabe.json').write_text(gut)
            self.aendern(**k)
            self.assertEqual(u.pruefen(self.p)['ergebnis'], 'STOPP', k)

    def test_verknuepfung_und_falsches_format(self):
        self.paket(fmt='short')
        self.assertTrue(any('angemeldet als short' in x or 'Hochformat' in x for x in u.pruefen(self.p)['gruende']))
        (self.p / 'film.mp4').unlink()
        (self.p / 'film.mp4').symlink_to(self.film)
        self.assertEqual(u.pruefen(self.p)['ergebnis'], 'STOPP')

    def test_ungeklaerte_musik_stoppt(self):
        self.film.with_suffix('.preflight.json').write_text(json.dumps({**ANG, 'ton': [{'datei': 'sfx/music-tension.wav'}]}))
        self.paket()
        self.assertEqual(u.pruefen(self.p)['ergebnis'], 'STOPP')

    def test_nur_aus_gespeichertem_stand(self):
        (self.repo / 'neu.txt').write_text('x')
        with self.assertRaises(ValueError):
            self.paket()

    def test_kein_upload_im_code(self):
        s = (ROOT / 'autopilot/countryball/uebergabe.py').read_text(encoding='utf-8')
        for w in ('googleapiclient', 'videos()', 'import autopilot', 'requests', 'urllib'):
            self.assertNotIn(w, s)


if __name__ == '__main__':
    unittest.main()
