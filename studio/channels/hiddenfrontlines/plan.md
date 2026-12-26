# Plan 2026-12-26
Data (stats 26.12. 11:14 UTC; shorts ≥ 48 h, median ~250): 3D burning bomb 751 at 2 days (3× median), PIPER 947, FOREST CABIN 916. 032 wingman crash 3D 241 at ~1 day (watch). 033 doubter (3D, "Too Small for the Marines") out today.
Verdict: B (one person, one physical act that saves others) + AAF skeleton + 3D = the proven combo. Wingman crash decides nothing yet (< 48 h).
Competitors (26.12. scan, thumbnails looked at): Deep Wreck Diver 26.9× missing B-24 pilot (FOUND DEEP 036 stays), AVC 23.5× / 16.1× "Surrender Wasn't in Our Vocabulary", "My Christmas Dinner Was Snow" (real veterans on camera – not adoptable), AAF 14.1× "Sergeant Charles Coolidge Defied German Tanks With Grenades" (thumbnail: one soldier + weapon name as a HUGE top word "BAZOOKA" + 2-line caption) → adopt "one huge object word on top" for the frame-0 card (038 "SHIELD").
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
031-burning-bomb 3D (24.12.), 032-wingman-crash 3D (25.12.), 033-doubter-quote (26.12.), 034-two-grenades (27.12.), 035-enemy-sailors (28.12.). Next writer number = 036. LONG 002-stigler: CANCELLED (do not build).
## Next 3 episodes
1. 033–035 – DONE (written; do not write again).
2. 036-johnston-deep and 037-stolen-bomber – UNCHANGED from the 25.12. plan (for 29./30.12.):
   - 036 FOUND DEEP (experiment, Deep Wreck Diver CVs_24-Uu-Q pattern only): "His Tiny Ship Charged a Whole Battle Fleet. It Lies 6 km Deep. #shorts" – USS Johnston (DD-557), Cdr Ernest E. Evans, Samar 25 Oct 1944; sunk; Evans Medal of Honor (posthumous); first crewed dive March 2021 (Victor Vescovo, ~6,460 m – deepest wreck dive "at the time"). Sources: history.navy.mil + USNI News 01.04.2021 + National Geographic. Line 1 "A tiny destroyer turned toward an entire battle fleet." Line 2 "Then it charged." (no invented quotes). Twist ~20 s: `set.underwater`, wreck with hull number "557" in a submersible light, card "6 KM DOWN". Last line "77 years later, a sub finally reached it." 35–45 s. (written: episodes/036-johnston-deep)
   - 037 B escape + AAF skeleton: "The Prisoner Who Stole an Enemy Bomber and Flew 9 Others Home #shorts" – Soviet pilot Mikhail Devyataev, 8 Feb 1945, prisoner on Usedom (Peenemünde): with 9 fellow prisoners he overpowered a guard, took a Heinkel He 111 and flew it over the front line. Verify 2 sources incl. number of escapees and plane type; later distrust by his own side only if both sources say it. Line 1 "Ten starving prisoners ran onto an enemy airfield." Line 2 "One of them was a pilot." Frame 0 (3D `set.snow` + `prop.bomber`): huge bomber nose on a snowy runway, small figures in striped clothes running toward it, yellow card "STOLEN". No gore. 30–40 s.
3. 038-boat-shield – B rescue + AAF skeleton (exploit; competitor AAF SgkGbUPLd1g = pattern "one man + one object word huge on top", own story; 3D `set.sea`/`set.beach` + landing craft = `prop.ship` scaled or own obj() boat; for 31.12.): "The Coast Guard Signalman Who Used His Boat as a Shield for 500 Marines #shorts" – Signalman First Class Douglas Munro, 27 Sept 1942, Guadalcanal (Matanikau): Marines were trapped on the beach; he led the landing craft back in and steered his own boat between the enemy fire and the loaded boats until they were away; he was hit and died; only Coast Guard member ever awarded the Medal of Honor (posthumous). Sources (search 26.12.): National WWII Museum "Douglas Munro Coast Guard Medal of Honor", USNI Proceedings Sept 2018 "Coast Guard's Medal of Honor Recipient", history.uscg.mil – use the number of Marines (~500) and his reported last words ("Did they get off?") ONLY if 2 sources agree. Line 1 "Five hundred Marines were trapped on a beach." Line 2 "One small boat turned toward the guns." Frame 0: a tiny boat sideways in front of a row of loaded landing craft, splashes around it, huge yellow top word "SHIELD". No gore, no visible deaths – end on the empty beach and the boats out at sea; last line "He is still the only Coast Guardsman with the Medal of Honor." 30–40 s.
Idea bank (verify before use): USS Samuel B. Roberts (found 2022 ~6,865 m) only after the 036 verdict.
## Experiments
- (26.12.) Frame-0 card as ONE huge object word on top (AAF "BAZOOKA" pattern) → 038 "SHIELD"; compare the 1–3 s drop in retention.md with 035/036.
- (25.12.) ENEMY MERCY PASSED (916) → 1 in 4 inside B. AAF skeleton PASSED (943). 3D burning bomb 695 at ~1 day.
- FOUND DEEP (new, 036 Johnston): verdict 72 h; ≥ 500 → 1 in 5 (wreck/discovery + one brave act).
- AAF title skeleton: piper 570 at ~1 day → very likely PASSED (formal verdict 26.12.).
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
- No glorifying violence, no kill counts in titles, no gore, no real-person portraits, no swastikas, no animal-weapon stories, no copied AAF/AVC/Forgotten Highlights/Deep Wreck Diver stories (tire-process inventor who died poor, mom signed for the "bum", borrowed-uniform Medal of Honor, JFK, Oswald/Tippit, farm boy .50 cal, steeple paratrooper, P-36 pajamas, German 88 rifle grenade, Sugar Loaf crater, Brécourt Manor, Rolls-Royce at 17, bomber builder at 98, steeple/played-dead gunner, hand-to-hand kill, "cower in a ditch", turned down the Medal of Honor, Bulge sergeant back into the German-held house, captured Tiger tank, pistol and 8 rounds on Saipan, "Fortunate" captive, lost an arm then walked back to his machine gun, B-17 pilot aiming for a fighter strip, 21-year-old gunner with a pistol vs a tank, two German pilots escorting him home, snuck up on a German tank, British brigadier vs Stukas, missing B-24 pilot found after 70 years, divers 100 m deep, stole his seized P-38 to escape internment, "Why We Fight" scene, Dale Dye), no Simple History objects, no backstory before the twist, no new spy shorts., Coolidge grenades vs tanks, Christmas dinner was snow, "Surrender Wasn't in Our Vocabulary"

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
