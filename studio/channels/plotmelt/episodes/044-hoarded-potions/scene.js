// PlotMelt 044 – he saved every potion for the final boss. Own characters: Sir Bun (knight) and a purple boss slime.
const BUN = {hat: 'knight', hair: 'bald', outfit: 'armor', armor: '#c8d2de', shirt: '#7f8ca3', pants: '#55607a', cape: '#e8384f', skin: 'light', shoes: '#3a4258', gloves: '#8f9bb0'};
const COLS = ['#ff3b6b', '#3bb8ff', '#62e05a', '#ffcf33', '#c86bff'];

export default ({set, person, slime, prop, cam, fx, card, sfx, obj, mesh, g, mat, rng}) => {
  card(0, 'WHEN YOU SAVED EVERY POTION\nFOR THE FINAL BOSS', {y: 0.105, size: 62, style: 'white', font: 'Alfa', rot: 0, maxW: 0.94});

  // a huge bulging backpack (own model)
  const bag = (p) => obj([
    mesh(g.box(0.95, 1.15, 0.7, 0.25), mat('#8a5a2b'), {at: [0, 0.58, 0]}),
    mesh(g.box(0.98, 0.32, 0.74, 0.12), mat('#6d4520'), {at: [0, 1.12, 0]}),
    mesh(g.box(0.12, 1.0, 0.06), mat('#4a2e14'), {at: [-0.25, 0.6, 0.36]}),
    mesh(g.box(0.12, 1.0, 0.06), mat('#4a2e14'), {at: [0.25, 0.6, 0.36]}),
  ], {h: 1.3});

  // --- 1: forty hours, zero potions used
  const road = set.field({mood: 'golden'});
  const bun = person(BUN).at(0, 0, 0).face(25).expr('determined');
  const pack = bag().on(bun, {bone: 'spine', at: [0, -0.15, -0.55]});
  bun.do(0, 'tremble', {dur: 1.6}).expr(0.9, 'worried');
  for (let i = 0; i < 5; i++) prop.potion({color: COLS[i]}).size(0.9).at(-0.3 + i * 0.15, 2.05, -0.5).arc(0.15 + i * 0.12, [-0.9 + i * 0.45, 0.0, 0.7], {h: 0.6, dur: 0.6, spin: [0, 0, 360]});
  card(0, 'POTIONS USED: 0', {y: 0.25, size: 84, style: 'yellow', until: 'L1', rot: -3});
  cam(0, {on: bun, at: 'body', h: 3.6, from: [62, 6], off: [0, -0.06], to: {h: 3.1, from: [50, 4]}, dur: 1.8});
  cam('L0:zero', {on: bun, at: 'body', h: 2.9, from: [110, 10], off: [0, -0.06], cut: 'zoom'});
  cam('L1', {on: bun, at: 'head', h: 1.6, from: [-12, 2], off: [0, -0.06], cut: 'whip'});
  bun.expr('L1', 'smug').do('L1:final', 'think');

  // --- 2: boss arena, one HP left
  const ar = set.arena({mood: 'red'});
  const boss = slime({color: '#8b3bdc', hat: 'horns'}).at(0, 0, -2.4).size(2.6).expr('evil');
  boss.do('L2', 'laugh');
  const hero = person(BUN).at(0, 0, 1.4).face('camera').expr('scared');
  const pack2 = bag().on(hero, {bone: 'spine', at: [0, -0.15, -0.55]});
  card('L2:one', '1 HP', {y: 0.25, size: 120, style: 'red', until: 'L3', rot: 2});
  sfx('L2:one', 'alarm', {dur: 0.8});
  hero.expr('L2:open', 'determined').do('L2:open', 'reach');
  cam('L2', {set: ar, on: [0, 1.6, -0.6], h: 5.6, from: [0, 8], to: {h: 4.8}, dur: 1.2, cut: 'flash'});
  cam('L2:one', {on: hero, at: 'head', h: 1.7, from: [8, 3], off: [0, -0.06], cut: 'zoom'});
  cam('L2:open', {on: hero, at: 'body', h: 2.6, from: [120, 14], off: [0, -0.04], cut: 'smooth'});

  // --- 3: 999 potions pour out and bury the arena
  const pile = [];
  const r = rng(44);
  for (let i = 0; i < 70; i++) {
    const x = (r() - 0.5) * 6, z = -3.2 + r() * 3.6;
    pile.push(prop.potion({color: COLS[i % 5]}).size(1.2).at(x, 0.2 + r() * 1.6, z).hide(0).show(`L3+${(i * 0.025).toFixed(2)}`).drop(`L3+${(i * 0.025).toFixed(2)}`, 6 + r() * 3, 0.55));
  }
  for (let i = 0; i < 45; i++) {
    const x = (r() - 0.5) * 3.4, y = r() * 0.5, z = -1.2 + r() * 0.5;
    const c = `L3+${(0.3 + i * 0.03).toFixed(2)}`;
    prop.potion({color: COLS[(i + 2) % 5]}).size(1.3).at(x, y, z).hide(0).show(c).drop(c, 5, 0.5);
  }
  fx.burst('L3', [0, 2.2, 0.8], {n: 60, color: '#ffe08a', shape: 'star', speed: 4});
  card('L3', '999', {y: 0.25, size: 170, style: 'plainYellow', until: 'L4', rot: -2});
  sfx('L3', 'riser'); sfx('L3+0.6', 'impact');
  cam('L3', {set: ar, on: [0, 1.2, -1], h: 6.5, from: [0, 22], to: {h: 7.5, from: [10, 30]}, dur: 2.0, cut: 'whip', shake: 0.08});

  // --- 4: the boss is stuck, only the eyes
  const ar2 = set.arena({mood: 'red'});
  const boss2 = slime({color: '#8b3bdc', hat: 'horns'}).at(0, -0.25, -1.6).size(2.2).expr('scared');
  boss2.do('L4+0.2', 'wobble');
  for (let i = 0; i < 60; i++) {
    const x = (r() - 0.5) * 4.2, y = r() * 0.75, z = -0.7 + r() * 1.0;
    prop.potion({color: COLS[i % 5]}).size(1.25).at(x, y, z).rot(0, 0, (r() - 0.5) * 50);
  }
  for (let i = 0; i < 8; i++) prop.potion({color: COLS[i % 5]}).size(1.1).at(-1 + i * 0.28, 2.0 + r() * 0.3, -1.6).rot(0, 0, (r() - 0.5) * 70);
  card('L4:stuck', 'STUCK', {y: 0.25, size: 120, style: 'yellow', until: 'L5', rot: -3});
  cam('L4', {set: ar2, on: [0, 1.2, -1.2], h: 4.6, from: [0, 6], to: {h: 3.9}, dur: 1.8, cut: 'zoom'});

  // --- 5: he drinks one. worth it.
  const end = set.arena({mood: 'golden'});
  for (let i = 0; i < 26; i++) prop.potion({color: COLS[i % 5]}).size(1.1).at(-2 + (i % 7) * 0.6, 0, -1.2 - Math.floor(i / 7) * 0.5);
  const sip = person(BUN).at(0, 0, 0.4).face('camera').expr('smug');
  const one = prop.potion({color: '#ff3b6b'}).held('L5', sip, 'R', {at: [0, -0.05, 0.05], rot: [0, 0, 0]});
  sip.do('L5', 'drink', {dur: 1.4}).expr('L5:worth', 'happy').look('L5:worth', 'camera');
  card('L5:worth', '1 HP', {y: 0.25, size: 110, style: 'red', until: 'END', rot: 2});
  sfx('L5+0.4', 'ding', {f: 1320});
  cam('L5', {set: end, on: sip, at: 'head', h: 1.8, from: [-14, 3], off: [0, -0.06], to: {h: 1.45, from: [-4, 2]}, dur: 2.4, cut: 'flash'});
};
