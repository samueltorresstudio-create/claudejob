# clip83.py — prueba de movimiento v3 del 83: cámaras FLUIDAS (curvas Catmull-Rom con ease, la cámara sigue al tanque con retraso,
# temblor de mano en SHOT) y tanque con peso (arranque suave en scene83: acc). python3 clip83.py > shots_clip83v3.json
import json, math
FPS = 30
SC = {"x0": -14, "v": 1.2, "t0": .6, "spinT": 0.0, "acc": 1.8}
def dist(t):
    u = max(0, t - SC["t0"]); a = SC["acc"]; v = SC["v"]
    return v * (u * u / (2 * a) if u < a else u - a / 2)
def tx(t): return SC["x0"] + dist(t)
ease = lambda u: u * u * (3 - 2 * u)
def cr(P, u):   # Catmull-Rom por tramos, u 0..1 sobre toda la curva
    n = len(P) - 1; f = min(n - 1e-9, u * n); i = int(f); w = f - i
    p0, p1, p2, p3 = P[max(0, i - 1)], P[i], P[i + 1], P[min(n, i + 2)]
    return [.5 * ((2 * b) + (-a + c) * w + (2 * a - 5 * b + 4 * c - d) * w * w + (-a + 3 * b - 3 * c + d) * w ** 3) for a, b, c, d in zip(p0, p1, p2, p3)]
shots = []
def clip(name, t0, dur, path, look, fov, sun, hand=.035, lag=.35):
    N = int(dur * FPS); lx = None
    for k in range(N):
        t = t0 + k / FPS; u = ease(k / (N - 1))
        p = cr(path, u)
        L = look(t)
        if lx is None: lx = L[0]
        lx += (L[0] - lx) * min(1, (1 / FPS) / lag)      # el encuadre sigue al tanque con un poco de retraso (como un operador)
        shots.append({"name": f"{name}_{k:05d}", "t": t, "sc": SC, "sun": sun, "fov": fov(u) if callable(fov) else fov,
                      "p": [p[0] + (tx(t) - SC['x0']) * path_follow[name], p[1], p[2]], "l": [lx, L[1], L[2]], "hand": hand})
path_follow = {}
# 1) lateral bajo: el rotor arranca, el tanque se pone en marcha con peso y la cámara lo acompaña abriéndose; primera mina
path_follow['c1'] = .85
clip('c1', .2, 5.8, [[-5.2, 1.0, 7.4], [-4.8, 1.15, 8.0], [-4.4, 1.3, 8.6], [-4.0, 1.45, 9.2]], lambda t: [tx(t) + 3.2, 1.0, .2], lambda u: 44 - 4 * u, [.3, .2, .93])
# 2) aérea que baja en espiral siguiendo al tanque entre explosiones
path_follow['c2'] = 1.0
clip('c2', 7.6, 4.2, [[-14, 24, 12], [-12, 19, 9], [-10, 15, 6.5], [-9, 12, 4.5]], lambda t: [tx(t) + 3.5, 0, 0], 44, [-.35, .3, .88], hand=.06, lag=.5)
# 3) a ras de suelo por delante: las cadenas vienen hacia la cámara, mina, y la cámara retrocede
path_follow['c3'] = 1.0
clip('c3', 14.2, 3.8, [[-3.6, .45, 3.6], [-3.3, .5, 3.9], [-2.9, .6, 4.2]], lambda t: [tx(t) + 4.0, .9, 0], lambda u: 40 - 4 * u, [.3, .2, .93], hand=.03, lag=.25)
print(json.dumps(shots))
