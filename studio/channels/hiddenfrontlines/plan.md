# Plan 2026-12-04
Data (median ~170): Stigler (B moral shock) 985 and Smoky (B tiny-vs-huge) 980 = joint record, Panjandrum (A) 518, Habakkuk (A) 421, piper 169, rubber tanks 105, Wojtek 78, bats 61, pigeons 39. Paradummies (A) 24 after 12 h; Mincemeat (CINEMATIC) goes public 04.12., Garbo 05.12.
Verdict: B "one person/one animal + absurd mismatch with a number" = 2 of 2 near 1,000. Format A only works with a giant absurd OBJECT (Panjandrum, Habakkuk), not with deceptions without an object (paradummies weak start, verdict 06.12.).
Competitors (04.12. scan): AAF 9oQiqdHX4yU (17.8×, pistols vs. a plane) and BVxpJAr4jCc (14.0×, pilot cut his engine above a Zeppelin) = the mismatch pattern again, title "How a/The [Role] Who [Tiny act vs. huge threat]"; thumbnails: one aircraft/figure huge + a 2-word yellow-boxed caption. AVC wins with real veteran faces (not reproducible). Pattern adopted, stories not.

## VISUAL RULES (owner 30.11.: "more motion") – EVERY new episode
- `punch=0.08` in EPISODE (zoom on every narration line) – always (painted episodes)
- A NEW image every 2–3 s (own plate stage or camera move per line); frame 0.4 s and frame 5 s must look clearly different.
- Main subject fills ≥ half the frame, close-up, bright, high contrast. No dark blobs, no muddy backgrounds, no small-item collages.
- Max ONE text element besides captions in the first 3 s; cards away from the caption zone.
- Render stills at 0.4 and 5 s before committing and Read them.
- Monetisation rule (owner 01.12.): every episode visibly own work (own story/selection/explanation), no invented numbers, sources in the description, no reused content from other channels.

## Rules
- Weight: format B "One Man (or tiny animal), One Unbelievable Act" 5 of 7, format A (absurd giant OBJECT) 2 of 7.
  B) Title "The [Role] Who [Moral shock / absurd mismatch] #shorts" or "He [did X] With [absurdly small thing]. #shorts". First frame = painted figure (back view, no likeness) + the threat/object huge + white lower-third card 2–4 words.
  A) "[Country] Built [absurd giant object]. [Payoff]. #shorts"; first frame = the object huge.
- Hook (< 2.5 s) = the act itself OR a 3–6-word threat/order quote. Line 2 = craziest detail/number. NO names/dates/backstory in lines 1–3.
- Length 25–40 s, max ~85 words, stamp at the twist ("SPARED", "IT WORKED").
- Every fact verified with 2 sources; personal accounts as "he later said". No glorified violence.

## Queue
011-mincemeat (04.12.), 012-garbo (05.12.), 013-sword-captures (written). Next writer number = 014.

## Next 3 episodes
1. (written: 014-onoda) 014-onoda – B ABSURD MISMATCH + order-quote hook: "He Kept Fighting World War II for 29 Years. Nobody Told Him. #shorts". Hook: "“Never surrender.” He obeyed – for 29 years." L2: "He only stopped when his old commander flew in to order it." Facts (2 sources, Britannica + Smithsonian/BBC): Hiroo Onoda, Lubang, leaflets dismissed as tricks; one factual line that islanders were killed in those years (no glorifying). Painted jungle + rusting rifle + counter "YEAR {n}", stamp "29 YEARS". No portrait. Why: exploit B (moved up – strongest idea).
2. 015-wrong-turn – PATH experiment (engine `sprites`): "The Wrong Turn That Started World War I. #shorts". Hook: "This car took one wrong turn." L2: "The driver stopped to reverse – right next to the one man with a gun." Sarajevo 28 June 1914 (2 sources). Open car from above on a painted map; stamp "WRONG TURN". No likenesses.
3. 016-christmas-truce – B SEASONAL, file episodes/016-christmas-truce/hold_until = "2026-12-20": "Enemies Stopped the War to Play Football. On Christmas. #shorts". Hook: "On Christmas Eve 1914, the shooting just… stopped." L2: "By morning, enemies were swapping gifts in no man's land." Facts (IWM + 1): unofficial, parts of the Western Front; football "reportedly". Stamp "TRUCE".
Then 017 = B tiny-animal mismatch (Smoky 980 pattern): writer picks a verified non-weapon rescue/messenger animal case, "The [Tiny Animal] Who [Huge Result] #shorts".

## LONG (triggered by Stigler, now 985)
- longs/002-stigler – CINEMATIC 16:9, 3–5 min (studio/cinematic.py): "The Enemy Pilot Who Let Them Live" (Charlie Brown's B-17, 20 Dec 1943, Franz Stigler escorted it out; they met again in 1990 – verify 2 sources). meta.json "thumb": {"text": "HE LET THEM LIVE", "hl": "LIVE", "side": "left", "shot": <bomber close-up index>}. Publish around 20 Dec (anniversary). Not written yet – the next writer run with spare capacity builds it.

## Experiments
- B mismatch: CONFIRMED (Stigler 985, Smoky 980). Order-quote hook: 014.
- Tiny-animal mismatch: Smoky 980 → one more (017); ≥ median → 1 in 5.
- E-CIN cinematic (011-mincemeat): verdict 10.12. (≥ 300 = keep).
- PATH format (015): verdict 7 days after publish.
- Format A deceptions without an object: paradummies 24 at 12 h – verdict 06.12.; < 170 → A = giant objects only.
- STOPPED: animal-soldier/weapon stories (Wojtek, bats, pigeons).

## Do not
- No glorifying violence, no gore, no real-person portraits, no swastikas/banned symbols, no animal-weapon stories, no copied AAF/AVC/Forgotten Highlights stories (Cub pistols, Zeppelin engine cut, Air Force One Baghdad, P-47 point-blank, Ploesti, Carentan bayonet, Khe Sanh C-130), no Simple History objects, no backstory before the twist.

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

