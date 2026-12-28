// HiddenFrontlines 038 – Doris Miller, USS West Virginia, Pearl Harbor 7 Dec 1941. Generic models, no portraits, no injuries shown, no kill counts.
export default ({set, person, prop, obj, mesh, g, mat, flat, cam, fx, card, stamp, sfx, shake, cue}) => {
  const COOK = {skin: 'dark', hair: 'short', hairColor: '#1a1410', shirt: '#ffffff', pants: '#ffffff', sleeves: 'short', belt: true};
  const SAILOR = {skin: 'light', hat: 'cap', hatColor: '#f4f4f0', shirt: '#3d5a8a', pants: '#2e3f63'};
  const CAPT = {skin: 'fair', hat: 'officer', hatColor: '#f2f2f2', shirt: '#d9c79a', pants: '#d9c79a'};
  const deck = (n = 0) => {
    obj([mesh(g.box(10, 0.4, 16, 0.02), mat('#9aa0a6'), {at: [0, -0.2, -3]}),
         ...[...Array(12)].map((_, i) => mesh(g.box(10, 0.01, 0.03), flat('#7f858c'), {ink: false, at: [0, 0.01, 4 - i * 1.2]})),
         mesh(g.box(2.4, 1.6, 2.4, 0.05), mat('#8a9097'), {at: [-2.8, 0.8, -6]}), mesh(g.cyl(0.12, 0.12, 4, 12), mat('#6d737a'), {at: [-2.8, 1.3, -3.6], rot: [90, 0, 0]}),
         mesh(g.box(1.6, 5, 1.6, 0.05), mat('#8a9097'), {at: [2.6, 2.5, -9]})]);
    fx.smoke(0, [-3.5, 0.2, -5], {size: 2.2, rise: 1.4, color: '#2f2f35', spread: 1.2});
    fx.smoke(0, [3.5, 0.2, -7], {size: 2.0, rise: 1.2, color: '#3a3a40', spread: 1.0});
    fx.fire([-3.4, 0.1, -4.5], {size: 1.2});
  };
  const stretcher = (at) => obj([mesh(g.box(0.7, 0.06, 2.0, 0.02), mat('#c9b48a'), {at: [0, 0, 0]}), mesh(g.cyl(0.03, 0.03, 2.5, 8), mat('#6b5a3f'), {at: [-0.36, 0, 0], rot: [90, 0, 0]}), mesh(g.cyl(0.03, 0.03, 2.5, 8), mat('#6b5a3f'), {at: [0.36, 0, 0], rot: [90, 0, 0]})]).at(...at);

  // --- frame 0: smoke-filled deck, cook (back view) and a sailor carrying the wounded captain away from the fire
  const s0 = set.sea({mood: 'golden', wave: 0.2, clouds: true}); deck();
  const st0 = stretcher([0, 0.95, 0]); st0.move(0, [0, 0.95, 2.4], 3.0, 'lin');
  const capt0 = person(CAPT).on(st0, {at: [0, 0.1, 0]}).do(-1.5, 'lie', {dur: 12}).expr(0, 'closed');
  const cook0 = person(COOK).at(0, 0, -1.25).face('camera').do(0, 'carry', {dur: 9}).walk(0, [0, 1.15], {dur: 3.0});
  const sail0 = person(SAILOR).at(0, 0, 1.25).face('away').do(0, 'carry', {dur: 9}).walk(0, [0, 3.65], {dur: 3.0});
  card(0, 'COOK', {until: 'L1-0.05', y: 0.13, size: 200});
  sfx(0.2, 'boom', {level: 0.7}); sfx(1.3, 'boom', {level: 0.5});
  fx.explode(0.6, [3.2, 0.5, -6], {size: 1.2}); shake(0.6, 0.4, 0.3);
  cam(0, {set: s0, on: [0, 1.2, 0.8], h: 5.6, from: [35, 16], to: {h: 4.8, from: [25, 13]}, dur: 2.0, off: [0, -0.05], follow: false});
  cam('L0:fire', {set: s0, on: [0, 1.0, 1.2], h: 4.4, from: [110, 32], to: {h: 3.9, from: [95, 28]}, cut: 'zoom', off: [0, -0.05], follow: false});

  // --- Pearl Harbor, 7 Dec 1941: battleships, smoke, planes overhead
  const s1 = set.sea({mood: 'golden', wave: 0.2, clouds: true});
  [-9, 0, 9].forEach((x, i) => { prop.ship({L: 12}).at(x, 0, -12 - i * 3).rot(0, 80, 0); fx.smoke(0, [x, 1.5, -12 - i * 3], {size: 3, rise: 2, color: '#2c2c30', spread: 2}); });
  [0, 1, 2].forEach((i) => prop.fighter({color: '#8a8f7a'}).at(-14 + i * 2, 9 + i, -6 - i * 2).rot(0, 90, 0).move('L1', [16 + i * 2, 8 + i, -8 - i * 2], 3.0, 'lin'));
  sfx('L1', 'engine', {dur: 2.5, level: 1.2}); sfx('L1:december', 'boom', {level: 0.8});
  card('L1', 'PEARL HARBOR', {until: 'L2-0.05', y: 0.13, size: 140, style: 'white'});
  card('L1:december', '7 DEC 1941', {until: 'L2-0.05', y: 0.21, size: 110, style: 'red'});
  cam('L1', {set: s1, on: [0, 3, -12], h: 14, from: [0, 8], to: {h: 11, from: [8, 10]}, cut: 'whip', dur: cue('L2') - cue('L1'), off: [0, -0.05]});

  // --- served meals in the galley … now carried wounded sailors
  const k = set.kitchen({});
  const cookK = person(COOK).at(0, 0, 0).face('camera').do('L2', 'carry', {dur: 2.5});
  const tray = prop.box ? obj([mesh(g.box(0.5, 0.04, 0.32, 0.01), mat('#b8bec6')), ...[-0.12, 0.12].map((x) => mesh(g.cyl(0.09, 0.08, 0.06, 20), mat('#ffffff'), {at: [x, 0.05, 0]}))]).held('L2', cookK, 'R', {until: 'L2:now'}) : null;
  card('L2:doris', 'MESS ATTENDANT', {until: 'L2:now-0.05', y: 0.13, size: 120, style: 'white'});
  cam('L2', {set: k, on: cookK, at: 'chest', h: 2.8, from: [-10, 6], to: {h: 2.3, from: [10, 4]}, cut: 'flash', dur: cue('L2:now') - cue('L2'), off: [0, -0.06]});
  const s2 = set.sea({mood: 'golden', wave: 0.2, clouds: true}); deck();
  const st2 = stretcher([-2.5, 0.95, 0.5]); st2.move('L2:now', [1.5, 0.95, 0.5], 3.2, 'lin');
  person(SAILOR).on(st2, {at: [0, 0.1, 0]}).do(-1.5, 'lie', {dur: 40}).expr(0, 'closed');
  person(COOK).at(-2.5, 0, -0.75).face('right').do('L2:now', 'carry', {dur: 4}).walk('L2:now', [1.5, -0.75], {dur: 3.2});
  person(SAILOR).at(-2.5, 0, 1.75).face('right').do('L2:now', 'carry', {dur: 4}).walk('L2:now', [1.5, 1.75], {dur: 3.2});
  card('L2:wounded', 'CARRIED THE WOUNDED', {until: 'L3-0.05', y: 0.13, size: 110, style: 'yellow'});
  cam('L2:now', {set: s2, on: [0, 1.2, 0.5], h: 4.6, from: [10, 10], to: {h: 4.0, from: [-6, 8]}, cut: 'whip', dur: cue('L3') - cue('L2:now'), off: [0, -0.05]});

  // --- the officer sends him to the captain
  const s3 = set.sea({mood: 'golden', wave: 0.2, clouds: true}); deck();
  const off3 = person({skin: 'light', hat: 'officer', hatColor: '#f2f2f2', shirt: '#d9c79a', pants: '#d9c79a'}).at(-1.0, 0, 0.5).face(30).do('L3', 'point', {dur: 1.6}).expr('L3', 'shout');
  const cook3 = person(COOK).at(0.8, 0, 0.8).face(-60).expr('L3', 'determined').run('L3:help', [1.6, -3], {dur: 1.4});
  cam('L3', {set: s3, on: [0, 1.4, 0.5], h: 3.4, from: [10, 6], to: {h: 3.0, from: [-4, 5]}, cut: 'zoom', dur: 1.8, off: [0, -0.05]});
  const s3b = set.sea({mood: 'golden', wave: 0.2, clouds: true}); deck();
  const st3 = stretcher([0, 0.95, 0]);
  person(CAPT).on(st3, {at: [0, 0.1, 0]}).do(-1.5, 'lie', {dur: 40}).expr(0, 'closed');
  person(COOK).at(0.8, 0, -0.6).face(-120).do('L3:captain', 'kneel', {dur: 2.5}).expr('L3:captain', 'worried');
  card('L3:captain', 'THE CAPTAIN', {until: 'L4-0.05', y: 0.13, size: 140, style: 'white'});
  cam('L3:captain', {set: s3b, on: [0.3, 1.0, 0], h: 3.6, from: [80, 30], to: {h: 3.1, from: [65, 26]}, cut: 'zoom', dur: cue('L4') - cue('L3:captain')});

  // --- the machine gun he was never trained to use
  const s4 = set.sea({mood: 'golden', wave: 0.2, clouds: true}); deck();
  const gun = obj([mesh(g.cyl(0.08, 0.12, 1.1, 12), mat('#4a4f55'), {at: [0, 0.55, 0]}), mesh(g.box(0.22, 0.22, 0.6, 0.03), mat('#3b3f44'), {at: [0, 1.15, 0]}), mesh(g.cyl(0.04, 0.04, 1.3, 10), mat('#2f3236'), {at: [0, 1.22, 0.9], rot: [80, 0, 0]})]).at(0, 0, 0).rot(0, 180, 0);
  gun.mod((t, o) => { if (t > cue('L4:fired')) o.r[0] += Math.sin(t * 40) * 1.5; });
  const cook4 = person(COOK).at(0, 0, 0.75).face('away').do('L4:machine', 'aim', {dur: 8}).expr('L4', 'determined');
  for (let i = 0; i < 18; i++) fx.burst(cue('L4:fired') + i * 0.12, [0, 1.3, -0.6], {n: 4, color: ['#ffe9a6', '#ff9a3c'], speed: 2, size: 0.08, grav: 0});
  [0, 1].forEach((i) => prop.fighter({color: '#8a8f7a'}).at(-10, 7 + i, -12 - i * 3).rot(0, 90, 0).move('L4:machine', [12, 7 + i, -14 - i * 3], 3.2, 'lin'));
  sfx('L4:fired', 'drum', {dur: 2.0, level: 0.9});
  card('L4:never', 'NEVER TRAINED', {until: 'L4:fired-0.05', y: 0.13, size: 140, style: 'red'});
  card('L4:fired', 'UNTIL EMPTY', {until: 'L5-0.05', y: 0.13, size: 140, style: 'yellow'});
  cam('L4', {set: s4, on: [0, 1.4, 0.3], h: 3.2, from: [-25, 10], to: {h: 2.8, from: [-10, 8]}, cut: 'whip', dur: 2.0, off: [0, -0.04]});
  cam('L4:never', {set: s4, on: cook4, at: 'chest', h: 2.2, from: [-60, 6], to: {h: 2.0, from: [-75, 5]}, cut: 'zoom', off: [0, -0.06]});
  cam('L4:fired', {set: s4, on: [0, 2.5, -2], h: 6, from: [-5, 18], to: {h: 5.2, from: [5, 14]}, cut: 'zoom', shake: 0.06, dur: cue('L5') - cue('L4:fired')});

  // --- Navy Cross, then the carrier with his name
  const s5 = set.studio({color: '#1d2a44'});
  const med = obj([mesh(g.box(0.5, 0.6, 0.03, 0.01), mat('#1f3f8f'), {at: [0, 1.35, 0]}), mesh(g.box(0.1, 0.6, 0.035), flat('#f2f2f2'), {ink: false, at: [0, 1.35, 0]}), mesh(g.box(0.2, 0.75, 0.06, 0.02), mat('#b5793a', {rim: 0.6}), {at: [0, 0.65, 0]}), mesh(g.box(0.75, 0.2, 0.06, 0.02), mat('#b5793a', {rim: 0.6}), {at: [0, 0.65, 0]}), mesh(g.cyl(0.13, 0.13, 0.08, 24), mat('#c98c45', {rim: 0.6}), {at: [0, 0.65, 0.01], rot: [90, 0, 0]})]).at(0, 0, 0).size(0.001).grow('L5', 1.3, 0.5, 'back'); med.mod((t, o) => { o.r[1] += Math.sin(t * 1.5) * 18; });
  stamp('L5:navy#1', 'NAVY CROSS', {color: '#ffd23f', until: 'L5:today-0.05'});
  cam('L5', {set: s5, on: [0, 0.95, 0], h: 3.2, from: [0, 4], to: {h: 3.0}, cut: 'flash', dur: cue('L5:today') - cue('L5')});
  const s6 = set.sea({mood: 'golden', wave: 0.22, clouds: true});
  const k6 = 1 / 6, B = (w, h, d, x, y, z, c, r = 0.02) => mesh(g.box(w * k6, h * k6, d * k6, r), mat(c), {at: [x * k6, y * k6, z * k6]});
  const carrier = obj([B(4.5, 2.4, 30, 0, 1.2, 0, '#8794a3'), B(6.5, 0.25, 31, 0, 2.5, 0, '#5c636b', 0.01), mesh(g.box(0.1 * k6, 0.01, 28 * k6), flat('#f2f2f2'), {ink: false, at: [0, 2.64 * k6, 0]}),
    B(1.2, 3.2, 4, 2.5, 4.2, 2, '#8794a3'), B(0.4, 1.2, 0.4, 2.5, 6.4, 2, '#6d737a')]).at(0, -0.1, 0).rot(0, 70, 0);
  carrier.mod((t, o) => { o.p[1] += 0.015 * Math.sin(t * 1.2); });
  card('L5:aircraft', 'USS DORIS MILLER', {y: 0.13, size: 120, style: 'white'});
  cam('L5:today', {set: s6, on: [0, 0.3, 0], h: 6, from: [-45, 26], to: {h: 5, from: [-30, 20]}, cut: 'whip', dur: cue('L5:named') - cue('L5:today')});
  cam('L5:named', {set: s6, on: [0, 0.5, 0], h: 2.4, from: [15, 10], to: {h: 3.6, from: [-5, 14]}, cut: 'zoom', dur: 3});
};
