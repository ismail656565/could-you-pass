# Plan 2026-12-04

Data (median ~365): Pac-Man name 1,230 (gaming design secret, photo look), What If Earth Stopped Spinning (3D, owner) 966 after ~10 h, Hubble empty patch 728, bird blue objects 762, 5 butt-breathers (list #1) 609 after 12 h, shark 393, crows 343, Game Boy bomb 267, space animals 175, shrimp 60.
Verdict: three lanes are above median on day 1 – gaming design secret, the 3D "What If" and the "5 Animals That…" list. Single-animal stories and object trivia stay stopped. What-If already near the 1,000 bar → expect a pass on 06.12.
Competitors (04.12. scan): E. FRANK j7MMYEKv9g4 (26.1×, 5.2M), fSIlQncWQ2k (17.9×), gx8KEjauask (7.7×) "5 Animals That…" lists; frames/thumbs: one real animal photo full-bleed, face toward camera, ONE white word label mid-frame ("HUMAN", "UNGUARDED"). The Wildest Dose ExHcCDKOW1U (8.5×) "Why you shouldn't mistake THIS for a…" – look-alike danger hook.

## VISUAL RULES (owner 30.11.: "more motion")
- Every beat a NEW visual (hero/number/compare/emojis), never the same visual twice in a row; beats ≤ 3 s in the first 6 s.
- Hero subject huge and bright, one clear object; max one text element besides subtitles in the first 3 s.
- Monetisation rule (owner 01.12.): own selection + explanation every episode, sources in the description, no invented numbers, no brand mascots as images.

## Rules
- Mix: ~40 % gaming design secrets, ~30 % "5 Animals That…" lists, ~15 % space mystery, ~15 % "What If…" 3D (only after the 06.12. pass).
- Beat 1 (< 2.5 s): surprising result / list promise, hookText ≤ 4 words, all caps. Beat 2 (2.5–6 s): first item or a number – never background/date.
- Lists: 5 items, 1 beat each (≤ 12 words), count DOWN 5→1, best item last, each a full-bleed `photo` (animal face to camera) with a ONE-WORD label (E. FRANK pattern, own word); 30–40 s.
- Gaming: 25–35 s, 5–7 beats ≤ 14 words, WHY a famous game looks/works the way it does; real cabinet/console photos only; one "impact": true at the twist, last beat loops.
- Space mystery: 25–35 s, beat 1 = the tiny/empty thing, beat 2 = the number, last beat loops.
- What If 3D: owner pipeline (src/WhatIf3D.tsx + scripts/whatif_voice.py, queue field "video"), 30–40 s, hypothetical + real physics numbers (2 sources).
- Titles: "5 Animals That [Shock Claim] 😱 #shorts", "[Game]'s [Thing] [Hidden Reason] [emoji] #shorts", "What If [X] for [N] Seconds? [emoji] #shorts". Title case, never slugs. ≥ 2 sources per fact.

## Queue
mario-mustache (gaming), 5-freeze-alive (list #2), space-invaders-speed (gaming) – written.

## Next 3 episodes
1. (written: 2026-11-28-pale-blue-dot.json) pale-blue-dot – EXPERIMENT space mystery: "Earth Is Smaller Than One Pixel in This Photo 🌍 #shorts". Hook "ONE PIXEL." Beat 2: "Voyager 1 took it in 1990 from about 6 billion km away." Facts (NASA/JPL): ≈ 0.12 pixel, 14 Feb 1990. theme "space", NASA public-domain photo beats, `number` 0.12. No logos.
2. 5-animals-mistaken – LIST #3 (Wildest Dose ExHcCDKOW1U look-alike danger hook + E. FRANK list frame, own selection): "5 Harmless-Looking Animals You Should Never Touch 😱 #shorts". Hook "NEVER TOUCH THESE." Count down 5→1 with real CC photos, one-word labels; e.g. blue-ringed octopus (tetrodotoxin), poison dart frog, cone snail, platypus (venomous spur), slow loris (venomous bite) – each fact 2 sources, best last. Why: list lane + competitor outliers.
3. whatif-tunnel – ONLY if What-If (Y1FJTauxuHs) ≥ 1,000 on 06.12., else "what-is-this-glass-frog": "What If You Jumped Into a Tunnel Through the Earth? 🌍 #shorts" – fall time ≈ 42 min through a uniform-density Earth (≈ 38 min with real density), top speed ~7.9 km/s at the centre (verify 2 sources: e.g. Am. J. Phys. 2015 Klotz + 1). Built with the owner WhatIf3D pipeline (globe cross-section).

## Experiments
- "What If…" 3D: verdict 06.12. – ≥ 1,000 → 1 per week.
- Lists: verdict after 3 (butt-breathers 609 day 1, freeze-alive, never-touch).
- Space mystery: Hubble 728 → verdict after pale-blue-dot.
- Photo look: Pac-Man 1,230 + butt-breathers 609 → keep; compare stayed % vs motion look after 3 photo shorts.
- STOPPED: single-animal stories, ancient history/disasters, gaming object-trivia.

## Do not
- No lowercase/slug titles, no real-person faces, no brand mascots or agency logos as images, no old-disaster stories, no background in beat 2, no copied E. FRANK lists ("without sleep", "hunt humans", "unreal", "defy physics", "strangest natural enemies", "fastest", "bully apex predators"), no Wildest Dose "rat" look-alike.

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

