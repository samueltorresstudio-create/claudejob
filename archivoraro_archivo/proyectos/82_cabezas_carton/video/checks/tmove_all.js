// Mide el mayor tramo en que cada personaje visible está QUIETO (sin cambio de cuerpo: pose, pies, cabeza, inclinación, mirada, giro, piernas)
const { chromium } = require('playwright'); const D = __dirname;
(async () => { const b = await chromium.launch(); const q = await b.newPage();
  await q.goto('file://' + D + '/comp82.html');
  for (const f of ['/tmp/claude-0/-home-user-claudejob/8cea376d-f800-5b44-9806-5327cac5d35c/scratchpad/v82/voice82.js', D + '/sc82.js']) await q.addScriptTag({ path: f });
  const r = await q.evaluate(() => { SC82.build();
    const sig = c => { const o = []; const add = (v, k = 1) => { if (v == null) return; if (typeof v === 'number') o.push(v * k); else if (Array.isArray(v)) v.forEach(x => add(x, k)); else if (typeof v === 'object') for (const kk of Object.keys(v).sort()) add(v[kk], k); };
      add(c.foot, 300); add(c.pose); add(c.head); add(c.lean); add(c.look); add(c.rot); add(c.legIK); add(c.talk, 50); return o; };
    const st = {}, res = {}; const dt = 1 / 30;
    for (let f = 0; f < 69.3 * 30; f++) { const t = f * dt; const s = SC82.shotAt(t); let C; try { C = SC82.idle(s.chars(t, s), t); if (s.carry && t < s.carry) { /* carry: lo mismo que el plano anterior */ } } catch (e) { continue; }
      C = C.filter(c => c && c.who && c.id);
      const seen = new Set();
      for (const c of C) { seen.add(c.id); const v = sig(c), p = st[c.id];
        if (!p || t - p.last > 2 * dt) { st[c.id] = { v, t0: t, last: t }; continue; }
        let d = 0; for (let i = 0; i < Math.min(v.length, p.v.length); i++) d = Math.max(d, Math.abs(v[i] - p.v[i])); if (v.length !== p.v.length) d = 99;
        if (d > 0.35) { const len = p.last - p.t0; if (len > 1) (res[c.id] = res[c.id] || []).push([len, p.t0, p.last]); st[c.id] = { v, t0: t, last: t }; } else { p.last = t; p.v = v; }
      } }
    for (const k in st) { const p = st[k], len = p.last - p.t0; if (len > 1) (res[k] = res[k] || []).push([len, p.t0, p.last]); }
    return res; });
  for (const k in r) for (const x of r[k]) console.log(k, x[0].toFixed(2), 's', x[1].toFixed(2) + '–' + x[2].toFixed(2));
  await b.close(); })();
