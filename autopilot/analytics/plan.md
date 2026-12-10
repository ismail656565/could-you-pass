# Plan – 2026-12-10 (Do)

Report 08.12. 22:15 → 10.12. 01:20 (≈ 27 h): **353 Abos** (+6) bei nur **≈ 5.300 neuen Views** = **≈ 1,1 Abos/1.000** (Vortag 0,35). Die Umwandlung erholt sich leicht, aber die **Reichweite ist eingebrochen**: alle 6 Shorts vom 8.+9.12. hängen bei **1.000–1.190 Views** (vorher am Tag 2 meist 2.000–8.000), Kanal ≈ 4.700 Views/Tag statt 11.000–16.000.
Kommentare: 13 offen → **3 Antworten**, 10 bewusst übersprungen.
**Hauptänderung heute: Längen-Diät.** Seit 5.12. sind die Shorts von 28–30 s auf 35–49 s gewachsen (längere Erklärsätze, Follow-Satz, Flag Ladder 46 s, Flashlight 49 s). Unsere Daten: Shorts ≤ 30 s holen bis 14.227 (Median der ≤ 30-s-Gruppe ≈ 2.900, 7 Videos > 6.500), Shorts ≥ 35 s **nie über 4.502**. Ab sofort **jedes Short ≤ 30 s** – auch die schon angelegten Queue-Items 11.–19.12. werden gekürzt (rendern erst nachts, also noch änderbar).

## TECHNIK-PROBLEM
- Keine Fehlläufe im Log (Uploads 10.12. FD #17 / WC #3 / RoF #13 ok, QA grün, Kommentare laufen). CTR-Abruf weiter HttpError 400 (bekannt, kein Fix nötig – Studio-Werte).
- **Geklärt (Besitzer, 10.12. 06:40):** Die zwei Videos vom 9.12. abends sind Hand-Uploads des Besitzers. Studio nach ≈ 9 h: Short „Can You Guess All 5 Flags Without Their Symbols?“ (Zd0TLx5-ehA, 33 s, Thumbnail „WHAT'S MISSING?“ Kenia) **863 Views, 6 Likes, 3 Kommentare**. Das ist schneller als jedes unserer Shorts vom 8./9.12. Long „Guess the Flag by Visual Illusion“ (TB08SPmIJ0c, 7:51) **49 Views, CTR 4,4 %, Ø Wiedergabedauer 2:06 (≈ 27 %)**, Platz 2 von 10. Nicht anfassen, in der Diagnose als Vergleich mitzählen.
- report.json liefert für Videos < 2 T keine Analytics (views/stayed/subs = None) → Diagnose nur für Videos ≥ 3 T (normal).
- vidIQ: Guthaben leer (seit 9.12.) → keine vidIQ-Abfrage heute.

## Zuschauer
- Beantwortet (3): @เอเลี่ยนธาตุไฟ 4/4 UD #5 (→ UD #9 angekündigt), @RozkieUmac 5/5 und @冯莉敏 5/5 unter Zd0TLx5-ehA (Rückfrage, welche Flagge fast getäuscht hat / härtere Version).
- Übersprungen (wie Vortage): @WildlyTrue65 ×2 (eigener Studio-Kanal), „Kosovo=Serbia“ (politisch), leer ×1, „/“, „cat“, Kauderwelsch/Spam ×2 (@ionlyhaveswag, @GabrielAtkinskij).
- Fehler-Hinweise: keine neuen (Map #8 vom 25.11. längst erledigt, Format eingestellt).
- Wünsche: keine neuen konkreten (@QXreblla „I got 4 but I wanted 5“ = Score, kein Wunsch). Offene Wünsche im Plan: Mexiko (RoF #17, 19.12.), Vatikan (RoF #16, 16.12.).

## Diagnose (Videos ≥ 3 T; Shorts-Median 12:00 ≈ 6.400, 16/21 Uhr ≈ 2.300)
| Video | Views | Länge | Ursache | Fix |
|---|---|---|---|---|
| RoF #11 Morocco (6.12. 21:00) | 1.930 | 35 s | 21:00 + subtiler Fake + 35 s | ≤ 30 s; Fake in < 1 s sichtbar |
| FD #14 Tuvalu (6.12. 12:00) | 1.977 | 29 s | unbekanntes Titel-Land im 12:00-Slot (stayed 78 %, aber 1 Abo) | 12:00 nur bekannte Länder (Regel steht) |
| MS #8 Croatia (5.12. 16:00) | 2.306 | 38 s | 38 s, Ø angesehen 69 % → Mittelteil zu lang | ≤ 30 s |
| FD #15 Luxembourg (7.12. 12:00) | 4.502 | 36 s | für 12:00 schwach (FD-Schnitt 12:00 ≈ 6.500 bei 28–29 s); Ø angesehen 74 % vs. 86 % bei FD #13 | ≤ 30 s |
| **Jung (1–2 T), Alarm:** MS #9 Kenya 1.187 · B&W #1 1.016 · RoF #12 1.010 · FD #16 Tanzania 1.006 · Flag Ladder #1 1.157 (46 s) · MS #10 Lebanon 1.043 | ≈ 1.000 | 30–46 s | Alle im ersten Test-Pool stecken geblieben. Gemeinsam: Länge 36–46 s, Titel-Länder Kenya/Tanzania/Lebanon im 12:00-Slot schwach, 6. Flaggen-Look in Folge (Formatmüdigkeit möglich) | **Längen-Diät sofort** (unten), Titel-Länder Top-60, E49 Shape als neuer Look vorziehen, sobald Detective-Verdict steht |
- **Abos/1.000 je Format** (analytics_v2, 10.12.): WC 2,44 · UD 2,41 · MS 2,27 · RoF 2,06 · FD 1,76 · Flashlight 2,44 (n=1) · TrueSize 0,36 / alte Quiz 0,36 (bleiben eingestellt). Kein aktives Format < 0,5.
- **72-h-Median:** MS 3.545 · UD 3.286 · FD 2.761 · RoF 2.416 (gegenüber gestern gefallen: UD 5.250 → 3.286, MS 5.098 → 3.545 – der Einbruch ist kanalweit, nicht formatbezogen → Länge/Look sind die gemeinsamen Hebel).
- Kanal-KPI: Ziel ≥ 2,0 Abos/1k bis 15.12. – aktuell ≈ 1,1 (27 h), verfehlt; Zwischenziel 1,5 (E47) heute nicht erreicht. E47-Verdict morgen (11.12.).

## Konkurrenz-Gewinner heute (competitors.md 10.12.; vidIQ ohne Guthaben)
| # | Video (Kanal) | Views / × | Länge | Muster | → unser Slot |
|---|---|---|---|---|---|
| 1 | „guess the correct missing latter“ (Math Quiz, 8k) | 420k / 93× | 0:55 | ein fehlendes Element finden, sehr einfache Optik | MS #15 India (19.12. 12:00) |
| 2 | „Can You Name The TV Show By a Car? / Guess All 35“ (Quibby, 306 Abos!) | 93k / 275× | 8:00 | Ausschnitt statt Ganzes, Mini-Kanal = Thema schlägt Kanalgröße | Zoomed-In-Flaggen (Backlog #3) |
| 3 | „Language reading challenge“ (Chauncey Asks) | 3,0 Mio / 23× | 3:00 | Schrift erkennen | kein Short (GtL #1 floppte) |
| 4 | „Smarty pants #quiz“ (Your.bummy.quizzes) | 1,5 Mio / 36× | 1:05 | Mitraten-Spannung, eine Frage | bestätigt Score-Kommentar |
| 5 | „First To Connect The Words Wins 🚨“ (Studio Seven) | 101k / 24× | 1:57 | Duell-Rahmen „first to …“ | Pin „first to 5/5 wins“ bleibt; FD #24 Hook-Text „FIRST TO 5/5 WINS“ |

## 3-Tage-Plan (Queue steht bis 19.12. 21:00; heute anlegen: 19.12. 12:00 + 16:00 und 20.12. komplett)
Feste Regeln aller Flaggen-Shorts: flagduel-Renderer, Musik/Sounds wie bisher, Ende „Follow for number N+1! Go again!“ nur wenn N+1 geplant, Pin „Comment your score /5 AND your country 👇“, Lösungsseiten nie streng abwechselnd, Fake ≠ echte Flagge per Kontaktbogen, Länder ≥ 7 T nicht wiederholt, kein Land 2× am selben Tag. **NEU: Gesamtlänge ≤ 30 s** (Timing unten). Long bleibt pausiert (Besitzer-Freigabe nötig).

| Datum / Slot | Format | Runden / Inhalt | Titel | Hook | Warum | Erfolg |
|---|---|---|---|---|---|---|
| **19.12. (Sa) 12:00** | Missing Symbol #15 (MS #14 verspricht #15) | Titel-Land **India** (Ashoka-Rad fehlt; prüfen: ohne Rad ≠ echte Flagge) + 4 neue Detail-Fakes; Ersatz **Sri Lanka** (Löwe fehlt) | Missing Symbol Flag Quiz #15: Spot the Real India 🔍 #shorts | „Something is missing. Which is the real India?“ | MS 72-h-Median 3.545 (höchster) + Konkurrenz #1; Indien = Top-3-Zuschauerland | ≥ 3.500 n. 3 T, ≤ 30 s |
| 19.12. 16:00 | Flag Detective #3 (E48 letzte Folge) | 4 Fälle + Mystery, Länder ≠ #1/#2 | Flag Detective #3: Can You Spot Every Fake? 🔎 #shorts | wie #1 | E48-Verdict danach | ≥ 2.300 n. 72 h UND stayed ≥ 60 % |
| 19.12. 21:00 | RoF #17 Mexico – You Asked for It (liegt in Queue) | – | (steht) | – | Zuschauerwunsch | ≥ 2.300 |
| **20.12. (So) 12:00** | Upside Down #10 | Titel-Land **Australia** (Flagge kopfüber: Sterne oben, Union Jack unten rechts – klar sichtbar; AU zuletzt 13.12. = 7 T ✓) + 4 Flips mit sichtbarem Fehler (nicht aus UD #1–#9) | Upside Down Flag Quiz #10: Spot the Real Australia 🙃 #shorts | „One flag is upside down. Which is the real Australia?“ | UD 2,41 Abos/1k, UD #4 10.367 = Kanalrekord der Woche | ≥ 3.500 n. 3 T |
| 20.12. 16:00 | Wrong Color #8 | Titel-Land **Vietnam** (Rot → Blau; prüfen ≠ echte Flagge) + 4 neue; Ersatz **Indonesia**-frei wählen nach 7-T-Regel | Flag Quiz: Which Color Is Wrong? #8 Spot the Real Vietnam 🎨 #shorts | „One color is wrong. Which is the real Vietnam?“ | WC bestes Abos/1k (2,44) | ≥ 2.300 n. 3 T |
| 20.12. 21:00 | Flag Duel #24 | 5 Paare Easy→Legend, Titel **Romania** (LEGEND Romania/Chad; RO zuletzt 12.12. ✓), Kicker „FIRST TO 5/5 WINS“ | Flag Quiz #24: Which One Is Romania? Can You Get 5/5? 🌍 #shorts | „Which one is <EASY-Land>? Left, or right?“ | Exploit FD + bekanntes Land + Konkurrenz #5 (Duell-Rahmen) | ≥ 2.300 n. 3 T |

**E51 Längen-Diät (Exploit-Rückkehr, eine Variable: Länge):** alle Shorts ab 11.12. ≤ 30 s. Erfolg: Median der 6 Shorts 11.+12.12. ≥ 2.300 n. 3 T (vs. ≈ 1.000 bei 8.+9.12.) UND Ø angesehen ≥ 85 %. Verdict 15.12.

## Ideen-Backlog (gerankt)
1. **Guess the Country by Its Shape** (E49; Hecate 1,1 Mio/23×) – neuer Look gegen Formatmüdigkeit, direkt nach Detective-Verdict (≈ 20.12.), ≤ 25 s.
2. **UD + MS abwechselnd im 12:00-Slot** (höchste 72-h-Mediane).
3. **Zoomed-In Flag Quiz** (Quibby 275×: Ausschnitt statt Ganzes) – Growth-V1 „Flag Zoom“ ist produktionsfähig.
4. **V3-Long #2 Guess the Flag 50** – nur mit Besitzer-Freigabe.
5. **Odd One Out** (3–4 Flaggen, eine passt nicht) – kurz, ≤ 25 s.
6. **Flashlight #3** – nur wenn #2 (13.12.) ≥ 2.000 n. 3 T und auf ≤ 30 s gekürzt.
7. **Mexico/Latin America Edition** (Folge aus Zuschauerwunsch).
8. **Which Flag Has the MOST Stars?** (1-Frage-Ego-Hook, ≤ 20 s).
9. **Winter-Edition** ab 21.12. (Nordländer) – ohne Weihnachts-Kitsch.
10. Event-Länder Katar/Niger ab 21.12. (7-Tage-Regel; Nationaltage 18.12.).

## Für den Produktions-Agenten (heute)
1. **Längen-Diät auf ALLE Short-Queue-Items 11.–19.12. anwenden und auf die neuen:** Ziel 27–30 s, hart ≤ 30 s.
   - flagduel: `timing.think` 2.0 (EASY/MEDIUM 2.0, HARD 1.9, LEGEND 2.2 – Rundenwerte `think` entsprechend), `outro` 0.5.
   - Antwortzeilen `lines.a` ≤ 6 Wörter: nur Seite + EIN Unterschied („Left! White on top.“), zweiten Erklärsatz streichen.
   - Fragezeilen ab Runde 2 nur „Who is X?“.
   - Follow-Satz bleibt, aber nur „Follow for number N+1!“ (kein zusätzlicher Satz).
   - Gameshow/Detective, Flashlight, Ladder: gleiche Logik; wenn > 30 s, eine Runde streichen statt Denkzeit < 1.8.
   - Nach dem Kürzen lokal Dauer prüfen (Render-Log „Dauer“). Shorts > 30 s nicht hochladen lassen → kürzen.
2. Anlegen: **19.12.: 12:00 MS #15 India, 16:00 Flag Detective #3** · **20.12.: 12:00 UD #10 Australia, 16:00 WC #8 Vietnam, 21:00 FD #24 Romania**. Kein Long.
3. Titel-Länder 12:00 nur bekannte Länder (Top-60); jedes Land gegen 7-Tage-Regel prüfen, Ersatz siehe Tabelle.
4. India ohne Rad und Vietnam in Blau gegen echte Flaggen prüfen (Kontaktbogen) – bei Treffer Ersatzland.
5. E47-Satz nur, wenn N+1 tatsächlich geplant: MS #15 → #16 offen („soon“ nur wenn 21./22.12. eingeplant), UD #10 / WC #8 / FD #24 → „Follow for more!“ ohne Nummer, falls Folge nicht geplant.
6. Keine Hand-Uploads des Besitzers (Zd0TLx5-ehA, TB08SPmIJ0c) anfassen.
