// GENERADO por scripts/montar84.py — no editar a mano (editar clip84v_main.js o los clips)
const SRC = {};
(function (window) {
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
  const CAM = [[0, { p: [2.95, GY + 1.66, -19.9], l: [3.05, GY + 1.5, -16.75], fov: 38 }], [B1, { p: [3.05, GY + 1.66, -19.6], l: [3.08, GY + 1.5, -16.75], fov: 36 }],
    [1.6, { p: [3.6, GY + 1.75, -21.0], l: [3.5, GY + 1.55, -16.7], fov: 36 }], [2.4, { p: [3.42, GY + 1.7, -20.5], l: [3.35, GY + 1.55, -16.7], fov: 34 }],
    [2.75, { p: [3.15, GY + 1.6, -19.4], l: [3.08, GY + 1.55, -16.75], fov: 32 }], [3.3, { p: [3.2, GY + 1.62, -19.5], l: [3.1, GY + 1.55, -16.75], fov: 32 }],
    [3.9, { p: [3.6, GY + 1.75, -20.9], l: [3.5, GY + 1.55, -16.7], fov: 36 }], [4.7, { p: [4.45, GY + 1.8, -19.7], l: [4.8, GY + 1.6, -17.3], fov: 48 }], [T, { p: [4.6, GY + 1.8, -19.45], l: [4.85, GY + 1.62, -17.3], fov: 48 }]];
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

})(SRC.c = {});
(function (window) {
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
    const handR = K(t, [[0, [140, 60]], [.55, [140, 60]], [.85, [40, 230]], [.92, [40, 230]], [1.08, [-120, -90]], [1.25, [-240, -260]], [BITE - .05, [-250, -270]], [BITE + .05, MOUTH_R], [1.6, MOUTH_R], [1.95, [140, 60]]]);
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
      // (sin carrillos hinchados: el usuario 11-12 «están fatal animados»)
      { k: 'escalofrio', id: 'h', a: frio }, { k: 'aliento', id: 'c', a: 1 }];
    return { chars: () => [hel, com].map(c => JSON.parse(JSON.stringify(c))), fx, word: word(t), k: (t * .45) % 1 };
  }
  G.CLIP84 = { T, FPS: 30, cam, scene };
})(window);

})(SRC.b = {});
(function (window) {
// clip84d_def.js v2 (11-12) — COMPARACIÓN DE LA CHIMENEA. El usuario (v1): «muy parado, aburrido y robótico; mejora casa, árboles…».
// v2: cámara en CURVA CONTINUA (Catmull-Rom, sin frenar en cada punto) + cámara al hombro; el cazador ACTÚA (olfatea, gira la cabeza
// de golpe, sorpresa, sonrisa, se agacha y apunta). Un solo plano: 0–1,6 el cazador agachado junto a la roca; 1,6–2,3 latigazo de
// cámara hacia el humo; 2,3–3,9 vuelo rápido entre los abetos por el pasillo; 3,9–4,8 sale al claro y rodea la cabaña (ventanas y farol
// encendidos); 4,8–6,3 sube junto a la chimenea; 6,3–7 se mete en el humo NEGRO (transición a la granja).
// Voz: «Y desde lejos, igual que sabes qué casa tiene gente por el humo del tejado… se sabe dónde hay alguien respirando.»
(function (G) {
  const cl = x => Math.max(0, Math.min(1, x)), sm = x => { x = cl(x); return x * x * (3 - 2 * x); }, u = (t, a, b) => sm((t - a) / (b - a));
  function K(t, keys) { if (t <= keys[0][0]) return keys[0][1]; for (let i = 1; i < keys.length; i++) { const [t1, v1] = keys[i], [t0, v0] = keys[i - 1];
      if (t <= t1) { const k = sm((t - t0) / (t1 - t0)); return Array.isArray(v0) ? v0.map((a, j) => a + (v1[j] - a) * k) : v0 + (v1 - v0) * k; } } return keys[keys.length - 1][1]; }
  // Catmull-Rom (velocidad continua: la cámara no se para en cada punto)
  function CR(t, keys) { const n = keys.length; if (t <= keys[0][0]) return keys[0][1]; if (t >= keys[n - 1][0]) return keys[n - 1][1];
    let i = 0; while (keys[i + 1][0] < t) i++; const P = j => keys[Math.max(0, Math.min(n - 1, j))][1], s = (t - keys[i][0]) / (keys[i + 1][0] - keys[i][0]);
    const p0 = P(i - 1), p1 = P(i), p2 = P(i + 1), p3 = P(i + 2), f = (a, b, c, d) => .5 * (2 * b + (-a + c) * s + (2 * a - 5 * b + 4 * c - d) * s * s + (-a + 3 * b - 3 * c + d) * s * s * s);
    return Array.isArray(p1) ? p1.map((_, j) => f(p0[j], p1[j], p2[j], p3[j])) : f(p0, p1, p2, p3); }
  const N = (t, s) => Math.sin(t * 1.7 + s) * .6 + Math.sin(t * 2.9 + s * 2.1) * .4;
  const T = 7;
  // v5 (11-12, el usuario: «no me gusta cuando baja al suelo enfrente de la casa; la cámara parece que va a parones»):
  // la cámara ya NO baja al suelo: grúa desde el cazador, vuelo por encima de las copas, vista AÉREA 3/4 de la cabaña en su claro,
  // giro alrededor hasta la chimenea y se mete en el humo. SIN PARONES: una sola curva (Catmull-Rom) recorrida por LONGITUD DE ARCO
  // con un perfil de velocidad suave (arranca, corre sobre los árboles, más pausada en la cabaña); el zoom va en la misma curva.
  const PRE = [[0, { p: [-56.5, 2.85, -13.4], l: [-59.3, 3.0, -18.4], f: 38 }], [1.45, { p: [-56.95, 2.9, -14.3], l: [-59.7, 3.15, -18.2], f: 35 }]];
  const KS = [PRE[1][1],
    { p: [-57.1, 9.5, -14.8], l: [-60.5, 8.6, -21.5], f: 44 }, { p: [-58.8, 13.1, -20.3], l: [-63.4, 9.5, -33.0], f: 54 },
    { p: [-60.6, 13.4, -25.6], l: [-65.2, 6.5, -35.5], f: 56 }, { p: [-59.6, 8.4, -29.4], l: [-65.8, 4.3, -35.8], f: 54 },
    { p: [-59.9, 9.6, -31.0], l: [-65.6, 5.0, -35.8], f: 56 }, { p: [-61.3, 10.6, -32.9], l: [-64.9, 7.4, -35.5], f: 54 },
    { p: [-63.4, 10.9, -34.6], l: [-64.3, 14.0, -35.3], f: 58 }, { p: [-64.2, 11.6, -35.1], l: [-63.8, 15.5, -35.1], f: 64 }];
  const KV = KS.map(o => [...o.p, ...o.l, o.f]);
  function spl(s) { const n = KV.length, i = Math.min(n - 2, Math.floor(s)), q = s - i, P = j => KV[Math.max(0, Math.min(n - 1, j))];
    const a = P(i - 1), b = P(i), c = P(i + 1), d = P(i + 2);
    return b.map((_, j) => .5 * (2 * b[j] + (-a[j] + c[j]) * q + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * q * q + (-a[j] + 3 * b[j] - 3 * c[j] + d[j]) * q * q * q)); }
  const NS = 2000, SS = [0], ARC = [0]; { let prev = spl(0); for (let k = 1; k <= NS; k++) { const s = k / NS * (KV.length - 1), v = spl(s);
      const dp = Math.hypot(v[0] - prev[0], v[1] - prev[1], v[2] - prev[2]), dl = Math.hypot(v[3] - prev[3], v[4] - prev[4], v[5] - prev[5]);
      SS.push(s); ARC.push(ARC[k - 1] + dp + .35 * dl); prev = v; } }
  const T0 = 1.45, vel = t => (.18 + .82 * sm((t - T0) / .8)) * (1 + .5 * Math.exp(-Math.pow((t - 3.2) / .9, 2))) * (1 - .5 * sm((t - 4.2) / .9) + .9 * sm((t - 6.1) / .6)) + .0001;
  const DT = [0]; for (let k = 1; k <= 1000; k++) { const t = T0 + (T - T0) * k / 1000; DT.push(DT[k - 1] + vel(t)); }
  function sAt(t) { const k = (t - T0) / (T - T0) * 1000, i = Math.min(999, Math.floor(k)), d = (DT[i] + (DT[i + 1] - DT[i]) * (k - i)) / DT[1000] * ARC[NS];
    let lo = 0, hi = NS; while (hi - lo > 1) { const m = (lo + hi) >> 1; if (ARC[m] < d) lo = m; else hi = m; }
    const r = (d - ARC[lo]) / Math.max(1e-9, ARC[hi] - ARC[lo]); return SS[lo] + (SS[hi] - SS[lo]) * r; }
  function cam(t) { let p, l, fov;
    if (t <= T0) { const x = t / T0, k = .5 * x + .5 * x * x, A = PRE[0][1], B = PRE[1][1]; p = A.p.map((v, i) => v + (B.p[i] - v) * k); l = A.l.map((v, i) => v + (B.l[i] - v) * k); fov = A.f + (B.f - A.f) * k; }
    else { const v = spl(sAt(Math.min(t, T))); p = v.slice(0, 3); l = v.slice(3, 6); fov = v[6]; }
    const sh = .025 + .02 * u(t, 2.2, 2.8) * (1 - u(t, 4.4, 5.0));          // temblor suave de cámara al hombro (lento, sin tirones)
    const j = [N(t * 1.3, 1) * sh, N(t * 1.1, 4) * sh * .8, N(t * 1.2, 7) * sh];
    return { p: p.map((v, i) => v + j[i]), l: l.map((v, i) => v + j[i] * 1.4), fov, noFire: true }; }
  const WORDS = [[0, 'Y DESDE'], [.4, 'LEJOS'], [.9, 'IGUAL QUE'], [1.4, 'SABES'], [1.8, 'QUÉ CASA'], [2.3, 'TIENE GENTE'], [2.9, 'POR EL HUMO'], [3.5, 'DEL TEJADO'], [4.6, 'SE SABE'], [5.1, 'DÓNDE HAY'], [5.6, 'ALGUIEN'], [6.0, 'RESPIRANDO']];
  const word = t => { let w = ''; for (const [a, s] of WORDS) if (t >= a) w = s; return w; };
  const CROUCH = { hip: [0, 170], L: [-70, 0], R: [70, 0], kneeOut: .55, rotL: -10, rotR: 10 };
  function scene(t) {
    const sniff = t < .55 ? Math.max(0, Math.sin(t * 22)) * (1 - u(t, .4, .55)) : 0;     // olfatea (dos tirones de cabeza hacia arriba)
    const snap = u(t, .55, .68), aim = u(t, .95, 1.35), crouch = K(t, [[0, 150], [.55, 150], [.7, 110], [1.0, 175], [1.3, 200]]);
    const face = t < .55 ? 'k_chulo' : t < .92 ? 'k_sorpresa' : 'k_chulo';
    const caz = { who: 'ene', id: 'z', foot: [-59.5, 2.162, -18.2], flip: true, face,
      look: [K(t, [[0, 6], [.55, 6], [.68, -18]]), K(t, [[0, 4], [.55, 4], [.68, -12], [1.2, -8]])],
      lean: N(t, 2) * 1.5 - 6 * aim + 4 * snap * (1 - aim), legIK: Object.assign({}, CROUCH, { hip: [0, crouch] }),
      head: [N(t, 1) * 1.5 - 8 * snap, -26 * sniff + 6 * u(t, .55, .62) * (1 - u(t, .62, .75)), -5 * snap],
      pose: { L: { d: K(t, [[0, [-60, 250]], [.95, [-60, 250]], [1.35, [-330, -80]]]) }, R: { d: K(t, [[0, [80, 260]], [.95, [80, 260]], [1.35, [-120, -60]]]) } },
      gun: { ang: K(t, [[0, -100], [.95, -100], [1.35, 16]]), ps: 1.25, hand: 'L' } };
    const fx = [{ k: t > .95 ? 'alientoG' : 'aliento', id: 'z', a: 1 }];
    return { chars: () => (t < 2.6 ? [caz] : []).map(c => JSON.parse(JSON.stringify(c))), fx: t < 2.6 ? fx : [], word: word(t), k: (t * .45) % 1 };
  }
  G.CLIP84 = { T, FPS: 30, cam, scene };
})(window);

})(SRC.d = {});
const VOZ = [[0, 0.281, "Este", 0], [0.281, 0.999, "francotirador", 0], [0.999, 1.14, "se", 0], [1.14, 1.426, "llena", 0], [1.426, 1.567, "la", 0], [1.567, 1.848, "boca", 0], [1.848, 1.988, "de", 0], [1.988, 2.275, "nieve", 0], [2.275, 2.556, "cada", 0], [2.556, 2.701, "vez", 0], [2.701, 2.847, "que", 0], [2.847, 2.987, "va", 0], [2.987, 3.123, "a", 0], [3.123, 3.55, "apuntar,", 0], [3.75, 3.915, "a", 0], [3.915, 4.268, "veinte", 0], [4.268, 4.609, "bajo", 0], [4.609, 4.95, "cero.", 0], [5.27, 5.408, "Su", 1], [5.408, 5.964, "compañero", 1], [5.964, 6.102, "le", 1], [6.102, 6.24, "da", 1], [6.24, 6.511, "una", 1], [6.511, 6.93, "colleja:", 1], [7.2, 7.342, "«¿Hay", 1], [7.342, 7.48, "un", 1], [7.48, 8.181, "francotirador", 1], [8.181, 8.451, "ahí", 1], [8.451, 8.731, "fuera", 1], [8.731, 9.29, "cazándonos…", 1], [9.52, 9.687, "y", 1], [9.687, 9.861, "tú", 1], [9.861, 10.567, "merendando", 1], [10.567, 10.92, "nieve?»", 1], [11.24, 11.433, "Él", 2], [11.433, 11.627, "ni", 2], [11.627, 12.22, "contesta.", 2], [12.49, 12.92, "Traga,", 2], [13.12, 13.391, "coge", 2], [13.391, 13.663, "otro", 2], [13.663, 14.07, "puñado…", 2], [14.34, 14.467, "y", 2], [14.467, 14.739, "vuelve", 2], [14.739, 14.866, "a", 2], [14.866, 15.134, "mirar", 2], [15.134, 15.265, "la", 2], [15.265, 15.66, "colina.", 2], [15.98, 16.143, "Y", 3], [16.143, 16.311, "se", 3], [16.311, 16.648, "pone", 3], [16.648, 16.823, "más", 3], [16.823, 17.16, "raro.", 3], [17.43, 17.586, "Se", 3], [17.586, 17.898, "pasa", 3], [17.898, 18.215, "horas", 3], [18.215, 18.377, "sin", 3], [18.377, 18.85, "moverse,", 3], [19.05, 19.542, "mirando", 3], [19.542, 19.861, "una", 3], [19.861, 20.186, "sola", 3], [20.186, 20.51, "roca.", 3], [20.83, 21.157, "Desde", 4], [21.157, 21.474, "ese", 4], [21.474, 21.64, "día,", 4], [21.84, 22.163, "todos", 4], [22.163, 22.322, "le", 4], [22.322, 22.65, "llaman", 4], [22.85, 22.992, "«el", 4], [22.992, 23.56, "heladero».", 4], [23.88, 24.193, "«Oye,", 5], [24.193, 24.83, "heladero,", 5], [25.03, 25.188, "¿hoy", 5], [25.188, 25.341, "de", 5], [25.341, 25.499, "qué", 5], [25.499, 25.81, "sabor?»", 5], [26.13, 26.526, "Mientras,", 6], [26.526, 26.71, "al", 6], [26.71, 27.08, "otro", 6], [27.08, 27.45, "lado,", 6], [27.65, 27.776, "el", 6], [27.776, 28.42, "francotirador", 6], [28.42, 28.92, "enemigo", 6], [28.92, 29.172, "está", 6], [29.172, 29.555, "tumbado", 6], [29.555, 29.807, "bajo", 6], [29.807, 29.933, "la", 6], [29.933, 30.19, "nieve,", 6], [30.39, 30.812, "blanco", 6], [30.812, 31.228, "sobre", 6], [31.228, 31.65, "blanco.", 6], [31.92, 32.278, "Nadie", 6], [32.278, 32.454, "le", 6], [32.454, 32.63, "ve.", 6], [32.9, 33.06, "Él", 6], [33.06, 33.22, "lo", 6], [33.38, 33.63, "ve", 6], [33.63, 34.13, "todo.", 6], [34.45, 34.712, "Solo", 7], [34.712, 34.979, "tiene", 7], [34.979, 35.115, "que", 7], [35.115, 35.513, "esperar", 7], [35.513, 35.639, "a", 7], [35.639, 35.775, "que", 7], [35.775, 36.051, "alguien", 7], [36.051, 36.44, "asome…", 7], [36.71, 36.883, "y", 7], [36.883, 37.433, "respirar", 7], [37.433, 37.99, "tranquilo.", 7], [38.31, 38.485, "Y", 8], [38.485, 38.841, "ese", 8], [38.841, 39.022, "es", 8], [39.022, 39.39, "justo", 8], [39.39, 39.571, "su", 8], [39.571, 39.94, "error.", 8], [40.24, 40.68, "Verás:", 9], [40.98, 41.167, "con", 9], [41.167, 41.527, "este", 9], [41.527, 41.72, "frío,", 9], [41.92, 42.193, "cada", 9], [42.193, 42.335, "vez", 9], [42.335, 42.477, "que", 9], [42.477, 42.896, "respiras", 9], [42.896, 43.033, "te", 9], [43.033, 43.307, "sale", 9], [43.307, 43.58, "humo,", 9], [43.78, 44.02, "como", 9], [44.02, 44.136, "a", 9], [44.136, 44.372, "una", 9], [44.372, 44.74, "chimenea.", 9], [45.06, 45.208, "Y", 10], [45.208, 45.519, "desde", 10], [45.519, 45.83, "lejos,", 10], [46.03, 46.309, "igual", 10], [46.309, 46.451, "que", 10], [46.451, 46.73, "sabes", 10], [46.73, 46.872, "qué", 10], [46.872, 47.146, "casa", 10], [47.146, 47.425, "tiene", 10], [47.425, 47.704, "gente", 10], [47.704, 47.846, "por", 10], [47.846, 47.983, "el", 10], [47.983, 48.257, "humo", 10], [48.257, 48.399, "del", 10], [48.399, 48.81, "tejado…", 10], [49.08, 49.249, "se", 10], [49.249, 49.587, "sabe", 10], [49.587, 49.931, "dónde", 10], [49.931, 50.106, "hay", 10], [50.106, 50.462, "alguien", 10], [50.462, 51.15, "respirando.", 10], [51.47, 51.609, "Con", 11], [51.609, 51.743, "la", 11], [51.743, 52.011, "boca", 11], [52.011, 52.283, "llena", 11], [52.283, 52.417, "de", 11], [52.417, 52.69, "nieve,", 11], [52.88, 53.029, "el", 11], [53.029, 53.482, "aliento", 11], [53.482, 53.636, "del", 11], [53.636, 54.232, "heladero", 11], [54.232, 54.53, "sale", 11], [54.53, 54.69, "frío…", 11], [54.96, 55.123, "y", 11], [55.123, 55.293, "no", 11], [55.293, 55.631, "echa", 11], [55.631, 55.97, "humo.", 11], [56.29, 56.562, "Así", 12], [56.562, 56.705, "que", 12], [56.705, 56.843, "el", 12], [56.843, 57.395, "heladero", 12], [57.395, 57.81, "espera…", 12], [58.23, 58.88, "espera…", 12], [59.15, 59.294, "y", 12], [59.294, 59.603, "detrás", 12], [59.603, 59.753, "de", 12], [59.753, 59.902, "la", 12], [59.902, 60.201, "roca", 12], [60.201, 60.5, "sube", 12], [60.5, 60.793, "una", 12], [60.793, 61.391, "nubecita", 12], [61.391, 61.7, "blanca.", 12], [62.02, 62.169, "Su", 13], [62.169, 62.773, "compañero", 13], [62.773, 62.922, "le", 13], [62.922, 63.226, "quita", 13], [63.226, 63.376, "el", 13], [63.376, 63.68, "fusil,", 13], [63.88, 64.018, "se", 13], [64.018, 64.295, "mete", 13], [64.295, 64.433, "un", 13], [64.433, 64.848, "puñado", 13], [64.848, 64.986, "de", 13], [64.986, 65.267, "nieve", 13], [65.267, 65.405, "en", 13], [65.405, 65.544, "la", 13], [65.544, 65.82, "boca…", 13], [66.09, 66.244, "y", 13], [66.244, 66.73, "dispara.", 13]];
// clip84v_main.js — VÍDEO ENTERO del 84 «El heladero» (con la voz del usuario, 11-12). VOZ (palabras con tiempo) la pega montar84.py. Lo monta scripts/montar84.py: delante pega los clips ya aprobados
// (gancho clip84c, comer nieve clip84b, cazador clip84d) envueltos en SRC.c / SRC.b / SRC.d, y detrás este archivo.
// Un solo corte (CORTE 1: de la granja al enemigo) y una transición por el humo negro (cazador → granja). El resto, la cámara viaja.
// Cada tramo nuevo usa path(): curva Catmull-Rom recorrida por longitud de arco (sin parones) con un perfil de velocidad propio.
(function (G) {
  const GY = 2.135, KN = GY - .02, WT = GY + 1.05, MOUTH_R = [-290, -330];
  const AZUL = ['#d6ecff', '#b8dcfa', '#9cc8f0', '#6c9cc8'], PIEL = ['#fdf4d8', '#f5e4bc', '#ecd0b0', '#d8b49c'], ROJA = ['#ff9a88', '#f47664', '#e05a48', '#b83c30'];
  const cl = x => Math.max(0, Math.min(1, x)), sm = x => { x = cl(x); return x * x * (3 - 2 * x); }, u = (t, a, b) => sm((t - a) / (b - a));
  function K(t, keys) { if (t <= keys[0][0]) return keys[0][1]; for (let i = 1; i < keys.length; i++) { const [t1, v1] = keys[i], [t0, v0] = keys[i - 1];
      if (t <= t1) { const k = sm((t - t0) / (t1 - t0)); return Array.isArray(v0) ? v0.map((a, j) => a + (v1[j] - a) * k) : v0 + (v1 - v0) * k; } } return keys[keys.length - 1][1]; }
  const hx = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)), toH = c => '#' + c.map(v => Math.round(v).toString(16).padStart(2, '0')).join('');
  const mixC = (A, B, k) => A.map((a, i) => toH(hx(a).map((v, j) => v + (hx(B[i])[j] - v) * k)));
  const N = (t, s) => Math.sin(t * 1.7 + s) * .6 + Math.sin(t * 2.9 + s * 2.1) * .4;
  const CROUCH = { hip: [0, 170], L: [-70, 0], R: [70, 0], kneeOut: .55, rotL: -10, rotR: 10 };
  const W = (list) => { const a = list.map(x => x); return t => { let w = ''; for (const [s, txt] of a) if (t >= s) w = txt; return w; }; };
  const spread = (T0, T1, words) => words.map((w, i) => [T0 + (T1 - T0) * i / words.length, w]);       // palabras repartidas (sin voz aún)
  // ---------- cámara: curva por longitud de arco + perfil de velocidad vel(x), x ∈ [0,1] ----------
  // la cámara mira en DIRECCIÓN (punto a 8 m), no a un punto que se cruza con ella: en los giros grandes se mete un punto intermedio
  // girado por el lado (si no, el punto de mira pasaba por la cámara y la imagen se volvía loca: fotogramas 551, 1767, 1994 de la 1.ª versión con voz)
  function fixLook(keys) { const nz = v => { const d = Math.hypot(...v); return v.map(x => x / d); }, out = [];
    const K2 = keys.map(o => { const d = nz(o.l.map((v, i) => v - o.p[i])); return { p: o.p, d, f: o.f }; });
    K2.forEach((k, i) => { if (i) { const a = K2[i - 1], dot = a.d[0] * k.d[0] + a.d[1] * k.d[1] + a.d[2] * k.d[2];
        if (dot < .2) { const a0 = Math.atan2(a.d[0], a.d[2]); let da = Math.atan2(k.d[0], k.d[2]) - a0; while (da > Math.PI) da -= 2 * Math.PI; while (da < -Math.PI) da += 2 * Math.PI;
          if (Math.abs(Math.abs(da) - Math.PI) < .35) da = Math.sign(Math.sin(a0 + da / 2) || 1) * Math.abs(da);
          const am = a0 + da / 2, y = (a.d[1] + k.d[1]) / 2, h = Math.sqrt(Math.max(0, 1 - y * y));
          out.push({ p: a.p.map((v, j) => (v + k.p[j]) / 2), d: [Math.sin(am) * h, y, Math.cos(am) * h], f: (a.f + k.f) / 2 }); } }
      out.push(k); });
    return out.map(k => ({ p: k.p, l: k.p.map((v, j) => v + 8 * k.d[j]), f: k.f })); }
  function path(keys, T, vel = x => 1) {
    keys = fixLook(keys);
    const KV = keys.map(o => [...o.p, ...o.l, o.f]), n = KV.length;
    const spl = s => { const i = Math.min(n - 2, Math.floor(s)), q = s - i, P = j => KV[Math.max(0, Math.min(n - 1, j))], a = P(i - 1), b = P(i), c = P(i + 1), d = P(i + 2);
      return b.map((_, j) => .5 * (2 * b[j] + (-a[j] + c[j]) * q + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * q * q + (-a[j] + 3 * b[j] - 3 * c[j] + d[j]) * q * q * q)); };
    const NS = 1500, SS = [0], ARC = [0]; let prev = spl(0);
    for (let k = 1; k <= NS; k++) { const s = k / NS * (n - 1), v = spl(s); ARC.push(ARC[k - 1] + Math.hypot(v[0] - prev[0], v[1] - prev[1], v[2] - prev[2]) + .35 * Math.hypot(v[3] - prev[3], v[4] - prev[4], v[5] - prev[5]) + .02 * Math.abs(v[6] - prev[6])); SS.push(s); prev = v; }
    const DT = [0]; for (let k = 1; k <= 600; k++) DT.push(DT[k - 1] + Math.max(1e-4, vel((k - .5) / 600)));
    return t => { const x = cl(t / T) * 600, i = Math.min(599, Math.floor(x)), d = (DT[i] + (DT[i + 1] - DT[i]) * (x - i)) / DT[600] * ARC[NS];
      let lo = 0, hi = NS; while (hi - lo > 1) { const m = (lo + hi) >> 1; if (ARC[m] < d) lo = m; else hi = m; }
      const s = SS[lo] + (SS[hi] - SS[lo]) * (d - ARC[lo]) / Math.max(1e-9, ARC[hi] - ARC[lo]), v = spl(Math.min(n - 1, s));
      return { p: v.slice(0, 3), l: v.slice(3, 6), fov: v[6] }; }; }
  // (v10) varios tramos de cámara seguidos en el tiempo: [[f, T], ...] (giros RÁPIDOS de 0,3–0,4 s en vez de vuelos lentos por planos vacíos)
  const chain = parts => t => { let o = 0; for (let i = 0; i < parts.length; i++) { const [f, T] = parts[i]; if (t < o + T || i === parts.length - 1) return f(Math.min(T, Math.max(0, t - o))); o += T; } };
  const easeIO = (a = .2, b = .2, m = .25) => x => m + (1 - m) * sm(x / a) * sm((1 - x) / b);       // arranca y frena suave (nunca 0 del todo)
  const hand = (t, s = .02) => [N(t * 1.3, 1) * s, N(t * 1.1, 4) * s * .8, N(t * 1.2, 7) * s];        // cámara al hombro, suave
  const C = o => ({ p: o.p, l: o.l, f: o.fov ?? o.f });
  const TH = { pos: [4.85, GY + 1.85, -17.32], v: -20, frost: 1 };                                    // el termómetro sigue colgado en la granja
  const hel0 = (o = {}) => Object.assign({ who: 'hel', id: 'h', foot: [3.05, KN, -16.75], wall: WT, face: 'k_chulo', look: [0, 4], pose: { L: { d: [-140, 60] }, R: { d: [140, 60] } } }, o);
  const com0 = (o = {}) => Object.assign({ breathDir: -1, who: 'com', id: 'c', foot: [4.05, KN, -16.7], wall: WT, face: 'k_chulo', look: [-12, 0], pose: { L: { d: [-120, 120] }, R: { d: [120, 150] } } }, o);
  // enemigo TUMBADO con cuerpo (PRONE en chars84.js; el usuario: «parece que solo tiene cabeza»). Boca del dibujo en y 1850.
  // (11-12 v7) tumbado DENTRO de un nido de sacos nevados 3D (Blender 'nido_*'): lo que está delante de él se pinta encima (capa delantera de scene84)
  const ENE = (o = {}) => { const c = Object.assign({ who: 'ene', id: 'e', foot: [6.6, YS - .05, -73.6], face: 'k_picaro', look: [-18, 4], mouthY: 1850, breathDir: -1 }, o); delete c.gun; delete c.legIK; delete c.pose; c._lazy = 1; return c; };   // (v13) el dibujo se hace en scene(t), sabiendo la cara de antes (transición)
  // (11-12 v3) el usuario: «el francotirador enemigo está muy cerca» → roca y tirador 28 m más atrás (z −74; muro de la granja en −16,7)
  const EZ = -73.6, YS = 2.052;
  // ---------- VOZ: cada tramo dura lo que su frase (cortes en mitad de la pausa); acciones en su palabra ----------
  const GRP = { A: [0], B: [1], C: [2], D: [3], E: [4, 5], F: [6], G: [7, 8], H: [9], I: [10], J: [11], K: [12], L: [13] }, ORD = Object.keys(GRP);
  const LN = {}; VOZ.forEach(w => (LN[w[3]] = LN[w[3]] || []).push(w));
  const first = n => LN[GRP[n][0]][0][0], last = n => { const l = LN[GRP[n][GRP[n].length - 1]]; return l[l.length - 1][1]; };
  const B0 = {}; ORD.forEach((n, i) => B0[n] = i ? (last(ORD[i - 1]) + first(n)) / 2 : 0);
  const TT = n => B0[ORD[ORD.indexOf(n) + 1]] - B0[n];
  const nrm = x => x.toLowerCase().normalize('NFD').replace(/[^a-zñ]/g, '');
  const wl = (n, txt, k = 0) => { const ws = GRP[n].flatMap(l => LN[l]).filter(w => nrm(w[2]) === nrm(txt)); return ws[k][0] - B0[n]; };   // segundo local de la palabra
  const lin = (src, Tn) => t => src(t * src.T0 / Tn);                                                      // clip aprobado estirado/encogido a la frase
  const SEG = [];
  const add = (name, T, cam, scene, extra = {}) => SEG.push(Object.assign({ name, T, cam, scene }, extra));

  // ===== A · GANCHO (aprobado, clip84c) — «Este francotirador se llena la boca de nieve cada vez que va a apuntar, a veinte bajo cero.»
  { const Tn = TT('A'), k = SRC.c.CLIP84.T / Tn; add('A_gancho', Tn, t => SRC.c.CLIP84.cam(t * k), t => SRC.c.CLIP84.scene(t * k)); }
  const Aend = SRC.c.CLIP84.cam(SRC.c.CLIP84.T);

  const Cend = SRC.b.CLIP84.cam(SRC.b.CLIP84.T), BEND = { p: [3.3, GY + 1.69, -20.95], l: [3.22, GY + 1.59, -16.7], f: 31 };
  // ===== B · LA COLLEJA — «Su compañero le da una colleja: ¿Hay un francotirador ahí fuera cazándonos… y tú merendando nieve?»
  // (v11) el usuario: «del 8 al 16 es muy parado». Ahora pasa algo en cada frase y la cámara se mueve con la voz:
  //  «francotirador ahí fuera»: el compañero, rojo, señala la colina (cámara se le acerca) · él, feliz, coge un puñado de nieve
  //  «cazándonos»: le agarra del cuello y lo zarandea (golpe de cámara) · él sigue con su bola, encantado
  //  «merendando»: el compañero señala la bola · «nieve?»: ¡ÑAM!, se la mete entera delante de él (zoom rápido a su cara)
  { const T = TT('B'), DOS = { p: [3.55, GY + 1.72, -21.0], l: [3.55, GY + 1.55, -16.7], f: 42 }, HIT0 = wl('B', 'colleja');
    const FR = wl('B', 'francotirador'), FU = wl('B', 'fuera'), CAZ = wl('B', 'cazándonos'), MER = wl('B', 'merendando'), NIE = wl('B', 'nieve');
    const DOS2 = { p: [3.5, GY + 1.72, -20.8], l: [3.5, GY + 1.58, -16.7], f: 38 }, GRI = { p: [3.7, GY + 1.76, -21.3], l: [3.65, GY + 1.66, -16.7], f: 42 };
    const ANCHO = { p: [3.55, GY + 1.76, -21.2], l: [3.55, GY + 1.58, -16.7], f: 40 }, ANCHO2 = { p: [3.5, GY + 1.74, -21.05], l: [3.5, GY + 1.58, -16.7], f: 38 };
    const HELB = { p: [3.35, GY + 1.7, -20.95], l: [3.3, GY + 1.6, -16.7], f: 34 };
    const t1 = HIT0 - .45, t2 = FR - .1, t3 = CAZ - .05, t4 = CAZ + .22, t5 = MER - .05, t6 = NIE - .05;
    const pc = chain([[path([C(Aend), DOS], t1, easeIO(.3, .4, .1)), t1], [path([DOS, DOS2], t2 - t1, easeIO(.2, .3, .3)), t2 - t1],
      [path([DOS2, GRI], t3 - t2, easeIO(.15, .3, .3)), t3 - t2], [path([GRI, ANCHO], t4 - t3, easeIO(.2, .3, .3)), t4 - t3],
      [path([ANCHO, ANCHO2], t5 - t4, easeIO(.2, .3, .3)), t5 - t4], [path([ANCHO2, HELB], t6 - t5, easeIO(.2, .3, .3)), t6 - t5],
      [path([HELB, BEND], T - t6, easeIO(.12, .4, .2)), T - t6]]);
    const HIT = HIT0 + .05, word = () => '';
    add('B_colleja', T, t => { const c = pc(t), j = hand(t); const sh = t > HIT && t < HIT + .3 ? .03 * Math.exp(-(t - HIT) * 10) * Math.sin(t * 90) : 0;
      const zar = t > CAZ && t < CAZ + .6 ? .012 * Math.sin(t * 60) * (1 - (t - CAZ) / .6) : 0, nam = t > NIE && t < NIE + .2 ? .006 * Math.sin(t * 80) : 0;
      return { p: c.p.map((v, i) => v + j[i] + (i === 0 ? sh + zar + nam : 0)), l: c.l, fov: c.fov, thermo: TH }; },
      t => { const golpe = t > HIT && t < HIT + .45, grita = u(t, 1.9, 2.1) * (1 - u(t, 5.5, 5.9)), rojo = u(t, 2.0, 3.0);
        const zarandea = t > CAZ && t < CAZ + .6, zz = zarandea ? Math.sin((t - CAZ) * 32) * (1 - (t - CAZ) / .6) : 0;
        const comR = t < .55 ? { d: [120, 150] } : t < HIT - .12 ? { d: K(t, [[.55, [120, 150]], [HIT - .12, [160, -330]]]) } : t < HIT + .3 ? { to: ['h', 330, 560], front: 1 }
          : zarandea ? { to: ['h', 360 + 40 * zz, 960], front: 1 }
          : t < CAZ ? { d: K(t, [[HIT + .3, [160, -200]], [FR - .25, [120, 150]]]) }   // con la izquierda señala la colina
          : t < MER ? { d: K(t, [[CAZ + .6, [200, -500]], [CAZ + .9, [260, -420]], [MER - .1, [200, -500]]]) }                                 // brazos al cielo
          : { d: K(t, [[MER, [200, -500]], [MER + .25, [-420, -200]], [NIE + .2, [-420, -200]], [NIE + .5, [160, -300]]]) };                     // señala la bola
        const comL = zarandea ? { d: [-200, -500] } : t > CAZ + .6 && t < MER ? { d: K(t, [[CAZ + .6, [-200, -500]], [CAZ + .9, [-260, -420]], [MER - .1, [-200, -500]]]) } : { d: [-120, 120] };
        const handR = K(t, [[0, [120, -180]], [HIT, [120, -180]], [HIT + .3, [140, 60]], [FR - .1, [140, 60]], [FR + .2, [40, 230]], [FR + .27, [40, 230]], [FR + .45, [-120, -90]], [FR + .65, [-200, -170]],
          [NIE - .25, [-210, -190]], [NIE - .1, [-250, -270]], [NIE + .02, MOUTH_R], [NIE + .3, MOUTH_R], [T, [140, 60]]]);
        const conNieve = t > FR + .25 && t < NIE + .02, abre = t > NIE - .28 && t < NIE + .02, chew = t > NIE + .1 ? Math.abs(Math.sin((t - NIE) * 11)) : 0;
        const hface = golpe ? 'k_sorpresa' : t < HIT ? 'k_chulo' : abre ? 'k_sorpresa' : 'k_contento';
        const hel = hel0({ face: hface, look: t < HIT ? [0, 4] : conNieve && !abre ? [4, 9] : [K(t, [[HIT, 0], [HIT + .5, 10], [3, 0]]), 2],
          foot: [3.05 + .02 * zz, KN, -16.75],
          head: golpe ? [10, -6, 12] : [N(t, 1) * 2 + 16 * zz + 4 * chew, abre ? -10 : -5 * chew, abre ? -8 : 0], lean: golpe ? 8 : t > NIE - .05 && t < NIE + .15 ? 6 : 0,
          talk: abre ? .95 : chew * .25, squash: t > NIE && t < NIE + .15 ? .06 : 0,
          pose: { L: { d: [-140, 60] }, R: { d: handR, front: t < NIE - .15 || t > NIE + .45 ? 1 : 0 } }, gun: t < HIT + .15 ? { ang: -6, ps: 1.2, hand: 'R' } : undefined });
        const bota = t > FR && t < CAZ - .05 ? Math.abs(Math.sin((t - FR) * 11)) : 0;   // bota de rabia mientras grita
        const com = com0({ foot: [4.05, KN + .07 * bota, -16.7], face: t < HIT + .4 ? 'k_rabia' : t > NIE + .05 ? 'k_sorpresa' : grita > .3 ? 'k_rabia' : 'k_chulo', talk: grita > .3 && !(t > NIE + .05) ? .8 + .2 * Math.sin(t * 14) : 0,
          lean: -6 * grita + (t > .55 && t < HIT + .3 ? -10 : 0) + (zarandea ? -10 : 0) + (t > NIE + .05 ? 6 : 0),
          look: [-16, 0], skin: mixC(PIEL, ROJA, rojo * .8), head: [N(t, 3) * 2 + grita * 4 * Math.sin(t * 13), 0, -6 * grita], pose: { L: comL, R: comR } });
        const fx = [{ k: 'colleja', id: 'h', a: golpe ? (t - HIT) / .45 : 0 }, { k: 'puff', id: 'h', a: t > FR + .2 && t < FR + .8 ? (t - FR - .2) / .6 : 0 }, { k: 'manoNieve', id: 'h', a: conNieve ? 1 : 0, s: 1.8 },
          { k: 'bocaNieve', id: 'h', a: t < FR ? .35 : t > NIE && t < NIE + .14 ? 1 - (t - NIE) / .2 : t > NIE ? .35 + .1 * chew : 0, s: 1.6 },
          { k: 'migas', id: 'h', a: t > NIE && t < NIE + .8 ? (t - NIE) / .8 : 0 }, { k: grita > .3 ? 'alientoG' : 'aliento', id: 'c', a: 1 }];
        return { chars: () => [hel, com].map(c => JSON.parse(JSON.stringify(c))), fx, word: word(t) }; }); }

  // ===== C · NI CONTESTA — «Él ni contesta. Traga, coge otro puñado… y vuelve a mirar la colina.»
  // (v11) antes era el clip84b casi quieto. Ahora: «ni contesta» el compañero le grita a la oreja y él mastica girando la cara ·
  //  «traga»: tragón enorme, se pone azul y tiembla (golpe de zoom) · «otro puñado»: puñado GIGANTE, ¡ÑAM!, el compañero levanta los brazos ·
  //  «vuelve a mirar la colina»: mira al frente, tan tranquilo; el compañero se tapa la cara con la mano. La cámara acaba donde arranca D.
  { const T = TT('C'), CON = wl('C', 'contesta'), TRG = wl('C', 'traga'), COG = wl('C', 'coge'), PUN = wl('C', 'puñado'), VUE = wl('C', 'vuelve'), BITE = PUN + .35;
    const OREJA = { p: [3.5, GY + 1.74, -20.9], l: [3.45, GY + 1.58, -16.7], f: 36 }, TRAGA = { p: [3.25, GY + 1.68, -20.95], l: [3.15, GY + 1.6, -16.7], f: 30 };
    const PUNA = { p: [3.6, GY + 1.78, -21.4], l: [3.55, GY + 1.56, -16.7], f: 40 }, PUNA2 = { p: [3.5, GY + 1.75, -21.25], l: [3.45, GY + 1.57, -16.7], f: 38 };
    const s1 = TRG - .1, s2 = TRG + .15, s3 = COG - .05, s4 = COG + .3, s5 = VUE;
    const pc = chain([[path([BEND, OREJA], s1, easeIO(.2, .3, .3)), s1], [path([OREJA, TRAGA], s2 - s1, easeIO(.2, .3, .3)), s2 - s1], [path([TRAGA, Object.assign({}, TRAGA, { f: 29 })], s3 - s2), s3 - s2],
      [path([TRAGA, PUNA], s4 - s3, easeIO(.2, .3, .3)), s4 - s3], [path([PUNA, PUNA2], s5 - s4, easeIO(.2, .3, .3)), s5 - s4], [path([PUNA2, C(Cend)], T - s5, easeIO(.2, .35, .2)), T - s5]]);
    add('C_comer', T, t => { const c = pc(t), j = hand(t); const sh = (t > TRG + .1 && t < TRG + .3) || (t > BITE && t < BITE + .2) ? .006 * Math.sin(t * 80) : 0;
      return { p: c.p.map((v, i) => v + j[i] + (i === 0 ? sh : 0)), l: c.l, fov: c.fov, thermo: TH }; },
      t => { const chewA = t < TRG ? 1 : t > BITE + .1 && t < VUE + .6 ? 1 : 0, chew = chewA * Math.abs(Math.sin(t * 11));
        const traga = u(t, TRG, TRG + .15) * (1 - u(t, TRG + .3, TRG + .5)), frio = u(t, TRG + .3, TRG + .45) * (1 - u(t, COG - .1, COG + .1));
        const handR = K(t, [[0, [140, 60]], [COG, [140, 60]], [COG + .25, [40, 230]], [COG + .32, [40, 230]], [COG + .5, [-120, -90]], [PUN, [-240, -260]], [BITE - .05, [-250, -270]], [BITE + .05, MOUTH_R], [BITE + .3, MOUTH_R], [BITE + .65, [140, 60]]]);
        const conNieve = t > COG + .3 && t < BITE + .05, abre = t > BITE - .25 && t < BITE + .02;
        const hface = abre ? 'k_sorpresa' : frio > .3 ? 'k_ahogo' : t > VUE ? 'k_chulo' : t > COG && t < BITE ? 'k_chulo' : 'k_contento';
        const look = K(t, [[0, [0, 2]], [CON - .1, [0, 2]], [CON + .1, [-16, -4]], [TRG, [-16, -4]], [TRG + .2, [0, -6]], [COG + .3, [4, 9]], [BITE, [2, 4]], [VUE, [2, 4]], [VUE + .25, [0, 6]]]);
        const hel = hel0({ face: hface, look, foot: [3.05 + frio * .012 * Math.sin(t * 70), KN, -16.75], skin: mixC(PIEL, AZUL, frio * .85),
          head: [N(t, 1) * 2 + 4 * chew + (t > CON && t < TRG ? -8 : 0), -6 * chew - 14 * traga + (abre ? -10 : 0) + (t > CON && t < TRG ? -6 : 0), -6 * traga + (abre ? -8 : 0)],
          lean: K(t, [[COG, 0], [COG + .25, 10], [COG + .4, 4], [BITE - .1, -7], [BITE + .05, 5], [BITE + .3, 0]]), talk: abre ? .95 : chew * .25,
          squash: (t > BITE && t < BITE + .15) || traga > .5 ? .06 : 0, blink: t > VUE + .6 && (t % 2.6) < .1 ? 1 : 0,
          pose: { L: { d: [-140, 60] }, R: { d: handR, front: t < BITE - .13 || t > BITE + .4 ? 1 : 0 } } });
        const grita = 1 - u(t, CON + .4, CON + .7), brazos = u(t, COG + .1, COG + .3) * (1 - u(t, VUE - .1, VUE + .1)), tapa = t > VUE + .1 && t < T - .35;
        const com = com0({ face: tapa ? 'k_ahogo' : brazos > .5 ? 'k_rabia' : grita > .3 ? 'k_rabia' : 'k_sorpresa', talk: grita > .3 ? .85 + .15 * Math.sin(t * 14) : brazos > .5 ? .6 * Math.abs(Math.sin(t * 8)) : 0,
          look: [-16, 0], skin: mixC(PIEL, ROJA, .8 * (1 - u(t, VUE, VUE + .8))), lean: -12 * grita + 4 * (1 - grita) * (1 - brazos) + (tapa ? 4 : 0),
          head: [N(t, 3) * 2 + grita * 4 * Math.sin(t * 13) + (tapa ? 9 * Math.sin(t * 9) : 0), tapa ? 8 : 0, -6 * grita],
          pose: brazos > .02 ? { L: { d: K(t, [[COG + .1, [-120, 120]], [COG + .3, [-200, -500]], [VUE - .3, [-260, -440]]]) }, R: { d: K(t, [[COG + .1, [120, 150]], [COG + .3, [200, -500]], [VUE - .3, [260, -440]]]) } }
            : { L: { d: [-120, 120] }, R: { d: [120, 150] } } });
        const fx = [{ k: 'bocaNieve', id: 'h', a: t < TRG + .1 ? .35 + .1 * chew : t > BITE && t < BITE + .14 ? 1 - (t - BITE) / .2 : t > BITE ? .35 + .1 * chew : 0, s: 1.6 },
          { k: 'puff', id: 'h', a: t > COG + .25 && t < COG + .85 ? (t - COG - .25) / .6 : 0 }, { k: 'manoNieve', id: 'h', a: conNieve ? 1 : 0, s: 2.6 },
          { k: 'migas', id: 'h', a: t > BITE && t < BITE + .8 ? (t - BITE) / .8 : 0 }, { k: 'escalofrio', id: 'h', a: frio }, { k: grita > .3 ? 'alientoG' : 'aliento', id: 'c', a: 1 }];
        return { chars: () => [hel, com].map(c => JSON.parse(JSON.stringify(c))), fx, word: '' }; }); }

  // ===== D · MIRANDO UNA SOLA ROCA — «Y se pone más raro. Se pasa horas sin moverse, mirando una sola roca.»
  // v2 (acción constante): el compañero le pasa la mano por delante de los ojos (ni parpadea) → reloj a toda velocidad, la nieve le cubre el casco,
  // un petirrojo se le posa encima y picotea, le crece un carámbano en la nariz, el compañero bosteza y se duerme → latigazo a la roca.
  const ROCA = { p: [4.6, GY + 1.9, -20.2], l: [6.0, 2.5, -74.0], f: 4.2 };
  { const T = TT('D'), HOR = wl('D', 'horas'), MIR = wl('D', 'mirando'), word = () => '';
    const D1 = { p: [3.35, GY + 1.75, -20.8], l: [3.3, GY + 1.75, -16.7], f: 33 }, WD = MIR - .05;   // (v10) giro RÁPIDO (0,35 s) a la roca: antes era un vuelo lento por nieve vacía
    const pc = chain([[path([C(Cend), { p: [3.3, GY + 1.66, -20.4], l: [3.15, GY + 1.6, -16.7], f: 30 }, D1], WD, easeIO(.2, .3, .2)), WD],
      [path([D1, { p: [3.9, GY + 1.85, -20.6], l: [12, GY + 2.6, -40], f: 30 }, Object.assign({}, ROCA, { f: 5 })], .25, easeIO(.15, .5, .3)), .25], [path([Object.assign({}, ROCA, { f: 5 }), ROCA], T - WD - .25), T - WD - .25]]);
    const TL0 = HOR - .45, TL1 = MIR - .12, tl = t => cl((t - TL0) / (TL1 - TL0));
    const moodD = q => q <= 0 || q >= 1 ? 'invierno' : q < .3 ? ['invierno', 'tarde', q / .3] : q < .55 ? ['tarde', 'noche', (q - .3) / .25] : q < .78 ? 'noche' : ['noche', 'invierno', (q - .78) / .22];
    add('D_roca', T, t => { const c = pc(t), j = hand(t, .012), q = tl(t), noche = q < .3 ? 0 : q < .55 ? (q - .3) / .25 : q < .78 ? 1 : 1 - (q - .78) / .22;
      return { p: c.p.map((v, i) => v + j[i]), l: c.l, fov: c.fov, thermo: Object.assign({}, TH, { v: -20 - 12 * noche }), mood: moodD(q), t: t + 60 * q }; },
      t => { const wave = t < 1.5, duerme = 0, TH0 = .55, HIT = 1.0, q = tl(t), ff = q > 0 && q < 1, fi = Math.floor(t * 9);   // «más raro»: le tira una bola de nieve al casco y ni se inmuta
        // (v13c, el usuario: «del 15 al 19 no cambia de cara») reacciona: aprieta los ojos con la bola, aguanta serio, se aburre, de noche se le cierran
        // los ojos y al amanecer vuelve a su cara de chulo; cada cambio con parpadeo y una inclinación pequeña de cabeza
        const HF = [[0, 'k_chulo'], [HIT, 'k_esfuerzo'], [HIT + .4, 'k_deadpan'], [TL0 + .3 * (TL1 - TL0), 'k_dudoso'], [TL0 + .55 * (TL1 - TL0), 'k_paz'], [TL0 + .8 * (TL1 - TL0), 'k_chulo']];
        let hk = 0; HF.forEach((h, i) => { if (t >= h[0]) hk = i; }); const hs = t - HF[hk][0], hcam = hk > 0 && hs < .4;
        const hel = hel0({ face: HF[hk][1], look: [0, 6], blink: hk > 0 && hs < .16 ? 1 : 0, head: [hcam ? 4 * Math.sin(Math.PI * hs / .4) * (hk % 2 ? 1 : -1) : 0, 0, 0] });
        // (v3) «horas sin moverse» = CÁMARA RÁPIDA: el cielo pasa de día a noche y amanece, las nubes vuelan, el compañero hace mil cosas a toda velocidad
        // (come, habla, se estira, duerme…) y él NI SE MUEVE mientras la nieve le cubre el casco y le crece el carámbano
        const FF = [['k_contento', [-16, 0], [[-120, 120], [-300, -420]]], ['k_risa', [-8, -6], [[-380, -260], [300, -300]]], ['k_ahogo', [-10, 6], [[-120, 120], [120, 150]]], ['k_sorpresa', [-18, 2], [[-200, -500], [200, -500]]], ['k_chulo', [-14, 4], [[-120, 120], [-260, -300]]], ['k_satisfecho', [-12, -4], [[-420, 60], [120, 150]]]];
        const ffP = FF[fi % FF.length];
        const com = ff ? com0({ face: ffP[0], look: ffP[1], talk: fi % 2 ? .8 : 0, head: [((fi * 37) % 11 - 5) * 2, 0, ((fi * 53) % 9 - 4) * 2], lean: ((fi * 29) % 7 - 3) * 2, pose: { L: { d: ffP[2][0] }, R: { d: ffP[2][1], front: 1 } } }) : com0({ face: wave ? 'k_sorpresa' : 'k_ahogo', look: wave ? [-16, 2] : [-10, 6], talk: t > 1.2 && t < HOR + .3 ? .9 * Math.sin((t - 1.2) * 5) ** 2 : 0,
          head: [N(t, 3) * 2 + duerme * 10 * Math.sin(t * 2.2), duerme * 6, -8 * duerme], lean: -4 * duerme,
          pose: { L: { d: [-120, 120] }, R: { d: K(t, [[0, [120, 150]], [.25, [160, -120]], [TH0 - .05, [40, -520]], [TH0 + .12, [420, -380]], [.9, [300, -100]], [1.3, [120, 150]]]), front: 1 } } });
        const fx = [{ k: 'aliento', id: 'c', a: 1 }, { k: 'manoNieve', id: 'c', a: t > .2 && t < TH0 + .05 ? 1 : 0, s: .8 }, { k: 'nieveCabeza', id: 'h', a: cl(q * 1.15) },
          { k: 'carambano', id: 'h', a: .8 * cl(q * 1.2) }];
        if (ff && fi % 6 === 1) fx.push({ k: 'migas', id: 'c', a: .5 });
        const rel = u(t, TL0 - .1, TL0 + .1) * (1 - u(t, TL1, TL1 + .15));
        const over = [{ k: 'bola', onId: 'h', fromId: 'c', fx: 1300, fy: 760, a: cl((t - TH0) / (HIT - TH0)), hit: cl((t - HIT) / .5) }];
        const eD = ENE({ front: true, haze: .35, look: [0, 4], face: 'k_picaro', breath: .5 + .5 * Math.sin(t * 2) });
        return { chars: () => [hel, com, ...(t > MIR - .4 ? [eD] : [])].map(c => JSON.parse(JSON.stringify(c))), fx: t > MIR - .4 ? [...fx, { k: 'aliento', id: 'e', a: .5 }] : fx, over, word: word(t), snow: 1 + 2.5 * (q > 0 && q < 1 ? 1 : 0) }; }); }

  // ===== E · EL APODO — «Desde ese día, todos le llaman el heladero. —Oye, heladero, ¿hoy de qué sabor?»
  // v2: sigue con la nieve, el pájaro y el carámbano; los compañeros asoman riéndose, «HELADERÍA» se pinta sola en el muro letra a letra,
  // el gordo le ofrece un cucurucho vacío («¿de qué sabor?»), él pone los ojos en blanco y el pájaro sale volando con las risas.
  { const T = TT('E'), OYE = wl('E', 'oye'), HEL = wl('E', 'heladero'), SAB = wl('E', 'sabor'), word = () => '';
    const WIDE = { p: [4.1, GY + 2.0, -23.4], l: [4.1, GY + 1.85, -16.7], f: 46 }, E1 = { p: [3.6, GY + 1.95, -22.3], l: [3.6, GY + 1.85, -16.7], f: 38 };   // (v12) más cerca: se veían diminutos
    const pc = chain([[path([ROCA, { p: [4.4, GY + 2.2, -21.6], l: [12.0, GY + 2.2, -20.0], f: 30 }, E1], .4, easeIO(.3, .5, .3)), .4], [path([E1, Object.assign({}, E1, { f: 36 })], wl('E', 'todos') - .5), wl('E', 'todos') - .5], [path([Object.assign({}, E1, { f: 36 }), WIDE], .35, easeIO(.2, .3, .3)), .35],   // (v10) giro rápido, sin pasar por planos vacíos
      [path([WIDE, { p: [3.75, GY + 1.95, -22.3], l: [3.7, GY + 1.82, -16.7], f: 36 }], T - .75 - (wl('E', 'todos') - .5), easeIO(.1, .3, .3)), T - .75 - (wl('E', 'todos') - .5)]]);
    const OYE_ = wl('E', 'oye'), SAB_ = wl('E', 'sabor');
    add('E_apodo', T, t => { const c = pc(t), j = hand(t), q = u(t, OYE_ - .1, OYE_ + .25), mo = t > SAB_ + .05, dx = 1.1 * (1 - q) + (mo ? .13 : 0), dy = -.5 * (1 - q);
      return { p: c.p.map((v, i) => v + j[i]), l: c.l, fov: c.fov, thermo: TH }; },   // (v12) el usuario: «deja el helado en 2D» (sin cucurucho 3D)
      t => { const up = k => u(t, .9 + k * .25, 1.3 + k * .25), rie = t > 1.6 ? Math.abs(Math.sin(t * 10)) : 0;
        const otro = (who, id, x, k, face) => ({ who, id, foot: [x, KN - 1.1 * (1 - up(k)), -16.65], wall: WT, face, talk: rie * .6, head: [N(t, k) * 3 + rie * 4, -rie * 6, 0], look: [x < 3.05 ? 14 : -14, 0], pose: { L: { d: [-120, 120] }, R: { d: [120, 150] } } });
        // (v12) el usuario: «el helado sigue mal». Ahora el COMPAÑERO (a su lado) le acerca un cucurucho con una bola de NIEVE a la cara («¿hoy de qué sabor?»)
        // y en «sabor» él le pega un mordisco a la bola (¡ñam!, migas) tan feliz; el compañero se queda con el cucurucho vacío y cara de pasmo.
        const ofrece = u(t, OYE - .15, OYE + .3), lleg = u(t, OYE - .1, OYE + .25), MOR = SAB + .05, mordido = t > MOR, abre = t > MOR - .25 && t < MOR + .02, chew = mordido ? Math.abs(Math.sin((t - MOR) * 11)) : 0;
        const gor = otro('gor4', 'g', 5.25, 0, 'k_contento'); if (t > OYE) { gor.talk = .9 * rie; gor.face = 'k_risa'; }
        const comR = t < OYE - .15 ? { d: [120, 150] } : { to: ['h', 560 - 520 * (1 - lleg) + (mordido ? -60 : 0), 1630 + 250 * (1 - lleg)], front: 1 };   // la mano lleva el cucurucho 3D hasta su boca   // la mano llega a la cara del heladero
        const chars = [hel0({ face: abre ? 'k_sorpresa' : mordido ? 'k_contento' : t > OYE ? 'k_chulo' : 'k_chulo', look: t > OYE && !mordido ? [10, 6] : [0, 6], blink: 0, lean: abre ? 8 : 0,
            head: [N(t, 1) * 2 + 4 * chew, abre ? -8 : -5 * chew, abre ? -6 : 0], talk: abre ? .95 : chew * .25, squash: t > MOR && t < MOR + .15 ? .06 : 0 }),
          com0({ face: mordido ? 'k_sorpresa' : t > OYE ? 'k_chulo' : 'k_contento', talk: t > OYE && t < SAB + .3 && !mordido ? .8 * Math.abs(Math.sin(t * 9)) : t < OYE ? rie * .5 : 0, look: [-16, 0], lean: -6 * ofrece, pose: { L: { d: [-120, 120] }, R: comR } }),
          otro('baj4', 'b', 1.85, 1, 'k_contento'), gor, otro('sar4', 's', 6.4, 2, 'k_contento')];
        const fx = [{ k: 'aliento', id: 'c', a: t > OYE ? 0 : 1 }, { k: 'aliento', id: 'b', a: up(1) }, { k: 'aliento', id: 'g', a: up(0) }, { k: 'aliento', id: 's', a: up(2) },
          { k: 'nieveCabeza', id: 'h', a: 1 }, { k: 'carambano', id: 'h', a: .8 },
          { k: 'bocaNieve', id: 'h', a: t > MOR && t < MOR + .14 ? 1 - (t - MOR) / .2 : mordido ? .35 + .1 * chew : 0, s: 1.6 }, { k: 'migas', id: 'h', a: t > MOR && t < MOR + .8 ? (t - MOR) / .8 : 0 }];
        if (t > OYE - .1) fx.push({ k: 'conoMano', id: 'c', r: 0, s: 1.15, vacio: mordido });   // cucurucho 2D de pie en su mano, bola bajo la boca
        if (t < 1.2) chars.push(ENE({ front: true, haze: .35, look: [0, 4], face: 'k_picaro' }));
        return { chars: () => chars.map(c => JSON.parse(JSON.stringify(c))), fx, over: [{ k: 'cartel', pintada: 1, q: [2.75, GY + .25, 4.65, GY + .62, -17.8], a: u(t, HEL - .25, HEL + .7) }], word: word(t) }; }); }

  // ===== CORTE 1 → F · EL ENEMIGO — «Mientras, al otro lado, el francotirador enemigo está tumbado bajo la nieve, blanco sobre blanco. Nadie le ve. Él lo ve todo.»
  // (v10b, el usuario: «del 28 al 44 está fatal, acciones quietas, no pasa nada, el vaho no se aprecia y sale por el pecho, el guion lo tapa») REHECHO:
  // ojos cerrados (camuflado) → ¡abre los ojos y salta la nieve de la capucha! → mira a todos lados → se sacude la nieve → un COPO le cae en la nariz,
  // casi estornuda y se aguanta → PRISMÁTICOS de un soldado de la granja que pasan por encima de él sin verle → guiño a cámara → a la mira.
  // Siempre DE FRENTE y ARRIBA del encuadre (el subtítulo va por debajo de su cara). Él va 12 cm más alto: la boca se ve por encima de la nieve.
  const POV = x => ({ p: [6.2, 2.62, -73.0], l: [x, GY + 1.25, -17.0], fov: 5 });
  const EB = o => ENE(Object.assign({ foot: [6.6, YS + .07, -73.6] }, o));          // el enemigo de estos tramos (más alto)
  const BOC = (t0, dur, o = {}) => (t => ({ k: 'bocanada', onId: 'e', p: (t - t0) / dur, t, ...o }));
  { const T = TT('F'), FRA = wl('F', 'francotirador'), TUM = wl('F', 'tumbado'), BLA = wl('F', 'blanco'), NAD = wl('F', 'nadie'), EL = wl('F', 'él', 1), word = () => '';
    const POP = FRA, CO0 = BLA - .1, CO1 = CO0 + .7, AT0 = CO1 + .25, AT1 = AT0 + .45, PR0 = NAD - .1, PR1 = EL - .08, M0 = EL + .42, SCOPE_IN = M0 + .4;
    const cA = path([{ p: [5.6, 2.85, -60.5], l: [6.6, 2.36, -73.6], f: 30 }, { p: [6.2, 2.8, -64.3], l: [6.6, 2.38, -73.6], f: 30 }], POP, easeIO(.05, .3, .5));
    const cB = path([{ p: [6.2, 2.8, -64.3], l: [6.6, 2.38, -73.6], f: 30 }, { p: [7.7, 2.85, -66.6], l: [6.6, 2.36, -73.6], f: 30 }, { p: [6.85, 2.78, -68.3], l: [6.6, 2.34, -73.6], f: 28 }], PR0 - POP, easeIO(.1, .2, .4));
    const cP = path([{ p: [6.85, 2.78, -68.3], l: [6.6, 2.34, -73.6], f: 28 }, { p: [6.78, 2.76, -68.5], l: [6.6, 2.34, -73.6], f: 28 }], PR1 - PR0, easeIO(.15, .15, .5));
    const cD = path([{ p: [6.78, 2.76, -68.5], l: [6.6, 2.34, -73.6], f: 28 }, { p: [6.7, 2.72, -69.1], l: [6.6, 2.35, -73.6], f: 27 }], M0 - PR1);
    add('F_enemigo', T, t => {
      if (t > M0) return POV(2.2 + 1.2 * sm((t - SCOPE_IN) / 1.2));
      if (t > PR1) { const c = cD(t - PR1); return { p: c.p, l: c.l, fov: c.fov }; }
      if (t > PR0) { const c = cP(t - PR0), j = hand(t, .006); return { p: c.p.map((v, i) => v + j[i]), l: c.l, fov: c.fov }; }   // (v12) sin prismáticos: sigue con él
      const c = t < POP ? cA(t) : cB(t - POP), j = hand(t, .008), sh = t > POP && t < POP + .4 ? .03 * Math.exp(-(t - POP) * 9) * Math.sin(t * 80) : 0;
      return { p: c.p.map((v, i) => v + j[i] + (i === 1 ? sh : 0)), l: c.l, fov: c.fov }; },
      t => {
        if (t > M0) return { chars: () => [], fx: [], top: [{ k: 'mira', r: 470 }], word: word(t) };   // (v12) la mira entra directa (sin el círculo que se cerraba en negro)
        const pr = t > PR0 && t < PR1, despierto = t > POP, sobresalto = t > POP && t < POP + .5, mira = t > POP + .5 && t < TUM - .1, sacude = t > TUM - .1 && t < CO0;
        const enNariz = t > CO1 && t < AT1 + .1, aguanta = t > AT0 && t < AT1, alivio = t > AT1 && t < PR0, guino = t > EL - .02 && t < EL + .55;
        const face = !despierto ? 'k_chulo' : sobresalto ? 'k_sorpresa' : mira ? 'k_picaro' : sacude ? 'k_contento' : t < CO1 ? 'k_picaro' : t < AT0 ? 'k_sorpresa' : aguanta ? 'k_esfuerzo' : alivio ? 'k_contento' : guino ? 'k_guino' : 'k_picaro';
        const look = mira ? [18 * Math.sin((t - POP - .5) * 8), 3] : enNariz ? [0, 14] : guino || t > PR1 ? [6, 0] : [-8, 3];
        const head = sobresalto ? [0, 0, -40 * Math.exp(-(t - POP) * 7)] : sacude ? [9 * Math.sin((t - TUM) * 26), 0, 0] : aguanta ? [-6 + 3 * Math.sin(t * 40), 0, -14 * u(t, AT0, AT0 + .2)] : [N(t, 2) * 2, 0, 0];
        const cam1 = pr ? u(t, PR0, PR0 + .35) * (1 - u(t, PR1 - .3, PR1)) : 0, oculto = pr && t < PR1 - .15;   // «nadie le ve»: se pone blanco y cierra los ojos
        const e = EB({ front: true, face: oculto ? 'k_chulo' : face, look, head, blink: oculto || !despierto ? 1 : 0, talk: aguanta ? .35 : 0, breath: .5 + .5 * Math.sin(t * 2), skin: mixC(PIEL, ['#ffffff', '#f4f7fb', '#e6ecf3', '#c9d3de'], cam1 * .9) });
        const over = [{ k: 'estallido', onId: 'e', x: 595, y: 1300, s: 1.4, p: (t - POP) / .7 }, { k: 'estallido', onId: 'e', x: 230, y: 1930, s: .8, wide: 2, p: (t - TUM) / .6 }, { k: 'estallido', onId: 'e', x: 960, y: 1930, s: .8, wide: 2, p: (t - TUM - .35) / .6 },
          { k: 'copo', onId: 'e', p: (t - CO0) / (CO1 - CO0), off: t > AT1 || t < CO0 }, { k: 'estallido', onId: 'e', x: 595, y: 1795, s: .45, p: (t - AT1) / .45 }];
        if (pr) {
          over.push({ k: 'estallido', onId: 'e', x: 120, y: 1500, s: 1.1, wide: 1.6, p: (t - PR0 - .05) / .6 }, { k: 'estallido', onId: 'e', x: 595, y: 1450, s: .6, p: (t - PR1 + .12) / .5 });
          return { chars: () => [JSON.parse(JSON.stringify(e))], fx: [], over, word: word(t), snow: 3.5 }; }   // «nadie le ve»: se camufla (blanco, ojos cerrados, ráfaga)
        return { chars: () => [JSON.parse(JSON.stringify(e))], fx: [], over, word: word(t), snow: sacude || t < POP ? 2.5 : 1 }; }, { cut: true }); }

  // ===== G · RESPIRA TRANQUILO — «Solo tiene que esperar a que alguien asome… y respirar tranquilo. Y ese es justo su error.»
  // por la MIRA asoma un casco en un palo (cebo); fuera de la mira: cierra los ojos, coge MUCHO aire y suelta una nube de vaho ENORME (de dibujo, con contorno)
  // que sube por encima de los abetos; la cámara la sigue hacia arriba; en «error» círculo rojo a la nube y sello ¡ERROR!
  { const T = TT('G'), ASO = wl('G', 'asome'), RES = wl('G', 'respirar'), TRA = wl('G', 'tranquilo'), ERR = wl('G', 'error'), SOUT = RES - .25, word = () => '';
    const IN0 = SOUT + .25, EX0 = TRA - .05, B2 = EX0 + .8;
    const pc = path([{ p: [7.1, 2.8, -68.3], l: [6.55, 2.38, -73.6], f: 32 }, { p: [7.1, 2.82, -68.2], l: [6.55, 2.42, -73.6], f: 34 }, { p: [7.2, 2.86, -67.9], l: [6.5, 2.48, -73.6], f: 38 }], T - IN0, easeIO(.2, .3, .3));
    const xs = t => t < ASO - .5 ? 3.4 + 1.0 * Math.sin(t * 1.6) : K(t, [[ASO - .5, 3.4 + Math.sin((ASO - .5) * 1.6)], [ASO - .2, 4.6]]);
    const b1 = BOC(EX0, 1.3, { g: 1.45, dir: [-1, -.3], len: 520, seed: 1 }), b2 = BOC(B2, 1.2, { g: 1.25, dir: [1, -.3], len: 480, seed: 3 });
    add('G_respira', T, t => { if (t < IN0) { const c = POV(xs(t)); c.p = c.p.map((v, i) => v + (i === 1 ? .002 * Math.sin(t * 7) : 0)); return c; } const c = pc(t - IN0), j = hand(t, .006); return { p: c.p.map((v, i) => v + j[i]), l: c.l, fov: c.fov }; },
      t => { if (t < IN0) { const up = u(t, ASO - .65, ASO - .45) * (1 - u(t, ASO + .2, ASO + .4)), r = 470;
          return { chars: () => [], fx: [], over: [{ k: 'cebo', p: [4.6, GY + .98, -17.15], up }], top: [{ k: 'mira', r, sx: 6 * Math.sin(t * 2.1), sy: 4 * Math.sin(t * 2.7) }], word: word(t) }; }
        const inh = t > IN0 + .1 && t < EX0, sopla = t > EX0 && t < EX0 + .9 || t > B2 && t < B2 + .6;
        const e = EB({ front: true, face: inh ? 'k_contento' : sopla ? 'k_esfuerzo' : t > ERR - .2 ? 'k_sonrisa' : 'k_contento', blink: inh ? 1 : 0, look: [-6, -8], talk: sopla ? .9 : 0,
          head: inh ? [0, 0, -22 * u(t, IN0 + .1, EX0)] : sopla ? [2 * Math.sin(t * 30), 0, 10] : [N(t, 3) * 2, 0, 0], breath: inh ? 1 : .2 });
        const over = [b1(t), b2(t)];   // (v11) sin círculo rojo ni sello: el usuario no quiere círculos, X ni ticks
        return { chars: () => [JSON.parse(JSON.stringify(e))], fx: [], over, word: word(t) }; }); }

  // ===== H · VERÁS — «Verás: con este frío, cada vez que respiras te sale humo, como a una chimenea.»
  // la cámara baja de la nube a él; «con este frío»: tirita (azul, rayitas de frío); tres bocanadas cada vez más grandes en «respiras», «sale», «humo»;
  // «como a una chimenea»: echa bocanadas seguidas que forman una COLUMNA alta, y la cámara se aleja para verla subir por encima de todo (enlaza con la cabaña).
  { const T = TT('H'), FR = wl('H', 'frío'), CON = wl('H', 'con'), RS = wl('H', 'respiras'), SA = wl('H', 'sale'), HU = wl('H', 'humo'), COMO = wl('H', 'como'), word = () => '';
    const pc = path([{ p: [7.2, 2.86, -67.9], l: [6.5, 2.48, -73.6], f: 38 }, { p: [7.1, 2.8, -68.3], l: [6.55, 2.38, -73.6], f: 32 }, { p: [7.15, 2.8, -68.1], l: [6.55, 2.42, -73.6], f: 33 }, { p: [7.9, 3.35, -65.8], l: [6.6, 3.15, -73.6], f: 40 }], T, x => x < .2 ? .9 : x < .7 ? .12 : .12 + 1.0 * sm((x - .7) / .1));
    const PUFF = [[RS, 1.0, [-1, -.55], 1], [SA, 1.25, [1, -.55], 2], [HU, 1.55, [-.75, -1], 4]], CH0 = COMO - .05, CHN = 8;
    add('H_veras', T, t => { const c = pc(t), j = hand(t, .006), sh = t > CON && t < FR + .3 ? .008 * Math.sin(t * 70) : 0; return { p: c.p.map((v, i) => v + j[i] + (i === 0 ? sh : 0)), l: c.l, fov: c.fov, noFire: true }; },
      t => { const frio = u(t, CON - .1, CON + .1) * (1 - u(t, FR + .3, FR + .5)), sopla = PUFF.some(([w]) => t > w - .05 && t < w + .3) || (t > CH0 && t < CH0 + CHN * .19);
        const e = EB({ front: true, face: frio > .5 ? 'k_esfuerzo' : sopla ? 'k_esfuerzo' : t < CON ? 'k_chulo' : 'k_contento', look: t < CON ? [8, 0] : [-4, -6], talk: sopla ? .9 : t < .7 ? .4 * Math.abs(Math.sin(t * 12)) : 0,
          skin: mixC(PIEL, AZUL, frio * .7), head: frio > 0 ? [6 * frio * Math.sin(t * 55), 0, 0] : sopla ? [0, 0, 8] : [N(t, 4) * 2, 0, 0] });
        const over = PUFF.map(([w, g, dir, sd]) => BOC(w - .02, 1.3, { g, dir, len: 900, seed: sd })(t));
        for (let k = 0; k < CHN; k++) over.push(BOC(CH0 + k * .19, 1.5, { g: .85 + .05 * k, dir: [-1 + .08 * Math.sin(k * 1.7), -.8], len: 1500, seed: k + 5 })(t));
        return { chars: () => [JSON.parse(JSON.stringify(e))], fx: [{ k: 'escalofrio', id: 'e', a: frio }], over, word: word(t) }; }); }

  // ===== CORTE → I · EL CAZADOR (aprobado, clip84d) — «Y desde lejos, igual que sabes qué casa tiene gente por el humo del tejado… se sabe dónde hay alguien respirando.»
  // v3 (el usuario: «la cabaña tiene que ser otro escenario, ahí sí puedes hacer un corte»): el bosque y la cabaña están en su propio sitio (x −220 en el
  // Blender, con colinas alrededor) y al atardecer; se entra con CORTE.
  { const Tn = TT('I'), k = SRC.d.CLIP84.T / Tn, DX = -220, sh = v => [v[0] + DX, v[1], v[2]];
    add('I_cazador', Tn, t => { const c = SRC.d.CLIP84.cam(t * k); return Object.assign({}, c, { p: sh(c.p), l: sh(c.l), mood: 'tarde' }); },
      t => { const r = SRC.d.CLIP84.scene(t * k), ch = r.chars; return Object.assign({}, r, { chars: () => ch().map(c => Object.assign(c, { foot: sh(c.foot) })) }); }, { cut: true }); }

  // ===== J · NO ECHA HUMO — «Con la boca llena de nieve, el aliento del heladero sale frío… y no echa humo.» Del negro del humo al vaho del compañero.
  // v2: se mete otro puñado (¡ñam! con migas); el compañero echa una nube enorme → ✗; el heladero sopla con fuerza y solo le salen COPOS → ✓;
  // el compañero aguanta la respiración (se pone rojo)… y le explota la nube.
  const S1 = { p: [3.55, GY + 1.85, -21.2], l: [3.55, GY + 1.85, -16.7], f: 40 };
  { const T = TT('J'), ALI = wl('J', 'aliento'), SAL = wl('J', 'sale'), NO = wl('J', 'no'), word = () => '';
    const pc = path([{ p: [3.9, GY + 2.1, -21.4], l: [3.95, GY + 2.45, -16.7], f: 40 }, { p: [3.8, GY + 1.95, -21.3], l: [3.85, GY + 1.9, -16.7], f: 40 }, { p: [3.6, GY + 1.85, -20.6], l: [3.55, GY + 1.85, -16.7], f: 38 }, S1], T, easeIO(.05, .3, .3));
    const BITE = .95;
    add('J_nohumo', T, t => { const c = pc(t), j = hand(t); return { p: c.p.map((v, i) => v + j[i]), l: c.l, fov: c.fov, thermo: TH }; },
      t => { const sopla = t > SAL - .05 && t < NO + .3, aguanta = u(t, NO - .05, NO + .25) * (1 - u(t, NO + .75, NO + .85)), explota = t > NO + .8;
        const handR = K(t, [[0, [140, 60]], [.3, [140, 60]], [.55, [-200, -200]], [BITE - .05, [-250, -270]], [BITE + .05, MOUTH_R], [1.25, MOUTH_R], [1.55, [140, 60]]]);
        const hel = hel0({ face: sopla ? 'k_esfuerzo' : t > BITE && t < 1.3 ? 'k_contento' : 'k_chulo', look: [4, 2], lean: sopla ? 6 : 0, head: [N(t, 1) * 2 + (t > BITE && t < 1.4 ? 3 * Math.abs(Math.sin(t * 16)) : 0), 0, sopla ? 5 : 0],
          pose: { L: { d: [-140, 60] }, R: t > .25 && t < 1.5 ? { d: handR, prop: t < BITE ? 'nieve' : undefined, ps: .9, front: 1 } : { d: [140, 60] } } });
        const com = com0({ breathDir: -1, face: aguanta > .1 ? 'k_ahogo' : explota ? 'k_sorpresa' : t > ALI ? 'k_contento' : 'k_chulo', look: t > SAL ? [-16, 0] : [-6, 2], skin: mixC(PIEL, ROJA, aguanta * .9), lean: explota ? -8 : 0,
          head: [N(t, 3) * 2 + aguanta * 3 * Math.sin(t * 40), 0, 0], pose: { L: { d: [-120, 120] }, R: { d: [120, 150] } } });   // (v13) sin la mano a la boca (parecía un palo cruzando la cara)
        const fx = [{ k: t > ALI - .1 && t < SAL + .4 ? 'alientoG' : 'aliento', id: 'c', a: aguanta > .3 || t < ALI - .1 ? 0 : 1 },   // (v13) sin vaho al principio (tapaba la cara del heladero como niebla) { k: 'migas', id: 'h', a: t > BITE ? cl((t - BITE) / .6) : 0 }, { k: 'bocaNieve', id: 'h', a: t > BITE ? .45 : 0, s: 1.6 },
          { k: 'copos', id: 'h', a: sopla ? 1 : 0, t }];
        if (explota) fx.push({ k: 'alientoG', id: 'c', a: 1 }, { k: 'migas', id: 'c', a: cl((t - NO - .8) / .5) });
        return { chars: () => [hel, com].map(c => JSON.parse(JSON.stringify(c))), fx, word: word(t), fade: 1 - u(t, 0, .7) }; }); }

  // ===== K · ESPERA… Y LA NUBECITA — «Así que el heladero espera… espera… y detrás de la roca sube una nubecita blanca.» (+ MEGA FLECHA)
  const ARW = { p: [6.6, 3.8, -63.4], l: [7.9, 4.6, -74], f: 42 };
  { const T = TT('K'), word = () => '';
    const S2 = { p: [3.0, GY + 1.75, -21.4], l: [3.35, GY + 1.6, -16.7], f: 40 };
    // (v10) sin vuelo lento por la nieve vacía: giro RÁPIDO (0,4 s) desde la granja y ZOOM a la roca, donde cae la flecha
    const K3 = { p: [2.9, GY + 1.7, -21.0], l: [3.25, GY + 1.6, -16.7], f: 36 }, ZK = { p: [3.4, GY + 2.3, -21.5], l: [6.65, 2.85, -73.6], f: 5 }, WK = 2.6;
    const pc = chain([[path([S1, S2, K3], WK, easeIO(.2, .3, .3)), WK], [path([K3, { p: [3.2, GY + 2.0, -21.3], l: [11.5, GY + 2.2, -22.5], f: 24 }, ZK], .4, easeIO(.15, .5, .3)), .4],
      [path([ZK, { p: [3.4, GY + 2.3, -21.5], l: [6.65, 3.0, -73.6], f: 4.6 }, { p: [3.4, GY + 2.3, -21.5], l: [6.7, 3.6, -73.6], f: 7.5 }], T - WK - .4, easeIO(.1, .3, .4)), T - WK - .4]]);   // (v13) al final se abre un poco para ver la flecha entera
    const DROP = wl('K', 'sube');
    add('K_nubecita', T, t => { const c = pc(t), j = hand(t, .015), sh = 0, d = cl((t - DROP) / .55);   // (v13) vuelve la MEGA FLECHA (el usuario la quiere)
      return { p: c.p.map((v, i) => v + j[i] + (i === 1 ? sh : 0)), l: c.l, fov: c.fov, thermo: TH, arrow: t > DROP - .05 ? { drop: d, burst: cl((t - DROP - .45) / .8), wob: 1, wobT: Math.max(0, t - DROP - .5) } : undefined }; },
      t => { const E2 = wl('K', 'espera', 1), duerme = u(t, .5, .9);
        // v2: espera… le crece un carámbano en la nariz y le cae nieve en el casco; reloj a toda velocidad; el compañero se duerme (zetas y pompa)
        const hel = hel0({ face: 'k_chulo', look: [0, 4], head: [4, 0, -4], flip: true, blink: 0, pose: { L: { d: [-420, -230] }, R: { d: [120, -180] } }, gun: { ang: 186, ps: 1.25, hand: 'R' } });
        const com = com0({ breathDir: -1, face: 'k_ahogo', look: [-10, 6], head: [N(t, 3) * 3 + duerme * 10 * Math.sin(t * 2.4), duerme * 6, -8 * duerme], lean: -4 * duerme }), e = EB({ front: true, look: [0, 4], face: t > DROP - .1 ? 'k_contento' : 'k_sonrisa', blink: t > DROP - .1 ? 1 : 0, talk: t > DROP - .1 ? .5 : 0, breath: .5 + .5 * Math.sin(t * 3) });
        const enGranja = t < 2.8, rel = u(t, .6, .85) * (1 - u(t, E2 + .5, E2 + .7));
        return { chars: () => (enGranja ? [hel, com] : [e]).map(c => JSON.parse(JSON.stringify(c))),
          fx: enGranja ? [{ k: 'bocaNieve', id: 'h', a: .4, s: 1.6 }, { k: 'aliento', id: 'c', a: 1 - duerme }, { k: 'carambano', id: 'h', a: u(t, .2, E2 + .4) }, { k: 'nieveCabeza', id: 'h', a: .25 + .6 * u(t, .3, E2 + .4) }] : [{ k: 'alientoG', id: 'e', a: u(t, 3.5, 3.9) }],
          over: enGranja ? [] : [0, 1, 2, 3].map(k => BOC(DROP - .05 + k * .32, 1.6, { g: .8 + .12 * k, dir: [.12 * Math.sin(k * 2.1), -1], len: 1100, seed: k + 2 })(t)), word: word(t) }; }); }   // (v12) la NUBECITA de dibujo sube de su boca, sin flecha

  // ===== CORTE 2 → L · FINAL — «Su compañero le quita el fusil, se mete un puñado de nieve en la boca… y dispara.»
  // (v12) el usuario: «¿qué es esa animación de cuando le disparan? horrible, mira la del titiritero». REHECHO como el 82:
  // fogonazo → la cámara gira y SIGUE A LA BALA por encima de la nieve hasta el enemigo → cara de pasmo → estrella de impacto (sin letras),
  // se hunde de espaldas en su nido de nieve, el fusil sale volando girando y cae clavado en la nieve; nieve que salta; fundido a negro.
  // Sin flecha, sin ¡PLAF! y sin estrellitas.
  { const T = 7.0, QU = wl('L', 'quita'), FUS = wl('L', 'fusil'), ME = wl('L', 'mete'), PU = wl('L', 'puñado'), NI = wl('L', 'nieve'), BO = wl('L', 'boca'), DI = wl('L', 'dispara');
    const FIRE = DI + .1, SPIN = FIRE + .22, HIT = FIRE + .85, word = () => '';
    const F1 = { p: [2.6, GY + 1.75, -21.6], l: [2.6, GY + 1.6, -16.7], f: 40 }, CO = { p: [2.85, GY + 1.72, -21.1], l: [2.95, GY + 1.62, -16.7], f: 33 }, L3 = { p: [2.7, GY + 1.74, -21.2], l: [2.8, GY + 1.62, -16.7], f: 36 };
    const S1 = { p: [2.9, GY + 1.95, -21.7], l: [3.6, GY + 1.95, -30], f: 42 }, VUELO = { p: [4.6, 3.9, -42], l: [6.6, 2.7, -73.6], f: 42 }, LLEGA = { p: [6.65, 2.85, -69.6], l: [6.6, 2.45, -73.6], f: 30 };
    const pc = chain([[path([F1, CO], NI, easeIO(.2, .3, .3)), NI], [path([CO, L3], FIRE - NI, easeIO(.2, .3, .3)), FIRE - NI],
      [path([L3, S1], SPIN - FIRE, easeIO(.1, .2, .5)), SPIN - FIRE], [path([S1, VUELO, LLEGA], HIT - SPIN, easeIO(.05, .35, .5)), HIT - SPIN],
      [path([LLEGA, { p: [6.75, 2.86, -69.3], l: [6.6, 2.4, -73.6], f: 31 }], T - HIT, easeIO(.1, .3, .3)), T - HIT]]);
    add('L_final', T, t => { const c = pc(t), j = t > FIRE && t < HIT ? [0, 0, 0] : hand(t, .012), sh = t > FIRE && t < FIRE + .2 ? .04 * Math.exp(-(t - FIRE) * 9) * Math.sin(t * 95) : t > HIT && t < HIT + .3 ? .02 * Math.exp(-(t - HIT) * 9) * Math.sin(t * 90) : 0;
      return { p: c.p.map((v, i) => v + j[i] + (i === 0 ? sh : 0)), l: c.l, fov: c.fov, thermo: TH, arrow: { drop: 1, burst: 0, wob: 0 } }; },
      t => { const quita = u(t, QU - .1, QU + .25), frio = u(t, NI + .15, NI + .35) * (1 - u(t, BO + .3, BO + .6)), come = t > NI + .1 && t < FIRE + .3;
        const handR = K(t, [[0, [60, -120]], [FUS + .2, [60, -120]], [ME + .1, [40, 230]], [ME + .2, [40, 230]], [PU + .15, [-120, -90]], [NI - .05, [-230, -290]], [NI + .08, MOUTH_R], [BO - .1, MOUTH_R], [BO + .25, [120, -180]]]);
        const aim = t > BO + .1;
        const com = com0({ foot: [3.1, KN, -16.75], flip: true, face: t < QU + .3 ? 'k_esfuerzo' : frio > .4 ? 'k_ahogo' : t > NI - .25 && t < NI + .1 ? 'k_sorpresa' : aim ? 'k_esfuerzo' : 'k_chulo', look: [-18, 0],
          lean: t < QU + .3 ? 10 * quita : 4, skin: mixC(PIEL, AZUL, frio * .75), head: [N(t, 3) * 2 + frio * 3 * Math.sin(t * 60), t > NI - .25 && t < NI + .1 ? -8 : 0, 4], talk: t > NI - .25 && t < NI + .05 ? .9 : 0,
          pose: { L: { d: t < QU - .1 ? [-380, -120] : aim ? [-420, -230] : [-150, 90] }, R: { d: t < FUS + .2 ? [60, -120] : handR, front: aim || t < NI - .15 || t > BO ? 1 : 0 } },
          gun: t < QU - .1 ? undefined : t < FUS + .2 ? { ang: 160, ps: 1.25, hand: 'R' } : !aim ? { ang: 0, ps: 1.25, hand: 'L' } : { ang: K(t, [[BO + .1, 120], [BO + .45, 186]]), ps: 1.25, hand: 'R' } });
        const hel = hel0({ foot: [2.0, KN, -16.6], face: t < QU - .1 ? 'k_chulo' : 'k_sorpresa', look: t < QU - .1 ? [0, 4] : [18, 0], head: [-6 * quita, 0, -8 * quita], lean: -6 * quita, flip: t < QU - .1,
          pose: t < QU - .1 ? { L: { d: [-420, -230] }, R: { d: [120, -180] } } : { L: { d: [380, -60], front: 1 }, R: { d: [-120, 120] } }, gun: t < QU - .1 ? { ang: 186, ps: 1.25, hand: 'R' } : undefined });
        const fxG = [{ k: 'bocaNieve', id: 'c', a: come ? .5 : 0, s: 1.6 }, { k: 'puff', id: 'c', a: t > ME + .1 && t < ME + .7 ? (t - ME - .1) / .6 : 0 }, { k: 'manoNieve', id: 'c', a: t > ME + .18 && t < NI + .08 ? 1 : 0, s: 2 },
          { k: 'migas', id: 'c', a: t > NI + .08 && t < NI + .9 ? (t - NI - .08) / .8 : 0 }, { k: 'escalofrio', id: 'c', a: frio }, { k: 'aliento', id: 'c', a: come ? 0 : 1 },
          { k: 'disparo', id: 'c', a: t > FIRE && t < FIRE + .5 ? 1 - (t - FIRE) / .5 : 0 }];
        if (t < FIRE + .12) return { chars: () => [hel, com].map(c => JSON.parse(JSON.stringify(c))), fx: fxG, word: word(t) };
        // ---- la bala y el enemigo ----
        const g = t - HIT, ve = t > HIT - .3, cae = u(t, HIT + .08, HIT + .5);
        const e = EB({ front: true, foot: [6.6, YS + .07 - .7 * cae * cae, -73.6], rot: -14 * cae, noGun: t > HIT, look: ve ? [0, -2] : [-6, 3],
          face: !ve ? 'k_sonrisa' : g < .12 ? 'k_saltones' : 'k_pasmado', head: g > 0 ? [10 * Math.exp(-g * 6) * Math.sin(g * 40), 0, -26 * Math.min(1, g / .1)] : [0, 0, 0], breath: ve ? 0 : .5 + .5 * Math.sin(t * 3) });
        const E0 = { foot: [6.6, YS + .07, -73.6], H: e.H, pivot: e.pivot };   // ancla quieta (el enemigo se hunde, los efectos no)
        const over = [{ k: 'balazo', on: E0, x: 840, y: 1380, s: .8, p: g / .45 }, { k: 'estallido', on: E0, x: 595, y: 1650, s: 1.5, p: g / .7 }, { k: 'estallido', on: E0, x: 595, y: 2000, s: 1.3, wide: 2.6, p: (g - .4) / .7 },
          { k: 'fusilVuela', on: E0, x0: 930, y0: 1860, x1: 1120, y1: 2060, h: 1500, r0: -15, r1: 600, p: g / 1.05 }, { k: 'estallido', on: E0, x: 1120, y: 2090, s: .8, wide: 2, p: (g - 1.05) / .5 }];
        return { chars: () => [JSON.parse(JSON.stringify(e))], fx: [{ k: 'alientoG', id: 'e', a: ve ? 0 : 1 }, ...(t > HIT ? [{ k: 'recorte', id: 'e', p: [6.6, YS + .3, -73.1] }] : [])], over: t > HIT ? over : [], top: t > FIRE + .08 && t < HIT - .04 ? [{ k: 'bala', t }] : [], word: word(t), fade: u(t, T - .6, T) }; }, { cut: true }); }

  // ---------- montaje ----------
  let acc = 0; SEG.forEach(s => { s.t0 = acc; acc += s.T; });
  const T = acc;
  const at = t => { let s = SEG[0]; for (const x of SEG) if (t >= x.t0) s = x; return [s, Math.min(s.T, t - s.t0)]; };
  function cam(t) { const [s, lt] = at(t); return s.cam(lt); }
  // subtítulos BLANCOS palabra a palabra con los tiempos reales de la voz: trozos de 1–2 palabras (las cortitas van con la siguiente)
  const CH = []; { let cur = [];
    const flush = () => { if (cur.length) CH.push([cur[0][0], cur[cur.length - 1][1], cur.map(w => w[2]).join(' ').replace(/[,.:]+$/, '').toUpperCase()]); cur = []; };
    VOZ.forEach((w, i) => { const nx = VOZ[i + 1]; if (cur.length && (cur.map(x => x[2]).join(' ') + ' ' + w[2]).length > 17) flush(); cur.push(w);
      const txt = cur.map(x => x[2]).join(' '), corta = nrm(w[2]).length <= 3 && !/[,.:…?!»]$/.test(w[2]);
      if (!nx || nx[3] !== w[3] || /[.:…?!»]$/.test(w[2]) || (/,$/.test(w[2]) && !/^«/.test(txt)) || (!corta && (cur.length >= 2 || nrm(w[2]).length >= 9)) || (nx && nrm(nx[2]).length >= 9 && !corta) || cur.length >= 3) flush(); }); }
  const sub = t => { let r = ''; for (let i = 0; i < CH.length; i++) { const c = CH[i], nx = CH[i + 1]; if (t >= c[0] - .04 && (!nx || t < nx[0] - .04)) r = (nx && nx[0] - c[1] > .7 && t > c[1] + .35) || (!nx && t > c[1] + .5) ? '' : c[2]; } return r; };
  // (v13) caras del enemigo con transición: se busca hacia atrás (hasta .3 s) la cara que tenía y se funde con la nueva (PRONE: faceFrom/faceU)
  // (v13d, el usuario: «el francotirador cambia de cara demasiado rápido») cada cara se mantiene al menos .5 s (las más cortas se quitan) y
  // el cambio dura .6 s (parpadeo + fundido + gesto suave en PRONE)
  const MORPH_D = .55, HOLD = 12, eneOf = (s, tt) => { try { return s.scene(tt).chars().find(c => c && c._lazy); } catch (e) { return null; } }, ETL = {};
  function eneTL(s) { if (ETL[s.name]) return ETL[s.name]; const n = Math.round(s.T * 30), raw = [];
    for (let f = 0; f <= n; f++) { const e = eneOf(s, Math.min(s.T, f / 30)); raw.push(e ? e.face : null); }
    let R = []; raw.forEach((fc, i) => { if (!R.length || R[R.length - 1].f !== fc) R.push({ s: i, f: fc }); });
    const len = i => (i + 1 < R.length ? R[i + 1].s : raw.length) - R[i].s, merge = () => { R = R.filter((r, i) => i === 0 || r.f !== R[i - 1].f || (R[i - 1].s = R[i - 1].s, false)); };
    for (let it = 0; it < 50; it++) { let k = -1; for (let i = 0; i < R.length; i++) if (R[i].f && len(i) < HOLD && R.length > 1) { k = i; break; } if (k < 0) break;
      if (k > 0 && R[k - 1].f) R.splice(k, 1); else if (k + 1 < R.length) { R[k + 1].s = R[k].s; R.splice(k, 1); } else R.splice(k, 1); merge(); }
    return ETL[s.name] = R; }
  function scene(t) { const [s, lt] = at(t); const r = s.scene(lt); r.k = (t * .45) % 1; r.word = sub(t); const C0 = r.chars;
    if (C0) r.chars = () => C0().map(c => { if (!c || !c._lazy) return c;
      const R = eneTL(s), f = Math.round(lt * 30); let k = 0; R.forEach((q, i) => { if (f >= q.s) k = i; });
      if (R[k] && R[k].f) { c.face = R[k].f; const du = (f - R[k].s) / 30; if (k > 0 && R[k - 1].f && du < MORPH_D) { c.faceFrom = R[k - 1].f; c.faceU = du / MORPH_D; } }
      c._t = t; c.svg = PRONE(c); return c; });
    return r; }
  G.CLIP84 = { T, FPS: 30, cam, scene, SEG: SEG.map(s => [s.name, +s.t0.toFixed(2), s.T]), CH };
})(window);
