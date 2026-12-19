# Plan 2026-12-19
Data (stats 19.12. 10:16 UTC; shorts ≥ 48 h, median ~350): Smoky 1,015, DOSS CHOICE-TITLE 1,007, Stigler 993, sword 688, Onoda 471, Calvin Graham 382. Recent: Pilecki 197 at ~41 h (up from 89, still < 350), Tsar tank 133 at ~17 h, flying tank 280 (~6 days), ship cat 57, no-parachute 82. 028 Sugihara visa writer publishes 19.12.
Verdict: choice in a combat/rescue moment stays the only lane above median. Format A (objects) on probation – Tsar tank decides 21.12. Long 002-stigler was never built in 4 writer runs (the Cinematic long is too heavy for one run) → switched to the STANDARD longform kit (script.txt + story.json + meta.json exactly like longs/001-ghost-army) and given its own run (02:37 on 20.12. – 20 Dec is the 1943 anniversary of the encounter). All HF longs so far 0–19 views → after Stigler NO new HF long until a short passes 3,000.
Competitors (19.12. scan, thumbnails only): AVC 81.0× "I Accidentally Turned Down The Medal Of Honor", 14.8× doubter quote, 14.3× "Two German Pilots Escorted Me Home" (= the Stigler/Brown story → confirms the long topic and its thumb "HE LET THEM LIVE"); AAF 37.6× B-17 pilot aiming for a fighter strip (thumb = plane huge, one caption word); Deep Wreck Diver 8.3× "They Found the Missing B24 Pilot After 70 Years" (found-after-decades) → idea bank only, must still carry a choice moment.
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
028-visa-writer (19.12.), 029-rifle-regret (20.12.), 023-one-word (hold 21.12.), 025-forest-cabin (hold 23.12.) written. 22.12. and 24.12. need new shorts. Next writer number = 030. LONG 002-stigler: NOT BUILT.

## Next 3 episodes
RUN ORDER: 21:47 writer run today = 030-beach-piper only. 02:37 run on 20.12. = LONG 002-stigler only. Next run after that = 031.
1. 030-beach-piper – B CHOICE + AAF title skeleton (experiment; for 22.12.): "The 21-Year-Old Piper Who Walked Onto D-Day Beach With No Gun #shorts" (writer verifies Bill Millin's age on 6 June 1944 and that he carried no rifle – only a ceremonial knife – with 2 sources, e.g. Imperial War Museums + 1; if the age is not 21 in both sources use "The Piper Who Walked Onto D-Day Beach With No Gun"). Hook "His commander told him: play." Line 2: he marched up and down Sword Beach playing under fire. Twist (as "he later said"): German gunners said they didn't shoot because they thought he was mad. Painted bagpipes + beach huge, figure from behind, yellow box "NO GUN", stamp "HE PLAYED ON". 25–35 s. (written: 030-beach-piper)
2. LONG 002-stigler – STANDARD longform (longform.py kit, NOT cinematic; copy the file layout of longs/001-ghost-army: script.txt, story.json, meta.json), 6–8 min, longs/002-stigler/. Title: "The German Ace Who Spared a Crippled B-17 (20 December 1943)". Story beats: the shattered B-17 "Ye Olde Pub" over Germany, pilot Charlie Brown (21) and wounded crew; Franz Stigler lands, refuels, takes off and closes in – the CHOICE; he escorts them past the flak over the coast and salutes; both keep silent for decades; Brown searches, they meet in 1990 and become friends; both die in 2008. Verify each fact with 2 sources (National WWII Museum / Smithsonian Air & Space / Brown's and Stigler's own accounts "as he later said"). Generic painted figures (no portrait likeness), no swastikas, no kill counts. meta.json "thumb": {"text": "HE LET THEM LIVE", "hl": "LIVE", "side": "left", "shot": <story.json index of the closest two-planes wingtip shot>}. If the long cannot be finished in one run, commit what exists and write the blocker into learnings.md.
3. 031-doubter-quote – B DOUBTER-QUOTE title (experiment, AVC SgctbntNcJE pattern, own story; for 24.12.): "'The Army Will Never Take Him.' He Became Its Most Decorated Soldier. #shorts" – Audie Murphy: rejected by the Marines and paratroopers as too small/underweight before the Army took him; later the most decorated US soldier of WWII (2 sources: US Army Center of Military History / National WWII Museum + 1). If no exact sourced quote exists, use the title "Too Small for the Marines. He Became America's Most Decorated Soldier. #shorts". Painted recruiting desk + measuring tape huge, small figure from behind, yellow box "TOO SMALL", stamp "MOST DECORATED". No kill counts, no combat gore. 25–35 s.

## Experiments
- B mismatch: CONFIRMED. CHOICE RULE: every B hook shows a person DECIDING in a combat/rescue moment. Quote/choice-paradox ≥ 1 in 3. Reversal (026 Pilecki 197 at ~41 h): FAILED expected at 72 h – cause = setting (rule below).
- Sugihara visa writer (028, 19.12.): civilian choice with a "His Government Said No" quote-free contrast – verdict 22.12. (≥ 350 → civilian rescue choices join B).
- REGRET-QUOTE ending (029), AAF title skeleton (030), DOUBTER-QUOTE title (031): verdict 72 h each (≥ 350 → joins B).
- A object: flying tank 280 + Tsar tank 133 at ~17 h → if Tsar < 300 at 72 h (21.12.), A drops to 1 in 10.
- YEAR card + yellow box: retest on 025 before a verdict.
- Longs: Stigler (20.12.) is the last HF long until a short passes 3,000 (all earlier HF longs 0–19 views).
- 0-VIEW RULE: an upload with < 20 views 24 h after its publish time counts as "not distributed" and is excluded from verdicts.
- STOPPED: deception/spy without object, animal-weapon stories, survival-only and animal-oddity hooks, Holocaust/death-camp settings, Cinematic-format longs.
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
