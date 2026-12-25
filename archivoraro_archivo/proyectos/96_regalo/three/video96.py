# video96.py — VÍDEO ENTERO del 96 «El regalo» (sin voz: tiempos provisionales; con voz, voz96.json).
# python3 video96.py frames|words|key "t1,t2"|plan     (frames y key pasan por actua96.js: miradas, inercia, golpes, codos y contacto de las manos)
import json, math, sys, os, re, random, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__))
FPS = 30; pi = math.pi
def ss(a, b, x): t = max(0, min(1, (x - a) / (b - a))) if b != a else float(x >= a); return t * t * (3 - 2 * t)
def lin(a, b, x): return max(0, min(1, (x - a) / (b - a)))
def eo(u, n=3): u = max(0, min(1, u)); return 1 - (1 - u) ** n
def ei(u, n=2): return max(0, min(1, u)) ** n
def mix(a, b, k): return [x + (y - x) * k for x, y in zip(a, b)] if isinstance(a, (list, tuple)) else a + (b - a) * k
def H(i, s=0): return random.Random(i * 7919 + s * 104729).random()
def N(x, s): return (math.sin(x + s * 1.7) + .6 * math.sin(x * 2.3 + s * 3.1) + .3 * math.sin(x * 4.1 + s * .7)) / 1.9
def back(u, k=1.9): u = max(0, min(1, u)) - 1; return u * u * ((k + 1) * u + k) + 1
def hop(u): return math.sin(pi * max(0, min(1, u)))
def golpe(t, t0, k=8, w=22): return math.exp(-(t - t0) * k) * math.sin((t - t0) * w) if t >= t0 else 0
r3 = lambda v: [round(x, 4) for x in v]
def keys(L, t, e=1):   # [(t, valor)…] → valor suave entre llaves
    if t <= L[0][0]: return L[0][1]
    for (a, x), (b, y) in zip(L, L[1:]):
        if t < b: return mix(x, y, ss(a, b, t) if e else lin(a, b, t))
    return L[-1][1]
def en(t, L):
    r = L[0][1]
    for a, v in L:
        if t >= a: r = v
    return r
def visto(t, a, b): return a <= t < b
# ================= guion =================
LINES = [
 ("Este soldado le regala una caja de balas… al francotirador que los está cazando.", 4.5),
 ("Su sargento lo agarra del casco: «¡Nos caza uno a uno… y tú le traes munición!»", 4.6),
 ("Él ni se inmuta: «Es que dispara muy poco.»", 2.7),
 ("Y se pone más raro. Se pasa la noche sacándoles brillo… y deja la caja en el camino, como si se le hubiera caído.", 6.5),
 ("El sargento ya le llama «el Rey Mago»: «¿Y a mí qué me has traído?»", 4.0),
 ("En lo alto de un árbol, el francotirador sube la caja con una cuerda… y no se lo cree. Cien balas de las suyas, gratis.", 6.9),
 ("El Rey Mago asoma un casco con un palo. ¡Pam! «Esa no era.»", 4.1),
 ("Asoma la cafetera. ¡Pam! «Esa tampoco.»", 3.0),
 ("El francotirador sonríe… y recarga.", 2.9),
 ("Verás: es como una caja de bombones. Todos parecen iguales… hasta que muerdes el que lleva picante.", 5.7),
 ("Y a una de esas cien balas… le cambió la pólvora por explosivo.", 3.9),
 ("El francotirador apunta al sargento… contiene la respiración… y aprieta el gatillo.", 5.3),
 ("¡BUM! El fusil se le abre como un plátano.", 3.5),
 ("Baja del árbol rama a rama… y aterriza a los pies del sargento, con la cara negra.", 5.2),
 ("El sargento lo mira: «Justo lo que había pedido.»", 3.2)]
GAP = .14; VEL = .945; PAUSA = {11: 1.35, 12: .1}      # silencio buscado: la bala dentro del cañón
def reparte(txt, t0, d, l):
    ws = txt.split(); peso = [len(re.sub(r"\W", "", w)) ** .75 + 1.1 + (2.6 if w[-1] in "….:»" or w.endswith("!»") or w == "¡BUM!" or w == "¡Pam!" else 1.2 if w[-1] in ",?" else 0) for w in ws]; k = d / sum(peso); out = []; t = t0
    for w, p in zip(ws, peso): out.append([round(t, 3), round(t + p * k * .92, 3), w, l]); t += p * k
    return out
WORDS = []; T0 = []; t = .12
AL = os.path.join(AQUI, "voz96.json")      # con la voz: [[ini, fin, palabra, línea]…]; hay que dejar en la voz el silencio de PAUSA antes de «¡BUM!»
if os.path.exists(AL):
    WORDS = json.load(open(AL)); T0 = [min(w[0] for w in WORDS if w[3] == l) for l in range(len(LINES))]
else:
    for l, (txt, d) in enumerate(LINES): T0.append(t); WORDS += reparte(txt, t, d * VEL, l); t += d * VEL + GAP + PAUSA.get(l, 0)
TOT = round((WORDS[-1][1] + 1.25) * FPS) / FPS
_n = lambda s: re.sub(r"[^a-záéíóúñ]", "", s.lower())
def tw(l, w, k=0, fin=False): L = [x for x in WORDS if x[3] == l and _n(x[2]) == _n(w)]; return L[k][1 if fin else 0]
def ult(l): return [x for x in WORDS if x[3] == l][-1][1]
def habla(t, a, b): return round((.24 + .5 * math.sin(t * 9.5) ** 2) * min(1, (t - a) / .10 + .15, (b + .10 - t) / .12), 2) if a <= t < b + .10 else 0
# ================= personajes =================
HH = dict(rm=1.28, sa=1.24, bu=1.06, la=1.44, fk=1.68, fq=1.68, ni=1.18, hn=1.04)
def P(x, y, front=0): d = dict(d=[round(x, 1), round(y, 1)], hand="fist"); d.update(dict(front=1) if front else {}); return d
def mz(a, b, u): return P(a["d"][0] + (b["d"][0] - a["d"][0]) * u, a["d"][1] + (b["d"][1] - a["d"][1]) * u, (b if u > .5 else a).get("front"))
CAE = P(-10, 390)
def PJ(who, foot, face, L=None, R=None, **k):   # toca = {L|R: [x,y,z,peso]} mano clavada en un punto del mundo; {de, h:[x,y], w} mano en la cabeza de otro
    d = dict(who=who, id=k.pop("id", who), foot=r3(foot), face=face, pose=dict(L=L or CAE, R=R or CAE)); d.update({a: b for a, b in k.items() if b is not None}); d.setdefault("zBias", .30)
    for q in ("lean", "squash", "rot"):
        if q in d: d[q] = round(d[q], 4)
    if "head" in d: d["head"] = [round(x, 2) for x in d["head"]]
    return d
def fusil(g, r, f=230, s=1.0, rec=0, **k): return dict(arma=dict(g=r3(g), r=round(r, 2), f=f, rec=round(rec, 1)), oL=dict(k="fusilF", s=s, r=round(r, 2)), **k)
def boca_fusil(foot, g, r, s, rec=0, Hh=1.68):   # punta del cañón en el mundo
    a = math.radians(r); u = .98 * s * 726 - rec; k = Hh / 1700; X = g[0] + u * math.cos(a) - 8 * math.sin(a); Y = g[1] + u * math.sin(a) + 8 * math.cos(a); return [foot[0] + (X - 595) * k, foot[1] + (2100 + 826 - Y) * k, foot[2] + .45]
STEP = 420
def anda(dist, amp=1.0, Hh=1.25):
    s_m = STEP * Hh / 2000; p = dist / (2 * s_m); o = {}
    for f, off in (("L", 0), ("R", .5)):
        u = (p + off) % 1
        if u < .5: x = STEP / 2 - STEP * u / .5; y = 0; rt = 0
        else: v = (u - .5) / .5; v = v * v * (3 - 2 * v); x = -STEP / 2 + STEP * v; y = -95 * math.sin(pi * v) * amp; rt = 18 * math.sin(pi * v)
        o[f] = [round(x * amp, 1), round(y, 1)]; o["rot" + f] = round(rt, 1)
    ph = 4 * pi * p
    return dict(hip=[round(10 * math.sin(2 * pi * p) * amp, 1), round(26 - 18 * (1 - math.cos(ph) ** 2) * amp, 1)], L=o["L"], R=o["R"], rotL=o["rotL"], rotR=o["rotR"], kneeOut=.35), math.sin(2 * pi * p)
# ================= efectos =================
def polvareda(c, x, n=14, r=.12, sd=50, v=1.0):
    k = max(0, 1 - x / .55); return [[round(c[0] + math.cos(j / n * 6.28 + H(j, sd)) * (.15 + .75 * v * eo(x / .5) * (.5 + H(j, sd + 1))), 3), round(c[1] + .05 + .35 * x * H(j, sd + 2), 3), round(c[2] + math.sin(j / n * 6.28) * .25, 3), round(r * 1.5 * (.5 + .8 * H(j, sd + 3)) * (.5 + x * 1.6) * k, 4)] for j in range(n)]
POLVO = dict(col="#cdb48a", som="#a98c62", ink=0, ic="#6b5a40")
def polvo(s, t, t0, c, n=14, r=.12, sd=50, v=1.0):
    if 0 <= t - t0 < .54: s.bg.append(dict(t="masa", b=polvareda(c, t - t0, n, r, sd, v), **POLVO))
SIN = {142: (1, 3, 4, 5, 6, 7, 8, 9, 10)}      # hojas del golpe final que pasaban por delante de los ojos de alguien
def salta(t, t0, Q, V, n, sd, k, s0=1.0, disp=1.0, suelo=0, vida=1.4, g=4.9, reposa=0):   # cosas que vuelan de verdad: salen de Q con velocidad V y caen
    o = []
    for j in range(n):
        y = t - t0
        if y < 0 or y > vida or j in SIN.get(sd, ()): continue
        v = [V[q] * (.75 + .5 * H(j, sd + q)) + (H(j, sd + 3 + q) - .5) * disp for q in range(3)]; p = [Q[q] + v[q] * y for q in range(3)]; p[1] -= g * y * y; w = y
        if p[1] < suelo:
            if not reposa: continue
            tf = (v[1] + math.sqrt(max(0, v[1] ** 2 + 4 * g * max(0, Q[1] - suelo)))) / (2 * g); w = tf; p = [Q[0] + v[0] * tf, suelo, Q[2] + v[2] * tf]
        o.append(dict(k=k, p=r3(p), r=[round(H(j, sd + 7) * 6 + w * 8, 2), round(H(j, sd + 8) * 6 + w * 6, 2), round(w * 5 * (H(j, sd + 9) - .5), 2)], s=round(s0 * (.7 + .6 * H(j, sd + 12)), 2)))
    return o
def vuela(t, t0, Q, V, k, s0, w=(7, 5, 4), g=4.9, suelo=0, vida=2.0):   # una sola cosa que sale volando
    y = t - t0
    if y < 0 or y > vida: return []
    p = [Q[q] + V[q] * y for q in range(3)]; p[1] -= g * y * y; f = 1
    if p[1] < suelo: p[1] = suelo; f = 0
    return [dict(k=k, p=r3(p), r=[round(w[0] * y * f, 2), round(w[1] * y * f, 2), round(w[2] * y * f, 2)], s=s0)]
def sacude(s, t0, dx, dy, d=.55):
    y = s.t - t0
    if 0 <= y < d: s.fx.append(dict(t="sacude", dx=round(dx * math.exp(-y * 8) * math.sin(s.i * 2.6), 1), dy=round(dy * math.exp(-y * 8) * math.sin(s.i * 3.7), 1), z=round(1.1 * math.exp(-y * 8) * max(abs(dx) / 540, abs(dy) / 960), 4)))
def flare(s, t0, Q, r=90, d=.25, l=5):
    y = s.t - t0
    if 0 <= y < d: s.fx.append(dict(t="flare", p=r3(Q), r=round(r * (1 - y / d), 1), rot=.4, l=l))
def disparo(s, t0, mz_, a, r=120, luz=6):   # fogonazo en la boca: núcleo, estrella, chispas, humo y luz
    y = s.t - t0
    if y < 0 or y > 1.1: return
    d = [math.cos(a), -math.sin(a), .25]
    flare(s, t0, mz_, r, .16, 7)
    if y < .12: s.flash = luz * (1 - y / .12); s.fp = [mz_[0], mz_[1] + .3, mz_[2] + .8]; s.ob += [dict(k="chispa3", p=r3([mz_[i] + d[i] * (.10 + .22 * j) * (1 + y * 6) for i in range(3)]), s=round((.55 - .09 * j) * (1 - y / .16) * r / 120, 2), o=.95, spin=j) for j in range(4)]
    s.ob += [dict(k="humo3", p=r3([mz_[0] + d[0] * (.12 + .5 * eo(y / .6)) * (.6 + .6 * H(j, 3)) + .10 * (H(j, 4) - .5), mz_[1] + d[1] * .3 * eo(y / .6) + .42 * y + .1 * (H(j, 5) - .5), mz_[2]]), s=round((.22 + .5 * y) * (.7 + .5 * H(j, 6)), 2), o=round(.75 * max(0, 1 - y / 1.1), 2), spin=j) for j in range(7)]
def trazo(s, t0, d, A, B, w=15):   # la bala: raya que corre de A a B
    y = (s.t - t0) / d
    if -.01 <= y < 1.6: q = min(1, y + .35); p = max(0, y - .45); s.fx.append(dict(t="traza96", p0=r3(mix(A, B, min(p, .98))), p1=r3(mix(A, B, q)), w=w, a=round(.95 * min(1, max(0, (1.6 - y) / .6)), 2)))
def chispazo(s, t0, Q, r=24):
    y = s.t - t0
    if 0 <= y < .13: s.fx.append(dict(t="chispa", p=r3(Q), r=round(r * (1 - .35 * y / .13), 1)))
# ================= sitios y momentos =================
PY = 10.0; X1, X2 = 200, 600; FUERA = [0, -80, 0]; TX, TZ = 1.4, -18
TODAS = ["hojasF", "hojasP", "hojasR1", "hojasR2", "hojasR3", "hojasR4"]
C1_ = [.44, 0, .72]
T_P1 = .36; T_AB = .98; T_ZO = tw(0, "al") - .22; T_P2 = tw(0, "que") + .02; T_CE = tw(0, "está") - .12; T_P3 = tw(0, "cazando.") - .10; T_VU = T_P3 + .02
T_SA = T0[1] - .42; T_AGA = tw(1, "agarra") - .08; T_NOS = tw(1, "«¡Nos"); T_UNO = tw(1, "uno…") + .05; T_TU = tw(1, "tú") - .05; T_MUN = tw(1, "munición!»") - .1
T_IN = T0[2] - .12; T_GOR = tw(2, "inmuta:") - .2; T_ES = tw(2, "«Es"); T_POC = tw(2, "poco.»") + .02
T_NO = T0[3] - .02; T_BRI = tw(3, "sacándoles") + .22; T_DEJ = tw(3, "deja") - .30; T_SOL = tw(3, "camino,") - .20; T_COM = tw(3, "como")
T_MO = T0[4] - .30; T_REY = tw(4, "«el") - .05; T_YAM = tw(4, "«¿Y"); T_PAL = tw(4, "traído?»") + .05
T_AR = T0[5] - .32; T_SU = T_AR + .72; T_CRE = tw(5, "no") - .02; T_CIEN = tw(5, "Cien") - .12; T_GRA = tw(5, "gratis.") - .1
TIR = [T_SU + k * (T_CRE - .28 - T_SU) / 5 for k in range(5)]
T_CA = T0[6] - .34; T_ASO = tw(6, "asoma") - .02; T_PAM = tw(6, "¡Pam!"); T_ESA = tw(6, "«Esa")
T_CAF = T0[7] - .02; T_PA2 = tw(7, "¡Pam!"); T_TAM = tw(7, "«Esa")
T_SO = T0[8] - .26; T_LAN = tw(8, "sonríe…", fin=True) - .30; T_REC = tw(8, "recarga.") + .04
C1 = T0[9] - .06; T_TOD = tw(9, "Todos") - .1; T_HAS = tw(9, "hasta") - .08; T_MU = tw(9, "muerdes") + .05; T_PIC = tw(9, "picante.") - .02
C2 = T0[10] - .06; T_LLA = C2 - .92; T_CAMB = tw(10, "cambió") - .15; T_EXP = tw(10, "explosivo.") - .10
T_AP = T0[11] - .42; T_APU = tw(11, "apunta") - .05; T_MI = tw(11, "al") + .02; T_CON = tw(11, "contiene") - .12; T_GAT = tw(11, "y") - .05; T_BO = tw(11, "gatillo.") + .12; T_TUB = T_BO + .34
T_BUM = T0[12]; T_SAL = T_BUM + .15; T_FUS = tw(12, "El") + .02; T_TIRA = [tw(12, "fusil") - .10 + k * (tw(12, "plátano.") + .12 - tw(12, "fusil") + .10) / 5 for k in range(5)]
T_BAJ = T0[13] - .30
_d = tw(13, "aterriza") + .15 - T_BAJ
T_R = [T_BAJ + .44, T_BAJ + .44 + .21 * (_d - .44), T_BAJ + .44 + .42 * (_d - .44), T_BAJ + .44 + .78 * (_d - .44)]; T_SUEL = T_R[2] + .16 * (_d - .44) + .06      # T_SUEL: se suelta el tirante
T_ATE = T_BAJ + _d; T_CAR = tw(13, "cara") - .1
T_MIR = T0[14] - .15; T_JUS = tw(14, "«Justo"); T_FIN = ult(14)
# ================= cámara =================
def V7(px, py, pz, lx, ly, lz, f): return [px, py, pz, lx, ly, lz, f]
def dr(a, b, t0, t1, e=1): return lambda t: mix(a, b, ss(t0, t1, t) if e else lin(t0, t1, t))
def rig(t): return .030 * N(t * 1.3, 1), .026 * N(t * 1.1, 5)
def ypos(v): d = [v[3 + i] - v[i] for i in range(3)]; h = math.hypot(d[0], d[2]); return math.atan2(d[0], -d[2]), math.atan2(d[1], h), math.hypot(h, d[1])
def cam_bala(t): b = bala_aire(t); u = ss(T_LAN - .1, T_LAN + .18, t) * (1 - ss(T_REC + .10, T_REC + .5, t)); v = [.35, 11.70, -10.1, 1.0, 11.38, -14.6, 41]; c = [b[0] * .5 + .30, b[1] * .55 + 5.35, -10.5, b[0] * .8 + .2, b[1] * .8 + 2.27, -14.4, 36]; return mix(v, c, u)
def cam_cae(t):
    q = t + .05; c = cuerpo(q)[0]; c0 = cuerpo(q - .16)[0]; m = mix(c0, c, .55); k = lin(T_BAJ, T_ATE, t); return V7(.35 + .50 * m[0], m[1] + .75 - .5 * k, m[2] + 6.2, .12 + .80 * m[0], m[1] - .20 - .1 * k, m[2] - 1.2, 57)
SUB = .42; HFK = 2.05      # trinchera: cuánto se sube la mirada y alto del francotirador allí (se veía diminuto y con la capucha cortada)
M_BOCA = [2.05, 11.09, -12.34]      # boca del fusil 3D recién disparado (bum: p, r y s del fusil)
def cam_atras(t):
    u = lin(T_BUM, T_SAL, t); k = 1 - ss(0, .55, u); return V7(X2 + 1.15 * k, 2.05 * k, -5.6 + 6.4 * u ** 1.5, X2, -.02 * k, -9.0, 44 + 14 * u)
cam_arbol = dr(V7(.75, 10.3, -4.2, 1.05, 11.2, -14.2, 58), V7(.70, 10.2, -2.9, 1.05, 11.3, -14.2, 62), T_BUM, T_FUS + .2)
def cam_sale(t):
    b = cam_arbol(t); u = 1 - (1 - lin(T_SAL - .02, T_SAL + .30, t)) ** 1.5
    if u >= 1: return b
    d1 = [b[i] - M_BOCA[i] for i in range(3)]; D_ = math.hypot(*d1); d0 = [.697, .02, .717]; w = ss(.35, 1, u); e = mix(d0, [x / D_ for x in d1], w); n = math.hypot(*e); d = .05 * (D_ / .05) ** u
    return [M_BOCA[i] + e[i] / n * d for i in range(3)] + mix(M_BOCA, b[3:6], ss(.45, 1, u)) + [58 + (b[6] - 58) * u]
PL = [
 (-9, .1, dr(V7(.12, 1.00, 4.45, .42, 2.30, -16, 59), V7(.10, .98, 4.25, .44, 2.15, -16, 59), 0, T_ZO)),
 (T_ZO, .34, dr(V7(.12, 1.0, 4.30, 1.02, 11.30, -14, 9.4), V7(.12, 1.0, 4.30, 1.02, 11.30, -14, 8.6), T_ZO, T_VU, 0)),
 (T_VU, .30, dr(V7(-.28, 1.05, 4.40, -.40, 2.50, -16, 54), V7(-.52, 1.15, 4.35, -.75, 2.0, -16, 53), T_VU, T_SA + .3)),
 (T_AGA - .42, .60, dr(V7(-.78, 1.28, 4.30, -.70, 1.22, -3, 48), V7(-.72, 1.24, 4.05, -.70, 1.18, -3, 47), T_AGA, T_IN)),
 (T_IN, .55, dr(V7(-.62, 1.25, 4.15, -.76, 1.26, -3, 49), V7(-.56, 1.22, 4.0, -.74, 1.28, -3, 48), T_IN, T_NO)),
 (T_NO, .78, dr(V7(2.50, 1.60, 4.62, 2.52, 1.17, 1.2, 46), V7(2.62, 1.45, 4.25, 2.62, 1.20, 1.2, 43), T_NO + .3, T_DEJ)),
 (T_DEJ, .75, dr(V7(.55, 1.55, 4.10, .50, .50, -1.6, 50), V7(.0, 1.35, 3.75, -.02, .50, -1.6, 48.5), T_DEJ + .4, T_MO)),
 (T_MO, .72, dr(V7(2.45, 1.42, 6.05, -2.4, 1.10, 3.80, 52), V7(2.20, 1.40, 5.90, -2.4, 1.12, 3.72, 52), T_MO + .4, T_AR)),
 (T_YAM - .25, .60, dr(V7(2.18, 1.20, 5.90, -2.4, 1.08, 3.66, 52.5), V7(2.12, 1.16, 5.85, -2.4, 1.10, 3.64, 51.5), T_YAM + .2, T_AR)),
 (T_AR, .95, dr(V7(-.62, 10.62, -8.1, -.10, 10.02, -14, 47.5), V7(-.45, 11.05, -8.5, -.06, 10.45, -14, 45), T_AR + .6, T_CRE)),
 (T_CRE - .05, .60, dr(V7(-.75, 11.45, -8.9, -.46, 11.25, -14, 43), V7(-.55, 11.65, -9.2, -.40, 11.40, -14, 43), T_CRE, T_CA)),
 (T_CA, .85, dr(V7(-2.10, .92, 5.3, -2.02, .95 + SUB, -2, 62.5), V7(-2.10, .94, 5.15, -2.02, .92 + SUB, -2, 62), T_CA + .5, T_ESA)),
 (T_ESA - .1, .55, dr(V7(-2.05, .90, 4.75, -2.02, .62, -2, 53), V7(-1.95, .92, 4.75, -1.95, .66, -2, 54), T_ESA, T_CAF + .3)),
 (T_CAF, .50, dr(V7(-1.75, .94, 5.2, -1.82, .95 + SUB, -2, 62.5), V7(-1.72, .96, 5.05, -1.80, .92 + SUB, -2, 62), T_CAF, T_SO)),
 (T_SO, .85, cam_bala),
 (C1, 0, dr(V7(X1 + .02, 1.68, 3.00, X1 + .06, 1.05, .20, 39), V7(X1 + .02, 1.54, 2.75, X1 + .07, 1.06, .20, 38), C1, T_TOD + .3)),
 (T_HAS - .55, .66, dr(V7(X1 + .34, 1.56, 3.20, X1 + .33, 1.10, -.5, 36), V7(X1 + .20, 1.58, 3.20, X1 + .20, 1.10, -.5, 37.5), T_HAS, C2)),
 (C2, 0, dr(V7(2.66, 1.44, 3.95, 2.56, 1.10, 1.9, 40), V7(2.60, 1.54, 4.05, 2.55, 1.16, 1.8, 41), C2, T_CAMB)),
 (T_CAMB - .15, .55, dr(V7(2.52, 1.72, 4.22, 2.54, 1.20, 1.4, 42), V7(2.60, 1.62, 3.90, 2.60, 1.22, 1.4, 41), T_CAMB, T_AP)),
 (T_AP, .95, dr(V7(.72, 11.78, -9.9, .82, 11.35, -14.4, 44), V7(.80, 11.80, -10.1, .80, 11.45, -14.4, 41), T_AP + .5, T_MI)),
 (T_MI, .24, "mira"),
 (T_CON, .26, dr(V7(.72, 11.95, -10.7, .52, 11.72, -14.2, 38), V7(.62, 11.95, -11.3, .52, 11.84, -14.2, 34), T_CON, T_GAT)),
 (T_GAT, .60, dr(V7(.66, 11.78, -11.9, .50, 11.62, -14.1, 33), V7(.74, 11.72, -12.2, .56, 11.58, -14.1, 30), T_GAT, T_BO)),
 (T_BO, .34, "boca"),
 (T_TUB, 0, dr(V7(X2, .0, 1.0, X2, 0, -9, 62), V7(X2, .02, -5.9, X2, 0, -10, 58), T_TUB, T_TUB + .62)),
 (T_TUB + .54, .48, dr(V7(X2 + 1.35, 2.35, -5.2, X2 + .02, -.05, -9.0, 50), V7(X2 + 1.15, 2.05, -5.6, X2 + .02, -.02, -9.0, 44), T_TUB + .7, T_BUM)),
 (T_BUM, 0, cam_atras),      # sale disparada hacia atrás por el cañón…
 (T_SAL, 0, cam_sale),       # …y por la boca del fusil, hasta ver el árbol entero
 (T_FUS, .60, dr(V7(.98, 11.50, -9.7, .98, 11.32, -14.4, 50), V7(1.02, 11.55, -10.3, .95, 11.30, -14.4, 48), T_FUS + .3, T_BAJ)),
 (T_BAJ, .42, cam_cae),
 (T_ATE - .16, .36, dr(V7(.12, 1.45, 4.95, .12, .36, -1.2, 48), V7(.10, 1.36, 4.55, .10, .30, -1.2, 47), T_ATE, T_MIR + .3)),
 (T_MIR, .69, dr(V7(-.04, 1.30, 4.75, -.07, .36, -1.2, 41), V7(-.13, 1.24, 4.35, -.15, .34, -1.2, 38), T_MIR + .4, T_FIN)),
]
MIRA_P = [.80, 11.80, -10.1]
def camara(t):
    v = None
    for t0, d, f in PL:
        if t < t0: break
        w = 1 if d == 0 or v is None else lin(t0, t0 + d, t); w = w * w * w * (w * (6 * w - 15) + 10)
        if f == "mira": b = MIRA_P + [sa_mira(t) + .12 * math.sin(t * 2.6), .98 + .06 * math.sin(t * 3.4), .55, mix(9.2, 8.3, ss(T_MI, T_CON, t))]
        elif f == "boca": m = BOCA; b = V7(m[0] + .20, m[1] + .06, m[2] + .95, m[0], m[1], m[2], 32)
        else: b = f(t)
        if v is not None and w < 1 and t0 in (T_MI, T_CON):   # latigazo de cámara: gira sobre sí misma, no atraviesa nada
            a0, p0, d0 = ypos(v); a1, p1, d1 = ypos(b); da = (a1 - a0 + pi) % (2 * pi) - pi; a = a0 + da * w; p = p0 + (p1 - p0) * w; dd = d0 + (d1 - d0) * w; q = mix(v[:3], b[:3], w); v = q + [q[0] + math.sin(a) * math.cos(p) * dd, q[1] + math.sin(p) * dd, q[2] - math.cos(a) * math.cos(p) * dd, mix(v[6], b[6], w if t0 == T_MI else ss(0, .5, w))]
        else:
            v = b if v is None or w >= 1 else mix(v, b, w)
            if 0 < w < 1 and d >= .8: v[1] += 2.6 * hop(w); v[4] += 1.4 * hop(w)
    a, b = rig(t); k = v[6] / 50; return [v[0] + a * k, v[1] + b * k, v[2]], [v[3] + a * .4 * k, v[4] + b * .4 * k, v[5]], v[6]
VIAJES = [(t0, d) for t0, d, _ in PL if d >= .7]
# ================= escenas =================
class S: pass
HO = lambda t: [i for i, a in ((4, T_P1 + .05), (1, T_P3 + .12)) if t >= a]      # hojas del sombrero que ya le han arrancado
def CAS(t): return 3 - (t >= T_POC + .04) - (t >= T_PAM + .05) - (t >= T_PA2 + .05)
FKB = [.75, PY, -14.0]
def fk_lejos(t, s, ve=1, Hh=None):   # el francotirador en su árbol, visto desde abajo: apunta, dispara y mueve el cerrojo
    f = FKB; G = [470, 1560]; r = 24; T = [a for a in (T_P1, T_P2, T_P3, T_UNO, T_POC, T_PAM, T_PA2)]; u = max([a for a in T if a <= t] or [-9]); y = t - u; rec = 95 * math.exp(-y * 9) * (y < .8); r -= 8 * math.exp(-y * 7) * (y < .8)
    ce = hop((y - .28) / .30); L = [G[0], G[1] + 26 * ce]
    if ve: s.ch.append(PJ("fk", f, "k_malvado", lean=2 - 6 * math.exp(-y * 8) * (y < 1), head=[0, 6 * ce - 14 * math.exp(-y * 9) * (y < 1), 3 * ce], fijo=1, H=Hh, **fusil(L, r + 5 * ce, 215, 1.0, rec)))
    for a in T:
        m = boca_fusil(f, G, 24, 1.0, 0, Hh or 1.68); disparo(s, a, m, math.radians(24), 95 if a in (T_P2,) else 70, 7)
    return boca_fusil(f, G, 24, 1.0, 0, Hh or 1.68)
def sa_mira(t): return -.45 + .42 * (t - T_MI)
def camino(t, s):   # frases 1–3
    if t > T_NO + .39: return
    m = fk_lejos(t, s); R1 = [-.34, 0, .80]; ho = HO(t)
    # la caja: la posa y la abre
    y = .40 * (1 - ei(lin(0, .30, t), 2)); s.pos["cajaB"] = [C1_[0], round(max(0, y) + .02 * hop((t - .30) / .14), 4), C1_[2]]; ab = back(lin(T_AB, T_AB + .26, t), 1.6); s.rot["cajaT"] = [round(1.50 - 1.80 * ab, 3), 0, 0]
    polvo(s, t, .30, [C1_[0], 0, C1_[2] + .25], 16, .11, 11, 1.1); flare(s, T_AB + .20, [C1_[0], .42, C1_[2] + .3], 130, .40, 7)
    # las balas del enemigo: 1 a la hoja, 2 desde arriba, 3 a otra hoja
    A = [.18, 1.50, 1.25]; B = [-.60, 1.62, 1.25]
    trazo(s, T_P1, .05, m, A); trazo(s, T_P3, .12, m, B)
    s.ob += vuela(t, T_P1 + .05, A, [.9, 1.7, .5], "hojaV", .30, (5, 3, 9), 2.6, .03, 1.7) + salta(t, T_P1 + .05, A, [.8, 1.0, .3], 5, 21, "hojaV", .11, 1.4, .02, 1.1, 2.8)
    s.ob += vuela(t, T_P3 + .12, B, [-1.0, 1.8, .5], "hojaV", .32, (5, 3, -9), 2.6, .03, 1.7) + salta(t, T_P3 + .12, B, [-.8, 1.0, .3], 5, 22, "hojaV", .11, 1.4, .02, 1.1, 2.8)
    chispazo(s, T_P1 + .05, A, 20); chispazo(s, T_P3 + .12, B, 20); sacude(s, T_P1 + .05, 9, 7, .3); sacude(s, T_P3 + .12, 12, 9, .35); polvo(s, t, T_P1 + .10, [-1.2, .02, 1.7], 8, .08, 12); sacude(s, T_P2, 16, 12, .35)
    # el Rey Mago
    ag = ss(T_AGA - .18, T_AGA + .08, t) * (1 - ss(T_IN - .12, T_IN + .02, t)); a = t * 11; z = math.sin(a) * ag; toca = {}
    if t < T_ZO + .5:   # agachado sobre la caja
        baja = 1 - ss(.38, .62, t); u = ss(T_AB - .22, T_AB - .02, t); lean = 15 - 5 * ss(.35, .6, t) + 4 * u - 4 * ss(T_AB + .3, T_AB + .5, t)
        c = s.pos["cajaB"]; L = [c[0] - .46, c[1] + .20, c[2] + .10]; R = [c[0] + .10, c[1] + .27 - .02, c[2] + .30]
        if t > T_AB - .22: R = mix([c[0] + .02, .31, c[2] + .28], [c[0] + .10, .82, c[2] - .10], ab if t > T_AB else 0)
        pa = lin(T_AB + .55, T_AB + 1.6, t)   # luego endereza una bala con mimo
        if pa > 0: R = mix(R, [c[0] - .06 + .02 * math.sin(t * 13), .47, c[2] + .10], ss(0, .25, pa)); lean += 3 * ss(0, .3, pa)
        s.ch.append(PJ("rm", R1, "k_serio", P(0, 300, 1), P(0, 300, 1), lean=lean, head=[6, 8 - 10 * hop((t - T_AB) / .5), 4 + 3 * math.sin(t * 2.2)], hoj=ho, toca=dict(L=L + [1], R=R + [1])))
    else:
        gor = ss(T_GOR - .1, T_GOR + .08, t) * (1 - ss(T_GOR + .42, T_GOR + .62, t)); en_ = hop((t - T_ES) / .85); hx = -16 * ag - 9 * z; pul = ss(T_ES + .75, T_ES + .95, t)
        L = mz(P(20, 350), P(170, 150), en_); R = mz(P(40, 330), P(190, 130), en_); R = mz(R, P(170, -210), pul)
        lim = hop((t - T_P3 - .35) / .8); L = mz(L, P(-120, 130 + 25 * math.sin(t * 16), 1), lim); R = mz(R, P(-120, 150 - 25 * math.sin(t * 16), 1), lim)      # se sacude las manos
        k = dict(toca=dict(R=dict(de="rm", h=[905, 610], w=round(gor, 3)))) if gor > .01 else {}
        s.ch.append(PJ("rm", [R1[0] - .03 * ag + .02 * z, 0, R1[2]], en(t, [(0, "k_serio"), (T_ES - .35, "k_orgullo"), (T_POC + .5, "k_serio")]), L, R, lean=-2 * ag - 3 * z + 3 * en_, head=[hx, 6 * ag + 5 * math.sin(a * .5) * ag - 8 * gor, -11 * ag - 6 * z + 7 * gor + 5 * en_], hoj=ho, squash=.03 * ag - .02 * en_, talk=habla(t, T_ES, ult(2)), **k))
    # el sargento: asoma del hoyo, salta y lo agarra del sombrero
    if t > T_SA - .35:
        b = [(T_SA - .35, -1.55), (T_SA, -.55), (T_SA + .12, -.72)]; x = keys([(T_SA, -1.95), (T_SA + .55, -1.24)], t); zz = keys([(T_SA + .05, 1.85), (T_SA + .50, .97)], t); u = lin(T_SA + .12, T_SA + .55, t); yy = keys(b, t) if t < T_SA + .12 else -.72 * (1 - ss(0, .8, u)) + .55 * hop(u)
        ha = habla(t, T_NOS, ult(1)); g = 1 if ha else 0; ag_ = hop((t - T_UNO) / .42); mu = ss(T_TU - .2, T_TU + .12, t) * (1 - ss(T_IN + .05, T_IN + .3, t)); so = t > T_POC + .02; q = math.sin(t * 8.5) ** 2 * g
        L = P(150 + 40 * q, -160 - 150 * q) if g else P(120, 60); R = P(130, -60)
        if u <= 0: L = P(210, -260); R = P(210, -240)
        if so: L = P(225, -330); R = P(215, -300)
        L = mz(L, P(-90, 60, 1), ag_ * .9); toca = {}
        if ag > .01 or mu > .01: toca["R"] = dict(m=[dict(de="rm", h=[214, 588], w=round(ag, 3)), [-.86, .84 + .05 * math.sin(t * 13), 1.1, round(mu, 3)]])
        s.ch.append(PJ("sa", [x - .05 * z, yy, zz], en(t, [(0, "k_rabia"), (T_IN + .45, "k_sorpresa"), (T_POC + .75, "k_miedo")]), L, R, lean=(1 * ag + 3 * z) + 6 * mu - 9 * hop((t - T_POC) / .5), head=[6 * ag, 10 * q + 34 * ag_, 4 * z + 4 * q], squash=.10 * ag_ + .14 * hop((t - T_SA - .52) / .2) - .05 * hop(u), talk=ha, cas=CAS(t), toca=toca or None))
        polvo(s, t, T_SA + .55, [-.98, .02, 1.0], 14, .10, 13); trazo(s, T_UNO, .06, m, [-1.75, .55, 1.0]); chispazo(s, T_UNO + .06, [-1.70, .62, 1.05], 20)
        s.ob += salta(t, T_UNO + .06, [-1.7, .7, 1.05], [-.2, 2.2, .8], 12, 23, "terron", 1.0, 1.6, 0, 1.0)
        K = [-1.00, 1.42, 1.40]; trazo(s, T_POC, .05, m, K); chispazo(s, T_POC + .04, K, 20); s.ob += vuela(t, T_POC + .04, K, [.5, 2.5, .7], "carta3", .95, (6, 9, 3), 3.2, .05, 1.8); sacude(s, T_POC + .04, 12, 10, .35)
def noche(t, s):   # frase 4: sacándoles brillo · la deja en el camino
    if visto(t, T_NO + .39, T_DEJ):
        RN = [2.50, 0, 1.45]; y = t - T_BRI; a = t * 9; sube = ss(T_BRI - .05, T_BRI + .22, t); bes = ss(T_BRI + .42, T_BRI + .55, t) * (1 - ss(T_BRI + .68, T_BRI + .8, t)); de = ss(T_BRI + .8, T_BRI + 1.05, t); vh = hop((t - T_NO - .62) / .5)
        B = mix([2.72, 1.05, 1.75], [2.86, 1.52, 1.75], sube); B = mix(B, [2.62, 1.12, 1.75], bes); B = mix(B, [2.98, 1.16, 1.75], de)
        T = [B[0] - .10 + .055 * math.cos(a) , B[1] + .02 + .085 * math.sin(a), 1.75]; T = mix(T, [2.30, 1.02, 1.75], ss(T_BRI - .1, T_BRI + .12, t))
        fro = 1 - ss(T_BRI - .1, T_BRI + .05, t)
        s.ch.append(PJ("rm", RN, en(t, [(0, "k_orgullo"), (T_BRI - .1, "k_contento")]), P(-40, 100, 1), P(0, 100, 1), oL=dict(k="trapo", s=.72, r=round(16 * math.sin(a), 1)), oR=dict(k="balaM", s=.95, br=int(sube > .6 and bes < .3 and de < .3), r=round(12 - 20 * sube + 14 * bes + 8 * math.sin(a) * fro, 1)), lean=3 + 3 * math.sin(a * .5) * fro - 5 * sube + 6 * bes, head=[4 * math.sin(a * .5) * fro + 8 * sube, 8 * fro - 8 * sube + 10 * bes, 6 * math.sin(a * .5) * fro + 8 * sube - 6 * bes], hoj=HO(t), toca=dict(L=T + [1], R=B + [1])))
        flare(s, T_BRI + .16, [B[0] + .02, B[1] + .20, 1.9], 105, .40, 7)
        s.pos["cajaB"] = [3.12, .74, 2.0]; s.sc["cajaB"] = [.72] * 3; s.hide.append("cajaT")
        for j in range(3): flare(s, T_NO + .95 + j * .33, [2.98 + .12 * j, 1.16, 2.1], 46, .28, 5)
    if visto(t, T_DEJ, T_MO + .50):   # sale del banco con la caja, cruza el camino y «se le cae»
        KX = [(T_DEJ, [2.50, 1.45]), (T_DEJ + .12, [2.42, 1.45]), (T_DEJ + .62, [1.02, 1.32]), (T_SOL, [.62, -.10]), (T_SOL + .42, [-.12, -.50]), (T_SOL + .85, [-.16, -.52]), (T_SOL + 1.15, [-.10, -.52]), (T_SOL + 1.45, [-.12, -.52]), (T_MO + .42, [-2.0, -.75])]
        q = t - T_SOL; x, zf = keys(KX, t); x2, z2 = keys(KX, t + .04); v = math.hypot(x2 - x, z2 - zf) / .04; mu = v > .25
        lg, br = anda(-x - .8 * zf, 1, 1.28); f = [x, .02 * br * br * mu, zf]; CB = [.42, 0, -.12]
        emp = hop((t - T_SOL - .85) / .40); mira = ss(T_SOL + .50, T_SOL + .75, t) * (1 - ss(T_SOL + 1.30, T_SOL + 1.5, t)); sil = t > T_SOL + 1.45
        if q < 0: co = ss(T_DEJ, T_DEJ + .16, t); c = mix([3.0, .78, 1.9], [x + .06, .36 + .50 * (1 - ss(T_DEJ + .30, T_DEJ + .62, t)) + .03 * br, zf + .32], co); s.sc["cajaB"] = [round(.72 + .28 * ss(T_DEJ, T_DEJ + .5, t), 3)] * 3; toca = dict(L=[c[0] - .44, c[1] + .20, c[2] + .05, 1], R=[c[0] + .44, c[1] + .20, c[2] + .05, 1])
        else: u = lin(0, .26, q); c = [mix(.68, CB[0], eo(u)), .36 * (1 - u * u) + .07 * hop((q - .26) / .16), mix(.22, CB[2], u)]; toca = None; c[0] += .05 * ss(T_SOL + 1.0, T_SOL + 1.12, t)
        s.pos["cajaB"] = r3(c); s.rot["cajaB"] = [0, round(-.35 * ss(0, .26, q) + .30 * ss(T_SOL + 1.0, T_SOL + 1.12, t), 3), round(.10 * hop(q / .26) + .05 * golpe(t, T_SOL + .26, 9, 20), 3)]; s.rot["cajaT"] = [-.30 + .25 * golpe(t, T_SOL + .26, 7, 18), 0, 0]; s.sc["cajaT"] = [1, round(max(.03, ss(T_DEJ, T_DEJ + .24, t)), 3), 1]
        polvo(s, t, T_SOL + .26, [CB[0], .02, CB[2] + .3], 18, .13, 14, 1.2); sacude(s, T_SOL + .26, 8, 11, .3); s.ob += salta(t, T_SOL + .26, [CB[0], .38, CB[2] + .1], [.1, 1.6, .9], 6, 25, "bala3", .75, 1.3, .03, 4, 4.9, 1)
        k = dict(legIK=lg) if mu else dict(legIK=dict(hip=[0, 18], L=[-60, 0], R=[round(60 + 190 * emp), round(-60 * emp)], rotL=0, rotR=0, kneeOut=.3)) if emp > .02 else {}
        L = P(90, 250) if not sil else P(-70, 330); R = P(110, 240) if not sil else P(-70, 330); L = mz(L, P(-20, 380), mira)
        s.ch.append(PJ("rm", f, en(t, [(0, "k_serio"), (T_SOL + 1.35, "k_orgullo")]), L, R, lean=(-4 if mu else 0) + 6 * emp - 7 * (q < 0), head=[-4 + 12 * mira, 5 * br * br * mu - 6 * sil, -4 + 8 * mira + 4 * math.sin(t * 7) * sil], hoj=HO(t), toca=toca, **k))
def mote(t, s):   # frase 5
    if not visto(t, T_MO + .22, T_AR + .45): return
    pasL = ss(T_YAM - .35, T_YAM + .05, t); sal = hop((t - T_YAM - .62) / .26); SM = [-1.02 + .10 * pasL, .10 * hop((t - T_YAM + .35) / .4) + .07 * sal, 5.08]; RM_ = [-.44, 0, 4.12]; rev = hop((t - T_REY) / .95); pi_ = ss(T_YAM - .28, T_YAM + .06, t); pa = ss(T_PAL - .34, T_PAL, t); pm = math.sin((t - T_PAL) * 16) ** 2 * (t > T_PAL) * (1 - ss(T_PAL + .45, T_PAL + .6, t)); a = t * 9
    s.ch.append(PJ("la", [-2.31, 0, 3.70], "k_carcajada", P(-150, 220 + 14 * math.sin(a) ** 2, 1), P(190, 120 - 260 * hop((t - T_REY - .3) / .8)), lean=-6 + 6 * math.sin(a) ** 2, head=[0, 14 * math.sin(a) ** 2, 8 * math.sin(t * 2.4)]))
    ris = ss(T_REY + .4, T_REY + .8, t); do = math.sin((t - T_REY) * 4.2) ** 2 * ris; toq = [T_YAM + .02 + k * (T_PAL - .15 - T_YAM) / 3 for k in range(3)]; tq = max(hop((t - q) / .26) for q in toq)      # tres toques en el pecho: «¿y a mí… qué me… has traído?»
    s.ch.append(PJ("bu", [-1.80, .10 * hop(((t - T_REY) * 1.337) % 1) * ris, 4.18], "k_carcajada", P(-120, 190 + 20 * math.sin(a + 1) ** 2, 1), mz(P(-140, 200, 1), P(-60, 330, 1), do), lean=5 + 24 * do, head=[8 * do, 14 * math.sin(a + 1) ** 2 + 16 * do, 9 * do + 7 * math.sin(t * 2.9 + 1)], squash=.08 * do))
    s.ch.append(PJ("rm", RM_, en(t, [(0, "k_orgullo"), (T_REY + .5, "k_serio"), (T_PAL + .15, "k_guino")]), P(40, 330), P(70, 250), lean=2 - 5 * pa + 7 * tq, head=[-6 * tq, -4 * rev + 6 * tq, 5 * rev + 6 * pa + 7 * tq], hoj=HO(t), toca=dict(L=dict(de="sa", h=[770, round(292 - 40 * (1 - pm))], w=round(pa, 3)))) )
    s.ch.append(PJ("sa", SM, "k_malvado", mz(P(80, 60), P(240, -120), rev), mz(mz(P(120, 20), P(120, 120, 1), rev), P(215 + 25 * sal, -10 + 40 * math.sin(t * 9) - 60 * sal, 1), pi_), lean=20 * rev + 4 * pi_ + 6 * tq, head=[0, 30 * rev - 5 * pi_ + 9 * pm - 14 * tq, 7 * rev - 7 * pi_ + 5 * tq], squash=.07 * rev + .05 * pm, talk=habla(t, T_YAM, ult(4)), cas=CAS(t), toca=dict(R=dict(de="rm", h=[round(330 + 170 * tq), 1330], w=round(pi_ * (1 - pa), 3)))))
def caja_sube(t):
    y = 7.72
    for a in TIR: y += .46 * ss(a, a + .30, t)
    return y
def arbol(t, s):   # frase 6: sube la caja a tirones y la abraza
    if not visto(t, T_AR + .25, T_CA + .50): return
    F = [-.42, PY, -14.0]; ti = max([hop((t - a) / .34) for a in TIR]); k5 = sum(ss(a, a + .30, t) for a in TIR); ab = ss(T_CRE - .02, T_CRE + .30, t); ju = hop((t - T_CIEN) / .34) + hop((t - T_CIEN - .42) / .34) * .8 + .7 * hop((t - T_GRA - .1) / .34); tir_ = ss(T_GRA - .34, T_GRA, t); F[1] += .13 * ju
    c = mix([.42, caja_sube(t), -13.25], [F[0], PY + .98 + .13 * ju + .03 * math.sin(t * 8) * ab, -13.42], ab); c[1] += .35 * hop(lin(0, 1, ab)); bal = .06 * math.sin(t * 5.5) * (1 - ab); c[0] += bal
    s.pos["cajaB"] = r3(c); s.rot["cajaB"] = [0, round(.25 * math.sin(t * 2.3) * (1 - ab), 3), round(-bal * .9 + .05 * math.sin(t * 9) * ab, 3)]; s.rot["cajaT"] = [round(-.30 - 1.9 * ab, 3), 0, 0]
    if ab < .999:
        # manos por turnos: la que tira va de abajo arriba, la otra baja a por más cuerda
        def mano_(n):
            v = float(n)
            for j, a in enumerate(TIR): v += (1 if (j + n) % 2 == 0 else -1) * ss(a, a + .32, t)
            return [F[0] + .60 - .16 * v, 10.72 + .92 * v, -13.62]
        al = [mano_(0), mano_(1)]; al.sort(key=lambda q: q[1]) if 0 else None; hi = 1 if al[1][1] >= al[0][1] else 0
        if ab < .35: s.fx.append(dict(t="cuerda", w=9, col="#d8c394", pts=[r3([F[0] - .45, PY + .06, -13.75]), r3([F[0] + .10, PY + .60, -13.72]), r3(al[hi]), r3(al[1 - hi]), r3([c[0], c[1] + .95, c[2]])])); s.fx.append(dict(t="cuerda", w=8, col="#d8c394", pts=[r3([c[0] - .46, c[1] + .24, c[2]]), r3([c[0], c[1] + .95, c[2]]), r3([c[0] + .46, c[1] + .24, c[2]])]))
    else: al = None
    if True:
        L, R = [c[0] - .50, c[1] + .18, c[2] + .2], [c[0] + .50, c[1] + .18, c[2] + .2]; R = mix(R, [c[0] + .30, c[1] + 1.15, c[2]], tir_); L, R = (mix(al[0], L, ab), mix(al[1], R, ab)) if al else (L, R); toca = dict(L=L + [1], R=R + [1])
    face = en(t, [(0, "k_esfuerzo"), (T_CRE - .15, "k_sorpresa"), (T_CRE + .85, "k_contento"), (T_CIEN + .3, "k_carcajada")])
    s.ch.append(PJ("fk", F, face, P(-60, 120, 1), P(-60, 60, 1), lean=(1 - ab) * (6 - 20 * ti) + ab * 4 * math.sin(t * 5), head=[(1 - ab) * -10 * ti, 16 * ti * (1 - ab) + 8 * ab - 12 * tir_, (1 - ab) * -7 * ti + ab * (9 * math.sin(t * 5))], squash=.12 * ti * (1 - ab) - .03 * ju, toca=toca))
    for a in TIR: polvo(s, t, a + .05, [F[0], PY + .02, -13.7], 7, .06, 15)
    s.ob += salta(t, T_GRA - .02, [F[0] + .1, c[1] + .5, -13.3], [0, 4.4, .25], 16, 27, "bala3", 1.0, 2.4, PY + .03, 1.6, 4.9, 1)
    flare(s, T_CRE + .30, [F[0], c[1] + .42, -13.0], 130, .4, 7); flare(s, T_CIEN + .05, [F[0] + .3, c[1] + .45, -13.0], 80, .3, 5); flare(s, T_CIEN + .35, [F[0] - .25, c[1] + .45, -13.0], 80, .3, 5)
HP = -.46
def trinchera(t, s):   # frases 7 y 8: asoma cosas y el otro se las agujerea
    if not visto(t, T_CA + .25, T_SO + .50): return
    m = fk_lejos(t, s, T_CA + .5 < t < T_SO + .3, HFK); R6 = [-2.20, HP, 1.80]; S6 = [-1.42, HP, 1.86]; s.pos["cajaB"] = FUERA
    su = back(lin(T_ASO, T_ASO + .30, t), 1.4); ba = ss(T_ESA - .30, T_ESA - .02, t); fu = ss(T_CAF - .02, T_CAF + .16, t); y1 = t - T_PAM; g1 = golpe(t, T_PAM + .04, 4.5, 17)
    br1 = [hop((t - T_ASO - q) / .26) for q in (.42, .80, 1.18, 1.46)]; br2 = [hop((t - T_CAF - q) / .24) for q in (.45, .80, 1.08)]; dx1 = .11 * (br1[1] - br1[0] + br1[3]); dx2 = .09 * (br2[1] - br2[0])
    KL = mix([-2.62, .10, 1.95], [-2.72 + dx1, 1.12 + .09 * sum(br1), 1.95], su); KL = mix(KL, [-2.76, .52, 1.95], ba); KL = mix(KL, [-2.68, -.35, 1.95], fu)
    cu = back(lin(T_CAF + .02, T_CAF + .32, t), 1.4) * (1 - 0); g2 = golpe(t, T_PA2 + .04, 4.5, 17); KR = mix([-1.75, .10, 1.95], [-1.74 + dx2, 1.36 + .08 * sum(br2), 1.95], cu); KR = mix(KR, [-1.62, 1.20, 1.95], ss(T_TAM - .25, T_TAM, t))
    kk = {}
    if fu < .95: kk["oL"] = dict(k="cascoP", s=.95, h=int(t >= T_PAM + .05), rc=round(-6 - 55 * g1 * (t >= T_PAM) + 150 * dx1 * (y1 < 0), 1), r=round(-14 * g1 + 14 * ba, 1))
    if cu > .02: kk["oR"] = dict(k="cafetera", s=.92, h=int(t >= T_PA2 + .05), r=round(-6 - 26 * g2 + 130 * dx2, 1))
    ta = habla(t, T_ESA, ult(6)) or habla(t, T_TAM, ult(7)); ag = hop((t - T_ESA) / .9)
    s.ch.append(PJ("rm", R6, en(t, [(0, "k_serio"), (T_ESA - .35, "k_preocupado"), (T_CAF - .05, "k_serio"), (T_TAM - .30, "k_orgullo")]), P(60, 200, 1), P(30, 330), lean=-4 * su * (1 - fu) + 4 * cu + 2 * ba, head=[-6 * ba * (1 - fu) + 5 * cu, -6 * su * (1 - ba) + 3 * ag, -7 * ba * (1 - fu) + 6 * cu + 3 * ag], talk=ta, hoj=HO(t), toca=dict(L=KL + [1], R=KR + [round(cu, 3)]), **kk))
    ag1 = max(hop((t - T_PAM - .03) / .75), hop((t - T_PA2 - .03) / .8)); mi = en(t, [(0, "k_preocupado"), (T_PAM + .15, "k_miedo"), (T_CAF + .3, "k_preocupado"), (T_PA2 + .15, "k_sorpresa")])
    s.ch.append(PJ("sa", [S6[0], HP - .17 * ag1, S6[2]], mi, mz(P(-120, 110, 1), P(235, -300), ag1), mz(P(-120, 90, 1), P(225, -320), ag1), lean=4 * math.sin(t * 2) + 7 * ag1, head=[0, 30 * ag1, -6 + 6 * math.sin(t * 1.7) + 8 * ag1], squash=.14 * ag1, cas=CAS(t)))
    # tiro 1: casco; tiro 2: cafetera. Cada uno rebota y le quita algo al sargento
    Q1 = [-2.70, 1.66, 2.0]; Q2 = [-1.88, 1.44, 2.0]; W1 = [-1.42, .95, 2.3]; W2 = [-1.62, .90, 2.3]
    for a, Q, W, k_, sd in ((T_PAM, Q1, W1, "cuch3", 31), (T_PA2, Q2, W2, None, 33)):
        trazo(s, a, .05, m, Q); chispazo(s, a + .05, Q, 22); trazo(s, a + .06, .05, Q, W, 10); chispazo(s, a + .09, W, 15); sacude(s, a + .04, 16, 13, .4); s.ob += salta(t, a + .05, Q, [.1, 1.8, .2], 9, sd, "chapa", .8, 2.2, 0, .8)
        s.ob += vuela(t, a + .09, W, [.7, 3.1, .5], "cuch3", 1.1, (3, 2, 9), 4.0, 0, 1.4) if k_ else [z for j in range(3) for z in vuela(t, a + .09, W, [-.6 + .6 * j, 2.4 + .3 * j, -.3], "hojaV", .24, (5, 3, 8 - 5 * j), 2.6, 0, 1.1)]
    if visto(t, T_PA2 + .05, T_SO + .5):   # café por los dos agujeros: le cae al casco del sargento
        y = t - T_PA2; s.fx.append(dict(t="agua", col="#7a4526", b=[[round(KR[0] - .04 + (.10 + .30 * H(j, 41)) * ph + .06 * (H(j, 42) - .5), 3), round(KR[1] + .05 + .25 * ph - 1.5 * ph * ph, 3), 2.0, round(.016 + .014 * H(j, 43), 3), .6, -2.4 * ph] for j in range(20) for ph in [((t * 2.1 + H(j, 44)) % 1) * .62] if ph < y]))
RF = [.95, PY, -14.3]
def bala_aire(t):   # la bala: mano → al aire con chulería → mano → recámara
    A = [1.42, 11.42, -14.0]; B = [1.30, 11.20, -14.0]; R = [.99, 11.06, -13.95]
    if t < T_LAN: return [A[0], A[1] - .14 * ss(T_LAN - .22, T_LAN - .06, t) + .14 * ss(T_LAN - .06, T_LAN, t), A[2]]
    u = lin(T_LAN, T_REC - .12, t)
    if u < 1: return [A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u + 1.05 * 4 * u * (1 - u), A[2]]
    return mix(B, R, ss(T_REC, T_REC + .22, t))
def recarga(t, s):   # frase 9
    if not visto(t, T_SO + .30, C1): return
    b = bala_aire(t); air = visto(t, T_LAN, T_REC - .12); den = t > T_REC + .24; ce = hop((t - T_REC - .30) / .26); mi = ss(T_LAN, T_LAN + .3, t) * (1 - ss(T_REC - .15, T_REC + .1, t)); fin = ss(T_REC + .52, T_REC + .7, t); a = t * 5
    R = [b[0], b[1], -13.6] if not air else mix([1.42, 11.42, -13.6], [1.30, 11.20, -13.6], lin(T_LAN, T_REC - .12, t)); R = mix(R, [1.10 + .16 * ce, 11.06, -14.0], ss(T_REC + .24, T_REC + .3, t))
    s.ch.append(PJ("fk", RF, en(t, [(0, "k_malvado"), (T_REC + .45, "k_guino")]), P(0, 0, 1), P(0, 0, 1), oL=dict(k="fusilF", s=.95, r=round(-16 + 3 * math.sin(a * .5) - 5 * ce + 8 * fin, 1)), lean=-3 + 2 * math.sin(a * .5) + 4 * ce, head=[3 * mi, -16 * mi + 8 * ce, 6 - 5 * mi + 3 * math.sin(a * .5)], squash=.03 * ce, toca=dict(L=[.72, 11.03, -14.0, 1], R=R + [1])))
    if not den: s.ob.append(dict(k="bala3", p=r3([b[0], b[1] + (.12 if not air else .12), -13.6]), r=[0, 0, round(-.17 - (t - T_LAN) / (T_REC - .12 - T_LAN) * 4 * pi if air else -.17 - 1.4 * ss(T_REC, T_REC + .15, t), 3)], s=round(1.35 - .5 * ss(T_REC, T_REC + .22, t), 3)))
    flare(s, T_LAN + .24, [b[0], b[1] + .2, -13.4], 80, .3, 7); flare(s, T_REC + .56, [1.05, 11.1, -13.6], 90, .25, 5); s.pos["cajaB"] = [1.95, PY, -14.15]
def casa(t, s):   # frase 10
    N9 = [X1 + .30, .32, -.40]; H9 = [X1 + .82, .34, -.55]; BX = [X1 - .16, .96, .71]; q = lin(C1 + .1, T_HAS - .1, t)
    # la mano duda sobre los bombones y coge el que pica
    if t < T_HAS: KT = [(C1 + .12, .16), (C1 + .55, .02), (C1 + 1.0, -.16), (C1 + 1.5, .12), (T_TOD, -.02), (T_TOD + .30, -.18), (T_TOD + .60, -.34), (T_HAS - .22, -.16), (T_HAS - .04, -.16)]; K = keys([(a_, X1 + v_) for a_, v_ in KT], t); hv = [K, 1.06 + .14 * max(hop((t - a0) / (a1 - a0)) for (a0, _), (a1, _) in zip(KT, KT[1:])) - .09 * ss(T_HAS - .2, T_HAS - .04, t), .71]
    else: BO = [X1 + .29, 1.17, -.1]; hv = mix(mix(BX, BO, ss(T_HAS + .02, T_MU - .02, t)), [X1 + .56, 1.10, -.1], ss(T_MU + .14, T_MU + .45, t)); hv[1] += .10 * hop(lin(T_HAS, T_MU, t))
    cg = t >= T_HAS - .03; mor = t >= T_MU + .02; y = t - T_LLA; ll = 0 <= y; w = lin(T_LLA, T_LLA + .12, t); a = t * 9; mas = math.sin((t - T_MU) * 15) ** 2 * visto(t, T_MU + .05, T_LLA - .05); re = ss(0, .12, y) if ll else 0
    s.hide += ["bombonX"] if cg else []
    s.ch.append(PJ("ni", [N9[0] - .05 * re + .012 * math.sin(t * 31) * re, N9[1] + .05 * hop(y / .25), N9[2]], en(t, [(0, "k_contento"), (T_LLA - .12, "k_sorpresa")]), mz(P(120, 150), P(215, -330 + 20 * math.sin(t * 12)), re), P(0, 200, 1), oR=dict(k="bombonM", s=.95, e=int(not mor)) if cg else None, lean=-3 + 6 * (t < T_HAS) - 6 * re, head=[-6 * (t < T_HAS), (12 + 8 * hop(((t - C1) * 2.2) % 1)) * (t < T_HAS) + 8 * mas - 12 * re, -4 * re + 4 * mas], squash=.04 * mas, toca=dict(R=hv + [1]), zBias=1.6 if t < T_HAS + .30 else .30, corte=.80 if t < T_HAS + .30 else None))
    s.ch.append(PJ("hn", [H9[0], H9[1] + .06 * hop((y - .15) / .3), H9[2]], en(t, [(0, "k_contento"), (T_LLA + .10, "k_carcajada")]), P(-60, 120 + 20 * math.sin(a) ** 2, 1), mz(P(60, 100), P(-90, 110, 1), re), lean=6 * re * math.sin(a) ** 2 + 3, head=[-6, 10 * math.sin(a) ** 2 * re, 6 * math.sin(t * 3)]))
    if ll and y < 9: s.fx.append(dict(t="llama96", who="ni", h=[595, 985], ang=round(pi - .34 + .05 * math.sin(t * 17), 3), L=round(430 * back(y / .16, 2.2), 1), w=round(105 * eo(y / .14), 1), u=round(t, 3))); s.flash = 2.2 + .5 * math.sin(t * 40); s.fp = [X1 - .1, 1.4, .5]
    s.ob += [dict(k="chispa3", p=r3([X1 + .1 - (.3 + 1.0 * H(j, 51)) * ph, 1.35 + .5 * ph * (H(j, 52) - .2), .1]), s=round(.12 * (1 - ph), 2), o=.9, spin=j) for j in range(10) for ph in [(t * 1.9 + H(j, 53)) % 1] if ll]; sacude(s, T_LLA, 14, 10, .4)
    s.ob += [dict(k="humo3", p=r3([X1 + .30 + .07 * sd, 1.98 + .5 * ph, -.45]), s=round(.14 + .3 * ph, 2), o=round(.7 * (1 - ph), 2), spin=sd) for sd in (-1, 0, 1) for ph in [(t * 1.2 + .3 * sd) % 1] if y > .1]
def explosivo(t, s):   # frase 11
    if not visto(t, C2, T_AP + .50): return
    R10 = [2.22, 0, 1.45]; B10 = [2.84, .74, 2.10]; ab = back(lin(T_CAMB, T_CAMB + .28, t), 1.3) * (1 - 0); cie = ss(T_AP + .05, T_AP + .3, t); lat = hop((t - T_EXP) / .32) + .8 * hop((t - T_EXP - .38) / .32) + .7 * hop((t - T_EXP - .76) / .32); de = 1 - ss(C2 + .15, C2 + .55, t); q = ab * (1 - cie)
    s.pos["cajaB"] = [2.02, .74, 2.02]; s.sc["cajaB"] = [.52] * 3; s.hide += ["cajaT", "balasBanco", "quinque"]; s.pos["balaG"] = B10; s.sc["balaG"] = [1.05] * 3; s.rot["balaG"] = [0, round(.6 * ss(T_CAMB - .4, T_CAMB, t), 3), 0]
    gp = [-.10 * q, .45 + .25 * q + .02 * math.sin(t * 5) * q, 0]; s.pos["balaGp"] = r3(gp); s.rot["balaGp"] = [0, round(-3 * ss(T_CAMB - .35, T_CAMB, t), 3), round(.26 * q, 3)]
    s.rojo = dict(p=[2.84, 1.45, 2.40], i=round((2.0 + 2.4 * lat) * q, 2)); s.vela = [2.2, 1.6, 2.9]; s.velaI = .9
    if q > .1: s.fx.append(dict(t="ascua96", p=[2.84, 1.27, 2.1], r=round(.22 + .30 * lat + .1 * q, 3), a=round(min(1, .55 * q + .35 * lat), 2)))
    s.ob += [dict(k="chispa3", p=r3([2.84 + .16 * (H(j, 61) - .5) * (1 + ph), 1.26 + .55 * ph, 2.12]), s=round(.05 * (1 - ph) + .02, 3), o=.9, spin=j) for j in range(9) for ph in [(t * .9 + H(j, 62)) % 1] if q > .5]
    tt = [C2 + .62, C2 + .90]; tp = max(hop((t - a_) / .20) for a_ in tt); s.rot["balaG"][2] = round(.10 * sum(golpe(t, a_ + .10, 9, 24) for a_ in tt), 3)      # da dos golpecitos a la bala con los nudillos
    mano = [B10[0] + 1.05 * gp[0] - .07 - .20 * (hop((t - C2 - .45) / .75)) + .16 * tp, B10[1] + 1.05 * (gp[1] + .14), 2.2]
    s.ch.append(PJ("rm", R10, en(t, [(0, "k_serio"), (T_CAMB + .1, "k_malvado")]), P(0, 100, 1), P(0, 0, 1), lean=4 + 4 * hop((t - T_EXP) / .7), head=[6 + 8 * hop((t - C2 - .45) / .8), 6 - 8 * hop((t - T_CAMB) / .5) + 8 * tp, 5 + 4 * lat * .5 + 6 * hop((t - C2 - .45) / .8)], hoj=HO(t), toca=dict(R=mano + [1], L=mix([2.0, 1.12, 1.8], [2.02, .98, 1.8], de) + [1])))
F11 = [.45, PY, -14.1]; G11 = [520, 1300]
def g_apunta(t): u = ss(T_AP + .55, T_APU + .28, t); return [mix(500, G11[0], u), mix(1470, G11[1], u)], mix(38, 15, u)
BOCA = boca_fusil(F11, G11, 15, 1.2)
def apunta(t, s):   # frase 12
    if visto(t, T_AP + .25, T_TUB) and not visto(t, T_MI + .12, T_CON + .12):
        g, r = g_apunta(t); hin = ss(T_CON + .1, T_CON + .75, t); s.ch.append(PJ("fk", F11, en(t, [(0, "k_malvado"), (T_CON - .3, "k_serio")]), lean=5 - 2 * hin, head=[14 * ss(T_APU, T_APU + .3, t), 12 * ss(T_APU, T_APU + .3, t) - 7 * hin, 6 * ss(T_APU, T_APU + .3, t)], squash=-.045 * hin, fijo=1, **fusil([g[0], g[1] - 8 * hin], r, 250 - 0, 1.2)))
        # una hoja que cae despacio por delante mientras aguanta el aire
        for j in range(5):
            u = lin(T_CON - .1 - .2 * j, T_BO + .8, t)
            if u > 0: s.ob.append(dict(k="hojaV", p=r3([-.25 + .42 * j + .16 * math.sin(u * 7 + j), 12.3 - 1.9 * u - .12 * j, -13.2 + .15 * j]), r=[round(.8 * math.sin(u * 6 + j), 2), round(u * 4 + j, 2), round(.9 * math.sin(u * 7 + j) + 1.2, 2)], s=.17))
    s.pos["cajaB"] = [1.80, PY, -14.7]
    if visto(t, T_MI + .06, T_CON + .20):   # dentro de la mira: el sargento, tan tranquilo, en mitad del camino
        x = sa_mira(t); lg, br = anda(x, .8, 1.24); s.ch.append(PJ("sa", [x, .02 * br * br, .55], "k_serio", P(60, 280 + 40 * br), P(60, 280 - 40 * br), lean=2 * br, head=[0, 5 * br * br, 3 * br], cas=0, legIK=lg)); s.hide += ["rama4", "rama3", "rama2"]
        ab = hop(lin(T_MI + .06, T_CON + .2, t)) ** .35; s.fx.append(dict(t="mira", cy=900, r=round(770 + 900 * (1 - ab))))
    if visto(t, T_BO + .05, T_TUB): u = lin(T_BO + .08, T_TUB - .03, t); s.boca = u
def canon(t, s):   # dentro del cañón
    y = t - T_TUB; T = T_BUM - T_TUB; l1 = hop((t - T_BUM + 1.02) / .30); l2 = hop((t - T_BUM + .62) / .28); l3 = ss(T_BUM - .30, T_BUM, t); L = l1 * .6 + l2 * .85 + l3 * 1.6
    s.rojo = dict(p=[X2, 1.0, -9.0], i=round(.8 + 4.2 * L, 2)); s.fx.append(dict(t="ascua96", p=[X2, .45, -9.2], r=round(.7 + .75 * L, 3), a=round(min(1, .25 + .55 * L), 2)))
    if y < .30: s.fx.append(dict(t="tinte", col=f"rgba(11,7,8,{round(1 - y / .30, 2)})", op="source-over"))
    if y < .60: s.fx.append(dict(t="zoomb", k=round(.16 * hop(y / .6), 3), x=540, y=960))
    s.offs["percutor96"] = [0, 0, round(.35 * ss(T_BUM - .12, T_BUM - .04, t) - .25, 3)]
    s.ob += [dict(k="chispa3", p=r3([X2 + .9 * (H(j, 71) - .5), .62 + 1.0 * ph, -10.2 + 2.2 * H(j, 72)]), s=round(.16 * (1 - ph), 3), o=.9, spin=j) for j in range(14) for ph in [(t * 1.3 + H(j, 73)) % 1] if L > .25]
    if y > .9: sacude(s, T_BUM - .30, 5, 5, .4)
    if t >= T_BUM:   # estalla: la cámara sale hacia atrás y el fuego la persigue
        u = lin(T_BUM, T_SAL, t); z = camara(t)[0][2]; s.flash = 9; s.fp = [X2, .2, z - 1.6]
        s.ob = [dict(k="chispa3", p=r3([X2 + .34 * math.cos(j * 2.4) * H(j, 171), .34 * math.sin(j * 2.4) * H(j, 171), z - 1.9 - .55 * j * (1 - .5 * u)]), s=round(1.05 + .5 * H(j, 172), 2), o=.95, spin=j) for j in range(9)]
        s.fx = [f for f in s.fx if f["t"] != "ascua96"] + [dict(t="tinte", col=f"rgba(255,236,190,{round(.55 * (1 - u) + .06, 2)})", op="source-over"), dict(t="zoomb", k=.16, x=540, y=960), dict(t="conc", x=540, y=960, sd=s.i, a=.6)]
        s.rojo["i"] = 6.5; s.hide += ["bala96"]; sacude(s, T_BUM, 48, 58, 1.1)
F13 = [.62, PY, -14.4]; FU = [.92, 11.02, -13.5]
def bum(t, s):   # frase 13: el cañón se abre tira a tira
    if t > T_BAJ + 1.55: return
    y = t - T_BUM; U = [round(.95 * back(lin(a, a + .26, t), 1.5), 3) for a in T_TIRA]; ret = math.exp(-y * 5); ca = max(0, t - T_BAJ - .02) / .78; p = [FU[0] + .05 * ret * math.sin(t * 40), FU[1] - .02 + .03 * math.sin(t * 3) - 3.3 * ca * ca, FU[2] + .3 * ca]
    if any(U) or t > T_TIRA[0]: U = [max(u, .02) for u in U]
    s.fusil = dict(p=r3(p), r=[round(2.5 * ca, 3), -.80, round(.02 + .10 * ret * math.sin(t * 33) - 2.0 * ca, 3)], s=1.35, u=U)
    # la explosión: bola, chispas, humo, onda y nube de hojas
    B = [1.35, 11.1, -13.3]; k = max(0, 1 - y / .55); g = eo(y / .22)
    if k > 0: s.ob += [dict(k="chispa3", p=r3([B[0] + 1.6 * g * math.cos(j * 2.4) * H(j, 81), B[1] + 1.5 * g * math.sin(j * 2.4) * H(j, 81), B[2] + .5 * H(j, 82)]), s=round((1.0 + 1.9 * H(j, 83)) * (.3 + .7 * g) * k, 2), o=round(min(.95, k * 1.5), 2), spin=j) for j in range(20)]; s.flash = 22 * k; s.fp = [B[0], B[1], B[2] + 1]
    s.ob += [dict(k="humo3", p=r3([B[0] + (.5 + 1.7 * eo(y / 1.3)) * math.cos(j * 2.1) * (.4 + H(j, 84)), B[1] + (.4 + 1.2 * eo(y / 1.3)) * math.sin(j * 2.1) * (.4 + H(j, 85)) + .5 * y, -14.9 + .8 * H(j, 86)]), s=round((.8 + .9 * H(j, 87)) * (.6 + .6 * eo(y)), 2), o=round(.62 * max(0, 1 - y / 3.2), 2), spin=j) for j in range(16)]
    s.ob += salta(t, T_BUM, B, [0, 3.4, 1.4], 16, 88, "astilla", 1.5, 7.5, PY, 1.5) + salta(t, T_BUM, B, [0, 3.0, 1.6], 10, 95, "chapa", 1.2, 6.5, PY, 1.5)
    for j, a in enumerate(T_TIRA):   # cada tira suelta chispas al abrirse
        flare(s, a + .02, [1.55, 11.02, -12.9], 95, .22, 5); s.ob += salta(t, a, [1.55, 11.05, -12.95], [.2, 2.2, .7], 5, 100 + j, "chapa", .7, 3.0, PY, .8)
    if y < .10: s.fx.append(dict(t="tinte", col=f"rgba(255,246,214,{round(1 - .55 * y / .10, 2)})", op="source-over"))
    elif y < .34: s.fx.append(dict(t="tinte", col=f"rgba(255,240,200,{round(.45 * (1 - (y - .1) / .24), 2)})", op="source-over"))
    if y < .9: s.fx.append(dict(t="conc", x=560, y=820, sd=s.i // 2, a=round(.7 * max(0, 1 - y / .9), 2)))
    if y < .8: s.fx.append(dict(t="aro", p=B, r=round(.4 + 7.5 * eo(y / .8, 2), 2), w=round(26 * (1 - y / .8) + 3), a=round(.85 * (1 - y / .8), 2)))
    sacude(s, T_BUM, 48, 58, 1.1)
    if T_SAL <= t < T_SAL + .20: s.fx.append(dict(t="salida96", p=M_BOCA, R=.030, u=round(t - T_SAL, 3)))
    for a in T_TIRA: sacude(s, a, 9, 7, .22)
    # él: pelos de punta, se queda tieso con el plátano en las manos; mira a la cámara y se le escapa
    vi = hop((t - T_TIRA[4] - .1) / .5); cae = t >= T_BAJ
    if not cae:
        hs = [[p[0] - .46, p[1] - .06, p[2] + .02], [p[0] + .26, p[1] - .02, p[2] + .02]]; q = 0
        s.ob += [dict(k="mano3", p=r3([hs[0][0] + .10, hs[0][1] - .06, hs[0][2] - .20]), s=1.05), dict(k="mano3", p=r3([hs[1][0] - .02, hs[1][1] - .02, hs[1][2] + .42]), s=1.05)]
        s.ch.append(PJ("fq", [F13[0], PY + .22 * hop(y / .35), F13[2]], en(t, [(0, "k_sorpresa"), (T_TIRA[4] + .25, "k_preocupado")]), P(0, 0, 1), P(0, 0, 1), lean=-9 * ret - 3, head=[0, -10 * ret + 8 * vi, 4 * math.sin(t * 3) - 8 * ret], squash=-.10 * ret, toca=dict(L=[hs[0][0] + .10, hs[0][1] - .06, hs[0][2] - .20, 1], R=[hs[1][0] - .02, hs[1][1] - .02, hs[1][2] + .42, 1]), noCast=True))
        s.ob += [dict(k="humo3", p=r3([F13[0] + .12 * math.sin(j * 2 + t * 2), 11.9 + .75 * ph, -14.3]), s=round(.18 + .35 * ph, 2), o=round(.6 * (1 - ph), 2), spin=j) for j in range(6) for ph in [(t * .8 + j / 6) % 1] if y > .4]
def nube(t, s):   # la nube de hojas que arranca la onda y sigue cayendo hasta el final
    y = t - T_BUM; s.hide += TODAS if y > .10 else []; s.soplo = dict(t=round(max(0, .62 * y if y < 1.6 else .992 + (y - 1.6) * .9), 3))
    if visto(t, T_BUM + .16, T_FUS + 1.6):   # hojas que pasan pegadas a la cámara
        h = []
        for j in range(26):
            q = (t - T_BUM - .16 - .055 * j) / .62
            if 0 < q < 1: an = H(j, 111) * 6.283; R = 160 + 1250 * q ** 1.7; h.append([round(540 + math.cos(an) * R), round(860 + math.sin(an) * R * 1.15), round(60 + 330 * q ** 1.6), round(an + 9 * q * (H(j, 112) - .5) + j, 2), ["#7f9a48", "#93ab4e", "#5f7a3a", "#b7a552"][j % 4]])
        if h: s.fx.append(dict(t="hojasL", h=h))
# ----- la caída: centro del cuerpo y giro (0 = de pie; 90 = tumbado con la cabeza a la derecha) -----
def pr(k):   # punto de la rama k donde pega (centro del cuerpo encima)
    a, b = {1: ([TX, 8.55, TZ + .8], [-1.55, 8.25, -12.7]), 2: ([TX, 6.7, TZ + .9], [3.05, 6.45, -10.9]), 3: ([TX, 4.95, TZ + 1.0], [-1.35, 4.75, -8.6]), 4: ([TX, 3.35, TZ + 1.05], [2.15, 3.05, -6.2])}[k]; d = [y - x for x, y in zip(a, b)]; g = 1 if d[0] > 0 else -1; return [a[0] + d[0] * .90 + g * .2, a[1] + d[1] * .86 + .14, a[2] + d[2] * .80]
R1_, R2_, R3_, R4_ = pr(1), pr(2), pr(3), pr(4)
Q15 = [.10, -1.66, .80]
CK = [(T_BAJ, [.62, 11.22, -14.2], 0), (T_BAJ + .10, [.35, 11.36, -14.0], -14), (T_R[0], [R1_[0] + .30, R1_[1] + .36, R1_[2] + .35], 90), (T_R[0] + .16, [R1_[0] + .30, R1_[1] + .30, R1_[2] + .35], 86),
      (T_R[1], [R2_[0] - .30, R2_[1] + .36, R2_[2] + .35], -90 + 360), (T_R[1] + .14, [R2_[0] - .30, R2_[1] + .30, R2_[2] + .35], -94 + 360), (T_R[2], [R3_[0] + .30, R3_[1] - 1.45, R3_[2] + .45], 360), (T_SUEL, [R3_[0] + .40, R3_[1] - 1.80, R3_[2] + .45], 366),
      (T_R[3], [R4_[0] - .55, R4_[1] + 1.32, R4_[2] + .45], 540), (T_R[3] + .16, [R4_[0] - .55, R4_[1] + 1.08, R4_[2] + .5], 543), (T_ATE, [Q15[0], Q15[1] + 1.22, Q15[2]], 720)]
VUE = {2: .5, 4: .42, 6: .30, 8: .55, 10: 1.1}      # altura del salto que da en cada tramo de aire
def cuerpo(t):
    if t <= CK[0][0]: return list(CK[0][1]), 0
    for i in range(1, len(CK)):
        if t < CK[i][0]:
            (a, A, ra), (b, B, rb) = CK[i - 1], CK[i]; u = lin(a, b, t); air = i in VUE; e = u if air else eo(u, 2); c = mix(A, B, e)
            if air: h = VUE[i]; dy = A[1] - B[1]; tot = max(dy, 0); g = tot + h; up = math.sqrt(h) / (math.sqrt(h) + math.sqrt(g)); y = A[1] + h * (1 - ((u - up) / up) ** 2) if u < up else A[1] + h - g * ((u - up) / (1 - up)) ** 2; c[1] = y
            if i == 7: w = t - a; return [mix(A[0], B[0], u) + .20 * math.sin(w * 11), A[1] + (B[1] - A[1]) * ss(0, 1, u) - .16 * hop(w / .16), c[2]], 360 + 15 * math.sin(w * 11)
            return c, ra + (rb - ra) * (e if not air else ss(0, 1, u) * .6 + u * .4)
    return list(CK[-1][1]), 720
def rama_rot(t, k):   # la rama cede y vuelve
    a = T_R[k - 1]; y = t - a
    if y < 0: return 0
    sg = 1 if k in (1, 3) else -1; amp = [.16, .20, .14, .10][k - 1]; q = math.exp(-y * 4.2) * math.cos(y * 15) * amp if y > .05 else amp * y / .05
    if k == 3 and t < T_SUEL: q = amp * (.7 + .3 * math.cos((y) * 11)); q = q if y > .05 else amp * y / .05
    if k == 3 and t >= T_SUEL: z = t - T_SUEL; q = -amp * 1.2 * math.exp(-z * 4) * math.cos(z * 16 + .4)
    if k == 4: q = .10 * min(1, y / .05) + 1.05 * ei(lin(.05, .7, y), 2)      # la última se parte y se queda colgando
    return round(sg * q, 4)
def caida(t, s):   # frase 14
    if t < T_BAJ: return
    for k in (1, 2, 3, 4): r = rama_rot(t, k); s.rot[f"rama{k}"] = [0, 0, r]
    c, r = cuerpo(t); i = sum(t >= a for a in T_R)
    PT = [[c0[0], c0[1] - .1, c0[2]] for c0 in (R1_, R2_, R3_, R4_)]
    for k, a in enumerate(T_R):
        if visto(t, a, a + 1.5):
            Q = PT[k]; s.ob += salta(t, a, [Q[0], Q[1] + .15, Q[2] + .3], [0, 2.4, .8], 9, 120 + k, "hojaV", .30, 3.0, -1, 1.4, 2.2) + salta(t, a, [Q[0], Q[1] + .1, Q[2] + .3], [0, 1.6, .8], [6, 6, 3, 18][k], 130 + k, "astilla", 1.5, 3.2, -1, 1.2)
            flare(s, a, [Q[0], Q[1] + .15, Q[2] + .6], 105, .16, 7); sacude(s, a, 17, 21, .4)
            y = t - a; s.ob += [dict(k="polvo3", p=r3([Q[0] + (.2 + .7 * eo(y / .5)) * math.cos(j * 1.05), Q[1] + .15 + .25 * eo(y / .5) * math.sin(j * 1.05), Q[2] + .3]), s=round(.25 + .5 * y, 2), o=round(.6 * max(0, 1 - y / .7), 2), spin=j) for j in range(6)] if y < .7 else []
    if t < T_ATE:
        a = math.radians(r); foot = [c[0] - 1.22 * math.sin(a), c[1] - 1.22 * math.cos(a), c[2]]; w = t * 13; hit = [max(0, 1 - abs(t - b - .05) / .16) for b in T_R]; col = visto(t, T_R[2], T_SUEL)
        # brazos y piernas: colgando sobre la rama, abiertos de espaldas, pataleo colgado, estirado de cabeza
        if t < T_R[0] - .12: L, R, lg = P(240, -330 + 60 * math.sin(w)), P(240, -300 - 60 * math.sin(w)), dict(hip=[0, 0], L=[round(-120 + 70 * math.sin(w)), -90], R=[round(110 + 70 * math.cos(w)), -40], rotL=0, rotR=0)
        elif t < T_R[0] + .22: L, R, lg = P(150, -430), P(160, -420), dict(hip=[0, 0], L=[-230, -40], R=[-120, -90], rotL=0, rotR=0)
        elif t < T_R[1] + .20: L, R, lg = P(260, -60), P(255, -90), dict(hip=[0, 0], L=[-200, -250], R=[190, -230], rotL=0, rotR=0)
        elif t < T_SUEL + .05: q = math.sin(t * 17); L, R, lg = P(200, -360 + 60 * q), P(200, -360 - 60 * q), dict(hip=[0, 10], L=[round(-60 - 110 * q), round(-70 - 60 * q)], R=[round(60 - 110 * q), round(-70 + 60 * q)], rotL=0, rotR=0)
        elif t < T_R[3] + .16: L, R, lg = P(60, -480), P(60, -480), dict(hip=[0, 0], L=[-60, -40], R=[60, -40], rotL=0, rotR=0)
        else: L, R, lg = P(230, -380 + 70 * math.sin(w)), P(230, -380 - 70 * math.sin(w)), dict(hip=[0, 0], L=[round(-150 + 60 * math.sin(w)), -80], R=[round(150 + 60 * math.cos(w)), -80], rotL=0, rotR=0)
        s.ch.append(PJ("fq", foot, en(t, [(0, "k_sorpresa"), (T_R[0] - .02, "k_dolor"), (T_R[2] - .05, "k_miedo"), (T_R[3] - .06, "k_dolor"), (T_R[3] + .35, "k_sorpresa")]), L, R, rot=round(((r + 180) % 360) - 180, 2), legIK=lg, sx=round(1 + .16 * max(hit[0], hit[1]), 3), squash=round(.16 * hit[3], 3), noCast=True, noShadow=True, toca=dict(L=[FU[0] - .36, FU[1] - .14, FU[2] - .18, round(1 - ss(T_BAJ, T_BAJ + .30, t), 3)], R=[FU[0] + .24, FU[1] - .06, FU[2] + .44, round(1 - ss(T_BAJ, T_BAJ + .30, t), 3)])))
        if col: P3 = [R3_[0] + 1.10, R3_[1] - .05 - .3 * abs(rama_rot(t, 3)), R3_[2] + .2]; an_ = math.radians(r); hb = [c[0] + .22 * math.cos(an_) + .42 * math.sin(an_), c[1] - .22 * math.sin(an_) + .42 * math.cos(an_), c[2] + .35]; s.fx.append(dict(t="cuerda", w=15, col="#8a5230", pts=[r3(P3), r3(hb)]))
        s.ob += [dict(k="humo3", p=r3([q[0] + .1 * math.sin(j), q[1] + .3 + .3 * j * .06, q[2] - .15]), s=round(.30 + .06 * j, 2), o=round(.5 * (1 - j / 9), 2), spin=j) for j in range(1, 9) for q in [cuerpo(t - .055 * j)[0]]]
S15 = [-.52, 0, .50]; R15 = [.74, 0, .40]
T_CLO = T_ATE + 1.15      # un casco de su colección se descuelga y le cae en la cabeza
def casco_cae(t):
    H_ = [Q15[0] + .02, .86, 1.18]; y = t - T_CLO
    if y < -.80: return None
    if y < 0: return [H_[0] - .25 * y, H_[1] + 4.9 * y * y - .2 * y, H_[2]], [.5 * y, 0, -4.5 * y]
    if y < .62: return [H_[0] + .90 * y, H_[1] + 1.65 * y - 4.9 * y * y, H_[2] + .45 * y], [0, 1.2 * y, -10.13 * y]
    X = [H_[0] + .558, .016, H_[2] + .28]; q = y - .62; b = .10 * hop(q / .24); return [X[0] + .12 * eo(q / .5), X[1] + b, X[2]], [round(.30 * math.exp(-q * 4) * math.cos(q * 20), 3), .74 + .5 * eo(q / .8), round(.26 * math.exp(-q * 4) * math.sin(q * 20), 3)]
def final(t, s):   # frases 14 (cierre) y 15
    if t < T_ATE - .35: return
    y = t - T_ATE; s.pos["cajaB"] = FUERA; ju = hop((y - .02) / .30); mir = ss(T_MIR - .05, T_MIR + .15, t); hb = habla(t, T_JUS, T_FIN)
    if y >= 0:
        s.pos["crater96"] = [Q15[0], 0, .72]; q = golpe(t, T_ATE, 6, 19) + .75 * golpe(t, T_CLO, 7, 20); f = [Q15[0], Q15[1] + .16 * max(0, hop(y / .22)) * (y < .22) - .05 * q, Q15[2]]
        s.ch.append(PJ("fq", f, en(t, [(0, "k_dolor"), (T_ATE + .50, "k_sorpresa")]), P(60, 330), P(60, 330), corte=.10, head=[0, 14 * max(0, q), 5 * math.sin(t * 2.4) * ss(.5, 1, y)], squash=.14 * max(0, q), noCast=True, pest=[round(x, 3) for x in (T_CAR + .15, T_MIR + .55, T_FIN + .16, T_FIN + .42)]))
        polvo(s, t, T_ATE, [Q15[0], .05, 1.0], 26, .24, 140, 1.7); s.ob += salta(t, T_ATE, [Q15[0], .1, 1.05], [0, 3.6, .7], 26, 141, "terron", 1.05, 3.6, .02, 1.5) + salta(t, T_ATE, [Q15[0], .3, 1.0], [0, 2.2, .5], 12, 142, "hojaV", .24, 2.6, .03, 2.0, 1.8)
        sacude(s, T_ATE, 34, 46, .7); cc = casco_cae(t)
        if cc: s.ob.append(dict(k="cascoT", p=r3(cc[0]), r=r3(cc[1]), s=1.25))
        polvo(s, t, T_CLO + .62, [Q15[0] + .8, .02, 1.6], 8, .07, 19); sacude(s, T_CLO, 7, 9, .25); chispazo(s, T_CLO, [Q15[0] + .02, .92, 1.45], 26)
        s.ob += [dict(k="humo3", p=r3([Q15[0] + .12 * math.sin(j * 2.2 + t * 1.6), .62 + .85 * ph, .75]), s=round(.16 + .32 * ph, 2), o=round(.62 * (1 - ph) * min(1, y * 2), 2), spin=j) for j in range(7) for ph in [(t * .55 + j / 7) % 1]]
    br = math.sin(t * 2.3)
    s.ch.append(PJ("sa", [S15[0], .17 * ju, S15[2]], en(t, [(0, "k_serio"), (T_ATE - .02, "k_sorpresa"), (T_ATE + .75, "k_serio")]), mz(P(40, 260), P(215, -230), ju), mz(P(40, 260), P(215, -210), ju), lean=-5 * ju + 5 * mir, head=[4 * mir, 10 * mir - 6 * ss(T_FIN + .05, T_FIN + .25, t), 6 * mir - 3 * ss(T_FIN + .05, T_FIN + .25, t)], squash=-.05 * ju + .08 * hop((y - .3) / .2), cas=0, talk=hb))
    ux = lin(T_MIR - .05, T_MIR + .55, t); xr = R15[0] - .42 * ss(0, 1, ux); lg = dict(legIK=anda(-xr, .8, 1.28)[0]) if 0 < ux < 1 else {}
    s.ch.append(PJ("rm", [xr, 0, R15[2]], en(t, [(0, "k_serio"), (T_ATE + .95, "k_orgullo")]), P(-70, 330), P(-60, 340), lean=2 * br * .3 + 2 * ss(T_MIR, T_MIR + .3, t), head=[-4 * mir, 5 * ju + 3 * math.sin(t * 2), -5 * mir + 7 * hop((t - T_JUS - .3) / .9)], hoj=HO(t), **lg))
# ================= vida: lo que se mueve al fondo =================
SUSTOS = [T_P1, T_P2, T_P3, T_UNO, T_POC, T_PAM, T_PA2, T_BUM]
def vida(t, s):
    if C1 <= t < C2 or T_TUB <= t < T_SAL: return
    n = noct(t)
    # loro: sigue la acción, da un respingo con cada disparo y celebra la caja
    u = max([a for a in SUSTOS if a <= t] or [-9]); y = t - u; h = .22 * hop(y / .30) + .08 * hop((y - .34) / .2); r = .5 * hop(y / .5) * math.sin(t * 24); b = .10 * math.sin(t * 1.9) + .16 * hop(((t * .43) % 1) / .25); al = 0
    if visto(t, T_CRE, T_CA + .4): h += .10 * math.sin((t - T_CRE) * 10) ** 2; b += .25 * math.sin((t - T_CRE) * 10)
    if visto(t, T_CON + .1, T_BO + .3): r = 0; b = 0; al = .16 * ss(T_CON + .1, T_CON + .6, t)
    if t >= T_BUM: v = t - T_BUM; s.offs["loro"] = r3([-2.4 * v - .5 * v * v, 1.4 * v + .25 * math.sin(v * 22), 1.2 * v]); s.rot["loro"] = [round(.5 + .3 * math.sin(v * 24), 3), -.9, round(.4 * math.sin(v * 22), 3)]
    else:
        b0 = [.62, -.32, -2.15] if visto(t, T_AR + .3, T_CA + .4) else [3.80, -.20, -.50] if visto(t, T_SO + .3, C1) else [3.65, -.20, -1.10] if t > T_AP + .3 else [0, 0, 0]; s.offs["loro"] = [b0[0], round(b0[1] + h, 4), b0[2]]; s.rot["loro"] = [round(r * .4, 3), round(.35 + .5 * math.sin(t * .8) * (al == 0), 3), round(b + r, 3)]; s.sc["loro"] = [1.25 * (1 + al), 1.25 * (1 + al * .6), 1.25 * (1 + al)]
    if n < .5:   # hojas que caen despacio, mariposas y pájaros
        c = camara(t)[1]
        if t < T_BUM: s.ob += [dict(k="hojaV", p=r3([c0 + 5.5 * (H(j, 151) - .5) + .3 * math.sin(t * 1.4 + j), b0 + 5.2 - 5.0 * ph, z0 + 4 * (H(j, 152) - .5)]), r=[round(t * 1.6 + j, 2), round(t * 1.1 + j * 2, 2), round(math.sin(t * 2 + j), 2)], s=.17) for j in range(12) if j != 1 or t < T_AP for ph in [(t * (.10 + .05 * H(j, 153)) + H(j, 154)) % 1] for c0, b0, z0 in [((.6, 9.0, -11.5) if j % 2 else (-.4, .2, -2.6))]]
        for j, (x, y0, z, col) in enumerate(((-1.9, 1.5, -.9, "#f0c24a"), (1.6, 1.2, -1.4, "#e88a5a"), (-3.4, 1.7, 2.6, "#8ac4d8"), (2.6, 11.6, -13.4, "#f0c24a"))):
            q = [x + .55 * math.sin(t * 1.1 + j * 2), y0 + .28 * math.sin(t * 1.9 + j), z + .3 * math.cos(t * .9 + j)]; al_ = .4 + .6 * math.sin(t * 17 + j) ** 2; s.bg.append(dict(t="masa", b=[[round(q[0] - .045 * al_, 3), round(q[1], 3), round(q[2], 3), round(.030 + .02 * al_, 4)], [round(q[0] + .045 * al_, 3), round(q[1] + .01, 3), round(q[2], 3), round(.030 + .02 * al_, 4)]], col=col, som=col, ink=.5, ic="#3a2618"))
    else: s.fx.append(dict(t="brasas", col="rgba(214,255,120,.75)", b=[[round(-1 + 6 * H(j, 41) + .5 * math.sin(t * .9 + j), 3), round(.5 + 1.9 * H(j, 42) + .25 * math.sin(t * 1.6 + j * 2), 3), round(-5 + 5.4 * H(j, 43), 3), round(.020 * max(0, math.sin(t * 2.2 + j * 1.7)), 4)] for j in range(14)]))
    # humo de la cocina y fuego
    s.ob += [dict(k="humo3", p=r3([-5.1 + .5 * ph + .15 * math.sin(j + t), 1.4 + 2.8 * ph, 3.5]), s=round(.30 + .8 * ph, 2), o=round(.5 * (1 - ph), 2), spin=j) for j in range(6) for ph in [(j / 6 + t * .28) % 1]]; s.sc["fuegoC"] = [1, round(1 + .22 * math.sin(t * 19), 3), 1]
    # la cascada baja, los cascos colgados se balancean y dan un bandazo con la explosión
    s.offs["cascada"] = [0, round(-.10 * ((t * 3) % 1), 3), 0]; tr = .012 * math.sin(t * 1.6) + (.10 * golpe(t, T_BUM, 1.4, 9) if t >= T_BUM else 0); s.rot["trofeos"] = [0, 0, 0]; s.offs["trofeos"] = [round(tr * 1.5, 4), 0, round(tr, 4)]
    for k in (1, 2, 3, 4):
        if f"rama{k}" not in s.rot: s.rot[f"rama{k}"] = [0, 0, round(.012 * math.sin(t * 1.3 + k * 1.7), 4)]
def noct(t):
    if t < T_DEJ + .2: return ss(T_NO + .05, T_NO + .55, t)
    if t < C1: return 1 - ss(T_DEJ + .1, T_DEJ + .9, t)
    return 1 - ss(T_AP + .10, T_AP + .75, t)
def animo(t):
    if C1 <= t < C2: return "casa"
    if T_TUB <= t < T_SAL: return "tubo"
    def m(a, b, t0, t1): k = round(ss(t0, t1, t), 4); return a if k <= 0 else b if k >= 1 else [a, b, k]
    if t < T_DEJ: return m("selva", "noche96", T_NO + .05, T_NO + .60)
    if t < T_AR: return m("noche96", "albaS", T_DEJ + .1, T_MO + .3)
    if t < C1: return m("albaS", "selva", T_AR + .1, T_AR + .8)
    return m("noche96", "selva", T_AP + .10, T_AP + .75)
def frame(i):
    t = i / FPS; s = S(); s.i = i; s.t = t; s.ch, s.fx, s.bg, s.ob, s.hide, s.offs, s.rot, s.sc, s.pos = [], [], [], [], [], {}, {}, {}, {}; s.vela = None; s.velaI = None; s.flash = 0; s.fp = None; s.rojo = None; s.fusil = None; s.soplo = None; s.boca = None
    s.pos["cajaB"] = FUERA
    if C1 <= t < C2: casa(t, s)
    elif T_TUB <= t < T_SAL: canon(t, s)
    elif t >= T_BUM: nube(t, s); bum(t, s); caida(t, s); final(t, s)
    else:
        for f in (camino, noche, mote, arbol, trinchera, recarga): 
            if t < C1: f(t, s)
        if t >= C2: explosivo(t, s); apunta(t, s) if t >= T_AP + .25 else None
    V_ = {}; [V_.__setitem__(c["id"], c) for c in s.ch]; s.ch = list(V_.values())      # en un viaje largo, manda la escena que llega
    vida(t, s)
    if visto(t, T_NO + .3, T_DEJ + .5) : s.vela = [2.3, 1.6, 2.9]; s.velaI = 1.1 * ss(T_NO + .2, T_NO + .6, t) * (1 - ss(T_DEJ + .1, T_DEJ + .5, t))
    if t >= T_BUM and "rayosL" not in s.hide: s.hide.append("rayosL")
    p, l, f = camara(t)
    for t0, d in VIAJES:
        if visto(t, t0 + .1, t0 + d - .1): s.fx.append(dict(t="zoomb", k=round(.15 * hop((t - t0 - .1) / (d - .2)), 3), x=540, y=880))
    for t0, d in ((T_ZO, .34), (T_VU, .30)):
        if visto(t, t0, t0 + d): s.fx.append(dict(t="barrido", dy=round(300 * hop((t - t0) / d))))
    for t0, d in ((T_MI, .24), (T_CON, .26)):
        if visto(t, t0, t0 + d): s.fx.append(dict(t="barrido", dx=round(520 * hop((t - t0) / d))))
    for c in (C1, C2):
        if visto(t, c, c + .13): s.fx.append(dict(t="barrido", dx=round(460 * (1 - (t - c) / .13))))
    if s.boca is not None: u = s.boca; s.fx.append(dict(t="boca96", p=r3(BOCA), r=round(14 + 1600 * u ** 4.5, 1)))
    s.fx.sort(key=lambda q: dict(zoomb=1, barrido=1, salida96=1.5, hojasL=2, boca96=3, mira=3, tinte=4, sacude=5).get(q["t"], 0))
    o = dict(t=round(t, 3), mood=animo(t), p=r3(p), l=r3(l), fov=round(f, 3), chars=s.ch, fx=s.fx, bgfx=s.bg, obj3=s.ob, hide=s.hide, offs={k: r3(v) for k, v in s.offs.items()}, rot=s.rot, sc=s.sc, pos=s.pos)
    if s.vela: o["vela"] = r3(s.vela); o["velaI"] = round(s.velaI, 3)
    if s.flash: o["flash"] = round(s.flash, 2); o["fp"] = r3(s.fp)
    for k in ("rojo", "fusil", "soplo"):
        if getattr(s, k): o[k] = getattr(s, k)
    return o
# ================= miradas y golpes (los aplica actua96.js) =================
def D(x, y): return dict(dir=[x, y])
MIRADAS = [dict(t=0, quien="rm", a=D(.55, .75)), dict(t=T_P3 + .5, quien="rm", a=D(-.1, .1)), dict(t=T_AGA + .25, quien="rm", a=D(-.8, .05), cab=.4), dict(t=T_ES - .1, quien="rm", a="camara"),
 dict(t=T_NO + .1, quien="rm", a=D(.35, .45)), dict(t=T_DEJ + .1, quien="rm", a=D(-.7, .1)), dict(t=T_SOL + .40, quien="rm", a=D(.8, .65)), dict(t=T_SOL + 1.40, quien="rm", a=D(-.6, -.3)), dict(t=T_MO + .2, quien="rm", a=D(-.8, 0)),
 dict(t=T_CA, quien="rm", a=D(-.5, -.75)), dict(t=T_ESA - .5, quien="rm", a=D(-.7, -.2)), dict(t=T_CAF, quien="rm", a=D(.55, -.7)), dict(t=T_TAM - .05, quien="rm", a="camara"), dict(t=C2, quien="rm", a=D(.75, .3)), dict(t=T_EXP + .25, quien="rm", a="camara"), dict(t=T_ATE - .3, quien="rm", a=D(-.5, .6)), dict(t=T_FIN - .2, quien="rm", a=D(-.8, .1), cab=.5),
 dict(t=0, quien="sa", a=D(.8, .05)), dict(t=T_TU - .15, quien="sa", a=D(.7, .55)), dict(t=T_IN + .1, quien="sa", a=D(.75, 0)), dict(t=T_POC + .35, quien="sa", a=D(.2, -.8)), dict(t=T_MO, quien="sa", a=D(.8, .0)), dict(t=T_CA, quien="sa", a=D(-.6, -.6)), dict(t=T_CAF + .1, quien="sa", a=D(-.3, -.85)), dict(t=T_MI, quien="sa", a=D(.7, 0)), dict(t=T_ATE - .4, quien="sa", a=D(.5, .7)), dict(t=T_FIN + .10, quien="sa", a="camara", lento=1.2),
 dict(t=0, quien="fk", a=D(.45, .75)), dict(t=T_AR, quien="fk", a=D(-.05, .8)), dict(t=T_CIEN - .35, quien="fk", a="camara"), dict(t=T_CA, quien="fk", a=D(.45, .75)), dict(t=T_SO, quien="fk", a=D(.65, .2)), dict(t=T_LAN + .02, quien="fk", a=D(.45, -.85)), dict(t=T_REC - .1, quien="fk", a=D(.3, .8)), dict(t=T_AP, quien="fk", a=D(.75, .4)),
 dict(t=0, quien="fq", a=D(.65, .55)), dict(t=T_TIRA[4] + .2, quien="fq", a="camara"), dict(t=T_ATE + .45, quien="fq", a="camara"), dict(t=T_CLO + .08, quien="fq", a=D(.55, -.5)), dict(t=T_CAR + .05, quien="fq", a="camara"), dict(t=T_MIR + .1, quien="fq", a=D(-.75, -.35)), dict(t=T_JUS + .62, quien="fq", a=D(.7, -.3)), dict(t=T_FIN - .15, quien="fq", a="camara"),
 dict(t=0, quien=["la", "bu"], a="rm", cab=.6), dict(t=C1, quien="ni", a=D(-.45, .8)), dict(t=T_MU - .3, quien="ni", a="camara"), dict(t=C1, quien="hn", a=D(-.7, .5)), dict(t=T_HAS, quien="hn", a=D(-.85, 0))]
GOLPES = [dict(quien="sa", t=T_POC + .03, tipo="casco", fuerza=.55), dict(quien="sa", t=T_PAM + .08, tipo="casco", fuerza=.6), dict(quien="sa", t=T_PA2 + .08, tipo="casco", fuerza=.6), dict(quien=["sa"], t=T_ATE + .02, tipo="casco", fuerza=.6), dict(quien="rm", t=T_ATE + .05, tipo="casco", fuerza=.22)]
CORTES = [C1, C2]; SALTOS = [C1, C2, T_TUB, T_SAL]      # SALTOS: dónde se empieza de cero la inercia
def actua(Fs):
    e = dict(F=Fs, miradas=MIRADAS, golpes=GOLPES, saltos=SALTOS); r = subprocess.run(["node", os.path.join(AQUI, "actua96.js"), os.path.join(AQUI, "reparto96.json")], input=json.dumps(e), capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr[-3000:])
    if r.stderr: print(r.stderr, file=sys.stderr)
    return json.loads(r.stdout)
def pantalla(f, P):   # punto del mundo → píxel (y distancia)
    p, l = f["p"], f["l"]; z = [p[i] - l[i] for i in range(3)]; n = math.hypot(*z); z = [a / n for a in z]; x = [z[2], 0, -z[0]]; n = math.hypot(*x); x = [a / n for a in x]; y = [z[1] * x[2], z[2] * x[0] - z[0] * x[2], -z[1] * x[0]]
    d = [P[i] - p[i] for i in range(3)]; c = [sum(a * b for a, b in zip(e, d)) for e in (x, y, z)]; k = 960 / math.tan(math.radians(f["fov"] / 2)) / max(1e-3, -c[2]); return 540 + c[0] * k, 960 - c[1] * k, -c[2]
def en_cuadro(f, P, m): x, y, d = pantalla(f, P); return d > 0 and -m < x < 1080 + m and -m < y < 1920 + m
LORO = [-1.85, PY + 1.0, -13.85]
def remata(Fs):   # lo que se mira ya con la cámara puesta
    for f in Fs:
        # sin loro ni mariposas (relleno). Solo se quitan donde se verían: los demás fotogramas quedan con el mismo estado
        if not C1 <= f["t"] < C2 and "loro" in f["offs"]:
            c = [a + b for a, b in zip(LORO, f["offs"]["loro"])]; d = pantalla(f, c)[2]
            if en_cuadro(f, c, 1.1 * 960 / math.tan(math.radians(f["fov"] / 2)) / max(d, .3)): f["hide"] = f["hide"] + ["loro"]
        f["bgfx"] = [b for b in f["bgfx"] if not (b["t"] == "masa" and b.get("ic") == "#3a2618" and any(en_cuadro(f, q[:3], 90) for q in b["b"]))]
        for c in f["chars"]:
            if (c.get("cara") or {}).get("solo") and c.get("talk", 0) > .001: c["cara"]["h"] = 1      # parpadea hablando: la boca no salta
        q = {c["who"]: c for c in f["chars"]}
        if "fq" in q and f["t"] >= T_ATE:      # nadie le echa su sombra encima: brillan los ojos en la cara negra
            g = {k: pantalla(f, c["foot"])[2] for k, c in q.items()}; m = min([g[k] for k in ("sa", "rm") if k in g] or [99])
            if g["fq"] > m - .01: q["fq"]["zo"] = 1
    return Fs
def todos(): return remata(actua([frame(i) for i in range(round(TOT * FPS))]))
if __name__ == "__main__":
    m = sys.argv[1]
    if m == "frames": print(json.dumps(todos()))
    elif m == "words": print(json.dumps(WORDS, ensure_ascii=False))
    elif m == "plan": print("TOT", TOT, "cortes", C1, C2); [print(l + 1, round(a, 2), LINES[l][0][:50]) for l, a in enumerate(T0)]; print({k: (round(v, 2) if not isinstance(v, list) else [round(x, 2) for x in v]) for k, v in globals().items() if k.startswith("T_")})
    elif m == "key": T_ = todos(); print(json.dumps([dict(T_[min(len(T_) - 1, round(float(x) * FPS))], name=f"t{float(x):06.3f}") for x in sys.argv[2].split(",")]))
