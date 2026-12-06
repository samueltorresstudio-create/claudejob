// sc82.js — los planos animados del 82 «Las cabezas de cartón». Tiempos sacados de window.LINES (palabras de la voz).
// Cada plano: at() inicio, cam(t,T) → {p,l,fov,mood,hide,ink}, chars(t,T) → personajes, fx(t,T,cam,chars) → svg extra.
// Geografía: trinchera a lo largo de x, la cámara mira a −x, el enemigo queda a la DERECHA (−z). Árbol del francotirador en (5,−46).
(function (G) {
  const M = G.MOV, K = M.keys, E = M.E, N = M.noise, cl = M.cl, lerp = M.lerp, sp = M.spring;
  const FY = .13, HEADH = 1.2, STEP = [-0.6, .47, -0.78];
  const CROUCH = { hip: [0, 170], L: [-70, 0], R: [70, 0], kneeOut: .55, rotL: -10, rotR: 10 };
  const arms = (L, R, h = 'open') => ({ L: { d: L, hand: h }, R: { d: R || L, hand: h } });
  const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-zñ]/g, '');
  // tiempo de la palabra de la frase i que empieza por «s» (n-ésima aparición)
  const tw = (i, s, n = 0) => { const L = G.LINES[i]; let c = 0; for (const w of L.w) if (norm(w[2]).startsWith(norm(s)) && c++ === n) return w[0]; throw new Error('palabra ' + s + ' en ' + i); };
  const LT = i => G.LINES[i];
  const u01 = (t, a, b) => cl((t - a) / (b - a));
  // boca: abre y cierra con las sílabas mientras suena una palabra de los tramos [frase, desde palabra]
  function talk(t, spans) { for (const [i, from] of spans) { const L = LT(i); let on = from == null; for (const w of L.w) { if (!on && norm(w[2]).startsWith(norm(from))) on = true; if (on && t >= w[0] && t <= w[1] + .04) { const q = (t - w[0]) / Math.max(.12, w[1] - w[0]); return .35 + .65 * Math.abs(Math.sin(q * Math.PI * Math.max(1, Math.round(w[2].length / 3)))); } } } return 0; }
  const blink = (t, seed) => { const p = 2.6 + (seed % 3) * .7, x = (t + seed * 1.37) % p; return x < .11 ? 1 : 0; };
  const life = (t, seed, a = 1) => ({ head: [N(t * .7, seed) * 5 * a, N(t * .5, seed + 2) * 3 * a, N(t * .6, seed + 4) * 5 * a], lean: N(t * .4, seed + 6) * 2.5 * a });
  // ANDAR DE FRENTE (hacia la cámara): sin abrir las piernas a los lados; cadera que sube y baja, pies que se levantan por turnos, balanceo suave
  function walkF(ph, amp = 1) { const s = Math.sin(ph), c = Math.cos(ph);
    return { legIK: { hip: [6 * s * amp, 14 * amp * (1 - Math.abs(c)) ], L: [0, -60 * amp * Math.max(0, s)], R: [0, -60 * amp * Math.max(0, -s)], kneeOut: .25 }, lean: 0, rot: 2.2 * s * amp, head: [0, 4 * Math.abs(s) * amp, -3 * s * amp] }; }
  const P = (o, ...a) => Object.assign({}, o, ...a);
  // la cabeza de cartón (svg) con opciones; flip = 1 → 0 → −1 para darle la vuelta (vista de la nuca)
  const head = (o, sx = 1) => { const s = cabezaCarton(o); return sx === 1 ? s : `<g transform="translate(590,775) scale(${sx.toFixed(3)},1) translate(-590,-775)">${s}</g>`; };
  const shake = (c, t, t0, a = .06, d = 5) => { if (t < t0) return c; const k = a * Math.exp(-(t - t0) * d); c.p = [c.p[0], c.p[1] + k * Math.sin((t - t0) * 61), c.p[2] + k * Math.cos((t - t0) * 47)]; c.l = [c.l[0], c.l[1] + k * .6 * Math.sin((t - t0) * 53), c.l[2]]; return c; };
  const path = (t, a, b, pos, look, fov, ease) => M.camPath({ t0: a, t1: b, pos, look, fov, ease: ease || 'inOut' }, t);
  // punto del dibujo de un personaje → pantalla [x,y,S]
  function pt(cam, ch, x, y) { const f = proj(cam, ch.foot), u = proj(cam, [ch.foot[0], ch.foot[1] + 1, ch.foot[2]]); const S = Math.hypot(u[0] - f[0], u[1] - f[1]) * (ch.H || 1.6) / 1700; const pv = ch.pivot || [595, 2100];
    const a = (ch.rot || 0) * Math.PI / 180, dx = ((ch.flip ? -1 : 1) * (x - pv[0])) * S, dy = (y - pv[1]) * S; return [f[0] + dx * Math.cos(a) - dy * Math.sin(a), f[1] + dx * Math.sin(a) + dy * Math.cos(a), S]; }
  // inversa de pt: punto de pantalla → punto del dibujo del personaje
  function ptInv(cam, ch, sx, sy) { const f = proj(cam, ch.foot), u = proj(cam, [ch.foot[0], ch.foot[1] + 1, ch.foot[2]]); const S = Math.hypot(u[0] - f[0], u[1] - f[1]) * (ch.H || 1.6) / 1700; const pv = ch.pivot || [595, 2100];
    const a = -(ch.rot || 0) * Math.PI / 180, X = sx - f[0], Y = sy - f[1], dx = X * Math.cos(a) - Y * Math.sin(a), dy = X * Math.sin(a) + Y * Math.cos(a); return [pv[0] + (ch.flip ? -1 : 1) * dx / S, pv[1] + dy / S]; }
  function reach(cam, ch, side, sx, sy) { const want = ptInv(cam, ch, sx, sy), pr = probe(ch.who, side), C0 = cuerpo(CAST82[ch.who].tipo, {}), k = Math.min(1, C0.sy * 1.15), dy = want[1] - pr[1];
    return [(side === 'L' ? -1 : 1) * (want[0] - pr[0]), dy > 0 ? dy / k : dy]; }
  // posición de la mano en el dibujo (con el tamaño del cuerpo)
  // posición REAL de la mano: se mide una vez por personaje con una sonda (prop invisible) y luego es lineal en d
  const HOFF = {};
  function probe(who, side) { const k = who + side; if (HOFF[k]) return HOFF[k]; if (!ACT.PROP.__probe) ACT.PROP.__probe = () => '<circle id="__pb" r="2" fill="red"/>';
    const d = [0, 0], pose = side === 'L' ? { L: { d, hand: 'fist', prop: '__probe', ps: 1, front: 1 }, R: { d: [-10, 470] } } : { R: { d, hand: 'fist', prop: '__probe', ps: 1, front: 1 }, L: { d: [-10, 470] } };
    const g = document.createElementNS('http://www.w3.org/2000/svg', 'g'); g.innerHTML = PJ82({ who, pose }); const sv = document.getElementById('L'); sv.appendChild(g);
    const c = g.querySelector('#__pb'), m = c.getCTM(), r = sv.getCTM().inverse().multiply(m); sv.removeChild(g); return HOFF[k] = [r.e, r.f]; }
  function hand(ch, side) { const d = (ch.pose && ch.pose[side] && ch.pose[side].d) || [-10, 470], C = cuerpo(CAST82[ch.who].tipo, {}), k = Math.min(1, C.sy * 1.15), o = probe(ch.who, side);
    return [o[0] + (side === 'L' ? -d[0] : d[0]), o[1] + (d[1] > 0 ? d[1] * k : d[1])]; }
  // objeto sujeto por la mano: svg en coords propias (ancla ax,ay), escala relativa al personaje
  function held(cam, ch, side, svg, ax, ay, sc = HEADH / 1.6, rot = 0, off = [0, 0]) { const h = hand(ch, side), [x, y, S] = pt(cam, ch, h[0] + off[0], h[1] + off[1]);
    return `<g transform="translate(${x.toFixed(1)},${y.toFixed(1)}) rotate(${rot.toFixed(1)}) scale(${(S * sc * (ch.H || 1.6) / 1.6).toFixed(4)}) translate(${-ax},${-ay})">${svg}</g>`; }
  function burst(x, y, r, n = 14) { let p = ''; for (let i = 0; i < n; i++) { const a = i / n * 6.283, rr = i % 2 ? r * .45 : r; p += (i ? 'L' : 'M') + (x + Math.cos(a) * rr).toFixed(1) + ',' + (y + Math.sin(a) * rr).toFixed(1); }
    return `<path d="${p}Z" fill="#fff3b0" stroke="#1a1210" stroke-width="8" stroke-linejoin="round"/><circle cx="${x}" cy="${y}" r="${r * .3}" fill="#ffffff"/>`; }
  const glint = (x, y, r, a = 1) => `<g opacity="${a.toFixed(2)}"><circle cx="${x}" cy="${y}" r="${r * .9}" fill="#fff6c8" opacity=".35"/><path d="M${x - r * 2.2},${y} L${x - r * .2},${y - r * .2} L${x},${y - r * 2.2} L${x + r * .2},${y - r * .2} L${x + r * 2.2},${y} L${x + r * .2},${y + r * .2} L${x},${y + r * 2.2} L${x - r * .2},${y + r * .2}Z" fill="#ffffff"/><circle cx="${x}" cy="${y}" r="${r * .35}" fill="#fffbe8"/></g>`;
  function armIn(x, y, ang, sc = 1, brush = 0) { const a = ang * Math.PI / 180, dx = Math.cos(a), dy = Math.sin(a), k = 1;
    let b = brush ? `<path d="M${x - dx * 10},${y - dy * 10} L${x - dx * 120},${y - dy * 120}" stroke="#1a1210" stroke-width="34" stroke-linecap="round"/><path d="M${x - dx * 20},${y - dy * 20} L${x - dx * 112},${y - dy * 112}" stroke="#2a1c18" stroke-width="22" stroke-linecap="round"/><path d="M${x},${y} L${x + dx * 110},${y + dy * 110}" stroke="#1a1210" stroke-width="40" stroke-linecap="round"/><path d="M${x},${y} L${x + dx * 110},${y + dy * 110}" stroke="#a87a4a" stroke-width="26" stroke-linecap="round"/>` : '';
    const hx = x + dx * (brush ? 130 : 40), hy = y + dy * (brush ? 130 : 40);
    return b + `<g stroke="#1a1210" stroke-linejoin="round" stroke-linecap="round"><path d="M${hx + dx * 70},${hy + dy * 70} L${hx + dx * 1400},${hy + dy * 1400}" stroke-width="210"/><path d="M${hx + dx * 70},${hy + dy * 70} L${hx + dx * 1400},${hy + dy * 1400}" stroke="#6b6a3c" stroke-width="186"/>
      <circle cx="${hx}" cy="${hy}" r="70" fill="#f2d9c4" stroke-width="12"/></g>`; }
  const flash = a => a > 0 ? `<rect width="1080" height="1920" fill="#fffbe8" opacity="${cl(a).toFixed(2)}"/>` : '';
  const black = a => a > 0 ? `<rect width="1080" height="1920" fill="#000" opacity="${cl(a).toFixed(2)}"/>` : '';
  // fusil en las manos (ACT.PROP.rifle): at = punto del dibujo, ang en grados (más de 90 = mirando a la izquierda)
  function gun(cam, c, at, ang, ps, kick = 0) { const [hx, hy, S] = pt(cam, c, at[0], at[1]), fl = Math.abs(ang) > 90;
    return `<g transform="translate(${hx},${hy}) rotate(${fl ? ang - 180 : ang}) scale(${(fl ? -1 : 1) * S * ps},${S * ps}) translate(${-150 - kick},0)">${ACT.PROP.rifle(1)}</g>`; }
  // mira telescópica (máscara negra con retícula)
  const SCOPE = `<defs><mask id="sm"><rect width="1080" height="1920" fill="white"/><circle cx="540" cy="900" r="470" fill="black"/></mask></defs>
    <rect width="1080" height="1920" fill="#0a0806" mask="url(#sm)"/><circle cx="540" cy="900" r="470" fill="none" stroke="#1a1210" stroke-width="30"/>
    <circle cx="540" cy="900" r="440" fill="none" stroke="#000" stroke-width="40" opacity=".35"/>
    <path d="M70,900 H460 M620,900 H1010 M540,430 V820 M540,980 V1370" stroke="#111" stroke-width="7"/><circle cx="540" cy="900" r="6" fill="#c0281c"/>`;
  // puntos fijos del mundo
  const CRATE = [-1.6, .5, .5], TREE_SCOPE = [6.3, 2.95, -46.0], SNIP = [6.55, 2.09, -46.0];   // al LADO del tronco (r .75 en 5,−46), nunca delante ni encima
  const sniper = (t, o = {}) => P({ who: 'fra', id: 'fr', foot: SNIP, face: 'k_chulo', look: [-22, 4], head: [-6, 0, 4], legIK: CROUCH, blink: blink(t, 5), pose: { L: { d: [-420, -180], hand: 'fist' }, R: { d: [-120, -150], hand: 'fist' } } }, o);
  const sniperGun = (cam, c, kick = 0, ang = 180) => gun(cam, c, [540, 760], ang, 1.3, kick);

  const SH = [
    // 1 · GANCHO: de noche, pinta la cara de la cabeza de cartón a la luz de la vela
    { n: 'pinta', at: () => 0,
      cam: (t, T) => P(path(t, T.t0, T.t1 + .3, [[3.7, 1.3, .45], [3.4, 1.28, .44]], [[-1.3, .88, .25], [-1.32, .88, .27]], [40, 39], 'lin'), { mood: 'noche' }),
      chars: (t, T) => { const r = E.inOut(u01(t, T.t0 + .25, T.t1 - .35)), st = Math.sin(t * 6.5);
        return [P({ who: 'tit', id: 't', foot: [-1.0, FY, -0.05], face: 'k_decidido2', lean: -4, head: [-4 + st * 1.5, 8, -8], look: [-18, 10], blink: blink(t, 1),
          pose: { L: { d: [260, -120], hand: 'fist', front: 1 }, R: { d: [-60, 300], hand: 'open' } } }),
          { svg: head({ id: 'h', face: 'k_chulo', stick: 300, cap: 0, bags: 0, reveal: r }), id: 'hh', foot: CRATE, pivot: [590, 1430], H: HEADH, rv: r }]; },
      // el pincel: punta en el trazo que se está pintando y la mano del soldado colocada en el mango (se recalcula la pose con la cámara)
      fx: (t, T, cam, C) => { const ti = C[0], h = C[1], tp = paintFace('k_chulo', h.rv, 'x').tip, [x, y, S] = pt(cam, h, tp[0], tp[1] + 10);
        const L = 520 * S, ang = (10 + 8 * Math.sin(t * 7)) * Math.PI / 180, hx = x + L * Math.cos(ang), hy = y + L * Math.sin(ang);
        const want = ptInv(cam, ti, hx, hy), pr = probe(ti.who, 'L'), C0 = cuerpo(CAST82[ti.who].tipo, {}), k = Math.min(1, C0.sy * 1.15), dy = want[1] - pr[1];
        ti.pose.L.d = [-(want[0] - pr[0]), dy > 0 ? dy / k : dy];
        const ex = x + L * 1.3 * Math.cos(ang), ey = y + L * 1.3 * Math.sin(ang), w = Math.max(5, 60 * S);
        return `<g stroke-linecap="round"><path d="M${x},${y} L${ex},${ey}" stroke="#1a1210" stroke-width="${w * 1.5}"/><path d="M${x + (ex - x) * .12},${y + (ey - y) * .12} L${ex},${ey}" stroke="#a87a4a" stroke-width="${w}"/>
          <path d="M${x},${y} L${x + (ex - x) * .12},${y + (ey - y) * .12}" stroke="#2a1c18" stroke-width="${w * 1.2}"/></g>`; } },
    // 2 · el francotirador en su árbol, de noche: brillo de la mira
    { n: 'arbolN', at: () => tw(0, 'francotirador'),
      cam: (t, T) => P(path(t, T.t0, T.t1, [[9.0, 3.5, -38.5], [8.4, 3.3, -39.6]], [[5.6, 3.2, -46], [5.8, 3.0, -46]], [38, 34]), { mood: 'noche' }),
      chars: t => [sniper(t)],
      fx: (t, T, cam, C) => { const c = C[0], g = sniperGun(cam, c), q = pt(cam, c, 540 - 230, 715); return g + glint(q[0], q[1], 26 + 10 * Math.sin(t * 9), .55 + .45 * Math.abs(Math.sin(t * 4))); } },
    // 3 · el sargento llega andando de frente y le arranca la cabeza; grita la frase
    { n: 'sargento', at: () => LT(1).t0 - .1,
      cam: (t, T) => { const a = tw(1, 'nos'); const c = t < a ? path(t, T.t0, a, [[5.6, 1.55, .6], [5.2, 1.5, .5]], [[-1.0, 1.05, 0], [-1.1, 1.1, -0.05]], [42, 40])
        : path(t, a, T.t1, [[5.2, 1.5, .5], [3.4, 1.55, .15]], [[-1.1, 1.1, -0.05], [-1.3, 1.35, -0.1]], [40, 38], 'out'); return shake(P(c, { mood: 'noche' }), t, tw(1, 'arranca') + .15, .05); },
      chars: (t, T) => { const ta = tw(1, 'arranca'), w = u01(t, T.t0, ta - .1), we = E.out(w), x = lerp(-2.4, -1.05, we), wk = w < 1 ? walkF(t * 9.5, 1 - w * .4) : null;
        const grab = E.back(u01(t, ta - .05, ta + .3)), tk = talk(t, [[1, 'nos']]), rab = (t * 5 | 0) % 2 ? 'k_rabia' : 'k_rabia2';
        const sar = P({ who: 'sar', id: 's', foot: [x, FY, -0.6], face: tk > 0 ? rab : 'k_rabia2', talk: tk, blink: blink(t, 2), look: [-12, 0] }, life(t, 2), wk || {},
          { lean: (wk ? wk.lean : 0) - 5 * grab, rot: wk ? wk.rot : 0, pose: { L: { d: [lerp(-60, 120, grab), lerp(400, -650, grab)], hand: grab > .5 ? 'fist' : 'open' }, R: { d: [-260 * grab, lerp(470, -90, grab)], hand: 'open' } } });
        const tit = P({ who: 'tit', id: 't', foot: [-1.7, FY, 0.5], face: grab > .3 ? 'k_deadpan' : 'k_decidido2', look: [grab > .3 ? 14 : -4, grab > .3 ? -6 : 14], blink: blink(t, 1) }, life(t, 1),
          { pose: grab < .3 ? { L: { d: [-170, -60], hand: 'open', front: 1 }, R: { d: [-170, -60], hand: 'open', front: 1 } } : arms([-120, 150], [120, 150]) });
        const L = [tit, sar]; L.held = grab < .3 ? [tit, 'L', 1, [115, -40]] : [sar, 'L', -1, [0, 0]]; return L; },
      fx: (t, T, cam, C) => { const [ch, side, , off] = C.held, sh = side && ch.who === 'sar' ? Math.sin(t * 22) * 5 * (talk(t, [[1, 'nos']]) > 0) : 0;
        return held(cam, ch, side, head({ id: 'h', face: 'k_chulo', stick: false, cap: 0, bags: 0 }), 590, ch.who === 'sar' ? 1130 : 775, HEADH / 1.6, -12 + sh, off); } },
    // 4 · ni levanta la vista; recupera la cabeza sin mirar y suelta la frase
    { n: 'vista', at: () => LT(2).t0 - .1,
      cam: (t, T) => P(path(t, T.t0, T.t1, [[4.2, 1.5, .25], [3.7, 1.45, .2]], [[-1.4, 1.15, -0.1], [-1.4, 1.18, -0.08]], [42, 40]), { mood: 'noche' }),
      chars: (t, T) => { const tq = tw(2, 'quiere'), take = E.inOut(u01(t, T.t0 + .5, T.t0 + 1.2)), up = E.out(u01(t, tq - .25, tq + .1)), tk = talk(t, [[2, 'quiere']]);
        const tit = P({ who: 'tit', id: 't', foot: [-1.7, FY, 0.5], face: up > .5 ? 'k_decidido2' : 'k_deadpan', talk: tk, blink: blink(t, 1), look: [lerp(0, 16, up), lerp(18, -4, up)] }, life(t, 1),
          { head: [0, lerp(14, 0, up), 0], pose: take < 1 ? { L: { d: [lerp(-120, 300, Math.sin(take * Math.PI)), lerp(150, -200, Math.sin(take * Math.PI))], hand: 'open' }, R: { d: [120, 150], hand: 'open' } }   : { L: { d: [-170, -60], hand: 'open', front: 1 }, R: { d: [-170, -60], hand: 'open', front: 1 } } });
        const sur = t > tw(2, 'dar') ? 'k_sorpresa2' : 'k_rabia2';
        const sar = P({ who: 'sar', id: 's', foot: [-1.05, FY, -0.6], face: sur, blink: blink(t, 2), look: [-14, 6] }, life(t, 2), { pose: { L: { d: [lerp(120, -10, take), lerp(-650, 470, take)], hand: 'fist' }, R: { d: [-120, 300], hand: 'open' } } });
        const L = [sar, tit]; L.held = take < .5 ? [sar, 'L', 1, [0, 0]] : [tit, 'L', 1, [115, -40]]; return L; },
      fx: (t, T, cam, C) => { const [ch, side, , off] = C.held; return held(cam, ch, side, head({ id: 'h', face: 'k_chulo', stick: false, cap: 0, bags: 0 }), 590, ch.who === 'sar' ? 1130 : 775, HEADH / 1.6, -12, off); } },
    // 5 · primer plano de la cabeza: gorra, ojeras y cigarro
    { n: 'gorra', at: () => LT(3).t0 - .1,
      // plano abierto: el soldado entero le pone la gorra, le pinta las ojeras y le mete el cigarro con SU mano
      cam: (t, T) => P(path(t, T.t0, T.t1, [[-5.3, 1.2, .1], [-5.0, 1.2, .12]], [[-1.2, 1.05, .2], [-1.22, 1.05, .2]], [42, 40], 'lin'), { mood: 'noche' }),
      chars: (t, T) => { const tg = tw(3, 'gorra'), to = tw(3, 'ojeras'), tc = tw(3, 'cigarro'), cp = E.out(u01(t, tg - .9, tg + .3)), cg = E.out(u01(t, tc - .2, tc + .2));
        const tit = P({ who: 'tit', id: 't', foot: [-1.0, FY, -0.05], face: t > tc + .5 ? 'k_contento' : 'k_decidido2', lean: -4, look: [18, 10], blink: blink(t, 1) }, life(t, 1, .6),
          { pose: { R: { d: [60, 380], hand: 'fist', front: 1 }, L: { d: [-60, 300], hand: 'open' } } });
        return [tit, { svg: head({ id: 'h', face: 'k_chulo', stick: 300, cap: cp, bags: E.inOut(u01(t, to - .1, to + .35)), cig: t > tc - .2 ? 1 : 0, cigIn: cg }, -1), id: 'hh', foot: CRATE, pivot: [590, 1430], H: HEADH, cp, cg }]; },
      fx: (t, T, cam, C) => { const ti = C[0], h = C[1], tg = tw(3, 'gorra'), to = tw(3, 'ojeras'), tc = tw(3, 'cigarro'), rest = [60, 380];
        const env = (a0, a1, b0, b1) => E.inOut(u01(t, a0, a1)) * (1 - E.inOut(u01(t, b0, b1)));
        const eCap = (t < tg - .55 ? E.inOut(u01(t, tg - .9, tg - .55)) : 1) * (1 - E.inOut(u01(t, tg + .35, tg + .7))), eBr = env(to - .7, to - .25, to + .35, to + .7), eCg = env(tc - .6, tc - .2, tc + .3, tc + .7);
        let tgt = null, w = 0, o = '';
        if (eCap > 0) { const [x, y] = pt(cam, h, 580, 420 - (1 - h.cp) * 500); tgt = [x + 10, y + 5]; w = eCap; }
        else if (eBr > 0) { const [x, y, S] = pt(cam, h, 710 - 130 * Math.sin(t * 9), 915), L = 520 * S, ang = 168 * Math.PI / 180; tgt = [x + L * Math.cos(ang), y + L * Math.sin(ang)]; w = eBr;
          const ex = x + L * 1.3 * Math.cos(ang), ey = y + L * 1.3 * Math.sin(ang), bw = Math.max(5, 60 * S);
          o = `<g stroke-linecap="round" opacity="${cl(eBr * 3).toFixed(2)}"><path d="M${x},${y} L${ex},${ey}" stroke="#1a1210" stroke-width="${bw * 1.5}"/><path d="M${x + (ex - x) * .12},${y + (ey - y) * .12} L${ex},${ey}" stroke="#a87a4a" stroke-width="${bw}"/><path d="M${x},${y} L${x + (ex - x) * .12},${y + (ey - y) * .12}" stroke="#2a1c18" stroke-width="${bw * 1.2}"/></g>`; }
        else if (eCg > 0) { const [x, y] = pt(cam, h, 1180 - (640 + 200 + (1 - h.cg) * 420), 985); tgt = [x - 8, y]; w = eCg; }
        if (tgt) { const d = reach(cam, ti, 'R', tgt[0], tgt[1]); ti.pose.R.d = [lerp(rest[0], d[0], w), lerp(rest[1], d[1], w)]; }
        // en este contraplano la cabeza de cartón está más cerca que el soldado: el puño se dibuja delante
        if (tgt && w > .05) { const hh = hand(ti, 'R'), q = pt(cam, ti, hh[0], hh[1]), r = 46 * q[2]; o += `<circle cx="${q[0].toFixed(1)}" cy="${q[1].toFixed(1)}" r="${r.toFixed(1)}" fill="#f2d9c4" stroke="#1a1210" stroke-width="${(9 * q[2] + 3).toFixed(1)}" opacity="${cl(w * 4).toFixed(2)}"/>`; }
        return o; } },
    // 6 · le clava el palo y se guarda la varilla
    { n: 'palo', at: () => LT(4).t0 - .1,
      cam: (t, T) => P(path(t, T.t0, T.t1, [[3.9, 1.45, .45], [3.4, 1.4, .38]], [[-1.2, 1.2, .5], [-1.2, 1.25, .5]], [42, 40]), { mood: 'noche' }),
      chars: (t, T) => { const tp = tw(4, 'palo'), tv = tw(4, 'varilla'), g = E.back(u01(t, tp - .1, tp + .35)), v = u01(t, tv - .2, tv + .6), pk = E.inOut(u01(t, tv + .5, tv + 1.1));
        const tit = P({ who: 'tit', id: 't', foot: [-1.2, FY, 0.25], face: 'k_decidido2', blink: blink(t, 1), look: [t < tv ? -10 : 10, t < tv ? -12 : 6] }, life(t, 1),
          { pose: { L: { d: [150, lerp(-60, -260, g)], hand: 'fist' }, R: { d: pk > 0 ? [lerp(-60, -200, pk), lerp(-120, -150, pk)] : [lerp(-10, -60, v), lerp(470, -120, E.out(v))], hand: 'fist' } } });
        const L = [tit]; L.st = 120 + 640 * g; L.pk = pk; L.v = v; return L; },
      fx: (t, T, cam, C) => { const c = C[0], s = C.st; let o = held(cam, c, 'L', head({ id: 'h', face: 'k_chulo', stick: s, cap: 1, bags: 1, cig: 1 }), 590, 1130 + s * .85, HEADH / 1.6, -4, [-40, 0]);
        if (C.v > 0 && C.pk < .98) { const h = hand(c, 'R'), [x, y, S] = pt(cam, c, h[0], h[1]); o += `<g transform="translate(${x},${y}) rotate(${lerp(-70, -95, C.pk)}) scale(${S * 1.4})"><path d="M-260,0 L320,0" stroke="#1a1210" stroke-width="22" stroke-linecap="round"/><path d="M-260,0 L320,0" stroke="#b9a07a" stroke-width="10" stroke-linecap="round"/></g>`;
          const tv = tw(4, 'recta'); if (t > tv - .2) { const g2 = pt(cam, c, h[0] + 60, h[1] - 300); o += glint(g2[0], g2[1], 22, Math.sin(u01(t, tv - .2, tv + .5) * Math.PI)); } }
        return o; } },
    // 7 · de día: «el titiritero»; los compañeros se ríen
    { n: 'titiritero', at: () => LT(5).t0 - .1,
      cam: (t, T) => P(path(t, T.t0, T.t1, [[6.9, 1.55, .36], [6.1, 1.5, .3]], [[-0.7, 1.05, 0], [-0.6, 1.1, -0.05]], [46, 43]), { mood: 'dia' }),
      chars: (t, T) => { const lg = Math.abs(Math.sin(t * 9)), tt = tw(5, 'titiritero');
        const tit = P({ who: 'tit', id: 't', foot: [1.4, FY, .25], face: 'k_deadpan', look: [14, -4], blink: blink(t, 1) }, life(t, 1), { pose: { L: { d: [150, -300], hand: 'fist' }, R: { d: [-10, 470] } } });
        const gor = P({ who: 'gor', id: 'g', foot: STEP, face: 'k_contento', talk: t > tt - .3 ? .4 + .6 * lg : 0, lean: 6 + 3 * lg, head: [0, 4 * lg, 8], look: [-14, 0] }, { pose: { L: { d: [-420, -160 - 40 * lg], hand: 'open' }, R: { d: [120, 200], hand: 'fist' } } });
        const baj = P({ who: 'baj', id: 'b', foot: [-2.6, FY, -0.2], face: 'k_contento', talk: t > tt ? .3 + .7 * Math.abs(Math.sin(t * 11)) : 0, lean: -4, head: [0, 3 * lg, -6], look: [-10, 0], blink: blink(t, 4) }, { pose: arms([60, 300], [-60, 300]) });
        return [tit, gor]; },
      fx: (t, T, cam, C) => held(cam, C[0], 'L', head({ id: 'h', face: 'k_chulo', stick: 700, cap: 1, bags: 1, cig: 1 }), 590, 1130 + 700 * .85, HEADH / 1.6, 0, [-40, 0]) },
    // 8 · el gordo: «Oye, titiritero, ¿le ponemos también nombre?»
    { n: 'nombre', at: () => LT(6).t0 - .1,
      cam: (t, T) => P(path(t, T.t0, T.t1, [[3.2, 1.45, -0.15], [2.8, 1.45, -0.2]], [[-0.8, 1.35, -0.3], [-0.8, 1.38, -0.3]], [42, 39]), { mood: 'dia' }),
      chars: (t, T) => { const lg = Math.abs(Math.sin(t * 9));
        return [P({ who: 'gor', id: 'g', foot: STEP, face: 'k_contento', talk: talk(t, [[6, null]]), blink: blink(t, 3), look: [12, 0], lean: 3 * lg, head: [0, 2 * lg, -4] }, life(t, 3), { pose: { L: { d: [-60, 300], hand: 'open' }, R: { d: [-260, -260 - 30 * lg], hand: 'open' } } }),
          P({ who: 'baj', id: 'b', foot: [-3.4, FY, 0.05], face: 'k_contento', talk: .3 + .6 * Math.abs(Math.sin(t * 10)), lean: -4, head: [0, 3 * lg, -6], look: [-10, 0] }, { pose: arms([60, 300], [-60, 300]) })]; } },
    // 9 · al otro lado: el francotirador, tranquilo, al pie del árbol (cámara que gira a su alrededor)
    { n: 'sniper', at: () => LT(7).t0 - .1,
      cam: (t, T) => P(path(t, T.t0, tw(7, 'mirar'), [[9.6, 3.6, -38.6], [8.8, 3.3, -39.4], [7.6, 3.1, -40.2]], [[5.6, 3.3, -46], [5.9, 3.0, -46], [6.1, 2.95, -46]], [40, 36]), { mood: 'tarde' }),
      chars: (t, T) => [sniper(t, { face: t > tw(7, 'facil') ? 'k_contento' : 'k_chulo', head: [-6, 0, 4 + 3 * N(t, 9)] })],
      fx: (t, T, cam, C) => sniperGun(cam, C[0]) },
    // 10 · por la mira: el borde de la trinchera… y esperar
    { n: 'mira', at: () => tw(7, 'mirar'),
      cam: (t, T) => { const u = E.inOut(u01(t, T.t0, T.t1)); return { p: [6.45, 3.35, -45.7], l: [lerp(.6, -1.0, u), 2.9 + .07 * Math.sin(t * 1.3) + .03 * Math.sin(t * 3.1), lerp(-1.3, -1.2, u)], fov: 3.2, mood: 'tarde', hide: ['amapolas', 'tallos', 'matas', 'alambradas'], ink: .00012 }; },
      chars: () => [], fx: () => SCOPE },
    // 11 · enciende el cigarro y levanta la cabeza despacito
    { n: 'levanta', at: () => LT(8).t0 - .1,
      cam: (t, T) => P(path(t, T.t0, tw(8, 'humo'), [[4.4, 1.15, .45], [4.0, 1.2, .4]], [[-0.6, 1.85, -0.7], [-0.6, 2.15, -0.75]], [44, 41]), { mood: 'tarde' }),
      chars: (t, T) => { const tl = tw(8, 'levanta'), r = E.inOut(u01(t, tl - .1, tw(8, 'humo') + .4));
        return [P({ who: 'tit', id: 't', foot: [-0.35, .47, -0.3], face: r > 0 ? 'k_esfuerzo2' : 'k_decidido2', look: [-8, -14], blink: blink(t, 1), head: [0, 0, -6] }, life(t, 1, .5),
          { pose: { L: { d: [lerp(-120, -220, r), lerp(-200, -520, r)], hand: 'fist' }, R: { d: [lerp(-40, -120, r), lerp(-160, -480, r)], hand: 'fist' } } }),
          { svg: head({ id: 'h', face: 'k_chulo', cig: 2, smoke: t * .45, stick: 1800, cap: 1, bags: 1 }), id: 'hh', foot: [-0.65, lerp(1.2, 1.6, r), -0.85], pivot: [590, 2930], H: HEADH }]; },
      fx: (t, T, cam, C) => { const te = tw(8, 'enciende'), w = E.inOut(u01(t, te - .6, te - .2)) * (1 - E.inOut(u01(t, te + .6, te + 1.0))); if (w <= 0) return '';
        const ti = C[0], [x, y, S] = pt(cam, C[1], 840, 990), k = S * 4.5, mx = x + 70 * k, my = y + 30 * k;          // la cerilla en la mano del soldado, la llama en la punta del cigarro
        const d = reach(cam, ti, 'R', mx + 30 * k, my + 10 * k), rest = ti.pose.R.d; ti.pose.R.d = [lerp(rest[0], d[0], w), lerp(rest[1], d[1], w)];
        const lit = u01(t, te - .1, te + .1), fl = 1 + .15 * Math.sin(t * 40), g = lit * (1 - u01(t, te + .1, te + .5));
        return `<g opacity="${cl(w * 3).toFixed(2)}"><circle cx="${x}" cy="${y}" r="${(60 * k * g).toFixed(1)}" fill="#ffd060" opacity="${(.55 * g).toFixed(2)}"/>
          <path d="M${mx + 30 * k},${my + 10 * k} L${x + 6 * k},${y}" stroke="#1a1210" stroke-width="${(8 * k).toFixed(1)}" stroke-linecap="round"/><path d="M${mx + 30 * k},${my + 10 * k} L${x + 6 * k},${y}" stroke="#e8c890" stroke-width="${(5 * k).toFixed(1)}" stroke-linecap="round"/>
          <g transform="translate(${x + 4 * k},${y}) scale(${(k * fl).toFixed(3)})"><path d="M0,0 c-14,-16 -6,-36 6,-48 c6,18 18,26 8,48z" fill="#ffb02a" stroke="#1a1210" stroke-width="3"/><path d="M3,-4 c-5,-8 -2,-18 3,-24 c3,9 8,14 3,24z" fill="#fff2b0"/></g>
          <circle cx="${mx + 30 * k}" cy="${my + 10 * k}" r="${(16 * k).toFixed(1)}" fill="#f2d9c4" stroke="#1a1210" stroke-width="${(3 * k).toFixed(1)}"/></g>`; } },
    // 12 · por la mira: asoma una cabeza con gorra y humo… el francotirador la tiene
    { n: 'mira2', at: () => tw(8, 'humo'),
      cam: (t, T) => { const u = E.inOut(u01(t, T.t0, T.t1)); return { p: [6.45, 3.35, -45.7], l: [lerp(-1.0, -0.62, u), lerp(2.9, 2.55, u), lerp(-1.2, -0.9, u)], fov: 3.2, mood: 'tarde', hide: ['amapolas', 'tallos', 'matas', 'alambradas'], ink: .00012 }; },
      chars: (t, T) => [{ svg: head({ id: 'h', face: 'k_chulo', cig: 2, smoke: t * .45, stick: 1800, cap: 1, bags: 1 }), id: 'hh', foot: [-0.65, lerp(1.55, 1.62, u01(t, T.t0, T.t1)), -0.85], pivot: [590, 2930], H: HEADH }],
      fx: () => SCOPE },
    // 13 · ¡PAM!: la cabeza sale volando hacia atrás y él grita
    { n: 'pam', at: () => LT(9).t0 - .05,
      cam: (t, T) => shake(P(path(t, T.t0, T.t1, [[5.0, 1.25, .6], [4.4, 1.2, .55]], [[-0.6, 2.0, -0.7], [-0.7, 1.7, -0.3]], [46, 44], 'out'), { mood: 'tarde' }), t, T.t0 + .05, .12, 3.5),
      chars: (t, T) => { const u = u01(t, T.t0 + .05, T.t0 + 1.0), uf = E.out(u), tg = tw(9, 'grita'), gr = t > tg - .1 ? 1 : 0;
        const hd = { svg: head({ id: 'h', face: 'k_chulo', cig: 0, holes: 1, stick: false, cap: u < .2 ? 1 : 0, bags: 1 }), id: 'hh', foot: [lerp(-0.6, -1.2, uf), 2.3 + 1.2 * Math.sin(u * Math.PI * .8) - 2.0 * u * u, lerp(-0.85, 0.7, uf)], pivot: [590, 775], H: HEADH, rot: -35 - 540 * uf };
        const tit = P({ who: 'tit', id: 't', foot: [-0.3, .47, -0.72], face: 'k_grito', talk: gr ? .6 + .4 * Math.abs(Math.sin(t * 13)) : .3, head: [10, -10 - 6 * gr, 10], lean: 10 + 4 * gr * Math.sin(t * 20), look: [10, -8] },
          { pose: { L: { d: [-200, -320 - 60 * gr], hand: 'open' }, R: { d: [-60, -200 - 60 * gr], hand: 'open' } }, legIK: { hip: [20, 90], L: [-70, 0], R: [70, -40], kneeOut: .55 } });
        return [tit, hd]; },
      fx: (t, T, cam, C) => { const t0 = T.t0 + .05, a = u01(t, t0, t0 + .35); let o = flash(1 - u01(t, t0, t0 + .12));
        if (a < 1) { const [x, y] = proj(cam, [-0.6, 2.35, -0.85]); o = burst(x + 30, y - 40, 120 * (1 + a)) + [...Array(9)].map((_, i) => { const an = -2.4 + i * .35, d = (120 + i * 18) * (1 + 2.2 * a); return `<rect x="${x + Math.cos(an) * d}" y="${y + Math.sin(an) * d + 300 * a * a}" width="34" height="18" rx="4" fill="#e0c89c" stroke="#1a1210" stroke-width="5" transform="rotate(${i * 37 + 400 * a},${x + Math.cos(an) * d},${y + Math.sin(an) * d})"/>`; }).join('') + o; }
        // la gorra sale despedida por su lado
        const ug = u01(t, t0 + .1, t0 + 1.3); if (ug > 0 && ug < 1) { const [x, y, S] = proj(cam, [-0.6 + .5 * ug, 2.5 + 1.0 * Math.sin(ug * Math.PI) - .9 * ug, -0.85 - .2 * ug]).concat([1]); o += `<g transform="translate(${x},${y}) rotate(${300 * ug}) scale(.28) translate(-590,-520)">${gorra()}</g>`; }
        return o; } },
    // 14 · el francotirador sonríe… y recarga
    { n: 'sonrie', at: () => LT(10).t0 - .1,
      cam: (t, T) => P(path(t, T.t0, T.t1, [[8.4, 3.3, -40.6], [8.0, 3.2, -41.2]], [[6.4, 3.15, -46], [6.4, 3.1, -46]], [34, 31]), { mood: 'tarde' }),
      chars: (t, T) => [sniper(t, { face: t > tw(10, 'sonrie') - .1 ? 'k_contento' : 'k_chulo', pose: { L: { d: [-420, -180], hand: 'fist' }, R: { d: [-120 + (t > tw(10, 'recarga') ? 120 * Math.sin(u01(t, tw(10, 'recarga'), tw(10, 'recarga') + .5) * Math.PI) : 0), -150], hand: 'fist' } } })],
      fx: (t, T, cam, C) => { const tr = tw(10, 'recarga'), q = u01(t, tr + .15, tr + .75); let o = sniperGun(cam, C[0], 40 * Math.sin(u01(t, tr, tr + .5) * Math.PI));
        if (q > 0 && q < 1) { const [x, y, S] = pt(cam, C[0], 600, 740), k = S * 4, cx = x + 260 * k * q, cy = y - 300 * k * q + 520 * k * q * q;   // el casquillo salta del cerrojo
          o += `<g transform="translate(${cx.toFixed(1)},${cy.toFixed(1)}) rotate(${(q * 720).toFixed(0)}) scale(${k.toFixed(3)})"><rect x="-22" y="-8" width="44" height="16" rx="4" fill="#e0b040" stroke="#1a1210" stroke-width="4"/><rect x="-22" y="-8" width="10" height="16" fill="#b08020"/></g>`; }
        return o; } },
    // 15 · la cabeza en las manos: agujero en la frente… y otro en la nuca
    { n: 'agujeros', at: () => LT(11).t0 - .1,
      cam: (t, T) => { const tf = tw(11, 'frente'); return P(path(t, T.t0, T.t1, [[3.0, 1.3, .3], [2.6, 1.28, .24]], [[-0.7, 1.2, 0.1], [-0.7, 1.2, 0.08]], [40, 38]), { mood: 'tarde' }); },
      chars: (t, T) => { const tn = tw(11, 'nuca'), fl = u01(t, tn - .45, tn - .05), sx = fl < .5 ? 1 - 2 * fl : -(2 * fl - 1);
        const tit = P({ who: 'tit', id: 't', foot: [-1.1, FY, 0.25], face: 'k_abiertos2', blink: blink(t, 1), look: [-6, 10] }, life(t, 1, .5), { pose: { L: { d: [-190, 60], hand: 'open', front: 1 }, R: { d: [-190, 60], hand: 'open', front: 1 } } });
        const L = [tit]; L.hd = head({ id: 'h', face: 'k_chulo', holes: 1, stick: false, cap: 0, bags: 1, back: fl >= .5 }, Math.max(.02, Math.abs(sx))); return L; },
      fx: (t, T, cam, C) => { let o = held(cam, C[0], 'L', C.hd, 590, 775, HEADH / 1.6 * 1.05, 0, [100, -60]); const tf = tw(11, 'frente'), tn = tw(11, 'nuca');
        const ring = (tt, x, y) => { const a = u01(t, tt, tt + .25) * (1 - u01(t, tt + 1.0, tt + 1.3)); if (a <= 0) return ''; const h = hand(C[0], 'L'), [px, py, S] = pt(cam, C[0], h[0] + 100 + (x - 590) * HEADH / 1.6 * 1.05, h[1] - 60 + (y - 775) * HEADH / 1.6 * 1.05);
          return `<circle cx="${px}" cy="${py}" r="${(70 + 20 * Math.sin(t * 8)) * S * 4}" fill="none" stroke="#ffd23a" stroke-width="10" opacity="${a}"/>`; };
        return o + ring(tf, 520, 640) + ring(tn + .1, 640, 860); } },
    // 16 · diagrama: una bala va recta, como un hilo tenso (vista alta: árbol → trinchera)
    { n: 'recta', at: () => LT(12).t0 - .1,
      cam: (t, T) => P(path(t, T.t0, T.t1, [[1.0, 13, 12], [1.5, 12, 10]], [[3.2, 0, -22], [3.2, 0, -22]], [52, 50]), { mood: 'tarde' }),
      chars: t => [sniper(t), { svg: head({ id: 'h', face: 'k_chulo', cig: 1, stick: 1800, cap: 1, bags: 1 }), id: 'hh', foot: [-0.65, 1.6, -0.85], pivot: [590, 2930], H: HEADH }],
      fx: (t, T, cam, C) => { const A = proj(cam, TREE_SCOPE), B = proj(cam, [-0.62, 2.45, -0.85]), tb = tw(12, 'bala'), th = tw(12, 'hilo'), u = E.inOut(u01(t, tb, tb + .7)), x = lerp(A[0], B[0], u), y = lerp(A[1], B[1], u);
        let o = sniperGun(cam, C[0]); if (u <= 0) return o; const tense = u01(t, th, th + .3), wob = 14 * Math.exp(-(t - th) * 4) * Math.sin((t - th) * 40) * (t > th);
        const mx = (A[0] + x) / 2 - (y - A[1]) * .0 + wob, my = (A[1] + y) / 2 + wob;
        o += tense > 0 ? `<path d="M${A[0]},${A[1]} Q${mx},${my} ${x},${y}" stroke="#1a1210" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M${A[0]},${A[1]} Q${mx},${my} ${x},${y}" stroke="#fff3b0" stroke-width="6" fill="none" stroke-linecap="round"/>`
          : `<path d="M${A[0]},${A[1]} L${x},${y}" stroke="#fff3b0" stroke-width="8" stroke-dasharray="24 18" stroke-linecap="round"/>`;
        if (u < 1) o += `<circle cx="${x}" cy="${y}" r="12" fill="#ffd23a" stroke="#1a1210" stroke-width="5"/>`; return o; } },
    // 17 · mete la varilla por los dos agujeros y pone el ojo detrás
    { n: 'varilla', at: () => LT(13).t0 - .1,
      cam: (t, T) => { const to = tw(13, 'ojo'); return P(path(t, T.t0, T.t1, [[4.8, 1.6, .5], [4.1, 1.55, .25], [3.7, 1.5, .05]], [[-0.4, 1.35, -0.35], [-0.3, 1.33, -0.4], [-0.2, 1.33, -0.45]], [40, 37]), { mood: 'tarde' }); },
      chars: (t, T) => { const to = tw(13, 'ojo'), e = E.inOut(u01(t, to - .3, to + .2));
        const tit = P({ who: 'tit', id: 't', foot: [-0.2, FY, -0.1], face: e > .5 ? 'k_chulo' : 'k_abiertos2', look: [30 * e, -10], head: [0, 0, -10 * e], lean: -4 * e, blink: e > .5 ? 0 : blink(t, 1) }, { pose: { L: { d: [-220, -230], hand: 'fist' }, R: { d: [-420, -300], hand: 'fist' } } });
        return [tit, { svg: head({ id: 'h', face: 'k_chulo', holes: 1, stick: false, cap: 0, bags: 1 }, -1), id: 'hh', foot: [-0.05, 1.52, -0.55], pivot: [590, 1130], H: HEADH, rot: 52 }]; },
      fx: (t, T, cam, C) => { const hd = C[1], [x, y] = pt(cam, hd, 660, 640), [x2, y2] = pt(cam, hd, 540, 860), dx = x - x2, dy = y - y2, L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L;
        const tm = tw(13, 'mete'), ta = tw(13, 'apunta'), r = E.out(u01(t, tm, tm + .8)), ext = E.inOut(u01(t, ta - .1, ta + .9)), a0 = -330 - 400 * (1 - r), a1 = 150 - 400 * (1 - r);
        let o = `<path d="M${x2 + ux * a0},${y2 + uy * a0} L${x + ux * a1},${y + uy * a1}" stroke="#1a1210" stroke-width="22" stroke-linecap="round"/><path d="M${x2 + ux * a0},${y2 + uy * a0} L${x + ux * a1},${y + uy * a1}" stroke="#b9a07a" stroke-width="10" stroke-linecap="round"/>`;
        if (ext > 0) o += `<path d="M${x + ux * 170},${y + uy * 170} L${x + ux * (170 + 1100 * ext)},${y + uy * (170 + 1100 * ext)}" stroke="#fff3b0" stroke-width="8" stroke-dasharray="26 22" stroke-linecap="round"/>`;
        return o; } },
    // 18 · por la línea hasta el árbol roto… brilla una mira
    { n: 'pov', at: () => LT(14).t0 - .1,
      cam: (t, T) => { const u = E.inOut(u01(t, T.t0, tw(14, 'brilla'))); const fov = lerp(34, 3.6, u); return { p: [-0.3, 3.05, -0.7], l: TREE_SCOPE, fov, mood: 'tarde', ink: .0024 * Math.max(.05, fov / 40), hide: ['sandbags', 'postes', 'revest', 'loophole', 'duck', 'firestep', 'alambradas'].concat(fov < 14 ? ['amapolas', 'tallos', 'matas', 'alambradas'] : []) }; },
      chars: t => [sniper(t)],
      fx: (t, T, cam, C) => { const tb = tw(14, 'brilla'), A = proj(cam, TREE_SCOPE), g = u01(t, tb - .1, tb + .15) * (1 - .4 * u01(t, tb + .6, tb + 1.2)); let o = sniperGun(cam, C[0]);
        o += `<path d="M540,1920 L${A[0]},${A[1]}" stroke="#fff3b0" stroke-width="7" stroke-dasharray="26 22" opacity="${(.9 * (1 - u01(t, tb - .5, tb))).toFixed(2)}"/>`;
        if (g > 0) { const q = pt(cam, C[0], 540 - 230, 715); o += glint(q[0], q[1], 40 + 30 * g + 8 * Math.sin(t * 12), g); } return o; } },
    // 19 · el sargento le pide el fusil… apunta y dispara
    { n: 'fusil', at: () => LT(15).t0 - .1,
      cam: (t, T) => { const tb = tw(15, 'y'); return shake(P(path(t, T.t0, T.t1, [[6.4, 1.3, .6], [5.6, 1.35, .5]], [[0.4, 1.45, -0.5], [0.5, 1.5, -0.55]], [44, 41]), { mood: 'tarde' }), t, tb - .05, .07, 5); },
      chars: (t, T) => { const tf = tw(15, 'fusil'), tb = tw(15, 'y'), g = E.out(u01(t, tf - .1, tf + .45)), k = sp(t, tb - .05, 1, 3, 7);
        const sar = P({ who: 'sar', id: 's', foot: [1.0, .47, -0.72], face: g > .5 ? 'k_deadpan' : 'k_decidido2', look: [g > .5 ? 18 : -14, 0], blink: g > .5 ? 0 : blink(t, 2), head: [6 * g, 0, 4 * g], lean: 4 * g - 3 * k },
          { pose: g <= 0 ? { L: { d: [-10, 470] }, R: { d: [-300, 0], hand: 'open' } } : { L: { d: [lerp(-300, 420, g), lerp(0, -230, g)], hand: 'fist' }, R: { d: [lerp(-200, 120, g), lerp(80, -180, g)], hand: 'fist' } } });
        const tit = P({ who: 'tit', id: 't', foot: [-1.6, FY, 0.12], face: t > tb ? 'k_sorpresa2' : 'k_chulo', look: [16, 0], blink: blink(t, 1) }, life(t, 1), { pose: { L: { d: [-10, 470] }, R: { d: [200, 60], hand: 'fist' } } });
        const L = [sar, tit, { svg: head({ id: 'h', face: 'k_chulo', holes: 1, stick: 500, cap: 1, bags: 1, cig: 1 }), id: 'hh', foot: [-1.6, 0.65, -0.25], pivot: [590, 1630], H: HEADH }]; L.g = g; L.k = k; return L; },
      fx: (t, T, cam, C) => { const s = C[0], tb = tw(15, 'y'); if (C.g <= 0) return ''; let o = gun(cam, s, [lerp(400, 640, C.g), lerp(1100, 760, C.g)], lerp(-60, -4, C.g) - 6 * C.k, 1.25, 30 * C.k);
        const b = u01(t, tb - .05, tb + .25); if (b > 0 && b < 1) { const [x, y] = pt(cam, s, 640 + 1180, 760 - 30); o += burst(x, y, 70 * (1 - b * .5)); }
        const sm = u01(t, tb, tb + 2.2); if (sm > 0) { const [x, y] = pt(cam, s, 640 + 1180, 760 - 30); o += [0, 1, 2].map(i => { const q = cl(sm * 1.3 - i * .15); return q > 0 && q < 1 ? `<circle cx="${x + 40 * q + i * 20}" cy="${y - 160 * q - i * 30}" r="${20 + 60 * q}" fill="#e8e6e0" opacity="${(.6 * (1 - q)).toFixed(2)}"/>` : ''; }).join(''); }
        return o; } },
    // 20 · …y el francotirador ya no vuelve a recargar: la mira se apaga; cierre en la trinchera y negro
    { n: 'final', at: () => tw(15, 'francotirador'),
      cam: (t, T) => P(path(t, T.t0, T.t1 + .8, [[5.4, 1.4, .5], [4.6, 1.42, .45]], [[0.0, 1.4, -0.3], [-0.2, 1.42, -0.25]], [42, 39]), { mood: 'tarde' }),
      chars: (t, T) => { const lo = E.inOut(u01(t, T.t0, T.t0 + .8));
        return [P({ who: 'sar', id: 's', foot: [1.0, .47, -0.72], face: 'k_deadpan', look: [lerp(18, -8, lo), 0], blink: blink(t, 2) }, life(t, 2, .4), { pose: { L: { d: [lerp(420, 200, lo), lerp(-230, 100, lo)], hand: 'fist' }, R: { d: [lerp(120, 60, lo), lerp(-180, 150, lo)], hand: 'fist' } } }),
          P({ who: 'tit', id: 't', foot: [-1.6, FY, 0.12], face: 'k_chulo', look: [16, 0], blink: blink(t, 1) }, life(t, 1), { pose: { L: { d: [-10, 470] }, R: { d: [200, 60], hand: 'fist' } } }),
          { svg: head({ id: 'h', face: 'k_chulo', holes: 1, stick: 500, cap: 1, bags: 1, cig: 1, smoke: t * .4 }), id: 'hh', foot: [-1.6, 0.65, -0.25], pivot: [590, 1630], H: HEADH }]; },
      fx: (t, T, cam, C) => { const lo = E.inOut(u01(t, T.t0, T.t0 + .8)); return gun(cam, C[0], [lerp(640, 520, lo), lerp(760, 1150, lo)], lerp(-4, 70, lo), 1.25) + black(u01(t, G.LINES[15].t1 + .25, G.LINES[15].t1 + .9)); } },
  ];
  // momentos de cada plano (se recalculan cuando cambian las palabras)
  const ALT = { k_decidido2: 'k_decidido', k_decidido: 'k_decidido2', k_deadpan: 'k_paz', k_paz: 'k_deadpan', k_chulo: 'k_chulo2', k_chulo2: 'k_chulo', k_contento: 'k_chulo2', k_abiertos2: 'k_sorpresa2', k_abiertos: 'k_sorpresa',
    k_sorpresa2: 'k_sorpresa', k_sorpresa: 'k_sorpresa2', k_grito: 'k_rabia', k_esfuerzo2: 'k_esfuerzo', k_esfuerzo: 'k_esfuerzo2', k_presion: 'k_esfuerzo' };
  function vary(s) { const f0 = s.chars; s.chars = (t, T) => { const C = f0(t, T); C.forEach((c, i) => { if (!c || !c.who || !c.face || !ALT[c.face]) return; const w = Math.floor((t - T.t0) / 1.7 + i * .5);
      if (w % 2) c.face = ALT[c.face]; }); return C; }; }
  function build() { SH.forEach(vary); SH.forEach((s, i) => { s.t0 = s.at(); }); SH.forEach((s, i) => { s.t1 = i + 1 < SH.length ? SH[i + 1].t0 : G.TOTAL; }); return SH; }
  const shotAt = t => { let s = SH[0]; for (const x of SH) if (t >= x.t0) s = x; return s; };
  // subtítulo: la palabra que suena (una sola, grande, centrada)
  function word(t) { for (const L of G.LINES) for (const w of L.w) if (t >= w[0] - .02 && t < w[1] + .12) return [w[2].replace(/[¿?¡!,.:…«»]/g, '').toUpperCase(), t - w[0]]; return null; }
  // subtítulo como en el 80: BLANCO con borde negro grueso (nunca amarillo), a 2/3 de la pantalla, pequeño salto al aparecer
  const wordSVG = (w, dt, top) => { const sc = 1 + .15 * Math.exp(-dt * 18), y = top ? 330 : 1330;
    return `<g font-family="Inter" font-weight="900" font-size="96" text-anchor="middle" transform="translate(540,${y}) scale(${sc.toFixed(3)}) translate(-540,${-y})">
    <text x="540" y="${y}" fill="#111" stroke="#111" stroke-width="22" stroke-linejoin="round" paint-order="stroke">${w}</text><text x="540" y="${y}" fill="#ffffff">${w}</text></g>`; };
  G.SC82 = { SH, build, shotAt, word, wordSVG, tw, hand, CAMOF: t => { const s = shotAt(t); return s.cam(t, s); } };
})(window);
