// Myth Dug Up 054 (MYTH BUSTED) – the Great Wall is not visible from space with the naked eye. Generic astronaut, no real likeness.
const ASTRO = {skin: 'light', hair: 'short', hairColor: '#3b2416', outfit: 'uniform', shirt: '#f4f4f0', pants: '#f4f4f0', shoes: '#d8d8d8', gloves: true, backpack: true, belt: '#ff7a2f'};

export default ({set, person, prop, cam, fx, card, stamp, sfx, obj, mesh, g, mat, flat, glass, cue}) => {
  // glowing wall line on the globe (China, about lon 98–122, lat 37–41)
  const WALL = [[97, 39.8], [100, 39.2], [103, 37.6], [106, 38.4], [108, 37.8], [111, 39.6], [114, 40.6], [117, 40.4], [119.5, 40.0], [121.5, 40.3]];
  const globe = (r, glow) => {
    const e = prop.earth({r, lon: 110, lat: 32});
    const D = Math.PI / 180, pt = ([lon, lat], k) => { const a = (lon + 180) * D, b = (90 - lat) * D; return [-k * Math.sin(b) * Math.cos(a), k * Math.cos(b), k * Math.sin(b) * Math.sin(a)]; };
    const line = mesh(g.tube(WALL.map((p) => pt(p, r * 1.012)), r * 0.018, 80), flat(glow), {ink: false});
    const halo = mesh(g.tube(WALL.map((p) => pt(p, r * 1.012)), r * 0.04, 80), flat(glow, {alpha: 0.35}), {ink: false});
    e.ballGroup.add(line); e.ballGroup.add(halo);
    return {e, line, halo};
  };
  const astronaut = () => {
    const a = person(ASTRO);
    obj([mesh(g.ball(32), glass('#cfeeff', {power: 1.6, base: 0.06, edge: 0.9}), {})], {h: 0.95}).on(a, {bone: 'head', at: [0, 0.05, 0]});
    return a;
  };

  // --- 0: the myth – a huge glowing wall across the planet
  const sp = set.space({});
  const G1 = globe(3, '#ffd23f');
  G1.e.at(0, -3, 0).face(0, 108, 34, 0).face(0.1, 112, 38, 3.0, 'lin');
  fx.glow([0, 0.6, 2.6], {color: '#ffd23f', size: 1.6});
  sfx(0, 'riser', {level: 0.7, dur: 2.0});
  card(0, 'MYTH', {style: 'red', y: 0.13, size: 200, until: 'L1'});
  cam(0, {on: [0, 0.3, 0], h: 8.5, from: [0, 14], off: [0, -0.03], to: {h: 7.2, from: [6, 18]}, dur: 1.4, ease: 'inOut'});
  cam(1.4, {on: [0, 0.9, 2.6], h: 3.6, from: [4, 24], off: [0, -0.02], to: {h: 3.0, from: [-6, 26]}, cut: 'zoom', dur: 1.5});

  // --- 1: astronauts looked – the wall vanishes
  const sp2 = set.space({});
  const G2 = globe(6, '#ffd23f');
  G2.e.at(0, -16, -9).face(0, 112, -12, 0).face('L1', 106, -8, 4, 'lin');
  G2.line.visible = true;
  const a1 = astronaut().at(0, 0, 0).face('away').do('L1', 'float').do('L1:they', 'shrug', {until: 'L2'}).expr('L1:they', 'worried');
  prop.magnifier().held('L1', a1, 'R', {until: 'L1:they'});
  G2.e.mod((t) => { const v = t < cue('L1:couldn'); G2.line.visible = v; G2.halo.visible = v; });
  stamp('L1:couldn', 'WRONG', {y: 0.15, size: 170, until: 'L2-0.05'});
  cam('L1', {set: sp2, on: [0, -2.6, -3], h: 7, from: [10, 22], off: [0, -0.02], to: {h: 6, from: [-6, 26]}, cut: 'flash', dur: 1.2});
  cam('L1:they', {set: sp2, on: a1, at: 'body', h: 3.2, from: [-30, 6], off: [0, -0.06], to: {h: 2.8, from: [-15, 6]}, cut: 'zoom', dur: 1.6});

  // --- 2: a few metres wide, same colour as the hills – zoom from close to high above
  const fd = set.field({mood: 'golden'});
  const C = '#b69a6e';
  const path = [...Array(28)].map((_, i) => [(i - 6) * 1.6, -Math.sin(i * 0.45) * 2.2 - i * 0.9]);
  const segs = [];
  for (let i = 0; i < path.length - 1; i++) {
    const [x1, z1] = path[i], [x2, z2] = path[i + 1], L = Math.hypot(x2 - x1, z2 - z1), ang = Math.atan2(z2 - z1, x2 - x1);
    segs.push(mesh(g.box(L + 0.15, 0.7, 0.55), mat(C), {at: [(x1 + x2) / 2, 0.35, (z1 + z2) / 2], rot: [0, -ang * 180 / Math.PI, 0]}));
    if (i % 4 === 0) segs.push(mesh(g.box(0.8, 1.3, 0.8), mat('#a8895c'), {at: [x1, 0.65, z1]}));
  }
  obj(segs, {h: 1.3, fit: false});
  [[-6, -6], [6, -4], [-3, -14], [9, -16], [-10, -20], [3, -24], [14, -10], [-14, -9]].forEach(([x, z], i) => prop.mountain({h: 3 + (i % 3), r: 4 + (i % 2) * 2, color: i % 2 ? '#b89c70' : '#a88e64', snow: false}).at(x, -0.5, z));
  const tiny = person({...ASTRO, outfit: null, shirt: '#3f6fd8', pants: '#34477d', gloves: false, backpack: false, belt: false, build: 'toy'}).size(0.5).at(path[6][0], 0.7, path[6][1]).face('camera').do('L2', 'wave');
  card('L2:few', 'A FEW METRES', {style: 'white', y: 0.13, size: 150, until: 'L2:same-0.05'});
  card('L2:same', 'REAL: TOO THIN', {style: 'green', y: 0.13, size: 150, hl: 'THIN', until: 'L3-0.05'});
  cam('L2', {set: fd, on: [path[6][0], 0.6, path[6][1]], h: 2.6, from: [20, 14], off: [0, -0.04], to: {h: 4.5, from: [30, 30]}, cut: 'whip', dur: 2.0});
  cam('L2:same', {set: fd, on: [1, 0, -10], h: 18, from: [10, 45], to: {h: 60, from: [10, 80]}, cut: 'smooth', dur: 3.2, ease: 'in'});

  // --- 3: China's first astronaut, 2003 – looks, sees no wall
  const sp3 = set.space({});
  const G3 = globe(6, '#ffd23f');
  G3.line.visible = false; G3.halo.visible = false;
  G3.e.at(0, -16, -9).face(0, 110, -10, 0).face('L3', 114, -8, 5, 'lin');
  const a2 = astronaut().at(0, 0, 0).face('camera').do('L3', 'float').expr('L3', 'neutral').do('L3:looked', 'lookaround', {until: 'L3:saw'}).do('L3:saw', 'no').expr('L3:saw', 'worried');
  card('L3:two', '2003', {style: 'yellow', y: 0.13, size: 200, until: 'L3:saw-0.05'});
  card('L3:saw', 'NO WALL', {style: 'red', y: 0.13, size: 200, until: 'L4-0.05'});
  cam('L3', {set: sp3, on: a2, at: 'head', h: 2.2, from: [-10, 4], off: [0, -0.08], to: {h: 1.8, from: [8, 4]}, cut: 'whip', dur: 2.0});
  a2.face('L3:looked', 'away');
  cam('L3:looked', {set: sp3, on: [0, -1.5, -3], h: 7, from: [10, 22], off: [0, -0.02], to: {h: 5.6, from: [0, 28]}, cut: 'zoom', dur: 2.2});

  // --- 4: busted (back to the globe) + still true (the long wall on the ground)
  const sp4 = set.space({});
  const G4 = globe(3, '#ffd23f');
  G4.e.at(0, -3, 0).face(0, 112, 38, 0).face('L4', 116, 40, 3, 'lin');
  G4.e.mod((t) => { const v = t < cue('L4:busted+0.3'); G4.line.visible = v; G4.halo.visible = v; });
  fx.burst('L4:busted+0.3', [0.2, 0.9, 2.6], {n: 30, color: '#ffd23f', shape: 'star', size: 0.06, speed: 3});
  stamp('L4:busted', 'BUSTED', {y: 0.15, size: 170, until: 'L4:still-0.05'});
  cam('L4', {set: sp4, on: [0, 0.2, 0], h: 5.2, from: [0, 18], off: [0, -0.05], to: {h: 4.4, from: [6, 22]}, cut: 'zoom', dur: 1.8});
  stamp('L4:still', 'STILL TRUE', {y: 0.15, size: 150, color: '#1f8a4c', until: 'L4:thousands-0.05'});
  card('L4:thousands', 'THOUSANDS OF KM', {style: 'green', y: 0.13, size: 130, hl: 'KM'});
  cam('L4:still', {set: fd, on: [path[8][0], 0.6, path[8][1]], h: 7, from: [-70, 22], off: [0, -0.04], to: {on: [path[16][0], 0.6, path[16][1]], h: 16, from: [-60, 30]}, cut: 'whip', dur: 2.0, ease: 'inOut'});
  cam('L4:thousands', {set: fd, on: [path[14][0], 0, path[14][1]], h: 12, from: [-55, 35], to: {h: 17, from: [-45, 42]}, cut: 'zoom', dur: 2.6});
};
