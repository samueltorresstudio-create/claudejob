// pruebas de los efectos nuevos (11-12)
(function (G) {
  const GY = 2.135, KN = GY - .02, WT = GY + 1.05;
  const hel = o => Object.assign({ who: 'hel', id: 'h', foot: [3.05, KN, -16.75], wall: WT, face: 'k_chulo', look: [0, 4], pose: { L: { d: [-140, 60] }, R: { d: [140, 60] } } }, o);
  const com = o => Object.assign({ who: 'com', id: 'c', foot: [4.05, KN, -16.7], wall: WT, face: 'k_chulo', look: [-12, 0], pose: { L: { d: [-120, 120] }, R: { d: [120, 150] } } }, o);
  const S = [
    { cam: { p: [3.6, GY + 1.75, -21.6], l: [3.5, GY + 1.6, -16.7], fov: 36 }, chars: [hel(), com({ face: 'k_ahogo' })],
      fx: [{ k: 'nieveCabeza', id: 'h', a: 1 }, { k: 'pajaro', id: 'h', a: 1, t: .3, peck: 1 }, { k: 'carambano', id: 'h', a: 1 }, { k: 'zzz', id: 'c', a: 1, t: .4 }], over: [{ k: 'reloj', t: .3 }] },
    { cam: { p: [3.6, GY + 1.75, -21.6], l: [3.5, GY + 1.6, -16.7], fov: 36 }, chars: [hel({ face: 'k_esfuerzo' }), com({ face: 'k_sorpresa' })],
      fx: [{ k: 'icono', id: 'h', ok: 1 }, { k: 'icono', id: 'c', ok: 0 }, { k: 'copos', id: 'h', a: 1, t: .2 }, { k: 'pajaro', id: 'h', a: .5, t: .3 }, { k: 'cono', id: 'c', x: 888 - 300, y: 1270 - 420, bola: '#f7b7c8' }] },
    { cam: { p: [4.1, GY + 2.1, -24.6], l: [4.1, GY + 1.6, -16.7], fov: 50 }, chars: [hel(), com()], fx: [], over: [{ k: 'cartel', q: [1.9, GY + .25, 4.6, GY + .85, -17.62], a: 1 }] },
    { cam: { p: [11.5, 3.6, -40.0], l: [6.8, 2.6, -45.6], fov: 40 }, chars: [], ene: 1, fx: [{ k: 'alientoG', id: 'e', a: 1 }], over: [{ k: 'conejo', p: [8.2, 2.25, -44.8], dir: -1, hop: .3 }, { k: 'sello', p: [6.0, 3.0, -45.0], rr: 220, c: 1, s: 1 }] },
    { cam: { p: [6.6, 2.55, -45.4], l: [3.6, 3.0, -17.0], fov: 9 }, chars: [hel(), com()], fx: [], over: [{ k: 'cebo', p: [3.6, GY + 1.0, -17.2], up: 1 }], top: [{ k: 'mira', r: 470 }] },
  ];
  G.CLIP84 = { T: 1, FPS: 30, cam: t => S[Math.round(t * 10)].cam,
    scene: t => { const s = S[Math.round(t * 10)], ch = s.chars.slice(); if (s.ene) { const e = { who: 'ene', id: 'e', foot: [6.6, 'SUELO', -45.6], face: 'k_contento', look: [-18, 4] }; e.svg = PRONE(e); ch.push(e); }
      return { chars: () => ch.map(c => Object.assign({}, c)), fx: s.fx, over: s.over, top: s.top, word: 'PRUEBA' }; } };
})(window);
