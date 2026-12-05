const { chromium } = require('playwright'); const path = require('path');
const cells = JSON.parse(process.argv[3]);
(async () => { const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 2160, height: 1920 } });
  pg.on('pageerror', e => console.error('PAGE ERROR', e.message));
  await pg.goto('file://' + path.join(__dirname, 'posesheet.html')); await pg.evaluate(() => document.fonts.ready);
  await pg.evaluate(c => window.draw(c), cells); await pg.screenshot({ path: path.join(__dirname, process.argv[2]) }); await br.close(); })();
