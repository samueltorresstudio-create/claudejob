"""prev86.py — fotogramas sueltos del 86 para revisar sin renderizar el vídeo entero.
  python3 prev86.py 3.5 4.2 6.0 ... > WS/prev.json      (tiempos en segundos)
  python3 prev86.py r 3.0 8.0 6 > WS/prev.json          (de 3,0 a 8,0 s, 6 por segundo)
  luego: cd WS && FR=prev.json OUTD=prev node render86.js full 4   (los nombres f_xxxxxx son el nº de fotograma del vídeo)
  SCOPE=1 python3 prev86.py … → la pasada de la mira (solo los fotogramas con círculo); se juntan con ins86.py"""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import video86 as V
a = sys.argv[1:]
if a and a[0] == 'r':
    t0, t1, r = float(a[1]), float(a[2]), float(a[3]); ts = [t0 + k / r for k in range(int((t1 - t0) * r) + 1)]
else: ts = [float(x) for x in a]
ii = sorted(set(int(round(t * V.FPS)) for t in ts))
if os.environ.get('SCOPE'): print(json.dumps([V.frame(i, True) for i in ii if V.ins(i / V.FPS)]))
else: print(json.dumps([dict(V.frame(i), idx=i) for i in ii]))
