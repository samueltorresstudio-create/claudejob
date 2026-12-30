// Caras nuevas v3 (07-12-2026): montadas SOLO con piezas exactas de las caras aprobadas (caras_calco.js),
// movidas, giradas, escaladas o volteadas. Así tienen el mismo trazo, tamaño y colocación (3/4, rasgos grandes).
// Uso: node caras_nuevas3.js  → escribe ../caras_nuevas.js
const fs = require('fs'), path = require('path');
const src = fs.readFileSync(path.join(__dirname, '../../../../../../archivoraro_archivo/proyectos/80_canon_curvo/video/caras_calco.js'), 'utf8');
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
const F = {
  // SORPRESA mejorada: cejas altas y arqueadas de sorpresa2, ojos redondos grandes (abiertos2), boca en O de sorpresa2
  k_sorpresa: [G('k_sorpresa2', [3], { dy: -50, dx: -24 }), G('k_sorpresa2', [4], { dy: -50, dx: 20 }),
    OJO_I(), OJO_D(),
    G('k_sorpresa2', [0], { at: [622, 960], s: 1.08 })],
  // PREOCUPADO: cejas de rabia volteadas (punta de dentro hacia arriba), ojos redondos, sonrisa de contento al revés
  k_preocupado: [G('k_rabia', [11], { fx: 1, at: [535, 735], s: .95 }), G('k_rabia', [12], { fx: 1, at: [705, 722], s: .95 }),
    G('k_chulo', [2], { at: [535, 845], rot: -12, s: .95 }), G('k_chulo', [1], { at: [705, 838], rot: 12, s: .95 }),
    G('k_contento', [0], { fy: 1, at: [622, 975], s: .9 })],
  // GUIÑO: ojo izquierdo ^ de contento, derecho de chulo; ceja izq. de contento, der. alta de sorpresa2; sonrisa grande de chulo2
  k_guino: [G('k_contento', [4], { at: [532, 712] }), G('k_contento', [3], { at: [728, 662] }),
    G('k_contento', [2], { at: [552, 840] }), OJO_D(),
    G('k_chulo2', [0], { at: [622, 968], s: .85, fx: 1 })],
  // MIEDO: cejas de pena muy subidas, ojos redondos pequeños, boca de dientes de rabia más pequeña
  k_miedo: [G('k_rabia', [11], { fx: 1, at: [520, 650], rot: -6, s: .9 }), G('k_rabia', [12], { fx: 1, at: [730, 638], rot: 6, s: .9 }),
    OJO_I(), OJO_D(),
    G('k_rabia', [0, 1, 2, 3, 4, 5, 6, 7, 8], { at: [620, 978], s: .72 })],
  // DUDOSO: ojos de chulo; ceja izq. de chulo bajada, der. alta de sorpresa2; boca de deadpan ladeada
  k_dudoso: [G('k_chulo', [4], { dy: 28, rot: 5 }), G('k_sorpresa2', [4], { at: [710, 688] }),
    G('k_chulo', [2]), G('k_chulo', [1]),
    G('k_deadpan', [0], { at: [650, 972], s: 1.7, rot: -12 })],
  // CARCAJADA: ojos ^ ^ y cejas de contento, boca de rabia volteada (D abierta) sin dientes
  k_carcajada: [G('k_contento', [3], { dy: 30 }), G('k_contento', [4], { dy: 30 }),
    G('k_contento', [1], { dy: 40 }), G('k_contento', [2], { dy: 40 }),
    bocaD(622, 940, 86, 78)],
};
F.k_saltones = [G('k_chulo', [4], { at: [530, 695], s: .85 }), G('k_chulo', [3], { at: [718, 688], s: .85 }),
  OJO_I(), OJO_D(), G('k_sorpresa2', [0], { at: [622, 960], s: .45 })];
// GOTA DE SUDOR (como el soldado que sierra el árbol en el vídeo de referencia): lágrima con la punta arriba,
// azul clarito, contorno negro y brillo; en la sien del lado de fuera, pegada a la ceja y bajo el casco.
// Sale sola en las caras de esfuerzo (CARAS_GOTA). o.sudor:true la pone en cualquier cara, o.sudor:false la quita.
// o.sudorT (0..1): la gota resbala por la sien y se desvanece al final (para animarla en bucle).
const GOTA_JS = `
const CARAS_GOTA = { k_esfuerzo: 1, k_esfuerzo2: 1 };
function gotaSudor(o) {
  const lk = o.look || [0, 0], sh = Math.max(-40, Math.min(40, lk[0] * 1.2)), t = o.sudorT ?? 0;
  const x = 418 + sh, y = 748 + (o.calcoDy ?? 0) + t * 60, op = t < .75 ? 1 : 1 - (t - .75) / .25;
  return '<g opacity="' + op.toFixed(2) + '" transform="translate(' + x.toFixed(1) + ',' + y.toFixed(1) + ') rotate(-8) scale(1.55)">' +
    '<path d="M0,-46C7,-26 24,-10 24,10A24,24 0 1 1 -24,10C-24,-10 -7,-26 0,-46Z" fill="#bfe3f2" stroke="#1a1414" stroke-width="6" stroke-linejoin="round"/>' +
    '<ellipse cx="-9" cy="6" rx="5" ry="9" fill="#fff" opacity=".9"/></g>';
}
(function () { const prev = faceT; faceT = function (f, o, id) {
  const s = prev(f, o, id), on = o.sudor ?? !!CARAS_GOTA[String(f).split('~')[0]];   // las variantes de habla/parpadeo se llaman «cara~n~n»
  return on && CARAS_CALCO[f] ? s + gotaSudor(o) : s; }; })();
`;
const out = {}; for (const k in F) out[k] = F[k].join('');
fs.writeFileSync(path.join(__dirname, '../caras_nuevas.js'),
  '// caras_nuevas.js (07-12-2026): k_sorpresa (mejorada), k_preocupado, k_guino, k_miedo, k_dudoso, k_carcajada.\n' +
  '// Montadas con piezas EXACTAS de las aprobadas (calco/caras_nuevas3.js). Cargar DESPUÉS de caras_calco.js.\n' +
  'Object.assign(CARAS_CALCO, ' + JSON.stringify(out) + ');\n' + GOTA_JS);
console.log(Object.keys(out).join(' '));
