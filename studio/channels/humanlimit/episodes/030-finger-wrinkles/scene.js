// HUMAN LIMIT 030 – bath fingers: the nervous system folds the skin.
export default ({set, prop, body, person, cam, fx, card, stamp, label, sfx, obj, mesh, g, mat, glass, flat, THREE, wob}) => {
  const SKIN = '#f6b48f';
  // --- hook: a huge fingertip folds in front of you
  const bath = set.void({mood: {sky: ['#0a4f86', '#1b8fc9', '#7fdcf2'], key: ['#fff4e6', 2.5, 26, 34], hemi: ['#fff2ea', '#f0a78c', 1.75], fog: ['#3fb3df', 14, 60]}, dust: false});
  const tip = body.fingertip({skin: SKIN}).at(0, 0, 0).wrinkle(0.02, 0.8, 1.0);
  tip.mod((t, o) => { o.r[1] += Math.sin(t * 1.4) * 11; o.r[2] += Math.sin(t * 0.9) * 3; });
  fx.air('bubbles', {n: 60, area: [6, 7, 5], centre: [0, -2, -1], size: 1.7});
  for (let i = 0; i < 7; i++) { const a = i * 0.9; prop.ball(0.05 + (i % 3) * 0.022, {color: '#9fe6ff', glow: 0.3, rim: 1}).at(Math.sin(a) * 0.5, 0.75 + i * 0.17, 0.56 - Math.abs(Math.sin(a)) * 0.2).mod((t, o) => { o.p[1] -= (t * 0.16 + i * 0.2) % 1.2; }); }
  sfx(0.02, 'creak', {dur: 0.8, level: 0.8});
  const drop = prop.ball(0.24, {color: '#5fd0ff', glow: 0.35, rim: 1}).at(0.42, 1.3, 0.95).size([1, 1.2, 1]).pop('L0:not').shake('L0:water', 0.5, 0.05).grow('L0:water+0.35', 0.001, 0.25, 'in');
  card(0, 'NOT THE WATER', {until: 'L1-0.05', y: 0.13, size: 140});
  cam(0, {on: [0, 1.32, 0.3], h: 2.0, from: [-18, 6], to: {h: 2.6, from: [14, 4]}, dur: 2.2});
  cam('L0:not', {on: [0.25, 1.35, 0.4], h: 2.2, from: [10, 3], cut: 'zoom'});

  // --- the nerve switches it on
  const lab = set.void();
  const man = body.xray({color: '#58c4ff'}).at(0, 0, 0);
  const brain = body.brain({glow: 0.35}).at(0, 1.575, 0.0).size(0.155);
  const N = [[0, 1.62, 0.02], [0, 1.45, -0.02], [0.05, 1.36, 0], [0.2, 1.36, 0], [0.265, 1.12, 0.0], [0.33, 0.86, 0.02], [0.362, 0.73, 0.035]];
  const nerve = body.nerve(N, {r: 0.011, n: 5, speed: 1.25, on: false}).fire('L1-0.1');
  fx.glow([0.362, 0.72, 0.04], {color: '#ffd23f', size: 0.42, from: 'L1:switch', pulse: 0.4});
  sfx('L1:switch', 'ding', {f: 1100});
  card('L1', 'NERVES', {until: 'L2-0.05', y: 0.13, size: 170});
  cam('L1', {set: lab, on: [0, 1.55, 0], h: 1.0, from: [24, 4], to: {on: [0.33, 0.8, 0], h: 0.62, from: [6, 2]}, dur: 1.35, ease: 'inOut', cut: 'whip'});

  // --- inside the vessel: it narrows
  const vs = set.void({mood: {sky: ['#3a0610', '#7a1020', '#c8283c'], key: ['#ffe2d8', 2.4, 16, 40], hemi: ['#ffb0a8', '#7a1826', 1.3], fog: ['#8a1424', 6, 20]}, dust: false});
  const v = body.vessel({cells: 40, speed: 6}).at(0, 0, 0).narrow('L2:squeeze', 0.85, 0.9);
  sfx('L2:squeeze', 'heartbeat'); sfx('L2:squeeze+0.75', 'heartbeat'); sfx('L2', 'whoosh', {dur: 0.9});
  card('L2:squeeze', 'SQUEEZED', {until: 'L2.end+0.1', y: 0.14, size: 150, style: 'plainYellow'});
  cam('L2', {set: vs, on: [0, 0, 2], h: 1.5, from: [0, 0], fov: 62, off: [0, -0.06], to: {on: [0, 0, -2], h: 1.35, from: [5, 2]}, dur: 3.8, ease: 'lin', cut: 'zoom', roll: 0});

  // --- folds
  const f2 = set.void({mood: {sky: ['#0a4f86', '#1b8fc9', '#7fdcf2'], key: ['#fff4e6', 2.5, 40, 34], hemi: ['#fff2ea', '#f0a78c', 1.75], fog: ['#3fb3df', 14, 60]}, dust: false});
  const t2 = body.fingertip({skin: SKIN}).at(0, 0, 0).wrinkle('L3:pulled', 0.95, 0.9);
  const ar = [[-0.95, 1.5], [0.95, 1.2]].map(([x, y], i) => prop.arrow3d({color: '#ffd23f'}).rot(0, 0, i ? -90 : 90).size(0.6).at(x * 1.25, y, 0.5).move('L3:pulled', [x * 0.92, y, 0.5], 0.5, 'back').bob(0));
  sfx('L3:pulled', 'creak', {dur: 0.9});
  label('L3:folds', 'FOLDS', [0.14, 1.45, 0.62], {dx: 230, dy: -300, size: 70, until: 'L4-0.05'});
  cam('L3', {set: f2, on: [0, 1.35, 0.2], h: 2.7, from: [-34, 8], to: {h: 1.9, from: [-8, 4]}, dur: 1.9});

  // --- one nerve is damaged: this finger stays smooth
  const h1 = set.void();
  const hand = body.hand({skin: SKIN, smooth: [1]}).at(0, -0.1, 0).wrinkle('L4+0.2', 1, 0.9);
  hand.mod((t, o) => { o.r[1] += Math.sin(t * 0.8) * 9; });
  const nv = body.nerve([[0.02, 0.0, 0.24], [0.0, 0.55, 0.26], [-0.08, 0.95, 0.2], [-0.1, 1.3, 0.17]], {r: 0.016, n: 4, speed: 1.2, color: '#ffd23f', on: false}).on(hand).fire('L4', 'L4:damaged');
  const cross = obj([mesh(g.box(0.34, 0.07, 0.05, 0.02), mat('#ff2d3d', {glow: 0.7}), {shadow: false, rot: [0, 0, 45]}), mesh(g.box(0.34, 0.07, 0.05, 0.02), mat('#ff2d3d', {glow: 0.7}), {shadow: false, rot: [0, 0, -45]})]).at(-0.04, 0.78, 0.36).on(hand).pop('L4:damaged');
  sfx('L4:damaged', 'zap'); fx.glow([-0.12, 1.6, -0.3], {color: '#9fe6ff', size: 1.1, from: 'L4:stays', pulse: 0.2});
  label('L4:smooth', 'STILL SMOOTH', [-0.12, 1.58, 0.1], {dx: 60, dy: -230, size: 62, until: 'L5-0.05', style: 'yellow'});
  cam('L4', {set: h1, on: [0, 1.0, 0], h: 2.5, from: [-16, 6], to: {h: 2.2, from: [2, 3]}, dur: 1.8, cut: 'zoom'});
  cam('L4:nerve', {set: h1, on: [-0.03, 0.72, 0.2], h: 1.5, from: [26, 8], to: {h: 1.3, from: [16, 5]}, dur: 1.2, cut: 'zoom'});
  cam('L4:it', {set: h1, on: [-0.02, 1.28, 0.1], h: 1.5, from: [-18, 6], off: [0, -0.03], to: {h: 1.25, from: [6, 3], on: [-0.1, 1.42, 0.1]}, dur: 1.6});

  // --- marbles
  const tab = set.lab({});
  prop.table({w: 2.6, d: 1.2, h: 0.4, color: '#ffffff'}).at(0, 0, 0.1);
  const cols = ['#3fa9ff', '#ff5a5f', '#ffd23f', '#4fd67a', '#b06bff', '#ff8a3d', '#3fa9ff', '#ff5a5f', '#4fd67a', '#ffd23f'];
  cols.forEach((c, i) => prop.marble({r: 0.12, color: c}).at(-0.5 + (i % 5) * 0.25, 0.4 + Math.floor(i / 5) * 0.19, 0.28 + (i % 2) * 0.16).drop(`L5+${(0.05 + i * 0.05).toFixed(2)}`, 2.2, 0.6, {shake: 0.05, sound: 'pop', level: 0.45}));
  const pal = person({skin: 'tan', hair: 'curly', hairColor: '#2b1a14', outfit: 'lab', shirt: '#ffffff', glasses: true, pants: '#34477d'}).at(-0.72, 0, -0.75).expr('smile').do('L5:wrinkled', 'show', {expr: false, until: 'L5:another'}).expr('L5:another', 'suspicious').do('L5:another', 'cross');
  const m0 = prop.marble({r: 0.11, color: '#3fa9ff'}).show('L5:wrinkled').held('L5:wrinkled', pal, 'R', {at: [0, -0.12, 0.05]});
  const gal = person({skin: 'light', hair: 'bun', hairColor: '#8a3a1a', outfit: 'lab', shirt: '#ffffff', pants: '#5b3f8c'}).at(0.72, 0, -0.75).expr('neutral').do('L5:another', 'no').do('L5:scientists', 'shrug').look('L5', pal);
  pal.do('L5:scientists', 'point', {expr: false}).expr('L5:scientists', 'shout').talk('L5:scientists'); gal.expr('L5:scientists+0.5', 'angry').talk('L5:scientists');
  card('L5:one', '2013: FASTER', {y: 0.14, size: 118, style: 'green', until: 'L5:another-0.05'}); card('L5:another', '2014: NO DIFFERENCE', {y: 0.14, size: 104, style: 'red', until: 'L5:scientists-0.05'}); card('L5:scientists', 'STILL DEBATED', {y: 0.14, size: 130});
  cam('L5', {set: tab, on: [0, 0.75, 0.1], h: 2.9, from: [-14, 16], to: {h: 3.4, from: [4, 8], on: [0, 0.98, -0.2]}, dur: 1.4, cut: 'zoom'});
  cam('L5:another', {set: tab, on: gal, at: 'head', h: 1.7, from: [-16, 4]});
  cam('L5:scientists', {set: tab, on: [0, 1.0, -0.6], h: 3.2, from: [6, 5], to: {h: 2.8, from: [-6, 4]}, cut: 'zoom'});
};
