// actua99.js — pasa los fotogramas por la actuación: miradas → vivir → golpes → contacto de las manos → cuerpo entero (cuerpo_v1) → codos. Entra por stdin {F, miradas, golpes, saltos}, sale por stdout la lista final. node actua99.js reparto99.json
const { miradas, golpes, codos, tapados } = require('./actuar_v5.js'), { vivir } = require('./mov_v2.js'), { cuerpo } = require('./cuerpo_v1.js'), fs = require('fs');
const R = JSON.parse(fs.readFileSync(process.argv[2])), I = JSON.parse(fs.readFileSync(0)), F = I.F, FPS = 30;
const SHY = {"dz": [634, 644], "gt": [864, 874], "tb": [869, 879], "ta": [774, 784], "ag": [794, 804], "aq": [794, 804], "yd": [824, 834], "yq": [824, 834], "oz": [754, 764], "cz": [834, 844]}, HH = {"dz": 1.44, "gt": 1.42, "tb": 1.42, "ta": 1.42, "ag": 1.46, "aq": 1.46, "yd": 1.4, "yq": 1.4, "oz": 1.36, "cz": 1.42};
const G = Math.PI / 180, gira = (x, y, cx, cy, a) => { const c = Math.cos(a * G), s = Math.sin(a * G); return [cx + (x - cx) * c - (y - cy) * s, cy + (x - cx) * s + (y - cy) * c]; };
// quien lleva fusil (arma): pose de relleno para que mirada, inercia y parpadeo también le lleguen
F.forEach(f => f.chars.forEach(c => { c.pose = { L: { ...c.pose.L, d: [...c.pose.L.d] }, R: { ...c.pose.R, d: [...c.pose.R.d] } }; if (c.toca) for (const k of ['L', 'R']) if (c.toca[k]) c.fijo2 = 1; }));
const camara = f => { const [px, py, pz] = f.p, z = f.p.map((v, i) => v - f.l[i]), n = Math.hypot(...z), Z = z.map(v => v / n), h = Math.hypot(Z[2], Z[0]), X = [Z[2] / h, 0, -Z[0] / h], Y = [Z[1] * X[2] - Z[2] * X[1], Z[2] * X[0] - Z[0] * X[2], Z[0] * X[1] - Z[1] * X[0]], k = 960 / Math.tan(f.fov * Math.PI / 360);
  return (x, y, w) => { const d = [x - px, y - py, w - pz], q = -(d[0] * Z[0] + d[1] * Z[1] + d[2] * Z[2]); return [540 + (d[0] * X[0] + d[1] * X[1] + d[2] * X[2]) * k / q, 960 - (d[0] * Y[0] + d[1] * Y[1] + d[2] * Y[2]) * k / q, q]; }; };
const placa = (pr, c) => { const a = pr(...c.foot), b = pr(c.foot[0], c.foot[1] + 1, c.foot[2]); return { a: a[2] > .05 ? a : [0, 0, 0], S: Math.hypot(b[0] - a[0], b[1] - a[1]) * HH[c.who] / 1700 }; };
const cortes = [0, ...I.saltos.map(t => Math.ceil(t * FPS - 1e-6)), F.length];
for (let i = 0; i + 1 < cortes.length; i++) { const a = cortes[i], b = cortes[i + 1], T = F.slice(a, b), t0 = a / FPS;
  miradas(T, I.miradas.map(e => ({ ...e, t: e.t - t0 })), FPS, R); vivir(T, FPS); golpes(T, I.golpes.map(e => ({ ...e, t: e.t - t0 })), FPS); }
const UL = {};   // última postura buena de cada mano (si el personaje queda detrás de la cámara en un viaje, se queda como estaba)
F.forEach(f => { const pr = camara(f); for (const c of f.chars) { if (!c.toca) continue; const { a, S } = placa(pr, c), sh = SHY[c.who], piv = sh[0] + 745;
    for (const k of ['L', 'R']) for (const q of c.toca[k] && c.toca[k].m ? c.toca[k].m : [c.toca[k]]) { if (!q) continue; let sx, sy, w; const id = (c.id || c.who) + k; let mal = a[2] < .7; if (Array.isArray(q)) { const p = pr(q[0], q[1], q[2]); if (p[2] < .7) mal = 1; sx = p[0]; sy = p[1]; w = q[3] ?? 1; }
      else { const o = f.chars.find(z => (z.id || z.who) === q.de); if (!o) continue; const h = o.head || [0, 0, 0], O = placa(pr, o); const of = 1260 - SHY[o.who][0]; let p = gira(q.h[0], q.h[1] - of, 590, 1130 - of, h[2]); p = [p[0] + h[0], p[1] + h[1]]; p = gira(p[0], p[1], 595, SHY[o.who][0] + 745, o.lean || 0); sx = O.a[0] + (p[0] - 595) * O.S; sy = O.a[1] + (p[1] - 2100) * O.S; w = q.w ?? 1; }
      if (!(w > 0)) continue; if (mal) { if (UL[id]) c.pose[k].d = [...UL[id]]; continue; } const HP = (c.legIK && c.legIK.hip) || [0, 0], SQ = c.squash || 0; let P = [595 + (sx - a[0]) / S / (1 + SQ * .6) - HP[0], 2100 + (sy - a[1]) / S / (1 - SQ) - HP[1]]; P = gira(P[0], P[1], 595, piv, -(c.lean || 0)); const d = k === 'L' ? [305 - P[0], P[1] - sh[0]] : [P[0] - 888, P[1] - sh[1]], e = c.pose[k].d; c.pose[k].d = [+(e[0] + (d[0] - e[0]) * w).toFixed(1), +(e[1] + (d[1] - e[1]) * w).toFixed(1)]; if (w > .5) { if (!(c.tras && c.tras[k])) c.pose[k].front = 1; (c.sujeta = c.sujeta || {})[k] = 1; } UL[id] = [...c.pose[k].d]; } delete c.toca; delete c.tras; delete c.fijo2; } });
// parpadeos a propósito (pest: segundos)
F.forEach((f, n) => { const t = n / FPS; for (const c of f.chars) { if (c.pest && !c.cara) for (const p of c.pest) if (t >= p && t < p + .13) c.cara = { de: c.face, u: .5, solo: 1 }; delete c.pest; if (c.arma) c.fijo = true; } });
for (let i = 0; i + 1 < cortes.length; i++) cuerpo(F.slice(cortes[i], cortes[i + 1]), FPS);
for (let i = 0; i + 1 < cortes.length; i++) codos(F.slice(cortes[i], cortes[i + 1]), FPS);
const A = tapados(F, R); if (A.length) process.stderr.write('TAPADOS:\n' + A.join('\n') + '\n');
// media vuelta: el cuerpo se estrecha, pero nunca queda fino como un papel
F.forEach(f => f.chars.forEach(c => { if (c.sx !== undefined && !c.rot && c.sx < .97) c.sx = +(.58 + .42 * Math.abs(c.sx)).toFixed(4); }));
process.stdout.write(JSON.stringify(F));
