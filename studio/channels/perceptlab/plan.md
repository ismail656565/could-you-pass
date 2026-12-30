# Plan 2026-12-30
Data (stats 30.12. 12:11 UTC; shorts ≥ 48 h, median ~700): STARE purple star 1,425, gift box 1,091, candy cane 1,012; 035 stare lemon 570 at ~1 day; 034 spin top 692 at ~2 days (spin gate 400 passed early); 033 goose/hawk 117 at 72 h (see-first STRIKE 1); non-plan "Colors Never Stop Changing" 268.
Verdict: STARE = backbone (1 in 2), SPIN stays (039 washer confirmed), SEE-FIRST strike 1 (stairs 1,095 vs goose 117) – next see-first only after a clear stare/spin run. CAMERA REVEAL stays stopped.
Competitors (30.12. scan, thumbnails looked at): MindWarp 8.2×/5.4× "STARE AT THE CENTER" op-art, Dramatic_science 4.7×/4.6×/3.9× "reverse the spin" of one everyday object – exactly our two lanes; everyday objects (umbrella, washer) beat abstract shapes.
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
030-spin-revolving-door (24.12., strike 1), 031-stare-gift-box (25.12.), 032-impossible-triangle 3D (26.12.), 033-see-first-bird (27.12.), 034-spin-top (28.12.), 035-stare-lemon (29.12.), 036-stare-apple (30.12.), 037-see-first-bus (31.12.), 038-stare-frog (01.01., written). Next writer number = 039.
## Next 3 episodes
1. 038-stare-frog – UNCHANGED (STARE #19; for 01.01.): "Stare at This Green Frog for 20 Seconds. Then Look at the White 🐸 #shorts". One huge SOLID saturated green cartoon frog sitting front-on (≥ 60 % of the frame, chunky filled shapes, no outlines/thin lines, eyes as solid lighter-green bumps without black), fixation dot magenta (appears nowhere else) on its belly, slow pulse from frame 0, countdown 20→0 at the top, switch to white → magenta/pink frog afterimage. Last line "Blink. Now look again." 20–25 s. Painted episode.py like 029-stare-star (camera still, no punch). (written: episodes/038-stare-frog)
2. 039 (for 02.01.) – spin top 692 at ~2 days → WASHER (write it); rule kept only as a fallback: decided by the spin top (034) at 72 h on 31.12.: ≥ 400 → 039-spin-washer "Can You Make the Washing Machine Spin Backwards? Spin Test #9 🌀 #shorts" (bold black/white silhouette of a front-loader drum with one sock shape, ambiguous rotation like 034, top card "SPIN TEST #9", line 1 "Make it spin the other way. Just with your mind.", silent loop, 12–18 s). < 400 (= spin strike 2) → 039-stare-umbrella STARE #20 "Stare at This Purple Umbrella for 20 Seconds. Then Look at the White ☂️ #shorts" (solid purple open umbrella ≥ 60 %, yellow fixation dot, same stare rules). (written: episodes/039-spin-washer)
3. 040-stare-whale – STARE #21 (NEW, exploit; for 03.01.): "Stare at This Blue Whale for 20 Seconds. Then Look at the White 🐋 #shorts". One huge SOLID saturated blue cartoon whale seen from the side (≥ 60 % of the frame, chunky filled body, solid lighter-blue belly, no outlines, no black), fixation dot bright yellow on its side (appears nowhere else), slow pulse from frame 0, countdown 20→0 at the top, switch to white → yellow/orange whale afterimage. Last line "Blink. Now look again." 20–25 s. Painted episode.py like 029-stare-star. If 039 became the stare umbrella, keep 040 anyway (stare = backbone) but use a different dot colour than 039.
4. 041-stare-pig – STARE #22 (NEW, exploit; for 04.01.): "Stare at This Pink Pig for 20 Seconds. Then Look at the White 🐷 #shorts". One huge SOLID saturated pink cartoon pig seen front-on (≥ 60 % of the frame, chunky filled shapes, snout as a lighter pink disc, no outlines, no black), fixation dot bright cyan on its snout (appears nowhere else), slow pulse from frame 0, countdown 20→0 at the top, switch to white → green pig afterimage. Last line "Blink. Now look again." 20–25 s. Painted episode.py like 029-stare-star.
Idea bank: SEE-FIRST #6 only if 037 bus ≥ 900 at 72 h (goose 117 is a warning); CAMERA REVEAL: STOPPED 29.12. (triangle 408 at 72 h)
## Experiments
- (30.12.) Spin top 692 at ~2 days → 039 = spin washer (formal 72 h check 31.12. only cancels it if < 400). Goose 117 at 72 h = SEE-FIRST STRIKE 1; stop see-first after 2 more distributed below 400.
- (29.12.) CAMERA REVEAL FAILED (triangle 408 at 72 h, stayed 43.1 % < 50) → stopped. Spin top 634 at ~1 day → 039 washer expected. New 041 stare pig (stare = backbone).
- (28.12.) CAMERA REVEAL 406 at 2 days → expected FAIL on 29.12. (then no more 3D camera reveals). SEE-FIRST #4 goose 117 at ~1 day: if < 400 at 72 h = strike 1 for see-first; 3 strikes → stop the lane. Stare stays 1 in 2+ (040 whale).
- (27.12.) Spin revolving door 356 at 72 h = STRIKE 1. Spin top (034) decides 039 (washer vs stare umbrella). Stop spins after 3 below 400.
- (26.12.) Revolving door 349 at ~2 days = spin strike 1 expected (verdict 27.12.). SEE-FIRST #5 (037 bus, direction): if ≥ 900 at 72 h → 1 in 3.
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
