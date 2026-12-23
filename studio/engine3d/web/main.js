// Boot: loads the timeline (from film3d.py) and the episode's scene.js, then renders single frames on request.
import {Kit} from './stage.js';
window.err = null; window.ready = false;
const fail = (e) => { window.err = String((e && e.stack) || e); console.error(e); };
window.addEventListener('error', (e) => fail(e.error || e.message)); window.addEventListener('unhandledrejection', (e) => fail(e.reason));
try {
  for (const f of ['400 40px Anton', '400 40px Alfa', '800 40px Poppins', '400 40px Bangers', '400 40px Kalam']) await document.fonts.load(f, 'ABCabc123');
  const tl = await (await fetch('/timeline.json')).json(), scene = await import('/scene.js?' + tl.stamp), kit = new Kit(tl, tl.meta || {});
  await scene.default(kit.api()); if (!kit.shots.length) throw new Error('scene.js: at least one cam() shot is needed'); if (kit.shots[0].t > 0.01) kit.shots[0].t = 0;
  for (let i = 0; i < 200 && (kit.loaded || 0) < (kit.waiting || []).length; i++) await new Promise((r) => setTimeout(r, 25));
  window.kit = kit; document.body.appendChild(kit.cv);
  /** jpeg (base64) of the frame at second t */
  window.shot = (t, q = 0.93) => { kit.frame(t); return kit.cv.toDataURL('image/jpeg', q).slice(23); };
  window.info = () => ({T: kit.T, sounds: kit.sounds, shots: kit.shots.map((s) => s.t), warn: [...kit.warn, ...kit.tl.warn], tris: kit.gl.info.render.triangles, calls: kit.gl.info.render.calls});
  kit.frame(0); window.ready = true;
} catch (e) { fail(e); }
