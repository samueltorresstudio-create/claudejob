const { chromium } = require('playwright'); const D = __dirname;
(async () => { const b = await chromium.launch(); const q = await b.newPage({ viewport: { width: 1400, height: 2400 } });
  await q.goto('file://' + D + '/comp82.html');
  const pairs = [['k_chulo','k_contento'],['k_contento','k_chulo'],['k_contento','k_sorpresa'],['k_rabia','k_sorpresa'],['k_sorpresa','k_chulo'],['k_sorpresa','k_rabia'],['k_chulo','k_sorpresa'],['k_chulo','k_esfuerzo'],['k_esfuerzo','k_chulo'],['k_sorpresa','k_contento'],['k_chulo','k_rabia'],['k_rabia','k_chulo']];
  await q.evaluate(pairs => { const us = [0, .2, .35, .5, .65, .8, 1]; let s = '<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="2400" viewBox="0 0 1400 2400" style="background:#fff">';
    pairs.forEach((p, r) => us.forEach((u, c) => { const d = u === 0 ? CARAS_CALCO[p[0]] : u === 1 ? CARAS_CALCO[p[1]] : MORPH.path(p[0], p[1], u);
      s += `<g transform="translate(${c * 200},${r * 200}) scale(.25) translate(-200,-400)"><circle cx="590" cy="775" r="375" fill="#f4efe4" stroke="#111" stroke-width="16"/><path d="${d}" fill="#1a1414" fill-rule="evenodd"/></g>`; }));
    document.body.innerHTML = s + '</svg>'; }, pairs);
  await q.screenshot({ path: D + '/../morph_pairs.png' }); await b.close(); })();
