# video98.py — VÍDEO ENTERO del 98 «No cabe» (sin voz: tiempos provisionales; con voz, voz98.json = [[ini, fin, palabra, línea]…]).
# python3 video98.py frames|words|key "t1,t2"|plan     (los fotogramas pasan solos por mueve98.js: miradas, inercia, cascos y codos)
import json, math, sys, os, re, random, subprocess, tempfile
FPS = 30; pi = math.pi; AQUI = os.path.dirname(os.path.abspath(__file__))
def ss(a, b, x): t = max(0, min(1, (x - a) / (b - a))) if b != a else float(x >= a); return t * t * (3 - 2 * t)
def lin(a, b, x): return max(0, min(1, (x - a) / (b - a)))
def eo(u, n=3): u = max(0, min(1, u)); return 1 - (1 - u) ** n
def mix(a, b, k): return [x + (y - x) * k for x, y in zip(a, b)]
def H(i, s=0): return random.Random(i * 7919 + s * 104729).random()
def N(x, s): return (math.sin(x + s * 1.7) + .6 * math.sin(x * 2.3 + s * 3.1) + .3 * math.sin(x * 4.1 + s * .7)) / 1.9
def back(u, k=1.9): u = max(0, min(1, u)) - 1; return u * u * ((k + 1) * u + k) + 1
def hop(u): return math.sin(pi * max(0, min(1, u)))
def golpe(t, t0, k=8, w=22): return math.exp(-(t - t0) * k) * math.sin((t - t0) * w) if t >= t0 else 0
def visto(t, a, b): return a <= t < b
def keys(K, t):
    if t <= K[0][0]: return K[0][1]
    for (a, x), (b, y) in zip(K, K[1:]):
        if t <= b: return x + (y - x) * ss(a, b, t)
    return K[-1][1]
r3 = lambda v: [round(x, 4) for x in v]
# ================= guion: (texto, segundos, pausas tras la palabra n, hueco tras la frase) =================
LINES = [
 ("Este soldado derriba la pared de su propia trinchera… con un tanque a punto de aplastarlos.", 4.7, {}, .12),
 ("Su sargento lo agarra del cuello: «¡Es lo único que nos protege… y tú nos la tiras!»", 4.7, {}, .14),
 ("Él ni suelta la pala: «Es que así no cabe.»", 2.8, {}, .30),
 ("Al tanque todo le rebota. Y las trincheras las cruza como quien pisa una raya.", 4.5, {4: .12}, .20),
 ("Solo lo ha parado la noche.", 1.7, {}, .45),
 ("Y se pone más raro. Cava hasta el amanecer… y la deja ancha como una calle.", 4.6, {4: .30, 7: .50}, .35),
 ("Ya le llaman «el albañil». «Albañil, ¿nos pones una ventana?»", 3.6, {}, .30),
 ("Sale el sol. El del tanque mira por su rendija y se parte de risa: «¡Nos abren paso!»", 4.7, {2: .45}, .22),
 ("Ni frena.", .8, {}, .95),
 ("Verás: un charco normal lo pasas de una zancada. Pero si es el doble de ancho… acabas dentro.", 6.0, {8: .15, 15: .20}, .45),
 ("El suelo tiembla. Todos corren… y él quita una palada más.", 3.8, {2: .25}, .35),
 ("El tanque asoma el morro… asoma media panza… y debajo no hay nada.", 4.3, {4: .25, 7: .30}, 1.42),
 ("¡CRAAAC! Cae de cabeza, clava el cañón en el barro… y se queda con el culo en alto.", 4.7, {0: .60}, .45),
 ("Silencio. El sargento se acerca y llama a la trampilla con los nudillos: «Pues sí que cabía.»", 5.0, {0: .60, 12: .85}, .16)]
def reparte(txt, t0, d, l, pa):
    ws = txt.split(); peso = [len(re.sub(r"\W", "", w)) ** .75 + 1.1 + (2.6 if w[-1] in "….:»" or w.endswith("!»") else 1.2 if w[-1] in ",?" else 0) for w in ws]; k = d / sum(peso); out = []; t = t0
    for j, (w, p) in enumerate(zip(ws, peso)): out.append([round(t, 3), round(t + p * k * .92, 3), w, l]); t += p * k + pa.get(j, 0)
    return out, t
WORDS = []; T0 = []; t = .12
AL = os.path.join(AQUI, "voz98.json")
if os.path.exists(AL):
    WORDS = json.load(open(AL)); T0 = [min(w[0] for w in WORDS if w[3] == l) for l in range(len(LINES))]
else:
    for l, (txt, d, pa, g) in enumerate(LINES): T0.append(t); o, t = reparte(txt, t, d, l, pa); WORDS += o; t += g
TOT = round((WORDS[-1][1] + 1.35) * FPS) / FPS
_n = lambda s: re.sub(r"[^a-záéíóúñ]", "", s.lower())
def tw(l, w, k=0, fin=False): L = [x for x in WORDS if x[3] == l and _n(x[2]) == _n(w)]; return L[k][1 if fin else 0]
def ult(l): return [x for x in WORDS if x[3] == l][-1][1]
def habla(t, a, b): return round(.22 + .62 * math.sin(t * 9.3) ** 2, 2) if a <= t < b else None
# ================= personajes =================
HH = dict(al=1.28, sg=1.40, bu=1.34, bv=1.26, cn=1.30, nc=.98, nd=.98)
_H = dict(al=(790, 680), sg=(840, 700), bu=(780, 630), bv=(780, 725), cn=(780, 660), nc=(600, 400), nd=(600, 400)); SHY = {w: (2294 - h - p, 2304 - h - p) for w, (h, p) in _H.items()}   # hombros: salen de medidas.h y medidas.pierna (chars98_2d.js)
LEGS = {w: h + p - 1034 for w, (h, p) in _H.items()}   # el cuerpo gira por la cadera, que está LEGS más alta que en el dibujo base
SUB = dict(al=.173, sg=.049, bu=.150, bv=.450, cn=0, nc=0, nd=0)   # lo que han subido los hombros al alargar las piernas (las alturas de mano se escriben respecto al cuerpo de antes)
F = lambda x, y, **k: dict(d=[round(x, 1), round(y, 1)], hand="fist", **k)      # m = 1: puesta en un sitio del mundo (la cadera no la arrastra); s = 1: agarrada o apoyada
def M(who, dx, dy, lado, lean=0, real=0, **k):   # mano a dx metros a la derecha DE LA CÁMARA y dy de altura desde los pies (deshace la inclinación del cuerpo)
    s = 1700 / HH[who]; dy += 0 if real else SUB[who]
    k.setdefault("m", 1)
    if lean: a = math.radians(lean); y0 = (100 + LEGS[who]) / s; x, y = dx, dy - y0; dx = x * math.cos(a) - y * math.sin(a); dy = y0 + y * math.cos(a) + x * math.sin(a)
    X = 595 + dx * s; Y = 2100 - dy * s; a, b = SHY[who]; return F(305 - X, Y - a, **k) if lado == "L" else F(X - 888, Y - b, **k)
def MP(who, foot, P, lado, lean=0, **k):   # mano en un punto P del mundo, tal como se ve en pantalla
    q = pyr(CAM, P); f = pyr(CAM, foot); S = f[2]; o = M(who, (q[0] - f[0]) / S, (f[1] - q[1]) / S, lado, lean, 1, **{"s": 1, **k}); n = math.hypot(*o["d"])
    if n > 1280: o["d"] = [round(x * 1280 / n, 1) for x in o["d"]]      # el brazo no da más de sí (pasa cuando la cámara aún viaja)
    return o
def base(c):
    p, l = c[:3], c[3:6]; f = [l[i] - p[i] for i in range(3)]; n = math.sqrt(sum(a * a for a in f)); f = [a / n for a in f]; m = math.hypot(f[0], f[2]); r = [-f[2] / m, 0, f[0] / m]
    return p, f, r, [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0]], 960 / math.tan(math.radians(c[6] / 2))
def pyr(c, P): p, f, r, u, k = base(c); d = [P[i] - p[i] for i in range(3)]; z = max(.05, sum(a * b for a, b in zip(d, f))); return 540 + k * sum(a * b for a, b in zip(d, r)) / z, 960 - k * sum(a * b for a, b in zip(d, u)) / z, k / z
def W(c, sx, z, y):   # punto del mundo que cae en la columna sx de la pantalla, a z metros y altura y
    p, f, r, u, k = base(c); t = (y - p[1] - f[1] * z) / u[1]; return [round(p[i] + f[i] * z + r[i] * (sx - 540) * z / k + u[i] * t, 3) for i in range(3)]
def HP(foot, dx, dy, lean=0, z=.06, who="al"):   # punto del mundo pegado al cuerpo (dx derecha de cámara, dy altura), siguiendo la inclinación
    _, f, r, u, k = base(CAM); a = math.radians(lean); y0 = (100 + LEGS[who]) * HH[who] / 1700; x, y = dx, dy + SUB[who] - y0; dx, dy = x * math.cos(a) + y * math.sin(a), y0 + y * math.cos(a) - x * math.sin(a); return [foot[0] + r[0] * dx - f[0] * z, foot[1] + dy, foot[2] + r[2] * dx - f[2] * z]
def PH(who, foot, face, L, R, n=0, mi=None, **k):
    d = dict(who=who, id=k.pop("id", f"{who}_{n}"), foot=r3(foot), face=face, pose=dict(L=L, R=R)); d.update({a: b for a, b in k.items() if b is not None}); d.setdefault("zBias", .30)
    if mi: d["miraA"] = dict(dir=[round(mi[0], 2), round(mi[1], 2)])
    if "cad" in d: d["cad"] = [round(x, 1) for x in d["cad"]]
    if "head" in d: d["head"] = [round(x, 2) for x in d["head"]]
    for q in ("lean", "squash", "air", "rot"):
        if q in d: d[q] = round(d[q], 3)
    return d
def mz(a, b, u): u = max(-.3, min(1.3, u)); d = dict(b if u > .5 else a); d.update({q: round(a.get(q, 0) + (b.get(q, 0) - a.get(q, 0)) * max(0, min(1, u)), 3) for q in "ms"}); d["d"] = [round(x + (y - x) * u, 1) for x, y in zip(a["d"], b["d"])]; return d
STEP = 420
def anda(dist, amp=1.0, Hh=1.3):
    s_m = STEP * Hh / 2000; p = dist / (2 * s_m); o = {}
    for f, off in (("L", 0), ("R", .5)):
        u = (p + off) % 1
        if u < .5: x = STEP / 2 - STEP * u / .5; y = 0; rt = 0
        else: v = (u - .5) / .5; v = v * v * (3 - 2 * v); x = -STEP / 2 + STEP * v; y = -95 * math.sin(pi * v) * amp; rt = 18 * math.sin(pi * v)
        o[f] = [round(x * amp, 1), round(y, 1)]; o["rot" + f] = round(rt, 1)
    ph = 4 * pi * p
    return dict(hip=[round(10 * math.sin(2 * pi * p) * amp, 1), round(26 - 18 * (1 - math.cos(ph) ** 2) * amp, 1)], L=o["L"], R=o["R"], rotL=o["rotL"], rotR=o["rotR"], kneeOut=.35), math.sin(2 * pi * p)
def pasos(dist, Hh=1.3, amp=.42, ab=55):   # andar visto de frente o de lado SIN cruzar las piernas en X: zancada corta, pies separados y rodilla alta
    o, br = anda(dist, amp, Hh); o["L"] = [round(min(-6, o["L"][0] - ab), 1), round(o["L"][1] * 1.7, 1)]; o["R"] = [round(max(6, o["R"][0] + ab), 1), round(o["R"][1] * 1.7, 1)]; return o, br
def curva(P, n=9):   # curva suave (Catmull-Rom) por puntos del mundo: una cuerda, no un palo
    Q = [P[0]] + P + [P[-1]]; o = []
    for i in range(1, len(Q) - 2):
        a, b, c, d = Q[i - 1:i + 3]
        for k in range(n): u = k / n; o.append(r3([.5 * (2 * b[j] + (c[j] - a[j]) * u + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * u * u + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * u ** 3) for j in range(3)]))
    return o + [r3(P[-1])]
def patas(a, k=1): return dict(hip=[0, 0], L=[round(-30 + 95 * a * k, 1), round(-18 - 40 * max(0, a) * k, 1)], R=[round(30 + 95 * a * k, 1), round(-18 - 40 * max(0, -a) * k, 1)], rotL=round(16 * a, 1), rotR=round(16 * a, 1), kneeOut=.3)   # piernas que cuelgan
# ---------- efectos ----------
def polvareda(c, x, n=14, r=.12, sd=50, v=1.0):
    k = max(0, 1 - x / .55); return [[round(c[0] + math.cos(j / n * 6.28 + H(j, sd)) * (.15 + .75 * v * eo(x / .5) * (.5 + H(j, sd + 1))), 3), round(c[1] + .05 + .35 * x * H(j, sd + 2), 3), round(c[2] + math.sin(j / n * 6.28) * .25, 3), round(r * 1.5 * (.5 + .8 * H(j, sd + 3)) * (.5 + x * 1.6) * k, 4)] for j in range(n)]
POLVO = dict(col="#a98b64", som="#85694a", ink=0, ic="#6b5a3a"); PIEDRA = dict(col="#e6dcc2", som="#bfb290", ink=0, ic="#7d7256"); HUMOB = dict(col="#efe9dc", som="#c9c2b2", ink=0, ic="#8a8272")
def polvo(s, t, t0, P, n=12, r=.12, sd=61, v=1.0, est=POLVO):
    if visto(t, t0, t0 + .54): s.bg.append(dict(t="masa", b=polvareda(P, t - t0, n, r, sd, v), **est))
def vuelan(t, t0, P, V, n, sd, s0=.8, disp=.9, suelo=0, k="terron8", vida=1.6, g=9.8, bota=0, s1=None):   # trozos que vuelan de verdad: salen de P con velocidad V, caen y (si bota) rebotan
    o = []
    for j in range(n):
        y = t - t0 - .05 * H(j, sd + 9)
        if y < 0 or y > vida: continue
        v = [V[q] * (.75 + .5 * H(j, sd + q)) + (H(j, sd + 3 + q) - .5) * disp for q in range(3)]; p = [P[q] + (H(j, sd + 6 + q) - .5) * .18 for q in range(3)]; vy = v[1]; y0 = p[1]; yy = y; Y = y0 + vy * yy - g / 2 * yy * yy; nb = 0
        while Y < suelo and nb < 3 and bota:
            tc = (vy + math.sqrt(max(0, vy * vy + 2 * g * (y0 - suelo)))) / g; yy -= tc; vy = bota * (g * tc - vy); y0 = suelo; Y = y0 + vy * yy - g / 2 * yy * yy; nb += 1
            if vy < .4: Y = suelo; break
        if Y < suelo - .02: continue
        gi = y * (1 - .75 * min(1, nb / 3)); o.append(dict(k=k, p=r3([p[0] + v[0] * y * (1 - .15 * nb), max(Y, suelo), p[2] + v[2] * y * (1 - .15 * nb)]), r=[round(H(j, 1) * 6 + gi * 9, 2), round(H(j, 2) * 6 + gi * 6, 2), 0], s=round((s0 + (s1 if s1 is not None else 1.6 * s0) * H(j, sd + 12) ** 2) * min(1, (vida - y) / .18), 2)))
    return o
def sacude(s, t, t0, dx, dy, d=.55):
    y = t - t0
    if 0 <= y < d: s.fx.append(dict(t="sacude", dx=round(dx * math.exp(-y * 8) * math.sin(s.i * 2.6), 1), dy=round(dy * math.exp(-y * 8) * math.sin(s.i * 3.7), 1), z=round(1.1 * math.exp(-y * 8) * max(abs(dx) / 540, abs(dy) / 960), 4)))
def flare(s, t, t0, P, r=90, d=.25, l=5):
    y = t - t0
    if 0 <= y < d: s.fx.append(dict(t="flare", p=r3(P), r=round(r * (1 - y / d), 1), rot=.4, l=l))
def humo(s, t, t0, P, V, n, sd, d=1.4, s0=.4, s1=1.4, o=.8, disp=.6, k="humo3"):   # bocanada blanda que avanza, sube y se deshace
    y = t - t0
    if 0 <= y < d:
        u = y / d
        for j in range(n): s.ob.append(dict(k=k, p=r3([P[q] + V[q] * eo(u) * (.5 + H(j, sd + q)) + (H(j, sd + 5 + q) - .5) * disp * (.4 + u) + (.7 * u if q == 1 else 0) for q in range(3)]), s=round((s0 + s1 * eo(u)) * (.6 + .6 * H(j, sd + 8)), 2), o=round(o * (1 - u) ** 1.2, 2), spin=j))
def arco(t, a, b, A, B, h): u = (t - a) / (b - a); return [A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u + h * 4 * u * (1 - u), A[2] + (B[2] - A[2]) * u]
def keys_l(K, t):   # llaves con velocidad continua (Hermite monótono)
    n = len(K); T = [k[0] for k in K]; X = [k[1] for k in K]; d = [(X[i + 1] - X[i]) / (T[i + 1] - T[i]) for i in range(n - 1)]; m = [d[0]] + [0 if d[i - 1] * d[i] <= 0 else 2 * d[i - 1] * d[i] / (d[i - 1] + d[i]) for i in range(1, n - 1)] + [d[-1]]
    if t <= T[0]: return X[0] + m[0] * 0
    if t >= T[-1]: return X[-1] + d[-1] * 0
    i = max(j for j in range(n - 1) if T[j] <= t); h = T[i + 1] - T[i]; u = (t - T[i]) / h; return (2 * u ** 3 - 3 * u * u + 1) * X[i] + (u ** 3 - 2 * u * u + u) * h * m[i] + (3 * u * u - 2 * u ** 3) * X[i + 1] + (u ** 3 - u * u) * h * m[i + 1]
# ================= mundo (igual que escenario98.js) =================
X2 = 300; D0 = -1.55; ab = lambda x: 1 - ss(2.8, 3.6, abs(x)); FON = lambda x, w: .02 + 1.53 * (1 - ss(13, 13.95, abs(x))) + .65 * ss(.25, 1, w) * ab(x); zF = lambda x, w: -.55 - 3.35 * w * ab(x) * (1 + .03 * math.sin(x * 2.3 + 1) * w)
def pala(lado, dx, dy, r, lean=0, tierra=0, s=1.1, who="al"):   # la mano de «lado» coge el palo y la otra la empuñadura
    a = math.radians(r); g = (dx - .287 * s / 1.1 * math.sin(a), dy - .287 * s / 1.1 * math.cos(a)); A = M(who, dx, dy, lado, lean, front=1, s=1); B = M(who, *g, "R" if lado == "L" else "L", lean, front=1, s=1); o = dict(k="pala98", s=s, r=round(r - lean, 1)); o.update(dict(t=1) if tierra else {})
    return dict(L=A, R=B, oL=o) if lado == "L" else dict(L=B, R=A, oR=o)
def kv(K, t): return [keys([(k[0], k[1 + j]) for k in K], t) for j in range(len(K[0]) - 1)]
def corre(d, Hh=1.3, amp=1.05): lg, br = anda(d, amp, Hh); return lg, br
def saco(s, t, t0, d, A, B, h, r0, r1, k="saco3d", sc=1.0):   # un saco (o una tabla) que cae y se queda donde cae
    u = lin(t0, t0 + d, t); P = [A[i] + (B[i] - A[i]) * u for i in range(3)]; P[1] = A[1] + (B[1] - A[1]) * u * u + h * 4 * u * (1 - u); q = golpe(t, t0 + d, 9, 26) * .06; s.ob.append(dict(k=k, p=r3([P[0], P[1] + abs(q), P[2]]), r=r3(mix(r0, r1, u)), s=sc))
# ================= momentos =================
T_PAR = tw(0, "pared") - .06; T_TRI = tw(0, "trinchera…") - .04; T_TAN = tw(0, "tanque") - .12
T_SG = T0[1] - .40; T_AG = tw(1, "agarra") - .02; T_ES = tw(1, "«¡Es"); T_NOS = tw(1, "protege…") - .1; T_TU = tw(1, "tú") - .10; T_SU = ult(1) - .02
T_ASI = tw(2, "«Es"); T_NOCA = tw(2, "no") - .1; T_CABE = tw(2, "cabe.»") - .02
T_P = T0[3] - .62; T_P1 = T_P + 1.15; HB = [T_P1 + .05, tw(3, "todo") + .10, tw(3, "le") + .12, tw(3, "rebota.") + .22]; T_CRU = tw(3, "cruza"); T_PISA = tw(3, "pisa") - .1; T_RAY = tw(3, "raya.")
T_N = T0[4] - .34; T_PARA = tw(4, "noche.") + .20
T_R = T0[5] - .26; T_FAR = tw(5, "raro.") - .05; T_CAVA = tw(5, "Cava") + .06; T_AMA = tw(5, "amanecer…"); T_CAL = tw(5, "calle.") - .02
NB = 9; DB = (T_CAL - T_CAVA) / (NB - 1); BL = [T_CAVA + DB * j for j in range(NB)]
T_B = T0[6] - .42; T_ALB = tw(6, "«el") - .08; T_2 = tw(6, "«Albañil,"); T_VEN = tw(6, "ventana?»") - .06
T_SOL = T0[7] - .30; T_VT = T_SOL + .72; T_MIRA = tw(7, "mira") - .10; T_RIS = tw(7, "parte") - .10; T_PASO = tw(7, "«¡Nos")
T_CIE = T0[8] - .16; T_ARR = ult(8) - .10
C1 = T0[9] - .06; T_ZA0 = tw(9, "pasas") - .12; T_ZA = tw(9, "zancada.") - .02; T_PERO = tw(9, "Pero") - .1; T_SAL = tw(9, "ancho…") + .10; T_ACA = tw(9, "acabas") - .06
C2 = T0[10] - .24; T_TIE = tw(10, "tiembla.") - .25; T_COR = tw(10, "Todos") - .02; T_YEL = tw(10, "él") - .05; T_QUI = tw(10, "quita") + .16; T_PAL = tw(10, "palada") + .12
T_L = T0[11] - .62; T_MOR = tw(11, "morro…"); T_MED = tw(11, "asoma", 1) - .30; T_DEB = tw(11, "debajo") - .05; T_EQ = ult(11) + .12
T_CAE = T0[12] - .36; T_CRA = T0[12] + .02; T_VU = T_CRA - .03; T_CLA = tw(12, "clava") + .10; T_CUL = tw(12, "culo") - .10
T_RE = T0[13] + .12; T_PUE = tw(13, "sargento") - .12; T_ACE = tw(13, "acerca") - .20; T_LLA = tw(13, "llama"); T_NUD = tw(13, "nudillos:", 0, True); TOC = [T_NUD + .06, T_NUD + .28, T_NUD + .50]; T_PUES = tw(13, "«Pues"); T_FIN = ult(13)
# ================= la zanja y el tanque =================
def zanja(t):
    if t < T_CAVA: return 0
    if t < C2: return min(1, sum(eo((t - b) / .13) for b in BL) / NB)
    return .955 + .045 * eo((t - T_PAL) / .14)
def refu(t): return 0 if t < BL[1] else min(8, max(0, (t - BL[1] - .1) / (T_CAL - .1 - BL[1]) * 8))
ZT = [(T_P + .3, -20.9), (T_P1, -20.2), (T_CRU, -18.6), (T_RAY + .2, -15.7), (T_N + .55, -14.6), (T_PARA, -9.0)]; ZT2 = [(T_ARR, -9.0), (T_ARR + .4, -8.75), (C1 + .1, -7.6)]; ZT3 = [(C2, -8.0), (T_L, -6.9), (T_MOR, -5.95), (T_MED + .4, -5.45), (T_DEB, -4.55), (T_EQ, -3.93)]
P1 = (-.40, -3.66, .78); P2 = (-.67, -3.55, .95)
def tanque(t):
    """y, z, inclinación, metros de cadena, cañón, torreta, visor, trampilla"""
    ca, to, vi, tr = 0, 0, 0, 0; y = th = 0
    if t < T_P + .45: z = -9.0; to = keys([(0, .24), (.9, .18), (T_TAN - .1, .24), (T_TAN + .30, 0)], t); ca = keys([(0, -.14), (T_TAN + .1, -.10), (T_TAN + .55, .05), (T_SU, .02)], t); z += 0
    elif t < C1:
        z = keys_l(ZT, t) if t < T_PARA + .01 else keys_l(ZT2, t); th = .050 * math.exp(-((z + 19.25) / .42) ** 2) - .045 * math.exp(-((z + 14.75) / .45) ** 2) + .05 * golpe(t, T_PARA - .06, 3.2, 9) - .022 * hop((t - T_ARR) / .6); y = -.04 * math.exp(-((z + 17) / 1.2) ** 2)
        vi = keys([(T_MIRA, 0), (T_MIRA + .22, 1.78), (T_MIRA + .34, 1.62), (T_MIRA + .44, 1.68), (T_CIE, 1.68), (T_CIE + .12, 0)], t); ca = .03 * golpe(t, T_PARA - .02, 3, 11); to = .22 * ss(T_N + .6, T_PARA + .4, t) * 0
    else:
        z = keys_l(ZT3, t); ca = 0
        if t >= T_EQ:
            u = t - T_EQ; D = T_CAE - T_EQ; q = u / D; th = .015 + .095 * ss(0, .42, q) - .060 * ss(.45, .72, q) + .085 * ss(.76, 1.0, q); m = -.03 - .05 * ss(0, 1, q); y = m * math.sin(th); z = -3.95 - m * math.cos(th)
            if t >= T_CAE:
                u = lin(T_CAE, T_CRA, t) ** 2.1; y, z, th = mix([y, z, th], P1, u); ca = .30 * u
            if t >= T_CRA: q = golpe(t, T_CRA, 7, 24); k = lin(T_CLA - .10, T_CLA + .12, t) ** 1.6; y, z, th = mix(P1, P2, k); th -= .05 * abs(q) * (1 - k); th += .035 * golpe(t, T_CLA + .12, 3.0, 13); th += (-.075 * hop((t - T_CRA - .48) / .32) + .03 * golpe(t, T_CRA + .80, 7, 26)) * (1 - k); ca = .30 + .05 * k
        tr = keys([(TOC[2] + .1, 0), (T_FIN + .12, 0), (T_FIN + .34, .30), (T_FIN + .52, .24)], t) + sum(.07 * hop((t - a) / .13) for a in TOC)
    mov = abs(vel(t)); y += .010 * math.sin(z * 11) * min(1, mov * 2); th += .006 * math.sin(z * 7.3) * min(1, mov * 2)
    return y, z, th, ca, to, vi, tr
def vel(t):
    if t < T_P + .45 or T_PARA < t < T_ARR or t > T_EQ: return 0
    f = (lambda x: keys_l(ZT, x)) if t < T_PARA else (lambda x: keys_l(ZT2, x)) if t < C1 else (lambda x: keys_l(ZT3, x)); return (f(t + .03) - f(t - .03)) / .06
_E = [(T_EQ, 0), (T_EQ + .35, .9), (T_CAE, 1.5), (T_CRA, 2.6), (T_CUL, 5.0), (T_RE + 1.0, 6.2), (T_RE + 1.6, 6.3)]
def metros(t): z = tanque(t)[1]; return round((z + 22 if t < T_EQ else 18.07 + keys_l(_E, t)), 3)      # en el aire, las cadenas siguen girando y se van parando
def TK(p, t): y, z, th = tanque(t)[:3]; return [p[0], y + p[1] * math.cos(th) - p[2] * math.sin(th), z + p[1] * math.sin(th) + p[2] * math.cos(th)]
def tiembla(t):   # cuánto tiembla el suelo: crece según se acerca
    if visto(t, T_P1 - .3, T_N + .3): return .45
    if visto(t, T_N + .3, T_PARA): return .8
    if visto(t, T_ARR, C1): return .8
    if visto(t, C2, T_EQ): return .35 + .65 * ss(T_TIE - .1, T_TIE + .4, t)
    return 0
def V7(*a): return list(a)
def dr(a, b, t0, t1): return lambda t: mix(a, b, ss(t0, t1, t))
def rig(t): return .026 * N(t * 1.25, 1), .022 * N(t * 1.05, 5)
# ================= cámara =================
CA = [-.25, .15, 5.62, .02, -.13, -4, 43]; CB = [.90, .15, 7.0, -.26, -.20, -4, 40]; CC = [-.05, .0, 5.6, .42, -.30, -4, 43]; CP = [19.2, 2.75, -13.4, 0, .02, -16.75, 38]; CN = [.3, .45, 6.1, .0, -.35, -4.6, 45]
C8 = [-2.05, .35, -2.30, .75, -1.20, -2.05, 60]; C7 = [.03, -.62, 5.75, .05, -.80, -4, 48]; C9 = [.62, 1.62, -3.95, .03, 1.80, -7.5, 36]; C10 = [1.05, .42, -2.9, .20, 1.15, -8, 56]
C13 = [-.6, -.45, 4.6, .5, -.42, -4, 50]; C14 = [10.6, 8.5, -4.1, 0, -.75, -4.5, 66]; C15 = [.35, -1.95, .05, .05, .25, -3.2, 70]; C16 = [.35, -1.95, .10, .05, .45, -2.6, 71]; C18 = [7.9, 4.4, .10, 2.1, -1.10, -1.10, 60]; C18b = [3.0, .55, -.05, .05, -1.45, -.60, 50]; C18c = [6.15, 1.80, 2.95, 1.75, -.62, -3.6, 57]; C18d = [2.24, -.48, -3.62, 2.66, -1.00, -.30, 65]
C19 = [.66, 1.30, 4.6, .56, .62, -2.0, 46]; C19b = [.38, 1.75, 2.75, .30, 1.50, -1.2, 44]; C19c = [.61, 1.76, 2.20, .65, 1.59, -.5, 49]; C19d = [1.00, 1.66, 2.95, 1.04, 1.42, -.5, 43]
def cam_ch(t): x = keys([(C1, X2 - 1.98), (T_ZA0 - .3, X2 - 1.85), (T_ZA + .1, X2 - 1.15), (T_PERO, X2 - .95), (T_SAL, X2 + .55), (T_ACA + .1, X2 + 1.30), (T_ACA + .55, X2 + 1.33), (T_ACA + 1.1, X2 + 1.55)], t); return [x + .1, 1.15, 4.3 + .15 * ss(T_ACA, T_ACA + .3, t), x, .17, -1, 42]
def mv(c, *d): return [a + b for a, b in zip(c, d)] + c[len(d):]
def cam6(t):   # de noche, a su lado: baja al foso y le sigue según avanza
    w = lin(T_CAVA, T_CAL, t); z = .28 - 3.0 * w; q = ss(T_CAVA - .5, T_CAVA + .3, t); return [-2.35, .55 - .30 * q, -.24 - 1.75 * w, .45, -1.05 - .22 * w, z + .10 - .32 * q, 53]
def cam8(t):   # amanece: pegada a él mientras avanza; al acabar gira hacia la calle nueva y el sargento
    z = max(-2.95, .45 - 3.35 * lin(T_CAVA, T_CAL, t)); p = ss(T_CAL - .18, T_CAL + .48, t); q = ss(T_AMA, T_B, t); return [-1.75 - .55 * p + .12 * q, .10 + .25 * p, z + .30 + .1 * q, .35 + .75 * p, -1.56 + .16 * p, z + 1.55 * p, 55]
PL = [(-9, .1, lambda t: mv(CA, *kv([(0, 0, 0, 0, 0, 0), (T_PAR, .10, .02, -.05, .10, .02), (T_TRI + .3, .02, .03, -.12, .02, .03), (T_TRI + 1.5, -.12, .04, -.20, -.18, .05), (T_SG, .20, .06, -.20, .14, .07)], t))),
 (T_SG + .02, .62, dr(CB, mv(CB, -.05, 0, -.35), T_SG, T0[2])),
 (T0[2] - .30, .60, dr(CC, mv(CC, .05, .04, -.30), T0[2], T_P)),
 (T_P, 1.15, dr(mv(CP, .3, .1, 0, 0, 0, -1.45), mv(CP, -.5, -.1, .1), T_P1 - .2, T_RAY)),
 (T_N, 1.20, dr(CN, mv(CN, 0, -.03, -.35), T_N + 1, T_R)),
 (T_R, 1.10, cam6),
 (T_AMA - .35, 1.45, cam8),
 (T_B, 1.05, dr(C7, mv(C7, .05, 0, -.25), T_B + .6, T_SOL)),
 (T_VT, 1.22, dr(C9, mv(C9, -.10, .02, -.45), T_VT + 1, T_CIE)),
 (T_CIE + .06, .62, dr(C10, mv(C10, .0, .0, .25, 0, .10, 0, 4), T_CIE + .5, C1)),
 (C1, 0, cam_ch),
 (C2, 0, dr(C13, mv(C13, .02, .05, -.25), C2, T_L)),
 (T_L, 1.0, dr(C14, mv(C14, -.4, -.3), T_L + .8, T_MED)),
 (T_MED, 1.10, dr(C15, C16, T_DEB, T_CAE)),
 (T_VU, .92, dr(C18, mv(C18, .1, .1), T_CRA + .6, T_CLA)),
 (T_CLA - .62, .84, dr(C18b, mv(C18b, .25, .25, -.30, 0, .25, 0), T_CLA, T_CLA + 1.1)),      # el cañón hundido en el barro
 (T_CLA + .70, 1.05, dr(C18c, mv(C18c, .02, -.06, -.12), T_CLA + 1.6, T_CUL + .3)),   # desde el pasillo: ellos mirando y el culo del tanque en alto, con la rueda girando sola
 (T_CUL + .10, .95, dr(C18d, mv(C18d, .05, .02, .22), T_CUL + 1.1, T_PUE)),   # baja a los nuestros
 (T_PUE - .12, 1.05, dr(C19, mv(C19, 0, .12, -.25, 0, .12), T_PUE + .8, T_LLA + .9)),
 (T_LLA + 1.0, .95, dr(C19b, mv(C19b, 0, 0, -.12), T_NUD - .2, T_NUD + .6)),
 (T_PUES - .24, .50, dr(C19c, mv(C19c, .0, .0, -.12), T_PUES + .2, T_FIN)),
 (T_FIN - .22, .60, dr(C19d, mv(C19d, .02, .0, -.12), T_FIN + .3, TOT))]
def ang(v): d = [v[3] - v[0], v[4] - v[1], v[5] - v[2]]; return v[:3], math.atan2(d[0], -d[2]), math.atan2(d[1], math.hypot(d[0], d[2])), v[6]
def funde(A, B, k, k2, largo=False):   # se mueve el sitio y gira la vista por el camino corto (nunca pasa por «mirar a sus pies»)
    a, ya, pa, fa = ang(A); b, yb, pb, fb = ang(B); dy = (yb - ya + pi) % (2 * pi) - pi; dy += 2 * pi if largo else 0; y = ya + dy * k2; q = pa + (pb - pa) * k2; p = mix(a, b, k); return [p[0], p[1], p[2], p[0] + math.sin(y) * math.cos(q) * 5, p[1] + math.sin(q) * 5, p[2] - math.cos(y) * math.cos(q) * 5, fa + (fb - fa) * k]

SUBE = {T_P: 2.6, T_N: 1.6, T_R: .5, T_B: .8, T_VT: .9, T_L: 1.0, T_MED: .5, T_PUE - .12: 1.9, T_CUL + .10: .9, T_CLA - .62: .9, T_CLA + .70: 1.5}
GIRO = {T_R: (.35, 1), T_B: (0, .62), T_L: (.42, 1), T_P: (0, .95), T_VT: (.1, 1), T_VU: (.12, .95), T_CUL + .10: (0, .74)}
LARGO = {T_P, T_PUE - .12}
def camara(t):
    i = max(j for j, p in enumerate(PL) if p[0] <= t); v = PL[i][2](t); j = i; pend = []
    while j > 0 and PL[j][1] > 0 and t < PL[j][0] + PL[j][1]: pend.append(j); j -= 1
    if pend:
        v = PL[j][2](t)
        for q in reversed(pend):
            a, d, f = PL[q]; u = lin(a, a + d, t); sm = lambda u: u * u * u * (u * (6 * u - 15) + 10); g = GIRO.get(a, (0, 1)); v = funde(v, f(t), sm(u), sm(lin(g[0], g[1], u)), a in LARGO); v[1] += SUBE.get(a, 0) * math.sin(pi * u) ** 2; v[4] += SUBE.get(a, 0) * math.sin(pi * u) ** 2
    w, h = rig(t); k = tiembla(t) * .010; w += k * math.sin(t * 71); h += k * math.sin(t * 83 + 1); return [v[0] + w, v[1] + h, v[2]], [v[3] + w * .6, v[4] + h * .6, v[5]], v[6]
VIAJES = [(a, d) for a, d, _ in PL if d >= .9]
CAM = None; GOLPES = []
class S: pass
exec(open(os.path.join(AQUI, "escenas98.py")).read())
def noche_k(t): return ss(T_N + .15, T_PARA - .1, t) * (1 - ss(T_AMA - .1, T_CAL + .3, t) * .62 - ss(T_B, T_2, t) * .18 - ss(T_SOL - .05, T_SOL + .75, t) * .20)
def animo(t):
    if C1 <= t < C2: return "lluvia98"
    if t >= C2: return "alba98"
    if t < T_P + .2: return "ocaso98"
    if t < T_P + 1.0: return ["ocaso98", "ocasoB98", round(ss(T_P + .2, T_P + 1.0, t), 4)]
    k = round(noche_k(t), 4)
    if t < T_R: return "ocasoB98" if k == 0 else "luna98" if k == 1 else ["ocasoB98", "luna98", k]
    return "luna98" if k == 1 else "alba98" if k == 0 else ["luna98", "alba98", round(1 - k, 4)]
def frame(i):
    global CAM
    t = i / FPS; s = S(); s.i = i; s.t = t; s.ch, s.fx, s.bg, s.ob, s.hide, s.offs, s.rot, s.sc, s.pos = [], [], [], [], [], {}, {}, {}, {}; s.vela = None; s.velaI = None; s.ex = {}
    p, l, f = camara(t); CAM = list(p) + list(l) + [f]
    if C1 <= t < C2: charco(t, s)
    else: tanq(t, s); derriba(t, s); mirones(t, s); parada(t, s); cava(t, s); burla(t, s); chofer(t, s); temblor(t, s); panza(t, s); caida(t, s); asoman(t, s); remate(t, s)
    corte = p[2] > .75 and t < T_CRA and not C1 <= t < C2 and l[2] < p[2]
    s.hide += ["atr_"] if corte else []; s.hide += ["pf", "sf"] if t > T_R + .4 else []
    if C1 - .3 < t < C2: s.hide += ["agua"]
    if visto(t, T_R + .4, T_B + .5): s.hide += ["bandera"]      # el mástil se cruzaba por delante de la cámara
    for a, d in VIAJES:
        if abs(a - T_AMA + .35) < .01: continue      # su cara es lo principal: sin desenfoque
        if a < T_VU + .01 and visto(t, a + .1, a + d - .1): s.fx.append(dict(t="zoomb", k=round(.13 * hop((t - a - .1) / (d - .2)), 3), x=540, y=880))
    for c in (C1, C2):
        if visto(t, c, c + .13): s.fx.append(dict(t="barrido", dx=round(460 * (1 - (t - c) / .13))))
    y, z, th, ca, to, vi, tr = tanque(t); s.pos["tanque"] = [0, y, z]; s.rot["tanque"] = [th, 0, 0]; nk = 0 if C1 <= t < C2 or t >= C2 else noche_k(t)
    if nk > .02:
        for c in s.ch: c["tint"] = f"rgba(24,52,150,{.32 * nk:.3f})"
    o = dict(t=round(t, 3), mood=animo(t), p=r3(p), l=r3(l), fov=round(f, 3), chars=[c for c in s.ch if c], fx=s.fx, bgfx=s.bg, obj3=s.ob, hide=s.hide, offs={k: r3(v) for k, v in s.offs.items()}, rot={k: r3(v) for k, v in s.rot.items()}, sc=s.sc, pos={k: r3(v) for k, v in s.pos.items()}, zanja=round(zanja(t), 4), ref=round(refu(t), 3), corte=int(corte), rueda=metros(t), visor=round(vi, 3), canon=round(ca, 4), torre=round(to, 4), trampa=round(tr, 3), escala=int(t < T_P + .5), puesto=int(visto(t, T_P + .2, T_N + .95)), onda=round(tiembla(t), 2), **s.ex)
    if s.vela: o["vela"] = r3(s.vela); o["velaI"] = s.velaI or 1
    return o
# ================= ningún cambio de postura en un solo fotograma =================
UMB0 = [150] * 4 + [3.5] + [6] * 3 + [.16] * 3; UMBC = [250] * 4 + [12] + [10] * 3 + [.16] * 3   # con la actuación escrita (cad) los golpes rápidos son a propósito: solo se liman los saltos de verdad
def _vec(c): p = c["pose"]; return p["L"]["d"] + p["R"]["d"] + [c.get("lean", 0)] + list(c.get("head", [0, 0, 0])) + list(c["foot"])
def suaviza(Fs):
    E = {}; n = 0
    for i, s in enumerate(Fs):
        vivos = set()
        for c in s["chars"]:
            if "pose" not in c: continue
            UMB = UMBC if "cad" in c else UMB0; k = c["id"]; vivos.add(k); v = _vec(c); e = E.get(k)
            if e is None: E[k] = dict(v=v, vel=[0] * 11, off=[(0, 0, 1)] * 11); continue
            sal = [0] * 11
            for j in range(11):
                res = v[j] - (e["v"][j] + e["vel"][j])
                if abs(res) > UMB[j]: o0, a0, m0 = e["off"][j]; rest = o0 * (1 - ss(0, m0, a0 + 1)) if o0 else 0; e["off"][j] = (rest - res, 0, 6 if abs(res) > 2 * UMB[j] else 4); n += 1
                o, a, m = e["off"][j]; a += 1; sal[j] = v[j] + (o * (1 - ss(0, m, a)) if a < m and o else 0); e["off"][j] = (o, a, m) if a < m else (0, 0, 1)
                e["vel"][j] = max(-UMB[j], min(UMB[j], v[j] - e["v"][j])) * .6 if abs(res) <= UMB[j] else 0
            e["v"] = v
            if sal != v: p = c["pose"]; p["L"]["d"] = [round(sal[0], 1), round(sal[1], 1)]; p["R"]["d"] = [round(sal[2], 1), round(sal[3], 1)]; c["lean"] = round(sal[4], 2); c["head"] = [round(x, 2) for x in sal[5:8]]; c["foot"] = r3(sal[8:11])
        for k in list(E):
            if k not in vivos: del E[k]
    print("suavizados", n, file=sys.stderr); return Fs
def todos():
    Fs = suaviza([frame(i) for i in range(round(TOT * FPS))]); d = tempfile.mkdtemp(); a, b = d + "/a.json", d + "/b.json"; json.dump(dict(F=Fs, golpes=GOLPES, HH=HH, SHY=SHY, LEGS=LEGS), open(a, "w"))
    subprocess.run(["node", os.path.join(AQUI, "mueve98.js"), a, b], check=True); return json.load(open(b))
if __name__ == "__main__":
    m = sys.argv[1]
    if m == "frames":      # frames [fV_ya_pintado.json]: los fotogramas que solo cambian en un pelo la inercia de pluma o bigote (< 1°) se dejan IDÉNTICOS a los ya pintados, para no repintarlos
        T_ = todos(); B = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else []; J = json.loads(json.dumps(T_))
        sin = lambda f: json.dumps({**f, "chars": [{k: v for k, v in c.items() if k != "vida"} for c in f["chars"]]}); vi = lambda f: [v for c in f["chars"] for v in (c.get("vida") or {}).values()]
        for i in range(min(len(J), len(B))):
            if J[i] != B[i] and sin(J[i]) == sin(B[i]):
                a, b = vi(J[i]), vi(B[i])
                if len(a) == len(b) and all(x == y or isinstance(x, (int, float)) and abs(x - y) < 1 for x, y in zip(a, b)): T_[i] = B[i]
        print(json.dumps(T_))
    elif m == "words": print(json.dumps(WORDS, ensure_ascii=False))
    elif m == "plan": print("TOT", TOT, "cortes", round(C1, 2), round(C2, 2)); [print(l + 1, round(a, 2), LINES[l][0][:50]) for l, a in enumerate(T0)]; print({k: (round(v, 2) if not isinstance(v, list) else [round(x, 2) for x in v]) for k, v in globals().items() if k.startswith("T_") and k != "T_"})
    elif m == "key": T_ = todos(); print(json.dumps([dict(T_[min(len(T_) - 1, round(float(x) * FPS))], name=f"t{float(x):05.2f}") for x in sys.argv[2].split(",")]))
