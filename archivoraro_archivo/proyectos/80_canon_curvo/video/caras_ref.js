// CARAS «REF» v3 (05-12-2026): copiadas de las referencias de @claudeguyo (ref_piratas_queso.md §9 y ref_cebras.md §1).
// v4 (05-12-2026): medidas de la gorra «C» (cejas largas arqueadas, pupila en D, boca de dientes negra, azul de cielo abajo). Regla: continuidad_facial.md.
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
  const K = TK, BR = o.brow || K, U = 3.75, X = x => 590 + x * U, Y = y => 775 + (y + (o.faceDy ?? 4)) * U, lk = o.look || [0, 0];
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
  const EXs = [-28, 28], ex = s => EXs[s < 0 ? 0 : 1];
  // ceja (hoja gruesa): yIn/yOut = altura del extremo interior/exterior; arch = curvatura (+ hacia arriba)
  const brow = (s, yIn, yOut, w = 8.5, arch = 7, len = 19, dx = 0) => { const e = ex(s) + dx * s, xi = e - s * len, xo = e + s * len;
    return brush([xi, yIn], [(xi + xo) / 2, (yIn + yOut) / 2 - arch], [xo, yOut], w, t => .45 + .55 * Math.sin(Math.PI * t), BR); };
  // ojo de párpado: línea afilada ancha + pupila ovalada colgando; cut = parte de la pupila tapada (0 = entera, .5 = media)
  const lidEye = (s, cut = .35, tilt = 0, pdx = 0) => { const e = ex(s), yl = -8, py = yl + 11 - 22 * cut + 11 * cut * 0, cx = e + pdx + lx, cid = `${id}R${s < 0 ? 'l' : 'r'}`;
    const ry = 11, cy = yl + ry * (1 - 2 * cut) + ly;
    return `<defs><clipPath id="${cid}"><rect x="${fx(X(e - 20))}" y="${fx(Y(yl))}" width="${fx(40 * U)}" height="${fx(40 * U)}"/></clipPath></defs>`
      + `<g clip-path="url(#${cid})"><ellipse cx="${fx(X(cx))}" cy="${fx(Y(cy + ry * 0))}" rx="${fx(9 * U)}" ry="${fx(ry * U)}" fill="${K}"/></g>`
      + brush([e - 16, yl + tilt * s], [e, yl - 1], [e + 16, yl - tilt * s], 6.5, t => .3 + .7 * Math.sin(Math.PI * t)); };
  const angryEye = s => { const e = ex(s), cid = `${id}Ra${s < 0 ? 'l' : 'r'}`, yi = -5, yo = -12;
    return `<defs><clipPath id="${cid}"><path d="M${P(e - 20, s < 0 ? yo : yi)} L${P(e + 20, s < 0 ? yi : yo)} L${P(e + 20, 30)} L${P(e - 20, 30)}Z"/></clipPath></defs><g clip-path="url(#${cid})"><ellipse cx="${fx(X(e + lx))}" cy="${fx(Y(1 + ly))}" rx="${fx(8.5 * U)}" ry="${fx(10.5 * U)}" fill="${K}"/></g>`
      + brush([e - s * 16, yo + .5], [e, (yi + yo) / 2], [e + s * 9, yi + 1], 5.5, t => .9 - .6 * t); };
  const ovalEye = (s, rx = 5.5, ry = 8.5, rot = 0) => `<ellipse cx="${fx(X(ex(s) + lx))}" cy="${fx(Y(1 + ly))}" rx="${fx(rx * U)}" ry="${fx(ry * U)}" fill="${K}" transform="rotate(${rot * s},${fx(X(ex(s)))},${fx(Y(1))})"/>`;
  const dash = s => brush([ex(s) - 14, 0], [ex(s), -2], [ex(s) + 14, 0], 7.5, t => .4 + .6 * Math.sin(Math.PI * t));
  // `> <` en cuña: gordo en los extremos de fuera, afilado en la punta que mira al centro
  const chev = s => { const e = ex(s), tip = [e - s * 11, 1], a = [e + s * 13, -10], b = [e + s * 13, 12];
    return brush(a, [(a[0] + tip[0]) / 2, (a[1] + tip[1]) / 2], tip, 8, t => 1 - .7 * t) + brush(b, [(b[0] + tip[0]) / 2, (b[1] + tip[1]) / 2], tip, 8, t => 1 - .7 * t); };
  const arcUp = s => brush([ex(s) - 14, 4], [ex(s), -17], [ex(s) + 14, 4], 7, t => .35 + .65 * Math.sin(Math.PI * t));
  const arcDown = s => brush([ex(s) - 13, -3], [ex(s), 10], [ex(s) + 13, -3], 6.5, t => .35 + .65 * Math.sin(Math.PI * t));
  const blink = (o.blink || 0) > .5, T = o.talk || 0;
  const eyes = (a, b) => blink ? dash(-1) + dash(1) : a + b;
  const pth = (d, fill = K, sw = 0) => `<path d="${d}" fill="${fill}"${sw ? ` stroke="${K}" stroke-width="${sw}" stroke-linejoin="round"` : ''}/>`;
  const P = (x, y) => `${fx(X(x))},${fx(Y(y))}`;
  // bocas
  const oMouth = (rx = 5, ry = 7, dx = 0, dy = 34) => `<ellipse cx="${fx(X(dx))}" cy="${fx(Y(dy))}" rx="${fx(rx * U)}" ry="${fx(ry * (1 + T * 1.2) * U)}" fill="${K}"/>`;
  const smirk = () => brush([-7, 31], [4, 35], [13, 26], 4.2, t => .3 + .7 * Math.sin(Math.PI * t));
  const smallSmile = () => brush([-9, 30], [0, 36], [9, 30], 4, t => .3 + .7 * Math.sin(Math.PI * t));
  const frown = (w = 13, h = 9, dy = 34) => brush([-w, dy + h * .5], [0, dy - h * 1.4], [w, dy + h * .5], 6.5, t => .35 + .65 * Math.sin(Math.PI * t));
  const grin = (w = 17, h = 15, dy = 26, tilt = -2) => { const top = `M${P(-w, dy - tilt)} L${P(w, dy + tilt)}`, d = `${top} C${P(w + 1, dy + h)} ${P(-w - 1, dy + h + 1)} ${P(-w, dy - tilt)}Z`, cid = `${id}Rg`;
    return `<defs><clipPath id="${cid}"><path d="${d}"/></clipPath></defs>` + pth(d, '#2a0c10') + `<g clip-path="url(#${cid})"><rect x="${fx(X(-w - 2))}" y="${fx(Y(dy - 4))}" width="${fx((2 * w + 4) * U)}" height="${fx(8 * U)}" fill="#fbfaf2"/>`
      + [-.5, 0, .5].map(k => `<path d="M${P(k * w, dy - 4)} L${P(k * w, dy + 4)}" stroke="${K}" stroke-width="7"/>`).join('') + `<ellipse cx="${fx(X(0))}" cy="${fx(Y(dy + h * .85))}" rx="${fx(w * .55 * U)}" ry="${fx(h * .3 * U)}" fill="#d04a54"/></g>` + pth(d, 'none', 12); };
  const teeth = (w = 15, h = 20, dy = 31) => { const x0 = -w, y0 = dy - h / 2, n = 4, tw = 2 * w / n; let t = '';
    for (const [ya, yb] of [[y0 + 2.2, dy - .8], [dy + .8, y0 + h * (1 + T * .4) - 2.2]]) for (let i = 0; i < n; i++) t += `<rect x="${fx(X(x0 + i * tw + 1))}" y="${fx(Y(ya))}" width="${fx((tw - 2) * U)}" height="${fx((yb - ya) * U)}" rx="${fx(1.2 * U)}" fill="#fbfaf2"/>`;
    return `<rect x="${fx(X(x0 - 2))}" y="${fx(Y(y0))}" width="${fx((2 * w + 4) * U)}" height="${fx(h * (1 + T * .4) * U)}" rx="${fx(6 * U)}" fill="${K}"/>` + t; };
  const talkM = T > .05 ? oMouth(5 + 3 * T, 5) : '';
  let s = '', dust = '';
  switch (f) {
    case 'decidido': s = chev(-1) + chev(1) + brow(-1, -22, -38, 10, 3, 17) + brow(1, -22, -38, 10, 3, 17) + talkM; break;
    case 'contento': s = arcUp(-1) + arcUp(1) + brow(-1, -36, -34, 8.5, 8) + brow(1, -36, -34, 8.5, 8) + grin(); break;
    case 'chulo': s = eyes(lidEye(-1, .38, 1), lidEye(1, .3, -1)) + brow(-1, -32, -31, 8, 6) + brow(1, -37, -36, 8, 8) + (T > .05 ? talkM : smirk()); break;
    case 'susto': s = (blink ? dash(-1) + dash(1) : [[-1, 22], [1, 25]].map(([sd, r]) => { const cx = ex(sd) + sd * 2;
        return `<circle cx="${fx(X(cx))}" cy="${fx(Y(2))}" r="${fx(r * U)}" fill="#fbfaf2" stroke="${K}" stroke-width="${fx(6 * U)}"/><circle cx="${fx(X(cx - sd * 4 + lx * 1.5))}" cy="${fx(Y(4 + ly * 1.5))}" r="${fx(8.5 * U)}" fill="${K}"/>`; }).join(''))
        + brow(-1, -40, -42, 8, 7) + brow(1, -44, -46, 8, 7) + oMouth(6, 8, 0, 38); break;
    case 'ahogo': dust = o.sinPolvo ? '' : `<defs><clipPath id="${id}Rc"><circle cx="590" cy="775" r="368"/></clipPath></defs><g clip-path="url(#${id}Rc)" opacity=".55"><ellipse cx="560" cy="860" rx="250" ry="170" fill="#8a8690"/><ellipse cx="720" cy="950" rx="170" ry="100" fill="#7a7680"/></g>`;
      s = chev(-1) + chev(1) + brow(-1, -22, -38, 10, 3, 17) + brow(1, -22, -38, 10, 3, 17) + talkM; break;
    case 'deadpan': s = dash(-1) + dash(1) + brow(-1, -27, -27, 9, 2) + brow(1, -27, -27, 9, 2) + (talkM || brush([-7, 33], [0, 32.5], [7, 33], 4.5)); break;
    case 'rabia': s = eyes(angryEye(-1), angryEye(1)) + brow(-1, -19, -38, 9.5, 5, 16, -2) + brow(1, -19, -38, 9.5, 5, 16, -2) + teeth(); break;
    case 'silbar': s = eyes(lidEye(-1, .5), lidEye(1, .5)) + brow(-1, -33, -32, 8.5, 7) + brow(1, -35, -34, 8.5, 7) + oMouth(4, 5, 7, 33); break;
    case 'paz': s = brush([ex(-1) - 14, -4], [ex(-1), -1], [ex(-1) + 14, 3], 7.5, t => .5 + .5 * Math.sin(Math.PI * t)) + brush([ex(1) - 14, 3], [ex(1), -1], [ex(1) + 14, -4], 7.5, t => .5 + .5 * Math.sin(Math.PI * t)) + brow(-1, -34, -32, 8.5, 8) + brow(1, -34, -32, 8.5, 8) + (talkM || smallSmile()); break;
    case 'grito': s = eyes(angryEye(-1), angryEye(1)) + brow(-1, -19, -38, 9.5, 5, 16, -2) + brow(1, -19, -38, 9.5, 5, 16, -2) + grin(19, 26 + T * 6, 22, 0); break;
    case 'presion': s = chev(-1) + chev(1) + brow(-1, -16, -36, 10.5, 4, 17, -4) + brow(1, -16, -36, 10.5, 4, 17, -4) + (talkM || frown(7, 5, 34)); break;
    case 'fija': s = eyes(lidEye(-1, .55, 0, 4), lidEye(1, .55, 0, 4)) + brow(-1, -27, -27, 8.5, 3) + brow(1, -22, -30, 9, 2) + talkM; break;
    case 'grunon': s = eyes(ovalEye(-1, 5, 8, -10), ovalEye(1, 5, 8, -10)) + brow(-1, -19, -36, 10, 4, 16, -2) + brow(1, -19, -36, 10, 4, 16, -2) + (o.bigote ? '' : frown()) ; break;
  }
  if (o.bigote) s += pth(`M${P(0, 19)} C${P(-6, 14)} ${P(-16, 14)} ${P(-24, 22)} C${P(-28, 27)} ${P(-30, 34)} ${P(-24, 37)} C${P(-20, 30)} ${P(-12, 28)} ${P(-4, 31)} L${P(0, 29)} L${P(4, 31)} C${P(12, 28)} ${P(20, 30)} ${P(24, 37)} C${P(30, 34)} ${P(28, 27)} ${P(24, 22)} C${P(16, 14)} ${P(6, 14)} ${P(0, 19)}Z`)
    + (f === 'grunon' ? frown(11, 7, 41) : '');
  if (o.lunar) s += pth(`M${P(-44, 22)} C${P(-41, 26)} ${P(-40, 29)} ${P(-42, 31)} C${P(-44, 33)} ${P(-47, 31)} ${P(-46, 28)} C${P(-45, 26)} ${P(-44, 24)} ${P(-44, 22)}Z`);
  const sky = o.cieloCara === false ? '' : `<defs><linearGradient id="${id}Rsk" x1="0" y1="0" x2="0" y2="1"><stop offset=".48" stop-color="#bfe6f6" stop-opacity="0"/><stop offset=".72" stop-color="#b4e0f4" stop-opacity=".85"/><stop offset="1" stop-color="#9fd4ee" stop-opacity=".95"/></linearGradient></defs><g clip-path="url(#${id}Hc)"><rect x="200" y="400" width="800" height="760" fill="url(#${id}Rsk)"/></g>`;
  // rasgos un 30 % más grandes alrededor del centro de la cara (medido sobre el «rabia» de la referencia)
  const KS = o.refScale ?? 1.3, cyF = Y(12), feat = `<g transform="translate(590,${fx(cyF)}) scale(${KS}) translate(-590,${fx(-cyF)})">${s}</g>`;
  if (!o.bigEyes) return sky + dust + feat;
  // pjt dibuja faceT dentro de FT (bigEyes: desplazamiento con la mirada, escala 1,16 y +18 px): se deshace para el cielo y el polvo
  const fdx = Math.max(-60, Math.min(60, lk[0] * 2.4));
  return `<g transform="translate(595,900) scale(${(1 / 1.16).toFixed(4)}) translate(-595,-900) translate(${fx(-fdx)},-18)">${sky}${dust}<g transform="translate(${fx(fdx * .7)},0)">${feat}</g></g>`;
}
(function () { const prev = faceT; faceT = function (f, o, id) { return CARAS_REF.includes(f) ? faceRef(f, o, id) : prev(f, o, id); }; })();
