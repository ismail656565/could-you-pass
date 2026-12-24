// HiddenFrontlines 034 – Jack Lucas, Iwo Jima 1945. Generic figures, back views, no injuries shown.
const MAR = {build: 'adult', hat: 'soldier', hatColor: '#5d6b45', hair: 'short', hairColor: '#5a3d26', shirt: '#6f7a4f', pants: '#5d6640', shoes: '#33291f', outfit: 'uniform', skin: 'light', backpack: true};
const ASH = '#2b2826';

export default ({set, person, prop, cam, fx, card, stamp, sfx, shake, cue}) => {
  // ---------------------------------------------------------------- the trench, frame 0: two grenades in the air
  const pit = set.battlefield({mood: 'storm', ground: ASH, smoke: true});
  prop.mountain({h: 9, r: 9, color: '#3d3733'}).at(-8, 0, -30);
  for (const [x, z, r] of [[-1.6, -1.3, 20], [1.7, -1.4, -18], [0, -2.1, 0]]) prop.sandbags({n: 5, rows: 2}).at(x, 0, z).rot(0, r, 0);
  const G1 = [0.3, 0, 1.2], G2 = [-0.3, 0, 1.35];
  const g1 = prop.grenade().size(1.6).at(0.5, 0.6, 1.1).arc(0, G1, {h: 0.3, dur: 0.55, spin: [300, 80, 0]});
  const g2 = prop.grenade().size(1.6).at(-0.55, 0.8, 1.2).arc(0, G2, {h: 0.3, dur: 0.75, spin: [-260, 0, 120]});
  sfx(0.55, 'thud', {level: 0.6}); sfx(0.75, 'thud', {level: 0.6}); sfx(0, 'wind', {dur: 8, level: 0.7});
  const hero = person(MAR).at(0, 0, -0.15).face('away').expr('shock').face('L0.end', 'camera').run('L1', [0, 1.0], {dur: 0.35}).do('L1+0.35', 'crouch', {until: 'L4'}).expr('L1', 'determined');
  const pals = [[-1.1, -0.9], [1.0, -1.0], [0.4, -1.5]].map(([x, z], i) => person({...MAR, skin: ['tan', 'brown', 'fair'][i], backpack: false}).at(x, 0, z).face(i ? -150 : 150).do(0, 'crouch').expr('scared'));
  cam(0, {on: [0, 0.6, 0.9], h: 3.0, from: [6, 16], off: [0, -0.02], to: {h: 2.6, from: [-4, 12]}, dur: 1.8, shake: 0.08});
  card(0, 'BOTH GRENADES', {until: 'L1.end', y: 0.13, size: 150});
  cam('L1', {set: pit, on: [0, 0.5, 0.9], h: 3.6, from: [-70, 14], to: {h: 3.0, from: [-60, 12]}, dur: 1.6, cut: 'whip', shake: 0.1});
  sfx('L1', 'swish');

  // ---------------------------------------------------------------- Iwo Jima, 1945
  const wide = set.battlefield({mood: 'storm', ground: ASH});
  prop.mountain({h: 12, r: 11, color: '#3d3733'}).at(-6, 0, -26);
  [-3, -1.5, 0.5, 2.2].forEach((x, i) => person({...MAR, skin: ['tan', 'light', 'brown', 'fair'][i]}).at(x, 0, -4 - (i % 2)).face(-170).walk('L2', [x - 0.3, -7 - (i % 2)], {dur: 3}));
  card('L2', 'IWO JIMA, 1945', {until: 'L2:private-0.05', y: 0.13, size: 150});
  cam('L2', {set: wide, on: [-2, 2.5, -14], h: 12, from: [6, 6], to: {h: 9, from: [-6, 8]}, dur: 2.4, cut: 'flash'});
  cam('L2:private', {set: pit, on: hero, at: 'body', h: 2.6, from: [25, 10], off: [0, -0.05], to: {h: 2.2, from: [15, 12]}, dur: 1.6, cut: 'zoom'});
  cam('L2:pulled', {set: pit, on: [0, 0.4, 1.1], h: 1.8, from: [-50, 15], to: {h: 2.2}, dur: 1.2, cut: 'cut'});

  // ---------------------------------------------------------------- the blasts (dust only)
  const B = cue('L3:blasts');
  fx.dust(B, [0, 0.1, 1.2], {size: 0.9}); fx.smoke(B, [0, 0.1, 1.2], {until: B + 0.8, rate: 30, size: 0.6, rise: 1.4, spread: 0.8, life: 1.4, color: '#3a3532', alpha: 0.6});
  fx.burst(B, [0, 0.1, 1.2], {n: 40, color: [ASH, '#4a4440'], shape: 'chip', size: 0.08, speed: 4, up: 3, grav: 9, life: 1});
  fx.flash(B); shake(B, 1.0, 0.7); sfx(B, 'boom'); sfx(B + 0.15, 'boom', {level: 0.7});
  g1.hide('L1+0.4'); g2.hide('L1+0.4');
  cam('L3', {set: pit, on: [0, 0.4, 0.5], h: 4.6, from: [30, 22], to: {h: 5.2, from: [40, 26]}, dur: 1.4, cut: 'cut', shake: 0.15});
  pals.forEach((p) => p.expr('L3:friends', 'sad').look('L3:friends', hero));
  cam('L3:friends', {set: pit, on: [0, 0.4, 0.3], h: 5.0, from: [0, 50], off: [0, -0.03], to: {h: 4.4}, dur: 1.2, cut: 'zoom'});
  hero.expr('L3:alive', 'worried');
  cam('L3:but', {set: pit, on: hero, at: 'head', h: 1.6, from: [15, 10], off: [0, -0.05], to: {h: 1.3}, dur: 1.4, cut: 'cut'});
  stamp('L3:alive', 'HE LIVED', {size: 120, color: '#2e7d32', until: 'L4-0.05', rot: -4});

  // ---------------------------------------------------------------- joined at fourteen
  const off = set.office({mood: 'indoor'});
  prop.desk({}).at(0, 0, -0.6);
  const kid = person({build: 'kid', hair: 'short', hairColor: '#5a3d26', shirt: '#d8c9a8', pants: '#4a4a52', skin: 'light'}).at(0, 0, 0.3).face('away').do('L4:joined', 'write', {until: 'L5'});
  prop.paper('AGE: 17').at(0, 0.82, -0.45).rot(-90, 0, 180).size(1.3);
  prop.sign('MARINES').at(1.2, 1.7, -2.4);
  card('L4', 'JUST 17', {until: 'L4:joined-0.05', y: 0.13, size: 170, style: 'yellow'});
  cam('L4', {set: off, on: kid, at: 'body', h: 3.0, from: [-25, 10], off: [0, -0.06], to: {h: 2.6}, dur: 1.4, cut: 'flash'});
  card('L4:joined', 'JOINED AT 14', {until: 'L5-0.05', y: 0.13, size: 150});
  cam('L4:lying', {set: off, on: [0, 0.85, -0.45], h: 1.4, from: [160, 45], to: {h: 1.2}, dur: 1.2, cut: 'zoom'});

  // ---------------------------------------------------------------- the medal
  const hon = set.field({mood: 'golden', trees: 6});
  const him = person({...MAR, hat: 'officer', hatColor: '#f2efe6', shirt: '#22304f', pants: '#22304f', backpack: false, medal: true}).at(0, 0, 0).face(4).expr('neutral').do('L5:medal', 'salute', {expr: false});
  const md = prop.medal({ribbon: '#5fa8ea'}).at(0.55, 1.14, 0.7).size(0.62).pop('L5:medal').turn('L5:medal', [0, 360, 0], 0.9, 'out').bob(0.03, 0.6);
  fx.glow(md, {from: 'L5:medal', color: '#ffe08a', size: 1.5}); sfx('L5:medal', 'sparkle');
  stamp('L5:medal', 'MEDAL OF HONOR', {y: 0.105, size: 116, color: '#b8860b', rot: -3});
  cam('L5:medal', {set: hon, on: md, h: 1.4, from: [10, 6], to: {h: 1.9}, dur: 1.3, cut: 'zoom'});
  cam('L5', {set: hon, on: [0.1, 1.15, 0], h: 3.3, from: [-14, 3], off: [0, -0.07], to: {h: 2.75, from: [4, 2]}, dur: 2.6, cut: 'zoom'});
};
