# Plan 2026-12-01

Data (median ~370): gaming history still best (tetris 1,932, nintendosony 1,774, gameboy 1,642, moon rocket 947). Single-animal stories: shark 393, crows 285 (1 day), space animals 175, shrimp 54 (2 days) → 4 of 4 below median = STOPPED. Game Boy bomb live 01.12.
Competitors: E. FRANK j7MMYEKv9g4 (26×, 5.2M), 3CRpIIT5Uvs (22×), fSIlQncWQ2k (16.5×), 3IEcD1syYTg (10.8×) = "5 Animals That…" countdown lists, one huge animal per item; The Wildest Dose dP0-jKtFhzY "What is THAT?!" (23×) = one bizarre creature huge, plain background, no text.

## VISUAL RULES (owner 30.11.: "more motion")
- Every beat a NEW visual (hero/number/compare/emojis), never the same visual twice in a row; beats ≤ 3 s in the first 6 s.
- Hero subject huge and bright, one clear object; max one text element besides subtitles in the first 3 s.
- Monetisation rule (owner 01.12.): own selection + explanation every episode, sources in the description, no invented numbers, no brand mascots as images.

## Rules
- Mix: ~60 % gaming/pop-culture history (proven), ~40 % animal LISTS "5 Animals That…". NO single-animal stories anymore.
- Beat 1 (< 2.5 s): surprising result / list promise, hookText ≤ 4 words, all caps.
- Beat 2 (2.5–6 s): first item or a second surprise with a number – never background/date.
- Lists: 5 items, 1 beat each (≤ 12 words), count DOWN 5→1, best item last, each a `hero` visual with emoji + label ≤ 22 chars; 30–40 s.
- Gaming stories: 25–35 s, 5–7 beats ≤ 14 words, one "impact": true at the twist, last beat loops.
- Titles: "5 Animals That [Shock Claim] 😱 #shorts" or "The [Thing] That [Did Unusual Thing] [emoji] #shorts". Title case, never slugs.
- ≥ 2 sources per fact, numbers must match.

## Queue
pac-man-name (gaming), 5-butt-breathers (list #1), nintendo-cards (gaming). moscow-subway-dogs CANCELLED (single-animal stop).

## Next 3 episodes
1. mario-mustache – EXPLOIT gaming: "Mario Has a Mustache Because of a Pixel Problem 🍄 #shorts". Hook "PIXEL PROBLEM." Beat 2: "In 1981 his mouth was too hard to draw in a few pixels." Facts (Miyamoto interviews, 2 sources): mustache instead of a mouth, cap instead of hair, overalls to show arm movement. Visuals: emojis/number/text only (no Mario image). (written: queue/2026-11-25-mario-mustache.json)
2. 5-freeze-alive – LIST #2: "5 Animals That Freeze Solid and Come Back to Life 🧊 #shorts". Candidates (verify each, 2 sources): wood frog, painted turtle hatchlings, Alaskan Upis beetle, Arctic woolly bear caterpillar, #1 = the most extreme verified case. Hook "FROZEN. THEN ALIVE."
3. what-is-this – EXPERIMENT (Wildest Dose dP0-jKtFhzY pattern, own creature): "What Is THIS? 👀 #shorts" – glass frog (see-through belly, heart visible); hero visual from frame 0 with label "???", name revealed at ~8 s, 3 facts, loop to "???". 20–25 s.

## Experiments
- Lists: verdict after 3 (butt-breathers, freeze-alive, + one more).
- "What is THIS?" mystery: verdict 7 days after publish.
- STOPPED: single-animal stories (4/4 below median), ancient history/disasters.

## Do not
- No lowercase/slug titles, no real-person faces, no brand mascots as images, no old-disaster stories, no background in beat 2, no copied E. FRANK lists ("without sleep", "bringing back", "hybrids", "hunt humans", "look terrifying", "bully apex predators", "defy physics").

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
