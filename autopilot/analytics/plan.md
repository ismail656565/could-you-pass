# Plan – 2026-12-11 (Fr)

Report 10.12. 06:39 → 11.12. 04:12 (≈ 21,5 h): **362 Abos** (+10) bei ≈ 4.800 neuen Views = **≈ 2,1 Abos/1.000** (über 30 h seit 9.12. 22:27: +11 Abos / ≈ 4.950 Views = 2,2/1k). Damit ist das KPI-Ziel ≥ 2,0 zum ersten Mal seit dem 8.12. erreicht → **E47 (gesprochenes „Follow for number N+1!“) ✓, bleibt Standard.**
Die Reichweite ist weiter das Problem: ≈ 5.000 Views/Tag statt 11.000–16.000. Die Shorts vom 10.12. (noch 34–41 s, vor der Längen-Diät gerendert) liegen nach ≈ 1 Tag bei 840–1.160. Ab heute laufen nur noch Shorts mit 25–26 s (QA-Log: FD #18, UD #6, MS #11). Ein Urteil über die Diät (E51) gibt es am 15.12.
Kommentare: 9 offen → **0 Antworten** (alle Spam, leer oder vom eigenen Studio-Kanal), keine neuen Fehler-Hinweise.
**Neues Signal:** Der Hand-Upload des Besitzers „Countryballs Stuck in an Elevator 💀“ (10.12. 23:18 UTC, 40 s) hatte nach ≈ 5 h schon **980 Views**. Das ist der schnellste Start seit dem 7.12. Er wird beobachtet und entscheidet über E52 (Countryball-Story-Format, siehe Backlog #1).

## TECHNIK-PROBLEM
- Keine Fehlläufe. Alle Läufe 10./11.12. sind grün: 3 Shorts für den 11.12. hochgeladen und geplant, QA-Dauer 25,3–25,8 s, die Kommentare laufen. Kein Long (Pause), also planmäßig.
- CTR-Abruf liefert weiter HttpError 400 (bekannt, die Werte kommen aus Studio).
- vidIQ: kein Guthaben (Abfrage heute abgelehnt, 0 Credits verbraucht). Keine weiteren vidIQ-Aufrufe, bis der Besitzer Guthaben nachkauft.
- Hinweis Planung: Die Queue reicht 10 Tage voraus (bis 20.12.). Änderungen wie E51 werden erst nach 1–10 Tagen sichtbar. **Bis zum E51-Verdict am 15.12. die Queue nicht über den 23.12. hinaus verlängern.**

## Zuschauer
- Beantwortet: 0. Übersprungen (9): @WildlyTrue65 ×2 (eigener Studio-Kanal), @ionlyhaveswag und @GabrielAtkinskij und @AxelElvano-o9i (Kauderwelsch/Spam), „/“, „cat“, „uhijh“, ein leerer Kommentar.
- Fehler-Hinweise: keine neuen. Map #8 (25.11.) ist längst erledigt, das Format ist eingestellt.
- Wünsche: keine neuen. Schon eingeplant: Vatikan (RoF #16, 16.12.) und Mexiko (RoF #17, 19.12.). @ObaidKhan „can I have 14th part“ (RoF #13) → RoF #14 kommt am 12.12. (wurde gestern beantwortet).

## Diagnose (Videos ≥ 3 T; Shorts-Median 72 h: UD 3.656 · MS 3.015 · FD 2.758 · RoF 2.291)
| Video | Views | Länge | Ursache | Fix |
|---|---|---|---|---|
| MS #9 Kenya (8.12. 12:00) | 1.228 | 36 s | über 30 s, Titelland Kenia im 12:00-Slot zu wenig bekannt, Reichweiten-Einbruch | ≤ 30 s (läuft), 12:00 nur Top-60-Länder |
| B&W #1 (8.12. 16:00) | 1.030 | 30 s | trotz 30 s schwach: graue Flaggen nehmen die Farbe, also den Haken in der 1. Sekunde, Abos 0,98/1k | **B&W eingestellt** (keine Folge #2) |
| RoF #12 Armenia (8.12. 21:00) | 1.082 | 36 s | 36 s, 21:00-Slot, Armenien kaum gesucht | ≤ 30 s, bekanntes Titelland |
| Jung (1–2 T): FD #16 Tanzania 1.532 · Flag Ladder #1 1.578 (46 s) · MS #10 Lebanon 1.149 · FD #17 Kenya 837 (41 s) · WC #3 Japan 1.158 (34 s) · RoF #13 Canada 1.039 (36 s) | 840–1.580 | 34–46 s | alle vor der Längen-Diät produziert; gleiche Ursache wie oben | erste kurze Shorts (25–26 s) ab heute; Verdict 15.12. |
- **Abos/1.000 je Format** (analytics_v2 11.12.): UD 2,28 · MS 2,02 · RoF 1,88 · FD 1,76 · WC 1,68 · Flashlight 2,43 (n=1) · B&W 0,98 (n=1) · TrueSize 0,36 / alte Quiz 0,35 (bleiben eingestellt). Kein aktives Format < 0,5 nach ≥ 5 Videos.
- Kanal: ≈ 2,1–2,2/1k (Ziel ≥ 2,0 bis 15.12. → im Kurs). Abo-Zwischenziel 500 bis 31.12. braucht ≈ 7/Tag; aktuell ≈ 8–11/Tag ✓.
- Vergleich Hand-Uploads: Zd0TLx5-ehA „5 Flags Without Their Symbols“ 912 n. 2 T (flacht ab); **Countryballs Elevator 980 n. 5 h** (stärkster Start).

## Konkurrenz-Gewinner heute (competitors.md 11.12.; vidIQ ohne Guthaben)
| # | Video (Kanal) | Views / × | Länge | Muster | → unser Slot |
|---|---|---|---|---|---|
| 1 | „Can You Name The TV Show By a Car?“ (Quibby, 309 Abos) | 95k / 279× | 8:00 | Ausschnitt statt Ganzes | Zoomed-In-Flaggen (Backlog #3) |
| 2 | „guess the correct missing latter“ (Math Quiz) | 426k / 94× | 0:55 | ein fehlendes Element finden | MS #16 Brazil (21.12. 12:00), MS #17 Cambodia (23.12.) |
| 3 | „Guess the Video Game from Bad Drawings“ / „Anime from Bad Drawings“ (Clue Senpai, 1,9k) | 131k / 15× · 116k / 14× | 16–18 min | absichtlich schlecht gezeichnet, Humor + Raten | Backlog #4 „Guess the Badly Drawn Flag“ |
| 4 | „Name the Gold State: 50 U.S. Map Questions, Easy to Hard“ (Trivia Square) | 153k / 15× | 18:17 | Suchtitel + „Easy to Hard“-Stufen | Muster für V3-Long #2 (nur mit Besitzer-Freigabe) |
| 5 | „First To Connect The Words Wins 🚨“ (Studio Seven) | 101k / 23× | 1:57 | Duell-Rahmen „first to …“ | Kicker „FIRST TO 4/4 WINS“ in FD #25/#26 |

## 3-Tage-Plan (Queue steht bis 20.12.; heute anlegen: 21.–23.12.)
Feste Regeln für alle Flaggen-Shorts: flagduel-Renderer, Musik wie in der jeweiligen Serie (MS/UD/WC/RoF/FD = sfx/music-tension.wav bzw. wie bisher), **4 Runden, ≤ 30 s** (think 2,0 / HARD 1,9 / LEGEND 2,2, outro 0,5, Antwortzeile ≤ 6 Wörter). Schluss „Follow for number N+1!“ nur, wenn N+1 wirklich geplant ist, sonst „Go again!“. Pin „Comment your score /4 AND your country 👇“. Lösungsseiten nie streng abwechselnd. Fake ≠ echte Flagge (Kontaktbogen). Jedes Land ≥ 7 T nicht wiederholt, auch Nebenländer. Kein Long (Pause bis zur Besitzer-Freigabe).

| Datum / Slot | Format | Inhalt | Titel | Hook / 1. Frage | Warum | Erfolg |
|---|---|---|---|---|---|---|
| **21.12. (Mo) 12:00** | Missing Symbol #16 | Titelland **Brazil** (Sternenkugel fehlt; BR zuletzt 14.12. = 7 T ✓; nicht der MS-#6-Fake) + 3 Detail-Fakes aus freien Ländern | Missing Symbol Flag Quiz #16: Spot the Real Brazil – Can You Get 4/4? 🔍 #shorts | „Something is missing. Which is the real Brazil?“ | Exploit: MS Abos/1k 2,02, Median 3.015; Konkurrenz #2; Brasilien bekannt | ≥ 3.000 n. 3 T |
| 21.12. 16:00 | Wrong Color #9 | Titelland **India** (Safran → Rot; prüfen ≠ echte Flagge) + 3 freie Länder (z. B. Iceland, Colombia, Nigeria) | Flag Quiz: Which Color Is Wrong? #9 Spot the Real India 🎨 #shorts | „One color is wrong. Which is the real India?“ | Indien = Top-3-Zuschauerland; WC 1,68/1k | ≥ 2.300 n. 3 T |
| 21.12. 21:00 | Flag Duel #25 | Titelland **Japan** (LEGEND Japan/Bangladesh oder Palau; JP zuletzt 12.12. ✓); übrige Paare nur aus Ländern ≥ 7 T frei | Flag Quiz #25: Which One Is Japan? Can You Get 4/4? 🌍 #shorts | „Which one is <EASY-Land>? Left, or right?“ | Exploit FD + sehr bekanntes Land | ≥ 2.300 n. 3 T |
| **22.12. (Di) 12:00** | Upside Down #11 | Titelland **South Korea** (Flagge kopfüber: Trigramme + Taegeuk vertauscht = klar sichtbar; KR zuletzt 14.12. ✓) + 3 Flips aus freien Ländern | Upside Down Flag Quiz #11: Spot the Real South Korea – Can You Get 4/4? 🙃 #shorts | „One flag is upside down. Which is the real South Korea?“ | UD bester 72-h-Median (3.656) + bestes Abos/1k (2,28) | ≥ 3.500 n. 3 T |
| 22.12. 16:00 | **E49 Shape #1 (Experiment)** | „Guess the Country by Its Shape“: 4 Umrisse aus src/data/truesize.json (Italy, Japan, Chile, Egypt – frei prüfen), je 2 Antwortmöglichkeiten, 0:22–0:26, feste Optik, Auflösung färbt den Umriss in der Flagge ein | Guess the Country by Its Shape #1 – Italy, Japan, Chile? 🗺️ #shorts | „Only the shape. Which country is this?“ | Explore: Hecate 1,1 Mio/23× (vidIQ 08.12.); Detective-Test endet 19.12. → ein neues Format zur Zeit | ≥ 2.300 n. 3 T UND stayed ≥ 60 % |
| 22.12. 21:00 | Real or Fake #18 | Titelland **USA** (Sterne/Streifen-Fehler klar sichtbar, nicht der WC-#5-Grün-Fake) + 3 freie Länder | Real or Fake Flag? #18 Spot the Real USA – Can You Get 4/4? 🧐 #shorts | „Only one is real. Which is the real USA?“ | USA = größtes Zuschauerland (58k Views); vidIQ „Is This the US Flag?“ 6,7× | ≥ 2.300 n. 3 T |
| **23.12. (Mi) 12:00** | Flag Duel #26 | Titelland **Egypt** (LEGEND Egypt/Iraq oder Yemen; Indonesia unmöglich: Monaco/Poland laufen in FD #24 am 20.12. = 3 T), Kicker „FIRST TO 4/4 WINS“ | Flag Quiz #26: Which One Is Egypt? Can You Get 4/4? 🌍 #shorts | „Which one is <EASY-Land>? Left, or right?“ | bekanntes Land, EG zuletzt 14.12. ✓; Konkurrenz #5 (Duell-Rahmen) | ≥ 2.800 n. 3 T |
| 23.12. 16:00 | Flag Detective #4 **nur bei E48 ✓** (sonst Wrong Color #10 Peru) | 5 Fälle, Länder ≠ #1–#3 | Flag Detective #4: Can You Spot Every Fake? 🔎 #shorts | wie #3 | Fortsetzung nur mit Beleg | ≥ 2.300 n. 3 T |
| 23.12. 21:00 | Missing Symbol #17 | Titelland **Cambodia** (Angkor Wat fehlt; prüfen ≠ echte Flagge) + 3 Detail-Fakes | Missing Symbol Flag Quiz #17: Spot the Real Cambodia – Can You Get 4/4? 🔍 #shorts | „Something is missing. Which is the real Cambodia?“ | MS-Serie; MS #16 verspricht „#17“ | ≥ 2.300 n. 3 T |

Experiment-Logik: E49 ändert nur das Format (gleiche Länge, gleiche Musik, 16:00-Slot). Stopp nach 3 Folgen unter dem 16:00-Median (≈ 2.300).

## Ideen-Backlog (gerankt)
1. **E52 Countryball-Story-Short** (Hand-Upload des Besitzers 980 Views n. 5 h): Wenn er nach 3 T ≥ 3.000 hat → eigene Serie (Countryballs + Quiz-Wende „Who won?“, Weirdest Wars in History, Notiz 30.11.). Braucht einen neuen Renderer, also nur nach Absprache.
2. **E49 Guess the Country by Its Shape** – gestartet am 22.12.
3. **Zoomed-In Flag Quiz** (Quibby 279×; Growth-V1 „Flag Zoom“ ist produktionsfähig) – nach dem E49-Verdict.
4. **Guess the Badly Drawn Flag** (Clue Senpai „Bad Drawings“ 15×) – als Short ≤ 25 s, eigene Zeichnungen.
5. **UD + MS abwechselnd im 12:00-Slot** (höchste Mediane + Abos/1k).
6. **V3-Long #2 „Guess the Flag – 50 Rounds, Easy to Impossible“** – nur mit Besitzer-Freigabe (Trivia-Square-Muster „Easy to Hard“).
7. **Winter-/Nordländer-Edition** um den 24.–26.12. (ohne Weihnachtskitsch; Finnland/Norwegen/Island ≥ 7 T frei prüfen).
8. **Odd One Out** (3–4 Flaggen, eine passt nicht), ≤ 25 s.
9. **Which Flag Has the MOST Stars?** (1-Frage-Ego-Hook, ≤ 20 s).
10. Event-Länder: Katar/Niger ab 21.12. frei (Nationaltage am 18.12. verpasst, nur noch als normales Titelland); Libyen (24.12. Unabhängigkeitstag) als 12:00-Titel prüfen.

## Für den Produktions-Agenten (heute)
1. Anlegen: **21.12.** MS #16 Brazil (12:00) · WC #9 India (16:00) · FD #25 Japan (21:00) · **22.12.** UD #11 South Korea (12:00) · **E49 Shape #1** (16:00) · RoF #18 USA (21:00) · **23.12.** FD #26 Egypt (12:00) · Detective #4 ODER WC #10 Peru (16:00; das Verdict E48 fällt erst am 22.12. → heute **WC #10 Peru anlegen**, Detective #4 nur am 22.12. nachziehen, wenn #1–#3 die Kriterien erfüllen) · MS #17 Cambodia (21:00).
2. **E49 Shape:** Wenn es noch keinen Shape-Modus im Renderer gibt und er nicht klein und sicher einzubauen ist (Umrisse aus truesize.json, 9:16, Antwort A/B, Auflösung mit Flagge), dann 22.12. 16:00 = **RoF #19 Philippines** (PH ≥ 7 T frei, nicht der UD-#3-Fake) und im Log vermerken. Niemals ein Long über FlagDuel.
3. Alle Shorts **≤ 30 s, 4 Runden**, nach dem Rendern die QA-Dauer prüfen. Kein Short > 30 s.
4. Für jedes Land die 7-Tage-Regel prüfen (inkl. Nebenländer, per Skript), Fakes per Kontaktbogen gegen echte Flaggen prüfen (Indien Rot statt Safran, Kambodscha ohne Tempel, Brasilien ohne Kugel, Peru-Farbfake).
5. E47-Satz: MS #16 → „Follow for number 17!“ (MS #17 am 23.12. geplant), FD #25 → „Follow for number 26!“ (23.12.), sonst „Go again!“ / outroSub „FOLLOW FOR MORE“.
6. Black-and-White-Format nicht mehr einplanen (B&W #1: 1.030 Views, 0,98/1k).
7. Die Hand-Uploads des Besitzers (Zd0TLx5-ehA, TB08SPmIJ0c, Countryballs Elevator) nicht anfassen.
