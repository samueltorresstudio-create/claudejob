// uso: node shot_m.js 'VAR=json@t1,t2' 'VAR2=json@t3' ...  → preview/q_t.png (una sola carga de página)
const { chromium } = require('/opt/node-tools/node_modules/playwright'); const path = require('path');
const dir = __dirname;
(async () => { const b = await chromium.launch(); const page = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  page.on('pageerror', e => console.error('PAGE ERROR', e.message));
  await page.goto('file://' + path.join(dir, 'index.html'), { timeout: 900000 }); await page.evaluate(async () => { await document.fonts.ready; if (window.READY) await window.READY; });
  for (const arg of process.argv.slice(2)) { const [vj, ts] = arg.split('@'); const i = vj.indexOf('='); await page.evaluate(([vn, j]) => { window[vn] = JSON.parse(j); }, [vj.slice(0, i), vj.slice(i + 1)]);
    for (const t of ts.split(',').map(Number)) { await page.evaluate(t => window.render(t), t); await page.screenshot({ path: path.join(dir, 'preview', `q_${t.toFixed(2)}.png`) }); } }
  await b.close(); })();
