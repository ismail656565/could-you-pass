// WILDLY TRUE – What if the sun vanished? Earth keeps its last sunlight for 8 min 20 s.
export default ({set, person, animal, prop, cam, fx, card, stamp, counter, sfx, shake, obj, mesh, g, mat, flat, glass, cue}) => {
  // --- space: the sun is there – and gone
  const sp = set.space({mood: {sky: ['#03040f', '#0a1030', '#141c48'], key: ['#fff1d0', 3.2, -78, 10], hemi: ['#6f86d8', '#1a2040', 0.75], fog: ['#03040f', 300, 900], stars: 2}});
  const sun = obj([mesh(g.ball(56), flat('#ffd23f'), {size: 1.7, ink: false}), mesh(g.ball(48), glass('#ffb02e', {power: 1.6, base: 0.1, edge: 1.2}), {size: 1.95}), mesh(g.ball(48), glass('#ff7a1f', {power: 2.4, base: 0.02, edge: 0.9}), {size: 2.35})]).at(-1.7, 1.5, -4.2);
  sun.mod((t, o) => { const s = 1 + 0.03 * Math.sin(t * 5); o.s[0] *= s; o.s[1] *= s; o.s[2] *= s; });
  sun.grow('L0:vanished', 0.001, 0.22, 'in').hide('L0:vanished+0.24');
  fx.glow([-1.7, 1.5, -3.6], {color: '#ffb84a', size: 11, until: 'L0:vanished+0.15', pulse: 0.05});
  fx.ring('L0:vanished+0.18', [-1.7, 1.5, -4], {color: '#ffe9b0', size: 4.5, dur: 0.6}); fx.burst('L0:vanished+0.18', [-1.7, 1.5, -4], {n: 40, color: ['#ffe28a', '#ff9a2b'], glow: 1, speed: 6, size: 0.09, grav: 0});
  const e0 = prop.earth({r: 0.72, spin: 30, lat: 15}).at(0.85, -0.55, 0.4).bob(0.05, 0.4);
  sfx('L0:vanished+0.1', 'zap'); sfx('L0:vanished+0.16', 'boom', {level: 0.8}); shake('L0:vanished+0.18', 0.7, 0.5);
  card(0, '8 MINUTES LEFT', {until: 'L1:eight', y: 0.13, size: 140});
  cam(0, {on: [-0.75, 0.75, -2.2], h: 5.6, from: [10, 3], to: {h: 4.6, from: [4, 2]}, dur: 1.2});

  // --- the street: nobody notices
  const st = set.street({}).nightSky(); st.dim('L2-0.05', 0.0, 0.16);
  const kid = person({build: 'kid', hair: 'messy', hairColor: '#7a4a24', shirt: '#ff8a3d', pants: '#34477d', skin: 'light'}).at(-0.42, 0, 0.55).expr('happy').do('L0:and', 'waveBoth');
  const mom = person({hair: 'long', hairColor: '#3a2416', shirt: '#42b883', skin: 'tan', pants: '#5b6fd8', glasses: '#22202c'}).at(0.55, 0, 0.3).expr('smile').do('L0:idea', 'shrug', {after: 'smile'});
  const pup = animal('dog').at(-1.15, 0, 1.0).face(50).size(0.85).do('L0', 'wag').do('L2', 'sit').do('L2:night', 'tremble');
  for (const a of [kid, mom]) a.do('L2', 'shock', {keep: true}).look('L2', [0.6, 7, -9]).do('L2:everywhere', 'panic');
  const ball = prop.ball(0.17, {color: '#ff3b5c'}).at(0.05, 0, 1.25).mod((t, o) => { o.p[1] += Math.abs(Math.sin(t * 4.2)) * 0.7; });
  cam('L0:and', {set: st, on: [-0.05, 0.85, 0.4], h: 3.5, off: [0, -0.07], from: [-14, 6], to: {h: 3.1, from: [4, 5]}, cut: 'flash'});
  // last light is still on the way
  const ray = set.space({mood: {sky: ['#03040f', '#0a1030', '#141c48'], key: ['#fff1d0', 3.0, -70, 14], hemi: ['#6f86d8', '#1a2040', 0.85], fog: ['#03040f', 300, 900], stars: 2}});
  const e1 = prop.earth({r: 0.8, spin: 25, lat: 18}).at(0.55, -1.0, 0);
  const beams = [...Array(13)].map((_, i) => obj([mesh(g.cap(0.05, 0.7, 10), flat('#ffe27a'), {ink: false}), mesh(g.cap(0.12, 0.8, 12), glass('#ffb02e', {power: 0.9, base: 0.12, edge: 0.6}), {})]).rot(0, 0, 33).mod((t, o) => { const u = (t * 0.62 + i / 13) % 1, x = (i % 5 - 2) * 0.42; o.p[0] = -3.0 + u * 3.5 + x * 0.55; o.p[1] = 4.6 - u * 5.4 + x * 0.45; o.p[2] = (i % 3 - 1) * 0.35; }));
  counter('L1:eight', {from: 500, to: 0, dur: cue('L1.end') - cue('L1:eight') + 0.1, lin: true, y: 0.14, size: 210, style: 'yellow', until: 'L2-0.05', fmt: (n) => `${Math.floor(n / 60)}:${String(Math.floor(n % 60)).padStart(2, '0')}`});
  sfx('L1', 'whoosh', {dur: 0.8}); sfx('L1:on', 'riser', {dur: 0.9});
  cam('L1', {set: ray, on: [0.1, 0.75, 0], h: 5.4, from: [-16, 6], to: {h: 4.6, from: [2, 4], on: [0.25, 0.2, 0]}, cut: 'whip', dur: 2.4});
  cam('L1:its', {set: ray, on: [0.35, -0.55, 0], h: 3.0, from: [-52, 16], to: {h: 2.6, from: [-30, 10]}, cut: 'zoom', dur: 1.9});

  // --- night. everywhere.
  cam('L2', {set: st, on: [-0.05, 0.95, 0.4], h: 3.2, from: [6, 3], to: {h: 2.8, from: [-4, -2]}, cut: 'cut', dur: 1.3});
  sfx('L2', 'impact'); shake('L2', 0.5, 0.4);
  const mn = set.space({mood: {sky: ['#02030a', '#050a20', '#0a1230'], key: ['#dfe6ff', 2.6, 40, 30], hemi: ['#4a5a9a', '#0a0e22', 0.7], fog: ['#02030a', 300, 900], stars: 2}});
  const moon = prop.moon({r: 1.15, glow: 0.35}).at(0, -0.2, 0).spin(6); mn.dim('L2:moon', 0.05, 0.7); sfx('L2:goes', 'riser', {dur: 0.5});
  cam('L2:even', {set: mn, on: moon, h: 4.4, from: [-8, 4], to: {h: 3.6, from: [4, 2]}, cut: 'zoom'});

  // --- Earth flies off in a straight line
  const orb = set.space({mood: {sky: ['#03040f', '#0a1030', '#1c1a4a'], key: ['#c9d6ff', 2.4, 40, 36], hemi: ['#7f95e8', '#1a2040', 1.0], fog: ['#03040f', 300, 900], stars: 2}});
  const track = obj(mesh(g.torus(2.6, 0.022, 360, 120), flat('#6f86d8', {alpha: 0.6}), {rot: [90, 0, 0]})).at(0, 0, 0);
  const e2 = prop.earth({r: 0.42, spin: 160}).at(0, 0, 0);
  e2.mod((t, o) => { const c = cue('L3:shoots'), w = 1.25, a = -0.9 + Math.min(t, c) * w; let x = Math.sin(a) * 2.6, z = Math.cos(a) * 2.6; if (t > c) { const d = (t - c) * 3.6; x += Math.cos(a) * d; z += -Math.sin(a) * d; } o.p[0] = x; o.p[1] = -0.42; o.p[2] = z; });
  fx.trail(e2, {from: 'L3:shoots', color: '#7fd0ff', size: 0.3, len: 0.7, dy: 0.42}); sfx('L3:shoots', 'whoosh', {dur: 0.8, level: 1.3}); fx.speed('L3:shoots', 0.6); shake('L3:shoots', 0.4, 0.4);
  cam('L3', {set: orb, on: e2, h: 3.6, from: [-6, 34], to: {from: [14, 24], h: 2.9}, dur: 1.4, cut: 'whip', follow: true});
  cam('L3:shoots', {set: orb, on: e2, h: 2.7, from: [28, 14], to: {h: 3.9, from: [46, 20]}, cut: 'smooth', glide: 0.35, follow: true});

  // --- freezing within days
  const ice = set.snow({mood: 'night', trees: 10}); ice.nightSky(); ice.dim(0, 0.62);
  const k2 = person({build: 'kid', hair: 'messy', hairColor: '#7a4a24', hat: 'beanie', hatColor: '#ff8a3d', scarf: '#ffd23f', shirt: '#ff8a3d', skin: '#bcd6ea'}).at(-0.45, 0, 0.4).do('L4', 'tremble');
  const p2 = animal('dog', {c: '#a9c4d8', c2: '#e6f1f8'}).at(0.55, 0, 0.75).face(-30).do('L4', 'tremble').size(0.9);
  for (const [x, z, h] of [[-1.5, -0.6, 1.5], [1.4, -0.9, 2.0], [0.4, -1.6, 1.2], [-0.6, -2.0, 2.3]]) prop.cone(0.24, h, {color: '#a9e4ff', rim: 1, glow: 0.2, seg: 6}).at(x, 0, z).pop(`L4:freezing${x > 0 ? '+0.12' : ''}`);
  sfx('L4', 'wind', {dur: 4, level: 1.4}); sfx('L4:freezing', 'sparkle'); fx.burst('L4:freezing', [0, 1.1, 0.4], {n: 34, color: ['#ffffff', '#a9e4ff'], shape: 'flake', size: 0.07, speed: 3.6});
  counter('L4', {from: 59, to: 0, dur: 2.0, y: 0.14, size: 190, style: 'blue', until: 'L5-0.05', fmt: (n) => `${Math.round(n)}°F`});
  cam('L4', {set: ice, on: [0, 0.85, 0.3], h: 3.1, from: [-14, 6], to: {h: 2.5, from: [8, 4]}, shake: 0.05, cut: 'flash'});

  // --- one year later
  const gl = set.space({mood: {sky: ['#02030c', '#060d28', '#0f1c46'], key: ['#cfe2ff', 2.4, 44, 36], hemi: ['#8fb0ff', '#1a2448', 1.15], fog: ['#02030c', 300, 900], stars: 2}});
  const e3 = prop.earth({r: 1.35, spin: 12, lat: 20}).at(0, -1.0, 0), frost = obj(mesh(g.ball(56), mat('#e4f3ff', {alpha: 0.86, rim: 1}), {size: 1.372})).at(0, 0.35, 0).show('L5'); frost.mod((t, o) => { const s = 0.96 + 0.04 * Math.min(1, Math.max(0, (t - cue('L5')) / 0.9)); o.s[0] *= s; o.s[1] *= s; o.s[2] *= s; });
  counter('L5:minus', {from: 0, to: -100, dur: 0.9, y: 0.15, size: 230, style: 'plain', until: 'L6-0.05', fmt: (n) => `${Math.round(n).toString().replace('-', '−')}°F`});
  cam('L5', {set: gl, on: [0, 0.35, 0], h: 5.6, from: [-10, 8], to: {h: 4.6, from: [8, 4]}, cut: 'zoom'});

  // --- but deep in the ocean ...
  const sea = set.underwater({mood: {sky: ['#0d5a8c', '#0b3f6b', '#072a4f'], key: ['#b8ecff', 2.0, 20, 56], hemi: ['#7fd0f0', '#1a4468', 1.25], fog: ['#0b3a62', 6, 26]}});
  for (const [x, z, h] of [[-0.7, -0.9, 1.7], [0.75, -1.3, 2.2], [0.1, -2.0, 1.4]]) { const v = prop.cone(0.62, h, {color: '#4a3b46', top: 0.2}).at(x, 0, z); const top = [x, h * 0.96, z]; prop.ball(0.21, {color: '#ff5a1f', glow: 1.4}).at(x, h - 0.2, z).size([1, 0.5, 1]).pulse(0.05, 60); fx.burst('L6:next', top, {n: 14, color: ['#ffb347', '#ff6a2b'], glow: 1, size: 0.05, speed: 1.6, up: 2.4, grav: 1.2, life: 1.6}); fx.smoke(0, top, {until: 'END', rate: 9, size: 0.4, rise: 1.4, spread: 0.2, life: 2.0, color: '#d9e8ee', alpha: 0.5}); fx.glow(top, {color: '#ff8a3a', size: 2.6, pulse: 0.2}); }
  const fish = [...Array(6)].map((_, i) => obj([mesh(g.ball(20), mat(['#ffd23f', '#ff6f91', '#7ff4d0'][i % 3], {glow: 0.5}), {size: [0.2, 0.13, 0.08]}), mesh(g.cone(0.11, 0.17, 4), mat(['#ffd23f', '#ff6f91', '#7ff4d0'][i % 3], {glow: 0.5}), {rot: [0, 0, 90], at: [-0.25, 0, 0]}), mesh(g.ball(10), flat('#0c0914'), {ink: false, size: 0.028, at: [0.11, 0.03, 0.07]})], {h: 0.2}).mod((t, o) => { const a = t * 0.8 + i * 1.05; o.p[0] = Math.sin(a) * (0.9 + i * 0.09); o.p[1] = 1.25 + Math.sin(t * 1.3 + i) * 0.35 + (i % 3) * 0.2; o.p[2] = 0.35 + Math.cos(a) * 0.5; o.r[1] = Math.cos(a) > 0 ? 0 : 180; o.r[2] = Math.sin(t * 9 + i) * 6; }));
  card('L6:liquid', 'STILL LIQUID', {y: 0.14, size: 150, style: 'plainYellow'}); sfx('L6', 'splash', {level: 0.6}); sfx('L6:liquid', 'ding', {f: 880});
  const ice2 = obj(mesh(g.box(16, 0.7, 12, 0.1), mat('#d6efff', {rim: 1, glow: 0.12}))).at(0, 5.2, -1.5);
  for (let i = 0; i < 26; i++) { const x = (i * 1.37) % 9 - 4.5, z = -((i * 2.11) % 6) + 1.2, h = 0.5 + (i * 0.37) % 0.9; prop.cone(0.16 + (i % 3) * 0.05, h, {color: '#bfe6ff', rim: 1, glow: 0.12, seg: 6}).at(x, 4.9, z).rot(180, 0, 0); }
  cam('L6', {set: sea, on: [0, 2.6, -0.6], h: 7.4, from: [-14, -4], to: {h: 5.0, on: [0, 1.5, -0.5], from: [-4, 8]}, cut: 'whip', dur: 1.6, ease: 'inOut'});
  cam('L6:next', {set: sea, on: [0.75, 1.9, -1.3], h: 2.6, from: [24, 16], to: {h: 2.2, from: [10, 10]}, cut: 'zoom', dur: 1.4});
  cam('L6:the#2', {set: sea, on: [0, 1.35, 0.3], h: 3.4, from: [-12, 5], to: {h: 2.8, from: [6, 3]}, dur: 1.9});
  cam('L6:maybe', {set: sea, on: [0, 2.7, -0.6], h: 5.6, from: [10, -9], to: {h: 6.6, from: [-8, -5]}, dur: 2.8});
};
