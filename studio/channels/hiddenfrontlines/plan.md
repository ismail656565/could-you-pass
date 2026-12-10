# Plan 2026-12-10
Data (shorts ≥ 48 h, median ~180): Smoky 1,015, Stigler 993, Sword 686, Panjandrum 519, Onoda order-quote 472, WRONG TURN (PATH) 330 at 2 days, Mincemeat 293; Cher Ami tiny animal 288 in ~24 h; Doss quote title 7 in 1 h (public 10.12. 18:30); Calvin Graham two-ages scheduled.
Verdict: B "one person/tiny animal + absurd mismatch + number" stays the engine. PATH 330 ≥ 180 → PASSED (1 in 7 stays). Tiny animal 288 ≥ 180 → PASSED → 1 in 5. Spy/deception stays stopped.
Competitors (10.12. scan, thumbnails only): AAF CJo6tJvPy6Q 10.4× "The Paratrooper Who Played Dead on a Sainte-Mère-Église Steeple" + RgNENvdZ0Uc 5.4× "The Army Gunner Who Played Dead Twice" = SURVIVAL-AGAINST-THE-ODDS pattern (one man, one impossible survival, huge faded "JUNE 1944" year behind the figure); AVC first-person titles 10.3×/8.2× (n3iBw5_2wrc 14.2× is a kill story → not usable). Adopted: 022 survival B (own story) with the YEAR card.

## VISUAL RULES (owner 30.11.: "more motion") – EVERY new episode
- `punch=0.08` in EPISODE (zoom on every narration line) – always (painted episodes)
- A NEW image every 2–3 s (own plate stage or camera move per line); frame 0.4 s and frame 5 s must look clearly different.
- Main subject fills ≥ half the frame, close-up, bright, high contrast. No dark blobs, no muddy backgrounds, no small-item collages.
- Max ONE text element besides captions in the first 3 s; cards away from the caption zone.
- Render stills at 0.4 and 5 s before committing and Read them.
- Monetisation rule (owner 01.12.): every episode visibly own work (own story/selection/explanation), no invented numbers, sources in the description, no reused content from other channels.

## Rules
- Weight: format B "One Man (or tiny animal), One Unbelievable Act" 5 of 7 (exploit), format A (absurd giant OBJECT only) 1 of 7, PATH/map experiment 1 of 7.
  B) Title "The [Role] Who [Moral shock / absurd mismatch] #shorts" or "He [did X] With [absurdly small thing]. #shorts". First frame = painted figure (back view, no likeness) + the threat/object huge + white rounded caption card 2–4 words mid-frame (AAF pattern, our own wording).
  A) "[Country] Built [absurd giant object]. [Payoff]. #shorts"; first frame = the object huge.
- Hook (< 2.5 s) = the act itself OR a 3–6-word threat/order quote. Line 2 = craziest detail/number. NO names/dates/backstory in lines 1–3.
- Length 25–40 s, max ~85 words, stamp at the twist ("SPARED", "IT WORKED").
- Every fact verified with 2 sources; personal accounts as "he later said". No glorified violence.
- NEW (AVC pattern): caption cards on frame 0 = YELLOW highlighter box with black bold text (2–5 words), not white, for B episodes from 020 on (one variable vs. 017/018 white box).

## Queue
017 Cher Ami public 09.12., 018-one-more (Doss) public 10.12., 019-two-ages (Calvin Graham) uploaded (scheduled), 020-two-bombs written, 016-christmas-truce (hold_until 2026-12-20). Next writer number = 021.

## Next 3 episodes
1. 021-b-object (written: 021-flying-tank) – format A slot: "[Country] Built [absurd object]. [Payoff]. #shorts", an object no competitor covered (not Simple History's), 2 sources, frame 0 = object huge.
2. 022-no-parachute – B SURVIVAL (AAF played-dead pattern, own story): "He Fell 18,000 Feet With No Parachute. He Walked Away. #shorts" – RAF tail gunner Nicholas Alkemade, March 1944: his Lancaster burned, his parachute burned, he jumped; pine trees and deep snow broke the fall. Writer verifies height, injuries and what happened next (captured, Germans first doubted him, then confirmed via the burnt harness) with 2 sources (IWM/RAF Museum/BBC level); "he later said" for his own account. Hook = the act ("His parachute was on fire. He jumped anyway."), line 2 = the height. Frame 0: painted airman back view falling past a burning bomber, "MARCH 1944" huge and faded (40 %) in the sky, yellow box "NO PARACHUTE". Stamp "HE LIVED" at the twist. 25–35 s.
3. 023 – quote-B only if 018 Doss ≥ 180 after 72 h (on-record first-person quote, yellow box), else TINY ANIMAL #2 (passed): one animal + one absurd job + one number, not Smoky/Cher Ami/Wojtek/war-pigeon-missiles, 2 sources, non-violent outcome.
Long 002-stigler: build by 15.12. (format "Cinematic" long, 3–5 min, meta.json "thumb" {"text": "HE LET THEM LIVE", "hl": "LIVE", "side": "left", "shot": <closeup of the two planes>}).

## Experiments
- B mismatch: CONFIRMED. Order-quote hook: PASSED. PATH (wrong turn 330): PASSED → 1 in 7. Tiny animal (Cher Ami 288): PASSED → 1 in 5.
- Quote title 018 / two-age 019 / YEAR card + yellow box 020: each ≥ 180 after 72 h → keep in B rotation.
- Survival B (022): verdict 72 h after publish (≥ 180 → survival stories join B).
- 0-VIEW RULE: an upload with < 20 views after 24 h counts as "not distributed" and is excluded from verdicts.
- STOPPED: deception/spy without object, animal-weapon stories.

## Do not
- No glorifying violence, no kill counts in titles, no gore, no real-person portraits, no swastikas, no animal-weapon stories, no copied AAF/AVC/Forgotten Highlights stories (JFK, Oswald/Tippit, farm boy .50 cal, steeple paratrooper, P-36 pajamas, German 88 rifle grenade, Sugar Loaf crater, Brécourt Manor, Rolls-Royce at 17, bomber builder at 98, steeple/played-dead gunner, hand-to-hand kill, "cower in a ditch"), no Simple History objects, no backstory before the twist, no new spy shorts.

## 2026-11-30 – Format "Cinematic" (owner: shorts AND longs)
- Engine: studio/cinematic.py + studio/vendor/cinematic (MIT). Investigator board: map, reconstructed documents (RECREATION), stamps, routes, one camera move, highlighter captions.
- Short = `episodes/NNN-slug/cinematic/` (script.json, scene.py, map.json, assets/prep/map_*.json) + `meta.json`. 1080x1920, ~30 s.
- Long = `longs/NNN-slug/cinematic/` + `meta.json` (+ "thumb"), 1920x1080, 3–5 min, runs via longform.py at long_time.

## SWIPE 01.12. – military-history competitors (owner-reviewed, corrected)
Data: 303 public videos from 6 channels (The Operations Room, Simple History, Kings and Generals, Dark Docs, Yarnhub, Mark Felton – last 30 uploads only). Shorts and longs measured against each channel's own median; Yarnhub trailers and K&G members-only removed; Dark Docs Shorts skipped (only 3).
- Top 5 (all Shorts): Operations Room "The atomic bombing of Hiroshima" 556× (LVFfg4Zmx-k), "Battle of Nasiriyah" 208× (UEgNCPTIGYs); Simple History "Rifle with a built-in bottle opener?" 36× (olbjFEt4flU), "An AK-47 M16 hybrid" 25× (H1jn5LPXiKQ), "Panzer Maus: outrun by a jogging soldier" 23× (sEDXmBPyxyA). Long-form is flat (best 7.6×, Dark Docs) → outliers are Shorts only.
- Pattern: ONE object or ONE moment + ONE surprising detail, named in the title and shown in the first seconds – no topic overviews. Matches our own format A data (Panjandrum ~518, Habakkuk ~421).
- Use: strengthens format A (absurd object + one detail) inside its 2-of-7 share. Does NOT change the weighting – format B stays main (Stigler 577).
- Own objects only: never Simple History's objects (bottle-opener rifle, AK/M16 hybrid, Panzer Maus) – see "Do not". Pick an object no competitor has covered, verify with 2 sources.
- Not copied: Operations Room real-time battle maps (too costly; Hiroshima too sensitive), Yarnhub-style 3D films, Kings and Generals ancient "Why did Rome…" (off-niche for this channel).
- Production: studio engine (episode.py, painted plates), not cartoon-audio-short.
