# video97.py — VÍDEO 97 · EL TAPÓN (animación entera). python3 video97.py frames|words|plan
# Una cámara que viaja; solo 2 cortes (ida y vuelta de la bañera). Todos los tiempos salen de las palabras: con voz97.json se recolocan solos.
import json, math, sys, os, re, random
FPS = 30; pi = math.pi; AQ = os.path.dirname(os.path.abspath(__file__))
def ss(a, b, x): t = max(0, min(1, (x - a) / (b - a))) if b != a else float(x >= a); return t * t * (3 - 2 * t)
def lin(a, b, x): return max(0, min(1, (x - a) / (b - a)))
def eo(u, n=3): u = max(0, min(1, u)); return 1 - (1 - u) ** n
def mix(a, b, k): return [x + (y - x) * k for x, y in zip(a, b)]
def H(i, s=0): return random.Random(i * 7919 + s * 104729).random()
def NN(x, s): return (math.sin(x + s * 1.7) + .6 * math.sin(x * 2.3 + s * 3.1) + .3 * math.sin(x * 4.1 + s * .7)) / 1.9
def back(u, k=1.9): u = max(0, min(1, u)) - 1; return u * u * ((k + 1) * u + k) + 1
def hop(u): return math.sin(pi * max(0, min(1, u)))
def golpe(t, t0, k=8, w=22): return math.exp(-(t - t0) * k) * math.sin((t - t0) * w) if t >= t0 else 0
def visto(t, a, b): return a <= t < b
r3 = lambda v: [round(x, 4) for x in v]
LINES = [   # (texto exacto del guion, segundos sin acelerar)
 ("Este soldado cava un agujero en su trinchera inundada… con un francotirador esperando a que salgan.", 5.9),
 ("Su sargento le tira el cubo: «¡Nos estamos ahogando… y tú cavando más hondo!»", 5.3),
 ("Él ni levanta la vista: «No sobra agua. Está mal colocada.»", 4.5),
 ("Y se pone más raro. Clava un palo en el barro… lo muerde… y escucha con los dientes.", 5.9),
 ("Los demás ya le llaman «el pocero». «Pocero, ¿a qué sabe?»", 4.4),
 ("Enfrente, el capitán enemigo mira su reloj y bosteza: «Hoy no gasto ni una bala.»", 5.5),
 ("El agua ya les llega al pecho. Él hunde un barril sin fondo… y dentro, en seco, sigue cavando.", 6.7),
 ("Toc. La pala da en madera.", 2.6),
 ("Verás: debajo hay un túnel. El enemigo lleva un mes cavándolo… para volarlos por los aires.", 6.8),
 ("Y ese barril es el tapón de la bañera.", 2.8),
 ("Abajo encienden la mecha… y echan a correr. Arriba, él se abraza al barril… y tira.", 6.6),
 ("¡Fuuum! Toda el agua se va por el agujero. Apaga la mecha, alcanza a los que corren… y los escupe en su propia trinchera.", 9.8),
 ("Ahora los empapados son ellos.", 2.6),
 ("Vuelve a llover. El pocero va a tapar el agujero… y el sargento le quita la pala:", 5.6),
 ("«Eso… ni tocarlo.»", 2.1)]
GAP = .14; VEL = .80; GAPX = {0: .30, 4: .35, 6: .10, 7: .15, 10: .55, 11: .10, 13: .10}
def reparte(txt, t0, d, l):
    ws = txt.split(); peso = [len(re.sub(r"\W", "", w)) ** .75 + 1.1 + (2.6 if w[-1] in "….:»" or w.endswith("!»") else 1.2 if w[-1] in ",?" else 0) for w in ws]; k = d / sum(peso); out = []; t = t0
    for w, p in zip(ws, peso): out.append([round(t, 3), round(t + p * k * .92, 3), w, l]); t += p * k
    return out
WORDS = []; T0 = []; t = .10
AL = os.path.join(AQ, "voz97.json")      # con la voz: [[ini, fin, palabra, línea]…]
if os.path.exists(AL):
    WORDS = json.load(open(AL)); T0 = [min(w[0] for w in WORDS if w[3] == l) for l in range(len(LINES))]
else:
    for l, (txt, d) in enumerate(LINES): T0.append(t); WORDS += reparte(txt, t, d * VEL, l); t += d * VEL + GAP + GAPX.get(l, 0)
TOT = round((WORDS[-1][1] + 1.10) * FPS) / FPS
_n = lambda s: re.sub(r"[^a-záéíóúñ]", "", s.lower())
def tw(l, w, k=0, fin=False): L = [x for x in WORDS if x[3] == l and _n(x[2]) == _n(w)]; return L[k][1 if fin else 0]
def ult(l): return [x for x in WORDS if x[3] == l][-1][1]
def habla(t, a, b): return round(.22 + .46 * math.sin((t - a) * 8.6 + .5) ** 2, 2) if a <= t < b else None
# ================= sucesos (LISTA, uno cada 1-1,5 s) =================
T_ALZ = tw(0, "esperando") - .10; T_PAM = tw(0, "salgan") + .12; T_MIR = T_PAM + .42                       # 1 palada, palada, alza la pala, ¡pam!, mira por el agujero
T_TC = tw(1, "tira") + .02; T_CLO = tw(1, "cubo") + .16; T_AHO = tw(1, "ahogando"); T_TU = tw(1, "tú"); T_HON = tw(1, "hondo") + .10     # 2 tira el cubo, clonc, grita, le señala, pegote de barro en la cara
T_NO = tw(2, "no"); T_AGU = tw(2, "agua"); T_MAL = tw(2, "mal")                                                  # 3 se apoya en la pala, señala, «mal colocada»
T_SUE = T0[3] + .15; T_CLA = tw(3, "clava") + .22; T_CL2 = T_CLA + .42; T_MUE = tw(3, "muerde") + .10; T_ESC1 = tw(3, "escucha")        # 4 saca un palo del agua, lo clava, golpe, muerde, escucha
T_LLA = tw(4, "llaman"); T_PO2 = tw(4, "pocero", 1); T_SAB = tw(4, "sabe"); T_PA2 = ult(4) + .10                      # 5 risas, abre el paraguas, ¡pam!, se agachan
T_ENF = T0[5]; T_REL = tw(5, "reloj"); T_BOS = tw(5, "bosteza"); T_HOY = tw(5, "hoy"); T_BAL = tw(5, "bala")             # 6 té, reloj, bostezo, pereza
T_SUB = T0[6]; T_BAR = tw(6, "él") - .05; T_HUN = tw(6, "fondo") + .14; T_DEN = tw(6, "dentro") + .02; T_SEC = tw(6, "seco")     # 7 sube el agua, barril al trasluz, lo hunde, se mete, cava en seco
T_TOC = tw(7, "toc") + .05; T_MAD = tw(7, "madera")
T_VER = T0[8]; T_DEB = tw(8, "debajo"); T_TUN = tw(8, "túnel"); T_ENE = tw(8, "enemigo"); T_MES = tw(8, "mes"); T_CAV = tw(8, "cavándolo"); T_VOL = tw(8, "volarlos"); T_AIR = tw(8, "aires")
C1 = round((T0[9] - .06) * FPS) / FPS; C2 = round((T0[10] - .06) * FPS) / FPS; T_TAP = tw(9, "tapón")
T_ENC = tw(10, "encienden") + .15; T_MEC = tw(10, "mecha"); T_ECH = tw(10, "echan"); T_ARR = tw(10, "arriba"); T_ABZ = tw(10, "abraza"); T_BRL = tw(10, "barril"); T_TIR = tw(10, "tira") + .08
T_ROM = [T_ARR - .70, T_ARR - .44, T_ARR - .18, T_ARR + .10]; T_SAL = T_ROM[3] + .12; T_FUE = T_SAL + .46                       # las 4 tablas, sale de un salto y cae fuera
T_POP = T0[11] - .06; T_TOD = tw(11, "toda"); T_VA = tw(11, "va"); T_AGJ = tw(11, "agujero"); T_APA = tw(11, "apaga"); T_ALC = tw(11, "alcanza"); T_COR = tw(11, "corren"); T_ESC = tw(11, "escupe") + .05; T_PRO = tw(11, "propia"); T_TRI = ult(11)
T_AHR = T0[12]; T_EMP = tw(12, "empapados"); T_LLO = tw(13, "llover"); T_TAR = tw(13, "tapar"); T_QUI = tw(13, "quita"); T_PLA = tw(13, "pala"); T_ESO = T0[14]; T_NI = tw(14, "ni")
T_DIV = T_AGJ - .12; T_CAM = T_DIV + .26; T_BOC = T_ESC - .12; T_FRO = T_BOC - .02; T_PIL = T_COR + .10       # la cámara se tira por el agujero, entra en la cámara de pólvora, sale por la boca
CORTES = [C1, C2]
# ================= medidas =================
HH = dict(po=1.38, sg=1.44, f1=1.40, f2=1.38, ca=1.42, m1=1.40, m2=1.38, m3=1.38, fr=1.38)      # estatura de adulto para todos (88-100 % del más alto)
_PH = dict(po=(760, 830), sg=(820, 940), f1=(720, 840), f2=(860, 840), ca=(700, 860), m1=(700, 840), m2=(860, 820), m3=(740, 840), fr=(740, 840))
SHY = {k: (2100 - p - h + 194, 2100 - p - h + 204) for k, (p, h) in _PH.items()}
W0, W1 = -.12, .18; RB = .665; BARY = -.22; PIE = dict(po=-1.0, sg=-1.01, f1=-.98, f2=-1.02); TBR = ["tabR0", "tabR1", "tabR2", "tabR3"]
def tun(x): return -3.95 if x < 1.15 else -3.95 - .80 * ss(1.15, 5.8, x)
def techo(x): return -1.72 if x < 1.25 else min(tun(x) + 2.15, -1.80)
# ================= personajes =================
F = lambda x, y, **k: dict(d=[round(x, 1), round(y, 1)], hand="fist", **{**dict(front=1), **k})
def M(who, foot, P, lado, rot=0, lean=0, **k):   # mano en un punto del mundo (también tumbado con rot; cuenta la inclinación del tronco)
    s = 1700 / HH[who]; a = -(rot) * pi / 180; x = (P[0] - foot[0]) * s; y = -(P[1] - foot[1]) * s
    X = 595 + x * math.cos(a) - y * math.sin(a); Y = 2100 + x * math.sin(a) + y * math.cos(a); l, r = SHY[who]; k.setdefault("front", 1)
    return F(305 - X, Y - l, **k) if lado == "L" else F(X - 888, Y - r, **k)
PASO = 150
def anda(dist, amp=1.0, Hh=1.38, duty=.42):   # paso de lado: el pie que apoya se queda clavado en el suelo, el otro dobla la rodilla y pasa por el aire; las piernas no se cruzan
    s = Hh / 1700; D = 2 * PASO * amp * s / duty; p = dist / D; o = {}; sup = {}
    for f, off in (("L", 0), ("R", .5)):
        u = (p + off) % 1
        if u < duty: v = u / duty; x = PASO * (1 - 2 * v); y = 0; rt = -8 + 20 * v; kn = .22 + .22 * math.sin(pi * v); sup[f] = math.sin(pi * v)
        else: v = (u - duty) / (1 - duty); e = v * v * (3 - 2 * v); x = PASO * (2 * e - 1); y = -(150 * math.sin(pi * v ** .8)) * amp; rt = 26 * math.sin(pi * v) - 12 * v; kn = .5 + .75 * math.sin(pi * v); sup[f] = 0
        o[f] = [round(x * amp, 1), round(y, 1)]; o["rot" + f] = round(rt, 1); o["knee" + f] = round(kn, 3)
    return dict(hip=[round(26 * (sup["R"] - sup["L"]) * amp, 1), round(34 - 40 * abs(math.sin(2 * pi * (p + .12))) ** 1.4 * amp, 1)], **o)
def pasos_f(d, Hh=1.38, amp=1.0, largo=.34):   # paso de frente: sube un pie y luego el otro, la cadera se va encima del que apoya
    p = d / (2 * largo); a = math.sin(2 * pi * p); l, r = max(0, a), max(0, -a)
    return dict(hip=[round(44 * a * amp, 1), round((22 - 26 * abs(a)) * amp, 1)], L=[round(14 * l * amp, 1), round(-130 * l * amp, 1)], R=[round(-14 * r * amp, 1), round(-130 * r * amp, 1)], rotL=round(-12 * l, 1), rotR=round(12 * r, 1), kneeL=round(.15 + .75 * l, 3), kneeR=round(.15 + .75 * r, 3))
def curva(K, t):   # como keys_, pero sin pararse en cada punto: pasa de largo y vuelve, como un cuerpo con peso
    K = sorted(K, key=lambda q: q[0])
    if t <= K[0][0]: return list(K[0][1])
    if t >= K[-1][0]: return list(K[-1][1])
    i = next(j for j in range(len(K) - 1) if t <= K[j + 1][0]); (a, x), (b, y) = K[i], K[i + 1]; h = b - a; u = (t - a) / h; n = len(x)
    def tan(j): return [0] * n if j in (0, len(K) - 1) else [(q - p) / (K[j + 1][0] - K[j - 1][0]) for p, q in zip(K[j - 1][1], K[j + 1][1])]
    A, B = tan(i), tan(i + 1); return [(2 * u ** 3 - 3 * u * u + 1) * p + (u ** 3 - 2 * u * u + u) * h * ta + (3 * u * u - 2 * u ** 3) * q + (u ** 3 - u * u) * h * tb for p, q, ta, tb in zip(x, y, A, B)]
V0 = [0] * 7      # lean, sube, dx, cabeza x, cabeza y, cabeza giro, achatado
def pose_(*a): return list(a) + [0] * (7 - len(a))
def suma(c, v, k=1.0):   # actuación del cuerpo encima de la pose
    c["lean"] = round(c["lean"] + v[0] * k, 2); q = c.get("cad", [0, 0]); c["cad"] = [round(q[0] + v[2] * k * 1700 / HH[c["who"]], 1), round(q[1] - v[1] * k * 1700 / HH[c["who"]], 1)]; c["head"] = [round(c["head"][0] + v[3] * k, 1), round(c["head"][1] + v[4] * k, 1), round(c["head"][2] + v[5] * k, 1)]; c["squash"] = round(c["squash"] + v[6] * k, 4); return c
def vadea(c, d, k=1.0):   # andar con el agua a la cintura: cada zancada levanta el cuerpo y lo echa al otro lado
    a = math.sin(pi * d / .30); return suma(c, pose_(4.5 * a, .035 * a * a, 0, 6 * a, -4 * a * a, -3 * a), k)
def onda(x, z, t): return .017 * math.sin(1.9 * t + 2.1 * x + 1.3 * z) + .010 * math.sin(3.1 * t - 1.7 * x + .6 * z + 1)      # cómo sube y baja el agua en cada sitio: lo que flota la sigue
def mezcla(a, b, u):
    d = dict(b if u > .4 else a); d["d"] = [round(x + (y - x) * u, 1) for x, y in zip(a["d"], b["d"])]; return d
NUM = ("lean", "squash", "y", "rot", "hip"); VEC = ("head", "foot"); DIS = ("face", "m", "oL", "oR", "talk", "mano", "fijo", "singorra", "air", "zBias", "corte", "quem")
def actua(who, t, K, **fijo):
    """K = [(cuándo, cuánto tarda, {L, R, lean, head, squash, y, foot, rot, face, m, oL, oR, o})…]: cada pose se funde con la anterior. L/R = F(…) o [x,y] del mundo.
    o = [(lado, ax, ay, frecuencia)…]: gesto vivo encima de la pose, que entra y sale suave. m = a dónde mira."""
    K = sorted(K, key=lambda q: q[0]); n = dict(lean=0, squash=0, y=0, rot=0, hip=0); v = dict(head=[0, 0, 0], foot=[0, 0, 0]); d = {}; arm = dict(L=F(70, 230), R=F(70, 230)); osc = []; W = []
    for a, du, q in K:
        if t < a: break
        u = ss(a, a + max(.03, du), t)
        for k in NUM:
            if k in q: n[k] += (q[k] - n[k]) * u
        for k in VEC:
            if k in q: v[k] = mix(v[k], q[k], u) if W or u >= 1 or a > -5 else list(q[k])
        for k in DIS:
            if k in q and (u > .35 or k in ("oL", "oR", "talk", "mano", "m", "fijo", "air", "corte", "zBias")): d[k] = q[k]
        W.append((u, q))
    ft = list(v["foot"]); ft[1] += n["y"]; rot = n["rot"]
    tg = dict(L=None, R=None); sc = HH[who] / 1700      # punto del mundo que toca cada mano, con su peso (0 = mano libre)
    for u, q in W:
        for l in "LR":
            if l in q:
                b = q[l]
                if isinstance(b, list): tg[l] = [*(mix(tg[l][:2], b, u) if tg[l] and tg[l][2] > .5 else b), (tg[l][2] if tg[l] else 0) * (1 - u) + u]
                elif tg[l]: tg[l][2] *= 1 - u
                b = M(who, ft, b, l, rot) if isinstance(b, list) else b; arm[l] = mezcla(arm[l], b, u)
    for i, (u, q) in enumerate(W):
        w = u
        for u2, _ in W[i + 1:]: w *= 1 - u2
        for l, ax, ay, fr in q.get("o", []):
            y_ = t - K[i][0]; c = math.sin(y_ * fr + .7 * math.sin(y_ * fr * .31 + i)) * (.72 + .28 * math.sin(y_ * fr * .43 + 2 * i)) * w      # nunca dos vaivenes iguales
            if l in "LR" and tg[l]: tg[l][0] += (-1 if l == "L" else 1) * ax * c * sc; tg[l][1] -= ay * c * sc
            if l in "LR": arm[l] = dict(arm[l], d=[round(arm[l]["d"][0] + ax * c, 1), round(arm[l]["d"][1] + ay * c, 1)])
            elif l == "h": v["head"] = [v["head"][0], v["head"][1] + ay * c, v["head"][2] + ax * c]
            elif l == "l": n["lean"] += ax * c; n["squash"] += ay * c
            elif l == "y": ft[1] += ax * c * c
    o = dict(who=who, id=who, foot=r3(ft), face=d.pop("face", "k_contento"), pose=arm, lean=round(n["lean"], 3), squash=round(n["squash"], 4), head=[round(x, 2) for x in v["head"]], zBias=.30)
    m = d.pop("m", None)
    if m: o["miraA"] = m
    ag = {l: [round(q, 4) for q in tg[l]] for l in "LR" if tg[l] and tg[l][2] > .02}
    if ag: o["agarra"] = ag
    if abs(rot) > .3: o["rot"] = round(rot, 2); o["tumba"] = round(math.sin(rot * pi / 180), 3); o["suelo"] = -.10
    if abs(n["hip"]) > 1: h = n["hip"]; o["legIK"] = dict(hip=[0, round(h, 1)], L=[round(-.4 * h, 1), 0], R=[round(.4 * h, 1), 0], rotL=-10, rotR=10, kneeOut=.55)
    o.update({k: x for k, x in d.items() if x is not None}); o.update({k: x for k, x in fijo.items() if x is not None}); return o
def keys_(K, t):
    if t <= K[0][0]: return K[0][1]
    for (a, x), (b, y) in zip(K, K[1:]):
        if t <= b: return x + (y - x) * ss(a, b, t) if not isinstance(x, list) else mix(x, y, ss(a, b, t))
    return K[-1][1]
def polvareda(c, x, n=14, r=.12, sd=50, v=1.0):
    k = max(0, 1 - x / .55); return [[round(c[0] + math.cos(j / n * 6.28 + H(j, sd)) * (.12 + .75 * v * eo(x / .5) * (.5 + H(j, sd + 1))), 3), round(c[1] + .04 + .55 * v * x * H(j, sd + 2), 3), round(c[2] + math.sin(j / n * 6.28) * .25, 3), round(r * 1.5 * (.5 + .8 * H(j, sd + 3)) * (.5 + x * 1.6) * k, 4)] for j in range(n)]
BARRO = dict(col="#8d7078", som="#6d545e", ink=.7, ic="#4a3742"); HUMOF = dict(col="#f3ece6", som="#d3c6c4", ink=.5, ic="#8e7c80"); NEGRO = dict(col="#5a4c55", som="#40343c", ink=.6, ic="#2c2228")
def terrones(t, t0, P, V, n, sd, s0=.8, disp=.9, k="terr", vida=1.5):
    o = []
    for j in range(n):
        y = t - t0 - .04 * H(j, sd + 9)
        if y < 0 or y > vida: continue
        v = [V[q] * (.75 + .5 * H(j, sd + q)) + (H(j, sd + 3 + q) - .5) * disp for q in range(3)]; p = [P[q] + (H(j, sd + 6 + q) - .5) * .14 + v[q] * y for q in range(3)]; p[1] -= 4.9 * y * y
        if p[1] < P[1] - .12: continue
        o.append(dict(k=k, p=r3(p), r=[round(H(j, 1) * 6 + y * 7, 2), round(H(j, 2) * 6 + y * 5, 2), 0], s=round(s0 + s0 * H(j, sd + 12), 2)))
    return o
def gotas(t, t0, P, n, sd, v=1.6, r=.035, r0=0):   # salpicadura de charco
    o = []
    for j in range(n):
        y = t - t0
        if not 0 <= y < .7: continue
        a = j / n * 6.28 + H(j, sd); q = v * (.5 + .6 * H(j, sd + 1)); vy = v * (1.2 + .9 * H(j, sd + 2)); p = [P[0] + math.cos(a) * (r0 + q * y * .55), P[1] + vy * y - 4.9 * y * y, P[2] + math.sin(a) * (r0 * .8 + q * y * .4)]
        if p[1] > P[1] - .04: o.append([round(p[0], 3), round(p[1], 3), round(p[2], 3), round(r * (.6 + .8 * H(j, sd + 3)), 4), round(math.cos(a) * q, 2), round(vy - 9.8 * y, 2)])
    return o
def sacude(s, t0, dx, dy, d=.55):
    y = s.t - t0
    if 0 <= y < d: s.fx.append(dict(t="sacude", dx=round(dx * math.exp(-y * 8) * math.sin(s.i * 2.6), 1), dy=round(dy * math.exp(-y * 8) * math.sin(s.i * 3.7), 1), z=round(1.1 * math.exp(-y * 8) * max(abs(dx) / 540, abs(dy) / 960), 4)))
def flare(s, t0, P, r=90, d=.25, l=5):
    y = s.t - t0
    if 0 <= y < d: s.fx.append(dict(t="flare", p=r3(P), r=round(r * hop(.25 + .75 * y / d), 1), rot=.4, l=l))
def chispa(s, t0, P, r=40, d=.12):
    y = s.t - t0
    if 0 <= y < d: s.fx.append(dict(t="chispa", p=r3(P), r=round(r * (1 - .6 * y / d), 1)))# ================= agua =================
def WA(t):   # nivel del agua en nuestra trinchera
    if t < T_POP: return W0 + (W1 - W0) * ss(T_SUB - .35, T_DEN - .3, t)
    return max(-.93, W1 - 1.10 * ss(T_POP + .15, T_POP + .15 + SECA, t) ** 1.15)
SECA = T_DIV - T_POP + .10                       # todo el nivel baja a la vista, antes de que la cámara se tire por el agujero
def WB(t): return -4.95 + .50 * ss(T_ESC + .05, T_ESC + .9, t) - .08 * ss(T_AHR, T_LLO, t)
# ================= herramientas =================
def pal(R, rr, s=1.155, H_=1.38, d=510): a = rr * pi / 180; k = d * s * H_ / 1700; return [round(R[0] - math.sin(a) * k, 3), round(R[1] - math.cos(a) * k, 3)]      # punto de la pala: d = 510 centro de la hoja
def palada(u, x, hx=0, pega=0):   # una palada, u 0..1: clava, hace palanca (si el barro «pega», se atasca y tira otra vez), sube cargada, lanza a la izquierda y vuelve. → R (puño), rr (giro), tierra
    K = [(0, [x + .40, .30, 24]), (.10, [x + .42, .36, 17]), (.20, [x + .42, .14, 4]), (.33, [x + .47, .05, 10]), (.41, [x + .42 + .03 * pega, .09 + .02 * pega, 30 + 6 * pega]), (.47, [x + .36 + .09 * pega, .03 + .02 * pega, 58 - 36 * pega]), (.55, [x + .20, .04 + .03 * pega, 90]), (.66, [x - .06, .06, 112]), (.78, [x - .12, .06, 122]), (.90, [x + .14, .02, 82]), (1, [x + .40, .30, 24])]      # siempre por debajo de la cara
    v = curva(K, max(0, min(1, u))); return v[:2], v[2], .24 < u < .67
def cava(u, j, k=1.0, pega=0, vence=0):   # el cuerpo en la palada: se estira, deja caer el peso, hace palanca, el barro tira de él, sale de golpe, se vence al lanzar y da un paso para no caerse
    return [q * k for q in curva([(0, pose_(0)), (.10, pose_(-5, .035, -.02, -3, -10, -3, -.02)), (.22, pose_(9, -.085, .045, 8, 14, 5, .045)), (.33, pose_(12, -.105, .055, 10, 18, 7, .05)), (.41, pose_(3 - 4 * pega, -.06 + .03 * pega, .03, 2, 2, -3)), (.47, pose_(-1 + 12 * pega, -.045 - .05 * pega, .01 + .05 * pega, -2 + 10 * pega, 2 + 12 * pega, -2 + 8 * pega)),
        (.56, pose_(-10 - 3 * pega, .02, -.045, -10, -10, -7, -.02)), (.67, pose_(-13 - 5 * vence, .03, -.07 - .05 * vence, -12, -4, -9)), (.79, pose_(-15 - 6 * vence, -.01, -.075 - .10 * vence, -14 - 8 * vence, 6, -11)), (.90, pose_(-4 + 9 * vence, -.035, -.03 - .05 * vence, -2 + 10 * vence, 6, -2 + 5 * vence)), (1, pose_(0))], u)]
def cuerpo(who, x, z, dy=0): return [round(x, 4), round(PIE[who] + dy, 4), round(z, 4)]
def tras(s, t, t0, A, B, h, n=4, d=.045, w=9): return dict(t="rastro", pts=[r3(vuela(max(t0, t - q * d), t0, t0 + 1, A, B, h)) for q in range(n - 1, -1, -1)], w=w, a=.6)
def vuela(t, a, b, A, B, h): u = lin(a, b, t); return [A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u + 4 * h * u * (1 - u), A[2] + (B[2] - A[2]) * u]
def salpica(s, t0, P, r=.2, d=.5, n=14, leng=6, sem=0, bg=0):
    u = lin(t0, t0 + d, s.t)
    if t0 <= s.t < t0 + d: (s.bg if bg else s.fx).append(dict(t="salpica", p=r3(P), r=round(r * (.55 + .5 * eo(u * 2)), 3), u=round(.12 + .85 * u, 3), n=n, leng=leng, sem=sem, a=round(1 - ss(.75, 1, u), 2)))
AGUAC = "#b9c79c"
def moja(s, t0, P, n=16, v=1.6, r=.028, r0=.05, sd=300): 
    if visto(s.t, t0, t0 + .7): s.fx.append(dict(t="agua", b=gotas(s.t, t0, P, n, sd, v, r, r0), col=AGUAC, sb=1))
# ================= el francotirador (a ras de tierra, detrás de su tocón) =================
FRF = [2.60, .22, -4.62]; FUS0 = [2.42, 1.52, -4.12]; DISP = [T_PAM, T_PA2]
def hoja_alta(t): return HOJA(t)
def gesto_fr(t):   # respira, ajusta la mira, se acomoda, se quita la lluvia… y siempre vuelve al ojo de la mira. → cuerpo, cañón (dx, dy), manos, a dónde mira
    B = [(-1, pose_(0))]; G = [(-1, [0, 0])]; M_ = []
    def ev(a, k):
        if k == "asoma":      # levanta la cabeza por encima de la mira, busca con los ojos y se vuelve a encarar
            B.extend([(a, pose_(0)), (a + .16, pose_(1.5, -.02, 0, 3, 8, 2)), (a + .42, pose_(-4, .05, -.02, -16, -40, -7)), (a + .85, pose_(-1, .055, .02, 12, -44, 3)), (a + 1.10, pose_(2, .02, .01, 8, -8, 5)), (a + 1.32, pose_(2.5, -.015, 0, 4, 7, 4)), (a + 1.6, pose_(0))]); G.extend([(a + .1, [0, 0]), (a + .5, [.02, -.05]), (a + 1.0, [-.03, -.04]), (a + 1.35, [0, .015]), (a + 1.6, [0, 0])]); M_.append((a + .3, a + 1.05, None))
        if k == "mira":      # gira la rueda de la mira con la izquierda, sin quitar el ojo
            B.extend([(a, pose_(0)), (a + .3, pose_(3, .01, .01, 4, 5, 5)), (a + .75, pose_(4.2, .0, .015, 7, 8, 7)), (a + 1.1, pose_(2.4, .012, .01, 5, 4, 4)), (a + 1.45, pose_(0))]); G.extend([(a + .3, [0, 0]), (a + .55, [.012, .02]), (a + .8, [-.012, -.012]), (a + 1.1, [.006, .01]), (a + 1.4, [0, 0])]); M_.append((a + .2, a + 1.15, "mira"))
        if k == "lluvia":      # se pasa la mano por la cara y sacude el agua
            B.extend([(a, pose_(0)), (a + .22, pose_(-3, .02, -.02, -8, -16, -5)), (a + .50, pose_(-5, .015, -.03, -14, -2, -11)), (a + .74, pose_(-2, .03, .0, 10, -14, 8)), (a + .92, pose_(-3, .03, -.01, -12, -12, -8)), (a + 1.12, pose_(1, .01, 0, 8, 2, 5)), (a + 1.4, pose_(0))]); G.extend([(a + .1, [0, 0]), (a + .4, [.0, -.06]), (a + 1.0, [.01, -.05]), (a + 1.3, [0, .012]), (a + 1.5, [0, 0])]); M_.append((a + .18, a + .72, "cara"))
        if k == "acomoda":      # cambia el codo de sitio: se echa a un lado, se hunde en los sacos y encara
            B.extend([(a, pose_(0)), (a + .25, pose_(-3, .035, -.05, -5, -6, -3)), (a + .55, pose_(4, .01, .045, 6, 3, 4)), (a + .80, pose_(5, -.035, .03, 8, 10, 6, .03)), (a + 1.15, pose_(0))]); G.extend([(a + .1, [0, 0]), (a + .35, [-.045, .03]), (a + .62, [.05, -.02]), (a + .9, [.01, -.012]), (a + 1.15, [0, 0])])
    for a, k in FR_EV: ev(a, k)
    B.sort(key=lambda q: q[0]); G.sort(key=lambda q: q[0]); return curva(B, t), curva(G, t), next((k for a, b, k in M_ if a <= t < b), None)
FR_EV = [(.75, "mira"), (T_PAM + 1.35, "lluvia"), (T_PAM + 3.4, "acomoda"), (T_PAM + 5.3, "asoma"), (T_NO + .7, "mira"), (T_SUE + .2, "lluvia"), (T_CL2 + .5, "asoma"), (T_ESC1 + .8, "acomoda"), (T_SUB + .1, "acomoda"), (T_SUB + 1.6, "asoma"), (T_HUN - .2, "mira"), (T_SEC + .1, "lluvia"), (T_TOC + .3, "acomoda"), (T_ARR - .9, "lluvia"), (T_ABZ - .1, "asoma"), (T_BRL + .75, "acomoda"), (T_LLO - .2, "asoma"), (T_LLO + 1.6, "lluvia"), (T_QUI - .1, "asoma"), (T_PLA + .9, "acomoda")]
def franco(t, s):
    FUS = [FUS0[0], FUS0[1] + .05, FUS0[2]]      # un dedo más alto: el cañón entero asoma por encima de los sacos
    A = [.2, 1.6, .5]; obj = keys_([(0, [.9, 1.5, 1.6]), (T_ALZ - .3, [.6, 1.5, 1.2]), (T_ALZ + .5, [.24, 1.74, .5]), (T_PAM + .6, [.24, 1.74, .5]), (T_PAM + 1.4, [.6, 1.5, .4]), (T_LLA, [.4, 1.5, .4]), (T_LLA + .7, [-.50, 1.58, -.45]), (T_PA2 + .7, [-.50, 1.58, -.45]), (T_PA2 + 1.6, [.8, 1.5, .4])], t)
    k = sum(math.exp(-(t - a) * 9) for a in DISP if t >= a); m = [.4, 1.4, .5]
    fijo_ = max(ss(T_ALZ - .1, T_ALZ + .3, t) * (1 - ss(T_PAM + .2, T_PAM + .5, t)), ss(T_LLA + .5, T_LLA + .9, t) * (1 - ss(T_PA2 + .2, T_PA2 + .5, t)))      # al apuntar aguanta la respiración: lo quieto da miedo
    b, g, que = gesto_fr(t); res = math.sin(t * 1.7) * (1 - .75 * fijo_); g = [g[0] + .010 * math.sin(t * .9), g[1] + .010 * res]; FUS = [FUS[0] + g[0], FUS[1] + g[1] - .012 * fijo_, FUS[2]]
    obj = [obj[0] + .10 * math.sin(t * .53) * (1 - fijo_), obj[1] - 1.2 * (g[1]) * (1 - fijo_), obj[2]]
    K = [(-9, .1, dict(foot=FRF, L=F(100, -40), R=F(60, -20), face="k_malvado", m=m))]
    for a in DISP: K += [(a, .04, dict(lean=9, head=[18, -10, 12])), (a + .10, .22, dict(lean=-4, head=[-8, -14, -6])), (a + .42, .25, dict(lean=0, head=[0, 0, 0], face="k_orgullo")), (a + 1.0, .2, dict(face="k_malvado"))]
    for a, kk in FR_EV:
        if kk == "mira": K += [(a + .12, .22, dict(L=[FUS[0] - .06, FUS[1] + .23], o=[("L", 12, 9, 13)])), (a + 1.12, .28, dict(L=F(100, -40), o=[]))]
        if kk == "lluvia": K += [(a + .08, .20, dict(L=[FRF[0] - .03, 1.90])), (a + .34, .18, dict(L=[FRF[0] - .24, 1.66])), (a + .60, .22, dict(L=F(170, 30))), (a + 1.0, .25, dict(L=F(100, -40)))]
        if kk == "asoma": K += [(a + .25, .15, dict(m=[-.7, .9, .5])), (a + .72, .15, dict(m=[1.2, .9, .5])), (a + 1.05, .15, dict(m=m))]
    K.sort(key=lambda q: q[0]); c = actua("fr", t, K); suma(c, b); suma(c, pose_(2.5 * fijo_ + .5 * res, .012 * res - .02 * fijo_, 0, 4 * fijo_, 4 * fijo_ - 3 * res, 3 * fijo_)); c["cuerpo"] = .35; c["peso"] = 0
    c["foot"][1] = round(c["foot"][1] - .03 * k, 4); s.ch.append(c)
    d = [obj[q] - FUS[q] for q in range(3)]; n = math.sqrt(sum(x * x for x in d)); p = [FUS[q] - .10 * k * d[q] / n for q in range(3)]; p[1] += .05 * k; o2 = list(obj); o2[1] += .5 * k
    s.ob.append(dict(k="fusil3", p=r3(p), mira=r3(o2), s=1.35)); boca = [FUS[q] + 1.02 * d[q] / n for q in range(3)]
    if (T_ALZ - .1 < t < T_PAM) and (t * 2.4) % 1 < .45: s.fx.append(dict(t="brillo", p=r3([FUS[0] - .02, FUS[1] + .16, FUS[2] + .5]), r=round(34 * hop(((t * 2.4) % 1) / .45), 1)))
    for a, B in zip(DISP, ([.24, 1.74, .5], [-.50, 1.58, -.45])):
        y = t - a
        if 0 <= y < .10: flare(s, a, boca, 150, .14, 6); s.ob.append(dict(k="chispa3", p=r3(boca), s=.9, o=1, nd=1)); s.fx.append(dict(t="bala", p0=r3(mix(boca, B, .15)), p1=r3(mix(boca, B, .62 + 3 * y)), w=12))
        if 0 <= y < .9: s.ob += [dict(k="humo3", p=r3([boca[0] + (H(j, 7) - .5) * .4 * eo(y), boca[1] + .5 * y + .2 * H(j, 8), boca[2]]), s=round(.18 + .5 * y, 2), o=round(.6 * (1 - y / .9), 2)) for j in range(4)]
        if 0 <= y < .16: chispa(s, a, B, 90, .16); flare(s, a, B, 120, .16, 5)
# ================= el pocero =================
X0 = -.24; Z0 = .50
DIG = [-.38, .62, 1.55]; DIG = [a for a in DIG if a + .9 < T_ALZ + .05]
DIG2 = [T_MIR + .62 + j * .92 for j in range(9)]; DIG2 = [a for a in DIG2 if a + .80 < T_NO - .05]
PEGA = {1: 1, 4: 1, 7: 1}; VENCE = {1: .6, 5: .7, 8: .4}      # paladas en las que el barro agarra la pala, y en las que se vence al lanzar
def pala_po(t):   # puño derecho, giro, tierra en las líneas 1-3
    for a in DIG + DIG2:
        if a <= t < a + .92: return palada((t - a) / .92, X0, pega=PEGA.get((DIG + DIG2).index(a), 0))
    if t < T_MIR + .62: # alza la pala cargada por encima de los sacos → le disparan → mira por el agujero
        q = keys_([(T_ALZ - .02, [X0 + .40, .30, 384]), (T_ALZ + .10, [X0 + .56, .22, 345]), (T_ALZ + .24, [X0 + .66, .34, 290]), (T_ALZ + .58, [X0 + .52, 1.20, 176]), (T_PAM, [X0 + .50, 1.25, 180]), (T_PAM + .05, [X0 + .40, 1.16, 164]), (T_PAM + .16, [X0 + .52, 1.22, 186]), (T_PAM + .30, [X0 + .50, 1.20, 178]), (T_MIR + .10, [X0 + .62, .10, 156]), (T_MIR + .46, [X0 + .60, .12, 154]), (T_MIR + .62, [X0 + .40, .30, 384])], t); q[0] += .012 * math.sin(t * 70) * math.exp(-max(0, t - T_PAM) * 6) * (t > T_PAM); return q[:2], q[2], T_ALZ - .02 < t < T_PAM
    q = keys_([(T_NO - .10, [X0 + .40, .30, 24]), (T_NO + .15, [X0 + .47, .30, 5]), (T_SUE - .10, [X0 + .54, .28, 5]), (T_SUE + .20, [X0 + .60, -.45, 8])], t); return q[:2], q[2], False
def HOJA(t): R, rr, _ = pala_po(t); return pal(R, rr) + [Z0]
PM = [.18, .47]      # donde clava el palo
PO_B = [(2.50, pose_(0)), (2.72, pose_(3, .03, .03, 4, -12, 3)), (2.98, pose_(-4, .02, -.02, -8, 8, -6)), (3.22, pose_(-5, .01, -.03, 6, 2, 5)), (3.42, pose_(2, -.02, .0, 2, 8, 2)),      # se seca la frente
    (T_ALZ + .06, pose_(5, -.10, .0, 4, 14, 3, .05)), (T_ALZ + .28, pose_(-5, -.05, -.03, -4, 2, -4)), (T_ALZ + .56, pose_(-9, .035, -.04, -8, -10, -7, -.02)), (T_ALZ + .76, pose_(-4, .02, -.02, 2, -6, 1)), (T_PAM - .02, pose_(-7, .03, -.03, -5, -8, -4)),      # la alza: dobla, tira, se vence hacia atrás para aguantar el peso
    (T_PAM + .08, pose_(-15, -.03, -.09, -16, 6, -14, .04)), (T_PAM + .26, pose_(4, -.05, -.05, 12, 10, 8)), (T_PAM + .37, pose_(-3, -.01, -.03, -4, 0, -3)), (T_MIR + .10, pose_(1, -.01, .0, 8, 0, 6)), (T_MIR + .42, pose_(-1, .0, .0, 8, 0, 6)), (T_MIR + .62, pose_(0)),
    (T_NO - .20, pose_(0)), (T_NO + .02, pose_(5, -.05, .03, 4, 12, 4)), (T_NO + .26, pose_(9, -.02, .06, 4, 0, 3)), (T_AGU - .14, pose_(7, -.035, .055, -2, 8, -3)), (T_AGU + .10, pose_(-3, .02, .01, -6, -10, -6)), (T_AGU + .42, pose_(1, .0, .02, 2, -2, 2)), (T_MAL - .26, pose_(5, -.03, .04, 6, 6, 5)), (T_MAL - .04, pose_(-9, .01, -.04, -12, -4, -9)), (T_MAL + .16, pose_(-7, -.01, -.035, -8, 2, -6)), (T_MAL + .42, pose_(8, .0, .035, 10, 0, 7)), (T_MAL + .75, pose_(4, .01, .02, 2, 4, 2)), (T_SUE - .22, pose_(-3, .03, -.01, -4, -8, -4)),
    (T_SUE + .08, pose_(6, -.15, .0, 4, 20, 5, .06)), (T_SUE + .25, pose_(9, -.16, .04, 6, 16, 5, .05)), (T_SUE + .52, pose_(-8, .03, -.03, -8, -12, -6, -.02)), (T_SUE + .80, pose_(-2, .0, .0, 2, 0, 1)),      # se agacha hasta el fondo y saca el palo
    (T_CLA - .22, pose_(-7, .05, -.03, -6, -16, -5, -.04)), (T_CLA - .05, pose_(-4, .065, -.02, -2, -14, -2, -.05)), (T_CLA + .06, pose_(10, -.10, .05, 10, 18, 6, .06)), (T_CLA + .20, pose_(6, -.05, .03, 4, 4, 3)), (T_CL2 - .10, pose_(-6, .06, -.02, -4, -16, -4, -.05)), (T_CL2 + .02, pose_(12, -.12, .06, 12, 20, 7, .06)), (T_CL2 + .24, pose_(7, -.08, .04, 5, 8, 4)), (T_CL2 + .48, pose_(-5, -.03, -.02, -6, 4, -5)), (T_CL2 + .74, pose_(4, -.01, .02, 4, -4, 3)), (T_MUE - .30, pose_(0, .02, .0, -4, -10, -4)),      # lo clava dejándose caer, lo menea para ver si aguanta
    (T_MUE + .02, pose_(3, -.05, .0, 0, 8, 2, .03)), (T_MUE + .28, pose_(-2, -.03, .0, -3, 2, -2)), (T_MUE + .55, pose_(1.5, -.035, .0, 2, 4, 2)), (T_ESC1 + .10, pose_(3, -.045, .01, 3, 5, 4)), (T_ESC1 + .7, pose_(4.5, -.05, .015, 5, 6, 7)), (T_ESC1 + 1.25, pose_(2, -.04, .0, 0, 3, 2)), (T_ESC1 + 1.8, pose_(-3, -.03, -.015, -4, 1, -5)), (T_LLA + .05, pose_(-1, -.03, .0, -1, 2, -1)), (T_LLA + .7, pose_(3, -.04, .01, 3, 4, 4)), (T_PO2 + .2, pose_(1, -.03, .0, 1, 1, 0)), (T_SAB - .04, pose_(-1, -.02, .0, -1, -12, -1)), (T_SAB + .12, pose_(2, -.055, .0, 1, 14, 1)), (T_SAB + .27, pose_(-1, -.025, .0, -1, -10, -1)), (T_SAB + .42, pose_(2, -.05, .0, 1, 13, 1)), (T_PA2 - .04, pose_(-1, -.03, .0, 0, -2, -1)), (T_PA2 + .10, pose_(3, -.09, .01, 4, 6, 4, .04)), (T_PA2 + .40, pose_(-1, -.04, .0, -2, 0, -2))]
def pocero(t, s):
    if t < T_SUE + .25:
        R, rr, tie = pala_po(t); L = pal(R, rr, d=250); u = 0; jj = 0; TD = DIG + DIG2
        for n_, a in enumerate(TD):
            if a <= t < a + .92: u = (t - a) / .92; jj = n_
            j = int(a * 100)
            salpica(s, a + .16, [pal([X0 + .42, .14], 4)[0], W0, Z0 + .12], .20, .45, 12, 5, j)
            if t >= a + .58: s.ob += terrones(t, a + .58, [X0 - .42, .52, Z0], [-2.2, 4.2, -.6], 9, 100 + j, .55, 1.0, vida=1.1)
            if VENCE.get(n_): salpica(s, a + .74, [X0 - .30, W0, Z0 + .1], .16, .45, 11, 5, j + 3)      # el paso para no caerse
        dig = u > 0; f = cuerpo("po", X0, Z0); g = T_AGU + .10
        K = [(-9, .1, dict(foot=f, L=L, R=R, face="k_chulo", m=[X0 - .5, -.5, 1])), (2.52, .22, dict(L=[X0 - .24, .80])), (2.80, .28, dict(L=[X0 - .36, .60])), (2.98, .16, dict(L=F(150, 90))), (3.16, .24, dict(L=L))]
        K += [(T_ALZ, .2, dict(face="k_contento", m=[X0 + .5, 1.8, .6], L=[X0 + .30, .20])), (T_ALZ + .40, .25, dict(L=F(120, 40))), (T_PAM + .03, .05, dict(face="k_sorpresa", L=F(210, -160))), (T_PAM + .30, .25, dict(L=F(90, 160))), (T_MIR, .15, dict(face="k_sorpresa", m=[X0 + .9, .75, 1.2])), (T_MIR + .5, .2, dict(L=L, face="k_chulo", m=[X0 - .5, -.5, 1])),
              (T_CLO, .04, dict(head=[0, 26, 5], squash=.10)), (T_CLO + .12, .25, dict(head=[0, 6, 0], squash=0)), (T_NO - .05, .2, dict(face="k_chulo", m=[X0 - .4, -.4, 1], L=[X0 + .41, .06])), (T_AGU - .16, .16, dict(L=[X0 - .06, .02])), (T_AGU + .02, .20, dict(face="k_orgullo", m="camara", L=F(170, -40))), (g + .30, .25, dict(L=F(130, 60))),
              (T_MAL - .30, .18, dict(L=[X0 - .20, .10])), (T_MAL - .10, .16, dict(L=[X0 - .50, .24], m=[X0 - .6, .1, 1])), (T_MAL + .18, .30, dict(L=[X0 + .16, .10], m=[1.5, .1, 0])), (T_MAL + .62, .3, dict(L=[X0 + .41, .06])), (T_SUE - .1, .2, dict(face="k_malvado", L=[X0 + .05, -.24], m=[.1, -.4, 1]))]
        c = actua("po", t, K, agua="A", talk=habla(t, T_NO, ult(2)), sinOnda=None); suma(c, curva(PO_B, t))
        if dig: suma(c, cava(u, jj, [1, .92, 1.08][jj % 3] * (1 if jj < len(DIG) else .70), PEGA.get(jj, 0), VENCE.get(jj, 0)))
        if t > T_CLO: suma(c, pose_(-16 * golpe(t, T_CLO, 5, 11), -.05 * hop((t - T_CLO) / .3), -.05 * golpe(t, T_CLO, 4, 9)))      # el cubazo lo dobla y sigue cavando como si nada
        if t < T_NO + .3: c["fijo"] = 1
        o = dict(k="pala", s=1.155, rr=round(rr, 1))
        if tie: o["tierra"] = 1
        if t >= T_PAM: o["agujero"] = 1
        c["oR"] = o; c["peso"] = .25 if dig else .7; s.ch.append(c)
        if t > T_SUE + .1: salpica(s, T_SUE + .12, [X0 + .2, W0, Z0 + .15], .18, .4, 12, 5, 7)
        return
    if t < T_SUB - .30:   # el palo
        x = PM[0]; fx = keys_([(T_SUE + .25, X0), (T_CLA - .1, x - .43), (T_MUE - .55, x - .43), (T_MUE - .12, x)], t); f = cuerpo("po", fx, .45); a0 = T_SUE + .25
        R = keys_([(a0, [X0 + .36, -.20]), (a0 + .30, [x + .02, .50]), (T_CLA - .16, [x + .03, .84]), (T_CLA - .05, [x + .02, .82]), (T_CLA + .05, [x, .34]), (T_CL2 - .10, [x + .02, .68]), (T_CL2, [x, .26]), (T_CL2 + .24, [x, .26]), (T_CL2 + .42, [x - .035, .27]), (T_CL2 + .62, [x + .035, .27]), (T_CL2 + .80, [x, .26])], t)
        mn = T_CL2 + .24 < t < T_CL2 + .8
        K = [(-9, .1, dict(foot=f, L=[R[0] - .02, R[1] - .36], R=R, face="k_malvado", m=[x + .1, .9, 1])), (T_CLA, .06, dict(face="k_esfuerzo")), (T_CL2 + .20, .2, dict(face="k_contento", m="camara")), (T_CL2 + .62, .3, dict(L=[fx - .20, .04])),
             (T_MUE - .16, .10, dict(face="k_malvado")), (T_MUE - .06, .16, dict(L=[x - .05, .02], R=[x + .05, .10])), (T_ESC1 - .12, .28, dict(R=[x + .40, .42], m={"dir": [.8, -.3]})), (T_ESC1 + .10, .18, dict(face="k_orgullo")), (T_ESC1 + 1.12, .10, dict(face="k_sorpresa", m={"dir": [.35, -.9]})), (T_ESC1 + .62, .3, dict(R=[x + .45, .50])), (T_ESC1 + 1.15, .25, dict(R=[x + .42, .40])), (T_ESC1 + 1.55, .22, dict(R=[x + .50, .62], m={"dir": [-.7, .2]})), (T_ESC1 + 2.05, .3, dict(R=[x + .05, .10])),
             (T_LLA - .10, .2, dict(face="k_chulo", m={"dir": [1, .05]})), (T_LLA + .45, .3, dict(L=F(120, 40))), (T_LLA + .62, .2, dict(m={"dir": [-1, .05]})), (T_PO2 + .02, .18, dict(face="k_orgullo")), (T_PO2 + .1, .3, dict(L=[x - .05, .02])), (T_SAB - .04, .16, dict(face="k_malvado", m="camara")), (T_SAB + .1, .2, dict(R=F(120, 20))), (T_SAB + .42, .2, dict(R=[x + .05, .10])), (T_PA2 + .06, .08, dict(face="k_sorpresa", m={"dir": [-.7, .3]})), (T_PA2 + .36, .12, dict(face="k_chulo", m="camara"))]
        c = actua("po", t, K, agua="A", muerde=900 if t >= T_MUE else None, oR=dict(k="palo", s=1.0, U=170, L=620, rr=round((R[0] - x) * 110, 1) if mn else 0) if t < T_MUE else None); suma(c, curva(PO_B, t)); s.ch.append(c)
        if t < T_MUE: suma(c, pose_(0, .03 * math.sin(pi * (fx - X0) / .18) ** 2 if fx != x - .43 else 0)); c["peso"] = .5
        else: c["peso"] = .22; c["cuerpo"] = .5; c["clavo"] = [x, -.30]      # el palo no se mueve: la cabeza va y viene alrededor de él
        s.b.append([x, .62, .06, .06])
        for a, r in ((T_CLA + .05, .17), (T_CL2, .22)): salpica(s, a, [x, W0, .62], r, .45, 13, 6, int(a * 9))
        if t > T_ESC1 - .1 and t < T_PA2:      # vibraciones: suben por el palo y hacen ondas
            q = (t - T_ESC1) * 1.9 % 1; s.fx.append(dict(t="temblor", p=[x, round(.12 + .02 * math.sin(t * 60), 3), .62], r=round(52 + 16 * q, 1))); s.fx.append(dict(t="temblor", p=[x, round(W0 + (.30 * q), 3), .62], r=round(20 + 8 * q, 1)))
        return
    if t >= C2 or t < C1: barrilero(t, s)
# ---- barril: al trasluz, lo hunde, se mete, cava, toc
def barril(t):   # centro y giros del barril
    if t < T_ENF + .7: return [.52, WA(t) + .25, -4.9], [.12 + .05 * math.sin(t * 1.4), .4, .10 + .05 * math.sin(t * 1.1)]
    if t < T_HUN: # lo levanta en horizontal: se ve al trasluz
        u = ss(T_BAR - .55, T_BAR + .10, t); w = .03 * math.sin((t - T_BAR) * 9) * (t > T_BAR); y = keys_([(T_BAR - .62, -.62), (T_BAR + .12, .74), (T_BAR + .3, .66), (T_HUN - .14, .70), (T_HUN, .86)], t); return [w, y, 1.00], [pi / 2 * (1 if t < T_HUN - .12 else 1 - .3 * ss(T_HUN - .12, T_HUN, t)), 0, w * 1.5]
    if t < T_HUN + .20: u = lin(T_HUN, T_HUN + .20, t); e = u * u; return [0, .86 + (BARY - .86) * e, 1.0 - .25 * e], [pi / 2 * .7 * (1 - ss(0, .7, u)), 0, 0]
    k = 0
    if t < T_POP:
        for a in T_ROM: k += golpe(t, a, 14, 60) * .015
        k += golpe(t, T_HUN + .2, 9, 26) * .03; T = lin(T_TIR - .1, T_TIR + .15, t) * (t < T_POP); q = keys_([(T_TIR - .06, 0), (T_TIR + .14, .05), (T_TIR + .34, .062), (T_TIR + .50, .012), (T_TIR + .68, .055), (T_POP - .08, .105), (T_POP, .13)], t) + .006 * T * math.sin(t * 58); return [.012 * T * math.sin(t * 47), BARY + k + q, .75], [0, 0, .015 * T * math.sin(t * 41)]
    y = t - T_POP; w = max(WA(t), -.95)      # ¡fuuum!: sale disparado, cae y navega
    if y < .62: p = vuela(t, T_POP, T_POP + .62, [0, BARY, .75], [.62, W1 - .02, -.95], .78); return p, [-.5 * hop(y / .62), 0, -1.9 * y / .62 * .28 - .25 * hop(y / .62)]
    a = (y - .62); return [.62 - .10 * ss(0, 1.4, a), max(w + .12 + .05 * math.sin(a * 7), -.95 + .74 - .10), -.95 - .35 * ss(0, 1.5, a)], [.10 * math.sin(a * 5) * (1 - ss(1, 1.6, a)), a * .5, (-.53 + .30 * ss(0, .4, a) + .10 * math.sin(a * 6)) * (1 - .7 * ss(1.1, 1.6, a))]
CAV = [T_SEC - .30 + .78 * j for j in range(6)]; CAV = [a for a in CAV if a + .7 < T_TOC + .02]
def barrilero(t, s):
    if t < T_DEN:   # con el barril delante, la cara asomando por el agujero
        fy = -1.0 + .10 * ss(T_SUB - .3, T_SUB + 1.2, t); q = barril(t)[0]; f = [min(.08, q[0]) * .8, fy + .10 * ss(T_BAR - .2, T_BAR + .1, t), .16]; r = RB + .02; y = q[1]
        K = [(-9, .1, dict(foot=f, L=[f[0] - .5, .1], R=[f[0] + .5, .1], face="k_malvado", m=[0, .2, 2])), (T_BAR - .62, .2, dict(L=[f[0] - .34, .0], R=[f[0] + .34, .0], lean=0, squash=.08, face="k_esfuerzo", head=[0, 10, 0])), (T_BAR - .30, .22, dict(squash=0, head=[0, 0, 0], L=[f[0] - r, y], R=[f[0] + r, y], face="k_esfuerzo")), (T_BAR + .10, .15, dict(face="k_contento", m="camara", head=[0, -6, 0], o=[("h", 6, 0, 9)])), (tw(6, "sin") - .05, .12, dict(face="k_guino", head=[10, 0, 9], o=[])), (T_HUN - .22, .12, dict(face="k_esfuerzo", head=[0, -8, 0])), (T_HUN, .12, dict(L=[-.45, .46], R=[.45, .46], squash=.10, lean=0, face="k_esfuerzo")), (T_HUN + .25, .15, dict(face="k_contento", squash=0, m="camara"))]
        c = actua("po", t, K, agua="A", fijo=1 if t < T_HUN + .1 else None); suma(c, curva([(T_SUB, pose_(0)), (T_SUB + .5, pose_(4, .02, .03, 5, -10, 4)), (T_SUB + 1.0, pose_(-4, -.01, -.03, -6, -4, -5)), (T_BAR - .85, pose_(2, .03, .0, 2, -8, 2)), (T_BAR - .55, pose_(6, -.15, .02, 4, 14, 3, .05)), (T_BAR - .38, pose_(3, -.13, .01, 0, 10, 0, .05)), (T_BAR - .10, pose_(-8, .02, -.04, -6, -10, -5, -.03)), (T_BAR + .12, pose_(-5, .05, -.02, -2, -12, -2, -.03)), (T_BAR + .38, pose_(5, -.02, .03, 6, 2, 5)), (T_BAR + .68, pose_(-4, .01, -.03, -6, -2, -5)), (T_BAR + .98, pose_(3, .0, .02, 4, 0, 3)), (T_HUN - .16, pose_(-3, .07, -.01, -2, -14, -2, -.04)), (T_HUN + .02, pose_(4, -.03, .0, 2, 8, 2, .03)), (T_HUN + .16, pose_(3, -.13, .0, 2, 18, 2, .06)), (T_HUN + .36, pose_(-4, .02, -.01, -4, -8, -4)), (T_DEN - .10, pose_(2, -.08, .0, 2, 10, 2, .06)), (T_DEN, pose_(0, -.02, 0))], t)); c["peso"] = .6      # lo busca bajo el agua, se agacha, tira, se vence con el peso y lo hunde echándose encima
        s.ch.append(c); [salpica(s, T_BAR - .42 + .06 * j, [x_, W1, 1.55], .26, .55, 14, 6, 21 + j) for j, x_ in enumerate((-.45, .45, 0))]; moja(s, T_HUN + .16, [0, W1, .9], 30, 2.4, .024, .66, 71)
        for j, (dx, r_) in enumerate(((-.62, .34), (.62, .34), (0, .42))): salpica(s, T_HUN + .13 + .03 * j, [dx, W1, 1.10 + .2 * (j == 2)], r_, .6, 18, 7, j + 2)
        return
    if t < T_VER + .4:
        u = lin(T_DEN, T_DEN + .36, t); hx, hz = 0, .62; prof = -.95 - .15 * ss(T_SEC - .2, T_TOC - .1, t); ph = prof + .44
        if u < 1: f = [0, -.88 - .07 * u + 1.02 * hop(u) ** .8, .16 + (hz - .16) * u]
        else: f = [hx, prof, hz]
        rr = 0; R = [.36, ph + .52]; tie = 0; w = 0
        for a in CAV:
            if a <= t < a + .78: w = (t - a) / .78; wj = CAV.index(a); k = palada(w, -.02, pega=wj % 2); R = [k[0][0] * .92, k[0][1] + ph + .53]; rr = k[1]; tie = .28 < w < .66
            if t >= a + .50: s.ob += terrones(t, a + .50, [-.30, .62, .70], [-1.5, 3.0, .2], 10, 400 + int(a * 50), .6, 1.0, vida=1.0)
        if not w and t < T_TOC + 9 and t > T_SEC - .32:
            tc = [T_TOC, T_TOC + .30, T_TOC + .52]; y = ph + .52
            if t > T_TOC - .3: y = keys_([(T_TOC - .3, ph + .86), (T_TOC - .08, ph + .92), (T_TOC, ph + .50), (T_TOC + .16, ph + .66), (T_TOC + .30, ph + .50), (T_TOC + .42, ph + .60), (T_TOC + .52, ph + .50), (T_MAD - .42, ph + .52), (T_MAD - .20, ph + .84), (T_MAD - .06, ph + .50), (T_MAD + .08, ph + .64), (T_MAD + .20, ph + .50)], t)
            R = [.42, y]; rr = -8 if t > T_TOC - .2 else 24 - 32 * ss(T_TOC - .3, T_TOC - .15, t)
        K = [(-9, .1, dict(foot=f, L=F(150, -160), R=F(105, 60), face="k_contento")), (T_DEN + .30, .06, dict(squash=.14)), (T_DEN + .42, .2, dict(squash=0, face="k_chulo", m=[0, -.6, 1.2])), (T_DEN + .30, .22, dict(L=[R[0] - .22, R[1] - .10], R=R)), (T_TOC - .02, .05, dict(head=[0, 10, 0], squash=.05)), (T_TOC + .06, .12, dict(face="k_sorpresa", head=[0, -8, 0], squash=-.03, m=[.2, -.7, .8])), (T_TOC + .62, .22, dict(m=[.4, -.8, .8])), (T_MAD - .22, .14, dict(lean=0, head=[0, -8, 0], face="k_malvado")), (T_MAD - .06, .05, dict(head=[0, 12, 0], squash=.05)), (T_MAD + .34, .18, dict(face="k_contento", squash=0, lean=5, head=[6, 6, 8], m="camara"))]
        c = actua("po", t, K); c["zBias"] = .2; dl = w and .1
        if w: suma(c, cava(w, wj, .72, wj % 2)); c["peso"] = .3
        suma(c, curva([(T_DEN + .30, pose_(0)), (T_DEN + .42, pose_(4, -.09, .0, 4, 16, 4, .05)), (T_DEN + .60, pose_(-3, .02, .0, -4, -6, -3)), (T_SEC - .22, pose_(0)), (T_TOC - .34, pose_(0)), (T_TOC - .10, pose_(-5, .05, -.01, -4, -14, -4, -.03)), (T_TOC + .03, pose_(7, -.06, .01, 6, 14, 5, .04)), (T_TOC + .16, pose_(-3, .0, .0, -4, -10, -4)), (T_TOC + .30, pose_(4, -.03, .0, 3, 8, 3)), (T_TOC + .42, pose_(0, -.005, 0, -2, -4, -2)), (T_TOC + .54, pose_(4, -.035, .0, 4, 8, 4)), (T_TOC + .85, pose_(-7, -.11, -.03, -8, 16, -10, .03)), (T_TOC + 1.10, pose_(-10, -.13, -.04, -10, 20, -14, .03)), (T_MAD - .20, pose_(-6, .05, -.01, -5, -14, -5, -.03)), (T_MAD - .05, pose_(7, -.06, .01, 6, 14, 5, .04)), (T_MAD + .10, pose_(-2, .0, .0, -2, -6, -2)), (T_MAD + .22, pose_(4, -.035, .0, 3, 8, 3)), (T_MAD + .50, pose_(-3, .01, -.01, -4, -6, -4)), (T_MAD + .8, pose_(2, .0, .01, 3, 0, 3))], t))      # escucha con el cuerpo entero echado hacia la madera
        if t >= T_DEN: o = dict(k="pala", s=1.03 if t < T_TOC - .3 else .92, rr=round(mix([12], [rr], ss(T_DEN + .26, T_DEN + .46, t))[0], 1), agujero=1); tie and o.update(tierra=1); c["oR"] = o; c["fijo"] = 1 if t > T_DEN + .5 else None
        if u < 1: k = hop(u) ** .6; c["legIK"] = dict(hip=[0, 0], L=[round(-90 * k), round(-330 * k)], R=[round(70 * k), round(-300 * k)], rotL=round(25 * k), rotR=round(-25 * k), kneeOut=.6)
        s.ch.append(c)
        for a in (T_TOC, T_TOC + .30, T_TOC + .52, T_MAD - .06, T_MAD + .20):
            if visto(t, a, a + .22): p = pal([.42, ph + .50], -8, .92, d=640); s.fx.append(dict(t="temblor", p=[p[0] - .20, p[1] - .06, .52], r=round(54 + 120 * (t - a), 1))); s.fx.append(dict(t="polvo", p=[p[0] - .20, p[1] - .06, .52], r=round(20 + 90 * (t - a), 1), col="222,190,140"))
        return
    if t < C2:   # visto en la maqueta: abajo del todo, con la oreja pegada a la madera
        f = [0, -1.66, .70]; c = actua("po", t, [(-9, .1, dict(foot=f, L=F(90, 200), R=[.42, -.60], face="k_sorpresa", m=[0, -3, .8], o=[("h", 3, 4, 7)])), (T_ENE, .3, dict(face="k_malvado", lean=8, head=[6, 10, 10])), (T_VOL, .2, dict(face="k_miedo", lean=-3, head=[0, -8, 0], m=[.2, -2.9, .9]))]); suma(c, curva([(T_VER, pose_(0)), (T_DEB, pose_(5, -.05, .02, 6, 12, 8)), (T_TUN, pose_(8, -.07, .03, 10, 16, 13)), (T_ENE, pose_(3, -.02, .01, 2, 4, 3)), (T_MES, pose_(6, -.06, .02, 8, 12, 10)), (T_CAV + .5, pose_(-3, .0, -.01, -4, -4, -5)), (T_VOL - .1, pose_(4, -.05, .02, 6, 10, 8)), (T_VOL + .25, pose_(-6, .02, -.03, -8, -10, -8)), (T_AIR + .2, pose_(3, -.03, .0, 4, 4, 5)), (C1, pose_(-2))], t)); c["zBias"] = .12; c["oR"] = dict(k="pala", s=.92, rr=-8, agujero=1); s.ch.append(c); return
    # ---- C2: rompe las cuatro tablas, sale de un salto, se abraza por fuera y tira
    n = sum(t >= a for a in T_ROM)
    if t < T_SAL + .02:
        base = -1.60; f = [0.0, base, .70]
        K0 = [(C2 - .1, base + .78)]
        for a in T_ROM: K0 += [(a - .10, base + 1.02), (a, base + .50), (a + .06, base + .56)]
        y = keys_(K0, t); hz = [.36, .62, .88, 1.14][min(3, n)]
        K = [(-9, .1, dict(foot=f, L=[.02, y - .10], R=[.16, y], face="k_esfuerzo", m=[0, -2.4, 1]))]
        for j, a in enumerate(T_ROM): K += [(a - .12, .10, dict(squash=-.06, y=.05 + .10 * (j == 3), head=[0, -10, 0])), (a, .05, dict(squash=.10, y=0, head=[0, 14, 0])), (a + .07, .06, dict(squash=0, head=[0, 0, 0], face="k_sorpresa" if j < 3 else "k_miedo", m=[.1, -3, 1]))]
        B = [(C2, pose_(0)), (C2 + .5, pose_(4, -.03, .015, 5, 6, 5)), (C2 + 1.0, pose_(-4, -.02, -.015, -5, 4, -5)), (T_MEC, pose_(3, -.05, .01, 5, 12, 6)), (T_MEC + .30, pose_(-4, .02, -.02, -8, -12, -6)), (T_ROM[0] - .34, pose_(2, -.07, .01, 3, 8, 3, .04))]      # huele la mecha, se alarma, coge impulso
        for j, a in enumerate(T_ROM): sg_ = 1 if j % 2 else -1; q_ = 1 + .3 * (j == 3); B += [(a - .11, pose_(-6 * sg_, .06 * q_, -.03 * sg_, -5 * sg_, -16, -5 * sg_, -.05)), (a + .02, pose_(8 * sg_ * q_, -.10 * q_, .035 * sg_, 9 * sg_, 18, 6 * sg_, .07))]
        c = actua("po", t, K, fijo=1); suma(c, curva(B, t)); c["zBias"] = .12; c["peso"] = .3; c["oR"] = dict(k="pala", s=.90, rr=round(curva([(q[0], [-1.4 * q[1][0]]) for q in B], t)[0], 1), agujero=1); s.ch.append(c); return
    if t < T_FUE:
        u = lin(T_SAL, T_FUE, t); p = [-.92 * ss(.25, .95, u), -1.60 + .65 * ss(.1, 1, u) + 1.36 * hop(u ** 1.12), .70 + .80 * ss(.2, .7, u)]
        c = actua("po", t, [(-9, .1, dict(foot=p, L=F(60, 330), R=F(60, 330), face="k_miedo", squash=.10, m=[-.9, 0, 2])), (T_SAL + .02, .20, dict(L=F(200, -330), R=F(200, -330), squash=-.10)), (T_SAL + .24, .1, dict(o=[("L", 30, 40, 26), ("R", 30, -40, 26)]))]); c.update(zBias=.3, noCast=1, rot=round(-14 * hop(u), 1), legIK=dict(hip=[0, -20], L=[-70, -120], R=[80, -60], rotL=20, rotR=-20)); c["oR"] = dict(k="pala", s=.92, rr=round(-20 + 50 * u, 1), agujero=1); s.ch.append(c); return
    mq = t < T_CAMB; f0 = [-.90, -.95, 1.50] if mq else [-.69, -.93, .98]; T = lin(T_TIR - .1, T_TIR + .12, t)
    if t < T_POP:
        b = barril(t)[0]; gx = .30 if mq else .02 + .12 * ss(T_TIR - .14, T_TIR + .06, t)
        K = [(-9, .1, dict(foot=f0, L=F(120, 100), R=F(190, -300), face="k_miedo", squash=.12, m=[0, -1, 1])), (T_FUE - .01, .13, dict(R=F(100, 240))), (T_FUE + .08, .2, dict(squash=0)), (T_ABZ - .08, .18, dict(face="k_malvado", L=[-.46 + gx + (0 if mq else .26), .20], lean=0, head=[0, 0, 0], m=[0, .3, 1])), (T_ABZ + .02, .16, dict(R=[-.22 + gx + (0 if mq else .26), .38])), (T_BRL + .1, .2, dict(m="camara", face="k_malvado")),
             (T_TIR - .14, .12, dict(face="k_esfuerzo")), (T_TIR, .14, dict(lean=0, squash=0, head=[0, 0, 0], L=[-.46 + gx, b[1] + .46], R=[-.18 + gx, b[1] + .64])), (T_TIR + .40, .10, dict(face="k_dolor")), (T_TIR + .60, .10, dict(face="k_esfuerzo")), (T_POP - .24, .08, dict(face="k_sorpresa", m=[0, .2, .9]))]
        c = actua("po", t, K, agua="A"); hv = curva([(T_FUE, pose_(-4, -.13, .02, -6, 16, -5, .06)), (T_FUE + .16, pose_(7, -.02, .03, 8, -4, 7)), (T_ABZ - .02, pose_(-3, .03, -.03, -4, -8, -3)), (T_ABZ + .14, pose_(9, -.05, .06, 10, 8, 8, .03)), (T_BRL, pose_(6, -.03, .05, 4, 4, 4)), (T_BRL + .36, pose_(9, -.06, .06, 8, 10, 7)), (T_TIR - .16, pose_(12, -.12, .07, 10, 16, 9, .05)), (T_TIR + .12, pose_(-8, .03, .0, -8, -14, -9, -.03)), (T_TIR + .34, pose_(-8, .04, .02, -8, -10, -9, -.03)), (T_TIR + .50, pose_(6, -.07, .08, 8, 14, 7, .04)), (T_TIR + .66, pose_(-8, .02, .04, -8, -14, -8, -.03)), (T_POP - .12, pose_(-11, .06, .05, -10, -18, -12, -.05)), (T_POP, pose_(-12, .07, .05, -11, -20, -13, -.05))], t); suma(c, hv); c["peso"] = .4; c.update({} if mq else dict(zBias=.85)); mq and t < T_FUE + .20 and c.update(oR=dict(k="pala", s=.92, rr=round(24 - 40 * lin(T_FUE, T_FUE + .2, t), 1), agujero=1))      # primer tirón, le resbala, coge aire y tira con todo
        s.ch.append(c); salpica(s, T_FUE - .02, [-.9, W1, 1.62], .20, .5, 16, 7, 5); salpica(s, T_FUE + .03, [-.50, W1, 1.62], .15, .42, 12, 6, 9); return
    y = t - T_POP; b, r_ = barril(t); h = y < .62; e = ss(0, .25, y)      # va agarrado al barril: vuela con él y luego navega
    q = [b[0] - .62 + .30 * ss(.5, .9, y), b[1] - 1.16 + (.10 if h else 0), b[2] + .18 - .62 * ss(.45, .75, y)]; q = mix(f0, q, e); q[0] += .16 * ss(-.02, .10, y) * (1 - ss(.35, .75, y)); gr = max(q[1], -.93)
    K = [(-9, .1, dict(foot=[q[0], gr, q[2]], L=mix([b[0] - .32, b[1] + .46], [b[0] - .40, b[1] + .30], ss(.3, .6, y)), R=mix([b[0] - .04, b[1] + .64], [b[0] + .10, b[1] + .52], ss(.3, .6, y)), face="k_sorpresa", m=[0, 0, .8])), (T_POP + .62, .05, dict(squash=.10)), (T_POP + .70, .2, dict(squash=0, face="k_carcajada", L=[b[0] - .30, b[1] + .62], R=[b[0] + .62, b[1] + 1.10], o=[("R", 40, 20, 12), ("h", 5, 6, 10)]))]
    c = actua("po", t, K, agua="A" if not h else None); c.update(rot=round(-26 * hop(y / .62) * ss(0, .22, y), 1) if h else 0)
    if h: c.update(zBias=round(.85 * (1 - ss(.36, .58, y)), 3), noCast=1, legIK=dict(hip=[0, 0], L=[-150, -70 + 40 * math.sin(t * 20)], R=[-40, -90 - 40 * math.sin(t * 20)], rotL=20, rotR=20))
    suma(c, [v * (1 - ss(0, .22, y)) for v in pose_(-12, .07, .05, -11, -20, -13, -.05)])
    s.ch.append(c)
    salpica(s, T_POP + .60, [.55, W1, -.55], .42, .6, 20, 8, 3, bg=1)
# ================= el sargento =================
def cubo_sg(t):   # achica: hunde el cubo y lo vacía por encima del parapeto de la derecha
    u = (t * .62 + .15) % 1; return u, keys_([(0, [.98, .20, 0]), (.22, [.90, -.12, 14]), (.36, [.90, -.06, 0]), (.54, [1.07, .42, 4]), (.62, [1.15, .62, -14]), (.70, [1.26, .82, -112]), (.79, [1.27, .74, -128]), (.89, [1.32, .40, -60]), (1, [.98, .20, 0])], u)
def achica(u): return curva([(0, pose_(0)), (.10, pose_(4, -.03, .02, 6, 8, 4)), (.24, pose_(12, -.13, .05, 12, 18, 7, .05)), (.36, pose_(10, -.14, .04, 8, 12, 5, .05)), (.46, pose_(-2, -.07, .0, -4, 2, -4, .02)), (.60, pose_(-8, .03, -.04, -8, -10, -7, -.02)), (.71, pose_(10, .05, .05, 12, -6, 9, -.03)), (.80, pose_(14, -.01, .08, 14, 6, 11)), (.90, pose_(5, -.02, .04, -4, 6, -3)), (1, pose_(0))], u)      # se agacha a llenar, tira del peso con las piernas, lo echa por encima del borde y el cubo se lleva el cuerpo
SG_B = [(T_CLO - .60, pose_(0)), (T_CLO - .42, pose_(8, -.07, .06, 6, 10, 6, .04)), (T_CLO - .26, pose_(12, -.03, .08, 4, -4, 8)), (T_CLO - .14, pose_(-14, .03, -.06, -12, -4, -10, -.03)), (T_CLO + .06, pose_(-17, -.05, -.12, -14, 10, -12)), (T_CLO + .34, pose_(-5, -.02, -.07, 4, 0, 3)), (T_AHO - .34, pose_(2, -.05, -.02, 2, 10, 2, .03)),      # el cubo: coge impulso hacia atrás, lo lanza con todo el cuerpo y da un paso para no irse detrás
    (T_AHO - .02, pose_(-3, .05, -.02, -4, -18, -5, -.04)), (T_AHO + .22, pose_(3, -.02, .01, 5, 4, 5)), (T_AHO + .40, pose_(-3, .035, -.01, -5, -12, -5)), (T_TU - .22, pose_(6, -.03, .04, 6, 4, 5)), (T_TU + .02, pose_(-13, -.01, -.09, -14, 4, -11)), (T_TU + .26, pose_(-7, .0, -.06, -4, 0, -4)), (T_TU + .46, pose_(-12, -.03, -.09, -10, 8, -9)), (T_HON - .20, pose_(3, -.05, -.01, 2, 8, 2, .03)), (T_HON - .04, pose_(-2, .045, -.02, -4, -14, -4, -.04)),
    (T_HON + .07, pose_(17, .0, .08, 20, -10, 15)), (T_HON + .26, pose_(9, -.05, .13, 6, 8, 5, .03)), (T_HON + .50, pose_(-4, -.02, .09, -8, 6, -6)), (T_HON + .85, pose_(3, -.01, .05, 4, 8, 4)), (T0[2] + .30, pose_(-3, .0, .02, -6, 0, -6)), (T0[2] + .62, pose_(5, -.01, .03, 10, 4, 8)), (T_NO + .10, pose_(-1, .0, .01, -2, 2, -3)), (T_AGU, pose_(-6, -.01, -.03, -8, 2, -6)), (T_MAL + .06, pose_(-3, .0, .0, 2, 0, 2)), (T_MAL + .34, pose_(7, -.01, .04, 10, -2, 8)), (T_MAL + .85, pose_(-2, -.02, .0, -3, 6, -3)),
    (T_SUE + .4, pose_(3, .0, .0, 3, 2, 3)), (T_CLA - .10, pose_(-5, .01, -.03, -4, 2, -5)), (T_CLA + .12, pose_(6, .05, .05, 4, -14, 4, -.03)), (T_CLA + .40, pose_(1, -.03, .03, 0, 4, 1)), (T_CL2 + .10, pose_(5, .03, .05, 4, -10, 4)), (T_CL2 + .55, pose_(-5, -.03, -.03, -8, 8, -6)), (T_MUE - .02, pose_(-10, -.05, -.06, -12, 12, -9)), (T_MUE + .22, pose_(4, .02, .04, 8, -12, 7)), (T_MUE + .60, pose_(-2, -.01, .0, -2, 0, -2)), (T_ESC1 + .35, pose_(-9, -.05, -.05, -10, 6, -10)), (T_ESC1 + .95, pose_(-6, -.03, -.03, -6, 2, -6)), (T_ESC1 + 1.45, pose_(-10, -.06, -.05, -12, 8, -11)), (T_LLA - .15, pose_(3, .0, .02, 4, 4, 3)),
    (T_LLA + .7, pose_(-2, -.02, .0, -2, 8, -2)), (T_PO2 + .1, pose_(4, -.03, .02, 6, 10, 6)), (T_SAB, pose_(-4, -.02, -.02, -6, 6, -6)), (T_PA2 + .06, pose_(0, .0, .0)), (T_PA2 + .22, pose_(6, -.20, .03, 6, 20, 5, .05)), (T_PA2 + .50, pose_(3, -.15, .02, -4, 12, -4, .03)), (T_ENF + .6, pose_(0, -.05, 0))]
def sargento(t, s):
    if t < T_CLO + .5:
        x, z = keys_([(T0[1] - .6, [.86, -1.20]), (T0[1] + .25, [.54, -.40])], t); f = cuerpo("sg", x, z); u, k = cubo_sg(t); R = [k[0] + x - .86, k[1]]; rr = k[2]; tira = T_CLO - .22
        if t < tira: 
            w = ss(T0[1] - .55, T0[1] - .25, t); g = keys_([(T0[1] - .3, [x + .42, .52, 0]), (tira - .20, [x + .62, .86, 40]), (tira, [x + .36, .92, -40])], t); R = mix(R, g[:2], w); rr += (g[2] - rr) * w
        else: R = [x + .36, .92]
        ll = ss(.02, .14, u) * (1 - ss(.66, .74, u)); LL = mix([R[0] - .17, R[1] - .10 - .26 * ss(tira - .55, tira - .42, t)], [x + .20, .40], ss(tira - .30, tira - .18, t)) if tira - .55 < t else [R[0] - .16, R[1] - .10]      # la izquierda ayuda por debajo cuando pesa
        K = [(-9, .1, dict(foot=f, L=LL, R=R, face="k_esfuerzo" if 0 else "k_preocupado", m=[x + .3, .2, 1])), (T_PAM + .10, .08, dict(face="k_sorpresa", head=[0, 18, 0], squash=.10, y=-.15, m=[-.2, 1.7, .5])), (T_PAM + .58, .3, dict(y=0, squash=0, head=[0, 0, 0])), (T0[1] - .1, .2, dict(face="k_rabia", m=[X0, .4, .5])), (tira - .02, .10, dict(L=F(190, 40))), (tira + .01, .08, dict(R=[x + .34, .46])), (tira + .09, .13, dict(R=[x - .42, .44])), (tira + .30, .22, dict(R=F(120, 90), L=F(110, 120)))]
        c = actua("sg", t, K, agua="A", moj=1.0, oR=dict(k="cubo", s=1.15, rr=round(rr, 1), **({"agua": 1} if (.30 < u < .64 and t < T0[1] - .4) or T0[1] - .4 <= t else {})) if t < tira else None); suma(c, curva(SG_B, t)); suma(c, achica(u), 1 - ss(T0[1] - .75, T0[1] - .45, t)); vadea(c, math.hypot(x - .86, z + 1.2)); c["peso"] = .35; s.ch.append(c)
        if t < T0[1] - .4 and .62 < u < .90: v = (u - .62) / .62 * 1.0; s.fx.append(dict(t="agua", b=[r3([1.30 + .9 * q + .5 * v * H(j, 5), .78 + .5 * q - 4 * q * q + .1 * H(j, 6), z + .1 * H(j, 7), .045 * (1 - v * .6) * (.6 + H(j, 8)), .9, .5 - 8 * q]) for j in range(16) for q in [max(0, v * .9 - .012 * j)] if q > 0], col=AGUAC, sb=1))
        return
    if t < T_SUB - .3:
        x = .54; z = keys_([(T_NO, -.40), (T_NO + 1.2, -.78), (T_LLA - .2, -.78), (T_LLA + .6, -2.4)], t); x = keys_([(T_SUE, .54), (T_CLA, .86), (T_LLA - .2, .90), (T_LLA + .6, .42)], t); f = cuerpo("sg", x, z); hab = habla(t, tw(1, "nos"), ult(1))
        K = [(-9, .1, dict(foot=f, L=F(110, 120), R=F(120, 90), face="k_rabia", m=[X0, .4, .5])), (T_AHO - .32, .16, dict(L=F(60, 160), R=F(60, 160))), (T_AHO - .12, .15, dict(L=[x - .44, .80], R=[x + .46, .84])), (T_AHO + .10, .14, dict(L=[x - .36, .56], R=[x + .40, .58])), (T_AHO + .28, .14, dict(L=[x - .46, .84], R=[x + .45, .78])),
             (T_TU - .26, .16, dict(L=[x - .16, .52], R=F(110, 60))), (T_TU - .06, .13, dict(L=[x - .62, .44])), (T_TU + .22, .12, dict(L=[x - .46, .50])), (T_TU + .36, .12, dict(L=[x - .64, .34])), (T_HON - .24, .13, dict(R=F(110, 40), L=F(110, 40))), (T_HON - .10, .10, dict(R=F(170, -280), L=F(160, -260))),
             (T_HON + .02, .05, dict(face="k_sorpresa", L=F(210, -140), R=F(200, -90))), (T_HON + .3, .25, dict(face="k_triste", L=F(90, 190), R=F(80, 230), m="camara")), (T0[2] + .10, .22, dict(face="k_preocupado", R=[x - .10, .50])), (T0[2] + .36, .20, dict(R=[x + .20, .36])), (T0[2] + .62, .16, dict(R=F(190, 60))), (T_NO + .02, .24, dict(R=F(70, 230), m=[-.5, .3, .6])), (T_AGU + .05, .25, dict(L=F(140, 60), R=F(150, 40))), (T_MAL + .1, .2, dict(face="k_sorpresa", m=[1.4, .2, .3])), (T_MAL + .22, .18, dict(R=F(190, -40), L=F(120, 110))), (T_MAL + .7, .3, dict(face="k_preocupado", m="camara", L=F(70, 220), R=F(60, 240))),
             (T_SUE + .35, .3, dict(L=[x - .14, .30], m=[0, .1, .6])), (T_CLA + .02, .1, dict(face="k_sorpresa", m=[0, .3, .5], L=F(190, -60), R=F(180, -20))), (T_CLA + .5, .25, dict(L=F(100, 160), R=F(100, 160))), (T_MUE - .05, .2, dict(face="k_preocupado", R=[x + .20, .10])), (T_MUE + .16, .10, dict(face="k_sorpresa", L=F(150, 40))), (T_ESC1 + .1, .3, dict(face="k_preocupado", L=[x - .24, .66])), (T_ESC1 + .95, .3, dict(L=[x - .30, .58])), (T_ESC1 + 1.35, .25, dict(L=[x - .24, .70])), (T_LLA - .2, .3, dict(face="k_triste", L=F(70, 200), m=[0, .4, .5])), (T_PO2 - .1, .3, dict(L=[x - .06, .62])), (T_SAB - .1, .3, dict(L=F(80, 190))), (T_PA2 + .13, .1, dict(face="k_miedo", L=F(130, -330), R=F(120, -330))), (T_PA2 + .45, .25, dict(L=F(150, -280), R=F(100, -340)))]
        c = actua("sg", t, K, agua="A", moj=1.8, talk=hab); suma(c, curva(SG_B, t)); vadea(c, math.hypot(x - .54, z + .40) if t < T_LLA - .3 else z, 1.1); c["peso"] = .7; s.ch.append(c); return
    if t < T_VER + .4 or C2 <= t < T_CAM:
        x, z = (.86, -.70) if t < C2 else (.98, 1.68) if t < T_CAMB else (.90, -1.75); f = cuerpo("sg", x, z, .02 if t < T_POP else keys_([(T_POP + .3, .02), (T_POP + SECA * .7, 0)], t)); d = T_HUN + .30
        if t < C2: K = [(-9, .1, dict(foot=f, L=F(150, -140), R=F(150, -140), face="k_miedo", m=[0, .4, 1], head=[0, -8, 0], o=[("L", 16, 10, 7), ("R", 16, -10, 7)])), (T_BAR + .1, .2, dict(face="k_sorpresa", L=F(80, 100), R=F(80, 100), o=[])), (d - .06, .06, dict(face="k_dolor", lean=9, head=[14, -10, 10], L=F(200, -200), R=F(190, -180))), (d + .25, .25, dict(face="k_preocupado", lean=0, head=[0, 4, 0], L=[x - .34, .40], R=F(70, 200), m=[0, .4, .7])), (T_SEC - .05, .2, dict(face="k_sorpresa", lean=-10, head=[-10, 14, -8], L=[x - .26, .50], m=[0, 0, .7]))] + [q for j, a in enumerate(CAV) for q in ((a + .74, .05, dict(head=[6, -8, 8], face="k_dolor")), (a + .92, .15, dict(head=[-6, 8, -4], face="k_sorpresa")))] + [(T_TOC + .02, .1, dict(face="k_sorpresa", lean=-13, head=[-12, 12, -9], m=[0, -.5, .7]))]
        elif t < T_CAMB: K = [(-9, .1, dict(foot=f, L=F(90, 90), R=F(90, 90), face="k_preocupado", m=[0, 0, 1])), (T_ROM[0] + .05, .1, dict(face="k_sorpresa", head=[0, -8, 0])), (T_ROM[2], .1, dict(face="k_miedo", L=F(150, -200), R=F(150, -200), o=[("L", 14, 20, 14), ("R", 14, -20, 14)]))]
        else: K = [(-9, .1, dict(foot=f, L=F(120, -40), R=F(120, -40), face="k_preocupado", m=[-.3, .3, 1])), (T_TIR + .05, .15, dict(face="k_miedo", L=[x - .16, .52], R=[x + .16, .52], head=[0, 6, 0])), (T_POP + .05, .06, dict(face="k_sorpresa", L=F(210, -330), R=F(200, -330), head=[0, -18, 0], squash=-.06, lean=6, o=[("L", 30, 26, 16), ("R", 30, -26, 16)])), (T_TOD + .1, .2, dict(m=[0, -.3, .75], lean=0)), (T_VA - .05, .2, dict(face="k_sorpresa", L=F(110, 60), R=F(110, 60), head=[0, 16, 0], o=[], m=[x, -1.2, -1]))]
        c = actua("sg", t, K, agua="A", moj=2.2); c["peso"] = .6 if t < T_POP else .8
        if t < C2: suma(c, curva([(T_SUB, pose_(0)), (T_SUB + .45, pose_(-5, .05, -.03, -6, -12, -5)), (T_SUB + .95, pose_(5, .06, .04, 6, -14, 5)), (T_BAR - .3, pose_(-3, .04, -.02, -4, -8, -3)), (T_BAR + .2, pose_(6, .02, .05, 8, -6, 6)), (T_BAR + .9, pose_(-4, .0, -.02, -5, 0, -4)), (T_HUN + .16, pose_(0)), (T_HUN + .34, pose_(12, -.03, .12, 12, -6, 9)), (T_HUN + .62, pose_(-5, -.02, .07, -8, 8, -6)), (T_DEN + .55, pose_(2, .0, .02, 2, 0, 2)), (T_SEC + .1, pose_(-5, -.01, -.04, -6, 4, -5))] + [q for a in CAV for q in ((a + .70, pose_(-5, -.02, -.04, -6, 6, -5)), (a + .82, pose_(8, .02, .03, 10, -8, 8)))] + [(T_TOC + .14, pose_(-7, -.04, -.05, -8, 8, -7)), (T_TOC + .9, pose_(-9, -.05, -.06, -10, 10, -9)), (T_VER + .3, pose_(-4))], t))
        elif t < T_CAMB: suma(c, curva([(C2, pose_(0)), (C2 + .7, pose_(-5, .02, -.04, -8, 4, -7)), (T_MEC + .1, pose_(4, -.01, .03, 5, 2, 5)), (T_ROM[0], pose_(-2)), (T_ROM[0] + .14, pose_(5, .05, .05, 5, -12, 5)), (T_ROM[1] + .16, pose_(-4, .03, .02, -6, -6, -5)), (T_ROM[2] + .14, pose_(7, .05, .08, 8, -12, 7)), (T_SAL + .15, pose_(10, -.03, .13, 10, 8, 9)), (T_FUE + .2, pose_(3, -.05, .10, 4, 8, 4)), (T_CAMB, pose_(0))], t))
        else: suma(c, curva([(T_CAMB, pose_(0)), (T_CAMB + .35, pose_(-4, .01, -.03, -5, 2, -5)), (T_TIR - .10, pose_(3, -.02, .02, 3, 6, 3)), (T_TIR + .16, pose_(-5, -.02, -.03, -7, 8, -6)), (T_TIR + .50, pose_(4, .0, .02, 5, 0, 5)), (T_TIR + .80, pose_(-6, -.03, -.03, -8, 10, -7)), (T_POP + .06, pose_(0)), (T_POP + .24, pose_(13, .05, .10, 12, -14, 9, -.04)), (T_POP + .55, pose_(-8, -.05, .02, -12, 6, -10)), (T_POP + .90, pose_(9, -.02, .06, 10, 2, 8)), (T_VA - .1, pose_(-6, -.03, -.02, -8, 6, -7)), (T_VA + .25, pose_(5, .0, .03, 6, 10, 6)), (T_CAM, pose_(-3))], t))      # la corriente se lo lleva y él clava los pies
        s.ch.append(c)
        if t < C2: s.sg = 1
        return
    if t >= T_VER + .4 and t < C1: s.ch.append(actua("sg", t, [(-9, .1, dict(foot=[.98, -.95, 1.68], L=F(60, 200), R=F(60, 200), face="k_preocupado", m=[0, 0, 1], o=[("h", 4, 4, 3)])), (T_TUN, .4, dict(L=F(140, 60))), (T_MES, .4, dict(L=F(60, 200), R=F(130, 80))), (T_VOL, .2, dict(face="k_miedo", L=F(150, -60)))], agua="A", moj=1.8))
# ================= los burlones =================
VU0, VU1 = T_PO2 - .30, T_PA2 - .06
def vueltas(t): return 4 * pi * ss(VU0, VU1, t) if VU0 < t < VU1 else 0      # dos vueltas de risa en el flotador
def flotx(t):   # el del flotador va a la deriva: siempre el mismo recorrido, sin saltos
    if VU0 < t < VU1: a = vueltas(t); return [.92 - .15 * (1 - math.cos(a)), -.02 - .34 * math.sin(a)]
    if t < T_POP: return keys_([(-1, [-.74, -2.30]), (T0[1], [-.55, -2.05]), (T0[2] + .8, [-.86, -1.60]), (T_CLA, [.10, -1.95]), (T_LLA - .2, [.92, -.02]), (T_SUB - .4, [.90, .0]), (T_BAR - .2, [-.72, -1.25]), (C2, [.10, -1.9]), (T_POP, [.12, -1.8])], t)
    y = t - T_POP; u = min(1, y / SECA); a = 4.76 + 5.60 * u ** 1.5; r = keys_([(0, 2.55), (.55, 1.12), (SECA * .75, 1.0), (SECA, 1.20)], y); return [max(-.86, min(.84, r * math.cos(a))), .75 + r * math.sin(a) * .95]      # una vuelta entera al remolino y se queda varado detrás del agujero
def burlones(t, s):
    x, z = flotx(t); w = WA(t); fy = max(w, -.82); x2, z2 = keys_([(-1, [-.62, -3.2]), (T_CLA, [-.62, -3.0]), (T_LLA - .3, [-.62, -.55]), (T_SUB - .3, [-.62, -.55]), (T_SUB + .5, [-.30, -2.7]), (C2 - .5, [-.30, -2.7]), (C2, [-.80, -2.9])], t); x2 += -.03 * ss(T_PO2 - .15, T_PO2 + .15, t) - .04 * ss(T_SAB - .14, T_SAB + .06, t) + .07 * ss(T_SAB + .20, T_PA2 - .04, t); des = hop(lin(T_SAB - .16, T_PA2 - .04, t))
    fl_ = 1 - ss(SECA * .55, SECA * .9, t - T_POP); on = onda(x, z, t) * fl_; ix = (onda(x + .3, z, t) - onda(x - .3, z, t)) / .6 * fl_; iz = (onda(x, z + .3, t) - onda(x, z - .3, t)) / .6 * fl_; fy += on; rie = sum(hop((t - a) / d) for a, d in ((T_AHO + .05, 1.3), (T_LLA - .4, 1.6), (T_SAB - .2, .7)) if a < t < a + d); fy -= .018 * rie * math.sin(t * 13) ** 2      # flota: sube, baja y se ladea con las ondas; la risa sacude el flotador
    s.ob.append(dict(k="flotador", p=r3([x, fy + .035, z]), r=[round(.05 + 2.2 * iz, 3), round(t * .4 + vueltas(t) if t < T_POP else t * .4 + 5 * (t - T_POP), 3), round(2.2 * ix + .05 * rie * math.sin(t * 6.5), 3)])); s.b.append([round(x, 3), round(z, 3), .60, .60])
    y = t - T_POP; sen = ss(SECA * .55, SECA * .9, y) if y > 0 else 0; f = [x, (fy - .84) * (1 - sen) - .93 * sen, z]
    AL, AR = [x - .42, fy + .30], [x + .42, fy + .30]
    K = [(-9, .1, dict(foot=f, L=AL, R=AR, face="k_contento", m=[-.2, .5, .5])), (.9, .3, dict(R=[x + .50, fy + .16])), (1.5, .35, dict(R=AR)), (2.6, .3, dict(L=[x - .20, fy + .52], m=[.1, .3, 1])), (3.3, .3, dict(L=AL)), (T_PAM + .04, .06, dict(face="k_sorpresa", head=[0, 14, 0], squash=.08, L=F(130, -120))), (T_PAM + .5, .25, dict(face="k_contento", head=[0, 0, 0], squash=0, L=AL)), (T_CLO + .08, .12, dict(R=[x + .10, fy + .62], face="k_carcajada")), (T_CLO + .7, .25, dict(R=AR, face="k_contento")), (T_AHO + .05, .2, dict(face="k_carcajada", L=[x - .30, fy + .40])), (T_AHO + .30, .12, dict(L=[x - .44, fy + .30])), (T_AHO + .55, .14, dict(L=[x - .34, fy + .44])), (T_AHO + .72, .10, dict(L=AL)), (T_HON + .2, .2, dict(R=F(180, -120))), (T_HON + .7, .25, dict(R=AR)),
         (T_NO + .3, .3, dict(face="k_contento", L=[x - .10, fy + .56])), (T_MAL + .2, .3, dict(L=AL, face="k_carcajada")), (T_SUE + .3, .25, dict(R=[x + .52, fy + .14])), (T_SUE + .8, .3, dict(R=AR)), (T_MUE + .06, .2, dict(face="k_sorpresa", L=F(150, -40))), (T_ESC1 + .3, .3, dict(L=AL, R=[x + .16, fy + .62])), (T_ESC1 + 1.3, .3, dict(R=AR)),
         (T_LLA - .35, .2, dict(face="k_carcajada", R=F(150, 40), L=[x - .44, fy + .34], m=[0, .3, .5])), (T_LLA + .10, .14, dict(R=[x + .30, fy + .42])), (T_LLA + .30, .12, dict(R=F(160, -20))), (T_LLA + .52, .12, dict(R=[x + .34, fy + .36])), (T_LLA + .85, .2, dict(R=AR)), (T_PA2 + .13, .07, dict(face="k_miedo", y=-.14, head=[0, 22, 0], L=F(110, -330), R=F(110, -330), squash=.08)), (T_PA2 + .42, .3, dict(y=-.08, L=F(140, -260))), (T_SUB - .2, .3, dict(y=0, squash=0, head=[0, 0, 0], face="k_preocupado", L=AL, R=AR, m=[0, .4, 1])), (T_SUB + .7, .3, dict(R=[x + .50, fy + .14])), (T_SUB + 1.2, .3, dict(R=AR)), (T_BAR + .3, .3, dict(L=[x - .12, fy + .58])), (T_HUN + .2, .1, dict(face="k_sorpresa", head=[0, -10, 0], L=F(170, -120), R=F(150, -80))), (T_HUN + .7, .3, dict(head=[0, 0, 0], L=AL, R=AR)), (T_SEC + .6, .3, dict(L=[x - .16, fy + .60])), (T_TOC + .1, .2, dict(L=AL)),
         (T_POP + .10, .1, dict(face="k_sorpresa", L=F(210, -300), R=F(210, -300), o=[("L", 40, 40, 11), ("R", 40, -40, 13)], m={"dir": [.3, .5]})), (T_POP + .7, .2, dict(face="k_miedo", o=[("L", 46, 50, 13), ("R", 46, -50, 11), ("h", 9, 4, 9)])), (T_POP + SECA * .85, .15, dict(face="k_sorpresa", L=F(120, 100), R=F(120, 100), o=[], squash=.08))]
    c = actua("f1", t, K, agua="A" if sen < .5 else None, rx=.35, sinOnda=1); c["peso"] = 0
    suma(c, pose_(-40 * ix, 0, 0, 30 * ix * 3, 0, 20 * ix)); suma(c, curva([(0, pose_(0)), (.9, pose_(4, 0, 0, 5, 2, 5)), (1.4, pose_(-3, 0, 0, -5, -2, -4)), (2.6, pose_(3, 0, 0, 6, 4, 6)), (3.2, pose_(-2)), (T_PAM + .02, pose_(0)), (T_PAM + .18, pose_(-10, 0, 0, -12, -6, -9)), (T_PAM + .5, pose_(3, 0, 0, 4, 2, 4)), (T_CLO + .02, pose_(0)), (T_CLO + .3, pose_(7, 0, 0, 10, -8, 9)), (T_CLO + .7, pose_(-2)), (T_AHO + .1, pose_(-3, 0, 0, -4, -10, -5)), (T_AHO + .4, pose_(-9, 0, 0, -12, -16, -11)), (T_AHO + .75, pose_(5, 0, 0, 8, 12, 8)), (T_AHO + 1.05, pose_(-6, 0, 0, -8, -12, -8)), (T_AHO + 1.4, pose_(0)), (T_HON + .12, pose_(-7, 0, 0, -10, -14, -8)), (T_HON + .5, pose_(5, 0, 0, 8, 8, 7)), (T_HON + 1.0, pose_(0)), (T_MAL + .4, pose_(-6, 0, 0, -8, -10, -7)), (T_SUE, pose_(3, 0, 0, 4, 4, 4)), (T_CLA + .12, pose_(-6, 0, 0, -6, -10, -5)), (T_MUE + .1, pose_(7, 0, 0, 8, 6, 8)), (T_MUE + .5, pose_(-5, 0, 0, -6, -4, -6)), (T_ESC1 + .8, pose_(5, 0, 0, 8, 6, 9)), (T_LLA - .4, pose_(0)), (T_LLA - .12, pose_(-10, 0, 0, -12, -18, -11)), (T_LLA + .22, pose_(6, 0, 0, 10, 12, 9)), (T_LLA + .56, pose_(-8, 0, 0, -10, -16, -10)), (T_LLA + .9, pose_(3, 0, 0, 5, 4, 4)), (VU0, pose_(0)), (T_PA2 + .1, pose_(0)), (T_PA2 + .24, pose_(-9, 0, 0, -6, 12, -5)), (T_PA2 + .6, pose_(0)), (T_SUB + .3, pose_(-4, 0, 0, -5, -6, -5)), (T_SUB + .9, pose_(5, 0, 0, 6, -4, 6)), (T_BAR + .3, pose_(-4, 0, 0, -6, 0, -6)), (T_HUN + .18, pose_(0)), (T_HUN + .34, pose_(-11, 0, 0, -12, -8, -9)), (T_HUN + .7, pose_(6, 0, 0, 8, 2, 7)), (T_SEC, pose_(-2)), (T_TOC + .15, pose_(5, 0, 0, 7, 4, 7)), (T_VER, pose_(0))], t))
    if sen > 0: c["legIK"] = dict(hip=[0, round(480 * sen)], L=[round(-190 * sen), round(-30 * sen)], R=[round(190 * sen), round(-30 * sen)], rotL=-20, rotR=20, kneeOut=.7)
    if VU0 < t < VU1: a = vueltas(t); q = hop(lin(VU0, VU1, t)) ** .5; c["lean"] = round(c["lean"] + 13 * math.sin(a) * q, 2); c["head"] = [round(c["head"][0] + 26 * math.sin(a + .6) * q, 1), round(c["head"][1] - 10 * abs(math.sin(t * 17)) * q, 1), round(c["head"][2] + 9 * math.sin(a - .5) * q, 1)]
    if y > 0: c["lean"] = round(c["lean"] + 14 * math.sin(6.28 * y * 1.3) * (1 - sen), 2)
    if not (T_MAQ <= t < C1 or C2 <= t < T_CAMB): s.ch.append(c)
    # el del paraguas
    d2 = z2 + 3.2; f = cuerpo("f2", x2, z2); ab = .16 + .84 * back(lin(T_LLA + .02, T_LLA + .22, t), 2.2) if t < T_PA2 + .35 else 1 - .84 * ss(T_PA2 + .35, T_PA2 + .6, t); hy = keys_([(T_LLA - .5, .32), (T_LLA + .1, 1.00), (T_PA2, 1.03), (T_PA2 + .05, .94), (T_PA2 + .30, .30)], t); al = T_LLA - .5 < t < T_PA2 + .5; Rm = [x2 + (.21 + (.10 * ss(T_LLA - .1, T_LLA + .1, t) + .24 * ss(T_SAB - .16, T_SAB + .04, t)) * (1 - ss(T_PA2 - .20, T_PA2 - .02, t)) if al else .10), hy]
    K = [(-9, .1, dict(foot=f, L=F(70, 180), R=[x2 + .34, .20] if not al else Rm, face="k_contento", m=[-.2, .5, .5])), (T_PAM + .05, .06, dict(face="k_miedo", y=-.18, head=[0, 18, 0])), (T_PAM + .6, .3, dict(face="k_preocupado", y=0, head=[0, 0, 0])), (1.7, .3, dict(L=[x2 - .06, .46])), (2.4, .3, dict(L=F(70, 180))), (T_AHO + .16, .2, dict(face="k_carcajada", L=[x2 - .02, .20])), (T_AHO + .9, .3, dict(L=F(80, 170))), (T_NO, .3, dict(L=[x2 - .22, .60])), (T_MAL + .3, .3, dict(L=F(70, 180))), (T_CLA + .05, .2, dict(face="k_sorpresa")), (T_LLA - .3, .2, dict(face="k_carcajada", L=F(160, 40), m=[0, .3, .5])), (T_LLA + .06, .14, dict(L=[x2 - .10, .12])), (T_LLA + .34, .14, dict(L=F(170, 10))), (T_LLA + .62, .18, dict(L=[x2 - .08, .10])), (T_PO2 - .15, .26, dict(lean=15, head=[18, 10, 12], face="k_chulo", L=[x2 - .16, .10], m=[.2, .4, .6])), (T_SAB - .16, .10, dict(face="k_sorpresa", head=[-6, -14, -8], lean=-13, L=F(200, -300))), (T_SAB + .02, .10, dict(L=F(230, -120))), (T_SAB + .12, .12, dict(face="k_miedo", lean=11, head=[10, -6, 8], L=F(210, -340))), (T_SAB + .28, .14, dict(lean=-5, head=[-4, 0, -4])), (T_SAB + .44, .10, dict(lean=0, head=[0, 0, 0], L=[x2 - .16, .10], o=[], face="k_contento")), 
         (T_PA2 + .04, .05, dict(face="k_sorpresa", head=[0, -8, 6], lean=5, o=[])), (T_PA2 + .16, .10, dict(face="k_miedo", y=-.24, squash=.10, head=[0, 20, 0], L=F(110, -330))), (T_SUB - .3, .2, dict(y=0, squash=0, head=[0, 0, 0], face="k_preocupado", L=F(80, 160))), (T_POP + .1, .1, dict(face="k_sorpresa", L=F(200, -300), R=F(200, -300), o=[("L", 20, 30, 15), ("R", 20, -30, 15)])), (T_VA, .2, dict(face="k_contento", o=[]))]
    k = "paraguasE" if t < T_PA2 else "paraguas"; o = dict(k=k, s=1.55, rr=round(6 * math.sin(t * 2) + 26 * des * math.sin((t - T_SAB + .16) * 17) + (13 * golpe(t, T_PA2, 7, 24)), 1)); 
    if k == "paraguasE": o["ab"] = round(ab, 3)
    if t > T_PA2 + .38 or not al: o = dict(k="paraguasE", s=1.0, rr=round(12 + 4 * math.sin(t * 2), 1), ab=.18)
    izq = T_CLA + .5 < t < T_ENF + 1      # aquí lleva el paraguas en la otra mano: el palo no le cruza la cara
    if izq:
        esp = lambda q: [round(2 * x2 - q[0], 3), q[1]] if isinstance(q, list) else q; cam = {"L": "R", "R": "L"}
        K = [(a, d, {cam.get(k_, k_): esp(w_) if k_ in cam else [(cam.get(e[0], e[0]), *e[1:]) for e in w_] if k_ == "o" else w_ for k_, w_ in D.items()}) for a, d, D in K]; o["rr"] = -o["rr"]
    c = actua("f2", t, K, agua="A", **{"oL" if izq else "oR": o}, talk=habla(t, T_PO2, ult(4))); c["peso"] = .8; vadea(c, d2 * .8, .9)
    suma(c, curva([(0, pose_(0)), (.7, pose_(-4, .0, -.02, -5, 2, -5)), (1.8, pose_(5, .01, .03, 6, -4, 6)), (2.8, pose_(-3, .0, -.02, -4, 2, -4)), (T_PAM + .1, pose_(0)), (T_PAM + .24, pose_(-6, -.10, -.04, -6, 12, -5, .05)), (T_PAM + .8, pose_(2, -.02, .0, 4, 0, 4)), (T_CLO + .2, pose_(-5, .02, -.02, -6, -10, -6)), (T_AHO, pose_(0)), (T_AHO + .25, pose_(8, -.05, .03, 10, 14, 9)), (T_AHO + .65, pose_(-7, .02, -.03, -9, -14, -8)), (T_AHO + 1.05, pose_(5, -.03, .02, 7, 8, 6)), (T_HON + .3, pose_(-6, .02, -.03, -8, -12, -8)), (T_NO, pose_(3)), (T_MAL, pose_(-4, .0, -.02, -6, 2, -6)), (T_SUE + .3, pose_(4, .01, .02, 5, -2, 5)), (T_CLA + .16, pose_(-7, .03, -.05, -8, -12, -6)), (T_MUE + .2, pose_(6, -.01, .04, 8, 4, 8)), (T_ESC1 + .9, pose_(-3, .0, -.02, -4, 0, -4)), (T_LLA - .25, pose_(0)), (T_LLA + .02, pose_(-8, .02, -.02, -10, -16, -9)), (T_LLA + .34, pose_(7, -.05, .03, 9, 12, 8)), (T_LLA + .68, pose_(-6, .01, -.02, -8, -12, -7)), (T_PO2 - .2, pose_(0)), (T_PO2 + .30, pose_(1, -.02, .0, 4, 6, 3)), (T_PO2 + .42, pose_(-1, .01, .0, -2, -6, -2)), (T_PO2 + .56, pose_(2, -.03, .01, 6, 8, 5)), (T_SAB - .16, pose_(0)), (T_PA2, pose_(0)), (T_PA2 + .5, pose_(0)), (T_SUB + .4, pose_(-5, .05, -.03, -6, -12, -6)), (T_SUB + 1.0, pose_(5, .05, .03, 6, -12, 6)), (T_BAR + .3, pose_(-4, .02, -.02, -6, -6, -6)), (T_HUN + .30, pose_(0)), (T_HUN + .46, pose_(-10, .0, -.08, -10, -8, -8)), (T_HUN + .9, pose_(5, -.02, -.02, 6, 6, 6)), (T_SEC + .5, pose_(-4, .0, .0, -6, 2, -6)), (T_TOC + .25, pose_(5, .0, .02, 7, 2, 7)), (T_VER, pose_(0)), (T_CAMB, pose_(0)), (T_POP + .12, pose_(0)), (T_POP + .32, pose_(-12, .03, -.08, -12, -12, -9)), (T_POP + .7, pose_(9, -.04, .02, 12, 6, 10)), (T_POP + 1.15, pose_(-7, -.02, -.04, -9, 4, -8)), (T_VA, pose_(4)), (T_CAM, pose_(0))], t))
    if not (T_MAQ <= t < C1 or C2 <= t < T_CAMB): s.ch.append(c)
    salpica(s, T_SAB - .04, [x2 - .22, W0, z2 + .2], .22, .5, 14, 6, 31); salpica(s, T_SAB + .20, [x2 + .22, W0, z2 + .2], .18, .45, 12, 5, 32)
    if visto(t, T_PA2 + .04, T_PA2 + .7): moja(s, T_PA2 + .06, [x2 + .1, 1.45, -.45], 10, .9, .022, .04, 88)
# ================= el capitán enemigo =================
CA = [6.95, -4.86, -.80]
def capitan(t, s):
    if t < T_SUB + .5:
        x, y = CA[0], CA[1] + .10; b = ss(T_BOS - .08, T_BOS + .30, t) * (1 - ss(ult(5) - 9 if 0 else T_HOY - .30, T_HOY - .08, t)); hr = 330 if t < T_REL else 330 + 25 * math.floor((t - T_REL) * 4) / 4
        K = [(-9, .1, dict(foot=CA, hip=300, L=[x - .30, y + .66], R=F(60, 215), face="k_contento", m=[x - .4, y + 1, 1])), (T_ENF + .55, .2, dict(L=[x - .10, y + .92], head=[-4, -6, -5], lean=-3, squash=.03)), (T_REL - .34, .2, dict(L=[x - .44, y + .60], head=[0, 0, 4], lean=2, squash=0, R=[x + .57, y + .80], face="k_chulo", m=[x + .6, y + .9, 1], o=[("R", 6, 8, 5)])), (T_REL + .25, .15, dict(head=[8, 6, 9])), (T_BOS - .08, .30, dict(head=[0, -22, -8], lean=-6, squash=-.05, face="k_orgullo", m={"dir": [0, -.4]}, L=[x - .56, y + .74], R=[x + .62, y + .96], o=[("h", 0, 5, 21)])),
             (T_HOY - .22, .2, dict(head=[0, 6, 3], lean=0, squash=.04, face="k_chulo", m="camara", L=[x - .44, y + .60], R=[x + .46, y + .60], o=[("h", 5, 0, 6)])), (tw(5, "ni") - .05, .16, dict(R=[x + .58, y + .84], head=[4, -4, 6], o=[("R", 34, 12, 13)], lean=3, squash=0)), (T_BAL + .1, .2, dict(face="k_orgullo", L=[x - .12, y + .90], head=[-4, 0, -4], o=[], R=[x + .48, y + .56]))]
        c = actua("ca", t, K, bosteza=round(b, 2) if b > .02 else None, oL=dict(k="tazaC", s=1.05), oR=dict(k="reloj", s=1.35, rr=round(8 + 6 * math.sin(t * 3), 1), h=round(hr, 1)) if t > T_REL - .42 else None, talk=habla(t, T_HOY, ult(5)), zBias=.25); c["peso"] = 0; s.ch.append(c)
        suma(c, curva([(T_ENF - .3, pose_(0)), (T_ENF + .40, pose_(4, 0, 0, 5, 8, 4)), (T_ENF + .85, pose_(-5, 0, 0, -6, -8, -5, -.02)), (T_ENF + 1.25, pose_(-2, 0, 0, 0, 2, 0)), (T_REL - .40, pose_(3, 0, 0, 4, 4, 4)), (T_REL - .05, pose_(7, 0, 0, 8, 8, 6)), (T_REL + .25, pose_(5, 0, 0, 5, 4, 5)), (T_BOS - .10, pose_(3, 0, 0, 4, 10, 3, .03)), (T_BOS + .22, pose_(-7, 0, 0, -6, -14, -5, -.05)), (T_BOS + .42, pose_(-9, 0, 0, -7, -16, -8, -.05)), (T_HOY - .12, pose_(2, 0, 0, 4, 12, 4, .04)), (T_HOY + .12, pose_(-2, 0, 0, -3, 0, -2)), (tw(5, "gasto"), pose_(-4, 0, 0, -6, 2, -6)), (tw(5, "ni") + .1, pose_(6, 0, 0, 8, -4, 7)), (tw(5, "ni") + .40, pose_(1, 0, 0, 0, 4, 0)), (T_BAL + .05, pose_(4, 0, 0, 6, 8, 5)), (T_BAL + .38, pose_(-5, 0, 0, -6, -6, -5, -.02)), (T_SUB + .4, pose_(0))], t))
        for j in range(4):      # el vapor del té y una gota de lluvia que le cae en la taza
            u = (t * .8 + j / 4) % 1; s.ob.append(dict(k="humo3", p=r3([x - .44 + .05 * math.sin(t * 3 + j * 2), y + .78 + .4 * u, CA[2] + .1]), s=round(.08 + .14 * u, 2), o=round(.4 * (1 - u), 2)))
        return
    if T_ENE - .3 < t < C1 or C2 <= t < T_CAMB:
        x, y = CA[0], CA[1] + .10; c = actua("ca", t, [(-9, .1, dict(foot=CA, hip=300, L=[x - .30, y + .72], R=F(60, 215), face="k_orgullo", m=[5, -4, 0])), (T_MES, .4, dict(L=[x - .10, y + .92])), (T_CAV + .2, .4, dict(L=[x - .34, y + .66])), (C2 + .4, .4, dict(L=[x - .10, y + .92])), (T_MEC + .4, .4, dict(L=[x - .34, y + .66])), (T_ARR, .4, dict(R=[x + .46, y + .62]))], oL=dict(k="tazaC", s=1.05), zBias=.25); c["peso"] = 0; suma(c, curva([(T_ENE - .3, pose_(2)), (T_MES + .2, pose_(-5, 0, 0, -6, -6, -5)), (T_CAV + .3, pose_(4, 0, 0, 5, 6, 5)), (C1, pose_(-3)), (C2, pose_(2)), (C2 + .6, pose_(-5, 0, 0, -6, -6, -5)), (T_MEC + .6, pose_(4, 0, 0, 5, 6, 5)), (T_ARR + .3, pose_(-4, 0, 0, -5, 0, -5)), (T_CAMB, pose_(2))], t)); s.ch.append(c); return
    if T_COR - .3 < t < T_LLO + .3:   # le cae todo encima
        g = T_ESC + .34; w = WB(t); x = 7.42; f = mix([x, -4.90, -.15], [7.02, -4.92, -.32], ss(g + .1, T_AHR, t)); 
        K = [(-9, .1, dict(foot=f, L=[f[0] - .30, f[1] + 1.06], R=F(60, 215), face="k_orgullo", m=[6, -4, 1], o=[("h", 4, 3, 5)])), (T_ESC - .10, .12, dict(face="k_sorpresa", m=[5.6, -3.8, .6], head=[8, -8, 8], lean=6, L=F(190, -120), R=F(190, -160), o=[])), (g, .06, dict(lean=17, head=[20, -6, 16], squash=.10, face="k_dolor")), (g + .24, .3, dict(lean=-6, head=[-8, 6, -8], L=F(210, -240), R=F(210, -240), o=[("L", 36, 40, 15), ("R", 36, -40, 15)], face="k_miedo", squash=0)), (T_TRI, .3, dict(lean=0, head=[0, 4, 0], o=[], L=[f[0] - .42, f[1] + 1.06], R=F(60, 230), face="k_triste", m="camara")),
             (T_EMP - .05, .2, dict(L=[f[0] - .48, f[1] + 1.24], head=[-6, 4, -7], m=[f[0] - .5, f[1] + 1.2, 1])), (tw(12, "son") - .12, .16, dict(head=[0, 8, 4], m="camara", face="k_rabia"))]
        tq = T_EMP + .10; c = actua("ca", t, K, agua="B" if w > -4.90 else None, moj=2.5 if t > g else None, oL=dict(k="tazaC", s=1.1, rr=round(-95 * ss(tq, tq + .2, t) + 95 * ss(tq + .7, tq + .85, t), 1)), rx=.36, zBias=.25); s.ch.append(c); c["peso"] = .8
        suma(c, curva([(T_COR - .3, pose_(-2, 0, 0, -3, -2, -3)), (T_COR + .3, pose_(4, 0, 0, 5, 4, 5)), (T_ESC - .12, pose_(-2)), (T_ESC + .10, pose_(-9, .02, .05, -10, -12, -8, -.03)), (g - .02, pose_(-6, .0, .04, -8, -6, -6)), (g + .10, pose_(6, -.08, .08, 8, 12, 8, .04)), (g + .34, pose_(10, -.12, .12, 14, 6, 10, .04)), (g + .60, pose_(-9, .0, -.02, -12, -10, -9)), (g + .95, pose_(7, -.05, .06, 10, 4, 8)), (g + 1.35, pose_(-4, -.02, -.02, -6, 6, -5)), (T_TRI + .3, pose_(2, -.04, .0, 3, 12, 3)), (T_AHR + .35, pose_(-2, -.03, -.01, -3, 8, -3)), (T_EMP + .12, pose_(-7, -.02, -.03, -8, 4, -7)), (T_EMP + .55, pose_(-5, -.02, -.03, -5, 8, -5)), (tw(12, "son") + .05, pose_(4, .0, .01, 5, 4, 4)), (tw(12, "ellos") + .15, pose_(-2, -.02, .0, -3, 8, -3, .02)), (T_LLO + .3, pose_(2))], t))      # el agua lo empuja, da un paso atrás, chapotea y se rinde
        if visto(t, tq + .12, tq + .8): s.fx.append(dict(t="agua", b=[r3([f[0] - .60 - .10 * u - .02 * H(j), f[1] + 1.24 - 3.6 * u * u, f[2] + .1, .030 * (1 - .4 * u), -.3, -6 * u]) for j in range(12) for u in [((t - tq) * 1.6 + j / 12) % .46]], col=AGUAC, sb=1))
# ================= los mineros =================
def min_(who, x, t, K, z=1.22, H_=None, dy=0, y=None, **k): f = [x, round((tun(x) if y is None else y) + .05 + dy, 4), z]; K = [(-9, .1, dict(foot=f, **K[0]))] + K[1:]; c = actua(who, t, K, **k); return c
def corre(c, x, t, a, j=0):   # correr: zancada con vuelo, brazos al contrario que las piernas, el tronco delante de los pies
    if t < a: return c
    k = ss(a, a + .16, t); g = anda(x, 1.05, 1.38, .30); c["legIK"] = dict(g, hip=[g["hip"][0] * k, g["hip"][1] * k + 10], L=[q * k for q in g["L"]], R=[q * k for q in g["R"]], knee="R"); D = 2 * PASO * 1.05 * 1.38 / 1700 / .30; f = 2 * pi * x / D + j
    for l, sg_ in (("L", 1), ("R", -1)): q = sg_ * math.sin(f); c["pose"][l] = F(110 + 120 * q * sg_, -40 - 150 * abs(q) + 60 * q); c.pop("agarra", None)
    suma(c, pose_(2.5 * math.sin(f * 2), 0, 0, 5 * math.sin(f * 2 - .8), 7 * math.sin(f * 2 - .5), 3 * math.sin(f))); c["peso"] = 0; return c
def polvora(P, r=0, s=1.1): return dict(k="polv3", p=r3(P), r=r3([r, .3, 0]) if not isinstance(r, list) else r3(r), s=s)
def mineros(t, s):
    if T_MAQ <= t < C1:
        # m1 coloca barriles; m2 pica; m3 trae rodando otro barril
        a = [T_VOL + .04, T_AIR]; x1 = .28
        K = [dict(L=[x1 - .30, -3.14], R=[x1 + .30, -3.14], face="k_malvado", m=[-.8, -3.3, 1]), (T_DEB + .2, .25, dict(L=[x1 - .42, -3.24])), (T_DEB + .7, .3, dict(L=[x1 - .26, -3.10])), (T_TUN + .15, .25, dict(R=[x1 + .44, -3.26])), (T_TUN + .7, .3, dict(R=[x1 + .28, -3.10])), (T_CAV + .3, .25, dict(L=[x1 - .40, -3.22])), (T_VOL - .28, .22, dict(L=[x1 - .10, -3.10], R=[x1 + .10, -3.10], squash=.10, head=[0, 10, 0], m="camara", o=[])), (T_VOL - .01, .24, dict(L=[x1 - .48, -3.12], R=[x1 + .48, -3.12])), (T_VOL + .06, .12, dict(squash=-.08, head=[0, -10, 0], face="k_carcajada")), (T_VOL + .10, .28, dict(L=[x1 - .60, -2.56], R=[x1 + .60, -2.56])), (T_VOL + .38, .15, dict(o=[("L", 20, 24, 12), ("R", 20, -24, 12), ("h", 5, 8, 12)])), (T_AIR - .05, .12, dict(L=[x1 - .54, -2.40], R=[x1 + .54, -2.40], y=.08)), (T_AIR + .15, .1, dict(y=0))]
        c = min_("m1", x1, t, K); suma(c, curva([(T_MAQ, pose_(0)), (T_DEB + .3, pose_(-5, -.03, -.02, -6, 10, -6)), (T_DEB + .75, pose_(5, .01, .02, 6, -4, 6)), (T_TUN + .3, pose_(7, -.05, .03, 8, 14, 7, .03)), (T_TUN + .8, pose_(-6, .0, -.02, -8, 2, -7)), (T_ENE + .4, pose_(3)), (T_CAV + .4, pose_(-4, -.03, -.02, -5, 10, -5)), (T_VOL - .16, pose_(3, -.10, .0, 3, 16, 3, .05)), (T_VOL + .14, pose_(-7, .03, -.02, -9, -16, -8, -.04)), (T_VOL + .45, pose_(6, -.03, .03, 9, 2, 8)), (T_AIR - .14, pose_(1, -.09, .0, 1, 14, 1, .05)), (T_AIR + .12, pose_(-3, .04, .0, -4, -18, -4, -.05)), (T_AIR + .34, pose_(4, -.05, .01, 5, 8, 5, .03)), (C1, pose_(-3))], t)); c["peso"] = .8; s.ch.append(c)
        x3 = keys_([(T_DEB, 1.55), (T_ENE, 1.95), (T_VOL - .6, 1.75), (T_VOL + .2, 1.40)], t); x3 = keys_([(T_VER, 3.75), (T_ENE + .15, 3.60), (T_VOL - .1, 2.30), (T_VOL + .7, 1.62)], t)
        c = min_("m3", x3, t, [dict(L=[x3 - .46, tun(x3) + .70], R=[x3 - .30, tun(x3) + .78], face="k_contento", lean=-13, m=[0, -3.2, 1]), (T_VOL + .1, .2, dict(face="k_carcajada", o=[("h", 4, 8, 15)]))], ); v3 = ss(T_VER, T_VER + .5, t) * (1 - ss(T_VOL + .3, T_VOL + .8, t)); c["legIK"] = dict(anda(x3, .30 + .55 * v3, 1.38, .52), knee="L"); em = math.sin(2 * pi * x3 / .40); suma(c, pose_(-3 - 3 * em * v3, -.03 * v3, 0, -5 * em, 6 + 5 * em, -3 * em)); c["peso"] = .5; s.ch.append(c); s.ob.append(dict(k="polv3", p=r3([x3 - .74, tun(x3 - .7) + .36, 1.12]), r=[1.15, round(x3 * 3.0, 3), 0], s=1.75))
        x2 = 4.72; u = (t * 1.35) % 1; pk = keys_([(0, 0), (.45, 1), (.60, -.25), (.75, -.1), (1, 0)], u); R = [x2 + .20 + .02 * pk, tun(x2) + 1.0 + .42 * max(0, pk) - .10 * (pk < 0)]
        c = min_("m2", x2, t, [dict(L=[R[0] - .24, R[1] - .06], R=R, face="k_malvado", lean=0, m=[x2 - .6, -3.8, 1])], oR=dict(k="pico", s=.92, rr=round(-20 - 75 * -pk if 0 else 35 - 80 * max(0, pk) + 60 * max(0, -pk), 1))); hz = .75 + .4 * H(int(t * 1.35), 5); suma(c, curva([(0, pose_(0)), (.16, pose_(6, -.045, .02, 6, 10, 4, .03)), (.42, pose_(-13, .035, -.04, -14, -16, -10, -.04)), (.48, pose_(-12, .03, -.04, -12, -12, -9, -.03)), (.60, pose_(15, -.09, .06, 14, 18, 10, .06)), (.72, pose_(8, -.06, .03, 4, 6, 4, .02)), (.86, pose_(-3, -.01, -.01, -4, 0, -3)), (1, pose_(0))], u), hz); c["peso"] = .5; s.ch.append(c)
        if .58 < u < .80: s.fx.append(dict(t="polvo", p=r3([x2 - .15, tun(x2) + .35, 1.25]), r=round(16 + 140 * (u - .58), 1), col="196,160,120")); 
        s.ob += terrones(t, t - (u - .58) / 1.35 if u > .58 else 99, [x2 - .1, tun(x2) + .30, 1.35], [-.6, 1.5, .4], 5, 500 + int(t * 1.35), .35, .8, vida=.4)
    elif C2 <= t < T_CAMB:
        fx = 1.55; e = T_ECH - .10
        def fuga(x0, v, r=.0): return x0 + v * max(0, t - e - r) ** 1.3
        x1 = fuga(1.45, 2.3); K = [dict(L=[1.45 - .46, -3.34], R=[1.62, -2.95], face="k_malvado", lean=-6, m=[1.4, -3.8, 1]), (T_ENC - .16, .18, dict(L=[1.45 - .52, -3.60])), (T_ENC - .10, .14, dict(R=[1.80, tun(1.8) + .36], lean=-9, squash=.10, hip=430, head=[-6, 12, -8])), (T_MEC + .06, .17, dict(face="k_sorpresa", head=[6, -14, 8], squash=-.05, lean=6, hip=0, R=F(150, -200), L=F(150, -160))), (e - .05, .1, dict(face="k_miedo", lean=13, L=F(120, 40), R=F(120, 40)))]
        c = min_("m1", x1, t, K, oR=dict(k="mechero", s=.8, rr=0, f=round(math.sin(t * 25), 2)) if t < e else None); corre(c, x1, t, e); suma(c, curva([(C2, pose_(0)), (C2 + .35, pose_(-5, .0, -.02, -6, 2, -6)), (T_ENC - .16, pose_(3, .02, .0, 4, -6, 3)), (T_ENC + .10, pose_(-4, -.02, -.02, -4, 8, -4)), (T_MEC, pose_(-1, -.03, -.01, -4, 10, -5)), (T_MEC + .20, pose_(9, .03, .06, 12, -14, 10, -.04)), (e - .14, pose_(4, .0, .04, 4, -2, 4)), (e - .02, pose_(-8, -.07, .02, -8, 8, -7, .05)), (e + .2, pose_(3))], t)); s.ch.append(c)
        for who, x0, v, H_, z in (("m2", 2.35, 2.5, 1.06, 1.22), ("m3", .52, 2.7, 1.0, .72)):
            x = fuga(x0, v, .06); K = [dict(L=F(100, 120), R=F(100, 120), face="k_malvado" if who == "m2" else "k_contento", m=[1.7, -3.8, 1]), (C2 + .3, .3, dict(L=F(150, -20))), (C2 + .8, .3, dict(L=F(90, 160))), (T_MEC + .10 + .09 * (who == "m3"), .1, dict(face="k_sorpresa", head=[0, -12, 0], L=F(150, -160), R=F(150, -100))), (e, .1, dict(face="k_miedo", lean=13, L=F(120, 40), R=F(120, 40)))]
            c = min_(who, x, t, K, z=z); corre(c, x + .3, t, e + .06, who == "m3"); d_ = .09 * (who == "m3"); suma(c, curva([(C2, pose_(0)), (C2 + .5 + 2 * d_, pose_(5, -.01, .02, 6, 4, 6)), (T_MEC - .1, pose_(-4, .0, -.02, -5, 0, -5)), (T_MEC + .18 + d_, pose_(10, .02, .05, 12, -12, 10, -.03)), (e - .02 + d_, pose_(-7, -.06, .0, -7, 8, -6, .04)), (e + .25, pose_(2))], t)); x < 5.5 and s.ch.append(c)
        if t > e and x1 < 9: [s.fx.append(dict(t="polvo", p=r3([x1 - .35 - .25 * j, tun(x1) + .10, 1.3]), r=round(12 + 60 * (((t - e) * 2.4 + j / 3) % 1), 1), col="200,166,122")) for j in range(3)]
    elif T_CAM <= t < T_BOC + .10:   # huyen de lado, con la ola detrás; los va cogiendo uno a uno y se los lleva por el aire
        for j, (who, d0, d1, z0, y1, gi) in enumerate((("m2", .78, .30, .95, .34, -38), ("m1", 1.36, .86, 1.12, .20, -20), ("m3", 1.94, 1.46, .95, .22, 24))):
            tp = T_PIL + .17 * j; g = ss(tp, tp + .45, t); x = OL(t) + d0 + (d1 - d0) * g + .05 * math.sin(t * 5 + j * 2) * (1 - g)
            K = [dict(L=F(120, 40), R=F(120, 40), face="k_miedo", lean=12, m=[x + 3, -3.6, 1]), (T_ALC + .30 + .16 * j, .14, dict(m=[x - 2, -3.2, 1], head=[-5, 0, -4])), (tp, .08, dict(face="k_sorpresa", squash=-.06)), (tp + .16, .25, dict(face=["k_dolor", "k_miedo", "k_dolor"][j], squash=0))]
            c = min_(who, x, t, K, z=z0, dy=y1 * g, moj=1); corre(c, x + j * .27, t, T_CAM - 1, j * .7); b_ = [F(190 + 30 * math.sin(t * 9 + j), -330), F(190 + 30 * math.sin(t * 8 + 2 * j), -330)]; c["pose"] = dict(L=mezcla(c["pose"]["L"], b_[0], g), R=mezcla(c["pose"]["R"], b_[1], g)); g > .02 and c.update(rot=round(gi * g, 1), noShadow=1); s.ch.append(c)
    elif t >= T_BOC + .10 and t < T_LLO + .3:   # salen disparados por la boca y caen sobre el capitán
        x0 = OL(T_BOC + .10)
        for j, (who, d, B, h, A, r0) in enumerate((("m3", .48, [6.42, -4.90, 1.50], .45, [x0 + 1.46, .22, .95], 24), ("m1", .66, [7.46, -4.15, .28], .95, [x0 + .86, .20, 1.12], -20), ("m2", .90, [7.85, -4.90, -.55], 1.15, [x0 + .30, .34, .95], -38))):
            a = T_BOC + .10; w = WB(t); A = [A[0], tun(A[0]) + .05 + A[1], A[2]]
            if t < a + d:
                u = (t - a) / d; p = vuela(t, a, a + d, A, B, h * .8); c = actua(who, t, [(-9, .1, dict(foot=p, L=F(230, -300), R=F(230, -260), face=["k_miedo", "k_dolor", "k_sorpresa"][j], o=[("L", 50, 50, 21), ("R", 50, -50, 23)]))]); c.update(rot=round(r0 * (1 - ss(0, .4, u)) + [-70, 46, 60][j] * hop(u), 1), noCast=1, noShadow=1, zBias=.6, moj=1.5); k = math.sin(t * 22); c["legIK"] = dict(hip=[0, 0], L=[-120, round(-60 - 50 * k)], R=[120, round(-60 + 50 * k)], rotL=0, rotR=0); s.ch.append(c); continue
            y = t - a - d; E_ = [[6.16, -4.93, 1.42], [8.00, -4.93, .30], [7.62, -4.90, -1.3]][j]; f = mix(B, E_, ss(.05, .55, y)); f[1] += .10 * math.exp(-y * 4) * math.sin(y * 13)
            K = [(-9, .1, dict(foot=f, L=F(160, -160), R=F(160, -160), face="k_dolor", squash=.12)), (a + d + .15, .2, dict(squash=0, face="k_miedo", o=[("L", 26, 30, 15), ("R", 26, -30, 15)])), (T_TRI + .05 * j, .25, dict(face=["k_dolor", "k_triste", "k_preocupado"][j], L=F(70, 160), R=F(70, 160), o=[], m=[7.0, -3.4, 0])), (T_EMP + .1 * j, .2, dict(head=[[-6, 8, -8], [6, 10, 6], [0, 6, 7]][j]))]
            c = actua(who, t, K, agua="B", moj=2, zBias=.3); c["peso"] = .8; dd = [-1, 1, 1][j]; suma(c, curva([(a + d - .01, pose_(0, -.10, 0, 0, 20, 0, .06)), (a + d + .14, pose_(9 * dd, -.16, .04 * dd, 12 * dd, 22, 10 * dd, .08)), (a + d + .40, pose_(-11 * dd, .02, -.03 * dd, -14 * dd, -12, -10 * dd, -.03)), (a + d + .75, pose_(7 * dd, -.05, .05 * dd, 9 * dd, 6, 8 * dd)), (T_TRI + .12 * j, pose_(-5 * dd, -.03, .0, -6 * dd, 8, -5 * dd)), (T_AHR + .30 + .22 * j, pose_(5 * dd, -.05, .02 * dd, 7 * dd, 14, 7 * dd)), (T_EMP + .35 + .15 * j, pose_(-4 * dd, -.03, -.02 * dd, -6 * dd, 8, -6 * dd)), (T_LLO - .5 + .1 * j, pose_(3 * dd, -.04, .0, 4 * dd, 12, 5 * dd))], t)); s.ch.append(c); salpica(s, a + d - .02, [B[0], w, B[2] + .25], [.34, .36, .30][j], .6, 18, 7, j + 11)
        if t > T_AHR - .4: u = t - T_AHR; s.ob.append(dict(k="polv3", p=r3([6.74 + .03 * math.sin(t), WB(t) + .05 + .02 * math.sin(t * 2.2) + keys_([(T_AHR - .40, -.85), (T_AHR - .06, .15), (T_AHR + .12, -.07), (T_AHR + .30, .03), (T_AHR + .46, 0)], t), 1.02]), r=[.5, .4, round(1.15 + .08 * math.sin(t * 1.6) + .7 * (1 - ss(T_AHR - .4, T_AHR + .25, t)), 3)], s=1.5)); salpica(s, T_AHR - .24, [6.74, WB(t) + .02, 1.30], .34, .55, 16, 6, 77)
# ================= la mecha, las tablas, la luz, la ola =================
def chisp(t): return keys_([(T_MEC, 1.80), (T_CAMB, .80), (T_CAM, -.10), (T_APA + .12, -.36)], t) if t >= T_MEC else None
def OL(t):   # frente de la ola dentro del túnel
    return keys_([(T_APA, .35), (T_APA + .40, .80), (T_ALC - .20, 1.05)], t) if t < T_ALC - .20 else 1.05 + 3.45 * lin(T_ALC - .20, T_BOC, t) ** 1.15 if t < T_BOC else 4.5 + 1.1 * lin(T_BOC, T_BOC + .16, t)
def mecha(t, s):
    x = chisp(t)
    if x is not None and t < T_APA + .10 and (t >= C2):
        P = [x, tun(x) + .11, .95 + .10 * math.sin(x * 5)]; k = 1 + .3 * math.sin(t * 40); s.ob += [dict(k="chispa3", p=r3(P), s=round((.62 if t < T_CAM else .50) * k, 2), o=.95), dict(k="chispa3", p=r3(P), s=.16, o=1, col="#fffbe0")] + [dict(k="humo3", p=r3([x + .18 + .30 * u, P[1] + .10 + .55 * u, P[2]]), s=round(.10 + .30 * u, 2), o=round(.5 * (1 - u), 2)) for j in range(5) for u in [(t * 1.1 + j / 5) % 1]]
        s.fx.append(dict(t="brasas", b=[r3([x + .25 * math.cos(a) * u, P[1] + .25 * abs(math.sin(a)) * u + .02, P[2], .010]) for j in range(9) for u in [(t * 3.3 + j * .37) % 1] for a in [H(j, 3) * 6.28 + t]])); s.vela = [x, tun(x) + .45, 1.0]; s.velaI = 2.6
    n = sum(t >= a for a in T_ROM) if t >= C2 else 0
    if n:
        s.hide += TBR[:n]; q = [0, .22, .42, .62, .95][n]; k = min(1, (t - T_ROM[n - 1]) / .10); o = ([0, .22, .42, .62, .95][n - 1] * (1 - k) + q * k) * (.92 + .08 * math.sin(t * 31)); o *= 1 if t < T_POP else 0
        if o > .02 and t < T_POP: s.ob.append(dict(k="haz", p=[0, -1.80, .75], esc=[1, 2.35, 1], o=round(.62 * o, 3))); s.vela = s.vela or [0, -3.2, .9]; s.velaI = max(s.velaI, 1.5 + 3 * o)
    for j, a in enumerate(T_ROM):      # cada tabla: crac, dos mitades que caen, astillas
        z = .36 + .26 * j
        for sg in (-1, 1):
            y = t - a
            if 0 <= y < 1.4 and t < T_CAMB:
                p = [sg * (.30 + .10 * y), -1.72 - 4.9 * y * y, z]; suelo = tun(0) + .10 + .05 * j; r = [0, 0 if sg > 0 else pi, round(sg * -(.35 + 3.0 * y), 3)]
                if p[1] < suelo: p[1] = suelo; r[2] = round(sg * -(.35 + 3.0 * .50) * 0 + .05 * sg, 3)
                s.ob.append(dict(k="mediaT", p=r3(p), r=r, s=1.0))
        s.ob += terrones(t, a, [0, -1.62, z + .3], [0, 1.6, .7], 5, 800 + j * 9, .4, 2.2, k="astilla", vida=.45)
        if visto(t, a, a + .3): s.fx.append(dict(t="polvo", p=[0, -1.70, z + .3], r=round(30 + 160 * (t - a), 1), col="226,196,150")); chispa(s, a, [0, -1.66, z + .3], 64, .10)
def torrente(t, s):   # el agua dentro: chorro por el pozo, apaga la mecha, ola por el túnel, boca
    if t < T_CAM - .05: return
    if t < T_BOC + .8:
        y = t - (T_APA - .10)
        if y > -.10:      # el chorro que cae por el pozo
            h = min(1, (y + .10) / .10); yb = -1.6 + (-3.93 + 1.6) * h; s.chorro.append(dict(pts=[[0, -1.2, .75], [0.02, (yb - 1.2) / 2, .75], [0, yb, .75]], r=[.44, .46, .50 + .16 * (h >= 1)], lar=1.6, n=24)); s.cs = .95
        if 0 <= y: # corona de espuma en el suelo, crece y apaga la mecha
            R = .45 + 1.1 * eo(y / .4); s.fx.append(dict(t="salpica", p=[.0, round(-3.90 + .9 * ss(.1, .8, y), 3), 1.45], r=round(.34 + .20 * eo(y / .3), 3), u=round((y * 2.6) % 1 * .7 + .15, 2), n=22, leng=9, sem=int(y * 2.6))) if y < T_ALC - T_APA - .1 else None
            s.ob += [dict(k="humo3", p=r3([-.52 + (H(j, 21) - .5) * .4, -3.72 + 1.5 * u, 1.25 + (H(j, 22) - .5) * .3]), s=round(.25 + .6 * u, 2), o=round(.85 * (1 - u) * min(1, y * 8), 2), nd=1, col="#f4f4ee") for j in range(9) for u in [min(1, max(0, y * 1.5 - .05 * j))] if 0 < u < 1]
    if t >= T_APA and t < T_BOC + 1.3: xo = min(OL(t), 5.62); s.ola = dict(zc=1 if t < T_FRO else 0, x=round(xo, 3), a=round(.10 + .90 * ss(T_APA, T_ALC, t), 3), len=round(1.5 * (1 - ss(5.0, 5.6, xo)) + .02, 2) if xo < 5.55 else 0)
    if t >= T_BOC + .10 and t < T_LLO:      # por la boca
        y = t - (T_BOC + .16); k = eo(y / .16) * (1 - ss(T_TRI - .35, T_TRI + .25, t))
        if k > .03: L = [[5.0, -3.72, .66], [5.75, -3.68, .66], [6.30, -3.56 + .05 * math.sin(t * 9), .62], [6.80, -3.74, .55], [7.12, -4.25, .48], [7.24, -4.90, .45]]; m = max(2, round(2 + 4 * min(1, y / .16))); s.chorro.append(dict(pts=[r3(p) for p in L[:m]], r=[round(q * (.35 + .65 * k), 3) for q in [.74, .74, .62, .54, .52, .64][:m]], lar=1.5, dv=None if 0 else [1, 1, 1]))
        if k > .1:
            for j in range(3): u = (t * 2.6 + j / 3) % 1; s.fx.append(dict(t="salpica", p=r3([7.22 + .12 * (j - 1), WB(t) + .05, .90]), r=.44, u=round(.2 + .6 * u, 2), n=16, leng=6, sem=j * 5 + int(t * 2.6 + j / 3), a=round(.95 * min(1, k * 1.5) * (1 - u * .4), 2)))
# ================= el final, en seco =================
CHAR_ = [[-1.02, 1.25, .55, .3], [.98, 1.05, .6, 2], [-.1, -1.0, .9, 1], [.80, -2.0, .8, 0], [-.35, 1.95, .5, 2.4], [-.7, -3.4, .9, .6]]
FINAL = os.environ.get('FINAL', 'k_chulo')
def final(t, s):
    if t < T_LLO - .55: return
    s.ob += [dict(k="brocal", p=[0, -.945, .75], s=1.0)] + [dict(k="charco", p=[x, -.943, z], s=q, r=[0, a, 0]) for x, z, q, a in CHAR_] + [dict(k="terr" if i % 3 else "terrG", p=p, s=round(.7 * (.8 + .5 * H(i, 5)), 2), r=[i, i * 2, 0]) for i, p in enumerate([[-.72, -.88, .45], [.72, -.88, .52], [-.45, -.88, 1.42], [.52, -.88, 1.40], [-.95, -.88, -.5], [1.0, -.88, -.9]])]
    # hilillos de lluvia que se van solos por el agujero
    if t > T_LLO + .3: s.ob.append(dict(k="regueros", p=[0, -.945, .75], s=1.0, t=round(t - T_LLO, 3), av=round(ss(T_LLO + .3, T_LLO + 1.5, t), 3), nd=1))
    SG = keys_([(T_QUI - .75, [1.0, -1.25]), (T_QUI - .06, [.50, -.12]), (T_QUI + .14, [.50, -.12]), (T_QUI + .58, [.68, -.12])], t); f = [SG[0], -.93, SG[1]]; PO = [-.70, -.93, .05]
    # la pala: la lleva el pocero cargada hacia el agujero; el sargento se la arranca
    kp = keys_([(T_LLO, [-.40, .16, 34]), (T_TAR - .15, [-.38, .20, 38]), (T_TAR + .06, [-.38, .02, -8]), (T_TAR + .30, [-.24, .02, -46]), (T_TAR + .52, [-.28, .05, -38]), (T_TAR + .80, [-.30, .10, -34]), (T_TAR + 1.02, [-.42, .16, -6]), (T_TAR + 1.18, [-.44, .17, -4]), (T_TAR + 1.40, [-.20, .05, -52]), (T_TAR + 1.58, [-.24, .06, -46]), (T_QUI - .05, [-.18, .05, -54])], t); R = kp[:2]; rr = kp[2]; q = t >= T_QUI
    K = [(-9, .1, dict(foot=PO, L=pal(R, rr, d=230), R=R, face="k_contento", m=[0, -.9, .8])), (T_LLO + .04, .15, dict(m=[-.4, 2.5, 1], head=[0, -10, -5], face="k_preocupado")), (T_TAR - .3, .2, dict(m=[0, -.9, .8], face="k_malvado")), (T_TAR + .36, .16, dict(face="k_contento", m="camara")), (T_TAR + .82, .16, dict(face="k_orgullo", m=[0, -.9, .8])), (T_TAR + 1.24, .14, dict(face="k_malvado", m=[0, -.9, .8])), (T_QUI + .03, .07, dict(face="k_sorpresa", L=F(170, -140), R=F(170, -140), lean=0, head=[-4, -12, -4], squash=-.05)), (T_QUI + .35, .25, dict(L=F(120, 120), R=F(120, 120), lean=-3, head=[-4, 0, -4], squash=0, m=[.55, .2, 0])), (T_ESO - .05, .2, dict(face="k_miedo", head=[-8, 8, -6], L=F(-30, 60), R=F(-30, 60)))]
    c = actua("po", t, K, zBias=.2); suma(c, curva([(T_LLO - .3, pose_(0)), (T_LLO + .22, pose_(-6, .0, -.02, -8, -10, -7)), (T_LLO + .60, pose_(3, -.01, .0, 5, -4, 5)), (T_TAR - .28, pose_(-6, .0, -.02, -7, 4, -6)), (T_TAR - .02, pose_(-8, .02, -.03, -8, -4, -7)), (T_TAR + .28, pose_(6, -.05, .04, 5, 12, 6)), (T_TAR + .56, pose_(-5, .02, -.02, -6, -8, -6)), (T_TAR + .82, pose_(-2, .0, -.01, 4, 0, 4)), (T_TAR + 1.04, pose_(-9, -.05, -.05, -8, 8, -7, .04)), (T_TAR + 1.20, pose_(-8, -.045, -.045, -6, 6, -6, .04)), (T_TAR + 1.40, pose_(8, -.01, .05, 8, 6, 7, -.02)), (T_TAR + 1.60, pose_(2, -.02, .02, 2, 8, 2)), (T_QUI - .05, pose_(6, -.03, .04, 5, 10, 5)), (T_QUI + .12, pose_(9, -.03, .10, 6, -4, 5)), (T_QUI + .34, pose_(-7, .0, .04, -8, -8, -8)), (T_QUI + .62, pose_(4, .0, .04, 5, 2, 5)), (T_PLA + .4, pose_(-3, .0, .02, -4, 0, -4)), (T_ESO + .2, pose_(-6, .0, .0, -7, 8, -6)), (T_NI + .1, pose_(-2, .0, .01, -2, 12, -3)), (TOT, pose_(-4, .0, .0, -5, 10, -5))], t)); c["cuerpo"] = .8
    if not q: c["oR"] = dict(k="pala", s=1.155, rr=round(rr, 1), tierra=1, agujero=1); c["fijo"] = 1
    s.ch.append(c)
    g = keys_([(T_QUI - .05, [-.14, .04, -54]), (T_QUI + .11, [.42, -.02, -50]), (T_QUI + .26, [.90, .06, -30]), (T_QUI + .46, [.90, .12, -4]), (T_PLA + .02, [.90, .22, 0]), (T_PLA + .14, [.90, .02, 0])], t)
    K = [(-9, .1, dict(foot=f, L=F(70, 200), R=F(70, 200), face="k_preocupado", m=[-.6, .1, .1])), (T_TAR - .12, .12, dict(face="k_sorpresa", head=[0, -12, 0], squash=-.05)), (T_QUI - .30, .22, dict(R=[-.12, .02], L=F(140, -60), squash=0, face="k_rabia")), (T_QUI, .16, dict(R=g[:2])), (T_QUI + .3, .2, dict(lean=0, head=[0, 0, 0], L=F(110, 150), R=g[:2])), (T_PLA + .10, .05, dict(squash=.05)), (T_PLA + .22, .2, dict(squash=0, face="k_malvado", R=g[:2])), (T_ESO - .12, .2, dict(m=[-.6, .2, .3], head=[-6, 4, -5], face="k_malvado")), (T_NI - .16, .12, dict(L=F(20, 260))), (T_NI - .02, .12, dict(L=F(-100, 170), head=[-3, 0, -3])), (T_NI + .20, .13, dict(L=F(-20, 190))), (T_NI + .36, .13, dict(L=F(-110, 180))), (ult(14) + .12, .28, dict(L=F(110, 150), head=[0, 8, 0], m="camara", face=FINAL))]
    if t > T_QUI + .16: K = [(a, d, dict(k_, R=g[:2]) if "R" in k_ and a >= T_QUI else k_) for a, d, k_ in K]
    c = actua("sg", t, K, zBias=.2, moj=1.0, talk=habla(t, T_ESO, tw(14, "eso", 0, True)) or habla(t, T_NI, ult(14))); dw = math.hypot(SG[0] - 1.0, SG[1] + 1.25); mv = ss(T_QUI - .75, T_QUI - .60, t) * (1 - ss(T_QUI - .14, T_QUI, t)) + ss(T_QUI + .14, T_QUI + .24, t) * (1 - ss(T_QUI + .48, T_QUI + .60, t))
    if mv > .02: g_ = pasos_f(dw, 1.44, 1, .30); c["legIK"] = {k_: ([q_ * mv for q_ in v_] if isinstance(v_, list) else v_ * mv) for k_, v_ in g_.items()}
    suma(c, curva([(T_LLO - .3, pose_(0)), (T_LLO + .3, pose_(4, .0, .02, 5, -8, 5)), (T_LLO + .8, pose_(-4, .0, -.02, -5, 0, -5)), (T_TAR + .02, pose_(4, .02, .03, 5, -10, 5)), (T_TAR + .5, pose_(-5, .0, -.03, -8, 4, -7)), (T_QUI - .85, pose_(3, .0, .0, 3, 2, 3)), (T_QUI - .6, pose_(-6, .0, -.01, -6, 2, -6)), (T_QUI - .04, pose_(-13, -.02, -.05, -14, 6, -11)), (T_QUI + .13, pose_(11, -.01, .06, 12, -8, 10)), (T_QUI + .30, pose_(14, .0, .09, 8, 4, 6)), (T_QUI + .55, pose_(-3, .0, .02, -4, -4, -4)), (T_PLA - .04, pose_(-3, .02, .0, -3, -10, -3, -.02)), (T_PLA + .13, pose_(4, -.0, .02, 5, 12, 4, .03)), (T_PLA + .42, pose_(-2, .0, .0, -3, -2, -3)), (T_ESO + .10, pose_(-6, .0, -.03, -7, 6, -6)), (T_ESO + .42, pose_(-3, .0, -.01, -3, 0, -3)), (T_NI + .12, pose_(-8, .0, -.04, -9, 8, -8)), (T_NI + .5, pose_(-2, .0, .0, 0, 2, 0)), (ult(14) + .3, pose_(2, .0, .01, 2, 4, 2)), (TOT, pose_(0, .0, .0, 0, 2, 0))], t)); c["cuerpo"] = .8 if not mv else 1
    q and c.update(oR=dict(k="pala", s=1.107, rr=round(g[2], 1), agujero=1), fijo=1); s.ch.append(c)
    if q: s.ob += terrones(t, T_QUI, [.1, .5, .1], [.4, 1.6, .5], 9, 930, .6, 1.4, vida=1.0)
    # los otros dos, al fondo, en seco
    a1 = [.05, -.93, -1.55]; s.ob.append(dict(k="flotador", p=[.05, -.80, -1.55], r=[.10, .4, .06]))
    c = actua("f1", t, [(-9, .1, dict(foot=[a1[0], -.93, a1[2]], L=F(120, 90), R=F(120, 90), face="k_contento", m=[-.4, .2, 0])), (T_LLO + .15, .25, dict(face="k_triste", m={"dir": [0, -.8]}, L=F(190, 20))), (T_TAR, .2, dict(face="k_miedo", m=[0, -.5, .7], L=F(170, -200), R=F(170, -160))), (T_TAR + .6, .3, dict(L=F(130, -120))), (T_TAR + 1.0, .25, dict(L=F(175, -220))), (T_QUI + .25, .25, dict(face="k_contento", L=F(120, 90), R=F(120, 90))), (T_ESO, .3, dict(L=F(90, 140)))], zBias=.2); c["peso"] = 0; suma(c, curva([(T_LLO - .3, pose_(0)), (T_LLO + .35, pose_(-5, 0, 0, -7, -12, -7)), (T_TAR - .1, pose_(4, 0, 0, 5, 4, 5)), (T_TAR + .2, pose_(-9, 0, 0, -10, -10, -9)), (T_TAR + .8, pose_(-5, 0, 0, -7, -2, -7)), (T_QUI, pose_(-10, 0, 0, -12, -8, -10)), (T_QUI + .4, pose_(6, 0, 0, 8, 6, 8)), (T_PLA + .5, pose_(-3, 0, 0, -4, 0, -4)), (T_NI, pose_(4, 0, 0, 6, 6, 6)), (TOT, pose_(-2))], t)); c["legIK"] = dict(hip=[0, 480], L=[-190, -30], R=[190, -30], rotL=-20, rotR=20, kneeOut=.7); s.ch.append(c)
    s.ch.append(actua("f2", t, [(-9, .1, dict(foot=[.30, -.93, -2.9], L=F(70, 180), R=[.60, .05], face="k_contento")), (T_LLO + .15, .15, dict(R=[.50, .52], face="k_preocupado")), (T_LLO + .9, .3, dict(L=F(150, -40))), (T_TAR + .3, .3, dict(L=F(90, 170))), (T_QUI + .16, .2, dict(face="k_sorpresa", L=F(160, -60))), (T_ESO, .3, dict(L=F(80, 180)))], zBias=.2, oR=dict(k="paraguas", s=1.2, rr=4) if t > T_LLO + .3 else dict(k="paraguasE", s=1.0, rr=12, ab=.18)))
# ================= la bañera (dos cortes) =================
XB = 200
def banera(t, s):
    f = [XB - .42, -.34, -.16]; y = t - T_TAP; b = ss(0, .3, y); lv = .74 - .34 * ss(.10, 1.5, y); s.agua = dict(T=dict(y=round(lv, 3), llu=0, amp=round(.4 + .5 * b, 2), rem=[XB + .05, -.12, .17, round(.20 * b + .0001, 3)]))
    h = .20 * eo(y / .16) + .30 * eo((y - .1) / .4) if y > 0 else .02 * abs(math.sin(t * 30)) * lin(T_TAP - .3, T_TAP, t); s.offs["tapon"] = [0, round(h, 3), round(.10 * b, 3)]; s.pos["barquito"] = r3([XB + .50 - .20 * ss(0, 1.2, y) + .10 * math.sin(t * 2) , lv + .04, -.18]); s.rot["barquito"] = [0, round(.3 + 5 * ss(.1, 1.5, y), 3), round(.12 * math.sin(t * 5), 3)]
    ry = 1.0 + h * .55; R = [XB + .04, ry]
    K = [(-9, .1, dict(foot=f, L=[XB - .80, .90], R=R, face="k_contento", m=[XB + .1, .5, 0], o=[("L", 12, 10, 7)])), (T_TAP - .25, .2, dict(squash=.06, face="k_esfuerzo", head=[4, 8, 6])), (T_TAP, .10, dict(squash=-.05, face="k_sorpresa")), (T_TAP + .3, .2, dict(squash=0, lean=0, face="k_contento", head=[6, 4, 8], m=[XB + .1, .6, 0], L=F(150, -60)))]
    c = actua("po", t, K, agua="T", rz=.12, rx=.22, refl=0, zBias=.3); c["peso"] = .8; suma(c, curva([(C1, pose_(0)), (C1 + .45, pose_(-4, .0, -.02, -5, 2, -5)), (T_TAP - .30, pose_(3, .0, .01, 4, -4, 4)), (T_TAP - .08, pose_(9, -.05, .04, 10, 14, 8, .05)), (T_TAP + .10, pose_(-10, .03, -.02, -12, -14, -9, -.04)), (T_TAP + .30, pose_(-6, .0, -.02, -2, 0, -2)), (T_TAP + .55, pose_(4, .0, .0, 6, 4, 6)), (C2, pose_(1, .0, .0, 3, 2, 3))], t)); s.ch.append(c); s.hilo = [dict(pts=[r3([R[0], R[1] - .02, -.10]), r3([XB, .56 + h + .02, -.02 + .10 * b])], sag=0, n=20, suave=0, px=7, col="#dfe4e8", ink="#33383e")]
    visto(t, T_TAP + .20, T_TAP + .68) and s.fx.append(dict(t="salpica", p=[XB + .04, .74, .0], r=.16, u=round(.12 + .85 * lin(T_TAP + .18, T_TAP + .68, t), 3), n=12, leng=5, sem=3, col=["#8fc4d4", "#e4f4f8", "#3a6a78"]))
# ================= cámara =================
def V7(px, py, pz, lx, ly, lz, f): return [px, py, pz, lx, ly, lz, f]
def dr(a, b, t0, t1, e=1): return lambda t: mix(a, b, ss(t0, t1, t) if e else lin(t0, t1, t))
def rig(t): return .022 * NN(t * 1.3, 1), .018 * NN(t * 1.1, 5)
T_MAQ = T_VER + .34                                  # aquí el mundo pasa a verse en corte (la cámara va por el aire, mirando la bandera)
T_CAMB = T_BRL + .02                                 # y aquí vuelve a verse entero
def vuelo(A, B, C, t0, t1):      # arco por encima del terreno
    return lambda t: (lambda u: [((1 - u) ** 2) * a + 2 * u * (1 - u) * b + u * u * c for a, b, c in zip(A, B, C)])(ss(t0, t1, t))
L5 = V7(-.06, 1.88, 4.62, .23, .58, -.8, 50); L6 = V7(6.72, -3.34, 3.20, 6.84, -3.84, -1.0, 46); L7 = V7(.0, 1.20, 4.70, .02, .56, -.2, 46)
BAJO = V7(-.02, -2.75, 5.0, -.02, -3.12, 0, 40)
def zambullida(t):   # del borde del remolino baja con el agua hasta la cámara de pólvora, vista en corte
    return keys_([(T_DIV, V7(0, 1.95, 3.9, 0, -.25, .4, 49)), (T_CAM - .005, V7(0, .55, 1.55, 0, -1.6, .72, 40)), (T_DIV + .62, BAJO), (T_ALC - .60, V7(-.04, -2.85, 4.5, -.04, -3.20, 0, 39))], t)
BV = V7(7.72, -3.18, 4.62, 6.68, -3.80, .0, 53)
def en_tunel(t):   # de lado, corriendo con ellos y con la ola, hasta la boca del túnel
    xo = OL(t); a = V7(-.04, -2.85, 4.5, -.04, -3.20, 0, 39); b = V7(xo + .80, tun(xo + .8) + 1.40, 6.9, xo + .80, tun(xo + .8) + 1.05, 0, 42); v = mix(a, b, ss(T_ALC - .60, T_ALC + .05, t))
    return mix(v, BV, ss(T_BOC - .22, T_BOC + .24, t))
PL = [
 (-9, .1, dr(V7(-.98, 1.84, 3.22, .16, .29, -.9, 48), V7(-.80, 1.92, 3.45, .22, .36, -1.0, 48), 0, T_ALZ), 0),
 (T_ALZ - .35, .66, dr(V7(-.02, 1.86, 4.50, .36, .27, -1.7, 50), V7(.0, 1.82, 4.35, .35, .29, -1.7, 49), T_ALZ, T_MIR), 0),
 (T_MIR + .02, .55, dr(V7(-.05, .92, 3.35, -.02, .42, -.6, 42), V7(-.05, .92, 3.35, -.02, .42, -.6, 42), 0, 1), 0),
 (T0[1] - .10, .70, dr(V7(-.06, 1.10, 4.20, .04, .50, -.6, 45), V7(-.02, 1.02, 3.98, .04, .50, -.6, 44), T0[1] + .4, T_HON), 0),
 (T0[2] - .10, .70, dr(V7(.03, .84, 3.55, .01, .36, -.4, 43), V7(-.10, .74, 3.20, -.04, .30, -.3, 42), T0[2] + .4, T_MAL + .6), 0),
 (T0[3], .65, dr(V7(.14, .84, 3.75, .06, .38, -.2, 43), V7(.12, .74, 3.50, .06, .36, 0, 42), T0[3], T_CL2), 0),
 (T_MUE - .25, .50, dr(V7(.30, .60, 2.95, .26, .33, .1, 39), V7(.26, .54, 2.70, .24, .30, .2, 38), T_MUE, T_LLA - .2), 0),
 (T_LLA - .50, .70, dr(V7(.10, 1.35, 4.2, .20, .50, -.7, 47), L5, T_LLA + .2, T_PA2 - .1), 0),
 (T_ENF - .28, .02, vuelo(L5, V7(3.4, 7.6, 8.6, 3.6, -1.6, -1.4, 52), L6, T_ENF - .28, T_ENF + .62), .01),
 (T_ENF + .62, .10, dr(L6, V7(6.90, -3.38, 2.65, 6.92, -3.78, -1.0, 42), T_ENF + .62, T_BAL), 0),
 (T_SUB - .25, .02, vuelo(V7(6.90, -3.38, 2.65, 6.92, -3.78, -1.0, 42), V7(3.4, 7.6, 8.6, 3.4, -1.4, -1.4, 52), L7, T_SUB - .25, T_SUB + .62), .01),
 (T_SUB + .62, .10, dr(L7, V7(.0, 1.06, 4.45, .0, .54, .2, 43), T_SUB + .62, T_HUN), 0),
 (T_DEN - .16, .70, dr(V7(-.04, 2.85, 3.30, .05, .16, .02, 46), V7(-.02, 2.95, 2.95, .05, .02, .16, 44), T_DEN + .3, T_TOC - .2), 0),
 (T_TOC - .32, .45, dr(V7(.06, 2.65, 2.15, .11, -.16, .42, 28), V7(.06, 2.45, 2.05, .12, -.14, .44, 23), T_TOC, T_VER), 0),
 (T_VER - .05, .75, dr(V7(.30, 1.30, 6.6, .30, .95, 0, 38), V7(.30, .4, 6.6, .30, .1, 0, 38), T_VER + .5, T_DEB + .1), 1.1),
 (T_DEB - .12, .80, dr(V7(.35, -2.55, 6.0, .34, -2.72, 0, 41), V7(.50, -2.60, 5.8, .50, -2.76, 0, 41), T_DEB + .5, T_ENE), 0),
 (T_ENE - .15, 1.05, dr(V7(3.5, -3.10, 6.0, 3.5, -3.28, 0, 42), V7(5.60, -3.15, 7.3, 5.65, -3.45, 0, 44), T_ENE + .5, T_CAV + .1), 0),
 (T_CAV + .25, .95, dr(V7(.45, -2.72, 5.5, .44, -2.84, 0, 40), V7(.36, -2.74, 5.1, .35, -2.86, 0, 39), T_VOL, C1), 0),
 (C1, 0, dr(V7(XB + .02, 1.42, 4.05, XB + .02, .74, -.1, 44), V7(XB + .03, 1.36, 3.70, XB + .03, .68, -.1, 42), C1, C2), 0),
 (C2, 0, dr(V7(1.22, -2.95, 5.5, 1.22, -3.20, 0, 40), V7(1.30, -2.98, 5.1, 1.30, -3.24, 0, 39), C2, T_ECH), 0),
 (T_ARR - 1.05, .55, dr(V7(.10, -1.25, 5.9, .10, -1.42, 0, 40), V7(.04, -1.10, 5.6, .04, -1.26, 0, 40), T_ARR - .8, T_SAL), 0),
 (T_SAL - .22, .42, dr(V7(-.36, .45, 6.1, -.36, .38, 0, 41), V7(-.36, .20, 5.4, -.36, .02, 0, 40), T_SAL + .4, T_BRL), 0),
 (T_BRL - .22, .55, dr(V7(-.62, 1.50, 5.05, -.50, .22, .3, 44), V7(-.94, 1.44, 5.00, -.55, .28, .4, 45), T_BRL + .3, T_TIR + .45), .55),
 (T_POP + .10, .55, dr(V7(0, 2.15, 4.35, 0, .06, .2, 50), V7(0, 1.95, 3.9, 0, -.25, .4, 49), T_POP + .4, T_DIV), 0),
 (T_DIV, .02, zambullida, 0),
 (T_ALC - .60, .02, en_tunel, 0),
 (T_BOC + .24, .05, dr(BV, V7(7.50, -3.18, 4.62, 6.80, -3.80, -.2, 50), T_BOC + .3, T_TRI), 0),
 (T_AHR - .15, .60, dr(V7(6.98, -3.24, 4.05, 6.98, -3.84, -.5, 45), V7(7.0, -3.30, 3.20, 7.0, -3.76, -.5, 42), T_AHR, T_LLO - .7), 0),
 (T_LLO - .72, .02, vuelo(V7(7.0, -3.30, 3.20, 7.0, -3.76, -.5, 42), V7(3.4, 7.6, 8.6, 3.4, -1.4, -1.4, 52), V7(.02, 1.62, 4.75, .02, .08, .05, 46), T_LLO - .72, T_LLO + .16), .01),
 (T_LLO + .16, .10, dr(V7(.02, 1.62, 4.75, .02, .08, .05, 46), V7(.02, 1.45, 4.30, .02, .08, .05, 45), T_LLO + .16, T_QUI + .3), 0),
 (T_ESO - .42, .60, dr(V7(.62, .78, 2.75, .70, .40, -.1, 38), V7(.62, .74, 2.05, .70, .50, -.1, 36), T_ESO, TOT - .2), 0)]
def camara(t):
    v = None
    for t0, d, f, up in PL:
        if t < t0: break
        w = 1 if d == 0 or v is None else lin(t0, t0 + d, t); w = w * w * w * (w * (6 * w - 15) + 10); b = f(t); v = b if v is None or w >= 1 else mix(v, b, w)
        if 0 < w < 1 and up > .05: v[1] += up * hop(w); v[4] += .4 * up * hop(w)
    a, b = rig(t); k = .3 if T_FRO < t < T_BOC else 1; return [v[0] + a * k, v[1] + b * k, v[2]], [v[3] + a * .4, v[4] + b * .4, v[5]], v[6]
VIAJES = [(T_ENF - .28, .90), (T_SUB - .25, .87), (T_VER - .05, .75), (T_BRL - .22, .55), (T_LLO - .72, .88), (T_DIV, .62), (T_ALC - .55, .60), (T_BOC - .22, .46), (T_ENE - .15, .9), (T_CAV + .25, .9)]
# ================= fotograma =================
class S: pass
def lluvia(t, s, l, p):
    k = 1 if t < T_POP + .3 else 1 - ss(T_POP + .3, T_POP + 1.6, t) if t < T_LLO - .3 else ss(T_LLO - .05, T_LLO + .7, t)
    if k < .03 or C1 <= t < C2 or T_CAM - .05 < t < T_LLO - .5: return
    mq = T_MAQ <= t < C1 or C2 <= t < T_CAMB; B = p[0] > 4.2 and p[1] < 1.5 and not mq; ya = round(WA(t), 3) if t < T_CAM else -.93; T = round(t * 1.25, 3)
    if mq: s.bg.append(dict(t="lluvia", c=[round(l[0], 3), 1.6, 0], n=int(170 * k), s=T, ya=ya, zc=2.15, w=11))
    elif B: s.bg.append(dict(t="lluvia", c=[round(l[0], 3), round(l[1] + 1.6, 3), -6.5], n=int(150 * k), s=T, ya=ya, w=6))
    else: s.bg.append(dict(t="lluvia", c=[round(l[0], 3), round(l[1], 3), round(l[2], 3)], n=int(190 * k), s=T, ya=ya, w=6)); s.fx.append(dict(t="lluvia", c=[round(l[0], 3), round(l[1], 3), 1.6], n=int(44 * k), s=T, ya=ya, sem=3, d=3, a=.5, w=3))
def animo(t):
    if C1 <= t < C2: return "casa97"
    if T_FRO <= t < T_BOC - .02: return "tunel97"
    if t < T_POP + .5: return "lluvia97"
    if t < T_LLO - .3: return ["lluvia97", "claro97", round(ss(T_POP + .5, T_POP + 1.8, t), 3)]
    return "claro97"
def cubo_f(t):   # el cubo: vuela de las manos del sargento al casco, rebota y se queda flotando
    a = T_CLO - .22; h = [X0 + .04, .96, .78]
    if t < a: return 0
    if t < T_CLO: p = vuela(t, a, T_CLO, [.84, 1.0, -.16], h, .26); return [p[0], p[2], .3, 2.4 + 3 * (T_CLO - t), 0, p[1]]
    b = T_CLO + .52
    if t < b: u = (t - T_CLO) / .52; p = vuela(t, T_CLO, b, h, [-.92, W0, .98], .55); return [p[0], p[2], .3 + 2 * u, 2.4 - 7 * u, 0, p[1]]
    q = t - b; x, z = keys_([(b, [-.92, .98]), (T_CLA, [-1.0, -.6]), (T_SUB - .3, [-.95, -1.9]), (T_SUB + 1, [.35, -1.75]), (T_POP, [.30, -1.6])], t)
    if t < T_POP: return [x, z, .2 + .1 * q, .5 + .3 * math.sin(q * 5) * math.exp(-q), .02 - .10 * math.exp(-q * 5) * math.cos(q * 14)]
    y = t - T_POP; u = min(1, y / SECA); a = 4.85 + 6.9 * u ** 1.4; r = 2.35 - 1.30 * ss(0, .7, u); return [max(-1.05, min(1.05, r * math.cos(a))), .75 + r * math.sin(a), y * 5, .8, .02]
def deriva(t, r0, a0, xz, k=1.0):   # muebles y botas arrastrados al remolino
    if t < T_POP: return [xz[0] + .05 * math.sin(t * .7), xz[1] + .06 * math.sin(t * .5), .3 + .05 * t, .10]
    y = t - T_POP; u = min(1, y / SECA); a = a0 + 6.0 * k * u ** 1.4; r = r0 + (1.05 - r0) * ss(0, .8, u); e = ss(0, .4, y); p = mix(xz, [max(-1.0, min(1.0, r * math.cos(a))), .75 + r * math.sin(a)], e); return [p[0], p[1], .3 + 4 * y, .10 + .3 * hop(y)]
def frame(i):
    t = i / FPS; s = S(); s.i = i; s.t = t; s.ch, s.fx, s.bg, s.ob, s.hide, s.chorro, s.b = [], [], [], [], [], [], []; s.offs, s.rot, s.pos, s.flota, s.sc = {}, {}, {}, {}, {}; s.hilo = []; s.vela = None; s.velaI = 0; s.ola = None; s.agua = None; s.cs = 1; o = {}
    mq = T_MAQ <= t < C1 or C2 <= t < T_CAMB or T_CAM <= t < T_FRO
    if C1 <= t < C2: banera(t, s)
    else:
        fuera = t < T_CAM
        if t < T_ENE or C2 <= t < T_CAM or t > T_LLO - .5: franco(t, s)
        if fuera: sargento(t, s); burlones(t, s); pocero(t, s)
        capitan(t, s); mineros(t, s); mecha(t, s); torrente(t, s); final(t, s)
        # agua, barril, cosas que flotan
        w = WA(t); A = dict(y=round(w, 3), b=s.b[:9]); y = t - T_POP
        if y > 0:
            k = ss(.0, .5, y); A.update(rem=[0, .75, round(.40 + .16 * ss(0, 1, y), 3), round(min(1.15, 1.2 * k) * (1 - .55 * ss(SECA * .7, SECA, y)), 3)], amp=round(1 + 1.2 * k, 2), llu=round(.6 * (1 - k), 2))
        if t < T_LLO - .6: s.agua = dict(A=A)
        else: s.agua = {}
        if t > T_ESC - .1 and t < T_LLO + .3: s.agua["B"] = dict(y=round(WB(t), 3), amp=1.4, llu=0)
        if fuera:
            b, r = barril(t); s.pos["barril"] = r3(b); s.rot["barril"] = r3(r)
        else: s.pos["barril"] = [.62, -.21, -3.9]; s.rot["barril"] = [0, 0, 0]
        dentro = T_HUN + .10 <= t < T_POP
        if dentro: o["bar"] = [0, .75, RB]
        if T_HUN + .12 <= t < T_TOC + .14: s.pos["fondoB"] = [0, round(-.54 - .10 * ss(T_SEC, T_TOC, t), 3), .75]; k = 1 - ss(T_TOC - .02, T_TOC + .14, t); s.sc["fondoB"] = [round(max(.02, k), 3), 1, round(max(.02, k), 3)]
        if T_TOC - .1 <= t < T_MAQ: s.offs.update({q: [0, 1.055, 0] for q in TBR})
        if t >= C2: o["hoyo"] = 1
        if mq: o.update(corte=1, maqueta=1, hoyo=1)
        if t >= T_CAMB and t < T_LLO: s.hide += TBR
        if t >= T_LLO: s.hide += TBR
        s.flota = dict(cuboF=cubo_f(t), botaF=0, mesaF=deriva(t, 4.6, 4.5, [-.30, -3.9], .04))
        if t >= T_CAM: s.flota = dict(cuboF=0, botaF=0, mesaF=0)
        if t > T_LLO - .6: s.flota = dict(cuboF=0, botaF=0, mesaF=0)
        for j, (r0, a0, xz) in enumerate([(1.8, 3.6, [-1.0, -.3]), (2.5, 5.0, [.55, -2.0])]):      # botas perdidas
            if fuera and not mq: d = deriva(t, r0, a0, xz, 1 + .2 * j); s.ob.append(dict(k="bota3", p=r3([d[0], max(w, -.90) + .06 + .02 * math.sin(t * 2 + j * 2), d[1]]), r=r3([.15 * math.sin(t * 1.7 + j), d[2] + j * 2, 1.25 + .15 * math.sin(t * 2.1 + j)]), s=.95)) if t >= T_POP - .02 else None
        if T_CAM <= t < T_BOC + .3: s.hide += ["marcosT", "cristal"] if t >= T_FRO else []
        if t >= T_APA + .5: s.hide.append("mechaT")
        if t > T_COR - .5: s.hide.append("cortB")
        # golpes de cámara
        for a, dx, dy, d in ((T_PAM, 24, 26, .4), (T_CLO, 14, 20, .35), (T_CL2, 6, 16, .3), (T_PA2, 24, 26, .4), (T_HUN + .20, 16, 34, .5), (T_TOC, 5, 14, .25), *((a, 9, 18, .3) for a in T_ROM), (T_FUE, 8, 14, .3), (T_POP + .02, 44, 60, .8), (T_POP + .60, 14, 24, .4), (T_APA - .08, 20, 40, .5), (T_ESC, 40, 46, .7), (T_ESC + .62, 18, 26, .4), (T_PLA + .10, 6, 14, .25)): sacude(s, a, dx, dy, d)
        if T_ALC - .1 < t < T_BOC + .1: s.fx.append(dict(t="sacude", dx=round(9 * math.sin(i * 2.6), 1), dy=round(11 * math.sin(i * 3.7), 1), z=.025))
        for j, a in enumerate([1.0, 3.6, 7.4, 11.0, 15.2, 25.5, 29.0, T_LLO + 1.0, T_LLO + 3.4]):      # artillería lejana
            y = t - a; X = [-9, 6, 9, -7, 11, -6, 5, -5, 6][j]
            if 0 <= y < 2.0 and fuera or (0 <= y < 2 and j > 6): P = [X, 1.6, -34]; s.ob += [dict(k="humo3", p=r3([P[0] + (H(k, 80 + j) - .5) * 2 * eo(y), P[1] + 3.0 * H(k, 81 + j) * eo(y / 1.2), P[2]]), s=round(1.2 + 2.4 * eo(y / 1.5) * H(k, 82 + j), 2), o=round(.6 * (1 - y / 2), 2), col="#7f7a80") for k in range(6)]; y < .12 and s.ob.append(dict(k="chispa3", p=[X, 2.2, -33.5], s=1.8, o=.7))
    p, l, f = camara(t); lluvia(t, s, l, p)
    for t0, d in VIAJES:
        if visto(t, t0 + .1, t0 + d - .1): s.fx.append(dict(t="zoomb", k=round(.11 * hop((t - t0 - .1) / (d - .2)), 3), x=540, y=880))
    for c in CORTES:
        if visto(t, c, c + .13): s.fx.append(dict(t="barrido", dx=round(420 * (1 - (t - c) / .13))))
    o.update(t=round(t, 3), mood=animo(t), p=r3(p), l=r3(l), fov=round(f, 3), chars=s.ch, fx=s.fx, bgfx=s.bg, obj3=s.ob, hide=s.hide, offs={k: r3(v) for k, v in s.offs.items()}, rot=s.rot, pos=s.pos, sc=s.sc, flota=s.flota, agua=s.agua, hilo=s.hilo)
    if s.chorro: o["chorro"] = s.chorro; o["csoc"] = s.cs
    if s.ola: o["ola"] = s.ola
    if s.vela: o["vela"] = r3(s.vela); o["velaI"] = round(s.velaI, 2)
    return o
def segmentos(Fs):   # quien vuelve a escena después de faltar es otra «pista»: así la inercia no arrastra su pose vieja
    U = {}; C = {}; X = {}
    for i, f in enumerate(Fs):
        for c in f["chars"]:
            w = c["who"]
            if w not in U or i - U[w] > 2 or math.dist(c["foot"], X[w]) > .55: C[w] = C.get(w, 0) + 1
            U[w] = i; X[w] = c["foot"]; c["id"] = w if C[w] == 1 else f"{w}{C[w]}"
    return Fs
def todos(): return segmentos([frame(i) for i in range(round(TOT * FPS))])
_g = lambda q, t, f=.8, l=1: dict(quien=q, t=t, tipo="casco", fuerza=f, lado=l)
EV = dict(cortes=[C1, C2], golpes=[_g("po", T_PAM, .9), _g("sg", T_PAM + .03, .6), _g("f1", T_PAM + .04, .6), _g("po", T_CLO, 1.5, -1), _g("sg", T_HON, .9), _g("po", T_CL2, .6), _g("po", T_MUE, .4), _g("f1", T_PA2 + .04, .8), _g("f2", T_PA2 + .04, 1.0), _g("sg", T_HUN + .28, .8), _g("po", T_DEN + .36, .7), _g("po", T_TOC, .4), *(_g("po", a, .5) for a in T_ROM), _g("po", T_FUE, .8), _g("sg", T_POP + .05, 1.0), _g("f1", T_POP + .1, 1.0), _g("po", T_POP + .62, .9), _g("ca", T_ESC + .36, 1.4), _g("m1", T_ESC + .68, 1.0), _g("m3", T_ESC + .52, .9), _g("po", T_QUI + .04, .8, -1), _g("sg", T_PLA + .12, .4)],
     sucio=[dict(quien="sg", t=T_HON, a=.9), dict(quien="sg", t=CAV[0] + .74, a=.5), dict(quien="po", t=T_SEC, a=.35), dict(quien="ca", t=T_ESC + .4, a=.55), dict(quien="m1", t=T_ESC + .5, a=.4), dict(quien="m2", t=T_ESC + .5, a=.4), dict(quien="m3", t=T_ESC + .5, a=.4)])
if __name__ == "__main__":
    m = sys.argv[1]
    if m == "frames": print(json.dumps(dict(F=todos(), EV=EV)))
    elif m == "words": print(json.dumps(WORDS, ensure_ascii=False))
    elif m == "plan": print("TOT", TOT, "cortes", round(C1, 2), round(C2, 2)); [print(l + 1, round(a, 2), LINES[l][0][:50]) for l, a in enumerate(T0)]; print({k: round(v, 2) for k, v in globals().items() if k.startswith("T_") and isinstance(v, float)})
