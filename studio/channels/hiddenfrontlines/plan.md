# Plan 2026-12-23
Data (stats 23.12. 11:46 UTC; shorts ≥ 48 h, median ~280): Smoky 1,015, DOSS 1,007, Stigler 993, sword 688. Recent: FOREST CABIN "Enemy Soldiers Knocked on Her Door. She Let Them ALL In." 501 at ~1 day with 14 likes (best like rate ever) = best start since Doss. NUTS 213 at 72 h (quote, no act = FAILED, confirmed), rifle regret 105 at ~2 days, Tsar tank 278. Beach piper (030) public today.
Verdict: two winning shapes now: (1) one body risks itself for others (Doss/Stigler/Smoky), (2) ENEMY MERCY – an enemy is spared/sheltered against the rules (Stigler 993 + forest cabin 501 early). Enemy mercy is a sub-lane of B, max 1 in 4. Rest of the plan unchanged (032–034 already planned).
Competitors (23.12. scan, thumbnails looked at): AVC 28.0× "Two German Pilots Escorted Me Home" (= our Stigler story, confirms enemy mercy), AVC 25.3× / 12.6× first-person veteran titles, Deep Wreck Diver 19.6× missing B-24 pilot found after 70 years, AAF 13.4× "Stole His Seized P-38 to Escape Internment" (daring escape with own vehicle). Adopted: enemy mercy at sea → 035 Kudō (own story).
## VISUAL RULES (owner 30.11.: "more motion") – EVERY new episode
- `punch=0.08` in EPISODE (zoom on every narration line) – always (painted episodes)
- A NEW image every 2–3 s (own plate stage or camera move per line); frame 0.4 s and frame 5 s must look clearly different.
- Main subject fills ≥ half the frame, close-up, bright, high contrast. No dark blobs, no muddy backgrounds, no small-item collages.
- Max ONE text element besides captions in the first 3 s; cards away from the caption zone.
- Render stills at 0.4 and 5 s before committing and Read them.
- Monetisation rule (owner 01.12.): every episode visibly own work (own story/selection/explanation), no invented numbers, sources in the description, no reused content from other channels.

## 3D-ENGINE (owner order 23.12.2026 "finde eine Lösung … entscheide selber" – the manager carries this section over UNCHANGED every day)
- Every NEW short is a 3D episode = folder with `scene.js` + `meta.json`. Read `studio/engine3d/README.md` first, copy the closest example, test with `python studio/engine3d/film3d.py <folder> --work /tmp/ep --sheet --novoice`, Read `/tmp/ep/sheet.jpg`, fix, then once with the real voice.
- It replaces everything in this file about plates, `punch`, `EPISODE`, painted styles, highlighter boxes and stills at 0.4/5 s: build the same picture in 3D. Title, hook, line, length and fact rules stay.
- Why: in the first 2 s of our painted shorts nothing moved. Frame 0 = the strongest moment is ALREADY happening (falls, burns, breaks, chases, transforms), frame 1 s looks different, a new shot every 1.5–3 s, every sentence is shown literally. "motion first 3 s" must be ≥ 6.
- HiddenFrontlines look: 3D figures in real situations. Examples `episodes/031-burning-bomb` (plane interior, dive, sea, medal) and `episodes/032-wingman-crash` (snow mountain, crash landing, fire, helicopter, quiet evening scene). Sets: fuselage, sky, sea, snow, field, battlefield, forest, office. Vehicles: bomber, fighter, ship, tank, truck. Generic faces only – never a portrait of the real person, no injuries, no gore, no hate symbols; respectful music (`tense`, `epic`, `wonder`).
- Frame 0 = the danger is already moving (burning, falling, sinking) together with the person who decides. Line 2 = his next act, shown as a new shot.
- If a scene still looks wrong after 3 rounds: make a painted `episode.py` as before – a 2D short is better than no short.
- Verdict: stats.md → "3D gegen 2D". After 5 distributed 3D shorts (≥ 72 h, about 02.01.2027): stayed ≥ 50 % or ≥ 8 points above the 2D median → permanent. Below the 2D median → name the second where people leave (retention.md) and change hook/pictures; do not drop the engine after single weak videos.
- YOUTUBE BUG: YouTube confirmed on 21.12.2026 that many Shorts got 0 views or a sudden drop (reports since 02.12.). Uploads from 02.–22.12. with < 20 views are NOT flops and never a reason to stop a lane.

## Rules
- Inside B, the choice-paradox/quote title (Doss 1,007: "He Refused to Carry a Gun. He Saved 75 Men.") gets at least 1 in 3.
- ENEMY MERCY (23.12., inside B, max 1 in 4): a soldier/sailor spares or rescues the ENEMY against orders or danger, with one physical act (stops the ship, escorts the plane, opens the door). Same B title/hook rules.
- Weight: format B "One Man, One Unbelievable Choice" 6 of 7 (exploit; the choice risks HIS life to save OTHERS at the front, in the air or at sea), format A (absurd giant OBJECT only) 1 in 10, experiments 1 of 7.
  B) Title "The [Age/Role] Who [risked X to save Y] #shorts", a two-sentence contrast ("His Wingman Was Trapped. He Crash-Landed On Purpose.") or a quote title. First frame = painted figure (back view, no likeness) + the threat/vehicle huge + YELLOW highlighter box with black bold text 2–5 words mid-frame (our own wording).
  A) "[Country] Built [absurd giant object]. [Payoff]. #shorts"; first frame = the object huge.
- Hook (< 2.5 s) = the choice itself OR a 3–6-word threat/order quote. LINE-2 RULE (21.12.): line 2 (spoken at ~4–6 s) = the NEXT ACTION of the same person, ≤ 8 words, with a new image – never a size, a year, a background or an explanation. NO names/dates/backstory in lines 1–3.
- Length 25–40 s, max ~85 words, stamp at the twist ("SPARED", "IT WORKED").
- Every fact verified with 2 sources; personal accounts as "he later said". No glorified violence. No Holocaust/death-camp/atrocity settings in shorts. No civilian paperwork/office choices (Sugihara 9).
- Seasonal shorts use `episodes/<ep>/hold_until` (YYYY-MM-DD, produce.py waits until then).

## Queue
030-beach-piper public (23.12.), 031-burning-bomb in 3D (24.12.), 032-wingman-crash in 3D (25.12.). Next writer number = 033 (26.12.). LONG 002-stigler: CANCELLED (do not build).

## Next 3 episodes
1. (written: 033-doubter-quote, title "Too Small for the Marines. Then He Climbed a Burning Tank." – 70-char limit) 033-doubter-quote – B DOUBTER title (experiment, AVC pattern, own story; for 26.12.): "Too Small for the Marines. He Became America's Most Decorated Soldier. #shorts" – Audie Murphy: turned down as too small/underweight before the Army took him; later one of the most decorated US soldiers of WWII – use exactly the wording both sources support ("one of the most decorated" if they differ, also in the title). Sources: US Army Center of Military History / National WWII Museum / Arlington Cemetery. Line 2 MUST be a physical act (QUOTE rule 22.12.): "Then he climbed onto a burning tank destroyer." (Holtzwihr, January 1945 – verify) Painted burning vehicle huge + small figure from behind, yellow box "TOO SMALL", stamp "MOST DECORATED". No kill counts, no gore. 25–35 s.
2. (written: 034-two-grenades) 034-two-grenades – B CHOICE (exploit, AAF pattern "one act saves the crew", own story; for 27.12.): "The 17-Year-Old Who Covered Two Grenades to Save His Squad #shorts" – Jack Lucas, US Marine, Iwo Jima, 20 Feb 1945: two grenades landed in his trench, he pushed one into the volcanic ash and covered it, pulled the other under him; he survived with severe wounds; he had enlisted at 14 by lying about his age; youngest Marine to receive the Medal of Honor in WWII (verify every point with 2 sources: Congressional Medal of Honor Society + USMC History Division / National WWII Museum). Line 1 "Two grenades landed in the trench." Line 2 "He threw himself on both." Painted black volcanic sand, two grenades HUGE in the foreground, figure from behind, yellow box "BOTH GRENADES", stamp "HE LIVED". No injury details, no gore, no kill counts. 25–35 s.
3. 035-enemy-sailors – B ENEMY MERCY (experiment, competitor AVC zKwERVygzHE / our own Stigler + forest cabin = pattern only, own story; for 28.12.): "Enemy Sailors Were Drowning. He Stopped His Warship for All of Them. #shorts" – Lt Cdr Shunsaku Kudō, captain of the Japanese destroyer Ikazuchi, 2 March 1942 (Java Sea, after HMS Exeter and HMS Encounter were sunk): in waters where submarines could attack, he stopped his ship, hoisted a rescue signal and took aboard the British survivors (number ~420+ – use the exact figure both sources give, otherwise "over 400"), more than his own crew; they were given water, food and clothing; a rescued officer (Sam Falle) later spent years telling the story. Sources: 2 of Wikipedia-cited book (Kenichi Ezaki), UEA paper on UK–Japan reconciliation (ueaeprints.uea.ac.uk/94172), epoch-magazine "Honoured Guests of the Imperial Japanese Navy", newspaper obituary/report of Falle. Line 1 "Hundreds of enemy sailors were in the water." Line 2 = the act: "He stopped his warship anyway." Painted grey destroyer HUGE, side-on, oil-dark sea with heads and lifebelts (no faces), yellow box "RESCUE ALL", stamp "MORE THAN HIS CREW". No real portraits, no flags with rising sun as the main motif. 25–35 s.
Idea bank (verify before use): Mikhail Devyataev – Soviet POW who flew a captured German bomber home with 9 fellow prisoners (Feb 1945; write "prison camp", not a death-camp setting); Wojtek the bear (only if not an "animal weapon" angle).

## Experiments
- ENEMY MERCY (new, 035): forest cabin 501 at ~1 day; verdict 72 h each on 025 + 035 – ≥ 500 avg → 1 in 4 inside B.
- LINE-2 RULE (from 031): verdict after 3 episodes – target: biggest drop at 4–6 s ≤ 7 points in retention.md and ≥ 350 views at 72 h.
- B choice (combat/rescue): CONFIRMED (Doss 1,007, Stigler 993). Quote/choice-paradox ≥ 1 in 3.
- QUOTE title without a physical act: FAILED (NUTS 213 at 72 h, rifle regret 105 at ~2 days) → quote/regret titles only together with a physical act that saves others.
- AAF title skeleton (030 piper), DOUBTER title (033): verdict 72 h each (≥ 350 → joins B).
- A object: FAILED (Tsar 278 at 72 h+) → 1 in 10.
- Longs: CANCELLED until a short passes 3,000 (all HF longs 0–19 views).
- 0-VIEW RULE: an upload with < 20 views 24 h after its publish time counts as "not distributed" and is excluded from verdicts.
- STOPPED: deception/spy without object, animal-weapon stories, survival-only and animal-oddity hooks, Holocaust/death-camp settings, civilian paperwork choices, reversal stories, Cinematic-format longs, the Stigler long, quote titles without an act.
## Do not
- No glorifying violence, no kill counts in titles, no gore, no real-person portraits, no swastikas, no animal-weapon stories, no copied AAF/AVC/Forgotten Highlights/Deep Wreck Diver stories (tire-process inventor who died poor, mom signed for the "bum", borrowed-uniform Medal of Honor, JFK, Oswald/Tippit, farm boy .50 cal, steeple paratrooper, P-36 pajamas, German 88 rifle grenade, Sugar Loaf crater, Brécourt Manor, Rolls-Royce at 17, bomber builder at 98, steeple/played-dead gunner, hand-to-hand kill, "cower in a ditch", turned down the Medal of Honor, Bulge sergeant back into the German-held house, captured Tiger tank, pistol and 8 rounds on Saipan, "Fortunate" captive, lost an arm then walked back to his machine gun, B-17 pilot aiming for a fighter strip, 21-year-old gunner with a pistol vs a tank, two German pilots escorting him home, snuck up on a German tank, British brigadier vs Stukas, missing B-24 pilot found after 70 years, divers 100 m deep, stole his seized P-38 to escape internment, "Why We Fight" scene, Dale Dye), no Simple History objects, no backstory before the twist, no new spy shorts.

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
