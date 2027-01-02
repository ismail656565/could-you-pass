# Plan – 2027-01-02 (Sa)

Report 1.1. 18:46: **633 Abos** (+22 seit 31.12. 18:47). Quiz: Flashlight #8 1.029 n. ≈ 4 h öffentlich (Stand Report), Flashlight #7 1.156 n. 3,1 T (Ø 75,3 %, 2 Abos, 4 Komm.), Duell 1936 1.269 n. 4,1 T (Ø 90,4 %, 0 Abos). Besitzer: „Heat“ 56.897, „One of These Flags Is Fake“ 31.187, „Germany Arrived 3 Hours Early“ 22.034 n. ≈ 24 h.
Kommentare: **2 beantwortet** (Flashlight #8 „Vietnam“, Dank im Thread unter dem Besitzer-Short), 10 übersprungen (leer, Zeichensalat, politisch, Klick-Köder). Keine Fehler-Hinweise, keine neuen Wünsche.
**Änderung:** keine am Ablauf. Heute Estonia (Zuschauerwunsch), morgen E73 (Titel als Frage). **Auffällig:** Shape #1 steht seit spätestens 30.12. 18:20 auf „privat“ (siehe unten) – nicht von uns, Besitzer informiert.

## TECHNIK-PROBLEM
1. **Shape #1 (`country-shape-1`, veröffentlicht 30.12. 16:00) ist privat.** Report 30.12. 18:20 und 1.1. 18:46: `privacyStatus: private`, kein `publishAt`, 849 Views bis dahin. Im log.txt gibt es **keinen** Eintrag „auf privat gestellt“ (der Befehl `autopilot.py private` ist ohnehin durch `modifyPublishedVideos` gesperrt). Wahrscheinlich im Studio von Hand oder durch YouTube. Wir ändern nichts (Regel: veröffentlichte Videos nicht anfassen). Entscheidung beim Besitzer. Folge: E49/E66 (Shape) nur mit 849 Views auswertbar.
2. **TikTok – Kanalabgleich 2.1. 02:56 UTC rot (exit 1):** kein Code-Fehler. Der Lauf meldet absichtlich einen Fehler, weil für 3 Besitzer-Shorts die Datei fehlt: `zajsvBlfgK0` (Heat), `nY9yrzVIku0` (Germany 3 Hours Early), `rnlISavpZ3Q` (Ottoman Sultan). **Fix (Besitzer):** die MP4s als `<id>.mp4` in den Draft-Release `tiktok-inbox` legen. Die 2 Backfill-Posts (Upside Down #3, Flag Quiz #13) wurden trotzdem angelegt, Sync-Commit existiert.
3. Quiz Autopilot: alle Läufe grün (zuletzt 2.1. 01:19 UTC). `queue/review/` existiert nicht (0 Items). Analytics-API hatte am 1.1. 18:46 einmal HTTP 500, der einfachere Abruf klappte.

## Zuschauer
- **Flashlight #8**: @DuckEditsFR, @BlackPencil, @SunnyDng lösen die Mystery-Runde richtig („Vietnam“). Antwort verweist auf Flashlight #11 (4.1.), das die fünf Sternspitzen auflöst. Das Versprechen ist durch die Queue gedeckt.
- **Besitzer-Short „Germany Arrived 3 Hours Early“ (`nY9yrzVIku0`)**: Zuschauer erzählen eigene Bräuche (Türkei: Geschenke für alle). Kurz gedankt.
- Übersprungen (10): Zeichensalat (2), leer (3), „Fahh“, „Garmaty“, „Hocvyuu6“, „sex, Seven🇲🇦“, „Which one is the real Japan flag … like“ (Klick-Köder), politisch (2: „Muerte a UK y USA“, T-34/Stalin).
- Wünsche: keine neuen. Estonia-Wunsch (@Ner0zurr15) läuft heute 16:00.

## Diagnose (Videos ≥ 3 T; Report 1.1. 18:46, Ø angesehen/Abos Schätzung (Analytics))
| Video | Alter | Views | Ø angesehen · Abos (/1k) · Komm. | Ursache (wahrscheinlich) |
|---|---|---|---|---|
| Flashlight #6 (Kern) | 6,1 T | 1.887 | 75,8 % · 7 (3,8) · 7 | beste Erklärung, Plateau erreicht |
| Zoom #5 (Kern) | 5,1 T | 1.559 | 71,2 % · 2 (1,4) · 1 | Erklärungen ohne Überraschung |
| Duell 1936 (Kern) | 4,1 T | 1.269 | **90,4 %** · 0 · 2 | kurz (21 s) hält, Pointe „identisch“ als Fehler gelesen |
| Flashlight #7 (Kern) | 3,1 T | 1.156 | 75,3 % · 2 (2,0) · 4 | Titel „No Red, White or Blue“ beschreibt statt fragt; Kommentare ok |
| Shape #1 (Kern) | 3,1 T | 849 (privat) | – | neuer Look, Länder teils schwer; Reichweite seit Privat-Status abgeschnitten |
| Zoom #4 / Blitz #3 (kernlos) | 7,1 T | 1.236 / 1.202 | 74,6 % / 83,5 % · 2 / 1 | Wiederholung ohne Klick-Grund |
- **Kern gegen reine Quizrunden (4 vs. 2 öffentliche Folgen):** Views-Median 1.414 vs. 1.219 (+16 %), Ø angesehen 78,2 % vs. 79,0 % (gleich), Abos/1k 0–3,8 (Ø 1,8) vs. 0,9–1,7 (Ø 1,3), Kommentare Ø 3,5 vs. 2,5. Der Kern bringt etwas mehr Gespräch und Abos, aber keine Reichweite. Kleine Stichprobe.
- **Die Grenze ist der Einstieg, nicht das Thema.** Besitzer-Flaggen-Short „One of These Flags Is Fake“ 31k in 3 T, unsere Flaggen-Quiz 1–2k. E73 (morgen) prüft die Titel-Hälfte dieser These. Kürzere Folgen halten besser (Duell 21 s → 90 %, Flashlight 28–30 s → 75 %).
- Weniger Views bei 1 Folge/Tag sind erwartet, kein Grund für tägliche Duelle.

## 3-Tage-Plan (2.–4.1.) – höchstens 1 Quiz/Tag um 16:00; 21:00 bleibt frei
| Tag / Slot | Format | Titel (EN, exakt) | Eigener Kern (1 Satz) | Runden / Ablauf | Fakten prüfen | Renderer | Erfolg |
|---|---|---|---|---|---|---|---|
| 2.1. 16:00 | Duell mit Geschichte (Queue, fertig, E68, Zuschauerwunsch) | You Asked for Estonia: The Banned Flag That Came Back 🏰 #shorts | Eine verbotene Flagge kehrt zurück (Estland, 24.2.1989 wieder auf dem Pikk Hermann) | BW/EE · AT/LV „Which flag was banned?“ | erledigt 27.12. | flagduel (vorhanden) | ≥ 2.300 n. 3 T UND Komm. ≥ 5 |
| 2.1. 21:00 | – leer – | | | | | | |
| 3.1. 16:00 | Zoom #6 (Queue, fertig, E73) | This Sun Has Exactly 8 Rays. Do You Know Why? 🔎 #shorts | Jedes Symbol hat einen Grund; der Titel stellt die erste Frage, Runde 1 beantwortet sie | PH · PK · AG · GQ | belegt (je 2 Quellen in `evidence`); GQ als „local legend“ | flagzoom (vorhanden) | ≥ 2.000 n. 3 T UND Ø ≥ 80 % |
| 3.1. 21:00 | – leer – | | | | | | |
| 4.1. 16:00 | Flashlight #11 (Queue, fertig) | Flashlight Flag Quiz #11: What Do These Stars Stand For? 🔦 #shorts | Sterne zählen mal Gruppen (VN: fünf Spitzen), mal Landesteile (BR: ein Stern pro Bundesstaat + Hauptstadtbezirk) | R1 Auflösung VN aus #8 · BR · Mystery EG | belegt (3 bzw. 2 Quellen) | flashlight (vorhanden) | ≥ 2.000 n. 3 T UND Komm. ≥ 5 |
| 4.1. 21:00 | – leer – | | | | | | |
Titel von Flashlight #11 bleibt bewusst im Serien-Stil: Sonst ändern sich am 3. und 4.1. zwei Dinge gleichzeitig, und E73 wäre nicht auswertbar. Fällt E73 am 6.1. positiv aus, bekommen die nächsten Folgen ab Zoom #8 Frage-Titel.
Danach: 5.1. Zoom #8 (Tiere) → 6.1. Flag Story Rumänien/Tschad (fertig) → 7.1. Flashlight #12 → 8.1. Flag Story Paraguay → 9.1. Flashlight #13 „Lying“ → 10.1. Zoom #10 → 12.1. Shape #2 (nur mit Kern, sonst parken). Kein Format zweimal hintereinander.

## Ideen-Backlog (gerankt)
1. **„Nepal's Flag Comes With Building Instructions“** (Flag Story, content-plan 18.1.): Die Verfassung beschreibt die Flagge als Bauanleitung mit Linien und Maßen; einzige nicht rechteckige Nationalflagge. Wendung: Die Flagge entsteht Strich für Strich nach der Anleitung. Aktueller Anlass: Kathmandu Post 26.12.2026 über den Ingenieur, der die Maße standardisierte – im Video **nicht** als Aufhänger verwenden (Todesfall), nur als Bestätigung, dass das Thema gerade gesucht wird. Fakten: Wikipedia + FOTW + Verfassungstext.
2. **„Name the Country From What It Calls Itself“** (Suomi, Hellas, Nippon, Sakartvelo, Druk Yul, Magyarország): Eigenname und Weltname passen nicht zusammen, ein Satz warum. Länder-Stolz erzeugt Kommentare (Hitze-Short). Quellen-Kandidaten: Wikipedia „English exonyms“, Starkey Comics (Etymologien). Keine Kopie der Chauncey-Folgen. Frühestens 11.1.
3. **Romania/Chad** läuft 6.1. – bei Erfolg Reihe „Almost Twins“ mit je eigener Geschichte (Monaco/Indonesien 16.1.).
4. **„This Country Changed Its Name… Then Changed It Back“** (Siam 1939 → 1945 → 1949 Thailand, belegt). Frühestens 13.1.
5. **„Why Is This Border a Straight Line?“** (49. Breitengrad 1818) – Abstand zum Besitzer-Short „Straight Borders“, andere Frage, Mitte Januar.
6. **„Which Country Writes Like This?“** – Georgisch, Armenisch, Thai, Ge'ez; Noto-Fonts (OFL), Renderer neu.
7. **Flag Story Philippinen** (verkehrt herum = Krieg) 11.1., **Dänemark** 13.1.
8. **Monaco/Indonesien** 16.1. mit „IDENTICAL?“ im Bild (Lehre Duell 1936).
9. **Detective-Short** zum Besitzer-Long „8 Suspects. 9 Cups.“ (14.1.).
10. **„Mistake or Rule?“** – nur nach Freigabe durch den Besitzer.

## Für den Produktions-Agenten (heute, 2.1.)
1 Quiz/Tag um 16:00 (`SHORT_SLOTS` nicht ändern). Keine Füller, geparkte Folgen bleiben geparkt, veröffentlichte Videos nicht anfassen (auch Shape #1 nicht: kein `private`-Befehl, kein retitle.json), nichts Bezahltes, keine anderen Kanäle, keine Longs.
1. **Estonia heute unverändert laufen lassen.** Nur prüfen, dass das Item sauber im 16:00-Slot liegt.
2. **Zoom #6 (3.1.) und Flashlight #11 (4.1.) nicht mehr ändern** (E73 braucht einen sauberen Vergleich).
3. **Shape #2 (12.1.):** `differentiator.coreIdea` nach dem Muster von Shape #1 („Warum sieht die Form so aus?“, eine belegte Ursache pro Auflösung) ergänzen oder nach `parked/` verschieben. Entscheidung bis 10.1. Shape #1 ist mit 849 Views (danach privat) kein Beleg für das Format, also eher parken, falls kein starker Kern entsteht.
4. **Flag Story Nepal vorbereiten (Backlog 1, Ziel 18.1. laut content-plan):** Bauanleitung aus der Verfassung (Anhang 1) in 4–5 Schritte zerlegen, Fakten mit 2 Quellen (Wikipedia „Flag of Nepal“, FOTW np.html). Prüfen, ob `flagstory` Linien schrittweise zeichnen kann, sonst kleinen Overlay-Schritt ergänzen. Keine Aussage zum Todesfall im Video.
5. Guard + `python3 autopilot/growth/retention.py`. Ø angesehen von Flashlight #8 und Shape #1 nachtragen, sobald Analytics sie liefert.
