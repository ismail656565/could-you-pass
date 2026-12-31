// WILDLY TRUE – EVERYDAY SECRET: microwaves only heat the outer layer of food; the centre heats later by conduction.
export default ({set, prop, cam, fx, card, sfx, shake, obj, mesh, g, mat, flat, cue}) => {
  const W = '#eef1f5', DARK = '#2a2d34', HOT = '#ff3b1f', COLD = '#3fb4ff';
  const Y = 0.9;                                   // counter top
  const s = set.kitchen({});
  obj([mesh(g.box(2.6, Y, 1.1, 0.02), mat('#c9a77c'), {at: [0, Y / 2, 0]})]).at(0, 0, 0.6);
  // microwave: open front (+z), door swung open to the left
  const mw = obj([
    mesh(g.box(1.2, 0.05, 0.8, 0.01), mat(W), {at: [0, 0.025, 0]}),
    mesh(g.box(1.2, 0.03, 0.8, 0.01), mat('#dfe9f2', {alpha: 0.18}), {at: [0, 0.685, 0]}),
    mesh(g.box(0.05, 0.7, 0.8, 0.01), mat(W), {at: [-0.575, 0.35, 0]}),
    mesh(g.box(0.3, 0.7, 0.8, 0.01), mat(DARK), {at: [0.6, 0.35, 0]}),
    mesh(g.box(1.2, 0.7, 0.04, 0.01), mat('#d8dde4'), {at: [0, 0.35, -0.38]}),
    mesh(g.box(0.16, 0.08, 0.02), flat('#46ff7a'), {at: [0.6, 0.55, 0.41]}),
  ]).at(-0.1, Y, 0.55);
  obj([mesh(g.box(1.15, 0.7, 0.04, 0.01), mat('#30343c', {alpha: 0.75}), {at: [0, 0.35, 0]})]).at(-0.7, Y, 0.95).rot(0, -100, 0);
  const lamp = s.lamp({at: [-0.2, Y + 0.6, 0.6], color: '#ffe9a8', power: 0.8, reach: 2});
  // turntable + soup bowl, spinning; outer ring hot, centre cold
  const BX = -0.25, BZ = 0.6, BY = Y + 0.06;
  const plate = obj([mesh(g.cyl(0.32, 0.32, 0.02, 40), mat('#e8f4fb', {alpha: 0.7}))]).at(BX, BY, BZ).spin(40);
  const bowl = obj([
    mesh(g.lathe([[0.08, 0], [0.2, 0.04], [0.26, 0.16], [0.27, 0.18], [0.255, 0.18], [0.24, 0.155], [0.18, 0.05], [0.0, 0.05]]), mat('#f6f6f2')),
    mesh(g.cyl(0.235, 0.235, 0.012, 48), flat(HOT), {at: [0, 0.145, 0]}),
    mesh(g.cyl(0.15, 0.15, 0.014, 48), flat('#ff9a3a'), {at: [0, 0.147, 0]}),
    mesh(g.cyl(0.1, 0.1, 0.016, 48), flat(COLD), {at: [0, 0.149, 0]}),
  ]).at(BX, BY + 0.01, BZ).spin(40);
  // centre warms up at the end (orange cap covers the blue)
  const warm = obj([mesh(g.cyl(0.105, 0.105, 0.018, 48), flat('#ff7a2a'))]).at(BX, BY + 0.162, BZ).hide(0).show('L6:stir');
  fx.glow([BX, BY + 0.2, BZ], {color: '#ff5a2a', size: 0.7, until: 'L2'});
  fx.smoke(0, [BX + 0.18, BY + 0.2, BZ], {until: 'L2', color: '#ffffff', size: 0.12, rise: 0.6, spread: 0.08});
  card(0, 'COLD CENTRE', {until: 'L1-0.05', y: 0.13, size: 150, style: 'blue'});
  sfx(0, 'engine', {level: 0.35, dur: 3});
  cam(0, {set: s, on: [BX, BY + 0.15, BZ], h: 1.5, from: [10, 50], to: {h: 1.25, from: [20, 55]}, dur: 1.6, off: [0, -0.04]});
  cam('L0:middle', {set: s, on: [BX, BY + 0.15, BZ], h: 0.95, from: [0, 70], cut: 'zoom', dur: cue('L1') - cue('L0:middle')});

  // --- only the outer layer: cut-away slab of soup, red edges, blue core
  const slabX = 1.6;
  const slab = obj([
    mesh(g.box(0.9, 0.5, 0.06, 0.01), flat(COLD), {at: [0, 0.25, 0]}),
    mesh(g.box(0.16, 0.5, 0.065, 0.005), flat(HOT), {at: [-0.37, 0.25, 0]}),
    mesh(g.box(0.16, 0.5, 0.065, 0.005), flat(HOT), {at: [0.37, 0.25, 0]}),
    mesh(g.box(0.9, 0.14, 0.065, 0.005), flat(HOT), {at: [0, 0.43, 0]}),
  ]).at(slabX, Y, 0.6);
  card('L1:outer', 'OUTER LAYER', {until: 'L2-0.05', y: 0.13, size: 140, style: 'red'});
  cam('L1', {set: s, on: [slabX, Y + 0.25, 0.6], h: 1.5, from: [0, 8], to: {h: 1.3, from: [8, 10]}, cut: 'whip', dur: cue('L2') - cue('L1')});

  // --- water molecules jiggle
  const mols = [];
  for (let i = 0; i < 9; i++) {
    const m = prop.ball(0.04, {color: '#7fd0ff'}).at(BX - 0.16 + (i % 3) * 0.16, BY + 0.2, BZ - 0.16 + Math.floor(i / 3) * 0.16).hide(0).show('L2');
    m.shake('L2:jiggle', 1.8, 0.03); m.hide('L3');
    mols.push(m);
  }
  fx.ring('L2', [BX, BY + 0.2, BZ], {color: '#ffd34a'});
  fx.ring('L2+0.6', [BX, BY + 0.2, BZ], {color: '#ffd34a'});
  card('L2:jiggle', 'JIGGLE = HEAT', {until: 'L3-0.05', y: 0.13, size: 130, style: 'yellow', hl: 'HEAT'});
  sfx('L2:jiggle', 'zap', {level: 0.5});
  cam('L2', {set: s, on: [BX, BY + 0.2, BZ], h: 1.0, from: [-20, 55], to: {h: 0.85, from: [10, 60]}, cut: 'zoom', dur: cue('L2:jiggle') - cue('L2')});
  cam('L2:jiggle', {set: s, on: [BX, BY + 0.2, BZ], h: 0.6, from: [30, 35], to: {h: 0.75, from: [10, 45]}, cut: 'zoom', dur: cue('L3') - cue('L2:jiggle')});

  // --- only about an inch deep
  card('L3:inch', '~1 INCH DEEP', {until: 'L4-0.05', y: 0.13, size: 140, style: 'yellow', hl: 'INCH'});
  cam('L3', {set: s, on: [slabX - 0.25, Y + 0.3, 0.6], h: 1.1, from: [-10, 6], to: {h: 0.95, from: [5, 8]}, cut: 'zoom', dur: cue('L4') - cue('L3')});

  // --- the middle waits: heat creeps in from both sides
  const creepL = obj([mesh(g.box(0.16, 0.36, 0.07, 0.005), flat('#ff7a2a'))]).at(slabX - 0.21, Y + 0.18, 0.6).size(0.001);
  const creepR = obj([mesh(g.box(0.16, 0.36, 0.07, 0.005), flat('#ff7a2a'))]).at(slabX + 0.21, Y + 0.18, 0.6).size(0.001);
  creepL.grow('L4:creep', 1, 1.4); creepR.grow('L4:creep', 1, 1.4);
  card('L4', 'WAITING…', {until: 'L4:creep-0.05', y: 0.13, size: 140, style: 'blue'});
  card('L4:creep', 'HEAT CREEPS IN', {until: 'L5-0.05', y: 0.13, size: 130, style: 'red', hl: 'HEAT'});
  cam('L4', {set: s, on: [slabX, Y + 0.25, 0.6], h: 1.5, from: [5, 10], to: {h: 1.3, from: [-5, 12]}, cut: 'zoom', dur: cue('L5') - cue('L4')});

  // --- edges bubble, centre stays cold
  fx.burst('L5:outside', [BX + 0.2, BY + 0.18, BZ], {n: 10, color: '#ffffff', shape: 'ball', speed: 0.25, size: 0.07});
  fx.burst('L5:outside+0.5', [BX - 0.2, BY + 0.18, BZ], {n: 10, color: '#ffffff', shape: 'ball', speed: 0.25, size: 0.07});
  card('L5:outside', 'HOT EDGES', {until: 'L5:centre-0.05', y: 0.13, size: 140, style: 'red'});
  card('L5:centre', 'ICY MIDDLE', {until: 'L6-0.05', y: 0.13, size: 140, style: 'blue'});
  sfx('L5:outside', 'pop', {level: 0.5});
  cam('L5', {set: s, on: [BX, BY + 0.15, BZ], h: 1.0, from: [-15, 45], to: {h: 0.85, from: [-5, 55]}, cut: 'zoom', dur: cue('L6') - cue('L5')});

  // --- loop: stir, centre turns warm, back to the spinning bowl
  const spoon = obj([mesh(g.cyl(0.012, 0.012, 0.5, 10), mat('#c7ccd3'), {at: [0, 0.25, 0]})]).at(BX + 0.05, BY + 0.12, BZ).rot(0, 0, 20).hide(0).show('L6');
  spoon.spin(200);
  sfx('L6', 'swish');
  card('L6:then', 'STIR IT', {y: 0.13, size: 150, style: 'yellow'});
  cam('L6', {set: s, on: [BX, BY + 0.15, BZ], h: 1.2, from: [15, 50], to: {h: 1.4, from: [10, 50]}, cut: 'whip', dur: 2.0, off: [0, -0.04]});
  cam('L6:then', {set: s, on: [BX, BY + 0.15, BZ], h: 1.3, from: [10, 50], to: {h: 1.5, from: [20, 50]}, cut: 'zoom', dur: 2.2, off: [0, -0.04]});
};
