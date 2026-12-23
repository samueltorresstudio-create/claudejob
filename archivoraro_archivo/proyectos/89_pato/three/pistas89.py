"""pistas89.py TALLER salida.json → pistas del vídeo completo para comprobador.py --pistas (lee TALLER/frV.json)"""
import sys, json
import video89 as W
from encuadre89 import proyecta
S = json.load(open(sys.argv[1] + '/frV.json')); out = []
for s in S:
    ch = []
    for c in s['chars']:
        if c.get('hatOf'): continue
        f = c['foot']; f = f if len(f) == 3 else [f[0], 0, f[1]]; y = f[1] + (c.get('air') or 0); H = W.Q.HH[c['who']]; a = proyecta(s['p'], s['l'], s['fov'], [f[0], y, f[2]]); b = proyecta(s['p'], s['l'], s['fov'], [f[0], y + H * 1.1, f[2]])
        if not a or not b: continue
        w = .22 * abs(a[1] - b[1]); bb = [round(min(a[0], b[0]) - w), round(min(a[1], b[1])), round(max(a[0], b[0]) + w), round(max(a[1], b[1]))]
        ch.append(dict(id=c['id'], pie=[round(f[0], 3), round(f[2], 3)], bb=bb, vis=f[1] > -.7 and bb[2] > 0 and bb[0] < 1080 and bb[3] > 0 and bb[1] < 1920, extra=c['who'][0] in 'vb', pose=json.dumps([c.get(k) for k in ('face', 'reach', 'pose', 'lean', 'head', 'look', 'air', 'talk', 'runW')])))
    out.append(dict(t=round(s['idx'] / 30, 4), ch=ch))
json.dump(dict(fps=30, cortes=W.CORTES, salto_max=.35, frames=out), open(sys.argv[2], 'w')); print(len(out))
