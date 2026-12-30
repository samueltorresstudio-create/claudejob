// Genera 5 caras nuevas COMBINANDO piezas de las caras aprobadas (mismo trazo, mismo estilo).
// Uso: node caras_nuevas.js <caras_calco.js> <salida.js>
const fs = require('fs');
const C = JSON.parse(fs.readFileSync(process.argv[2], 'utf8').match(/const CARAS_CALCO = (\{.*?\});/s)[1]);
const parts = k => C[k].match(/M[^Z]*Z/g).map(p => p.match(/[\d.]+,[\d.]+/g).map(q => q.split(',').map(Number)));
const P = {}; for (const k of ['k_chulo', 'k_contento', 'k_rabia', 'k_sorpresa', 'k_esfuerzo']) P[k] = parts(k);
const bb = ps => { const a = ps.flat(); const xs = a.map(p => p[0]), ys = a.map(p => p[1]); return [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)]; };
const ctr = ps => { const b = bb(ps); return [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2]; };
// transformación de un grupo de piezas alrededor de su centro: escala, volteo, giro y desplazamiento
function T(ps, { sx = 1, sy = 1, rot = 0, dx = 0, dy = 0, at } = {}) {
  const [cx, cy] = at || ctr(ps), a = rot * Math.PI / 180, c = Math.cos(a), s = Math.sin(a);
  return ps.map(p => p.map(([x, y]) => { const u = (x - cx) * sx, v = (y - cy) * sy; return [cx + u * c - v * s + dx, cy + u * s + v * c + dy]; }));
}
const pick = (k, ...i) => i.map(j => P[k][j]);
const str = ps => ps.map(p => 'M' + p.map(([x, y]) => x.toFixed(1) + ',' + y.toFixed(1)).join('L') + 'Z').join(' ');
const N = {};
// cejas de pena: las de rabia volteadas, colocadas por su centro en una altura fija (no tapan los ojos)
const pena = (y, k = 1) => { const L = pick('k_rabia', 11), R = pick('k_rabia', 12), cl = ctr(L), cr = ctr(R);
  return [...T(L, { sy: -1, sx: k, dy: y - cl[1], dx: -6 }), ...T(R, { sy: -1, sx: k, dy: y - cr[1], dx: 6 })]; };
// 1 · PREOCUPADO: cejas de rabia volteadas (/\ de pena), ojos punto de sorpresa, boca de contento al revés (puchero)
N.k_preocupado = [
  ...pena(675),
  ...pick('k_sorpresa', 2, 3),
  ...T(pick('k_contento', 0), { sy: -1, sx: .9, sy: -1.3, dy: 10 })];
// 2 · GUIÑO: ojo izquierdo cerrado ^ de contento, ojo derecho abierto de sorpresa, cejas de contento, sonrisa ladeada de chulo
N.k_guino = [...pick('k_contento', 4, 3, 2), ...pick('k_sorpresa', 3), ...T(pick('k_chulo', 0), { sx: 1.1, dy: -15 })];
// 3 · MIEDO: cejas de pena, ojos punto de sorpresa, dientes apretados de rabia (mueca)
N.k_miedo = [
  ...pena(665, 1.05),
  ...T(pick('k_sorpresa', 2), { sx: 1.1, sy: 1.1 }), ...T(pick('k_sorpresa', 3), { sx: 1.1, sy: 1.1 }),
  ...T(pick('k_rabia', 0, 1, 2, 3, 4, 5, 6, 7, 8), { sx: 1.05, sy: .85, dy: -10 })];
// 4 · DUDOSO: una ceja baja (chulo) y la otra muy subida (contento), párpados caídos de chulo, boca torcida pequeña
N.k_dudoso = [
  ...T(pick('k_chulo', 4), { rot: 6, dy: 10 }), ...T(pick('k_contento', 3), { dy: -10, rot: -8 }),
  ...pick('k_chulo', 1, 2),
  ...T(pick('k_chulo', 0), { sx: -.7, dx: 45 })];
// 5 · CARCAJADA: ojos ^ de contento, cejas subidas, sonrisa de contento abierta y grande (boca en D)
// boca abierta de risa = la boca «O» de sorpresa volteada (cuenco) y más ancha
N.k_carcajada = [...T(pick('k_contento', 4, 3), { dy: -25 }), ...pick('k_contento', 2, 1),
  ...T(pick('k_sorpresa', 0, 1), { sy: -1.15, sx: 1.55, dx: 30, dy: 10 })];
const out = {}; for (const k in N) out[k] = str(N[k]);
fs.writeFileSync(process.argv[3], '// caras_nuevas.js (07-12-2026): 5 caras nuevas hechas con PIEZAS de las caras aprobadas (calco/caras_nuevas.js).\n// k_preocupado, k_guino, k_miedo, k_dudoso, k_carcajada. Cargar DESPUÉS de caras_calco.js.\nObject.assign(CARAS_CALCO, ' + JSON.stringify(out) + ');\n');
console.log(Object.keys(out));
