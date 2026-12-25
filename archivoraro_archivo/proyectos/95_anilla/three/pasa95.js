// pasa95.js — node pasa95.js crudo.json salida.json [t1,t2,…]  → miradas, inercia, golpes, suciedad y codos (personajes_v2). Con tiempos, deja solo esos fotogramas (con nombre).
const fs = require('fs'), { golpes, ensucia, miradas, codos, tapados } = require('./actuar_v5.js'), { vivir } = require('./mov_v2.js');
const { F, EV } = JSON.parse(fs.readFileSync(process.argv[2])), R = JSON.parse(fs.readFileSync(__dirname + '/reparto95.json'));
const ids = {}; F.forEach(f => f.chars.forEach(c => (ids[c.who] = ids[c.who] || new Set()).add(c.id))); const todos = L => L.flatMap(e => [...(ids[e.quien] || [])].map(q => ({ ...e, quien: q })));
miradas(F, [], 30, R); vivir(F, 30); golpes(F, todos(EV.golpes)); ensucia(F, todos(EV.sucio)); codos(F);
// el hilo que cuelga de la granada acaba donde está de verdad la mano (después de la inercia)
for (const f of F) for (const h of f.hilo || []) if (h.mano) { const c = f.chars.find(x => x.who === h.mano); if (!c) continue; const d = c.pose.R.d, k = 1.55 / 1700, X = (888 + d[0] - 595) * k, Y = (2100 - 1084 - d[1]) * k - .40, a = (c.lean || 0) * Math.PI / 180;
  h.pts[h.pts.length - 1] = [c.foot[0] + X * Math.cos(a) + Y * Math.sin(a) - .02, c.foot[1] + .40 + Y * Math.cos(a) - X * Math.sin(a) + .10, -9.2]; }
if (process.argv[4]) { const L = process.argv[4].split(',').map(Number); fs.writeFileSync(process.argv[3], JSON.stringify(L.map(t => Object.assign({}, F[Math.min(F.length - 1, Math.round(t * 30))], { name: 't' + t.toFixed(3).padStart(6, '0') })))); }
else { fs.writeFileSync(process.argv[3], JSON.stringify(F)); console.log(F.length + ' fotogramas'); console.log(tapados(F, R).join('\n') || 'nadie tapado'); }
