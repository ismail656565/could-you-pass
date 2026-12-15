# Plan – 2026-12-15 (Di)

Report 14.12. 02:25 → 15.12. 03:36 (≈ 25 h): **388 Abos** (+5) bei nur **≈ 8.000 neuen Views** = **0,63 Abos/1.000**. Die Reichweite fällt wieder (13,4k → 8k/Tag), und das KPI-Ziel ≥ 2,0 zum 15.12. ist verfehlt.
**E51-Verdict (≤ 30 s / 4 Runden): ✓.** Die 9 Diät-Shorts vom 11.–13.12. haben einen Median von **3.402 Views** (Spanne 1.780–14.069). Die 34–46-s-Shorts vom 8.–10.12. lagen bei 1.078–1.878. Die Regel bleibt fest.
**Neues Problem: Die Videos sterben nach ≈ 48 h.** UD #6 India bekam nur noch +226 Views in 24 h (Vortag +3.947). Der Countryball-Long „Cruise Ship“ steht bei 1.734 (+13 in 24 h). Die Tageskurve hängt damit fast nur am 12:00-Short des Tages.
Kommentare: 2 beantwortet (beide Flashlight #2, richtige Lösung Bhutan), 6 übersprungen (leer/Emoji/Spam). Kein neuer Fehler-Hinweis.

## TECHNIK-PROBLEM
- Keins. Log 14./15.12.: Alle Läufe sind grün. Die 3 Shorts für 15.12. sind hochgeladen und geplant (FD #21 12:00 · Flag Detective #1 16:00 · MS #13 21:00; QA 25,3–27,6 s, alle ≤ 30 s). Die Kommentare für RoF #15, UD #7 und WC #5 sind gepostet. Der CTR-Abruf liefert weiter HttpError 400 (bekannt, harmlos). vidIQ hat weiter kein Guthaben, heute also kein Abruf.
- Die Queue reicht bis 23.12. (27 Items). **Heute werden 24.–26.12. angelegt (Tabelle unten).**

## Zuschauer
- Beantwortet (2): @Tristandelossantos2017 „Bhutan“ und @ThakshilaPriyadarshani-u1l „Its bhutan“. Beide haben die Mystery-Flagge aus Flashlight #2 richtig. Wir haben bestätigt und eine Gegenfrage gestellt.
- Übersprungen (6): leere Kommentare (@elsiebenitez4117, @KurtRussellMCamama, @MehdiDeyan), eine Emoji-Kette (@BaatarBatchimeg-l8m), Spam (@ionlyhaveswag) und „/“ (@undraaundraa6072).
- Fehler-Hinweise: keine neuen. Der Niger-Fix ist aktiv (SPEECH_FIXES).
- Wünsche: keine neuen. Vatikan (16.12.) und Mexiko (19.12.) sind eingeplant.

## Diagnose (Videos ≥ 3 T; Format-Mediane aus dem Report: UD 6.158 · MS 3.605 · FD 2.757 · RoF 2.376 · WC 1.397*)
*Der WC-Median ist durch die 34–35-s-Folgen vor der Diät verzerrt.
- **FD #19 Malaysia (12.12. 12:00) 2.207 n. 3 T** liegt unter dem FD-Median (2.757) und weit unter dem 12:00-Schnitt.
  - Ursache: Das Wunschland ist für das Feed-Publikum zu leicht bzw. zu wenig überraschend. Die Kommentare zeigen fast nur 4/4, es gibt keinen Fehl-Moment.
  - Fix: Die 12:00-Slots bekommen UD oder MS mit einer sichtbaren „Falle“. FD läuft nur mit einem LEGEND-Doppel (Look-alike-Flaggen).
- **RoF #14 Asia (12.12. 21:00) 2.481** und **WC #4 Germany 3.402** liegen im Rahmen bzw. darüber. Kein Flop.
- **Frühwarnung (< 3 T):** MS #12 Somalia 1.780 (n. 1,3 T) und Flashlight #2 1.955. Ursache: wie gestern unbekanntes Titelland bzw. der 16:00-Slot. Bei MS gilt die Regel „nur bekannte Titelländer“ schon.
- **Abos/1.000 je Format (Report 15.12.):** MS 2,63 · Flashlight 2,41 (n=1) · RoF 1,87 · WC 1,79 · UD 1,67 · FD 1,35. Kein aktives Format liegt unter 0,5. **FD ist das schwächste Abo-Format** und wird deshalb aus dem 12:00-Slot genommen (Ausnahme: Norwegen 25.12. mit LEGEND-Paar).
- **Kanal-KPI 0,63/1k (24 h), Ziel 2,0 verfehlt.**
  - Ursache: Die Views kommen zu 95–99 % aus dem Shorts-Feed. Jedes Video läuft nur ≈ 48 h, und der Follow-Satz zieht nur, wenn die Folge-Nummer einen Grund gibt, wiederzukommen.
  - Fix 1: Der 12:00-Slot bekommt immer das abo-stärkste Format (MS 2,63 / UD).
  - Fix 2: Ab 24.12. heißt die letzte Zeile **„Follow – number N+1 drops tomorrow!“** (nur wenn #N+1 wirklich am Folgetag läuft). Sonst bleibt es bei „Follow for number N+1!“.
  - Fix 3 (Experiment E53, 26.12.): ein neues Look-Format, weil neue Looks bei uns immer zünden (MS #1 14,2k, WC #1 8,2k, UD #3 7,2k).
- Ziel 100 Abos bis 31.12. (≈ 488): Dafür braucht es ≈ 6/Tag, aktuell sind es 5–10/Tag ◐.

## Konkurrenz-Gewinner heute (competitors.md 15.12., 24 Kanäle)
| # | Video (Kanal) | Views / × | Länge | Muster | → unser Slot |
|---|---|---|---|---|---|
| 1 | „Can You Name The TV Show By a Car?“ (Quibby, 312 Abos) | 100k / 292× | 8:00 | Ausschnitt statt Ganzes | **E53 Flag Zoom #1 (26.12. 16:00)** |
| 2 | „guess the correct missing latter“ (Math Quiz) | 436k / 90× | 0:55 | ein fehlendes Element | MS #18 (24.12. 21:00), MS #19 |
| 3 | „Language reading challenge“ / „Name the script“ (Chauncey Asks) | 3,3 Mio / 2,4 Mio, 11–15× | 3:00 | Schrift erkennen, Duo-Format | Backlog #6 (E31 Schrift-Duell war ✗ → nur mit Gast-/Duo-Rahmen) |
| 4 | „First To Connect The Words Wins 🚨“ (Studio Seven) | 101k / 21× | 1:57 | Duell-Rahmen „first to …“ | Kicker „FIRST TO 4/4 WINS“ (FD #27/#28) |
| 5 | „Can You Name F1 Track From Above?“ (Dopamine Quiz, 461 Abos) | 32k / 43× | 8:50 | nur der Umriss | E49 Shape (Backlog #2, Renderer fehlt) |

## 3-Tage-Plan – NEU anzulegen: 24.–26.12.
Feste Regeln für alle Items:
- flagduel-Renderer (Ausnahme: E53 = `flagzoom`), sfx/music-tension.wav, 4 Runden, ≤ 30 s
- think 2,0/2,0/1,9/2,2, Antwortzeile ≤ 6 Wörter
- Pin „Comment your score /4 AND your country 👇“
- 7-Tage-Regel per Skript prüfen, Fake ≠ echte Flagge
- Letzte Zeile „Follow – number N+1 drops tomorrow!“ nur bei einer Folge am Folgetag, sonst „Follow for number N+1!“ bzw. „Go again!“

Titelländer sind vorab geprüft (letzte Nutzung in der Queue): CA 17.12. · NO 18.12. · FR/IT 17.12. · PK 19.12. · GR 18.12. → alle ≥ 7 T. Libyen, Saudi-Arabien und Irland kommen in der Queue nicht vor (IE zuletzt 15.12.).

| Datum / Slot | Format | Inhalt | Titel | Hook / 1. Frage | Warum | Erfolg |
|---|---|---|---|---|---|---|
| **24.12. (Do) 12:00** | Upside Down #12 | Titelland **Canada** (Ahornblatt kopfüber) + 3 Flips aus freien Ländern | Upside Down Flag Quiz #12: Spot the Real Canada – Can You Get 4/4? 🙃 #shorts | „One flag is upside down. Which is the real Canada?“ | UD = bester Median (6.158); Kanada = Top-Land; Exploit | ≥ 4.000 n. 3 T |
| 24.12. 16:00 | Real or Fake #20 | Titelland **Libya** (Unabhängigkeitstag 24.12.; Halbmond/Stern gespiegelt oder Farbtausch, ≠ echte Flagge) | Real or Fake Flag? #20 Spot the Real Libya – Can You Get 4/4? 🧐 #shorts | „Only one is real. Which is the real Libya?“ | Event; RoF-Abos 1,87/1k; #21 läuft am 25.12. → „drops tomorrow“ | ≥ 2.300 n. 3 T |
| 24.12. 21:00 | Missing Symbol #18 | Titelland **Saudi Arabia** (Schwert fehlt, Schrift bleibt) | Missing Symbol Flag Quiz #18: Spot the Real Saudi Arabia – Can You Get 4/4? 🔍 #shorts | „Something is missing. Which is the real Saudi Arabia?“ | MS = höchste Abo-Quote 2,63; MS #17 verspricht #18; Konkurrenz #2 | ≥ 2.500 n. 3 T |
| **25.12. (Fr) 12:00** | Flag Duel #27 | Titelland **Norway** (LEGEND Norway/Iceland), Kicker „FIRST TO 4/4 WINS“ | Flag Quiz #27: Which One Is Norway? Can You Get 4/4? 🌍 #shorts | „Which one is <EASY-Land>? Left, or right?“ | FD #13 Finland (Nordland) war stark; LEGEND-Paar = Fehl-Moment; #28 am 26.12. | ≥ 3.000 n. 3 T |
| 25.12. 16:00 | Wrong Color #11 | Titelland **France** (Blau → Grün; prüfen ≠ echte Flagge) + 3 freie Länder | Flag Quiz: Which Color Is Wrong? #11 Spot the Real France 🎨 #shorts | „One color is wrong. Which is the real France?“ | WC #1–#4 alle ≤ 30 s über 3.000 | ≥ 2.500 n. 3 T |
| 25.12. 21:00 | Real or Fake #21 | Titelland **Italy** (gespiegelt; NICHT Grün→Blau = Frankreich) | Real or Fake Flag? #21 Spot the Real Italy – Can You Get 4/4? 🧐 #shorts | „Only one is real. Which is the real Italy?“ | bekanntes Land; Feiertags-Abend | ≥ 2.300 n. 3 T |
| **26.12. (Sa) 12:00** | Missing Symbol #19 | Titelland **Greece** (Kreuz fehlt im Kanton, Streifen bleiben) | Missing Symbol Flag Quiz #19: Spot the Real Greece – Can You Get 4/4? 🔍 #shorts | „Something is missing. Which is the real Greece?“ | MS ins 12:00-Fenster (Abo-Quote 2,63, Median 3.605) statt UD Pakistan (UD lief 24.12.) | ≥ 3.500 n. 3 T |
| 26.12. 16:00 | **E53 Flag Zoom #1** (Experiment, `type: flagzoom`, Vorlage stories/growth/flag-zoom-demo.json) | 4 Flaggen, starker Ausschnitt → Zoom-out, leicht → schwer: **Switzerland** (Kreuz-Ecke) · **Argentina** (Sonne) · **Kenya** (Schild/Speere) · **Chile** (Stern-Ecke, Falle Texas). Geprüft: CH 16.12., AR/CL 18.12., KE 17.12. → alle ≥ 8 T frei | Zoomed In Flag Quiz #1: Can You Guess It From One Corner? 🔎 #shorts | „Only a tiny corner. Which flag is this?“ | Konkurrenz #1 (Quibby 292×); neues Look-Format = Abo-Hebel; Flag Zoom ist produktionsfähig (Growth V1) | ≥ 2.300 n. 3 T UND stayed ≥ 60 % |
| 26.12. 21:00 | Flag Duel #28 | Titelland **Ireland** (LEGEND Ireland/Côte d'Ivoire), Kicker „FIRST TO 4/4 WINS“ | Flag Quiz #28: Which One Is Ireland? Can You Get 4/4? 🌍 #shorts | „Which one is <EASY-Land>? Left, or right?“ | FD-Serie, Duell-Rahmen | ≥ 2.300 n. 3 T |

Kein automatischer Long (Pause bis zur Besitzer-Freigabe). Die Countryball-Longs des Besitzers laufen von Hand. „Cruise Ship“ hat das Verdict ✓ (1.734 ≥ 1.000 n. 3 T), ist aber seit Tag 2 flach.

## Ideen-Backlog (gerankt)
1. **Countryball-Story-Long-Serie (Besitzer, Hand)** – „Cruise Ship — Only 6 Seats!“ ist mit 1.734 der beste Long des Kanals. Er ist aber nach 48 h flach, braucht also einen Nachfolger alle 3–4 Tage. Ideen: „…on a Sinking Island — Only 1 Boat“, „…in a Lifeboat — Who Gets Thrown Out?“
2. **E49 Guess the Country by Its Shape** – zwei Belege (Hecate 23×, Dopamine Quiz 14–43×). Braucht einen eigenen Bau-Lauf (Shape-Renderer).
3. **Flag Zoom als Serie** – nur bei E53 ✓.
4. **„Follow – number N+1 drops tomorrow!“ auch als Endkarte im Bild** – falls die Abo-Quote bis 20.12. nicht ≥ 1,5 steigt.
5. **Guess the Badly Drawn Flag** (Clue Senpai 13×), ≤ 25 s.
6. **Name the Script / Language Duo** (Chauncey Asks 2,4–3,3 Mio). E31 ist als Schrift-Duell gescheitert, deshalb nur als „Flag + Script“-Doppelrätsel.
7. **Odd One Out** (3–4 Flaggen, eine passt nicht), ≤ 25 s.
8. **Which Flag Has the MOST Stars?** (1-Frage-Ego-Hook, ≤ 20 s).
9. **V3-Long #2 „Guess the Flag – 50 Rounds, Easy to Impossible“** – nur mit Besitzer-Freigabe.
10. **UD und MS abwechselnd im 12:00-Slot**, FD nur noch mit LEGEND-Paar.

## Für den Produktions-Agenten (heute, 15.12.)
1. **Lege 24.–26.12. an** (9 Items laut Tabelle). Danach steht die Queue lückenlos bis 26.12.
2. **E53 Flag Zoom #1 (26.12. 16:00):**
   - `type: "flagzoom"`, Struktur wie stories/growth/flag-zoom-demo.json (Stimme/Zeitplan baut autopilot/growth/voice.py → build_zoom).
   - 4 Runden, ≤ 30 s (zoom 3,0 statt 3,4 s, wenn nötig).
   - Länder CH · AR · KE · CL (in dieser Reihenfolge). Vor dem Anlegen trotzdem die 7-T-Regel per Skript prüfen.
   - Der Ausschnitt darf die Lösung nicht verraten: kein Wappen-Text, keine eindeutige Schrift.
   - Wenn der Typ beim Render scheitert: Ersatz **Upside Down #13 Pakistan** (pk-flip, 19.12. → 7 T).
3. Bei Fakes vorher per Kontaktbogen prüfen:
   - Frankreich Blau→Grün darf keine echte Flagge ergeben.
   - Italien nur spiegeln, kein Grün→Blau (= Frankreich).
   - Griechenland ohne Kreuz darf keine echte Flagge ergeben.
   - Libyen: Halbmond spiegeln.
4. Die Regeln aus „3-Tage-Plan“ gelten (4 Runden, ≤ 30 s, Pin 4/4, SPEECH_FIXES nicht zurückdrehen).
5. Die Hand-Uploads des Besitzers (Countryballs, Dinner Bill, Zd0TLx5-ehA, TB08SPmIJ0c) nicht anfassen.
