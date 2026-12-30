// auditoría v2 (PLAN_v3): cabeza entera dentro, manos dentro, cara fuera de la banda del subtítulo, cámara ≤1 s quieta. node check2.js [escena]
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs');
(async () => { const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  pg.on('pageerror', e => console.error('PAGE ERROR', e.message));
  await pg.goto('file://' + path.join(__dirname, 'index.html'), { timeout: 600000 }); await pg.evaluate(async () => { await document.fonts.ready; await window.READY; });
  const only = process.argv[2] || '';
  const res = await pg.evaluate(only => { const out = {}, W = W2; W.render = () => {}; const cams = []; const sc0 = W.setCam; W.setCam = (p, l, f, fo, ap) => { cams.push([p.x, p.y, p.z, l.x, l.y, l.z, f]); return sc0(p, l, f, fo, ap); };
    for (const [sc, I] of Object.entries(window.__SCENES)) { if (only && sc !== only) continue; const rows = [];
      for (let tt = 0.05; tt < I.sDur - .02; tt += .1) { window.__PJ2 = []; cams.length = 0; window.__T = I.sStart + tt; let err = null; try { S[sc](tt, I.sDur, I.B); } catch (e) { err = e.message; } rows.push({ t: +tt.toFixed(2), cam: cams[cams.length - 1], pj: window.__PJ2, err }); }
      out[sc] = { dur: I.sDur, rows }; } return out; }, only);
  fs.writeFileSync('check2.json', JSON.stringify(res));
  const bad = []; for (const [sc, I] of Object.entries(res)) { const cr = new Set(), st = []; const R = I.rows;
    R.forEach(r => { if (r.err) cr.add('ERR ' + r.err); (r.pj || []).forEach(q => { if (q.crowd) return; const [x, y, rr] = q.head; if (x - rr * .8 < 0 || x + rr * .8 > 1080) cr.add(q.fn + ' cabeza lado t' + r.t); if (y - rr < 20) cr.add(q.fn + ' cabeza arriba t' + r.t); if (y > 1250 && y < 1480 && q.fn !== 'vaca2d') cr.add(q.fn + ' cara en subtítulo t' + r.t);
      q.hands.forEach(([hx, hy]) => { if (hx < 0 || hx > 1080 || hy < 0 || hy > 1920) cr.add(q.fn + ' mano fuera t' + r.t); }); }); });
    for (let i = 0; i + 10 < R.length; i++) { const a = R[i].cam, b = R[i + 10].cam; if (!a || !b) continue; const mv = Math.max(Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]), Math.hypot(a[3] - b[3], a[4] - b[4], a[5] - b[5])); if (mv < .2 && Math.abs(a[6] - b[6]) < 1.7) st.push(R[i].t); }
    const arr = [...cr]; const summ = {}; arr.forEach(m => { const k = m.replace(/ t[\d.]+$/, ''); summ[k] = (summ[k] || 0) + 1; });
    console.log(sc.padEnd(4), I.dur.toFixed(1) + 's', 'quieta>1s:', st.length ? st[0] + '…(' + st.length + ')' : '—', '|', Object.entries(summ).map(([k, v]) => k + ' ×' + v).join('; ') || 'OK'); }
  await br.close(); })();
