# Interner Monetization Guard (nur COULD YOU PASS?)

**Interne Einschätzung. Keine Freigabe, Prüfung oder Zusage von YouTube. Über die Monetarisierung entscheidet allein YouTube.**
Formulierungen wie „freigegeben“, „YouTube-konform“ oder „monetarisierbar“ sind für Ergebnisse des Guards nicht erlaubt.

Freigabe des Besitzers: 25.12.2026, Beobachtungsmodus.

## Was gesperrt wird
Nur diese drei Fälle. Die Folge wandert mit Begründung nach `autopilot/queue/review/`, die nächste fällige rückt nach.

| Regel | Beispiele | So löst man es |
|---|---|---|
| **Ungeklärte Nutzungsrechte** | Ton ohne Beleg in der Audio-Lizenzdatenbank, andere Datei ohne Eintrag in `assets.json`, Bild ohne Nachweis in der Beschreibung, Fremdclip, andere Stimme als Kokoro | Quelle und Lizenz belegen und eintragen, oder Datei ersetzen |
| **Unbelegte Statistiken** | „90% get this wrong“, „Only 1 in 10“, „Most people“, „Only geniuses“, IQ-Versprechen | Umformulieren, oder Beleg eintragen: `"evidence": {"claims": [{"text": "…", "source": "https://…"}]}` |
| **Eindeutige Duplikate** | gleiche ID, gleicher Titel, gleicher Sprechtext, alle Aufgaben schon in *einer* früheren Folge | neue Folge schreiben |

Kann eine dieser Prüfungen nicht laufen, wird nicht veröffentlicht. Geprüft wird vor dem Rendern und noch einmal vor dem Hochladen.

## Was nur ein Hinweis ist
Textähnlichkeit, Neuheit, wiederholte Aufgaben, Look-Anteil, Erklärwörter je Runde, sensible Wörter, ein fehlender `differentiator` und Stichwort-Überschneidungen (Titel + gelöste Länder) mit Besitzer-Shorts der letzten 7 Tage (seit 30.12.2026).
Diese Werte sind selbst gesetzt, stammen nicht von YouTube und **sperren nie**. Es gibt bewusst keinen Schalter dafür.

**Ein eigenständiges Quiz braucht keine Handlung.** Eine eigene Mechanik, Frage oder Erklärung genügt.

## YPP-Strategie
Freigegeben 26.12.2026: [ypp-strategie.md](ypp-strategie.md) und STRATEGIE in `autopilot/analytics/learnings.md`. Monatlicher Monetarisierungs-Check am 1. Offizielle YPP-Zahlen nur aus YouTube Studio → „Verdienen“; alles andere ist eine Schätzung. Bestehende Videos werden nie gelöscht, versteckt oder privat gestellt.

## Befehle
```
python autopilot/monetization/guard.py --plan DATEI ...   vor dem Einreihen
python autopilot/monetization/guard.py --queue            ganze Warteschlange
python autopilot/monetization/guard.py --report           autopilot/analytics/monetization.md
python autopilot/monetization/park.py list                geparkte Folgen
python autopilot/monetization/park.py restore DATEI --date JJJJ-MM-TT
python autopilot/monetization/longform.py                 was für automatische Longfilme noch fehlt
python -m unittest tests/test_monetization_guard.py tests/test_audio_preflight.py
```

## Musik und Effekte
`audio-licenses.json` ist die zentrale Audio-Lizenzdatenbank, lesbar als [AUDIO-LIZENZEN.md](AUDIO-LIZENZEN.md). Erlaubt ist nur, was dort „belegt“ ist und noch dieselbe Prüfsumme hat.
Reihenfolge für neue Klänge: vorhandene Freesound-Aufnahmen, dann vorhandene CC0-Aufnahmen (`sfx/cc0/`). **Keine neuen Effekte synthetisieren.** CC BY-NC ist nicht erlaubt.
Musik für Shorts: `longv3/bed.wav` (Duell, Blitz), `bed2` (Zoom), `bed3` (Umrisse), `bed4` (Flashlight). `music-tension.wav` ist für neue Folgen gesperrt.
```
python autopilot/monetization/audio_db.py check | list | doc
python autopilot/monetization/audio_db.py add public/sfx/freesound/DATEI.wav --kind Effekt --license CC0-1.0 --author NAME --source https://freesound.org/people/NAME/sounds/NUMMER/
```

## Preflight für Hand-Uploads
```
python3 autopilot/monetization/preflight.py film.mp4     1. Aufruf: legt den Fragebogen film.preflight.json an
python3 autopilot/monetization/preflight.py film.mp4     2. Aufruf: prüft und schreibt film.preflight.md
```
Geprüft werden Technik (Bild, Ton, Lautheit, Schwarzbild, Stille, Standbild), Rechte, unbelegte Aussagen, Duplikate und der eigene Kern. Ergebnis: STOPP, ANSEHEN oder BEREIT. „BEREIT“ ist keine Freigabe durch YouTube. Es wird nichts hochgeladen.

## Optionales Feld je Folge
```json
"differentiator": {"kind": "story | explanation | quiz_mechanic | viewer_request | event", "coreIdea": "ein Satz, der auch ohne Ländernamen stimmt"}
```

## Feste Vorgaben (`config.json`)
- Höchstens 1 Quiz-Short pro Tag aus diesem Autopiloten (Besitzer 26.12.2026), auch bei `"force": true`. Dazu kommt höchstens 1 Countryball-Short um 18:30 aus dem CountryballStudio, zusammen also höchstens 2. Tage ohne Video sind erlaubt.
- Ersatz-Generator aus.
- Veröffentlichte Videos werden nicht verändert: kein Titel-, Beschreibungs-, Vorschaubild- oder Sichtbarkeitswechsel. Erst-Kommentare und Antworten laufen weiter.
- Andere Kanäle laufen nicht durch den Guard.

## Longfilme
Ziel: zwei eigenständige Countryball-Filme pro Woche, nur bei gesicherter Qualität (STRATEGIE 26.12.2026). Bis zur Freigabe baut der Besitzer sie auf seinem Mac.
Die Automatik startet erst, wenn **alles** erfüllt ist:
1. Die Engine liegt vor und rendert einen kompletten Testfilm ohne Fehler (Bild, Ton, Untertitel, −14 LUFS).
2. Drehbuch, Projektdateien und Rechte an Musik, Stimmen und Bildern sind belegt.
3. Der Besitzer hat den Testfilm angesehen und die Automatik freigegeben.

Dann werden `engineTestPassed`, `engineTestEvidence`, `ownerApprovedAt` und `automaticProduction` gesetzt und der Render-Schritt für die Engine in `produce_one()` ergänzt. Dieses Repo ist öffentlich: Der Engine-Code gehört in ein privates Repo.

## Kalibrierung
`calibration/stichprobe.md` enthält 30 gemischte Folgen ohne Guard-Urteil. Der Besitzer markiert jede als „eigenständig“ oder „austauschbar“.
Weitergehende Sperren werden erst danach vorgeschlagen und nur mit seiner Freigabe gebaut.
