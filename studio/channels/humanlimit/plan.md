# Plan 2026-12-24
Data (stats 24.12. 11:53 UTC; shorts ≥ 48 h, median ~140): SOUNDS FAKE "Your Body Glows in the Dark" 779 (3 days, stayed 48.3 %) = best in 2 weeks; CARROT PATH 372 at 2 days; CHECK YOURSELF #1 floaters 32 at ~1 day. 030 finger wrinkles = first 3D short (out tonight, motion 15.6).
Verdict: SOUNDS FAKE gate PASSED (779 ≥ 430) → 1 in 2 from 034. CHECK YOURSELF #1 slow (32) – formal verdict after 030/031. PATH stays paused (carrot 372 is better than bee/chili but the gate was 3 weak).
Competitors (24.12. scan, thumbnails looked at): Morbidly Curious 88.4× octopus, 44.0× seahorse, 21.2× gender-changing fish, 16.8× bluegill – one impossible-sounding sentence + realistic close-up = exactly our SOUNDS FAKE lane (human body topics only, never their animals).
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
- HUMAN LIMIT look: the body in 3D. Examples `episodes/030-finger-wrinkles` (nerve, vessel, hand) and `episodes/031-goosebumps` (fur, animals, cut-away skin – best storytelling so far). Use `body.*` on `set.void()` (xray man, brain, heart, lungs, spine(.squeeze), headcut, nose(.flow), hand, fingertip, skin(.raise = goosebumps), vessel ride, nerve(.fire), eye …) plus one everyday scene with a person so it feels like "you".
- Frame 0 = one body part HUGE and doing the thing (goosebumps rise, discs get squeezed, one nostril closes). One yellow card ≤ 4 words.
- If a scene still looks wrong after 3 rounds: make a painted `episode.py` as before – a 2D short is better than no short.
- Verdict: stats.md → "3D gegen 2D". After 5 distributed 3D shorts (≥ 72 h, about 02.01.2027): stayed ≥ 50 % or ≥ 8 points above the 2D median → permanent. Below the 2D median → name the second where people leave (retention.md) and change hook/pictures; do not drop the engine after single weak videos.
- YOUTUBE BUG: YouTube confirmed on 21.12.2026 that many Shorts got 0 views or a sudden drop (reports since 02.12.). Uploads from 02.–22.12. with < 20 views are NOT flops and never a reason to stop a lane.

## Rules
- Mix (24.12.): SOUNDS FAKE BUT TRUE 1 in 2 (passed 779) (one sentence about YOUR body that sounds impossible but is true; title = that sentence + a 2nd short sentence, no PATH skeleton), CHECK YOURSELF until its verdict (031 last test), PATH PAUSED until 05.01., space max 1 in 6.
- CHECK YOURSELF FORMAT: a harmless thing EVERYONE has seen or felt on their own body, answer to "why does it do that?". Line 1 = what the viewer sees/feels now (≤ 10 words, "you/your"), line 2 = the twist that contradicts the obvious explanation (≤ 8 words). Then 3–4 lines of mechanism, each a new close-up. Only observing – never ask the viewer to do anything risky, press, hold breath or look at the sun. 22–30 s, max ~70 words.
- PATH FORMAT: line 1 = the thing enters/breaks off in YOUR body ("You swallow…", "A clot breaks off…"); then 5–7 lines, each a new STOP on the route with a new close-up (organ name card), a moving glowing dot/line along the route (engine `sprites`/path as in 012-clot-path); last line = where it ends up + one sourced number. Title: "[It Happens to You]. Here's Where It Goes. [emoji] #shorts". 30–40 s.
- SMALL→HUGE FORMAT (paused): line 1 = "Your [part] starts as / is the size of [tiny everyday thing]." Title "Your [Part] Starts [Tiny]. Then It [Grows/Stretches]. [emoji] #shorts".
- Line 1 = the body change to "you"; no name/age/date in lines 1–2. Line 2 = a worse change/number; visual change at ~4.5 s.
- First frame: ONE body part huge, glowing translucent on near-black/navy (X-ray/thermal colours), one YELLOW card at the top (y 0.13, ≤ 4 words).
- End with the real study/number; safety line in the description. All facts 2 sources (NIH/NHS/NASA/Cleveland Clinic/Mayo level). Myths get "Myth:" / "Fact:" only with sources.

## Queue
029-eye-floaters public (23.12.), 030-finger-wrinkles 3D (24.12.), 031-goosebumps 3D (25.12.), 032-taller-morning (26.12.). 033-nasal-cycle (27.12.). Next writer number = 034.

## Next 3 episodes
1. 032-taller-morning, 033-nasal-cycle – DONE (written; do not write again).
2. 034-cant-tickle – SOUNDS FAKE BUT TRUE #4 (exploit; 3D `body.brain` + `body.hand`; for 28.12.): "You Can't Tickle Yourself. Your Brain Sees It Coming. 🧠 #shorts" – line 1 "Try to tickle yourself. Nothing happens." line 2 "Your brain cancels it before you feel it." Then: when you move, the brain (cerebellum) predicts the touch your own hand will make and dampens the feeling; a touch from someone else cannot be predicted, so it tickles; in experiments, a robot that added a short delay to people's own movement made self-tickling feel more ticklish (Blakemore, Wolpert & Frith 1998/2000 – verify 2 sources: PubMed + UCL/Scientific American/BBC Science Focus). Frame 0: a huge 3D hand with a feather sweeping over a sole/palm, a glowing brain above it with a red "CANCEL" pulse, yellow card "NO TICKLE". 22–30 s. Line 1 is NOT a dare – harmless, but keep it as an observation ("You can't…"), never "do this now".
3. 035-upside-down-eye – SOUNDS FAKE BUT TRUE #5 (exploit; 3D `body.eye` + `body.brain`; for 29.12.): "Your Eyes See Everything Upside Down. Your Brain Flips It. 👁️ #shorts" – line 1 "Everything you see lands upside down in your eye." line 2 "Your brain turns it the right way." Then: the lens bends light so the image on the retina is inverted (like a camera obscura); the brain interprets the signals so the world looks upright; in classic experiments people wearing image-flipping goggles adapted over days (Stratton 1890s – only if 2 sources state it). Sources: 2 of NEI/NIH, Britannica, a university optics page. Frame 0: a giant 3D eye with a tree projected UPSIDE DOWN on the glowing retina, yellow card "UPSIDE DOWN". Observing only. 22–30 s.
Idea bank (SOUNDS FAKE, verify 2 sources): your stomach lining renews itself every few days.

## Experiments
- SOUNDS FAKE BUT TRUE: PASSED 24.12. (body glow 779 ≥ 430) → 1 in 2 from 034; stop after 3 distributed below 150 at 72 h.
- SOUNDS FAKE BUT TRUE: body glow 415 at ~2 days → 1 in 3 from 032 (formal gate ≥ 430 at 72 h on 24.12.; if it ends < 300 back to 1 in 4).
- CHECK YOURSELF (029–031): verdict 72 h each; avg ≥ 300 → 1 in 2; all 3 < 150 → the manager reviews the channel concept with the owner.
- PATH: 3 weak in a row (27 / 112 / 127) → PAUSED until 05.01. (clot 1,293 stays the reference).
- Becomes part of you: STOPPED. Small→huge: PAUSED (stomach 970 stays the reference).
- 0-VIEW RULE: an upload with < 20 views 24 h after its publish time counts as "not distributed" and is excluded from verdicts.
- STOPPED: part of you, role reversal, human vs animal, morbid you, outside-in PATH routes, third-person case titles, reassuring second sentences, timelines without 2 sources, space > 1 in 6, slow colour/time-lapse processes (bruise 203).
## Do not
- No PATH title skeleton ("You … Here's Where … Goes") in 029–031.
- No challenges/dares, no gore, no real faces, no medical advice, no ages/names/dates in hooks, no reassuring payoffs, no copied Morbidly Curious/TED-Ed/I Found Out topics (anglerfish, hagfish, octopus poison, tongue louse, seahorse, whale fall, prey 4x, chimp strength 1.35×, bluegill, gender-changing fish, cuttlefish, ray dropping babies), no diet/fasting/hydration/caffeine-dose advice, no remakes of own titles within 30 days (stomach stretch 11.12., water PATH 13.12., skeleton 28.11.).
