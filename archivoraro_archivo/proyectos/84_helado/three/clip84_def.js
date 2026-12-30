// clip84_def.js — CLIP DE PRUEBA de 6 s del 84 (pedido del usuario 10-12: «cómo interactúan y cómo se mueven»).
// Un solo plano, la cámara se mueve dentro de la trinchera (sin cortes):
//  0,0–1,2  el helado coge un puñado de nieve del parapeto y se lo mete en la boca (fusil en la otra mano)
//  1,2–2,3  entra el sargento andando; se va poniendo ROJO (cara roja aprobada)
//  2,3–2,7  levanta la mano… COLLEJA en el casco: salta la nieve del casco, el helado da un respingo (cara de sorpresa)
//  2,9–4,6  el sargento le grita echando VAHO por la boca (humo realista); el helado, con la boca llena, no echa vaho
//  3,2–6,0  el gordo del gorro de Papá Noel se parte de risa señalando (la punta del gorro se balancea); los de la estufa se giran y se ríen
//  4,4–6,0  el helado, como si nada, coge otro puñado y mira a la colina
// Se carga en comp84.html junto a fx84.js. Expone window.CLIP84 = { T, FPS, cam(t), scene(t) }.
(function (G) {
  const FY = .13, STEPY = .47, MOUTH_R = [-290, -330];
  const ROJA = ['#ff9a88', '#f47664', '#e05a48', '#b83c30'], PIEL = ['#fdf4d8', '#f5e4bc', '#ecd0b0', '#d8b49c'];
  const cl = x => Math.max(0, Math.min(1, x)), sm = x => { x = cl(x); return x * x * (3 - 2 * x); };
  const u = (t, a, b) => sm((t - a) / (b - a));
  // interpolación suave entre llaves [[t, valor], ...] (valor número o vector)
  function K(t, keys) { if (t <= keys[0][0]) return keys[0][1]; for (let i = 1; i < keys.length; i++) { const [t1, v1] = keys[i], [t0, v0] = keys[i - 1];
      if (t <= t1) { const k = sm((t - t0) / (t1 - t0)); return Array.isArray(v0) ? v0.map((a, j) => a + (v1[j] - a) * k) : v0 + (v1 - v0) * k; } }
    return keys[keys.length - 1][1]; }
  const hx = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)), toH = c => '#' + c.map(v => Math.round(v).toString(16).padStart(2, '0')).join('');
  const mixC = (A, B, k) => A.map((a, i) => toH(hx(a).map((v, j) => v + (hx(B[i])[j] - v) * k)));
  const N = (t, s) => Math.sin(t * 1.7 + s) * .6 + Math.sin(t * 2.9 + s * 2.1) * .4;          // vida: pequeño balanceo continuo, distinto por personaje
  const pulse = (t, t0, k = 5) => t < t0 ? 0 : Math.exp(-(t - t0) * k);
  const HIT = 2.68;                                                                               // instante de la colleja

  const CAM = [[0, { p: [3.0, 1.38, 0.25], l: [-0.6, 1.55, -0.62], fov: 38 }], [2.6, { p: [3.3, 1.42, 0.45], l: [-0.4, 1.6, -0.45], fov: 42 }], [6, { p: [3.35, 1.48, 0.62], l: [-0.8, 1.55, 0.05], fov: 52 }]];
  function cam(t) { const ks = k => CAM.map(([tt, c]) => [tt, c[k]]); const sh = pulse(t, HIT, 7) * .025;
    const p = K(t, ks('p')), l = K(t, ks('l')); return { noFire: true, p: [p[0], p[1] + sh * Math.sin(t * 90), p[2]], l, fov: K(t, CAM.map(([tt, c]) => [tt, c.fov])) }; }

  const WORDS = [[0, 'ESTE'], [.3, 'FRANCOTIRADOR'], [.95, 'SE LLENA'], [1.35, 'LA BOCA'], [1.75, 'DE NIEVE'], [2.55, ''], [2.95, '¿Y TÚ'], [3.4, 'MERENDANDO'], [4.15, 'NIEVE?'], [4.85, 'ÉL'], [5.15, 'NI CONTESTA']];
  const word = t => { let w = ''; for (const [a, s] of WORDS) if (t >= a) w = s; return w; };

  function scene(t) {
    const p = pulse(t, HIT, 4.5);
    // ---------- EL HELADO ----------
    const handR = K(t, [[0, [260, -270]], [.45, [270, -250]], [1.05, MOUTH_R], [1.45, MOUTH_R], [1.95, [-10, 470]], [4.3, [-10, 470]], [4.85, [270, -250]], [5.15, [270, -250]], [5.7, [150, -60]]]);
    const nieveMano = (t < 1.1) || (t > 4.95);
    const comiendo = t > 1.05 && t < 2.5 ? (1 - u(t, 1.9, 2.5)) : 0;                              // nieve en la boca (se va tragando)
    const hel = { who: 'hel', id: 'h', foot: [-0.6, STEPY, -0.72], face: (t > HIT && t < 3.5) ? 'k_sorpresa' : 'k_chulo',
      look: t < 1.2 ? [18, -2] : (t > 5.2 ? [30, -12] : [10, -4]), lean: 2 * N(t, 1) - 14 * p, squash: .12 * p,
      head: [N(t, 2) * 3 + 14 * p, -6 * p, -12 * p + (t > 5.2 ? -6 : 0)], blink: (t % 3.1) < .1 ? 1 : 0, talk: comiendo ? .12 + .08 * Math.abs(Math.sin(t * 11)) : 0,
      pose: { L: { d: [-140, 60] }, R: { d: handR, front: 1 } }, gun: { ang: -118 + 6 * p, ps: 1.15, hand: 'L' } };
    // ---------- EL SARGENTO ----------
    const sx = K(t, [[1.2, 0.9], [2.3, -0.05]]), sz = K(t, [[1.2, 0.95], [2.3, 0.25]]), andando = t > 1.2 && t < 2.3;   // entra por la izquierda, pegado a la pared
    const rojo = u(t, 1.9, 3.1);
    const grita = t > 2.95 && t < 4.6;
    const handS = K(t, [[2.2, [120, 150]], [2.5, [170, -640]], [3.05, [170, -640]], [3.45, [320, -170]], [5.2, [320, -170]], [5.8, [120, 150]]]);
    const toMix = t < 2.5 ? 0 : (t < HIT ? u(t, 2.5, HIT) : (t < 3.0 ? 1 : 1 - u(t, 3.0, 3.35)));
    const sar = { who: 'sar4', id: 's', foot: [sx, FY, sz], face: 'k_rabia', skin: mixC(PIEL, ROJA, rojo),
      look: [14, 0], lean: 6 + (andando ? 3 * Math.sin(t * 11) : 0) + (grita ? 4 * Math.sin(t * 13) : 0) + 10 * u(t, 2.45, HIT) * (1 - u(t, 2.9, 3.3)),
      head: [8 + (grita ? 4 * Math.sin(t * 13) : 0), 0, 6], talk: grita ? .45 + .5 * Math.abs(Math.sin(t * 12.5)) : 0, blink: (t % 2.7) < .1 ? 1 : 0,
      walk: andando ? { ph: (t * 1.9) % 1, amp: 1 } : undefined,
      pose: { L: { d: [-160, 60 + (grita ? 40 * Math.sin(t * 13) : 0)] }, R: { d: grita ? [handS[0], handS[1] + 45 * Math.sin(t * 14)] : handS, to: ['h', 300, 600], toMix, front: 1 } } };
    // ---------- EL GORDO (gorro de Papá Noel) ----------
    const rie = u(t, 3.15, 3.45);
    G.__SANTA_SW = .25 * N(t, 4) + rie * .7 * Math.sin(t * 9);
    const gor = { who: 'gor4', id: 'g', foot: [-1.9, FY, 0.82], face: rie > .5 ? 'k_contento' : 'k_chulo', look: [16, 0],
      lean: 2 * N(t, 5) + rie * 6 * Math.sin(t * 16), head: [rie * 5 * Math.sin(t * 16), -rie * 8 * Math.abs(Math.sin(t * 16)), 10 * rie], talk: rie * (.45 + .4 * Math.abs(Math.sin(t * 15))),
      squash: rie * .05 * Math.abs(Math.sin(t * 16)), blink: (t % 3.4) < .1 ? 1 : 0,
      pose: { L: { d: rie > .5 ? [-150, 120 + 30 * Math.sin(t * 16)] : [-120, 150] }, R: { d: K(t, [[3.15, [120, 150]], [3.45, [460, -200]]]), front: 1 } } };
    // ---------- LOS DE LA ESTUFA ----------
    const gira = u(t, 3.5, 3.9);
    const s1 = { who: 'sol1', id: 'f1', foot: [-2.3, FY, 0.05], face: gira > .5 ? 'k_contento' : 'k_chulo', look: gira > .5 ? [18, 0] : [-12, 0],
      head: [0, -gira * 5 * Math.abs(Math.sin(t * 14)), -6 + 12 * gira], talk: gira * (.35 + .3 * Math.abs(Math.sin(t * 14))),
      pose: { L: { d: [-260, -60 + 20 * Math.sin(t * 3)], front: 1 }, R: { d: [-120 + 380 * gira, -40 - 60 * gira], front: 1 } } };
    const s2 = { who: 'sol2', id: 'f2', foot: [-3.2, FY, -0.1], face: gira > .5 ? 'k_contento' : 'k_chulo', look: [14, 0], flip: true,
      head: [0, -gira * 4 * Math.abs(Math.sin(t * 15 + 1)), 0], talk: gira * (.3 + .3 * Math.abs(Math.sin(t * 15 + 1))),
      pose: { L: { d: [-260, -60 + 20 * Math.sin(t * 3 + 1)], front: 1 }, R: { d: [-120, -40], front: 1 } } };
    const fx = [{ k: 'manoNieve', id: 'h', a: t < 1.1 ? 1 - u(t, .95, 1.1) : u(t, 4.9, 5.05) }, { k: 'bocaNieve', id: 'h', a: comiendo }, { k: 'colleja', id: 'h', a: t > HIT ? 1 - u(t, HIT, HIT + .55) : 0 },
      { k: 'aliento', id: 's', a: grita ? 1 : (t > 4.6 ? 1 - u(t, 4.6, 5.3) : 0) }];
    return { chars: () => [hel, sar, gor, s1, s2].map(c => JSON.parse(JSON.stringify(c))), fx, word: word(t), k: (t * .45) % 1 };
  }
  G.CLIP84 = { T: 6, FPS: 30, cam, scene };
})(window);
