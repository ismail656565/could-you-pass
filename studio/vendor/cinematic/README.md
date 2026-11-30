# cinematic-film (vendored)

Film engine from https://github.com/Moh4696/cinematic-skill (MIT, © 2026 exploraX), `skills/cinematic-film/scripts`.
Fonts: Bebas Neue (SIL OFL 1.1) as `cond`, Homemade Apple (Apache 2.0) as `hand` – see fonts/LICENSES.txt.
Used by `studio/cinematic.py` for HiddenFrontlines "cinematic" Shorts (1080x1920) and long videos (1920x1080).
Studio patch: burn_captions.py `rel()` returns a Path for absolute paths too (upstream crashed on absolute --out).
Studio patch: captions.py – in 9:16 the captions are 2.3x bigger, max 3 words, at 74 % height (above the Shorts UI).
