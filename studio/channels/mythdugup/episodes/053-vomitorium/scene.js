// Myth Dug Up 053 (MYTH BUSTED) – vomitoria were stadium passages. Generic figures only, nothing gross shown.
const ROMAN = (i) => ({skin: ['light', 'tan', 'fair', 'brown', 'tan', 'light'][i % 6], hair: ['short', 'curly', 'bun', 'short', 'side', 'curly'][i % 6], hairColor: ['#3b2416', '#1e140e', '#6b3f22', '#1e140e', '#8a5a34', '#2a1a10'][i % 6], outfit: 'robe', shirt: ['#f4efe4', '#e8d9b5', '#c94f3d', '#f4efe4', '#5a7fbf', '#e8d9b5'][i % 6], belt: '#8a5a34', build: 'toy'});
const RICH = {skin: 'light', hair: 'short', hairColor: '#3b2416', outfit: 'robe', shirt: '#f4efe4', belt: '#7a2fbf', build: 'big', hat: 'crown', hatColor: '#3f8f3f'};

export default ({set, person, prop, cam, fx, card, stamp, counter, sfx, shake, obj, mesh, g, mat, flat, cue}) => {
  const bowl = () => obj([mesh(g.lathe([[0, 0], [0.25, 0.01], [0.5, 0.18], [0.66, 0.42], [0.7, 0.5], [0.62, 0.5], [0.45, 0.25], [0, 0.12]]), mat('#d8b24a'), {}), mesh(g.cyl(0.22, 0.28, 0.08), mat('#b8902e'), {at: [0, 0.02, 0]})], {h: 0.5});
  const arches = (n, z, w = 1.5) => obj([...Array(n)].flatMap((_, i) => { const x = (i - (n - 1) / 2) * (w + 0.7); return [
    mesh(g.box(0.7, 3.4, 0.9, 0.04), mat('#e6d3b3'), {at: [x - w / 2 - 0.35, 1.7, 0]}),
    mesh(g.box(w + 1.4, 0.7, 0.9, 0.04), mat('#d9c39c'), {at: [x, 3.25, 0]}),
    mesh(g.box(w, 2.9, 0.5), flat('#2a1a10'), {ink: false, at: [x, 1.45, -0.1]}),
  ]; }).concat([mesh(g.box(0.7, 3.4, 0.9, 0.04), mat('#e6d3b3'), {at: [((n - 1) / 2) * (w + 0.7) + w / 2 + 0.35, 1.7, 0]}), mesh(g.box(n * (w + 0.7) + 1.2, 0.5, 1.0, 0.04), mat('#cdb48a'), {at: [0, 3.85, 0]})]), {h: 4}).at(0, 0, z);
  const feast = (k) => {
    const tb = prop.table().at(0.3, 0, -0.6).size(1.2);
    [[-0.3, 0.05], [0.4, -0.1], [0.9, 0.1]].forEach(([x, z], i) => (i === 1 ? prop.bread() : prop.apple()).at(x, 0.95, -0.6 + z).size(0.9));
    prop.chili().at(0.2, 0.95, -0.4).size(0.6);
    const b = bowl().at(-1.0, 0, 0.6).size(1.6);
    const p = person(RICH).at(-1.9, 0, 0.5).face(70);
    return {b, p};
  };

  // --- 0: the myth – a feast, a rich Roman leans over a giant bowl
  const f1 = set.livingroom({mood: 'indoor'}); f1.lamp({at: [0, 2.6, 1.2], color: '#ffd9a0', power: 1.2, reach: 7, flicker: 0.08});
  const A = feast(1);
  A.p.expr('dizzy').do(0, 'crouch', {until: 'L0:no', expr: false}).expr('L0:no', 'shock').do('L0:no', 'shock');
  A.b.shake(0, 1.8, 0.04).arc('L0:no', [3.5, 2.5, -1.5], {h: 2.0, dur: 0.8, spin: 2});
  sfx(0.2, 'creak', {level: 0.5}); sfx('L0:no', 'boing');
  card(0, 'MYTH', {style: 'red', y: 0.13, size: 200, until: 'L0:no'});
  stamp('L0:no', 'WRONG', {y: 0.15, size: 170, until: 'L1-0.05'});
  cam(0, {on: [-1.3, 1.1, 0.5], h: 3.9, from: [24, 8], off: [0, -0.12], to: {h: 3.4, from: [8, 6]}, dur: 1.6, ease: 'inOut'});
  cam(1.6, {on: A.p, at: 'head', h: 1.6, from: [40, 4], off: [0, -0.07], to: {h: 1.4}, cut: 'zoom', dur: 1.0});

  // --- 1: a vomitorium = a passage; crowds pour out into the seats
  const ar = set.arena({});
  arches(3, -6.5);
  const crowd = [...Array(15)].map((_, i) => { const lane = i % 3, row = Math.floor(i / 3), x0 = (lane - 1) * 2.2; return person(ROMAN(i)).at(x0, 0, -7.2).face('camera').expr(i % 2 ? 'happy' : 'laugh').show(`L1+${0.2 + row * 0.45}`).walk(`L1+${0.2 + row * 0.45}`, [x0 + (lane - 1) * 1.2 + (row % 2 ? 0.4 : -0.4), -1.5 + row * 0.9], {dur: 2.2, run: true}); });
  fx.dust('L1+0.2', [0, 0, -6], {size: 1.2});
  card('L1', 'VOMITORIUM', {style: 'white', y: 0.13, size: 150, until: 'L1:passage-0.05'});
  card('L1:passage', 'REAL: A PASSAGE', {style: 'green', y: 0.13, size: 140, hl: 'PASSAGE', until: 'L2-0.05'});
  cam('L1', {set: ar, on: [0, 1.6, -5.5], h: 6.4, from: [0, 8], to: {h: 5.6}, cut: 'flash', dur: 2.0});
  cam('L1:pour', {set: ar, on: [0, 1.4, -4], h: 6.2, from: [-14, 10], off: [0, -0.05], to: {h: 7.2, from: [10, 12]}, cut: 'smooth', dur: 2.6});

  // --- 2: Latin "spew out"; the Colosseum held ~50,000
  const ar2 = set.arena({});
  arches(1, -3.0, 1.8);
  const gush = [...Array(9)].map((_, i) => person(ROMAN(i + 3)).at(0, 0, -3.6).face('camera').expr('laugh').show(`L2:spew+${i * 0.18}`).walk(`L2:spew+${i * 0.18}`, [(i % 3 - 1) * 1.4 + (i % 2 ? 0.3 : -0.3), 1.5 - Math.floor(i / 3) * 0.3], {dur: 1.0, run: true}));
  fx.burst('L2:spew', [0, 1.2, -2.7], {n: 26, color: ['#ffd23f', '#ffffff'], shape: 'star', size: 0.05, speed: 3});
  card('L2:latin', 'LATIN', {style: 'white', y: 0.13, size: 170, until: 'L2:spew-0.05'});
  card('L2:spew', 'SPEW OUT', {style: 'yellow', y: 0.13, size: 180, until: 'L2:and-0.05'});
  cam('L2', {set: ar2, on: [0, 1.6, -2.4], h: 4.2, from: [-8, 4], to: {h: 3.6, from: [6, 4]}, cut: 'whip', dur: 2.2});
  const ar3 = set.arena({});
  arches(4, -7.5);
  [...Array(10)].forEach((_, i) => person(ROMAN(i)).at(-5 + i * 1.1, 0, -3 + (i % 2) * 1.4).face(170 + (i % 3) * 10).face('L2:fifty', 'camera').do('L2:fifty', 'cheer').expr('L2:fifty', 'laugh'));
  counter('L2:fifty', {from: 0, to: 50000, dur: 1.0, y: 0.14, size: 170, style: 'yellow', until: 'L3-0.05', fmt: (n) => Math.round(n).toLocaleString('en-US')});
  fx.air('confetti', {area: [16, 6, 8], centre: [0, 2, -6]});
  cam('L2:and', {set: ar3, on: [0, 3.5, -7], h: 14, from: [0, 18], to: {h: 11, from: [8, 14]}, cut: 'zoom', dur: 2.6});

  cam('L2:fifty', {set: ar3, on: [0, 1.2, -2.3], h: 4.6, from: [-10, 8], off: [0, -0.06], to: {h: 4.0, from: [8, 8]}, cut: 'zoom', dur: 1.8});

  // --- 3: much later, a writer mixes the word up with greedy emperors
  const of = set.office({mood: 'indoor'});
  const desk = prop.desk().at(0, 0, -0.6);
  const bk = prop.book().at(0.25, 0.95, -0.5).size(0.9);
  const wr = person({skin: 'fair', hair: 'side', hairColor: '#8a5a34', shirt: '#ffffff', pants: '#2f2f3a', glasses: true, tie: true}).at(-0.4, 0, 0.2).face(-20).do('L3', 'write', {until: 'L3:mixed'}).expr('L3', 'happy').do('L3:mixed', 'shrug').expr('L3:mixed', 'smug');
  prop.quill().held('L3', wr, 'R', {until: 'L3:mixed'});
  card('L3:much', 'MUCH LATER', {style: 'white', y: 0.13, size: 160, until: 'L3:mixed-0.05'});
  card('L3:mixed', 'MIX-UP', {style: 'red', y: 0.13, size: 200, until: 'L3:greedy-0.05'});
  cam('L3', {set: of, on: [-0.1, 1.3, -0.1], h: 3.0, off: [0, -0.06], from: [-20, 8], to: {h: 2.6, from: [6, 8]}, cut: 'whip', dur: 1.8});
  const f2 = set.livingroom({mood: 'indoor'}); f2.lamp({at: [0, 2.6, 1.2], color: '#ffd9a0', power: 1.2, reach: 7, flicker: 0.08});
  const tb2 = prop.table().at(0, 0, -0.4).size(1.3);
  [-0.8, -0.3, 0.2, 0.7].forEach((x, i) => (i % 2 ? prop.bread() : prop.pizza()).at(x, 1.0, -0.35).size(0.8));
  const emp = person(RICH).at(0, 0, 0.6).face('camera').expr('laugh').do('L3:greedy', 'cheer', {until: 'L3:feasts'}).do('L3:feasts', 'drink');
  card('L3:greedy', 'GREEDY EMPERORS', {style: 'yellow', y: 0.13, size: 130, hl: 'EMPERORS', until: 'L4-0.05'});
  cam('L3:greedy', {set: f2, on: emp, at: 'body', h: 3.6, off: [0, -0.07], from: [10, 6], to: {h: 3.0}, cut: 'zoom', dur: 2.0});

  // --- 4: busted (back to the feast) + still true
  const f3 = set.livingroom({mood: 'indoor'}); f3.lamp({at: [0, 2.6, 1.2], color: '#ffd9a0', power: 1.2, reach: 7, flicker: 0.08});
  const B = feast(2);
  B.p.expr('dizzy').do('L4', 'crouch', {until: 'L4:busted+0.2', expr: false}).expr('L4:busted+0.2', 'smug').do('L4:busted+0.2', 'no');
  B.b.hide('L4:busted+0.2'); fx.burst('L4:busted+0.2', [-1.0, 0.6, 0.6], {n: 30, color: '#d8b24a', shape: 'chip', speed: 4}); sfx('L4:busted+0.2', 'impact');
  stamp('L4:busted', 'BUSTED', {y: 0.15, size: 170, until: 'L4:still-0.05'});
  cam('L4', {set: f3, on: [-1.3, 1.1, 0.5], h: 3.9, from: [24, 8], off: [0, -0.12], to: {h: 3.4, from: [8, 6]}, cut: 'zoom', dur: 1.6});
  const f4 = set.livingroom({mood: 'indoor'}); f4.lamp({at: [0, 2.6, 1.2], color: '#ffd9a0', power: 1.2, reach: 7, flicker: 0.08});
  prop.table().at(0, 0, -0.4).size(1.3);
  [-0.8, -0.3, 0.2, 0.7].forEach((x, i) => (i % 2 ? prop.apple() : prop.bread()).at(x, 1.0, -0.35).size(0.8));
  const e2 = person(RICH).at(0, 0, 0.6).face('camera').expr('laugh').do('L4:still', 'drink', {until: 'L4:gorging'}).do('L4:gorging', 'cheer');
  stamp('L4:still', 'STILL TRUE', {y: 0.15, size: 150, color: '#1f8a4c', until: 'L4:gorging-0.05'});
  card('L4:gorging', 'BIG FEASTS', {style: 'green', y: 0.13, size: 180});
  cam('L4:still', {set: f4, on: e2, at: 'body', h: 3.8, off: [0, -0.07], from: [-12, 6], to: {h: 3.2, from: [6, 6]}, cut: 'whip', dur: 2.0});
  cam('L4:gorging', {set: f4, on: e2, at: 'head', h: 2.2, off: [0, -0.1], from: [8, 4], to: {h: 1.9}, cut: 'zoom', dur: 1.6});
};
