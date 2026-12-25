// PlotMelt 046 – an invisible wall in front of an ankle-high fence. Own characters: Sir Bun (knight) and a snail.
const BUN = {hat: 'knight', hair: 'bald', outfit: 'armor', armor: '#c8d2de', shirt: '#7f8ca3', pants: '#55607a', cape: '#e8384f', skin: 'light', shoes: '#3a4258', gloves: '#8f9bb0'};
const WX = 0;            // the invisible wall stands at x = 0
const HIT = -0.42;       // where Sir Bun's nose meets it

export default ({set, person, prop, obj, mesh, g, mat, flat, cam, fx, card, stamp, sfx, shake, cue}) => {
  card(0, 'WHEN THE GAME PUTS AN INVISIBLE\nWALL IN FRONT OF A TINY FENCE', {y: 0.105, size: 56, style: 'white', font: 'Alfa', rot: 0, maxW: 0.94, until: 'END'});

  const f = set.field({mood: 'day'});
  // tiny wooden fence just behind the wall line
  const parts = [];
  for (let z = -2.4; z <= 2.41; z += 0.6) parts.push(mesh(g.box(0.09, 0.3, 0.09), mat('#9a6a3c'), {at: [0, 0.15, z]}));
  parts.push(mesh(g.box(0.06, 0.06, 4.9), mat('#b07a45'), {at: [0, 0.22, 0]}));
  parts.push(mesh(g.box(0.06, 0.06, 4.9), mat('#b07a45'), {at: [0, 0.1, 0]}));
  obj(parts).at(WX + 0.3, 0, 0);
  prop.tree({kind: 'round'}).at(2.6, 0, -2.2); prop.tree({kind: 'round'}).at(4.2, 0, -1.0); prop.flower({}).at(1.6, 0, 0.8); prop.chest({}).at(3.4, 0, 0.4).size(0.9);

  // the wall itself: invisible, only flashes on every bonk
  const wall = prop.box(0.02, 3.4, 4.6, {color: '#9fe8ff'}).at(WX - 0.02, 0, 0);
  wall.mod((t, o) => { const hits = ['L0', 'L2:bonk', 'L3:bonk', 'L4:bonk'].map(cue); const u = Math.min(...hits.map((h) => (t >= h ? t - h : 9))); o.s[0] = o.s[1] = o.s[2] = u < 0.35 ? 1 : 0.001; });
  const bonk = (c, y) => { fx.ring(c, [WX - 0.05, y, 0], {color: '#bff3ff', size: 1.8}); fx.burst(c, [WX - 0.1, y, 0], {n: 10, color: '#fff6b0', shape: 'star', speed: 2.2, size: 0.09}); sfx(c, 'boing'); shake(c, 0.25, 0.3); };

  const bun = person(BUN).at(-1.75, 0, 0).face('right').expr('determined');
  // 1) full speed – bonk
  bun.run(0, [HIT, 0], {dur: 0.55});
  bun.walk('L0', [-1.5, 0], {dur: 0.35, e: 'out', back: true, sound: false}).expr('L0', 'dizzy').do('L0', 'tremble', {dur: 0.9});
  bonk('L0', 1.5);
  card('L0+0.05', 'BLOCKED', {y: 0.3, size: 110, style: 'red', rot: -4, until: 'L0:invisible'});
  cam(0, {on: [-0.75, 1.0, 0], h: 3.4, from: [8, 4], off: [0, -0.07], to: {h: 3.0}, dur: 1.2});

  cam('L0:invisible', {on: bun, at: 'head', h: 1.8, from: [62, 3], off: [0, -0.06], to: {h: 1.55}, dur: 1.0, cut: 'zoom'});

  // 2) the fence – up to his ankle
  bun.walk('L1', [-0.75, 0], {dur: 0.5}).expr('L1', 'suspicious').do('L1+0.5', 'point', {dur: 1.4});
  cam('L1', {on: [-0.25, 0.55, 0], h: 2.1, from: [38, 6], to: {h: 1.8, from: [46, 8]}, dur: 1.2, cut: 'zoom'});
  bun.expr('L1:ankle', 'angry').look('L1:ankle', 'camera');
  cam('L1:ankle', {on: bun, at: 'head', h: 1.5, from: [-20, 2], off: [0, -0.06]});

  // 3) jump – bonk
  bun.walk('L2', [-1.0, 0], {dur: 0.2, back: true, sound: false}).do('L2:jumped', 'jump', {dur: 0.7}).expr('L2', 'determined');
  bun.move('L2:bonk-0.25', [HIT, 0.8, 0], 0.25, 'out').move('L2:bonk', [-1.4, 0, 0], 0.4, 'in').expr('L2:bonk', 'dizzy');
  bonk('L2:bonk', 2.0);
  cam('L2', {on: [-0.8, 1.3, 0], h: 3.5, from: [-8, 3], off: [0, -0.07], to: {h: 3.2, from: [4, 3]}, dur: 1.4, cut: 'whip'});

  // 4) ladder – bonk
  const rails = [mesh(g.box(0.07, 2.2, 0.07), mat('#c48a4a'), {at: [0, 1.1, -0.28]}), mesh(g.box(0.07, 2.2, 0.07), mat('#c48a4a'), {at: [0, 1.1, 0.28]})];
  for (let y = 0.3; y < 2.2; y += 0.38) rails.push(mesh(g.box(0.05, 0.05, 0.56), mat('#d9a060'), {at: [0, y, 0]}));
  const ladder = obj(rails).at(-0.95, 0, 0).rot(0, 0, -12).size(0.001).grow('L3:built', 1, 0.35);
  bun.move('L3:ladder', [-0.85, 1.75, 0], 0.5, 'out').expr('L3:ladder', 'happy').do('L3:ladder', 'cheer', {dur: 0.6});
  bun.move('L3:bonk-0.2', [HIT, 2.0, 0], 0.2, 'out').move('L3:bonk', [-1.7, 0, 0], 0.55, 'in').expr('L3:bonk', 'dizzy');
  bonk('L3:bonk', 3.0);
  cam('L3', {on: [-0.8, 2.2, 0], h: 4.8, from: [12, 2], off: [0, -0.06], to: {h: 3.8, from: [0, 2]}, dur: 1.3, cut: 'whip'});

  // 5) catapult – bonk
  const cat = obj([mesh(g.box(1.0, 0.35, 0.7), mat('#7a5230'), {at: [0, 0.18, 0]}), mesh(g.box(1.3, 0.1, 0.18), mat('#a8743f'), {at: [0.2, 0.5, 0], rot: [0, 0, 25]}), mesh(g.half(), mat('#6b4a2a'), {at: [0.75, 0.82, 0], size: 0.22})]).at(-3.0, 0, 0.0).show('L4').hide('L5');
  ladder.hide('L4');
  bun.move('L4', [-2.25, 0.85, 0], 0, 'lin').expr('L4', 'determined');
  bun.arc('L4:catapult+0.2', [HIT, 1.9, 0], {h: 1.2, dur: 0.55}).do('L4:catapult+0.2', 'fly', {dur: 0.6});
  bun.move('L4:bonk', [-1.6, 0, 0], 0.6, 'in').expr('L4:bonk', 'pain');
  bonk('L4:bonk', 2.8);
  sfx('L4:catapult+0.15', 'whoosh');
  cam('L4', {on: [-1.5, 2.1, 0], h: 5.4, from: [6, 4], off: [0, -0.06], to: {h: 4.6}, dur: 1.4, cut: 'whip'});

  // 6) the snail slides right through
  const snail = obj([mesh(g.cap(0.07, 0.34, 10), mat('#c9d98a'), {at: [0, 0.07, 0], rot: [0, 0, 90]}), mesh(g.ball(), mat('#d9783a'), {at: [-0.04, 0.2, 0], size: [0.17, 0.17, 0.12]}), mesh(g.torus(0.09, 0.025, 360, 20), mat('#9a4a1e'), {at: [-0.04, 0.2, 0.07]}), mesh(g.cyl(0.01, 0.01, 0.12), mat('#c9d98a'), {at: [0.2, 0.17, 0.02], rot: [0, 0, -20]}), mesh(g.ball(), flat('#222222'), {at: [0.22, 0.23, 0.02], size: 0.022})]).at(-0.7, 0, 0.7).size(1.3).show('L5');
  snail.move('L5', [0.9, 0, 0.7], 3.6, 'lin');
  bun.move('L5', [-1.25, 0, 0.1], 0, 'lin').face('L5', 60).expr('L5', 'shock').look('L5', snail);
  sfx('L5:slid', 'sparkle');
  cam('L5', {on: snail, h: 1.9, from: [-8, 10], off: [0, 0.14], cut: 'zoom'});
  bun.face('L5:through+0.4', 'camera').look('L5:through+0.4', 'camera').expr('L5:through+0.4', 'blank');
  cam('L5:through+0.4', {on: bun, at: 'head', h: 1.6, from: [0, 2], off: [0, -0.06], to: {h: 1.35}, dur: 2.0});
};
