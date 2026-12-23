// render90.js — pinta los fotogramas del 90 (fondo scene90 + muñecos comp90 + efectos fx90).
//   WS=taller FR=lista.json OUTD=carpeta node render90.js [procesos=4]   · cada estado: idx (número de fotograma) o name (foto suelta)
// Cada fotograma guarda la huella de su estado (.h): si no ha cambiado, no se repinta.  SOLO=k/n lo usa por dentro.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), cr = require('crypto'); const { spawn } = require('child_process');
const D = process.env.WS || process.cwd(), OUT = path.join(D, process.env.OUTD || 'frames'); fs.mkdirSync(OUT, { recursive: true });
const S = JSON.parse(fs.readFileSync(path.join(D, process.env.FR || 'frames.json'), 'utf8')).map((s, i) => [s.name || 'f_' + String(s.idx ?? i).padStart(6, '0'), s]);
const md5 = s => cr.createHash('md5').update(JSON.stringify(s) + (process.env.VER || '')).digest('hex');
const hecho = ([n, s]) => { const f = path.join(OUT, n); return fs.existsSync(f + '.jpg') && fs.existsSync(f + '.h') && fs.readFileSync(f + '.h', 'utf8') === md5(s); };
async function worker(list) {
  list = list.filter(x => !hecho(x)); const resto = list.slice(+(process.env.TANDA || 120)); list = list.slice(0, +(process.env.TANDA || 120)); if (!list.length) return;   // por tandas: el navegador se reinicia para no comerse la memoria
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', e => console.log('ERROR fondo', e.message)); p.on('console', m => { if (m.type() === 'error' && !/ERR_FILE/.test(m.text())) console.log('fondo:', m.text().slice(0, 300)); });
  await p.goto('file://' + D + '/page_q.html?s=scene90'); await p.waitForFunction(() => window.DONE, null, { timeout: 300000 });
  const q = await b.newPage({ viewport: { width: 1080, height: 1920 } }); q.on('pageerror', e => console.log('ERROR comp', e.message)); q.on('console', m => { if (m.type() === 'error' && !/ERR_FILE/.test(m.text())) console.log('comp:', m.text().slice(0, 300)); });
  await q.goto('file://' + D + '/comp90.html');
  for (const it of list) { if (hecho(it)) continue; const [n, s] = it, f = path.join(OUT, n + '.jpg'), h = md5(s), t0 = Date.now();
    const d = await p.evaluate(s => { const r = window.SHOT(Object.assign({}, s, { chars: [], depth: !!((s.chars && s.chars.length) || (s.fx && s.fx.length)) }));
      r.ch = (s.chars || []).map((c, k) => { const o = Object.assign({}, c, { id: c.id || 'p' + k }); const g = window.PT(c.foot); o.foot = c.foot.length === 2 ? [g[0], g[1] + (c.dy || 0) + (c.air || 0), g[2]] : c.foot.length === 3 ? g : [g[0], g[1] + (c.air || 0), g[2]]; if (c.reach) { o.reach = {}; for (const k of ['L', 'R']) if (c.reach[k]) o.reach[k] = window.PT(c.reach[k]); } return o; });
      r.fx = (s.fx || []).map(e => { const o = Object.assign({}, e); for (const k of ['p', 'p0', 'p1', 'p2', 'a3', 'b3']) if (o[k] && !Array.isArray(o[k])) o[k] = window.PT(o[k]); return o; }); return r; }, s);
    await q.evaluate(async ([img, cam, chars, depth, sun, fx]) => { await DRAW2(cam, chars, img, depth, sun); FX(cam, fx || []); }, [d.img, d.cam, d.ch, d.depth, d.sun, d.fx]);
    await q.screenshot({ path: f + '.tmp.jpg', type: 'jpeg', quality: +(process.env.Q || 93) }); fs.renameSync(f + '.tmp.jpg', f); fs.writeFileSync(path.join(OUT, n + '.h'), h);
    if (process.env.TIEMPO) console.log(n, Date.now() - t0, 'ms');
    if (process.env.FLOTA && d.ch.length) { const fc = await q.evaluate(([cam, chars]) => window.FLOATCHK(cam, chars), [d.cam, d.ch]); const bad = fc.filter(r => !r.fuera && !r.air && r.dz > .45); if (bad.length) console.log('  FLOTA?', n, JSON.stringify(bad)); } }
  await b.close(); if (resto.length) return worker(resto);
}
(async () => {
  if (process.env.SOLO) { const [k, n] = process.env.SOLO.split('/').map(Number); for (let a = 0; a < 4; a++) { try { await worker(S.filter((_, i) => i % n === k)); return; } catch (e) { console.log(`proceso ${k} reintenta: ${e.message.slice(0, 200)}`); } } return; }
  const N = Math.min(+(process.argv[2] || 4), S.length); await Promise.all([...Array(N).keys()].map(k => new Promise(r => spawn(process.execPath, [__filename], { stdio: 'inherit', env: Object.assign({}, process.env, { SOLO: k + '/' + N }) }).on('exit', r))));
  const n = S.filter(hecho).length; console.log(n === S.length ? `TODO_OK ${n}` : `FALTAN ${S.length - n} de ${S.length}`);
})();
