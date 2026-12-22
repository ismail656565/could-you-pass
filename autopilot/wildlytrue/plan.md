# Plan 2026-12-22

Data (stats 22.12. 12:01 UTC; shorts ≥ 48 h, median ~620): XBOX "Was Almost Called Something Much Weirder" 1,431 (2 days, 28 likes), ZELDA "Named After a Real Woman" 1,091 (3 days), Konami 1,281, regrow list 1,206. Weak: see-list 81, Donkey Kong 238, octopus 560 (stayed 17.1 %). Tetris (title GIVES the answer: "Named After a Number and a Sport") 13 at < 1 day.
Verdict: name secrets with a TEASE title are the only lane above 1,000 twice in a row → stay ~50 %. Tetris is the control case for the TEASE rule (written before it): if it stays < 400 at 72 h, the TEASE rule becomes mandatory for every lane. Frigatebird (animal trick #2) publishes 22.12., sega 23.12., atari 24.12.
Competitors (22.12. scan, thumbnails looked at): E. FRANK 33.3× "5 Animals With Abilities That Defy Physics" + 28.7× "5 Fastest Animals" (full-bleed real animal close-up, one white caption word mid-frame); ferawild 26.2× AI creatures (not adoptable); The Wildest Dose 11.2× look-alike rat; Facts Retold 9.0× Camp David name. Adopted: lists only with a POWER promise and full-bleed eye close-up (already our rule); name-origin outside gaming stays the experiment (google).
## VISUAL RULES (owner 30.11.: "more motion")
- Every beat a NEW visual (hero/number/compare/emojis), never the same visual twice in a row; beats ≤ 3 s in the first 6 s.
- Hero subject huge and bright, one clear object; max one text element besides subtitles in the first 3 s.
- Monetisation rule (owner 01.12.): own selection + explanation every episode, sources in the description, no invented numbers, no brand mascots as images.

## Rules
- Mix (21.12.): ~50 % NAME secrets (surprise word/person only; mostly gaming, non-gaming as experiment), ONE ANIMAL ONE IMPOSSIBLE TRICK 1 in 4 (experiment), LOOK-ALIKE DANGER 1 in 8, lists 1 in 8 (POWER promise only), What-If 3D 1 per week. FAMOUS THING HIDDEN DETAIL: STOPPED.
- Beat 1 (< 2.5 s): surprising result / promise, hookText ≤ 4 words, all caps. Beat 2 (2.5–6 s): the surprise word/person or a number – never background/date.
- Gaming: 25–35 s, 5–7 beats ≤ 14 words, WHY a famous game/console/company is NAMED this way, the surprise word or person in beat 2, real photos only (objects/places, never people); one "impact": true at the twist; last beat loops. theme "retro". Title: famous name in the first 3 words + a tease (see TEASE rule).
- Lists: 5 items, 1 beat each (≤ 10 words), count DOWN 5→1, best item last, 25–30 s, full-bleed `photo` (animal eye toward camera) + ONE-WORD white label with black outline; item 5 starts at 2.5 s. Title "5 Animals That [Superpower] [emoji] #shorts".
- What If 3D: owner pipeline (src/WhatIf3D.tsx + scripts/whatif_voice.py, queue field "video"), 30–40 s, 2 sources.
- TEASE, NEVER TELL (21.12.): in name secrets the title promises the surprise but does not contain the answer word ("Was Almost Called Something Much Weirder", "Is a Warning From a Much Older Game"); the answer comes in beat 2. Never the same tease wording twice within 14 days.
- Titles: Title case, never slugs; ≥ 2 sources per fact; no own title remake within 30 days.

## Queue
Published: tetris (21.12.). Queued: 2026-12-11-animal-frigatebird-sleep (22.12.), 2026-12-12-gaming-sega-name (23.12.), 2026-12-13-gaming-atari-name (24.12.). Next to write: google (25.12.).

## Next 3 episodes
1. (written: 2026-12-14-name-google-backrub.json) name-google-backrub – NON-GAMING NAME secret (experiment, Facts Retold pattern + our Xbox TEASE title, own subject; for 25.12.): "Google Was First Called Something Really Weird 🔍 #shorts" – in 1996 at Stanford, Larry Page and Sergey Brin's search engine was called BackRub, because it ranked pages by their BACK links; renamed Google in 1997, a play on "googol" (1 followed by 100 zeros). Sources: graphics.stanford.edu/~dk/google_name_origin.html (David Koller, Stanford) + 1 of Business Insider / Google's own history page / searchengineland.com; drop the misspelling anecdote's details if sources differ. Beats: hookText "NOT GOOGLE?", `text` beat "BackRub" in beat 2 (< 6 s), old computer/server photo (Commons, no logo, no people), `number` beat "100 zeros", impact beat on the rename; last beat loops ("Imagine saying: just BackRub it."). No Google logo, no portraits. 20–30 s.
2. GATED on frigatebird (≥ 500 views 48 h after its publish; stats from 24.12. evening): animal-horned-lizard – ANIMAL TRICK #3: "This Lizard Shoots Blood From Its Eyes. Mostly at Dogs. 🦎 #shorts" – Texas horned lizards squirt blood from sinuses around the eyes, mainly against canids, and it tastes foul to them (Sherbrooke & Middendorf 2001/2004 + Texas Parks & Wildlife). The trick itself (a red jet, drawn as an `impact` beat) by 2.5 s, not the lizard resting. 25–30 s. Otherwise → name-teddy-bear: "The Teddy Bear Is Named After a Bear Nobody Would Shoot 🧸 #shorts" – 1902 Mississippi hunt, President Theodore Roosevelt refused to shoot a captured, tied-up bear; a cartoon followed; a toy maker sold "Teddy's bear" (2 sources: National Park Service / Smithsonian or Library of Congress; if they say the bear was then put down by others, title "The Teddy Bear Is Named After a Real Hunting Trip 🧸 #shorts"). Photos: old teddy bear, forest (no portrait). 25–30 s.
3. gaming-pokemon-name – gaming NAME secret (exploit, TEASE title; for 27.12.): "Pokémon Had a Different Name First. It Was Already Taken. 🎒 #shorts" – the game was developed under the name "Capsule Monsters" (inspired by capsule-toy machines); it could not be trademarked, so it became "Pocket Monsters" → Pokémon (verify with 2 sources, e.g. a Nintendo/The Pokémon Company interview with Satoshi Tajiri or Game Freak history + a major outlet such as Time/Polygon/IGN; if the trademark reason is not supported by both, title "Pokémon Was First Named After a Toy Machine 🎒 #shorts"). Beat 2 = the surprise word "CAPSULE MONSTERS" (`text` beat). Photos: a capsule-toy vending machine (gachapon, Commons), an original Game Boy (no character art, no logo, no mascot). theme "retro". 20–30 s.
Publish order: frigatebird, sega, atari, google, gated #2, pokemon; What-If #3 in the week of 21.12. (owner pipeline) if not done yet.

## Experiments
- TEASE TITLE (from Xbox 1,431): atari + google + pokemon test it, tetris (answer in the title) is the control; if atari + google ≥ 900 at 72 h → fixed rule for all lanes.
- NON-GAMING NAME secret (google): ≥ 650 at 72 h → name secrets open up to any world-famous thing.
- ONE ANIMAL, ONE IMPOSSIBLE TRICK: octopus 560 (stayed 16.8 %), frigatebird #1 next; verdict after 3 episodes (≥ 650 avg → 1 in 3, < 400 avg → stop). Never Morbidly Curious topics (octopus poison, anglerfish, seahorse, gender-changing fish, bluegill, cuttlefish, swallowing prey 4×).
- What If 3D: PASSED (1,346 / tunnel 863) → 1 per week.
- Lists: see-more 81 FAILED → 1 in 8, POWER promise only (next: tiny-strong, not before 27.12.).
- Gaming names: Zelda 1,086, Xbox 1,409 → if tetris + sega both < 600 at 72 h → back to 1 in 3.
- Look-alike danger: stonefish 624 → 1 in 8 (next one not before 28.12.).
- 0-VIEW RULE: an upload with < 20 views 24 h after its publish time counts as "not distributed" and is excluded from verdicts.
- STOPPED: hidden detail, single-animal BIOGRAPHY stories, ancient history/disasters, gaming object-trivia, logo/colour gaming angles, translation-only names (Donkey Kong 237), abstract hardware explanations, "not for resale", space mystery, cute-animal list promises, "see more" lists.
## Do not
- No lowercase/slug titles, no real-person faces, no brand mascots or agency logos as images, no old-disaster stories, no background in beat 2, no copied E. FRANK lists ("stronger than you" is OK only with our own 5 picks; never "hunt humans", "defy physics", "fastest", "deadliest in America", "never approach", "prey on their own kind", "strangest natural enemies", "bully apex predators", "criminal gangs", "bizarre secret", "without sleep"), no Wildest Dose "rat"/"fish" look-alikes, no ferawild "nature kept it a secret" titles, no Facts Retold subjects (Camp David, airline midflight death, White House scars, Air Force One operating room, shrinking products, American house features, old breakfasts), no fictional trends as fact.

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
