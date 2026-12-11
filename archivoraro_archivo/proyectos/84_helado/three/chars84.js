// chars84.js — reparto del 84 «El helado». Se carga DESPUÉS de chars82.js (plantilla 82): mismos cuerpos, cascos y caras aprobadas,
// con ropa de invierno. Personajes distintos por silueta: el helado (bufanda roja larga), el sargento (fuerte, bigote, galones),
// el gordo burlón (gorro de Papá Noel), el bajito de gafas y el francotirador enemigo (traje y capucha BLANCOS de nieve).
PAL82.NIEVE = ['#f4f6fa', '#e2e8f0', '#c4ceda', '#8a96a8', '#ffffff', '#ffffff'];
// nieve encima del casco (v2): colchón irregular con sombra azulada debajo, brillo y goterones que caen por el ala
const snowHat = () => `<path d="M285,452 C300,360 420,300 590,296 C760,300 880,360 895,452 C870,470 850,452 825,468 C800,486 770,470 742,476 C708,500 670,478 640,486 C600,506 560,480 525,490 C490,500 460,474 430,484 C395,496 372,470 345,474 C318,478 300,468 285,452Z" fill="#f7fbff" stroke="${TKc}" stroke-width="11" stroke-linejoin="round"/>
  <path d="M320,452 C360,470 400,462 440,470 C500,486 560,470 620,478 C690,488 760,466 860,456" stroke="#c9d8ea" stroke-width="16" fill="none" stroke-linecap="round" opacity=".9"/>
  <path d="M380,372 C430,338 500,322 560,320" stroke="#ffffff" stroke-width="18" fill="none" stroke-linecap="round"/><circle cx="700" cy="350" r="9" fill="#ffffff"/><circle cx="735" cy="372" r="5" fill="#ffffff"/>
  <path d="M470,486 C468,512 488,518 488,496" fill="#f7fbff" stroke="${TKc}" stroke-width="8"/><path d="M760,474 C758,500 778,506 778,482" fill="#f7fbff" stroke="${TKc}" stroke-width="8"/>`;
// bufanda roja de lana (cuello + punta colgando con rayas y flecos)
ROPA.helado = (P, y0, y1) => ROPA.guerrera(P, y0, y1) + `<path d="M${595 - 250},${y0 - 40} C${595 - 140},${y0 + 60} ${595 + 140},${y0 + 60} ${595 + 250},${y0 - 40} L${595 + 240},${y0 + 60} C${595 + 120},${y0 + 150} ${595 - 120},${y0 + 150} ${595 - 240},${y0 + 60}Z" fill="#d8342a" stroke="${TKc}" stroke-width="10" stroke-linejoin="round"/>
  <path d="M${595 + 120},${y0 + 90} L${595 + 200},${y0 + 420} L${595 + 330},${y0 + 390} L${595 + 230},${y0 + 70}Z" fill="#d8342a" stroke="${TKc}" stroke-width="10" stroke-linejoin="round"/>
  <path d="M${595 + 160},${y0 + 230} L${595 + 280},${y0 + 200} M${595 + 180},${y0 + 300} L${595 + 305},${y0 + 272}" stroke="#f4e4c8" stroke-width="22"/>
  ${[0, 1, 2, 3, 4].map(i => `<path d="M${595 + 205 + i * 27},${y0 + 418 - i * 6} l${4 + i},50" stroke="#b02218" stroke-width="10" stroke-linecap="round"/>`).join('')}
  <path d="M${595 - 180},${y0 + 40} C${595 - 80},${y0 + 95} ${595 + 80},${y0 + 95} ${595 + 180},${y0 + 40}" stroke="#f4e4c8" stroke-width="18" fill="none"/>`;
// gorro de PAPÁ NOEL (v2, pedido del usuario): bien calado hasta las cejas, con volumen (degradado y pliegues), ribete de pelo
// esponjoso hecho de bolitas, punta caída hacia un lado y pompón; `sw` balancea la punta (se anima en el vídeo).
const santaHat = (id, sw = 0) => { const tx = 860 + sw * 60, ty = 470 + Math.abs(sw) * 20;
  const fur = (x0, x1, y, r) => { let o = ''; for (let x = x0; x <= x1; x += r * 1.1) o += `<circle cx="${x}" cy="${y + Math.sin(x * .07) * 8}" r="${r + (x * 7 % 9)}" fill="url(#${id}Fu)"/>`; return o; };
  return `<defs><linearGradient id="${id}Sr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff4a4a"/><stop offset=".55" stop-color="#d81c24"/><stop offset="1" stop-color="#8e0e16"/></linearGradient>
   <radialGradient id="${id}Fu" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#ffffff"/><stop offset=".7" stop-color="#eef2f6"/><stop offset="1" stop-color="#c8d2de"/></radialGradient></defs>
  <path d="M265,575 C255,420 380,300 560,288 C700,280 800,330 850,400 C ${tx - 20},${ty - 120} ${tx + 30},${ty - 40} ${tx},${ty} C${tx - 60},${ty - 30} ${tx - 90},${ty - 90} 830,470 C860,520 900,560 915,575 Z" fill="url(#${id}Sr)" stroke="${TKc}" stroke-width="15" stroke-linejoin="round"/>
  <path d="M420,330 C480,300 560,296 620,304" stroke="#ff8a8a" stroke-width="18" fill="none" stroke-linecap="round" opacity=".7"/>
  <path d="M600,330 C660,380 700,460 700,560 M450,360 C470,430 480,500 470,570" stroke="#9a1018" stroke-width="10" fill="none" opacity=".55" stroke-linecap="round"/>
  <g stroke="${TKc}" stroke-width="9"><rect x="235" y="540" width="710" height="105" rx="52" fill="url(#${id}Fu)"/></g>${fur(255, 930, 548, 22)}${fur(265, 920, 630, 18)}
  <g transform="translate(${tx},${ty})"><circle r="62" fill="url(#${id}Fu)" stroke="${TKc}" stroke-width="10"/>${[0, 1, 2, 3, 4, 5].map(i => `<circle cx="${Math.cos(i) * 40}" cy="${Math.sin(i) * 40}" r="20" fill="url(#${id}Fu)"/>`).join('')}</g>`; };
// traje de invierno del francotirador (v2): blusón blanco con manchas gris-azuladas de camuflaje, pliegues, costuras, bolsillos,
// cinturón de lona con cartucheras, y capucha con borde de PELO; bufanda gris enrollada en el cuello.
ROPA.nieve = (P, y0, y1) => { const by = y0 + P.h * .64, cam = [[470, .25, 60], [700, .38, 48], [520, .55, 40], [660, .72, 55], [560, .85, 36], [760, .14, 30]];
  return `${cam.map(([x, f, r], i) => `<path d="M${x - r},${y0 + P.h * f} q${r * .4},${-r * .8} ${r},${-r * .3} q${r * .8},${-r * .2} ${r},${r * .5} q${-r * .1},${r * .9} ${-r},${r * .6} q${-r * .7},${r * .1} ${-r},${-r * .8}z" fill="${i % 2 ? '#a9b6c6' : '#c3cdd9'}"/>`).join('')}
  ${[-1, 1].map(sd => `<path d="M${595 + sd * 60},${y0 + 60} C${595 + sd * 90},${y0 + 300} ${595 + sd * 70},${y0 + 500} ${595 + sd * 110},${y1 - 40}" stroke="#aab6c6" stroke-width="12" fill="none" stroke-linecap="round"/>`).join('')}
  <path d="M595,${y0 + 40} L595,${by}" stroke="#aab6c6" stroke-width="8" stroke-dasharray="18 14"/>
  ${[-1, 1].map(sd => `<rect x="${595 + sd * 120 - 55}" y="${y0 + P.h * .3}" width="110" height="95" rx="12" fill="#e9eef4" stroke="${TKc}" stroke-width="7"/><path d="M${595 + sd * 120 - 55},${y0 + P.h * .3 + 28} h110" stroke="#aab6c6" stroke-width="6"/>`).join('')}
  <rect x="150" y="${by}" width="900" height="56" fill="#8c8a78" stroke="${TKc}" stroke-width="8"/>${[0, 1, 2, 3].map(i => `<rect x="${280 + i * 150}" y="${by - 14}" width="90" height="74" rx="10" fill="#6e6c5c" stroke="${TKc}" stroke-width="6"/>`).join('')}
  <path d="M${595 - 230},${y0 - 30} C${595 - 120},${y0 + 70} ${595 + 120},${y0 + 70} ${595 + 230},${y0 - 30} L${595 + 220},${y0 + 60} C${595 + 110},${y0 + 140} ${595 - 110},${y0 + 140} ${595 - 220},${y0 + 60}Z" fill="#9aa4b2" stroke="${TKc}" stroke-width="9"/>
  <path d="M${595 - 170},${y0 + 30} C${595 - 60},${y0 + 85} ${595 + 60},${y0 + 85} ${595 + 170},${y0 + 30}" stroke="#7c8696" stroke-width="12" fill="none"/>`; };
// capucha con borde de pelo (bolitas grises alrededor de la cara) y manchas de camuflaje
const capucha = id => { let fur = ''; for (let i = 0; i < 34; i++) { const a = i / 34 * 6.283, rx = 300, ry = 310, x = 590 + Math.cos(a) * rx, y = 780 + Math.sin(a) * ry; fur += `<circle cx="${x.toFixed(0)}" cy="${y.toFixed(0)}" r="${34 + (i * 13 % 14)}" fill="${i % 3 ? '#e6e9ee' : '#cfd5de'}" stroke="#8a96a8" stroke-width="4"/>`; }
  return `<path d="M590,300 C860,300 1010,470 1010,760 C1010,1010 880,1150 590,1150 C300,1150 170,1010 170,760 C170,470 320,300 590,300Z M590,470 C420,470 300,590 300,790 C300,960 420,1060 590,1060 C760,1060 880,960 880,790 C880,590 760,470 590,470Z" fill="#f4f6fa" fill-rule="evenodd" stroke="${TKc}" stroke-width="16"/>
  <path d="M260,560 q40,-60 100,-40 q40,30 0,70z M820,600 q60,-20 90,40 q-20,50 -80,20z M400,360 q60,-30 110,0 q-20,40 -90,30z" fill="#c8d0dc"/>
  <path d="M300,560 C360,430 470,370 590,366" stroke="#ffffff" stroke-width="22" fill="none" stroke-linecap="round"/>${fur}`; };
Object.assign(CAST82, {
  hel: { tipo: 'normal', ropa: 'helado', pal: 'KAKI', hat: id => `<g transform="translate(0,-70) rotate(-4,590,600)">${brodie(id, PAL82.KAKI)}${snowHat()}</g>` },
  sar4: { tipo: 'fuerte', ropa: 'sargento', pal: 'KAKI2', hat: id => `<g transform="translate(0,-75)">${brodie(id, PAL82.KAKI2)}${snowHat()}</g>`, faceTop: (id, f) => mustache2(id, f) },
  gor4: { tipo: 'gordo', ropa: 'guerrera', pal: 'KAKI', hat: id => `<g transform="translate(0,-34)">${santaHat(id, window.__SANTA_SW || 0)}</g>` },
  sol1: { tipo: 'normal', ropa: 'guerrera', pal: 'KAKI2', hat: id => `<g transform="translate(0,-70) rotate(3,590,600)">${brodie(id, PAL82.KAKI2)}${snowHat()}</g>` },
  sol2: { tipo: 'flaco', ropa: 'guerrera', pal: 'KAKI', hat: id => `<g transform="translate(0,-70) rotate(-6,590,600)">${brodie(id, PAL82.KAKI)}${snowHat()}</g>` },
  baj4: { tipo: 'bajito', ropa: 'guerrera', pal: 'KAKI', hat: id => `<g transform="translate(0,-70) rotate(5,590,600)">${brodie(id, PAL82.KAKI)}${snowHat()}</g>`, faceTop: (id, f) => glasses2(f, '#3a2a20', 80) },
  ene: { tipo: 'normal', ropa: 'nieve', pal: 'NIEVE', hat: id => capucha(id) },
});
// ---------- (v3, 11-12) EL COMPAÑERO del helado: personaje NUEVO pedido por el usuario. Alto y flaco, gorro de piel con orejeras
// (ushanka) atadas con cordones, prismáticos al cuello y, como el helado, una SÁBANA BLANCA de camuflaje echada por los hombros.
const capa = (P, y0, sheet = '#f3f5f8') => { const w = (P.wt || 220) + 70, yb = y0 + P.h * .62;   // sábana abierta por delante (dos faldones)
  return [-1, 1].map(sd => { const X = v => 595 + sd * v; return `<path d="M${X(w * .42)},${y0 - 25} C${X(w * .8)},${y0 - 40} ${X(w)},${y0} ${X(w + 25)},${y0 + 60} L${X(w + 45)},${yb} q${-sd * 35},26 ${-sd * 70},0 q${-sd * 35},26 ${-sd * 70},2 q${-sd * 30},22 ${-sd * 60},-4 C${X(w * .5)},${y0 + 300} ${X(w * .52)},${y0 + 120} ${X(w * .42)},${y0 - 25}Z" fill="${sheet}" stroke="${TKc}" stroke-width="10" stroke-linejoin="round"/>
    <path d="M${X(w * .8)},${y0 + 70} C${X(w * .78)},${y0 + 220} ${X(w * .86)},${y0 + 330} ${X(w * .8)},${yb - 15}" stroke="#c9d3df" stroke-width="12" fill="none" stroke-linecap="round"/>`; }).join(''); };
const prismaticos = (y) => `<path d="M480,${y - 260} L560,${y - 20} M710,${y - 260} L630,${y - 20}" stroke="#4a3a2a" stroke-width="12" fill="none"/>
  ${[-1, 1].map(sd => `<rect x="${595 + sd * 48 - 38}" y="${y - 30}" width="76" height="120" rx="18" fill="#2e2a26" stroke="${TKc}" stroke-width="8"/><ellipse cx="${595 + sd * 48}" cy="${y + 90}" rx="34" ry="12" fill="#7fa6c8" stroke="${TKc}" stroke-width="6"/>`).join('')}
  <rect x="567" y="${y + 10}" width="56" height="36" fill="#4a443c" stroke="${TKc}" stroke-width="6"/>`;
ROPA.com = (P, y0, y1) => ROPA.guerrera(P, y0, y1) + capa(P, y0) + prismaticos(y0 + P.h * .3);
ROPA.helado3 = (P, y0, y1) => ROPA.helado(P, y0, y1) + capa(P, y0);
// ushanka v2 (11-12, el usuario: «el gorro está bug»): las orejeras cuelgan POR FUERA de la cabeza (no se cruzan con el contorno),
// copa ajustada a la cabeza con dos costuras, ribete de piel ancho y esponjoso, y un poco de nieve DENTRO de la copa (nada flotando).
const ushanka = id => { const fur = (x0, x1, y, r, c) => { let o = ''; for (let x = x0; x <= x1; x += r * 1.05) o += `<circle cx="${x}" cy="${y + Math.sin(x * .09) * 6}" r="${r + (x * 7 % 7)}" fill="${c}"/>`; return o; };
  return `<defs><radialGradient id="${id}Us" cx=".4" cy=".3" r=".85"><stop offset="0" stop-color="#8a6644"/><stop offset="1" stop-color="#553b26"/></radialGradient>
    <linearGradient id="${id}Uf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e2cfae"/><stop offset="1" stop-color="#b4977a"/></linearGradient></defs>
  ${[-1, 1].map(sd => `<path d="M${590 + sd * 300},560 C${590 + sd * 360},600 ${590 + sd * 372},720 ${590 + sd * 352},840 C${590 + sd * 330},880 ${590 + sd * 290},876 ${590 + sd * 282},840 C${590 + sd * 300},760 ${590 + sd * 300},660 ${590 + sd * 282},580Z" fill="url(#${id}Uf)" stroke="${TKc}" stroke-width="12" stroke-linejoin="round"/>
    <path d="M${590 + sd * 318},850 C${590 + sd * 322},900 ${590 + sd * 312},930 ${590 + sd * 320},975" stroke="#3a2a1c" stroke-width="7" fill="none" stroke-linecap="round"/>`).join('')}
  <path d="M282,575 C270,430 400,338 590,334 C780,338 910,430 898,575 Z" fill="url(#${id}Us)" stroke="${TKc}" stroke-width="14" stroke-linejoin="round"/>
  <path d="M590,340 C585,420 588,480 590,540 M455,372 C470,440 476,500 470,550 M725,372 C710,440 704,500 710,550" stroke="#3e2a1a" stroke-width="8" fill="none" stroke-linecap="round"/>
  <path d="M430,372 C480,350 530,344 570,344" stroke="#a5835e" stroke-width="14" fill="none" stroke-linecap="round"/>
  <path d="M470,352 C520,336 660,334 710,352 C680,370 640,362 600,372 C560,362 510,372 470,352Z" fill="#f4f8fc" stroke="${TKc}" stroke-width="6"/>
  <rect x="250" y="510" width="680" height="120" rx="56" fill="url(#${id}Uf)" stroke="${TKc}" stroke-width="12"/>${fur(272, 908, 516, 19, '#ead9bc')}${fur(282, 898, 612, 15, '#b9a07f')}`; };
CAST82.com = { tipo: 'flaco', ropa: 'com', pal: 'KAKI2', hat: id => `<g transform="translate(0,-30)">${ushanka(id)}</g>` };
CAST82.hel3 = Object.assign({}, CAST82.hel, { ropa: 'helado3' });
// puñado de nieve en la mano (bola irregular con contorno y migas)
if (window.ACT && ACT.PROP) {
  ACT.PROP.nieve = s => `<g transform="scale(${s})"><path d="M-70,10 C-80,-40 -40,-75 0,-70 C40,-85 85,-45 75,0 C90,40 45,80 0,70 C-45,85 -85,50 -70,10Z" fill="#ffffff" stroke="${TKc}" stroke-width="12" stroke-linejoin="round"/>
    <path d="M-35,-35 C-15,-50 10,-50 25,-40" stroke="#dbe6f2" stroke-width="12" fill="none" stroke-linecap="round"/><circle cx="-90" cy="70" r="12" fill="#fff" stroke="${TKc}" stroke-width="6"/><circle cx="70" cy="95" r="9" fill="#fff" stroke="${TKc}" stroke-width="5"/></g>`;
}
// ---- gorros v3 (11-12, el usuario: «que los gorros sean UNA SOLA PIEZA»): una sola silueta con un único contorno;
// las partes (copa, ribete de piel, orejeras / ala, nieve) van pintadas DENTRO con recorte, sin contornos negros propios.
const ushanka1 = id => { const O = `M245,852 C232,760 236,660 262,600 C248,560 262,520 285,505 C300,400 420,330 590,326 C760,330 880,400 895,505 C918,520 932,560 918,600 C944,660 948,760 935,852 C922,884 880,886 868,852 C872,780 874,700 866,640 C760,660 420,660 314,640 C306,700 308,780 312,852 C300,886 258,884 245,852Z`;
  let fur = ''; for (let i = 0; i < 46; i++) { const x = 250 + i * 15, y = 515 + (i * 37 % 11); fur += `<circle cx="${x}" cy="${y}" r="${16 + (i * 7 % 6)}" fill="#efdfc4"/>`; }
  for (let i = 0; i < 40; i++) { const x = 262 + i * 17, y = 630 + (i * 23 % 9); fur += `<circle cx="${x}" cy="${y}" r="${12 + (i * 5 % 5)}" fill="#b19a7a"/>`; }
  return `<defs><clipPath id="${id}Uc"><path d="${O}"/></clipPath><radialGradient id="${id}Us" cx=".4" cy=".3" r=".85"><stop offset="0" stop-color="#8d6847"/><stop offset="1" stop-color="#553b26"/></radialGradient>
    <linearGradient id="${id}Uf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e4d2b2"/><stop offset="1" stop-color="#b2967a"/></linearGradient></defs>
  <g clip-path="url(#${id}Uc)"><rect x="200" y="300" width="780" height="600" fill="url(#${id}Uf)"/>
    <path d="M250,520 C262,410 410,330 590,330 C770,330 918,410 930,520 C780,500 400,500 250,520Z" fill="url(#${id}Us)"/>
    <path d="M590,336 C586,410 588,460 590,505 M455,370 C468,430 472,470 470,508 M725,370 C712,430 708,470 710,508" stroke="#3e2a1a" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>
    <path d="M430,372 C480,350 530,342 570,342" stroke="#a5835e" stroke-width="14" fill="none" stroke-linecap="round"/>
    <path d="M440,356 C500,334 680,332 740,356 C700,372 650,362 600,374 C550,362 490,374 440,356Z" fill="#f4f8fc"/>
    ${fur}<path d="M262,600 C270,700 268,780 270,850 M918,600 C910,700 912,780 910,850" stroke="#9c8466" stroke-width="10" fill="none" opacity=".6"/></g>
  <path d="${O}" fill="none" stroke="${TKc}" stroke-width="13" stroke-linejoin="round"/>
  ${[-1, 1].map(sd => `<path d="M${590 + sd * 300},870 C${590 + sd * 304},905 ${590 + sd * 296},935 ${590 + sd * 302},970" stroke="#3a2a1c" stroke-width="7" fill="none" stroke-linecap="round"/>`).join('')}`; };
const casco1 = (id, c) => { const O = `M90,560 C120,530 230,522 252,520 C262,372 404,298 590,296 C776,298 918,372 928,520 C950,522 1060,530 1090,560 C1110,600 1060,625 590,628 C120,625 70,600 90,560Z`;
  return `<defs><clipPath id="${id}Cc"><path d="${O}"/></clipPath><radialGradient id="${id}Cb" cx=".35" cy=".25" r=".9"><stop offset="0" stop-color="${c[4]}"/><stop offset=".4" stop-color="${c[0]}"/><stop offset="1" stop-color="${c[3]}"/></radialGradient></defs>
  <g clip-path="url(#${id}Cc)"><rect x="60" y="280" width="1060" height="380" fill="${c[1]}"/>
    <path d="M252,540 C262,372 404,298 590,296 C776,298 918,372 928,540 C800,575 380,575 252,540Z" fill="url(#${id}Cb)"/>
    <path d="M258,545 C380,575 800,575 922,545" stroke="${c[3]}" stroke-width="12" fill="none" opacity=".8"/>
    <path d="M150,585 C400,612 780,612 1030,585" stroke="${c[3]}" stroke-width="8" fill="none" opacity=".35"/>
    <path d="M240,470 C262,360 420,292 590,290 C760,292 918,360 940,470 C900,488 872,470 846,486 C810,504 772,484 736,492 C700,512 660,490 624,498 C590,516 550,494 514,502 C476,512 444,488 408,496 C372,506 340,486 304,494 C280,500 256,488 240,470Z" fill="#f7fbff"/>
    <path d="M262,474 C300,492 340,484 380,494 C440,508 500,494 560,500 C640,512 720,490 800,492 C850,494 890,486 920,474" stroke="#c9d8ea" stroke-width="14" fill="none" stroke-linecap="round"/>
    <path d="M380,372 C430,338 500,322 560,320" stroke="#ffffff" stroke-width="18" fill="none" stroke-linecap="round"/>
    <path d="M110,566 C300,548 420,560 470,566 C520,560 640,556 700,566 C800,556 980,552 1074,566" stroke="#f7fbff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".9"/></g>
  <path d="${O}" fill="none" stroke="${TKc}" stroke-width="15" stroke-linejoin="round"/>
  <path d="M478,500 C476,528 494,534 496,508" fill="#f7fbff" stroke="${TKc}" stroke-width="6"/><path d="M770,494 C768,522 786,528 788,500" fill="#f7fbff" stroke="${TKc}" stroke-width="6"/>`; };
CAST82.com.hat = id => `<g transform="translate(0,-30)">${ushanka1(id)}</g>`;
for (const k of ['hel', 'hel3', 'sar4', 'sol1', 'sol2', 'baj4']) if (CAST82[k]) { const f = CAST82[k].hat.toString(); const m = f.match(/translate\(0,(-?\d+)\)(?: rotate\((-?[\d.]+),590,600\))?/); const ty = m ? m[1] : -70, rt = m && m[2] ? m[2] : 0, pal = /KAKI2/.test(f) ? 'KAKI2' : 'KAKI';
  CAST82[k].hat = id => `<g transform="translate(0,${ty}) rotate(${rt},590,600)">${casco1(id, PAL82[pal])}</g>`; }
// ojos de SORPRESA más pequeños y separados (11-12, el usuario veía «gafas»: los dos aros grandes casi se tocaban)
(function () { if (typeof CARAS_CALCO === 'undefined' || !CARAS_CALCO.k_sorpresa) return; CARAS_CALCO.k_sorpresa0 = CARAS_CALCO.k_sorpresa;
  const S = CARAS_CALCO.k_sorpresa.split(/(?=M)/), info = S.map(q => { const n = q.match(/-?[\d.]+/g).map(Number), xs = n.filter((_, i) => i % 2 == 0), ys = n.filter((_, i) => i % 2);
    return { x0: Math.min(...xs), x1: Math.max(...xs), y0: Math.min(...ys), y1: Math.max(...ys) }; });
  const cy = info.map(o => (o.y0 + o.y1) / 2), up = info.map((o, i) => i).filter(i => info[i].y0 < 880).sort((a, b) => cy[a] - cy[b]).slice(0, 2);
  const map = (q, fn) => q.replace(/(-?[\d.]+),(-?[\d.]+)/g, (m, x, y) => { const r = fn(+x, +y); return r[0].toFixed(1) + ',' + r[1].toFixed(1); });
  CARAS_CALCO.k_sorpresa = S.map((q, i) => { const b = info[i]; if (b.y0 > 880 || up.includes(i)) return q; const cx = (b.x0 + b.x1) / 2, c2 = (b.y0 + b.y1) / 2, k = .66, dx = cx < 640 ? -12 : 12;
    return map(q, (x, y) => [cx + dx + (x - cx) * k, c2 + 6 + (y - c2) * k]); }).join(''); })();
