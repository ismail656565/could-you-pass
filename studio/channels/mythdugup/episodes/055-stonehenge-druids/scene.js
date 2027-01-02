// Myth Dug Up 055 (MYTH BUSTED) – druids did not build Stonehenge. Generic figures, no portraits.
const DRUID = (i) => ({skin: ['fair', 'light', 'fair', 'light'][i % 4], hair: ['long', 'bald', 'long', 'ring'][i % 4], hairColor: ['#e8e4dc', '#d8d4cc', '#9a9288', '#e8e4dc'][i % 4], beard: 'long', outfit: 'robe', shirt: '#f6f3ea', belt: '#7a9a3a'});
const STONE = (i) => ({skin: ['tan', 'light', 'tan', 'brown', 'light'][i % 5], hair: ['messy', 'curly', 'long', 'messy', 'short'][i % 5], hairColor: '#3a2618', shirt: ['#8a6a44', '#7a5a3a', '#9a7a50', '#6e5434', '#8a6a44'][i % 5], pants: '#5a4430', sleeves: 'short', belt: '#4a3420'});

export default ({set, person, prop, cam, fx, card, stamp, sfx, obj, mesh, g, mat, flat, cue}) => {
  const SUNSET = 'golden';
  const sarsen = (w = 1.3, h = 4.0, d = 0.8, c = '#9c9488') => obj([mesh(g.box(w, h, d, 0.12), mat(c), {at: [0, h / 2, 0]})], {h, fit: false});
  const lintel = (w = 2.6, c = '#a39b8e') => obj([mesh(g.box(w, 0.6, 0.8, 0.1), mat(c), {at: [0, 0.3, 0]})], {h: 0.6, fit: false});
  const henge = (cx = 0, cz = 0, n = 14, r = 6) => {
    const parts = [];
    for (let i = 0; i < n; i++) {
      const a = (i / n) * Math.PI * 2, x = cx + Math.sin(a) * r, z = cz + Math.cos(a) * r, deg = a * 180 / Math.PI;
      parts.push(sarsen(1.3, 4.0, 0.8, i % 2 ? '#9c9488' : '#aaa296').at(x, 0, z).rot(0, deg, 0));
      if (i % 2 === 0) { const b = a + Math.PI / n; parts.push(lintel(2.9).at(cx + Math.sin(b) * r, 4.0, cz + Math.cos(b) * r).rot(0, b * 180 / Math.PI + 90, 0)); }
    }
    [[-1.6, -1.2], [1.6, -1.2], [0, -2.4]].forEach(([x, z]) => { parts.push(sarsen(1.2, 5.2, 0.9, '#948c80').at(cx + x - 0.7, 0, cz + z)); parts.push(sarsen(1.2, 5.2, 0.9, '#948c80').at(cx + x + 0.7, 0, cz + z)); parts.push(lintel(2.6).at(cx + x, 5.2, cz + z)); });
    return parts;
  };

  // --- 0: the myth – druids haul a giant stone upright at sunset
  const f0 = set.field({mood: SUNSET});
  henge(0, -16, 12, 7);
  const big = sarsen(1.5, 4.6, 0.9, '#aaa296').at(0.8, 0, 0).rot(0, 0, -62);
  big.mod((t, o) => { const k = Math.min(1, Math.max(0, t / 2.6)); o.r[2] = -62 + 52 * k * k * (3 - 2 * k); });
  const dr = [0, 1, 2, 3].map((i) => person(DRUID(i)).at(-2.4 - i * 0.9, 0, (i % 2 ? 0.5 : -0.4)).face(-90).expr(i % 2 ? 'pain' : 'determined').do(0.05 * i, 'pull', {until: 'L1', expr: false}));
  prop.beam([1.9, 3.8, 0.3], [-2.3, 1.2, 0.3], {color: '#c9a46a', r: 0.05});
  prop.beam([1.9, 3.8, -0.3], [-2.3, 1.2, -0.3], {color: '#c9a46a', r: 0.05});
  fx.glow([4, 2.5, -14], {color: '#ffb35a', size: 5});
  fx.dust(0.3, [1.2, 0, 0], {size: 0.9});
  sfx(0, 'creak', {dur: 2.2, level: 0.8}); sfx(2.4, 'thud', {level: 0.8});
  card(0, 'MYTH', {style: 'red', y: 0.13, size: 200, until: 'L1'});
  cam(0, {set: f0, on: [-1.2, 2.0, 0], h: 7.0, from: [-62, 6], off: [0, -0.06], to: {h: 7.6, from: [-50, 8]}, dur: 1.3, ease: 'inOut'});
  cam(1.35, {set: f0, on: [0.2, 2.2, 0], h: 5.2, off: [0, -0.04], from: [-140, 4], to: {h: 4.6}, cut: 'zoom', dur: 1.0});

  // --- 1: WRONG – the finished monument, the druids fade out
  const f1 = set.field({mood: 'golden'});
  henge(0, 0, 14, 6);
  const gh = [0, 1, 2].map((i) => person(DRUID(i)).at(-1.5 + i * 1.5, 0, 8.2).face('camera').expr('shock').hide('L1:before'));
  fx.dust('L1:before', [0, 0, 8.2], {size: 1.4});
  stamp('L1', 'WRONG', {y: 0.15, size: 170, until: 'L1:finished-0.05'});
  card('L1:finished', 'FINISHED FIRST', {style: 'white', y: 0.13, size: 140, until: 'L2-0.05'});
  cam('L1', {set: f1, on: [0, 2.4, 6.5], h: 7.5, from: [0, 8], off: [0, -0.06], to: {h: 6.2, from: [10, 8]}, cut: 'flash', dur: 1.6});
  cam('L1:before', {set: f1, on: [0, 2.0, 0], h: 22, from: [25, 40], to: {h: 24, from: [45, 45]}, cut: 'smooth', dur: 2.2});

  // --- 2: Stone Age Britons raise it, 4–5,000 years ago
  const f2 = set.field({mood: 'day'});
  henge(0, -10, 12, 7);
  const sled = obj([mesh(g.box(1.2, 0.9, 4.2, 0.1), mat('#aaa296'), {at: [0, 0.75, 0]}), ...[-1.4, -0.4, 0.6, 1.6].map((z) => mesh(g.cyl(0.14, 0.14, 1.8, 14), mat('#8a5a34'), {at: [0, 0.14, z], rot: [0, 0, 90]}))], {h: 1.2, fit: false}).at(0.5, 0, 0).rot(0, 90, 0).move('L2', [-0.3, 0, 0], 3.0, 'lin');
  const crew = [0, 1, 2, 3, 4].map((i) => person(STONE(i)).at(-3.2 - (i >> 1) * 0.9, 0, i % 2 ? 0.45 : -0.45).face(-90).expr('determined').do('L2', 'pull', {expr: false}).walk('L2+0.2', [-4.0 - (i >> 1) * 0.9, i % 2 ? 0.45 : -0.45], {dur: 3.0, sneak: true}));
  prop.beam([-1.6, 0.8, 0], [-6.2, 1.1, 0], {color: '#c9a46a', r: 0.04});
  fx.dust('L2', [0.5, 0, 0], {size: 0.8});
  card('L2', 'REAL: STONE AGE', {style: 'green', y: 0.13, size: 140, hl: 'STONE', until: 'L2:four-0.05'});
  card('L2:four', '5,000 YEARS AGO', {style: 'yellow', y: 0.13, size: 140, until: 'L3-0.05'});
  cam('L2', {set: f2, on: [-2.0, 1.2, 0], h: 4.6, from: [-24, 8], off: [0, -0.06], to: {h: 4.0, from: [-8, 6]}, cut: 'whip', dur: 1.8});
  cam('L2:four', {set: f2, on: [-3.6, 1.2, 0], h: 3.6, off: [0, -0.07], from: [-85, 8], to: {h: 3.1}, cut: 'zoom', dur: 1.6});

  // --- 3: timeline – stones in front, a lone druid far at the other end
  const f3 = set.field({mood: 'golden'});
  henge(0, 6, 10, 3.2);
  prop.beam([0, 0.1, 6], [0, 0.1, -20], {color: '#ffd23f', r: 0.35}).draw('L3', 2.0);
  const lone = person(DRUID(0)).size(1.6).at(0, 0, -20).face('camera').do('L3:thousands', 'wave').expr('L3:thousands', 'happy');
  card('L3:thousands', 'THOUSANDS OF YEARS', {style: 'yellow', y: 0.13, size: 120, hl: 'THOUSANDS', until: 'L4-0.05'});
  cam('L3', {set: f3, on: [0, 1.5, -4], h: 14, from: [0, 22], off: [0, -0.02], to: {h: 17, from: [8, 28]}, cut: 'whip', dur: 2.2, ease: 'inOut'});
  cam('L3:thousands', {set: f3, on: [0, 2.6, -20], h: 5.5, off: [0, -0.06], from: [0, 6], to: {h: 4.8}, cut: 'zoom', dur: 1.6});

  // --- 4: 1600s – an antiquarian sketches the stones and writes "DRUIDS"
  const f4 = set.field({mood: 'golden'});
  henge(0, -8, 12, 6);
  const anti = person({skin: 'fair', hat: 'top', hatColor: '#2a2420', hair: 'long', hairColor: '#6b4a2a', outfit: 'coat', shirt: '#4a3a6a', pants: '#2f2a28'}).at(0, 0, 1.0).face(-20).expr('suspicious').do('L4', 'think', {until: 'L4:sixteen'}).do('L4:sixteen', 'write').expr('L4:linked', 'smug');
  const pap = prop.paper('DRUIDS!').size(1.2).held('L4:sixteen', anti, 'L');
  prop.quill().held('L4:sixteen', anti, 'R');
  card('L4:sixteen', '1600s', {style: 'yellow', y: 0.13, size: 200, until: 'L4:linked-0.05'});
  card('L4:linked', 'THE MYTH BEGINS', {style: 'red', y: 0.13, size: 140, until: 'L5-0.05'});
  cam('L4', {set: f4, on: anti, at: 'head', h: 2.2, off: [0, -0.07], from: [30, 6], to: {h: 1.8, from: [15, 5]}, cut: 'flash', dur: 2.0});
  cam('L4:sixteen', {set: f4, on: [0, 1.6, -2], h: 9, from: [-30, 14], off: [0, -0.04], to: {h: 8, from: [-15, 12]}, cut: 'whip', dur: 2.2});
  cam('L4:linked', {set: f4, on: anti, at: 'chest', h: 2.0, off: [0, -0.06], from: [-20, 10], to: {h: 1.7}, cut: 'zoom', dur: 2.0});

  // --- 5: busted + still true – modern druids gather at sunset (loop to frame 0)
  const f5 = set.field({mood: SUNSET});
  henge(0, -6, 14, 6);
  fx.glow([0, 2.2, -14], {color: '#ffb35a', size: 6});
  const mod = [0, 1, 2, 3, 4].map((i) => person({...DRUID(i), hair: ['long', 'bun', 'short', 'curly', 'long'][i], beard: i % 2 ? false : 'long', hairColor: ['#5a3a22', '#2a1a10', '#8a6a44', '#1e140e', '#c8b89a'][i]}).at(-2.6 + i * 1.3, 0, 4.0 - Math.abs(i - 2) * 0.4).face('away').do('L5:still', i % 2 ? 'waveBoth' : 'cheer'));
  fx.burst('L5:busted', [0, 2.6, -6], {n: 30, color: ['#ffd23f', '#ffffff'], shape: 'star', size: 0.08, speed: 4});
  stamp('L5:busted', 'BUSTED', {y: 0.15, size: 170, until: 'L5:still-0.05'});
  stamp('L5:still', 'STILL TRUE', {y: 0.15, size: 150, color: '#1f8a4c', until: 'L5:solstice-0.05'});
  card('L5:solstice', 'SOLSTICE', {style: 'green', y: 0.13, size: 170});
  cam('L5', {set: f5, on: [0, 2.4, -6], h: 16, from: [0, 12], off: [0, -0.04], to: {h: 14, from: [10, 10]}, cut: 'zoom', dur: 1.8});
  cam('L5:still', {set: f5, on: [0, 2.0, 0], h: 9, from: [0, 8], off: [0, -0.04], to: {h: 8, from: [-8, 7]}, cut: 'whip', dur: 2.0});
  cam('L5:solstice', {set: f5, on: [0, 2.4, -6], h: 13, from: [0, 14], off: [0, -0.04], to: {h: 15, from: [0, 12]}, cut: 'zoom', dur: 2.2});
};
