# PERCEPT LAB v2 (Entwurf, Branch perceptlab-v2)

Interaktive Wahrnehmungs-Shorts im Kreidetafel-Look. Entwurf von Gemini, geprüft und korrigiert vom Kanal-Manager.
Noch KEIN Upload – nur Test-Render. Nichts hier berührt COULD YOU PASS? (autopilot/, src/FlagDuel.tsx, autopilot.yml).

Lokal testen:
    python perceptlab/tts_mix.py perceptlab/queue/001.json public/perceptlab/build
    npx remotion render src/perceptlab/index.ts PerceptLabShort out/perceptlab_001.mp4 --props=public/perceptlab/build/ep_001_props.json

Korrekturen gegenüber Geminis Entwurf:
- Stimme über die vorhandene kokoro-onnx-Einrichtung (autopilot.kokoro_wav), nicht torch-kokoro.
- Shepard-Ton: Frequenz folgt derselben umlaufenden Lage wie die Hüllkurve (vorher Oktavsprung bei voller Lautstärke).
- Segmentzeiten als Props (ep_<id>_props.json, echte Länge aus der Stimme) statt fetch im Render.
- Motion-Induced Blindness: Punkte werden NICHT künstlich ausgeblendet (das Verschwinden muss im Kopf passieren, sonst ist es keine Täuschung).
- Lilac Chaser: Quelle korrigiert (Hinton/Troxler statt Bonneh-MIB).
- Schrift Kalam aus public/fonts (kein Netzabruf beim Rendern).

Offen: Ames-Fenster-Panes mit gemalter Perspektive verfeinern, Upload/QA/Kommentare anbinden, Effekte 002–007 einzeln sichten.

Sichtung 28.11. (alle 7 gerendert):
- 001 Ames, 003 Lilac Chaser, 005 MIB, 006 Stepping Feet, 007 Shepard: technisch ok.
- 004 Necker: hintere Fläche war gedimmt (= Tiefenhinweis, zerstört die Kipp-Figur) → gleiche Linienstärke.
- 002 Silhouette: auf hold – Strichmännchen + flache Stauchung erzeugt keine echte Kipp-Silhouette.

Live seit 28.11. (Besitzer: „start“): Workflow „Percept Lab v2“ täglich 13:37 Berlin → `perceptlab/publish.py` rendert die nächste Folge (ohne hold), QA-Sperre, Upload geplant 20:30 Berlin. Stand: perceptlab/state.json. Die alten Episoden (studio/produce.py, 16:30) laufen unverändert weiter.
