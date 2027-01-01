// WILDLY TRUE – EVERYDAY SECRET: a toilet tank refills and stops by itself – a float rises with the water and closes the fill valve.
export default ({set, prop, cam, fx, card, sfx, obj, mesh, g, mat, flat, cue, label}) => {
  const WHITE = '#f4f6f8', WATER = '#3fb4ff', HOT = '#ff3b1f', YEL = '#ffd21f';
  const s = set.bathroom({});
  // toilet: base + bowl + seat, tank on top behind it
  const TB = 0.95, TW = 1.0, TH = 0.9, TD = 0.45;        // tank bottom, size
  obj([
    mesh(g.box(0.5, 0.45, 0.5, 0.05), mat(WHITE), {at: [0, 0.22, 0.45]}),
    mesh(g.lathe([[0.12, 0], [0.3, 0.05], [0.36, 0.25], [0.36, 0.3], [0.3, 0.3], [0.28, 0.1], [0, 0.1]]), mat(WHITE), {at: [0, 0.42, 0.55]}),
    mesh(g.box(1.1, 0.25, 0.5, 0.05), mat(WHITE), {at: [0, 0.82, 0]}),
  ]).at(0, 0, -1.6);
  const Z = -1.6;
  // glass cut-away tank
  obj([
    mesh(g.box(TW, 0.04, TD, 0.01), mat(WHITE), {at: [0, 0.02, 0]}),
    mesh(g.box(TW, TH, 0.02, 0.005), flat('#e6f7ff', {alpha: 0.15}), {at: [0, TH / 2, TD / 2]}),
    mesh(g.box(TW, TH, 0.03, 0.005), mat('#dfeef5'), {at: [0, TH / 2, -TD / 2]}),
    mesh(g.box(0.03, TH, TD, 0.005), mat('#dfeef5', {alpha: 0.5}), {at: [-TW / 2, TH / 2, 0]}),
    mesh(g.box(0.03, TH, TD, 0.005), mat('#dfeef5', {alpha: 0.5}), {at: [TW / 2, TH / 2, 0]}),
    mesh(g.box(TW + 0.06, 0.06, TD + 0.06, 0.02), mat(WHITE), {at: [0, TH + 0.03, 0]}),
  ]).at(0, TB, Z);

  // --- water level over time (0 … 0.74)
  const FULL = 0.74;
  const keys = () => [
    [0, 0.3], [cue('L1.end'), 0.52], [cue('L2:flush'), 0.55], [cue('L2:flush') + 1.1, 0.06],
    [cue('L3:fresh'), 0.08], [cue('L5:pushes'), FULL], [cue('L7') - 0.05, FULL], [cue('L7'), 0.2], [cue('END') + 2, 0.5],
  ];
  const level = (t) => {
    const k = keys();
    if (t <= k[0][0]) return k[0][1];
    for (let i = 1; i < k.length; i++) if (t <= k[i][0]) { const a = k[i - 1], b = k[i]; const u = (t - a[0]) / Math.max(0.001, b[0] - a[0]); return a[1] + (b[1] - a[1]) * u; }
    return k[k.length - 1][1];
  };
  const open = (t) => !((t >= cue('L2:flush') && t < cue('L3:opens')) || (t >= cue('L5:pushes') && t < cue('L7')));
  const W0 = TB + 0.04;
  const water = obj([mesh(g.box(TW - 0.05, 1, TD - 0.06, 0.005), flat(WATER, {alpha: 0.55}), {at: [0, 0.5, 0]})]).at(0, W0, Z);
  water.mod((t, o) => { o.s[1] = Math.max(0.01, level(t)); });
  // fill valve shaft (left) with head, float cup sliding on it
  const VX = -0.3;
  obj([
    mesh(g.cyl(0.03, 0.03, 0.78, 14), mat('#8a94a3'), {at: [0, 0.39, 0]}),
    mesh(g.box(0.16, 0.1, 0.12, 0.02), mat('#5b6472'), {at: [0, 0.8, 0]}),
  ]).at(VX, W0, Z);
  const float = obj([mesh(g.cyl(0.09, 0.09, 0.12, 24), flat(YEL))]).at(VX, W0 + 0.3, Z);
  float.mod((t, o) => { o.p[1] += level(t) - 0.3 - 0.04; });
  // incoming water stream from the valve head
  const stream = obj([mesh(g.cyl(0.025, 0.025, 1, 10), flat('#9fe1ff', {alpha: 0.85}), {at: [0, -0.5, 0]})]).at(VX + 0.1, W0 + 0.78, Z);
  stream.mod((t, o) => { const L = 0.78 - level(t); o.s[1] = open(t) ? Math.max(0.01, L) : 0.001; o.s[0] = o.s[2] = open(t) ? 1 : 0.001; });
  // overflow tube (right) and flapper (middle)
  const over = obj([mesh(g.cyl(0.045, 0.045, 0.8, 16), mat('#c9d3dd'), {at: [0, 0.4, 0]})]).at(0.3, W0, Z);
  const overHot = obj([mesh(g.cyl(0.06, 0.06, 0.82, 16), mat('#ff7a1a', {glow: 0.6}), {at: [0, 0.4, 0]})]).at(0.3, W0, Z).hide(0).show('L6:overflow').hide('L7');
  const flap = obj([mesh(g.cyl(0.1, 0.1, 0.03, 20), flat('#e8383d'))]).at(0.02, W0 + 0.02, Z);
  flap.mod((t, o) => { if (t >= cue('L2:flush') && t < cue('L2:flush') + 1.1) { o.p[1] += 0.08; o.r[2] = 35; } });

  // --- L0/L1 hook: tank refilling, float rising
  card(0, 'NO CHIP', {until: 'L1-0.05', y: 0.13, size: 160, style: 'yellow'});
  sfx(0, 'splash', {level: 0.4});
  cam(0, {set: s, on: [0, TB + 0.42, Z], h: 1.6, from: [12, 12], to: {h: 1.3, from: [4, 14]}, dur: 1.7, off: [0, -0.05]});
  cam('L0:no#2', {set: s, on: [VX + 0.05, W0 + 0.55, Z], h: 0.7, from: [25, 18], cut: 'zoom', dur: cue('L1') - cue('L0:no#2')});
  cam('L1', {set: s, on: [VX, W0 + 0.5, Z], h: 0.75, from: [-20, 15], cut: 'zoom', dur: cue('L2') - cue('L1')});
  card('L1:floating', 'FLOATING CUP', {until: 'L2-0.05', y: 0.13, size: 140, style: 'yellow'});
  // --- L2 flush: water and float drop
  const handle = obj([mesh(g.box(0.18, 0.04, 0.04, 0.01), mat('#c7ccd3'))]).at(-0.42, TB + TH - 0.08, Z + TD / 2 + 0.03);
  handle.mod((t, o) => { if (t >= cue('L2:flush') - 0.1 && t < cue('L2:flush') + 0.5) o.r[2] = -30; });
  sfx('L2:flush', 'splash', {level: 0.7});
  card('L2:flush', 'FLUSH!', {until: 'L3-0.05', y: 0.13, size: 150, style: 'blue'});
  cam('L2', {set: s, on: [0, TB + 0.4, Z], h: 1.5, from: [0, 8], to: {h: 1.35, from: [-8, 10]}, cut: 'whip', dur: cue('L3') - cue('L2')});
  // --- L3 valve opens, water rushes
  fx.ring('L3:opens', [VX + 0.1, W0 + 0.78, Z], {color: '#9fe1ff'});
  card('L3:opens', 'VALVE OPEN', {until: 'L4-0.05', y: 0.13, size: 140, style: 'green'});
  sfx('L3:opens', 'whoosh', {level: 0.5});
  cam('L3', {set: s, on: [VX + 0.05, W0 + 0.6, Z], h: 0.6, from: [25, 10], to: {h: 0.7, from: [10, 12]}, cut: 'zoom', dur: cue('L4') - cue('L3')});
  // --- L4 float rises
  card('L4:float', 'IT RISES', {until: 'L5-0.05', y: 0.13, size: 150, style: 'yellow'});
  cam('L4', {set: s, on: [VX, W0 + 0.45, Z], h: 1.0, from: [-15, 5], to: {h: 0.85, from: [-5, 8], on: [VX, W0 + 0.62, Z]}, cut: 'zoom', dur: cue('L5') - cue('L4')});
  // --- L5 shut
  fx.burst('L5:pushes', [VX, W0 + FULL + 0.04, Z + 0.1], {n: 10, color: YEL, shape: 'star', speed: 0.3, size: 0.05});
  sfx('L5:pushes', 'ding', {level: 0.6});
  card('L5:pushes', 'WATER OFF', {until: 'L6-0.05', y: 0.13, size: 150, style: 'red'});
  cam('L5', {set: s, on: [VX + 0.05, W0 + 0.72, Z], h: 0.55, from: [15, 15], to: {h: 0.5, from: [5, 15]}, cut: 'zoom', dur: cue('L6') - cue('L5')});
  // --- L6 overflow backup
  card('L6:overflow', 'BACKUP PIPE', {until: 'L7-0.05', y: 0.13, size: 140, style: 'white'});
  fx.glow([0.3, W0 + 0.8, Z], {color: '#ff8a2b', size: 0.35, from: 'L6:overflow'});
  cam('L6', {set: s, on: [0.3, W0 + 0.45, Z], h: 1.1, from: [20, 8], to: {h: 0.95, from: [10, 10]}, cut: 'whip', dur: cue('L6:sends') - cue('L6')});
  cam('L6:sends', {set: s, on: [0.15, TB + 0.35, Z], h: 1.7, from: [30, 20], to: {h: 1.5, from: [20, 18]}, cut: 'zoom', dur: cue('L7') - cue('L6:sends')});
  // --- L7 loop: refill again
  sfx('L7', 'splash', {level: 0.4});
  card('L7:listen', 'LISTEN', {y: 0.13, size: 160, style: 'yellow'});
  cam('L7', {set: s, on: [0, TB + 0.42, Z], h: 1.2, from: [4, 14], to: {h: 1.45, from: [12, 12]}, cut: 'zoom', dur: 3.5, off: [0, -0.05]});
};
