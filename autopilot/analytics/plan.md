# Plan – 2026-12-09 (Mi)

Report 07.12. 20:49 → 08.12. 22:15: **347 Abos** (+4 in ≈ 25 h) bei **≈ 11.400 neuen Views** = **≈ 0,35 Abos/1.000** (Vortag ≈ 2,5). Über 2 Tage gemittelt (06.12. 19:06 → 08.12. 22:15): +43 Abos auf ≈ 26.000 Views = **≈ 1,65/1.000**. Der E47-Effekt („Follow for number N+1!“) ist also noch nicht stabil – Verdict bleibt 11.12., Ziel ≥ 2,0 bis 15.12. aktuell **verfehlt**.
Kommentare: 11 offen → **1 Antwort** (@fernandoornelas „Mexico.“ → wird RoF #17), 10 bewusst übersprungen (Spam/leer/politisch/eigener Kanal).
**Änderungen heute:** (1) Zuschauerwunsch **Mexiko** → Real or Fake #17 (18.12. 21:00, „You Asked for It“). (2) **Upside Down** (beste 72-h-Median 5.250, 2,36 Abos/1k) bekommt den 12:00-Slot am 18.12. (3) Technik: analytics_v2.json wurde seit 07.12. nie neu gebaut → jetzt in jedem Analytics-/Kommentar-Lauf. (4) Long bleibt pausiert (V3-Long #1: 69 Views n. 2 T).

## TECHNIK-PROBLEM
- **Behoben (Workflow):** `autopilot/growth/analytics_v2.py` (Abos/1k + 72-h-Median je Format) lief nur per Hand → Datei stand auf 07.12. 20:53. Jetzt im Schritt „Scoreboard für den Research-Agenten“ (continue-on-error). Heute einmal manuell neu gebaut.
- **vidIQ-Guthaben leer** („Not enough credits“) → heute keine vidIQ-Recherche; Konkurrenz aus competitors.md (08.12.). Besitzer informieren, falls es dauerhaft bleibt.
- Log 08./09.12. sonst sauber: Kommentare gepostet (bw-flag-1, missing-symbol-9, real-fake-flag-12), Retitle V3-Long lief (06:15 „Titel geändert“ + Vorschaubild D). Keine Upload-Fehler.

## Zuschauer
- 1 beantwortet: @fernandoornelas5055 („Mexico.“ unter RoF #12) → Antwort kündigt RoF #17 Mexiko an.
- Übersprungen (wie Vortage): @WildlyTrue65 ×2 (eigener Studio-Kanal), „Kosovo=Serbia“ (politisch), leer, „/“, „cat“, „uhijh“, Kauderwelsch ×3.
- Fehler-Hinweise: keine neuen (Map #8 vom 25.11. längst beantwortet, Video-Format TrueSize eingestellt).
- Wünsche im Plan: **Mexiko (RoF #17, 18.12.)**; Vatikan läuft 16.12. (RoF #16).

## Diagnose (Videos ≥ 3 T; Shorts-Median 12:00 ≈ 6.400, 16/21 Uhr ≈ 2.300)
| Video | Views | Ursache | Fix |
|---|---|---|---|
| FD #14 Tuvalu (6.12. 12:00) | 1.934 | 12:00-Slot, aber Titel-Land ohne Wiedererkennung (Tuvalu) → schwacher Swipe-Stopp; FD #13 Finland 7.649 / FD #15 Luxembourg 3.733 | 12:00-Titel immer mit bekanntem Land (Top-60), Exoten nur als Runde |
| RoF #11 Morocco (6.12. 21:00) | 1.902 | 21:00-Slot + Fake (Stern-Variante) zu subtil | Fake muss in 1 s sichtbar sein |
| RoF #9 New Zealand (3.12.) | 1.487 | NZ/AUS = Standardwissen | Regel aus 08.12. bleibt |
| V3-Long Missing Symbol 50 (7.12.) | 69 | Suche greift nicht; Retitle erst 08.12. 06:15 | 14-T-Verdict abwarten; kein neuer Long ohne Besitzer-Freigabe |
| Jung, beobachten: MS #9 Kenya (8.12. 12:00) 1.004 n. 11 h, B&W #1 986, RoF #12 296 n. 2 h | – | MS #9 im 12:00-Slot deutlich unter Kurs → Kenia = schwaches Titel-Land? Verdict 11.12. | – |
- **Abos/1.000 je Format (analytics_v2 neu, 09.12.):** UD 2,36 · MS 2,30 · RoF 2,05 · WC 1,95 · FD 1,76 · Flashlight 2,46 (n=1) · TrueSize 0,36 (8 Videos → bleibt eingestellt) · „other“ (alte Quiz) 0,37 → bleibt eingestellt.
- 72-h-Median: **UD 5.250** · MS 5.098 · FD 2.761 · RoF 2.416 → UD + MS sind die Zugpferde; beide bekommen 12:00.

## Konkurrenz-Gewinner heute (competitors.md 08.12.; vidIQ ohne Guthaben)
| # | Video (Kanal) | Views / × | Länge | Muster | → unser Slot |
|---|---|---|---|---|---|
| 1 | „guess the correct missing latter“ (Math Quiz, 8k) | 409k / 91× | 0:55 | ein fehlendes Element finden | MS #14 Ecuador (17.12. 21:00) |
| 2 | „Language reading challenge“ (Chauncey Asks, 23k) | 2,95 Mio / 23× | 3:00 | Schrift erkennen | kein Short (GtL #1 floppte) |
| 3 | „Can You Name The TV Show By a Car? / Guess All 35“ (Quibby) | 92k / 271× | 8:00 | Ausschnitt statt Ganzes | Zoom-Bonus im V3-Long #2 |
| 4 | „First To Connect The Words Wins 🚨“ (Studio Seven) | 101k / 24× | 1:57 | Duell-Rahmen „first to …“ | Flag Duel bleibt; Hook-Test später |
| 5 | „Smarty pants #quiz“ (Your.bummy.quizzes) | 1,4 Mio / 34× | 1:05 | Schulquiz, Mitraten-Spannung | bestätigt: Mitraten + Score im Kommentar |

## 3-Tage-Plan (Queue steht bis 16.12.; heute anlegen: 17.12. + 18.12.)
Feste Regeln aller Flaggen-Shorts unverändert (flagduel-Renderer, Musik/Sounds wie bisher, think 2.6/2.3/2.0/1.9/1.8, ≤ 32 s / ≤ 80 Wörter, Ende „Got all five? Follow for number N+1! Go again!“ nur wenn N+1 geplant, Pin „Comment your score /5 AND your country 👇“, Lösungsseiten nie streng abwechselnd, Fake ≠ echte Flagge per Kontaktbogen, Länder ≥ 7 T nicht wiederholt, kein Land 2× am selben Tag). **Jedes vorgeschlagene Land gegen die 7-Tage-Regel prüfen; bei Konflikt das angegebene Ersatzland.**

| Datum / Slot | Format | Runden / Inhalt | Titel | Hook | Warum | Erfolg |
|---|---|---|---|---|---|---|
| **17.12. (Do) 12:00** | Flag Duel #22 (FD #21 verspricht #22) | 5 Paare Easy→Legend, LEGEND **New Zealand/Australia** (Ersatz: Venezuela/Ecuador → dann MS #14 Titel-Land Bolivia) | Flag Quiz #22: Which One Is New Zealand? Can You Get 5/5? 🌍 #shorts | „Which one is <EASY-Land>? Left, or right?“ | Exploit FD + bekanntes Titel-Land (Diagnose Tuvalu) | ≥ 2.800 n. 3 T |
| 17.12. 14:00 | – (Long pausiert, V3-Long #2 nur Backlog/Freigabe) | – | – | – | Longs 69–197 Views | – |
| 17.12. 16:00 | Flag Detective #2 (Besitzer-Regel jeden 2. Tag) | 4 Fälle + Mystery, Länder ≠ #1 | Flag Detective #2: Can You Spot Every Fake? 🔎 #shorts | wie #1 | E48 Test | ≥ 2.300 n. 72 h UND stayed ≥ 60 % |
| 17.12. 21:00 | Missing Symbol #14 (MS #13 verspricht #14) | Titel-Land **Ecuador** (Wappen fehlt → sieht aus wie Kolumbien = Falle) + 4 neue Detail-Fakes | Missing Symbol Flag Quiz #14: Spot the Real Ecuador 🔍 #shorts | „Something is missing. Which is the real Ecuador?“ | MS 2,30/1k + Konkurrenz #1 | ≥ 2.300 n. 3 T |
| **18.12. (Fr) 12:00** | Upside Down #9 | Titel-Land **Turkey** (Halbmond/Stern gespiegelt, klar sichtbar) + 4 Flips mit sichtbarem Fehler (nicht aus UD #1–#8) | Upside Down Flag Quiz #9: Spot the Real Turkey 🙃 #shorts | „One flag is upside down. Which is the real Turkey?“ | UD bester 72-h-Median 5.250, 2,36/1k | ≥ 3.500 n. 3 T |
| 18.12. 16:00 | Wrong Color #7 | Titel-Land **Italy** (Grün → Blau) + 4 neue (Ersatz: Ukraine) | Flag Quiz: Which Color Is Wrong? #7 Spot the Real Italy 🎨 #shorts | „One color is wrong. Which is the real Italy?“ | WC 1,95/1k, WC #1 8.244 / #2 4.106 | ≥ 2.300 n. 3 T |
| 18.12. 21:00 | Real or Fake #17 – **You Asked for It** | Titel-Land **Mexico** (Fake: Adler gespiegelt/Schlange fehlt – deutlich sichtbar) + 4 Amerika-Fakes | Real or Fake Flag? #17 Spot the Real Mexico – You Asked for It 🧐 #shorts | „You asked for Mexico. Which one is real?“ | Zuschauerwunsch @fernandoornelas | ≥ 2.300 n. 3 T |
| 19.12. (Sa) 12:00 | Missing Symbol #15 | Titel-Land Portugal? → MS #1 war Portugal (28.11., ok ≥ 7 T) – Ersatz Spain (Wappen) | Missing Symbol Flag Quiz #15: Spot the Real Spain 🔍 #shorts | wie MS | MS 72-h-Median 5.098 → 12:00 | ≥ 4.000 |
| 19.12. 16:00 | Flag Detective #3 (letzte Testfolge) | – | – | – | E48-Verdict danach | wie #1 |
| 19.12. 21:00 | Flag Duel #23 oder Flashlight #3 (wenn Flashlight #2 v. 13.12. ≥ 2.000 n. 3 T) | – | – | – | Exploit | ≥ 2.300 |

## Ideen-Backlog (gerankt)
1. **Guess the Country by Its Shape** (E49, Hecate 1,1 Mio/23×) – nach Detective-Verdict (≈ 20.12.), Globe3D/Umrisse vorhanden.
2. **UD 2×/Woche im 12:00-Slot** (72-h-Median 5.250).
3. **V3-Long #2 Guess the Flag 50** – nur mit Besitzer-Freigabe.
4. **Mexico/Latin America Edition** (Zuschauerwunsch, Folge-Idee aus RoF #17).
5. **Flashlight #3** – wenn #2 ≥ 2.000.
6. **Zoomed-In Flag Quiz** (Quibby 271×).
7. **Odd One Out** 2×2.
8. **Which Flag Has the MOST Stars?**
9. **Winter-Edition** ab 20.12. (Nordländer) – ohne Weihnachts-Kitsch.
10. Event-Länder Katar/Niger erst ab 21.12. (7-Tage-Regel).

## Für den Produktions-Agenten (heute)
- Anlegen: **17.12.: 12:00 FD #22, 16:00 Flag Detective #2, 21:00 MS #14** · **18.12.: 12:00 UD #9, 16:00 WC #7, 21:00 RoF #17 Mexico („You Asked for It“ in Titel + Pin)**. Kein Long.
- 12:00-Titel nur mit bekanntem Land (Top-60-Bekanntheit), Exoten nur als Runden.
- Mexiko-Fake: Unterschied muss in < 1 s sichtbar sein (Adler-Richtung oder fehlende Schlange, nicht Farbnuance); Erklärsatz sagt genau, was am Fake anders ist.
- Ecuador vs. Kolumbien: Erklärsatz „Without its coat of arms, Ecuador looks just like Colombia!“ – fakt-prüfen (Kolumbien-Gelb = obere Hälfte, gleiches bei Ecuador; Seitenverhältnis unterscheidet sich).
- E47-Satz nur, wenn N+1 tatsächlich geplant: MS #15 (19.12.) ✓, FD #23 nur wenn 19.12. 21:00 FD wird, UD #10 / WC #8 / RoF #18 nur „soon“, wenn im Backlog.
