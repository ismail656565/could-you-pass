# Plan – 2026-12-02 (Mi)

Kanal **226 Abos** (report.json 02.12. 04:27; 30.11. 23:59: 206) → **+20 in ≈28,5 h** bei **≈7.960 neuen Views** = **2,5 Abos/1.000** (Ziel ≥ 2,0 erfüllt; 100-Abo-Ziel 31.12. längst erreicht). Aber: Views/Tag halbiert (Vortag ≈17,6k).
Shorts 1.12.: MS #5 Lesotho 1.104 (17 h) · **FD #10 El Salvador 61 (13,5 h) = tot** · GtL #1 Lao 601 (11,5 h) · RoF #7 UAE 1.214 (8,5 h, bester Start des Tages). Science-Long 1 View n. 15 h.
Kommentare: 102 (21 T), 1 neu offen → **1 beantwortet** (6 alte bewusst übersprungen). Kein neuer Fehler-Hinweis.
**Änderungen:** Queue-Lücken gefüllt (5.12. 12:00/16:00-Tausch, 6.12. 21:00, 7.12. komplett). Flag Duel raus aus dem 16:00-Slot (2 von 4 dort tot), alle Flaggen-Duelle ab #15 mit 5 Runden + „Can You Get 5/5?“. Regel „2 Shorts/Tag“ greift NICHT (GtL #1 601 > 300) → 3 Shorts/Tag bleiben.

## TECHNIK-PROBLEM
- Keine fehlgeschlagenen Läufe; Upload 02.12. (FD #11, MS #6, RoF #8) ok, Kommentare gepostet, Konkurrenz-Lauf ok.
- Bekannt: CTR per API HttpError 400 (Thumbnail-Test fällt auf Views/Tag zurück) – kein Fix möglich per API.
- **Queue-Lücken:** 5.12. ohne 12:00-Short, 6.12. ohne 21:00, 7.12. leer → Produktion legt heute an (Tabelle).
- FD #10 + FD #8 jeweils 16:00 und < 100 Views: kein Bug (Upload/Status öffentlich), sondern kein Test-Traffic. Kein Re-Upload (Duplikat-Risiko).

## Zuschauer
- Beantwortet: @gxldexen6514 „4/4“ (GtL #1) → Lob + Frage nach dem nächsten Alphabet (replies.json jetzt 53).
- Weiter übersprungen: @WildlyTrue65 ×2 (eigener Kanal), „cat“, @GabrielAtkinskij, @AxelElvano, @michaeltomassi (Spam/Unsinn).
- Fehler-Hinweis @s_1keb (Map #8, 25.11.) ist alt und beantwortet; kein Faktenfehler.
- Wünsche im Plan: China (UD #3, 4.12.), Japan (RoF #10, 5.12.) – liegen in der Queue, Kommentar „You asked for it“/„From your comments“ gesetzt.
- Scores: 4/4 dominiert weiter (GtL #1 4/4, FD #9 4/4, MS #5 4/4) → LEGEND-Runden noch härter, 5. Runde einführen.

## Diagnose (Videos ≥ 3 T bzw. klare Ausreißer; Flaggen-Short-Median ≈ 2.500 aktuell, Long-Median ≈ 14)
| Video | Views | Ursache | Fix |
|---|---|---|---|
| FD #10 El Salvador (1.12. 16:00) | 61 n. 13,5 h | 2. Duell-Look des Tages 4 h nach MS #5; wie FD #8 (29.11. 16:00, 73). Serie mit 10 identischen Titel-Mustern „The Last One Is Brutal“ → Feed testet kaum | FD nie mehr um 16:00 nach einem 12:00-Duell; FD bekommt 12:00 (5.12. Tausch mit MS #8). Ab FD #15: 5 Runden + „Can You Get 5/5?“ (Swipe-Muster 109×) |
| Science-Long (1.12.) | 1 n. 15 h | Thema fremd für Flaggen-Publikum, Long ohne Short-Verknüpfung → 0 Impressionen | Longs nur noch Flaggen-Spiegel (Flag Blitz #2 3.12., Flag Test 40 5.12.); keine Fach-Quiz-Longs |
| MS #4 Sri Lanka / UD #2 / FD #9 (30.11.) | 2.158 / 1.113 / 1.933 n. 2 T | Look-Ermüdung 4 Shorts/Tag (seit 2.12. auf 3 reduziert) | E37 läuft, Verdict 5.12. |
| Flag Blitz #1 Long (28.11.) | 109 | CTR schwach | #2 mit Besitzer-Thumbnail 3.12. |
- **KPI Abos/1.000:** gesamt 2,5 (Tag) · MS #1 4,2 (59/14,2k) · MS #3 2,7 · UD #1 4,5 (9/2,0k) · RoF #3 3,6 · FD #6 1,7 · RoF #4 1,7 · FD #7 2,3 · Karten-VS 0,25 (eingestellt) · Longs 0. Kein laufendes Format < 0,5 nach ≥ 5 Videos.
- Upside Down hat die beste Abo-Rate pro View → bleibt, Verdict E30 am 5.12.

## Konkurrenz-Gewinner heute (competitors.md 02.12., letzte 30 T)
| # | Video (Kanal) | Views / × | Länge | Muster | → unser Slot |
|---|---|---|---|---|---|
| 1 | „Name the script“ (Chauncey Asks) | 1,74 Mio / 16× | 2:58 | Schrift erkennen, 1 Bild/Frage | Guess the Language #2 (7.12. 16:00 Fallback) |
| 2 | „Smarty pants“ (Your.bummy.quizzes) | 948k / 23× | 1:05 | Prüfungsheft-Look | exam-Look bleibt für Longs |
| 3 | „guess the correct missing latter“ ×2 (Math Quiz) | 296k / 70× + 126k / 30× | 0:55–1:21 | „Was fehlt?“ | Missing Symbol #8 (5.12.) + #9 (7.12.) |
| 4 | „First To Connect The Words Wins“ (Studio Seven) | 101k / 19× | 1:57 | Wettlauf „wer zuerst“ | Backlog #1 „First to Name the Flag Wins“ |
| 5 | „Can You Name The TV Show By a Car?“ (Quibby, 296 Abos) | 82k / 253× | 8:00 | Erkennen an einem Detail | Long-Backlog „Name the Country by One Flag Detail“ |
- Events: Thailand Vatertag 5.12., **Finnland Unabhängigkeitstag 6.12.** (FD #13 Finland jetzt 5.12. 12:00), Burkina Faso 11.12., **Kenia Jamhuri Day 12.12.** (FD Kenya planen), Katar 18.12.

## 3-Tage-Plan (3.–7.12.)
Feste Regeln aller Flaggen-Shorts: flagduel-Renderer, `sfx/music-tension.wav` 0.10, round.think 2.6/2.3/2.0/1.9/1.8, ≤ 30 s / ≤ 80 Wörter, gesprochene Kurz-Erklärung pro Runde, letzte Zeile „Got all five? Hit like, and follow!“, outroSub „Follow for number N+1“, Kommentar „Comment your score /5 AND your country 👇 …“ + „Send this to a friend who thinks they know flags 👀“. cardColors = Standard des Renderers.

| Datum / Slot | Format | Thema | Titel (YouTube) | Fragen + timing | Hook / Gewinner | Warum | Erfolg |
|---|---|---|---|---|---|---|---|
| 3.12. 12 / 14L / 18 / 21 | Queue | MS #7 Argentina · Flag Blitz #2 · Wrong Color #1 · RoF #9 NZ | Queue | Queue | Queue | Exploit / E26b / E33 | Shorts ≥ 1.500 n. 3 T; Long CTR ≥ 3 % |
| 4.12. 12 / 15 / 18 | Queue | FD #12 Chad · UD #3 China (Wunsch) · Flashlight #1 | Queue | Queue | Queue | Exploit / Wunsch / E35 | ≥ 1.500 n. 3 T |
| **5.12. 12:00 (Tausch)** | Flag Duel #13 Finland (Queue, nur publishAt 16:00 → 12:00) | unverändert | unverändert | unverändert | unverändert | FD nie 16:00 nach Duell (Diagnose) + Event 6.12. | ≥ 1.500 n. 3 T |
| 5.12. 14:00 Long | Queue: Spot the Real Flag 40 (E38) | – | Queue | – | – | E38 | > 133 n. 7 T |
| **5.12. 16:00 NEU** | Missing Symbol #8 (**5 Runden**, E39) | EASY **Croatia** (Krone aus 5 Wappen über dem Schachbrett fehlt) · MEDIUM **Guatemala** (Quetzal fehlt im Wappen) · HARD **Zimbabwe** (Simbabwe-Vogel fehlt im weißen Dreieck) · HARD **Ecuador** (Kondor fehlt über dem Wappen) · LEGEND **Saint Vincent and the Grenadines** (2 statt 3 grüne Rauten) | Missing Symbol Flag Quiz #8: Spot the Real Croatia – Can You Get 5/5? 🔍 #shorts | 5 Runden, think 2.6/2.3/2.0/1.9/1.8 | Q1 „Which is the real Croatia? Left, or right?“ · Gewinner a/b/a/b/b | Exploit (MS Abo-Motor 4,2/1k) + Slot-Test 16:00 | ≥ 1.500 n. 3 T, < 70 % 5/5 |
| 5.12. 21:00 | Queue RoF #10 Japan (Wunsch, E39) | – | Queue | – | – | Wunsch | ≥ Ø RoF #4–#9 |
| 6.12. 12 / 15 | Queue | FD #14 Tuvalu · UD #4 Germany | Queue | Queue | Queue | Exploit / E30 | ≥ 1.500 n. 3 T |
| **6.12. 21:00 NEU** | Real or Fake #11 (5 Runden) | EASY **Morocco** (Stern gefüllt grün statt Umriss-Pentagramm) · MEDIUM **Colombia** (3 gleich breite Streifen statt Gelb = halbe Höhe) · HARD **Benin** (grünes Band rechts statt am Mast) · HARD **Bahamas** (Dreieck gelb statt schwarz) · LEGEND **Lithuania** (Reihenfolge Gelb-Rot-Grün statt Gelb-Grün-Rot) | Real or Fake Flag? #11 Spot the Real Morocco – Can You Get 5/5? 🧐 #shorts | 5 Runden | Q1 „Which is the real Morocco? Left, or right?“ · Gewinner b/a/a/b/a | Exploit + Swipe-Muster (WonderQ Lithuania 109×) | ≥ 1.500 n. 3 T, < 70 % 5/5 |
| **7.12. 12:00 NEU** | Flag Duel #15 (5 Runden, neuer Titel E41) | EASY **Belgium/Germany** · MEDIUM **Austria/Latvia** · HARD **Australia/New Zealand** (FD #1 vor 15 T → frei) · HARD **Guinea/Mali** (falls Mali zu frisch: **Ghana/Bolivia**-Check, sonst **Ireland/Côte d'Ivoire**) · LEGEND **Haiti/Liechtenstein** (1936 identisch – Fun Fact sprechen: „They only found out at the 1936 Olympics!“) – Produktion prüft jedes Paar gegen queue/done | Flag Quiz #15: Which One Is Haiti? Can You Get 5/5? 🌍 #shorts | 5 Runden, think 2.6/2.3/2.0/1.9/1.8 | Q1 „Who is Belgium? Left, or right?“ · Gewinner b/a/a/b/a | Exploit + E41 Titel-Test (Score statt „Brutal“) | ≥ 1.500 n. 3 T |
| **7.12. 16:00 NEU** | Labor: **Odd One Out #1 (E40)** wenn Renderer fertig und geprüft, sonst **Guess the Language #2** | OOO: 2×2-Raster, 3× Slovakia + 1× Slovenia, 3× Romania + 1× Chad, 3× Indonesia + 1× Monaco NUR mit sichtbar anderem Seitenverhältnis (sonst raus), 3× Luxembourg + 1× Netherlands. GtL #2: Korean/Japanese, Hindi/Bengali, Amharic/Thai, Tamil/Sinhala („Hello“, make_script_svg.py) | OOO: „Find the Odd Flag Out #1: Slovakia or Slovenia? 🔍 #shorts“ · GtL: „Guess the Language #2: Which One Is Korean? 🔤 #shorts“ | 4 Runden | OOO Q1 „One flag is different. Which one?“ / GtL Q1 „Which one is Korean? Left, or right?“ | Neuer Look für YPP-Abwechslung (ab 7.12. Pflicht) + Chauncey 1,74 Mio | ≥ 1.500 n. 3 T |
| **7.12. 21:00 NEU** | Upside Down #5 | EASY **Spain** (gespiegelt: Wappen an der Flugseite) · MEDIUM **Oman** (gespiegelt: rotes Band rechts) · HARD **Brunei** (180° gedreht: Halbmond oben) · LEGEND **Eritrea** (gespiegelt: Dreieck zeigt zum Mast) | Upside Down Flag Quiz #5: Spot the Real Spain 🙃 #shorts | 4 Runden, think 2.6/2.3/2.0/1.8 | Q1 „Which is the real Spain? Left, or right?“ · Gewinner a/b/b/a | E30-Fortsetzung, beste Abo-Rate (UD #1 4,5/1k) – nur falls E30-Verdict 5.12. nicht ✗, sonst RoF #12 | ≥ 1.500 n. 3 T |

## Ideen-Backlog (gerankt)
1. **Odd One Out** (2×2, ThinkBop 24×) – neuer Look, wichtig für YPP-Abwechslung.
2. **„First to Name the Flag Wins“** – 2 Countryballs rennen (Studio Seven 101k).
3. **Kenya / Jamhuri Day 12.12.** – FD „Which One Is Kenya?“ (Kenya/Malawi, South Sudan/Kenya).
4. **Guess the Language #2/#3** (Chauncey 1,74 Mio „Name the script“; GtL #1 601 n. 11 h, Abo-Daten abwarten).
5. **Spot the Real Flag 40 → wöchentlich**, wenn E38 > 133 n. 7 T.
6. **„Name the Country by One Flag Detail“** Zoom-Long (Quibby 253× bei 296 Abos).
7. **Hidden Country #1** (E34) – Länder in Ländern (Vatikan, Lesotho, San Marino, Gambia).
8. **Flags from your comments** – monatliche Folge nur mit Kommentar-Ländern.
9. **Weirdest Wars in History** (Emu War, Whisky War, Pig War) – neuer Look.
10. **Christmas Flags around the world** (ab 15.12.) / **2026 Year-in-Review exam-Long** (ab 20.12.).

## Für den Produktions-Agenten (heute)
1. Anlegen: **5.12. 16:00 MS #8 Croatia** (5 Runden) · **6.12. 21:00 RoF #11 Morocco** (5 Runden) · **7.12. 12:00 FD #15 Haiti** (5 Runden) · **7.12. 16:00 Odd One Out #1** (nur wenn Renderer gebaut + Testrender visuell geprüft, sonst GtL #2) · **7.12. 21:00 UD #5 Spain** (nur wenn E30 nicht ✗).
2. In der bestehenden Queue nur **2026-12-05-flag-duel-13.json publishAt 16:00 → 12:00** ändern (Finnland-Duell zuerst am Tag).
3. Vor jedem Paar/Fake gegen queue/ und done/ prüfen (14 Tage keine Wiederholung, nicht dasselbe Land 2× am selben Tag inkl. Long). Jede Fake-Flagge rendern und ansehen: sie darf keine echte Flagge ergeben (Ecuador ohne Kondor ≠ Kolumbien? → Wappen bleibt, nur Kondor weg; Benin-Fake darf nicht wie eine andere Flagge aussehen). Keine Israel/Palästina-, Russland/Ukraine-, Taiwan-Flaggen.
4. 5-Runden-Folgen: Titel „… – Can You Get 5/5?“, outroText „GOT 5/5? HIT LIKE“, letzte Zeile „Got all five? Hit like, and follow!“, Kommentar „/5“. Dauer ≤ 32 s, ≤ 80 Wörter.
5. Abstand ≥ 3 h, nie 2 Folgen derselben Serie am selben Tag, Flag Duel nie im 16:00-Slot. Keine erfundenen Prozente.

## Neue Looks gegen „alles sieht gleich aus“ (vidIQ 02.12. 18:00) – Reihenfolge für Labor-Slot 16:00
1. ~~Countryball Duel~~ – KORREKTUR: unser FlagDuel-Renderer zeichnet schon Code-Bälle (src/FlagDuel.tsx, Ball mit Moods) = QuizVolcano-Format läuft bereits. Neuer Look heißt daher: andere Mechanik, nicht andere Figur.
2. **Black & White Flags** – Flagge in Graustufen, Farbe kommt beim Reveal zurück (76×). Fast ohne neuen Renderer machbar.
3. **Count with Sound** – „Which flag has the MOST stars/rays?“ – jeder Stern/Strahl leuchtet mit Klick auf (546k, 12×).
4. **Flagments** – Flagge aus 3–4 Puzzleteilen, die nach und nach erscheinen (7,7×).
5. **Find the Mistake – 10 Flags in 57 s** – Speedrun, 1 Flagge fehlerhaft (9×).

## Beschlossen 02.12. abends (Besitzer-Links via Gemini-Watcher, Bewertung Manager) – Bau-Reihenfolge
Shorts:
1. **Flag Ladder – Can You Get All 10?** (Leiter 1–10 grün→rot, ~5 s/Flagge, Ball-Gag in der Mitte, Loop-Ende) – Belege: 2Kj37F2bevY + vidIQ „All 10 Flags“ 66×. Neuer Renderer, 16:00-Labor.
2. **Zubehör-System für Bälle** (Krone/Sonnenbrille für Gewinner, Schal/Eis, Länder-Hüte) – Belege 2xmWr1wY4Zo, ZRxeeCI0nrA.
3. **Which Country Got Colder? ❄️** (Duell, Verlierer friert ein, echte Rekord-Tiefstwerte mit Quelle) – 21:00-Slot, Schnee-Hintergrund.
4. **Which Flag Has the Most Red?** (Duell mit Balken auf echten %-Wert, aus SVG in offiziellen Proportionen berechnet; Serie Rot/Grün/Blau) – Beleg JeIJ_XQIWmY.
5. Missing Symbol Story (Globee Purple 4 Mio) – danach.
Longs:
6. **Last Plane Flag Quiz** (12 Bälle, nur wer erkannt wird, darf an Bord, Überlebenden-Zähler, „Comment your country for Part 2“) – Beleg CtHrEN4RWCI.
Abgelehnt: Love/Hate-Länderbeziehungen (79dG_2uOmeQ, Politik), Minecraft-/Fremd-Hintergründe (wiederverwendete Inhalte), 3D-Comedy-Sketche (nicht automatisierbar).
- Zuschauer-Wunsch 02.12. (@Beanstalk-key): **Armenia** in eine der nächsten Real-or-Fake-Folgen (z. B. RoF #12, Fake = Streifen vertauscht), im Kommentar „From your comments: Armenia“.
