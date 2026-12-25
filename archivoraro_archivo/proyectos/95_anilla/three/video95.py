# video95.py — VÍDEO ENTERO del 95 «La anilla» (sin voz: tiempos provisionales; con voz, voz95.json).
# python3 video95.py frames|words|key "t1,t2"|plan     (los fotogramas pasan después por pasa95.js: miradas, inercia, golpes, suciedad, codos)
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
HFT = json.load(open(os.path.join(AQ, "hf95.json")))
def hf(x, z):   # altura del barro
    i = max(0, min(31.999, (x + 3) / .25)); j = max(0, min(51.999, (z + 11) / .25)); a, b = int(i), int(j); u, v = i - a, j - b
    return (HFT[b][a] * (1 - u) + HFT[b][a + 1] * u) * (1 - v) + (HFT[b + 1][a] * (1 - u) + HFT[b + 1][a + 1] * u) * v
# ================= guion =================
LINES = [
 ("Este soldado le lanza su última granada a la ametralladora que los acribilla… sin quitarle la anilla.", 5.7),
 ("Su sargento se tira de los pelos: «¡Era la última… y se la has regalado!»", 4.4),
 ("Él ni parpadea: «Regalada, no. Prestada.»", 3.0),
 ("Y se pone más raro. Se tumba en el barro… y se enrolla un hilo en el dedo.", 5.2),
 ("Los demás ya le llaman «el pescador». «Pescador, ¿pican?»", 3.7),
 ("Enfrente, el ametrallador está teniendo el día más fácil de su guerra: cada granada que le tiran… la caza al vuelo y la devuelve.", 7.9),
 ("Pero esta llega rebozada en barro… y con la anilla puesta.", 4.0),
 ("Se parte de risa: «¡Ni usarlas saben! Esta me la quedo.» Y la guarda en su caja.", 5.6),
 ("«¡Tira ya!», le suplica el sargento. «Todavía no.»", 3.9),
 ("La tapa se cierra… y ese es su error.", 3.0),
 ("Verás: una chispa sola no es nada. Dentro de una caja de fuegos artificiales… es otra cosa.", 5.9),
 ("Y en esa caja hay otras cien granadas.", 2.8),
 ("El pescador tira… clic.", 2.5),
 ("El ametrallador abre la caja. Cien granadas. Una sin anilla. ¿Cuál?", 5.2),
 ("¡BUM! El nido entero salta por los aires.", 4.0),
 ("Y por el barro vuelve la anilla, dando saltitos… hasta su dedo.", 4.7),
 ("El sargento se quita la gorra: «Enhorabuena… ¿quién es la afortunada?»", 4.6)]
GAP = .14; VEL = .80; GAPX = {4: .40, 5: .75, 7: .1, 12: .35, 13: 1.05, 14: .35}      # pausas largas: el sargento chamuscado · el clic · el segundo de silencio · los trozos por el aire
def reparte(txt, t0, d, l):
    ws = txt.split(); peso = [len(re.sub(r"\W", "", w)) ** .75 + 1.1 + (2.6 if w[-1] in "….:»" or w.endswith("!»") else 1.2 if w[-1] in ",?" else 0) for w in ws]; k = d / sum(peso); out = []; t = t0
    for w, p in zip(ws, peso): out.append([round(t, 3), round(t + p * k * .92, 3), w, l]); t += p * k
    return out
WORDS = []; T0 = []; t = .10
AL = os.path.join(AQ, "voz95.json")      # con la voz: [[ini, fin, palabra, línea]…]
if os.path.exists(AL):
    WORDS = json.load(open(AL)); T0 = [min(w[0] for w in WORDS if w[3] == l) for l in range(len(LINES))]
else:
    for l, (txt, d) in enumerate(LINES): T0.append(t); WORDS += reparte(txt, t, d * VEL, l); t += d * VEL + GAP + GAPX.get(l, 0)
TOT = round((WORDS[-1][1] + 1.15) * FPS) / FPS
_n = lambda s: re.sub(r"[^a-záéíóúñ]", "", s.lower())
def tw(l, w, k=0, fin=False): L = [x for x in WORDS if x[3] == l and _n(x[2]) == _n(w)]; return L[k][1 if fin else 0]
def ult(l): return [x for x in WORDS if x[3] == l][-1][1]
def habla(t, a, b): return round(.22 + .46 * math.sin((t - a) * 8.6 + .5) ** 2, 2) if a <= t < b else None
# ================= personajes =================
HH = dict(pz=1.20, sz=1.42, u1=1.34, u2=1.32, am=1.55, yu=1.30, ve=1.18)
SHY = dict(pz=(1174, 1184), sz=(534, 544), u1=(1034, 1044), u2=(894, 904), am=(1074, 1084), yu=(734, 744), ve=(1094, 1104))
F = lambda x, y, **k: dict(d=[round(x, 1), round(y, 1)], hand="fist", **{**dict(front=1), **k})
def M(who, foot, P, lado, rot=0, lean=0, **k):   # mano en un punto del mundo (también tumbado con rot; cuenta la inclinación del tronco)
    s = 1700 / HH[who]; a = -(rot) * pi / 180; x = (P[0] - foot[0]) * s; y = -(P[1] - foot[1]) * s
    X = 595 + x * math.cos(a) - y * math.sin(a); Y = 2100 + x * math.sin(a) + y * math.cos(a); l, r = SHY[who]; k.setdefault("front", 1)
    return F(305 - X, Y - l, **k) if lado == "L" else F(X - 888, Y - r, **k)
STEP = 420
def anda(dist, amp=1.0, Hh=1.25):
    s_m = STEP * Hh / 2000; p = dist / (2 * s_m); o = {}
    for f, off in (("L", 0), ("R", .5)):
        u = (p + off) % 1
        if u < .5: x = STEP / 2 - STEP * u / .5; y = 0; rt = 0
        else: v = (u - .5) / .5; v = v * v * (3 - 2 * v); x = -STEP / 2 + STEP * v; y = -95 * math.sin(pi * v) * amp; rt = 18 * math.sin(pi * v)
        o[f] = [round(x * amp, 1), round(y, 1)]; o["rot" + f] = round(rt, 1)
    ph = 4 * pi * p
    return dict(hip=[round(10 * math.sin(2 * pi * p) * amp, 1), round(26 - 18 * (1 - abs(math.cos(ph))) * amp, 1)], L=o["L"], R=o["R"], rotL=o["rotL"], rotR=o["rotR"], kneeOut=.35)
def mezcla(a, b, u):
    d = dict(b if u > .4 else a); d["d"] = [round(x + (y - x) * u, 1) for x, y in zip(a["d"], b["d"])]; return d
NUM = ("lean", "squash", "y", "rot", "hip"); VEC = ("head", "foot"); DIS = ("face", "m", "oL", "oR", "talk", "mano", "fijo", "singorra", "air", "zBias", "corte", "quem")
def actua(who, t, K, **fijo):
    """K = [(cuándo, cuánto tarda, {L, R, lean, head, squash, y, foot, rot, face, m, oL, oR, o})…]: cada pose se funde con la anterior. L/R = F(…) o [x,y] del mundo.
    o = [(lado, ax, ay, frecuencia)…]: gesto vivo encima de la pose, que entra y sale suave. m = a dónde mira."""
    n = dict(lean=0, squash=0, y=0, rot=0, hip=0); v = dict(head=[0, 0, 0], foot=[0, 0, 0]); d = {}; arm = dict(L=F(70, 230), R=F(70, 230)); osc = []; W = []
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
    for u, q in W:
        for l in "LR":
            if l in q: b = q[l]; b = M(who, ft, b, l, rot) if isinstance(b, list) else b; arm[l] = mezcla(arm[l], b, u)
    for i, (u, q) in enumerate(W):
        w = u
        for u2, _ in W[i + 1:]: w *= 1 - u2
        for l, ax, ay, fr in q.get("o", []):
            c = math.sin((t - K[i][0]) * fr) * w
            if l in "LR": arm[l] = dict(arm[l], d=[round(arm[l]["d"][0] + ax * c, 1), round(arm[l]["d"][1] + ay * c, 1)])
            elif l == "h": v["head"] = [v["head"][0], v["head"][1] + ay * c, v["head"][2] + ax * c]
            elif l == "l": n["lean"] += ax * c; n["squash"] += ay * c
            elif l == "y": ft[1] += ax * c * c
    o = dict(who=who, id=who, foot=r3(ft), face=d.pop("face", "k_contento"), pose=arm, lean=round(n["lean"], 3), squash=round(n["squash"], 4), head=[round(x, 2) for x in v["head"]], zBias=.30)
    m = d.pop("m", None)
    if m: o["miraA"] = m
    if abs(rot) > .3: o["rot"] = round(rot, 2); o["tumba"] = round(math.sin(rot * pi / 180), 3); o["suelo"] = -.10
    if abs(n["hip"]) > 1: h = n["hip"]; o["legIK"] = dict(hip=[0, round(h, 1)], L=[round(-.4 * h, 1), 0], R=[round(.4 * h, 1), 0], rotL=-10, rotR=10, kneeOut=.55)
    o.update({k: x for k, x in d.items() if x is not None}); o.update({k: x for k, x in fijo.items() if x is not None}); return o
def camina(c, x, x0, H_, amp=1.0): c["legIK"] = anda((x - x0), amp, H_)
def keys_(K, t):
    if t <= K[0][0]: return K[0][1]
    for (a, x), (b, y) in zip(K, K[1:]):
        if t <= b: return x + (y - x) * ss(a, b, t) if not isinstance(x, list) else mix(x, y, ss(a, b, t))
    return K[-1][1]
def polvareda(c, x, n=14, r=.12, sd=50, v=1.0):
    k = max(0, 1 - x / .55); return [[round(c[0] + math.cos(j / n * 6.28 + H(j, sd)) * (.12 + .75 * v * eo(x / .5) * (.5 + H(j, sd + 1))), 3), round(c[1] + .04 + .55 * v * x * H(j, sd + 2), 3), round(c[2] + math.sin(j / n * 6.28) * .25, 3), round(r * 1.5 * (.5 + .8 * H(j, sd + 3)) * (.5 + x * 1.6) * k, 4)] for j in range(n)]
BARRO = dict(col="#8d7078", som="#6d545e", ink=.7, ic="#4a3742"); HUMOF = dict(col="#f3ece6", som="#d3c6c4", ink=.5, ic="#8e7c80"); NEGRO = dict(col="#5a4c55", som="#40343c", ink=.6, ic="#2c2228")
def terrones(t, t0, P, V, n, sd, s0=.8, disp=.9, k="terronP", vida=1.5):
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
    if 0 <= y < d: s.fx.append(dict(t="chispa", p=r3(P), r=round(r * (1 - .6 * y / d), 1)))
def bum(s, t0, P, sc=1.0, sd=70, n=13):   # granada que estalla: fogonazo, humo y tierra
    y = s.t - t0
    if not 0 <= y < 1.6: return
    if y < .30: s.ob += [dict(k="chispa3", p=r3([P[0] + (H(j, sd) - .5) * .7 * sc, P[1] + .15 + H(j, sd + 1) * .7 * sc, P[2] + .3]), s=round(sc * (.5 + .7 * H(j, sd + 2)) * (1 - .4 * y / .3), 2), o=round(.8 * (1 - y / .3), 2), col=["#ffc050", "#ff8a30", "#ffe090"][j % 3]) for j in range(9)]
    s.ob += [dict(k="humo3", p=r3([P[0] + (H(j, sd + 4) - .5) * 1.5 * sc * eo(y / .5), P[1] + .2 + (.9 * H(j, sd + 5) + .5 * y) * sc, P[2] + (H(j, sd + 6) - .5) * .5]), s=round(sc * (.5 + 1.0 * eo(y / .6)) * (.6 + .6 * H(j, sd + 7)), 2), o=round(.75 * max(0, 1 - y / 1.5), 2), col=["#d8c4c0", "#a08c96", "#7c6276"][j % 3]) for j in range(n)]
    s.ob += terrones(s.t, t0, P, [0, 4.0 * sc, .8], 14, sd + 11, .9, 3.4)
# ================= sitios =================
N = [1.2, .80, -9.4]; n = lambda x, y, z: [round(N[0] + x, 3), round(N[1] + y, 3), round(N[2] + z, 3)]
nh = lambda x, y: [N[0] + x, N[1] + y]                 # punto del nido para una mano
PISO = .12; BOCA = n(1.02, .73, .97); X1 = 200
P1 = [-.34, -.10, .25]; PT = [.58, .13, .22]; PF = [.42, -.10, .28]      # pescador: de pie · tumbado (pies) · al final
AMT = n(-.72, PISO, -.12); AM = n(-.14, PISO, .42); AMB = n(.46, PISO + .22, -.32); AYU = n(-1.08, PISO, -.30); MUZ = n(-1.14, 1.0, 1.55)
CASQ = [-.10, 1.50]
# ================= momentos =================
T_LAN = tw(0, "lanza") + .12; T_AME = tw(0, "ametralladora") - .12; T_SIN = tw(0, "sin") - .10; T_ANI0 = tw(0, "anilla.") - .05
T_SG = T0[1] - .34; T_PEL = tw(1, "pelos:") - .06; T_ERA = tw(1, "«¡Era"); T_KIC = tw(1, "has") - .10; T_TIN = tw(1, "regalado!»") + .22
T_PZ = T0[2] - .20; T_REG = tw(2, "«Regalada,"); T_PRE = tw(2, "Prestada.»") - .08
T_RAR = T0[3] - .05; T_TUM = tw(3, "tumba") - .16; T_PLO = T_TUM + .40; T_HIL = tw(3, "enrolla") - .22; T_DED = tw(3, "dedo.") - .05
T_BUR = T0[4] - .42; T_ELP = tw(4, "«el") - .05; T_PES = tw(4, "«Pescador,"); T_PIC = tw(4, "¿pican?»"); T_TIG = T_PIC + .34
T_ENF = T0[5] - .22; T_FAC = tw(5, "más") - .1; T_P1 = tw(5, "granada") + .12; T_P2 = tw(5, "tiran…") + .10; T_P3 = tw(5, "vuelo") - .12; T_DEV = tw(5, "devuelve.") - .08; T_LLE = T_DEV + .55; T_SZB = T_LLE + .36
T_EST = T0[6] - .30; T_PLF = T_EST + .62; T_CAZ = tw(6, "barro…") + .22; T_CON = tw(6, "con") - .08; T_ANI = tw(6, "anilla") - .04
T_RIS = T0[7] - .02; T_NI = tw(7, "«¡Ni"); T_SAB = tw(7, "saben!") - .06; T_ESTA = tw(7, "Esta") - .06; T_ABR = tw(7, "guarda") - .28; T_MET = tw(7, "caja.") - .06
T_TIY = T0[8] - .34; T_SUP = tw(8, "suplica") - .05; T_TOD = tw(8, "«Todavía")
T_TAP = T0[9] - .30; T_CIE = tw(9, "cierra…") - .02; T_ERR = tw(9, "error.") - .08
C1 = T0[10] - .06; T_CHI = tw(10, "chispa") - .10; T_NAD = tw(10, "nada.") - .06; T_DEN = tw(10, "Dentro") - .10; T_CAJ = tw(10, "caja") - .05; T_FUE = tw(10, "artificiales…") - .02; T_OTR = tw(10, "otra") - .05
C2 = T0[11] - .06; T_CIEN = tw(11, "cien") - .1; T_CI2 = ult(11) - .06
T_PE2 = T0[12] - .24; T_TIR = tw(12, "tira…") + .02; T_CLI = tw(12, "clic.") - .02
T_AB2 = tw(13, "abre") - .04; T_CG = tw(13, "Cien") - .05; T_UNA = tw(13, "Una") - .02; T_CUA = tw(13, "¿Cuál?") - .02; T_HAL = T_CUA + .30
T_BUM = T0[14] - .02; T_SAL = min(tw(14, "salta") - .10, T_BUM + .85)
T_VUE = T0[15] - .12; T_DEDO = tw(15, "dedo.") + .02
T_QUI = tw(16, "quita") - .06; T_CAS = tw(16, "gorra:") - .04; T_ENH = tw(16, "«Enhorabuena…"); T_QUIEN = tw(16, "¿quién"); T_AFO = tw(16, "afortunada?»")
CORTES = [C1, C2]
# ================= cosas que se mueven solas =================
GK = [(T_LAN, [.40, 1.62, .10]), (T_LAN + .62, [.42, 3.15, -2.9]), (T_SIN, [.50, 2.90, -4.2]), (T_SG + .1, [.62, 2.80, -4.8])]
def gran1(t):   # la granada prestada: sale, flota a cámara lenta y se pierde en el cielo hasta ser una estrella
    if t < T_LAN or t > T_TIN: return None
    if t <= T_LAN + .62: u = lin(T_LAN, T_LAN + .62, t); a, b = GK[0][1], GK[1][1]; p = [a[0] + (b[0] - a[0]) * eo(u, 1.6), a[1] + (b[1] - a[1]) * eo(u, 2.2), a[2] + (b[2] - a[2]) * eo(u, 1.6)]
    elif t <= T_SG + .1: p = keys_(GK[1:], t)
    else: u = lin(T_SG + .1, T_TIN, t); a = GK[3][1]; p = [a[0] + .9 * u, a[1] + 6.4 * eo(u, 1.7), a[2] - 20 * u ** 1.2]
    y = t - T_LAN; g = 9 * eo(min(y, .62) / .62, 1.5) + 1.15 * max(0, y - .62) + 5 * max(0, t - T_SG - .1); return dict(k="granL", p=r3(p), r=[round(.35 + .5 * math.sin(g * .5), 3), round(g * .22, 3), round(-.5 - g, 3)], s=round(1.75 + 1.6 * lin(T_SG, T_TIN, t), 2))
def tapa(t):   # ángulo de la tapa
    v = 0
    v = -1.72 * back(lin(T_ABR, T_ABR + .26, t), 1.5) if t >= T_ABR else 0
    if t >= T_CIE - .20: u = lin(T_CIE - .20, T_CIE, t); v = -1.72 * (1 - u * u) if t < T_CIE else -.10 * hop((t - T_CIE) / .12)
    if t >= C2 - .05: v = -.95 * (1 - lin(T_CI2 - .16, T_CI2, t) ** 2) if t < T_CI2 else -.10 * hop((t - T_CI2) / .12)
    if t >= T_CLI: v = -.07 * hop((t - T_CLI) / .14)
    if t >= T_AB2: v = -1.76 * back(lin(T_AB2, T_AB2 + .20, t), 2.2)
    return v
def vuela(t, a, b, A, B, h):   # parábola de A a B
    u = lin(a, b, t); return [A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u + 4 * h * u * (1 - u), A[2] + (B[2] - A[2]) * u]
# anilla que vuelve: (cuándo toca, dónde, altura del bote siguiente)
_D = T_DEDO - T_VUE; VB = [(T_VUE - .80, [1.45, 6.4, -7.4], .2), (T_VUE + .10 * _D, [1.75, hf(1.75, -6.9) + .05, -6.9], .55), (T_VUE + .27 * _D, [1.40, hf(1.40, -5.35) + .05, -5.35], .95), (T_VUE + .45 * _D, [1.95, .98, -3.75], .50),
      (T_VUE + .57 * _D, [1.25, hf(1.25, -2.3) + .06, -2.3], 0), (T_VUE + .70 * _D, [.92, hf(.92, -1.35) + .06, -1.35], .62), (T_VUE + .84 * _D, [.52, 1.27, .16], .34), (T_DEDO, [PF[0] + .52, .86, .30], 0)]
T_ENC = T_DEDO + .44      # la anilla queda encajada en el dedo
def en_dedo(t):   # último tramo: aro de verdad (3D) que cae sobre la mano, da vueltas como un aro de gimnasia, encoge y encaja. pasa95.js lo coloca en la mano real (u: vuelo · d: cuánto le falta para llegar a la bola · b: inclinación · f: giro sobre sí mismo · s: tamaño)
    a = VB[6][0]; u = lin(a, T_DEDO, t); v = lin(T_DEDO - .06, T_ENC, t); y = t - T_ENC; g = math.exp(-y * 9) * math.sin(y * 26) if y > 0 else 0
    return dict(u=round(u, 4), A=VB[6][1], h=VB[6][2], d=round(.08 * (1 - ss(0, 1, v)) + .012 * g, 4), b=round(15 + 360 * (1 - eo(u, 1.6)) + 17 * math.sin(v * 11) * (1 - v) + 6 * g, 2), f=round(-720 * (1 - eo(v, 2.0)), 2)), round(1.75 + (1.36 - 1.75) * ss(0, 1, v) - .16 * g, 4)
def anilla2(t):
    for j in range(len(VB) - 1):
        a, A, h = VB[j]; b, B, _ = VB[j + 1]
        if a <= t < b:
            u = lin(a, b, t); p = vuela(t, a, b, A, B, h); y = t - a
            r = [[.3, .4 + 3 * u, 6.3 * u], [.2 + 6.3 * u, .5, .4], [.1, 9.4 * u, .5], [1.2 * hop(u), .4, -9 * u], [0, .35, -11 * u], [.2, 12.6 * u, .3], [6.3 * u, .4, .3]][j]
            if h == 0: p[1] = hf(p[0], p[2]) + .16      # rueda de canto
            return p, r, j
    return None
def humo_nido(t, k=1.0): return [dict(k="humo3", p=r3(n(-1.2 + 2.6 * H(i, 1) + .25 * math.sin(t * .7 + i), .3 + 4.4 * (((i / 26) + t * .07) % 1), -.6)), s=round(1.1 + 2.1 * (((i / 26) + t * .07) % 1), 2), o=round(.72 * k * (1 - (((i / 26) + t * .07) % 1) ** 3), 2), col=["#a88a98", "#8a6e80", "#c8a8b0"][i % 3]) for i in range(26)] + [dict(k="chispa3", p=n(-1.2 + 2.4 * H(i, 3), .15 + .5 * H(i, 4), .4), s=round((.4 + .5 * H(i, 5)) * (.85 + .25 * math.sin(t * 9 + i * 2)), 2), o=round(.8 * k, 2), col="#ff9a40") for i in range(12)]
def linea(a, b, tenso, k=9):   # hilo: por el barro (0) → recto y tenso (1)
    P = []; via = [(0, a[0], a[2]), (.25, .36, -2.0), (.5, .62, -4.4), (.72, 1.05, -6.3), (.93, 1.75, -8.1), (1, b[0], b[2])]
    for j in range(k + 1):
        u = j / k; i = max(q for q in range(len(via) - 1) if via[q][0] <= u); A, B = via[i], via[i + 1]; w = (u - A[0]) / (B[0] - A[0]); x, z = A[1] + (B[1] - A[1]) * w, A[2] + (B[2] - A[2]) * w
        q = mix(a, b, u); y = hf(x, z) + .03 if 0 < j < k else q[1]; p = mix([x, y, z], q, tenso); p[1] = max(p[1], hf(p[0], p[2]) + .03) if 0 < j < k else p[1]; P.append(r3(p))
    return P
def comba(a, b, t, tenso, k=18):   # el hilo entero por el aire: una sola curva del dedo al nido, que se mece y con el tirón queda recta
    P = []
    for j in range(k + 1):
        u = j / k; q = mix(a, b, u); w = 4 * u * (1 - u) * max(0, 1 - tenso); q[0] += w * .05 * math.sin(t * 1.3); q[1] -= w * (.34 + .025 * math.sin(t * 2.1)); q[1] = max(q[1], hf(q[0], q[2]) + .10) if 0 < j < k else q[1]; P.append(r3(q))
    return P
def traza(t, a, b, te):   # visto desde la trinchera, el hilo va por el aire (comba); en los planos del nido llega por el barro (linea); el paso se hace dentro del viaje de cámara
    k = 1 if t < T_ENF + 1 else ss(T_TIY, T_TIY + .45, t) if t < T_TAP else 1 - ss(T_TAP + .15, T_TAP + .6, t) if t < C1 else ss(T_PE2 + .1, T_PE2 + .5, t) if t < T_TIR + .12 else 0
    if k <= 0 or t < T_HIL + .1: return dict(pts=linea(a, b if t > T_HIL + .1 else n(-.05, .30, 1.7), te), n=8)
    return dict(pts=[r3(mix(p, q, k)) for p, q in zip(linea(a, b, min(1, te), 18), comba(a, b, t, te))], n=3)
# ================= cámara =================
def V7(px, py, pz, lx, ly, lz, f): return [px, py, pz, lx, ly, lz, f]
def dr(a, b, t0, t1, e=1): return lambda t: mix(a, b, ss(t0, t1, t) if e else lin(t0, t1, t))
def rig(t): return .030 * NN(t * 1.3, 1), .026 * NN(t * 1.1, 5)
def cam_g1(t): g = gran1(min(max(t, T_LAN), T_TIN - .01))["p"]; return V7(.02 + .3 * g[0], .5 + .62 * g[1], g[2] + 4.0, g[0] * .7, g[1] * .82, g[2] - 1, 45)
def cam_dev(t): u = lin(T_DEV, T_LLE, t); return mix(V7(1.2, 2.6, -1.8, 1.3, 2.3, -9, 48), V7(.36, 1.42, 4.5, .36, .78, -1, 46), ss(0, 1, u))
def cam_an(t):
    q = anilla2(min(max(t, VB[0][0]), VB[3][0] + .25)); p = q[0]; u = ss(T_VUE, T_DEDO, t); return V7(p[0] - .10, max(1.10, hf(p[0], p[2]) + 1.05), p[2] + 3.0, p[0] + .02, hf(p[0], p[2]) * .7 + .55 + .32 * max(0, p[1] - 1.2), p[2] - 1.5, 45)
nx, nz = N[0], N[2]
PL = [   # (cuándo empieza, cuánto dura el viaje, plano, cuánto pasa por encima)
 (-9, .1, dr(V7(-.02, .75, 3.95, .0, 1.13, -1, 42), V7(-.06, .82, 3.70, .02, 1.16, -1, 42), 0, T_LAN), 0),
 (T_LAN - .02, .40, cam_g1, 0),
 (T_AME - .25, .60, dr(V7(.40, 1.75, -2.2, 1.12, 2.02, -9.4, 44), V7(.80, 1.95, -3.2, 1.10, 1.98, -9.4, 44), T_AME, T_SIN), 0),
 (T_SIN - .15, .60, dr(V7(.34, 2.15, -1.2, .88, 2.62, -6, 43), V7(.52, 2.30, -1.7, .88, 2.62, -6, 42), T_SIN, T_SG), 0),
 (T_SG, .70, dr(V7(.42, 1.36, 5.15, .42, 1.12, -1, 46), V7(.40, 1.36, 4.85, .40, 1.14, -1, 46), T_SG + .3, T_PZ), .5),
 (T_PZ, .60, dr(V7(.20, 1.22, 4.2, .20, 1.02, -1, 44), V7(.10, 1.14, 3.7, .10, .96, -1, 43), T_PZ, T_RAR), 0),
 (T_RAR - .05, .60, dr(V7(.36, 1.28, 4.6, .34, .94, -1, 45), V7(.24, 1.14, 4.3, .20, .76, -.8, 45), T_RAR, T_PLO), 0),
 (T_HIL - .30, .70, dr(V7(.0, .85, 3.2, .0, .50, -.7, 39), V7(.06, .92, 2.9, .06, .56, -.7, 38), T_HIL, T_BUR), 0),
 (T_BUR, .60, dr(V7(.16, 1.25, 4.9, .18, .85, -.8, 46), V7(.26, 1.15, 4.45, .24, .84, -.8, 45), T_BUR, T_ENF), 0),
 (T_ENF, .85, dr(V7(nx + .36, 2.45, -3.3, nx + .34, 1.80, nz, 43), V7(nx + .40, 2.35, -3.6, nx + .36, 1.80, nz, 43), T_ENF, T_P1 - .5), 1.0),
 (T_P1 - .75, .60, dr(V7(nx + .12, 2.45, -3.5, nx + .10, 2.20, nz, 46), V7(nx + .34, 2.35, -3.6, nx + .26, 2.18, nz, 46), T_P1 - .5, T_DEV), 0),
 (T_DEV + .02, .55, cam_dev, .6),
 (T_LLE - .05, .30, dr(V7(.30, 1.40, 4.6, .34, .82, -1, 45), V7(.40, 1.35, 4.2, .42, .84, -1, 45), T_LLE, T_EST), 0),
 (T_EST, .70, dr(V7(-.05, 1.05, -2.5, .60, .72, -9, 48), V7(.62, 1.35, -3.9, 1.22, 1.15, -9, 47), T_EST + .3, T_CAZ), .8),
 (T_CAZ - .25, .65, dr(V7(nx + .20, 2.22, -4.0, nx + .14, 1.92, nz, 41), V7(nx + .16, 2.16, -4.7, nx + .08, 1.96, nz, 41), T_CAZ, T_RIS), 0),
 (T_RIS + .25, .80, dr(V7(nx - .02, 2.36, -3.7, nx - .08, 1.92, nz, 43), V7(nx + .10, 2.35, -4.1, nx + .02, 1.90, nz, 43), T_RIS, T_ESTA), 0),
 (T_ABR - .45, .60, dr(V7(nx + .54, 2.85, -4.0, nx + .52, 1.70, nz + .2, 45), V7(nx + .64, 2.75, -4.4, nx + .62, 1.60, nz + .2, 45), T_ABR, T_TIY), 0),
 (T_TIY, .80, dr(V7(.05, 1.32, 4.7, .08, 1.02, -.8, 46), V7(.20, 1.15, 3.9, .22, .90, -.8, 45), T_TIY + .3, T_TAP), 1.0),
 (T_TAP, .75, dr(V7(nx + .92, 2.30, -4.4, nx + .90, 1.56, nz + .2, 43), V7(nx + .92, 2.20, -4.7, nx + .90, 1.50, nz + .2, 43), T_TAP, T_CIE + .2), 1.0),
 (T_ERR - .70, .75, dr(V7(nx + .96, 2.10, -5.0, nx + .94, 1.46, nz + .3, 42), V7(nx + .98, 2.02, -5.35, nx + .96, 1.38, nz + .3, 42), T_ERR - .5, C1), 0),
 (C1, 0, dr(V7(X1 - .92, 1.20, 4.1, X1 - .86, .84, -1.2, 42), V7(X1 - .78, 1.10, 3.6, X1 - .78, .72, -1.2, 42), C1, T_NAD + .2), 0),
 (T_DEN - .1, .65, dr(V7(X1 + .0, 1.25, 5.0, X1 + .02, .92, -1.2, 44), V7(X1 + .06, 1.20, 4.7, X1 + .06, .90, -1.2, 44), T_DEN, T_FUE), 0),
 (T_FUE - .05, .60, dr(V7(X1 + .0, 1.45, 5.0, X1 + .04, 1.80, -1.6, 54), V7(X1 + .06, 1.40, 4.7, X1 + .08, 1.95, -1.6, 55), T_FUE, C2), 0),
 (C2, 0, dr(V7(nx + .88, 2.44, -4.1, nx + .84, 1.62, nz + .3, 45), V7(nx + .90, 2.36, -4.5, nx + .86, 1.56, nz + .3, 45), C2, T_CI2), 0),
 (T_PE2, .75, dr(V7(-.10, 1.42, 4.1, .16, .53, -1.6, 44), V7(-.08, 1.36, 3.8, .18, .52, -1.6, 44), T_PE2, T_TIR + .3), 1.0),
 (T_TIR + .10, .50, dr(V7(nx + .92, 2.16, -4.7, nx + .92, 1.46, nz + .2, 43), V7(nx + .96, 2.06, -5.0, nx + .95, 1.40, nz + .2, 42), T_TIR + .2, T0[13]), .5),
 (T0[13] - .18, .60, dr(V7(nx + .46, 2.85, -3.7, nx + .44, 1.72, nz, 46), V7(nx + .50, 2.75, -4.0, nx + .46, 1.72, nz, 46), T0[13], T_UNA), 0),
 (T_UNA - .30, .70, dr(V7(nx - .14, 2.60, -3.1, nx - .34, 1.95, nz, 45), V7(nx - .06, 2.45, -3.5, nx - .20, 1.95, nz, 45), T_UNA, T_HAL), 0),
 (T_HAL - .05, .60, dr(V7(nx + .18, 2.30, -5.0, nx + .16, 2.10, nz, 39), V7(nx + .18, 2.24, -5.9, nx + .15, 2.16, nz, 38), T_HAL, T_BUM), 0),
 (T_BUM - .13, .30, dr(V7(.12, 1.42, 4.4, .46, 1.90, -3, 50), V7(.06, 1.40, 4.7, .50, 2.05, -3, 51), T_BUM, T_SAL), 1.1),
 (T_SAL - .05, .75, dr(V7(.35, 2.45, 3.5, .85, 4.30, -4, 50), V7(.45, 2.45, 3.3, .90, 4.05, -4, 50), T_SAL, T_VUE), 0),
 (T_VUE - .50, .70, cam_an, 0),
 (T_VUE + .43 * _D, .75, dr(V7(1.45, 1.42, 3.4, 1.15, .90, -1.6, 44), V7(1.15, 1.32, 3.7, .84, .90, -1.2, 43), T_VUE + .43 * _D, T_VUE + .8 * _D), 0),
 (T_VUE + .74 * _D, .65, dr(V7(.86, 1.12, 3.6, .80, .90, -.6, 41), V7(.67, 1.12, 3.02, .64, .88, -.6, 36), T_VUE + .76 * _D, T_DEDO + .1), 0),
 (T0[16] + .08, .70, dr(V7(.95, 1.34, 4.7, .95, 1.10, -1, 46), V7(.96, 1.28, 4.4, .95, 1.08, -1, 45), T0[16], T_ENH), 0),
 (T_QUIEN - .30, .80, dr(V7(.96, 1.26, 4.2, .95, 1.10, -1, 44), V7(1.0, 1.25, 3.75, .98, 1.14, -1, 44), T_QUIEN, TOT), 0)]
def camara(t):
    v = None
    for t0, d, f, up in PL:
        if t < t0: break
        w = 1 if d == 0 or v is None else lin(t0, t0 + d, t); w = w * w * w * (w * (6 * w - 15) + 10); b = f(t); v = b if v is None or w >= 1 else mix(v, b, w)
        if 0 < w < 1 and up: v[1] += up * hop(w); v[4] += .4 * up * hop(w)
    a, b = rig(t); return [v[0] + a, v[1] + b, v[2]], [v[3] + a * .4, v[4] + b * .4, v[5]], v[6]
VIAJES = [(t0, d) for t0, d, _, up in PL if up]
# ================= escenas =================
class S: pass
def G2(barro=0, anilla=1, s=1.2, rr=8, gy=-150, ra=None): d = dict(k="granada", s=s, rr=round(rr, 1), gy=gy, barro=barro); d.update({} if anilla else dict(anilla=0)); d.update({} if ra is None else dict(ra=round(ra, 1))); return d
RAF = sorted([.02, .10, .17, .25, .55, .62, .70, .78, .85, 1.25, 1.33, 1.40, 1.9, 1.97, 2.05, 2.13, 2.2, 2.27, 2.5, 2.57, 2.66, 2.74, 2.9, 2.97, 3.05, 3.3, 3.38, 3.46] + [3.9 + .078 * j + .36 * (j // 5) for j in range(60)])
def tiros(t): return [a for a in RAF if a < T_ENF - .1]
def dispara(t, s):   # ráfagas desde el nido: fogonazo, trazadora y salpicadura en el parapeto
    for j, a in enumerate(tiros(t)):
        y = t - a
        if 0 <= y < .06: s.fx.append(dict(t="disparo", p=MUZ, p2=[MUZ[0] - .3, 1.35, 2], r=round(60 + 26 * H(j, 5))))
        b = [-1.3 + 3.2 * H(j, 6), .28 + .25 * H(j, 7), -.85]
        if 0 <= y < .10 and not T_LAN + .25 < t < T_SG + .35: u = y / .10; s.fx.append(dict(t="bala", p0=r3(mix(MUZ, [b[0], b[1] + .9, 1], max(0, u - .25))), p1=r3(mix(MUZ, [b[0], b[1] + .9, 1], min(.86, u + .06))), w=8, s=.3))
        if .10 <= y < .55: s.bg.append(dict(t="masa", b=polvareda([b[0], b[1] - .05, b[2] + .1], y - .10, 6, .05, 300 + j, .55), **BARRO)); s.ob += terrones(t, a + .10, b, [0, 2.0, .5], 3, 320 + j, .5, 1.2, vida=.5)
def pescador(t, s):
    vh = lambda t: keys_([(T_HIL, [.24, .74]), (T_DED + .2, [.30, .80]), (T_BUR + .5, [.10, .80]), (T_TIY, [.06, .82]), (T_PE2, [.16, .84]), (T_TIR - .16, [.22, .78]), (T_TIR - .02, [.22, .78]), (T_TIR + .13, [-.10, 1.02]), (T_CLI + .3, [-.06, 1.0]), (T_BUM, [.05, .95])], t)
    if t < T_TUM:
        x0 = P1[0]; x = keys_([(T_RAR + .02, x0), (T_RAR + .72, .45)], t); f = [x, -.10, .25]; sp = [x0 + .14, .36]
        K = [(-9, .1, dict(foot=f, R=[P1[0] + .44, 1.40], L=F(70, 230), lean=-4, face="k_chulo", oR=G2(s=1.35, rr=10, gy=-140), m=[1.2, 1.6, -9.4])),
             (T_LAN - .62, .30, dict(R=F(70, -590, front=0), L=F(150, -60), lean=-15, head=[-6, 4, -7], squash=.06, y=-.03, face="k_malvado")),
             (T_LAN - .24, .15, dict(R=[P1[0] + .78, 1.52], L=F(60, 300), lean=13, head=[8, 4, 8], squash=-.05, y=.10)),
             (T_LAN - .01, .20, dict(oR=None, R=[P1[0] + .74, .60], lean=15, y=.0, squash=.07, face="k_chulo")),
             (T_LAN + .45, .4, dict(R=F(90, 200), lean=2, head=[0, 0, 2], squash=0)),
             (T_SG + .2, .3, dict(L=F(60, 210), R=F(60, 215), lean=-2, m=[.8, 1.6, 0])),
             (T_SG + .75, .2, dict(L=F(-90, 95), R=F(-90, 60), lean=3, head=[0, 4, -3], o=[("L", 0, 45, 15), ("R", 0, -45, 15)], face="k_orgullo")),
             (T_PEL + .55, .25, dict(L=F(60, 210), R=[P1[0] + .30, 1.10], head=[3, 0, 7], face="k_chulo", m=[.8, 1.6, 0])),
             (T_KIC - .1, .3, dict(R=F(70, 215), lean=-3, head=[0, -3, -4], m=[1.2, 4, -9])),
             (T_PZ + .2, .3, dict(L=F(-60, 160), lean=0, face="k_chulo", m=[.8, 1.5, 0])),
             (T_REG - .10, .22, dict(R=[P1[0] + .50, .92], lean=-4, head=[0, 0, -4], o=[("R", 75, 0, 13.5), ("h", 5, 0, 13.5)], talk="A")),
             (T_PRE - .02, .22, dict(R=sp, L=F(60, 215), lean=4, head=[2, 5, 8], face="k_guino", o=[("R", 0, 24, 15)], m="camara")),
             (T_RAR - .02, .2, dict(R=F(100, 120), L=F(100, 120), lean=5, head=[0, 0, 0], face="k_contento", talk=None, m={"dir": [.5, .3]}, o=[("R", 50, 40, 11), ("L", -50, 40, 11)])),
             (T_RAR + .74, .2, dict(R=F(150, -330), L=F(150, -330), lean=4, squash=-.06, y=.02, face="k_orgullo", head=[0, -8, 0]))]
        c = actua("pz", t, K)
        if T_RAR < t < T_RAR + .74: camina(c, x, x0, 1.0, .75)
        if c.get("talk") == "A": c["talk"] = habla(t, T_REG, ult(2))
        s.ch.append(c)
        if visto(t, T_PRE + .1, T_PRE + .55): s.fx.append(dict(t="brillo", p=[sp[0], sp[1] + .05, .5], r=round(40 * hop((t - T_PRE - .1) / .45), 1)))
        return
    if t < T_BUM + 1.9:
        u = lin(T_TUM, T_PLO, t); q = u ** 2.1; rot = -80 * q + 4.5 * golpe(t, T_PLO, 7, 18); f = mix([.45, -.10, .25], PT, q); f[1] += .14 * hop((t - T_PLO) / .20) * .5 if t > T_PLO else 0
        n_h = 0 if t < T_HIL + .15 else min(4, 1 + int((t - T_HIL - .15) / max(.01, (T_DED - T_HIL)) * 4.2)); h = vh(t); ki = 1.45
        cir = [h[0] + .17 * math.cos((t - T_HIL) * 13), h[1] - .02 + .15 * math.sin((t - T_HIL) * 13)]
        K = [(-9, .1, dict(foot=f, R=F(150, -330), L=F(150, -330), face="k_orgullo", head=[0, -8, 0], lean=4, rot=rot)),
             (T_TUM + .05, .3, dict(R=F(190, -250), L=F(190, -250), lean=0, head=[0, 0, 26])),
             (T_PLO, .14, dict(head=[0, 26, 60], squash=.08)), (T_PLO + .14, .2, dict(head=[0, 0, 60], squash=0, L=[f[0] - .42, .20], R=[f[0] - .30, .34], face="k_contento")),
             (T_HIL - .55, .50, dict(R=h, face="k_chulo", head=[0, 0, 57])), (T_HIL + .02, .1, dict(fijo=1)),
             (T_HIL - .06, .30, dict(L=cir, m={"dir": [.7, -.2]})),
             (T_DED + .06, .25, dict(L=[f[0] - .42, .20], face="k_guino", head=[0, 0, 60], m="camara")),
             (T_BUR + .35, .3, dict(face="k_orgullo", head=[0, 0, 62], m={"dir": [0, 0]}, o=[("L", 0, 10, 7)])),
             (T_PIC + .30, .3, dict(face="k_chulo", head=[0, 0, 57], m=[.4, 1.4, -.4])),
             (T_TIG + .2, .3, dict(face="k_contento")),
             (T_LLE - .5, .1, dict(face="k_orgullo", head=[0, 0, 60])), (T_SZB + .2, .2, dict(face="k_chulo", head=[0, 0, 55], m=[.8, 1.5, 0])),
             (T_TIY, .1, dict(face="k_orgullo", head=[0, 0, 61], m={"dir": [0, 0]})),
             (T_TOD - .12, .25, dict(face="k_chulo", head=[0, 0, 55], m=[.8, 1.4, 0], talk="B")),
             (T_PE2, .1, dict(face="k_malvado", head=[0, 0, 54], talk=None, m={"dir": [.8, -.4]})),
             (T_TIR - .18, .15, dict(head=[0, 8, 66], squash=.05)), (T_TIR, .12, dict(head=[0, -6, 48], squash=-.03, L=[f[0] - .30, .42])),
             (T_TIR + .25, .3, dict(head=[0, 0, 56], squash=0, L=[f[0] - .42, .20])),
             (T_BUM, .12, dict(face="k_orgullo", head=[0, -10, 62], squash=-.05)), (T_BUM + .3, .4, dict(head=[0, 0, 60], squash=0)), (T_BUM + .85, .3, dict(face="k_chulo", head=[0, 0, 52], m={"dir": [.6, -.7]}))]
        K = [(a, d, dict(q, rot=rot, foot=f)) for a, d, q in K]
        c = actua("pz", t, K, mano=dict(R=dict(hilo=n_h, k=ki)) if n_h else None)
        if c.get("talk") == "B": c["talk"] = habla(t, T_TOD, ult(8))
        tir = [.025 * math.sin((t - T_TIY) * 3.1) ** 4] if visto(t, T_TIY, T_TAP) else [0]      # inmóvil: solo el dedo prueba el hilo
        if tir[0]: h = [h[0] - tir[0], h[1] + tir[0]]; c["pose"]["R"] = M("pz", f, h, "R", rot)
        s.ch.append(c); s.mh = [h[0], h[1], .26]
        for a in (T_PLO,):
            y = t - a
            if 0 <= y < .6: s.bg.append(dict(t="masa", b=polvareda([-.2, -.08, .3], y, 16, .09, 88, 1.3), **BARRO)); s.fx.append(dict(t="masa", b=polvareda([.25, -.12, .55], y, 9, .07, 89, 1.0), **BARRO)); s.ob += terrones(t, a, [-.1, -.05, .45], [0, 2.8, .7], 16, 90, .8, 2.4)
            sacude(s, a, 14, 26)
        return
    # se levanta y espera la anilla con la mano puesta
    u = lin(T_BUM + 1.9, T_BUM + 2.4, t); rot = -80 * (1 - back(u, 1.3)); f = mix(PT, PF, ss(0, 1, u)); puesta = t >= T_DEDO; hx = [PF[0] + .52, .80]
    K = [(-9, .1, dict(foot=f, rot=rot, R=[.05, .95], L=[f[0] - .42, .20], face="k_chulo", head=[0, 0, 60 * (1 - u)])), (T_BUM + 2.0, .7, dict(R=F(90, 60), L=F(100, 100), face="k_contento")),
         (T_VUE + .1, .3, dict(R=[hx[0] - .10, .92], L=F(-70, 150), lean=3, head=[0, 0, 3], m={"dir": [.7, -.3]}, o=[("R", 14, 22, 7)])),
         (T_VUE + .78 * _D, .14, dict(head=[0, 6, -3], squash=.03)),
         (T_VUE + .84 * _D, .10, dict(head=[0, 14, 6], squash=.09)), (T_VUE + .84 * _D + .10, .16, dict(head=[0, -2, 3], squash=0, R=[hx[0] + .02, .84], m={"dir": [.8, .3]}, fijo=1)),
         (T_DEDO, .07, dict(R=[hx[0], .74], squash=.05, face="k_orgullo")), (T_DEDO + .10, .25, dict(R=hx, squash=0, lean=-3, head=[0, -4, -4], face="k_guino", m="camara")),
         (T0[16] - .15, .35, dict(R=[hx[0] - .02, .84], face="k_orgullo", lean=2, head=[4, 2, 6], m={"dir": [.7, .3]}, o=[("R", 16, 10, 5)])),
         (T_CAS + .1, .3, dict(face="k_chulo", head=[2, 0, 4], lean=-2, m=[1.5, 1.7, 0])),
         (T_ENH + .25, .3, dict(head=[0, 8, 2], face="k_orgullo", R=[hx[0] - .06, .86])),
         (T_AFO - .05, .25, dict(face="k_chulo", head=[2, -3, -5], m=[1.5, 1.7, 0], lean=-4)),
         (ult(16) + .18, .22, dict(face="k_guino", m="camara", R=[hx[0] - .02, .92], lean=3, head=[0, 0, 6]))]
    c = actua("pz", t, [(a, d, dict(q, rot=rot, foot=f)) for a, d, q in K], mano=dict(R=dict(hilo=2 if t > T_DEDO + .16 else 4, k=round(1.45 + 1.35 * ss(T_DEDO - .55, T_DEDO + .05, t), 3), **(dict(luz=round(ss(T_DEDO - .55, T_DEDO, t), 2)) if t > T_DEDO - .55 else {}))))
    if t >= VB[6][0]: e, k_ = en_dedo(t); c['zMano'] = 1; s.ob.append(dict(k='anilla', p=[0, 0, 0], r=[0, 0, 0], s=k_, enc=e))
    s.ch.append(c); s.mh = [hx[0], .84, .30]
    if puesta:
        flare(s, T_ENC - .03, [hx[0] - .02, .97, .45], 64, .35, 3)
        for a in (T_ENC + .22, T_ENH + .1, ult(16) + .32):
            if visto(t, a, a + .4): s.fx.append(dict(t="brillo", p=[hx[0] + .02, .97, .45], r=round(38 * hop((t - a) / .4), 1)))
def sargento(t, s):
    X = .74; q = 0
    if visto(t, T_SG, T_BUR + .6):
        x = keys_([(T_SG, 2.9), (T_SG + .62, X), (T_RAR + .1, X), (T_RAR + .55, 1.06), (T_BUR + .1, 1.06), (T_BUR + .7, 2.7)], t); f = [x, -.10, -.02]
        K = [(-9, .1, dict(foot=f, L=[x - .34, 1.62], R=[x + .38, 1.62], lean=-10, face="k_rabia", m=[-.3, 1.1, .2])),
             (T_SG + .62, .12, dict(lean=6, squash=.08)), (T_SG + .76, .16, dict(lean=-2, squash=0, o=[("L", 14, 10, 21), ("R", 14, 10, 23), ("h", 5, 0, 17)])),
             (T_PEL, .10, dict(L=[x - .56, 1.86], R=[x + .56, 1.90], oL=dict(k="mechon", s=1.05), oR=dict(k="mechon", s=1.05), squash=-.09, y=.12, head=[0, -14, 0])),
             (T_PEL + .14, .12, dict(squash=.08, y=0, head=[0, 10, 0])), (T_PEL + .28, .2, dict(squash=0, head=[0, 0, -4], L=[x - .50, 1.70], R=[x + .50, 1.72], face="k_dolor")),
             (T_ERA - .14, .28, dict(oR=None, R=[1.20, .62], lean=9, head=[6, 4, 8], face="k_rabia", talk="A", o=[("R", 0, 55, 15)], m=[1.3, .1, .1])),
             (T_KIC - .34, .18, dict(lean=-8, R=F(150, -200), L=F(150, -160), m=[1.3, .1, .1], squash=.05)), (T_KIC, .10, dict(lean=-16, squash=-.04)),
             (T_KIC + .22, .22, dict(oL=None, L=F(230, -420), R=F(230, -420), lean=-5, head=[0, -16, -6], squash=0, face="k_rabia", o=[("L", 25, 25, 14), ("R", 25, -25, 14)], m=[1.4, 6, -14])),
             (T_PZ + .22, .25, dict(L=[x - .42, 1.05], R=F(60, 200), lean=-13, head=[-10, 6, -6], talk=None, face="k_rabia", o=[("h", 6, 6, 12)], m=[-.3, 1.0, .2])),
             (T_PRE + .1, .25, dict(face="k_preocupado", L=F(150, -40), R=F(150, -40), lean=-3, head=[0, -8, 5])),
             (T_RAR + .1, .25, dict(face="k_sorpresa", L=F(120, 40), R=F(120, 40), lean=8, head=[0, 0, 0])),
             (T_TUM + .1, .2, dict(L=F(60, 190), R=F(60, 190), lean=-9, head=[-8, 12, -8], squash=.03, m=[-.2, .3, .2])),
             (T_HIL + .1, .3, dict(L=[x - .12, 1.55], R=F(-60, 100), face="k_dolor", lean=3, head=[4, 10, 9], o=[("h", 7, 0, 8)])),
             (T_BUR + .05, .25, dict(L=F(220, -420), R=F(220, -420), face="k_rabia", lean=9, head=[0, -8, 0]))]
        c = actua("sz", t, K)
        if c.get("talk") == "A": c["talk"] = habla(t, T_ERA, ult(1))
        if visto(t, T_SG, T_SG + .62) or visto(t, T_RAR + .1, T_RAR + .55) or t > T_BUR + .1: camina(c, x, 2.9, 1.42, 1.1)
        if visto(t, T_KIC - .16, T_KIC + .3): k = ss(T_KIC - .16, T_KIC, t) * (1 - ss(T_KIC + .05, T_KIC + .3, t)); c["legIK"] = dict(hip=[0, 10], L=[-10, 0], R=[round(330 * k, 1), round(-190 * k, 1)], rotL=0, rotR=round(-30 * k, 1), kneeOut=.35)
        s.ch.append(c)
    elif visto(t, T_DEV - .1, T_EST + .55):   # le devuelven una: la coge sin querer… y sale chamuscado
        x = .82; f = [x, -.10, -.02]; b = t >= T_SZB
        K = [(-9, .1, dict(foot=f, L=F(-60, 90), R=F(-60, 90), face="k_preocupado", lean=-3, m=[1.2, 2.6, -6])),
             (T_LLE - .22, .16, dict(L=[x - .20, 1.18], R=[x + .20, 1.18], face="k_sorpresa", lean=-5, squash=.05)),
             (T_LLE, .06, dict(oL=G2(s=1.25, rr=6, gy=-120, anilla=0), L=[x - .06, 1.02], R=[x + .14, 1.05], squash=.08)),
             (T_LLE + .12, .14, dict(face="k_miedo", head=[0, 10, 4], squash=0, m=[x, 1.0, 1], o=[("L", 10, 10, 33), ("R", 10, 10, 31)])),
             (T_SZB, .04, dict(oL=None, L=F(210, -100), R=F(210, -100), head=[0, -10, 0], face="k_sorpresa", quem=1, lean=0, m="camara")),
             (T_SZB + .34, .25, dict(L=F(70, 230), R=F(70, 230), squash=.05, face="k_miedo", head=[0, 6, 0])),
             (T_SZB + .72, .15, dict(head=[0, 22, 5], squash=.07, face="k_dolor")), (T_SZB + .88, .25, dict(head=[0, 0, -3], squash=0, face="k_preocupado"))]
        c = actua("sz", t, K); s.ch.append(c)
        bum(s, T_SZB, [x, 1.0, .1], .95, 400); sacude(s, T_SZB, 26, 34)
        if visto(t, T_SZB, T_SZB + .07): s.fx.append(dict(t="tinte", col="rgba(255,238,200,.75)", op="source-over"))
        if t > T_SZB + .2: s.ob += humea(t, [x, 1.92, .2])
    elif visto(t, T_TIY - .1, T_TAP + .5):   # suplica, cada vez más desesperado
        x = .78; f = [x, -.10, -.20]
        K = [(-9, .1, dict(foot=f, L=[x - .46, 1.18], R=[x - .36, 1.14], lean=-9, face="k_miedo", quem=1, talk="A", m=[-.2, .5, .2], o=[("L", 16, 34, 13), ("R", 16, 34, 13), ("h", 4, 6, 13)])),
             (tw(8, "ya!»,") - .10, .22, dict(L=F(230, -380), R=F(230, -380), y=.12, squash=-.07, lean=2)), (tw(8, "ya!»,") + .14, .12, dict(y=0, squash=.08)),
             (T_SUP - .06, .36, dict(hip=230, L=[x - .44, .82], R=[x - .34, .80], lean=-12, squash=0, face="k_triste", head=[-6, 8, -6], talk=None, o=[("L", 12, 30, 15), ("R", 12, 30, 15), ("h", 6, 0, 10)])),
             (tw(8, "sargento.") - .02, .18, dict(L=[x - .22, 1.02], R=[x + .20, 1.02], face="k_miedo", head=[0, 14, 4], o=[("L", 22, 0, 24), ("R", 22, 0, 24)])),
             (T_TOD + .30, .2, dict(hip=0, L=[x - .34, 1.62], R=[x + .36, 1.62], face="k_dolor", lean=6, head=[0, -10, 6], o=[("h", 9, 0, 11), ("l", 5, 0, 11)]))]
        c = actua("sz", t, K)
        if c.get("talk") == "A": c["talk"] = habla(t, T0[8], tw(8, "ya!»,", fin=True))
        s.ch.append(c); s.ob += humea(t, [x, 1.92 - (.18 if visto(t, T_SUP, T_TOD + .4) else 0), 0], .6)
    elif visto(t, T_PE2 + .1, T_TIR + .7) or visto(t, T_TIR + .9, T_BUM + 1.3):   # espera el tirón y luego se tira al suelo
        x = 1.66 if t < T_TIR + .8 else 1.42; f = [x, -.10, -.35]
        K = [(-9, .1, dict(foot=f, hip=330, L=[x - .22, .92], R=[x + .20, .92], face="k_miedo", quem=1, lean=-6, head=[-4, 8, -4], o=[("L", 20, 0, 24), ("R", 20, 0, 24)], m=[.1, .9, .2])),
             (T_BUM, .08, dict(L=F(-60, -300), R=F(-60, -300), face="k_dolor", hip=330, lean=-10, head=[0, 24, -8]))]
        s.ch.append(actua("sz", t, K))
    elif t >= T0[16] - .10:   # final: muy serio
        x = keys_([(T0[16] - .10, 2.9), (T0[16] + .52, 1.52)], t); f = [x, -.10, .02]; cab = [x + .27, 1.93]
        K = [(-9, .1, dict(foot=f, L=F(70, 215), R=F(70, 215), lean=-5, face="k_preocupado", quem=1, m=[.9, .9, .3])),
             (T0[16] + .50, .12, dict(lean=2, squash=.04, m=[.95, .85, .3])),
             (T_QUI - .16, .26, dict(R=cab, head=[0, 0, 4], squash=0)),
             (T_QUI + .16, .02, dict(singorra=1, oR=dict(k="quepis", s=1.1, r=-14), fijo=0)),
             (T_QUI + .18, .22, dict(R=[x + .37, 2.14], squash=-.03)), (T_CAS + .03, .40, dict(R=[x + .10, .96], squash=.02, lean=-3, head=[0, 8, -4])),
             (T_ENH - .05, .30, dict(lean=-11, head=[-6, 16, -6], L=F(40, 260), talk="A", face="k_preocupado", squash=.03)),
             (tw(16, "«Enhorabuena…", fin=True) - .05, .3, dict(lean=-4, head=[0, 0, -2], squash=0, m=[.45, 1.0, .3])),
             (T_QUIEN - .02, .25, dict(lean=-9, head=[-8, 2, -8], L=[x - .42, 1.05])), (T_AFO - .05, .2, dict(lean=-6, head=[-4, -5, 5], L=[x - .40, 1.12])),
             (ult(16) + .05, .25, dict(lean=-3, head=[0, 5, -3], L=F(50, 235), talk=None, face="k_preocupado"))]
        c = actua("sz", t, K)
        if c.get("talk") == "A": c["talk"] = habla(t, T_ENH, tw(16, "«Enhorabuena…", fin=True)) or habla(t, T_QUIEN, ult(16))
        if t < T0[16] + .52: camina(c, x, 2.9, 1.42, 1.0)
        s.ch.append(c); s.ob += humea(t, [x, 2.02, .05], .5)
def humea(t, P, k=1.0): return [dict(k="humo3", p=r3([P[0] + .10 * math.sin(j * 2 + t * 2) + .06 * j * u, P[1] + .55 * u, P[2]]), s=round((.10 + .28 * u) * k, 2), o=round(.6 * (1 - u) * min(1, u * 6), 2), col="#5a4c55") for j in range(4) for u in [((j / 4) + t * .8) % 1]]
def burlones(t, s):
    if visto(t, T_BUR, T_ENF + .55):
        for w, X, d in (("u2", .29, .12), ("u1", 1.06, .0)):
            x = keys_([(T_BUR + d, X - 1.9), (T_BUR + .62 + d, X)], t); f = [x, -.10, -.42 if w == "u2" else -.34]
            if w == "u2": K = [(-9, .1, dict(foot=f, L=F(110, 60), R=F(110, 60), lean=10, face="k_contento", m=[-.2, .4, .2])),
                 (T_BUR + .62, .15, dict(lean=-3, squash=.05)), (T_BUR + .85, .3, dict(L=F(-120, 150), R=F(150, 60), squash=0, o=[("h", 4, 10, 11)])),
                 (T_ELP - .22, .30, dict(R=[x + .44, 1.50], L=[x + .34, .90], lean=-13, head=[0, -8, -6], squash=0, face="k_malvado")),      # lanza una caña imaginaria
                 (T_ELP + .14, .20, dict(R=[x + .66, 1.16], L=[x + .50, 1.02], lean=13, head=[4, 4, 8], squash=.05)), (T_ELP + .34, .3, dict(R=[x + .60, 1.16], L=[x + .40, 1.06], squash=0, lean=6, o=[("L", 34, 34, 16)])),
                 (T_PES - .10, .22, dict(L=[x - .42, .92], R=F(70, 180), lean=-13, head=[-6, 10, -8], face="k_chulo", talk="A", m=[-.2, .4, .2])),
                 (T_PIC, .16, dict(head=[-10, 14, -13], lean=-16, L=[x - .46, .98])),
                 (T_TIG + .03, .10, dict(face="k_miedo", hip=240, L=F(-20, -330), R=F(-20, -330), lean=-2, head=[0, 20, 0], talk=None)), (T_TIG + .5, .3, dict(hip=150, head=[0, 4, 4]))]
            else: K = [(-9, .1, dict(foot=f, L=F(110, 60), R=F(110, 60), lean=10, face="k_carcajada", m=[-.2, .4, .2])),
                 (T_BUR + .74, .15, dict(lean=-4, squash=.06)), (T_BUR + .9, .2, dict(L=F(-150, 170), R=F(-130, 200), squash=0, lean=-3, head=[0, -8, -2], o=[("h", 5, 14, 13), ("l", 3, .04, 13)])),
                 (T_ELP + .35, .2, dict(L=F(-140, 190), R=F(250, -90), lean=8, head=[0, 10, 9], o=[("h", 5, 12, 15), ("R", 0, 40, 15)])),
                 (T_PES, .25, dict(face="k_contento", lean=-2, L=[x - .30, .62], R=[x + .22, .50], head=[-2, 8, -4])),
                 (T_PIC + .18, .14, dict(face="k_carcajada", lean=-3, head=[0, -14, -5], L=F(-140, 200), R=F(-120, 160), o=[("h", 5, 14, 17), ("l", 4, .05, 17)])),
                 (T_TIG + .12, .10, dict(face="k_miedo", hip=230, L=F(-20, -300), R=F(-20, -300), lean=4, head=[0, 20, 0])), (T_TIG + .55, .3, dict(hip=140, head=[0, 4, -4]))]
            c = actua(w, t, K)
            if c.get("talk") == "A": c["talk"] = habla(t, T_PES, ult(4))
            if t < T_BUR + .62 + d: camina(c, x, X - 1.9, HH[w], 1.0)
            s.ch.append(c)
        P = [.30, 1.62, -.30]; chispa(s, T_TIG, P, 60, .12); y = t - T_TIG
        if -.09 <= y < .03: s.fx.append(dict(t="bala", p0=r3(mix(MUZ, P, max(0, lin(-.09, .03, y) - .2))), p1=r3(mix(MUZ, P, lin(-.09, .03, y))), w=11, s=.4))
    elif visto(t, T_DEV, T_EST + .5) or visto(t, T_TIY - .1, T_TAP + .5) or visto(t, T_PE2, T_VUE + .5) or t > T_VUE + .6 * _D:
        fin = t > T_VUE + .5; E = T_SZB if t < T_EST + 1 else T_TOD if t < T_TAP + 1 else T_BUM
        for w, X, v in (("u1", -.62 if t < T_TAP + 1 else -.90, 0), ("u2", -.02 if t < T_TAP + 1 else -.34, 1)):
            sube = w == "u1" and t < T_TAP + 1; f = [X, .12 if sube else -.10, -.46 - .05 * v]      # el de la boina, subido a un saco: se le ve la cara por encima del casco azul
            if t < T_VUE: K = [(-9, .1, dict(foot=f, hip=70 if sube else 190, L=[X - .14, .78], R=[X + .14, .78], face="k_preocupado", lean=3 - 6 * v, head=[0, 6, 4 - 8 * v], o=[("L", 14, 10, 19 + v), ("R", 14, 10, 21 + v)], m=[.8, 1.5, -.1])),
                 (E + .04 + .06 * v, .10, dict(face="k_sorpresa", hip=60, L=F(190, -320), R=F(190, -320), head=[0, -14, 0], squash=-.05)), (E + .45 + .1 * v, .25, dict(face="k_miedo", hip=70 if sube else 170, L=[X - .14, .80], R=[X + .14, .80], head=[0, 8, 0], squash=0))]
            else: K = [(-9, .1, dict(foot=f, L=F(60, 200), R=F(60, 200), face="k_sorpresa", m=[.9, .9, .3])), (T_DEDO + .1 + .15 * v, .2, dict(head=[0, -12, 5], lean=-6, face="k_sorpresa", L=F(-60, 60), R=F(-60, 60))),
                 (T_CAS + .2 * v, .3, dict(face="k_preocupado", lean=-2, head=[0, 10, 4], L=F(-90, 150), R=F(-90, 140))), (ult(16) + .1 + .1 * v, .2, dict(face="k_carcajada" if not v else "k_contento", head=[0, -6, -7], o=[("h", 4, 12, 15)]))]
            s.ch.append(actua(w, t, K))
        s.offs["cajaVacia"] = [0, -50, 0]
PAR = [(T_P1, "L", [-.86, 1.92]), (T_P2, "R", [.74, 1.30]), (T_P3 + .40, "R", [.52, 1.78])]
def ametrallador(t, s):
    dentro = lambda a, b: visto(t, a, b); AX = AM[0]
    if t < T_ENF + .1:   # disparando
        k = max([math.exp(-(t - a) * 22) for a in tiros(t) if a <= t] or [0]); c = actua("am", t, [(-9, .1, dict(foot=AMT, L=[N[0] - 1.14, N[1] + 1.0], R=[N[0] - .84, N[1] + 1.0], face="k_carcajada", m={"dir": [-.1, .2]}, o=[("h", 5, 9, 9)])), (T_AME + .9, .2, dict(face="k_malvado", lean=-5)), (T_SIN - .3, .3, dict(face="k_carcajada", lean=4, head=[0, -10, -5]))])
        c["foot"][1] += .02 * k; c["head"][1] += 7 * k; c["squash"] += .03 * k; s.ch.append(c); s.ch.append(ayuda(t, s, 0)); return
    if t < T_TIY + .5:
        x = keys_([(T_ENF + .1, AMT[0]), (T_ENF + .75, AX - .02), (T_P1 - .34, AX - .02), (T_P1, AX - .04), (T_P1 + .34, AX - .02), (T_P2, AX + .10), (T_P2 + .3, AX), (T_P3, AX), (T_EST, AX), (T_CAZ - .5, AX - .10), (T_CAZ, AX + .04), (T_CAZ + .3, AX - .04)], t); z = keys_([(T_ENF + .1, AMT[2]), (T_ENF + .75, AM[2])], t); f = [x, AM[1], z]; W = lambda a, b: [N[0] + a, N[1] + b]
        L0 = [x - .42, N[1] + .95]; cx = x - N[0]
        K = [(-9, .1, dict(foot=f, L=F(60, 150), R=F(60, 150), face="k_contento", m={"dir": [0, .1]})),
             (T_ENF + .55, .3, dict(R=W(.38, .98), L=[x - .30, N[1] + 1.12], oL=dict(k="taza", s=1.25, gy=-120), lean=8, head=[6, 0, 6], face="k_orgullo")),      # apoyado en la caja, tomando café
             (T_ENF + 1.15, .25, dict(L=[x - .13, N[1] + 1.20], head=[-3, 6, -8], lean=2, squash=.03)), (T_ENF + 1.6, .25, dict(L=[x - .46, N[1] + 1.02], head=[4, -10, 5], lean=7, squash=-.02, face="k_contento", m="camara")),
             (T_FAC, .30, dict(L=F(150, -330), R=F(190, -330), lean=-6, head=[0, -14, -4], squash=-.07, face="k_orgullo", o=[("L", 14, 14, 6), ("R", 14, -14, 6)])),      # se despereza
             (T_P1 - .62, .22, dict(oL=None, L=F(110, 60), R=F(110, 60), squash=.09, lean=2, head=[0, 8, 0], face="k_malvado", m=[N[0] - .6, 4, -4])),
             (T_P1 - .24, .20, dict(L=W(-.72, 1.82), R=F(200, -60), y=.30, lean=-3, head=[-6, -8, -7], squash=-.10, face="k_contento")),
             (T_P1, .05, dict(oL=G2(anilla=0, s=1.1, rr=-14, gy=-170))), (T_P1 + .10, .16, dict(y=0, squash=.10, L=[x - .62, N[1] + 1.55], lean=-5)),
             (T_P1 + .24, .14, dict(L=W(-.44, 1.86), lean=10, squash=-.03)), (T_P1 + .33, .04, dict(oL=None)), (T_P1 + .36, .12, dict(L=W(-.62, .92), lean=12, face="k_carcajada", m=[N[0] + .6, 3.5, -4])),
             (T_P2 - .22, .20, dict(R=W(.74, 1.30), L=F(210, -90), lean=17, y=.05, head=[8, 0, 10], face="k_malvado", squash=-.04)),
             (T_P2, .05, dict(oR=G2(anilla=0, s=1.1, rr=20, gy=-170))), (T_P2 + .08, .14, dict(R=[x + .56, N[1] + 1.62], L=F(110, 40), lean=0, squash=.05, head=[0, 0, 0])),
             (T_P2 + .24, .10, dict(R=W(.10, 1.90), lean=-9)), (T_P2 + .31, .03, dict(oR=None)), (T_P2 + .33, .10, dict(R=W(.36, .95), lean=8, face="k_carcajada", m={"dir": [.1, -1]})),
             (T_P3 - .14, .14, dict(L=F(150, 60), R=F(150, 60), lean=0, squash=.12, head=[0, 16, 0], face="k_orgullo")), (T_P3, .09, dict(squash=-.12, y=.12, head=[0, -18, 0])),
             (T_P3 + .14, .20, dict(y=0, squash=.05, head=[0, 0, 8], R=W(.52, 1.76), L=F(-90, 110), face="k_contento", m=[N[0] + .5, 3.0, -9])), (T_P3 + .40, .05, dict(oR=G2(anilla=0, s=1.1, rr=10, gy=-170), squash=.07)),
             (T_DEV - .22, .16, dict(R=W(.62, 1.95), lean=14, L=F(200, -100), squash=.03, face="k_malvado", m=[.8, 1.3, 0])), (T_DEV - .05, .09, dict(R=W(-.30, 1.75), lean=-13, squash=-.04, y=.05)), (T_DEV, .03, dict(oR=None)), (T_DEV + .05, .14, dict(R=W(-.62, .95), y=0, lean=-14, face="k_carcajada")),
             (T_EST - .1, .2, dict(L=F(130, 40), R=F(130, 40), lean=0, squash=.05, face="k_malvado", head=[0, 6, 0], m=[.3, .3, -6], o=[("l", 6, 0, 8), ("L", 20, 30, 8), ("R", 20, -30, 8)])),
             (T_CAZ - .26, .22, dict(L=W(.02, .86), R=W(.34, .84), squash=.12, lean=3, head=[3, 14, 3], face="k_contento")),
             (T_CAZ, .05, dict(oR=G2(1, s=1.4, rr=-10, gy=-190), squash=.15)), (T_CAZ + .10, .24, dict(R=W(.58, 1.12), L=F(110, 110), squash=-.02, lean=-3, head=[4, 0, 5], face="k_sorpresa", m=[N[0] + .6, 2.2, -8])),
             (T_ANI - .18, .18, dict(L=W(.14, 1.36), lean=5, head=[8, 2, 7], face="k_sorpresa")), (T_ANI, .06, dict(L=W(.24, 1.40))), (T_ANI + .08, .16, dict(L=W(.06, 1.24), head=[3, -4, 2], lean=-2)),
             (T_RIS, .14, dict(L=W(.16, 1.44), face="k_carcajada", lean=-6, head=[0, -8, -5], squash=-.03, m=[N[0] + .6, 2.2, -8])),
             (T_RIS + .34, .20, dict(L=F(-150, 190), lean=-19, head=[0, -30, -16], squash=-.08, y=.06, o=[("h", 8, 22, 17), ("l", 5, .06, 17), ("y", .05, 0, 17)])),      # se echa hacia atrás de la risa
             (T_NI - .02, .18, dict(L=W(-.36, .60), R=W(.34, 1.02), lean=17, head=[0, 26, 14], squash=.13, y=0, talk="A", o=[("h", 7, 20, 19), ("L", 0, 60, 19)])),      # se dobla y se da palmadas
             (T_NI + .28, .30, dict(R=W(-.66, 1.02), L=W(-.84, 1.22), lean=-15, head=[-10, 0, -9], squash=-.02, m=[N[0] - 1.05, 2.2, -9.7], o=[("R", 0, 30, 18), ("h", 6, 16, 18)])),      # se la enseña al ayudante y le da un manotazo
             (T_SAB + .06, .09, dict(L=W(-1.0, 1.10))), (T_SAB + .18, .16, dict(L=W(-.72, 1.30), lean=-11, head=[0, -26, -12], squash=-.07, o=[("h", 8, 24, 20), ("l", 6, .06, 20)])),
             (T_ESTA + .12, .24, dict(R=W(.20, .62), L=W(-.14, .66), lean=5, head=[8, 10, 12], squash=.05, face="k_orgullo", oR=G2(1, s=1.3, rr=-16, gy=-170), o=[("l", 7, 0, 9), ("h", 6, 0, 9)])),      # la abraza
             (T_ESTA + .48, .1, dict(m={"dir": [.4, .4]})),
             (T_ABR - .14, .14, dict(L=W(.42, .80), R=W(.40, 1.02), lean=6, head=[4, 0, 4], squash=.04, talk=None, face="k_malvado", m=[N[0] + .8, 1.6, -8.9], o=[])),
             (T_ABR + .06, .16, dict(L=F(170, -120), lean=-4, squash=-.03)), (T_ABR + .26, .22, dict(R=W(.96, 1.34), lean=14, L=F(130, 30), head=[8, 8, 9], squash=.03, face="k_contento")),
             (T_MET, .03, dict(oR=None)), (T_MET + .06, .20, dict(R=W(.62, 1.36), lean=4, head=[0, 0, 4])), (T_MET + .28, .15, dict(L=W(-.02, 1.0), R=W(.30, 1.0), o=[("L", 60, 0, 17), ("R", 60, 0, 17)], face="k_malvado", head=[0, 6, -4]))]
        c = actua("am", t, K)
        if c.get("talk") == "A": c["talk"] = habla(t, T_NI, tw(7, "quedo.»", fin=True))
        if T_ENF + .1 < t < T_ENF + .75: camina(c, x, AMT[0], 1.5, .8)
        o = c.get("oR") or {}
        if o.get("barro"): o["ra"] = round(62 + 34 * golpe(t, T_CAZ, 6, 20) + 46 * golpe(t, T_ANI, 4.5, 19) + (10 * math.sin(t * 17) if T_RIS + .3 < t < T_ESTA else 0), 1)
        s.ch.append(c); s.ch.append(ayuda(t, s, 1))
        if o.get("barro"): q = c["pose"]["R"]["d"]; k = HH["am"] / 1700; X_, Y_ = (888 + q[0] - 595) * k, (2100 - 1084 - q[1]) * k - .40; a = c["lean"] * pi / 180; s.gr = [f[0] + X_ * math.cos(a) + Y_ * math.sin(a) - .02, f[1] + .40 + Y_ * math.cos(a) - X_ * math.sin(a) + .12, -9.2]
        # granadas que llegan, y que se vuelven
        LL = [(T_P1, [N[0] - .74, N[1] + 1.98, -8.8], [N[0] - .3, 3.4, -3.4]), (T_P2, [N[0] + .74, N[1] + 1.45, -8.8], [N[0] + .9, 3.7, -3.4]), (T_P3, [N[0] - .12, N[1] + 2.16, -8.9], [N[0] + .1, 4.4, -3.6])]
        for j, (a, B, A) in enumerate(LL):
            if visto(t, a - .46, a): u = lin(a - .46, a, t); s.ob.append(dict(k="granS", p=r3(vuela(t, a - .46, a, A, B, .35)), r=[round(9 * u + j, 2), round(3 * u, 2), round(7 * u, 2)], s=1.5)); u > .45 and s.fx.append(dict(t="rastro", pts=[r3(vuela(t - q, a - .46, a, A, B, .35)) for q in (.09, .06, .03, .0)], w=8, a=.5))
        if visto(t, T_P3, T_P3 + .40): s.ob.append(dict(k="granS", p=r3(vuela(t, T_P3, T_P3 + .40, LL[2][1], [N[0] + .52, N[1] + 1.92, -8.8], .55)), r=[0, 0, round(-(t - T_P3) * 14, 2)], s=1.5))
        chispa(s, T_P1, LL[0][1], 34, .09); chispa(s, T_P2, LL[1][1], 34, .09); chispa(s, T_P3, LL[2][1], 60, .12)
        for a, A in ((T_P1 + .33, [N[0] - .38, N[1] + 2.0, -8.8]), (T_P2 + .31, [N[0] + .10, N[1] + 1.95, -8.8])):
            B = [A[0] + (.8 if a < T_P2 else -.7), 4.6, -2.6]
            if visto(t, a, a + .42): u = lin(a, a + .42, t); s.ob.append(dict(k="granS", p=r3(vuela(t, a, a + .42, A, B, .3)), r=[round(12 * u, 2), 0, round(9 * u, 2)], s=1.5)); u < .5 and s.fx.append(dict(t="rastro", pts=[r3(vuela(t - q, a, a + .42, A, B, .3)) for q in (.05, .03, .015, .0)], w=9, a=.5))
            y = t - a - .52
            if 0 <= y < .10: s.fx.append(dict(t="tinte", col=f"rgba(255,214,150,{.35 * (1 - y / .1):.2f})", op="source-over"))      # estalla a nuestras espaldas
            sacude(s, a + .52, 10, 12, .4)
        if visto(t, T_DEV, T_LLE): u = lin(T_DEV, T_LLE, t); B = [.80, 1.12, .10]; A = [N[0] - .3, N[1] + 1.85, -8.8]; s.ob.append(dict(k="granS", p=r3(vuela(t, T_DEV, T_LLE, A, B, 1.0)), r=[round(15 * u, 2), 0, round(12 * u, 2)], s=round(1.6 - .3 * u, 2))); s.fx.append(dict(t="rastro", pts=[r3(vuela(t - q, T_DEV, T_LLE, A, B, 1.0)) for q in (.05, .03, .015, .0)], w=10, a=.5))
        # la rebozada: cae del cielo en el charco, rueda, sale hecha una croqueta y salta al guante
        A = [-.35, 6.4, -4.4]; B = [.02, hf(.02, -5.9) + .10, -5.9]; C = [.95, hf(.95, -7.35) + .16, -7.35]; D = [N[0] + .30, N[1] + 1.0, -8.85]; a0, a1, a2 = T_PLF, T_PLF + .06, T_CAZ - .30
        if visto(t, a0 - .55, a0): u = lin(a0 - .55, a0, t); s.ob.append(dict(k="granL", p=r3([A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u ** 1.6, A[2] + (B[2] - A[2]) * u]), r=[round(8 * u, 2), 0, round(6 * u, 2)], s=1.9)); s.fx.append(dict(t="rastro", pts=[r3([A[0] + (B[0] - A[0]) * v, A[1] + (B[1] - A[1]) * v ** 1.6, A[2] + (B[2] - A[2]) * v]) for v in (max(0, u - .3), max(0, u - .2), max(0, u - .1), u)], w=10, a=.6))
        elif visto(t, a0, a2): u = lin(a0, a2, t); w = u ** .85; x_, z_ = B[0] + (C[0] - B[0]) * w, B[2] + (C[2] - B[2]) * w; s.gr = [x_, None, z_]; s.ob.append(dict(k="granB", p=r3([x_, hf(x_, z_) + .13 + .10 * hop((u - .45) / .2) + .06 * hop((u - .72) / .16), z_]), r=[round(-13 * w, 2), .4, .3], s=round(1.55 + .35 * ss(0, .5, u), 2)))
        elif visto(t, a2, T_CAZ): s.gr = r3(vuela(t, a2, T_CAZ, C, D, .35)); s.ob.append(dict(k="granB", p=r3(vuela(t, a2, T_CAZ, C, D, .35)), r=[round(-13 - 7 * lin(a2, T_CAZ, t), 2), .4, .3], s=1.9))
        if visto(t, a0, a0 + .7): s.fx.append(dict(t="agua", b=gotas(t, a0, B, 30, 500, 2.0, .030, .12), col="#a8847c", sb=1)); s.ob += terrones(t, a0, B, [0, 3.0, .2], 12, 510, .9, 2.0)
        if visto(t, a0 + .1, a2 + .3): s.ob += [q for j in range(4) for q in terrones(t, a0 + .14 + .14 * j, [B[0] + (C[0] - B[0]) * (j + 1) / 5, hf(.5, -6.4) + .1, B[2] + (C[2] - B[2]) * (j + 1) / 5], [-.3, 1.6, .9], 4, 530 + j, .7, 1.0)]
        sacude(s, a0, 8, 16, .4); chispa(s, T_ANI, [N[0] + .30, N[1] + 1.52, -8.6], 30, .10); flare(s, T_ANI + .02, [N[0] + .33, N[1] + 1.55, -8.6], 60, .35, 3)
        if visto(t, T_RIS + .4, T_ESTA): s.fx.append(dict(t="agua", b=[[round(x + sg * (.18 + .5 * u), 3), round(N[1] + 1.50 + .35 * u - .9 * u * u, 3), -8.8, round(.022 * (1 - .4 * u), 4), sg, 1.2 - 2 * u] for j in range(6) for sg in (1 if j % 2 else -1,) for u in [((t * 1.7) + j / 6) % 1]], a=.95))      # llora de risa
        if visto(t, T_MET, T_MET + .16): s.ob.append(dict(k="granB", p=r3(n(.98, 1.18 - .55 * lin(T_MET, T_MET + .16, t) ** 1.5, .55)), r=[1.2, .3, .3], s=1.5))
        return
    if t < C1 + .01 or C2 <= t < T0[13]:   # detrás de la caja, encima de la tapa
        W = lambda a, b: [N[0] + a, N[1] + b]; f = AMB
        if t < C1: K = [(-9, .1, dict(foot=f, L=W(.10, 1.46), R=W(1.0, 1.46), face="k_malvado", y=.14, m={"dir": [.3, .5]})), (T_CIE - .20, .18, dict(L=W(.04, .98), R=W(1.38, .98), y=-.06, squash=.10, lean=5)), (T_CIE + .02, .18, dict(squash=-.03, y=.02)),
             (T_CIE + .24, .2, dict(squash=0, y=0, face="k_orgullo", lean=-4, head=[0, -6, -5], o=[("L", 0, 34, 15), ("R", 0, -34, 15), ("h", 5, 0, 7.5)])), (T_ERR - .32, .28, dict(face="k_malvado", lean=6, head=[4, 6, 7], o=[("h", 3, 6, 9)], m={"dir": [.3, .4]}))]
        else: K = [(-9, .1, dict(foot=f, y=.24, L=W(.10, 1.46), R=W(.98, 1.46), face="k_contento", lean=4, head=[4, 12, 6], m={"dir": [.4, .9]}, o=[("h", 5, 0, 5)])), (T_CIEN, .3, dict(face="k_carcajada", lean=-3, head=[-4, 8, -6], o=[("h", 5, 12, 15)])), (T_CI2 - .16, .14, dict(L=W(.04, .98), R=W(1.38, .98), y=-.05, squash=.10, face="k_malvado", head=[0, 6, 0])), (T_CI2 + .03, .2, dict(y=0, squash=0, face="k_orgullo")),
             (T_PE2 + .2, .3, dict(L=W(.20, .98), R=W(1.25, .98), lean=7, head=[2, 4, 8], o=[("l", 5, 0, 5), ("h", 5, 0, 5)])), (T_CLI, .08, dict(face="k_sorpresa", squash=-.05, y=.05, L=F(150, -40), R=F(150, -40), head=[0, -12, 0], lean=0, m=[N[0] + 1.0, 1.5, -8.2])), (T_CLI + .30, .25, dict(squash=.03, y=0, L=W(.10, 1.0), R=W(1.40, 1.0), lean=7, head=[8, 14, 8]))]
        s.ch.append(actua("am", t, K)); s.ch.append(ayuda(t, s, 2)); return
    if t < T_BUM:   # busca a dos manos
        a = T0[13]; u = lin(a, a + .30, t); f = mix(AMB, AM, ss(0, 1, u)); f[1] += .16 * hop(u); W = lambda a, b: [N[0] + a, N[1] + b]
        if u < 1: f[0] = keys_([(a, AMB[0]), (a + .14, N[0] - .22), (a + .30, AM[0])], t)
        K = [(-9, .1, dict(foot=f, L=F(130, 0), R=F(130, 0), face="k_sorpresa", lean=-6, m=[N[0] + 1.0, 1.6, -8.4])), (T_AB2 - .16, .14, dict(R=W(.42, .84), L=F(120, 60), lean=10, squash=.08, face="k_sorpresa")), (T_AB2 + .02, .14, dict(R=W(.50, 1.75), lean=-7, squash=-.05, L=F(200, -200))), (T_AB2 + .22, .2, dict(lean=12, L=W(.44, 1.04), R=W(.95, 1.06), head=[6, 14, 8], squash=.04, face="k_miedo"))]
        j = 0; q = T_CG
        while q < T_UNA - .1:   # tira granadas por encima del hombro, una con cada mano
            l = "RL"[j % 2]; o = "LR"[j % 2]; K += [(q, .11, {l: W(.80 - .1 * (j % 3), 1.06), "lean": 13, "head": [6, 14, 8 - 5 * (j % 2)], "squash": .05}), (q + .11, .02, {"o" + l: G2(s=1.0, rr=20 * (1 - 2 * (j % 2)), gy=-170)}), (q + .12, .12, {l: (W(.52, 1.78) if l == "R" else W(-.52, 1.76)), "lean": 4, "squash": -.03}), (q + .23, .02, {"o" + l: None})]
            y = t - q - .23
            if 0 <= y < .8: P0 = W(.52, 1.95) if l == "R" else W(-.52, 1.95); s.ob.append(dict(k="granL", p=r3([P0[0] + (.9 if l == "R" else -.8) * y * (.6 + H(j, 3)), P0[1] + 3.0 * y - 5.2 * y * y, -8.8 + .5 * y]), r=[round(9 * y + j, 2), round(4 * y, 2), round(7 * y, 2)], s=1.25))
            j += 1; q += .25
        z = T_UNA
        K += [(z, .16, dict(R=W(.62, 1.35), oR=G2(s=1.2, rr=10, gy=-190), L=W(-.52, 1.32), oL=G2(s=1.2, rr=-10, gy=-190), lean=0, head=[8, 0, 9], squash=0, face="k_miedo", m={"dir": [.9, .1]})), (z + .68, .14, dict(head=[-5, 0, -7], m={"dir": [-.9, .1]})),
              (T_CUA - .20, .14, dict(R=W(.80, 1.95), L=W(-.72, 1.9), lean=-3)), (T_CUA - .08, .02, dict(oR=None, oL=None)), (T_CUA - .02, .14, dict(R=W(.86, .98), L=W(.55, 1.02), lean=13, head=[6, 16, 8], squash=.07, o=[("R", 34, 20, 24), ("L", 34, -20, 24)])),
              (T_HAL - .02, .02, dict(oR=G2(1, 0, 1.4, 6, -190))), (T_HAL, .34, dict(R=W(.52, 1.22), L=F(70, 170), lean=0, squash=0, head=[4, 0, 5], face="k_miedo", m={"dir": [.9, .2]}, o=[])), (T_HAL + .70, .30, dict(head=[0, 2, 0], face="k_miedo", m="camara", squash=.03, R=W(.50, 1.16)))]
        c = actua("am", t, sorted(K, key=lambda k: k[0])); s.ch.append(c); y_ = ayuda(t, s, 3); y_ and s.ch.append(y_)
        for a, sg, P0 in ((T_CUA - .08, 1, W(.80, 2.1)), (T_CUA - .08, -1, W(-.72, 2.05))):
            y = t - a
            if 0 <= y < .7: s.ob.append(dict(k="granL", p=r3([P0[0] + sg * .9 * y, P0[1] + 3 * y - 5.2 * y * y, -8.8]), r=[round(9 * y, 2), 0, round(7 * y, 2)], s=1.4))
        if t > T_HAL: s.ob += [dict(k="humo3", p=r3([N[0] + .52 + .05 * math.sin(j + t * 3) + .05 * u, N[1] + 1.62 + .5 * u, -8.75]), s=round(.08 + .26 * u, 2), o=round(.8 * (1 - u) * min(1, u * 6), 2), col="#f4ece6") for j in range(6) for u in [((j / 6) + t * 1.1) % 1]]; chispa(s, T_HAL + .02 + .1 * math.floor((t - T_HAL) / .1), [N[0] + .50, N[1] + 1.56, -8.7], 16, .10)
        return
def ayuda(t, s, fase):
    f = list(AYU); W = lambda a, b: [N[0] + a, N[1] + b]
    if fase == 0: return actua("yu", t, [(-9, .1, dict(foot=n(-1.50, PISO, -.30), L=W(-1.72, 1.0), R=W(-1.30, 1.0), face="k_contento", o=[("h", 6, 6, 9), ("R", 20, 12, 13)], m=[N[0] - .7, 2, -9.4]))])
    if fase == 1:
        f[0] = keys_([(T_ENF + .1, N[0] - 1.50), (T_ENF + .7, AYU[0])], t); x = f[0]; sm = T_SAB + .10
        K = [(-9, .1, dict(foot=f, L=F(60, 160), R=F(60, 160), face="k_contento", m=[N[0] - .1, 2.2, -9])), (T_ENF + .8, .2, dict(R=[x + .52, N[1] + 1.36], L=F(60, 190), lean=6, o=[("R", 60, 24, 11)])),      # le abanica
             (T_P1 - .5, .15, dict(face="k_sorpresa", L=F(-60, 40), R=F(-60, 40), lean=-6, head=[-4, 0, -6], o=[], m=[N[0] - .6, 3.4, -5])), (T_P1 + .05, .14, dict(face="k_contento", y=.12, L=F(150, -330), R=F(150, -330), squash=-.05)), (T_P1 + .22, .15, dict(y=0, squash=.05)),
             (T_P2 + .05, .15, dict(L=F(-90, 100), R=F(-90, 100), squash=0, lean=5, o=[("L", 40, 0, 22), ("R", 40, 0, 22)])), (T_P3 + .05, .14, dict(face="k_carcajada", L=F(170, -300), R=F(170, -300), y=.08)), (T_P3 + .3, .2, dict(y=0, o=[("L", 0, 40, 14), ("R", 0, -40, 14)])),
             (T_EST, .2, dict(face="k_contento", L=F(60, 160), R=F(60, 160), o=[], m=[.4, .5, -6.5])), (T_CAZ + .1, .2, dict(face="k_sorpresa", lean=9, head=[6, -6, 6], L=F(-70, 60), R=F(-70, 60), m=[N[0] + .6, 2.0, -8.9])),
             (T_RIS + .22, .2, dict(face="k_carcajada", lean=-9, head=[0, -12, -8], L=F(-140, 190), R=F(-120, 160), o=[("h", 6, 14, 18), ("l", 5, .05, 18)], m=None)), (T_NI + .5, .2, dict(R=F(200, -120), lean=8, head=[8, 4, 8], m=[N[0] - .5, 2.2, -8.9], o=[("h", 6, 12, 16), ("R", 0, 40, 16)])),
             (sm, .08, dict(face="k_dolor", lean=-22, head=[-26, 10, -20], squash=.10, L=F(170, 60), R=F(170, -60), o=[])), (sm + .22, .3, dict(face="k_carcajada", lean=-4, head=[0, -8, -4], squash=0, L=F(-140, 190), R=F(-120, 160), o=[("h", 6, 12, 17)])),
             (T_ABR, .2, dict(face="k_contento", lean=7, head=[6, -4, 6], o=[], m=[N[0] + .9, 1.6, -8.9]))]
        return actua("yu", t, K)
    if fase == 2: return actua("yu", t, [(-9, .1, dict(foot=AYU, L=F(60, 160), R=F(-60, 90), face="k_contento", lean=5, head=[4, 0, 4], m=[N[0] + .5, 2.2, -9.6], o=[("h", 5, 0, 5)])), (T_CLI + .03, .1, dict(face="k_sorpresa", y=.06, L=F(-60, 40), R=F(-60, 40), head=[0, -10, 0])), (T_CLI + .2, .15, dict(y=0))])
    e = T_UNA - .05; x = N[0] - .98 - .95 * lin(e + .22, T_HAL + .15, t); x = x if t < T_HAL + .1 else x; en = ss(T0[13], T0[13] + .45, t); f = mix(AYU, [x + .16 * (1 - ss(e, e + .3, t)), AYU[1], AYU[2] + .3], en)      # se escapa de puntillas
    K = [(-9, .1, dict(foot=f, L=F(-60, 40), R=F(-60, 40), face="k_sorpresa", lean=8, m=[N[0] + .8, 1.8, -8.9])), (T_CG, .15, dict(face="k_miedo", L=[f[0] - .22, N[1] + 1.55], R=[f[0] + .22, N[1] + 1.55], lean=-4, o=[("h", 5, 0, 19)])),
         (e, .2, dict(L=[f[0] - .30, N[1] + 1.10], R=[f[0] + .10, N[1] + 1.10], face="k_preocupado", lean=-9, head=[-4, 0, -5], squash=-.04, o=[], m={"dir": [-.9, .1]})), (T_HAL + .02, .1, dict(face="k_miedo", squash=.05, lean=4, m=[N[0] + .5, 2.1, -8.9]))]
    c = actua("yu", t, K)
    if e + .2 < t < T_HAL + .15: camina(c, f[0], N[0], 1.3, .8); c["foot"][1] += .05 * math.sin((t - e) * 14) ** 2
    return c
# ================= los dos por los aires =================
def lento(y): return y * 1.0 if y < .55 else .55 + (y - .55) * .42 if y < 2.0 else 1.159 + (y - 2.0) * 1.0      # rápido, cámara lenta arriba y rápido otra vez
def tray(P, V, y, g=6.2): u = lento(y); return [P[0] + V[0] * u, P[1] + V[1] * u - g / 2 * u * u, P[2] + V[2] * u]
A_AM, V_AM = n(-.14, .35, .4), [.28, 7.0, 4.3]; A_YU, V_YU = n(-1.6, .35, .1), [.62, 6.3, 3.9]
T_AG = T_VUE + .33 * _D      # el ametrallador cae sentado en el charco
SEN = [1.95, -.78, -3.90]; HU0, HU1 = T_VUE + .84 * _D + .10, T_DEDO + .12      # …y se hunde de vergüenza antes del primer plano: al final ya no está detrás del sargento
def explosion(t, s):
    y = t - T_BUM; u = lento(y)
    if y < 0: return
    if y < .10: s.fx.append(dict(t="tinte", col=f"rgba(255,248,226,{[.96, .8, .45][min(2, int(y * 30 + .01))]})", op="source-over"))
    sacude(s, T_BUM, 60, 74, .9)
    s.hide += ["montonN", "dentro", "redN", "sueloN", "postN_a"]; s.offs["craterN"] = [0, 60, 0] if y > .10 else [0, 0, 0]
    # bola de fuego: crece en 4 fotogramas y se apaga en menos de un segundo; el humo se queda
    f = eo(y / .16) * (1 - ss(.45, 1.45, y))
    if f > .02: s.ob += [dict(k="chispa3", p=r3(n(math.cos(H(j, 1) * 6.28) * 1.5 * H(j, 2) * (.5 + .6 * eo(y / .5)), .25 + 2.2 * H(j, 3) * (.4 + .8 * eo(y / .5)), .7)), s=round((1.0 + 1.4 * H(j, 4)) * (.4 + .6 * f), 2), o=round((.50 if y < .1 else .24 + .14 * H(j, 6)) * f, 3), nd=1, col=["#ff8a2a", "#ff5a1a", "#ffb040"][j % 3]) for j in range(28)]
    for j in range(30): a = H(j, 11) * 6.28; q = eo(y / 1.3, 2); s.ob.append(dict(k="humo3", p=r3(n(math.cos(a) * (.4 + 2.2 * H(j, 12)) * q, .5 + 3.4 * H(j, 13) * q + .35 * y, -1.2)), s=round((.7 + 2.1 * q) * (.6 + .6 * H(j, 14)), 2), o=round(.72 * min(1, y * 9) * (1 - ss(2.2, 4.0, y)), 2), nd=1 if y < 2.0 else 0, col=["#f0b890", "#b8909c", "#7c6276"][j % 3]))
    if y > 1.6: s.ob += humo_nido(t, ss(1.6, 3.2, y))
    # el nido, por piezas
    DE = dict(ametN=([.9, 8.0, 4.9], [2.2, 3.1, 7.5], 0), chapaN=([-1.0, 6.4, 1.0], [2.2, .8, 1.7], 0), postN_i=([-1.7, 4.4, .8], [.4, .3, 3.4], 0), postN_d=([2.3, 5.2, .8], [.8, .3, -3.6], 0), pizN=([-1.9, 4.9, 1.6], [2.0, 1.2, 2.4], 0), colgN=([.4, 5.0, .4], [.6, 1.0, 1.2], 0), boteN0=([-1.0, 6.4, 2.4], [5, 3, 6], 0), boteN1=([1.0, 6.0, 2.2], [5, 3, -6], 0), tapaN=([1.5, 6.8, 1.8], [-4.4, 1.4, -2.6], -1.76), cajaN=([.9, 3.4, 1.2], [1.0, .6, -1.5], 0))
    for k, (v, w, r0) in DE.items(): p = tray([0, 0, 0], v, y); s.offs[k] = p; s.rot[k] = r3([r0 + w[0] * u, w[1] * u + (.40 if k == "ametN" else 0), w[2] * u]); (p[1] < -1.6) and s.hide.append(k)
    for j in range(66):
        a = H(j, 31) * 6.28; v = [math.cos(a) * (1.0 + 2.6 * H(j, 32)), 2.4 + 5.2 * H(j, 33), math.sin(a) * 1.2 + 1.2]; p = tray([0, 0, 0], v, y); k = f"sN_{j:02d}"; s.offs[k] = p; s.rot[k] = r3([(H(j, 34) - .5) * 9 * u, (H(j, 35) - .5) * 9 * u, (H(j, 36) - .5) * 9 * u]); (p[1] < -1.8) and s.hide.append(k)
    for k, m, sd, s0 in (("terronG", 30, 41, .7), ("granL", 10, 43, 1.3), ("tabla3", 10, 45, 1.0), ("terronP", 22, 47, 1.5)):
        for j in range(m):
            a = H(j, sd) * 6.28; v = [math.cos(a) * (.8 + 3.0 * H(j, sd + 1)), 3.0 + 5.4 * H(j, sd + 2), math.sin(a) * 1.5 + 1.6 + 2.6 * H(j, sd + 5) * (j % 3 == 0)]; p = tray(n(0, .5, .3), v, y)
            if p[1] > hf(p[0], p[2]): s.ob.append(dict(k=k, p=r3(p), r=r3([H(j) * 6 + 5 * u, H(j, 2) * 6 + 4 * u, 3 * u]), s=round(s0 * (.7 + .6 * H(j, sd + 3)), 2)))
    # los dos, enteros y asustados
    if t < T_AG:
        p = tray(A_AM, V_AM, y); e = lin(T_VUE - .2, T_AG, t); p = mix(p, [SEN[0], 5.2 + (SEN[1] - 5.2) * e * e, SEN[2]], ss(0, .35, e)) if e > 0 else p
        K = [(-9, .1, dict(foot=[0, 0, 0], L=F(230, -420), R=F(240, -430), face="k_sorpresa", head=[0, -10, 0], squash=-.05, quem=1, o=[("L", 60, 70, 15), ("R", 60, 70, 13), ("h", 6, 6, 9)])), (T_BUM + .75, .2, dict(face="k_miedo", L=F(260, -160), R=F(260, -160), m={"dir": [0, .9]})), (T_BUM + 1.5, .2, dict(face="k_dolor"))]
        c = actua("am", t, K); c.update(foot=r3(p), air=3, noCast=1, noShadow=1, zBias=2.5, rot=round(16 * math.sin(u * 2.4) - 10 * u, 1)); k = math.sin(t * 15); c["legIK"] = dict(hip=[0, 0], L=[round(-60 - 70 * k), round(-60 - 60 * k)], R=[round(60 - 70 * k), round(-60 + 60 * k)], rotL=0, rotR=0); s.ch.append(c)
    if y < 2.9:
        p = tray(A_YU, V_YU, y); c = actua("yu", t, [(-9, .1, dict(foot=[0, 0, 0], L=F(220, -400), R=F(220, -400), face="k_dolor", squash=-.05, quem=1, o=[("L", 60, 70, 14), ("R", 60, -70, 16)])), (T_BUM + .8, .2, dict(face="k_miedo"))])
        c.update(foot=r3(p), air=3, noCast=1, noShadow=1, zBias=2.5, rot=round(-20 - 60 * u, 1)); k = math.sin(t * 16); c["legIK"] = dict(hip=[0, 0], L=[round(-60 - 90 * k), round(-60 - 60 * k)], R=[round(60 - 90 * k), round(-60 + 60 * k)], rotL=0, rotR=0); s.ch.append(c)
def vuelta(t, s):
    if t < T_VUE - .80: return
    if t >= T_AG:   # sentado en el charco, con el agua por la cintura
        f = list(SEN); hu = ss(HU0, HU1, t); f[1] -= 1.55 * hu; f[1] -= .12 * math.exp(-(t - T_AG) * 5) * math.cos((t - T_AG) * 16); hit = VB[3][0]
        K = [(-9, .1, dict(foot=f, L=F(120, -60), R=F(120, -60), face="k_sorpresa", quem=1, m="camara")), (hit, .05, dict(head=[0, 22, 6], squash=.06, face="k_dolor")), (hit + .14, .25, dict(head=[0, 0, -4], squash=0, face="k_miedo", L=F(40, 120), R=F(40, 120), m=[1.0, .9, -2])), (T_CAS, .4, dict(face="k_preocupado", head=[0, 6, 5])), (T_AFO, .3, dict(head=[0, 0, -6], face="k_triste"))]
        c = actua("am", t, K); c.update(corte=-.21, noCast=1, noShadow=1, zBias=.02)
        if t < HU1: s.ch.append(c); s.ob += humea(t, [SEN[0], .95 - 1.55 * hu, -3.8], .8 * (1 - hu))
        w = t - T_AG; k = (.72 + .28 * back(w / .20, 2.4) if w < .20 else 1) * (1 - .75 * ss(HU1 - .12, HU1 + .25, t))      # el barro que levanta al caer: un reborde alrededor que tapa por donde entra
        if t < HU1 + .25: s.ob.append(dict(k="charco95", p=[SEN[0], round(-.14 - .04 * (1 - min(1, w / .1)) - .16 * ss(HU1, HU1 + .25, t), 3), SEN[2] + .03], r=[0, .3, 0], s=round(1.06 * k * (1 + .03 * math.sin(t * 9) * math.exp(-w)), 3)))
        for q_ in (HU0 + .10,):
            if visto(t, q_, q_ + .3): s.fx.append(dict(t="agua", b=gotas(t, q_, [SEN[0], -.12, -3.55], 9, 660 + int(q_ * 10), 1.0, .026, .16), col="#a8847c", sb=1))
        if t < T_AG + .7: s.fx.append(dict(t="agua", b=gotas(t, T_AG, [SEN[0], -.17, -3.85], 34, 610, 2.4, .030, .42), col="#a8847c", sb=1)); s.ob += terrones(t, T_AG, [SEN[0], -.1, -3.6], [0, 3, .4], 12, 620, .9, 2.4)
    q = anilla2(t)
    if q:
        p, r, j = q
        if j < 6: s.ob.append(dict(k="anilla", p=r3(p), r=r3(r), s=1.75 if j > 2 else 2.0))
        s.hilo = [dict(pts=[s.mh, r3(mix(s.mh, p, .5)), r3(p)], sag=round(.10 + .10 * math.sin(t * 9), 3), n=16, px=4.5, bri=round((t * 1.6) % 1, 2), brw=.12)] if getattr(s, "mh", None) else []
        s.fx.append(dict(t="rastro", pts=[r3(anilla2(max(VB[0][0], t - w))[0]) for w in (.20, .14, .08, .02)], w=8, a=.65))
        if (t * 3.3) % 1 < .5: s.fx.append(dict(t="brillo", p=r3([p[0] + .1, p[1] + .1, p[2]]), r=round(26 * hop(((t * 3.3) % 1) / .5), 1)))
    for j, (a, P, h) in enumerate(VB[1:-1]):
        if visto(t, a, a + .5):
            if j in (0, 1, 3, 4): s.ob += terrones(t, a, P, [0, 2.0, .5], 7, 640 + j, .7, 1.4); s.fx.append(dict(t="masa", b=polvareda([P[0], P[1] - .05, P[2]], t - a, 7, .05, 650 + j, .5), **BARRO))
            else: chispa(s, a, [P[0], P[1] + .04, P[2] + .1], 46, .12)
# ================= «Verás» =================
def terraza(t, s):
    vx = 199.18; f = [vx, 0, -.25]; tip = [vx + .60, 1.12, .1]; a = T_CHI; s.vela = [X1 - .1, 1.45, .3]; s.velaI = 3
    fu = t >= T_FUE
    K = [(-9, .1, dict(foot=f, L=F(60, 215), R=[vx + .56, .90], face="k_contento", oR=dict(k="bengala", s=1.0, r=14, ph=round(t * 11, 2)), m=[tip[0], 1.1, .1], o=[("R", 26, 14, 6), ("h", 4, 0, 6)])),
         (a + .1, .2, dict(head=[4, 8, 6], lean=5, m=[X1 - .42, .05, .6], face="k_sorpresa")), (T_NAD, .2, dict(L=F(150, -40), lean=-3, head=[0, -6, -6], face="k_chulo", m="camara", o=[("h", 5, 0, 9)])),
         (T_DEN, .25, dict(L=F(60, 215), R=[vx + .74, 1.08], lean=6, head=[6, -4, 5], face="k_contento", o=[("R", 18, 12, 9)])), (T_DEN + .34, .1, dict(m=[X1 + .6, .7, 0])),
         (T_CAJ + .1, .2, dict(face="k_sorpresa", lean=-6, head=[-5, 0, -4], L=F(-60, 60), o=[("h", 4, 0, 18)])),
         (T_FUE, .10, dict(L=[vx - .28, 1.18], R=[vx + .36, 1.18], oR=None, lean=-12, squash=-.06, y=.16, head=[-6, -10, -8], o=[])), (T_FUE + .22, .15, dict(y=0, squash=.07)), (T_FUE + .5, .42, dict(face="k_carcajada", squash=0, lean=-4, head=[0, -16, -4], L=F(190, -330), R=F(190, -330), m={"dir": [.4, -.9]}, o=[("L", 20, 50, 13), ("R", 20, -50, 13), ("y", .10, 0, 7)]))]
    s.ch.append(actua("ve", t, K))
    # chispa 1: salta de la bengala, da dos botes en el suelo y se apaga con un «pss»
    b = [(a, [tip[0], 1.14, .1], .25), (a + .42, [X1 - .56, .05, .55], .34), (a + .74, [X1 - .44, .05, .62], .14), (a + .96, [X1 - .38, .05, .65], 0), (T_NAD, [X1 - .38, .05, .65], 0)]
    for (q0, A, h), (q1, B, _) in zip(b, b[1:]):
        if q0 <= t < q1: p = r3(vuela(t, q0, q1, A, B, h)); k = 1 - .75 * ss(a + .9, T_NAD, t); s.ob += [dict(k="chispa3", p=p, s=round(.42 * k, 2), o=1), dict(k="chispa3", p=p, s=round(.15 * k, 2), o=1, col="#ffffff")]; s.fx.append(dict(t="brasas", b=[p + [round(.012 * k, 4)]]))
    y = t - T_NAD
    if 0 <= y < 1.2: s.ob += [dict(k="humo3", p=r3([X1 - .38 + .03 * math.sin(j + t * 3), .08 + .5 * u, .62]), s=round(.06 + .24 * u, 2), o=round(.6 * (1 - u) * (1 - y / 1.2), 2), col="#d8d4ee") for j in range(5) for u in [((j / 5) + t * .9) % 1]]
    # chispa 2: cae dentro de la caja
    A = [tip[0] + .16, 1.28, .1]; B = [X1 + .62, .45, -.30]; c0 = T_CAJ - .42
    if c0 <= t < T_CAJ: p = r3(vuela(t, c0, T_CAJ, A, B, .35)); s.ob += [dict(k="chispa3", p=p, s=.42, o=1), dict(k="chispa3", p=p, s=.15, o=1, col="#ffffff")]
    if visto(t, T_CAJ, T_FUE): q = lin(T_CAJ, T_FUE, t); s.offs["cajaF"] = [.012 * math.sin(t * 61) * (1 + 2 * q), .012 * math.sin(t * 53) ** 2 * (1 + 2 * q), 0]; s.ob += [dict(k="chispa3", p=r3([X1 + .62 + (H(int(t * 15) + j, 3) - .5) * .8, .48 + .25 * H(int(t * 15) + j, 4), -.2]), s=round(.2 + .3 * q, 2), o=.8) for j in range(4 + int(6 * q))]
    if fu:
        y = t - T_FUE; s.velaI = 5 + 3 * math.sin(t * 17) ** 2; s.hide.append("cohetesF")
        R_ = [(-.42, .0, 5.0, "255,110,120", 1.3), (.10, .10, 6.0, "255,205,70", 1.2), (.42, .22, 5.2, "90,200,255", 1.45), (-.10, .40, 6.6, "150,240,140", 1.3), (.30, .58, 5.4, "255,140,220", 1.3), (-.30, .80, 6.0, "255,205,70", 1.4), (.05, 1.0, 5.0, "90,200,255", 1.3), (.5, 1.2, 6.2, "255,110,120", 1.3)]
        for j, (dx, d, v, col, rr) in enumerate(R_):
            w = y - d; T_ = .62
            if 0 <= w < T_: s.ob.append(dict(k="cohete3", p=r3([X1 + .62 + dx + dx * 2.2 * w, .6 + v * w - 1.2 * w * w, -.35 - 5 * w]), d=[dx * .5, 1, -.3], s=1.35)); s.fx.append(dict(t="rastro", pts=[r3([X1 + .62 + dx + dx * 2.2 * q, .6 + v * q - 1.2 * q * q, -.35 - 5 * q]) for q in (max(0, w - .25), max(0, w - .16), max(0, w - .08), w)], w=13, a=.8))
            elif T_ <= w < T_ + 1.2: s.fx.append(dict(t="palmera", p=[X1 + .55 + dx * 3.4 - .3, 3.9 + .35 * (j % 3), -4.6], r=rr, u=round(lin(T_, T_ + 1.2, w) ** .75, 3), col=col))
        s.ob += [dict(k="chispa3", p=r3([X1 + .62 + (H(j, 1) - .5) * 1.0, .5 + .8 * u, -.2]), s=round((.25 + .3 * H(j, 3)) * (1 - .5 * u), 2), o=round(.6 * (1 - u), 2), col=["#ffb040", "#ff7a40", "#ffd070"][j % 3]) for j in range(12) for u in [(H(j, 2) + t * 1.9) % 1]]; s.fx.append(dict(t="palmera", p=[X1 + .62, .75, -.2], r=.55, u=round(.2 + .5 * ((t * 2.3) % 1), 3), col="255,200,90", n=16))
        s.ob += [dict(k="humo3", p=r3([X1 + .62 + (H(j, 5) - .5) * 1.6, .5 + 1.2 * u, -.9]), s=round(.5 + .7 * u, 2), o=round(.38 * (1 - u), 2), col="#b8a8e0") for j in range(8) for u in [(H(j, 6) + t * .6) % 1]]; sacude(s, T_FUE, 14, 22)
# ================= fotograma =================
def animo(t):
    if C1 <= t < C2: return "noche95"
    return ["tarde95", "humo95", round(ss(T_BUM + .1, T_BUM + 1.6, t), 3)] if t > T_BUM else "tarde95"
def frame(i):
    t = i / FPS; s = S(); s.i = i; s.t = t; s.ch, s.fx, s.bg, s.ob, s.hide, s.offs, s.rot = [], [], [], [], [], {}, {}; s.hilo = []; s.mh = s.gr = None; s.vela = None; s.velaI = 0
    if C1 <= t < C2: terraza(t, s)
    else:
        dispara(t, s); pescador(t, s); sargento(t, s); burlones(t, s)
        if t < T_BUM: ametrallador(t, s)
        explosion(t, s); vuelta(t, s)
        g = gran1(t)
        if g:
            s.ob.append(g)
            if t < T_LAN + .9: s.fx.append(dict(t="rastro", pts=[gran1(max(T_LAN, t - q))["p"] for q in (.16, .11, .06, .01)], w=10, a=.7))
        g and flare(s, T_ANI0, [g['p'][0] + .30, g['p'][1] + .04, g['p'][2] + .3], 80, .5, 3)
        if t >= T_TIN - .02: q = gran1(T_TIN)["p"]; flare(s, T_TIN, q, 60, .4, 4)
        # tapa, montón, hilo
        a = tapa(t)
        if t < T_BUM: s.rot["tapaN"] = [round(a, 4), 0, 0]; s.offs["montonN"] = [0, round(-.09 * (1 - min(1, -a / .5)), 4), 0]
        s.hide.append("dentroA"); (t < T_MET + .12 or t > T_HAL - .05) and s.hide.append("dentroG")
        if s.mh and t < T_BUM:
            en = t >= T_MET + .1; al = ss(T_HIL + .1, T_HIL + .3, t); te = min(1.02, ss(T_TIR, T_TIR + .10, t) + .12 * golpe(t, T_TIR + .1, 7, 26)); b = BOCA if en or t > T_TIY else n(.30, .72, .95)
            if t < T_CLI + .02: br = lin(T_DED - .15, T_BUR + .35, t) if visto(t, T_DED - .15, T_BUR + .35) else lin(T_TIR, T_TIR + .38, t) if visto(t, T_TIR, T_TIR + .38) else (t * .45) % 1.6 if t > T_TIY else None; s.hilo = [dict(pts=(tz := traza(t, s.mh, b, te))['pts'], px=4.6, a=round(al, 2), n=tz['n'], suave=4, **({} if br is None else dict(bri=round(br, 3), brw=.12)))]
        if T_ENF + .25 <= t < T_MET + .1:      # mientras la granada viaja: nada; cuando llega, el hilo va detrás de ella
            s.hilo = []
            if s.gr and t < T_CAZ: s.hilo = [dict(pts=[[.45, .74, .26], [.40, None, -2.0], [.30, None, -4.3], s.gr], px=4.4, n=14)]
            elif s.gr: s.hilo = [dict(pts=[[.45, .74, .26], [.40, None, -2.0], [.55, None, -4.8], [1.0, None, -7.0], n(.05, .16, 2.0)], px=4.4, n=12), dict(pts=[n(.05, .16, 2.0), n(.10, .42, 1.62), r3(s.gr)], px=5.2, n=12, suave=6, sag=.10, mano='am')]
        if C2 <= t < T_CLI + .02 or T_TAP <= t < C1:      # el hilo, pillado por la tapa
            if not s.hilo or True: te = ss(T_TIR, T_TIR + .10, t); s.hilo = s.hilo if t >= T_PE2 and t < T_TIR + .5 and s.mh and False else [dict(pts=(tz := traza(t, s.mh or [.16, .84, .26], BOCA, min(1, te)))['pts'], px=5.2, n=tz['n'], suave=4, bri=round((t * .8) % 1.5, 3), brw=.10)]
        if visto(t, T_CLI, T_CLI + 1.3):      # clic: la anilla sale por la rendija y se va por el hilo
            y = t - T_CLI; p = n(1.0 - .05 * y, .70 + .30 * hop(y / .5) * .6 + .02, 1.0 + .55 * eo(y / .4)) if y < .5 else r3(mix(n(.98, .72, 1.55), n(.55, .16, 2.4), eo((y - .5) / .5)))
            s.ob.append(dict(k="anilla", p=r3(p), r=[round(.2 + 1.2 * y, 3), round(.35 + 5 * y, 3), round(.45 + 3 * y, 3)], s=2.0)); s.hilo = [dict(pts=[r3(p), r3(n(.62, .14, 2.3)), r3(n(.2, .06, 3.2))], px=5, n=14, bri=.2, brw=.2)]
            chispa(s, T_CLI, n(1.02, .74, 1.02), 54, .12); flare(s, T_CLI, n(1.05, .82, 1.1), 80, .3, 4)
        # la caja vacía sale de una patada
        t > T_KIC + .9 and s.hide.append("cajaVacia")
        if t < T_BUR + .6:
            y = t - T_KIC; s.offs["cajaVacia"] = [-.42, 0, 0] if y < 0 else r3([-.42 + 3.4 * y, max(-.02, 2.7 * y - 4.9 * y * y) if y < .6 else 0, .2 * y]); s.rot["cajaVacia"] = [0, -.22, round(-7 * min(y, .55), 3)] if y > 0 else [0, -.22, 0]
            if 0 <= y < .5: s.bg.append(dict(t="masa", b=polvareda([1.25, -.1, .15], y, 9, .07, 700, .9), **BARRO))
        s.hide += ["zz"]
        # fuego de artillería al fondo y humo: la guerra sigue
        for j, a in enumerate([1.1, 3.0, 5.9, 8.4, 11.3, 14.6, 17.2, 21.5, 26.9, 30.8, 34.9, 38.4, 48.9]):
            y = t - a; X = [-9, 6, 13, -5, 9, -12, 4, 11, -7, 8, -10, 5, -6][j]
            if 0 <= y < 2.0 and a < T_BUM - 1.2: P = [X, 2.0, -34]; s.ob += [dict(k="humo3", p=r3([P[0] + (H(k, 80 + j) - .5) * 2 * eo(y), P[1] + 3.4 * H(k, 81 + j) * eo(y / 1.2), P[2]]), s=round(1.2 + 2.4 * eo(y / 1.5) * H(k, 82 + j), 2), o=round(.7 * (1 - y / 2), 2), col="#8a6e80") for k in range(6)]; y < .12 and s.ob.append(dict(k="chispa3", p=[X, 2.6, -33.5], s=4.0, o=.9))
    p, l, f = camara(t)
    for t0, d in VIAJES:
        if visto(t, t0 + .1, t0 + d - .1): s.fx.append(dict(t="zoomb", k=round(.12 * hop((t - t0 - .1) / (d - .2)), 3), x=540, y=880))
    for c in CORTES:
        if visto(t, c, c + .13): s.fx.append(dict(t="barrido", dx=round(460 * (1 - (t - c) / .13))))
    o = dict(t=round(t, 3), mood=animo(t), p=r3(p), l=r3(l), fov=round(f, 3), chars=s.ch, fx=s.fx, bgfx=s.bg, obj3=s.ob, hide=s.hide, offs={k: r3(v) for k, v in s.offs.items()}, rot=s.rot, hilo=s.hilo)
    if s.vela: o["vela"] = r3(s.vela); o["velaI"] = round(s.velaI, 2)
    return o
def segmentos(Fs):   # quien vuelve a escena después de faltar es otra «pista»: así la inercia no arrastra su pose vieja
    U = {}; C = {}
    for i, f in enumerate(Fs):
        for c in f["chars"]:
            w = c["who"]
            if w not in U or i - U[w] > 2: C[w] = C.get(w, 0) + 1
            U[w] = i; c["id"] = w if C[w] == 1 else f"{w}{C[w]}"
    return Fs
def todos(): return segmentos([frame(i) for i in range(round(TOT * FPS))])
# golpes de casco, saltos, temblores y barro que mancha (los usa pasa95.js)
EV = dict(golpes=[dict(quien="pz", t=.42, tipo="casco", fuerza=.6), dict(quien="pz", t=T_PLO, tipo="casco", fuerza=.8, lado=-1), dict(quien="sz", t=T_KIC, tipo="casco", fuerza=.6), dict(quien="u2", t=T_TIG, tipo="casco", fuerza=1.1),
      dict(quien="am", t=T_P3, tipo="casco", fuerza=.5), dict(quien="sz", t=T_SZB, tipo="casco", fuerza=1.5, lado=1), dict(quien="pz", t=T_SZB + .04, tipo="casco", fuerza=.7), dict(quien="u1", t=T_SZB + .05, tipo="casco", fuerza=.6), dict(quien="u2", t=T_SZB + .05, tipo="casco", fuerza=.8),
      dict(quien="pz", t=T_BUM + .10, tipo="casco", fuerza=1.4, lado=-1), dict(quien="u1", t=T_BUM + .1, tipo="casco", fuerza=1), dict(quien="u2", t=T_BUM + .1, tipo="casco", fuerza=1.3), dict(quien="sz", t=T_BUM + .1, tipo="casco", fuerza=1), dict(quien="pz", t=VB[6][0], tipo="casco", fuerza=.5), dict(quien="am", t=VB[3][0], tipo="casco", fuerza=.6)],
      sucio=[dict(quien="sz", t=T_SZB, a=.95), dict(quien="pz", t=T_PLO, a=.35), dict(quien="u2", t=T_SZB, a=.2), dict(quien="u1", t=T_SZB, a=.2), dict(quien="am", t=T_BUM, a=.5), dict(quien="yu", t=T_BUM, a=.5), dict(quien="u1", t=T_BUM, a=.35), dict(quien="u2", t=T_BUM, a=.35)])
if __name__ == "__main__":
    m = sys.argv[1]
    if m == "frames": print(json.dumps(dict(F=todos(), EV=EV)))
    elif m == "words": print(json.dumps(WORDS, ensure_ascii=False))
    elif m == "plan": print("TOT", TOT, "cortes", round(C1, 2), round(C2, 2)); [print(l + 1, round(a, 2), LINES[l][0][:50]) for l, a in enumerate(T0)]; print({k: round(v, 2) for k, v in globals().items() if k.startswith("T_") and isinstance(v, float)})
