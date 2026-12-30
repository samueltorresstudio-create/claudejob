# video92.py — VÍDEO ENTERO del 92 «El lavandero» (sin voz: tiempos provisionales a ~2,97 palabras/s; con voz, voz92.json).
# python3 video92.py frames|words|key "t1,t2"|plan
import json, math, sys, os, re, random
FPS = 30; pi = math.pi
def ss(a, b, x): t = max(0, min(1, (x - a) / (b - a))) if b != a else float(x >= a); return t * t * (3 - 2 * t)
def lin(a, b, x): return max(0, min(1, (x - a) / (b - a)))
def eo(u, n=3): u = max(0, min(1, u)); return 1 - (1 - u) ** n
def mix(a, b, k): return [x + (y - x) * k for x, y in zip(a, b)]
def add(a, b, k=1): return [x + y * k for x, y in zip(a, b)]
def N(x, s): return (math.sin(x + s * 1.7) + .6 * math.sin(x * 2.3 + s * 3.1) + .3 * math.sin(x * 4.1 + s * .7)) / 1.9
def H(i, s=0): return random.Random(i * 7919 + s * 104729).random()
def keys(K, T):   # hermite suave (sin parones): K = [(t, [valores])…]
    if T <= K[0][0]: return list(K[0][1])
    if T >= K[-1][0]: return list(K[-1][1])
    i = max(j for j in range(len(K)) if K[j][0] <= T); n = len(K); t0, a = K[i]; t1, b = K[i + 1]; h = t1 - t0; u = (T - t0) / h
    def m(j):
        if j == 0 or j == n - 1: return [0] * len(a)
        return [(y - x) / (K[j + 1][0] - K[j - 1][0]) for x, y in zip(K[j - 1][1], K[j + 1][1])]
    ma, mb = m(i), m(i + 1); u2, u3 = u * u, u ** 3
    return [(2 * u3 - 3 * u2 + 1) * x + (u3 - 2 * u2 + u) * h * p + (-2 * u3 + 3 * u2) * y + (u3 - u2) * h * q for x, y, p, q in zip(a, b, ma, mb)]
r3 = lambda v: [round(x, 4) for x in v]
# ================= guion =================
LINES = [
 ("Este soldado sube a la muralla a tender la ropa… con quinientos arqueros apuntándole.", 4.9),
 ("Su capitán le grita: «¡Nos quedan tres flechas… y tú haciendo la colada!»", 4.5),
 ("Él ni se gira: «Capitán… necesito más pinzas.»", 3.1),
 ("Y se pone más raro. Gasta la última agua del castillo en mojar las sábanas…", 5.2),
 ("y las cuelga solo por arriba, sueltas, bailando con el viento.", 3.9),
 ("Luego le quita al capitán… hasta los calzoncillos.", 3.0),
 ("Los demás ya le llaman «el lavandero». «Oye, lavandero, ¿planchas también?»", 4.3),
 ("Abajo, el general enemigo ve sombras detrás de la tela… y se parte de risa.", 5.2),
 ("«¡Se esconden detrás de una sábana! ¡Disparad… todo!»", 3.3),
 ("Y ese es su error.", 1.7),
 ("Verás: es como chutar un balón contra la ropa tendida.", 3.4),
 ("Contra la pared, rebota. Contra una sábana suelta… se frena y cae.", 4.6),
 ("Quinientas flechas tapan el sol…", 2.5),
 ("y las sábanas se las tragan. Una detrás de otra.", 3.8),
 ("Disparan flechas con fuego… y la tela mojada las apaga.", 3.7),
 ("El general mete la mano en el carcaj… vacío.", 3.2),
 ("El lavandero recoge la colada. Ya no tienen tres flechas. Tienen mil.", 4.7),
 ("Y se las devuelven todas.", 2.1),
 ("El capitán levanta sus calzoncillos, llenos de agujeros: «¿Y estos… quién me los cose?»", 5.2)]
GAP = .17; VEL = .905
def reparte(txt, t0, d, l):
    ws = txt.split(); peso = [len(re.sub(r"\W", "", w)) ** .75 + 1.1 + (2.6 if w[-1] in "….:»" or w.endswith("!»") else 1.2 if w[-1] in ",?" else 0) for w in ws]; k = d / sum(peso); out = []; t = t0
    for w, p in zip(ws, peso): out.append([round(t, 3), round(t + p * k * .92, 3), w, l]); t += p * k
    return out
WORDS = []; T0 = []; t = .12
AL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "voz92.json")      # con la voz: [[ini, fin, palabra, línea]…]
if os.path.exists(AL):
    WORDS = json.load(open(AL)); T0 = [min(w[0] for w in WORDS if w[3] == l) for l in range(len(LINES))]
else:
    for l, (txt, d) in enumerate(LINES): T0.append(t); WORDS += reparte(txt, t, d * VEL, l); t += d * VEL + GAP
TOT = round((WORDS[-1][1] + 1.15) * FPS) / FPS
_n = lambda s: re.sub(r"[^a-záéíóúñ]", "", s.lower())
def tw(l, w, k=0, fin=False): L = [x for x in WORDS if x[3] == l and _n(x[2]) == _n(w)]; return L[k][1 if fin else 0]
def ult(l): return [x for x in WORDS if x[3] == l][-1][1]
def habla(t, a, b): return round(.25 + .6 * abs(math.sin(t * 10.5)), 2) if a <= t < b else None
def golpe(t, t0, k=8, w=22): return math.exp(-(t - t0) * k) * math.sin((t - t0) * w) if t >= t0 else 0
# ================= personajes =================
HH = dict(lv=1.40, cp=1.52, cpB=1.52, b1=1.40, b2=1.42, gn=1.62, ar0=1.42, ar1=1.42, ar2=1.42, ni=1.18)
SHY = dict(lv=(794, 804), cp=(854, 864), cpB=(934, 944), b1=(1014, 1024), b2=(654, 664), gn=(774, 784), ar0=(834, 844), ar1=(894, 904), ar2=(754, 764), ni=(1254, 1264))
F = lambda x, y, **k: dict(d=[round(x, 1), round(y, 1)], hand="fist", **k)
def M(who, foot, P, lado, sg=1, **k):
    """mano (lado L o R del dibujo) que llega al punto P del mundo. sg=1: la cámara mira hacia -z; sg=-1: mira hacia +z"""
    s = 1700 / HH[who]; X = 595 + sg * (P[0] - foot[0]) * s; Y = 2100 - (P[1] - foot[1]) * s; a, b = SHY[who]
    k["toca"] = 1; return F(305 - X, Y - a, **k) if lado == "L" else F(X - 888, Y - b, **k)   # toca: mano exacta (personajes_v2/aplicar.js)
def PH(who, foot, face, L, R, **k):
    d = dict(who=who, id=k.pop("id", who), foot=r3(foot), face=face, pose=dict(L=L, R=R)); d.update({a: b for a, b in k.items() if b is not None}); d.setdefault("zBias", .30); return d
STEP = 420
def anda(dist, amp=1.0, Hh=1.4):
    s_m = STEP * Hh / 2000; p = dist / (2 * s_m); o = {}
    for f, off in (("L", 0), ("R", .5)):
        u = (p + off) % 1
        if u < .5: x = STEP / 2 - STEP * u / .5; y = 0; rt = 0
        else: v = (u - .5) / .5; v = v * v * (3 - 2 * v); x = -STEP / 2 + STEP * v; y = -95 * math.sin(pi * v) * amp; rt = 18 * math.sin(pi * v)
        o[f] = [x * amp, y]; o["rot" + f] = rt
    ph = 4 * pi * p
    return dict(hip=[10 * math.sin(2 * pi * p) * amp, 26 - 18 * (1 - abs(math.cos(ph))) * amp], L=o["L"], R=o["R"], rotL=o["rotL"], rotR=o["rotR"], kneeOut=.35), math.sin(2 * pi * p)
def polvareda(c, x, n=14, r=.12, sd=50, v=1.0):
    k = max(0, 1 - x / .55); return [[round(c[0] + math.cos(j / n * 6.28 + H(j, sd)) * (.15 + .75 * v * eo(x / .5) * (.5 + H(j, sd + 1))), 3), round(c[1] + .05 + .35 * x * H(j, sd + 2), 3), round(c[2] + math.sin(j / n * 6.28) * .25, 3), round(r * 1.5 * (.5 + .8 * H(j, sd + 3)) * (.5 + x * 1.6) * k, 4)] for j in range(n)]
POLVO = dict(col="#cdb88c", som="#b09a70", ink=0, ic="#7d6a4a")
# ================= momentos =================
CX = -.35                                             # donde está el cajón
T_ZO = tw(0, "con") - .10; T_ZB = T_ZO + 1.45           # la cámara se asoma a la muralla: el ejército · y vuelve
T_F1 = tw(0, "apuntándole.") + .45                     # ¡tac!: una flecha clava la sábana en la cuerda (le hace de pinza)
T_CP = T0[1] - .30; T_FR = T_CP + .75                  # llega el capitán · frena
T_TRES = tw(1, "tres"); T_TU = tw(1, "y"); T_F2 = tw(1, "colada!»") + .12
T_PIDE = tw(2, "«Capitán…")
T_SALTO = tw(3, "raro.") - .1; T_ALZA = tw(3, "última") - .1; T_S = [tw(3, "agua") + .15, tw(3, "mojar") + .05, tw(3, "sábanas…") + .02]
T_E = T0[4] - .15; DES = [("D", T_E + .35), ("H", T_E + 1.05), ("I", T_E + 1.85), ("J", T_E + 2.35)]
T_TIR = tw(5, "quita") + .02; T_NU = T_TIR + .50; T_CALZ = tw(5, "calzoncillos.") + .02
T_BU = T0[6] - .25; T_OYE = tw(6, "«Oye,"); T_PLOF = ult(6) + .02
T_SALE = T0[7] - .10; T_FU = T_SALE + .62              # la cámara atraviesa la ropa y sale fuera · se gira hacia el castillo
T_GN = T_FU + 1.80; T_GIRA = tw(7, "parte") - .10
T_DISP = tw(8, "¡Disparad…"); T_TODO = tw(8, "todo!»"); T_ERR = tw(9, "error.") - .08
C1 = T0[10] - .05; T_PAR = tw(11, "rebota.") - .10; T_PEG = T_PAR - .27; T_K1 = T_PEG - .40; T_CAB = T_PAR + .36; T_J = [tw(10, "chutar") - .05, tw(10, "chutar") + .55, tw(10, "chutar") + 1.15]; T_SEN = tw(10, "ropa") - .10; T_SAB = tw(11, "suelta…") - .10; T_K2 = T_SAB - .30; T_CAE = tw(11, "cae.") + .02
C2 = T0[12] - .08; T_SOL = tw(12, "tapan"); T_IMP = T0[13] - .12
T_FUE = T0[14] - .15; T_FI = tw(14, "fuego…") - .25; T_FIN_F = tw(14, "apaga.") - .10
T_TELE = T0[15] - .28; T_MANO = tw(15, "mano"); T_VAC = tw(15, "vacío.")
T_REC = T0[16] - .25; T_COGE = tw(16, "recoge"); T_YA = tw(16, "Ya"); T_TR3 = tw(16, "tres"); T_MIL = tw(16, "mil.") - .08
T_DEV = T0[17] - .15; T_SUE = tw(17, "devuelven") - .05; T_LLEGA = tw(17, "todas.") - .05
T_VU = T0[18] - .15; T_LEV = tw(18, "levanta"); T_Y = tw(18, "«¿Y")
MUDA = T_TIR + .22                                     # el capitán ya va en barril
# ================= telas, flechas =================
IMP = []; _r = random.Random(92)                       # impactos en las sábanas durante la nube: (tela, u, v, t, cae, fuego)
for k, tl in enumerate(["B", "C", "A", "D", "B", "C", "H", "A", "D", "E", "C", "B"] * 13):
    q = _r.random(); IMP.append([tl, round(.10 + .80 * _r.random(), 3), round(.14 + .72 * _r.random(), 3), round(T_IMP - .05 + (T_FUE - T_IMP + .2) * q ** 1.0, 3), int(_r.random() < .28), 0])
IMP[:6] = [["B", .5, .45, round(T_IMP, 3), 0, 0], ["C", .4, .3, round(T_IMP + .22, 3), 0, 0], ["C", .7, .6, round(T_IMP + .5, 3), 0, 0], ["B", .25, .62, round(T_IMP + .72, 3), 0, 0], ["D", .4, .4, round(T_IMP + .95, 3), 0, 0], ["C", .22, .72, round(T_IMP + 1.2, 3), 0, 0]]
GR = [("B", .82, .40, 0), ("C", .30, .36, .22), ("C", .62, .60, .48), ("C", .84, .30, .72), ("D", .22, .50, .95), ("D", .50, .26, 1.12), ("D", .76, .58, 1.30), ("H", .16, .34, 1.52), ("H", .44, .62, 1.70), ("H", .70, .32, 1.88), ("D", .60, .74, 2.02), ("H", .86, .56, 2.12), ("I", .3, .4, 2.26), ("H", .30, .76, 2.45), ("D", .36, .30, 2.62), ("C", .5, .24, 2.86), ("C", .7, .46, 3.1)]
IMP = [c for c in IMP[6:] if not (c[0] in "CDH" and c[3] < T_FUE and H(int(c[3] * 1000), 3) < .45)] + [[a, u, v, round(T_IMP + dt, 3), 0, 0, 1] for a, u, v, dt in GR]
FUE = [[tl, u, v, round(T_FI + dt, 3), 0, 1] for tl, u, v, dt in (("C", .50, .44, 0), ("C", .24, .30, .26), ("C", .76, .58, .48), ("B", .92, .50, .66), ("C", .40, .66, .88), ("C", .66, .24, 1.08), ("D", .30, .5, 1.24), ("C", .54, .50, 1.44))]
CLAV = sorted(IMP + FUE, key=lambda c: c[3])
ORDEN = "F E A B C D H I J G".split()
def sacudida(t): return (1 - ss(T_MIL - .72, T_MIL - .60, t)) * .16 * abs(math.sin((t - T_COGE - 1.05) * 8.5)) * ss(T_COGE + 1.05, T_COGE + 1.2, t) * (t < T_MIL)
def telas(t):
    it = {}; full = t >= C2
    def pon(k, t0, **o):
        if t < t0: return
        u = lin(t0, t0 + .42, t); dr = eo(u, 2) + .06 * math.sin(pi * min(1, u * 1.0)) if u < 1 else 1
        it[k] = dict(drop=round(max(.06, dr), 3), **o)
    for k in "AEFG": pon(k, -9)
    pon("B", -9)
    if t < T_F1: it["B"].update(suelta=round(.80 * (1 - ss(.10, 1.05, t)) + .14 * math.exp(-max(0, t - 1.05) * 6) * abs(math.sin((t - 1.05) * 14)) * (t > 1.05) + (.14 * ss(T_ZB, T_ZB + .3, t)), 3), pz=[.05] if t < 1.15 else [.05, .5])
    else: it["B"].update(pz=[.05, .5])
    pon("C", T_S[1] - .55 if t < C1 else -9)
    for k, a in DES: pon(k, a)
    if t > MUDA: pon("camis", MUDA + .12); pon("calz", T_CALZ)
    if full: it.pop("camis", 0); it.pop("calz", 0); pon("calz", -9)
    W = {k: 0 for k in it}
    for k in it:
        hs = []
        w = 1 if (t > T_E and k in "ABCDHIJ") else 0
        if k in "AB": w = max(w, ss(T_S[0], T_S[0] + .3, t) if k == "B" else ss(T_S[1], T_S[1] + .3, t))
        if k in "CD" and t < T_E + 1: w = ss(T_S[2], T_S[2] + .3, t) if k == "C" else 1
        if k in "EFG": w = 1 if t > T_S[2] else 0
        if k in ("calz", "camis"): w = 0
        it[k]["wet"] = round(w * .9, 2)
        for a, q in zip(T_S, "BAC"):
            if q == k: hs.append([.5, .45, a, -.5, .5])
        if k == "B" and T_F1 <= t < T_F1 + 2: hs.append([.93, .02, T_F1, .16, .25])
        if t > T_ERR - 1 and t < C1: hs += [[.5, .6, T_ERR - .05 + .05 * j, .75, .6] for j, q in enumerate(ORDEN) if q == k]
        if full: hs += [[c[1], c[2], c[3], .62 if c[5] else .85 if len(c) > 6 else .40 + .2 * H(i, 5), .34 if len(c) > 6 or c[5] else .28] for i, c in enumerate(CLAV) if c[0] == k and 0 <= t - c[3] < 2.0][-9:]
        if hs: it[k]["hits"] = hs
        if full:   # resplandor de las flechas de fuego: dentro de la tela, y se apaga
            fu = [[c[1], c[2] - .02, .16 + .10 * min(1, (t - c[3]) * 4), round((1.5 * ss(c[3] - .30, c[3], t) if t < c[3] else 1.5 * math.exp(-(t - c[3]) * 5.5)), 3)] for c in FUE if c[0] == k and -.30 < t - c[3] < .8]
            if fu: it[k]["fu"] = fu[:8]
    if full and t >= T_REC:
        for j, k in enumerate(["A", "D", "H", "I", "J"]):   # las van descolgando
            if t > T_YA - .1 + j * .12: it.pop(k, None)
        if t > T_MIL + .2: [it.pop(k, None) for k in "CEFG"]
        if t > T_COGE:   # la B: la coge con las dos manos, se la acerca y le da la vuelta
            u = ss(T_COGE, T_COGE + .35, t); g = lin(T_COGE + .35, T_COGE + .75, t); y = 2.17 + (1.98 - 2.17) * u - .95 * ss(T_COGE + .78, T_COGE + 1.02, t) + sacudida(t) - .92 * ss(T_MIL - .66, T_MIL - .32, t) ** 2; dz = -.72 + 1.55 * u
            it["B"].update(top=[round(-.58 + .25 * u, 3), round(y, 3), round(dz, 3), round(abs(math.cos(pi * g)) * .92 + .08, 3)], lado=1 if g < .5 else -1, wi=.5, hits=[], drop=round((1 - .42 * ss(T_COGE + .78, T_COGE + 1.02, t)) * (1 - .85 * ss(T_MIL - .62, T_MIL - .32, t)), 3))
        if t > T_MIL - .30: it.pop("B", None)
        if t > T_YA + .3 and "C" in it: pass
    if full: it.get("calz", {}).update(tx="calzH" if t > T_IMP + 1 else "calz")
    if t > T_VU: it.pop("calz", None)
    return it
def clavadas(t):
    if t < C2: return []
    L = [c for c in CLAV if c[3] - .16 <= t]
    return [c for c in L if not (c[4] and t - c[3] > 1.4)]
def viento(t): return 1.0 + .5 * ss(T_E + .4, T_E + 1.2, t) * (1 - ss(T0[5], T0[5] + .6, t)) + .25 * math.sin(t * .8)
# ================= lavandero =================
def esquiva(t, a, d=.35): return max(0, math.sin(pi * lin(a - .05, a + d, t)))
def lavandero(t):
    hd = [2 * N(t * .9, 1), 3 * math.sin(t * 2.3), 2 * N(t, 4)]; k = {}; look = [0, 0]; lean = 1.4 * N(t * .7, 2); sq = 0; z = -.18; face = "k_chulo"; f = [CX, .35, z]
    if t < T_SALTO:
        q = ss(.10, 1.05, t); xR = -.02; yR = 2.16 - .92 * (1 - q); f[1] += .16 * math.sin(pi * lin(.78, 1.22, t)); sq = .06 * math.exp(-max(0, t - 1.22) * 8) * (t > 1.22) + .05 * ss(.5, .75, t) * (t < .78)
        L = M("lv", f, [-.72 + .03 * math.sin(t * 5), 2.12, 0], "L"); R = M("lv", f, [xR, yR, 0], "R"); k["oR"] = dict(k="pinza", s=.62)
        face = "k_chulo" if t < .35 else "k_esfuerzo" if t < 1.12 else "k_contento" if t < 2.0 else "k_chulo"; hd = [6 * (1 - q), 8 * (1 - q) - 6 * q, 9 * (1 - q) + 4 * math.sin(t * 3.4)]; look = [8, 8 - 14 * q]; lean = 5 * (1 - q)
        if 1.30 < t < T_ZB - .1: u = math.sin(pi * lin(1.30, 2.0, t)); w = math.sin(pi * lin(1.95, 2.55, t)); R = mix([M("lv", f, [xR, 2.16, 0], "R")["d"][0], M("lv", f, [xR, 2.16, 0], "R")["d"][1]], [-10, -560], max(u, 0) ** .7); R = F(R[0], R[1] + 140 * w, front=1); hd = [5 * u - 8 * w, 6 * u, -7 * u + 9 * w]
        if t > T_ZB - .1:   # la sábana se suelta por esa esquina, va a poner la pinza… ¡tac!
            u = ss(T_ZB - .1, T_ZB + .35, t); face = "k_contento"
            if t >= T_F1: g = golpe(t, T_F1, 6, 20); hd = [3 * g, 0, 9 * g]; face = "k_sorpresa" if t < T_F1 + .45 else "k_chulo"; R = M("lv", f, [.10 + .06 * math.exp(-(t - T_F1) * 6), 2.02, 0], "R"); look = [12, -4]
        if t > T_CP + .2:   # sigue a lo suyo: se coloca otra pinza en el casco
            c = ss(T_CP + .2, T_CP + .5, t); a = 2 * pi * (t - T_CP) / 1.5; R = M("lv", f, [.10 + .05 * math.sin(a), 1.98 + .12 * math.cos(a), 0], "R"); L = M("lv", f, [-.70 + .06 * math.sin(a + 1), 2.10 + .04 * math.cos(a), 0], "L"); hd = [5 * math.sin(a), 3 * math.cos(a), 6 * math.sin(a * .5)]; look = [0, -6]; face = "k_chulo" if (t - T_CP) % 2.4 < 1.5 else "k_contento"
        if t > T_PIDE - .30:
            u = ss(T_PIDE - .30, T_PIDE + .05, t); q = ss(ult(2) + .02, ult(2) + .22, t); g = tw(2, "más") - .05; ab = abs(math.sin((t - g) * 11)) * (g < t < ult(2)); R = M("lv", f, [.10 + .05 * u - .15 * q, 1.98 - .62 * u + .10 * ab + .80 * q, 0], "R", front=1); k["oR"] = None if u > .3 and q < .6 else k["oR"]; k["talk"] = habla(t, T_PIDE, ult(2)); hd = [-3 + 7 * u * (1 - q), 5 * ab - 6 * q, -4 * u + 8 * u * (1 - q) + 3 * math.sin(t * 4)]; lean = 4 * u * (1 - q); face = "k_contento" if q > .3 else "k_chulo"
            a = tw(2, "pinzas.»"); R["d"][1] += 60 * max(0, math.sin((t - a) * 18)) * (t > a); look = [0, 0]
    elif t < T_E:   # salta del cajón, coge el cubo y a mojar
        u = lin(T_SALTO, T_SALTO + .45, t); f = mix([CX, .35, z], [.42, 0, .10], u); f[1] = .35 * (1 - u) + .42 * math.sin(pi * u); w = t - T_SALTO - .45; face = "k_contento"; k["oR"] = dict(k="cubo", s=.95); L = F(120, 40)
        R = F(120 + 160 * math.sin(pi * u), 240 - 420 * math.sin(pi * u)); k["legIK"] = dict(hip=[0, 0], L=[-60, -150 * math.sin(pi * u)], R=[60, -150 * math.sin(pi * u)], kneeOut=.5) if u < 1 else None
        if w > 0: sq = .09 * math.exp(-w * 8)
        if t < T_SALTO + .25: k["oR"] = None
        if T_SALTO + .55 < t < T_S[0] - .42:   # levanta el cubo, mira dentro (queda la última) y lo enseña
            u = math.sin(pi * lin(T_SALTO + .55, T_S[0] - .42, t)) ** .7; R = F(120 - 190 * u, 240 - 330 * u, front=1); L = F(120 - 160 * u, 40 + 120 * u, front=1); hd = [6 * u, 16 * u, 9 * u]; look = [10, 14 * u]; face = "k_chulo" if t > T_ALZA - .2 else "k_contento"; lean = 5 * u
        for j, a in enumerate(T_S):   # tres cubazos: carga atrás y suelta hacia la tela
            if a - .42 < t < a + .40:
                c = ss(a - .42, a - .10, t); s = eo((t - a + .10) / .18, 3) if t > a - .10 else 0; sg = [-1, -1, 1][j]
                if sg < 0: R = F(260 * c - 780 * s, 260 - 60 * c - 90 * s, front=1); L = F(100 - 300 * s, 120 - 200 * s); lean = 9 * c - 20 * s; k["oR"]["r"] = round(20 * c - 105 * s, 1)
                else: R = F(-180 * c + 480 * s, 260 - 60 * c - 120 * s, front=1); L = F(160, 60 - 260 * s); lean = -9 * c + 18 * s; k["oR"]["r"] = round(-20 * c + 100 * s, 1)
                if s > .1: k["oR"]["agua"] = 0
                face = "k_esfuerzo" if t < a + .12 else "k_contento"; hd = [-8 * s, 0, -8 * s]
        f[0] = f[0] - .22 * ss(T_S[0] + .2, T_S[1] - .3, t) + .30 * ss(T_S[1] + .2, T_S[2] - .2, t)
        if t > T_S[2] + .40: k["oR"]["agua"] = 0
    elif t < T_BU - .2:   # corre por el adarve colgando: una por zancada
        P = [(T_E, .52), (T_E + .45, 1.10), (T_E + 1.05, 2.15), (T_E + 1.85, 3.55), (T_E + 2.35, 4.35), (T0[5] - .25, 4.55), (T_TIR - .25, 3.98), (T_NU + .3, 3.92), (T_CALZ, 3.62), (T_BU, 3.45)]; x = keys([(a, [b]) for a, b in P], t)[0]; x2 = keys([(a, [b]) for a, b in P], t + .05)[0]; v = (x2 - x) / .05; f = [x, 0, .22]; lg, br = anda(x, min(1, abs(v) / .6)); k["legIK"] = lg if abs(v) > .12 else None
        if k["legIK"]: f[1] = .02 * abs(br)
        face = "k_contento"; k["oL"] = dict(k="ropa", s=.9); L = F(-150, 120 + 20 * br, front=1); R = F(80, 60 - 60 * br); lean = 4 * max(-1, min(1, v)); hd = [6 * br, 0, 4 * br]
        for nm, a in DES:
            if a - .28 < t < a + .22: u = math.sin(pi * lin(a - .28, a + .22, t)); R = M("lv", f, [f[0] + .30, 1.55 + .62 * u, 0], "R"); k["oR"] = dict(k="pinza", s=.55); hd = [4, -14 * u, 6 * u]; look = [6, -8]
        if t > T0[5] - .35: k["oL"] = None; L = F(60, 120 + 10 * math.sin(t * 5)); R = F(60, 120 - 10 * math.sin(t * 5)); face = "k_chulo"
        if T_TIR - .35 < t < T_NU + .15:   # agarra y tira
            u = ss(T_TIR - .35, T_TIR - .05, t); s = eo((t - T_TIR) / .16, 3) if t > T_TIR else 0; L = F(150 + 200 * u - 330 * s, 60 - 60 * u - 100 * s, front=1); R = F(80 + 60 * u, 40 - 200 * s); face = "k_esfuerzo" if t < T_NU else "k_contento"; lean = -9 * u + 20 * s; f[0] += .10 * s
        if t > T_CALZ - .35: u = math.sin(pi * lin(T_CALZ - .35, T_CALZ + .35, t)); R = M("lv", f, [4.02, 1.6 + .52 * u, 0], "R"); k["oR"] = dict(k="calzon", s=.62) if t < T_CALZ else dict(k="pinza", s=.55); hd = [5, -12 * u, 7 * u]; face = "k_contento"
    elif t < T_SALE + .5:   # burla: ni caso, sacude una prenda mojada… y se la planta en la cara
        x = keys([(T_BU, [3.45]), (T_BU + .5, [3.52]), (T_OYE, [3.56]), (T_PLOF, [3.66])], t)[0]; f = [x, 0, .10]; a = t * 5; L = F(60 + 20 * math.sin(a), 60 + 30 * math.cos(a), front=1); R = F(60 + 20 * math.sin(a), 60 + 30 * math.cos(a), front=1); k["oL"] = dict(k="ropa", s=.85, r=10 * math.sin(a)); face = "k_chulo"; hd = [4 * math.sin(a * .5), 4 * math.sin(a), 5 * math.sin(a * .5)]; look = [8, 0]
        if t > T_PLOF - .32: c = ss(T_PLOF - .32, T_PLOF - .16, t); s = eo((t - T_PLOF + .16) / .14, 3) if t > T_PLOF - .16 else 0; k["oL"] = None; k["oR"] = dict(k="ropa", s=.55) if s < .3 else None; L = F(120, 60); R = F(-60 - 100 * c + 560 * s, 40 - 120 * c - 200 * s, front=1); lean = -8 * c + 16 * s; face = "k_esfuerzo" if s < .9 else "k_contento"
    elif t < T_TELE + .4:   # detrás de las sábanas, con las flechas cayendo: tan tranquilo
        f = [-.45, 0, .05]; a = t * 4.2; L = F(110 + 14 * math.sin(a), 40 + 16 * math.cos(a)); R = F(110 - 14 * math.sin(a), 40 + 16 * math.cos(a)); face = "k_chulo"; hd = [3 * math.sin(a * .7), 3 * math.sin(a), 4 * math.sin(a * .5)]
        if t < T_IMP: look = [6, -14]; hd = [2, -16, -3 + 3 * math.sin(a)]; L = F(60, 200); R = M("lv", f, [-.14, 1.66 + .02 * math.sin(a), 0], "R", front=1)   # mano de visera
        else:
            n = [c for c in CLAV if 0 <= t - c[3] < .35 and c[0] in "ABCD"]; g = max([math.exp(-(t - c[3]) * 7) for c in n] or [0]); sq = .035 * g; hd = [hd[0], hd[1] + 6 * g, hd[2]]
            c = (t - T_IMP) / .62; b = int(c); u = c - b; w = math.sin(pi * min(1, u * 1.35)); sd = b % 2      # va clavando pinzas al ritmo de los golpes
            if t < T_FUE: P = M("lv", f, [f[0] + (.42 if sd else -.42), 1.55 + .60 * w, 0], "R" if sd else "L"); (R, L) = (P, L) if sd else (R, P); k["oR" if sd else "oL"] = dict(k="pinza", s=.55); face = "k_contento" if b % 3 == 1 else "k_chulo"; lean = (5 if sd else -5) * w
            else: u = ss(T_FI, T_FI + .3, t); L = F(150, 40 - 260 * u + 12 * math.sin(t * 7), front=1); R = F(150, 40 - 260 * u - 12 * math.sin(t * 7), front=1); face = "k_contento" if (t - T_FUE) % 1.8 > .8 else "k_chulo"; hd = [5 * math.sin(t * 3), 0, 6 * math.sin(t * 2.6)]      # se calienta las manos con el vapor
    elif t < T_DEV:
        f = [-.33, 0, .12]; tp = [-.33, 1.98, .28]; u = ss(T_COGE - .3, T_COGE + .05, t); g = lin(T_COGE + .35, T_COGE + .75, t); an = abs(math.cos(pi * g)) * .92 + .08; face = "k_contento"; y = 1.25 + .85 * u - .12 * ss(T_COGE, T_COGE + .35, t) - .95 * ss(T_COGE + .78, T_COGE + 1.02, t) + sacudida(t)
        L = M("lv", f, [-.33 - .50 * an, y, 0], "L"); R = M("lv", f, [-.33 + .50 * an, y, 0], "R"); hd = [3 * math.sin(t * 5), -8 * u, 4 * math.sin(t * 3)]
        if t > T_MIL - .30: u = ss(T_MIL - .3, T_MIL, t); q = .5 * abs(math.sin((t - T_MIL) * 7)); L = F(190, 60 - 480 * u + 60 * q, front=1); R = F(190, 60 - 480 * u + 60 * q, front=1); k["oL"] = dict(k="haz", s=.9, r=-14); k["oR"] = dict(k="haz", s=.9, r=14); f[1] = .06 * q; face = "k_chulo" if t > T_MIL + .45 else "k_contento"
    elif t < T_VU: return tirador("lv", t, [-.42, 0, -.35], 0)
    else:   # final: con una pinza le tapa un agujero
        q = T_Y + .45; v = ss(T_LEV + .55, T_LEV + 1.15, t); f = [-1.75 + .96 * v, .05 * abs(math.sin(2 * pi * v)), .02]; k["legIK"] = anda(.96 * v, 1)[0] if 0 < v < 1 else None; a = t * 4; L = F(90, 110 + 10 * math.sin(a)); R = F(60, 60 + 12 * math.sin(a), front=1); look = [14, -2]; hd = [6 * v, 2 * math.sin(a), 6 * v + 4 * math.sin(a * .6)]; lean = 5 * v; face = "k_sorpresa" if T_LEV + 1.1 < t < T_LEV + 1.75 else "k_chulo"
        for a0, hx, hy in ((q, -.35, 1.53), (q + .72, -.41, 1.34)):   # le tapa dos agujeros con pinzas
            if a0 - .3 < t < a0 + .42: u = math.sin(pi * lin(a0 - .3, a0 + .42, t)) ** .6; R = mix(R["d"], M("lv", f, [hx - .02, hy, 0], "R")["d"], u); R = F(R[0], R[1], front=1, **(dict(toca=1) if u > .55 else {})); hd = [8 * u, -4, 7 * u]; face = "k_contento"
        k["oR"] = dict(k="pinza", s=.7) if t < q + .72 else None
    d = PH("lv", f, face, L, R, look=look, head=[round(v, 2) for v in hd], lean=round(lean, 2), squash=round(sq, 3), **k); return d
def tirador(who, t, f, j, sg=1):
    """de espaldas, en la almena: tensa y suelta (T_SUE)"""
    u = ss(T_DEV, T_SUE - .12, t); s = eo((t - T_SUE - .03 * j) / .10, 3) if t > T_SUE + .03 * j else 0; w = max(0, t - T_SUE)
    te = max(0, u - s) ; L = F(150, -160 - 40 * u + 20 * golpe(t, T_SUE, 7, 25), front=1); R = F(-40 + 190 * te, -150 - 20 * te, front=1); face = "k_esfuerzo"
    return PH(who, f, face, L, R, nuca=1, oL=dict(k="arcoI", s=.80, te=round(te, 2), r=6), head=[4 * te, -6 * te, -4 * te + 5 * golpe(t, T_SUE, 5, 16)], lean=round(5 * te - 7 * golpe(t, T_SUE, 5, 14), 2), squash=round(.03 * te, 3))
# ================= capitán =================
HOY = [[-150, 110, 30], [70, 96, 26], [178, 236, 32], [-196, 262, 26], [-20, 128, 22], [150, 150, 20], [-110, 214, 22]]; CZS = 1.42
def calz_mano(t): u = ss(T_LEV - .25, T_LEV + .15, t); return [-.16 + .02 * math.sin(t * 3.1), .95 + .72 * u + .02 * math.sin(t * 4.3) + .10 * math.sin(pi * lin(T_LEV - .1, T_LEV + .4, t)) - .13 * math.sin(pi * lin(T_LEV + .95, T_LEV + 1.5, t)) + .07 * abs(math.sin((t - T_Y) * 7)) * (t > T_Y) * (t < T_Y + .45), .30]
def capitan(t):
    if t < T_CP: return None
    k = {}; look = [-10, 0]; hd = [3 * N(t, 5), 3 * math.sin(t * 2.6), 2 * N(t, 6)]; lean = 0; sq = 0; face = "k_rabia"; f = [.98, 0, .22]; who = "cp"; tr = dict(k="flechas3", s=.95)
    if t < T_SALTO + .2:
        x = keys([(T_CP, [3.6]), (T_FR, [.70]), (T_FR + .3, [.66])], t)[0]; mv = t < T_FR - .02; f = [x, 0, .22]; lg, br = anda(-x, 1, 1.52); k["legIK"] = lg if mv else None; L = F(120, -60 + 60 * math.sin(t * 9)); R = F(175, -290 + 20 * math.sin(t * 9), front=1); k["oR"] = tr; lean = -7 if mv else -7 * golpe(t, T_FR, 5, 14)
        if t > T_FR: L = F(60, 160 + 20 * math.sin(t * 6)); k["talk"] = habla(t, tw(1, "«¡Nos"), ult(1)); b = abs(math.sin(t * 7.5)); f[1] = .05 * b if tw(1, "«¡Nos") < t < T_TU else 0; hd = [-6 + 4 * b, 8 * b, -5 + 6 * math.sin(t * 7.5)]
        if t > T_TRES - .2 and t < T_TU: u = math.sin(pi * lin(T_TRES - .2, T_TU, t)) ** .5; R = F(110 - 160 * u, -330 - 160 * u + 22 * math.sin(t * 16), front=1); lean = -6 * u
        if t > T_TU: u = ss(T_TU, T_TU + .2, t); L = F(60 + 330 * u + 20 * math.sin(t * 12), 160 - 260 * u, front=1); R = F(150, -160); lean = -8 * u
        if t > T_F2 - .05: u = math.sin(pi * lin(T_F2 - .05, T_F2 + .55, t)); hd = [0, 60 * u, 6 * u]; sq = .13 * u; face = "k_sorpresa"; L = F(230, -330 * u); lean = 0; k["talk"] = None
        if t > T_PIDE - .35: face = "k_sorpresa" if t > T_PIDE else "k_rabia"; R = F(100 + 10 * math.sin(t * 5), -60 + 20 * math.sin(t * 4), front=1); L = F(60, 200); hd = [-4 + 3 * math.sin(t * 3), 4, -9 * ss(T_PIDE, T_PIDE + .4, t)]; lean = 3 * math.sin(t * 2)
        a1 = tw(2, "necesito"); a2 = ult(2) - .15
        if a1 < t < a2: u = math.sin(pi * lin(a1, a2, t)) ** .6; face = "k_sorpresa" if t < a1 + .45 else "k_esfuerzo"; L = F(60 + 150 * u, 200 - 420 * u + 24 * math.sin(t * 12), front=1); hd = [4 + 8 * math.sin(t * 9) * u, 6 * u, 7 * u]; lean = 5 * u; look = [-10, -12 * u]      # no se lo cree: se toca el casco
        if t > a2: u = ss(a2, a2 + .15, t); b = abs(math.sin((t - a2) * 9)); face = "k_rabia"; f[1] = .07 * b; L = F(200, -260 - 60 * b); R = F(100 - 60 * u, -60 - 330 * u - 50 * b, front=1); hd = [-5, 8 * b, 8 * math.sin(t * 9)]; lean = -5 * u      # patalea
    elif t < T_E + .2:   # se lleva las manos a la cabeza con cada cubazo
        f = [.66 + .60 * ss(T_SALTO + .16, T_SALTO + .62, t), 0, .22 - .20 * ss(T_SALTO + .16, T_SALTO + .62, t)]; b = abs(math.sin(t * 6)); L = F(210 + 40 * b, -330 - 60 * b); R = F(210 + 40 * b, -330 - 60 * b); face = "k_sorpresa" if (t - T_SALTO) % 1.9 < 1.25 else "k_rabia"; g = max(math.exp(-((t - a - .12) / .16) ** 2) for a in T_S); hd = [-6 * g, -14 * g, 9 * g * math.sin(t * 9)]; f[1] = .10 * g; sq = -.03 * g; lean = 5 * g; k["oL"] = None
    elif t < MUDA:   # corre detrás de él
        x = keys([(T_E, [1.26]), (T_E + .5, [1.05]), (T_E + 1.05, [1.15]), (T_E + 1.85, [2.50]), (T_E + 2.4, [3.25]), (T0[5] - .2, [3.42]), (T_TIR, [3.08])], t)[0]; f = [x, 0, -.12 + .25 * ss(T_E + .9, T_E + 1.3, t)]; lg, br = anda(x, 1, 1.52); mv = T_E + .5 < t < T0[5] - .2; k["legIK"] = lg if mv else None; f[1] = .03 * abs(br) if mv else 0; L = F(200, -260 + 60 * br); R = F(200, -260 - 60 * br); face = "k_rabia" if t < T0[5] else "k_sorpresa"; hd = [5, 5 * br, 6 * br]; look = [6, 0]
        if t > T_TIR: s = eo((t - T_TIR) / .16, 3); lean = 16 * s; hd = [20 * s, 10, 14 * s]; face = "k_sorpresa"; L = F(330, -300); R = F(330, -300)
    elif t < C1:
        who = "cpB"; w = t - MUDA; f = [3.0 - .22 * ss(T_NU, T_NU + .5, t), 0, .18]; b = math.exp(-w * 3) * abs(math.sin(w * 12)); f[1] = .10 * b; face = "k_sorpresa" if t < T_CALZ + .5 else "k_rabia"; L = F(-40, 190 + 14 * math.sin(t * 8), front=1); R = F(-40, 190 - 14 * math.sin(t * 8), front=1); hd = [5 * math.sin(t * 7), 6 * b, 5 * math.sin(t * 5)]; look = [10 if t < T_BU else 12, 0]
        if T_CALZ < t < T_CALZ + .8: u = math.sin(pi * lin(T_CALZ, T_CALZ + .8, t)); R = F(-40 + 260 * u, 190 - 420 * u); f[1] += .08 * u
    elif t < T_REC:
        who = "cpB"; f = [.52 + .72 * ss(T_IMP + 1.5, T_IMP + 2.4, t), 0, .10]; L = F(150, 60); R = F(150, 60); face = "k_sorpresa"
        if t < T_IMP: u = ss(T_SOL, T_IMP, t); f = [.56 - .06 * u, 0, .10]; hd = [0, -16, 5 * math.sin(t * 7)]; look = [0, -14]; L = F(180 + 60 * u, -200 * u + 20 * math.sin(t * 14)); R = F(180 + 60 * u, -200 * u - 20 * math.sin(t * 14)); sq = .05 * u
        else:
            n = [c for c in CLAV if 0 <= t - c[3] < .35 and c[0] in "BCD"]; g = max([math.exp(-(t - c[3]) * 6) for c in n] or [0]); q = ss(T_IMP, T_IMP + .15, t) * (1 - .55 * ss(T_FI + .6, T_FI + 1.2, t)); L = F(210, -430 * q + 30 * g); R = F(210, -430 * q + 30 * g); hd = [8 * g * math.sin(t * 21), 26 * q + 16 * g, 6 * math.sin(t * 9) * g]; sq = .10 * q + .04 * g; look = [-6, 0]; face = "k_sorpresa" if (t - T_IMP) % 2.3 < 1.7 else "k_esfuerzo"
            if t > T_FI + 1.0: face = "k_sorpresa" if t < T_FIN_F else "k_contento"
    elif t < T_DEV:   # se mira las tres flechas… y ve la montaña
        who = "cpB"; f = [.80, 0, .30]; k["oL"] = tr; R = F(40, 200 + 10 * math.sin(t * 5)); L = F(110 + 40 * ss(T_TR3 - .4, T_TR3, t), 60 - 300 * ss(T_TR3 - .4, T_TR3, t) + 18 * math.sin(t * 8), front=1); face = "k_sorpresa"; look = [-8, 0]; hd = [-4, 4 * math.sin(t * 4), 5 * math.sin(t * 3)]
        if t > T_MIL - .1: g = golpe(t, T_MIL, 4, 14); k["oL"] = None; b = abs(math.sin((t - T_MIL) * 7)); L = F(220, -300 - 70 * b); R = F(220, -300 - 70 * b); face = "k_contento"; f[1] = .09 * b; hd = [0, 10 * g, 8 * math.sin(t * 7)]
    elif t < T_VU: return tirador("cpB", t, [.62, 0, -.28], 1)
    else:
        who = "cpB"; f = [.56, 0, .20]; face = "k_sorpresa" if t < T_LEV + .95 else "k_rabia" if t < T_LEV + 1.7 or t > T_Y - .1 else "k_sorpresa"; hd = [-3 - 5 * math.sin(pi * lin(T_LEV + .7, T_LEV + 1.5, t)), 4 + 12 * math.sin(pi * lin(T_LEV + .5, T_LEV + 1.0, t)) + 3 * math.sin(t * 3), -4 + 5 * math.sin(t * 2.6)]; look = [-12, 0]; P = calz_mano(t); L = M("cpB", f, [P[0], P[1], 0], "L", front=1); R = F(-10, 170 + 10 * math.sin(t * 4), front=1); k["oL"] = dict(k="calzon", s=CZS, r=round(5 * math.sin(t * 3.1), 1), h=HOY); lean = -3
        if t > T_Y: k["talk"] = habla(t, T_Y, ult(18)); hd = [4 * math.sin(t * 6), 5 * abs(math.sin(t * 6)), 7 * math.sin(t * 3.3)]
    d = PH(who, f, face, L, R, id="cp", look=look, head=[round(v, 2) for v in hd], lean=round(lean, 2), squash=round(sq, 3), **k); return d
# ================= burlones =================
def burlones(t):
    if T_BU <= t < T_SALE + .5:
        a = t - T_BU; x1 = 6.9 - 2.46 * ss(0, .85, a); x2 = 7.7 - 2.68 * ss(.05, 1.0, a); lg, br = anda(-x1, 1, 1.4); lg2, br2 = anda(-x2, 1, 1.42); ja = abs(math.sin(t * 8)); mv = a < .8
        b1 = PH("b1", [x1, .03 * ja, .28], "k_contento", F(80, 120), F(120, -30 - 60 * ja, front=1), legIK=lg if mv else None, look=[-12, 0], head=[-4, 8 * ja, 4 * math.sin(t * 5)], oL=None, oR=dict(k="plancha", s=1.0, r=round(8 * math.sin(t * 8), 1)))
        b2 = PH("b2", [x2 + .12, .04 * ja, -.02], "k_contento", F(90, -40 - 80 * ja), F(90, 60), legIK=lg2 if mv else None, look=[-12, 0], head=[-4, 10 * ja, 6 * math.sin(t * 6.5)])
        if t > T_OYE - .1: b1["talk"] = habla(t, T_OYE, ult(6)); u = ss(T_OYE - .1, T_OYE + .25, t); b1["foot"][0] = round(x1 - .10 * u, 3); b1["pose"]["R"] = F(120 - 200 * u, -30 - 120 * u + 60 * math.sin(t * 9), front=1); b1["pose"]["L"] = F(260 * u, 120 - 200 * u); b1["face"] = "k_chulo" if t < T_OYE + .9 else "k_contento"
        if t >= T_PLOF: w = t - T_PLOF; g = golpe(t, T_PLOF, 6, 18); b1.update(face="k_sorpresa", head=[18 * math.exp(-w * 4), -10 * math.exp(-w * 5), round(14 * g, 1)], lean=round(9 * g, 1), talk=None); b1["pose"] = dict(L=F(260, -260), R=F(260, -260)); b2["face"] = "k_contento"
        return [b2, b1]
    if C2 <= t < T_REC + .1:   # agachados a los lados, bajo la lluvia de flechas
        n = [c for c in CLAV if 0 <= t - c[3] < .35]; g = max([math.exp(-(t - c[3]) * 6) for c in n] or [0]); q = ss(T_SOL, T_IMP + .1, t); s = math.sin(t * 13)
        return [PH("b2", [-1.32, 0, -.10], "k_sorpresa" if t < T_FIN_F - .3 else "k_contento", F(200, -480 * q + 26 * g), F(200, -480 * q + 26 * g), head=[4 * s * g, -10 + 34 * q + 14 * g, 5 * s * g], squash=round(.09 * q + .03 * g, 3), look=[8, -8 * (1 - q)]),
                PH("b1", [2.47, 0, -.05], "k_sorpresa" if (t - C2) % 2.6 < 1.9 else "k_esfuerzo", F(230, -430 * q + 26 * g), F(230, -430 * q + 26 * g), head=[-4 * s * g, -10 + 30 * q + 14 * g, -5 * s * g], squash=round(.08 * q + .03 * g, 3), look=[-8, -8 * (1 - q)])]
    if T_REC + .1 <= t < T_DEV:
        b = abs(math.sin((t - T_MIL) * 7)) if t > T_MIL else .3 * abs(math.sin(t * 5)); u = ss(T_YA, T_MIL, t); fc = "k_contento"
        return [PH("b2", [-1.25, .08 * b, -.05], fc, F(150, 40 - 300 * u, front=1), F(120, 40 - 260 * u, front=1), oL=dict(k="haz", s=.85, r=-20) if u > .25 else None, oR=dict(k="haz", s=.85, r=10) if u > .6 else None, head=[3, 8 * b, 5 * math.sin(t * 6)], look=[8, 0]), PH("b1", [1.68, .07 * b, -.10], fc, F(140, 40 - 280 * u, front=1), F(150, 40 - 300 * u, front=1), oL=dict(k="haz", s=.85, r=-8) if u > .4 else None, oR=dict(k="haz", s=.85, r=16) if u > .15 else None, head=[-3, 8 * b, 5 * math.sin(t * 6 + 1)], look=[-8, 0])]
    if T_DEV <= t < T_VU: return [tirador("b2", t, [-1.32, 0, -.30], 2), tirador("b1", t, [1.55, 0, -.30], 3)]
    if t >= T_VU:
        ja = abs(math.sin(t * 7.5)); return [PH("b2", [-1.30, .04 * ja, -.30], "k_contento", F(90, 60 - 60 * ja), F(60, 60 - 60 * ja, front=1), head=[3, 9 * ja, 5 * math.sin(t * 6)], look=[12, 0]), PH("b1", [1.72, .04 * ja, -.30], "k_contento", F(60, 60 - 60 * ja, front=1), F(90, 60 - 40 * ja), head=[-3, 9 * ja, -5 * math.sin(t * 6)], look=[-12, 0])]
    return []
# ================= general y arqueros de cerca =================
def hf(x, z):
    q = lambda a, b, v: (lambda u: u * u * (3 - 2 * u))(max(0, min(1, (v - a) / (b - a)))); nz = lambda x, z: math.sin(x * .41 + 1.3) * math.sin(z * .53 - .7) + .6 * math.sin(x * .97 + z * .61) + .4 * math.sin(x * 1.9 - z * 1.3)
    y = -6.6 + 7.0 * q(-9, -62, z) + .16 * nz(x * .5, z * .5); cam = math.exp(-(((x - 2.4 * math.sin(z * .07)) / 2.2) ** 2)); return y - .12 * cam
GX, GZ = .35, -21.6; GY = hf(GX, GZ) + .04
def general_atras(t):   # visto desde su ejército: primero de espaldas, mirando la muralla; se gira hacia nosotros riéndose
    f = [GX, GY, GZ]; gi = lin(T_GIRA, T_GIRA + .20, t); nuc = gi < .5; sx = abs(math.cos(pi * gi)) * .94 + .06; ja = abs(math.sin(t * 9)); k = {}
    if nuc:
        u = ss(T_GN - .2, T_GN + .2, t) * (1 - ss(T_GIRA - .45, T_GIRA - .2, t)); L = F(60, 180 + 10 * math.sin(t * 4)); R = F(60 - 150 * u, 180 - 560 * u, front=1); hd = [7 * math.sin(t * 2.4), 3 * math.sin(t * 3), 5 * math.sin(t * 1.7)]; face = "k_chulo"; k["nuca"] = 1; b = ss(T_GIRA - .5, T_GIRA - .1, t); f[1] += .05 * ja * b; hd[1] += 12 * ja * b; lean = 3 * math.sin(t * 1.9)
    else:
        w = t - T_GIRA - .1; lean = -6 * math.sin(t * 4.5) * (t < T0[8] - .2); f[1] += .06 * ja * (t < T0[8] - .2); g = ss(T_GIRA + .75, T_GIRA + 1.0, t); L = F(-60 + 40 * g, 230 + 30 * ja - 40 * g, front=1); R = F(150 + 40 * g, -160 - 60 * ja - 200 * g); hd = [0, -10 + 20 * ja + 16 * g * ja, 7 * math.sin(t * 4.5)]; lean += 7 * g * ja; face = "k_contento"; k["oR"] = dict(k="espada", s=.60, r=round(26 + 8 * math.sin(t * 9), 1))
        if t > T0[8] - .2:
            face = "k_contento" if t < tw(8, "sábana!") - .1 else "k_rabia"; k["talk"] = habla(t, T0[8], ult(8)); u = ss(T0[8] - .1, T0[8] + .2, t); q = ss(tw(8, "sábana!") - .15, tw(8, "sábana!") + .10, t); L = F(-60 + 300 * u - 330 * q, 230 - 760 * u + 700 * q + 34 * math.sin(t * 13), front=1); R = F(120 + 60 * q, -60 - 30 * math.sin(t * 6) - 160 * q); k["oR"]["r"] = 20; hd = [4 * math.sin(t * 6), 6 * abs(math.sin(t * 6)), 5 * math.sin(t * 3)]; lean = 3 * math.sin(t * 3)
        if t > T_DISP - .15:
            u = ss(T_DISP - .15, T_DISP + .15, t); s = eo((t - T_TODO) / .14, 3) if t > T_TODO else 0; R = F(120 + 30 * u, -60 - 520 * u + 330 * s, front=1); k["oR"]["r"] = round(10 - 20 * u + 95 * s, 1); L = F(160, 60 - 160 * u); face = "k_rabia"; lean = -5 * u + 13 * s; hd = [0, -10 * u + 16 * s, 0]
        if t > T0[9] - .12: u = ss(T0[9] - .12, T0[9] + .2, t); face = "k_chulo"; R = F(60, 120 + 8 * math.sin(t * 4)); w2 = ss(T_ERR - .35, T_ERR - .1, t); L = F(-120 - 95 * w2 + 16 * math.cos(t * 13) * w2, 60 - 235 * w2 + 16 * math.sin(t * 13) * w2, front=1); k["oR"]["r"] = 60; hd = [3 * math.sin(t * 3), 0, -6 + 4 * math.sin(t * 2.4)]; lean = -3; k["talk"] = None
        if w < .3: k["squash"] = round(.08 * math.exp(-w * 9), 3)
    return PH("gn", f, face, L, R, head=[round(v, 1) for v in hd], lean=round(lean, 1), sx=round(sx, 3), look=[0, 0], **k)
def arqueros_atras(t):
    out = []
    for j, (x, z, w) in enumerate([(-.68, -20.7, "ar0"), (1.42, -20.6, "ar1"), (-1.75, -19.9, "ar2"), (2.6, -19.6, "ar0")]):
        y = hf(x, z) + .04; a = t + j * .7; ja = abs(math.sin(a * 8)); u = ss(T_DISP + .05 * j, T_DISP + .3 + .05 * j, t); s = eo((t - T_TODO - .28 - .04 * j) / .1, 3) if t > T_TODO + .28 + .04 * j else 0; r = ss(T_GIRA, T_GIRA + .3, t) * (1 - ss(T0[8], T0[8] + .3, t)); te = max(0, u - s)
        out.append(PH(w, [x, y + .05 * ja * r, z], "k_chulo", F(120 + 40 * u, 20 - 330 * u + 10 * math.sin(a * 3), front=1), F(60 + 90 * te, 120 - 330 * u, front=1), id=f"q{j}", nuca=1, oL=dict(k="arcoI", s=.8, te=round(te, 2), r=round(10 + 14 * u, 1)), head=[3 * math.sin(a * 2), 6 * ja * r - 12 * u, 5 * math.sin(a * 1.6)], lean=round(3 * math.sin(a * 1.5) + 5 * te, 1)))
    return out
def general_frente(t):   # desde la muralla, con teleobjetivo: busca flechas en el carcaj
    f = [GX, GY, GZ]; u = ss(T_MANO - .35, T_MANO, t); v = ss(T_VAC - .30, T_VAC - .02, t); face = "k_rabia" if t < T_MANO else "k_esfuerzo" if t < T_VAC - .30 else "k_sorpresa"; q = math.sin(t * 15) * (T_MANO < t < T_VAC - .3)
    L = F(60 - 170 * u + 200 * v, 60 - 80 * u - 150 * v, front=1); R = F(150 - 420 * u + 420 * v, 60 - 330 * u + 60 * q + 100 * v, front=1); hd = [-5 * u + 6 * q, 14 * u - 14 * v, -8 * u + 5 * math.sin(t * 6)]; k = dict(oL=dict(k="carcaj", s=1.05, n=0, r=round(-10 * u + 5 * q, 1)) if v < .5 else dict(k="carcajV", s=1.05, r=round(12 * math.sin(t * 16), 1)))
    if t > T_REC: k = {}; k["oL"] = None; c = t - T_REC; L = F(230, -300); R = F(230, -300)
    ch = [PH("gn", f, face, L, R, look=[-6 * u, 8 * u], head=[round(z, 1) for z in hd], lean=round(4 * q - 4 * u, 1), squash=round(.05 * v * math.exp(-max(0, t - T_VAC) * 4), 3), **k)]
    for j, (x, z, w) in enumerate([(-1.75, -22.6, "ar1"), (2.35, -22.5, "ar0"), (-3.4, -22.9, "ar2")]):
        a = t + j; c = ss(T_VAC + .05 * j, T_VAC + .3 + .05 * j, t); ch.append(PH(w, [x, hf(x, z) + .04 + .03 * abs(math.sin(a * 5)), z], "k_rabia" if c < .5 else "k_sorpresa", F(120, 60 - 20 * math.sin(a * 5)), F(110 + 120 * c, 40 - 330 * c, front=1), id=f"q{j}", oR=dict(k="carcajV", s=.9, r=round(10 * math.sin(a * 14), 1)) if c > .3 else None, oL=dict(k="arcoI", s=.72, r=14), look=[8 * math.sin(a * 2), 0], head=[4 * math.sin(a * 3), 5 * math.sin(a * 4), 5 * math.sin(a * 2)]))
    return ch
def general_huye(t):
    w = t - T_LLEGA + .10
    if w < 0: return PH("gn", [GX, GY, GZ], "k_sorpresa", F(230, -330 - 60 * math.sin(t * 14)), F(230, -330 + 60 * math.sin(t * 14)), head=[0, -14, 6 * math.sin(t * 12)])
    x, z = GX - .5 * w, GZ - 3.4 * w; b = abs(math.sin(t * 13)); s = math.sin(t * 13)
    return PH("gn", [x, hf(x, z) + .04 + .16 * b, z], "k_sorpresa", F(330, -420 + 60 * s), F(330, -420 - 60 * s), nuca=1, legIK=dict(hip=[0, 20], L=[-40, -230 * max(0, s)], R=[40, -230 * max(0, -s)], kneeOut=.6), head=[0, 14 * b, 9 * s], lean=round(6 * s, 1))
# ================= patio =================
PX = 200.0
PARED = [PX - 1.80 + .15, 1.35, .25]; TC = [PX + 1.40, 1.27, 0.0]; TN = [-.867, .498]      # golpe en la pared · centro de la sábana y hacia dónde mira
LEN = 3.0; T_SUELTA = T_CAE - .47                                                        # la sábana se hincha despacio y suelta el balón
def bolsa(t):   # cuánto se hunde la tela (igual que en extra92.js)
    q = (t - T_SAB) / LEN
    if q < 0: return 0
    g = q / .07 if q < .07 else math.exp(-(q - .07) * 3.3) * math.cos((q - .07) * 7.5)
    return 1.05 * math.tanh(1.40 * g / 1.05)
def arco(a, b, u, h): p = mix(a, b, u); p[1] += 4 * h * u * (1 - u); return p
def balon(t):
    J = [(C1 - .35, [PX - .44, .50, .80]), (T_J[0], [PX - .40, .50, .80]), (T_J[1], [PX + .26, .66, .78]), (T_J[2], [PX + .02, 1.44, .84]), (T_J[2] + .72, [PX - .26, .15, .80])]
    P0 = [PX - .26, .15, .80]; CAB = [PX - .16, 1.34, .66]; VOL = [PX + .52, .62, .72]
    if t < J[-1][0]:
        for (a, p), (b, q) in zip(J, J[1:]):
            if a <= t < b: return arco(p, q, lin(a, b, t), {T_J[0]: .62, T_J[1]: .95, T_J[2]: .52}.get(b, .22)), 6 * t
    if t < T_PEG: w = t - J[-1][0]; return [P0[0], .15 + .12 * abs(math.sin(w * 13)) * math.exp(-w * 9), .80], 6 * J[-1][0]
    if t < T_PAR: return arco(P0, PARED, lin(T_PEG, T_PAR, t), .10), 0 if t > T_PAR - .04 else 24 * (t - T_PEG)
    if t < T_PAR + .10: k = math.sin(pi * lin(T_PAR, T_PAR + .10, t)); return [PARED[0] - .07 * k, PARED[1], PARED[2]], 0
    if t < T_CAB: return arco(PARED, CAB, lin(T_PAR + .10, T_CAB, t), .10), -16 * (t - T_PAR)
    if t < T_K2: return arco(CAB, VOL, lin(T_CAB, T_K2, t), .42), 7 * (t - T_CAB)
    b = bolsa(t); r = .17; S0 = [TC[0] + TN[0] * r, TC[1], TC[2] + TN[1] * r]
    if t < T_SAB: return arco(VOL, S0, lin(T_K2, T_SAB, t), .06), 26 * (t - T_K2)
    p = [S0[0] - TN[0] * b, S0[1] + .06 * b, S0[2] - TN[1] * b]
    if t < T_SUELTA: return p, 26 * (T_SAB - T_K2) + 5 * eo(lin(T_SAB, T_SAB + .5, t), 2)
    q = t - T_SUELTA; T_ = T_CAE - T_SUELTA; b0 = bolsa(T_SUELTA); y0 = S0[1] + .06 * b0; g0 = 26 * (T_SAB - T_K2) + 5
    x = lambda o: [S0[0] + TN[0] * (o - b0), S0[2] + TN[1] * (o - b0)]
    if q < T_: u = q / T_; a = x(.30 * u); return [a[0], y0 - (y0 - .15) * u * u, a[1]], g0 - 2 * q
    e = q - T_; a = x(.30 + .28 * eo(min(1, e / .6), 2)); return [a[0], .15 + .17 * abs(math.sin(e * 10)) * math.exp(-e * 5.5), a[1]], g0 - 2 * T_ - 2.2 * eo(min(1, e / .6), 2)
def aplasta(t):
    for a, d, k in ((T_PAR, .10, .50), (T_CAB, .08, .30)):
        if a <= t < a + d: u = math.sin(pi * lin(a, a + d, t)); return [round(1 - k * u, 3), round(1 + .5 * k * u, 3), round(1 + .5 * k * u, 3)]
    if T_CAE <= t < T_CAE + .09: u = math.sin(pi * lin(T_CAE, T_CAE + .09, t)); return [round(1 + .1 * u, 3), round(1 - .2 * u, 3), round(1 + .1 * u, 3)]
    return None
def nino(t):
    x, z = keys([(C1, [PX, .50]), (T_SEN, [PX, .50]), (T_K1, [PX + .06, .48]), (T_PEG, [PX - .02, .48]), (T_PAR, [PX + .02, .46]), (T_CAB, [PX - .06, .46]), (T_CAB + .30, [PX + .14, .44]), (T_K2, [PX + .16, .44]), (T_SAB + .35, [PX + .40, .44]), (T_CAE, [PX + .42, .44]), (C2, [PX + .44, .44])], t); f = [x, 0, z]; k = {}
    b = math.sin(t * 9); L = F(150 + 20 * b, 60 - 20 * b); R = F(150 - 20 * b, 60 + 20 * b); hd = [3 * math.sin(t * 5), 3 * math.sin(t * 6), 3 * math.sin(t * 4)]; lean = 2 * math.sin(t * 4.5); face = "k_chulo" if t < T_J[1] - .1 else "k_contento"
    def pata(c, s, lado, sube=300, abre=300):   # c: carga hacia atrás, s: patada hacia fuera (lado -1 izquierda, 1 derecha)
        P = [lado * (abre * s - 150 * c), -sube * s - 150 * c]; o = dict(hip=[-lado * 16 * s, 8], L=[0, 0], R=[0, 0], kneeOut=.5)
        if lado < 0: o["L"] = P; o["rotL"] = 40 * s - 20 * c
        else: o["R"] = P; o["rotR"] = -40 * s + 20 * c
        return o
    for n, a in enumerate([C1 - .35] + T_J):   # toques: pie, pie, rodilla, cabeza
        if a - .2 < t < a + .2:
            c = math.sin(pi * lin(a - .2, a + .2, t))
            if n < 3: k["legIK"] = pata(0, c, -1 if n < 2 else 1, 230 if n < 2 else 330, 130 if n < 2 else 80); hd = [(-5 if n < 2 else 5) * c, 10 * c, -5 * c]; lean = (4 if n < 2 else -4) * c; L = F(150 + 130 * c, 60 - 180 * c); R = F(150 + 130 * c, 60 - 180 * c)
            else: f[1] = .10 * c; hd = [0, -14 * c, 0]; L = F(150 + 120 * c, 60 + 60 * c); R = F(150 + 120 * c, 60 + 60 * c); k["squash"] = round(-.05 * c, 3)
    if T_SEN + .1 < t < T_K1: u = ss(T_SEN + .1, T_SEN + .35, t) * (1 - ss(T_K1 - .22, T_K1, t)); R = F(150 + 190 * u, 60 - 270 * u + 26 * math.sin(t * 13) * u, front=1); L = F(150 + 60 * u, 60 + 50 * u); hd = [8 * u, -5 * u, 7 * u]; lean = 5 * u; f[1] = .035 * abs(math.sin(t * 9)) * u      # señala la ropa tendida
    if T_K1 <= t < T_PAR + .04:   # chut a la izquierda, a la pared
        c = ss(T_K1, T_PEG - .06, t) * (1 - ss(T_PEG - .06, T_PEG + .02, t)); s_ = eo(lin(T_PEG - .06, T_PEG + .04, t), 3) * (1 - ss(T_PEG + .12, T_PAR + .04, t)); k["legIK"] = pata(c, s_, -1); lean = 13 * c - 15 * s_; hd = [-8 * s_, -6 * c, -6 * s_]; L = F(170 + 130 * c + 60 * s_, 60 - 230 * c - 60 * s_); R = F(170 + 130 * c + 120 * s_, 60 - 160 * c - 260 * s_); face = "k_esfuerzo" if t < T_PEG + .1 else "k_contento"
    if T_PAR + .04 <= t < T_CAB: u = ss(T_PAR + .04, T_CAB, t); face = "k_sorpresa"; hd = [-5 * u, -5 * u, -4 * u]; L = F(150 + 120 * u, 60 - 300 * u); R = F(150 + 120 * u, 60 - 300 * u); lean = 3 * u; k["squash"] = round(-.04 * u, 3)      # ¡que vuelve!
    if T_CAB <= t < T_CAB + .42: y = t - T_CAB; e = math.exp(-y * 6); q = 1 - ss(T_CAB + .25, T_CAB + .42, t); face = "k_esfuerzo" if y < .20 else "k_rabia"; hd = [14 * e * q, 22 * e * q, 15 * e * math.cos(y * 16) * q]; lean = 13 * e * q; L = F(270, -240 + 200 * ss(0, .3, y)); R = F(270, -240 + 200 * ss(0, .3, y)); k["squash"] = round(.17 * e * math.cos(y * 20) * q, 3); f[1] = .07 * math.sin(pi * lin(0, .26, y))      # ¡clonc! en la cabeza
    if T_CAB + .42 <= t < T_SAB + .06:   # volea con rabia a la derecha
        c = ss(T_CAB + .28, T_K2 - .06, t) * (1 - ss(T_K2 - .06, T_K2 + .02, t)); s_ = eo(lin(T_K2 - .06, T_K2 + .04, t), 3) * (1 - ss(T_K2 + .16, T_SAB + .06, t)); k["legIK"] = pata(c, s_, 1, 400, 340); lean = -14 * c + 17 * s_; hd = [9 * s_, -6 * c, 7 * s_]; L = F(170 + 130 * c + 130 * s_, 60 - 180 * c - 280 * s_); R = F(170 + 130 * c + 60 * s_, 60 - 240 * c - 60 * s_); f[1] = .12 * s_; face = "k_rabia"
    if t >= T_SAB + .06:   # se queda mirando y luego lo celebra
        u = ss(T_SAB + .06, T_SAB + .34, t); v = ss(T_CAE + .02, T_CAE + .16, t); w = math.sin(t * 12); face = "k_sorpresa" if t < T_CAE + .06 else "k_contento"; hd = [8 * u, -6 * u + 5 * math.sin(t * 7), 5 * math.sin(t * 5)]; lean = 6 * u * (1 - v) + 4 * w * v; L = F(150 + 110 * u, 60 - 180 * u - 190 * v + 24 * w); R = F(150 + 110 * u, 60 - 180 * u - 190 * v - 24 * w); f[1] = .10 * abs(math.sin((t - T_CAE) * 10)) * v + .015 * abs(w) * u; k["squash"] = round(.03 * w * u, 3)
    return PH("ni", f, face, L, R, head=[round(q, 1) for q in hd], lean=round(lean, 1), **k)
# ================= cámara =================
def sway(p, T, k=1): return [p[0] + .018 * k * N(T * 1.3, 1), p[1] + .013 * k * N(T * 1.1, 2), p[2] + .012 * k * N(T * .9, 3)]
K1 = [(0, [.52, 1.92, 3.20, .04, 1.18, -1, 46]), (1.2, [.36, 1.84, 3.00, -.02, 1.22, -1, 46]), (T_ZO, [.34, 1.92, 2.65, .06, 1.22, -2, 45]),
      (T_ZO + .55, [1.0, 2.75, .55, .9, -2.6, -20, 44]), (T_ZB - .35, [1.15, 2.95, .10, .9, -3.6, -24, 41]), (T_ZB + .15, [.35, 2.05, 2.1, -.10, 1.35, -1, 45]), (T_F1 + .05, [.02, 1.74, 2.05, -.12, 1.55, -.7, 44]),
      (T_CP + .2, [.16, 1.62, 3.0, .10, 1.30, -.7, 46]), (T_FR, [.40, 1.58, 3.85, .30, 1.16, -.4, 46]), (T_TU, [.26, 1.56, 3.75, .26, 1.18, -.4, 46]), (T0[2] - .2, [.18, 1.58, 3.70, .20, 1.18, -.4, 46]), (T_PIDE, [.06, 1.60, 3.55, .13, 1.24, -.4, 46]), (T_SALTO - .2, [.10, 1.60, 3.50, .16, 1.24, -.4, 46]),
      (T_SALTO + .5, [.50, 1.52, 4.55, .50, 1.18, -.5, 47]), (T_S[0], [.50, 1.50, 4.85, .50, 1.20, -.5, 47]), (T_S[1], [.46, 1.50, 4.85, .48, 1.20, -.5, 47]), (T_S[2], [.66, 1.50, 4.55, .68, 1.18, -.5, 47]), (T_E, [.82, 1.52, 4.15, .86, 1.16, -.5, 47]),
      (T_E + 1.05, [1.35, 1.48, 3.60, 1.72, 1.18, -.5, 47]), (T_E + 2.2, [2.75, 1.45, 3.75, 3.25, 1.16, -.5, 47]), (T0[5] - .1, [3.65, 1.48, 3.75, 3.85, 1.16, -.4, 47]), (T_TIR, [3.50, 1.48, 3.75, 3.50, 1.14, -.3, 46]), (T_CALZ, [3.42, 1.55, 3.75, 3.46, 1.20, -.4, 46]), (T_BU, [3.55, 1.55, 3.75, 3.58, 1.18, -.4, 46]),
      (T_BU + .7, [4.30, 1.54, 4.90, 4.32, 1.20, -.3, 47]), (T_OYE + .3, [4.32, 1.54, 4.85, 4.34, 1.20, -.3, 47]), (T_PLOF - .1, [4.24, 1.54, 4.35, 4.26, 1.18, -.3, 46]), (T_SALE - .02, [4.45, 1.58, 2.90, 4.50, 1.34, -.7, 47])]
AM = (T_ZB + T_F1) / 2
def cam_dentro(t): v = keys(K1, t); return sway(v[:3], t, 1), v[3:6], v[6]
def cam_fuera(t):   # sale por entre la ropa, se gira hacia el castillo y retrocede hasta detrás del general
    P = keys([(T_SALE - .02, [4.45, 1.58, 2.9]), (T_SALE + .30, [4.25, 1.70, -1.2]), (T_FU, [2.6, 1.9, -4.6]), (T_FU + .45, [1.5, 1.70, -5.7]), (T_FU + 1.0, [1.2, 1.35, -7.6]), (T_GN - .30, [.95, -2.7, -22.8]), (T_GN + .15, [.80, -4.05, -25.1]), (T_GIRA, [.52, -4.15, -25.0]), (T0[8], [.40, -4.15, -25.1]), (T0[9] - .1, [.42, -4.15, -24.8]), (T_ERR, [.32, -4.15, -24.05]), (C1, [.30, -4.15, -23.85])], t)
    q = ss(T_SALE + .12, T_FU, t); L1 = [4.5 + .4 * q, 1.4 - 2 * q, -12]; a = pi * q      # giro de 180° sobre sí misma
    d = [math.sin(a) * -9, -.12 - .5 * math.sin(a), -math.cos(a) * 9]; lk = add(P, d)
    if t > T_FU: u = ss(T_FU, T_FU + .4, t); lk = mix(lk, [.6, 1.10, -.7], u)
    if t > T_FU + .55: lk = mix(lk, [.40, -3.55, -14], ss(T_FU + 1.0, T_GN, t)); lk = mix(lk, [GX + .02, GY + 1.42, GZ], ss(T0[9] - .3, T_ERR, t))
    f = 47 + 8 * math.sin(pi * q) - 5 * ss(T_FU, T_GN, t) - 1 * ss(T_GN, T_GIRA, t) - 5 * ss(T0[9] - .2, T_ERR + .1, t); return sway(P, t, .8), lk, f
def cam_patio(t):
    v = keys([(C1, [PX + .02, 1.02, 3.95, PX + .02, .92, 0, 46]), (T_J[1], [PX + .10, 1.05, 4.05, PX + .10, 1.00, 0, 46]), (T_SEN + .55, [PX + .26, 1.12, 4.45, PX + .40, 1.02, 0, 46]), (T_K1, [PX + .15, 1.12, 4.35, PX + .10, 1.00, 0, 46]), (T_PEG, [PX - .08, 1.15, 4.30, PX - .38, 1.02, 0, 46]), (T_PAR, [PX - .30, 1.22, 4.00, PX - 1.28, 1.16, .1, 46]), (T_PAR + .14, [PX - .30, 1.22, 3.95, PX - 1.22, 1.16, .1, 46]), (T_CAB + .04, [PX - .10, 1.18, 4.05, PX - .46, 1.08, .1, 46]), (T_K2, [PX + .22, 1.12, 4.15, PX + .38, 1.02, 0, 46]), (T_SAB, [PX + .36, 1.12, 4.35, PX + .96, 1.04, 0, 46]), (T_SAB + .40, [PX + .36, 1.16, 4.30, PX + 1.20, 1.10, -.1, 46]), (T_CAE, [PX + .40, 1.02, 4.20, PX + .86, .58, 0, 46]), (C2, [PX + .42, .98, 4.15, PX + .82, .56, 0, 46])], t); return sway(v[:3], t, .8), v[3:6], v[6]
K2 = [(C2, [-.10, .95, 3.9, .02, 1.85, -1, 52]), (T_SOL + .3, [-.05, .92, 3.95, .04, 2.05, -1, 53]), (T_IMP - .1, [.0, 1.10, 3.95, .05, 1.55, -1, 50]), (T_IMP + .35, [-.05, 1.42, 3.80, .05, 1.20, -.5, 47]), (T_IMP + 1.15, [1.35, 1.42, 2.95, 1.50, 1.24, -.7, 47]), (T_IMP + 2.15, [2.30, 1.40, 2.85, 2.42, 1.26, -.7, 47]), (T_IMP + 2.9, [1.45, 1.44, 3.7, 1.32, 1.22, -.7, 48]), (T_FI - .15, [.42, 1.48, 4.55, .40, 1.20, -.7, 50]), (T_FI + .8, [.34, 1.47, 4.30, .38, 1.24, -.7, 50]), (T_FIN_F, [.36, 1.50, 4.05, .38, 1.24, -.7, 50]),
      (T_TELE, [.20, 1.90, 2.9, .10, 1.50, -1, 46]), (T_TELE + .38, [.42, 2.95, .85, GX + .1, GY + 1.25, GZ, 11.5]), (T_VAC, [.45, 2.95, .80, GX, GY + 1.30, GZ, 9.6]), (T_REC, [.45, 2.95, .82, GX, GY + 1.30, GZ, 9.2]), (T_REC + .42, [.18, 1.65, 3.65, .14, 1.20, -.4, 47]), (T_COGE + .4, [.12, 1.55, 3.95, .18, 1.16, -.3, 47]), (T_YA + .2, [.18, 1.54, 3.95, .22, 1.16, -.3, 47]), (T_TR3, [.28, 1.54, 3.80, .28, 1.18, -.3, 47]), (T_MIL - .15, [.24, 1.58, 3.65, .20, 1.16, -.3, 47]), (T_MIL + .35, [.12, 1.95, 4.55, .12, 1.00, -.3, 48]), (T_DEV, [.10, 1.85, 4.05, .10, 1.10, -.6, 48]),
      (T_SUE - .05, [.10, 1.95, 3.75, .10, 1.30, -2, 47]), (T_SUE + .22, [.12, 2.6, 2.3, .15, 1.0, -9, 42]), (T_LLEGA, [.25, 3.10, .6, .2, -3.2, -27, 27]), (T_VU - .12, [.25, 3.10, .5, .1, -2.7, -31, 27]), (T_VU + .30, [.10, 1.56, 4.30, .10, 1.20, -.3, 46]), (T_LEV + .4, [.06, 1.54, 4.20, .08, 1.20, -.3, 46]), (T_LEV + 1.3, [-.04, 1.54, 4.55, -.03, 1.18, -.3, 46]), (T_Y + .4, [-.06, 1.54, 4.40, -.05, 1.20, -.3, 46]), (TOT, [-.04, 1.55, 4.05, -.04, 1.22, -.3, 46])]
def cam_dentro2(t): v = keys(K2, t); return sway(v[:3], t, .9 if v[6] > 30 else .25), v[3:6], v[6]
# ================= efectos =================
def agua_cubo(t, a, P0, P1, sd):
    x = t - a + .06
    if not 0 <= x < .75: return []
    b = []
    for j in range(46):
        r = H(j, sd); x1 = x - .05 * H(j, sd + 1); D = .20 + .08 * H(j, sd + 2)
        if x1 <= 0: continue
        T = [P1[0] + (H(j, sd + 3) - .5) * 1.25, P1[1] + (H(j, sd + 4) - .5) * 1.1, P1[2]]
        if x1 < D: u = x1 / D; p = mix(P0, T, u); p[1] += .35 * math.sin(pi * u); v = [(T[0] - P0[0]) * 3, 1 - 3 * u]; q = .035 + .05 * r
        else: y = x1 - D; p = [T[0] + (H(j, sd + 5) - .5) * 1.7 * y, T[1] + (.9 * H(j, sd + 6)) * y - 4.6 * y * y, T[2] + .9 * y * H(j, sd + 7)]; v = [0, -2 * y - .2]; q = (.02 + .03 * r) * (1 - y / .7)
        if q > .002: b.append(r3(p) + [round(q, 4), round(v[0], 2), round(v[1], 2)])
    return [dict(t="agua", b=b)]
def goteo(t, xs, n=22, sd=700):
    return dict(t="agua", b=[[round(xs[0] + (xs[1] - xs[0]) * H(j, sd), 3), round(.58 - 3.2 * u * u * .5, 3), -.70, .012 + .008 * H(j, sd + 2), 0, -1.2] for j in range(n) for u in [((t * 1.5 + H(j, sd + 1)) % 1) * .58]], a=.9)
def vapor(t, P, a, sd, k=1.0, z=-.42):
    x = t - a
    if not 0 <= x < 1.5: return []
    return [[round(P[0] + (H(j, sd) - .5) * (.18 + .7 * x), 3), round(P[1] + (.12 + .75 * H(j, sd + 1)) * x * 1.25 + (H(j, sd + 2) - .5) * .12, 3), z, round((.07 + .20 * eo(x / 1.2, 2)) * (.6 + .7 * H(j, sd + 3)) * k, 3), round(.62 * min(1, x * 9) * (1 - x / 1.5) ** 1.1, 3)] for j in range(9)]
UVX = dict(A=(-2.36, 1.12), B=(-1.16, 1.16), C=(.06, 1.14), D=(1.26, 1.12), H=(2.56, 1.12), E=(-3.72, 1.18))
def ptela(k, u, v): x0, w = UVX[k]; return [x0 + u * w, 2.18 - v * 1.6, -.70]
def sacude(fx, t, t0, dx, dy, i, d=.55):
    y = t - t0; d = max(d, .55)
    if 0 <= y < d: fx.append(dict(t="sacude", am=round(max(dx, dy) * math.exp(-y * 9) * (1 - y / d) + .3, 2), dx=round(dx * math.exp(-y * 9) * math.sin(i * 2.6), 1), dy=round(dy * math.exp(-y * 9) * math.sin(i * 3.7), 1)))
def frame(i):
    t = i / FPS; s = dict(t=round(t, 3)); fx, bg, ch, fle, mon = [], [], [], [], []; n2 = i // 2; pos = {}; rot = {}; hide = []
    dentro1 = t < T_SALE + .34; fuera = T_SALE - .02 <= t < C1; patio = C1 <= t < C2; dentro2 = t >= C2
    te = dict(T=round(t, 3), w=round(viento(t), 3), items=telas(t), luz=.42)
    if patio:
        p, l, f = cam_patio(t); s["mood"] = "patio"; b, g = balon(t); pos["balon"] = r3(b); rot["balon"] = [round(-g, 3), round(g * .3, 3), 0]; ch = [nino(t)]
        te["items"] = dict(P1=dict(drop=1, wi=.45, cap=1.05, hits=[[.5, .5, T_SAB, 1.40, .50, LEN]] if t >= T_SAB else []), P2=dict(drop=1), P3=dict(drop=1), P4=dict(drop=1), P5=dict(drop=1)); te["w"] = .55; te["luz"] = .30; hide += ["bandera"] + ([] if t >= T_PAR + .03 else ["grieta"])
        e = aplasta(t)
        if e: s["esc"] = e
        if T_PEG < t < T_PAR + .06 or T_K2 < t < T_SAB + .06 or T_PAR + .1 < t < T_CAB + .03:   # estela del balón
            a0 = T_PEG if t < T_PAR + .08 else T_PAR + .1 if t < T_CAB + .05 else T_K2; fx.append(dict(t="rastro", pts=[r3(balon(max(a0, t - .15 + .15 * n / 7))[0]) for n in range(8)], w=26 if a0 != T_PAR + .1 else 16, a=.75))
        for a in (T_PEG, T_K2):   # golpe del pie
            y = t - a; q = balon(a)[0]
            if 0 <= y < .4: bg.append(dict(t="masa", b=polvareda([q[0], .02, q[2] - .1], y, 9, .06, 30, .5), col="#8fb45c", som="#7a9a50", ink=0, ic="#4e6a34"))
        y = t - T_PAR; q = [PX - 1.78, 1.35, .25]
        if .03 <= y < .42: bg.append(dict(t="masa", b=[[round(q[0] + .12 + 1.5 * eo(y / .5, 2) * (.3 + H(n, 41)) * .7, 3), round(q[1] + (H(n, 42) - .35) * 1.3 * eo(y / .5, 2) - 1.6 * y * y, 3), round(q[2] + (H(n, 43) - .3) * .8 * y, 3), round((.03 + .06 * H(n, 44)) * (1 - y / .42), 4)] for n in range(24)], col="#f2ead8", som="#cfc2a4", ink=.6, ic="#8a7a5a"))
        if 0 <= y < .16: fx.append(dict(t="conc", x=440, y=800, r0=round(330 + 900 * y), sd=n2, a=round(.8 * (1 - y / .16), 2), col="rgba(255,252,240,.9)"))
        sacude(fx, t, T_PAR, 22, 26, i, .5); sacude(fx, t, T_CAB, 10, 16, i, .3)
        y = t - T_SAB
        if 0 <= y < .25: fx.append(dict(t="conc", x=620, y=860, r0=round(420 + 700 * y), sd=n2, a=round(.5 * (1 - y / .25), 2), col="rgba(255,252,240,.8)"))
        if t < C1 + .14: fx.append(dict(t="barrido", dx=round(500 * (1 - (t - C1) / .14))))
        if t > C2 - .10: fx.append(dict(t="barrido", dx=round(600 * ss(C2 - .10, C2, t))))
    elif fuera and t >= T_SALE + .34:
        p, l, f = cam_fuera(t); s["mood"] = "castillo"; hide += ["bandera"] if t < T_FU else []
        k = ss(T_FU - .25, T_FU + .1, t); te["ks"] = round(k, 2); te["luz"] = .46; te["sil"] = [[-1.75 + .25 * math.sin(t * .9), .04 * abs(math.sin(t * 5)), 2, round(.5 + .5 * math.sin(t * 3.1), 2)], [-.55 + .3 * math.sin(t * 1.3 + 1), .05 * abs(math.sin(t * 6)), 2, round(.5 + .5 * math.sin(t * 5), 2)], [.75 + .3 * math.sin(t * 1.1 + 2), .04 * abs(math.sin(t * 7)), 0, round(.5 + .5 * math.sin(t * 4 + 1), 2)], [1.95 + .25 * math.sin(t * 1.0), .03 * abs(math.sin(t * 6)), 1, round(.5 + .5 * math.sin(t * 6), 2)], [-4.4 + .3 * math.sin(t), 0, 0, .4], [3.2 + .3 * math.sin(t * 1.2), 0, 2, .6]]
        te["items"].pop("camis", 0)
        if t > T_FU + .45: ch = arqueros_atras(t) + [general_atras(t)]
        if t < T_FU + .1: fx.append(dict(t="barrido", dx=round(700 * math.sin(pi * lin(T_SALE + .2, T_FU + .1, t)))))
        if t < T_FU + .2: s["ej"] = dict(p="aim", T=round(t, 3)) if t < T_FU - .22 else None
        if T_FU + .95 < t < T_GN + .1: k = math.sin(pi * lin(T_FU + .95, T_GN + .1, t)); fx.append(dict(t="tunel", x=540, y=860, u=round(-(t - T_FU) * 1.5, 3) % 1, r0=560, a=round(.4 * k, 2)))
        if T_GIRA + .02 < t < T_GIRA + .5: y = t - T_GIRA - .02; bg.append(dict(t="masa", b=polvareda([GX, GY, GZ - .1], y, 12, .10, 60), **POLVO))
        if t > T_TODO: y = t - T_TODO; fx += ([dict(t="conc", x=540, y=760, r0=620, sd=n2, a=round(.85 - 1.7 * y, 2))] if y < .45 else [])
        sacude(fx, t, T_TODO, 26, 18, i)
        if t > T_TODO + .30: s["nube"] = [dict(n=60, sd=5, c=round(t - T_TODO - .30, 3), sal=.35, D=1.5, de=[-6, 6, -25, -20], a=[-6, 6, .6, 2, -.8], arco=5, k=1.2)]
        if t > T_ERR - .1: y = t - T_ERR; fx.append(dict(t="flare", p=[GX + .32, GY + 2.28, GZ - .1], r=round(70 * max(0, math.sin((y + .1) * 4.2)) ** 2, 1), rot=round(t, 2), l=6)); fx.append(dict(t="conc", x=540, y=800, r0=680, sd=n2, a=round(.45 * ss(T_ERR, C1, t), 2), col="rgba(20,10,8,.8)"))
        if t > C1 - .10: fx.append(dict(t="barrido", dx=round(600 * ss(C1 - .10, C1, t))))
    else:
        s["mood"] = "castillo" if t < C1 else "volea"; te["luz"] = .30 if t < C1 else .60; te["somb"] = int(dentro2)
        p, l, f = (cam_fuera(t) if fuera else cam_dentro(t)) if dentro1 else cam_dentro2(t)
        s["ej"] = dict(p="aim" if t < C2 or t < T_VAC - .3 else "vacio", T=round(t, 3))
        lv = lavandero(t); cp = capitan(t); ch = [c for c in burlones(t) + [cp, lv] if c]
        if dentro1:
            # flecha que hace de pinza
            for (a, P, d) in ((T_F1, [-.02, 2.17, -.70], [-.10, -.12, 1]), (T_F2, [1.22, 1.96, -.70], [.05, -.10, 1])):
                q = t - a
                if q >= -.14:
                    u = min(0, q); w = golpe(t, a, 7, 42) * .28; fle.append(dict(p=r3(add(P, d, u * 60 - .18)), d=r3([d[0] + w, d[1] + w * .6, d[2]]), k=1.15))
                if 0 <= q < .22: fx += [dict(t="flare", p=P, r=round(120 * (1 - q / .22), 1), rot=.5, l=5), dict(t="aro", p=P, r=round(.05 + 1.4 * q, 2), w=round(13 * (1 - q / .22), 1), a=round(1 - q / .22, 2))]
                sacude(fx, t, a, 20, 14, i, .35)
            if T_FR - .1 <= t < T_FR + .5: bg.append(dict(t="masa", b=polvareda([.85, .02, .35], t - T_FR + .1, 12, .10, 70), **POLVO))
            if T_SALTO + .45 <= t < T_SALTO + .95: bg.append(dict(t="masa", b=polvareda([.42, .02, .2], t - T_SALTO - .45, 12, .09, 72), **POLVO))
            for a, P0, P1, sd in ((T_S[0], [-.12, 1.15, .1], [-.62, 1.45, -.62], 100), (T_S[1], [-.35, 1.15, .1], [-1.0, 1.45, -.62], 120), (T_S[2], [.72, 1.15, .1], [.95, 1.55, -.62], 140)):
                bg += agua_cubo(t, a, P0, P1, sd)
                if 0 <= t - a - .14 < .16: y = t - a - .14; fx.append(dict(t="flare", p=P1, r=round(80 * (1 - y / .16), 1), rot=.3, l=4))
            if t > T_S[0] + .3: x0 = max(-2.2, lv["foot"][0] - 2.6); bg.append(goteo(t, [x0, x0 + 4.2]))
            if T_E + .2 < t < T0[5]: fx.append(dict(t="brasas", b=[[round(lv["foot"][0] - 2 + ((H(j, 80) + t * .35) % 1) * 4, 3), round(.4 + 2.2 * H(j, 81) + .1 * math.sin(t * 3 + j), 3), round(-.3 + 1.2 * H(j, 82), 3), .010] for j in range(16)], col="rgba(255,250,235,.6)", a=.7))
            # el desnudo relámpago: nube de polvo, chispas y ropa volando
            if T_TIR + .06 <= t < T_NU + .30:
                y = t - T_TIR - .06; q = math.sin(pi * min(1, y / .72)) ** .6; fx.append(dict(t="masa", b=[[round(3.08 + math.cos(j * 2.4 + t * 5) * .36 * (.4 + H(j, 90)), 3), round(.2 + 1.55 * H(j, 91), 3), round(.34 + .12 * math.sin(j), 3), round((.16 + .20 * H(j, 92)) * q * (.85 + .3 * math.sin(t * 22 + j)), 3)] for j in range(26)], col="#efe4c8", som="#c9b890", ink=.8, ic="#6e5a3a"))
                fx.append(dict(t="conc", p=[3.08, 1.1, .3], r0=520, sd=n2, a=round(.8 * q, 2)))
            sacude(fx, t, T_TIR + .05, 26, 16, i, .5)
            if T_TIR + .1 <= t < T_CALZ - .3 and False: pass
            if 0 <= t - T_CALZ < .25: y = t - T_CALZ; fx.append(dict(t="flare", p=[4.12, 1.95, -.6], r=round(110 * (1 - y / .25), 1), rot=.4, l=6))
            if T_PLOF - .10 <= t: # la prenda mojada vuela a la cara del burlón
                w = t - T_PLOF; P = mix([4.0, 1.42, .3], [4.34, 1.36, .36], lin(-.10, 0, w)); P[1] -= .10 * max(0, w); ch.append(dict(who="lv", id="trapo", svgx=dict(k="obj", o=dict(k="ropa", s=.78 if w >= 0 else .6, r=round(40 * w * (w < 0) + 5 * math.sin(t * 9), 1))), foot=r3([P[0], P[1], .42]), pivot=[0, 0], H=1.4, noCast=True, face="k_chulo", zBias=.6))
                if 0 <= w < .5: fx.append(dict(t="agua", b=[[round(4.34 + math.cos(j * .52) * (.2 + 2.2 * w) * (.5 + H(j, 96)), 3), round(1.36 + math.sin(j * .52) * (.2 + 1.8 * w) * (.5 + H(j, 97)) - 3.5 * w * w, 3), .45, round(.035 * (1 - w / .5), 4), math.cos(j * .52) * 3, math.sin(j * .52) * 3] for j in range(18)]))
                sacude(fx, t, T_PLOF, 18, 12, i, .3)
            if fuera: u = lin(T_SALE, T_SALE + .34, t); fx.append(dict(t="paño", u=round(u * .62, 3)))
            if t < T_F1 + 3 or t > 0: pos["cajon"] = [CX, 0, -.2]
            if t >= MUDA: pos["barril"] = [2.0, -9, -.26]
            if T_ZO + .3 < t < T_ZB - .1:   # el ejército: brillos en las puntas
                for j in range(5): a = (t * 1.1 + H(j, 40)) % 1; fx.append(dict(t="flare", p=[round(-3.5 + 9 * H(j + int(t * 1.1 + H(j, 40)) * 7, 41), 2), round(hf(1, -28) + 2.0, 2), -27 - 6 * H(j, 42)], r=round(26 * math.sin(pi * a), 1), rot=.4, l=4))
        else:
            hide += ["cajon", "barril"]; hide += ["cesto"] if t > T_REC else []
            s["clav"] = clavadas(t) if t < T_REC + 6 else []
            c = t - C2 + .55
            if t < T_FUE + .8: s["nube"] = [dict(n=520, sd=11, c=round(c, 3), sal=1.25, D=2.05, de=[-24, 24, -52, -24], a=[-7, 7, .5, 2.0, -.8], arco=12, k=1.5), dict(n=260, sd=23, c=round(c - 1.35, 3), sal=1.9, D=1.9, de=[-20, 20, -50, -24], a=[-7, 7, .5, 2.0, -.8], arco=10, k=1.4)]
            if T_FUE - .9 < t < T_TELE + .6: s["nube"] = s.get("nube", []) + [dict(n=70, sd=37, c=round(t - T_FI + 1.75, 3), sal=1.5, D=1.8, de=[-16, 16, -46, -24], a=[-6, 6, .6, 2.0, -.8], arco=8, k=1.6, fuego=1, kf=1.5)]
            # sombra que barre la muralla
            u = ss(T_SOL - .15, T_IMP - .1, t) * (1 - ss(T_IMP + 1.6, T_IMP + 2.8, t))
            if u > 0: fx.append(dict(t="sombra", y=round(-300 + 2700 * ss(T_SOL - .2, T_IMP - .1, t)), a=round(.30 * (1 - ss(T_IMP + .2, T_IMP + 1.5, t)), 3)))
            if t < C2 + .14: fx.append(dict(t="barrido", dx=round(500 * (1 - (t - C2) / .14))))
            if T_IMP - .05 < t < T_FUE:
                sacude(fx, t, T_IMP, 22, 20, i); g = max([math.exp(-(t - T_IMP - q[3]) * 9) for q in GR if t >= T_IMP + q[3]] or [0]); fx.append(dict(t="sacude", am=round(8 * g, 2), dx=round(8 * g * math.sin(i * 2.6), 1), dy=round(8 * g * math.sin(i * 3.7), 1)))
            vb = []
            for j, c_ in enumerate(FUE): P = ptela(c_[0], c_[1], c_[2]); vb += vapor(t, P, c_[3] + .02, 200 + j * 9, 1.15)
            if vb: bg.append(dict(t="vapor92", b=vb))
            for c_ in FUE:
                y = t - c_[3]
                if 0 <= y < .30: P = ptela(c_[0], c_[1], c_[2]); fx.append(dict(t="brasas", b=[[round(P[0] + math.cos(j) * y * (.6 + 1.4 * H(j, 210)), 3), round(P[1] + math.sin(j) * y * 1.2 - 1.8 * y * y, 3), -.42, round(.018 * (1 - y / .3), 4)] for j in range(14)])) if False else bg.append(dict(t="brasas", b=[[round(P[0] + math.cos(j) * y * (.6 + 1.4 * H(j, 210)), 3), round(P[1] + math.sin(j) * y * 1.2 - 1.8 * y * y, 3), -.42, round(.018 * (1 - y / .3), 4)] for j in range(14)]))
            if T_IMP < t < T_TELE + .2: bg.append(goteo(t, [-2.3, 2.4], 26))
            if T_TELE + .02 < t < T_REC + .42:   # teleobjetivo sobre el general
                if t < T_REC + .3: s["ej"]["q"] = None; ch = (general_frente(t) if t > T_TELE + .12 else []) + (ch if t < T_TELE + .30 or t > T_REC + .05 else [])
                k = math.sin(pi * lin(T_TELE, T_TELE + .38, t)) + math.sin(pi * lin(T_REC, T_REC + .42, t)); fx.append(dict(t="zoomb", k=round(.22 * k, 3), x=540, y=900)) if k > .05 else None
                for j in range(6):
                    y = t - T_VAC - .02 * j   # del carcaj vacío solo cae polvillo
                if 0 <= t - T_VAC < .9: y = t - T_VAC; fx.append(dict(t="masa", b=[[round(GX - .42 + (H(j, 230) - .5) * .25, 3), round(GY + 1.05 - 1.4 * y * H(j, 231) - .3 * y, 3), GZ + .3, round(.025 * (1 - y / .9), 4)] for j in range(9)], col="#d8c8a0", som="#b8a47c", ink=.4, ic="#7d6a4a"))
            if T_COGE + .3 < t < T_COGE + .8: y = t - T_COGE - .3; fx.append(dict(t="arco", px=[430, 780], r=round(300 + 200 * y), a=round(.7 * (1 - y / .5), 2)))
            if t > T_YA - .3 and t < T_VU + 9:
                m = ss(T_YA - .1, T_MIL, t); g = 1 + .0 * t; mon = [[-1.95, 0, .75, int(60 * m), 0], [-1.0, 0, .95, int(80 * m), 0], [.15, 0, 1.0, int(90 * ss(T_TR3, T_MIL + .1, t)), 0], [1.25, 0, .92, int(90 * ss(T_TR3 + .1, T_MIL + .15, t)), 0], [2.1, 0, .7, int(60 * m), 0], [-2.7, 0, .3, int(50 * m), 0]]
                if t >= T_DEV: v = 1 - ss(T_DEV + .05, T_DEV + .60, t); mon = [[q[0], q[1], q[2], max(24 if abs(q[0]) > 1.5 else 0, int(q[3] * v)), 0] for q in mon]
            y = t - T_MIL
            if 0 <= y < .5: fx += [dict(t="conc", x=540, y=900, r0=600, sd=n2, a=round(.85 - 1.7 * y, 2))]; bg.append(dict(t="masa", b=polvareda([.1, .02, .9], y, 26, .20, 75, 1.5), **POLVO))
            sacude(fx, t, T_MIL, 10, 30, i)
            if t >= T_DEV - .01 and t < T_VU + .25:
                w = t - T_SUE
                if w > 0: s["nube"] = [dict(n=700, sd=51, c=round(w, 3), sal=.55, D=1.05, y0=1.5, de=[-6, 6, -1.3, -.8], a=[-20, 20, 0, 0, 0], zz=[-52, -20], arco=5, k=1.5, queda=1)]
                s["ej"] = dict(p="vacio", T=round(t, 3), corre=round(T_LLEGA - .25, 3)); ch = ch + ([general_huye(t)] if t > T_SUE + .1 else [])
                if 0 <= w < .35: fx += [dict(t="conc", x=540, y=820, r0=560, sd=n2, a=round(.9 - 2.6 * w, 2))]
                sacude(fx, t, T_SUE, 16, 26, i)
                y = t - T_LLEGA + .1
                if 0 <= y < 1.2: bg.append(dict(t="masa", b=[q for j in range(12) for q in polvareda([-5 + 10 * H(j, 240), hf(0, -24 - 14 * H(j, 241)) + .1, -23 - 14 * H(j, 241)], (y - .5 * H(j, 242)) * .7, 7, .42, 250 + j, .8) if y > .5 * H(j, 242)], **POLVO))
                if t > T_VU - .12 or T_SUE + .05 < t < T_LLEGA: k = math.sin(pi * lin(T_VU - .12, T_VU + .30, t)) if t > T_VU - .2 else .6 * math.sin(pi * lin(T_SUE + .05, T_LLEGA, t)); fx.append(dict(t="zoomb", k=round(.16 * k, 3), x=540, y=880))
            if t >= T_VU:
                s["ej"] = dict(p="vacio", T=round(t, 3), corre=round(T_LLEGA - .25, 3)) if t < T_LLEGA + 5 else None; s["clav"] = []
                s["nube"] = s.get("nube") or [dict(n=700, sd=51, c=9, sal=.55, D=1.05, y0=1.5, de=[-6, 6, -1.3, -.8], a=[-20, 20, 0, 0, 0], zz=[-52, -20], arco=5, k=1.5, queda=1)]
                u = ss(T_LEV + .1, T_LEV + .5, t)
                if u > 0:
                    P = calz_mano(t); q = math.radians(5 * math.sin(t * 3.1)); fx.append(dict(t="rayos", o=[430, 250], l=520, a=round(.60 * u, 2), h=[[r3([P[0] + (x * math.cos(q) - y * math.sin(q)) * CZS / 1118, P[1] - (x * math.sin(q) + y * math.cos(q)) * CZS / 1118, P[2]]), round(r * .42, 1)] for x, y, r in HOY]))
                for a0 in (T_Y + .45, T_Y + 1.17):
                    y = t - a0
                    if 0 <= y < .22: fx.append(dict(t="flare", p=[-.35 if a0 < T_Y + .8 else -.41, 1.53 if a0 < T_Y + .8 else 1.34, .3], r=round(70 * (1 - y / .22), 1), rot=.4, l=5))
        s["tela"] = te
    if patio or (fuera and "tela" not in s): s["tela"] = te
    s.update(p=r3(p), l=r3(l), fov=round(f, 3), chars=ch, fx=fx, bgfx=bg, hide=hide, rot=rot, pos=pos)
    if fle: s["fle"] = fle
    if mon: s["monton"] = mon
    return s
# ================= inercia: ningún cambio de postura en un solo fotograma =================
CORTES = [C1, C2, MUDA, T_REC + .10, T_VU, T_TELE + .12, T_LLEGA - .10]
def _vec(c): p = c["pose"]; return p["L"]["d"] + p["R"]["d"] + [c.get("lean", 0)] + list(c.get("head", [0, 0, 0])) + list(c["foot"])
UMB = [150] * 4 + [3.5] + [6] * 3 + [.12] * 3
def suaviza(F):
    E = {}; n = 0
    for i, s in enumerate(F):
        t = i / FPS; corte = any(abs(t - c) < .05 for c in CORTES); vivos = set()
        for c in s["chars"]:
            if "pose" not in c: continue
            k = c.get("id"); vivos.add(k); v = _vec(c); e = E.get(k)
            if T_DEV - .13 < t < T_DEV + .13: c["sx"] = round(max(.07, abs(math.cos(pi * lin(T_DEV - .13, T_DEV + .13, t)))), 3)      # se dan la vuelta
            if e is None or corte or e["who"] != c["who"]: E[k] = dict(who=c["who"], v=v, vel=[0] * 11, off=[(0, 0, 1)] * 11); continue
            sal = [0] * 11; U = [80] * 4 + [1.1] + [2.4] * 3 + [.12] * 3 if k == "gn" and t < C1 else UMB
            for j in range(11):
                res = v[j] - (e["v"][j] + e["vel"][j])
                if abs(res) > U[j]:
                    o0, a0, m0 = e["off"][j]; rest = o0 * (1 - ss(0, m0, a0 + 1)) if o0 else 0; e["off"][j] = (rest - res + 0.0, 0, 7 if abs(res) > 2 * U[j] else 4); n += 1
                o, a, m = e["off"][j]; a += 1; sal[j] = v[j] + (o * (1 - ss(0, m, a)) if a < m and o else 0); e["off"][j] = (o, a, m) if a < m else (0, 0, 1)
                e["vel"][j] = max(-U[j], min(U[j], v[j] - e["v"][j])) * .6 if abs(res) <= U[j] else 0
            e["v"] = v
            if sal != v:
                p = c["pose"]; p["L"]["d"] = [round(sal[0], 1), round(sal[1], 1)]; p["R"]["d"] = [round(sal[2], 1), round(sal[3], 1)]; c["lean"] = round(sal[4], 2); c["head"] = [round(x, 2) for x in sal[5:8]]; c["foot"] = r3(sal[8:11])
        for k in list(E):
            if k not in vivos: del E[k]
    print("suavizados", n, file=sys.stderr); return F
def todos(): return suaviza([frame(i) for i in range(round(TOT * FPS))])
if __name__ == "__main__":
    m = sys.argv[1]
    if m == "frames": print(json.dumps(todos()))
    elif m == "words": print(json.dumps(WORDS, ensure_ascii=False))
    elif m == "plan": print("TOT", TOT, "cortes", C1, C2); [print(l + 1, round(a, 2), LINES[l][0][:50]) for l, a in enumerate(T0)]; print({k: (round(v, 2) if not isinstance(v, list) else [round(x, 2) for x in v]) for k, v in globals().items() if k.startswith("T_")})
    elif m == "tiempos": print(json.dumps(dict({k: v for k, v in globals().items() if (k.startswith("T_") or k in ("T0", "C1", "C2", "MUDA", "TOT", "CORTES")) and isinstance(v, (int, float, list))}, FIN=[ult(l) for l in range(len(LINES))])))      # para mejoras92.js
    elif m == "key": T_ = todos(); print(json.dumps([dict(T_[round(float(x) * FPS)], name=f"t{float(x):05.2f}") for x in sys.argv[2].split(",")]))
