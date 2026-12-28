// HUMAN LIMIT 037 – stomach acid (HCl, pH ~1) vs the mucus-bicarbonate barrier. Science story, no advice.
export default ({set, body, prop, obj, mesh, g, mat, flat, cam, fx, card, label, sfx, shake, cue}) => {
  const ACID = '#7dff4a';
  const coinIn = (s, t0, t1) => {
    const c = prop.coin().size(0.3).at(0.2, 0.3, 0.12).spin(90);
    c.mod((t, o) => { const k = Math.min(1, Math.max(0, (t - cue(t0)) / (cue(t1) - cue(t0)))); o.s[0] *= 1 - 0.75 * k; o.s[1] *= 1 - 0.75 * k; o.s[2] *= 1 - 0.75 * k; });
    for (let i = 0; i < 16; i++) fx.burst(cue(t0) + i * 0.18, [0.2, 0.33, 0.15], {n: 6, color: ['#d8ffc0', '#ffffff'], shape: 'ball', speed: 0.6, size: 0.025, grav: -1.2});
    return c;
  };

  // --- frame 0: glowing glass stomach, a coin fizzing inside
  const s = set.void({});
  const st = body.stomach({glass: true, color: ACID}).at(0, 0, 0);
  fx.glow([0, 0.5, 0], {color: ACID, size: 1.2});
  coinIn(s, 0, 'L1');
  card(0, 'ACID INSIDE', {until: 'L1-0.05', y: 0.13, size: 150});
  sfx(0, 'zap', {level: 0.5}); sfx(0.6, 'sparkle', {level: 0.6});
  cam(0, {set: s, on: [0, 0.55, 0], h: 1.75, from: [-12, 6], to: {h: 1.45, from: [8, 4]}, dur: 1.6, off: [0, -0.05]});
  cam('L0:dissolve', {set: s, on: [0.2, 0.32, 0.12], h: 0.7, from: [10, 4], to: {h: 0.42, from: [-6, 2]}, cut: 'zoom', off: [0, -0.04]});

  // --- why doesn't it digest itself? X-ray person, stomach glowing
  const x = set.void({});
  const xr = body.xray().at(0, 0, 0);
  const st2 = body.stomach({glass: true, color: ACID}).size(0.24).at(0.03, 1.02, 0.06);
  card('L1:digest', 'WHY NO DAMAGE?', {until: 'L2-0.05', y: 0.13, size: 130, style: 'white'});
  sfx('L1:digest', 'riser', {level: 0.5});
  cam('L1', {set: x, on: [0, 1.0, 0], h: 2.3, from: [-20, 4], to: {h: 0.9, from: [0, 2], on: [0.03, 1.15, 0.06]}, cut: 'whip', dur: cue('L2') - cue('L1')});

  // --- hydrochloric acid, pH about 1
  const a = set.void({});
  body.stomach({glass: true, color: ACID}).at(0, 0, 0);
  for (let i = 0; i < 24; i++) fx.burst(cue('L2') + i * 0.14, [((i * 37) % 9) / 30 - 0.1, 0.35 + (i % 5) * 0.06, 0.05], {n: 3, color: ['#d8ffc0'], shape: 'ball', speed: 0.4, size: 0.02, grav: -1});
  card('L2', 'HYDROCHLORIC ACID', {until: 'L3-0.05', y: 0.13, size: 110, style: 'green'});
  card('L2:ph', 'pH ≈ 1', {until: 'L3-0.05', y: 0.21, size: 140, style: 'yellow'});
  sfx('L2:ph', 'ding');
  cam('L2', {set: a, on: [0, 0.5, 0], h: 1.3, from: [30, 10], to: {h: 1.0, from: [10, 6]}, cut: 'zoom', dur: cue('L3') - cue('L2'), off: [0, -0.05]});

  // --- the wall: pink lining, cells, mucus layer
  const w = set.void({});
  const cells = [...Array(9)].map((_, i) => prop.ball(0.17, {color: '#ff8d9a'}).at(-1.6 + i * 0.4, 0.55, 0));
  const wall = obj([mesh(g.box(4, 0.5, 1.2, 0.04), mat('#e2667a'), {at: [0, 0.25, 0]})]);
  const mucus = obj([mesh(g.box(4, 0.32, 1.2, 0.1), mat('#fff3c8', {alpha: 0.82}), {at: [0, 0.82, 0]})]).at(0, 0, 0);
  mucus.mod((t, o) => { const k = Math.min(1, Math.max(0, (t - cue('L3:coat')) / 1.0)); o.s[1] *= 0.02 + 0.98 * k; o.p[1] += (1 - k) * 0.6; });
  const drops = [...Array(10)].map((_, i) => prop.ball(0.055, {color: ACID}).at(-1.5 + i * 0.33, 2.4 + (i % 3) * 0.3, 0.1));
  drops.forEach((d, i) => { d.move(`L3+${0.15 * i}`, [-1.5 + i * 0.33, 1.02, 0.1], 0.9, 'in'); d.hide(`L4:neutralizes+${0.08 * i}`); });
  label('L3:sticky', 'MUCUS', mucus, {dx: 0, dy: 0.95, until: 'L4-0.05'});
  label('L3:wall', 'STOMACH WALL', wall, {dx: 0, dy: -0.25, until: 'L4-0.05'});
  card('L3', 'THE SHIELD', {until: 'L4-0.05', y: 0.13, size: 140, style: 'white'});
  sfx('L3:coat', 'swish');
  cam('L3', {set: w, on: [0, 0.9, 0], h: 3.0, from: [0, 8], to: {h: 2.5, from: [-10, 6]}, cut: 'flash', dur: cue('L4') - cue('L3'), off: [0, -0.04]});

  // --- bicarbonate neutralizes the acid that gets in
  const bc = [...Array(14)].map((_, i) => prop.ball(0.04, {color: '#5fb8ff'}).at(-1.7 + i * 0.26, 0.82 + ((i * 7) % 3 - 1) * 0.07, 0.35).hide(0).show(`L4:bicarbonate+${0.05 * i}`).bob(0.03, 1.2));
  for (let i = 0; i < 10; i++) fx.burst(cue('L4:neutralizes') + i * 0.08, [-1.5 + i * 0.33, 1.0, 0.1], {n: 6, color: ['#bfe4ff', '#ffffff'], shape: 'star', speed: 1.2, size: 0.04, grav: 0});
  sfx('L4:neutralizes', 'sparkle');
  card('L4:bicarbonate', 'BICARBONATE', {until: 'L4:neutralizes-0.05', y: 0.13, size: 130, style: 'blue'});
  card('L4:neutralizes', 'ACID NEUTRALIZED', {until: 'L5-0.05', y: 0.13, size: 120, style: 'green'});
  cam('L4', {set: w, on: [-0.4, 0.9, 0.2], h: 1.5, from: [20, 10], to: {h: 1.3, from: [5, 8]}, cut: 'zoom', dur: cue('L4:neutralizes') - cue('L4')});
  cam('L4:neutralizes', {set: w, on: [0, 0.95, 0.1], h: 2.4, from: [-15, 14], to: {h: 2.1, from: [5, 10]}, cut: 'zoom', dur: cue('L5') - cue('L4:neutralizes')});

  // --- the lining keeps renewing the shield
  const r = set.void({});
  obj([mesh(g.box(4, 0.5, 1.2, 0.04), mat('#e2667a'), {at: [0, 0.25, 0]})]);
  const m2 = obj([mesh(g.box(4, 0.32, 1.2, 0.1), mat('#fff3c8', {alpha: 0.82}), {at: [0, 0.82, 0]})]);
  [...Array(9)].forEach((_, i) => prop.ball(0.17, {color: '#ff9fb0'}).at(-1.6 + i * 0.4, 0.55, 0.05).size(0.001).grow(`L5+${0.18 * i}`, 1, 0.35, 'back'));
  m2.pulse(0.03, 70);
  card('L5:renewing', 'ALWAYS RENEWING', {until: 'L6-0.05', y: 0.13, size: 120, style: 'yellow'});
  sfx('L5', 'pop', {level: 0.5});
  cam('L5', {set: r, on: [0, 0.7, 0], h: 2.6, from: [25, 18], to: {h: 2.0, from: [0, 12]}, cut: 'whip', dur: cue('L6') - cue('L5'), off: [0, -0.04]});

  // --- loop: back to the fizzing stomach
  const e = set.void({});
  body.stomach({glass: true, color: ACID}).at(0, 0, 0);
  fx.glow([0, 0.5, 0], {color: ACID, size: 1.2});
  coinIn(e, 'L6', 'END');
  card('L6:shield', 'ACID INSIDE', {y: 0.13, size: 150});
  cam('L6', {set: e, on: [0, 0.55, 0], h: 0.9, from: [8, 4], to: {h: 1.75, from: [-12, 6]}, cut: 'zoom', dur: 2.6, off: [0, -0.05]});
};
