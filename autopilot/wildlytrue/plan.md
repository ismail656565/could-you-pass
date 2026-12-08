# Plan 2026-12-08

Data (median of shorts ≥ 48 h ~730): WHAT IF Earth stopped spinning 1,344, Pac-Man name 1,295, MARIO mustache 1,225, list #1 butt-breathers 1,178 (48.7 % viewed), NINTENDO playing cards 1,134, Hubble 730; list #2 freeze-solid 593 after 2 days (< median); SPACE INVADERS speed 467 in ~1 day (Pac-Man had 1,170 on day 1). Pale blue dot published today.
Verdict: gaming origin secrets 4/5 ≥ 1,100 – Space Invaders is the first slow start (a hardware/speed explanation is more abstract than a name/look secret) → gaming stays ~45 % but ONLY "why it LOOKS / is NAMED / was MADE this way" with a person or a visible thing. Lists: #2 below median → lists drop to ~20 % until #3 (never-touch) shows ≥ 730. What-If is due (last 03.12.).
Competitors (08.12. scan, thumbnails): E. FRANK fSIlQncWQ2k 33.5× (3.9M), MM11D58da28 14.6×, Dn1xJkWVsMo 10.9× – "5 Animals That…" lists; thumb = full-bleed bird/animal face close-up, eyes to camera, ONE white word with black outline ("HUMAN"). The Wildest Dose ExHcCDKOW1U 10.8× look-alike danger. Facts Retold beMCrrdVtIE 3.7× (object with hidden history). No new pattern; list look already adopted.

## VISUAL RULES (owner 30.11.: "more motion")
- Every beat a NEW visual (hero/number/compare/emojis), never the same visual twice in a row; beats ≤ 3 s in the first 6 s.
- Hero subject huge and bright, one clear object; max one text element besides subtitles in the first 3 s.
- Monetisation rule (owner 01.12.): own selection + explanation every episode, sources in the description, no invented numbers, no brand mascots as images.

## Rules
- Mix: ~45 % gaming design/origin/name secrets, ~20 % "5 Animals That…" lists, ~15 % space mystery, What-If 3D 1 per week.
- Beat 1 (< 2.5 s): surprising result / list promise, hookText ≤ 4 words, all caps. Beat 2 (2.5–6 s): first item or a number – never background/date.
- Lists: 5 items, 1 beat each (≤ 10 words), count DOWN 5→1, best item last, 25–30 s total (list #1 lost viewers at 35 s+), each a full-bleed `photo` (animal eye toward camera) with a ONE-WORD label in white with black outline; no intro beat – item 5 starts at 2.5 s.
- Gaming: 25–35 s, 5–7 beats ≤ 14 words, WHY a famous game/console looks/works/is named the way it is; real cabinet/console photos only; one "impact": true at the twist, last beat loops. theme "retro".
- Space mystery: 25–35 s, beat 1 = the tiny/empty thing, beat 2 = the number, last beat loops. theme "space".
- What If 3D: owner pipeline (src/WhatIf3D.tsx + scripts/whatif_voice.py, queue field "video"), 30–40 s, hypothetical + real physics numbers (2 sources). Title "What If [X] for [N] Seconds? [emoji] #shorts" or "What If You [Did X]? [emoji] #shorts".
- Titles: Title case, never slugs; ≥ 2 sources per fact. Two-sentence contrast titles for facts ("Nintendo Was Founded in 1889. It Sold Playing Cards.").

## Queue
pale-blue-dot uploaded 08.12.; 5-animals-never-touch (list #3) and 5-animals-regrow (list #4) written. "not-for-resale" DROPPED (no reliable sources).

## Next 3 episodes
1. whatif-tunnel – WHAT IF #2 (exploit 1,344): "What If You Jumped Into a Tunnel Through the Earth? 🌍 #shorts". Fall time ≈ 42 min through a uniform-density Earth (≈ 38 min with real density), top speed ~7.9 km/s at the centre (2 sources, e.g. Klotz, Am. J. Phys. 2015 + 1). WhatIf3D pipeline, queue field "video". If the 3D pipeline cannot run in the writer session, write the queue JSON with the normal photo/motion look instead and keep the What-If title. (written: queue/2026-12-01-whatif-tunnel.json, photo/motion look – 3D pipeline not run in writer session)
2. gaming-konami-code – GAMING exploit (name/made-this-way secret): "The Konami Code Exists Because Its Creator Found His Own Game Too Hard 🎮 #shorts" (≤ 60 chars variant: "The Konami Code Was Made for a Bad Player 🎮 #shorts"). Facts: Kazuhisa Hashimoto added ↑↑↓↓←→←→BA while porting Gradius (1985/86) because he found it too hard to test; it stayed in the game – verify with 2 sources (e.g. Konami statement on his death 2020 reported by BBC/Polygon/Kotaku). Photo of a generic gamepad/controller (Commons, no logo close-up), the code as big arrows (text visual), theme "retro", "impact": true on "it stayed in the game".
3. gaming-origin #3 – writer picks ONE verified "why it LOOKS/is NAMED this way" secret (interview or official source + 1 outlet), real console/cabinet photo, contrast title "[Famous Thing] [Fact]. [Twist]." – not Tetris/Pac-Man/Mario/Nintendo/Space Invaders/Game Boy/PlayStation (all covered).
Then list #3/#4 publish in order; next space mystery only if pale-blue-dot ≥ 730 after 72 h.

## Experiments
- What If 3D: PASSED (1,344) → 1 per week; verdict #2 ≥ 730.
- Lists: #1 1,178 / #2 593 → verdict after #3 (≥ 730 keep ~30 %, else 1 in 6).
- Gaming: 4/5 ≥ 1,100; Space Invaders 467 day 1 → verdict 10.12.; abstract tech explanations stopped if < 730.
- Space mystery: Hubble 730 → verdict after pale-blue-dot.
- Photo look: keep.
- STOPPED: single-animal stories, ancient history/disasters, gaming object-trivia (Game Boy bomb 256), "not for resale".

## Do not
- No lowercase/slug titles, no real-person faces, no brand mascots or agency logos as images, no old-disaster stories, no background in beat 2, no copied E. FRANK lists ("without sleep", "hunt humans", "unreal", "defy physics", "strangest natural enemies", "fastest", "bully apex predators", "ruled by females", "criminal gangs"), no Wildest Dose "rat" look-alike, no fictional meme trends presented as fact.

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

