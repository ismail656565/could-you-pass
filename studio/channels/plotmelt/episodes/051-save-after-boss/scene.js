// PlotMelt 051 – GAME-TROPE: the save point is right AFTER the boss. Own characters: Sir Bun and a big red slime boss.
const BUN = {hat: 'knight', hair: 'bald', outfit: 'armor', armor: '#c8d2de', shirt: '#7f8ca3', pants: '#55607a', cape: '#e8384f', skin: 'light', shoes: '#3a4258', gloves: '#8f9bb0'};

export default ({set, person, slime, prop, cam, fx, card, stamp, sfx, shake, obj, mesh, g, mat, cue}) => {
  card(0, 'WHEN THE SAVE POINT IS RIGHT AFTER\nTHE BOSS WHO KILLED YOU 12 TIMES', {y: 0.105, size: 56, style: 'white', font: 'Alfa', rot: 0, maxW: 0.94});
  const crystal = () => obj([
    mesh(g.cone(0.32, 0.55, 6), mat('#5ff0ff', {glow: 0.9}), {at: [0, 0.27, 0]}),
    mesh(g.cone(0.32, 0.55, 6), mat('#5ff0ff', {glow: 0.9}), {at: [0, -0.27, 0], rot: [180, 0, 0]}),
  ]);

  // --- frame 0: respawn at the entrance, ATTEMPT 13
  const a = set.dungeon({pillars: false});
  const bun = person(BUN).at(0, 0, 0.4).face('camera').expr('sad');
  fx.flash(0.05); fx.burst(0.05, [0, 1.0, 0.4], {n: 30, color: ['#ffffff', '#7ff4ff'], speed: 3, shape: 'star', size: 0.08});
  fx.ring(0.05, [0, 0.05, 0.4], {color: '#7ff4ff', size: 2.2});
  sfx(0, 'zap');
  bun.do(0.3, 'facepalm', {dur: 1.6}).expr('L0:again', 'angry');
  card(0.2, 'ATTEMPT 13', {until: 'L1-0.05', y: 0.25, size: 110, style: 'black', rot: -3});
  cam(0, {set: a, on: bun, at: 'head', h: 1.9, from: [8, 4], to: {h: 1.5, from: [-6, 3]}, dur: 1.8, off: [0, -0.07]});
  cam('L0:again', {set: a, on: bun, at: 'head', h: 1.2, from: [0, 2], cut: 'zoom', dur: cue('L1') - cue('L0:again'), off: [0, -0.06]});

  // --- the long walk, same spikes
  const w = set.dungeon({pillars: false, mood: 'dungeon'});
  const walker = person(BUN).at(-2.6, 0, 0.6).face('right').expr('sleepy');
  walker.walk('L1', [2.6, 0.6], {dur: 3.6});
  const spikes = [];
  for (const x of [-1.2, 0.2, 1.5]) spikes.push(prop.cone(0.18, 0.55, {color: '#b8c0cc'}).at(x, 0, 0.6).size(0.001).grow(`L1:same+${(x + 1.2) * 0.25}`, 1, 0.15, 'snap'));
  walker.do('L1:same', 'jump', {dur: 0.5, expr: false});
  sfx('L1:same', 'swish'); sfx('L1:same#2', 'thud');
  cam('L1', {set: w, on: walker, at: 'body', h: 3.0, from: [0, 8], dur: cue('L1:boss') - cue('L1'), off: [0, -0.04]});

  // --- the boss: he wins with 1 HP
  const arena = set.dungeon({pillars: false, mood: 'red'});
  const boss = slime({color: '#e0262e', hat: 'horns'}).at(0.6, 0, -0.6).size(2.2).expr('evil');
  const hero = person(BUN).at(-1.0, 0, 0.6).face(60).expr('determined');
  prop.sword({}).held('L1:boss', hero, 'R', {at: [0, -0.1, 0.1], rot: [80, 0, 0]});
  boss.do('L1:boss', 'laugh');
  hero.do('L2:time', 'swing', {dur: 0.6}).do('L2:win', 'swing', {dur: 0.6});
  boss.do('L2:win+0.3', 'faint').expr('L2:win+0.3', 'dizzy');
  fx.burst('L2:win+0.3', [0.6, 1.4, -0.4], {n: 24, color: ['#ffd23f', '#ff5a1f'], shape: 'star', speed: 4});
  sfx('L2:time', 'impact'); sfx('L2:win+0.3', 'boom'); shake('L2:win+0.3', 0.5, 0.4);
  hero.expr('L2:one', 'pain').do('L2:one', 'tremble', {dur: 1.2, expr: false});
  card('L2:one', '1 HP', {until: 'L3-0.05', y: 0.25, size: 130, style: 'red'});
  cam('L1:boss', {set: arena, on: [0.2, 1.6, -0.4], h: 4.8, from: [-20, 4], to: {h: 4.2, from: [-8, 6]}, cut: 'whip', dur: cue('L2:one') - cue('L1:boss') + 0.2});
  cam('L2:one', {set: arena, on: hero, at: 'head', h: 1.4, from: [30, 2], cut: 'zoom', dur: cue('L3') - cue('L2:one'), off: [0, -0.06]});

  // --- stagger through the door
  const hall = set.dungeon({pillars: false});
  const door = prop.door({}).at(0, 0, -1.2);
  door.open('L3+0.2');
  const limp = person(BUN).at(0, 0, 1.2).face('away').expr('pain');
  limp.walk('L3', [0, -0.6], {dur: 1.8, sneak: true});
  sfx('L3+0.2', 'creak');
  cam('L3', {set: hall, on: [0, 1.2, 0], h: 3.4, from: [8, 6], to: {h: 2.8, from: [0, 6]}, cut: 'whip', dur: cue('L4') - cue('L3')});

  // --- the save crystal right behind it
  const room = set.dungeon({pillars: false});
  const cr = crystal().at(0, 1.1, -0.6).spin(70).bob(0.08, 1.2);
  fx.glow([0, 1.1, -0.5], {color: '#7ff4ff', size: 1.3, pulse: 0.2});
  room.lamp({at: [0, 1.6, 0], color: '#7ff4ff', power: 0.45, reach: 4});
  prop.sign('CHECKPOINT!', {w: 1.0, post: 0.9}).at(0.7, 0, -1.1).rot(0, -10, 0);
  const seen = person(BUN).at(-0.9, 0, 0.6).face(40).expr('shock').look('L4', cr);
  seen.look('L5', 'camera').expr('L5', 'blank').expr('L5:course', 'angry');
  sfx('L4:crystal', 'sparkle'); sfx('L4:crystal+0.3', 'ding', {f: 1320});
  cam('L4', {set: room, on: [0.3, 1.0, -0.4], h: 2.6, from: [-10, 4], to: {h: 2.1, from: [6, 4]}, cut: 'flash', dur: cue('L5') - cue('L4')});
  cam('L5', {set: room, on: seen, at: 'head', h: 1.5, from: [-30, 2], to: {h: 1.2, from: [-35, 2]}, cut: 'zoom', dur: 1.6, off: [0, -0.07]});
  cam('L5:course', {set: room, on: [-0.4, 1.3, 0], h: 2.6, from: [-18, 4], to: {h: 3.0, from: [-10, 4]}, cut: 'smooth', dur: 2.4, off: [0, -0.06]});
};
