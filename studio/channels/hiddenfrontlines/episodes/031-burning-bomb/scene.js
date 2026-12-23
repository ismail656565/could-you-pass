// HiddenFrontlines 031 – Red Erwin. Generic figures, no portrait, no injuries shown.
const MAN = {build: 'adult', hat: 'pilot', hatColor: '#6b4427', hair: 'short', hairColor: '#8a4a24', shirt: '#7b6a45', pants: '#5c5338', shoes: '#33291f', outfit: 'uniform', skin: 'light', scarf: '#d9c8a0'};
const PILOT = {...MAN, hatColor: '#4f3a28', scarf: null, shirt: '#6f7350'};

export default ({set, person, prop, cam, fx, card, stamp, sfx, shake, T, wob}) => {
  // --- inside the bomber: the signal bomb burns on the floor
  const hull = set.fuselage({mood: 'indoor', color: '#8d9c93', end: '#ffe2ae'});
  const can = prop.canister().at(-0.05, 0.06, 0.42).rot(0, 24, 90).size(1.05);
  fx.fire([-0.42, 0.12, 0.42], {size: 0.36, smoke: false, until: 'L1:picked+0.5'});
  fx.smoke(0, [-0.3, 0.5, 0.0], {until: 'L2', rate: 13, size: 0.55, rise: 1.0, spread: 0.6, life: 1.7, color: '#efe9e2', alpha: 0.4});
  for (let i = 0; i < 9; i++) fx.burst(i * 0.42, [-0.4, 0.2, 0.42], {n: 10, color: ['#fff6c8', '#ffd35c'], glow: 1, speed: 3.0, up: 2.4, size: 0.026, life: 0.7});
  const red = person(MAN).at(0.12, 0, -0.75).expr('shock').look(0, can);
  red.do(0, 'shock').do('L0:inside', 'tremble', {expr: false}).walk('L1', [0.05, -0.2], {dur: 0.5}).expr('L1', 'determined').do('L1:picked', 'pickup', {dur: 0.9, keep: true}).do('L1:with', 'carry', {expr: false}).expr('L1:bare', 'pain');
  const mate = person(PILOT).at(-0.72, 0, -3.2).do(0, 'panic').look(0, can);
  can.held('L1:picked+0.45', red, 'R', {at: [0.13, 0.0, 0.16], rot: [0, 0, 90]});
  fx.fire(can, {size: 0.24, smoke: false, from: 'L1:picked+0.5', until: 'L2'}); fx.glow(can, {color: '#ffd98a', size: 1.1, pulse: 0.3, from: 'L1:picked+0.5'});
  sfx(0, 'boom', {level: 0.7}); sfx('L1:picked', 'zap'); shake(0.02, 0.8, 0.5);
  cam(0, {on: [-0.08, 0.92, -0.1], h: 3.3, off: [0, -0.08], from: [15, 9], shake: 0.1, to: {h: 2.9, from: [5, 8]}, dur: 1.2});
  cam('L0:inside', {on: [-0.3, 0.28, 0.42], h: 1.3, from: [-24, 14], to: {h: 1.05, from: [-10, 10]}, shake: 0.12, cut: 'zoom'});
  cam('L1:he', {on: red, at: 'chest', h: 2.7, off: [0, -0.06], from: [16, 7], to: {h: 2.3, from: [8, 4]}, shake: 0.1, dur: 1.4});
  cam('L1:with', {on: can, h: 1.1, from: [-14, 18], to: {h: 1.75, on: red, at: 'head', off: [0, -0.08], from: [6, 3]}, dur: 1.3, ease: 'inOut', shake: 0.1});
  card(0, 'BARE HANDS', {until: 'L1.end', y: 0.13, size: 150});

  // --- outside: the bomber dives, trailing smoke
  const air = set.sky({mood: 'storm', speed: 30, sky: ['#35567c', '#7d9bb6', '#d2dee6'], below: '#4a7694'});
  const ship = prop.bomber({color: '#d3dce3'}).at(0, 0, 0).rot(20, 24, 16).turn('L2', [52, 30, 24], 2.8, 'inOut');
  ship.shake('L2', 30, 0.06);
  fx.smoke('L2', [0.1, 1.6, 0.6], {until: 'L3', rate: 34, size: 0.95, rise: 2.4, spread: 0.7, wind: [-1.6, 2.0, -5], life: 1.6, color: '#3a3640', alpha: 0.85});
  sfx('L2', 'engine', {dur: 4.2, level: 1.2}); sfx('L2:diving', 'riser', {dur: 1.0}); sfx('L2', 'wind', {dur: 4});
  cam('L2', {set: air, on: [0, 0.8, 0], h: 12.5, from: [12, 16], to: {h: 9.8, from: [-6, 20]}, roll: 6, shake: 0.12, cut: 'whip', hand: 1, dur: 2.4});
  cam('L2:pilot', {set: air, on: [0.4, 0.9, 1.6], h: 6.2, from: [52, 12], to: {h: 5.2, from: [38, 18]}, roll: -5, shake: 0.14, cut: 'zoom', hand: 1});
  cam('L2:bomber', {set: air, on: [0, 0.4, 0], h: 11, from: [-22, 34], to: {h: 8.6, from: [-34, 46]}, roll: 10, shake: 0.16, hand: 1});

  // --- blinded, forward through the smoke to the light of the cockpit (camera = cockpit, looking back)
  const dark = set.fuselage({mood: 'indoor', color: '#7c8a82', end: '#3a3440', fog: ['#b9b2a8', 2.2, 12]});
  const w = person(MAN).at(0, 0, -4.2).walk('L3', [0, 0.2], {dur: 3.3}).expr('pain').poseMod((t, p) => { p.axL = 78 + 9 * wob(t * 2, 3); p.azL = 40; p.eL = 14; p.axR = 60; p.eR = 44; p.azR = 4; p.side += 7 * Math.sin(t * 5); p.lean = 13; });
  const can2 = prop.canister().held(0, w, 'R', {at: [0.05, 0, 0.12], rot: [0, 0, 90]});
  fx.fire(can2, {size: 0.24, smoke: false}); fx.glow(can2, {color: '#ffd98a', size: 1.9, pulse: 0.25});
  fx.smoke('L3-1.5', [0, 0.3, -3.4], {until: 'L4', rate: 14, size: 0.9, rise: 0.5, spread: 2.2, life: 2.8, color: '#e2dbd1', alpha: 0.3});
  sfx('L3', 'heartbeat'); sfx('L3+0.9', 'heartbeat'); sfx('L3+1.8', 'heartbeat');
  cam('L3', {set: dark, on: w, at: 'chest', h: 3.1, from: [-9, 5], to: {h: 2.1, from: [8, 3]}, shake: 0.12, roll: 3, cut: 'cut', follow: true});

  // --- out of the cockpit window
  const out = set.sky({mood: 'storm', speed: 26, sky: ['#35567c', '#7d9bb6', '#d2dee6'], below: '#4a7694'});
  const b2 = prop.bomber({color: '#d3dce3'}).at(0, 0, 0).rot(10, 0, 0); b2.shake('L4', 9, 0.03);
  const c3 = prop.canister().size(1.5).show('L4:threw').at(0.5, 1.45, 2.2).arc('L4:threw', [4.1, 1.3, 7.6], {h: 0.7, dur: 1.15, spin: [700, 200, 300], sound: 'whoosh', e: 'in'});
  fx.fire(c3, {size: 0.3, smoke: false, from: 'L4:threw', light: false}); fx.glow(c3, {color: '#ffd98a', size: 2.6, from: 'L4:threw'}); fx.trail(c3, {from: 'L4:threw', until: 'L4:threw+1.5', color: '#ffe9a6', size: 0.22, len: 0.45});
  fx.smoke('L4', [0.45, 1.4, 2.0], {until: 'L5', rate: 26, size: 0.5, rise: 0.7, spread: 0.35, wind: [1.6, 0.6, -5], life: 1.2, color: '#4a454c', alpha: 0.8});
  shake('L4:threw', 0.6, 0.5); sfx('L4:threw', 'boom', {level: 0.35}); sfx('L4', 'engine', {dur: 2.4, level: 0.8});
  cam('L4', {set: out, on: [0.3, 1.3, 2.0], h: 4.4, from: [34, 12], to: {h: 4.8, from: [32, 12]}, shake: 0.1, cut: 'whip', follow: false});

  // --- 300 feet
  const low = set.sea({mood: 'golden', wave: 0.32, clouds: true});
  const b3 = prop.bomber({color: '#d8dee4'}).at(-0.5, 8.5, -16).rot(30, 18, -6).size(1.1);
  b3.move('L5', [0.2, 1.9, -3.5], 1.7, 'out').turn('L5', [-9, 22, -10], 2.0, 'inOut').move('L5+1.75', [1.6, 6.8, 7], 3.6, 'in');
  fx.splash('L5:pulled+0.25', [0.1, 0.1, -3], {size: 1.5, color: '#dff4ff'}); fx.speed('L5:pulled', 0.7); shake('L5:pulled+0.1', 0.7, 0.6);
  sfx('L5', 'engine', {dur: 4, level: 1.3});
  card('L5:three', '300 FEET', {until: 'L6-0.1', y: 0.14, size: 170});
  cam('L5', {set: low, on: b3, h: 12.5, from: [16, 3], follow: true, to: {h: 10.5, from: [2, 1]}, cut: 'flash', dur: 1.9});
  cam('L5:just', {set: low, on: b3, h: 9.5, from: [-46, -3], follow: true, to: {h: 8.6, from: [-26, 2]}, cut: 'zoom', dur: 1.8, shake: 0.08});

  // --- the medal
  const dawn = set.field({mood: 'golden', trees: 0});
  prop.bomber({color: '#c4ced6'}).at(1.2, 0, -7.5).rot(0, -34, 0).size(1.05);
  const hero = person({...MAN, hat: null, scarf: null, medal: true, outfit: 'uniform'}).at(0, 0, 0).face(4).expr('smile').do('L6:received', 'salute', {expr: false});
  const crew = [-1.15, 1.15].map((x, i) => person({...PILOT, skin: ['tan', 'fair'][i]}).at(x, 0, -0.9).expr('smile').do('L6:crew', 'cheer', {dur: 1.4}));
  const med = prop.medal().at(0.5, 1.14, 0.7).size(0.62).pop('L6:medal').turn('L6:medal', [0, 360, 0], 0.9, 'out').bob(0.03, 0.6); fx.glow(med, {from: 'L6:medal', color: '#ffe08a', size: 1.5}); sfx('L6:medal', 'sparkle');
  stamp('L6:crew', 'CREW SAVED', {y: 0.15, until: 'L6:he-0.1', color: '#1f8a4c'});
  cam('L6', {set: dawn, on: [0, 0.95, 0], h: 3.0, from: [-12, 4], to: {h: 2.6, from: [4, 3]}, cut: 'flash', dur: 2.6});
  cam('L6:within', {set: dawn, on: [0.2, 1.3, 0], h: 2.6, from: [8, 2], to: {h: 2.35, from: [-3, 1]}, off: [0, -0.04], cut: 'smooth'});
};
