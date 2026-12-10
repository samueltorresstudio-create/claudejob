const { chromium } = require('playwright'); const D = __dirname;
(async () => { const b = await chromium.launch(); const q = await b.newPage(); q.on('pageerror', e => console.log('ERR', e.message));
  await q.goto('file://' + D + '/comp82.html');
  for (const f of ['/tmp/claude-0/-home-user-claudejob/8cea376d-f800-5b44-9806-5327cac5d35c/scratchpad/v82/voice82.js', D + '/sc82.js']) await q.addScriptTag({ path: f });
  const r = await q.evaluate(() => { SC82.build(); const ev = []; let prev = {};
    for (let f = 0; f < 2079; f++) { const m = SC82.facesAt(f / 30); for (const k in m) if (prev[k] && prev[k] !== m[k]) ev.push([k, prev[k], m[k], +(f / 30).toFixed(2)]); prev = m; }
    // prueba del morph
    let bad = 0; for (const e of ev) for (const u of [.25, .5, .75]) { try { const p = MORPH.path(e[1], e[2], u); if (!p || p.includes('NaN')) bad++; } catch (x) { bad++; } }
    return { n: ev.length, bad, ev: ev.slice(0, 400) }; });
  console.log('cambios', r.n, 'malos', r.bad); const pairs = {}; r.ev.forEach(e => { const k = e[1] + '>' + e[2]; pairs[k] = (pairs[k] || 0) + 1; }); console.log(pairs);
  console.log(r.ev.slice(0, 40).map(e => e.join(' ')).join(' | ')); await b.close(); })();
