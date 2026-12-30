# pistas87.py salida.json — para comprobador.py --pistas: caja en pantalla, pies y pose de cada personaje en cada fotograma
import sys, json, math
import video87 as V
def cam(s):
    p, l = s['p'], s['l']; f = [b - a for a, b in zip(p, l)]; n = math.hypot(*f); f = [x / n for x in f]
    r = [-f[2], 0, f[0]]; n = math.hypot(*r) or 1; r = [x / n for x in r]; u = [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0]]
    k = 960 / math.tan(math.radians(s['fov'] / 2)); d = lambda a, b: sum(x * y for x, y in zip(a, b))
    def P(q):
        v = [a - b for a, b in zip(q, p)]; z = d(v, f); return (540 + k * d(v, r) / z, 960 - k * d(v, u) / z, z) if z > .05 else None
    return P, k
out = []; S = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else None
for i in range(round(V.TOT * 30)):
    t = i / 30; s = S[i] if S else V.state(t); P, k = cam(s); av = V.av_pos(t) if t < V.CUT1 else None; ch = []
    for c in s.get('chars', []):
        H = c.get('H', 1.8); a = P(c['foot']); b = P([c['foot'][0], c['foot'][1] + H, c['foot'][2]])
        if not a or not b: continue
        w = .28 * abs(a[1] - b[1]) + 1; bb = [min(a[0], b[0]) - w, min(a[1], b[1]), max(a[0], b[0]) + w, max(a[1], b[1])]
        vis = bb[2] > 0 and bb[0] < 1080 and bb[3] > 0 and bb[1] < 1920 and c['foot'][1] + H * 1.3 > .2   # por debajo del agua no se ve
        base = av if av and c['id'] in ('pi', 'cp') else None; volando = V.T_BOOM <= t <= V.T_CAI + .1 or (t > V.T_BOOM and c['id'] in ('pi', 'cp'))
        pie = None if volando else [round(c['foot'][0] - (base[0] if base else 0), 3), round(c['foot'][2] - (base[2] if base else 0), 3)]
        pose = json.dumps([c.get('pose'), c.get('face'), c.get('look'), c.get('talk'), c.get('lean'), c.get('rot'), c.get('foot'), c.get('blink')])
        ch.append(dict(id=c['id'], vis=vis, bb=[round(x) for x in bb], pie=pie, pose=pose))
    out.append(dict(t=round(t, 3), ch=ch))
json.dump(dict(cortes=[V.CUT1, V.CUT2, round(V.T_BOOM, 3), round(V.T_BOOM + .034, 3)], frames=out, salto_max=.35), open(sys.argv[1], 'w'))
A = {}
for f in out:
    ids = [c['id'] for c in f['ch'] if c['vis'] and (c['bb'][3] - c['bb'][1]) > 250]; A['con'] = A.get('con', 0) + bool(ids)
print('fotogramas', len(out), '· con personaje de tamaño visible: %.0f %%' % (100 * A['con'] / len(out))); print('ids', sorted({c['id'] for f in out for c in f['ch']}))
prev = {}
for f in out:
    cur = {c['id']: c for c in f['ch'] if c['vis']}
    for k in set(cur) ^ set(prev): print(f['t'], '+' if k in cur else '-', k, (cur.get(k) or prev[k])['bb'])
    prev = cur
