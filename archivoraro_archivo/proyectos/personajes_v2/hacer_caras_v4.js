// Caras nuevas v4 (24-12-2026), mismo método que la v3: montadas SOLO con piezas exactas de las caras aprobadas (caras_calco.js),
// movidas, giradas, escaladas o volteadas. Así tienen el mismo trazo, tamaño y colocación (3/4, rasgos grandes).
// Uso: node hacer_caras_v4.js  → escribe caras_v4.js
const fs = require('fs'), path = require('path');
const src = fs.readFileSync(path.join(__dirname, '../80_canon_curvo/video/caras_calco.js'), 'utf8');
const C = {};
for (const m of src.matchAll(/(?:const CARAS_CALCO = |Object.assign\(CARAS_CALCO, )(\{.*?\})\)?;\s*$/gm)) Object.assign(C, JSON.parse(m[1]));
const pts = p => { const n = p.match(/-?[\d.]+/g).map(Number), o = []; for (let i = 0; i < n.length; i += 2) o.push([n[i], n[i + 1]]); return o; };
// G(cara, índices, {dx,dy,s,rot,fx,fy, at:[x,y]}): transforma el grupo alrededor de su centro; at = centro de destino
function G(f, idx, o = {}) {
  const subs = C[f].split(/(?=M)/).filter(s => s.trim()), P = idx.map(i => pts(subs[i]));
  const all = P.flat(), xs = all.map(p => p[0]), ys = all.map(p => p[1]);
  const cx = (Math.min(...xs) + Math.max(...xs)) / 2, cy = (Math.min(...ys) + Math.max(...ys)) / 2;
  const s = o.s || 1, sx = o.sx || s, sy = o.sy || s, a = (o.rot || 0) * Math.PI / 180, ca = Math.cos(a), sa = Math.sin(a);
  const tx = o.at ? o.at[0] : cx + (o.dx || 0), ty = o.at ? o.at[1] : cy + (o.dy || 0);
  return P.map(q => 'M' + q.map(([x, y]) => {
    let u = (x - cx) * (o.fx ? -1 : 1) * sx, v = (y - cy) * (o.fy ? -1 : 1) * sy;
    return (tx + u * ca - v * sa).toFixed(1) + ',' + (ty + u * sa + v * ca).toFixed(1);
  }).join('L') + 'Z').join('');
}
// boca en D (risa): borde de arriba casi recto y abajo media elipse, con un leve temblor de trazo como las calcadas
function bocaD(cx, top, rx, ry) {
  const q = [];
  for (let i = 0; i <= 20; i++) { const a = Math.PI * i / 20, w = 1 + .03 * Math.sin(i * 2.3);
    q.push([cx + rx * Math.cos(a) * w, top + 4 + ry * Math.sin(a) * w]); }
  q.push([cx - rx * .55, top + 2], [cx, top + 5], [cx + rx * .55, top]);
  return 'M' + q.map(([x, y]) => x.toFixed(1) + ',' + y.toFixed(1)).join('L') + 'Z';
}
// OJO SALTÓN (como los soldados del vídeo de referencia): aro negro grueso + blanco + pupila negra.
// Con evenodd: el círculo de dentro abre el blanco y la pupila vuelve a ser negra. Trazo LISO: el temblor de antes parecía un delineado mal hecho.
function circ(cx, cy, r, seed) {
  const q = []; for (let i = 0; i < 120; i++) { const a = 2 * Math.PI * i / 120, w = 1 + .012 * Math.sin(a * 2 + seed);   // liso: sin abolladuras (el usuario las vio como delineado mal hecho)
    q.push([cx + r * w * Math.cos(a), cy + r * w * Math.sin(a)]); }
  return 'M' + q.map(([x, y]) => x.toFixed(1) + ',' + y.toFixed(1)).join('L') + 'Z';
}
function saltón(cx, cy, r = 58, px = 0, py = 0, pr = .3, seed = 1) {
  r *= 1.45; cx = 622 + (cx - 622) * 1.42; pr *= 1.15;   // grandes y casi pegados, como en la referencia
  return circ(cx, cy, r, seed) + circ(cx, cy, r * .76, seed + 3) + circ(cx + px * r * .35, cy + py * r * .35, r * pr, seed + 5);
}
// MISMOS ojos saltones en todas las caras que los llevan (los de miedo, que son los que le gustan al usuario)
const OJO_I = (px = 0, py = 0) => saltón(558, 820, 64, px, py, .16, 3), OJO_D = (px = 0, py = 0) => saltón(688, 814, 64, px, py, .16, 7);
const DIENTES = [0, 1, 2, 3, 4, 5, 6, 7, 8];
const F = {
  // TRISTE: cejas de pena, ojos cerrados hacia abajo (los ^ de contento al revés) y puchero
  k_triste: [G('k_rabia', [11], { fx: 1, at: [528, 730], s: .9 }), G('k_rabia', [12], { fx: 1, at: [716, 718], s: .9 }),
    G('k_contento', [2], { fy: 1, at: [530, 830], s: .95 }), G('k_contento', [1], { fy: 1, at: [712, 822], s: .95 }),
    G('k_contento', [0], { fy: 1, at: [622, 965], s: 1.15 })],
  // MALVADO: cejas de rabia, ojos de chulo y sonrisa ladeada grande
  k_malvado: [G('k_rabia', [11], { dy: -28 }), G('k_rabia', [12], { dy: -28 }),
    G('k_chulo', [2], { dy: 6 }), G('k_chulo', [1], { dy: 6 }),
    G('k_contento', [0], { at: [640, 968], sx: 1.75, sy: 1.5, rot: -9 })],
  // DOLOR: cejas juntas, ojos apretados en cuña y todos los dientes
  k_dolor: [G('k_rabia', [11], { fx: 1, at: [522, 742], s: .85, rot: -4 }), G('k_rabia', [12], { fx: 1, at: [722, 730], s: .85, rot: 4 }),
    G('k_esfuerzo', [9], { at: [532, 838], rot: 20, s: .92 }), G('k_esfuerzo', [10], { at: [712, 830], rot: -20, s: .92 }),
    G('k_rabia', DIENTES, { at: [622, 970], sx: 1.12, sy: .74 })],
  // ORGULLOSO: cejas altas, ojos cerrados en calma y sonrisa pequeña
  k_orgullo: [G('k_contento', [4], { at: [536, 700] }), G('k_contento', [3], { at: [712, 690] }),
    G('k_contento', [2], { fy: 1, at: [534, 822], s: .92 }), G('k_contento', [1], { fy: 1, at: [712, 814], s: .92 }),
    G('k_chulo', [0], { at: [634, 966], s: 1.2, rot: -6 })],
  // ASCO: una ceja baja y otra subida, un ojo cerrado y boca torcida
  k_asco: [G('k_rabia', [11], { dy: -14 }), G('k_contento', [3], { at: [720, 690] }),
    G('k_esfuerzo', [9], { at: [526, 846], rot: 8, s: .9 }), G('k_chulo', [1], { at: [706, 838] }),
    G('k_contento', [0], { fy: 1, at: [636, 970], sx: 1.25, sy: 1.1, rot: 13 })],
  // ALUCINA: los ojos saltones de siempre y la boca abierta hasta abajo
  k_alucina: [G('k_sorpresa2', [3], { dy: -36, dx: -24 }), G('k_sorpresa2', [4], { dy: -36, dx: 20 }), OJO_I(), OJO_D(),
    G('k_sorpresa2', [0], { at: [622, 1008], sx: 1.5, sy: 1.45 })],
};
const out = {}; for (const k in F) out[k] = F[k].join('');
fs.writeFileSync(path.join(__dirname, 'caras_v4.js'),
  '// caras_v4.js (24-12-2026): k_triste, k_malvado, k_dolor, k_orgullo, k_asco, k_alucina. PROPUESTA. Hechas con hacer_caras_v4.js.\n' +
  '// Cargar después de caras_nuevas.js y ANTES de chars82.js (el parpadeo y el habla se preparan ahí).\n' +
  'Object.assign(CARAS_CALCO, ' + JSON.stringify(out) + ');\n');
console.log(Object.keys(out).join(' '));
