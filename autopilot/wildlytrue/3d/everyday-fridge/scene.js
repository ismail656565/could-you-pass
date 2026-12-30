// WILDLY TRUE – EVERYDAY SECRET: a fridge makes no cold; it moves heat from the food to the coils behind it.
export default ({set, prop, cam, fx, card, label, sfx, shake, obj, mesh, g, mat, flat, cue}) => {
  const W = '#f2f6fb', LIN = '#dfeefa', HOT = '#ff3b1f', COLD = '#3fb4ff';
  const zig = (z, x0, x1, y0, y1, n) => { const p = []; for (let i = 0; i <= n; i++) { const y = y0 + (y1 - y0) * i / n; p.push([i % 2 ? x1 : x0, y, z]); } return p; };
  // hollow fridge, front at +z, origin on the floor
  const fridge = (X, Z) => {
    const body = obj([
      mesh(g.box(0.06, 1.9, 0.78, 0.02), mat(W), {at: [-0.43, 0.95, 0]}),
      mesh(g.box(0.06, 1.9, 0.78, 0.02), mat(W), {at: [0.43, 0.95, 0]}),
      mesh(g.box(0.92, 0.06, 0.78, 0.02), mat(W), {at: [0, 1.87, 0]}),
      mesh(g.box(0.92, 0.22, 0.78, 0.02), mat(W), {at: [0, 0.11, 0]}),
      mesh(g.box(0.92, 1.9, 0.05, 0.01), mat(LIN), {at: [0, 0.95, -0.37]}),
      mesh(g.box(0.8, 0.03, 0.66, 0.01), mat('#cfe7f5', {alpha: 0.8}), {at: [0, 0.95, 0]}),
      mesh(g.tube(zig(-0.33, -0.32, 0.32, 1.25, 1.75, 7), 0.025, 8), mat(COLD, {glow: 0.6}), {}),
      mesh(g.tube(zig(-0.43, -0.34, 0.34, 0.35, 1.75, 13), 0.034, 10), mat('#3c3f47'), {}),
    ]).at(X, 0, Z);
    const coilsHot = obj([mesh(g.tube(zig(-0.435, -0.34, 0.34, 0.35, 1.75, 13), 0.042, 10), flat(HOT))]).at(X, 0, Z);
    const comp = obj([mesh(g.cyl(0.13, 0.13, 0.24, 24), mat('#22252c'), {at: [0, 0.14, 0]}), mesh(g.cyl(0.03, 0.03, 0.3, 10), mat('#8d949f'), {at: [0.1, 0.3, 0]})]).at(X + 0.2, 0, Z - 0.52);
    const door = obj([mesh(g.box(0.92, 1.86, 0.07, 0.03), mat(W), {at: [0.46, 0.95, 0]}), mesh(g.box(0.04, 0.5, 0.05, 0.02), mat('#8d949f'), {at: [0.82, 1.2, 0.06]})]).at(X - 0.46, 0, Z + 0.42);
    return {body, coilsHot, comp, door};
  };

  const X = 0.4, Z = 0.95;
  // --- frame 0: heat pouring out of the back, NO COLD
  const s = set.kitchen({});
  const F = fridge(X, Z);
  F.coilsHot.hide('L2').show('L4:release');
  fx.smoke(0, [X+0.00, 0.6, Z-0.55], {until: 'L2', color: '#ff5a2a', size: 0.36, rise: 2.4, spread: 0.4, glow: 1});
  fx.glow([X+0.00, 1.0, Z-0.50], {color: '#ff4a1a', size: 2.4, until: 'L2'});
  card(0, 'NO COLD', {until: 'L1-0.05', y: 0.13, size: 160});
  cam(0, {set: s, on: [X+0.00, 1.0, Z-0.40], h: 2.7, fov: 62, from: [-150, 14], to: {h: 2.3, from: [-130, 16]}, dur: 1.8, off: [0, -0.05]});
  cam('L0:anything', {set: s, on: [X+0.00, 0.9, Z-0.45], h: 2.0, fov: 62, from: [-120, 18], to: {h: 1.8, from: [-110, 20]}, cut: 'zoom', dur: 1.0, off: [0, -0.05]});
  sfx(0, 'wind', {level: 0.6, dur: 2});

  // --- it steals heat
  F.door.turn('L1', [0, -105, 0], 0.7);
  sfx('L1', 'creak', {level: 0.6});
  card('L1:steals', 'IT MOVES HEAT', {until: 'L2-0.05', y: 0.13, size: 130, style: 'white'});
  cam('L1', {set: s, on: [X+0.00, 1.0, Z+0.00], h: 2.9, from: [25, 8], to: {h: 2.4, from: [10, 10]}, cut: 'whip', dur: 1.4, off: [0, -0.04]});
  cam('L1:dumps', {set: s, on: [X+0.00, 1.0, Z-0.70], h: 2.4, fov: 62, from: [-140, 15], to: {h: 2.0, from: [-155, 18]}, cut: 'zoom', dur: cue('L2') - cue('L1:dumps'), off: [0, -0.04]});
  fx.smoke('L1:dumps', [X+0.00, 0.6, Z-0.55], {until: 'L2', color: '#ff5a2a', size: 0.4, rise: 2.0, spread: 0.3});

  // --- inside: food heat flows into the cold pipes
  const pz = prop.pizza().at(X, 0.97, Z - 0.15).size(0.55);
  prop.apple().at(X - 0.25, 0.97, Z - 0.25).size(0.6);
  fx.glow([X+0.00, 1.05, Z-0.15], {color: '#ff8a2a', size: 0.7, from: 'L2', until: 'L3'});
  for (let i = 0; i < 6; i++) {
    const b = prop.ball(0.035, {color: '#ff8a2a'}).at(X + (i % 3 - 1) * 0.12, 1.02, Z - 0.15).hide(0).show('L2:soaks');
    const t0 = cue('L2:soaks') + i * 0.18;
    b.move(t0, [X + (i % 3 - 1) * 0.2, 1.5, Z - 0.6], 0.9, 'inOut');
    b.hide(t0 + 1.0);
  }
  card('L2', 'COLD PIPES', {until: 'L2:soaks-0.05', y: 0.13, size: 130, style: 'blue'});
  card('L2:soaks', 'HEAT GOES IN', {until: 'L3-0.05', y: 0.13, size: 130, style: 'yellow', hl: 'HEAT'});
  cam('L2', {set: s, on: [X+0.00, 1.35, Z-0.30], h: 1.3, from: [8, 10], to: {h: 1.1, from: [-6, 8]}, cut: 'zoom', dur: 1.6});
  cam('L2:soaks', {set: s, on: [X+0.00, 1.2, Z-0.30], h: 1.2, from: [-10, 25], to: {h: 1.0, from: [5, 20]}, cut: 'smooth', dur: cue('L3') - cue('L2:soaks')});

  // --- compressor squeeze
  F.comp.shake('L3:squeezes', 1.2, 0.03);
  fx.glow([X+0.20, 0.2, Z-0.52], {color: '#ff4a1a', size: 0.9, from: 'L3:hotter', until: 'L4'});
  sfx('L3:squeezes', 'engine', {level: 0.8, dur: 1.4}); shake('L3:squeezes', 0.2, 0.4);
  card('L3', 'SQUEEZE', {until: 'L4-0.05', y: 0.13, size: 140, style: 'white'});
  cam('L3', {set: s, on: [X+0.20, 0.25, Z-0.55], h: 1.0, fov: 62, from: [-150, 10], to: {h: 0.85, from: [-160, 12]}, cut: 'whip', dur: cue('L4') - cue('L3')});

  // --- coils release heat into the kitchen
  fx.smoke('L4:release', [X+0.00, 0.7, Z-0.60], {until: 'L5', color: '#ff5a2a', size: 0.36, rise: 2.4, spread: 0.45});
  fx.glow([X+0.00, 1.0, Z-0.55], {color: '#ff4a1a', size: 2.2, from: 'L4:release', until: 'L5'});
  sfx('L4:release', 'whoosh');
  card('L4:release', 'HEAT OUT', {until: 'L5-0.05', y: 0.13, size: 150, style: 'red'});
  cam('L4', {set: s, on: [X+0.00, 1.0, Z-0.73], h: 1.6, fov: 62, from: [-170, 10], to: {h: 2.4, from: [-140, 14]}, cut: 'zoom', dur: cue('L5') - cue('L4')});

  // --- loop: back to frame 0
  fx.smoke('L5', [X+0.00, 0.6, Z-0.55], {until: 'END', color: '#ff5a2a', size: 0.36, rise: 2.4, spread: 0.4});
  fx.glow([X+0.00, 1.0, Z-0.50], {color: '#ff4a1a', size: 2.4, from: 'L5'});
  card('L5:pizza', "PIZZA'S HEAT", {y: 0.13, size: 140, style: 'yellow', hl: 'HEAT'});
  cam('L5', {set: s, on: [X+0.00, 1.0, Z-0.40], h: 2.2, fov: 62, from: [-110, 16], to: {h: 2.5, from: [-125, 14]}, cut: 'whip', dur: 1.6, off: [0, -0.05]});
  cam('L5:that', {set: s, on: [X+0.00, 1.0, Z-0.40], h: 2.3, fov: 62, from: [-130, 16], to: {h: 2.7, from: [-150, 14]}, cut: 'zoom', dur: 2.0, off: [0, -0.05]});
};
