// WILDLY TRUE – What if the Moon were twice as close? Twice as wide, tides ~8x stronger (tidal force ~ 1/d^3).
export default ({set, label, person, animal, prop, cam, fx, card, stamp, counter, sfx, shake, obj, mesh, g, mat, flat, glass, cue}) => {
  const SPACE = {sky: ['#03040f', '#0a1030', '#141c48'], key: ['#fff1d0', 3.0, -60, 14], hemi: ['#6f86d8', '#1a2040', 0.9], fog: ['#03040f', 300, 900], stars: 2};
  // --- frame 0: the Moon is already rushing toward Earth
  const sp = set.space({mood: SPACE});
  const e0 = prop.earth({r: 0.95, spin: 20, lat: 15}).at(0.55, -1.6, 0.3);
  const m0 = prop.moon({r: 0.5, glow: 0.3}).at(-2.4, 1.2, -6).spin(8);
  m0.move(0, [-0.9, 0.1, -0.6], 1.6, 'out'); m0.grow(0, 1.5, 1.6, 'out');
  fx.trail(m0, {from: 0, until: 1.7, color: '#dfe6ff', size: 0.4, len: 0.6, dy: 0.5});
  sfx(0, 'whoosh', {dur: 1.2, level: 1.3}); shake(1.5, 0.5, 0.4); sfx(1.5, 'impact');
  card(0, '2× CLOSER', {until: 'L1', y: 0.13, size: 150});
  cam(0, {on: [-0.3, 0.2, -0.4], h: 5.2, from: [12, 4], to: {h: 4.2, from: [2, 2]}, dur: 1.8});

  // --- look up: twice as wide
  const st = set.field({mood: 'night'}); st.nightSky(); st.dim(0, 0.3);
  const kid = person({build: 'kid', hair: 'messy', hairColor: '#7a4a24', shirt: '#ff8a3d', pants: '#34477d', skin: 'light'}).at(-0.4, 0, 0.6).face(-20).expr('awe').look('L1', [0.3, 3, -9]).do('L1:twice', 'point');
  const mom = person({hair: 'long', hairColor: '#3a2416', shirt: '#42b883', skin: 'tan', pants: '#5b6fd8'}).at(0.5, 0, 0.35).face(-15).look('L1', [0.3, 3, -9]).do('L1:twice', 'shock');
  const big = prop.moon({r: 1.6, glow: 0.45}).at(0.3, 1.2, -9).size(0.5).grow('L1:twice', 1, 0.6, 'back');
  fx.glow([0.3, 2.8, -8.6], {color: '#dfe6ff', size: 5, from: 'L1'});
  sfx('L1:twice', 'riser', {dur: 0.6}); card('L1:twice', '2× WIDER', {until: 'L2', y: 0.13, size: 140});
  cam('L1', {set: st, on: [0.1, 1.9, -2], h: 6.0, off: [0, -0.04], from: [-8, -2], to: {h: 5.4, from: [6, -1]}, cut: 'flash', dur: 2.2});

  // --- the ocean
  const sea = set.sea({mood: 'night', wave: 0.45, clouds: false}); sea.nightSky();
  const m2 = prop.moon({r: 1.4, glow: 0.45}).at(-1.2, 3.2, -10);
  prop.ship ? prop.ship().at(0.6, 0, -1.5).size(0.5).bob(0.12, 0.6).sway(4, 0.5) : null;
  sfx('L2', 'splash', {level: 0.7}); sfx('L2:ocean', 'boom', {level: 0.6}); shake('L2:ocean', 0.3, 0.5);
  cam('L2', {set: sea, on: [0, 1.4, -2], h: 5.6, from: [0, 4], to: {h: 4.4, from: [10, 2]}, cut: 'whip', dur: 2.0});

  // --- tidal bulges: 8x
  const tb = set.space({mood: SPACE});
  const e3 = prop.earth({r: 0.9, spin: 18, lat: 10}).at(0, -0.9, 0);
  const bulge = obj(mesh(g.ball(48), glass('#3fb4ff', {power: 1.4, base: 0.12, edge: 1.0}), {size: 1})).at(0, 0, 0);
  bulge.mod((t, o) => { const u = Math.min(1, Math.max(0, (t - cue('L3:so')) / 1.2)); const sy = 1.08 + u * 0.45, sr = 1.02 - u * 0.06; o.s[1] *= sy; o.s[0] *= sr; o.s[2] *= sr; });
  const m3 = prop.moon({r: 0.42, glow: 0.35}).at(0, -2.55, 0).spin(10);
  fx.ring('L3:cube', [0, 0, 0], {color: '#7fd0ff', size: 3, dur: 0.6});
  counter('L3:eight', {from: 1, to: 8, dur: 0.8, y: 0.14, size: 230, style: 'yellow', until: 'L5-0.05', fmt: (n) => `${Math.round(n)}× TIDES`});
  sfx('L3:eight', 'impact'); shake('L3:eight', 0.4, 0.4);
  cam('L3', {set: tb, on: [0, -0.8, 0], h: 5.4, from: [0, 8], to: {h: 4.8, from: [8, 6]}, cut: 'zoom', dur: 2.2});
  cam('L3:so', {set: tb, on: [0, -0.5, 0], h: 4.6, from: [-10, 6], to: {h: 4.2, from: [6, 4]}, cut: 'smooth', dur: 2.2});
  label('L4:both', 'NEAR SIDE', [0, -1.3, 0.6], {until: 'L5'}); label('L4:both+0.3', 'FAR SIDE', [0, 1.5, 0.6], {until: 'L5'});
  cam('L4', {set: tb, on: [0, 0, 0], h: 4.0, from: [40, 4], to: {h: 3.6, from: [60, 6]}, cut: 'zoom', dur: 2.6});

  // --- high tide slams the coast
  const bc = set.beach({mood: 'sunset'});
  const surfer = person({hair: 'short', hairColor: '#2a1a10', shirt: '#ffd23f', shorts: true, skin: 'brown'}).at(0.2, 0, 1.2).face('camera').do('L5', 'shock', {keep: true}).run('L5:slam', [0.6, 4.5], {dur: 2.4});
  const wave = obj([mesh(g.box(14, 4.0, 1.8, 0.8), mat('#1f7fd0', {rim: 1, glow: 0.1})), mesh(g.box(14, 0.6, 2.0, 0.3), mat('#eaf8ff', {glow: 0.35}), {at: [0, 2.05, 0.15]})]).at(0, -3, -7);
  wave.move('L5', [0, 1.4, -4.5], 0.9, 'out'); wave.move('L5:slam', [0, 1.4, 1.0], 1.6, 'in');
  fx.splash ? fx.splash('L5:slam+1.1', [0, 0.4, 1.0]) : null;
  sfx('L5:slam', 'splash', {level: 1.4}); sfx('L5:slam+0.9', 'boom'); shake('L5:slam+0.9', 0.6, 0.6);
  card('L5:slam', 'HIGH TIDE', {until: 'L6', y: 0.13, size: 150, style: 'blue'});
  cam('L5', {set: bc, on: [0, 1.1, 0.4], h: 4.2, off: [0, -0.06], from: [-10, 6], to: {h: 3.4, from: [8, 4]}, cut: 'flash', dur: 1.6});
  cam('L5:slam', {set: bc, on: [0, 1.4, -1.2], h: 6.4, from: [70, 3], to: {h: 5.6, from: [80, 3]}, cut: 'whip', dur: 2.0});

  // --- relax: the real Moon drifts away (loop back to space)
  const rl = set.space({mood: SPACE});
  const e5 = prop.earth({r: 0.95, spin: 20, lat: 15}).at(0.55, -1.6, 0.3);
  const m5 = prop.moon({r: 0.5, glow: 0.3}).at(-0.9, 0.1, -0.6).size(1.5).spin(8);
  m5.move('L6:drifting', [-2.0, 1.0, -4.5], 3.5, 'inOut');
  card('L6:about', '3.8 CM / YEAR', {y: 0.13, size: 140, style: 'plainYellow'}); sfx('L6:about', 'ding', {f: 880});
  cam('L6', {set: rl, on: [-0.3, 0.2, -0.4], h: 4.4, from: [2, 2], to: {h: 5.2, from: [12, 4]}, cut: 'zoom', dur: 2.4});
  cam('L6:about', {set: rl, on: m5, h: 3.0, from: [-10, 6], to: {h: 4.4, from: [8, 4]}, cut: 'zoom', dur: 2.6});
};
