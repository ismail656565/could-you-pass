// HiddenFrontlines 037 – Douglas Munro shields the Guadalcanal evacuation (27 Sep 1942). Generic models, no portraits, no injuries shown.
export default ({set, person, prop, obj, mesh, g, mat, flat, cam, fx, card, stamp, counter, sfx, shake, cue}) => {
  const craft = (c = '#6d7a62', s = 1) => obj([mesh(g.box(1.5, 0.7, 3.2, 0.08), mat(c), {at: [0, 0.2, 0]}), mesh(g.box(1.5, 0.75, 0.12, 0.03), mat('#5a6650'), {at: [0, 0.25, 1.62], rot: [-12, 0, 0]}), mesh(g.box(0.5, 0.45, 0.5, 0.05), mat('#4e5946'), {at: [0, 0.75, -1.2]})]).size(s);
  const marines = (n, z) => [...Array(n)].map((_, i) => person({hat: 'soldier', hatColor: '#4d5a3c', shirt: '#5d6b45', pants: '#4f5c3b', skin: ['light', 'tan', 'fair', 'brown'][i % 4]}).size(0.32).face('away'));
  const SPL = (c, at, n = 6, gap = 0.35) => { for (let i = 0; i < n; i++) fx.splash(cue(c) + i * gap, [at[0] + ((i * 1.7) % 4) - 2, 0.1, at[2] + ((i * 2.3) % 3) - 1.5], {size: 1.2, color: '#e8f6ff'}); };

  // --- frame 0: the small boat sideways in front of the loaded landing craft, fire all around
  const sea = set.sea({mood: 'golden', wave: 0.26, clouds: true});
  const row = [-4.5, -1.5, 1.5, 4.5].map((x) => { const b = craft().at(x, 0, -3).rot(0, 180, 0); b.mod((t, o) => { o.p[1] += 0.06 * Math.sin(t * 2 + x); }); return b; });
  row.forEach((b, i) => marines(4).forEach((m, j) => m.on(b, {at: [((j % 2) - 0.5) * 0.6, 0.55, (Math.floor(j / 2) - 0.5) * 1.0]})));
  const boat = craft('#7f8c99', 0.75).at(-1.0, 0, 1.0).rot(0, 90, 0);
  boat.move(0, [1.0, 0, 1.0], 2.4, 'out');
  person({hat: 'cap', hatColor: '#f2f2f2', shirt: '#2e3f63', pants: '#2e3f63', skin: 'light'}).on(boat, {at: [0, 0.55, 0.4]}).size(0.4).face('away'); boat.mod((t, o) => { o.r[2] += 4 * Math.sin(t * 2.2); });
  for (let i = 0; i < 7; i++) fx.splash(i * 0.32, [-2.5 + ((i * 1.9) % 5), 0.1, 3.2 + (i % 2) * 0.8], {size: 0.9, color: '#e8f6ff'}); for (let i = 0; i < 6; i++) fx.burst(0.2 + i * 0.5, [-3 + i * 1.3, 2.4, 9], {n: 6, color: ['#ffe9a6', '#ff9a3c'], glow: 1, speed: 2, size: 0.15, life: 0.3});
  sfx(0, 'engine', {dur: 2.4, level: 1.2}); sfx(0.3, 'boom', {level: 0.6}); sfx(1.1, 'boom', {level: 0.5});
  card(0, 'SHIELD', {until: 'L1', y: 0.13, size: 190});
  cam(0, {set: sea, on: [-0.3, 0.6, -0.8], h: 7.0, off: [0, -0.04], from: [-6, 16], to: {h: 6.2, from: [4, 13]}, dur: 2.0, shake: 0.08});

  // trapped on the beach
  const bc = set.beach({mood: 'golden'});
  const ms = marines(10).map((m, i) => m.size(1).at(-2.2 + (i % 5) * 1.1, 0, -0.5 + Math.floor(i / 5) * 1.0).face('camera').do(0, 'crouch'));
  for (let i = 0; i < 6; i++) fx.dust(cue('L0:trapped') + i * 0.3, [-3 + i * 1.2, 0, -3.5], {size: 0.8});
  sfx('L0:trapped', 'boom', {level: 0.7}); shake('L0:trapped+0.3', 0.4, 0.4);
  cam('L0:trapped', {set: bc, on: [0, 0.8, 0], h: 4.6, off: [0, -0.06], from: [0, 8], to: {h: 4.0, from: [10, 6]}, cut: 'flash'});

  // --- one small boat turns toward the guns
  const s2 = set.sea({mood: 'golden', wave: 0.3, clouds: true});
  const b2 = craft('#7f8c99', 0.75).at(0, 0, 0).rot(0, 90, 0); person({hat: 'cap', hatColor: '#f2f2f2', shirt: '#2e3f63', pants: '#2e3f63', skin: 'light'}).on(b2, {at: [0, 0.55, 0.4]}).size(0.4).face('away'); b2.turn('L1:turned', [0, 0, 0], 0.8, 'inOut'); b2.move('L1:toward', [0, 0, 3], 1.4, 'in'); b2.mod((t, o) => { o.r[2] += 4 * Math.sin(t * 2.2); });
  for (let i = 0; i < 5; i++) fx.splash(cue('L1') + i * 0.4, [-1.5 + i * 0.8, 0.1, 4 + (i % 2)], {size: 0.9, color: '#e8f6ff'}); sfx('L1:turned', 'engine', {dur: 1.8, level: 1.4}); sfx('L1:guns', 'boom', {level: 0.8});
  cam('L1', {set: s2, on: [0, 0.6, 0.5], h: 4.4, from: [-60, 8], to: {h: 3.0, from: [-20, 6]}, cut: 'whip', dur: 2.0});

  // --- between the fire and the loaded boats (top view)
  const s3 = set.sea({mood: 'golden', wave: 0.26, clouds: false});
  const row3 = [-4.5, -1.5, 1.5, 4.5].map((x) => craft().at(x, 0, -3).rot(0, 180, 0));
  const b3 = craft('#7f8c99', 0.75).at(-2.6, 0, 1.2).rot(0, 90, 0); b3.move('L2', [2.6, 0, 1.2], 3.4, 'inOut');
  for (let i = 0; i < 10; i++) fx.splash(cue('L2') + i * 0.3, [-3 + i * 0.65, 0.1, 3.0 + (i % 2) * 0.5], {size: 0.8, color: '#e8f6ff'});
  card('L2:enemy', 'ENEMY FIRE', {until: 'L2:boats', y: 0.13, size: 110, style: 'red'}); card('L2:boats', 'LOADED BOATS', {until: 'L3', y: 0.13, size: 110, style: 'white'});
  cam('L2', {set: s3, on: [0, 0, 0.2], h: 9, from: [0, 72], to: {h: 10, from: [6, 66]}, cut: 'zoom', dur: 3.4});

  // --- the man in charge (back view, generic)
  const s4 = set.sea({mood: 'golden', wave: 0.26, clouds: true});
  const b4 = craft('#7f8c99', 1.6).at(0, 0, 0).rot(0, 90, 0); b4.mod((t, o) => { o.r[2] += 3 * Math.sin(t * 2.2); });
  const munro = person({hat: 'cap', hatColor: '#f2f2f2', shirt: '#2e3f63', pants: '#2e3f63', skin: 'light'}).on(b4, {at: [0, 0.55, 0.5]}).size(0.62).face('away').do('L3', 'point');
  card('L3:guadalcanal', 'GUADALCANAL 1942', {until: 'L4', y: 0.13, size: 120});
  SPL('L3', [0, 0, 4], 6, 0.4);
  cam('L3', {set: s4, on: munro, at: 'chest', h: 3.0, off: [0, -0.05], from: [-150, 10], to: {h: 3.0, from: [-170, 8]}, cut: 'flash', dur: 2.4});
  cam('L3:guadalcanal', {set: s4, on: [0.8, 1.4, 0], h: 5.0, off: [0, -0.05], from: [-110, 14], to: {h: 4.4, from: [-90, 10]}, cut: 'smooth'});

  // --- near the end, he was hit (no injury shown: distant, quiet)
  const s5 = set.sea({mood: 'sunset', wave: 0.2, clouds: true}); s5.dim('L4:his', 0.5, 1.2);
  const b5 = craft('#7f8c99', 0.75).at(0, 0, 0).rot(0, 60, 0);
  fx.splash('L4:hit-0.1', [0.6, 0.1, 0.8], {size: 1.6, color: '#e8f6ff'}); sfx('L4:hit-0.1', 'impact', {level: 0.7});
  card('L4:did', '“DID THEY GET OFF?”', {y: 0.13, size: 110, style: 'white', until: 'L5'});
  cam('L4', {set: s5, on: [0, 0.6, 0], h: 6, from: [-40, 10], to: {h: 7.5, from: [-30, 14]}, cut: 'flash', dur: 3});
  cam('L4:his', {set: s5, on: [0, 0.6, 0], h: 4.6, from: [-160, 4], to: {h: 5.4, from: [-170, 6]}, cut: 'smooth', dur: 3});

  // --- they did: the craft head out; medal; loop to the shield image
  const s6 = set.sea({mood: 'sunset', wave: 0.22, clouds: true});
  [-4.5, -1.5, 1.5, 4.5].forEach((x, i) => craft().at(x, 0, -2).rot(0, 180, 0).move('L5', [x, 0, -14], 4, 'in'));
  const b6 = craft('#7f8c99', 0.75).at(0, 0, 1.6).rot(0, 90, 0);
  const medal = prop.medal ? prop.medal().at(0, 1.4, 2.5).spin(40).size(0.001).grow('L5:only', 1.6, 0.4, 'back') : null;
  stamp('L5:medal', 'MEDAL OF HONOR', {color: '#ffd23f'});
  cam('L5', {set: s6, on: [0, 1.0, -1], h: 7.5, from: [-8, 12], to: {h: 6.4, from: [4, 10]}, cut: 'zoom', dur: 2.0});
  cam('L5:only', {set: s6, on: [0, 2.0, 2.5], h: 3.4, from: [-10, 6], to: {h: 3.0, from: [8, 4]}, cut: 'zoom', dur: 2.5});
  cam('L5:medal', {set: s6, on: [-0.3, 0.6, -0.8], h: 7.0, off: [0, -0.04], from: [-6, 16], to: {h: 6.4, from: [2, 14]}, cut: 'smooth', dur: 2.0});
};
