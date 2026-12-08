# Plan 2026-12-08
Data (median of shorts ≥ 48 h ~180): Smoky 1,015, Stigler 993, SWORD CAPTURES 667 (2 days), Panjandrum 519, Habakkuk 421, ONODA (order-quote hook) 299 in ~1 day, Mincemeat 293, Paradummies 100, Garbo 23. Wrong turn (PATH) and Cher Ami pigeon published today – no data yet.
Verdict: B "one person/tiny animal + absurd mismatch + number" confirmed again (Sword 667 = 3.7× median). Onoda's order-quote hook is above median on day 1 → quote title 018 goes ahead. Spy/deception stays stopped.
Competitors (08.12. scan, thumbnails): AAF CJo6tJvPy6Q 9.1× "The Paratrooper Who Played Dead on a Sainte-Mère-Église Steeple", -cDcILa4jBY 8.9× "The Army P-36 Pilot Who Fought Zeros in Purple Pajamas" = exactly our B pattern ("The [Role] Who [absurd detail]"); thumb = painted soldier figure, landmark behind, HUGE date "JUNE 1944" in the sky + small white caption "How did one". Forgotten Highlights xibBLbwT-0Q 10.7× two-age title (photo + paragraph text). AVC hCcdtM4Prps 24.5× first-person quote. Adopted: a big faded YEAR/date behind the figure in frame 0 (new card style, one variable on 020).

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

## Queue
015-wrong-turn + 017-tiny-animal (Cher Ami) uploaded 08.12., 016-christmas-truce (hold_until 2026-12-20), 018-one-more written. Next writer number = 019.

## Next 3 episodes
1. 019-two-ages – EXPERIMENT two-age title (Forgotten Highlights xibBLbwT-0Q 10.7×; own case): "[He/She] [Did Brave/Absurd Act] at [young age]. At [old age], [Payoff]. #shorts". Writer picks a verified WWII case with BOTH ages documented (2 sources, e.g. official medal/honour announcement + archive/newspaper), NOT the bomber-builder or any case those channels covered in the last 30 days; ideas to verify: a teen who lied about his age to enlist and was decorated, a codebreaker/code talker honoured decades later. Hook = the young act ("He was 16. He lied to get on the ship."); L2 = the number; last line = the late honour. Frame 0: young figure silhouette, white caption box with the age "AGE 16". (written: 019-two-ages – Calvin Graham)
2. 020-b-person – B exploit + frame-0 YEAR experiment (AAF CJo6tJvPy6Q): writer picks ONE person + ONE absurd detail with a number (non-violent outcome preferred: rescue, refusal, escape, odd clothing/tool), title "The [Role] Who [absurd detail] #shorts" or "He [did X] With [absurdly small thing]. #shorts". Frame 0 = painted figure (back view, no likeness) + landmark/threat huge + the YEAR huge and faded in the sky (e.g. a card "1944" at top, 40 % opacity) + white caption box 2–4 words. Not a story AAF/AVC/Forgotten Highlights used (paratrooper on the steeple, P-36 pajamas, Rolls-Royce, etc.).
3. 021-b-object – format A slot (absurd giant OBJECT, Panjandrum 519 / Habakkuk 421): "[Country] Built [absurd object]. [Payoff]. #shorts", an object no competitor covered (not Simple History's), 2 sources, frame 0 = the object huge.
Long 002-stigler: build by 15.12. (see LONG).

## Experiments
- B mismatch: CONFIRMED (Smoky 1,015, Stigler 993, Sword 667).
- Order-quote hook: Onoda 299 day 1 (verdict 10.12.). Quote title: 018. Two-age title: 019. Frame-0 YEAR card: 020. Each ≥ 180 after 72 h → keep in the B rotation.
- Tiny-animal mismatch: 017 Cher Ami → ≥ median → 1 in 5 permanently.
- E-CIN cinematic (Mincemeat 293): verdict 10.12. (≥ 300 = keep).
- PATH format (015 wrong turn): verdict 7 days after publish.
- STOPPED: deception/spy shorts without an object (Paradummies 100, Garbo 23), animal-soldier/weapon stories.

## Do not
- No glorifying violence, no gore, no real-person portraits, no swastikas/banned symbols, no animal-weapon stories, no copied AAF/AVC/Forgotten Highlights stories (Cub pistols, Zeppelin engine cut, wounded sergeant tommy gun, Air Force One Baghdad, P-47 point-blank, Ploesti, Carentan bayonet, Khe Sanh C-130, Rolls-Royce at 17, bomber builder honoured at 98), no Simple History objects, no backstory before the twist, no new deception/spy shorts.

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

