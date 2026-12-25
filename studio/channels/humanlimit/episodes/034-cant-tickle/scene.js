// HUMAN LIMIT 034 – you can't tickle yourself: the brain predicts your own touch and cancels it.
export default ({set, prop, body, person, cam, fx, card, stamp, label, sfx, obj, mesh, g, mat, flat, cue}) => {
  const SKIN = '#f6b48f';
  const NAVY = {sky: ['#050a1c', '#0b1a3a', '#16305e'], key: ['#fff1e6', 2.4, 24, 34], hemi: ['#dfe8ff', '#3a2a40', 1.5], fog: ['#0b1a3a', 12, 50]};

  // --- hook: a feather sweeps over your palm, the brain above flashes CANCEL
  const s0 = set.void({mood: NAVY, dust: false});
  const hand = body.hand({skin: SKIN}).at(-0.25, -0.45, 0).curl(0, 0.08);
  const feather = (q, cx, cy, cz, sp) => q.mod((t, o) => { o.p[0] = cx + Math.sin(t * sp) * 0.22; o.p[1] = cy + Math.cos(t * sp * 2) * 0.05; o.p[2] = cz; o.r[2] = -35 + Math.sin(t * sp) * 18; });
  feather(prop.quill().size(0.75), -0.2, -0.03, 0.32, 5.5);
  const brain = body.brain({glow: 0.25}).at(0.52, 0.95, -0.1).size(0.55);
  brain.mod((t, o) => { o.r[1] += Math.sin(t * 0.9) * 10; });
  fx.glow([0.52, 1.2, -0.1], {color: '#ff3048', size: 1.3, pulse: 0.6});
  const X = (at, sz) => obj([mesh(g.box(0.34, 0.07, 0.05, 0.02), mat('#ff2d3d', {glow: 0.8}), {shadow: false, rot: [0, 0, 45]}), mesh(g.box(0.34, 0.07, 0.05, 0.02), mat('#ff2d3d', {glow: 0.8}), {shadow: false, rot: [0, 0, -45]})]).at(...at).size(sz);
  X([0.52, 1.22, 0.35], 0.9).pulse(0.12, 110);
  card(0, 'NO TICKLE', {until: 'L1-0.05', y: 0.13, size: 150});
  sfx(0.05, 'swish', {level: 0.6}); sfx(0.6, 'zap');
  cam(0, {on: [0, 0.75, 0], h: 3.3, from: [-12, 4], off: [0, -0.06], to: {h: 3.0, from: [10, 3]}, dur: 2.0});
  cam('L0:nothing', {on: [0.05, 0.15, 0.3], h: 1.4, from: [8, 6], cut: 'zoom'});

  // --- the signal never arrives: cancelled
  const s1 = set.void({mood: NAVY, dust: false});
  body.hand({skin: SKIN}).at(0, -1.6, 0).size(0.8).curl(0, 0.1);
  body.brain({glow: 0.3}).at(0, 1.0, -0.1).size(0.6);
  const nv = body.nerve([[0.0, -0.2, 0.15], [0.05, 0.25, 0.12], [-0.03, 0.7, 0.08], [0.0, 1.1, 0.05]], {r: 0.022, n: 4, speed: 1.6, color: '#ffd23f', on: false}).fire('L1', 'L1:cancels');
  X([0.0, 0.45, 0.25], 1.3).size(0.001).grow('L1:cancels', 1.3, 0.3);
  fx.glow([0, 0.45, 0.2], {color: '#ff3048', size: 1.2, from: 'L1:cancels', pulse: 0.5});
  sfx('L1:cancels', 'fail');
  card('L1:cancels', 'CANCELLED', {until: 'L2-0.05', y: 0.13, size: 140, style: 'red'});
  cam('L1', {set: s1, on: [0, 0.2, 0], h: 2.9, off: [0, -0.08], from: [20, 4], to: {h: 2.2, from: [-6, 3]}, dur: 2.0, cut: 'whip'});

  // --- the cerebellum predicts the touch
  const s2 = set.void({mood: NAVY, dust: false});
  body.xray({color: '#58c4ff'}).at(0, 0, 0);
  body.brain({glow: 0.35}).at(0, 1.575, 0.0).size(0.155);
  const cb = prop.ball(0.018, {color: '#ffd23f', glow: 0.9}).at(0, 1.53, -0.07).pulse(0.25, 120).size(0.001).grow('L2:cerebellum', 1, 0.3);
  fx.glow([0, 1.53, -0.07], {color: '#ffd23f', size: 0.15, from: 'L2:cerebellum', pulse: 0.5});
  label('L2:cerebellum', 'CEREBELLUM', [0, 1.53, -0.07], {dx: -200, dy: -300, size: 64, until: 'L3-0.05'});
  sfx('L2:cerebellum', 'ding', {f: 1050});
  card('L2:predicts', 'PREDICTED', {until: 'L3-0.05', y: 0.13, size: 140, style: 'plainYellow'});
  cam('L2', {set: s2, on: [0.1, 1.15, 0], h: 1.7, from: [30, 4], to: {h: 1.3, from: [55, 3], on: [0, 1.45, 0]}, dur: 1.6, cut: 'whip'});
  cam('L2:cerebellum', {set: s2, on: [0, 1.55, -0.03], h: 0.55, from: [80, 6], to: {h: 0.45}, dur: 1.6, cut: 'zoom'});

  // --- touch areas react much less
  const s3 = set.void({mood: NAVY, dust: false});
  body.brain({glow: 0.2}).at(0, 0, 0).size(1.0);
  const hot = prop.ball(0.1, {color: '#ff5a3d', glow: 0.9}).at(0.15, 0.72, 0.3);
  hot.mod((t, o) => { const u = Math.min(1, Math.max(0, (t - cue('L3:react')) / 0.9)); const k = 1 - 0.75 * u; o.s[0] *= k; o.s[1] *= k; o.s[2] *= k; });
  label('L3:touch', 'TOUCH AREA', [0.15, 0.72, 0.3], {dx: -200, dy: -280, size: 60, until: 'L4-0.05'});
  card('L3:less', 'MUCH LESS', {until: 'L4-0.05', y: 0.13, size: 140});
  sfx('L3:react', 'whoosh', {dur: 0.8});
  cam('L3', {set: s3, on: [0, 0.5, 0], h: 2.0, from: [-25, 15], to: {h: 1.7, from: [5, 12]}, dur: 2.4, cut: 'zoom'});

  // --- the robot with a tiny delay
  const lab = set.lab({});
  prop.table({w: 2.0, d: 1.0, h: 0.8, color: '#ffffff'}).at(0, 0, 0.2);
  const pal = person({skin: 'brown', hair: 'short', hairColor: '#1d140f', shirt: '#3fa9ff', pants: '#34477d'}).at(-0.75, 0, -0.45).face(35).expr('neutral');
  const bot = obj([mesh(g.box(0.5, 0.35, 0.4, 0.05), mat('#9aa7bd'), {at: [0, 0.18, 0]}), mesh(g.cyl(0.05, 0.05, 0.5, 12), mat('#c8d2de'), {at: [0, 0.55, 0]}), mesh(g.ball(), mat('#ff5a5f', {glow: 0.6}), {at: [0.15, 0.3, 0.21], size: 0.05}), mesh(g.ball(), mat('#4fd67a', {glow: 0.6}), {at: [0.0, 0.3, 0.21], size: 0.05})]).at(0.55, 0.8, 0.2);
  feather(prop.quill().size(0.45).show('L4'), 0.3, 1.25, 0.35, 4);
  const lever = prop.box(0.06, 0.3, 0.06, {color: '#ffd23f'}).at(-0.35, 0.95, 0.35);
  lever.mod((t, o) => { o.r[2] = Math.sin(t * 4) * 25; });
  pal.do('L4', 'reach', {until: 'L5'}).look('L4', [0.3, 1.1, 0.35]).expr('L4:delay', 'suspicious');
  card('L4:robot', 'ROBOT', {until: 'L4:delay-0.05', y: 0.13, size: 140, style: 'blue'});
  card('L4:delay', '+ TINY DELAY', {until: 'L5-0.05', y: 0.13, size: 120, style: 'plainYellow'});
  sfx('L4:robot', 'engine', {dur: 1.2, level: 0.5}); sfx('L4:delay', 'clock');
  cam('L4', {set: lab, on: [-0.2, 1.1, 0.0], h: 3.0, from: [12, 10], off: [0, -0.06], to: {h: 2.3, from: [-6, 8]}, dur: 2.0, cut: 'whip'});
  cam('L4:delay', {set: lab, on: [0.2, 1.1, 0.3], h: 1.2, from: [-20, 12], to: {h: 1.0}, dur: 1.5, cut: 'zoom'});

  // --- longer delay = more tickle; back to the hand (loop)
  pal.do('L5:more', 'laugh', {dur: 2.0}).expr('L5:more', 'laugh').look('L5:more', 'camera');
  card('L5:longer', 'LONGER = MORE TICKLISH', {until: 'L5.end+0.3', y: 0.13, size: 90, style: 'green'});
  sfx('L5:more', 'boing');
  cam('L5', {set: lab, on: pal, at: 'head', h: 1.6, from: [-25, 4], off: [0, -0.07], to: {h: 1.4}, dur: 1.8, cut: 'zoom'});
  cam('L5.end+0.3', {set: s0, on: [0, 1.45, 0], h: 3.3, from: [-12, 4], off: [0, -0.05], to: {h: 3.0, from: [0, 3]}, dur: 1.5, cut: 'smooth'});
};
