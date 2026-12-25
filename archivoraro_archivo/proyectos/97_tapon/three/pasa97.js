// pasa97.js — node pasa97.js crudo.json salida.json [t1,t2,…]  → miradas, inercia, golpes, suciedad y codos (personajes_v2). Con tiempos, deja solo esos fotogramas (con nombre).
const fs = require('fs'), { golpes, ensucia, miradas, codos, tapados } = require('./actuar_v5.js'), { vivir } = require('./mov_v2.js'), { cuerpo } = require('./cuerpo_v1.js'), { contacto, remata } = require('./contacto97.js');
const { F, EV } = JSON.parse(fs.readFileSync(process.argv[2])), R = JSON.parse(fs.readFileSync(__dirname + '/reparto97.json'));
const ids = {}; F.forEach(f => f.chars.forEach(c => (ids[c.who] = ids[c.who] || new Set()).add(c.id))); const todos = L => L.flatMap(e => [...(ids[e.quien] || [])].map(q => ({ ...e, quien: q })));
miradas(F, [], 30, R); vivir(F, 30); golpes(F, todos(EV.golpes)); ensucia(F, todos(EV.sucio)); contacto(F);
{ const C = [0, ...(EV.cortes || []).map(t => Math.round(t * 30)), F.length]; for (let i = 0; i + 1 < C.length; i++) cuerpo(F.slice(C[i], C[i + 1]), 30); } remata(F); codos(F);
if (process.argv[4]) { const L = process.argv[4].split(',').map(Number); fs.writeFileSync(process.argv[3], JSON.stringify(L.map(t => Object.assign({}, F[Math.min(F.length - 1, Math.round(t * 30))], { name: 't' + t.toFixed(3).padStart(6, '0') })))); }
else { fs.writeFileSync(process.argv[3], JSON.stringify(F)); console.log(F.length + ' fotogramas'); console.log(tapados(F, R).join('\n') || 'nadie tapado'); }
