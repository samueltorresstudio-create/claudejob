"""Prueba de cámaras: python3 cand88.py 't|px,py,pz|lx,ly,lz|fov;...' > WS/cand.json  (cada fotograma con la cámara pedida)"""
import sys, json, io, contextlib
with contextlib.redirect_stdout(io.StringIO()): import video88 as V
out = []
for k, it in enumerate(sys.argv[1].split(';')):
    t, p, l, f = it.split('|'); s = V.state(float(t))
    s['p'] = [float(x) for x in p.split(',')]; s['l'] = [float(x) for x in l.split(',')]; s['fov'] = float(f); s['idx'] = k; out.append(s)
json.dump(out, sys.stdout, separators=(',', ':'))
