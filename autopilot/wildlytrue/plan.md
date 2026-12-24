# Plan 2026-12-23

Data (stats 23.12. 11:46 UTC; shorts ≥ 48 h, median ~600): XBOX "Was Almost Called Something Much Weirder" 1,444 (3 days, 28 likes, stayed 50.5 % = best), ZELDA 1,091, Konami 1,282, regrow list 1,206. Weak: see-list 80, Donkey Kong 241. TETRIS (answer in the title) 13 at ~2 days, FRIGATEBIRD 25 at ~1 day – both look "not distributed" (0-VIEW rule) rather than rejected. Sega publishes today.
Verdict: TEASE beats TELL so far (Xbox 1,444 tease vs Tetris 13 tell) – Tetris is excluded by the 0-VIEW rule, so the TEASE rule stays the default for name secrets (not yet "proven"). Frigatebird gate (≥ 500) will fail → teddy bear instead of horned lizard. A POWER list comes back on 28.12. (E. FRANK lists are again the biggest outliers).
Competitors (23.12. scan, thumbnails looked at): ferawild 37.3× / 17.0× "INSANE Animal Facts…" (AI creatures – not adoptable), E. FRANK 32.8× "5 Animals With Abilities That Defy Physics" + 28.3× "5 Fastest Animals Alive" (full-bleed real animal, one white word), The Wildest Dose 11.3× look-alike rat + 5.0× "Why you shouldn't play about this FISH". Adopted: POWER list with full-bleed photos (own picks, own promise "tiny but strongest").
## VISUAL RULES (owner 30.11.: "more motion")
- Every beat a NEW visual (hero/number/compare/emojis), never the same visual twice in a row; beats ≤ 3 s in the first 6 s.
- Hero subject huge and bright, one clear object; max one text element besides subtitles in the first 3 s.
- Monetisation rule (owner 01.12.): own selection + explanation every episode, sources in the description, no invented numbers, no brand mascots as images.

## 3D-ENGINE (owner order 23.12.2026 "finde eine Lösung … entscheide selber" – the manager carries this section over UNCHANGED every day)
- What-If shorts and animal/"one impossible trick" shorts are now 3D episodes made by the writer (no owner pipeline needed any more): folder `autopilot/wildlytrue/3d/<slug>/` with `scene.js` + `meta.json` (lines, display, gaps, music, voice) and a queue file with `"scene3d": "autopilot/wildlytrue/3d/<slug>"` + `youtube` + `story.sources`. Example: `3d/whatif-sun-vanished` + `queue/2026-12-12-whatif-sun-vanished.json`. Read `studio/engine3d/README.md` first.
- Test: `python studio/engine3d/film3d.py autopilot/wildlytrue/3d/<slug> --work /tmp/ep --sheet --novoice`, Read `/tmp/ep/sheet.jpg`, fix, then once with the real voice. "motion first 3 s" ≥ 6.
- Share: at least 2 of 7 shorts per week in 3D (1 What-If + 1 animal/What-If). Why: What-If "Earth stops" (3D) has the best "stayed" of the whole channel (58.1 %, median 37). Frame 0 = the disaster is ALREADY happening.
- NAME secrets and lists keep the photo/motion look, but beat 1 must move: photo with a fast punch-in, never a still text card.
- Verdict: stats.md → "3D gegen 2D". After 5 distributed 3D shorts (≥ 72 h, about 02.01.2027): stayed ≥ 50 % or ≥ 8 points above the 2D median → permanent. Below the 2D median → name the second where people leave (retention.md) and change hook/pictures; do not drop the engine after single weak videos.
- YOUTUBE BUG: YouTube confirmed on 21.12.2026 that many Shorts got 0 views or a sudden drop (reports since 02.12.). Uploads from 02.–22.12. with < 20 views are NOT flops and never a reason to stop a lane.

## Rules
- Mix (21.12.): ~50 % NAME secrets (surprise word/person only; mostly gaming, non-gaming as experiment), ONE ANIMAL ONE IMPOSSIBLE TRICK 1 in 4 (experiment), LOOK-ALIKE DANGER 1 in 8, lists 1 in 8 (POWER promise only), What-If 3D 1 per week. FAMOUS THING HIDDEN DETAIL: STOPPED.
- Beat 1 (< 2.5 s): surprising result / promise, hookText ≤ 4 words, all caps. Beat 2 (2.5–6 s): the surprise word/person or a number – never background/date.
- Gaming: 25–35 s, 5–7 beats ≤ 14 words, WHY a famous game/console/company is NAMED this way, the surprise word or person in beat 2, real photos only (objects/places, never people); one "impact": true at the twist; last beat loops. theme "retro". Title: famous name in the first 3 words + a tease (see TEASE rule).
- Lists: 5 items, 1 beat each (≤ 10 words), count DOWN 5→1, best item last, 25–30 s, full-bleed `photo` (animal eye toward camera) + ONE-WORD white label with black outline; item 5 starts at 2.5 s. Title "5 Animals That [Superpower] [emoji] #shorts".
- What If 3D: `scene3d` (see 3D-ENGINE), 25–35 s, 2 sources. (Old way src/WhatIf3D.tsx is retired.)
- TEASE, NEVER TELL (21.12.): in name secrets the title promises the surprise but does not contain the answer word ("Was Almost Called Something Much Weirder", "Is a Warning From a Much Older Game"); the answer comes in beat 2. Never the same tease wording twice within 14 days.
- Titles: Title case, never slugs; ≥ 2 sources per fact; no own title remake within 30 days.

## Queue
Published: tetris (21.12.), frigatebird (22.12.), sega (23.12.). Queued: 2026-12-12-whatif-sun-vanished in 3D (24.12.), 2026-12-13-gaming-atari-name (25.12.), 2026-12-14-name-google-backrub (26.12.). Next to write: teddy bear (27.12.).

## Next 3 episodes
1. (written: 2026-12-15-name-teddy-bear.json, fallback title – bear was euthanized) name-teddy-bear – NON-GAMING NAME secret #2 (experiment, TEASE title; for 27.12. – frigatebird gate failed): "The Teddy Bear Is Named After a Bear Nobody Would Shoot 🧸 #shorts" – 1902 Mississippi hunt, President Theodore Roosevelt refused to shoot a captured, tied-up bear; a newspaper cartoon followed; a toy maker sold "Teddy's bear" (2 sources: National Park Service / Smithsonian or Library of Congress; if they say the bear was then put down by others, title "The Teddy Bear Is Named After a Real Hunting Trip 🧸 #shorts"). Beat 2 = the surprise person/event (`text` beat "A PRESIDENT'S HUNT"). Photos: an old teddy bear, a forest/swamp, an old newspaper (no portrait). 25–30 s.
2. (written: 2026-12-16-gaming-pokemon-name.json) gaming-pokemon-name – gaming NAME secret (exploit, TEASE title; for 28.12.): "Pokémon Had a Different Name First. It Was Already Taken. 🎒 #shorts" – the game was developed under the name "Capsule Monsters" (inspired by capsule-toy machines); it could not be trademarked, so it became "Pocket Monsters" → Pokémon (verify with 2 sources, e.g. a Nintendo/The Pokémon Company interview with Satoshi Tajiri or Game Freak history + a major outlet such as Time/Polygon/IGN; if the trademark reason is not supported by both, title "Pokémon Was First Named After a Toy Machine 🎒 #shorts"). Beat 2 = the surprise word "CAPSULE MONSTERS" (`text` beat). Photos: a capsule-toy vending machine (gachapon, Commons), an original Game Boy (no character art, no logo, no mascot). theme "retro". 20–30 s.
3. list-tiny-strong – POWER LIST (experiment, competitor E. FRANK MM11D58da28 / Dn1xJkWVsMo = pattern only, own picks and promise; for 29.12.): "5 Tiny Animals That Are Stronger Than You 💪 #shorts" – count DOWN 5→1, best last; candidates (pick 5 with 2 sources each, use only numbers the sources state): leafcutter ant (carries many times its own weight), rhinoceros beetle, mantis shrimp (punch speed), trap-jaw ant (jaw speed), dung beetle Onthophagus taurus (pulls ~1,141× its body weight – Knell & Simmons 2010, Proc. R. Soc. B) as #1. Full-bleed real photos (Commons, eye/front toward camera), ONE white word label per item ("PUNCH", "PULLS"), item 5 starts at 2.5 s. 25–30 s. Never E. FRANK titles/picks ("defy physics", "fastest").
Publish order: sun vanished (3D), atari, google, teddy bear, pokemon, tiny-strong list; What-If #4 in 3D (`scene3d`) in the week of 28.12., e.g. "What If the Moon Came Closer?" or "What If Gravity Stopped for One Second?" (2 sources).

## Experiments
- TEASE TITLE (from Xbox 1,444): atari + google + teddy test it; tetris (answer in the title) is the control but was not distributed (13) → no verdict from it. If atari + google ≥ 900 at 72 h → fixed rule for all lanes.
- NON-GAMING NAME secret (google, teddy): ≥ 650 avg at 72 h → name secrets open up to any world-famous thing.
- ONE ANIMAL, ONE IMPOSSIBLE TRICK: octopus 560, frigatebird 25 at ~1 day (check 0-VIEW rule) → PAUSED until both verdicts; horned lizard stays in the idea bank.
- What If 3D: PASSED (1,346 / tunnel 863) → 1 per week.
- Lists: regrow 1,206 vs see-more 80 → POWER promise only, 1 in 8; tiny-strong (28.12.) decides (≥ 600 → 1 in 5).
- Gaming names: Zelda 1,091, Xbox 1,444 → if sega + atari both < 600 at 72 h → back to 1 in 3.
- Look-alike danger: stonefish 624 → 1 in 8 (next one not before 29.12.).
- 0-VIEW RULE: an upload with < 20 views 24 h after its publish time counts as "not distributed" and is excluded from verdicts.
- STOPPED: hidden detail, single-animal BIOGRAPHY stories, ancient history/disasters, gaming object-trivia, logo/colour gaming angles, translation-only names (Donkey Kong 241), abstract hardware explanations, "not for resale", space mystery, cute-animal list promises, "see more" lists.
## Do not
- No lowercase/slug titles, no real-person faces, no brand mascots or agency logos as images, no old-disaster stories, no background in beat 2, no copied E. FRANK lists ("stronger than you" is OK only with our own 5 picks; never "hunt humans", "defy physics", "fastest", "deadliest in America", "never approach", "prey on their own kind", "strangest natural enemies", "bully apex predators", "criminal gangs", "bizarre secret", "without sleep"), no Wildest Dose "rat"/"fish" look-alikes or "shouldn't play about this fish", no ferawild "nature kept it a secret" titles, no Facts Retold subjects (Camp David, airline midflight death, White House scars, Air Force One operating room, shrinking products, American house features, old breakfasts), no fictional trends as fact.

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
