// Boceto: pirata original (05-12-2026). Tricornio negro con ribete dorado y calavera, parche en el ojo derecho, barba negra poblada,
// casaca azul marino con solapas y botones dorados, camisa blanca, cinturón con hebilla grande y fajín rojo. Motor pjT del 80 (contorno negro).
const NAVY = ['#3a4c7e', '#2c3a64', '#1e2a4a', '#10182e', '#6a7cb0', '#a4b2dc'];
function tricornio(id) {
  const brim = 'M110,540 C170,500 240,500 290,520 C330,400 450,330 595,330 C740,330 860,400 900,520 C950,500 1020,500 1080,540 C1060,600 990,640 900,640 C820,660 700,700 595,740 C490,700 370,660 290,640 C200,640 130,600 110,540Z';
  const skull = `<g transform="translate(595,520)">
    <path d="M-90,-60 L90,60 M90,-60 L-90,60" stroke="${TK}" stroke-width="34" stroke-linecap="round"/><path d="M-90,-60 L90,60 M90,-60 L-90,60" stroke="#f4efe2" stroke-width="18" stroke-linecap="round"/>
    ${[[-90, -60], [90, -60], [-90, 60], [90, 60]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="16" fill="#f4efe2" stroke="${TK}" stroke-width="6"/>`).join('')}
    <path d="M-56,-10 C-62,-70 -30,-96 0,-96 C30,-96 62,-70 56,-10 C54,10 40,20 32,24 L32,42 L-32,42 L-32,24 C-40,20 -54,10 -56,-10Z" fill="#f4efe2" stroke="${TK}" stroke-width="9" stroke-linejoin="round"/>
    <circle cx="-22" cy="-30" r="15" fill="${TK}"/><circle cx="22" cy="-30" r="15" fill="${TK}"/><path d="M0,-12 L-7,2 L7,2Z" fill="${TK}"/>
    <path d="M-16,26 L-16,42 M0,26 L0,42 M16,26 L16,42" stroke="${TK}" stroke-width="5"/></g>`;
  return `<defs><linearGradient id="${id}Tc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3440"/><stop offset=".6" stop-color="#201c26"/><stop offset="1" stop-color="#0e0c12"/></linearGradient></defs>
    <path d="${brim}" fill="url(#${id}Tc)" stroke="${TK}" stroke-width="16" stroke-linejoin="round"/>
    <path d="M290,520 C330,400 450,330 595,330 C740,330 860,400 900,520" stroke="#5a5266" stroke-width="12" fill="none" opacity=".7"/>
    <path d="M128,548 C180,612 250,636 300,636 C380,660 500,694 595,726 C690,694 810,660 890,636 C940,636 1010,612 1062,548" stroke="#d8b040" stroke-width="20" fill="none" stroke-linecap="round"/>
    <path d="M128,548 C180,612 250,636 300,636 C380,660 500,694 595,726 C690,694 810,660 890,636 C940,636 1010,612 1062,548" stroke="#fff0a8" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7" transform="translate(0,-5)"/>
    ${skull}`;
}
// parche: va encima de la cara (ojo derecho del personaje, x 669, y 862) con la cinta cruzando la frente
const parche = () => `<path d="M330,640 C440,690 560,760 620,800 M748,800 C770,780 790,760 820,740" stroke="${TK}" stroke-width="20" fill="none" stroke-linecap="round"/>
  <path d="M590,812 C600,780 740,770 760,812 C780,880 730,960 670,962 C610,960 572,880 590,812Z" fill="#1a1620" stroke="${TK}" stroke-width="12" stroke-linejoin="round"/>
  <path d="M620,830 C640,812 690,806 716,820" stroke="#5a5266" stroke-width="10" fill="none" stroke-linecap="round" opacity=".8"/>`;
// barba negra poblada (rodea la boca, cae sobre el pecho) + cicatriz en la mejilla izquierda
const barba = () => `<path d="M330,930 C340,1060 420,1180 520,1220 C560,1250 580,1270 595,1300 C610,1270 630,1250 670,1220 C770,1180 850,1060 860,930 C820,990 760,1010 700,996 C660,1030 530,1030 490,996 C430,1010 370,990 330,930Z
    M500,1040 C540,1090 650,1090 690,1040 C660,1070 530,1070 500,1040Z" fill="#221a1c" fill-rule="evenodd" stroke="${TK}" stroke-width="10" stroke-linejoin="round"/>
  ${[[400, 1060], [450, 1130], [540, 1180], [650, 1180], [740, 1130], [790, 1060], [595, 1240]].map(([x, y]) => `<path d="M${x - 20},${y - 14} Q${x},${y + 10} ${x + 20},${y - 14}" stroke="#4a3c40" stroke-width="7" fill="none" stroke-linecap="round"/>`).join('')}
  <path d="M440,968 C500,944 560,948 595,960 C630,948 690,944 750,968 C720,990 660,994 595,980 C530,994 470,990 440,968Z" fill="#221a1c" stroke="${TK}" stroke-width="8"/>
  <path d="M400,770 L440,830 M410,810 L436,792" stroke="#b07068" stroke-width="9" stroke-linecap="round"/>`;
// casaca: solapas, camisa blanca en V, dos filas de botones dorados, cinturón con hebilla y fajín rojo con el nudo colgando
const casaca = () => `<path d="M480,1066 L595,1380 L710,1066Z" fill="#f2ede2" stroke="${TK}" stroke-width="8"/>
  <path d="M560,1120 L595,1180 L630,1120" stroke="#c8c0b0" stroke-width="8" fill="none"/>
  <path d="M420,1066 L595,1400 L520,1440 L370,1110Z M770,1066 L595,1400 L670,1440 L820,1110Z" fill="${NAVY[0]}" stroke="${TK}" stroke-width="9" stroke-linejoin="round"/>
  <path d="M420,1066 L595,1400 M770,1066 L595,1400" stroke="#d8b040" stroke-width="10"/>
  ${[1440, 1520].map(y => [-1, 1].map(sd => `<circle cx="${595 + sd * 110}" cy="${y}" r="20" fill="url(#pirBtn)" stroke="${TK}" stroke-width="6"/>`).join('')).join('')}
  <path d="M330,1560 C450,1590 740,1590 860,1560 L862,1650 C740,1680 450,1680 328,1650Z" fill="#b02a2a" stroke="${TK}" stroke-width="9"/>
  <path d="M340,1590 C460,1616 730,1616 850,1590" stroke="#e05050" stroke-width="8" fill="none" opacity=".7"/>
  <path d="M800,1620 C830,1700 820,1780 790,1840 L740,1830 C770,1760 770,1700 760,1640Z" fill="#9a2222" stroke="${TK}" stroke-width="8"/>
  <path d="M330,1530 L860,1530 L860,1574 L330,1574Z" fill="#4a3020" stroke="${TK}" stroke-width="8"/>
  <rect x="545" y="1508" width="100" height="88" rx="12" fill="none" stroke="#d8b040" stroke-width="18"/><rect x="545" y="1508" width="100" height="88" rx="12" fill="none" stroke="${TK}" stroke-width="5"/>
  <path d="M595,1660 L595,1850" stroke="${TK}" stroke-width="8"/>`;
function pirata2d(o = {}) {
  const extra = `<defs><radialGradient id="pirBtn" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#f4d470"/><stop offset="1" stop-color="#a8801c"/></radialGradient></defs>`;
  return extra + soldier(o, { id: o.id || 'pir', sx: 1.1, sy: 1.02, top: NAVY, brow: '#1a1214', bodyIn: casaca,
    faceTop: () => (o.sinBarba ? "" : barba()) + (o.sinParche ? '' : parche()), hat: id => `<g transform="translate(0,${o.hatDy ?? -20})">${tricornio(id)}</g>` });
}
// ---- LUZ v2 (el usuario, 05-12: «lo que los diferencia es la intensidad de colores e iluminación», ref. de los piratas) ----
// sol cálido arriba-izquierda; media cara y medio cuerpo en sombra violeta (multiplicar), borde de luz cálida en el lado iluminado,
// rebote frío de cielo abajo-derecha y colores más saturados
const NAVY2 = ['#4a6ad8', '#3050b8', '#1e3488', '#0e1a4a', '#8aa8ff', '#c4d4ff'];
const luzCabeza = () => `<defs><radialGradient id="lzH" cx=".3" cy=".25" r=".95"><stop offset=".34" stop-color="#fff" stop-opacity="0"/><stop offset=".55" stop-color="#7a5ad0" stop-opacity=".7"/><stop offset="1" stop-color="#2a1a80" stop-opacity=".95"/></radialGradient>
  <radialGradient id="lzW" cx=".25" cy=".2" r=".6"><stop offset="0" stop-color="#ffcf70" stop-opacity=".8"/><stop offset="1" stop-color="#ffd890" stop-opacity="0"/></radialGradient></defs>
  <g style="mix-blend-mode:multiply"><circle cx="590" cy="775" r="376" fill="url(#lzH)"/></g>
  <g style="mix-blend-mode:screen"><circle cx="590" cy="775" r="376" fill="url(#lzW)"/></g>
  <path d="M300,560 A370,370 0 0 0 250,900" stroke="#fff4c8" stroke-width="16" fill="none" stroke-linecap="round" opacity=".9"/>
  <path d="M880,980 A370,370 0 0 1 760,1110" stroke="#8ad0ff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".7"/>`;
const luzCuerpo = () => `<defs><linearGradient id="lzB" x1="0" y1="0" x2="1" y2=".35"><stop offset=".35" stop-color="#fff" stop-opacity="0"/><stop offset=".62" stop-color="#5a3ab0" stop-opacity=".65"/><stop offset="1" stop-color="#20104a" stop-opacity=".9"/></linearGradient>
  <linearGradient id="lzB2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffd070" stop-opacity=".75"/><stop offset=".3" stop-color="#ffe0a0" stop-opacity="0"/></linearGradient></defs>
  <g style="mix-blend-mode:multiply"><rect x="200" y="1000" width="800" height="900" fill="url(#lzB)"/></g><g style="mix-blend-mode:screen"><rect x="200" y="1000" width="800" height="900" fill="url(#lzB2)"/></g>
  <path d="M318,1150 C300,1350 310,1560 350,1730" stroke="#fff0c0" stroke-width="14" fill="none" stroke-linecap="round" opacity=".85"/>`;
const casaca2 = () => casaca().replace(/#b02a2a/g, '#e8202a').replace(/#9a2222/g, '#c01420').replace(/#e05050/g, '#ff7060').replace(/#d8b040/g, '#ffc828').replace(/#4a3020/g, '#6a3a18') + luzCuerpo();
function pirata2dLuz(o = {}) {
  const ID = o.id || 'pirL', OUT = `<circle cx="590" cy="775" r="375" fill="none" stroke="${TK}" stroke-width="20"/>`;
  const extra = `<defs><radialGradient id="pirBtn" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#fff0a0"/><stop offset="1" stop-color="#d09a10"/></radialGradient></defs>`;
  const sv = soldier(o, { id: ID, sx: 1.1, sy: 1.02, top: NAVY2, brow: '#1a1214', bodyIn: casaca2,
    faceTop: () => (o.sinBarba ? "" : barba()) + (o.sinParche ? '' : parche()), hat: id => `<g transform="translate(0,-20)">${tricornio(id).replace(/#d8b040/g, '#ffc828')}<path d="M330,470 C400,380 480,350 560,345" stroke="#fff0c0" stroke-width="12" fill="none" stroke-linecap="round" opacity=".55"/></g>` });
  // la luz de la cabeza va ENCIMA de la cara (ojos, barba y parche también se oscurecen) y recortada al círculo de la cabeza, justo antes de su contorno
  const i = sv.lastIndexOf(OUT); return extra + (i < 0 ? sv : sv.slice(0, i) + `<g clip-path="url(#${ID}Hc)">${luzCabeza()}</g>` + sv.slice(i));
}
