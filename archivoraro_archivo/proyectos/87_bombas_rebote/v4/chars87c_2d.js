// chars87_2d.js — REPARTO NUEVO DEL 87 (bombas de rebote: avión bimotor sobre un fiordo y acorazado enemigo). Nadie repetido de otros vídeos.
// Mismo estilo de dibujo (pjT: cabeza redonda blanca, cuerpo-prenda, caras de calco aprobadas, contorno negro). Ropa con volumen, pliegues y costuras
// (ayudas de chars85_2d.js: _vol, _pliegues, _cos, _fin, _hg, _hx, _cap, _clip). Gorros y cascos ABRAZAN la cabeza (copa = casquete del círculo).
// Se carga DESPUÉS de chars82.js, chars83_2d.js, chars85_2d.js y chars86_2d.js. Cabeza: círculo (590,775) r 375; ojos ≈ (512,848)/(698,848); boca ≈ (595,1000).
Object.assign(PAL82, {
  CUERO: ['#8a5634', '#784a2c', '#5e3820', '#2e1a0e', '#a86e46', '#c48c62'],     // cazadora de cuero de aviador (piloto)
  CUERO2: ['#6e5038', '#5e442e', '#483424', '#22180e', '#8a6a4e', '#a88a6c'],    // cazadora más oscura (copiloto)
  NAVAL: ['#3a4256', '#30374a', '#23293a', '#12141c', '#525c72', '#6e788c'],     // levita azul marino del capitán enemigo
  CAMARERO: ['#e9dfca', '#d8ccb2', '#bcae92', '#6a6458', '#faf8f2', '#ffffff'],  // chaquetilla blanca del camarero
  MARINERO: ['#4a566c', '#3e495c', '#2f3848', '#141820', '#61708a', '#8290a8'],  // marinero enemigo
});
// ---------- ROPA ----------
// cazadora de aviador de cuero con cuello de borrego (lana color crema), cremallera cruzada, bolsillos de parche y cintura elástica
function _cuero87(P, y0, y1, c, extra = '') { const by = y0 + P.h * .7;
  return `<rect x="100" y="${y0}" width="1000" height="${y1 - y0 + 300}" fill="${c[0]}"/>
  <rect x="100" y="${by + 50}" width="1000" height="${y1 - by + 250}" fill="#5c5a4a"/><path d="M595,${by + 60} L595,${y1 + 40}" stroke="${TKc}" stroke-width="7" opacity=".6"/>
  <path d="M${595 + 40},${y0 + 60} L${595 + 70},${by}" stroke="${TKc}" stroke-width="9"/>${_cos(`M${595 + 52},${y0 + 70} L${595 + 82},${by - 4}`, .6)}
  ${[...Array(9)].map((_, i) => `<path d="M${595 + 46 + i * 3},${y0 + 100 + i * (by - y0 - 120) / 8} l18,0" stroke="#c8b070" stroke-width="6"/>`).join('')}
  ${[-1, 1].map(sd => { const x = 595 + sd * P.wm * .55, y = y0 + P.h * .42; return `<rect x="${x - 70}" y="${y}" width="140" height="120" rx="14" fill="${c[1]}" stroke="${TKc}" stroke-width="7"/>${_cos(`M${x - 58},${y + 12} l0,96 l116,0 l0,-96`, .5)}
    <path d="M${x - 74},${y - 4} L${x + 74},${y - 4} L${x + 66},${y + 36} L${x - 66},${y + 36}Z" fill="${c[2]}" stroke="${TKc}" stroke-width="7"/><circle cx="${x}" cy="${y + 20}" r="9" fill="#c8b070" stroke="${TKc}" stroke-width="4"/>`; }).join('')}
  ${[-1, 1].map(sd => `<path d="M${595 + sd * P.wm * .7},${y0 + P.h * .2} C${595 + sd * P.wm * .5},${y0 + P.h * .3} ${595 + sd * P.wm * .62},${y0 + P.h * .36} ${595 + sd * P.wm * .4},${y0 + P.h * .4}" stroke="${c[4]}" stroke-width="12" fill="none" opacity=".5" stroke-linecap="round"/>`).join('')}
  <rect x="110" y="${by}" width="980" height="70" fill="${c[2]}" stroke="${TKc}" stroke-width="8"/>${[...Array(26)].map((_, i) => `<path d="M${125 + i * 37},${by + 6} l0,58" stroke="${c[3]}" stroke-width="5" opacity=".5"/>`).join('')}
  <path d="M${595 - 210},${y0 - 40} C${595 - 140},${y0 + 60} ${595 - 40},${y0 + 110} ${595 + 60},${y0 + 140} C${595 + 150},${y0 + 110} ${595 + 230},${y0 + 30} ${595 + 220},${y0 - 40} L${595 + 300},${y0 + 40} C${595 + 290},${y0 + 170} ${595 + 150},${y0 + 250} ${595 + 50},${y0 + 270} L${595 - 50},${y0 + 160} C${595 - 170},${y0 + 140} ${595 - 290},${y0 + 90} ${595 - 290},${y0 + 30}Z"
    fill="#efe2c6" stroke="${TKc}" stroke-width="10" stroke-linejoin="round"/>
  ${[...Array(16)].map((_, i) => { const a = i / 15, x = 595 - 260 + a * 520, y = y0 + 40 + Math.sin(a * Math.PI) * 120; return `<circle cx="${x.toFixed(0)}" cy="${y.toFixed(0)}" r="${14 + (i % 3) * 4}" fill="#e2d2b0" opacity=".85"/>`; }).join('')}
  ${_pliegues(P, y0, y1, by, c[3])}` + extra + _fin(P, y0, y1, by, c); }
// piloto: cazadora marrón + bufanda blanca de seda anudada con una punta al viento
ROPA.cuero87 = (P, y0, y1) => _cuero87(P, y0, y1, window.__ROPAC || PAL82.CUERO,
  `<path d="M${595 - 150},${y0 + 30} Q595,${y0 + 120} ${595 + 150},${y0 + 30} L${595 + 130},${y0 + 84} Q595,${y0 + 170} ${595 - 130},${y0 + 84}Z" fill="#e6dcc6" stroke="${TKc}" stroke-width="8"/>
  ${(() => { const T = window.__WT || 0, n = 7, a = [], b = []; for (let i = 0; i <= n; i++) { const u = i / n, w = Math.sin(T * 11 - u * 4.6) * 46 * u + Math.sin(T * 6.3 - u * 3) * 30 * u, x = 595 - 10 - 215 * Math.pow(u, .9) + w * .45, y = y0 + 115 + 215 * u - 60 * u * u + w, h = 34 + 12 * u; a.push([x - 4 * u, y - h * .55]); b.unshift([x + 12 * u, y + h]); }
    const L = q => q.map((p, i) => { if (!i) return ''; const o = q[i - 1]; return `Q${o[0].toFixed(1)},${o[1].toFixed(1)} ${((o[0] + p[0]) / 2).toFixed(1)},${((o[1] + p[1]) / 2).toFixed(1)}`; }).join(' ') + ` L${q[q.length - 1][0].toFixed(1)},${q[q.length - 1][1].toFixed(1)}`;
    return `<path d="M${a[0][0]},${a[0][1]} ${L(a)} L${b[0][0].toFixed(1)},${b[0][1].toFixed(1)} ${L(b)}Z" fill="#e6dcc6" stroke="${TKc}" stroke-width="8" stroke-linejoin="round"/>${[0, 1, 2].map(k => `<path d="M${(a[n][0] + b[0][0]) / 2},${a[n][1] + 12 + k * 18} l-26,${6 + 5 * Math.sin(T * 13 + k)}" stroke="${TKc}" stroke-width="6"/>`).join('')}`; })()}
  <circle cx="${595 - 6}" cy="${y0 + 112}" r="30" fill="#e6dcc6" stroke="${TKc}" stroke-width="8"/>${_cos(`M${595 - 70},${y0 + 260} l40,8`, .4)}`);
// copiloto: cazadora más oscura + CHALECO SALVAVIDAS amarillo hinchado (dos cámaras con costuras, correa y silbato)
ROPA.chaleco87 = (P, y0, y1) => _cuero87(P, y0, y1, window.__ROPAC || PAL82.CUERO2,
  [-1, 1].map(sd => `<path d="M${595 + sd * 30},${y0 + 90} C${595 + sd * 60},${y0 + 40} ${595 + sd * P.wt * .62},${y0 + 10} ${595 + sd * P.wt * .78},${y0 + 60} C${595 + sd * P.wm * .82},${y0 + P.h * .3} ${595 + sd * P.wm * .78},${y0 + P.h * .55} ${595 + sd * P.wm * .6},${y0 + P.h * .62} C${595 + sd * 160},${y0 + P.h * .66} ${595 + sd * 50},${y0 + P.h * .6} ${595 + sd * 30},${y0 + P.h * .5}Z"
    fill="#c99b45" stroke="${TKc}" stroke-width="10" stroke-linejoin="round"/>
    <path d="M${595 + sd * 70},${y0 + 140} C${595 + sd * 160},${y0 + 120} ${595 + sd * P.wm * .55},${y0 + P.h * .3} ${595 + sd * P.wm * .5},${y0 + P.h * .5}" stroke="#84602a" stroke-width="9" fill="none" opacity=".7"/>
    <path d="M${595 + sd * P.wt * .5},${y0 + 60} C${595 + sd * P.wt * .5},${y0 + 90} ${595 + sd * P.wt * .55},${y0 + 110} ${595 + sd * P.wt * .62},${y0 + 120}" stroke="#e4c88c" stroke-width="16" fill="none" stroke-linecap="round" opacity=".8"/>`).join('')
  + `<rect x="${595 - P.wm * .62}" y="${y0 + P.h * .5}" width="${P.wm * 1.24}" height="34" fill="#c8b488" stroke="${TKc}" stroke-width="7"/><rect x="${595 - 26}" y="${y0 + P.h * .5 - 8}" width="52" height="50" rx="6" fill="#9a9a96" stroke="${TKc}" stroke-width="6"/>
  <path d="M${595 + 80},${y0 + 150} q20,60 0,110" stroke="#2a2a2a" stroke-width="6" fill="none"/><rect x="${595 + 64}" y="${y0 + 256}" width="34" height="20" rx="8" fill="#d8d8d0" stroke="${TKc}" stroke-width="5"/>`);
// capitán enemigo: levita azul marino cruzada, dos filas de botones dorados, solapas, camisa blanca con corbata, galones dorados, hombreras con flecos
ROPA.naval87 = (P, y0, y1) => { const c = window.__ROPAC || PAL82.NAVAL, by = y0 + P.h * .64;
  return `<rect x="100" y="${y0}" width="1000" height="${y1 - y0 + 300}" fill="${c[0]}"/>
  <path d="M${595 - 120},${y0 - 6} L595,${y0 + 230} L${595 + 120},${y0 - 6}Z" fill="#f6f4ee" stroke="${TKc}" stroke-width="8"/>
  <path d="M${595 - 26},${y0 + 60} L${595 + 26},${y0 + 60} L${595 + 18},${y0 + 210} L595,${y0 + 236} L${595 - 18},${y0 + 210}Z" fill="#141820" stroke="${TKc}" stroke-width="6"/><path d="M${595 - 30},${y0 + 30} L${595 + 30},${y0 + 30} L${595 + 22},${y0 + 66} L${595 - 22},${y0 + 66}Z" fill="#141820" stroke="${TKc}" stroke-width="6"/>
  ${[-1, 1].map(sd => `<path d="M${595 + sd * 120},${y0 - 6} L${595 + sd * P.wt * .78},${y0 + 10} L${595 + sd * 170},${y0 + 200} L${595 + sd * 200},${y0 + 240} L${595 + sd * 40},${y0 + 270}Z" fill="${c[2]}" stroke="${TKc}" stroke-width="9" stroke-linejoin="round"/>`).join('')}
  <path d="M${595 + 40},${y0 + 270} L${595 + 60},${y1 + 60}" stroke="${TKc}" stroke-width="8"/>
  ${[0, 1, 2].map(i => [-110, 130].map(dx => `<circle cx="${595 + dx}" cy="${y0 + 310 + i * (by - y0 - 330) / 2}" r="17" fill="#e4bc46" stroke="${TKc}" stroke-width="6"/><circle cx="${595 + dx - 5}" cy="${y0 + 305 + i * (by - y0 - 330) / 2}" r="6" fill="#fff4c0"/>`).join('')).join('')}
  ${[0, 1, 2].map(k => `<path d="M${595 - P.wt * 1.02},${y1 - 120 - k * 34} L${595 - P.wt * .7},${y1 - 120 - k * 34}" stroke="#e4bc46" stroke-width="${k ? 12 : 18}"/>`).join('')}
  <path d="M${595 - P.wm * .55 - 60},${by + 60} L${595 - P.wm * .55 + 60},${by + 50}" stroke="${TKc}" stroke-width="8"/>
  ${[0, 1, 2].map(i => `<rect x="${595 + P.wt * .25 + i * 34}" y="${y0 + P.h * .2}" width="28" height="40" fill="${['#c8302a', '#f4f0e4', '#2a5a8a'][i]}" stroke="${TKc}" stroke-width="5"/>`).join('')}
  <path d="M${595 + P.wt * .27},${y0 + P.h * .2 + 80} m-34,0 l34,-26 l34,26 l-14,44 l-40,0Z" fill="#e4bc46" stroke="${TKc}" stroke-width="6"/>
  ${_pliegues(P, y0, y1, by, c[4])}` + _fin(P, y0, y1, by, c); };
// camarero: chaquetilla blanca corta con botones dorados, pajarita negra y paño al brazo
ROPA.camarero87 = (P, y0, y1) => { const c = PAL82.CAMARERO, by = y0 + P.h * .66;
  return `<rect x="100" y="${y0}" width="1000" height="${by - y0 + 60}" fill="${c[0]}"/><rect x="100" y="${by + 50}" width="1000" height="${y1 - by + 250}" fill="#1e2028"/>
  <path d="M595,${by + 60} L595,${y1 + 40}" stroke="#4a4c56" stroke-width="7"/>
  ${[-1, 1].map(sd => `<path d="M595,${y0 + 120} L${595 + sd * 120},${y0 - 6} L${595 + sd * 170},${y0 + 40} L${595 + sd * 50},${y0 + 170}Z" fill="${c[4]}" stroke="${TKc}" stroke-width="8"/>`).join('')}
  <path d="M${595 - 70},${y0 + 50} L595,${y0 + 80} L${595 + 70},${y0 + 50} L${595 + 70},${y0 + 120} L595,${y0 + 90} L${595 - 70},${y0 + 120}Z" fill="#141418" stroke="${TKc}" stroke-width="6"/><circle cx="595" cy="${y0 + 85}" r="16" fill="#141418"/>
  ${[0, 1, 2, 3].map(i => `<circle cx="${595 + 30}" cy="${y0 + 200 + i * 70}" r="12" fill="#e4bc46" stroke="${TKc}" stroke-width="5"/>`).join('')}
  <rect x="${595 - P.wm * .7}" y="${by}" width="${P.wm * 1.4}" height="56" fill="${c[1]}" stroke="${TKc}" stroke-width="7"/>
  ${_pliegues(P, y0, y1, by, c[2])}` + _fin(P, y0, y1, by, c); };
// marinero: blusa azul con cuello cuadrado de rayas blancas y pañuelo negro
ROPA.marinero87 = (P, y0, y1) => { const c = PAL82.MARINERO, by = y0 + P.h * .66;
  return `<rect x="100" y="${y0}" width="1000" height="${y1 - y0 + 300}" fill="${c[0]}"/>
  <path d="M${595 - 230},${y0 - 30} L${595 + 230},${y0 - 30} L${595 + 240},${y0 + 150} L595,${y0 + 260} L${595 - 240},${y0 + 150}Z" fill="${c[2]}" stroke="${TKc}" stroke-width="9" stroke-linejoin="round"/>
  ${[0, 1].map(k => `<path d="M${595 - 210 + k * 24},${y0 - 20} L${595 - 216 + k * 24},${y0 + 140 - k * 12} L595,${y0 + 236 - k * 26} L${595 + 216 - k * 24},${y0 + 140 - k * 12} L${595 + 210 - k * 24},${y0 - 20}" stroke="#f4f0e4" stroke-width="10" fill="none"/>`).join('')}
  <path d="M${595 - 120},${y0 - 6} L595,${y0 + 180} L${595 + 120},${y0 - 6}Z" fill="#f4f0e4" stroke="${TKc}" stroke-width="7"/>${[0, 1, 2].map(k => `<path d="M${595 - 90 + k * 18},${y0 + 30 + k * 40} L${595 + 90 - k * 18},${y0 + 30 + k * 40}" stroke="${c[0]}" stroke-width="12"/>`).join('')}
  <path d="M${595 - 30},${y0 + 200} L${595 + 30},${y0 + 200} L${595 + 50},${y0 + 330} L595,${y0 + 300} L${595 - 50},${y0 + 330}Z" fill="#141418" stroke="${TKc}" stroke-width="6"/>
  <rect x="110" y="${by}" width="980" height="48" fill="${c[2]}" stroke="${TKc}" stroke-width="7"/>
  ${_pliegues(P, y0, y1, by, c[4])}` + _fin(P, y0, y1, by, c); };
// ---------- GORROS (abrazan la cabeza) ----------
// casco de cuero de aviador: casquete con costuras y orejeras que bajan tapando las orejas, barboquejo con hebilla; gafas de vuelo subidas en la frente
function cascoCuero87(id, col, gafas = true) { const b = 690, d = _hx(b, 16), r = 391; col = col || ['#8a5a36', '#6a4428', '#3e2614'];
  const P = `M${590 - d},${b} A${r},${r} 0 0 1 ${590 + d},${b} L${590 + d - 6},${b + 40} Q590,${b - 120} ${590 - d + 6},${b + 40}Z`;
  const ear = sd => `M${590 + sd * (d - 4)},${b - 30} C${590 + sd * (d + 26)},${b + 40} ${590 + sd * (d + 20)},${b + 170} ${590 + sd * (d - 30)},${b + 230} C${590 + sd * (d - 90)},${b + 230} ${590 + sd * (d - 96)},${b + 120} ${590 + sd * (d - 70)},${b + 20}Z`;
  return _hg(id + "Cc", col[0], col[1], col[2]) + [-1, 1].map(sd => `<path d="${ear(sd)}" fill="${col[1]}" stroke="${TKc}" stroke-width="14" stroke-linejoin="round"/>${_cos(`M${590 + sd * (d - 12)},${b + 10} C${590 + sd * (d + 6)},${b + 70} ${590 + sd * (d + 2)},${b + 160} ${590 + sd * (d - 36)},${b + 206}`, .5)}
    <path d="M${590 + sd * (d - 50)},${b + 220} C${590 + sd * (d - 120)},${b + 330} ${590 + sd * 200},${b + 380} ${590 + sd * 120},${b + 400}" stroke="${col[2]}" stroke-width="22" fill="none" stroke-linecap="round"/>`).join('')
  + `<rect x="${590 + 100}" y="${b + 384}" width="44" height="36" rx="6" fill="#c8b070" stroke="${TKc}" stroke-width="6"/>
  <path d="${P}" fill="url(#${id}Cc)" stroke="${TKc}" stroke-width="16" stroke-linejoin="round"/>
  ${_clip(id + 'CcC', P, `<path d="M590,400 L590,${b}" stroke="${col[2]}" stroke-width="9" opacity=".6"/>${_cos(`M570,404 L570,${b - 20} M610,404 L610,${b - 20}`, .5)}<path d="M240,${b - 80} Q590,${b - 220} 940,${b - 80}" stroke="${col[2]}" stroke-width="9" fill="none" opacity=".55"/>
    <path d="M380,520 C430,470 500,450 560,446" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round" opacity=".28"/>`)}
  ${gafas ? `<path d="M${590 - _hx(560, 14)},575 Q590,500 ${590 + _hx(560, 14)},575" stroke="#2a2420" stroke-width="30" fill="none"/>
    ${[478, 702].map(x => `<ellipse cx="${x}" cy="548" rx="92" ry="66" fill="#6a6a68" stroke="${TKc}" stroke-width="12"/><ellipse cx="${x}" cy="548" rx="66" ry="44" fill="#9cc8d8" stroke="${TKc}" stroke-width="7"/><path d="M${x - 40},530 L${x - 10},520" stroke="#f4fbfc" stroke-width="11" stroke-linecap="round"/>`).join('')}
    <path d="M560,552 L620,552" stroke="#6a6a68" stroke-width="20"/>` : ''}`; }
// casco de tela de aviador con AURICULARES gordos encima (copiloto)
const cascoTela87 = (id) => cascoCuero87(id, ['#a89870', '#867650', '#4e4430'], false) + `<path d="M196,800 A394,394 0 0 1 984,800" stroke="#2a2a2a" stroke-width="30" fill="none"/>
  ${[196, 984].map(x => `<ellipse cx="${x}" cy="790" rx="66" ry="100" fill="#3a3632" stroke="${TKc}" stroke-width="12"/><ellipse cx="${x}" cy="790" rx="34" ry="58" fill="#5a5650"/>`).join('')}
  <path d="M960,880 C990,980 960,1080 880,1160" stroke="#2a2a2a" stroke-width="10" fill="none"/>`;
// gorra de plato naval del capitán: banda que ABRAZA la frente, copa un poco más ancha (sin pasarse), visera negra, ancla dorada y cordón dorado
function gorraNaval87(id) { const b = 545, d = _hx(b, 10), t = 330, top = d + 70;
  const crown = `M${590 - d},${b} L${590 - top},${t + 40} Q590,${t - 50} ${590 + top},${t + 40} L${590 + d},${b} Q590,${b + 40} ${590 - d},${b}Z`;
  return _hg(id + "Gn", "#3e4a6a", "#222b44", "#0e121e") + `<path d="${crown}" fill="url(#${id}Gn)" stroke="${TKc}" stroke-width="16" stroke-linejoin="round"/>
  <path d="M${590 - top + 10},${t + 40} Q590,${t - 40} ${590 + top - 10},${t + 40}" stroke="#56648a" stroke-width="10" fill="none" opacity=".7"/>
  ${_clip(id + 'GnC', crown, `<path d="M200,${b - 90} Q590,${b - 40} 980,${b - 90} L980,${b + 60} L200,${b + 60}Z" fill="#141820"/><path d="M200,${b - 90} Q590,${b - 40} 980,${b - 90}" stroke="${TKc}" stroke-width="10" fill="none"/>
    <path d="M200,${b - 30} Q590,${b + 20} 980,${b - 30}" stroke="#e4bc46" stroke-width="16" fill="none"/>`)}
  <path d="M${590 - d + 40},${b + 10} Q590,${b + 50} ${590 + d - 40},${b + 10} Q${590 + d - 70},${b + 100} 590,${b + 116} Q${590 - d + 70},${b + 100} ${590 - d + 40},${b + 10}Z" fill="#0e0e10" stroke="${TKc}" stroke-width="12" stroke-linejoin="round"/>
  <path d="M470,${b + 64} Q590,${b + 96} 710,${b + 64}" stroke="#4a4a50" stroke-width="10" fill="none"/>
  <g transform="translate(590,${b - 112})"><path d="M-70,-10 C-50,-60 -20,-70 0,-74 C20,-70 50,-60 70,-10" stroke="#e4bc46" stroke-width="12" fill="none"/>
   <path d="M0,-50 L0,40 M-34,18 C-30,44 30,44 34,18 M-20,-34 L20,-34" stroke="#e4bc46" stroke-width="13" fill="none" stroke-linecap="round"/><circle cx="0" cy="-56" r="11" fill="none" stroke="#e4bc46" stroke-width="7"/></g>`; }
// gorro de marinero redondo sin visera con cinta negra
function gorroMarinero87(id) { const b = 560, P = _cap(b, 10, 12), d = _hx(b, 10);
  return _hg(id + "Gm", "#ffffff", "#ece8de", "#bcb4a4") + `<path d="${P}" fill="url(#${id}Gm)" stroke="${TKc}" stroke-width="16"/>
  ${_clip(id + 'GmC', P, `<path d="M200,${b - 70} Q590,${b - 20} 980,${b - 70} L980,${b + 60} L200,${b + 60}Z" fill="#141418"/><path d="M200,${b - 70} Q590,${b - 20} 980,${b - 70}" stroke="${TKc}" stroke-width="9" fill="none"/>`)}
  <path d="M${590 + d - 40},${b - 20} l40,120 l-34,-10 l-20,-90Z" fill="#141418" stroke="${TKc}" stroke-width="6"/>`; }
// gorro de camarero (casquete blanco pequeño ladeado)
function gorroCamarero87(id) { const b = 540, P = _cap(b, 8, 10);
  return `<g transform="rotate(-8,590,560)">${_hg(id + "Gw", "#ffffff", "#ece8de", "#c4bcae")}<path d="${P}" fill="url(#${id}Gw)" stroke="${TKc}" stroke-width="14"/>
  ${_clip(id + 'GwC', P, `<path d="M200,${b - 40} Q590,${b} 980,${b - 40}" stroke="#e4bc46" stroke-width="12" fill="none"/>`)}</g>`; }
// ---------- DETALLES DE CARA ----------
let __acc87 = 0;
// bigote de escoba pelirrojo del copiloto — v2 (15-12-2026, el usuario: «el bigote está mal; tiene que ir junto con la cara, todo tiene que ser uno»):
// ya no es una pegatina con contorno negro gordo encima de la cara. Es PARTE DE LA CARA: recortado al círculo de la cabeza, sin contorno negro
// exterior (solo un borde más oscuro del mismo pelo, como las cejas), nace de la piel con un degradado suave arriba, lleva la misma luz y sombra
// de la cara (sombra fría abajo como la piel) y va anclado a la boca de la cara REAL (calcoGeom), sin moverse con la mirada más que la boca.
// sorpresa: ojos enormes y boca alta → bigote fino que tapa la parte de arriba de la «o»
// v3 (17-12-2026, el usuario: «el bigote está descuadrado»): la v2 iba centrada en la BOCA (en k_contento la boca va de lado y el bigote
// se iba con ella), se apoyaba ENCIMA de la boca tapándola y tenía forma de salchicha de dos bultos. Ahora:
//  · centrado en el EJE DE LA CARA (punto medio de los ojos + el mismo desplazamiento de la mirada que ojos y boca);
//  · el borde de abajo apoyado justo sobre el labio de arriba (la boca se ve entera) y sube/baja con la boca al hablar (window.__TALK);
//  · si no cabe entre ojos y boca se hace más fino (nunca pisa los ojos); en sorpresa tapa solo el borde de arriba de la «o»;
//  · forma de escoba de una pieza: arco con muesca en el centro, puntas que caen, flecos de pelo abajo y borde fino del mismo pelo.
const bigoteEscoba87v3 = (f) => { const g = _g(f), m = g.m || [595, 1000], L = g.L || [512, 848], R = g.R || [698, 848], id = 'be' + (__acc87++);
  const tk = window.__TALK || 0, s = tk > 0 ? .45 + .8 * tk : 1, top = 995 + (m[1] - 995) * s;          // borde de arriba de la boca con el labial
  const x = (L[0] + R[0]) / 2 + lookSh(), eyeB = Math.max(L[1], R[1]) + (f === 'k_sorpresa' ? 0 : 34);
  const yb = f === 'k_sorpresa' ? m[1] + 26 : top + 2;                                               // borde de abajo (el labio asoma)
  const H = Math.max(32, Math.min(54, yb - eyeB)), yt = yb - H, W = f === 'k_sorpresa' ? 96 : 110;
  const sh = `M${x},${yt + H * .28} C${x - 18},${yt - 4} ${x - 70},${yt - 6} ${x - W + 18},${yt + H * .3} C${x - W - 4},${yt + H * .52} ${x - W - 10},${yb + 6} ${x - W - 2},${yb + 14}
    C${x - W * .62},${yb + 2} ${x - W * .3},${yb} ${x},${yb - 4} C${x + W * .3},${yb} ${x + W * .62},${yb + 2} ${x + W + 2},${yb + 14}
    C${x + W + 10},${yb + 6} ${x + W + 4},${yb - H * .48} ${x + W - 18},${yt + H * .3} C${x + 70},${yt - 6} ${x + 18},${yt - 4} ${x},${yt + H * .28}Z`;
  let fr = ''; for (let k = 0; k < 19; k++) { const u = -1 + 2 * k / 18, xx = x + u * (W - 6), y0 = yt + H * (.35 + .2 * Math.abs(u)), y1 = yb + 3 + 9 * Math.abs(u) ** 2;
    fr += `<path d="M${xx.toFixed(1)},${y0.toFixed(1)} Q${(xx + u * 6).toFixed(1)},${((y0 + y1) / 2).toFixed(1)} ${(xx + u * 10).toFixed(1)},${y1.toFixed(1)}" stroke="${k % 3 ? '#9a4a1c' : '#e8935a'}" stroke-width="7" stroke-linecap="round" fill="none"/>`; }
  return `<defs><clipPath id="${id}c"><path d="${sh}"/></clipPath>
    <linearGradient id="${id}g" x1="0" y1="${yt}" x2="0" y2="${yb + 14}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#d97a40"/><stop offset=".55" stop-color="#c0602c"/><stop offset="1" stop-color="#9a4820"/></linearGradient></defs>
    <path d="${sh}" fill="url(#${id}g)"/><g clip-path="url(#${id}c)">${fr}<path d="M${x - W},${yt + H * .3} Q${x},${yt + H * .05} ${x + W},${yt + H * .3}" stroke="#f3b07a" stroke-width="8" fill="none" opacity=".55"/></g>
    <path d="${sh}" fill="none" stroke="#6a2e10" stroke-width="7" stroke-linejoin="round"/>`; };
const bigoteEscoba87 = (f) => { const g = _g(f), m = g.m || [595, 1000], eyeY = Math.max((g.L || [0, 848])[1], (g.R || [0, 848])[1]), yb = m[1] - 10 + (f === 'k_sorpresa' ? 34 : 0), y = yb - 38, kY = f === 'k_sorpresa' ? .58 : Math.max(.5, Math.min(1, (yb - (eyeY + 40)) / 82)), x = m[0] + lookSh(), id = 'be' + (__acc87++);   // borde de abajo a media boca (la boca asoma debajo); si los ojos están cerca se aplasta en vez de pisarlos
  const W = 118;
  const sh = `M${x - W},${y + 26} C${x - W - 6},${y - 10} ${x - 86},${y - 46} ${x - 34},${y - 44} C${x - 16},${y - 42} ${x},${y - 32} ${x},${y - 32} C${x},${y - 32} ${x + 16},${y - 42} ${x + 34},${y - 44} C${x + 86},${y - 46} ${x + W + 6},${y - 10} ${x + W},${y + 26} C${x + 70},${y + 38} ${x - 70},${y + 38} ${x - W},${y + 26}Z`;
  let st = ''; for (let k = 0; k < 22; k++) { const xx = x - W + 10 + k * (2 * W - 20) / 21, dk = k - 10.5; st += `<path d="M${xx.toFixed(1)},${(y - 36 + Math.abs(dk) * 1.6).toFixed(1)} q${(dk * .5).toFixed(1)},28 ${(dk * .9).toFixed(1)},${(62 - Math.abs(dk) * 1.4).toFixed(1)}" stroke="${k % 3 ? '#a2501f' : '#e2894c'}" stroke-width="6" stroke-linecap="round" fill="none" opacity=".9"/>`; }
  return `<defs><clipPath id="${id}h"><circle cx="590" cy="775" r="372"/></clipPath><clipPath id="${id}"><path d="${sh}"/></clipPath>
    <linearGradient id="${id}g" x1="0" y1="${y - 46}" x2="0" y2="${y + 38}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#d07038" stop-opacity=".55"/><stop offset=".28" stop-color="#c4642e"/><stop offset="1" stop-color="#a24c20"/></linearGradient>
    <linearGradient id="${id}s" x1="0" y1="${y - 46}" x2="0" y2="${y + 38}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#6e8cb4" stop-opacity=".28"/></linearGradient></defs>
  <g clip-path="url(#${id}h)"><g transform="translate(0,${yb}) scale(1,${kY.toFixed(3)}) translate(0,${-yb})"><path d="${sh}" fill="url(#${id}g)"/><g clip-path="url(#${id})">${st}<rect x="${x - W - 10}" y="${y - 50}" width="${2 * W + 20}" height="96" fill="url(#${id}s)"/></g>
  <path d="M${x - W},${y + 26} C${x - 70},${y + 38} ${x + 70},${y + 38} ${x + W},${y + 26}" stroke="#7a3814" stroke-width="7" fill="none" stroke-linecap="round"/>
  <path d="M${x - 30},${y - 40} C${x - 14},${y - 38} ${x},${y - 30} ${x},${y - 30} C${x},${y - 30} ${x + 14},${y - 38} ${x + 30},${y - 40}" stroke="#7a3814" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/></g></g>`; };
// bigote fino de lápiz del capitán (dos trazos finos sobre el labio)
const bigoteLapiz87 = (f) => { const g = _g(f), m = g.m || [595, 1000], y = Math.min(m[1], 1010) - 30, x = m[0] + lookSh();
  return [-1, 1].map(sd => `<path d="M${x + sd * 14},${y - 10} C${x + sd * 50},${y - 22} ${x + sd * 100},${y - 22} ${x + sd * 136},${y - 6}" stroke="#1a1410" stroke-width="16" fill="none" stroke-linecap="round"/>`).join(''); };
// MONÓCULO en el ojo derecho del capitán: aro dorado, cristal con brillo y cordón que baja al pecho
const monoculo87 = (f) => { const g = _g(f), R = g.R || [698, 848], x = R[0] + lookSh(), y = R[1];
  return `<circle cx="${x}" cy="${y}" r="92" fill="#dff0f6" fill-opacity=".22" stroke="#e4bc46" stroke-width="14"/><circle cx="${x}" cy="${y}" r="92" fill="none" stroke="${TKc}" stroke-width="4"/>
  <path d="M${x - 50},${y - 40} L${x - 20},${y - 60}" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".85"/>
  <path d="M${x + 80},${y + 46} C${x + 140},${y + 160} ${x + 120},${y + 300} ${x + 60},${y + 420}" stroke="#e4bc46" stroke-width="6" fill="none"/>`; };
// ---------- objetos de mano ----------
if (window.ACT && ACT.PROP) {
  ACT.PROP.palanca = s => `<g transform="scale(${s}) rotate(-90)"><rect x="-14" y="-10" width="28" height="260" rx="10" fill="#2a2a2a" stroke="${TKc}" stroke-width="8"/><path d="M-90,-20 C-90,-70 90,-70 90,-20 L70,10 L-70,10Z" fill="#3a3632" stroke="${TKc}" stroke-width="9"/><circle cx="60" cy="-40" r="14" fill="#c8302a" stroke="${TKc}" stroke-width="5"/></g>`;
  // TAZA v2 (17-12-2026, el usuario: «la taza no parece una taza»): la vieja (models80) era un cuadrado con un círculo y además GIRABA con
  // el ángulo del brazo. Ahora es una taza de porcelana DE LADO: cuerpo blanco con brillo, franja azul y filo dorado, café asomando arriba,
  // asa redonda agarrada por la mano, platito debajo y vapor. Siempre DERECHA (drawArm de abajo la pinta sin girar) y hacia fuera del cuerpo.
  ACT.PROP.taza87 = (s, sd = 1) => `<g transform="scale(${(s * sd).toFixed(3)},${s.toFixed(3)})">
    <path d="M40,-150 C10,-185 70,-205 40,-240 M95,-145 C65,-185 125,-200 95,-245" stroke="#ffffff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".75"/>
    <ellipse cx="68" cy="58" rx="108" ry="20" fill="#f4f1ea" stroke="${TKc}" stroke-width="9"/>
    <path d="M22,-12 C-28,-12 -30,44 20,44" stroke="${TKc}" stroke-width="30" fill="none" stroke-linecap="round"/><path d="M22,-12 C-28,-12 -30,44 20,44" stroke="#fbfaf6" stroke-width="13" fill="none" stroke-linecap="round"/>
    <path d="M6,-74 L130,-74 C130,0 112,50 68,50 C24,50 6,0 6,-74Z" fill="#fbfaf6" stroke="${TKc}" stroke-width="10" stroke-linejoin="round"/>
    <path d="M10,-48 L127,-48 L125,-30 L12,-30Z" fill="#5a6b82"/><path d="M30,-62 C28,-10 40,26 56,40" stroke="#ffffff" stroke-width="10" fill="none" stroke-linecap="round" opacity=".9"/>
    <path d="M108,-60 C108,-10 100,20 86,40" stroke="#c9c2b4" stroke-width="10" fill="none" stroke-linecap="round" opacity=".7"/>
    <ellipse cx="68" cy="-74" rx="62" ry="14" fill="#5a3418" stroke="${TKc}" stroke-width="9"/><ellipse cx="68" cy="-74" rx="62" ry="14" fill="none" stroke="#e4bc46" stroke-width="4"/></g>`;
  // los objetos de KEEP87 no giran con el brazo y miran hacia fuera del cuerpo (la mano agarra el asa)
  // PALANCA v2 (17-12): la vieja era un palito fino encima del puño que parecía un DEDO levantado (y los personajes no tienen dedos).
  // Ahora es la palanca de suelta de bombas: varilla gorda que BAJA desde el puño hasta una base con ranura, bola roja por encima del puño. Siempre derecha.
  ACT.PROP.palanca87 = (s) => `<g transform="scale(${s.toFixed(3)})"><rect x="-22" y="-6" width="44" height="700" rx="12" fill="#5a5e66" stroke="${TKc}" stroke-width="10"/><path d="M-8,10 L-8,690" stroke="#9aa0aa" stroke-width="8"/>
    <circle cx="0" cy="-60" r="46" fill="#d0342a" stroke="${TKc}" stroke-width="9"/><circle cx="-13" cy="-71" r="11" fill="#ff9a8a"/></g>`;
  const KEEP87 = { taza: 'taza87', palanca: 'palanca87', bandeja: 'bandeja87', fregona: 'fregona87', prism: 'prism87' }, _drawArm = ACT.drawArm;
  ACT.drawArm = (sh, A, o) => { if (!A || !KEEP87[A.prop]) return _drawArm(sh, A, o);
    const sd = A.h[0] >= sh[0] ? 1 : -1, B =   /* mano por fuera del hombro: taza hacia fuera; mano cruzada hacia la cara: taza hacia la boca */ Object.assign({}, A, { prop: undefined }), g = _drawArm(sh, B, o);
    const pr = `<g transform="translate(${A.h[0].toFixed(1)},${(A.h[1] + 6).toFixed(1)})">${ACT.PROP[KEEP87[A.prop]](A.ps || 1, sd)}</g>`;
    return A.prop === 'prism' || A.prop === 'fregona' ? g + pr : pr + g; };          // la taza va DEBAJO del brazo: la mano tapa el asa (el brazo viene del cuerpo, no cruza la taza)
  ACT.PROP.periodico =s => `<g transform="scale(${s}) rotate(-90)"><rect x="-150" y="-100" width="300" height="200" fill="#ece6d4" stroke="${TKc}" stroke-width="9"/><path d="M0,-100 L0,100" stroke="#b8b0a0" stroke-width="6"/>${[0, 1, 2, 3, 4].map(i => `<path d="M-130,${-60 + i * 34} l110,0 M20,${-60 + i * 34} l110,0" stroke="#8a847a" stroke-width="9"/>`).join('')}<rect x="-130" y="-86" width="260" height="22" fill="#2a2a2a"/></g>`;
}
// gorro de lana con borla (el montañero del «Verás»): casquete rojo con elásticos, vuelta blanca y borla gorda
PAL82.MONTE = ['#5d6f48', '#4e5f3d', '#3b4a30', '#1c2418', '#7a8a5c', '#98a478'];   // jersey de lana verde de montaña
function gorroLana87(id) { const b = 560, P = _cap(b, 10, 14), d = _hx(b, 10);
  let rib = ''; for (let k = -6; k <= 6; k++) rib += `<path d="M${590 + k * 52},${b - 300} Q${590 + k * 58},${b - 140} ${590 + k * 60},${b + 10}" stroke="#7a2c22" stroke-width="10" fill="none" opacity=".7"/>`;
  return _hg(id + "Gl", "#b9503c", "#a24232", "#6f2a20") + `<path d="${P}" fill="url(#${id}Gl)" stroke="${TKc}" stroke-width="16"/>
  ${_clip(id + 'GlC', P, rib + `<path d="M200,${b - 70} Q590,${b - 20} 980,${b - 70} L980,${b + 60} L200,${b + 60}Z" fill="#e6dcc6"/><path d="M200,${b - 70} Q590,${b - 20} 980,${b - 70}" stroke="${TKc}" stroke-width="9" fill="none"/>`)}
  <circle cx="590" cy="${b - 215}" r="70" fill="#f2eee6" stroke="${TKc}" stroke-width="14"/><path d="M540,${b - 235} q50,-30 100,0" stroke="#c8c0b2" stroke-width="10" fill="none"/>`; }
// EL VIGÍA (22-12, el usuario pidió más gente en el barco): gorro de punto azul sin borla, barba corta y prismáticos
PAL82.VIGIA = ['#6b6a52', '#5a5943', '#434232', '#1f1e16', '#86856a', '#a3a184'];
function gorroPunto87(id) { const b = 545, P = _cap(b, 6, 14); let rib = ''; for (let k = -6; k <= 6; k++) rib += `<path d="M${590 + k * 50},${b - 300} Q${590 + k * 58},${b - 140} ${590 + k * 60},${b + 10}" stroke="#262e3c" stroke-width="10" fill="none" opacity=".7"/>`;
  return _hg(id + "Gv", "#4d5a70", "#3e495c", "#2a3240") + `<path d="${P}" fill="url(#${id}Gv)" stroke="${TKc}" stroke-width="16"/>${_clip(id + 'GvC', P, rib + `<path d="M200,${b - 74} Q590,${b - 24} 980,${b - 74} L980,${b + 60} L200,${b + 60}Z" fill="#465268"/><path d="M200,${b - 74} Q590,${b - 24} 980,${b - 74}" stroke="${TKc}" stroke-width="9" fill="none"/>`)}`; }
const barba87 = (f) => { const g = _g(f), m = g.m || [595, 1000], x = 590, y = m[1]; let st = ''; for (let k = 0; k < 40; k++) { const a = .16 + (Math.PI - .32) * k / 39, r = 330 + 16 * Math.sin(k * 5.1); st += `<path d="M${(x + Math.cos(a) * r).toFixed(1)},${(775 + Math.sin(a) * r).toFixed(1)} l${(Math.cos(a) * 26).toFixed(1)},${(Math.sin(a) * 26).toFixed(1)}" stroke="#4a3526" stroke-width="11" stroke-linecap="round" opacity=".75"/>`; }
  const id = 'bv' + (__acc87++); return `<defs><clipPath id="${id}"><circle cx="590" cy="775" r="368"/></clipPath></defs><g clip-path="url(#${id})"><path d="M230,850 C250,960 330,${Math.max(y + 60, 1040)} ${x},${Math.max(y + 66, 1052)} C850,${Math.max(y + 60, 1040)} 930,960 950,850 L980,1200 L200,1200Z" fill="#7a5a40"/>${st}<path d="M230,850 C250,960 330,${Math.max(y + 60, 1040)} ${x},${Math.max(y + 66, 1052)} C850,${Math.max(y + 60, 1040)} 930,960 950,850" stroke="#3e2a1c" stroke-width="8" fill="none"/></g>`; };
if (window.ACT && ACT.PROP) { const K = TKc;
  // bandeja de plata con cafetera (siempre derecha)
  ACT.PROP.bandeja87 = s => `<g transform="scale(${s})"><path d="M-40,-46 C-46,-120 -30,-150 -8,-160 L42,-160 C64,-150 80,-120 74,-46Z" fill="#b8955a" stroke="${K}" stroke-width="10"/><path d="M-10,-160 L-4,-184 L38,-184 L44,-160Z" fill="#8c6248" stroke="${K}" stroke-width="8"/><circle cx="17" cy="-194" r="12" fill="#8c6248" stroke="${K}" stroke-width="7"/><path d="M74,-126 C120,-130 118,-66 72,-70" stroke="${K}" stroke-width="22" fill="none"/><path d="M74,-126 C120,-130 118,-66 72,-70" stroke="#5a3820" stroke-width="9" fill="none"/><path d="M-42,-92 C-80,-100 -84,-140 -104,-146" stroke="${K}" stroke-width="26" fill="none" stroke-linecap="round"/><path d="M-42,-92 C-80,-100 -84,-140 -104,-146" stroke="#b8955a" stroke-width="11" fill="none" stroke-linecap="round"/><path d="M-24,-130 C-28,-100 -26,-80 -20,-62" stroke="#e8cf98" stroke-width="10" fill="none" stroke-linecap="round"/>
    <path d="M-170,-46 L170,-46 C168,-24 140,-18 120,-18 L-120,-18 C-140,-18 -168,-24 -170,-46Z" fill="#c9c6ba" stroke="${K}" stroke-width="10" stroke-linejoin="round"/><path d="M-140,-37 L110,-37" stroke="#f1eee2" stroke-width="7" stroke-linecap="round"/></g>`;
  ACT.PROP.fregona87 = s => `<g transform="scale(${s})"><g transform="rotate(${(window.__FREG || 0).toFixed(2)})"><rect x="-13" y="-300" width="26" height="930" rx="10" fill="#8a6540" stroke="${K}" stroke-width="9"/><path d="M-5,-280 L-5,600" stroke="#b58c60" stroke-width="6"/><path d="M-60,620 L60,620 L52,668 L-52,668Z" fill="#6a6c66" stroke="${K}" stroke-width="9"/>${[-3, -2, -1, 0, 1, 2, 3].map(k => `<path d="M${k * 15},664 C${k * 22 - 6},710 ${k * 34 + 8},740 ${k * 36},${792 - Math.abs(k) * 10}" stroke="${K}" stroke-width="34" stroke-linecap="round" fill="none"/>`).join('')}${[-3, -2, -1, 0, 1, 2, 3].map(k => `<path d="M${k * 15},664 C${k * 22 - 6},710 ${k * 34 + 8},740 ${k * 36},${792 - Math.abs(k) * 10}" stroke="${k % 2 ? '#d9cfb8' : '#c4b99f'}" stroke-width="20" stroke-linecap="round" fill="none"/>`).join('')}</g></g>`;
  ACT.PROP.prism87 = s => `<g transform="scale(${s})">${[-1, 1].map(d => `<g transform="translate(${d * 62},0)"><circle r="66" fill="#3a3630" stroke="${K}" stroke-width="11"/><circle r="50" fill="#7f9a98" stroke="${K}" stroke-width="7"/><path d="M-26,-14 L4,-36" stroke="#eef3e6" stroke-width="12" stroke-linecap="round"/><path d="M-22,10 L-10,2" stroke="#eef3e6" stroke-width="9" stroke-linecap="round"/></g>`).join('')}<rect x="-20" y="-30" width="40" height="44" rx="10" fill="#a98a4c" stroke="${K}" stroke-width="8"/></g>`; }
// ---------- REPARTO 87 ----------
Object.assign(CAST82, {
  // EL PILOTO: normal y tranquilo, casco de cuero con gafas en la frente, cazadora de borrego y bufanda blanca de seda
  pi: { tipo: 'normal', equip: [], ropa: 'cuero87', pal: 'CUERO', H: 1.82, medidas: { wt: 250, wm: 250, wb: 230, h: 820, pierna: 660 }, sleeve: '#8a5634',
    hat: id => cascoCuero87(id) },
  // EL COPILOTO: bajito y redondo, casco de tela con auriculares, bigote de escoba pelirrojo, chaleco salvavidas amarillo
  cp: { tipo: 'gordo', equip: [], ropa: 'chaleco87', pal: 'CUERO2', H: 1.72, medidas: { pierna: 520 }, sleeve: '#6e5038',
    hat: id => cascoTela87(id), faceTop: (id, f) => bigoteEscoba87v3(f) },
  // EL CAPITÁN ENEMIGO: alto y con barriga, gorra de plato naval, monóculo, bigote de lápiz, levita azul con botones dorados
  ca7: { tipo: 'pera', equip: ['hombreras:#222b44:#e4bc46', 'medalla'], ropa: 'naval87', pal: 'NAVAL', H: 1.88, medidas: { wt: 220, wm: 360, wb: 330, h: 840, pierna: 640 }, sleeve: '#2a3450',
    hat: id => gorraNaval87(id), faceTop: (id, f) => bigoteLapiz87(f) + monoculo87(f) },
  // FONDO: camarero (le sirve el café) y marinero de cubierta
  cw: { tipo: 'flaco', equip: [], ropa: 'camarero87', pal: 'CAMARERO', H: 1.84, medidas: { pierna: 720 }, sleeve: '#f2eee6', hat: id => gorroCamarero87(id) },
  vg: { tipo: 'normal', equip: [], ropa: 'jersey86', pal: 'VIGIA', H: 1.76, medidas: { pierna: 640 }, sleeve: '#6b6a52', hat: id => gorroPunto87(id), faceTop: (id, f) => barba87(f) },
  // EL MONTAÑERO (solo en el «Verás»: tira la piedra plana al lago): gorro de lana rojo con borla, jersey verde y correas de la mochila
  mo: { tipo: 'flaco', equip: ['tirantes:#8a5a2a'], ropa: 'jersey86', pal: 'MONTE', H: 1.80, medidas: { pierna: 680 }, sleeve: '#5d6f48', hat: id => gorroLana87(id) },
  mr: { tipo: 'fuerte', equip: [], ropa: 'marinero87', pal: 'MARINERO', H: 1.80, medidas: { wt: 320, wm: 300, wb: 260, pierna: 620 }, sleeve: '#4a566c', hat: id => gorroMarinero87(id) },
});
