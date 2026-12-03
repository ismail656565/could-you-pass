# Plan 2026-12-03

Data (median ~365): gaming Oct hits tetris 1,932, nintendosony 1,774, gameboy 1,642; NEW: Pac-Man name 1,170 after 1 day (best start since October, first short with the photo look); Hubble "empty patch" 719, bird blue objects 762, shark 393, crows 343, space animals 175, shrimp 60, Game Boy bomb 154 (2 days, flop). "What If Earth Stopped Spinning for 5 Seconds?" (3D, Y1FJTauxuHs) public 03.12. 21:00 – too young.
Verdict: gaming = DESIGN/NAME SECRET of a famous game (Pac-Man 1,170, tetris, nintendo) beats object trivia (Game Boy bomb 154) → gaming share up to ~50 % stays, object trivia stopped. Space mystery (Hubble 719) stays as experiment lane.
Competitors (03.12. scan): unchanged leaders – E. FRANK j7MMYEKv9g4 (26×) / 3CRpIIT5Uvs (22×) / fSIlQncWQ2k (17×) "5 Animals That…" lists; thumb = ONE real animal photo huge (camel, face to camera) + one yellow/white word ("CROSS"); The Wildest Dose dP0-jKtFhzY "What is THAT?!" (23×). Our photo look (03.12.) now matches their real-photo thumbnails.

## VISUAL RULES (owner 30.11.: "more motion")
- Every beat a NEW visual (hero/number/compare/emojis), never the same visual twice in a row; beats ≤ 3 s in the first 6 s.
- Hero subject huge and bright, one clear object; max one text element besides subtitles in the first 3 s.
- Monetisation rule (owner 01.12.): own selection + explanation every episode, sources in the description, no invented numbers, no brand mascots as images.

## Rules
- Mix (new 02.12.): ~50 % gaming design secrets, ~30 % animal LISTS "5 Animals That…", ~20 % SPACE MYSTERY (experiment). NO single-animal stories.
- Beat 1 (< 2.5 s): surprising result / list promise, hookText ≤ 4 words, all caps.
- Beat 2 (2.5–6 s): first item or a second surprise with a number – never background/date.
- Lists: 5 items, 1 beat each (≤ 12 words), count DOWN 5→1, best item last, each a `hero` visual with emoji + label ≤ 22 chars; 30–40 s.
- Gaming: 25–35 s, 5–7 beats ≤ 14 words, about WHY a famous game looks/works the way it does; one "impact": true at the twist, last beat loops.
- Space mystery: 25–35 s, beat 1 = the tiny/empty thing ("ONE PIXEL."), beat 2 = the number, `number`/`compare` visuals, last beat loops to the tiny thing.
- Titles: "5 Animals That [Shock Claim] 😱 #shorts", "The [Thing] That [Did Unusual Thing] [emoji] #shorts", or "[Tiny thing]. [Huge reveal]. [emoji] #shorts". Title case, never slugs.
- ≥ 2 sources per fact, numbers must match.

## Queue
nintendo-cards (gaming), mario-mustache (gaming), 5-freeze-alive (list #2) – all written.

## Next 3 episodes
1. space-invaders-speed – EXPLOIT gaming design secret: "Space Invaders Got Faster Because of a Hardware Limit 👾 #shorts". Hook "IT WASN'T PLANNED." Beat 2: the fewer aliens on screen, the faster the hardware could draw them – so they sped up. Facts (2 sources, e.g. Smithsonian/Guinness/designer Tomohiro Nishikado interviews): the speed-up was a side effect he kept as the difficulty curve; 1978. theme "retro", 3–4 Commons photos of a real Space Invaders cabinet/board (no sprite drawings), `number` beat for the release year (raw). Why: exploit Pac-Man 1,170 pattern (famous game + hidden reason). (written: queue/2026-11-27-space-invaders-speed.json)
2. pale-blue-dot – EXPERIMENT space mystery: "Earth Is Smaller Than One Pixel in This Photo 🌍 #shorts". Hook "ONE PIXEL." Beat 2: "Voyager 1 took it in 1990 from about 6 billion km away." Facts (NASA/JPL, 2 sources): Earth ≈ 0.12 pixel, 14 Feb 1990, part of the "Family Portrait". theme "space"; photo beats = the NASA Pale Blue Dot image (public domain) + Voyager photo; `number` 0.12 px. No NASA logos. Why: follows Hubble 719.
3. what-is-this-glass-frog – EXPERIMENT (Wildest Dose dP0-jKtFhzY pattern, own creature): "What Is THIS? 👀 #shorts". Glass frog, belly-side photo (heart visible) from frame 0 with label "???", name at ~8 s, 3 facts, loop to "???". 20–25 s. CC-licensed photo from Commons.

## Experiments
- Lists: verdict after 3 (butt-breathers, freeze-alive, + one more).
- Space mystery: Hubble 719 – verdict after pale-blue-dot (≥ median → 1 in 4).
- "What If…?" 3D (Y1FJTauxuHs): verdict 06.12. – ≥ 1,000 → 1 per week (owner-built Remotion pipeline, WhatIf3D).
- "What is THIS?" mystery: verdict 7 days after publish.
- Photo look (03.12.): Pac-Man 1,170 day 1 – first signal positive; compare stayed % vs. motion look after 3 photo shorts.
- STOPPED: single-animal stories (4/4 below median), ancient history/disasters, gaming object-trivia (Game Boy bomb 154).

## Do not
- No lowercase/slug titles, no real-person faces, no brand mascots or agency logos as images, no old-disaster stories, no background in beat 2, no copied E. FRANK lists ("without sleep", "bringing back", "hybrids", "hunt humans", "look terrifying", "bully apex predators", "defy physics", "strangest natural enemies", "fastest").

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
