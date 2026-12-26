# video100.py — VÍDEO ENTERO del 100 «El barco torcido» (sin voz: tiempos provisionales; con voz, voz100.json = [[ini, fin, palabra, línea]…]).
# python3 video100.py frames|words|key "t1,t2"|plan     (los fotogramas pasan solos por mueve100.js: miradas, inercia, cascos y codos)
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
 ("Este marinero llena de agua su propio barco… con un acorazado disparándoles.", 4.0, {}, .26),
 ("Su capitán, con el agua por las rodillas: «¿Nos hundes tú… para ahorrarles las balas?»", 4.5, {}, .26),
 ("Él pinta una raya en la pared: «Cuando la lámpara toque la raya… disparad.»", 4.1, {}, .26),
 ("Un cañonazo les arranca la chimenea. Los nuestros responden… ¡plof! No llegan.", 4.0, {5: .16, 8: .22, 9: .25}, .26),
 ("Y él, a lo suyo. Manda a toda la tripulación a la misma barandilla… y al cocinero, con la olla.", 5.0, {4: .10}, .46),
 ("Ya le llaman «el fontanero». «Fontanero, ¡que entra agua!»", 2.9, {4: .08}, .66),
 ("El barco se tuerce. Se va el piano… y la lámpara se acerca a la raya.", 3.9, {3: .38, 7: .66}, .42),
 ("Enfrente, el capitán enemigo guarda los prismáticos: «¡Se hunden solos!» Para los motores… y pide la merienda.", 5.4, {9: .12}, .32),
 ("Verás: con una pistola de agua, si apuntas recto, te quedas corto. Si la levantas… mojas al vecino.", 5.4, {11: .12, 14: .18}, .34),
 ("Nuestros cañones ya no se levantan más. Así que el fontanero… levanta ese lado del barco.", 4.3, {6: .08, 10: .08}, .34),
 ("Falta un dedo… medio dedo… y la lámpara toca la raya.", 3.1, {2: .28, 4: .32}, .85),
 ("¡BUM! La bala sube… sube… y el capitán enemigo deja de masticar.", 3.5, {0: .28, 3: .15, 4: .40}, .20),
 ("Le cae en toda la merienda. Y ahora el que se hunde… es él.", 3.2, {5: 1.35, 10: .12}, .85),
 ("Y el nuestro, agarrado a la puerta: «Muy bien, fontanero. Ahora… ponlo recto.»", 4.2, {}, .16)]
def reparte(txt, t0, d, l, pa):
    ws = txt.split(); peso = [len(re.sub(r"\W", "", w)) ** .75 + 1.1 + (2.6 if w[-1] in "….:»" or w.endswith("!»") else 1.2 if w[-1] in ",?" else 0) for w in ws]; k = d / sum(peso); out = []; t = t0
    for j, (w, p) in enumerate(zip(ws, peso)): out.append([round(t, 3), round(t + p * k * .92, 3), w, l]); t += p * k + pa.get(j, 0)
    return out, t
WORDS = []; T0 = []; t = .12
AL = os.path.join(AQUI, "voz100.json")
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
HH = dict(ft=1.32, cq=1.38, mg=1.34, mk=1.36, cc=1.32, ee=1.38, kw=1.36, np=.98, vz=1.32)
_H = dict(ft=(790, 660), cq=(880, 720), mg=(780, 640), mk=(780, 820), cc=(800, 640), ee=(820, 630), kw=(800, 790), np=(600, 420), vz=(780, 660)); SHY = {w: (2294 - h - p, 2304 - h - p) for w, (h, p) in _H.items()}   # hombros: medidas.h y medidas.pierna (chars100_2d.js)
LEGS = {w: h + p - 1034 for w, (h, p) in _H.items()}   # el cuerpo gira por la cadera, que está LEGS más alta que en el dibujo base
SUB = {w: 0 for w in HH}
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
def HP(foot, dx, dy, lean=0, z=.06, who="ft"):   # punto del mundo pegado al cuerpo (dx derecha de cámara, dy altura), siguiendo la inclinación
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
# ================= el barco =================
X2 = 1000; FB, FS, FC = -1.45, 1.50, 3.95      # suelos del barco: bodega, sala, cubierta
# ---- momentos ----
T_EXP = 1.20; T_F2 = 2.70
T_CAE1 = T0[1] - .10; T_NOS = tw(1, "«¿Nos") - .05; T_TU = tw(1, "tú…"); T_AHO = tw(1, "ahorrarles") - .15; T_BAL = tw(1, "balas?»")
T_PIN = tw(2, "pinta") - .02; T_PARE = tw(2, "pared:") - .1; T_LAM1 = tw(2, "lámpara") + .02; T_TOQ = tw(2, "toque") + .16; T_DISP = tw(2, "disparad.»") - .04
T_CAN = tw(3, "cañonazo") - .02; T_ARR = tw(3, "arranca") + .02; T_NUE = tw(3, "nuestros") - .1; T_RESP = tw(3, "responden…") + .02; T_PLOF = tw(3, "¡plof!") - .02; T_NOLL = tw(3, "No")
T_SUYO = tw(4, "suyo.") - .10; T_MAN = tw(4, "Manda") - .02; E1 = tw(4, "tripulación") - .05; E2 = tw(4, "barandilla…") - .22; T_COC = tw(4, "cocinero,") - .55; E3 = tw(4, "olla.") - .05
T_FON = tw(5, "«el") - .05; T_FON2 = tw(5, "«Fontanero,"); T_ENT = tw(5, "¡que"); T_AG = tw(5, "agua!»"); E4 = T_AG + .22
E5 = T0[6] - .06; T_TUE = tw(6, "tuerce."); E6 = tw(6, "va") - .22; T_PIA = tw(6, "piano…") + .10; T_LAM2 = tw(6, "lámpara") - .10; T_ACE = tw(6, "acerca")
T_ENF = T0[7]; T_GUA = tw(7, "guarda"); T_HUN = tw(7, "«¡Se"); T_SOL = tw(7, "solos!»"); T_PARM = tw(7, "Para") + .05; T_MOT = tw(7, "motores…"); T_PID = tw(7, "pide") - .02; T_MER = tw(7, "merienda.") - .08
C1 = T0[8] - .08; T_REC = tw(8, "recto,") - .35; T_COR = tw(8, "corto.") - .12; T_LEV = tw(8, "levantas…") - .22; T_MOJ = tw(8, "mojas") - .02; T_VEC = tw(8, "vecino.")
C2 = T0[9] - .10; T_TOP1 = tw(9, "ya") - .02; T_TOP2 = tw(9, "más.") - .10; T_ASI = tw(9, "Así"); E7 = tw(9, "levanta") + .04; T_ESE = tw(9, "ese")
T_UN = tw(10, "un") - .05; T_DEDO = tw(10, "dedo…"); E8 = tw(10, "medio") - .14; T_MEDIO = tw(10, "medio"); T_YLA = tw(10, "y"); E9 = tw(10, "toca") - .18; T_TOCA = E9 + .28; T_FINR = ult(10)
T_BUM = T0[11] - .02; T_SUB = tw(11, "sube…"); T_SUB2 = tw(11, "sube…", 1); T_AP = T_SUB2 + .20; T_YEL = tw(11, "y"); T_DEJA = tw(11, "deja") - .05; T_MAS = tw(11, "masticar.")
T_CAE = tw(12, "cae") + .02; T_MERI = tw(12, "merienda.", 0, True); T_BUM2 = tw(12, "Y") - .22; T_HUND = tw(12, "hunde…"); T_EL = tw(12, "él.")
T_V = T0[13] - .95 + .20; T_PUE = tw(13, "puerta:"); T_MUY = tw(13, "«Muy"); T_AHORA = tw(13, "Ahora…"); T_PON = tw(13, "ponlo"); T_FIN = ult(13)
# ---- la inclinación: solo crece, a golpes (cruje, cede, se pasa y se asienta) ----
ESC = [(E1, 1.5), (E2, 2.0), (E3, 2.5), (E4, 3.0), (E5, 2.5), (E6, 2.5), (E7, 3.5), (E8, 1.8), (E9, 1.7)]      # 0 → 1,5 → 3,5 → 6 → 9 → 11,5 → 14 → 17,5 → 19,3 → 21
def cede(u): return 0 if u < 0 else (u / .28) ** 1.8 if u < .28 else 1 + .15 * math.exp(-(u - .28) * 5) * math.sin((u - .28) * 14)
def tiron(t, t0, A, k=2.4, w=7.5): u = t - t0; return A * math.exp(-k * u) * math.sin(w * u) if u > 0 else 0
def esc(t):
    if C1 <= t < C2: return 0
    e = sum(g * cede(t - a) for a, g in ESC); return e + tiron(t, T_EXP, 5.5, 2.0, 6.5) + tiron(t, T_ARR, 1.6) + tiron(t, T_FIN + .55, 2.6, 2.0, 5) + 4.0 * cede(t - T_FIN - .52) + tiron(t, T_PIA + .18, .8, 2.8, 6.5) + tiron(t, T_BUM, 3.0, 2.6, 7) + (tiron(t, T_RESP + .06, .8) if t > T_RESP else 0)
def escs(t): return sum(esc(max(C2, t + d) if t >= C2 else min(C1 - .001, t + d) if t < C1 else t + d) for d in (-.3, -.2, -.1, 0, .1, .2, .3)) / 7 - tiron(t, T_EXP, 1.5, 2.0, 6.5)      # suave: por aquí va la cámara
def hunde(t): return .03 * sum(cede(t - a) for a in (E1, E2, E3)) + .10 * abs(tiron(t, T_BUM, 1, 3, 6)) + .04 * tiron(t, T_EXP, 1, 2, 6)
ES = 0; HU = 0
def Be(x, y, z, e, h=0): c, s = math.cos(math.radians(e)), math.sin(math.radians(e)); return [x * c - y * s, x * s + y * c - h, z]
def B(x, y, z): return Be(x, y, z, ES, HU)        # DEL BARCO AL MUNDO, tal como está en este fotograma
def Bi(P): c, s = math.cos(math.radians(ES)), math.sin(math.radians(ES)); y = P[1] + HU; return [P[0] * c + y * s, -P[0] * s + y * c, P[2]]
def EN(x, y, z): c, s = math.cos(.30), math.sin(.30); return [50 + x * c + z * s, y, -138 - x * s + z * c]      # del acorazado al mundo
def agua(t): return keys([(0, -1.16), (T0[1], -1.00), (T0[2], -.96), (T0[5], -.92), (E4 + .5, -.88), (E6 + .5, -.76), (T0[9], -.66), (T0[10], -.56), (T_BUM, -.52)], t) + .10 * abs(tiron(t, T_EXP, 1, 1.6, 8)) + .03 * tiron(t, E4, 1, 2, 9)
def lamp(t):   # balanceo de la lámpara (grados; negativo = hacia la raya): le da un toque el fontanero, y cada crujido la mueve
    v = sum(tiron(t, a + .05, 4.5, 2.2, 4.6) for a, g in ESC if a not in (E8, E9)); u = t - T_LAM1; v += tiron(t, T_ARR, 8, 1, 4) + tiron(t, T_PIA + .2, -9, 2.2, 4.6)
    if u > 0: v += -13.5 * math.sin(3.75 * u) * math.exp(-.35 * u) if u < .42 else (-13.5 * math.exp(-.147) * math.exp(-1.6 * (u - .42)) * math.cos(4.4 * (u - .42)))
    v += -6.5 * hop((t - T_ACE + .05) / .55) * math.exp(-max(0, t - T_ACE)) - 3 * hop((t - T_ACE - .62) / .4) if t < T0[7] else 0      # se acerca a la raya, a golpecitos
    return v * (1 - ss(E7 + .8, T_UN + .2, t)) + 1.4 * tiron(t, E8, 1, 5, 12) + (.10 + .30 * lin(T_UN, E8, t)) * math.sin(t * 43) * visto(t, T_UN - .1, E8 + .2)
def corre(d, Hh=1.3): return anda(d, 1.0, Hh)
def bar(s, who, x, y, z, face, L, R, n=1, mi=None, **k):   # personaje EN EL BARCO: pies en la cubierta inclinada (la pendiente la pone mueve100.js, después de cuerpo)
    f = B(x, y, z); k.setdefault("pend", round(ES, 3)); k.setdefault("esc", round(ES, 2)); k.setdefault("noShadow", 1); s.ch.append(PH(who, f, face, L, R, n, mi, **k)); return f
XR = -.612; YR = 3.40; ZR = -3.095     # la raya
def LP(): a = math.radians(-ES + lamp(NT)); return [.15 + 1.30 * math.sin(a), 3.78 - 1.30 * math.cos(a), -2.88]    # borde de abajo de la lámpara, en el barco
NT = 0
RUE = [-1.55, -.72, -1.67, .62]; TUB = [-.39, -.72, -1.69]
_BO = [-.54, .50]; BOQ = [[min(.27, _BO[0] + math.cos(i / 26 * 2 * pi) * r * 1.22), _BO[1] + math.sin(i / 26 * 2 * pi) * r * .98, -3.20] for i in range(26) for r in [(.66 if i % 2 else .57) * (1 + .08 * math.sin(i * 2.7) + .04 * math.sin(i * 5))]]
# ---- la bala del momento especial ----
MUZ = Be(1.95 + 3.30, 3.95 + .76 + .76, -2.12, 21); DIA = EN(5.5, 5.0, 2.75); HB = 46
def bq(t):
    if t < T_AP: return .5 * eo((t - T_BUM) / (T_AP - T_BUM), 2.3) * lin(T_BUM - .04, T_BUM + .66, t) ** 3.2      # sale de la boca del cañón despacio (se la ve) y pega el acelerón
    if t < T_AP + .30: return .5 + .012 * (t - T_AP) / .30
    return .512 + .488 * lin(T_AP + .30, T_CAE, t) ** 2.0
T_SW = round((T_BUM + .70) * FPS) / FPS      # dentro de la nube (todo blanco): hasta aquí, el mundo está girado para que el acorazado quede a la DERECHA, en la línea del cañón
D_AZ = math.radians(90 - 11.46) - math.atan2(DIA[0] - MUZ[0], MUZ[2] - DIA[2])
def gira(P, s=1): c, n = math.cos(s * D_AZ), math.sin(s * D_AZ); x, z = P[0] - MUZ[0], P[2] - MUZ[2]; return [MUZ[0] + x * c - z * n, P[1], MUZ[2] + x * n + z * c]
CANA = [math.cos(math.radians(34)) * math.cos(.20), math.sin(math.radians(34)), -math.cos(math.radians(34)) * math.sin(.20)]
def bp0(q): return [MUZ[0] + (DIA[0] - MUZ[0]) * q, MUZ[1] + (DIA[1] - MUZ[1]) * q + 4 * HB * q * (1 - q), MUZ[2] + (DIA[2] - MUZ[2]) * q]
def bp(q): P = gira(bp0(q)); P = mix([MUZ[i] + CANA[i] * 220 * q for i in range(3)], P, ss(.0, .11, q)); return P if NT < T_SW else gira(P, -1)      # primero recta, por donde apunta la caña; luego, su curva
def SCR(c, sx, sy, z): p, f, r, u, k = base(c); return [p[i] + f[i] * z + r[i] * (sx - 540) * z / k - u[i] * (sy - 960) * z / k for i in range(3)]      # punto del mundo que cae en (sx, sy) de la pantalla, a z metros
def bd(q): a, b = bp(q - .004), bp(q + .004); d = [b[i] - a[i] for i in range(3)]; n = math.sqrt(sum(v * v for v in d)); return [v / n for v in d]
def giroY(d, sp=0):   # giro de Euler (XYZ) que lleva el eje y del proyectil a la dirección d, girado sp sobre sí mismo
    u = d; a = [1, 0, 0] if abs(u[0]) < .9 else [0, 0, 1]; k = sum(p * q for p, q in zip(a, u)); x = [p - k * q for p, q in zip(a, u)]; n = math.sqrt(sum(v * v for v in x)); x = [v / n for v in x]; z = [x[1] * u[2] - x[2] * u[1], x[2] * u[0] - x[0] * u[2], x[0] * u[1] - x[1] * u[0]]
    c, s = math.cos(sp), math.sin(sp); X = [c * p - s * q for p, q in zip(x, z)]; Z = [s * p + c * q for p, q in zip(x, z)]; m13, m23, m33, m12, m11 = Z[0], Z[1], Z[2], u[0], X[0]; return r3([math.atan2(-m23, m33), math.asin(max(-1, min(1, m13))), math.atan2(-m12, m11)])
def V7(*a): return list(a)
def dr(a, b, t0, t1): return lambda t: mix(a(t) if callable(a) else a, b(t) if callable(b) else b, ss(t0, t1, t))
def cb(x, y, z, lx, ly, lz, f): return lambda t: (lambda e: Be(x, y, z, e, hunde(t) * .6) + Be(lx, ly, lz, e, hunde(t) * .6) + [f])(escs(t))   # cámara que acompaña al barco (sin ladearse)
def kc(*K):   # cámara por llaves: (instante, plano) con llegada suave
    def f(t):
        i = max([j for j, k in enumerate(K) if k[0] <= t] or [0]); a = K[i][1]; a = a(t) if callable(a) else a
        if i + 1 >= len(K): return a
        b = K[i + 1][1]; return mix(a, b(t) if callable(b) else b, ss(K[i][0], K[i + 1][0], t))
    return f
def rig(t): k = 0 if T_BUM + .3 < t < T_CAE else 1; return .022 * N(t * 1.2, 1) * k, .018 * N(t * 1.0, 5) * k
def ang(v): d = [v[3] - v[0], v[4] - v[1], v[5] - v[2]]; return v[:3], math.atan2(d[0], -d[2]), math.atan2(d[1], math.hypot(d[0], d[2])), v[6]
def funde(A, B, k, k2, largo=False):   # se mueve el sitio y gira la vista por el camino corto (nunca pasa por «mirar a sus pies»)
    a, ya, pa, fa = ang(A); b, yb, pb, fb = ang(B); dy = (yb - ya + pi) % (2 * pi) - pi; dy += 2 * pi if largo else 0; y = ya + dy * k2; q = pa + (pb - pa) * k2; p = mix(a, b, k); return [p[0], p[1], p[2], p[0] + math.sin(y) * math.cos(q) * 5, p[1] + math.sin(q) * 5, p[2] - math.cos(y) * math.cos(q) * 5, fa + (fb - fa) * k]

def en7(a, b, f): return EN(*a) + EN(*b) + [f]
# ================= cámara =================
def monta(t):   # montada detrás de la bala
    q = bq(t); P = bp(q); d = bd(q); w = lin(T_AP - .5, T_AP + .1, t) * (1 - lin(T_AP + .35, T_AP + .9, t)); w = w * w * (3 - 2 * w); L = 3.7 + 1.2 * w; r = [-d[2], 0, d[0]]; n = math.hypot(*r[::2]); r = [v / n for v in r]
    C = [P[i] - d[i] * L - r[i] * .55 + (.75 + .35 * w if i == 1 else 0) for i in range(3)]; v = [d[0], d[1] - .30 * w, d[2]]; return C + [C[i] + v[i] * 10 + r[i] * .6 for i in range(3)] + [60 + 6 * lin(T_AP + .4, T_CAE, t)]
def mundo_sw(f): return lambda t: (lambda c: c if t < T_SW else gira(c[:3], -1) + gira(c[3:6], -1) + [c[6]])(f(t))
K_CARA = en7((4.84, 6.80, 6.45), (4.68, 6.42, 3.0), 42); K_CARA2 = en7((4.86, 6.76, 6.05), (4.74, 6.42, 3.0), 38); K_HOYO = en7((5.48, 7.80, 10.3), (5.48, 5.85, 1.0), 42); K_HOYO2 = en7((5.48, 7.95, 9.2), (5.48, 5.72, 1.0), 42)
K_ENE3 = en7((4.62, 6.50, 6.6), (4.72, 6.18, 0), 40); K_ENE = en7((4.78, 6.45, 7.2), (4.80, 6.10, 0), 40); K_ENE2 = en7((5.50, 6.70, 9.1), (5.52, 6.05, 0), 40)
K_MAR = [49.6, 1.7, -91.6, 56.6, 8.6, -139, 50]; K_MAR1 = [49.6, 1.6, -91.6, 56.5, -2.0, -139, 49]; K_MAR2 = [49.7, 1.5, -92.3, 56.0, -2.3, -139, 47]
K_CAN = cb(-3.0, 5.6, 5.6, 1.80, 5.0, -.6, 49); K_CAN1 = cb(-2.9, 5.6, 5.2, 1.80, 5.05, -.6, 46.5); K_CAN2 = cb(-2.9, 5.5, 5.0, 1.85, 5.2, -.6, 46.5); K_CAN3 = cb(-2.5, 5.5, 4.4, 2.05, 5.3, -.8, 50); K_TOP = cb(-.75, 5.70, 3.75, 2.05, 5.12, -1.03, 49)      # cubierta en diagonal: los dos marineros, el cañón entero y el acorazado al fondo · golpe de cámara al tope rojo
K_RUE = cb(-.22, 2.72, 4.75, -.20, 2.56, -3, 42)
PL = [(-9, .1, dr(V7(-1.58, .06, 2.80, -1.00, -.02, -3, 48), V7(-1.64, .02, 2.45, -1.08, -.06, -3, 48), 0, T0[1] - .3)),
 (T0[1] - .50, .75, dr(V7(-1.96, -.05, 3.8, -1.96, -.10, -3, 45), V7(-2.07, -.08, 3.55, -2.06, -.10, -3, 45), T0[1], T_TU + .1)),
 (T0[2] - .62, .90, dr(cb(-.75, 2.62, 3.1, -.72, 2.60, -3, 44), cb(-.42, 2.66, 4.0, -.41, 2.58, -3, 46), T_PIN + .9, T_LAM1 - .2)),
 (T0[3] - .52, .85, dr(cb(-1.30, 5.35, 6.2, -1.34, 5.35, -3, 46), cb(-1.32, 5.5, 6.0, -1.40, 5.60, -3, 47), T0[3] - .2, T_ARR + .5)),
 (T_NUE - .10, .80, dr(cb(-1.9, 6.25, 4.7, 9.5, .6, -40, 50), cb(-1.6, 6.25, 4.5, 10.5, .4, -40, 47), T_NUE + .4, T_NOLL + .4)),
 (T0[4] - .42, .85, dr(dr(cb(-.46, 5.10, 5.9, -.44, 4.95, -3, 44), cb(-1.82, 5.10, 5.7, -1.78, 4.92, -3, 44), T_MAN - .2, E1), cb(-1.82, 5.05, 5.15, -1.80, 4.86, -3, 44), E2 + .1, E3 + .1)),
 (T0[5] - .55, .95, dr(cb(-1.48, .22, 4.3, -1.45, .16, -3, 46), cb(-1.44, .12, 4.0, -1.42, .06, -3, 46), T0[5] + .3, T_AG)),
 (T0[6] - .62, .90, dr(cb(-.36, 2.72, 5.0, -.32, 2.48, -3, 44), cb(-1.20, 2.72, 4.9, -1.12, 2.48, -3, 44), E6 - .2, T_PIA + .1)),
 (T_LAM2 - .42, .80, kc((T_LAM2 + .30, cb(.06, 2.68, 1.55, .06, 2.66, -3, 44)), (T_ACE + .1, cb(.05, 2.68, 1.15, .04, 2.66, -3, 44)), (T0[7] - .55, cb(.04, 2.67, .92, .03, 2.66, -3, 44)))),
 (T0[7] - .60, 1.45, dr(dr(K_ENE, K_ENE3, T_GUA, T_SOL + .3), K_ENE2, T_PID - .45, T_MER + .2)),
 (C1, 0, kc((C1, [X2 - .74, 1.02, 7.25, X2 - .72, .72, -1, 38]), (T_REC, [X2 - .72, .98, 6.80, X2 - .69, .70, -1, 38]), (T_COR + .40, [X2 - .72, .96, 6.62, X2 - .69, .68, -1, 38]), (T_LEV + .34, [X2 - .30, 1.24, 8.55, X2 - .30, 1.05, -1, 38]), (T_MOJ, [X2 - .30, 1.27, 8.4, X2 - .30, 1.10, -1, 38]))),
 (C2, 0, kc((C2, K_CAN), (T_TOP1 - .02, K_CAN1), (T_TOP1 + .14, K_TOP), (T_TOP1 + .36, K_TOP), (T_TOP1 + .62, K_CAN1), (E7 - .1, K_CAN2), (T0[10] - .5, K_CAN3))),
 (T0[10] - .55, .85, dr(dr(cb(.11, 2.58, .78, .10, 2.70, -3, 44), cb(.13, 2.58, .42, .11, 2.68, -3, 44), T0[10] + .1, T_YLA - .3), cb(-.36, 2.50, -1.20, -.40, 2.50, -3, 44), T_YLA - .30, T_TOCA - .06)),
 (T_TOCA + .32, .62, mundo_sw(dr(cb(-2.3, 4.42, 5.6, 1.30, 3.42, -1.2, 42), cb(-2.6, 5.4, 6.9, 3.42, 5.2, -1.5, 60), T_BUM - .24, T_BUM + .02))),
 (T_BUM + .26, .55, monta),
 (T_DEJA - .52, .56, dr(K_CARA, K_CARA2, T_DEJA, T_CAE - .1)),
 (T_CAE + .04, .50, dr(K_HOYO, K_HOYO2, T_MERI, T_BUM2)),
 (T_BUM2, .62, kc((T_BUM2 + .50, K_MAR), (T_BUM2 + 1.12, K_MAR1), (T_V, K_MAR2))),
 (T_V, 1.32, kc((T0[13] + .45, cb(-.12, 2.80, 4.7, -.10, 2.62, -3, 42)), (T_MUY - .12, cb(-.10, 2.78, 4.35, -.06, 2.62, -3, 42)), (T_MUY + .24, cb(.50, 2.80, 3.3, .60, 2.66, -3, 40)), (T_AHORA - .16, cb(.56, 2.80, 2.9, .66, 2.66, -3, 40)), (T_AHORA + .10, K_RUE), (T_FIN + .02, cb(-.21, 2.72, 4.50, -.19, 2.56, -3, 42)), (T_FIN + .36, cb(-.24, 2.74, 4.5, -.22, 2.55, -3, 42)), (T_FIN + .66, cb(-.26, 2.72, 4.45, -.24, 2.50, -3, 42)), (TOT - .10, cb(-.52, 2.44, 4.2, -.50, 2.02, -3, 42))))]
SUBE = {T0[2] - .62: 0}
GIRO = {T_BUM + .26: (0, 1), T_NUE - .10: (0, .9), T_DEJA - .52: (0, .85)}
CTR = {T0[7] - .60: ([10, 4.6, 26], [40, 9.5, -42]), T_V: ([26, 7.5, -40], [13.5, 3.8, 11.0])}      # vuelos: curva de Bézier que rodea el barco (no lo atraviesa)
def camara(t):
    i = max(j for j, p in enumerate(PL) if p[0] <= t); v = PL[i][2](t); j = i; pend = []
    while j > 0 and PL[j][1] > 0 and t < PL[j][0] + PL[j][1]: pend.append(j); j -= 1
    if pend:
        v = PL[j][2](t)
        for q in reversed(pend):
            a, d, f = PL[q]; u = lin(a, a + d, t); sm = lambda u: u * u * u * (u * (6 * u - 15) + 10); g = GIRO.get(a, (0, 1)); A = v; Bv = f(t); v = funde(A, Bv, sm(u), sm(lin(g[0], g[1], u)))
            if a in CTR:
                k = sm(u); c1, c2 = CTR[a]; P = [(1 - k) ** 3 * A[m] + 3 * k * (1 - k) ** 2 * c1[m] + 3 * k * k * (1 - k) * c2[m] + k ** 3 * Bv[m] for m in range(3)]; v = P + [v[3 + m] - v[m] + P[m] for m in range(3)] + [v[6] + 6 * math.sin(pi * k)]
    w, h = rig(t); return [v[0] + w, v[1] + h, v[2]], [v[3] + w * .6, v[4] + h * .6, v[5]], v[6]
VIAJES = [(a, d) for a, d, _ in PL if d >= .5]
CAM = None; GOLPES = []
class S: pass
exec(open(os.path.join(AQUI, "escenas100.py")).read())
def animo(t):
    if C1 <= t < C2: return "jardin100"
    if T_BUM + .5 < t < T_DEJA - .1: k = round(ss(T_BUM + .5, T_BUM + 1.1, t) * (1 - ss(T_AP + .3, T_DEJA - .1, t)), 3); return ["ocaso100", "cielo100", k] if 0 < k < 1 else "cielo100" if k == 1 else "ocaso100"
    k = round(ss(C2, T0[10], t), 3) if t >= C2 else 0
    return "tarde100" if k == 0 else "ocaso100" if k == 1 else ["tarde100", "ocaso100", k]
def cabeza(c):   # centro de la cabeza en la pantalla y su radio
    q = pyr(CAM, c["foot"]); S = q[2] * HH[c["who"]] / 1700; a = math.radians((c.get("rot") or 0) + (c.get("lean") or 0)); h = c.get("head") or [0, 0, 0]; Y = 1290 + LEGS[c["who"]] - h[1]; return q[0] + (h[0] * math.cos(a) + Y * math.sin(a)) * S, q[1] - (Y * math.cos(a) - h[0] * math.sin(a)) * S, 392 * S, 960 / math.tan(math.radians(CAM[6] / 2)) / q[2]
def despeja(s):   # nada delante de los ojos: gotas, astillas y trozos que pasarían por delante de una cara se encogen hasta desaparecer
    L = []
    for c in s.ch:
        if "pose" not in c or c.get("svgx") or c.get("nuca"): continue
        q = pyr(CAM, c["foot"]); S = q[2] * HH[c["who"]] / 1700; a = math.radians((c.get("rot") or 0) + (c.get("lean") or 0)); h = c.get("head") or [0, 0, 0]; Y = 1290 + LEGS[c["who"]] - h[1]; L.append((q[0] + (h[0] * math.cos(a) + Y * math.sin(a)) * S, q[1] - (Y * math.cos(a) - h[0] * math.sin(a)) * S, 330 * S, q[2]))
    if not L: return
    def k(P, r):
        x, y, e = pyr(CAM, P); return min([1] + [lin(1.0, 1.35, math.hypot(x - X, y - Y) / (R_ + r * e)) for X, Y, R_, z in L if e > z * .97])
    for f in s.fx:
        if f["t"] == "agua": f["b"] = f["b"] if f.pop("cara", 0) else [[*b[:3], round(b[3] * u, 4), *b[4:]] for b in f["b"] for u in [k(b[:3], b[3] * 1.5)] if u > .05]
    for c in s.ch:      # tazas, pasteles y notas sueltas: tampoco
        if c.get("svgx") and c["svgx"]["k"] == "obj" and c["svgx"]["o"]["k"] in ("tazaE100", "pastel100", "nota100"): c["svgx"]["o"]["s"] = round(max(.001, c["svgx"]["o"]["s"] * k(c["foot"], .16)), 3)
    s.ob = [dict(o, s=round(o["s"] * u, 3)) if u < 1 else o for o in s.ob for u in [k(o["p"], .12) if o["k"].startswith(("astilla", "tabla", "gota", "terron", "papel")) else 1] if u > .05]
def frame(i):
    global CAM, ES, HU, NT
    t = i / FPS; NT = t; s = S(); s.i = i; s.t = t; s.ch, s.fx, s.bg, s.ob, s.hide, s.offs, s.rot, s.sc, s.pos = [], [], [], [], [], {}, {}, {}, {}; s.ex = {}; ES = esc(t); HU = hunde(t)
    p, l, f = camara(t); CAM = list(p) + list(l) + [f]
    if C1 <= t < C2: jardin(t, s)
    else:
        barco(t, s)
        for g in (gancho, bronca, brochazo, chimenea, barandilla, burla, resbala, enemigo, canones, dedo, disparo, vuelo, merienda, hundido, remate): g(t, s)
    for a, d in VIAJES:
        if visto(t, a + .1, a + d - .1) and a < T_BUM: s.fx.append(dict(t="zoomb", k=round((.20 if a in CTR else .12) * hop((t - a - .1) / (d - .2)), 3), x=540, y=880))
    for c in (C1, C2):
        if visto(t, c, c + .10): s.fx.append(dict(t="flash", a=round(.55 * (1 - (t - c) / .10), 2)))
    despeja(s)
    o = dict(p=r3(p), l=r3(l), fov=round(f, 3), t=round(t, 4), mood=animo(t), chars=s.ch, fx=s.fx, bgfx=s.bg, obj3=s.ob, hide=s.hide, offs=s.offs, rot={k: r3(v) for k, v in s.rot.items()}, sc={k: r3(v) for k, v in s.sc.items()}, pos={k: r3(v) for k, v in s.pos.items()}, escora=round(ES, 3), hunde=round(HU, 4)); o.update({k: (round(v, 4) if isinstance(v, float) else v) for k, v in s.ex.items()}); return o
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
                if j > 7 and c.get("vuelta"): sal[j] = v[j]; e["off"][j] = (0, 0, 1); e["vel"][j] = v[j] - e["v"][j]; continue      # el que vuela va pegado a la cámara: su sitio no se suaviza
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
    subprocess.run(["node", os.path.join(AQUI, "mueve100.js"), a, b], check=True); return json.load(open(b))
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
