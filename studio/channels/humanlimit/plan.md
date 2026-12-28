# Plan 2026-12-28
Data (stats 28.12. 13:37 UTC; 2D shorts ≥ 48 h, median ~140): 3D SOUNDS FAKE/MYTH-FLIP = 6–8× the median: 031 goosebumps 1,181 (stayed 58.9 %), 030 wrinkles 1,090 (stayed 53.2 %), 032 taller 1,000 at 2 days, 033 nasal cycle 904 at ~1 day. 034 can't tickle out today.
Verdict: no changes – every new short 3D SOUNDS FAKE (1 in 2+) or MYTH-FLIP (1 in 3). 4 of 4 distributed 3D shorts ≥ 900.
Competitors (28.12. scan): Morbidly Curious 95× octopus / 49× seahorse / 22.5× fish (sea animals – banned here), I Found Out 8.4× chimp strength (banned). Pattern kept: one short impossible-sounding sentence + 3D close-up from frame 0.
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
- Mix (24.12.): SOUNDS FAKE BUT TRUE 1 in 2 (passed 779) (one sentence about YOUR body that sounds impossible but is true; title = that sentence + a 2nd short sentence, no PATH skeleton), every new short 3D SOUNDS FAKE or MYTH-FLIP (26.12.; CHECK YOURSELF ended), PATH PAUSED until 05.01., space max 1 in 6.
- CHECK YOURSELF FORMAT: a harmless thing EVERYONE has seen or felt on their own body, answer to "why does it do that?". Line 1 = what the viewer sees/feels now (≤ 10 words, "you/your"), line 2 = the twist that contradicts the obvious explanation (≤ 8 words). Then 3–4 lines of mechanism, each a new close-up. Only observing – never ask the viewer to do anything risky, press, hold breath or look at the sun. 22–30 s, max ~70 words.
- PATH FORMAT: line 1 = the thing enters/breaks off in YOUR body ("You swallow…", "A clot breaks off…"); then 5–7 lines, each a new STOP on the route with a new close-up (organ name card), a moving glowing dot/line along the route (engine `sprites`/path as in 012-clot-path); last line = where it ends up + one sourced number. Title: "[It Happens to You]. Here's Where It Goes. [emoji] #shorts". 30–40 s.
- SMALL→HUGE FORMAT (paused): line 1 = "Your [part] starts as / is the size of [tiny everyday thing]." Title "Your [Part] Starts [Tiny]. Then It [Grows/Stretches]. [emoji] #shorts".
- Line 1 = the body change to "you"; no name/age/date in lines 1–2. Line 2 = a worse change/number; visual change at ~4.5 s.
- First frame: ONE body part huge, glowing translucent on near-black/navy (X-ray/thermal colours), one YELLOW card at the top (y 0.13, ≤ 4 words).
- End with the real study/number; safety line in the description. All facts 2 sources (NIH/NHS/NASA/Cleveland Clinic/Mayo level). Myths get "Myth:" / "Fact:" only with sources.

## Queue
032-taller-morning 3D (26.12.), 033-nasal-cycle (27.12.), 034-cant-tickle (28.12.), 035-upside-down-eye (29.12.), 036-knuckle-crack (30.12., written). Next writer number = 037.
## Next 3 episodes
1. 037-stomach-acid – UNCHANGED (SOUNDS FAKE, 3D `body.stomach({glass:true})` + `prop.bubble` + `prop.coin`; for 31.12.): "Your Stomach Acid Can Dissolve Metal. Your Stomach Survives It Daily. 🧪 #shorts" – line 1 "Your stomach is full of acid strong enough to eat metal." line 2 "So why doesn't it digest itself?" Hydrochloric acid, pH about 1–2 (sources' range); thick mucus layer with bicarbonate coats the wall; lining cells replaced every few days (days ONLY if 2 sources agree). Sources: NCBI StatPearls "Physiology, Gastric" + Cleveland Clinic or Harvard Health; "dissolve metal" only as the sources support it – otherwise line 1 compares with lemon juice by pH. Frame 0: huge glowing green glass stomach, a coin fizzing and shrinking inside, yellow card "ACID INSIDE". "Never swallow coins" in the description. 22–30 s. (written: episodes/037-stomach-acid)
2. 038-tooth-enamel – UNCHANGED (SOUNDS FAKE; 3D `body.tooth` huge on `set.void`, own hammer prop via obj(); for 01.01.): "Your Teeth Are Harder Than Bone. But They Can't Heal Themselves. 🦷 #shorts" – line 1 "The hardest thing in your body is in your mouth." line 2 "And it can never grow back." Facts (verify 2 sources: NIDCR or NCBI StatPearls + Cleveland Clinic "Tooth Enamel"): enamel is the hardest substance in the human body (mostly mineral – sources' figure); no living cells, so the body cannot regrow it (unlike bone, which heals); dentin underneath is softer. Frame 0: giant glowing white tooth, a steel hammer bouncing off it with a spark, yellow card "HARDER THAN BONE"; then a crack appears and stays, next to a bone that knits itself back together. No dental-product advice; description "Science story, not medical advice". 22–30 s.
3. 039-brain-no-pain – MYTH-FLIP (NEW; 3D `body.brain` + `body.headcut`, nerve glow via `body.nerve` .fire; for 02.01.): "Your Brain Can't Feel Pain. Your Headache Comes From Around It. 🧠 #shorts" – line 1 "Your brain cannot feel pain. Not even a cut." line 2 "So where does a headache come from?" Facts (verify 2 sources: Cleveland Clinic "Headaches" / Johns Hopkins or NCBI StatPearls + a university/NHS page on awake brain surgery): brain tissue has no pain receptors (nociceptors); that is why some brain operations are done while the patient is awake; headache pain comes from pain-sensing structures around it – meninges, blood vessels, nerves and muscles of head and neck (list only what the sources list). Frame 0: huge glowing glass brain with a tiny probe touching it – nothing lights up, yellow card "FEELS NOTHING"; then the wrapping layers and vessels around it flash red. Observing only, no medical advice; description "Science story, not medical advice. See a doctor for severe headaches." 22–30 s.
## Experiments
- (28.12.) 4/4 distributed 3D shorts ≥ 900 (stayed 53–59 %). No lane changes; 039 brain = MYTH-FLIP #3.
- (27.12.) MYTH-FLIP PASSED (wrinkles 1,087 at 72 h) → 1 in 3. 3D SOUNDS FAKE stays 1 in 2+.
- (26.12.) 3D SOUNDS FAKE: goosebumps 1,175 + wrinkles 1,064 vs 2D median ~140 → every new short 3D SOUNDS FAKE/MYTH-FLIP. CHECK YOURSELF: ENDED (floaters 129) – no new episodes under that label.
- (25.12.) MYTH-FLIP title (030 wrinkles 1,001 at ~1 day) → 036 tests it again; ≥ 500 at 72 h → 1 in 3.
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
