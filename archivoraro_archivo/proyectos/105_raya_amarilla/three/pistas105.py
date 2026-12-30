#!/usr/bin/env python3
"""Pistas del 105 para el comprobador (--pistas) y medidor. python3 pistas105.py fV.json > pistas105.json
Avisa por la salida de errores de: saltos de sitio (> 0,35 m en un fotograma), tirones de manos o de cabeza, personajes quietos > 0,7 s, ratos sin nadie y caras bajo el subtítulo."""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import video105 as V; M = V
F = json.load(open(sys.argv[1])); W, H = 1080, 1920; err = lambda *a: print(*a, file=sys.stderr); out = []; SUBY = 1410
CORTES = [V.T_MEM, V.T_V12]      # no son cortes de cámara: aquí el retrovisor llena la pantalla y se entra (y se sale) del recuerdo
for i, s in enumerate(F):
    cam = list(s['p']) + list(s['l']) + [s['fov'], s['roll']]; ch = []
    for c in s['chars']:
        if 'svgx' in c or 'pose' not in c: continue
        p = M.P3(c['foot'], c.get('air', 0)); a = M.pr(cam, p); b = M.pr(cam, [p[0], p[1] + c['H'], p[2]])
        if a[2] < .2: continue
        h = math.hypot(a[0] - b[0], a[1] - b[1]); cx = (a[0] + b[0]) / 2; bb = [round(cx - .27 * h), round(a[1] - 1.45 * h), round(cx + .27 * h), round(a[1])]; vis = bb[2] > 0 and bb[0] < W and bb[3] > 0 and bb[1] < H
        v = [*c['pose']['L']['d'], *c['pose']['R']['d'], c.get('lean', 0) * 12, c.get('n', {}).get('bend', 0) * 2, c.get('n', {}).get('hr', 0) * 12]
        ch.append(dict(id=c['id'], pie=p, bb=bb, vis=vis, pose=json.dumps(v + [c['face']]), extra=False, v=v, cara=c['face'], h=h, cab=(cx, a[1] - 1.17 * h)))
    # no se ve: la cámara barre (> 0,75 m por fotograma, imagen movida) o lo tapa del todo otro personaje que está delante
    ba = i and math.dist(s['p'], F[i - 1]['p']) > .75
    for c in ch:
        b = c['bb']; de = [q['bb'] for q in ch if q is not c and q['h'] > c['h'] * 1.03]
        if ba or any(q[0] - .05 * (q[2] - q[0]) <= b[0] and b[2] <= q[2] + .05 * (q[2] - q[0]) and q[1] <= b[1] + .02 * c['h'] for q in de): c['vis'] = False
    # 28-12: tapado por el furgón (el rayo de la cámara a la cabeza atraviesa la caja): no se ve, así que ni aparece ni desaparece
    v = s.get('furgon')
    if isinstance(v, dict) and v.get('p'):
        ry = v.get('ry') or 0; loc = lambda q: ((q[0] - v['p'][0]) * math.cos(ry) - (q[2] - v['p'][2]) * math.sin(ry), (q[0] - v['p'][0]) * math.sin(ry) + (q[2] - v['p'][2]) * math.cos(ry), q[1] - v['p'][1])
        for c in ch:
            A_, B_ = loc(s['p']), loc([c['pie'][0], c['pie'][1] + 1.3, c['pie'][2]])
            pts = [[a_ + (b_ - a_) * k / 40 for a_, b_ in zip(A_, B_)] for k in range(1, 40)]
            if not (abs(B_[0]) < 3.2 and abs(B_[1]) < 1.2) and any(abs(x) < 3.1 and abs(z) < 1.1 and .5 < y < 2.8 for x, z, y in pts): c['vis'] = False
    out.append(dict(t=round(i / 30, 4), ch=ch))
def tramos(L):
    r = []
    for k in L:
        if r and k - r[-1][1] <= 2: r[-1][1] = k
        else: r.append([k, k])
    return ' '.join(f'{a}-{b}({a / 30:.1f}s)' for a, b in r)
sal, man = {}, {}
for i in range(1, len(out)):
    P = {c['id']: c for c in out[i - 1]['ch']}; Q = {c['id']: c for c in out[i - 2]['ch']} if i > 1 else {}
    for c in out[i]['ch']:
        q = P.get(c['id'])
        if not q or not c['vis'] or not q['vis']: continue
        if math.dist(c['pie'], q['pie']) > .35: sal.setdefault(c['id'], []).append(i)
        for k, n in ((0, 'L'), (2, 'R')):
            d = math.hypot(c['v'][k] - q['v'][k], c['v'][k + 1] - q['v'][k + 1])
            if d * c['h'] / 1700 > 200 and d > 480: man.setdefault(c['id'] + '.' + n, []).append(i)
        if abs(c['v'][6] - q['v'][6]) > 12 * 15: man.setdefault(c['id'] + '.cabeza', []).append(i)
for k, L in sal.items(): err('SALTO', k, tramos(L))
for k, L in man.items(): err('TIRÓN', k, tramos(L))
qui, pocos, baj = {}, [], {}
for i in range(len(out) - 21):
    for c in out[i]['ch']:
        S = [next((q for q in f['ch'] if q['id'] == c['id']), None) for f in out[i:i + 22]]
        if c['vis'] and c['h'] > 260 and all(q and q['vis'] for q in S) and max(max(q['v'][j] for q in S) - min(q['v'][j] for q in S) for j in range(7)) < 30 and len({q['cara'] for q in S}) == 1 and max(math.dist(q['pie'], c['pie']) for q in S) < .05: qui.setdefault(c['id'], []).append(i)
for i, f in enumerate(out):
    g = [c for c in f['ch'] if c['vis'] and 60 < c['cab'][0] < 1050 and c['cab'][1] > 0]
    if not any(c['h'] > 400 for c in g): pocos.append(i)
    for c in g:
        if c['h'] > 400 and abs(c['cab'][1] - SUBY) < .17 * c['h'] + 45 and abs(c['cab'][0] - 540) < 420: baj.setdefault(c['id'], []).append(i)
for k, L in qui.items(): err('QUIETO', k, tramos(L))
for k, L in baj.items(): err('CARA EN EL SUBTÍTULO', k, tramos(L))
err('SIN NADIE GRANDE', tramos(pocos), f'· {len(pocos) / 30:.1f} s de {len(out) / 30:.1f}')
for f in out:
    for c in f['ch']: [c.pop(k) for k in ('v', 'h', 'cab', 'cara')]
co = sorted({k for t in CORTES for k in (round(int(t * 30 + .5) / 30, 4),)})
print(json.dumps(dict(fps=30, cortes=co, salto_max=.35, frames=out)))
