# Studio: alle Kanäle automatisiert

Das Ziel: Jeder Kanal bekommt einen Autopiloten wie COULD YOU PASS?.
Claude plant die Inhalte, eine GitHub Action vertont und rendert sie, lädt hoch, setzt den ersten Kommentar und holt die Zahlen.

| Datei | Wozu |
|---|---|
| `channels/channels.json` | Liste aller Kanäle mit Name, Handle, Google-Konto und Schutzwort gegen den falschen Kanal |
| `autopilot/studio.py` | gemeinsamer Google-Zugang (`studio.yt('perceptlab')`), Kanal-Schutz, Status-Check |
| `autopilot/kanaele-anmelden.bat` / `.command` | **einmalig lokal:** alle Kanäle mit Google verbinden |
| Workflow „Studio – Kanal-Check“ | jeden Morgen um 06:45: Ist jedes Token gültig und gehört es zum richtigen Kanal? Dazu Abos, Videos und letzte Uploads → `channels/status.md` |

## Schritt 1: Kanäle verbinden (einmalig, ca. 5 Minuten am PC)
1. Neuen Stand holen: `git pull` im Ordner `could-you-pass`.
2. `autopilot\kanaele-anmelden.bat` doppelklicken. Pro Kanal: **Google-Konto wählen → Kanal wählen → erlauben**.
   Das Skript sagt jedes Mal an, welches Konto und welchen Kanal du anklicken musst. Wählst du den falschen Kanal, merkt es das und fragt noch einmal.
3. Zum Schluss wird das Secret `YT_TOKENS_JSON` automatisch gesetzt, wenn die GitHub-CLI angemeldet ist.
   Sonst öffnet sich GitHub: Name `YT_TOKENS_JSON`, Wert mit Strg+V einfügen, dann „Add secret“.
4. Danach zeigt `channels/status.md` nach dem nächsten Check für jeden Kanal ✅.

Die Tokens liegen lokal in `autopilot/tokens.local.json`. Die Datei steht in `.gitignore` und wird nie hochgeladen.
Einen einzelnen Kanal neu verbinden: `kanaele-anmelden.bat perceptlab`.

## Schritt 2: Eine Pipeline pro Kanal (Reihenfolge)
| Kanal | Stand | Nächster Schritt |
|---|---|---|
| WILDLY TRUE | Pipeline fertig (`wildlytrue.py`) | läuft sofort, sobald das Token da ist |
| PERCEPT LAB | Format steht (optische Täuschungen) | Illusionen direkt per Code zeichnen, ganz ohne KI-Bilder |
| Myth Dug Up | Themenliste steht | Kunst- bzw. Notizbuch-Look mit huashu-art-motion |
| HUMAN LIMIT, HiddenFrontlines, PlotMelt | Nische laut Kanal-Check | Format pro Kanal festlegen |
| RageLoop Clips, The Podcast Cut | Clipping-Kampagnen | halbautomatisch, weil Quellvideo und Kampagnenregeln pro Clip nötig sind |

## Grenzen, die wir im Blick behalten
* **YouTube-API:** Uploads haben ein eigenes Kontingent von 100 pro Tag und Google-Projekt. Ein Projekt reicht für alle Kanäle.
* **GitHub Actions:** Das Repo ist öffentlich (Stand 29.11.2026) → Standard-Linux-Runner sind kostenlos und ohne Minutenlimit (Grenzen: max. 6 h pro Job, begrenzte gleichzeitige Jobs). Achtung: Code, Auswertungen und channels/status.md sind damit für jeden sichtbar; Zugangsdaten nur als GitHub Secrets.
  Tägliche Renders für viele Kanäle passen da nicht mehr hinein. Die Render-Jobs der neuen Kanäle kommen deshalb in ein **öffentliches** Repo, dort sind sie unbegrenzt kostenlos. Die Secrets bleiben dabei privat.
* **Qualität:** YouTube demonetarisiert massenhaft gleichförmige Inhalte. Deshalb bekommt jeder Kanal ein eigenes Format, nichts wird kopiert.

## Monetarisierung absichern (Besitzer, 01.12.2026) – gilt für alle Kanäle
Nicht als „inauthentic content“ (massenproduziert/Schablone) gelten: Abwechslung bei Formaten und Look, sichtbare eigene Leistung pro Folge (eigene Auswahl, Erklärung, Zuschauerwünsche), nur eigene/frei lizenzierte Inhalte mit Quellen, keine erfundenen Zahlen, KI-Label nur bei realistischen KI-Menschen/-Ereignissen, vor jeder YPP-Bewerbung schwache Lückenfüller-Videos aussortieren (Liste an den Besitzer). Details: autopilot/analytics/learnings.md, STRATEGIE 01.12.2026.
