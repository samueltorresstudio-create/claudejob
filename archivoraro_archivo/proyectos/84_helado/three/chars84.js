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
// (11-12) k_sorpresa ORIGINAL (ojos de aro con puntito): al usuario le GUSTA así; no tocarla.
// ---- traje del francotirador v3 (11-12, el usuario: «mejora muchísimo el traje del francotirador»): bata de nieve (maskhalat)
// de tela con volumen (sombreado de cilindro), pliegues fruncidos por el cinturón, camuflaje roto muy suave, tapeta con botones,
// correaje de cuero en Y con hebillas, cinturón con cartucheras de cinco peines, funda de la mira colgando, nieve en los hombros
// y tiras de arpillera blanca colgando. La capucha es de TELA (una sola pieza): borde fruncido con cordón y dos cordones con
// pasadores, sombra profunda alrededor de la cara, pliegues, nieve encima y un braga de lana bajo la barbilla.
ROPA.nieve = (P, y0, y1) => { const X = 595, by = y0 + P.h * .62, W = P.wt, id = 'rnv3' + Math.round(P.h);
  const cam = [[440, .18, 70, -.4], [730, .26, 55, .5], [500, .47, 48, .2], [690, .55, 62, -.3], [560, .8, 44, .6], [770, .82, 40, .1], [400, .74, 46, -.2]];
  const blob = (x, y, r, a) => `<path transform="rotate(${a * 60},${x},${y})" d="M${x - r},${y} c${r * .2},${-r * .7} ${r * .9},${-r * .8} ${r * 1.2},${-r * .45} c${r * .5},${-r * .3} ${r * 1.1},${r * .1} ${r * .8},${r * .5} c${-r * .1},${r * .5} ${-r * .7},${r * .7} ${-r * 1.1},${r * .45} c${-r * .4},${r * .2} ${-r * 1},${r * .1} ${-r * .9},${-r * .5}z"/>`;
  const fold = (x, ya, yb, b) => `<path d="M${x},${ya} C${x + b},${(ya * 2 + yb) / 3} ${x - b * .6},${(ya + yb * 2) / 3} ${x + b * .3},${yb}"/>`;
  return `<defs><linearGradient id="${id}g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#aebbcc"/><stop offset=".22" stop-color="#e8edf3"/><stop offset=".45" stop-color="#fbfcfe"/><stop offset=".7" stop-color="#e4e9f0"/><stop offset="1" stop-color="#9eabbe"/></linearGradient>
    <linearGradient id="${id}c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a5a32"/><stop offset="1" stop-color="#5e3a1e"/></linearGradient></defs>
  <rect x="150" y="${y0 - 60}" width="900" height="${P.h + 140}" fill="url(#${id}g)"/>
  <g fill="#b8c4d2" opacity=".55">${cam.map(([x, f, r, a]) => blob(x, y0 + P.h * f, r, a)).join('')}</g>
  <g fill="#ffffff" opacity=".7">${cam.slice(0, 4).map(([x, f, r, a]) => blob(x + 30, y0 + P.h * f + 10, r * .45, -a)).join('')}</g>
  <g stroke="#9aa8ba" stroke-width="9" fill="none" stroke-linecap="round" opacity=".8">${fold(X - W * .55, y0 + 120, by - 20, 26)}${fold(X + W * .5, y0 + 140, by - 30, -24)}${fold(X - W * .2, y0 + 260, by - 10, 14)}
    ${[-3, -2, -1, 1, 2, 3].map(i => `<path d="M${X + i * 62},${by + 64} q${i * 6},${50} ${i * 14},${110 + Math.abs(i) * 12}"/>`).join('')}
    ${[-3, -2, -1, 1, 2, 3].map(i => `<path d="M${X + i * 58},${by - 4} q${i * 3},-40 ${i * 9},-${70 + Math.abs(i) * 10}"/>`).join('')}</g>
  <path d="M${X + 4},${y0 + 60} L${X + 4},${by}" stroke="#a6b2c2" stroke-width="10"/><path d="M${X - 6},${y0 + 60} L${X - 6},${by}" stroke="#ffffff" stroke-width="6"/>
  ${[0, 1, 2].map(i => `<rect x="${X - 13}" y="${y0 + 150 + i * 110}" width="26" height="40" rx="9" fill="#e7dcc4" stroke="${TKc}" stroke-width="5"/>`).join('')}
  ${[-1, 1].map(sd => `<path d="M${X + sd * W * .62},${y0 + 10} C${X + sd * W * .5},${y0 + 160} ${X + sd * 130},${by - 160} ${X + sd * 105},${by + 4}" stroke="url(#${id}c)" stroke-width="34" fill="none"/>
    <path d="M${X + sd * W * .62},${y0 + 10} C${X + sd * W * .5},${y0 + 160} ${X + sd * 130},${by - 160} ${X + sd * 105},${by + 4}" stroke="${TKc}" stroke-width="44" fill="none" opacity=".0"/>
    <path d="M${X + sd * W * .6 - 2},${y0 + 30} C${X + sd * W * .48},${y0 + 170} ${X + sd * 128},${by - 150} ${X + sd * 104},${by - 10}" stroke="#b08454" stroke-width="5" fill="none" stroke-dasharray="10 12"/>
    <rect x="${X + sd * 150 - 26}" y="${y0 + 205}" width="52" height="40" rx="6" fill="none" stroke="#c9a24a" stroke-width="9"/>`).join('')}
  <path d="M${X - W * .62 - 17},${y0 + 10} l0,0" stroke="none"/>
  <rect x="150" y="${by}" width="900" height="62" fill="url(#${id}c)" stroke="${TKc}" stroke-width="8"/><path d="M150,${by + 14} H1050 M150,${by + 48} H1050" stroke="#b08454" stroke-width="4" stroke-dasharray="12 10"/>
  <rect x="${X - 44}" y="${by - 10}" width="88" height="82" rx="10" fill="none" stroke="#d8b450" stroke-width="13"/><path d="M${X},${by + 4} V${by + 58}" stroke="#d8b450" stroke-width="10"/>
  ${[-2, -1, 1, 2].map(i => { const x = X + i * 120 - (i > 0 ? 40 : 60); return `<g><rect x="${x}" y="${by - 26}" width="100" height="112" rx="12" fill="#6e4a2a" stroke="${TKc}" stroke-width="7"/><path d="M${x + 4},${by - 22} h92 v44 q-46,16 -92,0z" fill="#8a5e36" stroke="${TKc}" stroke-width="6"/><circle cx="${x + 50}" cy="${by + 22}" r="9" fill="#d8b450" stroke="${TKc}" stroke-width="4"/><path d="M${x + 14},${by + 56} h72" stroke="#4e321a" stroke-width="5"/></g>`; }).join('')}
  <g transform="rotate(-8,${X + W * .85},${by + 60})"><rect x="${X + W * .85 - 34}" y="${by + 50}" width="68" height="210" rx="22" fill="#5b4a36" stroke="${TKc}" stroke-width="7"/><rect x="${X + W * .85 - 38}" y="${by + 44}" width="76" height="46" rx="14" fill="#7a6448" stroke="${TKc}" stroke-width="6"/><path d="M${X + W * .85 - 20},${by + 120} v120" stroke="#3c3022" stroke-width="5"/></g>
  ${[[-1, .8, 0], [1, .74, 1], [-1, .5, 2]].map(([sd, f, i]) => { const x = X + sd * W * f, w = 34 - i * 6, L = 330 + i * 60; return `<path d="M${x - w},${y0 + 30} C${x - w + sd * 10},${y0 + L * .4} ${x - w - sd * 14},${y0 + L * .7} ${x - w + sd * 4},${y0 + L} l${w * .4},-18 l${w * .4},22 l${w * .4},-20 l${w * .4},16 l${w * .4},-12 C${x + w + sd * 10},${y0 + L * .7} ${x + w - sd * 12},${y0 + L * .4} ${x + w},${y0 + 30}Z" fill="#f2f5f9" stroke="#9fb0c4" stroke-width="5" stroke-linejoin="round"/><path d="M${x - 4},${y0 + 50} C${x + sd * 8},${y0 + L * .5} ${x - sd * 8},${y0 + L * .7} ${x},${y0 + L - 30}" stroke="#c4cfdc" stroke-width="5" fill="none"/>`; }).join('')}
  <path d="M150,${y1 - 40} q60,30 120,0 q60,30 120,0 q60,30 120,0 q60,30 120,0 q60,30 120,0 q60,30 120,0 q60,30 120,0 q60,30 120,0" stroke="#9aa8ba" stroke-width="10" fill="none"/>`; };
const capucha3 = id => { const O = `M590,288 C800,288 960,400 1010,600 C1050,770 1030,960 960,1090 C930,1140 880,1166 820,1166 L360,1166 C300,1166 250,1140 220,1090 C150,960 130,770 170,600 C220,400 380,288 590,288Z`;
  const H = `M590,452 C410,452 290,590 292,790 C294,970 420,1072 590,1072 C760,1072 886,970 888,790 C890,590 770,452 590,452Z`;
  return `<defs><clipPath id="${id}Cp3Hc"><path d="${O} ${H}" clip-rule="evenodd"/></clipPath>
    <radialGradient id="${id}Cp3Hg" cx=".38" cy=".25" r=".85"><stop offset="0" stop-color="#ffffff"/><stop offset=".55" stop-color="#eef2f7"/><stop offset="1" stop-color="#a9b6c8"/></radialGradient>
    <radialGradient id="${id}Cp3Hs" cx=".5" cy=".52" r=".5"><stop offset=".84" stop-color="#5c6a80" stop-opacity="0"/><stop offset=".93" stop-color="#4a566a" stop-opacity=".55"/><stop offset="1" stop-color="#3a4456" stop-opacity=".85"/></radialGradient></defs>
  <g clip-path="url(#${id}Cp3Hc)"><rect x="100" y="260" width="1000" height="940" fill="url(#${id}Cp3Hg)"/>
    <g fill="#b9c5d4" opacity=".5"><path d="M240,640 q50,-70 120,-40 q40,40 -10,90 q-70,20 -110,-50z"/><path d="M830,560 q70,-20 110,50 q-10,60 -80,40 q-50,-30 -30,-90z"/><path d="M450,330 q80,-40 140,0 q-30,50 -110,40z"/></g>
    <g stroke="#a3b1c3" stroke-width="10" fill="none" stroke-linecap="round" opacity=".85">${[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11].map(i => { const a = -2.6 + i * .47, c = Math.cos(a), s = Math.sin(a); return `<path d="M${590 + c * 312},${770 + s * 330} q${c * 30 + s * 12},${s * 30 - c * 12} ${c * 70},${s * 74}"/>`; }).join('')}
      <path d="M590,300 C585,360 590,410 600,450"/><path d="M380,350 C340,420 300,500 285,600"/><path d="M800,350 C840,420 880,500 895,600"/></g>
    <path d="M330,380 C400,320 480,300 560,298" stroke="#ffffff" stroke-width="22" fill="none" stroke-linecap="round"/>
    <path d="M200,1060 C300,1120 420,1150 590,1150 C760,1150 880,1120 980,1060" stroke="#9aa8ba" stroke-width="12" fill="none"/></g>
  <path d="${O}" fill="none" stroke="${TKc}" stroke-width="15" stroke-linejoin="round"/>
  <path d="${H}" fill="url(#${id}Cp3Hs)" stroke="none"/>
  <path d="${H}" fill="none" stroke="#e6ecf3" stroke-width="40"/><path d="${H}" fill="none" stroke="#b6c3d3" stroke-width="40" stroke-dasharray="26 30" opacity=".9"/>
  <path d="${H}" fill="none" stroke="${TKc}" stroke-width="10"/>
  <path d="M296,830 C300,930 380,1040 470,1080" stroke="#8a6a44" stroke-width="10" fill="none" opacity=".0"/>
  ${[-1, 1].map(sd => `<path d="M${590 + sd * 70},1080 C${590 + sd * 80},1140 ${590 + sd * 60},1190 ${590 + sd * 74},1250" stroke="#d9cdb4" stroke-width="10" fill="none" stroke-linecap="round"/><rect x="${590 + sd * 74 - 14}" y="1240" width="28" height="44" rx="10" fill="#8a5e36" stroke="${TKc}" stroke-width="5"/>`).join('')}
`; };   // (11-12) SIN el montón de nieve encima de la cabeza (al usuario no le gusta)
CAST82.ene.hat = id => capucha3(id);
// ---- (11-12) FRANCOTIRADOR TUMBADO con cuerpo (el usuario: «parece que solo tiene cabeza y no cuerpo, rarísimo»).
// Dibujo en coordenadas del personaje (pies del dibujo en 595,2100; 1700 = altura). Cabeza del reparto (PJ82 recortada) levantada delante
// y el cuerpo TUMBADO detrás en horizontal: bata blanca con pliegues, cinturón, piernas, botas con suela, sábana con nieve por encima,
// antebrazos delante sujetando el fusil. o = { ...ch, len: largo del cuerpo (def. 1500), breath: 0-1 (el pecho sube), kick: 0-1 (mueve un pie) }
const TONE = h => { const k = (1 - h), f = [.91, .894, .878]; return [0, 1, 2].map(i => [0, 1, 2].map(j => i === j ? (.86 * k).toFixed(3) : 0).join(' ') + ' 0 ' + (.02 * k + h * f[i]).toFixed(3)).join('  ') + '  0 0 0 1 0'; };
window.PRONE = function (ch) {
  const id = ch.id, L = ch.len || 620, by = 2060, k = ch.breath || 0, kick = ch.kick || 0;
  // (v13, el usuario: «cambia de cara de golpe, parece robótico») al cambiar de cara: fundido de la cara vieja a la nueva (.3 s) con un
  // parpadeo en medio y un gesto de cabeza (se encoge y se estira), en vez de un salto seco
  // (v13b, referencia del erizo checo) la cara cambia con un GESTO de cabeza grande con rebote (.45 s: se inclina, da un respingo y se asienta);
  // la cara en sí cambia en el primer 2/3 con los ojos cerrados; mientras tanto la cabeza nunca está quieta (balanceo; bota si sonríe)
  const gu = ch.faceFrom && ch.faceFrom !== ch.face && ch.faceU < 1 ? Math.max(0, ch.faceU) : 1, fu = Math.min(1, gu * 1.5);
  const okB = f => typeof MORPH === "undefined" || !CARAS_CALCO[f] || MORPH.simple(f);   // (v13d) el parpadeo rompe las caras de más piezas (guiño, saltones: salía un rectángulo negro)
  const mk = (f, bl) => PJ82(Object.assign({}, ch, { face: f, faceFrom: undefined, faceU: undefined, blink: okB(f) ? bl : 0, pose: { L: { d: [-60, 300] }, R: { d: [60, 300] } }, legIK: undefined }));
  let head; if (fu < 1) { const v = okB(ch.face) ? Math.min(1, Math.max(0, (fu - .22) / .36)) : Math.min(1, Math.max(0, (fu - .6) / .25)), sm = v * v * (3 - 2 * v), bl = fu > .1 && fu < .72 ? 1 : ch.blink; /* la cara cambia con los ojos cerrados (sin caras dobles) */ head = sm >= 1 ? mk(ch.face, bl) : sm <= 0 ? mk(ch.faceFrom, bl) : mk(ch.faceFrom, bl) + `<g opacity="${sm.toFixed(3)}">${mk(ch.face, bl)}</g>`; } else head = mk(ch.face, ch.blink);
  const T_ = ch._t || 0, dirG = ((ch.face.length + (ch.faceFrom || '').length) % 2) ? 1 : -1, sp = gu < 1 ? Math.exp(-4.5 * gu) * Math.sin(Math.PI * 1.6 * gu) : 0;
  const ri = /contento|sonrisa|risa|chulo/.test(ch.face) && !ch.noIdle ? 1 : 0, bote = ri ? 6 * Math.abs(Math.sin(T_ * 9)) * (/contento|risa/.test(ch.face) ? 1 : .35) : 0;
  const tl = (ch.noIdle ? 0 : 1.5 * Math.sin(T_ * 1.6) + .8 * Math.sin(T_ * 2.9 + 1)) + 5 * dirG * sp, up = -12 * (gu < 1 ? Math.sin(Math.PI * Math.min(1, gu * 2.2)) * (1 - gu) : 0) - bote;
  const sq = gu < 1 ? Math.sin(2 * Math.PI * Math.min(1, gu * 1.6)) * (1 - gu) : 0;
  const gest = `translate(0,${up.toFixed(1)}) translate(595,1500) rotate(${tl.toFixed(2)}) scale(${(1 + .025 * sq).toFixed(3)},${(1 - .035 * sq).toFixed(3)}) translate(-595,-1500)`;
  const ink = '#1a1210', W1 = '#f4f6f8', W2 = '#dde4ea', W3 = '#b9c4ce';
  // (v3) VISTO DE FRENTE (planos desde la granja): mira y apunta HACIA la cámara. Detrás asoma la espalda y las suelas de las botas;
  // brazos finos con los codos en la nieve; fusil de frente (boca del cañón y lente de la mira); metido en la nieve, con sombra.
  if (ch.front) { const TK = '#261717', cx = 595; let o = '';
    // (v10, el usuario: «de frente se ve súper raro») fuera la cúpula blanca (parecía un huevo / un iglú) y las suelas a los lados (parecían cajas):
    // solo HOMBROS bajos con la chaqueta blanca, como un soldado tumbado visto de frente
    o += `<path d="M${cx - 470},${by - 40} C${cx - 470},${by - 250} ${cx - 360},${by - 330} ${cx - 200},${by - 340} L${cx + 200},${by - 340} C${cx + 360},${by - 330} ${cx + 470},${by - 250} ${cx + 470},${by - 40} Z" fill="${W2}" stroke="${ink}" stroke-width="16" stroke-linejoin="round"/>
      <path d="M${cx - 400},${by - 230} C${cx - 340},${by - 300} ${cx - 260},${by - 315} ${cx - 190},${by - 318}" stroke="#fff" stroke-width="30" fill="none" stroke-linecap="round"/>`;
    if (0) for (const sx of [-1, 1]) o += `<g transform="translate(${cx + sx * 500},${by - 400 - 8 * (ch.kick || 0) * (sx > 0 ? 1 : 0)}) rotate(${sx * 10})"><rect x="-58" y="-40" width="116" height="100" rx="22" fill="#2a2a24" stroke="#261717" stroke-width="10"/><rect x="-50" y="-110" width="100" height="84" rx="14" fill="#e6d9ac" stroke="#261717" stroke-width="10"/><path d="M-36,-68 h72" stroke="#b9a877" stroke-width="6"/><path d="M0,-110 L0,-170" stroke="#261717" stroke-width="26" stroke-linecap="round"/></g>`;
    o += `<g transform="translate(0,${by - 860 - 40 + 10 * k})"><g clip-path="url(#pc${id})"><g transform="${gest}">${head}</g></g></g>`;
    const arm = (a, e, h) => `<path d="M${a[0]},${a[1]} Q${e[0]},${e[1]} ${h[0]},${h[1]}" stroke="${TK}" stroke-width="26" fill="none" stroke-linecap="round"/>`, hd = ([x, y]) => `<circle cx="${x}" cy="${y}" r="44" fill="${TK}"/><circle cx="${x - 14}" cy="${y - 16}" r="12" fill="#5a4440" opacity=".8"/>`;
    // (v10) el fusil va a SU DERECHA, bajo la mejilla (antes la lente de la mira le tapaba la boca: parecía un chupete)
    const RX = 300, RY = 90, HL = [cx - 110 + RX, by - 175 + RY], HR_ = [cx + 120 + RX, by - 200 + RY];
    if (0) o += arm([cx - 330, by - 60], [cx - 300, by - 40], HL) + arm([cx + 330, by - 60], [cx + 300, by - 40], HR_);   // (v10) de frente: sin brazos ni fusil (el fusil parecía un chupete / una lupa y el bípode unas X en la nieve)
    if (0) o += `<g transform="translate(${RX},${RY})"><path d="M${cx - 30},${by - 170} L${cx - 110},${by - 50} M${cx - 30},${by - 170} L${cx + 50},${by - 50}" stroke="${ink}" stroke-width="22" stroke-linecap="round"/>
      <rect x="${cx - 95}" y="${by - 260}" width="130" height="90" rx="20" fill="#9a6030" stroke="${ink}" stroke-width="12"/>
      <circle cx="${cx - 30}" cy="${by - 200}" r="34" fill="#4a5058" stroke="${ink}" stroke-width="12"/><circle cx="${cx - 30}" cy="${by - 200}" r="14" fill="#111"/>
      <circle cx="${cx - 30}" cy="${by - 320}" r="62" fill="#2a2e34" stroke="${ink}" stroke-width="12"/><circle cx="${cx - 30}" cy="${by - 320}" r="40" fill="#6c8aa8"/><path d="M${cx - 52},${by - 338} a26,26 0 0 1 30,-14" stroke="#e8f4ff" stroke-width="10" fill="none" stroke-linecap="round"/></g>`;
    if (0) o += hd(HL) + hd(HR_);
    // (v10) fusil APUNTANDO A CÁMARA pero a un lado de la cara, pegado a la mejilla derecha: boca del cañón + mira pequeña oscura (sin lente brillante) + manos
    // (v13, el usuario: «el fusil parece un solo cuadradito») FUSIL DE PERFIL apoyado en el montón de nieve, bajo la barbilla:
    // culata de madera a su derecha, cuerpo oscuro, mira telescópica encima, guardamanos de madera y cañón largo con la boca a su izquierda; las dos manos encima
    if (!ch.noGun) { const gy = by - 135, H1 = [cx - 120, gy - 6], H2 = [cx + 250, gy + 4];
      o += arm([cx - 300, by + 20], [cx - 260, by - 10], H1) + arm([cx + 330, by + 20], [cx + 320, by - 10], H2)
        + `<g stroke="${ink}" stroke-linejoin="round">
        <rect x="${cx - 500}" y="${gy - 16}" width="360" height="28" rx="8" fill="#3a3c44" stroke-width="11"/>
        <rect x="${cx - 540}" y="${gy - 26}" width="56" height="48" rx="10" fill="#2a2c32" stroke-width="11"/>
        <path d="M${cx - 170},${gy - 30} L${cx + 70},${gy - 34} L${cx + 70},${gy + 30} L${cx - 150},${gy + 26} Z" fill="#9a6232" stroke-width="12"/>
        <rect x="${cx + 50}" y="${gy - 40}" width="190" height="70" rx="12" fill="#3a3c44" stroke-width="12"/>
        <path d="M${cx + 225},${gy - 36} L${cx + 480},${gy - 54} C${cx + 500},${gy - 30} ${cx + 500},${gy + 50} ${cx + 480},${gy + 72} L${cx + 330},${gy + 52} L${cx + 270},${gy + 80} L${cx + 225},${gy + 32} Z" fill="#9a6232" stroke-width="12"/>
        <path d="M${cx + 300},${gy - 30} L${cx + 450},${gy - 40}" stroke="#c48a52" stroke-width="10" fill="none" stroke-linecap="round"/>
        <path d="M${cx + 160},${gy - 40} L${cx + 160},${gy - 60} M${cx + 290},${gy - 40} L${cx + 290},${gy - 60}" stroke-width="16" stroke-linecap="round"/>
        <rect x="${cx + 110}" y="${gy - 100}" width="230" height="44" rx="18" fill="#22242a" stroke-width="12"/>
        <rect x="${cx + 85}" y="${gy - 108}" width="48" height="60" rx="14" fill="#2a2e34" stroke-width="11"/>
        <path d="M${cx + 150},${gy - 88} L${cx + 300},${gy - 88}" stroke="#6a7280" stroke-width="8" fill="none" stroke-linecap="round"/></g>` + hd(H1) + hd(H2); }
    // (v6) la nieve de delante ya NO es dibujo: la pone el montón 3D de scene84 (capa delantera)

    return `<defs><clipPath id="pc${id}"><rect x="-500" y="-500" width="3000" height="${500 + 860}"/></clipPath><linearGradient id="bm${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eceae4"/><stop offset=".35" stop-color="#e2dfd8"/><stop offset=".8" stop-color="#dedbd4"/><stop offset="1" stop-color="#dedbd4" stop-opacity="0"/></linearGradient><filter id="tn${id}" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="${TONE(ch.haze || 0)}"/></filter><radialGradient id="sh${id}"><stop offset="0" stop-color="#6a6660" stop-opacity=".55"/><stop offset="1" stop-color="#6a6660" stop-opacity="0"/></radialGradient></defs><ellipse cx="595" cy="${by - 20}" rx="720" ry="95" fill="url(#sh${id})"/><g filter="url(#tn${id})">` + o + `</g>`; }
  const x0 = 760, x1 = x0 + L, top = by - 330 - 18 * k;          // espalda
  let s = `<defs><clipPath id="pc${id}"><rect x="-500" y="-500" width="3000" height="${500 + 860}"/></clipPath>
    <linearGradient id="pg${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${W1}"/><stop offset=".7" stop-color="${W2}"/><stop offset="1" stop-color="${W3}"/></linearGradient></defs>`;
  // (v4, 11-12, el usuario: «esa postura es muy rara») AL ESTILO DEL REPARTO: chaqueta blanca (como la de pie) tumbada detrás de la cabeza,
  // piernas finas oscuras y botitas, como las de los personajes de pie; sombra en la nieve.
  const TKb = '#261717', LW = 26 / 1.75, tx0 = x0 - 60, tx1 = x0 + 430, tt = by - 235 - 10 * k, hipX = tx1 - 20;
  s += ``;
  // botas COMO LAS DEL VÍDEO DEL TANQUE (referencia del usuario, 11-12: «igualitas»): polaina crema de borde oscuro con una raya en medio
  // y zapato oscuro debajo; aquí tumbado: la polaina sigue a la pierna y la punta del zapato se clava en la nieve.
  const bootT = (x, y, ang) => `<g transform="translate(${x},${y}) rotate(${ang}) scale(2.2)">
     <path d="M44,-19 L76,-19 C86,-19 90,-10 90,0 L90,18 C90,34 80,44 66,44 L52,44 C46,44 44,38 44,32 Z" fill="#2a2a24" stroke="${TKb}" stroke-width="5" stroke-linejoin="round"/>
     <path d="M86,-12 L86,30" stroke="#14120e" stroke-width="7" stroke-linecap="round"/>
     <rect x="0" y="-18" width="48" height="36" rx="7" fill="#e6d9ac" stroke="${TKb}" stroke-width="5"/>
     <path d="M24,-14 L24,14" stroke="#b9a877" stroke-width="3"/><path d="M6,-11 L42,-11" stroke="#fff6d6" stroke-width="3" opacity=".7"/></g>`;
  const legS = (x1, y1, wob) => { const ang = Math.atan2(y1 - (by - 95), x1 - hipX) * 180 / Math.PI + wob;
    return `<path d="M${hipX},${by - 95} Q${(hipX + x1) / 2},${(by - 95 + y1) / 2 + 6} ${x1},${y1}" stroke="${TKb}" stroke-width="${LW}" fill="none" stroke-linecap="round"/>` + bootT(x1, y1, ang); };
  s += legS(x0 + 640, by - 122 - 10 * kick, -4 - 10 * kick) + legS(x0 + 665, by - 100, 2 * kick);   // pierna de atrás (más arriba) y la de delante; puntas en la nieve
  // chaqueta: rectángulo redondeado tumbado, con pliegues, botones, correaje y cinturón con cartucheras (como la de pie)
  s += `<rect x="${tx0}" y="${tt}" width="${tx1 - tx0}" height="${by - 4 - tt}" rx="70" fill="url(#pg${id})" stroke="${ink}" stroke-width="10"/>`;
  for (let i = 0; i < 4; i++) s += `<path d="M${tx0 + 90 + i * 55},${tt + 18} q10,40 -4,80" stroke="${W3}" stroke-width="6" fill="none" stroke-linecap="round"/>`;
  for (let i = 0; i < 3; i++) s += `<rect x="${tx0 + 70 + i * 70}" y="${tt + 120}" width="20" height="13" rx="5" fill="#8a6a4a" stroke="${ink}" stroke-width="3"/>`;
  s += `<rect x="${tx1 - 90}" y="${tt + 4}" width="26" height="${by - 10 - tt}" fill="#7a5530" stroke="${ink}" stroke-width="4"/><rect x="${tx1 - 96}" y="${tt + 70}" width="38" height="30" rx="5" fill="#c8a040" stroke="${ink}" stroke-width="4"/>`;
  for (let i = 0; i < 2; i++) s += `<rect x="${tx1 - 150 - i * 50}" y="${by - 70}" width="40" height="46" rx="6" fill="#8a6038" stroke="${ink}" stroke-width="5"/>`;
  s += `<path d="M${tx0 + 40},${tt + 10} C${tx0 + 120},${tt - 22} ${tx1 - 120},${tt - 22} ${tx1 - 30},${tt + 8}" stroke="#ffffff" stroke-width="24" fill="none" stroke-linecap="round"/>`;
  const body = s; s = '';
  // cabeza levantada delante (la del reparto, recortada por el cuello) y bajada hasta el suelo
  s += `<g transform="translate(0,${by - 860 - 30 + 10 * k}) rotate(-9 595 860)"><g clip-path="url(#pc${id})">${head}</g></g>`;
  // brazos: codo clavado en la nieve y antebrazo que sube al fusil (mano de atrás en la culata, mano de delante bajo el guardamanos)
  s += '<!--C-->';
  // (v3, el usuario: «esas manos y esos brazos, así no») brazos y manos como los del resto del reparto (pjt.js): brazo fino oscuro y mano redonda.
  // Codos clavados en la nieve, manos en el fusil (la de atrás en la empuñadura, la de delante bajo el guardamanos).
  const TK = '#261717', AW = 26 / 1.75, HR = 44 / 1.75;
  const armP = (a, e, h) => `<path d="M${a[0]},${a[1]} Q${e[0]},${e[1] + 30} ${h[0]},${h[1]}" stroke="${TK}" stroke-width="${AW}" fill="none" stroke-linecap="round"/>`;
  const handP = ([x, y]) => `<circle cx="${x}" cy="${y}" r="${HR}" fill="${TK}"/><circle cx="${x - 8}" cy="${y - 9}" r="7" fill="#5a4440" opacity=".8"/>`;
  const FH = [x0 - 470, by - 70], RH = [x0 - 215, by - 66];
  s += armP([x0 - 40, by - 30], [x0 - 120, by - 8], RH);
  // fusil: culata al hombro, cañón largo hacia delante, mira telescópica encima y bípode apoyado en la nieve
  const rx = x0 - 230, ry = by - 100;
  s += `<g transform="translate(${rx},${ry})">
     <path d="M-300,30 L-345,98 M-300,30 L-255,98" stroke="${ink}" stroke-width="26" stroke-linecap="round"/><path d="M-300,30 L-345,98 M-300,30 L-255,98" stroke="#4a5058" stroke-width="14" stroke-linecap="round"/>
     <path d="M-780,-12 L40,-12 L40,16 L-780,16 Z" fill="#6c727a" stroke="${ink}" stroke-width="10"/><rect x="-830" y="-22" width="70" height="44" rx="8" fill="#4a5058" stroke="${ink}" stroke-width="8"/>
     <path d="M-420,-16 L40,-16 L60,30 L-420,30 Z" fill="#9a6030" stroke="${ink}" stroke-width="10" stroke-linejoin="round"/>
     <path d="M40,-26 C200,-36 330,-20 420,26 L420,110 C330,76 200,60 40,40 Z" fill="#9a6030" stroke="${ink}" stroke-width="12" stroke-linejoin="round"/>
     <path d="M-180,-40 L-170,-18 M40,-40 L30,-18" stroke="${ink}" stroke-width="16"/>
     <rect x="-230" y="-82" width="300" height="46" rx="18" fill="#3a3e44" stroke="${ink}" stroke-width="9"/><rect x="-250" y="-90" width="40" height="62" rx="10" fill="#2a2e34" stroke="${ink}" stroke-width="8"/><rect x="60" y="-88" width="34" height="58" rx="10" fill="#2a2e34" stroke="${ink}" stroke-width="8"/>
     <path d="M-640,-14 C-600,-40 -540,-40 -500,-14 C-540,0 -600,0 -640,-14 Z" fill="#f4f6f8" stroke="${ink}" stroke-width="7"/></g>`;
  s += handP(RH) + armP([x0 - 150, by - 26], [x0 - 330, by - 6], FH) + handP(FH);
  // nieve amontonada delante del cuerpo (está metido en un hoyo de nieve)
  s += `<path d="M${x0 - 200},${by + 20} C${x0 - 120},${by - 58} ${x0 + 60},${by - 34} ${x0 + 300},${by - 24} C${x0 + 600},${by - 30} ${x0 + 900},${by - 22} ${x1 + 160},${by - 30} L${x1 + 200},${by + 30} L${x0 - 220},${by + 40} Z" fill="url(#bm${id})"/>`;
  const sc = 1.75, g = inner => `<g transform="translate(${x0},${by}) scale(${sc}) translate(${-x0},${-by})">${inner}</g>`;
  const parts = s.split('<!--C-->');
  return `<defs><linearGradient id="bm${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eceae4"/><stop offset=".35" stop-color="#e2dfd8"/><stop offset=".8" stop-color="#dedbd4"/><stop offset="1" stop-color="#dedbd4" stop-opacity="0"/></linearGradient><filter id="tn${id}" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="${TONE(ch.haze || 0)}"/></filter><radialGradient id="sh${id}"><stop offset="0" stop-color="#6a6660" stop-opacity=".55"/><stop offset="1" stop-color="#6a6660" stop-opacity="0"/></radialGradient></defs><ellipse cx="${x0 + 450}" cy="${by + 30}" rx="1250" ry="110" fill="url(#sh${id})"/><g filter="url(#tn${id})">` + g(body) + parts[0] + g(parts[1] || '') + '</g>';
};
// ---- (11-12) EFECTOS NUEVOS del 84 v2 «que pase algo constantemente» (los llama fx84: B.fx {k,id,a} con personaje, B.over / B.top sin personaje)
// Coordenadas del dibujo del personaje: pies (595,2100); copa del gorro ≈ y 90; ojos ≈ y 470; nariz ≈ y 560; boca ≈ y 690.
window.FXX = (() => {
  const ink = '#1a1210', n = v => v.toFixed(1);
  const S_ = (cam, c, pt) => pt(cam, c, 595, 1000)[2];
  // escala en px por metro en un punto del mundo
  const pxm = (cam, p) => { const a = proj(cam, p), b = proj(cam, [p[0], p[1] + 1, p[2]]); return [a[0], a[1], Math.hypot(b[0] - a[0], b[1] - a[1])]; };
  const F = {};
  // montón de nieve que crece encima del gorro («horas sin moverse»)
  F.nieveCabeza = (cam, c, f, a, pt) => { const [x, y, S] = pt(cam, c, 595, f.y ?? 95), w = 360 * S, h = (60 + 420 * a) * S;
    return `<path d="M${n(x - w)},${n(y + 20 * S)} C${n(x - w * .9)},${n(y - h * .9)} ${n(x - w * .3)},${n(y - h * 1.15)} ${n(x + w * .05)},${n(y - h)} C${n(x + w * .4)},${n(y - h * 1.1)} ${n(x + w * .95)},${n(y - h * .6)} ${n(x + w)},${n(y + 20 * S)} Z" fill="#eef4fa" stroke="#4a5a6c" stroke-width="${n(Math.max(2, 9 * S))}" stroke-linejoin="round"/>
      <path d="M${n(x - w * .6)},${n(y - h * .55)} q${n(w * .3)},${n(-h * .35)} ${n(w * .7)},${n(-h * .25)}" stroke="#ffffff" stroke-width="${n(18 * S)}" fill="none" stroke-linecap="round"/>`; };
  // pájaro (petirrojo) que llega volando y se posa en la cabeza: f.a 0→1 vuelo, f.t tiempo (aleteo, picotazos), f.fly = se va (0→1)
  function bird(x, y, s, flap, peck, dir = 1) { const wa = flap ? Math.sin(flap * 38) * 55 : 0, pk = peck ? Math.max(0, Math.sin(peck * 14)) * 22 : 0;
    return `<g transform="translate(${n(x)},${n(y)}) scale(${n(dir * s)},${n(s)})">
      <path d="M-70,-20 L-120,-40 L-110,0 Z" fill="#6a4a30" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/>
      <ellipse cx="0" cy="-30" rx="78" ry="62" fill="#8a6440" stroke="${ink}" stroke-width="7"/><ellipse cx="22" cy="-14" rx="46" ry="40" fill="#e8623a"/>
      <g transform="translate(40,-70) rotate(${pk})"><circle r="40" fill="#8a6440" stroke="${ink}" stroke-width="7"/><circle cx="12" cy="-6" r="9" fill="${ink}"/><circle cx="15" cy="-9" r="3" fill="#fff"/><path d="M34,-2 L64,6 L34,14 Z" fill="#f2b230" stroke="${ink}" stroke-width="5" stroke-linejoin="round"/></g>
      <g transform="translate(-12,-40) rotate(${-wa})"><path d="M0,0 C-40,-20 -90,-10 -110,20 C-70,20 -30,25 0,15 Z" fill="#6a4a30" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/></g>
      <path d="M-8,28 L-12,52 M14,28 L18,52" stroke="#c08a40" stroke-width="7" stroke-linecap="round"/></g>`; }
  F.pajaro = (cam, c, f, a, pt) => { const [hx, hy, S] = pt(cam, c, f.x ?? 560, f.y ?? 60), s = 1.05 * S * (f.s || 1), t = f.t || 0, go = f.fly || 0;
    const p0 = [hx + 900 * S, hy - 1400 * S], e = 1 - (1 - a) * (1 - a); let x = p0[0] + (hx - p0[0]) * e, y = p0[1] + (hy - p0[1]) * e - Math.sin(a * Math.PI) * 300 * S;
    if (go > 0) { x = hx - go * 1400 * S; y = hy - go * go * 1600 * S + Math.sin(go * 3) * 0; }
    const flying = a < .999 || go > 0; return bird(x, y, s, flying ? t : 0, flying ? 0 : (f.peck ? t : 0), go > 0 ? -1 : (a < .999 ? -1 : 1)); };
  // pájaro en un punto del mundo (p. ej. en el cañón del fusil)
  F.pajaroW = (cam, c, f) => { const [x, y, m] = pxm(cam, f.p); return bird(x, y, m * .0019 * (f.s || 1), f.flap ? f.t : 0, f.peck ? f.t : 0, f.dir || 1); };
  // reloj que gira a toda velocidad (paso del tiempo); f.a = aparece (0-1), f.t = tiempo
  F.reloj = (cam, c, f) => { const a = f.a ?? 1, sc = a < 1 ? 1.25 * Math.sin(a * Math.PI * .5) + .0 : 1, x = f.x ?? 820, y = f.y ?? 300, r = 120 * sc, h = (f.t || 0) * 720, m = (f.t || 0) * 8640;
    if (a <= 0) return ''; let tk = ''; for (let i = 0; i < 12; i++) { const an = i * Math.PI / 6; tk += `<line x1="${n(Math.cos(an) * r * .78)}" y1="${n(Math.sin(an) * r * .78)}" x2="${n(Math.cos(an) * r * .9)}" y2="${n(Math.sin(an) * r * .9)}" stroke="${ink}" stroke-width="${n(r * .05)}"/>`; }
    return `<g transform="translate(${x},${y}) rotate(${Math.sin((f.t || 0) * 30) * 6})"><circle r="${n(r * 1.08)}" fill="#e2b43a" stroke="${ink}" stroke-width="${n(r * .09)}"/><circle r="${n(r * .92)}" fill="#fffaf0" stroke="${ink}" stroke-width="${n(r * .04)}"/>${tk}
      <line x1="0" y1="0" x2="${n(Math.sin(h * Math.PI / 180) * r * .5)}" y2="${n(-Math.cos(h * Math.PI / 180) * r * .5)}" stroke="${ink}" stroke-width="${n(r * .1)}" stroke-linecap="round"/>
      <line x1="0" y1="0" x2="${n(Math.sin(m * Math.PI / 180) * r * .75)}" y2="${n(-Math.cos(m * Math.PI / 180) * r * .75)}" stroke="#d8402a" stroke-width="${n(r * .06)}" stroke-linecap="round"/><circle r="${n(r * .08)}" fill="${ink}"/>
      <rect x="${n(-r * .25)}" y="${n(-r * 1.35)}" width="${n(r * .5)}" height="${n(r * .22)}" rx="${n(r * .06)}" fill="#c8962a" stroke="${ink}" stroke-width="${n(r * .05)}"/>
      ${[0, 1, 2].map(i => `<path d="M${n(-r * 1.3 - i * 18)},${n(-r * .6 + i * r * .6)} l${n(-r * .35)},0" stroke="${ink}" stroke-width="${n(r * .06)}" stroke-linecap="round" opacity=".7"/>`).join('')}</g>`; };
  // cartel pintado en el muro «HELADERÍA» (f.a 0→1 = letras que aparecen), f.c = [x0, y0, x1, y1, z] en el mundo
  F.cartel = (cam, c, f) => { const [x0, y0, x1, y1, z] = f.q, A = proj(cam, [x1, y1, z]), B = proj(cam, [x0, y1, z]), C = proj(cam, [x1, y0, z]);
    const W = 1000, H = 260, mt = [(B[0] - A[0]) / W, (B[1] - A[1]) / W, (C[0] - A[0]) / H, (C[1] - A[1]) / H, A[0], A[1]].map(v => v.toFixed(4)).join(',');
    const txt = 'HELADERÍA', k = Math.floor((f.a ?? 1) * txt.length + .001); if (k <= 0) return '';
    const cone = (f.a ?? 1) >= 1 ? `<g transform="translate(905,120) scale(.9)"><path d="M-40,-10 L40,-10 L0,110 Z" fill="#d8a052" stroke="${ink}" stroke-width="8" stroke-linejoin="round"/><path d="M-28,10 L20,60 M-10,-10 L30,40" stroke="#a8702a" stroke-width="5"/><circle cx="0" cy="-40" r="48" fill="#f7b7c8" stroke="${ink}" stroke-width="8"/><circle cx="-14" cy="-56" r="10" fill="#fff" opacity=".8"/></g>` : '';
    const board = `<rect x="-20" y="-10" width="1040" height="280" rx="18" fill="#a8784a" stroke="${ink}" stroke-width="14"/><path d="M0,90 L1000,96 M0,180 L1000,174" stroke="#7a5230" stroke-width="8"/><rect x="120" y="270" width="40" height="${f.post || 600}" fill="#7a5230" stroke="${ink}" stroke-width="10"/><rect x="840" y="270" width="40" height="${f.post || 600}" fill="#7a5230" stroke="${ink}" stroke-width="10"/>`;
    // (v10, el usuario: «lo de heladería está muy raro y feo») ya NO es un tablón con postes flotando: PINTADA a brochazos en las piedras del muro, con chorretones
    if (f.pintada) return `<g transform="matrix(${mt})" opacity=".9"><g font-family="Inter" font-weight="900" font-style="italic"><text x="20" y="190" fill="#fbfaf4" stroke="#2a2420" stroke-width="5" paint-order="stroke" letter-spacing="0" font-size="138" transform="rotate(-2 500 130)">${txt.slice(0, k)}</text>
      ${txt.slice(0, k).split('').map((ch, i) => `<path d="M${50 + i * 88},${196 - i * 3} q3,24 -1,${34 + (i * 37) % 40}" stroke="#fbfaf4" stroke-width="10" stroke-linecap="round"/>`).join('')}</g></g>`;
    return `<g transform="matrix(${mt})">${board}<g font-family="Inter" font-weight="900" font-size="170" opacity=".93">
      <text x="40" y="200" fill="#f4f0e4" stroke="#3a2010" stroke-width="10" paint-order="stroke" letter-spacing="2" font-size="150">${txt.slice(0, k)}</text>
      ${txt.slice(0, k).split('').map((ch, i) => `<path d="M${70 + i * 88},205 q4,26 -2,${30 + (i * 37) % 30}" stroke="#f4f0e4" stroke-width="9" stroke-linecap="round"/>`).join('')}</g>${cone}</g>`; };
  // cucurucho de helado vacío (o con bola) en un punto del dibujo del personaje
  F.cono = (cam, c, f, a, pt) => { const [x, y, S] = pt(cam, c, f.x, f.y), s = S * 1.5 * (f.s || 1);
    return `<g transform="translate(${n(x)},${n(y)}) scale(${n(s)}) rotate(${f.r || 0})"><path d="M-55,-10 L55,-10 L0,160 Z" fill="#d8a052" stroke="${ink}" stroke-width="9" stroke-linejoin="round"/><path d="M-40,15 L25,100 M-15,-10 L42,60 M40,15 L-22,100" stroke="#a8702a" stroke-width="6"/>
      ${f.bola ? `<circle cx="0" cy="-50" r="62" fill="${f.bola}" stroke="${ink}" stroke-width="9"/><circle cx="-20" cy="-72" r="14" fill="#fff" opacity=".8"/>` : `<ellipse cx="0" cy="-10" rx="55" ry="14" fill="#8a5a22" stroke="${ink}" stroke-width="7"/>`}</g>`; };
  // ✓ / ✗ que salta encima de la cabeza
  F.icono = (cam, c, f, a, pt) => { const [x, y, S] = pt(cam, c, 595, f.y ?? -120), sc = S * 2.2 * (a < 1 ? (a < .7 ? a / .7 * 1.2 : 1.2 - (a - .7) / .3 * .2) : 1), ok = f.ok;
    return `<g transform="translate(${n(x)},${n(y)}) scale(${n(sc)})"><circle r="80" fill="${ok ? '#3aa858' : '#e0402e'}" stroke="${ink}" stroke-width="10"/>
      ${ok ? '<path d="M-40,0 L-10,32 L44,-30" stroke="#fff" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' : '<path d="M-32,-32 L32,32 M32,-32 L-32,32" stroke="#fff" stroke-width="22" stroke-linecap="round"/>'}</g>`; };
  // copitos de nieve que salen de la boca al soplar (en vez de vaho)
  F.copos = (cam, c, f, a, pt) => { const [x, y, S0] = pt(cam, c, 640, 690), S = S0 * 1.7, dir = (c.flip ? -1 : 1) * (f.dir || 1); let s = '';
    for (let i = 0; i < 12; i++) { const ph = ((f.t || 0) * 1.4 + i / 12) % 1, d = ph * 520 * S * 2.4, px = x + dir * d, py = y - ph * 120 * S * 2.4 + Math.sin(i * 2.3 + ph * 6) * 40 * S * 2.4, r = (14 + i % 3 * 6) * S * 2.4, o = a * (1 - ph);
      s += `<g transform="translate(${n(px)},${n(py)}) rotate(${n(ph * 200 + i * 30)})" opacity="${o.toFixed(2)}"><path d="M${n(-r)},0 L${n(r)},0 M${n(-r * .5)},${n(-r * .87)} L${n(r * .5)},${n(r * .87)} M${n(-r * .5)},${n(r * .87)} L${n(r * .5)},${n(-r * .87)}" stroke="#ffffff" stroke-width="${n(r * .28)}" stroke-linecap="round"/><path d="M${n(-r)},0 L${n(r)},0 M${n(-r * .5)},${n(-r * .87)} L${n(r * .5)},${n(r * .87)} M${n(-r * .5)},${n(r * .87)} L${n(r * .5)},${n(-r * .87)}" stroke="#7ab0e0" stroke-width="${n(r * .1)}" stroke-linecap="round"/></g>`; }
    return s; };
  // dormido: zetas que suben + pompa de moco en la nariz
  F.zzz = (cam, c, f, a, pt) => { const [x, y, S] = pt(cam, c, 760, 300), t = f.t || 0; let s = '';
    for (let i = 0; i < 3; i++) { const ph = (t * .6 + i / 3) % 1, px = x + ph * 260 * S * 2 * (c.flip ? -1 : 1), py = y - ph * 520 * S * 2, sz = (60 + ph * 80) * S * 2;
      s += `<text x="${n(px)}" y="${n(py)}" font-family="Inter" font-weight="900" font-size="${n(sz)}" fill="#ffffff" stroke="${ink}" stroke-width="${n(sz * .1)}" paint-order="stroke" opacity="${(a * Math.min(1, (1 - ph) * 3)).toFixed(2)}">Z</text>`; }
    const [nx, ny] = pt(cam, c, 640, 520), br = (22 + 30 * (.5 + .5 * Math.sin(t * 3))) * S * 2 * a;
    return s + `<circle cx="${n(nx + br * .6 * (c.flip ? -1 : 1))}" cy="${n(ny + br * .5)}" r="${n(br)}" fill="#cfeaff" fill-opacity=".55" stroke="#6aa0c8" stroke-width="${n(4 * S * 2)}"/><circle cx="${n(nx + br * .3 * (c.flip ? -1 : 1))}" cy="${n(ny + br * .1)}" r="${n(br * .2)}" fill="#fff" opacity=".8"/>`; };
  // carámbano que crece colgando de la nariz
  F.carambano = (cam, c, f, a, pt) => { if (a <= 0) return ''; let o = '';   // (v12) el usuario: «el pico de hielo de la cara está mal puesto» → carámbanos colgando del ALA DEL CASCO, a los lados (nunca sobre la cara)
    for (const [dx, k] of [[-480, .8], [-430, 1], [-380, .55], [370, .6], [415, 1], [460, .75]]) { const [x, y, S] = pt(cam, c, 595 + dx, f.y ?? 195), w = 13 * S * 2, l = a * k * 95 * S * 2;
      o += `<path d="M${n(x - w)},${n(y)} L${n(x + w)},${n(y)} L${n(x)},${n(y + l)} Z" fill="#d8f0ff" stroke="#5a8ab0" stroke-width="${n(3 * S * 2)}" stroke-linejoin="round"/><path d="M${n(x - w * .3)},${n(y + 3)} L${n(x - w * .1)},${n(y + l * .6)}" stroke="#ffffff" stroke-width="${n(3 * S * 2)}" stroke-linecap="round"/>`; }
    return o; };
  // conejo blanco en el mundo: f.p, f.dir (1/-1), f.hop (0-1 fase de salto), f.sniff
  F.conejo = (cam, c, f, a, pt) => { let [x, y, m] = f.p ? pxm(cam, f.p) : [0, 0, 0]; if (f.on) { const ch = f.on; const q = pt(cam, ch, f.dx, f.dy); x = q[0]; y = q[1]; m = q[2] * 1700 / 1.6; } const s = m * .0021 * (f.s || 1), hp = Math.sin((f.hop || 0) * Math.PI), sn = f.sniff ? Math.sin(f.sniff * 40) * 4 : 0;
    return `<g transform="translate(${n(x)},${n(y - hp * 90 * s)}) scale(${n((f.dir || 1) * s)},${n(s)})"><ellipse cx="0" cy="30" rx="70" ry="16" fill="#5a6878" opacity="${(.25 * (1 - hp)).toFixed(2)}" transform="translate(0,${n(hp * 90)})"/>
      <ellipse cx="-10" cy="-40" rx="78" ry="58" fill="#ffffff" stroke="${ink}" stroke-width="7"/><circle cx="-84" cy="-50" r="22" fill="#ffffff" stroke="${ink}" stroke-width="6"/>
      <g transform="translate(56,-86) rotate(${sn})"><ellipse cx="0" cy="0" rx="44" ry="40" fill="#ffffff" stroke="${ink}" stroke-width="7"/><circle cx="16" cy="-6" r="7" fill="${ink}"/><circle cx="40" cy="6" r="6" fill="#f08aa0"/>
      <ellipse cx="-14" cy="-70" rx="14" ry="44" fill="#ffffff" stroke="${ink}" stroke-width="6" transform="rotate(-12)"/><ellipse cx="10" cy="-72" rx="13" ry="42" fill="#ffffff" stroke="${ink}" stroke-width="6" transform="rotate(14)"/><ellipse cx="10" cy="-72" rx="5" ry="28" fill="#f4b8c4" transform="rotate(14)"/></g>
      <ellipse cx="40" cy="14" rx="20" ry="12" fill="#ffffff" stroke="${ink}" stroke-width="6"/><ellipse cx="-50" cy="12" rx="34" ry="16" fill="#ffffff" stroke="${ink}" stroke-width="6"/></g>`; };
  // MIRA telescópica (vista del francotirador): f.r radio del círculo en px (0 = negro), f.sx/f.sy balanceo
  F.mira = (cam, c, f) => { const r = f.r ?? 470, cx = 540 + (f.sx || 0), cy = 820 + (f.sy || 0), op = f.op ?? 1; if (op <= 0) return '';
    let dots = ''; for (let i = -4; i <= 4; i++) if (i) dots += `<circle cx="${n(cx + i * r * .16)}" cy="${n(cy)}" r="${n(r * .012)}" fill="${ink}"/><circle cx="${n(cx)}" cy="${n(cy + i * r * .16)}" r="${n(r * .012)}" fill="${ink}"/>`;
    return `<g opacity="${op.toFixed(2)}"><defs><radialGradient id="miraV"><stop offset=".8" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".75"/></radialGradient>
      <mask id="miraM"><rect x="-10" y="-10" width="1100" height="1940" fill="#fff"/><circle cx="${n(cx)}" cy="${n(cy)}" r="${n(r)}" fill="#000"/></mask></defs>
      <circle cx="${n(cx)}" cy="${n(cy)}" r="${n(r)}" fill="url(#miraV)"/><rect x="-10" y="-10" width="1100" height="1940" fill="#08080a" mask="url(#miraM)"/>
      <path d="M${n(cx - r)},${n(cy)} L${n(cx - r * .06)},${n(cy)} M${n(cx + r * .06)},${n(cy)} L${n(cx + r)},${n(cy)} M${n(cx)},${n(cy - r)} L${n(cx)},${n(cy - r * .06)} M${n(cx)},${n(cy + r * .06)} L${n(cx)},${n(cy + r)}" stroke="${ink}" stroke-width="${n(r * .012)}"/>
      <path d="M${n(cx - r)},${n(cy)} L${n(cx - r * .55)},${n(cy)} M${n(cx + r * .55)},${n(cy)} L${n(cx + r)},${n(cy)} M${n(cx)},${n(cy + r * .55)} L${n(cx)},${n(cy + r)}" stroke="${ink}" stroke-width="${n(r * .04)}"/>${dots}
      <circle cx="${n(cx)}" cy="${n(cy)}" r="${n(r)}" fill="none" stroke="#1c1c22" stroke-width="${n(r * .05)}"/></g>`; };
  // SELLO «¡ERROR!» + círculo rojo alrededor de un punto del mundo (f.p, f.rr = radio en px); f.c 0→1 círculo, f.s 0→1 sello
  F.sello = (cam, c, f, a, pt) => { const [x, y] = f.on ? pt(cam, f.on, 600 + (f.on.flip ? -1 : 1) * (f.dx ?? 600), f.dy ?? 1500) : f.xy || proj(cam, f.p), R = f.rr || 200, cc = Math.min(1, f.c || 0), L = 2 * Math.PI * R, ss = f.s || 0;
    let o = `<circle cx="${n(x)}" cy="${n(y)}" r="${n(R)}" fill="none" stroke="#e8281e" stroke-width="22" stroke-linecap="round" stroke-dasharray="${n(L * cc)} ${n(L)}" transform="rotate(-100,${n(x)},${n(y)})"/>`;
    if (ss > 0) { const sc = ss < 1 ? 2.2 - 1.2 * Math.min(1, ss) : 1, op = Math.min(1, ss * 2.5);
      o += `<g transform="translate(${n(f.sxy ? f.sxy[0] : 540)},${n(f.sxy ? f.sxy[1] : 560)}) rotate(-12) scale(${n(sc)})" opacity="${op.toFixed(2)}"><rect x="-330" y="-100" width="660" height="200" rx="26" fill="#fff4ee" fill-opacity=".85" stroke="#e8281e" stroke-width="22"/>
        <rect x="-306" y="-76" width="612" height="152" rx="14" fill="none" stroke="#e8281e" stroke-width="7"/><text x="0" y="52" text-anchor="middle" font-family="Inter" font-weight="900" font-size="150" fill="#e8281e" letter-spacing="6">¡ERROR!</text></g>`; }
    return o; };
  // casco de cebo que asoma por encima del muro (en el mundo): f.p base, f.up 0-1
  F.cebo = (cam, c, f) => { const [x, y, m] = pxm(cam, f.p), s = m * .0026, up = f.up || 0;
    return `<g transform="translate(${n(x)},${n(y - up * 140 * s)}) scale(${n(s)})"><path d="M-9,10 L9,10 L9,${n(30 + up * 140)} L-9,${n(30 + up * 140)} Z" fill="#7a5230" stroke="${ink}" stroke-width="6"/><path d="M-130,20 C-120,-90 120,-90 130,20 Z" fill="#7a8060" stroke="${ink}" stroke-width="8"/><path d="M-170,22 L170,22" stroke="${ink}" stroke-width="22" stroke-linecap="round"/><path d="M-170,22 L170,22" stroke="#8a9070" stroke-width="12" stroke-linecap="round"/></g>`; };
  // BOLA DE NIEVE de f.from (mano levantada) a f.on (copa del gorro): f.a 0→1 vuelo, f.hit 0→1 explosión de nieve en la cabeza
  F.bola = (cam, c, f, a, pt) => { if (!f.on || !f.from) return ''; const A = pt(cam, f.from, f.fx ?? 1150, f.fy ?? 700), B = pt(cam, f.on, 600, 180), S = B[2]; let o = '';
    if (a > 0 && a < 1) { const x = A[0] + (B[0] - A[0]) * a, y = A[1] + (B[1] - A[1]) * a - Math.sin(a * Math.PI) * 260 * S; o += `<circle cx="${n(x)}" cy="${n(y)}" r="${n(70 * S)}" fill="#ffffff" stroke="#6a7a8c" stroke-width="${n(8 * S)}"/>`; }
    const h = f.hit || 0; if (h > 0 && h < 1) for (let i = 0; i < 16; i++) { const an = -Math.PI / 2 + (i / 15 - .5) * 3.2, v = (160 + (i * 47 % 120)) * S * 2.2, px = B[0] + Math.cos(an) * v * h, py = B[1] + Math.sin(an) * v * h + 500 * S * 2 * h * h;
      o += `<circle cx="${n(px)}" cy="${n(py)}" r="${n((14 + i % 4 * 8) * S * 2)}" fill="#ffffff" stroke="#8a9aac" stroke-width="${n(3 * S * 2)}" opacity="${(1 - h).toFixed(2)}"/>`; }
    return o; };
  // (v3) IMPACTO cómico del balazo (sin sangre): estallido amarillo con borde rojo y «¡PLAF!»; f.x/f.y en el dibujo del personaje, a 0→1
  F.impacto = (cam, c, f, a, pt) => { if (a <= 0) return ''; const [x, y, S] = pt(cam, c, f.x ?? 595, f.y ?? 1350), k = a < .25 ? a / .25 * 1.25 : 1.25 - .25 * Math.min(1, (a - .25) / .2), R = 620 * S * k, op = a > .8 ? 1 - (a - .8) / .2 : 1;
    let pts = ''; for (let i = 0; i < 24; i++) { const r = i % 2 ? R * .55 : R * (1 + .12 * Math.sin(i * 2.3)), an = i / 24 * 2 * Math.PI; pts += `${n(x + r * Math.cos(an))},${n(y + r * Math.sin(an))} `; }
    return `<g opacity="${n(op)}"><polygon points="${pts}" fill="#fff3a0" stroke="#e8402a" stroke-width="${n(16 * S * k)}" stroke-linejoin="round"/>
      <text x="${n(x)}" y="${n(y + 70 * S * k)}" text-anchor="middle" font-family="Arial Black, Arial" font-weight="900" font-size="${n(230 * S * k)}" fill="#e8402a" stroke="#1a1210" stroke-width="${n(8 * S * k)}" paint-order="stroke" transform="rotate(-8 ${n(x)} ${n(y)})">¡PLAF!</text></g>`; };
  // ESTRELLITAS de mareo girando alrededor de la cabeza (KO cómico); f.t tiempo, f.y altura en el dibujo
  F.estrellas = (cam, c, f, a, pt) => { if (a <= 0) return ''; const [x, y, S] = pt(cam, c, 595, f.y ?? 1220); let o = '';
    for (let i = 0; i < 4; i++) { const an = (f.t || 0) * 5 + i * Math.PI / 2, ex = x + Math.cos(an) * 480 * S, ey = y + Math.sin(an) * 110 * S, r = (95 + 25 * Math.sin(an)) * S * Math.min(1, a * 3);
      let p = ''; for (let j = 0; j < 10; j++) { const rr = j % 2 ? r * .45 : r, b = j / 10 * 2 * Math.PI - Math.PI / 2; p += `${n(ex + rr * Math.cos(b))},${n(ey + rr * Math.sin(b))} `; }
      o += `<polygon points="${p}" fill="#ffd84a" stroke="#1a1210" stroke-width="${n(8 * S)}" stroke-linejoin="round"/>`; }
    return o; };

  // ===== (v10b) 28–44 s del 84: el usuario «no pasa nada, el vaho no se aprecia y sale por el pecho» =====
  // NUBE DE VAHO DE DIBUJO (con contorno de tinta, como el reparto): sale de la BOCA (f.x, f.y en coordenadas del dibujo; de frente boca en 595,1870),
  // f.p 0→1 = vida de la bocanada, f.g = tamaño, f.dir = hacia dónde va, f.hold = no se deshace (se queda arriba para el ¡ERROR!)
  F.bocanada = (cam, c, f, a, pt) => { if (!f.on) return ''; const p = f.p ?? a; if (p <= 0 || (p >= 1 && !f.hold)) return '';
    const [mx, my, S] = pt(cam, f.on, f.x ?? 595, f.y ?? 1870), g = f.g || 1, d0 = f.dir || [-.55, -1], dl = Math.hypot(...d0), dir = [d0[0] / dl, d0[1] / dl];
    const q = Math.min(p, 1), e = 1 - Math.pow(1 - q, 3), Lf = (f.len ?? 1000) * g * S, sgx = dir[0] < 0 ? -1 : 1;
    // CURVA: sale de la boca hacia un LADO (no cruza la cara) y luego sube hasta el destino
    const Dx = mx + dir[0] * Lf, Dy = my + dir[1] * Lf, Cx = mx + sgx * Lf * .5, Cy = my - Lf * .04, Bz = b => [(1 - b) * (1 - b) * mx + 2 * (1 - b) * b * Cx + b * b * Dx, (1 - b) * (1 - b) * my + 2 * (1 - b) * b * Cy + b * b * Dy];
    const [cx, cy] = Bz(e), tr = Lf * e, R = (35 + 290 * Math.pow(q, 1.2)) * g * S;   // sale rápido de la cara y crece fuera
    const op = f.hold ? 1 : q < .8 ? 1 : 1 - (q - .8) / .2, sd = f.seed || 1, wob = f.t || 0, L = [];
    for (let i = 0; i < 7; i++) { const an = i / 7 * 6.283 + sd + .2 * Math.sin(wob * 2 + i), rr = R * (.5 + .12 * Math.sin(i * 2.3 + sd)); L.push([cx + Math.cos(an) * R * .55, cy + Math.sin(an) * R * .42, rr]); }
    L.push([cx, cy, R * .62]);
    // chorro CONTINUO por la curva: bolitas MUY solapadas que crecen (un solo bulto con contorno) y que se despega de la boca al final
    let tailI = '', tailW = ''; { const b0 = Math.max(0, Math.min(1, (q - .2) / .35)) * e; let b = b0, guard = 0;
      while (b < e * .97 && guard++ < 80) { const k = e > 0 ? b / e : 1, rr = (28 * g * S + (R * .55 - 28 * g * S) * Math.pow(k, 1.6)), [x, y] = Bz(b); L.push([x, y, rr]); b += Math.max(.004, .5 * rr / Math.max(1, Lf * 1.15)); } }
    const w = Math.max(3, 9 * S * Math.min(1.4, g));
    const ink = L.map(([x, y, r]) => `<circle cx="${n(x)}" cy="${n(y)}" r="${n(r + w)}" fill="#1a1210"/>`).join(''), wh = L.map(([x, y, r]) => `<circle cx="${n(x)}" cy="${n(y)}" r="${n(r)}" fill="#ffffff"/>`).join('');
    const sh = `<ellipse cx="${n(cx + R * .1)}" cy="${n(cy + R * .4)}" rx="${n(R * .7)}" ry="${n(R * .18)}" fill="#e9f1f9"/>`, hi = '';   // sombra suave abajo, sin «lunares»
    let ring = ''; if (f.ring > 0) { const RR = R * 1.35, LL = 2 * Math.PI * RR; ring = `<circle cx="${n(cx)}" cy="${n(cy)}" r="${n(RR)}" fill="none" stroke="#e8281e" stroke-width="22" stroke-linecap="round" stroke-dasharray="${n(LL * Math.min(1, f.ring))} ${n(LL)}" transform="rotate(-100,${n(cx)},${n(cy)})"/>`; }
    return `<g opacity="${op.toFixed(2)}">${tailI}${ink}${tailW}${wh}${sh}${hi}</g>${ring}`; };
  // COPO DE NIEVE grande que baja hasta la nariz (f.p 0→1) y se queda (f.p > 1)
  F.copo = (cam, c, f, a, pt) => { if (!f.on) return ''; const p = Math.min(1, f.p ?? a); if (p <= 0 || f.off) return '';
    const x = 595 + 300 * (1 - p) + 60 * Math.sin(p * 9), y = 1050 + (1795 - 1050) * p, [X, Y, S] = pt(cam, f.on, x, y), r = 46 * S, rot = p * 200;
    let l = ''; for (let i = 0; i < 6; i++) { const an = (i * 60 + rot) * Math.PI / 180, ex = X + Math.cos(an) * r, ey = Y + Math.sin(an) * r; l += `M${n(X)},${n(Y)} L${n(ex)},${n(ey)} M${n(X + Math.cos(an) * r * .6 + Math.cos(an + 1) * r * .25)},${n(Y + Math.sin(an) * r * .6 + Math.sin(an + 1) * r * .25)} L${n(X + Math.cos(an) * r * .6)},${n(Y + Math.sin(an) * r * .6)} L${n(X + Math.cos(an) * r * .6 + Math.cos(an - 1) * r * .25)},${n(Y + Math.sin(an) * r * .6 + Math.sin(an - 1) * r * .25)} `; }
    return `<path d="${l}" stroke="#1a1210" stroke-width="${n(13 * S)}" stroke-linecap="round" fill="none"/><path d="${l}" stroke="#ffffff" stroke-width="${n(6 * S)}" stroke-linecap="round" fill="none"/>`; };
  // NIEVE QUE SALTA de un punto del dibujo (f.x, f.y), f.p 0→1
  F.estallido = (cam, c, f, a, pt) => { if (!f.on) return ''; const p = f.p ?? a; if (p <= 0 || p >= 1) return ''; const [X, Y, S] = pt(cam, f.on, f.x ?? 595, f.y ?? 1300), sz = f.s || 1; let o = '';
    for (let i = 0; i < 18; i++) { const an = -Math.PI / 2 + (i / 17 - .5) * (f.wide ?? 3.4), v = (220 + (i * 47 % 160)) * S * sz, px = X + Math.cos(an) * v * p, py = Y + Math.sin(an) * v * p + 600 * S * sz * p * p;
      o += `<circle cx="${n(px)}" cy="${n(py)}" r="${n((16 + i % 4 * 9) * S * sz)}" fill="#ffffff" stroke="#7d8da0" stroke-width="${n(4 * S)}" opacity="${(1 - p * p).toFixed(2)}"/>`; }
    return o; };
  // PRISMÁTICOS (vista de un soldado de la granja): dos círculos, el resto negro
  F.prismaticos = (cam, c, f) => { const r = f.r ?? 330, cy = 800, d = r * .62;
    return `<defs><mask id="prM"><rect x="-10" y="-10" width="1100" height="1940" fill="#fff"/><circle cx="${n(540 - d)}" cy="${cy}" r="${n(r)}" fill="#000"/><circle cx="${n(540 + d)}" cy="${cy}" r="${n(r)}" fill="#000"/></mask>
      <radialGradient id="prV"><stop offset=".78" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".7"/></radialGradient></defs>
      <circle cx="${n(540 - d)}" cy="${cy}" r="${n(r)}" fill="url(#prV)"/><circle cx="${n(540 + d)}" cy="${cy}" r="${n(r)}" fill="url(#prV)"/><rect x="-10" y="-10" width="1100" height="1940" fill="#08080a" mask="url(#prM)"/>`; };
  // ===== (v12) DISPARO FINAL como el del 82 «el titiritero» (el usuario: «¿qué es esa animación de cuando le disparan? horrible, mira la del titiritero») =====
  // BALAZO: estrella amarilla de impacto con tinta (SIN letras), crece de golpe y se apaga. f.on personaje, f.x/f.y punto del dibujo, f.p 0→1
  F.balazo = (cam, c, f, a, pt) => { if (!f.on) return ''; const p = f.p ?? a; if (p <= 0 || p >= 1) return ''; const [x, y, S] = pt(cam, f.on, f.x ?? 595, f.y ?? 1500);
    const k = p < .2 ? p / .2 : 1 - .5 * (p - .2) / .8, R = 430 * S * k * (f.s || 1), op = p < .7 ? 1 : 1 - (p - .7) / .3; let a1 = '', a2 = '';
    for (let i = 0; i < 20; i++) { const an = i / 20 * 2 * Math.PI + .3, r = i % 2 ? R * .45 : R * (1 + .15 * Math.sin(i * 1.9)); a1 += `${n(x + r * Math.cos(an))},${n(y + r * Math.sin(an))} `;
      const r2 = i % 2 ? R * .2 : R * .5; a2 += `${n(x + r2 * Math.cos(an))},${n(y + r2 * Math.sin(an))} `; }
    let rays = ''; for (let i = 0; i < 8; i++) { const an = i / 8 * 2 * Math.PI + .1, r0 = R * 1.15, r1 = R * (1.5 + .3 * p); rays += `M${n(x + r0 * Math.cos(an))},${n(y + r0 * Math.sin(an))} L${n(x + r1 * Math.cos(an))},${n(y + r1 * Math.sin(an))} `; }
    return `<g opacity="${n(op)}"><path d="${rays}" stroke="#ffffff" stroke-width="${n(12 * S)}" stroke-linecap="round"/><polygon points="${a1}" fill="#ffe680" stroke="#1a1210" stroke-width="${n(10 * S)}" stroke-linejoin="round"/><polygon points="${a2}" fill="#ffffff"/></g>`; };
  // FUSIL QUE SALE VOLANDO: dibujo del fusil (madera + cañón, contorno de tinta) que sube girando y cae clavado en la nieve.
  // f.on personaje; sale de (f.x0,f.y0) y cae en (f.x1,f.y1) (coordenadas del dibujo); f.h altura del vuelo; f.p 0→1 (>1: se queda clavado)
  F.fusilVuela = (cam, c, f, a, pt) => { if (!f.on) return ''; const p = f.p ?? a; if (p <= 0) return ''; const q = Math.min(1, p);
    const xd = f.x0 + (f.x1 - f.x0) * q, yd = f.y0 + (f.y1 - f.y0) * q - (f.h ?? 1400) * 4 * q * (1 - q), [X, Y, S] = pt(cam, f.on, xd, yd), rot = (f.r0 ?? -10) + ((f.r1 ?? 610) - (f.r0 ?? -10)) * q, L = 560 * S;
    const w = Math.max(3, 9 * S);
    return `<g transform="translate(${n(X)},${n(Y)}) rotate(${n(rot)})"><rect x="${n(-L * .05)}" y="${n(-L * .028)}" width="${n(L * .62)}" height="${n(L * .056)}" rx="${n(L * .01)}" fill="#3a3c44" stroke="#1a1210" stroke-width="${n(w)}"/>
      <path d="M${n(-L * .55)},${n(-L * .03)} L${n(L * .05)},${n(-L * .05)} L${n(L * .05)},${n(L * .04)} L${n(-L * .3)},${n(L * .05)} L${n(-L * .55)},${n(L * .13)} Z" fill="#9a6232" stroke="#1a1210" stroke-width="${n(w)}" stroke-linejoin="round"/>
      <rect x="${n(L * .02)}" y="${n(-L * .085)}" width="${n(L * .14)}" height="${n(L * .05)}" rx="${n(L * .015)}" fill="#22242a" stroke="#1a1210" stroke-width="${n(w * .7)}"/></g>`; };
  // LA BALA que se ve delante de la cámara mientras la sigue (como en el 82): bala dorada en el centro + rayas de velocidad. f.a fuerza
  F.bala = (cam, c, f, a) => { if (a <= 0) return ''; const x = f.x ?? 540, y = f.y ?? 980, t = f.t || 0; let l = '';
    for (let i = 0; i < 12; i++) { const an = i / 12 * 2 * Math.PI + t * 2, r0 = 160 + 40 * Math.sin(i * 3.1 + t * 20), r1 = r0 + 260 + 120 * Math.sin(i * 1.7); l += `M${n(x + r0 * Math.cos(an))},${n(y + r0 * Math.sin(an))} L${n(x + r1 * Math.cos(an))},${n(y + r1 * Math.sin(an))} `; }
    return `<g opacity="${n(Math.min(1, a))}"><path d="${l}" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity=".85"/><ellipse cx="${x}" cy="${y}" rx="30" ry="22" fill="#d8b050" stroke="#1a1210" stroke-width="7"/><ellipse cx="${x - 8}" cy="${y - 6}" rx="9" ry="6" fill="#fff3c0"/></g>`; };
  return F;
})();
