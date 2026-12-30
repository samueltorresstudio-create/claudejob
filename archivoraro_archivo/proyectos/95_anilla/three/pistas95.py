#!/usr/bin/env python3
"""Pistas del 95 para el comprobador (--pistas): dónde está cada personaje en cada fotograma. python3 pistas95.py fV.json > pistas95.json"""
import sys, os, json
F = json.load(open(sys.argv[1])); A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.join(A, '../../86_dormilon/three')]
import encuadre86 as E, video95 as V
W, H = 1080, 1920; out = []
# cortes, viajes con barrido, el fogonazo y los vuelos de verdad: ahí el cambio de reparto o de sitio no es un salto
TR = [V.C1, V.C2, V.T_BUM, V.T_SZB, V.T_VUE - .3, V.T_AG, V.T_TIR + .3, V.T_TIR + .45] + [a + d * q for a, d in V.VIAJES for q in (.25, .5, .8)] + [V.T_BUM + k * .3 for k in range(11)] + [V.T_VUE - .5 + k * .3 for k in range(6)]
for i, s in enumerate(F):
    ch = []
    for c in s['chars']:
        if 'svgx' in c or 'foot' not in c: continue
        x, y, z = c['foot']; Hh = V.HH[c['who']]; a = E.proyecta(s['p'], s['l'], s['fov'], [x, y, z]); b = E.proyecta(s['p'], s['l'], s['fov'], [x, y + 1.1 * Hh, z]); bb = None; vis = False
        if a and b: h = abs(a[1] - b[1]); cx = (a[0] + b[0]) / 2; bb = [round(cx - .24 * h), round(min(a[1], b[1])), round(cx + .24 * h), round(max(a[1], b[1]))]; vis = bb[2] > 0 and bb[0] < W and bb[3] > 0 and bb[1] < H
        po = json.dumps({q: c.get(q) for q in ('pose', 'head', 'lean', 'squash', 'face')}, sort_keys=True); ch.append(dict(id=c['id'], pie=[x, y, z], bb=bb, vis=vis, pose=po, extra=c['who'] in ('yu', 'u1', 'u2')))
    out.append(dict(t=round(i / 30, 4), ch=ch))
co = sorted({round(k / 30, 4) for t in TR for k in range(int((t - .2) * 30), int((t + .2) * 30) + 1)})
print(json.dumps(dict(fps=30, cortes=co, salto_max=.35, frames=out)))
