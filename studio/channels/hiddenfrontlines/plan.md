# Plan 2026-11-30
Data (cold channel, 1 sub, median ~100): Panjandrum (A) 517 = best, Habakkuk (A) 420, D-Day piper (B) 163 after 2 days, rubber tanks 105, Wojtek (B) 59 day 1, bat bomb 61, pigeons 35; Stigler (B) just live.
Verdict: absurd giant object/deception (A) = the only types > 400; format B so far 163/59 (above/below median, too early). Animal weapons stay dead. Keep A 3/7 + B 4/7 until B has 3 verdicts (04.12.).
Competitors: Forgotten Highlights e-UIvOZU1Hc "He flew Air Force One into Baghdad with no lights on Thanksgiving 2003" (17.6×) = ONE secret mission, spoken like a story, text-dense card over photo; American Veterans Center 307B3AuXUNg "He Said 'We're Going To Execute You'" (16.1×) + x_Q7mNi5-wA (12.3×) = THREAT QUOTE titles; AAF NBEf53rva18 "How an American P-47 Pilot Took Point-Blank Fire to His Back" (12.5×) = "How a [role] [survived X]" – thumbnail checked: real plane photo, white caption box "a fast German fighter" lower-third.

## VISUAL RULES (owner decision 30.11.: "more motion") – apply to EVERY new episode
- `punch=0.08` in EPISODE (engine: camera zooms in/out on every new narration line) – always
- A NEW image every 2–3 s: every line gets its own plate stage or a camera move to a new close-up; frame 0.4 s and frame 5 s must look clearly different.
- The main subject fills at least HALF of the frame, close-up, bright and high-contrast. No dark silhouettes/blobs, no muddy backgrounds, no collages with many small items.
- Max ONE text element besides the captions in the first 3 s (either the hook card OR a stamp, never both); keep cards away from the caption zone.
- Check: render stills at 0.4 and 5 s before committing and Read them.

## Rules
- Weight (29.11.): format B "One Soldier, One Decision" 4 of 7 per week, format A 3 of 7 per week – A only for ABSURD GIANT OBJECTS/DECEPTIONS (no animal weapons).
  B) Title "The [Role] Who [Unbelievable Act] #shorts" or a verified short quote ("'Don't Shoot. Let Them Go.'"). First frame = painted figure (back view/silhouette, no real likeness) in a big landscape with the threat visible behind him + white lower-third card with 2–4 words (AAF look, own art).
  A) Title "[Country/Army] [did absurd thing]. [Short payoff]. #shorts". First frame = the absurd object huge.
- Hook (< 2.5 s) = the act itself. Line 2 = the craziest detail/number. NO names, dates or backstory in lines 1–3 (name max as small text later; backstory max 1 line).
- Length 25–40 s, max ~85 words, stamp at the twist ("SPARED", "ENLISTED", "IT WORKED").
- Every fact verified with 2 sources; personal accounts as "he later said".

## Next 4 episodes (008-stigler live, 009-smoky written)
1. 010-paradummies – FORMAT A: "On D-Day, Britain Dropped Fake Soldiers From the Sky. #shorts". Hook: "These paratroopers were made of sacks." L2: "Some carried firecrackers and recordings of gunfire." Facts: Operation Titanic, night 5–6 June 1944, dummies + small SAS teams. First frame: dummy parachutist huge against the moon. (written: 010-paradummies)
2. 011-mincemeat – FORMAT A deception (vidIQ idea, Panjandrum pattern): "Britain Gave a Dead Man a Fake Life. Hitler Believed It. #shorts". Hook: "This man never existed. Hitler moved his army because of him." L2: "A body, a briefcase, fake invasion plans – dropped off Spain." Facts (2 sources, e.g. IWM + National Archives): Operation Mincemeat, April 1943, body of Glyndwr Michael as "Major William Martin", documents pointed to Greece/Sardinia instead of Sicily; stamp "IT WORKED". No real photos – painted silhouette + briefcase huge.
3. 012-how-pilot – FORMAT B (one person + one absurd act; competitor NBEf53rva18 / 307B3AuXUNg pattern): "The Spy Who Invented 27 Fake Agents. Germany Paid Them All. #shorts". Hook: "He ran 27 spies. None of them existed." L2: "Germany paid salaries to every one of them." Facts (2 sources): Juan Pujol García "Garbo", MI5 double agent, fictional network, Iron Cross AND MBE. Name only as small text later.
4. 013-fake-neighborhood – FORMAT A: "The US Hid an Entire Aircraft Factory Under a Fake Neighborhood. #shorts" (as planned 29.11., verify Lockheed Burbank camouflage, 2 sources).

## NEW FORMAT "PATH" (engine feature added 30.11.: `sprites` in studio/engine/film.py)
Competitor (owner-supplied) XlN1Ms4T6NU "The Stray Bullet That Changed Direction": 31 s, camera CHASES one object through a chain of obstacles, every sentence = next obstacle ("But instead of…", "Then…", "…until…"), glowing cyan tail + rings behind the object, ending = consequence. We build it 2D: paint the route as stacked plates (map/landscape seen from above or side), the object as an RGBA sprite that stays near screen centre while the camera keyframes move along the route:
  sprites=[dict(img='car.png', streak=(90, 230, 255), path=[(0.2, -150, 760, 0, 1.4), ('L1', 540, 760, 0, 1.4), ('L3', 540, 760, -30, 1.4), ('END', 540, 760, -90, 1.4)])]
  (screen coords 1080x1920, rot = heading in degrees, scale; optional trail=N ghost copies, streak_len=px). Paint the sprite PNG in paint().
5. 014-wrong-turn – PATH FORMAT EXPERIMENT: "The Wrong Turn That Started World War I. #shorts". Hook: "This car took one wrong turn." L2: "The driver stopped to reverse – right in front of the one man with a gun." Chain (verify 2 sources, e.g. IWM, Britannica "Assassination of Archduke Franz Ferdinand"): 28 June 1914 Sarajevo, a bomb earlier missed the car, the route was changed but the driver wasn't told, turned into Franz Joseph Street, stopped next to Moritz Schiller's delicatessen where Gavrilo Princip stood, two shots; a month later the war began. Sprite = open car from above; plates = painted city map seen from above; stamp "WRONG TURN". No real photos/likenesses.

## Experiments
- 30.11.: B so far piper 163 / Wojtek 59 (day 1); A deceptions (Mincemeat, Garbo-style fake networks, paradummies) added as the strongest A sub-type.
- Format B (006 piper, 007 wojtek, 008, 009): verdict 7 days after each; if ≥ 300 → B gets a long video ("The Enemy Pilot Who Let Them Live").
- Format A: demoted 28.11., partly REVERSED 29.11. (Panjandrum 481, Habakkuk 420 vs. rubber 105, bats 61, pigeons 35) → absurd giant objects/deceptions only.

## Do not
- No glorifying violence, no gore, no real-person portraits, no swastikas/banned symbols, no copied AAF/AVC stories (P-38 parachute, B-24 copilot .45, 82nd Airborne gun, Cobra escape, Bismarck Swordfish, Okinawa mortar, P-47 point-blank, P-51 parachute, carrier landing) and no Simple History objects. No backstory lines before the twist.

## 2026-11-30 – Neues Format „Cinematic“ (Besitzer: „geht beides“ – Shorts UND Longs)
- Engine: studio/cinematic.py + studio/vendor/cinematic (cinematic-film, MIT). Ermittler-Pinnwand: Karte, rekonstruierte Dokumente (RECREATION), Stempel, Karten, Routen, eine Kamerafahrt, Textmarker-Untertitel.
- Short = `episodes/NNN-slug/cinematic/` (script.json, scene.py, map.json, assets/prep/map_*.json) + `meta.json` (title, description, tags, music). 1080x1920, ~30 s. Erste Folge: **011-mincemeat** (läuft nach 009-smoky).
- Long = `longs/NNN-slug/cinematic/` + `meta.json` (+ "thumb"), 1920x1080, 3–5 Min., läuft über longform.py um long_time. Erste Long-Folge: noch zu schreiben (Vorschlag: Operation Mincemeat in voller Länge oder Garbo, 27 erfundene Spione).
- Test: E-CIN – Cinematic-Short vs. gemalte Shorts (Median ~100): Erfolg ≥ 300 Views n. 7 T.
