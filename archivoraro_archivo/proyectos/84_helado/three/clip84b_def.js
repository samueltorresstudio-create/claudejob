// clip84b_def.js — CLIP DE PRUEBA «comer nieve» v2 (11-12, el usuario: «mejora muchísimo la animación de comer nieve»).
// En la granja, detrás del muro. Un solo plano: la cámara se acerca despacio al helado (sin cortes).
//  0,00–0,55 mira a los lados, disimulando          0,55–0,85 baja la mano al borde del muro (la mano desaparece tras el muro)
//  0,85      coge el puñado: salta polvo de nieve  0,85–1,25 sube el puñado delante de la cara, lo mira con ganas
//  1,15–1,35 abre la boca enorme, cabeza atrás     1,35      ¡ÑAM!: la mano mete la nieve, saltan migas, se le hinchan los carrillos
//  1,45–2,35 mastica con los ojos cerrados (carrillos que suben y bajan, migas en la boca)
//  2,35–2,85 se le congela el cerebro: cara de ahogo, se pone AZUL, tiembla, rayitas de frío
//  2,85–3,10 traga (cabeza arriba, carrillos fuera)  3,10–5,00 cara de chulo, sin vaho; el compañero echa vaho y le mira raro
(function (G) {
  const GY = 2.135, KN = GY - .02, WT = GY + 1.05, MOUTH_R = [-290, -330];
  const AZUL = ['#d6ecff', '#b8dcfa', '#9cc8f0', '#6c9cc8'], PIEL = ['#fdf4d8', '#f5e4bc', '#ecd0b0', '#d8b49c'];
  const cl = x => Math.max(0, Math.min(1, x)), sm = x => { x = cl(x); return x * x * (3 - 2 * x); }, u = (t, a, b) => sm((t - a) / (b - a));
  function K(t, keys) { if (t <= keys[0][0]) return keys[0][1]; for (let i = 1; i < keys.length; i++) { const [t1, v1] = keys[i], [t0, v0] = keys[i - 1];
      if (t <= t1) { const k = sm((t - t0) / (t1 - t0)); return Array.isArray(v0) ? v0.map((a, j) => a + (v1[j] - a) * k) : v0 + (v1 - v0) * k; } } return keys[keys.length - 1][1]; }
  const hx = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)), toH = c => '#' + c.map(v => Math.round(v).toString(16).padStart(2, '0')).join('');
  const mixC = (A, B, k) => A.map((a, i) => toH(hx(a).map((v, j) => v + (hx(B[i])[j] - v) * k)));
  const N = (t, s) => Math.sin(t * 1.7 + s) * .6 + Math.sin(t * 2.9 + s * 2.1) * .4;
  const BITE = 1.35, T = 5;
  const CAM = [[0, { p: [3.75, GY + 1.75, -21.7], l: [3.55, GY + 1.6, -16.7], fov: 36 }], [BITE, { p: [3.55, GY + 1.7, -21.3], l: [3.4, GY + 1.55, -16.7], fov: 35 }], [T, { p: [3.45, GY + 1.66, -21.0], l: [3.35, GY + 1.55, -16.7], fov: 34 }]];
  function cam(t) { const ks = k => CAM.map(([tt, c]) => [tt, c[k]]); const sh = t > BITE && t < BITE + .2 ? .006 * Math.sin(t * 80) : 0; const p = K(t, ks('p'));
    return { p: [p[0] + sh, p[1], p[2]], l: K(t, ks('l')), fov: K(t, CAM.map(([tt, c]) => [tt, c.fov])) }; }
  const WORDS = [[0, 'ESTE'], [.35, 'FRANCOTIRADOR'], [1.05, 'SE LLENA'], [1.45, 'LA BOCA'], [1.85, 'DE NIEVE'], [2.45, 'CADA VEZ'], [2.85, 'QUE VA'], [3.2, 'A APUNTAR'], [3.8, 'A VEINTE'], [4.25, 'BAJO CERO']];
  const word = t => { let w = ''; for (const [a, s] of WORDS) if (t >= a) w = s; return w; };
  function scene(t) {
    const handR = K(t, [[0, [140, 60]], [.55, [140, 60]], [.85, [40, 230]], [.95, [40, 230]], [1.25, [-240, -260]], [BITE - .05, [-250, -270]], [BITE + .05, MOUTH_R], [1.6, MOUTH_R], [1.95, [140, 60]]]);
    const conNieve = t > .9 && t < BITE + .05, comiendo = t > BITE && t < 3.0;
    const frio = u(t, 2.35, 2.55) * (1 - u(t, 2.8, 3.05)), traga = u(t, 2.85, 3.0) * (1 - u(t, 3.0, 3.2));
    const face = t < 1.15 ? 'k_chulo' : t < BITE ? 'k_sorpresa' : t < 2.35 ? 'k_contento' : t < 2.85 ? 'k_ahogo' : 'k_chulo';
    const chew = comiendo && t < 2.35 ? Math.abs(Math.sin((t - BITE) * 11)) : 0;
    const look = K(t, [[0, [0, 0]], [.15, [-16, 0]], [.35, [16, 0]], [.55, [0, 6]], [.9, [4, 8]], [1.2, [2, 4]], [3.1, [0, 0]], [3.4, [-6, 0]]]);
    const hel = { who: 'hel', id: 'h', foot: [3.05 + frio * .012 * Math.sin(t * 70), KN, -16.75], wall: WT, face, look,
      skin: mixC(PIEL, AZUL, frio * .85), lean: K(t, [[.55, 0], [.85, 10], [1.0, 4], [1.2, -4], [BITE, -7], [BITE + .1, 5], [1.6, 0]]),
      head: [N(t, 1) * 2 + 4 * chew, -6 * chew - 14 * traga + (t > 1.15 && t < BITE ? -10 : 0), -6 * traga + (t > 1.15 && t < BITE ? -8 : 0)],
      talk: t > 1.15 && t < BITE ? .95 : chew * .25, blink: (t > 3.2 && (t % 2.6) < .1) ? 1 : 0, squash: t > BITE && t < BITE + .15 ? .06 : 0,
      pose: { L: { d: [-140, 60] }, R: { d: handR, front: t < 1.22 || t > 1.75 ? 1 : 0 } } };   // cerca de la boca la mano va DETRÁS de la cabeza: nada de brazo cruzando la cara
    const mira = u(t, 2.4, 2.8);
    const com = { who: 'com', id: 'c', foot: [4.05, KN, -16.7], wall: WT, face: mira > .5 ? (t > 3.8 ? 'k_rabia' : 'k_sorpresa') : 'k_chulo', look: [K(t, [[0, 6], [2.4, 6], [2.8, -18]]), 0],
      lean: -6 * mira + N(t, 4), head: [N(t, 3) * 2, 0, -8 * mira], pose: { L: { d: [-120, 120] }, R: { d: [120, 150] } } };
    const fx = [{ k: 'puff', id: 'h', a: t > .85 && t < 1.45 ? (t - .85) / .6 : 0 }, { k: 'manoNieve', id: 'h', a: conNieve ? 1 : 0, s: 1.8 },
      { k: 'bocaNieve', id: 'h', a: t > BITE && t < BITE + .14 ? 1 - (t - BITE) / .2 : (comiendo && t < 2.35 ? .35 + .1 * chew : 0), s: 1.6 },
      { k: 'migas', id: 'h', a: t > BITE && t < BITE + .8 ? (t - BITE) / .8 : 0 },
      { k: 'mejillas', id: 'h', a: comiendo && t < 2.95 ? (.85 + .2 * chew) * u(t, BITE, BITE + .08) * (1 - u(t, 2.85, 2.95)) : 0 },
      { k: 'escalofrio', id: 'h', a: frio }, { k: 'aliento', id: 'c', a: 1 }];
    return { chars: () => [hel, com].map(c => JSON.parse(JSON.stringify(c))), fx, word: word(t), k: (t * .45) % 1 };
  }
  G.CLIP84 = { T, FPS: 30, cam, scene };
})(window);
