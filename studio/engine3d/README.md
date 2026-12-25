# Studio 3D – real 3D cartoons from code (standard engine since 23 Dec 2026)

Why: in 2 seconds of our painted Shorts nothing moved, and people swiped away. Winners in every niche show moving 3D or real footage.
Our only two 3D tests were the best "stayed" video of their channel (Wildly True 58.1 % vs. median 37, PlotMelt 50.9 % vs. 39).
So: **every new Short is a 3D episode.** Painted plates (`episode.py`) are only the fallback.

## An episode = folder with two files
`meta.json`: `title, description, tags, lines` (spoken sentences) – optional `display` `[[line, "word", "shown"]]`, `say` `{"Pyke": "Pike"}`, `gaps` (pause before each line),
`tail` (seconds after the last word, 0.8–1.7), `speed` (1.06), `voice`, `caption`, `music`: `"comic" | "chase" | "tense" | "epic" | "mystery" | "wonder" | "science"` or `{"style": "comic", "level": 1.0, "stop": [["L3:word", "L4"]]}` (silence before a punchline).
`scene.js`: `export default ({set, person, prop, cam, …}) => { … }` – builds the film. Copy the closest example:

| Example | Shows |
|---|---|
| `channels/plotmelt/episodes/043-sold-key` | comedy, game world, slime, flashback, counter, permanent top card |
| `channels/hiddenfrontlines/episodes/031-burning-bomb` | war story, plane interior, bomber dive, sea, medal, respectful tone |
| `channels/hiddenfrontlines/episodes/032-wingman-crash` | snow, crash landing, running, putting out a fire, helicopter, quiet sad moment, memory shot |
| `channels/humanlimit/episodes/031-goosebumps` | fur (copy its `fur()` helper for hairy people/animals), giant hairs, skin cut-away, cat vs. dog, evolution line-up, loop |
| `channels/humanlimit/episodes/030-finger-wrinkles` | body: X-ray man, nerve, blood vessel ride, hand, label |
| `channels/mythdugup/episodes/048-flat-earth-middle-ages` | own models (`obj` + `mesh`), sight lines, stamps, years counter |
| `autopilot/wildlytrue/3d/whatif-sun-vanished` | What-If: space, globe, street going dark, freezing, deep sea |
| `channels/perceptlab/episodes/032-impossible-triangle` | illusion: own exact geometry, fixed camera `eye`, camera reveal, seamless loop |

Setup once per session: `pip install -q --break-system-packages -r studio/requirements.txt` (Chromium is already there; the voice models download themselves on the first run with voice).
Test: `python studio/engine3d/film3d.py <folder> --work /tmp/ep --sheet --novoice` (≈ 1 min) → **Read `/tmp/ep/sheet.jpg`**, fix, repeat. The program also prints a check: fix every line that starts with `!!`. `--stills 0,2.5,7` = single full-size pictures.
Before the commit run `--sheet` once without `--novoice` (real voice timing; only this shows the true length – about 2.9 words per second, 65 words ≈ 22–24 s). The time of every word is printed below the check. No `!!` does not mean the pictures are good: always look at the sheet. No full render needed – the GitHub Action does that (≈ 1.2 s per picture: a 15–30 s film takes 9–18 min).

## Rules that make people stay
1. **Second 0:** the strongest moment is already happening (something falls, burns, breaks, transforms, a face reacts). Frame 0 and frame 1 s must look different. `--sheet` prints "motion first 3 s": must be ≥ 6.
2. A new shot (`cam`) every 1.5–3 s; alternate close-up ↔ wide; start most shots with `to:` moves. Hard cuts on the word that matters.
3. **Show every sentence literally**, physically, with cause and effect. No talking heads while the voice explains something else.
4. Faces react to everything (`expr`, `look`). Close-up (`h` 1.3–1.8) on the punchline.
5. One hook card (≤ 4 words) at the top (`y` 0.13); keep heads below it with `off: [0, -0.07]`. Captions sit at 75 % height: nothing important there.
6. Last shot returns to the picture or mood of the first one (loop), `tail` ≤ 1.7.
7. Own characters and models only – no known characters, brands, real portraits, no gore. Facts as in the channel plan (2 sources).

## Time: every action starts at a cue
`2.5` (s) · `'L2'` start of line 2 · `'L2.end'` · `'L2:word'` the first word of line 2 starting with "word" · `'L2:word#2'` the second one · `'L2@0.5'` halfway · `'END'` – all with `+0.3` / `-0.2`. In your own functions (`.mod`, `.poseMod`, loops) use `cue('L2:word')` = seconds. End cards with `until:` = the cue of the next shot. Objects that change exactly at a cut need exactly the same cue as the cut. `.move(cue, pos, 0)` = instant jump.
scene.js receives: `set person animal bird slime prop body obj mesh g mat flat glass geo tex THREE cam use(set) fx card stamp counter label circle arrow bar timer sfx shake cue T lines MOOD rng wob clamp lerp smooth place`.

## Places – `const s = set.NAME({mood, …})` (everything created afterwards stands in this place)
empty(ground) studio(color) field forest snow desert beach sea(wave) sky(speed) street classroom(board, rows) bedroom livingroom kitchen office lab bathroom dungeon(stone) castle arena battlefield fuselage(end) stage void space underwater.
Moods: day golden sunset night storm winter indoor spooky dungeon void studio red space underwater (or your own object, see MOOD in web/stage.js).
Rooms: back wall at z ≈ −2.5…−3.2, camera looks from +z. Outside: free. `s.lamp({at, color, power, reach, flicker})`, `s.dim(cue, 0…1, dur)`, `s.nightSky()` (stars when dimmed).
Use the same place again by passing `set: s` in `cam`. A figure lives in one place: for a second place create it again from the same constant (`const HERO = {…}; person(HERO)`).

## Characters
`person({skin: fair|light|tan|brown|dark, hair: short|side|messy|curly|long|bun|pony|bald|ring|mohawk, hairColor, hat, hatColor, shirt, pants, shoes, outfit: suit|uniform|robe|dress|coat|armor|lab|overalls, build: kid|toy|adult|big, glasses, beard: true|'long', moustache, cape, scarf, backpack, belt, stripes, medal, gloves, sleeves: 'short', shorts, tie})`
Hats: soldier pilot knight viking horns cap officer crown wizard chef beanie santa hard roman bicorne top cowboy beret. Real heights without hair: kid 1.6, toy 1.95, adult 2.05, big 2.3 – a whole toy person under a hook card needs `h` 3.1–3.7 and `off: [0, -0.08]`.
`animal('dog'|'cat'|'hamster'|'mouse'|'horse'|'cow'|'bear'|'lion'|'pig'|'fox'|'elephant', {c: colour})`, `bird({kind: 'song'|'owl'|'duck'|'penguin'|'eagle', color})` with `.fly(cue, until)`, `slime({color, hat})`.
All methods can be chained:
- `.at(x, y, z)` `.face(deg|'camera'|'left'|'right'|'away'|object)` or `.face(cue, …)`; `.walk(cue, [x, z], {dur|speed, run, sneak})` `.run(…)`
- `.expr(cue, NAME)`: neutral blank smile happy laugh sad cry angry shout shock scared worried awe smug suspicious sleepy sleep determined evil love pain dizzy sneeze closed
- `.do(cue, ACTION, {until, dur, expr: false})`: wave waveBoth point pointL cheer jump shock panic sneeze laugh cry think facepalm shrug hips cross salute sit crouch kneel hide push pull carry show offer lift throw punch swing kick reach typing write drink faint trip lie fly fall float dance nod no lookaround tremble sleep yawn sneak stomp bow pickup climb aim
  (animals: sit lie sleep jump shock shake bark wag sniff dig rear roar nod tremble lookaround eat; slime: jump wobble shock laugh polish nod no faint)
- After an action the face goes back to the last `.expr()`. `.blink(false)` = no blinking (close-ups).
- Bones for `.on(person, {bone})` and `at:`: spine hips neck head shR elR handR legR kneeR footR (and …L); animals: root trunk neck head. Animals are cartoon-sized: mouse 0.8, hamster 0.9, cat/dog 1.0, bear 1.6, horse 2.0, elephant 2.5.
- `.look(cue, object|[x,y,z]|'camera')`, `.talk('L2')` lips move with line 2, `.poseMod((t, p) => { p.axR = 90; })` own pose (keys: P0 in web/actors.js)

## Things – `prop.NAME({…})`, everything in web/props.js
box ball cyl cone sign(text) text(text) paper(text) · desk table chair bed sofa lamp shelf door(.open) gate(.open) window picture tv(text) computer(text) phone(text) book clock(.time) bath · tree(kind: round|pine|bare|palm) rock bush flower mushroom cloud mountain snowman campfire · chest(.open) sword shield potion key coin torch crate barrel banner bomb snowball bubble · car truck fighter({open: true} = cockpit with a visible pilot) bomber heli ship longship cog tank(.aim) rocket ufo · grenade canister parachute sandbags tent medal radio pyramid column temple · earth(.face(cue, lon, lat)) moon trophy bulb magnifier hourglass heart money gift balloon pizza apple bread carrot chili marble quill crownProp arrow3d beam(a, b).draw(cue)
Sea creatures (side view, head to +x, eyes to the camera; use with `set.underwater`): `prop.fish({color, belly, stripe, fin, eye})` 1 m long · `prop.octopus({color, spots: '#2f6bff', arms: 'curl'|'spread', eye: 'angry'|'sad'})` 1.3 m · `prop.seahorse({color, pouch: true})` 1.2 m. Make them swim with `.move` + `.bob`/`.sway`; scale with `.size`.
Methods: `.at .rot(deg) .size` · `.move(cue, [x,y,z], dur, ease) .turn(cue, [deg], dur) .grow(cue, s, dur)` · `.show(cue) .hide(cue) .pop(cue)` (pop makes a sound; silent: `.size(0.001).grow(cue, 1, 0.3)`) · `.drop(cue, height, dur)` · `.arc(cue, to, {h, dur, spin})` · `.spin(degPerSec) .bob .sway .shake(cue, dur, amp) .pulse(amp, bpm) .squash(cue)` · `.held(cue, person, 'R'|'L', {until, at, rot})` · `.on(parent, {at, bone})` · `.mod((t, o) => { o.p[1] += …; o.r[2] …; o.s[0] … })`
Eases: lin in out inOut smooth back elastic bounce snap.
Own model: `obj([mesh(g.box(w,h,d), mat('#ff5a5f'), {at, rot, size}), mesh(g.ball(), …)], {h})`. Geometries `g`: ball half cap(r,l) cyl(rTop,rBottom,h) cone torus(r,t,arc) box(w,h,d,round) lathe([[r,y],…]) slab([[x,y],…], depth) tube(points, r) plane disc. Materials: `mat(colour, {glow, rim, flat, alpha, map})`, `flat(colour)` unlit, `glass(colour)` X-ray glow.

## Body – `body.NAME({…})` (mostly on `set.void()`)
heart(bpm) brain lungs stomach eye(.pupil) spine(.squeeze) xray (standing glass person, 1.8 high) headcut nose(.flow(cue, 'L'|'R')) hand(.wrinkle .curl) fingertip(.wrinkle) skin({skin, hair, n, w, seed}, lies flat, 7.5 m wide, hairs 1.15 m; `.raise(cue, 0…1, dur)` = goosebumps) vessel(.narrow, camera inside) nerve(points).fire(cue) dna cell germ bone tooth; `glass: true` = X-ray version of heart, brain, lungs, stomach, spine, hand.
Heights: heart 1.2, brain 0.9, lungs 1.35, stomach 1.05, eye 1, spine 2.4, headcut 2.2, nose 1.3, hand 1.75, fingertip 2.2, dna 3.1, bone 1.5, tooth 0.9.

## Camera – `cam(cue, {…})` = new shot
`on` object|[x,y,z] (persons: `at: 'head'|'chest'|'body'|'handR'`), `h` = metres of height you see (portrait picture: width = h × 0.56; face 1.2–1.8, person 2.6–3.4), `from: [azimuth, elevation]` degrees (0 = front, 90 = from the right), `to: {h, from, on, off}` + `dur`, `ease` = move, `cut: 'whip'|'zoom'|'flash'|'smooth'` (whip blurs 0.2 s around the cut, so start the action 0.2 s later; zoom punches in; smooth = glide inside the same place), `off: [x, y]` place of the target in the picture (−0.07 = lower), `shake` 0.1, `roll`, `fov`, `orbit` deg/s, `follow: false`, `eye: [x, y, z]` = camera stands still and only turns/zooms/rolls (impossible figures; add `hand: 0`). Without `to` the camera creeps in by itself.
`shake(cue, amp, dur)`.

## Effects + graphics
`fx.burst(cue, at, {n, color, shape: ball|box|star|flake|chip, speed, size, grav})` `fx.smoke(cue, at, {until, color, size, rise, spread, wind, puff: true})` `fx.fire(at|object, {size, from, until})` `fx.explode(cue, at, {size})` `fx.splash` `fx.dust` `fx.ring` `fx.air('snow'|'rain'|'embers'|'dust'|'bubbles'|'leaves'|'confetti'|'petals'|'stars', {area, centre})` `fx.glow(at, {color, size, from})` `fx.trail(object, {from, until})` `fx.speed(cue, dur)` `fx.flash(cue)`
`card(cue, 'TEXT', {until, y, size, style: yellow|white|black|red|green|blue|plain|plainYellow, hl: 'WORD'})` `stamp(cue, 'BUSTED', {color, until})` `counter(cue, {from, to, dur, fmt, until, lin: true = clock})` `label(cue, 'TEXT', object, {dx, dy, until})` `circle` `arrow` `bar(cue, {text, from, to, change})` `timer(cue, {n})`
Sounds come automatically with actions, cards, stamps, cuts, explosions. Extra: `sfx(cue, pop|boing|thud|boom|swish|splash|creak|zap|ding|heartbeat|engine|wind|alarm|bell|sparkle|fail|tada|clock|drum|riser|whoosh|impact, {level, dur})`.

## Typical mistakes (check on the sheet)
A lamp near a light, glowing or see-through material burns out to white → `flat(colour, {alpha})` or less `power`. `fx.air`: `centre` y = the lower edge. Head behind the hook card → `off: [0, -0.07]` or bigger `h`. Figure stands in the way in another shot → `.show(cue)`. Smoke or a wall in front of the camera → smaller `size`/other `from`. Object floats → y = 0 is the ground. Cue error → the word must be in that line (numbers as written in `lines`).
