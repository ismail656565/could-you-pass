// PlotMelt 047 – one dropped marble: the bucket, the desks, the teacher, then the whole school roll away. Own characters only.
const KID = {build: 'kid', hair: 'curly', hairColor: '#1f1a14', shirt: '#2fb5a3', pants: '#3b3f8f', skin: 'brown', shoes: '#ffcf33'};
const TEACH = {build: 'adult', hair: 'bun', hairColor: '#8a5a2b', outfit: 'dress', shirt: '#e8604f', skin: 'fair', glasses: true};
const JAN = {build: 'big', hair: 'short', hairColor: '#555', outfit: 'overalls', shirt: '#8fb3d9', pants: '#3a5f8a', skin: 'light', hat: 'cap', hatColor: '#3a5f8a', moustache: true};
const BLUE = '#2f7bff';

export default ({set, person, prop, cam, fx, card, sfx, obj, mesh, g, mat, cue}) => {
  const marble = (r = 0.07) => obj([mesh(g.ball(32), mat(BLUE, {rim: 0.6}), {size: [r, r, r]})], {h: r * 2});
  const lockers = (z) => { for (let i = 0; i < 7; i++) obj([mesh(g.box(0.7, 1.9, 0.4), mat(i % 2 ? '#e0a83a' : '#d9962a'), {at: [0, 0.95, 0]}), mesh(g.box(0.3, 0.05, 0.02), mat('#5a3a1a'), {at: [0, 1.5, 0.21]})], {h: 1.9}).at(-3.5 + i * 0.75, 0, z); };

  // --- 0: the kid's calm face, ONE marble already falling from his hand
  const hall = set.classroom({board: 'NO RUNNING'});
  lockers(-2.4);
  const kid = person(KID).at(0, 0, 0.9).face('camera').expr('blank');
  kid.do(0, 'show', {until: 'L1'});
  const m0 = marble(0.09).at(0.35, 1.25, 1.25).move(0, [0.35, 0.05, 1.3], 0.9, 'in').move(0.9, [1.6, 0.05, 1.4], 2.2, 'out');
  m0.spin(400);
  sfx(0.85, 'ding', {level: 0.8});
  card(0, 'just ONE marble', {y: 0.13, size: 120, style: 'white', hl: 'ONE', until: 'L1'});
  cam(0, {on: kid, at: 'chest', h: 2.0, from: [0, 4], off: [0, -0.07], to: {h: 2.3}, dur: 1.2});
  cam(1.2, {set: hall, on: [1.0, 0.1, 1.3], h: 1.3, from: [-25, 12], to: {h: 1.6, on: [1.5, 0.1, 1.4]}, dur: 1.3, cut: 'zoom'});

  // --- 1: the janitor's bucket rolls over it, then away
  const h1 = set.classroom({board: 'NO RUNNING'});
  lockers(-2.4);
  const jan = person(JAN).at(-1.3, 0, 0.3).face(90).expr('neutral');
  const bucket = obj([mesh(g.cyl(0.32, 0.26, 0.5, 24), mat('#ffcf33'), {at: [0, 0.25, 0]}), mesh(g.torus(0.3, 0.02), mat('#888'), {at: [0, 0.55, 0], rot: [90, 0, 0]})], {h: 0.6}).at(-0.6, 0, 0.8);
  marble().at(0.1, 0.07, 0.8);
  bucket.move('L1:rolled', [0.1, 0, 0.8], 0.6, 'lin').turn('L1:rolled', [0, 0, -90], 0.5).move('L1:away', [4.5, 0.32, 0.8], 1.4, 'in').spin(0);
  bucket.mod((t, o) => { if (t > cue('L1:away')) o.r[0] += (t - cue('L1:away')) * 600; });
  jan.expr('L1:away', 'shock').do('L1:away', 'reach', {until: 'L2'});
  sfx('L1:away', 'swish');
  cam('L1', {set: h1, on: [-0.7, 0.9, 0.8], h: 3.6, from: [10, 8], off: [0, -0.03], to: {h: 3.8, on: [0.8, 0.9, 0.8]}, dur: 2.2, cut: 'whip'});

  // --- 2: desks roll, the teacher rolls past on her chair, still teaching
  const room = set.classroom({board: '7 × 8 = ?'});
  for (let i = 0; i < 4; i++) {
    const d = prop.desk({}).at(-2.4 + i * 1.4, 0, -0.6 + (i % 2) * 0.8);
    d.move('L2', [3.5 + i * 1.4, 0, -0.6 + (i % 2) * 0.8], 2.4, 'in').turn('L2', [0, 25 * (i % 2 ? 1 : -1), 0], 2.4);
  }
  const chair = prop.chair({}).at(-3.4, 0, 1.4).rot(90);
  const teacher = person(TEACH).at(-3.4, 0, 1.4).face(90).do('L2:teacher', 'sit', {until: 'L3'}).expr('L2:teacher', 'neutral');
  teacher.do('L2:still', 'point', {until: 'L3'});
  chair.move('L2:teacher', [3.0, 0, 1.4], 2.6, 'lin').turn('L2:teacher', [0, 360, 0], 2.6);
  teacher.move('L2:teacher', [3.0, 0, 1.4], 2.6, 'lin');
  sfx('L2', 'swish'); sfx('L2:teacher', 'creak');
  cam('L2', {set: room, on: [0, 0.8, 0], h: 5.0, from: [0, 8], to: {h: 4.4}, dur: 1.4, cut: 'flash'});
  cam('L2:teacher', {set: room, on: teacher, at: 'body', h: 2.6, from: [10, 4], off: [0, -0.05], cut: 'zoom', follow: true});

  // --- 3: the whole school tips over and rolls down the street
  const town = set.street({mood: 'day'});
  const school = obj([
    mesh(g.box(3.0, 2.2, 2.2), mat('#f2e6c9'), {at: [0, 1.1, 0]}),
    mesh(g.box(3.2, 0.2, 2.4), mat('#c0483a'), {at: [0, 2.3, 0]}),
    mesh(g.box(0.6, 0.9, 0.05), mat('#7a4a2a'), {at: [0, 0.45, 1.12]}),
    ...[-1.0, -0.4, 0.4, 1.0].map((x) => mesh(g.box(0.36, 0.36, 0.05), mat('#9fd8ff'), {at: [x, 1.5, 1.12]})),
  ], {h: 3.6}).at(-3, 0, -1);
  school.turn('L3:tipped', [0, 0, -90], 0.6, 'in');
  school.mod((t, o) => {
    const t0 = cue('L3:tipped') + 0.6;
    if (t > t0) { const k = t - t0; o.p[0] += k * 3.2; o.r[2] -= k * 140; o.p[1] += Math.abs(Math.sin(k * 3)) * 0.3; }
  });
  fx.dust('L3:tipped+0.6', [-1.8, 0, -1], {size: 1.6});
  sfx('L3:tipped+0.5', 'thud'); sfx('L3:rolled', 'engine', {dur: 2});
  cam('L3', {set: town, on: [-2.2, 1.8, -1], h: 6.5, from: [-10, 6], to: {h: 8.5, on: [1.5, 1.8, -1], from: [10, 4]}, dur: 3.4, cut: 'whip', shake: 0.05});

  // --- 4: the principal on the speaker
  const h4 = set.classroom({board: 'NO RUNNING'});
  lockers(-2.4);
  const spk = obj([mesh(g.box(0.7, 0.5, 0.25, 0.05), mat('#3a3f52'), {}), mesh(g.cyl(0.18, 0.18, 0.03, 24), mat('#20232e'), {at: [0, 0, 0.13], rot: [90, 0, 0]})], {h: 0.5}).at(2.4, 2.4, -2.1);
  spk.shake('L4:whoever', 2.6, 0.02);
  const k4 = person(KID).at(0, 0, 0.9).face(-15).expr('worried');
  card('L4:whoever', '“PLEASE STOP PICKING IT UP.”', {y: 0.13, size: 84, style: 'yellow', until: 'L5'});
  sfx('L4', 'ding');
  cam('L4', {set: h4, on: spk, h: 1.8, from: [-20, -10], to: {h: 2.2}, dur: 1.4, cut: 'zoom'});
  cam('L4:please', {set: h4, on: k4, at: 'head', h: 1.6, from: [10, 4], off: [0, -0.06], cut: 'cut'});

  // --- 5: he opens his other hand – a second marble – and looks at us (loop to frame 0)
  k4.do('L5', 'show', {until: 'END'});
  marble(0.15).on(k4, {bone: 'handR', at: [0, 0.12, 0.1]}).size(0.001).grow('L5:hand', 1, 0.3);
  sfx('L5:hand', 'sparkle');
  k4.look('L5:hand', 'camera').expr('L5:hand', 'smug');
  cam('L5', {set: h4, on: k4, at: 'chest', h: 1.9, from: [5, 4], off: [0, -0.04], to: {h: 1.6}, dur: 1.8, cut: 'zoom'});
};
