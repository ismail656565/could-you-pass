"""Long V3 – Episode „Flag Quiz: Spot the Missing Symbol – 50 Rounds“ (redaktionelle Fassung).
Erzeugt autopilot/longv3/missing-symbol-50.json (ohne Zeiten); danach voice.py für Stimme + Zeitplan.
Jede Fake-Flagge: Original = Dateiname vor dem ersten '-', Fehler + Fokus aus fake_audit.json (Pixel-Differenz).
Fakten: nur gesicherte (Regierungsseiten/Lexika, Quellen in der Beschreibung)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
AUDIT = json.loads((HERE / 'fake_audit.json').read_text())

L1, L2, L3, L4, L5 = ('LEVEL 1', 'EASY'), ('LEVEL 2', 'MEDIUM'), ('LEVEL 3', 'HARD'), ('LEVEL 4', 'EXPERT'), ('LEVEL 5', 'LEGEND')


def fake_info(fake):
    a = AUDIT[fake.replace('fake/', '')]
    return a['orig'], a['focus']


def single(lv, fake, prompt, options, correct, q, a, fact=None, think=3.5, tag=None):
    orig, focus = fake_info(fake)
    return dict(kind='question', mech='single', level=lv[0], levelName=lv[1], prompt=prompt, flags=[fake], realFlag=orig, focus=focus,
                options=options, correct=correct, think=think, q=q, a=a, fact=fact, tag=tag)


def pair(lv, fake, real_first, name, q, a, fact=None, think=3.0, tag=None, prompt=None):
    orig, focus = fake_info(fake)
    flags = [orig, fake] if real_first else [fake, orig]
    names = [f'REAL {name}', 'FAKE'] if real_first else ['FAKE', f'REAL {name}']
    return dict(kind='question', mech='pair', level=lv[0], levelName=lv[1], prompt=prompt or f'Which **{name.title()}** is real?', flags=flags, names=names,
                correct=0 if real_first else 1, focus=focus, think=think, q=q, a=a, fact=fact, tag=tag)


def grid(lv, flags, names, fake_idx, q, a, prompt='One flag is **missing something**', fact=None, think=5.0):
    orig, focus = fake_info(flags[fake_idx])
    return dict(kind='question', mech='grid', level=lv[0], levelName=lv[1], prompt=prompt, flags=flags, realFlag=orig, focus=focus,
                names=names, correct=fake_idx, think=think, q=q, a=a, fact=fact)


def level(lv, line):
    return dict(kind='level', level=lv[0], levelName=lv[1], line=line)


def check(lv, tiers, line):
    return dict(kind='checkpoint', level=lv[0], tiers=tiers, line=line)


S = [
    # ---------- LEVEL 1 – EASY: was fehlt? (3 Antworten), dann zwei Flaggen ----------
    single(L1, 'fake/tr-detail', 'Something is **missing**. What is it?', ['A SUN', 'A STAR', 'A SECOND MOON'], 1,
           'Something is missing from this flag. Can you spot it?',
           "A star! Turkey's crescent always has a white star beside it. One point if you got it. Fifty flags, five levels. Let's go!",
           "Turks call it 'Ay Yildiz' – moon star", think=3.0),
    level(L1, 'Level one. Warm up those eyes.'),
    single(L1, 'fake/bt', "What's **missing** from Bhutan?", ['A TIGER', 'A LION', 'A DRAGON'], 2,
           'Bhutan. Something big is gone.', 'The dragon! Bhutan calls itself the Land of the Thunder Dragon.', 'The white dragon is called Druk', think=3.0),
    single(L1, 'fake/pg', "What's **missing** here?", ['A BIRD', 'A SUN', 'A SHIELD'], 0,
           'Papua New Guinea. What disappeared?', 'A bird! A golden bird of paradise flies on the red half.', think=3.0),
    single(L1, 'fake/kh', 'Cambodia is **missing** something', ['A CROWN', 'A SUN', 'A TEMPLE'], 2,
           'This one is Cambodia. What belongs in the middle?', "A temple! It's Angkor Wat, drawn right on the flag.", think=3.0),
    single(L1, 'fake/ug', "What's **missing** from Uganda?", ['A CRANE', 'A LION', 'AN EAGLE'], 0,
           'Uganda. Look at the white circle.', 'A crane! The grey crowned crane stands in that circle. Looks easy, right?', 'Grey crowned crane = national bird', think=3.0),
    pair(L1, 'fake/pt', False, 'PORTUGAL', 'New rule. Two flags, only one is complete. Which Portugal is real?',
         'B! The real one has the shield and the golden sphere.', 'The sphere is an old navigation tool'),
    pair(L1, 'fake/ba-detail', True, 'BOSNIA', 'Bosnia and Herzegovina. Left, or right?', 'A! The real flag has a line of white stars.',
         prompt='Which **Bosnia** is real?'),
    pair(L1, 'fake/ph-detail', False, 'PHILIPPINES', 'The Philippines. Which one is complete?', 'B! A golden sun with eight rays, and three stars.',
         '8 rays = the first 8 provinces to revolt'),
    pair(L1, 'fake/mn', True, 'MONGOLIA', 'Mongolia. Which one has everything?', 'A! That golden symbol is called the Soyombo.'),
    pair(L1, 'fake/cy', False, 'CYPRUS', 'Last one in level one. Which Cyprus is real?', 'B! The real flag shows the island itself, in copper.',
         'One of only two national flags with a map'),
    check(L1, [['0–4', 'ROOKIE'], ['5–7', 'EXPLORER'], ['8–9', 'EXPERT'], ['10/10', 'PERFECT']],
          'Level one complete. Count your points. Ten out of ten? Nice start.'),

    # ---------- LEVEL 2 – MEDIUM: Symbol benennen, dann kleinere Lücken ----------
    level(L2, "Level two. Now you have to name what's missing."),
    single(L2, 'fake/lk', "What's **missing** from Sri Lanka?", ['AN ELEPHANT', 'A LION WITH A SWORD', 'A TIGER'], 1,
           'Sri Lanka. The big panel is empty. What belongs there?', "A lion holding a sword! That's why it's called the Lion Flag.", think=4.0),
    single(L2, 'fake/ag-detail', "What's **missing** from Antigua?", ['A STAR', 'A PALM TREE', 'A RISING SUN'], 2,
           "Antigua and Barbuda. What's gone from the black stripe?", 'A rising sun! Gold on black, for the dawn of a new era.', think=4.0),
    single(L2, 'fake/vu', "What's **missing** from Vanuatu?", ["A BOAR'S TUSK", 'A SHELL', 'A FISH'], 0,
           'Vanuatu. Something curly is missing on the left.', "A boar's tusk, with two fern leaves inside it.", think=4.0),
    single(L2, 'fake/sz', "What's **missing** from Eswatini?", ['A DRUM', 'A CROWN', 'A SHIELD AND SPEARS'], 2,
           "Eswatini. What's missing from the middle?", "A warrior's shield, with two spears and a staff.", think=4.0),
    single(L2, 'fake/bf-detail', "What's **missing** from Burkina Faso?", ['A SUN', 'A YELLOW STAR', 'A WHITE STAR'], 1,
           "Burkina Faso. Red on top, green below. What's missing?", 'A yellow star, right in the middle.', think=4.0),
    pair(L2, 'fake/hr-detail', False, 'CROATIA', 'Back to two flags. But now the gaps get smaller. Which Croatia is real?',
         'B! Look at the crown above the checkerboard.', 'The crown is made of 5 small shields', think=3.5),
    pair(L2, 'fake/fj-detail', True, 'FIJI', 'Fiji. Left, or right?', 'A! The real flag has a shield on the blue field.', think=3.5),
    pair(L2, 'fake/me', False, 'MONTENEGRO', 'Montenegro. Which one is complete?', 'B! A golden double-headed eagle, holding a lion shield.', think=3.5),
    pair(L2, 'fake/zm', True, 'ZAMBIA', 'Zambia. Which flag has everything?', 'A! An eagle flies above the stripes.', 'African fish eagle', think=3.5),
    pair(L2, 'fake/cf-detail', False, 'CENTRAL AFRICAN REP.', 'Last one in level two. The Central African Republic.', 'B! There is a yellow star in the corner.',
         think=3.5, prompt='Which **Central African Republic**?'),
    check(L2, [['0–9', 'ROOKIE'], ['10–14', 'EXPLORER'], ['15–19', 'EXPERT'], ['20/20', 'PERFECT']],
          "That's twenty. Still above fifteen? You're doing great."),

    # ---------- LEVEL 3 – HARD: 2×2-Raster + Bonus-Zoom ----------
    level(L3, 'Level three. Four flags at once. Only one is broken.'),
    grid(L3, ['pk', 'fake/mr-detail', 'dz', 'tn'], ['PAKISTAN', 'MAURITANIA', 'ALGERIA', 'TUNISIA'], 1,
         'Four flags. One of them is missing something. Find it.', 'B! Mauritania lost the star above its crescent.'),
    grid(L3, ['ga', 'hu', 'lt', 'fake/az-detail'], ['GABON', 'HUNGARY', 'LITHUANIA', 'AZERBAIJAN'], 3,
         'Next four. Which one is incomplete?', "D! Azerbaijan's crescent needs its eight-pointed star."),
    grid(L3, ['fake/mz-detail', 'tz', 'gy', 'er'], ['MOZAMBIQUE', 'TANZANIA', 'GUYANA', 'ERITREA'], 0,
         'Look at every corner. One flag is broken.', 'A! Mozambique lost its yellow star.'),
    grid(L3, ['la', 'so', 'fake/kz', 'pw'], ['LAOS', 'SOMALIA', 'KAZAKHSTAN', 'PALAU'], 2,
         "Don't rush this one.", 'C! Kazakhstan lost the golden pattern along its edge.', fact='Golden sun + steppe eagle'),
    dict(kind='question', mech='zoom', level=L3[0], levelName=L3[1], tag='BONUS ROUND', prompt='We zoomed in. **Which country?**', flags=['br'],
         focus=[320, 228], zoom=4.2, options=['PORTUGAL', 'BRAZIL', 'ARGENTINA', 'PARAGUAY'], correct=1, think=5.0,
         q='Bonus round! Nothing is missing here. We zoomed in on a real flag. Which country?',
         a='Brazil! The motto on the band means order and progress.', fact="'Ordem e Progresso'"),
    grid(L3, ['jm', 'fake/vc-detail', 'sn', 'gn'], ['JAMAICA', 'ST VINCENT', 'SENEGAL', 'GUINEA'], 1,
         'Back to four flags. One is missing a piece.', 'B! Saint Vincent needs three green diamonds, not two.'),
    grid(L3, ['gh', 'ci', 'et', 'fake/tg-detail'], ['GHANA', 'IVORY COAST', 'ETHIOPIA', 'TOGO'], 3,
         'Which one is incomplete?', "D! Togo's red corner needs a white star."),
    grid(L3, ['co', 'fake/sr-detail', 've', 'ar'], ['COLOMBIA', 'SURINAME', 'VENEZUELA', 'ARGENTINA'], 1,
         'One of these lost something.', "B! Suriname's red stripe needs a yellow star."),
    grid(L3, ['ro', 'td', 'fake/bb', 'be'], ['ROMANIA', 'CHAD', 'BARBADOS', 'BELGIUM'], 2,
         'Four flags. Careful, two of them are almost twins.', 'C! Barbados lost its black trident.', fact='The broken trident = break with the colonial past'),
    grid(L3, ['fake/ss-detail', 'cz', 'ae', 'jo'], ['SOUTH SUDAN', 'CZECHIA', 'UAE', 'JORDAN'], 0,
         'Last one in level three.', 'A! South Sudan lost the gold star on its blue triangle.'),
    check(L3, [['0–14', 'ROOKIE'], ['15–22', 'EXPLORER'], ['23–29', 'EXPERT'], ['30/30', 'PERFECT']],
          "Thirty down. Twenty-three or more? You're an expert."),

    # ---------- LEVEL 4 – EXPERT: zählen, dann Position/Form ----------
    level(L4, 'Level four. Now you have to count. Look closely at the stars.'),
    single(L4, 'fake/hn-detail', 'This flag lost a star. **How many** should it have?', ['FIVE', 'SIX', 'SEVEN'], 0,
           'Honduras lost a star. How many should there be?', 'Five! One for each country of the old Central American federation.', think=5.0),
    single(L4, 'fake/uz-detail', 'Count the stars. **How many** in total?', ['TEN', 'TWELVE', 'FOURTEEN'], 1,
           'Uzbekistan. One star is gone. How many should there be?', 'Twelve! Three rows of stars next to the crescent.', think=5.0),
    single(L4, 'fake/tm-detail', 'A star is gone. **How many** in total?', ['FOUR', 'SIX', 'FIVE'], 2,
           'Turkmenistan. How many stars does the real flag have?', 'Five! One star for each province.', think=5.0),
    single(L4, 'fake/cv-detail', '**How many** stars in the circle?', ['TEN', 'EIGHT', 'TWELVE'], 0,
           'Cape Verde. One star is missing. How many should the circle have?', 'Ten! One for each main island.', think=5.0),
    single(L4, 'fake/gd-detail', '**How many** stars in total?', ['FIVE', 'SIX', 'SEVEN'], 2,
           'Grenada. Count them all, even the one in the middle.', 'Seven! One star for each parish.', think=5.0),
    pair(L4, 'fake/bd-detail', False, 'BANGLADESH', 'New twist. Nothing is missing here. Something moved. Which Bangladesh is real?',
         'B! The disc sits a little toward the pole, so it looks centered when the flag flies.', think=4.0),
    pair(L4, 'fake/vn-detail', True, 'VIETNAM', 'Vietnam. Look at the star.', 'A! The real star has five points, not six.', think=4.0),
    pair(L4, 'fake/ne-small', False, 'NIGER', 'Niger. Look at the orange circle.', 'B! The real circle is bigger.', 'The orange circle = the sun', think=4.0),
    pair(L4, 'fake/sb-detail', True, 'SOLOMON ISLANDS', 'The Solomon Islands. Count the stars.', 'A! Five white stars.', think=4.0,
         prompt='Which **Solomon Islands**?'),
    pair(L4, 'fake/nz-detail', False, 'NEW ZEALAND', 'Last one in level four. New Zealand.', "B! New Zealand's stars are red, with a white border.",
         "Australia's stars are white", think=4.0),
    check(L4, [['0–19', 'ROOKIE'], ['20–29', 'EXPLORER'], ['30–39', 'EXPERT'], ['40/40', 'PERFECT']],
          'Forty done. Only the legend level is left.'),

    # ---------- LEVEL 5 – LEGEND: seltene Flaggen, kleine Details, Finale ----------
    level(L5, 'Welcome to Legend. Rare flags, tiny details, and less time.'),
    pair(L5, 'fake/ke-nospear', True, 'KENYA', 'Kenya. Look behind the shield.', 'A! Two white spears cross behind the shield.', think=3.5),
    pair(L5, 'fake/mw-detail', False, 'MALAWI', "Malawi. What's different?", 'B! The rising sun has thirty-one rays.', think=3.5),
    pair(L5, 'fake/ec-detail', True, 'ECUADOR', 'Ecuador. This one is tough.', 'A! A condor sits on top of the coat of arms.', think=3.5),
    single(L5, 'fake/na-detail', "What's **missing** from Namibia?", ['A STAR', 'A BIRD', 'A SUN'], 2,
           "Namibia. What's missing from the blue corner?", 'A golden sun, with twelve rays.', think=4.0),
    single(L5, 'fake/lr-detail', "What's **missing** from Liberia?", ['A CROSS', 'A STAR', 'AN ANCHOR'], 1,
           'Liberia. What belongs in the blue square?', "A single white star. It's called the Lone Star.", think=4.0),
    pair(L5, 'fake/zw-detail', False, 'ZIMBABWE', 'Zimbabwe. Look at the white triangle.', 'B! The Zimbabwe Bird stands on the red star.', think=3.5),
    pair(L5, 'fake/bz-detail', True, 'BELIZE', 'Belize. Which one is real?', 'A! A green wreath of leaves circles the coat of arms.', think=3.5),
    single(L5, 'fake/dj-detail', "What's **missing** from Djibouti?", ['A WHITE STAR', 'A CRESCENT', 'A RED STAR'], 2,
           "Three to go. Djibouti. What's missing from the white triangle?", 'A red star!', think=4.0),
    single(L5, 'fake/ao-detail', "What's **missing** from Angola?", ['AN EAGLE', 'A GEAR AND MACHETE', 'A SPEAR AND SHIELD'], 1,
           'Angola. What belongs in the middle?', 'A half gear, a machete, and a star.', think=4.0),
    pair(L5, 'fake/dm-detail', False, 'DOMINICA', 'Your final challenge. Make it count. One of these lost a star. Which Dominica is real?',
         'B! Ten green stars, one for each parish, around a Sisserou parrot.', 'Sisserou parrot = national bird', think=6.0, tag='FINAL QUESTION'),
    dict(kind='end', level='WHAT\'S YOUR **FINAL SCORE?**', tiers=[['0–24', 'ROOKIE'], ['25–39', 'EXPLORER'], ['40–49', 'EXPERT'], ['50/50', 'LEGEND']],
         line="What's your final score? Tell me in the comments. And if you want a new kind of challenge, try the next quiz right here."),
]

story = {'id': 'missing-symbol-50-v3', 'brand': 'COULD YOU PASS?', 'totalQuestions': 50, 'voiceSpeed': 1.0, 'segments': [{k: v for k, v in s.items() if v is not None} for s in S]}
qs = [s for s in S if s['kind'] == 'question']
assert len(qs) == 50, len(qs)
countries = [s['realFlag'] if s.get('realFlag') else (s['flags'][0] if s['mech'] == 'zoom' else [f for f in s['flags'] if not f.startswith('fake/')][0]) for s in qs]
assert len(set(countries)) == 50, sorted(c for c in countries if countries.count(c) > 1)
(HERE / 'missing-symbol-50.json').write_text(json.dumps(story, indent=1, ensure_ascii=False))
print('ok', len(qs), 'Fragen')
