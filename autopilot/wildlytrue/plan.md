# Plan 2026-12-09

Data (shorts ≥ 48 h, median ~700): What If Earth stopped 1,344, Pac-Man name 1,298, Mario mustache 1,234, list #1 butt-breathers 1,178, Nintendo cards 1,136, Hubble 730, SPACE INVADERS 659 (2 days, < median), list #2 freeze-solid 600; pale blue dot 80 in < 1 day.
Verdict: gaming origin = "why it LOOKS / is NAMED this way" 4/4 ≥ 1,100; the abstract hardware angle (Space Invaders) is the first gaming miss → abstract tech explanations STOPPED. Lists stay ~20 % until #3 never-touch publishes. What-If tunnel queued.
Competitors (09.12. scan, thumbnails only): E. FRANK fSIlQncWQ2k 36.7× / MM11D58da28 15.9× / Dn1xJkWVsMo 12.0× – "5 Animals That…" lists, thumb = full-bleed animal face to camera + ONE white outlined word ("HUMAN"); The Wildest Dose ExHcCDKOW1U 10.9× look-alike danger; NEW: Facts Retold beMCrrdVtIE 5.4× "Why the White House Still Has Scars", M5poldQuT3k 4.7× "Air Force One Has an Operating Room" = a WORLD-FAMOUS OBJECT + its hidden detail. Same promise as our gaming hits (famous thing + hidden "why") → adopted as experiment "Famous Thing, Hidden Detail" (own objects, not theirs).

## VISUAL RULES (owner 30.11.: "more motion")
- Every beat a NEW visual (hero/number/compare/emojis), never the same visual twice in a row; beats ≤ 3 s in the first 6 s.
- Hero subject huge and bright, one clear object; max one text element besides subtitles in the first 3 s.
- Monetisation rule (owner 01.12.): own selection + explanation every episode, sources in the description, no invented numbers, no brand mascots as images.

## Rules
- Mix: ~40 % gaming look/name/made-this-way secrets, ~20 % "5 Animals That…" lists, ~15 % FAMOUS THING HIDDEN DETAIL (experiment), ~10 % space mystery, What-If 3D 1 per week.
- Beat 1 (< 2.5 s): surprising result / list promise, hookText ≤ 4 words, all caps. Beat 2 (2.5–6 s): first item or a number – never background/date.
- Lists: 5 items, 1 beat each (≤ 10 words), count DOWN 5→1, best item last, 25–30 s, full-bleed `photo` (animal eye toward camera) + ONE-WORD white label with black outline; item 5 starts at 2.5 s.
- Gaming: 25–35 s, 5–7 beats ≤ 14 words, WHY a famous game/console LOOKS / is NAMED / was MADE this way, a person or visible thing in the answer (no hardware-speed/abstract tech); real photos only; one "impact": true at the twist; last beat loops. theme "retro".
- FAMOUS THING HIDDEN DETAIL: a world-famous landmark/object everyone has seen + one detail almost nobody noticed, with the WHY; 25–35 s; beat 1 = the object full-bleed + hookText ≤ 4 words; the detail shown as a close-up photo (Commons/public domain) by beat 3; 2 sources (official site, e.g. NPS/Smithsonian + 1). Title "[Famous Thing] Is Hiding [Detail] [emoji] #shorts" or two-sentence contrast.
- Space mystery: 25–35 s, beat 1 = the tiny/empty thing, beat 2 = the number. theme "space".
- What If 3D: owner pipeline (src/WhatIf3D.tsx + scripts/whatif_voice.py, queue field "video"), 30–40 s, 2 sources.
- Titles: Title case, never slugs; ≥ 2 sources per fact; no own title remake within 30 days.

## Queue
Queued: 2026-11-29-5-animals-never-touch (list #3), 2026-11-30-5-animals-regrow (list #4), 2026-12-01-whatif-tunnel. Not yet written: Konami code, gaming origin #3, Statue of Liberty.

## Next 3 episodes
1. gaming-konami-code – GAMING exploit: "The Konami Code Was Made for a Bad Player 🎮 #shorts". Kazuhisa Hashimoto added ↑↑↓↓←→←→BA while porting Gradius (1985/86) because he found it too hard to test; it stayed in the game – 2 sources (e.g. Konami statement 2020 reported by BBC/Polygon). Generic gamepad photo (no logo close-up), code as big arrows, "impact": true on "it stayed in the game". (written: 2026-12-02-gaming-konami-code.json)
2. liberty-chains – EXPERIMENT Famous Thing Hidden Detail (Facts Retold pattern, own object): "The Statue of Liberty Is Hiding Broken Chains 🗽 #shorts". Beat 1 statue full-bleed, hookText "LOOK AT HER FEET"; then the broken shackle and chain at her feet (seen best from above), she steps forward = freedom / end of slavery per NPS; verify with NPS + 1 source, Commons photo of the feet/chains. Last beat loops to the statue.
3. gaming-origin #3 – writer picks ONE verified "why it LOOKS/is NAMED this way" secret (interview/official source + 1 outlet), real photo, contrast title – not Tetris/Pac-Man/Mario/Nintendo/Space Invaders/Game Boy/PlayStation/Konami.
Then publish order: never-touch list #3, whatif-tunnel, regrow list #4.

## Experiments
- What If 3D: PASSED → 1 per week (tunnel = #2, verdict ≥ 700).
- Lists: #1 1,178 / #2 600 → verdict after #3 (≥ 700 keep 20 %, else 1 in 6).
- Gaming: abstract tech STOPPED (Space Invaders 659); look/name secrets PROVEN.
- Famous Thing Hidden Detail (liberty-chains): verdict 72 h after publish (≥ 700 → 1 in 5).
- Space mystery: verdict after pale-blue-dot (72 h).
- STOPPED: single-animal stories, ancient history/disasters, gaming object-trivia, abstract hardware explanations, "not for resale".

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
