"""pistas87v4.py WS salida.json — pistas del 87 v4 para comprobador.py --pistas (lee los estados t1–t6 del taller). «cortes» = los 2 de verdad + los pasos tapados (espuma, suelo del avión) donde cambia el sitio."""
import sys, json, math, io, contextlib
WS, OUT = sys.argv[1:3]; sys.argv = ['x']
with contextlib.redirect_stdout(io.StringIO()): import clip87o as O, clip87r as RI
V = O.V; E = O.E; M = O.M; S = []; [S.extend(json.load(open('%s/t%d.json' % (WS, k)))) for k in range(1, 7)]
def proy(p, l, fov, q):
    f = [b - a for a, b in zip(p, l)]; n = math.hypot(*f); f = [x / n for x in f]; r = [-f[2], 0, f[0]]; n = math.hypot(*r) or 1; r = [x / n for x in r]
    u = [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0]]; d = [a - b for a, b in zip(q, p)]; z = sum(a * b for a, b in zip(d, f))
    if z < .15: return None
    k = 960 / math.tan(math.radians(fov / 2)) / z; return [540 + k * sum(a * b for a, b in zip(d, r)), 960 - k * sum(a * b for a, b in zip(d, u))]
out = []; lugar = []; ant = None
for i, s in enumerate(S):
    T = i / 30; ch = []; sitio = (s.get('w'), bool(s.get('ext')), s['p'][1] < -.3 if s.get('w') == 'barco' else False)
    if ant is not None and sitio != ant: lugar.append(round(T, 3))
    ant = sitio
    for c in s.get('chars', []):
        if c['id'] == 'gorra': continue
        f = c['foot']; a, b = proy(s['p'], s['l'], s['fov'], f), proy(s['p'], s['l'], s['fov'], [f[0], f[1] + 1.8, f[2]])
        if not a or not b: continue
        h = abs(a[1] - b[1]); w = .25 * h; bb = [round(min(a[0], b[0]) - w), round(min(a[1], b[1])), round(max(a[0], b[0]) + w), round(max(a[1], b[1]))]
        vuela = c['id'] in ('ca7', 'cw', 'mr', 'vg') and T > O.K5.B or s.get('w') == 'barco' and c['id'] in ('pi', 'cp')       # el avión cruza volando; la explosión los lanza: no es un salto de sitio
        ch.append(dict(id=c['id'], pie=None if vuela else [round(f[0], 3), round(f[2], 3)], bb=bb, vis=not (c['id'] in ('pi', 'cp') and E.TREL + .9 < T < E.ABA) and bb[2] > 0 and bb[0] < 1080 and bb[3] > 0 and bb[1] < 1920, extra=c['id'] in ('cw', 'mr', 'vg'),
                       pose=json.dumps([c.get(k) for k in ('face', 'reach', 'pose', 'lean', 'head', 'look', 'air', 'talk', 'runW')])))
    out.append(dict(t=round(T, 4), ch=ch))
print('cambios de sitio', lugar, 'cortes', V.CUT1, V.CUT2)
json.dump(dict(fps=30, cortes=sorted(set([round(V.CUT1, 3), round(V.CUT2, 3)] + lugar)), salto_max=.35, frames=out), open(OUT, 'w')); print(len(out))
