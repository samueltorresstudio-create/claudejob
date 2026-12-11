// clip84c_def.js — GANCHO v2 (11-12, el usuario: «haz el gancho inicial visual más entretenido, con más retención»).
// Un solo plano sin cortes; la cámara no para. Fotograma 0 = la acción absurda en primerísimo plano.
//  0,00–0,70 primerísimo plano contrapicado: boca enorme y un puñado GIGANTE de nieve entrando      «ESTE FRANCOTIRADOR»
//  0,70      ¡ÑAM!: migas hacia la cámara, sacudida
//  0,70–1,60 la cámara se aleja rápido: está escondido tras el muro de la granja; el compañero se gira «SE LLENA LA BOCA»
//  1,60–2,40 sin parar, coge OTRO puñado (polvo de nieve) y se lo mete: segundo ¡ñam!               «DE NIEVE»
//  2,40–3,30 cerebro congelado: se pone azul, tiembla, rayitas; zoom rápido a su cara               «CADA VEZ QUE VA A APUNTAR»
//  3,30–4,30 apunta con el fusil, boca llena, mirada de chulo
//  4,30–6,00 la cámara viaja al TERMÓMETRO del poste: el mercurio cae a −20 y se escarcha           «A VEINTE BAJO CERO»
(function (G) {
  const GY = 2.135, KN = GY - .02, WT = GY + 1.05, MOUTH_R = [-290, -330];
  const AZUL = ['#d6ecff', '#b8dcfa', '#9cc8f0', '#6c9cc8'], PIEL = ['#fdf4d8', '#f5e4bc', '#ecd0b0', '#d8b49c'];
  const cl = x => Math.max(0, Math.min(1, x)), sm = x => { x = cl(x); return x * x * (3 - 2 * x); }, u = (t, a, b) => sm((t - a) / (b - a));
  function K(t, keys) { if (t <= keys[0][0]) return keys[0][1]; for (let i = 1; i < keys.length; i++) { const [t1, v1] = keys[i], [t0, v0] = keys[i - 1];
      if (t <= t1) { const k = sm((t - t0) / (t1 - t0)); return Array.isArray(v0) ? v0.map((a, j) => a + (v1[j] - a) * k) : v0 + (v1 - v0) * k; } } return keys[keys.length - 1][1]; }
  const hx = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)), toH = c => '#' + c.map(v => Math.round(v).toString(16).padStart(2, '0')).join('');
  const mixC = (A, B, k) => A.map((a, i) => toH(hx(a).map((v, j) => v + (hx(B[i])[j] - v) * k)));
  const N = (t, s) => Math.sin(t * 1.7 + s) * .6 + Math.sin(t * 2.9 + s * 2.1) * .4;
  const B1 = .7, B2 = 2.2, T = 6;
  const CAM = [[0, { p: [2.9, GY + 1.33, -18.6], l: [3.05, GY + 1.6, -16.75], fov: 48 }], [B1, { p: [3.05, GY + 1.37, -18.22], l: [3.08, GY + 1.62, -16.75], fov: 42 }],
    [1.6, { p: [3.6, GY + 1.75, -21.0], l: [3.5, GY + 1.55, -16.7], fov: 36 }], [2.4, { p: [3.42, GY + 1.7, -20.5], l: [3.35, GY + 1.55, -16.7], fov: 34 }],
    [2.75, { p: [3.15, GY + 1.6, -19.4], l: [3.08, GY + 1.55, -16.75], fov: 32 }], [3.3, { p: [3.2, GY + 1.62, -19.5], l: [3.1, GY + 1.55, -16.75], fov: 32 }],
    [3.9, { p: [3.6, GY + 1.75, -20.9], l: [3.5, GY + 1.55, -16.7], fov: 36 }], [4.7, { p: [4.45, GY + 1.85, -19.6], l: [4.8, GY + 1.75, -17.3], fov: 44 }], [T, { p: [4.6, GY + 1.85, -19.35], l: [4.85, GY + 1.78, -17.3], fov: 44 }]];
  const shake = (t, t0) => t > t0 && t < t0 + .25 ? Math.exp(-(t - t0) * 12) * Math.sin(t * 95) : 0;
  function cam(t) { const ks = k => CAM.map(([tt, c]) => [tt, c[k]]); const sh = .02 * shake(t, B1) + .012 * shake(t, B2); const p = K(t, ks('p'));
    const merc = K(t, [[0, 6], [4.4, 6], [5.3, -20]]), frost = u(t, 4.9, 5.8);
    return { p: [p[0] + sh, p[1] + sh * .6, p[2]], l: K(t, ks('l')), fov: K(t, CAM.map(([tt, c]) => [tt, c.fov])), thermo: { pos: [4.85, GY + 1.85, -17.32], v: merc, frost } }; }
  const WORDS = [[0, 'ESTE'], [.3, 'FRANCOTIRADOR'], [.95, 'SE LLENA'], [1.3, 'LA BOCA'], [1.7, 'DE NIEVE'], [2.5, 'CADA VEZ'], [2.85, 'QUE VA'], [3.15, 'A APUNTAR'], [4.35, 'A VEINTE'], [4.85, 'BAJO CERO']];
  const word = t => { let w = ''; for (const [a, s] of WORDS) if (t >= a) w = s; return w; };
  function scene(t) {
    const handR = K(t, [[0, [-170, 40]], [.35, [-230, -150]], [B1 - .05, [-270, -290]], [B1 + .05, MOUTH_R], [1.0, MOUTH_R], [1.4, [140, 60]], [1.6, [140, 60]], [1.78, [40, 230]], [1.86, [40, 230]], [2.0, [-120, -90]], [B2 - .05, [-250, -270]], [B2 + .05, MOUTH_R], [2.5, MOUTH_R], [2.8, [140, 60]]]);
    const conNieve = t < B1 + .05 || (t > 1.84 && t < B2 + .05);
    const bite = tb => t > tb && t < tb + .14 ? 1 - (t - tb) / .2 : 0;
    const comiendo = (t > B1 && t < 1.65) || (t > B2 && t < 3.3);
    const frio = u(t, 2.45, 2.6) * (1 - u(t, 3.15, 3.35)), chew = comiendo && frio < .5 ? Math.abs(Math.sin(t * 11)) : 0;
    const abre = t < B1 || (t > 2.05 && t < B2);
    const face = abre ? 'k_sorpresa' : frio > .5 ? 'k_ahogo' : comiendo ? 'k_contento' : 'k_chulo';
    const apunta = u(t, 3.3, 3.6);
    const hel = { who: 'hel', id: 'h', foot: [3.05 + frio * .012 * Math.sin(t * 70), KN, -16.75], wall: WT, face,
      look: K(t, [[0, [0, 6]], [B1, [0, 4]], [1.6, [-10, 0]], [1.8, [4, 8]], [2.3, [0, 0]], [3.4, [-16, 0]]]), skin: mixC(PIEL, AZUL, frio * .85),
      lean: K(t, [[0, -6], [B1, -8], [B1 + .1, 6], [1.0, 0], [1.75, 9], [1.9, 3], [B2, -7], [B2 + .1, 5], [2.6, 0]]),
      head: [N(t, 1) * 2 + 4 * chew, -6 * chew + (abre ? -10 : 0), abre ? -8 : 0], talk: abre ? .95 : chew * .25,
      squash: (t > B1 && t < B1 + .12) || (t > B2 && t < B2 + .12) ? .06 : 0, blink: 0,
      pose: { L: { d: [-140, 60] }, R: { d: apunta > 0 ? K(t, [[3.3, [140, 60]], [3.6, [120, -180]]]) : handR, front: (t > .18 && t < 1.1) || (t > B2 - .25 && t < 2.6) ? 0 : 1 } },
      gun: apunta > 0 ? { ang: K(t, [[3.3, -55], [3.6, -6]]), ps: 1.2, hand: 'R' } : undefined };
    const gira = u(t, .9, 1.2);
    const com = { who: 'com', id: 'c', foot: [4.05, KN, -16.7], wall: WT, face: gira > .5 ? (t > 3.0 ? 'k_rabia' : 'k_sorpresa') : 'k_chulo', look: [K(t, [[0, 6], [.9, 6], [1.2, -18]]), 0],
      lean: -6 * gira + N(t, 4), head: [N(t, 3) * 2, 0, -8 * gira], pose: { L: { d: [-120, 120] }, R: { d: [120, 150] } } };
    const fx = [{ k: 'puff', id: 'h', a: t > 1.8 && t < 2.4 ? (t - 1.8) / .6 : 0 }, { k: 'manoNieve', id: 'h', a: conNieve ? 1 : 0, s: t < B1 + .1 ? 2.4 : 1.8 },
      { k: 'bocaNieve', id: 'h', a: bite(B1) || bite(B2) || (comiendo && frio < .5 ? .35 + .1 * chew : 0), s: 1.6 },
      { k: 'migas', id: 'h', a: t > B1 && t < B1 + .8 ? (t - B1) / .8 : (t > B2 && t < B2 + .8 ? (t - B2) / .8 : 0) },
      { k: 'escalofrio', id: 'h', a: frio }, { k: 'aliento', id: 'c', a: 1 }];
    return { chars: () => [hel, com].map(c => JSON.parse(JSON.stringify(c))), fx, word: word(t), k: (t * .45) % 1 };
  }
  G.CLIP84 = { T, FPS: 30, cam, scene };
})(window);
