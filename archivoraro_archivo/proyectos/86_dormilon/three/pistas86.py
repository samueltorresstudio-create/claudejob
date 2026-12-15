#!/usr/bin/env python3
"""Pistas del 86 para el COMPROBADOR (--pistas): dónde está cada personaje en cada fotograma.
Uso: python3 pistas86.py > pistas86.json ; comprobador.py VIDEO --pistas pistas86.json
Con esto el comprobador ve lo que la imagen sola no deja ver: alguien que aparece de golpe en mitad del plano
(«el general aparece de repente atravesando una pared»), que salta de sitio, que pisa dentro de una pared de la trinchera
(«personajes bugeados pasando la trinchera») o que se queda completamente quieto más de 1 s."""
import sys, json, math
sys.argv = sys.argv[:1]
import video86 as V, encuadre86 as E

W, H = 1080, 1920
HW = 1.0; PATH = [(-44, -3), (-26, -3), (-20, 0), (13, 0), (18, -4), (31, -4), (37, 0), (52, 0)]   # blender/trinchera86.py
BX0, BX1, BZ = -3.4, 5.4, 2.4
MARGEN = .15                                       # medio cuerpo: con el pie a menos de esto de la pared ya la atraviesa
NUESTROS = ['dm', 'tl', 'vd', 'sg', 'fg', 'pc', 'gr']
EXTRAS = ['tl', 'vd', 'fg', 'pc', 'gr']           # figurantes: quietos más de 1 s = aviso, no error

def caja(f, c):
    x, z = c['foot']; a = E.proyecta(f['p'], f['l'], f['fov'], [x, 0.0, z]); b = E.proyecta(f['p'], f['l'], f['fov'], [x, 1.75, z])
    if a is None or b is None: return None, False
    h = abs(a[1] - b[1]); w = .45 * h; cx = (a[0] + b[0]) / 2
    bb = [round(cx - w / 2), round(min(a[1], b[1])), round(cx + w / 2), round(max(a[1], b[1]))]
    vis = bb[2] > 0 and bb[0] < W and bb[3] > 0 and bb[1] < H
    return bb, vis

def firma(c):   # la pose «grande» (sin el vaivén de la cabeza ni el parpadeo): si no cambia, el personaje está quieto
    r = lambda v: round(v / 15) if isinstance(v, (int, float)) else v
    po = {k: [r(x) for x in v.get('d', [])] for k, v in (c.get('pose') or {}).items() if isinstance(v, dict)}
    lg = c.get('legIK') or {}
    return json.dumps([c.get('face'), po, round((c.get('lean') or 0) / 3), {k: [r(x) for x in v] for k, v in lg.items() if isinstance(v, list)}], sort_keys=True)

out = []
for i in range(int(V.TOT * V.FPS)):
    f = V.frame(i); T = f['t']; ins = V.ins(T); tapado = bool(ins and ins[3] > .9)   # mira a pantalla completa: no se ve la escena
    ch = []
    for c in f['chars']:
        if not c.get('foot') or 'who' not in c or len(c['foot']) != 2: continue   # (la gorra que vuela no es un personaje)
        k = 'dm' if c['who'] == 'dmT' else c['who']   # dmT sigue al dm de la trinchera; dmP es el de la casa (otro sitio)
        bb, vis = caja(f, c)
        ch.append(dict(id=k, pie=[round(v, 3) for v in c['foot']], bb=bb, vis=vis and not tapado, pose=firma(c), extra=k in EXTRAS))
    out.append(dict(t=round(T, 4), ch=ch))
print(json.dumps(dict(fps=V.FPS, cortes=[round(V.C1, 3), round(V.C2, 3)], salto_max=.35, frames=out,
                      zonas=dict(quien=NUESTROS, caminos=[[PATH, HW - MARGEN]], cajas=[[BX0 + MARGEN, BX1 - MARGEN, -HW, BZ - MARGEN]]))))
