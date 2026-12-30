#!/usr/bin/env python3
# video109.py — VÍDEO ENTERO del 109 «El camión de garbanzos» (sin voz: tiempos calculados; con voz, voz109.json = [[ini, fin, palabra, línea]…] en esta carpeta).
# python3 video109.py frames | words | plan | key "t1,t2,…" [sub] | rango "f0-f1/paso,…" [sub]
# Una sola calle y dos cortes. escenas109.py + escenas109_a.py + escenas109_b.py = qué hace cada uno; aquí, el motor: guion, cámara, muelles.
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
LINES = [      # guion v3 del 109; la voz de ahora es PROVISIONAL (TTS): al llegar su MP3 se vuelve a pasar voz109.py
 ("Dejó escapar al ladrón… sabiendo que llevaba las joyas bajo diez mil kilos de garbanzos.", 5.9, {}, .30),
 ("Su compañero ya tiene la pala en la mano:", 2.7, {}, .30),
 ("«¡Sargento, que se va!»", 1.5, {}, .30),
 ("Y ella, con su helado:", 1.5, {}, .30),
 ("«Tranquilo… que me las trae él.»", 2.1, {}, .30),
 ("Sin las joyas no hay delito, y sacarlas a pala son dos días.", 4.0, {}, .30),
 ("Así que corta la autovía… y lo manda por el camino viejo.", 3.8, {}, .30),
 ("El ladrón les toca el claxon y se va llorando de la risa.", 3.8, {}, .30),
 ("El camino está lleno de baches, pero él acelera.", 3.2, {}, .30),
 ("Un pastor le señala el camión, y él saluda.", 2.9, {}, .30),
 ("Una abuela le señala el camión, y él le tira un beso.", 3.5, {}, .30),
 ("Lo señala hasta un cura en bicicleta… y el ladrón ya se cree famoso.", 4.5, {}, .30),
 ("Pero al final del camino está la sargento.", 2.8, {}, .30),
 ("Ha venido por la autovía vacía, y el helado ni se ha derretido.", 4.2, {}, .30),
 ("Él la reta a registrarlo entero, y ella solo levanta un dedo.", 4.1, {}, .30),
 ("La maleta está arriba del todo.", 2.1, {}, .30),
 ("«¡Pero si la puse abajo!»", 1.7, {}, .30),
 ("Y era verdad.", 1.0, {}, .30),
 ("Pero en cada bache, los garbanzos se colaban por debajo de la maleta… y la iban subiendo.", 5.9, {}, .30),
 ("Cuanto más corría, más la desenterraba.", 2.6, {}, .30),
 ("«¿Arreglamos ya los baches, sargento?»", 2.5, {}, .30),
 ("«Ni hablar. Son mis mejores agentes.»", 2.5, {}, .30)]
def reparte(txt, t0, d, l, pa):
    ws = txt.split(); peso = [len(re.sub(r"\W", "", w)) ** .75 + 1.1 + (2.6 if w[-1] in "….:»" or w.endswith("!»") else 1.2 if w[-1] in ",?" else 0) for w in ws]; k = d / sum(peso); out = []; t = t0
    for j, (w, p) in enumerate(zip(ws, peso)): out.append([round(t, 3), round(t + p * k * .92, 3), w, l]); t += p * k + pa.get(j, 0)
    return out, t
RITMO = .93      # 1 = más lento; con la voz de verdad no se usa
WORDS = []; T0 = []; t = .10
AL = os.path.join(AQUI, "voz109.json")
if os.path.exists(AL):
    WORDS = json.load(open(AL)); T0 = [min(w[0] for w in WORDS if w[3] == l) for l in range(len(LINES))]
else:
    for l, (txt, d, pa, g) in enumerate(LINES): T0.append(t); o, t = reparte(txt, t, d * RITMO, l, {a: b * RITMO for a, b in pa.items()}); WORDS += o; t += g * RITMO
_n = lambda s: re.sub(r"[^a-záéíóúñ]", "", s.lower())
def tw(l, w, k=0, fin=False): L = [x for x in WORDS if x[3] == l - 1 and _n(x[2]) == _n(w)]; return L[k][1 if fin else 0]      # l = número de frase, desde 1
def ini(l): return T0[l - 1]
def ult(l): return [x for x in WORDS if x[3] == l - 1][-1][1]
TOT = round((WORDS[-1][1] + .62) * FPS) / FPS; NF = round(TOT * FPS)
exec(open(os.path.join(AQUI, "motor109.py")).read())
exec(open(os.path.join(AQUI, "escenas109.py")).read())
if __name__ == "__main__":
    m = sys.argv[1]; con = lambda F: [dict(f, sub=subt(f["t"]) or None) for f in F] if "sub" in sys.argv else F
    if m == "words": print(json.dumps(WORDS, ensure_ascii=False))
    elif m == "plan":
        print("TOT", TOT, "fotogramas", NF); [print(l + 1, round(a, 2), LINES[l][0]) for l, a in enumerate(T0)]; print({k: round(v, 2) for k, v in globals().items() if k.startswith("T_") and isinstance(v, (int, float))})
    elif m == "frames": print(json.dumps(con(todos())))
    elif m == "key": T_ = con(todos()); print(json.dumps([dict(T_[min(NF - 1, round(float(x) * FPS))], name=f"t{float(x):06.3f}") for x in sys.argv[2].split(",")]))
    elif m == "rango":
        T_ = con(todos()); Q = [q for a in sys.argv[2].split(",") for r, p in [a.split("/")] for x, y in [map(int, r.split("-"))] for q in range(x, y + 1, int(p))]; print(json.dumps([dict(T_[min(NF - 1, q)], name=f"f{q:06d}") for q in Q]))
