#!/usr/bin/env python3
# video108.py — VÍDEO ENTERO del 108 «El mismo cajero» (sin voz: tiempos calculados; con voz, voz108.json = [[ini, fin, palabra, línea]…] en esta carpeta).
# python3 video108.py frames | words | plan | key "t1,t2,…" [sub] | rango "f0-f1/paso,…" [sub]
# Una sola calle y dos cortes. escenas108.py + escenas108_a.py + escenas108_b.py = qué hace cada uno; aquí, el motor: guion, cámara, muelles.
import json, math, sys, os, re, random
FPS = 30; pi = math.pi; rad = math.radians; AQUI = os.path.dirname(os.path.abspath(__file__))
def ss(a, b, x): t = max(0, min(1, (x - a) / (b - a))) if b != a else float(x >= a); return t * t * (3 - 2 * t)
def lin(a, b, x): return max(0, min(1, (x - a) / (b - a)))
def eo(u, n=3): u = max(0, min(1, u)); return 1 - (1 - u) ** n
def mix(a, b, k): return [x + (y - x) * k for x, y in zip(a, b)] if isinstance(a, (list, tuple)) else a + (b - a) * k
def H(i, s=0): return random.Random(i * 7919 + s * 104729).random()
def N(x, s): return (math.sin(x + s * 1.7) + .6 * math.sin(x * 2.3 + s * 3.1) + .3 * math.sin(x * 4.1 + s * .7)) / 1.9
def back(u, k=1.9): u = max(0, min(1, u)) - 1; return u * u * ((k + 1) * u + k) + 1
def hop(u): return math.sin(pi * max(0, min(1, u)))
def golpe(t, t0, k=8, w=22): return math.exp(-(t - t0) * k) * math.cos((t - t0) * w) if t >= t0 else 0
def visto(t, a, b): return a <= t < b
def st(t, K):   # valor por escalones: el último cuya hora ya ha pasado (los muelles lo hacen gesto)
    if not isinstance(K, list) or not K or not isinstance(K[0], tuple): return K
    v = K[0][1]
    for a, x in K:
        if t >= a: v = x
    return v
def kl(t, K):   # llaves con velocidad continua (Hermite monótono); valores sueltos o listas
    if isinstance(K[0][1], (list, tuple)): return [kl(t, [(a, v[i]) for a, v in K]) for i in range(len(K[0][1]))]
    n = len(K); T = [k[0] for k in K]; X = [k[1] for k in K]
    if t <= T[0]: return X[0]
    if t >= T[-1]: return X[-1]
    d = [(X[i + 1] - X[i]) / (T[i + 1] - T[i]) for i in range(n - 1)]; m = [0] + [0 if d[i - 1] * d[i] <= 0 else 2 * d[i - 1] * d[i] / (d[i - 1] + d[i]) for i in range(1, n - 1)] + [0]
    i = max(j for j in range(n - 1) if T[j] <= t); h = T[i + 1] - T[i]; u = (t - T[i]) / h; return (2 * u ** 3 - 3 * u * u + 1) * X[i] + (u ** 3 - 2 * u * u + u) * h * m[i] + (3 * u * u - 2 * u ** 3) * X[i + 1] + (u ** 3 - u * u) * h * m[i + 1]
r3 = lambda v: [round(x, 4) for x in v]
# ================= guion: (texto, segundos, pausas tras la palabra n, hueco tras la frase) =================
LINES = [      # guion v6 del 108, aprobado; con su MP3 mandan los tiempos de voz108.json
 ("Robó el mismo cajero diecinueve veces… y siempre lo devolvió.", 3.3, {}, .30),
 ("Está en la puerta de un estadio, es el único sin comisión, y antes de cada partido desaparece.", 6.0, {}, .30),
 ("Al acabar, vuelve… con los treinta mil euros dentro.", 3.0, {}, .30),
 ("El jefe está desesperado, pero el vigilante no ve el problema:", 3.7, {}, .30),
 ("«No falta dinero, no falta cajero… ¿Dónde está el robo?»", 3.3, {}, .30),
 ("El jefe lo encadena a una farola… y un camión se lleva las dos cosas.", 5.0, {}, .30),
 ("La farola vuelve con la bombilla nueva.", 2.3, {}, .30),
 ("Le esconde un localizador, lo sigue hasta un garaje… y cuando llega, el cajero ya ha vuelto.", 5.7, {}, .30),
 ("Con el localizador cargado.", 1.3, {}, .30),
 ("Entonces lo empotra en la pared, y el día de la final el cajero sigue ahí.", 5.3, {}, .30),
 ("El jefe baila.", 1.0, {}, .30),
 ("Hasta que empiezan a caer baños.", 2.0, {}, .30),
 ("Ocho baños portátiles en fila, delante del cajero.", 2.7, {}, .30),
 ("El vigilante ya está usando uno.", 2.0, {}, .30),
 ("En los puestos solo aceptan efectivo… y el único cajero que queda está enfrente.", 4.7, {}, .30),
 ("Ese cobra diez euros.", 1.3, {}, .30),
 ("Trescientas personas en la cola, tres mil euros.", 2.7, {}, .30),
 ("Al acabar el partido, la dueña viene a rellenarlo… en el camión de siempre.", 4.7, {}, .30),
 ("No robaba el dinero… robaba la cola.", 2.3, {}, .30),
 ("El vigilante la saluda:", 1.3, {}, .30),
 ("«¡Mire, jefe! La señora que siempre nos lo devuelve.»", 3.0, {}, .30)]
def reparte(txt, t0, d, l, pa):
    ws = txt.split(); peso = [len(re.sub(r"\W", "", w)) ** .75 + 1.1 + (2.6 if w[-1] in "….:»" or w.endswith("!»") else 1.2 if w[-1] in ",?" else 0) for w in ws]; k = d / sum(peso); out = []; t = t0
    for j, (w, p) in enumerate(zip(ws, peso)): out.append([round(t, 3), round(t + p * k * .92, 3), w, l]); t += p * k + pa.get(j, 0)
    return out, t
RITMO = .93      # 1 = más lento; con la voz de verdad no se usa
WORDS = []; T0 = []; t = .10
AL = os.path.join(AQUI, "voz108.json")
if os.path.exists(AL):
    WORDS = json.load(open(AL)); T0 = [min(w[0] for w in WORDS if w[3] == l) for l in range(len(LINES))]
else:
    for l, (txt, d, pa, g) in enumerate(LINES): T0.append(t); o, t = reparte(txt, t, d * RITMO, l, {a: b * RITMO for a, b in pa.items()}); WORDS += o; t += g * RITMO
_n = lambda s: re.sub(r"[^a-záéíóúñ]", "", s.lower())
def tw(l, w, k=0, fin=False): L = [x for x in WORDS if x[3] == l - 1 and _n(x[2]) == _n(w)]; return L[k][1 if fin else 0]      # l = número de frase, desde 1
def ini(l): return T0[l - 1]
def ult(l): return [x for x in WORDS if x[3] == l - 1][-1][1]
TOT = round((WORDS[-1][1] + .62) * FPS) / FPS; NF = round(TOT * FPS)
exec(open(os.path.join(AQUI, "motor108.py")).read())
exec(open(os.path.join(AQUI, "escenas108.py")).read())
if __name__ == "__main__":
    m = sys.argv[1]; con = lambda F: [dict(f, sub=subt(f["t"]) or None) for f in F] if "sub" in sys.argv else F
    if m == "words": print(json.dumps(WORDS, ensure_ascii=False))
    elif m == "plan":
        print("TOT", TOT, "fotogramas", NF); [print(l + 1, round(a, 2), LINES[l][0]) for l, a in enumerate(T0)]; print({k: round(v, 2) for k, v in globals().items() if k.startswith("T_") and isinstance(v, (int, float))})
    elif m == "frames": print(json.dumps(con(todos())))
    elif m == "key": T_ = con(todos()); print(json.dumps([dict(T_[min(NF - 1, round(float(x) * FPS))], name=f"t{float(x):06.3f}") for x in sys.argv[2].split(",")]))
    elif m == "rango":
        T_ = con(todos()); Q = [q for a in sys.argv[2].split(",") for r, p in [a.split("/")] for x, y in [map(int, r.split("-"))] for q in range(x, y + 1, int(p))]; print(json.dumps([dict(T_[min(NF - 1, q)], name=f"f{q:06d}") for q in Q]))
