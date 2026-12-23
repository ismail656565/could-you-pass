// HUMAN LIMIT 031 – goosebumps: tiny muscles puff up a fur that is no longer there.
export default ({set, body, person, animal, cam, fx, card, label, sfx, shake, obj, mesh, g, mat, flat, THREE, rng, MOOD, cue, clamp, lerp}) => {
  // value over time with a springy end: track(start, [cue, value, dur], …)
  const track = (v0, ...steps) => { const S = steps.map(([c, v, d = 0.45]) => [cue(c), v, d]); return (t) => S.reduce((a, [c, v, d]) => { const u = clamp((t - c) / d); return u <= 0 ? a : lerp(a, v, u >= 1 ? 1 : 1 + 2.9 * (u - 1) ** 3 + 1.9 * (u - 1) ** 2); }, v0); };

  // --- fur = hundreds of soft cones in one mesh. up(t): 0 lies flat, 1 stands up. on(t): 0 no fur, 1 full length
  const V = (...a) => new THREE.Vector3(...a), UP = V(0, 1, 0), SIDE = V(1, 0, 0);
  const shell = (n, [cx, cy, cz], [a, b, d], flow, keep = () => true) => [...Array(n)].map((_, i) => { const y = 1 - 2 * (i + 0.5) / n, r = Math.sqrt(1 - y * y), f = i * 2.39996; return [Math.cos(f) * r, y, Math.sin(f) * r]; }).filter(keep).map(([x, y, z]) => ({p: V(cx + x * a, cy + y * b, cz + z * d), n: V(x / a, y / b, z / d).normalize(), l: V(...flow)}));
  const fur = (roots, color, up, {len = 0.14, r = 0.03, seed = 3, on = () => 1, rim = 0.35} = {}) => {
    const K = 6, R = rng(seed), n = roots.length, G = new THREE.BufferGeometry(), P = new Float32Array(n * (K + 1) * 3), N = new Float32Array(P.length), ix = [];
    for (const q of roots) { q.k = 0.7 + R() * 0.6; q.w = R() * 6.28; q.l.addScaledVector(q.n, -q.l.dot(q.n)); if (q.l.length() < 0.05) q.l.copy(SIDE).addScaledVector(q.n, -q.n.x); q.l.normalize(); }
    for (let i = 0; i < n; i++) for (let j = 0; j < K; j++) ix.push(i * (K + 1) + j, i * (K + 1) + (j + 1) % K, i * (K + 1) + K);
    G.setIndex(ix); G.setAttribute('position', new THREE.BufferAttribute(P, 3)); G.setAttribute('normal', new THREE.BufferAttribute(N, 3));
    const d = V(), a = V(), b = V(), e = V(), set3 = (A, i, v) => { A[i * 3] = v.x; A[i * 3 + 1] = v.y; A[i * 3 + 2] = v.z; };
    const put = (t) => { const s = up(t), L = len * on(t); roots.forEach((q, i) => {
      d.copy(q.l).multiplyScalar(1 - s).addScaledVector(q.n, 0.16 + 0.84 * s).normalize(); a.crossVectors(d, Math.abs(d.y) < 0.9 ? UP : SIDE).normalize(); b.crossVectors(d, a); d.addScaledVector(a, Math.sin(t * 5 + q.w) * 0.06);
      const B = i * (K + 1), rr = r * Math.min(1, on(t) * 1.5); for (let j = 0; j < K; j++) { const w = j / K * 6.2832; e.copy(a).multiplyScalar(Math.cos(w)).addScaledVector(b, Math.sin(w)); set3(N, B + j, e); set3(P, B + j, e.multiplyScalar(rr).add(q.p)); }
      set3(N, B + K, d); set3(P, B + K, e.copy(d).multiplyScalar(L * q.k * (0.8 + 0.45 * s)).add(q.p)); }); G.attributes.position.needsUpdate = G.attributes.normal.needsUpdate = true; };
    put(0); const m = mesh(G, mat(color, {rim}), {ink: false}); m.frustumCulled = false; return obj(m).mod((t) => put(t));
  };
  const FUR = '#8a4a24', FUR2 = '#b56a35';
  /** a full fur suit on a toy person: solid lining + two colours of fur per body part */
  const suit = (p, up, on, parts = 'body arms legs') => { const add = (bone, n, c, rad, len, seed) => {
      obj(mesh(g.ball(24), mat(FUR), {ink: false, at: c, size: rad.map((x) => x * 1.04)})).mod((t, o) => { const k = Math.max(0.001, on(t)); o.s = [k, k, k]; }).on(p, {bone});
      fur(shell(n, c, rad, [0, -1, 0]), FUR, up, {len, r: 0.036, seed, on}).on(p, {bone}); fur(shell(Math.round(n * 0.7), c, rad.map((x) => x * 1.02), [0.2, -1, 0]), FUR2, up, {len: len * 1.05, r: 0.03, seed: seed + 5, on}).on(p, {bone}); };
    if (parts.includes('body')) { add('spine', 210, [0, 0.25, 0], [0.225, 0.28, 0.2], 0.16, 3); add('hips', 80, [0, -0.02, 0], [0.205, 0.11, 0.18], 0.13, 4); }
    for (const s of ['R', 'L']) { if (parts.includes('arms')) { add('sh' + s, 46, [0, -0.09, 0], [0.072, 0.15, 0.072], 0.11, 5); add('el' + s, 40, [0, -0.08, 0], [0.06, 0.12, 0.06], 0.1, 6); } if (parts.includes('legs')) { add('leg' + s, 50, [0, -0.13, 0], [0.092, 0.17, 0.092], 0.11, 7); add('knee' + s, 46, [0, -0.1, 0], [0.076, 0.14, 0.076], 0.1, 8); } } };
  /** furry hood round the face */
  const mane = (p, up) => { for (const [col, n, sd] of [[FUR, 260, 21], [FUR2, 150, 22]]) fur(shell(n, [0, 0, 0], [0.385, 0.4, 0.355], [0, -0.6, -1], ([x, y, z]) => z < 0.3 && y < 0.8), col, up, {len: 0.17, r: 0.04, seed: sd}).on(p, {bone: 'head'}); };
  /** fur on a cat: body, back of the head, bottle-brush tail */
  const catFur = (c, up) => { for (const [col, k, sd] of [['#f2953c', 1, 3], ['#d8741f', 0.6, 9]]) {
    fur(shell(Math.round(300 * k), [0, 0.01, 0], [0.158, 0.16, 0.355], [0, -0.25, -1]), col, up, {len: 0.12, r: 0.024, seed: sd}).on(c, {bone: 'trunk'});
    fur(shell(Math.round(210 * k), [0, 0, 0], [0.243, 0.228, 0.223], [0, -0.2, -1], ([x, y, z]) => z < 0.22 && y < 0.86), col, up, {len: 0.1, r: 0.024, seed: sd + 1}).on(c, {bone: 'head'});
    c.tail.forEach((s, i) => fur(shell(Math.round(34 * k), [0, 0, -0.05], [0.036, 0.036, 0.07], [0, 0, -1]), col, up, {len: 0.12, r: 0.018, seed: sd + i}).on(s)); } };

  // ===== HOOK: one giant hair shoots up out of your skin =====
  const ICE = {sky: ['#0d1a78', '#2a5be6', '#9adcff'], key: ['#ffc04d', 2.9, 62, 20], hemi: ['#ff86a8', '#6a35d8', 1.3], fog: ['#6fb6ff', 7, 22]};
  const macro = set.void({mood: ICE, dust: false});
  const sk = body.skin({skin: '#ffab7d', hair: '#3a1226', w: 4.4, n: 24, seed: 1445316, raised: 0.5}).raise(0, 1.8, 0.7).raise('L7', 0, 0.1).raise('L8:reflex', 1.8, 0.6).raise('L8.end+0.25', 0, 0.4).raise('END-0.18', 0.5, 0.18);
  if (sk.hairs) sk.hairs[0].userData.k = 1.32;          // hair no. 1 stands in the middle: the hero
  fx.air('snow', {n: 120, area: [6, 4, 5], centre: [0, 0.1, -0.6], wind: [3, 0], size: 0.6});
  sfx(0.02, 'creak', {dur: 0.5, level: 0.8}); sfx(0.35, 'boing', {level: 0.7});
  card(0, "WHERE'S THE FUR?", {until: 'L2-0.15', y: 0.13, size: 128});
  cam(0, {on: [0.24, 0.86, 0.2], h: 2.9, from: [-20, 8], fov: 52, to: {h: 3.2, on: [0.04, 0.92, 0.2], from: [12, 14]}, dur: 1.5}); shake(0.3, 0.35, 0.3);

  // ===== you, in the cold: you puff up … and the fur is gone =====
  const HERO = {skin: 'light', hair: 'messy', hairColor: '#7a3f1d', shirt: '#17b3a6', sleeves: 'short', pants: '#3b4a86', shorts: true, shoes: '#ffffff'};
  const snow = set.snow({mood: 'winter'});
  fx.air('snow', {n: 200, wind: [1.2, 0]});
  const you = person(HERO).at(0, 0, 0).expr('scared').do(0, 'tremble', {until: 'L0:puff'}).expr('L0:puff', 'smug').do('L0:puff', 'hips', {expr: false, until: 'L1:gone'}).grow('L0:puff', [1.16, 1.06, 1.16], 0.5, 'elastic').grow('L1:gone', 1, 0.2).expr('L1:gone', 'shock').do('L1:gone+0.12', 'shock').look('L1:gone+0.1', [0, 0.5, 0.6]);
  const worn = track(0, ['L0:puff-0.08', 1, 0.35], ['L1:gone', 0, 0.12], ['L8-0.2', 1, 0.05], ['L8:gone', 0, 0.05]);
  suit(you, track(0.35, ['L0:puff', 1.1, 0.4]), worn);
  sfx('L0:puff-0.05', 'boing'); sfx('L1:gone', 'pop', {level: 1.2});
  const RT = rng(5);                                       // tufts of fur fly off and land in the snow
  [...Array(34)].forEach((_, i) => { const a = i * 2.4, v = 0.55 + RT() * 0.75, y = 0.3 + RT() * 0.85; fur(shell(12, [0, 0, 0], [0.03, 0.03, 0.03], [0.3, 1, 0]), i % 2 ? FUR : FUR2, () => 0.3, {len: 0.19, r: 0.022, seed: i + 30}).at(Math.sin(a) * 0.22, y, Math.cos(a) * 0.2).show('L1:gone').hide('L2').arc('L1:gone', [Math.sin(a) * v, 0.05, Math.cos(a) * v], {h: 0.45 + RT() * 0.6, dur: 0.8 + RT() * 0.5, spin: [300 * RT(), 400 * RT(), 500 * (RT() - 0.5)], sound: false}); });
  cam('L0:trying', {set: snow, on: you, at: 'body', h: 3.7, from: [-16, 5], off: [0, -0.09], to: {h: 3.4, from: [6, 4]}, dur: 1.2, cut: 'zoom'});
  cam('L1:fur', {set: snow, on: you, at: 'chest', h: 3.3, from: [16, 4], off: [0, -0.08], to: {h: 3.1, from: [4, 3]}, dur: 1.0, cut: 'zoom'});
  // L8, same place: the wind takes the coat
  const coat = obj(mesh(g.ball(28), mat(FUR), {ink: false, size: [0.22, 0.29, 0.19]})).at(0, 0.84, 0.02).show('L8:gone').move('L8:gone', [0.72, 0.78, 0.5], 0.2, 'out').move('L8:gone+0.2', [1.9, 2.3, 0.2], 0.5, 'in').turn('L8:gone', [20, 60, -200], 0.7, 'lin');
  for (const [c, r, n] of [[[0, 0, 0], [0.225, 0.3, 0.2], 230], [[-0.33, 0.02, 0.02], [0.085, 0.27, 0.09], 90], [[0.33, 0.02, 0.02], [0.085, 0.27, 0.09], 90]]) { fur(shell(n, c, r, [0, -1, 0]), FUR, () => 0.8, {len: 0.17, r: 0.036}).on(coat); fur(shell(Math.round(n * 0.7), c, r, [0.2, -1, 0]), FUR2, () => 0.7, {len: 0.18, r: 0.03, seed: 8}).on(coat); }
  you.look('L8-0.2', 'camera').expr('L8-0.2', 'happy').do('L8-0.2', 'cross', {expr: false, until: 'L8:gone'}).expr('L8:gone', 'shock').do('L8:gone', 'reach', {expr: false}).look('L8:gone', coat);
  sfx('L8:gone', 'wind', {dur: 1.0});
  cam('L8', {set: snow, on: you, at: 'chest', h: 2.5, from: [-14, 5], off: [0, -0.03], to: {h: 3.0, from: [2, 4]}, dur: 1.1, cut: 'zoom'});

  // ===== the muscle: skin cut open, every hair gets pulled upright =====
  const cut = set.void({});
  const W = 7.4, sheath = mat('#ffb9a0'), hairM = mat('#4a2050', {rim: 0.6}), bulbM = mat('#b0304a'), topM = mat('#ffcfa8'), meat = mat('#ff2f50', {glow: 0.45});
  obj([mesh(g.box(W, 0.17, 1.1, 0.05), topM, {at: [0, -0.085, 0]}), mesh(g.box(W, 1.12, 1.06, 0.04), mat('#ee7f70'), {at: [0, -0.72, 0]}), mesh(g.box(W, 0.34, 1.1, 0.08), mat('#ffd873'), {at: [0, -1.42, 0]}),
    ...[...Array(21)].map((_, i) => mesh(g.ball(16), mat('#ffe39a'), {ink: false, size: [0.17, 0.13, 0.08], at: [-3.5 + i * 0.35, -1.42 + (i % 2) * 0.05, 0.54]}))]);
  const spindle = g.lathe([[0.001, 0], [0.05, 0.05], [0.085, 0.3], [0.092, 0.5], [0.085, 0.7], [0.05, 0.95], [0.001, 1]]);
  [-2.4, -1.2, 0, 1.2, 2.4].forEach((x, i) => { const pull = track(0, ['L2:flex', 0.22, 0.3], [`L2:pull+${(Math.abs(i - 2) * 0.16).toFixed(2)}`, 1, 0.42]);
    const follicle = new THREE.Group(); follicle.add(mesh(g.cap(0.1, 0.72, 20), sheath, {at: [0, -0.46, 0]}), mesh(g.ball(24), bulbM, {size: [0.16, 0.14, 0.13], at: [0, -0.92, 0.02]}), mesh(g.cyl(0.045, 0.052, 0.9, 16), hairM, {ink: false, at: [0, -0.42, 0.075]}), mesh(g.tube([[0, 0.0, 0.05], [0.0, 0.4, 0.04], [0.03, 0.8, 0.02], [0.1, 1.2, 0]], 0.05), hairM));
    const muscle = mesh(spindle, meat), bump = mesh(g.ball(28), topM, {ink: false});
    obj([follicle, muscle, bump]).mod((t) => { const p = pull(t), z = (-46 + 41 * p + Math.sin(t * 3 + i) * 1.6) * Math.PI / 180, ax = x + Math.sin(z) * 0.74 + 0.05, ay = -Math.cos(z) * 0.74, bx = x + 0.78, by = -0.17, dx = bx - ax, dy = by - ay;
      follicle.rotation.z = z; follicle.position.set(x, 0.13 * p, 0.56); muscle.position.set(ax, ay, 0.6); muscle.rotation.z = Math.atan2(dy, dx) - Math.PI / 2; muscle.scale.set(1 + 0.75 * p, Math.hypot(dx, dy), 0.8); bump.position.set(x, -0.03, 0.3); bump.scale.set(0.36, 0.02 + 0.2 * p, 0.3); }); });
  sfx('L2:pull', 'creak', {dur: 0.5}); sfx('L2:pull+0.25', 'boing', {level: 0.8});
  label('L2:muscles', 'TINY MUSCLE', [0.3, -0.36, 0.7], {dx: -40, dy: -640, size: 70, style: 'yellow', until: 'L2:pull+0.35'});
  cam('L2', {set: cut, on: [0.1, -0.2, 0.5], h: 3.5, from: [-18, 11], to: {h: 2.9, from: [-4, 7], on: [0.12, -0.2, 0.5]}, dur: 1.3, cut: 'zoom'});
  cam('L2:pull', {set: cut, on: [0.05, 0.0, 0.5], h: 3.0, from: [8, 6], to: {h: 4.9, from: [-10, 12], on: [0, 0.05, 0.5]}, dur: 1.5});

  // ===== a furry animal: the hairs trap warm air =====
  const night = set.snow({mood: {...MOOD.night, key: ['#ffe2bd', 2.8, 26, 40], hemi: ['#b4c8ff', '#6a74c0', 1.55]}});
  fx.air('snow', {n: 220, wind: [1.6, 0]});
  const cat = animal('cat').at(0, 0, 0).face(24).expr('scared').do('L3-0.1', 'tremble', {until: 'L3:animal+0.1'}).expr('L3:animal+0.15', 'happy').squash('L3:animal+0.1', 0.25).look('L3', 'camera');
  catFur(cat, track(0, ['L3:animal', 1.05, 0.45]));
  sfx('L3:animal', 'boing', {level: 0.6});
  cam('L3', {set: night, on: [0.02, 0.46, 0.1], h: 2.0, from: [-12, 7], to: {h: 1.75, from: [8, 5]}, dur: 1.4, cut: 'whip'});
  // macro, side view: warm air glows between the hairs, the cold wind stays above
  const deep = set.void({mood: {sky: ['#0b1a5c', '#2456c8', '#8fd0ff'], key: ['#fff0dc', 2.2, 40, 40], hemi: ['#bcd8ff', '#c98a5a', 1.2], fog: ['#4f8fe0', 7, 22]}, dust: false});
  obj(mesh(g.box(7, 2.4, 3.4, 0.05), mat('#f08a62'), {at: [0, -1.2, -0.4]}));
  const RL = rng(17), lawn = (nx, nz) => [...Array(nx * nz)].map((_, i) => ({p: V(-2.4 + 4.8 * ((i % nx) + RL()) / nx, -0.02, -1.7 + 2.7 * (Math.floor(i / nx) + RL()) / nz), n: V(0, 1, 0), l: V(1, 0, 0.2)}));
  const rise = track(0.35, ['L3:traps-0.05', 0.9, 0.5]);
  fur(lawn(30, 13), '#b8561a', rise, {len: 1.0, r: 0.045, seed: 4}); fur(lawn(24, 12), '#8f3f12', rise, {len: 0.95, r: 0.045, seed: 6});
  obj(mesh(g.box(5.4, 0.8, 2.9, 0.04), flat('#ffb01f', {alpha: 0.5}), {at: [0, 0.4, -0.32], shadow: false})).size([1, 0.001, 1]).grow('L3:layer-0.15', 1, 0.45);
  [...Array(40)].forEach((_, i) => { const R = rng(40 + i); obj(mesh(g.ball(16), flat(i % 3 ? '#ffc861' : '#fff0b0'), {ink: false, shadow: false})).at((R() - 0.5) * 2.6, 0.12 + R() * 0.58, 0.55 + R() * 0.75).size(0.001).grow(`L3:traps+${(0.1 + R() * 0.5).toFixed(2)}`, 0.028 + R() * 0.03, 0.35).mod((t, o) => { o.p[0] += Math.sin(t * 1.7 + i) * 0.08; o.p[1] += Math.sin(t * 2.3 + i * 2) * 0.05; }); });
  fx.air('snow', {n: 200, area: [7, 1.5, 4], centre: [0, 1.15, -0.4], wind: [6, 0], size: 0.8}); sfx('L3:traps', 'wind', {dur: 1.6});
  label('L3:warm', 'WARM AIR', [0.1, 0.42, 1.0], {dx: 40, dy: -790, size: 80, style: 'yellow', until: 'L4-0.05'});
  cam('L3:traps', {set: deep, on: [0, 0.62, 0.4], h: 3.0, from: [-22, 13], to: {h: 2.6, from: [6, 7]}, dur: 1.9, cut: 'zoom'});

  // ===== threatened: over the dog's shoulder the cat gets twice as big =====
  const yard = set.field({trees: 12});
  const dog = animal('dog', {c: '#6f7fa8', c2: '#e8edf7'}).size(1.05).at(-0.88, 0, 1.0).face(136).expr('angry').do('L4', 'bark').do('L4:threatened', 'bark').expr('L4:suddenly+0.1', 'shock').do('L4:suddenly+0.1', 'shock', {expr: false}).move('L4:suddenly+0.1', [-0.98, 0, 1.15], 0.35, 'out').expr('L4:and', 'scared').do('L4:and', 'tremble', {until: 'L5', expr: false}).move('L5', [-0.5, 0, 0.85], 0).face('L5', 66).expr('L5', 'blank').do('L5', 'sit').look('L5', 'camera').hide('L6');
  const kit = animal('cat').at(0.12, 0, 0).face(-10).expr('scared').do('L4', 'tremble', {until: 'L4:suddenly', expr: false}).expr('L4:suddenly', 'shout').do('L4:suddenly+0.1', 'roar', {expr: false, dur: 0.6}).grow('L4:suddenly', 1.95, 0.55, 'back').look('L4', dog).look('L4:and-0.1', 'camera').expr('L4:and', 'angry').hide('L4:dangerous');
  catFur(kit, track(0, ['L4:suddenly', 1.2, 0.35]));
  sfx('L4:suddenly', 'impact', {level: 0.8});
  cam('L4', {set: yard, on: [0.0, 0.5, 0], h: 2.2, from: [-18, 9], to: {h: 2.05, from: [-15, 7]}, dur: 1.0, cut: 'zoom'});
  cam('L4:it#2', {set: yard, on: [0.05, 0.92, 0], h: 3.2, from: [-16, 6], to: {h: 3.35, from: [-20, 5]}, dur: 1.0, cut: 'smooth', glide: 0.38}); shake('L4:suddenly+0.2', 0.6, 0.5);
  cam('L4:and', {set: yard, on: kit, at: 'head', h: 2.6, from: [-12, 7], off: [0, -0.02], to: {h: 2.1, from: [-6, 9]}, dur: 0.7});
  cam('L4:dangerous', {set: yard, on: dog, at: 'head', h: 1.6, from: [128, 4], to: {h: 1.4, from: [136, 4]}, dur: 0.8});

  // ===== you do the same: just bumps =====
  const me = person(HERO).at(0.3, 0, 0).face(-6).show('L5').expr('L5', 'shout').grow('L5', 1.08, 0.3).expr('L6', 'sad').look('L6', [0.22, 0.86, 0.5]);
  me.poseMod((t, p) => { const w = clamp((t - cue('L6') + 0.05) / 0.12), u = clamp((t - cue('L5') + 0.05) / 0.2) * (1 - w); for (const s of ['R', 'L']) { p['az' + s] = lerp(p['az' + s], 138, u); p['e' + s] = lerp(p['e' + s], 34, u); } p.lean = lerp(p.lean, 8, u); p.axR = lerp(p.axR, 56, w); p.azR = lerp(p.azR, 12, w); p.ayR = lerp(p.ayR, -62, w); p.eR = lerp(p.eR, 88, w); p.sR = lerp(p.sR, 0.4, w); });
  const arm = [0.06, 0.13, 0.06], spots = shell(74, [0, -0.09, 0], arm, [0, -1, 0]), popUp = track(0, ['L6+0.2', 1, 0.35]);
  obj(spots.map((q) => mesh(g.ball(12), mat('#f9bd98'), {ink: false, shadow: false, at: q.p.toArray(), size: 0.0125}))).on(me, {bone: 'elR'}).pop('L6+0.2');
  fur(shell(74, [0, -0.09, 0], arm, [0, -1, 0]), '#7a3f1d', popUp, {len: 0.055, r: 0.0035, on: popUp}).on(me, {bone: 'elR'});
  sfx('L6', 'fail', {level: 0.8});
  cam('L5', {set: yard, on: [0.0, 0.85, 0.2], h: 3.0, from: [16, 7], to: {h: 2.8, from: [12, 6]}, dur: 0.8, cut: 'zoom'});
  cam('L6', {set: yard, on: [0.27, 1.02, 0.2], h: 1.7, from: [-10, 8], to: {h: 1.35, from: [-4, 10], on: [0.27, 0.98, 0.2]}, dur: 0.9, cut: 'zoom'});

  // ===== our ancestors: less and less fur from back to front =====
  const past = set.snow({mood: {...MOOD.day, key: ['#fff3d6', 2.7, -42, 40]}, trees: 10});
  const OLD = {...HERO, shirt: FUR, pants: FUR, shoes: FUR, sleeves: 'long', shorts: false};
  const row = [person(OLD), person({...OLD, shirt: '#f8c8a2', pants: '#7a5a3c'}), person(HERO)];
  row.forEach((p, i) => { const x = -0.62 + i * 0.62, z = -1.7 + i * 0.85; p.at(x - 0.4, 0, z - 0.3).face(34).walk('L7-0.3', [x + 0.15, z + 0.1], {dur: 3.4}).expr(['smug', 'happy', 'worried'][i]).look('L7-0.3', 'camera'); if (i) p.pop(i === 1 ? 'L7:leftover+0.15' : 'L7:from+0.3'); });
  const breeze = (t) => 0.8 + Math.sin(t * 2.4) * 0.12;
  suit(row[0], breeze, () => 1); mane(row[0], breeze); suit(row[1], () => 0.4, () => 0.62, 'arms legs');
  cam('L7', {set: past, on: row[0], at: 'chest', h: 2.9, from: [-2, 6], off: [0, -0.01], to: {h: 2.5, from: [14, 5]}, dur: 1.0, cut: 'zoom'});
  cam('L7:leftover', {set: past, on: row[1], at: 'chest', h: 4.3, from: [-3, 11], off: [-0.07, 0.0], to: {h: 4.0, from: [0, 9]}, dur: 1.6, cut: 'smooth', glide: 0.55});

  // ===== back to the giant hair: the reflex is still there =====
  sfx('L8:reflex', 'creak', {dur: 0.5}); sfx('L8:reflex+0.25', 'boing', {level: 0.7});
  cam('L8:the#2', {set: macro, on: [0.04, 0.8, 0.2], h: 3.2, from: [14, 14], fov: 52, to: {h: 2.9, on: [0.24, 0.86, 0.2], from: [-20, 8]}, dur: 2.3, ease: 'inOut', cut: 'zoom'});
};
