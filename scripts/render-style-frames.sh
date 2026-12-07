#!/bin/bash
# Rendert die 10 Style-Frames (5 Themes × Short/Long) nach design-previews/ – Aufruf: bash scripts/render-style-frames.sh [theme…]
set -e
cd "$(dirname "$0")/.."
BX=${BROWSER_EXECUTABLE:+--browser-executable=$BROWSER_EXECUTABLE}
THEMES=${@:-flagcade grand-quiz passport-quest flag-league flag-investigators}
for t in $THEMES; do
  echo "{\"theme\":\"$t\"}" > /tmp/gs-$t.json
  npx remotion still GSStyleShort design-previews/$t-short.png --props=/tmp/gs-$t.json --frame=0 $BX --log=error
  npx remotion still GSStyleLong design-previews/$t-long.png --props=/tmp/gs-$t.json --frame=0 $BX --log=error
  echo "{\"theme\":\"$t\",\"reveal\":true}" > /tmp/gs-$t-r.json
  npx remotion still GSStyleShort design-previews/reveal/$t-short-reveal.png --props=/tmp/gs-$t-r.json --frame=0 $BX --log=error
done
