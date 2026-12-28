// WILDLY TRUE – LOOK-ALIKE DANGER: coral snake vs scarlet kingsnake; the rhyme only fits North American coral snakes.
export default ({set, prop, cam, fx, card, label, sfx, shake, obj, mesh, g, mat, flat, cue}) => {
  const R = '#e0262e', Y = '#ffd23f', K = '#16131c';
  // own snake lying on the ground, body along z (tail at -z, head at +z), bands as tube slices
  const snake = (pattern, head, seed = 0) => {
    const P = (u) => [Math.sin(u * 9.4 + seed) * 0.22, 0.09, -1.55 + u * 3.0];
    const parts = [], n = 30;
    for (let i = 0; i < n; i++) {
      const c = pattern[i % pattern.length], u0 = i / n, u1 = (i + 1.05) / n;
      const pts = [0, 0.25, 0.5, 0.75, 1].map((k) => P(u0 + (u1 - u0) * k));
      const r = 0.085 * Math.min(1, 0.35 + u0 * 4) * (u0 > 0.93 ? 0.85 : 1);
      parts.push(mesh(g.tube(pts, r, 8), mat(c, {rim: 0.4})));
    }
    const hp = P(1.0);
    parts.push(mesh(g.ball(24), mat(head, {rim: 0.4}), {size: [0.11, 0.075, 0.15], at: [hp[0], 0.1, hp[2] + 0.06]}));
    for (const s of [-1, 1]) parts.push(mesh(g.ball(12), flat('#f6f2e8'), {ink: false, size: 0.024, at: [hp[0] + s * 0.07, 0.15, hp[2] + 0.09]}), mesh(g.ball(10), flat('#000000'), {ink: false, size: 0.013, at: [hp[0] + s * 0.078, 0.16, hp[2] + 0.11]}));
    const q = obj(parts);
    q.mod((t, p) => { p.p[0] += Math.sin(t * 2.2 + seed) * 0.05; p.r[1] += Math.sin(t * 2.2 + seed) * 4; p.p[2] += Math.sin(t * 1.1 + seed) * 0.04; });
    return q;
  };
  const CORAL = [R, R, Y, K, K, Y];   // red touches yellow
  const KING = [R, R, K, Y, Y, K];    // red touches black

  // --- frame 0: both snakes side by side, WHICH ONE?
  const s = set.forest({});
  const coral = snake(CORAL, K, 0).at(-0.42, 0, 0);
  const king = snake(KING, R, 1.7).at(0.42, 0, 0);
  card(0, 'WHICH ONE?', {until: 'L1-0.05', y: 0.13, size: 150});
  cam(0, {set: s, on: [0, 0, 0.3], h: 3.9, from: [0, 62], to: {h: 3.3, from: [6, 68]}, dur: 1.4, off: [0, -0.06]});
  cam('L0:harmless', {set: s, on: [0, 0.1, 1.0], h: 1.9, from: [-14, 40], to: {h: 1.6, from: [10, 45]}, cut: 'zoom', dur: 1.4, off: [0, -0.05]});
  sfx('L0:deadly', 'impact');

  // --- the US rhyme
  cam('L1', {set: s, on: [0, 0, 0], h: 3.6, from: [40, 35], to: {h: 3.0, from: [-10, 50]}, cut: 'whip', dur: cue('L2') - cue('L1'), off: [0, -0.05]});
  card('L1:rhyme', 'THE US RHYME', {until: 'L2-0.05', y: 0.13, size: 130, style: 'white'});

  // --- red touches yellow
  cam('L2', {set: s, on: [-0.42, 0.1, 0.2], h: 1.2, from: [-8, 45], to: {h: 1.0, from: [6, 50]}, cut: 'zoom', dur: 1.6});
  card('L2', 'RED + YELLOW', {until: 'L3-0.05', y: 0.13, size: 130, style: 'yellow', hl: 'YELLOW'});
  card('L2:venomous', 'VENOMOUS', {until: 'L3-0.05', y: 0.22, size: 110, style: 'red'});
  sfx('L2:venomous', 'alarm', {level: 0.6}); shake('L2:venomous', 0.3, 0.3);

  // --- red touches black
  cam('L3', {set: s, on: [0.42, 0.1, 0.2], h: 1.2, from: [8, 45], to: {h: 1.0, from: [-6, 50]}, cut: 'zoom', dur: 1.6});
  card('L3', 'RED + BLACK', {until: 'L4-0.05', y: 0.13, size: 130, style: 'black'});
  card('L3:harmless', 'HARMLESS', {until: 'L4-0.05', y: 0.22, size: 110, style: 'green'});
  sfx('L3:harmless', 'ding');

  // --- heads: black nose vs red nose
  cam('L4', {set: s, on: [-0.3, 0.12, 1.5], h: 1.0, from: [-6, 30], to: {h: 0.9, from: [0, 34]}, cut: 'zoom', dur: 1.8});
  cam('L4:copycat', {set: s, on: [0, 0.12, 1.45], h: 1.3, from: [6, 32], to: {h: 1.1, from: [0, 36]}, cut: 'zoom', dur: cue('L5') - cue('L4:copycat')});
  const hc = prop.ball(0.01, {color: K}).at(-0.41, 0.12, 1.6), hk = prop.ball(0.01, {color: R}).at(0.2, 0.12, 1.6);
  label('L4:black', 'BLACK NOSE', hc, {dx: 0, dy: 0.15, until: 'L5-0.05'});
  label('L4:copycat', 'RED NOSE', hk, {dx: 0, dy: 0.15, until: 'L5-0.05'});
  card('L4', 'CHECK THE NOSE', {until: 'L5-0.05', y: 0.13, size: 120, style: 'white'});

  // --- Central / South America: the rhyme fails
  const j = set.forest({mood: 'golden'});
  for (const [x, z] of [[-1.6, -1.8], [1.7, -2.2], [-2.2, 0.6], [2.1, 0.9]]) prop.tree({kind: 'palm'}).at(x, 0, z);
  const south = snake([R, R, K, K, Y, K], K, 3.1).at(0, 0, 0);
  card('L5', 'RHYME FAILS', {until: 'L6-0.05', y: 0.13, size: 140, style: 'red'});
  sfx('L5:fail', 'fail');
  cam('L5', {set: j, on: [0, 0, 0.2], h: 4.2, from: [25, 30], to: {h: 3.0, from: [0, 55]}, cut: 'whip', dur: cue('L6') - cue('L5'), off: [0, -0.05]});

  cam('L6', {set: j, on: [0, 0.1, 0.6], h: 1.4, from: [-10, 40], to: {h: 1.15, from: [8, 45]}, cut: 'zoom', dur: cue('L7') - cue('L6')});
  card('L6', 'RED + BLACK', {until: 'L6:venomous-0.05', y: 0.13, size: 130, style: 'black'});
  card('L6:venomous', 'VENOMOUS TOO', {until: 'L7-0.05', y: 0.13, size: 130, style: 'red'});
  fx.flash('L6:venomous'); sfx('L6:venomous', 'impact'); shake('L6:venomous', 0.5, 0.35);

  // --- loop: back to frame 0
  const e = set.forest({});
  snake(CORAL, K, 0).at(-0.42, 0, 0); snake(KING, R, 1.7).at(0.42, 0, 0);
  card('L7:never', 'NEVER TOUCH', {y: 0.13, size: 150, style: 'red'});
  cam('L7', {set: e, on: [0, 0.1, 1.2], h: 1.6, from: [-10, 45], to: {h: 1.9, from: [6, 50]}, cut: 'whip', dur: 1.6, off: [0, -0.05]});
  cam('L7:never', {set: e, on: [0, 0, 0.3], h: 2.8, from: [-6, 55], to: {h: 3.9, from: [0, 62]}, cut: 'zoom', dur: 2.2, off: [0, -0.06]});
};
