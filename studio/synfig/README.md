# Synfig-Test (30.11.2026)

Ziel: Figuren in den Kanälen (PlotMelt, Cartoon-Longs) echt bewegen statt nur Kamerafahrt über Standbilder.

- `gen_walker.py` schreibt per Code eine Synfig-Datei (.sif, XML): eigene Figur „Professor Pip“ läuft 2,6 s, bleibt stehen, winkt; blinzelt, Körper wippt, Boden scrollt.
- Rendern headless: `sudo apt-get install -y synfig` (Ubuntu 24.04 = Synfig 1.5.1, läuft auch auf GitHub-Runnern), dann
  `python studio/synfig/gen_walker.py w.sif && synfig w.sif -t png -o fr/f.png && ffmpeg -framerate 24 -i fr/f.%04d.png -c:v libx264 -pix_fmt yuv420p out.mp4`
- Tempo: 5 s Video (120 Frames, 1080×1920) in ≈ 21 s gerendert → 8-Minuten-Long ≈ 35 min Renderzeit, passt in einen Actions-Job.
- Ergebnis: `synfig-test-walker.mp4`.

Erkenntnisse:
- In .sif liegt der **letzte** Layer oben. Zeiten in Waypoints mit Einheit (`1.5s`). Radien als `<real>`.
- Gelenke = verschachtelte Gruppen mit animiertem Winkel (Schulter → Arm). Für echtes Bone-Rigging/Mundbewegung wäre der nächste Schritt Skeleton-Layer + Lippen-Formen nach Wort-Timing (faster-whisper haben wir schon).
- Nie bekannte Figuren nachbauen (runde Ohren + rote Hose + weiße Handschuhe = zu nah an einer bekannten Maus → verworfen).
