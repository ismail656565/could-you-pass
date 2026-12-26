// HUMAN LIMIT 035 – the picture on your retina is upside down; the brain flips it.
export default ({set, prop, body, person, cam, fx, card, label, sfx, shake, obj, mesh, g, mat, glass, flat, THREE, cue, clamp}) => {
  const NAVY = {sky: ['#050a2a', '#0d1f5c', '#2a5bd6'], key: ['#fff1dc', 2.4, 30, 30], hemi: ['#bfe0ff', '#3a2a7a', 1.5], fog: ['#1a3a9a', 9, 30]};
  // --- eye cut open, side view: looks to +x, centre at y = 1
  const eyeSet = (draw) => {
    const s = set.void({mood: NAVY, dust: false});
    obj([mesh(g.ball(56), glass('#7fd0ff', {power: 2.0, base: 0.05, edge: 0.9}), {size: 0.55}),
      mesh(g.half(48), flat('#ff3f6a', {alpha: 0.3}), {ink: false, size: 0.53, rot: [0, 0, 90]}),
      mesh(g.ball(32), mat('#bfe8ff', {glow: 0.4, rim: 1}), {size: [0.07, 0.2, 0.2], at: [0.42, 0, 0]}),
      mesh(g.cyl(0.05, 0.06, 0.6, 16), mat('#ff9ab0'), {at: [-0.78, -0.08, -0.1], rot: [0, 0, 80]})]).at(0, 1, 0)
      .mod((t, o) => { o.r[1] += Math.sin(t * 0.9) * 4; });
    const tree = prop.tree({kind: 'round'}).size(0.4).at(1.6, 0.52, 0);
    const mini = prop.tree({kind: 'round', color: '#7dff6a'}).size(0.26).rot(0, 0, 180).at(-0.38, 1.31, 0.05).size(0.001);
    fx.glow([-0.42, 1, -0.05], {color: '#7dff6a', size: 0.35, from: 0, pulse: 0.3});
    const rays = [[[1.6, 1.45, 0], [0.42, 1, 0], [-0.4, 0.69, 0]], [[1.6, 0.55, 0], [0.42, 1, 0], [-0.4, 1.31, 0]]];
    rays.forEach(([a, b, c], i) => { prop.beam(a, b, {color: '#ffd23f', r: 0.018}).draw(draw + i * 0.1); prop.beam(b, c, {color: '#ffd23f', r: 0.018}).draw(draw + 0.3 + i * 0.1); });
    return {s, tree, mini};
  };
  const A = eyeSet(0);
  A.mini.size(0.26).squash(0.35);
  sfx(0.02, 'whoosh', {dur: 0.6}); sfx(0.4, 'pop');
  card(0, 'UPSIDE DOWN', {until: 'L1-0.1', y: 0.13, size: 150});
  cam(0, {set: A.s, on: [-0.05, 1.0, 0], h: 2.0, from: [-14, 6], to: {h: 1.8, from: [4, 5]}, dur: 1.3, ease: 'inOut'});
  cam('L0:upside', {set: A.s, on: [0.62, 1.0, 0], h: 4.6, from: [-6, 8], off: [0, -0.04], to: {h: 4.4, from: [6, 6]}, dur: 1.2, cut: 'zoom'});

  // --- the brain flips it
  const bs = set.void({mood: NAVY, dust: false});
  body.brain({glow: 0.35}).at(0, 0.3, -0.4).size(1.0).mod((t, o) => { o.r[1] += Math.sin(t * 1.2) * 10; });
  const flipT = prop.tree({kind: 'round', color: '#7dff6a'}).size(0.3).at(0, 1.92, 0.3).rot(0, 0, 180).turn('L1:flips', [0, 0, -180], 0.6, 'back');
  sfx('L1:flips', 'swish'); fx.burst('L1:flips+0.5', [0, 1.7, 0.3], {n: 18, color: '#ffd23f', shape: 'star'});
  cam('L1', {set: bs, on: [0, 1.15, 0], h: 2.9, from: [-14, 8], to: {h: 2.2, from: [10, 5]}, dur: 1.4, cut: 'zoom'});

  // --- lens bends the light
  const B = eyeSet(cue('L2:bends') - 0.1);
  label('L2:lens', 'LENS', [0.45, 1.25, 0.1], {dx: 60, dy: -330, size: 80, style: 'yellow', until: 'L2:retina-0.05'});
  label('L2:retina', 'RETINA', [-0.5, 1.25, 0.1], {dx: -40, dy: -330, size: 80, style: 'yellow', until: 'L3-0.05'});
  B.mini.grow('L2:retina', 0.26, 0.4, 'back');
  cam('L2', {set: B.s, on: [0.62, 1.0, 0], h: 4.4, from: [4, 10], to: {h: 2.4, on: [0.4, 1.0, 0], from: [-6, 6]}, dur: 1.6, cut: 'zoom'});
  cam('L2:retina', {set: B.s, on: [-0.2, 1.0, 0], h: 1.9, from: [-16, 6], to: {h: 1.5, from: [-4, 4]}, dur: 1.2, cut: 'zoom'});

  // --- signals to the back of the brain
  const lab = set.void();
  body.xray({color: '#58c4ff'}).at(0, 0, 0);
  body.nerve([[0.04, 1.66, 0.09], [0.03, 1.69, 0.02], [0.02, 1.68, -0.05], [0.0, 1.65, -0.11]], {r: 0.012, n: 5, speed: 1.4, on: false}).fire('L3-0.05');
  sfx('L3:signals', 'zap');
  cam('L3', {set: lab, on: [0, 1.6, 0], h: 0.9, from: [70, 4], to: {h: 0.75, from: [95, 3]}, dur: 1.2, cut: 'whip'});
  // you in a field, the tree upright
  const fld = set.field({trees: 6});
  const you = person({skin: 'tan', hair: 'curly', hairColor: '#2b1a14', shirt: '#ff8a3d', pants: '#34477d'}).at(-0.7, 0, 0.6).face(40).expr('happy').look('L3:world', [1.2, 1.4, -0.6]);
  prop.tree({kind: 'round'}).at(1.2, 0, -0.6).pop('L3:world');
  cam('L3:world', {set: fld, on: [0.2, 1.2, 0], h: 3.6, from: [-20, 6], to: {h: 3.2, from: [-8, 5]}, dur: 1.4, cut: 'zoom'});

  // --- 1896: glasses that turn everything upside down
  const room = set.livingroom({mood: 'indoor'});
  const sci = person({skin: 'fair', hair: 'side', hairColor: '#5a3a22', outfit: 'suit', shirt: '#3a3a4a', moustache: true, glasses: true}).at(0, 0, 0)
    .expr('awe').do('L4:turned', 'lookaround', {until: 'L5'}).expr('L4:turned', 'dizzy').do('L5', 'trip', {dur: 0.7}).expr('L5:days', 'determined').walk('L5:days', [0.8, 0.3], {dur: 1.0}).expr('L5:adapt', 'happy').do('L5:adapt', 'cheer');
  card('L4', '1896', {until: 'L5-0.05', y: 0.13, size: 170});
  cam('L4', {set: room, on: sci, at: 'head', h: 1.6, from: [-10, 5], off: [0, -0.06], to: {h: 1.4, from: [6, 4]}, dur: 1.0, cut: 'zoom'});
  cam('L4:turned', {set: room, on: sci, at: 'body', h: 3.4, from: [12, 6], off: [0, -0.06], to: {roll: 180, h: 3.2}, dur: 0.8, ease: 'back'});
  sfx('L4:turned', 'swish');
  cam('L5', {set: room, on: sci, at: 'body', h: 3.4, from: [12, 6], roll: 180, off: [0, -0.06], to: {roll: 0, h: 3.0, from: [-8, 5]}, dur: 2.2, ease: 'inOut'});
  card('L5:days', 'DAYS LATER', {until: 'L5.end+0.2', y: 0.13, size: 140, style: 'green'});

  // --- loop: back to the eye
  const C = eyeSet(cue('L5.end') + 0.05);
  C.mini.grow('L5.end+0.3', 0.26, 0.4, 'back');
  cam('L5.end+0.05', {set: C.s, on: [0.62, 1.0, 0], h: 4.4, from: [6, 6], to: {h: 2.0, on: [-0.05, 1.0, 0], from: [-14, 6]}, dur: 1.4, cut: 'zoom'});
};
