# Plan – 2026-11-29 (So, 1. Advent)

Kanal **135 Abos** (Besitzer-Screenshot 29.11. 01:24; report.json 28.11. 18:44: 129) – **+74 in ≈2 Tagen**, 48 h **32.771 Views** (≈16k/Tag = 50 % des 3-Mio-Tempos). Live-Quote ≈ 74 Abos / ≈30k neue Views ≈ **2,4/1.000** (Ziel 2,0 erreicht); Analytics gesamt (Verzug) 60 / 44.249 = 1,36.
Top: Missing Symbol #1 8.896 (report) / 10,2k (Screenshot) · Flag Duel #6 5.729 · #4 4.547 · #5 3.454. Schwächer: Missing Symbol #2 (Uganda) 1.223 n. ≈8 h (#1 hatte 2.334) · Flag Blitz #1 (Long) **4 Views n. ≈6 h**.
Kommentare: 64 (21 T), **9 offen → 4 beantwortet**, 2 Kauderwelsch + 3 Eigen-Kommentare (@WildlyTrue65) übersprungen. Kein Faktenfehler.
**Wichtigste Änderung:** Die Nachträge 2+3 vom 28.11. wurden NICHT umgesetzt (kein Upside-Down-/Language-File, Missing Symbol #4/#5 nicht schwerer, keine LEGEND-think 1.8) → heute 14:00 wäre leer. Produktion muss das zuerst nachholen (siehe unten). Ziel-Leiter: 300 Abos bis 31.12., 3 Mio. Shorts-Views/90 T.

## TECHNIK-PROBLEM
1. **14:00-Labor-Slot ohne Queue-Dateien** für 29.11./30.11./1.12. (upside-down-1/-2, guess-language-1 fehlen). Ohne Datei bleibt 14:00 leer (gewollt seit Fix 28.11. 19:45) → heute 1 Short weniger. Fix = Produktion legt die Dateien heute 07:07 an (Pflicht 1–3).
2. **Nachtrag 2 nicht umgesetzt:** alle Flaggen-Queue-Dateien haben nur globales `think 2.6`, keine `round.think`; keine `fake/*-detail.svg`, keine `fake/*-flip.svg`. Code (atlas_voice.py Z. 59) unterstützt `round.think` bereits → nur Daten fehlen.
3. Flag Blitz #1 (Long, 28.11. 14:00) 4 Views n. ≈6 h – Status/Sichtbarkeit beim nächsten Analytics-Lauf prüfen (öffentlich? in Playlist?). Wenn öffentlich: echtes Long-Problem (s. Diagnose), kein Code-Fehler.
4. vidIQ: nur noch 4 Credits (Outliers kostet 5) → heute keine vidIQ-Daten. Konkurrenz aus competitors.md (Action-Lauf 28.11.).
5. Bekannt, unkritisch: CTR per API HttpError 400; Log-Zähler „unbeantwortet“ zählt bis zum nächsten Abruf weiter.

## Zuschauer
- Beantwortet (replies.json jetzt 38): @preciousmeek6483 4/4 · @bernadinebanda4720 4/4 (Real or Fake #4) · @kabasaloubaidy9870 „Allllll“ · @PaeSutira-z7n „Hard?????“ (Nachfrage auf unsere Antwort).
- Übersprungen: @AxelElvano-o9i + @michaeltomassi5202 (Kauderwelsch); @WildlyTrue65 ×3 = unser eigener Schwesterkanal, keine Antwort (würde nach Selbstgespräch aussehen).
- FEHLER-HINWEIS: nur der alte (@s_1keb, Mercator, 25.11. beantwortet) – kein neuer Fehler.
- Scores: 11 gemeldet in comments.md-Tabelle, **alle 4/4** → Schwierigkeit weiterhin zu niedrig. Der Besitzer-Hinweis „Missing Symbol zu leicht“ ist bestätigt → schwerere Runden haben Vorrang vor neuen Serien.
- Wünsche: **Kazakhstan → Real or Fake #6 Mo 30.11. (versprochen, Pflicht)** · Science → Long Di 1.12. (in Queue) · Art/Klassik → Backlog.

## Diagnose (Videos ≥ 3 T unter Format-Median; Flaggen-Short-Median ≈ 3.450)
| Video | Views | Ursache | Fix |
|---|---|---|---|
| Real or Fake #2 (26.11.) | 2.044 | generischer Titel „Can You Spot All 4?“, grobe Fakes | erledigt: ab #4 Land im Titel (#4 USA 1,4k n. 4 h 24, 85 % angesehen) |
| Real or Fake #3 (27.11., 2 T) | 1.581 | gleicher generischer Titel | dto. |
| Missing Symbol #2 Uganda (28.11., < 1 T) | 1.223 n. 8 h (#1: 2.334) | 4/4 für fast alle = kein Rewatch; Uganda/Barbados/Zypern/Malta ohne Symbol sofort erkennbar | Nachtrag 2 jetzt umsetzen: ab MEDIUM nur 1 Detail ändern + think 2.3/2.0/1.8 |
| Christmas-Long (26.11.) | 57 | Text-Long, 50 Fragen ohne Bild, Thema Dutzendware | keine Text-Longs mehr; Christmas #2 nur mit Bild pro Frage |
| Flag Blitz #1 Long (28.11., < 1 T) | 4 | Long-Publikum fehlt komplett (Shorts-Zuschauer wechseln nicht); Titel „Guess the Flag in 3 Seconds“ ist stark umkämpft | Verdict 01.12.; wenn < 150 → Longs nur noch als Suchthemen mit Kanalname-Match (Citizenship-Test) |
- **KPI Abos/1.000 (Analytics, Verzug):** Flag Duel #1–#3 ≈ 4,4 · alte Text-Shorts ≈ 0,6 · Karten-VS 0,25 (eingestellt) · Longs ≈ 0 (zu wenige Views) · gesamt 1,36; **live ≈ 2,4** (Flaggen-Serien tragen fast alles). Kein laufendes Format unter 0,5 nach ≥ 5 Videos.

## Konkurrenz-Gewinner heute (competitors.md 28.11., letzte 30 T; vidIQ ohne Credits)
| # | Video (Kanal, Abos) | Views / × | Länge | Muster | → Slot |
|---|---|---|---|---|---|
| 1 | „Name the script“ (Chauncey Asks, 11,6k, 24.11.) | 1,1 Mio / 14,7× | 2:58 | Schrift/Skript erkennen, 1 Bild pro Frage | bestätigt **Guess the Language #1** (Schrift-Duell) 1.12. 14:00 |
| 2 | „Smarty pants“ (Your.bummy.quizzes, 3,9k, 23.11.) | 634k / 16,9× | 1:05 | Schulheft-/Prüfungslook | bestätigt exam-Look Science-Long 1.12. |
| 3 | „Name the artist by the album cover“ (Chauncey Asks, 04.11.) | 948k / 12,6× | 1:37 | „Name X by Y“ – erkennen an einem Detail | Muster für Missing Symbol „ein Detail fehlt“ (härtere Runden) |
| 4 | „First To Connect The Words Wins 🚨“ (Studio Seven, 1,5k, 14.11.) | 101k / 16,8× | 1:57 | Duell „wer zuerst“ | Kommentarzeile „Play with a friend – first to 4/4 wins!“ (Flag Duel #9/#11) |
| 5 | „TEST YOUR IQ IN 9 MIN“ (Clear Think, 8k, 22.11.) | 17,7k / 12,3× | 8:59 | Zeitangabe statt Fragenzahl | E29 Science-Long „in 6 Minutes“ |
- Events: **St Andrew's Day 30.11.** (Schottland in Real or Fake #6), **Rumänien 1.12.** (Flag Duel #10), **UAE + Laos 2.12.** (Real or Fake #7 läuft am Vorabend), Finnland 6.12.

## 3-Tage-Plan (29.11.–2.12.)
Feste Regeln aller Flaggen-Shorts: flagduel-Renderer, hookLine "", timing {think 2.6, move 0.7, tail 0.2, outro 0.6}, **pro Runde `think`: EASY 2.6 · MEDIUM 2.3 · HARD 2.0 · LEGEND 1.8**, Antworten ≤ 3 Wörter, ≤ 27 s / ≤ 80 Wörter, letzte Zeile „Got all four? Hit like, and follow!“, outroText „GOT 4/4? HIT LIKE“, outroSub „Follow for number N+1“, Musik game-show (Missing Symbol: brain-pulse), angepinnter Kommentar „Comment your score /4 AND your country 👇 We pick countries from the comments for the next episodes!“, cardColors = Serien-Standard.

| Datum / Slot | Format | Thema | Titel (YouTube) | Fragen + timing | Hook / Fragen | Warum | Erfolg |
|---|---|---|---|---|---|---|---|
| 29.11. 12:00 (Queue) | Missing Symbol #3 | BT/PG/MN/SZ | Queue | 4, **LEGEND think 1.8 ergänzen** | Queue | Exploit | ≥ 1.500 n. 3 T |
| **29.11. 14:00 NEU, Pflicht** | Upside Down #1 (Labor, E30) | Canada · Mexico · Brazil · South Korea (Fake = `fake/<iso2>-flip.svg`, vertikal gespiegelt/umgedreht; prüfen, dass keine echte Flagge entsteht) | Upside Down Flag Quiz #1: Spot the Real Canada 🙃 #shorts | 4, think 2.6/2.3/2.0/1.8 | `ask: "WHICH IS THE REAL"`, Q1 „Which is the real Canada? Left, or right?“, Gewinner a/b/b/a | Experiment (Owner 28.11.) | Median #1–#3 ≥ 1.500 n. 3 T |
| 29.11. 16:00 (Queue) | Flag Duel #8 | IE/IT · RU/SI · VE/EC · AD/MD | Queue | 4, **LEGEND 1.8** | Queue | Exploit | ≥ 1.500 n. 3 T |
| 29.11. 21:00 (Queue) | Real or Fake #5 | KR/GR/ES/CL | Queue | 4, **LEGEND 1.8** | Queue | E25 | Likes ≥ 2 % |
| 30.11. 12:00 (Queue, **überarbeiten**) | Missing Symbol #4 | EASY Sri Lanka bleibt (ganzer Löwe weg) · MEDIUM **Belize**: nur Wappen-Detail (z. B. Mahagoni-Baum weg, Kranz bleibt) · HARD **Zambia**: Adler in Grün statt Orange · LEGEND **Montenegro**: Adler ohne Löwen-Schild auf der Brust | Missing Symbol Flag Quiz #4: Spot the Real Sri Lanka 🔍 #shorts | 4, think 2.6/2.3/2.0/1.8 | Queue; Fakes `fake/<iso2>-detail.svg` | Exploit + Owner „zu leicht“ | < 60 % 4/4, ≥ 1.500 n. 3 T |
| **30.11. 14:00 NEU** | Upside Down #2 | USA · Nepal (gespiegelt) · Sri Lanka (gespiegelt) · Kenya (umgedreht) | Upside Down Flag Quiz #2: Spot the Real Nepal 🙃 #shorts | 4, s. o. | Q1 „Which is the real USA?“ · Gewinner b/a/a/b | E30 | s. o. |
| 30.11. 16:00 (Queue) | Flag Duel #9 | CZ/PH · US/MY · PY/NL · SD/JO | Queue (Jordan) | 4, LEGEND 1.8 | Queue | Exploit | < 70 % 4/4 |
| 30.11. 21:00 (Queue) | Real or Fake #6 | Scotland · **Kazakhstan (WUNSCH)** · Jamaica · Thailand | Queue | 4, LEGEND 1.8 | Beschreibung „Kazakhstan requested in the comments 🇰🇿“ | Wunsch + St Andrew's Day | Likes ≥ 2 % |
| 1.12. 12:00 (Queue, **überarbeiten**) | Missing Symbol #5 | EASY Lesotho (Hut weg) · MEDIUM **Vanuatu**: Farnwedel weg, Eberzahn bleibt · HARD **Dominica**: Sterne in der Scheibe 10 → 9 · LEGEND **Malawi**: Sonne ohne Strahlen (nur Halbkreis) | Missing Symbol Flag Quiz #5: Spot the Real Lesotho 🔍 #shorts | 4, think 2.6/2.3/2.0/1.8 | Queue | Exploit + schwerer | < 60 % 4/4 |
| 1.12. 14:00 (Queue) | Science-Long (exam) – WUNSCH | 30 Fragen | Science Quiz in 6 Minutes: Can You Get 20/30? 🔬 | Queue | B-Thumb rotes „F“ + „CAN YOU GET **20**?“ | E29 | ≥ 100 n. 3 T, ≥ 1 Abo |
| **1.12. 14:00 NEU (Short)** | Guess the Language #1 (Labor) | el/ru · he/ar · ka/hy · lo/th (script/*.svg) | Guess the Language #1: Which One Is Lao? 🔤 #shorts | 4, think 2.6/2.3/2.0/1.8 | `ask: "WHICH ONE IS"`, Gewinner a/b/b/a; Kommentar „Comment your score AND your language 👇“ | Labor-Thema 1 + Chauncey Asks „Name the script“ 1,1 Mio | ≥ 1.500 n. 3 T |
| 1.12. 16:00 (Queue) | Flag Duel #10 | RO/CO · IE/NG · CM/ML · NI/SV | Queue | LEGEND 1.8 | Queue | Event Rumänien | ≥ 1.500 n. 3 T |
| 1.12. 21:00 (Queue) | Real or Fake #7 | UAE · Ghana · Laos · Nepal | Queue | LEGEND 1.8 | Queue | Event UAE/Laos 2.12. | Likes ≥ 2 % |
| **2.12. 12:00 NEU** | Missing Symbol #6 | EASY **Brazil** (ganze Himmelskugel weg) · MEDIUM **Mozambique** (gelber Stern weg, Buch bleibt) · HARD **Ethiopia** (Pentagramm ohne Strahlen) · LEGEND **Turkmenistan** (5 → 4 Sterne) | Missing Symbol Flag Quiz #6: Spot the Real Brazil 🔍 #shorts | 4, think 2.6/2.3/2.0/1.8 | Q1 „Which is the real Brazil? Left, or right?“ · Gewinner a/b/a/b | Exploit, Brasilien = großes Suchwort | < 60 % 4/4, ≥ 1.500 n. 3 T |
| **2.12. 14:00 NEU** | Upside Down #3 | Germany (umgedreht) · Australia (umgedreht) · Turkey (gespiegelt) · Bhutan (gespiegelt) | Upside Down Flag Quiz #3: Spot the Real Germany 🙃 #shorts | 4, s. o. | Q1 „Which is the real Germany?“ · Gewinner b/a/b/a | E30 3. Folge → Verdict 05.12. | Median #1–#3 ≥ 1.500 |
| **2.12. 16:00 NEU** | Flag Duel #11 | EASY **Australia/New Zealand** · MEDIUM **Iceland/Norway** · HARD **Senegal/Mali** · LEGEND **Luxembourg/Netherlands** | Flag Quiz #11: Which One Is Luxembourg? The Last One Is Brutal 🌍 #shorts | 4, s. o. | Q1 „Who is Australia? Left, or right?“ · Gewinner a/b/b/a · Kommentarzusatz „Play with a friend – first to 4/4 wins!“ | Exploit + Studio Seven | < 70 % 4/4 |
| **2.12. 21:00 NEU** | Real or Fake #8 | EASY **Bangladesh** (Kreis mittig statt zum Mast versetzt) · MEDIUM **India** (Chakra grün statt Navy) · HARD **Uruguay** (5 statt 4 blaue Streifen) · LEGEND **Vietnam** (Stern 6-zackig) | Real or Fake Flag? #8 Can You Spot the Real India? 🧐 #shorts | 4, s. o. | Q1 „Which is the real Bangladesh?“ · Gewinner b/a/a/b | E25 (Land im Titel) | Likes ≥ 2 %, ≥ 1.500 n. 3 T |

Bandit 29.11.–2.12. (16 Shorts + 1 Long): 11 Exploit (Flaggen-Serien), 5 Experiment (Upside Down ×3, Guess the Language #1, Science-Long E29). Mi 2.12. kein Long.

## Ideen-Backlog
1. Missing Symbol täglich 12:00 – stärkster Start (10,2k in 48 h), aber nur noch mit Detail-Fakes.
2. Flag Duel täglich 16:00 – Abo-Motor (#6 5,7k, #4 4,5k).
3. Real or Fake mit Land im Titel – #4 USA 85 % angesehen.
4. Guess the Language #2 (Hindi/Nepali, Japanisch/Chinesisch, Korean/…) – wenn #1 ≥ 1.500 n. 3 T (Chauncey „Name the script“ 1,1 Mio).
5. Finnland-Folge 6.12. (Flag Duel „Which One Is Finland?“ – Finnland/Island-Varianten).
6. „You Picked These Flags“ – Zuschauerländer-Spezial (Kazakhstan, Kommentarbindung).
7. Real or Fake Country Shape (truesize.json) – Labor-Thema 2.
8. „Can You Pass the U.S. Citizenship Test?“ exam-Long – Kanalname-Match, Trivia Square 2,8 Mio.
9. Christmas Quiz #2 mit Bild pro Frage (Do 3.12. Long).
10. Missing Detail in gemeinfreien Gemälden (vor 1929) – Wunsch Art/Klassik @Jo-wl5fj.

## Für den Produktions-Agenten (heute, in dieser Reihenfolge)
1. **Sofort (vor 14:00 heute!):** `queue/2026-11-29-upside-down-1.json` (publishAt 14:00) + Fakes `public/flags/fake/{ca,mx,br,kr}-flip.svg` anlegen, rendern, prüfen (Umkehrung deutlich sichtbar, keine echte Flagge). Brazil umgedreht: Mottoband/Sterne gedreht = gut sichtbar.
2. `2026-11-30-upside-down-2.json`, `2026-12-01-guess-language-1.json` (14:00, Short), `2026-12-02-upside-down-3.json` – wie Tabelle. Verboten: pl/id/mc, ph, symmetrische Flaggen, ru (umgedreht ≈ Serbien ohne Wappen).
3. **LEGEND-Runde `"think": 1.8`** (und MEDIUM 2.3 / HARD 2.0 bei Missing Symbol) in ALLE Flaggen-Queue-Dateien 29.11.–2.12. einfügen – auch heutige 12/16/21-Uhr-Dateien.
4. **Missing Symbol #4 + #5 überarbeiten** (MEDIUM/HARD/LEGEND = `fake/<iso2>-detail.svg`, nur 1 kleines Detail, s. Tabelle); EASY bleibt. Jeden Fake rendern, prüfen, dass keine echte Flagge entsteht; Antwortzeilen anpassen („Right! The tree is back.“). Passt ein Detail technisch nicht, anderes Detail derselben Flagge wählen und in learnings.md notieren.
5. **Neu für 2.12.:** `2026-12-02-missing-symbol-6.json`, `2026-12-02-flag-duel-11.json`, `2026-12-02-real-fake-flag-8.json` (+ Upside Down #3 aus Punkt 2). Paare/Fakes nie wiederholen (bisherige Liste learnings 26.–28.11.).
6. Kazakhstan-Versprechen (Real or Fake #6, 30.11. 21:00) einhalten. Kein Ersatz-Short im 14:00-Slot.
7. Titel ohne erfundene Prozente; keine Halloween-/Alters-/Politik-Themen; Longs nur Di/Do/Sa 14:00.

## NACHTRAG 29.11. – Besitzer schickt 4 Long-Ideen (YouTube-Studio-Vorschläge), Manager-Entscheid
1. **Real or Fake Flag – 40 Rounds (Long, Sa 5.12. 14:00, E31)** – nimmt die Short-Mechanik mit dem besten Abo-Ertrag und macht ein Long daraus. Titel: „Real or Fake Flag? 40 Rounds – Can You Spot 30? 🧐“ (≈ 6–7 min, think 4 s, EASY→LEGEND je 10 Runden). Bausteine: alle vorhandenen `fake/*`-Dateien plus die neuen Detail-Fakes, zusätzlich als Rundentyp „eine Farbe fehlt oder ist falsch“ (Idee 3), aber nur, wenn das Ergebnis keine echte Flagge ist. **Technik nötig:** FlagDuel gibt es nur im Hochformat 1080×1920 → für das Long eine 1920×1080-Composition `FlagDuelLong` bauen (gleicher Look, Karten links/rechts). Diese bis Do 3.12. bauen und testweise rendern. Thumbnails: A „REAL OR FAKE?“ mit 2 Flaggen · B rotes „F“ + „CAN YOU SPOT **30**?“ · C „40 ROUNDS“. Erfolg: ≥ 150 Views n. 3 T, Ø angesehen ≥ 30 %, ≥ 2 Abos.
2. **Zoomed-in Flag Detail** → zuerst als Short-Serie im 14:00-Labor testen (nach Upside Down), weil ein neuer Zoom-Renderer nötig ist. Wenn 3 Folgen ≥ 1.500 n. 3 T erreichen → Long.
3. **Eine Farbe weg** → kein eigenes Format, sondern Rundentyp in Real or Fake/Missing Symbol und im Long aus Punkt 1.
4. **Bevölkerung: ein Land gegen mehrere** → Backlog Platz 10. Karten-/Bevölkerungs-Shorts sind gekappt (Karten-VS 0,25 Abos/1k). Die True-Size-Longs hatten zwar gute CTR, aber Flaggen haben Vorrang.
- Do 3.12. 14:00 bleibt Christmas Quiz #2 (mit Bild) oder Flag Blitz #2, je nach Verdict zu Flag Blitz #1 am 01.12.

## NACHTRAG 29.11. (2) – Studio-KI-Daten, Regeln für den Produktions-Agenten
1. **Long-Thumbnails neu (ab science-quiz-30-1, 1.12.):** Flag Blitz hatte 2.838 Impressionen, aber nur 1,52 % CTR → Problem ist die Verpackung. Regeln: max. 3–4 Wörter, eine große Zahl, ein klares Bildmotiv (bei Flaggen-Longs 2 große Flaggen + „?“), hoher Kontrast, keine Textwände. Science-Long: Motiv = großes Atom/Reagenzglas-Symbol aus image-credits.json, falls vorhanden, sonst nur „20/30?“ riesig.
2. **Flag Blitz #1 jetzt umbauen:** Thumbnail auf B-Variante oder neu (2 große Flaggen, „3 SEC?“) und Titel prüfen: „Guess the Flag in 3 Seconds 🌍 100 Flags – Easy to Impossible“ bleibt (Suchphrase vorn). Nur das Thumbnail tauschen, wenn der Code das erlaubt (update thumbnail), sonst in learnings notieren.
3. **14:00-Labor nach Upside Down #3:** 3.12. „Which Color Is Missing? #1“ (flagduel-Renderer: echte Flagge vs. Flagge mit 1 Farbe durch Grau/Weiß ersetzt; Ergebnis darf keine echte Flagge sein) statt eines fachfremden Themas.
4. Long-Erfolgskriterium zusätzlich: **CTR ≥ 3 % in den ersten 24 h**.
