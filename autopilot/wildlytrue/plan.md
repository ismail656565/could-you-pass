# Plan 2026-12-26
Data (stats 26.12. 11:14 UTC; shorts ≥ 48 h, median ~620): 3D What-If "Sun Vanished" 1,433 (3D median now 1,346 vs 2D 829, stayed 58 vs 38 %). Gaming names weak: atari 215 at ~1 day, SEGA 88 at 3 days. 7 non-plan autopilot shorts on 25./26.12. (penny, wind turbine, popcorn, bank card, sprinkler, snowflake, crystals) not in stats yet.
Verdict: 3D stays the strongest lane. Gaming-name check (sega + atari) almost surely < 600 → from 28.12. gaming names back to 1 in 3 (formal 28.12.).
Competitors (26.12. scan, thumbnails looked at): ferawild 52.5× (AI creatures – not adoptable), E. FRANK 21.7× "5 Fastest Animals Alive" (full-bleed animal close-up, one huge white word), The Wildest Dose 11.7× "Why you shouldn't mistake THIS for a RAT" (weird animal close-up, caption word) → confirms LOOK-ALIKE DANGER and POWER lists; our tiny-strong list (29.12.) follows the E. FRANK look (eye to camera + one word), own picks.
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
- (25.12.) SEA SECRET 3D (experiment, 1 test): one sea animal + one dark/sneaky motive in the title ("This Fish Pretends to Be X. Then It Y."), frame 0 = the sneaky act already happening, `set.underwater` + `prop.fish/octopus/seahorse`, 25–32 s, 2 sources. Never Morbidly Curious topics (octopus poison, pregnant seahorse, sex-changing fish, bluegill, cuttlefish, ray dropping babies).
- Beat 1 (< 2.5 s): surprising result / promise, hookText ≤ 4 words, all caps. Beat 2 (2.5–6 s): the surprise word/person or a number – never background/date.
- Gaming: 25–35 s, 5–7 beats ≤ 14 words, WHY a famous game/console/company is NAMED this way, the surprise word or person in beat 2, real photos only (objects/places, never people); one "impact": true at the twist; last beat loops. theme "retro". Title: famous name in the first 3 words + a tease (see TEASE rule).
- Lists: 5 items, 1 beat each (≤ 10 words), count DOWN 5→1, best item last, 25–30 s, full-bleed `photo` (animal eye toward camera) + ONE-WORD white label with black outline; item 5 starts at 2.5 s. Title "5 Animals That [Superpower] [emoji] #shorts".
- What If 3D: `scene3d` (see 3D-ENGINE), 25–35 s, 2 sources. (Old way src/WhatIf3D.tsx is retired.)
- TEASE, NEVER TELL (21.12.): in name secrets the title promises the surprise but does not contain the answer word ("Was Almost Called Something Much Weirder", "Is a Warning From a Much Older Game"); the answer comes in beat 2. Never the same tease wording twice within 14 days.
- Titles: Title case, never slugs; ≥ 2 sources per fact; no own title remake within 30 days.

## Queue
Published: sega (23.12.), sun vanished 3D (24.12.), atari (25.12.), google-backrub (26.12.). Queued: 2026-12-15-name-teddy-bear (27.12.), 2026-12-16-gaming-pokemon-name (28.12.), 2026-12-17-list-tiny-strong (29.12.). Next to write: sea-false-cleaner 3D (30.12.), whatif-moon-closer 3D (31.12.), lookalike-3d (01.01.).
## Next 3 episodes
1. list-tiny-strong – DONE (written; queue/2026-12-17-list-tiny-strong.json).
2. sea-false-cleaner – SEA SECRET #1 in 3D – UNCHANGED (for 30.12.): (written: queue/2026-12-18-sea-false-cleaner.json) "This Fish Pretends to Be a Cleaner. Then It Bites. 🐟 #shorts". Facts (checked 25.12.): the false cleanerfish (Aspidontus taeniatus, a sabre-toothed blenny) looks almost exactly like the bluestreak cleaner wrasse (Labroides dimidiatus) – blue body, black stripe – and copies its dance; fish waiting at the "cleaning station" let it come close, and it bites pieces of their fins and skin. Fujisawa et al. 2020 (Scientific Reports) found it relies on fin biting more when other reef food is scarce. Sources: PMC7250849 / nature.com s41598-020-65304-6 + Australian Museum "False Cleanerfish". Lines: 1 "This little fish runs a fake cleaning service." 2 "Its customers pay with a piece of their fin." Then: the real cleaner wrasse picks parasites off big fish – a deal both sides like; the fake copies colours and dance; a big fish relaxes; CHOMP – fin bitten, the fake darts away; more of it when reef food is scarce; last line loops: "So next time a cleaner smiles at you… check the stripe." Visuals: `set.underwater`, `prop.fish({color: '#3f8cff', stripe: '#14121a'})` ×2 (the fake gets `eye: 'angry'` after the bite), big `prop.fish({color: '#ff8a2b'})` customer `.size(2.5)`; frame 0 = the small blue fish already at the big fish's fin, mouth open, yellow card "FAKE CLEANER"; `fx.burst` at the bite, `shake`. 25–32 s, ≤ 75 words.
3. whatif-moon-closer – WHAT IF #4 in 3D – UNCHANGED (for 31.12.): "What If the Moon Were Twice as Close? 🌕 #shorts" – frame 0: a huge moon rushing toward Earth (`prop.moon`, `prop.earth`, `set.space`), yellow card "2× CLOSER". It would look about twice as wide; tides much stronger (inverse cube → about 8× – only if 2 sources give it, e.g. NASA + a university physics page); coastlines flooded twice a day (`set.sea` big waves). Last line: the Moon is drifting away about 3.8 cm per year (NASA). 25–35 s.
4. lookalike-coral-snake – LOOK-ALIKE DANGER #2 in 3D (exploit: stonefish 624 + competitor Wildest Dose ExHcCDKOW1U pattern "mistake THIS for…", own animal; for 01.01.): "Red Touches Yellow? This Rhyme Can Fool You Outside the US 🐍 #shorts" – coral snake vs scarlet kingsnake; the rhyme "red touches yellow…" works only for North American coral snakes and fails in Central/South America (only with 2 sources, e.g. Smithsonian's National Zoo / a university herpetology page + Britannica). 3D: two own banded snakes via obj() (`g.tube` with coloured ring segments) on `set.forest`; frame 0 = both snakes side by side, yellow card "WHICH ONE?"; reveal with the ring order highlighted. Safety line: "Never touch any wild snake." 25–32 s. If the snake model looks wrong after 3 rounds → full-bleed Commons photos (LOOK-REGEL).
Next SEA SECRET after the verdict (fact checked 25.12.): octopuses throwing silt/shells at each other (Godfrey-Smith et al., PLOS ONE 2022 – PubMed 36350820 + University of Sydney news 10.11.2022). NOT the Morbidly Curious poison/girlfriend topic.
## Experiments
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
