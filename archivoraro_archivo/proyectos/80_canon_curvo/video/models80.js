// 80 · El cañón curvo: soldados (escuadra aliada, verde oliva) y el ametrallador enemigo (gris). Cuerpo = la prenda (BODY_MIL), casco de acero
// asentado en la cabeza (ala a la altura de la frente, lección del sombrero que levita). Sin insignias ni símbolos reales.
const OLIVA = ['#7a8a52', '#64743e', '#4c5a2e', '#2e3a1a', '#a4b47a', '#d4e0a8'];
const GRIS = ['#8a9098', '#6e747e', '#545a64', '#343840', '#b4bac4', '#dde2ea'];
function casco(id, c, enemigo) {
  const [c0, c1, c2, c3] = c;
  const dome = enemigo
    ? 'M196,640 C170,420 330,300 595,296 C860,300 1020,420 994,640 C1010,700 1020,760 990,800 L930,760 C900,700 880,660 860,640 L330,640 C310,660 290,700 260,760 L200,800 C170,760 180,700 196,640Z'
    : 'M170,600 C170,400 330,290 595,288 C860,290 1020,400 1020,600 C1060,610 1080,640 1060,660 C900,690 290,690 130,660 C110,640 130,610 170,600Z';
  return `<defs><radialGradient id="${id}Cs" cx=".32" cy=".22" r=".9"><stop offset="0" stop-color="${c[4]}"/><stop offset=".35" stop-color="${c0}"/><stop offset=".75" stop-color="${c1}"/><stop offset="1" stop-color="${c3}"/></radialGradient></defs>
    <path d="${dome}" fill="url(#${id}Cs)" stroke="${TK}" stroke-width="16" stroke-linejoin="round"/>
    <path d="M300,420 C380,350 520,322 640,330" stroke="${c[5]}" stroke-width="22" fill="none" stroke-linecap="round" opacity=".55"/>
    ${enemigo ? `<path d="M330,640 L860,640" stroke="${c2}" stroke-width="14"/>` : `<path d="M170,604 C330,628 860,628 1020,604" stroke="${c2}" stroke-width="12" fill="none"/>`}
    ${[-1, 1].map(sd => `<circle cx="${595 + sd * 330}" cy="${enemigo ? 560 : 540}" r="12" fill="${c3}"/>`).join('')}`;
}
// cuerpo-prenda militar con bolsillos, cinturón y correa del fusil cruzada
const MIL_IN = (c, extra = '') => id => `<path d="M380,1240 L520,1240 L520,1350 L380,1350Z M670,1240 L810,1240 L810,1350 L670,1350Z" fill="${c[1]}" stroke="${TK}" stroke-width="8"/>
  <path d="M380,1240 L520,1240 L450,1290Z M670,1240 L810,1240 L740,1290Z" fill="${c[2]}" stroke="${TK}" stroke-width="6"/>
  <path d="M330,1600 L860,1600 L856,1662 L334,1662Z" fill="#4a3a22" stroke="${TK}" stroke-width="8"/><rect x="560" y="1592" width="70" height="78" rx="8" fill="#b8a060" stroke="${TK}" stroke-width="7"/>
  <path d="M800,1110 L420,1600" stroke="#5a4026" stroke-width="40" stroke-linecap="round"/><path d="M800,1110 L420,1600" stroke="#7a5836" stroke-width="10" opacity=".7"/>${extra}`;
const ARMS_MIL = { armL: 'M305,1250 C250,1400 225,1560 220,1720', handL: [220, 1730], armR: 'M885,1250 C940,1400 965,1560 970,1720', handR: [970, 1730] };
// tamaños de cuerpo distintos (el usuario, 01-12-2026): sx = ancho, sy = alto del cuerpo; se escalan cuerpo, brazos, manos, piernas y detalles
const SCP = (d, sx, sy) => d.replace(/(-?[\d.]+),(-?[\d.]+)/g, (m, x, y) => `${(595 + (+x - 595) * sx).toFixed(1)},${(1066 + (+y - 1066) * sy).toFixed(1)}`);
function soldier(o, def) {
  const sx = def.sx || 1, sy = def.sy || 1, yb = 1066 + (1840 - 1066) * sy, wrap = f => f ? (id => `<g transform="translate(595,1066) scale(${sx},${sy}) translate(-595,-1066)">${f(id)}</g>`) : f;
  const A = Object.fromEntries(Object.entries(ARMS_MIL).map(([k, v]) => [k, typeof v === 'string' ? SCP(v, sx, sy) : [595 + (v[0] - 595) * sx, 1066 + (v[1] - 1066) * sy]]));
  const lx = 80 * Math.min(1.5, sx);
  return pjT(Object.assign({ hatC: (def.top || OLIVA).slice(0, 4), gloves: '#f4f0e8', brow: '#2a1c18' }, A, def,
    { bodyPath: SCP(BODY_MIL, sx, sy), bodyEdge: SCP('M892,1300 C890,1520 860,1760 600,1852', sx, sy), legs: legsAt(595 - lx, 595 + lx, yb), bodyIn: wrap(def.bodyIn) }, o)); }
// protagonista: joven, casco algo ladeado, sin bigote, pecas
function soldado2d(o = {}) {
  return soldier(o, { id: 'so', sx: .82, sy: 1.04, top: OLIVA, freckles: 1, bodyIn: MIL_IN(OLIVA),
    hat: id => `<g transform="rotate(-6,595,600)">${casco(id, OLIVA)}</g>` });
}
// sargento: bigote de morsa, galones en el pecho, casco más oscuro
function sargento2d(o = {}) {
  const C = ['#5e6c3e', '#4c5830', '#3a4424', '#222a12', '#8a9a62', '#b8c48e'];
  return soldier(o, { id: 'sa', sx: 1.16, sy: 1.0, top: C, brow: '#1a1210', bodyIn: MIL_IN(C, [0, 1, 2].map(k => `<path d="M440,${1420 + k * 34} L500,${1390 + k * 34} L560,${1420 + k * 34}" stroke="#e8c860" stroke-width="16" fill="none" stroke-linejoin="round"/>`).join('')),
    faceTop: id => mustache(id, MUST.morsa, '#3a2a20', '#6a5040'), hat: id => casco(id, C) });
}
// escuadra: dos más, con gafas o con barba de varios días
function soldadoB2d(o = {}) { return soldier(o, { id: 'sb', sx: .9, sy: .9, top: OLIVA, bodyIn: MIL_IN(OLIVA), faceTop: () => glasses('#3a2a20', 70), hat: id => casco(id, OLIVA) }); }
function soldadoC2d(o = {}) { return soldier(o, { id: 'sc', top: OLIVA, bodyIn: MIL_IN(OLIVA), faceTop: () => `<g opacity=".35">${[...Array(40)].map((_, i) => `<circle cx="${430 + (i * 53) % 340}" cy="${1010 + (i * 29) % 90}" r="6" fill="#2a1c18"/>`).join('')}</g>`, hat: id => casco(id, OLIVA) }); }
// ametrallador enemigo: gris, casco de faldón
function ametrallador2d(o = {}) {
  return soldier(o, { id: 'am', sx: 1.45, sy: 1.02, top: GRIS, bodyIn: MIL_IN(GRIS), faceTop: id => mustache(id, MUST.fino, '#2a2420', '#5a4a40'), hat: id => casco(id, GRIS, true) });
}
// ---------- objetos: fusil (recto → curvo, k = 0..1), espejito con el ametrallador reflejado, casco en un palo (con agujero) ----------
function rifleSVG(k = 0, espejo = 0) {
  const a = 82 * k * Math.PI / 180, R = 150, x0 = 330;                       // el cañón se dobla 82° hacia abajo a partir de x0
  const cx = x0, cy = R, ex = cx + R * Math.sin(a), ey = cy - R * Math.cos(a), tx = ex + 260 * Math.cos(a), ty = ey + 260 * Math.sin(a);
  const barrel = `M120,-8 L${x0},-8 A${R},${R} 0 0 1 ${ex.toFixed(1)},${ey.toFixed(1)} L${tx.toFixed(1)},${ty.toFixed(1)}`;
  let s = `<path d="${barrel}" stroke="${TK}" stroke-width="40" fill="none" stroke-linecap="round"/><path d="${barrel}" stroke="#6a6e78" stroke-width="24" fill="none" stroke-linecap="round"/>
    <path d="M130,-14 L${x0 - 10},-14" stroke="#c4c8d2" stroke-width="6" stroke-linecap="round" opacity=".8"/>
    <path d="M-420,6 C-430,-40 -400,-60 -360,-52 L-80,-30 L150,-30 L150,34 L-60,30 C-160,60 -300,80 -400,64 C-430,58 -428,30 -420,6Z" fill="#9a6230" stroke="${TK}" stroke-width="12" stroke-linejoin="round"/>
    <path d="M-380,-30 L-100,-12" stroke="#c88a50" stroke-width="10" stroke-linecap="round" opacity=".7"/>
    <rect x="-60" y="-52" width="150" height="40" rx="8" fill="#50545e" stroke="${TK}" stroke-width="9"/><path d="M40,-52 L60,-84 L84,-84" stroke="${TK}" stroke-width="12" fill="none" stroke-linecap="round"/>
    <path d="M-40,30 C-40,70 -10,80 10,74" stroke="${TK}" stroke-width="10" fill="none"/>`;
  if (espejo) s += `<path d="M${x0 - 20},-10 L${x0 - 20},-120" stroke="${TK}" stroke-width="12"/><g transform="translate(${x0 - 20},-170)"><circle r="62" fill="#c8d6e4" stroke="${TK}" stroke-width="12"/>
    <circle r="40" fill="#9aa8b8"/><circle cx="-4" cy="4" r="18" fill="#8a9098" stroke="${TK}" stroke-width="5"/><path d="M-30,-26 L-8,-40" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".8"/></g>`;
  return s;
}
function cascoPalo(agujero = 0) {
  return `<path d="M0,0 L0,-520" stroke="#7a5030" stroke-width="26" stroke-linecap="round"/><path d="M0,0 L0,-520" stroke="${TK}" stroke-width="38" stroke-linecap="round" opacity=".0"/>
    <g transform="translate(0,-560)"><path d="M-170,40 C-170,-80 -90,-140 0,-140 C90,-140 170,-80 170,40 C200,46 210,62 200,72 C100,90 -100,90 -200,72 C-210,62 -200,46 -170,40Z" fill="#64743e" stroke="${TK}" stroke-width="13"/>
    <path d="M-110,-70 C-70,-110 -20,-120 30,-118" stroke="#d4e0a8" stroke-width="14" fill="none" opacity=".5" stroke-linecap="round"/>
    ${agujero ? `<circle cx="30" cy="-40" r="24" fill="#120e0c" stroke="#3a3a3a" stroke-width="6"/><circle cx="-60" cy="-10" r="18" fill="#120e0c" stroke="#3a3a3a" stroke-width="5"/>` : ''}</g>`;
}
if (window.ACT && ACT.PROP) {
  for (let i = 0; i <= 10; i++) ACT.PROP['rifle' + i] = s => `<g transform="scale(${s})">${rifleSVG(i / 10)}</g>`;
  ACT.PROP.rifle = ACT.PROP.rifle0; ACT.PROP.rifleCurvo = s => `<g transform="scale(${s})">${rifleSVG(1, 1)}</g>`;
  ACT.PROP.cascoPalo = s => `<g transform="scale(${s})">${cascoPalo(0)}</g>`; ACT.PROP.cascoPaloAgujero = s => `<g transform="scale(${s})">${cascoPalo(1)}</g>`;
}
