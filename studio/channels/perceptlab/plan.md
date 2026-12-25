# Plan 2026-12-25
Data (stats 25.12. 11:45 UTC; shorts ≥ 48 h, median ~1,050): STARE purple star 1,381 (2 days, 23 likes), candy cane 1,012, stairs (SEE-FIRST #3) 1,058, ferris spin 1,019. Revolving door spin (030) only 257 at ~1 day. Gift box (031) out today, 032 = first 3D CAMERA REVEAL (26.12.).
Verdict: STARE COLOUR rule stays permanent. Revolving door weak so far → 036 decision rule below (likely stare-apple). No other changes.
Competitors (25.12. scan, thumbnails looked at): Dramatic_science 5.0× / 4.9× / 4.1× "reverse the spin … using your brain" (wine glass of dots, glitch cube – black background, thin white serif text "LEVEL – HARD"), MindWarp 6.4× / 5.1× "STARE AT THE CENTER" op-art rings. Adopt the LEVEL tag pattern for spins (see 036).
## VISUAL RULES (owner 30.11.: "more motion") – EVERY new episode
- `punch=0.08` in EPISODE (zoom on every narration line) – EXCEPT spin/stare/op-art plates (camera must stay still there)
- A NEW image every 2–3 s (own plate stage or camera move per line); frame 0.4 s and frame 5 s must look clearly different.
- Main subject fills ≥ half the frame, close-up, bright, high contrast. No dark blobs, no muddy backgrounds, no small-item collages.
- Max ONE text element besides captions in the first 3 s; cards away from the caption zone.
- Render stills at 0.4 and 5 s before committing and Read them.
- Monetisation rule (owner 01.12.): every episode visibly own work (own story/selection/explanation), no invented numbers, sources in the description, no reused content from other channels.

## 3D-ENGINE (owner order 23.12.2026 "finde eine Lösung … entscheide selber" – the manager carries this section over UNCHANGED every day)
- STARE, SPIN and WHAT DID YOU SEE FIRST stay as they are (painted, moving): they already move from frame 0 and carry the channel (median ~1,080). Do not rebuild them in 3D; a shaded 3D object would even break the spin illusion.
- NEW 3D LANE "CAMERA REVEAL" (experiment, 1 in 4 until the verdict): an impossible figure that looks real from exactly one camera position; the camera moves and shows the trick, then returns (seamless loop). Folder with `scene.js` + `meta.json`; read `studio/engine3d/README.md`, copy `episodes/032-impossible-triangle`. 12–18 s, line 1 = "you", max 3 lines, own geometry and colours, no known artworks (no copy of Escher pictures).
  Next ideas: a staircase that always goes up, a square pillar whose mirror image is round, a hollow face mask that follows you (own neutral mask), dots that only form a heart from one spot.
- Test: `python studio/engine3d/film3d.py <folder> --work /tmp/ep --sheet --novoice` → Read `/tmp/ep/sheet.jpg`; the figure must be perfect in frame 0.
- Verdict: stats.md → "3D gegen 2D". After 5 distributed 3D shorts (≥ 72 h, about 02.01.2027): stayed ≥ 50 % or ≥ 8 points above the 2D median → permanent. Below the 2D median → name the second where people leave (retention.md) and change hook/pictures; do not drop the engine after single weak videos.
- YOUTUBE BUG: YouTube confirmed on 21.12.2026 that many Shorts got 0 views or a sudden drop (reports since 02.12.). Uploads from 02.–22.12. with < 20 views are NOT flops and never a reason to stop a lane.

## Rules
- Every short is a TEST the viewer does: line 1 = instruction or question to "you". Never open with a fact or a name.
- Something MOVES from frame 0. Static comparisons BANNED.
- Mix (21.12.): Stare Test 1 in 2, Spin Test (everyday real object) 1 in 4, "What Did You See First?" 1 in 4.
- STARE: 20–25 s, SOLID chunky filled subject in ONE saturated colour (no mostly black/white bodies, 23.12.) (≥ 60 % of the frame, no thin lines/outlines) glowing huge on black, slow pulse from frame 0, fixation dot in a colour that appears nowhere else in the picture (white on dark subjects), countdown 20→0 top, switch to white/blank, last line "Blink. Now look again." Title "Stare at This [Colour] [Subject] for 20 Seconds. Then Look at the White [emoji] #shorts" – the subject word changes every time (never reuse a subject).
- SPIN (everyday real object only): a bold black/white silhouette of a rotating object people know from home or the street, direction ambiguous (silhouette, no shading), 12–18 s, top card "SPIN TEST #N" (our wording, no "LEVEL"), voice line 1 "Make it spin the other way. Just with your mind.", silent loop after the second line. No camera punch. Title "Can You Make the [Object] Spin Backwards? Spin Test #N [emoji] #shorts".
- WHAT DID YOU SEE FIRST: 8–14 s, one own-drawn ambiguous figure, slow 2-colour pulse that alternately favours each reading, top card "WHAT DID YOU SEE FIRST? 👇", bottom "COMMENT A OR B", one voice line at 0 s, silent seamless loop (`tail`).
- Style: pure black, high-contrast neon/white, object large and centred. Fact (illusion name + year) only in the description, verified.
- Do NOT duplicate the v2 queue effects (Ames window, lilac chaser, motion-induced blindness, stepping feet, Shepard tone, static Necker flip, silhouette dancer).
- Never remake an own topic, plate or title skeleton within 30 days (spiral 1,276 → remake 88). Stare subjects used: flag, spiral, B&W picture, pulse rings, bulb, colour swap, heart, sun, moon, cat, tree, snowflake, candy cane, penguin, star, gift box. Spin objects used: windmill, fan, ferris wheel, revolving door, spinning top.

## Queue
030-spin-revolving-door public (24.12.), 031-stare-gift-box (25.12.), 032-impossible-triangle 3D (26.12.), 033-see-first-bird (27.12.), 034-spin-top (28.12.). Next writer number = 035.

## Next 3 episodes
1. 033-see-first-bird and 034-spin-top – DONE (written; do not write again).
2. 035-stare-lemon (written: episodes/035-stare-lemon) – STARE #17 (exploit, STARE COLOUR rule; for 29.12.): "Stare at This Yellow Lemon for 20 Seconds. Then Look at the White 🍋 #shorts" – one huge solid saturated yellow lemon (filled, ≥ 60 % of the frame, one small solid green leaf), fixation dot in RED on its centre, slow pulse from frame 0, countdown 20→0 → white → blue/violet lemon afterimage. Last line "Blink. Now look again." 20–25 s. Painted episode.py like 029-stare-star (stare plates keep the 2D path – camera must stay still).
3. 036 (for 30.12.): if the revolving door (030) has ≥ 400 views at 72 h → 036-spin-carousel "Can You Make the Merry-Go-Round Spin Backwards? Spin Test #9 🎠 #shorts" (bold black/white silhouette from slightly above, ambiguous rotation like 030/034, silent loop, top card "SPIN TEST #9" plus a small second line "LEVEL: HARD" – competitor Dramatic_science pattern), voice line 1 "Make it spin the other way. Just with your mind." 12–18 s. Otherwise → 036-stare-apple = STARE #18 "Stare at This Red Apple for 20 Seconds. Then Look at the White 🍎 #shorts" with the lemon rules (red apple, small green leaf, fixation dot WHITE-ringed black, afterimage cyan/green).
Idea bank: washing-machine drum (spin), purple umbrella / green frog (stare), CAMERA REVEAL #2 only after the 032 verdict.
## Experiments
- (25.12.) Spin: revolving door 257 at ~1 day = possible strike 1 (verdict 27.12., gate 400).
- STARE COLOUR rule: CONFIRMED 24.12. (star 1,315 vs penguin 437) → permanent.
- CAMERA REVEAL (NEW, 3D, 032 impossible triangle): verdict 72 h after publish; ≥ 1,000 views or stayed ≥ 50 % → 1 in 4, next one 036.
- Stare: PROVEN (solid subjects 1,001–1,477) → 1 in 2. SOLID rule PERMANENT (snowflake 446). STARE COLOUR rule NEW (penguin 355 at ~1 day; verdict 25.12.).
- Spin real-object: ferris 1,007 → 1 in 4; revolving door (030) and top (034) decide. Stop again after 3 spins below 400 at 72 h.
- What Did You See First?: 485 → 667 → 1,040 → PASSED, 1 in 4, prefer DIRECTION questions. If #4 ≥ 900 → 1 in 3.
- 0-VIEW RULE: an upload with < 20 views 24 h after its publish time counts as "not distributed" and is excluded from verdicts.
- STOPPED: own remakes within 30 days, spot-impossible, abstract spins, audio illusions, static comparisons, "Why can't you…" titles, thin/line-art stare subjects, black/white stare subjects.
## Do not
- No static comparisons, no slow openings, no explanations > 2 lines, no invented statistics, no gender claims ("men see X"), no real-person likeness, no copies of competitor visuals/wording (golden ball, wireframe box, dot-cloud wine glass/umbrella, dancer, "LEVEL - INTERMEDIATE/HARD", "TRUST YOUR EYES NOT BRAIN", "YOUR BRAIN IS SO POWERFUL", "Leave You Speechless", GoodBoyDaily screenshots, MindWarp tunnels – own geometry/colours only), no remakes of our own titles within 30 days.
