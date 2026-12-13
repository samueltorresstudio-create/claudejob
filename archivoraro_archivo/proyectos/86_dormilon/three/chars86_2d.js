// chars86_2d.js — REPARTO NUEVO DEL 86 (el dormilón, trinchera de otoño 1916). Nadie repetido de otros vídeos.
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
function gorroLana86(id, tapa) { const dy = tapa ? 300 : 0;
  return `<g transform="translate(0,${dy})">${_hg(id + "Gl", "#7a9a6a", "#4e6e44", "#2e4428")}<path d="M235,600 C225,380 380,250 590,248 C800,250 955,380 945,600 Z" fill="url(#${id}Gl)" stroke="${TKc}" stroke-width="16"/>
  ${[...Array(12)].map((_, i) => `<path d="M${300 + i * 52},${300 + Math.abs(i - 5.5) * 26} C${296 + i * 52},420 ${300 + i * 52},500 ${300 + i * 52},560" stroke="#2e4428" stroke-width="7" fill="none" opacity=".45"/>`).join('')}
  <path d="M225,520 C420,560 760,560 955,520 L960,640 C760,680 420,680 220,640Z" fill="#5a7a4e" stroke="${TKc}" stroke-width="14"/>${[...Array(20)].map((_, i) => `<path d="M${250 + i * 36},${545 + Math.abs(i - 9.5) * 1.4} l0,${100 - Math.abs(i - 9.5) * 1.2}" stroke="#2e4428" stroke-width="7" opacity=".5"/>`).join('')}
  ${[...Array(9)].map((_, i) => { const a = i / 9 * 6.28; return `<path d="M590,232 l${Math.cos(a) * 70},${Math.sin(a) * 50 - 20}" stroke="#c03a30" stroke-width="26" stroke-linecap="round"/>`; }).join('')}<circle cx="590" cy="215" r="58" fill="#c03a30" stroke="${TKc}" stroke-width="10"/><circle cx="570" cy="195" r="16" fill="#e86a5a"/></g>`; }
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
function feldmutze86(id) { return _hg(id + "Fm", "#9aa094", "#6c7266", "#3e423a") + `<path d="M220,560 C200,420 360,330 600,328 C840,330 1000,420 980,560 C820,590 380,590 220,560Z" fill="url(#${id}Fm)" stroke="${TKc}" stroke-width="16"/>
  <path d="M215,470 C420,500 780,500 985,470 L990,560 C780,600 420,600 210,560Z" fill="#c8302a" stroke="${TKc}" stroke-width="12"/><path d="M220,488 C420,516 780,516 980,488" stroke="#e8605a" stroke-width="6" fill="none" opacity=".6"/>
  <circle cx="600" cy="520" r="30" fill="#f4f0e4" stroke="${TKc}" stroke-width="7"/><circle cx="600" cy="520" r="18" fill="#c8302a"/><circle cx="600" cy="520" r="8" fill="#1a1a1a"/>
  <circle cx="600" cy="420" r="24" fill="#1a1a1a" stroke="${TKc}" stroke-width="5"/><circle cx="600" cy="420" r="13" fill="#f4f0e4"/><circle cx="600" cy="420" r="6" fill="#c8302a"/>`; }
// gorro de dormir con borla (en casa)
function gorroDormir86(id) { return `<path d="M230,600 C220,380 400,240 600,250 C760,260 900,330 1000,420 C1060,480 1090,560 1050,640 C1000,600 960,560 930,540 C940,560 950,590 945,610 C780,580 400,580 230,600Z" fill="#5a7ab0" stroke="${TKc}" stroke-width="16" stroke-linejoin="round"/>
  ${[0, 1, 2].map(i => `<path d="M${380 + i * 170},${280 + i * 20} C${420 + i * 170},400 ${410 + i * 170},500 ${400 + i * 170},590" stroke="#f4f0e4" stroke-width="36" fill="none" opacity=".85"/>`).join('')}
  <path d="M225,540 C420,580 760,580 950,545 L955,640 C760,680 420,680 220,640Z" fill="#f4f0e4" stroke="${TKc}" stroke-width="14"/><circle cx="1050" cy="650" r="60" fill="#f4f0e4" stroke="${TKc}" stroke-width="10"/>`; }
// ---------- DETALLES DE CARA ----------
// bigote de morsa (sargento): espeso y caído, tapa casi la boca por arriba
const bigoteMorsa = (f) => { const g = _g(f), m = g.m || [595, 1000], y = Math.min(m[1], 1010) - 40, x = m[0] + lookSh();
  return `<path d="M${x},${y - 34} C${x - 80},${y - 60} ${x - 170},${y - 40} ${x - 200},${y + 20} C${x - 210},${y + 60} ${x - 190},${y + 90} ${x - 160},${y + 96} C${x - 150},${y + 50} ${x - 100},${y + 30} ${x},${y + 20}
    C${x + 100},${y + 30} ${x + 150},${y + 50} ${x + 160},${y + 96} C${x + 190},${y + 90} ${x + 210},${y + 60} ${x + 200},${y + 20} C${x + 170},${y - 40} ${x + 80},${y - 60} ${x},${y - 34}Z" fill="#4a3424" stroke="${TKc}" stroke-width="10" stroke-linejoin="round"/>
    ${[-1, 1].map(sd => [0, 1, 2].map(k => `<path d="M${x + sd * (40 + k * 45)},${y - 20 + k * 6} q${sd * 14},40 ${sd * 6},${70 - k * 6}" stroke="#7a5a40" stroke-width="7" fill="none" opacity=".7"/>`).join('')).join('')}`; };
// bigote de puntas hacia arriba (el francotirador enemigo, se lo retuerce)
const bigoteKaiser = (f) => { const g = _g(f), m = g.m || [595, 1000], y = Math.min(m[1], 1010) - 44, x = m[0] + lookSh();
  return `<path d="M${x},${y} C${x - 60},${y - 30} ${x - 140},${y - 20} ${x - 200},${y - 60} C${x - 230},${y - 90} ${x - 240},${y - 140} ${x - 220},${y - 170} C${x - 214},${y - 120} ${x - 190},${y - 70} ${x - 150},${y - 40} C${x - 100},${y - 10} ${x - 40},${y + 30} ${x},${y + 24}
    C${x + 40},${y + 30} ${x + 100},${y - 10} ${x + 150},${y - 40} C${x + 190},${y - 70} ${x + 214},${y - 120} ${x + 220},${y - 170} C${x + 240},${y - 140} ${x + 230},${y - 90} ${x + 200},${y - 60} C${x + 140},${y - 20} ${x + 60},${y - 30} ${x},${y}Z" fill="#2a2018" stroke="${TKc}" stroke-width="9" stroke-linejoin="round"/>`; };
const gafas86 = (f) => typeof gafas83 === 'function' ? gafas83(f, '#2a2018', false) : '';
const pecas86 = (f) => { const g = _g(f); return [[-90, 40], [-60, 62], [-110, 70], [90, 40], [60, 62], [110, 70], [-75, 90], [80, 92]].map(([dx, dy]) => `<circle cx="${(dx < 0 ? g.L[0] : g.R[0]) + dx * .4 + lookSh()}" cy="${g.L[1] + dy}" r="9" fill="#c88a5a" opacity=".7"/>`).join(''); };
const barbaDias86 = (f) => { const g = _g(f), m = g.m || [595, 1000]; let s = ''; for (let i = 0; i < 70; i++) { const a = Math.PI * (.12 + .76 * (i / 69)), r = 300 + (i * 37 % 50); s += `<circle cx="${590 + Math.cos(a) * r * 1.02 + lookSh() * .5}" cy="${775 + Math.sin(a) * r * .95}" r="6" fill="#5a4a40" opacity=".55"/>`; } return s; };
const vendaCabeza86 = (f) => `<path d="M240,700 C420,640 760,640 940,700" stroke="#f4f0e4" stroke-width="56" fill="none"/><path d="M240,700 C420,640 760,640 940,700" stroke="${TKc}" stroke-width="6" fill="none" opacity=".4"/><circle cx="380" cy="682" r="16" fill="#c84a3a" opacity=".6"/>`;
// ---------- objetos de mano ----------
if (window.ACT && ACT.PROP) {
  ACT.PROP.almohada = s => `<g transform="scale(${s}) rotate(-70)"><path d="M-170,-90 C-120,-120 120,-120 170,-90 C190,-30 190,30 170,90 C120,120 -120,120 -170,90 C-190,30 -190,-30 -170,-90Z" fill="#f6f2e8" stroke="${TKc}" stroke-width="10"/><path d="M-170,-90 l-30,-26 M170,-90 l30,-26 M-170,90 l-30,26 M170,90 l30,26" stroke="${TKc}" stroke-width="10"/><path d="M-90,-40 C-30,-10 30,-10 90,-40" stroke="#c8c0b0" stroke-width="9" fill="none"/></g>`;
  ACT.PROP.manta = s => `<g transform="scale(${s}) rotate(-90)"><path d="M-140,-30 L140,-30 L170,260 C60,290 -60,290 -170,260Z" fill="#7a5a44" stroke="${TKc}" stroke-width="10"/><path d="M-150,40 L150,40 M-158,120 L158,120" stroke="#a8343a" stroke-width="18"/><path d="M-150,60 L150,60" stroke="#e8d8b0" stroke-width="7"/></g>`;
  ACT.PROP.taza = s => `<g transform="scale(${s}) rotate(-90)"><rect x="-60" y="-80" width="120" height="140" rx="16" fill="#e8e0d0" stroke="${TKc}" stroke-width="9"/><path d="M60,-40 C110,-40 110,30 60,30" stroke="${TKc}" stroke-width="18" fill="none"/><path d="M-30,-110 C-10,-140 -40,-170 -20,-200 M20,-110 C40,-140 10,-170 30,-200" stroke="#ffffff" stroke-width="10" fill="none" opacity=".7"/></g>`;
}
// ---------- REPARTO 86 ----------
// tapa: el gorro bajado tapando los ojos (para dormir) se pide con who:'dm' y hatOpt:'tapa' → se usa 'dmT'
Object.assign(CAST82, {
  // EL DORMILÓN: altísimo y desgarbado, gorro de lana verde con borla roja, capote largo y bufanda de rayas roja
  dm: { tipo: 'flaco', equip: ['hombreras', 'parche:#2a5a8a:#e8c84a'], ropa: 'capote86', pal: 'CAPOTE', H: 1.92, medidas: { wt: 170, wm: 170, wb: 160, h: 880, pierna: 860, lx: 48 }, sleeve: '#8e7a56',
    hat: id => gorroLana86(id, false) },
  dmT: { tipo: 'flaco', equip: ['hombreras', 'parche:#2a5a8a:#e8c84a'], ropa: 'capote86', pal: 'CAPOTE', H: 1.92, medidas: { wt: 170, wm: 170, wb: 160, h: 880, pierna: 860, lx: 48 }, sleeve: '#8e7a56',
    hat: id => gorroLana86(id, true) },
  dmP: { tipo: 'flaco', equip: [], ropa: 'pijama86', pal: 'PIJAMA', H: 1.92, medidas: { wt: 170, wm: 170, wb: 160, h: 880, pierna: 860, lx: 48 }, sleeve: '#d4dce6', hat: id => gorroDormir86(id) },
  // SARGENTO: grande y ancho, gorra de plato con visera, bigote de morsa, galones, correaje y funda de pistola
  sg: { tipo: 'fuerte', equip: ['hombreras', 'parche:#2a5a8a:#e8c84a', 'correaje', 'funda', 'medalla'], ropa: 'guer86Sarg', pal: 'OLIVA2', H: 1.88, medidas: { wt: 360, wm: 330, wb: 280, h: 820, pierna: 680, lx: 96 }, sleeve: '#9a8a58',
    hat: id => `<g transform="translate(0,-40)">${gorraVisera86(id)}</g>`, faceTop: (id, f) => bigoteMorsa(f) },
  // EL PECOSO (el de la almohada): pelirrojo con pecas, casco de plato, jersey de lana
  pc: { tipo: 'normal', equip: ['tirantes:#c8b488', 'cantimplora'], ropa: 'jersey86', pal: 'JERSEY', H: 1.80, medidas: { pierna: 640 }, sleeve: '#6e5a48',
    hat: id => `<g transform="translate(0,-70) rotate(-6,590,600)">${brodie(id, PAL82.KAKI)}</g>`, faceTop: (id, f) => pecas86(f) },
  // EL FLACO DE LAS GAFAS: gorra blanda con orejeras, gafas redondas, guerrera con cartucheras
  fg: { tipo: 'flaco', equip: ['hombreras', 'parche:#2a5a8a:#e8c84a', 'cartucheras:#c8b488:#b4a074', 'tirantes:#c8b488'], ropa: 'guer86', pal: 'OLIVA', H: 1.86, medidas: { pierna: 700 }, sleeve: '#a89a62',
    hat: id => `<g transform="translate(0,-40)">${gorraBlanda86(id)}</g>`, faceTop: (id, f) => gafas86(f) },
  // EL GRANDULLÓN: casco con funda de arpillera, barba de varios días, guerrera con cartucheras y cantimplora
  gr: { tipo: 'gordo', equip: ['hombreras', 'parche:#2a5a8a:#e8c84a', 'cartucheras:#c8b488:#b4a074', 'cantimplora'], ropa: 'guer86', pal: 'OLIVA', H: 1.86, medidas: { pierna: 600 }, sleeve: '#a89a62',
    hat: id => `<g transform="translate(0,-70)">${brodieSaco86(id)}</g>`, faceTop: (id, f) => barbaDias86(f) },
  // FONDO: el telefonista (auriculares) y el herido de la venda que remueve la cafetera, el del periscopio
  tl: { tipo: 'pera', equip: ['hombreras', 'parche:#2a5a8a:#e8c84a'], ropa: 'guer86', pal: 'OLIVA', H: 1.80, medidas: { pierna: 620 }, sleeve: '#a89a62',
    hat: id => `<g transform="translate(0,-40)">${gorraBlanda86(id)}</g>${auriculares(id)}` },
  vd: { tipo: 'normal', equip: ['tirantes:#c8b488'], ropa: 'jersey86', pal: 'JERSEY', H: 1.82, sleeve: '#6e5a48', hat: id => '', faceTop: (id, f) => vendaCabeza86(f) + barbaDias86(f) },
  ps: { tipo: 'fuerte', equip: ['hombreras', 'parche:#2a5a8a:#e8c84a', 'correaje', 'cartucheras:#c8b488:#b4a074'], ropa: 'guer86', pal: 'OLIVA2', H: 1.84, medidas: { wt: 320, wm: 300, wb: 250, pierna: 640 }, sleeve: '#9a8a58',
    hat: id => `<g transform="translate(0,-70) rotate(4,590,600)">${brodieSaco86(id)}</g>` },
  // EL FRANCOTIRADOR ENEMIGO: gorro redondo con cinta roja, bigote de puntas, guerrera gris con ribete rojo
  en: { tipo: 'pera', equip: ['hombreras:#565c52:#c8302a', 'correaje', 'medalla'], ropa: 'feld86', pal: 'FELD', H: 1.84, medidas: { wt: 230, wm: 330, wb: 300, h: 820, pierna: 640 }, sleeve: '#7e8478',
    hat: id => `<g transform="translate(0,-40)">${feldmutze86(id)}</g>`, faceTop: (id, f) => bigoteKaiser(f) },
});
