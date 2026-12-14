"""prev86.py — fotogramas sueltos del 86 para revisar sin renderizar el vídeo entero.
  python3 prev86.py 3.5 4.2 6.0 ... > WS/prev.json      (tiempos en segundos)
  python3 prev86.py r 3.0 8.0 6 > WS/prev.json          (de 3,0 a 8,0 s, 6 por segundo)
  luego: cd WS && FR=prev.json OUTD=prev node render86.js full 4   (los nombres f_000000… siguen el orden de la lista)"""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import video86 as V
a = sys.argv[1:]
if a and a[0] == 'r':
    t0, t1, r = float(a[1]), float(a[2]), float(a[3]); ts = [t0 + k / r for k in range(int((t1 - t0) * r) + 1)]
else: ts = [float(x) for x in a]
print(json.dumps([dict(V.frame(int(round(t * V.FPS))), name=f"t{t:06.2f}") for t in ts]))
