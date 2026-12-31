// HiddenFrontlines 040 – USS Samuel B. Roberts (DE-413) off Samar, 25 Oct 1944, and its wreck found in 2022. Generic models, no portraits, no injuries.
export default ({set, prop, obj, mesh, g, mat, flat, cam, fx, card, stamp, counter, sfx, shake, cue}) => {
  // --- frame 0: tiny escort already charging, giants on the horizon, shells splashing
  const sea = set.sea({mood: 'storm', wave: 0.34, clouds: true});
  const de = prop.ship({color: '#7f8c99', L: 6}).at(0, 0, 0).rot(0, 180, 0).size(0.7);
  de.mod((t, o) => { o.p[2] -= t * 1.6; o.r[2] += 3 * Math.sin(t * 1.7); o.p[1] += 0.06 * Math.sin(t * 2.3); });
  const fleet = [[-10, -22, 2.4], [-2, -26, 2.9], [7, -23, 2.6], [15, -27, 2.3]].map(([x, z, s]) => prop.ship({color: '#3e4651', L: 11}).at(x, 0, z).rot(0, 15, 0).size(s));
  for (let i = 0; i < 12; i++) fx.splash(i * 0.5, [(i % 3 - 1) * 3, 0.1, -4 + (i % 2) * 4 - i * 0.4], {size: 1.8, color: '#e8f6ff'});
  for (let i = 0; i < 8; i++) fx.burst(0.2 + i * 0.6, [-9 + i * 3.5, 4, -24], {n: 8, color: ['#ffe9a6', '#ff9a3c'], glow: 1, speed: 2, size: 0.3, life: 0.4});
  fx.smoke(0, [0, 1.8, 0.5], {until: 'L2', rate: 10, size: 0.35, rise: 1.6, spread: 0.3, wind: [0, 0.4, 3], life: 1.6, color: '#2f2d33', alpha: 0.7});
  sfx(0, 'boom', {level: 0.7}); sfx(0.8, 'boom', {level: 0.5}); sfx('L1', 'engine', {dur: 2.4, level: 1.1});
  card(0, 'TINY vs. GIANTS', {until: 'L2', y: 0.13, size: 140});
  cam(0, {set: sea, on: [0, 2.5, -8], h: 11, from: [12, 10], to: {h: 9.5, from: [4, 9]}, dur: 1.8, off: [0, -0.04], shake: 0.08});
  cam('L0:fleet', {set: sea, on: [2, 4, -22], h: 16, from: [10, 5], to: {h: 14}, cut: 'zoom', shake: 0.06});
  cam('L1', {set: sea, on: de, h: 5, from: [-60, 8], to: {h: 4.2, from: [-40, 6]}, cut: 'whip', shake: 0.14});

  // --- protecting the ships behind her
  const mid = set.sea({mood: 'storm', wave: 0.3, clouds: true});
  const flatTop = (x, z) => obj([mesh(g.box(2.2, 1.0, 9, 0.1), mat('#8d969e'), {at: [0, 0.5, 0]}), mesh(g.box(2.6, 0.12, 9.6, 0.02), mat('#a88a5e'), {at: [0, 1.05, 0]}), mesh(g.box(0.4, 0.8, 1.2, 0.05), mat('#6d7680'), {at: [1.1, 1.5, 0.8]})]).at(x, 0, z);
  [flatTop(-5, 7), flatTop(3, 10)].forEach((c, i) => c.mod((t, o) => { o.p[2] += t * 0.3; o.r[2] += 2 * Math.sin(t * 1.3 + i); }));
  const de2 = prop.ship({color: '#7f8c99', L: 6}).at(0, 0, -1).rot(0, 180, 0).size(0.7);
  de2.mod((t, o) => { o.p[2] -= t * 1.8; o.r[2] += 3 * Math.sin(t * 1.7); });
  card('L2', 'OCT 1944', {until: 'L2:samuel-0.05', y: 0.13, size: 140, style: 'white'});
  card('L2:samuel', 'SAMMY B', {until: 'L3-0.05', y: 0.13, size: 160, style: 'yellow'});
  cam('L2', {set: mid, on: [-1, 1, 6], h: 11, from: [200, 18], to: {h: 9.5, from: [190, 14]}, cut: 'flash', dur: cue('L2:samuel') - cue('L2')});
  cam('L2:samuel', {set: mid, on: de2, h: 4.5, from: [150, 10], to: {h: 4, from: [140, 8]}, cut: 'zoom'});

  // --- she fights far bigger ships; a battleship shell sinks her
  const fight = set.sea({mood: 'storm', wave: 0.3, clouds: true});
  const de3 = prop.ship({color: '#7f8c99', L: 6}).at(0, 0, 0).rot(0, 160, 0).size(0.7);
  de3.mod((t, o) => { o.r[2] += 3 * Math.sin(t * 1.7); });
  const bb = prop.ship({color: '#363d47', L: 12}).at(7, 0, -30).rot(0, 80, 0).size(3.2);
  for (let i = 0; i < 6; i++) fx.burst(cue('L3') + 0.2 + i * 0.4, [0, 1.9, 0.6], {n: 10, color: ['#fff3b0', '#ffb347'], glow: 1, speed: 3, size: 0.12, life: 0.35});
  for (let i = 0; i < 6; i++) fx.splash(cue('L3') + 0.3 + i * 0.4, [(i % 2 ? 2.5 : -2.5), 0.1, -1 + i], {size: 1.6, color: '#e8f6ff'});
  fx.explode('L3:shell', [0.3, 1.2, 0], {size: 2.2}); shake('L3:shell', 0.5, 0.6);
  fx.smoke('L3:shell', [0, 1.6, 0], {until: 'L4', rate: 16, size: 1.0, rise: 1.6, spread: 0.6, life: 2, color: '#3a3640', alpha: 0.7});
  de3.turn('L3:sank', [12, 160, 14], 2.6, 'in').move('L3:sank', [0, -2.4, 0], 3.0, 'in');
  card('L3:far', 'FAR BIGGER', {until: 'L3:shell-0.05', y: 0.13, size: 150, style: 'red'});
  cam('L3', {set: fight, on: [3, 3, -14], h: 17, from: [15, 8], to: {h: 15, from: [8, 6]}, cut: 'zoom', dur: cue('L3:shell') - cue('L3')});
  cam('L3:shell', {set: fight, on: de3, h: 6, from: [30, 6], to: {h: 7, from: [20, 4]}, cut: 'flash'});

  // --- 89 of 224 lost: quiet dusk sea
  const dusk = set.sea({mood: 'sunset', wave: 0.22, clouds: true});
  fx.glow([0, 0.4, -4], {color: '#ffe08a', size: 2.4, alpha: 0.35});
  counter('L4', {from: 0, to: 89, dur: 1.4, fmt: (v) => Math.round(v) + ' of 224', until: 'L5', y: 0.26});
  card('L4', 'LOST', {until: 'L5', y: 0.13, size: 160, style: 'white'});
  cam('L4', {set: dusk, on: [0, 1, -4], h: 8, from: [0, 6], to: {h: 7, from: [6, 5]}, cut: 'smooth'});

  // --- down to the wreck, almost 7 km
  const deep = set.underwater({mood: 'underwater'});
  deep.dim('L5', 0.85, 2.5);
  const wreck = prop.ship({color: '#5d6b6a', L: 8}).at(0, -0.4, 0).rot(10, 90, 6);
  const num = prop.text('413', {w: 1.2, fg: '#f2f2ea'}).at(2.7, 0.15, 0.9);
  const sub = obj([mesh(g.ball(), mat('#e8eef2'), {size: [0.8, 0.65, 1.3]}), mesh(g.ball(), mat('#2b3d48', {glow: 0.2}), {at: [0, 0.1, 0.55], size: 0.35}), mesh(g.box(0.95, 0.15, 0.25, 0.03), mat('#ffb21f'), {at: [0, 0.4, -0.2]})]).at(6, 10, 8).move('L5', [5.0, 2.8, -1.0], 4.5, 'out');
  fx.glow([3.2, 1.2, 2.2], {color: '#fff6d8', size: 4, from: 'L5:found'});
  counter('L5:almost', {from: 0, to: 6865, dur: 1.8, fmt: (v) => Math.round(v) + ' m', until: 'L6', y: 0.26});
  card('L5:almost', 'ALMOST 7 KM', {until: 'L6', y: 0.13, size: 150});
  sfx('L5', 'wind', {dur: 3, level: 0.6});
  cam('L5', {set: deep, on: sub, h: 5, from: [20, -6], follow: true, to: {h: 9, from: [10, -12]}, cut: 'flash', dur: cue('L5:found') - cue('L5')});
  cam('L5:found', {set: deep, on: [1, 1, 0], h: 9, from: [25, 18], to: {h: 7.5, from: [15, 12]}, cut: 'smooth'});
  stamp('L6', 'DEEPEST EVER', {color: '#f2c14e'});
  sfx('L6', 'ding');
  cam('L6', {set: deep, on: num, h: 3.2, from: [8, 6], to: {h: 2.4}, cut: 'zoom', dur: 1.5});
  cam('L6+1.5', {set: deep, on: [1, 1, 0], h: 8, from: [-20, 14], to: {h: 9.5, from: [-30, 16]}, cut: 'smooth'});
};
