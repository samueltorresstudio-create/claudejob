// chars84.js — reparto del 84 «El helado». Se carga DESPUÉS de chars82.js (plantilla 82): mismos cuerpos, cascos y caras aprobadas,
// con ropa de invierno. Personajes distintos por silueta: el helado (bufanda roja larga), el sargento (fuerte, bigote, galones),
// el gordo burlón (gorro de lana con pompón), el bajito de gafas y el francotirador enemigo (traje y capucha BLANCOS de nieve).
PAL82.NIEVE = ['#f4f6fa', '#e2e8f0', '#c4ceda', '#8a96a8', '#ffffff', '#ffffff'];
// nieve encima del casco (mismo dibujo del 82 con un colchón blanco en la cúpula)
const snowHat = () => `<path d="M300,420 C330,330 450,292 590,290 C730,292 850,330 880,420 C840,400 800,430 760,410 C700,440 640,405 590,425 C540,405 480,440 420,410 C380,430 340,400 300,420Z" fill="#ffffff" stroke="${TKc}" stroke-width="12" stroke-linejoin="round"/>
  <path d="M380,360 C430,325 500,310 560,308" stroke="#dfe8f2" stroke-width="16" fill="none" stroke-linecap="round"/>`;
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
// gorro de lana con pompón (el gordo burlón)
const gorroLana = () => `<path d="M270,560 C270,360 410,280 590,278 C770,280 910,360 910,560Z" fill="#2f7a9a" stroke="${TKc}" stroke-width="16"/>
  ${[0, 1, 2, 3, 4, 5, 6].map(i => `<path d="M${330 + i * 87},540 C${330 + i * 87},460 ${350 + i * 80},380 ${380 + i * 72},330" stroke="#246a88" stroke-width="12" fill="none"/>`).join('')}
  <rect x="250" y="520" width="680" height="90" rx="40" fill="#f4e4c8" stroke="${TKc}" stroke-width="14"/><circle cx="590" cy="250" r="75" fill="#f4e4c8" stroke="${TKc}" stroke-width="14"/>`;
Object.assign(CAST82, {
  hel: { tipo: 'normal', ropa: 'helado', pal: 'KAKI', hat: id => `<g transform="translate(0,-70) rotate(-4,590,600)">${brodie(id, PAL82.KAKI)}${snowHat()}</g>` },
  sar4: { tipo: 'fuerte', ropa: 'sargento', pal: 'KAKI2', hat: id => `<g transform="translate(0,-75)">${brodie(id, PAL82.KAKI2)}${snowHat()}</g>`, faceTop: (id, f) => mustache2(id, f) },
  gor4: { tipo: 'gordo', ropa: 'guerrera', pal: 'KAKI', hat: id => `<g transform="translate(0,-40)">${gorroLana()}</g>` },
  baj4: { tipo: 'bajito', ropa: 'guerrera', pal: 'KAKI', hat: id => `<g transform="translate(0,-70) rotate(5,590,600)">${brodie(id, PAL82.KAKI)}${snowHat()}</g>`, faceTop: (id, f) => glasses2(f, '#3a2a20', 80) },
  ene: { tipo: 'flaco', ropa: 'nieve', pal: 'NIEVE', hat: id => capucha(id) },
});
// puñado de nieve en la mano (bola irregular con contorno y migas)
if (window.ACT && ACT.PROP) {
  ACT.PROP.nieve = s => `<g transform="scale(${s})"><path d="M-70,10 C-80,-40 -40,-75 0,-70 C40,-85 85,-45 75,0 C90,40 45,80 0,70 C-45,85 -85,50 -70,10Z" fill="#ffffff" stroke="${TKc}" stroke-width="12" stroke-linejoin="round"/>
    <path d="M-35,-35 C-15,-50 10,-50 25,-40" stroke="#dbe6f2" stroke-width="12" fill="none" stroke-linecap="round"/><circle cx="-90" cy="70" r="12" fill="#fff" stroke="${TKc}" stroke-width="6"/><circle cx="70" cy="95" r="9" fill="#fff" stroke="${TKc}" stroke-width="5"/></g>`;
}
