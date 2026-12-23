// HUMAN LIMIT 032 – you are taller in the morning: the discs lose water during the day.
export default ({set, prop, body, person, cam, fx, card, counter, label, sfx, cue}) => {
  const NAVY = {sky: ['#050b24', '#0b1d4d', '#1a3a7a'], key: ['#e8f2ff', 2.3, 30, 30], hemi: ['#cfe3ff', '#1a2a55', 1.5], fog: ['#0b1d4d', 14, 60]};
  // --- hook: a huge glowing spine is squashed from frame 0
  const v0 = set.void({mood: NAVY, dust: false});
  const sp = body.spine({glass: true, n: 7}).at(0, 0, 0).squeeze(0, 0.75, 1.6).squeeze('L1', 0, 0.01).squeeze('L1:squeezes', 0.6, 1.0);
  const press = prop.arrow3d({color: '#ffd23f'}).rot(0, 0, -90).size(0.7).at(0, 3.6, 0.3).move(0, [0, 2.7, 0.3], 1.6, 'inOut');
  fx.air('bubbles', {n: 30, area: [4, 5, 3], centre: [0, -0.5, -1], size: 1.2});
  card(0, 'SHRINKING', {until: 'L2-0.05', y: 0.13, size: 150});
  sfx(0.05, 'creak', {dur: 1.4});
  cam(0, {on: [0, 1.2, 0], h: 3.6, from: [20, 4], to: {h: 3.1, from: [-12, 2]}, dur: 1.3});
  cam('L0:morning', {on: [0, 2.0, 0], h: 1.8, from: [60, 12], cut: 'zoom'});
  // walking person, each step
  const st = set.street({mood: 'day'});
  const walker = person({hair: 'short', shirt: '#3a8dde', pants: '#2b2f4a', skin: 'tan'}).at(-2.2, 0, 0).face('right').walk('L1', [2.5, 0], {dur: 2.6});
  cam('L1', {set: st, on: walker, at: 'body', h: 3.2, from: [0, 4], off: [0, -0.06], cut: 'whip'});
  cam('L1:spine', {set: v0, on: [0, 1.0, 0], h: 2.9, from: [35, 6], cut: 'zoom'});
  for (let i = 0; i < 3; i++) sfx(`L1:spine+${(i * 0.35).toFixed(2)}`, 'thud', {level: 0.6});

  // --- discs full of water
  const v1 = set.void({mood: NAVY, dust: false});
  const sp1 = body.spine({n: 4, disc: '#2fa8ff'}).at(0, 0, 0).squeeze('L3:presses', 0.65, 1.2);
  label('L2:discs', 'DISC', [0.25, 0.62, 0.3], {dx: 0.2, dy: -0.05, until: 'L3'});
  for (let i = 0; i < 6; i++) prop.ball(0.06, {color: '#7fdcff', glow: 0.5}).at(-0.15 + (i % 3) * 0.15, 0.62, 0.05 + Math.floor(i / 3) * 0.1).pop(`L2:water+${(i * 0.06).toFixed(2)}`).arc(`L3:presses+${(0.1 + i * 0.08).toFixed(2)}`, [(i % 2 ? 1 : -1) * (0.7 + i * 0.05), 0.4 + i * 0.08, -0.1], {h: 0.3, dur: 0.6});
  fx.burst('L3:presses+0.2', [0, 0.62, 0], {n: 24, color: '#7fdcff', shape: 'ball', speed: 1.2, size: 0.35});
  card('L3:water', 'WATER OUT', {until: 'L4', y: 0.13, size: 140, style: 'plainYellow'});
  sfx('L3:presses', 'splash');
  cam('L2', {set: v1, on: [0, 0.65, 0], h: 1.6, from: [25, 10], to: {h: 1.3, from: [5, 6]}, dur: 2.0, cut: 'flash'});
  cam('L3', {set: v1, on: [0, 0.6, 0], h: 2.0, from: [-20, 8], to: {h: 1.7, from: [0, 4]}, dur: 2.2, cut: 'smooth'});

  // --- 7 mm in 7 hours
  const off = set.studio('#20325e');
  const tall = person({hair: 'curly', shirt: '#e8604f', pants: '#2b2f4a', skin: 'brown'}).at(0, 0, 0).face('camera').expr('neutral');
  tall.expr('L4:millimetres', 'shock');
  const bar = prop.box(1.4, 0.04, 0.04, {color: '#ffd23f', glow: 0.6}).at(0, 2.12, 0.1).move('L4:millimetres', [0, 2.04, 0.1], 0.8, 'inOut');
  tall.mod((t, o) => { const k = Math.min(1, Math.max(0, (t - cue('L4:millimetres')) / 0.8)); o.s[1] *= 1 - 0.04 * k; });
  counter('L4:seven', {from: 0, to: 7, dur: 0.9, y: 0.2, size: 160, style: 'plainYellow', fmt: (n) => '−' + Math.round(n) + ' mm', until: 'L5'});
  cam('L4', {set: off, on: tall, at: 'head', h: 2.2, from: [10, 2], off: [0, -0.07], to: {h: 1.9}, dur: 2.4, cut: 'whip'});

  // --- night: lying down, water flows back
  const bed = set.bedroom({mood: 'night'});
  prop.bed({}).at(0, 0, -0.6);
  const sleeper = person({hair: 'curly', shirt: '#e8604f', pants: '#2b2f4a', skin: 'brown'}).at(0, 0.55, -0.6).do('L5', 'lie', {dur: 5}).expr('L5', 'sleep');
  cam('L5', {set: bed, on: [0, 0.8, -0.6], h: 3.0, from: [10, 30], cut: 'flash'});
  const v2 = set.void({mood: NAVY, dust: false});
  const sp2 = body.spine({glass: true, n: 7}).at(0, 0, 0).squeeze(0, 0.75, 0.01).squeeze('L5:soak', 0, 1.4);
  fx.air('bubbles', {n: 50, area: [3, 3, 2], centre: [0, 0.2, 0.2], size: 1.0});
  sfx('L5:soak', 'sparkle');
  cam('L5:soak', {set: v2, on: [0, 1.2, 0], h: 3.4, from: [-15, 4], to: {h: 3.8}, dur: 1.6, cut: 'zoom'});

  // --- space: up to 3 % taller, loop back to the spine
  const spc = set.space({});
  const astro = body.xray({color: '#58c4ff'}).at(0, 0, 0);
  astro.mod((t, o) => { o.p[1] += Math.sin(t * 1.3) * 0.08; o.r[2] += Math.sin(t * 0.8) * 6; const k = Math.min(1, Math.max(0, (t - cue('L6:taller')) / 0.9)); o.s[1] *= 1 + 0.08 * k; });
  card('L6:three', '+3%', {until: 'END', y: 0.2, size: 190, style: 'plainYellow'});
  sfx('L6:taller', 'riser', {dur: 0.9});
  cam('L6', {set: spc, on: [0, 1.0, 0], h: 2.6, from: [15, 4], off: [0, -0.04], to: {h: 2.9, from: [-10, 2]}, dur: 1.6, cut: 'whip'});
  cam('L6:taller', {set: spc, on: [0, 1.6, 0], h: 2.2, from: [-25, 6], to: {h: 3.0}, dur: 1.8, cut: 'zoom'});
};
