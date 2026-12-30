// Personajes propios con EXACTAMENTE el mismo acabado que el tendero (tendero2d.js): mismo cuerpo, cabeza, contorno, sombras,
// cejas gruesas en bloque, ojos de párpado con media pupila, sombrero 3D sombreado. Requiere tendero2d.js (TD_BODY, TD_CROWN, TD_BRIM).
const TK = '#0e0c10';   // 01-12-2026: contorno negro (el usuario, referencia del cañón curvo)
// contorno exterior de la silueta: más grueso abajo a la derecha, borde suave (como la referencia)
// CONTORNO SEGÚN EL PLANO (el usuario, 05-12-2026, ref. de los piratas): el grosor es casi constante EN PANTALLA, así que en primer plano
// se ve finísimo y en plano general más gordo; con poca luz casi desaparece. window.OLK = factor que aplica pj() (1 = como antes).
const OLK = () => window.OLK ?? 1;
function olFix(svg, f, col) {   // escala el grosor de todos los trazos de contorno (color TK) y, si se pide, los aclara (escenas oscuras)
  if (f === 1 && !col) return svg;
  return svg.replace(/<[^<>]*stroke="#0e0c10"[^<>]*>/g, tag => { tag = tag.replace(/stroke-width="([\d.]+)"/, (m, w) => `stroke-width="${Math.max(1.2, +w * f).toFixed(1)}"`); return col ? tag.replace('stroke="#0e0c10"', `stroke="${col}"`) : tag; });
}
function pjOutline(id, svg) {
  const k = OLK();
  return `<defs><filter id="${id}OL" x="-8%" y="-8%" width="116%" height="116%" color-interpolation-filters="sRGB">
    <feMorphology in="SourceAlpha" operator="dilate" radius="${(10 * k).toFixed(1)}" result="d1"/><feOffset in="d1" dx="${(3 * k).toFixed(1)}" dy="${(5 * k).toFixed(1)}" result="o1"/>
    <feMorphology in="SourceAlpha" operator="dilate" radius="${(7 * k).toFixed(1)}" result="d2"/><feMerge result="m"><feMergeNode in="o1"/><feMergeNode in="d2"/></feMerge>
    <feComponentTransfer in="m" result="mk"><feFuncA type="linear" slope="3"/></feComponentTransfer>
    <feFlood flood-color="#050507"/><feComposite in2="mk" operator="in" result="ol"/><feGaussianBlur in="ol" stdDeviation=".9" result="olb"/>
    <feMerge><feMergeNode in="olb"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><g filter="url(#${id}OL)">${svg}</g>`;
}
function pjT(o) {
  const id = o.id, f = o.face || 'serio', K = TK, c = o.top; // c = [luz, medio, sombra, borde, brillo, filo]
  let s = `<defs>
  <radialGradient id="${id}H" cx=".46" cy=".36" r=".66">${((o.rage && f === 'enfadado') ? ['#a86ad8', '#9a58cc', '#8a48bc', '#6e34a0'] : (o.skin || ['#fdf4d8', '#f5e4bc', '#ecd0b0', '#d8b49c'])).map((c, i) => `<stop offset="${[0, .45, .8, 1][i]}" stop-color="${c}"/>`).join('')}</radialGradient>
  <radialGradient id="${id}B" cx=".28" cy=".3" r=".95"><stop offset="0" stop-color="${c[0]}"/><stop offset=".35" stop-color="${c[1]}"/><stop offset=".7" stop-color="${c[2]}"/><stop offset="1" stop-color="${c[3]}"/></radialGradient>
  <radialGradient id="${id}Hat" cx=".28" cy=".25" r=".95"><stop offset="0" stop-color="${o.hatC[0]}"/><stop offset=".4" stop-color="${o.hatC[1]}"/><stop offset=".75" stop-color="${o.hatC[2]}"/><stop offset="1" stop-color="${o.hatC[3]}"/></radialGradient>
  <linearGradient id="${id}Tri" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fbf4e8"/><stop offset=".55" stop-color="#f2e9dc"/><stop offset="1" stop-color="#cfc6ba"/></linearGradient>
  <radialGradient id="${id}Btn" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#dcb44a"/><stop offset="1" stop-color="#b08a2a"/></radialGradient>
  <filter id="${id}So" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="22"/></filter>
  <filter id="${id}S2" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="9"/></filter>
  <filter id="${id}S1"><feGaussianBlur stdDeviation="2.5"/></filter>
  <clipPath id="${id}Bc"><path d="${o.bodyPath || TD_BODY}"/></clipPath><clipPath id="${id}Hc"><circle cx="590" cy="775" r="375"/></clipPath>
 </defs>`;
  const BP = o.bodyPath || TD_BODY;
  // intensidad de sombra (06-12-2026): 1 = la de siempre; 0,4 = la de la referencia @claudeguyo (sombras suaves)
  const SK = o.sombraK ?? (window.PJ_SOMBRA ?? 1);
  if (o.back) s += o.back(id);
  // piernas un 30 % más largas (pedido del usuario 24-11-2026): el cuerpo y la cabeza suben LEG px y los pies se quedan en el suelo (y = 2100)
  const LEG = o.legX ?? (window.PJ_LEG ?? 380), upLeg = d => d.replace(/(-?\d+(?:\.\d+)?),(-?\d+(?:\.\d+)?)/g, (m, x, y) => +y >= 2090 ? m : `${x},${+y - LEG}`);
  const W8 = o.walk, wph = W8 ? W8.ph : 0, wa = W8 ? (W8.amp ?? 1) : 0;
  const liftL = wa * 70 * Math.max(0, Math.sin(wph)), liftR = wa * 70 * Math.max(0, -Math.sin(wph));
  const BOB = -wa * 26 * Math.abs(Math.sin(wph)), SWAY = wa * 2.2 * Math.sin(wph);
  const walkLegs = d => { let n = 0; return d.replace(/(-?\d+(?:\.\d+)?),(-?\d+(?:\.\d+)?)/g, (m, x, y) => { const isFoot = +y >= 2090; const leg = Math.floor(n / 2); n++; if (!isFoot) return `${x},${(+y + BOB).toFixed(1)}`; const lf = leg === 0 ? liftL : liftR; return `${(+x + (leg === 0 ? 1 : -1) * lf * .15).toFixed(1)},${(+y - lf).toFixed(1)}`; }); };
  // PIERNAS ARTICULADAS (06-12-2026, tras la escena del queso «todo rígido»): o.legIK = {hip:[dx,dy] (la cadera/cuerpo baja o se mueve; dy>0 = agacharse),
  // L:[dx,dy], R:[dx,dy] (pie respecto a su sitio de reposo; dy<0 = levantarlo), rotL/rotR (giro del zapato), knee:'out'|'L'|'R' (hacia dónde dobla la rodilla)}.
  // Cada pierna es IK de dos huesos (muslo + espinilla) dibujada como manguera curva que pasa por la rodilla. El cuerpo sigue a la cadera y al lean.
  const IK = o.legs === null ? null : o.legIK, HX = IK && IK.hip ? IK.hip[0] : 0, HY = IK && IK.hip ? IK.hip[1] : 0;
  // 25-12-2026 («animaciones realistas, no tan robóticas»): IK.comba = grados que el tronco se CURVA hacia un lado (base casi quieta, hombros desplazados, cabeza sin deformar); kneeL / kneeR = rodilla de cada pierna por separado.
  const CB = IK && IK.comba ? Math.tan(IK.comba * Math.PI / 180) : 0;
  let legPath = o.legs === null ? '' : (W8 && !IK ? walkLegs : (d => d))(upLeg(o.legs || 'M478,1880 L470,2100 M712,1880 L722,2100'));
  let ikFeet = null;
  if (IK) { const n = legPath.match(/-?\d+(?:\.\d+)?/g).map(Number), A = ((SWAY + (o.lean || 0)) * Math.PI) / 180;
    const bodyPt = (x, y) => { const yl = y + LEG, dy = yl - 2000, dx = x - 595 - CB * dy; return [595 + dx * Math.cos(A) - dy * Math.sin(A) + HX, 2000 + dx * Math.sin(A) + dy * Math.cos(A) - LEG + BOB + HY]; };
    const legs = [[n[0], n[1], n[2], n[3], IK.L || [0, 0], -1], [n[4], n[5], n[6], n[7], IK.R || [0, 0], 1]].map(([hx, hy, fx, fy, d, sd]) => {
      const H = bodyPt(hx, hy), Fp = [fx + d[0], fy + d[1]], seg = Math.hypot(fx - hx, fy - hy) / 2 * 1.02, dd = Math.hypot(Fp[0] - H[0], Fp[1] - H[1]) || 1;
      const ks = IK.knee === 'L' ? -1 : IK.knee === 'R' ? 1 : sd, ux = (Fp[0] - H[0]) / dd, uy = (Fp[1] - H[1]) / dd, hgt = (dd < 2 * seg ? Math.sqrt(seg * seg - dd * dd / 4) : 0) * ((sd < 0 ? IK.kneeL : IK.kneeR) ?? IK.kneeOut ?? 1);   // kneeOut < 1: rodilla hacia delante (escorzo), no abierta en O
      let px = -uy, py = ux; if (px * ks < 0) { px = -px; py = -py; }
      const mx = (H[0] + Fp[0]) / 2, my = (H[1] + Fp[1]) / 2, kx = mx + px * hgt, ky = my + py * hgt, cx = 2 * kx - mx, cy = 2 * ky - my;
      return { d: `M${H[0].toFixed(1)},${H[1].toFixed(1)} Q${cx.toFixed(1)},${cy.toFixed(1)} ${Fp[0].toFixed(1)},${Fp[1].toFixed(1)}`, F: Fp }; });
    legPath = legs.map(l => l.d).join(' '); ikFeet = legs.map(l => l.F); }
  const feet = ikFeet || (legPath ? (() => { const n = legPath.match(/-?\d+(?:\.\d+)?/g).map(Number); return [[n[2], n[3]], [n[6], n[7]]]; })() : []);
  const shoeR = i => IK ? ((i ? IK.rotR : IK.rotL) || 0) : 0;
  // o.boots (13-12-2026, el usuario: «cópiales las botas al del erizo y el tanque»): botas altas negras de caña (2,5 veces el ancho de la pierna) siguiendo la espinilla
  const legSegs = legPath ? legPath.split('M').filter(q => q.trim()).map(q => q.match(/-?\d+(?:\.\d+)?/g).map(Number)) : [];
  const bootSvg = (x, y, i) => { const g = legSegs[i] || [x, y - 200, x, y], px = g[g.length - 4], py = g[g.length - 3], L = Math.hypot(x - px, y - py) || 1, ux = (x - px) / L, uy = (y - py) / L;
    const segLen = Math.hypot(x - g[0], y - g[1]), hb = Math.min(250, Math.max(90, segLen * .4)), tx = x - ux * hb, ty = y - uy * hb, sd = i ? 1 : -1;
    return `<path d="M${tx.toFixed(1)},${ty.toFixed(1)} L${x.toFixed(1)},${(y - 14).toFixed(1)}" stroke="${TK}" stroke-width="92" stroke-linecap="round"/><path d="M${tx.toFixed(1)},${ty.toFixed(1)} L${x.toFixed(1)},${(y - 14).toFixed(1)}" stroke="#1c1616" stroke-width="76" stroke-linecap="round"/>
     <g transform="translate(${x},${y - 6}) rotate(${shoeR(i).toFixed(1)})"><ellipse cx="${sd * 12}" cy="0" rx="58" ry="28" fill="#1c1616" stroke="${TK}" stroke-width="7"/><path d="M${sd * 12 - 50},14 Q${sd * 12},26 ${sd * 12 + 52},14" stroke="#0a0606" stroke-width="7" fill="none" opacity=".6"/></g>
     <path d="M${(tx - uy * 18 - ux * -10).toFixed(1)},${(ty + 14).toFixed(1)} L${(x - uy * 18 - 10).toFixed(1)},${(y - 40).toFixed(1)}" stroke="#4a4040" stroke-width="7" stroke-linecap="round" opacity=".55"/>`; };
  const shoeC = o.shoeC || '#241616', shoes = (o.under && !IK) ? '' : o.boots ? feet.map(([x, y], i) => bootSvg(x, y, i)).join('') : feet.map(([x, y], i) => `<g transform="translate(${x},${y - 6}) rotate(${shoeR(i).toFixed(1)})"><ellipse cx="0" cy="0" rx="54" ry="25" fill="${shoeC}" stroke="${TK}" stroke-width="7"/><path d="M-34,-10 Q0,-22 30,-10" stroke="#fff" stroke-width="6" fill="none" opacity=".35" stroke-linecap="round"/><path d="M-50,14 Q0,26 52,14" stroke="#0a0606" stroke-width="7" fill="none" opacity=".6"/></g>`).join('');
  const legsSvg = o.legs === null ? '' : `<path d="${legPath}" fill="none" stroke="#261717" stroke-width="30" stroke-linecap="round"/>` + shoes;
  const underSvg = o.under ? o.under(id) : '';   // calcetines/zapatos: van con las piernas (pies en el suelo)
  const moveArm = (path, hand, d) => { if (!d) return [path, hand]; const n = path.match(/-?\d+(?:\.\d+)?/g).map(Number); n[2] += d[0] * .15; n[3] += d[1] * .15; n[4] += d[0] * .6; n[5] += d[1] * .6; n[6] += d[0]; n[7] += d[1];
    return [`M${n[0]},${n[1]} C${n[2]},${n[3]} ${n[4]},${n[5]} ${n[6]},${n[7]}`, [hand[0] + d[0], hand[1] + d[1]]]; };
  const AA = o.armA || {};
  const [armL, handL] = moveArm(o.armL || 'M305,1260 C250,1400 215,1600 205,1760', o.handL || [205, 1770], AA.L);
  const [armR, handR] = moveArm(o.armR || 'M888,1270 C930,1420 965,1600 985,1745', o.handR || [985, 1755], AA.R);
  const hand = ([x, y]) => '<g data-hand="1">' + (o.gloves ? `<circle cx="${x}" cy="${y}" r="46" fill="${o.gloves}" stroke="${TK}" stroke-width="12"/><path d="M${x - 26},${y - 14} A30,30 0 0 1 ${x + 6},${y - 30}" stroke="#fff" stroke-width="8" fill="none" opacity=".8" stroke-linecap="round"/><path d="M${x - 20},${y + 30} L${x + 20},${y + 30}" stroke="#b8b2a8" stroke-width="6"/>` : `<circle cx="${x}" cy="${y}" r="44" fill="#261717"/><circle cx="${x - 14}" cy="${y - 16}" r="12" fill="#5a4440" opacity=".45" filter="url(#${id}S1)"/>`) + '</g>';
  let armsFront = '';
  if (o.arms && window.ACT) { const sL = ACT.shoulder(o.armL, [305, 1260]), sR = ACT.shoulder(o.armR, [888, 1270]), dflt = (sh, sd) => ({ h: [sh[0] + sd * 10, sh[1] + 470], hand: 'fist', out: 'out' });
    const A = { L: o.arms.L || dflt(sL, -1), R: o.arms.R || dflt(sR, 1) }, ao = { armW: o.armW, gloves: o.gloves, sleeve: o.sleeve };
    ['L', 'R'].forEach(sd => { const g = ACT.drawArm(sd === 'L' ? sL : sR, A[sd], ao); if (A[sd].front) armsFront += g; else s += g; }); }
  else s += `<path d="${armL}" stroke="#261717" stroke-width="${o.armW || 26}" fill="none" stroke-linecap="round"/>${hand(handL)}<path d="${armR}" stroke="#261717" stroke-width="${o.armW || 26}" fill="none" stroke-linecap="round"/>${hand(handR)}`;
  const shadowSvg = o.shadow === false ? '' : `<ellipse cx="${o.shadowX || 595}" cy="${o.shadowY || 2096}" rx="${o.shadowW || 300}" ry="40" fill="#140a06" opacity=".45" filter="url(#${id}So)"/>`;
  const defsEnd = s.indexOf('</defs>') + 7, limbs = s.slice(defsEnd); s = s.slice(0, defsEnd); // patas y brazos fuera del contorno grueso (siguen finos)
  // cuerpo: igual que el tendero (luz a la izquierda, sombra interior derecha/abajo, sombra de la cabeza)
  s += `<path d="${BP}" fill="url(#${id}B)"/><g clip-path="url(#${id}Bc)">
    <path d="${BP}" fill="none" stroke="${c[4]}" stroke-width="60" opacity=".45" filter="url(#${id}S2)" transform="translate(30,6)"/>
    <path d="${BP}" fill="none" stroke="${c[5]}" stroke-width="10" opacity=".45" filter="url(#${id}S1)" transform="translate(12,2)"/>
    <path d="${BP}" fill="none" stroke="#08060a" stroke-width="110" opacity="${(.55 * SK).toFixed(3)}" filter="url(#${id}So)" transform="translate(-50,-20)"/>
    <path d="${BP}" fill="none" stroke="${c[5]}" stroke-width="40" opacity=".3" filter="url(#${id}S2)" transform="translate(22,10)"/>
    <ellipse cx="600" cy="1100" rx="400" ry="100" fill="#08060a" opacity="${(.85 * SK).toFixed(3)}" filter="url(#${id}So)"/>
    <ellipse cx="470" cy="1300" rx="70" ry="150" fill="#ffffff" opacity=".13" filter="url(#${id}So)" transform="rotate(12,470,1300)"/>
    ${o.bodyIn ? o.bodyIn(id) : ''}
  </g><path d="${BP}" fill="none" stroke="${K}" stroke-width="22" stroke-linejoin="round"/>
  <path d="${o.bodyEdge || 'M908,1420 C918,1650 900,1840 600,1900'}" stroke="${K}" stroke-width="16" fill="none" stroke-linecap="round"/>`;
  if (o.front) s += o.front(id);
  const HD = o.head || null; if (HD && CB) { const a = HD[2] * Math.PI / 180, c = Math.cos(a), n = Math.sin(a), C2 = c * CB - n, D2 = n * CB + c;   // giro de la cabeza + deshacer la curva del tronco, en una sola matriz corta (pj_v2 busca este grupo a menos de 120 letras del círculo de la cabeza)
    s += `<g transform="matrix(${[c, n, C2, D2, HD[0] + 590 - c * 590 - C2 * 1160, HD[1] + 1160 - n * 590 - D2 * 1160].map(q => +q.toFixed(4)).join()})" data-cab="1">`; }
  else if (HD) s += `<g transform="translate(${HD[0].toFixed(1)},${HD[1].toFixed(1)}) rotate(${HD[2].toFixed(2)},590,1160)">`;
  // cabeza (idéntica al tendero)
  s += `<circle cx="590" cy="775" r="375" fill="url(#${id}H)"/><g clip-path="url(#${id}Hc)">
    <circle cx="560" cy="700" r="375" fill="none" stroke="#c89c8c" stroke-width="90" opacity="${(.35 * SK).toFixed(3)}" filter="url(#${id}So)" transform="translate(70,90)"/>
    <path d="M232,640 C214,780 236,940 330,1060" stroke="#e8eef2" stroke-width="16" fill="none" opacity=".9" stroke-linecap="round" filter="url(#${id}S1)"/>
    ${o.bald ? '' : '<ellipse cx="590" cy="600" rx="330" ry="40" fill="#5a3a28" opacity=".35" filter="url(#' + id + 'So)"/>'}
    ${o.headIn ? o.headIn(id) : ''}
  </g><circle cx="590" cy="775" r="375" fill="none" stroke="${K}" stroke-width="20"/>
  <path d="M940,620 A375,375 0 0 1 440,1118" stroke="${K}" stroke-width="10" fill="none" transform="translate(3,5)" stroke-linecap="round"/>
  <path d="M955,820 A375,375 0 0 1 560,1148" stroke="${K}" stroke-width="12" fill="none" transform="translate(5,8)" stroke-linecap="round"/>
  <path d="M300,520 A375,375 0 0 1 560,402" stroke="#4a3a36" stroke-width="5" fill="none" opacity=".5" transform="translate(4,4)"/>`;
  { const lk = o.look || [0, 0], fdx = o.bigEyes ? Math.max(-60, Math.min(60, lk[0] * 2.4)) : 0, FT = o.bigEyes ? `translate(${fdx.toFixed(1)},18) translate(595,900) scale(1.16) translate(-595,-900)` : '';
    s += `<g transform="${FT}">` + faceT(f, o, id) + (o.faceTop ? o.faceTop(id, f) : '') + '</g>'; }
  if (o.hat) s += o.hat(id);
  if (HD) s += '</g>';
  const defs0 = s.slice(0, s.indexOf('</defs>') + 7), body0 = s.slice(s.indexOf('</defs>') + 7);
  const SQ = o.squash || 0, JP = o.jump || 0, shK = Math.max(.4, 1 - JP / 900);
  const shadowJ = JP ? `<g transform="translate(595,2096) scale(${shK.toFixed(3)}) translate(-595,-2096)">${shadowSvg}</g>` : shadowSvg;
  const comba = q => CB ? `<g data-cb="${CB.toFixed(5)}" transform="translate(595,2000) matrix(1,0,${(-CB).toFixed(5)},1,0,0) translate(-595,-2000)">${q}</g>` : q;
  return shadowJ + `<g transform="translate(0,${(-JP).toFixed(1)}) translate(595,2100) scale(${(1 + SQ * .6).toFixed(4)},${(1 - SQ).toFixed(4)}) translate(-595,-2100)">` + legsSvg + (W8 || IK ? '' : underSvg) + `<g transform="translate(${HX.toFixed(1)},${(-LEG + BOB + HY).toFixed(1)}) rotate(${(SWAY + (o.lean || 0)).toFixed(2)},595,2000) translate(595,2000) scale(1,${(1 + (o.breath || 0)).toFixed(4)}) translate(-595,-2000)">${comba(limbs)}${pjOutline(id, defs0 + comba(body0))}${comba(armsFront)}</g></g>`;
}

// cara con el mismo dibujo que el tendero: cejas en bloque, ojos de párpado + media pupila; boca rellena con contorno si no hay bigote
// ---------- CARA GRANDE (estilo de la referencia del 80): ojos blancos enormes casi pegados con pupila negra grande que mira,
// cejas cortas gruesas y bocas anchas: sonrisa en media luna negra, risa con rejilla de dientes, grito con lengua ----------
// trazo a mano alzada (referencia: ojos irregulares, «con vida propia»): contorno que tiembla 8 veces por segundo
function wobP(cx, cy, rx, ry, seed, amp = .045, n = 12) {
  const h = k => { const x = Math.sin(seed * 12.9898 + k * 78.233) * 43758.5453; return x - Math.floor(x); }, P = [];
  const f1 = h(1) * 6.3, f2 = h(2) * 6.3, f3 = h(3) * 6.3; n = 16; for (let i = 0; i < n; i++) { const a = i / n * 2 * Math.PI, f = 1 + amp * (Math.sin(2 * a + f1) * .55 + Math.sin(3 * a + f2) * .35 + Math.sin(a + f3) * .25); P.push([cx + Math.cos(a) * rx * f, cy + Math.sin(a) * ry * f]); }
  let d = `M${P[0][0].toFixed(1)},${P[0][1].toFixed(1)}`;
  for (let i = 0; i < n; i++) { const p0 = P[(i - 1 + n) % n], p1 = P[i], p2 = P[(i + 1) % n], p3 = P[(i + 2) % n];
    d += ` C${(p1[0] + (p2[0] - p0[0]) / 6).toFixed(1)},${(p1[1] + (p2[1] - p0[1]) / 6).toFixed(1)} ${(p2[0] - (p3[0] - p1[0]) / 6).toFixed(1)},${(p2[1] - (p3[1] - p1[1]) / 6).toFixed(1)} ${p2[0].toFixed(1)},${p2[1].toFixed(1)}`; }
  return d + 'Z'; }
function faceBig(f, o, id) {
  // CARA GRANDE v1 (la que eligió el usuario el 01-12-2026): ojos blancos enormes redondos con pupila negra grande que mira y brillo,
  // cejas cortas gruesas y bocas anchas: sonrisa en media luna negra, risa con rejilla de dientes, grito con lengua
  const K = TK, BR = o.brow || K, F0 = f, lk = o.look || [0, 0], blk = (o.blink || 0) > .5 && f !== 'esfuerzo', EX = [521, 669], EY = 862;
  let s = '';
  // [párpado superior 0..1, párpado inclinado (ceño), radio, pupila, cejas]
  const E = { serio: [.18, 0, 67, 34, 'flat'], concentrado: [.5, 0, 66, 33, 'flat'], confiado: [.48, 0, 66, 33, 'raise'], aburrido: [.58, 0, 66, 33, 'flat'], picaro: [.45, 0, 66, 33, 'raise'],
    feliz: [0, 0, 69, 34, 'up'], sonrisa: [0, 0, 70, 35, 'up'], risa: [0, 0, 72, 36, 'up'], lagrimas: [0, 0, 70, 35, 'up'], dientes: [0, 0, 72, 36, 'up'], sorpresa: [0, 0, 75, 37, 'high'], platos: [0, 0, 78, 39, 'high'], sorpresaBoca: [0, 0, 75, 37, 'high'],
    enfadado: [.16, .55, 69, 34, 'angry'], esfuerzo: [0, 0, 62, 30, 'none'], preocupado: [.05, -.3, 69, 34, 'worry'], sudor: [.04, -.3, 70, 35, 'worry'], tristeza: [.2, -.5, 67, 34, 'worry'], duda: [.25, 0, 67, 34, 'one'], guino: [0, 0, 69, 34, 'raise'], ko: [0, 0, 67, 34, 'none'] }[F0] || [.18, 0, 67, 34, 'flat'];
  // FACE_V (04-12, «muy infantil»): 'B' ojos más pequeños y trazo fino; 'C' ojos de punto negro (como el soldado de la ref. al disparar)
  const FV = window.FACE_V || 'A', A2 = FV === 'A2', EK = FV === 'B' ? .74 : FV === 'C' ? .5 : A2 ? .9 : 1, LW = FV === 'A' ? 1 : A2 ? .85 : .72;
  const [lid0, tilt, R0, PR0, bw] = E, R = R0 * EK, PR = FV === 'B' ? R * .52 : A2 ? R * .47 : PR0 * EK, lid = blk ? 1 : (lid0 < .08 ? 0 : lid0);
  const px = Math.max(-1, Math.min(1, lk[0] / 26)), py = Math.max(-1, Math.min(1, lk[1] / 26 + .18));
  const eye = (cx, side, closed, lidV) => {
    if (closed) return `<path d="M${cx - R + 8},${EY + 6} Q${cx},${EY + (F0 === 'guino' ? -40 : 18)} ${cx + R - 8},${EY + 6}" stroke="${K}" stroke-width="20" fill="none" stroke-linecap="round"/>`;
    const cid = `${id}E${side < 0 ? 'l' : 'r'}`, yT = EY - R + 2 * R * lidV, ti = tilt * 46 * side * -1;
    const ly0 = yT - ti, ly1 = yT + ti, xi = side < 0 ? cx + R : cx - R, xo = side < 0 ? cx - R : cx + R;
    const sd0 = [...String(id)].reduce((a, c) => a + c.charCodeAt(0), 0), BO = Math.floor((window.__T || 0) * 8), sz = 1 + side * .05 * (sd0 % 2 ? 1 : -1), Rr = R * sz;
    const RX = Rr * (/^(sorpresa|platos|sorpresaBoca)$/.test(F0) ? .88 : .96), ppx = cx + px * (RX - PR - 8), ppy = EY + py * (R - PR - 8);
    if (F0 === 'ko') { const r = R * .62; return `<path d="M${cx - r},${EY - r} L${cx + r},${EY + r} M${cx + r},${EY - r} L${cx - r},${EY + r}" stroke="${K}" stroke-width="20" stroke-linecap="round"/>`; }   // ojos en X (abatido, como la ref.)
    if (F0 === 'esfuerzo') return `<ellipse cx="${cx + 10}" cy="${EY + 10}" rx="24" ry="32" fill="${K}"/>`;
    if (F0 === 'enfadado') { const d = -side; return `<path d="M${cx - d * 50},${EY - 16} L${cx + d * 34},${EY + 16} L${cx - d * 50},${EY + 48}" stroke="${K}" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/>` + `<path d="M${cx + d * 52},${EY - 30} L${cx - d * 66},${EY - 74}" stroke="${BR}" stroke-width="32" stroke-linecap="round"/>`; }
    let e = `<defs><clipPath id="${cid}"><path d="M${cx - R - 30},${EY + R + 30} L${cx - R - 30},${side < 0 ? (lidV ? ly1 : EY - R - 30) : (lidV ? ly0 : EY - R - 30)} L${cx + R + 30},${side < 0 ? (lidV ? ly0 : EY - R - 30) : (lidV ? ly1 : EY - R - 30)} L${cx + R + 30},${EY + R + 30}Z"/></clipPath></defs>`;
    e += `<g clip-path="url(#${cid})">${(() => { const sE = sd0 + side * 3.1 + BO * 7.7, dE = wobP(cx, EY, RX, Rr, sE, .05), dP = wobP(ppx, ppy, PR * 1.02, PR * .96, sE + 2, .07, 9);
      if (FV === 'C') return `<path d="${wobP(cx + px * 6, EY + py * 6, RX * .62, Rr * .95, sE, .05)}" fill="${K}"/><ellipse cx="${(cx - 6 + px * 6).toFixed(1)}" cy="${(EY - Rr * .45).toFixed(1)}" rx="5" ry="7" fill="#fbfaf6" opacity=".85"/>`;
      if (A2) return `<path d="${dE}" fill="#fbfaf6"/><path d="${wobP(cx, EY + Rr * .55, RX * .8, Rr * .3, sE + 5, .04)}" fill="#e6e1d8" opacity=".55"/><path d="${dP}" fill="${K}"/><path d="${dE}" fill="none" stroke="${K}" stroke-width="${(13 + (sE % 2)).toFixed(1)}" stroke-linejoin="round"/>`;
      return `<path d="${dE}" fill="#fbfaf6"/><path d="${dP}" fill="${K}"/><path d="${dE}" fill="none" stroke="${K}" stroke-width="${((15 + (sE % 3)) * LW).toFixed(1)}" stroke-linejoin="round"/>` + (FV === 'A' ? `<path d="${wobP(cx + 3, EY + 3, RX, Rr, sE, .05)}" fill="none" stroke="${K}" stroke-width="7" stroke-dasharray="${(Rr * 2.4).toFixed(0)} ${(Rr * 4).toFixed(0)}" stroke-dashoffset="${(-Rr * .3).toFixed(0)}"/>` : ''); })()}</g>`;
    if (lidV > .02) { const yA = side < 0 ? ly1 : ly0, yB = side < 0 ? ly0 : ly1;
      const yc = (yA + yB) / 2, hw = Math.sqrt(Math.max(0, R * R - (yc - EY) * (yc - EY))) + 6; e += `<path d="M${cx - hw},${yA + (yB - yA) * (.5 - hw / (2 * R))} L${cx + hw},${yA + (yB - yA) * (.5 + hw / (2 * R))}" stroke="${K}" stroke-width="${(17 * LW).toFixed(1)}" stroke-linecap="round"/>`; }
    return e; };
  const closedAll = blk || F0 === 'risa' && o.squint;
  s += eye(EX[0], -1, closedAll, lid) + eye(EX[1], 1, closedAll || F0 === 'guino', F0 === 'picaro' ? lid * .3 : lid);
  const by = EY - R - (FV === 'A' ? 34 : 40), brow = (cx, side) => { const t = { flat: [0, 0], up: [-16, -10], high: [-38, -8], raise: side > 0 ? [-30, -12] : [0, 0], one: side > 0 ? [-34, -14] : [4, 4], angry: [26, -26], press: [34, -34], worry: [-6, 24] }[bw] || [0, 0];
    const yIn = by + t[0] + (bw === 'angry' ? 14 : bw === 'press' ? 40 : bw === 'worry' ? -18 : 0), yOut = by + t[0] + (bw === 'angry' ? -8 : bw === 'press' ? -22 : bw === 'worry' ? 16 : 0), xIn = cx - side * 22, xOut = cx + side * 70;
    if (A2) { const mx = (xIn + xOut) / 2, my = Math.min(yIn, yOut) - 16, w = o.browThin ? 7 : 10; return `<path d="M${xIn},${yIn} Q${mx},${my - w} ${xOut},${yOut} Q${mx},${my + w * 1.3} ${xIn},${yIn}Z" fill="${BR}" stroke="${BR}" stroke-width="7" stroke-linejoin="round"/>`; }
    return `<path d="M${xIn},${yIn} Q${(xIn + xOut) / 2},${Math.min(yIn, yOut) - 16} ${xOut},${yOut}" stroke="${BR}" stroke-width="${((o.browThin ? 13 : 19) * LW).toFixed(1)}" fill="none" stroke-linecap="round"/>`; };
  if (bw !== 'angry') s += brow(EX[0], -1) + brow(EX[1], 1);
  if (o.freckles && 0) s += [[360, 950], [392, 978], [422, 948], [790, 950], [820, 978], [760, 972]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="7" fill="#b8704a" opacity=".7"/>`).join('');
  const MY = 1012, teeth = (x0, x1, y0, y1, rows = 2) => { let t = ''; const n = Math.round((x1 - x0) / 34); for (let i = 1; i < n; i++) t += `M${(x0 + (x1 - x0) * i / n).toFixed(1)},${y0 - 10} L${(x0 + (x1 - x0) * i / n).toFixed(1)},${y1 + 10} `; return t + (rows > 1 ? `M${x0 - 10},${(y0 + y1) / 2} L${x1 + 10},${(y0 + y1) / 2}` : ''); };
  const grin = (w, h, dy = 0) => { const x0 = 590 - w, x1 = 590 + w, y0 = MY - 18 + dy, cid = `${id}Mg`, d = `M${x0},${y0} C${x0 + w * .4},${y0 + 16} ${x1 - w * .4},${y0 + 16} ${x1},${y0} C${x1 + 6},${y0 + h * .7} ${x1 - w * .45},${y0 + h} 590,${y0 + h} C${x0 + w * .45},${y0 + h} ${x0 - 6},${y0 + h * .7} ${x0},${y0}Z`;
    return `<defs><clipPath id="${cid}"><path d="${d}"/></clipPath></defs><path d="${d}" fill="#fbfaf6"/><g clip-path="url(#${cid})"><path d="${teeth(x0, x1, y0, y0 + h)}" stroke="${K}" stroke-width="8"/><path d="M${x0},${y0 + h * .82} Q590,${y0 + h * 1.1} ${x1},${y0 + h * .82}" stroke="#d8d2c8" stroke-width="12" fill="none"/></g><path d="${d}" fill="none" stroke="${K}" stroke-width="15" stroke-linejoin="round"/>`; };
  const smile = (w, h, off = 0) => `<path d="M${590 - w + off},${MY - 8} Q${590 + off},${MY + h} ${590 + w + off},${MY - 8} Q${590 + off},${MY + h * .45} ${590 - w + off},${MY - 8}Z" fill="${K}" stroke="${K}" stroke-width="8" stroke-linejoin="round"/>`;
  const shout = (w, h) => `<path d="M${590 - w},${MY - 10} C${590 - w * .5},${MY - 22} ${590 + w * .5},${MY - 22} ${590 + w},${MY - 10} C${590 + w + 4},${MY + h * .8} ${590 + w * .4},${MY + h} 590,${MY + h} C${590 - w * .4},${MY + h} ${590 - w - 4},${MY + h * .8} ${590 - w},${MY - 10}Z" fill="#4a1418" stroke="${K}" stroke-width="15" stroke-linejoin="round"/>
    <path d="M${590 - w * .8},${MY - 6} L${590 + w * .8},${MY - 6} L${590 + w * .74},${MY + 16} L${590 - w * .74},${MY + 16}Z" fill="#fbfaf6"/><path d="M${590 - w * .5},${MY + h * .86} C${590 - w * .3},${MY + h * .55} ${590 + w * .3},${MY + h * .55} ${590 + w * .5},${MY + h * .86} C${590 + w * .2},${MY + h} ${590 - w * .2},${MY + h} ${590 - w * .5},${MY + h * .86}Z" fill="#d04a54"/>`;
  const TKv = o.talk || 0;
  const MOUTH = { serio: `<path d="M548,${MY} Q590,${MY + 8} 634,${MY - 2}" stroke="${K}" stroke-width="15" fill="none" stroke-linecap="round"/>`,
    concentrado: `<path d="M552,${MY} L630,${MY}" stroke="${K}" stroke-width="15" stroke-linecap="round"/><path d="M606,${MY + 4} C608,${MY + 40} 644,${MY + 44} 646,${MY + 6}Z" fill="#e0707a" stroke="${K}" stroke-width="8" stroke-linejoin="round"/>`,
    confiado: smile(48, 40, 16), sonrisa: smile(66, 58, 6), picaro: smile(50, 44, 18), feliz: grin(118, 74), risa: grin(150, 104, -6), lagrimas: grin(150, 104, -6), dientes: grin(140, 66),
    aburrido: `<path d="M556,${MY + 4} L628,${MY + 6}" stroke="${K}" stroke-width="15" stroke-linecap="round"/>`,
    sorpresa: `<ellipse cx="590" cy="${MY + 20}" rx="30" ry="38" fill="#4a1418" stroke="${K}" stroke-width="13"/><ellipse cx="590" cy="${MY + 40}" rx="16" ry="10" fill="#d04a54"/>`,
    platos: `<ellipse cx="590" cy="${MY + 22}" rx="34" ry="44" fill="#4a1418" stroke="${K}" stroke-width="13"/><ellipse cx="590" cy="${MY + 46}" rx="18" ry="11" fill="#d04a54"/>`,
    sorpresaBoca: `<ellipse cx="590" cy="${MY + 20}" rx="30" ry="38" fill="#4a1418" stroke="${K}" stroke-width="13"/>`,
    enfadado: o.mustache ? grin(44, 40, 4) : shout(96, 92), preocupado: `<path d="M540,${MY + 14} Q565,${MY - 8} 590,${MY + 8} Q615,${MY + 24} 640,${MY + 2}" stroke="${K}" stroke-width="15" fill="none" stroke-linecap="round"/>`,
    sudor: grin(104, 50), tristeza: `<path d="M548,${MY + 26} Q590,${MY - 14} 632,${MY + 26}" stroke="${K}" stroke-width="16" fill="none" stroke-linecap="round"/>`,
    duda: `<path d="M552,${MY + 10} Q590,${MY + 8} 634,${MY - 14}" stroke="${K}" stroke-width="15" fill="none" stroke-linecap="round"/>`, guino: smile(70, 60, 8) };
  const grin2 = (w, h, dy = 0) => grin(w, h, dy).replace(/stroke-width="8"\/>/, 'stroke-width="5"/>').replace(/stroke-width="15" stroke-linejoin/, 'stroke-width="12" stroke-linejoin');
  if (A2) { MOUTH.concentrado = `<path d="M560,${MY + 2} Q590,${MY - 4} 624,${MY + 6}" stroke="${K}" stroke-width="13" fill="none" stroke-linecap="round"/>`; MOUTH.feliz = grin2(92, 56); MOUTH.risa = grin2(118, 80, -6); MOUTH.dientes = grin2(108, 50); MOUTH.sudor = grin2(86, 42); MOUTH.sonrisa = smile(58, 50, 6); }
  else if (FV !== 'A') { MOUTH.concentrado = `<path d="M556,${MY} L626,${MY + 2}" stroke="${K}" stroke-width="${(15 * LW).toFixed(1)}" stroke-linecap="round"/>`; MOUTH.feliz = smile(70, 56, 4); MOUTH.sonrisa = smile(54, 44, 6); MOUTH.dientes = grin(80, 44); MOUTH.risa = grin(96, 64, -6); }
  MOUTH.esfuerzo = `<path d="M548,${MY - 26} L666,${MY - 30} Q680,${MY - 30} 680,${MY - 16} L684,${MY + 54} Q684,${MY + 68} 670,${MY + 68} L552,${MY + 70} Q538,${MY + 70} 538,${MY + 56} L534,${MY - 12} Q534,${MY - 26} 548,${MY - 26}Z" fill="#fbfaf6" stroke="${K}" stroke-width="14" stroke-linejoin="round"/><path d="M536,${MY + 20} L682,${MY + 18} M574,${MY - 28} L576,${MY + 70} M610,${MY - 29} L612,${MY + 70} M646,${MY - 30} L648,${MY + 69}" stroke="${K}" stroke-width="8"/>`
    + `<path d="M330,812 L392,700 L612,560 L668,600 L440,752 L384,850Z" fill="#7a5032" stroke="${K}" stroke-width="10" stroke-linejoin="round" opacity=".95"/>`;
  if (F0 === 'esfuerzo') { const T = window.__T || 0; s += [0, 1].map(i => { const ph = (T * 1.7 + i * .5) % 1, x = (i ? 905 : 300) + (i ? 1 : -1) * ph * 60, y = 700 + ph * ph * 240; return `<path d="M${x},${y - 46} C${x + 16},${y - 16} ${x + 24},${y} ${x + 24},${y + 12} C${x + 24},${y + 30} ${x + 12},${y + 38} ${x},${y + 38} C${x - 12},${y + 38} ${x - 24},${y + 30} ${x - 24},${y + 12} C${x - 24},${y} ${x - 16},${y - 16} ${x},${y - 46}Z" fill="#8fd8ff" stroke="${K}" stroke-width="8" opacity="${(1 - ph * ph).toFixed(2)}"/>`; }).join(''); }
  let m = MOUTH[F0] || MOUTH.serio;
  if (TKv > 0 && !/^(sonrisa|risa|lagrimas|feliz|dientes|sorpresa|platos|sorpresaBoca|enfadado)$/.test(F0)) m = shout(56, 30 + 60 * TKv);
  else if (TKv > 0) m = `<g transform="translate(590,${MY}) scale(1,${(.6 + .6 * TKv).toFixed(3)}) translate(-590,-${MY})">${m}</g>`;
  s += o.mustache ? `<g transform="translate(0,24)">${m}</g>` : m;
  if (F0 === 'lagrimas') { const T = (o.tearT || 0); [[410, 900, -1], [780, 900, 1]].forEach(([x, y, sd]) => { for (let k = 0; k < 3; k++) { const ph = (T * 1.6 + k / 3) % 1; s += `<ellipse cx="${(x + sd * ph * 170).toFixed(0)}" cy="${(y - 40 + ph * ph * 260 - ph * 120).toFixed(0)}" rx="${(16 - ph * 6).toFixed(0)}" ry="${(24 - ph * 8).toFixed(0)}" fill="#8fd8ff" stroke="${K}" stroke-width="6" opacity="${(1 - ph * .6).toFixed(2)}"/>`; } }); }
  if (F0 === 'sudor') s += `<path d="M905,640 C930,690 955,720 955,748 C955,776 932,792 905,792 C878,792 856,776 856,748 C856,720 880,690 905,640Z" fill="#8fd8ff" stroke="${K}" stroke-width="9"/><path d="M880,740 C882,760 892,772 905,774" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/>`;
  return s;
}
function faceT(f, o, id) {
  if (o.bigEyes) return faceBig(f, o, id);
  const K = TK, BR = o.brow || '#2a1918';
  let s = '';
  const browL = { serio: 'M458,762 C470,742 540,744 600,778 L598,798 C545,786 488,792 466,788 C452,786 450,772 458,762Z',
    sorpresa: 'M462,728 C480,700 560,700 598,720 L596,742 C545,728 490,730 470,744 C456,750 452,738 462,728Z',
    feliz: 'M460,752 C478,722 560,722 598,746 L596,768 C545,752 490,756 468,768 C454,774 452,762 460,752Z' };
  const F0 = f; f = ({ risa: 'feliz', lagrimas: 'feliz', aburrido: 'serio', platos: 'sorpresa', dientes: 'enfadado', guino: 'picaro', confiado: 'picaro', sudor: 'preocupado', tristeza: 'preocupado', sorpresaBoca: 'serio', duda: 'serio', concentrado: 'serio' })[f] || f;
  const flip = d => d.replace(/(-?\d+(\.\d+)?),(-?\d+(\.\d+)?)/g, (m, x, _, y) => `${1210 - +x},${y}`);
  const bl = f === 'enfadado' ? browL.serio : f === 'preocupado' ? browL.serio : (browL[f] || (f === 'picaro' ? browL.feliz : browL.serio));
  const rl0 = F0 === 'aburrido' ? ['translate(0,28)', 'translate(0,28)'] : F0 === 'duda' ? ['translate(0,-34) rotate(-6,528,775)', 'translate(0,16)'] : F0 === 'risa' || F0 === 'lagrimas' ? ['translate(0,-24)', 'translate(0,-24)'] : null;
  const rl = rl0 ? rl0 : f === 'enfadado' ? ['rotate(20,528,775) translate(0,26)', 'rotate(-20,682,775) translate(0,26)'] : f === 'preocupado' ? ['rotate(-24,528,775) translate(0,6)', 'rotate(24,682,775) translate(0,6)'] : f === 'picaro' ? ['translate(0,14)', 'translate(0,-20)'] : ['', ''];
  const bw = o.browThin ? `transform-origin:528px 770px;` : '';
  const sc = o.browThin ? ' scale(1,.7)' : '';
  s += `<g transform="${o.browThin ? 'translate(0,230) scale(1,.7)' : ''}"><path d="${bl}" transform="${rl[0]}" fill="${BR}" stroke="${K}" stroke-width="5" stroke-linejoin="round"/><path d="${flip(bl)}" transform="${rl[1]}" fill="${BR}" stroke="${K}" stroke-width="5" stroke-linejoin="round"/></g>`;
  const lid = (x0, x1, y) => `<path d="M${x0},${y} L${x1},${y + 3}" stroke="${K}" stroke-width="20" stroke-linecap="round"/>`;
  const lk = o.look || [0, 0], blk = (o.blink || 0) > .5;
  const pupil = (cx, y) => blk ? '' : `<path d="M${cx - 46},${y} A46,50 0 0 0 ${cx + 46},${y}Z" fill="${K}" transform="translate(${lk[0].toFixed(1)},${lk[1].toFixed(1)})"/>`;
  const lash = (x, y, sd) => o.lashes ? `<path d="M${x},${y} l${sd * 26},-20 M${x - sd * 6},${y + 8} l${sd * 30},-4" stroke="${K}" stroke-width="10" stroke-linecap="round"/>` : '';
  const eyeW = (cx, cy) => `<circle cx="${cx}" cy="${cy}" r="72" fill="#fff" stroke="${K}" stroke-width="12"/><circle cx="${cx + lk[0] * .6}" cy="${cy + 4 + lk[1] * .6}" r="22" fill="${K}"/>`;
  if (F0 === 'platos' && !blk) s += eyeW(505, 830) + eyeW(705, 830);
  else if ((F0 === 'aburrido' || F0 === 'confiado') && !blk) { const dy = F0 === 'aburrido' ? 26 : 12; s += pupil(512, 846 + dy) + pupil(698, 850 + dy) + lid(446, 582, 840 + dy) + lid(630, 766, 846 + dy); }
  else if (F0 === 'guino') s += `<path d="M450,858 Q512,884 575,858" stroke="${K}" stroke-width="22" fill="none" stroke-linecap="round"/>` + pupil(698, 846) + lid(630, 766, 840);
  else if (F0 === 'risa' || F0 === 'lagrimas') s += `<path d="M446,868 Q512,790 580,868 M630,868 Q698,790 764,868" stroke="${K}" stroke-width="28" fill="none" stroke-linecap="round"/><path d="M430,900 l-34,10 M780,900 l34,10" stroke="${K}" stroke-width="10" stroke-linecap="round"/>`;
  else if (f === 'sorpresa' && blk) s += lid(446, 582, 850) + lid(630, 766, 850);
  else if (f === 'sorpresa') s += `<ellipse cx="512" cy="850" rx="34" ry="44" fill="${K}"/><ellipse cx="698" cy="850" rx="34" ry="44" fill="${K}"/><circle cx="522" cy="836" r="7" fill="#fff" opacity=".5"/><circle cx="708" cy="836" r="7" fill="#fff" opacity=".5"/>` + lash(468, 820, -1) + lash(742, 820, 1);
  else if (f === 'feliz') s += `<path d="M450,860 Q512,800 575,860 M635,860 Q698,800 760,860" stroke="${K}" stroke-width="24" fill="none" stroke-linecap="round"/>` + lash(450, 858, -1) + lash(760, 858, 1);
  else if (f === 'picaro') s += pupil(512, 846) + lid(446, 582, 840) + `<path d="M635,860 Q698,800 760,860" stroke="${K}" stroke-width="24" fill="none" stroke-linecap="round"/>` + lash(446, 840, -1) + lash(760, 858, 1);
  else { const dy = f === 'preocupado' ? 8 : 0; s += pupil(512, 846 + dy) + pupil(698, 850 + dy) + lid(446, 582, 840 + dy) + lid(630, 766, 846 + dy) + lash(446, 840 + dy, -1) + lash(766, 849 + dy, 1); }
  if (o.cheeks && false) s += `<ellipse cx="400" cy="950" rx="60" ry="32" fill="#e07a7a" opacity=".35" filter="url(#${id}S2)"/><ellipse cx="800" cy="950" rx="60" ry="32" fill="#e07a7a" opacity=".35" filter="url(#${id}S2)"/>`;
  if (o.freckles) s += [[390, 930], [420, 960], [450, 925], [770, 930], [800, 960], [740, 950]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="7" fill="#b8704a" opacity=".7"/>`).join('');
  // boca rellena con contorno (estilo del tendero: formas gruesas)
  const lip = o.lips || null, M = { // [relleno, d]
    serio: `M548,1012 C580,1004 620,1004 652,1012 C656,1026 652,1034 640,1032 C612,1026 588,1026 560,1032 C548,1034 544,1026 548,1012Z`,
    preocupado: `M540,1030 C560,1010 580,1010 600,1022 C620,1034 640,1034 660,1014 C668,1028 662,1042 648,1046 C628,1050 612,1042 600,1036 C586,1030 572,1032 556,1046 C542,1050 534,1042 540,1030Z`,
    picaro: `M560,1018 C600,1030 640,1024 676,996 C688,1000 690,1014 680,1024 C646,1054 600,1056 562,1038 C550,1032 550,1020 560,1018Z` };
  const MX = { risa: `<path d="M490,975 C560,992 640,992 710,975 C718,1100 660,1160 600,1160 C540,1160 482,1100 490,975Z" fill="#5a1c20" stroke="${K}" stroke-width="16" stroke-linejoin="round"/><path d="M500,985 C560,1000 640,1000 700,985 L696,1020 C640,1032 560,1032 504,1020Z" fill="#fff"/><path d="M540,1120 C570,1090 630,1090 660,1120 C640,1146 560,1146 540,1120Z" fill="#c8505a"/>`,
    dientes: `<rect x="512" y="986" width="176" height="70" rx="22" fill="#fff" stroke="${K}" stroke-width="14"/><path d="M512,1021 L688,1021 M556,988 L556,1054 M600,988 L600,1054 M644,988 L644,1054" stroke="${K}" stroke-width="7"/>`,
    tristeza: `<path d="M540,1046 Q600,990 660,1046" stroke="${K}" stroke-width="18" fill="none" stroke-linecap="round"/>`,
    sorpresaBoca: `<ellipse cx="600" cy="1032" rx="22" ry="28" fill="#5a1c20" stroke="${K}" stroke-width="12"/>`,
    platos: `<ellipse cx="600" cy="1036" rx="26" ry="32" fill="#5a1c20" stroke="${K}" stroke-width="12"/>`,
    duda: `<path d="M555,1034 Q600,1030 655,1000" stroke="${K}" stroke-width="16" fill="none" stroke-linecap="round"/>`,
    aburrido: `<path d="M560,1026 L642,1030" stroke="${K}" stroke-width="16" stroke-linecap="round"/>`,
    concentrado: `<path d="M560,1022 L642,1022" stroke="${K}" stroke-width="16" stroke-linecap="round"/><path d="M620,1026 C622,1066 662,1070 662,1030Z" fill="#e0707a" stroke="${K}" stroke-width="8" stroke-linejoin="round"/>` };
  MX.lagrimas = MX.risa;
  const TK_ = o.talk || 0, talkWrap = m => TK_ > 0 ? `<g transform="translate(600,995) scale(1,${(.45 + .8 * TK_).toFixed(3)}) translate(-600,-995)">${m}</g>` : m;   // labial con CUALQUIER cara
  if (MX[F0]) s += talkWrap(MX[F0]);
  else if (o.talk && f !== 'feliz' && f !== 'sorpresa') { const h = 14 + 30 * o.talk; s += `<path d="M540,1010 C570,${1000} 630,1000 660,1010 C664,${1010 + h} 630,${1020 + h} 600,${1020 + h} C570,${1020 + h} 536,${1010 + h} 540,1010Z" fill="#5a1c20" stroke="${K}" stroke-width="12" stroke-linejoin="round"/>`; }
  else if (f === 'feliz') s += talkWrap(`<path d="M520,990 C560,1000 640,1000 680,990 C688,1060 640,1100 600,1100 C560,1100 512,1060 520,990Z" fill="#5a1c20" stroke="${K}" stroke-width="16" stroke-linejoin="round"/><path d="M556,1070 C580,1050 620,1050 644,1070 C630,1090 570,1090 556,1070Z" fill="#c8505a"/>` + (o.gap ? `<path d="M534,1000 L594,1004 L592,1030 L538,1026Z M608,1004 L666,1000 L662,1026 L610,1030Z" fill="#fbf6ec" stroke="${K}" stroke-width="5"/>` : '') + (lip ? `<path d="M520,990 C560,1000 640,1000 680,990" stroke="${lip}" stroke-width="10" fill="none"/>` : ''));
  else if (f === 'sorpresa') s += `<ellipse cx="600" cy="1040" rx="34" ry="42" fill="#5a1c20" stroke="${lip || K}" stroke-width="${lip ? 16 : 14}"/>`;
  else s += `<path d="${M[f] || M.serio}" fill="${lip || K}" stroke="${K}" stroke-width="${lip ? 7 : 4}" stroke-linejoin="round"/>` + (lip ? `<path d="M570,1012 C590,1008 610,1008 630,1012" stroke="#ff9a9a" stroke-width="5" opacity=".6" fill="none"/>` : '');
  if (F0 === 'lagrimas') { const T = (o.tearT || 0); [[430, 880, -1], [780, 880, 1]].forEach(([x, y, sd]) => { for (let k = 0; k < 3; k++) { const ph = (T * 1.6 + k / 3) % 1; s += `<ellipse cx="${(x + sd * ph * 170).toFixed(0)}" cy="${(y - 40 + ph * ph * 260 - ph * 120).toFixed(0)}" rx="${(16 - ph * 6).toFixed(0)}" ry="${(24 - ph * 8).toFixed(0)}" fill="#8fd8ff" stroke="${K}" stroke-width="6" opacity="${(1 - ph * .6).toFixed(2)}"/>`; } }); }
  if (F0 === 'sudor') s += `<path d="M905,640 C930,690 955,720 955,748 C955,776 932,792 905,792 C878,792 856,776 856,748 C856,720 880,690 905,640Z" fill="#8fd8ff" stroke="${K}" stroke-width="9"/><path d="M880,740 C882,760 892,772 905,774" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/>`;
  return s;
}

// ---------- PACO, el repartidor de periódicos (inventado): flaco y alto, gorra de repartidor, pelo pelirrojo, pecas, diente mellado,
// jersey de rayas en el bajo, bufanda, bandolera con periódicos ----------
const PACO_BODY = 'M408,1190 C414,1110 500,1078 595,1078 C690,1078 776,1110 782,1190 C792,1380 798,1600 794,1730 C788,1820 720,1856 595,1856 C470,1856 402,1820 396,1730 C392,1600 398,1380 408,1190Z';
function paco2d(o = {}) {
  return pjT(Object.assign({
    id: 'pa', bodyPath: PACO_BODY, bodyEdge: 'M792,1420 C800,1650 790,1820 600,1860',
    top: ['#4a7cb0', '#335f90', '#244870', '#142e4c', '#7aaad8', '#b8d8f4'],
    hatC: ['#8a8278', '#6a6258', '#504840', '#36302a'], freckles: 1, brow: '#a04a1c', gap: 1,
    legs: 'M530,1840 L524,2100 M662,1840 L668,2100',
    armL: 'M412,1260 C370,1420 345,1600 335,1760', handL: [335, 1770], armR: 'M778,1260 C820,1420 845,1600 855,1745', handR: [855, 1755],
    bodyIn: id => `<path d="${PACO_BODY}" fill="none" stroke="#1a3450" stroke-width="0"/>
      ${[1700, 1740, 1780, 1820].map(y => `<path d="M380,${y} L810,${y}" stroke="#d8c25a" stroke-width="16" opacity=".9"/>`).join('')}
      ${[420, 470, 520, 570, 620, 670, 720, 770].map(x => `<path d="M${x},1690 L${x},1860" stroke="#142e4c" stroke-width="4" opacity=".45"/>`).join('')}
      <path d="M380,1690 L810,1690" stroke="#142e4c" stroke-width="8" opacity=".6"/>
      `,
    front: id => `
      <path d="M470,1110 C520,1150 670,1150 720,1110 L740,1170 C680,1215 510,1215 450,1170Z" fill="#c8302e" stroke="${TK}" stroke-width="10" stroke-linejoin="round"/>
      <path d="M470,1130 C530,1165 660,1165 720,1130" stroke="#f08070" stroke-width="7" fill="none" opacity=".6"/>
      <path d="M690,1180 L700,1360 L650,1352 L668,1190Z" fill="#b02624" stroke="${TK}" stroke-width="9" stroke-linejoin="round"/>
      ${[1240, 1290, 1330].map(y => `<path d="M${652 + (y - 1190) * .02},${y} L${700},${y + 4}" stroke="#f0d060" stroke-width="7"/>`).join('')}
      <path d="M760,1130 C710,1330 600,1520 470,1680" stroke="#5a361c" stroke-width="48" fill="none" stroke-linecap="round"/>
      <path d="M760,1130 C710,1330 600,1520 470,1680" stroke="${TK}" stroke-width="62" fill="none" stroke-linecap="round" opacity=".0"/>
      <path d="M748,1140 C700,1330 592,1512 462,1672" stroke="#8a5a34" stroke-width="10" fill="none" opacity=".8"/>
      <path d="M776,1140 C726,1336 614,1530 484,1690" stroke="#2e1a0c" stroke-width="8" fill="none" opacity=".7"/>
      <rect x="560" y="1530" width="26" height="40" rx="6" fill="#c49e36" stroke="${TK}" stroke-width="6" transform="rotate(38,573,1550)"/>
      <path d="M300,1620 L330,1560 L430,1590 L410,1650Z" fill="#f2ece0" stroke="${TK}" stroke-width="8" stroke-linejoin="round"/><path d="M335,1585 L415,1608 M330,1600 L405,1622" stroke="#6a6258" stroke-width="5"/>
      <path d="M380,1600 L420,1530 L520,1560 L490,1630Z" fill="#fbf6ea" stroke="${TK}" stroke-width="8" stroke-linejoin="round"/><path d="M425,1555 L505,1578 M418,1572 L495,1595 M412,1590 L470,1607" stroke="#6a6258" stroke-width="5"/>
      <path d="M300,1640 L560,1640 C572,1640 580,1650 578,1662 L566,1850 C565,1862 555,1872 542,1872 L322,1872 C308,1872 298,1862 298,1850 L288,1662 C287,1650 292,1640 300,1640Z" fill="#7a4a28" stroke="${TK}" stroke-width="14" stroke-linejoin="round"/>
      <path d="M292,1650 L578,1650 L572,1740 C490,1762 380,1762 294,1740Z" fill="#9a6238" stroke="${TK}" stroke-width="10" stroke-linejoin="round"/>
      <path d="M306,1668 L560,1668" stroke="#c48a5a" stroke-width="6" opacity=".7"/><path d="M300,1840 L560,1840" stroke="#4a2a14" stroke-width="10" opacity=".6"/>
      <rect x="418" y="1726" width="30" height="36" rx="5" fill="#c49e36" stroke="${TK}" stroke-width="5"/>
      ${[[330, 1690], [520, 1690], [330, 1820], [540, 1820]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="5" fill="#d8b07a"/>`).join('')}`,
    hat: id => `
      <path d="M226,720 C220,650 236,610 262,600 C258,650 256,700 262,780 L238,800Z" fill="#c85a22" stroke="${TK}" stroke-width="9" stroke-linejoin="round"/>
      <path d="M954,720 C960,650 944,610 918,600 C922,650 924,700 918,780 L942,800Z" fill="#c85a22" stroke="${TK}" stroke-width="9" stroke-linejoin="round"/>
      <path d="M330,640 C380,610 430,610 470,630 C440,650 420,690 410,720 C380,700 350,670 330,640Z" fill="#d86a2e" stroke="${TK}" stroke-width="9" stroke-linejoin="round"/>
      <path d="M360,650 C385,640 410,640 430,648" stroke="#f0a060" stroke-width="6" fill="none" opacity=".7"/>
      <g transform="rotate(-2.5,590,560)">
      <path d="M205,600 C170,470 300,330 560,320 C800,312 990,420 975,560 C972,600 950,622 920,630 C760,600 420,600 260,632 C232,632 212,622 205,600Z" fill="url(#${id}Hat)" stroke="${TK}" stroke-width="14" stroke-linejoin="round"/>
      ${[[590, 330, 380, 600], [590, 330, 500, 605], [590, 330, 690, 605], [590, 330, 820, 610]].map(([x1, y1, x2, y2]) => `<path d="M${x1},${y1} Q${(x1 + x2) / 2 + (x2 < 590 ? -30 : 30)},${(y1 + y2) / 2} ${x2},${y2}" stroke="#36302a" stroke-width="6" fill="none" opacity=".55"/>`).join('')}
      <path d="M270,520 C300,420 420,350 560,342" stroke="#c8c0b4" stroke-width="12" fill="none" opacity=".7" stroke-linecap="round" filter="url(#${id}S1)"/>
      <circle cx="590" cy="334" r="18" fill="#504840" stroke="${TK}" stroke-width="7"/>
      <path d="M940,450 C970,520 960,590 920,630" stroke="#1e1a16" stroke-width="40" fill="none" opacity=".35" filter="url(#${id}S2)"/>
      <path d="M380,610 C470,596 710,596 800,610 C820,640 800,676 760,684 C660,700 520,700 420,684 C380,676 362,640 380,610Z" fill="#46403a" stroke="${TK}" stroke-width="12" stroke-linejoin="round"/>
      <path d="M400,624 C500,612 690,612 780,624" stroke="#8a8278" stroke-width="6" fill="none" opacity=".8"/>
      </g>
      <ellipse cx="590" cy="700" rx="230" ry="26" fill="#3a2418" opacity=".3" filter="url(#${id}S2)"/>`
  }, o));
}

// ---------- DOÑA REMEDIOS (inventada): silueta de reloj de arena con falda de campana, pamela morada con flores y pluma, rizos,
// pestañas, labios rojos, cuello de encaje, broche, cinturón con lazo, bolso colgado del brazo ----------
const REM_BODY = 'M392,1190 C400,1100 492,1068 595,1068 C698,1068 790,1100 798,1190 C810,1300 790,1400 752,1470 C850,1660 930,1880 965,2085 L225,2085 C260,1880 340,1660 438,1470 C400,1400 380,1300 392,1190Z';
function remedios2d(o = {}) {
  return pjT(Object.assign({
    id: 're', bodyPath: REM_BODY, bodyEdge: 'M800,1300 C790,1400 760,1470 760,1480 C860,1680 930,1880 960,2080', legs: null,
    top: ['#348a66', '#26704f', '#1a523a', '#0e3424', '#5ab08c', '#a8e4c8'],
    hatC: ['#9a5aae', '#7a3e90', '#5a2a6e', '#3e1a50'], lashes: 1, lips: '#c4283a', brow: '#4a2a1a',
    armL: 'M400,1250 C350,1380 320,1500 300,1590', handL: [298, 1600],
    armR: 'M792,1250 C840,1420 860,1560 870,1700', handR: [870, 1712],
    back: id => `<circle cx="880" cy="960" r="105" fill="#6a3a1e" stroke="${TK}" stroke-width="14"/><path d="M820,920 C850,880 900,880 930,910" stroke="#9a5a34" stroke-width="12" fill="none" opacity=".7" stroke-linecap="round"/><path d="M800,1000 C840,1040 900,1040 950,1010" stroke="#4a2410" stroke-width="10" fill="none"/>`,
    bodyIn: id => `<path d="M438,1470 C540,1500 650,1500 752,1470" stroke="#0e3424" stroke-width="16" fill="none" opacity=".6"/>
      ${[[470, 1560, 380, 2080], [560, 1560, 520, 2080], [640, 1560, 680, 2080], [720, 1560, 820, 2080]].map(([x1, y1, x2, y2]) => `<path d="M${x1},${y1} C${x1},${(y1 + y2) / 2} ${x2},${(y1 + y2) / 2} ${x2},${y2}" stroke="#0e3424" stroke-width="12" fill="none" opacity=".45" filter="url(#${id}S1)"/><path d="M${x1 - 14},${y1 + 20} C${x1 - 14},${(y1 + y2) / 2} ${x2 - 20},${(y1 + y2) / 2} ${x2 - 20},${y2}" stroke="#5ab08c" stroke-width="6" fill="none" opacity=".35" filter="url(#${id}S1)"/>`).join('')}
      <path d="M260,1980 C450,2010 750,2010 940,1980" stroke="#0a2418" stroke-width="40" opacity=".4" filter="url(#${id}S2)"/>`,
    front: id => `
      <path d="M436,1450 C530,1478 660,1478 756,1450 L762,1500 C660,1528 530,1528 430,1500Z" fill="#1a1a1a" stroke="${TK}" stroke-width="9" stroke-linejoin="round"/>
      <path d="M560,1470 C520,1440 480,1450 485,1485 C490,1515 530,1510 560,1490Z M630,1470 C670,1440 710,1450 705,1485 C700,1515 660,1510 630,1490Z" fill="#2a2a2a" stroke="${TK}" stroke-width="8" stroke-linejoin="round"/>
      <rect x="575" y="1462" width="40" height="36" rx="8" fill="#c49e36" stroke="${TK}" stroke-width="6"/>
      <path d="M440,1150 C490,1225 545,1252 595,1252 C645,1252 700,1225 750,1150 L770,1188 C725,1265 660,1300 595,1300 C530,1300 465,1265 420,1188Z" fill="#f6f0e4" stroke="${TK}" stroke-width="9" stroke-linejoin="round"/>
      ${[...Array(9)].map((_, i) => { const x = 440 + i * 39, y = 1210 + Math.sin(i / 8 * Math.PI) * 78; return `<path d="M${x - 16},${y + 6} A18,18 0 0 0 ${x + 20},${y + 6}" fill="#f6f0e4" stroke="${TK}" stroke-width="5"/><circle cx="${x + 2}" cy="${y + 10}" r="4" fill="#c8c0b0"/>`; }).join('')}
      <circle cx="595" cy="1326" r="34" fill="url(#${id}Btn)" stroke="${TK}" stroke-width="7"/><circle cx="595" cy="1326" r="15" fill="#2e8a6a" stroke="${TK}" stroke-width="4"/><circle cx="587" cy="1316" r="5" fill="#fff" opacity=".8"/>
      ${[1380, 1420].map(y => `<circle cx="595" cy="${y}" r="11" fill="url(#${id}Btn)" stroke="#3a1a10" stroke-width="4"/>`).join('')}
      <path d="M298,1600 C250,1640 240,1680 240,1700 M298,1600 C350,1640 360,1680 360,1700" stroke="#3a2214" stroke-width="10" fill="none"/><circle cx="298" cy="1600" r="44" fill="#261717"/>
      <path d="M210,1700 L390,1700 C402,1700 410,1710 408,1722 L392,1830 C390,1842 380,1850 368,1850 L232,1850 C220,1850 210,1842 208,1830 L192,1722 C190,1710 198,1700 210,1700Z" fill="#7a2a3a" stroke="${TK}" stroke-width="12" stroke-linejoin="round"/>
      <path d="M196,1730 C260,1760 340,1760 406,1730" stroke="#5a1a28" stroke-width="10" fill="none"/><circle cx="300" cy="1752" r="12" fill="#c49e36" stroke="${TK}" stroke-width="5"/>
      <path d="M210,1720 L380,1720" stroke="#b05468" stroke-width="6" opacity=".6"/>`,
    hat: id => `<circle cx="236" cy="930" r="17" fill="#f6f2ea" stroke="${TK}" stroke-width="5"/><circle cx="944" cy="930" r="17" fill="#f6f2ea" stroke="${TK}" stroke-width="5"/>
      ${[[300, 660], [360, 640], [420, 630]].map(([x, y]) => `<path d="M${x},${y} C${x - 30},${y + 20} ${x - 20},${y + 70} ${x + 20},${y + 60} C${x + 40},${y + 50} ${x + 20},${y + 20} ${x},${y + 30}" fill="#6a3a1e" stroke="${TK}" stroke-width="8" stroke-linejoin="round"/>`).join('')}
      <path d="M940,690 C930,620 860,590 790,590 C820,630 840,670 846,730 C880,720 912,708 940,690Z" fill="#6a3a1e" stroke="${TK}" stroke-width="9" stroke-linejoin="round"/>
      <g transform="rotate(-6,590,560)">
      <path d="M70,604 C200,540 420,520 600,520 C800,520 1010,540 1120,604 C1092,648 1006,666 900,656 C700,636 480,636 280,656 C176,666 96,646 70,604Z" fill="url(#${id}Hat)" stroke="${TK}" stroke-width="12" stroke-linejoin="round"/>
      <path d="M110,604 C300,562 500,552 640,554" stroke="#c48ad8" stroke-width="8" fill="none" opacity=".7"/>
      <path d="M200,646 C400,628 700,628 980,648" stroke="#2a1036" stroke-width="12" fill="none" opacity=".5" filter="url(#${id}S1)"/>
      <path d="M330,560 C320,380 440,318 600,318 C760,318 870,380 860,560Z" fill="url(#${id}Hat)" stroke="${TK}" stroke-width="12" stroke-linejoin="round"/>
      <path d="M380,500 C380,420 440,360 530,346" stroke="#d4aae6" stroke-width="10" fill="none" opacity=".75" stroke-linecap="round" filter="url(#${id}S1)"/>
      <path d="M334,500 C500,480 700,480 858,500 L860,556 C700,540 500,540 332,556Z" fill="#f0cce8" stroke="${TK}" stroke-width="8" stroke-linejoin="round"/>
      ${[[740, 500, '#e84a6a'], [790, 470, '#f4d040'], [835, 505, '#e84a6a'], [700, 520, '#f6f0f0']].map(([x, y, c]) => `<g transform="translate(${x},${y})">${[0, 72, 144, 216, 288].map(a => `<ellipse cx="0" cy="-20" rx="15" ry="22" fill="${c}" stroke="${TK}" stroke-width="5" transform="rotate(${a})"/>`).join('')}<circle r="11" fill="#f4c030" stroke="${TK}" stroke-width="4"/></g>`).join('')}
      <path d="M760,520 C740,560 700,580 670,575 C690,550 720,530 760,520Z" fill="#4a8a3a" stroke="${TK}" stroke-width="6" stroke-linejoin="round"/>
      <path d="M850,470 C900,330 980,230 1060,200 C1040,280 990,380 880,480Z" fill="#f2e6d4" stroke="${TK}" stroke-width="8" stroke-linejoin="round"/>
      <path d="M865,470 C920,360 980,280 1050,212" stroke="#b8a68e" stroke-width="5" fill="none"/>
      ${[0, 1, 2, 3, 4, 5].map(i => `<path d="M${900 + i * 25},${400 - i * 35} l${30},-10" stroke="#b8a68e" stroke-width="4"/>`).join('')}</g>`
  }, o));
}

// 25-12-2026: Chromium descoloca los difuminados (sombras de la ropa) dentro de un grupo inclinado (skew). Con IK.comba, cada pieza difuminada del tronco se inclina POR DENTRO del filtro.
function combaFix(s) { if (!s.includes('data-cb=')) return s; let cb = 0, prof = 0, en = -1, cab = -1; const T = q => `transform="translate(595,2000) matrix(1,0,${q},1,0,0) translate(-595,-2000)"`;
  return s.replace(/<\/?[a-zA-Z][^<>]*>/g, t => { const g = /^<g[\s>]/.test(t), fg = t === '</g>', sola = t.endsWith('/>');
    if (g && !sola) { prof++; const m = t.match(/data-cb="([-\d.]+)"/); if (m) { cb = +m[1]; en = prof; } else if (en > 0 && cab < 0 && t.includes('data-cab=')) cab = prof; return t; }
    if (fg) { if (prof === cab) cab = -1; if (prof === en) { en = -1; cb = 0; } prof--; return t; }
    if (en > 0 && cab < 0 && sola) { const f = t.match(/ filter="[^"]*"/); if (f) return `<g ${T(cb.toFixed(5))}><g${f[0]}><g ${T((-cb).toFixed(5))}>${t.replace(f[0], '')}</g></g></g>`; } return t; }); }
if (typeof window !== 'undefined') window.addEventListener('load', () => { if (typeof PJ82 === 'function') { const _p = PJ82; PJ82 = ch => combaFix(_p(ch)); } });
