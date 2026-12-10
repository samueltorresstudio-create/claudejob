const { chromium } = require('playwright'); const D = __dirname;
(async () => { const b = await chromium.launch(); const q = await b.newPage();
  await q.goto('file://' + D + '/comp82.html');
  for (const f of ['/tmp/claude-0/-home-user-claudejob/8cea376d-f800-5b44-9806-5327cac5d35c/scratchpad/v82/voice82.js', D + '/sc82.js']) await q.addScriptTag({ path: f });
  const r = await q.evaluate(() => { SC82.build(); const out = []; const st = {};
    for (let t = 0; t < 69.3; t += 0.1) { const s = SC82.shotAt(t); let C; try { C = s.chars(t, s).map(ch => SC82.varyFace(ch, t)); } catch (e) { continue; }
      for (const ch of C) { if (!ch || !ch.face) continue; const k = ch.id || ch.who; const tk = (ch.talk || 0) > 0.05;
        const cur = st[k]; if (!cur || cur.f !== ch.face || t - cur.last > .25) { if (cur && cur.last - cur.t0 > 2.05) out.push([k, cur.f, +cur.t0.toFixed(1), +cur.last.toFixed(1)]); st[k] = { f: ch.face, t0: t, last: t }; } else cur.last = t; } }
    for (const k in st) if (st[k].last - st[k].t0 > 2.05) out.push([k, st[k].f, +st[k].t0.toFixed(1), +st[k].last.toFixed(1)]);
    return out; });
  console.log(r.map(x => x.join(' ')).join('\n')); await b.close(); })();
