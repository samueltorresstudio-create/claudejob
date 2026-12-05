// CARAS «REF» (05-12-2026): las 12 expresiones del protagonista de la referencia de los piratas (ref_piratas_queso.md §9).
// Ojos de punto negro sin blanco (salvo el susto), CEJAS GRUESAS que cargan la emoción, boca diminuta u omitida, siempre asimétricas.
// Cárgalo DESPUÉS de pjt.js: envuelve faceT, así que cualquier personaje pjT acepta face:'chulo', 'decidido', etc.
// Opciones que respeta: look [dx,dy] (mueve pupilas), blink (0/1), talk (0–1, abre una «o»), brow (color de cejas).
const CARAS_REF = ['decidido', 'contento', 'chulo', 'susto', 'ahogo', 'deadpan', 'rabia', 'silbar', 'paz', 'grito', 'presion', 'fija'];
function faceRef(f, o, id) {
  const K = TK, BR = o.brow || K, EX = [521, 669], EY = 862, MY = 944, lk = o.look || [0, 0];
  const px = Math.max(-1, Math.min(1, lk[0] / 26)) * 14, py = Math.max(-1, Math.min(1, lk[1] / 26)) * 10;
  const ln = (d, w = 20, c = K) => `<path d="${d}" stroke="${c}" stroke-width="${(w * .82).toFixed(1)}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`;
  const dot = (cx, cy, rx = 21, ry = 28) => `<ellipse cx="${(cx + px).toFixed(1)}" cy="${(cy + py).toFixed(1)}" rx="${rx}" ry="${ry}" fill="${K}"/>`;
  // ceja: side -1 = la de la izquierda de pantalla; yi/yo = desplazamiento del extremo interior/exterior; w grosor
  const brow = (side, yi, yo, w = 30, dx = 0) => { const cx = EX[side < 0 ? 0 : 1], by = EY - 74, xi = cx - side * 26 + dx * -side, xo = cx + side * 56;
    return ln(`M${xi},${by + yi} Q${(xi + xo) / 2},${Math.min(by + yi, by + yo) - 12} ${xo},${by + yo}`, w, BR); };
  const chev = side => { const cx = EX[side < 0 ? 0 : 1], d = -side;   // «>» «<» apuntando al centro
    return ln(`M${cx - d * 34},${EY - 30} L${cx + d * 26},${EY + 2} L${cx - d * 34},${EY + 34}`, 20); };
  const lidHalf = (side, cut = .5, rx = 22, ry = 30) => { const cx = EX[side < 0 ? 0 : 1], yL = EY - ry + 2 * ry * cut, c = `${id}Rl${side < 0 ? 'l' : 'r'}`;   // pupila cortada por un párpado recto
    return `<defs><clipPath id="${c}"><rect x="${cx - 80}" y="${yL}" width="160" height="200"/></clipPath></defs><g clip-path="url(#${c})">${dot(cx, EY + 6, rx, ry)}</g>` + ln(`M${cx - 40},${yL} L${cx + 40},${yL}`, 16); };
  const closedLine = side => { const cx = EX[side < 0 ? 0 : 1]; return ln(`M${cx - 36},${EY + 4} L${cx + 36},${EY + 4}`, 18); };
  const blink = (o.blink || 0) > .5;
  const eyesOpen = (a, b) => blink ? closedLine(-1) + closedLine(1) : a + b;
  const oMouth = (r = 15, dx = 0) => `<ellipse cx="${595 + dx}" cy="${MY + 10}" rx="${r}" ry="${(r * (1.15 + (o.talk || 0) * 1.6)).toFixed(1)}" fill="${K}"/>`;
  const talkM = (o.talk || 0) > .05 ? oMouth(14 + 10 * o.talk) : '';
  let s = '', dust = '';
  switch (f) {
    case 'decidido':   // 1 · ojos > < apretados, cejas en V, sin boca
      s = chev(-1) + chev(1) + brow(-1, 34, -26, 34) + brow(1, 34, -26, 34) + talkM; break;
    case 'contento':   // 2 · ojos en arco ^ ^, cejas arqueadas arriba, sonrisa pequeña
      s = [-1, 1].map(sd => { const cx = EX[sd < 0 ? 0 : 1]; return ln(`M${cx - 38},${EY + 14} Q${cx},${EY - 40} ${cx + 38},${EY + 14}`, 19); }).join('')
        + brow(-1, -14, -6, 26) + brow(1, -14, -6, 26) + (`<path d="M548,${MY - 6} L642,${MY - 6} C640,${MY + 40} 618,${MY + 56} 595,${MY + 56} C572,${MY + 56} 550,${MY + 40} 548,${MY - 6}Z" fill="#2a0c10" stroke="${K}" stroke-width="10" stroke-linejoin="round"/><path d="M554,${MY} L636,${MY} L632,${MY + 12} L558,${MY + 12}Z" fill="#fbfaf6"/>`); break;
    case 'chulo':      // 3 · CARA POR DEFECTO: párpado recto a media altura, una ceja alzada, media sonrisa ladeada
      s = eyesOpen(lidHalf(-1, .42), lidHalf(1, .34)) + brow(-1, 6, 4, 28) + brow(1, -30, -14, 28)
        + (talkM || ln(`M566,${MY + 10} Q614,${MY + 22} 648,${MY - 12}`, 15)); break;
    case 'susto':      // 4 · ojos de gafas (círculo blanco + punto), uno más grande; cejas altas; boca «O»
      s = (blink ? closedLine(-1) + closedLine(1) : [[-1, 46], [1, 58]].map(([sd, r]) => { const cx = EX[sd < 0 ? 0 : 1] + sd * 6;
        return `<circle cx="${cx}" cy="${EY}" r="${r}" fill="#fbfaf6" stroke="${K}" stroke-width="13"/><circle cx="${(cx + px * .6).toFixed(1)}" cy="${(EY + py * .6).toFixed(1)}" r="12" fill="${K}"/>`; }).join(''))
        + brow(-1, -40, -30, 22) + brow(1, -52, -40, 22) + oMouth(22); break;
    case 'ahogo':      // 5 · ojos > <, cejas fruncidas; polvo gris y grietas en la cara (o.sinPolvo para quitarlo)
      dust = (o.sinPolvo ? '' : `<defs><clipPath id="${id}Rc"><circle cx="591" cy="777" r="318"/></clipPath></defs><g clip-path="url(#${id}Rc)"><g opacity=".55"><ellipse cx="560" cy="930" rx="230" ry="150" fill="#8a8690"/><ellipse cx="700" cy="1010" rx="150" ry="90" fill="#7a7680"/></g>`
        + ln('M430,800 L470,840 L455,880 M760,760 L730,800 L748,830 M650,1060 L680,1040', 7, '#4a4650') + '</g>');
      s = chev(-1) + chev(1) + brow(-1, 26, -10, 30) + brow(1, 26, -10, 30) + talkM; break;
    case 'deadpan':    // 6 · dos rayas gruesas, cejas rectas, sin boca
      s = [-1, 1].map(sd => { const cx = EX[sd < 0 ? 0 : 1]; return ln(`M${cx - 38},${EY + 2} L${cx + 38},${EY + 2}`, 24); }).join('')
        + brow(-1, 0, 0, 26) + brow(1, 0, 0, 26) + talkM; break;
    case 'rabia':      // 7 · puntos pequeños, cejas en V, boca en rejilla de dientes
      s = eyesOpen(dot(EX[0], EY + 6, 15, 20), dot(EX[1], EY + 6, 15, 20)) + brow(-1, 30, -24, 32) + brow(1, 30, -24, 32)
        + `<rect x="538" y="${MY - 16}" width="114" height="${(52 + (o.talk || 0) * 30).toFixed(0)}" rx="16" fill="#fbfaf6" stroke="${K}" stroke-width="12"/>`
        + ln(`M538,${MY + 10 + (o.talk || 0) * 15} L652,${MY + 10 + (o.talk || 0) * 15} M576,${MY - 16} L576,${MY + 36 + (o.talk || 0) * 30} M614,${MY - 16} L614,${MY + 36 + (o.talk || 0) * 30}`, 7); break;
    case 'silbar':     // 8 · ojos medio cerrados, cejas rectas un poco altas, boca «o» pequeña
      s = eyesOpen(lidHalf(-1, .5), lidHalf(1, .5)) + brow(-1, -16, -12, 24) + brow(1, -20, -14, 24) + oMouth(13, 18); break;
    case 'paz':        // 9 · ojos cerrados hacia abajo, cejas relajadas, sonrisa
      s = [-1, 1].map(sd => { const cx = EX[sd < 0 ? 0 : 1]; return ln(`M${cx - 38},${EY - 2} Q${cx},${EY + 30} ${cx + 38},${EY - 2}`, 18); }).join('')
        + brow(-1, -18, -2, 24) + brow(1, -18, -2, 24) + (talkM || ln(`M562,${MY - 2} Q595,${MY + 26} 628,${MY - 2}`, 14)); break;
    case 'grito':      // 10 · puntos, cejas en V, boca negra grande abierta con lengua
      { const h = 96 + (o.talk || 0) * 30; s = eyesOpen(dot(EX[0], EY + 4, 16, 21), dot(EX[1], EY + 4, 16, 21)) + brow(-1, 34, -26, 34) + brow(1, 34, -26, 34)
        + `<path d="M520,${MY - 20} C560,${MY - 34} 630,${MY - 34} 670,${MY - 20} C676,${MY + h * .8} 640,${MY + h} 595,${MY + h} C550,${MY + h} 514,${MY + h * .8} 520,${MY - 20}Z" fill="#2a0c10" stroke="${K}" stroke-width="14" stroke-linejoin="round"/>`
        + `<path d="M548,${MY + h * .82} C570,${MY + h * .55} 620,${MY + h * .55} 642,${MY + h * .82} C620,${MY + h * .97} 570,${MY + h * .97} 548,${MY + h * .82}Z" fill="#d04a54"/>`; } break;
    case 'presion':    // 11 · ojos > <, cejas casi juntas muy en V, boca pequeña hacia abajo
      s = chev(-1) + chev(1) + brow(-1, 46, -30, 36, 14) + brow(1, 46, -30, 36, 14) + (talkM || ln(`M568,${MY + 16} Q595,${MY - 4} 622,${MY + 16}`, 14)); break;
    case 'fija':       // 12 · párpado bajo, pupilas a un lado (o.look manda), una sola ceja baja
      { const sx = lk[0] ? 0 : 12; s = eyesOpen(lidHalf(-1, .56), lidHalf(1, .56)).replace(/<ellipse cx="([\d.]+)"/g, (m, x) => `<ellipse cx="${(+x + sx).toFixed(1)}"`)
        + brow(-1, 2, 2, 26) + brow(1, 22, 6, 30) + talkM; } break;
  }
  // v2 (05-12, «no se parecen nada»): en la referencia los rasgos son ~1,7× más grandes, más separados (ojos a ~1/3 del ancho de la cabeza) y de trazo grueso
  const KS = o.refScale || 1.7, sc = `translate(595,872) scale(${KS}) translate(-595,-872)`;
  const out = dust + `<g transform="${sc}">${s}</g>`;
  return o.bigEyes ? out : `<g transform="translate(595,900) scale(1.16) translate(-595,-900)">${out}</g>`;
}
(function () { const prev = faceT; faceT = function (f, o, id) { return CARAS_REF.includes(f) ? faceRef(f, o, id) : prev(f, o, id); }; })();
