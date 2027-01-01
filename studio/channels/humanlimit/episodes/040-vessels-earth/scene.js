// HumanLimit 040 – SOUNDS FAKE: laid end to end, one body's blood vessels (60,000+ miles) would go around the Earth more than twice.
export default ({set, body, prop, obj, mesh, g, mat, flat, cam, fx, card, stamp, counter, sfx, cue}) => {
  const RED = '#ff2a3a', BLUE = '#3a7bff';
  // --- space: Earth with a glowing red vessel winding around it twice (already half-way at frame 0)
  const s = set.space({});
  const R0 = 1.2;
  const earth = prop.earth({r: R0, spin: 10}).at(0, 0, 0);
  const C = [0, R0, 0], RR = 1.42, N = 170;
  const T1 = () => cue('L1:twice') + 0.35;
  const pre = () => 0.4 / 0.6 * T1();
  for (let i = 0; i < N; i++) {
    const u = i / (N - 1), th = u * 4 * Math.PI, ph = (28 - 56 * u) * Math.PI / 180;
    const p = [C[0] + RR * Math.cos(th), C[1] + RR * Math.sin(th) * Math.sin(ph), C[2] + RR * Math.sin(th) * Math.cos(ph)];
    const d = prop.ball(0.05, {color: RED}).at(...p);
    const ti = -pre() + u * (T1() + pre());
    if (ti > 0) d.size(0.001).grow(ti, 1, 0.12);
  }
  fx.glow([0, R0, 0], {color: '#ff5a5a', size: 3.2});
  card(0, 'AROUND EARTH', {until: 'L1-0.05', y: 0.13, size: 140, style: 'yellow'});
  cam(0, {set: s, on: [0, R0, 0], h: 4.0, from: [10, 18], to: {h: 3.6, from: [-10, 22]}, dur: cue('L0:circle'), off: [0, -0.03]});
  cam('L0:circle', {set: s, on: [RR * 0.7, R0 + 0.3, RR * 0.6], h: 1.6, from: [40, 20], cut: 'zoom', dur: cue('L1') - cue('L0:circle')});
  card('L1', 'TWICE', {until: 'L2-0.05', y: 0.13, size: 190, style: 'red'});
  cam('L1', {set: s, on: [0, R0, 0], h: 4.4, from: [-25, 35], to: {h: 4.0, from: [-15, 30]}, cut: 'whip', dur: cue('L2') - cue('L1'), off: [0, -0.03]});

  // --- heart with arteries (red, out) and veins (blue, back)
  const v = set.void({});
  const heart = body.heart({bpm: 80}).at(0, 0, 0).size(1.0);
  const paths = {
    a1: [[0.1, 0.9, 0.1], [0.7, 1.3, 0.2], [1.5, 1.5, 0.1], [2.4, 1.2, 0]],
    a2: [[0.1, 0.5, 0.1], [0.8, 0.3, 0.2], [1.6, -0.2, 0.1], [2.4, -0.4, 0]],
    v1: [[-2.4, 1.3, 0], [-1.5, 1.5, 0.1], [-0.7, 1.2, 0.2], [-0.1, 0.9, 0.1]],
    v2: [[-2.4, -0.4, 0], [-1.6, -0.2, 0.1], [-0.8, 0.3, 0.2], [-0.1, 0.5, 0.1]],
  };
  const along = (P, u) => { const n = P.length - 1, k = Math.min(n - 1, Math.floor(u * n)), f = u * n - k; return P[k].map((x, j) => x + (P[k + 1][j] - x) * f); };
  for (const [key, col, r] of [['a1', RED, 0.07], ['a2', RED, 0.07], ['v1', BLUE, 0.07], ['v2', BLUE, 0.07]]) {
    obj([mesh(g.tube(paths[key], r), mat(col, {glow: 0.35}))]).at(0, 0, 0);
    for (let j = 0; j < 4; j++) {
      const b = prop.ball(0.06, {color: key[0] === 'a' ? '#ffd0d0' : '#cfe0ff'}).at(0, 0, 0);
      b.mod((t, o) => { const u = ((t * 0.45 + j / 4) % 1); const p = along(paths[key], u); o.p[0] = p[0]; o.p[1] = p[1]; o.p[2] = p[2]; });
    }
  }
  sfx('L2', 'heartbeat', {level: 0.6, dur: 3});
  card('L2:arteries', 'ARTERIES: OUT', {until: 'L3-0.05', y: 0.13, size: 130, style: 'red'});
  cam('L2', {set: v, on: [0.9, 0.6, 0], h: 3.2, from: [15, 10], to: {h: 2.8, from: [5, 10]}, cut: 'zoom', dur: cue('L3') - cue('L2')});
  card('L3', 'VEINS: BACK', {until: 'L4-0.05', y: 0.13, size: 140, style: 'blue'});
  cam('L3', {set: v, on: [-0.9, 0.6, 0], h: 3.2, from: [-15, 10], to: {h: 2.8, from: [-5, 10]}, cut: 'whip', dur: cue('L4') - cue('L3')});

  // --- capillaries: a fine net linking a red and a blue vessel
  const cx = 0, cy = -3;
  obj([mesh(g.tube([[-1.2, cy + 0.8, 0], [0, cy + 0.9, 0], [1.2, cy + 0.8, 0]], 0.08), mat(RED, {glow: 0.35}))]).at(0, 0, 0);
  obj([mesh(g.tube([[-1.2, cy - 0.8, 0], [0, cy - 0.9, 0], [1.2, cy - 0.8, 0]], 0.08), mat(BLUE, {glow: 0.35}))]).at(0, 0, 0);
  const caps = [];
  for (let i = 0; i < 9; i++) {
    const x = -1.0 + i * 0.25, w = (i % 2 ? 0.12 : -0.12);
    const c = obj([mesh(g.tube([[x, cy + 0.82, 0], [x + w, cy + 0.3, 0.05], [x - w, cy - 0.3, 0.05], [x, cy - 0.82, 0]], 0.018), mat('#c05cff', {glow: 0.5}))]).at(0, 0, 0).hide(0).show(`L4:tiny+${(i * 0.08).toFixed(2)}`);
    caps.push(c);
  }
  card('L4:tiny', 'CAPILLARIES', {until: 'L5-0.05', y: 0.13, size: 130, style: 'white'});
  cam('L4', {set: v, on: [cx, cy, 0], h: 2.6, from: [0, 5], to: {h: 2.2, from: [8, 8]}, cut: 'zoom', dur: cue('L5') - cue('L4')});

  // --- 60,000 miles inside one glowing body
  const s2 = set.void({});
  const man = body.xray({color: '#ff5a6a'}).at(0, 0, 0);
  fx.glow([0, 1.0, 0.1], {color: RED, size: 1.6});
  counter('L5:sixty', {from: 0, to: 60000, dur: 1.6, y: 0.24, size: 130, style: 'plainYellow', fmt: (n) => Math.round(n).toLocaleString('en-US') + ' MILES', until: 'L6-0.05'});
  card('L5:inside', 'INSIDE YOU', {until: 'L6-0.05', y: 0.13, size: 150, style: 'yellow'});
  cam('L5', {set: s2, on: man, at: 'body', h: 2.9, from: [-10, 6], to: {h: 2.6, from: [5, 6]}, cut: 'flash', dur: cue('L6') - cue('L5'), off: [0, -0.12]});

  // --- loop back to the wrapped Earth
  card('L6', 'TWICE AROUND', {y: 0.13, size: 150, style: 'red'});
  cam('L6', {set: s, on: [0, R0, 0], h: 3.6, from: [-10, 22], to: {h: 4.0, from: [10, 18]}, cut: 'zoom', dur: 4.0, off: [0, -0.03]});
};
