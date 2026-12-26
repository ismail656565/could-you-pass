// WILDLY TRUE – SEA SECRET: the false cleanerfish (Aspidontus taeniatus) mimics the bluestreak cleaner wrasse and bites fins.
export default ({set, prop, cam, fx, card, label, sfx, shake, obj, mesh, g, mat, flat, cue}) => {
  // own small fish: blue body, black stripe from snout to tail (side view, head to +x)
  const small = (body, stripe, eye) => obj([
    mesh(g.ball(32), mat(body, {rim: 0.5}), {size: [0.5, 0.17, 0.12]}),
    mesh(g.ball(32), flat(stripe), {ink: false, size: [0.5, 0.04, 0.125], at: [-0.02, 0.0, 0]}),
    mesh(g.cone(0.17, 0.26, 4), mat(body), {size: [1, 1, 0.25], rot: [0, 0, 90], at: [-0.55, 0, 0]}),
    mesh(g.cone(0.1, 0.25, 3), mat(body), {size: [2.2, 0.6, 0.2], at: [-0.05, 0.17, 0]}),
    mesh(g.ball(16), flat('#ffffff'), {ink: false, size: 0.055, at: [0.33, 0.045, 0.085]}),
    mesh(g.ball(16), flat('#111111'), {ink: false, size: 0.03, at: [0.35, 0.045, 0.12]}),
    ...(eye === 'angry' ? [mesh(g.box(0.1, 0.018, 0.02), flat('#111111'), {ink: false, rot: [0, 0, -25], at: [0.33, 0.1, 0.12]})] : []),
  ]);
  const BLUE = '#3f8cff', INK = '#14121a';
  const darting = (o, t0, t1, amp = 0.18, hz = 3.2) => o.mod((t, p) => { if (t >= cue(t0) && t < cue(t1)) { p.p[0] += Math.sin(t * hz * 6.283) * amp; p.p[1] += Math.cos(t * hz * 3.1) * amp * 0.4; } });

  // --- frame 0: the fake already at the big fish's fin, mouth first
  const s = set.underwater({});
  const cust = prop.fish({color: '#ff8a2b'}).size(2.5).at(0.75, 0.0, -0.2).bob(0.06, 0.5);
  const fake = small(BLUE, INK).at(-1.3, 1.45, 0.3);
  darting(fake, 0, 'L1:fin', 0.12, 2.6);
  fake.move('L1:fin', [-1.05, 1.45, 0.3], 0.12, 'snap').move('L1:fin+0.15', [-2.9, 2.0, 0.6], 0.5, 'out');
  fx.burst('L1:fin', [-0.85, 1.45, 0.3], {n: 26, color: ['#ff8a2b', '#ffb36b'], shape: 'chip', size: 0.07, speed: 3, grav: -0.2});
  sfx('L1:fin', 'impact'); shake('L1:fin', 0.5, 0.35); cust.shake('L1:fin', 0.4, 0.12);
  card(0, 'FAKE CLEANER', {until: 'L2-0.05', y: 0.13, size: 140});
  cam(0, {set: s, on: [-0.7, 1.5, 0], h: 2.9, from: [8, 4], to: {h: 2.5, from: [-2, 3]}, dur: 1.3});
  cam('L0:fake', {set: s, on: [-1.0, 1.5, 0.2], h: 1.7, from: [-14, 2], to: {h: 1.3, from: [-4, 2]}, cut: 'zoom', dur: 1.4});
  cam('L1', {set: s, on: [-0.6, 1.5, 0], h: 3.0, from: [-20, 6], to: {h: 2.4, from: [-8, 4]}, cut: 'zoom', dur: 2.2});

  // --- real cleaners: parasites picked off a big grouper
  const r = set.underwater({});
  const grouper = prop.fish({color: '#5d7a4a', belly: '#c9c08a'}).size(3).at(0.4, -0.35, -0.6).bob(0.04, 0.4);
  const bugs = [[0.9, 1.6], [0.2, 1.75], [-0.3, 1.4], [0.6, 1.1]].map(([x, y]) => prop.ball(0.05, {color: '#3a1f2b'}).at(x, y - 0.1, 0.45));
  const real = small(BLUE, INK).at(1.8, 1.9, 0.75);
  real.move('L2', [1.4, 1.55, 0.75], 0.6).move('L2:parasites', [0.7, 1.68, 0.75], 0.5).move('L2:big', [0.2, 1.35, 0.75], 0.5).move('L2:both', [1.1, 1.05, 0.75], 0.4);
  bugs[0].hide('L2:parasites'); bugs[1].hide('L2:big'); bugs[2].hide('L2:both'); bugs[3].hide('L2:win');
  sfx('L2:parasites', 'pop'); sfx('L2:big', 'pop'); sfx('L2:both', 'pop'); sfx('L2:win', 'sparkle');
  fx.burst('L2:win', [0.6, 1.3, 0.3], {n: 18, color: ['#fff6a0', '#ffffff'], shape: 'star', size: 0.06, speed: 2, grav: 0});
  card('L2', 'REAL CLEANER', {until: 'L3-0.05', y: 0.13, size: 130, style: 'green'});
  cam('L2', {set: r, on: [0.4, 1.45, 0], h: 3.2, from: [12, 4], to: {h: 2.2, from: [-4, 2]}, cut: 'whip', dur: 2.6});

  cam('L2:both', {set: r, on: [1.0, 1.15, 0.6], h: 1.8, from: [-10, 3], to: {h: 1.6, from: [4, 2]}, cut: 'zoom'});
  // --- side by side: same colour, same stripe, same swim
  const c = set.underwater({});
  const A = small(BLUE, INK).at(0, 1.75, 0), B = small(BLUE, INK).at(0, 1.05, 0);
  for (const f of [A, B]) f.mod((t, p) => { p.p[1] += Math.sin(t * 7) * 0.05; p.r[2] += Math.sin(t * 7) * 8; });
  label('L3:blue', 'REAL', A, {dx: 0, dy: 0.22, until: 'L4-0.05'});
  label('L3:blue+0.3', 'FAKE', B, {dx: 0, dy: -0.25, until: 'L4-0.05'});
  sfx('L3:black', 'ding');
  cam('L3', {set: c, on: [0, 1.4, 0], h: 2.2, from: [0, 2], to: {h: 1.8}, cut: 'zoom', dur: 1.4});
  cam('L3:black', {set: c, on: [0.1, 1.05, 0], h: 1.1, from: [10, 0], to: {h: 0.95, from: [-6, 0]}, cut: 'zoom'});
  cam('L3:even', {set: c, on: [0, 1.4, 0], h: 2.4, from: [-12, 4], to: {h: 2.1, from: [6, 2]}, cut: 'smooth'});

  // --- the trick: a big fish relaxes … chomp!
  const t = set.underwater({});
  const victim = prop.fish({color: '#ffd23f'}).size(2.6).at(0.6, -0.1, -0.2).bob(0.03, 0.3);
  const f2 = small(BLUE, INK).at(-2.2, 1.9, 0.3);
  f2.move('L4', [-1.2, 1.7, 0.3], 1.2).move('L4:come', [-1.35, 1.45, 0.3], 0.9);
  darting(f2, 'L4:come+0.9', 'L4:chomp', 0.06, 2);
  const f2a = small(BLUE, INK, 'angry').at(-1.35, 1.45, 0.3).hide(0).show('L4:chomp');
  f2.hide('L4:chomp'); f2a.move('L4:chomp+0.15', [-2.8, 2.3, 0.7], 0.45, 'out');
  fx.burst('L4:chomp', [-1.0, 1.45, 0.3], {n: 34, color: ['#ffd23f', '#fff0a0'], shape: 'chip', size: 0.08, speed: 3.6, grav: -0.2});
  fx.flash('L4:chomp'); sfx('L4:chomp', 'impact', {level: 1.3}); shake('L4:chomp', 0.8, 0.4); victim.shake('L4:chomp', 0.5, 0.15);
  cam('L4', {set: t, on: [-0.5, 1.45, 0], h: 3.2, from: [14, 5], to: {h: 2.4, from: [0, 3]}, cut: 'whip', dur: 2.4});
  cam('L4:chomp', {set: t, on: [-1.1, 1.45, 0.2], h: 1.8, from: [-10, 3], to: {h: 1.9}, cut: 'zoom', shake: 0.08, dur: 1.0});

  // --- less reef food → more fin biting
  const f = set.underwater({});
  const food = [...Array(7)].map((_, i) => prop.ball(0.07, {color: ['#ff6fa8', '#ffd23f', '#7fe0c0'][i % 3]}).at(-1.2 + i * 0.4, 0.07, 0.3 + (i % 2) * 0.2));
  food.forEach((b, i) => b.hide(`L5:food+${0.12 * i}`));
  const f3 = small(BLUE, INK, 'angry').at(-0.3, 0.9, 0.4);
  f3.move('L5:runs', [1.6, 1.4, 0.2], 0.8, 'inOut');
  const big3 = prop.fish({color: '#ff8a2b'}).size(2.2).at(2.8, 0.0, -0.6);
  card('L5', 'LESS FOOD = MORE BITES', {until: 'L6-0.05', y: 0.13, size: 110, style: 'red'});
  sfx('L5:food', 'fail');
  cam('L5', {set: f, on: [0, 0.6, 0.3], h: 2.8, from: [-10, 22], to: {h: 3.6, from: [6, 10], on: [0.8, 0.9, 0]}, cut: 'flash', dur: cue('L6') - cue('L5')});

  // --- loop: back to frame 0
  const e = set.underwater({});
  const cust2 = prop.fish({color: '#ff8a2b'}).size(2.5).at(0.75, 0.0, -0.2).bob(0.06, 0.5);
  const fake2 = small(BLUE, INK).at(-1.3, 1.45, 0.3);
  darting(fake2, 'L6', 'END', 0.12, 2.6);
  card('L6:check', 'CHECK THE STRIPE', {y: 0.13, size: 130});
  cam('L6:check', {set: e, on: [-1.15, 1.5, 0.3], h: 1.4, from: [4, 2], to: {h: 1.7}, cut: 'zoom'});
  cam('L6', {set: e, on: [-1.0, 1.5, 0.2], h: 1.6, from: [-6, 2], to: {h: 2.9, from: [8, 4], on: [-0.7, 1.5, 0]}, cut: 'whip', dur: 2.6});
};
