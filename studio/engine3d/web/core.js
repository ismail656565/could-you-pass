// Studio 3D – core: time cues, keyframe tracks, materials with ink outline, objects.
// Everything is a pure function of the time t, so any frame can be rendered alone (stills, parallel rendering).
import * as THREE from './vendor/three.module.min.js';
export {THREE};

export const D = Math.PI / 180;
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, u) => a + (b - a) * u;
export const smooth = (u) => { u = clamp(u); return u * u * (3 - 2 * u); };
export const EASE = {
  lin: (u) => u,
  in: (u) => u * u * u,
  out: (u) => 1 - (1 - u) ** 3,
  inOut: (u) => (u < 0.5 ? 4 * u ** 3 : 1 - (-2 * u + 2) ** 3 / 2),
  smooth: (u) => u * u * (3 - 2 * u),
  back: (u) => 1 + 2.9 * (u - 1) ** 3 + 1.9 * (u - 1) ** 2,
  elastic: (u) => (u <= 0 ? 0 : u >= 1 ? 1 : 2 ** (-10 * u) * Math.sin((u * 10 - 0.75) * (2 * Math.PI) / 3) + 1),
  bounce: (u) => {
    const n = 7.5625, d = 2.75;
    if (u < 1 / d) return n * u * u;
    if (u < 2 / d) return n * (u -= 1.5 / d) * u + 0.75;
    if (u < 2.5 / d) return n * (u -= 2.25 / d) * u + 0.9375;
    return n * (u -= 2.625 / d) * u + 0.984375;
  },
  snap: (u) => 1 - 2 ** (-9 * u),
};
export const ease = (e) => (typeof e === 'function' ? e : EASE[e] || EASE.inOut);

export function rng(seed = 1) {
  let a = (seed * 2654435761) >>> 0;
  return () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
}
const hash = (n) => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
/** smooth random curve in [-1, 1]; same (t, seed) -> same value */
export function wob(t, seed = 0) { const i = Math.floor(t), f = smooth(t - i); return lerp(hash(i + seed * 57.3), hash(i + 1 + seed * 57.3), f) * 2 - 1; }

// ------------------------------------------------------------------ time cues (same syntax as engine/film.py)
export class Timeline {
  constructor(tl) { this.L = tl.lines; this.T = tl.T; this.warn = new Set(); }
  /** 2.5 | 'L2' | 'L2.end' | 'L2:word' | 'L2:word#2' | 'L2@0.5' | 'END' – each with an optional +0.3 / -0.2 */
  cue(c) {
    if (typeof c === 'number') return c;
    const m = /^\s*(.+?)\s*((?:[+-]\s*[\d.]+\s*)*)$/.exec(String(c));
    const base = m[1], off = (m[2].match(/[+-]\s*[\d.]+/g) || []).reduce((a, x) => a + parseFloat(x.replace(/\s/g, '')), 0);
    if (base === 'END') return this.T + off;
    if (/^[\d.]+$/.test(base)) return parseFloat(base) + off;
    const f = /^L(\d+)(?:@([\d.]+)|(\.end)|:([^#]+)(?:#(\d+))?)?$/.exec(base);
    if (!f) throw new Error(`cue "${c}" not understood`);
    const ln = this.L[+f[1]];
    if (!ln) throw new Error(`cue "${c}": there is no line ${f[1]} (lines 0-${this.L.length - 1})`);
    if (f[2]) return ln.t0 + (ln.t1 - ln.t0) * parseFloat(f[2]) + off;
    if (f[3]) return ln.t1 + off;
    if (f[4]) {
      const n = (s) => s.toLowerCase().replace(/[^a-z0-9]/g, '');
      const hits = ln.words.filter((w) => n(w.w).startsWith(n(f[4])));
      const k = +(f[5] || 1);
      if (hits.length < k) throw new Error(`cue "${c}": word not in line ${f[1]}: ${ln.words.map((w) => w.w).join(' ')}`);
      if (!f[5] && hits.length > 1) this.warn.add(`note: cue '${base}' fits ${hits.length} words of line ${f[1]}, the first one is used (write #1 or #2)`);
      return hits[k - 1].t0 + off;
    }
    return ln.t0 + off;
  }
}

// ------------------------------------------------------------------ keyframe track: numbers or arrays
export class Track {
  constructor(v) { this.v0 = v; this.k = []; this.ok = false; }
  base(v) { this.v0 = v; return this; }
  to(t, v, dur = 0, e = 'inOut', fn = null) { this.k.push({t, v, dur, e: ease(e), fn, n: this.k.length}); this.ok = false; return this; }
  bake() {
    this.k.sort((a, b) => a.t - b.t || a.n - b.n);
    for (let i = 0; i < this.k.length; i++) this.k[i].from = i ? this.seg(this.k[i - 1], this.k[i].t) : this.v0;
    this.ok = true;
  }
  seg(s, t) {
    const u = s.dur > 0 ? clamp((t - s.t) / s.dur) : 1;
    if (s.fn) return s.fn(s.from, s.v, u, t - s.t);
    const k = s.e(u);
    return Array.isArray(s.v) ? s.v.map((x, i) => lerp(s.from[i], x, k)) : typeof s.v === 'number' ? lerp(s.from, s.v, k) : u > 0 ? s.v : s.from;
  }
  at(t) {
    if (!this.ok) this.bake();
    let cur = null;
    for (const s of this.k) { if (s.t <= t) cur = s; else break; }
    return cur ? this.seg(cur, t) : this.v0;
  }
}

// ------------------------------------------------------------------ materials
export const U = {time: {value: 0}, res: {value: new THREE.Vector2(1080, 1920)}, ink: {value: 5.2}, inkCol: {value: new THREE.Color('#1a1226')}};
const ramp = (() => {        // soft 3-tone cartoon ramp; shadows lean warm-violet instead of grey
  const n = 128, d = new Uint8Array(n * 4), st = (x, a, b) => smooth((x - a) / (b - a));
  const C = [[0.45, 0.33, 0.43], [0.78, 0.70, 0.74], [1, 1, 1]];
  for (let i = 0; i < n; i++) {
    const x = i / (n - 1) * 2 - 1, u = st(x, -0.14, 0.14), v = st(x, 0.40, 0.78);             // x = N.L
    for (let k = 0; k < 3; k++) d[i * 4 + k] = 255 * lerp(lerp(C[0][k], C[1][k], u), C[2][k], v);
    d[i * 4 + 3] = 255;
  }
  const t = new THREE.DataTexture(d, n, 1); t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; return t;
})();
const MATS = new Map();
/** cartoon material. o: glow (0-3 emissive), rim (0-1), map (texture), flat (low-poly facets), alpha, side */
export function mat(color, o = {}) {
  const key = o.map || o.wave ? null : JSON.stringify([color, o]);
  if (key && MATS.has(key)) return MATS.get(key);
  const m = new THREE.MeshToonMaterial({color, gradientMap: ramp, transparent: o.alpha != null && o.alpha < 1, opacity: o.alpha ?? 1, map: o.map || null, side: o.side || THREE.FrontSide});
  if (o.glow) { m.emissive = new THREE.Color(o.glowColor || color); m.emissiveIntensity = o.glow; }
  if (o.alpha != null && o.alpha < 1) m.depthWrite = o.depthWrite ?? false;
  const rim = o.rim ?? 0.28;
  m.onBeforeCompile = (s) => {
    s.uniforms.uTime = U.time;
    s.fragmentShader = s.fragmentShader.replace('#include <gradientmap_pars_fragment>', `uniform sampler2D gradientMap;
      vec3 getGradientIrradiance(vec3 normal, vec3 lightDirection) { return texture2D(gradientMap, vec2(dot(normal, lightDirection) * 0.5 + 0.5, 0.0)).rgb; }`);
    if (o.wave) {             // sea: moving facets
      s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nuniform float uTime;')
        .replace('#include <begin_vertex>', `vec3 transformed = position; vec4 wp = modelMatrix*vec4(position,1.0);
          transformed.z += ${o.wave.toFixed(3)}*(sin(wp.x*0.55+uTime*1.3)*0.5+sin(wp.z*0.8-uTime*1.05+wp.x*0.3)*0.38+sin((wp.x+wp.z)*1.7+uTime*2.1)*0.16);`);
    }
    if (o.flat) {             // facets from screen-space derivatives (toon materials have no flatShading switch)
      s.fragmentShader = s.fragmentShader.replace('#include <normal_fragment_begin>', '#include <normal_fragment_begin>\nnormal = normalize(cross(dFdx(vViewPosition), dFdy(vViewPosition)));');
    }
    if (rim > 0) s.fragmentShader = s.fragmentShader.replace('#include <opaque_fragment>', `float rimK = pow(1.0 - clamp(dot(normalize(normal), normalize(vViewPosition)), 0.0, 1.0), 3.0);
      outgoingLight += diffuseColor.rgb * rimK * ${(rim * 2.2).toFixed(3)} + vec3(rimK * ${(rim * 0.22).toFixed(3)});
      #include <opaque_fragment>`);
  };
  m.customProgramCacheKey = () => `toon|${rim}|${o.wave || 0}|${o.flat ? 1 : 0}`;
  if (key) MATS.set(key, m);
  return m;
}
/** unlit colour (screens, eyes, glowing things) */
export function flat(color, o = {}) {
  const key = o.map ? null : 'flat' + JSON.stringify([color, o]);
  if (key && MATS.has(key)) return MATS.get(key);
  const m = new THREE.MeshBasicMaterial({color, map: o.map || null, transparent: !!(o.alpha != null || o.add || o.map), opacity: o.alpha ?? 1, side: o.side || THREE.FrontSide,
    blending: o.add ? THREE.AdditiveBlending : THREE.NormalBlending, depthWrite: !(o.add || (o.alpha != null && o.alpha < 1)), fog: o.fog ?? !o.add, toneMapped: false});
  if (key) MATS.set(key, m);
  return m;
}
/** glowing glass / X-ray look: bright at the edges, see-through in the middle */
export function glass(color, o = {}) {
  const m = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, side: o.side ?? THREE.DoubleSide, blending: o.add === false ? THREE.NormalBlending : THREE.AdditiveBlending,
    uniforms: {c: {value: new THREE.Color(color)}, p: {value: o.power ?? 2.2}, k: {value: o.edge ?? 1.15}, b: {value: o.base ?? 0.08}, a: {value: 1}, uTime: U.time},
    vertexShader: 'varying vec3 n; varying vec3 v; void main(){ vec4 mv = modelViewMatrix*vec4(position,1.0); n = normalize(normalMatrix*normal); v = normalize(-mv.xyz); gl_Position = projectionMatrix*mv; }',
    fragmentShader: 'uniform vec3 c; uniform float p,k,b,a; varying vec3 n; varying vec3 v; void main(){ float f = pow(1.0-abs(dot(normalize(n),normalize(v))),p); gl_FragColor = vec4(c*(b+f*k), (b+f*k)*a);\n#include <colorspace_fragment>\n }',
  });
  return m;
}

// ink outline: inverted hull with a constant width in screen pixels; smoothed normals keep box corners closed
const inkMat = new THREE.ShaderMaterial({
  side: THREE.BackSide, uniforms: {res: U.res, ink: U.ink, col: U.inkCol, uTime: U.time, k: {value: 1}},
  vertexShader: `attribute vec3 sn; uniform vec2 res; uniform float ink; uniform float k;
    void main(){ vec4 mv = modelViewMatrix*vec4(position,1.0); vec4 cp = projectionMatrix*mv; vec3 nn = normalize(normalMatrix*sn);
      float px = ink*k*clamp(5.5/cp.w, 0.30, 1.25); vec2 d = nn.xy; float l = length(d); d = l > 0.0001 ? d/l : vec2(0.0);
      cp.xy += d*px*2.0/res*cp.w; gl_Position = cp; }`,
  fragmentShader: 'uniform vec3 col; void main(){ gl_FragColor = vec4(col,1.0);\n#include <colorspace_fragment>\n }',
});
const SN = new WeakMap();
function smoothNormals(g) {
  if (SN.has(g)) return;
  const p = g.attributes.position, n = g.attributes.normal, map = new Map(), key = [];
  for (let i = 0; i < p.count; i++) {
    const k = `${Math.round(p.getX(i) * 1e4)},${Math.round(p.getY(i) * 1e4)},${Math.round(p.getZ(i) * 1e4)}`; key.push(k);
    const a = map.get(k) || [0, 0, 0]; a[0] += n.getX(i); a[1] += n.getY(i); a[2] += n.getZ(i); map.set(k, a);
  }
  const o = new Float32Array(p.count * 3);
  for (let i = 0; i < p.count; i++) { const a = map.get(key[i]), l = Math.hypot(...a) || 1; o.set([a[0] / l, a[1] / l, a[2] / l], i * 3); }
  g.setAttribute('sn', new THREE.BufferAttribute(o, 3)); SN.set(g, 1);
}

/** mesh with outline and shadow. o: ink (false = no outline), shadow (false), at, rot (deg), size */
export function mesh(geo, material, o = {}) {
  const m = new THREE.Mesh(geo, material);
  const solid = !(material.transparent) && material.type !== 'ShaderMaterial';
  m.castShadow = (o.shadow ?? true) && solid && material.type !== 'MeshBasicMaterial'; m.receiveShadow = solid;
  if ((o.ink ?? solid) && solid) { smoothNormals(geo); const h = new THREE.Mesh(geo, inkMat); h.userData.ink = true; m.add(h); }
  return place(m, o);
}
export function place(m, o = {}) {
  if (o.at) m.position.set(...o.at);
  if (o.rot) m.rotation.set(o.rot[0] * D, o.rot[1] * D, o.rot[2] * D);
  if (o.size != null) Array.isArray(o.size) ? m.scale.set(...o.size) : m.scale.setScalar(o.size);
  return m;
}

// ------------------------------------------------------------------ cached geometries
const G = new Map();
export const geo = (k, f) => { if (!G.has(k)) G.set(k, f()); return G.get(k); };
export const g = {
  ball: (seg = 32) => geo('ball' + seg, () => new THREE.SphereGeometry(1, seg, Math.round(seg * 0.7))),
  half: (seg = 32) => geo('half' + seg, () => new THREE.SphereGeometry(1, seg, 14, 0, Math.PI * 2, 0, Math.PI / 2)),
  cap: (r, l, seg = 20) => geo(`cap${r}|${l}|${seg}`, () => new THREE.CapsuleGeometry(r, l, 7, seg)),
  cyl: (a, b, h, seg = 28) => geo(`cyl${a}|${b}|${h}|${seg}`, () => new THREE.CylinderGeometry(a, b, h, seg)),
  cone: (r, h, seg = 28) => geo(`cone${r}|${h}|${seg}`, () => new THREE.ConeGeometry(r, h, seg)),
  torus: (r, t, arc = 360, seg = 40) => geo(`tor${r}|${t}|${arc}|${seg}`, () => new THREE.TorusGeometry(r, t, 12, seg, arc * D)),
  plane: (w, h, sx = 1, sy = 1) => geo(`pl${w}|${h}|${sx}|${sy}`, () => new THREE.PlaneGeometry(w, h, sx, sy)),
  disc: (r, seg = 40) => geo(`disc${r}|${seg}`, () => new THREE.CircleGeometry(r, seg)),
  /** box with rounded edges */
  box: (w, h, d, r = 0.04) => geo(`box${w}|${h}|${d}|${r}`, () => {
    r = Math.min(r, w / 2 - 1e-4, h / 2 - 1e-4, d / 2 - 1e-4);
    if (r <= 0.002) return new THREE.BoxGeometry(w, h, d);
    const n = 3, b = new THREE.BoxGeometry(w, h, d, n * 2 + 1, n * 2 + 1, n * 2 + 1), p = b.attributes.position, nn = b.attributes.normal;
    const H = [w / 2, h / 2, d / 2], v = [0, 0, 0];
    const map = (x, half) => {         // grid line -> position (dense at the edges)
      const u = (x / half + 1) / 2 * (2 * n + 1), i = Math.round(u);
      if (i <= n) return -half + r * (1 - Math.cos((i / n) * Math.PI / 2 * 0.999)) ;
      return half - r * (1 - Math.cos(((2 * n + 1 - i) / n) * Math.PI / 2 * 0.999));
    };
    for (let i = 0; i < p.count; i++) {
      v[0] = map(p.getX(i), H[0]); v[1] = map(p.getY(i), H[1]); v[2] = map(p.getZ(i), H[2]);
      const c = v.map((x, k) => clamp(x, -H[k] + r, H[k] - r)); let e = v.map((x, k) => x - c[k]);
      let l = Math.hypot(...e);
      if (l < 1e-6) { e = [nn.getX(i), nn.getY(i), nn.getZ(i)]; l = 1; }
      p.setXYZ(i, c[0] + e[0] / l * r, c[1] + e[1] / l * r, c[2] + e[2] / l * r); nn.setXYZ(i, e[0] / l, e[1] / l, e[2] / l);
    }
    return b;
  }),
  /** turned shape: profile [[radius, y], ...] from bottom to top */
  lathe: (pts, seg = 32) => geo('lat' + JSON.stringify(pts) + seg, () => new THREE.LatheGeometry(new THREE.SplineCurve(pts.map((p) => new THREE.Vector2(...p))).getPoints(pts.length * 5), seg)),
  latheHard: (pts, seg = 32) => geo('lah' + JSON.stringify(pts) + seg, () => new THREE.LatheGeometry(pts.map((p) => new THREE.Vector2(...p)), seg)),
  /** tube along points */
  tube: (pts, r, seg = 48, closed = false) => new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map((p) => new THREE.Vector3(...p)), closed), seg, r, 12, closed),
  /** flat outline [[x,y],...] pulled to thickness d */
  slab: (pts, d = 0.1, bevel = 0.02) => geo('slab' + JSON.stringify(pts) + d + bevel, () => {
    const s = new THREE.Shape(pts.map((p) => new THREE.Vector2(...p)));
    const x = new THREE.ExtrudeGeometry(s, {depth: Math.max(0.001, d - 2 * bevel), bevelEnabled: bevel > 0, bevelThickness: bevel, bevelSize: bevel, bevelSegments: 2, curveSegments: 16});
    x.translate(0, 0, -d / 2 + bevel); return x;
  }),
};

/** canvas picture as texture; draw(ctx, w, h) */
export function tex(w, h, draw, o = {}) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  if (o.repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...o.repeat); }
  return t;
}

// ------------------------------------------------------------------ animated object (props, actors, groups)
let UID = 1;
export class Obj {
  constructor(k, node, set) {
    this.k = k; this.g = new THREE.Group(); this.body = node; if (node) this.g.add(node);
    this.set = set || k.curSet; this.id = UID++;
    this.pos = new Track([0, 0, 0]); this.rotT = new Track([0, 0, 0]); this.scl = new Track([1, 1, 1]); this.vis = new Track(1);
    this.mods = []; this.holds = []; this.par = null; this.h = 1;
    if (this.set) { this.set.scene.add(this.g); this.set.objs.push(this); }
  }
  c(x) { return this.k.tl.cue(x); }
  // -------- placing
  at(x, y, z) { this.pos.base([x, y, z]); return this; }
  rot(x, y, z) { this.rotT.base([x, y, z]); return this; }
  size(s) { this.scl.base(Array.isArray(s) ? s : [s, s, s]); return this; }
  // -------- animation (first argument = cue)
  move(cue, to, dur = 0.7, e = 'inOut') { this.pos.to(this.c(cue), to, dur, e); return this; }
  turn(cue, to, dur = 0.6, e = 'inOut') { this.rotT.to(this.c(cue), to, dur, e); return this; }
  grow(cue, s, dur = 0.45, e = 'back') { this.scl.to(this.c(cue), Array.isArray(s) ? s : [s, s, s], dur, e); return this; }
  show(cue) { this.vis.k.length || this.vis.base(0); this.vis.to(this.c(cue), 1); return this; }
  hide(cue) { this.vis.to(this.c(cue), 0); return this; }
  /** appears with an overshoot */
  pop(cue, s, dur = 0.42) {
    const t = this.c(cue), to = s == null ? this.scl.v0 : Array.isArray(s) ? s : [s, s, s];
    this.show(t); this.scl.to(t, [0.001, 0.001, 0.001]); this.scl.to(t + 0.001, to, dur, 'back'); this.k.snd(t, 'pop'); return this;
  }
  /** falls from above and lands on its place with a bounce */
  drop(cue, height = 5, dur = 0.7, o = {}) {
    const t = this.c(cue), p = this.pos.at(t); this.show(t);
    this.pos.to(t, [p[0], p[1] + height, p[2]]); this.pos.to(t + 0.001, p, dur, 'bounce');
    const hit = t + dur * 0.364; this.k.snd(hit, o.sound || 'thud', {level: o.level ?? 0.9}); if (o.shake !== 0) this.k.shake(hit, o.shake ?? 0.35, 0.35); return this;
  }
  /** flies in an arc. o: h (height), dur, spin [deg xyz], e */
  arc(cue, to, o = {}) {
    const t = this.c(cue), dur = o.dur ?? 0.8, h = o.h ?? 1.5, e = ease(o.e || 'lin');
    this.pos.to(t, to, dur, 'lin', (a, b, u) => { const k = e(u); return [lerp(a[0], b[0], k), lerp(a[1], b[1], k) + 4 * h * u * (1 - u), lerp(a[2], b[2], k)]; });
    if (o.spin) { const r = this.rotT.at(t); this.rotT.to(t, [r[0] + o.spin[0], r[1] + o.spin[1], r[2] + o.spin[2]], dur, 'lin'); }
    if (o.sound !== false) this.k.snd(t, o.sound || 'swish'); return this;
  }
  /** keeps turning, degrees per second */
  spin(v, from = 0, until = 'END') { const a = this.c(from), b = this.c(until), w = Array.isArray(v) ? v : [0, v, 0]; this.mods.push((t, o) => { const d = clamp(t, a, b) - a; if (d > 0) { o.r[0] += w[0] * d; o.r[1] += w[1] * d; o.r[2] += w[2] * d; } }); return this; }
  bob(amp = 0.06, freq = 0.6, ph = this.id) { this.mods.push((t, o) => { o.p[1] += Math.sin((t * freq + ph * 0.37) * 6.283) * amp; }); return this; }
  sway(deg = 3, freq = 0.4, ph = this.id) { this.mods.push((t, o) => { o.r[2] += Math.sin((t * freq + ph * 0.23) * 6.283) * deg; o.r[0] += Math.sin((t * freq * 0.7 + ph * 0.51) * 6.283) * deg * 0.6; }); return this; }
  shake(cue, dur = 0.5, amp = 0.06) { const a = this.c(cue), b = typeof dur === 'string' ? this.c(dur) : a + dur; this.mods.push((t, o) => { if (t >= a && t < b) { const k = amp * Math.min(1, (b - t) / 0.25); o.p[0] += wob(t * 24, this.id) * k; o.p[1] += wob(t * 24, this.id + 9) * k; o.r[2] += wob(t * 21, this.id + 4) * k * 60; } }); return this; }
  /** heartbeat-like pulse of the size */
  pulse(amp = 0.06, bpm = 70, from = 0, until = 'END') { const a = this.c(from), b = this.c(until); this.mods.push((t, o) => { if (t >= a && t <= b) { const u = ((t - a) * bpm / 60) % 1, s = 1 + amp * (Math.exp(-u * 9) * Math.sin(u * 14) * 1.9 + Math.exp(-((u - 0.28) ** 2) * 160) * 0.5); o.s[0] *= s; o.s[1] *= s; o.s[2] *= s; } }); return this; }
  /** squash & stretch hit */
  squash(cue, k = 0.3, dur = 0.5) { const a = this.c(cue); this.mods.push((t, o) => { const u = (t - a) / dur; if (u >= 0 && u < 1) { const q = Math.exp(-u * 5) * Math.cos(u * 18) * k; o.s[1] *= 1 - q; o.s[0] *= 1 + q * 0.6; o.s[2] *= 1 + q * 0.6; } }); return this; }
  /** custom: fn(t, {p, r, s}) may change position, rotation (deg), size every frame */
  mod(fn) { this.mods.push(fn); return this; }
  /** attached to another object / actor bone for the whole film */
  on(parent, o = {}) { const n = parent.isObject3D ? parent : (o.bone && parent.bones ? parent.bones[o.bone] : parent.g); this.par = n; n.add(this.g); if (o.at) this.at(...o.at); if (o.rot) this.rot(...o.rot); if (o.size) this.size(o.size); return this; }
  /** an actor holds this object from cue until cue. hand 'R' | 'L' | bone name */
  held(cue, actor, hand = 'R', o = {}) { this.holds.push({a: this.c(cue), b: this.c(o.until ?? 'END') + (o.until ? 0 : 9), bone: actor.bones[hand === 'R' ? 'handR' : hand === 'L' ? 'handL' : hand], at: o.at || [0, -0.06, 0.05], rot: o.rot || [0, 0, 0]}); return this; }
  xf(t) { const o = {p: [...this.pos.at(t)], r: [...this.rotT.at(t)], s: [...this.scl.at(t)]}; for (const m of this.mods) m(t, o); return o; }
  update(t) {
    const v = this.vis.at(t) > 0.5; this.g.visible = v; if (!v) return;
    const o = this.xf(t);
    this.g.position.set(...o.p); this.g.rotation.set(o.r[0] * D, o.r[1] * D, o.r[2] * D, 'YXZ'); this.g.scale.set(...o.s.map((x) => Math.max(1e-4, x)));
  }
  late(t) {                      // after all actors have moved
    const h = this.holds.find((x) => t >= x.a && t < x.b); if (!h || !this.g.visible) return;
    h.bone.updateWorldMatrix(true, false);
    const m = new THREE.Matrix4().multiplyMatrices(h.bone.matrixWorld, new THREE.Matrix4().compose(new THREE.Vector3(...h.at), new THREE.Quaternion().setFromEuler(new THREE.Euler(h.rot[0] * D, h.rot[1] * D, h.rot[2] * D)), new THREE.Vector3(1, 1, 1)));
    const s = this.g.scale.clone(), q = new THREE.Vector3(); m.decompose(this.g.position, this.g.quaternion, q); this.g.scale.copy(s);
  }
  /** world position of this object (or of a point above it) */
  world(off = [0, 0, 0]) { this.g.updateWorldMatrix(true, false); return new THREE.Vector3(...off).applyMatrix4(this.g.matrixWorld); }
}
export {inkMat};
