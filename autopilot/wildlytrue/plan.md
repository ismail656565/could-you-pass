# Plan 2026-12-11

Data (fresh stats 11.12. 17:43 UTC; shorts ≥ 48 h, median ~800): What If Earth stopped 1,344, Pac-Man name 1,301, Mario mustache 1,262, list #1 butt-breathers 1,183, Nintendo cards 1,140, Space Invaders 816, Hubble 731, list #2 freeze-solid 600, pale blue dot 191. LIST #3 never-touch 133 at ~1.5 days, list #4 regrow 86 in < 1 day.
Verdict: gaming name/look secrets stay the engine (4/4 ≥ 1,100). Lists are fading (1,183 → 600 → ~133) → after regrow: lists 1 in 6, and only with a DANGER promise (E. FRANK's 43× is "hunt humans" – danger, not cute). Space mystery stays stopped.
Competitors (11.12. scan, thumbnails only): E. FRANK lists 43×/18.5×/14.5×/10.7× (full-bleed animal face to camera + ONE white word); Wildest Dose 10.2× "Why you shouldn't mistake THIS for a RAT" (look-alike danger, our stonefish experiment); Facts Retold 9.1× "Everyday products that secretly got worse". Adopted: look-alike danger (stonefish) stays the next experiment; future lists must promise danger/power.

## VISUAL RULES (owner 30.11.: "more motion")
- Every beat a NEW visual (hero/number/compare/emojis), never the same visual twice in a row; beats ≤ 3 s in the first 6 s.
- Hero subject huge and bright, one clear object; max one text element besides subtitles in the first 3 s.
- Monetisation rule (owner 01.12.): own selection + explanation every episode, sources in the description, no invented numbers, no brand mascots as images.

## Rules
- Mix (11.12.): ~50 % gaming look/name/made-this-way secrets, lists 1 in 6 (DANGER promise only), ~15 % FAMOUS THING HIDDEN DETAIL (experiment), ~10 % LOOK-ALIKE DANGER (experiment, own animals: "Why You Should Never Mistake This for a [Rock/Leaf/Stick]"), What-If 3D 1 per week.
- Beat 1 (< 2.5 s): surprising result / list promise, hookText ≤ 4 words, all caps. Beat 2 (2.5–6 s): first item or a number – never background/date.
- Lists: 5 items, 1 beat each (≤ 10 words), count DOWN 5→1, best item last, 25–30 s, full-bleed `photo` (animal eye toward camera) + ONE-WORD white label with black outline; item 5 starts at 2.5 s.
- Gaming: 25–35 s, 5–7 beats ≤ 14 words, WHY a famous game/console LOOKS / is NAMED / was MADE this way, a person or visible thing in the answer (no hardware-speed/abstract tech); real photos only; one "impact": true at the twist; last beat loops. theme "retro".
- FAMOUS THING HIDDEN DETAIL: a world-famous landmark/object everyone has seen + one detail almost nobody noticed, with the WHY; 25–35 s; beat 1 = the object full-bleed + hookText ≤ 4 words; the detail shown as a close-up photo (Commons/public domain) by beat 3; 2 sources (official site, e.g. NPS/Smithsonian + 1). Title "[Famous Thing] Is Hiding [Detail] [emoji] #shorts" or two-sentence contrast.
- Space mystery: STOPPED 10.12. (pale blue dot 178).
- What If 3D: owner pipeline (src/WhatIf3D.tsx + scripts/whatif_voice.py, queue field "video"), 30–40 s, 2 sources.
- Titles: Title case, never slugs; ≥ 2 sources per fact; no own title remake within 30 days.

## Queue
Queued: 2026-12-01-whatif-tunnel, 2026-12-02-gaming-konami-code, 2026-12-03-liberty-chains. Not yet written: gaming-sonic-blue, stonefish-rock, gaming-donkey-kong-name.

## Next 3 episodes
1. gaming-sonic-blue – gaming look secret (exploit): "Sonic Is Blue Because of One Company Logo 💙 #shorts" (writer adjusts the wording to what the sources say). WHY: Sega's own logo colour – verify with an interview of the designer (Naoto Ohshima) or Sega's official history + 1 outlet. Real photos only (no mascot art as the hero image if no free licence – use Sega hardware/logo-free photos and coloured hookText), 25–35 s, theme "retro", one "impact": true at the twist. (written: 2026-12-04-gaming-sonic-blue.json)
2. stonefish-rock – EXPERIMENT look-alike danger (Wildest Dose ExHcCDKOW1U pattern, own animal): "Why You Should Never Mistake This for a Rock 🪨 #shorts" – as planned 10.12. (full-bleed Commons photo, hookText "IT'S NOT A ROCK", most venomous fish known per 2 sources, shallow reefs, water shoes; first aid only as the sources state it; last beat loops to the "rock").
3. gaming-donkey-kong-name – gaming name secret: "Donkey Kong's Name Was Supposed to Mean 'Stubborn Ape' 🦍 #shorts" – verify Miyamoto's own explanation (interview) + 1 outlet; if the sources disagree, the writer picks another verified name/look secret (not Tetris/Pac-Man/Mario/Nintendo/Space Invaders/Game Boy/PlayStation/Konami/Sonic). Real photos only (arcade cabinet photo from Commons).
Then publish order: whatif-tunnel, konami, liberty-chains, sonic, stonefish, donkey-kong.

## Experiments
- What If 3D: PASSED → 1 per week (tunnel = #2, verdict ≥ 800).
- Lists: #1 1,183 / #2 600 / #3 ~133 / #4 ~86 → 1 in 6, DANGER promise only (own list, not E. FRANK's topics).
- Gaming: look/name secrets PROVEN (40–50 %); abstract tech STOPPED.
- Famous Thing Hidden Detail (liberty-chains) and Look-alike danger (stonefish): verdict 72 h after publish (≥ 800 → 1 in 5).
- 0-VIEW RULE: an upload with < 20 views after 24 h counts as "not distributed" and is excluded from verdicts.
- STOPPED: single-animal biography stories (crows, shrimp, shark), ancient history/disasters, gaming object-trivia, abstract hardware explanations, "not for resale", space mystery, cute-animal list promises.

## Do not
- No lowercase/slug titles, no real-person faces, no brand mascots or agency logos as images, no old-disaster stories, no background in beat 2, no copied E. FRANK lists ("hunt humans", "defy physics", "fastest", "strangest natural enemies", "bully apex predators", "criminal gangs", "bizarre secret", "without sleep"), no Wildest Dose "rat"/"fish" look-alikes, no Facts Retold objects (White House scars, Air Force One operating room), no fictional trends as fact.

## STRATEGIE 24.11. (Besitzer: „Videos gefallen mir nicht“) – GILT AB SOFORT
- **Kein Wikimedia-B-Roll mehr.** Grund: Laborvideos mit eingebranntem Messtext, Skalenbalken, unscharf, Motiv passt nicht (Sternhimmel bei „lava“).
- **Neuer Look `"look": "motion"`** (src/WildlyTrueMotion.tsx): animierte Grafik, feste Markenpalette, Hook-Text + Motiv ab Frame 0, Wort-Untertitel.
- Jeder Beat braucht statt `broll` ein **`visual`**:
  - `{"type":"hero","emoji":"🦐","label":"Pistol shrimp"}` – großes Motiv
  - `{"type":"number","value":4700,"suffix":"°C","emoji":"🔥","label":"Inside the bubble"}` – Zahl zählt hoch; Jahreszahlen mit `"raw": true`
  - `{"type":"compare","a":{"emoji":"🫧","label":"Shrimp bubble","value":4700},"b":{"emoji":"☀️","label":"Sun surface","value":5500},"unit":"°C"}`
  - `{"type":"emojis","items":["🦐","💨","🐟"],"label":"A jet of water"}` – 2–4 Emojis
  - `{"type":"flag","iso":"jp","label":"Puck Man, 1980"}` – Flagge aus public/flags
  - `{"type":"text","text":"Be nice to crows","emoji":"🐦"}`
- Labels max. ~22 Zeichen. Keine echten Personen, keine Marken-Maskottchen als Bild (nur generische Emojis).
- Produktion läuft wieder (Besitzer 29.11.: "Ich habe es nicht gestoppt" – PAUSE-Datei gelöscht). Nicht wieder pausieren ohne ausdrückliche Anweisung des Besitzers.

## LOOK-REGEL ab 03.12.2026 (Besitzer: „Videos sehen scheiße aus“, Manager entscheidet)
- Pro Short mindestens 3–4 Beats als **echtes Foto**: `"visual": {"type": "photo", "commons": "File:….jpg", "label": "…", "focusY": 0–100, "fallback": {altes Visual}}`. wildlytrue.py lädt das Bild aus Wikimedia Commons (nur CC0, Public Domain, CC BY oder CC BY-SA), ergänzt den Bildnachweis automatisch in der Beschreibung und nimmt bei einem Fehler das Fallback.
- Fotos füllen das ganze Bild, mit langsamem Zoom und einem Punch-in in der Mitte jedes Beats. Bei jedem Bildwechsel kommt ein Whoosh-Sound (`cutSfx: false` schaltet ihn ab).
- Thema: `story.theme` = "retro" für Gaming (Scanlines), "space" für Weltraum (Sternenfeld).
- Keine Fotos realer Personen, nur Objekte, Orte und Tiere. Keine Figuren-Zeichnungen (Mario, Pac-Man usw.), nur Fotos echter Automaten oder Konsolen.
- Emojis nur noch als Nebenrolle (höchstens 1–2 Beats). Keine Glow-Blobs (Hallmark-Anti-AI-Regel).
- Commons-Rate-Limit: Dateien vorher gezielt aussuchen und prüfen (Suche mit Pausen); keine Bild-URLs aus dem Gedächtnis.
