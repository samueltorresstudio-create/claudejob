// escena_prueba2.js · escena muda de 9 s: secundarios que reaccionan, golpes con gracia y suciedad que crece. node escena_prueba2.js base.json salida.json
const fs = require('fs'), { vivir } = require('./mov_v2.js'), { publico, golpes, ensucia } = require('./actuar_v5.js'), B = JSON.parse(fs.readFileSync(process.argv[2])), D = 9, FPS = 30, S = Math.sin, PI = Math.PI;
const lim = (a, b, x) => Math.max(0, Math.min(1, (x - a) / (b - a))), ss = (a, b, x) => { const t = lim(a, b, x); return t * t * (3 - 2 * t); };
const P = (x, y, front) => ({ d: [x, y], hand: 'fist', ...(front ? { front: 1 } : {}) }), en = (t, L) => { let r = L[0][1]; for (const [a, v] of L) if (t >= a) r = v; return r; };
const T_SALTO = .75, T_BUM = T_SALTO + .64, T_CAE = 2.35, T_SUELO = T_CAE + .34, T_LEV = T_CAE + 1.75, T_EMP = 5.05, T_LVS = T_EMP + .12 + .34, T_LVL = T_EMP + .12 + 1.5;
function cp(t) { const c = { who: 'cp', id: 'cp', zBias: .3, foot: [.88, 0, .1], look: [-6, 0], head: [0, 0, 0], lean: 0, squash: 0 };
  c.face = en(t, [[0, 'k_orgullo'], [T_SALTO, 'k_contento'], [T_BUM + .25, 'k_orgullo'], [T_CAE, 'k_sorpresa'], [T_SUELO, 'k_dolor'], [T_LEV + .3, 'k_rabia'], [T_EMP + .35, 'k_malvado'], [6.9, 'k_carcajada']]);
  let L = P(140, 170), R = P(140, 170);
  if (t < T_SALTO) { c.head = [0, -10, 5 * S(t * 4)]; c.squash = -.02; }
  else if (t < T_BUM) { L = P(220, -330); R = P(220, -330); }
  else if (t < T_CAE) { const k = Math.abs(S((t - T_BUM) * 6)); L = P(230, -240 - 60 * k); R = P(140, 170); c.head = [0, -14, -6 + 4 * k]; c.lean = -3; }
  else if (t < T_LEV + .3) { L = P(200, -200); R = P(200, -200); }
  else if (t < T_EMP) { const k = Math.abs(S((t - T_LEV) * 9)); L = P(250, -90 - 130 * k); R = P(150, -160 + 80 * k); c.head = [-14, 10 * k, -6]; c.lean = -6 - 2 * k; c.look = [-16, 0]; }
  else if (t < T_EMP + .4) { const k = ss(T_EMP, T_EMP + .1, t) * (1 - ss(T_EMP + .2, T_EMP + .4, t)); L = P(250 + 150 * k, 20 - 60 * k); R = P(150, 120); c.lean = -6 - 9 * k; c.head = [-14, 0, -6 - 5 * k]; c.look = [-18, 0]; }
  else if (t < 6.9) { L = P(-150, 120 + 14 * S(t * 8), 1); R = P(-150, 90 - 14 * S(t * 8), 1); c.head = [-8, 6, -7]; c.look = [-16, 6]; }
  else { const j = Math.abs(S(t * 9)); L = P(-150, 210 + 16 * j, 1); R = P(230, -60 - 50 * j); c.head = [0, 16 * j - 8, 7 * S(t * 3)]; c.lean = -4 + 5 * j; c.squash = .04 * j; }
  c.pose = { L, R }; return c; }
function lv(t) { const c = { who: 'lv', id: 'lv', zBias: .3, foot: [-.09, 0, .14], look: [14, 0], head: [0, 0, 0], lean: 0, squash: 0 }, j = Math.abs(S(t * 10));
  c.face = en(t, [[0, 'k_chulo'], [T_BUM + .06, 'k_sorpresa'], [1.95, 'k_chulo'], [T_SUELO + .12, 'k_carcajada'], [T_LEV + .45, 'k_miedo'], [T_EMP + .12, 'k_sorpresa'], [T_LVS, 'k_dolor'], [T_LVL + .3, 'k_triste'], [7.35, 'k_carcajada']]);
  let L = P(40, 330), R = P(120, 180);
  if (t < T_BUM + .06) { L = P(-120, 60, 1); R = P(-160, 160, 1); c.head = [6, 4, 6 + 2 * S(t * 3)]; c.lean = 2; }
  else if (t < 1.95) { L = P(-140, 90 + 10 * S(t * 25), 1); R = P(230, -350 + 20 * S(t * 25)); c.lean = -5; c.head = [-6, -12, -5]; }
  else if (t < T_SUELO + .12) { L = P(-120, 60, 1); R = P(-160, 160, 1); c.head = [6, 4, 6]; c.lean = 2; }
  else if (t < T_LEV + .45) { L = P(-150, 210 + 14 * j, 1); R = P(250, -30 - 40 * j); c.head = [2, 18 * j - 8, 6 - 6 * j]; c.lean = 5 - 6 * j; c.squash = .045 * j; }
  else if (t < T_EMP + .12) { const k = 3 * S(t * 46); L = P(-165, -70, 1); R = P(-165, -90, 1); c.lean = -6 + k * .3; c.head = [k, 12, -4]; c.squash = .06; }
  else if (t < T_LVL + .3) { L = P(200, -200); R = P(200, -200); }
  else if (t < 7.35) { L = P(20, 380); R = P(20, 380); c.head = [4, 26, 8]; c.squash = .04; c.look = [0, 12]; c.lagrima = +(((t - T_LVL - .3) * 1.1) % 1).toFixed(3); }
  else { L = P(-150, 215 + 16 * j, 1); R = P(-130, 175 - 14 * j, 1); c.head = [0, 16 * j - 8, -6 * S(t * 3)]; c.lean = 4 - 6 * j; c.squash = .04 * j; }
  c.pose = { L, R }; return c; }
const sec = (who, x, z, y = 0) => ({ who, id: who, zBias: .3, foot: [x, y, z], look: [0, 0], head: [0, 0, 0], lean: 0, squash: 0, face: 'k_chulo', pose: { L: P(40, 330), R: P(40, 330) } });
let F = []; for (let n = 0; n < D * FPS; n++) { const t = n / FPS, f = JSON.parse(JSON.stringify(B)), T = 16.2 + t; f.t = T; if (f.ej) f.ej.T = T; if (f.tela) f.tela.T = T; f.fx = []; f.pos = { ...(f.pos || {}), cajon: [-.70, 0, -.25] }; f.hide = [...(f.hide || []), 'barril']; f.bgfx = null;
  const q = ss(-1, 9, t), z = ss(4.4, 5.3, t) * (1 - ss(6.8, 8, t)), g = [[T_BUM, 1], [T_SUELO, .8], [T_LVS, .7]].reduce((a, [b, k]) => a + (t > b ? k * Math.exp(-(t - b) * 8) * S((t - b) * 46) : 0), 0);
  f.p = [+(.36 + .34 * q).toFixed(4), +(1.62 - .06 * z + .035 * g).toFixed(4), +(6.25 - .2 * q - .25 * z).toFixed(4)]; f.l = [+(.52 + .03 * q).toFixed(4), +(1.02 + .035 * g).toFixed(4), -.5]; f.fov = 47;
  for (const [b, x, k] of [[T_BUM, .88, 1], [T_SUELO, .95, 1.4], [T_LVS, .10, 1.4]]) { const u = t - b; if (u >= 0 && u < .5) for (const s of [-1, 1]) f.fx.push({ t: 'polvo', p: [+(x + s * (.28 + .75 * u) * k).toFixed(3), +(.05 + .12 * u).toFixed(3), .25], r: +(34 * k * (1 - u / .5) + 6).toFixed(1) }); }
  f.chars = [sec('b1', 1.66, -.42), sec('b2', .40, -.62), sec('ni', -.70, -.22, .35), cp(t), lv(t)]; f.name = 'f' + String(n).padStart(4, '0'); F.push(f); }
const C = [.88, .1], V = [-.09, .14];
publico(F, { quienes: ['b1', 'b2', 'ni'], eventos: [{ t: -1, tipo: 'mira', de: C }, { t: T_BUM, tipo: 'susto', de: C }, { t: 2.0, tipo: 'mira', de: C, varia: 1 }, { t: T_SUELO, tipo: 'risa', de: C, quienes: ['b1'] }, { t: T_SUELO, tipo: 'duele', de: C, quienes: ['b2'] }, { t: T_SUELO - .1, tipo: 'noMira', de: C, quienes: ['ni'] },
  { t: 3.55, tipo: 'risa', de: C, quienes: ['b2'] }, { t: T_LEV + .3, tipo: 'disimula', de: C }, { t: T_LVS, tipo: 'duele', de: V, quienes: ['b1'] }, { t: T_LVS, tipo: 'noMira', de: V, quienes: ['ni'] }, { t: T_LVS, tipo: 'susto', de: V, quienes: ['b2'] }, { t: 6.5, tipo: 'miedo', de: V, quienes: ['b2'] }, { t: 7.1, tipo: 'risa', de: V, varia: 0 }] });
vivir(F, FPS);
golpes(F, [{ quien: 'cp', t: T_SALTO, tipo: 'salto', fuerza: 1.1 }, { quien: '*', menos: ['cp'], t: T_BUM, tipo: 'temblor', de: C }, { quien: 'cp', t: T_CAE, tipo: 'caida', lado: 1, dura: T_LEV - T_CAE, alto: .30, resbala: .92 }, { quien: '*', menos: ['cp'], t: T_SUELO, tipo: 'temblor', de: C, fuerza: .6 },
  { quien: 'lv', t: T_EMP + .12, tipo: 'caida', lado: -1, dura: T_LVL - T_EMP - .12, alto: .27, resbala: 1.06 }, { quien: '*', menos: ['lv', 'cp'], t: T_LVS, tipo: 'temblor', de: V, fuerza: .5 }, { quien: 'lv', t: 7.55, tipo: 'casco', fuerza: .5 }]);
ensucia(F, [{ quien: 'cp', t: T_BUM, a: .12 }, { quien: 'cp', t: T_SUELO, a: .62 }, { quien: 'lv', t: T_LVS, a: .75 }], FPS, .001);
fs.writeFileSync(process.argv[3], JSON.stringify(F)); console.log(F.length);
