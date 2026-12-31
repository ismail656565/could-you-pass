"""Interner Monetization Guard:  python -m unittest tests/test_monetization_guard.py -v

Läuft ohne Netz, ohne YouTube und unabhängig vom Inhalt der echten Warteschlange.
"""
import copy
import datetime as dt
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'autopilot'))
import autopilot as ap  # noqa: E402
from monetization import guard as g, longform, park  # noqa: E402

CREDITS = {'bilder/test.jpg': 'Testbild – Jane Doe (CC BY 4.0)'}
TODAY = dt.date.today().isoformat()


def duel(pairs, title='Flag Quiz #1: Which One Is Poland? 🌍 #shorts', fid='duel-1', say='Left! {n} it is.'):
    return {'id': fid, 'publishAt': '16:00', 'youtube': {'title': title, 'description': 'Comment your score 👇', 'comment': 'How many?'},
            'story': {'type': 'flagduel', 'music': 'longv3/bed.wav', 'rounds': [
                {'target': n.upper(), 'a': {'flag': a, 'name': n}, 'b': {'flag': b, 'name': 'X'}, 'winner': 'a',
                 'lines': {'q': f'Who is {n}?', 'a': say.format(n=n)}} for a, b, n in pairs]}}


A = [('pl', 'id', 'Poland'), ('ie', 'ci', 'Ireland'), ('ro', 'td', 'Romania'), ('nl', 'lu', 'Netherlands')]
B = [('se', 'fi', 'Sweden'), ('it', 'mx', 'Italy'), ('no', 'is', 'Norway'), ('at', 'lv', 'Austria')]


def hist(*items):
    return [g.entry(f'{TODAY}-{it["id"]}', it, TODAY) for it in items]


def check(item, h=()):
    return g.check(item, list(h), g.config(), TODAY, credits=CREDITS)


class Sperren(unittest.TestCase):
    def test_sauberes_quiz_ohne_handlung_ist_erlaubt(self):
        r = check(duel(A))
        self.assertEqual(r['blocks'], [])
        self.assertFalse(any('handlung' in w.lower() for w in r['warnings']))

    def test_unbelegte_statistiken(self):
        for t in ('90% Get #1 Wrong 😏 #shorts', 'Only 1 in 10 Get This #shorts', 'Is This Japan? Most Say Yes', 'Most People Get It Wrong',
                  '4 Questions Almost Everyone Gets Wrong', 'Only Geniuses Get 6/6', 'Your IQ Is Above Average If You Get 30+ Right',
                  'Test Your IQ: 12 Riddles', 'Your Memory Is Excellent'):
            self.assertTrue(any(b.startswith('Statistik') for b in check(duel(A, title=t))['blocks']), t)

    def test_statistik_in_sprechtext_hook_beschreibung(self):
        for put in (lambda i: i['story'].update(hookLine='Only one in ten adults get this right.'), lambda i: i['story'].update(hook={'text': '99% FAIL'}),
                    lambda i: i['youtube'].update(description='Most adults miss number four.')):
            it = duel(A)
            put(it)
            self.assertTrue(check(it)['blocks'])

    def test_belegte_statistik_und_harmlose_titel(self):
        it = duel(A, title='Most People Get It Wrong #shorts')
        it['evidence'] = {'claims': [{'text': 'Most people get it wrong', 'source': 'https://example.org/umfrage'}]}
        self.assertEqual(check(it)['blocks'], [])
        it['evidence']['claims'][0]['source'] = 'weiß ich'
        self.assertTrue(check(it)['blocks'])
        for t in ('Can You Get 4/4? #shorts', 'Only Flag Experts Get 4/4', 'One in 2017, One in 2020', '8 Flags, 3 Seconds'):
            self.assertEqual(check(duel(A, title=t))['blocks'], [], t)

    def test_flagstory_szenen_text_und_rechte(self):
        it = {'id': 'fs-1', 'publishAt': '16:00', 'youtube': {'title': 'This Flag Has Two Different Sides #shorts', 'description': 'x', 'comment': 'y'},
              'story': {'type': 'flagstory', 'music': 'longv3/bed3.wav', 'beats': [
                  {'text': 'This flag has two sides.', 'state': {'flag': 'story/py-front', 'back': 'flags/story/py-back.svg'}},
                  {'text': 'What is on the back?', 'question': True, 'state': {'flag': 'story/py-front', 'side': 'front'}}]}}
        self.assertEqual(check(it)['blocks'], [])
        self.assertIn('flagstory::story/py-front:front', g.tasks(it))
        it['story']['beats'][0]['text'] = 'Most people get this wrong.'
        self.assertTrue(any(b.startswith('Statistik') for b in check(it)['blocks']))
        it['story']['beats'][0]['text'] = 'Fine.'
        it['story']['beats'][0]['state']['back'] = 'flags/story/unbekannt.svg'
        self.assertTrue(check(it)['blocks'])

    def test_prozent_als_fakt_im_sprechtext_erlaubt(self):
        self.assertEqual(check(duel(A, say='{n}! Forests cover 73 percent of it.'))['blocks'], [])

    def test_ungeklaerte_rechte(self):
        for ch in ({'music': 'sfx/unbekannt.wav'}, {'music': 'sfx/brain-pulse.wav'}, {'music': 'sfx/music-tension.wav'}, {'clip': 'broll/x-1.mp4'}, {'pic': 'bilder/fremd.jpg'},
                   {'pic': 'irgendwo.png'}, {'pic': 'https://example.org/foto.jpg'}, {'layout': 'stick'}):
            it = duel(A)
            it['story'].update(ch)
            self.assertTrue(any(b.startswith('Rechte') for b in check(it)['blocks']), ch)
        it = duel(A)
        it['tts'] = 'elevenlabs'
        self.assertTrue(check(it)['blocks'])
        it = duel(A)
        it['story']['rounds'][0]['broll'] = 'forest'
        self.assertTrue(check(it)['blocks'])

    def test_bild_mit_nachweis(self):
        it = duel(A)
        it['story']['image'] = 'bilder/test.jpg'
        self.assertTrue(check(it)['blocks'])
        it['youtube']['description'] += '\n' + CREDITS['bilder/test.jpg']
        self.assertEqual(check(it)['blocks'], [])

    def test_eindeutige_duplikate(self):
        alt = duel(A)
        gleich = duel(list(reversed(A)), title='Neuer Titel, andere Farben 🎨', fid='duel-2', say='Left, this is {n} again!')
        self.assertTrue(any('Aufgaben' in b for b in check(gleich, hist(alt))['blocks']))
        self.assertTrue(any('Titel' in b for b in check(duel(B, fid='duel-3'), hist(alt))['blocks']))
        self.assertTrue(any('Folgen-ID' in b for b in check(duel(B, title='Anders'), hist(alt))['blocks']))
        hoch = duel(B, title='Anders', fid='x')
        hoch['uploaded'] = {'videoId': 'abc'}
        self.assertTrue(check(hoch)['blocks'])

    def test_vergleichsquiz_gleiche_frage_andere_laender(self):
        def vs(fid, ans, c):
            return {'id': fid, 'youtube': {'title': f'More people? {fid}'}, 'story': {'type': 'quiz', 'questions': [{'q': 'Which has **more people**?', 'answers': ans, 'correct': c}]}}
        h = hist(vs('a', ['Spain', 'Japan'], 1))
        self.assertEqual(check(vs('b', ['Peru', 'Chile'], 0), h)['blocks'], [])
        self.assertTrue(check(vs('c', ['Japan', 'Spain'], 0), h)['blocks'])

    def test_fehler_in_sperrpruefung_heisst_nicht_veroeffentlichen(self):
        with mock.patch.object(g, 'rights_problems', side_effect=RuntimeError('kaputt')):
            self.assertEqual(check(duel(A))['status'], g.BLOCK)
        for kaputt in ({}, {'story': None}, {'story': {}, 'youtube': {}}, []):
            self.assertEqual(check(kaputt)['status'], g.BLOCK)


class Warnwerte(unittest.TestCase):
    def test_warnwerte_sperren_nie(self):
        """Selbst extreme Werte (gleicher Look, fast gleicher Text, 3 von 4 Aufgaben alt) sperren nicht"""
        h = hist(*[duel(A, title=f'T{i}', fid=f'd{i}') for i in range(12)])
        r = check(duel(A[:3] + B[:1], title='Neu', fid='neu'), h)
        self.assertEqual(r['blocks'], [])
        self.assertEqual(r['status'], g.WARN)
        t = ' '.join(r['warnings'])
        for wort in ('Textähnlichkeit', 'Aufgaben', 'Look', 'Auflösungen'):
            self.assertIn(wort, t)

    def test_auch_mit_geaendertem_modus_keine_sperre(self):
        cfg = {**g.config(), 'mode': 'enforce'}
        h = hist(*[duel(A, title=f'T{i}', fid=f'd{i}') for i in range(12)])
        self.assertEqual(g.check(duel(A[:3] + B[:1], title='Neu', fid='neu'), h, cfg, TODAY, credits=CREDITS)['blocks'], [])

    def test_fehler_bei_warnwerten_haelt_nichts_auf(self):
        with mock.patch.object(g, 'warnings', side_effect=RuntimeError('kaputt')):
            self.assertEqual(check(duel(A))['blocks'], [])

    def test_laendertausch_wird_erkannt(self):
        r = check(duel(B, title='Neu', fid='neu'), hist(duel(A)))
        self.assertGreaterEqual(r['metrics']['textaehnlichkeit'], 0.9)
        self.assertEqual(r['blocks'], [])

    def test_besitzer_short_der_letzten_7_tage_nur_hinweis(self):
        """Plan 30.12.: Thema eines Besitzer-Shorts (Hand-Upload) ≤ 7 T → Hinweis, nie Sperre; älter → still"""
        def hand(title, days):
            e = g.entry('Video abc', {'youtube': {'title': title}}, (dt.date.today() - dt.timedelta(days=days)).isoformat())
            e['look'] = 'hand-upload'
            return e
        item = duel(A, title='Which Flag Belongs to Poland? #shorts', fid='neu')
        r = check(item, [hand('Poland Moved Its Border West 🧭 #shorts', 2)])
        self.assertEqual(r['blocks'], [])
        self.assertTrue(any('Besitzer-Short' in w and 'poland' in w for w in r['warnings']))
        r = check(item, [hand('Poland Moved Its Border West 🧭 #shorts', 9)])
        self.assertFalse(any('Besitzer-Short' in w for w in r['warnings']))
        r = check(item, [hand('Everyone Blamed Russia #shorts', 1)])
        self.assertFalse(any('Besitzer-Short' in w for w in r['warnings']))

    def test_keine_youtube_freigabe_behauptet(self):
        r = check(duel(A))
        self.assertIn('Keine Freigabe', r['disclaimer'])
        for s in (g.OK, g.WARN, g.BLOCK):
            self.assertNotRegex(s.lower(), 'freigegeben|approved|monetarisierbar|pass')


class Konfiguration(unittest.TestCase):
    def test_vorgaben_des_besitzers(self):
        c = g.config()
        self.assertEqual(c['mode'], 'observe')
        self.assertLessEqual(c['shortsPerDayMax'], 2)
        self.assertIs(c['fallbackGenerator'], False)
        self.assertIs(c['modifyPublishedVideos'], False)
        self.assertEqual(c['longform']['targetPerWeek'], 1)
        self.assertEqual(ap.PER_DAY['short'], c['shortsPerDayMax'])
        self.assertEqual(ap.SHORT_SLOTS, c['shortSlots'])

    def test_belegte_assets_haben_quelle(self):
        for a in g.load('assets.json')['assets']:
            if a['status'] == 'belegt':
                self.assertTrue(a['source'] and a['license'], a)

    def test_ersatzgenerator_aus(self):
        import generate_queue
        self.assertFalse(generate_queue.enabled())
        self.assertNotIn('generate_queue.py\n', ''.join(l for l in (ROOT / '.github/workflows/autopilot.yml').read_text(encoding='utf-8').splitlines(True) if 'run:' in l))


class Longfilme(unittest.TestCase):
    GUT = {'targetPerWeek': 1, 'automaticProduction': True, 'engineTestPassed': True, 'engineTestEvidence': 'Lauf 1', 'ownerApprovedAt': '2027-01-01'}

    def test_erst_nach_test_und_freigabe(self):
        with tempfile.TemporaryDirectory() as t:
            self.assertTrue(longform.allowed(TODAY, t, self.GUT)[0])
            for k, v in (('automaticProduction', False), ('engineTestPassed', False), ('engineTestEvidence', ''), ('ownerApprovedAt', '')):
                self.assertFalse(longform.allowed(TODAY, t, {**self.GUT, k: v})[0], k)
            (Path(t) / 'x.json').write_text(json.dumps({'story': {'format': 'long'}, 'uploaded': {'at': TODAY + 'T08:00'}}))
            self.assertFalse(longform.allowed(TODAY, t, self.GUT)[0])


class Parken(unittest.TestCase):
    def test_hin_und_zurueck_bytegleich(self):
        with tempfile.TemporaryDirectory() as t:
            q = Path(t)
            (q / '2030-01-01-a.json').write_bytes('{"ä": 1}\n'.encode())
            vorher = park.sha(q / '2030-01-01-a.json')
            park.park(['2030-01-01-a.json'], 'Test', q)
            self.assertEqual(list(q.glob('*.json')), [])
            self.assertEqual(park.sha(park.restore('2030-01-01-a.json', q)), vorher)
            with self.assertRaises(FileNotFoundError):
                park.restore('2030-01-01-a.json', q)

    def test_vergangenes_datum_braucht_neues(self):
        with tempfile.TemporaryDirectory() as t:
            q = Path(t)
            (q / '2020-01-01-a.json').write_text('{}')
            park.park(['2020-01-01-a.json'], 'Test', q)
            with self.assertRaises(ValueError):
                park.restore('2020-01-01-a.json', q)
            self.assertEqual(park.restore('2020-01-01-a.json', q, date='2030-02-03').name, '2030-02-03-a.json')


class Produktion(unittest.TestCase):
    """echter Ablauf produce() → produce_one(), nur Vertonung/Render/Upload ersetzt"""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        t = Path(self.tmp.name)
        for d in ('queue/done', 'stories', 'out', 'public/audio'):
            (t / d).mkdir(parents=True)
        self.q, self.uploads, self.renders = t / 'queue', [], []

        def fake_run(cmd, **k):
            if 'scripts/render.mjs' in cmd:
                self.renders.append(cmd[-1])
                (t / 'out' / (Path(cmd[-1]).stem + '.mp4')).write_bytes(b'x')
            return mock.Mock(returncode=0, stdout='', stderr='')

        def fake_upload(item, mp4):
            self.uploads.append(item['id'])
            return 'VID' + item['id']
        voice = mock.Mock(main=lambda *a, **k: None)
        real = g.check
        for p in (mock.patch.multiple(ap, ROOT=t, QUEUE=self.q, DONE=self.q / 'done', FAILED=self.q / 'failed', REVIEW=self.q / 'review', LOG=t / 'log.txt',
                                      upload=fake_upload, qa_check=lambda *a: {}, yt=mock.Mock(side_effect=AssertionError('YouTube darf nicht aufgerufen werden'))),
                  mock.patch.object(ap.subprocess, 'run', fake_run), mock.patch.dict(sys.modules, {'atlas_voice': voice}),
                  mock.patch.dict('os.environ', {'TIKTOK_MODE': 'off'}), mock.patch.object(g, 'LEDGER', t / 'ledger.jsonl'),
                  mock.patch.object(g, 'history', lambda done=None, with_titles=True, _h=g.history: _h(done, False)),
                  mock.patch.object(g, 'check', lambda i, h=None, *a, **k: real(i, h, credits=CREDITS))):
            p.start()
            self.addCleanup(p.stop)
        self.addCleanup(self.tmp.cleanup)

    def put(self, name, item):
        (self.q / f'{TODAY}-{name}.json').write_text(json.dumps(item), encoding='utf-8')

    PAIRS = [('pl', 'id', 'Poland'), ('ie', 'ci', 'Ireland'), ('ro', 'td', 'Romania'), ('nl', 'lu', 'Netherlands'), ('se', 'fi', 'Sweden'), ('it', 'mx', 'Italy'), ('no', 'is', 'Norway'), ('at', 'lv', 'Austria')]

    def ep(self, i, **k):
        return duel(self.PAIRS[2 * i:2 * i + 2], title=f'Folge {i}', fid=f'f{i}', **k)

    def test_hoechstens_ein_quiz_short_auch_mit_force(self):
        for i in range(4):
            self.put(f'f{i}', {**self.ep(i), 'force': True})
        ap.produce()
        ap.produce()
        self.assertEqual(self.uploads, ['f0'])  # Besitzer 26.12.2026: ein Quiz pro Tag
        self.assertEqual(len(list(self.q.glob('*.json'))), 3)

    def test_gesperrte_folge_wird_zurueckgelegt_und_naechste_rueckt_nach(self):
        self.put('a', {**self.ep(0), 'youtube': {'title': '90% Get This Wrong'}})
        self.put('b', self.ep(1))
        ap.produce()
        self.assertEqual(self.uploads, ['f1'])
        self.assertEqual(self.renders, ['stories/f1.json'])
        r = json.loads((self.q / 'review' / f'{TODAY}-a.json').read_text(encoding='utf-8'))
        self.assertTrue(r['guard']['blocks'])
        self.assertFalse((self.q / 'failed').exists())

    def test_alles_gesperrt_oder_leer_ist_kein_fehler(self):
        ap.produce()
        self.put('a', {**self.ep(0), 'tts': 'elevenlabs'})
        ap.produce()
        self.assertEqual(self.uploads, [])

    def test_zweite_pruefung_vor_upload(self):
        """kommt erst beim Produzieren ein ungeklärter Clip dazu, wird nicht hochgeladen"""
        def add(p, *_):
            s = json.loads(Path(p).read_text(encoding='utf-8'))
            s['clip'] = 'broll/fremd.mp4'
            Path(p).write_text(json.dumps(s), encoding='utf-8')
        self.put('a', self.ep(0))
        with mock.patch.dict(sys.modules, {'atlas_voice': mock.Mock(main=add)}):
            ap.produce()
        self.assertEqual((self.uploads, len(self.renders)), ([], 1))
        self.assertTrue((self.q / 'review' / f'{TODAY}-a.json').exists())

    def test_long_bleibt_liegen(self):
        it = self.ep(0)
        it['story']['format'] = 'long'
        self.put('long', it)
        ap.produce()
        self.assertEqual(self.uploads, [])
        self.assertEqual(len(list(self.q.glob('*.json'))), 1)

    def test_warnwerte_halten_produktion_nicht_auf(self):
        self.put('a', self.ep(0, say='{n}.'))
        ap.produce()
        self.assertEqual(self.uploads, ['f0'])

    def test_veroeffentlichte_videos_bleiben_unveraendert(self):
        (self.q / 'done' / 'x.json').write_text(json.dumps({'id': 'x', 'thumbTest': {'order': ['A'], 'done': False}, 'uploaded': {'videoId': 'v', 'at': TODAY}, 'story': {}}))
        ap.thumb_rotate()
        ap.retitle_pending()
        with mock.patch.object(sys, 'argv', ['autopilot.py', 'private', 'v']):
            ap.main()  # yt() würde den Test abbrechen

    def test_nebenkanaele_laufen_nicht_durch_den_guard(self):
        import inspect
        self.assertNotIn('guard', inspect.getsource(sys.modules['autopilot'].qa_check))
        for f in ('autopilot/wildlytrue.py', 'studio/produce.py', 'perceptlab/publish.py'):
            self.assertNotIn('monetization', (ROOT / f).read_text(encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()
