// 80 · El cañón curvo: soldados (escuadra aliada, verde oliva) y el ametrallador enemigo (gris). Cuerpo = la prenda (BODY_MIL), casco de acero
// asentado en la cabeza (ala a la altura de la frente, lección del sombrero que levita). Sin insignias ni símbolos reales.
const OLIVA = ['#7e7e42', '#6a6a34', '#525228', '#343414', '#a4a466', '#d4d4a0'];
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
  return pjT(Object.assign({ hatC: (def.top || OLIVA).slice(0, 4), gloves: '#f4f0e8', brow: '#1a1416', bigEyes: true, skin: ['#fdfbf6', '#f6f2ea', '#ebe5da', '#d9d1c4'] }, A, def,
    def.bodyRaw ? { bodyPath: def.bodyRaw, bodyEdge: def.edgeRaw, legs: def.legsRaw, bodyIn: def.bodyIn } : { bodyPath: SCP(BODY_MIL, sx, sy), bodyEdge: SCP('M892,1300 C890,1520 860,1760 600,1852', sx, sy), legs: legsAt(595 - lx, 595 + lx, yb), bodyIn: wrap(def.bodyIn) }, o)); }
// protagonista: joven, casco algo ladeado, sin bigote, pecas
function soldado2d(o = {}) {
  return soldier(o, { id: 'so', sx: .82, sy: 1.04, top: OLIVA, freckles: 1, bodyIn: MIL_IN(OLIVA),
    hat: id => `<g transform="rotate(-6,595,600)">${casco(id, OLIVA)}</g>` });
}
// sargento: bigote de morsa, galones en el pecho, casco más oscuro
function sargento2d(o = {}) {
  const C = ['#5e6c3e', '#4c5830', '#3a4424', '#222a12', '#8a9a62', '#b8c48e'];
  return soldier(o, { id: 'sa', sx: 1.16, sy: 1.0, top: C, brow: '#1a1210', bodyIn: MIL_IN(C, [0, 1, 2].map(k => `<path d="M440,${1420 + k * 34} L500,${1390 + k * 34} L560,${1420 + k * 34}" stroke="#e8c860" stroke-width="16" fill="none" stroke-linejoin="round"/>`).join('')),
    mustache: 1, faceTop: id => mustache(id, 'M500,934 C556,922 634,922 690,934 C726,948 756,966 774,988 C778,998 772,1004 762,1004 C700,1002 646,996 595,992 C544,996 490,1002 428,1004 C418,1004 412,998 416,988 C434,966 464,948 500,934Z', '#5a3a26', '#7a5236'), hat: id => `<g transform="translate(0,-22)">${casco(id, C)}</g>` });
}
// escuadra: dos más, con gafas o con barba de varios días
function soldadoB2d(o = {}) { return soldier(o, { id: 'sb', sx: .9, sy: .9, top: OLIVA, bodyIn: MIL_IN(OLIVA), faceTop: () => glasses('#3a2a20', 96), hat: id => casco(id, OLIVA) }); }
// soldados anónimos (los que se asomaron antes; no son de la escuadra protagonista)
function soldadoD2d(o = {}) { return soldier(o, { id: 'sd', sx: .96, sy: .97, top: OLIVA, bodyIn: MIL_IN(OLIVA), hat: id => casco(id, ['#74784a', '#60643a', '#4a4e2c', '#2e3218']) }); }
function soldadoE2d(o = {}) { return soldier(o, { id: 'se', sx: 1.06, sy: .93, top: OLIVA, bodyIn: MIL_IN(OLIVA), hat: id => casco(id, OLIVA) }); }
function soldadoC2d(o = {}) { return soldier(o, { id: 'sc', top: OLIVA, bodyIn: MIL_IN(OLIVA), faceTop: () => `<g opacity=".35">${[...Array(40)].map((_, i) => `<circle cx="${430 + (i * 53) % 340}" cy="${1010 + (i * 29) % 90}" r="6" fill="#2a1c18"/>`).join('')}</g>`, hat: id => casco(id, OLIVA) }); }
// ametrallador enemigo: gris, casco de faldón
function ametrallador2d(o = {}) {
  // cuerpo en forma de HUEVO/PERA (como el de la referencia): estrecho arriba, muy ancho y redondo abajo; botones en el centro y dos bolsillos bajos
  const EGG = SCP('M595,1030 C770,1030 905,1180 960,1390 C1010,1590 985,1760 880,1835 C800,1890 700,1900 595,1900 C490,1900 390,1890 310,1835 C205,1760 180,1590 230,1390 C285,1180 420,1030 595,1030Z', 1.3, 1);
  const inside = id => `${[1230, 1340, 1450, 1560, 1670].map(y => `<circle cx="595" cy="${y}" r="15" fill="#c8ccd4" stroke="${TK}" stroke-width="6"/>`).join('')}
    ${[-1, 1].map(sd => `<path d="M${595 + sd * 160},1640 L${595 + sd * 360},1640 L${595 + sd * 350},1770 L${595 + sd * 170},1770Z" fill="${GRIS[1]}" stroke="${TK}" stroke-width="8"/><path d="M${595 + sd * 160},1640 L${595 + sd * 360},1640 L${595 + sd * 355},1690 L${595 + sd * 165},1690Z" fill="${GRIS[2]}" stroke="${TK}" stroke-width="6"/>`).join('')}
    <path d="M380,1200 L520,1200 L520,1280 L380,1280Z M670,1200 L810,1200 L810,1280 L670,1280Z" fill="${GRIS[1]}" stroke="${TK}" stroke-width="7"/>`;
  return soldier(o, { id: 'am', sx: 1.7, sy: 1.0, top: GRIS, bodyRaw: EGG, edgeRaw: SCP('M940,1400 C990,1600 960,1790 600,1890', 1.3, 1), legsRaw: legsAt(480, 710, 1880), bodyIn: inside,
    armL: 'M150,1330 C100,1460 85,1600 80,1720', handL: [80, 1730], armR: 'M1040,1330 C1090,1460 1105,1600 1110,1720', handR: [1110, 1730],
    mustache: 1, faceTop: id => mustache(id, MUST.fino, '#2a2420', '#5a4a40'), hat: id => casco(id, GRIS, true) });
}
// ---------- objetos: fusil (recto → curvo, k = 0..1), espejito con el ametrallador reflejado, casco en un palo (con agujero) ----------
function rifleSVG(k = 0, espejo = 0) {
  const a = 82 * k * Math.PI / 180, R = 150, x0 = 330;                       // el cañón se dobla 82° hacia abajo a partir de x0
  const cx = x0, cy = R, ex = cx + R * Math.sin(a), ey = cy - R * Math.cos(a), tx = ex + 260 * Math.cos(a), ty = ey + 260 * Math.sin(a);
  const barrel = `M120,-8 L${x0},-8 A${R},${R} 0 0 1 ${ex.toFixed(1)},${ey.toFixed(1)} L${tx.toFixed(1)},${ty.toFixed(1)}`;
  let s = `<path d="${barrel}" stroke="${TK}" stroke-width="50" fill="none" stroke-linecap="round"/><path d="${barrel}" stroke="#4e525c" stroke-width="32" fill="none" stroke-linecap="round"/><path d="${barrel}" stroke="#8a8e98" stroke-width="8" fill="none" stroke-linecap="round" transform="translate(0,-8)" opacity=".7"/>
    <path d="M130,-14 L${x0 - 10},-14" stroke="#c4c8d2" stroke-width="6" stroke-linecap="round" opacity=".8"/>
    <path d="M-420,6 C-430,-40 -400,-60 -360,-52 L-80,-30 L150,-30 L150,34 L-60,30 C-160,60 -300,80 -400,64 C-430,58 -428,30 -420,6Z" fill="#9a6230" stroke="${TK}" stroke-width="12" stroke-linejoin="round"/>
    <path d="M-380,-30 L-100,-12" stroke="#c88a50" stroke-width="10" stroke-linecap="round" opacity=".7"/>
    <rect x="-60" y="-52" width="150" height="40" rx="8" fill="#50545e" stroke="${TK}" stroke-width="9"/><path d="M40,-52 L60,-84 L84,-84" stroke="${TK}" stroke-width="12" fill="none" stroke-linecap="round"/>
    <path d="M-40,30 C-40,70 -10,80 10,74" stroke="${TK}" stroke-width="10" fill="none"/>`;
  if (espejo) s += `<path d="M${x0 - 20},-10 L${x0 - 20},-120" stroke="${TK}" stroke-width="12"/><g transform="translate(${x0 - 20},-170)"><circle r="70" fill="#d8dde6" stroke="${TK}" stroke-width="12"/><circle r="54" fill="#a8c4dc" stroke="#6a7080" stroke-width="6"/>
    <circle cx="-4" cy="4" r="18" fill="#8a9098" stroke="${TK}" stroke-width="5"/><rect x="-14" y="56" width="28" height="40" fill="#5a5e68" stroke="${TK}" stroke-width="8"/><path d="M-30,-26 L-8,-40" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".8"/></g>`;
  return s;
}
function cascoPalo(agujero = 0) {
  return `<path d="M0,0 L0,-520" stroke="#7a5030" stroke-width="26" stroke-linecap="round"/><path d="M0,0 L0,-520" stroke="${TK}" stroke-width="38" stroke-linecap="round" opacity=".0"/>
    <g transform="translate(0,-560)"><path d="M-170,40 C-170,-80 -90,-140 0,-140 C90,-140 170,-80 170,40 C200,46 210,62 200,72 C100,90 -100,90 -200,72 C-210,62 -200,46 -170,40Z" fill="#64743e" stroke="${TK}" stroke-width="13"/>
    <path d="M-110,-70 C-70,-110 -20,-120 30,-118" stroke="#d4e0a8" stroke-width="14" fill="none" opacity=".5" stroke-linecap="round"/>
    ${agujero ? balaHole(30, -40, 22, .3) + balaHole(-70, -10, 17, 1.1, 0) : ''}</g>`;
}
if (window.ACT && ACT.PROP) {
  for (let i = 0; i <= 10; i++) ACT.PROP['rifle' + i] = s => `<g transform="scale(${s})">${rifleSVG(i / 10)}</g>`;
  ACT.PROP.rifle = ACT.PROP.rifle0; ACT.PROP.rifleCurvo = s => `<g transform="scale(${s})">${rifleSVG(1, 1)}</g>`;
  ACT.PROP.cascoPalo = s => `<g transform="scale(${s})">${cascoPalo(0)}</g>`; ACT.PROP.cascoPaloAgujero = s => `<g transform="scale(${s})">${cascoPalo(1)}</g>`;
}
// ---------- extras de la copia de la referencia: taza con vaho, sombrero de paja, fusil con espejo más parecido ----------
if (window.ACT && ACT.PROP) {
  ACT.PROP.mug = s => `<g transform="scale(${s})"><rect x="-55" y="-70" width="110" height="120" rx="14" fill="#f4f2ea" stroke="${TK}" stroke-width="12"/><path d="M55,-40 C110,-40 110,30 55,30" stroke="${TK}" stroke-width="12" fill="none"/><rect x="-42" y="-60" width="84" height="18" fill="#6a3a1a"/></g>`;
  for (let i = 0; i <= 10; i++) ACT.PROP['rifleE' + i] = s => `<g transform="scale(${s})">${rifleSVG(i / 10, 1)}</g>`;
}
const STRAW = id => `<path d="M120,600 C200,560 990,560 1070,600 C1100,640 1000,660 595,660 C190,660 90,640 120,600Z" fill="#e8c870" stroke="${TK}" stroke-width="14"/><path d="M300,600 C300,420 420,360 595,360 C770,360 890,420 890,600Z" fill="#f0d488" stroke="${TK}" stroke-width="14"/><path d="M300,560 C460,590 730,590 890,560 L890,600 C730,625 460,625 300,600Z" fill="#b8342c" stroke="${TK}" stroke-width="10"/>`;
// civil del jardín (camisa blanca, tirantes) y casco con agujero puesto en la cabeza
function civil2d(o = {}) { const C = ['#f4f2ea', '#e4e0d4', '#c8c2b4', '#8a8478', '#ffffff', '#ffffff'];
  return soldier(o, { id: 'ci', sx: .95, top: C, bodyIn: id => `<path d="M450,1100 L470,1850 M740,1100 L720,1850" stroke="#3a4a7a" stroke-width="26"/>${[1300, 1450, 1600].map(y => `<circle cx="595" cy="${y}" r="12" fill="#c8c2b4" stroke="${TK}" stroke-width="5"/>`).join('')}`, hat: STRAW }); }
// agujero de bala de verdad: chapa rota con pétalos doblados hacia fuera, abolladura y humo
const balaHole = (cx, cy, r, rot = 0, smoke = 1) => { let pet = '', hole = '';
  for (let i = 0; i < 7; i++) { const a = rot + i * 2 * Math.PI / 7, a1 = a - .4, a2 = a + .4, L = r * (1.7 + (i % 3) * .2);
    pet += `<path d="M${(cx + Math.cos(a1) * r * .8).toFixed(1)},${(cy + Math.sin(a1) * r * .8).toFixed(1)} L${(cx + Math.cos(a) * L).toFixed(1)},${(cy + Math.sin(a) * L).toFixed(1)} L${(cx + Math.cos(a2) * r * .8).toFixed(1)},${(cy + Math.sin(a2) * r * .8).toFixed(1)}Z" fill="${i % 2 ? '#9aaa68' : '#c2d08e'}" stroke="${TK}" stroke-width="4" stroke-linejoin="round"/>`;
    hole += `${i ? 'L' : 'M'}${(cx + Math.cos(a) * r * (i % 2 ? .78 : 1)).toFixed(1)},${(cy + Math.sin(a) * r * (i % 2 ? .78 : 1)).toFixed(1)} `; }
  return `<ellipse cx="${cx}" cy="${cy + 4}" rx="${r * 2.1}" ry="${r * 1.8}" fill="#3a4424" opacity=".35"/>` + pet + `<path d="${hole}Z" fill="#0c0a08" stroke="${TK}" stroke-width="7"/><path d="M${cx - r * .5},${cy - r * .55} q${r * .4},-${r * .25} ${r * .9},0" stroke="#e8e0c0" stroke-width="5" fill="none" opacity=".8"/>` +
    (smoke ? `<path d="M${cx},${cy - r} c-36,-60 40,-100 0,-180 c-26,-40 24,-70 4,-110" stroke="#ecebe6" stroke-width="18" fill="none" opacity=".6" stroke-linecap="round"/>` : ''); };
const cascoAgujero = id => casco(id, OLIVA) + balaHole(450, 480, 34, .3) + balaHole(760, 420, 28, 1.1);
// la ametralladora vista desde detrás (punto de vista del ametrallador)
const mgRear = (x, y, s) => `<g transform="translate(${x},${y}) scale(${s})"><path d="M-60,-40 L60,-40 L80,600 L-80,600Z" fill="#4a4e58" stroke="${TK}" stroke-width="16"/><rect x="-150" y="80" width="300" height="200" rx="30" fill="#5a5e68" stroke="${TK}" stroke-width="16"/>
  <circle cx="0" cy="-90" r="80" fill="none" stroke="${TK}" stroke-width="34"/><circle cx="0" cy="-90" r="80" fill="none" stroke="#6a6e78" stroke-width="16"/><path d="M0,-170 L0,-40" stroke="${TK}" stroke-width="14"/>
  <path d="M-150,200 C-300,220 -380,320 -420,520" stroke="#b8942c" stroke-width="60" fill="none" stroke-dasharray="26 10"/><path d="M-120,600 L-300,900 M120,600 L300,900" stroke="${TK}" stroke-width="30"/></g>`;
// el ametrallador visto de espaldas (para el plano por encima del hombro): nuca, casco de faldón y cuerpo gris, sin cara
function ametralladorBack2d(o = {}) { const id = o.id || 'amb', sx = 1.45, sy = 1.02, body = SCP(BODY_MIL, sx, sy);
  const svg = `<defs><radialGradient id="${id}Bd" cx=".4" cy=".3" r=".9"><stop offset="0" stop-color="${GRIS[0]}"/><stop offset="1" stop-color="${GRIS[3]}"/></radialGradient><radialGradient id="${id}Hd" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#f4dcc4"/><stop offset="1" stop-color="#c8a888"/></radialGradient></defs>
    <path d="${legsAt(480, 710, 1066 + 774 * sy)}" stroke="${TK}" stroke-width="30" stroke-linecap="round"/><path d="${body}" fill="url(#${id}Bd)" stroke="${TK}" stroke-width="16"/>
    <path d="${SCP('M330,1600 L860,1600 L856,1662 L334,1662Z', sx, sy)}" fill="#3a3430" stroke="${TK}" stroke-width="8"/>
    <circle cx="595" cy="775" r="350" fill="url(#${id}Hd)" stroke="${TK}" stroke-width="16"/><path d="M430,1010 C520,1060 670,1060 760,1010" stroke="#b89878" stroke-width="12" fill="none"/>
    ${casco(id, GRIS, true)}`;
  return pjOutline(id, svg); }
