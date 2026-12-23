// Studio 3D – sets (place + light + sky), camera shots, effects, overlay graphics, rendering.
import {THREE, D, clamp, lerp, smooth, EASE, ease, wob, rng, mat, flat, glass, mesh, place, g, geo, tex, Obj, Track, Timeline, U} from './core.js';
import {Person, Animal, Bird, Slime} from './actors.js';
import {makeProps} from './props.js';
import {makeSets} from './sets.js';
import {makeBody} from './body.js';
import {Overlay} from './overlay.js';

const W = 1080, H = 1920;

// light moods. sky = [top, middle, horizon]; key az/el in degrees (0 = from the camera, 90 = from the right)
export const MOOD = {
  day: {sky: ['#1b7df0', '#58b8fb', '#d3f0ff'], key: ['#fff3d6', 2.7, 40, 48], hemi: ['#d6ecff', '#8fae7a', 1.25], fog: ['#cfeaff', 26, 90]},
  golden: {sky: ['#5a7fd0', '#ffb877', '#ffeab8'], key: ['#ffdcab', 2.8, -48, 30], hemi: ['#ffe6cc', '#b08a78', 1.2], fog: ['#ffc98f', 22, 80]},
  sunset: {sky: ['#2b2a66', '#d9547a', '#ffb05c'], key: ['#ff9a62', 2.8, 60, 16], hemi: ['#e9a0b8', '#4a3560', 1.0], fog: ['#e8895f', 20, 75]},
  night: {sky: ['#0a1035', '#1b2d70', '#4066b4'], key: ['#c4d4ff', 2.1, -38, 46], hemi: ['#7f9bea', '#333c70', 1.2], fog: ['#1b2f66', 16, 62], stars: 1},
  storm: {sky: ['#2a3444', '#566679', '#9aa8b4'], key: ['#e2ebf5', 2.3, 34, 46], hemi: ['#b4c2d2', '#5b6068', 1.3], fog: ['#7f8d9a', 16, 60]},
  winter: {sky: ['#7fa6cf', '#bcd3e6', '#f0f6fa'], key: ['#fff6ea', 2.2, 36, 34], hemi: ['#dbeaf7', '#b9c9d8', 1.45], fog: ['#dfeaf2', 16, 60]},
  indoor: {sky: ['#3a3350', '#5b4a6a', '#8a6a72'], key: ['#ffedd0', 2.5, 34, 52], hemi: ['#ffe9d6', '#8d6f6a', 1.35], fog: ['#6a5668', 30, 90]},
  spooky: {sky: ['#120e2b', '#33255c', '#5f4b8e'], key: ['#b8c6ff', 1.9, -50, 34], hemi: ['#8573d0', '#30244f', 1.15], fog: ['#261c46', 12, 42]},
  dungeon: {sky: ['#171126', '#2c2145', '#46345f'], key: ['#ffd2a0', 2.4, 30, 40], hemi: ['#a596e0', '#4a3a68', 1.3], fog: ['#2e2248', 14, 50]},
  void: {sky: ['#050a1c', '#0a1737', '#14305f'], key: ['#ffffff', 2.0, 30, 44], hemi: ['#b9d0ff', '#6a72b8', 1.5], fog: ['#0a1737', 24, 80]},
  studio: {sky: ['#ffb82e', '#ffc94f', '#ffe08a'], key: ['#fff6e2', 2.6, 34, 46], hemi: ['#fff3d8', '#e0a24a', 1.35], fog: ['#ffd36b', 30, 90]},
  red: {sky: ['#3a0710', '#a3182a', '#ff6a4a'], key: ['#ffd0a8', 2.6, 34, 40], hemi: ['#ff9a86', '#4a1020', 1.05], fog: ['#a3202f', 18, 60]},
  space: {sky: ['#02030c', '#060a1f', '#0d1330'], key: ['#fff4dc', 3.2, 62, 22], hemi: ['#4a62a8', '#0a0d20', 0.6], fog: ['#02030c', 200, 900], stars: 2},
  underwater: {sky: ['#1590cc', '#0f66a3', '#0a4a80'], key: ['#d8f8ff', 2.4, 16, 62], hemi: ['#93e4f6', '#2a6a92', 1.35], fog: ['#0a5a92', 7, 34]},
};

export class Set3 {
  constructor(k, mood = 'day', o = {}) {
    this.k = k; this.scene = new THREE.Scene(); this.objs = []; this.o = o; const M = this.M = typeof mood === 'string' ? {...MOOD[mood]} : {...MOOD.day, ...mood};
    if (typeof mood === 'string' && !MOOD[mood]) throw new Error(`mood "${mood}" unknown: ${Object.keys(MOOD).join(' ')}`);
    if (o.sky) M.sky = o.sky; if (o.fog) M.fog = o.fog; if (o.key) M.key = o.key; if (o.hemi) M.hemi = o.hemi;
    this.scene.fog = new THREE.Fog(M.fog[0], M.fog[1], M.fog[2]);
    this.skyM = new THREE.ShaderMaterial({side: THREE.BackSide, depthWrite: false, fog: false, uniforms: {a: {value: new THREE.Color(M.sky[0])}, b: {value: new THREE.Color(M.sky[1])}, c: {value: new THREE.Color(M.sky[2])}, sd: {value: new THREE.Vector3()}, sc: {value: new THREE.Color(M.key[0])}, sg: {value: o.sunGlow ?? (M.stars ? 0.0 : 0.55)}, dm: {value: 1}},
      vertexShader: 'varying vec3 d; void main(){ d = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.0); }',
      fragmentShader: 'uniform vec3 a,b,c,sd,sc; uniform float sg,dm; varying vec3 d; void main(){ float h = normalize(d).y; vec3 q = h > 0.0 ? mix(c, mix(b, a, smoothstep(0.16,0.75,h)), smoothstep(0.0,0.22,h)) : c; float s = max(dot(normalize(d), normalize(sd)), 0.0); q += sc*(pow(s,6.0)*0.18 + pow(s,60.0)*0.35)*sg; gl_FragColor = vec4(mix(vec3(0.012,0.016,0.045)*(1.0+h), q, dm),1.0);\n#include <colorspace_fragment>\n }'});
    this.sky = new THREE.Mesh(g.ball(32), this.skyM); this.sky.scale.setScalar(700); this.sky.frustumCulled = false; this.sky.renderOrder = -10; this.scene.add(this.sky);
    this.hemi = new THREE.HemisphereLight(M.hemi[0], M.hemi[1], M.hemi[2]); this.key = new THREE.DirectionalLight(M.key[0], M.key[1]); this.key.castShadow = true;
    const sh = this.key.shadow; sh.mapSize.set(2048, 2048); sh.bias = -0.0006; sh.normalBias = 0.025; sh.radius = 5; this.scene.add(this.hemi, this.key, this.key.target);
    const az = M.key[2] * D, el = M.key[3] * D; this.dir = new THREE.Vector3(Math.sin(az) * Math.cos(el), Math.sin(el), Math.cos(az) * Math.cos(el)); this.skyM.uniforms.sd.value.copy(o.sunDir ? new THREE.Vector3(...o.sunDir) : this.dir);
    if (M.stars) this.stars(M.stars === 2 ? 900 : 320, M.stars === 2);
    this.fog0 = new THREE.Color(M.fog[0]); this.dark = new THREE.Color('#0b1028'); this.dimT = new Track(1); this.fxs = []; this.lights = [];
    k.sets.push(this);
  }
  stars(n, all) { const r = rng(5), p = []; for (let i = 0; i < n; i++) { const a = r() * 6.283, y = all ? r() * 2 - 1 : r() * 0.95 + 0.05, q = Math.sqrt(1 - y * y); p.push(Math.cos(a) * q * 600, y * 600, Math.sin(a) * q * 600); } const b = new THREE.BufferGeometry(); b.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); this.scene.add(new THREE.Points(b, new THREE.PointsMaterial({color: '#ffffff', size: 3.4, sizeAttenuation: false, fog: false, transparent: true, opacity: 0.9}))); }
  /** stars that appear when the set is dimmed */
  nightSky() { this.stars(420); this.nightStars = this.scene.children[this.scene.children.length - 1]; return this; }
  /** static mesh / group into this set */
  add(m) { this.scene.add(m); return m; }
  /** coloured lamp. o: at, color, power, reach, flicker */
  lamp(o = {}) { const l = new THREE.PointLight(o.color || '#ffb066', (o.power ?? 1) * 14, o.reach ?? 9, 1.7); l.position.set(...(o.at || [0, 2, 1])); (o.on ? (o.on.bones?.[o.bone] || o.on.g) : this.scene).add(l); this.lights.push({l, p: l.intensity, fl: o.flicker ?? 0, s: this.lights.length + 3, from: o.from != null ? this.k.tl.cue(o.from) : -1, until: o.until != null ? this.k.tl.cue(o.until) : 1e9}); return this; }
  /** brightness of the whole set over time (0 dark - 1 normal - 2 bright) */
  dim(cue, v, dur = 0.4) { this.dimT.to(this.k.tl.cue(cue), v, dur, 'smooth'); return this; }
  light(t, focus, r) {
    const d = this.dimT.at(t), dk = Math.min(1, d); this.key.intensity = this.M.key[1] * d; this.hemi.intensity = this.M.hemi[2] * (0.22 + 0.78 * d); this.skyM.uniforms.dm.value = dk; this.scene.fog.color.copy(this.dark).lerp(this.fog0, dk); if (this.nightStars) this.nightStars.material.opacity = 0.9 * (1 - dk);
    const R = clamp(r, 2.2, 26); this.key.target.position.copy(focus); this.key.position.copy(focus).addScaledVector(this.dir, 40);
    const c = this.key.shadow.camera; c.left = -R; c.right = R; c.top = R; c.bottom = -R; c.near = 5; c.far = 90; c.updateProjectionMatrix();
    for (const x of this.lights) x.l.intensity = (t >= x.from && t < x.until ? x.p : 0) * (1 + (x.fl ? wob(t * 11, x.s) * x.fl : 0));
  }
}

export class Kit {
  constructor(tl, meta = {}) {
    this.meta = meta; this.tl = new Timeline(tl); this.T = tl.T; this.sets = []; this.shots = []; this.sounds = []; this.shakes = []; this.curSet = null; this.warn = [];
    this.gl = new THREE.WebGLRenderer({antialias: true, preserveDrawingBuffer: true, powerPreference: 'high-performance'}); this.gl.setPixelRatio(1); this.gl.setSize(W, H, false);
    this.gl.shadowMap.enabled = true; this.gl.shadowMap.type = THREE.PCFSoftShadowMap; this.gl.toneMapping = THREE.NeutralToneMapping; this.gl.toneMappingExposure = 1.0;
    this.cam3 = new THREE.PerspectiveCamera(34, W / H, 0.05, 1500); this.cv = document.createElement('canvas'); this.cv.width = W; this.cv.height = H; this.cx = this.cv.getContext('2d', {alpha: false, willReadFrequently: true});
    this.ov = new Overlay(this); this.camPos = new THREE.Vector3(0, 1.5, 6);
  }
  snd(t, kind, o = {}) { this.sounds.push({t: Math.max(0, t), kind, ...o}); }
  shake(t, amp = 0.4, dur = 0.4) { this.shakes.push({t, amp, dur}); }

  // ---------------------------------------------------------------- the api handed to scene.js
  api() {
    const k = this, c = (x) => k.tl.cue(x), need = () => { if (!k.curSet) throw new Error('create a set first, e.g. const room = set.classroom()'); };
    const A = {
      T: k.T, lines: k.tl.L, cue: c, THREE, g, geo, mat, flat, glass, mesh, tex, place, rng, wob, clamp, lerp, smooth, D, MOOD,
      /** people / animals; create them after the set they belong to */
      person: (o = {}) => (need(), new Person(k, o)), animal: (kind, o = {}) => (need(), new Animal(k, kind, o)), bird: (o = {}) => (need(), new Bird(k, o)), slime: (o = {}) => (need(), new Slime(k, o)),
      /** any own model: obj([mesh, mesh, ...]) or obj(mesh) */
      obj: (m, o = {}) => { need(); const G = new THREE.Group(); for (const x of Array.isArray(m) ? m : [m]) G.add(x); const q = new Obj(k, G); if (o.h) q.h = o.h; return q; },
      use: (s) => { k.curSet = s; return s; },
      /** camera shot from this cue on (see README) */
      cam: (cue, o = {}) => { k.shot(cue, o); }, shake: (cue, amp = 0.4, dur = 0.4) => k.shake(c(cue), amp, dur), sfx: (cue, kind, o = {}) => k.snd(c(cue), kind, o),
      ...k.ov.api(),
    };
    A.prop = makeProps(k, A); A.body = makeBody(k, A); A.set = makeSets(k, A); A.fx = this.kitFx = this.fxApi(); return A;
  }
  shot(cue, o) {
    const t = this.tl.cue(cue); const set = o.set || this.curSet; if (!set) throw new Error('cam(): no set yet'); if (o.set) this.curSet = o.set;
    this.shots.push({t, set, o, n: this.shots.length}); this.shots.sort((a, b) => a.t - b.t || a.n - b.n);
    if (t > 0.05 && o.sound !== false && (o.cut === 'whip' || o.cut === 'flash' || o.cut === 'zoom')) this.snd(t - 0.12, 'whoosh', {level: 0.8, dur: 0.5});
  }
  target(on, o, t) {
    if (typeof on === 'function') on = on(t);
    if (on == null) return new THREE.Vector3(0, 1, 0); if (Array.isArray(on)) return new THREE.Vector3(...on);
    if (on.isVector3) return on.clone();
    const b = o.at === undefined ? (on.bones && on.bones.head ? 'head' : null) : o.at;
    if (typeof b === 'string' && on.bones) { if (b === 'body') { const p = on.world(); p.y += on.h * 0.5 * on.g.scale.y; return p; } if (b === 'feet') return on.world(); const q = on.bones[b === 'chest' ? 'spine' : b]; if (!q) throw new Error(`cam at:"${b}" – bones: ${Object.keys(on.bones).join(' ')}`); q.updateWorldMatrix(true, false); const p = q.getWorldPosition(new THREE.Vector3()); if (b === 'chest') p.y += 0.3; return p; }
    const p = on.world(Array.isArray(o.at) ? o.at : [0, 0, 0]); if (!Array.isArray(o.at) && on.h) p.y += on.h * 0.5 * on.g.scale.y; return p;
  }
  /** camera state of one shot at local progress */
  view(s, t, end) {
    const o = s.o, d = o.to || {}, dur = o.dur ?? Math.max(0.3, end - s.t), u = clamp((t - s.t) / dur), e = ease(o.ease || (o.to ? 'inOut' : 'lin'))(u);
    const pick = (k, def) => (d[k] !== undefined ? d[k] : o[k] !== undefined ? o[k] : def), A = o.from || [18, 6], B = d.from || A;
    let h0 = o.h ?? 2, h1 = d.h ?? (o.to ? h0 : h0 * (o.creep === undefined ? 0.92 : 1 - o.creep)), fov = lerp(o.fov ?? 30, pick('fov', 30), e);
    const az = lerp(A[0], B[0], e) + (o.orbit ? o.orbit * (t - s.t) : 0) + (o.to || o.orbit ? 0 : (t - s.t) * (o.drift ?? 1.6)), el = lerp(A[1], B[1], e), h = Math.exp(lerp(Math.log(h0), Math.log(h1), e));
    const P0 = this.target(o.on, o, o.follow === false ? s.t : t), P1 = d.on !== undefined ? this.target(d.on, d, t) : P0, p = P0.clone().lerp(P1, e);
    // eye: fixed camera position (only turns, zooms, rolls -> the perspective of the picture never changes; needed for impossible figures)
    if (o.eye) { const q = new THREE.Vector3(...o.eye).lerp(new THREE.Vector3(...(d.eye || o.eye)), e), dd = q.distanceTo(p), n = q.clone().sub(p).normalize(), r2 = new THREE.Vector3(0, 1, 0).cross(n).normalize(), u2 = n.clone().cross(r2), a0 = o.off || [0, 0], a1 = d.off || a0;
      p.addScaledVector(u2, -(lerp(a0[1], a1[1], e) + 0.06) * h).addScaledVector(r2, -lerp(a0[0], a1[0], e) * h * W / H); return {pos: q, look: p, fov: 2 * Math.atan(h / 2 / dd) / D, roll: lerp(o.roll ?? 0, pick('roll', 0), e), h, dist: dd, f: P0.lerp(P1, e)}; }
    const dist = h / 2 / Math.tan(fov * D / 2), of0 = o.off || [0, 0], of1 = d.off || of0, ox = lerp(of0[0], of1[0], e), oy = lerp(of0[1], of1[1], e);
    const dir = new THREE.Vector3(Math.sin(az * D) * Math.cos(el * D), Math.sin(el * D), Math.cos(az * D) * Math.cos(el * D)), pos = p.clone().addScaledVector(dir, dist);
    const right = new THREE.Vector3(Math.cos(az * D), 0, -Math.sin(az * D)), up = new THREE.Vector3().crossVectors(dir, right);
    // off = where the target sits in the frame: [0,0] centre, y 0.2 = 20 % of the frame height above the centre. Default: a bit above the middle (captions below)
    const sy = (oy + 0.06) * h, sx = ox * h * W / H, sh = up.clone().multiplyScalar(-sy).addScaledVector(right, -sx); pos.add(sh); p.add(sh);
    const roll = lerp(o.roll ?? 0, pick('roll', 0), e); return {pos, look: p, fov, roll, h, dist, f: P0.lerp(P1, e)};
  }
  frame(t) {
    U.time.value = t; let i = 0; for (let j = 0; j < this.shots.length; j++) if (this.shots[j].t <= t + 1e-6) i = j;
    const s = this.shots[i]; if (!s) throw new Error('no cam() shot'); const end = this.shots[i + 1] ? this.shots[i + 1].t : this.T, set = s.set;
    const upd = () => { for (const o of set.objs) o.update(t); set.scene.updateMatrixWorld(true); for (const o of set.objs) if (o.holds.length) o.late(t); };
    upd(); let v = this.view(s, t, end); this.camPos.copy(v.pos); if (set.objs.some((o) => o.looks && o.looks.some((l) => l.target === 'camera'))) { upd(); }
    const pv = this.shots[i - 1]; if (pv && s.o.cut === 'smooth' && pv.set === set) { const u = (t - s.t) / (s.o.glide ?? 0.7); if (u < 1) { const w = EASE.inOut(clamp(u)), a = this.view(pv, t, s.t); v = {pos: a.pos.lerp(v.pos, w), look: a.look.lerp(v.look, w), fov: lerp(a.fov, v.fov, w), roll: lerp(a.roll, v.roll, w), h: lerp(a.h, v.h, w), dist: lerp(a.dist, v.dist, w), f: v.f}; } }
    // hand-held life + impact shakes
    const hk = (s.o.hand ?? 0.35) * v.h * 0.012; v.pos.x += wob(t * 0.9, 1) * hk; v.pos.y += wob(t * 1.1, 2) * hk; v.look.x += wob(t * 0.8, 3) * hk * 0.6; v.look.y += wob(t * 0.7, 4) * hk * 0.6;
    let sx = 0, sy = 0, sr = 0; for (const q of [...this.shakes, ...(s.o.shake ? [{t: s.t, amp: s.o.shake, dur: 1e9, k: 1}] : [])]) { const u = (t - q.t) / q.dur; if (u >= 0 && u < 1) { const a = q.amp * (q.k ? 1 : (1 - u) ** 2); sx += wob(t * 27, 11) * a; sy += wob(t * 27, 12) * a; sr += wob(t * 25, 13) * a; } }
    const cam = this.cam3; cam.position.copy(v.pos); cam.fov = v.fov; cam.up.set(0, 1, 0); cam.lookAt(v.look); cam.rotateZ((v.roll + sr * 3) * D); cam.translateX(sx * v.h * 0.035); cam.translateY(sy * v.h * 0.035);
    // whip pan / zoom punch at the cut
    const cu = t - s.t; if (s.o.cut === 'whip' && cu < 0.22) cam.rotateY((s.o.whip ?? 1) * 0.5 * (1 - EASE.out(cu / 0.22))); if (s.o.cut === 'zoom' && cu < 0.3) cam.fov = v.fov * (1 + 0.85 * (1 - EASE.out(cu / 0.3)));
    const nx = this.shots[i + 1]; if (nx && nx.o.cut === 'whip' && nx.t - t < 0.12) cam.rotateY(-(nx.o.whip ?? 1) * 0.4 * EASE.in(1 - (nx.t - t) / 0.12));
    cam.near = Math.max(0.02, v.dist * 0.02); cam.updateProjectionMatrix(); cam.updateMatrixWorld(true); set.sky.position.copy(cam.position);
    set.light(t, v.f, v.h * 1.25); for (const f of set.fxs) f.update(t, cam);
    U.ink.value = this.meta.ink ?? 5.2; this.gl.render(set.scene, cam);
    this.cx.drawImage(this.gl.domElement, 0, 0); this.ov.draw(this.cx, t, cam, s, v);
  }

  // ---------------------------------------------------------------- particles: closed-form, so every frame can be rendered alone
  fxApi() {
    const k = this, c = (x) => k.tl.cue(x), P = (p) => (p && p.world ? p.world([0, (p.h || 0) * 0.5, 0]) : new THREE.Vector3(...(p || [0, 1, 0]))), set = () => k.curSet;
    const dummy = new THREE.Object3D();
    /** core: n instances, fn(i, t, dummy) -> visible? */
    const inst = (geom, m, n, fn, o = {}) => { const s = o.set || set(), q = new THREE.InstancedMesh(geom, m, n); q.frustumCulled = false; q.castShadow = o.shadow ?? false; s.scene.add(q); s.fxs.push({update: (t, cam) => { let any = false; for (let i = 0; i < n; i++) { dummy.position.set(0, 0, 0); dummy.rotation.set(0, 0, 0); dummy.scale.setScalar(1); const ok = fn(i, t, dummy, cam); if (!ok) dummy.scale.setScalar(0); else any = true; dummy.updateMatrix(); q.setMatrixAt(i, dummy.matrix); } q.visible = any; q.instanceMatrix.needsUpdate = true; }}); return q; };
    const shape = (n) => ({ball: g.ball(12), box: g.box(1.5, 1.5, 1.5, 0.1), star: g.slab([...Array(10)].map((_, i) => { const a = i / 10 * 6.283, r = i % 2 ? 0.45 : 1; return [Math.sin(a) * r, Math.cos(a) * r]; }), 0.3, 0.06), drop: g.ball(10), flake: g.slab([...Array(12)].map((_, i) => { const a = i / 12 * 6.283, r = i % 2 ? 0.35 : 1; return [Math.sin(a) * r, Math.cos(a) * r]; }), 0.12, 0), chip: g.plane(1.6, 1), leaf: g.ball(8)}[n || 'ball']);
    const F = {
      inst,
      /** pieces flying out. o: n color(s) speed size grav life shape spread up glow */
      burst: (cue, at, o = {}) => { const t0 = c(cue), n = o.n ?? 26, r = rng(Math.floor(t0 * 97) + n), cols = [].concat(o.color || '#ffd23f'), per = Math.ceil(n / cols.length), life = o.life ?? 0.9; let p = null;
        cols.forEach((col) => { const q = [...Array(per)].map(() => { const a = r() * 6.283, y = o.flat ? r() * 0.3 : r() * 2 - 1, m = Math.sqrt(1 - y * y), v = (o.speed ?? 3.2) * (0.45 + r() * 0.75); return {v: [Math.cos(a) * m * v, y * v + (o.up ?? 1.4), Math.sin(a) * m * v], s: (o.size ?? 0.07) * (0.6 + r() * 0.8), w: [r() * 9, r() * 9, r() * 9], l: life * (0.65 + r() * 0.5)}; });
          const s = set(); inst(shape(o.shape), o.glow ? flat(col) : mat(col, {side: o.shape === 'chip' ? THREE.DoubleSide : THREE.FrontSide}), per, (i, t, d) => { const u = t - t0, x = q[i]; if (u < 0 || u > x.l) return false; if (!p) { k.curSetAt = 1; p = P(at); } const dr = o.drag ?? 1.6, e = (1 - Math.exp(-dr * u)) / dr; d.position.set(p.x + x.v[0] * e, Math.max(o.floor ?? -99, p.y + x.v[1] * e - (o.grav ?? 4.5) * u * u * 0.5), p.z + x.v[2] * e); d.rotation.set(x.w[0] * u, x.w[1] * u, x.w[2] * u); d.scale.setScalar(x.s * Math.min(1, u * 18) * (1 - (u / x.l) ** 3)); return true; }, {set: s}); }); },
      /** smoke. o: until rate color size rise spread life wind [x,y,z]; puff: true = solid cartoon balls (good outside), default = soft haze (good indoors) */
      smoke: (cue, at, o = {}) => { const a = c(cue), b = o.until != null ? c(o.until) : a + (o.dur ?? 1.2), life = o.life ?? 1.5, rate = o.rate ?? 16, n = Math.min(220, Math.ceil((b - a) * rate) + 1), r = rng(Math.floor(a * 31) + 7), q = [...Array(n)].map((_, i) => ({t: a + i / rate, x: (r() - 0.5), y: r(), z: (r() - 0.5), s: 0.65 + r() * 0.7, r: r() * 6.28})), w = o.wind || [0, 0, 0], sz = o.size ?? 0.3, sp = o.spread ?? 0.4, soft = !o.puff;
        const haze = geo('haze', () => { const cv = document.createElement('canvas'); cv.width = cv.height = 128; const x = cv.getContext('2d'), R = rng(3); for (let i = 0; i < 26; i++) { const A = R() * 6.283, d = R() * 30, rr = 16 + R() * 20, X = 64 + Math.cos(A) * d, Y = 64 + Math.sin(A) * d, gr = x.createRadialGradient(X, Y, 0, X, Y, rr); gr.addColorStop(0, 'rgba(255,255,255,.34)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = gr; x.fillRect(0, 0, 128, 128); } return new THREE.CanvasTexture(cv); });
        const m = soft ? new THREE.MeshBasicMaterial({map: haze, color: o.color || '#e9e4ef', transparent: true, opacity: o.alpha ?? 0.62, depthWrite: false}) : mat(o.color || '#e9e4ef', {rim: 0.1, glow: o.glow || 0}), near = new THREE.Vector3();
        inst(soft ? g.plane(2.7, 2.7) : g.ball(14), m, n, (i, t, d, cam) => { const x = q[i], u = (t - x.t) / life; if (u < 0 || u >= 1 || x.t > b) return false; const p = P(typeof at === 'function' ? at(x.t) : at), s = t - x.t; d.position.set(p.x + x.x * sp * (1 + u) + w[0] * s, p.y + (o.rise ?? 1) * s * (0.7 + x.y * 0.5) + w[1] * s, p.z + x.z * sp * (1 + u) + w[2] * s); const k = sz * x.s * (0.35 + 0.9 * EASE.out(u)) * (1 - smooth((u - 0.55) / 0.45)); if (near.copy(cam.position).distanceTo(d.position) < k * 1.7 + 0.35) return false; d.scale.setScalar(k * (soft ? 1.35 : 1)); if (soft) { d.quaternion.copy(cam.quaternion); d.rotateZ(x.r + s * 0.5); } return true; }); },
      fire: (at, o = {}) => { const a = o.from != null ? c(o.from) : -1, b = o.until != null ? c(o.until) : 1e9, sz = o.size ?? 0.4, n = 34, r = rng(9), q = [...Array(n)].map((_, i) => ({o: i / n, x: r() - 0.5, z: r() - 0.5, s: 0.55 + r() * 0.75, f: 1.2 + r() * 0.8})); const s = set();
        for (const [col, kx, ph] of [['#ff5a1f', 1, 0], ['#ffa62b', 0.72, 0.31], ['#fff0a0', 0.42, 0.63]]) inst(g.ball(12), flat(col), n, (i, t, d) => { if (t < a || t > b) return false; const x = q[i], u = (t * x.f * 0.95 + x.o + ph) % 1, p = P(at); d.position.set(p.x + x.x * sz * 0.9 * (1 - u * 0.75) + wob(t * 5 + i, 3) * sz * 0.1, p.y + u * sz * 2.1 * (0.7 + kx * 0.3), p.z + x.z * sz * 0.9 * (1 - u * 0.75) + (1 - kx) * sz * 0.3); const q0 = Math.min(1, u * 7) * (1 - u) ** 0.85; d.scale.set(sz * 0.33 * kx * x.s * q0, sz * 0.62 * kx * x.s * q0, sz * 0.33 * kx * x.s * q0); return true; }, {set: s});
        if (o.light !== false) s.lamp({at: Array.isArray(at) ? [at[0], at[1] + sz * 1.4, at[2] + sz] : [0, sz * 1.4, sz], on: Array.isArray(at) ? null : at, color: '#ff9a4a', power: sz * 1.25, reach: 5 + sz * 7, flicker: 0.35, from: o.from, until: o.until}); if (o.smoke !== false && a < 1e8) F.smoke(Math.max(0, a), at, {until: o.until ?? 'END', rate: 9, color: o.smokeColor || '#4a4452', size: sz * 0.9, rise: sz * 3.4, spread: sz * 0.5, life: 1.9}); },
      explode: (cue, at, o = {}) => { const s = o.size ?? 1, t0 = c(cue), cs = set(); F.burst(cue, at, {n: 26, color: ['#ffb020', '#ff5a1f', '#fff2a8'], speed: 5 * s, size: 0.16 * s, grav: 1.5, life: 0.75, glow: 1}); F.burst(cue, at, {n: 18, color: ['#3a3040', '#6b5a63'], speed: 6 * s, size: 0.09 * s, shape: 'box', life: 1.2, grav: 8});
        for (const [col, r0, d0] of [['#fff6c4', 0.95, 0.32], ['#ff9a2b', 1.25, 0.42]]) inst(g.ball(28), flat(col), 1, (i, t, d) => { const u = (t - t0) / d0; if (u < 0 || u > 1) return false; d.position.copy(P(at)); d.scale.setScalar(r0 * s * EASE.out(u) * (1 - u ** 4)); return true; }, {set: cs});
        if (o.smoke !== false) F.smoke(t0 + 0.08, at, {puff: true, dur: 0.3, rate: 50, color: o.smoke || '#6b5f6c', size: 0.5 * s, rise: 0.9 * s, spread: 1.5 * s, life: 1.1}); F.ring(cue, at, {color: '#fff2c4', size: 3.4 * s}); k.shake(t0, 0.9 * Math.min(1.4, s), 0.7); k.ov.flash(t0, '#fff4d0', 0.16); k.snd(t0, 'boom', {level: Math.min(1.3, 0.8 + s * 0.3)}); },
      ring: (cue, at, o = {}) => { const t0 = c(cue), d0 = o.dur ?? 0.5; inst(g.torus(1, 0.035, 360, 56), flat(o.color || '#ffffff', {alpha: 0.85}), 1, (i, t, d, cam) => { const u = (t - t0) / d0; if (u < 0 || u > 1) return false; d.position.copy(P(at)); if (o.flat) d.rotation.x = Math.PI / 2; else d.quaternion.copy(cam.quaternion); d.scale.setScalar((o.size ?? 1.6) * EASE.out(u)); d.scale.z *= Math.max(0.01, 1 - u); return true; }); },
      splash: (cue, at, o = {}) => { const s = o.size ?? 1; F.burst(cue, at, {n: 34, color: [o.color || '#8fdcff', '#ffffff'], speed: 3.6 * s, up: 4.2 * s, size: 0.085 * s, grav: 9, life: 1.0, flat: 1}); F.ring(cue, at, {color: '#ffffff', size: 1.9 * s, flat: 1, dur: 0.8}); k.snd(c(cue), 'splash', {level: Math.min(1.2, 0.6 + s * 0.4)}); },
      dust: (cue, at, o = {}) => F.smoke(cue, at, {puff: true, dur: 0.12, rate: 90, color: o.color || '#e5d3b3', size: 0.2 * (o.size ?? 1), rise: 0.35, spread: 1.1 * (o.size ?? 1), life: 0.75}),
      /** weather and floating things over the whole set. kind: snow rain embers dust bubbles leaves confetti petals stars. o: from until n area [x,y,z] centre [x,y,z] wind */
      air: (kind, o = {}) => { const a = o.from != null ? c(o.from) : -1, b = o.until != null ? c(o.until) : 1e9, K = {snow: {c: ['#ffffff'], n: 220, v: -0.9, s: 0.035, w: 0.35, sh: 'ball'}, rain: {c: ['#bfe0ff'], n: 260, v: -11, s: 0.02, w: 0, sh: 'drop', st: 14}, embers: {c: ['#ffb347', '#ff7a2b'], n: 60, v: 0.8, s: 0.022, w: 0.5, sh: 'ball', gl: 1}, dust: {c: ['#fff3cf'], n: 60, v: 0.06, s: 0.012, w: 0.3, sh: 'ball', gl: 1}, bubbles: {c: ['#d4f6ff'], n: 60, v: 0.9, s: 0.045, w: 0.25, sh: 'ball', gl: 1}, leaves: {c: ['#e8892f', '#d9502f', '#f2b53a'], n: 50, v: -0.8, s: 0.07, w: 0.9, sh: 'chip'}, confetti: {c: ['#ff4d6d', '#ffd23f', '#3fa9ff', '#4fd67a', '#b06bff'], n: 170, v: -1.7, s: 0.05, w: 0.5, sh: 'chip'}, petals: {c: ['#ffc2d6', '#ff9dbd'], n: 60, v: -0.6, s: 0.05, w: 0.8, sh: 'chip'}, stars: {c: ['#fff6c4'], n: 40, v: 0.1, s: 0.03, w: 0.2, sh: 'star', gl: 1}}[kind]; if (!K) throw new Error(`fx.air "${kind}": snow rain embers dust bubbles leaves confetti petals stars`);
        const n = o.n ?? K.n, A = o.area || [9, 7, 9], C = o.centre || [0, 0, 0], r = rng(n + kind.length), per = Math.ceil(n / K.c.length), wd = o.wind || [0, 0];
        K.c.forEach((col) => { const q = [...Array(per)].map(() => [r(), r(), r(), 0.6 + r() * 0.8, r() * 6.28]); inst(shape(K.sh), K.gl ? flat(col) : mat(col, {side: K.sh === 'chip' ? THREE.DoubleSide : THREE.FrontSide, glow: kind === 'snow' ? 0.5 : 0}), per, (i, t, d) => { if (t < a || t > b) return false; const x = q[i], v = K.v * x[3] * (o.speed ?? 1), y = (((x[1] * A[1] + v * t) % A[1]) + A[1]) % A[1], X = (((x[0] * A[0] + wd[0] * t) % A[0]) + A[0]) % A[0]; d.position.set(C[0] + X - A[0] / 2 + Math.sin(t * 1.3 * x[3] + x[4]) * K.w, C[1] + y, C[2] + (x[2] - 0.5) * A[2] + Math.cos(t * 1.1 * x[3] + x[4]) * K.w * 0.6); const s = K.s * x[3] * (o.size ?? 1); d.scale.set(s, s * (K.st || 1), s); if (K.sh === 'chip') d.rotation.set(t * 3 * x[3] + x[4], t * 2 + x[4], t * 2.6 * x[3]); return true; }); }); },
      /** glow around an object / point: additive halo. o: color size from until pulse */
      glow: (at, o = {}) => { const a = o.from != null ? c(o.from) : -1, b = o.until != null ? c(o.until) : 1e9, T0 = geo('halo', () => { const cv = document.createElement('canvas'); cv.width = cv.height = 128; const x = cv.getContext('2d'), gr = x.createRadialGradient(64, 64, 0, 64, 64, 64); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.25, 'rgba(255,255,255,.45)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = gr; x.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(cv); }), s = set(), sp = new THREE.Sprite(new THREE.SpriteMaterial({map: T0, color: o.color || '#ffd27a', blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, fog: false, opacity: o.alpha ?? 0.5})); s.scene.add(sp); s.fxs.push({update: (t) => { sp.visible = t >= a && t <= b; if (!sp.visible) return; sp.position.copy(P(at)); const z = (o.size ?? 1.5) * (1 + (o.pulse ?? 0.08) * Math.sin(t * 6)); sp.scale.set(z, z, 1); }}); return sp; },
      /** fading copies behind a fast object */
      trail: (ob, o = {}) => { const a = o.from != null ? c(o.from) : 0, b = o.until != null ? c(o.until) : 1e9, n = o.n ?? 22; inst(g.ball(12), flat(o.color || '#ffffff', {alpha: o.alpha ?? 0.6}), n, (i, t, d) => { if (t < a || t > b) return false; const u = i / n, q = ob.xf(Math.max(a, t - u * (o.len ?? 0.45))).p; d.position.set(q[0], q[1] + (o.dy ?? (ob.h || 0) * 0.5), q[2]); d.scale.setScalar((o.size ?? 0.12) * (1 - u)); return true; }); },
      flash: (cue, color, dur) => k.ov.flash(c(cue), color, dur), speed: (cue, dur, o) => k.ov.speed(c(cue), dur, o),
    }; return F;
  }
}
