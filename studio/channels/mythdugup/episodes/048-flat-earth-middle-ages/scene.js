// Myth Dug Up 048 (MYTH BUSTED) – the flat-Earth Middle Ages. Generic figures, no portraits.
const MONK = {hair: 'ring', hairColor: '#7a4a24', beard: true, outfit: 'robe', shirt: '#8a5a34', belt: '#e8d3a0', skin: 'light'};
const COL = {hat: 'beret', hatColor: '#3d2a4f', hair: 'long', hairColor: '#8a5a34', outfit: 'coat', tie: false, shirt: '#7a2438', pants: '#3b2a3a', skin: 'fair', belt: true};

export default ({set, person, prop, cam, fx, card, stamp, counter, sfx, shake, obj, mesh, g, mat, flat, glass, THREE, label, rng}) => {
  // a flat Earth: disc with land, water falls over the edge
  const flatEarth = (R = 3.2) => {
    const P = [mesh(g.cyl(R, R * 0.93, 0.5, 64), mat('#2f8fe0'), {at: [0, -0.25, 0]}), mesh(g.cyl(R * 0.93, R * 0.35, 1.7, 48), mat('#8a6238', {flat: 1}), {at: [0, -1.33, 0]})], r = rng(4);
    for (const [x, z, a, b] of [[-0.9, -0.7, 1.15, 0.75], [0.1, -1.35, 0.8, 0.5], [1.05, -0.35, 0.75, 1.0], [-0.55, 0.75, 0.6, 0.45], [1.0, 1.15, 0.45, 0.35]]) P.push(mesh(g.ball(28), mat('#63bf57'), {size: [a * R / 3.2, 0.13, b * R / 3.2], at: [x * R / 3.2, 0.02, z * R / 3.2]}));
    const o = obj(P, {h: 0.5}), n = 90, q = new THREE.InstancedMesh(g.ball(8), flat('#c8ecff'), n), d = new THREE.Object3D(), w = [...Array(n)].map(() => [r() * 6.283, r(), 0.6 + r() * 0.7]); q.frustumCulled = false; o.g.add(q);
    o.mod((t) => { w.forEach(([a, p, s], i) => { const u = (t * 0.9 * s + p) % 1; d.position.set(Math.sin(a) * (R + 0.05 + u * 0.25), 0.02 - u * u * 3.2, Math.cos(a) * (R + 0.05 + u * 0.25)); d.scale.set(0.12, 0.2 + u * 0.35, 0.12); d.updateMatrix(); q.setMatrixAt(i, d.matrix); }); q.instanceMatrix.needsUpdate = true; });
    return o;
  };

  // --- the myth: a ship sails over the edge of the world
  const w1 = set.space({mood: {sky: ['#1b2b6b', '#4a4fa8', '#f59a6f'], key: ['#ffe3b8', 2.9, 40, 38], hemi: ['#cfd8ff', '#6a5a9a', 1.25], fog: ['#4a4fa8', 60, 200], stars: 1}});
  const disc = flatEarth().at(0, 0, 0).spin(5).bob(0.05, 0.25);
  const ship = prop.cog({}).size(0.62).at(0.55, -0.12, 1.6).rot(0, 8, 0).move(0, [0.95, -0.2, 3.25], 1.25, 'in').turn(0.55, [62, 8, 6], 0.95, 'in').move(1.45, [1.1, -6, 4.3], 1.3, 'in');
  ship.mod((t, o) => { if (t < 1.1) { o.p[1] += Math.sin(t * 7) * 0.03; o.r[2] += Math.sin(t * 5) * 4; } });
  const sailor = person({hair: 'messy', hairColor: '#5a3825', shirt: '#fff3dc', stripes: '#3f6fd8', pants: '#34477d'}).size(0.62).do(0, 'panic').on(ship, {at: [0, 1.0, 0.45], size: 0.8});
  // the next ship is already on its way to the edge
  const ship2 = prop.cog({}).size(0.5).at(-1.35, -0.12, 0.9).rot(0, 12, 0).move(0.2, [-0.55, -0.14, 3.0], 2.2, 'inOut').turn(2.05, [58, 12, -6], 0.9, 'in').move(2.4, [-0.4, -5.5, 4.2], 1.2, 'in');
  ship2.mod((t, o) => { if (t < 2.1) { o.p[1] += Math.sin(t * 6 + 1) * 0.03; o.r[2] += Math.sin(t * 5 + 2) * 4; } }); fx.splash(2.3, [-0.5, 0, 3.0], {size: 0.6}); sfx(2.3, 'fail', {level: 0.5});
  sfx(0.1, 'wind', {dur: 2.2, level: 1.2}); sfx(1.2, 'fail', {level: 0.7}); fx.splash(1.25, [0.95, 0, 3.2], {size: 0.7});
  card(0, 'MYTH', {style: 'red', y: 0.13, size: 200, until: 'L1:wrong'});
  cam(0, {on: [0.55, 0.35, 1.6], h: 4.4, from: [24, 20], to: {on: [0.5, -0.1, 1.6], h: 5.6, from: [14, 16]}, dur: 1.4, ease: 'inOut'});
  cam(1.42, {on: ship, h: 5.2, from: [-28, -16], off: [0, 0.02], to: {h: 4.2, from: [-16, 4]}, dur: 0.75, follow: true, cut: 'zoom'});
  cam(2.15, {on: [-0.5, 0.1, 2.0], h: 5.2, from: [-20, 14], to: {on: [-0.3, -0.7, 2.2], h: 6.6, from: [-6, 12]}, dur: 1.2, ease: 'inOut'});

  // --- wrong: a lesson around 1230
  const hall = set.dungeon({mood: 'indoor', stone: '#d9c29a', pillars: false});
  const monk = person(MONK).at(-0.6, 0.0, -1.5).face(22).expr('happy').do('L1', 'pointL', {expr: false}).talk('L1');
  prop.table({w: 1.0, d: 0.7, h: 0.62}).at(0.42, 0, -1.4);
  const globe = prop.earth({r: 0.52, lon: 15, lat: 35, spin: 40}).at(0.42, 0.66, -1.4).pop('L1:wrong+0.12'); fx.burst('L1:wrong+0.15', [0.42, 1.2, -1.2], {n: 30, color: ['#ffd23f', '#ffffff', '#7fd0ff'], shape: 'star', size: 0.06, speed: 4});
  [[-1.05, 0.5, 'curly', '#3f8a5a', 'brown'], [0.0, 0.95, 'short', '#5b6fd8', 'light'], [1.08, 0.45, 'long', '#c8553d', 'tan']].forEach(([x, z, h, c, sk], i) => person({build: 'kid', hair: h, headShape: 'round', hairColor: ['#2b1a14', '#a86a2c', '#4b2d1b'][i], shirt: c, outfit: 'robe', skin: sk}).at(x, 0, z).face('away').do(`L1:round+${i * 0.12}`, i === 1 ? 'cheer' : 'jump').look('L1', globe));
  stamp('L1:wrong', 'WRONG', {y: 0.15, size: 170, until: 'L1:round-0.1'}); stamp('L1:round', 'ROUND', {y: 0.15, size: 170, color: '#1f8a4c', until: 'L2-0.05'});
  cam('L1', {set: hall, on: [0.0, 1.0, -1.2], h: 4.3, from: [-10, 26], to: {h: 3.5, from: [7, 22]}, cut: 'zoom', dur: 2.2});

  // --- the proof: ship, tower and the curve of the sea
  const sea = set.empty({mood: 'day', ground: null, sky: ['#2f8fe8', '#8fd2fb', '#e3f6ff']});
  const R = 5.2, up = (deg, h) => [Math.sin(deg * Math.PI / 180) * (R + h), Math.cos(deg * Math.PI / 180) * (R + h) - R, 0];
  const water = obj(mesh(g.ball(72), mat('#2a86d8', {rim: 0.6}), {size: R, at: [0, -R, 0]}));
  const A1 = 21, B1 = 21, sh = prop.cog({}).at(...up(-A1, -0.12)).rot(0, 90, A1).size(0.5), tw = obj([mesh(g.cyl(0.24, 0.3, 1.25, 22), mat('#d9d2c6'), {at: [0, 0.6, 0]}), mesh(g.cone(0.36, 0.5, 22), mat('#e0545f'), {at: [0, 1.48, 0]}), mesh(g.ball(24), mat('#63bf57'), {size: [0.6, 0.14, 0.5], at: [0, 0, 0]}), mesh(g.box(0.1, 0.18, 0.06, 0.02), flat('#3b2a3a'), {ink: false, at: [0, 0.95, 0.24]})], {h: 1.7}).at(...up(B1, -0.05)).rot(0, 0, -B1);
  sh.mod((t, o) => { o.r[2] += Math.sin(t * 2.2) * 1.6; });
  const deck = up(-A1 + 2, 0.62), mast = up(-A1, 1.72), top = up(B1, 1.05), hor = up(-3.4, 0.02);
  prop.beam(deck, hor, {color: '#ff3b4d', r: 0.035}).draw('L2:deck', 0.55); prop.beam(mast, top, {color: '#3fe07a', r: 0.035}).draw('L2:mast', 0.6);
  const cross = obj([mesh(g.box(0.55, 0.11, 0.08, 0.03), mat('#ff3b4d', {glow: 0.6}), {rot: [0, 0, 45]}), mesh(g.box(0.55, 0.11, 0.08, 0.03), mat('#ff3b4d', {glow: 0.6}), {rot: [0, 0, -45]})]).at(hor[0], hor[1] + 0.12, 0.35).pop('L2:hidden');
  sfx('L2:hidden', 'zap'); sfx('L2:see', 'ding', {f: 1175}); fx.glow(up(B1, 1.2), {color: '#a8ffc4', size: 1.7, from: 'L2:see', pulse: 0.2});
  counter('L2:twelve', {from: 1828, to: 1230, dur: 0.6, y: 0.14, size: 190, style: 'yellow', until: 'L2:from#2-0.1', fmt: (n) => String(Math.round(n))});
  card('L2:deck', 'DECK: HIDDEN', {y: 0.14, size: 120, style: 'red', until: 'L2:from#3-0.05'}); card('L2:mast', 'MAST: VISIBLE', {y: 0.14, size: 120, style: 'green', until: 'L3-0.05'});
  cam('L2', {set: sea, on: [0, 0.5, 0], h: 10.2, from: [-24, 14], to: {h: 9.0, from: [0, 5]}, dur: 2.8, cut: 'whip'});
  cam('L2:from#2', {set: sea, on: up(-10, 0.6), h: 6.0, from: [0, 4], to: {h: 5.4}, cut: 'smooth'});
  cam('L2:from#3', {set: sea, on: [0, 0.75, 0], h: 9.2, from: [0, 4], to: {h: 8.6, from: [6, 5]}, cut: 'smooth'});

  // --- for centuries
  const lib = set.livingroom({wall: '#8a5a44', sofa: false, mood: 'indoor'}); for (const x of [-2.6, 2.2]) prop.shelf({seed: x > 0 ? 3 : 8}).at(x * 0.8, 0, -2.2).size(1.25);
  const book = obj([mesh(g.box(1.5, 0.12, 1.9, 0.02), mat('#a5303c'), {at: [0, 0.06, 0]}), ...[-1, 1].map((s) => mesh(g.box(0.72, 0.16, 1.78, 0.05), mat('#fff3dc'), {at: [s * 0.36, 0.17, 0], rot: [0, 0, s * 3]}))], {h: 0.4}).at(0, 0.98, -0.45).rot(38, 0, 0).size(0.95).drop('L3', 3, 0.6);
  prop.table({w: 2.1, d: 1.3, h: 0.6}).at(0, 0, -0.5);
  const g2 = prop.earth({r: 0.36, spin: 70, lat: 20}).at(0, 1.3, -0.1).pop('L3+0.4').bob(0.05, 0.5); fx.glow([0, 1.65, -0.3], {color: '#ffe9a8', size: 2.2, from: 'L3+0.4'}); fx.air('dust', {n: 50, area: [5, 4, 4]});
  counter('L3+0.35', {from: 1230, to: 1600, dur: 1.5, y: 0.14, size: 190, style: 'yellow', until: 'L4-0.05'});
  cam('L3', {set: lib, on: [0, 1.2, -0.3], h: 3.5, from: [-22, 22], to: {h: 2.6, from: [12, 14]}, cut: 'flash'});

  // --- 1828: a writer makes up a scene
  const room = set.bedroom({mood: 'night', bed: false, wall: '#5b4a7a'}); room.lamp({at: [0.75, 1.3, 0.5], color: '#ffc27a', power: 1.5, reach: 6, flicker: 0.12});
  prop.table({w: 1.7, d: 0.8, h: 0.62}).at(0.1, 0, 0.15); prop.lamp({}).at(0.78, 0.62, 0.1).size(0.42);
  const wr = person({hair: 'side', hairColor: '#6b3f22', outfit: 'suit', shirt: '#2f4a6b', tie: '#ffffff', skin: 'fair', build: 'toy'}).at(-0.12, 0, -0.42).expr('smug').do('L4', 'write', {expr: false}).expr('L4:made#2', 'evil');
  prop.quill().size(0.42).held(0, wr, 'R', {at: [0, -0.05, 0.05], rot: [-30, 0, -20]}); prop.paper('', {}).at(-0.05, 0.64, 0.25).rot(-86, 0, 0).size(0.9);
  counter('L4:eighteen', {from: 1600, to: 1828, dur: 0.6, y: 0.14, size: 190, style: 'yellow', until: 'L4:washington-0.05'});
  cam('L4', {set: room, on: wr, at: 'head', h: 2.9, off: [0, -0.02], from: [-26, 8], to: {h: 2.1, from: [-8, 4]}, cut: 'whip', dur: 3.4});
  cam('L4:washington', {set: room, on: [-0.02, 0.86, 0.1], h: 1.5, from: [22, 26], to: {h: 1.25}, dur: 1.1, cut: 'zoom'});
  cam('L4:made#2', {set: room, on: wr, at: 'head', h: 1.75, from: [-10, 3], off: [0, -0.05], to: {h: 1.5, from: [-2, 2]}, dur: 0.9});
  const st = set.stage();
  const co = person(COL).at(-0.62, 0, 0.2).face(58).expr('angry').do('L4:columbus-0.1', 'point').talk('L4:columbus', 'L5'); const fe = [0.35, 0.98].map((x, i) => person({...MONK, hair: i ? 'bald' : 'ring', shirt: ['#4a4a5c', '#6b4a7a'][i], skin: ['fair', 'tan'][i], beard: i ? 'long' : false, hairColor: '#b9b2a8'}).at(x, 0, -0.35 + i * 0.3).face(-50).do('L4:columbus', i ? 'no' : 'cross').expr('L4:flat', 'shout'));
  stamp('L4:scene', 'MADE UP', {y: 0.15, size: 160, until: 'L5-0.05'});
  cam('L4:scene', {set: st, on: [0.1, 0.95, 0], h: 3.7, off: [0, -0.07], from: [-12, 5], to: {h: 3.2, from: [10, 4]}, cut: 'flash'});

  // --- busted / still true
  const end = set.space({mood: {sky: ['#1b2b6b', '#4a4fa8', '#f59a6f'], key: ['#ffe3b8', 2.9, 40, 38], hemi: ['#cfd8ff', '#6a5a9a', 1.25], fog: ['#4a4fa8', 60, 200], stars: 1}});
  const d2 = flatEarth(2.0).at(0, 0.4, 0).rot(16, 0, 0).spin(14).shake('L5', 0.6, 0.12).hide('L5:flat'); fx.explode('L5:flat', [0, 0.4, 0.6], {size: 0.95, smoke: false});
  const real = prop.earth({r: 1.75, lon: -40, lat: 22, spin: 14}).at(0, -1.35, -0.6).pop('L5:flat+0.25');
  const c2 = person(COL).at(0.05, -1.75, 1.75).size(0.95).face(6).show('L5:still').expr('L5:still', 'smile').do('L5:still', 'show', {expr: false}).look('L5:still', 'camera').look('L5:size', real).expr('L5:size', 'shock'); const small = prop.earth({r: 0.17, air: false, spin: 60}).show('L5:still').held('L5:still', c2, 'R', {at: [0, -0.28, 0.02], rot: [0, 0, 0]});
  sfx('L5:still', 'pop'); sfx('L5:size', 'boing');
  stamp('L5:busted', 'BUSTED', {y: 0.15, size: 170, until: 'L5:still-0.05'}); stamp('L5:still', 'STILL TRUE', {y: 0.15, size: 150, color: '#1f8a4c'});
  cam('L5', {set: end, on: [0, 0.35, 0], h: 5.4, from: [-6, 12], to: {h: 4.9, from: [6, 10]}, cut: 'zoom', dur: 1.9});
  cam('L5:still', {set: end, on: [0, -0.2, 1.0], h: 4.4, from: [-10, 4], to: {h: 3.7, from: [6, 3]}, cut: 'zoom'});
};
