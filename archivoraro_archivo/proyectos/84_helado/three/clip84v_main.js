// clip84v_main.js — VÍDEO ENTERO del 84 «El heladero» (con la voz del usuario, 11-12). VOZ (palabras con tiempo) la pega montar84.py. Lo monta scripts/montar84.py: delante pega los clips ya aprobados
// (gancho clip84c, comer nieve clip84b, cazador clip84d) envueltos en SRC.c / SRC.b / SRC.d, y detrás este archivo.
// Un solo corte (CORTE 1: de la granja al enemigo) y una transición por el humo negro (cazador → granja). El resto, la cámara viaja.
// Cada tramo nuevo usa path(): curva Catmull-Rom recorrida por longitud de arco (sin parones) con un perfil de velocidad propio.
(function (G) {
  const GY = 2.135, KN = GY - .02, WT = GY + 1.05, MOUTH_R = [-290, -330];
  const AZUL = ['#d6ecff', '#b8dcfa', '#9cc8f0', '#6c9cc8'], PIEL = ['#fdf4d8', '#f5e4bc', '#ecd0b0', '#d8b49c'], ROJA = ['#ff9a88', '#f47664', '#e05a48', '#b83c30'];
  const cl = x => Math.max(0, Math.min(1, x)), sm = x => { x = cl(x); return x * x * (3 - 2 * x); }, u = (t, a, b) => sm((t - a) / (b - a));
  function K(t, keys) { if (t <= keys[0][0]) return keys[0][1]; for (let i = 1; i < keys.length; i++) { const [t1, v1] = keys[i], [t0, v0] = keys[i - 1];
      if (t <= t1) { const k = sm((t - t0) / (t1 - t0)); return Array.isArray(v0) ? v0.map((a, j) => a + (v1[j] - a) * k) : v0 + (v1 - v0) * k; } } return keys[keys.length - 1][1]; }
  const hx = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)), toH = c => '#' + c.map(v => Math.round(v).toString(16).padStart(2, '0')).join('');
  const mixC = (A, B, k) => A.map((a, i) => toH(hx(a).map((v, j) => v + (hx(B[i])[j] - v) * k)));
  const N = (t, s) => Math.sin(t * 1.7 + s) * .6 + Math.sin(t * 2.9 + s * 2.1) * .4;
  const CROUCH = { hip: [0, 170], L: [-70, 0], R: [70, 0], kneeOut: .55, rotL: -10, rotR: 10 };
  const W = (list) => { const a = list.map(x => x); return t => { let w = ''; for (const [s, txt] of a) if (t >= s) w = txt; return w; }; };
  const spread = (T0, T1, words) => words.map((w, i) => [T0 + (T1 - T0) * i / words.length, w]);       // palabras repartidas (sin voz aún)
  // ---------- cámara: curva por longitud de arco + perfil de velocidad vel(x), x ∈ [0,1] ----------
  // la cámara mira en DIRECCIÓN (punto a 8 m), no a un punto que se cruza con ella: en los giros grandes se mete un punto intermedio
  // girado por el lado (si no, el punto de mira pasaba por la cámara y la imagen se volvía loca: fotogramas 551, 1767, 1994 de la 1.ª versión con voz)
  function fixLook(keys) { const nz = v => { const d = Math.hypot(...v); return v.map(x => x / d); }, out = [];
    const K2 = keys.map(o => { const d = nz(o.l.map((v, i) => v - o.p[i])); return { p: o.p, d, f: o.f }; });
    K2.forEach((k, i) => { if (i) { const a = K2[i - 1], dot = a.d[0] * k.d[0] + a.d[1] * k.d[1] + a.d[2] * k.d[2];
        if (dot < .2) { const a0 = Math.atan2(a.d[0], a.d[2]); let da = Math.atan2(k.d[0], k.d[2]) - a0; while (da > Math.PI) da -= 2 * Math.PI; while (da < -Math.PI) da += 2 * Math.PI;
          if (Math.abs(Math.abs(da) - Math.PI) < .35) da = Math.sign(Math.sin(a0 + da / 2) || 1) * Math.abs(da);
          const am = a0 + da / 2, y = (a.d[1] + k.d[1]) / 2, h = Math.sqrt(Math.max(0, 1 - y * y));
          out.push({ p: a.p.map((v, j) => (v + k.p[j]) / 2), d: [Math.sin(am) * h, y, Math.cos(am) * h], f: (a.f + k.f) / 2 }); } }
      out.push(k); });
    return out.map(k => ({ p: k.p, l: k.p.map((v, j) => v + 8 * k.d[j]), f: k.f })); }
  function path(keys, T, vel = x => 1) {
    keys = fixLook(keys);
    const KV = keys.map(o => [...o.p, ...o.l, o.f]), n = KV.length;
    const spl = s => { const i = Math.min(n - 2, Math.floor(s)), q = s - i, P = j => KV[Math.max(0, Math.min(n - 1, j))], a = P(i - 1), b = P(i), c = P(i + 1), d = P(i + 2);
      return b.map((_, j) => .5 * (2 * b[j] + (-a[j] + c[j]) * q + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * q * q + (-a[j] + 3 * b[j] - 3 * c[j] + d[j]) * q * q * q)); };
    const NS = 1500, SS = [0], ARC = [0]; let prev = spl(0);
    for (let k = 1; k <= NS; k++) { const s = k / NS * (n - 1), v = spl(s); ARC.push(ARC[k - 1] + Math.hypot(v[0] - prev[0], v[1] - prev[1], v[2] - prev[2]) + .35 * Math.hypot(v[3] - prev[3], v[4] - prev[4], v[5] - prev[5]) + .02 * Math.abs(v[6] - prev[6])); SS.push(s); prev = v; }
    const DT = [0]; for (let k = 1; k <= 600; k++) DT.push(DT[k - 1] + Math.max(1e-4, vel((k - .5) / 600)));
    return t => { const x = cl(t / T) * 600, i = Math.min(599, Math.floor(x)), d = (DT[i] + (DT[i + 1] - DT[i]) * (x - i)) / DT[600] * ARC[NS];
      let lo = 0, hi = NS; while (hi - lo > 1) { const m = (lo + hi) >> 1; if (ARC[m] < d) lo = m; else hi = m; }
      const s = SS[lo] + (SS[hi] - SS[lo]) * (d - ARC[lo]) / Math.max(1e-9, ARC[hi] - ARC[lo]), v = spl(Math.min(n - 1, s));
      return { p: v.slice(0, 3), l: v.slice(3, 6), fov: v[6] }; }; }
  // (v10) varios tramos de cámara seguidos en el tiempo: [[f, T], ...] (giros RÁPIDOS de 0,3–0,4 s en vez de vuelos lentos por planos vacíos)
  const chain = parts => t => { let o = 0; for (let i = 0; i < parts.length; i++) { const [f, T] = parts[i]; if (t < o + T || i === parts.length - 1) return f(Math.min(T, Math.max(0, t - o))); o += T; } };
  const easeIO = (a = .2, b = .2, m = .25) => x => m + (1 - m) * sm(x / a) * sm((1 - x) / b);       // arranca y frena suave (nunca 0 del todo)
  const hand = (t, s = .02) => [N(t * 1.3, 1) * s, N(t * 1.1, 4) * s * .8, N(t * 1.2, 7) * s];        // cámara al hombro, suave
  const C = o => ({ p: o.p, l: o.l, f: o.fov ?? o.f });
  const TH = { pos: [4.85, GY + 1.85, -17.32], v: -20, frost: 1 };                                    // el termómetro sigue colgado en la granja
  const hel0 = (o = {}) => Object.assign({ who: 'hel', id: 'h', foot: [3.05, KN, -16.75], wall: WT, face: 'k_chulo', look: [0, 4], pose: { L: { d: [-140, 60] }, R: { d: [140, 60] } } }, o);
  const com0 = (o = {}) => Object.assign({ who: 'com', id: 'c', foot: [4.05, KN, -16.7], wall: WT, face: 'k_chulo', look: [-12, 0], pose: { L: { d: [-120, 120] }, R: { d: [120, 150] } } }, o);
  // enemigo TUMBADO con cuerpo (PRONE en chars84.js; el usuario: «parece que solo tiene cabeza»). Boca del dibujo en y 1850.
  // (11-12 v7) tumbado DENTRO de un nido de sacos nevados 3D (Blender 'nido_*'): lo que está delante de él se pinta encima (capa delantera de scene84)
  const ENE = (o = {}) => { const c = Object.assign({ who: 'ene', id: 'e', foot: [6.6, YS - .05, -73.6], face: 'k_picaro', look: [-18, 4], mouthY: 1850, breathDir: -1 }, o); delete c.gun; delete c.legIK; delete c.pose; c.svg = PRONE(c); return c; };
  // (11-12 v3) el usuario: «el francotirador enemigo está muy cerca» → roca y tirador 28 m más atrás (z −74; muro de la granja en −16,7)
  const EZ = -73.6, YS = 2.052;
  // ---------- VOZ: cada tramo dura lo que su frase (cortes en mitad de la pausa); acciones en su palabra ----------
  const GRP = { A: [0], B: [1], C: [2], D: [3], E: [4, 5], F: [6], G: [7, 8], H: [9], I: [10], J: [11], K: [12], L: [13] }, ORD = Object.keys(GRP);
  const LN = {}; VOZ.forEach(w => (LN[w[3]] = LN[w[3]] || []).push(w));
  const first = n => LN[GRP[n][0]][0][0], last = n => { const l = LN[GRP[n][GRP[n].length - 1]]; return l[l.length - 1][1]; };
  const B0 = {}; ORD.forEach((n, i) => B0[n] = i ? (last(ORD[i - 1]) + first(n)) / 2 : 0);
  const TT = n => B0[ORD[ORD.indexOf(n) + 1]] - B0[n];
  const nrm = x => x.toLowerCase().normalize('NFD').replace(/[^a-zñ]/g, '');
  const wl = (n, txt, k = 0) => { const ws = GRP[n].flatMap(l => LN[l]).filter(w => nrm(w[2]) === nrm(txt)); return ws[k][0] - B0[n]; };   // segundo local de la palabra
  const lin = (src, Tn) => t => src(t * src.T0 / Tn);                                                      // clip aprobado estirado/encogido a la frase
  const SEG = [];
  const add = (name, T, cam, scene, extra = {}) => SEG.push(Object.assign({ name, T, cam, scene }, extra));

  // ===== A · GANCHO (aprobado, clip84c) — «Este francotirador se llena la boca de nieve cada vez que va a apuntar, a veinte bajo cero.»
  { const Tn = TT('A'), k = SRC.c.CLIP84.T / Tn; add('A_gancho', Tn, t => SRC.c.CLIP84.cam(t * k), t => SRC.c.CLIP84.scene(t * k)); }
  const Aend = SRC.c.CLIP84.cam(SRC.c.CLIP84.T);

  // ===== B · LA COLLEJA — «Su compañero le da una colleja: ¿Hay un francotirador ahí fuera cazándonos… y tú merendando nieve?»
  { const T = TT('B'), Bst = SRC.b.CLIP84.cam(0);
    const DOS = { p: [3.55, GY + 1.72, -21.0], l: [3.55, GY + 1.55, -16.7], f: 42 }, HIT0 = wl('B', 'colleja');   // (v10) los DOS en plano antes del golpe (el termómetro tapaba al compañero)
    const pc = chain([[path([C(Aend), DOS], HIT0 - .45, easeIO(.3, .4, .1)), HIT0 - .45], [path([DOS, { p: [3.5, GY + 1.72, -20.8], l: [3.5, GY + 1.58, -16.7], f: 38 }, C(Bst)], T - HIT0 + .45, easeIO(.3, .3, .3)), T - HIT0 + .45]]);
    const HIT = wl('B', 'colleja') + .05, word = W(spread(0, 5.7, ['SU COMPAÑERO', 'LE DA', 'UNA COLLEJA', '¿HAY UN', 'FRANCOTIRADOR', 'AHÍ FUERA', 'CAZÁNDONOS…', '¿Y TÚ', 'MERENDANDO', 'NIEVE?']));
    add('B_colleja', T, t => { const c = pc(t), j = hand(t); const sh = t > HIT && t < HIT + .3 ? .03 * Math.exp(-(t - HIT) * 10) * Math.sin(t * 90) : 0;
      return { p: c.p.map((v, i) => v + j[i] + (i === 0 ? sh : 0)), l: c.l, fov: c.fov, thermo: TH }; },
      t => { const golpe = t > HIT && t < HIT + .45, grita = u(t, 1.9, 2.1) * (1 - u(t, 5.3, 5.7)), rojo = u(t, 2.0, 3.0) * (1 - u(t, 5.2, 5.9));
        const comR = t < .55 ? { d: [120, 150] } : t < HIT - .12 ? { d: K(t, [[.55, [120, 150]], [HIT - .12, [160, -330]]]) } : t < HIT + .3 ? { to: ['h', 330, 560], front: 1 } : { d: K(t, [[HIT + .3, [160, -200]], [1.9, [120, 150]], [2.4, [-420, -200]], [5.4, [-420, -200]], [5.9, [120, 150]]]) };
        const hel = hel0({ face: golpe ? 'k_sorpresa' : t < HIT ? 'k_chulo' : 'k_contento', look: t < HIT ? [0, 4] : [K(t, [[HIT, 0], [HIT + .5, 10], [3, 0]]), 2],
          head: golpe ? [10, -6, 12] : [N(t, 1) * 2 + 3 * Math.abs(Math.sin(t * 9)) * (t > 1.8 ? 1 : 0), 0, 0], lean: golpe ? 8 : 0, talk: t > 1.8 ? .2 * Math.abs(Math.sin(t * 9)) : 0,
          pose: { L: { d: [-140, 60] }, R: { d: K(t, [[0, [120, -180]], [HIT, [120, -180]], [HIT + .3, [140, 60]]]) } }, gun: t < HIT + .15 ? { ang: -6, ps: 1.2, hand: 'R' } : undefined });
        const com = com0({ face: t < HIT + .4 ? 'k_rabia' : grita > .3 ? 'k_rabia' : 'k_chulo', talk: grita > .3 ? .8 + .2 * Math.sin(t * 14) : 0, lean: -6 * grita + (t > .55 && t < HIT + .3 ? -10 : 0),
          look: [-16, 0], skin: mixC(PIEL, ROJA, rojo * .8), head: [N(t, 3) * 2 + grita * 4 * Math.sin(t * 13), 0, -6 * grita], pose: { L: { d: [-120, 120] }, R: comR } });
        const fx = [{ k: 'colleja', id: 'h', a: golpe ? (t - HIT) / .45 : 0 }, { k: 'bocaNieve', id: 'h', a: .35, s: 1.6 }, { k: grita > .3 ? 'alientoG' : 'aliento', id: 'c', a: 1 }];
        return { chars: () => [hel, com].map(c => JSON.parse(JSON.stringify(c))), fx, word: word(t) }; }); }

  // ===== C · COMER NIEVE (aprobado, clip84b) — «Él ni contesta. Traga, coge otro puñado… y vuelve a mirar la colina.»
  { const Tn = TT('C'), k = SRC.b.CLIP84.T / Tn;
    add('C_comer', Tn, t => Object.assign(SRC.b.CLIP84.cam(t * k), { thermo: TH }), t => SRC.b.CLIP84.scene(t * k)); }
  const Cend = SRC.b.CLIP84.cam(SRC.b.CLIP84.T);

  // ===== D · MIRANDO UNA SOLA ROCA — «Y se pone más raro. Se pasa horas sin moverse, mirando una sola roca.»
  // v2 (acción constante): el compañero le pasa la mano por delante de los ojos (ni parpadea) → reloj a toda velocidad, la nieve le cubre el casco,
  // un petirrojo se le posa encima y picotea, le crece un carámbano en la nariz, el compañero bosteza y se duerme → latigazo a la roca.
  const ROCA = { p: [4.6, GY + 1.9, -20.2], l: [6.0, 2.5, -74.0], f: 4.2 };
  { const T = TT('D'), HOR = wl('D', 'horas'), MIR = wl('D', 'mirando'), word = () => '';
    const D1 = { p: [3.35, GY + 1.75, -20.8], l: [3.3, GY + 1.75, -16.7], f: 33 }, WD = MIR - .05;   // (v10) giro RÁPIDO (0,35 s) a la roca: antes era un vuelo lento por nieve vacía
    const pc = chain([[path([C(Cend), { p: [3.3, GY + 1.66, -20.4], l: [3.15, GY + 1.6, -16.7], f: 30 }, D1], WD, easeIO(.2, .3, .2)), WD],
      [path([D1, { p: [3.9, GY + 1.85, -20.6], l: [12, GY + 2.0, -21.5], f: 22 }, Object.assign({}, ROCA, { f: 5 })], .35, easeIO(.15, .5, .3)), .35], [path([Object.assign({}, ROCA, { f: 5 }), ROCA], T - WD - .35), T - WD - .35]]);
    const TL0 = HOR - .45, TL1 = MIR - .12, tl = t => cl((t - TL0) / (TL1 - TL0));
    const moodD = q => q <= 0 || q >= 1 ? 'invierno' : q < .3 ? ['invierno', 'tarde', q / .3] : q < .55 ? ['tarde', 'noche', (q - .3) / .25] : q < .78 ? 'noche' : ['noche', 'invierno', (q - .78) / .22];
    add('D_roca', T, t => { const c = pc(t), j = hand(t, .012), q = tl(t), noche = q < .3 ? 0 : q < .55 ? (q - .3) / .25 : q < .78 ? 1 : 1 - (q - .78) / .22;
      return { p: c.p.map((v, i) => v + j[i]), l: c.l, fov: c.fov, thermo: Object.assign({}, TH, { v: -20 - 12 * noche }), mood: moodD(q), t: t + 60 * q }; },
      t => { const wave = t < 1.5, duerme = 0, TH0 = .55, HIT = 1.0, q = tl(t), ff = q > 0 && q < 1, fi = Math.floor(t * 9);   // «más raro»: le tira una bola de nieve al casco y ni se inmuta
        const hel = hel0({ face: 'k_chulo', look: [0, 6], blink: 0, head: [0, 0, 0] });
        // (v3) «horas sin moverse» = CÁMARA RÁPIDA: el cielo pasa de día a noche y amanece, las nubes vuelan, el compañero hace mil cosas a toda velocidad
        // (come, habla, se estira, duerme…) y él NI SE MUEVE mientras la nieve le cubre el casco y le crece el carámbano
        const FF = [['k_contento', [-16, 0], [[-120, 120], [-300, -420]]], ['k_risa', [-8, -6], [[-380, -260], [300, -300]]], ['k_ahogo', [-10, 6], [[-120, 120], [120, 150]]], ['k_sorpresa', [-18, 2], [[-200, -500], [200, -500]]], ['k_chulo', [-14, 4], [[-120, 120], [-260, -300]]], ['k_satisfecho', [-12, -4], [[-420, 60], [120, 150]]]];
        const ffP = FF[fi % FF.length];
        const com = ff ? com0({ face: ffP[0], look: ffP[1], talk: fi % 2 ? .8 : 0, head: [((fi * 37) % 11 - 5) * 2, 0, ((fi * 53) % 9 - 4) * 2], lean: ((fi * 29) % 7 - 3) * 2, pose: { L: { d: ffP[2][0] }, R: { d: ffP[2][1], front: 1 } } }) : com0({ face: wave ? 'k_sorpresa' : 'k_ahogo', look: wave ? [-16, 2] : [-10, 6], talk: t > 1.2 && t < HOR + .3 ? .9 * Math.sin((t - 1.2) * 5) ** 2 : 0,
          head: [N(t, 3) * 2 + duerme * 10 * Math.sin(t * 2.2), duerme * 6, -8 * duerme], lean: -4 * duerme,
          pose: { L: { d: [-120, 120] }, R: { d: K(t, [[0, [120, 150]], [.25, [160, -120]], [TH0 - .05, [40, -520]], [TH0 + .12, [420, -380]], [.9, [300, -100]], [1.3, [120, 150]]]), front: 1 } } });
        const fx = [{ k: 'aliento', id: 'c', a: 1 }, { k: 'manoNieve', id: 'c', a: t > .2 && t < TH0 + .05 ? 1 : 0, s: .8 }, { k: 'nieveCabeza', id: 'h', a: cl(q * 1.15) },
          { k: 'carambano', id: 'h', a: .8 * cl(q * 1.2) }];
        if (ff && fi % 6 === 1) fx.push({ k: 'migas', id: 'c', a: .5 });
        const rel = u(t, TL0 - .1, TL0 + .1) * (1 - u(t, TL1, TL1 + .15));
        const over = [{ k: 'bola', onId: 'h', fromId: 'c', fx: 1300, fy: 760, a: cl((t - TH0) / (HIT - TH0)), hit: cl((t - HIT) / .5) }]; if (rel > 0) over.push({ k: 'reloj', a: rel, t: (t - TL0) * 6 });
        const eD = ENE({ front: true, haze: .35, look: [0, 4], face: 'k_picaro', breath: .5 + .5 * Math.sin(t * 2) });
        return { chars: () => [hel, com, ...(t > MIR - .4 ? [eD] : [])].map(c => JSON.parse(JSON.stringify(c))), fx: t > MIR - .4 ? [...fx, { k: 'aliento', id: 'e', a: .5 }] : fx, over, word: word(t), snow: 1 + 2.5 * (q > 0 && q < 1 ? 1 : 0) }; }); }

  // ===== E · EL APODO — «Desde ese día, todos le llaman el heladero. —Oye, heladero, ¿hoy de qué sabor?»
  // v2: sigue con la nieve, el pájaro y el carámbano; los compañeros asoman riéndose, «HELADERÍA» se pinta sola en el muro letra a letra,
  // el gordo le ofrece un cucurucho vacío («¿de qué sabor?»), él pone los ojos en blanco y el pájaro sale volando con las risas.
  { const T = TT('E'), OYE = wl('E', 'oye'), HEL = wl('E', 'heladero'), SAB = wl('E', 'sabor'), word = () => '';
    const WIDE = { p: [4.1, GY + 2.1, -24.6], l: [4.1, GY + 1.6, -16.7], f: 50 };
    const pc = chain([[path([ROCA, { p: [4.4, GY + 2.2, -21.6], l: [12.0, GY + 2.2, -20.0], f: 30 }, WIDE], .4, easeIO(.3, .5, .3)), .4],   // (v10) giro rápido, sin pasar por planos vacíos
      [path([WIDE, { p: [4.0, GY + 2.05, -23.6], l: [3.9, GY + 1.55, -16.7], f: 47 }], T - .4, easeIO(.1, .3, .3)), T - .4]]);
    add('E_apodo', T, t => { const c = pc(t), j = hand(t); return { p: c.p.map((v, i) => v + j[i]), l: c.l, fov: c.fov, thermo: TH }; },
      t => { const up = k => u(t, .9 + k * .25, 1.3 + k * .25), rie = t > 1.6 ? Math.abs(Math.sin(t * 10)) : 0;
        const otro = (who, id, x, k, face) => ({ who, id, foot: [x, KN - 1.1 * (1 - up(k)), -16.65], wall: WT, face, talk: rie * .6, head: [N(t, k) * 3 + rie * 4, -rie * 6, 0], look: [x < 3.05 ? 14 : -14, 0], pose: { L: { d: [-120, 120] }, R: { d: [120, 150] } } });
        const ofrece = u(t, OYE - .1, OYE + .35);
        const gor = otro('gor4', 'g', 5.25, 0, 'k_contento'); if (t > OYE) { gor.talk = .9; gor.face = 'k_chulo'; gor.lean = -6 * ofrece; gor.pose = { L: { d: [-120, 120] }, R: { d: [120 + 260 * ofrece, 150 - 590 * ofrece], front: 1 } }; }
        const blanco = t > SAB - .1;
        const chars = [hel0({ face: blanco ? 'k_chulo' : 'k_chulo', look: blanco ? [0, -14] : [0, 6], blink: 0 }), com0({ face: 'k_contento', talk: t < OYE ? rie * .5 : 0, look: [-16, 0] }), otro('baj4', 'b', 1.85, 1, 'k_contento'), gor, otro('sar4', 's', 6.4, 2, 'k_contento')];
        const fx = [{ k: 'aliento', id: 'c', a: 1 }, { k: 'aliento', id: 'b', a: up(1) }, { k: t > OYE + .05 ? 'alientoG' : 'aliento', id: 'g', a: up(0) }, { k: 'aliento', id: 's', a: up(2) },
          { k: 'nieveCabeza', id: 'h', a: 1 }, { k: 'carambano', id: 'h', a: .8 }];
        if (t > OYE - .1) fx.push({ k: 'cono', id: 'g', x: 888 + 120 + 260 * ofrece, y: 1270 + 150 - 590 * ofrece - 120, r: -20, s: 2.4 });
        if (t < 1.2) chars.push(ENE({ front: true, haze: .35, look: [0, 4], face: 'k_picaro' }));
        return { chars: () => chars.map(c => JSON.parse(JSON.stringify(c))), fx, over: [{ k: 'cartel', pintada: 1, q: [2.2, GY + .52, 4.75, GY + .98, -17.8], a: u(t, HEL - .25, HEL + .7) }], word: word(t) }; }); }

  // ===== CORTE 1 → F · EL ENEMIGO — «Mientras, al otro lado, el francotirador enemigo está tumbado bajo la nieve, blanco sobre blanco. Nadie le ve. Él lo ve todo.»
  // v3 (el usuario: fuera el conejo; enemigo más lejos; postura de tumbado mejor): vuelo rasante LARGO por la tierra de nadie (alambradas, cráteres)
  // para que se note la distancia; llega a un bulto de nieve que abre los ojos y le cae más nieve encima («blanco sobre blanco»); la cámara le rodea
  // hasta verle DE PERFIL tumbado entero (piernas, botas, fusil con bípode); «nadie le ve»: guiño a cámara; «él lo ve todo»: se mete en la MIRA.
  const EYE = { p: [9.6, 2.62, -73.0], l: [6.2, 2.5, -73.9], f: 30 };
  const POV = x => ({ p: [6.2, 2.62, -73.0], l: [x, GY + 1.25, -17.0], fov: 5 });
  const SCOPE_IN = 7.75;              // en F: segundo en que la mira se cierra y pasamos a la vista por la mira
  { const T = TT('F'), ENEM = wl('F', 'enemigo'), BLA = wl('F', 'blanco'), NAD = wl('F', 'nadie'), VE = wl('F', 'lo') - .16, word = () => '';
    // (v10, el usuario: «va súper rápido y no se ve nada» / «de frente se ve súper raro») acercamiento LENTO y SIEMPRE DE FRENTE, él en el centro desde el primer fotograma
    const pc = path([{ p: [6.1, 3.05, -57.0], l: [6.6, 2.5, -73.6], f: 30 }, { p: [6.45, 2.88, -63.5], l: [6.6, 2.47, -73.6], f: 30 }, { p: [6.6, 2.74, -68.2], l: [6.6, 2.47, -73.6], f: 28 },
      { p: [6.62, 2.64, -70.3], l: [6.6, 2.5, -73.6], f: 26 }, { p: [6.6, 2.6, -71.3], l: [6.6, 2.5, -73.6], f: 26 }], T, easeIO(.05, .15, .45));
    add('F_enemigo', T, t => { if (t > VE + .25) return Object.assign(POV(2.2 + 1.2 * sm((t - SCOPE_IN) / 1.2)), {}); const c = pc(t), j = hand(t, .01); return { p: c.p.map((v, i) => v + j[i]), l: c.l, fov: c.fov }; },
      t => { if (t > SCOPE_IN) return { chars: () => [], fx: [], top: [{ k: 'mira', r: 120 + 350 * sm((t - SCOPE_IN) / .35) }], word: word(t) };
        if (t > VE + .25) return { chars: () => [], fx: [], top: [{ k: 'mira', r: 120 + 1480 * (1 - sm((t - VE - .25) / (SCOPE_IN - VE - .25))) }], word: word(t) };   // (v10) la mira ya muestra SU vista (antes: sus cejas en primerísimo plano)
        const abre = u(t, ENEM - .15, ENEM + .05), guino = t > NAD + .1 && t < NAD + .55;
        const frente = true;
        const e = ENE({ front: frente, blink: abre < .5 ? 1 : 0, look: t > NAD - .1 && t < NAD + .7 ? [10, 0] : [-18, 4], face: guino ? 'k_guino' : 'k_picaro', kick: t > ENEM + .6 && t < BLA ? Math.abs(Math.sin(t * 5)) : 0, breath: .5 + .5 * Math.sin(t * 2) });
        const r = t > VE + .25 ? 120 + 1480 * (1 - sm((t - VE - .25) / (SCOPE_IN - VE - .25))) : 0;
        const fx = [{ k: 'aliento', id: 'e', a: .45 * abre }]   // (v10) sin gorro de nieve encima de la capucha (con él parecía un huevo);
        return { chars: () => [JSON.parse(JSON.stringify(e))], fx, top: r > 0 ? [{ k: 'mira', r }] : [], word: word(t), snow: t > BLA - .3 && t < BLA + .8 ? 3 : 1 }; }, { cut: true }); }

  // ===== G · RESPIRA TRANQUILO — «Solo tiene que esperar a que alguien asome… y respirar tranquilo. Y ese es justo su error.»
  // v2: por la MIRA la cruz recorre el muro; asoma un casco (un cebo en un palo), la cruz salta encima y el casco se esconde;
  // la mira se cierra y salimos al francotirador, que suelta nubes de vaho enormes, feliz; en «error» la cámara se para: círculo rojo a la nube y sello ¡ERROR!
  const NUBE = { p: [8.1, 3.2, -68.6], l: [6.5, 2.95, -73.6], f: 34 };   // (v10) de FRENTE
  { const T = TT('G'), ASO = wl('G', 'asome'), RES = wl('G', 'respirar'), ERR = wl('G', 'error'), SOUT = RES - .25, word = () => '';
    const pc = path([{ p: [7.4, 2.9, -69.4], l: [6.55, 2.7, -73.6], f: 34 }, { p: [7.8, 3.05, -69.0], l: [6.5, 2.85, -73.6], f: 34 }, NUBE], T - SOUT - .2, x => .25 + .75 * sm(x / .3) * (1 - sm((x - .55) / .2)) + .02);
    const xs = t => t < ASO - .5 ? 3.4 + 1.0 * Math.sin(t * 1.6) : K(t, [[ASO - .5, 3.4 + Math.sin((ASO - .5) * 1.6)], [ASO - .2, 4.6]]);
    add('G_respira', T, t => { if (t < SOUT + .2) { const c = POV(xs(t)); c.p = c.p.map((v, i) => v + (i === 1 ? .002 * Math.sin(t * 7) : 0)); return c; } const c = pc(t - SOUT - .2), j = hand(t, t > ERR - 1.3 ? .002 : .01); return { p: c.p.map((v, i) => v + j[i]), l: c.l, fov: c.fov }; },
      t => { if (t < SOUT + .2) { const up = u(t, ASO - .65, ASO - .45) * (1 - u(t, ASO + .2, ASO + .4)), r = t < SOUT ? 470 : 120 + 350 * (1 - sm((t - SOUT) / .2));
          return { chars: () => [], fx: [], over: [{ k: 'cebo', p: [4.6, GY + .98, -17.15], up }], top: [{ k: 'mira', r, sx: 6 * Math.sin(t * 2.1), sy: 4 * Math.sin(t * 2.7) }], word: word(t) }; }
        const tt = t - SOUT - .2, resp = .6 + .4 * Math.sin(tt * 3.4), e = ENE({ front: true, face: 'k_sonrisa', look: [-6, 2], breath: .5 + .5 * Math.sin(tt * 3.4) });
        const r = 120 + 1580 * sm(tt / .35);
        return { chars: () => [JSON.parse(JSON.stringify(e))], fx: [{ k: 'alientoG', id: 'e', a: resp }],
          over: t > ERR - 1.25 ? [{ k: 'sello', onId: 'e', dx: -700, dy: 1480, rr: 260, c: u(t, ERR - 1.2, ERR - .6), s: u(t, ERR - .12, ERR + .15), sxy: [560, 520] }] : [], top: r < 1690 ? [{ k: 'mira', r }] : [], word: word(t) }; }); }

  // ===== H · VERÁS — «Verás: con este frío, cada vez que respiras te sale humo, como a una chimenea.»
  // v3: ya NO vuela al bosque (la cabaña es otro escenario, con corte): el enemigo, de perfil y contento, coge aire y suelta tres bocanadas
  // de vaho cada vez más grandes («respiras», «humo», «chimenea»); la cámara se aparta y sube un poco siguiendo la columna de vaho.
  { const T = TT('H'), RS = wl('H', 'respiras'), HU = wl('H', 'humo'), CH_ = wl('H', 'chimenea'), word = () => '';
    const pc = path([NUBE, { p: [8.5, 3.45, -68.0], l: [6.5, 3.3, -73.6], f: 38 }, { p: [8.9, 3.85, -67.4], l: [6.4, 3.9, -73.6], f: 44 }], T, easeIO(.15, .3, .3));
    const puff = t => Math.max(...[[RS, .6], [HU, .8], [CH_, 1]].map(([w, g]) => g * u(t, w - .1, w + .05) * (1 - u(t, w + .55, w + .9))));
    add('H_veras', T, t => { const c = pc(t), j = hand(t, .01); return { p: c.p.map((v, i) => v + j[i]), l: c.l, fov: c.fov, noFire: true }; },
      t => { const inh = [RS, HU, CH_].some(w => t > w - .45 && t < w - .1), e = ENE({ front: true, face: inh ? 'k_esfuerzo' : 'k_sonrisa', look: [-6, 2], breath: inh ? 1 : .3 });
        return { chars: () => [JSON.parse(JSON.stringify(e))], fx: [{ k: 'alientoG', id: 'e', a: .35 + .65 * puff(t) }], word: word(t) }; }); }

  // ===== CORTE → I · EL CAZADOR (aprobado, clip84d) — «Y desde lejos, igual que sabes qué casa tiene gente por el humo del tejado… se sabe dónde hay alguien respirando.»
  // v3 (el usuario: «la cabaña tiene que ser otro escenario, ahí sí puedes hacer un corte»): el bosque y la cabaña están en su propio sitio (x −220 en el
  // Blender, con colinas alrededor) y al atardecer; se entra con CORTE.
  { const Tn = TT('I'), k = SRC.d.CLIP84.T / Tn, DX = -220, sh = v => [v[0] + DX, v[1], v[2]];
    add('I_cazador', Tn, t => { const c = SRC.d.CLIP84.cam(t * k); return Object.assign({}, c, { p: sh(c.p), l: sh(c.l), mood: 'tarde' }); },
      t => { const r = SRC.d.CLIP84.scene(t * k), ch = r.chars; return Object.assign({}, r, { chars: () => ch().map(c => Object.assign(c, { foot: sh(c.foot) })) }); }, { cut: true }); }

  // ===== J · NO ECHA HUMO — «Con la boca llena de nieve, el aliento del heladero sale frío… y no echa humo.» Del negro del humo al vaho del compañero.
  // v2: se mete otro puñado (¡ñam! con migas); el compañero echa una nube enorme → ✗; el heladero sopla con fuerza y solo le salen COPOS → ✓;
  // el compañero aguanta la respiración (se pone rojo)… y le explota la nube.
  const S1 = { p: [3.55, GY + 1.85, -21.2], l: [3.55, GY + 1.85, -16.7], f: 40 };
  { const T = TT('J'), ALI = wl('J', 'aliento'), SAL = wl('J', 'sale'), NO = wl('J', 'no'), word = () => '';
    const pc = path([{ p: [3.9, GY + 2.1, -21.4], l: [3.95, GY + 2.45, -16.7], f: 40 }, { p: [3.8, GY + 1.95, -21.3], l: [3.85, GY + 1.9, -16.7], f: 40 }, { p: [3.6, GY + 1.85, -20.6], l: [3.55, GY + 1.85, -16.7], f: 38 }, S1], T, easeIO(.05, .3, .3));
    const BITE = .95;
    add('J_nohumo', T, t => { const c = pc(t), j = hand(t); return { p: c.p.map((v, i) => v + j[i]), l: c.l, fov: c.fov, thermo: TH }; },
      t => { const sopla = t > SAL - .05 && t < NO + .3, aguanta = u(t, NO - .05, NO + .25) * (1 - u(t, NO + .75, NO + .85)), explota = t > NO + .8;
        const handR = K(t, [[0, [140, 60]], [.3, [140, 60]], [.55, [-200, -200]], [BITE - .05, [-250, -270]], [BITE + .05, MOUTH_R], [1.25, MOUTH_R], [1.55, [140, 60]]]);
        const hel = hel0({ face: sopla ? 'k_esfuerzo' : t > BITE && t < 1.3 ? 'k_contento' : 'k_chulo', look: [4, 2], lean: sopla ? 6 : 0, head: [N(t, 1) * 2 + (t > BITE && t < 1.4 ? 3 * Math.abs(Math.sin(t * 16)) : 0), 0, sopla ? 5 : 0],
          pose: { L: { d: [-140, 60] }, R: t > .25 && t < 1.5 ? { d: handR, prop: t < BITE ? 'nieve' : undefined, ps: .9, front: 1 } : { d: [140, 60] } } });
        const com = com0({ face: aguanta > .1 ? 'k_ahogo' : explota ? 'k_sorpresa' : t > ALI ? 'k_contento' : 'k_chulo', look: t > SAL ? [-16, 0] : [-6, 2], skin: mixC(PIEL, ROJA, aguanta * .9), lean: explota ? -8 : 0,
          head: [N(t, 3) * 2 + aguanta * 3 * Math.sin(t * 40), 0, 0], pose: { L: { d: [-120, 120] }, R: { d: t > ALI && t < SAL ? [-200, -300] : [120, 150], front: 1 } } });
        const fx = [{ k: t > ALI - .1 && t < SAL + .4 ? 'alientoG' : 'aliento', id: 'c', a: aguanta > .3 ? 0 : 1 }, { k: 'migas', id: 'h', a: t > BITE ? cl((t - BITE) / .6) : 0 }, { k: 'bocaNieve', id: 'h', a: t > BITE ? .45 : 0, s: 1.6 },
          { k: 'icono', id: 'c', ok: 0, a: u(t, ALI + .3, ALI + .55) }, { k: 'copos', id: 'h', a: sopla ? 1 : 0, t }, { k: 'icono', id: 'h', ok: 1, a: u(t, SAL + .1, SAL + .35) }];
        if (explota) fx.push({ k: 'alientoG', id: 'c', a: 1 }, { k: 'migas', id: 'c', a: cl((t - NO - .8) / .5) });
        return { chars: () => [hel, com].map(c => JSON.parse(JSON.stringify(c))), fx, word: word(t), fade: 1 - u(t, 0, .7) }; }); }

  // ===== K · ESPERA… Y LA NUBECITA — «Así que el heladero espera… espera… y detrás de la roca sube una nubecita blanca.» (+ MEGA FLECHA)
  const ARW = { p: [6.6, 3.8, -63.4], l: [7.9, 4.6, -74], f: 42 };
  { const T = TT('K'), word = () => '';
    const S2 = { p: [3.0, GY + 1.75, -21.4], l: [3.35, GY + 1.6, -16.7], f: 40 };
    // (v10) sin vuelo lento por la nieve vacía: giro RÁPIDO (0,4 s) desde la granja y ZOOM a la roca, donde cae la flecha
    const K3 = { p: [2.9, GY + 1.7, -21.0], l: [3.25, GY + 1.6, -16.7], f: 36 }, ZK = { p: [3.4, GY + 2.3, -21.5], l: [6.9, 3.3, -73.6], f: 11 }, WK = 2.6;
    const pc = chain([[path([S1, S2, K3], WK, easeIO(.2, .3, .3)), WK], [path([K3, { p: [3.2, GY + 2.0, -21.3], l: [11.5, GY + 2.2, -22.5], f: 24 }, ZK], .4, easeIO(.15, .5, .3)), .4],
      [path([ZK, { p: [3.4, GY + 2.3, -21.5], l: [7.1, 3.5, -73.6], f: 9 }], T - WK - .4, easeIO(.1, .3, .4)), T - WK - .4]]);
    const DROP = wl('K', 'sube');
    add('K_nubecita', T, t => { const c = pc(t), j = hand(t, .015), d = cl((t - DROP) / .55), sh = t > DROP + .5 && t < DROP + .8 ? .04 * Math.sin(t * 90) * Math.exp(-(t - DROP - .5) * 8) : 0;
      return { p: c.p.map((v, i) => v + j[i] + (i === 1 ? sh : 0)), l: c.l, fov: c.fov, thermo: TH, arrow: t > DROP - .05 ? { drop: d, burst: cl((t - DROP - .45) / .8), wob: 1, wobT: Math.max(0, t - DROP - .5) } : undefined }; },
      t => { const E2 = wl('K', 'espera', 1), duerme = u(t, .5, .9);
        // v2: espera… le crece un carámbano en la nariz y le cae nieve en el casco; reloj a toda velocidad; el compañero se duerme (zetas y pompa)
        const hel = hel0({ face: 'k_chulo', look: [0, 4], head: [4, 0, -4], flip: true, blink: 0, pose: { L: { d: [-420, -230] }, R: { d: [120, -180] } }, gun: { ang: 186, ps: 1.25, hand: 'R' } });
        const com = com0({ face: 'k_ahogo', look: [-10, 6], head: [N(t, 3) * 3 + duerme * 10 * Math.sin(t * 2.4), duerme * 6, -8 * duerme], lean: -4 * duerme }), e = ENE({ front: true, look: [0, 4], face: 'k_sonrisa', breath: .5 + .5 * Math.sin(t * 3) });
        const enGranja = t < 2.8, rel = u(t, .6, .85) * (1 - u(t, E2 + .5, E2 + .7));
        return { chars: () => (enGranja ? [hel, com] : [e]).map(c => JSON.parse(JSON.stringify(c))),
          fx: enGranja ? [{ k: 'bocaNieve', id: 'h', a: .4, s: 1.6 }, { k: 'aliento', id: 'c', a: 1 - duerme }, { k: 'zzz', id: 'c', a: duerme, t }, { k: 'carambano', id: 'h', a: u(t, .2, E2 + .4) }, { k: 'nieveCabeza', id: 'h', a: .25 + .6 * u(t, .3, E2 + .4) }] : [{ k: 'alientoG', id: 'e', a: u(t, 3.5, 3.9) }],
          over: enGranja && rel > 0 ? [{ k: 'reloj', a: rel, t }] : [], word: word(t) }; }); }

  // ===== CORTE 2 → L · FINAL — «Su compañero le quita el fusil, se mete un puñado de nieve en la boca… y dispara.» + la cámara sigue la bala hasta la roca
  { const T = 7.5, FIRE = 5.0, word = () => '';
    // el tramo se diseñó con el disparo en 5.0: hasta el disparo se acelera un poco para que caiga en «dispara», después va a su ritmo
    const addWarp = (name, T0, F0, Fn, cam, scene, ex) => { const d = F0 - Fn, w = t => t < Fn ? t * F0 / Fn : t + d; add(name, T0 - d, t => cam(w(t)), t => scene(w(t)), ex); };
    const F1 = { p: [2.6, GY + 1.75, -21.6], l: [2.6, GY + 1.6, -16.7], f: 40 };
    // (v10) tras el disparo: giro RÁPIDO (0,3 s) y ZOOM al enemigo desde la granja (antes: vuelo lento por la nieve vacía)
    const L3 = { p: [2.5, GY + 1.72, -21.0], l: [2.7, GY + 1.6, -16.7], f: 36 }, ZL = { p: [3.0, GY + 2.2, -21.6], l: [6.6, 2.65, -73.6], f: 10 };
    const pc = chain([[path([F1, { p: [2.6, GY + 1.75, -21.2], l: [2.6, GY + 1.6, -16.7], f: 37 }, L3], FIRE + .1, easeIO(.2, .2, .4)), FIRE + .1],
      [path([L3, { p: [2.8, GY + 1.95, -21.3], l: [11, GY + 2.1, -22.5], f: 22 }, ZL], .3, easeIO(.15, .5, .3)), .3], [path([ZL, { p: [3.0, GY + 2.2, -21.6], l: [6.6, 2.55, -73.6], f: 4.6 }], T - FIRE - .4, easeIO(.1, .4, .3)), T - FIRE - .4]]);
    addWarp('L_final', T, FIRE, wl('L', 'dispara') + .12, t => { const c = pc(t), j = hand(t, .015), sh = t > FIRE && t < FIRE + .35 ? .05 * Math.exp(-(t - FIRE) * 9) * Math.sin(t * 95) : 0;
      return { p: c.p.map((v, i) => v + j[i] + (i === 0 ? sh : 0)), l: c.l, fov: c.fov, thermo: TH, arrow: { drop: 1, burst: 0, wob: 0 } }; },
      t => { const quita = u(t, .5, .9), frio = u(t, 2.6, 3.0), apunta = u(t, 3.9, 4.4);
        const com = com0({ foot: [3.1, KN, -16.75], flip: true, face: t < 1.0 ? 'k_esfuerzo' : t < 2.4 ? 'k_chulo' : t < FIRE - .4 ? 'k_ahogo' : 'k_esfuerzo', look: [-18, 0], lean: t < 1.0 ? 10 * quita : 4,
          skin: mixC(PIEL, AZUL, frio * .7), head: [N(t, 3) * 2 + frio * 2 * Math.sin(t * 60), 0, 4],
          pose: { L: { d: t < 1.6 ? [-380, -120] : t < 3.6 ? [-120, 150] : [-420, -230] }, R: { d: t < 1.6 ? [60, -120] : t < 3.6 ? K(t, [[1.6, [60, -120]], [2.2, [-200, -420]], [3.4, [-190, -400]], [3.6, [120, -180]]]) : [120, -180], front: 1 } },
          gun: t > .7 ? (t < 1.6 ? { ang: 160, ps: 1.25, hand: 'R' } : t < 3.6 ? { ang: -100, ps: 1.25, hand: 'L' } : { ang: K(t, [[3.6, 120], [4.4, 186]]), ps: 1.25, hand: 'R' }) : undefined });
        const hel = hel0({ foot: [2.0, KN, -16.6], face: 'k_sorpresa', look: [18, 0], head: [-6 * quita, 0, -8 * quita], lean: -6 * quita, flip: t < .7,
          pose: t < .7 ? { L: { d: [-420, -230] }, R: { d: [120, -180] } } : { L: { d: [380, -60], front: 1 }, R: { d: [-120, 120] } }, gun: t < .7 ? { ang: 186, ps: 1.25, hand: 'R' } : undefined });
        const enRoca = t > FIRE + .4, HITL = 6.3, golpe = t > HITL ? t - HITL : -1;
        const fx = enRoca ? [] : [{ k: 'bocaNieve', id: 'c', a: t > 2.2 && t < FIRE + .6 ? .5 : 0, s: 1.6 }, { k: 'escalofrio', id: 'c', a: frio * (1 - u(t, 4.0, 4.4)) }, { k: 'aliento', id: 'c', a: t < 2.2 ? 1 : 0 }, { k: 'disparo', id: 'c', a: t > FIRE && t < FIRE + .5 ? 1 - (t - FIRE) / .5 : 0 }];
        // (v3, el usuario: «al final, cuando dispara, no recibe el balazo») → ¡PLAF! en la capucha, sacudida, cara de pasmo, KO con estrellitas
        const e = ENE({ front: true, look: golpe < 0 ? [-10, 4] : [0, 0], face: golpe < 0 ? 'k_sonrisa' : golpe < .35 ? 'k_saltones' : 'k_pasmado', blink: golpe > .45 ? 1 : 0,
          head: golpe > 0 ? [18 * Math.exp(-golpe * 6) * Math.sin(golpe * 40), -30 * Math.exp(-golpe * 5), 14 * Math.exp(-golpe * 4)] : [0, 0, 0], breath: golpe < 0 ? .5 + .5 * Math.sin(t * 3) : 0 });
        const fxE = enRoca ? [{ k: 'alientoG', id: 'e', a: golpe < 0 ? 1 : 0 }, { k: 'impacto', id: 'e', x: 900, y: 1100, a: golpe < 0 ? 0 : cl(golpe / .7) }, { k: 'estrellas', id: 'e', y: 1150, a: golpe > .4 ? u(t, HITL + .4, HITL + .6) : 0, t }] : fx;
        return { chars: () => (enRoca ? [e] : t > FIRE + .15 ? [] : [hel, com]).map(c => JSON.parse(JSON.stringify(c))), fx: fxE, word: word(t) }; }, { cut: true }); }   // (v9) tras el disparo la cámara vuela: sin compañeros (su nieve dibujada se quedaba flotando en el cielo)

  // ---------- montaje ----------
  let acc = 0; SEG.forEach(s => { s.t0 = acc; acc += s.T; });
  const T = acc;
  const at = t => { let s = SEG[0]; for (const x of SEG) if (t >= x.t0) s = x; return [s, Math.min(s.T, t - s.t0)]; };
  function cam(t) { const [s, lt] = at(t); return s.cam(lt); }
  // subtítulos BLANCOS palabra a palabra con los tiempos reales de la voz: trozos de 1–2 palabras (las cortitas van con la siguiente)
  const CH = []; { let cur = [];
    const flush = () => { if (cur.length) CH.push([cur[0][0], cur[cur.length - 1][1], cur.map(w => w[2]).join(' ').replace(/[,.:]+$/, '').toUpperCase()]); cur = []; };
    VOZ.forEach((w, i) => { const nx = VOZ[i + 1]; if (cur.length && (cur.map(x => x[2]).join(' ') + ' ' + w[2]).length > 17) flush(); cur.push(w);
      const txt = cur.map(x => x[2]).join(' '), corta = nrm(w[2]).length <= 3 && !/[,.:…?!»]$/.test(w[2]);
      if (!nx || nx[3] !== w[3] || /[.:…?!»]$/.test(w[2]) || (/,$/.test(w[2]) && !/^«/.test(txt)) || (!corta && (cur.length >= 2 || nrm(w[2]).length >= 9)) || (nx && nrm(nx[2]).length >= 9 && !corta) || cur.length >= 3) flush(); }); }
  const sub = t => { let r = ''; for (let i = 0; i < CH.length; i++) { const c = CH[i], nx = CH[i + 1]; if (t >= c[0] - .04 && (!nx || t < nx[0] - .04)) r = (nx && nx[0] - c[1] > .7 && t > c[1] + .35) || (!nx && t > c[1] + .5) ? '' : c[2]; } return r; };
  function scene(t) { const [s, lt] = at(t); const r = s.scene(lt); r.k = (t * .45) % 1; r.word = sub(t); return r; }
  G.CLIP84 = { T, FPS: 30, cam, scene, SEG: SEG.map(s => [s.name, +s.t0.toFixed(2), s.T]), CH };
})(window);
