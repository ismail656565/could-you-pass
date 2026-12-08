# Plan – 2026-12-08 (Di)

Report 07.12. 20:49 → 08.12. 00:23: **344 Abos** (+40 seit 06.12. 19:06, ≈ 29 h) bei **≈ 16.150 neuen Views** = **≈ 2,5 Abos/1.000** (Verlauf 1,46 → 1,71 → 1,10 → 0,95 → **2,5**). Erstes Signal, dass E47 (gesprochenes „Follow for number N+1!“, live seit 7.12.) wirkt – plus Ausreißer UD #4 Germany 9.455 Views. Verdict E47 bleibt 11.12.
Kommentare: 9 offen → **0 neue Antworten nötig** (alle 9 = Spam/Kauderwelsch/leer/politisch/eigener Kanal, wie in den Vortagen übersprungen).
**Änderungen heute:** (1) **Technik-Fix:** Titel-/Vorschaubild-Wechsel des V3-Longs (retitle.json) lief nie, weil `retitle` nur per Hand-Start ausgeführt wurde → läuft jetzt automatisch in jedem Kommentar- und Hauptlauf. (2) Neue Format-Idee mit starkem Beleg: **„Guess the Country by Its Shape“** (vidIQ: Hecate-Serie „Turning shapes into countries“ 6,7k Abos → 1,1 Mio / 770k / 589k Views, 0:25). Startet erst nach dem Detective-Verdict (ein Testformat zur Zeit). (3) Events 16.–18.12. (Kasachstan, Bangladesch, Bahrain, Bhutan, Katar, Niger) in die Titel.

## TECHNIK-PROBLEM
- **Behoben (Code):** `autopilot/retitle.json` (V3-Long -3u73GL9nC4 → „Guess the Flag Quiz: Spot the Missing Symbol – 50 Rounds 🔍“ + Vorschaubild D) wurde nie ausgeführt (kein „Titel geändert“ im Log, Report zeigt alten Titel; Long 16 Views n. 11 h). `retitle_pending()` jetzt Funktion, läuft in `comments` und `all` (nach thumb_rotate, max. 3 Versuche pro Auftrag, erledigte bekommen `done`). Nächster stündlicher Lauf setzt Titel + Bild.
- Log 07./08.12. sonst sauber: 3 Shorts für 08.12. gerendert, QA ok, privat hochgeladen + geplant (12/16/21). Thumbnail-Test-CTR über API = HTTP 400 (bekannt, Fallback Aufrufe/Tag greift) – kein Fix nötig.

## Zuschauer
- Offen 9, beantwortet 0: @WildlyTrue65 ×2 (eigener Studio-Kanal), @NemanjaPolic „Kosovo=Serbia“ (politisch), leer, „/“, „cat“, „uhijh“, Kauderwelsch ×2 → bewusst übersprungen.
- Fehler-Hinweise: keine neuen (Map #8 vom 25.11. längst beantwortet).
- Wünsche: @QXreblla „I got 4 but I wanted 5“ (FD #15) ist schon beantwortet; offen bleiben Mongolia (RoF #14 12.12. ✓), Malaysia (FD #19 12.12. ✓), Vatican City (Vorschlag aus Antwort 7.12. → RoF #17, Backlog #4).

## Diagnose (Videos ≥ 3 T; Flaggen-Short-Median 16/21-Uhr ≈ 2.300, 12-Uhr ≈ 6.400)
| Video | Views | Ursache | Fix |
|---|---|---|---|
| V3-Long Missing Symbol 50 (7.12., erst 11 h) | 16 | Titel ohne Suchbegriff vorn + Vorschaubild A; geplanter Wechsel auf „Guess the Flag Quiz …“ + Bild D lief nie (Bug) | Bug behoben; Verdict n. 14 T (≥ 300 Views/≥ 25 Std.) |
| „Can You Pass the Flag Test?“ Long (5.12.) | 175 | Hochformat-Render über FlagDuel (bekannt) | erledigt, nie wieder |
| MS #8 Croatia (5.12., 16:00) | 2.188 | knapp unter 12-Uhr-Niveau; Slot-Effekt (16:00 ≈ ⅓ von 12:00), Titel-Land wenig emotional | stärkstes Format/Event-Land immer 12:00 (Regel 7.12.) |
| RoF #9 New Zealand (3.12.) | 1.421 | NZ/AUS = Standardwissen | Titel-Land mit überraschendem Fake (Regel) |
- **Abos/1.000 je Serie (Analytics, bisher):** UD 3,50 · MS 3,13 · WC 2,58 · RoF 2,21 · FD 1,41 · gesamt letzte 29 h ≈ 2,5. Kein Format < 0,5 → nichts streichen. Ziel ≥ 2,0 bis 15.12.: aktuell **erreicht** (bestätigen am 11.12.).
- Ziel 100 Abos bis 31.12. längst erreicht (344); Besitzer-Ziel 1.000 → bei ≈ 35/T ≈ 19 Tage.

## Konkurrenz-Gewinner heute (competitors.md 08.12. + vidIQ)
| # | Video (Kanal, Abos) | Views / × | Länge | Muster | → unser Slot |
|---|---|---|---|---|---|
| 1 | „Turning shapes into countries 🎶 Mexico, Egypt, Spain, Japan“ (Hecate, 6,7k) | 1,1 Mio / 23× (Serie: 770k, 589k, 326k) | 0:25 | Umriss → Land, 4 Länder im Titel, Musik, gleiche Optik jede Folge | **E49 Shape Quiz** (Backlog #1, nach Detective) |
| 2 | „Language reading challenge“ / „Name the script“ (Chauncey Asks, 22k) | 2,8 Mio / 28× · 2,0 Mio / 20× | 3:00 | Schrift erkennen, Gast/Mitspieler | GtL #1 floppte (1.209) → nur als Long-Bonusrunde, kein Short |
| 3 | „guess the correct missing latter“ (Math Quiz, 8k) | 399k / 92× | 0:55 | fehlendes Element | MS #13 (15.12. 21:00) |
| 4 | „Can You Name The TV Show By a Car? / Guess All 35“ (Quibby, 302) | 91k / 268× | 8:00 | Ausschnitt statt Ganzes + „Guess All 35“ | V3-Long #2 mit Zoom-Bonusrunde |
| 5 | „Name the Gold State: 50 U.S. Map Questions, Easy to Hard“ (Trivia Square, 4,7k) | 151k / 15× | 18:17 | „50 … Easy to Hard“-Suchtitel | V3-Long #2 Titel „Guess the Flag Quiz – 50 Rounds, Easy to Impossible“ |

## 3-Tage-Plan (Queue steht bis 14.12. + Detective #1 15.12.; heute anlegen: 15.12. 12:00/21:00 + 16.12. komplett)
Feste Regeln aller Flaggen-Shorts unverändert: flagduel-Renderer, Musik `sfx/music-tension.wav` 0.10, CC0-Sounds, think 2.6/2.3/2.0/1.9/1.8, ≤ 32 s / ≤ 80 Wörter, Kurz-Erklärung pro Runde, Ende **„Got all five? Follow for number N+1! Go again!“** (nur wenn N+1 geplant), outroText „GOT 5/5? HIT LIKE“, outroSub nur wahr, Pin „Follow for #N+1 … 🔔 Comment your score /5 AND your country 👇“, cardColors = Renderer-Standard, Lösungsseiten nie streng abwechselnd (max. 3× gleiche Seite, jede ≥ 2×), Fake ≠ echte Flagge (Kontaktbogen prüfen), Länder nicht wiederholen < 7 T, kein Land 2× am selben Tag.

| Datum / Slot | Format | Runden | Titel | Hook | Warum | Erfolg |
|---|---|---|---|---|---|---|
| **15.12. (Di) 12:00** | Flag Duel #21 (Pflicht, #20 verspricht #21) | EASY Ireland/Côte d'Ivoire · MEDIUM Indonesia/Monaco · HARD Senegal/Mali · HARD Luxembourg/Netherlands nur wenn ≥ 7 T frei, sonst Slovenia/Slovakia · LEGEND **Bangladesh/Palau** (Victory Day 16.12.) | Flag Quiz #21: Which One Is Bangladesh? Can You Get 5/5? 🌍 #shorts | „Who is Ireland? Left, or right?“ | Exploit FD-Reichweite + Event | ≥ 2.500 n. 3 T |
| 15.12. 16:00 | **Flag Detective #1** (E48, liegt in Queue) | – | wie angelegt | – | Besitzer-Test 07.12. | ≥ 2.300 n. 72 h UND stayed ≥ 60 % |
| 15.12. 21:00 | Missing Symbol #13 (MS #12 verspricht #13) | Titel-Land **Kazakhstan** (Sonne/Adler fehlt; Independence Day 16.12.) + 4 neue Detail-Fakes (nicht aus MS #1–#12/Long) | Missing Symbol Flag Quiz #13: Spot the Real Kazakhstan 🔍 #shorts | „Something is missing. Which is the real Kazakhstan?“ | MS 3,13 Abos/1k + Konkurrenz #3 | ≥ 2.300 n. 3 T |
| **16.12. (Mi) 12:00** | Upside Down #8 | Titel-Land **Bhutan** (Drache kopfüber, National Day 17.12.; bt-flip existiert) + 4 Flips/Mirrors mit sichtbarem Fehler (nicht aus UD #1–#7) | Upside Down Flag Quiz #8: Spot the Real Bhutan 🙃 #shorts | „One flag is upside down. Which is the real Bhutan?“ | beste Abo-Quote (UD 3,50), UD #4 9.455 | ≥ 3.000 n. 3 T |
| 16.12. 14:00 | **V3-Long #2** → nur `queue/backlog/` + Besitzer-Freigabe | 50 Runden klassisch „Guess the Flag“, 5 Level Easy→Impossible, Japan/Brazil/Kazakhstan früh, **Bhutan im letzten Level**, Zoom-Bonusrunde | Guess the Flag Quiz – 50 Rounds, Easy to Impossible 🌍 | Q1 sofort (Kaltstart), Latte „Can you get 40/50?“ | Suchbegriff 89k/Monat, Konkurrenz #4/#5, ChatGPT-Bild des Besitzers ehrlich machen | ≥ 300 Views + ≥ 25 Std. n. 14 T |
| 16.12. 16:00 | Wrong Color #6 | Titel-Land **Qatar** (Maroon → Lila/Blau, NICHT Rot = Bahrain-ähnlich; National Day 18.12.) + 4 neue | Flag Quiz: Which Color Is Wrong? #6 Spot the Real Qatar 🎨 #shorts | „One color is wrong. Which is the real Qatar?“ | WC 2,58/1k, WC #1 8.143 | ≥ 2.300 n. 3 T |
| 16.12. 21:00 | Real or Fake #16 | Titel-Land **Bangladesh**: Fake mit mittig gesetzter Scheibe (echt: zur Stange versetzt) – Victory Day 16.12.; 4 weitere (nicht Bahrain/Qatar) | Real or Fake Flag? #16 Spot the Real Bangladesh – Can You Get 5/5? 🧐 #shorts | „Look at the circle. Which is the real Bangladesh?“ | RoF 2,21/1k + Event | ≥ 2.300 n. 3 T |
| 17.12. (Do) 12:00 | Flag Duel #22 | LEGEND Niger/India (Republic Day 18.12.) – morgen konkretisieren | Flag Quiz #22: Which One Is Niger? … | – | Exploit | ≥ 2.500 |
| 17.12. 16:00 | Flag Detective #2 (Besitzer-Regel: jeden 2. Tag) | Länder ≠ #1 | – | – | E48 | wie #1 |
| 17.12. 21:00 | Missing Symbol #14 | Titel-Land Niger (Scheibe fehlt) – kollidiert mit FD #22 → **dann FD #22 Titel-Land Chad/Romania und Niger nur MS** | – | – | MS-Serie | ≥ 2.300 |

## Ideen-Backlog (gerankt)
1. **Guess the Country by Its Shape** (E49) – Hecate 1,1 Mio / 23×, 4 Umrisse aus `src/data/truesize.json`, 0:25, Musik; braucht Renderer-Modus „shape“ (truesize-Komponente zeigt Umrisse schon) – Start nach Detective-Verdict (≈ 19.12.).
2. **V3-Long #2 Guess the Flag 50** (16.12., Freigabe nötig).
3. **Upside Down 2×/Woche** (UD 3,50/1k, UD #4 9.455).
4. **Vatican City / Microstates Real or Fake** – Zuschauer-Idee (7.12.).
5. **Flashlight #3** – falls #2 (13.12.) ≥ 2.000.
6. **Zoomed-In Flag Quiz** (Quibby 268×).
7. **Odd One Out** 2×2 (ThinkBop 24×).
8. **Which Flag Has the MOST Stars?** (Zählformat).
9. **Winter-Edition** ab 20.12. (Nordländer, Schnee-Hintergrund) – kein Weihnachts-/Halloween-Kitsch im Titel.
10. **From Your Comments #1** – nur Länder aus Kommentaren („You asked for it“).

## Für den Produktions-Agenten (heute)
- Anlegen: **15.12. 12:00 FD #21**, **15.12. 21:00 MS #13**, **16.12. 12:00 UD #8**, **16:00 WC #6**, **21:00 RoF #16** (Detective #1 15.12. 16:00 liegt schon). V3-Long #2 nur vorbereiten, **in `queue/backlog/`**, Upload erst nach Besitzer-Freigabe.
- Event-Fakten vor Verwendung prüfen (Kasachstan Unabhängigkeitstag 16.12., Bangladesch Victory Day 16.12., Bhutan National Day 17.12., Katar National Day 18.12., Niger Republic Day 18.12.). Bangladesch-Scheibe: echt leicht zur Stange versetzt – Fake = exakt mittig, im Erklärsatz genau so sagen.
- Katar-Fake nicht rot färben (Bahrain-Optik = echte Flagge-Nähe).
- E47-Satz („Follow for number N+1!“) in allen neuen Folgen, deren N+1 tatsächlich geplant ist (FD #22, MS #14 geplant 17.12.; UD #9/WC #7/RoF #17 „soon“ nur wenn im Backlog).
- Keine neuen Formate außer Detective; Flag Zoom/Blitz/Shape erst nach Verdict.
