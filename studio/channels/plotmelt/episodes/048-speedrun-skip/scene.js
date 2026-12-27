// PlotMelt 048 – a speedrun wall clip skips the whole dungeon; the boss is still eating lunch. Own characters: Sir Bun, a horned boss.
const BUN = {hat: 'knight', hair: 'bald', outfit: 'armor', armor: '#c8d2de', shirt: '#7f8ca3', pants: '#55607a', cape: '#e8384f', skin: 'light', shoes: '#3a4258', gloves: '#8f9bb0'};
const BOSS = {build: 'big', hat: 'horns', hair: 'bald', outfit: 'armor', armor: '#4a2f4f', shirt: '#6b2d3a', pants: '#2c1e30', cape: '#1c1420', skin: '#8fd16a', shoes: '#2a1e22'};
export default ({set, person, prop, obj, mesh, g, mat, flat, cam, fx, card, stamp, sfx, shake, cue}) => {
  card(0, 'WHEN A SPEEDRUNNER SKIPS THE WHOLE\nDUNGEON BY JUMPING INTO A WALL', {y: 0.105, size: 56, style: 'white', font: 'Alfa', rot: 0, maxW: 0.94, until: 'END'});

  // --- the corner: Sir Bun walks backwards into it and hops
  const d = set.dungeon({});
  const wall = obj([mesh(g.box(0.5, 3.2, 6, 0.04), mat('#6f6a7a'))]).at(0, 1.6, 0);
  const bun = person(BUN).at(-1.6, 0, 0.6).face('camera').expr('smug');
  bun.walk(0, [-0.42, 0.3], {dur: 1.4, back: true, sneak: true});
  for (const c of ['L1:hop', 'L1:hop#2', 'L1:hop#3']) { bun.do(c, 'jump', {dur: 0.45}); sfx(c, 'boing', {level: 0.7}); }
  bun.mod((t, o) => { if (t > cue('L1') && t < cue('L2')) o.r[1] += Math.sin(t * 40) * 8; });
  card(0, 'TRUST ME', {until: 'L1', y: 0.6, size: 120, style: 'yellow', rot: -4});
  cam(0, {on: [-0.8, 1.0, 0.4], h: 3.8, from: [-24, 5], off: [0, -0.06], to: {h: 3.4, from: [-12, 4]}, dur: 1.4});
  cam('L0:walk', {on: bun, at: 'body', h: 2.8, from: [40, 4], off: [0, -0.07], to: {h: 2.5, from: [30, 3]}, cut: 'zoom', dur: 1.6});
  cam('L1', {on: bun, at: 'body', h: 2.6, from: [-50, 4], off: [0, -0.07], to: {h: 2.3, from: [-35, 3]}, cut: 'zoom', dur: 2.2});
  // clip!
  bun.move('L2:through', [1.6, 0, 0.3], 0.25, 'snap').expr('L2:through', 'happy');
  fx.flash('L2:through'); fx.burst('L2:through', [0, 1.2, 0.3], {n: 20, color: ['#9fe8ff', '#ff5af0', '#ffffff'], shape: 'box', speed: 3, size: 0.07, grav: 0}); sfx('L2:through', 'zap'); shake('L2:through', 0.3, 0.3);
  stamp('L2:wall', 'CLIPPED', {color: '#ff5af0', until: 'L3'});
  cam('L2', {on: [0, 1.2, 0.3], h: 3.4, from: [0, 6], off: [0, -0.06], to: {h: 3.0, from: [8, 4]}, cut: 'flash', dur: 1.6});

  // --- the boss room: lunch
  const b = set.dungeon({});
  const boss = person(BOSS).at(0.4, 0, -0.6).face('camera').expr('neutral').do(0, 'sit').expr('L4', 'blank');
  const table = prop.table ? prop.table().at(0.4, 0, 0.3).size(0.9) : null;
  const sandwich = obj([mesh(g.box(0.36, 0.06, 0.26, 0.02), mat('#e7b56a')), mesh(g.box(0.38, 0.04, 0.28, 0.01), mat('#5fbf4a'), {at: [0, 0.05, 0]}), mesh(g.box(0.36, 0.04, 0.26, 0.01), mat('#d94b4b'), {at: [0, 0.09, 0]}), mesh(g.box(0.36, 0.06, 0.26, 0.02), mat('#e7b56a'), {at: [0, 0.14, 0]})]);
  sandwich.held(0, boss, 'R', {until: 'L5.end+0.4'});
  boss.do('L3', 'drink', {dur: 1.5}).do('L4', 'drink', {dur: 1.2});
  const bun2 = person(BUN).at(-1.4, 0, 1.0).face(40).expr('happy').do('L3', 'cheer', {dur: 0.9}).expr('L4', 'smile');
  const amp = prop.box(0.5, 0.7, 0.4, {color: '#2b2b33'}).at(1.9, 0, 1.1); // silent speaker
  card('L3:boss', 'BOSS ROOM', {y: 0.3, size: 110, style: 'red', rot: 3, until: 'L4'});
  cam('L3', {set: b, on: [-0.3, 1.0, 0], h: 4.0, from: [-10, 6], off: [0, -0.08], to: {h: 3.6, from: [6, 5]}, cut: 'whip', dur: 1.8});
  cam('L4', {set: b, on: boss, at: 'head', h: 1.6, from: [8, 2], off: [0, -0.06], to: {h: 1.4}, cut: 'zoom', dur: 2.0});
  card('L5:music', '♪ LOADING…', {y: 0.3, size: 100, style: 'black', until: 'END'});
  cam('L5', {set: b, on: amp, h: 1.8, from: [35, 8], off: [0, -0.04], cut: 'zoom', dur: 1.3});
  // silence … ding … he slowly puts the sandwich down
  sfx('L5.end+0.5', 'ding', {f: 1320, level: 0.6});
  boss.look('L5.end+0.2', bun2).do('L5.end+0.6', 'offer', {dur: 1.2}).expr('L5.end+0.6', 'suspicious');
  cam('L5.end+0.1', {set: b, on: [-0.4, 1.1, 0.2], h: 3.4, from: [4, 4], off: [0, -0.08], to: {h: 3.0, from: [-4, 3]}, cut: 'cut', dur: 1.6});
};
