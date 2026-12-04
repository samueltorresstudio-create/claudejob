// AUDITORÍA AUTOMÁTICA (obligatoria antes de enseñar nada al usuario). Convierte en reglas las correcciones del 79.
//   node auditar.js            → todas las escenas + fotos de cada plano + hoja de contacto
//   node auditar.js p09        → solo esa escena
//   node auditar.js -- nofotos → sin fotos (más rápido)
// Sale con código 1 si queda algún fallo BLOQUEA. Escribe auditoria/informe.txt y auditoria/hoja.jpg.
let chromium; try { ({ chromium } = require('/opt/node-tools/node_modules/playwright')); } catch (e) { ({ chromium } = require('playwright')); }
const path = require('path'), fs = require('fs'), { execFileSync } = require('child_process');
const only = process.argv.slice(2).find(a => /^p\d/.test(a)) || '', noFotos = process.argv.includes('nofotos');
const PLANO_MAX = +(process.env.PLANO_MAX || 4.0);   // las referencias cortan cada ~3,5 s; el 79 aburría con 5–6 s sobre la vaca
(async () => {
  const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  const pageErr = []; pg.on('pageerror', e => { pageErr.push(e.message); console.error('PAGE ERROR', e.message); });
  await pg.goto('file://' + path.join(__dirname, 'index.html'), { timeout: 600000 }); await pg.evaluate(async () => { await document.fonts.ready; await window.READY; });
  const res = await pg.evaluate(only => { const out = {}, W = W2, r0 = W.render; W.render = () => {}; const cams = []; const sc0 = W.setCam;
    W.setCam = (p, l, f, fo, ap) => { const r = sc0(p, l, f, fo, ap), c = W.camera, q = c.position, dv = c.getWorldDirection(new THREE.Vector3()).multiplyScalar(p.distanceTo(l)); cams.push([q.x, q.y, q.z, q.x + dv.x, q.y + dv.y, q.z + dv.z, c.fov]); return r; };   // la cámara REAL (con los movimientos que añade la escena)
    for (const [sc, I] of Object.entries(window.__SCENES)) { if (only && sc !== only) continue; const rows = [];
      for (let tt = 0.05; tt < I.sDur - .02; tt += .1) { window.__PJ2 = []; cams.length = 0; window.__T = I.sStart + tt; let err = null; try { S[sc](tt, I.sDur, I.B); } catch (e) { err = e.message; } rows.push({ t: +tt.toFixed(2), cam: cams[cams.length - 1], pj: window.__PJ2, err }); }
      out[sc] = { start: I.sStart, dur: I.sDur, rows }; } W.render = r0; W.setCam = sc0; return out; }, only);
  fs.mkdirSync(path.join(__dirname, 'auditoria'), { recursive: true });
  const lines = [], planos = []; let bloquea = 0;
  const add = (sc, nivel, msg) => { lines.push(`${nivel.padEnd(7)} ${sc}  ${msg}`); if (nivel === 'BLOQUEA') bloquea++; };
  pageErr.forEach(m => add('—', 'BLOQUEA', 'error de página: ' + m));
  for (const [sc, I] of Object.entries(res)) { const R = I.rows, found = {};
    const hit = (nivel, k, t) => { const m = k.match(/\((?:se ve )?(\d+) %\)/), key = k.replace(/ \((?:se ve )?\d+ %\)/, ''); const f = (found[key] = found[key] || { nivel, ts: [], v: [] }); f.ts.push(t); if (m) f.v.push(+m[1]); };
    R.forEach(r => { if (r.err) hit('BLOQUEA', 'error JS: ' + r.err, r.t);
      const P = (r.pj || []).filter(q => !q.crowd);
      P.forEach(q => { const [x, y, rr] = q.head, main = !q.bg && !q.parcial, tag = q.fn + (q.bg ? ' (fondo)' : q.parcial ? ' (parcial a propósito)' : '');
        if (q.parcial) { if (x + rr < 0 || x - rr > 1080 || y + rr < 0) return; } if (main) { if (x - rr * .8 < 0 || x + rr * .8 > 1080) hit('BLOQUEA', tag + ': cabeza cortada por el lado', r.t);
          if (y - rr < 20) hit('BLOQUEA', tag + ': cabeza cortada por arriba', r.t);
          if (y > 1250 && y < 1480 && q.fn !== 'vaca2d') hit('BLOQUEA', tag + ': cara detrás del subtítulo', r.t);
          q.hands.forEach(([hx, hy]) => { if (hx < 0 || hx > 1080 || hy < 0 || hy > 1920) hit('BLOQUEA', tag + ': mano fuera de cuadro', r.t); }); }
        // «las vacas se cortan» (s. 37): cualquier personaje, también de fondo, entero dentro o entero fuera por los lados
        if (q.box) { const [x0, , x1] = q.box, w = x1 - x0, vis = (Math.min(1080, x1) - Math.max(0, x0)) / w;
          if (vis > .12 && vis < .88) hit(main ? 'BLOQUEA' : 'AVISO', tag + `: cuerpo cortado por el lado (se ve ${Math.round(vis * 100)} %)`, r.t); } });
      // «el vecino tapa al granjero» (s. 38): nadie más cerca de cámara tapa la cara de otro
      for (const A of P) for (const B2 of P) { if (A === B2 || (A.fn === 'vaca2d' && B2.fn === 'vaca2d') || A.parcial || !A.box || !B2.box || B2.d >= A.d - .05) continue;
        const [hx, hy, hr] = A.head, ox = Math.max(0, Math.min(hx + hr, B2.box[2]) - Math.max(hx - hr, B2.box[0])), oy = Math.max(0, Math.min(hy + hr, B2.box[3]) - Math.max(hy - hr, B2.box[1]));
        const k = ox * oy / (4 * hr * hr); if (k > .3) hit(A.bg ? 'AVISO' : 'BLOQUEA', `${B2.fn} tapa la cara de ${A.fn} (${Math.round(k * 100)} %)`, r.t); } });
    // cámara quieta > 1 s
    const st = []; for (let i = 0; i + 10 < R.length; i++) { const a = R[i].cam, b = R[i + 10].cam; if (!a || !b) continue; const mv = Math.max(Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]), Math.hypot(a[3] - b[3], a[4] - b[4], a[5] - b[5])); if (mv < Math.min(.2, .05 * Math.hypot(a[0] - a[3], a[1] - a[4], a[2] - a[5])) && Math.abs(a[6] - b[6]) < 1.7) st.push(R[i].t); }
    if (st.length) hit('BLOQUEA', 'cámara quieta más de 1 s', st[0]);
    // planos: un corte = salto de cámara entre dos muestras seguidas. «se queda en la vaca demasiado tiempo» (s. 53) → plano ≤ PLANO_MAX
    let p0 = 0; const cuts = [];
    for (let i = 1; i < R.length; i++) { const a = R[i - 1].cam, b = R[i].cam; if (!a || !b) continue; if (Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]) > .5 || Math.hypot(a[3] - b[3], a[4] - b[4], a[5] - b[5]) > .8 || Math.abs(a[6] - b[6]) > 6) cuts.push(R[i].t); }
    [...cuts, I.dur].forEach(t1 => { planos.push({ sc, a: I.start + p0, b: I.start + t1 }); if (t1 - p0 > PLANO_MAX) hit('BLOQUEA', `plano de ${(t1 - p0).toFixed(1)} s sin cortar (máx. ${PLANO_MAX})`, +p0.toFixed(2)); p0 = t1; });
    const ks = Object.keys(found); if (!ks.length) add(sc, 'OK', `${I.dur.toFixed(1)} s, ${cuts.length + 1} planos`);
    ks.forEach(k => { const f = found[k]; add(sc, f.nivel, `${k}${f.v.length ? ` (${Math.min(...f.v)}–${Math.max(...f.v)} %)` : ''}  ×${f.ts.length}  (t ${f.ts[0]}${f.ts.length > 1 ? '…' + f.ts[f.ts.length - 1] : ''})`); }); }
  // fotos: una por plano (en su mitad) → zonas negras, cámara dentro de una pared, hoja de contacto para la revisión a ojo
  if (!noFotos) { const dir = path.join(__dirname, 'auditoria'), shots = [];
    // 3 fotos por plano (inicio, mitad, final): el hueco negro del 79 (s. 13,5) solo salía al final del plano. A la hoja va la de la mitad.
    for (const [i, P] of planos.entries()) for (const [pre, u] of [['xa', .12], ['pl', .5], ['xb', .92]]) { const t = P.a + (P.b - P.a) * u, f = path.join(dir, `${pre}${String(i + 1).padStart(2, '0')}_${P.sc}_${t.toFixed(2)}.png`);
      await pg.evaluate(t => window.render(t), t); await pg.screenshot({ path: f, timeout: 300000 }); shots.push(f); }
    try { const o = execFileSync('python3', ['-I', path.join(__dirname, 'auditar_fotos.py'), dir, ...shots], { encoding: 'utf8' }); o.trim().split('\n').filter(Boolean).forEach(l => { const [niv, ...m] = l.split('\t'); add(m[0], niv, m.slice(1).join(' ')); }); }
    catch (e) { add('—', 'BLOQUEA', 'auditar_fotos.py falló: ' + (e.stdout || e.message)); } }
  const txt = lines.join('\n') + `\n\n${bloquea ? bloquea + ' fallos BLOQUEA: no se enseña ni se renderiza hasta dejarlo a 0.' : 'Auditoría automática limpia. Ahora toca la revisión a ojo (primera_vez.md §5).'}\n`;
  fs.writeFileSync(path.join(__dirname, 'auditoria', 'informe.txt'), txt);
  // en pantalla solo lo que bloquea (el informe completo queda en auditoria/informe.txt): ahorra contexto
  const bl = lines.filter(l => l.startsWith('BLOQUEA')); console.log(bl.slice(0, 25).join('\n') + (bl.length > 25 ? `\n… ${bl.length - 25} más en auditoria/informe.txt` : '') + '\n' + (bloquea ? bloquea + ' fallos BLOQUEA.' : 'Sin BLOQUEA.'));
  await br.close(); process.exit(bloquea ? 1 : 0); })();
