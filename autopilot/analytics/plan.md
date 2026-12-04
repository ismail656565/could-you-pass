# Plan – 2026-12-04 (Fr)

Report 03.12. 13:10: **240 Abos** (+12 in 28,6 h seit 02.12. 08:35) bei **8.196 neuen Views** = **1,46 Abos/1.000** (über 2 Tage 1.12.→3.12.: +21 / 12.568 = 1,67) → **unter Ziel 2,0**, erster Rückgang seit 30.11. Views/Tag stabil auf ≈ 7–8k (halbiert ggü. Vorwoche, aber nicht weiter gefallen). Neue Shorts 2.12. n. ≈ 1 T: MS #6 1.667 · FD #11 1.659 · RoF #8 1.172 (Vortag 1.12.: Median ≈ 850) → leichte Erholung.
Kommentare: 116 (21 T), 7 [OFFEN] – alle Spam/Unsinn/eigener Kanal → **0 neue Antworten nötig**. Kein neuer Fehler-Hinweis.
**Änderungen heute:** (1) **Produktion 03.12. hat die geplanten Folgen 8./9.12. NICHT angelegt** → heute nachholen (s. TECHNIK). (2) Long-Offensive: **Mo 7.12. Long fehlt in der Queue** → heute anlegen (Missing Symbol 50 Runden). (3) Upside Down am 9.12. gestrichen (UD läuft schon 4./6./7.12.; UD #2 1.126 < Ziel) → MS #10. (4) Abo-Hebel: jedes Short endet mit gesprochener Serien-Ansage „Number N+1 drops tomorrow“ ist bei Loop-Ende (E45) entfallen → Abo-Aufruf jetzt im outroSub + Pin-Kommentar, Verdict E45 am 7.12. auch an Abos/1.000 messen.

## TECHNIK-PROBLEM
- **Fehlender Produktionslauf 03.12.:** kein Queue-Commit des Produktions-Agenten am 03.12. (letzte Queue-Änderung = Manager-E45-Edit 19:02). Laut Plan 03.12. hätten MS #9 Kenya (8.12. 12:00), RoF #12 Armenia (8.12. 21:00), FD #16 Tanzania (9.12. 12:00), Flag Ladder #1 (9.12. 16:00) angelegt werden sollen → fehlen. Queue reicht bis 7.12. + 8.12. 16:00 (BW #1). **Heute nachholen** (Liste unten). Kein Code-Fehler im Log erkennbar → vermutlich Lauf ausgefallen/abgebrochen; Produktions-Agent bitte am Ende jedes Laufs einen Commit „Produktion: <Datum>“ machen, auch wenn nichts angelegt wurde (damit Ausfälle sichtbar sind).
- Log 03.12.: alle Uploads (MS #7, Flag Blitz #2, RoF #9, Wrong Color #1) ok, Pin-Kommentare gepostet. Analytics-Report nur 13:10 (kein Abendlauf) → Zahlen ≈ 18 h alt.
- Bekannt, unverändert: CTR per API HttpError 400; vidIQ-Konto ohne autorisierten YouTube-Kanal.

## Zuschauer
- Beantwortet: 0 (keine echten offenen Kommentare). Übersprungen wie Vortage: @WildlyTrue65 ×2 (eigener Kanal), „/“, „cat“, @GabrielAtkinskij (Spam), @AxelElvano (Unsinn), @michaeltomassi („uhijh“).
- Fehler-Hinweise: nur der alte Map-#8-Hinweis (25.11., beantwortet, kein Faktenfehler).
- Wünsche im Plan: **Armenia** (@Beanstalk-key, versprochen „one of the next Real or Fake episodes“) → RoF #12, 8.12. 21:00, „You asked for it“. **Mongolia** (@ツKai) → RoF #13 Asia Edition 13.12. **„Make it harder“** → LEGEND-Runde bleibt Pflicht.
- Score-Meldungen: 4/4 dominiert (≈ 75 %) → 5 Runden + LEGEND richtig.

## Diagnose (Videos ≥ 3 T; Flaggen-Short-Median 25.–30.11. ≈ 3.000 Views)
| Video | Views (03.12.) | Ursache | Fix |
|---|---|---|---|
| FD #8 Moldova (29.11. 16:00) | 76 | 2. Duell-Look am Tag, 16:00 ohne Test-Traffic | erledigt: FD nie 16:00 |
| UD #2 UK (30.11. 13:00) | 1.126 | 4 Shorts/Tag gleicher Look; UK-Flagge „upside down“ für Laien kaum erkennbar (Thema zu subtil) | UD nur noch mit klar sichtbaren Fehlern (Wappen/Schrift gespiegelt); keine UD am 9.12. |
| UD #1 Canada (29.11.) | 2.001 | unter Median, aber Abos 4,5/1k | UD weiter, aber max. 2/Woche nach Verdict 5.12. |
| FD #9 Jordan (30.11. 15:00) | 2.041 | 15:00 nach MS 12:00, Titel „Last One Is Brutal“ verbraucht | E41 „Can You Get 5/5?“ ab FD #15 |
| MS #4 Sri Lanka · RoF #6 Kazakhstan | 2.484 · 2.508 | knapp unter Median, Ermüdung 30.11. | keine Änderung, Spätzünder |
| Long Flag Blitz #1 (28.11.) / Christmas-Long (26.11.) | 127 / 83 | Longs bekommen kaum Browse-Impressionen; CTR < 3 % | Long-Offensive: Shorts als Zubringer + „Related video“, Titel beginnt mit „Flag Quiz“ |
- **KPI Abos/1.000:** gesamt 28 h **1,46** (✗ Ziel 2,0) · 2 T 1,67 · Flaggen-Shorts-Formate kumuliert ≈ 2,5 (Scoreboard „3 Fragen“: 223 Abos) · Missing Symbol 2,7–4,2 · Upside Down 4,5 (#1) · Flag Duel 1,7–2,3 · Longs 0 · Karten-VS 0,25 (eingestellt) · tvshow-Shorts ≈ 0,9 (eingestellt).
- **Ursache Abo-Rückgang (Hypothese):** seit E45 (Loop-Ende) fehlt der gesprochene Follow-Aufruf; außerdem kommen Abos v. a. von Spätzünder-Videos (MS #1–#3), die jetzt abflachen. **Fix:** outroSub „FOLLOW – #N+1 TOMORROW“ groß auf der Endkarte + Pin-Kommentar beginnt mit „Follow for #N+1 tomorrow 🔔“. Loop-Satz bleibt. Prüfen 7.12.: Abos/1.000 ≥ 2,0 → bleibt; sonst gesprochenes „Follow for number N+1!“ zurück vor „Go again!“.

## Konkurrenz-Gewinner heute (competitors.md, letzte 30 T)
| # | Video (Kanal, Abos) | Views / × | Länge | Muster | → unser Slot |
|---|---|---|---|---|---|
| 1 | „Can You Name The TV Show By a Car? / Guess All 35“ (Quibby, 298) | 85k / 265× | 8:00 | bekanntes Objekt aus ungewöhnlichem Blickwinkel, Latte „All 35“ | Long 9.12.: Flaggen nur als **Ausschnitt** („Guess the Flag From a Tiny Piece – 50 Flags“), Zoom-Mechanik = Zoomed-In-Idee des Besitzers |
| 2 | „guess the correct missing latter“ (Math Quiz, 7,4k) | 331k / 80× | 0:55 | Lücke finden, „correct missing …“ | bestätigt **Missing Symbol** als Kernserie → MS #9/#10 + MS-Long 7.12. |
| 3 | „Name the script“ (Chauncey Asks, 17,6k) | 1,8 Mio / 21× | 2:58 | Schrift erkennen | GtL #2 7.12. läuft; GtL #3 nur nach Verdict E31 |
| 4 | „First To Connect The Words Wins“ (Studio Seven, 1,5k) | 101k / 20× | 1:57 | Wettlauf zweier Spieler | Backlog „First to Name the Flag Wins“ (Countryballs rennen) |
| 5 | „Smarty pants … #generalknowledge“ (Your.bummy.quizzes, 4,5k) | 1,06 Mio / 26× | 1:05 | Schulfrage, Ego-Druck „smart?“ | Titelmuster „Only Noobs Can't …“ für Flag Ladder #2 (nur ehrlich, keine Prozente) |
- Events: 6.12. Finnland (FD #14 läuft) · **9.12. Tansania** (FD #16) · 10.12. Tag der Menschenrechte (kein Flaggenbezug) · 11.12. Burkina Faso · **12.12. Kenia Jamhuri Day** (MS #9 8.12.) · 18.12. Katar Nationalfeiertag (Backlog).

## 3-Tage-Plan (Queue 4.–7.12. Shorts steht; neu: Long 7.12. + 8.–10.12.)
Feste Regeln aller Flaggen-Shorts: flagduel-Renderer (Serien-Hintergrund automatisch), Musik `sfx/music-tension.wav` 0.10 wie bisher, CC0-Sounds (Standard), think 2.6/2.3/2.0/1.9/1.8, ≤ 32 s / ≤ 80 Wörter, gesprochene Kurz-Erklärung pro Runde, letzte Zeile „Got all five? Go again!“ (E45), outroText „GOT 5/5? HIT LIKE“, **outroSub „FOLLOW – #N+1 TOMORROW“**, Pin-Kommentar „Follow for #N+1 tomorrow 🔔 Comment your score /5 AND your country 👇“ + „Which two flags do YOU always mix up? 🤔“. cardColors = Renderer-Standard.

| Datum / Slot | Format | Thema / Runden | Titel (YouTube) | Hook / Gewinner | Warum | Erfolg |
|---|---|---|---|---|---|---|
| **7.12. (Mo) 14:00 Long** | Flaggen-Spiegel-Long Missing Symbol (Renderer wie spot-real-flag-40-1), 50 Runden, 5 Stufen à 10 (Easy/Medium/Hard/Expert/Legend), Kapitel pro Stufe, Zwischen-Score „How many so far?“ nach Runde 25, Fun Fact pro Runde | Länder aus veröffentlichten MS-Fakes (#1–#8) + neue; KEINE Länder der Shorts vom 7.12. (Chad/Romania, Spain, Korea-Sprache) | Flag Quiz: Spot the Missing Symbol – 50 Rounds, Can You Get 40? 🔍 | Kicker „40/50 TO PASS“; thumbTexts ["SPOT THE MISSING SYMBOL", "CAN YOU GET **40**?"], Badge „50 ROUNDS“ | Long-Offensive (Mo), Spiegel des stärksten Abo-Formats; Konkurrenz #2 (80×) | ≥ 300 Views + ≥ 25 Std. n. 14 T |
| **8.12. (Di) 12:00** | Missing Symbol #9 (5 Runden) | EASY **Kenya** (Schild + Speere fehlen) · MEDIUM **Cyprus** (Olivenzweige fehlen) · HARD **Dominica** (Papagei fehlt) · HARD **Papua New Guinea** (Paradiesvogel fehlt) · LEGEND **Turkmenistan** (1 Teppich-Göl fehlt) | Missing Symbol Flag Quiz #9: Spot the Real Kenya – Can You Get 5/5? 🔍 #shorts | „Which is the real Kenya? Left, or right?“ · Gewinner b/a/b/a/b | Exploit (MS = Abo-Motor) + Kenia-Tag 12.12. | ≥ 1.500 n. 3 T |
| 8.12. 16:00 | Queue: Black and White #1 (E43) | – | Queue | – | Experiment neuer Look | ≥ 1.500 n. 3 T |
| **8.12. 21:00** | Real or Fake #12 (5 Runden) – **You asked for it** | EASY **Armenia** (Rot-Orange-Blau statt Rot-Blau-Orange) · MEDIUM **Jamaica** (Dreiecke vertauscht) · HARD **Gabon** (Gelb/Blau vertauscht) · HARD **Mauritius** (Blau/Gelb vertauscht) · LEGEND **Seychelles** (Strahlen-Reihenfolge vertauscht) | Real or Fake Flag? #12 Spot the Real Armenia – You Asked for It 🧐 #shorts | „You asked for Armenia. Which one is real?“ · Gewinner a/b/a/b/a | Zuschauerwunsch @Beanstalk-key | ≥ 1.500 n. 3 T |
| **9.12. (Mi) 12:00** | Flag Duel #16 (5 Runden, E41) | EASY **Senegal/Mali** · MEDIUM **Norway/Iceland** · HARD **Slovakia/Slovenia** · HARD **Indonesia/Poland** · LEGEND **Tanzania/Saint Kitts and Nevis** (Fun Fact Unabhängigkeit 9.12.1961 – Tanganjika, per Quelle prüfen) – vorher gegen queue/done prüfen (SN/ML, NO/IS, SI/SK liefen evtl. in FD #1/#2 → dann ersetzen) | Flag Quiz #16: Which One Is Tanzania? Can You Get 5/5? 🌍 #shorts | „Who is Senegal? Left, or right?“ · Gewinner a/b/a/b/a | Exploit + Event 9.12. | ≥ 1.500 n. 3 T |
| **9.12. 14:00 Long** | Flag Blitz #3 HARD (Flag-Blitz-Renderer, 4 s/Flagge, nur mittelschwere–schwere Flaggen, keine Top-30) – **Fallback**, falls der Zoom-Modus fehlt; bevorzugt „Zoomed-In“-Long, wenn `story.reveal = "zoom"` bis 7.12. gebaut ist | 75 Flaggen, Kapitel je 25 | Flag Quiz HARD: 75 Flags From Hard to Impossible – Can You Get 50? 🌍 | thumbTexts ["FLAG QUIZ HARD", "CAN YOU GET **50**?"]; Thumbnail nur einfache Flaggen (Regel 30.11.) | Long-Offensive (Mi); vidIQ „flag quiz hard“ Konkurrenz 31 | ≥ 300 Views + ≥ 25 Std. n. 14 T |
| **9.12. 16:00** | **Flag Ladder #1 (E44, neuer Look)** – FlagLadder.tsx, 10 Flaggen, ≈ 5 s/Flagge, drumroll Runde 10, Loop-Ende | 1 Japan · 2 Brazil · 3 Canada · 4 Sweden · 5 Argentina · 6 Portugal · 7 Nepal · 8 Kyrgyzstan · 9 Mozambique · 10 Kiribati (Namen eingeblendet; Länder nicht im Long 9.12. verwenden) | Can You Name All 10 Flags? Flag Ladder #1 🪜 #shorts | „Ten flags. Each one harder. How far can you climb?“ · Ende „Got all ten? Comment your number!“ | vidIQ: DailyMindsetHQ 66×/31×/17× (0:57) | ≥ 1.500 n. 3 T, stayed ≥ 50 % |
| **9.12. 21:00** | Missing Symbol #10 (5 Runden) – statt UD #6 | EASY **Lebanon** (Zeder fehlt) · MEDIUM **Mexico** (Schlange fehlt) · HARD **Fiji** (Wappenschild fehlt) · HARD **Belize** (Mahagonibaum fehlt) · LEGEND **Grenada** (Muskatnuss fehlt) | Missing Symbol Flag Quiz #10: Spot the Real Lebanon – Can You Get 5/5? 🔍 #shorts | „Which is the real Lebanon? Left, or right?“ · Gewinner a/b/b/a/b | Exploit; 2 MS an einem Tag vermeiden → MS #9 ist am 8.12., ok | ≥ 1.500 n. 3 T |
| **10.12. (Do) 12:00** | Flag Duel #17 (5 Runden) | EASY **Ireland/Italy** · MEDIUM **Peru/Canada** · HARD **Venezuela/Ecuador** · HARD **Qatar/Bahrain** · LEGEND **Kenya/South Sudan** (Fun Fact Jamhuri Day 12.12.) | Flag Quiz #17: Which One Is Kenya? Can You Get 5/5? 🌍 #shorts | „Who is Ireland? Left, or right?“ · Gewinner a/b/a/b/a | Exploit + Kenia-Tag | ≥ 1.500 n. 3 T |
| **10.12. 16:00** | Labor: Black & White #2 wenn E43 n. 48 h ≥ 1.000, sonst Flashlight #2 wenn E35 n. 3 T ≥ 1.500, sonst Guess the Language #3 | – | „Black and White Flag Quiz #2: Can You Get 5/5? ⚫⚪ #shorts“ | – | Labor-Slot neuer Look (YPP-Abwechslung) | ≥ 1.500 n. 3 T |
| **10.12. 21:00** | Real or Fake #13 (5 Runden) | EASY **Canada** (Ahornblatt mit 9 statt 11 Spitzen) · MEDIUM **Albania** (Adler mit nur einem Kopf) · HARD **Bolivia** (Gelb/Grün vertauscht) · HARD **Ghana** (Stern grün statt schwarz) · LEGEND **Eritrea** (Olivenzweig mit falscher Blattzahl) – alle vorher gegen done/ prüfen | Real or Fake Flag? #13 Spot the Real Canada – Can You Get 5/5? 🧐 #shorts | Gewinner b/a/b/a/b | Exploit | ≥ 1.500 n. 3 T |

## Ideen-Backlog (gerankt)
1. **Zoomed-In Flag Quiz** (Short + Long „Guess the Flag From a Tiny Piece“) – Quibby 265× + Besitzer-Idee; Renderer-Modus `story.reveal = "zoom"` bauen.
2. **Flag Ladder als Serie** – wenn E44 ≥ 1.500 (#2 „Only Noobs Can't Name These 10 Flags“).
3. **RoF #13 Asia Edition (from your comments)** 13.12. 21:00 mit Mongolia (@ツKai).
4. **Odd One Out** (2×2, ThinkBop 24×) – neuer Look.
5. **First to Name the Flag Wins** (2 Countryballs rennen, Studio Seven 20×).
6. **Count with Sound** („Which flag has the MOST stars?“, Ballandia/SoundOfEverything 3–12×).
7. **Christmas Flags / Winter-Edition** ab 15.12. (Schnee-Hintergrund).
8. **Which Country Got Colder? ❄️** – Duell mit echten Rekordwerten.
9. **Qatar-Nationalfeiertag 18.12.** – FD/RoF mit Qatar/Bahrain-Paar.
10. **2026 Year-in-Review Flaggen-Long** (ab 20.12.).

## Für den Produktions-Agenten (heute)
1. **Nachholen (gestern ausgefallen):** MS #9 Kenya (8.12. 12:00) · RoF #12 Armenia (8.12. 21:00) · FD #16 Tanzania (9.12. 12:00) · Flag Ladder #1 (9.12. 16:00) · MS #10 Lebanon (9.12. 21:00). Dazu **Long 7.12. 14:00 „Flag Quiz: Spot the Missing Symbol – 50 Rounds“** (Renderer/Layout wie spot-real-flag-40-1; 15–25 Min., Kapitel). Long 9.12. und alles vom 10.12. erst morgen.
2. Queue 4.–7.12. nicht anfassen außer: in allen Flaggen-Shorts ab 5.12. outroSub → „FOLLOW – #N+1 TOMORROW“ und Pin-Kommentar beginnt mit „Follow for #N+1 tomorrow 🔔“ (Abo-Fix, nur Text, kein Neu-Render nötig falls noch nicht gerendert).
3. Jedes Paar/jeden Fake gegen queue/ und done/ prüfen (14 Tage keine Wiederholung, kein Land 2× am selben Tag inkl. Long). Mongolia/Bhutan/Eswatini/Sri Lanka gesperrt bis 13.12. Jede Fake-Flagge rendern und ansehen: darf keine andere echte Flagge ergeben (Armenia-Fake Rot-Orange-Blau ≠ andere Flagge prüfen; Gabon-Fake; Mauritius-Fake). Keine Israel/Palästina-, Russland/Ukraine-, Taiwan-Flaggen. Fun Facts per Quelle prüfen.
4. Flag Ladder #1: Testrender (Still + 3 Frames) ansehen; ≤ 60 s, ≤ 80 Wörter; bei Renderer-Fehler Slot mit GtL #3 füllen und im Log vermerken.
5. Abstand ≥ 3 h, nie 2 Folgen derselben Serie am selben Tag, Flag Duel nie 16:00, keine erfundenen Prozente.
6. Am Ende **immer** committen („Produktion: 2026-12-04“), auch wenn etwas scheitert – sonst sieht der Manager Ausfälle erst einen Tag später.
