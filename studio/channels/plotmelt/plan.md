# Plan 2026-12-23
Data (stats 23.12. 11:46 UTC; distributed shorts ≥ 48 h, median ~870): SCHOOL CHAOS sneeze 1,499, SNOWBALL 1,114 at ~1 day, HAMSTER 1,007 → school chaos 3 for 3 above 1,000. Game-trope: LEVEL SCALING 1,000 (2 days), save point 1,044, slime 959, loading tip 874, loot drops 710, dummy boss 380 (strike 1). Patch nerf (041) publishes 23.12. 20:30, paper plane (042) is scheduled.
Verdict: school chaos is the channel's best lane (avg ~1,200) → stays 1 in 2 and is never skipped; universal-pain game-tropes confirmed by level scaling 1,000 → stay 1 in 2. No experiment changes.
Competitors (23.12. scan, thumbnails looked at): viralpoly 11.7× "The Entire Class VANISHED Before He ARRIVED 🤣" (calm big face, one caption phrase) = school chaos confirmed a 3rd time; Zealot 3.3× puzzle boss, 3.2× two boss fights, 3.1× "the game doesn't let you leave", 2.8× "accidentally spawn the optional boss" (all universal-pain tropes). Adopted: nothing new – the pattern already is our rule; 046 escort is our own universal-pain trope.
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
040-snowball-blizzard public (1,114), 041-patch-nerf (23.12.), 042-paper-plane (24.12.), 043-sold-key written in 3D (25.12.). Next writer number = 044.

## Next 3 episodes
1. (written: 044-hoarded-potions) 044-hoarded-potions – GAME-TROPE #13 (competitor pattern "player's own preparation", Zealot RItwJT-PH5k = pattern only, own gag; for 26.12.): "When You Saved Every Potion for the Final Boss #shorts". Beat 1: Sir Bun's bulging backpack, card "POTIONS: 0 USED", flashes of 1 HP. Beat 2: boss arena – he opens the backpack: 999 glowing potions bury the arena. Beat 3: the boss is stuck under the pile, only its eyes visible. Beat 4: Sir Bun, still at 1 HP, sips ONE potion: "Worth it." Loop. Permanent white top card = title text. 15–20 s.
2. 045-bubble-gum – SCHOOL CHAOS #5 (exploit, new trigger object; for 27.12.): "I Blew ONE Bubble in Class. Now the School Is FLOATING. 🤣 #shorts". Beat 1: kid's huge face, cheeks puffed, ONE pink bubble growing; caption phrase "just ONE bubble". Beat 2 (by 4 s): the bubble lifts his desk off the floor. Beat 3: it fills the classroom, the teacher floats past the blackboard still writing; the whole school drifts up through the roof like a balloon over the town. Beat 4: the principal on the loudspeaker: "Whoever has the gum… please don't pop it." Beat 5: the kid looks at a pencil, then at the camera – loop to frame 0. No danger/injury shown, cosy tone. 18–25 s, max ~70 words. Frame 0: face + bubble + ONE caption phrase with one coloured keyword.
3. 046-escort-npc – GAME-TROPE #14 (exploit, universal pain: escort missions; for 28.12.): "When the Character You Escort Walks Slower Than a Snail #shorts". Beat 1: Sir Bun waits at a castle gate, the lantern guide (escort target) shuffles one tiny step, card "ESCORT: 2%". Beat 2 (first thing wrong, by 4 s): a snail overtakes the lantern guide. Beat 3: Sir Bun starts walking, the guide instantly stops and lights a campfire to "rest". Beat 4: Sir Bun carries the guide on his back; the guide says "Wait. I forgot my hat." and points back at the start. Loop. Permanent white top card = title text. 15–20 s. Own characters only.
Idea bank (school chaos, new trigger objects only): one sneeze/hamster/snowball/paper plane/bubble are USED; next: one dropped marble, one lost glitter jar, one science-fair volcano. Game-trope universal pain: invisible wall, unskippable cutscene, inventory full.

## Experiments
- School chaos: 1,499 / 1,114 (< 1 day) / 1,007 → EXPLOIT 1 in 2. Never two in a row without a game-trope between them; every episode a NEW trigger object. Stop after 3 distributed below 500.
- Game-trope: EXPLOIT 1 in 2, solo universal-pain tropes only. Stop the lane after 3 DISTRIBUTED videos below 430 at 72 h (dummy boss 380 = STRIKE 1; level scaling 1,000).
- LINE-2 = FIRST THING GOES WRONG (from 042): target biggest drop at 4–5 s ≤ 4 points.
- 1 short/day: CONFIRMED. Keep.
- 0-VIEW RULE: an upload with < 20 views 24 h after its publish time counts as "not distributed" and is excluded from verdicts.
- STOPPED/PAUSED: co-op/partner gags (20.12.), object mystery (until 27.12.), rule story (until 31.12.), "He [Verb] the Cheapest…" skeleton, routine openers, message/riddle endings, own title skeleton reuse within 14 days (except the two exploit frames).
## Do not
- No horror/gore, no romance drama, no real brands/games/known characters, no Zealot characters/clips/gags (medic, princess wedding, fast travel, poison, Wall of Flesh, boss spawn, limbo, first hat, "I love you" boss, "decisions that matter", "YOU become the monster", creative mode, ranked teammates, intricate traps, cheesing the boss, can't-lose boss, side quests make the boss easy, two boss fights at once, game won't let you leave the quest, accidentally spawned optional boss, boss fight at your house, best friend as boss, random-jerk warlock, E-to-M rating, pacifist boss, living armor, dark-wizard favour, combo moves, crossovers), no viralpoly story (class vanishing before the teacher arrives), their low-poly characters or their caption "COMPLETELY CALM", no titles ending on a message, no routine openers, no captions over painted text, no copy of the owner's glowing-footprint or shadow rules, no new object-mystery episodes before 27.12.
