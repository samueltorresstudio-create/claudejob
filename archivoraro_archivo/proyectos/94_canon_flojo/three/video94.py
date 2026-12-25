# video94.py — VÍDEO ENTERO del 94 «El cañón flojo» (sin voz: tiempos provisionales; con voz, voz94.json = [[ini, fin, palabra, línea]…]).
# python3 video94.py frames|words|key "t1,t2"|plan     (los fotogramas pasan solos por mueve94.js: miradas, inercia, cascos y codos)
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
 ("Este artillero tira al suelo la mitad de la pólvora de su único cañón… con cinco cañones enemigos disparándole.", 5.2, {}, .16),
 ("Su sargento lo agarra del cuello: «¡No le hacemos ni un rasguño a esa muralla… y tú le quitas fuerza!»", 5.0, {}, .16),
 ("Él ni levanta la vista: «Es que llega con demasiadas ganas.»", 3.0, {}, .30),
 ("Arriba, el general enemigo desayuna tranquilo: cada bala se clava en su muralla… y ahí se queda.", 4.9, {}, .16),
 ("Y se pone más raro. De noche arrastra el cañón hasta una esquina… donde no hay nada que romper.", 5.0, {4: .35, 8: .45}, .16),
 ("Los demás ya le llaman «el flojo». «¿La tiramos con la mano?»", 3.5, {}, .85),
 ("Amanece… y un cañón enemigo empieza a girar hacia él. Solo tiene un tiro.", 4.3, {9: .30}, .45),
 ("Enciende la mecha… y ¡pof!", 1.6, {2: .55, 3: .50}, 1.25),
 ("La bala va tan despacio que el general la saluda con el sombrero.", 3.9, {}, .40),
 ("Verás: en la bolera, si lanzas la bola con demasiadas ganas, sale volando. Flojita… rueda por el pasillo hasta los bolos.", 6.8, {11: .30, 12: .15}, .35),
 ("Y desde esa esquina se ve el pasillo de la muralla… con los cinco cañones en fila.", 4.2, {}, .16),
 ("Doce kilos de hierro entran botando… y les parten las ruedas. Uno. Dos. ¡Y cinco!", 4.0, {5: .15, 10: .15, 11: .45, 12: .95}, .50),
 ("La bala llega rodando a las botas del general.", 2.6, {}, 1.15),
 ("El sargento tira otro puñado de pólvora: «¿Y si le quitamos un poco más?»", 3.7, {}, .16)]
def reparte(txt, t0, d, l, pa):
    ws = txt.split(); peso = [len(re.sub(r"\W", "", w)) ** .75 + 1.1 + (2.6 if w[-1] in "….:»" or w.endswith("!»") else 1.2 if w[-1] in ",?" else 0) for w in ws]; k = d / sum(peso); out = []; t = t0
    for j, (w, p) in enumerate(zip(ws, peso)): out.append([round(t, 3), round(t + p * k * .92, 3), w, l]); t += p * k + pa.get(j, 0)
    return out, t
WORDS = []; T0 = []; t = .12
AL = os.path.join(AQUI, "voz94.json")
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
HH = dict(fl=1.34, sa=1.36, mo=1.56, gl=1.06, gv=1.72, e1=1.34, e2=1.26, e3=1.08, e4=1.42, e5=1.30, bo=1.42, ab=1.10)
SHY = dict(fl=(754, 764), sa=(974, 984), mo=(434, 444), gl=(1334, 1344), gv=(954, 964), e1=(854, 864), e2=(1074, 1084), e3=(1294, 1304), e4=(594, 604), e5=(994, 1004), bo=(854, 864), ab=(1214, 1224))
F = lambda x, y, **k: dict(d=[round(x, 1), round(y, 1)], hand="fist", **k)
def M(who, dx, dy, lado, lean=0, **k):   # mano a dx metros a la derecha DE LA CÁMARA y dy de altura desde los pies (deshace la inclinación del cuerpo)
    s = 1700 / HH[who]
    if lean: a = math.radians(lean); y0 = 100 / s; x, y = dx, dy - y0; dx = x * math.cos(a) - y * math.sin(a); dy = y0 + y * math.cos(a) + x * math.sin(a)
    X = 595 + dx * s; Y = 2100 - dy * s; a, b = SHY[who]; return F(305 - X, Y - a, **k) if lado == "L" else F(X - 888, Y - b, **k)
def MP(who, foot, P, lado, lean=0, **k):   # mano en un punto P del mundo, tal como se ve en pantalla
    q = pyr(CAM, P); f = pyr(CAM, foot); S = f[2]; return M(who, (q[0] - f[0]) / S, (f[1] - q[1]) / S, lado, lean, **k)
def base(c):
    p, l = c[:3], c[3:6]; f = [l[i] - p[i] for i in range(3)]; n = math.sqrt(sum(a * a for a in f)); f = [a / n for a in f]; m = math.hypot(f[0], f[2]); r = [-f[2] / m, 0, f[0] / m]
    return p, f, r, [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0]], 960 / math.tan(math.radians(c[6] / 2))
def pyr(c, P): p, f, r, u, k = base(c); d = [P[i] - p[i] for i in range(3)]; z = max(.05, sum(a * b for a, b in zip(d, f))); return 540 + k * sum(a * b for a, b in zip(d, r)) / z, 960 - k * sum(a * b for a, b in zip(d, u)) / z, k / z
def W(c, sx, z, y):   # punto del mundo que cae en la columna sx de la pantalla, a z metros y altura y
    p, f, r, u, k = base(c); t = (y - p[1] - f[1] * z) / u[1]; return [round(p[i] + f[i] * z + r[i] * (sx - 540) * z / k + u[i] * t, 3) for i in range(3)]
def HP(foot, dx, dy, lean=0, z=.06, who="fl"):   # punto del mundo pegado al cuerpo (dx derecha de cámara, dy altura), siguiendo la inclinación
    _, f, r, u, k = base(CAM); a = math.radians(lean); y0 = 100 * HH[who] / 1700; x, y = dx, dy - y0; dx, dy = x * math.cos(a) + y * math.sin(a), y0 + y * math.cos(a) - x * math.sin(a); return [foot[0] + r[0] * dx - f[0] * z, foot[1] + dy, foot[2] + r[2] * dx - f[2] * z]
def PH(who, foot, face, L, R, n=0, mi=None, **k):
    d = dict(who=who, id=k.pop("id", f"{who}_{n}"), foot=r3(foot), face=face, pose=dict(L=L, R=R)); d.update({a: b for a, b in k.items() if b is not None}); d.setdefault("zBias", .30)
    if mi: d["miraA"] = dict(dir=[round(mi[0], 2), round(mi[1], 2)])
    if "head" in d: d["head"] = [round(x, 2) for x in d["head"]]
    for q in ("lean", "squash", "air", "rot"):
        if q in d: d[q] = round(d[q], 3)
    return d
def mz(a, b, u): d = dict(b if u > .5 else a); d["d"] = [round(x + (y - x) * u, 1) for x, y in zip(a["d"], b["d"])]; return d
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
# ---------- terreno (igual que escenario94.js) ----------
AY = 5.635; KX, KZ, KY = 20, -24.7, 6.1; X2 = 300; GX = [5.4, 2.7, 0, -2.7, -5.4]; ZC = -23.9; ZF = -22
CR = [[-6.5, -8, 1.5], [4.5, -11.5, 1.9], [-11, -14, 2.1], [8.5, -16.5, 1.6], [-3, -17, 1.5]]
CLAV = [[-9.85, 4.98], [-8.30, 4.84], [-6.9, 4.85], [-10.8, 3.9], [-9.1, 4.05], [-5.3, 3.9], [-3.6, 4.7], [-1.9, 3.7], [-.3, 4.6], [1.6, 3.9], [3.4, 4.75], [4.9, 3.7], [6.6, 4.5], [7.7, 3.5]]
def nz(x, z): return math.sin(x * .41 + 1.3) * math.sin(z * .53 - .7) + .6 * math.sin(x * .97 + z * .61) + .4 * math.sin(x * 1.9 - z * 1.3)
def kn(x, z): return 1 - ss(3.1, 10.2, math.hypot((x - KX) / (1 if x < KX else 1.6), (z - KZ) / (2.2 if z > KZ else 1.2)))
def hf(x, z):
    k = kn(x, z); y = .06 * nz(x * .5, z * .5) * (1 - .8 * k) * (1 - (1 - ss(3, 6, abs(x))) * (1 - ss(3, 5, abs(z)))) + KY * k
    for cx, cz, r in CR: d = math.hypot(x - cx, z - cz); y += -.5 * (1 - ss(r * .35, r, d)) + .16 * ss(r * .7, r, d) * (1 - ss(r, r * 1.45, d))
    return y
P0C = [15.6, -7.9]; DX, DZ, RX, RZ = .677, -.736, -.736, -.677
def cuesta(a, r, dy=0): x = P0C[0] + DX * a + RX * r; z = P0C[1] + DZ * a + RZ * r; return [round(x, 3), round(hf(x, z) + dy, 3), round(z, 3)]
# ---------- efectos ----------
def polvareda(c, x, n=14, r=.12, sd=50, v=1.0):
    k = max(0, 1 - x / .55); return [[round(c[0] + math.cos(j / n * 6.28 + H(j, sd)) * (.15 + .75 * v * eo(x / .5) * (.5 + H(j, sd + 1))), 3), round(c[1] + .05 + .35 * x * H(j, sd + 2), 3), round(c[2] + math.sin(j / n * 6.28) * .25, 3), round(r * 1.5 * (.5 + .8 * H(j, sd + 3)) * (.5 + x * 1.6) * k, 4)] for j in range(n)]
POLVO = dict(col="#c9b48c", som="#a68f66", ink=0, ic="#6b5a3a"); PIEDRA = dict(col="#e6dcc2", som="#bfb290", ink=0, ic="#7d7256"); HUMOB = dict(col="#efe9dc", som="#c9c2b2", ink=0, ic="#8a8272")
def polvo(s, t, t0, P, n=12, r=.12, sd=61, v=1.0, est=POLVO):
    if visto(t, t0, t0 + .54): s.bg.append(dict(t="masa", b=polvareda(P, t - t0, n, r, sd, v), **est))
def vuelan(t, t0, P, V, n, sd, s0=.8, disp=.9, suelo=0, k="terronA", vida=1.6, g=9.8, bota=0, s1=None):   # trozos que vuelan de verdad: salen de P con velocidad V, caen y (si bota) rebotan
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
def humo(s, t, t0, P, V, n, sd, d=1.4, s0=.4, s1=1.4, o=.8, disp=.6):   # bocanada blanda que avanza, sube y se deshace
    y = t - t0
    if 0 <= y < d:
        u = y / d
        for j in range(n): s.ob.append(dict(k="humo3", p=r3([P[q] + V[q] * eo(u) * (.5 + H(j, sd + q)) + (H(j, sd + 5 + q) - .5) * disp * (.4 + u) + (.7 * u if q == 1 else 0) for q in range(3)]), s=round((s0 + s1 * eo(u)) * (.6 + .6 * H(j, sd + 8)), 2), o=round(o * (1 - u) ** 1.2, 2), spin=j))
def fuego(s, t, a, i, k=1.0):   # dispara el cañón enemigo i (de frente): fogonazo, humo hacia nosotros y retroceso
    y = t - a
    if not 0 <= y < 1.5: return
    T = [GX[i], 6.75, ZC + 2.3]; s.offs[f"ce{i+1}"] = [0, round(.06 * hop(y / .16), 3), round(-.55 * math.exp(-y * 4.5) * min(1, y * 30), 3)]
    if y < .15: s.ob += [dict(k="chispa3", p=r3([T[0], T[1] + .10 * j, T[2] + .3 * j]), s=round((3.0 - .4 * j) * k * (1 - y / .19), 2), o=1) for j in range(4)]; s.flash = 9 * (1 - y / .15); s.fp = T
    humo(s, t, a, [T[0], T[1] + .1, T[2] + .3], [0, .3, 1.7], 8, 7 * i + 3, 1.5, .6, 1.7, .85, .9)
def bala(p, r=(0, 0, 0), s=1.0): return dict(k="bola94", p=r3(p), r=[round(x, 3) for x in r], s=s)
def arco(t, a, b, A, B, h): u = (t - a) / (b - a); return [A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u + h * 4 * u * (1 - u), A[2] + (B[2] - A[2]) * u]
def estalla(s, t, a, P, k=1.0):   # bala que revienta en la tierra
    y = t - a
    if not 0 <= y < 1.3: return
    s.ob += vuelan(t, a, [P[0], P[1] + .1, P[2]], [0, 4.6 * k, .4], 24, 77, 1.1, 3.6, k="terron", suelo=0)
    for j in range(8): u = y / 1.3; s.ob.append(dict(k="polvo3", p=r3([P[0] + (H(j, 3) - .5) * 1.6 * k * eo(u), P[1] + .3 + 1.7 * k * eo(u) * H(j, 5), P[2] + (H(j, 8) - .5) * .8]), s=round((.6 + 1.5 * eo(u)) * k, 2), o=round(.8 * (1 - u), 2), spin=j))
# ================= momentos =================
T_UN = tw(0, "único") - .1; T_CIN = tw(0, "cinco") - .22; T_FUE = [T_CIN + .34 + .24 * j for j in range(5)]; IFU = [1, 3, 0, 4, 2]; T_B1 = .95                       # la primera bala enemiga cae a los 0,95 s
T_SA = T0[1] - .50; T_AG = tw(1, "agarra") - .06; T_NO = tw(1, "«¡No"); T_RAS = tw(1, "rasguño") - .1; T_MU = tw(1, "muralla…") - .1; T_TU = tw(1, "tú") - .12; T_SUE = ult(1) - .10
T_ES = tw(2, "«Es"); T_DEM = tw(2, "demasiadas") - .1; T_TI = T0[3] - .52                       # el sargento dispara, harto: la cámara se va con la bala
T_H1 = T_TI + .92; T_CADA = tw(3, "cada") - .1; T_H2 = tw(3, "clava") + .02; T_AHI = tw(3, "ahí") - .1
T_NOC = T0[4] - .10; T_LLE = T_NOC + 1.05; T_ESQ = tw(4, "esquina…") - .18; T_NADA = tw(4, "nada") - .1
T_BU = T0[5] - .30; T_FLOJ = tw(5, "«el") - .05; T_MANO = tw(5, "«¿La") - .15; T_CLO = ult(5) + .02
T_AM = T0[6] - .22; T_GI = tw(6, "empieza") - .15; T_HAC = tw(6, "hacia") + .05; T_SOL = tw(6, "Solo") - .32; T_UNT = T_SOL + 1.42
T_EN = T0[7] - .12; T_ME = tw(7, "mecha…") + .02; T_POF = tw(7, "¡pof!") - .02; T_SIG = T_POF + 1.45
T_GEN = tw(8, "general") - .1; T_SAL = tw(8, "saluda") - .22
C1 = T0[9] - .06; T_LAN = tw(9, "ganas,") - .30; T_VOL = tw(9, "volando.") - .02; T_FLI = tw(9, "Flojita…") - .34; T_ROD = tw(9, "rueda") - .12; T_BOL = tw(9, "bolos.") - .16
C2 = T0[10] - .06; T_PAS = tw(10, "pasillo") - .25; T_FI = tw(10, "cinco") - .1
T_D = T0[11] - .22; T_CAE = tw(11, "hierro") + .02; T_UNO = tw(11, "Uno.") - .02; T_DOS = tw(11, "Dos.") - .02; T_CIN5 = tw(11, "cinco!") - .05
HIT = [T_UNO, T_DOS, T_DOS + .36 * (T_CIN5 - T_DOS), T_DOS + .70 * (T_CIN5 - T_DOS), T_CIN5]
T_RO = T0[12] - .22; T_BOTA = tw(12, "botas") + .10; T_MIRA = T_BOTA + .30; T_MUS = T_MIRA + .12; T_VU = T0[13] - .72; T_PU = tw(13, "puñado") - .10; T_YSI = tw(13, "«¿Y") - .02; T_MAS = ult(13)
# ================= sitios =================
CA = [.05, 1.38, 5.5, .18, 1.42, -4, 46]; CB = [.15, 1.35, 4.9, .15, 1.12, -3, 46]; CC = [.1, 1.45, 4.9, .1, 1.02, -1.6, 46]; CD = [-8.75, 6.4, -17.0, -9.2, 5.45, -23, 48]
CFQ = [21.5, 7.75, -17.6, 20.15, 7.05, -25.4, 50]; CGB = [21.3, 7.55, -17.6, 20.35, 7.0, -24.5, 50]; C18 = [22.6, 7.75, -18.9, 19.5, 7.0, -25.5, 47]
FA = [-.46, 0, 1.15]; FB = [-.30, 0, .56]; SB = [.60, 0, .90]; CAN = [.92, 0, -1.55]; PILA = [.16, .02, 1.24]
KAN = [19.6, KY + .02, -25.75]; GVF = [-9.2, AY, -25.15]; PK = W(C18, 545, 4.0, KY + .02); BOT = [GVF[0] + .16, AY + .182, GVF[2] + .30]
FQ = W(CFQ, 300, 5.2, KY); FG = W(CGB, 200, 5.4, KY); MOF = W(CGB, 850, 5.3, KY); GLF = W(CGB, 570, 4.4, KY)
# ================= cámara =================
def V7(*a): return list(a)
def dr(a, b, t0, t1): return lambda t: mix(a, b, ss(t0, t1, t))
def rig(t): return .030 * N(t * 1.25, 1), .026 * N(t * 1.05, 5)
def drag(t):   # cuánto ha subido por la cuesta (metros): tira, resbala, se queda helado y sigue de puntillas
    a = T_LLE - .55; return keys([(a, -.55), (a + .75, .45), (a + 1.05, .62), (a + 1.32, .30), (a + 1.72, .36), (a + 2.0, .40), (a + 3.1, 1.35), (a + 3.6, 1.7)], t)
def cam_cuesta(t): a = .45 + .55 * (drag(t) - .45) * .8 + .10 * (t - T_LLE); p = cuesta(a + 3.20, .02); l = cuesta(a, .0); return V7(p[0], p[1] + .62, p[2], l[0], l[1] + .80, l[2], 47)
def bola_aire(t):   # la bala floja, desde la boca del cañón hasta que cruza por delante del general
    x = keys_l([(T_POF, 17.72), (T_POF + .35, 17.42), (T_SIG, 16.55), (T_SIG + 1.15, 10.4), (C1 + .3, 6.9)], t); u = lin(17.7, 10.4, x); y = 7.20 + .40 * math.sin(pi * min(1, u)) - .52 * u + .03 * math.sin(t * 2.6); return [x, y, -25.75 + 4.10 * ss(0, 1, u)]
def keys_l(K, t):   # llaves con velocidad continua (Hermite monótono)
    n = len(K); T = [k[0] for k in K]; X = [k[1] for k in K]; d = [(X[i + 1] - X[i]) / (T[i + 1] - T[i]) for i in range(n - 1)]; m = [d[0]] + [0 if d[i - 1] * d[i] <= 0 else 2 * d[i - 1] * d[i] / (d[i - 1] + d[i]) for i in range(1, n - 1)] + [d[-1]]
    if t <= T[0]: return X[0] + m[0] * 0
    if t >= T[-1]: return X[-1] + d[-1] * 0
    i = max(j for j in range(n - 1) if T[j] <= t); h = T[i + 1] - T[i]; u = (t - T[i]) / h; return (2 * u ** 3 - 3 * u * u + 1) * X[i] + (u ** 3 - 2 * u * u + u) * h * m[i] + (3 * u * u - 2 * u ** 3) * X[i + 1] + (u ** 3 - u * u) * h * m[i + 1]
# la bala dentro del pasillo: puntos donde toca el suelo (t, x, altura del bote siguiente)
BOTES = [(T_D - .05, 16.2, 0), (T_CAE, 8.35, .62), (T_CAE + .36 * (T_UNO - T_CAE), 7.55, .42), (T_CAE + .70 * (T_UNO - T_CAE), 6.75, .30), (T_UNO, 5.98, .46), (T_DOS, 3.28, .50), (HIT[2], .60, .44), (HIT[3], -2.10, .44), (HIT[4], -4.80, .34), (HIT[4] + .50, -6.05, .13), (HIT[4] + .82, -6.62, .04), (HIT[4] + 1.05, -6.98, 0)]
def bola_pas(t):
    K = [(a, x) for a, x, _ in BOTES] + [(T_BOTA - .55, -8.35), (T_BOTA, BOT[0])]
    K = [k for i, k in enumerate(K) if i < len(BOTES) or k[0] > K[len(BOTES) - 1][0] + .1]; x = keys_l(K, t); y = AY + .182; zb = -24.93
    for i in range(len(BOTES) - 1):
        a, b = BOTES[i][0], BOTES[i + 1][0]
        if a <= t < b: u = (t - a) / (b - a); y = AY + .182 + (BOTES[i][2] * 4 * u * (1 - u) if i else 2.55 * (1 - u) ** 1.0 - .0 + .30 * 4 * u * (1 - u))
    if t < BOTES[0][0]: y = AY + .182 + 2.55
    z = zb + sum(.27 * math.exp(-((t - h) / .13) ** 2) for h in HIT) + (BOT[2] - zb) * ss(HIT[4] + .5, T_BOTA, t); return [x, y, z]
def cam_bola(t):   # pegada a la bala, a ras de suelo; en cada golpe se acerca y se inclina
    b = bola_pas(t); g = sum(math.exp(-((t - h - .10) / .22) ** 2) for h in HIT); g2 = min(1.15, sum(math.exp(-((t - h - .32) / .26) ** 2) for h in HIT)); y = AY + .185 + .28 * (b[1] - AY - .185); s = ss(T_CAE - .2, T_CAE + .5, t)
    return V7(b[0] + 3.30 + .62 * g2, y + .56 + .10 * g, -25.55, b[0] - 4.55, y + .50 + .22 * g2, -24.25 + .42 * g2, 59 + 2.5 * g)
def bola_bol(t): u = lin(T_ROD, T_BOL, t); return [X2 + .02 - .10 * u, .25, -.55 - 4.85 * u ** .92 - 4.6 * lin(T_BOL, T_BOL + .75, t)]
def cam_bol(t): z = max(bola_bol(t)[2], -5.1); k = ss(T_ROD - .1, T_ROD + .7, t); return mix(V7(X2 + .1, 1.55, 4.2, X2 + .06, .85, -6, 50), V7(X2 + .16, .98, z + 3.0, X2 + .02, .40, z - 3.5, 52), k)
def cam_vuela(t): b = bola_aire(t); return V7(b[0] + .55, b[1] + .22, b[2] + 4.3, b[0] + .10, b[1] - .12, b[2], 46)   # se va con la bala, a su lado
PL = [   # (cuándo empieza, cuánto dura el viaje, plano)
 (-9, .1, dr(V7(-.02, 1.30, 5.15, .20, 1.20, -4, 46), V7(.12, 1.40, 5.60, .22, 1.36, -4, 46), 0, T_CIN)),
 (T_CIN - .10, .65, dr(V7(-.15, 1.58, 5.6, .02, 1.42, -5, 50), V7(-.15, 1.62, 5.3, -.06, 1.44, -5, 49), T_CIN, T_SA)),
 (T_SA, .60, dr(V7(.06, 1.30, 5.1, .08, 1.12, -3, 47), V7(.10, 1.34, 4.65, .06, 1.13, -3, 47), T_SA, T_SUE)),
 (T_SUE + .02, .55, dr(V7(.08, 1.40, 5.0, .17, 1.02, -1.6, 46), V7(.20, 1.38, 4.75, .20, 1.04, -1.6, 46), T_SUE, T_TI)),
 (T_TI + .06, 1.02, dr(V7(-8.45, 6.30, -17.2, -8.95, 5.55, -23, 48), V7(-8.95, 6.40, -17.7, -9.15, 5.60, -23, 47), T_TI + .5, T_NOC)),
 (T_NOC, 1.05, cam_cuesta),
 (T_ESQ, .80, dr(V7(21.7, 7.70, -17.3, 20.35, 7.05, -25.4, 50), V7(21.2, 7.65, -17.9, 20.10, 7.05, -25.2, 49), T_ESQ, T_BU)),
 (T_BU, .55, dr(V7(21.5, 7.55, -17.4, 20.45, 7.02, -24.5, 50), V7(21.1, 7.50, -17.9, 20.40, 7.02, -24.5, 49), T_BU, T_AM)),
 (T_AM, 1.10, dr(V7(.4, 7.60, -24.75, 12.5, 6.80, -24.75, 50), V7(1.0, 7.62, -24.60, 12.5, 6.80, -24.65, 48), T_AM + .5, T_SOL)),
 (T_SOL, .85, dr(V7(17.55, 7.50, -20.2, 18.35, 7.05, -25.2, 47), V7(17.75, 7.45, -20.7, 18.45, 7.08, -25.2, 46), T_SOL + .3, T_EN)),
 (T_EN - .28, .62, dr(V7(19.2, 7.48, -20.6, 20.05, 7.08, -25.2, 45), V7(19.35, 7.42, -21.0, 20.10, 7.10, -25.2, 44), T_EN, T_POF - .6)),
 (T_POF - .52, .42, dr(V7(18.80, 7.52, -18.9, 19.17, 7.00, -25.4, 54), V7(18.35, 7.48, -19.1, 18.65, 7.02, -25.4, 53), T_POF - .3, T_SIG)),
 (T_SIG - .10, .50, cam_vuela),
 (T_SIG + .62, .95, dr(V7(8.75, 7.20, -18.7, 8.25, 6.72, -25, 48), V7(8.05, 7.12, -19.0, 7.95, 6.74, -25, 47), T_SIG + 1.0, C1)),
 (C1, 0, dr(V7(X2 + .30, 1.50, 3.9, X2 + .10, .98, -5, 47), V7(X2 + .08, 1.45, 4.3, X2 + .12, 1.25, -5, 49), C1 + .2, T_VOL)),
 (T_FLI, .60, cam_bol),
 (C2, 0, dr(V7(27.4, 9.80, -25.10, 9.0, 6.75, -24.95, 40), V7(26.6, 9.65, -25.10, 9.0, 6.70, -24.95, 41), C2, T_PAS)),
 (T_PAS, 1.70, dr(V7(12.2, 9.90, -25.25, 1.6, 5.70, -24.80, 46), V7(10.6, 9.55, -25.25, .6, 5.75, -24.80, 48), T_PAS + .6, T_D)),
 (T_D, 1.05, cam_bola),
 (T_RO, .75, dr(V7(-5.15, AY + .95, -25.62, -9.7, AY + .60, -24.95, 59), V7(-5.60, AY + 1.02, -25.55, -9.5, AY + .60, -25.08, 58), T_RO + .2, T_VU)),
 (T_VU, 1.20, dr(V7(22.5, 7.72, -18.7, 19.55, 7.02, -25.5, 47), V7(22.35, 7.66, -19.15, 19.60, 7.06, -25.5, 46), T_VU + .6, TOT))]
def ang(v): d = [v[3] - v[0], v[4] - v[1], v[5] - v[2]]; return v[:3], math.atan2(d[0], -d[2]), math.atan2(d[1], math.hypot(d[0], d[2])), v[6]
def funde(A, B, k, k2):   # se mueve el sitio y gira la vista por el camino corto (nunca pasa por «mirar a sus pies»)
    a, ya, pa, fa = ang(A); b, yb, pb, fb = ang(B); dy = (yb - ya + pi) % (2 * pi) - pi; y = ya + dy * k2; q = pa + (pb - pa) * k2; p = mix(a, b, k); return [p[0], p[1], p[2], p[0] + math.sin(y) * math.cos(q) * 5, p[1] + math.sin(q) * 5, p[2] - math.cos(y) * math.cos(q) * 5, fa + (fb - fa) * k]
SUBE = {T_NOC: 2.4, T_AM: 2.0, T_VU: 1.6, T_SOL: 1.2}     # los viajes largos pasan por encima
GIRO = {T_NOC: (.10, 1.0), T_AM: (0, .72), T_SOL: (.25, 1), T_VU: (.40, 1.0), T_SIG + .62: (0, 1)}
def camara(t):
    i = max(j for j, p in enumerate(PL) if p[0] <= t); v = PL[i][2](t); j = i; pend = []
    while j > 0 and PL[j][1] > 0 and t < PL[j][0] + PL[j][1]: pend.append(j); j -= 1
    if pend:
        v = PL[j][2](t)
        for q in reversed(pend):
            a, d, f = PL[q]; u = lin(a, a + d, t); sm = lambda u: u * u * u * (u * (6 * u - 15) + 10); g = GIRO.get(a, (0, 1)); v = funde(v, f(t), sm(u), sm(lin(g[0], g[1], u))); v[1] += SUBE.get(a, 0) * math.sin(pi * u) ** 2; v[4] += SUBE.get(a, 0) * math.sin(pi * u) ** 2
    w, h = rig(t); k = .45 if T_D < t < T_RO + .5 else 1; return [v[0] + w * k, v[1] + h * k, v[2]], [v[3] + w * k * .6, v[4] + h * k * .6, v[5]], v[6]
VIAJES = [(a, d) for a, d, _ in PL if d >= .8]
CAM = None; GOLPES = []
class S: pass
exec(open(os.path.join(AQUI, "escenas94.py")).read())
def animo(t):
    def m(a, b, t0, t1): k = round(ss(t0, t1, t), 4); return a if k == 0 else b if k == 1 else [a, b, k]
    if C1 <= t < C2: return "bolera94"
    if t < T_AM - .1: return m("oro94", "azul94", T_NOC + .05, T_NOC + .85)
    return m("azul94", "rosa94", T_AM + .10, T_AM + 1.05)
def frame(i):
    global CAM
    t = i / FPS; s = S(); s.i = i; s.t = t; s.ch, s.fx, s.bg, s.ob, s.hide, s.offs, s.rot, s.sc, s.pos, s.suelo = [], [], [], [], [], {}, {}, {}, {}, {}; s.vela = None; s.velaI = None; s.flash = 0; s.fp = None
    p, l, f = camara(t); CAM = list(p) + list(l) + [f]
    if C1 <= t < C2: bolera(t, s)
    else: dia(t, s); desayuno(t, s); noche(t, s); esquina(t, s); alba(t, s); pof(t, s); pasillo(t, s); remate(t, s); fijos(t, s)
    for a, d in VIAJES:
        if visto(t, a + .1, a + d - .1): s.fx.append(dict(t="zoomb", k=round(.15 * hop((t - a - .1) / (d - .2)), 3), x=540, y=880))
    for c in (C1, C2):
        if visto(t, c, c + .13): s.fx.append(dict(t="barrido", dx=round(460 * (1 - (t - c) / .13))))
    o = dict(t=round(t, 3), mood=animo(t), p=r3(p), l=r3(l), fov=round(f, 3), chars=[c for c in s.ch if c], fx=s.fx, bgfx=s.bg, obj3=s.ob, hide=s.hide, offs={k: r3(v) for k, v in s.offs.items()}, rot={k: r3(v) for k, v in s.rot.items()}, sc=s.sc, pos={k: r3(v) for k, v in s.pos.items()}, suelo=s.suelo)
    if s.vela: o["vela"] = r3(s.vela); o["velaI"] = s.velaI or 4
    if T_NOC + .10 < t < T_ESQ + .62: o["rev"] = 2      # cambió escenario94.js (alabarda): que el render repinte estos fotogramas
    if s.flash: o["flash"] = round(s.flash, 1); o["fp"] = r3(s.fp)
    return o
# ================= ningún cambio de postura en un solo fotograma =================
UMB = [150] * 4 + [3.5] + [6] * 3 + [.16] * 3
def _vec(c): p = c["pose"]; return p["L"]["d"] + p["R"]["d"] + [c.get("lean", 0)] + list(c.get("head", [0, 0, 0])) + list(c["foot"])
def suaviza(Fs):
    E = {}; n = 0
    for i, s in enumerate(Fs):
        vivos = set()
        for c in s["chars"]:
            if "pose" not in c: continue
            k = c["id"]; vivos.add(k); v = _vec(c); e = E.get(k)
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
    Fs = suaviza([frame(i) for i in range(round(TOT * FPS))]); d = tempfile.mkdtemp(); a, b = d + "/a.json", d + "/b.json"; json.dump(dict(F=Fs, golpes=GOLPES, HH=HH, SHY=SHY), open(a, "w"))
    subprocess.run(["node", os.path.join(AQUI, "mueve94.js"), a, b], check=True); return json.load(open(b))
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
