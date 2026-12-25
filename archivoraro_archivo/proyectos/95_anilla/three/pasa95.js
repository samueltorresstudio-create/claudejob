// pasa95.js — node pasa95.js crudo.json salida.json [t1,t2,…]  → miradas, inercia, golpes, suciedad y codos (personajes_v2). Con tiempos, deja solo esos fotogramas (con nombre).
const fs = require('fs'), { golpes, ensucia, miradas, codos, tapados } = require('./actuar_v5.js'), { vivir } = require('./mov_v2.js');
const { F, EV } = JSON.parse(fs.readFileSync(process.argv[2])), R = JSON.parse(fs.readFileSync(__dirname + '/reparto95.json'));
const ids = {}; F.forEach(f => f.chars.forEach(c => (ids[c.who] = ids[c.who] || new Set()).add(c.id))); const todos = L => L.flatMap(e => [...(ids[e.quien] || [])].map(q => ({ ...e, quien: q })));
miradas(F, [], 30, R); vivir(F, 30); golpes(F, todos(EV.golpes)); ensucia(F, todos(EV.sucio)); codos(F);
// el hilo que cuelga de la granada acaba donde está de verdad la mano (después de la inercia)
for (const f of F) for (const h of f.hilo || []) if (h.mano) { const c = f.chars.find(x => x.who === h.mano); if (!c) continue; const d = c.pose.R.d, k = 1.55 / 1700, X = (888 + d[0] - 595) * k, Y = (2100 - 1084 - d[1]) * k - .40, a = (c.lean || 0) * Math.PI / 180;
  h.pts[h.pts.length - 1] = [c.foot[0] + X * Math.cos(a) + Y * Math.sin(a) - .02, c.foot[1] + .40 + Y * Math.cos(a) - X * Math.sin(a) + .10, -9.2]; }
// la anilla del final: se coloca en la mano REAL del pescador (después de la inercia). eje = el del antebrazo; la mitad cercana pasa por delante de la bola y la otra por detrás (zMano, en comp95.html)
for (const f of F) for (const e of f.obj3 || []) if (e.enc) { const q = e.enc, c = f.chars.find(x => x.who === 'pz'), k = 1.20 / 1700, D = c.pose.R.d, X = (888 + D[0] - 595) * k, Y = (2100 - 1184 - D[1]) * k - .40, a = (c.lean || 0) * Math.PI / 180;
  const M = [c.foot[0] + X * Math.cos(a) + Y * Math.sin(a), c.foot[1] + .40 + Y * Math.cos(a) - X * Math.sin(a), c.foot[2]], r5 = v => Math.round(v * 1e5) / 1e5; c.zMano = [r5(M[0]), r5(M[1]), r5(M[2]), .30, .004];
  const th = 38 * Math.PI / 180, b = q.b * Math.PI / 180, g = q.f * Math.PI / 180, n = [Math.cos(th) * Math.cos(b), Math.sin(th) * Math.cos(b), Math.sin(b)], u0 = [-Math.sin(th), Math.cos(th), 0], cr = (p, s) => [p[1] * s[2] - p[2] * s[1], p[2] * s[0] - p[0] * s[2], p[0] * s[1] - p[1] * s[0]], w0 = cr(n, u0);
  const u = u0.map((v, i) => v * Math.cos(g) + w0[i] * Math.sin(g)), x = cr(u, n);      // ejes locales: x, y = pasador, z = eje del aro
  e.r = [Math.atan2(-n[1], n[2]), Math.asin(Math.max(-1, Math.min(1, n[0]))), Math.atan2(-u[0], x[0])].map(r5);
  const fin = [M[0] + Math.cos(th) * q.d, M[1] + Math.sin(th) * q.d, M[2] + .004].map((v, i) => v + .028 * e.s * u[i]), A = q.A; e.p = fin.map((v, i) => r5(A[i] + (v - A[i]) * q.u + (i === 1 ? 4 * q.h * q.u * (1 - q.u) : 0))); delete e.enc;
  for (const h of f.hilo || []) { h.pts[h.pts.length - 1] = e.p.map((v, i) => r5(v - .028 * e.s * u[i])); h.pts[0] = [M[0], M[1], M[2] + .02].map(r5); h.pts[1] = h.pts[0].map((v, i) => r5((v + h.pts[2][i]) / 2)); } }
if (process.argv[4]) { const L = process.argv[4].split(',').map(Number); fs.writeFileSync(process.argv[3], JSON.stringify(L.map(t => Object.assign({}, F[Math.min(F.length - 1, Math.round(t * 30))], { name: 't' + t.toFixed(3).padStart(6, '0') })))); }
else { fs.writeFileSync(process.argv[3], JSON.stringify(F)); console.log(F.length + ' fotogramas'); console.log(tapados(F, R).join('\n') || 'nadie tapado'); }
