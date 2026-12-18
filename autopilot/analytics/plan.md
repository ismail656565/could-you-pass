# Plan – 2026-12-18 (Fr)

Report 16.12. 20:11 → 17.12. 17:07 (≈ 21 h): **404 Abos (+8)** – die 400er-Marke ist geknackt. Neue Views ≈ 6.400 (Top-40-Summe) = **≈ 1,25 Abos/1.000** (Vortag 1,16). Die Reichweite bleibt niedrig (≈ 7k/Tag), aber die Abo-Quote steigt den 2. Tag. Für 500 bis 31.12. braucht es ≈ 6,9 Abos/Tag; aktuell sind es ≈ 9/Tag → auf Kurs.
Neuer Long-Hinweis: Der Countryball-Hand-Long „Christmas Zombie Apocalypse“ (16.12., 7:15) hat 1.698 Views nach ≈ 27 h, genauso stark wie „Cruise Ship“. Countryball-Story-Longs funktionieren also verlässlich (2 von 3 > 1.500). „Roller Coaster“ hat nur 224, weil er um 20:47 erschien und ein schwächeres Thumbnail-Versprechen hat.
Änderung heute: Block 2.–4.1. mit **2 Zuschauerwünschen** (Estonia; Tuvalu/Fiji läuft schon 31.12.). Dazu **UK-&-Ireland-Edition** nach Konkurrenz-Muster (FlameTimer 6,6×) und **E55 Flag Blitz #1** (8 Flaggen in ≈ 26 s) als neuer Look gegen die Formatmüdigkeit.
Kommentare: 2 beantwortet, 10 übersprungen (leer/Spam/Eigenwerbung). Kein Fehler gemeldet.

## TECHNIK-PROBLEM
- Keins im Log: Läufe 17.12. grün, Kommentare für FD #22, Detective #2 und MS #14 gepostet. Der Kommentar-Abruf läuft (177 Kommentare, 12 unbeantwortet).
- **Kleiner Code-Fix (heute gepusht):** Flag Blitz Short war fest auf 10 Flaggen verdrahtet (QA ließ nur 10 Runden zu, die Anzeige zeigte „/10“). 10 × 3 s ≈ 31 s verstößt aber gegen die feste ≤ 30-s-Regel (E51). Jetzt erlaubt `growth/qa.py` 8 oder 10 Runden, und `FlagBlitzShort.tsx` zeigt „/{Rundenzahl}“. Mit 8 Runden ist das Video ≈ 26 s lang.
- Queue lückenlos bis 1.1. (45 Items). Heute 2.–4.1. anlegen.

## Zuschauer
- Beantwortet (2):
  - @Ner0zurr15 („Pls put Estonia in a vid“) → Ankündigung FD #31 Estonia am 2.1.
  - @mikeymusicanimations („try something really hard like Tuvalu or Fiji“) → Hinweis, dass die LEGEND-Runde von FD #30 (31.12.) genau Tuvalu/Fiji ist.
- Übersprungen (10): leere Kommentare (@elsiebenitez4117, @KurtRussellMCamama, @Musytayh67), Spam (@ionlyhaveswag), Eigenwerbung (@brainyfactsplus), „First pls pin“/„First comment“ (bereits gesehen, kein Inhalt) sowie ältere, schon behandelte Einträge.
- Fehler-Hinweise: keine.
- **Wünsche im Plan:** Estonia → FD #31 (2.1. 12:00, „You Asked for It“). Tuvalu/Fiji ist schon in FD #30 (31.12.) → im Pin von FD #30 erwähnen: „You asked for Tuvalu vs Fiji – here it is!“.

## Diagnose (Videos ≥ 3 T; Format-Mediane ab 15.11.: UD 3.733 · WC 3.448 · MS 3.072 · FD 2.758 · RoF 2.382 · FL 2.288)
- **RoF #15 Bahrain (14.12. 21:00) 1.414** < RoF-Median. Ursache: kleines Titelland + feines Detail. Der Fix gilt schon (RoF nur große Länder: Egypt, France, Netherlands).
- **WC #5 USA (14.12. 16:00) 2.555** < WC-Median. Ursache: 16:00-Slot (Ø 2.079) → liegt im Slot-Rahmen, kein Format-Problem.
- **MS #12 Somalia 1.950 / Flashlight #2 2.083 (13.12.)** – schon diagnostiziert (unbekanntes Land / exotische Mystery-Flagge), Fix läuft.
- **E48 Flag Detective #1: 1.117 nach 2,1 T** (Ziel 2.300). Detective #2: 639 nach 2 h. Ursache: 5 Fälle in 29 s sind zu dicht, und der Look weicht stark vom bekannten Kanal-Look ab. Verdict nach #3 (19.12.) am 22.12. Bis dahin ist keine weitere Folge eingeplant.
- **Frühwarnung (< 3 T):** RoF #16 Vatican 934 nach 21 h (Kleinstaat trotz „You Asked for It“). UD #8 Finland 1.142 nach 1,25 T. → Die Regel „Titelland mit großem Publikum“ gilt jetzt für alle Formate. Wünsche zu Kleinstaaten bedienen wir als Nebenrunde, nicht als Titel.
- **Abos/1.000 je Format (≥ 3 T, ab 15.11.):** MS 2,56 · FL 2,01 · RoF 1,90 · UD 1,57 · WC 1,42 · FD 1,33 · Countryball-Long 0,57 (n=1). Kein Format liegt unter 0,5 bei ≥ 5 Videos → nichts streichen. FD ist das schwächste Abo-Format, deshalb laufen FD-Folgen nur noch mit Wunsch oder starkem Event-Haken.
- **Kanal-KPI:** 1,25/1k (Ziel 2,0 ✗). Die Abo-Zahl ist auf Kurs für 500 am 31.12.

## Konkurrenz-Gewinner heute (competitors.md 17.12., letzte 30 T)
| # | Video (Kanal) | Views / × | Länge | Muster | → unser Slot |
|---|---|---|---|---|---|
| 1 | „The UK Is One Country But 4 Times 4?“ (FlameTimer) | 61k / 6,6× | 0:20 | Überraschungs-Fakt über die 4 UK-Nationen | FD #32 UK & Ireland Edition (3.1. 12:00): „Wales fehlt auf dem Union Jack“ |
| 2 | „Quick Weight Conversions, No Hesitation“ (FlameTimer) | 123k / 13,1× | 0:16 | Tempo, keine Pause | E55 Flag Blitz #1 (3.1. 16:00) |
| 3 | „guess the correct missing latter“ (Math Quiz) | 437k / 90× | 0:55 | ein Element fehlt | MS #24 Pakistan, MS #25 Argentina |
| 4 | „Can You Name The TV Show By a Car?“ (Quibby) | 102k / 301× | 8:00 | Teil statt Ganzes | Flag Zoom-Serie (#2 am 30.12., #3 nach E53-Verdict) |
| 5 | „Language reading challenge“ (Chauncey Asks) | 3,46 Mio / 14× | 3:00 | Wissens-Twist an Bekanntem | Fakten-Antwortzeilen (Wales/Dragon, Bhutan-Drache) |

## 3-Tage-Plan – NEU anzulegen: 2.–4.1.
Feste Regeln für alle Items (unverändert): flagduel-Renderer (Ausnahme: Flag Blitz = flagblitzshort), sfx/music-tension.wav, 4 Runden (Blitz: 8), ≤ 30 s, think 2,0/2,0/1,9/2,2, Antwortzeile ≤ 6 Wörter, Pin „Comment your score /4 AND your country 👇“, 7-T-Regel per Skript (auch Nebenländer), Fake ≠ echte Flagge (Kontaktbogen), nie streng abwechselnde Lösungsseiten. Gesprochene letzte Zeile „Follow for number N+1!“ plus `outroSub` „FOLLOW FOR #N+1“. Folgt die nächste Folge am Folgetag, heißt es stattdessen „FOLLOW – #N+1 TOMORROW“.

| Datum / Slot | Format | Inhalt | Titel | Hook / 1. Frage | Warum | Erfolg |
|---|---|---|---|---|---|---|
| **2.1. (Sa) 12:00** | Flag Duel #31 | Titelland **Estonia** in Runde 1 (Paar EE/BW – Blau-Schwarz-Weiß vs. Botswana), 3 weitere Look-alike-Paare nach 7-T-Skript | Flag Quiz #31: Which One Is Estonia? You Asked for It 🌍 #shorts | „You asked for Estonia. Which one is it? Left, or right?“ | **Zuschauerwunsch** (@Ner0zurr15); EE ist ab 2.1. frei (8 T) | ≥ 2.800 n. 3 T |
| 2.1. 16:00 | Wrong Color #14 | Titelland **Italy** (it-color; darf weder Irland noch Mexiko ohne Wappen ergeben) + 3 freie Länder | Flag Quiz: Which Color Is Wrong? #14 Spot the Real Italy 🎨 #shorts | „One color is wrong. Which is the real Italy?“ | großes Publikum, IT frei (8 T) | ≥ 2.500 n. 3 T |
| 2.1. 21:00 | Missing Symbol #24 | Titelland **Pakistan** (pk-detail: Halbmond+Stern fehlen) + 3 freie Länder | Missing Symbol Flag Quiz #24: Spot the Real Pakistan – Can You Get 4/4? 🔍 #shorts | „Something is missing. Which is the real Pakistan?“ | MS = beste Abo-Quote (2,56); PK = großes Publikum, frei (7 T) | ≥ 3.000 n. 3 T |
| **3.1. (So) 12:00** | Flag Duel #32 **UK & Ireland Edition** | EASY England/Georgia · MEDIUM Scotland/Jamaica · HARD Ireland/Ivory Coast · LEGEND **Wales/Bhutan** (beide Drachen) – Flaggen gb-eng, gb-sct, gb-wls vorhanden | Flag Quiz #32: Which One Is Wales? Not on the Union Jack 🐉 #shorts | „Which one is England? Left, or right?“ – LEGEND-Antwort: „Left! The only UK nation missing from the Union Jack.“ (Seite anpassen) | Konkurrenz #1 (FlameTimer 6,6×); belegter Fakt (Wales ist nicht auf dem Union Jack, historic-uk.com); UK/IE = Top-Zuschauerländer | ≥ 3.500 n. 3 T |
| 3.1. 16:00 | **E55 Flag Blitz #1** (flagblitzshort, 8 Runden) | 8 Flaggen EASY→LEGEND (2×EASY, 2×MEDIUM, 2×HARD, 1×EXPERT, 1×LEGEND), per 3,0 s, think 2,0, ≈ 26 s; nur Länder, die nach dem 7-T-Skript frei sind | Flag Blitz #1: Name All 8 Flags, 3 Seconds Each ⚡ #shorts | Hook-Text „8 FLAGS. 3 SECONDS EACH.“, gesprochen „Eight flags, three seconds each. Go!“ | Konkurrenz #2 (Tempo 13×); neuer Look gegen Formatmüdigkeit (Reichweite seit 13.12. ≈ halbiert) | ≥ 2.300 n. 3 T UND stayed ≥ 60 % |
| 3.1. 21:00 | Real or Fake #26 | Titelland **Netherlands** (nl-swap oder nl-mirror; Kontaktbogen: darf nicht Russland/Kroatien/Paraguay ergeben) + 3 freie Länder | Real or Fake Flag? #26 Spot the Real Netherlands – Can You Get 4/4? 🧐 #shorts | „Only one is real. Which is the real Netherlands?“ | großes Land (NL frei, 9 T); RoF-Abos 1,90/1k | ≥ 2.300 n. 3 T |
| **4.1. (Mo) 12:00** | Missing Symbol #25 | Titelland **Argentina** (ar-detail: Sonne fehlt; Kontaktbogen gegen echte Flaggen prüfen) + 3 freie Länder | Missing Symbol Flag Quiz #25: Spot the Real Argentina – Can You Get 4/4? 🔍 #shorts | „Something is missing. Which is the real Argentina?“ | MS im stärksten Slot; AR frei (9 T) | ≥ 3.500 n. 3 T |
| 4.1. 16:00 | Wrong Color #15 | Titelland **Mexico** (mx-color; darf nicht Italien ergeben → Adler bleibt, Farbe im Wappen- oder Grünfeld ändern) | Flag Quiz: Which Color Is Wrong? #15 Spot the Real Mexico 🎨 #shorts | „One color is wrong. Which is the real Mexico?“ | MX frei (8 T), großes Publikum | ≥ 2.500 n. 3 T |
| 4.1. 21:00 | Upside Down #16 | Titelland **Brazil** (br-flip) + 3 Flips großer Länder | Upside Down Flag Quiz #16: Spot the Real Brazil – Can You Get 4/4? 🙃 #shorts | „One is upside down. Which is the real Brazil?“ | UD #7 Brazil 3.732 = über dem UD-Median; BR frei (7 T) | ≥ 2.300 n. 3 T |

Kein automatischer Long (Pause laut STRATEGIE 06.12.). Countryball-Longs sind Hand-Uploads des Besitzers.

## Ideen-Backlog (gerankt)
1. **Countryball-Story-Long als feste Wochen-Serie (Besitzer, Hand):** „Cruise Ship“ 1.813 und „Zombie Apocalypse“ 1.698 nach ≈ 1 T – die stärksten Longs des Kanals. Thumbnail mit Zahlen-Konflikt wie „ONLY 6 SEATS“.
2. **Flag Blitz als Serie** – wenn E55 ✓ (Verdict 6.1.).
3. **Flag Zoom als feste Serie (alle 4 T)** – wenn E53 ✓ (Verdict 29.12.).
4. **„This Flip Means War“ als 1-Frage-Ego-Hook** (≤ 15 s) – falls UD #15 ≥ 5.000.
5. **UK-Nationen-Fakt als 1-Frage-Short:** „Which UK nation is NOT on the Union Jack?“ – falls FD #32 ≥ 3.500.
6. **Odd One Out** (Alien Quiz Christmas 648×) – Renderer fehlt.
7. **E49 Guess the Country by Its Shape** – Shape-Renderer fehlt.
8. **Find the Difference in 12 Seconds** (IQ Mazz 8×).
9. **Name the Script als „Flag + Script“-Doppelrätsel** (Chauncey Asks 2,4–3,5 Mio).
10. **Guess the Badly Drawn Flag** (Clue Senpai 13×).

## Für den Produktions-Agenten (heute, 18.12.)
1. **Lege 2.–4.1. an** (9 Items laut Tabelle). Danach ist die Queue lückenlos bis 4.1.
2. **FD #31 Estonia:** Beschreibung beginnt mit „You asked for it 👀“. Pin: „Comment your score /4 AND your country 👇 Which country should we do next?“
3. **FD #32 UK & Ireland:** Beschreibung mit dem Satz „Wales is the only nation of the UK not represented on the Union Jack.“ Keine weiteren Behauptungen, keine erfundenen Prozentzahlen. Nordirland (Ulster Banner) **nicht** verwenden, weil es keine offizielle Flagge ist. Bhutan (27.12.) und Jamaica (27.12.) sind am 3.1. genau 7 T frei.
4. **E55 Flag Blitz #1:** Story nach `stories/growth/flag-blitz-short-demo.src.json`, aber **8 Runden** (QA erlaubt jetzt 8 oder 10). Hook manuell setzen, nicht „ALL 10 IN 30 SECONDS“ aus hooks.py. `outro.sub` „FOLLOW FOR #2“. QA-Dauer muss ≤ 30 s sein.
5. **FD #30 (31.12.) Pin nachträglich ergänzen:** „You asked for Tuvalu vs Fiji – it's the LEGEND round! 🎆“ (nur ein Emoji im Pin, das 🎆 ersetzt den alten). Den Titel nicht ändern.
6. 7-T-Regel per Skript für alle Nebenländer. Achtung: Australia steht am 1.1. in Flashlight #4 und Turkey/Azerbaijan/Rwanda am 1.1. in MS #23.
7. Hand-Uploads des Besitzers nicht anfassen. SPEECH_FIXES nicht zurückdrehen.
