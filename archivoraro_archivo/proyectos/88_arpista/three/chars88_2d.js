// chars88_2d.js — REPARTO NUEVO DEL 86 (el dormilón, trinchera de otoño 1916). Nadie repetido de otros vídeos.
// Mismo estilo de dibujo (pjT: cabeza redonda blanca, cuerpo-prenda, caras de calco aprobadas, contorno negro). Ropa CON ESTILO (volumen,
// pliegues, costuras, equipo colgado, parches) usando las ayudas de chars85_2d.js (_vol, _pliegues, _cos, _equipo, _fin, _hg).
// Se carga DESPUÉS de chars82.js, chars83_2d.js y chars85_2d.js. Cabeza: círculo (590,775) r 375; ojos ≈ (512,848)/(698,848); boca ≈ (595,1000).
Object.assign(PAL82, {
  OLIVA: ['#a89a62', '#968852', '#7a6c3c', '#3e361c', '#c4b682', '#ddd0a2'],     // guerrera caqui-oliva (los nuestros)
  OLIVA2: ['#9a8a58', '#887a4a', '#6c5e34', '#362e18', '#b8a874', '#d2c49a'],    // sargento (más oscura)
  CAPOTE: ['#8e7a56', '#7c6a48', '#62523a', '#30281c', '#ac9874', '#c8b694'],    // capote largo del dormilón
  JERSEY: ['#6e5a48', '#5e4c3c', '#4a3c30', '#241c16', '#8a7462', '#a8927e'],    // jersey de lana marrón
  FELD: ['#7e8478', '#6c7266', '#565c52', '#2a2e28', '#9aa094', '#b8beb2'],      // gris de campaña enemigo
  PIJAMA: ['#e8eef4', '#d4dce6', '#b8c4d2', '#5a6678', '#f4f8fc', '#ffffff'],    // pijama de rayas (en casa)
});
// ---------- ROPA ----------
// guerrera de la 1.ª GM: cuello alto cerrado, cuatro bolsillos con fuelle y tapa, botones de latón, cinturón de lona con hebilla, hombreras
function _guer86(P, y0, y1, c, extra = '') { const W = P.wt * .6, by = y0 + P.h * .6;
  return `<rect x="100" y="${by + 40}" width="1000" height="${y1 - by + 200}" fill="${c[1]}"/>
  <path d="M595,${by + 60} L595,${y1 + 40}" stroke="${TKc}" stroke-width="7" opacity=".6"/>
  <path d="M${595 - 128},${y0 - 10} C${595 - 90},${y0 + 60} ${595 + 90},${y0 + 60} ${595 + 128},${y0 - 10} L${595 + 118},${y0 + 46} C${595 + 70},${y0 + 96} ${595 - 70},${y0 + 96} ${595 - 118},${y0 + 46}Z" fill="${c[2]}" stroke="${TKc}" stroke-width="8"/>
  <path d="M595,${y0 + 70} L595,${by}" stroke="${TKc}" stroke-width="8"/>
  ${[0, 1, 2, 3].map(i => `<circle cx="${595 + 26}" cy="${y0 + 120 + i * (by - y0 - 150) / 3}" r="13" fill="#d4b04a" stroke="${TKc}" stroke-width="5"/><circle cx="${595 + 22}" cy="${y0 + 116 + i * (by - y0 - 150) / 3}" r="4" fill="#fff4c0"/>`).join('')}
  ${[-1, 1].map(sd => { const x = 595 + sd * W * .64, y = y0 + P.h * .17; return `<rect x="${x - 64}" y="${y}" width="128" height="116" rx="10" fill="${c[0]}" stroke="${TKc}" stroke-width="7"/><path d="M${x},${y + 30} L${x},${y + 116}" stroke="${c[3]}" stroke-width="5" opacity=".5"/>
    <path d="M${x - 70},${y - 4} L${x + 70},${y - 4} L${x + 62},${y + 40} C${x + 20},${y + 52} ${x - 20},${y + 52} ${x - 62},${y + 40}Z" fill="${c[1]}" stroke="${TKc}" stroke-width="7"/><circle cx="${x}" cy="${y + 34}" r="10" fill="#d4b04a" stroke="${TKc}" stroke-width="4"/>`; }).join('')}
  ${[-1, 1].map(sd => { const x = 595 + sd * P.wm * .55, y = by - 150; return `<rect x="${x - 76}" y="${y}" width="152" height="140" rx="12" fill="${c[0]}" stroke="${TKc}" stroke-width="7"/><path d="M${x - 80},${y - 4} L${x + 80},${y - 4} L${x + 72},${y + 44} L${x - 72},${y + 44}Z" fill="${c[1]}" stroke="${TKc}" stroke-width="7"/><circle cx="${x}" cy="${y + 30}" r="10" fill="#d4b04a" stroke="${TKc}" stroke-width="4"/>`; }).join('')}
  ${_pliegues(P, y0, y1, by, c[3])}${_cos(`M${595 - 18},${y0 + 90} L${595 - 18},${by - 4}`)}
  <rect x="110" y="${by}" width="980" height="62" fill="#c4b48a" stroke="${TKc}" stroke-width="8"/>${_cos(`M110,${by + 12} L1090,${by + 12} M110,${by + 50} L1090,${by + 50}`, .35)}
  <rect x="${595 - 46}" y="${by - 6}" width="92" height="74" rx="8" fill="#c8a848" stroke="${TKc}" stroke-width="6"/><rect x="${595 - 28}" y="${by + 8}" width="56" height="44" rx="5" fill="none" stroke="#fff0b0" stroke-width="5"/>` + extra + _fin(P, y0, y1, by, c); }
ROPA.guer86 = (P, y0, y1) => _guer86(P, y0, y1, window.__ROPAC || PAL82.OLIVA);
// sargento: tres galones blancos en la manga del lado de la cámara y silbato con cadena al bolsillo
ROPA.guer86Sarg = (P, y0, y1) => _guer86(P, y0, y1, window.__ROPAC || PAL82.OLIVA2, [0, 1, 2].map(k => `<path d="M${595 - P.wt * 1.0},${y0 + 210 + k * 46} L${595 - P.wt * .84},${y0 + 176 + k * 46} L${595 - P.wt * .68},${y0 + 210 + k * 46}" stroke="#f4eee0" stroke-width="20" fill="none" stroke-linejoin="round"/><path d="M${595 - P.wt * 1.0},${y0 + 210 + k * 46} L${595 - P.wt * .84},${y0 + 176 + k * 46} L${595 - P.wt * .68},${y0 + 210 + k * 46}" stroke="${TKc}" stroke-width="5" fill="none" opacity=".5"/>`).join('')
  + `<path d="M${595 + P.wt * .38},${y0 + P.h * .19} C${595 + P.wt * .2},${y0 + P.h * .32} ${595 + 60},${y0 + P.h * .3} ${595 + 30},${y0 + P.h * .22}" stroke="#c8c8c0" stroke-width="7" fill="none" stroke-dasharray="10 6"/><rect x="${595 + 6}" y="${y0 + P.h * .2}" width="46" height="24" rx="10" fill="#d8d8d0" stroke="${TKc}" stroke-width="5"/>`);
// capote largo cruzado del dormilón: solapas grandes subidas, dos filas de botones, bufanda de rayas enrollada al cuello
ROPA.capote86 = (P, y0, y1) => { const c = window.__ROPAC || PAL82.CAPOTE, by = y0 + P.h * .58;
  return `<rect x="100" y="${y0}" width="1000" height="${y1 - y0 + 300}" fill="${c[0]}"/>
  <path d="M${595 + 90},${y0 + 80} L${595 + 60},${y1 + 60}" stroke="${TKc}" stroke-width="8"/><path d="M${595 + 90},${y0 + 80} L${595 + 130},${y1 + 60}" stroke="${c[3]}" stroke-width="10" opacity=".35"/>
  ${[0, 1, 2, 3].map(i => [-60, 150].map(dx => `<circle cx="${595 + dx}" cy="${y0 + 200 + i * 120}" r="15" fill="#5a4a30" stroke="${TKc}" stroke-width="5"/>`).join('')).join('')}
  ${[-1, 1].map(sd => `<path d="M${595 + sd * 40},${y0 + 40} L${595 + sd * P.wt * .95},${y0 - 20} L${595 + sd * P.wt * 1.05},${y0 + 150} L${595 + sd * 90},${y0 + 230}Z" fill="${c[1]}" stroke="${TKc}" stroke-width="9" stroke-linejoin="round"/>`).join('')}
  <rect x="${595 - P.wm * .75}" y="${by - 10}" width="${P.wm * 1.5}" height="46" fill="${c[2]}" stroke="${TKc}" stroke-width="7"/><rect x="${595 - 30}" y="${by - 14}" width="60" height="54" rx="6" fill="#5a4a30" stroke="${TKc}" stroke-width="5"/>
  ${[-1, 1].map(sd => `<path d="M${595 + sd * P.wm * .5 - 70},${by + 90} L${595 + sd * P.wm * .5 + 70},${by + 76}" stroke="${TKc}" stroke-width="8" stroke-linecap="round"/>`).join('')}
  <path d="M${595 - 170},${y0 - 30} C${595 - 100},${y0 + 70} ${595 + 100},${y0 + 70} ${595 + 170},${y0 - 30} L${595 + 160},${y0 + 50} C${595 + 90},${y0 + 140} ${595 - 90},${y0 + 140} ${595 - 160},${y0 + 50}Z" fill="#c03a30" stroke="${TKc}" stroke-width="9"/>
  ${[-110, -40, 30, 100].map(dx => `<path d="M${595 + dx},${y0 + 40 + Math.abs(dx) * .2} l14,70" stroke="#f0e2c0" stroke-width="16"/>`).join('')}
  <path d="M${595 - 120},${y0 + 70} L${595 - 160},${y0 + 360} L${595 - 70},${y0 + 360} L${595 - 60},${y0 + 90}Z" fill="#c03a30" stroke="${TKc}" stroke-width="8"/>${[0, 1].map(k => `<path d="M${595 - 150 + k * 4},${y0 + 200 + k * 90} l80,0" stroke="#f0e2c0" stroke-width="16"/>`).join('')}
  ${[0, 1, 2, 3, 4].map(k => `<path d="M${595 - 160 + k * 22},${y0 + 360} l-4,40" stroke="#c03a30" stroke-width="9"/>`).join('')}
  ${_pliegues(P, y0, y1, by, c[3])}` + _fin(P, y0, y1, by, c); };
// jersey de lana de cuello vuelto con elásticos (el del tren de la risa) y tirantes de lona encima
ROPA.jersey86 = (P, y0, y1) => { const c = window.__ROPAC || PAL82.JERSEY, by = y0 + P.h * .62;
  return `<rect x="100" y="${y0}" width="1000" height="${y1 - y0 + 300}" fill="${c[0]}"/>
  ${[...Array(18)].map((_, i) => `<path d="M${595 - P.wm + i * P.wm / 9},${y0 + 60} L${595 - P.wm + i * P.wm / 9},${by}" stroke="${c[2]}" stroke-width="7" opacity=".45"/>`).join('')}
  <path d="M${595 - 140},${y0 - 30} C${595 - 90},${y0 + 60} ${595 + 90},${y0 + 60} ${595 + 140},${y0 - 30} L${595 + 130},${y0 + 60} C${595 + 70},${y0 + 120} ${595 - 70},${y0 + 120} ${595 - 130},${y0 + 60}Z" fill="${c[1]}" stroke="${TKc}" stroke-width="9"/>
  ${[...Array(9)].map((_, i) => `<path d="M${595 - 110 + i * 27},${y0 + 30 + Math.abs(i - 4) * 4} l0,60" stroke="${c[3]}" stroke-width="6" opacity=".5"/>`).join('')}
  <rect x="110" y="${by}" width="980" height="${y1 - by + 300}" fill="${PAL82.OLIVA[1]}"/><rect x="110" y="${by}" width="980" height="54" fill="${c[1]}" stroke="${TKc}" stroke-width="7"/>${[...Array(30)].map((_, i) => `<path d="M${120 + i * 33},${by + 4} l0,46" stroke="${c[3]}" stroke-width="5" opacity=".45"/>`).join('')}
  <path d="M595,${by + 54} L595,${y1 + 40}" stroke="${TKc}" stroke-width="7" opacity=".6"/>
  <ellipse cx="${595 + P.wm * .4}" cy="${y0 + P.h * .35}" rx="44" ry="34" fill="${c[2]}" stroke="${TKc}" stroke-width="6"/>${_cos(`M${595 + P.wm * .4 - 40},${y0 + P.h * .35} l80,0 M${595 + P.wm * .4},${y0 + P.h * .35 - 30} l0,60`, .6)}
  ${_pliegues(P, y0, y1, by, c[3])}` + _fin(P, y0, y1, by, c); };
// guerrera gris enemiga: ribete rojo en el cuello y la tapeta, ocho botones, cinturón negro de cuero con hebilla redonda
ROPA.feld86 = (P, y0, y1) => { const c = window.__ROPAC || PAL82.FELD, by = y0 + P.h * .62;
  return `<rect x="100" y="${by + 40}" width="1000" height="${y1 - by + 200}" fill="${c[1]}"/>
  <path d="M${595 - 128},${y0 - 10} C${595 - 90},${y0 + 60} ${595 + 90},${y0 + 60} ${595 + 128},${y0 - 10} L${595 + 118},${y0 + 50} C${595 + 70},${y0 + 100} ${595 - 70},${y0 + 100} ${595 - 118},${y0 + 50}Z" fill="${c[2]}" stroke="${TKc}" stroke-width="8"/>
  <path d="M${595 - 116},${y0 + 46} C${595 - 70},${y0 + 94} ${595 + 70},${y0 + 94} ${595 + 116},${y0 + 46}" stroke="#c8302a" stroke-width="10" fill="none"/>
  <path d="M${595 - 8},${y0 + 80} L${595 - 8},${by}" stroke="#c8302a" stroke-width="10"/><path d="M${595 + 6},${y0 + 80} L${595 + 6},${by}" stroke="${TKc}" stroke-width="7"/>
  ${[...Array(6)].map((_, i) => `<circle cx="${595 + 34}" cy="${y0 + 120 + i * (by - y0 - 150) / 5}" r="12" fill="#b8bcc0" stroke="${TKc}" stroke-width="5"/>`).join('')}
  ${[-1, 1].map(sd => { const x = 595 + sd * P.wm * .56, y = by - 150; return `<path d="M${x - 80},${y} L${x + 80},${y - 10} L${x + 74},${y + 44} L${x - 74},${y + 54}Z" fill="${c[0]}" stroke="${TKc}" stroke-width="7"/><circle cx="${x}" cy="${y + 26}" r="10" fill="#b8bcc0" stroke="${TKc}" stroke-width="4"/>`; }).join('')}
  ${_pliegues(P, y0, y1, by, c[3])}<rect x="110" y="${by}" width="980" height="62" fill="#1e1c1a" stroke="${TKc}" stroke-width="8"/>
  <circle cx="595" cy="${by + 31}" r="40" fill="#a8acb0" stroke="${TKc}" stroke-width="6"/><circle cx="595" cy="${by + 31}" r="22" fill="none" stroke="#e0e4e8" stroke-width="5"/>` + _fin(P, y0, y1, by, c); };
// pijama de rayas (el dormilón en casa, en la comparación de la mirilla)
ROPA.pijama86 = (P, y0, y1) => { const c = PAL82.PIJAMA, by = y0 + P.h * .62;
  return `<rect x="100" y="${y0 - 40}" width="1000" height="${y1 - y0 + 300}" fill="${c[0]}"/>${[...Array(14)].map((_, i) => `<rect x="${170 + i * 64}" y="${y0 - 40}" width="22" height="${y1 - y0 + 300}" fill="#5a7ab0" opacity=".75"/>`).join('')}
  ${[-1, 1].map(sd => `<path d="M595,${y0 + 160} L${595 + sd * 140},${y0 - 6} L${595 + sd * 200},${y0 + 50} L${595 + sd * 60},${y0 + 200}Z" fill="${c[4]}" stroke="${TKc}" stroke-width="8"/>`).join('')}
  ${[0, 1, 2, 3].map(i => `<circle cx="595" cy="${y0 + 240 + i * 90}" r="12" fill="#f4f0e4" stroke="${TKc}" stroke-width="5"/>`).join('')}
  <rect x="${595 + P.wm * .3}" y="${y0 + P.h * .22}" width="110" height="100" rx="8" fill="${c[1]}" stroke="${TKc}" stroke-width="6"/>` + _vol(P, y0, y1, c); };
// ---------- GORROS ----------
// gorro de lana con elásticos y borla (el dormilón); tapa=true: bajado hasta tapar los ojos (duerme)
function gorroLana86(id, tapa) { const dy = tapa ? 230 : 0, k = (352 + dy) / 352;
  return `<g transform="translate(0,248) scale(1,${k}) translate(0,-248)">${_hg(id + "Gl", "#7a9a6a", "#4e6e44", "#2e4428")}<path d="M235,600 C225,380 380,250 590,248 C800,250 955,380 945,600 Z" fill="url(#${id}Gl)" stroke="${TKc}" stroke-width="16" vector-effect="non-scaling-stroke"/>
  ${[...Array(12)].map((_, i) => `<path d="M${300 + i * 52},${300 + Math.abs(i - 5.5) * 26} C${296 + i * 52},420 ${300 + i * 52},500 ${300 + i * 52},560" stroke="#2e4428" stroke-width="7" fill="none" opacity=".45"/>`).join('')}</g>
  <g transform="translate(0,${dy})"><path d="M225,520 C420,560 760,560 955,520 L960,640 C760,680 420,680 220,640Z" fill="#5a7a4e" stroke="${TKc}" stroke-width="14"/>${[...Array(20)].map((_, i) => `<path d="M${250 + i * 36},${545 + Math.abs(i - 9.5) * 1.4} l0,${100 - Math.abs(i - 9.5) * 1.2}" stroke="#2e4428" stroke-width="7" opacity=".5"/>`).join('')}</g>
  ${[...Array(9)].map((_, i) => { const a = i / 9 * 6.28; return `<path d="M590,232 l${Math.cos(a) * 70},${Math.sin(a) * 50 - 20}" stroke="#c03a30" stroke-width="26" stroke-linecap="round"/>`; }).join('')}<circle cx="590" cy="215" r="58" fill="#c03a30" stroke="${TKc}" stroke-width="10"/><circle cx="570" cy="195" r="16" fill="#e86a5a"/>`; }
// gorra de plato con visera (el sargento): copa rígida, cinta oscura, insignia de latón, visera negra brillante y barboquejo de cuero
function gorraVisera86(id) { return _hg(id + "Gv", "#b4a674", "#8a7c4c", "#4e4428") + `<path d="M170,470 C170,350 380,300 600,300 C820,300 1020,350 1010,470 C870,505 330,505 170,470Z" fill="url(#${id}Gv)" stroke="${TKc}" stroke-width="16"/>
  <path d="M250,470 C360,520 840,520 940,470 L930,560 C800,600 400,600 260,560Z" fill="#6a5c36" stroke="${TKc}" stroke-width="14"/><path d="M262,520 C400,560 800,560 930,520" stroke="#3e3420" stroke-width="12" fill="none" opacity=".6"/>
  <path d="M330,560 C460,660 720,660 860,560 L850,610 C720,710 470,710 340,610Z" fill="#141210" stroke="${TKc}" stroke-width="12"/><path d="M420,615 C520,660 660,660 760,615" stroke="#5a5650" stroke-width="10" fill="none" opacity=".8"/>
  <path d="M300,540 C420,590 760,590 890,540" stroke="#4a2e1a" stroke-width="16" fill="none"/>
  <path d="M600,380 l46,30 l-12,56 l-34,22 l-34,-22 l-12,-56Z" fill="#d8b44a" stroke="${TKc}" stroke-width="8"/><circle cx="600" cy="430" r="16" fill="#fff0b0" stroke="${TKc}" stroke-width="4"/>
  <path d="M300,380 C360,340 450,320 540,318" stroke="#e8dcb0" stroke-width="16" fill="none" stroke-linecap="round" opacity=".5"/>`; }
// gorra blanda de trinchera con orejeras atadas arriba y visera blanda (el flaco)
function gorraBlanda86(id) { return _hg(id + "Gb", "#a8a07a", "#7e7652", "#4a4430") + `<path d="M230,560 C210,380 380,290 600,288 C820,290 980,380 960,560 C820,590 380,590 230,560Z" fill="url(#${id}Gb)" stroke="${TKc}" stroke-width="16"/>
  ${[-1, 1].map(sd => `<path d="M${590 + sd * 330},430 C${590 + sd * 390},470 ${590 + sd * 390},560 ${590 + sd * 350},590 L${590 + sd * 300},560 C${590 + sd * 320},520 ${590 + sd * 320},470 ${590 + sd * 290},440Z" fill="#7e7652" stroke="${TKc}" stroke-width="10"/>`).join('')}
  <path d="M260,320 C430,270 760,270 930,320" stroke="#5a5236" stroke-width="12" fill="none" stroke-dasharray="20 10"/><path d="M590,288 L590,560" stroke="#5a5236" stroke-width="8" opacity=".5"/>
  <path d="M330,555 C450,640 740,640 860,555 C830,600 720,660 590,662 C460,660 360,610 330,555Z" fill="#6a6244" stroke="${TKc}" stroke-width="12"/>
  <circle cx="590" cy="300" r="22" fill="#7e7652" stroke="${TKc}" stroke-width="8"/>`; }
// casco de plato con funda de arpillera arrugada (el grandullón)
function brodieSaco86(id) { const lg = typeof helmetLogo === 'function' ? helmetLogo(id) : ''; return brodie(id, ['#b49a6a', '#a08856', '#86703e', '#3e321c', '#cdb488', '#e2d0aa']).replace(lg, '')
  + `<g opacity=".75">${[...Array(12)].map((_, i) => `<path d="M${270 + i * 60},${545 - Math.sin(i / 11 * Math.PI) * 230} q${(i % 2 ? 14 : -14)},40 ${(i % 3) * 6},70" stroke="#5e4c2a" stroke-width="7" fill="none"/>`).join('')}
  ${[...Array(5)].map((_, i) => `<path d="M${300 + i * 12},${520 - i * 46} C450,${480 - i * 50} 730,${480 - i * 50} ${880 - i * 12},${520 - i * 46}" stroke="#5e4c2a" stroke-width="6" fill="none" stroke-dasharray="16 10"/>`).join('')}</g>
  <path d="M880,560 C930,600 960,660 940,700" stroke="#a08856" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M880,560 C930,600 960,660 940,700" stroke="${TKc}" stroke-width="5" fill="none"/>`; }
// gorro de cuartel redondo sin visera con cinta roja y escarapela (el francotirador enemigo)
function feldmutze86(id) { return _hg(id + "Fm", "#9aa094", "#6c7266", "#3e423a") + `<path d="M210,560 C190,410 360,320 600,318 C840,320 1010,410 990,560 C820,592 380,592 210,560Z" fill="url(#${id}Fm)" stroke="${TKc}" stroke-width="16"/>
  <path d="M232,420 C400,370 800,370 968,420" stroke="#c8302a" stroke-width="9" fill="none"/><path d="M300,350 C420,330 520,326 600,326" stroke="#c8ccc0" stroke-width="14" fill="none" opacity=".45" stroke-linecap="round"/>
  <path d="M212,500 C420,528 780,528 988,500 L990,556 C780,590 420,590 210,556Z" fill="#a8281f" stroke="${TKc}" stroke-width="11"/><path d="M216,512 C420,538 780,538 984,512" stroke="#e05a50" stroke-width="5" fill="none" opacity=".7"/>
  <circle cx="600" cy="532" r="21" fill="#f4f0e4" stroke="${TKc}" stroke-width="6"/><circle cx="600" cy="532" r="13" fill="#a8281f"/><circle cx="600" cy="532" r="5" fill="#1a1a1a"/>
  <circle cx="600" cy="452" r="17" fill="#1a1a1a" stroke="${TKc}" stroke-width="5"/><circle cx="600" cy="452" r="10" fill="#f4f0e4"/><circle cx="600" cy="452" r="4" fill="#a8281f"/>`; }
// gorro de dormir con borla (en casa)
function gorroDormir86(id) { return `<path d="M230,600 C220,380 400,240 600,250 C760,260 900,330 1000,420 C1060,480 1090,560 1050,640 C1000,600 960,560 930,540 C940,560 950,590 945,610 C780,580 400,580 230,600Z" fill="#5a7ab0" stroke="${TKc}" stroke-width="16" stroke-linejoin="round"/>
  ${[0, 1, 2].map(i => `<path d="M${380 + i * 170},${280 + i * 20} C${420 + i * 170},400 ${410 + i * 170},500 ${400 + i * 170},590" stroke="#f4f0e4" stroke-width="36" fill="none" opacity=".85"/>`).join('')}
  <path d="M225,540 C420,580 760,580 950,545 L955,640 C760,680 420,680 220,640Z" fill="#f4f0e4" stroke="${TKc}" stroke-width="14"/><circle cx="1050" cy="650" r="60" fill="#f4f0e4" stroke="${TKc}" stroke-width="10"/>`; }
// ---------- DETALLES DE CARA ----------
// v4 · accesorios mejorados (el usuario: «mejorar y poner bien gorros, cascos, bigotes, barbas…»)
let __acc86 = 0;
// bigote de morsa (sargento): espeso, caído sobre la boca, con mechones en dos tonos y canas
const bigoteMorsa = (f) => { const g = _g(f), m = g.m || [595, 1000], y = Math.min(m[1], 1010) - 38, x = m[0] + lookSh(), id = 'bm' + (__acc86++);
  const sh = `M${x},${y - 40} C${x - 60},${y - 70} ${x - 150},${y - 62} ${x - 196},${y - 10} C${x - 226},${y + 26} ${x - 222},${y + 84} ${x - 196},${y + 118} C${x - 176},${y + 90} ${x - 150},${y + 62} ${x - 110},${y + 50} C${x - 70},${y + 40} ${x - 30},${y + 36} ${x},${y + 42} C${x + 30},${y + 36} ${x + 70},${y + 40} ${x + 110},${y + 50} C${x + 150},${y + 62} ${x + 176},${y + 90} ${x + 196},${y + 118} C${x + 222},${y + 84} ${x + 226},${y + 26} ${x + 196},${y - 10} C${x + 150},${y - 62} ${x + 60},${y - 70} ${x},${y - 40}Z`;
  let st = ''; for (let k = 0; k < 26; k++) { const sd = k % 2 ? 1 : -1, t = (k >> 1) / 12, x0 = x + sd * (8 + t * 175), y0 = y - 46 + Math.abs(t - .45) * 40; st += `<path d="M${x0},${y0} q${sd * (10 + t * 30)},${50 + t * 20} ${sd * (4 + t * 26)},${88 + t * 40 - Math.abs(t - .5) * 30}" stroke="${k % 5 == 0 ? '#9a8a7a' : k % 3 ? '#6a4a32' : '#2e2016'}" stroke-width="${k % 3 ? 8 : 6}" fill="none" stroke-linecap="round"/>`; }
  return `<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5e4230"/><stop offset="1" stop-color="#3a2618"/></linearGradient><clipPath id="${id}c"><path d="${sh}"/></clipPath></defs>
    <path d="${sh}" fill="url(#${id})"/><g clip-path="url(#${id}c)">${st}</g><path d="${sh}" fill="none" stroke="${TKc}" stroke-width="10" stroke-linejoin="round"/>
    <path d="M${x - 120},${y - 38} C${x - 70},${y - 56} ${x - 30},${y - 54} ${x - 6},${y - 40}" stroke="#a88a6a" stroke-width="7" fill="none" opacity=".55" stroke-linecap="round"/>`; };
// bigote káiser (el francotirador enemigo): grueso en el centro, puntas enceradas hacia arriba con rizo y brillo
// v13 (el usuario: «el bigote del francotirador está raro»): antes las puntas hacían bucles cruzados y el arco del centro parecía una boca
// torcida. Ahora: dos alas limpias, gruesas junto a la nariz, que se afinan y suben en punta enroscada; mechones claros para el volumen.
const bigoteKaiser = (f) => { const g = _g(f), m = g.m || [595, 1000], y = Math.min(m[1], 1010) - 26, x = m[0] + lookSh();
  const half = (sd) => `M${x},${y - 56} C${x + sd * 60},${y - 74} ${x + sd * 130},${y - 70} ${x + sd * 172},${y - 64}
    C${x + sd * 204},${y - 62} ${x + sd * 220},${y - 84} ${x + sd * 210},${y - 110} C${x + sd * 202},${y - 126} ${x + sd * 182},${y - 122} ${x + sd * 186},${y - 108}
    C${x + sd * 190},${y - 90} ${x + sd * 176},${y - 62} ${x + sd * 146},${y - 40} C${x + sd * 108},${y - 8} ${x + sd * 58},${y + 30} ${x},${y + 22}Z`;
  return [-1, 1].map(sd => `<path d="${half(sd)}" fill="#2a1c12" stroke="${TKc}" stroke-width="10" stroke-linejoin="round"/>
    <path d="M${x + sd * 20},${y - 46} C${x + sd * 70},${y - 58} ${x + sd * 125},${y - 58} ${x + sd * 168},${y - 56}" stroke="#7a604c" stroke-width="8" fill="none" stroke-linecap="round" opacity=".7"/>
    ${[0, 1, 2, 3].map(k => `<path d="M${x + sd * (22 + k * 32)},${y - 12 - k * 4} q${sd * 22},${-10} ${sd * 38},${-26}" stroke="#55402e" stroke-width="6" fill="none" stroke-linecap="round" opacity=".8"/>`).join('')}`).join(''); };
// barba de varios días (el grandullón): sombra azulada por la mandíbula y el labio, con puntitos finos
const barbaDias86 = (f) => { const g = _g(f), m = g.m || [595, 1000], sx = lookSh() * .6, id = 'bb' + (__acc86++);
  const zone = `M240,850 C280,1020 420,1135 590,1135 C760,1135 900,1020 940,850 C880,935 790,${m[1] - 34} 700,${m[1] - 44} C650,${m[1] - 62} 530,${m[1] - 62} 480,${m[1] - 44} C390,${m[1] - 34} 300,935 240,850Z`;
  let dots = ''; for (let i = 0; i < 170; i++) { const a = (i * 2.39996) % (Math.PI * 2), r = Math.sqrt((i % 89) / 89); const px = 590 + sx + Math.cos(a) * 330 * r, py = 1010 + Math.sin(a) * 125 * r; dots += `<circle cx="${px.toFixed(0)}" cy="${py.toFixed(0)}" r="${2.5 + (i % 3) * .8}" fill="#2e2620"/>`; }
  return `<defs><clipPath id="${id}h"><circle cx="590" cy="775" r="350"/></clipPath><clipPath id="${id}"><path d="${zone}" transform="translate(${sx},0)"/></clipPath><filter id="${id}f" x="-.2" y="-.2" width="1.4" height="1.4"><feGaussianBlur stdDeviation="14"/></filter></defs>
    <g clip-path="url(#${id}h)"><g clip-path="url(#${id})"><path d="${zone}" transform="translate(${sx},0)" fill="#3c4c58" opacity=".28" filter="url(#${id}f)"/><g opacity=".35">${dots}</g></g></g>`; };
const gafas86 = (f) => typeof gafas83 === 'function' ? gafas83(f, '#2a2018', false) : '';
const pecas86 = (f) => { const g = _g(f); return [[-90, 40], [-60, 62], [-110, 70], [90, 40], [60, 62], [110, 70], [-75, 90], [80, 92]].map(([dx, dy]) => `<circle cx="${(dx < 0 ? g.L[0] : g.R[0]) + dx * .4 + lookSh()}" cy="${g.L[1] + dy}" r="9" fill="#c88a5a" opacity=".7"/>`).join(''); };
const vendaCabeza86 = (f) => `<path d="M228,700 C420,628 760,628 952,700" stroke="#efe8d8" stroke-width="64" fill="none" stroke-linecap="round"/>
  <path d="M236,690 C430,622 760,622 944,690" stroke="#fffaf0" stroke-width="18" fill="none" opacity=".8"/>${[0, 1, 2, 3, 4].map(k => `<path d="M${300 + k * 130},${662 - Math.sin((k + .5) / 5 * Math.PI) * 18} l40,64" stroke="#c8bca4" stroke-width="7" opacity=".8"/>`).join('')}
  <path d="M228,700 C420,628 760,628 952,700" stroke="${TKc}" stroke-width="7" fill="none" opacity=".5"/><ellipse cx="380" cy="684" rx="26" ry="18" fill="#b8402e" opacity=".75"/>
  <path d="M930,690 q60,10 70,70 q-30,-10 -50,-40Z M930,700 q40,40 30,100 q-25,-30 -40,-70Z" fill="#efe8d8" stroke="${TKc}" stroke-width="6"/>`;
// ---------- objetos de mano ----------
if (window.ACT && ACT.PROP) {
  ACT.PROP.almohada = s => `<g transform="scale(${s}) rotate(-70)"><path d="M-170,-90 C-120,-120 120,-120 170,-90 C190,-30 190,30 170,90 C120,120 -120,120 -170,90 C-190,30 -190,-30 -170,-90Z" fill="#f6f2e8" stroke="${TKc}" stroke-width="10"/><path d="M-170,-90 l-30,-26 M170,-90 l30,-26 M-170,90 l-30,26 M170,90 l30,26" stroke="${TKc}" stroke-width="10"/><path d="M-90,-40 C-30,-10 30,-10 90,-40" stroke="#c8c0b0" stroke-width="9" fill="none"/></g>`;
  ACT.PROP.manta = s => `<g transform="scale(${s}) rotate(-90)"><path d="M-140,-30 L140,-30 L170,260 C60,290 -60,290 -170,260Z" fill="#7a5a44" stroke="${TKc}" stroke-width="10"/><path d="M-150,40 L150,40 M-158,120 L158,120" stroke="#a8343a" stroke-width="18"/><path d="M-150,60 L150,60" stroke="#e8d8b0" stroke-width="7"/></g>`;
  ACT.PROP.fusil = s => `<g transform="scale(${s}) rotate(${window.__FUSIL_ROT ?? 0})"><path d="M-260,-30 L-60,-40 L-40,10 L-250,60 C-290,60 -300,0 -260,-30Z" fill="#8a4e26" stroke="${TKc}" stroke-width="10"/><rect x="-60" y="-34" width="560" height="26" rx="8" fill="#8a4e26" stroke="${TKc}" stroke-width="10"/><rect x="40" y="-46" width="700" height="16" rx="6" fill="#2e2c2c" stroke="${TKc}" stroke-width="8"/><rect x="-20" y="-96" width="220" height="40" rx="18" fill="#2e2c2c" stroke="${TKc}" stroke-width="9"/><rect x="200" y="-92" width="22" height="32" fill="#2e2c2c"/><path d="M-10,-6 C0,30 30,40 40,10" stroke="${TKc}" stroke-width="9" fill="none"/><path d="M40,-60 l30,-10" stroke="#2e2c2c" stroke-width="12"/></g>`;
  ACT.PROP.martillo = s => `<g transform="scale(${s}) rotate(${window.__MART_ROT ?? 0})"><rect x="-50" y="-17" width="360" height="34" rx="14" fill="#9a5a2a" stroke="${TKc}" stroke-width="10"/><rect x="-50" y="-17" width="90" height="34" rx="12" fill="#3a2418" stroke="${TKc}" stroke-width="8"/><path d="M262,-95 L352,-95 L360,-70 L360,95 L262,95 Z" fill="#7a8088" stroke="${TKc}" stroke-width="12"/><rect x="250" y="-24" width="122" height="48" fill="#5a6068" stroke="${TKc}" stroke-width="8"/><path d="M276,-80 L276,80" stroke="#d8dce0" stroke-width="10" opacity=".8"/></g>`;
  ACT.PROP.taza = s => `<g transform="scale(${s}) rotate(-90)"><rect x="-60" y="-80" width="120" height="140" rx="16" fill="#e8e0d0" stroke="${TKc}" stroke-width="9"/><path d="M60,-40 C110,-40 110,30 60,30" stroke="${TKc}" stroke-width="18" fill="none"/><path d="M-30,-110 C-10,-140 -40,-170 -20,-200 M20,-110 C40,-140 10,-170 30,-200" stroke="#ffffff" stroke-width="10" fill="none" opacity=".7"/></g>`;
}
// ---------- REPARTO 86 ----------
// tapa: el gorro bajado tapando los ojos (para dormir) se pide con who:'dm' y hatOpt:'tapa' → se usa 'dmT'
// ---------- 88 · EL ARPISTA: reparto NUEVO ----------
function pickel88(id) { return _hg(id + "Pk", "#8a94a2", "#646e7c", "#363e4a") + `<path d="M200,570 C200,400 330,300 590,296 C850,300 990,400 990,570 C820,600 370,600 200,570Z" fill="url(#${id}Pk)" stroke="${TKc}" stroke-width="16"/>
  <path d="M190,545 C400,590 790,590 1000,545 L1000,590 C790,628 400,628 190,590Z" fill="#c9a23e" stroke="${TKc}" stroke-width="12"/>
  <path d="M590,300 L590,150" stroke="${TKc}" stroke-width="44" stroke-linecap="round"/><path d="M590,300 L590,150" stroke="#e0bc4c" stroke-width="22" stroke-linecap="round"/>
  <circle cx="590" cy="470" r="38" fill="#e0bc4c" stroke="${TKc}" stroke-width="10"/>`; }
function boina88(id) { return _hg(id + "Bo", "#7a3040", "#5e2230", "#34121a") + `<path d="M190,580 C150,400 330,290 600,290 C900,290 1030,400 990,580 C830,610 360,610 190,580Z" fill="url(#${id}Bo)" stroke="${TKc}" stroke-width="16"/>
  <path d="M590,290 L610,232" stroke="${TKc}" stroke-width="34" stroke-linecap="round"/><path d="M215,560 C420,610 780,610 985,560" stroke="${TKc}" stroke-width="12" fill="none"/>`; }
const monoculo88 = (f) => { const g = _g(f), x = g.R[0] + lookSh(), y = g.R[1]; return `<circle cx="${x}" cy="${y}" r="82" fill="rgba(255,255,255,.18)" stroke="#c9a23e" stroke-width="12"/><path d="M${x + 40},${y + 70} Q${x + 110},${y + 190} ${x + 70},${y + 320}" stroke="#c9a23e" stroke-width="6" fill="none"/>`; };
Object.assign(CAST82, {
  // EL ARPISTA: delgado y tranquilo, casco kaki con el logo del canal y gafas de alambre; manga arremangada
  ar: { tipo: 'normal', equip: ['tirantes:#c8b488', 'parche:#2a5a8a:#e8c84a'], ropa: 'guer86', pal: 'OLIVA', H: 1.82, medidas: { pierna: 680 }, sleeve: '#a89a62',
    hat: id => `<g transform="translate(0,-60)">${brodie(id, PAL82.KAKI)}</g>`, faceTop: (id, f) => gafas86(f) },
  // EL SARGENTO: grande y ancho, casco con logo, bigote de morsa, galones, correaje y funda de pistola
  sg: { tipo: 'fuerte', equip: ['hombreras', 'parche:#2a5a8a:#e8c84a', 'correaje', 'funda', 'medalla'], ropa: 'guer86Sarg', pal: 'OLIVA2', H: 1.88, medidas: { wt: 360, wm: 330, wb: 280, h: 820, pierna: 680, lx: 96 }, sleeve: '#9a8a58',
    hat: id => `<g transform="translate(0,-60)">${brodie(id, PAL82.KAKI)}</g>`, faceTop: (id, f) => bigoteMorsa(f) },
  // NUESTROS DE FONDO: el de la boina burdeos, el grandullón barbudo y el flaco de la gorra blanda
  bo: { tipo: 'normal', equip: ['tirantes:#c8b488', 'cantimplora'], ropa: 'guer86', pal: 'OLIVA', H: 1.78, medidas: { pierna: 640 }, sleeve: '#a89a62', hat: id => `<g transform="translate(0,-40)">${boina88(id)}</g>` },
  gr: { tipo: 'gordo', equip: ['hombreras', 'parche:#2a5a8a:#e8c84a', 'cartucheras:#c8b488:#b4a074', 'cantimplora'], ropa: 'guer86', pal: 'OLIVA', H: 1.86, medidas: { pierna: 600 }, sleeve: '#a89a62',
    hat: id => `<g transform="translate(0,-70)">${brodieSaco86(id)}</g>`, faceTop: (id, f) => barbaDias86(f) },
  fg: { tipo: 'flaco', equip: ['hombreras', 'parche:#2a5a8a:#e8c84a', 'cartucheras:#c8b488:#b4a074', 'tirantes:#c8b488'], ropa: 'guer86', pal: 'OLIVA', H: 1.86, medidas: { pierna: 700 }, sleeve: '#a89a62',
    hat: id => `<g transform="translate(0,-40)">${gorraBlanda86(id)}</g>` },
  // EL CAPITÁN ENEMIGO: alto y barrigón, casco con pincho dorado, monóculo, bigote de puntas, guerrera gris con ribete rojo
  ca: { tipo: 'pera', equip: ['hombreras:#565c52:#c8302a', 'correaje', 'medalla'], ropa: 'feld86', pal: 'FELD', H: 1.90, medidas: { wt: 230, wm: 360, wb: 330, h: 840, pierna: 640 }, sleeve: '#7e8478',
    hat: id => `<g transform="translate(0,-50)">${pickel88(id)}</g>`, faceTop: (id, f) => bigoteKaiser(f) + monoculo88(f) },
  // LOS ATACANTES ENEMIGOS: gorros redondos y cascos con pincho, guerrera gris
  e1: { tipo: 'normal', equip: ['hombreras:#565c52:#c8302a', 'correaje'], ropa: 'feld86', pal: 'FELD', H: 1.80, medidas: { pierna: 650 }, sleeve: '#7e8478', hat: id => `<g transform="translate(0,-40)">${feldmutze86(id)}</g>` },
  e2: { tipo: 'fuerte', equip: ['hombreras:#565c52:#c8302a', 'correaje', 'cantimplora'], ropa: 'feld86', pal: 'FELD', H: 1.84, medidas: { wt: 320, wm: 300, wb: 260, pierna: 640 }, sleeve: '#7e8478', hat: id => `<g transform="translate(0,-50)">${pickel88(id)}</g>` },
  e3: { tipo: 'flaco', equip: ['hombreras:#565c52:#c8302a', 'correaje'], ropa: 'feld86', pal: 'FELD', H: 1.86, medidas: { pierna: 700 }, sleeve: '#7e8478', hat: id => `<g transform="translate(0,-40)">${feldmutze86(id)}</g>`, faceTop: (id, f) => barbaPoblada(f) },   // v3 (usuario 17-12): barba en vez de bigote (el capitán se queda el bigote)
});
