# Übergabe fertiger Countryball-Filme (vorbereitet, NICHT aktiv)

Kein Workflow und kein Autopilot-Schritt ruft diesen Ordner auf. Er enthält keine Engine und keinen Upload.

`uebergabe.py bauen` schnürt im privaten Repo ein Paket, `uebergabe.py pruefen` kontrolliert es hier. Inhalt:

| Datei | Inhalt |
|---|---|
| `film.mp4` | fertiger Film |
| `angaben.json` | ausgefüllter Preflight-Fragebogen (Titel, Beschreibung, Ton, Stimmen, Material) |
| `vorschaubild.jpg` / `.png` | freiwillig |
| `uebergabe.json` | Vertragsversion, Film-ID, Format, Commit der Engine, Prüfsummen, `freigabe: offen` |

- Engine-Code, Projektdateien und Modelle gehören nie ins Paket. Unbekannte Dateien führen zu STOPP.
- Das Paket kann sich nicht selbst freigeben. BEREIT heißt: bereit für die Entscheidung des Besitzers, keine YouTube-Freigabe.
- Dieses Repo ist öffentlich: Pakete vor der Veröffentlichung nie hier committen und nie als Artefakt oder Release ablegen.
