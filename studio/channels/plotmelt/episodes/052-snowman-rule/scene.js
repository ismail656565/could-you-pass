// PlotMelt 052 – RULE STORY: never wake the snowman. Own characters, cosy chaos, loop.
const KID = {build: 'kid', hair: 'messy', hairColor: '#6b3b1f', shirt: '#e0473a', pants: '#2b2f4a', skin: 'light', scarf: '#ffd23f', hat: 'beanie', hatColor: '#3a8dde'};
const GRANDPA = {build: 'adult', hair: 'bald', beard: 'long', hairColor: '#f1f1f1', shirt: '#7a4a2e', pants: '#3d3a36', skin: 'fair', glasses: true, scarf: '#3fa66b'};

export default ({set, person, prop, obj, mesh, g, mat, flat, cam, fx, card, stamp, sfx, shake, cue}) => {
  const SNOW = '#f7fbff', COAL = '#22242a';
  const snowman = (x, z, rot = 0) => {
    const body = obj([
      mesh(g.ball(), mat(SNOW), {at: [0, 0.5, 0], size: 0.55}),
      mesh(g.ball(), mat(SNOW), {at: [0, 1.25, 0], size: 0.4}),
      mesh(g.ball(), mat(SNOW), {at: [0, 1.85, 0], size: 0.3}),
      mesh(g.cone(0.06, 0.32, 12), mat('#ff8a1f'), {at: [0, 1.83, 0.4], rot: [90, 0, 0]}),
      ...[1.15, 1.3, 1.45].map((y) => mesh(g.ball(), mat(COAL), {at: [0, y - 0.05, 0.39], size: 0.035})),
      mesh(g.cyl(0.03, 0.03, 0.9, 6), mat('#6b4423'), {at: [0.62, 1.45, 0], rot: [0, 0, -55]}),
      mesh(g.cyl(0.03, 0.03, 0.9, 6), mat('#6b4423'), {at: [-0.62, 1.45, 0], rot: [0, 0, 55]}),
      mesh(g.cyl(0.27, 0.27, 0.05, 24), mat(COAL), {at: [0, 2.1, 0]}),
      mesh(g.cyl(0.18, 0.18, 0.32, 24), mat(COAL), {at: [0, 2.28, 0]}),
      mesh(g.cyl(0.185, 0.185, 0.06, 24), mat('#d6312b'), {at: [0, 2.17, 0]}),
    ]).at(x, 0, z).rot(0, rot, 0);
    const open = obj([-0.12, 0.12].map((dx) => mesh(g.ball(), mat(COAL), {at: [dx, 1.95, 0.25], size: 0.05}))).at(x, 0, z).rot(0, rot, 0);
    const shut = obj([-0.12, 0.12].map((dx) => mesh(g.box(0.12, 0.025, 0.04, 0.01), flat(COAL), {at: [dx, 1.95, 0.28]}))).at(x, 0, z).rot(0, rot, 0);
    return {body, open, shut};
  };
  const wake = (sm, c) => { sm.shut.hide(c); sm.open.hide(0).show(c); };
  const asleep = (sm, c) => { sm.open.hide(c); sm.shut.hide(0).show(c); };
  const house = (x, z, col) => obj([mesh(g.box(1.6, 1.4, 1.6, 0.03), mat(col), {at: [0, 0.7, 0]}), mesh(g.cone(1.3, 0.8, 4), mat('#8a3b2e'), {at: [0, 1.8, 0], rot: [0, 45, 0]}), mesh(g.box(0.35, 0.35, 0.02), flat('#ffe9a0'), {at: [0.4, 0.9, 0.81]})]).at(x, 0, z);

  // --- frame 0 + L1: the snowman asleep, the kid's hand already up at his hat
  const s0 = set.snow({mood: 'winter'});
  fx.air('snow', {area: [8, 5, 6], centre: [0, 0, 0]});
  const sm0 = snowman(0.55, 0, -15); wake(sm0, 'L1:hat+0.25');
  const kid = person(KID).at(-0.55, 0, 0.45).face(55).expr('smug').do(0, 'reach', {dur: 1.0}).blink(false);
  kid.do('L1:knocked', 'punch', {dur: 0.6}).expr('L1:hat+0.25', 'shock').do('L1:hat+0.3', 'shock');
  sfx('L1:knocked', 'thud'); sfx('L1:hat+0.25', 'boing');
  card(0, 'NEVER WAKE HIM', {until: 'L1-0.05', y: 0.13, size: 140});
  cam(0, {set: s0, on: [0.1, 1.45, 0.2], h: 2.6, from: [14, 6], to: {h: 2.3, from: [4, 6]}, dur: 1.6, off: [0, -0.07]});
  cam('L0:never', {set: s0, on: kid, at: 'head', h: 1.4, from: [30, 6], cut: 'zoom', dur: cue('L1') - cue('L0:never'), off: [0, -0.06]});
  cam('L1', {set: s0, on: [0.45, 1.9, 0], h: 1.3, from: [-10, 4], to: {h: 1.1}, cut: 'whip', dur: cue('L2') - cue('L1')});

  // --- sigh: the whole street freezes
  const s1 = set.snow({mood: 'winter'});
  const sm1 = snowman(0, 0, 0); wake(sm1, 0);
  [-3.2, 3.2].forEach((x, i) => house(x, -3, i ? '#e9c46a' : '#8ecae6'));
  fx.smoke('L2', [0, 1.8, 0.5], {until: 'L2:whole', color: '#bfe8ff', size: 0.18, rise: 0.3, spread: 0.3, wind: [0, 0, 3], puff: true});
  const ice = obj([mesh(g.box(12, 0.06, 8, 0.01), mat('#9fdcff', {alpha: 0.7, glow: 0.3}))]).at(0, 0.03, -1).size(0.001);
  ice.grow('L2:whole', 1, 0.8, 'out');
  fx.burst('L2:froze', [0, 0.4, 0], {n: 30, color: ['#e8f7ff', '#9fdcff'], shape: 'flake', speed: 2.5, size: 0.08});
  sfx('L2:froze', 'zap');
  stamp('L2:froze', 'FROZEN', {color: '#3a8dde', until: 'L3-0.05'});
  cam('L2', {set: s1, on: [0, 1.6, 0], h: 2.6, from: [20, 8], to: {h: 2.2, from: [5, 8]}, cut: 'zoom', dur: cue('L2:froze') - cue('L2'), off: [0, -0.05]});
  cam('L2:froze', {set: s1, on: [0, 1.2, -1.5], h: 7, from: [0, 18], to: {h: 8, from: [10, 22]}, cut: 'whip', dur: cue('L3') - cue('L2:froze')});

  // --- sneeze: snow inside the kitchen
  const s2 = set.kitchen({});
  fx.air('snow', {area: [5, 3, 4], centre: [0, 0, 0], from: 'L3:snowed'});
  const kid2 = person(KID).at(0, 0, 0.3).face('camera').expr('L3', 'shock').do('L3:snowed', 'tremble', {dur: 3});
  const pile = obj([mesh(g.half(), mat(SNOW), {size: [0.8, 0.3, 0.6]})]).at(0.9, 0, 0.2).size(0.001);
  pile.grow('L3:snowed', 1, 1.2, 'out');
  sfx('L3', 'whoosh'); shake('L3', 0.4, 0.3);
  card('L3:snowed', 'INSIDE', {until: 'L4-0.05', y: 0.13, size: 160, style: 'blue'});
  cam('L3', {set: s2, on: kid2, at: 'head', h: 2.2, from: [15, 8], to: {h: 1.7, from: [5, 8]}, cut: 'whip', dur: cue('L4') - cue('L3'), off: [0, -0.07]});

  // --- stomp: the town buried to the rooftops
  const s3 = set.snow({mood: 'winter'});
  const town = [[-4, -2, '#8ecae6'], [-1.3, -3.5, '#e9c46a'], [1.4, -2.5, '#f4a261'], [4, -3.8, '#a8dadc']].map(([x, z, c]) => house(x, z, c));
  const sm3 = snowman(0, 0, 2.5); wake(sm3, 0);
  sm3.body.drop('L4:stomped', 0.5, 0.3); sm3.open.drop('L4:stomped', 0.5, 0.3);
  const drift = obj([mesh(g.box(16, 1.6, 10, 0.3), mat(SNOW), {at: [0, 0.8, 0]})]).at(0, -1.6, -3).move('L4:stomped+0.2', [0, 0, -3], 1.0, 'out');
  shake('L4:stomped', 0.7, 0.6); sfx('L4:stomped', 'boom');
  fx.dust('L4:stomped', [0, 0.2, 2.5], {size: 2, color: '#ffffff'});
  stamp('L4:rooftops', 'BURIED', {color: '#e0473a', until: 'L5-0.05'});
  cam('L4', {set: s3, on: [0, 1.5, -1], h: 8, from: [0, 14], to: {h: 7, from: [8, 16]}, cut: 'zoom', dur: cue('L5') - cue('L4'), off: [0, -0.04], shake: 0.1});

  // --- grandpa walks out with hot cocoa
  const s4 = set.snow({mood: 'winter'});
  fx.air('snow', {area: [8, 5, 6], centre: [0, 0, 0]});
  const sm4 = snowman(1.0, -0.4, -20); wake(sm4, 0); asleep(sm4, 'L6:fell');
  const gp = person(GRANDPA).at(-2.6, 0, 0.4).face(90).expr('smile').walk('L5', [0.15, 0.3], {dur: 2.2});
  const mug = obj([mesh(g.cyl(0.09, 0.08, 0.2, 16), mat('#d6312b'), {at: [0, 0.1, 0]}), mesh(g.cyl(0.08, 0.08, 0.01, 16), flat('#6b3b1f'), {at: [0, 0.195, 0]}), mesh(g.torus(0.06, 0.015, 1), mat('#d6312b'), {at: [0.1, 0.1, 0], rot: [90, 0, 0]})]);
  mug.held('L5', gp, 'R', {until: 'L6', at: [0, 0, 0.08]});
  mug.at(1.14, 1.6, 0.02).show('L6').hide(0).show('L6');
  fx.smoke('L5', [-1.0, 1.4, 0.5], {until: 'L6', color: '#ffffff', size: 0.08, rise: 0.4, spread: 0.05});
  const smile = obj([mesh(g.torus(0.12, 0.02, 3.1), flat('#22242a'), {rot: [0, 0, 180]})]).at(0.98, 1.76, -0.12).rot(0, -20, 0).hide(0).show('L6:smile');
  fx.glow([1.0, 1.4, -0.2], {color: '#ffc46b', size: 3, from: 'L6:everything', alpha: 0.45});
  fx.burst('L6:melted', [1.0, 0.3, 0], {n: 20, color: ['#9fdcff', '#ffffff'], shape: 'ball', speed: 1.2, size: 0.05});
  card('L5:hot', 'HOT COCOA', {until: 'L6-0.05', y: 0.13, size: 150, style: 'yellow'});
  card('L6:fell', 'zzz', {until: 'L7-0.05', y: 0.13, size: 150, style: 'white'});
  sfx('L6:sip', 'pop'); sfx('L6:melted', 'sparkle');
  cam('L5', {set: s4, on: gp, at: 'body', h: 3.0, from: [20, 6], to: {h: 2.6, from: [10, 6]}, cut: 'whip', dur: cue('L6') - cue('L5'), off: [0, -0.06]});
  cam('L6', {set: s4, on: [0.95, 1.85, -0.3], h: 1.2, from: [-10, 4], to: {h: 1.0}, cut: 'zoom', dur: cue('L6:everything') - cue('L6')});
  cam('L6:everything', {set: s4, on: [0.4, 1.3, 0], h: 3.6, from: [5, 10], to: {h: 3.2, from: [0, 8]}, cut: 'smooth', dur: cue('L7') - cue('L6:everything'), off: [0, -0.05]});

  // --- loop: knock again
  const s5 = set.snow({mood: 'winter'});
  fx.air('snow', {area: [8, 5, 6], centre: [0, 0, 0]});
  const sm5 = snowman(0.55, 0, -15); asleep(sm5, 0); wake(sm5, 'L7:again');
  const kid5 = person(KID).at(-0.55, 0, 0.45).face(55).expr('smug').look('L7', 'camera').do('L7:knocked', 'punch', {dur: 0.6});
  sfx('L7:knocked', 'thud');
  card('L7', 'NEVER WAKE HIM', {y: 0.13, size: 140});
  cam('L7', {set: s5, on: kid5, at: 'head', h: 1.5, from: [25, 6], to: {h: 1.3}, cut: 'whip', dur: cue('L7:hat') - cue('L7'), off: [0, -0.06]});
  cam('L7:hat', {set: s5, on: [0.1, 1.45, 0.2], h: 2.6, from: [14, 6], to: {h: 2.4, from: [8, 6]}, cut: 'zoom', dur: 3, off: [0, -0.07]});
};
