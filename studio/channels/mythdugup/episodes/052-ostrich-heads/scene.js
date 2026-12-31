// Myth Dug Up 052 (MYTH BUSTED) – ostriches don't bury their heads. Own ostrich model (body + neck on a pivot).
export default ({set, prop, cam, fx, card, stamp, counter, sfx, shake, obj, mesh, g, mat, flat, cue}) => {
  const SUN = {sky: ['#3d8fe0', '#9fd0f2', '#ffe2a8'], key: ['#fff1cf', 3.0, 40, 50], hemi: ['#d8eaff', '#c79a5a', 1.3], fog: ['#f3d9a8', 60, 220]};
  const PINK = '#e9a294';
  // body: origin on the ground under the body, facing +x
  const body = () => obj([
    mesh(g.ball(36), mat('#2b2428'), {size: [0.95, 0.62, 0.72], at: [0, 1.55, 0]}),
    mesh(g.ball(24), mat('#f5f0e6'), {size: [0.38, 0.3, 0.42], at: [-0.9, 1.75, 0]}),
    mesh(g.ball(24), mat('#f5f0e6'), {size: [0.3, 0.22, 0.34], at: [-0.75, 1.95, 0.15]}),
    mesh(g.ball(24), mat('#f5f0e6'), {size: [0.42, 0.18, 0.1], at: [-0.35, 1.45, 0.66]}),
    mesh(g.ball(24), mat('#f5f0e6'), {size: [0.42, 0.18, 0.1], at: [-0.35, 1.45, -0.66]}),
    ...[0.22, -0.22].flatMap((z) => [
      mesh(g.cyl(0.13, 0.09, 0.55), mat(PINK), {at: [0.05, 1.05, z]}),
      mesh(g.cyl(0.06, 0.05, 0.85), mat(PINK), {at: [0.05, 0.42, z]}),
      mesh(g.box(0.32, 0.08, 0.16, 0.03), mat(PINK), {at: [0.15, 0.04, z]}),
    ]),
  ], {h: 2.2});
  // neck + head: origin = neck base, upright = rot 0, leaning forward = negative z rotation
  const neck = () => obj([
    mesh(g.cyl(0.06, 0.1, 1.75), mat(PINK), {at: [0, 0.875, 0]}),
    mesh(g.ball(28), mat(PINK), {size: [0.2, 0.16, 0.16], at: [0.05, 1.8, 0]}),
    mesh(g.cone(0.07, 0.3, 18), mat('#d9a35a'), {rot: [0, 0, -90], at: [0.32, 1.76, 0]}),
    ...[0.13, -0.13].flatMap((z) => [mesh(g.ball(16), mat('#ffffff'), {size: 0.065, at: [0.11, 1.86, z]}), mesh(g.ball(12), flat('#111111'), {size: 0.04, at: [0.14, 1.865, z * 1.25]})]),
  ], {h: 1.9});
  const bird = (x, z, r0) => { const b = body().at(x, 0, z), n = neck().at(x + 0.72, 1.72, z).rot(0, 0, r0); return {b, n}; };
  const hole = (x, z, s = 1) => obj([mesh(g.disc(1, 48), flat('#6e4a2a'), {ink: false, rot: [-90, 0, 0], size: 0.55 * s, at: [0, 0.015, 0]}), mesh(g.torus(0.6 * s, 0.14 * s, 360), mat('#e2b06f'), {rot: [90, 0, 0], at: [0, 0.02, 0]})], {h: 0.3}).at(x, 0, z);
  const egg = () => obj(mesh(g.ball(28), mat('#fbf4e2'), {size: [0.2, 0.15, 0.15], at: [0, 0.15, 0]}), {h: 0.3});
  const wob = (o, amp, spd, from = 0) => o.mod((t, q) => { if (t > from) q.r[2] += Math.sin(t * spd) * amp; });

  // --- 0: the myth – huge ostrich, head down in the sand
  const d1 = set.desert({mood: SUN});
  hole(1.2, 0);
  const A = bird(0, 0, -165);
  wob(A.n, 2.5, 9);
  A.b.mod((t, q) => { q.r[2] += Math.sin(t * 9) * 1.2; });
  A.n.turn('L0:never', [0, 0, -15], 0.35, 'back');
  fx.dust(0, [1.25, 0, 0], {size: 0.9}); fx.dust(0.8, [1.25, 0, 0], {size: 0.7}); fx.burst('L0:never', [1.25, 0.2, 0], {n: 22, color: '#e2b06f', shape: 'ball', size: 0.06, speed: 3});
  sfx('L0:never', 'boing');
  card(0, 'MYTH', {style: 'red', y: 0.13, size: 200, until: 'L0:never'});
  stamp('L0:never', 'WRONG', {y: 0.15, size: 170, until: 'L1-0.05'});
  cam(0, {on: [0.75, 1.15, 0], h: 4.6, from: [-18, 8], off: [0, -0.08], to: {h: 4.0, from: [10, 6]}, dur: 1.6, ease: 'inOut'});
  cam(1.4, {on: [1.2, 0.5, 0], h: 2.4, from: [-35, 14], off: [0, -0.04], to: {h: 2.0}, cut: 'zoom', dur: 1.2});
  cam('L0:never', {on: [0.9, 3.3, 0], h: 1.7, from: [-25, 4], off: [0, -0.06], to: {h: 1.4}, cut: 'zoom', dur: 1.0});

  // --- 1: no air down there – cutaway under the sand
  const u = set.studio({color: '#c8935a'});
  const sand = obj([mesh(g.box(6, 3, 2, 0.02), mat('#d9a866'), {at: [0, -1.5, -1.05]}), ...[0, 1, 2, 3, 4].map((i) => mesh(g.ball(12), mat('#b88748'), {size: 0.12 + (i % 2) * 0.05, at: [-2 + i, -0.6 - (i % 3) * 0.6, 0]}))], {h: 3}).at(0, 1.5, 0);
  const hd = neck().at(-0.4, 3.1, 0.2).rot(0, 0, -170).size(1.3);
  wob(hd, 4, 14);
  const bub = [0, 1, 2].map((i) => prop.bubble ? prop.bubble().at(0.2 + i * 0.25, 0.9 + i * 0.3, 0.6).size(0.2).pop(`L1:breathe+${i * 0.15}`) : null);
  card('L1', 'NO AIR', {style: 'red', y: 0.13, size: 190, until: 'L1:so-0.05'});
  card('L1:so', 'SO WHY?', {style: 'yellow', y: 0.13, size: 190, until: 'L2-0.05'});
  cam('L1', {set: u, on: [0, 1.0, 0], h: 3.4, from: [0, 2], to: {h: 2.8}, cut: 'flash', dur: 2.0});
  cam('L1:so', {set: u, on: [0.1, 0.9, 0], h: 2.0, from: [10, 4], to: {h: 1.7}, cut: 'zoom', dur: 1.4});

  // --- 2: the egg hole; the head comes down to turn the eggs
  const d2 = set.desert({mood: SUN});
  hole(0, 0, 1.6);
  const eggs = [[-0.35, -0.2, 20], [0.3, -0.25, -30], [0, 0.3, 70], [-0.45, 0.35, -10], [0.45, 0.25, 40]].map(([x, z, r], i) => egg().at(x, 0, z).rot(0, r, 0).size(0.001).grow(`L2:eggs+${i * 0.1}`, 1, 0.3, 'back'));
  eggs.forEach((e, i) => e.turn('L2:turn', [0, 0, i % 2 ? 140 : -140], 0.9, 'inOut').move('L2:turn', [[-0.25, 0.32, 0.05, -0.4, 0.4][i], 0, [-0.1, -0.15, 0.2, 0.3, 0.1][i]], 0.9));
  const B = bird(-2.6, -0.1, -15);
  B.n.turn('L2:several', [0, 0, -132], 0.9, 'inOut');
  B.n.mod((t, q) => { if (t > cue('L2:turn')) q.r[2] += Math.sin((t - cue('L2:turn')) * 10) * 4; });
  sfx('L2:turn', 'creak', {level: 0.5});
  card('L2:shallow', 'EGG HOLE', {style: 'yellow', y: 0.13, size: 180, until: 'L2:several-0.05'});
  card('L2:several', 'SEVERAL TIMES A DAY', {style: 'white', y: 0.13, size: 110, until: 'L2:turn-0.05'});
  card('L2:turn', 'REAL: TURNING EGGS', {style: 'green', y: 0.13, size: 120, hl: 'EGGS', until: 'L3-0.05'});
  cam('L2', {set: d2, on: [0, 0.2, 0], h: 2.6, from: [0, 62], to: {h: 2.2, from: [15, 55]}, cut: 'whip', dur: 2.0});
  cam('L2:several', {set: d2, on: [-0.9, 1.5, 0], h: 4.6, from: [-6, 12], off: [0, -0.05], to: {h: 4.0}, cut: 'smooth', dur: 1.6});
  cam('L2:turn', {set: d2, on: [-0.3, 0.5, 0], h: 2.6, from: [12, 28], to: {h: 2.3, from: [-4, 26]}, cut: 'zoom', dur: 2.0});

  // --- 3: from far away the small head vanishes
  const d3 = set.desert({mood: SUN});
  hole(1.2, 0);
  const C = bird(0, 0, -15);
  C.n.turn('L3:vanishes', [0, 0, -165], 0.6, 'inOut');
  const C2 = bird(-6, -5, -165), C3 = bird(5, -8, -165);
  card('L3', 'FROM FAR AWAY', {style: 'white', y: 0.13, size: 140, until: 'L3:it-0.05'});
  card('L3:it', 'ILLUSION', {style: 'yellow', y: 0.13, size: 190, until: 'L4-0.05'});
  cam('L3', {set: d3, on: [0, 1.6, -2], h: 6, from: [10, 10], to: {h: 16, from: [4, 8]}, cut: 'whip', dur: 2.4, ease: 'inOut'});
  cam('L3:it', {set: d3, on: [1.2, 0.6, 0], h: 2.4, from: [-20, 6], off: [0, -0.04], to: {h: 2.0}, cut: 'zoom', dur: 1.4});

  // --- 4: busted (loop to frame 0) + still true: the sprint
  const d4 = set.desert({mood: SUN});
  hole(1.2, 0);
  const D = bird(0, 0, -165);
  wob(D.n, 2.5, 9);
  D.n.turn('L4:busted+0.2', [0, 0, -15], 0.35, 'back');
  fx.burst('L4:busted+0.2', [1.25, 0.3, 0], {n: 30, color: '#e2b06f', shape: 'ball', size: 0.06, speed: 4}); sfx('L4:busted+0.2', 'impact');
  stamp('L4:busted', 'BUSTED', {y: 0.15, size: 170, until: 'L4:still-0.05'});
  cam('L4', {set: d4, on: [0.4, 1.4, 0], h: 4.4, from: [-12, 6], off: [0, -0.06], to: {h: 3.8, from: [6, 4]}, cut: 'zoom', dur: 1.6});
  const d5 = set.desert({mood: SUN});
  const E = bird(-3, 0, -40);
  const run = (o) => o.move('L4:still', [9, o === E.b ? 0 : 1.72, 0].map((v, i) => i === 0 ? v + (o === E.b ? 0 : 0.72) : v), 3.2, 'lin').mod((t, q) => { if (t > cue('L4:still')) q.p[1] += Math.abs(Math.sin(t * 14)) * 0.18; });
  run(E.b); run(E.n);
  fx.dust('L4:still', [-3, 0, 0], {size: 0.8}); fx.dust('L4:in#1', [0, 0, 0], {size: 0.8}); fx.dust('L4:seventy', [3, 0, 0], {size: 0.8}); fx.speed('L4:in#1', 2.5);
  stamp('L4:still', 'STILL TRUE', {y: 0.15, size: 150, color: '#1f8a4c', until: 'L4:seventy-0.05'});
  counter('L4:seventy', {from: 0, to: 70, dur: 0.8, y: 0.14, size: 180, style: 'green', fmt: (n) => Math.round(n) + ' KM/H'});
  cam('L4:still', {set: d5, on: E.b, h: 5.6, from: [0, 4], off: [0, -0.12], to: {h: 5.0}, cut: 'whip', dur: 2.4});
  cam('L4:seventy', {set: d5, on: E.b, h: 6.4, from: [60, 6], off: [0, -0.1], to: {h: 5.6}, cut: 'zoom', dur: 1.8});
};
