#!/usr/bin/env python3
"""Pistas del 91 para el comprobador (--pistas): dónde está cada personaje en cada fotograma. python3 pistas91.py fV.json > pistas91.json"""
import sys, os, json, math
F = json.load(open(sys.argv[1])); sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../86_dormilon/three')]
import encuadre86 as E, video91 as V
W, H = 1080, 1920; out = []; EX = ('e1', 'e2')
# transiciones tapadas por barrido, zoom o destello: ahí el cambio de reparto no es un salto
TR = [V.T_CAN + .22, V.T_CAN2 + .06, V.T_HOMBRO, V.T_V4, V.T_GATI, V.T_VUELO, V.T_NUCA, V.T_ERR, V.T_COCHE, V.T_VUELTA, V.C0, V.C1]
for i, s in enumerate(F):
    ch = []
    for c in s['chars']:
        if 'svgx' in c or 'foot' not in c: continue
        ft = c['foot']; x, y, z = ft if len(ft) == 3 else (ft[0], 0, ft[1]); Hh = c.get('H', 1.86); a = E.proyecta(s['p'], s['l'], s['fov'], [x, y, z]); b = E.proyecta(s['p'], s['l'], s['fov'], [x, y + 1.1 * Hh, z]); bb = None; vis = False
        if a and b: h = abs(a[1] - b[1]); cx = (a[0] + b[0]) / 2; bb = [round(cx - .24 * h), round(min(a[1], b[1])), round(cx + .24 * h), round(max(a[1], b[1]))]; vis = bb[2] > 0 and bb[0] < W and bb[3] > 0 and bb[1] < H
        k = c.get('id', c['who']); po = json.dumps({q: c.get(q) for q in ('pose', 'head', 'lean', 'squash', 'face')}, sort_keys=True); ch.append(dict(id=k, pie=[x, y, z], bb=bb, vis=vis, pose=po, extra=k in EX))
    out.append(dict(t=round(i / 30, 4), ch=ch))
co = sorted({round(k / 30, 4) for t in TR for k in range(int((t - .2) * 30), int((t + .2) * 30) + 1)})
print(json.dumps(dict(fps=30, cortes=co, salto_max=.35, frames=out)))
