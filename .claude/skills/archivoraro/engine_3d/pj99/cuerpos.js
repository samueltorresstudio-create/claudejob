// cuerpos.js (06-12-2026): COMPLEXIONES distintas para los pjT (el usuario: «los cuerpos tienen que variar, no todos de la misma forma»).
// Referencia (@claudeguyo): protagonista rectangular estrecho; capitán en pera; cocinero bola; marineros bajitos en huevo; marinero grande en caja.
// Uso: soldier(o, Object.assign({ id, top: PALETA, hat: () => '' }, cuerpo('gordo', { ropa: 'delantal' })))
// Devuelve sx, sy (brazos), bodyRaw, edgeRaw, legsRaw, legX (largo de piernas) y bodyIn (ropa recortada al cuerpo).
const CUERPOS = {
  //        mitad ancho hombros, barriga, base · alto del cuerpo · largo de piernas · separación piernas
  normal: { wt: 250, wm: 262, wb: 232, h: 760, pierna: 620, lx: 75 },
  gordo:  { wt: 285, wm: 430, wb: 330, h: 880, pierna: 300, lx: 135 },
  flaco:  { wt: 170, wm: 176, wb: 158, h: 840, pierna: 820, lx: 48 },
  bajito: { wt: 225, wm: 268, wb: 222, h: 560, pierna: 280, lx: 72 },
  pera:   { wt: 195, wm: 335, wb: 322, h: 800, pierna: 500, lx: 112 },
  fuerte: { wt: 385, wm: 300, wb: 205, h: 820, pierna: 560, lx: 92 },
};
function cuerpoPath(P, y0 = 1066) {
  const { wt, wm, wb, h } = P, y1 = y0 + h, X = 595;
  return `M${X - wt},${y0 + 70} C${X - wt + 12},${y0 + 8} ${X - wt * .55},${y0} ${X},${y0} C${X + wt * .55},${y0} ${X + wt - 12},${y0 + 8} ${X + wt},${y0 + 70}`
    + ` C${X + wm},${y0 + h * .33} ${X + wm},${y0 + h * .68} ${X + wb},${y0 + h * .9} C${X + wb * .8},${y1} ${X + wb * .4},${y1} ${X},${y1}`
    + ` C${X - wb * .4},${y1} ${X - wb * .8},${y1} ${X - wb},${y0 + h * .9} C${X - wm},${y0 + h * .68} ${X - wm},${y0 + h * .33} ${X - wt},${y0 + 70}Z`;
}
// ropa (todas en coordenadas del cuerpo, se recortan solas a su silueta)
const ROPA = {
  nada: () => '',
  chaleco: (P, y0, y1) => `<path d="M${595 - 70},${y0} L595,${y0 + 260} L${595 + 70},${y0}Z" fill="#f4efe4" stroke="${TK}" stroke-width="7"/><path d="M595,${y0 + 260} L595,${y1}" stroke="${TK}" stroke-width="7" opacity=".6"/>${[0, 1, 2].map(i => `<circle cx="625" cy="${y0 + 330 + i * 120}" r="13" fill="#d8b040" stroke="${TK}" stroke-width="5"/>`).join('')}`,
  rayas: (P, y0, y1) => { let s = ''; for (let y = y0 + 90; y < y1; y += 110) s += `<rect x="200" y="${y}" width="800" height="52" fill="#f4f2ee" opacity=".95"/>`; return s; },
  delantal: (P, y0, y1) => `<path d="M${595 - P.wm * .62},${y0 + P.h * .3} C${595 - P.wm * .7},${y1 - 60} ${595 - 120},${y1 + 20} 595,${y1 + 20} C${595 + 120},${y1 + 20} ${595 + P.wm * .7},${y1 - 60} ${595 + P.wm * .62},${y0 + P.h * .3}Z" fill="#f6f3ec" stroke="${TK}" stroke-width="8"/><path d="M${595 - P.wm * .62},${y0 + P.h * .3} L${595 - P.wt * .55},${y0 + 20} M${595 + P.wm * .62},${y0 + P.h * .3} L${595 + P.wt * .55},${y0 + 20}" stroke="#f6f3ec" stroke-width="22"/><rect x="${595 - 70}" y="${y0 + P.h * .55}" width="140" height="90" rx="12" fill="none" stroke="${TK}" stroke-width="6"/>`,
  capitan: (P, y0, y1) => `<path d="M${595 - 55},${y0} L595,${y0 + 170} L${595 + 55},${y0}Z" fill="#f4efe4"/>${[0, 1, 2, 3].map(i => `<circle cx="${595 - 60}" cy="${y0 + 260 + i * 120}" r="15" fill="#e0b848" stroke="${TK}" stroke-width="5"/><circle cx="${595 + 60}" cy="${y0 + 260 + i * 120}" r="15" fill="#e0b848" stroke="${TK}" stroke-width="5"/>`).join('')}<path d="M${595 - P.wt},${y0 + 60} L${595 - P.wt + 90},${y0 + 40} M${595 + P.wt},${y0 + 60} L${595 + P.wt - 90},${y0 + 40}" stroke="#e0b848" stroke-width="26" stroke-linecap="round"/>`,
  cinturon: (P, y0, y1) => `<rect x="200" y="${y0 + P.h * .62}" width="800" height="62" fill="#3a2414" stroke="${TK}" stroke-width="7"/><rect x="${595 - 40}" y="${y0 + P.h * .62 - 6}" width="80" height="74" rx="8" fill="none" stroke="#d8b040" stroke-width="12"/>`,
  tirantes: (P, y0, y1) => `<path d="M${595 - P.wt * .5},${y0} L${595 - 70},${y1} M${595 + P.wt * .5},${y0} L${595 + 70},${y1}" stroke="#3a2414" stroke-width="34"/><rect x="200" y="${y1 - 170}" width="800" height="300" fill="#3a3a52"/>`,
};
function cuerpo(tipo, op = {}) {
  const P = Object.assign({}, CUERPOS[tipo] || CUERPOS.normal, op.medidas || {}), y0 = 1066, y1 = y0 + P.h;
  const path = cuerpoPath(P, y0), ropa = ROPA[op.ropa || 'nada'];
  return {
    sx: Math.max(.6, P.wt / 295), sy: P.h / 784, bodyRaw: path,
    edgeRaw: `M${595 + Math.max(P.wm, P.wt) - 14},${y0 + P.h * .45} C${595 + P.wm - 10},${y0 + P.h * .7} ${595 + P.wb},${y1 - 40} ${595 + 40},${y1 + 4}`,
    legsRaw: legsAt(595 - P.lx, 595 + P.lx, y1 - 30), legX: P.pierna - (2100 - y1),
    bodyIn: id => ropa(P, y0, y1),
  };
}
