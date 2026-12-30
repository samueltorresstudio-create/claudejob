// caras82.js (07-12-2026, vídeo 82): variantes de SORPRESA hechas a partir del trazo aprobado k_sorpresa (mismo pincel a mano).
// El círculo «emoji» limpio NO gustó al usuario: las variantes deforman el calco aprobado, no se dibujan de cero.
(function () {
  const S = CARAS_CALCO.k_sorpresa.split(/(?=M)/), info = S.map(q => { const n = q.match(/-?[\d.]+/g).map(Number), xs = n.filter((_, i) => i % 2 == 0), ys = n.filter((_, i) => i % 2);
    return { x0: Math.min(...xs), x1: Math.max(...xs), y0: Math.min(...ys), y1: Math.max(...ys) }; });
  const cy = info.map(o => (o.y0 + o.y1) / 2), up = info.map((o, i) => i).filter(i => info[i].y0 < 880).sort((a, b) => cy[a] - cy[b]).slice(0, 2), kind = info.map((o, i) => o.y0 > 880 ? 'm' : up.includes(i) ? 'b' : 'e');
  const map = (q, fn) => q.replace(/(-?[\d.]+),(-?[\d.]+)/g, (m, x, y) => { const r = fn(+x, +y); return r[0].toFixed(1) + ',' + r[1].toFixed(1); });
  function mk(o) { return S.map((q, i) => { const b = info[i], cx = (b.x0 + b.x1) / 2, cy = (b.y0 + b.y1) / 2, k = kind[i], w = (b.x1 - b.x0) / 2;
    if (k === 'b') return map(q, (x, y) => { const u = (x - cx) / w; return [cx + (x - cx) * o.bw, y - o.up - o.arch * (1 - u * u) + o.tilt * (cx < 640 ? u : -u)]; });
    if (k === 'e') return map(q, (x, y) => [cx + (x - cx) * o.ex, cy + (y - cy) * o.ey - o.eUp]);
    // boca (y su brillo): escala alrededor del centro de la boca
    const m = info[0], mx = (m.x0 + m.x1) / 2, my = (m.y0 + m.y1) / 2; return map(q, (x, y) => [mx + (x - mx) * o.mx + o.mdx, my + (y - my) * o.my]); }).join(''); }
  CARAS_CALCO.k_sorA = mk({ up: 40, arch: 22, tilt: 0, bw: 1, ex: .9, ey: 1.7, eUp: 4, mx: 1.05, my: 1.25, mdx: -10 });
  CARAS_CALCO.k_sorB = mk({ up: 60, arch: 34, tilt: -6, bw: 1.05, ex: .85, ey: 2.1, eUp: 8, mx: 1.1, my: 1.5, mdx: -20 });
  CARAS_CALCO.k_sorC = mk({ up: 30, arch: 14, tilt: 0, bw: 1, ex: 1, ey: 1.35, eUp: 0, mx: 1.25, my: 1.4, mdx: -15 });
})();

// ---- cambio de cara ANIMADO (usuario 07-12-2026: «no quiero que la cara sea un PNG que cambia al instante») ----
// Cada cara de calco se separa en piezas (boca + huecos de dientes, ojo izq/der, ceja izq/der) y cada pieza se transforma en la
// pieza equivalente de la cara nueva: la línea de la boca se dobla, las cejas se mueven, los ojos se abren o cierran.
// Los dientes (huecos) encogen hacia su sitio en la primera mitad y los nuevos crecen en la segunda, siguiendo a la boca.
const MORPH = (() => {
  const N = 56, cache = {};
  const parse = q => { const n = q.match(/-?[\d.]+/g).map(Number), P = []; for (let i = 0; i + 1 < n.length; i += 2) P.push([n[i], n[i + 1]]); return P; };
  const area = P => { let a = 0; for (let i = 0; i < P.length; i++) { const p = P[i], q = P[(i + 1) % P.length]; a += p[0] * q[1] - q[0] * p[1]; } return a / 2; };
  const cen = P => { let x = 0, y = 0; P.forEach(p => { x += p[0]; y += p[1]; }); return [x / P.length, y / P.length]; };
  const bb = P => { let a = [1e9, 1e9, -1e9, -1e9]; P.forEach(p => { a[0] = Math.min(a[0], p[0]); a[1] = Math.min(a[1], p[1]); a[2] = Math.max(a[2], p[0]); a[3] = Math.max(a[3], p[1]); }); return a; };
  function resample(P) { if (area(P) < 0) P = P.slice().reverse(); const L = [0]; for (let i = 0; i < P.length; i++) { const p = P[i], q = P[(i + 1) % P.length]; L.push(L[i] + Math.hypot(q[0] - p[0], q[1] - p[1])); }
    const tot = L[P.length], out = []; let j = 0; for (let k = 0; k < N; k++) { const d = tot * k / N; while (L[j + 1] < d) j++; const p = P[j], q = P[(j + 1) % P.length], u = (d - L[j]) / Math.max(1e-6, L[j + 1] - L[j]); out.push([p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u]); } return out; }
  function roles(f) { if (cache[f]) return cache[f]; const S = CARAS_CALCO[f].split(/(?=M)/).map(parse).filter(P => P.length > 2).map(P => ({ P, c: cen(P), b: bb(P), a: Math.abs(area(P)) }));
    const mg = S.filter(s => s.c[1] > 880), rest = S.filter(s => s.c[1] <= 880).sort((a, b) => a.c[1] - b.c[1]);
    const mo = mg.slice().sort((a, b) => b.a - a.a)[0], holes = mg.filter(s => s !== mo);
    const br = rest.slice(0, 2).sort((a, b) => a.c[0] - b.c[0]), ey = rest.slice(2, 4).sort((a, b) => a.c[0] - b.c[0]);
    return cache[f] = { mouth: mo && resample(mo.P), mb: mo && mo.b, holes, browL: br[0] && resample(br[0].P), browR: br[1] && resample(br[1].P), eyeL: ey[0] && resample(ey[0].P), eyeR: ey[1] && resample(ey[1].P) }; }
  function align(A, B) { const ca = cen(A), cb = cen(B); let best = 0, bv = 1e18; for (let s = 0; s < N; s++) { let v = 0; for (let i = 0; i < N; i += 2) { const a = A[i], b = B[(i + s) % N]; v += (a[0] - ca[0] - b[0] + cb[0]) ** 2 + (a[1] - ca[1] - b[1] + cb[1]) ** 2; } if (v < bv) { bv = v; best = s; } } return B.map((_, i) => B[(i + best) % N]); }
  const lerpP = (A, B, u) => A.map((a, i) => [a[0] + (B[i][0] - a[0]) * u, a[1] + (B[i][1] - a[1]) * u]);
  const ease = u => u < .5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2;
  const fx = v => v.toFixed(1), path = P => 'M' + P.map(p => fx(p[0]) + ',' + fx(p[1])).join('L') + 'Z';
  // hueco de diente que sigue a la boca: su posición relativa en la caja de la boca, escalado k hacia su centro
  function hole(h, mb0, mbu, k) { const c = h.c, rx = (c[0] - mb0[0]) / Math.max(1, mb0[2] - mb0[0]), ry = (c[1] - mb0[1]) / Math.max(1, mb0[3] - mb0[1]);
    const nc = [mbu[0] + rx * (mbu[2] - mbu[0]), mbu[1] + ry * (mbu[3] - mbu[1])], sx = (mbu[2] - mbu[0]) / Math.max(1, mb0[2] - mb0[0]), sy = (mbu[3] - mbu[1]) / Math.max(1, mb0[3] - mb0[1]);
    return h.P.map(p => [nc[0] + (p[0] - c[0]) * k * sx, nc[1] + (p[1] - c[1]) * k * sy]); }
  // polígonos de cada pieza para (cara origen, cara destino, avance u); los dientes van aparte
  function parts(f0, f1, u0) { const A = roles(f0), B = roles(f1), u = ease(Math.max(0, Math.min(1, u0))), P = {}, H = [];
    for (const r of ['mouth', 'eyeL', 'eyeR', 'browL', 'browR']) { const a = A[r], b = B[r]; P[r] = a && b ? lerpP(a, align(a, b), u) : (u < .5 ? a : b); }
    if (A.mouth && B.mouth) { const mbu = bb(P.mouth);
      if (u < .55) A.holes.forEach(h => { const k = 1 - u / .55; if (k > .05) H.push(hole(h, A.mb, mbu, k)); });
      if (u > .45) B.holes.forEach(h => { const k = (u - .45) / .55; if (k > .05) H.push(hole(h, B.mb, mbu, k)); }); }
    return { P, H }; }
  // HABLAR: la boca se abre desde su propia forma. Bocas finas (sonrisas, rayas): pasan a una «D» negra abierta cuyo borde de arriba
  // sigue la sonrisa, con dientes arriba si se abre mucho. Bocas que ya son huecos (rejilla de dientes, «O»): se estiran hacia abajo.
  // boca de hablar (referencias): la boca del gesto se cambia por un óvalo negro pequeño en su sitio; ojos y cejas no cambian
  function talkMouth(M, H, k) { if (!M || k < .03) return { M, H }; const b = bb(M), w = b[2] - b[0], xm = (b[0] + b[2]) / 2, ym = (b[1] + b[3]) / 2 - .05 * w;
    const W = Math.min(175, Math.max(95, .46 * w)), rx = W / 2 * (1 - .12 * k), ry = W / 2 * (.22 + .8 * k), O = [];
    for (let i = 0; i < 56; i++) { const q = i / 56 * 2 * Math.PI; O.push([xm + rx * Math.cos(q), ym + ry * Math.sin(q)]); }
    return { M: O, H: [] }; }
  function path2(f0, f1, u0, talk) { const { P, H } = parts(f0, f1, u0); const tm = talkMouth(P.mouth, H, talk || 0); P.mouth = tm.M;
    let out = ''; for (const r of ['mouth', 'eyeL', 'eyeR', 'browL', 'browR']) if (P[r]) out += path(P[r]); tm.H.forEach(h => out += path(h)); return out; }
  // caras con más piezas (ojos saltones: aro + pupila + brillo, gota de sudor…): al hablar se deja todo igual y solo se cambia la boca
  const upper = f => CARAS_CALCO[f].split(/(?=M)/).map(parse).filter(P => P.length > 2 && cen(P)[1] <= 880);
  const simple = f => upper(f).length === 4;
  function talkOnly(f, talk) { const S = CARAS_CALCO[f].split(/(?=M)/), up = [], low = []; S.forEach(q => { const P = parse(q); if (P.length > 2 && cen(P)[1] > 880) low.push(P); else up.push(q); });
    const mo = low.sort((a, b) => Math.abs(area(b)) - Math.abs(area(a)))[0]; const tm = talkMouth(mo && resample(mo), [], talk || 0);
    return up.join('') + (tm.M ? path(tm.M) : ''); }
  return { path: (f0, f1, u0, talk) => simple(f1) && simple(f0) ? path2(f0, f1, u0, talk) : talkOnly(f1, talk), roles, simple };
})();
(function () { const prev = faceT; faceT = function (f, o, id) {
  const nsub = k => (CARAS_CALCO[k].match(/M/g) || []).length;   // (07-12) solo se mezclan caras con las mismas piezas: si no, sale un ojo a medias (rabia→sorpresa con ojos saltones)
  const mo = o && o.faceFrom && o.faceFrom !== f && CARAS_CALCO[o.faceFrom] && CARAS_CALCO[f] && o.faceU < 1 && nsub(o.faceFrom) === nsub(f) && MORPH.simple(f) && MORPH.simple(o.faceFrom), tk = (o && o.talk) || 0;
  if (CARAS_CALCO[f] && (mo || tk > .03)) { CARAS_CALCO.__m = MORPH.path(mo ? o.faceFrom : f, f, mo ? o.faceU : 1, tk); CARAS_CALCO.__mf = f; return prev('__m', o, id); }
  return prev(f, o, id); }; })();
