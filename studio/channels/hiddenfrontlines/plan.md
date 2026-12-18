# Plan 2026-12-18
Data (stats 18.12. 10:45 UTC; shorts ≥ 48 h, median ~350): Smoky 1,015, DOSS CHOICE-TITLE 1,007, Stigler 993, Sword 688, Onoda 471, Calvin Graham 382. Last 5 cooling: Pilecki "Got Himself Sent IN" 89 at ~1 day, ship cat 64, no-parachute 82, flying tank 280, two bombs 0. 027 Tsar tank published 18.12.
Verdict: Pilecki had the CHOICE hook but only 89 → most likely the setting (Auschwitz/death camp = sensitive topic, limited distribution and ads), not the hook → new rule: no Holocaust/death-camp/atrocity settings in shorts. Winners are all a person deciding in a COMBAT/RESCUE moment with a clear "good" choice (Doss, Stigler, Onoda). Long 002-stigler still NOT built (3 days overdue).
Competitors (18.12. scan, thumbnails only): AVC 80.1× "I Accidentally Turned Down The Medal Of Honor", 13.0× "'He'll Turn Out to Be a Bum,' So Mom Signed" (quote of a DOUBTER + the decision), 6.5× "Received the Medal of Honor in a Borrowed Uniform"; AAF 35.9× "B-17 Pilot Who Aimed for a Fighter Strip" (role + decision); Forgotten Highlights 15.0× inventor died poor (irony). Adopted: DOUBTER-QUOTE title skeleton as experiment 031 (own story, sourced quote only).
## VISUAL RULES (owner 30.11.: "more motion") – EVERY new episode
- `punch=0.08` in EPISODE (zoom on every narration line) – always (painted episodes)
- A NEW image every 2–3 s (own plate stage or camera move per line); frame 0.4 s and frame 5 s must look clearly different.
- Main subject fills ≥ half the frame, close-up, bright, high contrast. No dark blobs, no muddy backgrounds, no small-item collages.
- Max ONE text element besides captions in the first 3 s; cards away from the caption zone.
- Render stills at 0.4 and 5 s before committing and Read them.
- Monetisation rule (owner 01.12.): every episode visibly own work (own story/selection/explanation), no invented numbers, sources in the description, no reused content from other channels.

## Rules
- Inside B, the choice-paradox/quote title (Doss 1,003: "He Refused to Carry a Gun. He Saved 75 Men.") gets at least 1 in 3.
- Weight: format B "One Man (or tiny animal), One Unbelievable Act" 5 of 7 (exploit), format A (absurd giant OBJECT only) 1 of 7, PATH/map experiment 1 of 7.
  B) Title "The [Role] Who [Moral shock / absurd mismatch] #shorts", "He [did X] With [absurdly small thing]. #shorts" or a two-sentence contrast ("He Went to War at 12. Then the Navy Took His Medals."). First frame = painted figure (back view, no likeness) + the threat/object huge + YELLOW highlighter box with black bold text 2–5 words mid-frame (AVC pattern, our own wording).
  A) "[Country] Built [absurd giant object]. [Payoff]. #shorts"; first frame = the object huge.
- Hook (< 2.5 s) = the act itself OR a 3–6-word threat/order quote. Line 2 = craziest detail/number. NO names/dates/backstory in lines 1–3.
- Length 25–40 s, max ~85 words, stamp at the twist ("SPARED", "IT WORKED").
- Every fact verified with 2 sources; personal accounts as "he later said". No glorified violence. No Holocaust/death-camp/atrocity settings in shorts (Pilecki 89).
- Seasonal shorts use `episodes/<ep>/hold_until` (YYYY-MM-DD, produce.py waits until then).

## Queue
026 Pilecki (89) public, 027 Tsar tank public 18.12.; 028-visa-writer written (next free day 19.12.), 023-one-word (hold 21.12.), 025-forest-cabin (hold 23.12.). 20.12. and 22.12. need a new short. Next writer number = 029. LONG 002-stigler: NOT BUILT (overdue since 15.12.).

## Next 3 episodes
PRIORITY 1 (21:47 writer run today): build long 002-stigler FIRST and nothing else in that run – format "Cinematic" long, 3–5 min, longs/002-stigler/ (cinematic/ + meta.json with "thumb" {"text": "HE LET THEM LIVE", "hl": "LIVE", "side": "left", "shot": <closeup of the two planes>}). If the Cinematic long cannot be built in one run, commit what exists and write why into learnings.md so the manager can fix the engine.
1. 029-rifle-regret – B REGRET-QUOTE ending (experiment, Forgotten Highlights irony pattern, own story; for 20.12.): "He Designed the World's Most Common Rifle. He Wished It Was a Lawnmower. #shorts" – Mikhail Kalashnikov: 2002 interview, he would rather have invented a machine to help farmers, e.g. a lawnmower; 2012 letter to the Russian Orthodox Patriarch about his "spiritual pain" (2 sources each, wording as reported). Painted workbench + blueprint huge, figure from behind, NO gun in action, NO kill numbers; yellow box "HIS REGRET". Last line = the letter. 25–35 s. (written: 029-rifle-regret; long 002-stigler NOT built in this shorts-writer run – budget limit, needs its own run)
2. 030-beach-piper – B CHOICE + AAF title skeleton (experiment; for 22.12.): "The 21-Year-Old Piper Who Walked Onto D-Day Beach With No Gun #shorts" (writer verifies Bill Millin's age on 6 June 1944 and that he carried no rifle – only a ceremonial knife – with 2 sources, e.g. Imperial War Museums + 1). Hook "His commander told him: play." Line 2: he marched up and down Sword Beach playing under fire. Twist (as "he later said"): German gunners said they didn't shoot because they thought he was mad. Painted bagpipes + beach huge, figure from behind, yellow box "NO GUN", stamp "HE PLAYED ON". 25–35 s.
3. 031-doubter-quote – B DOUBTER-QUOTE title (experiment, AVC SgctbntNcJE pattern, own story): "'The Army Will Never Take Him.' He Became Its Most Decorated Soldier. #shorts" – Audie Murphy: rejected by the Marines and paratroopers as too small/underweight before the Army took him; later the most decorated US soldier of WWII (2 sources: US Army Center of Military History / National WWII Museum + 1). The opening quote must be a paraphrase marked as such in the description if no exact sourced quote exists – in that case use the title "Too Small for the Marines. He Became America's Most Decorated Soldier. #shorts". Painted recruiting desk + measuring tape huge, small figure from behind, yellow box "TOO SMALL", stamp "MOST DECORATED". No kill counts, no combat gore. 25–35 s.

## Experiments
- B mismatch: CONFIRMED. CHOICE RULE: every B hook shows a person DECIDING in a combat/rescue moment. Quote/choice-paradox ≥ 1 in 3. Reversal (026 Pilecki 89 at ~1 day): expected FAILED at 72 h – cause = setting, see rule.
- REGRET-QUOTE ending (029), AAF title skeleton (030), DOUBTER-QUOTE title (031): verdict 72 h each (≥ 350 → joins B).
- A object: flying tank 280 + Tsar tank 027 → if both < 300 at 72 h, A drops to 1 in 10.
- YEAR card + yellow box: retest on 025 before a verdict.
- 0-VIEW RULE: an upload with < 20 views 24 h after its publish time counts as "not distributed" and is excluded from verdicts.
- STOPPED: deception/spy without object, animal-weapon stories, survival-only and animal-oddity hooks, Holocaust/death-camp settings.
## Do not
- No glorifying violence, no kill counts in titles, no gore, no real-person portraits, no swastikas, no animal-weapon stories, no copied AAF/AVC/Forgotten Highlights stories (tire-process inventor who died poor, mom signed for the "bum", borrowed-uniform Medal of Honor, JFK, Oswald/Tippit, farm boy .50 cal, steeple paratrooper, P-36 pajamas, German 88 rifle grenade, Sugar Loaf crater, Brécourt Manor, Rolls-Royce at 17, bomber builder at 98, steeple/played-dead gunner, hand-to-hand kill, "cower in a ditch", turned down the Medal of Honor, Bulge sergeant back into the German-held house, captured Tiger tank, pistol and 8 rounds on Saipan, "Fortunate" captive, lost an arm then walked back to his machine gun, B-17 pilot aiming for a fighter strip, 21-year-old gunner with a pistol vs a tank, two German pilots escorting him home), no Simple History objects, no backstory before the twist, no new spy shorts.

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
