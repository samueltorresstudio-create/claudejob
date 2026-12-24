// escena_prueba.js · mini escena muda de 8 s para lucir expresiones y movimiento. node escena_prueba.js base.json salida.json
const fs = require('fs'), { vivir } = require('./mov_v2.js'), B = JSON.parse(fs.readFileSync(process.argv[2])), D = 8, FPS = 30;
const lim = (a, b, x) => Math.max(0, Math.min(1, (x - a) / (b - a))), ss = (a, b, x) => { const t = lim(a, b, x); return t * t * (3 - 2 * t); }, S = Math.sin, PI = Math.PI;
const P = (x, y, front) => ({ d: [x, y], hand: 'fist', ...(front ? { front: 1 } : {}) }), en = (t, L) => { let r = L[0][1]; for (const [a, v] of L) if (t >= a) r = v; return r; };
const PISA = 5.62;
function lv(t) { const x = .18 + .44 * ss(5.0, 5.4, t) - .34 * ss(6.7, 7.15, t), c = { who: 'lv', id: 'lv', zBias: .3, foot: [x, 0, .14], look: [12, 0], head: [0, 0, 0], lean: 0, squash: 0 }, ja = Math.abs(S(t * 11));
  c.face = en(t, [[0, 'k_carcajada'], [1.05, 'k_sorpresa'], [2.0, 'k_miedo'], [3.0, 'k_triste'], [4.0, 'k_chulo'], [4.55, 'k_malvado'], [PISA + .1, 'k_carcajada'], [7.0, 'k_guino']]);
  let L = P(40, 330), R = P(40, 330);
  if (t < 1.05) { L = P(-150, 210 + 14 * ja, 1); R = P(250, -50 - 30 * ja); c.head = [-6, 16 * ja - 8, -7 + 5 * ja]; c.lean = -6 + 4 * ja; c.squash = .03 * ja; }
  else if (t < 2.0) { const u = t - 1.05; c.foot[1] = .16 * Math.max(0, S(PI * lim(0, .36, u))); L = P(240, -380 + 20 * S(t * 26)); R = P(230, -400 + 20 * S(t * 24)); c.lean = -10; c.head = [-12, -16, -8]; c.squash = u < .36 ? -.05 : .05 * Math.exp(-(u - .36) * 7); }
  else if (t < 3.0) { const k = 3.2 * S(t * 46); L = P(-165, -70, 1); R = P(-165, -90, 1); c.lean = -7 + k * .3; c.head = [k, 14, -5]; c.squash = .07; c.foot[0] += k * .0012; }
  else if (t < 4.0) { L = P(-10, 400); R = P(-10, 400); c.head = [6, 34, 11]; c.lean = 3; c.squash = .05; c.look = [0, 10]; c.lagrima = +(((t - 3.0) * 1.1) % 1).toFixed(3); }
  else if (t < 4.55) { L = P(-150, 160, 1); R = P(-190, -95, 1); c.head = [8, 4, -7]; c.lean = -2; c.look = [16, -4]; }
  else if (t < 5.0) { const k = 26 * S(t * 19); L = P(-150, 90 + k, 1); R = P(-150, 90 - k, 1); c.head = [10, 16, 6]; c.lean = 5; c.squash = .04; }
  else if (t < PISA + .1) { const sube = ss(5.25, 5.48, t) * (1 - ss(PISA - .07, PISA, t)); L = P(210, -120 - 160 * sube); R = P(200, -60 - 220 * sube); c.lean = -9 * sube + 4; c.head = [0, -14 * sube, -5 * sube]; const an = lim(5.0, 5.4, t), q = an > 0 && an < 1 ? 1 : 0;
    c.legIK = sube > .01 || t > 5.4 ? { hip: [0, -12 * sube], L: [0, 0], R: [370 * ss(5.3, 5.55, t), -300 * sube], rotL: 0, rotR: -14 * sube } : { hip: [0, 14], L: [70 * S(an * 4 * PI) * q, -60 * Math.max(0, S(an * 4 * PI)) * q], R: [-70 * S(an * 4 * PI) * q, -60 * Math.max(0, -S(an * 4 * PI)) * q], rotL: 0, rotR: 0 }; c.squash = t > PISA ? .08 : 0; }
  else if (t < 7.0) { const v = 1 - ss(PISA + .1, PISA + .35, t); if (v > .01) c.legIK = { hip: [0, 0], L: [0, 0], R: [370 * v, 0], rotL: 0, rotR: 0 }; L = P(-160, 190 + 20 * ja, 1); R = P(230, -90 - 40 * ja); c.head = [-4, 18 * ja - 10, -10 + 7 * ja]; c.lean = -8 + 5 * ja; c.squash = .035 * ja; }
  else { L = P(110, 190); R = P(130, -270 + 22 * S(t * 12), 1); c.head = [4, -4, 9]; c.lean = 4; c.look = [0, 0]; }
  if (t > 6.7 && t < 7.15) { const a = lim(6.7, 7.15, t) * 2 * PI; c.legIK = { hip: [0, 10], L: [60 * S(a), -55 * Math.max(0, S(a))], R: [-60 * S(a), -55 * Math.max(0, -S(a))], rotL: 0, rotR: 0 }; }
  c.pose = { L, R }; return c; }
function cp(t) { const c = { who: 'cp', id: 'cp', zBias: .3, foot: [1.07, 0, 0], look: [-14, 0], head: [0, 0, 0], lean: 0, squash: 0 };
  c.face = en(t, [[0, 'k_chulo'], [.85, 'k_rabia'], [2.1, 'k_malvado'], [3.1, 'k_orgullo'], [PISA + .04, 'k_sorpresa'], [PISA + .42, 'k_dolor'], [7.25, 'k_preocupado']]);
  let L = P(140, 170), R = P(140, 170);
  if (t < .85) { c.head = [-6, 0, 7]; c.lean = 3; }
  else if (t < 2.1) { const k = Math.abs(S((t - .85) * 8)); L = P(250, -150 - 130 * k); R = P(170, -220 + 90 * k); c.lean = -9 - 3 * k; c.head = [-16, 12 * k, -6]; c.foot[1] = .035 * k; c.squash = .03 * (1 - k); }
  else if (t < 3.1) { L = P(150, -290 + 16 * S(t * 9)); R = P(130, 160); c.lean = -14; c.head = [-22, 14, -9]; }
  else if (t < PISA + .04) { L = P(130, 200); R = P(130, 200); c.lean = 5; c.head = [6, -14 + 5 * S(t * 3), 6 + 2 * S(t * 2.4)]; c.squash = -.025; c.look = [4, -6]; }
  else if (t < PISA + .42) { L = P(230, -60); R = P(230, -60); c.head = [0, -26, 0]; c.squash = -.07; c.lean = 1; c.look = [0, 0]; }
  else { const u = t - PISA - .42, k = Math.abs(S(u * 8.6)), f = 1 - .75 * ss(7.25, 7.6, t); L = P(-60, 330 - 40 * k, 1); R = P(-90 + 300 * (1 - f), 340 - 200 * (1 - f), 1); c.foot[1] = .15 * k * f; c.foot[0] = 1.07 + .13 * ss(0, 1.2, u); c.head = [8 * S(u * 17) * f, 12 * k - 12, 8 * S(u * 8.6) * f]; c.lean = 7 * f; c.squash = .05 * (1 - k) * f;
    c.legIK = { hip: [20 * f, 0], L: [70 * f, -330 * f], R: [-50 * f, 0], rotL: 20 * f, rotR: 0 }; }
  c.pose = { L, R }; return c; }
const F = []; for (let n = 0; n < D * FPS; n++) { const t = n / FPS, f = JSON.parse(JSON.stringify(B)), T = 16.2 + t; f.t = T; if (f.ej) f.ej.T = T; if (f.tela) f.tela.T = T; f.fx = []; f.bgfx = null;
  // cámara: un arco lento que se acerca, y un golpecito con el pisotón
  const q = ss(-1, 8, t), z = ss(4.6, 5.6, t) * (1 - ss(6.6, 7.6, t)), g = t > PISA ? Math.exp(-(t - PISA) * 9) * S((t - PISA) * 48) : 0;
  f.p = [+(.40 + .58 * q).toFixed(4), +(1.42 - .10 * z + .03 * g).toFixed(4), +(4.85 - .20 * q - .30 * z).toFixed(4)]; f.l = [+(.70 + .05 * q).toFixed(4), +(.98 - .04 * z + .03 * g).toFixed(4), -.5]; f.fov = 47;
  f.chars = [cp(t), lv(t)]; f.name = 'f' + String(n).padStart(4, '0'); F.push(f); }
fs.writeFileSync(process.argv[3], JSON.stringify(vivir(F, FPS))); console.log(F.length);
