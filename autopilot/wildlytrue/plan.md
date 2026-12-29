# Plan 2026-12-29
Data (stats 29.12. 12:59 UTC; shorts ≥ 48 h, median ~700): EVERYDAY-PHYSICS keeps winning – popcorn 1,119, gas pump 1,030 at 2 days, boiling crystals 991 (stayed 57.2 %); bank card 345 and snowflake 385 at ~1 day; sprinkler 43 (< 1 day). Last NAME secret pokemon 142 at ~1 day (lane already stopped).
Verdict: no changes – EVERYDAY SECRET 1 in 2 (fridge 02.01., microwave 03.01.), coral snake look-alike 01.01., What-If 3D 1 per week. Everyday topics must show a VISIBLE process (popcorn flip, pump click) – abstract electronics (bank card 345) are weaker.
Competitors (29.12. scan, thumbnails looked at): ferawild 70.7× AI creature lists (not adoptable), Wildest Dose 11.1× "Why you shouldn't mistake THIS for a RAT" look-alike (→ coral snake 01.01.), E. FRANK 10.6× "5 Deadly Animals" list.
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
- (28.12.) NEW mix, overrides older mix lines below where they differ: EVERYDAY SECRET 1 in 2 (an object everyone owns does something nobody knows; title = the surprising sentence + a short 2nd sentence; frame 0 = the hidden process already visible), What-If 3D 1 per week, SEA SECRET / LOOK-ALIKE 3D / lists share the rest. NAME secrets: STOPPED (no new ones after the queued pokemon).
- (27.12.) NEW mix: name secrets 1 in 4 (was ~50 %), EVERYDAY SECRET 3D 1 in 4 (experiment: an object everyone owns does something nobody knows, frame 0 = the hidden process already visible, title = the surprising sentence + a short 2nd sentence), What-If 3D 1 per week, SEA SECRET / LOOK-ALIKE 3D / lists share the rest. Overrides the 21.12. mix below where they differ.
- Mix (21.12.): ~50 % NAME secrets (surprise word/person only; mostly gaming, non-gaming as experiment), ONE ANIMAL ONE IMPOSSIBLE TRICK 1 in 4 (experiment), LOOK-ALIKE DANGER 1 in 8, lists 1 in 8 (POWER promise only), What-If 3D 1 per week. FAMOUS THING HIDDEN DETAIL: STOPPED.
- (25.12.) SEA SECRET 3D (experiment, 1 test): one sea animal + one dark/sneaky motive in the title ("This Fish Pretends to Be X. Then It Y."), frame 0 = the sneaky act already happening, `set.underwater` + `prop.fish/octopus/seahorse`, 25–32 s, 2 sources. Never Morbidly Curious topics (octopus poison, pregnant seahorse, sex-changing fish, bluegill, cuttlefish, ray dropping babies).
- Beat 1 (< 2.5 s): surprising result / promise, hookText ≤ 4 words, all caps. Beat 2 (2.5–6 s): the surprise word/person or a number – never background/date.
- Gaming: 25–35 s, 5–7 beats ≤ 14 words, WHY a famous game/console/company is NAMED this way, the surprise word or person in beat 2, real photos only (objects/places, never people); one "impact": true at the twist; last beat loops. theme "retro". Title: famous name in the first 3 words + a tease (see TEASE rule).
- Lists: 5 items, 1 beat each (≤ 10 words), count DOWN 5→1, best item last, 25–30 s, full-bleed `photo` (animal eye toward camera) + ONE-WORD white label with black outline; item 5 starts at 2.5 s. Title "5 Animals That [Superpower] [emoji] #shorts".
- What If 3D: `scene3d` (see 3D-ENGINE), 25–35 s, 2 sources. (Old way src/WhatIf3D.tsx is retired.)
- TEASE, NEVER TELL (21.12.): in name secrets the title promises the surprise but does not contain the answer word ("Was Almost Called Something Much Weirder", "Is a Warning From a Much Older Game"); the answer comes in beat 2. Never the same tease wording twice within 14 days.
- Titles: Title case, never slugs; ≥ 2 sources per fact; no own title remake within 30 days.

## Queue
Published: sun vanished 3D (24.12.), atari (25.12.), google (26.12.), teddy (27.12.) + non-plan gas pump/popcorn/crystals etc. Queued: 2026-12-16-gaming-pokemon-name (28.12., last name secret), 2026-12-17-list-tiny-strong (29.12.), 2026-12-18-sea-false-cleaner 3D (30.12.), 2026-12-19-whatif-moon-closer 3D (31.12., written). Next to write: lookalike-coral-snake 3D (01.01.), everyday-fridge 3D (02.01.), everyday-microwave (03.01.).
## Next 3 episodes
1. lookalike-coral-snake – LOOK-ALIKE DANGER #2 in 3D – UNCHANGED (for 01.01.): "Red Touches Yellow? This Rhyme Can Fool You Outside the US 🐍 #shorts" – coral snake vs scarlet kingsnake; the rhyme works only for North American coral snakes and fails in Central/South America (only with 2 sources, e.g. Smithsonian's National Zoo / a university herpetology page + Britannica). 3D: two own banded snakes via obj() (`g.tube` with coloured ring segments) on `set.forest`; frame 0 = both snakes side by side, yellow card "WHICH ONE?"; reveal with the ring order highlighted. Safety line: "Never touch any wild snake." 25–32 s. If the snake model looks wrong after 3 rounds → full-bleed Commons photos (LOOK-REGEL). (written: queue/2026-12-20-lookalike-coral-snake.json)
2. everyday-fridge – EVERYDAY SECRET #1 in 3D – UNCHANGED (for 02.01.): "Your Fridge Doesn't Make Cold. It Pushes Heat Out the Back. 🧊 #shorts". Facts (2 sources: energy.gov refrigerator page or a university physics page + Britannica "refrigerator"): a fridge cannot create cold; refrigerant evaporates inside the coils and absorbs heat from the food, a compressor squeezes it, and the heat is released by the coils at the back/bottom – that is why the back is warm. Lines: 1 "Your fridge has never made anything cold." 2 "It steals heat and dumps it behind itself." Then 3–4 beats: food glowing warm-orange, heat flowing into the pipes, compressor squeeze (`shake`), back coils glowing red; last line loops: "Feel the back of your fridge. That's your pizza's heat." Frame 0 = fridge with red heat waves pouring OUT of the back, yellow card "NO COLD". `set.kitchen` + own fridge via obj(). 25–30 s, ≤ 75 words.
3. everyday-microwave – EVERYDAY SECRET #2 (NEW, exploit of gas pump 1,030 / popcorn 1,119; 3D `set.kitchen` + own microwave via obj() + a cut-open bowl of soup; if the 3D model fails after 3 rounds → photo/motion look; for 03.01.): "Microwaves Don't Cook From the Inside Out. Only the Outer Layer. 🍲 #shorts". Facts (verify 2 sources: FDA "Microwave Oven Radiation" / USDA FSIS "Cooking Safely in the Microwave Oven" + a university physics/food-science page): microwaves make water molecules in the food move and heat up, but they only reach a few centimetres into the food (use the sources' depth); the centre heats later by conduction from the outer layer – that is why the middle can stay cold and why you should stir and let food stand. Lines: 1 "Your microwave never heats the middle of your food." 2 "It only reaches the outer layer." Frame 0: a cut-open bowl of soup spinning on the plate, outer ring glowing red, centre icy blue, yellow card "COLD CENTRE". Last line loops: "Stir it. Then the middle finally gets its turn." Food-safety line in the description. 25–30 s, ≤ 75 words.
Next SEA SECRET after the 30.12. verdict: octopuses throwing silt/shells at each other (Godfrey-Smith et al., PLOS ONE 2022 + University of Sydney news 10.11.2022). NOT the Morbidly Curious poison/girlfriend topic.
## Experiments
- (29.12.) No lane changes. Everyday secrets with a visible physical process (popcorn, pump, crystals ~1,000) beat abstract ones (bank card 345) → writers pick objects where the hidden process can be SHOWN moving.
- (28.12.) NAME secrets STOPPED (teddy 42, google 86, sega 88, atari 314 – 4 below median). EVERYDAY SECRET = exploit 1 in 2 (non-plan gas pump 1,030, popcorn 1,119, crystals 963); 3D fridge (02.01.) vs photo/motion decides the look.
- (27.12.) EVERYDAY SECRET 3D (new, fridge 02.01.): verdict 72 h; ≥ 900 or stayed ≥ 50 % → 1 in 4. Name secrets cut to 1 in 4 (google 61, atari 293, sega 88).
- (26.12.) Gaming names: sega 88 + atari 215 → expect back to 1 in 3 on 28.12.; 3D lanes (What-If, SEA SECRET, look-alike 3D) take the freed slots.
- (25.12.) SEA SECRET 3D (new, sea-false-cleaner 30.12.): verdict 72 h; ≥ 900 or stayed ≥ 50 % → 1 per week (alternating with What-If); < 400 → back to idea bank.
- (25.12.) 3D share 3 of 7 per week (sun vanished 1,387 at ~1 day).
- (24.12.) No new verdicts; sega 53 at ~1 day counts toward the gaming-name check together with atari.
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
