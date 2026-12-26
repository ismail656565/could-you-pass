// HiddenFrontlines 036 – USS Johnston at Samar and its wreck. Generic models, no portraits, no injuries shown.
export default ({set, person, prop, obj, mesh, g, mat, flat, cam, fx, card, stamp, counter, sfx, shake, cue}) => {
  // --- the sea: tiny destroyer vs. a fleet on the horizon
  const sea = set.sea({mood: 'storm', wave: 0.34, clouds: true});
  const dd = prop.ship({color: '#7f8c99', L: 7}).at(0, 0, 0).rot(0, 120, 0).size(0.8);
  dd.turn(0, [0, 180, 0], 1.6, 'inOut').move('L1', [0, 0, -7], 2.2, 'in');
  dd.mod((t, o) => { o.r[2] += 3 * Math.sin(t * 1.7); o.p[1] += 0.06 * Math.sin(t * 2.3); });
  const fleet = [[-9, -19, 1.9], [-1, -23, 2.3], [7, -20, 2.1], [15, -24, 1.9], [22, -21, 1.8]].map(([x, z, s]) => prop.ship({color: '#3e4651', L: 10}).at(x, 0, z).rot(0, 20, 0).size(s));
  for (let i = 0; i < 10; i++) fx.splash(i * 0.55, [(i % 3 - 1) * 3.2, 0.1, -3 + (i % 2) * 5], {size: 1.6, color: '#e8f6ff'});
  for (let i = 0; i < 6; i++) fx.burst(0.3 + i * 0.7, [-8 + i * 5, 3, -20], {n: 8, color: ['#ffe9a6', '#ff9a3c'], glow: 1, speed: 2, size: 0.25, life: 0.4});
  fx.smoke(0, [0, 2.2, 0.5], {until: 'L2', rate: 10, size: 0.35, rise: 1.6, spread: 0.3, wind: [0, 0.4, -3], life: 1.6, color: '#2f2d33', alpha: 0.7});
  sfx(0, 'boom', {level: 0.6}); sfx(0.9, 'boom', {level: 0.4}); sfx('L1', 'engine', {dur: 2.4, level: 1.2}); sfx('L1', 'riser', {dur: 1.2});
  cam(0, {set: sea, on: [0, 2, -5], h: 10, from: [10, 12], off: [0, -0.04], to: {h: 9, from: [3, 10]}, dur: 2.4, shake: 0.08});
  cam('L0:entire', {set: sea, on: [4, 3, -21], h: 16, from: [170, 4], to: {h: 18}, cut: 'zoom', shake: 0.06});
  cam('L1', {set: sea, on: [0, 1, -4], h: 8, from: [-70, 10], to: {h: 7, from: [-55, 8]}, cut: 'whip', shake: 0.14, dur: 2});
  card(0, 'ONE vs. A FLEET', {until: 'L2', y: 0.13, size: 140});

  // --- carriers behind, giants in front
  const mid = set.sea({mood: 'storm', wave: 0.3, clouds: true});
  const flatTop = (x, z) => obj([mesh(g.box(2.2, 1.0, 9, 0.1), mat('#8d969e'), {at: [0, 0.5, 0]}), mesh(g.box(2.6, 0.12, 9.6, 0.02), mat('#a88a5e'), {at: [0, 1.05, 0]}), mesh(g.box(0.4, 0.8, 1.2, 0.05), mat('#6d7680'), {at: [1.1, 1.5, 0.8]})]).at(x, 0, z);
  const cv = [flatTop(-5, 6), flatTop(3, 9)];
  cv.forEach((c, i) => c.mod((t, o) => { o.p[2] += t * 0.3; o.r[2] += 2 * Math.sin(t * 1.3 + i); }));
  const dd2 = prop.ship({color: '#7f8c99', L: 7}).at(0, 0, -2).rot(0, 180, 0).size(0.8);
  dd2.mod((t, o) => { o.p[2] -= t * 2.2; o.r[2] += 3 * Math.sin(t * 1.7); });
  const bigs = [[-7, -26], [4, -30], [13, -24]].map(([x, z]) => prop.ship({color: '#363d47', L: 12}).at(x, 0, z).rot(0, 10, 0).size(3.2));
  for (let i = 0; i < 8; i++) fx.splash(cue('L2') + i * 0.45, [-4 + (i * 2.3) % 9, 0.1, -6 - (i % 3) * 3], {size: 1.8, color: '#e8f6ff'});
  label('L2', 'CARRIERS', cv[1], {until: 'L2:in'});
  cam('L2', {set: mid, on: [-1, 1, 6], h: 10, from: [200, 18], to: {h: 9, from: [190, 14]}, cut: 'flash'});
  cam('L2:in', {set: mid, on: [3, 5, -27], h: 20, from: [178, 6], to: {h: 16, from: [172, 4]}, cut: 'whip', shake: 0.08});
  function label(c, t, o, opt) { return null; }

  // --- torpedoes and the hit
  const fight = set.sea({mood: 'storm', wave: 0.3, clouds: true});
  const dd3 = prop.ship({color: '#7f8c99', L: 7}).at(0, 0, 0).rot(0, 160, 0).size(0.8);
  dd3.mod((t, o) => { o.r[2] += 3 * Math.sin(t * 1.7); });
  const cru = prop.ship({color: '#363d47', L: 11}).at(6, 0, -30).rot(0, 80, 0).size(2.6);
  const torps = [-0.4, 0, 0.4].map((dx) => obj([mesh(g.cap(0.12, 1.2, 10), mat('#c9d1d8'), {rot: [90, 0, 0]})]).at(dx, 0.15, -1).show('L3').move('L3', [6 + dx * 4, 0.15, -29], 2.4, 'lin'));
  torps.forEach((tp) => { fx.trail(tp, {from: 'L3', until: 'L3:hit', color: '#ffffff', size: 0.25, len: 1.2}); tp.hide('L3:hit'); });
  fx.explode('L3:hit', [6, 2, -29], {size: 5}); fx.smoke('L3:hit', [6, 3, -29], {until: 'L4', rate: 20, size: 2.4, rise: 2, spread: 1.5, life: 2, color: '#2c2a30', alpha: 0.8});
  for (let i = 0; i < 6; i++) fx.burst(cue('L3:kept') + i * 0.4, [0, 2.2, 0.8], {n: 10, color: ['#fff3b0', '#ffb347'], glow: 1, speed: 3, size: 0.12, life: 0.35});
  for (let i = 0; i < 6; i++) fx.splash(cue('L3:kept') + 0.2 + i * 0.4, [(i % 2 ? 2.5 : -2.5), 0.1, -1 + i], {size: 1.6, color: '#e8f6ff'});
  shake('L3:hit', 0.5, 0.6); sfx('L3:kept', 'boom', {level: 0.5});
  cam('L3', {set: fight, on: [0, 1, -2], h: 5, from: [175, 10], to: {h: 7, from: [178, 14]}, cut: 'zoom'});
  cam('L3:hit', {set: fight, on: [6, 3, -29], h: 13, from: [160, 6], to: {h: 11}, cut: 'flash', shake: 0.1});
  cam('L3:kept', {set: fight, on: dd3, h: 5.5, from: [-30, 8], to: {h: 4.8, from: [-14, 6]}, cut: 'whip', shake: 0.1});
  stamp('L3:hit+0.2', 'HIT', {color: '#d63a2f', until: 'L3:kept-0.1'});

  // --- it sinks; the medal
  const dusk = set.sea({mood: 'sunset', wave: 0.22, clouds: true});
  const dd4 = prop.ship({color: '#6f7a86', L: 7}).at(0, 0, 0).rot(0, 120, 0).size(0.8);
  dd4.turn('L4', [12, 120, 14], 2.6, 'in').move('L4+0.6', [0, -2.6, 0], 2.8, 'in');
  fx.smoke('L4', [0, 1.6, 0], {until: 'L4:its', rate: 16, size: 1.0, rise: 1.6, spread: 0.6, life: 2, color: '#3a3640', alpha: 0.7});
  const med = prop.medal().size(0.001).at(0, 1.6, 6).grow('L4:its', 1.4, 0.5).bob(0.04, 0.5).turn('L4:its', [0, 360, 0], 1.6, 'out');
  fx.glow(med, {from: 'L4:its', color: '#ffe08a', size: 2}); sfx('L4:received', 'sparkle');
  cam('L4', {set: dusk, on: [0, 0.8, 0], h: 8, from: [30, 6], to: {h: 6.5, from: [20, 4]}, cut: 'flash', dur: 3});
  cam('L4:its', {set: dusk, on: med, h: 3.0, from: [0, 4], off: [0, -0.04], to: {h: 1.8}, cut: 'smooth'});
  cam('L4:medal', {set: dusk, on: med, h: 2.4, from: [-25, 8], to: {h: 2.1, from: [-12, 4]}, cut: 'zoom'});
  stamp('L4:medal', 'MEDAL OF HONOR', {color: '#1f5fa8', y: 0.15, until: 'L5'});

  // --- down to the wreck
  const deep = set.underwater({mood: 'underwater'});
  deep.dim('L5', 0.85, 2.5);
  const wreck = prop.ship({color: '#5d6b6a', L: 9}).at(0, -0.4, 0).rot(0, 90, 0);
  const num = prop.text('557', {w: 1.3, fg: '#f2f2ea'}).at(3.0, 0.15, 0.9);
  const sub = obj([mesh(g.ball(), mat('#e8eef2'), {size: [0.8, 0.65, 1.3]}), mesh(g.ball(), mat('#2b3d48', {glow: 0.2}), {at: [0, 0.1, 0.55], size: 0.35}), mesh(g.box(0.95, 0.15, 0.25, 0.03), mat('#ffb21f'), {at: [0, 0.4, -0.2]})]).at(6, 10, 8).move('L5', [5.2, 2.8, -1.2], 4.5, 'out');
  const beam = fx.glow([3.4, 1.2, 2.4], {color: '#fff6d8', size: 4, from: 'L6'});
  counter('L5:six', {from: 0, to: 6456, dur: 1.8, fmt: (v) => Math.round(v) + ' m', until: 'L6', y: 0.26});
  card('L5:six', '6 KM DOWN', {until: 'L6', y: 0.13, size: 150});
  sfx('L5', 'wind', {dur: 3, level: 0.6}); sfx('L6:hull', 'ding');
  cam('L5', {set: deep, on: sub, h: 5, from: [20, -6], follow: true, to: {h: 9, from: [10, -12]}, cut: 'flash', dur: 3});
  cam('L6', {set: deep, on: [1, 1, 0], h: 9, from: [25, 18], to: {h: 7.5, from: [15, 12]}, cut: 'smooth'});
  cam('L6:hull', {set: deep, on: num, h: 2.6, from: [8, 6], to: {h: 2.0}, cut: 'zoom'});
  cam('L6:still', {set: deep, on: num, h: 4.2, from: [-14, 10], to: {h: 3.4, from: [-6, 6]}, cut: 'smooth'});
  cam('L6:reached', {set: deep, on: sub, h: 6, from: [-30, 4], to: {h: 5, from: [-18, 2]}, cut: 'zoom'});
};
