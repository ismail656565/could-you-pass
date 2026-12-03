# Plan 2026-12-02

Data (median ~365): gaming Oct hits tetris 1,932, nintendosony 1,774, gameboy 1,642; recent: Hubble "empty patch" 716 in 1 day (NEW: space mystery), bird blue objects 762, shark 393, crows 325, space animals 175, shrimp 60, Game Boy bomb 84 (1 day). Pac-Man name live 02.12.
Verdict: Hubble = best start since October → space "invisible/tiny/empty thing that hides something huge" becomes an experiment lane; gaming stays but the bomb story (object survives) started weak – gaming must be about a famous GAME DESIGN secret (tetris/nintendo/mario), not object trivia.
Competitors (02.12. scan): E. FRANK j7MMYEKv9g4 (26×), 3CRpIIT5Uvs (22×), fSIlQncWQ2k (17×) = "5 Animals That…" lists, photo of ONE animal huge on blurred background, one yellow word caption ("CROSS", "HUMAN"); The Wildest Dose dP0-jKtFhzY "What is THAT?!" (25×) = one bizarre creature, dark background, no text.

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
5-butt-breathers (list #1), nintendo-cards (gaming), mario-mustache (gaming, written).

## Next 3 episodes
1. 5-freeze-alive – LIST #2: "5 Animals That Freeze Solid and Come Back to Life 🧊 #shorts". Candidates (verify each, 2 sources): wood frog, painted turtle hatchlings, Alaskan Upis beetle, Arctic woolly bear caterpillar, #1 = the most extreme verified case. Hook "FROZEN. THEN ALIVE." Why: exploit E. FRANK list pattern (own list). (written: 2026-11-26-5-freeze-alive.json)
2. pale-blue-dot – EXPERIMENT space mystery (follows own Hubble 716): "Earth Is Smaller Than One Pixel in This Photo 🌍 #shorts". Hook "ONE PIXEL." Beat 2: "Voyager 1 took it in 1990 from about 6 billion km away." Facts (NASA/JPL, 2 sources): Earth = ~0.12 pixel, sunbeam artefact, 14 Feb 1990, part of the "Family Portrait". Visuals: `number` 0.12 px, `compare` distance, `emojis` 🛰️🌍. No NASA logos.
3. what-is-this – EXPERIMENT (Wildest Dose dP0-jKtFhzY pattern, own creature): "What Is THIS? 👀 #shorts" – glass frog (see-through belly, heart visible); hero visual from frame 0 with label "???", name revealed at ~8 s, 3 facts, loop to "???". 20–25 s.

## Experiments
- Lists: verdict after 3 (butt-breathers, freeze-alive, + one more).
- Space mystery: Hubble 716 (1 day) – verdict after pale-blue-dot (≥ median → 1 in 4).
- "What is THIS?" mystery: verdict 7 days after publish.
- STOPPED: single-animal stories (4/4 below median), ancient history/disasters, gaming object-trivia (Game Boy bomb 84 – recheck 05.12.).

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
