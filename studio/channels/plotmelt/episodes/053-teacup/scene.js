// PlotMelt 053 – QUIET OBJECT MYSTERY: a full, steaming teacup nobody poured; the empty chair creaks; the tea ripples. Calm still life.
export default ({set, prop, cam, fx, card, sfx, obj, mesh, g, mat, flat, cue}) => {
  card(0, 'THE TEACUP IS FULL.', {y: 0.11, size: 80, style: 'white', font: 'Alfa', rot: 0, maxW: 0.94});
  const s = set.kitchen({});
  const TY = 0.8, CX = 0, CZ = 0.35;
  s.lamp({at: [-0.6, TY + 1.1, CZ + 0.6], color: '#ffe2b0', power: 1.0, reach: 4});
  // own wooden table
  obj([
    mesh(g.box(1.6, 0.06, 1.0, 0.02), mat('#b07a4a'), {at: [0, TY - 0.03, 0]}),
    ...[[-0.7, -0.42], [0.7, -0.42], [-0.7, 0.42], [0.7, 0.42]].map(([x, z]) => mesh(g.box(0.07, TY - 0.06, 0.07, 0.01), mat('#8a5a33'), {at: [x, (TY - 0.06) / 2, z]})),
    mesh(g.box(1.2, 0.005, 0.5, 0.0), mat('#f3e6cf'), {at: [0, TY + 0.003, 0.05]}),
  ]).at(0, 0, CZ - 0.2);
  // saucer + cup + tea surface + handle
  obj([
    mesh(g.cyl(0.13, 0.11, 0.015, 40), mat('#fbfbf7'), {at: [0, 0.008, 0]}),
    mesh(g.lathe([[0.04, 0], [0.065, 0.01], [0.085, 0.06], [0.095, 0.1], [0.088, 0.1], [0.078, 0.06], [0.0, 0.012]]), mat('#fbfbf7'), {at: [0, 0.015, 0]}),
    mesh(g.torus(0.03, 0.009, 1), mat('#fbfbf7'), {at: [0.1, 0.075, 0], rot: [0, 0, 0]}),
  ]).at(CX, TY, CZ);
  const tea = obj([mesh(g.cyl(0.083, 0.083, 0.006, 40), flat('#a0562a'))]).at(CX, TY + 0.1, CZ);
  tea.shake('L5:rippled', 1.2, 0.004);
  // cold teapot behind
  obj([
    mesh(g.ball(32), mat('#5f8fb0'), {size: 0.14, at: [0, 0.13, 0]}),
    mesh(g.cyl(0.05, 0.05, 0.03, 20), mat('#5f8fb0'), {at: [0, 0.27, 0]}),
    mesh(g.ball(16), mat('#5f8fb0'), {size: 0.025, at: [0, 0.3, 0]}),
    mesh(g.cyl(0.018, 0.03, 0.16, 12), mat('#5f8fb0'), {at: [0.16, 0.16, 0], rot: [0, 0, -50]}),
    mesh(g.torus(0.06, 0.014, 1), mat('#5f8fb0'), {at: [-0.15, 0.15, 0]}),
  ]).at(CX - 0.45, TY, CZ - 0.2);
  // the empty chair on the other side
  const CW = '#9b5f34';
  const chair = obj([
    mesh(g.box(0.5, 0.05, 0.45, 0.01), mat(CW), {at: [0, 0.48, 0]}),
    ...[[-0.21, -0.19], [0.21, -0.19], [-0.21, 0.19], [0.21, 0.19]].map(([x, z]) => mesh(g.box(0.045, 0.48, 0.045, 0.005), mat(CW), {at: [x, 0.24, z]})),
    mesh(g.box(0.045, 0.75, 0.045, 0.005), mat(CW), {at: [-0.21, 0.86, -0.2]}),
    mesh(g.box(0.045, 0.75, 0.045, 0.005), mat(CW), {at: [0.21, 0.86, -0.2]}),
    mesh(g.box(0.46, 0.16, 0.03, 0.01), mat(CW), {at: [0, 1.15, -0.2]}),
    mesh(g.box(0.46, 0.06, 0.03, 0.01), mat(CW), {at: [0, 0.9, -0.2]}),
  ]).at(CX + 0.1, 0, CZ - 0.75);
  chair.shake('L4:creaked', 0.5, 0.01);
  sfx('L4:creaked', 'creak', {level: 0.5});
  // steam rising the whole time
  fx.smoke(0, [CX, TY + 0.11, CZ], {color: '#ffffff', size: 0.05, rise: 0.35, spread: 0.02, until: 'END'});
  // ripple
  fx.ring('L5:rippled', [CX, TY + 0.105, CZ], {color: '#ffd9a8'});
  fx.ring('L5:rippled+0.5', [CX, TY + 0.105, CZ], {color: '#ffd9a8'});
  // ripples: a light disc under a tea-coloured disc, both widening from the centre
  for (const [i, d] of [[0, 0], [1, 0.5], [2, 1.0]]) {
    const t0 = () => cue('L5:rippled') + d;
    const u = (t) => Math.min(1, Math.max(0, (t - t0()) / 1.3));
    const on = (t) => t >= t0() && t < t0() + 1.3;
    const lite = obj([mesh(g.cyl(0.08, 0.08, 0.002, 40), flat('#f3c99a'))]).at(CX, TY + 0.1035 + i * 0.0004, CZ);
    lite.mod((t, o) => { const k = on(t) ? 0.05 + 0.95 * u(t) : 0.001; o.s[0] = o.s[2] = k; });
    const inner = obj([mesh(g.cyl(0.08, 0.08, 0.002, 40), flat('#a0562a'))]).at(CX, TY + 0.1045 + i * 0.0004, CZ);
    inner.mod((t, o) => { const k = on(t) ? Math.max(0.001, 0.05 + 0.95 * u(t) - 0.09) : 0.001; o.s[0] = o.s[2] = k; });
  }
  sfx('L5:rippled', 'sparkle', {level: 0.35});

  // calm shots
  cam(0, {set: s, on: [CX, TY + 0.12, CZ], h: 0.6, from: [-8, 14], to: {h: 0.5, from: [6, 16]}, dur: cue('L0:nobody'), off: [0, -0.06]});
  cam('L0:nobody', {set: s, on: [CX, TY + 0.1, CZ], h: 0.38, from: [14, 35], to: {h: 0.34, from: [4, 38]}, cut: 'smooth', dur: cue('L1') - cue('L0:nobody')});
  cam('L1', {set: s, on: [CX - 0.35, TY + 0.15, CZ - 0.15], h: 0.8, from: [-20, 12], to: {h: 0.7, from: [-10, 12]}, cut: 'smooth', dur: cue('L2') - cue('L1')});
  cam('L2', {set: s, on: [CX, TY + 0.2, CZ], h: 0.45, from: [0, 8], to: {h: 0.4, from: [5, 8]}, cut: 'smooth', dur: cue('L3') - cue('L2')});
  cam('L3', {set: s, on: [CX, TY + 0.1, CZ - 0.4], h: 1.6, from: [0, 14], to: {h: 1.4, from: [3, 12]}, cut: 'smooth', dur: cue('L4') - cue('L3'), off: [0, -0.04]});
  cam('L4', {set: s, on: [CX + 0.1, 0.95, CZ - 0.9], h: 1.1, from: [-8, 12], to: {h: 0.95, from: [0, 12]}, cut: 'smooth', dur: cue('L5') - cue('L4')});
  cam('L5', {set: s, on: [CX, TY + 0.1, CZ], h: 0.32, from: [0, 45], to: {h: 0.28, from: [4, 50]}, cut: 'smooth', dur: cue('L5:like') - cue('L5')});
  cam('L5:like', {set: s, on: [CX, TY + 0.12, CZ], h: 0.5, from: [6, 16], to: {h: 0.6, from: [-8, 14]}, cut: 'smooth', dur: 3.5, off: [0, -0.06]});
};
