# Growth Update V1 – Bericht (Branch `growth-update-v1`)

Stand: 07.12.2026, abends. Nichts davon ist auf `main` oder auf YouTube aktiv – Freigabe nötig.

## 1. Untersuchte Teile
- Pipeline/Autopilot: `autopilot/autopilot.py` (Queue → Stimme → Render → QA → Upload → Playlist/Kommentar → Thumbnail-Rotation → Analytics), `autopilot/generate_queue.py` (Fallback), `autopilot/atlas_voice.py`, `autopilot/flashlight_voice.py`, `autopilot/longv3/voice.py`
- GitHub Action: `.github/workflows/autopilot.yml` (Modi all/comments/analytics/…, Kokoro-Modell-Download, Concurrency-Gruppe `autopilot`)
- Remotion: `src/Root.tsx`, `src/FlagDuel.tsx`, `src/FlagBlitz.tsx`, `src/FlagLadder.tsx`, `src/FlashlightFlag.tsx`, `src/longv3/GameShowV3.tsx`, `src/longv3/design.ts`, `scripts/render.mjs`
- Daten: `autopilot/queue/done/*.json` (Produktionshistorie), `autopilot/analytics/report*.json`, `learnings.md`, `experiments.md`, `plan.md`, `public/flags` (flag-icons, MIT), `public/flags/fake`, `public/sfx`, `public/fonts/longv3`

## 2. Gefundene Probleme
1. **Impressions/CTR fehlen** in allen Reports (YouTube-Analytics-Abruf → HttpError 400). CTR gibt es nur aus Studio-Screenshots.
2. **Long-Watchtime**: Schätzung aus den Reports ≈ 30 öffentliche Long-Stunden (YPP-Ziel 4.000). Shorts-Stunden zählen nicht.
3. **„Related video“ für Shorts ist über die offizielle YouTube Data API nicht setzbar** (kein Feld in der videos-Ressource; YouTube beschreibt es nur in Studio/App) → nur manuelle Liste möglich.
4. Shorts-Beschreibungen bekommen an Long-Tagen einen `youtu.be`-Link (`_link_day`) – im Shorts-Feed nicht anklickbar, wirkt nur auf der Watch-Seite.
5. Long `-rRvYCmBA9Q` („Can You Pass the Flag Test? … 40 Rounds“, 5.12.) wurde im **Hochformat** gerendert (bekannter Bug) → nicht als Related-Ziel verwenden.
6. Kein Hook-Tracking und keine Format-Ermüdungs-Messung vorhanden → Hooks wiederholen sich, Serien laufen weiter, obwohl die Views fallen (Missing Symbol: 72-h-Median der letzten 3 Folgen 3.545 vs. erste 2 Folgen ≈ 10.470, Verhältnis 0,34).
7. Bestehende Shorts-Kompositionen laden Schriften über Google Fonts (Netz beim Rendern nötig); neue Formate nutzen die lokalen Schriften.
8. „Guess all 10 flags“ existiert schon als **Flag Ladder** (~55 s, 4,5 s/Flagge). Flag Blitz Short ist bewusst schneller (3 s/Flagge, ~31 s) und anders aufgebaut.
9. Die Quiz-Autopilot-Läufe nach 06:42 (07.12.) fehlen; ein manueller Lauf (19:25 UTC) hing über 20 Min. in der GitHub-Warteschlange, andere Workflows liefen normal → beobachten (GitHub-seitig, kein Code-Fehler gefunden).

## 3. Geänderte/neue Dateien
| Datei | Zweck |
|---|---|
| `src/growth/brand.tsx` | Marken-Paket (Dunkelblau/Gelb/Creme, harte Schatten, lokale Schriften, Logo-Marke) |
| `src/growth/FlagZoom.tsx` | neues Format **Flag Zoom** (Zoom aus Nahaufnahme, 4 Antworten, 5 Level) |
| `src/growth/FlagBlitzShort.tsx` | neues Format **Flag Blitz Short** (10 Flaggen, 3 s je Flagge, Leiter EASY→LEGEND) |
| `src/Root.tsx`, `scripts/render.mjs` | Kompositionen registriert, Render-Routing für `flagzoom` / `flagblitzshort` |
| `scripts/make_growth_sfx.py` → `public/sfx/growth/*.wav` | eigene, synthetisch erzeugte Soundeffekte (keine Fremdrechte) |
| `autopilot/growth/hooks.py` | Hook-Engine: Format-passend, keine Wiederholung, Auswertung je Hook |
| `autopilot/growth/voice.py` | Kokoro-Stimme + Zeitplan für die neuen Formate |
| `autopilot/growth/titles.py` | variabler Long-Titel-Generator (≤ 60 Zeichen, Suchbegriff vorne, keine erfundenen Zahlen) |
| `autopilot/growth/thumbs_v2.py` | Thumbnail-Engine V2: A/B/C, nur echte SVG-Flaggen, Ehrlichkeitsprüfung |
| `autopilot/growth/analytics_v2.py` | Auswertung nach Format/Hook/Slot, Views nach 24 h/72 h/7 T/14 T, „unavailable“ statt 0 |
| `autopilot/growth/rotation.py` | Rotation Engine (Länder/Paare/Hooks, Ermüdung, 12:00-/16:00-Empfehlung) |
| `autopilot/growth/related.py` → `related_videos.json`, `RELATED_TASKS.md` | Short→Long-Zuordnung mit echten IDs + manuelle Studio-Liste |
| `autopilot/growth/qa.py` | QA vor Render/Upload (Runden, Duplikate, Antworten, Assets, Zeitachse, Titel, Thumbnail, Video/Ton/Clipping) |
| `autopilot/growth/schedule_proposal.json` | 14-Tage-Zeitplan 15.–28.12. (nur Vorschlag) |
| `autopilot/autopilot.py` | Typen `flagzoom`/`flagblitzshort` in der Produktion verdrahtet (Stimme + QA vor Render) – erst aktiv, wenn solche Items in der Queue liegen |
| `tests/test_growth.py` | 12 automatisierte Tests |

## 4. Was davon tatsächlich funktioniert (lokal geprüft)
siehe Abschlussnachricht im Chat (Render-Ergebnisse, Testlauf, Dateipfade).

## 5. Technische Einschränkungen
- CTR/Impressionen und Shares: über die bestehende API-Anbindung nicht verfügbar.
- Related Video: nur manuell in Studio.
- YouTube „Test & Compare“ für Thumbnails ist ein Studio-Feature; über die Data API kann nur ein Vorschaubild gesetzt werden (die bestehende Rotation im Autopiloten tauscht Bilder nacheinander, das ist kein echter A/B-Test).
- Neue Formate Flag Trap, Odd Flag Out, Mystery Map: geplant, noch nicht gebaut.
