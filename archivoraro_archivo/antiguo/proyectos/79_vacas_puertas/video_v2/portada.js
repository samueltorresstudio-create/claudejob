// node portada.js t1,t2,… → portada/c_<t>.png (fotograma limpio, sin subtítulos)
let chromium; try { ({ chromium } = require('/opt/node-tools/node_modules/playwright')); } catch (e) { ({ chromium } = require('playwright')); }
const path = require('path'), fs = require('fs');
(async () => { const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  await pg.goto('file://' + path.join(__dirname, 'index.html'), { timeout: 600000 }); await pg.evaluate(async () => { await document.fonts.ready; await window.READY; });
  fs.mkdirSync(path.join(__dirname, 'portada'), { recursive: true });
  for (const t of process.argv[2].split(',').map(Number)) { await pg.evaluate(t => { window.render(t); document.getElementById('cap').style.display = 'none'; }, t);
    await pg.screenshot({ path: path.join(__dirname, 'portada', `c_${t.toFixed(2)}.png`), timeout: 300000 }); }
  await br.close(); })();
