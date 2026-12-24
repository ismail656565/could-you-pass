// PlotMelt 045 – one bubble of gum lifts the desk, the classroom, then the whole school. Own characters only.
const KID = {build: 'kid', hair: 'messy', hairColor: '#3a2618', shirt: '#ffcf33', pants: '#3b5bdb', skin: 'tan', shoes: '#e8384f'};
const TEACH = {build: 'adult', hair: 'bun', hairColor: '#8a5a2b', outfit: 'dress', shirt: '#7a4fd6', skin: 'fair', glasses: true};
const PINK = '#ff7ec8';

export default ({set, person, prop, cam, fx, card, sfx, obj, mesh, g, mat, cue}) => {
  const gum = (r, a = 0.9) => obj([mesh(g.ball(40), mat(PINK, {alpha: a, rim: 0.5}), {size: [r, r, r]})], {h: r * 2});

  // --- 0: the kid's face, ONE bubble growing from frame 0
  const cls = set.classroom({board: '7 × 8 = ?'});
  for (const [x, z] of [[-1.6, -0.6], [1.6, -0.6], [-1.6, 1.2], [1.6, 1.2]]) { prop.desk({}).at(x, 0, z); }
  const desk = prop.desk({}).at(0, 0, 0.3);
  const kid = person(KID).at(0, 0, 0.9).face('camera').expr('smug');
  const b0 = gum(0.12).on(kid, {bone: 'head', at: [0, -0.12, 0.42]}).grow(0, 3.2, 2.2, 'out');
  sfx(0, 'riser', {dur: 2.2, level: 0.7});
  card(0, 'just ONE bubble', {y: 0.13, size: 120, style: 'white', hl: 'ONE', until: 'L1'});
  cam(0, {on: kid, at: 'head', h: 1.5, from: [0, 4], off: [0, -0.06], to: {h: 2.0}, dur: 2.0});

  // --- 1: it lifts the desk (and him)
  b0.hide('L1');
  const b1 = gum(0.55).at(0, 2.35, 0.95).show('L1').move('L1:lifted', [0, 3.2, 0.95], 1.6, 'inOut');
  desk.move('L1:lifted', [0, 0.85, 0.3], 1.6, 'inOut').turn('L1:lifted', [6, 0, -8], 1.6, 'inOut');
  kid.move('L1:lifted', [0, 0.85, 0.9], 1.6, 'inOut').expr('L1:lifted', 'shock').do('L1:lifted', 'float', {until: 'L2'});
  sfx('L1:lifted', 'boing');
  cam('L1', {set: cls, on: [0, 1.0, 0.6], h: 3.4, from: [25, 8], off: [0, -0.04], to: {h: 3.0, from: [10, 6]}, dur: 1.8, cut: 'whip'});

  // --- 2: the room fills, the teacher floats past still writing
  const room = set.classroom({board: '7 × 8 = ?'});
  const big = gum(1.5, 0.75).at(0, 1.8, -0.9).size(0.6).grow('L2', 1.0, 1.2, 'out');
  const teacher = person(TEACH).at(-3.2, 1.2, 1.7).face(90).do('L2:teacher', 'write', {until: 'L3'}).expr('L2:teacher', 'neutral');
  teacher.move('L2:teacher', [1.8, 1.6, 1.7], 2.6, 'lin');
  const k2 = person(KID).at(2.2, 1.3, 1.0).face(-30).expr('awe').do('L2', 'float', {until: 'L3'});
  for (let i = 0; i < 4; i++) prop.book({}).at(-1.5 + i, 0.8, 0.5).move('L2', [-1.5 + i, 1.8 + (i % 2) * 0.4, 0.5], 2, 'out').spin(40);
  sfx('L2', 'boing'); sfx('L2:teacher', 'swish');
  cam('L2', {set: room, on: [0, 1.6, -0.6], h: 5.4, from: [0, 6], to: {h: 4.8}, dur: 1.4, cut: 'flash'});
  cam('L2:teacher', {set: room, on: teacher, at: 'body', h: 2.6, from: [10, 4], off: [0, -0.05], cut: 'zoom', follow: true});

  // --- 3: the whole school drifts over the town
  const town = set.field({mood: 'day', trees: 10});
  for (const [x, z, h, c] of [[-5, -6, 1.6, '#e8604f'], [4.5, -7, 2.0, '#5fa8ea'], [-2, -10, 1.4, '#f2c230'], [6, -3, 1.2, '#62e05a']]) obj([mesh(g.box(1.8, h, 1.6), mat(c), {at: [0, h / 2, 0]}), mesh(g.cone(1.4, 0.9, 4), mat('#8a3a2a'), {at: [0, h + 0.45, 0], rot: [0, 45, 0]})], {h: h + 0.9}).at(x, 0, z);
  const school = obj([
    mesh(g.box(3.2, 1.6, 1.8), mat('#f2e6c9'), {at: [0, 0.8, 0]}),
    mesh(g.box(3.4, 0.2, 2.0), mat('#c0483a'), {at: [0, 1.7, 0]}),
    mesh(g.box(0.6, 0.9, 0.05), mat('#7a4a2a'), {at: [0, 0.45, 0.92]}),
    ...[-1.1, -0.5, 0.5, 1.1].map((x) => mesh(g.box(0.38, 0.38, 0.05), mat('#9fd8ff'), {at: [x, 1.1, 0.92]})),
    mesh(g.ball(40), mat(PINK, {alpha: 0.92, rim: 0.5}), {size: [1.8, 1.8, 1.8], at: [0, 3.5, 0]}),
  ], {h: 5.3}).at(0, 0, -2).move('L3:drifted', [1.2, 5.5, -3], 3.2, 'inOut').turn('L3:drifted', [0, 0, -6], 3.2, 'inOut');
  fx.dust('L3:drifted', [0, 0, -2], {size: 1.5});
  sfx('L3:drifted', 'riser', {dur: 2.4});
  cam('L3', {set: town, on: [0, 2.5, -2], h: 8.5, from: [-10, 4], to: {h: 11, on: [0.8, 5.0, -3], from: [10, -4]}, dur: 3.2, cut: 'whip'});

  // --- 4: the principal on the speaker
  const cls2 = set.classroom({board: '7 × 8 = ?'});
  const spk = obj([mesh(g.box(0.7, 0.5, 0.25, 0.05), mat('#3a3f52'), {}), mesh(g.cyl(0.18, 0.18, 0.03, 24), mat('#20232e'), {at: [0, 0, 0.13], rot: [90, 0, 0]})], {h: 0.5}).at(2.6, 2.9, -3.0);
  spk.shake('L4:whoever', 2.4, 0.02);
  gum(1.2, 0.75).at(0.4, 1.8, -1.6);
  const k4 = person(KID).at(-0.6, 1.0, 1.2).face(30).expr('worried').do('L4', 'float', {until: 'L5'});
  card('L4:whoever', '“PLEASE DON\'T POP IT.”', {y: 0.13, size: 92, style: 'yellow', until: 'L5'});
  sfx('L4', 'ding');
  cam('L4', {set: cls2, on: spk, h: 1.8, from: [-20, -10], to: {h: 2.2}, dur: 1.4, cut: 'zoom'});
  cam('L4:please', {set: cls2, on: k4, at: 'head', h: 1.6, from: [10, 4], off: [0, -0.06], cut: 'cut'});

  // --- 5: he looks at his pencil ... then at us (loop back to frame 0)
  const pen = prop.cyl(0.03, 0.03, 0.4, {color: '#ffcf33'}).held('L5', k4, 'R', {at: [0, 0, 0.05], rot: [0, 0, 70]});
  k4.look('L5:pencil', pen).expr('L5:pencil', 'evil').look('L5.end+0.2', 'camera').expr('L5.end+0.2', 'smug');
  cam('L5', {set: cls2, on: k4, at: 'head', h: 1.4, from: [20, 6], off: [0, -0.06], to: {h: 1.25}, dur: 1.8, cut: 'zoom'});
};
