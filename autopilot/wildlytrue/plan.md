# Plan 2026-12-06
Update 06.12. evening: gaming origins now 4/4 ≥ 1,000 (Pac-Man 1,297, Nintendo 1,060, Mario 1,035) → gaming stays 1 in 3 minimum; What-If 1,333. Plan unchanged.

Data (median of shorts ≥ 48 h ~560): WHAT IF Earth stopped spinning 1,331 (3D, 67.9 % viewed, 57 % stayed = best retention), Pac-Man name 1,278 (78.7 % viewed), 5 butt-breathers (list #1) 1,176 but only 51.5 % viewed / 35.5 % stayed, Hubble 730, bird 762, Nintendo playing cards 899 after ~1.5 days, Mario mustache 470 (< 1 day), Game Boy bomb 256, crows 343.
Verdict: What-If PASSED the 1,000 bar → 1 per week. Gaming design/origin secrets 3/3 strong (Pac-Man, Nintendo, Mario pending). Lists bring views but lose viewers in the middle → shorter lists (25–30 s, faster items). Single-animal stories stay stopped.
Competitors (05.12. scan): E. FRANK fSIlQncWQ2k (26.4×, 3.7M "5 Animals That Actually Hunt Humans"), MM11D58da28 (11.5×, "…Abilities That Defy Physics"), gx8KEjauask (11×): full-bleed real animal photo, eye toward camera, ONE white word in bold black outline mid-frame ("SMOOTH"), new photo every ~2 s. The Wildest Dose ExHcCDKOW1U (9.4×) look-alike danger. Pattern already adopted (photo look + one-word label); list 3 uses the look-alike danger hook with our own animals.

## VISUAL RULES (owner 30.11.: "more motion")
- Every beat a NEW visual (hero/number/compare/emojis), never the same visual twice in a row; beats ≤ 3 s in the first 6 s.
- Hero subject huge and bright, one clear object; max one text element besides subtitles in the first 3 s.
- Monetisation rule (owner 01.12.): own selection + explanation every episode, sources in the description, no invented numbers, no brand mascots as images.

## Rules
- Mix: ~40 % gaming design/origin secrets, ~30 % "5 Animals That…" lists, ~15 % space mystery, What-If 3D 1 per week.
- Beat 1 (< 2.5 s): surprising result / list promise, hookText ≤ 4 words, all caps. Beat 2 (2.5–6 s): first item or a number – never background/date.
- Lists: 5 items, 1 beat each (≤ 10 words), count DOWN 5→1, best item last, 25–30 s total (list #1 lost viewers at 35 s+), each a full-bleed `photo` (animal eye toward camera) with a ONE-WORD label in white with black outline; no intro beat – item 5 starts at 2.5 s.
- Gaming: 25–35 s, 5–7 beats ≤ 14 words, WHY a famous game/console looks/works/is named the way it is; real cabinet/console photos only; one "impact": true at the twist, last beat loops. theme "retro".
- Space mystery: 25–35 s, beat 1 = the tiny/empty thing, beat 2 = the number, last beat loops. theme "space".
- What If 3D: owner pipeline (src/WhatIf3D.tsx + scripts/whatif_voice.py, queue field "video"), 30–40 s, hypothetical + real physics numbers (2 sources). Title "What If [X] for [N] Seconds? [emoji] #shorts" or "What If You [Did X]? [emoji] #shorts".
- Titles: Title case, never slugs; ≥ 2 sources per fact. Two-sentence contrast titles for facts ("Nintendo Was Founded in 1889. It Sold Playing Cards.").

## Queue
pale-blue-dot (space), 5-freeze-alive (list #2), space-invaders-speed (gaming) – written.

## Next 3 episodes
1. whatif-tunnel – WHAT IF #2 (exploit, passed 1,331): "What If You Jumped Into a Tunnel Through the Earth? 🌍 #shorts". Fall time ≈ 42 min through a uniform-density Earth (≈ 38 min with real density), top speed ~7.9 km/s at the centre (verify 2 sources, e.g. Klotz, Am. J. Phys. 2015 + 1). Globe cross-section, falling figure as a simple shape, timer + speed counter. Built with the WhatIf3D pipeline, queue field "video".
2. 5-animals-never-touch – LIST #3 (Wildest Dose ExHcCDKOW1U look-alike danger + E. FRANK frame, own selection): "5 Cute Animals You Should Never Touch 😱 #shorts". Hook "NEVER TOUCH THESE." Count down 5→1 with real CC photos, one-word labels (e.g. "VENOM", "POISON"); candidates: slow loris (venomous bite), platypus (venomous spur), poison dart frog, cone snail, blue-ringed octopus last – each 2 sources. 25–30 s. (written: 2026-11-29-5-animals-never-touch.json)
3. gaming-not-for-resale – GAMING exploit (vidIQ "What does 'Not for resale' even mean?" 11×, own angle): "Why Some Old Games Say 'Not for Resale' 🎮 #shorts" – only after verifying the real reason(s) with 2 sources (bundled/demo copies etc.); if unverifiable, swap to "Sonic Was Almost a Rabbit…"-type design-origin fact that IS verified (Sega/interview sources). Photo of a generic cartridge/box (no logo close-up).

## Experiments
- What If 3D: PASSED (1,331) → 1 per week; next verdict after #2 (≥ 560).
- Lists: #1 1,176 views but 51.5 % viewed → #2/#3 shortened to 25–30 s; verdict = avg % viewed ≥ 65 %.
- Space mystery: Hubble 730 → verdict after pale-blue-dot.
- Photo look: keep (Pac-Man 1,278, Nintendo 899).
- STOPPED: single-animal stories, ancient history/disasters, gaming object-trivia (Game Boy bomb 256).

## Do not
- No lowercase/slug titles, no real-person faces, no brand mascots or agency logos as images, no old-disaster stories, no background in beat 2, no copied E. FRANK lists ("without sleep", "hunt humans", "unreal", "defy physics", "strangest natural enemies", "fastest", "bully apex predators", "ruled by females", "criminal gangs"), no Wildest Dose "rat" look-alike, no fictional meme trends presented as fact.

## STRATEGIE 24.11. (Besitzer: „Videos gefallen mir nicht“) – GILT AB SOFORT
- **Kein Wikimedia-B-Roll mehr.** Grund: Laborvideos mit eingebranntem Messtext, Skalenbalken, unscharf, Motiv passt nicht (Sternhimmel bei „lava“).
- **Neuer Look `"look": "motion"`** (src/WildlyTrueMotion.tsx): animierte Grafik, feste Markenpalette, Hook-Text + Motiv ab Frame 0, Wort-Untertitel.
- Jeder Beat braucht statt `broll` ein **`visual`**:
  - `{"type":"hero","emoji":"🦐","label":"Pistol shrimp"}` – großes Motiv
  - `{"type":"number","value":4700,"suffix":"°C","emoji":"🔥","label":"Inside the bubble"}` – Zahl zählt hoch; Jahreszahlen mit `"raw": true`
  - `{"type":"compare","a":{"emoji":"🫧","label":"Shrimp bubble","value":4700},"b":{"emoji":"☀️","label":"Sun surface","value":5500},"unit":"°C"}`
  - `{"type":"emojis","items":["🦐","💨","🐟"],"label":"A jet of water"}` – 2–4 Emojis
  - `{"type":"flag","iso":"jp","label":"Puck Man, 1980"}` – Flagge aus public/flags
  - `{"type":"text","text":"Be nice to crows","emoji":"🐦"}`
- Labels max. ~22 Zeichen. Keine echten Personen, keine Marken-Maskottchen als Bild (nur generische Emojis).
- Produktion läuft wieder (Besitzer 29.11.: "Ich habe es nicht gestoppt" – PAUSE-Datei gelöscht). Nicht wieder pausieren ohne ausdrückliche Anweisung des Besitzers.

## LOOK-REGEL ab 03.12.2026 (Besitzer: „Videos sehen scheiße aus“, Manager entscheidet)
- Pro Short mindestens 3–4 Beats als **echtes Foto**: `"visual": {"type": "photo", "commons": "File:….jpg", "label": "…", "focusY": 0–100, "fallback": {altes Visual}}`. wildlytrue.py lädt das Bild aus Wikimedia Commons (nur CC0, Public Domain, CC BY oder CC BY-SA), ergänzt den Bildnachweis automatisch in der Beschreibung und nimmt bei einem Fehler das Fallback.
- Fotos füllen das ganze Bild, mit langsamem Zoom und einem Punch-in in der Mitte jedes Beats. Bei jedem Bildwechsel kommt ein Whoosh-Sound (`cutSfx: false` schaltet ihn ab).
- Thema: `story.theme` = "retro" für Gaming (Scanlines), "space" für Weltraum (Sternenfeld).
- Keine Fotos realer Personen, nur Objekte, Orte und Tiere. Keine Figuren-Zeichnungen (Mario, Pac-Man usw.), nur Fotos echter Automaten oder Konsolen.
- Emojis nur noch als Nebenrolle (höchstens 1–2 Beats). Keine Glow-Blobs (Hallmark-Anti-AI-Regel).
- Commons-Rate-Limit: Dateien vorher gezielt aussuchen und prüfen (Suche mit Pausen); keine Bild-URLs aus dem Gedächtnis.

