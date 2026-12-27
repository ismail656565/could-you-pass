# Plan – 2026-12-27 (So)

Neuester Report 26.12. 16:49: **473 Abos** (+6 seit 25.12. 17:31). Countryball-Short „Russia Underestimated Japan“ (Besitzer) **2.744 Views** nach ≈ 1,7 T, Time-Zones-Short (Besitzer) 852 nach ≈ 21 h; Quizfolgen dieser Woche 930–1.270. Flashlight #6 385 nach ≈ 2 h.
Kommentare: 1 beantwortet (richtige Mystery-Lösung „Kyrgyzstan“), 6 übersprungen (leer, Zeichensalat, ohne Bezug). Keine Fehler-Hinweise, keine neuen Wünsche.
Änderung: Laut Besitzer-Entscheidung vom 26.12. gibt es **nur noch 1 Quiz pro Tag (16:00)**, dazu sein Countryball-Short 18:30. Die Queue hat noch Tage mit zwei Quizfolgen und Folgen mit 21:00 → neu geordnet (unten). Kleiner Code-Fix: nachgerückte Folgen behalten nicht mehr ihre alte Uhrzeit.

## TECHNIK-PROBLEM
- **Behoben (Code):** `produce()` hat eine vom Vortag nachgerückte Folge mit ihrer alten Uhrzeit veröffentlicht (z. B. Flashlight #7 sonst am 28.12. um **21:00** statt 16:00). Jetzt bekommt eine nachgerückte Folge, deren Uhrzeit nicht in `SHORT_SLOTS` steht, den freien Slot (16:00). Folgen am eigenen Tag behalten eine bewusst gesetzte Uhrzeit (Kiribati 12:00). Getestet (Simulation + 68 Tests grün), gepusht.
- Sonst keins: Läufe 26.12. grün, `queue/review/` gibt es nicht (0 Items), Guard 0 Sperren.

## Zuschauer
- Beantwortet: @LosHermanos2099 „Kyrgyzstan“ (Flashlight #6) → richtig, Auflösung kommt in Flashlight #7.
- Übersprungen (6): 2 leere Kommentare, Zeichensalat (×2), „Fahh“, „Corps D'accord Ismo Loc“ (kein Bezug).
- Fehler-Hinweise: keine. Wünsche: keine neuen. **Estonia (Zuschauerwunsch) bleibt am 2.1.**

## Diagnose (öffentliche Views 26.12. 16:49; Ø angesehen nur, wo Analytics schon Daten hat)
| Video | Alter | Views | Ø angesehen / Abos | Ursache (wahrscheinlich) |
|---|---|---|---|---|
| UD #11 South Korea (22.12.) | 4,2 T | 7.411 | 93,9 %, 11 Abos | Bekanntes Land + klare Aufgabe – trägt weiter (+92/24 h, flacht ab) |
| Zoom #1 (21.12.) | 5,2 T | 2.836 | 84 % | Erstausgabe eines Prinzips |
| Color #9 India (24.12., alt geplant) | 2,2 T | 2.265 | – | Bekanntes Land, klare Aufgabe; alte Vorlage, wird nicht fortgesetzt (YPP-Strategie: keine neuen „Spot the Real“-Varianten ohne Kern) |
| MS #16 Brazil (23.12.) | 3,2 T | 1.911 | 81,5 %, 1 Abo | Bekanntes Land, aber Vorlage zum 16. Mal |
| Zoom #2/#3 (22./24.12.) | 4,2/2,2 T | 1.359 / 1.266 | 85 % / – | Gleiches Prinzip, nur andere Länder → Einstieg ohne neuen Klick-Grund |
| Flashlight #4/#5 (23./24.12.) | 3,2/2,2 T | 1.266 / 1.158 | 74 %, 3 Abos / – | Mystery bringt Kommentare (6 bei #4), aber Ø angesehen niedrig: Auflösung der Vorfolge am Anfang setzt Vorwissen voraus |
| Blitz #1/#2 (22./23.12.) | 4,2/3,2 T | 1.297 / 1.058 | 82 % / 88 %, 0 Abos | Reine Abfrage → geparkt (richtig) |
| Countryball-Short (25.12., Besitzer) | 1,7 T | 2.744 | – | Konflikt + Figuren + eigene Geschichte – bestes Short-Signal der Woche |
- **Eigener Kern gegen reine Quizrunden:** Erste Folgen nach neuer Regel (Flashlight #6 26.12., Zoom #5 heute) sind noch < 3 T alt → kein Urteil. Vorher: Erstausgaben/klare Aufgaben (UD #11, Zoom #1, Color #9) 2.265–7.411 gegen Wiederholungen mit nur neuen Ländern 1.058–1.359; Abos/1k ≈ 1,5 (UD #11) gegen ≈ 0–2 (kleine Zahlen). Stichprobe klein.
- Weniger Views durch nur 1 Quiz pro Tag sind erwartet und **kein Grund, zu täglichen Duellen zurückzugehen**.

## 3-Tage-Plan (27.–29.12.) – 1 Quiz pro Tag, 16:00
Regeln: ≤ 30 s, Musik laut STRATEGIE Ton, E60, keine Mengen-Aussagen. 18:30 gehört dem Countryball-Short des Besitzers (nicht von uns geplant).

| Tag / Slot | Format | Titel (EN, exakt) | Eigener Kern (1 Satz) | Runden / Ablauf | Fakten prüfen | Renderer | Erfolg |
|---|---|---|---|---|---|---|---|
| 27.12. 16:00 | Zoom #5 (Queue, heute früh produziert) | Zoomed In Flag Quiz #5: Tiny Details, Big Meanings 🔎 #shorts | Ausschnitt erraten, dann erfahren, was das Detail bedeutet | KR · BD · ZA · UZ | erledigt 25.12. | flagzoom (vorhanden) | ≥ 2.000 n. 3 T UND Ø angesehen ≥ 82 % |
| 28.12. 16:00 | Duell mit Geschichte (Queue, fertig, E65) | Two Countries, One Flag: Who Changed It After 1936? 🏅 #shorts | Zwei Länder merken 1936, dass ihre Flaggen gleich sind – wer ändert was? | 1936 identisch → Liechtenstein fügt 1937 die Krone hinzu | erledigt 25.12. | flagduel (vorhanden) | ≥ 2.500 n. 3 T UND Komm. ≥ 5 |
| 29.12. 16:00 | Flashlight #7 (Queue, fertig; von 27.12. 21:00 verschoben) | Flashlight Flag Quiz #7: The Flag With No Red, White or Blue 🔦 #shorts | Regel-Rätsel: Welche Flagge kommt ohne Rot, Weiß und Blau aus? | KG (Auflösung #6: 40 Strahlen = 40 Stämme) · JM · Mystery CU | erledigt 25.12. | flashlight (vorhanden) | ≥ 2.000 n. 3 T UND Komm. ≥ 5 |

Warum diese Reihenfolge: Flashlight #7 löst das Mystery von #6 auf und darf nicht hinter Shape/Zoom #6 zurückfallen; Duell (Geschichte) liegt zwischen zwei Quiz-Mechaniken → kein Format zweimal hintereinander.

Ausblick (Produktion ordnet Queue so):
- **30.12. 16:00 Shape #1** „Guess the Country by Its Shape #1: Why Does It Look Like That? 🗺️ #shorts“ (VN/GR/MX/CM, fertig).
- **31.12. 12:00 Kiribati-Duell** – nur mit neuem Kern **„The country that deleted a day“**: Kiribati verschob 1995 die Datumsgrenze, der Osten übersprang den 31.12.1994; seitdem erreichen die Line Islands (UTC+14) Neujahr zuerst. Neuer Titel: „The Country That Deleted a Day – and Now Sees 2027 First 🎆 #shorts“. Belege: Wikipedia „Time in Kiribati“, WorldAtlas, History UK, IANA tz-Liste. Ohne Umbau → parken.
- **1.1. 16:00 Flashlight #8** „Same Star, Different Meaning“ (löst CU aus #7 auf). Shape #2 („First Quiz of 2027“) → nach hinten (≥ 5 Tage Abstand zu Shape #1), Titel ohne Neujahrsbezug.
- **2.1. 16:00 Estonia „You asked“** (Zuschauerwunsch, Duell mit Geschichte; Kern: verbotene Flagge kehrt 24.2.1989 auf den Pikk Hermann zurück – neutral erzählen). Fehlt die Folge bis 1.1., bleibt der Tag leer.
- **3.1. 16:00 Zoom #6** „Four Symbols – What Do They Stand For?“.
- Zoom #8, Flashlight #11–#14, Zoom #9–#11: rücken je 1/Tag nach; jede braucht vor ihrem Termin einen eigenen Kern oder wird geparkt.

## Ideen-Backlog (gerankt)
1. **„The country that deleted a day“** (Kiribati, 31.12.) – Zeit-/Datumsgrenzen-Geschichte, passt zum Time-Zones-Short des Besitzers.
2. **Duell mit Geschichte:** Estonia „You asked“ (2.1.), Tschad/Rumänien (6.1.), Indonesien/Monaco (16.1.).
3. **„Same symbol, different meaning“** als Serienkern (Stern → Sonne → Halbmond → Adler); Flashlight #8 startet.
4. **„Why does it look like that?“** für Umriss-Folgen (Shape #1/#2).
5. **Flag Story** (Paraguay zwei Seiten, 8.1.) – Renderer fehlt, bis 6.1. bauen.
6. **Build the Flag** (19.1.) – Renderer fehlt.
7. **Kalender-Kuriositäten:** Samoa übersprang den 30.12.2011 (Datumsgrenze) – Folgeidee zu #1, 2 Quellen nötig.
8. **Wie viele Länder passen in Brasilien?** (Karte, 9.1.).
9. **Einer der drei Bälle lügt** (Flashlight-Sonderfolge, 10.1.).
10. **Countryball-Short mit Quiz-Frage** zum selben Land wie der Film (YPP-Strategie Punkt 5) – erst, wenn der Film veröffentlicht ist.

## Für den Produktions-Agenten (heute, 27.12.)
Nur 1 Quiz pro Tag um 16:00 (`SHORT_SLOTS = ['16:00']`, nicht ändern). Keine Füller. Geparkte Folgen bleiben geparkt. Veröffentlichte Videos nicht anfassen. Reihenfolge = Priorität:
1. **Queue neu ordnen (umbenennen + `publishAt`):** `2026-12-27-flashlight-7` → `2026-12-29-flashlight-7` 16:00 · `2026-12-28-flag-zoom-6` → `2027-01-03-flag-zoom-6` 16:00 · `2026-12-29-country-shape-1` → `2026-12-30-country-shape-1` 16:00 · `2026-12-30-flashlight-8` → `2027-01-01-flashlight-8` 16:00 · `2027-01-01-country-shape-2` → `2027-01-06-country-shape-2` 16:00 (Titel ohne „First Quiz of 2027“) · `2027-01-01-flag-zoom-8` und alle späteren Folgen so verschieben, dass **höchstens 1 Folge pro Tag** liegt (alle 16:00). Danach darf kein Tag zwei Dateien haben.
2. **Kiribati-Duell (31.12. 12:00) umbauen** zu „The Country That Deleted a Day – and Now Sees 2027 First 🎆 #shorts“: `differentiator.coreIdea` = Datumsgrenze 1995 verschoben, 31.12.1994 im Osten übersprungen, Line Islands UTC+14 zuerst im neuen Jahr; jede Runde eine geprüfte Erklärung; Fakten mit 2 Quellen in `evidence.facts`. Gelingt das nicht sauber → parken, 31.12. bleibt leer.
3. **Estonia-Duell (2.1.) schreiben** (Vorlage `queue/parked/2027-01-02-flag-duel-28.json` nur für die Technik): Kern „verbotene Flagge kehrt zurück“, 2 Quellen (Wikipedia „Flag of Estonia“, FOTW), keine Sowjetsymbole groß zeigen, neutral. Standbilder rendern und ansehen.
4. **Flashlight #11 (künftig ≥ 4.1.)** löst noch „Kenya“ aus dem geparkten #10 auf → umschreiben (Auflösung VN aus #8: fünf Spitzen = fünf Gruppen, Kern dazu) oder parken.
5. Guard + `python3 autopilot/growth/retention.py`; keine Longs anlegen, nichts Bezahltes (kein vidIQ), keine anderen Kanäle.

## Nachtrag 27.12. 10:20 – Studio-Screenshot des Besitzers
- Countryball-Short „Everyone Blamed Russia. The Guilty One Was Tiny“: **43,9k Views in 12 h, Ø angesehen 101,8 %, Rang 1 von 10** (Studio-Wert). Klarer Gewinner, E63 ✓.
- Folge für die Quiz-Planung (ohne Änderung an Menge/Slots): ab dem nächsten Plan Quizfolgen mit **umgedrehter Erwartung** vorziehen („alle denken X – es war Y“): 31.12. „The Country That Deleted a Day“ passt; Backlog-Ideen 7 (Samoa) und 9 („Einer der drei Bälle lügt“) rücken nach oben.
- Das veröffentlichte Video bleibt unverändert. Countryball-Shorts plant und baut weiter nur der Besitzer.
