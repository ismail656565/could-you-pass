// HiddenFrontlines 039 – the Four Chaplains, USAT Dorchester, 3 Feb 1943. Generic models, no portraits, no bodies, no drowning shown.
export default ({set, person, prop, obj, mesh, g, mat, flat, cam, fx, card, stamp, sfx, shake, cue}) => {
  const CHAP = {skin: 'light', hat: 'officer', hatColor: '#6b6a4a', outfit: 'uniform', shirt: '#7b7a55', pants: '#5d5c40', scarf: '#4a4a36'};
  const CHAP2 = {...CHAP, skin: 'fair'}, CHAP3 = {...CHAP, skin: 'tan'};
  const GI = {skin: 'light', hat: 'beanie', hatColor: '#4f5a3a', shirt: '#6f7a52', pants: '#55603e', build: 'adult'};
  const NIGHT = 'night';
  const vest = () => obj([mesh(g.box(0.46, 0.55, 0.24, 0.06), mat('#ff7a1a'), {at: [0, 0, 0]}), mesh(g.box(0.48, 0.05, 0.26, 0.01), mat('#f2f2f2'), {at: [0, 0.08, 0]})]);
  const deck = () => {
    obj([mesh(g.box(10, 0.4, 16, 0.02), mat('#6f747a'), {at: [0, -0.2, -3]}),
         ...[...Array(12)].map((_, i) => mesh(g.box(10, 0.01, 0.03), flat('#55595e'), {ink: false, at: [0, 0.01, 4 - i * 1.2]})),
         mesh(g.box(10, 0.9, 0.12, 0.02), mat('#5d6268'), {at: [0, 0.45, -5.5]}),
         mesh(g.box(1.6, 5, 1.6, 0.05), mat('#5d6268'), {at: [2.6, 2.5, -9]})]);
    fx.air('snow', {area: [10, 5, 8], centre: [0, 0, -1], size: 0.7});
  };

  // --- frame 0: listing deck at night, a chaplain (back view) holds out his own orange life jacket
  const s0 = set.sea({mood: NIGHT, wave: 0.5, clouds: false}); s0.nightSky(); deck();
  s0.lamp({at: [0, 3, 1], color: '#ffd9a0', power: 1.2, reach: 7});
  const c0 = person(CHAP).at(-0.35, 0, 0.9).face('away').do(0, 'offer', {dur: 3});
  const v0 = vest().held(0, c0, 'R', {at: [0, -0.1, 0.2], until: 'L1:took'});
  v0.hide('L1:took');
  const g0 = person(GI).at(0.2, 0, -0.3).face('camera').expr('scared').look(0, v0);
  [[-1.6, 0.3], [1.8, -1.3], [2.5, -0.5]].forEach(([x, z], i) => person(i ? CHAP2 : CHAP3).at(x, 0, z + 0.6).face('away'));
  card(0, 'THEIR OWN', {until: 'L2-0.05', y: 0.13, size: 190});
  sfx(0.1, 'wind', {dur: 3, level: 0.7}); sfx(0.3, 'creak', {level: 0.7});
  cam(0, {set: s0, on: [0, 1.4, 0.4], h: 3.6, from: [20, 10], to: {h: 3.0, from: [10, 8]}, roll: 10, dur: 1.6, off: [0, -0.06]});
  cam('L0:there', {set: s0, on: g0, at: 'head', h: 1.5, from: [18, 16], roll: 12, cut: 'zoom', dur: cue('L1') - cue('L0:there'), off: [0, -0.07]});

  // --- he takes it off and hands it over
  const v1 = vest().at(0.2, 1.3, -0.15).hide(0).show('L1:took').on(g0, {bone: 'spine', at: [0, 0.1, 0.18]});
  v1.hide(0).show('L2:handed');
  g0.expr('L2:handed', 'awe');
  cam('L1', {set: s0, on: c0, at: 'chest', h: 1.6, from: [-150, 6], roll: 10, cut: 'whip', dur: cue('L2') - cue('L1')});
  cam('L2', {set: s0, on: [0, 1.3, 0.3], h: 3.2, from: [50, 10], to: {h: 2.6, from: [40, 10]}, roll: 12, cut: 'zoom', dur: cue('L3') - cue('L2'), off: [0, -0.05]});

  // --- the torpedo: Dorchester off Greenland
  const s1 = set.sea({mood: NIGHT, wave: 0.6, clouds: false}); s1.nightSky();
  const ship = prop.ship({L: 14, color: '#5f6a75'}).at(0, 0, -12).rot(0, 80, 0);
  for (let x = -6; x <= 6; x += 3) prop.mountain({color: '#e6edf5'}).at(x * 4, 0, -60).size(4);
  fx.explode('L3:torpedoed', [1.5, 0.3, -10], {size: 1.6});
  fx.smoke('L3:torpedoed', [1.5, 1, -11], {size: 1.5, rise: 1.8, color: '#2c2c30', spread: 1.0});
  card('L3', 'FEB 1943', {until: 'L4-0.05', y: 0.13, size: 140, style: 'white'});
  card('L3:greenland', 'NEAR GREENLAND', {until: 'L4-0.05', y: 0.21, size: 100, style: 'red'});
  cam('L3', {set: s1, on: [0, 2.5, -12], h: 12, from: [0, 5], to: {h: 9, from: [8, 6]}, cut: 'flash', dur: cue('L3:troop') - cue('L3'), off: [0, -0.04]});
  cam('L3:troop', {set: s1, on: [-1, 2, -12], h: 9, from: [-20, 4], to: {h: 8, from: [-12, 4]}, cut: 'zoom', dur: cue('L4') - cue('L3:troop'), off: [0, -0.04]});

  // --- in the dark: jackets from a locker, men calmed
  const s2 = set.sea({mood: NIGHT, wave: 0.5, clouds: false}); deck();
  s2.lamp({at: [0, 2.6, 0.5], color: '#ffb766', power: 1.3, reach: 6, flicker: 0.3});
  const box = prop.crate({s: 0.9}).at(-0.8, 0, -0.6);
  const chH = person(CHAP2).at(-0.8, 0, 0.1).face(60).do('L4', 'offer', {dur: 1.2}).do('L4:jackets+0.4', 'offer', {dur: 1.2});
  const line = [0.2, 0.9, 1.6].map((x, i) => person(GI).at(x, 0, 0.3 - i * 0.25).face(-70).expr('worried').expr('L4:calmed', 'neutral'));
  vest().held('L4', chH, 'R', {at: [0, -0.1, 0.2], until: 'L4:jackets+0.4'});
  const chC = person(CHAP3).at(1.2, 0, 1.1).face(-160).do('L4:calmed', 'nod', {dur: 1.2});
  cam('L4', {set: s2, on: [0.3, 1.2, 0.2], h: 3.9, from: [20, 8], to: {h: 3.3, from: [5, 8]}, roll: 6, cut: 'whip', dur: cue('L4:calmed') - cue('L4')});
  cam('L4:calmed', {set: s2, on: line[0], at: 'head', h: 1.5, from: [-45, 4], roll: 8, cut: 'zoom', dur: cue('L5') - cue('L4:calmed'), off: [0, -0.06]});

  // --- arms linked, praying on the slanting deck
  const s3 = set.sea({mood: NIGHT, wave: 0.6, clouds: false}); s3.nightSky(); deck();
  s3.lamp({at: [0, 3, 2], color: '#ffe2b0', power: 1.0, reach: 7});
  const four = [CHAP, CHAP2, CHAP3, CHAP].map((o, i) => person(o).at(-1.05 + i * 0.7, 0, 0).face('away')
    .poseMod((t, p) => { p.azR = 32; p.azL = 32; p.eR = 18; p.eL = 18; p.hP = 14; }));
  stamp('L5:arms', 'ARMS LINKED', {color: '#f2c14e', until: 'L6-0.05'});
  sfx('L5:arms', 'bell', {level: 0.5});
  cam('L5', {set: s3, on: [0, 1.4, 0], h: 3.0, from: [10, 10], to: {h: 3.6, from: [0, 14]}, roll: 16, cut: 'smooth', dur: cue('L5:praying') - cue('L5'), off: [0, -0.05]});
  cam('L5:praying', {set: s3, on: four[1], at: 'head', h: 1.6, from: [25, 6], roll: 18, cut: 'smooth', dur: cue('L6') - cue('L5:praying'), off: [0.1, -0.06]});

  // --- the ship goes under (far away, quiet)
  const s4 = set.sea({mood: NIGHT, wave: 0.5, clouds: false}); s4.nightSky();
  const sink = prop.ship({L: 14, color: '#5f6a75'}).at(0, 0, -14).rot(0, 80, 0);
  sink.turn('L6', [12, 80, -8], 4, 'in'); sink.move('L6', [0, -4.5, -14], 5, 'in');
  fx.glow([0, 1.5, -13], {color: '#ffe2b0', size: 2.0, from: 'L6', alpha: 0.35});
  cam('L6', {set: s4, on: [0, 1.6, -13], h: 9, from: [-6, 3], to: {h: 7, from: [4, 3]}, cut: 'smooth', dur: 5, off: [0, -0.04]});
};
