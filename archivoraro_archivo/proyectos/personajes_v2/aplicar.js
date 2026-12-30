// aplicar.js (25-12-2026, «aplícalo a todo») · pone los personajes nuevos en un vídeo YA HECHO sin cambiar tiempos, planos ni acción.
// node aplicar.js escena.json salida.json mejorasNN.js reparto.json [tiempos.json]
// mejorasNN.js: module.exports = T => ({ cortes: [s], caras: [[id, t0, t1, de, a]], miradas: [{ quien, t, a, lento, cab }], golpes: […], sucio: […], publico: { quienes, eventos }, fijo: (c, t) => bool, sinMirar: [ids] })
// · Cada aparición de un personaje (corte, cambio de ropa o salto) empieza de cero: nada se arrastra de un plano a otro.
// · Las capas suavizan y eso retrasa: aquí cada gesto se adelanta lo mismo que luego se retrasa, para que los golpes caigan en su fotograma y con su sonido.
// · Mano con toca: 1 (toca o sujeta algo del mundo): va exacta a su sitio original; entra y sale poco a poco.
// · Sin órdenes, cada uno mira adonde ya miraba (su «look» original).
const fs = require('fs'), path = require('path'), { publico, golpes, ensucia, miradas, codos, tapados } = require('./actuar_v5.js'), { vivir } = require('./mov_v2.js');
const [, , ent, sal, conf, rep, tie] = process.argv, FPS = 30, F = JSON.parse(fs.readFileSync(ent)), R = JSON.parse(fs.readFileSync(rep)), T = tie ? JSON.parse(fs.readFileSync(tie)) : {}, K = require(path.resolve(conf))(T);
const lim = x => Math.max(-1, Math.min(1, x)), ss = x => { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); }, r = (x, n = 1) => +x.toFixed(n);
const ATR = { mano: 5, head: 5, lean: 6, squash: 4, face: 2 };
function capa(F, prin) {
  // pies en [x, z] (89 y 90): se pasan a [x, y, z] mientras se calcula
  const dos = []; F.forEach(f => (f.chars || []).forEach(c => { if (c.foot && c.foot.length === 2) { c.foot = [c.foot[0], 0, c.foot[1]]; dos.push(c); } }));
  // 1. apariciones
  const V = {}, L = []; let k = 0; F.forEach((f, n) => { const t = n / FPS, corte = (K.cortes || []).some(c => n > 0 && t >= c - 1e-6 && (n - 1) / FPS < c - 1e-6); for (const c of f.chars || []) { if (!c.pose || c.svgx) continue; const id = c.id || c.who, a = V[id];
      if (!a || a.n !== n - 1 || a.who !== c.who || corte || Math.hypot(c.foot[0] - a.x, c.foot[2] - a.z) > .6) { V[id] = { t: { id, clave: id + '~' + k++, C: [], n0: n } }; L.push(V[id].t); } Object.assign(V[id], { n, who: c.who, x: c.foot[0], z: c.foot[2] }); V[id].t.C.push(c); c._id = c.id; c.id = V[id].t.clave; } });
  const deId = q => L.filter(a => a.id === q).map(a => a.clave), abre = q => q === undefined || q === '*' ? q : (Array.isArray(q) ? q : [q]).flatMap(deId);
  // 2. caras nuevas, manos originales guardadas y gestos adelantados
  F.forEach((f, n) => { for (const c of f.chars || []) for (const [id, a, b, de, x] of K.caras || []) if ((c._id || c.who) === id && n / FPS >= a && n / FPS < b && (de === '*' || c.face === de)) c.face = x; });
  for (const { C, id } of L) { const O = C.map(c => JSON.parse(JSON.stringify({ pose: c.pose, head: c.head || [0, 0, 0], lean: c.lean || 0, squash: c.squash || 0, face: c.face }))), q = (i, d) => O[Math.min(O.length - 1, i + d)];
    C.forEach((c, i) => { c._o = O[i].pose; c.pose = {}; for (const s of ['L', 'R']) { const z = q(i, ATR.mano).pose[s], y = O[i].pose[s]; c.pose[s] = { ...y, d: z && z.d ? [...z.d] : y.d }; } c.head = [...q(i, ATR.head).head]; c.lean = q(i, ATR.lean).lean; c.squash = q(i, ATR.squash).squash; c.face = q(i, ATR.face).face;
      const k = c.look || [0, 0]; if (!(K.sinMirar || []).includes(id) && !c.nuca && (k[0] || k[1])) c.miraA = { dir: [lim(k[0] / 13), lim(k[1] / 15)] }; }); }
  if (prin && K.publico) publico(F, { ...K.publico, quienes: K.publico.quienes.flatMap(deId), eventos: K.publico.eventos.map(e => ({ ...e, quienes: e.quienes && e.quienes.flatMap(deId) })) }, FPS);
  // 3. las capas, en su orden. «a» de una mirada puede ser el id de otro: se busca la aparición de ese momento
  const M = prin ? (K.miradas || []).flatMap(e => { const ap = typeof e.a === 'string' && !/^(camara|libre)$/.test(e.a) ? (L.filter(a => a.id === e.a && a.n0 / FPS <= e.t + .1).pop() || L.find(a => a.id === e.a) || {}).clave || null : e.a; const w = L.filter(a => (Array.isArray(e.quien) ? e.quien : [e.quien]).includes(a.id) && a.n0 / FPS <= e.t + .1 && (a.n0 + a.C.length) / FPS > e.t).map(a => a.clave); return w.length ? [{ ...e, quien: w, a: ap }] : []; }) : [];
  miradas(F, M, FPS, R); vivir(F, FPS);
  // 4. manos que tocan algo: a su sitio exacto; llegan y se van en 8 fotogramas, hacia el punto que van a tocar (no hacia donde estaba la mano original, que a veces saltaba)
  for (const { C, n0 } of L) for (const s of ['L', 'R']) { const to = C.map((c, i) => !!(c._o[s] && c._o[s].toca) || !!(K.fijo && K.fijo(c, (n0 + i) / FPS, s))); if (!to.some(Boolean)) continue; const P = C.map(c => c.pose[s].d), S = C.map(c => c._o[s] && c._o[s].d);
    C.forEach((c, i) => { let d = 99, m = -1; for (let j = 0; j <= 8 && m < 0; j++) for (const q of [i + j, i - j]) if (to[q] && m < 0) { d = j; m = q; } if (m < 0 || !P[i] || !S[m]) return; const w = 1 - ss(d / 9); c.pose[s] = { ...c.pose[s], d: [r(P[i][0] + (S[m][0] - P[i][0]) * w), r(P[i][1] + (S[m][1] - P[i][1]) * w)] }; });
    // si la propia mano original saltaba tocando dos sitios seguidos, el viaje se reparte
    for (let i = 1; i < C.length; i++) { const A = C[i - 1].pose[s].d, B = C[i].pose[s].d; if (Math.hypot(A[0] - B[0], A[1] - B[1]) < 170) continue; const a = Math.max(0, i - 5), b = Math.min(C.length - 1, i + 3), p = [...C[a].pose[s].d], q = [...C[b].pose[s].d]; for (let j = a + 1; j < b; j++) { const u = ss((j - a) / (b - a)); C[j].pose[s] = { ...C[j].pose[s], d: [r(p[0] + (q[0] - p[0]) * u), r(p[1] + (q[1] - p[1]) * u)] }; } i = b; } }
  // frenteOriginal (89): la mano que sujeta algo va por delante o por detrás de la cabeza justo como en el original (con la maza en alto los brazos pasan por detrás de la cara)
  if (K.frenteOriginal) for (const { C } of L) for (const s of ['L', 'R']) for (const c of C) if (c._o[s] && c._o[s].toca) { c.pose[s] = { ...c.pose[s], ya: 1 }; if (c._o[s].front) c.pose[s].front = 1; else delete c.pose[s].front; }
  // manos que se pierden un instante detrás del cuerpo (menos de 1,3 s): pasan por delante
  for (const { C } of L) for (const s of ['L', 'R']) { const tr = C.map(c => !c.nuca && !c.pose[s].front && !c.pose[s].ya && c.pose[s].d[0] < -20); for (let i = 0; i < C.length; i++) { if (!tr[i]) continue; let j = i; while (tr[j + 1]) j++; if (j - i < 40) for (let k = Math.max(0, i - 3); k <= Math.min(C.length - 1, j + 3); k++) C[k].pose[s] = { ...C[k].pose[s], front: 1 }; i = j; } }
  if (prin) { golpes(F, (K.golpes || []).map(e => ({ ...e, quien: abre(e.quien), menos: e.menos && e.menos.flatMap(deId) })), FPS); const S = (K.sucio || []); F.forEach((f, n) => { for (const c of f.chars || []) { if (!c.pose) continue; const id = c._id || c.who; let q = 0; for (const e of S) if ((e.quien === '*' || e.quien === id) && n / FPS >= e.t) q += Math.max(0, e.a - q) * ss((n / FPS - e.t) / (e.en ?? .15)); if (q > 0) c.suciedad = r(q, 3); } }); }
  codos(F, FPS); for (const { C } of L) C[0].nueva = 1;   // primer fotograma de cada aparición: ahí es normal que cambie todo (tirones.js y giros.js lo saben)
  dos.forEach(c => { if (Math.abs(c.foot[1]) > 1e-4) c.dy = r((c.dy || 0) + c.foot[1] - (c.air && c.foot[1] === c.air ? 0 : 0), 4); c.foot = [c.foot[0], c.foot[2]]; });
  F.forEach(f => (f.chars || []).forEach(c => { if ('_id' in c) { if (c._id === undefined) delete c.id; else c.id = c._id; delete c._id; } delete c._o; for (const s of ['L', 'R']) if (c.pose && c.pose[s]) delete c.pose[s].toca; }));
  return L.length; }
const n = capa(F, true); if (F.some(f => f.mir)) capa(F.map(f => f.mir || { chars: [] }), false);
fs.writeFileSync(sal, JSON.stringify(F)); console.log(F.length, 'fotogramas,', n, 'apariciones'); const A = F[0].p ? tapados(F, R) : []; if (A.length) console.log('TAPADOS (compáralo con el original):\n' + A.join('\n'));
