# video93.py — VÍDEO ENTERO del 93 «El enterrador» (sin voz: tiempos provisionales; con voz, voz93.json).
# python3 video93.py frames|words|key "t1,t2"|plan
import json, math, sys, os, re, random
FPS = 30; pi = math.pi
def ss(a, b, x): t = max(0, min(1, (x - a) / (b - a))) if b != a else float(x >= a); return t * t * (3 - 2 * t)
def lin(a, b, x): return max(0, min(1, (x - a) / (b - a)))
def eo(u, n=3): u = max(0, min(1, u)); return 1 - (1 - u) ** n
def mix(a, b, k): return [x + (y - x) * k for x, y in zip(a, b)]
def H(i, s=0): return random.Random(i * 7919 + s * 104729).random()
def N(x, s): return (math.sin(x + s * 1.7) + .6 * math.sin(x * 2.3 + s * 3.1) + .3 * math.sin(x * 4.1 + s * .7)) / 1.9
def back(u, k=1.9): u = max(0, min(1, u)) - 1; return u * u * ((k + 1) * u + k) + 1          # sale pasándose y vuelve
def hop(u): return math.sin(pi * max(0, min(1, u)))
def golpe(t, t0, k=8, w=22): return math.exp(-(t - t0) * k) * math.sin((t - t0) * w) if t >= t0 else 0
r3 = lambda v: [round(x, 4) for x in v]
# ================= guion =================
LINES = [
 ("Este soldado cava una tumba cada noche, delante del enemigo… y no se ha muerto nadie.", 5.0),
 ("Su capitán lee la cruz: «¡Aquí pone mi nombre!»", 3.3),
 ("Él sigue cavando: «Es que mañana le toca, capitán.»", 3.2),
 ("En la colina, un general los machaca a cañonazos.", 3.3),
 ("Y se pone más raro. Cada mañana hacen un entierro… y el muerto toca la trompeta.", 5.4),
 ("Los demás ya le llaman «el enterrador». «Oye… ¿a mí me pones flores?»", 4.6),
 ("El general cuenta las cruces. Cinco. Doce. Dieciocho.", 4.1),
 ("«¡Se están muriendo solos!» Y manda a sus cañones… a dormir.", 4.1),
 ("La última noche cava la suya… se mete dentro, y se tapa con la tierra.", 5.0),
 ("Amanece. No queda nadie. El general brinda: «¡Hemos ganado!»", 4.2),
 ("Y ese es su error.", 1.6),
 ("Verás: si haces un hoyo en la playa, el montón de arena te delata.", 4.4),
 ("Pero nadie sospecha de un montón de tierra… si tiene una cruz encima.", 4.4),
 ("No eran tumbas. Era la tierra de un túnel.", 3.4),
 ("Y en los ataúdes no iban muertos… iba la pólvora.", 3.5),
 ("La taza del general tiembla…", 2.2),
 ("y la colina entera salta por los aires.", 3.5),
 ("El general cae sentado, delante de una tumba con su nombre.", 3.8),
 ("Sale una mano de la tierra… y le da la pala: «Esta… la cava usted.»", 5.0)]
GAP = .16; VEL = .885
def reparte(txt, t0, d, l):
    ws = txt.split(); peso = [len(re.sub(r"\W", "", w)) ** .75 + 1.1 + (2.6 if w[-1] in "….:»" or w.endswith("!»") else 1.2 if w[-1] in ",?" else 0) for w in ws]; k = d / sum(peso); out = []; t = t0
    for w, p in zip(ws, peso): out.append([round(t, 3), round(t + p * k * .92, 3), w, l]); t += p * k
    return out
WORDS = []; T0 = []; t = .12
AL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "voz93.json")      # con la voz: [[ini, fin, palabra, línea]…]
if os.path.exists(AL):
    WORDS = json.load(open(AL)); T0 = [min(w[0] for w in WORDS if w[3] == l) for l in range(len(LINES))]
else:
    for l, (txt, d) in enumerate(LINES): T0.append(t); WORDS += reparte(txt, t, d * VEL, l); t += d * VEL + GAP
TOT = round((WORDS[-1][1] + 1.2) * FPS) / FPS
_n = lambda s: re.sub(r"[^a-záéíóúñ]", "", s.lower())
def tw(l, w, k=0, fin=False): L = [x for x in WORDS if x[3] == l and _n(x[2]) == _n(w)]; return L[k][1 if fin else 0]
def ult(l): return [x for x in WORDS if x[3] == l][-1][1]
def habla(t, a, b): return round(.25 + .6 * abs(math.sin(t * 10.5)), 2) if a <= t < b else None
# ================= personajes =================
HH = dict(en=1.30, ca=1.12, tr=1.24, b3=1.22, b4=1.30, s5=1.25, s6=1.18, ge=1.58, a1=1.25, a2=1.16, n3=.88, so=1.32)
SHY = dict(en=(704, 714), ca=(1154, 1164), tr=(814, 824), b3=(994, 1004), b4=(614, 624), s5=(854, 864), s6=(974, 984), ge=(894, 904), a1=(854, 864), a2=(1014, 1024), n3=(1274, 1284), so=(774, 784))
F = lambda x, y, **k: dict(d=[round(x, 1), round(y, 1)], hand="fist", **k)
def M(who, foot, P, lado, sg=1, **k):
    s = 1700 / HH[who]; X = 595 + sg * (P[0] - foot[0]) * s; Y = 2100 - (P[1] - foot[1]) * s; a, b = SHY[who]
    return F(305 - X, Y - a, **k) if lado == "L" else F(X - 888, Y - b, **k)
def PH(who, foot, face, L, R, **k):
    d = dict(who=who, id=k.pop("id", who), foot=r3(foot), face=face, pose=dict(L=L, R=R)); d.update({a: b for a, b in k.items() if b is not None}); d.setdefault("zBias", .30)
    for q in ("head", "look"):
        if q in d: d[q] = [round(x, 2) for x in d[q]]
    for q in ("lean", "squash"):
        if q in d: d[q] = round(d[q], 3)
    return d
STEP = 420
def anda(dist, amp=1.0, Hh=1.25):
    s_m = STEP * Hh / 2000; p = dist / (2 * s_m); o = {}
    for f, off in (("L", 0), ("R", .5)):
        u = (p + off) % 1
        if u < .5: x = STEP / 2 - STEP * u / .5; y = 0; rt = 0
        else: v = (u - .5) / .5; v = v * v * (3 - 2 * v); x = -STEP / 2 + STEP * v; y = -95 * math.sin(pi * v) * amp; rt = 18 * math.sin(pi * v)
        o[f] = [round(x * amp, 1), round(y, 1)]; o["rot" + f] = round(rt, 1)
    ph = 4 * pi * p
    return dict(hip=[round(10 * math.sin(2 * pi * p) * amp, 1), round(26 - 18 * (1 - abs(math.cos(ph))) * amp, 1)], L=o["L"], R=o["R"], rotL=o["rotL"], rotR=o["rotR"], kneeOut=.35), math.sin(2 * pi * p)
def nz(x, z): return math.sin(x * .41 + 1.3) * math.sin(z * .53 - .7) + .6 * math.sin(x * .97 + z * .61) + .4 * math.sin(x * 1.9 - z * 1.3)
def gy(x, z): return .05 * nz(x * .6, z * .6)
def polvareda(c, x, n=14, r=.12, sd=50, v=1.0):
    k = max(0, 1 - x / .55); return [[round(c[0] + math.cos(j / n * 6.28 + H(j, sd)) * (.15 + .75 * v * eo(x / .5) * (.5 + H(j, sd + 1))), 3), round(c[1] + .05 + .35 * x * H(j, sd + 2), 3), round(c[2] + math.sin(j / n * 6.28) * .25, 3), round(r * 1.5 * (.5 + .8 * H(j, sd + 3)) * (.5 + x * 1.6) * k, 4)] for j in range(n)]
POLVO = dict(col="#b7b3a6", som="#96948a", ink=0, ic="#6b6a66"); ARENA = dict(col="#efd9a4", som="#d2b577", ink=.6, ic="#a98a50")
def terrones(t, t0, P, V, n, sd, s0=.8, disp=.9, suelo=0, k="terronA", vida=1.6):   # tierra que vuela de verdad: sale de P con velocidad V y cae
    o = []
    for j in range(n):
        y = t - t0 - .05 * H(j, sd + 9)
        if y < 0 or y > vida: continue
        v = [V[q] * (.75 + .5 * H(j, sd + q)) + (H(j, sd + 3 + q) - .5) * disp for q in range(3)]; p = [P[q] + (H(j, sd + 6 + q) - .5) * .18 + v[q] * y for q in range(3)]; p[1] -= 4.9 * y * y
        if p[1] < suelo - .02: continue
        o.append(dict(k=k, p=r3(p), r=[round(H(j, 1) * 6 + y * 7, 2), round(H(j, 2) * 6 + y * 5, 2), 0], s=round(s0 + 1.6 * s0 * H(j, sd + 12) ** 2, 2)))
    return o
def sacude(fx, t, t0, dx, dy, i, d=.55):
    y = t - t0
    if 0 <= y < d: fx.append(dict(t="sacude", dx=round(dx * math.exp(-y * 8) * math.sin(i * 2.6), 1), dy=round(dy * math.exp(-y * 8) * math.sin(i * 3.7), 1), z=round(1.1 * math.exp(-y * 8) * max(abs(dx) / 540, abs(dy) / 960), 4)))   # z: amplía solo lo justo para tapar el borde (antes 5 % fijo: daba un tirón al empezar y al acabar)
def flare(fx, t, t0, P, r=90, d=.25, l=5):
    y = t - t0
    if 0 <= y < d: fx.append(dict(t="flare", p=r3(P), r=round(r * (1 - y / d), 1), rot=.4, l=l))
# ================= sitios y momentos =================
CZ = -25; CH = 7.2; X0 = 400; X1 = 200
T_DEL = tw(0, "delante") - .10; T_OB = tw(0, "enemigo…") + .10; T_NAD = tw(0, "muerto") - .12
T_CA = T0[1] - .45; T_AQ = tw(1, "«¡Aquí"); T_MI = tw(1, "mi")
T_SIG = T0[2] - .10; T_ES = tw(2, "«Es"); T_TOC = tw(2, "toca,") - .10; T_GLU = tw(2, "capitán.»") + .05
T_COL = T0[3] - .30; T_GE = tw(3, "general") - .15; T_TI = [T_COL + .62, tw(3, "machaca") - .02, tw(3, "cañonazos.") + .02, tw(3, "cañonazos.") + .30]
T_RA = T0[4] - .28; T_RARO = tw(4, "raro."); T_PARA = tw(4, "entierro…") - .05; T_MU = tw(4, "muerto") - .10; T_TROM = tw(4, "trompeta.") - .18
T_BU = T0[5] - .20; T_MOT = tw(5, "«el"); T_OYE = tw(5, "«Oye…"); T_FLO = tw(5, "flores?»") - .05; T_PAF = ult(5) - .02
T_CU = T0[6] - .22; T_N = [tw(6, "Cinco.") - .04, tw(6, "Doce.") - .04, tw(6, "Dieciocho.") - .04]
T_RI = T0[7] - .20; T_SOL = tw(7, "solos!»"); T_MAN = tw(7, "manda") - .10; T_DOR = tw(7, "dormir.") - .12
T_UL = T0[8] - .30; T_SUY = tw(8, "suya…") - .15; T_MET = tw(8, "mete") - .10; T_TAP = tw(8, "tapa") - .15; T_APA = ult(8) - .10
T_AM = T0[9] - .12; T_BR = tw(9, "El") - .30; T_COP = tw(9, "brinda:") - .10; T_GAN = tw(9, "ganado!»") - .10; T_ERR = tw(10, "error.") - .05
C1 = T0[11] - .06; T_MON = tw(11, "montón") - .15; T_DELA = tw(11, "delata.") - .10
T_SOSP = tw(12, "sospecha") - .1; T_CZ = tw(12, "cruz") - .08; T_ENC = tw(12, "encima.") - .10
C2 = T0[13] - .06; T_ERA = tw(13, "Era") - .15; T_TUN = tw(13, "túnel.") - .22
T_CAM = tw(14, "ataúdes") - .05; T_TAPAS = [tw(14, "iban") - .02, tw(14, "muertos…") - .02, tw(14, "muertos…") + .20]; T_POL = tw(14, "pólvora.") - .12
T_TZ = T0[15] - .25; T_TIE = tw(15, "tiembla…") - .1
T_BOOM = tw(16, "colina") - .10; T_AI = tw(16, "los") - .15
T_CAE = T0[17] + .10; T_LAND = tw(17, "sentado,") + .05; T_TUM = tw(17, "tumba") - .15; T_NOM = tw(17, "nombre.") - .10
T_MANO = tw(18, "mano") - .08; T_DA = tw(18, "da") - .05; T_ESTA = tw(18, "«Esta…") - .10; T_CAVA = tw(18, "cava") - .1; T_UST = tw(18, "usted.»")
NAC = [-9] * 5 + [T_N[1] + .06 * j for j in range(7)] + [T_N[2] + .055 * j for j in range(6)]      # cuándo brota cada tumba
# ================= cámara: planos que se funden viajando =================
def V7(px, py, pz, lx, ly, lz, f): return [px, py, pz, lx, ly, lz, f]
def dr(a, b, t0, t1, e=1):   # plano con deriva de a hacia b
    return lambda t: mix(a, b, ss(t0, t1, t) if e else lin(t0, t1, t))
def rig(t): return .035 * N(t * 1.3, 1), .030 * N(t * 1.1, 5)
T_SW = T_AI + .50; YA = T_AI - T_BOOM      # a media subida, con solo cielo en cuadro, se pasa del mundo del corte (X0) al de las tumbas
def alto(y): return 13.2 * eo(max(0, y - .05) / 1.75, 2.3)            # cuánto ha subido la loma
def pos_ge(t):   # el general: sube con la loma, sale despedido, se queda colgado en el aire y cae
    h1 = 4.62 + alto(YA); A = [X0 + 27.95, 0, -.75]; TOPE = [X0 + 28.1, h1 + 9.5, 0]; D = [.25 - TOPE[0], 0, -9.0]; C = [-1.12, gy(-1.12, .15), .15]
    if t < T_AI: return [A[0], 4.62 + alto(t - T_BOOM), A[2]]
    w = t - T_AI; u = eo(w / .75, 2.4); g = [A[0] + (TOPE[0] - A[0]) * u, h1 + (TOPE[1] - h1) * u + .12 * math.sin(w * 2.4) * ss(.5, .9, w), A[2] + (TOPE[2] - A[2]) * u]
    if t < T_SW: return g
    g = [g[q] + D[q] for q in range(3)]
    if t < T_CAE: return g
    u = lin(T_CAE, T_LAND, t); return [g[0] + (C[0] - g[0]) * u, g[1] + (C[1] - g[1]) * u ** 2.0, g[2] + (C[2] - g[2]) * u]
T_ST = T_CAM + .20                                   # la vagoneta choca con el tope
def x_carro(t): return 2.55 + 20.3 * ss(T_TUN - .02, T_ST + .10, t) if t < T_ST else 2.55 + 20.3 * ss(T_TUN - .02, T_ST + .10, T_ST)
def fMecha(u):
    f = lambda x: -.20 + .10 * math.sin(x * 3.1)
    if u < .8: x = 25.36 + u / .8 * 4.09; return [X0 + x, -4.78, f(x)]
    v = (u - .8) / .2; z = f(29.45)
    if v < .7: w = v / .7; return [X0 + 29.45 + .5 * w, -4.78 + 1.06 * w, z + (-.42 - z) * w]
    w = (v - .7) / .3; return [X0 + 29.95, -3.72, -.42 - .38 * w]
T_MEC = T_TIE + .42                                  # la cámara vuelve a bajar a por la mecha
def uM(t): return keyl([(T_POL, 0), (T_TZ + .35, .52), (T_MEC + .15, .74), (T_BOOM - .16, 1)], t)
def keyl(K, t):
    if t <= K[0][0]: return K[0][1]
    for (a, x), (b, y) in zip(K, K[1:]):
        if t <= b: return x + (y - x) * (t - a) / (b - a)
    return K[-1][1]
def y_esc(t):   # altura de los pies bajando por la escalera: peldaño a peldaño y luego resbala por los largueros
    return -keyl([(C2 + .55, .30), (T_SL, 1.45)], t) if t < T_SL else -(1.45 + 3.31 * lin(T_SL, T_LL, t) ** 1.55)
T_SL = T_ERA + .10; T_LL = T_TUN - .24
def cam_baja(t):   # cae con él por el pozo, un pelín por detrás
    y = y_esc(t - .05); u = lin(C2 + .5, T_LL, t); return V7(X0 + 2.0 + .75 * math.sin(u * 2.2), y + 1.25 - .45 * u, 4.5 - .5 * u, X0 + 2.05 + .15 * u, y + .72, -.4, 47)
def cam_tun(t):   # dentro de la galería, delante de la vagoneta y mirando hacia atrás
    x = x_carro(t); u = lin(T_TUN, T_ST, t); k = 2.75 - .35 * hop(u); return V7(X0 + x + k, -3.68 + .08 * math.sin(t * 7), -1.2 + .42 * math.sin(u * 5.6), X0 + x - .3, -3.86, -1.2, 60)
def cam_mec(t): p = fMecha(uM(t)); return V7(p[0] - .75, -4.05, 2.3, p[0] + .18, -4.12, -.4, 50)
def cam_boom(t):
    y = t - T_BOOM; e = eo(y / .50, 3); q = lin(0, YA, y); A = V7(X0 + 29.45, -3.55, 2.5, X0 + 29.9, -4.0, -.8, 46); W = mix(V7(X0 + 26.6, 2.2, 30, X0 + 27.6, 3.6, -2, 60), V7(X0 + 25.6, 4.0, 33, X0 + 27.8, 10.2, -2, 60), ss(0, 1, q)); return mix(A, W, e)
def cam_ge(t):   # le sigue de cerca, desde un poco abajo: solo cielo detrás
    g = pos_ge(t); q = t - T_AI; return V7(g[0] - 1.25 + 1.5 * lin(0, 1.6, q), g[1] - 1.55, g[2] + 5.0 - .5 * q, g[0], g[1] + .98, g[2], 50)
def cam_cae(t):   # cae con él: va un poco por detrás y llega al suelo cuando él ya se la pega
    g = pos_ge(t); r = pos_ge(max(T_CAE, t - .03)); y = max(1.30, r[1] + 1.9 * (1 - lin(T_CAE, T_LAND, t))); return V7(g[0] + .57, y, g[2] + 5.05, g[0] + .50, max(.92, r[1] + .85), g[2] - .65, 52)
def cam_obus(t): P = pobus(t, OB[0]); return V7(P[0] * .75 + .35, max(1.4, P[1] + .45), P[2] + 3.4, P[0], P[1] + .05, P[2], 62)
PL = [   # (cuándo empieza, cuánto dura el viaje, plano)
 (-9, .1, dr(V7(-.62, .98, 4.25, .42, .90, -1, 41), V7(-.40, 1.06, 4.65, .36, .98, -1, 42), 0, T_DEL)),
 (T_DEL, .70, dr(V7(-.75, .92, 5.6, .15, 2.05, -5, 56), V7(-.55, 1.0, 5.4, .1, 1.9, -5, 55), T_DEL, T_NAD)),
 (T_NAD - .10, .55, dr(V7(.35, 1.30, 6.5, .22, .92, 0, 46), V7(.50, 1.30, 6.2, .3, .92, 0, 45), T_NAD, T0[1])),
 (T_CA, .60, dr(V7(.95, 1.25, 5.1, 1.10, .97, -1, 52), V7(1.10, 1.15, 4.7, 1.10, .97, -.8, 51), T_AQ - .4, T_MI + .2)),
 (T_SIG, .55, dr(V7(.55, 1.12, 5.0, 1.02, .95, -.6, 51), V7(.85, 1.18, 4.6, 1.06, .97, -.6, 51), T_SIG, T_GLU)),
 (T_COL, .85, dr(V7(-.2, CH + 2.7, CZ + 13.9, 0, CH + 1.35, CZ + 2, 55), V7(-.3, CH + 2.3, CZ + 12.6, .05, CH + 1.35, CZ + 2.4, 54), T_COL, T_GE)),
 (T_GE, .60, dr(V7(-.7, CH + 1.5, CZ + 9.4, .10, CH + 1.25, CZ + 2.6, 52), V7(-.25, CH + 1.4, CZ + 8.7, .12, CH + 1.25, CZ + 2.6, 51), T_GE, T_RA)),
 (T_TI[1] + .04, .26, cam_obus),
 (T_TI[2] - .16, .26, dr(V7(-.25, 1.35, 6.3, .10, 1.02, -.8, 47), V7(.15, 1.42, 5.9, .10, 1.02, -.8, 46), T_TI[2], T_RA)),
 (T_RA, .60, dr(V7(-1.5, 1.45, 6.2, -.9, 1.05, 0, 50), V7(-.75, 1.7, 6.9, .02, 1.20, 0, 49), T_RA + .4, T_PARA)),
 (T_MU - .15, .45, dr(V7(-.45, 1.65, 6.3, .05, 1.36, 0, 51), V7(-.25, 1.75, 5.9, .06, 1.38, 0, 51), T_MU, T_BU)),
 (T_BU, .55, dr(V7(.10, 1.35, 6.5, .34, 1.0, -.2, 51), V7(.38, 1.30, 6.1, .42, 1.0, -.2, 50), T_BU, T_PAF)),
 (T_CU, .75, dr(V7(1.45, CH + 4.3, CZ - 1.0, .25, 2.6, CZ + 15, 42), V7(1.25, CH + 4.5, CZ - .5, .15, 1.75, CZ + 14.4, 40), T_CU, T_RI)),
 (T_RI, .60, dr(V7(.45, CH + 1.75, CZ + 10.1, .0, CH + 1.35, CZ + 2.6, 54), V7(-.25, CH + 1.65, CZ + 9.4, .0, CH + 1.35, CZ + 2.6, 54), T_RI, T_UL)),
 (T_UL, .80, dr(V7(-.75, 1.25, 5.2, .30, .85, -.6, 46), V7(-.40, 1.30, 4.7, .42, .85, -.6, 45), T_UL, T_MET)),
 (T_MET - .05, .60, dr(V7(-.60, 1.60, 3.9, .10, .55, -.35, 44), V7(-.45, 1.80, 3.1, .10, .30, -.35, 42), T_MET, T_APA)),
 (T_AM, .55, dr(V7(-1.4, 1.9, 6.6, -.2, .25, 1.0, 54), V7(-.2, 2.2, 6.6, .4, .5, 0, 54), T_AM, T_BR)),
 (T_BR, .80, dr(V7(1.0, CH + 1.2, CZ + 8.6, .10, CH + 1.2, CZ + 2.4, 47), V7(.55, CH + 1.25, CZ + 7.9, .08, CH + 1.22, CZ + 2.4, 46), T_BR, T_ERR - .3)),
 (T_ERR - .45, .55, dr(V7(.25, CH + 1.45, CZ + 6.9, .02, CH + 1.42, CZ + 3.4, 37), V7(.15, CH + 1.5, CZ + 6.3, .02, CH + 1.45, CZ + 3.4, 35), T_ERR - .4, C1)),
 (C1, 0, dr(V7(X1 - .75, .66, 3.3, X1 - .20, .66, -.3, 38), V7(X1 - .25, .86, 4.2, X1 + .24, .68, -.3, 39), C1, T_MON)),
 (T_MON - .15, .60, dr(V7(X1 + .30, .85, 4.7, X1 + .42, .84, -.6, 46), V7(X1 + .50, 1.0, 4.7, X1 + .54, .88, -.6, 47), T_MON, T_SOSP + .3)),
 (T_SOSP + .15, .60, dr(V7(X1 + .20, 1.05, 4.7, X1 + .60, .88, -.4, 44), V7(X1 + .50, .88, 4.4, X1 + .80, .95, -.4, 42), T_SOSP + .2, T_CZ - .3)),
 (T_CZ - .42, .38, dr(V7(X1 + .75, .85, 4.8, X1 + .86, 1.04, -.5, 43), V7(X1 + .95, 1.05, 4.3, X1 + .90, 1.0, -.5, 42), T_CZ - .1, C2)),
 (C2, 0, dr(V7(X0 + .9, 1.15, 4.6, X0 + 1.35, .72, -.5, 47), V7(X0 + 1.5, 1.35, 4.6, X0 + 1.7, .62, -.5, 47), C2, C2 + .5)),
 (C2 + .40, .35, cam_baja),
 (T_LL + .02, .34, cam_tun),
 (T_ST - .04, .50, dr(V7(X0 + 23.7, -3.20, 3.3, X0 + 26.1, -3.62, -1.0, 61), V7(X0 + 23.9, -3.30, 2.9, X0 + 26.2, -3.66, -1.0, 59), T_ST, T_POL - .3)),
 (T_POL - .42, .32, dr(V7(X0 + 24.6, -3.75, 3.3, X0 + 25.2, -3.72, -.4, 50), V7(X0 + 24.6, -3.95, 2.8, X0 + 25.2, -3.86, -.4, 48), T_POL - .4, T_POL)),
 (T_POL + .02, .30, cam_mec),
 (T_TZ + .22, .50, dr(V7(X0 + 27.2, 5.95, 3.6, X0 + 27.74, 5.80, -.8, 48), V7(X0 + 27.32, 5.92, 2.45, X0 + 27.76, 5.72, -.8, 50), T_TZ + .5, T_TIE + .15)),
 (T_MEC, .40, dr(V7(X0 + 29.0, -3.75, 2.9, X0 + 29.7, -4.15, -.8, 48), V7(X0 + 29.45, -3.55, 2.5, X0 + 29.9, -4.0, -.8, 46), T_MEC + .2, T_BOOM)),
 (T_BOOM, 0, cam_boom),
 (T_AI - .05, .50, cam_ge),
 (T_CAE - .02, .22, cam_cae),
 (T_LAND + .02, .30, dr(V7(-.55, 1.30, 5.2, -.62, .92, -.5, 50), V7(-.35, 1.30, 4.8, -.45, .88, -.6, 50), T_LAND, T_TUM)),
 (T_NOM - .35, .50, dr(V7(-.46, 1.25, 4.6, -.58, .92, -.8, 52), V7(-.48, 1.22, 4.55, -.60, .90, -.8, 52), T_NOM, T_MANO)),
 (T_MANO - .15, .50, dr(V7(-.62, 1.15, 4.6, -.60, .84, -.4, 50), V7(-.50, 1.20, 4.4, -.55, .86, -.4, 50), T_MANO, TOT)),
]
def camara(t):
    v = None
    for t0, d, f in PL:
        if t < t0: break
        w = 1 if d == 0 or v is None else lin(t0, t0 + d, t); w = w * w * w * (w * (6 * w - 15) + 10); b = f(t); v = b if v is None or w >= 1 else mix(v, b, w)
        if 0 < w < 1 and d >= .75: v[1] += 3.2 * hop(w); v[4] += 1.8 * hop(w)      # los viajes largos pasan por encima
    a, b = rig(t); return [v[0] + a, v[1] + b, v[2]], [v[3] + a * .4, v[4] + b * .4, v[5]], v[6]
VIAJES = [(t0, d) for t0, d, _ in PL if d >= .75]
# ================= el enterrador =================
FO = [.0, -.64, -.05]; CIC = 1.18
def cava(t, fase=0, foot=FO, c=CIC):   # ciclo de pala: clava → arranca → levanta → lanza por encima del hombro
    p = ((t / c) + fase) % 1; f = list(foot)
    K = [(0, -.02, .02, 168), (.20, .10, -.22, 150), (.36, .02, .05, 120), (.58, .52, .82, 52), (.68, .74, 1.12, 26), (.80, .58, .95, 40), (1, -.02, .02, 168)]
    i = max(j for j in range(len(K) - 1) if K[j][0] <= p); a, b = K[i], K[i + 1]; u = ss(a[0], b[0], p); x, y, r = [a[j] + (b[j] - a[j]) * u for j in (1, 2, 3)]
    L = M("en", f, [f[0] + x * .45 - .08, f[1] + .64 + y * .55 - .02, .3], "L", front=1); R = M("en", f, [f[0] + x, f[1] + .64 + y, .3], "R", front=1)
    e = .20 < p < .60; q = hop(lin(.55, .85, p)); g = hop(lin(0, .36, p)); f[1] += .05 * q - .04 * g
    return dict(foot=f, L=L, R=R, lean=-7 * g + 9 * q, head=[-5 * q + 3 * g, 9 * g - 6 * q, -5 * g + 7 * q], look=[10 * q, 14 * g - 8 * q], squash=.045 * g, face="k_esfuerzo" if e else "k_chulo", oR=dict(k="pala", s=.62, r=round(r, 1), tierra=int(.22 < p < .67)), vt=round(-16 * q + 12 * g + 5 * math.sin(t * 9), 1)), p
def lanzadas(t, fase=0, foot=FO, c=CIC, a=-9, b=99, V=(.95, 3.0, -.2)):   # una paletada de tierra por ciclo
    o = []; n0 = math.floor(t / c + fase)
    for n in (n0 - 1, n0):
        t0 = (n + .67 - fase) * c
        if a <= t0 <= b: o += terrones(t, t0, [foot[0] + .92, foot[1] + 2.0, .15], V, 15, 31 + n % 7, .85, .9)
    return o
def en_de(d, **k): d = dict(d); f = d.pop("foot"); face = d.pop("face"); L = d.pop("L"); R = d.pop("R"); d.update(k); return PH("en", f, face, L, R, **d)
def visto(t, a, b): return a <= t < b
# ================= escenas (cada una añade a S: ch, fx, bg, ob, hide, offs, rot, sc) =================
class S: pass
def cerca(t, s):   # frases 1–3: de noche en el hoyo · el capitán
    n = 12.0; fuera = t > T_COL + .55
    if fuera: return
    d, p = cava(t, .66)
    if t > T_SIG and t > T_ES - .25:      # deja la pala, se encoge de hombros y le mide
        u = ss(T_ES - .25, T_ES + .05, t); m = ss(T_TOC - .15, T_TOC + .12, t); g = hop(lin(T_ES, T_ES + .55, t)); f = list(FO); b = .03 * math.sin(t * 5)
        L = F(70 + 60 * g, 180 - 260 * g, front=1); R = M("en", f, [.52 + .30 * m, .42 + .10 * g + .58 * m + b, .3], "R", front=1)
        d = dict(foot=f, L=mezcla(d["L"], L, u), R=mezcla(d["R"], R, u), lean=6 * m + 2 * math.sin(t * 2), head=[4 * m, -4 * g + 3 * m, 7 * g + 5 * m], look=[14, -2], face="k_chulo", squash=0, oR=dict(k="pala", s=.62 + .38 * m, r=round(12 + 76 * m + 5 * math.sin(t * 7) * m, 1)), vt=round(8 * math.sin(t * 6), 1), talk=habla(t, T_ES, ult(2)))
        if t > T_GLU + .1: d["face"] = "k_contento"
    else: s.ob += lanzadas(t, .66, b=T_ES - .3)
    if T_OB + .60 <= t: y = t - T_OB - .60; d["foot"][1] += .10 * hop(y / .3); d["vt"] = d["vt"] + 22 * golpe(t, T_OB + .6, 4, 18); d["head"][2] += 9 * golpe(t, T_OB + .6, 5, 18)
    s.ch.append(en_de(d)); s.vela = [0, 1.9, .5]; k = .72 + .28 * ss(0, T0[2], t); s.sc["monton"] = [k, k + .05 * golpe((t + .66 * CIC) % CIC, .9 * CIC, 10, 20), k]
    # cañonazo desde la colina: fogonazos, obús por el aire y tierra
    for j, (a, q) in enumerate([(T_OB, 1), (T_OB + .30, 2), (T_OB + .62, 0)]): disparo(t, a, q, s)
    a, b = T_OB, T_OB + .60; P0 = [-1.95, 9.0, -20.2]; P1 = [-2.05, .1, -2.2]
    if a <= t < b: u = (t - a) / .60; s.ob.append(dict(k="obus", p=r3([P0[0] + (P1[0] - P0[0]) * u, P0[1] + (P1[1] - P0[1]) * u + 3.2 * hop(u), P0[2] + (P1[2] - P0[2]) * u]), r=[-.9 + 1.7 * u, 0, 0], s=2.4))
    estalla(t, b, P1, s, .9); sacude(s.fx, t, b, 16, 20, s.i)
    # los «muertos», vivos: asoman de la trinchera
    if visto(t, T_NAD - .10, T_CA + .56):
        for j, (w, x) in enumerate((("b3", -.52), ("b4", 1.12), ("s6", .34))):
            u = back(lin(T_NAD - .10 + .12 * j, T_NAD + .12 * j + .34, t), 1.2) * (1 - ss(T_CA - .10, T_CA + .54, t)); y = -2.75 + 1.62 * u + (.10 if w == "s6" else 0) + .05 * abs(math.sin(t * 9 + j)) * u; a = t * 11 + j
            s.ch.append(PH(w, [x, y, 2.45], "k_contento" if j != 1 or t < T0[1] - .5 else "k_sorpresa", F(150 + 20 * math.sin(a), -420 + 60 * math.cos(a)) if j != 1 else F(60, 120), F(60, 120) if j == 0 else F(150 - 20 * math.sin(a), -430 + 60 * math.cos(a)), head=[0, 0, 8 * math.sin(a * .5)], lean=4 * math.sin(a * .5), look=[0, -4]))
    # el capitán
    if t > T_CA - .1:
        x = keys_([(T_CA, 4.1), (T_CA + .62, 2.0), (T_AQ, 2.02), (T_SIG, 2.02), (T_TOC - .3, 1.95), (T_COL + .6, 1.95)], t); v = (keys_([(T_CA, 4.1), (T_CA + .62, 2.0)], t + .05) - keys_([(T_CA, 4.1), (T_CA + .62, 2.0)], t)) / .05; f = [x, gy(x, -.5), -.5]; k = {}
        a = t * 5; face = "k_rabia"; L = F(120, -40 + 60 * math.sin(a)); R = F(120, -40 - 60 * math.sin(a)); lean = -8; hd = [0, 4 * math.sin(a), 4]; look = [-10, 0]
        if abs(v) > .3: lg, br = anda(-x * 1.0, 1, 1.12); k["legIK"] = lg; lean = -13
        elif t < T_AQ - .05: u = ss(T_CA + .62, T_CA + .85, t); L = M("ca", f, [1.62 - .5 * lin(T_CA + .8, T_AQ - .1, t) * 0 + .0 + .05 * math.sin(t * 6), .95, -.4], "L", front=1); face = "k_sorpresa" if t > T_CA + .95 else "k_rabia"; hd = [-6, 6, -7]; lean = -10
        elif t < T_SIG + .1:   # «¡Aquí pone mi nombre!»: señala la cruz a golpes, se señala y patalea
            q = abs(math.sin((t - T_AQ) * 9)); m = ss(T_MI - .12, T_MI + .08, t); L = mezcla(M("ca", f, [1.58 + .10 * q, .92, -.4], "L", front=1), F(-90 + 70 * q, 40, front=1), m); R = F(170 + 30 * q, -380 + 120 * q); f[1] += .13 * q; lean = -9 + 6 * m; hd = [0, -5 * q, 6 * (q - .5) * 2]; k["talk"] = habla(t, T_AQ, ult(1)); look = [-12 + 12 * m, 0]
            s.bg.append(dict(t="masa", b=polvareda([x, f[1] * 0, -.4], (t - T_AQ) % .35, 8, .06, 61), **POLVO))
        elif t < T_TOC - .1: L = F(120, 40 + 25 * math.sin(a)); R = F(-60, 120, front=1); hd = [-5, 5 * math.sin(a), -4]; lean = -5 + 3 * math.sin(t * 3)
        else:   # le mide con la pala: se queda tieso y traga saliva
            u = eo((t - T_TOC - .08) / .12); f[1] += .12 * hop((t - T_TOC - .08) / .28); face = "k_sorpresa"; q = golpe(t, T_GLU, 5, 16); L = F(40 + 10 * math.sin(t * 30), 190); R = F(40 + 10 * math.sin(t * 31), 190); lean = 7 * u; hd = [0, -6 * u + 9 * q, 3 * math.sin(t * 26)]; look = [-14, 2]; k["squash"] = .06 * max(0, q)
        s.ch.append(PH("ca", f, face, L, R, lean=lean, head=hd, look=look, **k))
def mezcla(a, b, u):
    d = dict(b if u > .5 else a); d["d"] = [round(x + (y - x) * u, 1) for x, y in zip(a["d"], b["d"])]; return d
def keys_(K, t):
    if t <= K[0][0]: return K[0][1]
    for (a, x), (b, y) in zip(K, K[1:]):
        if t <= b: return x + (y - x) * ss(a, b, t)
    return K[-1][1]
CAN = [(-3.7, 2.35, -.30), (-1.95, 3.1, -.12), (2.05, 3.1, .12), (3.8, 2.3, .30)]
def disparo(t, a, q, s):   # el cañón q dispara en a: fogonazo, humo y retroceso
    y = t - a
    if not 0 <= y < 1.5: return
    x, z, ry = CAN[q]; T = [x + math.sin(ry) * 1.75, CH + 1.80, CZ + z + 1.75]
    s.offs[f"canon{q}"] = [round(-.55 * math.sin(ry) * math.exp(-y * 5) * min(1, y * 30), 3), 0, round(-.55 * math.exp(-y * 5) * min(1, y * 30), 3)]
    if y < .16: s.ob += [dict(k="chispa3", p=r3([T[0] + math.sin(ry) * .35 * j, T[1] + .16 * j, T[2] + .32 * j]), s=round((2.4 - .3 * j) * (1 - y / .2), 2), o=1) for j in range(5)]; s.flash = 9 * (1 - y / .16); s.fp = T
    u = y / 1.5; s.bg.append(MASA([[round(T[0] + math.sin(ry) * (.3 + 1.6 * eo(u)) + (H(j, q) - .5) * (.4 + 1.5 * u), 3), round(T[1] + .25 + 1.5 * u * (.4 + H(j, 6)) + (H(j, q + 9) - .5) * .6, 3), round(T[2] + .2 + 1.8 * eo(u) * H(j, 4), 3), round((.24 + .34 * H(j, 7)) * min(1, .4 + y * 8) * (1 - ss(.45, 1, u)), 3)] for j in range(13)], "#f1ebde", "#cfc4b0", "#7a6b58", .7))
    if y < .30: s.bg += bolas([T[0] + math.sin(ry) * .3, T[1], T[2] + .3], 9, 200 + q, y, .7, .5, .42, .28)[1:]
def estalla(t, a, P, s, k=1.0):   # obús que cae: tierra, humo y destello
    y = t - a
    if not 0 <= y < 1.3: return
    if y < .14: s.ob.append(dict(k="chispa3", p=[P[0], P[1] + .4, P[2]], s=round(3 * k * (1 - y / .16), 2), o=1))
    s.ob += terrones(t, a, [P[0], P[1] + .1, P[2]], [0, 4.4 * k, 0], 22, 77, 1.1, 3.6, k="terron")
    s.bg += bolas([P[0], P[1] + .15, P[2]], 16, 210, y, 2.1 * k, .9 * k, .40 * k, .62, .10)
    s.bg.append(dict(t="masa", b=polvareda([P[0], P[1] + .05, P[2] + .3], y * .6, 14, .16 * k, 211, 1.5), **ARENA)) if y < .85 else None
def BAJA(t, d): u = lin(T_RA + d, T_RA + d + .40, t); return .22 * hop(min(1, u / .35)) - 2.5 * ss(.25, 1, u)   # saltito y se mete detrás del muro
def general(t, s):   # todo lo que pasa en la colina
    if visto(t, T_COL + .05, T_RA + 2.2): [disparo(t, a, [1, 2, 1, 2][j], s) for j, a in enumerate(T_TI)]   # el humo acaba de deshacerse solo
    if visto(t, T_COL + .05, T_RA + .95):   # 4: dirige los cañonazos con la copa
        for j, a in enumerate(T_TI): sacude(s.fx, t, a, 9, 12, s.i, .4)
        f = [0, CH + BAJA(t, .42), CZ + 3.55]; ult_ = max([a for a in T_TI if a <= t] or [0]); g = math.exp(-(t - ult_) * 6) if ult_ else 0; sig = min([a for a in T_TI if a > t] or [99]); pre = hop(lin(sig - .30, sig + .05, t)); b = t * 6
        s.ch.append(PH("ge", [f[0], f[1] + .10 * g, f[2]], "k_contento" if (t - T_COL) % 1.6 < 1.1 else "k_chulo", F(130 + 20 * math.sin(b), -60 - 260 * pre + 120 * g), F(210, -420 - 130 * pre + 220 * g), lean=-4 + 6 * math.sin(b * .5) - 5 * pre + 7 * g, head=[3 * math.sin(b * .5), -7 * pre + 9 * g, 6 * math.sin(b * .5)], squash=.05 * g, oR=dict(k="copa", s=.8, r=round(12 * math.sin(b) + 16 * pre - 20 * g, 1)), oL=dict(k="prism", s=.9), look=[0, -6 * pre]))
    if visto(t, T_CU + .15, T_RI + .30):   # 7: de espaldas, contando
        y = max([golpe(t, a, 5, 14) for a in T_N], key=abs); n = sum(t >= a for a in T_N); f = [.50, CH + .14 * max([hop((t - a) / .28) for a in T_N]), CZ + 2.7]; d = ss(T_N[0] - .3, T_N[0], t); w = math.sin(t * 8)
        s.ch.append(PH("ge", f, "k_contento", F(-30 - 0 * d, -420 + 8 * w), F(-40 + 190 * d, -430 - 190 * d * max([hop((t - a) / .5) for a in T_N])), nuca=1, id="gnuca", lean=4 * y + 2 * math.sin(t * 2), head=[2 * w, 4 * y, 5 * y + 3 * math.sin(t * 2.4)]))
    if visto(t, T_RI + .385, T_UL + .55):   # 8: «se están muriendo solos» · acuesta a los cañones
        f = [-.02, CH, CZ + 3.95]; a = t * 9; q = abs(math.sin(a * .5)); face = "k_contento"; L = F(170, -420 + 70 * math.sin(a)); R = F(170, -420 - 70 * math.sin(a)); hd = [4 * math.sin(a * .5), -6 * q, 7 * math.sin(a * .5)]; lean = 6 * math.sin(a * .5); f[1] += .09 * q; k = dict(talk=habla(t, T0[7], ult(7) if t < T_MAN else 0))
        if t > T_MAN - .1:   # ordena: izquierda, derecha… y a dormir (manos juntas en la mejilla)
            u = ss(T_MAN - .1, T_MAN + .15, t); v = ss(T_MAN + .35, T_MAN + .55, t); z = ss(T_DOR - .12, T_DOR + .15, t); L = F(270 * (1 - v) + 60 * v, -200 * (1 - v) + 60 * v); R = F(60 + 230 * v, 60 - 270 * v); L = mezcla(L, F(40, -330, front=1), z); R = mezcla(R, F(-120, -330, front=1), z); f[1] = CH; lean = (-8 + 16 * v) * (1 - z) + 9 * z + 2 * math.sin(t * 2.2); hd = [-6 * u + 12 * v - 4 * z, 0, (-6 + 12 * v) * (1 - z) + 11 * z]; face = "k_chulo" if t < T_DOR else "k_contento"; look = 0
        s.ch.append(PH("ge", f, face, L, R, lean=lean, head=hd, **k))
        u = ss(T_MAN, T_MAN + .55, t); w = ss(T_MAN + .25, T_MAN + .80, t); s.offs["canon1"] = [round(.30 * u, 3), round(.05 * abs(math.sin(t * 20)) * (0 < u < 1), 3), round(-.7 * u, 3)]; s.offs["canon2"] = [round(-.40 * w, 3), round(.05 * abs(math.sin(t * 21)) * (0 < w < 1), 3), round(-.7 * w, 3)]
    g = lambda a: back((t - a) / .30, 2.6) if t > a else 0
    if t > T_DOR - .05 and t < T_BOOM:      # gorros de dormir y mantas
        for q, a in ((2, T_DOR), (3, T_DOR + .14), (1, T_DOR + .05), (4, T_DOR + .2)):
            u = max(.001, g(a)); s.sc[f"gorroC{q}"] = [u] * 3; s.sc[f"mantaC{q}"] = [u] * 3; s.rot[f"canon{q-1}_t"] = [round(-.42 + .30 * ss(a - .1, a + .3, t) + .03 * math.sin(t * 2.4 + q), 3), 0, 0]
        s.gorros = 1
    if visto(t, T_BR + .10, C1):   # 10–11: brinda
        f = [0, CH, CZ + 3.5]; u = ss(T_COP - .15, T_COP + .15, t); j = abs(math.sin((t - T_GAN) * 8)) * visto(t, T_GAN, ult(9) + .25); e = ss(T_ERR - .45, T_ERR - .1, t); b = t * 4
        s.ch.append(PH("ge", [0, CH + .10 * j, f[2]], "k_chulo" if t > T_ERR - .35 or t < T_COP - .2 else "k_contento", F(150 - 30 * e, -120 - 220 * j + 20 * math.sin(b)), F(200 - 60 * e, -260 - 380 * u + 330 * e + 20 * math.cos(b)), oR=dict(k="copa", s=.95, rr=round(12 * math.sin(b) + 10 * j, 1)), lean=5 * math.sin(b * .5) + 4 * j, head=[3 * math.sin(b * .5), -7 * u + 8 * e - 5 * j, 6 * math.sin(b * .5) * (1 - e)], talk=habla(t, tw(9, "«¡Hemos"), ult(9)), look=[0, -8 * u * (1 - e)]))
        for w, x, z, k in (("a1", -1.12, 1.7, 0), ("a2", 1.22, 1.35, 1)):
            q = back(lin(T_GAN - .60 + .10 * k, T_GAN + .30 + .10 * k, t), 1.0); y = abs(math.sin((t + .1 * k) * 9)); s.ch.append(PH(w, [x, CH - 2.1 * (1 - q) + .16 * y * q, CZ + z], "k_contento", F(150, -430 + 90 * y), F(150, -430 + 90 * (1 - y)), lean=6 * math.sin(t * 9 + k), head=[0, 0, 8 * math.sin(t * 9 + k)])) if q > .02 else None
        flare(s.fx, t, T_ERR, [.0, CH + 1.50, CZ + 3.9], 130, .45, 7)
        if visto(t, T_COP + .1, T_COP + .8): s.ob += [dict(k="chispa3", p=r3([.62 + .05 * math.sin(jj), CH + 1.9 + .3 * H(jj, 3), CZ + 3.8]), s=.12, o=round(.8 * hop((t - T_COP - .1) / .7), 2)) for jj in range(4)]
OB = [(T_TI[1], T_TI[2], [2.55, CH + 1.9, CZ + 4.9], [-1.45, .10, -1.35]), (T_TI[2] - .12, T_TI[3], [-2.3, CH + 1.9, CZ + 4.9], [1.75, .10, -1.7])]
def pobus(t, o): u = lin(o[0], o[1], t); return [o[2][q] + (o[3][q] - o[2][q]) * u + (3.4 * hop(u) if q == 1 else 0) for q in range(3)]
def bombas(t, s):   # «los machaca a cañonazos»: caen a los lados y él ni se inmuta: pala de paraguas y a seguir
    if not visto(t, T_TI[1] + .04, T_RA + .75): return
    for o in OB:
        if o[0] <= t < o[1]:
            P = pobus(t, o); D = [(b - a) for a, b in zip(P, pobus(t + .02, o))]; s.ob.append(dict(k="obus", p=r3(P), r=[round(math.atan2(-D[1], D[2]), 3), round(math.atan2(D[0], D[2]), 3), 0], s=3.2))
            s.bg.append(MASA([r3(pobus(t - .012 * j - .015, o)) + [round(.13 + .035 * j, 3)] for j in range(9) if t - .012 * j - .015 > o[0]], "#f1ebde", "#cfc4b0", "#7a6b58", .6))
        estalla(t, o[1], o[3], s, 1.15); sacude(s.fx, t, o[1], 34, 44, s.i, .5)
        if visto(t, o[1], o[1] + .07): s.fx.append(dict(t="tinte", col=f"rgba(255,240,200,{round(.6 * (1 - (t - o[1]) / .07), 2)})", op="source-over"))
    a, b = T_TI[2], T_TI[3]; q = max(golpe(t, a, 5, 16), golpe(t, b, 5, 16), key=abs); sal = ss(T_RA + .05, T_RA + .62, t)
    if sal <= 0:
        d, p = cava(t, .1, FO, .60); u = ss(a - .02, a + .10, t); w = math.sin(t * 9); d["foot"][1] += .16 * hop((t - a) / .22) + .16 * hop((t - b) / .22)
        d["L"] = mezcla(d["L"], F(120, 120, front=1), u); d["R"] = mezcla(d["R"], F(110, -520 - 30 * w, front=1), u); d["lean"] = d["lean"] * (1 - u) + 7 * q; d["head"] = [0, 6 * abs(q), 7 * q + 3 * w * u]; d["face"] = "k_chulo"; d["vt"] = round(30 * q, 1)
        if u > .5: d["oR"] = dict(k="pala", s=.75, r=round(-8 + 10 * q, 1))
        s.ch.append(en_de(d))
    else:
        x = FO[0] + 3.6 * sal; lg, br = anda(x * 1.0, 1.1, 1.3); s.ch.append(PH("en", [x, FO[1] * (1 - ss(0, .22, sal)) + .05 * abs(br), FO[2] - .5 * sal], "k_contento", F(130, -40 + 90 * br), F(150, -330, front=1), lean=8, head=[0, 4 * br, 5], legIK=lg, oR=dict(k="pala", s=.75, r=20), vt=round(12 * br, 1)))
    for w, x, c in (("ca", -.92, .0), ("b4", .92, .5)):   # los de la trinchera se tiran al suelo con las manos en la cabeza
        ag = max(hop((t - a + .10) / .30), hop((t - b + .08) / .34)); z = 1 - ss(T_RA + .1, T_RA + .5, t); y = -2.75 + 1.55 * z - .85 * ag; j = math.sin(t * 24 + c * 6); s.ch.append(PH(w, [x, y, 2.45], "k_sorpresa", F(60, -520 + 25 * j, front=1), F(60, -520 - 25 * j, front=1), lean=5 * j, head=[0, 12 * ag, 5 * j]))
def entierro(t, s):   # frases 5–6
    if not visto(t, T_RA + .15, T_CU + .5): return
    x = keys_([(T_RA, -2.9), (T_PARA + .15, 0)], t); vx = t < T_PARA + .1; lg, br = anda(x * 1.35, 1, 1.22); h = .72 + .035 * abs(br) * vx - .09 * hop(lin(T_RARO, T_RARO + .5, t)); c = T_BU - .02; cae = eo((t - c) / .30, 1.6) if t > c else 0; h -= 1.10 * cae ** 2; tilt = .06 * math.sin(t * 5) * vx
    if t < T_CU + .6: s.offs["ataudF"] = [x, 50 + h + .02 * cae, .78 - .86 * cae]; s.rot["ataudF"] = [0, round(1.571 * cae, 3), round(tilt * (1 - cae), 3)]
    u = lin(T_MU, T_MU + .16, t); w = t - T_MU
    if t < T_MU: s.offs["tapaF"] = [x, 50 + h + .02, .78]; s.rot["tapaF"] = [0, 0, round(tilt, 3)]
    elif w < 1.5: s.offs["tapaF"] = [x + 1.0 * w, 50 + h + 4.9 * w - 4.9 * w * w, .78 - 2.6 * w]; s.rot["tapaF"] = [round(5 * w, 2), round(2 * w, 2), round(-7.5 * w, 2)]
    if t < T_BU + .7:
        A = [x - 1.30 - 2.6 * ss(T_BU, T_BU + .6, t), 0, 1.02]; B = [x + 1.38, 0, 1.0]; q = eo((t - T_MU) / .12) if t > T_MU else 0; ju = .22 * hop((t - T_MU) / .34); hh = h if t < c else .72; k3 = dict(legIK=lg) if vx else {}
        s.ch.append(PH("s6", [A[0], .02 * abs(br) * vx + ju, A[2]], "k_esfuerzo" if t < T_MU else "k_contento", M("s6", A, [A[0] + .58, hh + .10, 1.1], "R", front=1), M("s6", A, [A[0] + .64, hh + .02, 1.1], "R", front=1), lean=6 + 3 * br * vx - 9 * q, head=[0, 5 * math.sin(t * 6), 4 * br], **k3))
        if t < T_BU - .03: s.ch.append(PH("b3", [B[0], .02 * abs(br) * vx + ju, B[2]], "k_esfuerzo" if t < T_MU else "k_sorpresa", M("b3", B, [x + .84, hh + .06, 1.1], "L", front=1), mezcla(F(60, 120 - 30 * br), F(170, -420 + 30 * math.sin(t * 16)), q), lean=-6 + 3 * br * vx + 11 * q, head=[0, 4 * math.sin(t * 6 + 1) - 8 * q, -3 * br], **k3))
        # va dejando un hilillo negro (la pista)
        if t < c: s.bg.append(dict(t="masa", b=[[round(x + .70 + .02 * math.sin(j), 3), round((h - .02) * (1 - (t * 2.2 + j / 9) % 1), 3), .12 + 1.0, .016] for j in range(9)], col="#2a272b", som="#111", ink=0))
    s.ob += [dict(k="terron", p=r3([x + .70 - .15 * j, .03, 1.02 + .05 * H(j, 3)]), r=[j, j * 2, 0], s=.34) for j in range(int(max(0, min(20, (x + 2.9) / .15))))]
    # el «muerto»: sale como un muelle y toca
    if visto(t, T_MU - .02, c + .86):
        q = back(lin(T_MU, T_MU + .26, t), 3.2); b = t - T_TROM; y = abs(math.sin(b * 11)) * (b > 0); f = [x, h - .12 - 1.25 * (1 - q) + .05 * y - 1.65 * ss(c + .04, c + .84, t), .66 - .7 * cae]; r = ss(T_TROM - .22, T_TROM, t)
        R = mezcla(F(170, -300), M("tr", f, [f[0] + .17, f[1] + 1.14 + .03 * y, .7], "R", front=1), r); L = mezcla(F(170, -330), F(-20 + 20 * y, 20, front=1), r)
        s.ch.append(PH("tr", f, "k_contento" if t < T_TROM or (b % .7) > .5 else "k_chulo", L, R, oR=dict(k="trompeta", s=round(1.1 + .08 * y, 3), r=round(-14 - 10 * math.sin(b * 5.5) * (b > 0) - 60 * (1 - r), 1)), zBias=-.02, corte=round(h + .03, 3) if t < c else None, lean=5 * math.sin(b * 5.5) * r, head=[0, -8 * r * y, 5 * math.sin(b * 5.5)], squash=.06 * y))
        for j in range(5):   # el aire que sale de la campana
            z = b * 2.2 - j * .33
            if 0 < z % 1.65 < 1 and b > .02: z = z % 1.65; s.bg.append(dict(t="masa", b=[[round(f[0] + .66 + .75 * z, 3), round(f[1] + 1.36 + .30 * z + .06 * math.sin(t * 12 + j), 3), .5, round(.05 + .07 * z * (1 - z), 4)]], col="#ffffff", som="#e6e2d8", ink=0, a=round(.8 * (1 - z), 2)))
    estalla2(t, T_MU, [x, h + .5, .8], s); sacude(s.fx, t, T_MU, 14, 18, s.i); sacude(s.fx, t, c + .28, 10, 16, s.i)
    if visto(t, c + .26, c + .85): s.bg.append(dict(t="masa", b=polvareda([0, .05, .2], t - c - .26, 18, .13, 63, 1.2), **POLVO))
    # 6: el enterrador palea; los dos se burlan
    if t > T_BU - .05:
        s.relleno = -.66 + .28 * ss(T_BU + .8, T_BU + 1.0, t) + .26 * ss(T_BU + 1.8, T_BU + 2.0, t) if t > c + .3 else None; f = [-.86, gy(-.86, .75), .72]; d, p = cava(t, .30 - (T_PAF - .02 - T_BU) * 0, [f[0], f[1], f[2]], 1.0); tp = T_PAF - .16; x_ = f[0] - 1.6 * (1 - ss(T_BU - .05, T_BU + .4, t)); d["foot"][0] = x_
        fase = lambda q: q
        if t > tp - .62:   # la palada, a la cara
            u = lin(tp - .62, tp, t); K = [(0, .05, .10, 160), (.45, -.10, .25, 175), (.72, .25, .55, 90), (1, .55, .95, 60)]; i = max(j for j in range(3) if K[j][0] <= u); a, b = K[i], K[i + 1]; z = ss(a[0], b[0], u); X, Y, r = [a[j] + (b[j] - a[j]) * z for j in (1, 2, 3)]; ff = [f[0], f[1], f[2]]
            d = dict(foot=ff, L=M("en", ff, [ff[0] + X * .5 - .05, Y * .7 + .15, .4], "L", front=1), R=M("en", ff, [ff[0] + X, Y + .10, .4], "R", front=1), lean=-6 * hop(u * .8) + 13 * ss(.6, 1, u), head=[4 * u, 0, -6 + 12 * u], look=[12, 0], face="k_chulo", oR=dict(k="pala", s=.66, r=round(r, 1), tierra=int(.35 < u < .97)), vt=round(20 * golpe(t, tp, 5, 16), 1))
            if t > tp + .25: d["face"] = "k_contento"
        else: s.ob += terrones(t, T_BU + .62, [-.35, 1.2, .5], [.3, 2.0, -.6], 14, 41); s.ob += terrones(t, T_BU + 1.62, [-.35, 1.2, .5], [.3, 2.0, -.6], 14, 43)
        s.ch.append(en_de(d))
        xb = 1.38 - .36 * ss(T_BU, T_BU + .4, t) - .22 * ss(T_OYE - .3, T_OYE, t); f3 = [xb, 0, 1.0]; q = abs(math.sin(t * 8)); hit = t > T_PAF; z = eo((t - T_PAF) / .14) if hit else 0; u = ss(T_OYE - .15, T_OYE + .1, t)
        L = mezcla(F(20 + 20 * q, 60, front=1), F(-110, 60, front=1), u); R = mezcla(F(130, -380 + 80 * q), F(-150 + 0 * q, -90 - 150 * ss(T_FLO, T_FLO + .15, t), front=1), u); hd = [0, 4 * q - 7 * u + 10 * z, 7 * math.sin(t * 4) * (1 - z)]; s.ch.append(PH("b3", [f3[0] + .10 * z, f3[1] + .06 * q * (1 - u) + .12 * hop((t - T_PAF) / .25), f3[2]], "k_sorpresa" if hit else "k_contento", mezcla(L, F(190, -200), z), R if not hit else mezcla(R, F(190, -240), z), oR=dict(k="flor", s=1.0, r=round(8 * math.sin(t * 5), 1)) if t > T_OYE - .35 else None, lean=(5 * math.sin(t * 4) - 4 * u) * (1 - z) + 12 * z, head=hd, look=[-10, 0], talk=habla(t, T_OYE, ult(5)), squash=.05 * z * math.exp(-max(0, t - T_PAF) * 6)))
        f4 = [1.62 + 1.3 * (1 - ss(T_BU + .10, T_BU + .6, t)), 0, .62]; r = math.sin(t * 13); w = hop((t % 1.1) / 1.1); s.ch.append(PH("b4", [f4[0], .04 * abs(r), f4[2]], "k_contento", mezcla(F(240, -240 + 20 * r, front=1), F(-10, 170, front=1), ss(T_MOT + .5, T_MOT + .7, t)), F(-20, 170 + 20 * r, front=1), lean=-7 * w + 2 * r, head=[0, 8 * w, 5 * r], look=[-12, 4], talk=habla(t, T_MOT, T_MOT + .6)))
        s.ob += terrones(t, tp - .02, [f[0] + .85, 1.30, 1.05], [5.4, 1.6, 0], 16, 47, .9, .9, suelo=-9, vida=.20)
        if hit: s.ob += terrones(t, T_PAF, [xb - .05, 1.30, 1.15], [-.3, 1.6, .5], 18, 49, .8, 2.6)
        if visto(t, T_PAF, T_PAF + .5): s.bg.append(dict(t="masa", b=polvareda([xb, 1.15, 1.15], t - T_PAF, 14, .12, 66), **POLVO)); 
        sacude(s.fx, t, T_PAF, 12, 10, s.i, .4)
def estalla2(t, a, P, s):
    y = t - a
    if 0 <= y < .5: s.bg.append(dict(t="masa", b=polvareda(P, y, 16, .10, 71, 1.4), **POLVO)); s.fx.append(dict(t="conc", p=r3(P), r0=560, sd=s.i // 2, a=round(.7 * (1 - y / .5), 2)))
def suya(t, s):   # frase 9
    if not visto(t, T_UL + .15, T_BR + .5): return
    s.yo = 1; s.vela = [0, 1.9, .5]
    if t < T_AM + .45:
        if t < T_SUY - .1: d, p = cava(t, .1, FO, .72); s.ob += lanzadas(t, .1, FO, .72, T_UL, T_SUY - .1)
        else:
            u = ss(T_SUY - .1, T_SUY + .15, t); a = abs(math.sin((t - T_SUY) * 9)); f = list(FO); R = M("en", f, [.80 + .05 * a, .78 + .05 * a, .3], "R", front=1); d = dict(foot=f, L=F(60, 160), R=R, lean=6 * u, head=[4, -3 * a, 7 * u], look=[14 * (1 - ss(T_SUY + .3, T_SUY + .5, t)), 0], face="k_contento", squash=0, oR=None, vt=8 * math.sin(t * 7)); d["oL"] = dict(k="pala", s=.62, r=4)
        if t > T_MET - .02:   # salto y al fondo
            u = lin(T_MET, T_MET + .42, t); f = [.02 * u, -.64 + 1.15 * hop(u * .8) * (u < 1) - .56 * u, -.05 + .15 * u]; f[1] = -.64 + .75 * math.sin(pi * u) - .56 * u; z = lin(T_TAP, T_APA, t); w = math.sin(t * 13); q = ss(T_TAP - .1, T_TAP + .1, t)
            d = dict(foot=[f[0], f[1] - 1.15 * ss(T_APA - .15, T_APA + .42, t), f[2]], L=F(170 - 60 * q + 40 * w * q, -430 + 330 * q + 60 * w * q), R=F(170 - 60 * q - 40 * w * q, -430 + 330 * q - 60 * w * q), lean=4 * w * q, head=[3 * w * q, 0, 5 * w * q], look=[0, 0], face="k_contento" if u < 1 else "k_chulo", squash=.10 * hop((t - T_MET - .42) / .25), oR=None, vt=round(18 * math.sin(pi * 2 * u) + 6 * math.sin(t * 8), 1))
            s.relleno = -.70 + .70 * ss(T_TAP - .05, T_APA + .05, t)
            if visto(t, T_MET + .40, T_MET + .9): s.bg.append(dict(t="masa", b=polvareda([0, .05, .2], t - T_MET - .40, 18, .13, 68, 1.1), **POLVO))
            sacude(s.fx, t, T_MET + .42, 10, 14, s.i, .4)
            for j in range(7): a = T_TAP - .05 + j * (T_APA - T_TAP + .05) / 7; s.ob += terrones(t, a, [(.95 if j % 2 else -.75), .35, .1 * (j % 3)], [(-1.9 if j % 2 else 1.6), 2.6, .15], 14, 80 + j, 1.0, 1.0, suelo=-.35 + .05 * j, vida=1.0)
        if t > T_AM - .15: d["velaOff"] = 1
        if t < T_AM + .35: s.ch.append(en_de(d, zBias=.10 if t > T_MET + .3 else .30))
        s.vela = [0, 1.9 - 1.2 * ss(T_MET, T_MET + .5, t), .6]
        if visto(t, T_AM - .15, T_AM + .5): y = t - T_AM + .15; s.ob += [dict(k="humo3", p=r3([.05 + .05 * math.sin(y * 9 + j), .30 + .7 * y + .09 * j, .3]), s=round(.16 + .25 * y, 2), o=round(.7 * (1 - y / .65), 2)) for j in range(5)]
    else: s.relleno = 0
PT = [C1 + .30 + .43 * j for j in range(8)]            # cada palada
def vuela(P, Q, T, y): return [P[0] + (Q[0] - P[0]) / T * y, P[1] + ((Q[1] - P[1]) / T + 4.9 * T) * y - 4.9 * y * y, P[2] + (Q[2] - P[2]) / T * y]
XM = X1 + 1.12; ZM = -.45; XH = X1 - .35
def playa(t, s):
    # el montón crece A GOLPES, cuando cae cada palada
    k = .20 + sum(.128 * back(lin(a + .36, a + .60, t), 3.2) for a in PT); k += .05 * golpe(t, T_CZ, 7, 24); top = 1.02 * k; s.sc["montonP"] = [k * .70, k, k * .62]; s.offs["montonP"] = [.17, 0, 0]
    if t < T_CZ - .01: s.hide.append("cruzP")
    for j, a in enumerate(PT):
        y = t - a
        if 0 <= y < .40:   # la palada entera vuela del hoyo al montón
            c = vuela([XH + .42, .62, -.15], [XM - .05, top * .9, ZM], .38, y); s.bg.append(dict(t="masa", b=[[round(c[0] + .10 * (H(n, j) - .5) * (1 + 3 * y) - .05 * n * y * 3, 3), round(c[1] + .10 * (H(n, j + 20) - .5) * (1 + 3 * y) - .03 * n * y, 3), c[2], round(.085 - .008 * n, 3)] for n in range(7)], **ARENA))
        s.ob += terrones(t, a + .02, [XH + .35, .60, -.1], [1.7, 2.6, .5], 9, 21 + j, .8, 1.4, k="terron", suelo=.05, vida=.8)
        if .36 <= y < .85: s.bg.append(dict(t="masa", b=polvareda([XM, top * .82, ZM + .1], y - .36, 9, .06, 60 + j), **ARENA)); s.ob += terrones(t, a + .36, [XM, top * .9, ZM + .15], [0, 1.2, .8], 8, 41 + j, .8, 1.6, k="terron", suelo=.03, vida=.7)
    # ----- el crío: cava, se hunde, se esconde, sale con la cruz, sube al montón y la clava
    hun = sum(.066 * ss(a - .16, a - .02, t) for a in PT); FIN = PT[-1] + .16; esc = ss(T_DELA - .02, T_DELA + .14, t); asoma = abs(math.sin((t - T_DELA) * 5.2)) * (t > T_DELA + .1); T_S = T_SOSP + .22; T_P = T_S + .40; T_R = T_CZ - .72
    kk = {}; o = None; lk = [8, 6]; zb = .02
    if t < T_S:
        u = ((t - PT[0]) / .43) % 1 if PT[0] - .43 < t < FIN else (.5 if t < C1 + .2 else .3); up = 1 if u < .16 else 1 - ss(.16, .50, u) if u < .80 else ss(.80, 1, u); up *= t < FIN + .1
        f = [XH, -hun + .10 * hop((u - .84) / .3) - (.17 - .20 * asoma) * esc, -.22]; L = mezcla(F(190, 150, front=1), F(70, -260, front=1), up); R = mezcla(F(60, 190, front=1), F(330, -420, front=1), up); face = "k_esfuerzo" if .45 < u < .97 else "k_contento"
        lean = 13 - 27 * up; hd = [0, 14 - 24 * up, 9 * up - 4]; o = dict(k="palita", s=1.35, r=round(165 - 125 * up, 1)); lk = [12, 12 - 24 * up]
        if esc > 0: L = mezcla(L, F(60, -170, front=1), esc); R = mezcla(R, F(60, -170, front=1), esc); face = "k_sorpresa"; lean = 0; hd = [0, -6, 6 * math.sin(t * 9) * asoma]; o = o if esc < .5 else None; lk = [14, -14]
    elif t < T_R:   # salta fuera del hoyo con la cruz en alto
        u = lin(T_S, T_P, t); a = math.sin((t - T_P) * 9); w = ss(T_P + .06, T_P + .22, t); f = [XH + (X1 + .30 - XH) * u, -.85 * (1 - u) ** 2 + 1.0 * hop(u) + .05 * abs(a) * w, -.22 + .80 * u]; zb = .02 if u < .35 else .3
        L = mezcla(F(200, -420), F(-60, 90, front=1), w); R = mezcla(F(200, -470), F(230, -330 + 40 * a, front=1), w); face = "k_contento" if t < T_P + .5 else "k_chulo"; lean = 6 * a * w; hd = [0, -5, 7 * a * w]; o = dict(k="cruzn", s=1.7, r=round(360 * ss(T_P + .20, T_P + .75, t) + 9 * a, 1)); lk = [0, 0] if t > T_P + .3 else [12, -8]
        if u < 1: kk["legIK"] = dict(hip=[0, -40], L=[40, -170 * hop(u)], R=[-40, -230 * hop(u)], rotL=-20, rotR=24, kneeOut=.5)
        if visto(t, T_P, T_P + .5): s.bg.append(dict(t="masa", b=polvareda([X1 + .30, .03, .6], t - T_P, 10, .07, 81), **ARENA))
    else:   # corre montón arriba, brinca y ¡zas!; luego se deja resbalar
        ar = lin(T_R, T_R + .40, t); u = lin(T_R + .40, T_CZ, t); ba = ss(T_CZ + .30, T_CZ + .62, t); lg, br = anda(ar * 1.5, 1.2, .88); P0 = [X1 + .30, 0, .58]; P1 = [XM - .46, top * .52, ZM + .52]
        if t < T_R + .40: f = [P0[q] + (P1[q] - P0[q]) * ar for q in range(3)]; f[1] = P1[1] * ar + .05 * abs(br); kk["legIK"] = lg; L = F(150, -120 + 90 * br); R = F(230, -430); lean = 9; hd = [4, -6, 5]; face = "k_contento"; o = dict(k="cruzn", s=1.7, r=6)
        else:
            f = [P1[0] + .10 * u, P1[1] + .72 * hop(u) * (t < T_CZ), P1[2]]; q = ss(.62, 1, u); L = mezcla(F(60, -480, front=1), M("n3", f, [XM - .06, top + .34, ZM + .3], "R", front=1), q); L = F(-40, -60, front=1) if q > .9 else L; R = mezcla(F(170, -520, front=1), M("n3", f, [XM - .02, top + .40, ZM + .3], "R", front=1), q); lean = -10 + 24 * q; hd = [0, -10 + 22 * q, 6]; face = "k_esfuerzo" if u < 1 else "k_contento"; o = dict(k="cruzn", s=1.7, r=round(-14 + 14 * q, 1)) if t < T_CZ - .02 else None
            if u < 1: kk["legIK"] = dict(hip=[0, -30], L=[30, -190 * hop(u)], R=[-30, -190 * hop(u)], rotL=-18, rotR=18, kneeOut=.5)
        if t > T_CZ + .22:
            v = ss(T_CZ + .22, T_CZ + .42, t); f = [f[0] + (X1 + .40 - f[0]) * ba, f[1] * (1 - ba), f[2] + .1 * ba]; b = math.sin(t * 5); L = mezcla(L, F(-105, 60, front=1), v); R = mezcla(R, F(-105, 60, front=1), v); lean = 3 * b * v; hd = [0, 7 * v * abs(b), 4 * b]; face = "k_chulo" if t > T_ENC + .28 else "k_contento"; lk = [0, 0]
    s.ch.append(PH("n3", f, face, L, R, oR=o, lean=lean, head=hd, look=lk, zBias=zb, **kk))
    # la cruz
    if t >= T_CZ - .01:
        q = golpe(t, T_CZ, 6, 30); s.sc["cruzP"] = [1.55] * 3; s.offs["cruzP"] = [.17, round(top - .22 + .5 * max(0, 1 - (t - T_CZ + .01) / .05), 3), .02]; s.rot["cruzP"] = [0, 0, round(.10 * q, 3)]
        s.bg.append(dict(t="masa", b=polvareda([XM, top * .8, ZM + .25], t - T_CZ, 14, .09, 69, .35), **ARENA)) if t < T_CZ + .5 else None; s.ob += terrones(t, T_CZ, [XM, top * .8, ZM + .2], [-.4, 1.7, 1.2], 16, 71, .9, 2.4, k="terron", suelo=.03, vida=.7)
        sacude(s.fx, t, T_CZ, 16, 22, s.i, .4); flare(s.fx, t, T_CZ + .10, [XM, top + .62, ZM + .1], 80)
    # ----- el socorrista: llega a zancadas, ve el montón, lo señala; con la cruz se le corta el enfado y se quita la gorra
    T_G = T_MON + .05
    if t > T_G:
        x0 = X1 + 1.62; x = keyl([(T_G, X1 + 4.3), (T_DELA - .04, x0)], t); an = t < T_DELA - .04; lg, br = anda(-x * 1.1, 1.15, 1.32); w = math.sin(t * 9); f = [x, .04 * abs(br) * an, -1.35]; kk = {}; sr = 0
        if an: kk["legIK"] = lg; L = F(150, -60 - 170 * br); R = F(150, -60 + 170 * br); lean = -9; hd = [0, 4 * br, -4]; face = "k_rabia"; lk = [-14, 6]
        elif t < T_CZ:
            q = back(lin(T_DELA, T_DELA + .20, t), 2.6); m = ss(T_SOSP - .05, T_SOSP + .18, t); n = ss(T_P + .1, T_P + .35, t); d = golpe(t, T_DELA, 6, 18)
            L = mezcla(F(150, -100), M("so", f, [XM + .05 + .06 * w, top + .20 + .05 * w, -.9], "L", front=1), min(1, q)); L = mezcla(L, F(-60, -560, front=1), m); L = mezcla(L, F(60, 150, front=1), n); R = mezcla(F(150, 0), F(50, 150, front=1), ss(T_DELA, T_DELA + .2, t))
            lean = -6 * (1 - m) - 15 * m * (1 - n) - 4 * n + 3 * d; hd = [-6 * m, 4 + 6 * m + 3 * w * (1 - m), -6 - 8 * m * (1 - n)]; face = "k_rabia" if t < T_SOSP or t > T_P + .55 else "k_sorpresa"; lk = [-14, 10]; lz = max(0, math.sin(t * 15)) * n; hd[2] += 4 * math.sin(t * 7.5) * n; hd[1] += 3 * abs(math.sin(t * 7.5)) * n; lean += 2.5 * math.sin(t * 7.5) * n; f[1] += .03 * lz; kk["legIK"] = dict(hip=[0, 0], L=[0, 0], R=[0, 0], rotL=round(-16 * lz, 1), rotR=0)
        else:
            y = t - T_CZ; su = hop(y / .22); en = ss(T_ENC - .06, T_ENC + .14, t); f = [x0, .20 * su, -1.35]; L = mezcla(F(190, -330), F(20, 120, front=1), en); R = mezcla(F(190, -330), F(-150, 40, front=1), en); lean = 5 * su - 5 * en; hd = [-3 * en, -8 * su + 15 * en + 2 * math.sin(t * 5) * en, -5 * en]; face = "k_sorpresa" if t < T_ENC + .35 else "k_contento"; lk = [-12, 14 * en]; sr = t > T_ENC - .02
        s.ch.append(PH("so", f, face, L, R, lean=lean, head=hd, look=lk, sinhat=1 if sr else None, oR=dict(k="gorra", s=1.0) if sr else None, **kk))
        if an and visto(t, T_G + .1, T_DELA): s.ob += [z for j in range(5) for z in terrones(t, T_G + .12 + .16 * j, [X1 + 4.3 - 2.58 * (.12 + .16 * j) / (T_DELA - .04 - T_G), .05, -1.3], [.8, 1.4, .3], 4, 140 + j, .7, .8, k="terron", suelo=.02, vida=.5)]
    s.sinsoc = 1
CARRO = 25.2
def manos_esc(who, f, d, off):   # manos y pies agarrados a peldaños de verdad: el miembro se queda quieto en su peldaño mientras el cuerpo baja y luego salta dos más abajo
    u = ((d / .32 + off) / 2) % 1; return .64 * (u if u < .66 else .66 * (1 - ss(.66, 1, u))) - .21
def tunel(t, s):   # frases 14–16, la tierra en corte
    xc = x_carro(t); s.hide += ["loma", "mueble", "restoT"]; dentro = visto(t, T_LL + .12, T_ST + .06)
    if not dentro: s.hide += ["galF"]
    s.tun = [1.2 + 5.5 * ss(4.35 + 3.8 * j - 1.6, 4.35 + 3.8 * j - .4, xc + 1.5) if j < 5 else (1.2 + 5 * ss(T_ST - .3, T_ST, t)) for j in range(7)]; s.tun[0] = 6.5
    for j in range(7):
        if s.tun[j] < 3: s.hide.append(f"luzT{j}")
        else: s.ob.append(dict(k="chispa3", p=[X0 + 4.35 + 3.8 * j, -3.12 if j < 6 else -1.97, -.46], s=round(.75 + .05 * math.sin(t * 13 + j) + 1.2 * hop((s.tun[j] - 3) / 3.6), 2), o=.55))
    # vagoneta: espera abajo, se hunde con el golpe, corre y se estampa contra el tope
    mv = visto(t, T_TUN, T_ST); T_H = T_TUN + .02; q = golpe(t, T_H, 9, 30); fr = golpe(t, T_ST, 7, 24); s.offs["carroT"] = [round(xc - 2.5, 3), round(.035 * abs(math.sin(t * 31)) * mv - .05 * max(0, q), 3), 0]; s.rot["carroT"] = [round(.03 * math.sin(t * 23) * mv, 3), 0, round(.05 * q - .30 * hop((t - T_ST) / .34), 3)]
    # ---- él
    d = {}; zb = .3; nu = None; f = None
    if t < C2 + .30:   # se asoma al hoyo, saluda
        b = math.sin(t * 11); w = ss(C2 + .16, C2 + .28, t); f = [X0 + .92, 0, -.35]; d = dict(L=mezcla(F(80, 60), F(170, 120), w), R=mezcla(F(150, -430 + 45 * b, front=1), F(190, 120), w), face="k_chulo", lean=4 * b * (1 - w) + 8 * w, head=[0, -4 + 14 * w, 5 * b], squash=.10 * w, look=[0, 0])
    elif t < C2 + .55:   # salta al hoyo y se agarra
        u = lin(C2 + .30, C2 + .55, t); f = [X0 + .92 + 1.08 * u, -.30 * u * u + .62 * hop(u), -.35 + .08 * u]; nu = u > .55; d = dict(L=F(150, -470, front=1), R=F(150, -470, front=1), face="k_contento", lean=10 * hop(u), head=[0, -6, 8 * (1 - u)], legIK=dict(hip=[0, -30], L=[50, -190 * hop(u)], R=[-50, -230 * hop(u)], rotL=-18, rotR=18, kneeOut=.5))
    elif t < T_LL:   # de espaldas: peldaños y luego resbalando por los largueros
        y = y_esc(t); dp = -y; f = [X0 + 2.0, y, -.27]; nu = True; r = ss(T_SL, T_SL + .12, t); S = 1700 / 1.30
        hL, hR, pL, pR = [manos_esc("en", f, dp, k) for k in (0, 1, 1, 0)]; z = math.sin(dp / .32 * pi)
        L = mezcla(M("en", f, [X0 + 1.76, y + 1.12 + hL, -.4], "L", front=1), M("en", f, [X0 + 1.60, y + 1.18, -.4], "L", front=1), r); R = mezcla(M("en", f, [X0 + 2.24, y + 1.12 + hR, -.4], "R", front=1), M("en", f, [X0 + 2.40, y + 1.18, -.4], "R", front=1), r)
        ik = dict(hip=[round(16 * z * (1 - r), 1), round(-20 - 40 * r, 1)], L=[round(30 * (1 - r) - 105 * r, 1), round(-(pL + .21) * S * (1 - r) - 60 * r, 1)], R=[round(-30 * (1 - r) + 105 * r, 1), round(-(pR + .21) * S * (1 - r) - 60 * r, 1)], rotL=round(-30 * r, 1), rotR=round(30 * r, 1), kneeOut=.6)
        d = dict(L=L, R=R, face="k_contento", lean=4 * z * (1 - r) + 3 * math.sin(t * 21) * r, head=[0, -6 * r, 6 * z * (1 - r) + 4 * math.sin(t * 17) * r], legIK=ik, vt=-14 * r)
        if r > .5:   # chispas y humillo de guantes y botas
            for x, h in ((1.62, 1.16), (2.38, 1.16), (1.70, .06), (2.30, .06)):
                s.ob += [dict(k="chispa3", p=r3([X0 + x + (H(j, s.i) - .5) * .10, y + h + .10 * j + .1 * H(j, s.i + 3), -.22]), s=round(.17 * (.6 + .7 * H(s.i, j)) * (1 - j * .16), 2), o=.95) for j in range(4)]
                s.fx.append(dict(t="brasas", b=[[round(X0 + x + (H(j, s.i) - .5) * .35, 3), round(y + h + .75 * H(j, s.i + 7), 3), -.2, .012] for j in range(5)]))
    elif t < T_TUN + .04:   # toca suelo, rebota y cae de culo en la vagoneta
        u = lin(T_LL + .07, T_TUN + .04, t); a = t - T_LL; f = [X0 + 2.0 + .45 * u, -4.80 + .55 * hop(u) - .16 * u, -.27 - .93 * u]; nu = u < .25; d = dict(L=F(170, -120 - 300 * hop(u)), R=F(170, -120 - 300 * hop(u)), face="k_contento", lean=0, head=[0, 10 * (u == 0) - 8 * hop(u), 6 * u], squash=.22 * hop(a / .10), vt=30 * hop(u), legIK=dict(hip=[0, 60 * (u == 0)], L=[-40, -160 * hop(u)], R=[40, -160 * hop(u)], kneeOut=.6))
    elif t < T_ST - .01:   # ¡a correr!: dentro del ataúd, brazos arriba en la curva, se agarra el sombrero
        b = math.sin(t * 13); f = [X0 + xc - .1, -4.98 + .035 * abs(math.sin(t * 31)), -1.2]; m = ss(T_TUN + .45, T_TUN + .65, t) * (1 - ss(T_CAM - .28, T_CAM - .10, t)); d = dict(L=mezcla(F(130, 40, front=1), F(210, -440 + 60 * b), m), R=mezcla(F(60, -520, front=1), F(210, -440 - 60 * b), m), face="k_contento" if t < T_CAM - .05 else "k_sorpresa", lean=5 * math.sin(t * 6) - 0, head=[0, -5, 5 * b], vt=round(-20 + 14 * math.sin(t * 25), 1), look=[8 * math.sin(t * 5), 0]); zb = .02
    else:   # la vagoneta frena de golpe: sale volando, cae de pie, presenta los ataúdes, enciende la mecha y pies para qué os quiero
        T_F = T_CAM + .56; u = lin(T_ST - .01, T_F, t); y = t - T_F; m = ss(T_POL - .36, T_POL - .12, t); r = lin(T_POL + .10, T_POL + .95, t); x1 = 24.95
        xx = x1 - 7.5 * r ** 1.3; f = [X0 + (xc - .1) * (1 - u) + xx * u, -4.95 * (1 - u) - 4.84 * u + .45 * hop(u), -1.2 * (1 - u) - .42 * u]; b = math.sin(t * 8)
        if u < 1: d = dict(L=F(230, -300 + 160 * u), R=F(230, -300 - 100 * u), face="k_sorpresa", lean=12 * math.sin(u * 6), head=[0, -6, 8 * math.sin(u * 9)], vt=50, legIK=dict(hip=[0, -30], L=[-90 * hop(u), -200 * hop(u)], R=[90 * hop(u), -140 * hop(u)], rotL=20, rotR=-20, kneeOut=.4))
        else:
            sq = .20 * hop(y / .14); p = ss(T_F + .12, T_F + .28, t); d = dict(L=mezcla(mezcla(F(170, 60), F(80, 60), p), F(60, 150, front=1), m), R=mezcla(mezcla(F(170, 60), F(320, -250 + 40 * b), p), M("en", f, [X0 + 25.30, -4.12, -.1], "R", front=1), m), face="k_chulo" if m < .5 else "k_contento", lean=5 * b * p * (1 - m) + 24 * m, head=[4 * m, 12 * m, 4 * b * (1 - m) + 6 * m], squash=sq + .10 * m, vt=round(12 * b, 1), look=[14, 6 * m], legIK=dict(hip=[0, round(230 * m + 90 * hop(y / .16), 1)], L=[-30 * m, 0], R=[40 * m, 0], kneeOut=.55))
            if r > 0: lg, br = anda(-xx * 1.1, 1.25, 1.3); d.update(legIK=lg, L=F(170, -150 - 200 * br), R=F(170, -150 + 200 * br), lean=-15, squash=0, head=[0, -4, -6], vt=40, look=[-14, 0], face="k_sorpresa")
    if f and t < T_POL + 1.0: s.ch.append(PH("en", f, d.pop("face"), d.pop("L"), d.pop("R"), zBias=zb, nuca=1 if nu else None, **d))
    if visto(t, T_LL, T_LL + .5): s.bg.append(dict(t="masa", b=polvareda([X0 + 2.0, -4.8, -.2], t - T_LL, 14, .12, 33, 1.0), **POLVO)); sacude(s.fx, t, T_LL, 14, 22, s.i, .3)
    sacude(s.fx, t, T_H, 10, 20, s.i, .3); sacude(s.fx, t, T_ST, 26, 22, s.i, .4)
    if visto(t, T_CAM + .56, T_CAM + 1.0): s.bg.append(dict(t="masa", b=polvareda([X0 + 24.95, -4.8, -.35], t - T_CAM - .56, 12, .10, 34), **POLVO))
    # chispas de las ruedas
    if visto(t, T_TUN + .2, T_ST + .15):
        n = 5 if t < T_ST - .25 else 10
        for z in (-1.52, -.88): s.ob += [dict(k="chispa3", p=r3([X0 + xc + .5 - .16 * j * H(j, s.i), -4.74 + .22 * H(j, s.i + 2) * (n / 5), z + (H(j, s.i + 5) - .5) * .3]), s=round(.13 * (.5 + H(s.i, j)) * (n / 6), 2), o=.95) for j in range(n)]
    # ---- los compañeros, vivitos: uno empuja y los demás le jalean pegados a la pared
    if visto(t, T_SL + .3, T_ST + .4):
        x = xc - 1.38; lg, br = anda(x * .8, 1.1, 1.22); f = [X0 + x, -4.84 + .04 * abs(br) * mv, -1.2 - .30]; g = math.sin(t * 12); s.ch.append(PH("b3", f, "k_esfuerzo" if mv and (t % .6) > .3 else "k_contento", F(60, 0, front=1) if mv else F(170, -400 + 70 * g), F(60, 0, front=1) if mv else F(170, -400 - 70 * g), lean=4 * br * mv, head=[0, 4 * br, 5 * g], legIK=lg if mv else None))
    if dentro or visto(t, T_ST, T_ST + .4):
        for j, (w, x, z) in enumerate((("tr", 6.6, -2.12), ("ca", 9.7, -.46), ("s5", 12.7, -2.12), ("b4", 15.6, -.46), ("s6", 18.4, -2.12), ("tr2", 21.2, -.46))):
            if x < xc + 2.6 and x > xc - 7: g = abs(math.sin(t * 13 + j)); s.ch.append(PH(w[:2], [X0 + x, -4.84 + .22 * g, z], "k_contento", F(170, -470 + 60 * g), F(170, -470 + 60 * (1 - g)), lean=7 * math.sin(t * 13 + j), head=[0, -5, 6 * g], oR=dict(k="farol", s=.7) if w == "s5" else dict(k="trompeta", s=.9, r=-20) if w[:2] == "tr" else None, id=w + "t"))
    # tapas que saltan una tras otra
    for j, a in enumerate(T_TAPAS):
        k = f"tapaT{j+1}"; y = t - a
        if y > 0: s.offs[k] = [round((.5 - .5 * j) * y, 3), round(max(-.35, 4.2 * y - 4.9 * y * y) if y < 1.4 else -.35, 3), round(.9 * min(y, .55), 3)]; s.rot[k] = [round(min(y, .85) * 7.4, 3), 0, round(min(y, .85) * (3 - 3 * j), 3)]; 
        if y > .95: s.hide.append(k)
        if 0 <= y < .45: s.bg.append(dict(t="masa", b=polvareda([X0 + 26.95 + 1.75 * j, -4.3, -.4], y, 12, .09, 90 + j), **POLVO)); sacude(s.fx, t, a, 7, 9, s.i, .3)
        flare(s.fx, t, a + .06, [X0 + 26.95 + 1.75 * j, -4.0, -.2], 70)
    # la mecha: la chispa corre por el suelo, sube por el barril y se mete dentro
    if t > T_POL - .10:
        u = uM(t); p = fMecha(u); k = 1.25 if u > 0 else .8; ya = t > T_BOOM - .15
        if not ya:
            for j in range(12): q = fMecha(max(0, u - .008 * j)); s.ob.append(dict(k="chispa3", p=r3([q[0] + .05 * (H(j, s.i) - .5), q[1] + .04 + .16 * H(j, s.i + 1) * (j < 7), q[2] + .06]), s=round((.62 - .045 * j) * k * (.7 + .5 * H(s.i, j)) * .55, 2), o=.95))
            s.fx.append(dict(t="brasas", b=[[round(p[0] - .5 * H(j, s.i), 3), round(p[1] + .55 * H(j, s.i + 7), 3), p[2] + .1, .014] for j in range(12)])); flare(s.fx, t, T_POL - .06, [X0 + 25.42, -4.7, 0], 90, .3)
            for j in range(5): q = fMecha(max(0, u - .05 - .035 * j)); s.bg.append(dict(t="vapor92", b=[[q[0], q[1] + .12 + .05 * j, q[2], .10 + .05 * j, round(.55 - .1 * j, 2)]]))
        # medio segundo de silencio: el barril se hincha
        hi = ss(T_BOOM - .30, T_BOOM, t); s.sc["barrilH"] = [round(1 + .16 * hi + .03 * hi * math.sin(t * 90), 3), round(1 - .06 * hi, 3), round(1 + .16 * hi, 3)]
        if hi > 0: s.fx.append(dict(t="tinte", col=f"rgba({round(255 - 90 * hi)},{round(255 - 120 * hi)},{round(255 - 140 * hi)},1)"))
    # arriba, el general y la taza
    if t > T_POL + .3:
        q = ss(T_TIE - .55, T_TIE + .15, t); w = t * 47; v = q * (1 + 1.2 * ss(T_TIE + .3, T_BOOM, t)); f = [X0 + 27.95 + .008 * v * math.sin(w), 4.62, -.75]; so = t > T_TIE + .32
        s.ch.append(PH("ge", f, "k_sorpresa" if so else "k_contento", F(140, -200 + 120 * q), mezcla(F(190, -560 + 30 * math.sin(t * 4)), F(210, -300 + 14 * math.sin(w) * v), q), oR=dict(k="copa", s=1.0, rr=round(8 + 6 * v * math.sin(w), 1)), lean=-6 * q, head=[0, 9 * q, -5 * q + 2 * v * math.sin(w * .7)], look=[-14 * q, 12 * q]))
        s.offs["tazaT"] = r3([.014 * v * math.sin(w), .035 * v * abs(math.sin(w * .8)), .01 * v * math.cos(w)]); s.rot["tazaT"] = [round(.07 * v * math.sin(w * .9), 3), 0, round(.10 * v * math.cos(w * .8), 3)]; s.offs["mesaT"] = r3([.006 * v * math.sin(w * 1.1), .012 * v * abs(math.sin(w * .8)), 0]); s.offs["arribaT"] = r3([.01 * v * math.sin(w), 0, 0])
        if q > .1: s.ob += [dict(k="terron", p=r3([X0 + 27.0 + (H(j, 3) - .5) * .20, 5.56 + .30 * v * hop((t * 3.1 + H(j, 5)) % 1) * H(j, 6), -.60]), r=[t * 5, j, 0], s=round(.35 * min(1, q), 2)) for j in range(9)]
        if q > .3 and t < T_MEC + .15: s.fx.append(dict(t="sacude", dx=round(5 * v * math.sin(s.i * 2.6), 1), dy=round(5 * v * math.sin(s.i * 3.7), 1), z=round(.0102 * abs(v), 4)))
        for j in range(3):   # anillos en el café y en el mantel
            z = (t * 2.6 + j / 3) % 1; s.fx.append(dict(t="aroG", p=[X0 + 27.0, 5.565, -.62], r=round(.10 * z, 3), a=round(q * (1 - z), 2))) if q > .05 else None
MASA = lambda b, col, som, ic, ink=1: dict(t="masa", b=[z for z in b if z[3] > .02], col=col, som=som, ic=ic, ink=ink)
def bolas(C, n, sd, y, vy, vx, r, vida, y0=0):   # bolas de fuego con forma: cada una nace blanca, pasa a amarilla y naranja y acaba en humo
    H_, N_, A_, B_ = [], [], [], []
    for j in range(n):
        w = y - y0 * H(j, sd + 9); L = vida * (.6 + .6 * H(j, sd))
        if w <= 0 or w > L: continue
        u = w / L; a = (H(j, sd + 1) - .5) * 2; e = eo(u, 2.2); p = [round(C[0] + a * vx * e, 3), round(C[1] + vy * (.25 + .75 * H(j, sd + 2)) * e, 3), round(C[2] + 1.5 * (H(j, sd + 3) - .5), 3)]; R = r * (.55 + .7 * H(j, sd + 4)) * min(1, .35 + w * 7)
        H_.append(p + [round(R * (1 + .5 * u) * (1 - ss(.58, 1, u)), 3)]); N_.append(p + [round(R * .92 * (1 - u * 1.25), 3)]); q = [p[0], round(p[1] + .10 * R, 3), p[2]]; A_.append(q + [round(R * .68 * (1 - u * 1.7), 3)]); B_.append(q + [round(R * .42 * (1 - u * 2.6), 3)])
    return [MASA(H_, "#75655c", "#54463f", "#2c211c"), MASA(N_, "#f0801f", "#cf5a12", "#8a2f0a", .6), MASA(A_, "#ffc636", "#f6a11e", "#ffc636", 0), MASA(B_, "#fff6d2", "#ffe79a", "#fff6d2", 0)]
def boom(t, s):   # frase 17: la colina ENTERA salta (mismo sitio, sin cambiar de plano: la cámara sale despedida hacia atrás)
    y = t - T_BOOM; h = alto(y); w = max(0, t - T_AI); s.hide += ["corte", "d_corte", "d_lomaH", "arribaT", "d_arribaT", "mesaT", "tazaT", "polvoraT", "barrilesT", "barrilH", "ataudT", "tapaT", "mechaN", "farolesT", "luzT", "galF", "carroT", "d_gal", "vigasT"]; s.tun = [9 * max(0, 1 - y / 1.6)] * 7
    tm = .10 * math.exp(-y * 3) * math.sin(y * 60)
    s.offs["lomaA"] = r3([-.10 * h / 13 - 3.4 * w, h - .5 * h / 13 - 5 * w * w, 0]); s.rot["lomaA"] = [0, 0, round(.05 * h / 13 + .55 * w + tm * .3, 4)]
    s.offs["lomaB"] = r3([0, h - 6.5 * w * w, 0]); s.rot["lomaB"] = [0, 0, round(.018 * math.sin(y * 6) + tm * .2 - .15 * w, 4)]
    s.offs["lomaC"] = r3([.12 * h / 13 + 3.6 * w, h - .8 * h / 13 - 4.6 * w * w, 0]); s.rot["lomaC"] = [0, 0, round(-.06 * h / 13 - .60 * w - tm * .3, 4)]
    # cañones por el cielo
    for n, x, vx, vy, k in (("canT0", 22.6, -2.3, 19.5, 5.2), ("canT1", 32.6, 2.1, 21.5, -4.6)): z = max(0, y - .04); s.offs[n] = r3([vx * z, vy * z - 4.6 * z * z, 2.2 * z]); s.rot[n] = [round(1.2 * z, 3), round(.6 * z, 3), round(k * z, 3)]
    # fuego y humo con forma: la bola del principio, la columna que empuja la loma y las lenguas por las grietas
    c = X0 + 27.9; g1 = bolas([c, -3.2, -1], 34, 300, y, 6.0, 10.5, 3.0, 2.1, .10); g2 = bolas([c, -3.0, -.6], 46, 340, y, 1.6 + h, 5.0, 2.1, 1.5, 1.15); s.bg += [dict(a, b=a["b"] + b["b"]) for a, b in zip(g1, g2)]
    if y > .25: s.bg += bolas([c - 3.1, 1.0 + h, .4], 9, 370, y - .25, 5.5, 1.3, .75, .9, .7) + bolas([c + 2.7, 1.0 + h, .4], 9, 380, y - .25, 5.5, 1.3, .75, .9, .7)
    # tierra, tablas y barriles volando
    for j in range(90):
        a = -.15 + 3.44 * H(j, 14); v = 8 + 15 * H(j, 15); q = [c + 7 * (H(j, 16) - .5) + math.cos(a) * v * .62 * y, -1.5 + math.sin(a) * v * y - 5.4 * y * y, .8 + 5 * y * H(j, 17)]
        if q[1] > -4.8: s.ob.append(dict(k="tabla3" if j % 9 == 0 else "terronM" if j % 3 else "terronA", p=r3(q), s=round(1.4 if j % 9 == 0 else 3 + 11 * H(j, 7) ** 2, 1), r=[round(H(j) * 6 + 5 * y, 2), round(H(j, 2) * 6 + 3 * y, 2), round(4 * y, 2)]))
    # tierra que se desprende de la loma mientras sube
    for j in range(26):
        g = (y * 1.1 + H(j, 51)) % 1; x = 19 + 17.5 * H(j, 52)
        if y > .3: s.ob.append(dict(k="terronM", p=r3([X0 + x, -1.4 + h - 9 * g * g, .3]), s=round(1.5 + 4 * H(j, 53), 1), r=[j + 4 * g, j * 2, 0]))
    # onda: anillo y polvo que rueda por la hierba a los lados
    if y < .55: s.fx.append(dict(t="aro", p=[c, -1.5, 0], r=round(2 + 26 * eo(y / .55, 1.6), 2), w=round(22 * (1 - y / .55) + 4, 1), a=round(1 - y / .55, 2)))
    e = eo(y / 1.3, 1.8); s.bg.append(dict(t="masa", b=[[round(c + sg * (9.5 + 9 * e * (.55 + .45 * H(j, 61))), 3), round(.3 + 1.6 * H(j, 62) * (.4 + e), 3), .3, round((.6 + .9 * H(j, 63)) * hop(.12 + .85 * y / 1.7), 3)] for j in range(13) for sg in (-1, 1)], col="#d8c39c", som="#b59c70", ic="#8a7048", ink=.7)) if y < 1.65 else None
    if y < .30: s.fx.append(dict(t="tinte", col=f"rgba(255,248,222,{round(1 if y < .05 else max(0, 1 - (y - .05) / .2), 2)})", op="source-over"))
    s.fx.append(dict(t="conc", p=[c, -1 + h * .5, 0], sd=s.i // 2, r0=620, a=round(.55 * max(0, 1 - y / .8), 2))) if y < .8 else None
    sacude(s.fx, t, T_BOOM, 60, 74, s.i, 1.3)
    vuelo(t, s)
def vuelo(t, s):   # el general: agarrado al sillón mientras sube, colgado en el aire cazando el vino con la copa, y abajo
    g = pos_ge(t); w = t - T_AI; aire = w > 0; b = t * 5; cae = ss(T_CAE - .10, T_CAE + .02, t)
    if not aire:
        y = t - T_BOOM; j = math.sin(t * 40) * math.exp(-y * 1.5); L = F(190, -330 + 60 * math.sin(t * 17)); R = F(210, -400 + 60 * math.cos(t * 15)); d = dict(face="k_sorpresa", lean=6 * j, head=[0, -4, 6 * j]); ro = 0
    else:   # .35–1.05: el vino se sale en bolitas, las persigue y las recoge todas
        ro = 13 * math.sin(w * 2.7) * (1 - .4 * cae); ca = ss(.18, .34, w); m = lin(.30, 1.0, w); br = ss(1.02, 1.14, w); q = math.sin(w * 11)
        L = mezcla(F(230, -430), F(200, -120 + 30 * q), ca); R = mezcla(F(220, -430), F(150 + 130 * math.sin(m * 6), -420 + 70 * math.cos(m * 6), front=1), ca); R = mezcla(R, F(130, -500, front=1), br); L = mezcla(L, F(240, -470 - 30 * q), cae); R = mezcla(R, F(240, -470 + 30 * q), cae)
        d = dict(face="k_sorpresa" if w < .30 or cae > .4 else "k_contento" if w > 1.0 else "k_esfuerzo", lean=5 * math.sin(w * 6) * (1 - cae), head=[3 * math.sin(m * 6) * ca, -9 + 22 * hop((w - 1.16) / .3), 7 * math.sin(m * 6) * ca], look=[12 * math.sin(m * 6), -12 if cae < .3 and w < 1.1 else 14])
        d["legIK"] = dict(hip=[0, 0], L=[-60 - 60 * q, -90 - 70 * abs(q)], R=[60 - 60 * q, -90 - 70 * abs(q)], rotL=16, rotR=-16, kneeOut=.4)
        if .2 < w < 1.06:
            for j in range(4): z = lin(.2 + .03 * j, .86 + .05 * j, w); s.ob.append(dict(k="gota3", p=r3([g[0] + .62 + .30 * math.sin(m * 6) + .10 * (j - 1.5) * hop(z), g[1] + 1.52 + (.55 + .10 * j) * hop(z), g[2] + .25]), s=round(1.5 - .2 * j, 2))) if 0 < z < 1 else None
    s.ch.append(PH("ge", g, d.pop("face"), L, R, oR=dict(k="copa", s=.95, rr=round(8 * math.sin(b * .7), 1)), rot=round(ro, 2) if aire else None, noCast=True, noShadow=True, **d))
    if not aire: return
    s.hide += ["muebleL"]; a = math.radians(-ro); s.pos["libreS"] = r3([g[0] + .02 - .06 * math.sin(a), g[1] + .06, g[2] - .95]); s.rot["libreS"] = [0, 0, round(a, 3)]
    s.pos["libreT"] = r3([g[0] - 1.05 - .25 * w, g[1] + 1.9 - .5 * w + 5 * cae * max(0, t - T_CAE) * 6, g[2] + .3]); s.rot["libreT"] = [round(1.8 * w, 2), 0, round(-.8 + 2.1 * w, 2)]; s.pos["libreM"] = r3([g[0] + 1.15 + .35 * w, g[1] - .55 + .5 * w + 30 * max(0, t - T_CAE), g[2] - 1.3]); s.rot["libreM"] = [round(.5 + .9 * w, 2), 0, round(-.8 - 1.1 * w, 2)]
    v = 34 * max(0, t - T_CAE)      # escombros que flotan con él; al caer, él los adelanta
    for j in range(44):
        Y = (H(j, 22) - .5) * 9 - 1.5 * w * (H(j, 25) - .3) + v; Y = (Y + 4.5) % 9 - 4.5; z = g[2] - 2.6 + 3.6 * H(j, 23); x = (H(j, 21) - .5) * 8
        if abs(x) < 1.1 and z > g[2] - .6: x += 1.6 * (1 if x > 0 else -1)
        if g[1] + Y > .5 and t < T_LAND: s.ob.append(dict(k="tabla3" if j % 11 == 0 else "terronM" if j % 2 else "terronA", p=r3([g[0] + x, g[1] + 1 + Y, z]), s=round(.8 if j % 11 == 0 else 1.0 + 4.2 * H(j, 24) ** 2, 2), r=[round(H(j) * 6 + 2 * w, 2), round(H(j, 2) * 6 + 1.5 * w, 2), 0]))
    if cae and t < T_LAND: s.fx.append(dict(t="barrido", dx=0, dy=round(24 * lin(T_CAE, T_CAE + .25, t)))); s.fx.append(dict(t="conc", x=540, y=900, sd=s.i // 2, r0=560, a=.5))
def explota(t, s):   # frase 18, ya sobre las tumbas
    if t < T_LAND - .001: s.hide += ["colina93"] + (["d_nube"] if t < T_CAE + .2 else []); s.crater = 1; s.yo = 2; vuelo(t, s)
    else: final(t, s)
TP = []
def _tp():
    for k in range(18): r = k // 5; TP.append([-4.1 + (k % 5) * 2.05 + (r % 2) * .35, -2.9 - r * 2.35])
_tp()
def final(t, s):   # aterriza sentado, lee su nombre, y sale la mano
    s.yo = 2; s.relleno = 0; s.hide.append("colina93"); s.crater = 1; y = t - T_LAND; q = golpe(t, T_LAND, 5, 15); g0 = pos_ge(T_LAND); rb = .34 * hop((y - .07) / .30) + .08 * hop((y - .40) / .16); f = [g0[0], g0[1] - .12 * max(0, 1 - y / .07) + rb, g0[2]]
    s.pos["libreS"] = r3([g0[0] + .02, g0[1] + .05 - .18 * eo(y / .1) + rb, g0[2] - .95]); s.rot["libreS"] = [0, 0, round(.06 * eo(y / .1) + .05 * q, 3)]
    for j in range(10): u = y / 3.2; s.ob.append(dict(k="humo3", p=r3([-9 + 2.0 * j, 1 + 4 * H(j, 3) + 3 * min(1, u), CZ + 6 * (H(j, 4) - .5)]), s=round(5 + 4 * H(j, 5), 2), o=.8, spin=j))
    if y < 1.4: s.ob += terrones(t, T_LAND, [f[0], .1, f[2] + .4], [0, 3.2, .6], 24, 95, 1.0, 4.0); s.bg.append(dict(t="masa", b=polvareda([f[0], .02, f[2] + .3], min(y, .54), 22, .20, 97, 1.4), **POLVO)) if y < .54 else None
    s.ob += [z for j in range(8) for z in terrones(t, T_LAND - .3 + .22 * j, [-2 + 4 * H(j, 30), 4.6, -1 + 1.5 * H(j, 31)], [0, -1, 0], 4, 100 + j, 1.0, .8, vida=1.2)]
    sacude(s.fx, t, T_LAND, 44, 80, s.i, .7)
    # la taza cae y se queda en el suelo
    z = t - T_LAND - .35; s.pos["libreT"] = r3([-.46, max(.02, 3.0 - 10.7 * max(0, z) ** 2) + .16 * hop((z - .53) / .25), .98]) if z > 0 else [0, -60, 0]; s.rot["libreT"] = [round(max(0, 1 - z / .53) * 2, 2), 0, round(.12 * min(1, max(0, z) / .53), 2)]
    lee = ss(T_TUM, T_TUM + .25, t); nom = t > T_NOM; mano = lin(T_MANO, T_MANO + .22, t); a = t * 5; da = ss(T_DA, T_DA + .3, t); us = ss(T_UST - .05, T_UST + .12, t); tiembla = 5 * math.sin(t * 34) * nom
    face = "k_esfuerzo" if y < .22 else "k_sorpresa" if nom or t < T_TUM else "k_chulo"; ju = .16 * hop((t - T_MANO - .05) / .3)
    L = F(90 + 10 * math.sin(a), 160 - 260 * max(0, q)); R = mezcla(F(90 + 10 * math.cos(a), 160 - 260 * max(0, q)), F(170, -330 + 10 * math.sin(t * 30)), ss(T_NOM - .05, T_NOM + .1, t) * (1 - ss(T_DA + .1, T_DA + .4, t))); L = mezcla(L, F(150, -330 + 10 * math.sin(t * 31)), ss(T_NOM - .05, T_NOM + .1, t) * (1 - ss(T_DA + .1, T_DA + .4, t)))
    k = {}
    if us > .5: R = F(20, 60 + 8 * math.sin(t * 28), front=1); L = F(-40, 60, front=1); k["oR"] = dict(k="pala", s=.95, r=round(12 + 2 * math.sin(t * 28), 1))
    s.ch.append(PH("ge", [f[0], f[1] + ju, f[2]], face, L, R, lean=(-5 * ss(T_MANO, T_MANO + .1, t) + 4 * lee) + tiembla * .2, head=[4 * lee, 10 * max(0, q) - 4 * lee + 8 * us, 7 * lee + tiembla * .4 - 5 * us], look=[14 * lee, 8 * us + 6 * da], squash=.30 * max(0, 1 - y / .10) + .12 * hop((y - .36) / .12), noCast=True, **k))
    flare(s.fx, t, T_NOM, [.34, 1.02, -1.0], 120, .35, 7)
    if t > T_MANO and us <= .5:   # mano con la pala
        e = back(mano, 2.4); v = .03 * math.sin(t * 14); s.offs["manoF"] = [round(-.44 - .06 * da, 3), round(50 - 1.25 * (1 - e) + .02 * math.sin(t * 9), 3), .58]; s.rot["manoF"] = [0, 0, round(.22 * da + v + .10 * golpe(t, T_MANO + .1, 5, 18), 3)]
    if visto(t, T_MANO - .02, T_MANO + .9): s.ob += terrones(t, T_MANO, [-.44, .05, .40], [0, 3.0, .3], 18, 111, .9, 1.8)
    sacude(s.fx, t, T_MANO, 12, 16, s.i, .4)
    if t > T_ESTA - .22:   # y sale él, tan tranquilo
        u = back(lin(T_ESTA - .22, T_ESTA + .10, t), 1.5); b = t * 4; fe = [.22, -2.35 + 1.33 * u + .02 * math.sin(b), .10]; p = us > .5
        s.ch.append(PH("en", fe, "k_contento" if t > ult(18) + .15 else "k_chulo", F(120 - 60 * hop((t - T_CAVA) / .5), 40 - 380 * hop((t - T_CAVA) / .5), front=1), F(120, 40), lean=-4 + 3 * math.sin(b), head=[-3, -3 * math.sin(b * 2), -6 + 5 * math.sin(b)], look=[-12 * (1 - ss(ult(18), ult(18) + .15, t)), 0], talk=habla(t, T_ESTA, ult(18)), vt=round(10 * math.sin(t * 6), 1)))
        if t < T_ESTA + .7: s.ob += terrones(t, T_ESTA - .18, [.22, .05, .35], [0, 2.6, .4], 22, 121, .9, 2.0)
# ================= vida: lo que se mueve al fondo todo el rato =================
def petalos(x0, x1, y0, y1, z0, z1, t, n, sd, col, som, k=.022):
    b = []
    for j in range(n):
        u = (t * (.10 + .06 * H(j, sd)) + H(j, sd + 1)) % 1; b.append([round(x0 + (x1 - x0) * ((H(j, sd + 2) + u * .7) % 1), 3), round(y1 + (y0 - y1) * u + .10 * math.sin(t * 3 + j), 3), round(z0 + (z1 - z0) * H(j, sd + 3), 3), round(k * (.6 + .6 * abs(math.sin(t * 5 + j * 2))) * hop(u) ** .4, 4)])
    return dict(t="masa", b=b, col=col, som=som, ink=0)
def vida(t, s):
    if C1 <= t < C2:
        for j, (n, x, y, z) in enumerate((("1", -2.6, 5.6, -14),)): s.offs["d_cometa" + n] = r3([.7 * math.sin(t * 1.1 + j * 2), .45 * math.sin(t * 1.7 + j), 0]); s.rot["d_cometa" + n] = [0, 0, round(.22 * math.sin(t * 1.9 + j * 2), 3)]
        # bañistas: uno chapotea con el flotador y otro salta para pillar la pelota
        c = .9; q = (t / c) % 1; j2 = hop(q); s.ob.append(dict(k="pelota3", p=r3([X1 - 3.0 + (.9 * q if int(t / c) % 2 == 0 else .9 * (1 - q)), .95 + 1.0 * j2, -7.4]), r=[t * 5, 0, t * 4], s=1))
        for w, x, k_ in (("bn1", X1 - 3.3, 0), ("bn2", X1 - 1.9, 1)): g = hop(((t / c + .15) % 1) / .4) * ((int(t / c + .15) % 2) == k_); s.ch.append(PH(w, [x, .22 * g, -7.4], "k_contento", F(170, -330 - 60 * g), F(170, -330 - 60 * g), lean=5 * math.sin(t * 5 + k_ * 2), head=[0, 0, 6 * math.sin(t * 5 + k_)]))
        s.offs["d_playaM"] = r3([.5 * math.sin(t * .9), .02 * math.sin(t * 2), .35 * math.sin(t * 1.3)]); s.offs["mar"] = r3([0, .015 * math.sin(t * 2), .12 * math.sin(t * 1.3)]); return
    if T_BOOM <= t < T_SW: return
    if t >= C2 and t < T_BOOM:
        if t < T_TUN: s.bg.append(petalos(X0 - 1, X0 + 6, .1, 2.6, -2, .4, t, 4, 31, "#f6e6a0", "#d9b04a"))
        s.ob += [dict(k="terron", p=r3([X0 + x_carro(t) - 3 + 5 * H(j, 7), -2.8 - 2 * ((t * 1.3 + H(j, 8)) % 1) ** 2, -.4 - 1.2 * H(j, 9)]), r=[t * 4, j, 0], s=.30) for j in range(4)]; return   # tierrilla que cae del techo
    for j in range(2): s.offs['d_nube%d' % (j + 1)] = r3([(.35 + .12 * j) * (t - 20) * (-1) ** j, .3 * math.sin(t * .4 + j), 0])
    # molino, globo, ropa tendida
    s.rot["d_aspas"] = [0, 0, round(t * .9, 3)]; s.offs["d_globo"] = r3([.8 * math.sin(t * .5), .5 * math.sin(t * .8), 0]); s.rot["d_globo"] = [0, 0, round(.05 * math.sin(t * .7), 3)]
    for j, n in enumerate("AB"): s.rot["d_ropa" + n] = [round(.28 * math.sin(t * 2.6 + j) + .12 * math.sin(t * 5.3), 3), 0, 0]
    # aviones: cruzan el cielo echando humo
    for n, a, d, P, Q, k in (("1", T_RI, 3.8, [24, 15, -60], [-24, 18.5, -62], 2.0), ):
        if a <= t < a + d:
            u = (t - a) / d; p = [P[i] + (Q[i] - P[i]) * u for i in range(3)]; p[1] += .8 * math.sin(u * 7); dr_ = 1 if Q[0] > P[0] else -1; s.pos["d_avion" + n] = r3(p); s.rot["d_avion" + n] = [round(.25 * math.sin(u * 7), 3), 0 if dr_ > 0 else 3.1416, round(.12 * math.cos(u * 7) * dr_, 3)]; s.sc["d_avion" + n] = [k] * 3
            s.ob += [dict(k="humo3", p=r3([p[0] - dr_ * (2.6 + 1.1 * j) * k * .6, p[1] - .1, p[2]]), s=round(.7 + .22 * j, 2), o=round(.65 * (1 - j / 12), 2), spin=j) for j in range(12)]
    noche = animo(t) in ("noche93",) or (isinstance(animo(t), list) and animo(t)[1 if animo(t)[2] > .5 else 0] == "noche93")
    if noche:   # luciérnagas
        s.fx.append(dict(t="brasas", col="rgba(214,255,120,.75)", b=[[round(-4 + 8 * H(j, 41) + .5 * math.sin(t * .9 + j), 3), round(.35 + 1.7 * H(j, 42) + .25 * math.sin(t * 1.6 + j * 2), 3), round(-6 + 6.2 * H(j, 43), 3), round(.020 * max(0, math.sin(t * 2.2 + j * 1.7)), 4)] for j in range(8)]))
    elif False: s.bg.append(petalos(-4, 4, .1, 3.0, -4.5, .8, t, 26, 51, "#f7d7d0", "#e2867a")); s.bg.append(petalos(-3.5, 3.5, CH + .1, CH + 3.2, CZ + 1, CZ + 5, t, 12, 55, "#f3b4a8", "#d97a72"))
    # humo de la cocina y de las chimeneas
    if t < T_BOOM: s.ob += [dict(k="humo3", p=r3([-4.7 + .5 * u + .15 * math.sin(j + t), 2.2 + 2.6 * u, 7.2]), s=round(.35 + .9 * u, 2), o=round(.55 * (1 - u), 2), spin=j) for j in range(7) for u in [((j / 7) + t * .28) % 1]]
    # artilleros: cargan, se tapan los oídos; luego empujan los cañones y se acuestan
    if visto(t, T_COL + .05, T_RA + .85):
        for w, x, z, sg in (("a3", -1.42, 3.95, 1), ("a4", 1.62, 3.95, -1)):
            pr = min([a for a in T_TI if a > t] or [99]); ul = max([a for a in T_TI if a <= t] or [0]); ap = pr - t < .32 or t - ul < .25; b = math.sin(t * 9 + sg); g = hop((t - ul) / .3) if ul else 0
            s.ch.append(PH(w, [x, CH + .12 * g + BAJA(t, .22 if sg > 0 else .32), CZ + z], "k_esfuerzo" if ap else "k_contento", F(-95, -350, front=1) if ap else F(70, 20 + 40 * b, front=1), F(-95, -350, front=1) if ap else F(70, 20 + 40 * b, front=1), oR=None if ap else dict(k="obusM", s=.75, r=round(8 * b, 1)), lean=(-7 * sg if ap else 4 * b), head=[0, 6 if ap else 0, 5 * b], squash=.08 * g))
    if visto(t, T_RI + .385, T_UL + .55):
        u = ss(T_MAN, T_MAN + .6, t); q = ss(T_DOR, T_DOR + .3, t)
        for w, x, z, sg in (("a3", -1.42, 3.95, 1), ("a4", 1.55, 3.95, -1)):
            b = math.sin(t * 10 + sg); s.ch.append(PH(w, [x + sg * .28 * u, CH + .03 * abs(b), CZ + z - .5 * u], "k_contento" if q > .5 or t < T_MAN else "k_esfuerzo", mezcla(F(150, -200 + 90 * b), F(40, -330, front=1), q) if q > 0 else (F(150, -300 + 70 * b) if t < T_MAN else F(230 if sg < 0 else 60, -60)), mezcla(F(150, -200 - 90 * b), F(-120, -330, front=1), q) if q > 0 else (F(150, -300 - 70 * b) if t < T_MAN else F(230 if sg > 0 else 60, -60)), lean=sg * (10 * u * (1 - q)) + 9 * q * sg + 2 * b, head=[0, 0, 9 * q * sg + 3 * b]))
    # entierro: el llorón con la cebolla y el del pañuelo, detrás
    if visto(t, T_RA + .15, T_CU + .5):
        a = t * 8; u = ss(T_BU - .35, T_BU + .75, t); x = -.62 - 2.9 * u; an = 0 < u < 1; lg, br = anda(-x * 1.0, 1, 1.25)
        s.ch.append(PH("s5", [x, .02 * abs(br) * an, -1.55], "k_sorpresa" if t > T_MU else "k_esfuerzo", F(-70, -250 + 20 * math.sin(a), front=1), F(-60, -120, front=1), oR=dict(k="cebolla", s=.9), oL=dict(k="panuelo", s=.8, r=round(12 * math.sin(a), 1)), lean=4 * math.sin(a * .5) - 5 * an, head=[0, 6 * abs(math.sin(a)), 6 * math.sin(a * .5)], **(dict(legIK=lg) if an else {})))
# ================= fotograma =================
def animo(t):
    if t >= C2: return "alba"
    if t >= C1: return "playa"
    def m(a, b, t0, t1): return [a, b, round(ss(t0, t1, t), 4)]
    if t < T_COL + 1.0: return m("noche93", "manana", T_COL + .1, T_COL + .85)
    if t < T_MAN - .05:   # los días pasan volando mientras cuenta
        for a in T_N[1:]:
            if a - .42 < t < a + .10: return ["manana", "noche93", round(hop((t - a + .42) / .52) ** .8, 4)]
        return "manana"
    if t < T_AM: return m("manana", "noche93", T_MAN - .05, T_DOR + .2)
    return m("noche93", "alba", T_AM - .05, T_AM + .75)
def frame(i):
    t = i / FPS; s = S(); s.i = i; s.t = t; s.ch, s.fx, s.bg, s.ob, s.hide, s.offs, s.rot, s.sc, s.pos = [], [], [], [], [], {}, {}, {}, {}; s.tun = None; s.vela = None; s.flash = 0; s.fp = None; s.yo = 0; s.relleno = None; s.gorros = 0; s.crater = 0
    if C1 <= t < C2: playa(t, s); real = False
    elif C2 <= t < T_BOOM: tunel(t, s); real = False
    elif T_BOOM <= t < T_SW: boom(t, s); real = False
    else:
        real = True
        if t >= T_BOOM: explota(t, s)
        else: cerca(t, s); general(t, s); bombas(t, s); entierro(t, s); suya(t, s)
    vida(t, s)
    p, l, f = camara(t); h = s.hide + ["cama"]
    if real:
        for k in range(19):
            if k == 18 or t < NAC[k]: h.append(f"tumba{k:02d}")
            else:
                y = t - NAC[k] if k > 4 else t - T_N[0] if t > T_N[0] else 9; e = back(y / .32, 2.6) if k > 4 else 1 + .22 * max(0, golpe(y, 0, 6, 15)) if y < 1.5 else 1
                if abs(e - 1) > .004: s.sc[f"tumba{k:02d}"] = [round(max(.01, e), 3)] * 3
        if t < T_BOOM and T_CU < t < T_RI + .3:
            for a, ks in ((T_N[1], range(5, 12)), (T_N[2], range(12, 18))):
                for k in ks:
                    if visto(t, NAC[k], NAC[k] + .5): s.bg.append(dict(t="masa", b=polvareda([TP[k][0], .05, TP[k][1]], t - NAC[k], 9, .26, 130 + k, 1.2), **POLVO))
        h += ["cruzG"] if s.yo != 2 else []; h += ["cruzM"] if s.yo or t > T_AM or t > T_RI else []; h += ["cruzY"] if s.yo != 1 and not (T_RI < t < T_BOOM + 9 and s.yo != 2 and t < C1 and t > T_UL) else []
        if s.yo == 2: s.offs["cruzG"] = [.34, 50, -1.22]
        if s.relleno is None: h.append("relleno") if not t > T_BOOM else None
        else: s.offs["relleno"] = [0, round(s.relleno, 3), 0]
        if not s.gorros: h += ["gorroC", "mantaC"]
        if not s.crater: h.append("crater")
        if T_CU + .35 < t < T_BR + .1: h += ["sillonG", "sombrillaG", "mesaG", "taza", "d_mesita", "d_guir"]
        if T_CU + .35 < t < T_RI + .4: h += ["banderaG", "canon1", "canon0"]
        if t >= T_BOOM: h += ["sillonG", "mesaG", "taza", "d_mesita"]; h.append("monton")
        if t > T_AI: h.append("farol")
        if t > T_AM + .35: h.append("monton") if s.relleno is not None else None
        for w in ("ataudF", "tapaF"):
            if w in s.offs and w == "ataudF": pass
    else:
        h += ["mar", "playa", "cosasP", "montonP", "hoyoPl", "cruzP"] if t >= C2 else ["restoT", "loma", "mueble"]
    for t0, d in VIAJES:   # estela de velocidad en los viajes largos
        if visto(t, t0 + .1, t0 + d - .1): s.fx.append(dict(t="zoomb", k=round(.17 * hop((t - t0 - .1) / (d - .2)), 3), x=540, y=880))
    if visto(t, T_TUN + .15, T_ST - .05): s.fx.append(dict(t="zoomb", k=round(.09 * hop((t - T_TUN) / (T_ST - T_TUN)), 3), x=540, y=900))
    for c in (C1, C2):
        if visto(t, c, c + .13): s.fx.append(dict(t="barrido", dx=round(460 * (1 - (t - c) / .13))))
    o = dict(t=round(t, 3), mood=animo(t), p=r3(p), l=r3(l), fov=round(f, 3), chars=s.ch, fx=s.fx, bgfx=s.bg, obj3=s.ob, hide=h, offs={k: r3(v) for k, v in s.offs.items() if not any(k.startswith(z) for z in ())}, rot=s.rot, sc=s.sc, pos=s.pos)
    if s.tun: o["tun"] = [round(x, 2) for x in s.tun]
    if s.vela: o["vela"] = r3(s.vela)
    if s.flash: o["flash"] = round(s.flash, 1); o["fp"] = r3(s.fp)
    return o
# ================= inercia: ningún cambio de postura en un solo fotograma =================
CORTES = [C1, C2, T_SW]
UMB = [150] * 4 + [3.5] + [6] * 3 + [.14] * 3
def _vec(c): p = c["pose"]; return p["L"]["d"] + p["R"]["d"] + [c.get("lean", 0)] + list(c.get("head", [0, 0, 0])) + list(c["foot"])
def suaviza(Fs):
    E = {}; n = 0
    for i, s in enumerate(Fs):
        t = i / FPS; corte = any(t - 1 / FPS < c <= t + 1e-6 or abs(t - c) < .012 for c in CORTES); vivos = set()
        for c in s["chars"]:
            k = c.get("id"); vivos.add(k); v = _vec(c); e = E.get(k)
            if e is None or corte or e["who"] != c["who"]: E[k] = dict(who=c["who"], v=v, vel=[0] * 11, off=[(0, 0, 1)] * 11); continue
            sal = [0] * 11; U = UMB[:8] + ([9] * 3 if t > T_BOOM or k == "en" and t > C2 or t > T_MET - .1 and k == "en" else UMB[8:])
            for j in range(11):
                res = v[j] - (e["v"][j] + e["vel"][j])
                if abs(res) > U[j]: o0, a0, m0 = e["off"][j]; rest = o0 * (1 - ss(0, m0, a0 + 1)) if o0 else 0; e["off"][j] = (rest - res, 0, 6 if abs(res) > 2 * U[j] else 4); n += 1
                o, a, m = e["off"][j]; a += 1; sal[j] = v[j] + (o * (1 - ss(0, m, a)) if a < m and o else 0); e["off"][j] = (o, a, m) if a < m else (0, 0, 1)
                e["vel"][j] = max(-U[j], min(U[j], v[j] - e["v"][j])) * .6 if abs(res) <= U[j] else 0
            e["v"] = v
            if sal != v: p = c["pose"]; p["L"]["d"] = [round(sal[0], 1), round(sal[1], 1)]; p["R"]["d"] = [round(sal[2], 1), round(sal[3], 1)]; c["lean"] = round(sal[4], 2); c["head"] = [round(x, 2) for x in sal[5:8]]; c["foot"] = r3(sal[8:11])
        for k in list(E):
            if k not in vivos: del E[k]
    print("suavizados", n, file=sys.stderr); return Fs
def todos(): return suaviza([frame(i) for i in range(round(TOT * FPS))])
if __name__ == "__main__":
    m = sys.argv[1]
    if m == "frames": print(json.dumps(todos()))
    elif m == "words": print(json.dumps(WORDS, ensure_ascii=False))
    elif m == "plan": print("TOT", TOT, "cortes", C1, C2); [print(l + 1, round(a, 2), LINES[l][0][:50]) for l, a in enumerate(T0)]; print({k: (round(v, 2) if not isinstance(v, list) else [round(x, 2) for x in v]) for k, v in globals().items() if k.startswith("T_")})
    elif m == "key": T_ = todos(); print(json.dumps([dict(T_[round(float(x) * FPS)], name=f"t{float(x):05.2f}") for x in sys.argv[2].split(",")]))
