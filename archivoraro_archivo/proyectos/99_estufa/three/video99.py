# video99.py — VÍDEO ENTERO del 99 «El que se cargó la estufa» (sin voz: tiempos provisionales; con voz, voz99.json).
# python3 video99.py frames|words|key "t1,t2"|plan     (frames y key pasan por actua99.js: miradas, inercia, golpes, contacto de las manos y codos)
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
def keys(L, t, e=1):
    if t <= L[0][0]: return L[0][1]
    for (a, x), (b, y) in zip(L, L[1:]):
        if t < b: return mix(x, y, ss(a, b, t) if e else lin(a, b, t))
    return L[-1][1]
def curva(L, t):   # pasa por todas las llaves sin pararse en ninguna (Hermite)
    if t <= L[0][0]: return list(L[0][1])
    if t >= L[-1][0]: return list(L[-1][1])
    i = max(k for k in range(len(L) - 1) if L[k][0] <= t); a, x = L[i]; b, y = L[i + 1]; h = b - a; u = (t - a) / h
    m = lambda k: [0] * len(x) if k in (0, len(L) - 1) else [(q - p) / (L[k + 1][0] - L[k - 1][0]) for p, q in zip(L[k - 1][1], L[k + 1][1])]
    m0, m1 = m(i), m(i + 1); return [(2 * u ** 3 - 3 * u * u + 1) * p + (u ** 3 - 2 * u * u + u) * h * s + (-2 * u ** 3 + 3 * u * u) * q + (u ** 3 - u * u) * h * v for p, q, s, v in zip(x, y, m0, m1)]
def en(t, L):
    r = L[0][1]
    for a, v in L:
        if t >= a: r = v
    return r
def visto(t, a, b): return a <= t < b
# ================= guion =================
LINES = [
 ("Este soldado arranca el tubo de la única estufa de su trinchera… con una ametralladora esperando a que se asomen.", 5.6),
 ("Su sargento, con carámbanos en el bigote: «¡Nos estamos congelando… y tú te cargas la estufa!»", 4.7),
 ("Él ni tiembla: «El calor viene luego.»", 2.4),
 ("Y se pone más raro. Forra el tubo con alambre, vuelta a vuelta… y lo planta en el suelo, mirando al cielo.", 5.9),
 ("Ya le llaman «el deshollinador». «Deshollinador, ¿esperas a Papá Noel?»", 4.1),
 ("Enfrente, el ametrallador tiene el día más fácil de su guerra: manta en las piernas… y una plancha de acero donde todo rebota.", 6.4),
 ("El soldado mete una lata de sardinas en el tubo. ¡Pof! Se queda corta. Otra. ¡Pof! Demasiado larga.", 6.8),
 ("El ametrallador saluda con la mano: «¡Ya nos tiran la basura!»", 3.2),
 ("Verás: si alguien te tapa la papelera, no le tiras la bola de papel a la cara. La tiras por encima.", 5.6),
 ("Y esa plancha tapa por delante. Por arriba… no hay nada.", 3.3),
 ("La tercera sube… sube… y le cae en la manta.", 2.9),
 ("Lee la etiqueta: «¿Sardinas?»", 1.9),
 ("No. Pólvora.", 1.5),
 ("¡BUM! El nido arde entero, y salen corriendo con los pantalones echando humo.", 4.3),
 ("Y toda la trinchera cruza… a calentarse las manos.", 3.0),
 ("El sargento, calentito: «¿No tendrás… otra latita?»", 3.0)]
GAP = .13; VEL = .965; PAUSA = {1: .55, 4: .50, 8: .30, 9: .85, 12: .08}      # 9: enciende la tercera en silencio
EXTRA = {(3, 12): .45, (10, 3): 1.15}      # silencio buscado: la lata parada arriba (después del segundo «sube…»)
def reparte(txt, t0, d, l):
    ws = txt.split(); peso = [len(re.sub(r"\W", "", w)) ** .75 + 1.1 + (2.6 if w[-1] in "….:»" or w.endswith("!»") or w in ("¡BUM!", "¡Pof!") else 1.2 if w[-1] in ",?" else 0) for w in ws]; k = d / sum(peso); out = []; t = t0
    for i, (w, p) in enumerate(zip(ws, peso)): out.append([round(t, 3), round(t + p * k * .92, 3), w, l]); t += p * k + EXTRA.get((l, i), 0)
    return out
WORDS = []; T0 = []; t = .12
AL = os.path.join(AQUI, "voz99.json")      # con la voz: [[ini, fin, palabra, línea]…]; hay que dejar en la voz los silencios de PAUSA y EXTRA
if os.path.exists(AL):
    WORDS = json.load(open(AL)); T0 = [min(w[0] for w in WORDS if w[3] == l) for l in range(len(LINES))]
else:
    for l, (txt, d) in enumerate(LINES): T0.append(t); WORDS += reparte(txt, t, d * VEL, l); t = WORDS[-1][1] + GAP + PAUSA.get(l, 0)
TOT = round((WORDS[-1][1] + 1.0) * FPS) / FPS
_n = lambda s: re.sub(r"[^a-záéíóúñ]", "", s.lower())
def tw(l, w, k=0, fin=False): L = [x for x in WORDS if x[3] == l and _n(x[2]) == _n(w)]; return L[k][1 if fin else 0]
def ult(l): return [x for x in WORDS if x[3] == l][-1][1]
def habla(t, a, b): return round((.24 + .5 * math.sin(t * 9.5) ** 2) * min(1, (t - a) / .10 + .15, (b + .10 - t) / .12), 2) if a <= t < b + .10 else 0
# ================= personajes =================
HH = dict(dz=1.44, gt=1.42, tb=1.42, ta=1.42, ag=1.46, aq=1.46, yd=1.4, yq=1.4, oz=1.36, cz=1.42)
CAB = dict(dz=1.653, gt=1.438, tb=1.433, ta=1.513, ag=1.538, aq=1.538, yd=1.45, yq=1.45, oz=1.465, cz=1.463)
AZUL = "rgba(96,140,210,.10)"; FUEGO = "rgba(255,190,90,.10)"; VT = "rgba(170,140,80,.05)"
def P(x, y, front=0): d = dict(d=[round(x, 1), round(y, 1)], hand="fist"); d.update(dict(front=1) if front else {}); return d
def mz(a, b, u): return P(a["d"][0] + (b["d"][0] - a["d"][0]) * u, a["d"][1] + (b["d"][1] - a["d"][1]) * u, (b if u > .5 else a).get("front"))
CAE = P(-10, 390); CAEc = P(20, 320)
def PJ(who, foot, face, L=None, R=None, **k):   # toca = {L|R: [x,y,z,peso]} mano clavada en un punto del mundo
    d = dict(who=who, id=k.pop("id", who), foot=r3(foot), face=face, pose=dict(L=L or CAE, R=R or CAE)); d.update({a: b for a, b in k.items() if b is not None}); d.setdefault("zBias", .30); d.setdefault("tint", AZUL)
    for q in ("lean", "squash", "rot", "deshielo", "sx"):
        if q in d: d[q] = round(d[q], 4)
    if "head" in d: d["head"] = [round(x, 2) for x in d["head"]]
    if "toca" in d: d["toca"] = {a: b for a, b in d["toca"].items() if b}
    return d
LXP = dict(dz=58, gt=122, tb=100, ta=62, ag=126, aq=126, yd=66, yq=66, oz=56, cz=112)      # media separación de los pies
def ik(hx=0, hy=0, L=(0, 0), R=(0, 0), rL=0, rR=0, k=.6, kL=None, kR=None, rod=None):   # piernas y cadera a mano: hy > 0 = se agacha
    d = dict(hip=[round(hx, 1), round(hy, 1)], L=[round(q, 1) for q in L], R=[round(q, 1) for q in R], rotL=round(rL, 1), rotR=round(rR, 1), kneeL=round((k if kL is None else kL) * (1 if rod else .60), 3), kneeR=round((k if kR is None else kR) * (1 if rod else .60), 3)); d.update(dict(knee=rod) if rod else {}); return dict(legIK=d)
def mas(lg, hx=0, hy=0, k=.7):   # añade cadera a lo que ya hagan las piernas
    if abs(hx) + abs(hy) < 1: return lg
    if not lg: return ik(hx, hy, k=k)
    d = dict(lg["legIK"]); d["hip"] = [round(d["hip"][0] + hx, 1), round(d["hip"][1] + hy, 1)]; return dict(legIK=d)
def acto(K, t):   # llaves (t, [..]) que se encadenan sin pararse: cada gesto se prepara, sale, se pasa y se asienta
    return curva(K, t)
def pasos(d, D, dr_, who, C0=520):   # anda de frente a cámara yendo de lado: pies clavados que se juntan pero NUNCA se cruzan; empieza y acaba con los pies en su sitio
    H_ = HH[who]; un = 1700 / H_; Du = D * un; n = max(1, round(Du / C0)); C = Du / n; p = max(0, min(n, d * un / C)); e = max(0, C / 2 + 100 - 2 * LXP[who]) / 2; e = min(e, C / 4)
    A = lambda k: 0 if k <= 0 else Du if k >= n else C * k - C / 4 + e
    B = lambda k: 0 if k <= 0 else Du if k >= n else C * k + C / 4 - e
    k = min(n - 1, int(p)); f = p - k; alt = min(120, 34 + C * .17); y = [0, 0]; r = [0, 0]
    if f < .5: v = f / .5; a = mix(A(k), A(k + 1), ss(0, 1, v)); b = B(k); y[0] = -alt * math.sin(pi * v) ** .8 if 0 < v < 1 else 0; r[0] = 20 * math.sin(2 * pi * v)
    else: v = (f - .5) / .5; a = A(k + 1); b = mix(B(k), B(k + 1), ss(0, 1, v)); y[1] = -alt * math.sin(pi * v) ** .8 if 0 < v < 1 else 0; r[1] = 20 * math.sin(2 * pi * v)
    if p >= n: y = [0, 0]; r = [0, 0]
    en_ = ss(0, .35, p) * (1 - ss(n - .35, n, p)); a, b = (a - d * un) * dr_, (b - d * un) * dr_; ab = abs(a - b) + 2 * LXP[who]
    hx = -dr_ * 24 * math.sin(2 * pi * p) * en_; hy = (26 + 15 * math.cos(4 * pi * p) + max(0, ab - 360) * .22) * en_
    pa, pb = [round(a, 1), round(y[0], 1)], [round(b, 1), round(y[1], 1)]; q = dict(hip=[round(hx, 1), round(hy, 1)]); q["R" if dr_ > 0 else "L"] = pa; q["L" if dr_ > 0 else "R"] = pb; q["rot" + ("R" if dr_ > 0 else "L")] = round(r[0] * dr_, 1); q["rot" + ("L" if dr_ > 0 else "R")] = round(r[1] * dr_, 1)
    q["kneeL"] = q["kneeR"] = round(.75 * en_, 3); q["knee"] = "R" if dr_ > 0 else "L"; return q, math.sin(2 * pi * p) * en_
def paseo(t, L, who, C0=520):   # L = [(t, x)…]: x del cuerpo y piernas de cada paseo, con el pie de apoyo clavado
    x = keys(L, t)
    for (a, p), (b, q) in zip(L, L[1:]):
        if a <= t < b and abs(q - p) > .03: lg, w = pasos(abs(x - p), abs(q - p), 1 if q > p else -1, who, C0); return x, dict(legIK=lg), w
    return x, {}, 0
def frio(t, sd, a=1.0, pat=1.0):   # tiritar con TODO el cuerpo: rachas de temblor de la cadera a los hombros, encogido, rodillas juntas y pataditas en el suelo
    env = (.35 + .65 * ss(-.2, .5, math.sin(t * 2.3 + sd) + .35 * math.sin(t * 5.1 + 2 * sd))) * a; w = 2 * pi * 8.6; tr = math.sin(t * w + sd); tr2 = math.sin(t * w - .9 + sd)
    p = (t * 2.15 + sd * .37) % 1; ra = ss(-.15, .35, math.sin(t * 1.55 + sd * 1.7)) * pat; lado = p < .5; v = (p % .5) / .5; up = math.sin(pi * v) ** 2 * ra
    return dict(lg=ik(10 * tr * env + (46 if lado else -46) * up, 52 * a + 11 * tr2 * env - 22 * up, L=(14 * a, 0 if lado else 0) if lado else (14 * a + 10 * up, -125 * up), R=(-14 * a - 10 * up, -125 * up) if lado else (-14 * a, 0), k=.55), lean=2.2 * tr2 * env + (4 if lado else -4) * up, head=[8 * math.sin(t * w - 1.6 + sd) * env - (7 if lado else -7) * up, 24 * a + 7 * tr * env + 12 * up, 2.2 * tr2 * env - (3 if lado else -3) * up], b=[10 * tr * env, 9 * tr2 * env])
# ================= efectos =================
NIEVE = dict(col="#eef5fb", som="#b9cbdc", ink=0, ic="#8aa0b4"); HOLL = dict(col="#4a4b55", som="#2c2d36", ink=0, ic="#222")
def polvareda(c, x, n=14, r=.12, sd=50, v=1.0):
    k = max(0, 1 - x / .55); return [[round(c[0] + math.cos(j / n * 6.28 + H(j, sd)) * (.15 + .75 * v * eo(x / .5) * (.5 + H(j, sd + 1))), 3), round(c[1] + .05 + .35 * x * H(j, sd + 2), 3), round(c[2] + math.sin(j / n * 6.28) * .25, 3), round(r * 1.5 * (.5 + .8 * H(j, sd + 3)) * (.5 + x * 1.6) * k, 4)] for j in range(n)]
def polvo(s, t, t0, c, n=14, r=.12, sd=50, v=1.0, d=NIEVE):
    if 0 <= t - t0 < .54: s.bg.append(dict(t="masa", b=polvareda(c, t - t0, n, r, sd, v), **d))
def salta(t, t0, Q, V, n, sd, k, s0=1.0, disp=1.0, suelo=0, vida=1.4, g=4.9, reposa=0):   # cosas que vuelan de verdad: salen de Q con velocidad V y caen
    o = []
    for j in range(n):
        y = t - t0
        if y < 0 or y > vida: continue
        v = [V[q] * (.75 + .5 * H(j, sd + q)) + (H(j, sd + 3 + q) - .5) * disp for q in range(3)]; p = [Q[q] + v[q] * y for q in range(3)]; p[1] -= g * y * y; w = y
        if p[1] < suelo:
            if not reposa: continue
            tf = (v[1] + math.sqrt(max(0, v[1] ** 2 + 4 * g * max(0, Q[1] - suelo)))) / (2 * g); w = tf; p = [Q[0] + v[0] * tf, suelo, Q[2] + v[2] * tf]
        q = 1 if not reposa else min(1, (vida - y) / .25)
        o.append(dict(k=k, p=r3(p), r=[round(H(j, sd + 7) * 6 + w * 8, 2), round(H(j, sd + 8) * 6 + w * 6, 2), round(w * 5 * (H(j, sd + 9) - .5), 2)], s=round(s0 * (.7 + .6 * H(j, sd + 12)) * q, 3)))
    return o
def bocanada(t, t0, c, n, sd, k, r0=.10, dr=.18, sube=.5, vida=.9, ab=.3, v=(0, 0, 0)):   # bolas de humo que salen, crecen y se deshacen
    o = []
    for j in range(n):
        y = (t - t0 - .05 * H(j, sd)) / (vida * (.7 + .5 * H(j, sd + 1)))
        if not 0 <= y < 1: continue
        e = eo(y, 2); q = min(1, y / .12) * (1 - max(0, (y - .45) / .55) ** 1.5)
        o.append(dict(k=k + ("C" if k == "holl" and j % 3 == 0 else ""), p=r3([c[0] + (H(j, sd + 2) - .5) * 2 * ab * (.25 + e) + v[0] * e, c[1] + (H(j, sd + 3) * .6 + .4) * sube * e + v[1] * e, c[2] + (H(j, sd + 4) - .5) * ab * (.3 + e) + v[2] * e]), r=[j, j * 2, 0], s=round((r0 + dr * e) * (.7 + .6 * H(j, sd + 5)) * q, 3)))
    return o
def humea(t, c, n, sd, k="holl", r=.07, sube=.55, ab=.12, per=1.1, a=1):   # humo que sale sin parar de un sitio (c puede ser función del tiempo)
    o = []
    for j in range(n):
        y = (t / per + H(j, sd)) % 1; m = int(t / per + H(j, sd)); p = c(t - y * per) if callable(c) else c
        o.append(dict(k=k + ("C" if k == "holl" and (j + m) % 3 == 0 else ""), p=r3([p[0] + ab * (H(j + 31 * m, sd + 1) - .5) * (.4 + 1.6 * y), p[1] + sube * y, p[2] + ab * (H(j + 31 * m, sd + 2) - .5) * (.4 + y)]), r=[j, j * 2 + m, 0], s=round(a * r * (.45 + 1.1 * y) * min(1, y / .1) * (1 - max(0, (y - .5) / .5) ** 1.6), 3)))
    return [q for q in o if q["s"] > .004]
def sacude(s, t0, dx, dy, d=.55):
    y = s.t - t0
    if 0 <= y < d: s.fx.append(dict(t="sacude", dx=round(dx * math.exp(-y * 8) * math.sin(s.i * 2.6), 1), dy=round(dy * math.exp(-y * 8) * math.sin(s.i * 3.7), 1), z=round(1.1 * math.exp(-y * 8) * max(abs(dx) / 540, abs(dy) / 960), 4)))
def flare(s, t0, Q, r=90, d=.25, l=5):
    y = s.t - t0
    if 0 <= y < d: s.fx.append(dict(t="flare", p=r3(Q), r=round(r * (1 - y / d), 1), rot=.4, l=l))
def trazo(s, t0, d, A, B, w=15):
    y = (s.t - t0) / d
    if -.01 <= y < 1.6: q = min(1, y + .35); p = max(0, y - .45); s.fx.append(dict(t="traza96", p0=r3(mix(A, B, min(p, .98))), p1=r3(mix(A, B, q)), w=w, a=round(.95 * min(1, max(0, (1.6 - y) / .6)), 2)))
def chispazo(s, t0, Q, r=24, d=.13):
    y = s.t - t0
    if 0 <= y < d: s.fx.append(dict(t="chispa", p=r3(Q), r=round(r * (1 - .35 * y / d), 1)))
def vaho(s, Q, sd, per, a=.55, r=.10, dx=.0, on=1):   # el aliento: bocanadas blancas desde la boca
    if on <= 0: return
    b = []
    for k in range(2):
        y = (s.t / per + H(sd, 5) + k * .5) % 1; e = eo(y, 2); al = a * on * min(1, y / .25) * (1 - y) ** 1.4
        if al > .02:
            for j in range(3): b.append([round(Q[0] + dx * (.42 + .50 * e) + .05 * (j - 1) * (1 + e), 3), round(Q[1] - .02 + .12 * e + .03 * (j % 2), 3), round(Q[2] + .12 + .16 * e, 3), round(r * (.5 + 1.2 * e) * (.8 + .2 * j), 3), round(al, 3)])
    if b: s.fx.append(dict(t="vapor92", b=b))
def boca_de(who, foot, dx=0): return [foot[0] + dx, foot[1] + CAB[who] - .12, foot[2]]
# ================= sitios =================
FY, LY, NX, NZ, TL, X1 = -2.35, 1.55, 1.15, -12.4, 1.27, 200; FUERA = [0, -80, 0]
SX, SZ = NX - .52, NZ - .50; AG = [SX, LY + .013, SZ - .06]; YD = [NX + .52, LY + .02, NZ - .98]
PT = [-.07, FY + .05, .10]; BOCA = [PT[0], PT[1] + TL, PT[2]]; EST = [1.0, FY, -.30]; COL = [1.0, FY + .96, -.30]
_HF = json.load(open(os.path.join(AQUI, "hf99.json")))
def G_(x, z):   # altura de la nieve
    a = max(0, min(47.99, (x + 6) / .25)); b = max(0, min(63.99, (z + 17) / .25)); i, j = int(a), int(b); u, v = a - i, b - j
    return (_HF[j][i] * (1 - u) + _HF[j][i + 1] * u) * (1 - v) + (_HF[j + 1][i] * (1 - u) + _HF[j + 1][i + 1] * u) * v
TAX = 1.20; C1P = [.42, G_(.42, -4.6), -4.6]; C2P = [-.85, G_(-.85, -13.6), -13.6]      # donde caen la corta y la larga
HX, HZ = .95, -7.0; HG = G_(HX, HZ)
LAP = [SX + .02, LY + .84, SZ + .34]      # la manta
# ================= tiempos =================
T_YA = .52; T_PO = T_YA + .80; T_TOS = tw(0, "única"); T_ZO = tw(0, "con") - .30; T_FUE = T_ZO + .42; T_VU = tw(0, "a") - .10; T_RA = T_VU + .10; T_RB = T_RA + 1.05
T_SA = T0[1] - .42; T_HIE = tw(1, "carámbanos") + .30; T_NOS = tw(1, "«¡Nos"); T_TU = tw(1, "tú") - .05; T_CAR = tw(1, "cargas")
T_GR = T_NOS - .14; T_ROM = T_NOS + .36; T_SU = T_TU - .04; T_CG = T_SU + .40; T_PON = T_CG + .40; T_BON = T_PON + .62; T_ALU = T_BON + .22; T_IN = T0[2] - .16; T_EL = tw(2, "«El"); T_LUE = tw(2, "viene") - .22
T_NO = T0[3] - .22; T_AL0 = tw(3, "Forra") - .10; T_AL1 = tw(3, "vuelta…", 1, True) + .02; T_TI = T_AL1 - .16; T_SN = T_TI + .42; T_PL = tw(3, "planta") + .16; T_CIE = tw(3, "mirando") - .05
T_MO = T0[4] - .34; T_DES = tw(4, "«Deshollinador,"); T_ESP = tw(4, "¿esperas"); T_NOE = tw(4, "Noel?»") + .05; T_PLO = ult(4) - .02; T_SUB = T_MO + .62; T_PUF = T_DES - .20; T_CAL = T_NOE - .40
T_NI = T0[5] - .30; T_SOR = tw(5, "tiene") - .1; T_MAN0 = tw(5, "manta") - .15; T_PLA = tw(5, "plancha") - .55; T_BAL = [tw(5, "plancha") + .06, tw(5, "acero") - .02, tw(5, "todo") - .06, tw(5, "rebota.") - .06, tw(5, "rebota.") + .26]
T_LA = T0[6] - .30; T_DRO = tw(6, "tubo.") - .22; T_P1 = tw(6, "¡Pof!"); T_COR = T_P1 + .92; T_L2 = tw(6, "corta.") - .15; T_DR2 = tw(6, "Otra.") + .02; T_P2 = tw(6, "¡Pof!", 1); T_LAR = T_P2 + 1.02
T_SAL = tw(7, "saluda") - .25; T_YA8 = tw(7, "«¡Ya")
C1 = T0[8] - .06; T_TAP = tw(8, "tapa") - .05; T_B1 = tw(8, "cara.") - .22; T_CAR1 = T_B1 + .24; T_B2 = tw(8, "tiras", 1) + .0; T_ENC = T_B2 + .92
C2 = T0[9] - .06; T_BP = tw(9, "delante.") - .05; T_ARR = tw(9, "Por", 1) - .42; T_ME = tw(9, "no") + .16
T_ENCI = T_ME + .90; T_DR3 = T_ENCI + .42; T_L = tw(10, "sube…") - .06; T_AP0 = T_L + .95; T_AP1 = T_AP0 + 1.12; T_MAN = tw(10, "manta.") + .02
T_COG = T_MAN + .30; T_LEE = tw(11, "«¿Sardinas?»"); T_NOP = T0[12] - .05; T_POL = tw(12, "Pólvora.") + .10
T_BUM = T0[13]; T_ATE = T_BUM + .80; T_HOG = T_BUM + 1.18; T_COR2 = tw(13, "salen") - .10
T_CRU = T0[14] - .34; T_MANOS = tw(14, "a") - .05
T_FI = T0[15] - .30; T_NOT = tw(15, "«¿No"); T_LAT = tw(15, "otra") + .02; T_FIN = ult(15)
# ================= tubo =================
def _mouth(m, r): return [m[0] + .77 * math.sin(r), m[1] - .77 * math.cos(r), m[2]]   # del sitio de la boca al punto por donde se agarra (a .5 del codo)
R0 = pi + .20; M0 = _mouth([.99, FY + .98, -.28], R0); R1 = pi + .46; M1 = _mouth([.97, FY + 1.16, -.22], R1)
TUBO = [(0, M0 + [R0]), (T_YA, M1 + [R1]), (T_YA + .16, [.50, -.80, .28, pi + 1.05]), (T_YA + .42, [.56, -1.30, .44, pi + 2.35]), (T_PO, [.60, FY + .52, .52, 2 * pi + .04])]
DX = -.42      # adonde lo aparta el sargento
HOMBRO = [DX, FY + 1.42, .10, 2 * pi - 1.45]
CC, RR = [PT[0], .20], .68      # la vuelta que da corriendo alrededor del tubo
def av_(t): u = lin(T_AL0, T_TI, t); a = .16; return (u * u / (2 * a) if u < a else u - a / 2 if u < 1 - a else 1 - a - (1 - u) ** 2 / (2 * a)) / (1 - a)
def fi_(t): return pi - 4 * pi * av_(t)
def tubo(t):   # → posición del codo y giro
    if t < T_YA + .16: q = mix(TUBO[0][1], TUBO[1][1], acto([(0, [.10]), (.15, [.50]), (.28, [.12]), (.37, [.15]), (T_YA, [1.0])], t)[0]) if t < T_YA else mix(TUBO[1][1], TUBO[2][1], eo((t - T_YA) / .16, 2)); q[3] += .022 * math.sin(t * 62) * (t < T_YA)
    elif t < T_PO: q = curva([(T_YA + .10, TUBO[1][1])] + TUBO[2:], t)
    else:
        q = list(TUBO[-1][1]); q[1] += .05 * hop((t - T_PO) / .14) * (t < T_PO + .14); q[3] += .05 * golpe(t, T_PO, 7, 18)
        if t > T_GR: q[3] += .035 * zar(t - .08) * (t < T_SU + .3)
        if t > T_CG:      # el sargento lo sube a la estufa: no encaja, baila y se le vuelca encima
            b = ss(0, .40, t - T_CG); k = [.95, FY + 1.02, .02]; y = t - T_PON; w = max(0, min(1, y / .30)) * (y < T_BON - .26 - T_PON); th = .62 * ei((t - T_BON + .28) / .28, 1.7) if t < T_BON else .62 - .20 * hop((t - T_BON) / .30) - .05 * ss(T_BON, T_BON + .2, t)
            if t < T_BON - .28: th = 0
            r = 2 * pi + th + .15 * w * math.sin(y * 21); z = mix(k[2], .10, th / .62); up = .11 * abs(math.sin(y * 11)) * (0 < y < T_BON - .28 - T_PON); g = [k[0] - .5 * math.sin(r), k[1] + up + .5 * math.cos(r), z, r]
            q = mix(q, g, b); q[1] += .10 * hop(b)
        q = mix(q, [-.02, FY + .52, .50, 2 * pi], ss(T_ALU + .04, T_ALU + .40, t))      # el deshollinador lo recoge entre la nieve
        q = mix(q, HOMBRO, back(lin(T_LUE, T_LUE + .38, t), 1.5)); q[3] += (.10 * golpe(t, T_LUE + .36, 4.5, 9) - .13 * hop((t - T_LUE - .52) / .42)) * (t > T_LUE + .36)      # con el peso se balancea: el sargento se agacha dos veces
        if T_LUE < t < T_NO + .66: cd = act_dz(t); w = ss(T_LUE + .06, T_LUE + .30, t) * (1 - ss(T_NO, T_NO + .3, t)); q[0] += w * (cd[0] * UN + .20 * math.sin(math.radians(cd[2]))); q[1] -= w * cd[1] * UN
        a = ss(T_NO, T_NO + .66, t); q = mix(q, [PT[0], FY + .52, PT[2], 2 * pi], a); q[1] += .10 * hop((t - T_NO) / .60) + .045 * hop((t - T_NO - .66) / .13) * (t < T_NO + .79); q[3] += .05 * golpe(t, T_NO + .66, 6, 18)
        if T_AL0 < t < T_TI: q[3] += .035 * math.cos(fi_(t) + .5) * -1; q[0] += .012 * math.sin((t - T_AL0) * 17)
        ti = ss(T_TI, T_TI + .16, t) * (t < T_SN) + (golpe(t, T_SN - .02, 9, 26) * -.6 if t >= T_SN else 0); q[3] += .13 * ti; q[0] -= .05 * ti
        if t > T_PL - .42: q[1] += .52 * (ss(T_PL - .34, T_PL - .12, t) if t < T_PL - .12 else 1 - ei((t - T_PL + .12) / .12, 1.6)) + .03 * lin(T_PL - .12, T_PL, t); q[3] -= .10 * hop((t - T_PL + .42) / .42)
        if t > T_PL: q[1] = PT[1] + .5; q[3] = 2 * pi + .035 * golpe(t, T_PL, 6, 26)
        for a in (T_SUB + .2, T_CAL): q[3] += .035 * golpe(t, a, 6, 20)
        q[1] += .05 * golpe(t, T_PUF, 8, 24)
        for a, k in ((T_P1, 1), (T_P2, 1), (T_L, 1.5)): q[1] += k * (-.05 * math.exp(-(t - a) * 9) * math.cos((t - a) * 26) if t >= a else 0)
    r = q[3]; return [q[0] + .5 * math.sin(r), q[1] - .5 * math.cos(r), q[2]], r
def tp(t, d, dz=.13): p, r = tubo(t); return [p[0] - d * math.sin(r), p[1] + d * math.cos(r), p[2] + dz]
# ================= latas =================
def arco(t, t0, D, A, B, h):
    u = lin(t0, t0 + D, t); return [A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u + 4 * h * u * (1 - u), A[2] + (B[2] - A[2]) * u]
ALT = [.30, 8.70, -.6]
def lata3(t):   # la tercera: sube, se para arriba y cae en la manta
    if t < T_AP0: u = lin(T_L, T_AP0, t); e = 1 - (1 - u) ** 2.2; return [mix(BOCA[0], -.38, ss(0, 1, u)), BOCA[1] + (8.75 - BOCA[1]) * e, mix(.10, -.55, u ** 1.4)]
    if t < T_AP1: u = (t - T_AP0) / (T_AP1 - T_AP0); return [mix(-.38, -.30, u), 8.75 + .16 * hop(u), -.55 - .75 * (.6 * u + .4 * u * u)]
    u = lin(T_AP1, T_MAN, t); e = u ** 1.9; b = ss(0, 1, u); return [mix(-.30, LAP[0], b), mix(8.75, LAP[1], e), mix(-1.30, LAP[2], .35 * u + .65 * b)]
def gir3(t): v = lambda x: 3.6 * lin(T_L, T_AP0, x) ** .6 + 1.0 * lin(T_AP0, T_AP1, x) + 5.2 * lin(T_AP1, T_MAN, x) ** 1.5; k = v(t); return [-.75 + .28 * math.sin(k * 1.1), .25 + .35 * math.sin(k * .7), -.22 + .55 * math.sin(k)]
def mk(t): return 1 - .95 * lin(T_MAN, T_BUM - .05, t)      # mecha que queda
# ================= cámara =================
def V7(px, py, pz, lx, ly, lz, f): return [px, py, pz, lx, ly, lz, f]
def dr(a, b, t0, t1, e=1): return lambda t: mix(a, b, ss(t0, t1, t) if e else lin(t0, t1, t))
def rig(t): return .030 * N(t * 1.3, 1), .026 * N(t * 1.1, 5)
def cam_me(t):   # pegada a la lata
    c = lata3(t); o = curva([(T_L, [-.02, .75, 1.55, .12, -1.0, -.1, 50]), (T_L + .40, [-.04, 1.35, 1.0, .20, -1.2, -.30, 51]), (T_AP0, [-.22, 2.10, 1.55, .36, -.3, -4.6, 60]), (T_AP1, [-.24, 2.35, 1.70, .46, .1, -6.6, 62]), (mix(T_AP1, T_MAN, .62), [-.16, 1.75, 1.60, .74, 1.7, -12.4, 55]), (T_MAN, [-.02, 1.55, 1.95, .84, 2.0, -12.8, 52])], t)
    return [c[0] + o[0], c[1] + o[1], c[2] + o[2]] + o[3:]
def cam_c2(t):   # persigue la lata larga
    return V7(*curva([(T_P2, [-.05, 2.20, 3.95, .22, .08, -4, 56]), (T_P2 + .45, [-.25, 3.9, .3, .05, 2.2, -9, 55]), (T_LAR - .05, [.10, 4.0, -7.0, -.10, 1.95, -13.2, 50]), (T_LAR + .5, [.20, 3.95, -7.5, .10, 2.15, -13.0, 47])], t))
def cam_vu(t):   # rodea el tubo al revés que él y baja con las vueltas
    u = ss(T_AL0 - .25, T_TI + .10, t); a = mix(.68, -.50, u); d = mix(3.95, 3.85, u); return V7(-.07 + d * math.sin(a), mix(.62, -1.75, u), .20 + d * math.cos(a), mix(.06, -.62, u ** 1.5), mix(-1.32, -1.14, u), .18, 46)
PL = [
 (-9, .1, dr(V7(.20, -.44, 4.66, .21, -.80, 0, 48), V7(.23, -.46, 4.46, .24, -.80, 0, 48), 0, T_ZO)),
 (T_ZO, .36, dr(V7(.55, -.30, 4.2, 1.00, 2.42, -12.6, 12.5), V7(.55, -.30, 4.2, 1.02, 2.45, -12.6, 11.2), T_ZO, T_VU, 0)),
 (T_VU, .32, dr(V7(.15, -.50, 4.70, .10, -.72, 0, 50), V7(.02, -.52, 4.55, -.04, -.78, 0, 49), T_VU, T_SA)),
 (T_SA, .62, dr(V7(1.95, -.70, 3.25, -.34, -.95, .35, 45), V7(1.75, -.74, 3.05, -.36, -.93, .35, 44), T_SA + .3, T_NOS)),
 (T_NOS - .36, .46, dr(V7(.42, -1.30, 3.16, -.45, -.92, .45, 44), V7(.12, -1.36, 3.08, -.50, -.88, .45, 43.5), T_NOS, T_SU)),
 (T_SU - .02, .58, dr(V7(.85, -1.78, 4.35, .17, -1.02, 0, 47), V7(.55, -1.84, 4.20, .14, -.98, 0, 47), T_CG, T_ALU)),
 (T_ALU + .10, .50, dr(V7(-.86, -.92, 2.45, -.42, -.70, .42, 37), V7(-.76, -.88, 2.30, -.42, -.70, .42, 35), T_IN, T_LUE)),
 (T_LUE - .16, .40, dr(V7(-1.05, -1.50, 3.65, -.06, -1.05, .10, 47), V7(-.80, -1.42, 3.65, -.02, -1.05, .10, 47), T_LUE, T_NO)),
 (T_NO + .02, .85, cam_vu),
 (T_SN - .04, .34, dr(V7(-1.45, -2.0, 3.85, -.52, -1.12, .10, 47), V7(-1.0, -2.10, 3.25, -.44, -.80, .10, 52), T_PL + .1, T_CIE + .35)),
 (T_MO - .06, .70, dr(V7(.62, .72, 2.35, .05, -1.12, .12, 47), V7(.42, .60, 2.10, .06, -1.06, .12, 45), T_MO + .3, T_PUF)),
 (T_PUF + .14, .62, dr(V7(-.75, -.36, 4.25, .13, -.98, .05, 47), V7(-.25, -.52, 4.0, .13, -.98, .05, 47), T_DES + .4, T_NI)),
 (T_NI, .95, dr(V7(.35, 4.0, -8.5, .98, 2.52, -12.6, 43), V7(2.15, 3.25, -8.95, .94, 2.50, -12.7, 42), T_NI + .5, T_PLA)),
 (T_PLA, .75, dr(V7(-.85, 2.72, -8.1, .62, 2.50, -11.8, 45), V7(-.45, 2.62, -8.4, .66, 2.50, -11.8, 44), T_PLA + .3, T_LA)),
 (T_LA, .95, dr(V7(.14, -.44, 5.0, .14, -.88, 0, 48), V7(.13, -.48, 4.82, .13, -.92, 0, 48), T_LA + .5, T_P1)),
 (T_P1 + .02, .62, dr(V7(-.05, 2.25, 4.15, .25, .10, -4, 57), V7(-.05, 2.20, 3.95, .22, .08, -4, 56), T_P1 + .3, T_P2)),
 (T_P2 + .04, .30, cam_c2),
 (T_SAL - .1, .70, dr(V7(.58, 3.72, -8.4, .80, 2.62, -12.7, 43), V7(.70, 3.60, -8.7, .84, 2.62, -12.7, 42), T_SAL, C1)),
 (C1, 0, dr(V7(X1 - .06, 1.30, 5.25, X1 - .06, .92, 0, 48), V7(X1 - .05, 1.28, 4.95, X1 - .04, .92, 0, 48), C1, T_B2)),
 (T_B2 + .10, .60, dr(V7(X1 + .02, 1.40, 5.0, X1 + .02, 1.04, 0, 48), V7(X1 + .26, 1.22, 4.1, X1 + .30, .86, 0, 47), T_ENC - .1, C2)),
 (C2, 0, dr(V7(-.10, 2.55, -7.7, 1.05, 2.40, -11.8, 43), V7(.10, 2.55, -7.9, 1.05, 2.40, -11.8, 42), C2, T_ARR)),
 (T_ARR, .72, dr(V7(2.35, 7.0, -9.1, .96, 2.0, -12.65, 43), V7(2.05, 7.2, -9.4, .96, 2.0, -12.65, 41), T_ARR + .5, T_ME)),
 (T_ME, .95, dr(V7(-.16, -.58, 4.30, -.16, -.94, 0, 46), V7(-.20, -.60, 4.10, -.20, -.92, 0, 45), T_ME + .6, T_L)),
 (T_L + .02, .42, cam_me),
 (T_MAN - .04, .50, dr(V7(.88, 3.45, -9.0, 1.04, 2.62, -12.8, 42), V7(.90, 3.38, -9.3, 1.0, 2.66, -12.8, 41), T_MAN + .2, T_NOP)),
 (T_NOP, .55, dr(V7(.72, 3.24, -10.0, .74, 2.64, -12.9, 41), V7(.68, 3.24, -10.35, .70, 2.68, -12.9, 39), T_NOP, T_BUM)),
 (T_BUM, .34, dr(V7(.95, 2.35, -2.9, 1.05, 2.15, -12, 53), V7(.95, 2.05, -2.6, 1.0, 1.65, -12, 52), T_BUM + .2, T_COR2)),
 (T_COR2 - .15, .80, dr(V7(.10, 1.55, -2.8, .10, 1.32, -10, 48), V7(-1.75, 1.50, -3.0, -1.80, 1.30, -10, 47), T_COR2 + .1, T_CRU + .3)),
 (T_CRU, .85, dr(V7(.56, 1.85, -1.2, .72, .85, -7, 51), V7(.56, 1.72, -1.6, .70, .92, -7, 51), T_CRU + .4, T_FI)),
 (T_FI, .80, dr(V7(.86, 1.42, -2.55, .92, .98, -6.8, 45), V7(.84, 1.36, -2.95, .88, 1.02, -6.8, 44), T_FI + .4, TOT)),
]
def camara(t):
    v = None
    for t0, d, f in PL:
        if t < t0: break
        w = 1 if d == 0 or v is None else lin(t0, t0 + d, t); w = w * w * w * (w * (6 * w - 15) + 10); b = f(t)
        if t0 == T_BUM: w = 1 if t >= t0 + d else eo((t - t0) / d, 3)
        v = b if v is None or w >= 1 else mix(v, b, w)
        if t0 in (T_NI, T_LA, T_ME) and 0 < w < 1: v[1] += 2.4 * hop(w); v[4] += 1.2 * hop(w)      # vuela por encima de la tierra de nadie, no atraviesa nada
    a, b = rig(t); k = v[6] / 50; return [v[0] + a * k, v[1] + b * k, v[2]], [v[3] + a * .4 * k, v[4] + b * .4 * k, v[5]], v[6]
VIAJES = [(t0, d) for t0, d, _ in PL if t0 in (T_NI, T_LA, T_ME, T_CRU)]
class S: pass
# ================= trinchera =================
AGA = [T_P1 - .26, T_P2 - .20, T_L - .30]      # se agacha y se tapa las orejas justo antes de cada ¡pof!
def agacha(t): return max([hop(lin(a, a + .20, t) * .5) * (1 - ss(a + .50, a + 1.05, t)) for a in AGA] + [0])
def rafaga(t, s):   # la ametralladora barre el borde: nieve, sacos y chispas de izquierda a derecha
    MZ = [NX, LY + .66, NZ + 1.88]
    for k in range(9):
        a = T_FUE + k * .085
        if a > T_VU + .2: break
        flare(s, a, MZ, 104 if k % 2 else 80, .11, 6)
        s.ob += bocanada(t, a, [MZ[0] + .25, MZ[1] - .02, MZ[2]], 2, 300 + k, "nube", .05, .12, .25, .5, .16, (.75, 0, 0))
    fu = T_FUE + 8 * .085; e = ss(T_FUE - .03, T_FUE + .25, t) * (1 - ss(fu, fu + .55, t))
    if e > 0: s.flash = 1.5 * e; s.fp = [MZ[0], MZ[1] + .05, MZ[2] + .34]; s.fr = 1.5
    n = 13
    for k in range(n):
        a = T_RA + (T_RB - T_RA) * k / (n - 1); x = -1.45 + 3.2 * k / (n - 1); Q = [x, .13 + .08 * H(k, 9), -1.06]
        trazo(s, a - .07, .07, [MZ[0], MZ[1], MZ[2]], Q, 13); chispazo(s, a, Q, 30 + 14 * H(k, 4), .10); flare(s, a - .04, MZ, 46, .08, 4)
        s.ob += salta(t, a, Q, [0, 2.1, 1.0], 5, 310 + k * 7, "nieveT", 1.05, 1.5, FY + .02, 1.0) + salta(t, a, Q, [0, 1.6, 1.3], 2, 311 + k * 7, "astilla", .9, 1.6, FY + .02, 1.0) + bocanada(t, a, Q, 4, 312 + k * 7, "nube", .05, .15, .5, .55, .16, (0, 0, .3))
        if k % 3 == 0: sacude(s, a, 15, 20, .22)
def tiritona(t, f, a): return a * math.sin(t * f) * (.65 + .35 * math.sin(t * 2.7 + f))
def lata2(m=0, s=.86, **k): return dict(k="lataM", s=s, **(dict(m=1) if m else {}), **k)
def rollo(t):   # el rollo de alambre, entre él y el tubo: siempre delante del cuerpo según mira la cámara
    c = camara(t)[0]; u = av_(t); a = fi_(t); y = FY + mix(.52, 1.06, u)
    if t < T_AL0: x, z, dx = keys([(T_NO, DX), (T_NO + .62, CC[0] - RR)], t), CC[1], .30; y += .17 * hop((t - T_NO - .90) / .30) - .05 * hop((t - T_NO - 1.16) / .16)
    elif t < T_TI: x, z, dx = CC[0] + RR * math.cos(a), CC[1] + RR * math.sin(a), -.34 * math.cos(a)
    else: ti = ss(T_TI, T_TI + .15, t); x, z, dx = CC[0] - RR, CC[1], mix(.34, -.24, ti) - .10 * hop((t - T_SN + .12) / .24); y = mix(FY + 1.06, FY + .98, ti)
    n = math.hypot(c[0] - x, c[2] - z); return [x + dx + .40 * (c[0] - x) / n, y, z + .40 * (c[2] - z) / n]
UN = .000847      # una unidad de dibujo en metros
def corre(p, k, who, C=1000, amp=1.0, st=.36):   # carrera: el pie pisa clavado un rato corto y hay un momento con los dos en el aire
    m = C * st / 2; e = max(0, 2 * m + 60 - 2 * LXP[who]) / 2; o = {}
    for q, off, sg in (("R", 0, 1), ("L", .5, -1)):
        u = (p + off) % 1
        if u < 1 - st: v = u / (1 - st); x = -m + 2 * m * ss(0, 1, v); y = -(150 * math.sin(pi * v) ** .8); r = 26 * math.sin(2 * pi * v)
        else: v = (u - 1 + st) / st; x = m - 2 * m * v; y = 0; r = 0
        o[q] = [round((x * k + sg * abs(k) * e) * amp, 1), round(y * amp, 1)]; o["r" + q] = round(r * k * amp, 1)
    vu = (.5 + .5 * math.cos(4 * pi * (p - (1 - st - .5) / 2))) ** 2; d = dict(hip=[round(-20 * math.sin(2 * pi * p) * amp, 1), round((78 - 46 * vu) * amp, 1)], L=o["L"], R=o["R"], rotL=o["rL"], rotR=o["rR"], kneeL=round(.8 * amp, 3), kneeR=round(.8 * amp, 3))
    if abs(k) > .3: d["knee"] = "R" if k > 0 else "L"; d["kneeL"] = d["kneeR"] = round(.9 * amp * lin(.3, .6, abs(k)), 3)
    return d, math.sin(2 * pi * p), vu
def zar(t):   # el sargento lo zarandea: +1 = lo empuja, -1 = tira de él hacia su cara. Cada sacudida es distinta
    if t < T_GR - .06 or t > T_SU + .40: return 0
    return acto([(T_GR - .06, [0]), (T_GR + .06, [-.45]), (T_GR + .23, [1.0]), (T_GR + .43, [-1.0]), (T_GR + .60, [.85]), (T_GR + .78, [-.75]), (T_GR + .93, [.95]), (T_GR + 1.10, [-1.05]), (T_SU - .02, [-.85]), (T_SU + .14, [.35]), (T_SU + .40, [0])], t)[0]
def act_dz(t):   # el deshollinador trabaja con todo el cuerpo: [cadera x, cadera y (+ = se agacha), tronco, cabeza x, cabeza y, cabeza giro]
    K = [(0, [-30, 90, -9, -6, 4, -4]), (.14, [-96, 130, -20, -16, 10, -12]), (.27, [24, 50, 1, 6, -6, 4]), (.37, [46, 150, 7, 10, 14, 7]), (T_YA, [-100, 175, -22, -18, 6, -13]), (T_YA + .13, [-60, 60, -23, -18, -16, -14]), (T_YA + .31, [-26, 165, -10, 12, 14, 7]), (T_YA + .54, [14, 50, 1, -4, -4, 0]), (T_PO + .05, [46, 150, 10, 10, 14, 7]), (T_PO + .27, [-14, 14, -4, -4, -5, -4]), (T_PO + .52, [0, 0, 0, 0, 0, 0]), (T_SA + .30, [0, 0, 0, 0, 0, 0]), (T_SA + .62, [26, 26, 4, 5, 8, -5]), (T_SA + 1.05, [-6, 6, 0, -2, -8, -2]), (T_HIE - .02, [30, 24, 3, 3, 2, 3]), (T_HIE + .10, [44, 70, 6, 10, 10, 6]), (T_HIE + .34, [10, 8, 0, 0, -8, -5]), (T_GR - .12, [26, 22, 3, 2, 4, 2]), (T_GR + .05, [0, 0, 0, 0, 0, 0]),
         (T_ALU - .04, [0, 0, 0, 0, 0, 0]), (T_ALU + .09, [4, 185, 2, 0, 24, 2]), (T_ALU + .26, [2, 110, 1, 0, 6, 0]), (T_ALU + .60, [0, 26, 0, 0, 0, 0]), (T_LUE - .26, [0, 10, 0, 0, 0, 0]), (T_LUE - .05, [44, 180, 10, 6, 12, 5]), (T_LUE + .13, [-14, -14, -8, -8, -10, -6]), (T_LUE + .33, [-46, 105, -11, 6, 8, 4]), (T_LUE + .54, [-14, 34, -4, 0, -4, -2]), (T_LUE + .76, [-22, 56, -6, 2, 2, 0]), (T_NO - .02, [6, 40, 2, 2, 2, 2]),
         (T_NO + .30, [10, 40, 4, 4, 4, 3]), (T_NO + .62, [34, 160, 9, 6, 14, 5]), (T_NO + .80, [-40, 215, -9, -8, 22, -6]), (T_NO + .98, [-14, 26, -5, 0, -8, -3]), (T_NO + 1.12, [20, 80, 5, 6, 10, 5]), (T_AL0 - .10, [-46, 150, -11, 4, 6, 2]), (T_AL0, [-10, 80, 2, 4, 4, 2])]
    return acto(K, t)
def act_tiro(t):   # pie en el tubo, tirón, ¡tang!, casi se cae; lo levanta y lo clava: [cadera x, y, tronco, cabeza x, y, giro, pie dcho x, y, giro, pie izdo x]
    K = [(T_TI, [16, 70, 3, 4, 2, 2, 0, 0, 0, 0]), (T_TI + .10, [40, 90, 9, 8, 6, 4, 330, -290, -10, -10]), (T_TI + .21, [-84, 150, -16, -8, -10, -6, 530, -250, -30, -60]), (T_TI + .31, [-62, 120, -12, -2, -2, 0, 530, -250, -30, -60]), (T_SN, [-122, 185, -23, -12, -16, -8, 530, -250, -30, -60]), (T_SN + .10, [-140, 50, -29, -24, -20, -16, 300, -230, -20, -120]), (T_SN + .23, [-90, 175, -11, 14, 14, 8, 90, -50, 6, -150]),
         (T_PL - .33, [24, 200, 9, 8, 16, 6, 30, 0, 0, -110]), (T_PL - .12, [-14, -26, -7, -8, -22, -6, 30, 0, 0, -70]), (T_PL + .01, [22, 245, 10, 6, 26, 6, 30, 0, 0, -70]), (T_PL + .12, [16, 180, 6, 2, 8, 2, 30, 0, 0, -60]), (T_PL + .32, [-6, 20, -3, -2, -6, -2, 14, 0, 0, -20]), (T_PL + .55, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0])]
    return acto(K, t)
def soldado(t, s):   # dz: ni tiembla
    ag_ = agacha(t); L, R = CAE, CAE; to = {}; oL = oR = None; le = 0; hd = [0, 0, 0]; sq = 0; tk = 0; fy = FY; x, lg, b = paseo(t, [(T_YA + .02, .06), (T_YA + .32, -.13), (T_PO - .20, -.13), (T_PO + .24, .06), (T_SU + .02, .06), (T_CG, DX), (T_NO, DX), (T_NO + .62, CC[0] - RR), (T_SN, CC[0] - RR), (T_PL - .15, -.66)], "dz"); fz = .42 if t < T_NO else mix(.42, CC[1], ss(T_NO, T_NO + .6, t)); nev = 0
    cara = en(t, [(0, "k_esfuerzo"), (T_YA + .30, "k_chulo"), (T_FUE + .1, "k_serio"), (T_SA, "k_chulo"), (T_GR, "k_serio"), (T_SU + .1, "k_chulo"), (T_ALU - .02, "k_serio"), (T_IN + .35, "k_orgullo"), (T_NO + .2, "k_chulo"), (T_TI, "k_esfuerzo"), (T_SN + .06, "k_chulo"), (T_PL - .34, "k_esfuerzo"), (T_PL + .22, "k_orgullo"), (T_CIE + .02, "k_chulo"), (T_MO + .4, "k_serio"), (T_NOE + .1, "k_chulo"), (T_LA, "k_chulo"), (T_P1 - .24, "k_esfuerzo"), (T_P1 + .45, "k_serio"), (T_P2 - .2, "k_esfuerzo"), (T_P2 + .4, "k_serio"), (C2, "k_malvado"), (T_L - .28, "k_esfuerzo"), (T_L + .4, "k_contento")])
    A = act_dz(t); cu = None
    if t < T_NO:
        y = t - T_YA; le, hd = A[2], A[3:]; w = 1 - ss(.16, .70, y) if y > 0 else 1; to = dict(R=tp(t, .5) + [1], L=(tp(t, .98) + [w]) if w > 0 else None); L = mz(P(230, -230), P(120, 40), ss(.42, .85, y)) if y > .1 else P(40, 60); R = P(190, 160, 1)
        lg = mas(lg, A[0], A[1]); br = 1 - ss(T_YA - .02, T_YA + .10, t)
        if br > 0: lg = ik(A[0], A[1], L=(-120 * br, 0), R=(46 * br, 0), rL=-6 * br, k=.75 * br + .1, rod="R")      # piernas abiertas para tirar
        ab = hop((t - T_TOS - .02) / 1.0); L = mz(L, P(150 + 70 * math.sin(t * 13), -190 - 30 * math.cos(t * 13), 1), ab ** .6) if ab > 0 else L; hd = [hd[0] - 10 * ab, hd[1] - 5 * ab, hd[2] - 6 * ab]; le -= 5 * ab      # la estufa le tose encima: se abanica
        if visto(t, T_VU - .1, T_SA + .1): z = hop((t - T_VU + .1) / (T_SA - T_VU + .2)) ** .5; sq += .05 * z; lg = ik(10 * z * math.sin(t * 7), 270 * z, L=(-40 * z, 0), R=(20 * z, 0), k=.95); hd = [0, 30 * z, 2 * math.sin(t * 9)]; le = -4 * z; L = mz(P(120, 40), P(60, -480, 1), min(1, z * 1.6))      # se encoge y se sujeta el gorro mientras barren el borde
        if T_GR - .1 < t < T_ALU + .8: cu = .45
        if t > T_GR - .06:      # lo zarandean, lo apartan, le quitan el tubo y le cae la nieve encima: se deja mover, pero ni se inmuta
            z, zv = zar(t - .03), zar(t - .02) - zar(t - .13); x += .035 * z; nev = back(lin(T_ALU, T_ALU + .16, t), 1.5)
            if t < T_SU + .10: zp, zn = max(0, min(1, z)), max(0, min(1, -z)); lg = ik(78 * z, 26 + 26 * abs(z), L=(-64 * zn, -46 * math.sin(pi * zn)), R=(64 * zp, -46 * math.sin(pi * zp)), rL=-8 * math.sin(pi * zn), rR=8 * math.sin(pi * zp), k=.7); le = 13 * zar(t - .06); hd = [-52 * zv, 4 + 9 * abs(zv), -13 * zv]
            elif t < T_CG + .3: u = hop((t - T_SU - .06) / .5); le = -11 * u + 2 * b; hd = [14 * u, 4, 9 * u]; lg = mas(lg, 0, 40 * u)      # lo quita de en medio de un empujón
            su = 1 - ss(T_SU - .10, T_SU + .08, t); co = ss(T_ALU + .06, T_ALU + .34, t); so = ss(T_LUE - .10, T_LUE + .24, t); br_ = hop((t - T_SU) / .7); R = mz(mz(P(190, 160, 1), P(-20, 420), ss(T_CG - .3, T_CG, t)), P(-20, 420), br_ ** .35); L = mz(P(120, 60), P(230, -110), br_)
            to = dict(R=tp(t, .5 if t < T_ALU else mix(.70, .82, so)) + [su if t < T_ALU else co], L=tp(t, .24) + [so if t > T_ALU else 0])
            if T_CG + .2 < t < T_ALU: w = ss(T_CG + .3, T_CG + .62, t); L = mz(L, P(-95, 240 + 5 * math.sin(t * 5), 1), w); R = mz(R, P(-80, 215, 1), w); hd = [8 * w, -4 * w + 3 * math.sin((t - T_CG) * 5), 6 * w]; le = 3 * w      # mira cómo no puede, de brazos cruzados
        if t > T_IN: tk = habla(t, T_EL, ult(2)); hd = [A[3] + 6 * math.sin((t - T_IN) * 2.1), A[4] - 9 * hop((t - T_EL + .15) / .5) + 5 * hop((t - T_EL - .12) / .4), A[5] + 6 * math.sin((t - T_IN) * 2.6)]; le = A[2] + 2.5 * math.sin((t - T_IN) * 2.1)
        if t > T_LUE - .2: cu = .3
    elif t < T_AL0:
        nev = 1; w = ss(T_NO + .30, T_NO + .62, t); to = dict(R=mix(tp(t, .82), tp(t, 1.05), ss(T_NO, T_NO + .5, t)) + [1 - ss(T_AL0 - .22, T_AL0 - .02, t)], L=tp(t, mix(.24, .45, ss(T_NO, T_NO + .3, t))) + [1 - ss(T_NO + .28, T_NO + .46, t)]); L = mz(P(110, 60, 1), P(-60, 260, 1), hop((t - T_NO - .40) / .5)); R = P(150, 100, 1); le, hd = A[2] + b, A[3:]; lg = mas(lg, A[0], A[1]); cu = .4
        if t > T_NO + .62: c = rollo(t); a = ss(T_NO + .62, T_NO + .84, t); c[1] -= .25 * (1 - a); s.ob.append(dict(k="rolloR", p=r3(c), r=[.35, round(t * 3, 2), .12], s=round(.3 + .8 * a, 3))); to["L"] = [c[0] - .10, c[1], c[2], ss(T_NO + .60, T_NO + .80, t)]
        if t > T_AL0 - .2: to["R"] = mix(tp(t, 1.05), [c[0] + .10, c[1], c[2]], ss(T_AL0 - .2, T_AL0, t)) + [1]
    elif t < T_PL - .44:      # corre alrededor con el rollo; al final, pie en el tubo y tirón
        c = rollo(t); a = fi_(t); u = av_(t); co = t < T_TI; nev = 1 - ss(T_AL0 + .10, T_AL0 + .25, t)
        x, fz = CC[0] + RR * math.cos(a), CC[1] + RR * math.sin(a); cm = camara(t)[0]; ca = math.atan2(cm[0] - x, cm[2] - fz); vx, vz = math.sin(a), -math.cos(a); k = (vx * math.cos(ca) - vz * math.sin(ca)) if co else 0; v = min(1, (av_(t + .02) - av_(t - .02)) / .04 * (T_TI - T_AL0))
        gi = 1 - ss(T_SN - .02, T_SN + .12, t); to = dict(L=[c[0] - .10, c[1], c[2], gi], R=[c[0] + .10, c[1], c[2], gi]); L = R = P(120, 60, 1)
        if co: lg0, b, vu = corre(4 * pi * RR * u / .92, k, "dz", 640, max(.15, v)); lg = dict(legIK=lg0); le = -11 * math.cos(a) * v + 6 * k * v + 3 * b * v; hd = [8 * k - 5 * b * v, 6 - 8 * u + 8 * (1 - vu) * v, 5 * k + 4 * b * v]; b = 0; cu = .5; fy = FY + .06 * vu * v
        else:
            q = act_tiro(t); lg = ik(q[0], q[1], L=(q[9], 0), R=(q[6], q[7]), rR=q[8], k=.55, rod="R"); le = q[2] + 1.0 * math.sin(t * 60) * (T_TI + .18 < t < T_SN); hd = q[3:6]; cu = .3; w = ss(T_SN + .02, T_SN + .12, t); L, R = mz(L, P(230, -150), w), mz(R, P(210, -190), w)
        if t < T_SN: s.ob.append(dict(k="rolloR", p=r3(c), r=[.35 if co else 1.2, round(t * 9 if co else T_TI * 9, 2), .12], s=round(1.1 - .35 * u, 3)))
        s.ob += salta(t, T_AL0 + .12, [x, FY + 1.95, fz], [-1.0, 1.6, .4], 16, 397, "nieveT", 1.3, 1.8, FY + .02, 1.3, 4.9, 1) if t < T_AL0 + 1.5 else []
        if t >= T_SN: chispazo(s, T_SN, [PT[0] - .15, FY + 1.15, PT[2] + .15], 34, .15)
        if co:
            for j in range(11): q = T_AL0 + .20 * j; s.ob += salta(t, q, [CC[0] + RR * math.cos(fi_(q)), FY + .04, CC[1] + RR * math.sin(fi_(q)) + .1], [0, 1.1, .4], 3, 398 + j, "nieveT", .7, 1.2, FY + .02, .5)
    elif t < T_MO + .2:
        uu = ss(T_PL - .44, T_PL - .26, t); u = uu * (1 - ss(T_PL + .18, T_PL + .56, t)); to = dict(L=tp(t, .52) + [u], R=tp(t, .98) + [uu]); ci = ss(T_CIE - .05, T_CIE + .25, t) * (1 - ss(T_MO - .22, T_MO + .16, t)); L = mz(mz(P(-60, 160, 1), P(150, 60, 1), ss(T_PL + .1, T_PL + .4, t)), P(150 + 22 * math.sin(t * 8), -430 - 18 * math.sin(t * 8), 1), ci); R = P(150, 80, 1); q = lin(T_PL - .42, T_PL - .12, t) * (t < T_PL)
        z = ss(T_CIE, T_CIE + .3, t); q = act_tiro(t); w = 1 - ss(T_PL + .45, T_PL + .6, t); le = q[2] - 3 * z; hd = [q[3] + 4 * z * math.sin(t * 2.2), q[4] - 20 * z + 4 * math.sin(t * 3) * z, q[5] + 4 * z]; sq = .05 * math.exp(-max(0, t - T_PL) * 9) * (t >= T_PL); cu = mix(1.0, .3, w)
        if w > 0: lg = ik(q[0], q[1], L=(q[9], 0), R=(q[6], q[7]), rR=q[8], k=.55, rod="R")
    elif t < T_LA + .3:      # el mote: sigue a lo suyo, sacándole brillo al tubo
        a = (t - T_MO) * 7.5; w = 1 - .75 * ss(T_NOE, T_NOE + .3, t); w0 = ss(T_MO + .2, T_MO + .66, t); w *= w0; to = dict(R=tp(t, .74 + .24 * (1 - w0) + .10 * w * math.sin(a), .15) + [1], L=tp(t, .52) + [w0]); L, R = mz(P(150, 60, 1), P(-60, 160, 1), w0), P(150, 80, 1); le = 3 + 3.4 * w * math.sin(a + .5); hd = [6 - 6 * w * math.sin(a), 6 * w + 4 * math.sin(a - .4) * w, 3 + 4 * ss(T_NOE, T_NOE + .3, t)]; lg = ik(26 * w * math.sin(a + 1.0), 40 * w - 18 * w * math.sin(a + .6), k=.7) if w > .3 else lg; sp = hop((t - T_PUF) / .5); le -= 7 * sp; hd = [hd[0] - 8 * sp, hd[1] - 6 * sp, hd[2] - 6 * sp]
    else:
        T3 = t >= C2; to = {}; L = P(120, 40); ore = ag_
        LOAD = [(T_LA + .3, T_DRO, 0), (T_L2, T_DR2, 0)] if not T3 else [(T_ME + .1, T_DR3, 1)]
        for a, d, m in LOAD:
            if a <= t < d + .46:
                u = ss(d - .52, d - .08, t); ve = [-.40, -1.40, .62] if not m else [-.22, -1.30, .60]; ar = [BOCA[0] - .01, BOCA[1] + .22, .24]; sa = ss(a, a + .26, t); p = mix(mix([x + .30, -1.95, .45], ve, sa), ar, u); p[1] += .12 * hop(u); p[1] += .22 * ss(d + .02, d + .2, t); so = (hop((t - a - .52) / .26) + hop((t - a - .92) / .26)) * (d - a > 1.6); p[1] += .11 * so      # sopesa la lata mientras espera
                to["R"] = p + [min(1, sa * 1.5) * (1 - ss(d + .06, d + .45, t))]; R = P(140, 240, 1) if m else P(110, 80, 1); oR = lata2(m, .86, r=round(6 * math.sin(t * 5) * (1 - u), 1), **(dict(mk=1) if m else {})) if sa > .15 and t < d else None; fi = 1 - ss(d + .04, d + .44, t); hd = [8 * sa * fi, (6 - 4 * u) * fi, 5 * sa * fi]; le = 4 * u * fi; g_ = acto([(a - .02, [0, 0, 0]), (a + .16, [40, 150, 9]), (a + .34, [-10, 10, -4])] + ([(a + .54, [16, 60, 3]), (a + .66, [24, -6, 1]), (a + .92, [-14, 64, -3]), (a + 1.05, [-24, -4, -5]), (a + 1.28, [0, 34, 0])] if d - a > 1.6 else []) + [(d - .50, [0, 10, 0]), (d - .36, [-16, 70, -4]), (d - .10, [26, -22, 7]), (d + .06, [30, -10, 6]), (d + .26, [0, 40, -3]), (d + .44, [0, 0, 0])], t); le = g_[2]; hd = [hd[0] + g_[0] * .2, hd[1] + g_[1] * .12 - 9 * so, hd[2] + g_[2] * .5]; lg = ik(g_[0], g_[1], k=.7); cu = .5
                if m:      # la cerilla: raspa, prende y la arrima a la mecha
                    z = ss(T_ENCI - .36, T_ENCI - .02, t); f = ss(T_ENCI + .14, T_ENCI + .46, t); to["L"] = mix(mix([-.98, -1.45, .60], [-.29, -.98, .66], z), [-.92, -1.32, .55], f) + [1 - ss(T_DR3 - .10, T_DR3 + .28, t)]; L = P(-60, -20, 1); oL = dict(k="cerillaM", s=.80, r=24) if T_ENCI - .40 < t < T_ENCI + .24 else None
                    if t >= T_ENCI and oR: s.fx.append(dict(t="chispa99", who="dz", k="lataM", r=round(15 + 4 * math.sin(t * 40), 1)))
                    hd = [6 * fi, 16 * z * (1 - u), 6 * fi]
        if ore > 0: L, R = mz(L, P(40, -470, 1), ore), mz(R, P(40, -470, 1), ore); sq = .06 * ore; hd = [0, 24 * ore, 0]; le = -6 * ore; lg = ik(-24 * ore, 290 * ore, L=(-46 * ore, 0), R=(34 * ore, 0), k=.95); to = {k: v[:3] + [(v[3] if len(v) > 3 else 1) * (1 - ss(0, .7, ore))] for k, v in to.items() if ore < .7}
        elif not to: L, R = P(120, 40), P(140, 240, 1) if T3 else P(110, 80, 1)
        if visto(t, T_P1 + .45, T_L2 + .1): hd = [8, -10, 4 * math.sin(t * 3)]
        if t > T_L + .4: hd = [6, -26 + 3 * math.sin(t * 2.6), 4 + 2 * math.sin(t * 1.9)]; to["R"] = tp(t, 1.0) + [ss(T_L + .4, T_L + .7, t)]
    if t < C1 or C2 <= t < T_BUM + .1: s.ch.append(PJ("dz", [x, fy, fz], cara, L, R, toca=to, nevado=round(nev, 3) if nev > .02 else None, lean=le + 1.5 * b, head=hd, squash=sq, oL=oL, oR=oR, talk=tk, cuerpo=cu, **lg))
def act_gt(t):   # el sargento: [cadera x, cadera y, tronco, cabeza x, y, giro, pie izdo x, pie dcho x]
    K = [(T_HIE - .02, [0, 30, 0, 0, 8, 0, 0, 0]), (T_HIE + .07, [6, 230, 4, 2, 44, 4, -20, 20]), (T_HIE + .22, [-10, 120, -6, -6, -8, -6, -20, 20]), (T_HIE + .42, [4, 60, 3, 4, -18, 4, -10, 10]), (T_GR - .30, [0, 40, 0, 6, -10, 3, 0, 0]), (T_GR - .12, [-46, 90, -9, -10, -4, -5, -40, 0]), (T_GR + .02, [40, 60, 8, 12, 2, 5, -110, 60]),
         (T_SU, [-20, 70, -4, 6, 0, 3, -90, 50]), (T_SU + .06, [0, 40, 0, 0, 0, 0, 0, 0]), (T_CG - .06, [10, 60, 6, 4, 4, 3, 0, 0]), (T_CG + .08, [24, 205, 11, 8, 18, 6, -30, 40]), (T_CG + .23, [-40, 90, -13, -8, -6, -8, -60, 40]), (T_PON, [34, -16, 7, 6, -14, 4, -30, 40]), (T_PON + .11, [12, 95, 1, 2, 4, 0, -30, 40]), (T_PON + .28, [40, -20, 9, 6, -18, 5, -30, 50]), (T_PON + .39, [4, 75, -3, 0, -10, -2, -40, 40]), (T_BON - .05, [-36, 120, -14, -6, -18, -9, -80, 30]),
         (T_BON + .07, [-18, 275, 3, 4, 42, 6, -60, 40]), (T_ALU - .02, [0, 150, -3, -2, 4, -3, -50, 40]), (T_ALU + .09, [6, 340, 4, 0, 44, 2, -60, 60]), (T_ALU + .32, [0, 250, -3, 0, 6, -2, -50, 50]), (T_ALU + .80, [0, 60, 0, 0, 0, 0, 0, 0]),
         (T_LUE - .02, [0, 50, 0, 2, -4, 0, 0, 0]), (T_LUE + .16, [14, 395, 6, 0, 30, 3, -60, 60]), (T_LUE + .30, [10, 350, 4, 0, 22, 2, -60, 60]), (T_LUE + .46, [-6, 230, -4, -8, -10, -6, -60, 60]), (T_LUE + .66, [10, 390, 6, 4, 30, 4, -60, 60]), (T_NO + .02, [4, 330, 3, 0, 18, 0, -50, 50]), (T_NO + .22, [0, 40, -2, 0, -4, 0, 0, 0])]
    return acto(K, t)
def sargento(t, s):   # gt: el que más frío tiene. Lo zarandea, quiere volver a poner el tubo y acaba enterrado
    if t < T_SA - .1 or t > T_PL + 1.95: return
    x, lg, b = paseo(t, [(T_SA - .1, -2.25), (T_SA + .72, -.72), (T_SU + .04, -.72), (T_CG + .02, .03), (T_CG + .12, .03), (T_PON + .02, .17), (T_BON - .34, .17), (T_BON - .10, .28), (T_NO + .20, .28), (T_NO + .85, .44), (T_TI - .04, .44), (T_TI + .26, .66), (T_PL + .55, .66), (T_PL + 1.55, 2.9)], "gt", 620)
    z = keys([(T_GR - .2, .56), (T_GR, .70), (T_SU, .70), (T_SU + .20, .80), (T_CG + .02, .64), (T_CG + .26, -.45), (T_NO + .2, -.45), (T_NO + .85, -.42), (T_PL + .50, -.42), (T_PL + .80, -.62)], t); sal = hop((t - T_PL - .02) / .36); f = [x, FY + .30 * sal, z]; tk = habla(t, T_NOS, ult(1)); an = bool(lg); A = act_gt(t); FR = frio(t, 2.55)
    fr = ss(T_SA + .62, T_SA + .80, t) * (1 - ss(T_HIE - .06, T_HIE, t)) + ss(T_HIE + .40, T_HIE + .60, t) * (1 - ss(T_GR - .34, T_GR - .16, t)) + ss(T_NO + .85, T_NO + 1.05, t) * (1 - ss(T_PL - .1, T_PL, t))
    br = FR["b"]; L, R = P(-150, 78 + br[0] * 1.6, 1), P(-150, 98 + br[1] * 1.6, 1); to = {}; des = .86 * (t >= T_ROM); sq = .05 * math.exp(-max(0, t - T_PL - .38) * 9) * (t >= T_PL + .38) - .05 * sal + .10 * math.exp(-max(0, t - T_ALU) * 6) * (t >= T_ALU)
    le = 2 * b; hd = [0, 5 * tk + 4, 0]
    if fr > 0 and not an: g_ = FR["lg"]["legIK"]; le += FR["lean"] * fr; hd = [q * fr for q in FR["head"]]; lg = ik(g_["hip"][0] * fr, g_["hip"][1] * fr, [q * fr for q in g_["L"]], [q * fr for q in g_["R"]], k=.55)
    if T_HIE - .02 <= t < T_NO + .22 and fr < .5:
        w = 1 - fr; le = le * fr + A[2] * w + (2 * b if an else 0); hd = [A[3] * w + hd[0] * fr, (A[4] + 5 * tk) * w + hd[1] * fr, A[5] * w + hd[2] * fr]; lg = mas(lg, A[0] * .5, A[1] * .6) if an else ik(A[0], A[1], L=(A[6], 0), R=(A[7], 0), k=.85) if fr <= 0 else mas(lg, A[0] * w, A[1] * w)
    if T_HIE <= t < T_HIE + .6: w = hop((t - T_HIE) / .6); L, R = mz(L, P(60, -400, 1), w), mz(R, P(70, -420, 1), w)      # se lleva las manos al casco
    g = ss(T_GR - .10, T_GR + .04, t) * (1 - ss(T_SU + .02, T_SU + .16, t))
    if 0 < g and t < T_SU + .16:      # las dos manos en el abrigo, y todo el peso detrás: empuja, tira, y se lo acerca a la cara
        z_ = zar(t); zl = zar(t - .03); xd = .06 + .035 * zl + 78 * zl * UN + .34 * math.sin(math.radians(13 * zar(t - .06))); to = dict(L=[xd - .17, FY + .92, .62, g], R=[xd + .03, FY + 1.05, .62, g]); L, R = P(-60, 60, 1), P(120, 40, 1)
        if t < T_SU: w = ss(T_GR, T_GR + .10, t) * (1 - ss(T_SU - .06, T_SU, t)); le = mix(A[2], 5 + 12 * z_, w); hd = [8 + 16 * (zar(t + .02) - zar(t - .08)) - 4 * z_, 5 * tk + 3 - 6 * z_, 4 + 5 * z_]; zp, zn = max(0, min(1, z_)), max(0, min(1, -z_)); lg = ik(mix(A[0], 84 * z_, w), mix(A[1], 74 - 34 * z_, w), L=(-110 - 50 * zn, -34 * math.sin(pi * zn)), R=(60 + 60 * zp, -40 * math.sin(pi * zp)), rL=-6 * math.sin(pi * zn), rR=8 * math.sin(pi * zp), k=.8)
    w = ss(T_CG - .10, T_CG + .04, t) * (1 - ss(T_BON - .04, T_BON + .06, t))
    if T_SU + .16 <= t < T_ALU + .3: ma = ss(T_BON, T_BON + .14, t); to = dict(L=tp(t, .34) + [w], R=tp(t, .70) + [w]); L, R = mz(P(60, 40), P(60, -430, 1), ma), mz(P(60, 40, 1), P(60, -430, 1), ma)
    if t >= T_ALU + .3 and t < T_NO + .3: ag = ss(T_LUE - .02, T_LUE + .14, t) * (1 - ss(T_NO + .02, T_NO + .24, t)); sa = 1 - ss(T_ALU + .3, T_ALU + .55, t); L, R = mz(L, P(40, -330, 1), max(ag, sa)), mz(R, P(40, -330, 1), max(ag, sa))
    if T_AL0 < t < T_PL: hd = [hd[0] + 6 * math.cos(fi_(t - .1)), hd[1] - 8, hd[2] + 6 * math.cos(fi_(t - .1))]
    if t > T_PL + .5 and an: le -= 3; L, R = mz(L, P(60, 250, 1), .5 + .5 * b), mz(R, P(60, 250, 1), .5 - .5 * b)
    if sal > 0: L, R = mz(L, P(190, -330), sal), mz(R, P(190, -330), sal); lg = ik(0, 0, L=(-70 * sal, -110 * sal), R=(70 * sal, -90 * sal), k=.6)
    elif visto(t, T_PL + .38, T_PL + .56): lg = ik(0, 210 * hop((t - T_PL - .36) / .24), L=(-40, 0), R=(40, 0), k=.9)
    s.ch.append(PJ("gt", f, en(t, [(0, "k_triste"), (T_HIE, "k_dolor"), (T_HIE + .36, "k_rabia"), (T_CG, "k_esfuerzo"), (T_BON, "k_dolor"), (T_ALU + .45, "k_sorpresa"), (T_LUE + .06, "k_miedo"), (T_NO + .2, "k_rabia"), (T_AL0 + .3, "k_sorpresa"), (T_PL + .5, "k_rabia")]), L, R, toca=to, lean=le, head=hd, squash=sq, talk=tk, deshielo=des or None, cuerpo=.4 if T_GR - .1 < t < T_NO + .2 else None, zBias=mix(.30, .06, max(ss(T_AL0 + .1, T_AL0 + .5, t), ss(T_SU + .3, T_SU + .5, t) * (1 - ss(T_ALU + .25, T_ALU + .4, t)))), tras=dict(L=1) if T_SU + .16 <= t < T_BON else None, **lg))
    vaho(s, boca_de("gt", f), 3, .62 if tk else .95, .45 if tk else .4, .12, .75)
    s.fx.append(dict(t="temblor", p=[x, f[1] + .98, f[2]], r=150)) if visto(t, T_SA + .7, T_GR) or visto(t, T_NO + .9, T_PL) else None
    s.ob += salta(t, T_ROM, [x + .10, FY + 1.18, z + .34], [.5, 1.5, .9], 14, 393, "hieloT", 1.15, 2.2, FY + .02, 1.5, 4.9, 1)      # del grito se le parten los carámbanos del bigote
    flare(s, T_ROM, [x + .10, FY + 1.20, z + .30], 60, .14, 5); sacude(s, T_ROM, 6, 6, .25); chispazo(s, T_BON, [x - .02, FY + 1.92, z + .1], 58, .17); sacude(s, T_BON, 12, 18, .35)
    for k in (0, 1): sacude(s, T_PON + .02 + .28 * k, 5, 8, .2); chispazo(s, T_PON + .02 + .28 * k, [.95, FY + .99, .10], 26, .12)
    alud(t, s)
def alud(t, s):   # del golpe se desprende la nieve del borde y los entierra a los dos
    a = T_ALU - .30
    if not a - .02 < t < T_ALU + 2.4: return
    for j, (x, k, d) in enumerate(((DX, 2.7, 0), (.28, 2.9, .03), (-.08, 2.2, .06), (-.78, 1.6, .05), (.62, 1.7, .07))):
        u = lin(a + d, T_ALU + d, t); y1 = FY + (1.95 if j < 2 else 1.5)
        if u < 1: s.ob.append(dict(k="nieveG", p=r3([x + .05 * (1 - u), mix(.18, y1, u * u), mix(-.98, .60 if j != 1 else .05, u ** .8)]), r=[round(u * 1.4, 2), j, round(u, 2)], s=k))
        s.ob += salta(t, T_ALU + d, [x, y1, .85 if j != 1 else .20], [0, 1.0, .5], 13 if j < 2 else 7, 440 + j, "nieveT", 1.9, 2.3, FY + .03, 2.0, 4.9, 1); polvo(s, t, T_ALU + d, [x, y1 - .1, .90 if j != 1 else .25], 12, .13, 450 + j, .9)
    polvo(s, t, T_ALU + .16, [-.10, FY + .05, .8], 18, .16, 460, 1.5); sacude(s, T_ALU, 12, 26, .45)
def carambano(t, s):   # se raja con las balas y le cae al sargento en el casco
    q = [-.58, -.01, -.86]; T_CR = T_RA + .36
    if t < T_CR: s.pos["caramX"] = q; return
    if t < T_HIE - .34: s.pos["caramX"] = [q[0], q[1] - .03 * ss(T_CR, T_CR + .1, t), q[2]]; s.rot["caramX"] = [0, 0, round(.16 * math.exp(-(t - T_CR) * 1.4) * math.sin((t - T_CR) * 12) + .10, 3)]; chispazo(s, T_CR, [q[0], -.12, q[2] + .08], 30); s.ob += salta(t, T_CR, [q[0], -.1, q[2] + .1], [0, .8, .8], 7, 401, "hieloT", 1.0, 1.4, FY + .02, 1.1); return
    f = [-.70, FY + 1.78, .72]
    if t < T_HIE: u = lin(T_HIE - .34, T_HIE, t); s.pos["caramX"] = [mix(q[0], f[0], u), mix(-.04, f[1] + .42, u * u), mix(q[2], f[2], u)]; s.rot["caramX"] = [0, 0, round(.10 * (1 - u), 3)]; return
    s.pos["caramX"] = FUERA; chispazo(s, T_HIE, [f[0], f[1], f[2] + .1], 34); s.ob += salta(t, T_HIE, [f[0], f[1] + .06, f[2]], [0, 2.3, .5], 17, 402, "hieloT", 1.25, 2.6, FY + .02, 1.5, 4.9, 1); sacude(s, T_HIE, 7, 12, .3)
def flaco(t, s):   # ta: tiritonas grandes, a sacudidas
    if t < T_SA + .9:
        x, lg, b = paseo(t, [(T_SA - .35, -.84), (T_SA + .40, -2.3)], "ta"); a = hop((t - T_YA - .07) / .55); z = ss(T_VU + .03, T_VU + .20, t); k = .5 + .5 * math.sin(t * 5.2); FR = frio(t, 0, 1 - .5 * max(a, z)); an = bool(lg); f = [x, FY, -.50]
        ab = P(-120, 112 + 46 * k + FR["b"][0], 1), P(-120, 158 - 46 * k + FR["b"][1], 1); lg = mas(lg, 0, 120 * z) if an else ik(-60 * a, 200 * z, L=(-70 * a - 30 * z, -30 * math.sin(pi * a)), R=(20 * z, 0), k=.9) if max(a, z) > .02 else FR["lg"]; L, R = mz(ab[0], P(170, -300), a), mz(ab[1], P(170, -300), a); L, R = mz(L, P(60, -470, 1), z), mz(R, P(60, -470, 1), z)
        s.ch.append(PJ("ta", f, en(t, [(0, "k_triste"), (T_YA + .02, "k_sorpresa"), (T_TOS + .5, "k_triste"), (T_VU - .02, "k_miedo")]), L, R, lean=2 + 1.5 * b - 10 * a - 5 * z + FR["lean"], head=[FR["head"][0] - 14 * a, 26 * z - 14 * a + FR["head"][1], FR["head"][2] - 6 * a], squash=.05 * z, **lg)); vaho(s, boca_de("ta", f), 1, 1.0, .5, .11, .75)
        return
    if T_NO + .1 <= t < C1 or t >= C2 and t < T_BUM:      # detrás de la estufa, calentándose con lo que queda
        K = [(T_NO + .15, 2.9), (T_NO + 1.0, 1.22), (T_DES + .10, 1.22), (T_CAL - .62, .30), (T_NI + .3, .30), (T_NI + 1.5, TAX)]; x, lg, b = paseo(t, K, "ta"); z = keys([(T_DES + .10, -.82), (T_CAL - .62, -.36), (T_NI + .3, -.36), (T_NI + 1.5, -.80)], t); sal = hop((t - T_PL - .10) / .38); f = [x, FY + .27 * sal, z]; p = t - T_PLO; an = bool(lg); FR = frio(t, 0, .8, .7); w = ss(T_NO + .9, T_NO + 1.2, t) * (1 - ss(T_DES - .2, T_DES + .1, t)) + ss(T_NI + 1.4, T_NI + 1.7, t)
        man = lambda q: [EST[0] + q * (.15 + .03 * math.sin(t * 15)) , FY + 1.13 + .04 * math.sin(t * 9 + q), -.42]; ho = 0
        if t < T_LA:
            ll = ss(T_DES + .15, T_DES + .45, t); cu = ss(T_CAL - .40, T_CAL, t); su = ss(T_CAL + .06, T_CAL + .36, t); m = math.sin(t * 13); ri = ss(T_NOE, T_NOE + .2, t) * (t < T_PLO); sus = math.exp(-max(0, p) * 2.6) * lin(0, .10, p); ho = .35 * (t > T_PLO)
            mc = mix([x - .30, FY + 1.05 + .03 * math.sin(t * 9), z + .36], [BOCA[0] + .02, BOCA[1] + .02, BOCA[2] + .16], cu); L, R = mz(P(60, 60, 1), P(170, -330 + 30 * m, 1), max(ri * su, sus)), mz(P(60, 60, 1), P(170, -330 - 30 * m, 1), max(ri * su, sus))
            to = dict(L=mix(man(-1), mc, ll) + [max(w * (1 - ll) * (1 - sal), ll * (1 - su))], R=man(1) + [w * (1 - sal)])
            if ll > .3 and t < T_CAL: s.ob.append(dict(k="calceN", p=r3([mc[0], mc[1] - .02, mc[2] + .05]), r=[0, 0, round(.22 * math.sin(t * 9), 3)], s=round(1.15 * ss(.3, .7, ll), 3)))
            le = 5 * cu * (1 - su) - 4 * m * ri - 9 * sus + 1.5 * b + FR["lean"]; hd = [FR["head"][0] - 10 * sus, (-10 + 8 * m) * ri + 10 * cu * (1 - su) - 12 * sus + FR["head"][1] * (1 - max(ri, ll)), 5 * m * ri + FR["head"][2]]; pu = hop((t - T_CAL + .34) / .62); ca = hop((t - T_PL - .46) / .30)
            if sal > 0: lg = ik(0, 0, L=(-60 * sal, -90 * sal), R=(50 * sal, -120 * sal), k=.6)
            elif not an: lg = ik(-46 * sus, 150 * ca + 110 * sus, L=(-60 * sus, 0), k=.85) if max(sus, ca) > .04 else ik(-22 * pu, -26 * pu, k=.4) if pu > 0 else ik(20 * m * ri, 40 * ri + 26 * abs(m) * ri, k=.8) if ri > .03 else FR["lg"]      # de puntillas para colgarlo; ríe doblándose
            s.ch.append(PJ("ta", f, en(t, [(0, "k_triste"), (T_PL + .06, "k_miedo"), (T_PL + .7, "k_contento"), (T_PUF + .1, "k_carcajada"), (T_DES + .5, "k_malvado"), (T_NOE, "k_carcajada"), (T_PLO, "k_sorpresa"), (T_PLO + .9, "k_triste")]), mz(L, P(190, -330), sal), mz(R, P(190, -330), sal), toca=to, lean=le, head=hd, squash=.03 * m * ri - .05 * sal, **lg)); vaho(s, boca_de("ta", f), 1, .5 if ri else 1, .5, .11, .75)
        else:
            z = max(agacha(t - .06), 0); m = ss(T_L + .2, T_L + .5, t); lg = lg if an else ik(20 * z, 280 * z, L=(-40 * z, 0), R=(40 * z, 0), k=.95) if z > .04 else FR["lg"]
            s.ch.append(PJ("ta", f, en(t, [(0, "k_triste"), (T_P1 - .2, "k_miedo"), (T_P1 + .5, "k_sorpresa"), (T_COR + .2, "k_triste"), (T_P2, "k_sorpresa"), (C2, "k_preocupado"), (T_L, "k_sorpresa")]), mz(P(60, 60, 1), P(40, -480, 1), z), mz(P(60, 60, 1), P(40, -480, 1), z), toca=dict(L=man(-1) + [1 - ss(0, .9, z)], R=man(1) + [1 - ss(0, .9, z)]), lean=FR["lean"] + 4 * z - 3 * m, head=[FR["head"][0], 20 * z - 34 * m + FR["head"][1], 3 * math.sin(t * 2.2) + FR["head"][2]], squash=.05 * z, **lg)); vaho(s, boca_de("ta", f), 1, 1.0, .5, .11, .75)
def calcetin(t, s):   # colgado del borde del tubo, como en Navidad; el primer ¡pof! se lo lleva
    if not T_CAL <= t < T_P1 + 1.6: return
    q = [BOCA[0] + .02, BOCA[1] + .01, BOCA[2] + .20]; y = t - T_P1
    if y < 0: d = tubo(t)[1] - 2 * pi; s.ob.append(dict(k="calceN", p=r3([q[0] - TL * math.sin(d), q[1], q[2]]), r=[round(-.55 * hop((t - T_PLO) / .4), 3), 0, round(.30 * golpe(t, T_CAL, 3, 11) + .35 * golpe(t, T_PLO, 3, 14) + .03 * math.sin(t * 2.6), 3)], s=1.15))
    else: s.ob.append(dict(k="calceN", p=r3([q[0] - .55 * y, q[1] + 4.6 * y - 4.9 * y * y, q[2] + .55 * y]), r=[round(y * 7, 2), 0, round(y * 11, 2)], s=1.25))
def cae_rollo(t, s):   # lo que sobra del rollo sale despedido y rueda fuera
    y = t - T_SN
    if 0 <= y < .75: c = rollo(T_SN - .001); s.ob.append(dict(k="rolloR", p=r3([c[0] - 2.3 * y, max(FY + .10, c[1] + 1.5 * y - 5.5 * y * y), c[2] + .5 * y]), r=[1.2, round(-y * 9, 2), .12], s=.75))
def tablones(t, s):   # el golpe levanta las tablas del suelo
    y = t - T_PL
    if not 0 <= y < .62: return
    for j, (x, z, r, h) in enumerate(((-.42, .62, .25, .50), (.30, .66, -.3, .62), (.62, .30, -.1, .44), (-.95, .45, .15, .34), (.98, .72, -.2, .36), (.02, .98, .05, .55), (-.62, 1.05, .3, .40), (1.45, .55, .1, .28))):
        d = .02 + .035 * math.hypot(x, z - .1); u = (y - d) / (.36 + .25 * h)
        if 0 < u < 1: e = 4 * u * (1 - u); s.ob.append(dict(k="tablonS", p=r3([x, FY + .01 + h * e, z]), r=[round((.55 if j % 2 else -.45) * e, 3), round(r, 3), round((.35 if x > 0 else -.35) * e, 3)], s=1))
def bajito(t, s):   # tb: salta para no helarse, castañetea
    if t < T_MO - .1: return
    if not (t < C1 or C2 <= t < T_BUM): return
    x, lg, b = paseo(t, [(T_MO - .1, 2.6), (T_SUB - .02, .37), (T_PUF + .02, .37), (T_PUF + .34, .84), (T_NI + .4, .84), (T_LA + .1, .44)], "tb"); an = bool(lg); FR = frio(t, 2.6, .9); tk = habla(t, T_DES + .12, ult(4)); f = [x, FY, .30]; hol = 0 if t < T_PUF + .02 else keys([(T_PUF + .02, .9), (T_PUF + .05, 1), (T_NI, 1), (T_LA, .85), (C1, .85), (C2, .7)], t)
    if t < T_LA:      # se cuelga del borde y mete la cara; el tubo tose
        cg = back(lin(T_SUB, T_SUB + .24, t), 1.4) * (t < T_PUF + .02); im = hop((t - T_SUB + .16) / .20); la = hop((t - T_PUF - .32) / .42); vu = lin(T_PUF + .02, T_PUF + .34, t); en_ = 0 < vu < 1; m = math.sin(t * 13); ri = ss(T_NOE + .15, T_NOE + .3, t) * (t < T_PLO); no = ss(T_ESP - .15, T_ESP + .30, t) * (1 - ss(T_NOE + .1, T_NOE + .4, t)); sus = math.exp(-max(0, t - T_PLO) * 2.6) * lin(0, .10, t - T_PLO); at = math.exp(-max(0, t - T_PUF - .34) * 5) * (vu >= 1)
        f[1] = FY + (.40 * cg if t < T_PUF + .02 else .40 * (1 - vu) + .62 * vu * (1 - vu)); pa = math.sin(t * 15)
        if cg > .05: lg = dict(legIK=dict(hip=[0, 0], L=[round(-40 + 50 * pa, 1), round(-90 * cg - 50 * pa, 1)], R=[round(60 + 50 * pa, 1), round(-90 * cg + 50 * pa, 1)], rotL=0, rotR=0, kneeOut=.5))
        if en_: lg = dict(legIK=dict(hip=[0, 0], L=[-120, -120], R=[60, -170], rotL=0, rotR=0, kneeOut=.4)); b = 0
        le = -22 * cg + 26 * hop(vu) + 2 * b * (not cg); hd = [-10 * cg, 26 * cg - 16 * hop(vu), -8 * cg]
        if cg <= .05 and not en_:      # aterriza doblando las rodillas, se sacude, señala al tubo y se ríe con la barriga
            he = hop((t - T_DES - .10) / .55); lg = ik(20 * im + 70 * la + 24 * m * ri - 30 * no, 170 * im + 235 * la + (40 + 26 * abs(m)) * ri + 130 * sus + 30 * he, L=(-30 * la, 0), R=(70 * la, 0), k=.85) if max(im, la, ri, sus, no, he) > .03 else FR["lg"] if not an else lg
            le += 9 * im + 13 * la - 5 * no + 5 * m * ri + 9 * sus - 7 * he + (FR["lean"] if max(im, la) < .03 else 0); hd = [-8 * la + 5 * math.sin((t - T_DES) * 4.3) * tk * 2, 20 * im + 24 * la - 14 * no - 10 * he + 9 * m * ri - 12 * sus + 7 * tk, 6 * la + 6 * no * math.sin((t - T_ESP) * 5) - 5 * he + 2 * math.sin(t * 5)]
        ge = hop((t - T_DES - .05) / .95) ** .7 if t > T_DES + .05 else 0; L, R = mz(mz(P(60, 90, 1), P(230, -40 + 26 * math.sin((t - T_DES) * 9), 1), ge), P(150, -330 - 40 * math.sin((t - T_ESP) * 9), 1), no), mz(P(-60, 170, 1), P(-40, 210 + 24 * m, 1), ri); L, R = (mz(L, P(190, -330), hop(vu)), mz(R, P(190, -330), hop(vu))) if en_ else (mz(L, P(170, -300), sus), mz(R, P(170, -300), sus))
        s.ch.append(PJ("tb", f, en(t, [(0, "k_malvado"), (T_SUB + .1, "k_sorpresa"), (T_PUF, "k_dolor"), (T_PUF + .34, "k_sorpresa"), (T_DES + .10, "k_malvado"), (T_NOE + .1, "k_carcajada"), (T_PLO, "k_sorpresa"), (T_PLO + .7, "k_malvado")]), L, R, toca=dict(L=[BOCA[0] - .02, BOCA[1] + .02, BOCA[2] + .14, max(0, min(1, cg))], R=[BOCA[0] + .15, BOCA[1] + .02, BOCA[2] + .10, max(0, min(1, cg))]) if cg > .03 else None, lean=le, head=hd, squash=.03 * m * ri + .05 * at, talk=tk, cuerpo=.4 if max(cg, vu * (1 - vu)) > .02 else None, hollin=round(hol, 2) or None, **lg))
        for k in range(3): s.ob += bocanada(t, T_PUF + .05 * k, [BOCA[0], BOCA[1] + .10, BOCA[2] + .05], 9, 470 + k, "holl", .10, .24, .75, .85, .30, (.10, .25, .25))
        flare(s, T_PUF, [BOCA[0], BOCA[1] + .05, BOCA[2] + .1], 60, .12, 5); sacude(s, T_PUF, 10, 18, .35); s.ob += bocanada(t, T_PLO, [BOCA[0], BOCA[1] + .08, BOCA[2]], 14, 480, "holl", .08, .19, .85, .9, .26, (0, .2, .1)) + humea(t, lambda q: [x + .1, f[1] + 1.95, .2], 3, 484, "holl", .05 * ss(T_PUF + .3, T_PUF + .5, t) * (1 - ss(T_ESP, T_ESP + .6, t)), .5, .3, 1.0); sacude(s, T_PLO, 6, 10, .3)
        s.ob += salta(t, T_PUF + .03, [BOCA[0], BOCA[1] + .1, BOCA[2] + .1], [.3, 1.6, .7], 12, 486, "holl", .05, 2.0, FY + .02, 1.2)
    else:      # el espejito: mira por encima sin asomarse
        z = agacha(t - .10); lg = lg if an else ik(26 * z, 285 * z, L=(-36 * z, 0), R=(36 * z, 0), k=.95) if z > .04 else FR["lg"]; e = ss(T_LA + .25, T_LA + .75, t); giro = 5 * math.sin(t * 1.7); ng = visto(t, T_COR + .1, T_DR2 + .1)
        s.ch.append(PJ("tb", f, en(t, [(0, "k_preocupado"), (T_P1 - .2, "k_miedo"), (T_P1 + .45, "k_sorpresa"), (T_COR + .12, "k_triste"), (T_P2, "k_sorpresa"), (C2, "k_preocupado"), (T_L + .05, "k_sorpresa")]), mz(P(60, 80, 1), P(60, -470, 1), z), P(-20, 20, 1), toca=dict(R=[f[0] + (.30 if t < C1 else .25) + .02 * math.sin(t * 2.3), FY + mix(.50, .98, e) - .12 * z, .48, 1]), oR=dict(k="espejoP", s=1.3, r=round(giro * .5 - 13 * ss(T_P1 + .05, T_P1 + .35, t) * (t < C1), 2), l=790), lean=FR["lean"] + 5 * z + (4 * math.sin((t - T_COR) * 5.5) if ng else 0), head=[FR["head"][0], -16 + 24 * z + FR["head"][1], (9 * math.sin((t - T_COR) * 11) if ng else 3 * math.sin(t * 2)) + FR["head"][2]], squash=.05 * z, hollin=round(hol, 2), **lg))
    vaho(s, boca_de("tb", f), 7, .55 if tk else .9, .5, .10, -.8)
def estufa(t, s):   # tose hollín, echa una llamarada y se va apagando
    s.brasa = round(keys([(0, 1.1), (T_YA + .1, 1.8), (T_TOS, 1.2), (T_SA, .9), (T_MO, .55), (T_LA, .35)], t) * (1 + .10 * math.sin(t * 17)), 3)
    if t < C1:
        s.ob += bocanada(t, T_YA - .02, [COL[0], COL[1] + .1, COL[2]], 20, 210, "holl", .10, .20, .75, 1.0, .42, (0, .1, .25)) + bocanada(t, T_TOS, [COL[0], COL[1] + .08, COL[2]], 12, 230, "holl", .09, .20, .8, .9, .28, (0, .1, .2)) + bocanada(t, T_CAR, [COL[0], COL[1] + .05, COL[2]], 9, 240, "holl", .08, .15, .7, .9, .2) + humea(t, COL if t < T_MO else [COL[0] - .10, COL[1] - .04, COL[2] + .1], 6 if t < T_NO else 2, 250, "holl", .085 if t < T_NO else .05, .75 if t < T_NO else .35, .16, 1.3)
        y = t - T_TOS
        for a, d, h in ((T_YA, .42, .55), (T_TOS + .04, .60, .85), (T_CAR + .05, .35, .4)):
            if 0 <= t - a < d: s.fuego.append(dict(p=[COL[0], COL[1] - .06, COL[2]], w=.30, h=round(h * hop((t - a) / d) ** .7 + .02, 3), sd=round(a, 2))); s.rojo = dict(p=[COL[0], COL[1] + .4, .5], i=round(2.2 * hop((t - a) / d), 2), d=5)
        # hollín que cae de la boca del tubo
        p, r = tubo(t); m = tp(t, TL, 0)
        if t < T_PO: s.ob += [q for j in range(3) for q in salta(t, T_YA + .10 + j * .10, tp(T_YA + .10 + j * .10, TL, 0), [1.0, .3, .3], 4, 260 + j, "holl", .045, 1.0, FY + .02, .8)]
        polvo(s, t, T_PO, [.60, FY, .55], 12, .09, 270, .8, HOLL)
def pofs(t, s):
    for i, (a, k) in enumerate(((T_P1, 1), (T_P2, 1), (T_L, 1.5))):
        if not -.3 < t - a < 1.8: continue
        flare(s, a, [BOCA[0], BOCA[1] + .08, BOCA[2] + .1], 105 * k, .18, 6); s.ob += bocanada(t, a, [BOCA[0], BOCA[1] + .05, BOCA[2]], int(15 * k), 500 + i * 9, "nube", .09, .20, .95 * k, 1.0, .30, (0, .25, .05)); polvo(s, t, a, [PT[0], FY + .06, PT[2] + .2], 18, .13, 505 + i, 1.2 * k); sacude(s, a, 14 * k, 26 * k, .45)
        s.ob += salta(t, a, [BOCA[0], BOCA[1], BOCA[2]], [0, 3.4, .3], 6, 508 + i, "chispa3", .16, 1.6, FY, .45) + [q for x in (-1.6, -.5, .6, 1.5) for q in salta(t, a + .03, [x, .06, -.95], [0, .6, .5], 3, int(520 + x * 10 + i), "nieveT", .9, .8, FY + .02, 1.1)]
        if 0 <= t - a < .50: s.flash = 1.5 * ss(-.03, .07, t - a) * (1 - ss(.07, .50, t - a)); s.fp = [BOCA[0], BOCA[1] + .3, BOCA[2] + .3]; s.fr = 1.7
    # latas que se ven caer dentro del tubo
    for d in (T_DRO, T_DR2, T_DR3):
        y = t - d
        if 0 <= y < .30: s.ob.append(dict(k="lataM" if d == T_DR3 else "lata", p=r3([BOCA[0], BOCA[1] + .40 - 4.9 * y * y - .6 * y, BOCA[2] + .02]), r=[0, 0, 0], s=.72)); 
        if d == T_DR3 and 0 <= y < .22: s.fx.append(dict(t="mecha99", p=r3([BOCA[0], BOCA[1] + .40 - 4.9 * y * y - .6 * y, BOCA[2] + .02]), r=[0, 0, 0], s=.72))
    if t < C1:
        if T_P1 <= t < T_COR: p = arco(t, T_P1, T_COR - T_P1, BOCA, [C1P[0], C1P[1] + .25, C1P[2]], 3.3); s.ob.append(dict(k="lata", p=r3(p), r=[round(-(t - T_P1) * 7, 2), .3, round((t - T_P1) * 5, 2)], s=round(keys([(T_P1, .75), (T_P1 + .35, 2.3)], t), 3)))
        if t >= T_COR: abre(t, s, T_COR, C1P, 2.4, 600)
        if T_P2 <= t < T_LAR: p = arco(t, T_P2, T_LAR - T_P2, BOCA, [C2P[0], C2P[1] + .3, C2P[2]], 5.0); s.ob.append(dict(k="lata", p=r3(p), r=[round(-(t - T_P2) * 7, 2), .3, round((t - T_P2) * 4.4, 2)], s=round(keys([(T_P2, .75), (T_P2 + .35, 2.1), (T_LAR, 2.9)], t), 3)))
        if t >= T_LAR: abre(t, s, T_LAR, C2P, 2.9, 640)
def abre(t, s, a, Q, k, sd):   # cae, bota y se abre: solo lleva tierra
    y = t - a; b = .42 * hop(y / .30) * (y < .30) + .12 * hop((y - .30) / .18) * (.3 <= y < .48); an = keys([(0, -1.0), (.30, .55), (.48, .30)], y)
    s.ob.append(dict(k="lataA" if y > .05 else "lata", p=r3([Q[0] + .25 * ss(0, .5, y), Q[1] + .20 * k / 2.4 + b, Q[2] + .1]), r=[-.55, .35, round(an, 3)], s=k))
    s.ob += salta(t, a, [Q[0], Q[1] + .2, Q[2]], [0, 3.0, .5], 20, sd, "tierraT", 2.1 * k / 2.4, 3.0, Q[1] + .02, 2.4, 4.9, 1) + salta(t, a, [Q[0], Q[1] + .1, Q[2]], [0, 2.6, .6], 14, sd + 1, "nieveT", 1.8 * k / 2.4, 3.2, Q[1] + .02, 1.6) + salta(t, a + .32, [Q[0] + .2, Q[1] + .35, Q[2]], [.8, 1.4, .8], 12, sd + 2, "tierraT", 1.7 * k / 2.4, 1.2, Q[1] + .02, 2.2, 4.9, 1); polvo(s, t, a, [Q[0], Q[1], Q[2] + .1], 18, .22, sd + 3, 1.6); sacude(s, a, 10, 18, .35)
def trinchera(t, s):
    if C1 <= t < C2 or t >= T_BUM + .1: return
    if T_NI + .95 < t < T_LA or T_LAR < t < C1 or C2 <= t < T_ME: s.hide += ["base"] if t < T_PL else []
    p, r = tubo(t); s.pos["tubo"] = r3(p); s.rot["tubo"] = [0, 0, round(r, 4)]; s.alam = round(av_(t), 4)
    if t >= T_PL: s.pos["base"] = [PT[0], FY, PT[2]]
    if T_ALU - .1 < t < T_NO + .9: pass
    if T_AL0 < t < T_TI: s.rot["tubo"] = [round(.04 * math.sin(fi_(t)), 4), round(-8 * pi * av_(t), 4), round(r, 4)]      # la tensión lo hace girar sobre sí mismo
    if T_AL0 - .02 <= t < T_SN:
        a = fi_(t); c = rollo(t); ti = ss(T_TI - .12, T_TI + .1, t); q = [p[0] - TL * .9 * math.sin(r) * s.alam, p[1], p[2]]
        s.fx.append(dict(t="alambre99", u=max(.001, s.alam), tubo=r3(q), who="nadie", near=r3(c), th=round(a + .9 * (1 - ti), 3), flojo=round((.35 + .25 * math.sin(t * 9)) * (1 - ti), 2)))
    polvo(s, t, T_PL, [PT[0], FY, PT[2] + .2], 22, .17, 280, 1.4); s.ob += salta(t, T_PL, [PT[0], FY + .1, PT[2] + .2], [0, 2.2, .7], 14, 281, "nieveT", 1.1, 2.2, FY + .02, 1.2) + salta(t, T_PL, [PT[0], FY + .1, PT[2] + .2], [0, 1.6, .6], 6, 282, "astilla", .9, 1.8, FY + .02, 1.1); sacude(s, T_PL, 16, 44, .5); tablones(t, s); calcetin(t, s); cae_rollo(t, s)
    soldado(t, s); sargento(t, s); flaco(t, s); bajito(t, s)
    if t < C1: estufa(t, s)
    if t < T_SA + 1.6: rafaga(t, s)
    if t < T_NO + .4: carambano(t, s)
    else: s.pos["caramX"] = FUERA
    pofs(t, s)
    s.vela = [EST[0] - .02, FY + .47, .75]; s.velaI = round(.55 * min(1.3, getattr(s, "brasa", .5) or .5), 3)
# ================= el nido =================
def bala_rebota(t, s, a, an, y0, k, a2=None):   # bala GORDA que viene de nuestro lado, pega en la plancha (estrella naranja) y sale rodando por el aire
    Q = [NX + 1.59 * math.cos(an), LY + y0, NZ + 1.59 * math.sin(an)]; c = camara(a)[0]; A = [mix(Q[0], c[0], .55) + (-.9 if k % 2 else .7), LY - .55, mix(Q[2], c[2], .62)]; y = t - a
    if -.20 <= y < 0: u = 1 + y / .20; p = mix(A, Q, u); s.ob.append(dict(k="bala3", p=r3(p), d=r3([b - g for g, b in zip(A, Q)]), spin=round(t * 20, 2), s=2.5)); trazo(s, a - .20, .20, A, p, 26)
    if 0 <= y < .26: s.fx.append(dict(t="choque99", p=r3([Q[0], Q[1], Q[2] + .05]), u=round(y / .26, 3), r=150, rot=round(k * 1.3, 2)))
    if 0 <= y < 1.1:
        lado = (1 if math.cos(an) > 0 else -1) if k != 9 else -1
        if a2: g = 2.6; d = a2[1]; v = [(a2[0][i] - Q[i]) / d for i in range(3)]; v[1] += g * d
        else: g = 3.0; v = [lado * (.75 + .5 * H(k, 5)), 2.3 + .7 * H(k, 6), 1.5]
        p = [Q[0] + v[0] * y, Q[1] + v[1] * y - g * y * y, Q[2] + .06 + v[2] * y]; s.ob.append(dict(k="bala3", p=r3(p), r=[round(y * 15, 2), 0, round(1 + y * 19, 2)], s=2.8))
        if y < .5: s.fx.append(dict(t="centellas99", w=.8, b=[[r3([Q[i] + (p[i] - Q[i]) * max(0, 1 - .16 / max(.05, y)) for i in range(3)]), r3(p), round(.55 * (1 - y / .5), 2)]]))
    if 0 <= y < .42:
        b = []
        for j in range(9):
            w = j / 9 * 6.283 + H(j, k); v = [1.7 * math.cos(w) * (.6 + .6 * H(j, k + 3)), 1.7 * math.sin(w) * (.6 + .6 * H(j, k + 4)) + .8, .8]; P_ = lambda x: r3([Q[0] + v[0] * x, Q[1] + v[1] * x - 4 * x * x, Q[2] + .06 + v[2] * x]); b.append([P_(max(0, y - .07)), P_(y + .02), round(1 - (y / .42) ** 2, 2)])
        s.fx.append(dict(t="centellas99", b=b))
    if -.02 < y < .3: sacude(s, a, 5, 7, .2)
    s.pl = getattr(s, "pl", 0) + golpe(t, a, 9, 40)
AZU = [SX - .58, LY + 1.62, SZ + .40]; D_AZ = .16      # el azucarillo que está a punto de echar al café
def nido(t, s):
    if C1 <= t < C2 or t >= T_BUM + .06: return
    if t > T_PL and t < T_MO + .3: pass
    f = list(AG); g = list(YD); s.pl = 0; k1 = .5 + .5 * math.sin(t * 1.9)
    if t < T_NO:      # al gancho: agarrado a la ametralladora, dispara
        fi = visto(t, T_FUE, T_RB + .05); j = (math.sin(t * 74) * fi); s.offs["ametra"] = [0, round(.015 * j, 4), round(-.03 * max(0, j), 4)]
        s.ch.append(PJ("ag", f, "k_malvado", P(-40, 60, 1), P(200, 60, 1), toca=dict(L=[NX - .20, LY + .74, NZ - .02, 1], R=[NX - .02, LY + .74, NZ + .02, 1]), corte=LY + .58, lean=6 + 1.6 * j - 4 * fi, head=[8 + 2 * j - 5 * fi, 6 + 3 * j, 4], fijo=None, peso=0)); s.ch.append(PJ("yd", g, en(t, [(0, "k_contento"), (T_FUE, "k_carcajada")]), P(60, 150), P(60, 150), lean=2 * math.sin(t * 6), squash=.04 * math.sin(t * 9) * fi)); return
    taza = dict(k="tazaM", s=1.0); hd = [0, 0, 2 * math.sin(t * 1.6)]; le = -2 + 1.2 * math.sin(t * 1.4); tk = 0; oL = oR = None; L, R = P(20, 180), P(20, 180); to = {}; cara = "k_contento"; yL, yR, yc, yh, yl, ytk = P(60, 150), P(60, 150), "k_contento", [0, 0, 3 * math.sin(t * 2.1)], 0, 0; ys = 0
    lgA = {}; lgY = {}; ms = [SX + .33, LY + 1.02, SZ + .25]; bo = [SX + .16, AG[1] + 1.36, SZ + .30]
    if t < T_LA + .5:      # el día más fácil: se estira, bebe, se arropa y brinda con las balas
        e = hop((t - T_NI - .55) / 1.0) if t < T_NI + 1.55 else 0; b1 = hop((t - T_SOR - .95) / 1.1); br = ss(T_PLA - .2, T_PLA + .1, t) * (1 - ss(T_LA, T_LA + .45, t)); so = hop((t - T_BAL[3] - .10) / 1.0); ta_ = hop((t - T_MAN0) / 1.1)
        z0 = ss(T_NO, T_NO + .6, t); oR = taza if z0 > .9 else None; to = dict(R=mix([NX - .02, LY + .74, NZ + .02], mix(mix(ms, bo, b1), mix([SX + .44, LY + 1.16, SZ + .25], bo, so), br), z0) + [1], L=[NX - .20, LY + .74, NZ - .02, 1 - z0]); R = P(60, 60, 1); L = mz(mz(P(20, 180), P(170 + 40 * math.sin((t - T_NI) * 5), -420), e), P(-60 + 90 * math.sin((t - T_MAN0) * 11), 190 + 40 * math.cos((t - T_MAN0) * 11), 1), ta_); cara = en(t, [(0, "k_contento"), (T_NI + .6, "k_dolor"), (T_NI + 1.45, "k_contento"), (T_MAN0, "k_orgullo")])
        q = acto([(T_NI, [0, 0, 0, 0, 0, 0]), (T_NI + .50, [0, 40, 3, 0, 10, 2]), (T_NI + .85, [-14, -40, -9, -6, -26, -6]), (T_NI + 1.15, [16, -46, 7, 8, -30, 7]), (T_NI + 1.50, [0, 46, -2, 0, 10, 0]), (T_SOR + .32, [0, 0, 0, 0, 0, 0]), (T_SOR + .50, [-34, -26, -8, -6, 2, -4]), (T_SOR + .68, [30, 22, 7, 8, 6, 4]), (T_SOR + .86, [-10, 6, -3, 0, -2, 0]), (T_SOR + 1.05, [0, 10, 5, 4, 10, 2]), (T_SOR + 1.42, [0, -6, -8, -4, -20, -3]), (T_SOR + 1.72, [0, -4, -9, -4, -24, -2]),
             (T_MAN0 - .02, [0, 8, 2, 0, 2, 0]), (T_MAN0 + .22, [20, 26, 13, 10, 20, 6]), (T_MAN0 + .50, [-24, 26, -12, -10, 20, -7]), (T_MAN0 + .78, [14, 10, 7, 6, 8, 4]), (T_PLA + .10, [0, 0, -4, 0, -8, 0]), (T_BAL[0], [0, 0, -5, 2, -6, 2]), (T_BAL[2] + .1, [0, 0, -4, -4, -4, -4]), (T_BAL[3] + .5, [0, 0, -8, 0, -16, 0]), (T_LA + .5, [0, 0, 0, 0, 0, 0])], t)      # se despereza, se acomoda en la butaca, bebe a gusto, se remete la manta
        le = q[2]; hd = q[3:]; lgA = ik(q[0], q[1], k=.5); fr_ = ss(T_NI + 1.7, T_NI + 1.95, t) * (1 - ss(T_SOR + .75, T_SOR + 1.0, t)); r_ = t > T_BAL[0]; yL = P(150 + 40 * math.sin(t * 9), -60, 1) if r_ else mz(P(60, 150), P(150, -20 + 30 * math.sin(t * 13), 1), ta_); yR = P(60, 150); ry = math.sin(t * 15); yL = mz(yL, P(-95, 175 + 26 * ry, 1), fr_); yR = mz(yR, P(-95, 185 - 26 * ry, 1), fr_); by = hop((t - T_NI - .85) / 1.0); yL, yR = mz(yL, P(150, -400), by), mz(yR, P(170, -330), by); q = hop((t - T_SOR - 1.0) / 1.0); yL = mz(yL, P(250, 20 + 24 * math.sin(t * 12), 1), q)      # al ayudante se le pega el bostezo; luego se frota las manos y le da una palmadita
        yh = [6 * math.sin(t * 2.3) - 8 * q, -18 * by + 10 * fr_ + (8 * math.sin(t * 13) - 8) * r_, 3 * math.sin(t * 2.1) - 6 * q]; yc = en(t, [(0, "k_contento"), (T_MAN0, "k_orgullo"), (T_BAL[0], "k_carcajada")]); yl = (-5 + 5 * math.sin(t * 7)) * r_ - 7 * ta_ - 6 * by + 5 * fr_ - 7 * q; g[0] -= .10 * ta_
        for k, (a, an, y0) in enumerate(zip(T_BAL, (1.90, 1.28, 2.20, 1.20, 1.88), (.36, .40, .80, .72, .34))): bala_rebota(t, s, a, an, y0, k, (AZU, D_AZ) if k == 2 else None)
        z = ss(T_PLA - .35, T_PLA + .05, t) * (1 - ss(T_BAL[4] + .35, T_BAL[4] + .75, t)); T_AZ = T_BAL[2] + D_AZ
        if z > 0 and t > T_NO + 1: to["L"] = AZU[:1] + [AZU[1] + .012 * math.sin(t * 5)] + AZU[2:] + [z]; L = P(60, -60, 1)      # azucarillo en alto; una bala se lo quita y ni se inmuta
        if T_PLA - .10 < t < T_AZ: s.ob.append(dict(k="azucar3", p=r3([AZU[0], AZU[1] + .06, AZU[2] + .10]), r=[.4, round(.6 + .1 * math.sin(t * 3), 2), .3], s=round(1.7 * ss(T_PLA - .10, T_PLA + .1, t), 3)))
        elif t >= T_AZ: s.ob += salta(t, T_AZ, [AZU[0], AZU[1] + .06, AZU[2] + .1], [-.5, 1.5, .8], 1, 731, "azucar3", 1.9, .3, LY, .9) + salta(t, T_AZ, [AZU[0], AZU[1] + .06, AZU[2] + .1], [0, 1.4, .6], 10, 730, "azucar3", .42, 2.6, LY, .8); chispazo(s, T_AZ, [AZU[0], AZU[1] + .08, AZU[2] + .12], 44, .14)
        s.fx.append(dict(t="vapor92", b=[[round(ms[0] + .03 * math.sin(t * 3 + j), 3), round(ms[1] + .30 + .30 * ph, 3), round(ms[2] + .1, 3), round(.05 + .08 * ph, 3), round(.5 * hop(ph) * (1 - br), 3)] for j in range(3) for ph in [(t * .8 + j / 3) % 1]]))
        lagr = [(SX + .30) if t < T_MAN0 else SX]
    elif t < C1:      # caen latas con tierra: saluda
        w = ss(T_SAL, T_SAL + .22, t); y = t - T_LAR; su = math.exp(-max(0, y) * 2.4) * (y >= 0); oR = taza; to = dict(R=[ms[0], ms[1] + .05 * math.sin(t * 6) * w, ms[2], 1]); R = P(60, 60, 1); L = mz(mz(P(20, 180), P(150, -200, 1), su), P(290 + 110 * math.sin((t - T_SAL) * 11), -450 - 30 * math.cos((t - T_SAL) * 11), 1), w); tk = habla(t, T_YA8, ult(7)); cara = en(t, [(0, "k_contento"), (T_LAR, "k_sorpresa"), (T_SAL - .05, "k_carcajada")]); hd = [-6 * su, -14 * su + 6 * tk, -7 * su + 7 * math.sin((t - T_SAL) * 5.5 - .6) * w]; le += -11 * su + 5.5 * math.sin((t - T_SAL) * 5.5) * w; lgA = ik(-30 * su + 14 * math.sin((t - T_SAL) * 5.5 + .5) * w, 30 * su, k=.5)
        yc = en(t, [(0, "k_contento"), (T_LAR + .06, "k_sorpresa"), (T_SAL + .1, "k_carcajada")]); yL = mz(P(60, 150), P(170, -260), su); yR = mz(P(60, 150), P(-90, 190 + 20 * math.sin(t * 15), 1), w); yh = [0, (-10 + 8 * math.sin(t * 15)) * w - 14 * su, 5 * math.sin(t * 7) * w]; yl = -8 * w * (.5 + .5 * math.sin(t * 7)); ys = .02 * math.sin(t * 15) * w; lgY = ik(18 * math.sin(t * 7 + .6) * w, (44 + 24 * math.sin(t * 15)) * w + 90 * su, k=.8)
        for k in range(2): s.ob += salta(t, T_LAR + .12 + .1 * k, [C2P[0] + .4, C2P[1] + .4, C2P[2] + .5], [1.35, 2.6, .5], 5, 660 + k, "tierraT", 1.5, 1.2, LY + .72, 2.6, 4.9, 1)
    elif t < T_MAN: 
        if t < T_ARR + .3: bala_rebota(t, s, T_BP, 1.55, .5, 9); bala_rebota(t, s, C2 + .42, 2.05, .66, 11)
        b1 = hop((t - T_ARR - .2) / 1.0); L = P(-20 + 14 * math.sin(t * 3), 170 + 10 * math.sin(t * 4), 1); R = P(20, 180); hd = [0, -8 * hop((t - T_AP1) / .9) - 16 * b1 * (t < T_L), 3 * math.sin(t * 1.6)]; le += -7 * b1 * (t < T_L)
        if t < T_L + .25: oR = taza; to = dict(R=mix(ms, bo, min(1, b1)) + [1]); R = P(60, 60, 1); yL = mz(P(60, 150), P(120, -300), hop((t - C2 - .9) / 1.2)); yR = mz(P(60, 150), P(120, -300), hop((t - C2 - .9) / 1.2)); yc = "k_orgullo"
    else:      # le cae: la coge, lee, y ya es tarde
        y = t - T_MAN; gi = golpe(t, T_MAN, 7, 24); c = ss(T_COG - .24, T_COG, t); le_ = ss(T_COG, T_COG + .30, t); rl = acto([(T_COG, [0, -.02, 0, 0]), (T_COG + .16, [0, -.05, 6, .02]), (T_COG + .42, [.02, .0, 38, .02]), (T_COG + .72, [-.03, .01, 24, .06]), (T_LEE - .30, [.03, -.01, 42, .02]), (T_LEE - .02, [.0, .02, 30, .10]), (T_LEE + .35, [-.02, .0, 40, .06]), (T_NOP - .04, [.0, .01, 34, .04]), (T_NOP + .16, [0, -.01, 16, .04]), (T_POL - .04, [0, 0, 12, .04]), (T_POL + .12, [0, -.05, 7, .16]), (T_POL + .5, [0, -.04, 9, .14])], t); h = [SX + rl[0], mix(LY + .80, LY + .97, le_) + rl[1], SZ + .34 + rl[3]]; tk = habla(t, T_LEE, ult(11)); no = ss(T_NOP, T_NOP + .15, t); po = ss(T_POL, T_POL + .10, t)
        to = dict(L=[h[0] - .16, h[1], h[2], c], R=[h[0] + .16, h[1], h[2], c]); L, R = mz(P(20, 180), P(120, -120), hop(y / .3)), mz(P(20, 180), P(120, -120), hop(y / .3)); cara = en(t, [(0, "k_sorpresa"), (T_COG + .1, "k_preocupado"), (T_POL, "k_miedo")])
        if t >= T_COG: oL = dict(k="lataM", s=1.12, m=1, mk=round(mk(t), 2), r=round(rl[2], 1), gx=186, gy=0); s.fx.append(dict(t="chispa99", who="ag", k="lataM", r=round(17 + 5 * math.sin(t * 47), 1)))
        q = acto([(T_MAN, [0, 0, 0, 0, 0, 0]), (T_MAN + .10, [0, 40, 8, 4, 26, 3]), (T_MAN + .24, [-10, -20, -9, -8, -16, -6]), (T_COG + .10, [0, 20, 5, 6, 18, 3]), (T_COG + .45, [10, 10, 3, 8, 8, 7]), (T_COG + .78, [-12, 14, -3, -8, 14, -7]), (T_LEE - .30, [12, 20, 6, 10, 16, 6]), (T_LEE + .02, [0, 26, 8, 2, 22, 0]), (T_LEE + .30, [-6, 0, -2, -6, -8, -8]), (T_NOP - .02, [0, 6, 1, 0, 4, 0]), (T_NOP + .16, [0, 10, -2, 0, -6, -5]), (T_POL - .04, [0, 14, 2, 0, 8, -2]), (T_POL + .12, [-20, -14, -13, -10, -30, -8]), (T_POL + .40, [-14, 0, -10, -8, -20, -6]), (T_BUM, [-22, 10, -13, -10, -26, -8])], t)
        hd = [q[3], q[4] - 6 * tk, q[5]]; le = q[2]; lgA = ik(q[0], q[1], k=.5); yc = en(t, [(0, "k_sorpresa"), (T_COG + .2, "k_preocupado"), (T_POL + .10, "k_miedo")]); nz = ss(T_POL + .06, T_POL + .24, t); no = nz; w = le_ * (1 - no); yh = [(-14 + 6 * math.sin((t - T_COG) * 3.4)) * w, 6 * le_ + 9 * math.sin((t - T_COG) * 4.1) * w - 14 * no, (-10 + 5 * math.sin((t - T_COG) * 3.4 + 1)) * w]; yl = (-9 + 4 * math.sin((t - T_COG) * 3.4 + .6)) * w + 13 * no; lgY = ik(-26 * w + 50 * no, 60 * w + 120 * hop((t - T_POL - .02) / .3), R=(60 * no, -40 * math.sin(pi * no)), k=.8); yL = mz(mz(P(60, 150), P(225, 60 + 20 * math.sin(t * 8), 1), hop((t - T_LEE + .1) / .8)), P(160, -330), no); yR = mz(P(60, 150), P(160, -330), no); g[0] += .10 * no; f[1] += .02 * po * math.sin(t * 60)
        s.offs["manta"] = [0, round(.05 * gi, 4), 0]; s.sc["manta"] = [1, round(1 - .10 * gi, 4), 1]
    vaho(s, [AG[0] + .02, AG[1] + CAB["ag"] - .12, AG[2]], 11, 1.5, .28, .09, .8, 1 if t > T_NI + .3 else 0)
    zb = mix(.30, 1.3, ss(3.4, 5.0, camara(t)[0][1])); s.ch.append(PJ("ag", f, cara, L, R, toca=to, corte=LY + .58, lean=le, head=hd, oL=oL, oR=oR, talk=tk, zBias=round(zb, 3), noCast=True if zb > .6 else None, peso=0, **lgA)); s.ch.append(PJ("yd", g, yc, yL, yR, lean=yl, head=yh, squash=ys, zBias=.36, **lgY))
    s.offs["placa"] = [0, 0, round(-.02 * s.pl, 4)]; s.rot["placa"] = [round(-.012 * s.pl, 4), 0, 0]
def tercera(t, s):
    if T_L <= t < T_COG and t < T_BUM:
        if t < T_MAN: p, r = lata3(t), gir3(t); k = keys([(T_L, .75), (T_L + .35, 1.25), (T_AP0, 2.1), (T_AP1, 2.2), (T_MAN - .1, 1.25), (T_MAN, 1.12)], t)
        else: y = t - T_MAN; q = gir3(T_MAN); p = [LAP[0], LAP[1] + .16 * hop(y / .22) * (y < .22), LAP[2]]; r = mix(q, [-.15, .0, .0], ss(0, .28, y)); k = 1.05
        s.ob.append(dict(k="lataM", p=r3(p), r=r3(r), s=round(k, 3))); s.fx.append(dict(t="mecha99", p=r3(p), r=r3(r), s=round(k, 3)))
        rv = (1 - ss(T_L + .45, T_AP0 - .1, t)) + .7 * ss(T_AP1 + .25, T_AP1 + .5, t); s.ob += [q for q in humea(t, lambda x: (lambda c: [c[0], c[1] - .30 * k * (1 if t < T_AP1 else -1.2), c[2] - .35])(lata3(max(T_L, min(T_MAN, x)))), 5, 760, "nube", .055 * k * rv, .10, .10, .55) if t < T_MAN - .05]
        chispazo(s, T_MAN, [LAP[0], LAP[1], LAP[2] + .1], 26); s.ob += salta(t, T_MAN, [LAP[0], LAP[1] - .1, LAP[2] - .15], [0, 1.6, .1], 8, 770, "nieveT", .7, 3.0, LY + .3, .5)
# ================= ¡BUM! y la huida =================
AQ0, YQ0 = [.18, -8.4], [1.86, -8.8]
def cuerpo(t, who):
    a = AQ0 if who == "aq" else YQ0; d = T_ATE + (.0 if who == "aq" else .14); u = lin(T_BUM + .02, d, t); A = [NX - .7, LY + .8, NZ + .9] if who == "aq" else [NX + .8, LY + .6, NZ + .8]; B = [a[0], G_(*a), a[1]]; h = 1.75 if who == "aq" else 1.95
    if t < d: return arco(t, T_BUM + .02, d - T_BUM - .02, A, B, h), 0, 0, u
    t1 = T_COR2 + (0 if who == "aq" else .30); y = max(0, t - t1); v = 2.55; dd = v * (y - .22 * (1 - math.exp(-y / .22))); x = a[0] - dd; z = a[1] + (.16 if who == "aq" else .22) * dd; z = min(z, -7.05); return [x, G_(x, z), z], dd, min(1, y / .15), 1
def pose_h(t, who, s):
    p, dd, k, u = cuerpo(t, who); d = T_ATE + (.0 if who == "aq" else .14); H_ = HH[who]; f = 1.0 if who == "aq" else 1.15
    if p[0] < -5.6: return
    aire = u < 1; pal = 0 if aire else (1 - k); m = math.sin(t * 17 + (who == "yq") * 2)
    if aire: L, R, lg, le, rot, he, sq = P(190, -430 + 40 * m), P(190, -430 - 40 * m), dict(legIK=dict(hip=[0, 0], L=[-60, -120 - 90 * m], R=[60, -120 + 90 * m], rotL=0, rotR=0, kneeOut=.5)), 0, (-26 if who == "aq" else 24) * hop(u), [0, -14, 0], -.10
    else:
        y = t - d; p_ = dd / (.70 if who == "aq" else .64) + (0 if who == "aq" else .3); lc, b, vu = corre(p_, -1, who, 820 if who == "aq" else 780, k) if k > 0 else ({}, 0, 0); q = acto([(0, [0, 40, 0, -10]), (.09, [0, 300, 5, 30]), (.24, [0, 90, -4, -16]), (.40, [0, 60, 0, 0]), (9, [0, 60, 0, 0])], y); bo = abs(math.sin(y * 13)) * (y > .30) * pal; lg = dict(legIK=lc) if k > .05 else ik(q[0] + 26 * math.sin(y * 13) * (y > .3), q[1], L=(-50, -90 * max(0, math.sin(y * 13)) * (y > .3)), R=(50, -90 * max(0, -math.sin(y * 13)) * (y > .3)), k=.8); p = [p[0], p[1] + .05 * bo + .10 * vu * k, p[2]]      # cae doblando las rodillas, baila de la quemazón y sale a zancadas
        sl = ss(-.2, .4, math.sin((t - T_COR2) * 3.1 + (who == "yq") * 2.2)) * k; L = mz(P(40, 300 + 60 * m), P(180, -330 - 110 * b), k); R = mz(mz(P(40, 300 - 60 * m), P(180, -330 + 110 * b), k), P(-10 + 30 * m, 400), sl); le = q[2] * pal - 13 * k + 5 * b; rot = 0; he = [-6 * k, q[3] * pal + (-14 + 12 * (1 - vu)) * k, -5 * k + 5 * b]; sq = .06 * math.exp(-y * 9)      # una mano arriba, la otra se palmea el culo
    s.ch.append(PJ(who, p, en(t, [(0, "k_miedo"), (d, "k_dolor"), (T_COR2 + .1, "k_miedo")]), L, R, rot=rot if aire else None, lean=le, head=he, squash=sq, tint=FUEGO, luzF=[-.8 if who == "yq" else .7, .55], noCast=True if aire else None, cuerpo=.4, air=round(max(0, p[1] - G_(p[0], p[2])), 3) if aire else None, **lg))
    c = lambda x: (lambda q: [q[0] + .10, q[1] + .40, q[2] - .14])(cuerpo(max(T_BUM + .05, x), who)[0]); s.ob += humea(t, c, 13, 800 + len(who) + (who == "yq") * 11, "holl", .21 * f, .75, .30, .85)
    q = c(t); s.fuego += [dict(p=r3([q[0] + dx, q[1] - .08, q[2] - .03]), w=.20, h=round(.42 + .10 * m, 3), sd=round(dx * 9 + (who == "yq"), 2)) for dx in (-.16, .06)]
    polvo(s, t, d, [p[0], G_(p[0], p[2]), p[2] + .2], 16, .18, 830, 1.3)
    if k > 0:
        for j in range(8): a = T_COR2 + .16 * j + (who == "yq") * .09; q = cuerpo(a, who)[0]; s.ob += salta(t, a, [q[0], q[1] + .04, q[2] + .1], [.8, 1.5, .5], 4, 840 + j, "nieveT", 1.0, 1.1, q[1], .6)
def bum(t, s):
    if t < T_BUM: return
    y = t - T_BUM; C = [NX, LY + .5, NZ]; s.quemado = 1
    if y < .10: s.fx.append(dict(t="tinte", col="#fff6d8", a=round(.92 * (1 - y / .10), 3)))
    if y < .5: s.flash = round(9 * (1 - y / .5), 2); s.fp = [NX, LY + 2, NZ + 2.6]
    flare(s, T_BUM, [NX, LY + 1.1, NZ + 1], 620, .30, 9); sacude(s, T_BUM, 60, 80, .9); sacude(s, T_ATE, 12, 16, .3)
    # bola de fuego que crece y se vuelve humo
    for j in range(24):
        u = (y - .10 * H(j, 901)) / (.75 + .35 * H(j, 902))
        if 0 <= u < 1: e = eo(u, 3); an = j * 2.4; r = (.5 + 1.9 * e) * (.35 + .65 * H(j, 903)); s.ob.append(dict(k="fuegoB" if j % 2 else "fuegoR", p=r3([C[0] + math.cos(an) * r, C[1] + .3 + 2.3 * e * H(j, 904) + .4 * abs(math.sin(an)) * r, C[2] + .5 * math.sin(an) * r]), r=[j, 2 * j, 0], s=round((.35 + .75 * e) * (.6 + .6 * H(j, 905)) * (1 - max(0, (u - .4) / .6) ** 1.3), 3)))
    s.ob += bocanada(t, T_BUM + .22, [NX, LY + 2.6, NZ - .3], 20, 910, "holl", .3, .55, 2.6, 2.6, 1.5) + humea(t, [NX, LY + 2.3, NZ - .5], 12, 930, "holl", .42 * ss(.5, 1.6, y), 3.2, 1.3, 2.4)
    s.ob += salta(t, T_BUM, C, [0, 7.5, 2.6], 20, 940, "nieveT", 2.4, 7, 0, 1.8) + salta(t, T_BUM, C, [0, 7, 2.4], 16, 941, "astilla", 2.2, 7, 0, 2.0) + salta(t, T_BUM, C, [0, 6.5, 2.6], 12, 942, "terron", 1.8, 7, 0, 2.0) + salta(t, T_BUM + .05, C, [0, 6, 2], 18, 943, "chispa3", .30, 7, 0, 1.3)
    polvo(s, t, T_BUM, [NX, LY, NZ + 1.7], 26, .40, 945, 3.2)
    s.offs["placa"] = [0, round(.35 * hop(y / .45) * (y < .45), 3), round(.35 * eo(y / .4), 3)]; s.rot["placa"] = [round(.16 * eo(y / .4) + .05 * golpe(t, T_BUM + .4, 5, 18), 3), 0, round(.05 * eo(y / .4), 3)]; s.offs["ametra"] = [0, 0, round(.3 * eo(y / .4), 3)]; s.rot["ametra"] = [round(-.35 * back(y / .5), 3), .12, round(.22 * back(y / .5), 3)]
    g = ss(.05, .7, y); s.fuego += [dict(p=[round(NX + .95 * math.cos(j * 2.4) * (.25 + .75 * H(j, 31)), 3), LY, round(NZ + .75 * math.sin(j * 2.4), 3)], w=round((1.05 + .5 * H(j, 32)) * (.4 + .6 * g), 3), h=round((1.5 + 1.0 * H(j, 33)) * g, 3), sd=round(j * 3.1, 2)) for j in range(7) if g > .02]
    # el cacho de sillón ardiendo que cae en medio de la nieve: la hoguera
    A = [NX, LY + 1.2, NZ + .5]
    if y < T_HOG - T_BUM: u = lin(T_BUM + .03, T_HOG, t); s.pos["hoguera"] = r3(arco(t, T_BUM + .03, T_HOG - T_BUM - .03, A, [HX, HG, HZ], 3.4)); s.rot["hoguera"] = [round(u * 6.283, 3), 0, round(6.283 * u, 3)]; s.ob += humea(t, lambda x: arco(max(T_BUM + .03, x), T_BUM + .03, T_HOG - T_BUM - .03, A, [HX, HG, HZ], 3.4), 8, 950, "fuegoB", .16, .3, .2, .5)
    else:
        z = t - T_HOG; s.pos["hoguera"] = r3([HX, HG + .10 * hop(z / .2) * (z < .2), HZ]); s.rot["hoguera"] = [0, 0, 0]; gg = ss(0, .5, z); s.fuego += [dict(p=r3([HX + dx, HG + .05, HZ + dz]), w=round(w * (.5 + .5 * gg), 3), h=round(h * (.35 + .65 * gg) * (1 + .06 * math.sin(t * 7 + dx * 9)), 3), sd=sd) for dx, dz, w, h, sd in ((0, 0, .52, .98, 1.3), (-.20, .06, .34, .62, 4.4), (.21, .05, .36, .66, 7.7))]
        s.ob += salta(t, T_HOG, [HX, HG + .1, HZ + .2], [0, 2.6, .8], 14, 951, "nieveT", 1.4, 2.8, HG, 1.2) + salta(t, T_HOG, [HX, HG + .3, HZ], [0, 2.6, .4], 10, 952, "chispa3", .16, 2.4, HG, .8); polvo(s, t, T_HOG, [HX, HG, HZ + .2], 18, .20, 953, 1.5); sacude(s, T_HOG, 8, 14, .3)
        s.fx.append(dict(t="brasas", col="rgba(255,190,80,.9)", b=[[round(HX + .5 * (H(j, 41) - .5) + .10 * math.sin(t * 2 + j) , 3), round(HG + .4 + 1.5 * ph, 3), round(HZ + .1, 3), round(.011 * (1 - ph), 4)] for j in range(9) for ph in [(t * .55 + H(j, 43)) % 1]]))
    cam = camara(t)[0]; c = ss(T_CRU, T_CRU + .8, t); s.rojo = dict(p=r3(mix([NX, 3.4, NZ + 2.2], [HX, HG + 1.0, HZ + .7], c)), c='#ffc23c', i=round((2.3 * g + 4 * math.exp(-y * 4)) * (1 - .35 * c) * (1 + .06 * math.sin(t * 13)), 2), d=round(mix(12, 7, c), 2))
    if t < T_CRU + .8: pose_h(t, "aq", s); pose_h(t, "yq", s)
# ================= toda la trinchera cruza =================
SITIO = dict(gt=([-1.1, -2.0], [.22, -6.35], .55, 1.15), dz=([2.3, -2.0], [1.66, -6.65], .62, 1.0), ta=([2.9, -2.1], [.96, -7.95], .40, 1.35), tb=([-1.7, -2.1], [-.44, -7.35], .70, 1.25))
def cruza(t, s):
    if t < T_CRU: return
    for w, (A, B, a, d) in SITIO.items():
        t0 = T_CRU + a; u = lin(t0, t0 + d, t); e = u if u < .8 else u - .5 * (u - .8) ** 2 / .2; e /= .9; L_ = math.dist(A, B); dd = L_ * e; x, z = mix(A, B, e); y = G_(x, z); y = mix(max(y, .06), y, ss(-3, -4, z)); q = t - t0 - d; H_ = HH[w]
        gi = lin(.0, .24, q); nu = gi < .5; sx = abs(1 - 2 * gi) if 0 < gi < 1 else 1; sx = max(.10, sx); an = u < 1 and u > 0; kx = (B[0] - A[0]) / L_; vk = ss(0, .10, u) * (1 - ss(.86, 1, u)); lg, b, vu = corre(dd / .62, kx, w, 760, vk) if an else ({}, 0, 0); y += .07 * vu * vk; m = math.sin(t * 6 + len(w) * 3 + ord(w[0])); fr = math.sin(t * 13 + ord(w[1])) * (.5 + .5 * math.sin(t * 1.7 + ord(w[0])))
        izq = B[0] < HX; cal = ss(.20, .55, q); mano = [HX + (-.34 if izq else .34), HG + (.78 if w in ("dz", "ta") else .60), HZ + .12]
        pr, le_ = (P(190, -260 + 60 * m), P(190, -260 - 60 * m)) if q < 0 else (P(60, 200, 1), P(60, 200, 1)); L, R = pr, le_; ax = {}; to = {}; face = "k_contento"; tk = 0; hd = [0, 0, 3 * m * .5]; le = 3 * b if an else 0; oR = oL = None; des = 0; ta_ = None
        if q > 0:
            k = 1 if izq else -1; ce, le2 = ("R", "L") if izq else ("L", "R"); L, R = mz(L, P(60, 0, 1), cal), mz(R, P(60, 0, 1), cal); sd = ord(w[0]) * 1.3 + ord(w[1]); fa = ((t + sd) / 2.7) % 1; frt = hop((fa - .05) / .36) * cal; sop = hop((fa - .55) / .30) * cal * (w != "gt" or t < T_FI); le = k * 6 * cal + 3 * math.sin(t * 2.2 + sd) * cal + 2 * b; hd = [k * 5, 4 * cal + 12 * sop - 4 * frt, k * 3 + 3 * math.sin(t * 2.2 + sd - .5)]
            ap = acto([(-.05, [40]), (.10, [190]), (.28, [20]), (.45, [60]), (.8, [40]), (99, [40])], q)[0]; pi_ = ss(.6, .9, math.sin(t * 1.9 + sd)) * (q > .6); ax = ik(k * 30 * cal + 16 * math.sin(t * 2.2 + sd + .5), ap + 12 * math.sin(t * 2.9 + sd) - 14 * frt, L=(0, 0), R=(0, 0), k=.6)      # frena doblando las rodillas, se inclina hacia el fuego y cambia el peso
            gy = G_(*B) + (.86 if w in ("gt", "dz") else 1.02); q1, q2 = (-.30, -.02) if w == "ta" else (k * .56, k * .40)
            m1 = [x + q1 + .03 * fr, gy + .04 * math.sin(t * 9 + ord(w[0])), z + (-.25 if z > HZ else .25), round(cal, 3)]; m2 = [x + q2 - .03 * fr, gy + .09 + .04 * math.sin(t * 8 + ord(w[1])), z + (-.25 if z > HZ else .25), round(cal, 3)]
            c_ = [(m1[0] + m2[0]) / 2, (m1[1] + m2[1]) / 2 + .06, m1[2]]; ru = .035 * math.sin(t * 24 + sd); m1 = mix(m1[:3], [c_[0] + .02, c_[1] + ru, c_[2]], frt) + m1[3:]; m2 = mix(m2[:3], [c_[0] - .02, c_[1] - ru, c_[2]], frt) + m2[3:]      # se frota las manos, las abre al fuego, se las sopla
            if w != "dz" or t < T_LAT - .7: bo_ = [x + k * .05, y + CAB[w] - .36, z + (.30 if z > HZ else .2)]; m1 = mix(m1[:3], [bo_[0] + .05, bo_[1], bo_[2]], sop) + m1[3:]; m2 = mix(m2[:3], [bo_[0] - .05, bo_[1] - .02, bo_[2]], sop) + m2[3:]
            to = {ce: m1, le2: m2}
            if w == "gt":
                des = ss(T_FI + .2, T_LAT, t); tk = habla(t, T_NOT, T_FIN); vu = ss(T_NOT - .15, T_NOT + .15, t); fi = ss(T_LAT + .5, T_LAT + .8, t); face = en(t, [(0, "k_contento"), (T_FI + .1, "k_orgullo"), (T_NOT - .2, "k_chulo"), (T_FIN + .3, "k_contento")]); hd = [8 * vu, 5 - 10 * hop((t - T_FI - .1) / .9) + 4 * tk - 8 * fi, 6 * vu + 3 * math.sin(t * 3) * vu]; le = 4 + 5 * vu + 2.5 * math.sin(t * 2.2) - 4 * hop((t - T_NOT + .3) / .5); pe = ss(T_NOT - .08, T_NOT + .16, t) * (1 - ss(T_FIN + .3, T_FIN + .6, t)); to[le2] = mix(to[le2][:3], [x + .40, gy + .14 + .05 * tk + .03 * math.sin(t * 5), z + .32], pe) + [1]
                s.ob += [dict(k="hieloT", p=r3([x + dx, y + 1.28 - 4.9 * yy * yy, z + .30]), r=[0, 0, 0], s=.42) for j, dx in ((0, -.10), (1, .12), (2, -.08), (3, .10), (4, .0)) for yy in [t - T_FI - .35 - .42 * j] if 0 <= yy < .48]
            if w == "dz":
                sa = ss(T_LAT, T_LAT + .30, t); face = en(t, [(0, "k_orgullo"), (T_LAT - .05, "k_chulo"), (T_LAT + .45, "k_guino")]); hd = [-5, 3 - 4 * sa, -4 - 5 * sa]
                if t > T_LAT - .55: ba = ss(T_LAT - .55, T_LAT - .14, t); oL = lata2(0, round(.92 * lin(T_LAT - .20, T_LAT - .06, t), 3), r=round(8 * math.sin(t * 6) * (1 - sa), 1)) if t > T_LAT - .19 else None; u = back(lin(T_LAT - .12, T_LAT + .46, t), 1.0); to["L"] = mix(mix(to["L"][:3], [x - .20, gy - .24, z + .2], ba), [x - .47, gy + .20 + .02 * math.sin(t * 9), z + .25], u) + [1]
        s.ch.append(PJ(w, [x, y, z], face, L, R, toca=to, lean=le, head=hd, talk=tk, deshielo=round(mix(.35, 1, des), 3) if w == "gt" else None, hollin=.45 if w == "tb" else None, nuca=1 if nu else None, sx=sx if sx < 1 else None, squash=.04 * hop((q + .02) / .2), tint=FUEGO, luzF=[(1 if izq else -1), round(.95 * ss(.1, .4, q), 3)] if q > .1 else None, oR=oR, oL=oL, **(dict(legIK=lg) if lg else ax)))
        if q < .5: vaho(s, boca_de(w, [x, y, z]), ord(w[0]), .8, .4, .10, .8, 0 if nu else 1)
        if an:
            for j in range(7): aa = t0 + .17 * j; ee = lin(t0, t0 + d, aa) / .9; qx, qz = mix(A, B, min(1, ee)); s.ob += salta(t, aa, [qx, G_(qx, qz) + .04, qz + .1], [0, 1.4, .6], 3, 860 + j + ord(w[1]), "nieveT", .9, 1.2, G_(qx, qz), .5)
# ================= la papelera =================
def casa(t, s):
    O = [X1 - .86, 0, .20]; C = [X1 + .10, 0, .05]; PA = [X1 + .84, 0, .10]; s.pos["papelera"] = PA; s.copos = 0
    HO = [X1 - .42, .98, .46]; HU = [X1 - .54, .74, .30]; HF = [X1 - .42, 1.56, .46]; FA = [X1 - .06, 1.50, .40]
    w1 = ss(T_B1 - .66, T_B1 - .28, t); f1 = lin(T_B1 - .28, T_B1 + .02, t); w2 = ss(T_B2 - .42, T_B2 - .12, t); f2 = lin(T_B2 - .10, T_B2 + .06, t); d1 = 1 - ss(T_B1 + .2, T_B1 + .45, t); d2 = 1 - ss(T_B2 + .3, T_B2 + .6, t)
    c = C1
    HB = [(c, HO), (c + .70, HO), (c + .86, [X1 - .46, 1.04, .46]), (c + 1.03, [X1 - .38, 1.42, .46]), (T_TAP + .06, [X1 - .36, 1.45, .46]), (T_TAP + .24, [X1 - .42, 1.08, .46]), (c + 1.60, [X1 - .34, .84, .46]), (c + 1.88, [X1 - .40, .94, .46]), (c + 2.08, [X1 - .42, .98, .46]), (c + 2.24, [X1 - .46, 1.36, .46]), (c + 2.38, [X1 - .22, 1.32, .46]), (c + 2.52, [X1 - .25, 1.27, .46]), (c + 2.70, [X1 - .58, .88, .46]), (c + 2.86, [X1 - .57, .93, .46]), (T_B1 - .66, HO)]
    jug = .32 * hop((t - c - .08) / .56); h = acto(HB, t) if t < T_B1 - .66 else mix(HO, HU, w1); h = mix(h, HF, f1)
    CJ = [X1 - .60, .88, .48]      # la segunda bola la lleva en la otra mano desde el principio; tras el primer tiro se la cambia
    if t > T_B1 + .05: h = keys([(T_B1 + .02, HF), (T_B1 + .40, CJ), (T_B1 + .62, [X1 - .34, 1.14, .50]), (T_B2 + .05, [X1 - .37, 1.64, .50]), (T_B2 + .34, [X1 - .35, 1.60, .50]), (T_B2 + .76, HO)], t)
    cele = ss(T_ENC, T_ENC + .15, t); lz = hop((t - T_B1 + .14) / .3) + hop((t - T_B2 + .12) / .3)
    q = acto([(c, [0, 20, 1, 2, 4, 1, 0, 0]), (c + .10, [0, 46, 3, 5, 10, 3, 0, 0]), (c + .34, [0, -14, -2, 0, -14, -2, 0, 0]), (c + .64, [4, 44, 3, 5, 8, 3, 0, 0]), (c + .86, [-34, 60, -8, -5, 2, -6, 0, 0]), (c + 1.03, [38, 40, 9, 9, -2, 8, 40, 0]), (T_TAP + .06, [34, 30, 8, 9, -4, 6, 40, 0]), (T_TAP + .24, [-44, 50, -11, -10, -14, -8, 20, -40]), (c + 1.60, [30, 90, 11, 18, 8, 11, 20, -40]), (c + 1.88, [-40, -20, -9, -12, -22, -9, 0, -30]), (c + 2.08, [-6, 40, -2, 0, 6, 0, 0, 0]), (c + 2.24, [-60, 110, -13, -6, 6, -6, -60, -20]), (c + 2.38, [66, 90, 13, 12, 6, 8, 110, 0]), (c + 2.52, [30, 40, 3, 2, -4, 0, 90, 0]), (c + 2.70, [-14, 10, -4, -8, -6, -9, 0, 0]), (c + 2.86, [10, 30, 1, 6, 4, 7, 0, 0]),
              (T_B1 - .72, [0, 0, 0, 0, 0, 0, 0, 0]), (T_B1 - .34, [-60, 110, -12, -6, 6, -4, 0, -30]), (T_B1 - .14, [-70, 80, -14, -8, -4, -6, -90, -20]), (T_B1 + .02, [70, 90, 12, 10, 8, 6, 150, 0]), (T_B1 + .22, [60, 60, 8, 6, 2, 3, 150, 0]), (T_B1 + .50, [0, 0, 0, 0, 0, 0, 0, 0]), (T_B2 - .50, [0, 0, 0, 0, 0, 0, 0, 0]), (T_B2 - .22, [-30, 190, -7, -4, 16, -3, -30, 0]), (T_B2 + .03, [20, -24, 6, 6, -20, 5, -20, 0]), (T_B2 + .24, [16, -8, 4, 4, -14, 4, 0, 0]), (T_B2 + .55, [0, 10, 0, 0, -4, 0, 0, 0]), (T_ENC - .02, [6, 60, 3, 4, 4, 2, 0, 0]), (T_ENC + .12, [0, -30, -4, 0, -16, -4, 0, 0]), (T_ENC + .28, [0, 60, 2, 0, 4, 2, 0, 0]), (T_ENC + .42, [0, -20, -3, 0, -12, -3, 0, 0]), (T_ENC + .6, [0, 20, 0, 0, 0, 0, 0, 0])], t)
    zl = ik(q[0], q[1], R=(q[6], -50 * max(hop((t - T_B1 + .30) / .32), hop((t - c - 2.24) / .15), hop((t - c - 2.54) / .16), hop((t - c - .88) / .14))), L=(q[7], -40 * hop((t - T_TAP - .08) / .15)), k=.75) if t < T_B1 + .5 or T_B2 - .5 < t < T_ENC + .6 else {}
    L = mz(P(110, 80), P(190, -330 - 40 * math.sin((t - T_ENC) * 14)), cele); L = mz(L, P(230, -60), hop((t - T_B1 + .3) / .6)); pl = 1 - ss(T_B1 + .42, T_B1 + .58, t); HL = mix([X1 - 1.05 + q[0] * UN * 1.2, .70 - q[1] * UN * .6, .46], CJ, ss(T_B1 + .14, T_B1 + .40, t)); s.ch.append(PJ("oz", O, en(t, [(0, "k_contento"), (c + .88, "k_guino"), (T_TAP + .10, "k_sorpresa"), (c + 1.62, "k_serio"), (c + 2.20, "k_esfuerzo"), (c + 2.44, "k_contento"), (c + 2.66, "k_preocupado"), (T_B1 - .70, "k_malvado"), (T_B1 - .1, "k_esfuerzo"), (T_CAR1 + .1, "k_serio"), (T_B2 - .3, "k_malvado"), (T_B2 + .5, "k_contento"), (T_ENC + .05, "k_carcajada")]), L, P(120, 40, 1), toca=dict(R=h + [1 - .8 * cele], L=HL + [pl]), lean=q[2], head=[4 + q[3], q[4] - 5 * (jug > .05), q[5] + 3 * math.sin(t * 2.4)], squash=0, tint=VT, **zl))
    y1 = t - T_CAR1; gp = golpe(t, T_CAR1, 6, 18); si = ss(T_B2 + .10, T_B2 + .40, t); to = ss(T_ENC + .10, T_ENC + .25, t)
    ca = acto([(c, [.08, .80, 0]), (c + .32, [.02, .84, -7]), (c + .60, [.10, .78, 5]), (T_TAP - .14, [.30, 1.04, 12]), (T_TAP + .05, [.77, .47, 0]), (T_TAP + .16, [.76, .53, 3]), (c + 1.74, [.75, .51, -3]), (c + 1.98, [.16, .86, -12]), (c + 2.30, [.04, .90, -5]), (c + 2.46, [.02, 1.22, 4]), (c + 2.62, [.03, 1.17, 0]), (c + 2.84, [.12, .82, 11]), (c + 3.04, [.05, .88, -7]), (c + 3.30, [.09, .85, 6]), (T_B1, [.06, .86, 0]), (T_B1 + .1, [.06, .86, 0])], t)      # la carpeta: tapa la papelera como una tapadera, luego le tapa a él
    B = acto([(c, [0, 0, 0, 0, 0, 0]), (c + .32, [-20, 14, -4, -8, -6, -5]), (c + .60, [6, 56, 3, 4, 10, 3]), (T_TAP - .14, [16, -18, 3, 6, -14, 4]), (T_TAP + .05, [72, 120, 15, 14, 16, 9]), (T_TAP + .30, [50, 50, 10, -8, -10, -7]), (c + 1.58, [58, 76, 12, -4, -4, -4]), (c + 1.74, [40, 40, 8, -8, -10, -6]), (c + 1.98, [-34, 66, -8, -6, 6, -5]), (c + 2.30, [-8, 16, -3, -8, -12, -5]), (c + 2.46, [30, 150, 11, 12, 26, 9]), (c + 2.62, [34, 120, 9, 8, 18, 5]), (c + 2.84, [-6, 6, -6, -4, -18, -7]), (c + 2.96, [0, 56, 3, 2, 0, 3]), (c + 3.10, [-4, 4, -6, -4, -16, -6]), (c + 3.24, [0, 46, 2, 2, -2, 2]), (T_B1 - .16, [-10, 4, -4, -6, -10, -4]), (T_B1 + .10, [0, 0, 0, 0, 0, 0]), (T_B1 + .2, [0, 0, 0, 0, 0, 0])], t)
    dd = hop((t - T_TAP - .28) / .62) ** .6; ri = hop((t - c - 2.72) / .6)
    c_ = acto([(T_CAR1 - .02, [0, 0, 0, 0, 0, 0, 0, 0]), (T_CAR1 + .07, [-20, 40, 10, 22, -22, 10, 0, 0]), (T_CAR1 + .20, [50, 130, 13, 6, 6, 4, 0, 110]), (T_CAR1 + .42, [10, 40, -3, -4, 4, -3, 0, 60]), (T_CAR1 + .60, [0, 0, 0, 0, 0, 0, 0, 0])], t); lz_ = math.sin((t - T_CAR1) * 13) * visto(t, T_CAR1 + .42, T_B2 + .1); c_[2] += 4 * lz_; c_[4] += 8 * lz_
    cl = ik(c_[0], c_[1], R=(c_[7], -50 * hop((t - T_CAR1 - .06) / .16)), k=.8) if T_CAR1 - .02 < t < T_CAR1 + .6 else ik(B[0], B[1], R=(90 * ss(T_TAP - .12, T_TAP + .04, t) * (1 - ss(c + 1.74, c + 1.92, t)), -50 * max(hop((t - T_TAP + .12) / .16), hop((t - c - 1.76) / .16))), k=.8) if t < T_B1 + .1 else ik(0, 90 * to, L=(-20 * to, 0), R=(20 * to, 0), k=.8) if to > 0 else {}
    s.ch.append(PJ("cz", [C[0], 0, C[2]], en(t, [(0, "k_malvado"), (T_TAP - .16, "k_chulo"), (T_TAP + .26, "k_orgullo"), (c + 2.36, "k_miedo"), (c + 2.74, "k_carcajada"), (c + 3.26, "k_malvado"), (T_CAR1, "k_dolor"), (T_CAR1 + .42, "k_carcajada"), (T_B2 + .16, "k_sorpresa"), (T_ENC + .34, "k_preocupado")]), mz(mz(mz(P(-60, 170, 1), P(170, -170, 1), dd), P(-130, 190 + 22 * math.sin(t * 26), 1), ri), P(60, 330), to), P(-60, 160, 1), toca=dict(R=[X1 + ca[0], mix(ca[1], .60, to), .36, 1]), oR=dict(k="carpeta", s=1.05, a=round(ca[2] + 14 * to, 1)), lean=B[2] + c_[2] + 9 * si * (1 - to), head=[8 * si + c_[3] + B[3] + 7 * dd * math.sin(t * 15), c_[4] + B[4] - 22 * si * (1 - to) + 16 * to, c_[5] + B[5] + 7 * si + 5 * to], tint=VT, **cl))
    ga = lambda q: dict(k="papelB", p=r3(q[:3]), r=[round(q[3], 2), round(q[3] * 1.3, 2), 0], s=1.5)
    # bola 1: en la mano → a la cara → rebota y rueda
    if t < T_B1: s.ob.append(ga([h[0] + .02, h[1] + .10 + jug, max(.80, h[2] + .05), t * 5 * (jug > 0)]))
    elif t < T_CAR1: s.ob.append(ga(mix([HF[0] + .02, HF[1] + .10, .80], FA, lin(T_B1, T_CAR1, t)) + [t * 14]))
    else: v = y1; x = FA[0] - .62 * min(v, .60) - .12 * min(max(0, v - .60), .6); yy = max(.13, FA[1] - .75 * v - 4.4 * v * v) if v < .48 else .13 + .22 * hop((v - .48) / .28) * (v < .76); s.ob.append(ga([x, yy, .75, -v * 9 if v < 1.4 else -12.6])); chispazo(s, T_CAR1, [FA[0] - .05, FA[1], FA[2] + .1], 30); sacude(s, T_CAR1, 8, 6, .25)
    # bola 2: por encima → a la papelera
    A = [X1 - .35, 1.76, .80]
    def b2(x): u = lin(T_B2, T_ENC, x); return [mix(A[0], PA[0], u), A[1] + (.42 - A[1]) * u + 4 * 1.30 * u * (1 - u), mix(A[2], PA[2] + .02, max(0, (u - .70) / .30))]
    if t < T_B2: hb = HL if t < T_B1 + .40 else h; s.ob.append(ga([hb[0] - .03 * pl * (t < T_B1 + .40) + .02 * (t >= T_B1 + .40), hb[1] + .08 + .02 * (t >= T_B1 + .40), max(.80, hb[2] + .05), 1]))
    elif t < T_ENC: s.ob.append(ga(b2(t) + [t * 9])); 
    elif t >= T_ENC: v = t - T_ENC; s.ob.append(ga([PA[0] + .03 * eo(v / .3), .42 - .26 * ei(v / .10) + .06 * hop((v - .10) / .2) * (v > .1), PA[2], 6 + 3 * eo(v / .4)])); s.rot["papelera"] = [0, 0, round(.10 * golpe(t, T_ENC, 5, 19), 3)]; s.ob += salta(t, T_ENC, [PA[0], .5, PA[2]], [0, 1.4, .5], 5, 990, "nieveT", .4, 1.2, 0, .5)
    if t >= T_B2 + .08: s.fx.append(dict(t="puntos99", pts=[r3(b2(T_B2 + .07 * j)) for j in range(1, 14) if T_B2 + .07 * j < min(t - .05, T_ENC - .06) and t < T_ENC + .5 + .02 * j]))
# ================= vida de fondo =================
def tc(t):   # el tiempo de la nieve: casi se para mientras la lata está arriba
    k = lambda x: x if x < T_AP0 else T_AP0 + .10 * (x - T_AP0) if x < T_AP1 else T_AP0 + .10 * (T_AP1 - T_AP0) + (x - T_AP1); return sum(k(t + d) for d in (-.12, -.06, 0, .06, .12)) / 5
def animo(t):
    if C1 <= t < C2: return "casa"
    k = round(ss(T_BUM + .05, T_BUM + .6, t), 4); return "nieve" if k <= 0 else "nieveF" if k >= 1 else ["nieve", "nieveF", k]
def frame(i):
    t = i / FPS; s = S(); s.i = i; s.t = t; s.ch, s.fx, s.bg, s.ob, s.hide, s.fuego = [], [], [], [], [], []; s.offs, s.rot, s.sc, s.pos = {}, {}, {}, {}; s.vela = None; s.velaI = None; s.flash = 0; s.fp = None; s.fr = None; s.rojo = None; s.alam = None; s.quemado = 0; s.copos = None; s.brasa = None
    if C1 <= t < C2: casa(t, s)
    else:
        trinchera(t, s); nido(t, s); tercera(t, s); bum(t, s); cruza(t, s)
        if t < T_COR2: s.pos.setdefault("caramX", FUERA)
        if t >= T_PL and "tubo" not in s.pos: s.pos["tubo"] = PT; s.pos["base"] = [PT[0], FY, PT[2]]; s.alam = 1
    p, l, f = camara(t); s.ob = [q for q in s.ob if q.get("s", 1) > .004]; s.fuego = [q for q in s.fuego if q["h"] > .02]
    for t0, d in VIAJES:
        if visto(t, t0 + .1, t0 + d - .1): s.fx.append(dict(t="zoomb", k=round(.13 * hop((t - t0 - .1) / (d - .2)), 3), x=540, y=880))
    if visto(t, T_L + .06, T_L + .5): s.fx.append(dict(t="zoomb", k=round(.16 * hop((t - T_L - .06) / .44), 3), x=540, y=1000))
    for t0, d in ((T_ZO, .36), (T_VU, .32)):
        if visto(t, t0, t0 + d): s.fx.append(dict(t="barrido", dy=round(230 * hop((t - t0) / d))))
    for c in (C1, C2):
        if visto(t, c, c + .13): s.fx.append(dict(t="barrido", dx=round(460 * (1 - (t - c) / .13))))
    s.fx.sort(key=lambda q: dict(zoomb=1, barrido=1, tinte=4, sacude=5).get(q["t"], 0))
    if p[2] >= 1.55 and t < C1 or C2 <= t < T_BUM and p[2] >= 1.45: s.hide += ["trasera", "nieveT", "campo_t"]
    if t < T_BUM and not C1 <= t < C2:      # desde muy arriba la gente se vería como un punto: se le devuelve su tamaño
        F_ = dict(p=p, l=l, fov=f)
        for c in s.ch:
            q = c["foot"]; cf = math.hypot(q[0] - p[0], q[2] - p[2]) / max(.01, math.dist(q, p)); w = 1 - ss(.30, .52, cf); wt = ss(.28, .75, cf)
            if c.get("toca") and wt < 1: c["toca"] = {k: v[:3] + [round((v[3] if len(v) > 3 else 1) * wt, 3)] for k, v in c["toca"].items()}
            if c["who"] in ("dz", "ta", "tb") and c.get("toca") and (T_NI <= t < T_LA + .90 or C2 <= t < T_ME + .95 or t > T_L + .1 or T_P2 <= t < C1): wm = (1 - ss(T_NI, T_NI + .32, t) + ss(T_LA + .40, T_LA + .90, t) - ss(T_P2, T_P2 + .3, t)) if t < C1 else ss(T_ME + .60, T_ME + .95, t) * (1 - ss(T_L + .1, T_L + .3, t)); c["toca"] = {k: v[:3] + [round((v[3] if len(v) > 3 else 1) * wm, 3)] for k, v in c["toca"].items()}
            if c["who"] in ("dz", "ta", "tb", "gt") and w > 0:
                a, b = pantalla(F_, q), pantalla(F_, [q[0], q[1] + 1, q[2]]); u = 960 / math.tan(math.radians(f / 2)) / max(.3, a[2]); c["H"] = round(HH[c["who"]] * mix(1, min(14, u / max(1, math.hypot(a[0] - b[0], a[1] - b[1]))), w), 4); c["zBias"] = 4; c["noCast"] = True
    o = dict(t=round(t, 3), tc=round(tc(t), 4), mood=animo(t), p=r3(p), l=r3(l), fov=round(f, 3), chars=s.ch, fx=s.fx, bgfx=s.bg, obj3=s.ob, hide=s.hide, offs={k: r3(v) for k, v in s.offs.items()}, rot=s.rot, sc=s.sc, pos=s.pos, fuego=s.fuego)
    if s.vela: o["vela"] = r3(s.vela); o["velaI"] = round(s.velaI, 3)
    if s.flash: o["flash"] = round(s.flash, 2); o["fp"] = r3(s.fp); o.update(dict(fr=s.fr) if s.fr else {})
    for k in ("rojo", "alam", "quemado", "copos", "brasa"):
        if getattr(s, k) is not None and not (k == "quemado" and not s.quemado): o[k] = getattr(s, k)
    return o
# ================= miradas y golpes (los aplica actua99.js) =================
def D(x, y): return dict(dir=[x, y])
MIRADAS = [dict(t=0, quien="dz", a=D(.75, .25)), dict(t=T_PO, quien="dz", a="camara"), dict(t=T_FUE + .25, quien="dz", a=D(.3, -.85)), dict(t=T_RB, quien="dz", a=D(-.7, .25)), dict(t=T_GR + .05, quien="dz", a=D(-.75, .05)), dict(t=T_CG + .1, quien="dz", a=D(.75, -.05)), dict(t=T_IN + .30, quien="dz", a="camara"), dict(t=T_NO + .1, quien="dz", a=D(.6, .45)), dict(t=T_TI, quien="dz", a=D(.75, .15)), dict(t=T_CIE - .05, quien="dz", a=D(.2, -.9)), dict(t=T_MO + .3, quien="dz", a=D(.65, .15)), dict(t=T_ESP + .4, quien="dz", a=D(.5, .45)), dict(t=T_PLO + .12, quien="dz", a="camara"), dict(t=T_LA, quien="dz", a="camara"), dict(t=T_DRO - .45, quien="dz", a=D(.65, .2)), dict(t=T_P1 + .4, quien="dz", a=D(.25, -.85)), dict(t=T_L2 + .22, quien="dz", a=D(.6, .3)), dict(t=T_P2 + .4, quien="dz", a=D(.25, -.85)), dict(t=C2, quien="dz", a=D(.4, .45)), dict(t=T_DR3 - .35, quien="dz", a=D(.6, .2)), dict(t=T_L + .3, quien="dz", a=D(.2, -.9)), dict(t=T_CRU, quien="dz", a=D(-.6, .35)), dict(t=T_NOT + .1, quien="dz", a=D(-.8, .2)),
 dict(t=0, quien="gt", a=D(.6, .1)), dict(t=T_HIE + .06, quien="gt", a=D(.1, -.85)), dict(t=T_HIE + .95, quien="gt", a=D(.8, -.35)), dict(t=T_CG, quien="gt", a=D(.8, .1)), dict(t=T_ALU + .55, quien="gt", a=D(-.75, .1)), dict(t=T_AL0 + .3, quien="gt", a=D(-.7, .1)), dict(t=T_PL + .6, quien="gt", a=D(-.8, .1)), dict(t=T_CRU, quien="gt", a=D(.7, .35)), dict(t=T_NOT - .12, quien="gt", a=D(.85, -.25)), dict(t=T_FIN + .15, quien="gt", a=D(.8, .1)),
 dict(t=0, quien="ta", a=D(.8, .1)), dict(t=T_FUE, quien="ta", a=D(.3, -.8)), dict(t=T_NO, quien="ta", a=D(-.75, .2)), dict(t=T_CAL - .3, quien="ta", a=D(-.3, .7)), dict(t=T_PLO + .1, quien="ta", a=D(-.4, .7)), dict(t=T_LA, quien="ta", a=D(.75, .1)), dict(t=T_P1 + .4, quien="ta", a=D(.3, -.85)), dict(t=C2, quien="ta", a=D(.75, .1)), dict(t=T_L + .1, quien="ta", a=D(.3, -.9)), dict(t=T_CRU, quien="ta", a=D(.7, .45)),
 dict(t=T_MO - .2, quien="tb", a=D(-.7, .3)), dict(t=T_SUB + .1, quien="tb", a=D(-.35, .9)), dict(t=T_PUF + .32, quien="tb", a=D(-.8, .1)), dict(t=T_PLO + .1, quien="tb", a=D(-.75, .3)), dict(t=T_LA, quien="tb", a=D(.45, -.85)), dict(t=T_DRO - .2, quien="tb", a=D(-.75, -.1)), dict(t=T_P1 + .4, quien="tb", a=D(.45, -.85)), dict(t=T_COR + .15, quien="tb", a=D(-.75, -.35)), dict(t=T_DR2 + .30, quien="tb", a=D(.45, -.85)), dict(t=C2, quien="tb", a=D(-.75, -.2)), dict(t=T_L + .1, quien="tb", a=D(-.1, -.9)), dict(t=T_CRU, quien="tb", a=D(-.7, .3)),
 dict(t=0, quien="ag", a=D(.15, .45)), dict(t=T_NI, quien="ag", a=D(.2, -.2)), dict(t=T_SOR + .5, quien="ag", a="camara"), dict(t=T_MAN0, quien="ag", a=D(.1, .8)), dict(t=T_BAL[0] + .1, quien="ag", a=D(-.3, .5)), dict(t=T_P2 + .20, quien="ag", a=D(-.3, -.8)), dict(t=T_LAR - .05, quien="ag", a=D(-.8, .4)), dict(t=T_SAL, quien="ag", a="camara"), dict(t=C2, quien="ag", a=D(.2, .3)), dict(t=T_MAN + .02, quien="ag", a=D(.05, .9)), dict(t=T_NOP + .1, quien="ag", a="camara"), dict(t=T_POL + .08, quien="ag", a=D(.25, .75)),
 dict(t=0, quien="yd", a=D(-.3, .4)), dict(t=T_NI, quien="yd", a=D(-.7, .1)), dict(t=T_BAL[0] + .1, quien="yd", a=D(-.6, .6)), dict(t=T_LAR - .05, quien="yd", a=D(-.85, .3)), dict(t=T_SAL + .2, quien="yd", a=D(-.7, 0)), dict(t=T_MAN + .1, quien="yd", a=D(-.8, .45)), dict(t=T_NOP + .1, quien="yd", a=D(-.7, .2)),
 dict(t=C1, quien="oz", a=D(.7, .1)), dict(t=T_B2 - .3, quien="oz", a=D(.6, -.6)), dict(t=T_B2 + .4, quien="oz", a=D(.75, .1)), dict(t=T_ENC + .25, quien="oz", a=D(.8, 0)), dict(t=C1, quien="cz", a=D(-.75, .1)), dict(t=T_CAR1 + .5, quien="cz", a=D(-.7, .1)), dict(t=T_B2 + .12, quien="cz", a=D(.05, -.9)), dict(t=T_B2 + .86, quien="cz", a=D(.75, .2)), dict(t=T_ENC + .45, quien="cz", a="camara"),
 dict(t=0, quien=["aq", "yq"], a=D(-.6, .0))]
GOLPES = [dict(quien=["ta", "dz"], t=T_RA + .2, tipo="casco", fuerza=.35), dict(quien="gt", t=T_HIE, tipo="casco", fuerza=.8), dict(quien=["ta", "tb"], t=T_P1 + .03, tipo="casco", fuerza=.5), dict(quien=["ta", "tb"], t=T_P2 + .03, tipo="casco", fuerza=.5), dict(quien=["dz", "ta", "tb"], t=T_L + .03, tipo="casco", fuerza=.6), dict(quien="ag", t=T_LAR + .05, tipo="casco", fuerza=.35), dict(quien=["ag"], t=T_MAN, tipo="casco", fuerza=.4), dict(quien=["aq"], t=T_ATE, tipo="casco", fuerza=.5), dict(quien="gt", t=T_BON, tipo="casco", fuerza=.7), dict(quien=["ta", "gt"], t=T_PL + .42, tipo="casco", fuerza=.5)]
CORTES = [C1, C2]; SALTOS = [C1, C2]
def pantalla(f, P):   # punto del mundo → píxel (y distancia)
    p, l = f["p"], f["l"]; z = [p[i] - l[i] for i in range(3)]; n = math.hypot(*z); z = [a / n for a in z]; x = [z[2], 0, -z[0]]; n = math.hypot(*x); x = [a / n for a in x]; y = [z[1] * x[2], z[2] * x[0] - z[0] * x[2], -z[1] * x[0]]
    d = [P[i] - p[i] for i in range(3)]; c = [sum(a * b for a, b in zip(e, d)) for e in (x, y, z)]; k = 960 / math.tan(math.radians(f["fov"] / 2)) / max(1e-3, -c[2]); return 540 + c[0] * k, 960 - c[1] * k, -c[2]
def actua(Fs):
    e = dict(F=Fs, miradas=MIRADAS, golpes=GOLPES, saltos=SALTOS); r = subprocess.run(["node", os.path.join(AQUI, "actua99.js"), os.path.join(AQUI, "reparto99.json")], input=json.dumps(e), capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr[-3000:])
    if r.stderr: print(r.stderr, file=sys.stderr)
    return json.loads(r.stdout)
def remata(Fs):
    for f in Fs:
        for c in f["chars"]:
            if c["who"] == "tb" and (c.get("cara") or {}).get("solo") and c.get("talk", 0) > .001: del c["cara"]      # tan ladeado, el parpadeo le movería la boca
            if (c.get("cara") or {}).get("solo") and c.get("talk", 0) > .001: c["cara"]["h"] = 1      # parpadea hablando: la boca no salta
    return Fs
def todos(): return remata(actua([frame(i) for i in range(round(TOT * FPS))]))
if __name__ == "__main__":
    m = sys.argv[1]
    if m == "frames": print(json.dumps(todos()))
    elif m == "words": print(json.dumps(WORDS, ensure_ascii=False))
    elif m == "plan": print("TOT", TOT, "cortes", round(C1, 2), round(C2, 2)); [print(l + 1, round(a, 2), LINES[l][0][:50]) for l, a in enumerate(T0)]; print({k: (round(v, 2) if not isinstance(v, list) else [round(x, 2) for x in v]) for k, v in globals().items() if k.startswith("T_")})
    elif m == "key": T_ = todos(); print(json.dumps([dict(T_[min(len(T_) - 1, round(float(x) * FPS))], name=f"t{float(x):06.3f}") for x in sys.argv[2].split(",")]))
