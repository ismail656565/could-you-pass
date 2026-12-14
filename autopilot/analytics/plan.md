# Plan – 2026-12-14 (Mo)

Report 13.12. 02:36 → 14.12. 02:25 (≈ 24 h): **383 Abos** (+10) bei **≈ 13.400 neuen Views** = **0,75 Abos/1.000**. Die Reichweite bleibt stabil (≈ 13k/Tag), die Abo-Quote bleibt schwach. Das Ziel ≥ 2,0 bis 15.12. wird verfehlt.
**Neuer Gewinner:** Der Hand-Long des Besitzers „12 Countryballs vs a Sinking Cruise Ship — Only 6 Seats!“ hat nach ≈ 28 h **1.721 Views** (+1.664 in 24 h, 7:03 min). Er ist damit schon jetzt der stärkste Long des Kanals, ≈ 8× so viel wie V3-Long #1 (216 n. 7 T). Die Verdict-Schwelle (1.000 n. 3 T) ist nach 1,2 T erreicht.
**UD #6 India** wächst weiter: **13.843** (+3.947 in 24 h) – bester Short seit MS #1.
Kommentare: 2 beantwortet, 1 Fehler-Hinweis bestätigt und im Code behoben (Aussprache „Niger“), 5 übersprungen.

## TECHNIK-PROBLEM
- **Behoben (Aussprache):** Die Kokoro-Stimme spricht „Niger“ englisch als „NIGH-jer“. Eine Zuschauerin hat das in FD #20 Malta (13.12.) als Schimpfwort gehört („She said the n word“). Fix in `autopilot/autopilot.py`: Neue Funktion `speech_fix()` in `kokoro_wav()`. Sie ersetzt in der **Stimme** (nicht im Bildschirmtext) `Niger` → „Nee-zhair“ (offizielle Aussprache). Das gilt für alle Generatoren (Flag Duel, Flashlight, Gameshow, Long V3, Growth, Wildly True). Betroffen ist als Nächstes RoF #19 USA (22.12., Niger-Runde). FD #20 ist schon veröffentlicht und bleibt (eine Neuvertonung ist nicht möglich, ohne das Video neu hochzuladen).
- Log 13./14.12.: alle Läufe grün, 3 Shorts für 14.12. geplant (UD #7 12:00 · WC #5 16:00 · RoF #15 21:00; QA 26,4–27,6 s). Der CTR-Abruf liefert weiter HttpError 400 (bekannt). vidIQ: weiter kein Guthaben (Abfrage 14.12. abgelehnt).

## Zuschauer
- Beantwortet (2): @RazeRagnarok (5/5 bei WC #3 → nach der kniffligsten Flagge gefragt), @Stargirl-1.2.3 (Hinweis Aussprache → bedankt, „Niger = nee-ZHAIR“, Fix angekündigt).
- Übersprungen (5): leere Kommentare (@elsiebenitez4117, @KurtRussellMCamama, @MehdiDeyan), Emoji-Kette (@BaatarBatchimeg-l8m), Spam (@ionlyhaveswag); dazu bleiben „/“ und „cat“ bewusst offen.
- Fehler-Hinweise: 1 neu (Aussprache, bestätigt). Der alte Map-#8-Hinweis ist erledigt (Format eingestellt).
- Wünsche: keine neuen. Vatikan (RoF #16, 16.12.) und Mexiko (RoF #17, 19.12.) sind eingeplant.

## Diagnose (Videos ≥ 3 T; analytics_v2 14.12.: 72-h-Median UD 8.512 · MS 3.545 · WC 3.745 · FD 2.754 · RoF 2.291)
- Alle Shorts vom 11.12. (erster Diät-Tag) liegen **über** ihrem Format-Median: UD #6 India 13.843 · FD #18 4.638 · MS #11 4.252. Damit gibt es keinen neuen Flop ≥ 3 T. Die Flops vom 8.–10.12. (34–46 s) sind im Plan vom 13.12. diagnostiziert (Ursache Länge, Fix E51).
- Frühe Warnzeichen (< 3 T, nur beobachten): **Flashlight #2** 1.607 n. 15 h (16:00-Slot; #1 hatte 2.341 n. 2,1 T) und **MS #12 Somalia** 1.287 n. 10 h (21:00-Slot, unbekanntes Titelland – gleiches Muster wie MS #9 Kenya). Das Titelland ist der wahrscheinliche Grund. Fix: Bei MS nur noch bekannte Titelländer (MS #16 Brazil, #17 Cambodia ✓).
- **Abos/1.000 je Format** (analytics_v2): UD 2,37 · WC 2,13 · MS 1,83 · RoF 1,82 · FD 1,58 · Flashlight 2,42 (n=2) · TrueSize 0,42 / alte Quiz 0,26 (beide eingestellt). Kein aktives Format < 0,5.
- **Kanal-KPI 0,75/1k (24 h)**. Ursache: Die Views kommen zu 95 % aus dem Shorts-Feed, zu einem großen Teil aus PH/IN/ID-Publikum mit schwacher Abo-Neigung; UD #6 India bringt Views, aber kaum Abos. Fix 1: Der Follow-Satz steht ab 14.12. in jedem Short mit geplanter Folge (wirkt ab heute). Fix 2 (neu): Der Countryball-Long zeigt, dass Story-Longs Klicks holen – Longs binden Abos stärker als Shorts → Vorschlag an den Besitzer (siehe Backlog #1).
- Ziel 500 Abos bis 31.12. braucht ≈ 7/Tag; aktuell ≈ 10/Tag (24 h) bzw. ≈ 6/Tag (Schnitt) ◐.

## Konkurrenz-Gewinner heute (competitors.md 14.12., 24 Kanäle – Liste seit 13.12. unverändert)
| # | Video (Kanal) | Views / × | Länge | Muster | → unser Slot |
|---|---|---|---|---|---|
| 1 | „Can You Name The TV Show By a Car?“ (Quibby, 311 Abos) | 99k / 292× | 8:00 | Ausschnitt statt Ganzes | Backlog Zoomed-In Flag |
| 2 | „guess the correct missing latter“ (Math Quiz) | 435k / 90× | 0:55 | ein fehlendes Element | MS-Serie (#18 am 24.12.) |
| 3 | „Can You Name F1 Track From Above?“ (Dopamine Quiz, 460 Abos) | 32k / 43× | 8:50 | nur der Umriss | E49 Shape (Backlog #2) |
| 4 | „First To Connect The Words Wins 🚨“ (Studio Seven) | 101k / 21× | 1:57 | Duell-Rahmen „first to …“ | Kicker „FIRST TO 4/4 WINS“ in FD |
| 5 | „Can You Guess the Anime from These Bad Drawings?“ (Clue Senpai) | 122k / 13× | 17:35 | absichtlich schlecht gezeichnet | Backlog Badly Drawn Flag |

## 3-Tage-Plan
**13.–15.12. sind fertig produziert** (13.12.: FD #20 Malta 12:00 · Flashlight #2 16:00 · MS #12 Somalia 21:00 | 14.12.: UD #7 Brazil · WC #5 USA · RoF #15 Bahrain | 15.12.: FD #21 Cuba · Flag Detective #1 · MS #13 Liberia). Heute wurde dort nur der Follow-Satz ergänzt.
**Neu: 24.–26.12.** Wird am 15.12. nach dem E51-Verdict angelegt, nicht heute. Feste Regeln: flagduel-Renderer, sfx/music-tension.wav, 4 Runden, ≤ 30 s, think 2,0/2,0/1,9/2,2, Antwortzeile ≤ 6 Wörter, letzte Zeile „Follow for number N+1!“, Pin „Comment your score /4 AND your country 👇“, 7-Tage-Regel per Skript, Fake ≠ echte Flagge.

| Datum / Slot | Format | Inhalt | Titel | Hook / 1. Frage | Warum | Erfolg |
|---|---|---|---|---|---|---|
| **24.12. (Do) 12:00** | Upside Down #12 | Titelland **Canada** (Ahornblatt kopfüber = sofort sichtbar; CA zuletzt 10.12. ✓) + 3 Flips aus freien Ländern | Upside Down Flag Quiz #12: Spot the Real Canada – Can You Get 4/4? 🙃 #shorts | „One flag is upside down. Which is the real Canada?“ | UD = bester Median (6.085) + Abos/1k 2,34; Kanada = Top-Land | ≥ 4.000 n. 3 T |
| 24.12. 16:00 | Real or Fake #20 | Titelland **Libya** (Unabhängigkeitstag 24.12.; Halbmond/Stern gespiegelt oder Farbtausch, ≠ echte Flagge) | Real or Fake Flag? #20 Spot the Real Libya – Can You Get 4/4? 🧐 #shorts | „Only one is real. Which is the real Libya?“ | Event; RoF-Serie läuft weiter | ≥ 2.200 n. 3 T |
| 24.12. 21:00 | Missing Symbol #18 | Titelland **Saudi Arabia** (Schwert fehlt; Schrift bleibt) – falls < 7 T: **Portugal** | Missing Symbol Flag Quiz #18: Spot the Real Saudi Arabia – Can You Get 4/4? 🔍 #shorts | „Something is missing. Which is the real Saudi Arabia?“ | MS #17 verspricht #18; Konkurrenz #2 | ≥ 2.300 n. 3 T |
| **25.12. (Fr) 12:00** | Flag Duel #27 | Titelland **Norway** (LEGEND Norway/Iceland; NO zuletzt 18.12. als Fake = 7 T ✓) | Flag Quiz #27: Which One Is Norway? Can You Get 4/4? 🌍 #shorts | „Which one is <EASY-Land>? Left, or right?“ | FD #13 Finland (Nordland) = 7.563; Feiertags-Ruhe ohne Weihnachtskitsch | ≥ 3.000 n. 3 T |
| 25.12. 16:00 | Wrong Color #11 | Titelland **France** (Blau → Grün; prüfen ≠ echte Flagge) + 3 freie Länder | Flag Quiz: Which Color Is Wrong? #11 Spot the Real France 🎨 #shorts | „One color is wrong. Which is the real France?“ | WC 2. bester Median (4.217) | ≥ 2.500 n. 3 T |
| 25.12. 21:00 | Real or Fake #21 | Titelland **Italy** (gespiegelt ergibt Fake, aber NICHT Grün→Blau = Frankreich) | Real or Fake Flag? #21 Spot the Real Italy – Can You Get 4/4? 🧐 #shorts | „Only one is real. Which is the real Italy?“ | bekanntes Land | ≥ 2.200 n. 3 T |
| **26.12. (Sa) 12:00** | Upside Down #13 | Titelland **Pakistan** (Halbmond-Flip; pk zuletzt 19.12. = 7 T ✓) | Upside Down Flag Quiz #13: Spot the Real Pakistan – Can You Get 4/4? 🙃 #shorts | „One flag is upside down. Which is the real Pakistan?“ | UD-Exploit; großes Zuschauerland | ≥ 4.000 n. 3 T |
| 26.12. 16:00 | **E49 Shape #1** (nur wenn der Shape-Modus bis dahin gebaut ist), sonst Missing Symbol #19 **Greece** (Kreuz fehlt) | 4 Umrisse (Italy/Japan/Chile/Egypt), je A/B, 22–26 s | Guess the Country by Its Shape #1 – Italy, Japan, Chile? 🗺️ #shorts | „Only the shape. Which country is this?“ | Experiment; Hecate 1,1 Mio + Dopamine Quiz „From the Outline“ 14–43× | ≥ 2.300 n. 3 T UND stayed ≥ 60 % |
| 26.12. 21:00 | Flag Duel #28 | Titelland **Ireland** (LEGEND Ireland/Côte d'Ivoire; IE zuletzt 15.12. ✓) | Flag Quiz #28: Which One Is Ireland? Can You Get 4/4? 🌍 #shorts | „Which one is <EASY-Land>? Left, or right?“ | FD-Serie; Kicker „FIRST TO 4/4 WINS“ | ≥ 2.300 n. 3 T |

Kein automatischer Long (Pause bis zur Besitzer-Freigabe). Die Story-Longs des Besitzers laufen von Hand – Cruise Ship ist der Beleg, dass dieser Weg zieht (Backlog #1).

## Ideen-Backlog (gerankt)
1. **Countryball-Story-Long-Serie (Besitzer-Format)** – „12 Countryballs vs a Sinking Cruise Ship — Only 6 Seats!“ 1.721 Views n. 28 h (7 min), bester Long-Start des Kanals. Muster: Gruppe Countryballs + Katastrophe + Knappheit im Titel („Only 6 Seats“). Nächste Ideen: „…vs a Falling Elevator — Only 3 Parachutes“, „…on a Sinking Island — Only 1 Boat“, „…in a Lifeboat — Who Gets Thrown Out?“. Besitzer entscheidet (Hand-Produktion).
2. **E49 Guess the Country by Its Shape** – zwei unabhängige Belege (Hecate 23×, Dopamine Quiz „Outline“ 14–43×). Braucht einen eigenen Bau-Lauf (Shape-Modus mit Globe3D/truesize.json).
3. **Follow-Satz + Endkarte „FOLLOW FOR #N+1“ auch im Bild** – falls die Abo-Quote bis 16.12. nicht ≥ 1,5 steigt.
4. **Zoomed-In Flag Quiz** (Quibby 286×; Growth-V1 „Flag Zoom“ ist produktionsfähig).
5. **Guess the Badly Drawn Flag** (Clue Senpai 13–15×), ≤ 25 s.
6. **UD + WC abwechselnd im 12:00-Slot** (beste Mediane 6.085 / 4.217).
7. **V3-Long #2 „Guess the Flag – 50 Rounds, Easy to Impossible“** – nur mit Besitzer-Freigabe.
8. **Odd One Out** (3–4 Flaggen, eine passt nicht), ≤ 25 s.
9. **Which Flag Has the MOST Stars?** (1-Frage-Ego-Hook, ≤ 20 s).
10. **Countryball-Quiz-Wende** (E52 ✗ als reine Story; nur als Quiz-Variante „Who won?“, braucht Renderer).

## Für den Produktions-Agenten (heute, 14.12.)
1. **Heute KEINE neuen Queue-Items.** Die Queue steht bis 23.12. Die Tage 24.–26.12. legt der Lauf am 15.12. nach dem E51-Verdict an (Tabelle oben).
2. **Aussprache-Fix nicht zurückdrehen** (`SPEECH_FIXES` in autopilot.py). Wenn ein Land in der Stimme falsch oder anstößig klingen kann, dort einen Eintrag ergänzen – nie den Bildschirmtext ändern. Kandidaten zum Gegenhören beim nächsten Render: Niger (jetzt gefixt), Qatar, Nauru, Cabo Verde, Côte d'Ivoire.
3. Weiter gilt: ≤ 30 s, 4 Runden, „Follow for number N+1!“ nur bei geplanter Folge, Pin „first to 4/4 wins“, 7-Tage-Regel per Skript, Fake ≠ echte Flagge.
4. Bei MS/RoF nur bekannte Titelländer (MS #12 Somalia und MS #9 Kenya starteten am schwächsten).
5. Die Hand-Uploads des Besitzers (Countryballs Elevator/Cruise Ship, Dinner Bill, Zd0TLx5-ehA, TB08SPmIJ0c) nicht anfassen.
