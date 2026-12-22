#!/usr/bin/env python3
"""Pistas del 85 (v16) para el COMPROBADOR: dónde está cada personaje en cada fotograma.
Uso: python3 pistas85.py full16.json > pistas85.json ; comprobador.py VIDEO --pistas pistas85.json"""
import sys, json, math
W, H = 1080, 1920; FR = json.load(open(sys.argv[1])); FR = FR if isinstance(FR, list) else FR['frames']
sys.path.insert(0, __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'); sys.argv = sys.argv[:1] + ['x']
import video85 as V
EXTRAS = {'ca', 'cn_f', 'co', 'rd', 'cb', 'eb2', 'm0', 'm1', 'm2', 'm3', 'm4', 'm5'}
def proy(p, l, fov, q):
    f = [b - a for a, b in zip(p, l)]; n = math.sqrt(sum(x * x for x in f)); f = [x / n for x in f]; r = [-f[2], 0, f[0]]; m = math.hypot(r[0], r[2]); r = [x / m for x in r]
    u = [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0]]; d = [a - b for a, b in zip(q, p)]; z = sum(a * b for a, b in zip(d, f))
    if z < .2: return None
    k = H / 2 / math.tan(math.radians(fov) / 2) / z; return [W / 2 + k * sum(a * b for a, b in zip(d, r)), H / 2 - k * sum(a * b for a, b in zip(d, u))]
def firma(c):
    r = lambda v: round(v / 15) if isinstance(v, (int, float)) else v
    po = {k: [r(x) for x in v.get('d', [])] for k, v in (c.get('pose') or {}).items() if isinstance(v, dict)}; lg = c.get('legIK') or {}
    return json.dumps([c.get('face'), po, round((c.get('lean') or 0) / 3), round((c.get('up') or 0) * 10), round((c.get('air') or 0) * 10), {k: [r(x) for x in v] for k, v in lg.items() if isinstance(v, list)}], sort_keys=True)
out = []
for i, f in enumerate(FR):
    T = i / 30; ch = []; esc = V.seg_of(T)
    for c in f['chars']:
        if c.get('hatOf') or 'who' not in c: continue
        k = c.get('id', c['who']); ft = c['foot']
        if k == 'cn' and esc < 16: k = 'cn_f'
        if ft == 'hatch': x = V.tank_x(T); y = V.HG(x, 0) + 1.7 + (c.get('air') or 0) - (c.get('up', 1) - 1); z = 0
        elif len(ft) == 3: x, y, z = ft
        else: x, z = ft; y = V.HG(x, z) + (c.get('dy') or 0) + (c.get('air') or 0)
        a, b = proy(f['p'], f['l'], f['fov'], [x, y, z]), proy(f['p'], f['l'], f['fov'], [x, y + 2.0, z])
        if a is None or b is None: ch.append(dict(id=k, pie=None if c.get('pivot') and len(ft) == 3 else [round(x, 3), round(z, 3)], bb=None, vis=False, pose='', extra=k in EXTRAS)); continue
        h = abs(a[1] - b[1]); w = .45 * h; cx = (a[0] + b[0]) / 2; bb = [round(cx - w / 2), round(min(a[1], b[1])), round(cx + w / 2), round(max(a[1], b[1]))]
        ch.append(dict(id=k, pie=None if c.get('pivot') and len(ft) == 3 else [round(x, 3), round(z, 3)], bb=bb,   # lanzado por la explosión: vuela, no es un salto de sitio
                        vis=bb[2] > 0 and bb[0] < W and bb[3] > 0 and bb[1] < H, pose=firma(c), extra=k in EXTRAS))
    out.append(dict(t=round(T, 4), ch=ch))
print(json.dumps(dict(fps=30, cortes=[round(V.T0[j], 3) for j in sorted(V.CUTS)], salto_max=.45, frames=out)))
