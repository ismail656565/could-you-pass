// HiddenFrontlines 035 – Ikazuchi, 2 March 1942: a destroyer stops to rescue the enemy. Generic figures, no portraits, no flags.
const SAILOR = {skin: 'light', hair: 'short', hairColor: '#4b2d1b', shirt: '#2b2b30', pants: '#2b2b30'};
const CREW = {skin: 'tan', hair: 'short', hairColor: '#1d140f', shirt: '#f2f2f2', pants: '#f2f2f2', hat: 'cap', hatColor: '#f2f2f2'};
const CAPT = {skin: 'tan', hair: 'short', hairColor: '#1d140f', outfit: 'uniform', shirt: '#22283a', pants: '#22283a', hat: 'officer', hatColor: '#22283a'};

export default ({set, person, prop, obj, mesh, g, mat, cam, fx, card, stamp, counter, sfx, shake, cue}) => {
  // --- hook: men in the water, the warship's bow looms over them
  const sea = set.sea({mood: 'day', wave: 0.3, clouds: true});
  const ship = prop.ship({color: '#7d8794'}).at(0, 0, -9).size(1.4);
  ship.move(0, [0, 0, -6.5], 1.6, 'out');
  const men = [[-1.1, 1.2], [0.9, 0.6], [-0.1, 2.0], [1.9, 1.8], [-2.2, 0.2]].map(([x, z], i) => {
    const p = person({...SAILOR, skin: ['light', 'fair', 'tan', 'light', 'fair'][i]}).at(x, -1.35, z).face(i % 2 ? 25 : -25).expr(i % 2 ? 'scared' : 'worried').look(0, [0, 3, -6]);
    p.mod((t, o) => { o.p[1] += Math.sin(t * 1.6 + i) * 0.06; });
    if (i < 3) p.do(0.2 + i * 0.3, 'waveBoth', {dur: 1.6});
    return p;
  });
  [[-0.6, 1.4], [1.4, 1.0], [0.4, 2.4]].forEach(([x, z], i) => prop.crate({}).at(x, -0.15, z).size(0.6).rot(0, i * 30, 8).bob(0.05, 0.5));
  card(0, 'ENEMY SHIP', {until: 'L1-0.05', y: 0.13, size: 150});
  sfx(0, 'engine', {dur: 2.0, level: 0.9});
  cam(0, {on: [0, 1.4, -1.5], h: 4.6, from: [12, -3], off: [0, -0.04], to: {h: 4.2, from: [6, -2]}, dur: 2.0});
  cam('L0:his', {on: [0, 1.5, -6.5], h: 13, from: [60, 12], to: {h: 12, from: [52, 10]}, dur: 1.5, cut: 'whip'});
  sfx('L0:stopped', 'bell');

  // --- the captain's order
  const deck = set.sea({mood: 'day', wave: 0.3, clouds: true});
  prop.box(4, 0.4, 3, {color: '#8a94a1'}).at(0, 0.8, 0);
  prop.box(4, 0.5, 0.08, {color: '#6d7682'}).at(0, 1.25, 1.45);
  const capt = person(CAPT).at(0, 1.0, 0.3).face(20).expr('determined');
  capt.do('L1:ordered', 'point', {dur: 1.4}).talk('L1:rescue').expr('L1:rescue', 'shout');
  const c2 = [-1.1, 1.2].map((x) => person(CREW).at(x, 1.0, -0.6).expr('shock').look('L1:rescue', capt));
  card('L1:rescue', 'RESCUE THEM', {until: 'L2-0.05', y: 0.13, size: 130, style: 'green'});
  cam('L1', {set: deck, on: capt, at: 'head', h: 1.8, from: [-18, 4], off: [0, -0.07], to: {h: 1.5, from: [-6, 2]}, dur: 1.6, cut: 'zoom'});

  // --- submarines could be nearby
  const deep = set.underwater({});
  const sub = obj([mesh(g.cap(0.5, 4, 20), mat('#3b4552'), {rot: [0, 0, 90]}), mesh(g.box(0.5, 0.7, 1.1, 0.1), mat('#3b4552'), {at: [0.2, 0.6, 0]}), mesh(g.cyl(0.04, 0.04, 1.0, 8), mat('#2a323c'), {at: [0.3, 1.3, 0]})]).at(-3, 0.5, -2).rot(0, 0, 0);
  sub.move('L2', [1.5, 0.5, -2], 4.0, 'lin');
  card('L2:submarines', 'SUBMARINES?', {until: 'L2:stopped-0.05', y: 0.13, size: 140, style: 'red'});
  sfx('L2', 'heartbeat'); sfx('L2+0.8', 'heartbeat');
  cam('L2', {set: deep, on: [0, 0.6, -2], h: 4.0, from: [20, 4], to: {h: 3.4, from: [8, 2]}, dur: 2.0, cut: 'whip'});
  cam('L2:stopped', {set: sea, on: [0, 0.5, -6.5], h: 11, from: [30, 45], to: {h: 10, from: [36, 50]}, dur: 2.0, cut: 'zoom'});
  card('L2:easy', 'EASY TARGET', {until: 'L3-0.05', y: 0.13, size: 140, style: 'red'});

  // --- pulled out of the sea, one by one
  const side = set.sea({mood: 'day', wave: 0.3, clouds: true});
  prop.box(5, 0.5, 2.2, {color: '#7d8794'}).at(0, 0.5, -0.9);
  const helpers = [[-0.7, -0.15], [0.8, -0.15]].map(([x, z], i) => person(CREW).at(x, 0.75, z).face(0).expr('determined').do('L3', 'kneel', {until: 'END'}));
  const pulled = [[-0.7, 0.9, 'L3:pulled'], [0.8, 0.9, 'L3:one#2']].map(([x, z, c], i) => {
    const p = person({...SAILOR, skin: i ? 'fair' : 'light'}).at(x, -1.35, z).face(180).expr('sad').do('L3', 'reach', {until: c});
    p.mod((t, o) => { if (t < cue(c)) o.p[1] += Math.sin(t * 1.6 + i) * 0.05; });
    p.move(c, [x + 0.45, 0.75, z - 0.45], 0.7, 'out').face(c + '+0.6', 0).do(c + '+0.7', 'sit', {until: 'END'}).expr(c + '+0.7', 'cry');
    return p;
  });
  fx.splash('L3:pulled', [-0.7, 0, 0.9], {size: 0.8}); fx.splash('L3:one#2', [0.8, 0, 0.9], {size: 0.8});
  cam('L3', {set: side, on: [0, 0.9, -0.2], h: 5.4, from: [14, 6], off: [0, -0.06], to: {h: 4.8, from: [-10, 5]}, dur: 3.0, cut: 'flash'});

  // --- more than 400
  const full = set.sea({mood: 'golden', wave: 0.26, clouds: true});
  prop.box(7, 0.4, 4, {color: '#8a94a1'}).at(0, 0.6, 0);
  const skins = ['light', 'fair', 'tan', 'light', 'fair'];
  for (let i = 0; i < 18; i++) { const x = -3 + (i % 6) * 1.2 + (Math.floor(i / 6) % 2) * 0.5, z = -1.4 + Math.floor(i / 6) * 1.2; person({...SAILOR, skin: skins[i % 5]}).at(x, 0.8, z).face(10).do(0, 'sit').expr(i % 3 ? 'sad' : 'smile'); }
  counter('L4:more', {from: 0, to: 400, dur: 1.0, y: 0.2, size: 170, style: 'plainYellow', fmt: (n) => Math.round(n) + '+', until: 'L5-0.05'});
  stamp('L4:them', 'SAVED', {color: '#1f8a4c', until: 'L5-0.05', y: 0.32});
  cam('L4', {set: full, on: [0, 1.0, 0], h: 5.2, from: [-10, 30], to: {h: 6.0, from: [8, 34]}, dur: 2.2, cut: 'zoom'});

  // --- the survivor told the world – back to the ship
  const study = set.livingroom({mood: 'golden'});
  const old = person({skin: 'fair', hair: 'ring', hairColor: '#e8e8e8', outfit: 'suit', shirt: '#30364a', pants: '#30364a', glasses: true}).at(0, 0, 0).face(10).expr('sad');
  const paper = prop.paper('1942').show('L5:decades').held('L5:decades', old, 'R', {at: [0, -0.05, 0.08]});
  old.do('L5:decades', 'show', {until: 'END'}).expr('L5:decades', 'smile');
  cam('L5', {set: study, on: old, at: 'head', h: 1.8, from: [-16, 4], off: [0, -0.07], to: {h: 1.5}, dur: 2.0, cut: 'flash'});
  cam('L5:decades', {set: study, on: [0.1, 1.2, 0.2], h: 2.6, from: [12, 4], off: [0, -0.05], to: {h: 2.3}, dur: 2.0, cut: 'smooth'});
  cam('L5:told+0.2', {set: sea, on: [0, 1.4, -1.5], h: 4.6, from: [12, -3], off: [0, -0.04], to: {h: 4.2, from: [6, -2]}, dur: 2.0, cut: 'flash'});
};
