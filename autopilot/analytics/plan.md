# Plan – 2026-12-13 (So)

Report 11.12. 06:19 → 13.12. 02:36 (≈ 44 h): **373 Abos** (+11) bei **≈ 22.600 neuen Views** (≈ 12.300/Tag, vorher ≈ 5.000) = **0,49 Abos/1.000** (7 Tage: +69 Abos / 58.200 Views = 1,19/1k).
**Die Längen-Diät (E51) bringt die Reichweite zurück.** Die ersten 25–26-s-Shorts vom 11.12. liegen nach ≈ 1,7 T bei 4.316 (FD #18), **9.896 (UD #6 India)** und 3.864 (MS #11). Die 34–41-s-Shorts vom 10.12. lagen nach 2,2 T nur bei 1.200–1.700. Das Verdict am 15.12. ist damit praktisch ✓.
**Neues Problem: Die Abo-Quote bricht ein.** Der Viral-Treffer UD #6 hatte KEINEN gesprochenen Follow-Satz (Vergleichsgruppe „Go again!“). **Änderung ab heute:** Der Satz „Follow for number N+1!“ steht in jedem Queue-Short, dessen Folge schon geplant ist (17 Items 14.–21.12. umgestellt). Die Vergleichsgruppe ist damit beendet.
Kommentare: 2 beantwortet, 9 übersprungen (Spam, leer, eigener Studio-Kanal). Keine neuen Fehler-Hinweise.


> **Nachtrag 06:25 (zweiter Manager-Lauf):** Keine neuen Daten seit dem Plan von 04:56 (Report 03:55: weiter **373 Abos**; UD #6 India 10.181 · FD #18 4.316 · MS #11 3.938 · WC #4 1.960 · FD #19 1.591 · RoF #14 1.133). Kommentare: 0 neue offene – die 4 [OFFEN] sind Spam/leer/„/“/„cat“ und bleiben bewusst unbeantwortet. Log 13.12. ohne Fehler, 3 Shorts für heute geplant. Plan unten bleibt unverändert gültig.

## TECHNIK-PROBLEM
- **Manager-Lauf 12.12. fehlte** (kein Plan-Commit am 12.12.). Die Produktion lief trotzdem: Queue lückenlos bis 23.12., alle Autopilot-Läufe 11.–13.12. grün, 3 Shorts für den 13.12. hochgeladen und geplant (QA 25,2–28,6 s).
- **Behoben (Fehler im Pin-Kommentar):** „Play with a friend – first to **5/4** wins!“ (Rest der 5→4-Runden-Umstellung). Das steht in den schon veröffentlichten FD #18–#20 (dort bleibt es, ist harmlos). In FD #21/#22/#23 (Queue) ist es jetzt auf „4/4“ korrigiert.
- CTR-Abruf weiter HttpError 400 (bekannt). vidIQ: kein Guthaben (Stand 11.12.), heute keine Abfrage.

## Zuschauer
- Beantwortet (2): @susanachan446 (4/4 bei FD #13, Dauer-Kommentatorin mit 14 Scores in 3 Tagen → nach ihrer schwersten Runde gefragt) und @MlpLoverKitty (4/4 UD #6 → auf UD #11 South Korea hingewiesen).
- Übersprungen (9): Kauderwelsch/Spam (@ionlyhaveswag, @GabrielAtkinskij, @AxelElvano-o9i), „/“, „cat“, „uhijh“, ein leerer Kommentar, @WildlyTrue65 ×2 (eigener Studio-Kanal).
- Fehler-Hinweise: keine neuen (Map #8 vom 25.11. ist erledigt, das Format ist eingestellt).
- Wünsche: keine neuen. Vatikan (RoF #16, 16.12.) und Mexiko (RoF #17, 19.12.) sind eingeplant.

## Diagnose (Videos ≥ 3 T; analytics_v2 13.12.: 72-h-Median UD 6.085 · WC 4.217 · MS 3.545 · FD 2.758 · RoF 2.166)
| Video | Views | Länge | Ursache | Fix |
|---|---|---|---|---|
| FD #17 Kenya (10.12. 12:00) | 1.207 | 41 s | 5 Runden, > 30 s, Reichweiten-Delle | E51 ≤ 30 s (wirkt, siehe 11.12.) |
| WC #3 Japan (10.12. 16:00) | 1.348 | 34 s | > 30 s | E51 |
| RoF #13 Canada (10.12. 21:00) | 1.731 | 36 s | > 30 s, 21:00-Slot | E51 |
| MS #10 Lebanon (9.12. 21:00) · FD #16 Tanzania (9.12. 12:00) · Flag Ladder #1 (46 s) | 1.269 · 1.559 · 1.846 | 37–46 s | > 30 s; Ladder zusätzlich 0,61 Abos/1k | keine Ladder-Folge, bis sie ≤ 30 s ist |
| Hand-Upload „Countryballs Stuck in an Elevator“ (10.12.) | 1.285 n. 2,2 T | 40 s | starker Start (980 n. 5 h), dann flach; 2 Abos | **E52 ✗**: Ziel 3.000 n. 3 T verfehlt → keine automatische Serie |
| Hand-Long „How a Dinner Bill Started a Trade War“ (11.12.) | 233 | 5:14 | Story-Long ohne Quiz-Suchbegriff | Besitzer-Projekt, nicht anfassen |
- **Abos/1.000 je Format** (analytics_v2): UD 2,34 · WC 2,25 · MS 1,90 · RoF 1,86 · FD 1,67 · Flashlight 2,42 (n=1) · Ladder 0,61 (n=1) · TrueSize 0,42 · alte Quiz 0,23 (beide eingestellt). Kein aktives Format < 0,5 nach ≥ 5 Videos.
- **Kanal-KPI:** 0,49/1k (44 h) bzw. 1,19/1k (7 T) → Ziel ≥ 2,0 bis 15.12. ist verfehlt. Ursache: Die Reichweite kommt zurück, aber der stärkste Short (UD #6 India, Großteil des Zuwachses) hatte keinen Follow-Satz. Indien-lastiges Publikum folgt dazu seltener. Fix: Follow-Satz überall (oben).
- Abo-Ziel 100 bis 31.12. ist längst erfüllt. Zwischenziel 500 bis 31.12. braucht ≈ 7/Tag, aktuell ≈ 6/Tag ◐.

## Konkurrenz-Gewinner heute (competitors.md 13.12., 24 Kanäle, 92 Gewinner)
| # | Video (Kanal) | Views / × | Länge | Muster | → unser Slot |
|---|---|---|---|---|---|
| 1 | „Can You Name The TV Show By a Car?“ (Quibby, 311 Abos) | 97k / 286× | 8:00 | Ausschnitt statt Ganzes | Backlog #3 Zoomed-In Flag |
| 2 | „guess the correct missing latter“ (Math Quiz) | 433k / 95× | 0:55 | ein fehlendes Element finden | MS-Serie (MS #18 am 24.12.) |
| 3 | **„Can You Name F1 Track From Above?“ / „25 MotoGP Tracks From the Outline“ (Dopamine Quiz, 459 Abos)** | 32k / 43× · 10k / 14× | 7–11 min | **nur der Umriss** | stützt E49 Shape (Backlog #1) |
| 4 | „First To Connect The Words Wins 🚨“ (Studio Seven) | 101k / 21× | 1:57 | Duell-Rahmen „first to …“ | Kicker „FIRST TO 4/4 WINS“ in allen FD-Folgen |
| 5 | „Name the Gold State: 50 U.S. Map Questions, Easy to Hard“ (Trivia Square) | 154k / 15× | 18:17 | Suchtitel + „Easy to Hard“ | V3-Long #2 (nur mit Besitzer-Freigabe) |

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

Kein Long (Pause bis zur Besitzer-Freigabe; die Story-Longs des Besitzers laufen von Hand).

## Ideen-Backlog (gerankt)
1. **E49 Guess the Country by Its Shape** – zwei unabhängige Belege (Hecate 23×, Dopamine Quiz „Outline“ 14–43×). Braucht einen eigenen Bau-Lauf (Shape-Modus mit Globe3D/truesize.json).
2. **Follow-Satz + Endkarte „FOLLOW FOR #N+1“ auch im Bild** – falls die Abo-Quote bis 16.12. nicht ≥ 1,5 steigt.
3. **Zoomed-In Flag Quiz** (Quibby 286×; Growth-V1 „Flag Zoom“ ist produktionsfähig).
4. **Guess the Badly Drawn Flag** (Clue Senpai 13–15×), ≤ 25 s.
5. **UD + WC abwechselnd im 12:00-Slot** (beste Mediane 6.085 / 4.217).
6. **V3-Long #2 „Guess the Flag – 50 Rounds, Easy to Impossible“** – nur mit Besitzer-Freigabe.
7. **Odd One Out** (3–4 Flaggen, eine passt nicht), ≤ 25 s.
8. **Which Flag Has the MOST Stars?** (1-Frage-Ego-Hook, ≤ 20 s).
9. **Countryball-Quiz-Wende** (E52 ✗ als reine Story; nur als Quiz-Variante „Who won?“, braucht Renderer).
10. Event-Länder: Katar/Niger (ab 21.12. frei), Libyen 24.12. (eingeplant), Haiti 1.1. (Unabhängigkeit).

## Für den Produktions-Agenten (heute, 13.12.)
1. **Heute KEINE neuen Queue-Items.** Die Queue steht bis 23.12. 24.–26.12. erst am 15.12. anlegen (Tabelle oben), außer ein neuerer Plan sagt etwas anderes.
2. Schon erledigt durch den Manager: Follow-Satz in 17 Queue-Items (14.–21.12.) und outroSub „FOLLOW – #N+1 SOON“. Der Pin-Fehler „5/4“ in FD #21–#23 ist korrigiert. Nicht zurückdrehen. Nach dem Rendern prüfen, dass jedes Short ≤ 30 s bleibt (der Satz ist ≈ +0,8 s).
3. Bei allen neuen Items gilt: letzte Antwortzeile „Follow for number N+1!“, wenn N+1 geplant ist. „Go again!“ nur, wenn keine Folge geplant ist. Es gibt keine Vergleichsgruppe mehr.
4. Pin-Texte: immer „first to 4/4 wins“ bei 4 Runden, niemals „5/4“.
5. Die Hand-Uploads des Besitzers (Countryballs Elevator/Cruise Ship, Dinner Bill, Zd0TLx5-ehA, TB08SPmIJ0c) nicht anfassen.
