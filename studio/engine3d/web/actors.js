// Studio 3D – characters: people (own chunky toon design), animals, slime. All rigged, blinking and breathing by default.
import {THREE, D, clamp, lerp, smooth, EASE, wob, rng, mat, flat, mesh, place, g, geo, Obj, Track, tex} from './core.js';

// ------------------------------------------------------------------ expressions
// bY brow height, bT brow tilt (+ angry), bA one brow up, lid upper lid 0-1, ll lower lid, es eye size, ps pupil size,
// s smile (-1..1), o mouth open 0-1, w mouth width, side one-sided smile, teeth clenched, blush, tear, sweat, arc closed-eye arc (1 happy, -1 sad)
export const FACE = {
  neutral: {s: 0.3}, blank: {lid: 0.3, s: 0, w: 0.7}, smile: {s: 0.85, ll: 0.22, blush: 0.5, bY: 0.15},
  happy: {bY: 0.3, bT: -5, ll: 0.3, s: 1, o: 0.55, w: 1.08, blush: 0.7}, laugh: {bY: 0.35, lid: 1, arc: 1, s: 1, o: 0.95, w: 1.14, blush: 0.8},
  sad: {bY: 0.15, bT: -24, lid: 0.3, s: -0.75, w: 0.8}, cry: {bY: 0.25, bT: -28, lid: 0.25, s: -0.8, o: 0.55, w: 1.05, tear: 1},
  angry: {bY: -0.4, bT: 26, lid: 0.2, ll: 0.15, s: -0.65, w: 0.9, ps: 0.85}, shout: {bY: -0.35, bT: 26, ll: 0.1, s: -0.3, o: 1, w: 1.1, ps: 0.8},
  shock: {bY: 0.8, bT: -8, es: 1.24, ps: 0.66, s: 0, o: 0.95, w: 0.62}, scared: {bY: 0.6, bT: -24, es: 1.16, ps: 0.62, s: -0.45, o: 0.42, w: 1.15, teeth: 1, sweat: 1},
  worried: {bY: 0.35, bT: -20, es: 1.05, ps: 0.85, s: -0.4, w: 0.7, sweat: 1}, awe: {bY: 0.6, bT: -6, es: 1.2, ps: 1.25, s: 0.35, o: 0.55, w: 0.62},
  smug: {bY: 0.1, bA: 0.7, lid: 0.45, s: 0.85, side: 1, w: 0.9}, suspicious: {bY: -0.15, bT: 10, bA: 0.4, lid: 0.48, ll: 0.3, s: -0.2, w: 0.65},
  sleepy: {lid: 0.62, s: 0, w: 0.6}, sleep: {lid: 1, arc: -1, s: 0.15, o: 0.16, w: 0.38}, determined: {bY: -0.28, bT: 18, lid: 0.12, s: -0.1, w: 0.75},
  evil: {bY: -0.2, bT: 24, ll: 0.32, s: 1, o: 0.32, w: 1.25, ps: 0.8}, love: {bY: 0.4, bT: -8, ps: 1.45, es: 1.1, s: 0.9, o: 0.3, w: 0.9, blush: 1},
  pain: {bY: -0.1, bT: 20, lid: 1, arc: -1, s: -0.6, o: 0.42, w: 1.1, teeth: 1}, dizzy: {bY: 0.3, bT: -14, es: 1.1, ps: 0.7, s: -0.2, o: 0.4, w: 0.8, roll: 1},
  sneeze: {bY: 0.5, bT: -22, lid: 1, arc: -1, s: 0.1, o: 0.8, w: 0.8}, closed: {lid: 1, arc: -1, s: 0.25, w: 0.8},
};
const F0 = {bY: 0, bT: 0, bA: 0, lid: 0.1, ll: 0, es: 1, ps: 1, s: 0, o: 0, w: 1, side: 0, teeth: 0, blush: 0, tear: 0, sweat: 0, arc: 0, roll: 0};
const FK = Object.keys(F0);
const faceVec = (n) => { const f = {...F0, ...(typeof n === 'string' ? FACE[n] : n)}; if (typeof n === 'string' && !FACE[n]) throw new Error(`expression "${n}" unknown: ${Object.keys(FACE).join(' ')}`); return FK.map((k) => f[k]); };

const INK = '#1a1226';
/** eyes + brows + mouth on the front (+z) of an ellipsoid head W x H x Z */
class Face {
  constructor(head, W, H, Z, o = {}) {
    this.W = W; this.H = H; this.Z = Z; this.o = o; this.head = head;
    const ex = (o.eyeX ?? 0.34) * W, ey = (o.eyeY ?? 0.08) * H, er = (o.eye ?? 0.26) * W;
    this.ex = ex; this.ey = ey; this.er = er; this.eyes = [];
    const lidMat = mat(o.lidColor || o.skin || '#f7c59f'), white = mat(o.eyeWhite || '#ffffff', {rim: 0.05, glow: 0.62, glowColor: '#f2f6ff'});
    for (const sd of [-1, 1]) {
      const e = new THREE.Group(); const z = this.surf(sd * ex, ey);
      e.position.set(sd * ex, ey, z - er * 0.12); e.rotation.y = sd * (o.eyeTurn ?? 13) * D; head.add(e);
      const b = new THREE.Group(); e.add(b);
      b.add(mesh(g.ball(28), white, {shadow: false}));
      const pu = new THREE.Group(); b.add(pu);
      if (o.iris) pu.add(place(mesh(g.ball(20), flat(o.iris), {ink: false}), {size: [0.7, 0.7, 0.2], at: [0, 0, -0.03]}));
      pu.add(place(mesh(g.ball(20), flat(INK), {ink: false}), {size: [0.54, 0.54, 0.26]}));
      pu.add(place(mesh(g.ball(12), flat('#ffffff'), {ink: false}), {size: [0.17, 0.17, 0.12], at: [0.18, 0.22, 0.22]}));
      pu.add(place(mesh(g.ball(10), flat('#ffffff'), {ink: false}), {size: [0.08, 0.08, 0.08], at: [-0.17, -0.19, 0.22]}));
      const up = place(mesh(g.half(28), lidMat, {shadow: false}), {size: 1.07}), lo = place(mesh(g.half(28), lidMat, {shadow: false}), {size: 1.06});
      b.add(up, lo);
      const arc = place(mesh(g.torus(0.82, 0.12, 180, 20), flat(INK), {ink: false}), {at: [0, 0, 0.9]}); const ag = new THREE.Group(); ag.add(arc); e.add(ag);
      const br = new THREE.Group(); head.add(br);
      if (o.brow !== false) br.add(place(mesh(g.cap(0.21, 1.05, 12), mat(o.brow || '#3a2416'), {shadow: false}), {rot: [0, 0, 90]}));
      const bl = place(mesh(g.disc(1, 24), flat(o.blush || '#ff7d8c', {alpha: 0.55}), {ink: false}), {at: [sd * ex * 1.72, ey - er * 1.42, 0]});
      bl.position.z = this.surf(bl.position.x, bl.position.y) + 0.012; bl.rotation.y = sd * 32 * D; head.add(bl);
      const tr = place(mesh(g.ball(12), mat('#7fd4ff', {glow: 0.25}), {ink: true}), {size: er * 0.24}); head.add(tr);
      this.eyes.push({sd, e, b, pu, up, lo, ag, arc, br, bl, tr});
    }
    this.sw = place(mesh(g.ball(12), mat('#8fdcff', {glow: 0.25}), {ink: true}), {size: [er * 0.26, er * 0.4, er * 0.2]}); head.add(this.sw);
    // mouth: 4 ribbons rebuilt every frame
    const n = 26; this.n = n; this.m = {};
    for (const [k, c, z] of [['line', INK, 0.010], ['in', o.mouthIn || '#6d1626', 0.013], ['tongue', '#f2707c', 0.015], ['teeth', '#ffffff', 0.017]]) {
      const b = new THREE.BufferGeometry(), R = 7; this.rows = R; b.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * R * 3), 3));
      const idx = []; for (let r = 0; r < R - 1; r++) for (let i = 0; i < n - 1; i++) { const a = r * n + i; idx.push(a, a + n, a + 1, a + 1, a + n, a + n + 1); } b.setIndex(idx);
      const m = new THREE.Mesh(b, flat(c, {side: THREE.DoubleSide})); m.frustumCulled = false; head.add(m); this.m[k] = {m, b, z};
    }
    this.my = (o.mouthY ?? -0.42) * H; this.mw = (o.mouthW ?? 0.36) * W; this.mz = o.mouthZ || 0; this.jaw = 1;
  }
  surf(x, y) { if (this.o.surf) return this.o.surf(x, y); return this.Z * Math.sqrt(Math.max(0.02, 1 - (x / this.W) ** 2 - (y / this.H) ** 2)); }
  ribbon(k, up, lo, on) {
    const {m, b, z} = this.m[k]; m.visible = on; if (!on) return;
    const p = b.attributes.position, n = this.n, R = this.rows;
    for (let i = 0; i < n; i++) { const u = (i / (n - 1)) * 2 - 1; const [xu, yu] = up(u), [xl, yl] = lo(u);
      for (let r = 0; r < R; r++) { const q = r / (R - 1), x = lerp(xu, xl, q), y = lerp(yu, yl, q); p.setXYZ(r * n + i, x, y, (this.mz ? this.mz - x * x * 0.8 : this.surf(x, y)) + z); } }
    p.needsUpdate = true;
  }
  /** v = expression vector, gaze [x,y] in -1..1, blink 0-1, talk 0-1 */
  set(v, gaze, blink, talk, t) {
    const f = {}; FK.forEach((k, i) => { f[k] = v[i]; });
    const er = this.er, lid = Math.max(f.lid, blink), closed = lid > 0.93;
    for (const E of this.eyes) {
      const s = E.sd; const k = er * f.es;
      E.e.position.y = this.ey; E.b.visible = !closed; E.ag.visible = closed; E.b.scale.set(k, k * 1.2, k * 0.62);
      E.ag.scale.set(k, k, k * 0.6); const happy = f.arc > 0.3; E.arc.rotation.z = happy ? 0 : Math.PI; E.arc.scale.y = happy ? 0.85 : 0.45; E.arc.position.y = happy ? -0.25 : 0.2;
      let gx = clamp(gaze[0], -1, 1) * 0.52 - s * 0.05, gy = clamp(gaze[1], -1, 1) * 0.5;
      if (f.roll > 0.3) { gx = Math.cos(t * 9 + s) * 0.45; gy = Math.sin(t * 9 + s) * 0.45; }
      E.pu.position.set(gx, gy, Math.sqrt(Math.max(0.1, 1 - gx * gx - gy * gy)) * 0.93); E.pu.rotation.set(-gy * 0.9, gx * 0.9, 0); E.pu.scale.setScalar(f.ps);
      E.up.rotation.x = lerp(-95, 62, clamp(lid)) * D; E.up.visible = lid > 0.02; E.up.rotation.z = -s * f.bT * 0.5 * D * (lid > 0.12 ? 1 : 0);
      E.lo.rotation.x = (180 + lerp(95, 12, clamp(f.ll))) * D; E.lo.visible = f.ll > 0.02;
      const by = this.ey + er * (1.62 * Math.max(1, f.es) + 0.62 * f.bY + (f.bA && s > 0 ? f.bA * 0.75 : 0)), bx = s * this.ex * 1.02;
      E.br.position.set(bx, by, this.surf(bx, by) + er * 0.16); E.br.rotation.set(0, s * 14 * D, s * (f.bT + (s < 0 ? f.bA * 8 : 0) - 4) * D); E.br.scale.setScalar(er * 0.62);
      E.bl.visible = f.blush > 0.05; E.bl.scale.set(er * 0.72, er * 0.5, 1); E.bl.material.opacity = 0.6;
      E.tr.visible = f.tear > 0.3; if (E.tr.visible) { const u = (t * 1.4 + (s > 0 ? 0.5 : 0)) % 1, ty = this.ey - er * (0.9 + u * 3.6), tx = s * this.ex * (1.1 + u * 0.25); E.tr.position.set(tx, ty, this.surf(tx, ty) + 0.02); E.tr.scale.setScalar(er * 0.27 * Math.min(1, u * 5) * (1 - u * 0.4)); }
    }
    this.sw.visible = f.sweat > 0.3; if (this.sw.visible) { const u = (t * 0.7) % 1, x = this.W * 0.72, y = this.H * (0.62 - u * 0.5); this.sw.position.set(x, y, this.surf(x, y) + 0.03); }
    // mouth
    const o = clamp(Math.max(f.o * (talk != null ? 0.25 : 1), talk || 0)), W = this.mw * f.w * (1 - 0.18 * (talk || 0)), H = this.H;
    const c0 = f.s * 0.17 * H, y0 = this.my + (f.side ? 0 : 0) - f.s * 0.05 * H + o * 0.09 * H, op = o * 0.42 * H * (this.o.mouthOpen ?? 1);
    const tilt = f.side * 0.1 * H, th = 0.017 * H + 0.012 * H * (1 - o);
    const cx = f.side * 0.1 * W;
    const upY = (u) => y0 + c0 * (u * u) + tilt * u - (o > 0.02 ? 0.05 * H * o * (1 - u * u) * (f.s < 0.2 ? -1.2 : 0.4) : 0);
    const loY = (u) => upY(u) - op * Math.sqrt(Math.max(0, 1 - u * u)) * 1.02;
    const X = (u) => cx + u * W;
    const rnd = (u) => Math.sqrt(Math.max(0, 1 - Math.abs(u) ** 8));
    if (o < 0.03) this.ribbon('line', (u) => [X(u), upY(u) + th * rnd(u)], (u) => [X(u), upY(u) - th * rnd(u)], true);
    else this.ribbon('line', (u) => [X(u * 1.07), upY(u) + th * 1.5 * rnd(u)], (u) => [X(u * 1.07), loY(u) - th * 1.5 * rnd(u)], true);
    this.ribbon('in', (u) => [X(u), upY(u)], (u) => [X(u), loY(u)], o >= 0.03);
    const tq = Math.min(op * 0.45, 0.055 * H);
    this.ribbon('teeth', (u) => [X(u * 0.93), Math.max(loY(u * 0.93), upY(u * 0.93) - th * 0.3)], (u) => [X(u * 0.93), f.teeth > 0.5 ? loY(u * 0.93) + th * 0.3 : Math.max(loY(u * 0.93), upY(u * 0.93) - tq)], o > 0.12 && (f.s > 0.15 || f.teeth > 0.5 || f.s < -0.2));
    this.ribbon('tongue', (u) => { const v = u * 0.62; return [X(v), Math.max(loY(v), loY(v) + op * 0.36 * Math.sqrt(Math.max(0, 1 - u * u)))]; }, (u) => { const v = u * 0.62; return [X(v), loY(v)]; }, o > 0.3 && f.teeth < 0.5);
  }
}

// ------------------------------------------------------------------ hair + hats (origin = head centre)
function hairOn(h, style, col, W, H, Z) {
  if (!style || style === 'bald') return null;
  const m = mat(col), G = new THREE.Group(), add = (...a) => { const x = mesh(...a); G.add(x); return x; }, R = rng(style.length * 7 + 3);
  const cap = (k = 1.06, dy = 0.055, dz = -0.075) => add(geo('hairdome', () => new THREE.SphereGeometry(1, 40, 24, 0, TAU, 0, Math.PI * 0.6)), m, {size: [W * k, H * (k - 0.01), Z * (k - 0.02)], at: [0, dy, dz]});
  if (style === 'ring') { for (const s of [-1, 1]) add(g.ball(), m, {size: [W * 0.28, H * 0.34, Z * 0.62], at: [s * W * 0.86, -0.02, -0.08]}); add(g.ball(), m, {size: [W * 0.92, H * 0.36, Z * 0.5], at: [0, -0.03, -Z * 0.62]}); }
  else if (style === 'mohawk') { for (let i = 0; i < 6; i++) add(g.cone(0.085, 0.26, 12), m, {at: [0, H * (0.98 - Math.abs(i - 1.6) * 0.075), Z * (0.52 - i * 0.24)], rot: [38 - i * 22, 0, 0]}); }
  else {
    cap();
    if (style === 'short' || style === 'long' || style === 'pony' || style === 'bun') for (const [x, y, r, a] of [[-0.52, 0.66, 0.27, 24], [-0.1, 0.78, 0.3, 8], [0.36, 0.74, 0.29, -14], [0.68, 0.55, 0.2, -34]]) add(g.ball(20), m, {size: [W * r * 1.35, H * r * 0.62, Z * 0.2], at: [W * x, H * y, Z * Math.sqrt(Math.max(0.05, 1 - x * x * 0.95 - y * y * 0.8)) * 1.0], rot: [-18, x * 40, a]});
    if (style === 'side') { add(g.ball(24), m, {size: [W * 0.78, H * 0.28, Z * 0.36], at: [W * 0.18, H * 0.8, Z * 0.5], rot: [-14, 0, -14]}); add(g.ball(20), m, {size: [W * 0.3, H * 0.2, Z * 0.25], at: [-W * 0.62, H * 0.6, Z * 0.56], rot: [0, -30, 32]}); }
    if (style === 'messy') for (let i = 0; i < 15; i++) { const a = R() * 6.28, r = 0.15 + R() * 0.72, x = Math.cos(a) * r, z = Math.sin(a) * r - 0.12, y = Math.sqrt(Math.max(0, 1 - x * x - z * z)); add(g.cone(0.085, 0.24, 10), m, {at: [x * W * 1.02, y * H * 1.05 + 0.05, z * Z * 1.04 - 0.05], rot: [z * 75 + (R() - 0.5) * 30, 0, -x * 80 + (R() - 0.5) * 40]}); }
    if (style === 'curly') for (let i = 0; i < 34; i++) { const y = 0.05 + (i / 34) * 0.98, a = i * 2.4, r = Math.sqrt(Math.max(0, 1 - y * y)), x = Math.cos(a) * r, z = Math.sin(a) * r; if (z > 0.55 && y < 0.62) continue; add(g.ball(16), m, {size: 0.105 + R() * 0.03, at: [x * W * 1.06, y * H * 1.06 + 0.02, z * Z * 1.02 - 0.05]}); }
    if (style === 'long') { add(g.ball(28), m, {size: [W * 1.08, H * 1.12, Z * 0.62], at: [0, -H * 0.42, -Z * 0.48]}); for (const s of [-1, 1]) add(g.cap(0.085, 0.42, 14), m, {at: [s * W * 0.95, -H * 0.45, -0.02], rot: [0, 0, s * 5]}); }
    if (style === 'bun') add(g.ball(24), m, {size: 0.17, at: [0, H * 1.12, -Z * 0.35]});
    if (style === 'pony') { add(g.ball(18), m, {size: 0.1, at: [0, H * 0.55, -Z * 1.05]}); add(g.ball(24), m, {size: [0.12, 0.27, 0.12], at: [0, H * 0.12, -Z * 1.28], rot: [-16, 0, 0]}); }
  }
  h.add(G); return G;
}
function hatOn(h, kind, col, W, H, Z) {
  const G = new THREE.Group(), add = (...a) => { const x = mesh(...a); G.add(x); return x; };
  // tilt: front edge up, so the eyes stay free
  const dome = (c, k = 1.12, y = 0.3, o = {}) => add(g.half(36), mat(c, {side: THREE.DoubleSide}), {size: [W * k, H * (o.h ?? 0.86), Z * k * 1.05], at: [0, H * y, -0.015], rot: [-(o.tilt ?? 14), 0, 0]});
  const band = (c, k, y, t = 0.05, tilt = 14) => add(g.torus(1, t, 360, 44), mat(c), {size: [W * k, Z * k * 1.05, W * 0.9], at: [0, H * y, -0.015], rot: [90 - tilt, 0, 0]});
  if (kind === 'soldier') { dome(col || '#5f6b4a', 1.2, 0.32, {h: 0.9}); band(col || '#5f6b4a', 1.23, 0.32, 0.045); }
  else if (kind === 'pilot') { const c = col || '#7a4a2a'; dome(c, 1.1, 0.2, {h: 0.96, tilt: 26}); for (const s of [-1, 1]) add(g.ball(20), mat(c), {size: [0.06, 0.17, 0.13], at: [s * W * 1.04, -H * 0.06, -0.02]}); for (const s of [-1, 1]) { add(g.torus(0.095, 0.028, 360, 28), mat('#d9c08a'), {at: [s * 0.118, H * 0.79, Z * 0.72], rot: [-46, s * 12, 0]}); add(g.disc(0.095, 28), mat('#9fe0f5', {glow: 0.35}), {ink: false, at: [s * 0.118, H * 0.79, Z * 0.725], rot: [-46, s * 12, 0]}); } }
  else if (kind === 'knight') { const c = col || '#c3ccd8'; dome(c, 1.14, 0.26, {h: 0.98, tilt: 16}); band('#9aa6b8', 1.16, 0.26, 0.055, 16); add(g.box(0.05, 0.24, 0.05, 0.02), mat('#9aa6b8'), {at: [0, H * 0.36, Z * 1.13], rot: [-10, 0, 0]}); for (let i = 0; i < 5; i++) add(g.ball(18), mat('#e8384f'), {size: [0.07, 0.17 - i * 0.012, 0.1], at: [0, H * (1.4 - i * 0.12 - (i === 0 ? 0.07 : 0)), Z * (0.26 - i * 0.36)], rot: [-24 - i * 22, 0, 0]}); }
  else if (kind === 'viking') { dome(col || '#9aa3ad', 1.13, 0.32, {h: 0.88}); band('#b98a3a', 1.15, 0.32, 0.06); add(g.box(0.05, 0.2, 0.05, 0.02), mat('#b98a3a'), {at: [0, H * 0.36, Z * 1.13], rot: [-10, 0, 0]}); add(g.torus(1, 0.045, 180, 30), mat('#b98a3a'), {size: [W * 1.13, H * 0.9, 0.8], at: [0, H * 0.32, -0.02], rot: [-14, 0, 0]}); }
  else if (kind === 'horns') { hatOn(h, 'viking', col, W, H, Z); for (const s of [-1, 1]) { const X0 = [0, 0.17, 0.29, 0.3], Y0 = [0, 0.03, 0.17, 0.38], c = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(X0.map((x, i) => new THREE.Vector3(s * x, Y0[i], 0))), 20, 0.08, 14), p = c.attributes.position, cv = new THREE.CatmullRomCurve3(X0.map((x, i) => new THREE.Vector3(s * x, Y0[i], 0))); for (let i = 0; i < p.count; i++) { const u = Math.floor(i / 15) / 20, q = 1 - u * 0.88, C = cv.getPointAt(u); p.setXYZ(i, C.x + (p.getX(i) - C.x) * q, C.y + (p.getY(i) - C.y) * q, p.getZ(i) * q); } c.computeVertexNormals(); G.add(mesh(c, mat('#f8ecd0'), {at: [s * W * 1.0, H * 0.55, -0.02]})); } }
  else if (kind === 'cap') { const c = col || '#e8384f'; dome(c, 1.1, 0.4, {h: 0.74, tilt: 8}); add(g.ball(28), mat(c), {size: [W * 0.76, 0.032, Z * 0.7], at: [0, H * 0.55, Z * 1.02], rot: [4, 0, 0]}); add(g.ball(10), mat('#ffffff'), {size: 0.035, at: [0, H * 1.13, -0.05]}); }
  else if (kind === 'officer') { const c = col || '#39466b'; add(g.cyl(1.24, 1.0, 1, 40), mat(c), {size: [W * 1.0, 0.17, Z * 1.08], at: [0, H * 1.0, -0.05], rot: [-8, 0, 0]}); add(g.cyl(1.02, 1.04, 1, 40), mat('#1b2036'), {size: [W * 0.98, 0.11, Z * 1.06], at: [0, H * 0.74, -0.03], rot: [-8, 0, 0]}); add(g.ball(28), mat('#14161f'), {size: [W * 0.72, 0.028, Z * 0.46], at: [0, H * 0.67, Z * 0.98], rot: [16, 0, 0]}); add(g.ball(14), mat('#f2c230', {glow: 0.2}), {size: [0.05, 0.05, 0.025], at: [0, H * 1.0, Z * 1.12]}); }
  else if (kind === 'crown') { add(g.cyl(1, 0.94, 1, 40), mat('#f6c12c', {glow: 0.12}), {size: [W * 0.78, 0.16, Z * 0.8], at: [0, H * 0.98, 0]}); for (let i = 0; i < 7; i++) { const a = i / 7 * 6.283; add(g.cone(0.07, 0.17, 4), mat('#f6c12c', {glow: 0.12}), {at: [Math.sin(a) * W * 0.72, H * 1.3, Math.cos(a) * Z * 0.74]}); add(g.ball(12), mat(['#e8384f', '#3f8cff', '#36c98a'][i % 3], {glow: 0.3}), {size: 0.035, at: [Math.sin(a + 0.45) * W * 0.79, H * 0.98, Math.cos(a + 0.45) * Z * 0.81]}); } }
  else if (kind === 'wizard') { const c = col || '#4b3bb3'; add(g.cyl(1, 1.05, 1, 40), mat(c), {size: [W * 1.5, 0.04, Z * 1.5], at: [0, H * 0.7, -0.03], rot: [-9, 0, 0]}); add(g.latheHard([[0.36, 0], [0.3, 0.2], [0.2, 0.42], [0.08, 0.66], [0, 0.72]], 32), mat(c), {at: [0, H * 0.7, -0.03], rot: [-12, 0, -8]}); add(g.torus(0.345, 0.03, 360, 36), mat('#f2c230'), {at: [0, H * 0.79, -0.03], rot: [80, 0, 0]}); }
  else if (kind === 'chef') { add(g.cyl(1, 1, 1, 36), mat('#ffffff'), {size: [W * 0.84, 0.2, Z * 0.86], at: [0, H * 1.0, -0.03]}); for (let i = 0; i < 6; i++) { const a = i / 6 * 6.28; add(g.ball(20), mat('#ffffff'), {size: 0.18, at: [Math.sin(a) * 0.2, H * 1.5, Math.cos(a) * 0.18 - 0.03]}); } add(g.ball(20), mat('#ffffff'), {size: 0.22, at: [0, H * 1.6, -0.03]}); }
  else if (kind === 'beanie') { const c = col || '#ff8a3d'; dome(c, 1.12, 0.38, {h: 0.84}); band(c, 1.08, 0.46, 0.1); add(g.ball(20), mat('#ffffff'), {size: 0.1, at: [0, H * 1.24, -0.1]}); }
  else if (kind === 'santa') { band('#ffffff', 0.98, 0.6, 0.13, 10); add(g.latheHard([[0.38, 0], [0.33, 0.18], [0.2, 0.36], [0.07, 0.5], [0, 0.52]], 32), mat('#e02f3c'), {at: [0, H * 0.6, -0.03], rot: [-8, 0, -14]}); add(g.ball(20), mat('#ffffff'), {size: 0.1, at: [0.17, H * 1.8, -0.08]}); }
  else if (kind === 'hard') { const c = col || '#ffc928'; dome(c, 1.14, 0.42, {h: 0.78, tilt: 6}); add(g.cyl(1, 1.02, 1, 40), mat(c), {size: [W * 1.28, 0.035, Z * 1.32], at: [0, H * 0.46, 0], rot: [-6, 0, 0]}); add(g.box(0.1, 0.05, Z * 1.5, 0.02), mat(c), {at: [0, H * 1.17, -0.04]}); }
  else if (kind === 'roman') { const c = col || '#d9a441'; dome(c, 1.14, 0.28, {h: 0.95, tilt: 16}); band(c, 1.16, 0.28, 0.045, 16); for (const s of [-1, 1]) add(g.box(0.05, 0.3, 0.18, 0.03), mat(c), {at: [s * W * 1.05, -H * 0.16, Z * 0.2]}); for (let i = 0; i < 9; i++) add(g.box(0.07, 0.2, 0.1, 0.02), mat('#c8242f'), {at: [0, H * 1.1 * Math.cos((i - 3.0) * 0.3) + H * 0.22, -Z * 1.16 * Math.sin((i - 3.0) * 0.3)], rot: [-(i - 3.0) * 17, 0, 0]}); }
  else if (kind === 'bicorne') { const c = col || '#20232e'; add(g.slab([[-0.62, 0], [-0.4, 0.2], [-0.16, 0.34], [0, 0.37], [0.16, 0.34], [0.4, 0.2], [0.62, 0], [0.3, -0.03], [0, -0.05], [-0.3, -0.03]], 0.4, 0.1), mat(c), {at: [0, H * 0.72, -0.02], rot: [-6, 0, 0]}); for (const [r, q, z] of [[0.07, '#c8242f', 0], [0.045, '#ffffff', 0.012], [0.024, '#2d5fd0', 0.024]]) add(g.ball(18), mat(q), {size: [r, r, 0.025], at: [0, H * 1.2, 0.2 + z], ink: r > 0.05}); }
  else if (kind === 'top') { const c = col || '#1d1f2b'; add(g.cyl(1, 1.02, 1, 40), mat(c), {size: [W * 1.3, 0.035, Z * 1.32], at: [0, H * 0.72, -0.03], rot: [-6, 0, 0]}); add(g.cyl(1.04, 0.96, 1, 40), mat(c), {size: [W * 0.84, 0.46, Z * 0.86], at: [0, H * 1.26, -0.05], rot: [-6, 0, 0]}); add(g.cyl(1, 1, 1, 40), mat('#c8242f'), {size: [W * 0.855, 0.08, Z * 0.875], at: [0, H * 0.84, -0.035], rot: [-6, 0, 0]}); }
  else if (kind === 'cowboy') { const c = col || '#a8703a'; add(g.ball(40), mat(c), {size: [W * 1.7, 0.05, Z * 1.5], at: [0, H * 0.72, -0.02], rot: [-8, 0, 0]}); add(g.ball(30), mat(c), {size: [W * 0.88, 0.3, Z * 0.92], at: [0, H * 0.96, -0.04]}); add(g.torus(1, 0.05, 360, 40), mat('#4a2c14'), {size: [W * 0.9, Z * 0.95, 0.8], at: [0, H * 0.82, -0.03], rot: [82, 0, 0]}); }
  else if (kind === 'beret') { const c = col || '#5b2333'; add(g.ball(36), mat(c), {size: [W * 1.24, H * 0.26, Z * 1.22], at: [0.03, H * 0.92, -0.05], rot: [-12, 0, -7]}); add(g.cyl(1, 1.03, 1, 40), mat(shade(c, 0.72)), {size: [W * 0.94, 0.08, Z * 0.98], at: [0, H * 0.74, -0.03], rot: [-10, 0, 0]}); }
  else throw new Error(`hat "${kind}" unknown: soldier pilot knight viking horns cap officer crown wizard chef beanie santa hard roman bicorne top cowboy beret`);
  h.add(G); return G;
}

// ------------------------------------------------------------------ poses: degrees; R/L = the character's own right / left
// ax arm forward, az arm out, ay twist, e elbow; l leg forward, lo leg out, k knee; lean, side, tw spine; hP hY hR head; rx rz ry whole body; px py pz offset
const P0 = {axR: 0, azR: 9, ayR: 0, eR: 14, axL: 0, azL: 9, ayL: 0, eL: 14, lR: 0, loR: 2, kR: 0, lL: 0, loL: 2, kL: 0, lean: 0, side: 0, tw: 0, hP: 0, hY: 0, hR: 0, rx: 0, ry: 0, rz: 0, px: 0, py: 0, pz: 0, sq: 0, air: 0, sR: 0, sL: 0};
const PK = Object.keys(P0);
const both = (o) => { const r = {}; for (const [k, v] of Object.entries(o)) { if (/^(ax|az|ay|e|l|lo|k)$/.test(k)) { r[k + 'R'] = v; r[k + 'L'] = v; } else r[k] = v; } return r; };
const S = Math.sin, TAU = 6.2832;
/** f(s seconds since start, u 0-1, o options) -> partial pose. hold: stays until the next action (or o.until) */
export const ACT = {
  wave: {dur: 1.6, f: (s) => ({azR: 142, eR: 26 + S(s * 13) * 26, ayR: -80, hR: -5, side: -3}), x: 'smile'},
  waveBoth: {dur: 1.8, f: (s) => both({az: 145 + S(s * 12) * 16, e: 18, py: Math.abs(S(s * 6)) * 0.05}), x: 'happy'},
  point: {dur: 1.4, hold: 1, f: (s, u, o) => ({axR: o.up ? 150 : 88, azR: o.side ? 70 : 6, eR: 2, lean: 5, tw: 12})},
  pointL: {dur: 1.4, hold: 1, f: (s, u, o) => ({axL: o.up ? 150 : 88, azL: o.side ? 70 : 6, eL: 2, lean: 5, tw: -12})},
  cheer: {dur: 1.8, f: (s) => both({az: 158 + S(s * 14) * 10, e: 12, py: Math.abs(S(s * 7.5)) * 0.2, air: 1, l: S(s * 7.5) * 10, k: 14}), x: 'happy', snd: 'boing'},
  jump: {dur: 0.85, f: (s, u, o) => { const h = o.h ?? 0.55; if (u < 0.2) { const q = u / 0.2; return both({l: 48 * q, k: 88 * q, lean: 22 * q, ax: -40 * q}); } if (u < 0.78) { const v = (u - 0.2) / 0.58; return both({py: 4 * h * v * (1 - v), air: 1, az: 130, e: 10, l: 20 * S(v * 3.14), k: 46 * S(v * 3.14)}); } const q = 1 - (u - 0.78) / 0.22; return both({l: 44 * q, k: 82 * q, lean: 18 * q, az: 40 * q}); }, snd: 'boing'},
  shock: {dur: 0.9, f: (s, u) => { const k = Math.exp(-u * 3.2), j = u < 0.3 ? S(u / 0.3 * 3.14) : 0; return both({py: j * 0.24, air: j > 0 ? 1 : 0, az: 62 * k + 18, e: 40, ay: -60, lean: -14 * k, hP: -8 * k, l: 6, k: 10}); }, x: 'shock', snd: 'boing'},
  panic: {dur: 2, hold: 1, f: (s) => ({axR: 150 + S(s * 17) * 24, axL: 150 - S(s * 17) * 24, azR: 26, azL: 26, eR: 44, eL: 44, side: S(s * 11) * 7, hY: S(s * 9) * 26, py: Math.abs(S(s * 11)) * 0.05, lR: S(s * 15) * 16, lL: -S(s * 15) * 16, kR: 14, kL: 14}), x: 'scared'},
  sneeze: {dur: 1.5, f: (s, u) => { if (u < 0.5) { const q = EASE.inOut(u / 0.5), j = S(u * 34) * 2 * q; return both({lean: -17 * q, hP: -26 * q + j, ax: 24 * q, az: 26 * q, e: 100 * q}); } const v = (u - 0.5) / 0.5, k = Math.exp(-v * 4.2); return both({lean: 48 * k, hP: 30 * k, ax: 40 * k, az: 34 * k, e: 70 * k, py: v < 0.2 ? 0.1 : 0, l: 14 * k, k: 26 * k}); }, x: 'sneeze', snd: ['swish', 0.5, 'boom', 0.5]},
  laugh: {dur: 1.8, f: (s) => both({lean: -9 + S(s * 19) * 3.4, hP: -13 + S(s * 19) * 4, ax: 38, az: 16, e: 96, py: Math.abs(S(s * 9.5)) * 0.02}), x: 'laugh'},
  cry: {dur: 2, hold: 1, f: (s) => both({lean: 14, hP: 15, ax: 62, az: 20, ay: 24, e: 132, side: S(s * 14) * 1.6}), x: 'cry'},
  think: {dur: 2, hold: 1, f: (s) => ({axR: 50, azR: 2, ayR: 22, eR: 124, axL: 32, azL: -6, ayL: 40, eL: 92, hR: 9, hP: -5, tw: -6 + S(s * 1.4) * 2}), x: 'suspicious'},
  facepalm: {dur: 1.8, hold: 1, f: (s, u) => ({axR: 84, azR: 0, ayR: 30, eR: 122, hP: 20 + S(s * 3) * 2, hY: S(s * 6) * 5, lean: 8}), x: 'closed'},
  shrug: {dur: 1.3, f: (s, u) => { const k = S(clamp(u * 1.2) * 3.14); return both({ax: 14 * k, az: 42 * k + 6, ay: -64 * k, e: 84 * k, hR: 11 * k, py: 0.02 * k}); }, x: 'blank'},
  hips: {dur: 2, hold: 1, f: () => both({ax: -14, az: 46, ay: 62, e: 92}), x: 'smug'},
  cross: {dur: 2, hold: 1, f: () => ({axR: 44, azR: -6, ayR: 66, eR: 104, axL: 36, azL: -6, ayL: 66, eL: 104, lean: -4}), x: 'suspicious'},
  salute: {dur: 1.6, hold: 1, f: (t, n, o, A) => ({...({adult: {axR: 16, ayR: 77, azR: 121, eR: 87, sR: 0.35}, big: {axR: 23, ayR: 80, azR: 136, eR: 62, sR: 0.35}, kid: {axR: 18, ayR: 72, azR: 115, eR: 68, sR: 0.65}}[A?.spec?.build] || {axR: 19, ayR: 74, azR: 119, eR: 69, sR: 0.5}), lean: -3, hP: -3}), x: 'determined'},
  sit: {dur: 2, hold: 1, base: 1, f: () => both({l: 86, k: 88, lo: 6, ax: 34, e: 34, az: 7})},
  crouch: {dur: 1.4, hold: 1, base: 1, f: () => both({l: 82, k: 132, lo: 10, lean: 26, ax: 42, e: 46})},
  kneel: {dur: 1.4, hold: 1, base: 1, f: () => ({lR: 86, kR: 92, lL: -8, kL: 96, lean: 10, axR: 40, axL: 40, eR: 40, eL: 40})},
  hide: {dur: 2, hold: 1, base: 1, f: (s) => both({l: 82, k: 134, lean: 34, ax: 150, az: 28, e: 118, hP: 22, px: S(s * 40) * 0.006}), x: 'scared'},
  push: {dur: 2, hold: 1, f: (s) => ({axR: 84, axL: 84, azR: 6, azL: 6, eR: 12, eL: 12, lean: 28, hP: -16, lR: 30 * S(s * 4), lL: -30 * S(s * 4), kR: 22 + 14 * S(s * 4 + 1), kL: 22 - 14 * S(s * 4 + 1)}), x: 'determined'},
  pull: {dur: 2, hold: 1, f: (s) => both({ax: 82, az: 6, e: 26 + S(s * 5) * 12, lean: -24 + S(s * 5) * 5, l: 26, k: 34, hP: 8}), x: 'pain'},
  carry: {dur: 2, hold: 1, f: () => both({ax: 58, az: 4, e: 46, lean: -7})},
  show: {dur: 1.6, hold: 1, f: (s) => ({axR: 52, azR: -4, ayR: 10, eR: 92 + S(s * 2) * 2, hP: 7, lean: 3})},
  offer: {dur: 1.6, hold: 1, f: () => ({axR: 74, azR: 4, eR: 18, lean: 6})},
  lift: {dur: 2, hold: 1, f: (s) => both({ax: 170, az: 10, e: 12, side: S(s * 3) * 2}), x: 'determined'},
  throw: {dur: 0.95, f: (s, u) => (u < 0.42 ? (() => { const q = EASE.out(u / 0.42); return {axR: -58 * q, azR: 60 * q, eR: 74 * q, tw: 34 * q, lean: -14 * q, axL: 44 * q, lL: 20 * q}; })() : (() => { const v = (u - 0.42) / 0.58, q = Math.min(1, v * 5); return {axR: lerp(-58, 128, q) * (1 - Math.max(0, v - 0.5)), azR: 24, eR: lerp(74, 6, q), tw: lerp(34, -28, q) * (1 - v * 0.6), lean: lerp(-14, 24, q) * (1 - v * 0.6), lR: 18 * q}; })()), snd: ['swish', 0.42]},
  punch: {dur: 0.7, f: (s, u) => { const q = u < 0.3 ? -u / 0.3 : Math.exp(-(u - 0.3) * 4); return {axR: q < 0 ? 30 : 90 * q + 20, eR: q < 0 ? 110 : 110 - 106 * q, tw: q < 0 ? 24 : -30 * q, lean: 8 * Math.max(0, q), axL: 40, eL: 100}; }, snd: ['swish', 0.3], x: 'angry'},
  swing: {dur: 0.8, f: (s, u) => { const q = u < 0.4 ? EASE.out(u / 0.4) : 1 - EASE.snap((u - 0.4) / 0.4); return {axR: 40 + 125 * q, azR: 14, eR: 20 + 34 * q, tw: lerp(-26, 26, q), lean: lerp(20, -10, q), lL: 16}; }, snd: ['swish', 0.4], x: 'determined'},
  kick: {dur: 0.7, f: (s, u) => { const q = u < 0.35 ? -u / 0.35 : Math.exp(-(u - 0.35) * 4.5); return {lR: q < 0 ? 34 * q : 82 * q, kR: q < 0 ? -70 * q : 10, lean: q > 0 ? -14 * q : 8, azL: 40, azR: 40}; }, snd: ['swish', 0.35]},
  reach: {dur: 1.2, hold: 1, f: (s, u, o) => ({axR: o.up ? 164 : 96, azR: 8, eR: 5, lean: o.up ? -4 : 15, hP: o.up ? -20 : 0})},
  typing: {dur: 2, hold: 1, f: (s) => ({axR: 54 + S(s * 23) * 4, axL: 54 + S(s * 23 + 2) * 4, azR: 0, azL: 0, eR: 44, eL: 44, hP: 8})},
  write: {dur: 2, hold: 1, f: (s) => ({axR: 50 + S(s * 9) * 3, azR: -4 + S(s * 13) * 5, eR: 52, hP: 16, lean: 9})},
  drink: {dur: 1.6, hold: 1, f: (s, u) => ({axR: 70, azR: 2, ayR: 24, eR: 116 + S(s * 3) * 5, hP: -8})},
  faint: {dur: 1.1, hold: 1, base: 1, f: (s, u) => { const k = EASE.in(clamp(u * 1.25)); return both({rx: -88 * k, az: 20 + 60 * k, ax: 0, e: 8, l: 4, py: 0.05 * k, air: k > 0.4 ? 1 : 0, hP: -10}); }, x: 'dizzy', snd: ['thud', 0.8]},
  trip: {dur: 1.0, hold: 1, base: 1, f: (s, u) => { const k = EASE.in(clamp(u * 1.3)); return both({rx: 86 * k, ax: 150 * k, az: 26, e: 10, l: -8 * k, py: 0.08 * k + S(clamp(u * 1.3) * 3.14) * 0.16, air: 1, hP: -34 * k}); }, x: 'shock', snd: ['thud', 0.77]},
  lie: {dur: 2, hold: 1, base: 1, f: () => both({rx: -88, az: 14, e: 6, py: 0.1, air: 1}), x: 'sleep'},
  fly: {dur: 2, hold: 1, base: 1, f: (s) => ({rx: 68, axR: 172, axL: -8, azR: 6, azL: 14, eR: 2, eL: 8, hP: -46, lR: -6 + S(s * 7) * 3, lL: 4 - S(s * 7) * 3, kL: 22, air: 1, py: S(s * 2.6) * 0.06}), x: 'determined'},
  fall: {dur: 2, hold: 1, base: 1, f: (s) => ({rx: -34 + S(s * 3) * 12, axR: 120 + S(s * 15) * 34, axL: 120 - S(s * 15) * 34, azR: 46, azL: 46, eR: 24, eL: 24, lR: 34 + S(s * 13) * 26, lL: 34 - S(s * 13) * 26, kR: 44, kL: 44, air: 1}), x: 'shock'},
  float: {dur: 2, hold: 1, base: 1, f: (s) => ({axR: 34 + S(s * 1.7) * 14, axL: 30 - S(s * 1.9) * 14, azR: 54 + S(s * 1.3) * 10, azL: 54 + S(s * 1.5 + 1) * 10, eR: 24, eL: 24, lR: 16 + S(s * 1.6) * 12, lL: 8 - S(s * 1.4) * 12, kR: 34, kL: 26, rz: S(s * 0.9) * 10, rx: -8 + S(s * 0.7) * 8, air: 1, py: S(s * 1.2) * 0.07})},
  dance: {dur: 2, hold: 1, f: (s) => ({axR: 60 + S(s * 9) * 40, axL: 60 - S(s * 9) * 40, azR: 30, azL: 30, eR: 80, eL: 80, side: S(s * 9) * 9, lR: 12 + S(s * 9) * 12, lL: 12 - S(s * 9) * 12, kR: 30 + S(s * 9) * 22, kL: 30 - S(s * 9) * 22, hR: -S(s * 9) * 9}), x: 'happy'},
  nod: {dur: 1.0, f: (s, u) => ({hP: S(u * TAU * 2) * 13 * (1 - u * 0.4) + 3})}, no: {dur: 1.1, f: (s, u) => ({hY: S(u * TAU * 2.5) * 27 * (1 - u * 0.4)}), x: 'worried'},
  lookaround: {dur: 2.4, f: (s, u) => ({hY: S(u * TAU) * 52, tw: S(u * TAU) * 10, hP: -3}), x: 'suspicious'},
  tremble: {dur: 2, hold: 1, f: (s) => both({px: S(s * 63) * 0.012, lean: 5, l: 9, k: 18, ax: 36, az: 3, e: 100, hR: S(s * 57) * 1.8}), x: 'scared'},
  sleep: {dur: 2, hold: 1, f: (s) => ({hP: 17 + S(s * 1.6) * 5, hR: 8, lean: 7}), x: 'sleep'},
  yawn: {dur: 1.8, f: (s, u) => { const k = S(u * 3.14); return {axR: 74 * k, ayR: 24 * k, eR: 122 * k, azL: 120 * k, eL: 34 * k, hP: -20 * k, lean: -8 * k}; }, x: {lid: 1, arc: -1, s: 0, o: 1, w: 0.7}},
  sneak: {dur: 2, hold: 1, f: (s) => ({lean: 22, axR: 56 + S(s * 6) * 14, axL: 56 - S(s * 6) * 14, eR: 82, eL: 82, hP: -14}), x: 'suspicious'},
  stomp: {dur: 0.7, f: (s, u) => ({lR: u < 0.5 ? 74 * EASE.out(u * 2) : 74 * (1 - EASE.in((u - 0.5) * 2)), kR: u < 0.5 ? 96 * u * 2 : 96 * (1 - (u - 0.5) * 2), azR: 30, azL: 30, eR: 60, eL: 60}), x: 'angry', snd: ['thud', 0.9]},
  bow: {dur: 1.5, f: (s, u) => { const k = S(u * 3.14); return {lean: 52 * k, hP: 18 * k, axR: 34 * k, eR: 82 * k, ayR: 50 * k, axL: -30 * k}; }, x: 'smile'},
  pickup: {dur: 1.3, f: (s, u) => { const k = S(u * 3.14); return both({l: 66 * k, k: 112 * k, lean: 46 * k, ax: 58 * k, e: 4}); }},
  climb: {dur: 2, hold: 1, base: 1, f: (s) => ({axR: 150 + S(s * 7) * 24, axL: 150 - S(s * 7) * 24, eR: 34 - S(s * 7) * 26, eL: 34 + S(s * 7) * 26, azR: 14, azL: 14, lR: 50 - S(s * 7) * 28, lL: 50 + S(s * 7) * 28, kR: 82, kL: 82, air: 1}), x: 'determined'},
  aim: {dur: 2, hold: 1, f: () => ({axR: 86, azR: 0, eR: 4, axL: 80, azL: -22, eL: 22, hP: 4, hR: -6, lean: 6}), x: 'determined'},
  dead: {dur: 1, hold: 1, f: () => ({})},
};
/** arms/legs while moving, ph = step phase in turns */
const GAIT = {
  walk: (ph) => ({lR: S(ph * TAU) * 27, lL: -S(ph * TAU) * 27, kR: Math.max(0, S(ph * TAU + 1.9)) * 36 + 3, kL: Math.max(0, S(ph * TAU + 5.04)) * 36 + 3, axR: -S(ph * TAU) * 25, axL: S(ph * TAU) * 25, eR: 20, eL: 20, lean: 4, side: S(ph * TAU) * 2, hR: -S(ph * TAU) * 2}),
  run: (ph) => ({lR: S(ph * TAU) * 50 + 9, lL: -S(ph * TAU) * 50 + 9, kR: Math.max(0, S(ph * TAU + 2.2)) * 92 + 10, kL: Math.max(0, S(ph * TAU + 5.34)) * 92 + 10, axR: -S(ph * TAU) * 58, axL: S(ph * TAU) * 58, eR: 86, eL: 86, azR: 12, azL: 12, lean: 17, hP: -9, py: Math.abs(S(ph * TAU)) * 0.055, tw: S(ph * TAU) * 8}),
  sneak: (ph) => ({lR: S(ph * TAU) * 24 + 12, lL: -S(ph * TAU) * 24 + 12, kR: Math.max(0, S(ph * TAU + 1.9)) * 56 + 26, kL: Math.max(0, S(ph * TAU + 5.04)) * 56 + 26, axR: 52, axL: 52, eR: 88, eL: 88, lean: 22, hP: -12, py: 0}),
};
const STEP = {walk: 0.95, run: 1.75, sneak: 0.6};

/** shared by people and animals: walking path, looking, expressions, actions */
class Actor extends Obj {
  constructor(k, node) { super(k, node); this.path = []; this.looks = []; this.acts = []; this.fx = []; this.face0 = faceVec('neutral'); this.faces = []; this.talks = []; this.bones = {}; this.yaw = new Track(0); this.seed = this.id * 13.7; this.scaleK = 1; }
  /** direction the character faces: degrees (0 = to the camera / +z, 90 = right, -90 = left) or an object/point */
  face(a, b) { const has = b !== undefined; const v = has ? b : a; if (has) this.yaw.to(this.c(a), this.angle(v, this.c(a)), 0.28, 'out'); else this.yaw.base(this.angle(v, 0)); return this; }
  angle(v, t) { if (typeof v === 'number') return v; if (typeof v === 'string') return {camera: 0, right: 90, left: -90, away: 180}[v] ?? 0; const p = Array.isArray(v) ? v : v.pos.at(t), q = this.pos.at(t); return Math.atan2(p[0] - q[0], p[2] - q[2]) / D; }
  /** walks to [x, z]. o: dur or speed (m/s), run, sneak, turn (false = keep facing) */
  walk(cue, to, o = {}) {
    const t = this.c(cue), a = this.pos.at(t), b = [to[0], to.length > 2 ? to[1] : a[1], to.length > 2 ? to[2] : to[1]], dist = Math.hypot(b[0] - a[0], b[2] - a[2]);
    const kind = o.run ? 'run' : o.sneak ? 'sneak' : 'walk', dur = o.dur ?? dist / (o.speed ?? (o.run ? 3.4 : o.sneak ? 0.8 : 1.35));
    this.pos.to(t, b, dur, o.e || 'lin'); this.path.push({t, dur, dist, kind, back: o.back});
    if (o.turn !== false && dist > 0.01) this.yaw.to(t, Math.atan2(b[0] - a[0], b[2] - a[2]) / D + (o.back ? 180 : 0), 0.2, 'out');
    const step = STEP[kind] * (this.scaleK || 1); if (o.sound !== false) for (let x = step * 0.25; x < dist; x += step / 2) this.k.snd(t + dur * x / dist, 'step', {level: kind === 'run' ? 0.7 : 0.4});
    return this;
  }
  run(cue, to, o = {}) { return this.walk(cue, to, {...o, run: true}); }
  /** eyes + head follow a target (object, [x,y,z] or 'camera'); null = free */
  look(cue, target, o = {}) { this.looks.push({t: this.c(cue), target, head: o.head ?? 1}); this.looks.sort((a, b) => a.t - b.t); return this; }
  expr(cue, name, dur = 0.12) { if (name === undefined) { this.face0 = faceVec(cue); return this; } this.faces.push({t: this.c(cue), v: faceVec(name), dur, n: this.faces.length}); return this; }
  /** plays an action (see ACT). o: until (cue), dur, w (strength), expr:false keeps the face */
  do(cue, name, o = {}) {
    const a = this.actions()[name]; if (!a) throw new Error(`action "${name}" unknown: ${Object.keys(this.actions()).join(' ')}`);
    const t = this.c(cue), dur = o.until != null ? this.c(o.until) - t : o.dur ?? (a.hold ? 1e4 : a.dur);
    this.acts.push({t, dur, a, o, own: a.dur, n: this.acts.length, name}); this.acts.sort((x, y) => x.t - y.t || x.n - y.n);
    if (a.x && o.expr !== false) { this.expr(t, o.expr || a.x); this.faces.at(-1).act = 1; if (!a.hold && !o.keep) { this.expr(t + dur, o.after || 'neutral', 0.25); if (!o.after) this.faces.at(-1).back = t; } }
    if (a.snd && o.sound !== false) { const s = Array.isArray(a.snd) ? a.snd : [a.snd, 0]; for (let i = 0; i < s.length; i += 2) this.k.snd(t + s[i + 1] * Math.min(dur, a.dur), s[i], {level: 0.8}); }
    return this;
  }
  /** lips move with the spoken words between the cues (default: the whole line of the cue) */
  talk(cue, until) { const t = this.c(cue), m = /^L(\d+)/.exec(String(cue)); this.talks.push([t, until != null ? this.c(until) : m ? this.k.tl.L[+m[1]].t1 : t + 1.5]); return this; }
  actions() { return ACT; }
  faceAt(t) {
    if (!this._fb) { this.faces.sort((a, b) => a.t - b.t || a.n - b.n); this._fb = 1;
      // after an action the face returns to the last .expr(); a newer action keeps its own face
      this.faces = this.faces.filter((f) => f.back === undefined || !this.faces.some((q) => q.act && q.t > f.back + 1e-6 && q.t <= f.t));
      for (const f of this.faces) if (f.back !== undefined) { const b = this.faces.filter((q) => !q.act && q.back === undefined && q.t <= f.t).at(-1); f.v = b ? b.v : this.face0; }
      let prev = this.face0, pt = null; for (const f of this.faces) { f.from = pt ? pt.v.map((x, i) => lerp(pt.from[i], x, smooth((f.t - pt.t) / pt.dur))) : prev; pt = f; } }
    let c = null; for (const f of this.faces) { if (f.t <= t) c = f; else break; }
    return c ? c.v.map((x, i) => lerp(c.from[i], x, smooth((t - c.t) / c.dur))) : this.face0;
  }
  talkAt(t) {
    if (!this.talks.some(([a, b]) => t >= a && t <= b)) return null;
    for (const ln of this.k.tl.L) for (const w of ln.words) if (t >= w.t0 - 0.03 && t <= w.t1 + 0.04) { const n = Math.max(1, Math.round(w.w.replace(/[^aeiouy]/gi, '').length || 1)), u = (t - w.t0) / Math.max(0.08, w.t1 - w.t0); return 0.18 + 0.62 * Math.abs(Math.sin(clamp(u) * Math.PI * n)) * (0.75 + 0.25 * wob(t * 7, this.seed)); }
    return 0.04;
  }
  blink(on) { this.noBlink = !on; return this; }
  blinkAt(t) { if (t < 0.9 || this.noBlink) return 0; const T = 2.7, k = Math.floor((t + this.seed) / T), off = 0.4 + 1.8 * (0.5 + 0.5 * wob(k * 1.7, this.seed)), s = (t + this.seed) - k * T - off; return s >= 0 && s < 0.17 ? Math.sin(s / 0.17 * Math.PI) * 1.15 : 0; }
  /** [yaw, pitch] towards the look target in the character's own frame, degrees */
  lookAt(t, eye) {
    const one = (L) => { if (!L || L.target == null) return null; let p; if (L.target === 'camera') p = this.k.camPos || new THREE.Vector3(0, 1.4, 6); else if (Array.isArray(L.target)) p = new THREE.Vector3(...L.target); else p = L.target.bones?.head ? L.target.bones.head.getWorldPosition(new THREE.Vector3()) : L.target.world([0, (L.target.h || 0.4) * 0.5, 0]);
      const q = this.g.worldToLocal(p.clone()).sub(eye); return [Math.atan2(q.x, q.z) / D, -Math.atan2(q.y, Math.hypot(q.x, q.z)) / D, L.head]; };
    let i = -1; for (let j = 0; j < this.looks.length; j++) if (this.looks[j].t <= t) i = j;
    if (i < 0) return null; const a = one(this.looks[i]), u = smooth((t - this.looks[i].t) / 0.22); const b = i > 0 && u < 1 ? one(this.looks[i - 1]) : null;
    const A = a || [0, 0, 1], B = b || [0, 0, 1]; return [lerp(B[0], A[0], u), lerp(B[1], A[1], u), a ? a[2] : b ? b[2] : 0];
  }
  gait(t) { for (const p of this.path) if (t >= p.t && t < p.t + p.dur) { const u = (t - p.t) / p.dur; return {kind: p.kind, ph: (u * p.dist) / (STEP[p.kind] * this.scaleK) * (p.back ? -1 : 1), w: Math.min(1, (t - p.t) / 0.12, (p.t + p.dur - t) / 0.12)}; } return null; }
}

// ------------------------------------------------------------------ people
export const SKIN = {fair: '#ffd9bd', light: '#f8c8a2', tan: '#e2a676', brown: '#a9704a', dark: '#74472c'};
/** o: skin, hair (style), hairColor, hat, hatColor, shirt, pants, shoes, sleeves 'long'|'short', outfit (suit uniform robe dress coat armor lab overalls), glasses, beard, moustache,
 *     cape, scarf, backpack, belt, build 'kid'|'toy'|'adult'|'big', headShape 'round'|'egg'|'square', iris, nose */
export class Person extends Actor {
  constructor(k, o = {}) {
    super(k, new THREE.Group());
    const B = {kid: {hd: 1.12, leg: 0.8, tor: 0.84, w: 0.94, s: 0.84}, toy: {hd: 1, leg: 1, tor: 1, w: 1, s: 1}, adult: {hd: 0.78, leg: 1.34, tor: 1.14, w: 1.02, s: 1.02}, big: {hd: 0.94, leg: 1.0, tor: 1.18, w: 1.42, s: 1.14}}[o.build || 'toy'];
    this.B = B; this.spec = o; this.body.scale.setScalar(B.s); this.scaleK = B.s * (B.leg * 0.6 + 0.4);
    const skinC = SKIN[o.skin] || o.skin || SKIN.light, skin = mat(skinC), shirt = mat(o.shirt || '#ff5a5f'), pants = mat(o.pants || '#34477d'), shoe = mat(o.shoes || '#2a2436');
    const sleeve = o.sleeves === 'short' ? skin : shirt, N = () => new THREE.Group(), b = this.bones;
    this.U = 0.27 * B.leg; this.Lw = 0.25 * B.leg; this.F = 0.065;
    b.root = N(); this.body.add(b.root); b.hips = N(); b.root.add(b.hips); b.spine = N(); b.hips.add(b.spine);
    b.hips.add(mesh(g.lathe([[0.001, -0.1], [0.14, -0.1], [0.205, -0.02], [0.2, 0.07], [0.001, 0.09]]), pants, {size: [B.w, 1, 0.86 * B.w]}));
    const th = 0.5 * B.tor; this.th = th;
    const torso = mesh(g.lathe([[0.001, -0.02], [0.17, -0.015], [0.215, 0.05], [0.218, 0.2], [0.232, 0.33], [0.2, 0.43], [0.1, 0.5], [0.001, 0.52]]), shirt, {size: [B.w, B.tor, 0.84 * B.w]}); b.spine.add(torso); this.torso = torso;
    b.head = N(); b.neck = N(); b.neck.position.y = th - 0.01; b.spine.add(b.neck); b.neck.add(mesh(g.cyl(0.075, 0.085, 0.14, 20), skin, {at: [0, 0.03, 0], ink: false}));
    const W = 0.40 * B.hd, H = 0.415 * B.hd, Z = 0.37 * B.hd; this.HW = W; this.HH = H; this.HZ = Z;
    b.neck.add(b.head); b.head.position.y = 0.045 + H * 0.9;
    const jaw = {round: 0.06, egg: -0.12, square: 0.14, long: -0.05}[o.headShape || 'round'] ?? 0.06;
    const hg = geo(`head${jaw}|${W}`, () => { const x = new THREE.SphereGeometry(1, 44, 32), p = x.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i), j = 1 - jaw * y * (1 - y * y * 0.6); p.setXYZ(i, p.getX(i) * W * j, y * H * (o.headShape === 'long' ? 1.1 : 1), p.getZ(i) * Z * (y < 0 ? 1 + 0.02 : 1)); } x.computeVertexNormals(); return x; });
    const hm = mesh(hg, skin); hm.receiveShadow = false; b.head.add(hm);   // faces stay clean: no hair/hat shadows on the skin
    for (const s of [-1, 1]) b.head.add(mesh(g.ball(18), skin, {size: [0.055 * B.hd, 0.085 * B.hd, 0.06 * B.hd], at: [s * W * 1.0, -0.01, -0.01]}));
    const ns = o.nose ?? 1; if (ns) b.head.add(mesh(g.ball(16), mat(o.noseColor || shade(skinC, 0.9)), {size: [0.042 * ns * B.hd, 0.036 * ns * B.hd, 0.05 * ns * B.hd], at: [0, -0.09 * B.hd, Z * 0.99], ink: ns > 1.3}));
    this.F_ = new Face(b.head, W, H, Z * 0.995, {skin: skinC, brow: o.browColor || (o.hair === 'bald' && !o.hairColor ? '#4a3020' : shade(o.hairColor || '#4b2d1b', 0.8)), iris: o.iris, eye: o.eye ?? (o.build === 'adult' ? 0.21 : 0.26)});
    const hs = o.hair ?? 'short'; const under = ['soldier', 'pilot', 'knight', 'viking', 'horns', 'cap', 'officer', 'beanie', 'santa', 'hard', 'roman', 'bicorne', 'chef', 'top', 'cowboy', 'wizard', 'beret'];
    this.hairG = o.hat && under.includes(o.hat) ? (['pilot', 'knight', 'roman'].includes(o.hat) ? null : hairOn(b.head, hs === 'bald' ? null : hs === 'long' || hs === 'pony' ? hs : 'ring', o.hairColor || '#4b2d1b', W, H, Z)) : hairOn(b.head, hs, o.hairColor || '#4b2d1b', W, H, Z);
    if (o.hat) b.hat = hatOn(b.head, o.hat, o.hatColor, W, H, Z);
    if (o.beard) { const bm = mat(o.hairColor || '#4b2d1b'); for (let i = -3; i <= 3; i++) b.head.add(mesh(g.ball(16), bm, {size: [0.095, (o.beard === 'long' ? 0.2 : 0.12) * (1 - Math.abs(i) * 0.06), 0.08], at: [i * W * 0.27, -H * (0.86 - Math.abs(i) * 0.13) - (o.beard === 'long' ? 0.08 : 0), Z * (0.72 - Math.abs(i) * 0.13)]})); this.F_.my = -0.4 * H; }
    if (o.moustache) for (const s of [-1, 1]) b.head.add(mesh(g.ball(16), mat(o.hairColor || '#4b2d1b'), {size: [0.1, 0.042, 0.04], at: [s * 0.08, -H * 0.33, Z * 0.98], rot: [0, s * 18, s * -14]}));
    if (o.glasses) { for (const s of [-1, 1]) { b.head.add(mesh(g.torus(0.118 * B.hd, 0.014, 360, 32), mat(typeof o.glasses === 'string' ? o.glasses : '#22202c'), {at: [s * 0.137 * B.hd, 0.035, Z * 1.0 + 0.03], rot: [0, s * 9, 0]})); } b.head.add(mesh(g.cap(0.012, 0.05, 8), mat(typeof o.glasses === 'string' ? o.glasses : '#22202c'), {at: [0, 0.05, Z * 1.05 + 0.02], rot: [0, 0, 90]})); }
    // arms
    for (const [sd, n] of [[-1, 'R'], [1, 'L']]) {
      const sh = N(), el = N(), hd = N(); sh.position.set(sd * 0.225 * B.w, th * 0.83, 0); sh.rotation.order = 'ZXY'; b.spine.add(sh); b['sh' + n] = sh;
      const ua = 0.2 * (o.build === 'adult' ? 1.2 : 1), fa = 0.18 * (o.build === 'adult' ? 1.2 : 1), t = Math.min(1.25, B.w);
      sh.add(mesh(g.cap(0.068 * t, ua, 18), shirt, {at: [0, -ua / 2, 0]})); el.position.y = -ua; sh.add(el); b['el' + n] = el;
      el.add(mesh(g.cap(0.057 * t, fa, 18), sleeve, {at: [0, -fa / 2, 0]})); hd.position.y = -fa - 0.05; el.add(hd); b['hand' + n] = hd;
      const hm = o.gloves ? mat(o.gloves) : skin; hd.add(mesh(g.ball(20), hm, {size: [0.066, 0.08, 0.06]})); hd.add(mesh(g.ball(14), hm, {size: [0.028, 0.045, 0.03], at: [-sd * 0.055, 0.0, 0.03], rot: [0, 0, sd * 30]}));
    }
    // legs
    for (const [sd, n] of [[-1, 'R'], [1, 'L']]) {
      const hp = N(), kn = N(), ft = N(); hp.position.set(sd * 0.105 * B.w, -0.02, 0); hp.rotation.order = 'ZXY'; b.hips.add(hp); b['leg' + n] = hp;
      hp.add(mesh(g.cap(0.088, this.U, 18), pants, {at: [0, -this.U / 2, 0]})); kn.position.y = -this.U; hp.add(kn); b['knee' + n] = kn;
      kn.add(mesh(g.cap(0.072, this.Lw * 0.82, 18), o.shorts ? skin : pants, {at: [0, -this.Lw / 2, 0]})); ft.position.y = -this.Lw; kn.add(ft); b['foot' + n] = ft;
      ft.add(mesh(g.ball(24), shoe, {size: [0.088, 0.07, 0.145], at: [0, -0.012, 0.045]}));
    }
    this.outfit(o, b, B, shirt); this.h = (this.U + this.Lw + this.F + th + 0.045 + H * 2) * B.s;
  }
  outfit(o, b, B, shirt) {
    const S = b.spine, th = this.th, w = B.w, add = (p, ...a) => { const m = mesh(...a); p.add(m); return m; };
    const f = o.outfit;
    if (f === 'suit' || f === 'coat' || f === 'lab') { add(S, g.slab([[-0.075, 0], [0.075, 0], [0.02, -0.26], [-0.02, -0.26]], 0.03, 0.008), mat('#ffffff'), {at: [0, th * 0.93, 0.155 * w], rot: [-6, 0, 0]}); if (o.tie !== false && f !== 'lab') add(S, g.slab([[-0.02, 0], [0.02, 0], [0.034, -0.17], [0, -0.22], [-0.034, -0.17]], 0.03, 0.006), mat(o.tie || '#c8242f'), {at: [0, th * 0.9, 0.18 * w], rot: [-6, 0, 0]}); }
    if (f === 'coat' || f === 'lab' || f === 'robe' || f === 'dress') { const L = f === 'dress' ? 0.27 : f === 'robe' ? this.U + this.Lw - 0.04 : 0.34; add(b.hips, g.latheHard([[0.2, 0.08], [0.225, 0], [0.27, -L * 0.5], [0.33, -L], [0.3, -L - 0.004], [0.22, -L * 0.4]], 32), mat(o.shirt || '#ff5a5f', {side: THREE.DoubleSide}), {size: [w, 1, 0.9 * w]}); }
    if (f === 'armor') { add(S, g.lathe([[0.17, 0.03], [0.232, 0.08], [0.236, 0.22], [0.25, 0.34], [0.2, 0.46], [0.12, 0.5]]), mat(o.armor || '#c3ccd8'), {size: [w * 1.02, B.tor, 0.88 * w]}); for (const s of [-1, 1]) add(S, g.half(20), mat(o.armor || '#c3ccd8'), {size: [0.12, 0.1, 0.12], at: [s * 0.25 * w, th * 0.83, 0], rot: [0, 0, -s * 24]}); }
    if (f === 'uniform') { for (const s of [-1, 1]) { add(S, g.box(0.1, 0.09, 0.03, 0.015), mat(shade(o.shirt || '#6b7350', 0.86)), {at: [s * 0.095 * w, th * 0.62, 0.185 * w], rot: [-5, s * 16, 0]}); } o.belt = o.belt ?? '#3b2a1a'; }
    if (f === 'overalls') { add(S, g.box(0.26, 0.24, 0.05, 0.03), mat(o.pants || '#34477d'), {at: [0, th * 0.42, 0.172 * w]}); for (const s of [-1, 1]) add(S, g.box(0.05, 0.27, 0.03, 0.012), mat(o.pants || '#34477d'), {at: [s * 0.115, th * 0.76, 0.15 * w], rot: [-16, 0, 0]}); }
    if (o.belt) { add(b.hips, g.torus(1, 0.16, 360, 40), mat(o.belt === true ? '#3b2a1a' : o.belt), {size: [0.207 * w, 0.182 * w, 0.2], at: [0, 0.055, 0], rot: [90, 0, 0]}); add(b.hips, g.box(0.07, 0.06, 0.03, 0.012), mat('#f2c230'), {at: [0, 0.055, 0.19 * w]}); }
    if (o.buttons) for (let i = 0; i < 3; i++) add(S, g.ball(12), mat(o.buttons === true ? '#f2c230' : o.buttons), {size: 0.022, at: [0, th * (0.3 + i * 0.22), 0.19 * w]});
    if (o.stripes) for (let i = 0; i < 3; i++) add(S, g.torus(1, 0.09, 360, 40), mat(o.stripes), {ink: false, size: [(0.216 + i * 0.004) * w, (0.182 + i * 0.003) * w, 0.24], at: [0, th * (0.2 + i * 0.22), 0], rot: [90, 0, 0]});
    if (o.scarf) { add(S, g.torus(0.125, 0.05, 360, 28), mat(o.scarf), {at: [0, th * 0.98, 0.01], rot: [90, 0, 0]}); add(S, g.box(0.08, 0.27, 0.04, 0.02), mat(o.scarf), {at: [0.07, th * 0.72, 0.19 * w], rot: [-6, 0, 8]}); }
    if (o.backpack) add(S, g.box(0.32, 0.36, 0.17, 0.06), mat(o.backpack), {at: [0, th * 0.52, -0.26 * w]});
    if (o.cape) { const c = new THREE.PlaneGeometry(0.62, 0.86, 10, 12); this.cape = mesh(c, mat(o.cape, {side: THREE.DoubleSide}), {ink: false, at: [0, th * 0.93 - 0.43, -0.255 * w]}); this.capeP = c.attributes.position.array.slice(); S.add(this.cape); }
    if (o.medal) add(S, g.ball(16), mat('#f2c230', {glow: 0.3}), {size: [0.045, 0.045, 0.02], at: [0.1, th * 0.62, 0.19 * w]});
  }
  pose(t) {
    const p = {...P0}, blend = (q, w) => { for (const k in q) p[k] = lerp(p[k], q[k], w); };
    const s = t + this.seed; p.azR += Math.sin(s * 1.9) * 1.5; p.azL += Math.sin(s * 1.9 + 0.5) * 1.5; p.hR += wob(s * 0.55, 1) * 2.6; p.hP += wob(s * 0.62, 2) * 2.2; p.hY += wob(s * 0.4, 3) * 5; p.tw += wob(s * 0.35, 4) * 2.4; p.side += Math.sin(s * 1.1) * 0.9;
    const gt = this.gait(t); if (gt) blend(GAIT[gt.kind](gt.ph), Math.max(0, gt.w));
    for (const x of this.acts) { const dt = t - x.t; if (dt < 0 || dt > x.dur + 0.2) continue; const later = this.acts.find((y) => y !== x && y.t > x.t && y.t <= t && (y.a.hold || y.a.base) && x.a.hold && !(x.a.base && !y.a.base)); const lw = later ? 1 - smooth((t - later.t) / 0.18) : 1; const w = smooth(dt / (x.o.fade ?? 0.13)) * (dt > x.dur ? 1 - smooth((dt - x.dur) / 0.2) : 1) * (x.o.w ?? 1) * lw; if (w <= 0) continue;
      const n = x.a.hold ? clamp(dt / x.own) : clamp(dt / x.dur); blend(x.a.f(dt, n, x.o, this), w); }
    if (this.poseFn) for (const f of this.poseFn) f(t, p);
    return p;
  }
  /** own pose: fn(t, p) edits the pose object p (keys see P0 in actors.js) */
  poseMod(fn) { (this.poseFn ||= []).push(fn); return this; }
  update(t) {
    super.update(t); if (!this.g.visible) return; const p = this.pose(t), b = this.bones;
    this.g.rotation.y += this.yaw.at(t) * D; this.g.updateMatrixWorld(true);
    const set = (n, x, y, z) => b[n].rotation.set(x * D, y * D, z * D);
    set('shR', -p.axR, -p.ayR, -p.azR); set('shL', -p.axL, p.ayL, p.azL); set('elR', -p.eR, 0, 0); set('elL', -p.eL, 0, 0); b.shR.scale.setScalar(1 + p.sR); b.shL.scale.setScalar(1 + p.sL);
    set('legR', -p.lR, 0, -p.loR); set('legL', -p.lL, 0, p.loL); set('kneeR', p.kR, 0, 0); set('kneeL', p.kL, 0, 0); set('footR', -(p.kR - p.lR) * 0.75, 0, 0); set('footL', -(p.kL - p.lL) * 0.75, 0, 0);
    const reach = (l, k) => this.U * Math.cos(l * D) + this.Lw * Math.cos((k - l) * D), hip = Math.max(reach(p.lR, p.kR), reach(p.lL, p.kL)) + this.F + 0.02;
    const br = Math.sin((t + this.seed) * 2.1) * 0.012; this.torso.scale.y = this.B.tor * (1 + br);
    b.hips.position.y = lerp(hip, this.U + this.Lw + this.F + 0.02, p.air * 0.6); b.spine.rotation.set(p.lean * D, p.tw * D, p.side * D);
    b.root.position.set(p.px, p.py, p.pz); b.root.rotation.set(p.rx * D, p.ry * D, p.rz * D);
    if (Math.abs(p.rx) > 1) { const c = Math.sin(Math.abs(p.rx) * D); b.root.position.y += c * 0.17; if (p.air) b.root.position.y += 0; }
    const L = this.lookAt(t, new THREE.Vector3(0, this.h * 0.78, 0)), f = this.faceAt(t); let hy = p.hY, hp = p.hP, gx = wob((t + this.seed) * 0.7, 6) * 0.22, gy = wob((t + this.seed) * 0.6, 7) * 0.12;
    if (L) { const yy = clamp(L[0], -115, 115) * L[2], pp = clamp(L[1], -48, 48) * L[2]; hy = lerp(hy, clamp(yy, -62, 62) * 0.74, 0.92); hp = hp + pp * 0.62; gx = clamp((L[0] - hy) / 40, -1, 1); gy = clamp(-(L[1] - pp * 0.62) / 34, -1, 1); }
    b.head.rotation.set(hp * D, hy * D, p.hR * D, 'YXZ'); this.F_.set(f, [gx, gy], this.blinkAt(t), this.talkAt(t), t);
    if (this.cape) { const a = this.cape.geometry.attributes.position, o = this.capeP, mv = gt_(this, t); for (let i = 0; i < a.count; i++) { const x = o[i * 3], y = o[i * 3 + 1], q = (0.43 - y) / 0.86; a.setXYZ(i, x * (0.7 + q * 0.6), y, -q * q * (0.12 + mv * 0.5) + Math.sin(t * 5 + q * 5 + x * 6) * 0.035 * q); } a.needsUpdate = true; this.cape.geometry.computeVertexNormals(); }
  }
}
const gt_ = (a, t) => { const x = a.gait(t); return x ? (x.kind === 'run' ? 1 : 0.4) * Math.max(0, x.w) : 0; };
export function shade(c, k) { const x = new THREE.Color(c); const h = {}; x.getHSL(h); x.setHSL(h.h, h.s, clamp(h.l * k)); return '#' + x.getHexString(); }

// ------------------------------------------------------------------ animals on four legs
const SPECIES = {
  dog: {c: '#d99a55', c2: '#f7e3c4', len: 0.62, r: 0.2, leg: 0.3, hd: 0.25, sn: 0.16, ear: 'flop', tail: 'up', nose: '#241820'},
  cat: {c: '#f2953c', c2: '#fff0dc', len: 0.56, r: 0.165, leg: 0.26, hd: 0.25, sn: 0.07, ear: 'tip', tail: 'long', nose: '#f07f8c', whisk: 1},
  hamster: {c: '#e8a85f', c2: '#fff3df', len: 0.3, r: 0.24, leg: 0.1, hd: 0.24, sn: 0.06, ear: 'round', tail: 'stub', nose: '#f07f8c', whisk: 1},
  mouse: {c: '#a9afbd', c2: '#e9e4ea', len: 0.32, r: 0.17, leg: 0.12, hd: 0.2, sn: 0.12, ear: 'big', tail: 'thin', nose: '#f07f8c', whisk: 1},
  horse: {c: '#8f5a35', c2: '#5b3620', len: 1.05, r: 0.3, leg: 0.8, hd: 0.24, sn: 0.36, ear: 'tip', tail: 'hair', mane: '#3b2416', neck: 0.5, nose: '#33211a'},
  cow: {c: '#f6f1ea', c2: '#f3b6ae', len: 1.0, r: 0.36, leg: 0.5, hd: 0.27, sn: 0.24, ear: 'side', tail: 'thin', spots: '#33291f', horn: 1, nose: '#d98c88'},
  bear: {c: '#7a4a2a', c2: '#c99a6b', len: 0.9, r: 0.42, leg: 0.36, hd: 0.33, sn: 0.17, ear: 'round', tail: 'stub', nose: '#1d1418'},
  lion: {c: '#e5a94c', c2: '#fbe6bf', len: 0.92, r: 0.31, leg: 0.46, hd: 0.31, sn: 0.17, ear: 'round', tail: 'tuft', mane2: '#a55a1d', nose: '#4b2a20'},
  pig: {c: '#f6a5b0', c2: '#f6a5b0', len: 0.68, r: 0.31, leg: 0.2, hd: 0.28, sn: 0.14, ear: 'flop', tail: 'curl', nose: '#e27f90'},
  fox: {c: '#ec6f2d', c2: '#fff3e4', len: 0.6, r: 0.17, leg: 0.3, hd: 0.24, sn: 0.17, ear: 'tip', tail: 'bush', nose: '#241820'},
  elephant: {c: '#8f9bb0', c2: '#aeb8c9', len: 1.35, r: 0.62, leg: 0.62, hd: 0.46, sn: 0.1, ear: 'fan', tail: 'thin', trunk: 1, nose: '#8f9bb0'},
};
export class Animal extends Actor {
  constructor(k, kind, o = {}) {
    super(k, new THREE.Group()); const d = {...SPECIES[kind] || (() => { throw new Error(`animal "${kind}" unknown: ${Object.keys(SPECIES).join(' ')}`); })(), ...o}; this.d = d; this.kind = kind; this.scaleK = Math.max(0.4, d.leg * 2);
    const N = () => new THREE.Group(), b = this.bones, m = mat(d.c), m2 = mat(d.c2);
    b.root = N(); this.body.add(b.root); b.trunk = N(); b.root.add(b.trunk); this.by = d.leg + d.r * 0.82;
    b.trunk.add(mesh(g.ball(36), m, {size: [d.r, d.r * 1.02, d.len / 2 + d.r * 0.55]})); b.trunk.add(mesh(g.ball(30), m2, {ink: false, size: [d.r * 0.8, d.r * 0.8, d.len / 2 + d.r * 0.2], at: [0, -d.r * 0.27, 0.02]}));
    if (d.spots) for (const [a, y, z] of [[1, 0.2, 0.2], [-1, 0.3, -0.25], [1, 0, -0.4], [-1, -0.1, 0.32]]) b.trunk.add(mesh(g.ball(20), mat(d.spots), {ink: false, size: [d.r * 0.2, d.r * 0.5, d.r * 0.6], at: [a * d.r * 0.86, y * d.r, z * d.len]}));
    b.neck = N(); b.neck.position.set(0, d.r * 0.35, d.len / 2 + d.r * 0.1); b.trunk.add(b.neck); const nk = d.neck || d.r * 0.75;
    b.neck.add(mesh(g.cap(Math.min(d.r * 0.62, d.hd * 0.66), nk, 20), m, {at: [0, nk * 0.45, nk * 0.22], rot: [26, 0, 0]}));
    b.head = N(); b.head.position.set(0, nk * 0.95 + d.hd * 0.35, nk * 0.42 + d.hd * 0.2); b.neck.add(b.head); const R = d.hd; this.R = R;
    const hm = mesh(g.ball(36), m, {size: [R, R * 0.94, R * 0.92]}); hm.receiveShadow = false; b.head.add(hm);
    if (d.sn > 0.1) { b.head.add(mesh(g.ball(28), m2, {size: [R * 0.5, R * 0.42, d.sn], at: [0, -R * 0.26, R * 0.74]})); }
    else for (const s of [-1, 1]) b.head.add(mesh(g.ball(22), m2, {ink: false, size: [R * 0.3, R * 0.25, R * 0.26], at: [s * R * 0.2, -R * 0.3, R * 0.8]}));
    const nz = R * 0.74 + d.sn * 0.92; if (!d.trunk) b.head.add(mesh(g.ball(18), mat(d.nose), {size: kind === 'pig' ? [R * 0.36, R * 0.27, 0.05] : [R * 0.17, R * 0.12, R * 0.12], at: [0, kind === 'pig' ? -R * 0.24 : -R * 0.12, d.sn > 0.1 ? nz : R * 1.0]}));
    if (d.trunk) { this.tk = []; let p = b.head; for (let i = 0; i < 7; i++) { const s = N(); s.position.set(0, i ? -0.13 : -R * 0.2, i ? 0 : R * 0.82); p.add(s); s.add(mesh(g.cap(0.13 - i * 0.012, 0.12, 16), m, {at: [0, -0.06, 0]})); this.tk.push(s); p = s; } for (const s of [-1, 1]) b.head.add(mesh(g.cone(0.05, 0.4, 14), mat('#fff6e2'), {at: [s * R * 0.42, -R * 0.55, R * 0.86], rot: [118, 0, 0]})); }
    if (d.whisk) for (const s of [-1, 1]) for (const a of [-1, 0, 1]) b.head.add(mesh(g.cyl(0.004, 0.004, R * 0.7, 6), flat('#ffffff'), {ink: false, at: [s * R * 0.66, -R * 0.28 + a * R * 0.06, R * 0.86], rot: [0, s * -24, 90 + a * 11]}));
    b.ears = []; for (const s of [-1, 1]) { const e = N(); b.head.add(e); b.ears.push(e);
      if (d.ear === 'tip') { e.position.set(s * R * 0.56, R * 0.72, 0); e.rotation.z = -s * 0.32; e.add(mesh(g.cone(R * 0.32, R * 0.72, 4), m, {at: [0, R * 0.2, 0], rot: [0, 45, 0], size: [1, 1, 0.6]})); e.add(mesh(g.cone(R * 0.19, R * 0.46, 4), mat('#f4a3a0'), {ink: false, at: [0, R * 0.16, R * 0.1], rot: [0, 45, 0], size: [1, 1, 0.5]})); }
      else if (d.ear === 'flop') { e.position.set(s * R * 0.76, R * 0.52, 0); e.rotation.z = s * 0.3; e.add(mesh(g.ball(20), mat(shade(d.c, 0.72)), {size: [R * 0.15, R * 0.46, R * 0.3], at: [s * R * 0.06, -R * 0.32, 0]})); }
      else if (d.ear === 'fan') { e.position.set(s * R * 0.85, R * 0.2, -0.02); e.add(mesh(g.ball(28), m, {size: [R * 0.75, R * 0.95, 0.06], at: [s * R * 0.62, -R * 0.1, -0.06], rot: [0, s * -24, 0]})); }
      else if (d.ear === 'side') { e.position.set(s * R * 0.86, R * 0.34, 0); e.add(mesh(g.ball(18), m, {size: [R * 0.4, R * 0.16, R * 0.2], at: [s * R * 0.28, 0, 0]})); }
      else { const r = d.ear === 'big' ? R * 0.52 : R * 0.33; e.position.set(s * R * 0.7, R * 0.72, -0.01); e.add(mesh(g.ball(22), m, {size: [r, r, r * 0.35]})); e.add(mesh(g.ball(20), mat('#f4b0aa'), {ink: false, size: [r * 0.62, r * 0.62, r * 0.3], at: [0, 0, r * 0.14]})); } }
    if (d.horn) for (const s of [-1, 1]) b.head.add(mesh(g.cone(0.05, 0.2, 12), mat('#efe4c8'), {at: [s * R * 0.45, R * 1.0, 0], rot: [0, 0, -s * 24]}));
    if (d.mane2) for (let i = 0; i < 20; i++) { const a = i / 20 * TAU; b.head.add(mesh(g.ball(16), mat(i % 2 ? d.mane2 : shade(d.mane2, 0.8)), {size: [R * 0.34, R * 0.46, R * 0.3], at: [Math.sin(a) * R * 1.02, Math.cos(a) * R * 1.02, -R * 0.25], rot: [0, 0, -a / D]})); }
    if (d.mane) for (let i = 0; i < 7; i++) b.neck.add(mesh(g.ball(14), mat(d.mane), {size: [0.05, 0.12, 0.09], at: [0, nk * (0.2 + i * 0.17), nk * 0.22 * (i / 3) - d.hd * 0.55 + i * 0.012], rot: [26, 0, 0]}));
    this.F_ = new Face(b.head, R, R * 0.94, R * 0.93, {skin: d.c, brow: shade(d.c, 0.5), eye: d.eye ?? 0.25, eyeX: 0.4, eyeY: 0.22, mouthY: d.sn > 0.1 ? -0.5 : -0.52, mouthW: 0.3, mouthZ: d.sn > 0.1 ? R * 0.7 + d.sn * 0.86 : 0, lidColor: d.c});
    this.legs = []; for (const z of [1, -1]) for (const s of [-1, 1]) { const h = N(), kn = N(), r = Math.min(d.r * 0.32, 0.17); h.position.set(s * d.r * 0.58, d.leg * 0.95 - this.by, z * d.len * 0.42); b.trunk.add(h); h.add(mesh(g.cap(r * 1.08, d.leg * 0.46, 16), m, {at: [0, -d.leg * 0.23, 0]})); kn.position.y = -d.leg * 0.5; h.add(kn); kn.add(mesh(g.cap(r * 0.86, d.leg * 0.34, 16), m, {at: [0, -d.leg * 0.2, 0]})); kn.add(mesh(g.ball(18), kind === 'horse' || kind === 'cow' ? mat('#2c2028') : m2, {size: [r * 1.05, r * 0.7, r * 1.3], at: [0, -d.leg * 0.45 + r * 0.5, r * 0.3]})); this.legs.push({h, kn, z, s}); }
    this.tail = []; let q = b.trunk; const tn = {long: 7, up: 5, thin: 7, bush: 5, tuft: 7, hair: 5, curl: 4, stub: 1}[d.tail] || 1, tl = {long: 0.1, up: 0.08, thin: 0.1, bush: 0.1, tuft: 0.12, hair: 0.12, curl: 0.06, stub: 0.04}[d.tail];
    for (let i = 0; i < tn; i++) { const s = N(); s.position.set(0, i ? 0 : d.r * 0.45, i ? -tl : -d.len / 2 - d.r * 0.42); q.add(s); const rr = {bush: [0.06, 0.1, 0.12, 0.11, 0.07][i], hair: 0.05 + i * 0.008, stub: 0.07, thin: 0.018, tuft: i === tn - 1 ? 0.07 : 0.026, curl: 0.03}[d.tail] ?? 0.042 - i * 0.002; s.add(mesh(g.cap(rr, tl, 12), mat(d.tail === 'bush' && i === tn - 1 ? '#ffffff' : d.tail === 'hair' ? d.mane : d.tail === 'tuft' && i === tn - 1 ? d.mane2 : d.c), {at: [0, 0, -tl / 2], rot: [90, 0, 0]})); this.tail.push(s); q = s; }
    this.h = this.by + d.r + nk + R;
  }
  actions() { return AACT; }
  update(t) {
    super.update(t); if (!this.g.visible) return; const d = this.d, b = this.bones, s = t + this.seed;
    this.g.rotation.y += this.yaw.at(t) * D; this.g.updateMatrixWorld(true);
    const p = {y: 0, pitch: 0, roll: 0, nk: 0, hP: 0, hY: 0, hR: 0, tail: Math.sin(s * 3.2) * 16, tUp: d.tail === 'up' ? 34 : d.tail === 'curl' ? 60 : d.tail === 'long' ? 18 : d.tail === 'hair' || d.tail === 'thin' || d.tail === 'tuft' ? -34 : 8, f: [0, 0, 0, 0], k: [0, 0, 0, 0], ear: 0};
    p.hR += wob(s * 0.5, 1) * 4; p.hP += wob(s * 0.6, 2) * 3; p.hY += wob(s * 0.4, 3) * 9;
    const gt = this.gait(t); if (gt) { const w = Math.max(0, gt.w), run = gt.kind === 'run'; for (let i = 0; i < 4; i++) { const off = run ? (i < 2 ? 0 : 0.5) + (i % 2) * 0.12 : [0, 0.5, 0.75, 0.25][i], a = (gt.ph + off) * TAU; p.f[i] = Math.sin(a) * (run ? 46 : 25) * w; p.k[i] = Math.max(0, Math.cos(a)) * (run ? 62 : 34) * w; } p.y += Math.abs(Math.sin(gt.ph * TAU)) * (run ? 0.09 : 0.02) * w * this.scaleK; p.pitch += Math.sin(gt.ph * TAU) * (run ? 7 : 1.5) * w; p.ear = run ? 26 * w : 0; }
    for (const x of this.acts) { const dt = t - x.t; if (dt < 0 || dt > x.dur + 0.2) continue; const later = this.acts.find((y) => y !== x && y.t > x.t && y.t <= t && y.a.hold && x.a.hold), lw = later ? 1 - smooth((t - later.t) / 0.2) : 1; const w = smooth(dt / 0.14) * (dt > x.dur ? 1 - smooth((dt - x.dur) / 0.2) : 1) * lw; if (w > 0) x.a.f(p, dt, w, clamp(dt / (x.a.hold ? x.own : x.dur)), this); }
    b.root.position.y = p.y + this.by; b.trunk.rotation.set(p.pitch * D, 0, p.roll * D); this.legs.forEach((L, i) => { L.h.rotation.x = (-p.f[i] - p.pitch * 0.9) * D; L.kn.rotation.x = p.k[i] * D; });
    this.tail.forEach((x, i) => { x.rotation.set((i ? p.tUp * 0.32 : p.tUp) * D, (p.tail * (i ? 0.5 : 1)) * D, 0); }); if (d.tail === 'curl') this.tail.forEach((x, i) => x.rotation.set(70 * D, 50 * D, 0));
    if (this.tk) this.tk.forEach((x, i) => { x.rotation.x = (i ? -9 + Math.sin(s * 1.6 + i * 0.6) * 7 - (p.tk || 0) * 22 : -8 - (p.tk || 0) * 50) * D; x.rotation.z = Math.sin(s * 1.1 + i * 0.5) * 4 * D; });
    b.ears.forEach((e, i) => { e.rotation.x = -(p.ear + Math.max(0, wob(s * 1.7, 20 + i)) * 12) * D; });
    const L = this.lookAt(t, new THREE.Vector3(0, this.h * 0.8, d.len / 2)); let hy = p.hY, hp = p.hP - p.pitch * 0.7, gx = wob(s * 0.7, 6) * 0.3, gy = wob(s * 0.6, 7) * 0.15; if (L) { hy = clamp(L[0], -72, 72) * 0.8; hp += clamp(L[1], -45, 45) * 0.6; gx = clamp((L[0] - hy) / 40, -1, 1); gy = clamp(-L[1] * 0.4 / 34, -1, 1); }
    b.neck.rotation.x = p.nk * D; b.head.rotation.set((hp - p.nk * 0.8) * D, hy * D, p.hR * D, 'YXZ'); this.F_.set(this.faceAt(t), [gx, gy], this.blinkAt(t), this.talkAt(t), t);
  }
}
const AACT = {
  sit: {dur: 1, hold: 1, f: (p, s, w, u, a) => { p.pitch -= 34 * w; p.y -= a.d.leg * 0.42 * w; p.f[2] = lerp(p.f[2], 62, w); p.f[3] = lerp(p.f[3], 62, w); p.k[2] = lerp(p.k[2], 30, w); p.k[3] = lerp(p.k[3], 30, w); p.hP += 26 * w; }},
  lie: {dur: 1, hold: 1, f: (p, s, w, u, a) => { p.y -= a.d.leg * 0.8 * w; for (let i = 0; i < 4; i++) { p.f[i] = lerp(p.f[i], i < 2 ? 74 : -58, w); p.k[i] = lerp(p.k[i], i < 2 ? 0 : 96, w); } }},
  sleep: {dur: 1, hold: 1, x: 'sleep', f: (p, s, w, u, a) => { AACT.lie.f(p, s, w, u, a); p.nk += 40 * w; p.hR += 14 * w; p.y += Math.sin(s * 1.7) * 0.008; }},
  jump: {dur: 0.75, snd: 'boing', f: (p, s, w, u, a) => { const v = clamp((u - 0.15) / 0.7); p.y += (4 * v * (1 - v) * 0.6 - (u < 0.15 ? 0.1 : 0)) * a.scaleK * w; p.pitch += (v < 0.5 ? -20 : 14) * w * Math.sin(v * 3.14); for (let i = 0; i < 4; i++) { p.f[i] = lerp(p.f[i], i < 2 ? 40 : -34, w * Math.sin(v * 3.14)); } p.ear += 24 * w; }},
  shock: {dur: 0.9, snd: 'boing', x: 'shock', f: (p, s, w, u, a) => { const j = u < 0.3 ? Math.sin(u / 0.3 * 3.14) : 0; p.y += j * 0.3 * a.scaleK; p.tUp += 40 * w; p.nk -= 14 * w; for (let i = 0; i < 4; i++) p.f[i] = lerp(p.f[i], (i < 2 ? 22 : -22), w); }},
  shake: {dur: 1.1, f: (p, s, w) => { p.roll += Math.sin(s * 38) * 9 * w; p.hR += Math.sin(s * 38 + 1) * 15 * w; p.tail += Math.sin(s * 38) * 30 * w; }},
  bark: {dur: 0.9, x: {s: 0.2, o: 0.9, w: 0.9, bY: -0.2, bT: 12}, snd: 'pop', f: (p, s, w) => { const k = Math.max(0, Math.sin(s * 14)); p.nk -= 9 * k * w; p.hP -= 10 * k * w; p.y += 0.02 * k; }},
  wag: {dur: 2, hold: 1, x: 'happy', f: (p, s, w) => { p.tail = lerp(p.tail, Math.sin(s * 17) * 44, w); p.roll += Math.sin(s * 17) * 2.4 * w; }},
  sniff: {dur: 2, hold: 1, f: (p, s, w) => { p.nk += (44 + Math.sin(s * 9) * 5) * w; p.hP += 8 * w; }},
  dig: {dur: 2, hold: 1, x: 'determined', f: (p, s, w) => { p.pitch += 20 * w; p.nk += 34 * w; p.f[0] = lerp(p.f[0], 40 + Math.sin(s * 21) * 38, w); p.f[1] = lerp(p.f[1], 40 - Math.sin(s * 21) * 38, w); p.tail = Math.sin(s * 15) * 30; }},
  rear: {dur: 1.6, hold: 1, f: (p, s, w, u, a) => { p.pitch -= 52 * w; p.y += a.d.leg * 0.42 * w; p.f[0] = lerp(p.f[0], 60 + Math.sin(s * 10) * 24, w); p.f[1] = lerp(p.f[1], 60 - Math.sin(s * 10) * 24, w); p.k[0] = p.k[1] = 50 * w; p.hP += 32 * w; }},
  roar: {dur: 1.6, x: 'shout', snd: 'boom', f: (p, s, w) => { p.nk -= 14 * w; p.hP -= 14 * w + Math.sin(s * 40) * 1.5; p.hR += Math.sin(s * 9) * 5; }},
  trunk: {dur: 2, hold: 1, f: (p, s, w) => { p.tk = w; }}, nod: {dur: 1, f: (p, s, w, u) => { p.hP += Math.sin(u * TAU * 2) * 14; }}, tremble: {dur: 2, hold: 1, x: 'scared', f: (p, s, w) => { p.roll += Math.sin(s * 60) * 1.8 * w; p.y -= 0.03 * w; p.ear += 40 * w; p.tUp -= 60 * w; }},
  lookaround: {dur: 2.4, f: (p, s, w, u) => { p.hY += Math.sin(u * TAU) * 55; }}, eat: {dur: 2, hold: 1, f: (p, s, w) => { p.nk += 62 * w; p.hP += Math.sin(s * 11) * 5 * w; }},
};

// ------------------------------------------------------------------ birds
/** o: color, color2, beak, size, kind 'song'|'owl'|'duck'|'penguin'|'eagle' */
export class Bird extends Actor {
  constructor(k, o = {}) {
    super(k, new THREE.Group()); this.o = o; const N = () => new THREE.Group(), b = this.bones, peng = o.kind === 'penguin', c = o.color || (peng ? '#26314a' : o.kind === 'eagle' ? '#6b4327' : '#3fa7e8'), c2 = o.color2 || '#fff3dc', m = mat(c), m2 = mat(c2);
    b.root = N(); this.body.add(b.root); b.trunk = N(); b.root.add(b.trunk); const L = peng ? 1.25 : 1;
    b.trunk.add(mesh(g.ball(34), m, {size: [0.24, 0.27 * L, peng ? 0.23 : 0.3], rot: [peng ? 0 : -16, 0, 0]})); b.trunk.add(mesh(g.ball(30), m2, {ink: false, size: [0.19, 0.22 * L, 0.2], at: [0, -0.03, peng ? 0.065 : 0.11]}));
    b.head = N(); b.head.position.set(0, 0.32 * L, peng ? 0.02 : 0.13); b.trunk.add(b.head); const R = 0.2; b.head.add(mesh(g.ball(32), o.kind === 'eagle' ? mat('#fff6e6') : m, {size: R})); if (peng) b.head.add(mesh(g.ball(28), m2, {ink: false, size: [R * 0.84, R * 0.8, R * 0.5], at: [0, -0.02, R * 0.55]}));
    b.head.add(mesh(g.cone(0.062, o.beakLen || 0.17, 14), mat(o.beak || '#ffab2e'), {at: [0, -0.035, R + 0.05], rot: [96, 0, 0]}));
    this.F_ = new Face(b.head, R, R, R * 0.98, {skin: peng ? c2 : o.kind === 'eagle' ? '#fff6e6' : c, brow: o.kind === 'owl' || o.kind === 'eagle' ? shade(c, 0.6) : false, eye: o.kind === 'owl' ? 0.42 : 0.29, eyeX: 0.45, eyeY: 0.22}); for (const q of Object.values(this.F_.m)) q.m.scale.setScalar(0.0001);
    this.w = []; for (const s of [-1, 1]) { const a = N(), e = N(); a.position.set(s * 0.2, 0.09, 0.02); b.trunk.add(a); a.add(mesh(g.ball(22), m, {size: [0.2, 0.045, 0.16], at: [s * 0.17, 0, -0.02]})); e.position.set(s * 0.32, 0, 0); a.add(e); e.add(mesh(g.ball(22), mat(shade(c, 0.82)), {size: [0.2, 0.035, 0.12], at: [s * 0.15, 0, -0.04]})); this.w.push({a, e, s}); }
    for (let i = -1; i <= 1; i++) b.trunk.add(mesh(g.ball(16), mat(shade(c, 0.82)), {size: [0.05, 0.025, 0.17], at: [i * 0.055, -0.07 - (peng ? 0.1 : 0), -0.32], rot: [16, i * 14, 0]}));
    this.ft = []; for (const s of [-1, 1]) { const f = N(); f.position.set(s * 0.085, -0.25 * L, 0.02); b.trunk.add(f); f.add(mesh(g.cyl(0.014, 0.014, peng ? 0.03 : 0.12, 8), mat('#ffab2e'), {at: [0, -0.05, 0]})); f.add(mesh(g.ball(14), mat('#ffab2e'), {size: [0.055, 0.02, 0.085], at: [0, peng ? -0.07 : -0.12, 0.035]})); this.ft.push(f); }
    this.flyT = []; this.base = 0.25 * L + (peng ? 0.08 : 0.135); this.h = 0.75; this.scaleK = 0.5; if (o.size) this.size(o.size);
  }
  /** flaps between the cues; set the position with move()/arc() */
  fly(cue = 0, until = 'END', o = {}) { this.flyT.push([this.c(cue), this.c(until), o.hz ?? 3.4, o.glide]); return this; }
  actions() { return AACT; }
  update(t) {
    super.update(t); if (!this.g.visible) return; const b = this.bones, s = t + this.seed; this.g.rotation.y += this.yaw.at(t) * D; this.g.updateMatrixWorld(true);
    const f = this.flyT.find((x) => t >= x[0] && t < x[1]), gt = this.gait(t), ph = f ? s * f[2] : 0, up = f ? (f[3] ? 8 + Math.sin(s * 1.3) * 7 : Math.sin(ph * TAU) * 46 + 8) : 0;
    for (const w of this.w) { if (f) { w.a.rotation.set(0, 0, w.s * up * D); w.e.rotation.set(0, 0, w.s * (f[3] ? 6 : Math.sin(ph * TAU - 0.9) * 32) * D); } else { const fl = gt ? 12 + Math.sin(gt.ph * TAU) * 12 : 5; w.a.rotation.set(0, w.s * (this.o.kind === 'penguin' ? 0 : 58) * D, -w.s * (this.o.kind === 'penguin' ? 72 - fl : 66) * D); w.e.rotation.set(0, w.s * 28 * D, -w.s * 6 * D); } }
    b.root.position.y = this.base + (f ? -Math.sin(ph * TAU) * 0.05 : Math.abs(Math.sin((gt ? gt.ph : 0) * TAU)) * 0.03); b.trunk.rotation.set((f ? 34 : 0) * D, 0, gt ? Math.sin(gt.ph * TAU) * 9 * D : 0); this.ft.forEach((x, i) => { x.visible = true; x.rotation.x = f ? 1.1 : gt ? Math.sin(gt.ph * TAU + i * 3.14) * 0.6 : 0; });
    const L = this.lookAt(t, new THREE.Vector3(0, 0.7, 0.1)); let hy = wob(s * 1.3, 3) * 22, hp = wob(s, 4) * 6; if (L) { hy = clamp(L[0], -85, 85) * 0.85; hp = clamp(L[1], -45, 45) * 0.7; }
    b.head.rotation.set((hp - (f ? 32 : 0)) * D, hy * D, wob(s * 0.8, 5) * 8 * D, 'YXZ'); this.F_.set(this.faceAt(t), [L ? clamp((L[0] - hy) / 40, -1, 1) : 0, 0], this.blinkAt(t), null, t);
  }
}

// ------------------------------------------------------------------ slime / blob
/** o: color, size, hat */
export class Slime extends Actor {
  constructor(k, o = {}) { super(k, new THREE.Group()); const c = o.color || '#4fd67a', b = this.bones; b.root = new THREE.Group(); this.body.add(b.root); b.head = new THREE.Group(); b.root.add(b.head);
    const gm = geo('slime', () => { const x = new THREE.SphereGeometry(1, 44, 32), p = x.attributes.position; for (let i = 0; i < p.count; i++) { let y = p.getY(i); const r = Math.hypot(p.getX(i), p.getZ(i)); if (y < 0) { const q = 1 + (-y) * 0.22; p.setXYZ(i, p.getX(i) * q, Math.max(y * 0.74, -0.7 + r * 0.02), p.getZ(i) * q); } } x.computeVertexNormals(); return x; });
    b.head.add(mesh(gm, mat(c, {rim: 0.6}), {size: [0.5, 0.52, 0.46]})); b.head.add(mesh(g.ball(16), flat('#ffffff', {alpha: 0.8}), {ink: false, size: [0.075, 0.05, 0.03], at: [-0.2, 0.33, 0.3], rot: [-30, -20, 30]})); this.F_ = new Face(b.head, 0.5, 0.52, 0.455, {skin: c, brow: shade(c, 0.45), eye: 0.21, eyeX: 0.32, eyeY: 0.1, mouthY: -0.2, mouthW: 0.24, surf: (x, y) => { let v = y / 0.52; if (v < 0) v /= 0.74; const q = v < 0 ? 1 - v * 0.22 : 1; return 0.46 * q * Math.sqrt(Math.max(0.02, 1 - v * v - (x / 0.5 / q) ** 2)); }}); if (o.hat) b.hat = hatOn(b.head, o.hat, o.hatColor, 0.44, 0.48, 0.4); this.h = 1.0; this.scaleK = 0.7; if (o.size) this.size(o.size); }
  actions() { return SACT; }
  update(t) { super.update(t); if (!this.g.visible) return; const b = this.bones, s = t + this.seed; this.g.rotation.y += this.yaw.at(t) * D; this.g.updateMatrixWorld(true); const gt = this.gait(t), p = {q: Math.sin(s * 3.1) * 0.035, y: 0, r: Math.sin(s * 1.5) * 2, hY: 0};
    if (gt) { const u = (gt.ph * 1.4) % 1, h = Math.sin(u * 3.14); p.y = h * 0.28; p.q = u < 0.12 || u > 0.88 ? 0.2 : -0.12 * h; }
    for (const x of this.acts) { const dt = t - x.t; if (dt < 0 || dt > x.dur) continue; x.a.f(p, dt, smooth(dt / 0.1) * smooth((x.dur - dt) / 0.12), clamp(dt / x.own)); }
    const L = this.lookAt(t, new THREE.Vector3(0, 0.5, 0)); let hy = p.hY + wob(s * 0.4, 3) * 6; if (L) hy = clamp(L[0], -70, 70) * 0.8; b.root.position.y = 0.37 * (1 - p.q) + p.y; b.root.scale.set(1 + p.q * 0.6, 1 - p.q, 1 + p.q * 0.6); b.root.rotation.z = p.r * D; b.head.rotation.y = hy * D; this.F_.set(this.faceAt(t), L ? [clamp((L[0] - hy) / 40, -1, 1), clamp(-L[1] / 40, -1, 1)] : [wob(s * 0.7, 6) * 0.25, 0], this.blinkAt(t), this.talkAt(t), t); }
}
const SACT = {jump: {dur: 0.8, snd: 'boing', f: (p, s, w, u) => { p.q = u < 0.2 ? 0.34 * u / 0.2 : u < 0.8 ? -0.2 : 0.3 * (1 - u) / 0.2; const v = clamp((u - 0.2) / 0.6); p.y = 4 * 0.6 * v * (1 - v); }}, wobble: {dur: 1.4, hold: 1, f: (p, s, w) => { p.q += Math.sin(s * 15) * 0.09 * w; p.r += Math.sin(s * 11) * 7 * w; }}, shock: {dur: 0.9, x: 'shock', snd: 'boing', f: (p, s, w, u) => { p.q -= 0.3 * Math.exp(-u * 3) * w; p.y += u < 0.3 ? Math.sin(u / 0.3 * 3.14) * 0.24 : 0; }}, laugh: {dur: 1.8, x: 'laugh', f: (p, s, w) => { p.q += Math.sin(s * 19) * 0.06 * w; p.r += Math.sin(s * 9.5) * 4 * w; }}, polish: {dur: 2, hold: 1, x: 'smug', f: (p, s, w) => { p.r += Math.sin(s * 5) * 6 * w; }}, nod: {dur: 1, f: (p, s, w, u) => { p.q += Math.sin(u * TAU * 2) * 0.12; }}, no: {dur: 1.1, f: (p, s, w, u) => { p.hY += Math.sin(u * TAU * 2.5) * 34; }}, faint: {dur: 0.8, hold: 1, x: 'dizzy', f: (p, s, w, u) => { p.q += 0.45 * EASE.out(u); }}};
export {hairOn, hatOn, Face, Actor};
