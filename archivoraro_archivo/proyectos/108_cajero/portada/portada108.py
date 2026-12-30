# portada108.py — portada del 108: python3 portada108.py salida.json ; PJN=1 TRAZO=1 node stills.js salida.json carpeta
# Desde portada/: bash ../three/sync.sh TALLER; cp portada108.py TALLER/; python3 TALLER/portada108.py estado.json; cd TALLER; PJN=1 TRAZO=1 node stills.js <ruta>/estado.json salida
import sys, json, os
AQ = os.path.dirname(os.path.abspath(__file__)); b = open(AQ + '/boc108.py').read()
_out = sys.argv[1]; sys.argv = [AQ + '/boc108.py', _out]
exec(b[:b.index("# 1 · F0")])
def ella(C, P, ry, inc, cara='k_contento', look=(0, 0), **k):
    a, c = carro(P, ry, inc); dx, dz = math.sin(ry), math.cos(ry)
    f = [P[0] - 1.69 * dx, 0, P[2] - 1.69 * dz + .1]; lg = dict(hip=[0, 6], L=[-135, 0], R=[125, -75], rotL=0, rotR=32, kneeOut=.22)
    return per(C, 'la', f, ('w', a), ('w', c), cara, look, lean=-7, legIK=lg, oL=NADA, oR=NADA, cad=-18, n=dict(tilt=-5), zBias=.75, **k)
def vigi(C, foot): return per(C, 'vi', foot, ('l', -.62, 1.78), ('l', .36, 1.05), 'k_contento', (.5, 0), oL=O('manaza', 1.0, -10, v=1), oR=O('bocadillo', .8, 8), n=dict(tilt=8))
def jefe(C, foot): return per(C, 'je', foot, ('l', -.62, 1.75), ('l', .62, 1.75), 'k_susto', (-.8, .3), lean=4, n=dict(tilt=-8))
def cov(nombre, p, l, fov, P, ry, inc, cara='k_contento', look=(0, 0), extra=lambda C: [], **k):
    plano(nombre, p, l, fov, lambda C: [ella(C, P, ry, inc, cara, look)] + extra(C), solE=0, hide=['cajeroRojo'], carretilla=dict(p=P, ry=ry, incl=inc, rueda=.7), cajero=dict(en='carretilla', ry=1.57), palotes=0, **k)
P = [-2.55, 0, 10.9]
def c2(n, camy, ly, fov, dx, v=None, j=None, cara='k_guinio', ry=.22, z=15.3, **k):
    cov(n, (-1.45+dx, camy, z), (-1.75+dx, ly, 10.8), fov, P, -pi / 2 + ry, 22, cara, (.2, 0), extra=lambda C: ([vigi(C, v)] if v else []) + ([jefe(C, j)] if j else []), **k)
c2('portada_108', 3.3, 1.75, 45, .20, v=[-1.66, -.14, 7.0], z=15.2)
json.dump(ST, open(_out, 'w'))
