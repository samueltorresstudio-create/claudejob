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
  const easeIO = (a = .2, b = .2, m = .25) => x => m + (1 - m) * sm(x / a) * sm((1 - x) / b);       // arranca y frena suave (nunca 0 del todo)
  const hand = (t, s = .02) => [N(t * 1.3, 1) * s, N(t * 1.1, 4) * s * .8, N(t * 1.2, 7) * s];        // cámara al hombro, suave
  const C = o => ({ p: o.p, l: o.l, f: o.fov ?? o.f });
  const TH = { pos: [4.85, GY + 1.85, -17.32], v: -20, frost: 1 };                                    // el termómetro sigue colgado en la granja
  const hel0 = (o = {}) => Object.assign({ who: 'hel', id: 'h', foot: [3.05, KN, -16.75], wall: WT, face: 'k_chulo', look: [0, 4], pose: { L: { d: [-140, 60] }, R: { d: [140, 60] } } }, o);
  const com0 = (o = {}) => Object.assign({ who: 'com', id: 'c', foot: [4.05, KN, -16.7], wall: WT, face: 'k_chulo', look: [-12, 0], pose: { L: { d: [-120, 120] }, R: { d: [120, 150] } } }, o);
  const ENE = (o = {}) => Object.assign({ who: 'ene', id: 'e', foot: [6.6, 'SUELO-', -45.6], face: 'k_chulo', look: [-18, 4], head: [-6, 0, -6], legIK: CROUCH, pose: { L: { d: [400, 60] }, R: { d: [-10, 470] } }, gun: { ang: 172, ps: 1.3, hand: 'L' } }, o);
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
    const pc = path([C(Aend), { p: [3.6, GY + 1.75, -21.0], l: [3.55, GY + 1.6, -16.7], f: 38 }, { p: [3.45, GY + 1.72, -20.8], l: [3.5, GY + 1.6, -16.7], f: 35 }, C(Bst)], T, easeIO(.12, .25, .2));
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
  const ROCA = { p: [4.6, GY + 1.9, -20.2], l: [5.2, 2.7, -46.3], f: 15 };
  { const T = TT('D'), word = W(spread(0, 4.3, ['Y SE PONE', 'MÁS RARO', 'SE PASA', 'HORAS', 'SIN MOVERSE', 'MIRANDO', 'UNA SOLA', 'ROCA']));
    const pc = path([C(Cend), { p: [3.3, GY + 1.66, -20.4], l: [3.15, GY + 1.6, -16.7], f: 30 }, { p: [3.6, GY + 2.5, -19.6], l: [4.0, GY + 1.8, -28], f: 34 }, ROCA], T,
      x => x < .42 ? .25 : .25 + 1.6 * sm((x - .42) / .2) * sm((1 - x) / .25));
    add('D_roca', T, t => { const c = pc(t), j = hand(t, .012); return { p: c.p.map((v, i) => v + j[i]), l: c.l, fov: c.fov, thermo: TH }; },
      t => { const hel = hel0({ face: 'k_chulo', look: [0, 6], blink: 0, head: [0, 0, 0], foot: [3.05, KN, -16.75] });
        const com = com0({ face: t < 1.4 ? 'k_chulo' : 'k_sorpresa', look: [-16, 0], head: [N(t, 3) * 2, 0, -6 * u(t, 1.2, 1.6)], pose: { L: { d: [-120, 120] }, R: { d: K(t, [[1.3, [120, 150]], [1.8, [-200, -260]]]), front: 1 } } });
        const sn = u(t, .2, 1.8);       // «horas»: se le acumula la nieve encima y se le hace un carámbano en la nariz (bocaNieve congelada)
        return { chars: () => [hel, com].map(c => JSON.parse(JSON.stringify(c))), fx: [{ k: 'bocaNieve', id: 'h', a: .3 + .2 * sn, s: 1.6 }, { k: 'aliento', id: 'c', a: 1 }], word: word(t), snow: 1 + sn }; }); }

  // ===== E · EL APODO — «Desde ese día, todos le llaman el heladero. —Oye, heladero, ¿hoy de qué sabor?»
  { const T = TT('E'), OYE = wl('E', 'oye'), word = () => '';
    const WIDE = { p: [4.1, GY + 2.1, -24.6], l: [4.1, GY + 1.6, -16.7], f: 50 };
    const pc = path([ROCA, { p: [4.6, GY + 2.6, -21.4], l: [10.0, GY + 2.6, -19.0], f: 42 }, WIDE, { p: [4.05, GY + 2.05, -24.0], l: [4.1, GY + 1.6, -16.7], f: 48 }], T,
      x => x < .25 ? .35 + 1.3 * sm(x / .08) : .35 * (1 - sm((x - .25) / .15)) + .12);
    add('E_apodo', T, t => { const c = pc(t), j = hand(t); return { p: c.p.map((v, i) => v + j[i]), l: c.l, fov: c.fov, thermo: TH }; },
      t => { const up = k => u(t, .9 + k * .25, 1.3 + k * .25), rie = t > 1.6 ? Math.abs(Math.sin(t * 10)) : 0;
        const otro = (who, id, x, k, face) => ({ who, id, foot: [x, KN - 1.1 * (1 - up(k)), -16.65], wall: WT, face, talk: rie * .6, head: [N(t, k) * 3 + rie * 4, -rie * 6, 0], look: [x < 3.05 ? 14 : -14, 0], pose: { L: { d: [-120, 120] }, R: { d: [120, 150] } } });
        const gor = otro('gor4', 'g', 5.25, 0, t > 3.3 ? 'k_contento' : 'k_contento'); if (t > OYE + .05) { gor.talk = .9; gor.face = 'k_chulo'; }
        const chars = [hel0({ face: 'k_chulo', look: [0, 6] }), com0({ face: 'k_contento', talk: t < OYE ? rie * .5 : 0, look: [-16, 0] }), otro('baj4', 'b', 1.85, 1, 'k_contento'), gor, otro('sar4', 's', 6.4, 2, 'k_contento')];
        const fx = [{ k: 'bocaNieve', id: 'h', a: .4, s: 1.6 }, { k: 'aliento', id: 'c', a: 1 }, { k: 'aliento', id: 'b', a: up(1) }, { k: t > OYE + .05 ? 'alientoG' : 'aliento', id: 'g', a: up(0) }, { k: 'aliento', id: 's', a: up(2) }];
        return { chars: () => chars.map(c => JSON.parse(JSON.stringify(c))), fx, word: word(t) }; }); }

  // ===== CORTE 1 → F · EL ENEMIGO — «Mientras, al otro lado, el francotirador enemigo está tumbado bajo la nieve, blanco sobre blanco. Nadie le ve. Él lo ve todo.»
  const EYE = { p: [9.0, 3.05, -42.2], l: [6.4, 2.65, -45.6], f: 36 };
  { const T = TT('F'), word = W(spread(0, 8.2, ['MIENTRAS', 'AL OTRO LADO', 'EL FRANCOTIRADOR', 'ENEMIGO', 'ESTÁ TUMBADO', 'BAJO LA NIEVE', 'BLANCO', 'SOBRE BLANCO', 'NADIE LE VE', 'ÉL LO', 'VE TODO']));
    const pc = path([{ p: [13.5, 5.2, -35.0], l: [5.4, 2.3, -46], f: 42 }, { p: [11.6, 4.0, -38.6], l: [5.6, 2.5, -46], f: 40 }, { p: [9.6, 3.15, -41.6], l: [5.8, 2.7, -46.1], f: 38 }, EYE], T, easeIO(.1, .2, .45));
    add('F_enemigo', T, t => { const c = pc(t), j = hand(t, .015); return { p: c.p.map((v, i) => v + j[i]), l: c.l, fov: c.fov }; },
      t => { const abre = u(t, 2.4, 2.6), mira = t > 6.9 ? K(t, [[6.9, [-18, 4]], [7.3, [10, 2]], [7.7, [-14, 6]], [8.1, [-18, 4]]]) : [-18, 4];
        const e = ENE({ blink: abre < .5 ? 1 : 0, look: mira });
        return { chars: () => [JSON.parse(JSON.stringify(e))], fx: [{ k: 'enterrado', id: 'e', a: 1 }, { k: 'aliento', id: 'e', a: .5 * abre }], word: word(t) }; }, { cut: true }); }

  // ===== G · RESPIRA TRANQUILO — «Solo tiene que esperar a que alguien asome… y respirar tranquilo. Y ese es justo su error.»
  const NUBE = { p: [8.4, 3.4, -42.6], l: [6.2, 3.3, -45.6], f: 36 };
  { const T = TT('G'), word = W([[0, 'SOLO TIENE'], [.6, 'QUE ESPERAR'], [1.2, 'A QUE ALGUIEN'], [1.8, 'ASOME…'], [2.6, 'Y RESPIRAR'], [3.2, 'TRANQUILO'], [4.2, 'Y ESE ES'], [4.8, 'JUSTO'], [5.3, 'SU ERROR']]);
    const pc = path([EYE, { p: [8.8, 3.1, -42.4], l: [6.4, 2.75, -45.6], f: 36 }, { p: [8.6, 3.25, -42.5], l: [6.3, 3.0, -45.6], f: 36 }, NUBE], T, x => x < .65 ? .15 : .15 + 1.2 * sm((x - .65) / .2));
    add('G_respira', T, t => { const c = pc(t), j = hand(t, .012); return { p: c.p.map((v, i) => v + j[i]), l: c.l, fov: c.fov }; },
      t => { const resp = t > 2.6 ? .55 + .45 * Math.sin((t - 2.6) * 3.2) : .5, e = ENE({ face: t > 2.6 ? 'k_contento' : 'k_chulo', look: K(t, [[0, [-18, 4]], [1.0, [-6, 2]], [1.8, [-18, 4]]]), head: [-6, -4 * Math.max(0, Math.sin((t - 2.6) * 3.2)), -6] });
        return { chars: () => [JSON.parse(JSON.stringify(e))], fx: [{ k: 'enterrado', id: 'e', a: 1 }, { k: t > 2.6 ? 'alientoG' : 'aliento', id: 'e', a: resp }], word: word(t) }; }); }

  // ===== H · VERÁS — «Verás: con este frío, cada vez que respiras te sale humo, como a una chimenea.» La cámara sigue el vaho hacia el cielo y vuela al bosque.
  const Dst = SRC.d.CLIP84.cam(0);
  { const T = TT('H'), word = W(spread(0, 5.1, ['VERÁS', 'CON ESTE FRÍO', 'CADA VEZ', 'QUE RESPIRAS', 'TE SALE', 'HUMO', 'COMO A UNA', 'CHIMENEA']));
    const pc = path([NUBE, { p: [7.6, 6.0, -42.2], l: [2.0, 8.5, -40.0], f: 44 }, { p: [0, 20, -36], l: [-30, 12, -30], f: 50 }, { p: [-36, 18, -24], l: [-62, 8, -28], f: 52 },
      { p: [-52, 7.5, -15.5], l: [-59, 3.6, -18.4], f: 44 }, C(Dst)], T, x => .06 + 1.4 * sm(x / .2) * sm((1 - x) / .4));
    add('H_veras', T, t => { const c = pc(t); return { p: c.p, l: c.l, fov: c.fov, noFire: true }; },
      t => { const caz = t > 3.6 ? SRC.d.CLIP84.scene(0) : null, e = ENE({ face: 'k_contento' });
        const chars = t < 1.6 ? [e] : [];
        return { chars: () => [...chars.map(c => JSON.parse(JSON.stringify(c))), ...(caz ? caz.chars() : [])], fx: [...(t < 1.6 ? [{ k: 'enterrado', id: 'e', a: 1 }, { k: 'alientoG', id: 'e', a: 1 }] : []), ...(caz ? caz.fx : [])], word: word(t) }; }); }

  // ===== I · EL CAZADOR (aprobado, clip84d) — «Y desde lejos, igual que sabes qué casa tiene gente por el humo del tejado… se sabe dónde hay alguien respirando.»
  { const Tn = TT('I'), k = SRC.d.CLIP84.T / Tn; add('I_cazador', Tn, t => SRC.d.CLIP84.cam(t * k), t => SRC.d.CLIP84.scene(t * k)); }

  // ===== J · NO ECHA HUMO — «Con la boca llena de nieve, el aliento del heladero sale frío… y no echa humo.» Del negro del humo al vaho del compañero.
  const S1 = { p: [3.55, GY + 1.85, -21.2], l: [3.55, GY + 1.85, -16.7], f: 40 };
  { const T = TT('J'), word = () => '';
    const pc = path([{ p: [3.9, GY + 2.1, -21.4], l: [3.95, GY + 2.45, -16.7], f: 40 }, { p: [3.8, GY + 1.95, -21.3], l: [3.85, GY + 1.9, -16.7], f: 40 }, { p: [3.6, GY + 1.85, -20.6], l: [3.55, GY + 1.85, -16.7], f: 38 }, S1], T, easeIO(.05, .3, .3));
    add('J_nohumo', T, t => { const c = pc(t), j = hand(t); return { p: c.p.map((v, i) => v + j[i]), l: c.l, fov: c.fov, thermo: TH }; },
      t => { const hel = hel0({ face: 'k_chulo', look: [4, 2] }), com = com0({ face: t > 3.4 ? 'k_sorpresa' : 'k_chulo', look: t > 3.4 ? [-16, 0] : [-6, 2], pose: { L: { d: [-120, 120] }, R: { d: t > 3.6 ? [-240, -330] : [120, 150], front: 1 } } });
        return { chars: () => [hel, com].map(c => JSON.parse(JSON.stringify(c))), fx: [{ k: 'alientoG', id: 'c', a: 1 }, { k: 'bocaNieve', id: 'h', a: .45, s: 1.6 }], word: word(t), fade: 1 - u(t, 0, .7) }; }); }

  // ===== K · ESPERA… Y LA NUBECITA — «Así que el heladero espera… espera… y detrás de la roca sube una nubecita blanca.» (+ MEGA FLECHA)
  const ARW = { p: [6.6, 3.8, -35.4], l: [7.9, 4.6, -46], f: 42 };
  { const T = TT('K'), word = () => '';
    const S2 = { p: [3.0, GY + 1.75, -21.4], l: [3.35, GY + 1.6, -16.7], f: 40 };
    const pc = path([S1, S2, { p: [2.9, GY + 1.7, -21.0], l: [3.25, GY + 1.6, -16.7], f: 36 }, { p: [3.4, GY + 2.6, -22.6], l: [4.6, GY + 1.6, -30], f: 44 }, { p: [4.4, 3.4, -31.0], l: [6.0, 3.6, -46], f: 42 }, ARW], T,
      x => x < .4 ? .12 : .12 + 1.6 * sm((x - .4) / .1) * sm((1 - x) / .25));
    const DROP = wl('K', 'sube');
    add('K_nubecita', T, t => { const c = pc(t), j = hand(t, .015), d = cl((t - DROP) / .55), sh = t > DROP + .5 && t < DROP + .8 ? .04 * Math.sin(t * 90) * Math.exp(-(t - DROP - .5) * 8) : 0;
      return { p: c.p.map((v, i) => v + j[i] + (i === 1 ? sh : 0)), l: c.l, fov: c.fov, thermo: TH, arrow: t > DROP - .05 ? { drop: d, burst: cl((t - DROP - .45) / .8), wob: 1, wobT: Math.max(0, t - DROP - .5) } : undefined }; },
      t => { const hel = hel0({ face: 'k_chulo', look: [0, 4], head: [4, 0, -4], flip: true, pose: { L: { d: [-420, -230] }, R: { d: [120, -180] } }, gun: { ang: 186, ps: 1.25, hand: 'R' } });
        const com = com0({ face: 'k_ahogo', look: [-16, 0], head: [N(t, 3) * 3, 0, 0] }), e = ENE({ flip: true, look: [-10, 4], legIK: CROUCH, pose: { L: { d: [-380, -120] }, R: { d: [-120, -110] } }, gun: { ang: 8, ps: 1.3, hand: 'L' } });
        const enGranja = t < 2.9;
        return { chars: () => (enGranja ? [hel, com] : [e]).map(c => JSON.parse(JSON.stringify(c))), fx: enGranja ? [{ k: 'bocaNieve', id: 'h', a: .4, s: 1.6 }, { k: 'aliento', id: 'c', a: 1 }] : [{ k: 'enterrado', id: 'e', a: 1 }, { k: 'alientoG', id: 'e', a: u(t, 3.5, 3.9) }], word: word(t) }; }); }

  // ===== CORTE 2 → L · FINAL — «Su compañero le quita el fusil, se mete un puñado de nieve en la boca… y dispara.» + la cámara sigue la bala hasta la roca
  { const T = 7.5, FIRE = 5.0, word = () => '';
    // el tramo se diseñó con el disparo en 5.0: hasta el disparo se acelera un poco para que caiga en «dispara», después va a su ritmo
    const addWarp = (name, T0, F0, Fn, cam, scene, ex) => { const d = F0 - Fn, w = t => t < Fn ? t * F0 / Fn : t + d; add(name, T0 - d, t => cam(w(t)), t => scene(w(t)), ex); };
    const F1 = { p: [2.6, GY + 1.75, -21.6], l: [2.6, GY + 1.6, -16.7], f: 40 };
    const pc = path([F1, { p: [2.6, GY + 1.75, -21.2], l: [2.6, GY + 1.6, -16.7], f: 37 }, { p: [2.5, GY + 1.72, -21.0], l: [2.7, GY + 1.6, -16.7], f: 36 }, { p: [2.4, GY + 1.9, -21.6], l: [3.0, GY + 1.7, -30], f: 44 }, { p: [4.2, 3.5, -30.5], l: [6.0, 3.6, -46], f: 40 }, ARW], T,
      x => x < .66 ? .04 : .04 + 2.2 * sm((x - .66) / .06) * sm((1 - x) / .2));
    addWarp('L_final', T, FIRE, wl('L', 'dispara') + .12, t => { const c = pc(t), j = hand(t, .015), sh = t > FIRE && t < FIRE + .35 ? .05 * Math.exp(-(t - FIRE) * 9) * Math.sin(t * 95) : 0;
      return { p: c.p.map((v, i) => v + j[i] + (i === 0 ? sh : 0)), l: c.l, fov: c.fov, thermo: TH, arrow: { drop: 1, burst: 0, wob: 0 } }; },
      t => { const quita = u(t, .5, .9), frio = u(t, 2.6, 3.0), apunta = u(t, 3.9, 4.4);
        const com = com0({ foot: [3.1, KN, -16.75], flip: true, face: t < 1.0 ? 'k_esfuerzo' : t < 2.4 ? 'k_chulo' : t < FIRE - .4 ? 'k_ahogo' : 'k_esfuerzo', look: [-18, 0], lean: t < 1.0 ? 10 * quita : 4,
          skin: mixC(PIEL, AZUL, frio * .7), head: [N(t, 3) * 2 + frio * 2 * Math.sin(t * 60), 0, 4],
          pose: { L: { d: t < 1.6 ? [-380, -120] : t < 3.6 ? [-120, 150] : [-420, -230] }, R: { d: t < 1.6 ? [60, -120] : t < 3.6 ? K(t, [[1.6, [60, -120]], [2.2, [-200, -420]], [3.4, [-190, -400]], [3.6, [120, -180]]]) : [120, -180], front: 1 } },
          gun: t > .7 ? (t < 1.6 ? { ang: 160, ps: 1.25, hand: 'R' } : t < 3.6 ? { ang: -100, ps: 1.25, hand: 'L' } : { ang: K(t, [[3.6, 120], [4.4, 186]]), ps: 1.25, hand: 'R' }) : undefined });
        const hel = hel0({ foot: [2.0, KN, -16.6], face: 'k_sorpresa', look: [18, 0], head: [-6 * quita, 0, -8 * quita], lean: -6 * quita, flip: t < .7,
          pose: t < .7 ? { L: { d: [-420, -230] }, R: { d: [120, -180] } } : { L: { d: [380, -60], front: 1 }, R: { d: [-120, 120] } }, gun: t < .7 ? { ang: 186, ps: 1.25, hand: 'R' } : undefined });
        const enRoca = t > 6.1;
        const fx = enRoca ? [{ k: 'enterrado', id: 'e', a: 1 }] : [{ k: 'bocaNieve', id: 'c', a: t > 2.2 && t < FIRE + .6 ? .5 : 0, s: 1.6 }, { k: 'escalofrio', id: 'c', a: frio * (1 - u(t, 4.0, 4.4)) }, { k: 'aliento', id: 'c', a: t < 2.2 ? 1 : 0 }, { k: 'disparo', id: 'c', a: t > FIRE && t < FIRE + .5 ? 1 - (t - FIRE) / .5 : 0 }];
        return { chars: () => (enRoca ? [ENE({ blink: 1, look: [0, 0], face: 'k_chulo' })] : [hel, com]).map(c => JSON.parse(JSON.stringify(c))), fx, word: word(t) }; }, { cut: true }); }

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
