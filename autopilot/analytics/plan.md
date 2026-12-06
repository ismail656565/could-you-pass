# Plan – 2026-12-06 (So)

Report 05.12. 19:10: **292 Abos** (+21 seit 04.12. 19:39, ≈ 23,5 h) bei **≈ 19.000 neuen Views** = **1,10 Abos/1.000** (Vortag 1,71 → Rückfall, Ziel 2,0 ✗). Reichweite gut: **Upside Down #3 China 7.160** (n. ≈ 2 T), Wrong Color #1 7.932, MS #7 8.241, FD #12 4.382, FD #13 2.861 (n. < 1 T). Flag-Test-Long 5.12. = 1 View (Hochformat-Fehler, Longs jetzt pausiert).
Kommentare: 141 (21 T), 13 [OFFEN] → **4 beantwortet**, 9 übersprungen (Spam/Kauderwelsch/eigener Kanal/Politik).
**Änderungen heute:** (1) **Upside Down rehabilitiert** – UD #3 China 7.160 = Top-3 der Woche → UD #6 Philippines bleibt, UD-Serie bleibt (kein „letzte Chance“ mehr). (2) **Abo-Quote-Problem**: Views ok, Abos nicht → jedes Short ab 11.12. mit gesprochenem Schluss-Satz „Follow for number N+1!“ (≤ 4 Wörter, vor „Go again!“) – E47. (3) Keine Longs (Besitzer-Pause bis Long V3), 12.12. Long-Slot entfällt.

## TECHNIK
- Log 05./06.12. ohne Fehler: Uploads FD #13, Flag-Test-Long, MS #8, RoF #10 ok; Pin-Kommentare gepostet; Kommentar-Abruf läuft.
- Bekannt: Flag-Test-Long (flagduel-Typ) im Hochformat 1080×1920 hochgeladen → 1 View. Ursache dokumentiert (STRATEGIE 06.12.), Longs pausiert, Fallback-Long abgeschaltet. Kein weiterer Fix nötig.
- Report-Spalte `views`/`subscribersGained` für Videos < 2 T leer (Analytics-Verzug) – normal.

## Zuschauer
- Beantwortet (4): @rozhafilarozali (Malaysia → Malaysia kommt in ein Flag Duel), @gaurdsolar (China-Wunsch erfüllt, UD #3), @MeenakshiBalaji + @PhindileMokoena (Flashlight #1 letzte Flagge = **Saint Lucia, korrekt**).
- Übersprungen: @NemanjaPolic „Kosovo=Serbia“ (politisch), @WildlyTrue65 ×2 (eigener Kanal), „/“, „cat“, „uhijh“, Kauderwelsch ×2, 2. Saint-Lucia-Duplikat.
- Fehler-Hinweise: keine neuen (Map #8 bereits beantwortet).
- Wünsche im Plan: **Malaysia** → FD #19 LEGEND Malaysia/USA-Paar? NEIN (zu einfach) → FD #19 HARD **Malaysia/Liberia** (12.12.), Pin „You asked for Malaysia 🇲🇾“; Philippines → UD #6 11.12.; Mongolia → RoF #14 Asia Edition 13.12.

## Diagnose (Videos ≥ 3 T; Flaggen-Short-Median ≈ 2.200 Views)
| Video | Views | Ursache | Fix |
|---|---|---|---|
| RoF #8 India (2.12.) | 2.081 · 2 Abos | Titel-Land India bekannt, aber RoF-Look = 3. Duell-Look am Tag | RoF bleibt 21:00, neue bg/Look-Wechsel genügt |
| RoF #9 New Zealand (3.12.) | 1.360 | NZ/Australien-Verwechslung = Standardwissen, kein Überraschungsmoment | Titel-Land mit „Aha“-Fake (Albania-Adler, Canada-Blatt) |
| FD #10 El Salvador | 129 | 16:00-Slot nach 12:00-Duell | erledigt (FD nie 16:00) |
| GtL #1 Lao | 1.193 · 0,9/1k | Thema außerhalb Flaggen | E31 ✗, beendet |
| Flag-Test-Long 5.12. | 1 | Hochformat-Render (Bug), keine Impressionen | Longs pausiert bis V3 |
- **KPI Abos/1.000 (≥ 3 T):** Missing Symbol ≈ 2,9 · Upside Down ≈ 3,5 · Real or Fake ≈ 2,0 · Flag Duel ≈ 1,4 · GtL 0,9 · gesamt letzte 23,5 h **1,10** ✗.
- Ursache Abo-Einbruch (Hypothese): Spätzünder der Woche (WC #1, UD #3, MS #7) bringen Views über Feed-Wiederholungen, aber das Loop-Ende („Go again!“) hat keinen Follow-Grund mehr; outroSub „FOLLOW“ nur als Text. Fix E47 (gesprochenes „Follow for #N+1!“) ab 11.12., Verdict 15.12. (Ziel ≥ 2,0/1k).

## Konkurrenz-Gewinner heute (competitors.md, 30 T)
| # | Video (Kanal, Abos) | Views / × | Länge | Muster | → unser Slot |
|---|---|---|---|---|---|
| 1 | „Can You Name The TV Show By a Car?“ (Quibby, 297) | 87k / 263× | 8:00 | Ausschnitt statt Ganzes, Latte „All 35“ | Backlog #1 Zoomed-In (Renderer fehlt) |
| 2 | „guess the correct missing latter“ (Math Quiz, 7,7k) | 368k / 87× | 0:55 | fehlendes Element finden | MS #11 USA (11.12. 21:00) |
| 3 | „correct missing latter“ (Math Quiz) | 132k / 31× | 1:21 | Serie desselben Musters | MS bleibt 2×/Woche |
| 4 | „Name These F1 Tracks from Google Earth!“ (Dopamine Quiz, 457) | 226k / 317× | 15:06 | Umriss erkennen | Backlog #2 „Country by Its Shape“ (Umrisse truesize.json) |
| 5 | „Smarty pants #quiz“ (Your.bummy.quizzes, 4,9k) | 1,23 Mio / 29× | 1:05 | Schulfrage, Zuschauer tippt mit | nicht kopierbar (Personen) – nur Muster „mitraten“ |

## 3-Tage-Plan
Queue 6.–10.12. steht (15 Shorts). Produktions-Agent legt heute **11.12. + 12.12.** an; 13.12. morgen. Feste Regeln aller Flaggen-Shorts wie Plan 04./05.12.: flagduel-Renderer, Musik `sfx/music-tension.wav` 0.10, CC0-Sounds, think 2.6/2.3/2.0/1.9/1.8, ≤ 32 s / ≤ 80 Wörter, Kurz-Erklärung pro Runde, Ende **„Follow for number N+1! Go again!“** (E47, nur wenn N+1 wirklich geplant), outroText „GOT 5/5? HIT LIKE“, outroSub „FOLLOW – #N+1 TOMORROW/SOON“ (nur wahr), Pin „Follow for #N+1 … 🔔 Comment your score /5 AND your country 👇“. cardColors = Renderer-Standard. Kein Long.

| Datum / Slot | Format | Thema / Runden | Titel | Hook | Warum | Erfolg |
|---|---|---|---|---|---|---|
| **11.12. (Fr) 12:00** | Flag Duel #18 (5 R.) – **Pflicht** (FD #17 verspricht #18) | EASY **Romania/Chad**? nein (lief 7.12.) → EASY **Poland/Indonesia** (gegen done prüfen) · MEDIUM **Senegal/Mali** · HARD **Slovenia/Slovakia** (wenn ≥ 14 T) · HARD **Iceland/Norway** · LEGEND **Burkina Faso/Ethiopia** (Fun Fact 11.12. Proklamationstag) | Flag Quiz #18: Which One Is Burkina Faso? Can You Get 5/5? 🌍 #shorts | „Who is Poland? Left, or right?“ | Exploit + Event | ≥ 2.000 n. 3 T, ≥ 1,0 Abos/1k |
| **11.12. 16:00** | **Upside Down #6 – From Your Comments** (5 R.) | EASY **Philippines** (rot oben = offizielle Anzeige im Kriegszustand, sachlich) · MEDIUM **Saudi Arabia** · HARD **Nepal** · HARD **Portugal** · LEGEND **Mozambique** – gegen UD #1–#5 prüfen | Upside Down Flag Quiz #6: Spot the Real Philippines 🙃 #shorts | „Upside down, this flag means WAR. Which is the real Philippines?“ | Zuschauerwunsch + UD #3 7.160 | ≥ 2.500 n. 3 T |
| **11.12. 21:00** | Missing Symbol #11 (5 R.) | EASY **USA** (49 statt 50 Sterne) · MEDIUM **Ecuador** (Kondor fehlt) · HARD **Kazakhstan** (Adler fehlt) · HARD **Montenegro** (Wappen fehlt) · LEGEND **Kiribati** (Fregattvogel fehlt) – Fakes dürfen keiner echten Flagge entsprechen | Missing Symbol Flag Quiz #11: Spot the Real USA – Can You Get 5/5? 🔍 #shorts | „Which is the real USA? Left, or right?“ | Exploit + Konkurrenz #2/#3 | ≥ 2.500 n. 3 T |
| **12.12. (Sa) 12:00** | Flag Duel #19 (5 R.) | EASY **Japan/Bangladesh** · MEDIUM **Australia/New Zealand**? (lief 7.12. → ersetzen durch **Netherlands/Luxembourg**, falls ≥ 14 T, sonst **Ireland/Côte d'Ivoire**) · HARD **Malaysia/Liberia** (Zuschauerwunsch) · HARD **Monaco/Poland** · LEGEND **Kenya**-Paar NICHT (10.12.) → **Bahrain/Qatar** (Fun Fact Bahrain-Nationaltag 16.12.) | Flag Quiz #19: Which One Is Malaysia? Can You Get 5/5? 🌍 #shorts | „Who is Japan? Left, or right?“ | Exploit + Wunsch @rozhafilarozali | ≥ 2.000 n. 3 T |
| **12.12. 16:00** | **Wrong Color #4** (5 R., bg night) | EASY **Germany** (Gold→Weiß) · MEDIUM **India** (Safran→Rot) · HARD **Ghana** (Stern Schwarz→Weiß) · HARD **Kenya**? nein (10.12.) → **Jamaica** (Gold→Weiß) · LEGEND **Seychelles** (Strahl Blau→Grün) – jeden Fake gegen echte Flaggen prüfen (Germany-Weiß ≠ echte Flagge ✓) | Flag Quiz: Which Color Is Wrong? #4 Spot the Real Germany 🎨 #shorts | „One color is wrong. Which is the real Germany?“ | Exploit WC #1 7.932 | ≥ 2.500 n. 3 T |
| **12.12. 21:00** | Real or Fake #14 – **Asia Edition** (5 R.) | EASY **Japan**? (WC #3 10.12. Japan) → EASY **South Korea** (Trigramme vertauscht) · MEDIUM **Mongolia** (Soyombo fehlt Detail) – Zuschauerwunsch · HARD **Sri Lanka** (Löwe gespiegelt) · HARD **Bhutan** (Drache in falscher Richtung) · LEGEND **Nepal** (Mond/Sonne vertauscht) | Real or Fake Flag? #14 Asia Edition – You Asked for It 🧐 #shorts | „Asia edition – you asked for it! Which is the real South Korea?“ | Zuschauerwunsch (Mongolia), vorgezogen von 13.12. | ≥ 2.000 n. 3 T |
| 13.12. (So) | 12:00 FD #20 · 16:00 Labor (Flashlight #2 wenn E35 ✓ am 7.12., sonst Black & White #2 wenn E43 ✓, sonst Flag Ladder #2) · 21:00 Missing Symbol #12 | – | morgen konkretisieren | – | Exploit/Labor | – |

## Ideen-Backlog (gerankt)
1. **Zoomed-In Flag Quiz** – Quibby 263×; Renderer `story.reveal = "zoom"` fehlt → bauen, sobald 11./12.12. stehen.
2. **Name the Country by Its Shape** – Dopamine F1-Umrisse 317× / Chauncey-Silhouetten; Umrisse aus truesize.json.
3. **Upside Down 2×/Woche** wenn UD #4/#5 (6./7.12.) ≥ 2.500.
4. **Wrong Color 2×/Woche** (WC #1 7.932).
5. **Flag Ladder #2** wenn E44 (9.12.) ≥ 1.500.
6. **Odd One Out** (2×2, ThinkBop 24×).
7. **First to Name the Flag Wins** (Countryball-Wettlauf).
8. **Which Flag Has the MOST Stars?** (Zählen mit Klick-Ton).
9. **Winter-Edition** ab 15.12. (bg snow, Nordländer).
10. **Qatar 18.12. / Bahrain + Kazakhstan 16.12.** als LEGEND-Runden.

## Für den Produktions-Agenten (heute)
1. **11.12. + 12.12. anlegen** (6 Shorts, Tabelle oben). KEIN Long (Pause bis V3), Long-Fallback bleibt aus.
2. **E47:** letzte gesprochene Zeile jedes neuen Shorts „Follow for number N+1! Go again!“ – nur wenn N+1 in Queue/Plan steht, sonst nur „Go again!“. Wortlimit ≤ 80 einhalten.
3. Jedes Paar/Fake gegen queue/ und done/ prüfen (14 T keine Wiederholung, kein Land 2× am selben Tag); Ersatz nach eigenem Ermessen, im Log notieren. Fakes dürfen nie einer echten Flagge entsprechen. Keine Israel/Palästina-, Russland/Ukraine-, Taiwan-, Kosovo/Serbien-Flaggen.
4. RoF #14 Pin-Kommentar: „You asked for Asia – here it is! 🌏 Follow for #15 soon 🔔“. FD #19 Pin: „You asked for Malaysia 🇲🇾 …“.
5. Fun Facts per Quelle prüfen, keine erfundenen Zahlen; Abstand ≥ 3 h; FD nie 16:00; am Ende **immer** committen („Produktion: 2026-12-06“).

Quellen: [officeholidays – Bahrain National Day](https://www.officeholidays.com/countries/bahrain/national_day.php), [officeholidays – Qatar National Day](https://www.officeholidays.com/holidays/qatar-national-day), [officeholidays – Burkina Faso Proclamation of the Republic](https://www.officeholidays.com/holidays/burkina-faso/proclamation-of-the-republic)
