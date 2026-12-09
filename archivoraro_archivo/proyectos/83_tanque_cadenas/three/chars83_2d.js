// chars83_2d.js — REPARTO DEL 83 con los PERSONAJES DE SIEMPRE (pjT: cabeza redonda blanca, cuerpo-prenda, caras de calco, contorno negro)
// pero gente NUEVA: otros tamaños (complexión + altura), otra ropa, otros cascos y detalles. Se carga DESPUÉS de chars82.js (usa brodie, stahl, glasses2, mustache2, PAL82, ROPA).
// El usuario (09-12-2026): «Usa los personajes de siempre pero distintos tamaños, vestimentas etc.»
Object.assign(PAL82, {
  MONO: ['#5e6040', '#4e5034', '#3e4028', '#24261a', '#7e8258', '#a4a880'],     // mono de tanquista, verde aceituna con grasa
  KAKI3: ['#a8986a', '#948458', '#766842', '#463c24', '#cec08e', '#e6dcb4'],    // battledress más claro (soldado de reemplazo, nuevo)
  KAKI4: ['#8c7c4e', '#786a40', '#5e5232', '#362e1c', '#b2a474', '#d6caa0'],
  FELD: ['#6e7462', '#5c6250', '#4a4e40', '#2c2e26', '#949a86', '#c4c8b8'],     // gris campo alemán (verdoso, distinto del gris del 82)
  NEGRO: ['#26262a', '#1c1c20', '#141418', '#0a0a0c', '#46464c', '#6a6a72'],
});
// ---------- ROPA nueva ----------
// mono de tanquista: cremallera, dos bolsillos de pecho, cinturón de lona, manchas de grasa, parche de la división en el hombro
ROPA.mono = (P, y0, y1) => { const c = PAL82.MONO, W = P.wt * .62, by = y0 + P.h * .6;
  return `<path d="M${595 - 90},${y0 - 6} L595,${y0 + 60} L${595 + 90},${y0 - 6}" fill="${c[2]}" stroke="${TKc}" stroke-width="8"/>
  <path d="M595,${y0 + 60} L595,${y1}" stroke="${TKc}" stroke-width="7"/><path d="M603,${y0 + 60} L603,${y1}" stroke="#b8b090" stroke-width="5" stroke-dasharray="10 9"/>
  ${[-1, 1].map(sd => `<rect x="${595 + sd * W * .55 - 62}" y="${y0 + P.h * .18}" width="124" height="110" rx="8" fill="${c[1]}" stroke="${TKc}" stroke-width="8"/>`).join('')}
  <rect x="150" y="${by}" width="900" height="56" fill="#b4a274" stroke="${TKc}" stroke-width="8"/><rect x="${595 - 34}" y="${by - 4}" width="68" height="64" rx="6" fill="#8a8a86" stroke="${TKc}" stroke-width="6"/>
  ${[[470, .32, 46, 26], [700, .78, 60, 30], [540, .86, 34, 20], [760, .44, 28, 18]].map(([x, k, rx, ry]) => `<ellipse cx="${x}" cy="${y0 + P.h * k}" rx="${rx}" ry="${ry}" fill="#1a1810" opacity=".35"/>`).join('')}`; };
// battledress británico (1944): blusa corta, 2 bolsillos de pecho con botón, cinturón de lona claro con cartucheras, correas en Y
ROPA.bd = (P, y0, y1) => { const c = window.__ROPAC || PAL82.KAKI3, W = P.wt * .6, by = y0 + P.h * .62;
  return `<path d="M${595 - 110},${y0 - 8} L595,${y0 + 64} L${595 + 110},${y0 - 8}" fill="${c[2]}" stroke="${TKc}" stroke-width="8"/>
  ${[-1, 1].map(sd => `<rect x="${595 + sd * W * .58 - 64}" y="${y0 + P.h * .2}" width="128" height="112" rx="8" fill="${c[1]}" stroke="${TKc}" stroke-width="8"/><path d="M${595 + sd * W * .58 - 68},${y0 + P.h * .2} L${595 + sd * W * .58 + 68},${y0 + P.h * .2} L${595 + sd * W * .58 + 60},${y0 + P.h * .2 + 40} L${595 + sd * W * .58 - 60},${y0 + P.h * .2 + 40}Z" fill="${c[0]}" stroke="${TKc}" stroke-width="7"/><circle cx="${595 + sd * W * .58}" cy="${y0 + P.h * .2 + 24}" r="10" fill="#3a3020" stroke="${TKc}" stroke-width="4"/>`).join('')}
  ${[-1, 1].map(sd => `<path d="M${595 + sd * W * 1.05},${y0 + 10} L${595 + sd * 120},${by}" stroke="#c8b888" stroke-width="34"/><path d="M${595 + sd * W * 1.05},${y0 + 10} L${595 + sd * 120},${by}" stroke="${TKc}" stroke-width="34" fill="none" opacity=".25" stroke-dasharray="2 40"/>`).join('')}
  <rect x="150" y="${by}" width="900" height="62" fill="#c8b888" stroke="${TKc}" stroke-width="8"/>
  ${[-1, 1].map(sd => `<rect x="${595 + sd * 190 - 70}" y="${by - 50}" width="140" height="120" rx="12" fill="#bcac7c" stroke="${TKc}" stroke-width="8"/>`).join('')}
  <rect x="${595 - 36}" y="${by + 6}" width="72" height="50" rx="6" fill="#a89a6c" stroke="${TKc}" stroke-width="6"/>`; };
// sargento: lo mismo + 3 galones blancos en la manga (lado de la cámara) y silbato colgado
ROPA.bdSarg = (P, y0, y1) => ROPA.bd(P, y0, y1) + [0, 1, 2].map(k => `<path d="M${595 - P.wt * .96},${y0 + 190 + k * 44} L${595 - P.wt * .8},${y0 + 158 + k * 44} L${595 - P.wt * .64},${y0 + 190 + k * 44}" stroke="#f2ead2" stroke-width="18" fill="none" stroke-linejoin="round"/>`).join('')
  + `<path d="M${595 + 60},${y0 + 60} Q${595 + 140},${y0 + 160} ${595 + 150},${y0 + 230}" stroke="#2a2a2a" stroke-width="7" fill="none"/><rect x="${595 + 128}" y="${y0 + 226}" width="46" height="26" rx="10" fill="#b8b8b4" stroke="${TKc}" stroke-width="5"/>`;
// alemán: guerrera M43 gris campo, cuello oscuro, 4 bolsillos, cinturón negro, águila en el pecho
ROPA.feld = (P, y0, y1) => { const c = PAL82.FELD, W = P.wt * .6, by = y0 + P.h * .64;
  return `<path d="M${595 - 120},${y0 - 10} L595,${y0 + 70} L${595 + 120},${y0 - 10}" fill="#2e3628" stroke="${TKc}" stroke-width="8"/>
  ${[[-1, .2], [1, .2], [-1, .76], [1, .76]].map(([sd, k]) => `<rect x="${595 + sd * W * .58 - 62}" y="${y0 + P.h * k - (k > .5 ? 60 : 0)}" width="124" height="${k > .5 ? 130 : 108}" rx="8" fill="${c[1]}" stroke="${TKc}" stroke-width="8"/>`).join('')}
  ${[0, 1, 2, 3, 4].map(i => `<circle cx="595" cy="${y0 + 100 + i * 86}" r="13" fill="#b8bcb0" stroke="${TKc}" stroke-width="5"/>`).join('')}
  <path d="M${595 + W * .58 - 50},${y0 + P.h * .14} l50,-14 l50,14 l-50,-4Z" fill="#c8c8b8" stroke="${TKc}" stroke-width="4"/>
  <rect x="150" y="${by}" width="900" height="60" fill="#18181a" stroke="${TKc}" stroke-width="8"/><rect x="${595 - 40}" y="${by - 6}" width="80" height="72" rx="8" fill="#8a8e86" stroke="${TKc}" stroke-width="7"/>`; };
// oficial alemán: guerrera con cuello verde, galones de hombro plateados, cruz al cuello
ROPA.feldOf = (P, y0, y1) => ROPA.feld(P, y0, y1) + `<path d="M${595 - 26},${y0 + 40} l26,26 l26,-26 l-26,-26Z" fill="#1a1a1a" stroke="#c8c8c0" stroke-width="6"/>`
  + [-1, 1].map(sd => `<rect x="${595 + sd * P.wt * .78 - 40}" y="${y0 + 6}" width="80" height="26" rx="10" fill="#c0c4c0" stroke="${TKc}" stroke-width="5"/>`).join('');
// ---------- CASCOS / GORROS nuevos ----------
// boina negra del Real Cuerpo de Tanques, caída hacia un lado, con insignia y las gafas de tanquista encima
function boina(id) { return `<defs><radialGradient id="${id}Bo" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="#4a4a52"/><stop offset=".5" stop-color="#26262c"/><stop offset="1" stop-color="#121216"/></radialGradient></defs>
  <path d="M215,560 C170,420 330,300 600,300 C860,300 1040,360 1060,470 C1070,530 990,560 900,560 Z" fill="url(#${id}Bo)" stroke="${TKc}" stroke-width="16" stroke-linejoin="round"/>
  <path d="M230,548 C420,590 760,590 930,552" stroke="#3a3a40" stroke-width="34" fill="none" stroke-linecap="round"/><path d="M230,548 C420,590 760,590 930,552" stroke="${TKc}" stroke-width="10" fill="none" opacity=".6"/>
  <path d="M330,430 C420,360 520,340 620,338" stroke="#7a7a84" stroke-width="18" fill="none" stroke-linecap="round" opacity=".5"/>
  <g transform="translate(330,470)"><ellipse rx="46" ry="54" fill="#d8b850" stroke="${TKc}" stroke-width="8"/><path d="M-22,-10 L22,-10 L14,24 L-14,24Z" fill="#a88a30"/></g>
  <g transform="translate(0,-8)"><path d="M380,556 C450,540 520,540 590,556 C660,540 730,540 800,556" stroke="#4a3a26" stroke-width="18" fill="none"/>
   ${[470, 710].map(x => `<ellipse cx="${x}" cy="532" rx="74" ry="52" fill="#5a4a32" stroke="${TKc}" stroke-width="10"/><ellipse cx="${x}" cy="532" rx="52" ry="34" fill="#9cc0c8" stroke="${TKc}" stroke-width="6"/><path d="M${x - 30},${516} L${x - 6},${510}" stroke="#eef8fa" stroke-width="9" stroke-linecap="round"/>`).join('')}</g>`; }
// casco Brodie con RED de camuflaje y tiras de arpillera (1944) — el del 82 iba liso
function brodieRed(id, c) { return brodie(id, c) + `<g opacity=".8">${[...Array(9)].map((_, i) => `<path d="M${300 + i * 72},${560 - Math.sin(i / 8 * Math.PI) * 230} L${330 + i * 66},590" stroke="#2e2a1a" stroke-width="6"/>`).join('')}
  ${[...Array(7)].map((_, i) => `<path d="M${280 + i * 20},${540 - i * 34} C${470},${490 - i * 40} ${710},${490 - i * 40} ${900 - i * 20},${540 - i * 34}" stroke="#2e2a1a" stroke-width="6" fill="none"/>`).join('')}
  ${[[380, 470, '#5a6a2a'], [640, 380, '#7a6a3a'], [820, 500, '#4e5e26'], [500, 420, '#8a7a4a']].map(([x, y, col]) => `<path d="M${x},${y} q30,-14 60,4 q-10,40 -30,64 q-24,-30 -30,-68Z" fill="${col}" stroke="${TKc}" stroke-width="6"/>`).join('')}</g>`; }
// gorra de plato de oficial alemán, con visera negra y águila
const gorraOf = (id) => `<path d="M200,470 C200,360 380,300 600,300 C820,300 1000,360 1000,470 C850,500 350,500 200,470Z" fill="#6e7462" stroke="${TKc}" stroke-width="16"/>
  <path d="M260,470 C360,540 840,540 940,470 L930,540 C800,580 400,580 270,540Z" fill="#2e3628" stroke="${TKc}" stroke-width="14"/>
  <path d="M360,545 C480,640 720,640 840,545 L820,600 C700,670 500,670 380,600Z" fill="#141414" stroke="${TKc}" stroke-width="12"/>
  <path d="M540,400 l60,-22 l60,22 l-60,-8Z" fill="#d0d0c4" stroke="${TKc}" stroke-width="5"/><circle cx="600" cy="500" r="22" fill="#d0d0c4" stroke="${TKc}" stroke-width="5"/>`;
// ---------- detalles de cara nuevos ----------
const pecas = (f) => { const g = calcoGeom(f) || { L: [512, 848], R: [698, 848] }; return `<g transform="translate(${lookSh()},0)" fill="#b06a3a" opacity=".7">${[g.L, g.R].map(([x, y], s) => [...Array(7)].map((_, i) => `<circle cx="${x + (s ? 1 : -1) * (10 + (i * 23) % 70) - 20}" cy="${y + 70 + (i * 17) % 40}" r="9"/>`).join('')).join('')}</g>`; };
const barba3 = (f) => `<g opacity=".32">${[...Array(140)].map((_, i) => { const a = (i * 2.399) % (Math.PI * .9) + Math.PI * .05, r = 230 + (i * 37) % 120; return `<circle cx="${(590 + Math.cos(a) * r * 1.1 + lookSh()).toFixed(0)}" cy="${(775 + Math.sin(a) * r).toFixed(0)}" r="7" fill="#3a2a22"/>`; }).join('')}</g>`;
const monoculo = (f) => { const g = calcoGeom(f) || { R: [698, 848] }; const [x, y] = g.R; return `<g transform="translate(${lookSh()},0)"><circle cx="${x}" cy="${y}" r="70" fill="#e8f4f8" fill-opacity=".18" stroke="#c8b060" stroke-width="12"/><path d="M${x + 50},${y + 50} Q${x + 120},${y + 260} ${x + 60},${y + 420}" stroke="#c8b060" stroke-width="5" fill="none"/></g>`; };
const tirita = () => `<g transform="translate(700,640) rotate(-25)"><rect x="-60" y="-20" width="120" height="40" rx="14" fill="#e8c8a0" stroke="${TKc}" stroke-width="6"/><path d="M-20,-12 L-20,12 M0,-12 L0,12 M20,-12 L20,12" stroke="#b89870" stroke-width="5"/></g>`;
// ---------- objetos de mano nuevos ----------
if (window.ACT && ACT.PROP) {
  ACT.PROP.llave = s => `<g transform="scale(${s})"><rect x="-20" y="-150" width="40" height="230" rx="12" fill="#9a9a96" stroke="${TKc}" stroke-width="10"/><path d="M-60,-150 C-70,-230 70,-230 60,-150 L30,-150 L30,-190 L-30,-190 L-30,-150Z" fill="#9a9a96" stroke="${TKc}" stroke-width="10"/><path d="M-6,-130 L-6,60" stroke="#d8d8d4" stroke-width="8" opacity=".6"/></g>`;
  // bastón blanco del ciego (la comparación del «Verás»): largo, con la punta roja
  ACT.PROP.baston = s => `<g transform="scale(${s}) rotate(${window.__BROT ?? -8})"><rect x="-14" y="-60" width="28" height="780" rx="12" fill="#f4f2ea" stroke="${TKc}" stroke-width="9"/><rect x="-14" y="560" width="28" height="160" rx="10" fill="#c8281e" stroke="${TKc}" stroke-width="9"/></g>`;
  ACT.PROP.prismaticos = s => `<g transform="scale(${s})">${[-46, 46].map(x => `<rect x="${x - 34}" y="-90" width="68" height="150" rx="20" fill="#2a2a28" stroke="${TKc}" stroke-width="10"/><circle cx="${x}" cy="-90" r="30" fill="#5a7a88" stroke="${TKc}" stroke-width="8"/>`).join('')}<rect x="-20" y="-40" width="40" height="40" fill="#1a1a18"/></g>`;
}
// ---------- REPARTO 83 ----------
// H = altura en metros (el 82 usaba 1.6 para todos); medidas = retoques de complexión sobre el tipo base
// gafas negras del ciego (tapan los ojos) y gorra plana de paisano
// ojos de verdad (centro y tamaño) para poner gafas encima: en «sorpresa» el ojo es un círculo grande y calcoGeom lo daba bajo
const _EG = {};
function eyeGeom(f) { if (f === '__m' && typeof CARAS_CALCO !== 'undefined' && CARAS_CALCO.__mf) f = CARAS_CALCO.__mf;
  if (_EG[f]) return _EG[f]; const P = (typeof CARAS_CALCO !== 'undefined' ? CARAS_CALCO : {})[f]; const G = calcoGeom(f);
  if (!P || !G) return { L: [512, 848, 60], R: [698, 848, 60] };
  const B = P.split(/(?=M)/).map(q => { const n = q.match(/-?[\d.]+/g).map(Number), xs = n.filter((_, i) => i % 2 == 0), ys = n.filter((_, i) => i % 2 == 1);
    return [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)]; }).filter(b => (b[2] - b[0]) * (b[3] - b[1]) > 500);
  const one = (pt) => { const b = B.filter(b => pt[0] >= b[0] - 4 && pt[0] <= b[2] + 4 && pt[1] >= b[1] - 4 && pt[1] <= b[3] + 4).sort((a, c) => (a[2] - a[0]) * (a[3] - a[1]) - (c[2] - c[0]) * (c[3] - c[1]))[0];
    if (!b) return [pt[0], pt[1], 60]; const w = b[2] - b[0], h = b[3] - b[1];
    if (h > 80 && h < w * 1.35) return [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2, Math.max(w, h) / 2];   // ojo redondo grande: su centro
    return [pt[0], pt[1] - 8, Math.max(52, Math.min(w, 120) / 2)]; };
  return _EG[f] = { L: one(G.L), R: one(G.R) }; }
function gafas83(f, col, oscuras) { const g = eyeGeom(f), a = g.L, b = g.R, r = Math.max(oscuras ? 88 : 74, a[2] + 26, b[2] + 26), y = (a[1] + b[1]) / 2, ax = a[0], bx = b[0];
  const len = (x) => oscuras ? `<circle cx="${x}" cy="${y}" r="${r}" fill="#121212" stroke="${col}" stroke-width="13"/><ellipse cx="${x - r * .35}" cy="${y - r * .38}" rx="${r * .26}" ry="${r * .14}" fill="#fff" opacity=".35" transform="rotate(-25,${x - r * .35},${y - r * .38})"/>`
    : `<circle cx="${x}" cy="${y}" r="${r}" fill="#dfeef4" fill-opacity=".14" stroke="${col}" stroke-width="12"/><path d="M${x - r * .55},${y - r * .5} A${r * .75},${r * .75} 0 0 1 ${x + r * .2},${y - r * .72}" stroke="#fff" stroke-width="7" fill="none" opacity=".45"/>`;
  return `<g transform="translate(${lookSh()},0)">${len(ax)}${len(bx)}<path d="M${ax + r - 4},${y - 8} Q${(ax + bx) / 2},${y - 34} ${bx - r + 4},${y - 8}" stroke="${col}" stroke-width="12" fill="none"/>
   <path d="M${ax - r},${y - 6} L${ax - r - 70},${y - 22} M${bx + r},${y - 6} L${bx + r + 70},${y - 22}" stroke="${col}" stroke-width="10" stroke-linecap="round"/></g>`; }
const gafasNegras_v1 = (f) => { const g = calcoGeom(f) || { L: [512, 848], R: [698, 848] }; return `<g transform="translate(${lookSh()},0)">${[g.L, g.R].map(([x, y]) => `<ellipse cx="${x}" cy="${y}" rx="88" ry="70" fill="#141414" stroke="${TKc}" stroke-width="12"/><ellipse cx="${x - 28}" cy="${y - 26}" rx="22" ry="12" fill="#ffffff" opacity=".35"/>`).join('')}<path d="M${g.L[0] + 86},${g.L[1] - 10} Q${(g.L[0] + g.R[0]) / 2},${g.L[1] - 40} ${g.R[0] - 86},${g.R[1] - 10}" stroke="${TKc}" stroke-width="14" fill="none"/></g>`; };
const gorraPlana = (id) => `<path d="M230,520 C230,380 420,330 600,330 C800,330 980,390 990,500 C1010,520 1060,540 1040,560 C900,580 380,580 230,560Z" fill="#6a5a48" stroke="${TKc}" stroke-width="16"/><path d="M300,450 C450,400 750,400 900,450" stroke="#4a3e30" stroke-width="10" fill="none"/>`;

// ---------- PAISANO (el ciego del P16): abrigo de calle de los 40, bufanda y sombrero; nada militar ----------
Object.assign(PAL82, { ABRIGO: ['#6a5a4c', '#5a4c40', '#463a30', '#241c16', '#8c7a68', '#b4a08c'] });
ROPA.abrigo = (P, y0, y1) => { const c = PAL82.ABRIGO, W = P.wt * .62;
  return `<path d="M${595 - 150},${y0 - 10} L${595 - 40},${y0 + 210} L595,${y0 + 120} L${595 + 40},${y0 + 210} L${595 + 150},${y0 - 10}" fill="${c[1]}" stroke="${TKc}" stroke-width="9" stroke-linejoin="round"/>
  <path d="M${595 - 120},${y0 - 14} C${595 - 60},${y0 + 40} ${595 + 60},${y0 + 40} ${595 + 120},${y0 - 14} L${595 + 90},${y0 + 60} C${595 + 40},${y0 + 90} ${595 - 40},${y0 + 90} ${595 - 90},${y0 + 60}Z" fill="#8a2a2a" stroke="${TKc}" stroke-width="8"/>
  <path d="M${595 + 60},${y0 + 60} L${595 + 85},${y0 + 230} L${595 + 30},${y0 + 225}Z" fill="#7a2222" stroke="${TKc}" stroke-width="7"/>
  <path d="M595,${y0 + 200} L595,${y1}" stroke="${TKc}" stroke-width="7"/>
  ${[0, 1, 2].map(k => [-1, 1].map(sd => `<circle cx="${595 + sd * 55}" cy="${y0 + 280 + k * 130}" r="15" fill="#2a2018" stroke="${TKc}" stroke-width="4"/>`).join('')).join('')}
  ${[-1, 1].map(sd => `<path d="M${595 + sd * W * .55 - 70},${y0 + P.h * .66} L${595 + sd * W * .55 + 70},${y0 + P.h * .66}" stroke="${TKc}" stroke-width="9" stroke-linecap="round"/>`).join('')}
  <rect x="150" y="${y0 + P.h * .5}" width="900" height="34" fill="${c[2]}" opacity=".9"/>`; };
const sombrero = (id) => `<path d="M170,560 C170,520 300,500 600,500 C900,500 1030,520 1030,560 C1030,600 900,610 600,610 C300,610 170,600 170,560Z" fill="#3a302a" stroke="${TKc}" stroke-width="16"/>
  <path d="M330,540 C320,420 360,320 600,310 C840,320 880,420 870,540Z" fill="#4a3e36" stroke="${TKc}" stroke-width="16"/>
  <path d="M470,330 C540,370 660,370 730,330" stroke="#2a221c" stroke-width="14" fill="none"/>
  <path d="M338,500 C480,520 720,520 862,500 L866,450 C720,470 480,470 334,450Z" fill="#1e1814" stroke="${TKc}" stroke-width="10"/>`;
Object.assign(CAST82, {
  // TANQUISTA (protagonista): flaco y desgarbado, mono de grasa, boina negra con gafas, pecas, tirita en la frente
  tq: { tipo: 'flaco', ropa: 'mono', pal: 'MONO', H: 1.62, medidas: { wt: 185, h: 800 }, hat: id => `<g transform="translate(0,-30) rotate(-6,590,600)">${boina(id)}</g>`,
    faceTop: (id, f) => pecas(f) + tirita() },
  // SARGENTO: un armario (fuerte y más alto), battledress oscuro con galones, casco con red, barba de tres días
  sg: { tipo: 'fuerte', ropa: 'bdSarg', pal: 'KAKI4', H: 1.86, medidas: { wt: 420, wm: 340, h: 860 }, hat: id => `<g transform="translate(0,-80) scale(1.06) translate(-35,0)">${brodieRed(id, PAL82.KAKI4)}</g>`,
    faceTop: (id, f) => barba3(f) },
  // EL DE LA BAYONETA: altísimo y fino, el casco le baila (más grande y torcido), nuez y cara de susto
  by: { tipo: 'flaco', ropa: 'bd', pal: 'KAKI3', H: 1.92, medidas: { wt: 150, wm: 150, wb: 140, h: 900, pierna: 900 }, hat: id => `<g transform="translate(0,-40) rotate(12,590,600) scale(1.12) translate(-60,-10)">${brodie(id, PAL82.KAKI3)}</g>` },
  // SOLDADO GORDITO: bajo y redondo, el casco con red, mofletes
  s1: { tipo: 'gordo', ropa: 'bd', pal: 'KAKI3', H: 1.5, hat: id => `<g transform="translate(0,-70)">${brodieRed(id, PAL82.KAKI3)}</g>` },
  // SOLDADO BAJITO de gafas redondas: forma de pera, mochila
  s2: { tipo: 'pera', ropa: 'bd', pal: 'KAKI4', H: 1.42, hat: id => `<g transform="translate(0,-70) rotate(-5,590,600)">${brodie(id, PAL82.KAKI4)}</g>`, faceTop: (id, f) => gafas83(f, '#2a2018', false) },
  // EL CIEGO de la comparación («Verás»): paisano con gorra plana, gafas negras y bastón blanco
  ci: { tipo: 'normal', ropa: 'abrigo', pal: 'ABRIGO', H: 1.7, hat: id => `<g transform="translate(0,-60)">${sombrero(id)}</g>`, faceTop: (id, f) => gafas83(f, '#1a1a1a', true) },
  // ALEMÁN del café: pera, casco Stahlhelm verdoso, rubio, muy tranquilo
  al: { tipo: 'pera', ropa: 'feld', pal: 'FELD', H: 1.68, hat: id => stahl(id, PAL82.FELD) },
  // OFICIAL ALEMÁN: alto y estirado, gorra de plato, monóculo, bigotito
  of: { tipo: 'normal', ropa: 'feldOf', pal: 'FELD', H: 1.82, medidas: { wt: 220, wm: 210, wb: 190, h: 820, pierna: 700 }, hat: id => `<g transform="translate(0,-40)">${gorraOf(id)}</g>`,
    faceTop: (id, f) => monoculo(f) + mustache2(id, f) },
});

// CARAS: SOLO las aprobadas (lessons.md 82 v2). Nunca k_decidido (sin boca) ni k_chulo2 (rara); k_esfuerzo solo haciendo fuerza.
// Color de piel y de rasgos: los de siempre (no tocar skin ni brow: brow pinta TODA la cara de calco).
const CARAS_OK83 = ['k_chulo', 'k_contento', 'k_rabia', 'k_sorpresa', 'k_esfuerzo'];
