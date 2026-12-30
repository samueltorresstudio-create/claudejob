#!/usr/bin/env python3
"""Pistas del 98 para el comprobador (--pistas): dónde está cada personaje en cada fotograma. python3 pistas98.py fV.json > pistas98.json
Avisa por la salida de errores de saltos (> 0,35 m en un fotograma), de personajes quietos > 1 s y del tiempo sin nadie en pantalla."""
import sys, os, json, math
F = json.load(open(sys.argv[1])); sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../86_dormilon/three')]
import encuadre86 as E, video98 as V
MISMO = {'nd_1': 'nc_1', 'sg_14': 'sg_13'}   # la misma persona con otro dibujo o en otra escena seguida: mismo nombre
W, H = 1080, 1920; out = []; TR = [V.C1, V.C2] + [a + d * q for a, d in V.VIAJES for q in (.25, .5, .8)]
for i, s in enumerate(F):
    ch = []
    for c in s['chars']:
        if 'svgx' in c or 'foot' not in c: continue
        x, y, z = c['foot']; Hh = V.HH[c['who']]; a = E.proyecta(s['p'], s['l'], s['fov'], [x, y, z]); b = E.proyecta(s['p'], s['l'], s['fov'], [x, y + 1.1 * Hh, z]); bb = None; vis = False
        if a and b: h = abs(a[1] - b[1]); cx = (a[0] + b[0]) / 2; bb = [round(cx - .24 * h), round(min(a[1], b[1])), round(cx + .24 * h), round(max(a[1], b[1]))]; vis = bb[2] > 0 and bb[0] < W and bb[3] > 0 and bb[1] < H
        if c['id'] == 'cn_1' and i / 30 > V.T_CIE + .11: vis = False   # el visor ya está cerrado: sigue dentro del tanque, no se le ve
        po = json.dumps({q: c.get(q) for q in ('pose', 'head', 'lean', 'squash', 'face')}, sort_keys=True); ch.append(dict(id=MISMO.get(c['id'], c['id']), pie=[x, y, z], bb=bb, vis=vis, pose=po, extra=c['who'] in ('e2', 'e3', 'e4', 'e5') or c['id'] in ('mo_2', 'gl_2', 'fl_4'), v=c['pose']['L']['d'] + c['pose']['R']['d'] + [6 * (c.get('lean') or 0)] + [4 * q for q in (c.get('head') or [0, 0, 0])]))
    out.append(dict(t=round(i / 30, 4), ch=ch))
sal = 0; qui = {}; vacio = sum(1 for f in out if not any(c['vis'] and c['bb'][3] - c['bb'][1] > 300 for c in f['ch']))
for f, g in zip(out, out[1:]):
    P = {c['id']: c for c in f['ch']}
    for c in g['ch']:
        q = P.get(c['id'])
        if q and c['vis'] and math.dist(c['pie'], q['pie']) > .35: sal += 1; print('SALTO', g['t'], c['id'], round(math.dist(c['pie'], q['pie']), 2), file=sys.stderr)
for i in range(0, len(out) - 30, 6):
    for c in out[i]['ch']:
        S = [next((q for q in f['ch'] if q['id'] == c['id']), None) for f in out[i:i + 31]]
        if c['vis'] and not c['extra'] and all(q and q['vis'] for q in S) and max(max(q['v'][j] for q in S) - min(q['v'][j] for q in S) for j in range(8)) < 26 and max(math.dist(q['pie'], c['pie']) for q in S) < .05: qui.setdefault(c['id'], []).append(out[i]['t'])
print('saltos', sal, '· con alguien grande en pantalla', f'{100 * (1 - vacio / len(out)):.0f} %', '· quietos', {k: [v[0], v[-1], len(v)] for k, v in qui.items()}, file=sys.stderr)
for f in out:
    for c in f['ch']: c.pop('v')
co = sorted({round(k / 30, 4) for t in TR for k in range(int((t - .2) * 30), int((t + .2) * 30) + 1)})
print(json.dumps(dict(fps=30, cortes=co, salto_max=.35, frames=out)))
