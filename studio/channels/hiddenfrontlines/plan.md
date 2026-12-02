# Plan 2026-12-02
Data (median ~105, cold channel): Stigler "The German Ace Who Spared a Dying Enemy Bomber" (B, moral shock) 965 after 2 days = channel record (+388 since yesterday, still climbing); Panjandrum (A) 518, Habakkuk (A) 421, piper 167, rubber tanks 105, Wojtek 78, bats 61, pigeons 39. Smoky (01.12.) and paradummies (02.12.) too young.
Verdict: format B moral-shock/absurd-mismatch confirmed (1 hit = 9× median); animal heroes stay stopped. Long 002-stigler stays the priority long.
Competitors (02.12. scan): AAF 9oQiqdHX4yU (20.9×) pistols-vs-plane mismatch, thumb = real plane huge + painted words "MISS ME?!"; AVC 307B3AuXUNg (18.2×) threat quote as hook "He said: we're going to execute you" over a close face + yellow 1-line caption → our B hooks may open with a short THREAT/ORDER line (no real faces: painted back view). Forgotten Highlights holiday timing (12.2×) → Christmas truce 20–24 Dec.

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
009-smoky (live 01.12.), 010-paradummies (live 02.12.), 011-mincemeat (A, CINEMATIC – test E-CIN), 012-garbo (B).

## Next 4 episodes
1. 013-sword-captures – B ABSURD MISMATCH (competitor 9oQiqdHX4yU pattern, own story): "He Captured 42 Soldiers in WWII. With a Sword. #shorts". Hook: "In 1943, one British officer went out at night with a sword." L2: "He came back with 42 prisoners." Facts (2 sources, National Army Museum / IWM on Lt Col John "Mad Jack" Churchill, Molina/Salerno 1943; also carried bagpipes + longbow): use the sourced number exactly. No killing detail. Stamp "WITH A SWORD". (written: 013-sword-captures)
2. 014-wrong-turn – PATH format (engine `sprites`, see film.py header): "The Wrong Turn That Started World War I. #shorts". Hook: "This car took one wrong turn." L2: "The driver stopped to reverse – right next to the one man with a gun." Sarajevo 28 June 1914 (2 sources). Sprite = open car from above on a painted city map; stamp "WRONG TURN". No likenesses.
3. 015-onoda – B ABSURD (new 02.12., moral/absurd shock, own pick): "He Kept Fighting World War II for 29 Years. Nobody Told Him. #shorts". Hook: "The war ended in 1945. He didn't stop until 1974." L2: "He only surrendered when his old commander flew in to order it." Facts (2 sources, e.g. Britannica + Smithsonian/BBC): Hiroo Onoda, Lubang (Philippines), leaflets dismissed as tricks; mention that people on the island were killed during those years (one factual line, no glorifying). Painted jungle + rusting rifle + calendar pages flying (counter "YEAR {n}"), stamp "29 YEARS". No portrait.
4. 016-christmas-truce – B SEASONAL (holiday-timing pattern) – publish 20–24 Dec (writer: put it in the queue so it lands in that window): "Enemies Stopped the War to Play Football. On Christmas. #shorts". Hook: "On Christmas Eve 1914, the shooting just… stopped." L2: "By morning, enemies were swapping cigarettes in no man's land." Facts (2 sources, IWM): unofficial, parts of the Western Front; football "reportedly". Stamp "TRUCE".

## LONG (triggered by Stigler, now 965)
- longs/002-stigler – CINEMATIC 16:9, 3–5 min (studio/cinematic.py): "The Enemy Pilot Who Let Them Live" (Charlie Brown's B-17 "Ye Olde Pub", 20 Dec 1943, Franz Stigler escorted it out; they met again in 1990 – verify 2 sources). meta.json "thumb": {"text": "HE LET THEM LIVE", "hl": "LIVE", "side": "left", "shot": <bomber close-up index>}. Publish around 20 Dec (anniversary); if Stigler short passes 1,500 before 10 Dec → publish as soon as ready.

## Experiments
- B moral-shock/mismatch: CONFIRMED (Stigler 965). Threat-quote hook variant: test in 015 or 016 (one variable).
- E-CIN cinematic (011-mincemeat): verdict 7 days after publish (≥ 300 = keep).
- PATH format (014): verdict 7 days after publish.
- Format A: absurd giant objects/deceptions only (Panjandrum 518, Habakkuk 421); paradummies verdict 05.12.
- STOPPED: animal heroes (Wojtek 78, bats 61, pigeons 39).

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
