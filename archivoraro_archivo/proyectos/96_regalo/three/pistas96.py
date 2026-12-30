#!/usr/bin/env python3
"""Pistas del 96 para el comprobador (--pistas): dónde está cada personaje en cada fotograma. python3 pistas96.py fV.json > pistas96.json   (con --mira: lista saltos y ratos quietos)"""
import sys, os, json, math
AQ = os.path.dirname(os.path.abspath(__file__)); F = json.load(open(sys.argv[1])); sys.path[:0] = [AQ, os.path.join(AQ, '../../86_dormilon/three')]
import encuadre86 as E, video96 as V
W, H = 1080, 1920; out = []; ALTO = dict(rm=1.55, sa=1.32, bu=1.12, la=1.62, fk=2.5, fq=2.5, ni=1.3, hn=1.2)
# transiciones tapadas por barrido, zoom o destello: ahí el cambio de reparto no es un salto
TR = [V.C1, V.C2, V.T_TUB, V.T_BUM, V.T_SAL] + [a + d * q for a, d in V.VIAJES for q in (.1, .3, .5, .7, .9)] + [V.T_ZO + .15, V.T_VU + .15, V.T_MI + .12, V.T_CON + .13]
# la caída rama a rama es un vuelo de verdad (sale despedido, rebota y cae), no un teletransporte
TR += [V.T_BAJ + k * .3 for k in range(int((V.T_ATE - V.T_BAJ) / .3) + 2)]
for i, s in enumerate(F):
    ch = []
    for c in s['chars']:
        if 'foot' not in c: continue
        x, y, z = c['foot']; Hh = ALTO.get(c['who'], 1.4); a = E.proyecta(s['p'], s['l'], s['fov'], [x, y, z]); b = E.proyecta(s['p'], s['l'], s['fov'], [x, y + Hh, z]); bb = None; vis = False
        if a and b: h = abs(a[1] - b[1]); cx = (a[0] + b[0]) / 2; bb = [round(cx - .24 * h), round(min(a[1], b[1])), round(cx + .24 * h), round(max(a[1], b[1]))]; vis = bb[2] > 0 and bb[0] < W and bb[3] > 0 and bb[1] < H
        po = json.dumps({q: c.get(q) for q in ('pose', 'head', 'lean', 'squash', 'face', 'arma', 'rot')}, sort_keys=True); ch.append(dict(id=c.get('id', c['who']), pie=[x, y, z], bb=bb, vis=vis, pose=po, extra=c['who'] in ('la', 'bu', 'hn')))
    out.append(dict(t=round(i / 30, 4), ch=ch))
co = sorted({round(k / 30, 4) for t in TR for k in range(int((t - .2) * 30), int((t + .2) * 30) + 1)}); R = dict(fps=30, cortes=co, salto_max=.35, frames=out)
if '--mira' not in sys.argv: print(json.dumps(R)); sys.exit()
cs = set(co); ant = {}; qu = {}; mal = 0; vacio = 0
for f in out:
    vi = [c for c in f['ch'] if c['vis']]; vacio += not vi
    for c in vi:
        k = c['id']; a = ant.get(k)
        if a and f['t'] - a[0] < .05:
            d = math.dist(a[1], c['pie'])
            if d > .35 and f['t'] not in cs: print('SALTO', k, f['t'], round(d, 2)); mal += 1
            if a[2] == c['pose'] and d < 1e-4: qu[k] = qu.get(k, 0) + 1
            else:
                if qu.get(k, 0) > 9: print('QUIETO', k, f['t'], qu[k], 'fotogramas'); mal += 1
                qu[k] = 0
        ant[k] = (f['t'], c['pie'], c['pose'])
print('con personajes en cuadro', round(100 - 100 * vacio / len(out)), '% ·', mal, 'avisos')
