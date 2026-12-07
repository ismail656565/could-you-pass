# Gameshow Redesign V1 – Branch `feature/gameshow-redesign-v1`

Stand 07.12.2026. Isoliert: keine Änderung an Autopilot, Workflows, Queue oder bestehenden Kompositionen
(nur neue Einträge in `src/Root.tsx`). Kein Upload, kein Merge.

## Aufbau
- `src/gameshow/engine.tsx` – Datenmodell (`duel` = 2 Flaggen LEFT/RIGHT **oder** `choice` = 1 Flagge + 4 Antworten), Zeitplan
  (`buildTimeline`, `stateAt`), lokale Schriften, `Flag` (immer 4:3), `Logo`, Safe-Zone-Overlay, `seeded()`.
- `src/gameshow/themes/` – 5 Themes mit eigener Short- (1080×1920) und Long-Ansicht (1920×1080).
- `src/gameshow/StyleFrame.tsx` (`GSStyleShort`/`GSStyleLong`), `src/gameshow/Demo.tsx` (`GSDemoShort`/`GSDemoLong`, Sound-Profile + Ducking).
- `autopilot/gameshow/build_demo.py` – Kokoro-Kanalstimme + Zeitplan → `stories/gameshow/*.json`.
- Skripte: `scripts/render-style-frames.sh`, `scripts/make_comparison_board.py`, `scripts/make_gameshow_sfx.py`.
- Assets: `public/fonts/gameshow/` (OFL), `public/sfx/pack-v2/` (Soundpaket des Besitzers, synthetisch), `public/sfx/gameshow/` (eigene synthetische Sounds).

## Bausteine
FlagEntrance, QuestionEntrance, Countdown, AnswerReveal/CorrectAnswerHighlight/WrongAnswerFade, RoundTransition (`exit`), LevelTransition (`Level`),
CameraMovement (Studio-Kamera), StageAnimation (Lichtkegel, Publikum), AnimatedTypography (`Typed`), OutroLoop.
Noch offen: ScoreCheckpoint, FinalChallenge als eigene Bausteine (für echte 50-Runden-Longs nötig).

## Logo
Im Repo gibt es keine Logo-Datei; das Logo wird in allen Videos als Code gezeichnet – die Engine nutzt genau diese Marke.

## Renderzeiten (2 CPU-Kerne, lokal)
Investigators-Short 28,8 s: 117 s · Grand-Quiz-Long 49,5 s (1080p): 225 s · Vergleich bisheriges Flag-Duel-Short (28,5 s): 116 s.
