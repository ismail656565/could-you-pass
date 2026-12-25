"""Audio-Lizenzdatenbank und Preflight:  python -m unittest tests/test_audio_preflight.py -v"""
import copy
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'autopilot' / 'monetization'))
import audio_db as a  # noqa: E402
import preflight as p  # noqa: E402

GUT = {'titel': 'Countryballs vs. the Lost Luggage', 'beschreibung': 'A new story.', 'kern': 'Alle Koffer sind vertauscht und jeder trägt die falschen Sachen',
       'drehbuch': ['Whose hat is this?', 'It bites!'], 'ton': [{'datei': 'longv3/bed2.wav'}], 'stimmen': [{'name': 'Kokoro-82M', 'quelle': 'https://huggingface.co/hexgrad/Kokoro-82M', 'lizenz': 'Apache-2.0'}],
       'material': [{'was': 'Figuren', 'quelle': 'eigene Zeichnung', 'lizenz': 'eigenes Werk'}], 'realistischeKI': False}


def meta(**k):
    return {**copy.deepcopy(GUT), **k}


def stops(l):
    return [t for lv, t in l if lv == p.STOP]


class Datenbank(unittest.TestCase):
    def test_vollstaendig_und_unveraendert(self):
        self.assertEqual(a.check(), [])

    def test_ungeklaertes_gesperrt_belegtes_erlaubt(self):
        for f in ('sfx/music-tension.wav', 'sfx/duel-tick.wav', 'sfx/brain-pulse.wav', 'sfx/gibt-es-nicht.wav'):
            self.assertTrue(a.problem(f), f)
        self.assertIsNone(a.problem('longv3/bed.wav'))

    def test_veraenderte_datei_faellt_auf(self):
        with tempfile.TemporaryDirectory() as t:
            (Path(t) / 'longv3').mkdir()
            (Path(t) / 'longv3/bed.wav').write_bytes(b'anders')
            self.assertIn('verändert', a.problem('longv3/bed.wav', t))

    def test_renderer_nutzen_nur_belegte_klaenge(self):
        """jeder Klang, den ein Renderer von COULD YOU PASS? fest eingebaut hat, muss belegt sein"""
        skip = ('WildlyTrue', 'Energy', 'Mascot', 'WhatIf', 'ShadowRule')  # andere Kanäle bzw. kein hörbarer Ton
        for f in (ROOT / 'src').rglob('*.tsx'):
            if any(x in f.name for x in skip):
                continue
            for s in re.findall(r"['\"]((?:sfx|longv3)/[\w/.-]+\.(?:wav|mp3))['\"]", f.read_text(encoding='utf-8')):
                self.assertIsNone(a.problem(s), f'{f.name}: {s}')

    def test_freesound_eintrag(self):
        with tempfile.TemporaryDirectory() as t:
            t = Path(t)
            (t / 'pub/sfx/freesound').mkdir(parents=True)
            f = t / 'pub/sfx/freesound/tuer.wav'
            f.write_bytes(b'RIFF')
            db = t / 'db.json'
            shutil.copy(a.DB, db)
            k = dict(kind='Effekt', author='Jane', pub=t / 'pub', path=db)
            for lic, src in (('CC-BY-NC-4.0', 'https://freesound.org/people/Jane/sounds/1/'), ('CC0-1.0', 'https://freesound.org/search/?q=door'), ('CC0-1.0', 'kenn ich')):
                with self.assertRaises(ValueError):
                    a.add(f, license=lic, source=src, **k)
            a.add(f, license='CC-BY-4.0', source='https://freesound.org/people/Jane/sounds/1/', **k)
            self.assertIsNone(a.problem('sfx/freesound/tuer.wav', t / 'pub', a.load(db)))
            self.assertIn('Jane', a.credit_needed('sfx/freesound/tuer.wav', a.load(db)))


class Angaben(unittest.TestCase):
    def test_gute_angaben(self):
        self.assertEqual(p.rights(meta()), [])
        self.assertEqual(p.originality(meta(), ROOT, [])[0], [])

    def test_leere_vorlage_stoppt(self):
        self.assertGreaterEqual(len(stops(p.rights(p.VORLAGE))), 3)  # Ton, Stimmen, Material
        self.assertTrue(stops(p.originality(p.VORLAGE, ROOT, [])[0]))

    def test_tonrechte(self):
        for t in ([{'datei': 'sfx/music-tension.wav'}], [{'quelle': 'https://youtube.com/x', 'lizenz': ''}], [{'quelle': 'https://freesound.org/people/J/sounds/1/', 'urheber': 'J', 'lizenz': 'CC-BY-NC-4.0'}],
                  [{'quelle': 'https://freesound.org/people/Jo/sounds/1/', 'urheber': 'Jo', 'lizenz': 'CC-BY-4.0'}], [{'lizenz': 'eigenes Werk'}]):
            self.assertTrue(stops(p.rights(meta(ton=t))), t)
        self.assertEqual(p.rights(meta(ton=[])), [])
        self.assertEqual(p.rights(meta(ton=[{'quelle': 'https://freesound.org/people/J/sounds/1/', 'urheber': 'J', 'lizenz': 'CC0-1.0'}])), [])

    def test_statistik_und_doppelter_titel(self):
        self.assertTrue(stops(p.originality(meta(titel='90% Fail This'), ROOT, [])[0]))
        h = [p.guard.entry('alt', {'youtube': {'title': GUT['titel']}, 'story': {}})]
        self.assertTrue(stops(p.originality(meta(), ROOT, h)[0]))

    def test_hinweise_stoppen_nicht(self):
        self.assertEqual(stops(p.originality(meta(kern='', drehbuch=[]), ROOT, [])[0]), [])


@unittest.skipUnless(shutil.which('ffmpeg'), 'ffmpeg fehlt')
class Technik(unittest.TestCase):
    def video(self, t, v='testsrc2=s=1080x1920:r=30:d=8', au='sine=f=300:d=8,volume=0.6', *x):
        f = Path(t) / 'v.mp4'
        cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', v] + (['-f', 'lavfi', '-i', au] if au else []) + ['-pix_fmt', 'yuv420p', '-preset', 'ultrafast', '-shortest', *x, str(f)]
        subprocess.run(cmd, check=True)
        return f

    def test_technik(self):
        with tempfile.TemporaryDirectory() as t:
            r, m = p.tech(self.video(t))
            self.assertEqual(stops(r), [])
            self.assertEqual((m['art'], m['bild']), ('short', '1080x1920'))
            self.assertIn('keine Tonspur', stops(p.tech(self.video(t, au=None))[0]))
            self.assertIn('Tonspur ist stumm', stops(p.tech(self.video(t, au='anullsrc=d=8'))[0]))
            r, _ = p.tech(self.video(t, v='color=black:s=640x360:r=30:d=8'))
            self.assertTrue({'Auflösung 640x360, empfohlen 1080p', 'Video beginnt mit schwarzem Bild'} <= {x for _, x in r})
            f = Path(t) / 'kaputt.mp4'
            f.write_bytes(b'nix')
            self.assertTrue(stops(p.tech(f)[0]))

    def test_ablauf_mit_bericht(self):
        with tempfile.TemporaryDirectory() as t:
            f = self.video(t)
            vorher = a.sha(f)
            self.assertEqual(p.main([str(f)]), 2)  # legt den Fragebogen an
            self.assertEqual(p.main([str(f)]), 1)  # leer = STOPP
            f.with_suffix('.preflight.json').write_text(json.dumps(meta()), encoding='utf-8')
            self.assertIn(p.main([str(f)]), (0, 2))
            self.assertIn('Keine Freigabe', f.with_suffix('.preflight.md').read_text(encoding='utf-8'))
            self.assertEqual(a.sha(f), vorher)


if __name__ == '__main__':
    unittest.main()
