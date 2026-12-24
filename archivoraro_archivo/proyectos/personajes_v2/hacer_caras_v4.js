// hacer_caras_v4.js (24-12-2026, segunda versión) → escribe caras_v4.js.  node hacer_caras_v4.js
// La primera versión (piezas viejas giradas y estiradas) la rechazó el usuario: «Son raras las caras, como mal dibujadas». Bordes a picos, ojos en gancho, bocas torcidas.
// Ahora: PINCEL de trazo liso y puntas redondas con el grosor y el tamaño de las aprobadas, y las piezas buenas (ojos de chulo, cejas de rabia) con el borde ALISADO.
const fs = require('fs'), path = require('path');
const src = fs.readFileSync(path.join(__dirname, '../80_canon_curvo/video/caras_calco.js'), 'utf8'), C = {};
for (const m of src.matchAll(/(?:const CARAS_CALCO = |Object.assign\(CARAS_CALCO, )(\{.*?\})\)?;\s*$/gm)) Object.assign(C, JSON.parse(m[1]));
const D = P => 'M' + P.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join('L') + 'Z';
const CX = 604;
// curva suave por unos puntos
function curva(P, n = 14) { const o = []; for (let i = 0; i < P.length - 1; i++) { const a = P[i - 1] || P[i], b = P[i], c = P[i + 1], d = P[i + 2] || c; for (let k = 0; k < n; k++) { const t = k / n, t2 = t * t, t3 = t2 * t; o.push([0, 1].map(j => .5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t2 + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t3))); } } o.push(P[P.length - 1]); return o; }
// pincel: P = puntos del centro del trazo, W = grosor en cada punto; puntas redondas
function pincel(P, W) { const q = curva(P), N = q.length, w = i => { const u = i / (N - 1) * (W.length - 1), k = Math.min(W.length - 2, Math.floor(u)), f = u - k, e = f * f * (3 - 2 * f); return (W[k] + (W[k + 1] - W[k]) * e) / 2; };
  const T = i => { const a = q[Math.max(0, i - 1)], b = q[Math.min(N - 1, i + 1)], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; return [(b[0] - a[0]) / l, (b[1] - a[1]) / l]; }, A = [], B = [];
  for (let i = 0; i < N; i++) { const [tx, ty] = T(i), r = w(i); A.push([q[i][0] - ty * r, q[i][1] + tx * r]); B.push([q[i][0] + ty * r, q[i][1] - tx * r]); }
  const punta = (c, r, a0) => [...Array(9)].map((_, k) => { const a = a0 - Math.PI * (k + 1) / 10; return [c[0] + r * Math.cos(a), c[1] + r * Math.sin(a)]; }), t0 = T(0), t1 = T(N - 1);
  return D([...A, ...punta(q[N - 1], w(N - 1), Math.atan2(t1[0], -t1[1])), ...B.reverse(), ...punta(q[0], w(0), Math.atan2(-t0[0], t0[1]))]); }
function alisa(P, s) {
  const L = [0]; P.forEach((p, k) => { const q = P[(k + 1) % P.length]; L.push(L[k] + Math.hypot(q[0] - p[0], q[1] - p[1])); }); const N = Math.round(L[P.length] / 2), R = []; let j = 0;
  for (let k = 0; k < N; k++) { const d = L[P.length] * k / N; while (L[j + 1] < d) j++; const p = P[j], q = P[(j + 1) % P.length], u = (d - L[j]) / Math.max(1e-6, L[j + 1] - L[j]); R.push([p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u]); }
  const K = Math.ceil(3 * s), g = [...Array(2 * K + 1)].map((_, k) => Math.exp(-((k - K) ** 2) / (2 * s * s))), sg = g.reduce((a, b) => a + b); return R.map((_, k) => { let a = 0, b = 0; g.forEach((v, h) => { const p = R[(k + h - K + 2 * N) % N]; a += p[0] * v; b += p[1] * v; }); return [a / sg, b / sg]; }); }
// pieza aprobada con el borde alisado; gira y mueve su centro a (x, y)
function limpia(f, i, x, y, o = {}) { const n = C[f].split(/(?=M)/)[i].match(/-?[\d.]+/g).map(Number); let P = []; for (let k = 0; k < n.length; k += 2) P.push([n[k], n[k + 1]]);
  const S = alisa(P, o.liso || 4);
  const xs = S.map(p => p[0]), ys = S.map(p => p[1]), cx = (Math.min(...xs) + Math.max(...xs)) / 2, cy = (Math.min(...ys) + Math.max(...ys)) / 2, a = (o.rot || 0) * Math.PI / 180, e = o.s || 1, fx = o.fx ? -1 : 1;
  return D(S.map(p => { const u = (p[0] - cx) * e * fx, v = (p[1] - cy) * e; return [x + u * Math.cos(a) - v * Math.sin(a), y + u * Math.sin(a) + v * Math.cos(a)]; })); }
const circ = (cx, cy, r) => D([...Array(90)].map((_, i) => [cx + r * Math.cos(i * Math.PI / 45), cy + r * Math.sin(i * Math.PI / 45)]));
const caja = (cx, cy, w, h, r, inc = 0) => { const o = []; for (const [sx, sy, a] of [[1, 1, 0], [-1, 1, 90], [-1, -1, 180], [1, -1, 270]]) for (let k = 0; k <= 5; k++) { const t = (a + k * 18) * Math.PI / 180; o.push([cx + sx * (w / 2 - r) + r * Math.cos(t), cy + sy * (h / 2 - r) + r * Math.sin(t) + inc * (sx * (w / 2 - r) + r * Math.cos(t))]); } return D(o); };
// ---- rasgos ---- (I = izquierda, m = -1; D = derecha, m = 1)
const en = (cx, cy, m, L) => L.map(([x, y]) => [cx + m * x, cy + y]);
const cejaPena = (m, y, k = 1) => pincel(en(CX + m * 92, y, m, [[-58, -24 * k], [-6, -10 * k], [58, 26 * k]]), [38, 36, 22]);          // punta de dentro arriba
const cejaArco = (m, y) => pincel(en(CX + m * 92, y, m, [[-60, 10], [-32, -8], [2, -14], [36, -6], [62, 14]]), [28, 35, 35, 29, 19]);
const ojoRisa = (m, y) => pincel(en(CX + m * 92, y, m, [[-62, 24], [-34, -14], [4, -26], [40, -12], [64, 26]]), [20, 26, 27, 26, 20]);     // ^ redondo
const ojoCerrado = (m, y) => pincel(en(CX + m * 92, y, m, [[-60, -10], [-30, 16], [2, 24], [34, 15], [62, -12]]), [18, 25, 27, 25, 18]);
const ojoApretado = (m, y) => D(alisa(en(CX + m * 92, y, m, [[58, -52], [-46, -12], [-58, 0], [-46, 12], [58, 52], [66, 32], [-4, 0], [66, -32]]), 4.5));     // > <, de una pieza
const saltones = (px = 0, py = 0) => [-1, 1].map(m => { const x = CX + 4 + m * 93, y = 832; return circ(x, y, 90) + circ(x, y, 69) + circ(x + px, y + py, 17); }).join('');
// boca de dientes: contorno de la de rabia (irregular, a mano) y dientes redondeados de anchos distintos
const dientes = (cx, cy, w, h, n) => { const B = [...Array(60)].map((_, k) => { const a = k * Math.PI / 30, c = Math.cos(a), q = Math.sin(a), e = v => Math.sign(v) * Math.abs(v) ** .62, t = 1 + .022 * Math.sin(3 * a + 1) + .016 * Math.sin(5 * a); return [cx + w / 2 * e(c) * t, cy + h / 2 * e(q) * t]; }), o = [D(alisa(B, 3))];
  const W = [...Array(n)].map((_, i) => 1 - .30 * Math.abs((i - (n - 1) / 2) / ((n - 1) / 2)) ** 1.6 + .07 * Math.sin(i * 2.7)), T = W.reduce((a, b) => a + b), util = w - 42; let x = cx - util / 2;
  W.forEach((v, i) => { const a = util * v / T, X = x + a / 2, u = (X - cx) / (w / 2), al = h * .27 * (1 - .30 * u * u); x += a; for (const f of [-1, 1]) o.push(D(alisa([[X - a / 2 + 4, cy + f * 3.5 - 2 * u], [X + a / 2 - 4, cy + f * 3.5 + 2 * u], [X + a / 2 - 5, cy + f * (3.5 + al)], [X - a / 2 + 5, cy + f * (3.5 + al * .96)]], 1.6))); });
  return o.join(''); };
const CEJAS_RABIA = (y = 0) => [limpia('k_rabia', 11, 527, 776 + y), limpia('k_rabia', 12, 684, 754 + y)], OJOS_CHULO = (y, r = 0) => [limpia('k_chulo', 2, CX - 92, y, { rot: r }), limpia('k_chulo', 1, CX + 90, y, { rot: -r })];
const F = {
  k_carcajada: [cejaArco(-1, 712), cejaArco(1, 712), ojoRisa(-1, 822), ojoRisa(1, 822),
    D(curva([[CX - 98, 912], [CX - 60, 903], [CX, 906], [CX + 60, 903], [CX + 98, 912], [CX + 92, 962], [CX + 56, 1012], [CX, 1030], [CX - 56, 1012], [CX - 92, 962], [CX - 98, 912]])), caja(CX, 926, 142, 22, 9)],
  k_triste: [cejaPena(-1, 728), cejaPena(1, 728), ojoCerrado(-1, 822), ojoCerrado(1, 822), pincel([[CX - 50, 992], [CX - 26, 968], [CX, 961], [CX + 26, 968], [CX + 50, 992]], [16, 23, 25, 23, 16])],
  k_preocupado: [cejaPena(-1, 722), cejaPena(1, 722), ...OJOS_CHULO(842, -9), pincel([[CX - 48, 976], [CX - 22, 960], [CX + 2, 968], [CX + 24, 978], [CX + 48, 964]], [16, 22, 23, 22, 16])],
  k_miedo: [cejaPena(-1, 700, .75), cejaPena(1, 700, .75), saltones(), dientes(CX + 4, 992, 128, 82, 4)],
  k_malvado: [...CEJAS_RABIA(-26), ...OJOS_CHULO(850), pincel([[CX - 78, 950], [CX - 44, 978], [CX + 4, 988], [CX + 54, 970], [CX + 88, 928]], [17, 26, 31, 27, 17])],
  k_dolor: [cejaPena(-1, 716), cejaPena(1, 716), ojoApretado(-1, 836), ojoApretado(1, 836), dientes(CX, 980, 164, 96, 5)],
  k_guino: [cejaArco(-1, 742), cejaArco(1, 700), ojoRisa(-1, 838), limpia('k_chulo', 1, CX + 92, 836), pincel([[CX - 52, 952], [CX - 18, 976], [CX + 24, 974], [CX + 70, 936]], [16, 26, 27, 17])],
  k_orgullo: [cejaArco(-1, 706), cejaArco(1, 706), ojoCerrado(-1, 816), ojoCerrado(1, 816), pincel([[CX - 60, 944], [CX - 28, 968], [CX + 4, 974], [CX + 34, 967], [CX + 62, 940]], [16, 25, 27, 25, 16])],
};
const out = {}; for (const k in F) out[k] = F[k].join('');
const lagrima = `
// lágrima de k_triste (mismo dibujo que la gota de sudor); o.lagrima 0..1 la hace caer por la mejilla
(function () { const prev = faceT; faceT = function (f, o, id) { const s = prev(f, o, id); if (String(f).split(/[~#]/)[0] !== 'k_triste' || window.__BIG) return s;   // con bigote grande no se ve
  const lk = o.look || [0, 0], MD = window.__MIRAD || [0, 0], sh = Math.max(-40, Math.min(40, lk[0] * 1.2)) + MD[0], t = o.lagrima ?? window.__LAG ?? 0, op = Math.min(1, .25 + t * 6) * (t < .75 ? 1 : (1 - t) * 4) || (t ? 0 : 1);
  return s + '<g opacity="' + (t ? op : 1).toFixed(2) + '" transform="translate(' + (${CX - 104} + sh).toFixed(1) + ',' + (900 + MD[1] + t * 90).toFixed(1) + ') scale(1.05)"><path d="M0,-46C7,-26 24,-10 24,10A24,24 0 1 1 -24,10C-24,-10 -7,-26 0,-46Z" fill="#bfe3f2" stroke="#1a1414" stroke-width="8" stroke-linejoin="round"/><ellipse cx="-9" cy="6" rx="5" ry="9" fill="#fff" opacity=".9"/></g>'; }; })();
`;
fs.writeFileSync(path.join(__dirname, 'caras_v4.js'), '// caras_v4.js (24-12-2026): ' + Object.keys(out).join(', ') + '. PROPUESTA. Hechas con hacer_caras_v4.js.\n// Cargar después de caras_nuevas.js y ANTES de caras82.js.\nObject.assign(CARAS_CALCO, ' + JSON.stringify(out) + ');\n' + lagrima);
console.log(Object.keys(out).join(' '));
