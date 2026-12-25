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
GAP = .13; VEL = .965; PAUSA = {4: .50, 8: .30, 9: .85, 12: .08}      # 9: enciende la tercera en silencio
EXTRA = {(10, 3): 1.15}      # silencio buscado: la lata parada arriba (después del segundo «sube…»)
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
def paseo(t, L, Hh, amp=.85):   # L = [(t, x)…]: x del pie y piernas mientras se mueve (el pie de apoyo no patina)
    x = keys(L, t); v = keys(L, t + .02) - keys(L, t - .02); k = min(1, abs(v) / .02)
    d = 0
    for (a, p), (b, q) in zip(L, L[1:]):
        if t > a: d += abs(keys([(a, p), (b, q)], t) - p)
    if k < .05: return x, {}, 0
    lg, b = anda(d if v > 0 else -d, amp * k, Hh); return x, dict(legIK=lg), b * k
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
T_YA = .30; T_PO = T_YA + .80; T_TOS = tw(0, "única"); T_ZO = tw(0, "con") - .30; T_FUE = T_ZO + .42; T_VU = tw(0, "a") - .10; T_RA = T_VU + .10; T_RB = T_RA + 1.05
T_SA = T0[1] - .42; T_HIE = tw(1, "carámbanos") + .30; T_NOS = tw(1, "«¡Nos"); T_TU = tw(1, "tú") - .05; T_CAR = tw(1, "cargas")
T_PAT = T_NOS + .72; T_IN = T0[2] - .16; T_EL = tw(2, "«El"); T_LUE = tw(2, "viene") - .05
T_NO = T0[3] - .22; T_AL0 = tw(3, "Forra") - .10; T_AL1 = tw(3, "vuelta…", 1, True) + .02; T_PL = tw(3, "planta") + .16; T_CIE = tw(3, "mirando") - .05
T_MO = T0[4] - .34; T_DES = tw(4, "«Deshollinador,"); T_ESP = tw(4, "¿esperas"); T_NOE = tw(4, "Noel?»") + .05; T_PLO = ult(4) - .02
T_NI = T0[5] - .30; T_SOR = tw(5, "tiene") - .1; T_MAN0 = tw(5, "manta") - .15; T_PLA = tw(5, "plancha") - .55; T_BAL = [tw(5, "acero") + .05, tw(5, "todo") - .10, tw(5, "rebota.") - .08, tw(5, "rebota.") + .22]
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
def tubo(t):   # → posición del codo y giro
    if t < T_YA + .16: q = mix(TUBO[0][1], TUBO[1][1], ei(t / T_YA, 1.6)) if t < T_YA else mix(TUBO[1][1], TUBO[2][1], eo((t - T_YA) / .16, 2)); q[3] += .035 * math.sin(t * 62) * (t < T_YA)
    elif t < T_PO: q = curva([(T_YA + .10, TUBO[1][1])] + TUBO[2:], t)
    else:
        q = list(TUBO[-1][1]); q[1] += .05 * hop((t - T_PO) / .14) * (t < T_PO + .14); q[3] += .05 * golpe(t, T_PO, 7, 18)
        u = back(lin(T_LUE, T_LUE + .42, t), 1.3); q = mix(q, [.43, -1.34, .52, 2 * pi - .36], u)
        a = ss(T_NO, T_NO + .66, t); q = mix(q, [PT[0], FY + .52, PT[2], 2 * pi], a); q[1] += .10 * hop((t - T_NO) / .66)
        if T_AL0 < t < T_AL1 + .1: q[3] += .016 * math.sin((t - T_AL0) * 17); q[0] += .006 * math.sin((t - T_AL0) * 17)
        if t > T_PL - .50: q[1] += (.30 * hop(ss(T_PL - .50, T_PL - .13, t) * .5) if t < T_PL - .13 else .30 * (1 - ei((t - T_PL + .13) / .13, 1.5)) + .03 * lin(T_PL - .13, T_PL, t)); q[3] -= .10 * hop((t - T_PL + .45) / .4)
        if t > T_PL: q[1] = PT[1] + .5; q[3] = 2 * pi + .03 * golpe(t, T_PL, 6, 26)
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
PL = [
 (-9, .1, dr(V7(.20, -.44, 4.66, .21, -.80, 0, 48), V7(.23, -.46, 4.46, .24, -.80, 0, 48), 0, T_ZO)),
 (T_ZO, .36, dr(V7(.55, -.30, 4.2, 1.00, 2.42, -12.6, 12.5), V7(.55, -.30, 4.2, 1.02, 2.45, -12.6, 11.2), T_ZO, T_VU, 0)),
 (T_VU, .32, dr(V7(.15, -.50, 4.70, .10, -.72, 0, 50), V7(.02, -.52, 4.55, -.04, -.78, 0, 49), T_VU, T_SA)),
 (T_SA, .75, dr(V7(.05, -.50, 5.0, .05, -.98, 0, 46), V7(.05, -.54, 4.8, .05, -1.0, 0, 46), T_SA + .3, T_IN)),
 (T_IN, .70, dr(V7(.12, -.56, 4.7, .12, -1.0, 0, 46), V7(.14, -.58, 4.45, .14, -.98, 0, 46), T_IN + .2, T_NO)),
 (T_NO, .85, dr(V7(-.14, -.62, 4.35, -.14, -1.02, 0, 46), V7(-.20, -.64, 4.15, -.20, -1.02, 0, 45), T_NO + .3, T_PL - .4)),
 (T_PL - .15, .45, dr(V7(-.20, -.74, 4.25, -.20, -1.0, 0, 47), V7(-.16, -.90, 4.10, -.18, -.86, 0, 49), T_PL, T_CIE + .4)),
 (T_MO, .80, dr(V7(.13, -.44, 5.10, .13, -.88, 0, 48), V7(.13, -.50, 4.90, .13, -.94, 0, 48), T_MO + .3, T_NI)),
 (T_NI, .95, dr(V7(1.05, 3.95, -8.5, .98, 2.52, -12.6, 43), V7(.80, 3.70, -8.9, .98, 2.52, -12.6, 42), T_NI + .5, T_PLA)),
 (T_PLA, .75, dr(V7(-.70, 2.95, -7.5, 1.0, 2.38, -11.8, 45), V7(-.35, 2.85, -7.4, 1.05, 2.38, -11.8, 44), T_PLA + .3, T_LA)),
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
        flare(s, a, MZ, 210 if k % 2 else 150, .09, 8)
        if 0 <= t - a < .06: s.flash = 6; s.fp = [MZ[0], MZ[1] + .3, MZ[2] + .8]
        s.ob += bocanada(t, a, [MZ[0] + .25, MZ[1] - .02, MZ[2]], 2, 300 + k, "nube", .05, .12, .25, .5, .16, (.75, 0, 0))
    n = 13
    for k in range(n):
        a = T_RA + (T_RB - T_RA) * k / (n - 1); x = -1.45 + 3.2 * k / (n - 1); Q = [x, .13 + .08 * H(k, 9), -1.06]
        trazo(s, a - .07, .07, [MZ[0], MZ[1], MZ[2]], Q, 13); chispazo(s, a, Q, 30 + 14 * H(k, 4), .10); flare(s, a - .04, MZ, 46, .08, 4)
        s.ob += salta(t, a, Q, [0, 2.1, 1.0], 5, 310 + k * 7, "nieveT", 1.05, 1.5, FY + .02, 1.0) + salta(t, a, Q, [0, 1.6, 1.3], 2, 311 + k * 7, "astilla", .9, 1.6, FY + .02, 1.0) + bocanada(t, a, Q, 4, 312 + k * 7, "nube", .05, .15, .5, .55, .16, (0, 0, .3))
        if k % 3 == 0: sacude(s, a, 15, 20, .22)
def tiritona(t, f, a): return a * math.sin(t * f) * (.65 + .35 * math.sin(t * 2.7 + f))
def lata2(m=0, s=.86, **k): return dict(k="lataM", s=s, **(dict(m=1) if m else {}), **k)
def soldado(t, s):   # dz: ni tiembla
    ag_ = agacha(t); L, R = CAE, CAE; to = {}; oL = oR = None; le = 0; hd = [0, 0, 0]; sq = 0; tk = 0; fy = FY; x, lg, b = paseo(t, [(T_NO, .06), (T_NO + .62, -.62)], 1.44)
    cara = en(t, [(0, "k_esfuerzo"), (T_YA + .30, "k_chulo"), (T_FUE + .1, "k_serio"), (T_SA, "k_chulo"), (T_IN - .1, "k_orgullo"), (T_NO + .2, "k_chulo"), (T_PL - .3, "k_esfuerzo"), (T_PL + .22, "k_orgullo"), (T_CIE + .02, "k_chulo"), (T_MO + .4, "k_serio"), (T_NOE + .1, "k_chulo"), (T_LA, "k_chulo"), (T_P1 - .24, "k_esfuerzo"), (T_P1 + .45, "k_serio"), (T_P2 - .2, "k_esfuerzo"), (T_P2 + .4, "k_serio"), (C2, "k_malvado"), (T_L - .28, "k_esfuerzo"), (T_L + .4, "k_contento")])
    if t < T_YA + .16:
        u = lin(0, T_YA, t); to = dict(L=tp(t, .98) + [1], R=tp(t, .50) + [1]); le = -4 - 7 * u + 3 * math.sin(t * 40) * u; hd = [-10 * u, 6, -6 * u]; sq = .05 * u; L, R = P(40, 60), P(200, 60, 1)
    elif t < T_NO:
        y = t - T_YA; w = 1 - ss(.16, .74, y); to = dict(R=tp(t, .5) + [1], L=(tp(t, .98) + [w]) if w > 0 else None); L = mz(P(220, -250), P(120, 40), ss(.35, .75, y)); R = P(190, 160, 1)
        le = -12 * hop((y - .02) / .45) + 4 * golpe(t, T_PO, 6, 16); sq = .10 * hop((t - T_PO) / .2) - .05 * hop(y / .35); hd = [0, 0, -8 * hop(y / .6)]
        if visto(t, T_VU - .1, T_SA + .1): z = hop((t - T_VU + .1) / (T_SA - T_VU + .2)) ** .5; sq += .16 * z; hd = [0, 34 * z, 2 * math.sin(t * 9)]; L = mz(P(120, 40), P(60, -480, 1), min(1, z * 1.6))      # se sujeta el gorro mientras barren el borde
        if visto(t, T_NOS, T_IN): le += 2.5 * ss(T_TU, T_TU + .2, t); hd = [6, 2, 3 + 2 * math.sin(t * 2.1)]
        if t > T_IN: tk = habla(t, T_EL, ult(2)); le = -2 * ss(T_IN, T_IN + .3, t); hd = [2, -4 * ss(T_EL, T_EL + .2, t), 5 * math.sin((t - T_IN) * 2.6)]; L = mz(P(120, 40), P(190, -60, 1), hop((t - T_EL + .1) / 1.1))
    elif t < T_AL0 - .05: to = dict(R=mix(tp(t, .5), tp(t, 1.12), ss(T_NO + .5, T_AL0 - .1, t)) + [1]); z = hop((t - T_NO - .30) / .60); L = mz(P(110, 60, 1), P(-140, 250, 1), z); w = ss(T_AL0 - .52, T_AL0 - .05, t); to["L"] = [-.29, -1.92, .34, w]; R = P(150, 100, 1); oL = dict(k="rolloA", s=1.35) if t > T_NO + .60 else None; hd = [0, 8 * hop((t - T_NO - .5) / .5), 4]
    elif t < T_AL1 + .12:      # forra: la mano da vueltas y sube
        u = ss(T_AL0, T_AL1, t); an = 2 * pi * (t - T_AL0) * keys([(T_AL0, 1.6), (T_AL1, 2.7)], t); yy = -1.92 + .72 * u; to = dict(L=[-.39 + .10 * math.cos(an) * .8, yy + .055 * math.sin(an), .34, 1], R=tp(t, 1.12) + [1]); L, R = P(-120, 200, 1), P(150, 60, 1); oL = dict(k="rolloA", s=1.35); le = 6 - 5 * u + 1.2 * math.sin(an); hd = [14 - 6 * u, 26 - 30 * u, 7 - 4 * u + 1.5 * math.sin(an)]; sq = .07 * (1 - u)
    elif t < T_MO + .2:
        uu = ss(T_AL1 + .12, T_AL1 + .46, t); u = 1 - ss(T_PL + .18, T_PL + .56, t); oL = dict(k="rolloA", s=1.35) if t < T_AL1 + .16 else None; to = dict(L=mix([-.33, -1.20, .34], tp(t, .52), uu) + [u], R=tp(t, 1.12 - .14 * uu) + [1]); ci = ss(T_CIE - .05, T_CIE + .25, t) * (1 - ss(T_MO - .22, T_MO + .16, t)); L = mz(mz(P(-60, 160, 1), P(150, 60, 1), ss(T_PL + .1, T_PL + .4, t)), P(150 + 22 * math.sin(t * 8), -430 - 18 * math.sin(t * 8), 1), ci); R = P(150, 80, 1); q = lin(T_PL - .48, T_PL - .1, t) * (t < T_PL)
        le = -7 * q + 6 * golpe(t, T_PL, 5, 15); sq = -.07 * q + .16 * math.exp(-max(0, t - T_PL) * 8) * (t >= T_PL); z = ss(T_CIE, T_CIE + .3, t); hd = [2 * z, -16 * q - 20 * z + 3 * math.sin(t * 3) * z, 4 * z]
    elif t < T_LA + .3:      # el mote: sigue a lo suyo, sacándole brillo al tubo
        a = (t - T_MO) * 7.5; w = 1 - .75 * ss(T_NOE, T_NOE + .3, t); w0 = ss(T_MO + .2, T_MO + .66, t); w *= w0; to = dict(R=tp(t, .88 + .10 * (1 - w0) + .10 * w * math.sin(a), .15) + [1], L=tp(t, .52) + [w0]); L, R = mz(P(150, 60, 1), P(-60, 160, 1), w0), P(150, 80, 1); le = 3 + 1.2 * w * math.sin(a); hd = [6, 6 * w + 3 * math.sin(a) * w, 3 + 4 * ss(T_NOE, T_NOE + .3, t)]
    else:
        T3 = t >= C2; to = {}; L = P(120, 40); ore = ag_
        LOAD = [(T_LA + .3, T_DRO, 0), (T_L2, T_DR2, 0)] if not T3 else [(T_ME + .1, T_DR3, 1)]
        for a, d, m in LOAD:
            if a <= t < d + .46:
                u = ss(d - .52, d - .08, t); ve = [-.40, -1.40, .62] if not m else [-.22, -1.30, .60]; ar = [BOCA[0] - .01, BOCA[1] + .22, .24]; sa = ss(a, a + .26, t); p = mix(mix([x + .30, -1.95, .45], ve, sa), ar, u); p[1] += .12 * hop(u); p[1] += .22 * ss(d + .02, d + .2, t)
                to["R"] = p + [min(1, sa * 1.5) * (1 - ss(d + .06, d + .45, t))]; R = P(140, 240, 1) if m else P(110, 80, 1); oR = lata2(m, .86, r=round(6 * math.sin(t * 5) * (1 - u), 1), **(dict(mk=1) if m else {})) if sa > .15 and t < d else None; fi = 1 - ss(d + .04, d + .44, t); hd = [8 * sa * fi, (6 - 4 * u) * fi, 5 * sa * fi]; le = 4 * u * fi
                if m:      # la cerilla: raspa, prende y la arrima a la mecha
                    z = ss(T_ENCI - .36, T_ENCI - .02, t); f = ss(T_ENCI + .14, T_ENCI + .46, t); to["L"] = mix(mix([-.98, -1.45, .60], [-.29, -.98, .66], z), [-.92, -1.32, .55], f) + [1 - ss(T_DR3 - .10, T_DR3 + .28, t)]; L = P(-60, -20, 1); oL = dict(k="cerillaM", s=.80, r=24) if T_ENCI - .40 < t < T_ENCI + .24 else None
                    if t >= T_ENCI and oR: s.fx.append(dict(t="chispa99", who="dz", k="lataM", r=round(15 + 4 * math.sin(t * 40), 1)))
                    hd = [6 * fi, 16 * z * (1 - u), 6 * fi]
        if ore > 0: L, R = mz(L, P(40, -470, 1), ore), mz(R, P(40, -470, 1), ore); sq = .24 * ore; hd = [0, 26 * ore, 0]; le = -5 * ore; to = {k: v[:3] + [(v[3] if len(v) > 3 else 1) * (1 - ss(0, .7, ore))] for k, v in to.items() if ore < .7}
        elif not to: L, R = P(120, 40), P(140, 240, 1) if T3 else P(110, 80, 1)
        if visto(t, T_P1 + .45, T_L2 + .1): hd = [8, -10, 4 * math.sin(t * 3)]
        if t > T_L + .4: hd = [6, -26, 4]; to["R"] = tp(t, 1.0) + [ss(T_L + .4, T_L + .7, t)]
    if t < C1 or C2 <= t < T_BUM + .1: s.ch.append(PJ("dz", [x, fy, .42 if t < T_NO else mix(.42, .28, ss(T_NO, T_NO + .6, t))], cara, L, R, toca=to, lean=le + 1.5 * b, head=hd, squash=sq, oL=oL, oR=oR, talk=tk, **lg))
def sargento(t, s):   # gt: el que más frío tiene
    if t < T_SA - .1 or t > T_NO + 1.0: return
    x, lg, b = paseo(t, [(T_SA - .1, -2.25), (T_SA + .72, -.66), (T_NO - .05, -.66), (T_NO + .85, -2.4)], 1.18, 1.0); sal = hop((t - T_PAT + .24) / .24); f = [x, FY + .13 * sal, .56]; tk = habla(t, T_NOS, ult(1)); q = max(0, min(1, (t - T_NOS) / .15)); d = ss(T_TU, T_TU + .16, t) * (1 - ss(T_IN + .3, T_IN + .6, t)); tr = 1 - .5 * d
    abr = P(-150, 70 + 6 * math.sin(t * 41), 1), P(-150, 90 + 6 * math.sin(t * 43 + 1), 1); hy = golpe(t, T_HIE, 5, 17)
    R = mz(abr[1], P(400, -30 - 40 * abs(math.sin((t - T_TU) * 8)), 1), d); L = mz(abr[0], P(150, -80, 1), d); fu = ss(T_NO - .1, T_NO + .15, t); L, R = mz(L, P(190, -330), fu), mz(R, P(190, -330), fu)
    s.ch.append(PJ("gt", f, en(t, [(0, "k_triste"), (T_HIE, "k_dolor"), (T_HIE + .36, "k_rabia"), (T_IN + .1, "k_sorpresa"), (T_LUE + .3, "k_rabia")]), L, R, lean=3 * d + 2 * b + tiritona(t, 37, 1.1 * tr), head=[4 * d, 22 * max(0, hy) + 5 * tk, 3 * d - 5 * fu], squash=.10 * max(0, hy) + .02 * math.sin(t * 52) * tr - .05 * sal + .13 * math.exp(-max(0, t - T_PAT) * 9) * (t >= T_PAT), rot=tiritona(t, 47, .55 * tr), talk=tk, **lg))
    vaho(s, boca_de("gt", f), 3, .62 if tk else .95, .45 if tk else .4, .12, .75)
    s.fx.append(dict(t="temblor", p=[x, f[1] + .98, f[2]], r=150)) if visto(t, T_SA + .7, T_TU) or visto(t, T_IN + .2, T_NO) else None
    polvo(s, t, T_PAT, [x, FY, .7], 14, .10, 392, .9); sacude(s, T_PAT, 5, 13, .3)      # da un salto de rabia (y de frío) y se le cae la nieve del casco
    s.ob += salta(t, T_PAT, [x, FY + 1.72, .75], [0, 1.0, .5], 12, 393, "nieveT", 1.1, 1.7, FY + .02, 1.3, 4.9, 1)
    for j in range(2): s.ob += salta(t, T_NO + .1 + j * .3, [x, FY + .05, .6], [0, 1.0, .5], 4, 390 + j, "nieveT", .7, 1.0, FY + .02, .6)
def carambano(t, s):   # se raja con las balas y le cae al sargento en el casco
    q = [-.58, -.01, -.86]; T_CR = T_RA + .36
    if t < T_CR: s.pos["caramX"] = q; return
    if t < T_HIE - .34: s.pos["caramX"] = [q[0], q[1] - .03 * ss(T_CR, T_CR + .1, t), q[2]]; s.rot["caramX"] = [0, 0, round(.16 * math.exp(-(t - T_CR) * 1.4) * math.sin((t - T_CR) * 12) + .10, 3)]; chispazo(s, T_CR, [q[0], -.12, q[2] + .08], 30); s.ob += salta(t, T_CR, [q[0], -.1, q[2] + .1], [0, .8, .8], 7, 401, "hieloT", 1.0, 1.4, FY + .02, 1.1); return
    f = [-.64, FY + 1.78, .72]
    if t < T_HIE: u = lin(T_HIE - .34, T_HIE, t); s.pos["caramX"] = [mix(q[0], f[0], u), mix(-.04, f[1] + .42, u * u), mix(q[2], f[2], u)]; s.rot["caramX"] = [0, 0, round(.10 * (1 - u), 3)]; return
    s.pos["caramX"] = FUERA; chispazo(s, T_HIE, [f[0], f[1], f[2] + .1], 34); s.ob += salta(t, T_HIE, [f[0], f[1] + .06, f[2]], [0, 2.3, .5], 17, 402, "hieloT", 1.25, 2.6, FY + .02, 1.5, 4.9, 1); sacude(s, T_HIE, 7, 12, .3)
def flaco(t, s):   # ta: tiritonas grandes, a sacudidas
    if t < T_SA + .9:
        x, lg, b = paseo(t, [(T_SA - .35, -.84), (T_SA + .40, -2.3)], 1.28, 1.0); a = hop((t - T_YA - .05) / .5); z = ss(T_VU - .02, T_VU + .14, t); k = .5 + .5 * math.sin(t * 5.2); f = [x, FY, -.50]
        ab = P(-120, 120 + 14 * k, 1), P(-120, 150 - 14 * k, 1); L, R = mz(ab[0], P(170, -300), a), mz(ab[1], P(170, -300), a); L, R = mz(L, P(60, -470, 1), z), mz(R, P(60, -470, 1), z)
        s.ch.append(PJ("ta", f, en(t, [(0, "k_triste"), (T_YA + .02, "k_sorpresa"), (T_TOS + .5, "k_triste"), (T_VU - .02, "k_miedo")]), L, R, lean=2 + 1.5 * b + tiritona(t, 24, 2.0 * (1 - z * .4)), head=[0, 30 * z, tiritona(t, 21, 3)], squash=.26 * z - .05 * a, rot=tiritona(t, 29, .7), **lg)); vaho(s, boca_de("ta", f), 1, 1.0, .5, .11, .75)
        return
    if T_MO - .1 <= t < C1 or t >= C2 and t < T_BUM:      # detrás de la estufa, calentándose con lo que queda
        x, lg, b = paseo(t, [(T_MO, 2.7), (T_MO + .72, TAX)], 1.42, 1.0); f = [x, FY, -.80]; p = t - T_PLO; k = math.sin(t * 13); fr = math.sin(t * 15); w = ss(T_MO + .6, T_MO + .9, t)
        man = lambda q: [EST[0] + q * (.15 + .03 * fr), FY + 1.13 + .04 * math.sin(t * 9 + q), -.42]
        if t < T_LA:
            sus = math.exp(-max(0, p) * 3) * lin(0, .13, p); re = (p < 0) * ss(T_MO + .5, T_MO + .7, t); sen = hop((t - T_MO - .95) / .8)
            s.ch.append(PJ("ta", f, en(t, [(0, "k_contento"), (T_MO + .5, "k_carcajada"), (T_PLO, "k_dolor"), (T_PLO + .45, "k_triste")]), mz(P(60, 60, 1), P(210, -120, 1), sen), P(60, 60, 1), toca=dict(L=man(-1) + [w * (1 - sen) * (1 - sus)], R=man(1) + [w * (1 - sus)]), lean=(-4 + 4 * math.sin(t * 6.5)) * re + 6 * sus + 1.5 * b + tiritona(t, 24, 1.0), head=[0, (-14 + 9 * k) * re + 34 * sus, 5 * math.sin(t * 6.5) * re], squash=.05 * k * re + .16 * sus, **lg)); vaho(s, boca_de("ta", f), 1, .5 if re else 1, .5, .11, .75)
        else:
            z = max(agacha(t), 0); m = ss(T_L + .2, T_L + .5, t)
            s.ch.append(PJ("ta", f, en(t, [(0, "k_triste"), (T_P1 - .2, "k_miedo"), (T_P1 + .5, "k_sorpresa"), (T_COR + .2, "k_triste"), (T_P2, "k_sorpresa"), (C2, "k_preocupado"), (T_L, "k_sorpresa")]), mz(P(60, 60, 1), P(40, -480, 1), z), mz(P(60, 60, 1), P(40, -480, 1), z), toca=dict(L=man(-1) + [1 - ss(0, .9, z)], R=man(1) + [1 - ss(0, .9, z)]), lean=tiritona(t, 24, 1.8), rot=tiritona(t, 29, .5), head=[0, 6 + 20 * z - 28 * m, 3 * math.sin(t * 2.2)], squash=.16 * z)); vaho(s, boca_de("ta", f), 1, 1.0, .5, .11, .75)
    if visto(t, T_PLO - .45, T_LA + .9):      # de tanto reírse, se le viene la nieve del borde encima
        a = T_PLO - .24; y0, y1 = .16, FY + 1.86
        if t < T_PLO: u = lin(a, T_PLO, t); s.ob.append(dict(k="nieveG", p=r3([TAX, y0 + (y1 - y0) * u * u, mix(-.98, -.66, u)]), r=[0, 0, round(u, 2)], s=1.6))
        else: s.ob += salta(t, T_PLO, [TAX, y1, -.55], [0, 1.4, .7], 18, 420, "nieveT", 1.4, 2.4, FY + .02, 1.6, 4.9, 1) + bocanada(t, T_PLO + .34, [COL[0], COL[1] + .1, COL[2]], 9, 424, "nube", .06, .13, .6, 1.0, .2)
        polvo(s, t, T_PLO, [TAX, y1, -.5], 14, .10, 421)
def bajito(t, s):   # tb: salta para no helarse, castañetea
    if t < T_MO - .1: return
    if not (t < C1 or C2 <= t < T_BUM): return
    x, lg, b = paseo(t, [(T_MO, 2.5), (T_MO + .80, .42), (T_NI + .4, .42), (T_LA + .1, .44)], 1.42, 1.0); tk = habla(t, T_DES, ult(4)); f = [x, FY, .30]
    if t < T_LA:      # se asoma a la boca del tubo, a ver si hay alguien; y señala al cielo
        a1 = ss(T_DES - .05, T_DES + .25, t) * (1 - ss(T_ESP - .30, T_ESP + .22, t)); no = ss(T_ESP - .15, T_ESP + .30, t) * (1 - ss(T_NOE + .5, T_NOE + .8, t)); ri = ss(T_NOE + .2, T_NOE + .4, t) * (t < T_PLO + .1); m = math.sin(t * 13)
        s.ch.append(PJ("tb", f, en(t, [(0, "k_malvado"), (T_NOE + .25, "k_carcajada"), (T_PLO + .1, "k_sorpresa"), (T_PLO + .7, "k_malvado")]), mz(P(-40, 120, 1), P(150, -330 - 40 * math.sin((t - T_ESP) * 9), 1), no), mz(P(-90, 170, 1), P(120, 60), a1), lean=-9 * a1 + 4 * no + 2 * b - 5 * ri + 2 * m * ri, head=[-16 * a1, 22 * a1 - 8 * no + 8 * m * ri, -7 * a1 + 5 * no + 2 * math.sin(t * 5)], squash=.08 * a1 + .05 * m * ri, rot=tiritona(t, 39, .4), talk=tk, **lg))
    else:      # el espejito: mira por encima sin asomarse
        z = agacha(t); e = ss(T_LA + .25, T_LA + .75, t); giro = 5 * math.sin(t * 1.7); ng = visto(t, T_COR + .1, T_DR2 + .1)
        s.ch.append(PJ("tb", f, en(t, [(0, "k_preocupado"), (T_P1 - .2, "k_miedo"), (T_P1 + .45, "k_sorpresa"), (T_COR + .12, "k_triste"), (T_P2, "k_sorpresa"), (C2, "k_preocupado"), (T_L + .05, "k_sorpresa")]), mz(P(60, 80, 1), P(60, -470, 1), z), P(-20, 20, 1), toca=dict(R=[f[0] + (.30 if t < C1 else .25) + .02 * math.sin(t * 2.3), FY + mix(.50, .98, e) - .12 * z, .48, 1]), oR=dict(k="espejoP", s=1.3, r=round(giro * .5 - 13 * ss(T_P1 + .05, T_P1 + .35, t) * (t < C1), 2), l=790), lean=tiritona(t, 33, 1.0), rot=tiritona(t, 39, .5), head=[0, -10 + 20 * z, (9 * math.sin((t - T_COR) * 11) if ng else 3 * math.sin(t * 2))], squash=.14 * z))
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
        flare(s, a, [BOCA[0], BOCA[1] + .08, BOCA[2] + .1], 150 * k, .16, 7); s.ob += bocanada(t, a, [BOCA[0], BOCA[1] + .05, BOCA[2]], int(15 * k), 500 + i * 9, "nube", .09, .20, .95 * k, 1.0, .30, (0, .25, .05)); polvo(s, t, a, [PT[0], FY + .06, PT[2] + .2], 18, .13, 505 + i, 1.2 * k); sacude(s, a, 14 * k, 26 * k, .45)
        s.ob += salta(t, a, [BOCA[0], BOCA[1], BOCA[2]], [0, 3.4, .3], 6, 508 + i, "chispa3", .16, 1.6, FY, .45) + [q for x in (-1.6, -.5, .6, 1.5) for q in salta(t, a + .03, [x, .06, -.95], [0, .6, .5], 3, int(520 + x * 10 + i), "nieveT", .9, .8, FY + .02, 1.1)]
        if 0 <= t - a < .08: s.flash = 3.2; s.fp = [BOCA[0], BOCA[1] + .4, BOCA[2] + .8]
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
    p, r = tubo(t); s.pos["tubo"] = r3(p); s.rot["tubo"] = [0, 0, round(r, 4)]; s.alam = round(ss(T_AL0, T_AL1, t) * .55 + .45 * lin(T_AL0, T_AL1, t), 4)
    if t >= T_PL: s.pos["base"] = [PT[0], FY, PT[2]]
    if T_AL0 - .12 <= t < T_AL1 + .06: s.fx.append(dict(t="alambre99", u=max(.001, s.alam), tubo=r3(p), who="dz", near=[-.37, -1.92 + .72 * ss(T_AL0, T_AL1, t), .34], th=round(pi * .86, 3), flojo=round(.6 + .4 * math.sin(t * 9), 2)))
    polvo(s, t, T_PL, [PT[0], FY, PT[2] + .2], 22, .17, 280, 1.4); s.ob += salta(t, T_PL, [PT[0], FY + .1, PT[2] + .2], [0, 2.2, .7], 14, 281, "nieveT", 1.1, 2.2, FY + .02, 1.2) + salta(t, T_PL, [PT[0], FY + .1, PT[2] + .2], [0, 1.6, .6], 6, 282, "astilla", .9, 1.8, FY + .02, 1.1); sacude(s, T_PL, 10, 30, .4)
    soldado(t, s); sargento(t, s); flaco(t, s); bajito(t, s)
    if t < C1: estufa(t, s)
    if t < T_SA + 1.6: rafaga(t, s)
    if t < T_NO + .4: carambano(t, s)
    else: s.pos["caramX"] = FUERA
    pofs(t, s)
    s.vela = [EST[0] - .02, FY + .47, .75]; s.velaI = round(.55 * min(1.3, getattr(s, "brasa", .5) or .5), 3)
# ================= el nido =================
def bala_rebota(t, s, a, an, y0, k):   # viene de nuestro lado, pega en la plancha con chispa y sale despedida
    Q = [NX + 1.57 * math.cos(an), LY + y0, NZ + 1.57 * math.sin(an)]; A = [Q[0] - .9 + .8 * H(k, 3), LY - 1.0, -9.1]; trazo(s, a - .09, .09, A, Q, 22); chispazo(s, a, Q, 62, .14); flare(s, a, Q, 90, .16, 6)
    y = t - a
    if 0 <= y < .75:
        v = [(3.0 + 1.5 * H(k, 5)) * (1 if math.cos(an) > 0 else -1), 3.0 + 1.6 * H(k, 6), .7]; p = [Q[0] + v[0] * y, Q[1] + v[1] * y - 3.2 * y * y, Q[2] + v[2] * y]; s.ob.append(dict(k="bala3", p=r3(p), r=[round(y * 17, 2), 0, round(y * 23, 2)], s=1.5)); s.fx.append(dict(t="traza96", p0=r3([Q[i] + (p[i] - Q[i]) * .55 for i in range(3)]), p1=r3(p), w=9, a=round(.7 * (1 - y / .75), 2)))
    s.ob += salta(t, a, Q, [v0 * 1.2 for v0 in (math.cos(an), 1.4, .5)], 7, 700 + k * 5, "chispa3", .085, 3.0, LY - 1, .42); s.pl = getattr(s, "pl", 0) + golpe(t, a, 9, 40)
def nido(t, s):
    if C1 <= t < C2 or t >= T_BUM + .06: return
    if t > T_PL and t < T_MO + .3: pass
    f = list(AG); g = list(YD); s.pl = 0; k1 = .5 + .5 * math.sin(t * 1.9)
    if t < T_NO:      # al gancho: agarrado a la ametralladora, dispara
        fi = visto(t, T_FUE, T_RB + .05); j = (math.sin(t * 74) * fi); s.offs["ametra"] = [0, round(.015 * j, 4), round(-.03 * max(0, j), 4)]
        s.ch.append(PJ("ag", f, "k_malvado", P(-40, 60, 1), P(200, 60, 1), toca=dict(L=[NX - .20, LY + .74, NZ - .02, 1], R=[NX - .02, LY + .74, NZ + .02, 1]), corte=LY + .58, lean=6 + 1.6 * j, head=[8 + 2 * j, 6 + 3 * j, 4], fijo=None)); s.ch.append(PJ("yd", g, en(t, [(0, "k_contento"), (T_FUE, "k_carcajada")]), P(60, 150), P(60, 150), lean=2 * math.sin(t * 6), squash=.04 * math.sin(t * 9) * fi)); return
    taza = dict(k="tazaM", s=1.0); hd = [0, 0, 2 * math.sin(t * 1.6)]; le = -2 + 1.2 * math.sin(t * 1.4); tk = 0; oL = oR = None; L, R = P(20, 180), P(20, 180); to = {}; cara = "k_contento"; yL, yR, yc, yh, yl, ytk = P(60, 150), P(60, 150), "k_contento", [0, 0, 3 * math.sin(t * 2.1)], 0, 0; ys = 0
    ms = [SX + .33, LY + 1.02, SZ + .25]; bo = [SX + .16, AG[1] + 1.36, SZ + .30]
    if t < T_LA + .5:      # el día más fácil: se estira, bebe, se arropa y brinda con las balas
        e = hop((t - T_NI - .55) / 1.0) if t < T_NI + 1.55 else 0; b1 = hop((t - T_SOR - .95) / 1.1); br = ss(T_BAL[0] - .2, T_BAL[0], t) * (1 - ss(T_LA, T_LA + .45, t)); ta_ = hop((t - T_MAN0) / 1.1)
        z0 = ss(T_NO, T_NO + .6, t); oR = taza if z0 > .9 else None; to = dict(R=mix([NX - .02, LY + .74, NZ + .02], mix(mix(ms, bo, b1), [SX + .44, LY + 1.42, SZ + .25], br), z0) + [1], L=[NX - .20, LY + .74, NZ - .02, 1 - z0]); R = P(60, 60, 1); L = mz(mz(P(20, 180), P(170, -420), e), P(-40, 130 + 26 * math.sin((t - T_MAN0) * 16), 1), ta_); le += -6 * e; hd = [0, -16 * e - 10 * b1, 2 * math.sin(t * 1.6) + 6 * br]; cara = en(t, [(0, "k_contento"), (T_NI + .6, "k_dolor"), (T_NI + 1.45, "k_contento"), (T_MAN0, "k_orgullo"), (T_BAL[1], "k_malvado")])
        r_ = t > T_BAL[0]; yL = P(150 + 40 * math.sin(t * 9), -60, 1) if r_ else mz(P(60, 150), P(150, -20 + 30 * math.sin(t * 13), 1), ta_); yR = P(60, 150); yc = en(t, [(0, "k_contento"), (T_MAN0, "k_orgullo"), (T_BAL[0], "k_carcajada")]); yl = -5 * r_ + 3 * math.sin(t * 7) * r_ - 7 * ta_; g[0] -= .10 * ta_
        for k, (a, an, y0) in enumerate(zip(T_BAL, (1.95, 1.35, 2.25, 1.65), (.40, .62, .72, .34))): bala_rebota(t, s, a, an, y0, k)
        s.fx.append(dict(t="vapor92", b=[[round(ms[0] + .03 * math.sin(t * 3 + j), 3), round(ms[1] + .30 + .30 * ph, 3), round(ms[2] + .1, 3), round(.05 + .08 * ph, 3), round(.5 * hop(ph) * (1 - br), 3)] for j in range(3) for ph in [(t * .8 + j / 3) % 1]]))
        lagr = [(SX + .30) if t < T_MAN0 else SX]
    elif t < C1:      # caen latas con tierra: saluda
        w = ss(T_SAL, T_SAL + .22, t); y = t - T_LAR; su = math.exp(-max(0, y) * 2.4) * (y >= 0); oR = taza; to = dict(R=[ms[0], ms[1] + .05 * math.sin(t * 6) * w, ms[2], 1]); R = P(60, 60, 1); L = mz(mz(P(20, 180), P(150, -200, 1), su), P(290 + 110 * math.sin((t - T_SAL) * 11), -450 - 30 * math.cos((t - T_SAL) * 11), 1), w); tk = habla(t, T_YA8, ult(7)); cara = en(t, [(0, "k_contento"), (T_LAR, "k_sorpresa"), (T_SAL - .05, "k_carcajada")]); hd = [-6 * su, -14 * su + 6 * tk, -7 * su + 5 * math.sin(t * 6) * w]; le += -7 * su + 2.5 * math.sin((t - T_SAL) * 5.5) * w
        yc = en(t, [(0, "k_contento"), (T_LAR + .06, "k_sorpresa"), (T_SAL + .1, "k_carcajada")]); yL = mz(P(60, 150), P(170, -260), su); yR = mz(P(60, 150), P(-90, 190 + 20 * math.sin(t * 15), 1), w); yh = [0, (-10 + 8 * math.sin(t * 15)) * w - 14 * su, 5 * math.sin(t * 7) * w]; yl = -8 * w * (.5 + .5 * math.sin(t * 7)); ys = .05 * math.sin(t * 15) * w
        for k in range(2): s.ob += salta(t, T_LAR + .12 + .1 * k, [C2P[0] + .4, C2P[1] + .4, C2P[2] + .5], [1.35, 2.6, .5], 5, 660 + k, "tierraT", 1.5, 1.2, LY + .72, 2.6, 4.9, 1)
    elif t < T_MAN: 
        if t < T_ARR + .3: bala_rebota(t, s, T_BP, 1.55, .5, 9); bala_rebota(t, s, C2 + .42, 2.05, .66, 11)
        b1 = hop((t - T_ARR - .2) / 1.0); L = P(-20 + 14 * math.sin(t * 3), 170 + 10 * math.sin(t * 4), 1); R = P(20, 180); hd = [0, -8 * hop((t - T_AP1) / .9), 3 * math.sin(t * 1.6)]
        if t < T_L + .25: oR = taza; to = dict(R=mix(ms, bo, min(1, b1)) + [1]); R = P(60, 60, 1); yL = mz(P(60, 150), P(120, -300), hop((t - C2 - .9) / 1.2)); yR = mz(P(60, 150), P(120, -300), hop((t - C2 - .9) / 1.2)); yc = "k_orgullo"
    else:      # le cae: la coge, lee, y ya es tarde
        y = t - T_MAN; gi = golpe(t, T_MAN, 7, 24); c = ss(T_COG - .24, T_COG, t); le_ = ss(T_COG, T_COG + .30, t); h = [SX, mix(LY + .80, LY + 1.07, le_), SZ + .34]; tk = habla(t, T_LEE, ult(11)); no = ss(T_NOP, T_NOP + .15, t); po = ss(T_POL, T_POL + .10, t)
        to = dict(L=[h[0] - .16, h[1], h[2], c], R=[h[0] + .16, h[1], h[2], c]); L, R = mz(P(20, 180), P(120, -120), hop(y / .3)), mz(P(20, 180), P(120, -120), hop(y / .3)); cara = en(t, [(0, "k_sorpresa"), (T_COG + .1, "k_preocupado"), (T_POL, "k_miedo")])
        if t >= T_COG: oL = dict(k="lataM", s=1.12, m=1, mk=round(mk(t), 2), r=0, gx=186, gy=0); s.fx.append(dict(t="chispa99", who="ag", k="lataM", r=round(17 + 5 * math.sin(t * 47), 1)))
        hd = [6 * le_ - 4 * no, 10 * le_ - 10 * tk - 24 * po, 3 * le_ - 6 * no]; le = -4 * hop(y / .4) + 3 * le_ - 6 * po; yc = en(t, [(0, "k_sorpresa"), (T_COG + .2, "k_preocupado"), (T_NOP + .12, "k_miedo")]); yh = [-14 * le_ * (1 - no), 6 * le_, -10 * le_ * (1 - no)]; yl = -9 * le_ * (1 - no) + 10 * no; yL = mz(P(60, 150), P(160, -330), no); yR = mz(P(60, 150), P(160, -330), no); g[0] += .10 * no; f[1] += .02 * po * math.sin(t * 60)
        s.offs["manta"] = [0, round(.05 * gi, 4), 0]; s.sc["manta"] = [1, round(1 - .10 * gi, 4), 1]
    vaho(s, [AG[0] + .02, AG[1] + CAB["ag"] - .12, AG[2]], 11, 1.5, .28, .09, .8, 1 if t > T_NI + .3 else 0)
    zb = mix(.30, 1.3, ss(3.4, 5.0, camara(t)[0][1])); s.ch.append(PJ("ag", f, cara, L, R, toca=to, corte=LY + .58, lean=le, head=hd, oL=oL, oR=oR, talk=tk, zBias=round(zb, 3), noCast=True if zb > .6 else None)); s.ch.append(PJ("yd", g, yc, yL, yR, lean=yl, head=yh, squash=ys, zBias=.36))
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
        lg, b = anda(-dd * 1.0, 1.35 * k, H_ * 1.25) if k > 0 else ({}, 0); lg = dict(legIK=lg) if lg else {}; jj = .16 * abs(m) * pal; p = [p[0], p[1] + jj, p[2]]
        L = mz(P(40, 330 + 60 * m), P(190, -390 + 50 * m), k); R = mz(P(40, 330 - 60 * m), P(190, -390 - 50 * m), k); le = -10 * k + 3 * b; rot = 0; he = [0, -8 + 6 * m, -4 * k]; sq = .22 * math.exp(-(t - d) * 7) - .05 * jj
    s.ch.append(PJ(who, p, en(t, [(0, "k_miedo"), (d, "k_dolor"), (T_COR2 + .1, "k_miedo")]), L, R, rot=rot if aire else None, lean=le, head=he, squash=sq, tint=FUEGO, luzF=[-.8 if who == "yq" else .7, .55], noCast=True if aire else None, air=round(max(0, p[1] - G_(p[0], p[2])), 3) if aire else None, **lg))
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
SITIO = dict(gt=([-1.1, -2.0], [.22, -6.35], .55, 1.15), dz=([2.3, -2.0], [1.66, -6.65], .45, 1.15), ta=([2.9, -2.1], [.96, -7.95], .62, 1.35), tb=([-1.7, -2.1], [-.44, -7.35], .70, 1.25))
def cruza(t, s):
    if t < T_CRU: return
    for w, (A, B, a, d) in SITIO.items():
        t0 = T_CRU + a; u = lin(t0, t0 + d, t); e = u if u < .8 else u - .5 * (u - .8) ** 2 / .2; e /= .9; L_ = math.dist(A, B); dd = L_ * e; x, z = mix(A, B, e); y = G_(x, z); y = mix(max(y, .06), y, ss(-3, -4, z)); q = t - t0 - d; H_ = HH[w]
        gi = lin(.0, .24, q); nu = gi < .5; sx = abs(1 - 2 * gi) if 0 < gi < 1 else 1; sx = max(.10, sx); an = u < 1 and u > 0; lg, b = anda(dd, 1.15 * (1 - ss(.9, 1, u)), H_ * 1.25) if an else ({}, 0); m = math.sin(t * 6 + len(w) * 3 + ord(w[0])); fr = math.sin(t * 13 + ord(w[1])) * (.5 + .5 * math.sin(t * 1.7 + ord(w[0])))
        izq = B[0] < HX; cal = ss(.20, .55, q); mano = [HX + (-.34 if izq else .34), HG + (.78 if w in ("dz", "ta") else .60), HZ + .12]
        pr, le_ = (P(190, -260 + 60 * m), P(190, -260 - 60 * m)) if q < 0 else (P(60, 200, 1), P(60, 200, 1)); L, R = pr, le_; to = {}; face = "k_contento"; tk = 0; hd = [0, 0, 3 * m * .5]; le = 3 * b if an else 0; oR = oL = None; des = 0; ta_ = None
        if q > 0:
            k = 1 if izq else -1; ce, le2 = ("R", "L") if izq else ("L", "R"); L, R = mz(L, P(60, 0, 1), cal), mz(R, P(60, 0, 1), cal); le = k * 5 * cal + 1.0 * math.sin(t * 2.2 + ord(w[0])); hd = [k * 5, 4 * cal, k * 3 + 2 * m]
            gy = G_(*B) + (.86 if w in ("gt", "dz") else 1.02); q1, q2 = (-.30, -.02) if w == "ta" else (k * .56, k * .40)
            m1 = [x + q1 + .03 * fr, gy + .04 * math.sin(t * 9 + ord(w[0])), z + (-.25 if z > HZ else .25), round(cal, 3)]; m2 = [x + q2 - .03 * fr, gy + .09 + .04 * math.sin(t * 8 + ord(w[1])), z + (-.25 if z > HZ else .25), round(cal, 3)]
            to = {ce: m1, le2: m2}
            if w == "gt":
                des = ss(T_FI + .2, T_LAT, t); tk = habla(t, T_NOT, T_FIN); vu = ss(T_NOT - .15, T_NOT + .15, t); fi = ss(T_LAT + .5, T_LAT + .8, t); face = en(t, [(0, "k_contento"), (T_FI + .1, "k_orgullo"), (T_NOT - .2, "k_chulo"), (T_FIN + .3, "k_contento")]); hd = [8 * vu, 5 - 10 * hop((t - T_FI - .1) / .9) + 4 * tk - 8 * fi, 6 * vu + 3 * math.sin(t * 3) * vu]; le = 4 + 3 * vu
                s.ob += [dict(k="hieloT", p=r3([x + dx, y + 1.28 - 4.9 * yy * yy, z + .30]), r=[0, 0, 0], s=.42) for j, dx in ((0, -.10), (1, .12), (2, -.08), (3, .10), (4, .0)) for yy in [t - T_FI - .35 - .42 * j] if 0 <= yy < .48]
            if w == "dz":
                sa = ss(T_LAT, T_LAT + .30, t); face = en(t, [(0, "k_orgullo"), (T_LAT - .05, "k_chulo"), (T_LAT + .45, "k_guino")]); hd = [-5, 3 - 4 * sa, -4 - 5 * sa]
                if t > T_LAT - .55: ba = ss(T_LAT - .55, T_LAT - .14, t); oL = lata2(0, round(.92 * lin(T_LAT - .20, T_LAT - .06, t), 3), r=round(8 * math.sin(t * 6) * (1 - sa), 1)) if t > T_LAT - .19 else None; u = back(lin(T_LAT - .12, T_LAT + .46, t), 1.0); to["L"] = mix(mix(to["L"][:3], [x - .20, gy - .24, z + .2], ba), [x - .47, gy + .20 + .02 * math.sin(t * 9), z + .25], u) + [1]
        s.ch.append(PJ(w, [x, y, z], face, L, R, toca=to, lean=le, head=hd, talk=tk, deshielo=des if w == "gt" else None, nuca=1 if nu else None, sx=sx if sx < 1 else None, squash=.14 * hop((q + .02) / .2) - .10 * hop((q - .1) / .22), tint=FUEGO, luzF=[(1 if izq else -1), round(.95 * ss(.1, .4, q), 3)] if q > .1 else None, oR=oR, oL=oL, **(dict(legIK=lg) if lg else {})))
        if q < .5: vaho(s, boca_de(w, [x, y, z]), ord(w[0]), .8, .4, .10, .8, 0 if nu else 1)
        if an:
            for j in range(7): aa = t0 + .17 * j; ee = lin(t0, t0 + d, aa) / .9; qx, qz = mix(A, B, min(1, ee)); s.ob += salta(t, aa, [qx, G_(qx, qz) + .04, qz + .1], [0, 1.4, .6], 3, 860 + j + ord(w[1]), "nieveT", .9, 1.2, G_(qx, qz), .5)
# ================= la papelera =================
def casa(t, s):
    O = [X1 - .86, 0, .20]; C = [X1 + .10, 0, .05]; PA = [X1 + .84, 0, .10]; s.pos["papelera"] = PA; s.copos = 0
    HO = [X1 - .42, .98, .46]; HU = [X1 - .54, .74, .30]; HF = [X1 - .42, 1.56, .46]; FA = [X1 - .06, 1.50, .40]
    w1 = ss(T_B1 - .66, T_B1 - .28, t); f1 = lin(T_B1 - .28, T_B1 + .02, t); w2 = ss(T_B2 - .42, T_B2 - .12, t); f2 = lin(T_B2 - .10, T_B2 + .06, t); d1 = 1 - ss(T_B1 + .2, T_B1 + .45, t); d2 = 1 - ss(T_B2 + .3, T_B2 + .6, t)
    h0 = 0; jug = .16 * hop(((t - C1) % .62) / .5) if t < T_B1 - .6 else 0; h = mix(HO, HU, w1); h = mix(h, HF, f1); h = mix(HO, h, d1) if t > T_B1 else h
    if t > T_B1 + .05: h = keys([(T_B1 + .02, HF), (T_B1 + .40, [X1 - .56, .84, .40]), (T_B1 + .62, [X1 - .34, 1.14, .50]), (T_B2 + .05, [X1 - .37, 1.64, .50]), (T_B2 + .34, [X1 - .35, 1.60, .50]), (T_B2 + .76, HO)], t)
    cele = ss(T_ENC, T_ENC + .15, t); lz = hop((t - T_B1 + .14) / .3) + hop((t - T_B2 + .12) / .3)
    L = mz(P(110, 80), P(190, -330 - 40 * math.sin((t - T_ENC) * 14)), cele); s.ch.append(PJ("oz", O, en(t, [(0, "k_chulo"), (T_B1 - .1, "k_esfuerzo"), (T_CAR1 + .1, "k_serio"), (T_B2 - .3, "k_malvado"), (T_B2 + .5, "k_contento"), (T_ENC + .05, "k_carcajada")]), L, P(120, 40, 1), toca=dict(R=h + [1 - .8 * cele]), lean=-6 * w1 * (1 - f1) * d1 + 9 * lz - 4 * w2 * (1 - f2), head=[4, -5 * (jug > .05) - 8 * f2 * d2, 3 * math.sin(t * 2.4)], squash=.06 * w2 * (1 - f2) - .08 * hop((t - T_ENC) / .3), tint=VT))
    y1 = t - T_CAR1; gp = golpe(t, T_CAR1, 6, 18); si = ss(T_B2 + .10, T_B2 + .40, t); to = ss(T_ENC + .10, T_ENC + .25, t); mv = .16 * math.sin((t - T_TAP) * 5.2) * ss(T_TAP, T_TAP + .15, t) * (1 - ss(T_B1 - .5, T_B1 - .3, t))
    s.ch.append(PJ("cz", [C[0] + .5 * mv, 0, C[2]], en(t, [(0, "k_malvado"), (T_CAR1, "k_dolor"), (T_CAR1 + .42, "k_carcajada"), (T_B2 + .16, "k_sorpresa"), (T_ENC + .34, "k_preocupado")]), mz(P(-150, 60, 1), P(60, 330), to), P(-60, 160, 1), toca=dict(R=[X1 + .06 + mv, mix(.86 + .05 * math.sin(t * 6) * (t < T_B1), .60, to), .36, 1]), oR=dict(k="carpeta", s=1.05, a=round(6 * mv * 10 + 14 * to, 1)), lean=-10 * max(0, gp) + 9 * si * (1 - to) + 3 * mv * 10, head=[8 * si, 14 * max(0, gp) - 22 * si * (1 - to) + 16 * to, -7 * max(0, gp) + 7 * si + 5 * to], squash=.10 * to + .05 * max(0, gp), tint=VT))
    ga = lambda q: dict(k="papelB", p=r3(q[:3]), r=[round(q[3], 2), round(q[3] * 1.3, 2), 0], s=1.5)
    # bola 1: en la mano → a la cara → rebota y rueda
    if t < T_B1: s.ob.append(ga([h[0] + .02, h[1] + .10 + jug, max(.80, h[2] + .05), t * 5 * (jug > 0)]))
    elif t < T_CAR1: s.ob.append(ga(mix([HF[0] + .02, HF[1] + .10, .80], FA, lin(T_B1, T_CAR1, t)) + [t * 14]))
    else: v = y1; x = FA[0] - .62 * min(v, .60) - .12 * min(max(0, v - .60), .6); yy = max(.13, FA[1] - .75 * v - 4.4 * v * v) if v < .48 else .13 + .22 * hop((v - .48) / .28) * (v < .76); s.ob.append(ga([x, yy, .75, -v * 9 if v < 1.4 else -12.6])); chispazo(s, T_CAR1, [FA[0] - .05, FA[1], FA[2] + .1], 30); sacude(s, T_CAR1, 8, 6, .25)
    # bola 2: por encima → a la papelera
    A = [X1 - .35, 1.76, .80]
    def b2(x): u = lin(T_B2, T_ENC, x); return [mix(A[0], PA[0], u), A[1] + (.42 - A[1]) * u + 4 * 1.30 * u * (1 - u), mix(A[2], PA[2] + .02, max(0, (u - .70) / .30))]
    if T_B1 + .40 <= t < T_B2: s.ob.append(dict(ga([h[0] + .02, h[1] + .10, max(.80, h[2] + .05), 1]), s=round(1.5 * ss(T_B1 + .36, T_B1 + .50, t), 3)))
    elif T_B2 <= t < T_ENC: s.ob.append(ga(b2(t) + [t * 9])); 
    elif t >= T_ENC: v = t - T_ENC; s.ob.append(ga([PA[0] + .03 * eo(v / .3), .42 - .26 * ei(v / .10) + .06 * hop((v - .10) / .2) * (v > .1), PA[2], 6 + 3 * eo(v / .4)])); s.rot["papelera"] = [0, 0, round(.10 * golpe(t, T_ENC, 5, 19), 3)]; s.ob += salta(t, T_ENC, [PA[0], .5, PA[2]], [0, 1.4, .5], 5, 990, "nieveT", .4, 1.2, 0, .5)
    if t >= T_B2 + .08: s.fx.append(dict(t="puntos99", pts=[r3(b2(T_B2 + .07 * j)) for j in range(1, 14) if T_B2 + .07 * j < min(t - .05, T_ENC - .06) and t < T_ENC + .5 + .02 * j]))
# ================= vida de fondo =================
def tc(t):   # el tiempo de la nieve: casi se para mientras la lata está arriba
    k = lambda x: x if x < T_AP0 else T_AP0 + .10 * (x - T_AP0) if x < T_AP1 else T_AP0 + .10 * (T_AP1 - T_AP0) + (x - T_AP1); return sum(k(t + d) for d in (-.12, -.06, 0, .06, .12)) / 5
def animo(t):
    if C1 <= t < C2: return "casa"
    k = round(ss(T_BUM + .05, T_BUM + .6, t), 4); return "nieve" if k <= 0 else "nieveF" if k >= 1 else ["nieve", "nieveF", k]
def frame(i):
    t = i / FPS; s = S(); s.i = i; s.t = t; s.ch, s.fx, s.bg, s.ob, s.hide, s.fuego = [], [], [], [], [], []; s.offs, s.rot, s.sc, s.pos = {}, {}, {}, {}; s.vela = None; s.velaI = None; s.flash = 0; s.fp = None; s.rojo = None; s.alam = None; s.quemado = 0; s.copos = None; s.brasa = None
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
    if s.flash: o["flash"] = round(s.flash, 2); o["fp"] = r3(s.fp)
    for k in ("rojo", "alam", "quemado", "copos", "brasa"):
        if getattr(s, k) is not None and not (k == "quemado" and not s.quemado): o[k] = getattr(s, k)
    return o
# ================= miradas y golpes (los aplica actua99.js) =================
def D(x, y): return dict(dir=[x, y])
MIRADAS = [dict(t=0, quien="dz", a=D(.75, .25)), dict(t=T_PO, quien="dz", a="camara"), dict(t=T_FUE + .25, quien="dz", a=D(.3, -.85)), dict(t=T_RB, quien="dz", a=D(-.7, .25)), dict(t=T_IN + .25, quien="dz", a="camara"), dict(t=T_NO + .1, quien="dz", a=D(.7, .45)), dict(t=T_CIE - .05, quien="dz", a=D(.2, -.9)), dict(t=T_MO + .1, quien="dz", a=D(.55, .45)), dict(t=T_ESP + .15, quien="dz", a=D(.75, .15)), dict(t=T_PLO + .12, quien="dz", a=D(-.8, 0)), dict(t=T_LA, quien="dz", a="camara"), dict(t=T_DRO - .45, quien="dz", a=D(.65, .2)), dict(t=T_P1 + .4, quien="dz", a=D(.25, -.85)), dict(t=T_L2 + .22, quien="dz", a=D(.6, .3)), dict(t=T_P2 + .4, quien="dz", a=D(.25, -.85)), dict(t=C2, quien="dz", a=D(.4, .45)), dict(t=T_DR3 - .35, quien="dz", a=D(.6, .2)), dict(t=T_L + .3, quien="dz", a=D(.2, -.9)), dict(t=T_CRU, quien="dz", a=D(-.6, .35)), dict(t=T_NOT + .1, quien="dz", a=D(-.8, .2)),
 dict(t=0, quien="gt", a=D(.6, .1)), dict(t=T_HIE + .06, quien="gt", a=D(.1, -.85)), dict(t=T_HIE + .95, quien="gt", a=D(.8, -.35)), dict(t=T_TU + .45, quien="gt", a=D(.85, .0)), dict(t=T_IN + .2, quien="gt", a=D(.8, -.4)), dict(t=T_NO, quien="gt", a=D(-.8, 0)), dict(t=T_CRU, quien="gt", a=D(.7, .35)), dict(t=T_NOT - .12, quien="gt", a=D(.85, -.25)), dict(t=T_FIN + .15, quien="gt", a=D(.8, .1)),
 dict(t=0, quien="ta", a=D(.8, .1)), dict(t=T_FUE, quien="ta", a=D(.3, -.8)), dict(t=T_MO, quien="ta", a=D(.75, .1)), dict(t=T_PLO + .1, quien="ta", a=D(0, -.8)), dict(t=T_LA, quien="ta", a=D(.75, .1)), dict(t=T_P1 + .4, quien="ta", a=D(.3, -.85)), dict(t=C2, quien="ta", a=D(.75, .1)), dict(t=T_L + .1, quien="ta", a=D(.3, -.9)), dict(t=T_CRU, quien="ta", a=D(.7, .45)),
 dict(t=T_MO - .2, quien="tb", a=D(-.7, -.3)), dict(t=T_ESP + .1, quien="tb", a=D(-.3, -.85)), dict(t=T_NOE + .1, quien="tb", a=D(-.8, -.2)), dict(t=T_LA, quien="tb", a=D(.45, -.85)), dict(t=T_DRO - .2, quien="tb", a=D(-.75, -.1)), dict(t=T_P1 + .4, quien="tb", a=D(.45, -.85)), dict(t=T_COR + .15, quien="tb", a=D(-.75, -.35)), dict(t=T_DR2 + .30, quien="tb", a=D(.45, -.85)), dict(t=C2, quien="tb", a=D(-.75, -.2)), dict(t=T_L + .1, quien="tb", a=D(-.1, -.9)), dict(t=T_CRU, quien="tb", a=D(-.7, .3)),
 dict(t=0, quien="ag", a=D(.15, .45)), dict(t=T_NI, quien="ag", a=D(.2, -.2)), dict(t=T_SOR + .5, quien="ag", a="camara"), dict(t=T_MAN0, quien="ag", a=D(.1, .8)), dict(t=T_BAL[0] + .1, quien="ag", a=D(-.3, .5)), dict(t=T_P2 + .20, quien="ag", a=D(-.3, -.8)), dict(t=T_LAR - .05, quien="ag", a=D(-.8, .4)), dict(t=T_SAL, quien="ag", a="camara"), dict(t=C2, quien="ag", a=D(.2, .3)), dict(t=T_MAN + .02, quien="ag", a=D(.05, .9)), dict(t=T_NOP + .1, quien="ag", a="camara"), dict(t=T_POL + .08, quien="ag", a=D(.25, .75)),
 dict(t=0, quien="yd", a=D(-.3, .4)), dict(t=T_NI, quien="yd", a=D(-.7, .1)), dict(t=T_BAL[0] + .1, quien="yd", a=D(-.6, .6)), dict(t=T_LAR - .05, quien="yd", a=D(-.85, .3)), dict(t=T_SAL + .2, quien="yd", a=D(-.7, 0)), dict(t=T_MAN + .1, quien="yd", a=D(-.8, .45)), dict(t=T_NOP + .1, quien="yd", a=D(-.7, .2)),
 dict(t=C1, quien="oz", a=D(.7, .1)), dict(t=T_B2 - .3, quien="oz", a=D(.6, -.6)), dict(t=T_B2 + .4, quien="oz", a=D(.75, .1)), dict(t=T_ENC + .25, quien="oz", a=D(.8, 0)), dict(t=C1, quien="cz", a=D(-.75, .1)), dict(t=T_CAR1 + .5, quien="cz", a=D(-.7, .1)), dict(t=T_B2 + .12, quien="cz", a=D(.05, -.9)), dict(t=T_B2 + .86, quien="cz", a=D(.75, .2)), dict(t=T_ENC + .45, quien="cz", a="camara"),
 dict(t=0, quien=["aq", "yq"], a=D(-.6, .0))]
GOLPES = [dict(quien=["ta", "dz"], t=T_RA + .2, tipo="casco", fuerza=.35), dict(quien="gt", t=T_HIE, tipo="casco", fuerza=.8), dict(quien=["ta", "tb"], t=T_P1 + .03, tipo="casco", fuerza=.5), dict(quien=["ta", "tb"], t=T_P2 + .03, tipo="casco", fuerza=.5), dict(quien=["dz", "ta", "tb"], t=T_L + .03, tipo="casco", fuerza=.6), dict(quien="ag", t=T_LAR + .05, tipo="casco", fuerza=.35), dict(quien=["ag"], t=T_MAN, tipo="casco", fuerza=.4), dict(quien=["aq"], t=T_ATE, tipo="casco", fuerza=.5), dict(quien="ta", t=T_PLO + .02, tipo="casco", fuerza=.4)]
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
