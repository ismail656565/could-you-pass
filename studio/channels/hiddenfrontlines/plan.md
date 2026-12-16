# Plan 2026-12-16
Data (stats 16.12. 15:36 UTC; shorts ≥ 48 h, median ~350): Smoky 1,015, DOSS QUOTE-TITLE 1,007, Stigler 993, Sword 688, Onoda 471, Calvin Graham 382, wrong turn 354, Cher Ami 313, flying tank (A) 280. Last 4: two bombs 0 (not distributed), flying tank 280, no-parachute 82 at ~2 days, ship cat 45 at ~1 day → channel is cooling.
Verdict: the two weak starts are both "survived/animal oddity" stories WITHOUT a choice; every short ≥ 900 has a person CHOOSING (Doss refused, Stigler spared, Smoky pulled the cable). Choice-paradox B (026 Pilecki, 028 Sugihara) gets the next slots. Long 002-stigler still not built (due 15.12.).
Competitors (16.12. scan): AVC 78.4× "I Accidentally Turned Down The Medal Of Honor", 15.9× "I Was Ordered To Cower In A Ditch" (first-person confession); Forgotten Highlights 14.8× (thumb looked at: a black-and-white portrait + a full text-wall story ending on "What did he say about it near the end of his life?") – inventor-regret/quote twist; AAF 11.9× pistol-vs-tank. Adopted: REGRET-QUOTE ending as idea 029 (own story, see below).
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
- Every fact verified with 2 sources; personal accounts as "he later said". No glorified violence.
- Seasonal shorts use `episodes/<ep>/hold_until` (YYYY-MM-DD, produce.py waits until then).

## Queue
022 no-parachute (82) + 024 ship cat (45) public; 023-one-word (hold 21.12.), 025-forest-cabin (hold 23.12.) written. Next writer number = 026.

## Next 3 episodes
PRIORITY: long 002-stigler is OVERDUE (was due 15.12.; format "Cinematic" long, 3–5 min, longs/002-stigler/meta.json "thumb" {"text": "HE LET THEM LIVE", "hl": "LIVE", "side": "left", "shot": <closeup of the two planes>}). The shorts queue holds ≥ 4 unpublished episodes → the next writer run builds the long FIRST, then shorts.
1. 026-volunteer-camp – B REVERSAL / CHOICE-PARADOX (Forgotten Highlights 16.5× reversal pattern, own story): "Everyone Tried to Escape Auschwitz. He Got Himself Sent IN. #shorts" (≤ 70 chars; writer may use "He Let Himself Be Arrested. To Get Into Auschwitz.") – Witold Pilecki, 1940 deliberately caught in a Warsaw round-up, organised a resistance network, smuggled out the first reports, escaped April 1943 (2 sources: Auschwitz-Birkenau State Museum + 1). Respectful: no camp violence, no victims' images, painted figure from behind at a gate in grey snow light, yellow box "ON PURPOSE", stamp "HE GOT OUT". Last line = his reports reached London. 25–35 s. (written: 026-volunteer-camp)
2. 027-tsar-tank – A ABSURD GIANT OBJECT (decides lane A): "Russia Built a Tank With Wheels Taller Than a House. It Got Stuck. #shorts" – 1915 Lebedenko "Tsar Tank": front wheels ~9 m, first trial the small rear wheel sank, left in the forest and scrapped years later (2 sources). Frame 0: painted wheel huge next to a tiny soldier silhouette, yellow box "9 METRES". Stamp "STUCK". (written: 027-tsar-tank)
3. 028-visa-writer – B CHOICE-PARADOX "told NO, did it anyway" (exploit, Doss 1,007 pattern; AVC 85.5× defiance-of-orders angle, own story): "His Government Said No. He Wrote Visas for 6,000 People Anyway. #shorts" (writer verifies the number: Chiune Sugihara, Japanese vice-consul in Kaunas, Lithuania, summer 1940 – ~2,100 visas often covering whole families, commonly estimated ~6,000 lives; if sources differ use "Thousands" in the title; 2 sources: Yad Vashem + 1). Hook "Tokyo said no. Three times." Line 2: he wrote by hand for up to ~18 hours a day (only if sourced) – kept writing on the train platform as he left (sourced). Painted desk close-up, pen + stack of papers huge, figure from behind, yellow box "TOLD NO", stamp at the twist "HE KEPT WRITING". Last line: Yad Vashem honoured him as Righteous Among the Nations (1985). No portraits. 25–35 s.

## Experiments
- B mismatch: CONFIRMED. Quote/choice-paradox (Doss 1,007): ≥ 1 in 3 (028 = next). Two-age contrast (383): PASSED. Reversal title (026): verdict 72 h after publish (≥ 350 → joins the B rotation). PATH 1 in 7. Tiny animal (Cher Ami 313, ship cat 024 pending) 1 in 5.
- CHOICE RULE (16.12.): every B episode's hook must show a person DECIDING (refused / spared / went in / kept writing). Pure "he survived" or "animal did X" hooks (no-parachute 82, ship cat 45) are paused until 026+028 are judged.
- REGRET-QUOTE ending (experiment, Forgotten Highlights 38fsGUucMLs pattern, own story) = idea 029 after 028: "He Designed the World's Most Common Rifle. He Wished It Was a Lawnmower. #shorts" – Mikhail Kalashnikov, 2002 interview: he would rather have invented a machine to help farmers, e.g. a lawnmower; 2012/13 letter to the Russian Orthodox Patriarch about his "spiritual pain" (writer verifies both with 2 sources, wording as reported, no exact quote unless sourced). Painted workbench + blueprint huge, figure from behind, NO gun in action, NO kill numbers; yellow box "HIS REGRET". Last line = the letter. Verdict 72 h (≥ 350 → regret ending joins B).
- A object: flying tank 280 at ~3 days + Tsar tank 027 → if both < 300, A drops to 1 in 10.
- YEAR card + yellow box: retest on 022 (83 at < 1 day) / 025 before a verdict.
- 0-VIEW RULE: an upload with < 20 views 24 h after its publish time counts as "not distributed" and is excluded from verdicts.
- STOPPED: deception/spy without object, animal-weapon stories.

## Do not
- No glorifying violence, no kill counts in titles, no gore, no real-person portraits, no swastikas, no animal-weapon stories, no copied AAF/AVC/Forgotten Highlights stories (JFK, Oswald/Tippit, farm boy .50 cal, steeple paratrooper, P-36 pajamas, German 88 rifle grenade, Sugar Loaf crater, Brécourt Manor, Rolls-Royce at 17, bomber builder at 98, steeple/played-dead gunner, hand-to-hand kill, "cower in a ditch", turned down the Medal of Honor, Bulge sergeant back into the German-held house, captured Tiger tank, pistol and 8 rounds on Saipan, "Fortunate" captive, lost an arm then walked back to his machine gun), no Simple History objects, no backstory before the twist, no new spy shorts.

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
