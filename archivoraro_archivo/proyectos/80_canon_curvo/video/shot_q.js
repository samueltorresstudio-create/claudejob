// uso: node shot01.js 'json D01' t1,t2,...  → preview/q_t.png
const { chromium } = require('/opt/node-tools/node_modules/playwright'); const path = require('path');
const dir = '/home/user/claudejob/archivoraro_archivo/proyectos/80_canon_curvo/video';
(async () => { const b = await chromium.launch(); const page = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  page.on('pageerror', e => console.error('PAGE ERROR', e.message));
  await page.goto('file://' + path.join(dir, 'index.html'), { timeout: 600000 }); await page.evaluate(async () => { await document.fonts.ready; if (window.READY) await window.READY; });
  const [vn, json] = process.argv[2].split('='); await page.evaluate(([vn, j]) => { window[vn] = JSON.parse(j); }, [vn, json]);
  for (const t of process.argv[3].split(',').map(Number)) { await page.evaluate(t => window.render(t), t); await page.screenshot({ path: path.join(dir, 'preview', `q_${t.toFixed(2)}.png`) }); }
  await b.close(); })();
