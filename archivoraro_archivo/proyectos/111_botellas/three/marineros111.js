// marineros111.js — MARINEROS de su bando para «¡NOS HUNDEN LOS BARCOS!» (A): mr1 (flaco, el que achica), mr2 (ancho) y mr3. Gorro blanco, camiseta de rayas y cuello azul. Y el cubo111 de la mano.
(() => {
  const { K0, st, NU, r1, V, L, oreja } = window.T110, P = window.PJN110, AZ = '#25408f', AZL = '#5f86dc';
  const pi_ = (q, d, c, w = 12) => q.p(d, `fill="${c}" ${st(w)}`), li = (q, d, w = 11, c = K0) => q.p(d, `fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"`), par = f => [-1, 1].map(f).join(''), banda = (a, b) => `M-700,${r1(a)} L700,${r1(a)} L700,${r1(b)} L-700,${r1(b)}Z`, X = s => (x, y) => `${590 + s * x},${y}`;
  const gorro = pelo => () => { const n = NU(), y = n ? 120 : 0, g = window.__GOR || 0, ap = z => g ? `<g transform="translate(590,440) scale(${1 + .09 * g},${1 - .42 * g}) translate(-590,-440)">${z}</g>` : z;
    return oreja(372, 836, 1) + par(s => V(`M${X(s)(306, 520)} C${X(s)(392, 590)} ${X(s)(398, 690)} ${X(s)(374, 780)} L${X(s)(350, 738)} L${X(s)(334, 766)} C${X(s)(336, 690)} ${X(s)(328, 620)} ${X(s)(292, 570)}Z`, pelo, { w: 12 }))
      + V(`M930,${470 + y} C1010,${500 + y} 1060,${600 + y} 1120,${610 + y} L1096,${680 + y} L1060,${650 + y} C1000,${620 + y} 960,${560 + y} 910,${530 + y}Z`, AZ, { w: 12, t: 6 })
      + ap(V(`M232,${440 + y} C120,${400 + y} 130,250 300,216 C430,176 760,176 880,216 C1050,250 1060,${400 + y} 948,${440 + y}Z`, '#ffffff', { t: 15, w: 13, s: .10, d: L('M250,330 C330,270 460,250 560,250 M640,250 C760,252 860,280 920,330', '#c3cbe2', 12) }))
      + V(`M228,${418 + y} C340,${362 + y} 840,${362 + y} 952,${418 + y} L958,${528 + y} C840,${464 + y} 340,${464 + y} 222,${528 + y}Z`, AZ, { w: 13, d: L(`M240,${444 + y} C350,${392 + y} 620,${386 + y} 740,${392 + y}`, AZL, 11) })
      + (n ? '' : `<g transform="translate(590,372) scale(.80)">` + window.T110.ojoCanal(1.0) + '</g>'); };
  const ropa = (q, h) => [.86, .74, .62, .50, .38, .26].map(k => li(q, `M-700,${-h * k} C-200,${-h * (k - .035)} 200,${-h * (k - .035)} 700,${-h * k}`, 27, AZ)).join('')
    + par(s => pi_(q, `M0,${-h * .70} L${s * 60},${-h - 26} L${s * 210},${-h - 20} L${s * 196},${-h * .84} L${s * 40},${-h * .64}Z`, AZ, 13) + li(q, `M${s * 22},${-h * .70} L${s * 160},${-h * .87}`, 7, '#ffffff')) + pi_(q, `M-26,${-h * .69} H26 L44,${-h * .50} L0,${-h * .55} L-44,${-h * .50}Z`, '#e2352f', 11) + pi_(q, banda(-h * .14, 90), '#f6f8fc', 13) + [-60, 60].map(x => li(q, `M${x},${-h * .12} V-10`, 8, '#b9c2da')).join('');
  const ropaT = (q, h) => [.62, .50, .38, .26].map(k => li(q, `M-700,${-h * k} L700,${-h * k}`, 27, AZ)).join('') + pi_(q, `M-210,${-h - 30} H210 L190,${-h * .68} H-190Z`, AZ, 13) + pi_(q, banda(-h * .14, 90), '#f6f8fc', 13);
  const base = { mr1: ['ay', '#c25f16'], mr2: ['bo', '#4b2f20'], mr3: ['ay', '#2b2635'] };
  for (const w in base) { const [b, pelo] = base[w], n = { ...P.N[b], c: '#fdfeff', brow: pelo, bota: '#1d1a26' }; delete n.gaf; n.dmy = 0; n.cy = 0; P.N[w] = n; P.ROPA[w] = ropa; P.ROPAT[w] = ropaT; CAST82[w] = ALTA110(1.46, w, gorro(pelo)); window.ALTO111[w] = 1.46; }
  // cubo de cinc: 0,0 = el asa; con r se vuelca. agua 1 = lleno
  OBJ92.cubo111 = (o = {}) => V('M-96,40 H96 L74,226 H-74Z', '#aeb9c8', { w: 15, t: 8, s: .16, d: L('M-60,70 L-46,200', '#eef4fb', 16) + L('M-92,96 H92 M-84,168 H84', '#6d7a8e', 9) }) + `<ellipse cy="40" rx="96" ry="24" fill="${o.agua ? '#8fd2f2' : '#5d6a7e'}" ${st(14)}/>` + L('M-92,34 C-80,-40 80,-40 92,34', K0, 20) + L('M-92,34 C-80,-40 80,-40 92,34', '#d5dde8', 8);
  window.MANGO110.cubo111 = 0;
})();
