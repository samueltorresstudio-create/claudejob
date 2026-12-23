// chars91b_2d.js — RESTO DEL REPARTO del 91 (vídeo entero): dos burlones, dos de fondo, toalla, peine gigante, brocha, casco en un palo.
Object.assign(PAL82, {
  MOSTAZA: ['#b98a3e', '#a67a34', '#83602a', '#3c2a12', '#d3a75c', '#ecc98a'],
  TEJA91: ['#9c5f48', '#8a523e', '#6c3f30', '#321a12', '#b97c62', '#d8a088'],
  CAQUI91: ['#a39a70', '#928960', '#746c48', '#363220', '#bdb48c', '#d8d0ac'],
});
// melena rizada enorme (el burlón de «¿me cortas las puntas?»); u = 0 aplastada … 1 de punta; corte: queda un tajo plano arriba
function melena91(id, u = 1, corte = 0) { const C = [], R = (i) => { const x = Math.sin(i * 91.7 + 3) * 4375.5; return x - Math.floor(x); };
  for (let k = 0; k < 13; k++) { const a = Math.PI * (1.04 - 1.08 * k / 12); C.push([590 + Math.cos(a) * 366, 700 - Math.sin(a) * 330, 74 + R(k) * 22]); }
  if (!corte) for (let f = 0; f < 4; f++) for (let k = 0; k < 6 - f; k++) C.push([590 + (k - (5 - f) / 2) * 118 + (R(k + f * 9) - .5) * 30, 420 - (f * 112 + 20) * u + R(k + 30) * 24, 86 - f * 5]);
  const cl = corte ? `<clipPath id="${id}cc"><path d="M0,392 L1300,352 L1300,1200 L0,1200Z"/></clipPath>` : '';
  return `<defs><radialGradient id="${id}Me" cx=".4" cy=".3" r=".9"><stop offset="0" stop-color="#e2a85a"/><stop offset="1" stop-color="#b06e2c"/></radialGradient>${cl}</defs><g ${corte ? `clip-path="url(#${id}cc)"` : ''}>
  ${C.map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r + 13}" fill="${TKc}"/>`).join('')}${C.map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="url(#${id}Me)"/>`).join('')}
  ${C.map(([x, y, r], i) => `<path d="M${x - r * .5},${y + r * .1} a${r * .5},${r * .5} 0 1 1 ${r * .7},${r * .42}" stroke="${i % 2 ? '#8a5220' : '#f0c484'}" stroke-width="10" fill="none" stroke-linecap="round"/>`).join('')}</g>
  ${corte ? `<path d="M222,385 L960,361" stroke="${TKc}" stroke-width="18" stroke-linecap="round"/><path d="M250,400 L940,378" stroke="#f3cf92" stroke-width="16"/>` : ''}`; }
// gorro de punto con borla
const borla91 = () => `<circle cx="620" cy="262" r="84" fill="#e6dcc2" stroke="${TKc}" stroke-width="15"/>${[0, 1, 2, 3, 4, 5].map(i => `<path d="M620,262 l${Math.cos(i * 1.05) * 70},${Math.sin(i * 1.05) * 70}" stroke="#b9ab88" stroke-width="10"/>`).join('')}`;
function gorroBorla91(id, sin) { return `<defs><linearGradient id="${id}Gb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6f8f8a"/><stop offset="1" stop-color="#486460"/></linearGradient></defs>${sin ? '' : borla91()}
  <path d="M224,610 C200,430 380,320 600,320 C820,320 980,430 956,610Z" fill="url(#${id}Gb)" stroke="${TKc}" stroke-width="16"/>${[...Array(9)].map((_, i) => `<path d="M${300 + i * 74},560 C${320 + i * 68},470 ${400 + i * 48},380 ${470 + i * 30},335" stroke="#35504c" stroke-width="10" fill="none" opacity=".55"/>`).join('')}
  <rect x="206" y="540" width="768" height="104" rx="44" fill="#86a6a0" stroke="${TKc}" stroke-width="15"/>${[...Array(13)].map((_, i) => `<path d="M${250 + i * 57},556 l0,72" stroke="#486460" stroke-width="10" opacity=".6"/>`).join('')}`; }
// casco con ramas metidas en la red (el del palo)
function cascoRamas91(id) { const H = (x, y, r, c) => `<path transform="translate(${x},${y}) rotate(${r})" d="M0,0 C-46,-50 -36,-130 0,-190 C36,-130 46,-50 0,0Z" fill="${c}" stroke="${TKc}" stroke-width="10"/><path transform="translate(${x},${y}) rotate(${r})" d="M0,-10 L0,-160" stroke="#4c5a2a" stroke-width="7"/>`;
  return H(330, 420, -58, '#8c9a4c') + H(420, 350, -30, '#a3ad5c') + H(560, 320, -8, '#7d8c42') + H(690, 330, 18, '#a3ad5c') + H(820, 390, 44, '#8c9a4c') + `<g transform="translate(0,-40)">${brodie(id, PAL82.KAKI)}</g>` + H(300, 560, -80, '#7d8c42') + H(890, 540, 74, '#a3ad5c'); }
// pañuelo a cuadros anudado (el del café)
function panuelo91(id) { return `<defs><clipPath id="${id}pc"><path d="M222,640 C206,450 370,318 600,318 C830,318 980,450 960,640 C820,560 380,560 222,640Z"/></clipPath></defs><path d="M940,590 l120,-50 l-20,90 l70,60 l-150,-10Z" fill="#8f3f3a" stroke="${TKc}" stroke-width="13" stroke-linejoin="round"/><path d="M222,640 C206,450 370,318 600,318 C830,318 980,450 960,640 C820,560 380,560 222,640Z" fill="#a84f48" stroke="${TKc}" stroke-width="16"/>
  <g clip-path="url(#${id}pc)">${[...Array(8)].map((_, i) => `<path d="M${230 + i * 100},300 L${190 + i * 110},660" stroke="#e6d6bc" stroke-width="20" opacity=".6"/>`).join('')}${[0, 1, 2, 3].map(i => `<path d="M180,${400 + i * 74} Q590,${330 + i * 74} 1000,${400 + i * 74}" stroke="#e6d6bc" stroke-width="16" fill="none" opacity=".5"/>`).join('')}</g>`; }
const cejijunto91 = (f) => { const g = _g(f), m = g.m || [595, 1000], x = m[0] + lookSh(), y = Math.min(m[1], 1010) - 44; return `<path d="M${x},${y - 26} C${x - 50},${y - 46} ${x - 120},${y - 30} ${x - 150},${y + 26} C${x - 96},${y + 34} ${x - 40},${y + 26} ${x},${y + 14} C${x + 40},${y + 26} ${x + 96},${y + 34} ${x + 150},${y + 26} C${x + 120},${y - 30} ${x + 50},${y - 46} ${x},${y - 26}Z" fill="#3a2a1e" stroke="${TKc}" stroke-width="9"/>`; };
const _bur = { tipo: 'gordo', equip: ['tirantes:#c8b488', 'cantimplora'], ropa: 'jersey86', pal: 'TEJA91', H: 1.84, medidas: { wt: 270, wm: 370, wb: 300, h: 850, pierna: 560 }, sleeve: '#9c5f48', brow: '#9a5f28' };
Object.assign(CAST82, {
  bu: Object.assign({}, _bur, { hat: id => melena91(id, window.__MEL ?? 1) }),
  buK: Object.assign({}, _bur, { hat: id => melena91(id, .25) + `<g transform="translate(0,-96) rotate(-7,590,600)">${brodie(id, PAL82.KAKI)}</g>` }),
  buC: Object.assign({}, _bur, { hat: id => melena91(id, 1, 1) }),
  bl: { tipo: 'flaco', equip: ['hombreras', 'cartucheras:#c8b488:#b4a074'], ropa: 'guer86', pal: 'MOSTAZA', H: 1.92, medidas: { wt: 190, wm: 190, wb: 180, pierna: 760 }, sleeve: '#b98a3e', brow: '#2a1a12', hat: id => gorroBorla91(id), faceTop: (id, f) => gafas86(f) },
  e1: { tipo: 'pera', equip: ['hombreras', 'correaje'], ropa: 'guer86', pal: 'CAQUI91', H: 1.82, medidas: { pierna: 640 }, sleeve: '#a39a70', brow: '#2a2018', hat: id => window.__SINCASCO ? barbaPelo91(id) : cascoRamas91(id), faceTop: (id, f) => barbaDias86(f) },
  e2: { tipo: 'normal', equip: ['tirantes:#6b4426'], ropa: 'jersey86', pal: 'CAQUI91', H: 1.80, medidas: { pierna: 660 }, sleeve: '#a39a70', brow: '#3a2a1e', hat: id => panuelo91(id), faceTop: (id, f) => cejijunto91(f) },
});
CAST82.blS = Object.assign({}, CAST82.bl, { hat: id => gorroBorla91(id, 1) });   // sin la borla: se la vuela una bala
function barbaPelo91(id) { return `<path d="M236,640 C220,480 380,370 600,368 C820,370 966,480 944,640 C860,520 760,500 590,500 C430,500 320,530 236,640Z" fill="#4a3828" stroke="${TKc}" stroke-width="15"/>`; }
// ---- toalla en la cara (window.__TOA = 0 recién lanzada … 1 fuera) ----
function toallaCara91() { const k = window.__TOA; if (k == null || k >= 1) return ''; const y = 760 * k * k, r = 26 * k, w = window.__TOW || 0;
  return `<g transform="translate(${60 * k},${y}) rotate(${r},590,800)" stroke-linejoin="round"><path d="M196,560 C250,400 430,330 610,340 C800,340 950,430 990,570 C1010,760 ${1000 + w * 30},980 ${960 + w * 40},1210 C880,${1240 + w * 14} 830,1180 770,1230 C690,1270 640,${1190 - w * 16} 560,1236 C480,1270 420,1190 330,1238 C290,1250 250,1230 ${214 - w * 30},1200 C190,960 180,760 196,560Z" fill="#f2eee4" stroke="${TKc}" stroke-width="16"/>
   <path d="M212,1090 C420,1130 800,1130 972,1084 M208,1130 C420,1172 800,1170 968,1126" stroke="#7d9cb8" stroke-width="20" fill="none"/><path d="M420,860 C480,800 520,900 590,850 C660,800 700,900 770,850" stroke="#cfc6b2" stroke-width="18" fill="none" stroke-linecap="round"/><path d="M330,520 C300,700 330,860 300,1040 M850,520 C890,700 860,880 900,1040 M590,960 C580,1010 610,1060 596,1110" stroke="#cfc6b2" stroke-width="15" fill="none" stroke-linecap="round"/></g>`; }
{ const b = CAST82.bb, ft = b.faceTop, ht = b.hat; b.faceTop = (id, f) => ft(id, f); b.hat = id => ht(id) + toallaCara91(); const s = CAST82.sj, sh = s.hat; s.hat = id => sh(id) + (window.__BABERO ? babero91() : ''); }
// toalla de barbero atada al cuello del sargento
function babero91() { return `<g stroke-linejoin="round"><path d="M300,1090 C420,1170 760,1170 880,1090 C960,1240 980,1480 930,1650 C800,1720 380,1720 250,1650 C200,1480 220,1240 300,1090Z" fill="#f2eee4" stroke="${TKc}" stroke-width="16"/><path d="M236,1530 C400,1600 780,1600 944,1530 M242,1572 C400,1642 780,1642 938,1572" stroke="#7d9cb8" stroke-width="20" fill="none"/><path d="M420,1220 C400,1330 440,1420 410,1510 M760,1220 C790,1330 750,1420 780,1510" stroke="#cfc6b2" stroke-width="14" fill="none" stroke-linecap="round"/></g>`; }
if (window.ACT && ACT.PROP) {
  ACT.PROP.peine = s => `<g transform="scale(${s}) rotate(${window.__PEI ?? 0})" stroke-linejoin="round"><path d="M-70,-52 L620,-66 C660,-60 664,-4 626,0 L-66,8 C-100,0 -104,-44 -70,-52Z" fill="#c9924a" stroke="${TKc}" stroke-width="14"/>${[...Array(15)].map((_, i) => `<path d="M${40 + i * 40},2 L${46 + i * 40},150 L${64 + i * 40},150 L${66 + i * 40},0Z" fill="#c9924a" stroke="${TKc}" stroke-width="10"/>`).join('')}<path d="M-40,-34 L600,-46" stroke="#eac68a" stroke-width="11"/></g>`;
  ACT.PROP.brocha = s => `<g transform="scale(${s}) rotate(${window.__BRO ?? 0})" stroke-linejoin="round"><path d="M-40,-30 C10,-46 40,-24 90,-32 L90,32 C40,24 10,46 -40,30Z" fill="#7a3a26" stroke="${TKc}" stroke-width="11"/><path d="M90,-38 L200,-60 C224,-30 224,30 200,60 L90,38Z" fill="#d8b98a" stroke="${TKc}" stroke-width="11"/><path d="M186,-66 C250,-96 300,-40 280,0 C300,46 246,96 186,66 C206,30 206,-30 186,-66Z" fill="#fbf9f4" stroke="${TKc}" stroke-width="11"/></g>`;
  ACT.PROP.palo = s => `<g transform="scale(${s}) rotate(${window.__PALO ?? 0})"><path d="M-60,0 L560,0" stroke="${TKc}" stroke-width="40" stroke-linecap="round"/><path d="M-60,0 L560,0" stroke="#9a7a50" stroke-width="22" stroke-linecap="round"/></g>`;
}
// objetos sueltos (ch.svgx = {k, …}; centro en 0,0; H:1.86 → 914 unidades por metro)
window.SVGX = {
  toalla: o => { const w = Math.sin(o.u * 9), v = Math.cos(o.u * 9); return `<g stroke-linejoin="round"><path d="M-300,${-170 + 40 * w} C-150,${-230 - 40 * v} 120,${-90 + 50 * w} 300,${-190 - 30 * v} C340,${-60} 280,60 320,${180 + 30 * w} C140,${110 - 60 * v} -120,${260 + 40 * v} -310,${170 - 40 * w} C-350,40 -260,-60 -300,${-170 + 40 * w}Z" fill="#f2eee4" stroke="${TKc}" stroke-width="17"/><path d="M-240,${-150 + 30 * w} C-200,-40 -300,60 -250,${150 - 30 * w} M240,${-160 - 20 * v} C280,-40 220,60 262,${150 + 20 * w}" stroke="#7d9cb8" stroke-width="22" fill="none"/><path d="M-120,${-90} C0,-140 40,20 150,-60 M-130,90 C-20,30 60,150 160,60" stroke="#cfc6b2" stroke-width="16" fill="none" stroke-linecap="round"/></g>`; },
  casco: o => `<g transform="translate(-590,-440)">${cascoRamas91('cs' + (window.__EID = (window.__EID || 0) + 1))}</g>`,
  borla: o => `<g transform="translate(-620,-262)">${borla91()}</g>`,
  mechon: o => `<g transform="translate(-590,-180)"><g clip-path="none">${melena91('mc' + (window.__EID = (window.__EID || 0) + 1), 1).replace(/<circle cx="[^"]*" cy="([^"]*)"/g, (m, y) => +y > 400 ? '<circle cx="-9999" cy="0"' : m).replace(/<path d="M(-?[\d.]+),(-?[\d.]+) a/g, (m, x, y) => +y > 400 ? '<path d="M-9999,0 a' : m)}</g></g>`,
};
