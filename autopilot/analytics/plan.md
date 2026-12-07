# Plan – 2026-12-07 (Mo)

Report 06.12. 19:06: **304 Abos** (+12 seit 05.12. 19:10, ≈ 24 h) bei **12.641 neuen Views** = **0,95 Abos/1.000** (Verlauf 2,5 → 1,46 → 1,71 → 1,10 → 0,95) → **Abo-Umwandlung ist das Problem Nr. 1**, nicht die Reichweite. Gute Starts: FD #13 Finland 6.735 (1,3 T), UD #4 Germany 1.529 (5 h), RoF #10 Japan 2.109 (1 T); schwächer: MS #8 Croatia 1.821 (1 T, 16:00-Slot), FD #14 Tuvalu 1.221 (8 h).
Kommentare: 3 neue [OFFEN] → **3 beantwortet**, 8 alte bleiben übersprungen (Spam/Kauderwelsch/eigener Kanal/Politik).
**Änderungen heute (selbst umgesetzt):** (1) **E46 ✗ → E47 vorgezogen**: gesprochenes „Follow for number N+1!“ jetzt schon in allen Queue-Shorts 7.–10.12. mit geplanter Folgenummer (10 Folgen), nicht erst ab 11.12. (2) **Antwort-Muster-Bug behoben**: 11 von 17 Queue-Shorts hatten strikt abwechselnde Lösungen (links/rechts/links …) – ein Zuschauer hat es bemerkt („it's a pattern“). Seiten in 11 Folgen neu gemischt (Antwortsatz „Left!/Right!“ mitgetauscht, Audio war noch nicht erzeugt). (3) V3-Long „Spot the Missing Symbol – 50 Rounds“ läuft heute 14:00 (Besitzer-Freigabe 06.12. 19:53).

## TECHNIK-PROBLEM
- **Behoben:** Lösungsseiten strikt alternierend (ababa/babab) in FD #15–#18, WC #2/#4, B&W #1, MS #9, RoF #12/#13, UD #6 → neue Muster (z. B. aabab, babba, baaba), nie streng abwechselnd, max. 3× dieselbe Seite. Regel für alle neuen Folgen siehe unten.
- Log 06./07.12. ohne Fehler: FD #14, UD #4, RoF #11 öffentlich, Pin-Kommentare gepostet, Kommentar-Abruf läuft. Analytics-Spalten (views/subs/avg%) für Videos ab 04.12. noch leer (Verzug 2–3 T) – normal. Einmal `retentionError` HTTP 500 bei UD #4 (YouTube-Analytics-Seite, transient) – kein Fix nötig.

## Zuschauer
- Beantwortet (3): @MdAhmed-f8x5y „5“ (RoF #10, Lob 5/5), @aly2511 „it's a pattern“ (UD #4 – recht! Muster erkannt, Fix umgesetzt), @EfrenJavellana „"Niger" 😭“ (RoF #10 Niger-Kreis-Runde).
- Übersprungen (wie bisher): @WildlyTrue65 ×2 (eigener Kanal), @NemanjaPolic „Kosovo=Serbia“ (politisch), „/“, „cat“, „uhijh“, Kauderwelsch ×2.
- Fehler-Hinweise: keine neuen (Map #8 längst beantwortet). Der Muster-Hinweis ist ein **Qualitätsfehler** (kein Faktenfehler) → behoben + Regel.
- Wünsche: keine neuen; offen bleiben Mongolia/Asia (RoF #14 12.12. ✓ eingeplant), Malaysia (FD #19 12.12. ✓).

## Diagnose (Videos ≥ 3 T; Flaggen-Short-Median ≈ 2.500 Views)
| Video | Views | Ursache | Fix |
|---|---|---|---|
| **Abo-Quote gesamt** | 0,95/1k (24 h) | Seit E45 (Loop-Ende „Go again!“ ab 04.12.) fehlt der gesprochene Follow-Grund; Text-Endkarte E46 wirkt nicht (1,46 → 1,10 → 0,95) | **E47 sofort** in allen Queue-Folgen mit Folgenummer; Verdict 11.12. (statt 15.12.) |
| RoF #9 New Zealand (3.12.) | 1.438 · 1 Abo | NZ/Australien = Standardwissen, kein Aha | Titel-Land mit überraschendem Fake (schon Regel) |
| GtL #1 Lao (1.12.) | 1.210 | Thema außerhalb Flaggen | beendet (E31 ✗) |
| Flag Blitz #2 Long (3.12.) | 103 · CTR 2,6 % | Thumbnail/CTR, kaum Impressionen | V3-Longs mit neuem Broadcast-Look ab heute |
| Flag-Test-Long (5.12.) | 85 | Hochformat-Render (Bug) | erledigt, nie mehr Long über FlagDuel |
- **KPI Abos/1.000 je Serie (Analytics, Videos 24.11.–3.12.):** Missing Symbol **3,13** · Upside Down **3,50** · Wrong Color 2,58 · Real or Fake 2,21 · Flag Duel **1,41** · Longs 3,1 (n klein). Kein Format < 0,5 → nichts streichen; FD bleibt wegen Reichweite (Median 2.739), aber nicht mehr täglich als einziger 12:00-Slot.
- Ziel 2,0/1k bis 15.12.: aktuell ✗. Ziel 500 Abos bis 31.12.: braucht ≈ 8/T → bei 12 Abos/T auf Kurs.

## Konkurrenz-Gewinner heute (competitors.md, letzte 30 T)
| # | Video (Kanal, Abos) | Views / × | Länge | Muster | → unser Slot |
|---|---|---|---|---|---|
| 1 | „Can You Name The TV Show By a Car? / Guess All 35“ (Quibby, 300) | 89k / 261× | 8:00 | Ausschnitt statt Ganzes + Latte „All 35“ | Zoomed-In-Flaggen (Backlog #1, V3-Long-Bonusrunde existiert) |
| 2 | „guess the correct missing latter“ (Math Quiz, 8k) | 378k / 89× | 0:55 | fehlendes Element | Missing Symbol #12 (13.12. 21:00) |
| 3 | „correct missing latter“ (Math Quiz) | 133k / 31× | 1:21 | gleiche Serie, Folge 2 | MS bleibt Serie mit Nummern |
| 4 | „Smarty pants“ (Your.bummy.quizzes, 5k) | 1,32 Mio / 32× | 1:05 | Mitraten in Echtzeit, Schulwissen | Muster „mitzählen“ → Pin „Comment your score /5“ bleibt |
| 5 | „TEST YOUR IQ IN 9 MIN“ (Clear Think, 8,2k) | 58k / 41× | 8:59 | Zeitversprechen im Titel, ~9 Min. | V3-Long-Titel testen: „… in 9 Minutes“ (Long #2) |

## 3-Tage-Plan
Queue 7.–12.12. steht (18 Shorts + V3-Long heute). Produktions-Agent legt heute **13.12. + 14.12.** an, 15.12. morgen. Feste Regeln aller Flaggen-Shorts wie bisher: flagduel-Renderer, Musik `sfx/music-tension.wav` 0.10, CC0-Sounds, think 2.6/2.3/2.0/1.9/1.8, ≤ 32 s / ≤ 80 Wörter, Kurz-Erklärung pro Runde, Ende **„Got all five? Follow for number N+1! Go again!“** (nur wenn N+1 geplant), outroText „GOT 5/5? HIT LIKE“, outroSub „FOLLOW – #N+1 TOMORROW/SOON“ (nur wahr), Pin „Follow for #N+1 … 🔔 Comment your score /5 AND your country 👇“. cardColors = Renderer-Standard. **Lösungsseiten nie streng abwechselnd.**

| Datum / Slot | Format | Thema / Runden | Titel | Hook | Warum | Erfolg |
|---|---|---|---|---|---|---|
| **13.12. (So) 12:00** | Flag Duel #20 (5 R.) – **Pflicht** (FD #19 verspricht #20) | EASY Belgium/Germany · MEDIUM Colombia/Venezuela · HARD **Malta/Poland** (Malta Republic Day 13.12. – Quelle prüfen) · HARD Haiti/Liechtenstein · LEGEND **Niger/India** – alle gegen queue/done (14 T) prüfen | Flag Quiz #20: Which One Is Malta? Can You Get 5/5? 🌍 #shorts | „Who is Belgium? Left, or right?“ | Exploit (FD-Median 2.739, FD #13 6.735) + Event | ≥ 2.000 n. 3 T, ≥ 1,5 Abos/1k |
| **13.12. 16:00** | **Flashlight #2** (Labor, E35 ✓) | 4 Flaggen im Dunkeln, Mix leicht→schwer (z. B. Nepal, Brazil, Kiribati, Bhutan – gegen Flashlight #1 prüfen) | Flashlight Flag Quiz #2: Who's Hiding in the Dark? 🔦 #shorts | „Only a flashlight. Which flag is hiding?“ | Flashlight #1 2.341 n. 2,1 T, 3 richtige Lösungs-Kommentare | ≥ 2.000 n. 3 T |
| **13.12. 21:00** | Missing Symbol #12 (5 R.) – MS #11 verspricht #12 | EASY **Nepal** (Sonne fehlt) · MEDIUM Vietnam (Stern fehlt) · HARD/HARD/LEGEND: neue Detail-Fakes nach Wahl (nicht ph/tr/cl/az/na, nicht MS #1–#11); Fake ≠ echte Flagge | Missing Symbol Flag Quiz #12: Spot the Real Nepal – Can You Get 5/5? 🔍 #shorts | „Which is the real Nepal? Left, or right?“ | Exploit: beste Serie (3,13 Abos/1k) + Konkurrenz #2/#3 | ≥ 2.500 n. 3 T |
| **14.12. (Mo) 12:00** | **Upside Down #7** (5 R.) statt FD (FD-Pause 1 Tag = Abwechslung) – nur wenn UD #5 (7.12.) n. 3 T ≥ 1.500, sonst FD #21 | EASY Canada? nein (#1) → **Nigeria**? (symmetrisch = ungeeignet) → Titel-Land **Brazil** (Sternhimmel kopfüber) · weitere: Mexico (Adler kopfüber), Kenya, Portugal, Sri Lanka – nur sichtbare Fehler | Upside Down Flag Quiz #7: Spot the Real Brazil 🙃 #shorts | „One flag is upside down. Which is the real Brazil?“ | UD 3,50 Abos/1k (beste Quote), UD #3 8.376 | ≥ 2.500 n. 3 T |
| **14.12. 16:00** | Labor: **Black & White #2**, falls E43 (8.12.) n. 3 T ≥ 1.500 – sonst **Flag Ladder #2**, falls E44 (9.12.) ≥ 1.500 – sonst **Wrong Color #5** | je nach Verdict; Entscheidung im Plan 11.12. (Agent legt heute Wrong Color #5 an: Titel-Land **Italy** → Grün→Blau, + 4 weitere, Fake ≠ echte Flagge) | Flag Quiz: Which Color Is Wrong? #5 Spot the Real Italy 🎨 #shorts | „One color is wrong. Which is the real Italy?“ | WC 2,58 Abos/1k, WC #1 8.142 | ≥ 2.500 n. 3 T |
| **14.12. 21:00** | Real or Fake #15 (5 R.) – RoF #14 verspricht „soon“ | Titel-Land **Bahrain** (Zacken 5 vs. 9 – Nationaltag 16.12.) · + Qatar (Zacken 9 vs. 7, Nationaltag 18.12.) · 3 weitere neue Fakes | Real or Fake Flag? #15 Spot the Real Bahrain – Can You Get 5/5? 🧐 #shorts | „Count the points. Which is the real Bahrain?“ | Exploit RoF 2,21/1k + Events | ≥ 2.000 n. 3 T |
| 15.12. (Di) | 12:00 FD #21 (LEGEND Kazakhstan-Paar, Unabh.-Tag 16.12.) · 16:00 Labor (Verdict E43/E44) · 21:00 MS #13 Kazakhstan (Adler fehlt) | – | morgen konkretisieren | – | Exploit + Event | – |
| Long | **kein neues Long heute anlegen.** V3 #1 läuft 7.12. 14:00; V3 #2 erst nach 3-T-Zahlen (10.12.), Kandidat „Flag Quiz: Which Color Is Wrong? – 50 Rounds in 9 Minutes“ (Konkurrenz #5 + WC-Serie) | – | – | – | Besitzer-Regel max. 3/Woche | ≥ 300 Views + ≥ 25 Std. n. 14 T |

## Ideen-Backlog (gerankt)
1. **Zoomed-In Flag Quiz** (Quibby 261×) – als Short-Renderer `reveal: zoom`; V3-Bonusrunde liefert den Look.
2. **V3-Long #2 Wrong Color 50** – stärkster neuer Look (WC #1 8.142), „in 9 Minutes“-Titel (Clear Think 41×).
3. **Upside Down 2×/Woche** – beste Abo-Quote (3,5/1k), wenn UD #4/#5 ≥ 1.500.
4. **Name the Country by Its Shape** – Umrisse aus truesize.json (Dopamine F1 315×).
5. **Odd One Out** (2×2, ThinkBop 24×) – neuer Look für YPP-Abwechslung.
6. **Which Flag Has the MOST Stars?** – Zählen mit Klick-Ton (SoundOfEverything 12×).
7. **Winter-Edition** ab 15.12. (bg snow, Nordländer, „Which country got colder?“-Sounds liegen bereit).
8. **First to Name the Flag Wins** (Countryball-Wettlauf).
9. **From Your Comments #1** – nur Länder aus Kommentaren (Monetarisierungsregel 2).
10. **Bhutan National Day 17.12.** als LEGEND-Runde (Drache = Publikumsliebling MS #3 8.796).

## Für den Produktions-Agenten (heute)
1. **13.12. + 14.12. anlegen** (6 Shorts, Tabelle oben). KEIN Long anlegen. 14.12. 12:00: UD #7 nur, wenn UD #5 bis dahin plausibel (sonst FD #21) – heute UD #7 anlegen, Austausch entscheidet der Plan 10.12.
2. **NEU – Lösungsseiten:** pro Folge nie streng abwechselnd (kein ababa/babab), max. 3× dieselbe Seite hintereinander, jede Seite ≥ 2×; Folgen am selben Tag mit unterschiedlichem Muster. Die 11 umgestellten Queue-Dateien (7.–12.12.) nicht zurückdrehen.
3. **E47 ab sofort überall:** letzte gesprochene Zeile „Got all five? Follow for number N+1! Go again!“ nur wenn N+1 in Queue/Plan steht (Zahl als Wort), sonst „Got all five? Go again!“; ≤ 80 Wörter (bei Fun-Fact-Ende „Got all five?“ weglassen).
4. Jedes Paar/Fake gegen queue/ und done/ prüfen (14 T keine Wiederholung, kein Land 2× am selben Tag); Fakes dürfen nie einer echten Flagge entsprechen. Keine Israel/Palästina-, Russland/Ukraine-, Taiwan-, Kosovo/Serbien-Flaggen.
5. Fun Facts (Malta Republic Day 13.12., Bahrain 16.12., Qatar 18.12., Kazakhstan 16.12.) per Quelle prüfen, keine erfundenen Zahlen; Abstand ≥ 3 h; FD nie 16:00; am Ende **immer** committen („Produktion: 2026-12-07“).
