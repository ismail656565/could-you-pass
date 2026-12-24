// Myth Dug Up 049 (MYTH BUSTED) – who built the pyramids. Generic figures, no portraits, no whips/chains.
const WORK = (i) => ({skin: ['tan', 'brown', 'tan', 'brown', 'tan'][i % 5], hair: ['short', 'bald', 'curly', 'short', 'bald'][i % 5], hairColor: '#1e140e', shirt: '#f3e6c4', outfit: 'robe', sleeves: 'short', belt: '#c8553d'});

export default ({set, person, animal, prop, cam, fx, card, stamp, counter, sfx, shake, obj, mesh, g, mat, flat, label, rng}) => {
  const SUN = {sky: ['#3d8fe0', '#9fd0f2', '#ffe2a8'], key: ['#fff1cf', 3.0, 40, 50], hemi: ['#d8eaff', '#c79a5a', 1.3], fog: ['#f3d9a8', 60, 220]};
  // a limestone block on a wooden sledge
  const sledge = () => obj([mesh(g.box(1.9, 1.15, 1.25, 0.04), mat('#efe0bc'), {at: [0, 0.78, 0]}), mesh(g.box(2.3, 0.14, 0.18, 0.04), mat('#8a5a34'), {at: [0, 0.12, 0.5]}), mesh(g.box(2.3, 0.14, 0.18, 0.04), mat('#8a5a34'), {at: [0, 0.12, -0.5]}), mesh(g.box(1.6, 0.08, 1.2, 0.02), mat('#a06a3c'), {at: [0, 0.22, 0]})], {h: 1.35});
  const tomb = () => obj([mesh(g.box(1.9, 1.0, 1.5, 0.05), mat('#9a6a44'), {at: [0, 0.5, 0]}), mesh(g.half(32), mat('#a8774c'), {size: [0.75, 0.6, 0.6], at: [0, 1.0, 0]}), mesh(g.box(0.5, 0.7, 0.05, 0.02), flat('#2a1a10'), {ink: false, at: [0, 0.36, 0.76]})], {h: 1.6});
  const jar = (c = '#c0703c') => obj(mesh(g.lathe([[0, 0], [0.16, 0.02], [0.24, 0.2], [0.22, 0.42], [0.1, 0.55], [0.12, 0.62], [0, 0.62]]), mat(c)), {h: 0.62});

  // --- the myth: men drag a block, an overseer shouts
  const d1 = set.desert({mood: SUN});
  prop.pyramid({s: 34}).at(-6, 0, -30);
  prop.pyramid({s: 22}).at(16, 0, -40);
  const blk = sledge().at(1.6, 0, 0).move(0, [1.1, 0, 0], 3.0, 'lin');
  const ropeA = prop.beam([0.4, 0.4, 0.3], [-4.6, 1.0, 0.3], {color: '#c9a46a', r: 0.03}), ropeB = prop.beam([0.4, 0.4, -0.3], [-4.6, 1.0, -0.3], {color: '#c9a46a', r: 0.03});
  const men = [-0.9, -1.8, -2.7, -3.6].flatMap((x, i) => [0.3, -0.3].map((z, k) => person(WORK(i * 2 + k)).at(x - k * 0.35, 0, z * 1.6).face(-90).expr(i % 2 ? 'pain' : 'worried').do(0.05 * i, 'pull', {until: 'L1', expr: false}).walk(0.2, [x - k * 0.35 - 0.5, z * 1.6], {dur: 3.0, sneak: true})));
  const boss = person({skin: 'tan', hair: 'bald', outfit: 'robe', shirt: '#ffffff', belt: '#2f5fd0', build: 'big'}).at(1.2, 0, 1.9).face(-50).expr('angry').do(0, 'point', {until: 1.4}).do(1.4, 'stomp').expr(0.2, 'shout');
  fx.dust(0, [1.6, 0, 0], {size: 0.8}); fx.dust(1.2, [1.0, 0, 0], {size: 0.8}); fx.air('dust', {n: 40, area: [10, 3, 6]});
  sfx(0, 'creak', {dur: 2, level: 0.8}); sfx(0.5, 'thud', {level: 0.6});
  card(0, 'MYTH', {style: 'red', y: 0.13, size: 200, until: 'L1:wrong'});
  cam(0, {on: [-0.4, 1.6, 0.3], h: 6.2, from: [-38, 4], off: [0, -0.1], to: {on: [-1.0, 1.6, 0.3], h: 7.0, from: [-26, 6]}, dur: 1.2, ease: 'inOut'});
  cam(1.25, {on: boss, at: 'head', h: 1.7, off: [0, -0.07], from: [-30, 4], to: {h: 1.45}, cut: 'zoom', dur: 0.9});

  // --- wrong: the builders' own tombs, 2010
  const d2 = set.desert({mood: SUN});
  const py = prop.pyramid({s: 30}).at(0, 0, -22);
  const t1 = tomb().at(0.2, 0, 0).pop('L1:wrong+0.1'); [[-2.3, -1.6], [2.5, -2.2], [-1.2, -4.5], [1.6, -5.8]].forEach(([x, z], i) => tomb().at(x, 0, z).size(0.8).pop(`L1:tombs+${i * 0.12}`));
  const dig = person({skin: 'light', hat: 'hard', hair: 'short', hairColor: '#5a3825', shirt: '#7fa86a', pants: '#6b5a44', glasses: true}).at(-1.3, 0, 1.0).face(40).expr('awe').do('L1:wrong', 'kneel', {expr: false}).look('L1:wrong', t1);
  const dig2 = person({skin: 'brown', hat: 'hard', hair: 'curly', hairColor: '#1e140e', shirt: '#f0f0e8', pants: '#5a6b7a'}).at(1.6, 0, 1.2).face(-40).do('L1:tombs', 'point').expr('L1:tombs', 'happy');
  fx.dust('L1:wrong+0.1', [0.2, 0, 0.3], {size: 0.9});
  stamp('L1:wrong', 'WRONG', {y: 0.15, size: 170, until: 'L1:twenty-0.05'});
  counter('L1:twenty', {from: 1900, to: 2010, dur: 0.6, y: 0.14, size: 190, style: 'yellow', until: 'L2-0.05', fmt: (n) => String(Math.round(n))});
  cam('L1', {set: d2, on: [0.1, 0.9, 0.3], h: 3.6, from: [-18, 10], to: {h: 3.0, from: [8, 8]}, cut: 'whip', dur: 2.0});
  cam('L1:right', {set: d2, on: [0, 3.5, -5], h: 13, from: [6, 16], to: {h: 11.5, from: [-4, 13]}, dur: 2.0, cut: 'smooth'});

  // --- inside: bread and beer for the afterlife
  const crypt = set.dungeon({mood: 'indoor', stone: '#b98a5c', pillars: false}); crypt.lamp({at: [0.6, 1.8, 0.8], color: '#ffc27a', power: 1.4, reach: 6, flicker: 0.1});
  const jars = [-1.0, -0.35, 0.35, 1.0].map((x, i) => jar(['#c0703c', '#b5653a', '#c87a44', '#a85d34'][i]).at(x, 0, -0.9 + (i % 2) * 0.35).size(1.1).pop(`L2:jars+${i * 0.12}`));
  const loaves = [-0.6, 0, 0.6].map((x, i) => prop.bread().at(x, 0, 0.1).rot(0, i * 30 - 30, 0).size(0.9).pop(`L2:bread+${i * 0.1}`));
  fx.glow([0, 0.6, -0.2], {color: '#ffe2a0', size: 2.4, from: 'L2:bread'}); fx.burst('L2:beer', [0, 0.8, -0.4], {n: 26, color: ['#ffd23f', '#ffffff'], shape: 'star', size: 0.05, speed: 3});
  card('L2:jars', 'BREAD + BEER', {y: 0.14, size: 130, style: 'yellow', hl: 'BEER', until: 'L2:slaves-0.05'});
  stamp('L2:honorably', 'HONOURED', {y: 0.15, size: 125, color: '#1f8a4c', until: 'L3-0.05'});
  cam('L2', {set: crypt, on: [0, 0.4, -0.4], h: 3.2, from: [-16, 34], to: {h: 2.7, from: [10, 28]}, cut: 'flash', dur: 2.4});
  cam('L2:slaves', {set: crypt, on: [0, 0.4, -0.5], h: 2.0, from: [8, 22], to: {h: 1.7}, cut: 'zoom', dur: 1.6});

  // --- the workers' town: bakeries, cattle, meat every day
  const town = set.desert({mood: SUN});
  prop.pyramid({s: 26}).at(-8, 0, -34);
  for (let i = 0; i < 4; i++) obj([mesh(g.box(7.5, 1.5, 1.4, 0.04), mat('#b07a4c'), {at: [0, 0.75, 0]}), mesh(g.box(7.6, 0.12, 1.5, 0.02), mat('#8a5a34'), {at: [0, 1.52, 0]})], {h: 1.6}).at(-1 + i * 0.5, 0, -4 - i * 2.2);
  const oven = prop.campfire().at(0, 0, 0); fx.smoke(0, [0, 0.5, 0], {until: 'END', color: '#cfc4b0', size: 0.5, rise: 1.2});
  const pots = [-0.45, 0, 0.45].map((x, i) => obj(mesh(g.cone(0.17, 0.45, 18), mat('#a8603a')), {h: 0.45}).at(x, 0.15, 0.1 + (i % 2) * 0.2).rot(180, 0, 0));
  const baker = person({skin: 'brown', hair: 'bun', hairColor: '#1e140e', outfit: 'dress', shirt: '#f3e6c4'}).at(-0.9, 0, 0.6).face(60).do('L3', 'kneel', {until: 'L3:enough'}).expr('L3', 'happy');
  const lo = prop.bread().size(1.6).held('L3:bakeries', baker, 'R', {at: [0, -0.1, 0.05]});
  const cows = [0, 1, 2].map((i) => animal('cow', {}).at(2.4 + i * 1.5, 0, 1.4 - i * 0.6).face(-90).walk('L3:cattle', [-0.5 + i * 1.5, 1.4 - i * 0.6], {dur: 3}));
  const eat = [0, 1, 2].map((i) => person(WORK(i)).at(-2.6 + i * 0.9, 0, 1.8 - i * 0.3).face(20 - i * 10).expr('L3:meat', 'laugh').do('L3:meat', i === 1 ? 'cheer' : 'drink'));
  sfx('L3:cattle', 'boing', {level: 0.4});
  card('L3:thousands', 'THOUSANDS FED', {y: 0.14, size: 130, style: 'yellow', until: 'L3:meat-0.05'}); card('L3:meat', 'MEAT DAILY', {y: 0.14, size: 150, style: 'green', until: 'L4-0.05'});
  cam('L3', {set: town, on: [0, 1.2, -2], h: 6.5, from: [-20, 18], to: {h: 5.2, from: [-4, 14]}, cut: 'whip', dur: 1.6});
  cam('L3:bakeries', {set: town, on: [-0.5, 0.7, 0.3], h: 2.4, from: [22, 14], to: {h: 2.0}, cut: 'zoom', dur: 1.4});
  cam('L3:cattle', {set: town, on: [0.8, 1.0, 1.2], h: 4.2, from: [-6, 10], to: {on: [0, 1.0, 1.2], h: 3.8}, cut: 'smooth', dur: 2.0});
  cam('L3:meat', {set: town, on: eat[1], at: 'head', h: 2.2, off: [0, -0.07], from: [10, 6], to: {h: 1.8}, cut: 'zoom', dur: 1.5});

  // --- Hollywood made the picture famous
  const st = set.stage();
  const camera = obj([mesh(g.box(0.7, 0.5, 0.35, 0.04), mat('#2a2a33'), {at: [0, 1.5, 0]}), mesh(g.cyl(0.24, 0.24, 0.08, 28), mat('#3a3a46'), {at: [-0.15, 1.95, 0], rot: [90, 0, 0]}), mesh(g.cyl(0.24, 0.24, 0.08, 28), mat('#3a3a46'), {at: [0.22, 1.95, 0], rot: [90, 0, 0]}), mesh(g.cyl(0.12, 0.15, 0.35, 20), mat('#15151a'), {at: [0, 1.5, 0.32], rot: [90, 0, 0]}), ...[0, 120, 240].map((a) => mesh(g.cyl(0.03, 0.03, 1.4, 8), mat('#555'), {at: [Math.sin(a * Math.PI / 180) * 0.25, 0.65, Math.cos(a * Math.PI / 180) * 0.25], rot: [Math.cos(a * Math.PI / 180) * 12, 0, -Math.sin(a * Math.PI / 180) * 12]}))], {h: 2.2}).at(1.5, 0, 1.4).rot(0, -140, 0);
  prop.pyramid({s: 5, color: '#b8783e'}).at(-0.4, 0, -3.4);
  const dir = person({skin: 'fair', hat: 'beret', hatColor: '#c8303c', hair: 'side', hairColor: '#6b3f22', shirt: '#ffffff', pants: '#2f2f3a', glasses: true}).at(2.2, 0, 0.9).face(-100).expr('happy').do('L4:hollywood-0.1', 'point').talk('L4:hollywood').expr('L4:famous', 'laugh');
  const actors = [0, 1, 2].map((i) => person(WORK(i + 2)).at(-1.4 + i * 0.75, 0, -0.6 + i * 0.15).face(20).do('L4', i === 1 ? 'shrug' : 'think').expr('L4', 'suspicious').do('L4:hollywood', 'pull', {expr: false}).expr('L4:hollywood', 'pain'));
  card('L4:hollywood', 'HOLLYWOOD', {y: 0.14, size: 160, style: 'yellow', until: 'L5-0.05'}); sfx('L4:hollywood', 'clock', {level: 0.5});
  cam('L4', {set: st, on: [-0.4, 1.1, -0.4], h: 3.6, off: [0, -0.07], from: [-10, 6], to: {h: 3.1, from: [6, 6]}, cut: 'flash', dur: 1.6});
  cam('L4:hollywood', {set: st, on: [0.4, 1.3, 0.2], h: 4.6, off: [0, -0.06], from: [34, 10], to: {h: 4.0, from: [22, 8]}, cut: 'whip', dur: 2.2});

  // --- busted / still debated: back at the block, now a crew that cheers
  const d3 = set.desert({mood: SUN});
  prop.pyramid({s: 34}).at(-6, 0, -30);
  const blk2 = sledge().at(0.8, 0, 0);
  const crew = [-1.0, -1.9, -2.8].flatMap((x, i) => [0.45, -0.45].map((z, k) => person(WORK(i * 2 + k)).at(x - k * 0.3, 0, z * 1.4).face(-60 + k * 40).expr('happy').do('L5', 'cheer').face('L5:still', 'camera').expr('L5:still', 'worried').do('L5:still', 'shrug')));
  fx.burst('L5:busted', [0.8, 1.6, 0], {n: 40, color: ['#ffd23f', '#ffffff', '#7fd0ff'], shape: 'star', size: 0.06, speed: 4});
  stamp('L5:busted', 'BUSTED', {y: 0.15, size: 170, until: 'L5:still-0.05'}); stamp('L5:still', 'DEBATED', {y: 0.15, size: 160, color: '#a02018'});
  cam('L5', {set: d3, on: [-0.6, 1.1, 0.2], h: 4.4, off: [0, -0.07], from: [-24, 8], to: {h: 3.9, from: [-10, 8]}, cut: 'zoom', dur: 1.8});
  cam('L5:still', {set: d3, on: [-1.4, 1.6, 0.2], h: 5.0, off: [0, -0.1], from: [4, 4], to: {h: 4.5, from: [12, 6]}, cut: 'smooth'});
  cam('L5:forced', {set: d3, on: crew[0], at: 'head', h: 2.3, off: [0, -0.08], from: [0, 4], to: {h: 1.6}, cut: 'zoom', dur: 1.5});
};
