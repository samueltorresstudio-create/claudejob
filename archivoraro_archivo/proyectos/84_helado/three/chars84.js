// chars84.js — reparto del 84 «El helado». Se carga DESPUÉS de chars82.js (plantilla 82): mismos cuerpos, cascos y caras aprobadas,
// con ropa de invierno. Personajes distintos por silueta: el helado (bufanda roja larga), el sargento (fuerte, bigote, galones),
// el gordo burlón (gorro de lana con pompón), el bajito de gafas y el francotirador enemigo (traje y capucha BLANCOS de nieve).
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
// traje de camuflaje blanco del francotirador enemigo (blusón con pliegues y cinturón gris)
ROPA.nieve = (P, y0, y1) => { const by = y0 + P.h * .64; return `${[-1, 1].map(sd => `<path d="M${595 + sd * 60},${y0 + 60} C${595 + sd * 90},${y0 + 300} ${595 + sd * 70},${y0 + 500} ${595 + sd * 110},${y1 - 40}" stroke="#c4ceda" stroke-width="14" fill="none" stroke-linecap="round"/>`).join('')}
  <rect x="150" y="${by}" width="900" height="54" fill="#b4bcc8" stroke="${TKc}" stroke-width="8"/><rect x="${595 - 40}" y="${by - 6}" width="80" height="66" rx="8" fill="#e8ecf2" stroke="${TKc}" stroke-width="7"/>`; };
// capucha blanca que enmarca la cara (anillo con hueco para la cara)
const capucha = id => `<path d="M590,300 C860,300 1010,470 1010,760 C1010,1010 880,1150 590,1150 C300,1150 170,1010 170,760 C170,470 320,300 590,300Z M590,470 C420,470 300,590 300,790 C300,960 420,1060 590,1060 C760,1060 880,960 880,790 C880,590 760,470 590,470Z" fill="#f4f6fa" fill-rule="evenodd" stroke="${TKc}" stroke-width="16"/>
  <path d="M300,560 C360,430 470,370 590,366" stroke="#dbe2ec" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M220,880 C230,980 280,1060 360,1110" stroke="#c4ceda" stroke-width="18" fill="none" stroke-linecap="round"/>`;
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
  return `${cam.map(([x, f, r], i) => `<path d="M${x - r},${y0 + P.h * f} q${r * .4},${-r * .8} ${r},${-r * .3} q${r * .8},${-r * .2} ${r},${r * .5} q${-r * .1},${r * .9} ${-r},${r * .6} q${-r * .7},${r * .1} ${-r},${-r * .8}z" fill="${i % 2 ? '#c2ccd8' : '#d6dde6'}"/>`).join('')}
  ${[-1, 1].map(sd => `<path d="M${595 + sd * 60},${y0 + 60} C${595 + sd * 90},${y0 + 300} ${595 + sd * 70},${y0 + 500} ${595 + sd * 110},${y1 - 40}" stroke="#aab6c6" stroke-width="12" fill="none" stroke-linecap="round"/>`).join('')}
  <path d="M595,${y0 + 40} L595,${by}" stroke="#aab6c6" stroke-width="8" stroke-dasharray="18 14"/>
  ${[-1, 1].map(sd => `<rect x="${595 + sd * 170 - 70}" y="${y0 + P.h * .3}" width="140" height="110" rx="12" fill="#e9eef4" stroke="${TKc}" stroke-width="7"/><path d="M${595 + sd * 170 - 70},${y0 + P.h * .3 + 30} h140" stroke="#aab6c6" stroke-width="6"/>`).join('')}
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
  ene: { tipo: 'flaco', ropa: 'nieve', pal: 'NIEVE', hat: id => capucha(id) },
});
// puñado de nieve en la mano (bola irregular con contorno y migas)
if (window.ACT && ACT.PROP) {
  ACT.PROP.nieve = s => `<g transform="scale(${s})"><path d="M-70,10 C-80,-40 -40,-75 0,-70 C40,-85 85,-45 75,0 C90,40 45,80 0,70 C-45,85 -85,50 -70,10Z" fill="#ffffff" stroke="${TKc}" stroke-width="12" stroke-linejoin="round"/>
    <path d="M-35,-35 C-15,-50 10,-50 25,-40" stroke="#dbe6f2" stroke-width="12" fill="none" stroke-linecap="round"/><circle cx="-90" cy="70" r="12" fill="#fff" stroke="${TKc}" stroke-width="6"/><circle cx="70" cy="95" r="9" fill="#fff" stroke="${TKc}" stroke-width="5"/></g>`;
}
