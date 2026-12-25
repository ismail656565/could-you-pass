# Interner Monetization Guard (nur COULD YOU PASS?)

**Interne Einschätzung. Keine Freigabe, Prüfung oder Zusage von YouTube. Über die Monetarisierung entscheidet allein YouTube.**
Formulierungen wie „freigegeben“, „YouTube-konform“ oder „monetarisierbar“ sind für Ergebnisse des Guards nicht erlaubt.

Freigabe des Besitzers: 25.12.2026, Beobachtungsmodus.

## Was gesperrt wird
Nur diese drei Fälle. Die Folge wandert mit Begründung nach `autopilot/queue/review/`, die nächste fällige rückt nach.

| Regel | Beispiele | So löst man es |
|---|---|---|
| **Ungeklärte Nutzungsrechte** | Datei ohne Eintrag in `assets.json`, Bild ohne Nachweis in der Beschreibung, Fremdclip, andere Stimme als Kokoro | Quelle und Lizenz belegen und eintragen, oder Datei ersetzen |
| **Unbelegte Statistiken** | „90% get this wrong“, „Only 1 in 10“, „Most people“, „Only geniuses“, IQ-Versprechen | Umformulieren, oder Beleg eintragen: `"evidence": {"claims": [{"text": "…", "source": "https://…"}]}` |
| **Eindeutige Duplikate** | gleiche ID, gleicher Titel, gleicher Sprechtext, alle Aufgaben schon in *einer* früheren Folge | neue Folge schreiben |

Kann eine dieser Prüfungen nicht laufen, wird nicht veröffentlicht. Geprüft wird vor dem Rendern und noch einmal vor dem Hochladen.

## Was nur ein Hinweis ist
Textähnlichkeit, Neuheit, wiederholte Aufgaben, Look-Anteil, Erklärwörter je Runde, sensible Wörter und ein fehlender `differentiator`.
Diese Werte sind selbst gesetzt, stammen nicht von YouTube und **sperren nie**. Es gibt bewusst keinen Schalter dafür.

**Ein eigenständiges Quiz braucht keine Handlung.** Eine eigene Mechanik, Frage oder Erklärung genügt.

## Befehle
```
python autopilot/monetization/guard.py --plan DATEI ...   vor dem Einreihen
python autopilot/monetization/guard.py --queue            ganze Warteschlange
python autopilot/monetization/guard.py --report           autopilot/analytics/monetization.md
python autopilot/monetization/park.py list                geparkte Folgen
python autopilot/monetization/park.py restore DATEI --date JJJJ-MM-TT
python autopilot/monetization/longform.py                 was für automatische Longfilme noch fehlt
python -m unittest tests/test_monetization_guard.py
```

## Optionales Feld je Folge
```json
"differentiator": {"kind": "story | explanation | quiz_mechanic | viewer_request | event", "coreIdea": "ein Satz, der auch ohne Ländernamen stimmt"}
```

## Feste Vorgaben (`config.json`)
- Höchstens 2 Shorts pro Tag, auch bei `"force": true`. Tage ohne Video sind erlaubt.
- Ersatz-Generator aus.
- Veröffentlichte Videos werden nicht verändert: kein Titel-, Beschreibungs-, Vorschaubild- oder Sichtbarkeitswechsel. Erst-Kommentare und Antworten laufen weiter.
- Andere Kanäle laufen nicht durch den Guard.

## Longfilme
Ziel: ein hochwertiger Countryball-Film pro Woche. Bis zur Freigabe baut der Besitzer sie auf seinem Mac.
Die Automatik startet erst, wenn **alles** erfüllt ist:
1. Die Engine liegt vor und rendert einen kompletten Testfilm ohne Fehler (Bild, Ton, Untertitel, −14 LUFS).
2. Drehbuch, Projektdateien und Rechte an Musik, Stimmen und Bildern sind belegt.
3. Der Besitzer hat den Testfilm angesehen und die Automatik freigegeben.

Dann werden `engineTestPassed`, `engineTestEvidence`, `ownerApprovedAt` und `automaticProduction` gesetzt und der Render-Schritt für die Engine in `produce_one()` ergänzt. Dieses Repo ist öffentlich: Der Engine-Code gehört in ein privates Repo.

## Kalibrierung
`calibration/stichprobe.md` enthält 30 gemischte Folgen ohne Guard-Urteil. Der Besitzer markiert jede als „eigenständig“ oder „austauschbar“.
Weitergehende Sperren werden erst danach vorgeschlagen und nur mit seiner Freigabe gebaut.
