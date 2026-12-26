// un rasgo propio por personaje (va después de pj_v3.js; lo pone poner.py)
mas3('hm', null, []); mas3('br', null, ['barbaDias']); mas3('gd', null, []); mas3('gf', null, []); mas3('ge', null, []); mas3('pz', null, []); mas3('al', null, []); mas3('pa', null, []); mas3('ma', null, []); mas3('ni', null, ['tizne']);
for (const [w, t] of Object.entries({ hm: 552, br: 602, gd: 596, gf: 636, ge: 521, pz: 570, al: 596, pa: 437, ma: 553, ni: 635 })) CAST82[w].tope = t;
// barbilla enorme del mejor guardia: va encima del contorno de la cabeza y debajo de la cara para que sea una sola pieza con ella
{ const _p = PJ82; PJ82 = ch => { const s = _p(ch); if (ch.who !== 'gd' || ch.nuca) return s; const f = `fill="url(#${ch.id || ch.who}Ksk)"/></g>`, i = s.lastIndexOf(f); if (i < 0) console.error('gd sin barbilla'); return i < 0 ? s : s.slice(0, i + f.length) + mandibula102(ch.id || 'gd') + s.slice(i + f.length); }; }
