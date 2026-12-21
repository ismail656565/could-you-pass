"""Konkurrenz-Videos "ansehen" mit der Gemini-API (Video-Verständnis direkt über den YouTube-Link,
kein Download – yt-dlp wird auf GitHub-Servern von YouTube geblockt).

  python autopilot/gemini_watch.py            bis zu MAX neue Videos analysieren
  python autopilot/gemini_watch.py <url|id>   genau dieses Video analysieren

Quellen (in dieser Reihenfolge, je Video nur einmal):
  1. autopilot/analytics/watch_requests.txt   – Links vom Besitzer/Manager, eine pro Zeile (# = Kommentar)
  2. autopilot/analytics/competitors-report.json – Gewinner-Videos der Konkurrenz (höchster Faktor zuerst)
Ergebnis: autopilot/analytics/watched/<videoId>.md + Übersicht watched/README.md.
Braucht GEMINI_API_KEY (Secret). Ohne Schlüssel: still beenden.
Longs: nur die ersten 3 Minuten (Hook + Aufbau), niedrige Bildauflösung → wenig Tokens, passt ins Gratis-Kontingent.
"""
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

AP = Path(__file__).resolve().parent
OUT = AP / 'analytics' / 'watched'
REQ = AP / 'analytics' / 'watch_requests.txt'
REPORT = AP / 'analytics' / 'competitors-report.json'
MODEL = os.environ.get('GEMINI_MODEL', 'gemini-3.5-flash-lite')
MAX = int(os.environ.get('GEMINI_WATCH_MAX', '5'))

PROMPT = """Du analysierst ein YouTube-Video für einen kleinen englischsprachigen Quiz-Kanal ("COULD YOU PASS?", Flaggen-Quiz-Shorts mit gezeichneten Länder-Bällen).
Antworte auf Deutsch, knapp, als Markdown mit genau diesen Abschnitten:

## Hook (erste 3 Sekunden)
Was sieht und hört man in Sekunde 0–3? Welcher Text steht auf dem Bild? Warum bleibt man hängen?

## Ablauf
Zeitleiste in Stichpunkten (mm:ss – was passiert). Wie viele Fragen/Runden, wie lange pro Runde, Countdown/Timer?

## Look
Hintergrund, Farben, Figuren, Schrift, Bewegung, Schnitte pro Minute. Was ist anders als ein Standard-Quiz?

## Ton
Stimme (Mensch/KI, Tempo), Musik, Soundeffekte, wie werden Antworten verkündet?

## Zuschauer-Bindung
Score-Zähler, Kommentar-Aufrufe, Like/Abo-Aufrufe (wann?), Ende/Loop, offene Fragen.

## Warum es funktioniert
3 Stichpunkte.

## Für uns übernehmbar (Muster, nie Inhalte kopieren)
3 konkrete Ideen für unsere Flaggen-Shorts. Markiere, was fremde Figuren/Marken nutzt und für uns tabu ist.
"""


# Zeile "story: <link>" in watch_requests.txt → ganzes Video, Szene für Szene (Vorlage zum Nachbauen eigener Longs)
STORY_PROMPT = """Das ist ein animiertes Countryball-Video unseres eigenen Kanals. Beschreibe es so genau, dass ein Animator eine
NEUE Folge im gleichen Stil bauen kann. Sieh dir das GANZE Video bis zum Ende an. Antworte auf Deutsch, Zitate im englischen Original, als Markdown:

## Kurzfassung
Handlung in 5–8 Sätzen, Ende und Auflösung.

## Figuren
Jede Figur: Land, Rolle, Charakter, Kostüm, Stimme (Mensch/KI, Tonlage, Akzent), Mimik. Gibt es einen Erzähler?

## Szenenliste
Für JEDE Szene/Einstellung: mm:ss–mm:ss | Ort und Hintergrund | wer ist zu sehen | was passiert und wie bewegt es sich | Dialog wörtlich | Text im Bild | Geräusche/Musik.

## Quiz-Anteil
Gibt es Fragen an die Zuschauer, Raterunden, Auswahl, Abstimmungen, Punktestände? Mit Zeiten. Sonst "keiner".

## Look und Technik
Zeichenstil, Konturen, Schatten, Farben, Hintergründe, Schrift, Untertitel, Kamera, Schnitte pro Minute. Wirkt es wie KI-Video, Trickfilm oder Code-Animation? Woran erkennt man das?

## Ton
Stimmen, Musik je Abschnitt, Soundeffekte.

## Spannung
Hook der ersten 15 Sekunden wörtlich, Cliffhanger, Wendungen, langweilige Stellen mit Zeiten.

## Schwächen
Bild-, Ton- und Logikfehler mit Zeiten.
"""


def vid_id(s):
    s = s.strip()
    m = re.search(r'(?:v=|youtu\.be/|shorts/|live/)([A-Za-z0-9_-]{11})', s)
    if m:
        return m.group(1)
    return s if re.fullmatch(r'[A-Za-z0-9_-]{11}', s) else None


def ask(video_id, long_video, story=False):
    key = os.environ.get('GEMINI_API_KEY', '').strip()
    part = {'file_data': {'file_uri': f'https://www.youtube.com/watch?v={video_id}'}}
    if long_video and not story:
        part['video_metadata'] = {'start_offset': '0s', 'end_offset': '180s'}
    body = {'contents': [{'parts': [part, {'text': STORY_PROMPT if story else PROMPT}]}],
            'generationConfig': {'temperature': 0.3, 'mediaResolution': 'MEDIA_RESOLUTION_LOW'}}
    url = f'https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={key}'
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json'})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=600 if story else 300) as r:
                data = json.loads(r.read())
            parts = data['candidates'][0]['content']['parts']
            return ''.join(p.get('text', '') for p in parts).strip()
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors='ignore')[:300]
            if e.code in (429, 500, 503) and attempt < 2:
                time.sleep(30 * (attempt + 1))
                continue
            raise RuntimeError(f'HTTP {e.code}: {msg}')
    raise RuntimeError('keine Antwort')


def main():
    if not os.environ.get('GEMINI_API_KEY', '').strip():
        print('Gemini-Watch: kein GEMINI_API_KEY – übersprungen')
        return
    OUT.mkdir(parents=True, exist_ok=True)
    idx_file = OUT / 'index.json'
    idx = json.loads(idx_file.read_text(encoding='utf-8')) if idx_file.exists() else {}

    stories = set()
    todo = []  # (id, title, channel, views, score, long)
    if len(sys.argv) > 1:
        for a in sys.argv[1:]:
            i = vid_id(a)
            if i:
                todo.append((i, '', '', 0, 0, False))
    else:
        if REQ.exists():
            for ln in REQ.read_text(encoding='utf-8').splitlines():
                ln = ln.split('#', 1)[0].strip()
                i = vid_id(ln) if ln else None
                if i and ln.lower().startswith('story:'):
                    stories.add(i)
                if i and i not in idx:
                    todo.append((i, '(Besitzer-Link)', '', 0, 0, False))
        if REPORT.exists():
            rep = json.loads(REPORT.read_text(encoding='utf-8'))
            for w in rep.get('winners', []):
                if w['id'] not in idx:
                    todo.append((w['id'], w['title'], w['channel'], w['views'], w['score'], w.get('format') == 'long'))
    seen, queue = set(), []
    for t in todo:
        if t[0] not in seen:
            seen.add(t[0])
            queue.append(t)
    queue = queue[:MAX] if len(sys.argv) == 1 else queue

    done = 0
    for vid, title, chan, views, score, is_long in queue:
        try:
            text = ask(vid, is_long, vid in stories)
        except Exception as ex:
            print(f'Gemini-Watch {vid}: {str(ex)[:200]}')
            if 'HTTP 429' in str(ex) or 'HTTP 402' in str(ex) or 'HTTP 403' in str(ex):
                break
            continue
        head = (f"# {title or vid}\n\n- Link: https://youtube.com/watch?v={vid}\n- Kanal: {chan or '–'} · Views: {views:,} · "
                f"Faktor: {score} · {'Story-Analyse (ganzes Video)' if vid in stories else 'Long (erste 3 Min.)' if is_long else 'Short/kurz'}\n- Analysiert: {dt.date.today()} mit {MODEL}\n\n")
        (OUT / f'{vid}.md').write_text(head + text + '\n', encoding='utf-8')
        idx[vid] = {'title': title, 'channel': chan, 'views': views, 'score': score, 'date': dt.date.today().isoformat()}
        done += 1
        time.sleep(6)
    idx_file.write_text(json.dumps(idx, indent=1, ensure_ascii=False), encoding='utf-8')
    rows = sorted(idx.items(), key=lambda kv: kv[1].get('date', ''), reverse=True)
    md = ['# Angesehene Konkurrenz-Videos (Gemini)', '', '| Datum | Video | Kanal | Views | Faktor |', '|---|---|---|---|---|']
    for k, v in rows:
        md.append(f"| {v.get('date')} | [{(v.get('title') or k).replace('|', '/')[:70]}]({k}.md) | {v.get('channel') or '–'} | "
                  f"{v.get('views', 0):,} | {v.get('score', '')} |")
    (OUT / 'README.md').write_text('\n'.join(md) + '\n', encoding='utf-8')
    print(f'Gemini-Watch: {done} Videos analysiert')


if __name__ == '__main__':
    main()
