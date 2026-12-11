// clip84d_def.js — COMPARACIÓN DE LA CHIMENEA (11-12, idea del usuario): «como si hubiera un cazador; delante un bosque con muchos
// árboles, detrás se ve el humo, y la cámara vuela hasta la casa echando humo». El cazador es el francotirador enemigo (capucha blanca).
// Un solo plano: 0–2,2 el cazador en el borde del bosque señala el hilo de humo que asoma por encima de las copas; sonríe.
//   2,2–4,4 la cámara sube y vuela por encima de los abetos siguiendo el humo; 4,4–5,6 baja a la cabaña escondida (ventanas con luz, chimenea);
//   5,6–7,0 sube por la columna de humo (transición a la granja: al salir del humo se verá el vaho del compañero).
// Voz: «Y desde lejos, igual que sabes qué casa tiene gente por el humo del tejado… se sabe dónde hay alguien respirando.»
(function (G) {
  const cl = x => Math.max(0, Math.min(1, x)), sm = x => { x = cl(x); return x * x * (3 - 2 * x); }, u = (t, a, b) => sm((t - a) / (b - a));
  function K(t, keys) { if (t <= keys[0][0]) return keys[0][1]; for (let i = 1; i < keys.length; i++) { const [t1, v1] = keys[i], [t0, v0] = keys[i - 1];
      if (t <= t1) { const k = sm((t - t0) / (t1 - t0)); return Array.isArray(v0) ? v0.map((a, j) => a + (v1[j] - a) * k) : v0 + (v1 - v0) * k; } } return keys[keys.length - 1][1]; }
  const N = (t, s) => Math.sin(t * 1.7 + s) * .6 + Math.sin(t * 2.9 + s * 2.1) * .4;
  const T = 7;
  const CAM = [[0, { p: [-56.0, 4.0, -10.8], l: [-64.2, 7.0, -34], fov: 54 }], [2.0, { p: [-56.3, 4.3, -11.6], l: [-64.5, 7.6, -34], fov: 52 }],
    [2.9, { p: [-58.0, 11.5, -16.5], l: [-64.8, 8, -34], fov: 50 }], [3.9, { p: [-62.0, 13, -26.0], l: [-65.5, 4.5, -35.5], fov: 50 }],
    [5.2, { p: [-63.0, 7.4, -29.2], l: [-66, 3.6, -36], fov: 50 }], [6.2, { p: [-63.2, 8.2, -31.0], l: [-64.8, 8.5, -35.6], fov: 56 }], [T, { p: [-64.3, 8.3, -33.6], l: [-64.5, 11.5, -35.4], fov: 62 }]];
  function cam(t) { const ks = k => CAM.map(([tt, c]) => [tt, c[k]]); return { p: K(t, ks('p')), l: K(t, ks('l')), fov: K(t, CAM.map(([tt, c]) => [tt, c.fov])), noFire: true }; }
  const WORDS = [[0, 'Y DESDE'], [.4, 'LEJOS'], [.9, 'IGUAL QUE'], [1.4, 'SABES'], [1.8, 'QUÉ CASA'], [2.3, 'TIENE GENTE'], [2.9, 'POR EL HUMO'], [3.5, 'DEL TEJADO'], [4.6, 'SE SABE'], [5.1, 'DÓNDE HAY'], [5.6, 'ALGUIEN'], [6.0, 'RESPIRANDO']];
  const word = t => { let w = ''; for (const [a, s] of WORDS) if (t >= a) w = s; return w; };
  function scene(t) {
    const se = u(t, .5, .9), ri = u(t, 1.3, 1.6);
    const caz = { who: 'ene', id: 'z', foot: [-59.2, 2.187, -17.0], face: ri > .5 ? 'k_contento' : 'k_chulo', look: [K(t, [[0, 0], [.5, 14]]), -8],
      lean: N(t, 2) * 2 + 3 * se, head: [N(t, 1) * 2 + 6 * ri * Math.sin(t * 14), -ri * 6 * Math.abs(Math.sin(t * 14)), 6 * se],
      pose: { L: { d: [-120, 150] }, R: { d: K(t, [[0, [120, 150]], [.5, [120, 150]], [.9, [250, -380]]]), front: 1 } },
      gun: { ang: -78, ps: 1.2, hand: 'L' } };
    const fx = t < 2.6 ? [{ k: 'aliento', id: 'z', a: 1 }] : [];
    return { chars: () => (t < 2.6 ? [caz] : []).map(c => JSON.parse(JSON.stringify(c))), fx, word: word(t), k: (t * .45) % 1 };
  }
  G.CLIP84 = { T, FPS: 30, cam, scene };
})(window);
