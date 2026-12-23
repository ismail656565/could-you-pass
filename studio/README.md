# STUDIO – Kanäle mit eigener Handschrift

> **NEU seit 23.12.2026: jedes neue Short ist eine 3D-Episode (`scene.js` + `meta.json`).**
> Anleitung mit allen Bausteinen, Beispielen und Regeln: **[`engine3d/README.md`](engine3d/README.md)** – zuerst lesen.
> Grund: In den ersten 2 Sekunden der gemalten Shorts bewegte sich nichts → weggewischt (gleiches Problem auf allen Kanälen).
> Unsere zwei 3D-Tests hatten die beste „Stayed“-Quote ihres Kanals (Wildly True 58,1 % statt 37, PlotMelt 50,9 % statt 39).
> Gemalte Episoden (`episode.py`, unten) sind nur noch Reserve – und Standard für Percept Labs Stare-/Spin-Tests.

## Neue 3D-Episode (Standard)
1. Ordner `channels/<kanal>/episodes/NNN-slug/` mit `meta.json` (Titel, Beschreibung, Tags, Zeilen, Musik) und `scene.js` (Film).
   Am schnellsten: das ähnlichste Beispiel aus der Tabelle in `engine3d/README.md` kopieren und umbauen.
2. `python studio/engine3d/film3d.py <ordner> --work /tmp/ep --sheet --novoice` → `/tmp/ep/sheet.jpg` **ansehen**, Fehler beheben, wiederholen.
3. Einmal `--sheet` ohne `--novoice` (echte Stimme, echtes Timing): „motion first 3 s“ ≥ 6, alle Cues ohne Fehler.
4. Commit + Push. Das fertige Video rendert die GitHub Action (≈ 1,2 s pro Bild → 15–30 s Film = 9–18 Min.).
   `produce.py` nimmt automatisch 3D, wenn `scene.js` da ist; liegt im selben Ordner noch eine `episode.py`, ist sie der Notnagel, falls 3D scheitert.
Wildly True: gleicher Aufbau unter `autopilot/wildlytrue/3d/<slug>/`, dazu ein Queue-Eintrag mit `"scene3d": "autopilot/wildlytrue/3d/<slug>"`
(Vorbild: `autopilot/wildlytrue/queue/2026-12-12-whatif-sun-vanished.json`).

## Gemalte Episoden (Reserve)
Jeder Kanal hat einen festen Stil, aber **jede Episode bekommt eigene, mit Code gemalte Bilder** (kein Bild-Generator,
keine Stock-Fotos). Daraus entsteht eine durchgehende Welt, durch die eine Kamera fährt.

| Baustein | Woher |
|---|---|
| 3D-Figuren, Orte, Kamera, Effekte | eigene Engine `engine3d/` auf three.js (MIT) |
| Malerei (83 Stile: Vasenmalerei, Mosaik, Linolschnitt, Feldbuch …) | `vendor/drawing` = claude-drawing-skill (MIT) |
| Kamera durch *eine* Welt statt Folien, max. 2 Textebenen | Regeln aus bang-motion |
| Papierschnipsel, Klebeband, Stempel, Stück-für-Stück-Aufbau | Idee aus vox-director |
| Körnung, Vignette, Textur | huashu-art-motion |
| Stimme | Kokoro-82M (lokal, kostenlos) + faster-whisper für Wort-Timing |
| Musik + Sounds | eigener Generator `engine/audio.py` (keine Lizenzen) |

## Ablauf (GitHub Actions `studio-produce.yml`, täglich 04:41 Berlin, Reserve 07:23 + 10:07)
1. `produce.py <kanal>` nimmt die nächste Episode aus `channels/<kanal>/episodes/`,
   baut (3D oder gemalt), vertont, rendert und lädt sie **geplant** hoch (Zeiten in `channel.json`).
   `state.json` merkt sich dabei `engine` (3d/2d) und `motion`; `analytics/stats.md` vergleicht beides pro Kanal.
   Kanal-Schutz: lädt nie auf einen falschen Kanal hoch (`autopilot/studio.py`).
2. `longform.py <kanal>`: lange 16:9-Videos (6–8 Min.) im 2D-Cartoon-Stil (ReachMora-Kit, verschlüsselt in `kits/`,
   Schlüssel = Secret `STUDIO_KIT_KEY`). Projekte liegen in `channels/<kanal>/longs/NNN-slug/` (script.txt, story.json, meta.json)
   und gehen am selben Tag um `long_time` online. (`long.py` = alter Zusammenschnitt aus Shorts, nur noch Reserve.)
3. Was hochgeladen ist, steht in `channels/<kanal>/state.json`.

## Neue gemalte Episode (nur Reserve)
`channels/<kanal>/episodes/NNN-slug/episode.py` mit `paint(work)` (Bilder malen) und `EPISODE = dict(...)`
(Text, Kamera, Schnipsel, Stempel, Musik) – Vorlage: `channels/mythdugup/episodes/001-troy`.
Testen: `python studio/engine/film.py <episode.py> --work /tmp/x --stills 1,5,10` (Hochformat) oder `--landscape`.

**Aussprache:** Namen und Fachwörter immer richtig geschrieben in `lines` lassen. Was die Stimme sagen soll, steht in
`engine/pronunciations.json` (für alle Episoden, z. B. `"Pyke": "Pike"`) oder pro Episode in `EPISODE['say'] = {...}`
(hat Vorrang). Nur die Stimme hört die Aussprache-Form; Untertitel, Cues (`'L1:pykrete'`) und `display` nutzen weiter
das geschriebene Wort. Kein Trick mehr mit falsch geschriebenen Zeilen + `display`-Korrektur.

## Kanäle
| Kanal | Stil seit 23.12.2026 |
|---|---|
| PlotMelt | 3D-Cartoon-Komödie: Spielwelt (Sir Bun, Schleim, Laternen-Führer) und Schul-Chaos |
| HiddenFrontlines | 3D-Kriegsgeschichten: eine Person, eine Tat – respektvoll, keine Porträts |
| HUMAN LIMIT | 3D-Körper: Röntgen-Mensch, Organe, Fahrt durch den Körper (`body.*`) |
| Myth Dug Up | 3D „MYTH BUSTED“: der Mythos groß im Bild, dann der Beweis |
| Percept Lab | Stare-/Spin-/See-First-Tests (gemalt, bewegt) + 3D „CAMERA REVEAL“ (unmögliche Figur, Kamera fährt herum) |
| Wildly True | Namens-Geheimnisse/Listen mit echten Fotos + 1–2× pro Woche 3D („What If“, Tiere) |
