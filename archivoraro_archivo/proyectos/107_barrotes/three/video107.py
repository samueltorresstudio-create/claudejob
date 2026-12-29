#!/usr/bin/env python3
# video107.py — VÍDEO ENTERO del 106 «La puerta pintada» (sin voz: tiempos calculados; con voz, voz107.json = [[ini, fin, palabra, línea]…] en esta carpeta).
# python3 video107.py frames | words | plan | key "t1,t2,…" [sub] | rango "f0-f1/paso,…" [sub]
# Toda la celda en una toma; un corte a su casa. escenas107.py = qué hace cada uno; aquí, el motor: guion, cámara, muelles.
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
LINES = [      # guion v1 del 106
 ("Pintó una puerta en la pared de su celda… y pidió que no entraran sin llamar.", 4.85, {8: .30}, .30),
 ("El guardia se ríe, porque detrás solo hay dos metros de piedra… y cuarenta años de condena.", 5.0, {3: .10, 10: .30}, .30),
 ("Pero a la semana, la puerta ya tiene pomo, mirilla y felpudo… y al mes, hasta timbre.", 5.0, {3: .10, 11: .34, 14: .10}, .32),
 ("Al alcaide le hace tanta gracia que le regala la pintura, y él solo pide otra sábana:", 4.9, {10: .16}, .20),
 ("«Para no manchar.»", 1.05, {}, .46),
 ("Hasta que una mañana, el guardia se asoma… y la celda está vacía.", 4.0, {3: .14, 7: .36}, .34),
 ("Entran todos corriendo, y uno llama al timbre:", 2.55, {2: .10}, .34),
 ("«No abre nadie.»", 1.05, {}, .36),
 ("Los perros huelen el felpudo, el alcaide mira por la mirilla… y alguien estornuda.", 4.5, {4: .10, 10: .30}, .26),
 ("«Salud.»", .55, {}, .50),
 ("Así que llaman a un cerrajero, que la mira un buen rato:", 3.2, {5: .10}, .50),
 ("«Está pintada. Son noventa euros.»", 2.1, {1: .30}, .44),
 ("Entonces… ¿por dónde ha salido?", 1.75, {0: .26}, .36),
 ("Por ningún sitio.", 1.0, {}, .34),
 ("Resulta que pintó dos cosas: la puerta, para que todos la miraran… y la sábana, igualita que la pared, con él detrás.", 6.6, {4: .10, 6: .06, 11: .26, 14: .08, 18: .10}, .50),
 ("Como no podía abrir la puerta de verdad… pintó una de mentira, y se la abrieron ellos.", 4.95, {7: .30, 11: .10}, .34),
 ("Y mientras discuten la factura, él sale… llevándole las herramientas al cerrajero.", 4.4, {4: .08, 6: .30}, .34),
 ("Pero al llegar a su casa, no encuentra las llaves.", 2.9, {5: .10}, .34),
 ("Así que saca el pincel.", 1.5, {}, .10)]
def reparte(txt, t0, d, l, pa):
    ws = txt.split(); peso = [len(re.sub(r"\W", "", w)) ** .75 + 1.1 + (2.6 if w[-1] in "….:»" or w.endswith("!»") else 1.2 if w[-1] in ",?" else 0) for w in ws]; k = d / sum(peso); out = []; t = t0
    for j, (w, p) in enumerate(zip(ws, peso)): out.append([round(t, 3), round(t + p * k * .92, 3), w, l]); t += p * k + pa.get(j, 0)
    return out, t
RITMO = .93      # 1 = más lento; con la voz de verdad no se usa
WORDS = []; T0 = []; t = .10
AL = os.path.join(AQUI, "voz107.json")
if os.path.exists(AL):
    WORDS = json.load(open(AL)); T0 = [min(w[0] for w in WORDS if w[3] == l) for l in range(len(LINES))]
else:
    for l, (txt, d, pa, g) in enumerate(LINES): T0.append(t); o, t = reparte(txt, t, d * RITMO, l, {a: b * RITMO for a, b in pa.items()}); WORDS += o; t += g * RITMO
_n = lambda s: re.sub(r"[^a-záéíóúñ]", "", s.lower())
def tw(l, w, k=0, fin=False): L = [x for x in WORDS if x[3] == l - 1 and _n(x[2]) == _n(w)]; return L[k][1 if fin else 0]      # l = número de frase, desde 1
def ini(l): return T0[l - 1]
def ult(l): return [x for x in WORDS if x[3] == l - 1][-1][1]
TOT = round((WORDS[-1][1] + .62) * FPS) / FPS; NF = round(TOT * FPS)
exec(open(os.path.join(AQUI, "motor107.py")).read())
exec(open(os.path.join(AQUI, "escenas107.py")).read())
if __name__ == "__main__":
    m = sys.argv[1]; con = lambda F: [dict(f, sub=subt(f["t"]) or None) for f in F] if "sub" in sys.argv else F
    if m == "words": print(json.dumps(WORDS, ensure_ascii=False))
    elif m == "plan":
        print("TOT", TOT, "fotogramas", NF); [print(l + 1, round(a, 2), LINES[l][0]) for l, a in enumerate(T0)]; print({k: round(v, 2) for k, v in globals().items() if k.startswith("T_") and isinstance(v, (int, float))})
    elif m == "frames": print(json.dumps(con(todos())))
    elif m == "key": T_ = con(todos()); print(json.dumps([dict(T_[min(NF - 1, round(float(x) * FPS))], name=f"t{float(x):06.3f}") for x in sys.argv[2].split(",")]))
    elif m == "rango":
        T_ = con(todos()); Q = [q for a in sys.argv[2].split(",") for r, p in [a.split("/")] for x, y in [map(int, r.split("-"))] for q in range(x, y + 1, int(p))]; print(json.dumps([dict(T_[min(NF - 1, q)], name=f"f{q:06d}") for q in Q]))
