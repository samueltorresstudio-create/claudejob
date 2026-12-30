// chars85_2d.js — REPARTO NUEVO DEL 85 (desierto, 1942). El usuario (13-12-2026): «personajes NUEVOS, no lo de siempre, más variedad; y alguno de FONDO».
// Mismo estilo de dibujo (pjT: cabeza redonda blanca, cuerpo-prenda, caras de calco aprobadas, contorno negro); cambian complexión, altura, ropa, gorros y detalles.
// Se carga DESPUÉS de chars82.js y chars83_2d.js. Coordenadas de la cabeza: círculo (590,775) r 375; ojos ≈ (512,848)/(698,848); boca ≈ (595,1000).
Object.assign(PAL82, {
  DRILL: ['#d6bc8c', '#c4a876', '#a6895a', '#5a4a30', '#e8d4aa', '#f6e8c6'],     // caqui claro de desierto (camisa y pantalón corto)
  DRILL2: ['#bc9c6a', '#a8895a', '#8a6e44', '#4a3a22', '#d4ba8a', '#e8d6ae'],    // caqui tostado (sargento)
  TROP: ['#a49a66', '#928856', '#786e42', '#3e381c', '#c0b684', '#d8cea4'],      // tropical enemigo (oliva arenoso)
  TROP2: ['#b8a878', '#a69666', '#8a7c50', '#463e24', '#d0c294', '#e4d8b2'],
  BLANCO: ['#efeae0', '#e2dccf', '#cac2b2', '#6a6458', '#f8f4ec', '#ffffff'],     // cocinero
  TIRAS: ['#e8e2d4', '#d8d0c0', '#bcb2a0', '#5a5246', '#f4f0e6', '#ffffff'],      // camiseta de tirantes
});
const _g = (f) => (typeof calcoGeom === 'function' && calcoGeom(f)) || { L: [512, 848], R: [698, 848], m: [595, 1000] };
// ---------- ROPA ----------
// camisa de desierto + pantalón corto: cuello abierto, dos bolsillos con solapa, botones, cinturón de lona, y abajo el pantalón corto con su bajo
function _drill(P, y0, y1, c, extra = '') { const W = P.wt * .6, by = y0 + P.h * .56;
  return `<rect x="100" y="${by + 40}" width="1000" height="${y1 - by + 200}" fill="${c[1]}"/>
  <path d="M595,${by + 70} L595,${y1 + 40}" stroke="${TKc}" stroke-width="7" opacity=".7"/>
  ${[-1, 1].map(sd => `<path d="M${595 + sd * 40},${y1 - 70} Q${595 + sd * P.wb * .6},${y1 - 40} ${595 + sd * P.wb * 1.1},${y1 - 110}" stroke="${c[3]}" stroke-width="9" fill="none" opacity=".55"/>`).join('')}
  <path d="M${595 - 120},${y0 - 6} L595,${y0 + 150} L${595 + 120},${y0 - 6}" fill="#f2dcc0" stroke="${TKc}" stroke-width="8"/>
  ${[-1, 1].map(sd => `<path d="M595,${y0 + 150} L${595 + sd * 150},${y0 - 4} L${595 + sd * 200},${y0 + 60} L${595 + sd * 70},${y0 + 190}Z" fill="${c[0]}" stroke="${TKc}" stroke-width="8" stroke-linejoin="round"/>`).join('')}
  ${[-1, 1].map(sd => `<rect x="${595 + sd * W * .62 - 60}" y="${y0 + P.h * .2}" width="120" height="104" rx="8" fill="${c[2]}" opacity=".55" stroke="${TKc}" stroke-width="7"/><path d="M${595 + sd * W * .62 - 64},${y0 + P.h * .2} L${595 + sd * W * .62 + 64},${y0 + P.h * .2} L${595 + sd * W * .62 + 56},${y0 + P.h * .2 + 38} L${595 + sd * W * .62 - 56},${y0 + P.h * .2 + 38}Z" fill="${c[0]}" stroke="${TKc}" stroke-width="7"/><circle cx="${595 + sd * W * .62}" cy="${y0 + P.h * .2 + 26}" r="9" fill="#8a7450"/>`).join('')}
  ${[0, 1, 2].map(i => `<circle cx="595" cy="${y0 + 230 + i * 80}" r="11" fill="#8a7450" stroke="${TKc}" stroke-width="4"/>`).join('')}
  ${_pliegues(P, y0, y1, by, c[3])}${_cos(`M${595 + 22},${y0 + 190} L${595 + 22},${by - 4}`)}${[-1, 1].map(sd => _cos(`M${595 + sd * W * .62 - 52},${y0 + P.h * .2 + 46} l0,52 l104,0 l0,-52`, .45)).join('')}
  <rect x="120" y="${by}" width="960" height="58" fill="#e4d6b0" stroke="${TKc}" stroke-width="8"/>${_cos(`M120,${by + 12} L1080,${by + 12} M120,${by + 46} L1080,${by + 46}`, .35)}<rect x="${595 - 36}" y="${by - 4}" width="72" height="66" rx="8" fill="#b8a678" stroke="${TKc}" stroke-width="6"/><rect x="${595 - 20}" y="${by + 10}" width="40" height="38" rx="5" fill="none" stroke="#e8dcb8" stroke-width="5"/>` + extra + _fin(P, y0, y1, by, c); }
ROPA.drill = (P, y0, y1) => _drill(P, y0, y1, window.__ROPAC || PAL82.DRILL);
// pañuelo rojo al cuello con nudo (el bailarín)
ROPA.drillPan = (P, y0, y1) => _drill(P, y0, y1, window.__ROPAC || PAL82.DRILL, `<path d="M${595 - 130},${y0 - 4} Q595,${y0 + 90} ${595 + 130},${y0 - 4} L${595 + 110},${y0 + 40} Q595,${y0 + 130} ${595 - 110},${y0 + 40}Z" fill="#c8322a" stroke="${TKc}" stroke-width="8"/>
  <path d="M${595 + 20},${y0 + 80} L${595 + 70},${y0 + 230} L${595 + 120},${y0 + 200} L${595 + 60},${y0 + 70}Z" fill="#b02a22" stroke="${TKc}" stroke-width="7"/><circle cx="${595 + 30}" cy="${y0 + 80}" r="26" fill="#d83a30" stroke="${TKc}" stroke-width="7"/>
  ${[0, 1, 2, 3].map(i => `<circle cx="${595 - 80 + i * 50}" cy="${y0 + 40 + (i % 2) * 12}" r="7" fill="#f4e8d8"/>`).join('')}`);
// sargento: galones blancos en la manga (lado cámara), silbato con cordón, camisa más tostada
ROPA.drillSarg = (P, y0, y1) => _drill(P, y0, y1, window.__ROPAC || PAL82.DRILL2, [0, 1, 2].map(k => `<path d="M${595 - P.wt * .98},${y0 + 200 + k * 44} L${595 - P.wt * .82},${y0 + 168 + k * 44} L${595 - P.wt * .66},${y0 + 200 + k * 44}" stroke="#f4ecd6" stroke-width="18" fill="none" stroke-linejoin="round"/>`).join('')
  + `<path d="M${595 + 70},${y0 + 30} Q${595 + 170},${y0 + 140} ${595 + 180},${y0 + 250}" stroke="#2a2a2a" stroke-width="7" fill="none"/><rect x="${595 + 156}" y="${y0 + 246}" width="50" height="28" rx="11" fill="#c8c8c2" stroke="${TKc}" stroke-width="5"/>`);
// cocinero: camisa + delantal blanco con manchas y paño al hombro
ROPA.cocina = (P, y0, y1) => _drill(P, y0, y1, PAL82.DRILL) + `<path d="M${595 - P.wm * .6},${y0 + P.h * .28} C${595 - P.wm * .7},${y1 - 60} ${595 - 130},${y1 + 30} 595,${y1 + 30} C${595 + 130},${y1 + 30} ${595 + P.wm * .7},${y1 - 60} ${595 + P.wm * .6},${y0 + P.h * .28}Z" fill="#f6f2ea" stroke="${TKc}" stroke-width="9"/>
  <path d="M${595 - 120},${y0 + P.h * .28} L${595 - 60},${y0} M${595 + 120},${y0 + P.h * .28} L${595 + 60},${y0}" stroke="#f6f2ea" stroke-width="26"/>
  ${[[530, .5, 30], [660, .62, 20], [590, .75, 24], [700, .45, 14]].map(([x, k, r]) => `<ellipse cx="${x}" cy="${y0 + P.h * k}" rx="${r}" ry="${r * .7}" fill="#a87a4a" opacity=".45"/>`).join('')}
  <path d="M${595 + P.wt * .4},${y0 - 10} L${595 + P.wt * .95},${y0 + 60} L${595 + P.wt * .85},${y0 + 250} L${595 + P.wt * .55},${y0 + 200}Z" fill="#e8e0ce" stroke="${TKc}" stroke-width="7"/>`;
// camiseta de tirantes (los que cavan): camiseta blanca sudada, tirantes, pantalón corto
ROPA.tirantes2 = (P, y0, y1) => { const by = y0 + P.h * .58;
  return `<rect x="100" y="${by}" width="1000" height="${y1 - by + 200}" fill="${PAL82.DRILL[1]}"/>
  <path d="M${595 - 110},${y0 - 6} Q595,${y0 + 120} ${595 + 110},${y0 - 6}" fill="#f2dcc0" stroke="${TKc}" stroke-width="8"/>
  ${[-1, 1].map(sd => `<path d="M${595 + sd * P.wt * .55},${y0 - 10} L${595 + sd * 120},${by + 10}" stroke="#6a5038" stroke-width="30"/>`).join('')}
  <ellipse cx="600" cy="${y0 + P.h * .32}" rx="${P.wm * .35}" ry="70" fill="#c8b490" opacity=".4"/>
  <rect x="120" y="${by}" width="960" height="40" fill="#8a6c48" stroke="${TKc}" stroke-width="7"/><path d="M595,${by + 40} L595,${y1 + 40}" stroke="${TKc}" stroke-width="7" opacity=".6"/>${_pliegues(P, y0, y1, by, '#a8a090')}${_cos(`M${595 - 110},${y0 + 4} Q595,${y0 + 132} ${595 + 110},${y0 + 4}`, .4)}` + _fin(P, y0, y1, by, PAL82.TIRAS); };
// guerrera tropical enemiga: cuello abierto con camisa, 4 bolsillos, cinturón de cuero marrón; el jefe lleva bufanda
function _trop(P, y0, y1, bufanda) { const c = window.__ROPAC || PAL82.TROP, W = P.wt * .6, by = y0 + P.h * .62;
  return `<path d="M${595 - 110},${y0 - 6} L595,${y0 + 120} L${595 + 110},${y0 - 6}" fill="#cfc4a0" stroke="${TKc}" stroke-width="8"/>
  ${[-1, 1].map(sd => `<path d="M595,${y0 + 120} L${595 + sd * 140},${y0 - 4} L${595 + sd * 210},${y0 + 70} L${595 + sd * 60},${y0 + 200}Z" fill="${c[2]}" stroke="${TKc}" stroke-width="8"/>`).join('')}
  ${[[-1, .22], [1, .22], [-1, .78], [1, .78]].map(([sd, k]) => `<rect x="${595 + sd * W * .6 - 62}" y="${y0 + P.h * k - (k > .5 ? 60 : 0)}" width="124" height="${k > .5 ? 126 : 104}" rx="8" fill="${c[1]}" stroke="${TKc}" stroke-width="7"/><path d="M${595 + sd * W * .6 - 66},${y0 + P.h * k - (k > .5 ? 60 : 0)} l132,0 l-10,36 l-112,0Z" fill="${c[0]}" stroke="${TKc}" stroke-width="6"/>`).join('')}
  ${[0, 1, 2, 3].map(i => `<circle cx="595" cy="${y0 + 220 + i * 90}" r="12" fill="#5a5038" stroke="${TKc}" stroke-width="4"/>`).join('')}
  ${_pliegues(P, y0, y1, by, c[3])}${_cos(`M${595 + 24},${y0 + 200} L${595 + 24},${by - 4}`)}<rect x="120" y="${by}" width="960" height="56" fill="#5a3a22" stroke="${TKc}" stroke-width="8"/>${_cos(`M120,${by + 12} L1080,${by + 12} M120,${by + 44} L1080,${by + 44}`, .35)}<rect x="${595 - 38}" y="${by - 4}" width="76" height="64" rx="6" fill="#a8a490" stroke="${TKc}" stroke-width="6"/>
  ${bufanda ? `<path d="M${595 - 140},${y0 - 6} Q595,${y0 + 80} ${595 + 140},${y0 - 6} L${595 + 120},${y0 + 46} Q595,${y0 + 120} ${595 - 120},${y0 + 46}Z" fill="#e8e2d0" stroke="${TKc}" stroke-width="8"/><path d="M${595 - 60},${y0 + 70} L${595 - 110},${y0 + 330} L${595 - 40},${y0 + 320} L${595 - 10},${y0 + 80}Z" fill="#dcd4c0" stroke="${TKc}" stroke-width="7"/>` : ''}` + _fin(P, y0, y1, by, c); }
ROPA.trop = (P, y0, y1) => _trop(P, y0, y1, false);
ROPA.tropJefe = (P, y0, y1) => _trop(P, y0, y1, true);
// ---------- ESTILO DE LA ROPA (13-12-2026, copiado de la referencia del pincho: «la ropa tiene mucho estilo, se nota que tiene realismo dentro del mundo») ----------
// Lo que hace que su ropa parezca de verdad: 1) VOLUMEN (la prenda tiene luz arriba-izquierda y sombra en el borde y abajo, no es un color plano);
// 2) sombras de contacto (bajo el cuello, bajo el cinturón, bajo las tapas de los bolsillos); 3) pliegues donde la tela se dobla (sobre el cinturón,
// en las axilas, en la entrepierna); 4) costuras punteadas; 5) EQUIPO colgado (correaje, cartucheras, cantimplora, funda de pistola);
// 6) un PARCHE/insignia de color en el pecho o la manga y hombreras con botón. Todo recortado a la silueta del cuerpo.
let _RID = 0;
function _vol(P, y0, y1, c) { const id = 'rv' + (++_RID), by = y0 + P.h * .58, W = Math.max(P.wt, P.wm);
  return `<defs><radialGradient id="${id}" cx=".36" cy=".26" r=".85"><stop offset="0" stop-color="#fff" stop-opacity=".2"/><stop offset=".42" stop-color="#fff" stop-opacity="0"/><stop offset=".78" stop-color="#1a1008" stop-opacity=".12"/><stop offset="1" stop-color="#1a1008" stop-opacity=".38"/></radialGradient>
  <linearGradient id="${id}v" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a1008" stop-opacity="0"/><stop offset=".7" stop-color="#1a1008" stop-opacity="0"/><stop offset="1" stop-color="#1a1008" stop-opacity=".3"/></linearGradient>
  <pattern id="${id}t" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><path d="M0,0 L0,14" stroke="#1a1008" stroke-width="3" opacity=".07"/></pattern></defs>
  <rect x="${595 - W - 40}" y="${y0 - 40}" width="${2 * W + 80}" height="${P.h + 120}" fill="url(#${id}t)"/>
  <rect x="${595 - W - 40}" y="${y0 - 40}" width="${2 * W + 80}" height="${P.h + 120}" fill="url(#${id})"/>
  <rect x="${595 - W - 40}" y="${y0 - 40}" width="${2 * W + 80}" height="${P.h + 120}" fill="url(#${id}v)"/>
  <ellipse cx="595" cy="${y0 + 8}" rx="${P.wt * .75}" ry="46" fill="#1a1008" opacity=".22"/>`; }
// pliegues de la tela: blusón que cae sobre el cinturón, axilas y entrepierna
function _pliegues(P, y0, y1, by, col) { const k = `stroke="${col}" stroke-width="8" fill="none" stroke-linecap="round" opacity=".5"`;
  return [-1, 1].map(sd => `<path d="M${595 + sd * P.wt * .78},${y0 + 150} q${-sd * 50},70 ${-sd * 40},150" ${k}/><path d="M${595 + sd * P.wt * .9},${y0 + 190} q${-sd * 30},40 ${-sd * 20},90" ${k}/>
   <path d="M${595 + sd * 60},${by - 10} q${sd * 30},-40 ${sd * 90},-46" ${k}/><path d="M${595 + sd * 200},${by - 6} q${sd * 20},-30 ${sd * 60},-34" ${k}/>
   <path d="M${595 + sd * 30},${y1 - 120} q${sd * 40},20 ${sd * 60},90" ${k}/>`).join('')
  + `<rect x="100" y="${by + 54}" width="1000" height="26" fill="#1a1008" opacity=".22"/>`; }
// costura punteada siguiendo un camino
const _cos = (d, op = .55) => `<path d="${d}" stroke="#2a1c10" stroke-width="5" stroke-dasharray="14 12" fill="none" opacity="${op}"/>`;
// EQUIPO (CAST.equip): 'hombreras', 'parche:color1:color2', 'correaje' (cruzado), 'tirantes' (dos tirantes de lona), 'cartucheras', 'cantimplora', 'funda', 'galonesJefe', 'medalla'
function _equipo(P, y0, y1, by, eq) { let s = ''; const W = P.wt;
  for (const e of eq) { const [t, a, b] = e.split(':');
    if (t === 'hombreras') s += [-1, 1].map(sd => `<path d="M${595 + sd * W * .38},${y0 + 4} L${595 + sd * W * .96},${y0 + 52} L${595 + sd * W * .94},${y0 + 104} L${595 + sd * W * .36},${y0 + 60}Z" fill="${a || '#00000022'}" stroke="${TKc}" stroke-width="7" stroke-linejoin="round" opacity=".95"/><circle cx="${595 + sd * W * .48}" cy="${y0 + 40}" r="10" fill="#8a7450" stroke="${TKc}" stroke-width="4"/>${b ? [0, 1].map(i => `<path d="M${595 + sd * (W * .64 + i * 70)},${y0 + 50 + i * 6} l12,-20 l12,20 l-12,10Z" fill="${b}" stroke="${TKc}" stroke-width="3"/>`).join('') : ''}`).join('');
    if (t === 'parche') { const x = 595 - W * .62, y = y0 + 120; s += `<g transform="translate(${x},${y}) rotate(-6)"><rect x="-62" y="-40" width="124" height="80" rx="10" fill="${a}" stroke="${TKc}" stroke-width="8"/><path d="M-62,-6 L62,-6 L62,10 L-62,10Z" fill="${b}"/><rect x="-62" y="-40" width="124" height="80" rx="10" fill="none" stroke="#fff" stroke-width="3" opacity=".35" transform="scale(.86)"/></g>`; }
    if (t === 'correaje') s += `<path d="M${595 + W * .72},${y0 + 10} L${595 - P.wm * .55},${by + 10}" stroke="#4a3220" stroke-width="40"/><path d="M${595 + W * .72},${y0 + 10} L${595 - P.wm * .55},${by + 10}" stroke="#6a4a30" stroke-width="22"/>${_cos(`M${595 + W * .72 - 12},${y0 + 14} L${595 - P.wm * .55 - 12},${by + 14}`, .5)}<circle cx="${595 + W * .2}" cy="${y0 + (by - y0) * .4}" r="13" fill="#c8a848" stroke="${TKc}" stroke-width="5"/>`;
    if (t === 'tirantes') s += [-1, 1].map(sd => `<path d="M${595 + sd * W * .55},${y0} L${595 + sd * W * .42},${by + 8}" stroke="${a || '#c8b488'}" stroke-width="34"/><path d="M${595 + sd * W * .55},${y0} L${595 + sd * W * .42},${by + 8}" stroke="#2a1c10" stroke-width="34" opacity=".18" stroke-dasharray="4 26"/><rect x="${595 + sd * W * .48 - 16}" y="${y0 + (by - y0) * .45}" width="32" height="22" rx="4" fill="#9a9488" stroke="${TKc}" stroke-width="4"/>`).join('');
    if (t === 'cartucheras') s += [-1, 1].map(sd => `<rect x="${595 + sd * P.wm * .5 - 62}" y="${by - 92}" width="124" height="104" rx="12" fill="${a || '#c8b488'}" stroke="${TKc}" stroke-width="7"/><path d="M${595 + sd * P.wm * .5 - 64},${by - 92} l128,0 l-6,40 l-116,0Z" fill="${b || '#b4a074'}" stroke="${TKc}" stroke-width="6"/><circle cx="${595 + sd * P.wm * .5}" cy="${by - 60}" r="8" fill="#8a8478"/>`).join('');
    if (t === 'cantimplora') { const x = 595 + P.wb * .72, y = by + 120; s += `<g transform="translate(${x},${y}) rotate(-8)"><ellipse cx="0" cy="0" rx="62" ry="92" fill="#7a8a6a" stroke="${TKc}" stroke-width="8"/><ellipse cx="-16" cy="-24" rx="18" ry="34" fill="#fff" opacity=".18"/><rect x="-18" y="-112" width="36" height="28" rx="6" fill="#4a4a42" stroke="${TKc}" stroke-width="6"/><path d="M-60,-10 L60,-10" stroke="#5a4a32" stroke-width="16" opacity=".8"/></g>`; }
    if (t === 'funda') { const x = 595 - P.wb * .7, y = by + 110; s += `<g transform="translate(${x},${y}) rotate(10)"><path d="M-50,-70 L50,-70 L44,90 C30,120 -30,120 -44,90Z" fill="#4a2e1c" stroke="${TKc}" stroke-width="8"/><path d="M-54,-70 L54,-70 L50,-20 L-50,-20Z" fill="#5e3c24" stroke="${TKc}" stroke-width="6"/><circle cx="0" cy="-36" r="9" fill="#c8a848"/></g>`; }
    if (t === 'medalla') s += `<g transform="translate(${595 + W * .6},${y0 + 150})"><rect x="-56" y="-16" width="112" height="30" fill="#c83a2a" stroke="${TKc}" stroke-width="5"/><rect x="-18" y="-16" width="36" height="30" fill="#e8d8a0"/><path d="M0,14 L0,40" stroke="#c83a2a" stroke-width="16"/><circle cx="0" cy="56" r="22" fill="#d8b040" stroke="${TKc}" stroke-width="6"/></g>`;
  }
  return s; }
const _fin = (P, y0, y1, by, c) => _equipo(P, y0, y1, by, window.__EQUIP || []) + _vol(P, y0, y1, c);
// ---------- GORROS ----------
// volumen de los gorros (como los de la referencia: luz arriba a la izquierda, borde oscuro)
const _hg = (gid, c0, c1, c2) => `<defs><radialGradient id="${gid}" cx=".34" cy=".22" r=".95"><stop offset="0" stop-color="${c0}"/><stop offset=".5" stop-color="${c1}"/><stop offset="1" stop-color="${c2}"/></radialGradient></defs>`;
// salacot (casco colonial de corcho) con banda de tela plegada; c = paleta
function salacot(id, c) { return `<defs><radialGradient id="${id}Sa" cx=".35" cy=".25" r=".9"><stop offset="0" stop-color="${c[5]}"/><stop offset=".45" stop-color="${c[0]}"/><stop offset="1" stop-color="${c[2]}"/></radialGradient></defs>
  <path d="M120,575 C140,520 1040,520 1060,575 C1080,625 940,650 590,652 C240,650 100,625 120,575Z" fill="${c[1]}" stroke="${TKc}" stroke-width="16"/>
  <path d="M250,568 C240,330 400,210 590,205 C780,210 940,330 930,568 C780,600 400,600 250,568Z" fill="url(#${id}Sa)" stroke="${TKc}" stroke-width="16"/>
  <path d="M262,500 C420,540 760,540 918,500 L926,566 C770,600 410,600 254,566Z" fill="${c[2]}" stroke="${TKc}" stroke-width="10"/>
  ${[330, 420, 510, 600, 690, 780, 860].map(x => `<path d="M${x},${505 + Math.abs(x - 590) * .06} L${x + 18},${580 - Math.abs(x - 590) * .05}" stroke="${c[3]}" stroke-width="5" opacity=".5"/>`).join('')}
  <path d="M340,420 C400,320 480,270 580,262" stroke="#fff" stroke-width="18" fill="none" stroke-linecap="round" opacity=".4"/>
  <circle cx="590" cy="210" r="30" fill="${c[1]}" stroke="${TKc}" stroke-width="10"/>`; }
// quepis del desierto con cogotera blanca (sargento)
function quepis(id) { return _hg(id + "Qp", "#d4ba8a", "#a8895a", "#6a5232") + `<path d="M330,580 L360,300 C440,270 740,270 820,300 L850,580Z" fill="url(#${id}Qp)" stroke="${TKc}" stroke-width="16" stroke-linejoin="round"/>
  <ellipse cx="590" cy="300" rx="232" ry="40" fill="#bc9c6a" stroke="${TKc}" stroke-width="14"/>
  <path d="M350,470 L840,470" stroke="#6a4a2a" stroke-width="16"/>
  <path d="M310,580 C450,560 730,560 870,580 L880,640 C740,700 440,700 300,640Z" fill="#1c1a16" stroke="${TKc}" stroke-width="12"/>
  <path d="M390,610 C500,595 680,595 790,610" stroke="#5a5650" stroke-width="8" fill="none" opacity=".7"/>
  <circle cx="590" cy="410" r="34" fill="#d4b050" stroke="${TKc}" stroke-width="8"/><path d="M574,396 L590,384 L606,396" stroke="#fff6c8" stroke-width="6" fill="none"/><path d="M400,330 C420,300 470,290 520,290" stroke="#fff" stroke-width="14" fill="none" stroke-linecap="round" opacity=".3"/><path d="M380,640 C480,676 700,676 800,640" stroke="#fff" stroke-width="8" fill="none" opacity=".25"/>`; }
// turbante caqui (el soldado sij)
function turbante(id) { return `<defs><radialGradient id="${id}Tu" cx=".4" cy=".3" r=".85"><stop offset="0" stop-color="#e8d6ae"/><stop offset=".55" stop-color="#c8ae7e"/><stop offset="1" stop-color="#9a8058"/></radialGradient></defs>
  <path d="M215,610 C190,390 360,215 590,212 C820,215 990,390 965,610 C900,585 800,560 700,566 L590,640 L480,566 C380,560 280,585 215,610Z" fill="url(#${id}Tu)" stroke="${TKc}" stroke-width="16" stroke-linejoin="round"/>
  ${[0, 1, 2, 3].map(i => `<path d="M${250 + i * 30},${560 - i * 70} C${400},${470 - i * 80} ${520},${440 - i * 70} 590,${600 - i * 95}" stroke="#8a7048" stroke-width="9" fill="none" opacity=".65"/><path d="M${930 - i * 30},${560 - i * 70} C${780},${470 - i * 80} ${660},${440 - i * 70} 590,${600 - i * 95}" stroke="#8a7048" stroke-width="9" fill="none" opacity=".65"/>`).join('')}
  <path d="M360,330 C420,270 500,245 570,240" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round" opacity=".35"/>`; }
// pañuelo atado a la cabeza + gafas de motorista en la frente (el gordito)
function panueloGafas(id) { return _hg(id + "Pg", "#dcc496", "#b89a68", "#7a6040") + `<path d="M230,600 C215,400 370,260 590,258 C810,260 965,400 950,600 C800,570 380,570 230,600Z" fill="url(#${id}Pg)" stroke="${TKc}" stroke-width="16"/>
  ${[0, 1, 2, 3, 4, 5].map(i => `<path d="M${300 + i * 110},${300 + Math.abs(i - 2.5) * 40} L${300 + i * 110},590" stroke="#8a6e46" stroke-width="10" opacity=".55"/>`).join('')}
  ${[0, 1, 2].map(i => `<path d="M${250 + i * 10},${470 - i * 90} C450,${430 - i * 100} 730,${430 - i * 100} ${930 - i * 10},${470 - i * 90}" stroke="#8a6e46" stroke-width="10" fill="none" opacity=".55"/>`).join('')}
  <path d="M930,520 C1010,560 1060,640 1050,720 L990,700 C995,640 970,600 925,580Z" fill="#b89a68" stroke="${TKc}" stroke-width="12"/><path d="M940,540 C1020,520 1080,560 1090,620 L1030,630 C1010,590 980,570 935,570Z" fill="#a88a5a" stroke="${TKc}" stroke-width="12"/>
  <path d="M235,540 C420,500 760,500 945,540" stroke="#3a2a1a" stroke-width="30" fill="none"/>
  ${[470, 710].map(x => `<ellipse cx="${x}" cy="520" rx="82" ry="60" fill="#5a4630" stroke="${TKc}" stroke-width="10"/><ellipse cx="${x}" cy="520" rx="58" ry="40" fill="#a8d0d8" stroke="${TKc}" stroke-width="6"/><path d="M${x - 32},504 L${x - 6},496" stroke="#f4fbfc" stroke-width="10" stroke-linecap="round"/>`).join('')}
  <path d="M552,520 L628,520" stroke="#3a2a1a" stroke-width="18"/>`; }
// gorro de cocinero (de tela, abombado)
function gorroCocina(id) { return _hg(id + "Gc", "#ffffff", "#f4f0e6", "#c8c0b0") + `<path d="M300,580 L320,420 C220,400 210,260 330,240 C360,150 500,140 560,200 C620,130 780,150 800,240 C930,250 940,400 860,420 L880,580Z" fill="url(#${id}Gc)" stroke="${TKc}" stroke-width="16" stroke-linejoin="round"/>
  <path d="M300,520 C450,545 730,545 880,520 L880,585 C730,610 450,610 300,585Z" fill="#ebe6da" stroke="${TKc}" stroke-width="12"/>
  <path d="M440,300 C460,360 470,400 470,440 M720,300 C700,360 700,400 700,440" stroke="#d8d2c4" stroke-width="10" fill="none"/>`; }
// gorro cuartelero (barquito) — con auriculares para el radio
function cuartelero(id, c) { return _hg(id + "Cu", c[4], c[1], c[3]) + `<path d="M300,560 C320,470 380,410 470,400 L780,380 C860,400 900,470 890,560 C760,600 440,600 300,560Z" fill="url(#${id}Cu)" stroke="${TKc}" stroke-width="16" stroke-linejoin="round"/>
  <path d="M320,540 C470,560 720,560 880,540" stroke="${c[3]}" stroke-width="10" fill="none"/><path d="M470,400 L520,540" stroke="${c[3]}" stroke-width="8" opacity=".6"/>
  <circle cx="380" cy="510" r="22" fill="#c8b060" stroke="${TKc}" stroke-width="6"/>`; }
const auriculares = (id) => `<path d="M215,780 C190,470 360,330 590,330 C820,330 990,470 965,780" stroke="#2a2a2a" stroke-width="34" fill="none"/>
  ${[205, 975].map(x => `<ellipse cx="${x}" cy="800" rx="70" ry="100" fill="#3a3632" stroke="${TKc}" stroke-width="12"/><ellipse cx="${x}" cy="800" rx="36" ry="58" fill="#5a5650"/>`).join('')}
  <path d="M975,880 C990,1000 940,1100 860,1180" stroke="#2a2a2a" stroke-width="10" fill="none"/>`;
// sombrero australiano de ala ancha con un lado levantado (el que cava)
function slouch(id) { return `<path d="M110,610 C150,560 640,540 800,560 L860,330 C900,320 960,350 950,420 L900,600 C980,610 1000,640 980,660 C700,690 300,690 120,660 C90,650 90,625 110,610Z" fill="#9a7e56" stroke="${TKc}" stroke-width="16" stroke-linejoin="round"/>
  ${_hg(id + "Sl", "#ccb088", "#a8895e", "#6a5236")}<path d="M290,580 C280,380 420,300 590,300 C760,300 880,380 880,580 C740,610 430,610 290,580Z" fill="url(#${id}Sl)" stroke="${TKc}" stroke-width="16"/>
  <path d="M300,520 C450,550 740,550 875,520 L878,580 C740,610 440,610 298,580Z" fill="#5a4630" stroke="${TKc}" stroke-width="10"/>
  <path d="M590,310 C560,380 560,440 590,470 C620,440 620,380 590,310Z" fill="#8a6e48" opacity=".7"/>
  <circle cx="900" cy="470" r="38" fill="#d8b860" stroke="${TKc}" stroke-width="8"/>`; }
// pañuelo de cuatro nudos en la cabeza (el otro que cava)
function cuatroNudos(id) { return _hg(id + "Cn", "#ffffff", "#eee8dc", "#bcb4a4") + `<path d="M250,600 C240,420 380,320 590,318 C800,320 940,420 930,600 C780,575 400,575 250,600Z" fill="url(#${id}Cn)" stroke="${TKc}" stroke-width="16"/>
  ${[[280, 560], [900, 560], [400, 360], [780, 360]].map(([x, y]) => `<path d="M${x},${y} l${x < 590 ? -50 : 50},-30 l${x < 590 ? 10 : -10},50Z" fill="#f2eee4" stroke="${TKc}" stroke-width="10"/><circle cx="${x}" cy="${y}" r="20" fill="#e2ddd0" stroke="${TKc}" stroke-width="8"/>`).join('')}`; }
// casco plato con funda de arpillera color arena (centinela)
function brodieArena(id) { const lg = typeof helmetLogo === 'function' ? helmetLogo(id) : ''; return brodie(id, ['#c8ae7c', '#b49a68', '#967c50', '#4a3a22', '#e0caa0', '#f0e2c0']).replace(lg, '') + `<g opacity=".7">${[...Array(10)].map((_, i) => `<path d="M${280 + i * 70},${560 - Math.sin(i / 9 * Math.PI) * 240} L${300 + i * 66},590" stroke="#7a6440" stroke-width="7"/>`).join('')}</g>`; }
// ENEMIGOS: gorra tropical de visera larga con gafas encima (el comandante) y sin gafas (soldado)
function gorraTrop(id, gafas) { return _hg(id + "Gt", "#c8be8a", "#a49a66", "#5e5634") + `<path d="M250,560 C240,400 380,300 590,296 C800,300 945,400 935,560 C800,590 380,590 250,560Z" fill="url(#${id}Gt)" stroke="${TKc}" stroke-width="16"/>
  <path d="M300,330 C420,280 760,280 880,330" stroke="#8a8052" stroke-width="10" fill="none"/>
  <path d="M290,550 C440,575 740,575 900,550 C900,610 860,660 590,670 C320,660 280,610 290,550Z" fill="#8a8052" stroke="${TKc}" stroke-width="14"/>
  <path d="M360,560 C330,640 400,700 590,712 C780,700 850,640 820,560" fill="#6e6640" stroke="${TKc}" stroke-width="12"/>
  ${gafas ? `<path d="M280,440 C440,410 740,410 905,440" stroke="#2a2218" stroke-width="28" fill="none"/>${[470, 710].map(x => `<ellipse cx="${x}" cy="430" rx="86" ry="64" fill="#4a3a28" stroke="${TKc}" stroke-width="10"/><ellipse cx="${x}" cy="430" rx="60" ry="42" fill="#d8b04a" opacity=".9" stroke="${TKc}" stroke-width="6"/><path d="M${x - 34},414 L${x - 8},406" stroke="#fff6d0" stroke-width="10" stroke-linecap="round"/>`).join('')}` : `<circle cx="590" cy="470" r="26" fill="#c8c0a0" stroke="${TKc}" stroke-width="7"/>`}<path d="M340,400 C380,340 450,315 530,308" stroke="#fff" stroke-width="14" fill="none" stroke-linecap="round" opacity=".28"/><path d="M380,630 C480,660 700,660 800,630" stroke="#fff" stroke-width="8" fill="none" opacity=".22"/>`; }
function salacotE(id) { return salacot(id, PAL82.TROP) + `<path d="M520,212 C540,180 640,180 660,212" fill="#786e42" stroke="${TKc}" stroke-width="10"/>`; }
// ---------- DETALLES DE CARA ----------
const bigoteManillar = (f) => { const g = _g(f), m = g.m || [595, 1000], y = Math.min(m[1], 1010) - 50, x = m[0] + lookSh();
  return `<path d="M${x},${y + 4} C${x - 70},${y - 40} ${x - 170},${y - 20} ${x - 220},${y + 10} C${x - 260},${y + 30} ${x - 290},${y - 10} ${x - 270},${y - 50} C${x - 300},${y - 10} ${x - 290},${y + 60} ${x - 220},${y + 52} C${x - 150},${y + 46} ${x - 70},${y + 40} ${x},${y + 30}
    C${x + 70},${y + 40} ${x + 150},${y + 46} ${x + 220},${y + 52} C${x + 290},${y + 60} ${x + 300},${y - 10} ${x + 270},${y - 50} C${x + 290},${y - 10} ${x + 260},${y + 30} ${x + 220},${y + 10} C${x + 170},${y - 20} ${x + 70},${y - 40} ${x},${y + 4}Z" fill="#a8582a" stroke="${TKc}" stroke-width="10" stroke-linejoin="round"/>
    <path d="M${x - 40},${y + 14} C${x - 100},${y} ${x - 160},${y + 6} ${x - 200},${y + 24}" stroke="#d07a44" stroke-width="9" fill="none" opacity=".7"/>`; };
// barba poblada negra v10 (el usuario: «sigue mal, se sale del círculo de la cabeza por fuera»). CAUSA REAL: pjT dibuja la cara (y faceTop)
// con bigEyes → transform translate(fdx,18)·scale 1.16 alrededor de (595,900), pero el círculo de la cabeza NO. Por eso la barba se
// dibuja en coordenadas de CABEZA (se deshace ese transform) y sale exactamente del círculo 590,775 r 375; la boca se pasa a ese espacio.
// Solo el bigote queda en espacio de cara (sigue a la boca).
const barbaPoblada = (f) => { const g = _g(f), m = g.m || [595, 1000], my0 = Math.min(m[1], 1010), mx0 = m[0] + lookSh();
  const lk = window.__LOOK || [0, 0], fdx = Math.max(-60, Math.min(60, lk[0] * 2.4)), K = 1.16;
  const INV = `translate(${(-fdx).toFixed(1)},-18) translate(595,900) scale(${(1 / K).toFixed(5)}) translate(-595,-900)`;   // inverso de translate(fdx,18)·T(595,900)·S(K)·T(-595,-900) aplicado por fuera
  const mx = 595 + (mx0 - 595) * K + fdx, my = 900 + (my0 - 900) * K + 18;   // boca en espacio de cabeza
  const R = 375, C = [590, 775], y0 = 562, dx = Math.sqrt(R * R - (y0 - C[1]) ** 2), L0 = C[0] - dx, R0 = C[0] + dx;
  // v12 (el usuario: «la barba sigue mal y se bugea»): el CONTORNO de la barba ya no depende de la boca de cada cara (al cambiar de
  // expresión la boca salta de sitio y el borde de la barba saltaba con ella). Contorno fijo (solo sigue la mirada, que es suave);
  // únicamente el hueco de la boca (H) sigue a la boca real.
  const bx = 595 + 25 * K + fdx, by = 900 + 46 * K + 18;   // boca media de sus dos caras (contento 656,930 · chulo 583,963 → 620,946) en espacio de cabeza
  const cxm = bx;
  const out = `M${L0.toFixed(1)},${y0} A${R},${R} 0 ${y0 < C[1] ? 1 : 0} 0 ${R0.toFixed(1)},${y0}`;
  const inner = ` L${C[0] + 318},${y0 + 6} C${C[0] + 348},700 ${C[0] + 346},790 ${C[0] + 322},860 C${C[0] + 300},910 ${cxm + 315},935 ${cxm + 255},968 C${cxm + 190},1000 ${bx + 230},${by - 24} ${bx + 165},${by - 42} C${bx + 90},${by - 60} ${bx - 90},${by - 60} ${bx - 165},${by - 42} C${bx - 230},${by - 24} ${cxm - 190},1000 ${cxm - 255},968 C${cxm - 315},935 ${C[0] - 300},910 ${C[0] - 322},860 C${C[0] - 346},790 ${C[0] - 348},700 ${C[0] - 318},${y0 + 6} L${L0.toFixed(1)},${y0}`;
  const P = out + inner + 'Z';
  // v14 (el usuario: «la barba sigue mal, la barba y la boca tienen que ir juntas»): la boca de la cara quedaba descolocada respecto al
  // hueco. Ahora la barba TAPA la boca de la cara y dibuja la suya propia dentro del hueco (piel opaca + boca), todo en el mismo sitio
  // fijo (bx,by): barba, hueco, boca y bigote se mueven siempre juntos. La boca sigue el gesto (contento/chulo) y se abre al hablar (__TALK).
  const H = ` M${bx - 100},${by + 18} C${bx - 100},${by + 88} ${bx + 100},${by + 88} ${bx + 100},${by + 18} C${bx + 64},${by - 4} ${bx - 64},${by - 4} ${bx - 100},${by + 18}Z`;
  const tk = Math.max(0, Math.min(1, window.__TALK || 0)), cy = by + 38;
  const boca = tk > .05 ? `<ellipse cx="${bx}" cy="${cy}" rx="${(46 - 10 * tk).toFixed(1)}" ry="${(10 + 22 * tk).toFixed(1)}" fill="#4a1c1c" stroke="${TKc}" stroke-width="9"/><ellipse cx="${bx}" cy="${(cy + 6 + 12 * tk).toFixed(1)}" rx="${(22 - 4 * tk).toFixed(1)}" ry="${(3 + 8 * tk).toFixed(1)}" fill="#c8504a"/>`
    : /contento|risa|sorpresa/.test(f) ? `<path d="M${bx - 62},${cy - 16} C${bx - 40},${cy + 28} ${bx + 40},${cy + 28} ${bx + 62},${cy - 16} Q${bx},${cy - 6} ${bx - 62},${cy - 16}Z" fill="#4a1c1c" stroke="${TKc}" stroke-width="9" stroke-linejoin="round"/>`
    : `<path d="M${bx - 52},${cy + 4} Q${bx + 6},${cy + 14} ${bx + 58},${cy - 10}" stroke="${TKc}" stroke-width="12" fill="none" stroke-linecap="round"/>`;
  const cid = 'bbC' + Math.round(bx * 10) + '_' + Math.round(by) + '_' + Math.round(fdx * 10);
  const pelo = [...Array(28)].map((_, i) => { const u = i / 27, x = 240 + u * 700, a = (u - .5) * 1.1, yy = 880 + 300 * (1 - Math.cos(a * 2.2)) * .22 + (Math.abs(u - .5) < .2 ? 170 : 50), L = 60 + 40 * Math.abs(Math.sin(i * 2.3));
    return `<path d="M${x.toFixed(0)},${yy.toFixed(0)} q${(a * 30).toFixed(0)},${(L * .5).toFixed(0)} ${(a * 50).toFixed(0)},${L.toFixed(0)}" stroke="#4a4240" stroke-width="7" fill="none" stroke-linecap="round" opacity=".55"/>`; }).join('');
  return `<g transform="${INV}"><defs><clipPath id="${cid}"><path d="${P}${H}" clip-rule="evenodd"/></clipPath></defs>
   <path d="${P}${H}" fill="#1e1a18" fill-rule="evenodd"/>
   <g clip-path="url(#${cid})">${pelo}<path d="M300,900 C330,1000 390,1070 460,1105" stroke="#6a605c" stroke-width="12" fill="none" opacity=".4" stroke-linecap="round"/></g>
   <path d="${H}" fill="#f2e6d2"/>${boca}
   <path d="M${R0.toFixed(1)},${y0}${inner}${H}" fill="none" stroke="${TKc}" stroke-width="14" stroke-linejoin="round" stroke-linecap="round"/>
   <path d="${out}" fill="none" stroke="${TKc}" stroke-width="20" stroke-linecap="round"/>
   <path d="M${bx - 130},${by - 2} C${bx - 64},${by - 56} ${bx + 64},${by - 56} ${bx + 130},${by - 2} C${bx + 84},${by + 16} ${bx - 84},${by + 16} ${bx - 130},${by - 2}Z" fill="#1e1a18" stroke="${TKc}" stroke-width="9"/></g>`; };
const puro = (f) => { const g = _g(f), m = g.m || [595, 1000], x = m[0] + lookSh() + 70, y = Math.min(m[1], 1010) + 6;
  return `<g transform="translate(${x},${y}) rotate(12)"><rect x="0" y="-16" width="170" height="34" rx="14" fill="#6a3e1e" stroke="${TKc}" stroke-width="8"/><rect x="40" y="-16" width="26" height="34" fill="#c8302a"/><circle cx="170" cy="1" r="14" fill="#f08a3a"/>
   <path d="M180,-14 C200,-60 170,-90 200,-130 C230,-170 200,-200 220,-240" stroke="#d8d4cc" stroke-width="12" fill="none" opacity=".6" stroke-linecap="round"/></g>`; };
const cicatriz = (f) => `<g transform="translate(${lookSh()},0)"><path d="M720,900 L800,1010" stroke="#c87a6a" stroke-width="14" stroke-linecap="round"/>${[0, 1, 2].map(i => `<path d="M${735 + i * 26},${945 + i * 34} l30,-14" stroke="#c87a6a" stroke-width="8" stroke-linecap="round"/>`).join('')}</g>`;
const gafasRedondas = (f) => typeof gafas83 === 'function' ? gafas83(f, '#2a2018', false) : '';
// ---------- objetos de mano ----------
if (window.ACT && ACT.PROP) {
  ACT.PROP.pala = s => `<g transform="scale(${s})"><rect x="-10" y="-14" width="420" height="28" rx="10" fill="#9a7a50" stroke="${TKc}" stroke-width="9"/><path d="M400,-60 L560,-50 C590,-20 590,20 560,50 L400,60Z" fill="#7a7a74" stroke="${TKc}" stroke-width="10"/><path d="M-60,-30 L-10,-30 L-10,30 L-60,30Z" fill="#9a7a50" stroke="${TKc}" stroke-width="8"/></g>`;
  ACT.PROP.cucharon = s => `<g transform="scale(${s})"><rect x="-10" y="-10" width="360" height="20" rx="8" fill="#9a9a96" stroke="${TKc}" stroke-width="8"/><ellipse cx="380" cy="10" rx="56" ry="44" fill="#8a8a86" stroke="${TKc}" stroke-width="9"/></g>`;
  ACT.PROP.saco = s => `<g transform="scale(${s}) rotate(-80)"><path d="M-120,-80 C-80,-110 80,-110 120,-80 C140,0 130,90 100,110 C40,130 -40,130 -100,110 C-130,90 -140,0 -120,-80Z" fill="#e8dcc0" stroke="${TKc}" stroke-width="10"/><path d="M-90,-82 C-40,-60 40,-60 90,-82" stroke="#a8946c" stroke-width="10" fill="none"/></g>`;
  ACT.PROP.bidonP = s => `<g transform="scale(${s}) rotate(-90)"><rect x="-80" y="-30" width="160" height="200" rx="16" fill="#a8925e" stroke="${TKc}" stroke-width="10"/><path d="M-60,0 L60,150 M60,0 L-60,150" stroke="#7a6640" stroke-width="12"/><rect x="-40" y="-60" width="80" height="34" rx="8" fill="#8a7448" stroke="${TKc}" stroke-width="8"/></g>`;
}

// ===== GORROS v2 (14-12-2026, el usuario: «los gorros, cascos… están todos mal puestos») =====
// Antes eran tapas planas más anchas que la cabeza posadas encima. Ahora la copa ES el casquete de la cabeza (círculo 590,775 r375 + holgura)
// y la base es una curva que abraza la frente; los adornos van recortados dentro del gorro. Coordenadas de CABEZA (los gorros no se mueven con la mirada).
const _hx = (y, e = 0) => Math.sqrt(Math.max(0, (375 + e) ** 2 - (y - 775) ** 2));
const _cap = (yb, e = 10, sag = 30) => { const r = 375 + e, d = _hx(yb, e); return `M${(590 - d).toFixed(1)},${yb} A${r},${r} 0 0 1 ${(590 + d).toFixed(1)},${yb} Q590,${yb + 2 * sag} ${(590 - d).toFixed(1)},${yb}Z`; };
const _clip = (cid, d, inner) => `<defs><clipPath id="${cid}"><path d="${d}"/></clipPath></defs><g clip-path="url(#${cid})">${inner}</g>`;
quepis = function (id) { const b = 545, d = _hx(b, 6), t = 260; const body = `M${590 - d + 14},${b} L${590 - 250},${t} Q590,${t - 40} ${590 + 250},${t} L${590 + d - 14},${b} Q590,${b + 56} ${590 - d + 14},${b}Z`;
  return _hg(id + "Qp", "#d4ba8a", "#a8895a", "#6a5232") + `<path d="${body}" fill="url(#${id}Qp)" stroke="${TKc}" stroke-width="16" stroke-linejoin="round"/>
  <ellipse cx="590" cy="${t}" rx="250" ry="38" fill="#bc9c6a" stroke="${TKc}" stroke-width="14"/>
  ${_clip(id + 'QpC', body, `<path d="M200,${b - 70} Q590,${b - 20} 980,${b - 70}" stroke="#6a4a2a" stroke-width="16" fill="none"/><path d="M410,320 C430,300 470,292 520,292" stroke="#fff" stroke-width="14" fill="none" stroke-linecap="round" opacity=".3"/>`)}
  <path d="M${590 - d + 20},${b} Q590,${b + 56} ${590 + d - 20},${b} L${590 + d - 50},${b + 22} Q590,${b + 80} ${590 - d + 50},${b + 22}Z" fill="#1c1a16" stroke="${TKc}" stroke-width="12" stroke-linejoin="round"/>
  <circle cx="590" cy="400" r="34" fill="#d4b050" stroke="${TKc}" stroke-width="8"/><path d="M574,386 L590,374 L606,386" stroke="#fff6c8" stroke-width="6" fill="none"/>`; };
turbante = function (id) { const b = 556, d = _hx(b, 16), r = 391; const P = `M${590 - d},${b} A${r},${r} 0 0 1 ${590 + d},${b} Q${590 + 150},${b - 40} 590,${b + 22} Q${590 - 150},${b - 40} ${590 - d},${b}Z`;
  return `<defs><radialGradient id="${id}Tu" cx=".4" cy=".3" r=".85"><stop offset="0" stop-color="#e8d6ae"/><stop offset=".55" stop-color="#c8ae7e"/><stop offset="1" stop-color="#9a8058"/></radialGradient></defs>
  <path d="${P}" fill="url(#${id}Tu)" stroke="${TKc}" stroke-width="16" stroke-linejoin="round"/>
  ${_clip(id + 'TuC', P, [0, 1, 2, 3, 4].map(i => `<path d="M${180 + i * 20},${640 - i * 70} C400,${520 - i * 80} 520,${480 - i * 70} 600,${650 - i * 90}" stroke="#8a7048" stroke-width="9" fill="none" opacity=".6"/><path d="M${1000 - i * 20},${640 - i * 70} C780,${520 - i * 80} 660,${480 - i * 70} 580,${650 - i * 90}" stroke="#8a7048" stroke-width="9" fill="none" opacity=".6"/>`).join('') + `<path d="M380,440 C430,410 500,400 570,398" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round" opacity=".35"/>`)}`; };
panueloGafas = function (id) { const P = _cap(565, 10, 14), d = _hx(565, 10), sy = 505, sd = _hx(sy, 10);
  return _hg(id + "Pg", "#dcc496", "#b89a68", "#7a6040") + `<path d="M${590 + d - 30},555 C${590 + d + 50},565 ${590 + d + 90},625 ${590 + d + 80},695 L${590 + d + 24},677 C${590 + d + 26},625 ${590 + d + 6},595 ${590 + d - 40},577Z" fill="#b89a68" stroke="${TKc}" stroke-width="12" stroke-linejoin="round"/>
  <path d="${P}" fill="url(#${id}Pg)" stroke="${TKc}" stroke-width="16"/>
  ${_clip(id + 'PgC', P, [0, 1, 2, 3, 4, 5].map(i => `<path d="M${330 + i * 104},${330 + Math.abs(i - 2.5) * 40} L${330 + i * 104},640" stroke="#8a6e46" stroke-width="10" opacity=".5"/>`).join('') + [0, 1].map(i => `<path d="M200,${480 - i * 90} Q590,${420 - i * 100} 980,${480 - i * 90}" stroke="#8a6e46" stroke-width="10" fill="none" opacity=".5"/>`).join('') + `<path d="M${590 - sd},${sy} Q590,${sy + 40} ${590 + sd},${sy}" stroke="#3a2a1a" stroke-width="30" fill="none"/>`)}
  <path d="M${590 + d - 10},571 m-26,0 a26,22 0 1,0 52,0 a26,22 0 1,0 -52,0" fill="#a88a5a" stroke="${TKc}" stroke-width="10"/>
  ${[470, 710].map(x => `<ellipse cx="${x}" cy="${sy + 12}" rx="80" ry="58" fill="#5a4630" stroke="${TKc}" stroke-width="10"/><ellipse cx="${x}" cy="${sy + 12}" rx="56" ry="38" fill="#a8d0d8" stroke="${TKc}" stroke-width="6"/><path d="M${x - 30},${sy - 4} L${x - 6},${sy - 12}" stroke="#f4fbfc" stroke-width="10" stroke-linecap="round"/>`).join('')}
  <path d="M552,${sy + 14} L628,${sy + 14}" stroke="#3a2a1a" stroke-width="18"/>`; };
gorroCocina = function (id) { const a = 500, b = 552, da = _hx(a, 12), db = _hx(b, 12);
  return _hg(id + "Gc", "#ffffff", "#f4f0e6", "#c8c0b0") + `<path d="M${590 - da + 20},${a + 10} L300,380 C200,360 200,210 330,190 C360,100 500,90 560,150 C620,80 780,100 800,190 C940,200 950,360 880,380 L${590 + da - 20},${a + 10}Z" fill="url(#${id}Gc)" stroke="${TKc}" stroke-width="16" stroke-linejoin="round"/>
  <path d="M${590 - da},${a} Q590,${a + 50} ${590 + da},${a} L${590 + db},${b} Q590,${b + 40} ${590 - db},${b}Z" fill="#ebe6da" stroke="${TKc}" stroke-width="12" stroke-linejoin="round"/>
  <path d="M440,260 C460,320 470,360 470,410 M720,260 C700,320 700,360 700,410" stroke="#d8d2c4" stroke-width="10" fill="none"/>`; };
cuartelero = function (id, c) { const b = 560, d = _hx(b, 8); const P = `M${590 - d},${b} C${590 - d + 20},470 ${590 - 200},400 470,385 L800,372 C880,400 ${590 + d - 10},480 ${590 + d},${b} Q590,${b + 36} ${590 - d},${b}Z`;
  return _hg(id + "Cu", c[4], c[1], c[3]) + `<path d="${P}" fill="url(#${id}Cu)" stroke="${TKc}" stroke-width="16" stroke-linejoin="round"/>
  ${_clip(id + 'CuC', P, `<path d="M200,${b - 26} Q590,${b + 20} 980,${b - 26}" stroke="${c[3]}" stroke-width="10" fill="none"/><path d="M470,385 L520,${b + 20}" stroke="${c[3]}" stroke-width="8" opacity=".6"/>`)}
  <circle cx="380" cy="${b - 40}" r="22" fill="#c8b060" stroke="${TKc}" stroke-width="6"/>`; };
const auricularesV2 = (id) => `<path d="M206,810 A385,385 0 0 1 974,810" stroke="#2a2a2a" stroke-width="34" fill="none"/>
  ${[206, 974].map(x => `<ellipse cx="${x}" cy="815" rx="62" ry="96" fill="#3a3632" stroke="${TKc}" stroke-width="12"/><ellipse cx="${x}" cy="815" rx="32" ry="56" fill="#5a5650"/>`).join('')}
  <path d="M974,900 C990,1000 940,1100 860,1180" stroke="#2a2a2a" stroke-width="10" fill="none"/>`;
slouch = function (id) { const b = 545, d = _hx(b, 14); const crown = `M${590 - d + 10},${b} C${590 - d + 10},400 420,300 590,296 C760,300 ${590 + d - 10},400 ${590 + d - 10},${b} Q590,${b + 30} ${590 - d + 10},${b}Z`;
  return `<path d="M100,${b + 10} C150,${b - 30} 1030,${b - 30} 1080,${b + 10} C1100,${b + 40} 900,${b + 52} 590,${b + 54} C280,${b + 52} 80,${b + 40} 100,${b + 10}Z" fill="#9a7e56" stroke="${TKc}" stroke-width="16" stroke-linejoin="round"/>
  ${_hg(id + "Sl", "#ccb088", "#a8895e", "#6a5236")}<path d="${crown}" fill="url(#${id}Sl)" stroke="${TKc}" stroke-width="16"/>
  ${_clip(id + 'SlC', crown, `<path d="M200,${b - 70} Q590,${b - 20} 980,${b - 70} L980,${b + 60} L200,${b + 60}Z" fill="#5a4630"/><path d="M200,${b - 70} Q590,${b - 20} 980,${b - 70}" stroke="${TKc}" stroke-width="10" fill="none"/>`)}
  <path d="M590,310 C560,380 560,440 590,470 C620,440 620,380 590,310Z" fill="#8a6e48" opacity=".7"/>
  <path d="M${590 + d - 30},${b - 10} L960,380 C990,370 1030,400 1020,440 L1000,${b + 10}Z" fill="#9a7e56" stroke="${TKc}" stroke-width="14" stroke-linejoin="round"/>
  <circle cx="985" cy="470" r="34" fill="#d8b860" stroke="${TKc}" stroke-width="8"/>`; };
cuatroNudos = function (id) { const b = 565, P = _cap(b, 8, 14), d = _hx(b, 8);
  return _hg(id + "Cn", "#ffffff", "#eee8dc", "#bcb4a4") + `${[-1, 1].map(sd => `<path d="M${590 + sd * (d - 20)},${b - 6} l${sd * 46},34 l${-sd * 6},44 l${-sd * 40},-40Z" fill="#f2eee4" stroke="${TKc}" stroke-width="10" stroke-linejoin="round"/>`).join('')}
  <path d="${P}" fill="url(#${id}Cn)" stroke="${TKc}" stroke-width="16"/>
  ${_clip(id + 'CnC', P, `<path d="M330,420 Q590,370 850,420" stroke="#d4ccbc" stroke-width="8" fill="none"/><path d="M590,400 L590,${b + 30}" stroke="#d4ccbc" stroke-width="8"/>`)}
  ${[-1, 1].map(sd => `<circle cx="${590 + sd * (d - 14)}" cy="${b - 4}" r="22" fill="#e2ddd0" stroke="${TKc}" stroke-width="8"/>`).join('')}`; };
gorraTrop = function (id, gafas) { const b = 545, P = _cap(b, 12, 14), d = _hx(b, 12);
  return _hg(id + "Gt", "#c8be8a", "#a49a66", "#5e5634") + `<path d="${P}" fill="url(#${id}Gt)" stroke="${TKc}" stroke-width="16"/>
  ${_clip(id + 'GtC', P, `<path d="M200,${b - 40} Q590,${b + 10} 980,${b - 40}" stroke="#8a8052" stroke-width="12" fill="none"/><path d="M590,420 L590,${b + 30}" stroke="#8a8052" stroke-width="8" opacity=".6"/>` + `<path d="M380,470 C420,420 470,400 540,392" stroke="#fff" stroke-width="14" fill="none" stroke-linecap="round" opacity=".28"/>` + (gafas ? `<path d="M200,450 Q590,400 980,450" stroke="#2a2218" stroke-width="26" fill="none"/>` : ''))}
  <path d="M${590 - d + 30},${b + 2} Q590,${b + 30} ${590 + d - 30},${b + 2} Q${590 + d - 50},${b + 44} 590,${b + 62} Q${590 - d + 50},${b + 44} ${590 - d + 30},${b + 2}Z" fill="#6e6640" stroke="${TKc}" stroke-width="12" stroke-linejoin="round"/>
  ${gafas ? [470, 710].map(x => `<ellipse cx="${x}" cy="432" rx="80" ry="58" fill="#4a3a28" stroke="${TKc}" stroke-width="10"/><ellipse cx="${x}" cy="432" rx="56" ry="38" fill="#d8b04a" opacity=".9" stroke="${TKc}" stroke-width="6"/><path d="M${x - 32},416 L${x - 8},408" stroke="#fff6d0" stroke-width="10" stroke-linecap="round"/>`).join('') : `<circle cx="590" cy="470" r="24" fill="#c8c0a0" stroke="${TKc}" stroke-width="7"/>`}`; };
// ---------- REPARTO 85 ----------
Object.assign(CAST82, {
  // EL BAILARÍN: altísimo y larguirucho, salacot que le queda grande, pañuelo rojo (SIN coloretes: el usuario no los quiere nunca)
  bl: { tipo: 'flaco', equip: ['hombreras', 'parche:#c8322a:#1c2a5a', 'cantimplora'], ropa: 'drillPan', pal: 'DRILL', H: 1.94, medidas: { wt: 150, wm: 150, wb: 138, h: 860, pierna: 920, lx: 44 }, sleeve: '#d6bc8c',
    hat: id => `<g transform="translate(0,-40) rotate(-7,590,600) scale(1.08) translate(-45,-20)">${salacot(id, PAL82.DRILL)}</g>` },
  // SARGENTO: bajito y ancho como un armario, quepis con cogotera, bigote de manillar pelirrojo
  sx: { tipo: 'fuerte', equip: ['hombreras', 'parche:#c8322a:#1c2a5a', 'correaje', 'cartucheras:#c8b488:#b4a074', 'funda'], ropa: 'drillSarg', pal: 'DRILL2', H: 1.84, medidas: { wt: 380, wm: 340, wb: 270, h: 800, pierna: 620, lx: 100 }, sleeve: '#bc9c6a',
    hat: id => quepis(id), faceTop: (id, f) => bigoteManillar(f) },
  // EL SIJ: alto y sereno, turbante, barba negra poblada
  sk: { tipo: 'normal', equip: ['hombreras', 'parche:#c8322a:#1c2a5a', 'tirantes', 'cartucheras', 'cantimplora'], ropa: 'drill', pal: 'DRILL', H: 1.82, medidas: { wt: 240, wm: 240, wb: 220, h: 800, pierna: 640 }, sleeve: '#d6bc8c',
    hat: id => turbante(id), faceTop: (id, f) => barbaPoblada(f) },
  // EL GORDITO: bajo y redondo, pañuelo en la cabeza y gafas de motorista en la frente
  gd: { tipo: 'gordo', equip: ['hombreras', 'parche:#c8322a:#1c2a5a', 'cartucheras', 'cantimplora'], ropa: 'drill', pal: 'DRILL', H: 1.74, medidas: { pierna: 500 }, sleeve: '#d6bc8c', hat: id => panueloGafas(id) },
  // FONDO: cocinero, radiotelegrafista, dos cavando, centinela
  co: { tipo: 'pera', equip: [], ropa: 'cocina', pal: 'DRILL', H: 1.76, medidas: { pierna: 600 }, sleeve: '#d6bc8c', hat: id => gorroCocina(id) },
  rd: { tipo: 'flaco', equip: ['hombreras', 'parche:#c8322a:#1c2a5a'], ropa: 'drill', pal: 'DRILL', H: 1.82, sleeve: '#d6bc8c', hat: id => cuartelero(id, PAL82.DRILL2) + auricularesV2(id), faceTop: (id, f) => gafasRedondas(f) },
  ca: { tipo: 'fuerte', equip: ['cantimplora'], ropa: 'tirantes2', pal: 'TIRAS', H: 1.78, medidas: { wt: 330, wm: 290, wb: 220, h: 780, pierna: 600 }, hat: id => slouch(id) },
  cb: { tipo: 'normal', equip: [], ropa: 'tirantes2', pal: 'TIRAS', H: 1.78, hat: id => cuatroNudos(id) },
  cn: { tipo: 'pera', equip: ['hombreras', 'parche:#c8322a:#1c2a5a', 'tirantes', 'cartucheras'], ropa: 'drill', pal: 'DRILL2', H: 1.8, medidas: { pierna: 600 }, sleeve: '#bc9c6a', hat: id => `<g transform="translate(0,-70)">${brodieArena(id)}</g>` },
  // ENEMIGOS: el comandante (barrigón, gorra tropical con gafas, bufanda, puro) y dos soldados (salacot / gorra)
  ce: { tipo: 'pera', equip: ['hombreras:#6e6640:#d8b040', 'parche:#2e4a2a:#d8b040', 'correaje', 'funda', 'medalla'], ropa: 'tropJefe', pal: 'TROP', H: 1.82, medidas: { wt: 210, wm: 360, wb: 330, h: 820, pierna: 620 }, sleeve: '#a49a66',
    hat: id => gorraTrop(id, true), faceTop: (id, f) => puro(f) + cicatriz(f) },
  ea: { tipo: 'flaco', equip: ['hombreras', 'parche:#2e4a2a:#d8b040', 'tirantes:#8a7c50', 'cartucheras:#786e42:#8a8052', 'cantimplora'], ropa: 'trop', pal: 'TROP2', H: 1.86, sleeve: '#b8a878', hat: id => `<g transform="translate(0,-60)">${salacotE(id)}</g>` },
  eb: { tipo: 'normal', equip: ['hombreras', 'parche:#2e4a2a:#d8b040', 'tirantes:#786e42', 'cartucheras:#786e42:#8a8052', 'cantimplora'], ropa: 'trop', pal: 'TROP', H: 1.78, medidas: { wm: 300, wb: 260, pierna: 600 }, sleeve: '#a49a66', hat: id => gorraTrop(id, false) },
});
