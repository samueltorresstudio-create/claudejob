// bg.js — solo el decorado 3D (sin personajes): node bg.js estados.json carpeta
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const S = JSON.parse(fs.readFileSync(process.argv[2])); const out = process.argv[3]; fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', e => console.log('ERR', e.message)); p.on('console', m => console.log(m.type(), m.text().slice(0, 900)));
  let t0 = Date.now(); await p.goto('file://' + process.cwd() + '/page_q.html?s=scene87'); await p.waitForFunction(() => window.DONE, null, { timeout: 240000 }); console.log('carga', Date.now() - t0);
  for (const [i, s] of S.entries()) { t0 = Date.now(); const d = await p.evaluate(s => window.SHOT(s), s); fs.writeFileSync(`${out}/${String(i).padStart(2, '0')}.jpg`, Buffer.from(d.img.split(',')[1], 'base64')); console.log(i, Date.now() - t0, 'ms'); }
  await b.close(); })();
