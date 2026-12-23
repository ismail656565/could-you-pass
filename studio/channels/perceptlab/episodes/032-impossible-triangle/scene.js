// PERCEPT LAB 032 – CAMERA REVEAL #1: a triangle that only exists from one spot. Own geometry (three beams, open at corner B).
export default ({set, cam, fx, card, stamp, label, timer, sfx, shake, prop, obj, mesh, g, mat, flat, THREE, cue, T, clamp}) => {
  const N = 4, D0 = 82, V = new THREE.Vector3(1, 1, 1).normalize(), EYE = V.clone().multiplyScalar(D0).toArray();
  // unit coordinates -> world: centred, and warped so that the picture closes exactly for a camera at EYE
  const O = new THREE.Vector3((2 * N) / 3 + 0.5, N / 3 + 0.5, 0.5).addScaledVector(V, 0.5 * N / Math.sqrt(3));
  const warp = (x, y, z) => { const p = new THREE.Vector3(x, y, z).sub(O), s = D0 / (D0 + p.dot(V)); return [p.multiplyScalar(s), s]; };
  const COL = {x: '#ff3d81', y: '#ffd21f', z: '#1fc4ff', nx: '#8f1f4b', ny: '#a37a10', nz: '#0f6a94', cut: '#ffffff'}, F = Object.fromEntries(Object.keys(COL).map((k) => [k, []]));
  const quad = (k, a, b, c, d) => { for (const p of [a, b, c, a, c, d]) F[k].push(...warp(...p)[0].toArray()); };
  const box = (x0, x1, y0, y1, z0, z1) => {
    quad('x', [x1, y0, z0], [x1, y1, z0], [x1, y1, z1], [x1, y0, z1]); quad('nx', [x0, y0, z0], [x0, y1, z0], [x0, y1, z1], [x0, y0, z1]);
    quad('y', [x0, y1, z0], [x1, y1, z0], [x1, y1, z1], [x0, y1, z1]); quad('ny', [x0, y0, z0], [x1, y0, z0], [x1, y0, z1], [x0, y0, z1]);
    quad('z', [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]); quad('nz', [x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0]);
  };
  const w = set.space({mood: {sky: ['#04030c', '#070616', '#0c0a24'], key: ['#ffffff', 2.6, 40, 50], hemi: ['#ffffff', '#8a86c8', 1.6], fog: ['#04030c', 400, 900], stars: 0}});
  box(0, N + 1, 0, 1, 0, 1); box(N, N + 1, 0, N + 1, 0, 1);
  // third beam towards the camera, end cut along the line of sight (invisible from EYE)
  const a = N, b = N + 1;
  quad('x', [b, a, 0], [b, b, 0], [b, b, N], [b, a, N - 1]); quad('nx', [a, a, 0], [a, b, 0], [a, b, N], [a, a, N - 1]); quad('y', [a, b, 0], [b, b, 0], [b, b, N], [a, b, N]); quad('ny', [a, a, 0], [b, a, 0], [b, a, N - 1], [a, a, N - 1]); quad('cut', [a, a, N - 1], [b, a, N - 1], [b, b, N], [a, b, N]);
  obj(Object.keys(F).map((k) => { const G = new THREE.BufferGeometry(); G.setAttribute('position', new THREE.Float32BufferAttribute(F[k], 3)); return mesh(G, flat(COL[k], {side: THREE.DoubleSide}), {ink: false, shadow: false}); }));

  // the marble that runs around for ever
  const at = (ph) => { const s = ((ph % 1) + 1) % 1 * 3, i = Math.floor(s), f = (s - i) * N, p = [0.5, 0.5, 0.5]; if (i > 0) p[0] += N; if (i > 1) p[1] += N; p[i] += f; const [q, k] = warp(...p.map((c) => c + 0.95)); return [q, k]; };
  const LAP = 1.9, fall = cue('L2:camera') + 1.05, back = cue('L4:gap') + 0.12, ph0 = ((-fall / LAP) % 1 + 1) % 1;
  const ball = () => obj(mesh(g.ball(36), mat('#ffffff', {rim: 0.9, glow: 0.12}), {size: 0.42}));
  const m1 = ball().hide(fall + 1.3), m2 = ball().show(back);
  const put = (o, ph, dt = 0) => { const [q, k] = at(ph); o.p[0] = q.x; o.p[1] = q.y - 15 * dt * dt; o.p[2] = q.z + 2.4 * dt; o.s[0] = o.s[1] = o.s[2] = k; };
  m1.mod((t, o) => { if (t < fall) put(o, ph0 + t / LAP); else put(o, 0.99999, t - fall); });
  m2.mod((t, o) => put(o, ph0 + (t - T) / LAP));
  sfx(fall, 'fail', {level: 0.9});

  // corners: A top, B lower left (the fake one), C lower right
  const cA = warp(N + 0.5, N + 0.5, 0.5)[0].toArray(), cB = warp(0.5, 0.5, 0.5)[0].toArray(), cC = warp(N + 0.5, 0.5, 0.5)[0].toArray(), end = warp(N + 0.5, N + 0.5, N - 0.3)[0].toArray();
  card(0, 'ONE CORNER IS FAKE', {y: 0.12, size: 124, until: 'L1:a-0.05'}); card('L1.end+0.25', 'A, B OR C?', {y: 0.12, size: 150, until: 'L2:camera'});
  for (const [L, p, dx, dy] of [['A', cA, 215, -30], ['B', cB, -40, 205], ['C', cC, 40, 205]]) label('L0+0.7', L, p, {dx, dy, size: 92, style: 'yellow', until: 'L1-0.02'});
  const M = {eye: EYE, on: [0, 0, 0], hand: 0, off: [0, -0.01]}, H = 10.2, R = -30;
  cam(0, {...M, h: 12.5, to: {h: H, roll: R}, roll: R - 120, dur: 0.6, ease: 'out'});
  cam('L0+0.6', {...M, h: H, roll: R, to: {h: H * 0.94, roll: R + 5}, dur: 2.6, ease: 'lin'});
  // A? B? C? – only the zoom changes, the figure stays impossible
  for (const [c, L, p] of [['L1:a', 'A', cA], ['L1:b', 'B', cB], ['L1:c', 'C', cC]]) { cam(c, {...M, on: p, off: [0, -0.02], h: 5.2, roll: R, to: {h: 4.6, roll: R - 6}, dur: 0.8, ease: 'out', cut: 'zoom'}); card(c, L + '?', {y: 0.16, size: 250, style: 'white', until: c === 'L1:a' ? 'L1:b' : c === 'L1:b' ? 'L1:c' : 'L1.end+0.25'}); }
  cam('L1.end+0.25', {...M, h: 9.2, roll: R - 8, to: {h: H, roll: R}, dur: 1.3, ease: 'out'}); timer('L1.end+0.25', {n: 2, y: 0.655, r: 78});

  // the camera moves: the triangle opens
  const h0 = 2 * D0 * Math.tan(3.5 * Math.PI / 180), Z = {on: [0, 0, 0], hand: 0, fov: 7, off: [0, -0.06]}, mid = warp(2.5, 2.5, 2)[0].toArray();
  cam('L2:camera', {...Z, h: h0, from: [45, 35.2644], roll: R, to: {from: [-30, 13], h: 13.4, roll: 0, off: [0, -0.02], on: mid}, dur: 1.7, ease: 'inOut'});
  sfx('L2:camera', 'riser', {dur: 1.0}); sfx('L2:camera+0.9', 'boom', {level: 0.6}); shake('L2:camera+0.95', 0.3, 0.3);
  stamp('L3:b', 'B IS OPEN', {y: 0.135, size: 150, until: 'L4-0.05'});
  prop.beam(cB, end, {color: '#ff2d3d', r: 0.07}).draw('L3:never', 0.45).hide('L4'); fx.glow(cB, {color: '#ff5a6a', size: 3.4, from: 'L3', until: 'L4', pulse: 0.3}); fx.glow(end, {color: '#ff5a6a', size: 3.4, from: 'L3', until: 'L4', pulse: 0.3}); label('L3:never', 'GAP', cB.map((c, i) => (c + end[i]) / 2), {dx: -190, dy: -150, size: 70, until: 'L4-0.05'});
  cam('L3', {...Z, on: mid, h: 13.4, from: [-30, 13], off: [0, -0.02], to: {from: [-84, 25], h: 13.6, off: [0, -0.045]}, dur: cue('L4') - cue('L3'), ease: 'inOut'});

  // ... and closes again
  const s4 = cue('L4'), d4 = Math.max(1.0, back - 0.1 - s4);
  cam('L4', {...Z, on: mid, h: 13.6, from: [-84, 25], off: [0, -0.045], to: {on: [0, 0, 0], from: [45, 35.2644], h: h0, roll: R, off: [0, -0.06]}, dur: d4, ease: 'inOut'});
  cam(s4 + d4, {...M, off: [0, -0.06], h: h0, roll: R, to: {h: H, off: [0, -0.02]}, dur: 0.5, ease: 'out'});
  fx.flash(s4 + d4); sfx(s4 + d4, 'zap'); sfx(s4 + d4, 'ding', {f: 1320}); card(s4 + d4, 'SEE IT NOW?', {y: 0.12, size: 124});
  cam(T - 1.0, {...M, h: H, roll: R, to: {h: 12.5, roll: R + 240}, dur: 1.0, ease: 'in'});
};
