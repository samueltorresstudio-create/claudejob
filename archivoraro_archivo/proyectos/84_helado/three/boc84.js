// node boc84.js <carpeta_trabajo> [claves] → boc84/bg_*.jpg + boc84/c_*.png  (fondo 3D + personajes + efectos)
// La carpeta de trabajo necesita node_modules/three, page_q.html y glb84.js (ver preparar_84.sh).
const { chromium } = require('playwright'); const fs = require('fs'); const D = __dirname, W = process.argv[2];
const src = fs.readFileSync(D + '/boc84_def.js', 'utf8'); const GROUND = +(process.env.SUELO || 2.2);
(async () => {
  const DEF = eval(src.replace(/^const /gm, 'var ') + ';BOC'), BOCS = DEF; const only = process.argv[3] ? process.argv[3].split(',') : Object.keys(BOCS);
  fs.mkdirSync(W + '/boc84', { recursive: true });
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', e => console.log('PAGE ERROR', e.message));
  const MF = W + '/boc84/meta.json', meta = fs.existsSync(MF) ? JSON.parse(fs.readFileSync(MF, 'utf8')) : {};   // SOLO2D=1 reutiliza los fondos ya hechos
  if (!process.env.SOLO2D) { await p.goto('file://' + W + '/page_q.html?s=scene84'); await p.waitForFunction(() => window.DONE, null, { timeout: 600000 }); }
  for (const k of process.env.SOLO2D ? [] : only) { const s = Object.assign({ t: 2 }, BOCS[k].cam, BOCS[k].scene || {}); const d = await p.evaluate(s => window.SHOT(s), s); fs.writeFileSync(`${W}/boc84/bg_${k}.jpg`, Buffer.from(d.img.split(',')[1], 'base64')); meta[k] = d.cam; }
  fs.writeFileSync(MF, JSON.stringify(meta)); await p.close();
  const q = await b.newPage({ viewport: { width: 1080, height: 1920 } }); q.on('pageerror', e => console.log('PAGE ERROR', e.message)); q.on('console', m => { if (m.type() === 'error' && !/ERR_FILE/.test(m.text())) console.log(m.text()); });
  fs.copyFileSync(D + '/comp84.html', W + '/comp84.html'); for (const f of ['chars84.js', 'fx84.js']) fs.copyFileSync(D + '/' + f, W + '/' + f);
  await q.goto('file://' + W + '/comp84.html'); await q.addScriptTag({ content: src.replace(/^const /gm, 'var ') }); await q.addScriptTag({ path: W + '/fx84.js' });
  for (const k of only) { await q.evaluate(([k, m, g]) => FX84.shot(k, m, g), [k, meta, GROUND]); await q.waitForTimeout(200); await q.screenshot({ path: `${W}/boc84/c_${k}.png` }); console.log(k); }
  await b.close();
})();
