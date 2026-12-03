# Plan 2026-12-03
Data (median ~105, cold channel): Stigler (B, moral shock) 975 (plateau, +10 in a day) = record; NEW Smoky "The 4-Pound Dog Who Saved Soldiers 3 Days of Digging" 665 after 1 day (2nd best start ever); Panjandrum (A) 518, Habakkuk (A) 421, piper 168, rubber tanks 105, Wojtek 78, bats 61, pigeons 39. Paradummies (02.12.) and Mincemeat (03.12.) still at 0 in the live count – too young.
Verdict: B "absurd mismatch" confirmed twice (Stigler 975, Smoky 665). Smoky shows animals work ONLY when framed as tiny-vs-huge mismatch with a number ("4-pound dog … 3 days") – the old "animal soldier" stories (Wojtek, bats, pigeons) stay stopped.
Competitors (03.12. scan): AAF 9oQiqdHX4yU (22.5×) pistols vs. plane – mismatch confirmed again; AVC 307B3AuXUNg (17.7×) threat-quote hook; AVC hCcdtM4Prps / Ktnl413gPxA = real veterans' faces/interviews (not reproducible, not adopted).

## VISUAL RULES (owner 30.11.: "more motion") – EVERY new episode
- `punch=0.08` in EPISODE (zoom on every narration line) – always (painted episodes)
- A NEW image every 2–3 s (own plate stage or camera move per line); frame 0.4 s and frame 5 s must look clearly different.
- Main subject fills ≥ half the frame, close-up, bright, high contrast. No dark blobs, no muddy backgrounds, no small-item collages.
- Max ONE text element besides captions in the first 3 s; cards away from the caption zone.
- Render stills at 0.4 and 5 s before committing and Read them.
- Monetisation rule (owner 01.12.): every episode visibly own work (own story/selection/explanation), no invented numbers, sources in the description, no reused content from other channels.

## Rules
- Weight: format B "One Man, One Unbelievable Act" 5 of 7, format A (absurd giant objects/deceptions) 2 of 7. NO animal heroes.
  B) Title "The [Role] Who [Moral shock / absurd mismatch] #shorts" ("The German Ace Who Spared a Dying Enemy Bomber") or "He [did X] With [absurdly small thing]." First frame = painted figure (back view, no likeness) + the threat/object big + white lower-third card 2–4 words.
  A) "[Country] [did absurd thing]. [Payoff]. #shorts"; first frame = the absurd object huge.
- Hook (< 2.5 s) = the act itself OR (new 02.12., AVC pattern) a 3–6-word threat/order quote ("“Shoot them down.” He didn't."). Line 2 = craziest detail/number. NO names/dates/backstory in lines 1–3.
- Length 25–40 s, max ~85 words, stamp at the twist ("SPARED", "IT WORKED").
- Every fact verified with 2 sources; personal accounts as "he later said". No glorified violence.

## Queue
011-mincemeat (A, CINEMATIC – E-CIN), 012-garbo (B), 013-sword-captures (B mismatch, written).

## Next 3 episodes
1. 014-wrong-turn – PATH format (engine `sprites`, see film.py header): "The Wrong Turn That Started World War I. #shorts". Hook: "This car took one wrong turn." L2: "The driver stopped to reverse – right next to the one man with a gun." Sarajevo 28 June 1914 (2 sources). Sprite = open car from above on a painted city map; stamp "WRONG TURN". No likenesses. Why: PATH experiment.
2. 015-onoda – B ABSURD MISMATCH + THREAT/ORDER hook variant (one variable): "He Kept Fighting World War II for 29 Years. Nobody Told Him. #shorts". Hook (order quote): "“Never surrender.” He obeyed – for 29 years." L2: "He only stopped when his old commander flew in to order it." Facts (2 sources, Britannica + Smithsonian/BBC): Hiroo Onoda, Lubang, leaflets dismissed as tricks; one factual line that people on the island were killed in those years (no glorifying). Painted jungle + rusting rifle + calendar counter "YEAR {n}", stamp "29 YEARS". No portrait.
3. 016-christmas-truce – B SEASONAL – must publish 20–24 Dec (writer: place it in the queue so it lands in that window; write it now and add the file episodes/016-christmas-truce/hold_until containing "2026-12-20" – produce.py (new 03.12.) skips it until 19.12., later episodes go out first): "Enemies Stopped the War to Play Football. On Christmas. #shorts". Hook: "On Christmas Eve 1914, the shooting just… stopped." L2: "By morning, enemies were swapping gifts in no man's land." Facts (2 sources, IWM): unofficial, parts of the Western Front; football "reportedly". Stamp "TRUCE".
Next free slot after these: 017 = B mismatch with a small ANIMAL + number (Smoky pattern), writer picks a verified, non-weapon case (e.g. a messenger/rescue animal), title "The [Tiny Animal] Who [Huge Result]. #shorts".

## LONG (triggered by Stigler, now 965)
- longs/002-stigler – CINEMATIC 16:9, 3–5 min (studio/cinematic.py): "The Enemy Pilot Who Let Them Live" (Charlie Brown's B-17 "Ye Olde Pub", 20 Dec 1943, Franz Stigler escorted it out; they met again in 1990 – verify 2 sources). meta.json "thumb": {"text": "HE LET THEM LIVE", "hl": "LIVE", "side": "left", "shot": <bomber close-up index>}. Publish around 20 Dec (anniversary); if Stigler short passes 1,500 before 10 Dec → publish as soon as ready.

## Experiments
- B moral-shock/mismatch: CONFIRMED (Stigler 975, Smoky 665). Threat-quote hook variant: test in 015 (one variable).
- Tiny-animal mismatch (Smoky): 665 day 1 → one more (017); ≥ median twice → back in rotation 1 in 5.
- E-CIN cinematic (011-mincemeat): verdict 10.12. (≥ 300 = keep).
- PATH format (014): verdict 7 days after publish.
- Format A: absurd giant objects/deceptions only; paradummies verdict 05.12.
- STOPPED: animal-soldier/weapon stories (Wojtek 78, bats 61, pigeons 39).

## Do not
- No glorifying violence, no gore, no real-person portraits, no swastikas/banned symbols, no animal-weapon stories, no copied AAF/AVC/Forgotten Highlights stories (Cub pistols, Air Force One Baghdad, P-47 point-blank, Ploesti, Carentan bayonet, etc.), no Simple History objects, no backstory before the twist.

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
