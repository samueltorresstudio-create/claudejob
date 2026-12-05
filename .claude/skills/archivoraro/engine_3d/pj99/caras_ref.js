// CARAS «REF» v3 (05-12-2026): copiadas de las referencias de @claudeguyo (ref_piratas_queso.md §9 y ref_cebras.md §1).
// AVISO (05-12-2026): el usuario prefiere las caras del vídeo 80 (faceBig, bigEyes:true). Este archivo NO se carga por defecto; ver lessons.md.
// v1 y v2 «no se parecen nada» (el usuario): eran líneas de grosor constante con puntas redondas, tipo emoji.
// En la referencia TODO es trazo de pincel: gordo en el centro y afilado en los extremos (cejas en forma de hoja,
// párpados afilados, `> <` en cuña). Las pupilas son óvalos verticales que cuelgan de un párpado más ancho que ellas,
// y las bocas son formas rellenas.
// Medidas sacadas de los fotogramas, en % del radio de la cabeza (r = 375; centro 590,775): ojos a x = ±30, párpado y = −8,
// pupila 13×22, cejas y = −27 (largo 22, grosor 9), boca y = +30.
// Cárgalo DESPUÉS de pjt.js; envuelve faceT, así que cualquier pjT acepta estas caras:
//   decidido, contento, chulo, susto, ahogo, deadpan, rabia, silbar, paz, grito, presion, fija, grunon
// Opciones: look [dx,dy], blink, talk (0–1), brow (color), bigote:true (bigote grande en W), lunar:true (lunar de lágrima en la mejilla).
const CARAS_REF = ['decidido', 'contento', 'chulo', 'susto', 'ahogo', 'deadpan', 'rabia', 'silbar', 'paz', 'grito', 'presion', 'fija', 'grunon'];
function faceRef(f, o, id) {
  const K = TK, BR = o.brow || K, U = 3.75, X = x => 590 + x * U, Y = y => 775 + (y + (o.faceDy ?? 8)) * U, lk = o.look || [0, 0];
  const lx = Math.max(-1, Math.min(1, lk[0] / 26)) * 4, ly = Math.max(-1, Math.min(1, lk[1] / 26)) * 3;
  const fx = v => v.toFixed(1);
  // trazo de pincel: curva cuadrática p0→c→p1 con grosor w·perfil(t); perfil por defecto gordo al centro y afilado en las puntas
  const brush = (p0, c, p1, w, prof = t => .22 + .78 * Math.sin(Math.PI * t), col = K) => {
    const N = 18, L = [], R = [];
    for (let i = 0; i <= N; i++) { const t = i / N, a = 1 - t;
      const x = a * a * p0[0] + 2 * a * t * c[0] + t * t * p1[0], y = a * a * p0[1] + 2 * a * t * c[1] + t * t * p1[1];
      let dx = 2 * a * (c[0] - p0[0]) + 2 * t * (p1[0] - c[0]), dy = 2 * a * (c[1] - p0[1]) + 2 * t * (p1[1] - c[1]); const l = Math.hypot(dx, dy) || 1;
      const hw = w * U * prof(t) / 2, nx = -dy / l * hw, ny = dx / l * hw; L.push([X(x) + nx, Y(y) + ny]); R.push([X(x) - nx, Y(y) - ny]); }
    const P = L.concat(R.reverse()); return `<path d="M${P.map(p => fx(p[0]) + ',' + fx(p[1])).join(' L')}Z" fill="${col}" stroke="${col}" stroke-width="3" stroke-linejoin="round"/>`; };
  const EXs = [-30, 30], ex = s => EXs[s < 0 ? 0 : 1];
  // ceja (hoja gruesa): yIn/yOut = altura del extremo interior/exterior; arch = curvatura (+ hacia arriba)
  const brow = (s, yIn, yOut, w = 9, arch = 3, len = 11, dx = 0) => { const e = ex(s) + dx * s, xi = e - s * len, xo = e + s * len;
    return brush([xi, yIn], [(xi + xo) / 2, (yIn + yOut) / 2 - arch], [xo, yOut], w, t => .45 + .55 * Math.sin(Math.PI * t), BR); };
  // ojo de párpado: línea afilada ancha + pupila ovalada colgando; cut = parte de la pupila tapada (0 = entera, .5 = media)
  const lidEye = (s, cut = .35, tilt = 0, pdx = 0) => { const e = ex(s), yl = -8, py = yl + 11 - 22 * cut + 11 * cut * 0, cx = e + pdx + lx, cid = `${id}R${s < 0 ? 'l' : 'r'}`;
    const ry = 11, cy = yl + ry * (1 - 2 * cut) + ly;
    return `<defs><clipPath id="${cid}"><rect x="${fx(X(e - 20))}" y="${fx(Y(yl))}" width="${fx(40 * U)}" height="${fx(40 * U)}"/></clipPath></defs>`
      + `<g clip-path="url(#${cid})"><ellipse cx="${fx(X(cx))}" cy="${fx(Y(cy + ry * 0))}" rx="${fx(6.6 * U)}" ry="${fx(ry * U)}" fill="${K}"/></g>`
      + brush([e - 13, yl + tilt * s], [e, yl - 1], [e + 13, yl - tilt * s], 5.5, t => .3 + .7 * Math.sin(Math.PI * t)); };
  const ovalEye = (s, rx = 5.5, ry = 8.5, rot = 0) => `<ellipse cx="${fx(X(ex(s) + lx))}" cy="${fx(Y(1 + ly))}" rx="${fx(rx * U)}" ry="${fx(ry * U)}" fill="${K}" transform="rotate(${rot * s},${fx(X(ex(s)))},${fx(Y(1))})"/>`;
  const dash = s => brush([ex(s) - 11, 0], [ex(s), -.5], [ex(s) + 11, 0], 6.5, t => .4 + .6 * Math.sin(Math.PI * t));
  // `> <` en cuña: gordo en los extremos de fuera, afilado en la punta que mira al centro
  const chev = s => { const e = ex(s), tip = [e - s * 9, 1], a = [e + s * 11, -9], b = [e + s * 11, 11];
    return brush(a, [(a[0] + tip[0]) / 2, (a[1] + tip[1]) / 2], tip, 7, t => 1 - .75 * t) + brush(b, [(b[0] + tip[0]) / 2, (b[1] + tip[1]) / 2], tip, 7, t => 1 - .75 * t); };
  const arcUp = s => brush([ex(s) - 12, 3], [ex(s), -15], [ex(s) + 12, 3], 6, t => .35 + .65 * Math.sin(Math.PI * t));
  const arcDown = s => brush([ex(s) - 11, -3], [ex(s), 9], [ex(s) + 11, -3], 5.5, t => .35 + .65 * Math.sin(Math.PI * t));
  const blink = (o.blink || 0) > .5, T = o.talk || 0;
  const eyes = (a, b) => blink ? dash(-1) + dash(1) : a + b;
  const pth = (d, fill = K, sw = 0) => `<path d="${d}" fill="${fill}"${sw ? ` stroke="${K}" stroke-width="${sw}" stroke-linejoin="round"` : ''}/>`;
  const P = (x, y) => `${fx(X(x))},${fx(Y(y))}`;
  // bocas
  const oMouth = (rx = 5, ry = 7, dx = 0, dy = 34) => `<ellipse cx="${fx(X(dx))}" cy="${fx(Y(dy))}" rx="${fx(rx * U)}" ry="${fx(ry * (1 + T * 1.2) * U)}" fill="#2a0c10" stroke="${K}" stroke-width="10"/>`;
  const smirk = () => brush([-7, 31], [4, 35], [13, 26], 4.2, t => .3 + .7 * Math.sin(Math.PI * t));
  const smallSmile = () => brush([-9, 30], [0, 36], [9, 30], 4, t => .3 + .7 * Math.sin(Math.PI * t));
  const frown = (w = 13, h = 9, dy = 34) => brush([-w, dy + h * .5], [0, dy - h * 1.4], [w, dy + h * .5], 6.5, t => .35 + .65 * Math.sin(Math.PI * t));
  const grin = (w = 17, h = 15, dy = 26, tilt = -2) => { const top = `M${P(-w, dy - tilt)} L${P(w, dy + tilt)}`, d = `${top} C${P(w + 1, dy + h)} ${P(-w - 1, dy + h + 1)} ${P(-w, dy - tilt)}Z`, cid = `${id}Rg`;
    return `<defs><clipPath id="${cid}"><path d="${d}"/></clipPath></defs>` + pth(d, '#2a0c10') + `<g clip-path="url(#${cid})"><rect x="${fx(X(-w - 2))}" y="${fx(Y(dy - 4))}" width="${fx((2 * w + 4) * U)}" height="${fx(8 * U)}" fill="#fbfaf2"/>`
      + [-.5, 0, .5].map(k => `<path d="M${P(k * w, dy - 4)} L${P(k * w, dy + 4)}" stroke="${K}" stroke-width="7"/>`).join('') + `<ellipse cx="${fx(X(0))}" cy="${fx(Y(dy + h * .85))}" rx="${fx(w * .55 * U)}" ry="${fx(h * .3 * U)}" fill="#d04a54"/></g>` + pth(d, 'none', 12); };
  const teeth = (w = 14, h = 12, dy = 30) => `<rect x="${fx(X(-w))}" y="${fx(Y(dy - h / 2))}" width="${fx(2 * w * U)}" height="${fx(h * (1 + T * .5) * U)}" rx="${fx(3 * U)}" fill="#fbfaf2" stroke="${K}" stroke-width="12"/>`
      + `<path d="M${P(-w, dy)} L${P(w, dy)} M${P(-w / 3, dy - h / 2)} L${P(-w / 3, dy + h / 2)} M${P(w / 3, dy - h / 2)} L${P(w / 3, dy + h / 2)}" stroke="${K}" stroke-width="7"/>`;
  const talkM = T > .05 ? oMouth(5 + 3 * T, 5) : '';
  let s = '', dust = '';
  switch (f) {
    case 'decidido': s = chev(-1) + chev(1) + brow(-1, -19, -29, 10, 2) + brow(1, -19, -29, 10, 2) + talkM; break;
    case 'contento': s = arcUp(-1) + arcUp(1) + brow(-1, -30, -31, 8, 4) + brow(1, -30, -31, 8, 4) + grin(); break;
    case 'chulo': s = eyes(lidEye(-1, .38, 1), lidEye(1, .3, -1)) + brow(1, -29, -33, 8, 3) + (T > .05 ? talkM : smirk()); break;
    case 'susto': s = (blink ? dash(-1) + dash(1) : [[-1, 22], [1, 25]].map(([sd, r]) => { const cx = ex(sd) + sd * 2;
        return `<circle cx="${fx(X(cx))}" cy="${fx(Y(2))}" r="${fx(r * U)}" fill="#fbfaf2" stroke="${K}" stroke-width="${fx(6 * U)}"/><circle cx="${fx(X(cx - sd * 4 + lx * 1.5))}" cy="${fx(Y(4 + ly * 1.5))}" r="${fx(8.5 * U)}" fill="${K}"/>`; }).join(''))
        + brow(-1, -30, -34, 7, 3) + brow(1, -33, -37, 7, 3) + oMouth(6, 8, 0, 38); break;
    case 'ahogo': dust = o.sinPolvo ? '' : `<defs><clipPath id="${id}Rc"><circle cx="590" cy="775" r="368"/></clipPath></defs><g clip-path="url(#${id}Rc)" opacity=".55"><ellipse cx="560" cy="860" rx="250" ry="170" fill="#8a8690"/><ellipse cx="720" cy="950" rx="170" ry="100" fill="#7a7680"/></g>`;
      s = chev(-1) + chev(1) + brow(-1, -18, -27, 10, 1) + brow(1, -18, -27, 10, 1) + talkM; break;
    case 'deadpan': s = dash(-1) + dash(1) + brow(-1, -19, -20, 9, 0) + brow(1, -19, -20, 9, 0) + (talkM || brush([-7, 33], [0, 32.5], [7, 33], 4.5)); break;
    case 'rabia': s = eyes(ovalEye(-1, 5, 7.5, -20), ovalEye(1, 5, 7.5, -20)) + brow(-1, -10, -27, 12, -1, 13, -3) + brow(1, -10, -27, 12, -1, 13, -3) + teeth(); break;
    case 'silbar': s = eyes(lidEye(-1, .5), lidEye(1, .5)) + brow(-1, -28, -28, 8, 2) + brow(1, -30, -30, 8, 2) + oMouth(4, 5, 7, 33); break;
    case 'paz': s = arcDown(-1) + arcDown(1) + brow(-1, -27, -26, 8, 3) + brow(1, -27, -26, 8, 3) + (talkM || smallSmile()); break;
    case 'grito': s = eyes(ovalEye(-1, 5, 7.5, -15), ovalEye(1, 5, 7.5, -15)) + brow(-1, -11, -28, 12, -1, 13, -3) + brow(1, -11, -28, 12, -1, 13, -3) + grin(19, 26 + T * 6, 22, 0); break;
    case 'presion': s = chev(-1) + chev(1) + brow(-1, -12, -29, 12, -1, 13, -4) + brow(1, -12, -29, 12, -1, 13, -4) + (talkM || frown(7, 5, 34)); break;
    case 'fija': s = eyes(lidEye(-1, .55, 0, 4), lidEye(1, .55, 0, 4)) + brow(-1, -20, -21, 8, 0) + brow(1, -17, -23, 9, -1) + talkM; break;
    case 'grunon': s = eyes(ovalEye(-1, 5, 8, -10), ovalEye(1, 5, 8, -10)) + brow(-1, -15, -26, 11, -1) + brow(1, -15, -26, 11, -1) + (o.bigote ? '' : frown()) ; break;
  }
  if (o.bigote) s += pth(`M${P(0, 19)} C${P(-6, 14)} ${P(-16, 14)} ${P(-24, 22)} C${P(-28, 27)} ${P(-30, 34)} ${P(-24, 37)} C${P(-20, 30)} ${P(-12, 28)} ${P(-4, 31)} L${P(0, 29)} L${P(4, 31)} C${P(12, 28)} ${P(20, 30)} ${P(24, 37)} C${P(30, 34)} ${P(28, 27)} ${P(24, 22)} C${P(16, 14)} ${P(6, 14)} ${P(0, 19)}Z`)
    + (f === 'grunon' ? frown(11, 7, 41) : '');
  if (o.lunar) s += pth(`M${P(-44, 22)} C${P(-41, 26)} ${P(-40, 29)} ${P(-42, 31)} C${P(-44, 33)} ${P(-47, 31)} ${P(-46, 28)} C${P(-45, 26)} ${P(-44, 24)} ${P(-44, 22)}Z`);
  const out = dust + s;
  // pjt dibuja faceT dentro de FT (bigEyes: escala 1,16 y +18 px): se deshace para que las medidas sean las de la cabeza
  return o.bigEyes ? `<g transform="translate(595,900) scale(${(1 / 1.16).toFixed(4)}) translate(-595,-900) translate(0,-18)">${out}</g>` : out;
}
(function () { const prev = faceT; faceT = function (f, o, id) { return CARAS_REF.includes(f) ? faceRef(f, o, id) : prev(f, o, id); }; })();
