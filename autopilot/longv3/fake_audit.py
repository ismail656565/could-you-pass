"""Long V3: prüft jede Fake-Flagge gegen ihr Original (Pixel-Differenz).
Ergebnis: autopilot/longv3/fake_audit.json mit {fake: {orig, area (Anteil geänderter Pixel), bbox, focus (640×480-Raster)}}
+ Kontaktbogen. Aufruf: python autopilot/longv3/fake_audit.py <out_dir>"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
F = ROOT / 'public' / 'flags'
out = Path(sys.argv[1] if len(sys.argv) > 1 else '/tmp/fa')
out.mkdir(parents=True, exist_ok=True)
fakes = sorted(p.stem for p in (F / 'fake').glob('*.svg'))


def orig_of(stem):
    base = stem.split('-')[0]
    return base if (F / f'{base}.svg').exists() else None


res = {}
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={'width': 640, 'height': 480})
    def shot(path):
        h = out / 'page.html'
        h.write_text(f'<html><body style="margin:0;background:#7f7f7f"><img src="file://{path}" style="width:640px;height:480px;display:block"></body></html>')
        pg.goto(f'file://{h}')
        pg.wait_for_timeout(40)
        f = out / 'tmp.png'
        pg.screenshot(path=str(f))
        return np.asarray(Image.open(f).convert('RGB')).astype(int)
    for s in fakes:
        o = orig_of(s)
        if not o:
            continue
        a, c = shot(F / f'{o}.svg'), shot(F / 'fake' / f'{s}.svg')
        d = np.abs(a - c).sum(2) > 60
        area = float(d.mean())
        ys, xs = np.nonzero(d)
        bbox = [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] if len(xs) else None
        res[s] = {'orig': o, 'area': round(area, 4), 'bbox': bbox, 'focus': [int((bbox[0] + bbox[2]) / 2), int((bbox[1] + bbox[3]) / 2)] if bbox else None}
    b.close()
(ROOT / 'autopilot' / 'longv3' / 'fake_audit.json').write_text(json.dumps(res, indent=1))
print(len(res), 'geprüft')
