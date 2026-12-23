// PlotMelt 043 – the final door needs the key he sold 40 hours ago. Own characters: Sir Bun (knight) and the slime shopkeeper.
const BUN = {hat: 'knight', hair: 'bald', outfit: 'armor', armor: '#c8d2de', shirt: '#7f8ca3', pants: '#55607a', cape: '#e8384f', skin: 'light', shoes: '#3a4258', gloves: '#8f9bb0'};
const RUST = '#b8763c';

export default ({set, person, slime, prop, cam, fx, card, stamp, counter, sfx, T}) => {
  card(0, 'WHEN THE FINAL DOOR NEEDS\nTHE KEY YOU SOLD 40 HOURS AGO', {y: 0.105, size: 60, style: 'white', font: 'Alfa', rot: 0, maxW: 0.94});

  // --- the final door
  const hall = set.dungeon({pillars: false});
  const gate = prop.gate({w: 3.2, h: 4.1, color: '#7a4fae'}).at(0, 0, -2.9);
  fx.glow([0, 2.1, -2.4], {color: '#7ff4ff', size: 2.2, pulse: 0.22});
  hall.lamp({at: [0, 2.1, -1.4], color: '#7ff4ff', power: 1.6, reach: 7, flicker: 0.15});
  const bun = person(BUN).at(0, 0, 0.5).face('away').expr('happy');
  const sword = prop.sword({}).held(0, bun, 'R', {at: [0, -0.1, 0.1], rot: [80, 0, 0], until: 'L1:rusty'});
  bun.do(0, 'cheer', {dur: 1.5}).face('L0:forty', 16).do('L0:forty', 'hips');
  const ghost = prop.key({color: RUST, glow: 0.5}).at(0, 1.75, -2.2).size(1.5).pop('L1:key').spin(140, 'L1:key');
  bun.face('L1', 'away').face('L1:rusty', 8).do('L1:rusty', 'shock', {keep: true}).look('L1:rusty', 'camera');
  cam(0, {on: [0, 1.75, -1], h: 5.4, from: [10, -3], to: {h: 4.3, from: [-6, -4]}, dur: 1.5});
  cam('L0:forty', {on: bun, at: 'head', h: 1.75, from: [14, 2], cut: 'zoom'});
  cam('L1', {on: [0, 2.0, -2.5], h: 3.4, from: [-12, 4], to: {h: 1.9}, dur: 1.1});
  cam('L1:rusty', {on: bun, at: 'head', h: 1.7, from: [2, 0], to: {h: 0.95}, ease: 'in', cut: 'zoom', dur: 1.0, roll: 0});

  // --- 40 hours ago: the shop
  const shop = set.livingroom({wall: '#c98a5a', sofa: false, mood: 'golden'});
  const counter1 = (p) => p.table({w: 2.3, d: 0.75, h: 0.72, color: '#9a5b2c'}).at(0, 0, -0.35);
  counter1(prop);
  const keeper = slime({color: '#4fd67a', hat: 'top'}).at(0.62, 0.5, -1.05).expr('smile').size(1.02);
  const young = person(BUN).at(-0.78, 0, 0.35).face(118).expr('happy');
  const key = prop.key({color: RUST}).size(0.95).held('L2', young, 'R', {at: [0, -0.02, 0.06], rot: [100, 0, 90], until: 'L2:sold'});
  young.do('L2', 'offer').do('L2:gold', 'cheer');
  key.at(-0.2, 0.95, 0.0).rot(0, 0, 80).arc('L2:sold', [0.45, 1.0, -0.72], {h: 0.5, dur: 0.45, spin: [0, 0, 360]});
  keeper.do('L2:sold', 'jump').expr('L2:sold', 'happy').look('L2', key);
  const c1 = prop.coin({r: 0.17}).at(0.5, 1.0, -0.6).pop('L2:one').arc('L2:one', [-0.35, 0.95, 0.25], {h: 0.8, dur: 0.55, spin: [0, 1080, 0]});
  sfx('L2:one+0.5', 'ding', {f: 1320});
  card('L2', '40 HOURS AGO', {y: 0.225, size: 92, style: 'black', until: 'L2.end+0.1', rot: -3});
  cam('L2', {set: shop, on: [0, 1.0, -0.3], h: 2.9, from: [-16, 8], to: {h: 2.45, from: [10, 6]}, cut: 'flash'});

  // --- now: the same key on a velvet stand
  const vip = set.stage();
  prop.cyl(0.5, 0.85, {top: 0.42, color: '#8a1f33'}).at(0, 0, 0);
  prop.box(0.66, 0.12, 0.66, {color: '#ffd23f', r: 0.05}).at(0, 0.85, 0);
  const star = prop.key({color: '#ffcf33', glow: 0.55}).at(0, 1.2, 0).size(1.35).spin(120);
  fx.glow([0, 1.65, -0.1], {color: '#ffe08a', size: 3.0, pulse: 0.15}); fx.air('stars', {area: [3, 3, 2], n: 26, centre: [0, 0.6, 0]});
  const boss = slime({color: '#4fd67a', hat: 'crown'}).at(1.02, 0, 0.55).size(0.92).expr('smug').look('L3', star);
  boss.look('L3:million', 'camera').do('L3:million', 'laugh');
  counter('L3:almost-0.35', {from: 1, to: 999999, dur: 1.15, y: 0.245, size: 150, style: 'plainYellow', fmt: (n) => Math.round(n).toLocaleString('en-US') + ' G', until: 'L3.end+0.2'});
  sfx('L3:almost-0.35+1.15', 'impact');
  cam('L3', {set: vip, on: star, h: 2.0, from: [-20, 6], to: {h: 3.5, from: [8, 4], on: [0.42, 1.25, 0]}, dur: 1.5, cut: 'zoom'});

  // --- one gold
  const poor = person(BUN).at(-0.2, 0, 1.6).expr('sad').show('L4');
  const c2 = prop.coin({r: 0.15}).show('L4').held('L4', poor, 'R', {at: [0, -0.1, 0.05], rot: [92, 0, 0]});
  poor.do('L4', 'show', {expr: false}).look('L4', c2).look('L4:gold', 'camera').expr('L4:gold', 'cry');
  cam('L4', {set: vip, on: poor, at: 'head', h: 1.75, from: [-22, 4], off: [0.02, 0.05], to: {h: 1.35, from: [-10, 2]}, dur: 1.3});
  sfx('L4', 'ding', {f: 990});

  // --- he polishes it. slowly.
  const sh2 = set.stage();
  const pol = slime({color: '#4fd67a', hat: 'crown'}).at(0, 0, 0).size(1.25).expr('smug').look('L5', 'camera');
  const k3 = prop.key({color: '#ffcf33', glow: 0.5}).at(0.42, 0.02, 0.95).rot(0, 0, 74).size(1.3);
  const rag = prop.ball(0.12, {color: '#ff8fc4'}).at(0.02, 0.06, 1.1).size([1.25, 0.7, 0.8]);
  rag.mod((t, o) => { o.p[0] += Math.sin(t * 3.1) * 0.24; o.p[1] += Math.cos(t * 3.1) * 0.05 - Math.sin(t * 3.1) * -0.12; });
  k3.mod((t, o) => { o.r[2] += Math.sin(t * 3.1) * 3; });
  const cry = person(BUN).at(-0.95, 0, -1.3).size(0.95).do('L5', 'cry');
  pol.expr('L5:slowly', 'evil');
  for (let i = 0; i < 4; i++) sfx(`L5+${(0.25 + i * 1.01).toFixed(2)}`, 'swish', {level: 0.7});
  sfx('L5.end+0.5', 'sparkle');
  cam('L5', {set: sh2, on: [0, 0.72, 0.4], h: 2.7, from: [-10, 7], to: {h: 2.0, from: [6, 5]}, dur: 3.4});
};
