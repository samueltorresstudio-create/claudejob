"""Comprueba sin renderizar dónde cae cada personaje en pantalla (x de -1 a 1; |x|>.75 = en el borde o fuera).
Uso: python3 encuadre83.py   (lee clip83.frame)"""
import math, sys
sys.argv = ['x', '30']; sys.path.insert(0, '.')
import clip83 as C, video83 as V
def scr(p, l, fov, q):
    f = [l[i] - p[i] for i in range(3)]; n = math.sqrt(sum(x * x for x in f)); f = [x / n for x in f]
    r = [-f[2], 0, f[0]]; rn = math.hypot(r[0], r[2]); r = [r[0] / rn, 0, r[2] / rn]
    u = [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0]]
    d = [q[i] - p[i] for i in range(3)]; z = sum(d[i] * f[i] for i in range(3))
    if z <= 0: return None
    th = math.tan(math.radians(fov / 2)); return (sum(d[i] * r[i] for i in range(3)) / z / (th * 9 / 16), sum(d[i] * u[i] for i in range(3)) / z / th)
bad = 0
for k in range(0, int(C.TOT * 30), 3):
    s = C.frame(k / 30); row = []
    for c in s["chars"]:
        x, z = c["foot"][0], c["foot"][1]; q = [x, 2.0, z]   # cabeza aprox.
        v = scr(s["p"], s["l"], s["fov"], q)
        tag = "FUERA" if v is None or abs(v[0]) > .75 else ""
        if tag: bad += 1
        row.append(f'{c["who"]}:{"—" if v is None else f"{v[0]:+.2f}"}{tag}')
    print(f'{k/30:5.2f}  ' + '  '.join(row))
print("problemas:", bad)
