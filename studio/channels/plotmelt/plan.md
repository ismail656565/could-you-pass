# Plan 2026-12-27
Data (stats 27.12. 11:23 UTC; distributed shorts ≥ 48 h, median ~900): 3D GAME-TROPES lead – 043 sold key 1,337 at 2 days, 044 hoarded potions 816 at ~1 day; school chaos snowball 1,192, hamster 1,007. Not distributed (0-VIEW RULE, no verdict): 042 paper plane (4), 045 bubble gum (0), three 2D shorts of 25.12. (rain, cactus/balloon, Kevin – not from this plan).
Verdict: no lane changes; 3D for every new short. Game-trope strike count stays 1.
Competitors (27.12. scan, thumbnails looked at): viralpoly 17.9× (3.3M) school short in LOW-POLY 3D with a huge calm kid face + one coloured caption word = exactly our 3D school-chaos frame 0 (confirmed, never their story/caption); Zealot 6.6× speedrun skip (→ 048), 4.7× / 3.1× / 3.0× quest/boss tropes.
## VISUAL RULES (owner 30.11.: "more motion") – EVERY new episode
- `punch=0.08` in EPISODE (zoom on every narration line) – always
- A NEW image every 2–3 s (own plate stage or camera move per line); frame 0.4 s and frame 5 s must look clearly different.
- Main subject fills ≥ half the frame, close-up, bright, high contrast. No dark blobs, no muddy backgrounds, no small-item collages.
- Max ONE text element besides captions in the first 3 s; cards away from the caption zone.
- Render stills at 0.4 and 5 s before committing and Read them.
- Monetisation rule (owner 01.12.): every episode visibly own work (own story/selection/explanation), no invented numbers, sources in the description, no reused content from other channels.

## 3D-ENGINE (owner order 23.12.2026 "finde eine Lösung … entscheide selber" – the manager carries this section over UNCHANGED every day)
- Every NEW short is a 3D episode = folder with `scene.js` + `meta.json`. Read `studio/engine3d/README.md` first, copy the closest example, test with `python studio/engine3d/film3d.py <folder> --work /tmp/ep --sheet --novoice`, Read `/tmp/ep/sheet.jpg`, fix, then once with the real voice.
- It replaces everything in this file about plates, `punch`, `EPISODE`, painted styles, highlighter boxes and stills at 0.4/5 s: build the same picture in 3D. Title, hook, line, length and fact rules stay.
- Why: in the first 2 s of our painted shorts nothing moved. Frame 0 = the strongest moment is ALREADY happening (falls, burns, breaks, chases, transforms), frame 1 s looks different, a new shot every 1.5–3 s, every sentence is shown literally. "motion first 3 s" must be ≥ 6.
- PlotMelt look: 3D cartoon comedy. Re-use the cast from `episodes/043-sold-key/scene.js` (Sir Bun = `BUN`, slime shopkeeper) so viewers recognise them; lantern guide = `person` with robe + `prop.lamp` held. School chaos: `set.classroom`, `build: 'kid'`, faces huge (h 1.3–1.8), the chaos itself is a real 3D event (crowd flying, snow filling the room, bubble lifting the desk).
- Permanent top card: `card(0, 'WHEN …', {style: 'white', font: 'Alfa', y: 0.105, size: 60, maxW: 0.94})` without `until`.
- RULE STORY may come back as 3D from 29.12. (1 test): our only 3D rule story (shadow rule) has the best "stayed" of the channel (50.9 % vs. median 39).
- If a scene still looks wrong after 3 rounds: make a painted `episode.py` as before – a 2D short is better than no short.
- Verdict: stats.md → "3D gegen 2D". After 5 distributed 3D shorts (≥ 72 h, about 02.01.2027): stayed ≥ 50 % or ≥ 8 points above the 2D median → permanent. Below the 2D median → name the second where people leave (retention.md) and change hook/pictures; do not drop the engine after single weak videos.
- YOUTUBE BUG: YouTube confirmed on 21.12.2026 that many Shorts got 0 views or a sudden drop (reports since 02.12.). Uploads from 02.–22.12. with < 20 views are NOT flops and never a reason to stop a lane.

## Rules
- 1 short per day (20:30). Every title must use a skeleton not used in the last 14 days, EXCEPT the game-trope frame "When the [game thing] …" / "When You …" and the school-chaos "ONCE … CAPS 🤣" frame.
- No two consecutive episodes share the same first 3 words or title frame. Line 1 never "Every night, my …". A NUMBER/TIME in the title is allowed.
- Lanes (≈70 % exploit / 30 % experiment):
  1) GAME-TROPE (exploit, 1 in 2): "When [the game's X] …", permanent white top card (top third, black bold text, `cards=[dict(at=0, until='END', …)]` as in perceptlab 012-spin-4 line 68), own characters (Sir Bun, lantern guide, slime shopkeeper, tiny slime), 15–22 s, punchline last, loop to frame 0. Prefer BOSS / SAVE / RESPAWN / LEVEL-UP / INVENTORY tropes, SOLO player (no co-op partner), every gag our own. UNIVERSAL PAIN only (22.12.): the trope must be something nearly every player has suffered (level scaling 849 early vs dummy boss 379).
  2) SCHOOL CHAOS (exploit, 1 in 2; sneeze 1,499, hamster 984 in < 1 day): a tiny classroom action escalates 3 times to an absurd scale, cosy twist. Title with exactly 2 CAPS words + 🤣 ("… ONCE. … EVACUATED. 🤣 #shorts" style), ≤ 60 chars. Frame 0: kid's face huge + ONE caption phrase with one coloured keyword. 18–25 s, max ~70 words.
  3) RULE STORY: PAUSED until 31.12. OBJECT MYSTERY: PAUSED until 27.12. CHAOS "He [Verb] …": max 1 in 6 with a new skeleton.
- First frame: main character's face + the absurd object/event, one card 2–3 words. Game-trope: the top card IS the only text.
- Style: inked cartoon, bold outlines, 2–3 colours per scene, big expressions. Original stories only; no known characters/brands/games.
- Long thumbs: meta.json "thumb" 2–4 huge words ≠ title ("IT WAS ALIVE"), hl = 1 word, shot = face + object close-up.

## Queue
043-sold-key 3D (25.12.), 044-hoarded-potions 3D (26.12.), 045-bubble-gum 3D (26.12.), 046-invisible-wall 3D (27.12.), 047-marble-hallway (written). Next writer number = 048.
## Next 3 episodes
1. 048-speedrun-skip (written: 048-speedrun-skip) – UNCHANGED (GAME-TROPE #15, Zealot IdR5TnXwDGE pattern only; 3D Sir Bun + `set.dungeon`; for 30.12.): "When a Speedrunner Skips the Whole Dungeon by Jumping Into a Wall #shorts". Frame 0: Sir Bun walking backwards into a wall corner, hopping weirdly, card "TRUST ME". He clips through and lands directly in the boss room; the boss is still eating lunch, boss music not loaded (silence, then a tiny "ding"). Boss slowly puts down a sandwich. Loop. 15–20 s.
2. 049-goldfish-bus – UNCHANGED (SCHOOL CHAOS #7; 3D `set.classroom` + `prop.fish({color:'#ff8a2b'})` in an own glass bowl, later `.grow`; for 31.12.): "I Fed the Class Goldfish ONCE. Now It's the Size of a BUS. 🤣 #shorts". Frame 0: kid's huge calm face, one pinch of fish food already falling into the bowl; caption phrase "just ONE pinch". By 4 s the fish fills the bowl (glass cracks, water stays as a wobbling water-ball). Then the fish fills the classroom (desks floating), swims down the hallway, is bigger than the school bus; principal on the loudspeaker: "Whoever fed Bubbles… he still says he's hungry." Kid looks at the food box, then at the camera – loop. Cosy, no injury. 18–25 s, max ~70 words.
3. 050-save-after-boss – GAME-TROPE #16 (NEW, universal pain, SAVE trope; 3D Sir Bun + `set.dungeon` + own glowing save crystal via obj() with `mat(…, {glow})`; for 01.01.): "When the Save Point Is Right AFTER the Boss Who Killed You 12 Times #shorts". Frame 0: Sir Bun respawning far away at the dungeon entrance (`fx` flash), top card "ATTEMPT 13". Fast montage: long walk back, same traps, boss again – he finally wins with 1 HP, staggers through the door… and finds a shiny save crystal right behind it, plus a sign "CHECKPOINT ☺". Sir Bun stares at the camera; the crystal chimes. Loop to the respawn. Original gag, no Zealot gags. 15–20 s.
## Experiments
- (27.12.) No verdict changes. 045 bubble gum + 042 paper plane not distributed (0-VIEW). Competitor viralpoly confirms 3D kid-face frame 0 for school chaos.
- (26.12.) 3D GAME-TROPE: sold key 1,268 at ~1 day (> every 2D trope). 042 paper plane not distributed (0-VIEW). No lane changes.
- (25.12.) 042 paper plane (3) + 043 sold key 3D (0) not distributed so far → 0-VIEW RULE, no verdict.
- 3D: 043 sold key first (25.12.); verdict with all channels after 5 distributed 3D shorts.
- School chaos: 1,499 / 1,114 (< 1 day) / 1,007 → EXPLOIT 1 in 2. Never two in a row without a game-trope between them; every episode a NEW trigger object. Stop after 3 distributed below 500.
- Game-trope: EXPLOIT 1 in 2, solo universal-pain tropes only. Stop the lane after 3 DISTRIBUTED videos below 430 at 72 h (dummy boss 380 = STRIKE 1; level scaling 1,000).
- LINE-2 = FIRST THING GOES WRONG (from 042): target biggest drop at 4–5 s ≤ 4 points.
- 1 short/day: CONFIRMED. Keep.
- 0-VIEW RULE: an upload with < 20 views 24 h after its publish time counts as "not distributed" and is excluded from verdicts.
- STOPPED/PAUSED: co-op/partner gags (20.12.), object mystery (until 27.12.), rule story (until 31.12.), "He [Verb] the Cheapest…" skeleton, routine openers, message/riddle endings, own title skeleton reuse within 14 days (except the two exploit frames).
## Do not
- No horror/gore, no romance drama, no real brands/games/known characters, no Zealot characters/clips/gags (medic, princess wedding, fast travel, poison, Wall of Flesh, boss spawn, limbo, first hat, "I love you" boss, "decisions that matter", "YOU become the monster", creative mode, ranked teammates, intricate traps, cheesing the boss, can't-lose boss, side quests make the boss easy, two boss fights at once, game won't let you leave the quest, accidentally spawned optional boss, boss fight at your house, best friend as boss, random-jerk warlock, E-to-M rating, pacifist boss, living armor, dark-wizard favour, combo moves, crossovers), no viralpoly story (class vanishing before the teacher arrives), their low-poly characters or their caption "COMPLETELY CALM", no titles ending on a message, no routine openers, no captions over painted text, no copy of the owner's glowing-footprint or shadow rules, no new object-mystery episodes before 27.12.
