// HUMAN LIMIT 036 – knuckle crack = a gas cavity forming in the synovial fluid (Kawchuk et al., PLOS ONE 2015).
export default ({set, prop, body, person, cam, fx, card, stamp, label, counter, sfx, shake, obj, mesh, g, mat, flat, glass, cue}) => {
  const NAVY = {sky: ['#050a1c', '#0b1a3a', '#16305e'], key: ['#fff1e6', 2.4, 24, 34], hemi: ['#dfe8ff', '#3a2a40', 1.5], fog: ['#0b1a3a', 12, 50]};
  const K = [-0.1, 1.0, 0.12];
  // --- frame 0: glowing X-ray hand, one knuckle flashing, a bubble bursting into being
  const s0 = set.void({mood: NAVY, dust: false});
  const hand = body.hand({glass: true, color: '#58c4ff'}).at(0, 0, 0).curl(0, 0.35).curl(0.5, 0.05, 0.3);
  fx.glow(K, {color: '#ffd23f', size: 0.9, pulse: 0.5});
  const b0 = prop.bubble ? prop.bubble().at(K[0], K[1] - 0.1, K[2] + 0.05).size(0.001).grow(0.45, 0.22, 0.15, 'back') : null;
  fx.ring(0.45, K, {color: '#ffe27a', size: 0.9, dur: 0.4}); fx.burst(0.45, K, {n: 18, color: ['#ffffff', '#9fe3ff'], size: 0.025, speed: 1.6, grav: 0});
  sfx(0.45, 'pop', {level: 1.4}); shake(0.45, 0.25, 0.3);
  card(0, 'NOT BONES', {until: 'L1', y: 0.13, size: 160});
  cam(0, {on: [-0.05, 0.85, 0], h: 2.4, off: [0, -0.06], from: [-10, 6], to: {h: 1.9, from: [8, 4]}, dur: 1.8});
  cam('L0:not', {on: K, h: 0.9, from: [14, 8], to: {h: 0.75, from: [4, 4]}, cut: 'zoom'});

  // --- the joint up close: two bones, capsule, fluid
  const s1 = set.void({mood: NAVY, dust: false});
  const boneM = mat('#f3ead8', {rim: 0.6});
  const lower = obj([mesh(g.cap(0.22, 0.9, 24), boneM, {at: [0, -0.62, 0]}), mesh(g.ball(28), boneM, {size: [0.3, 0.2, 0.28], at: [0, -0.12, 0]})]).at(0, 1.0, 0);
  const upper = obj([mesh(g.cap(0.2, 0.9, 24), boneM, {at: [0, 0.62, 0]}), mesh(g.ball(28), boneM, {size: [0.28, 0.18, 0.26], at: [0, 0.12, 0]})]).at(0, 1.1, 0);
  upper.move('L3:pull', [0, 1.3, 0], 0.9, 'inOut');
  const caps = obj(mesh(g.ball(40), glass('#58c4ff', {power: 1.2, base: 0.08, edge: 0.9}), {size: [0.42, 0.42, 0.4]})).at(0, 1.08, 0);
  caps.mod((t, o) => { const u = Math.min(1, Math.max(0, (t - cue('L3:pull')) / 0.9)); o.s[1] *= 1 + u * 0.25; });
  const fluid = obj(mesh(g.ball(32), flat('#3fb4ff', {alpha: 0.35}), {ink: false, size: [0.33, 0.12, 0.3]})).at(0, 1.02, 0);
  fluid.mod((t, o) => { const u = Math.min(1, Math.max(0, (t - cue('L3:pull')) / 0.9)); o.s[1] *= 1 + u * 1.3; o.p[1] += u * 0.08; });
  const gas = obj(mesh(g.ball(32), mat('#fff3a8', {glow: 0.9}), {size: 0.075})).at(0, 1.1, 0.3).size(0.001);
  gas.grow('L1:gas', 1, 0.25, 'back').grow('L2', 0.001, 0.2).grow('L4:snaps', 1.8, 0.12, 'back');
  sfx('L1:gas', 'pop'); label('L1:gas+0.2', 'GAS', gas, {dx: 0.18, until: 'L2'});
  cam('L1', {set: s1, on: [0, 1.05, 0], h: 2.0, from: [-20, 6], to: {h: 1.6, from: [10, 4]}, cut: 'flash', dur: 2.2});
  label('L2:capsule', 'CAPSULE', caps, {dx: 0.3, until: 'L2:slippery'}); label('L2:slippery', 'SYNOVIAL FLUID', fluid, {dx: 0.3, until: 'L3'});
  cam('L2', {set: s1, on: [0, 1.05, 0], h: 1.5, from: [60, 10], to: {h: 1.3, from: [100, 6]}, cut: 'zoom', dur: 2.6});
  card('L3:pressure', 'PRESSURE ↓', {until: 'L4', y: 0.13, size: 140, style: 'blue'});
  sfx('L3:pull', 'creak', {level: 0.8});
  cam('L3', {set: s1, on: [0, 1.15, 0], h: 2.6, from: [-5, 4], to: {h: 2.2, from: [-15, 6]}, cut: 'zoom', dur: 2.6});
  // the snap
  fx.ring('L4:snaps', [0, 1.1, 0], {color: '#ffffff', size: 1.1, dur: 0.35}); fx.flash('L4:snaps'); shake('L4:snaps', 0.4, 0.3); sfx('L4:snaps', 'pop', {level: 1.6});
  card('L4:crack', 'CRACK!', {until: 'L5', y: 0.13, size: 190});
  cam('L4', {set: s1, on: [0, 1.12, 0], h: 1.3, from: [20, 8], to: {h: 1.0, from: [10, 4]}, cut: 'flash', dur: 1.2});
  cam('L4:that', {set: s1, on: [0, 1.12, 0], h: 2.0, from: [-30, 10], to: {h: 2.4, from: [-40, 10]}, cut: 'zoom'});

  // --- 2015: filmed in an MRI (loop back to the glowing hand)
  const s5 = set.void({mood: NAVY, dust: false});
  const h5 = body.hand({glass: true, color: '#58c4ff'}).at(0, 0, 0).curl(0, 0.05);
  const ring = obj([mesh(g.torus(1.25, 0.32, 360, 64), mat('#e8eef6', {rim: 0.6})), mesh(g.torus(1.0, 0.05, 360, 48), mat('#58c4ff', {glow: 0.9}))]).at(0, 0.9, -0.3).rot(0, 0, 0);
  ring.mod((t, o) => { o.r[2] += t * 12; });
  fx.glow(K, {color: '#ffd23f', size: 0.7, from: 'L5:crack', pulse: 0.5}); sfx('L5:crack', 'pop');
  card('L5:twenty', '2015 · MRI', {until: 'L5:each', y: 0.13, size: 140});
  counter('L5:each', {from: 0, to: 310, dur: 1.0, y: 0.13, size: 170, style: 'yellow', fmt: (n) => `< ${Math.round(n)} ms`});
  cam('L5', {set: s5, on: [0, 0.9, 0], h: 3.6, off: [0, -0.05], from: [-25, 8], to: {h: 3.0, from: [10, 5]}, cut: 'zoom', dur: 2.8});
  cam('L5:each', {set: s5, on: [-0.05, 0.85, 0], h: 2.4, off: [0, -0.06], from: [-10, 6], to: {h: 2.0, from: [8, 4]}, cut: 'smooth', dur: 3});
};
