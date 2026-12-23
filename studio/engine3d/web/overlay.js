// Studio 3D – 2D graphics on top of the 3D picture: captions, cards, stamps, counters, labels, bars, flashes.
import {THREE, clamp, lerp, smooth, EASE, rng, wob} from './core.js';
const W = 1080, H = 1920;
const STY = {
  yellow: {bg: '#ffd628', fg: '#14121a'}, white: {bg: '#ffffff', fg: '#14121a'}, black: {bg: '#14121a', fg: '#ffffff'}, red: {bg: '#e02b35', fg: '#ffffff'}, green: {bg: '#1f9d55', fg: '#ffffff'}, blue: {bg: '#1f6fe0', fg: '#ffffff'},
  plain: {fg: '#ffffff', stroke: '#14121a'}, plainYellow: {fg: '#ffd628', stroke: '#14121a'}, plainRed: {fg: '#ff3b3b', stroke: '#ffffff'},
};
export class Overlay {
  constructor(k) { this.k = k; this.items = []; this.fl = []; this.sp = []; this.cap = {y: 0.755, hl: '#ffd628', font: 'Poppins', size: 88, on: true, ...(k.meta.caption || {})}; this.disp = k.meta.display || []; this.vig = null; this.group(); }
  group() {                    // caption groups of max 3 words
    const d = new Map(this.disp.map(([l, w, x]) => [l + '|' + String(w).toLowerCase(), x])); const G = [];
    this.k.tl.L.forEach((ln, li) => { let cur = []; for (const w of ln.words) { const key = li + '|' + w.w.toLowerCase(), x = d.has(key) ? d.get(key) : w.w; if (x === '') { if (cur.length) cur[cur.length - 1].t1 = w.t1; else if (G.length && G[G.length - 1].li === li) { const q = G[G.length - 1]; q[q.length - 1].t1 = w.t1; } continue; } cur.push({w: x.toUpperCase(), t0: w.t0, t1: w.t1}); if (cur.length === 3 || cur.map((c) => c.w).join(' ').length > 15 || /[.,:?!]$/.test(x)) { cur.li = li; G.push(cur); cur = []; } } if (cur.length) { cur.li = li; G.push(cur); } });
    G.forEach((q, i) => { q.end = Math.min(q[q.length - 1].t1 + 0.45, G[i + 1] ? G[i + 1][0].t0 : this.k.T); }); this.G = G;
  }
  api() {
    const c = (x) => this.k.tl.cue(x), add = (kind, cue, o) => { const it = {kind, t: c(cue), ...o, until: o.until != null ? c(o.until) : 1e9}; if (it.until <= it.t) this.k.warn.push(`${kind} "${o.text ?? ''}" at ${it.t.toFixed(1)} s is never visible: 'until' (${it.until.toFixed(1)} s) lies before its start`); this.items.push(it); return it; };
    return {
      /** text card. o: until y (0-1) x rot size style (yellow white black red green blue plain plainYellow plainRed) font ('Anton'|'Alfa'|'Poppins'|'Bangers') hl (word) */
      card: (cue, text, o = {}) => { const it = add('card', cue, {text, y: 0.16, x: 0.5, rot: -2, size: 120, style: 'yellow', font: 'Anton', ...o}); if (it.t > 0.05 && o.sound !== false) this.k.snd(it.t, 'pop', {level: 0.7}); },
      /** rubber stamp that slams in */
      stamp: (cue, text, o = {}) => { const it = add('stamp', cue, {text, y: 0.2, x: 0.5, rot: -7, size: 150, color: '#e02b35', ...o}); this.k.snd(it.t + 0.1, 'impact', {level: 0.9}); this.k.shake(it.t + 0.12, 0.5, 0.35); },
      /** running number. o: from to dur fmt ((n) => text) y size until, lin: true = even speed (clock) */
      counter: (cue, o = {}) => { const it = add('counter', cue, {from: 0, to: 100, dur: 1.2, y: 0.17, x: 0.5, size: 190, style: 'plain', font: 'Anton', fmt: (n) => String(Math.round(n)), ...o}); this.k.snd(it.t, 'count', {dur: it.dur, level: 0.6}); },
      /** name tag with a line to a 3D point. at: object or [x,y,z]; o: dx dy (px) until */
      label: (cue, text, at, o = {}) => { const it = add('label', cue, {text, at, dx: 220, dy: -190, size: 56, style: 'white', ...o}); this.k.snd(it.t, 'tick', {level: 1.6}); },
      /** hand-drawn circle around a 3D point */
      circle: (cue, at, o = {}) => { const it = add('circle', cue, {at, r: 170, color: '#ff2d3d', ...o}); this.k.snd(it.t, 'swish', {level: 0.5}); },
      /** arrow that points at a 3D point. o: from [dx, dy] px */
      arrow: (cue, at, o = {}) => { add('arrow', cue, {at, from: [-260, -300], color: '#ffd628', ...o}); },
      /** game-style bar. o: from to (0-1) at/dur of the change, y, color, text */
      bar: (cue, o = {}) => { add('bar', cue, {from: 1, to: 0, change: null, dur: 0.6, y: 0.1, w: 620, color: '#ff3b4d', text: '', ...o, ch: o.change != null ? c(o.change) : c(cue)}); },
      /** countdown ring */
      timer: (cue, o = {}) => { add('timer', cue, {n: 3, y: 0.2, x: 0.5, r: 90, ...o}); },
      caption: (o) => { Object.assign(this.cap, o); },
    };
  }
  flash(t, color = '#ffffff', dur = 0.18) { this.fl.push({t, color, dur}); }
  speed(t, dur = 0.6, o = {}) { this.sp.push({t, dur, color: '#ffffff', n: 70, r: 0.36, ...o}); }
  proj(at, cam) { const p = at && at.world ? at.world([0, at.bones ? 0 : (at.h || 0) * 0.5, 0]) : new THREE.Vector3(...at); if (at && at.bones && at.bones.head) at.bones.head.getWorldPosition(p); p.project(cam); return [(p.x * 0.5 + 0.5) * W, (-p.y * 0.5 + 0.5) * H, p.z < 1]; }
  font(x, name, size) { x.font = `${name === 'Poppins' ? 800 : 400} ${size}px ${name}`; }
  rr(x, a, b, w, h, r) { x.beginPath(); x.roundRect(a, b, w, h, r); }
  /** multi-line text box centred on 0,0 */
  box(x, it, size, text = it.text) {
    const s = STY[it.style] || STY.yellow, L = String(text).split('\n'), f = {Anton: 'Anton', Alfa: 'Alfa', Poppins: 'Poppins', Bangers: 'Bangers', Kalam: 'Kalam'}[it.font] || 'Anton'; this.font(x, f, size); let w = Math.max(...L.map((l) => x.measureText(l).width)); const max = W * Math.min(0.9, it.maxW ?? 0.88) - (s.bg ? size * 0.6 : 0); if (w > max) { size *= max / w; this.font(x, f, size); w = max; }
    const lh = size * (f === 'Anton' ? 1.2 : 1.12), h = lh * L.length; x.textAlign = 'center'; x.textBaseline = 'middle'; x.lineJoin = 'round';
    if (s.bg) { x.shadowColor = 'rgba(10,6,20,.45)'; x.shadowBlur = 26; x.shadowOffsetY = 12; x.fillStyle = s.bg; this.rr(x, -w / 2 - size * 0.3, -h / 2 - size * 0.14, w + size * 0.6, h + size * 0.28, size * 0.13); x.fill(); x.shadowColor = 'transparent'; x.shadowBlur = 0; x.shadowOffsetY = 0; }
    L.forEach((l, i) => { const y = (i - (L.length - 1) / 2) * lh + size * (f === 'Anton' ? 0.055 : 0.04); if (s.stroke) { x.strokeStyle = s.stroke; x.lineWidth = size * 0.17; x.strokeText(l, 0, y); } if (it.hl && l.includes(it.hl)) { const tw = x.measureText(l).width; let a = -tw / 2; x.textAlign = 'left'; for (const part of l.split(new RegExp(`(${it.hl.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')})`))) { x.fillStyle = part === it.hl ? it.hlColor || '#e02b35' : s.fg; x.fillText(part, a, y); a += x.measureText(part).width; } x.textAlign = 'center'; } else { x.fillStyle = s.fg; x.fillText(l, 0, y); } }); return [w, h];
  }
  draw(x, t, cam, shot) {
    if (!this.vig) { const c = document.createElement('canvas'); c.width = W / 4; c.height = H / 4; const q = c.getContext('2d'), gr = q.createRadialGradient(W / 8, H / 8, H / 14, W / 8, H / 8, H / 6.2); gr.addColorStop(0, 'rgba(10,4,24,0)'); gr.addColorStop(1, 'rgba(10,4,24,.34)'); q.fillStyle = gr; q.fillRect(0, 0, W / 4, H / 4); this.vig = c; }
    x.drawImage(this.vig, 0, 0, W, H); x.save();
    for (const s of this.sp) { const u = (t - s.t) / s.dur; if (u < 0 || u > 1) continue; const r = rng(Math.floor(t * 15) + 5), a = Math.min(1, u * 8, (1 - u) * 4); x.fillStyle = s.color; x.globalAlpha = 0.85 * a; for (let i = 0; i < s.n; i++) { const an = (i + r() * 0.9) / s.n * 6.283, r0 = (s.r + r() * 0.22) * H * 0.8, w = 0.004 + r() * 0.011, cx = W / 2, cy = H * 0.45; x.beginPath(); x.moveTo(cx + Math.cos(an) * r0 * 0.72, cy + Math.sin(an) * r0); x.lineTo(cx + Math.cos(an - w) * H, cy + Math.sin(an - w) * H * 1.2); x.lineTo(cx + Math.cos(an + w) * H, cy + Math.sin(an + w) * H * 1.2); x.fill(); } } x.globalAlpha = 1;
    for (const it of this.items) { if (t < it.t || t > it.until + (/label|circle|arrow/.test(it.kind) ? 0 : 0.1)) continue; this.item(x, it, t, cam); }
    if (this.cap.on) this.captions(x, t);
    for (const f of this.fl) { const u = (t - f.t) / f.dur; if (u >= 0 && u < 1) { x.globalAlpha = (1 - u) * 0.92; x.fillStyle = f.color; x.fillRect(0, 0, W, H); x.globalAlpha = 1; } }
    if (shot.o.cut === 'flash' && t - shot.t < 0.2 && shot.t > 0.05) { x.globalAlpha = 1 - (t - shot.t) / 0.2; x.fillStyle = '#ffffff'; x.fillRect(0, 0, W, H); x.globalAlpha = 1; }
    x.restore();
  }
  item(x, it, t, cam) {
    const s = t - it.t, out = t > it.until ? 1 - smooth((t - it.until) / 0.1) : 1; x.save(); x.globalAlpha = out;
    const first = it.t < 0.05;                     // hook text is there from frame 0, it only punches
    if (it.kind === 'card' || it.kind === 'counter') { const k = first ? 1 + 0.06 * Math.exp(-s * 9) * Math.cos(s * 22) : EASE.back(clamp(s / 0.3)); x.translate(it.x * W, it.y * H + wob(t * 0.8, it.t + 2) * 5); x.rotate((it.rot || 0) * Math.PI / 180 + wob(t * 0.7, it.t) * 0.008); let z = Math.max(0.01, k); let tx = it.text; if (it.kind === 'counter') { const u = clamp(s / it.dur), e = it.lin ? u : 1 - (1 - u) ** 2.4; tx = it.fmt(lerp(it.from, it.to, e)); z *= u < 1 ? 1 + 0.03 * Math.sin(s * 50) : 1 + 0.16 * Math.exp(-(s - it.dur) * 8); } x.scale(z, z); this.box(x, it, it.size, tx); }
    else if (it.kind === 'stamp') { const u = clamp(s / 0.13), z = lerp(2.6, 1, EASE.in(u)) * (1 + (u >= 1 ? 0.06 * Math.exp(-(s - 0.13) * 12) * Math.cos((s - 0.13) * 40) : 0)); x.globalAlpha *= Math.min(1, u * 2); x.translate(it.x * W, it.y * H); x.rotate(it.rot * Math.PI / 180); x.scale(z, z); let size = it.size; this.font(x, 'Alfa', size); let w = x.measureText(it.text).width; if (w > W * 0.78) { size *= W * 0.78 / w; this.font(x, 'Alfa', size); w = W * 0.78; } x.textAlign = 'center'; x.textBaseline = 'middle'; x.lineJoin = 'round'; const pw = w + size * 0.62, ph = size * 1.42; x.fillStyle = '#fffaf0'; x.shadowColor = 'rgba(10,6,20,.45)'; x.shadowBlur = 24; x.shadowOffsetY = 10; this.rr(x, -pw / 2, -ph / 2, pw, ph, size * 0.16); x.fill(); x.shadowColor = 'transparent'; x.strokeStyle = it.color; x.lineWidth = size * 0.085; this.rr(x, -pw / 2 + size * 0.09, -ph / 2 + size * 0.09, pw - size * 0.18, ph - size * 0.18, size * 0.1); x.stroke(); x.fillStyle = it.color; x.fillText(it.text, 0, size * 0.03); }
    else if (it.kind === 'label') { const [px, py, ok] = this.proj(it.at, cam); if (ok) { const k = EASE.out(clamp(s / 0.25)), tx = clamp(px + it.dx, 190, W - 190), ty = clamp(py + it.dy, 130, H * 0.7), ex = lerp(px, tx, k), ey = lerp(py, ty, k); x.strokeStyle = '#ffffff'; x.lineWidth = 7; x.lineCap = 'round'; x.shadowColor = 'rgba(0,0,0,.5)'; x.shadowBlur = 8; x.beginPath(); x.moveTo(px, py); x.lineTo(ex, ey); x.stroke(); x.fillStyle = '#ffffff'; x.beginPath(); x.arc(px, py, 13, 0, 7); x.fill(); x.shadowColor = 'transparent'; if (s > 0.18) { const z = EASE.back(clamp((s - 0.18) / 0.25)); x.translate(tx, ty); x.scale(z, z); this.box(x, {style: it.style, font: 'Poppins', maxW: 0.6, text: it.text}, it.size); } } }
    else if (it.kind === 'circle') { const [px, py, ok] = this.proj(it.at, cam); if (ok) { const u = EASE.inOut(clamp(s / 0.4)); x.translate(px, py); x.rotate(-0.6); x.strokeStyle = it.color; x.lineWidth = 17; x.lineCap = 'round'; x.beginPath(); for (let i = 0; i <= 60 * u; i++) { const a = i / 60 * 6.283 * 1.08, r = it.r * (1 + 0.05 * Math.sin(a * 2 + 1) + i * 0.0012); x[i ? 'lineTo' : 'moveTo'](Math.cos(a) * r * 1.1, Math.sin(a) * r * 0.95); } x.stroke(); } }
    else if (it.kind === 'arrow') { const [px, py, ok] = this.proj(it.at, cam); if (ok) { const b = 18 * Math.sin(t * 9), a = Math.atan2(-it.from[1], -it.from[0]), L = Math.hypot(...it.from) * EASE.out(clamp(s / 0.25)); x.translate(px - Math.cos(a) * (54 - b), py - Math.sin(a) * (54 - b)); x.rotate(a); x.lineJoin = 'round'; x.beginPath(); x.moveTo(0, 0); x.lineTo(-90, -66); x.lineTo(-90, -27); x.lineTo(-L, -20); x.lineTo(-L, 20); x.lineTo(-90, 27); x.lineTo(-90, 66); x.closePath(); x.strokeStyle = '#14121a'; x.lineWidth = 20; x.stroke(); x.fillStyle = it.color; x.fill(); } }
    else if (it.kind === 'bar') { const u = EASE.out(clamp((t - it.ch) / it.dur)), v = lerp(it.from, it.to, t < it.ch ? 0 : u), y = it.y * H, X = W / 2 - it.w / 2; const j = t > it.ch && t < it.ch + 0.4 ? wob(t * 30, 3) * 9 : 0; x.translate(j, 0); x.fillStyle = '#14121a'; this.rr(x, X - 12, y - 12, it.w + 24, 74, 22); x.fill(); x.fillStyle = '#4a4458'; this.rr(x, X, y, it.w, 50, 14); x.fill(); if (v > 0.012) { x.fillStyle = it.color; this.rr(x, X, y, Math.max(14, it.w * v), 50, 14); x.fill(); x.fillStyle = 'rgba(255,255,255,.32)'; this.rr(x, X + 6, y + 6, Math.max(4, it.w * v - 12), 13, 6); x.fill(); } if (it.text) { this.font(x, 'Anton', 58); x.textAlign = 'left'; x.textBaseline = 'alphabetic'; x.strokeStyle = '#14121a'; x.lineWidth = 13; x.lineJoin = 'round'; x.strokeText(it.text, X, y - 24); x.fillStyle = '#ffffff'; x.fillText(it.text, X, y - 24); } }
    else if (it.kind === 'timer') { const left = it.n - s; if (left > 0) { const n = Math.ceil(left), f = left % 1 || 1; x.translate(it.x * W, it.y * H); const z = 1 + 0.22 * Math.max(0, f - 0.8) * 5; x.scale(z, z); x.fillStyle = '#14121a'; x.beginPath(); x.arc(0, 0, it.r + 14, 0, 7); x.fill(); x.strokeStyle = '#ffd628'; x.lineWidth = 16; x.beginPath(); x.arc(0, 0, it.r, -1.571, -1.571 + 6.283 * left / it.n); x.stroke(); this.font(x, 'Anton', it.r * 1.15); x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = '#ffffff'; x.fillText(String(n), 0, it.r * 0.07); } }
    x.restore();
  }
  captions(x, t) {
    const q = this.G.find((G) => t >= G[0].t0 - 0.05 && t < G.end); if (!q) return; const c = this.cap; let size = c.size; this.font(x, c.font, size); const sp = size * 0.34; let w = q.reduce((a, b) => a + x.measureText(b.w).width, 0) + sp * (q.length - 1); if (w > W * 0.9) { size *= W * 0.9 / w; this.font(x, c.font, size); w = W * 0.9; } const s2 = size * 0.34; w = q.reduce((a, b) => a + x.measureText(b.w).width, 0) + s2 * (q.length - 1);
    const y = c.y * H; let a = W / 2 - w / 2; x.textAlign = 'center'; x.textBaseline = 'middle'; x.lineJoin = 'round';
    for (const o of q) { const ow = x.measureText(o.w).width, on = t >= o.t0 - 0.04, cur = on && t < o.t1 + 0.1; if (on) { const z = 1 + 0.1 * Math.exp(-(t - o.t0 + 0.04) * 14); x.save(); x.translate(a + ow / 2, y); x.scale(z, z); x.strokeStyle = '#14121a'; x.lineWidth = size * 0.24; x.shadowColor = 'rgba(0,0,0,.45)'; x.shadowBlur = 14; x.shadowOffsetY = 6; x.strokeText(o.w, 0, 0); x.shadowColor = 'transparent'; x.fillStyle = cur ? c.hl : '#ffffff'; x.fillText(o.w, 0, 0); x.restore(); } a += ow + s2; }
  }
}
