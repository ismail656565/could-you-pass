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

## PlotMelt-Testszene (30.11.2026) – `plotmelt_toaster.py`
- Geschichte „My Toaster Burns One Word Into My Toast“ (Plan-Idee 011), 19 s, 1080×1920, Stil „inked cartoon“ mit dicken Umrissen.
- Stimme Kokoro `am_puck` (wie channel.json); **Mund bewegt sich nach der Lautstärke der Stimme** (pro Frame), Augen werden groß bei den Schreck-Momenten, Figur springt, dreht sich um, winkt; Geist schaut hinter dem Brotkasten hervor und winkt; Toast springt mit Wort hoch (Text-Layer), selbst erzeugter Pop-/Ding-Sound.
- Kamera = animierte Wurzelgruppe (Totale → Toast-Close-up → Brotkasten → Toast), Zeitpunkte hängen an den Satzanfängen → neue Geschichte = neue Zeilen, Timing passt sich an.
- Renderzeit inkl. Stimme ≈ 2 min für 19 s (lokal) → GitHub-Runner gut machbar.
- Offen: Untertitel/Hook-Karte, Musik, Figuren-Bibliothek (Pip, Geist, Tiere) als wiederverwendbare Bausteine, Lippen-Formen (A/O/M) statt nur auf/zu.
