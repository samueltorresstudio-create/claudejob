// render111.js — render del 111 por fotogramas. SIEMPRE con PJN y TRAZO (van puestos en la URL). Se lanza DENTRO del taller (o con WS=taller).
//   node render111.js prueba            → 3 fotogramas en prueba/ y el tiempo por fotograma
//   node render111.js full [N]          → todos los fotogramas con N navegadores (2) en frames/; si se corta, se relanza igual y sigue donde iba
//   node render111.js parte N K         → solo la parte K (0…N-1) de N: para repartir entre máquinas o sesiones
//   node render111.js falta             → cuántos faltan
// Variables: FR=fV.json (estados: python3 video111.py frames sub > fV.json) · A=0 B=599 (primer y último fotograma, incluidos) · K / I (reparto dentro del rango, como stills.js) · FORMATO=jpg|png · OUTD=frames · GPU=1 (tarjeta gráfica)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), { spawn } = require('child_process'), md5 = s => require('crypto').createHash('md5').update(s).digest('hex');
const E = process.env, D = E.WS || process.cwd(), mode = process.argv[2] || 'prueba', EXT = E.FORMATO === 'png' ? 'png' : 'jpg', OUT = path.join(D, mode === 'prueba' ? 'prueba' : E.OUTD || 'frames');
const ARGS = E.GPU === '1' ? ['--ignore-gpu-blocklist', '--enable-gpu', '--allow-file-access-from-files'] : ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--allow-file-access-from-files'];
const url = f => 'file:///' + path.join(D, f).replace(/\\/g, '/').replace(/^\/+/, '');
// la huella lleva también el código que dibuja: si cambia un decorado o un personaje, se repinta
const COD_ = md5(['scene111.js','escenario111.js','avion111.js','base111.js','selva111.js','cosas111.js','extra111_b.js','roca111.js','comp111.html','pjn.js','fx111.js','fx110.js','chars111_2d.js','multitud111.js','pinta111.js','objetos111.js','ayudas110.js','acabado110.js','tex110.js'].filter(f => fs.existsSync(path.join(D, f))).map(f => fs.readFileSync(path.join(D, f), 'utf8')).join('\n'));
const S0 = JSON.parse(fs.readFileSync(path.join(D, E.FR || 'fV.json'), 'utf8')).map((s, i) => [s.idx ?? i, s]).filter(([i]) => i >= +(E.A ?? 0) && i <= +(E.B ?? 1e9)).filter((x, j) => j % +(E.K || 1) === +(E.I || 0));
const S = [...S0.filter(([i]) => i % 2 === 0), ...S0.filter(([i]) => i % 2)];      // primero los pares: si el tiempo se acaba, faltan solo impares y se pueden rellenar
const fic = i => path.join(OUT, `f_${String(i).padStart(6, '0')}`), hu = s => md5(JSON.stringify(s))   /* sin el código: con prisa, lo que cambie se repinta a mano */, hecho = ([i, s]) => fs.existsSync(fic(i) + '.' + EXT) && fs.existsSync(fic(i) + '.h') && fs.readFileSync(fic(i) + '.h', 'utf8') === hu(s);
async function pinta(list) {
  list = list.filter(x => !hecho(x)); if (!list.length) return 0; fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch({ args: ARGS }), mal = q => m => /error/i.test(m.type()) && !/ERR_FILE/.test(m.text()) && console.log(q, m.text().slice(0, 200));
  try {
    const V = { viewport: { width: 1080, height: 1920 } }, p = await b.newPage(V), q = await b.newPage(V); p.on('pageerror', e => console.log('FONDO', e.message)); q.on('pageerror', e => console.log('COMP', e.message)); p.on('console', mal('fondo:')); q.on('console', mal('comp:'));
    await p.goto(url('page_q.html') + '?s=scene111&esc=' + (E.ESC || '1')); await p.waitForFunction(() => window.DONE, null, { timeout: 120000 }); await q.goto(url('comp111.html') + '?pjn&trazo');
    if (!await q.evaluate(() => typeof PJNdibuja === 'function' && !!window.TRAZO)) throw new Error('faltan los personajes nuevos (pjn.js): pasa sync.sh');
    const t0 = Date.now();
    for (const [i, s] of list) {
      await Promise.race([require(path.join(D, 'pinta111.js'))(p, q, s), new Promise((_, ko) => setTimeout(() => ko(new Error('fotograma ' + i + ' colgado')), 90000).unref())]);
      const d = await q.evaluate(e => document.getElementById('C').toDataURL('image/' + (e === 'png' ? 'png' : 'jpeg'), .97).split(',')[1], EXT);
      fs.writeFileSync(fic(i) + '.tmp', Buffer.from(d, 'base64')); fs.renameSync(fic(i) + '.tmp', fic(i) + '.' + EXT); fs.writeFileSync(fic(i) + '.h', hu(s));
    }
    return (Date.now() - t0) / 1000 / list.length;
  } finally { await Promise.race([b.close(), new Promise(r => setTimeout(r, 5000))]); }
}
(async () => {
  const falta = () => S.filter(x => !hecho(x)).length;
  if (mode === 'prueba') { const L = [S[0], S[S.length / 3 | 0], S[S.length - 1]]; L.forEach(([i]) => fs.rmSync(fic(i) + '.h', { force: true })); console.log(`PRUEBA_OK · ${(await pinta(L)).toFixed(2)} s por fotograma · total: ${S.length}`); }
  else if (mode === 'falta') console.log(falta());
  else if (mode === 'parte') { const N = +process.argv[3], k = +process.argv[4]; const PEND = E.K === '2' && E.I === '1' ? JSON.parse(fs.readFileSync(path.join(D, E.FR || 'fV.json'), 'utf8')).map((s, i) => [i, s]).filter(([i]) => i % 2 === 0) : [];      // la segunda pasada repasa también los pares que se quedaran sin pintar
    for (let a = 0; a < 15; a++) try { const s = await pinta([...PEND.filter(x => !hecho(x)).filter((x, j) => j % N === k), ...S.filter((x, j) => j % N === k)]); console.log(`parte ${k}: ${s.toFixed(2)} s por fotograma`); break; } catch (e) { console.log(`parte ${k} reintenta: ${e.message}`); } }
  else if (mode === 'full') {
    const N = +(process.argv[3] || 2), t = setInterval(() => console.log(`${S.length - falta()}/${S.length}`), 60000);
    await Promise.all([...Array(N).keys()].map(k => new Promise(r => spawn(process.execPath, [__filename, 'parte', N, k], { stdio: 'inherit', env: E, cwd: D }).on('exit', r)))); clearInterval(t); const n = falta(); console.log(n ? `FALTAN ${n}: vuelve a lanzar lo mismo` : 'FULL_OK');
  }
})();
