// chars89_2d.js — REPARTO DEL 89 «EL PATO». TODO NUEVO (el usuario, 22-12-2026: «no copies personajes, crea nuevos también»):
// gorros, pelo, ropa, accesorios y siluetas dibujados desde cero. Del motor solo se usan el cuerpo, las caras aprobadas y el sombreado de tela.
// Cabeza: círculo (590,775) r 375 · ojos ≈ (512,848)/(698,848) · boca ≈ (595,1000). Cuerpo: centro x=595, y0=1066.
Object.assign(PAL82, {
  PATO: ['#8d9462', '#7a8152', '#5f6540', '#2c301e', '#aab07e', '#c6cb9c'],
  SARG89: ['#75795a', '#64684b', '#4c5039', '#24271a', '#92967a', '#b0b494'],
  TOPO: ['#7e8a58', '#6d784a', '#535c38', '#262b1a', '#9ca876', '#bac490'],
  LARGO: ['#c9bf9c', '#b5ab88', '#958c6c', '#3e3828', '#ddd5b8', '#efe9d2'],
  SOMBRA: ['#5d7078', '#4d5f67', '#3b4a51', '#1c2529', '#7b8e96', '#9caeb5'],
});
const N89 = (n, f) => [...Array(n)].map((_, i) => f(i)).join('');
const TINTA = (d, w = 8, x = '') => `<path d="${d}" fill="none" stroke="${TKc}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const FORMA = (d, c, w = 10, x = '') => `<path d="${d}" fill="${c}" stroke="${TKc}" stroke-width="${w}" stroke-linejoin="round" ${x}/>`;
// hojita de camuflaje (para gorros y cascos)
const hoja89 = (x, y, r, s, c = '#6f9444') => `<g transform="translate(${x},${y}) rotate(${r}) scale(${s})"><path d="M0,0 C46,-40 50,-120 0,-190 C-50,-120 -46,-40 0,0Z" fill="${c}" stroke="${TKc}" stroke-width="${9 / s}" stroke-linejoin="round"/><path d="M0,-8 L0,-160 M0,-50 L22,-82 M0,-50 L-22,-82 M0,-92 L20,-122 M0,-92 L-20,-122" stroke="#b7c878" stroke-width="7" fill="none" stroke-linecap="round"/></g>`;
// ---------- ROPA ----------
// EL PATO: camiseta clara, chaleco abierto con bolsillos y una canana cruzada llena de CARTUCHOS ROJOS de escopeta; pañuelo amarillo al cuello
ROPA.pato89 = (P, y0, y1) => { const c = PAL82.PATO, W = P.wt, by = y0 + P.h * .66;
  let s = `<rect x="100" y="${y0 - 40}" width="1000" height="${P.h + 300}" fill="#e3dac0"/><rect x="100" y="${by}" width="1000" height="600" fill="${c[2]}"/>${TINTA(`M595,${by + 60} L595,${y1 + 40}`, 7, 'opacity=".6"')}`;
  s += [-1, 1].map(k => FORMA(`M${595 + k * 70},${y0 - 20} L${595 + k * (W + 60)},${y0 - 20} L${595 + k * (W + 80)},${by + 26} L${595 + k * 92},${by + 26} C${595 + k * 120},${y0 + 330} ${595 + k * 110},${y0 + 160} ${595 + k * 70},${y0 - 20}Z`, c[0], 9)
    + FORMA(`M${595 + k * (W * .42)},${by - 170} l${k * W * .5},0 l0,130 l${-k * W * .5},0Z`, c[1], 7) + FORMA(`M${595 + k * (W * .4)},${by - 176} l${k * W * .54},0 l${-k * 8},44 l${-k * (W * .54 - 16)},0Z`, c[4], 6)).join('');
  s += `<rect x="100" y="${by}" width="1000" height="54" fill="#6a4c30" stroke="${TKc}" stroke-width="8"/>` + FORMA(`M555,${by - 6} h80 v66 h-80Z`, '#c2a656', 7);
  // canana cruzada con cartuchos
  const a = [595 - W * .86, y0 + 40], b = [595 + P.wm * .82, by - 10], an = Math.atan2(b[1] - a[1], b[0] - a[0]) * 180 / Math.PI;
  s += `<path d="M${a} L${b}" stroke="${TKc}" stroke-width="88"/><path d="M${a} L${b}" stroke="#7a5636" stroke-width="70"/>` + N89(7, i => { const u = (i + .6) / 7.2, x = a[0] + (b[0] - a[0]) * u, y = a[1] + (b[1] - a[1]) * u; return `<g transform="translate(${x},${y}) rotate(${an})"><rect x="-21" y="-54" width="42" height="80" rx="9" fill="#b5432f" stroke="${TKc}" stroke-width="7"/><rect x="-21" y="12" width="42" height="26" rx="5" fill="#d3ab4c" stroke="${TKc}" stroke-width="6"/><path d="M-9,-44 l0,46" stroke="#e58a70" stroke-width="7" stroke-linecap="round"/></g>`; });
  // pañuelo
  s += FORMA(`M${595 - 170},${y0 - 16} Q595,${y0 + 96} ${595 + 170},${y0 - 16} L${595 + 150},${y0 + 60} Q595,${y0 + 168} ${595 - 150},${y0 + 60}Z`, '#d9b04a', 9) + FORMA(`M${595 - 20},${y0 + 110} l-66,120 l62,-22 l34,46 l26,-134Z`, '#cda23e', 8);
  return s + _pliegues(P, y0, y1, by, c[3]) + _vol(P, y0, y1, c); };
// SARGENTO: camisa remangada abierta en el pecho, tres galones enormes amarillos en el hombro, silbato colgado y placas
ROPA.sarg89 = (P, y0, y1) => { const c = PAL82.SARG89, W = P.wt, by = y0 + P.h * .68;
  let s = `<rect x="80" y="${y0 - 40}" width="1040" height="${P.h + 300}" fill="${c[0]}"/><rect x="80" y="${by}" width="1040" height="600" fill="${c[1]}"/>`;
  s += FORMA(`M${595 - 130},${y0 - 20} L595,${y0 + 250} L${595 + 130},${y0 - 20}Z`, '#d9cfb0', 8) + [-1, 1].map(k => FORMA(`M${595 + k * 120},${y0 - 20} L${595 + k * 230},${y0 + 60} L${595 + k * 118},${y0 + 190} L${595 + k * 4},${y0 + 252}Z`, c[4], 8)).join('');
  s += TINTA(`M595,${y0 + 250} L595,${by}`, 7) + N89(3, i => `<circle cx="595" cy="${y0 + 310 + i * 84}" r="12" fill="#c9bf9a" stroke="${TKc}" stroke-width="5"/>`);
  s += [-1, 1].map(k => FORMA(`M${595 + k * W * .24},${y0 + 270} h${k * W * .5} v120 l${-k * W * .25},26 l${-k * W * .25},-26Z`, c[1], 7) + FORMA(`M${595 + k * W * .22},${y0 + 262} h${k * W * .54} v40 l${-k * W * .27},24 l${-k * W * .27},-24Z`, c[4], 6)).join('');
  // galones
  s += `<g transform="translate(${595 - W * .72},${y0 + 120}) rotate(-7)">${[0, 1, 2].map(i => `<path d="M-62,${i * 38} L0,${-34 + i * 38} L62,${i * 38}" fill="none" stroke="${TKc}" stroke-width="34" stroke-linejoin="round"/><path d="M-62,${i * 38} L0,${-34 + i * 38} L62,${i * 38}" fill="none" stroke="#d9b04a" stroke-width="20" stroke-linejoin="round"/>`).join('')}</g>`;
  // silbato con cordón
  s += TINTA(`M${595 - 100},${y0 + 10} Q${595 - 60},${y0 + 300} ${595 + 60},${y0 + 330}`, 14) + `<path d="M${595 - 100},${y0 + 10} Q${595 - 60},${y0 + 300} ${595 + 60},${y0 + 330}" fill="none" stroke="#a63f2c" stroke-width="7"/><g transform="translate(${595 + 84},${y0 + 346})"><circle r="38" fill="#b9bdc0" stroke="${TKc}" stroke-width="8"/><rect x="-6" y="-38" width="78" height="30" rx="6" fill="#d4d8da" stroke="${TKc}" stroke-width="7"/><circle cx="-4" cy="2" r="11" fill="#26231f"/></g>`;
  s += `<rect x="80" y="${by}" width="1040" height="64" fill="#33302a" stroke="${TKc}" stroke-width="8"/>` + FORMA(`M545,${by - 8} h100 v80 h-100Z`, '#b9bdc0', 8) + TINTA(`M568,${by + 32} h54`, 9);
  return s + _pliegues(P, y0, y1, by, c[3]) + _vol(P, y0, y1, c); };
// EL TOPO (nuestro, redondo): poncho de camuflaje de una pieza con pico, manchas grandes y ribete
ROPA.poncho89 = (P, y0, y1) => { const c = PAL82.TOPO, by = y0 + P.h * .78; const M = [[-190, 150, 90, 50, 20], [120, 90, 110, 56, -15], [-60, 330, 130, 62, 10], [210, 320, 80, 60, 40], [-230, 420, 90, 58, -20], [60, 500, 120, 50, 0], [260, 520, 70, 44, 20]];
  return `<rect x="80" y="${y0 - 40}" width="1040" height="${P.h + 300}" fill="${c[0]}"/>${M.map(([x, y, a, b, r], i) => `<ellipse cx="${595 + x}" cy="${y0 + y}" rx="${a}" ry="${b}" transform="rotate(${r},${595 + x},${y0 + y})" fill="${['#5b6a3c', '#a3976a', '#6b5a3c'][i % 3]}"/>`).join('')}
  <rect x="80" y="${by}" width="1040" height="500" fill="#4c4a36"/>` + FORMA(`M100,${by - 30} Q595,${by + 90} 1090,${by - 30} L1090,${by + 6} Q595,${by + 126} 100,${by + 6}Z`, c[2], 8)
   + FORMA(`M${595 - 190},${y0 - 24} Q595,${y0 + 130} ${595 + 190},${y0 - 24} L${595 + 160},${y0 + 60} Q595,${y0 + 190} ${595 - 160},${y0 + 60}Z`, c[1], 9) + TINTA(`M${595 - 26},${y0 + 128} L${595 - 40},${y0 + 270} M${595 + 26},${y0 + 128} L${595 + 46},${y0 + 250}`, 9) + _vol(P, y0, y1, c); };
// EL LARGO (nuestro, altísimo): camiseta de tirantes, placas de identificación, correas de mochila y pantalón con bolsillo lateral
ROPA.largo89 = (P, y0, y1) => { const c = PAL82.LARGO, W = P.wt, by = y0 + P.h * .6;
  return `<rect x="100" y="${y0 - 40}" width="1000" height="${P.h + 300}" fill="${c[0]}"/>` + FORMA(`M${595 - W * .5},${y0 - 40} Q595,${y0 + 190} ${595 + W * .5},${y0 - 40}Z`, '#f1dfc2', 8) + [-1, 1].map(k => `<path d="M${595 + k * W * .72},${y0 - 10} C${595 + k * W * .5},${y0 + 160} ${595 + k * W * .62},${y0 + 300} ${595 + k * W * .95},${y0 + 400}" fill="none" stroke="${TKc}" stroke-width="60"/><path d="M${595 + k * W * .72},${y0 - 10} C${595 + k * W * .5},${y0 + 160} ${595 + k * W * .62},${y0 + 300} ${595 + k * W * .95},${y0 + 400}" fill="none" stroke="#6e7448" stroke-width="44"/>`).join('')
   + TINTA(`M${595 - 74},${y0 + 10} Q595,${y0 + 260} ${595 + 74},${y0 + 10}`, 7) + `<g transform="translate(588,${y0 + 170}) rotate(12)"><rect x="-22" y="0" width="44" height="74" rx="16" fill="#c4c8ca" stroke="${TKc}" stroke-width="7"/><path d="M-9,26 h18 M-9,42 h18" stroke="#6d7276" stroke-width="5"/></g><g transform="translate(606,${y0 + 168}) rotate(-14)"><rect x="-22" y="0" width="44" height="74" rx="16" fill="#dcdfe0" stroke="${TKc}" stroke-width="7"/></g>`
   + `<rect x="100" y="${by}" width="1000" height="600" fill="#6e7448"/><rect x="100" y="${by}" width="1000" height="48" fill="#4c4a36" stroke="${TKc}" stroke-width="7"/>` + FORMA(`M${595 + 34},${by + 110} h${W * .7} v110 h${-W * .7}Z`, '#7f8656', 7) + TINTA(`M595,${by + 50} L595,${y1 + 40}`, 7, 'opacity=".6"') + _pliegues(P, y0, y1, by, c[3]) + _vol(P, y0, y1, c); };
// ENEMIGO: guerrera pizarra cerrada con cuello alto, cremallera, pañuelo color teja al cuello, bandolera de tela enrollada, bolsillos y manchas de barro
ROPA.sombra89 = (P, y0, y1) => { const c = PAL82.SOMBRA, W = P.wt, by = y0 + P.h * .64;
  let s = `<rect x="80" y="${y0 - 40}" width="1040" height="${P.h + 300}" fill="${c[0]}"/><rect x="80" y="${by}" width="1040" height="600" fill="${c[2]}"/>`;
  s += TINTA(`M595,${y0 + 60} V${by}`, 15) + `<path d="M595,${y0 + 60} V${by}" stroke="#a9b4b8" stroke-width="6" stroke-dasharray="9 8"/>`;
  s += [-1, 1].map(k => FORMA(`M${595 + k * W * .28},${by - 170} h${k * W * .52} v128 h${-k * W * .52}Z`, c[1], 7) + FORMA(`M${595 + k * W * .26},${by - 176} h${k * W * .56} v36 l${-k * W * .28},24 l${-k * W * .28},-24Z`, c[4], 6)).join('');
  const d = `M${595 - W * .95},${y0 + 90} Q${595 - W * .1},${y0 + 280} ${595 + P.wm * .9},${by - 10}`;
  s += `<path d="${d}" fill="none" stroke="${TKc}" stroke-width="80"/><path d="${d}" fill="none" stroke="#a79a70" stroke-width="62"/><path d="${d}" fill="none" stroke="#6e6444" stroke-width="62" stroke-dasharray="9 56" opacity=".75"/>`;
  s += `<rect x="80" y="${by}" width="1040" height="54" fill="#4a3a28" stroke="${TKc}" stroke-width="8"/>` + FORMA(`M555,${by - 6} h80 v66 h-80Z`, '#9aa4a6', 7);
  s += FORMA(`M${595 - 180},${y0 - 24} Q595,${y0 + 90} ${595 + 180},${y0 - 24} L${595 + 156},${y0 + 56} Q595,${y0 + 168} ${595 - 156},${y0 + 56}Z`, '#a5563a', 9) + FORMA(`M${595 + 30},${y0 + 104} l-34,128 l52,-20 l44,34 l6,-140Z`, '#95492f', 7);
  return s + TINTA(`M595,${by + 60} L595,${y1 + 40}`, 7, 'opacity=".6"') + `<ellipse cx="${595 - W * .5}" cy="${y1 - 40}" rx="80" ry="34" fill="#6b5637" opacity=".7"/><ellipse cx="${595 + W * .5}" cy="${y1 - 90}" rx="50" ry="24" fill="#6b5637" opacity=".6"/>` + _pliegues(P, y0, y1, by, c[3]) + _vol(P, y0, y1, c); };
// BAÑADOR antiguo de rayas (la comparación de la manguera): color según window.__ROPAC
ROPA.banador89 = (P, y0, y1) => { const c = window.__ROPAC, W = P.wt; let s = `<rect x="80" y="${y0 - 40}" width="1040" height="${P.h + 300}" fill="#f1ead8"/>`;
  for (let y = y0 + 30, i = 0; y < y1 + 40; y += 92, i++) s += `<path d="M80,${y} Q595,${y + 44} 1110,${y} L1110,${y + 48} Q595,${y + 92} 80,${y + 48}Z" fill="${c[0]}"/>`;
  return s + FORMA(`M${595 - W * .5},${y0 - 40} Q595,${y0 + 210} ${595 + W * .5},${y0 - 40}Z`, '#fbe9cf', 9) + N89(3, i => `<circle cx="595" cy="${y0 + 190 + i * 90}" r="13" fill="#fff" stroke="${TKc}" stroke-width="5"/>`) + _vol(P, y0, y1, c); };
for (const [k, c] of [['BA1', '#a5563a'], ['BA2', '#4f7a86'], ['BA3', '#c19a3e'], ['BA4', '#6f8c52'], ['BA5', '#8a5a7c']]) PAL82[k] = [c, c, c, '#241c16', c, c];
// ropa de casa del pato: camiseta blanca, peto de jardinero
ROPA.peto89 = (P, y0, y1) => { const W = P.wt, by = y0 + P.h * .3; return `<rect x="80" y="${y0 - 40}" width="1040" height="${P.h + 300}" fill="#efe7d4"/>` + FORMA(`M${595 - W * .62},${by} H${595 + W * .62} L${595 + W * 1.3},${y0 + P.h * .55} V${y1 + 60} H${595 - W * 1.3} V${y0 + P.h * .55}Z`, '#5f7f8f', 9)
   + [-1, 1].map(k => `<path d="M${595 + k * W * .5},${by + 20} L${595 + k * W * .66},${y0 - 20}" stroke="${TKc}" stroke-width="50"/><path d="M${595 + k * W * .5},${by + 20} L${595 + k * W * .66},${y0 - 20}" stroke="#5f7f8f" stroke-width="34"/><circle cx="${595 + k * W * .5}" cy="${by + 26}" r="17" fill="#d3ab4c" stroke="${TKc}" stroke-width="6"/>`).join('') + FORMA(`M${595 - 84},${by + 100} h168 v110 q-84,50 -168,0Z`, '#6f90a0', 8) + TINTA(`M595,${y0 + P.h * .72} V${y1 + 40}`, 7, 'opacity=".6"') + _vol(P, y0, y1, PAL82.PATO); };
// ---------- GORROS, PELO Y CASCOS ----------
// sombrero de selva de ala ancha y blanda (el pato): copa aplastada, cinta con cartuchos-presilla, ala que cae a los lados, insignia del canal y una pluma
function sombreroSelva89(id) { const c = PAL82.PATO; return _hg(id + 'S', c[5], c[0], c[2]) + `<g>${FORMA(`M935,470 C1010,390 1040,300 1012,214 C960,262 912,352 902,452Z`, '#e0b84e', 9)}${TINTA('M920,456 C966,390 996,310 1008,232', 6)}</g>`
  + FORMA(`M70,640 C60,560 220,512 590,508 C960,512 1120,560 1110,640 C1090,700 1010,676 930,634 C820,596 360,596 250,634 C170,676 90,700 70,640Z`, `url(#${id}S)`, 16)
  + FORMA(`M262,560 C236,430 262,300 372,262 C470,238 540,286 590,284 C640,286 712,238 808,262 C918,300 944,430 918,560 C800,532 380,532 262,560Z`, `url(#${id}S)`, 16)
  + TINTA('M420,300 C470,340 540,352 590,340 C640,352 712,340 760,300', 8, 'opacity=".55"') + FORMA(`M258,520 C380,490 800,490 922,520 L926,572 C800,540 380,540 254,572Z`, c[2], 9) + N89(7, i => TINTA(`M${320 + i * 90},${503 - Math.sin(i / 6 * Math.PI) * 8} l0,46`, 7, 'opacity=".7"'))
  + `<g transform="translate(232,214) scale(.6,.55)">${helmetLogo(id)}</g>` + `<path d="M300,420 C310,340 350,300 400,290" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round" opacity=".3"/>` + TINTA('M150,612 C300,560 880,560 1030,612', 6, 'stroke-dasharray="16 12" opacity=".5"'); }
// pelo de cepillo plano y canoso (el sargento, sin gorro): bloque cuadrado, patillas anchas
function cepillo89(id) { return `<defs><linearGradient id="${id}Ce" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b9b5aa"/><stop offset="1" stop-color="#7d7a72"/></linearGradient></defs>`
  + FORMA(`M232,640 C226,560 246,470 268,420 L256,232 L300,268 L330,214 L372,258 L410,206 L452,252 L496,200 L540,248 L590,198 L640,248 L686,200 L728,252 L772,206 L810,258 L850,214 L882,268 L926,232 L912,420 C934,470 954,560 948,640 L900,600 C890,540 868,506 840,496 C700,470 480,470 340,496 C312,506 290,540 280,600Z`, `url(#${id}Ce)`, 15)
  + N89(12, i => TINTA(`M${306 + i * 52},${300 + (i % 2) * 14} l${(i - 5.5) * 1.6},120`, 6, 'opacity=".35"')) + [-1, 1].map(k => FORMA(`M${590 + k * 352},${640} L${590 + k * 372},${790} L${590 + k * 318},${850} L${590 + k * 306},${640}Z`, '#8d8a80', 10)).join(''); }
// casco con red y hojarasca y un naipe metido en la goma (el topo)
function cascoRed89(id) { const c = ['#8b935f', '#6f774a', '#474d30']; const b = 560, P = _cap(b, 34, 26); return _hg(id + 'R', ...c) + hoja89(330, 420, -48, .95) + hoja89(860, 410, 46, .95, '#86a551') + hoja89(470, 330, -16, .9, '#86a551') + hoja89(720, 330, 20, .85)
  + FORMA(P, `url(#${id}R)`, 16) + _clip(id + 'Rc', P, N89(9, i => `<path d="M${120 + i * 110},180 L${380 + i * 110},640 M${1060 - i * 110},180 L${800 - i * 110},640" stroke="#3a3f27" stroke-width="7" opacity=".55"/>`))
  + FORMA(`M190,${b - 34} Q590,${b + 26} 990,${b - 34} L992,${b + 14} Q590,${b + 74} 188,${b + 14}Z`, '#5c6340', 10) + `<g transform="translate(742,452) rotate(14)"><rect x="-52" y="-74" width="104" height="146" rx="12" fill="#f3ecd8" stroke="${TKc}" stroke-width="9"/><path d="M0,-34 C34,-4 40,24 14,28 L20,50 L-20,50 L-14,28 C-40,24 -34,-4 0,-34Z" fill="#221c1a"/></g>` + hoja89(430, 540, -70, .7); }
// melena rizada con cinta anudada a la frente (el largo)
function rizos89(id) { const B = [[300, 470, 96], [262, 590, 84], [390, 372, 104], [510, 318, 104], [640, 312, 106], [766, 354, 104], [866, 450, 98], [916, 578, 84], [250, 700, 62], [932, 690, 62]];
  return B.map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="#4d3424" stroke="${TKc}" stroke-width="15"/>`).join('') + FORMA(`M250,560 C300,380 420,310 590,306 C760,310 880,380 930,560 C800,520 380,520 250,560Z`, '#4d3424', 0) + B.slice(0, 8).map(([x, y, r]) => `<path d="M${x - r * .5},${y} a${r * .5},${r * .5} 0 1 1 ${r * .6},${r * .42}" fill="none" stroke="#7a5740" stroke-width="12" stroke-linecap="round"/>`).join('')
  + FORMA(`M228,560 C400,504 780,504 952,560 L948,640 C780,584 400,584 232,640Z`, '#9c6a3a', 12) + TINTA('M250,600 C400,548 780,548 930,600', 6, 'stroke-dasharray="20 14" opacity=".6"') + FORMA('M944,590 C1020,560 1080,610 1096,690 L1040,680 C1020,640 990,624 948,632Z', '#8a5a30', 10) + FORMA('M944,610 C1000,640 1030,720 1012,800 L966,764 C974,700 960,660 940,640Z', '#9c6a3a', 10); }
// ENEMIGOS: gorra alta de visera corta con ramitas (el jefe)
function gorraAlta89(id) { const c = PAL82.SOMBRA; return hoja89(300, 420, -58, .9) + hoja89(880, 420, 58, .9, '#86a551') + _hg(id + 'A', c[5], c[0], c[2]) + FORMA('M244,580 L286,300 C390,236 790,236 894,300 L936,580 C800,540 380,540 244,580Z', `url(#${id}A)`, 16) + TINTA('M290,340 C400,290 780,290 890,340', 7, 'opacity=".5"') + FORMA('M242,520 C380,480 800,480 938,520 L940,584 C800,544 380,544 240,584Z', '#a5563a', 10)
  + FORMA('M300,560 C420,532 760,532 880,560 C880,640 740,680 590,682 C440,680 300,640 300,560Z', '#2c363b', 12) + `<path d="M380,612 C470,640 700,640 790,612" stroke="#5f7179" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M590,372 l58,40 l-22,66 h-72 l-22,-66Z" fill="#d3ab4c" stroke="${TKc}" stroke-width="8" stroke-linejoin="round"/>`; }
// montaña de hojas (el grande): parece un arbusto con cara
function arbusto89(id) { const L = []; for (let i = 0; i < 9; i++) L.push([190 + i * 100, 610 - Math.sin(i / 8 * Math.PI) * 70, -90 + i * 22.5, 1.25, i % 2]); for (let i = 0; i < 7; i++) L.push([280 + i * 104, 500 - Math.sin(i / 6 * Math.PI) * 80, -66 + i * 22, 1.35, (i + 1) % 2]); for (let i = 0; i < 4; i++) L.push([430 + i * 108, 400, -34 + i * 23, 1.3, i % 2]);
  return FORMA(_cap(600, 20, 10), '#4c6a34', 12) + L.map(([x, y, r, s, k]) => hoja89(x, y, r, s, k ? '#7fa04c' : '#64883f')).join('') + N89(7, i => hoja89(300 + i * 97, 560, 180 + (i - 3) * 14, .5, i % 2 ? '#7fa04c' : '#64883f')); }
// casco enorme tipo cubo que le baja hasta las cejas (el pequeño)
function cubo89(id) { const c = PAL82.SOMBRA; return _hg(id + 'U', '#a3b0a0', '#6f7f74', '#3f4b45') + FORMA('M150,650 C140,420 200,190 590,176 C980,190 1040,420 1030,650 C1080,664 1096,700 1060,716 C900,690 280,690 120,716 C84,700 100,664 150,650Z', `url(#${id}U)`, 17) + TINTA('M150,650 C300,620 880,620 1030,650', 9) + `<path d="M270,470 C280,340 360,270 470,246" stroke="#fff" stroke-width="22" fill="none" stroke-linecap="round" opacity=".3"/>` + FORMA('M700,300 l70,26 l-14,58 l-66,-8Z', '#59675e', 7) + hoja89(470, 330, -30, .8) + N89(3, i => `<circle cx="${300 + i * 290}" cy="${606 - (i === 1 ? 14 : 0)}" r="13" fill="#3a4540" stroke="${TKc}" stroke-width="5"/>`); }
// cabeza rapada con corona de lianas (el del parche)
function corona89(id) { return `<path d="M330,470 C370,430 440,404 500,400" stroke="#fff" stroke-width="18" fill="none" stroke-linecap="round" opacity=".45"/>` + N89(9, i => hoja89(262 + i * 82, 556 - Math.sin(i / 8 * Math.PI) * 34, -64 + i * 16, .72, i % 2 ? '#7fa04c' : '#5f843c')) + `<path d="M232,590 C400,528 780,528 948,590" stroke="${TKc}" stroke-width="40" fill="none"/><path d="M232,590 C400,528 780,528 948,590" stroke="#7a6240" stroke-width="24" fill="none"/>` + N89(8, i => TINTA(`M${280 + i * 88},${572 - Math.sin(i / 7 * Math.PI) * 30} l24,24`, 6)); }
// melena pelirroja larga y despeinada con sombrero de red mosquitera recogida (el alto de la perilla)
function mosquitera89(id) { const c = PAL82.SOMBRA; return FORMA('M196,900 C150,640 220,440 590,420 C960,440 1030,640 984,900 L950,840 L930,900 L894,820 C930,700 900,620 850,580 C700,560 480,560 330,580 C280,620 250,700 286,820 L250,900 L230,840Z', '#a4562c', 14) + N89(4, i => TINTA(`M${232 + i * 14},${620 + i * 20} q-20,90 -8,190 M${948 - i * 14},${620 + i * 20} q20,90 8,190`, 6, 'opacity=".4"'))
  + _hg(id + 'M', '#c6bd98', '#a49a74', '#6d6548') + FORMA('M120,560 C200,500 980,500 1060,560 C1084,610 960,640 590,640 C220,640 96,610 120,560Z', `url(#${id}M)`, 15) + FORMA('M290,548 C290,360 400,262 590,258 C780,262 890,360 890,548 C780,580 400,580 290,548Z', `url(#${id}M)`, 15) + FORMA('M288,500 C400,530 780,530 892,500 L896,556 C780,588 400,588 284,556Z', '#a5563a', 9)
  + FORMA('M150,540 C120,470 250,430 320,460 C300,500 260,560 200,580Z M1030,540 C1060,470 930,430 860,460 C880,500 920,560 980,580Z', '#dfe3d2', 8) + N89(4, i => TINTA(`M${176 + i * 34},${470 + (i % 2) * 6} l-14,84 M${1004 - i * 34},${470 + (i % 2) * 6} l14,84`, 4, 'opacity=".4"')) + `<path d="M350,420 C380,340 450,304 530,298" stroke="#fff" stroke-width="15" fill="none" stroke-linecap="round" opacity=".35"/>`; }
// ---------- CARA: detalles nuevos ----------
const pintura89 = (f, c = '#55713a') => { const g = _g(f), s = lookSh(); return [-1, 1].map(k => { const e = k < 0 ? g.L : g.R; return `<g transform="translate(${e[0] + s + k * 78},${e[1] + 78}) rotate(${-k * 10})"><path d="M-54,0 h108 M-44,30 h92" stroke="${c}" stroke-width="19" stroke-linecap="round" opacity=".9"/></g>`; }).join(''); };
const tirita89 = f => { const g = _g(f), s = lookSh(); return `<g transform="translate(${g.R[0] + s + 92},${g.R[1] + 92}) rotate(-24)"><rect x="-56" y="-20" width="112" height="40" rx="19" fill="#e0b184" stroke="${TKc}" stroke-width="6"/><rect x="-18" y="-20" width="36" height="40" fill="#f0cfa8"/></g>`; };
// palillo entre los dientes y mandíbula con sombra (sargento)
const palillo89 = f => { const g = _g(f), s = lookSh(), x = g.m[0] + s + 50, y = g.m[1] + 22; return `<path d="M${x},${y} l126,-34" stroke="${TKc}" stroke-width="17" stroke-linecap="round"/><path d="M${x},${y} l126,-34" stroke="#e2c48a" stroke-width="8" stroke-linecap="round"/>`; };
const cejas89 = f => ''; 
const bigotito89 = f => { const g = _g(f), s = lookSh(), x = g.m[0] + s, y = Math.min(g.m[1], 1010) - 26; return [-1, 1].map(k => FORMA(`M${x + k * 8},${y - 8} C${x + k * 50},${y - 26} ${x + k * 96},${y - 16} ${x + k * 128},${y + 10} C${x + k * 90},${y + 8} ${x + k * 44},${y + 10} ${x + k * 8},${y + 8}Z`, '#241c1a', 5)).join(''); };
const parche89 = f => { const g = _g(f), s = lookSh(); return TINTA(`M${240},${g.L[1] - 130} L${940},${g.L[1] - 60}`, 15) + FORMA(`M${g.L[0] + s - 82},${g.L[1] - 74} h160 q10,120 -80,134 q-90,-14 -80,-134Z`, '#26221f', 9) + `<path d="M${g.L[0] + s - 44},${g.L[1] - 42} q40,-16 70,-4" stroke="#6a625a" stroke-width="10" fill="none" stroke-linecap="round"/>`; };
const perilla89 = f => { const g = _g(f), s = lookSh() * .7, x = 592 + s; return FORMA(`M${x - 56},1100 C${x - 30},1078 ${x + 30},1078 ${x + 56},1100 C${x + 46},1170 ${x + 14},1220 ${x},1250 C${x - 14},1220 ${x - 46},1170 ${x - 56},1100Z`, '#a4562c', 9) + TINTA(`M${x - 14},1110 L${x - 4},1206 M${x + 16},1110 L${x + 4},1206`, 5, 'opacity=".5"'); };
const lunar89 = f => { const g = _g(f), s = lookSh(); return [[-60, 60], [-96, 82], [-52, 96], [62, 60], [98, 82], [54, 96]].map(([a, b]) => `<circle cx="${(a < 0 ? g.L[0] : g.R[0]) + a * .5 + s}" cy="${g.L[1] + b}" r="9" fill="#b98457"/>`).join(''); };
const up89 = (dy, s) => `<g transform="translate(0,${dy})">${s}</g>`;
// ---------- REPARTO ----------
const E89 = { ropa: 'sombra89', pal: 'SOMBRA', sleeve: '#5d7078' };
Object.assign(CAST82, {
  pt: { tipo: 'normal', ropa: 'pato89', pal: 'PATO', H: 1.74, medidas: { wt: 236, wm: 232, wb: 214, h: 740, pierna: 610 }, sleeve: '#e3dac0', hat: id => up89(-20, sombreroSelva89(id)), faceTop: (id, f) => tirita89(f) },
  sg: { tipo: 'fuerte', ropa: 'sarg89', pal: 'SARG89', H: 1.96, medidas: { wt: 400, wm: 330, wb: 250, h: 860, pierna: 640, lx: 104 }, sleeve: '#75795a', hat: id => cepillo89(id), faceTop: (id, f) => palillo89(f) },
  tp: { tipo: 'gordo', ropa: 'poncho89', pal: 'TOPO', H: 1.60, medidas: { pierna: 470, wb: 380 }, sleeve: '#7e8a58', hat: id => up89(-16, cascoRed89(id)) },
  lg: { tipo: 'flaco', ropa: 'largo89', pal: 'LARGO', H: 2.02, medidas: { wt: 156, wm: 152, wb: 146, h: 800, pierna: 960, lx: 50 }, sleeve: '#f1dfc2', hat: id => rizos89(id), faceTop: (id, f) => lunar89(f) },
  // los cinco de la selva
  v1: { tipo: 'normal', ...E89, H: 1.86, medidas: { wt: 250, wm: 240, wb: 220, h: 800, pierna: 700 }, hat: id => up89(-20, gorraAlta89(id)), faceTop: (id, f) => pintura89(f) + bigotito89(f) },
  v2: { tipo: 'gordo', ...E89, H: 1.90, medidas: { pierna: 540 }, hat: id => up89(-20, arbusto89(id)), faceTop: (id, f) => pintura89(f, '#6b5637') },
  v3: { tipo: 'bajito', ...E89, H: 1.46, medidas: { pierna: 430 }, hat: id => up89(-40, cubo89(id)), faceTop: (id, f) => pintura89(f) },
  v4: { tipo: 'fuerte', ...E89, H: 1.84, medidas: { wt: 330, wm: 290, wb: 240, h: 800, pierna: 640 }, hat: id => corona89(id), faceTop: (id, f) => pintura89(f, '#6b5637') + parche89(f) },
  v5: { tipo: 'flaco', ...E89, H: 1.92, medidas: { wt: 170, wm: 170, wb: 160, h: 820, pierna: 820 }, hat: id => up89(-10, mosquitera89(id)), faceTop: (id, f) => pintura89(f) + perilla89(f) },
});
// los mismos cinco en bañador (jardín) y el pato con peto y el mismo sombrero
[1, 2, 3, 4, 5].forEach(i => { const k = CAST82['v' + i]; CAST82['b' + i] = Object.assign({}, k, { ropa: 'banador89', pal: 'BA' + i }); });
CAST82.pj = Object.assign({}, CAST82.pt, { ropa: 'peto89' });
// ---------- objetos de mano ----------
if (window.ACT && ACT.PROP) {
  // maza de herrero: mango corto y cabeza grande de acero con canto gastado (se orienta con el antebrazo)
  ACT.PROP.maza89 = s => `<g transform="scale(${s})"><rect x="-70" y="-20" width="380" height="40" rx="16" fill="#a5703f" stroke="${TKc}" stroke-width="10"/><path d="M-50,-6 H250" stroke="#c99a66" stroke-width="7" stroke-linecap="round"/>${N89(3, i => `<path d="M${-46 + i * 28},-20 l14,40" stroke="#5a3a20" stroke-width="8"/>`)}<path d="M268,-122 h112 q14,122 0,244 h-112 q-14,-122 0,-244Z" fill="#7b838a" stroke="${TKc}" stroke-width="12"/><path d="M268,-122 h112 l4,40 h-120Z M264,82 h120 l-4,40 h-112Z" fill="#9aa2a8" stroke="${TKc}" stroke-width="7"/><path d="M292,-70 V66" stroke="#c9cfd3" stroke-width="12" stroke-linecap="round" opacity=".8"/></g>`;
  // fusil enemigo: largo, culata clara y correa de tela
  ACT.PROP.fusil89 = s => `<g transform="scale(${s})"><path d="M-300,-20 L-90,-34 L-60,16 L-290,66 C-318,60 -322,-6 -300,-20Z" fill="#a87a48" stroke="${TKc}" stroke-width="10"/><rect x="-92" y="-36" width="430" height="42" rx="12" fill="#a87a48" stroke="${TKc}" stroke-width="10"/><rect x="60" y="-52" width="560" height="20" rx="7" fill="#43484c" stroke="${TKc}" stroke-width="8"/><rect x="-60" y="-66" width="150" height="36" rx="12" fill="#5b6166" stroke="${TKc}" stroke-width="8"/><path d="M-30,2 C-26,40 8,46 16,8" stroke="${TKc}" stroke-width="9" fill="none"/><path d="M-250,50 C-120,150 180,120 300,8" stroke="#8f8462" stroke-width="20" fill="none"/><path d="M596,-52 v-26" stroke="#43484c" stroke-width="13"/></g>`;
}
