"""pistas90.py TALLER salida.json → pistas del vídeo para comprobador.py --pistas (lee TALLER/frV.json)"""
import sys, json, math
import video90 as W
from encuadre90 import proyecta
from suelo90 import gy
HH = dict(pi=1.80, vb=1.70, hz=1.94, me=1.88, ay=1.52)
def pt(f, T):
    if isinstance(f, dict):
        t = next(q for q in T if q['id'] == f['tq']); a = t.get('ry', 0) + (t.get('tur', 0) if f['en'] == 'torre' else 0); x, y, z = f['p']; return [t['p'][0] + x * math.cos(a) + z * math.sin(a), t['p'][1] + y, t['p'][2] - x * math.sin(a) + z * math.cos(a)]
    return f if len(f) == 3 else [f[0], gy(*f), f[1]]
S = json.load(open(sys.argv[1] + '/frV.json')); out = []
for s in S:
    ch = []
    for c in s['chars']:                                                       # enterrado entero tras la loma = no se ve
        if c.get('hatOf'): continue
        f = pt(c['foot'], s['tanks']); y = f[1] + (c.get('air') or 0); H = HH[c['who']]; a = proyecta(s['p'], s['l'], s['fov'], [f[0], y, f[2]]); b = proyecta(s['p'], s['l'], s['fov'], [f[0], y + H * 1.1, f[2]])
        if not a or not b: continue
        w = .22 * abs(a[1] - b[1]); bb = [round(min(a[0], b[0]) - w), round(min(a[1], b[1])), round(max(a[0], b[0]) + w), round(max(a[1], b[1]))]
        ch.append(dict(id=c['id'], pie=[round(f[0], 3), round(f[2], 3)], bb=bb, vis=y + H > gy(f[0], f[2]) and bb[2] > 0 and bb[0] < 1080 and bb[3] > 0 and bb[1] < 1920, extra=c['who'] in ('me', 'ay'), pose=json.dumps([c.get(k) for k in ('face', 'reach', 'pose', 'lean', 'head', 'look', 'air', 'talk', 'runW')])))
    out.append(dict(t=round(s['idx'] / 30, 4), ch=ch))
json.dump(dict(fps=30, cortes=[W.CUT1, W.CUT2] + [math.ceil(b * 30) / 30 for b in W.SW], salto_max=.35, frames=out), open(sys.argv[2], 'w')); print(len(out))
