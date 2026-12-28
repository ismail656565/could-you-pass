// Myth Dug Up 050 (MYTH BUSTED) – knights and the crane. Generic figures, no portraits.
const KNIGHT = {skin: 'light', hair: 'short', hairColor: '#5a3825', outfit: 'armor', hat: 'knight', shirt: '#9aa6b8', pants: '#8a96a8', shoes: '#5c6472', gloves: '#8a96a8', belt: '#7a2438'};

export default ({set, person, animal, prop, cam, fx, card, stamp, counter, sfx, shake, obj, mesh, g, mat, flat, label, cue}) => {
  const WOOD = '#8a5a34';
  // a wooden crane: post, arm, rope and hook. Arm tip at (tipX, 4.6)
  const crane = (px = -1.7, tipX = 0.2) => obj([
    mesh(g.box(0.36, 5.0, 0.36, 0.03), mat(WOOD), {at: [px, 2.5, 0]}),
    mesh(g.box(tipX - px + 0.5, 0.3, 0.3, 0.03), mat(WOOD), {at: [(px + tipX) / 2 + 0.1, 4.75, 0]}),
    mesh(g.box(0.2, 1.6, 0.2, 0.03), mat('#6e4526'), {at: [px + 0.5, 4.05, 0], rot: [0, 0, -45]}),
    mesh(g.cyl(0.45, 0.45, 0.25, 24), mat('#6e4526'), {at: [px, 1.2, 0.3], rot: [90, 0, 0]}),
    mesh(g.box(1.6, 0.3, 1.6, 0.03), mat('#6e4526'), {at: [px, 0.15, 0]}),
    mesh(g.cyl(0.3, 0.3, 0.12, 24), mat('#c9a46a'), {at: [tipX, 4.62, 0.2], rot: [90, 0, 0]}),
    mesh(g.box(tipX - px, 0.05, 0.05), mat('#d9c08a'), {at: [(px + tipX) / 2, 4.95, 0.2]}),
    mesh(g.box(0.05, 3.7, 0.05), mat('#d9c08a'), {at: [px + 0.22, 3.1, 0.25]}),
    mesh(g.box(0.1, 0.9, 0.1, 0.02), mat('#3a3a46'), {at: [px + 0.3, 1.45, 0.48], rot: [0, 0, 35]}),
  ]);
  const rope = (len) => obj([mesh(g.cyl(0.035, 0.035, len, 8), mat('#d9c08a'), {at: [0, -len / 2, 0]}), mesh(g.torus(0.16, 0.045, 0.75), mat('#555'), {at: [0, -len - 0.1, 0], rot: [0, 0, 90]}), mesh(g.box(0.6, 0.12, 0.5, 0.03), mat('#6e4526'), {at: [0, -len - 0.28, 0]})]);

  // --- the myth: a knight dangles from a crane above his horse
  const c1 = set.castle({mood: 'day'});
  crane().at(0, 0, 0);
  const h1 = animal('horse', {c: '#f2efe8'}).at(0.6, 0, 0).face(90).expr?.('worried');
  h1.do(0.4, 'shake', {until: 1.4}); h1.look(0, [0.2, 3, 0]);
  const r1 = rope(1.5).at(0.2, 4.6, 0).mod((t, o) => { o.r[2] += Math.sin(t * 3.2) * 9; });
  const k1 = person(KNIGHT).on(r1, {at: [0.22, -2.85, -0.05], rot: [0, 45, 12]}).expr('scared').do(0, 'panic', {until: 'L1'});
  sfx(0, 'creak', {dur: 2.2, level: 1.0});
  card(0, 'MYTH', {style: 'red', y: 0.13, size: 200, until: 'L1:wrong'});
  cam(0, {on: [-0.5, 2.7, 0], h: 6.6, from: [-10, 6], off: [0, -0.04], to: {on: [-0.2, 2.6, 0], h: 5.6, from: [6, 4]}, dur: 1.4, ease: 'inOut'});
  cam(1.4, {on: k1, at: 'head', h: 1.6, off: [0, -0.07], from: [10, -6], to: {h: 1.35}, cut: 'zoom', dur: 1.0});

  // --- wrong: a real knight jumps on by himself
  const c2 = set.castle({mood: 'day'});
  const h2 = animal('horse', {c: '#8f5a35'}).at(0.4, 0, 0).face(90);
  const k2 = person(KNIGHT).at(-3.2, 0, 0.5).face(90).expr('determined')
    .run('L1', [-0.6, 0.5], {dur: 0.9}).arc('L1:jumped', [0.3, 1.15, 0], {h: 0.9, dur: 0.55}).do('L1:jumped', 'jump', {until: 'L1:jumped+0.5'}).do('L1:jumped+0.5', 'sit', {until: 'END'}).expr('L1:jumped+0.5', 'happy');
  h2.do('L1:jumped+0.55', 'nod');
  fx.dust('L1:jumped', [-0.6, 0, 0.5], {size: 0.7});
  stamp('L1:wrong', 'WRONG', {y: 0.15, size: 170, until: 'L1:jumped-0.05'});
  card('L1:jumped', 'REAL', {style: 'green', y: 0.14, size: 190, until: 'L2-0.05'});
  cam('L1', {set: c2, on: [-0.6, 2.0, 0.2], h: 5.6, off: [0, -0.07], from: [-6, 10], to: {on: [0.3, 1.9, 0.2], h: 4.6, from: [8, 8]}, cut: 'whip', dur: 1.4});

  // --- the weight: 20 to 25 kg on a scale
  const lab = set.studio({color: '#f2d27a'});
  const scale = obj([mesh(g.box(1.6, 0.25, 1.2, 0.05), mat('#3a4a6b'), {at: [0, 0.12, 0]}), mesh(g.cyl(0.42, 0.42, 0.08, 40), mat('#ffffff'), {at: [1.15, 1.2, 0.3], rot: [90, 0, 0]}), mesh(g.box(0.12, 1.0, 0.12, 0.02), mat('#3a4a6b'), {at: [1.15, 0.5, 0.25]})]);
  const needle = obj(mesh(g.box(0.04, 0.34, 0.02), flat('#e0303c'), {ink: false, at: [0, 0.15, 0]})).at(1.15, 1.2, 0.36).rot(0, 0, 120).turn('L2:twenty', [0, 0, -60], 0.9, 'out');
  scale.at(0, 0, 0);
  const k3 = person(KNIGHT).at(0, 0.25, -0.15).face(0).expr('smug').do('L2', 'hips', {until: 'L2:spread'}).do('L2:spread', 'waveBoth', {until: 'L3'});
  counter('L2:twenty', {from: 0, to: 25, dur: 0.9, y: 0.14, size: 190, style: 'yellow', until: 'L2:spread-0.05', fmt: (n) => (n < 20 ? String(Math.round(n)) : '20–25') + ' KG'});
  card('L2:spread', 'SPREAD OUT', {y: 0.14, size: 150, style: 'green', until: 'L3-0.05'});
  cam('L2', {set: lab, on: [0.4, 1.2, 0], h: 3.6, off: [0, -0.06], from: [-12, 8], to: {h: 3.0, from: [8, 6]}, cut: 'flash', dur: 1.8});
  cam('L2:twenty', {set: lab, on: [1.0, 1.2, 0.3], h: 1.8, from: [0, 4], to: {h: 1.5}, cut: 'zoom', dur: 1.4});
  cam('L2:spread', {set: lab, on: k3, at: 'body', h: 3.0, off: [0, -0.06], from: [20, 4], to: {h: 2.6, from: [-10, 4]}, cut: 'smooth', dur: 2.2});

  // --- tests: run, fall, get back up
  const f = set.field({mood: 'day'});
  const k4 = person(KNIGHT).at(-2.5, 0, 0).face(90).expr('determined').run('L3', [0.6, 0], {dur: 2.2}).do('L3:fall', 'fall', {until: 'L3:back'}).expr('L3:fall', 'dizzy').expr('L3:back', 'laugh').do('L3:back', 'cheer');
  fx.dust('L3:fall+0.3', [0.8, 0, 0], {size: 0.9});
  card('L3:run', 'RUN', {y: 0.14, size: 170, style: 'white', until: 'L3:fall-0.05'}); card('L3:fall', 'FALL', {y: 0.14, size: 170, style: 'white', until: 'L3:back-0.05'}); card('L3:back', 'GET UP', {y: 0.14, size: 170, style: 'green', until: 'L4-0.05'});
  cam('L3', {set: f, on: k4, at: 'body', h: 3.8, off: [0, -0.06], from: [-20, 8], to: {h: 3.4, from: [0, 6]}, cut: 'whip', dur: 2.2});
  cam('L3:back', {set: f, on: k4, at: 'head', h: 2.2, off: [0, -0.07], from: [12, 4], to: {h: 1.8}, cut: 'zoom', dur: 1.4});

  // --- a joke, then a 1944 film
  const st = set.stage();
  crane(-1.7, 0.4).at(-0.6, 0, -1.6).size(0.7);
  const r5 = rope(1.6).at(-0.32, 3.22, -1.6).size(0.7).mod((t, o) => { o.r[2] += Math.sin(t * 3) * 7; });
  const k5 = person(KNIGHT).on(r5, {at: [0.28, -3.05, 0], rot: [0, 90, 14]}).expr('scared').do('L4', 'panic');
  const crowd = [[1.3, 0.6, 'tan', '#3f8a5a'], [2.1, 0.2, 'fair', '#c8553d'], [0.6, 1.2, 'brown', '#5b6fd8']].map(([x, z, sk, c], i) => person({skin: sk, hair: ['curly', 'side', 'bun'][i], hairColor: '#3b2416', outfit: 'suit', shirt: c}).at(x, 0, z).face(-60).do('L4:joke', 'laugh').expr('L4:joke', 'laugh'));
  const camera = obj([mesh(g.box(0.7, 0.5, 0.35, 0.04), mat('#2a2a33'), {at: [0, 1.5, 0]}), mesh(g.cyl(0.24, 0.24, 0.08, 28), mat('#3a3a46'), {at: [-0.15, 1.95, 0], rot: [90, 0, 0]}), mesh(g.cyl(0.24, 0.24, 0.08, 28), mat('#3a3a46'), {at: [0.22, 1.95, 0], rot: [90, 0, 0]}), mesh(g.cyl(0.12, 0.15, 0.35, 20), mat('#15151a'), {at: [0, 1.5, 0.32], rot: [90, 0, 0]}), mesh(g.cyl(0.04, 0.04, 1.3, 8), mat('#555'), {at: [0, 0.65, 0]})]).at(1.1, 0, 0.1).rot(0, -146, 0).show('L4:nineteen');
  card('L4:joke', 'A JOKE', {y: 0.14, size: 170, style: 'yellow', until: 'L4:nineteen-0.05'});
  counter('L4:nineteen', {from: 1944, to: 1944, dur: 0.1, y: 0.14, size: 190, style: 'yellow', until: 'L5-0.05', fmt: (n) => String(Math.round(n)) + ' FILM'});
  sfx('L4:film', 'clock', {level: 0.5});
  cam('L4', {set: st, on: [-0.2, 1.4, -1.2], h: 3.8, off: [0, -0.06], from: [-10, 6], to: {h: 3.3, from: [4, 5]}, cut: 'flash', dur: 1.6});
  cam('L4:joke', {set: st, on: [0.9, 1.2, -0.2], h: 4.4, off: [0, -0.06], from: [26, 8], to: {h: 3.8, from: [14, 6]}, cut: 'whip', dur: 1.6});
  cam('L4:nineteen', {set: st, on: [0.3, 1.5, -0.6], h: 4.0, off: [0, -0.06], from: [-28, 6], to: {h: 3.5, from: [-18, 6]}, cut: 'zoom', dur: 2.0});

  // --- busted: the crane falls apart, the knight rides; still true: hard work
  const c6 = set.castle({mood: 'golden'});
  const cr6 = crane(0, 1.9).at(-1.8, 0, -1.2).turn('L5:crane', [0, 0, 75], 0.8, 'in');
  fx.dust('L5:crane+0.75', [-4.4, 0, -1.2], {size: 1.4}); sfx('L5:crane+0.75', 'thud'); shake('L5:crane+0.75', 0.3, 0.3);
  const h6 = animal('horse', {c: '#8f5a35'}).at(0.9, 0, 0.2).face(90);
  const k6 = person(KNIGHT).at(-0.4, 0, 0.8).face(20).expr('happy').do('L5', 'cheer', {until: 'L5:still'}).expr('L5:still', 'worried').do('L5:still', 'shrug', {until: 'L5:step'}).walk('L5:step', [0.6, 2.2], {dur: 2.0, sneak: true}).do('L5:step', 'tremble', {expr: false}).expr('L5:step', 'pain');
  stamp('L5:busted', 'BUSTED', {y: 0.15, size: 170, until: 'L5:still-0.05'}); stamp('L5:still', 'STILL TRUE', {y: 0.15, size: 150, color: '#1f8a4c'});
  cam('L5', {set: c6, on: [-0.4, 2.0, 0], h: 6.2, off: [0, -0.07], from: [-12, 6], to: {h: 4.8, from: [4, 6]}, cut: 'zoom', dur: 1.8});
  cam('L5:still', {set: c6, on: k6, at: 'head', h: 2.0, off: [0, -0.08], from: [10, 4], to: {h: 1.7}, cut: 'zoom', dur: 1.6});
  cam('L5:step', {set: c6, on: k6, at: 'body', h: 3.4, off: [0, -0.07], from: [30, 6], to: {h: 3.0, from: [16, 6]}, cut: 'smooth', dur: 2.0});
};
