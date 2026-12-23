// HiddenFrontlines 032 – Hudner and Brown, Korea 1950. Generic figures, no portraits, no injuries shown.
const HUD = {build: 'adult', hat: 'pilot', hatColor: '#6b4427', hair: 'short', hairColor: '#6b4a2a', shirt: '#66734a', pants: '#4a5238', shoes: '#33291f', outfit: 'uniform', skin: 'light', scarf: '#f0e6d0'};
const BRO = {...HUD, skin: 'brown', hairColor: '#1d1512', scarf: null, hatColor: '#54361f'};
const BLUE = '#2f5286', PLANE = {color: BLUE, belly: '#8fa6c4', nose: '#22324f', spinner: '#e8e2d2'};

export default ({set, person, prop, cam, fx, card, stamp, sfx, shake, obj, mesh, g, mat, cue, wob}) => {
  // ---------------------------------------------------------------- the mountain
  const site = (o = {}) => { const s = set.snow({trees: 14, ...o}); const w = prop.fighter({...PLANE, open: true, engine: 'off', spinner: '#2a3550'}).at(-1.35, -0.3, -1.5).rot(5, 32, -8); w.prop.visible = false; prop.rock({}).at(-3.4, 0, -3).size(1.4); return [s, w]; };
  const NOSE = [-0.42, 0.42, 0.1];
  const [hill, wreck] = site();
  const bro = person(BRO).size(0.78).on(wreck, {at: [0, 0.12, -0.02]}).expr('shock').do(0, 'push', {expr: false, until: 'L1'}).do('L1', 'waveBoth', {expr: false, until: 'L3'}).expr('L1', 'worried').expr('L3', 'worried');
  fx.smoke(-1.5, [NOSE[0], NOSE[1] + 0.25, NOSE[2]], {until: 'L4', rate: 24, size: 0.55, rise: 1.9, spread: 0.3, wind: [1.5, 0.6, -0.8], life: 1.9, color: '#3a3640', alpha: 0.75});
  fx.fire(NOSE, {size: 0.3, smoke: false, light: false, until: 'L3:hands'}); hill.lamp({at: [NOSE[0] + 0.3, 0.9, 0.5], color: '#ff9a4a', power: 0.16, reach: 2.2, flicker: 0.3, until: 'L3:hands'});
  // the friend comes down on purpose
  const CR = 'L0:crashed', p2 = prop.fighter({...PLANE, open: true}).at(9.6, 6.4, -26).rot(9, -10, 0).move(0, [5.0, 0.15, -4.8], cue(CR) + 0.04, 'lin').turn('L0:so', [2, -12, 3], 0.7).move(cue(CR) + 0.04, [4.3, -0.28, -0.9], 1.25, 'out').turn(cue(CR) + 0.04, [3, 22, -7], 1.1, 'out').engine(CR, false, 0.5);
  p2.shake(CR, 0.9, 0.05);
  const h0 = person(HUD).size(0.78).on(p2, {at: [0, 0.12, -0.02]}).expr('determined').hide('L1-0.02');
  for (let i = 0; i < 7; i++) { const t = cue(CR) + i * 0.09, u = Math.min(1, i / 6); fx.burst(t, [5.0 - u * 0.7, 0.1, -3.4 + u * 3.4], {n: 26, color: ['#ffffff', '#dcebf7'], size: 0.13, speed: 5.5, up: 3.6, grav: 9, life: 0.9}); }
  fx.smoke(CR, [4.6, 0.1, -2.0], {until: cue(CR) + 0.7, rate: 40, size: 1.0, rise: 1.2, spread: 1.6, life: 1.2, color: '#f6fbff', alpha: 0.65});
  shake(CR, 1.1, 0.8); sfx(CR, 'boom'); sfx(CR, 'thud'); sfx(0, 'engine', {dur: cue(CR), level: 1.4}); sfx(0, 'riser', {dur: cue(CR), level: 0.6}); sfx(0, 'wind', {dur: 6, level: 0.8});
  cam(0, {on: bro, at: 'head', h: 3.0, off: [-0.13, -0.04], from: [0, 9], to: {h: 2.75, from: [-7, 7]}, dur: 1.4, shake: 0.08});
  cam('L0:so', {on: p2, h: 6.4, from: [-22, 3], off: [0, -0.02], to: {h: 5.2, from: [-30, 6]}, dur: 1.5, shake: 0.12, cut: 'cut'});
  card(0, 'ON PURPOSE', {until: 'L1.end', y: 0.13, size: 160});

  // he runs
  const hud = person(HUD).at(3.3, 0, 0.9).show('L1-0.02').face('L1', -75).expr('determined').run('L1', [0.15, 0.15], {dur: 1.55}).face('L1:smoking+0.35', -125).look('L1:smoking', bro);
  for (let i = 0; i < 8; i++) fx.burst(cue('L1') + i * 0.18, [3.3 - i * 0.4, 0.05, 0.9 - i * 0.09], {n: 8, color: ['#ffffff', '#e4eff8'], size: 0.07, speed: 2, up: 1.8, grav: 8, life: 0.5});
  cam('L1', {set: hill, on: hud, at: 'body', h: 3.2, from: [-16, 6], off: [0.05, -0.04], to: {h: 3.7, from: [-8, 9], on: [-0.6, 0.95, -0.2]}, dur: 1.9, ease: 'inOut', shake: 0.08, cut: 'zoom', follow: true});

  // ---------------------------------------------------------------- Korea 1950: the hit
  const air = set.sky({mood: 'winter', speed: 20, sky: ['#4f84c4', '#9cc4e6', '#e6f1f8'], below: '#e9f0f6'});
  for (const [x, z, h] of [[-15, -30, 17], [9, -36, 22], [26, -22, 15], [-34, -18, 16]]) prop.mountain({h, r: h * 0.95, color: '#8fa3bf'}).at(x, -20, z);
  const b1 = prop.fighter(PLANE).at(-0.9, 0.2, 0.6).rot(2, 24, -10).bob(0.08, 0.5).shake('L2:hit', 0.6, 0.18).turn('L2:hit+0.1', [38, 34, 42], 1.6, 'inOut').move('L2:hit+0.25', [-3.6, -9, 7], 2.4, 'in');
  const b2 = prop.fighter(PLANE).at(2.0, 1.0, -2.8).rot(1, 24, -6).bob(0.08, 0.4);
  for (let i = 0; i < 6; i++) { const t = cue('L2') + 0.25 + i * 0.27, a = [[-3, 1.6, 1], [3.4, -0.8, 0], [0.6, 2.8, -2], [-2.4, -1.2, 2], [3.0, 2.2, -1], [-0.4, -1.4, 1]][i]; fx.burst(t, a, {n: 12, color: ['#ffcf5a', '#ff8a3a'], glow: 1, size: 0.06, speed: 3, grav: 1, life: 0.35}); fx.smoke(t, a, {until: t + 0.12, rate: 60, size: 0.55, rise: 0.2, spread: 0.25, life: 0.9, wind: [-0.5, 0, -6], color: '#2f2c36', alpha: 0.8}); sfx(t, 'thud', {level: 0.7}); }
  fx.explode('L2:hit', [-0.6, 0.6, 1.9], {size: 0.55, smoke: false}); fx.smoke('L2:hit', b1, {until: 'L2:frozen', rate: 40, size: 0.6, rise: 0.6, spread: 0.2, life: 1.3, wind: [0, 0.6, -7], color: '#2f2c36', alpha: 0.85}); shake('L2:hit', 0.8, 0.6);
  sfx('L2', 'engine', {dur: 3.4, level: 1.1}); sfx('L2:hit', 'boom');
  card('L2', 'KOREA, 1950', {until: 'L2:hit-0.05', y: 0.13, size: 150});
  cam('L2', {set: air, on: [0.2, 0.9, -0.6], h: 7.6, from: [26, 8], to: {h: 6.4, from: [8, 12]}, dur: 2.4, cut: 'flash', shake: 0.08});
  cam('L2:hit', {set: air, on: b1, h: 5.4, from: [4, 14], to: {h: 7.5, from: [-20, 34]}, dur: 1.5, shake: 0.12, follow: true});
  // ... down on the frozen mountain
  const far = set.snow({trees: 22, mood: 'winter'});
  const f1 = prop.fighter({...PLANE, engine: 'off'}).size(0.9).at(-3.7, 4.3, -6.2).rot(26, 55, 10).move('L2:came', [0.2, 0.0, -3.4], cue('L2:frozen') - cue('L2:came') + 0.25, 'in').move('L2:frozen+0.25', [1.5, -0.25, -2.6], 1.0, 'out').turn('L2:frozen+0.25', [6, 80, -9], 0.8, 'out');
  fx.smoke('L2:came-0.2', f1, {until: 'L2:behind-0.3', rate: 34, size: 0.6, rise: 1.0, spread: 0.25, life: 1.8, color: '#3a3640', alpha: 0.8}); const FZ = cue('L2:frozen') + 0.25;
  for (let i = 0; i < 5; i++) fx.burst(FZ + i * 0.1, [0.2 + i * 0.3, 0.1, -3.2 + i * 0.12], {n: 30, color: ['#ffffff', '#dcebf7'], size: 0.13, speed: 5.5, up: 3.8, grav: 9, life: 0.9});
  shake(FZ, 0.9, 0.7); sfx(FZ, 'boom', {level: 0.9});
  cam('L2:came', {set: far, on: [-1.6, 2.2, -4.2], h: 7.8, from: [-8, 7], to: {h: 5.6, on: [0.9, 0.9, -2.9], from: [6, 8]}, dur: 1.9, ease: 'inOut', cut: 'whip', shake: 0.08});
  // behind enemy lines: figures on the ridge
  [-5.6, -4.5, -3.4, -2.4].forEach((x, i) => person({build: 'adult', hat: 'soldier', hatColor: '#6b6648', shirt: '#7a7352', pants: '#6a6446', outfit: 'uniform', skin: 'tan', scarf: '#8a8360'}).at(x, 0, -9.2 - (i % 2) * 0.6).show('L2:behind').expr('L2:behind', 'suspicious').walk('L2:behind', [x + 0.5, -7.2 - (i % 2) * 0.6], {dur: 1.9}));
  cam('L2:behind', {set: far, on: [-3.7, 1.15, -7.6], h: 4.4, from: [-12, 4], to: {h: 3.5, from: [2, 3]}, dur: 1.7, cut: 'whip'});

  // ---------------------------------------------------------------- bare hands in the snow
  hud.do('L3', 'kneel').expr('L3', 'determined').look('L3', NOSE);
  for (let i = 0; i < 6; i++) { const t = cue('L3:packed') + i * 0.42; hud.do(t, 'throw', {dur: 0.42, expr: false}); prop.snowball({r: 0.13}).show(t + 0.16).at(-0.02, 0.85, 0.2).arc(t + 0.16, [NOSE[0] + (i % 3 - 1) * 0.12, NOSE[1] + 0.05, NOSE[2] - 0.05], {h: 0.28, dur: 0.24, spin: [200, 0, 90], sound: 'swish', e: 'lin'}).hide(t + 0.42); fx.burst(t + 0.4, NOSE, {n: 18, color: ['#ffffff', '#e4eff8'], size: 0.08, speed: 2.6, up: 2.0, grav: 7, life: 0.6}); sfx(t + 0.4, 'thud', {level: 0.35}); }
  cam('L3', {set: hill, on: [-0.2, 0.85, 0.1], h: 3.2, from: [-34, 12], off: [0, -0.05], to: {h: 2.6, from: [-22, 9]}, dur: 1.7, cut: 'cut', shake: 0.05});
  cam('L3:fire', {set: hill, on: hud, at: 'head', h: 1.7, from: [-50, 7], off: [0, -0.04], to: {h: 1.45, from: [-40, 5]}, dur: 1.2, cut: 'zoom'});
  card('L3:bare', 'BARE HANDS', {until: 'L4-0.05', y: 0.13, size: 150});
  cam('L3:bare', {set: hill, on: [-0.2, 0.82, 0.12], h: 2.1, off: [0, -0.07], from: [-20, 22], to: {h: 2.5, from: [-32, 16]}, dur: 1.1, cut: 'zoom'});

  // ---------------------------------------------------------------- the helicopter, the axe
  const heli = prop.heli({color: '#4f6a86'}).at(6.5, 7, -9).rot(8, -40, 6).move('L4', [2.3, 0.45, -4.6], 1.5, 'out').turn('L4', [0, -26, 0], 1.6, 'inOut'); sfx('L4', 'engine', {dur: 2.4, level: 1.1});
  fx.smoke('L4+0.5', [2.3, 0.1, -4.2], {until: 'L4:but', rate: 40, size: 0.9, rise: 0.7, spread: 2.6, life: 1.2, color: '#f6fbff', alpha: 0.5});
  const axe = obj([mesh(g.cyl(0.022, 0.026, 0.78, 12), mat('#a5673a'), {at: [0, 0.39, 0]}), mesh(g.slab([[-0.02, -0.07], [0.2, -0.12], [0.22, 0.1], [-0.02, 0.05]], 0.035, 0.008), mat('#ff4b3e'), {at: [0, 0.7, 0]}), mesh(g.slab([[0.19, -0.12], [0.235, -0.13], [0.255, 0.11], [0.21, 0.1]], 0.02, 0.004), mat('#e6edf4'), {at: [0, 0.7, 0]})], {h: 0.8});
  const med = person({build: 'adult', hat: 'soldier', hatColor: '#4f6a86', shirt: '#4f6a86', pants: '#3b4a63', outfit: 'uniform', skin: 'tan'}).at(1.9, 0, -2.9).show('L4+0.7').expr('determined').run('L4+0.7', [0.75, -0.55], {dur: 1.3}); axe.held('L4+0.7', med, 'R', {at: [-0.03, -0.06, 0.05], rot: [128, 0, 38]});
  cam('L4', {set: hill, on: heli, h: 7.6, from: [-10, 4], to: {h: 5.6, on: [1.3, 1.1, -3.2], from: [6, 7]}, dur: 1.7, ease: 'inOut', cut: 'whip', follow: true, shake: 0.06});
  cam('L4:axe-0.15', {set: hill, on: axe, h: 1.8, from: [-6, 8], to: {h: 2.7}, dur: 0.9, cut: 'zoom', follow: true});

  // quiet: evening, he stays with his friend
  const [eve, w2] = site({mood: {sky: ['#1c2550', '#5a5f97', '#e79a86'], key: ['#ffc4a0', 2.0, 58, 14], hemi: ['#a9b2e6', '#5a5a86', 1.35], fog: ['#a98a9c', 12, 60]}, trees: 16});
  const h2 = person({...HUD, hat: null}).at(-0.42, 0, -1.55).face(-96).do(0, 'kneel').expr('sad').poseMod((t, p) => { p.hP += 26; p.axL = 74; p.eL = 20; p.azL = 10; p.axR = 40; p.eR = 60; p.lean += 6; });
  prop.sword; fx.air('snow', {area: [10, 7, 10], centre: [0, 0, 0], n: 240, size: 1.1});
  sfx('L4:but', 'wind', {dur: 4.5, level: 1.2});
  cam('L4:but', {set: eve, on: [-0.7, 1.0, -1.4], h: 3.2, from: [44, 7], off: [0, -0.05], to: {h: 5.0, from: [30, 10]}, dur: 4.6, ease: 'out', cut: 'cut', hand: 0.2});

  // ---------------------------------------------------------------- two planes, then one
  const gold = set.sky({mood: 'golden', speed: 12, below: '#e7c9a0'});
  const a1 = prop.fighter(PLANE).at(-1.1, 0.2, 0.4).rot(0, 24, -4).bob(0.07, 0.4), a2 = prop.fighter(PLANE).at(1.7, 0.7, -2.0).rot(0, 24, -4).bob(0.07, 0.35).turn('L5:everything', [-34, 24, 12], 1.6, 'inOut').move('L5:everything+0.1', [6.5, 12, 6], 2.6, 'in'); fx.glow([3.5, 6, -6], {color: '#fff0c0', size: 12, from: 'L5'});
  sfx('L5', 'engine', {dur: 3, level: 0.7});
  cam('L5', {set: gold, on: [0.2, 0.9, -0.6], h: 6.8, from: [16, 4], to: {h: 7.8, from: [2, 8], on: [0.5, 1.5, -0.6]}, dur: 3.0, cut: 'flash'});
  const hon = set.field({mood: 'golden', trees: 6}); prop.fighter({...PLANE, engine: 'off'}).at(1.7, 0, -4.2).rot(0, -38, 0).size(1.05);
  const him = person({...HUD, hat: 'officer', hatColor: '#f2efe6', shirt: '#22304f', pants: '#22304f', scarf: null, medal: true}).at(-0.1, 0, 0).face(4).expr('neutral').do('L5:medal', 'salute', {expr: false});
  const md = prop.medal({ribbon: '#5fa8ea'}).at(0.5, 1.14, 0.7).size(0.62).pop('L5:medal').turn('L5:medal', [0, 360, 0], 0.9, 'out').bob(0.03, 0.6); fx.glow(md, {from: 'L5:medal', color: '#ffe08a', size: 1.5}); sfx('L5:medal', 'sparkle');
  stamp('L5:medal', 'MEDAL OF HONOR', {y: 0.105, size: 116, color: '#b8860b', rot: -3});
  cam('L5:he', {set: hon, on: [0.1, 1.15, 0], h: 3.3, from: [-14, 3], off: [0, -0.07], to: {h: 2.75, from: [4, 2]}, dur: 2.6, cut: 'zoom'});
};
