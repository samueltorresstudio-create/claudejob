# Herramientas de animación del 89: curvas con anticipación, exceso y asentamiento; cámara de una sola curva; golpes de maza; escopeta con muelle.
import math, bisect
def cl(x, a=0., b=1.): return max(a, min(b, x))
def ss(a, b, x): t = cl((x - a) / (b - a)); return t * t * (3 - 2 * t)
def lin(a, b, x): return cl((x - a) / (b - a))
def mix(a, b, k): return [x + (y - x) * k for x, y in zip(a, b)] if isinstance(a, (list, tuple)) else a + (b - a) * k
def add(a, b, k=1.): return [x + y * k for x, y in zip(a, b)]
def N(t, sd=0.): return .5 * math.sin(t * 1.7 + sd) + .3 * math.sin(t * 2.9 + sd * 1.3) + .2 * math.sin(t * 4.3 + sd * 2.1)
def back(u, s=1.7): u = cl(u); return 1 + (s + 1) * (u - 1) ** 3 + s * (u - 1) ** 2            # llega, se pasa y vuelve
def vib(t, t0, amp, f=40, k=8): x = t - t0; return amp * math.exp(-k * x) * math.sin(f * x) if x > 0 else 0.
def kf(K, t):
    """claves [(t, valor, dur, tipo)]: en t EMPIEZA a ir hacia el valor durante dur; tipo 'b' = se pasa y vuelve, 's' = suave, 'a' = acelera (cae)"""
    v = K[0][1]
    for k in K[1:]:
        t0, x, d = k[0], k[1], k[2] if len(k) > 2 else .25; ty = k[3] if len(k) > 3 else 's'
        if t < t0: break
        u = cl((t - t0) / d); v = mix(v, x, back(u) if ty == 'b' else u * u if ty == 'a' else u * u * (3 - 2 * u))
    return v
def bota(t, t0, h, d=.2, r=.35):                                                                 # salto que rebota cada vez menos
    x = t - t0
    if x < 0: return 0.
    for _ in range(4):
        if x < d: return 4 * h * (x / d) * (1 - x / d)
        x -= d; h *= r; d *= math.sqrt(r)
    return 0.
def camara(K, t):
    """Catmull-Rom sobre (t, p, l, fov[, 1]): una sola curva, sin parones; con el 1 final la cámara se PARA en esa clave"""
    T = [k[0] for k in K]; V = [list(k[1]) + list(k[2]) + [k[3]] for k in K]; t = cl(t, T[0], T[-1]); i = min(max(bisect.bisect_right(T, t) - 1, 0), len(T) - 2)
    g = lambda j: V[max(0, min(len(V) - 1, j))]; tg = lambda j: T[max(0, min(len(T) - 1, j))]
    h = T[i + 1] - T[i]; u = (t - T[i]) / h; m = lambda j: [(x - y) / max(1e-6, tg(j + 1) - tg(j - 1)) for x, y in zip(g(j + 1), g(j - 1))]
    a, b = [[0] * 7 if len(K[j]) > 4 else m(j) for j in (i, i + 1)]; u2, u3 = u * u, u ** 3
    r = [(2*u3-3*u2+1)*g(i)[q] + (u3-2*u2+u)*h*a[q] + (-2*u3+3*u2)*g(i+1)[q] + (u3-u2)*h*b[q] for q in range(7)]
    return r[:3], r[3:6], r[6]
def cara(K, t):
    f0 = prev = K[0][1]; tc = -9
    for k, f in K:
        if t >= k: prev, f0, tc = f0, f, k
    return dict(face=f0, faceFrom=prev, faceU=round((t - tc) / .16, 3)) if t - tc < .16 and prev != f0 else dict(face=f0)
def palabras(txt, a, b, li):
    W = txt.split(); w = [len(x.strip('«»¡!¿?,.…')) + 2.2 + (4 if x[-1] in '…:.' or x.endswith('»') else 1.5 if x[-1] == ',' else 0) for x in W]; s = sum(w); out = []; t = a
    for x, k in zip(W, w): d = (b - a) * k / s; out.append([round(t, 3), round(t + d * .9, 3), x, li]); t += d
    return out
