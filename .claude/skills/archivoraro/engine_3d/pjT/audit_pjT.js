// audit_pjT.js — COMPROBADOR de planos (sin renderizar el 3D): cámara, personajes y caras en CADA fotograma.
// Uso:  node audit_pjT.js <carpeta_video> <N> [salida.json] [paso_s]
//   Carga comp<N>.html + voice<N>_escenas.js|voice<N>.js + warp<N>.js (si hay) + sc<N>.js, igual que render<N>.js,
//   y para cada instante guarda: cámara, cada personaje (caja en pantalla, caja de la cabeza, opacidad, distancia
//   a la cámara, si habla, cara), las cajas de los objetos del fx (cabezas sujetas, etc.).
//   Además prueba TODAS las caras usadas: cara quieta vs hablando y transiciones (morph) → caras_<N>.png + fallos.
// Después: python3 -I scripts/comprobador.py video.mp4 --audit salida.json
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const D = path.resolve(process.argv[2]), N = process.argv[3], OUT = process.argv[4] || path.join(D, `audit${N}.json`), STEP = +(process.argv[5] || 1 / 30);
const ex = f => fs.existsSync(path.join(D, f)) ? path.join(D, f) : null;
const SCRIPTS = [ex(`voice${N}_escenas.js`) || ex(`voice${N}.js`), ex(`warp${N}.js`), ex(`sc${N}.js`)].filter(Boolean);
(async () => {
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const q = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  const errs = []; q.on('pageerror', e => errs.push(e.message));
  await q.goto('file://' + path.join(D, `comp${N}.html`)); for (const f of SCRIPTS) await q.addScriptTag({ path: f });
  const RT0 = +(process.env.AUD_T0 || 0), RT1 = +(process.env.AUD_T1 || 1e9), FAST = !!process.env.AUD_FAST;   // tramo y modo rápido (sin prueba de caras) para comprobar un arreglo
  const res = await q.evaluate(async ([N, STEP, RT0, RT1]) => {
    const NS = window['SC' + N]; NS.build();
    const warp = window['warp' + N] || (t => t), TOT = window.TOTAL_NUEVO || window.TOTAL || (NS.T && NS.T.TOTAL) || 60;
    const W = 1080, H = 1920, A = W / H, near = .05, far = 900;
    const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
    const cr = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], nz = a => { const l = Math.hypot(...a) || 1; return a.map(x => x / l); };
    function mkCam(c) { const z = nz(sub(c.p, c.l)), x = nz(cr([0, 1, 0], z)), y = cr(z, x), f = 1 / Math.tan((c.fov || 40) * Math.PI / 360);
      return { m: [x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0, -dot(x, c.p), -dot(y, c.p), -dot(z, c.p), 1],
        pr: [f / A, 0, 0, 0, 0, f, 0, 0, 0, 0, (far + near) / (near - far), -1, 0, 0, 2 * far * near / (near - far), 0] }; }
    const L = document.getElementById('L'), box = el => { const r = el.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom].map(v => Math.round(v)); };
    const rows = [], faces = {};
    for (let tn = RT0; tn < Math.min(TOT, RT1); tn += STEP) {
      const t = warp(tn), c = (NS.CAMOF || NS.camAt)(t), cam = mkCam(c), row = { tn: +tn.toFixed(3), t: +t.toFixed(3), cam: [...c.p, ...c.l, c.fov || 40], ch: [], fx: [] };
      let r; try { r = NS.frameAt(t, cam); } catch (e) { row.err = String(e); rows.push(row); continue; }
      for (const ch of r.C || []) {
        const zv = cam.m[2] * ch.foot[0] + cam.m[6] * ch.foot[1] + cam.m[10] * ch.foot[2] + cam.m[14];
        const Hh = ch.H || 1.6, mid = [ch.foot[0], ch.foot[1] + Hh * .55, ch.foot[2]], dist = Math.hypot(...sub(mid, c.p));
        const o = { who: ch.who || ch.id || '?', id: ch.id || ch.who, Hh: ch.H || 1.6, f: ch.foot.map(v => +(+v).toFixed(3)), d: +dist.toFixed(2), z: +(-zv).toFixed(2), op: ch.op == null ? 1 : +(+ch.op).toFixed(2), talk: ch.talk > .05 ? 1 : 0, face: ch.face || '', from: ch.faceFrom || '', u: ch.faceU == null ? null : +(+ch.faceU).toFixed(2) };
        if (zv < -0.3) { window.DRAW(cam, [ch], ''); const g = [...L.children].filter(e => e.tagName === 'g').pop();
          if (g) { o.bb = box(g); const hd = L.querySelector(`[fill="url(#${ch.id || ch.who}H)"]`) || L.querySelector('[fill^="url(#"][fill$="H)"]');
            if (hd) o.hb = box(hd); else { o.prop = 1; const [x0, y0, x1, y1] = o.bb; o.hb = [x0, y0, x1, Math.round(y0 + .32 * (y1 - y0))]; }
            o.hands = [...L.querySelectorAll('[data-hand]')].map(e => { const b = box(e); return [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2, Math.max(8, (b[2] - b[0]) / 2)].map(Math.round); }); } }
        row.ch.push(o);
        if (o.face) { const k = o.face + (o.talk ? '|habla' : '') + (o.from && o.from !== o.face && o.u != null && o.u > .05 && o.u < .95 ? '|de:' + o.from : '');
          if (!faces[k]) faces[k] = { who: o.who, face: o.face, talk: o.talk, from: o.from, ts: [] }; if (faces[k].ts.length < 6) faces[k].ts.push(+tn.toFixed(2)); }
      }
      // marcas del dibujo (data-held / data-anchor, data-rod, data-hole): objeto sujeto, varilla y agujeros, en pantalla
      window.DRAW(cam, r.C || [], r.fx || ''); const SP = (el, x, y) => { const m = el.getScreenCTM(), P = new DOMPoint(x, y).matrixTransform(m); return [Math.round(P.x), Math.round(P.y), Math.hypot(m.a, m.b)]; };
      const top = el => { let e = el; while (e.parentElement && e.parentElement !== L) e = e.parentElement; return [...L.children].indexOf(e); };
      const hands = [...L.querySelectorAll('[data-hand]')].map(e => { const b = box(e); return { e, x: (b[0] + b[2]) / 2, y: (b[1] + b[3]) / 2, r: Math.max(8, (b[2] - b[0]) / 2) }; });
      const handVis = (h, own) => { let n = 0, k = 0; for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283, x = h.x + Math.cos(a) * h.r * .6, y = h.y + Math.sin(a) * h.r * .6; if (x < 0 || y < 0 || x > W || y > H) continue; k++; const el = document.elementFromPoint(x, y); if (el && (el.closest('[data-hand]') === h.e || (own && own.contains(el)))) n++; } return k ? n / k : 0; };
      row.held = [...L.querySelectorAll('[data-held]')].map(e => { const a = e.querySelector('[data-anchor]'); if (!a) return null; const [x, y] = SP(a, +a.getAttribute('cx'), +a.getAttribute('cy'));
        let best = null; for (const h of hands) { const d = Math.hypot(h.x - x, h.y - y); if (!best || d < best.d) best = { d, h }; }
        // distancia de la mano más cercana al CONTORNO del objeto (0 si la mano lo toca): se puede coger por el borde, no solo por el ancla
        const bx = box(e), dB = h => Math.hypot(Math.max(bx[0] - h.x, 0, h.x - bx[2]), Math.max(bx[1] - h.y, 0, h.y - bx[3]));
        let bb2 = null; for (const h of hands) { const d = dB(h); if (!bb2 || d < bb2.d) bb2 = { d, h }; }
        return [e.getAttribute('data-held'), x, y, best ? Math.round(best.d) : -1, best ? Math.round(best.h.r) : 0, best ? +handVis(best.h).toFixed(2) : 0, bb2 ? Math.round(bb2.d) : -1, bb2 ? Math.round(bb2.h.r) : 0, bb2 ? +handVis(bb2.h, e).toFixed(2) : 0]; }).filter(Boolean);
      row.holes = [...L.querySelectorAll('[data-hole]')].map(e => { const p = SP(e, 0, 0); return [e.getAttribute('data-hole'), p[0], p[1], Math.round(34 * p[2]), top(e)]; });
      row.rods = [...L.querySelectorAll('[data-rod]')].map(e => { const n = (e.getAttribute('d').match(/-?[\d.]+/g) || []).map(Number); if (n.length < 4) return null;
        return [e.getAttribute('data-rod'), ...SP(e, n[0], n[1]).slice(0, 2), ...SP(e, n[2], n[3]).slice(0, 2), top(e)]; }).filter(Boolean);
      if (r.fx) { L.innerHTML = r.fx; for (const e of L.children) { if (!/^(g|path|circle|ellipse|rect|image|use|polygon)$/i.test(e.tagName)) continue; const bb = box(e), a = (bb[2] - bb[0]) * (bb[3] - bb[1]);
          if (a > 2500 && a < .6 * W * H) row.fx.push(bb); } }
      rows.push(row);
    }
    return { N, total: TOT, step: STEP, rows, faces };
  }, [N, STEP, RT0, RT1]);
  // ---- suelo: ¿pisa cada personaje lo que tiene debajo? (raycast en el decorado 3D) ----
  const PQ = path.join(D, 'page_q.html'), SCN = path.join(D, `scene${N}.js`);
  if (fs.existsSync(PQ) && fs.existsSync(SCN)) {
    const b3 = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--allow-file-access-from-files'] });
    const p3 = await b3.newPage({ viewport: { width: 540, height: 960 } });
    await p3.goto('file://' + PQ + `?s=scene${N}`); await p3.waitForFunction(() => window.DONE, null, { timeout: 600000 }).catch(() => {});
    const feet = []; for (const r of res.rows) for (const c of r.ch) if (!c.prop && c.f) feet.push(c.f);
    const ys = await p3.evaluate(F => { const T = window.__THREE, S = window.__SCENE; if (!T || !S) return null; const rc = new T.Raycaster(), dn = new T.Vector3(0, -1, 0), ms = [];
      S.updateMatrixWorld(true); S.traverse(o => { if (o.isMesh && o.visible && !/cielo|sky|nube|cloud|humo|smoke/i.test(o.name || '')) ms.push(o); });
      return F.map(f => { let best = null; for (const [dx, dz] of [[0, 0], [.1, 0], [-.1, 0], [0, .1], [0, -.1], [.05, .05], [-.05, -.05], [.05, -.05], [-.05, .05], [.15, 0], [-.15, 0], [0, .15], [0, -.15]]) { rc.set(new T.Vector3(f[0] + dx, f[1] + .6, f[2] + dz), dn); rc.far = 6; const h = rc.intersectObjects(ms, false)[0]; if (h && (best == null || h.point.y > best)) best = h.point.y; } return best == null ? null : +best.toFixed(3); }); }, feet);
    if (ys) { let k = 0; for (const r of res.rows) for (const c of r.ch) if (!c.prop && c.f) c.gy = ys[k++]; res.ground = 1; }
    await b3.close(); }
  // ---- prueba de caras: cada cara usada, quieta vs hablando y a mitad de transición, en un plano fijo ----
  const keys = Object.keys(res.faces), CAMF = { p: [0, 1.25, 2.2], l: [0, 1.25, 0], fov: 30 }, shots = [], bad = [];
  await q.evaluate(c => { window.__CAMF = c; }, CAMF);
  async function faceShot(spec) { return q.evaluate(([s]) => { const c = window.__CAMF, z = [0, 0, 1], m = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, -c.p[0], -c.p[1], -c.p[2], 1], f = 1 / Math.tan(c.fov * Math.PI / 360), A = 1080 / 1920;
      const cam = { m, pr: [f / A, 0, 0, 0, 0, f, 0, 0, 0, 0, -1.0001, -1, 0, 0, -.1, 0] };
      const ch = Object.assign({ foot: [0, 0, 0], who: s.who, id: 'zz', face: s.face, talk: s.talk, look: [0, 0], blink: 0 }, s.from ? { faceFrom: s.from, faceU: .5 } : {});
      window.DRAW(cam, [ch], ''); const hd = document.querySelector('[fill="url(#zzH)"]'); const r = (hd || document.getElementById('L')).getBoundingClientRect();
      return [r.left, r.top, r.width, r.height]; }, [spec]); }
  fs.mkdirSync(path.join(path.dirname(OUT), 'audit_caras'), { recursive: true });
  for (const k of (FAST ? [] : keys)) { const F = res.faces[k];
    const specs = [{ who: F.who, face: F.face, talk: 0 }, { who: F.who, face: F.face, talk: F.talk ? 1 : 0, from: F.from && k.includes('|de:') ? F.from : '' }];
    if (k.includes('|de:')) specs.push({ who: F.who, face: F.from, talk: 0 });
    const imgs = [];
    for (const [i, s] of specs.entries()) { const r = await faceShot(s); const clip = { x: Math.max(0, r[0]), y: Math.max(0, r[1]), width: Math.min(1080, r[2]), height: Math.min(1920, r[3]) };
      const fn = path.join(path.dirname(OUT), 'audit_caras', k.replace(/[|:]/g, '_') + `_${i}.png`); if (clip.width > 10 && clip.height > 10) await q.screenshot({ path: fn, clip }); imgs.push(fn); }
    shots.push({ k, imgs, ts: F.ts }); }
  res.faceShots = shots; res.pageErrors = errs;
  fs.writeFileSync(OUT, JSON.stringify(res)); console.log('ok', res.rows.length, 'instantes ·', keys.length, 'caras ·', errs.length, 'errores de página →', OUT);
  await b.close();
})();
