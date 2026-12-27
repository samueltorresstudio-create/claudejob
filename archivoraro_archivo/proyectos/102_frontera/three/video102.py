#!/usr/bin/env python3
# video102.py — VÍDEO ENTERO del 102 «La frontera» (sin voz: tiempos calculados; con voz, voz102.json = [[ini, fin, palabra, línea]…] en esta carpeta).
# python3 video102.py frames | words | plan | key "t1,t2,…" [sub] | rango "f0-f1/paso,…" [sub]
# Un solo mundo y una sola toma (0 cortes): la cámara viaja por la raya. escenas102.py = qué hace cada uno; aquí, el motor: guion, cámara, muelles.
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
LINES = [      # guion v2 (27-12-2026)
 ("Cada noche, un hombre mueve la frontera de su país… un metro.", 4.15, {8: .16}, .28),
 ("La primera noche nadie lo nota, porque una frontera son cuatro palos y una cuerda.", 4.55, {5: .10}, .36),
 ("Pero a la semana, una vaca necesita pasaporte.", 2.75, {}, .34),
 ("Y al mes, la raya parte una casa: cenan en un país… y tienen el baño en el otro.", 5.1, {7: .26, 11: .16}, .26),
 ("«¿Motivo del viaje?» «¡Que me hago pis!»", 2.4, {2: .42}, .50),
 ("Los guardias avisan al general, que mira el mapa y se parte de risa: «¿Que el país… camina?»", 5.5, {4: .10, 13: .55}, .40),
 ("Así que ponen focos, perros y alambradas, pero cada mañana, un metro más.", 4.25, {6: .14}, .26),
 ("Entonces el mejor guardia se sienta encima toda la noche… y amanece en el extranjero, con silla y todo.", 5.6, {9: .52, 13: .30}, .22),
 ("Lo detienen por no llevar papeles.", 2.1, {}, .55),
 ("Pero… ¿para qué?", 1.15, {0: .28}, .62),
 ("Trescientas noches después, la raya se traga una cárcel, y un preso se despierta en otro país… donde no ha hecho nada.", 6.7, {2: .15, 8: 1.05, 16: .34}, .52),
 ("Lo sueltan, le piden perdón y le devuelven el cinturón.", 3.25, {}, .34),
 ("Resulta que el hombre de la frontera es su hermano.", 2.75, {}, .34),
 ("Como no podía sacarlo de la cárcel… sacó la cárcel del país.", 3.5, {6: .20}, .36),
 ("Pero a la semana, su hermano no ha fregado ni un plato.", 3.2, {}, .34),
 ("Y esa noche, el hombre vuelve a salir… hacia el otro lado.", 3.5, {2: .36, 7: .22}, .10)]
def reparte(txt, t0, d, l, pa):
    ws = txt.split(); peso = [len(re.sub(r"\W", "", w)) ** .75 + 1.1 + (2.6 if w[-1] in "….:»" or w.endswith("!»") else 1.2 if w[-1] in ",?" else 0) for w in ws]; k = d / sum(peso); out = []; t = t0
    for j, (w, p) in enumerate(zip(ws, peso)): out.append([round(t, 3), round(t + p * k * .92, 3), w, l]); t += p * k + pa.get(j, 0)
    return out, t
RITMO = .955      # 1 = más lento; con la voz de verdad no se usa
WORDS = []; T0 = []; t = .10
AL = os.path.join(AQUI, "voz102.json")
if os.path.exists(AL):
    WORDS = json.load(open(AL)); T0 = [min(w[0] for w in WORDS if w[3] == l) for l in range(len(LINES))]
else:
    for l, (txt, d, pa, g) in enumerate(LINES): T0.append(t); o, t = reparte(txt, t, d * RITMO, l, {a: b * RITMO for a, b in pa.items()}); WORDS += o; t += g * RITMO
_n = lambda s: re.sub(r"[^a-záéíóúñ]", "", s.lower())
def tw(l, w, k=0, fin=False): L = [x for x in WORDS if x[3] == l - 1 and _n(x[2]) == _n(w)]; return L[k][1 if fin else 0]      # l = número de frase, desde 1
def ini(l): return T0[l - 1]
def ult(l): return [x for x in WORDS if x[3] == l - 1][-1][1]
TOT = round((WORDS[-1][1] + .42) * FPS) / FPS; NF = round(TOT * FPS)
exec(open(os.path.join(AQUI, "motor102.py")).read())
exec(open(os.path.join(AQUI, "escenas102.py")).read())
if __name__ == "__main__":
    m = sys.argv[1]; con = lambda F: [dict(f, sub=subt(f["t"]) or None) for f in F] if "sub" in sys.argv else F
    if m == "words": print(json.dumps(WORDS, ensure_ascii=False))
    elif m == "plan":
        print("TOT", TOT, "fotogramas", NF); [print(l + 1, round(a, 2), LINES[l][0]) for l, a in enumerate(T0)]; print({k: round(v, 2) for k, v in globals().items() if k.startswith("T_") and isinstance(v, (int, float))})
    elif m == "frames": print(json.dumps(con(todos())))
    elif m == "key": T_ = con(todos()); print(json.dumps([dict(T_[min(NF - 1, round(float(x) * FPS))], name=f"t{float(x):06.3f}") for x in sys.argv[2].split(",")]))
    elif m == "rango":
        T_ = con(todos()); Q = [q for a in sys.argv[2].split(",") for r, p in [a.split("/")] for x, y in [map(int, r.split("-"))] for q in range(x, y + 1, int(p))]; print(json.dumps([dict(T_[min(NF - 1, q)], name=f"f{q:06d}") for q in Q]))
