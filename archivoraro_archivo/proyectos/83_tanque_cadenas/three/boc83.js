// boc83.js — render de planos sueltos del 83. node boc83.js shots.json outdir
// Copiar antes al espacio de trabajo: scene83.js, crab83.glb, crab83_info.json, campo83.glb (ver sync83.sh)
const { chromium } = require('playwright'); const fs = require('fs'); const D = __dirname;
(async () => {
  const shots = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')); const out = process.argv[3]; fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('console', m => { if (m.type() === 'error' || /PAGE ERROR/.test(m.text())) console.log('CONSOLE', m.text()); }); p.on('pageerror', e => console.log('PAGE ERROR', e.message));
  await p.goto('file://' + D + '/page_q.html?s=scene83'); await p.waitForFunction(() => window.DONE, null, { timeout: 900000 });
  for (const s of shots) { const t0 = Date.now(); const d = await p.evaluate(s => window.SHOT(s), s);
    fs.writeFileSync(`${out}/${s.name}.jpg`, Buffer.from(d.img.split(',')[1], 'base64')); console.log(s.name, 'tx', d.tx.toFixed(2), ((Date.now() - t0) / 1000).toFixed(1) + 's'); }
  await b.close();
})();
