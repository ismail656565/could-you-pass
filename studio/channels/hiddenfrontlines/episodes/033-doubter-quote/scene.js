// HiddenFrontlines 033 – Audie Murphy: too short for the Marines, then the burning tank destroyer. Generic figures, no portraits, no gore.
const MUR = {build: 'adult', hat: 'soldier', hatColor: '#5d6648', hair: 'short', hairColor: '#8a5a2b', shirt: '#6b6e4e', pants: '#585a40', shoes: '#33291f', outfit: 'uniform', skin: 'light'};
const MATE = {...MUR, shirt: '#62664a', hatColor: '#555e42'};
const MARINE = {build: 'big', hat: 'officer', hatColor: '#f2f2f2', hair: 'short', shirt: '#1f2a44', pants: '#1f2a44', outfit: 'uniform', skin: 'tan', medal: true};
const ARMY = {build: 'adult', hat: 'officer', hatColor: '#5d6648', hair: 'short', shirt: '#6b6e4e', pants: '#585a40', outfit: 'uniform', skin: 'brown'};

export default ({set, person, prop, cam, fx, card, stamp, counter, sfx, shake}) => {
  // --- frame 0: the burning tank destroyer in the snow, a small figure from behind
  const snow = set.snow({mood: 'winter'});
  for (let i = 0; i < 9; i++) prop.tree({kind: 'pine'}).at(-6 + i * 1.5, 0, -7 - (i % 3)).size(1.4);
  const td = prop.tank({color: '#5f6a4a'}).at(0, 0, -1.2).rot(0, 25, 0);
  fx.fire([0.1, 1.2, -1.3], {size: 0.9, until: 'END'});
  fx.smoke(0, [0.1, 1.8, -1.3], {until: 'END', size: 0.8, rise: 1.4, spread: 0.6, color: '#3a3a3a', alpha: 0.5});
  fx.air('snow', {area: [10, 6, 8], centre: [0, 0, 0]});
  const mur = person(MUR).at(0.2, 0, 2.2).face('away').size(0.9);
  mur.walk('L1', [0.6, 0.4], {dur: 0.9}).do('L1:burning', 'climb', {dur: 0.9});
  card(0, 'TOO SHORT', {until: 'L2', y: 0.13, size: 150});
  sfx(0, 'boom', {level: 0.6}); shake(0.05, 0.6, 0.4);
  cam(0, {on: [0.1, 1.3, 0.3], h: 4.8, from: [12, 6], off: [0, -0.04], to: {h: 4.2, from: [4, 4]}, dur: 1.3});

  // --- the recruiting office: too short
  const off = set.office({mood: 'indoor'});
  const rec = person(MARINE).at(0.55, 0, -0.4).face(-60).expr('suspicious');
  const kid = person(MUR).at(-0.5, 0, 0.1).face(60).size(0.86).expr('worried').look(0, rec);
  rec.do('L0:too', 'no', {dur: 1.2}).look('L0:too', kid);
  prop.box(0.06, 2.6, 0.06, {color: '#ffd23f'}).at(-0.85, 0, -0.1);
  cam('L0:too', {set: off, on: [0, 1.4, -0.2], h: 3.1, from: [5, 4], off: [0, -0.06], to: {h: 2.7}, dur: 1.4, cut: 'flash'});
  // back to the tank: he climbs
  cam('L1', {set: snow, on: [0.4, 1.0, 0.6], h: 4.2, from: [28, 10], off: [0, -0.04], to: {h: 3.6, from: [18, 8]}, dur: 2.0, cut: 'whip'});

  // --- the Army takes him (1942)
  const off2 = set.office({mood: 'indoor'});
  const arm = person(ARMY).at(0.55, 0, -0.4).face(-60).expr('smile');
  const kid2 = person(MUR).at(-0.5, 0, 0.1).face(60).size(0.86).expr('happy').look('L2', arm);
  arm.do('L2:army', 'nod', {dur: 1.0});
  kid2.do('L2:took', 'salute', {dur: 1.4});
  card('L2:nineteen', '1942', {until: 'L3', y: 0.2, size: 150, style: 'plainYellow'});
  cam('L2', {set: off2, on: kid2, at: 'head', h: 1.9, from: [40, 3], off: [0, -0.06], to: {h: 2.6, on: [0, 1.4, -0.1], from: [8, 3]}, dur: 2.2, cut: 'zoom'});

  // --- January 1945: he sends his men back to the woods
  const fr = set.snow({mood: 'winter'});
  for (let i = 0; i < 10; i++) prop.tree({kind: 'pine'}).at(-5 + i * 1.1, 0, -4.5 - (i % 2) * 0.8).size(1.5);
  fx.air('snow', {area: [10, 6, 8], centre: [0, 0, 0]});
  const lead = person(MUR).at(0, 0, 0.6).face('camera').expr('determined');
  lead.do('L3:ordered', 'point', {dur: 1.6});
  const men = [-1.4, -0.7, 0.7, 1.4].map((x, i) => person(MATE).at(x, 0, -0.2).face('away').run(`L3:ordered+${(i * 0.1).toFixed(1)}`, [x * 0.8, -3.8], {dur: 2.2}));
  card('L3', 'JAN 1945 · FRANCE', {until: 'L4', y: 0.13, size: 100});
  cam('L3', {set: fr, on: lead, at: 'chest', h: 3.0, from: [15, 6], off: [0, -0.06], to: {h: 3.6, from: [0, 10]}, dur: 2.0, cut: 'flash'});
  cam('L3:he', {set: fr, on: [0, 1.0, -1.5], h: 5.0, from: [-30, 14], off: [0, -0.04], cut: 'zoom'});

  // --- on the burning vehicle: the machine gun, one hour
  const top = set.snow({mood: 'winter'});
  for (let i = 0; i < 8; i++) prop.tree({kind: 'pine'}).at(-6 + i * 1.7, 0, 5 + (i % 2)).size(1.4);
  const td2 = prop.tank({color: '#5f6a4a'}).at(0, 0, 0).rot(0, 180, 0);
  fx.fire([0.3, 1.3, 0.9], {size: 0.8, until: 'END'});
  fx.smoke(0, [0.3, 1.9, 0.9], {until: 'END', size: 0.7, rise: 1.4, spread: 0.5, color: '#3a3a3a', alpha: 0.5});
  fx.air('snow', {area: [10, 6, 8], centre: [0, 0, 0]});
  const gun = person(MUR).at(0, 1.62, 0.1).face('away').expr('determined');
  gun.do('L4', 'aim', {dur: 6});
  for (let i = 0; i < 14; i++) fx.burst(`L4:fired+${(i * 0.16).toFixed(2)}`, [0, 2.6, -0.9], {n: 6, color: ['#fff6c8', '#ffd35c'], glow: 1, speed: 2.4, size: 0.03, life: 0.3});
  counter('L4:hour', {from: 0, to: 60, dur: 1.4, y: 0.2, size: 140, style: 'plainYellow', fmt: (n) => Math.round(n) + ' MIN', until: 'L5'});
  sfx('L4:fired', 'drum', {dur: 1.6});
  cam('L4', {set: top, on: gun, at: 'chest', h: 2.6, from: [150, 12], off: [0, -0.06], to: {h: 2.2, from: [170, 8]}, dur: 1.8, cut: 'flash', shake: 0.06});
  cam('L4:hour', {set: top, on: [0, 1.6, 0], h: 5.0, from: [-35, 18], to: {h: 4.4}, dur: 2.0, cut: 'zoom'});
  cam('L4:wounded', {set: top, on: gun, at: 'head', h: 1.6, from: [200, 4], off: [0, -0.06], cut: 'smooth'});

  // --- counterattack + medal
  const ca = set.snow({mood: 'golden'});
  for (let i = 0; i < 8; i++) prop.tree({kind: 'pine'}).at(-6 + i * 1.7, 0, -6).size(1.4);
  const ld = person(MUR).at(0, 0, 0.8).face('away').do('L5', 'waveBoth', {dur: 1.2});
  [-1.2, -0.6, 0.6, 1.2].forEach((x, i) => person(MATE).at(x, 0, 2.0 + (i % 2) * 0.4).face('away').walk(`L5+${(0.3 + i * 0.1).toFixed(1)}`, [x, -1.5], {dur: 2.5}));
  cam('L5', {set: ca, on: [0, 1.0, 0.6], h: 4.4, from: [15, 12], off: [0, -0.04], to: {h: 4.8, from: [5, 14]}, dur: 2.0, cut: 'flash'});
  const md = set.studio('#1a1f2e');
  const medal = prop.medal({}).at(0, 0.9, 0).size(1.3);
  medal.mod((t, o) => { o.r[1] += Math.sin(t * 1.2) * 18; });
  fx.glow([0, 1.3, -0.2], {color: '#ffe08a', size: 2.0, pulse: 0.2});
  stamp('L5:decorated', 'MOST DECORATED', {color: '#ffd23f', until: 'END'});
  cam('L5:most', {set: md, on: [0, 1.3, 0], h: 2.6, from: [-12, 6], to: {h: 2.1}, dur: 2.0, cut: 'zoom'});
};
