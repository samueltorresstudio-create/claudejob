#!/usr/bin/env python3
"""Pistas del 93 para el comprobador (--pistas): dónde está cada personaje en cada fotograma. python3 pistas93.py fV.json > pistas93.json"""
import sys, os, json, math
F = json.load(open(sys.argv[1])); sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../86_dormilon/three')]
import encuadre86 as E, video93 as V
W, H = 1080, 1920; out = []; EX = ('a1', 'a2', 's5t', 'trt', 'cat', 'b4t')
# transiciones tapadas por barrido, zoom o destello: ahí el cambio de reparto no es un salto
TR = [V.C1, V.C2, V.T_BOOM, V.T_MU + .05, V.T_NAD + .1, V.T_AI + .1, V.T_ESTA] + [a + d * q for a, d in V.VIAJES for q in (.25, .5, .8)] + [V.T_TUN + k * .3 for k in range(7)] + [V.C2 + .4, V.T_LL, V.T_LL + .2, V.T_ST + .1, V.T_ST + .35, V.T_POL + .3, V.T_POL + .7, V.T_SW, V.T_TI[1] + .1, V.T_TI[2], V.T_RA + .3, V.T_SOSP + .4, V.T_CZ - .15, V.T_CZ + .4] + [V.T_RA + q for q in (.62, .78, .95)]   # (los tres últimos: general y artilleros se agachan detrás del muro, comprobado a tamaño real) · saltos y carreras de verdad (v5)
for i, s in enumerate(F):
    ch = []
    for c in s['chars']:
        if 'svgx' in c or 'foot' not in c: continue
        ft = c['foot']; x, y, z = ft if len(ft) == 3 else (ft[0], 0, ft[1]); Hh = c.get('H', 1.86); a = E.proyecta(s['p'], s['l'], s['fov'], [x, y, z]); b = E.proyecta(s['p'], s['l'], s['fov'], [x, y + 1.1 * Hh, z]); bb = None; vis = False
        if a and b: h = abs(a[1] - b[1]); cx = (a[0] + b[0]) / 2; bb = [round(cx - .24 * h), round(min(a[1], b[1])), round(cx + .24 * h), round(max(a[1], b[1]))]; vis = bb[2] > 0 and bb[0] < W and bb[3] > 0 and bb[1] < H
        k = c.get('id', c['who']); po = json.dumps({q: c.get(q) for q in ('pose', 'head', 'lean', 'squash', 'face')}, sort_keys=True); ch.append(dict(id=k, pie=[x, y, z], bb=bb, vis=vis, pose=po, extra=k in EX))
    out.append(dict(t=round(i / 30, 4), ch=ch))
# el general sale volando y cae (vuelo de verdad, no teletransporte); el enterrador queda tapado del todo por la tierra en T_AM
VU = [V.T_BOOM + k * .3 for k in range(6)] + [V.T_CAE + k * .3 for k in range(4)] + [V.T_AM + .35]; TR += VU
co = sorted({round(k / 30, 4) for t in TR for k in range(int((t - .2) * 30), int((t + .2) * 30) + 1)})
print(json.dumps(dict(fps=30, cortes=co, salto_max=.35, frames=out)))
