# Plan – 2026-11-30 (Mo)

Kanal **171 Abos** (report.json 29.11. 19:03; 28.11. 18:44: 129) → **+42 in 24 h** bei **21.178 neuen Views** = **2,0 Abos/1.000 live** (Ziel 2,0 bis 15.12. erreicht). **Jahresziel 100 Abos ist übertroffen** → neues Ziel 300 bis 31.12. bleibt.
Top 24 h: Missing Symbol #1 +5.007 (gesamt 13.903) · MS #2 +4.600 (5.823) · Real or Fake #4 USA +2.730 · Flag Duel #6 +2.461 (8.190) · MS #3 1.732 n. 8 h · **Upside Down #1 1.235 n. 6 h (Labor-Start gut)**. Auffällig: **Flag Duel #8 nur 4 Views n. 3 h**.
Kommentare: 83 (21 T), 13 offen → **8 bereits heute 06:04 beantwortet** (replies.json, werden beim nächsten Lauf gepostet), 5 übersprungen (Kauderwelsch/Litauisch-Unsinn/eigener Kanal). Kein neuer Faktenfehler.
**Änderungen:** An Long-Tagen rückt der 14:00-Labor-Short auf **18:00** (nie 2 Uploads zur selben Minute). Neu für 3.12.: Flag Blitz #2 (Long, neues Thumbnail), „Which Color Is Missing? #1“ (Labor), MS #7 mit Loop-Ende (E32b).

## TECHNIK-PROBLEM
1. **Flag Duel #8 (29.11. 16:00) 4 Views nach ≈3 h** (alle anderen Flaggen-Shorts > 500 n. 3 h). Status = public/processed, kein Fehler im Log. Mögliche Ursachen: (a) normaler verzögerter Start, (b) 3 fast gleiche Flaggen-Shorts innerhalb von 4 h (12/14/16 Uhr) → YouTube testet das 3. kaum. Produktion: im heutigen Analytics-Lauf prüfen. **Wenn < 300 n. 24 h:** Muster „4 Shorts/Tag kannibalisieren“ in learnings notieren; ab 3.12. Abstand ≥ 3 h zwischen Shorts (12:00 / 15:00 / 18:00 / 21:00). Kein Re-Upload.
2. **1.12.: Science-Long UND Guess the Language #1 beide 14:00.** Fix für Produktion: `2026-12-01-guess-language-1.json` → `"publishAt": "18:00"`. Regel ab jetzt: an Long-Tagen (Di/Do/Sa) Labor-Short 18:00.
3. „Which 1965 film…“ (Ersatz-Short 28.11.) steht weiter auf **private** mit 0 Views – bekannt, so lassen (gewollt), nicht als Datenpunkt werten.
4. Bekannt, unkritisch: CTR per API HttpError 400; vidIQ nur 4 Credits → heute keine vidIQ-Abfrage.

## Zuschauer
- 8 Antworten (06:04, replies.json 46 Einträge, 38 gepostet, 0 Fehler): 2× Bhutan 4/4, @OlgaTrubenko ×2 (Kritik „richtige Flagge hat immer das Symbol“ → bestätigt, Detail-Fakes ab #4), @arjenscottsedillo (Malta-Kreuz größer = 4:3-Format), @ElsieUrmeneta „are you British?“, @PaeSutira, @nadirbhuiyan.
- Übersprungen: @GabrielAtkinskij (litauischer Unsinn), @AxelElvano, @michaeltomassi (Kauderwelsch), @WildlyTrue65 ×2 (eigener Kanal).
- FEHLER-HINWEIS: nur der alte (@s_1keb, 25.11., erledigt).
- Scores: weiter fast nur 4/4 (26 von ≈30) → Schwierigkeit hoch bleibt Priorität 1.
- Wünsche: **Kazakhstan heute 21:00 (Real or Fake #6) – Versprechen**, Science-Long 1.12., „make it harder please“ → MS #4–#7 Detail-Fakes.

## Diagnose (Videos ≥ 3 T; Flaggen-Short-Median ≈ 3.900, Long-Median ≈ 70)
| Video | Views | Ursache | Fix |
|---|---|---|---|
| Flag Duel #3 Qatar (24.11.) | 1.323 | Paare zu leicht, kein Land-Titel-Haken | erledigt: LEGEND = echte Doppelgänger, Land im Titel |
| Flag Duel Slovakia (23.11.) | 2.799 | „90 % Pick Wrong“ = erfundene Zahl, unglaubwürdig | erledigt: Serien-Nummer + „The Last One Is Brutal“ |
| Real or Fake #2 (26.11.) | 2.166 | generischer Titel „Can You Spot All 4?“ | erledigt: #4 USA 2.730 in 1,4 T |
| Real or Fake #3 (27.11., 2,4 T) | 2.328 | dto. | dto. |
| Christmas-Long (26.11.) | 70 | Text-Long ohne Bilder | keine Text-Longs mehr |
| Flag Blitz #1 Long (28.11., 2 T) | 75 | CTR 1,52 % bei 2.838 Impressionen; Ø 2:59 = bester Long-Wert | Format behalten, **nur Verpackung ändern** → Flag Blitz #2 (3.12.) mit 2-Flaggen-Thumbnail |
- **KPI Abos/1.000:** live gesamt 2,0 (24 h) · Missing Symbol #1 ≈ 4,2 · Flag Duel ≈ 4,4 (#1–#3) · Real or Fake ≈ 1,5–2 · Karten-VS 0,25 (eingestellt) · Longs ≈ 0. Kein laufendes Format < 0,5 nach ≥ 5 Videos.
- Format-Ermüdung beobachten: 4 Flaggen-Shorts/Tag im gleichen Look. Bisher keine Ermüdung sichtbar (MS #2 holt auf, Upside Down #1 stark), außer FD #8 (s. Technik 1).

## Konkurrenz-Gewinner heute (competitors.md 29.11., letzte 30 T)
| # | Video (Kanal) | Views / × | Länge | Muster | → unser Slot |
|---|---|---|---|---|---|
| 1 | „Name the script“ (Chauncey Asks, 24.11.) | 1,38 Mio / 17× | 2:58 | 1 Bild pro Frage, Schrift erkennen | Guess the Language #1 (1.12. 18:00) |
| 2 | „Can You Name The TV Show By a Car?“ (Quibby, 286 Abos, 25.11.) | 62,5k / 195× | 8:00 | „Name X by one detail“, 35 Runden, kleiner Kanal | Long-Muster: Flag Blitz #2 „erkenne am Detail“ → später „Name the Country by Its Flag Detail“ (Zoom-Long) |
| 3 | „guess the correct missing latter“ (Math Quiz, 25./26.11.) | 118k + 110k / 23× | 0:55 | „was fehlt?“ – 1 Element fehlt | bestätigt Missing Symbol + **Which Color Is Missing? #1** (3.12.) |
| 4 | „Smarty pants“ (Your.bummy.quizzes, 23.11.) | 743k / 19× | 1:05 | Schulheft-/Prüfungslook | exam-Look Science-Long 1.12. |
| 5 | „TEST YOUR IQ IN 9 MIN“ (Clear Think, 22.11.) | 23k / 16× | 8:59 | Zeitangabe statt Fragenzahl | E29 Science „in 6 Minutes“ (1.12.) |
- Events: **St Andrew's Day heute** (Schottland in RoF #6), **Rumänien 1.12.** (FD #10), **UAE + Laos 2.12.**, **Thailand 5.12.** (Vatertag), **Finnland 6.12.** (Unabhängigkeit) → FD #14 „Which One Is Finland?“ Sa 5.12. 16:00.

## 3-Tage-Plan (30.11.–3.12.)
Feste Regeln aller Flaggen-Shorts (unverändert): flagduel-Renderer, `sfx/music-tension.wav` 0.10, round.think 2.6/2.3/2.0/1.8, ≤ 27 s / ≤ 80 Wörter, letzte Zeile „Got all four? Hit like, and follow!“, outroSub „Follow for number N+1“, angepinnter Kommentar „Comment your score /4 AND your country 👇 …“ + „Send this to a friend who thinks they know flags 👀“.

| Datum / Slot | Format | Thema | Titel (YouTube) | Fragen + timing | Hook / Fragen | Warum | Erfolg |
|---|---|---|---|---|---|---|---|
| 30.11. 12/14/16/21 | Queue | MS #4 · Upside Down #2 · FD #9 · RoF #6 (Kazakhstan) | Queue | Queue | Queue | Exploit + Wunsch | wie Queue |
| 1.12. 12/16/21 | Queue | MS #5 · FD #10 (Rumänien) · RoF #7 | Queue | Queue | Queue | Exploit | ≥ 1.500 n. 3 T |
| 1.12. 14:00 Long | Science-Long (exam, Queue) | 30 Fragen | Science Quiz in 6 Minutes: Can You Get 20/30? 🔬 | Queue | B rotes „F“ + „CAN YOU GET **20**?“ | E29 + Wunsch | ≥ 100 n. 3 T, CTR ≥ 3 % |
| **1.12. 18:00** (verschoben) | Guess the Language #1 | Queue | Queue | Queue | Queue | Labor, Chauncey 1,38 Mio | ≥ 1.500 n. 3 T |
| 2.12. 12/14/16/21 | Queue | MS #6 · Upside Down #3 · FD #11 · RoF #8 | Queue | Queue | Queue | Exploit/E30 | wie Queue |
| **3.12. 12:00 NEU** | Missing Symbol #7 (E32b Loop-Ende) | EASY **Canada** (Ahornblatt mit 7 statt 11 Spitzen) · MEDIUM **Albania** (Adler mit 1 Kopf) · HARD **Kiribati** (Sonne mit 12 statt 17 Strahlen) · LEGEND **Grenada** (5 statt 6 Randsterne) | Missing Symbol Flag Quiz #7: Spot the Real Canada 🔍 #shorts | 4, think 2.6/2.3/2.0/1.8, **outro ≤ 0,3 s**, letztes Bild = Kartenlayout Runde 1 | Q1 „Which is the real Canada? Left, or right?“ · Gewinner b/a/b/a | Exploit + Owner „schwerer“ + E32b | < 60 % 4/4, Ø angesehen ≥ 95 % |
| **3.12. 14:00 NEU Long** | Flag Blitz #2 (flagblitz, Look wie #1) | 100 Flaggen EASY→IMPOSSIBLE, **keine Flagge aus #1 wiederholen** wo möglich (sonst nur LEGEND-Doppelgänger neu mischen) | Flag Quiz: 100 Flags in 3 Seconds – Can You Get 80? 🌍 | 100 × 3 s | Hook „100 flags. Three seconds each. Most people stop at 60.“ (keine erfundene Statistik → „Can you beat 80?“) | Long-Exploit (Ø 2:59 beste Dauer) + Quibby-Muster | CTR ≥ 3 % n. 24 h, ≥ 150 Views n. 3 T, ≥ 2 Abos |
| **3.12. 16:00 NEU** | Flag Duel #12 | EASY **Hungary/Italy** · MEDIUM **Bolivia/Ghana** · HARD **Ireland/Côte d'Ivoire** nur wenn noch nicht benutzt (sonst Mali/Guinea) · LEGEND **Chad/Romania** | Flag Quiz #12: Which One Is Chad? The Last One Is Brutal 🌍 #shorts | 4, s. o. | Q1 „Who is Hungary? Left, or right?“ · Gewinner a/b/b/a | Exploit (Abo-Motor) | ≥ 1.500 n. 3 T, < 70 % 4/4 |
| **3.12. 18:00 NEU** | Which Color Is Missing? #1 (Labor, E33) | echte Flagge vs. Flagge mit 1 Farbe durch Grau ersetzt: EASY **Germany** (Gold→Grau) · MEDIUM **South Africa** (Gelb→Grau) · HARD **Mauritius** (Gelb→Grau) · LEGEND **Seychelles** (Rot→Grau); Fakes `fake/<iso2>-gray.svg`, darf keine echte Flagge ergeben | Flag Quiz: Which Color Is Missing? #1 🎨 #shorts | 4, s. o. | `ask: "WHICH IS THE REAL"`, Q1 „One color is gone. Which is the real Germany?“ · Gewinner b/a/a/b | Experiment (Owner-Idee 3, Math-Quiz „missing letter“ 118k) | ≥ 1.500 n. 3 T |
| **3.12. 21:00 NEU** | Real or Fake #9 | EASY **Japan** (Scheibe zum Mast versetzt) · MEDIUM **Sweden** (Kreuz mittig statt zum Mast versetzt) · HARD **Switzerland** (Kreuzarme zu lang/dünn) · LEGEND **Argentina** (Sonne ohne Gesicht) | Real or Fake Flag? #9 Can You Spot the Real Japan? 🧐 #shorts | 4, s. o. | Q1 „Which is the real Japan?“ · Gewinner a/b/b/a | E25 (Land im Titel) Exploit | Likes ≥ 2 %, ≥ 1.500 n. 3 T |

Bandit 30.11.–3.12.: 13 Exploit, 4 Experimente (Upside Down #2/#3, Guess the Language #1, Which Color Is Missing #1) + 2 Long-Tests (Science E29, Flag Blitz #2).
Vorschau 4.12. (Fr): MS #8 12:00 · Which Color Is Missing #2 14:00 (nur wenn #1 n. 24 h ≥ 800, sonst Upside Down #4) · FD #13 16:00 · RoF #10 21:00. Sa 5.12.: Long „Real or Fake Flag? 40 Rounds“ (braucht FlagDuelLong – Entwicklungsstand prüfen; sonst Flag Blitz-Variante), FD #14 Finland 16:00.

## Ideen-Backlog
1. Missing Symbol täglich 12:00 – stärkster Abo-Motor (≈ 4,2/1.000), nur Detail-Fakes.
2. Flag Duel täglich 16:00 – #6 8.190.
3. Real or Fake mit Land im Titel – #4 USA 2.730 in 1,4 T.
4. Upside Down – #1 1.235 n. 6 h; Verdict 05.12.
5. Which Color Is Missing? – Muster „was fehlt“ (Math Quiz 118k/110k).
6. Missing Symbol: US State Flags – 47 % US-Publikum, gemeinfreie SVGs nötig.
7. „Real or Fake Flag? 40 Rounds“ Long (Sa 5.12., FlagDuelLong).
8. Finnland-Folge 6.12. (FD #14 Sa 5.12.).
9. Zoom-In Flag (Short-Serie, neuer Renderer) → bei Erfolg Long nach Quibby-Muster „Name the Country by One Detail“.
10. „Can You Pass the U.S. Citizenship Test?“ exam-Long – Kanalname-Match, Trivia Square 2,8 Mio.

## Für den Produktions-Agenten (heute)
1. `queue/2026-12-01-guess-language-1.json`: `"publishAt": "18:00"` (Long-Tag, Kollision mit Science-Long 14:00).
2. Neu anlegen für 3.12.: `2026-12-03-missing-symbol-7.json` (12:00), `2026-12-03-flag-blitz-2.json` (Long 14:00), `2026-12-03-flag-duel-12.json` (16:00), `2026-12-03-color-missing-1.json` (**18:00**), `2026-12-03-real-fake-flag-9.json` (21:00) – wie Tabelle. Jedes Paar/jeden Fake per Skript gegen alle done/- und queue/-Dateien prüfen (keine Wiederholung, kein Land doppelt am selben Tag).
3. Jeden neuen Fake rendern und visuell prüfen: deutlich sichtbar auf dem Handy, ergibt keine echte Flagge (Grau-Fakes: z. B. Deutschland mit Grau ≠ echte Flagge ✓; im Zweifel andere Farbe wählen und in learnings notieren).
4. Flag Blitz #2 Thumbnail: **A = 2 große Flaggen + „?“ + „3 SEC“** (max 3–4 Wörter), B = rotes „F“ + „CAN YOU GET **80**?“, C = „100 FLAGS“. Keine Textwände. Musik game-show.
5. MS #7: outro ≤ 0,3 s und Schlussbild = Kartenlayout wie Runde 1 (Loop). Wenn der Renderer das nicht kann: nur outro kürzen und in learnings notieren.
6. Analytics prüfen: Flag Duel #8 n. 24 h. Wenn < 300 → TECHNIK-Notiz in learnings + ab 3.12. Slots 12:00/15:00/18:00/21:00 (Long-Tage: Long 14:00, Labor 18:00).
7. Titel ohne erfundene Prozente; keine Halloween-/Alters-/Politik-Themen; Longs nur Di/Do/Sa.

## NACHTRAG 30.11. (Besitzer „ja“) – neues Labor-Format „Hidden Country“ (E34)
Vorbild: Konkurrenz-Short „Countries Inside Countries Inside COUNTRIES“ (World Ji Ke, 54 s, Countdown 4→1: Lesotho, Fasaneninsel, Baarle, Madha/Nahwa). Muster übernehmen, nichts kopieren (eigene Länder-Auswahl, eigene Sätze, eigener Look, keine Fasaneninsel/Baarle/Madha als Hauptfälle).
- **Format (Quiz statt Erklärung):** „Flag Quiz: Which Country Is Hiding Inside? #1 🔎 #shorts“. Pro Runde: Satellitenkarte, großes Land als Umriss, darin ein **leuchtender Umriss mit wehender Flagge** des eingeschlossenen Landes; Frage „Which country is hiding inside Italy?“ – 2 Antwortkarten links/rechts (flagduel-Logik), Auflösung mit Namensschild + 1 Satz Fakt.
- **Runden #1:** EASY Vatican City (in Italy) · MEDIUM Lesotho (in South Africa) · HARD San Marino (in Italy, Fakt: älteste Republik) · LEGEND Gambia (fast ganz von Senegal umschlossen – Antwortkarte Gambia vs Guinea-Bissau). Fakten vor Produktion per WebSearch prüfen.
- **Termin:** So 6.12. 14:00 (Labor-Slot; 3.12. Wrong Color, 4.12. Flashlight stehen schon). Erfolg: ≥ 1.500 Views n. 3 T, Abos/1.000 ≥ 2,0.
- **Technik (Produktions-Agent, bis 5.12. fertig):** (1) Länderumrisse aus **Natural Earth** (gemeinfrei, admin-0 1:10m) für it/va/sm/za/ls/sn/gm in src/data ergänzen; (2) Hintergrund **NASA Blue Marble** (gemeinfrei) in image-credits.json eintragen; (3) Flagge als Füllung in den Umriss maskieren + leichtes Wehen (SVG-Displacement oder Sinus-Verschiebung) + gelbes Glühen am Rand; (4) Kamera-Zoom vom Großland auf das kleine Land (1 Bewegung pro Sekunde – Konkurrenz hält so die Leute). Look für alle Folgen gleich lassen.
- **TikTok-Version (für Creator Rewards, nur Videos ≥ 1 min werden bezahlt):** dieselbe Folge mit 6 Runden, 62–70 s, ohne „#shorts“, Datei zusätzlich als `<id>-tiktok.mp4` ausgeben (Besitzer lädt sie hoch).

## NACHTRAG 30.11. (2) – Manager-Entscheid: Countryball-Story-Serie „Weirdest Wars“ (E35) + Streit-Intro für Flag Duel
Vorbild: „THEY WOKE UP – GERMANY“ (Countryballs, ≈ 300k Likes, 24 s): Länder als Bälle mit Charakter, Sprechblasen, Karte färbt sich um, Geschichte in 4 Akten, Pointe am Ende. Übernommen wird das Muster, nicht das Thema (aktueller Krieg/NATO/Weltkriege = Reichweiten- und Werbebremse).
- **Weirdest Wars #1 – „Australia Lost a War… to Birds? 🐦 #shorts“ (Mo 7.12. 14:00, Labor):** Great Emu War 1932 (Western Australia). 25–30 s, ≤ 75 Wörter, Australien-Ball mit Helm vs. Emu-Gruppe, Sprechblasen („Easy.“ – „Why won't they DIE?!“), Quiz-Wende vor der Auflösung: „Who won? Australia… or the emus?“ → „The emus.“ Letzte Zeile „Follow – Weirdest War #2 drops next week!“. Fakten per WebSearch prüfen (Jahr, Ort, Ausgang).
- **#2 Whisky War (Kanada vs. Dänemark, Hans Island, Flaschen statt Schüsse, 2022 geteilt)** · **#3 Pig War 1859 (USA vs. UK, einziges Opfer ein Schwein).** Rhythmus 1×/Woche im Labor, Verdict nach #3.
- **Technik:** Countryball-Figuren + Stimmen gibt es seit Flashlight (4.12.) → wiederverwenden; neu: Sprechblase, Helm/Requisiten, Karte, die sich Fläche für Fläche einfärbt. Keine Waffen-Nahaufnahmen, kein Blut – cartoonhaft.
- **Flag Duel bekommt ab #14 ein 3-s-Streit-Intro:** die LEGEND-Doppelgänger streiten als Countryballs („I'm Chad!“ – „No, YOU are me!“) → „Who's right? Watch to the end.“ Gleiche Bälle/Stimmen wie Flashlight. Erfolg: stayed % ≥ Ø Flag Duel #9–#13.
- Erfolg E35: ≥ 1.500 Views n. 3 T und Abos/1.000 ≥ 2,0; bei 3 Folgen darunter → Stopp.
