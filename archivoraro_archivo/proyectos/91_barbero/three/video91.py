# video91.py — VÍDEO ENTERO del 91 «El barbero». Las frases 13–16 son el clip aprobado (anim91.py) sin tocar.
# python3 video91.py frames|words|key "t1,t2"|plan
import json, math, sys, os, re
import anim91 as V
from anim91 import ss, lin, eo, mix, add, sub, nor, N, H, keys, MY, sway, orb, SEN, NAV, MIR, YM
FPS = 30; pi = math.pi
LINES = [
 ("Este soldado se ata el fusil a la espalda, apuntando hacia atrás… y se pone a afeitarse, con un francotirador cazándolos.", 6.7),
 ("Su sargento le tira la toalla a la cara: «¡Nos están cazando… y tú poniéndote guapo!»", 5.1),
 ("Él ni se gira: «No me hagas reír, que me corto.»", 3.6),
 ("Y se pone más raro. Se sienta de espaldas al enemigo… y mueve un espejito, milímetro a milímetro.", 6.3),
 ("Luego se ata el gatillo a la muñeca con una cuerda… y se afeita solo media cara.", 5.3),
 ("Los demás ya le llaman «el barbero». «Oye, barbero, ¿me cortas las puntas?»", 4.9),
 ("Mientras, en la colina, el francotirador solo se asoma cuando nadie le mira.", 4.9),
 ("Y hoy tiene delante una nuca. El disparo más fácil de su guerra.", 4.3),
 ("Y ese es su error.", 1.7),
 ("Verás: es como el retrovisor del coche.", 2.6),
 ("Miras hacia delante… y ves lo que tienes detrás.", 3.2),
 ("El barbero no mira su barba. Mira la colina.", 3.2)]
FIN = ("El sargento le quita el sillón, muy serio: «A mí… las patillas.»", 4.2)
GAP = .18; VEL = .925
def reparte(txt, t0, d, l):
    ws = txt.split(); peso = [len(re.sub(r"\W", "", w)) ** .75 + 1.1 + (2.6 if w[-1] in "….:»" or w.endswith("!»") else 1.2 if w[-1] in ",?" else 0) for w in ws]; k = d / sum(peso); out = []; t = t0
    for w, p in zip(ws, peso): out.append([round(t, 3), round(t + p * k * .92, 3), w, l]); t += p * k
    return out
WORDS = []; T0 = []; t = .12
AL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "voz91.json")      # con la voz: [[ini, fin, palabra, línea]…] de todo el guion
for l, (txt, d) in enumerate(LINES): T0.append(t); WORDS += reparte(txt, t, d * VEL, l); t += d * VEL + GAP
C0 = round(round((t - .1) * FPS) / FPS, 4); C1 = C0 + V.TOT                         # el clip va de C0 a C1
WORDS += [[round(a + C0, 3), round(b + C0, 3), w, l - 1] for a, b, w, l in V.WORDS]
T0 += [C0, C0 + 3.1, C0 + 6.85, C0 + 8.6, C1 + .12]; WORDS += reparte(FIN[0], C1 + .12, FIN[1], 16)
TOT = round((C1 + .12 + FIN[1] + 1.0) * FPS) / FPS
warp = unwarp = lambda x: x            # tiempo dentro del vídeo (desde C0) ↔ tiempo del clip aprobado
if os.path.exists(AL) and not os.environ.get("SIN_VOZ"):      # tiempos de la voz de verdad (voz91.py)
    WORDS = json.load(open(AL)); T0 = [next(w[0] for w in WORDS if w[3] == l) for l in range(17)]; _w = lambda l, w: next(x[0] for x in WORDS if x[3] == l and re.sub(r"[^a-záéíóúñ]", "", x[2].lower()) == w)
    C0 = round(round((T0[12] - .12) * FPS) / FPS, 4); BU = _w(15, "su")
    ANC = [(C0, 0), (_w(12, "asoma"), 2.0), (_w(12, "cabeza") + .26, V.T_SW), (T0[13] + .02, V.T_F), (_w(13, "cuello") - .10, 5.0), (_w(13, "la") + .10, 5.62), (_w(13, "rozando") + .72, V.SL1), (T0[14] + .22, V.T_POLE), (_w(14, "afeita") + .55, 7.5), (_w(15, "sonríe") - .05, V.T_SMILE), (_w(15, "tira") + .10, V.T_PULL), (BU, V.T_B), (BU + V.TOT - V.T_B, V.TOT)]
    ANC = [(a - C0, b) for a, b in ANC]; _n1 = len(ANC); _d = [(ANC[j + 1][1] - ANC[j][1]) / (ANC[j + 1][0] - ANC[j][0]) for j in range(_n1 - 1)]; _m = [_d[0]] + [2 * p * q / (p + q) for p, q in zip(_d, _d[1:])] + [1.0]; _m[-2] = 1.0
    def warp(x):      # curva suave que pasa por las marcas: sin cambios de velocidad a golpes
        if x <= 0: return x
        if x >= ANC[-1][0]: return ANC[-1][1] + x - ANC[-1][0]
        j = max(k for k in range(_n1) if ANC[k][0] <= x); (a, p), (b, q) = ANC[j], ANC[j + 1]; h = b - a; u = (x - a) / h; u2, u3 = u * u, u ** 3
        return (2 * u3 - 3 * u2 + 1) * p + (u3 - 2 * u2 + u) * h * _m[j] + (3 * u2 - 2 * u3) * q + (u3 - u2) * h * _m[j + 1]
    def unwarp(y):
        if y <= 0 or y >= V.TOT: return y if y <= 0 else ANC[-1][0] + y - V.TOT
        a, b = 0, ANC[-1][0]
        for _ in range(40): c = (a + b) / 2; a, b = (c, b) if warp(c) < y else (a, c)
        return (a + b) / 2
    C1 = round(round((C0 + ANC[-1][0]) * FPS) / FPS, 4); TOT = round((WORDS[-1][1] + .95) * FPS) / FPS
_n = lambda s: re.sub(r"[^a-záéíóúñ]", "", s.lower())
def tw(l, w, k=0, fin=False): L = [x for x in WORDS if x[3] == l and _n(x[2]) == _n(w)]; return L[k][1 if fin else 0]
def ult(l): return [x for x in WORDS if x[3] == l][-1][1]
r3 = lambda v: [round(x, 4) for x in v]
STEP = 420
def anda(dist, sgn=1, amp=1.0, HH=1.86):
    s_m = STEP * HH / 2000; p = dist / (2 * s_m); o = {}
    for f, off in (("L", 0), ("R", .5)):
        u = (p + off) % 1
        if u < .5: x = STEP / 2 - STEP * u / .5; y = 0; rt = 0
        else: v = (u - .5) / .5; v = v * v * (3 - 2 * v); x = -STEP / 2 + STEP * v; y = -95 * math.sin(pi * v) * amp; rt = 18 * math.sin(pi * v) * sgn
        o[f] = [sgn * x * amp, y]; o["rot" + f] = rt
    ph = 4 * pi * p; arm = 150 * math.sin(2 * pi * p) * amp
    return dict(hip=[10 * math.sin(2 * pi * p) * amp, 26 - 18 * (1 - abs(math.cos(ph))) * amp], L=o["L"], R=o["R"], rotL=o["rotL"], rotR=o["rotR"], kneeOut=.35), {"L": {"d": [-20 - arm * sgn * .3, 440 - abs(arm) * .25], "hand": "fist"}, "R": {"d": [-20 + arm * sgn * .3, 440 - abs(arm) * .25], "hand": "fist"}}
F = lambda x, y, **k: dict(d=[round(x, 1), round(y, 1)], hand="fist", **k)
def habla(t, a, b): return round(.25 + .6 * abs(math.sin(t * 10.5)), 2) if a <= t < b else None
def PH(who, foot, face, L, R, **k):
    d = dict(who=who, id=k.pop("id", who), foot=r3(foot), face=face, pose=dict(L=L, R=R)); d.update({a: b for a, b in k.items() if b is not None}); return d
def golpe(t, t0, k=8, w=22): return math.exp(-(t - t0) * k) * math.sin((t - t0) * w) if t >= t0 else 0

# ================= momentos =================
T_LAZO = [.02, .50, .74]; T_NUDO0 = tw(0, "espalda,") - .02     # tres vueltas de soga · el tirón final que aprieta
T_TIRON = [.42, T_NUDO0]
T_ESP0 = tw(0, "pone") - .22; T_ESP1 = T_ESP0 + .85; T_NAVA = tw(0, "afeitarse,") + .28     # se echa la espuma
T_D1 = tw(0, "francotirador") + .02; T_PIF = T_D1 + .16               # fogonazo en el molino · revienta el frasco
T_LANZA = tw(1, "tira") + .05; T_PLAF = tw(1, "cara:") - .02          # vuela la toalla · en la cara
T_GRITA = tw(1, "¡Nos"); T_CAZ = tw(1, "cazando…"); T_TU = tw(1, "y", 0)
T_DEDO = tw(2, "Él") + .1; T_BOCA = tw(2, "«No")
T_SILLA = tw(3, "raro.") - .05; T_CAE = T_SILLA + .26
T_ESPEJO = tw(3, "mueve") - .30; T_MM = [tw(3, "espejito,"), tw(3, "milímetro") , (tw(3, "milímetro") + tw(3, "milímetro", 1)) / 2, tw(3, "milímetro", 1)]
T_V4 = T0[4] - .10                                    # volvemos delante
T_NUDO = tw(4, "muñeca"); T_NUDO2 = tw(4, "cuerda…") + .25
RAS = [tw(4, "se", 1) - .05, tw(4, "solo") - .05, tw(4, "cara.") - .05]      # tres pasadas de navaja
T_BU = T0[5] - .05; T_OYE = tw(5, "«Oye,"); T_CORTA = ult(5) - .12; T_BORLA = tw(5, "barbero».") - .10; T_BALA3 = tw(5, "¿me") + .05   # la bala que le vuela la borla al alto · otra que pasa silbando
T_VUELO = T0[6] - .12; T_MOL = T_VUELO + 1.15
T_G = [T_MOL + .25, T_MOL + 1.15, T_MOL + 2.15]           # veces que se asoma
T_NUCA = tw(7, "nuca.") - .30; T_ERR = tw(8, "error.") - .10
T_COCHE = T0[9] - .06; T_ZR = tw(10, "ves") - .15; T_VUELTA = T0[11] - .10
T_CAN = tw(0, "apuntando") + .02; T_CAN2 = tw(0, "y") - .28      # la cámara recorre el cañón hasta el molino · y vuelve
T_DESV = tw(2, "reír,") + .12                          # desvía una bala con la navaja, sin mirar
T_GATI = T_V4 + 1.05                                   # hasta aquí, primer plano del nudo en el gatillo
T_B0 = 1.28                                            # una bala revienta los frascos del estante
FY, FZ, FS, FR = 1.47, -.70, 1.26, .14
ZR = .10                                               # el fusil que lleva atado, de pie

# ================= escenario por momento =================
SILLA0 = [1.75, 0, .05]
def silla(t):
    if t < T_SILLA - .30: return SILLA0
    u = lin(T_SILLA - .30, T_SILLA + .02, t); return mix(SILLA0, [0, 0, 0], u * u * (3 - 2 * u))
def espejo_p(t):   # el espejo entra patinando y luego se mueve de milímetro en milímetro
    u = eo(lin(T_ESPEJO - .35, T_ESPEJO + .35, t), 3); return mix([-2.7, 0, 2.2], [-.85, 0, 1.25], u)
def sentado(t): return t >= T_CAE
def extra_e1(t, x=-.86, z=-1.42, oculto=0):
    g = .06 * abs(math.sin(t * 5.2)); d = PH("e1", [x, -.25 + g * .4 - oculto, z], "k_contento", F(-10 + 14 * math.sin(t * 3), 380), F(40, -380 - 22 * math.sin(t * 5.2), prop="palo", ps=1, front=1), palo=-90 + 5 * math.sin(t * 4), look=[8 * math.sin(t * 1.3), 0], head=[3 * N(t, 11), 0, 5 * math.sin(t * 2.6)], sincasco=1, noCast=True); return d
def extra_e2(t, x=.86, z=-1.40):
    s = math.sin(t * 2.2); return PH("e2", [x, -.22, z], "k_chulo", F(20, 300 + 20 * s), F(-60, -10 - 60 * max(0, s), prop="taza", ps=.8, front=1), look=[-8 * math.sin(t * .9), 0], head=[0, 8 * s, 4 * math.sin(t * 1.9)], noCast=True)

# ---- barbero (frases 1–6) ----
def barbero(t, p):
    face = "k_chulo"; look = [0, 0]; hd = [3 * N(t * .9, 1), 3 * math.sin(t * 2.3), 2 * N(t, 4)]; lean = 1.5 * N(t * .7, 2); sq = 0; foot = [0, 0, .12]; k = {}
    L = F(20, 300 + 12 * math.sin(t * 2.5)); R = F(20, 300 - 12 * math.sin(t * 2.5))
    esp = None
    if t < T_CAN2 + .05:   # de espaldas: pasa la soga, tira con los dos brazos… y tirón final
        g = max(math.exp(-((t - a) / (.10 if t < a else .17)) ** 2) for a in T_TIRON); fin = math.exp(-((t - T_NUDO0) / (.12 if t < T_NUDO0 else .30)) ** 2); a = t * 9
        L = R = F(-120, -430); face = "k_esfuerzo"; sq = .03 * g + .06 * fin; lean = 0; hd = [0, 10 * g + 9 * math.sin((t - 1.0) * 17) * (1.0 < t < T_NUDO0 - .1), 5 * math.sin(t * 6) * (1 - g)]   # los brazos los pinta atar()
    elif t < T_LANZA + .1:   # de frente: espuma en un visto y no visto… y ¡chas!, la navaja
        u = lin(T_ESP0, T_ESP1, t); a = t * 17; go = 1 - ss(T_ESP1 - .05, T_ESP1 + .2, t); esp = dict(a=205, b=round(205 + 775 * u)); nv = ss(T_NAVA - .10, T_NAVA + .12, t); m = golpe(t, T_NAVA + .1, 6, 20)
        R = F(-40 - 330 * (1 - u) * go + 80 * math.cos(a) * go + 90 * (1 - go), -250 + 70 * math.sin(a) * go + 260 * (1 - go), prop="brocha", ps=.95, front=1); k["bro"] = -120 + 14 * math.sin(a); face = "k_contento"; hd = [6 * math.cos(a) * go, 4 * math.sin(a) * go, 5 * math.sin(a * .5) * go]
        r = max(0, t - T_NAVA - .30); w = .5 - .5 * math.cos(r * 5.2)   # pasadas de navaja por la mejilla
        L = F(120, 60 + 14 * math.sin(t * 4)) if nv <= 0 else NAV(120 + 170 * nv - 175 * w * (r > 0) + 30 * m, 60 - 420 * nv + 250 * w * (r > 0))
        if nv > 0: L["ps"] = 1.25; k["nav"] = 90
        if nv > .5: face = "k_chulo"; hd = [-5 + 10 * w, -3, -7 + 12 * w]
        if t > T_PIF: g = golpe(t, T_PIF, 6, 20); hd[2] += 6 * g; look = [-14, 0]
    elif t < T_SILLA - .02:
        esp = dict(a=205, b=980); L = NAV(120, -60 + 12 * math.sin(t * 3)); R = F(130, 90 - 12 * math.sin(t * 3))
        if t < T_PLAF: r = t - T_NAVA - .30; w = .5 - .5 * math.cos(r * 5.2); k["nav"] = 90; L = NAV(290 - 175 * w, -360 + 250 * w); L["ps"] = 1.25; R = F(50, 70, prop="brocha", ps=.95, front=1); k["bro"] = -120
        if t >= T_PLAF:   # toalla en la cara; se la quita con un dedo
            g = golpe(t, T_PLAF, 6, 19); hd = [-8 * math.exp(-(t - T_PLAF) * 5), -16 * math.exp(-(t - T_PLAF) * 5), 12 * g]; lean = -6 * g; sq = .05 * math.exp(-(t - T_PLAF) * 7); q = lin(T_DEDO + .28, T_DEDO + .72, t); k["toa"] = round(q, 3); k["tow"] = round(math.sin(t * 9) * (.4 + math.exp(-(t - T_PLAF) * 3)), 2)
            if t > T_DEDO - .1: u = ss(T_DEDO - .1, T_DEDO + .25, t); R = F(130 - 190 * u + 200 * q, 90 - 330 * u + 560 * q, front=1)
            if q >= 1: k.pop("toa"); R = F(150, 60 + 10 * math.sin(t * 3))
        if t > T_BOCA - .1: u = ss(T_BOCA - .1, T_BOCA + .3, t); L = NAV(120 + 60 * u, -60 - 260 * u + 14 * math.sin(t * 5)); k["talk"] = habla(t, T_BOCA, ult(2)); hd = add(hd, [-6 * u, 0, -6 * u + 3 * math.sin(t * 4)])
        if t > T_DESV - .16:
            q = ss(T_DESV - .16, T_DESV - .02, t); w = math.exp(-max(0, t - T_DESV) * 4); L = NAV(180 + 90 * q * w, -320 - 210 * q * w); hd = add(hd, [5 * q * w, 0, 8 * q * w]); lean = 5 * q * w
        if t > T0[3] - .1: k.pop("talk", 0); L = NAV(180, -320)
    else:   # sentado
        foot = [0, .24, .12]; esp = dict(a=205, b=980); k["legIK"] = SEN; k["zBias"] = .3; k["rampa"] = .03
        x = t - T_CAE; L = NAV(150, -40 + 10 * math.sin(t * 3)); R = F(170, 60 + 12 * math.sin(t * 2))
        if x < 0: u = lin(T_SILLA - .02, T_CAE, t); foot = [0, .02 + .62 * math.sin(pi * .62 * u), .12]; face = "k_sorpresa"; L = NAV(330, -260); R = F(330, -260); hd = [0, -14, 0]; k["legIK"] = dict(hip=[0, 0], L=[-120, -160], R=[120, -160], kneeOut=.5)
        elif x < .7: g = golpe(t, T_CAE, 5, 18); foot[1] = .24 + max(0, .10 * math.exp(-x * 6) * abs(math.sin(x * 14))); sq = .10 * math.exp(-x * 8); hd = [0, 18 * g, 6 * g]; L = NAV(150 + 160 * math.exp(-x * 5), -40 - 160 * math.exp(-x * 5)); R = F(170 + 160 * math.exp(-x * 5), 60 - 220 * math.exp(-x * 5)); face = "k_contento"
        if t > T_ESPEJO - .2 and t < T_V4: L = NAV(180 + 10 * math.sin(t * 4), -120); u = ss(T_ESPEJO - .1, T_ESPEJO + .2, t); m = sum(golpe(t, q, 14, 30) for q in T_MM); R = F(170, 60); hd = [-10 * u, 0, -5 * u - 7 * m]
        if t >= T_V4:
            if t < T_NUDO2 + .15:   # se enrolla la cuerda en la muñeca y prueba: ¡tac!
                e = lin(T_GATI + .05, T_NUDO2 - .22, t); a = e * 6 * pi; m = 95 * math.sin(pi * min(1, e * 1.1)); g = math.exp(-((t - T_NUDO2) / .10) ** 2); R = F(60 + m * math.cos(a) + 150 * g, 10 + m * math.sin(a) + 20 * g, front=1, hs=1.15); L = F(250, 60); face = "k_esfuerzo" if g > .25 else "k_contento"; hd = [6 * math.cos(a) * (e < 1), 10, 5 + 7 * g]; lean = 5 * g; look = [10, 8]; sq = .03 * g
            else:
                R = F(120, 90 + 8 * math.sin(t * 3)); L = NAV(60, -300); n = sum(t > q for q in RAS)
                if n:
                    q0 = RAS[n - 1]; u = lin(q0, q0 + .30, t); v = u * u * (3 - 2 * u); xa = 205 + 118 * (n - 1); esp["a"] = round(xa + 118 * v); w = ss(q0 + .34, q0 + .55, t)
                    L = NAV(150 - 66 * (n - 1) - 40 * v + 210 * w * (n < 3) + 230 * w * (n == 3), -330 + 250 * v - 40 * w); hd = [-7 + 14 * v, -4, -10 + 16 * v]; face = "k_chulo"
                if n == 3 and u >= 1: esp["a"] = 560; face = "k_contento" if t < T_BU + .6 else "k_chulo"
        if t >= T_BU: L = NAV(200, -130 + 12 * math.sin(t * 3)); hd = [4 * N(t, 1), 2, 3 * math.sin(t * 2.4)]
        if t >= T_OYE: look = [-12, 0]
        if t > T_CORTA - .28:   # ¡zas! sin mirar
            u = ss(T_CORTA - .28, T_CORTA - .06, t); v = eo((t - T_CORTA + .04) / .12, 3) if t > T_CORTA - .04 else 0; L = NAV(200 - 60 * u + 330 * v, -130 + 90 * u - 520 * v); hd = [0, 0, 6 * u - 12 * v]; face = "k_contento" if t > T_CORTA else "k_chulo"
    d = PH("bb", foot, face, L, R, look=look, head=[round(v, 2) for v in hd], lean=round(lean, 2), squash=round(sq, 3), **k)
    d.setdefault("zBias", .25)
    if T_CAE + .5 < t < T_HOMBRO: d["zBias"] = 1.1
    if esp and esp["b"] - esp["a"] > 60: d["esp"] = esp
    th = math.atan2(p[0], p[2] - .12)
    if abs(th) > pi / 2:
        if t < T_CAN2 + .05: d.update(zBias=-.15, sinbrazos=1)
        d.update(nu=dict(c=-1, s=1), nuca=1, look=[0, 0]); e = d.get("esp")
        d.pop("toa", 0)
        if t > RAS[2]: d["esp"] = dict(a=205, b=560)
    if T_CAN2 < t < T_HOMBRO: d["laz"] = 1      # la soga sigue puesta, vista por delante
    if t % 2.9 < .1: d["blink"] = 1
    return d
def fusil(t):   # atado a la espalda (de pie, algo más grande); da un respingo con cada tirón
    g = sum(golpe(t, a, 7, 24) for a in T_TIRON) + .5 * golpe(t, T_PLAF, 7, 20); u = ss(T_SILLA, T_CAE, t)
    if t < T_CAN2 + .05: return dict(k="fusil3", p=r3([.21, FY + .03 * g, -.50]), r=[round(FR + .05 * g, 3), 0, round(.10 * g, 3)], s=FS)
    s = 1.42 - .42 * u
    return dict(k="fusil3", p=r3(mix([.16, 1.42 + .03 * g, -1.16], [.1, 1.5, -.55], u)), r=[round(.05 * g + .10 * (1 - u), 3), round(-.10 * (1 - u), 3), 0], s=round(s, 3))
def lado(p, dx, y, dz=0, c=(0, .12)):   # punto pegado al dibujo del barbero (dx a la derecha de la pantalla)
    f = nor([c[0] - p[0], 0, c[1] - p[2]]); return r3([c[0] - f[2] * dx - f[0] * dz, y, c[1] + f[0] * dx - f[2] * dz])
KN = [590, 905]                                          # sitio del nudo en el dibujo (unidades del personaje)
T_E1, T_E2 = .50, .74                                     # salen las dos orejas de la lazada
def atar(t):   # 1) pasa la soga alrededor del cuerpo y del fusil 2) hace una lazada enorme 3) tira de las dos orejas y ¡zas!
    kx, ky = KN; w = 62; ap = ss(T_NUDO0 - .10, T_NUDO0 + .02, t); g = golpe(t, T_NUDO0, 6, 22); L = []; hs = []
    def band(y, sg, u=1, x0=394, x1=786): xs = [x0 + (x1 - x0) * u * k / 4 for k in range(5)]; return [[round(x, 1), round(ky + y * (1 - .35 * ap * math.exp(-((x - kx) / 120) ** 2)) + sg * (1 - ((x - kx) / 196) ** 2), 1)] for x in xs]
    L.append(dict(p=band(-62, 34 * (1 - ap)), w=w))
    u = 1 - (1 - lin(.02, .40, t)) ** 2; mano = lambda sd, p, r=52: hs.append(dict(s=[590 + 190 * sd, 650], c=[round((590 + 200 * sd + p[0]) / 2 + 150 * sd, 1), round((650 + p[1]) / 2 + 60, 1)], p=[round(p[0], 1), round(p[1], 1)], r=r))
    if t < T_E1:   # la mano derecha lleva el cabo de lado a lado, por encima del fusil
        x = 1090 - 930 * u; y = ky + 40 - 190 * math.sin(pi * u) * .5 + 20 * u; tz = math.sin(t * 40) * 6
        L.append(dict(p=[[400, ky - 60], [250, ky - 40 + tz], [120, ky - 120 + tz]], w=w)); mano(-1, [120, ky - 120 + tz])
        L.append(dict(p=[[786, ky + 62], [(786 + x) / 2, (ky + 62 + y) / 2 + 40], [x, y]], w=w)); s = 60 * math.sin(t * 16); L.append(dict(p=[[x, y], [x + 50, y + 110], [x + 20 + s, y + 220]], w=w, f=1)); mano(1, [x, y])
    else:
        L.append(dict(p=band(62, 34 * (1 - ap)), w=w))
        for sd in (-1, 1):   # cabos sueltos que cuelgan
            z = 36 * math.sin(t * 11 + sd) + 120 * g * sd; L.append(dict(p=[[kx, ky], [kx + 70 * sd, ky + 120], [kx + 95 * sd + z, ky + 250], [kx + 120 * sd + 1.3 * z, ky + 370]], w=w, f=1))
        for sd, a in ((-1, T_E1), (1, T_E2)):
            e = eo((t - a) / .26, 3) if t > a else 0; tir = .5 + .5 * math.sin((t - 1.0) * 17); te = 60 * tir * (1.0 < t < T_NUDO0 - .1); q = math.exp(-max(0, t - T_NUDO0 - .06) * 7) if t > T_NUDO0 else ap
            R = 60 + 300 * e + te + 130 * q - 30 * (t > T_NUDO0 + .06) * (1 - q); h = R * (1 - .55 * q); d = 26 * g
            if e > 0: L.append(dict(p=[[round(kx + sd * a1 * R, 1), round(ky + b1 * h + d * a1, 1)] for a1, b1 in ((0, 0), (.42, -.50), (.86, -.52), (1.0, -.16), (.80, .16), (.38, .14), (0, 0))], w=w))
            su = ss(T_NUDO0 + .12, T_NUDO0 + .34, t); P = [kx + sd * R, ky - .16 * h] if e > 0 else [kx + sd * 60, ky - 20]; mano(sd, mix(P + [0], [kx + sd * 420, ky - 330 + 20 * math.sin(t * 14), 0], su)[:2] if t > T_NUDO0 else mix([120 if sd < 0 else 160, ky - 120 if sd < 0 else ky + 60, 0], P + [0], ss(T_E1 - .02, T_E1 + .14, t))[:2], 56)
        n = 1 + .5 * (1 - ap) + .25 * abs(g); L.append(dict(p=[[kx - 34 * n, ky - 40 * n], [kx, ky + 2], [kx + 30 * n, ky + 40 * n]], w=round(w * 1.25, 1))); L.append(dict(p=[[kx + 30 * n, ky - 42 * n], [kx, ky], [kx - 32 * n, ky + 42 * n]], w=round(w * 1.25, 1)))
    for c in L: c["p"] = [[round(v, 1) for v in q] for q in c["p"]]
    return dict(t="atar", L=L, H=hs)

# ---- sargento (frases 1–3) ----
def sargento(t):
    if t < T_CAN2: return PH("sj", [-2.03, -.50 + .12 * abs(math.sin(t * 5)), .36], "k_sorpresa", F(260 + 40 * math.sin(t * 11), -260), F(260, -260 + 40 * math.sin(t * 11)), look=[-10, 0], head=[4 * math.sin(t * 5), 8 * math.sin(t * 9), 4 * math.sin(t * 4)])
    a, b = T0[1] - .45, T_LANZA - .30; u = ss(a, b, t); P0, P1 = [-2.6, 0, -.30], [-1.16, 0, .22]; foot = mix(P0, P1, u); mv = 0 < u < 1; d = PH("sj", foot, "k_rabia", F(230, 130), F(230, 130), look=[14, 0], head=[4 * N(t, 5), 5 * math.sin(t * 2.4), 3 * N(t * .8, 7)], lean=2)
    if mv: lg, ps = anda(u * 1.7, 1, .8, 1.92); d["legIK"] = lg; d["pose"] = ps
    if t > T_LANZA - .55:
        q = ss(T_LANZA - .55, T_LANZA - .08, t); w = eo((t - T_LANZA) / .14, 3) if t > T_LANZA else 0; d["pose"] = dict(L=F(230, 130), R=F(230 + 420 * w - 420 * q, 60 - 640 * q + 480 * w, front=1)); d["lean"] = round(-14 * q + 30 * w * math.exp(-max(0, t - T_LANZA) * 3), 2); d["head"] = [0, 0, -8 * q + 12 * w]
    if t < T_LANZA: q = ss(T_LANZA - .55, T_LANZA - .08, t); d["pose"]["R"].update(prop="toalla", ps=1.15, front=1); d["tor"] = round(t * 2.2, 3); d["tor2"] = round(12 * math.sin(t * 8) + (40 * math.sin(t * 16)) * q, 1)   # la trae en la mano, coge vuelo
    if t >= T_GRITA - .05:
        s = math.sin(t * 13); d["pose"] = dict(L=F(260 + 20 * s, -170 + 70 * s), R=F(200 + 60 * s, -60 - 90 * s, front=1)); d["talk"] = habla(t, T_GRITA, ult(1)); d["head"] = [8 * s, 8 * math.sin(t * 9), 5 * math.sin(t * 7)]; d["lean"] = round(5 + 3 * s, 2); d["squash"] = round(.03 * abs(s), 3)
    if 0 <= t - T_CAZ < .5: g = math.exp(-(t - T_CAZ) * 6); d["head"] = [-14 * g, -16 * g, -14 * g]; d["face"] = "k_sorpresa" if t - T_CAZ < .35 else d["face"]
    if t >= T_TU: d["pose"] = dict(L=F(230, 110), R=F(330 + 26 * math.sin(t * 15), 20 + 16 * math.sin(t * 13), front=1))
    if T_DESV < t < T_SILLA - .3: d["face"] = "k_sorpresa"
    if t > ult(1) + .05: d["pose"] = dict(L=F(230, 130 + 8 * math.sin(t * 9)), R=F(230, 130 - 8 * math.sin(t * 9))); d["squash"] = round(.02 * math.sin(t * 20), 3); d.pop("talk", 0)
    if t > T_SILLA - .25: d.update(face="k_sorpresa", look=[16, 8]); d["foot"] = r3(mix(P1, [-1.20, 0, -.70], ss(T_SILLA, T_ESPEJO - .5, t))); d["pose"] = dict(L=F(300, -300), R=F(300, -300)) if t < T_CAE + .7 else dict(L=F(230, 130), R=F(230, 130))
    return d

# ---- francotirador ----
def fr(t, up, x=0, face="k_chulo", look=(0, 6), head=(-10, 10, 6), g=0, armado=1):
    d = dict(who="fr", id="fr", foot=[round(-.12 + x, 3), round(MY + 3.02 - 1.0 * (1 - up), 3), -43.75], corte=MY + 3.80, face=face, look=list(look), noCast=True, zBias=.4, head=[round(v, 2) for v in head], pose=dict(L=F(150, 60), R=F(150, 60)))
    if armado: d["arma"] = V.arma(1 + (t * .9) % 1.5); 
    return d
def molino_chars(t):
    if t < T_G[0]: up = ss(T_MOL - .5, T_MOL - .2, t) * (1 - ss(T_MOL + .0, T_MOL + .12, t)); return [fr(t, up, 0, "k_sorpresa" if t > T_MOL - .12 else "k_chulo")]
    if t < T_G[1]: up = ss(T_G[0], T_G[0] + .22, t) * (1 - ss(T_G[1] - .20, T_G[1] - .06, t)); return [fr(t, up * .93, .62, "k_chulo" if t < T_G[1] - .24 else "k_sorpresa", (18 * math.sin((t - T_G[0]) * 9), 0), (12 * math.sin((t - T_G[0]) * 9), 0, 0), armado=0)]
    if t < T_G[2]: up = ss(T_G[1] + .08, T_G[1] + .30, t) * (1 - ss(T_G[2] - .20, T_G[2] - .06, t)); return [fr(t, up * .93, -.62, "k_chulo" if t < T_G[2] - .24 else "k_sorpresa", (18 * math.sin((t - T_G[1]) * 9 + 2), 0), (12 * math.sin((t - T_G[1]) * 9), 0, 0), armado=0)]
    up = ss(T_G[2] + .10, T_G[2] + .45, t); s = ss(T_G[2] + .45, T_G[2] + .8, t); return [fr(t, up, 0, "k_chulo", (0, 6), (-10, 12 * s + 3 * math.sin(t * 3), 6))]

# ================= cámara =================
def cam_a(t):   # frases 1–3 y el sillón
    o = lambda az, r, y, lx, ly, lz, f: orb(az, r, y) + [lx, ly, lz, f]
    A = tw(0, "atrás…")
    if t < T_CAN: v = keys([(-.4, o(AZ, 3.2, 1.60, .0, 1.32, -.14, 50)), (.45, o(AZ - 1, 2.85, 1.58, .03, 1.34, -.06, 49)), (1.15, o(AZ - 3, 2.6, 1.56, .04, 1.37, .0, 49)), (T_NUDO0 - .10, o(AZ - 4, 2.45, 1.54, .05, 1.38, .02, 49)), (T_NUDO0 + .14, o(AZ - 5, 2.25, 1.53, .06, 1.38, .04, 49)), (T_CAN + .1, o(AZ - 2, 3.0, 1.60, .0, 1.34, -.20, 49))], t); return v[:3], v[3:6], v[6]
    K = [(T_CAN, [.80, 1.75, .10, .16, 1.42, -1.6, 56]), (T_CAN + .42, [.80, 1.98, .42, .24, 1.62, -1.6, 52]), (T_CAN2 - .55, [.66, 1.98, -.05, .34, 1.92, -3.2, 44]), (T_CAN2 - .1, [.60, 2.02, -.20, .42, 2.14, -4.6, 38]), (T_CAN2 + .25, o(31, 2.65, 1.66, .04, 1.34, -.10, 49)), (T_ESP1, o(28, 2.5, 1.62, .0, 1.38, .0, 48)), (T_NAVA + .3, o(26, 2.45, 1.60, -.10, 1.40, .0, 47)), (T_D1 - .05, o(22, 2.8, 1.62, -.16, 1.36, .0, 48)), (T_PIF + .5, o(19, 2.9, 1.6, -.18, 1.34, .1, 48)),
         (T0[1] + .15, o(8, 3.9, 1.66, -.56, 1.44, .1, 50)), (T_LANZA - .1, o(4, 3.9, 1.62, -.68, 1.58, .1, 50)), (T_PLAF - .06, o(6, 2.9, 1.60, -.22, 1.44, .1, 48)), (T_PLAF + .12, o(8, 2.25, 1.58, -.04, 1.46, .1, 47)), (T_GRITA - .12, o(8, 2.35, 1.58, -.06, 1.45, .1, 47)), (T_GRITA + .2, o(-4, 3.65, 1.64, -.50, 1.42, .1, 49)), (T_TU, o(-7, 3.6, 1.62, -.50, 1.44, .1, 49)), (ult(1), o(0, 3.4, 1.60, -.48, 1.42, .1, 49)), (T_DEDO + .5, o(-2, 2.35, 1.58, -.04, 1.34, .1, 46)), (T_BOCA + .5, o(5, 2.45, 1.60, -.14, 1.42, .1, 45)), (T_DESV, o(4, 2.75, 1.60, -.24, 1.46, .1, 47)), (ult(2), o(7, 2.95, 1.60, -.16, 1.42, .1, 47)),
         (T_SILLA, o(9, 3.3, 1.62, .10, 1.22, .0, 48)), (T_CAE + .5, o(4, 3.35, 1.72, .0, 1.32, .0, 48)), (tw(3, "Se") + .1, o(2, 3.3, 1.8, .0, 1.40, -.1, 49)), (tw(3, "enemigo…") - .15, [.55, 2.85, 2.55, .12, 1.95, -3, 57]), (T_ESPEJO, [.42, 2.80, 2.15, .08, 2.12, -3.4, 52]), (T_ESPEJO + .5, [.40, 2.80, 2.1, .08, 2.12, -3.4, 52])]
    v = keys(K, t); return v[:3], v[3:6], v[6]
T_HOMBRO = T_ESPEJO + .12                                          # pasamos por encima del hombro a ver el espejo
def cam_b(t):   # por encima de su hombro, hacia el espejo (acaba donde empieza el clip)
    k = ss(T_HOMBRO, T_V4, t); return mix([-.50, 2.10, -1.75], [-.70, 1.92, -.55], k), mix([-.66, 1.74, 1.25], [-.82, 1.80, 1.25], k), 52 - 10 * k
def cam_c(t):   # frases 5 y 6, delante
    if t < T_GATI: k = lin(T_V4, T_GATI, t); return [-.60 + .05 * k, 1.42 - .03 * k, -.52 + .07 * k], [.1, 1.350, -.27], 27 - 3.5 * k
    o = lambda az, r, y, lx, ly, lz, f: orb(az, r, y) + [lx, ly, lz, f]
    K = [(T_GATI - .1, o(-26, 2.5, 1.36, .12, 1.26, .1, 48)), (T_NUDO, o(-16, 2.05, 1.40, .16, 1.32, .15, 46)), (T_NUDO2 + .1, o(-10, 2.35, 1.46, .10, 1.36, .1, 47)), (RAS[0] + .1, o(-3, 2.45, 1.60, -.14, 1.46, .1, 45)), (RAS[2] + .3, o(5, 2.35, 1.62, -.12, 1.48, .1, 45)), (T_BU + .35, o(3, 3.35, 1.66, -.06, 1.42, -.1, 50)), (T_BORLA - .15, o(5, 3.5, 1.70, .36, 1.66, -.1, 51)), (T_BORLA + .42, o(4, 3.45, 1.70, .38, 1.68, -.1, 51)), (T_OYE + .35, o(-7, 2.60, 1.66, -.50, 1.66, -.1, 47)), (T_CORTA - .25, o(-9, 2.75, 1.64, -.50, 1.68, -.1, 48)), (T_VUELO + .1, o(-3, 3.4, 1.70, -.36, 1.62, -.1, 50))]
    v = keys(K, t); return v[:3], v[3:6], v[6]
def cam_d(t):   # vuela por el campo hasta el molino; allí se hace la distraída
    if t < T_MOL:
        u = lin(T_VUELO, T_MOL, t); K = [(0, [.3, 2.7, 2.2, 0, 2.4, -6, 54]), (.25, [.9, 2.9, -4, .3, 3.2, -20, 62]), (.62, [2.2, 6.5, -20, .3, MY + 3, -43, 62]), (1, [1.0, MY + 4.75, -38.6, .0, MY + 4.45, -43.6, 44])]
        v = keys(K, u * u * (3 - 2 * u)); return v[:3], v[3:6], v[6]
    P = [([1.0, MY + 4.75, -38.6], [.0, MY + 4.45, -43.6]), ([.9, MY + 4.7, -38.5], [3.3, MY + 5.6, -43.6]), ([.7, MY + 4.7, -38.5], [.55, MY + 4.45, -43.6]), ([.5, MY + 4.7, -38.5], [-3.6, MY + 5.4, -43.6]), ([.4, MY + 4.7, -38.5], [-.55, MY + 4.45, -43.6]), ([.35, MY + 4.65, -39.2], [-.05, MY + 4.62, -43.6])]
    E = [T_MOL + .12, T_MOL + .22, T_G[0] + .30, T_G[1] - .30, T_G[1] - .12]
    # la cámara se va a un lado (él asoma por el rabillo del plano) y vuelve de un latigazo
    K = [(T_MOL, P[0][0] + P[0][1] + [44]), (T_MOL + .20, P[0][0] + P[0][1] + [43]), (T_G[0] + .12, P[1][0] + [1.0, MY + 4.75, -43.6, 48]), (T_G[1] - .36, P[1][0] + [1.08, MY + 4.7, -43.6, 47]), (T_G[1] - .14, P[2][0] + P[2][1] + [40]), (T_G[1] + .06, P[2][0] + P[2][1] + [40]), (T_G[1] + .30, P[3][0] + [-1.05, MY + 4.75, -43.6, 48]), (T_G[2] - .36, P[3][0] + [-1.12, MY + 4.7, -43.6, 47]), (T_G[2] - .14, P[4][0] + P[4][1] + [40]), (T_G[2] + .15, P[4][0] + P[4][1] + [41]), (T_G[2] + .55, P[5][0] + P[5][1] + [41]), (T_NUCA - .30, [.10, MY + 4.62, -40.2, -.02, MY + 4.62, -43.6, 40]), (T_NUCA, [-.16, MY + 4.66, -41.7, -.12, MY + 4.66, -43.6, 26])]
    v = keys(K, t); return v[:3], v[3:6], v[6]
AZ = float(__import__("os").environ.get("AZ", 139))
OJO = [-.12, MY + 4.62, -42.9]
def cam_e(t):   # por la mira: la nuca bien centrada… y el brillo del espejito
    x = t - T_NUCA; q = ss(T_ERR - .30, T_ERR + .10, t); s = 1 - .5 * ss(.6, 2.4, x)
    l = [.02 + .10 * s * math.sin(t * 1.9) + .22 * math.exp(-x * 5), 1.62 + .07 * s * math.sin(t * 2.7) + .20 * math.exp(-x * 4), .12]; l = mix(l, [-.62, 1.74, 1.0], q)
    return OJO, l, 3.55 - .6 * ss(.3, 2.6, x) - 1.0 * q
X0 = 600; VC = 17
def cam_f(t):   # el coche
    K = [(T_COCHE, [X0 + .10, 1.46, 1.35, X0 - .04, 1.30, -1.0, 56]), (T0[10], [X0 + .05, 1.42, .95, X0 - .02, 1.30, -1.0, 54]), (T_ZR, [X0 + .02, 1.42, .75, X0, 1.38, -1.0, 52]), (T_ZR + .55, [X0, 1.47, .42, X0, 1.50, -.44, 44]), (T_VUELTA - .28, [X0, 1.49, .28, X0, 1.50, -.44, 38]), (T_VUELTA, [X0, 1.50, -.12, X0, 1.50, -.44, 34])]
    v = keys(K, t); return add(v[:3], [0, .006 * math.sin(t * 23), 0]), v[3:6], v[6]
def cam_g(t):   # salimos del espejito y acabamos justo en el primer fotograma del clip
    c0, c1, c2 = V.camara(t - C0); u = ss(T_VUELTA, C0, t); w = 1 - u
    return mix([-.80, 1.815, .72], c0, u ** 1.0), mix([-.85, 1.80, 1.25], c1, u), 38 + (c2 - 38) * u

# ================= espejo =================
def vista_espejo(t, kd, fov, chars, hd=None):
    cx = .66; mp = [cx, .6, 6.3]; hd0 = hd or [.27, .6 + 6.2 * math.tan(math.radians(11.3)), .1]; u0, u1 = nor(sub(hd0, mp)), nor(sub([0, MY + 4.75, -43.3], mp)); d = nor(add(u0, sub(u1, u0), kd))
    return dict(p=mp, l=r3(add(mp, d, 20)), fov=round(fov, 3), t=round(t, 3), hide=["gatillo", "fachada", "cartel_txt", "vigas", "poste", "espejo", "frascoG"], chars=chars, fx=[])
def pon_espejo(bg, c, t, p, ang=0):
    y = YM + ang; nrm = [math.sin(y), 0, math.cos(y)]; rg = [math.cos(y) * .315, 0, -math.sin(y) * .315]; v = sub(c, p)
    if rg[0] * v[2] - rg[2] * v[0] > 0: rg = [-a for a in rg]
    bg.append(dict(t="espejo", c=r3(add(c, nrm, .035)), r=rg, u=[0, .315, 0], br=round(.25 * math.sin(t * 1.2), 3)))
def bala_fx(fx, bg, t, t0, a, b, d=.16, w=18):   # bala que cruza la escena con su estela
    x = (t - t0) / d
    if 0 <= x < 1.9:
        u, v = min(1, x), max(0, min(1, x - .75)); q = lambda k: r3(mix(a, b, k)); fx.append(dict(t="rastro", pts=[q(v + (u - v) * j / 9) for j in range(10)], w=w, a=round(1 - max(0, x - 1) / .9, 2)))
def polvareda(p, x, n=12, r=.10, seed=0): return [[round(p[0] + (H(j, seed) - .5) * 1.2 * x + .1 * (H(j, seed + 1) - .5), 3), round(max(.02, p[1] + (1.3 * H(j, seed + 2)) * x - 1.0 * x * x), 3), round(p[2] + .25 * H(j, seed + 3), 3), round(r * (.5 + H(j, seed + 4)) * min(1, x * 9) * max(0, 1 - x / .8), 3)] for j in range(n)]

# ================= fotograma =================
def frame(i):
    t = i / FPS; n2 = i // 2
    if C0 - 1e-6 <= t < C1 - 1e-6:
        s = V.frame(round(warp(t - C0) * FPS, 4)); return s
    if t >= C1 - 1e-6: return final(i, t)
    fx, bg, o3 = [], [], []; s = dict(t=round(t, 3)); hide = ["gatillo", "frascoG"]; rot = {"aspas": [0, 0, round(-.60 + .02 * t, 4)]}; pos = {}
    if t < T_VUELO:
        delante = t < T_HOMBRO or t >= T_V4; p, l, f = (cam_a(t) if t < T_HOMBRO else cam_b(t) if t < T_V4 else cam_c(t)); p = sway(p, t, .8)
        ch = [barbero(t, p)]; seat = t >= T_CAE
        if not seat: pos["fusilE"] = [0, -50, 0]; o3.append(fusil(t))
        sp = silla(t); pos["sillon"] = r3(sp); pos["sillon_base"] = r3(sp)
        if t < T_SILLA: rot["sillon"] = [0, round(-.5 * (1 - lin(T_SILLA - .3, T_SILLA, t)), 3), 0]
        elif seat: g = golpe(t, T_CAE, 5, 17); rot["sillon"] = [round(.07 * g, 4), 0, 0]; rot["fusilE"] = [round(.07 * g, 4), 0, 0]
        ep = espejo_p(t); pos["espejo"] = r3(ep)
        if t < T_ESPEJO - .35 or t >= T_V4: hide.append("espejo")
        if t < T_HOMBRO and t > T0[1] - .45: ch.append(sargento(t))
        if T_SILLA < t < T_HOMBRO: hide.append("vigas")   # la grúa pasa por debajo: que no tape el molino
        if delante:
            cas = t < T_CAZ - .02
            if T_SILLA - .1 < t < T_V4: ch += [extra_e2(t, .86 + 1.6 * (1 - ss(T_SILLA, T_SILLA + .5, t)))]
        # --- frase 1 ---
        if t < T0[1]:
            if t < T_PIF: hide.remove("frascoG"); pos["frascoG"] = [-.62, .86, .42]
            hide = [h for h in hide]
            pos["frascoG"] = [-.62, .86, .42]
            if t < T_CAN:
                bala_fx(fx, bg, t, -.05, [-.4, MY + 4.4, -43], [-.9, 1.75, 2.4], .15, 20)
            if t < T_CAN:
                fx.append(atar(t)); hide += ["vigas", "parapeto"]
                for a in T_TIRON:
                    x = t - a; ff = a == T_NUDO0
                    if 0 <= x < .35: fx.append(dict(t="masa", b=[[round(q, 3) if h else round(q, 3) for h, q in enumerate(lado(p, (H(j, 210) - .5) * (.5 + 1.8 * x), 1.10 + (H(j, 211) - .3) * 1.4 * x, .12) + [.026 * (1 - x / .35)])] for j in range(14)], col="#e8d6a8", som="#c8b080", ink=.5, ic="#7a6240", a=.9)); fx.append(dict(t="sacude", dx=round((30 if ff else 14) * math.exp(-x * 9) * math.sin(i * 2.6), 1), dy=round((22 if ff else 9) * math.exp(-x * 9) * math.sin(i * 3.7), 1)))
                    if ff and 0 <= x < .30: c = lado(p, 0, 1.28, .1); fx += [dict(t="aro", p=c, r=round(.15 + 2.6 * x, 2), w=round(20 * (1 - x / .30), 1), a=round(1 - x / .30, 2)), dict(t="conc", p=c, r0=560, sd=n2, a=round(.95 - 3 * x, 2)), dict(t="flare", p=c, r=round(105 * (1 - x / .30), 1), l=8)]
            for a, dd in ((T_CAN, 620), (T_CAN2 + .06, -700)):
                if abs(t - a) < .13: fx.append(dict(t="barrido", dx=round(dd * (1 - abs(t - a) / .13))))
            if T_CAN + .5 < t < T_CAN2: k = ss(T_CAN + .5, T_CAN2 - .1, t); fx += [dict(t="flare", p=V.LENTE, r=round(20 + 70 * k, 1), rot=round(t, 2), l=7), dict(t="conc", p=V.LENTE, r0=620, sd=n2, a=round(.7 * k, 2)), dict(t="latido", a=round(.35 * max(0, math.sin(t * 8)) ** 3, 3))]
            x = t - T_CAN - .4
            if 0 < x < .6: fx.append(dict(t="flare", p=[.20, 1.62, -2.1], r=round(95 * math.sin(x / .6 * pi), 1), rot=round(t * 2, 2), l=6))
            if T_ESP0 + .2 < t < T_ESP1 + .5:
                fx.append(dict(t="masa", b=[[round(q[0], 3), round(max(.02, q[1]), 3), round(q[2], 3), round(q[3], 4)] for q in [((H(j, 220) - .5) * .8 * (1 + ((t * 1.5 + H(j, 221)) % 1)), 1.25 + .25 * H(j, 222) + .5 * ((t * 1.5 + H(j, 221)) % 1) - 1.1 * ((t * 1.5 + H(j, 221)) % 1) ** 2, .42 + .2 * H(j, 223), .012 + .022 * H(j, 224)) for j in range(16)] if abs(q[0]) > .18]))
            if t > T_NAVA + .30:
                r = (t - T_NAVA - .30) * 5.2 / (2 * pi); x = (r % 1 - .25) / .9
                if 0 < x < .6: fx.append(dict(t="masa", b=[[round(-.36 - .5 * H(j, 510) * x * 2, 3), round(1.42 + (H(j, 511) - .2) * 1.0 * x - 1.6 * x * x, 3), round(.42 + .1 * H(j, 512), 3), round((.022 + .035 * H(j, 513)) * (1 - x / .6), 4)] for j in range(16)]))
                if x > -.2 and x < .15: fx.append(dict(t="flare", p=[-.40, 1.50, .42], r=round(80 * (1 - abs(x) / .2), 1) if abs(x) < .2 else 0, l=6))
            if 0 <= t - T_NAVA - .05 < .25: x = t - T_NAVA - .05; fx.append(dict(t="flare", p=[-.52, 1.62, .4], r=round(170 * (1 - x / .25), 1), rot=.5, l=8))
            if T_D1 - .02 <= t < T_D1 + .3: x = t - T_D1; bg.append(dict(t="flare", p=V.boca(), r=round(150 * max(0, 1 - x / .3), 1), l=8)); fx.append(dict(t="zoomb", k=round(.12 * max(0, 1 - abs(x - .08) / .2), 3), x=540, y=600))
            bala_fx(fx, bg, t, T_D1 + .02, V.boca(), [-.62, 1.10, .42], .14, 22)
            x = t - T_PIF
            if 0 <= x < .8: fx += [dict(t="cristal", p=[-.62, 1.06, .45], u=round(x, 3), n=26, s=1.0), dict(t="masa", b=polvareda([-.62, 1.0, .45], x, 16, .06, 230), col="#bfe0d2", som="#7fae98", a=round(max(0, 1 - x / .8), 2))]
            if 0 <= x < .14: fx += [dict(t="flare", p=[-.62, 1.08, .45], r=round(190 * (1 - x / .14), 1), l=6), dict(t="sacude", dx=round(24 * math.sin(i * 2.6), 1), dy=round(18 * math.sin(i * 3.7), 1))]
        # --- frase 2: toallazo ---
        if T_LANZA <= t < T_PLAF: u = lin(T_LANZA, T_PLAF, t); q = mix([-.55, 1.72, .42], [0, 1.50, .40], u); q[1] += .30 * math.sin(pi * u); ch.append(dict(svgx=dict(k="toalla", u=round(u * 1.3, 3)), who="sj", id="to", foot=r3(q), pivot=[0, 0], H=1.86, rot=round(220 * u, 1), noCast=True, zBias=.8)); fx.append(dict(t="velocidad", x=560, y=820, u=round(u, 3), a=.7))
        x = t - T_PLAF
        if 0 <= x < .35: fx += [dict(t="conc", p=[0, 1.45, .3], r0=520, sd=n2, a=round(.95 - 2.6 * x, 2)), dict(t="sacude", dx=round(34 * math.exp(-x * 9) * math.sin(i * 2.6), 1), dy=round(22 * math.exp(-x * 9) * math.sin(i * 3.7), 1)), dict(t="masa", b=polvareda([0, 1.3, .5], x * 1.6, 22, .055, 240)), dict(t="aro", p=[0, 1.45, .3], r=round(.3 + 2.4 * x, 2), w=round(18 * (1 - x / .35), 1), a=round(1 - x / .35, 2))]
        if T_GRITA + .1 < t < T_SILLA - .3:
            sj = [c for c in ch if c["who"] == "sj" and "svgx" not in c][0]["foot"]; B = []
            for sd in (-1, 1):
                for j in range(11): u = (t * 1.7 + j / 11) % 1; B.append([round(sj[0] + .06 + sd * (.24 + .16 * u), 3), round(1.80 + 1.0 * u + .04 * math.sin(j * 2 + t * 9), 3), round(sj[2] - .06, 3), round((.055 + .10 * u) * (1 if u < .75 else (1 - u) * 4), 3)])
            bg.append(dict(t="masa", b=B, col="#f4efe6", som="#cfc8ba", ink=.6, ic="#8a7f70", a=.92))
        for a, q, sac in ((T_CAZ, [-.98, 2.36, .20], 0), (T_TU + .30, [-.35, 1.22, -1.85], 1)):   # nos están cazando: una le roza el casco, otra da en los sacos
            bala_fx(fx, bg, t, a - .10, V.boca(), q, .10, 22); x = t - a
            if not sac: bala_fx(fx, bg, t, a, q, [-2.2, 3.0, 2.2], .14, 18)
            if 0 <= x < .5: (bg if sac else fx).append(dict(t="masa", b=polvareda(q, x, 16, .13, 520), col="#d8c39a", som="#b89c70", ink=.6, ic="#7a6240", a=.95) if sac else dict(t="chispasI", p=q, u=round(x, 3)))
            if 0 <= x < .16: (bg if sac else fx).append(dict(t="flare", p=q, r=round(150 * (1 - x / .16), 1), l=7)); fx.append(dict(t="sacude", dx=round(20 * (1 - x / .16) * math.sin(i * 2.6), 1), dy=round(14 * (1 - x / .16) * math.sin(i * 3.7), 1)))
        # --- frase 3 ---
        if T_BOCA < t < T_BOCA + .9: x = (t - T_BOCA) / .9; fx.append(dict(t="flare", p=[-.52, 1.42, .35], r=round(60 * math.sin(x * pi), 1), rot=round(t * 1.5, 2), l=6))
        NVP = [-.56, 1.92, .30]; bala_fx(fx, bg, t, T_DESV - .10, V.boca(), NVP, .10, 24); bala_fx(fx, bg, t, T_DESV, NVP, [-1.35, 3.1, 1.6], .14, 22); x = t - T_DESV
        if 0 <= x < .6:
            fx.append(dict(t="chispasI", p=NVP, u=round(x, 3)))
            if x < .22: fx += [dict(t="flare", p=NVP, r=round(230 * (1 - x / .22), 1), rot=.4, l=8), dict(t="conc", p=NVP, r0=560, sd=n2, a=round(.95 - 4 * x, 2)), dict(t="sacude", dx=round(26 * math.exp(-x * 9) * math.sin(i * 2.6), 1), dy=round(18 * math.exp(-x * 9) * math.sin(i * 3.7), 1))]
            if x < .035: fx.append(dict(t="golpe", c=4, b=1.2))
            if x < .3: fx.append(dict(t="aro", p=NVP, r=round(.08 + 2.6 * x, 2), w=round(18 * (1 - x / .3), 1), a=round(1 - x / .3, 2)))
        # --- frase 4: el sillón lo barre ---
        x = t - T_SILLA
        if -.30 < x < .55:
            bg.append(dict(t="masa", b=[[round(sp[0] + .1 + 2.6 * H(j, 250) * (x + .3), 3), round(.04 + .2 * H(j, 251) * (x + .3) * 2, 3), round(sp[2] - .5 * H(j, 252), 3), round((.04 + .08 * H(j, 253)) * max(0, 1 - max(0, x) / .55), 3)] for j in range(26)], col="#d8c39a", som="#b89c70", ink=.6, ic="#7a6240", a=.92))
            if x < 0: fx.append(dict(t="brasas", b=[[round(sp[0] + .5 * H(j, 254 + i % 5), 3), round(.03 + .16 * H(j, 255 + i % 3), 3), round(sp[2] + .3 - .5 * H(j, 256), 3), .012] for j in range(24)], a=1))
        x = t - T_CAE
        if 0 <= x < .5: fx += [dict(t="sacude", dx=round(20 * math.exp(-x * 9) * math.sin(i * 2.6), 1), dy=round(46 * math.exp(-x * 9) * math.sin(i * 2.9), 1)), dict(t="conc", p=[0, 1.3, .1], r0=600, sd=n2, a=round(max(0, .9 - 2.4 * x), 2))]; bg.append(dict(t="onda3", p=[0, .03, 0], r=round(.4 + 3.4 * eo(x / .5, 2), 2), w=round(.5 * (1 - x), 2), a=round(max(0, .9 - 1.8 * x), 2)))
        if T_CAE + .6 < t < T_ESPEJO: k = ss(T_CAE + .6, T_ESPEJO, t); y = V.LENTE; fx.append(dict(t="flare", p=y, r=round(34 + 40 * max(0, math.sin(t * 5)) ** 3, 1), rot=round(t, 2), l=6)); fx.append(dict(t="latido", a=round(.30 * max(0, math.sin(t * 7)) ** 3, 3)))
        # --- espejo milímetro a milímetro ---
        if T_ESPEJO - .35 < t < T_ESPEJO + .3: bg.append(dict(t="masa", b=[[round(ep[0] - .5 * H(j, 260), 3), round(.05 + .2 * H(j, 261), 3), round(ep[2] + .3 * (H(j, 262) - .5), 3), round(.04 + .06 * H(j, 263), 3)] for j in range(14)], col="#d8c39a", som="#b89c70", ink=.6, ic="#7a6240", a=.8))
        if T_HOMBRO <= t < T_V4:
            kk = [2.35, 1.85, 1.45, 1.0]; kd = kk[0] + .4 * (1 - ss(T_HOMBRO, T_MM[0], t))   # del cielo a la colina, a saltitos
            for a, b, q in zip(kk, kk[1:], T_MM[1:]): kd += (b - a) * eo((t - q) / .10, 3) if t > q else 0
            m = sum(golpe(t, q, 16, 40) for q in T_MM[1:]); sm = vista_espejo(t, kd, 11.5 - 1.2 * ss(T_MM[1], T_V4, t), [fr(t, ss(T_MM[3] + .1, T_MM[3] + .35, t) * .8, 0)], None); sm["rot"] = rot; s["mir"] = sm
            pon_espejo(bg, [ep[0] + .006 * m, 1.8, ep[2]], t, p)
            for q in T_MM[1:]:
                x = t - q
                if 0 <= x < .22: fx.append(dict(t="flare", p=[-.85 + .26, 2.02, 1.2], r=round(90 * (1 - x / .22), 1), l=5)); fx.append(dict(t="sacude", dx=round(7 * math.exp(-x * 14) * math.sin(i * 2.6), 1), dy=0))
            x = t - T_MM[3] - .15
            if 0 <= x < .6: fx.append(dict(t="aro", p=MIR, r=round(.34 + .5 * x, 3), w=round(16 * (1 - x / .6), 1), a=round(1 - x / .6, 2)))
        for tc, dx in ((T_HOMBRO, 900), (T_V4, -900)):   # latigazo: tapa el cambio de frente a espaldas
            if abs(t - tc) < .15: q = 1 - abs(t - tc) / .15; fx.append(dict(t="barrido", dx=round(dx * q))); fx.append(dict(t="flash", a=round(.35 * q ** 2, 2)))
        # --- frase 5: cuerda y media cara ---
        if T_V4 <= t < T_GATI:
            x = t - T_V4; ti = tw(4, "gatillo") + .05; y = t - ti; gi = .10 * ss(ti - .1, ti + .05, t) + .05 * golpe(t, ti, 7, 30); GP = [.1, 1.3805, -.3]; a = [GP[0], GP[1] - .040 * math.cos(gi), GP[2] + .040 * math.sin(gi) + .006]
            ch = []; hide = ["espejo", "frascoG"]; s["flash"] = .6; bg.append(dict(t="tinte", col="rgb(206,180,156)")); fx.append(dict(t="gatillo2", p=GP, ang=round(gi, 3)))
            fx.append(dict(t="soga", ref=a, w=.0105, vib=round(.9 * math.exp(-max(0, y) * 6) * (y > 0) + .1, 3), time=round(t, 3), g=round(.5 * math.exp(-(y / .12) ** 2), 2), pts=[a, [.02, 1.325, .35]], sag=round(.05 * (1 - ss(ti - .15, ti, t)), 3)))
            if 0 <= y < .2: fx += [dict(t="flare", p=a, r=round(130 * (1 - y / .2), 1), l=8), dict(t="aro", p=a, r=round(.02 + .7 * y, 3), w=14, a=round(1 - y / .2, 2)), dict(t="sacude", dx=round(16 * (1 - y / .2) * math.sin(i * 2.6), 1), dy=round(12 * (1 - y / .2) * math.sin(i * 3.7), 1))]
            if y > -.1: fx.append(dict(t="conc", p=a, r0=600, sd=n2, n=60, col="rgba(255,240,205,.85)", a=round(.7 * math.exp(-max(0, y) * 2.5), 2)))
        if abs(t - T_GATI) < .13: fx.append(dict(t="barrido", dx=round(800 * (1 - abs(t - T_GATI) / .13))))
        if t >= T_GATI:
            GT = [.1, 1.347, -.292]; e = lin(T_GATI + .05, T_NUDO2 - .22, t); g = math.exp(-((t - T_NUDO2) / .10) ** 2); base = dict(t="soga", ref=[0, 1.4, .12], w=.021, vib=round(1.3 * math.exp(-max(0, t - T_NUDO2) * 6) * (t > T_NUDO2) , 3), time=round(t, 3), g=round(.35 * g, 2))
            bg.append(dict(base, pts=[GT, dict(m="ax")], sag=.08)); fx.append(dict(base, pts=[dict(m="ax"), dict(m="mano")], sag=round(.30 - .29 * g - .06 * e, 3), n=round(.2 + 2.8 * e, 2)))
            if 0 <= t - T_NUDO2 < .15: x = t - T_NUDO2; fx.append(dict(t="flare", m="mano", who="bb", p=[.2, 1.3, .4], r=round(100 * (1 - x / .15), 1), l=7)); fx.append(dict(t="sacude", dx=round(16 * math.sin(i * 2.6), 1), dy=8))
            for k, q in enumerate(RAS):
                x = t - q
                if 0 <= x < .75:
                    c = [-.50 + .10 * k, 1.36, .42]; fx.append(dict(t="masa", b=[[round(c[0] - (.15 + 1.1 * H(j, 270 + k)) * x, 3), round(max(.02, c[1] - .12 * H(j, 280 + k) + (1.1 * H(j, 290 + k)) * x - 3.2 * x * x), 3), round(c[2] + .5 * x * H(j, 300 + k), 3), round((.012 + .032 * H(j, 310 + k)) * min(1, x * 8), 4)] for j in range(15) if x > .2 * H(j, 320 + k)]))
                    if x < .34: fx.append(dict(t="flare", p=[-.40 + .12 * k, 1.60 - .5 * x, .4], r=round(80 * (1 - x / .34) + 20, 1), rot=round(x * 5, 2), l=5))
                    if x < .3: fx.append(dict(t="conc", p=[-.1, 1.5, .2], r0=620, sd=n2, a=round(.5 * (1 - x / .3), 2)))
        # --- frase 6: los guasones ---
        if t >= T_BU - .1:
            u = eo((t - T_BU + .1) / .28, 3); b = golpe(t, T_BU + .1, 5, 16); ja = abs(math.sin(t * 9)); of = t < T_OYE - .05
            q = ss(T_OYE - .15, T_OYE + .12, t); mel = q * (1 + .22 * golpe(t, T_OYE + .1, 6, 26)); cut = t >= T_CORTA
            x = t - T_CORTA; F0 = [round(-.86 - 1.6 * (1 - u), 3), .18 + .22 * math.sin(math.pi * u) + .05 * b + .03 * ja * of, -.36]
            d = PH("buC" if cut else "bu" if q > .02 else "buK", F0, "k_sorpresa" if cut and x > .1 else "k_contento", F(150 - 45 * q, -120 - 560 * q + 60 * q * math.sin(t * 9), prop="peine", ps=.95, front=1), F(200, 60 + 40 * ja), pei=round(-50 + 128 * q + 7 * math.sin(t * 9), 1), mel=round(mel, 3), look=[14, 0], head=[8 * q, 8 * ja * of, 7 * q + 4 * math.sin(t * 7) * of], lean=round(5 * q, 2), squash=round(.03 * ja * of, 3), id="bu", zBias=.3, talk=habla(t, T_OYE, T_CORTA))
            if cut: d["pose"] = dict(L=F(320, -330 + 20 * math.sin(t * 30)), R=F(300, -300 + 20 * math.sin(t * 28))); d["look"] = [0, -16]
            ch.append(d)
            ul = eo((t - T_BU + .02) / .30, 3); y = t - T_BORLA; su = y > .02; ag = ss(.02, .14, y) * (1 - .45 * ss(.9, 1.4, y)); tb = .05 * math.sin(t * 34) * (1 - ss(.5, 1.4, y)) if su else 0
            if su: ch.append(PH("blS", [.98 + .3 * tb, round(.10 - .34 * ag, 3), -.50], "k_sorpresa", F(150, -420 + 30 * math.sin(t * 26)), F(150, -420 + 30 * math.sin(t * 24)), look=[0, -16], head=[-2, 10 * ag, 40 * tb], squash=round(.10 * golpe(t, T_BORLA, 6, 18), 3), lean=4, id="bl", zBias=.3))
            else: ch.append(PH("bl", [round(.98 + 1.7 * (1 - ul), 3), .10 + .22 * math.sin(math.pi * ul) + .04 * ja, -.50], "k_contento", F(60, 60 + 50 * ja, front=1), F(260, -60 - 80 * ja), look=[-14, 0], head=[-6, 14 * ja, 6 * math.sin(t * 9)], squash=round(.04 * ja, 3), lean=round(-4 + 3 * math.sin(t * 5), 2), id="bl", zBias=.3))
            BP = [.90, 2.68, -.45]; bala_fx(fx, bg, t, T_BORLA - .12, [0, MY + 4.4, -43], BP, .12, 22); bala_fx(fx, bg, t, T_BORLA, BP, [1.25, 1.75, 3.0], .10, 20)
            bala_fx(fx, bg, t, T_BALA3, [0, MY + 4.4, -43], [-.22, 1.95, 3.0], .16, 22)
            if 0 <= y < 1.0:
                ch.append(dict(svgx=dict(k="borla"), who="bl", id="bo", foot=r3([.90 - .75 * y, 2.68 + 1.7 * y - 3.4 * y * y, -.45 + 1.1 * y]), pivot=[0, 0], H=1.92, rot=round(260 * y, 1), noCast=True, zBias=.6))
                if y < .55: fx.append(dict(t="masa", b=[[round(.92 + (H(j, 360) - .5) * 1.7 * y, 3), round(2.68 + (H(j, 361) - .35) * 1.3 * y - .5 * y * y, 3), round(-.35 + .3 * y, 3), round((.02 + .03 * H(j, 362)) * (1 - y / .6), 4)] for j in range(16)], col="#efe6cf", som="#c9bc98"))
                if y < .16: fx += [dict(t="flare", p=BP, r=round(190 * (1 - y / .16), 1), l=8), dict(t="conc", p=BP, r0=560, sd=n2, a=round(.9 - 4 * y, 2))]
                if y < .3: fx += [dict(t="aro", p=BP, r=round(.06 + 2.2 * y, 2), w=round(16 * (1 - y / .3), 1), a=round(1 - y / .3, 2)), dict(t="sacude", dx=round(20 * math.exp(-y * 9) * math.sin(i * 2.6), 1), dy=round(14 * math.exp(-y * 9) * math.sin(i * 3.7), 1))]
            if 0 <= t - T_BU + .1 < .4: x9 = t - T_BU + .1; bg.append(dict(t="masa", b=polvareda([-.9, .9, -.4], x9 * 1.3, 14, .12, 330) + polvareda([.9, .9, -.5], x9 * 1.3, 14, .12, 340), col="#d8c39a", som="#b89c70", ink=.6, ic="#7a6240"))
            if cut:
                fx += [dict(t="masa", b=[[round(-.86 + (H(j, 350) - .5) * (.7 + 1.6 * x), 3), round(max(.02, 2.0 + .25 * H(j, 351) + 1.4 * H(j, 352) * x - 2.4 * x * x), 3), round(-.2 + .5 * x, 3), round((.018 + .035 * H(j, 353)), 4)] for j in range(34)], col="#d2964a", som="#8a5220")]
                ch.append(dict(svgx=dict(k="mechon"), who="bu", id="mc", foot=r3([-.86 + .75 * x, 2.05 + 2.3 * x - 3.2 * x * x, -.2 + .5 * x]), pivot=[0, 0], H=1.84, rot=round(300 * x, 1), noCast=True, zBias=.5))
                if x < .25: fx += [dict(t="flare", p=[-.70, 2.02, .1], r=round(200 * (1 - x / .25), 1), rot=.5, l=8), dict(t="conc", p=[-.8, 1.9, 0], r0=560, sd=n2, a=round(.9 - 3.4 * x, 2)), dict(t="sacude", dx=round(18 * math.sin(i * 2.6), 1), dy=round(12 * math.sin(i * 3.7), 1))]
        if t > T_VUELO - .12: fx.append(dict(t="zoomb", k=round(.6 * ss(T_VUELO - .12, T_VUELO, t), 3), x=540, y=760))
    # --- frase 7: el molino ---
    elif t < T_NUCA:
        p, l, f = cam_d(t); p = sway(p, t, 1.4); hide += ["espejo"]; ch = molino_chars(t); u = lin(T_VUELO, T_MOL, t)
        if u < 1:
            fx.append(dict(t="tunel", x=540, y=880, r0=300, u=round(t * 2.6, 3), a=round(.75 * math.sin(pi * u), 2))); fx.append(dict(t="zoomb", k=round(.26 * math.sin(pi * u), 3), x=540, y=880))
        for q in (T_G[1] - .25, T_G[2] - .25):
            if abs(t - q) < .13: k = 1 - abs(t - q) / .13; fx.append(dict(t="barrido", dx=round(520 * k)))
        for q, xx in ((T_MOL + .06, 0), (T_G[1] - .12, .62), (T_G[2] - .12, -.62)):   # se esconde de golpe: polvo y sacos
            x = t - q
            if 0 <= x < .5: fx.append(dict(t="masa", b=polvareda([xx, MY + 4.1, -42.9], x, 16, .13, 360), col="#d8c39a", som="#b89c70", ink=.6, ic="#7a6240")); 
            if 0 <= x < .12: fx.append(dict(t="sacude", dx=0, dy=round(16 * math.sin(i * 2.9), 1)))
        if t > T_G[2] + .5:
            k = ss(T_G[2] + .5, T_NUCA, t); fx.append(dict(t="flare", m="lente", p=V.LENTE, r=round(20 + 90 * k, 1), rot=round(t, 2), l=7)); fx.append(dict(t="latido", a=round(.35 * max(0, math.sin(t * 7)) ** 3, 3))); fx.append(dict(t="conc", x=540, y=880, r0=640 - 80 * k, sd=n2, a=round(.6 * k, 2), col="rgba(20,10,8,.8)"))
        if t > T_NUCA - .14: fx.append(dict(t="zoomb", k=round(.8 * ss(T_NUCA - .14, T_NUCA, t), 3), x=540, y=900)); fx.append(dict(t="flash", a=round(.7 * ss(T_NUCA - .08, T_NUCA, t), 2)))
        ch = [c for c in ch if c["foot"][1] > MY + 2.1]
    # --- frases 8 y 9: por la mira ---
    elif t < T_COCHE:
        p, l, f = cam_e(t); x = t - T_NUCA; b = barbero(max(t, T_CORTA + 5), p); b["head"] = [3 * math.sin(t * 1.7), 0, 5 * math.sin(t * 2.1)]; b["esp"] = dict(a=205, b=560); b["pose"] = dict(L=F(190, 60 + 10 * math.sin(t * 2)), R=NAV(70 + 26 * math.sin(t * 5), -300 + 50 * math.sin(t * 5))); ch = [b]; hide += ["fusilE", "vigas"]; cm = barbero(max(t, T_CORTA + 5), [0, 0, 5]); cm["head"] = [0, 0, 0]; cm["face"] = "k_chulo"; s["mir"] = vista_espejo(t, 0, 13, [cm], [0, 1.52, .1]); s["mir"]["rot"] = rot; bg.append(dict(t="espejo", c=r3(add(MIR, [0, 0, -.045])), r=[-.315, 0, 0], u=[0, .315, 0], br=round(.2 * math.sin(t), 3)))
        q = ss(T_ERR - .30, T_ERR + .10, t); pos["espejo"] = [-.85, 0, 1.25]
        g = max(0, math.sin((t - T_NUCA) * 2.3)) ** 6 * .5 + ss(T_ERR - .2, T_ERR + .2, t); fx.append(dict(t="flare", p=[-.72, 1.86, 1.2], r=round(20 + 110 * g * (1 - .5 * ss(T_ERR, T_ERR + .3, t)), 1), rot=round(t * .8, 2), l=6)); fx.append(dict(t="mira", cx=540, cy=880, r=round(480 + 30 * math.sin(t * 1.4) + 840 * eo((x - 1.35) / .55, 3) * (x > 1.35))))   # a los 1,4 s nos metemos por la mira: nada de pantalla en negro
        if x < .22: fx += [dict(t="flash", a=round(.7 * (1 - x / .22), 2)), dict(t="zoomb", k=round(.4 * (1 - x / .22), 3), x=540, y=880)]
        fx.append(dict(t="latido", a=round(.30 * max(0, math.sin(t * (6 + 1.5 * x))) ** 3, 3)))
        if t > T_COCHE - .10: fx.append(dict(t="flash", a=round(ss(T_COCHE - .10, T_COCHE, t), 2)))
    # --- frases 10 y 11: el coche ---
    elif t < T_VUELTA:
        p, l, f = cam_f(t); s["mood"] = "mediodia"; av = VC * (t - T_COCHE); pos["carretera"] = [X0, 0, round(av % 24, 3)]; w = .10 * math.sin(t * 2.2); rot["volante"] = [-.45, 0, round(w, 3)]
        d = PH("bb", [X0 - .42, .22, .22], "k_chulo", F(-30 + 60 * w, -60 + 160 * w), F(-10 - 60 * w, -60 - 160 * w), head=[3 * math.sin(t * 2.2), 0, 4 * math.sin(t * 2.2)], nu=dict(c=-1, s=1), nuca=1, noCast=True, zBias=.6, H=1.45); ch = [d]
        k = ss(T_COCHE, T_VUELTA - .15, t); zt = 44 - 38.5 * k ** 1.5; lu = max(0, math.sin((t - T_COCHE) * 9)) ** 2
        s["mir"] = dict(p=[X0, 1.55, 0], l=[X0, 1.55, 20], fov=74 - 8 * k, t=s["t"], mood="mediodia", hide=["coche", "volante", "gatillo"], rot={}, pos=dict(carretera=pos["carretera"], camion=[round(X0 + .25 * math.sin(t * 3), 3), round(.03 * abs(math.sin(t * 21)), 3), round(zt, 3)]), chars=[], fx=[dict(t="flare", p=[X0 + sd * .92, 1.2, round(zt - .3, 2)], r=round((26 + 60 * lu) * (1 + 1.2 * k), 1), l=4) for sd in (-1, 1)] + [dict(t="masa", b=[[round(X0 + sd * (1.2 + 1.0 * H(j, 370)), 3), round(.15 + .5 * H(j, 371 + i % 9), 3), round(zt + 1 + 3 * H(j, 372), 2), .28] for sd in (-1, 1) for j in range(6)], col="#e2d4b0", som="#c0ad84", ink=.4, ic="#8a7a58", a=.8)])
        bg.append(dict(t="espejoR", c=[X0, 1.50, -.405], r=[-.30, 0, 0], u=[0, .112, 0]))
        if t < T_COCHE + .22: x = t - T_COCHE; fx += [dict(t="flash", a=round(.9 * (1 - x / .22), 2)), dict(t="zoomb", k=round(.3 * (1 - x / .22), 3), x=540, y=800)]
        fx.append(dict(t="velocidad", x=540, y=1000, u=round(t * 1.6, 3), a=.35))
        if t > T_ZR: k = ss(T_ZR, T_VUELTA, t); fx.append(dict(t="conc", p=[X0, 1.5, -.42], r0=760, sd=n2, a=round(.7 * k, 2))); fx.append(dict(t="sacude", dx=round(12 * k * math.sin(i * 2.6), 1), dy=round(12 * k * math.sin(i * 3.7), 1)))
        if t > T_VUELTA - .10: fx.append(dict(t="flash", a=round(ss(T_VUELTA - .10, T_VUELTA, t), 2)))
    # --- frase 12: del retrovisor al espejito ---
    else:
        s = V.frame(round((t - C0) * FPS)); p, l, f = cam_g(t); s["p"] = r3(p); s["l"] = r3(l); s["fov"] = round(f, 3); s["t"] = round(t, 3); m = s["mir"]; tc = tw(11, "colina.")
        k = ss(tw(11, "barba.") - .1, tw(11, "Mira", 1) + .15, t) * (1 - ss(C0 - .32, C0 - .02, t)); mp = m["p"]; hd0 = [.27, .6 + 6.2 * math.tan(math.radians(11.3)), .1]; u0, u1 = nor(sub(hd0, mp)), nor(sub([0, MY + 4.75, -43.3], mp)); uf = nor(sub([.0, 1.50, .12], mp)); z = 1 - ss(tw(11, "barba.") - .1, C0 - .02, t); m["l"] = r3(add(mp, nor(mix(mix(u0, uf, z), u1, k)), 20)); m["fov"] = round(20 - 7 * k, 3); m["chars"] = [c for c in m["chars"] if c["who"] != "fr"]
        s["bgfx"] = []; pon_espejo(s["bgfx"], MIR, t, s["p"]); x = t - T_VUELTA
        s["fx"] = [q for q in s["fx"] if q["t"] not in ("zoomb",)]
        if x < .25: s["fx"].append(dict(t="flash", a=round(1 - x / .25, 2)))
        if abs(t - tw(11, "Mira", 1)) < .3: s["fx"].append(dict(t="flare", p=[-.62, 2.0, 1.2], r=round(90 * (1 - abs(t - tw(11, "Mira", 1)) / .3), 1), l=5))
        return s
    s.update(p=r3(p), l=r3(l), fov=round(f, 3), chars=ch, fx=fx, bgfx=bg, hide=hide, rot=rot)
    if pos: s["pos"] = pos
    if o3: s["obj3"] = o3
    return s

# ================= frase 17 =================
def final(i, t):
    T = t - C0; x = t - C1; s = V.frame(V_N := round(V.TOT * FPS) + round(x * FPS)); zs = V.SL(20); fx, bg = [], []
    TE = tw(16, "quita") - .10; TS = TE + .55; TA = tw(16, "«A"); TP = tw(16, "patillas.»"); TZ = TP + .42   # último navajazo: le salta un mechón de la patilla
    c0, c1, c2 = V.camara(V.TOT); o = lambda *v: list(v)
    K = [(C1 - .001, list(c0) + list(c1) + [c2]), (TE + .1, [.10, 1.66, 4.75, -.05, 1.46, .6, 52]), (TS + .3, [.14, 1.66, 4.85, .30, 1.46, .7, 52]), (TA - .1, [.05, 1.64, 4.75, .33, 1.48, .8, 50]), (TP, [.26, 1.64, 4.45, .36, 1.50, .8, 50]), (TOT, [.46, 1.64, 4.30, .34, 1.52, .8, 50])]
    v = keys(K, t); s["p"] = r3(sway(v[:3], T, .7)); s["l"] = r3(v[3:6]); s["fov"] = round(v[6], 3); s["t"] = round(T, 3)
    # el sargento llega, le da un culetazo y se sienta
    P0, P1 = [-1.18, 0, -.75], [-.62, 0, .55 + zs * .4]
    if t < TE: u = ss(C1, TE, t); f = mix(P0, P1, u); lg, ps = anda(u * 1.6, 1, .9, 1.92); sj = PH("sj", f, "k_rabia", ps["L"], ps["R"], legIK=lg if 0 < u < 1 else None, look=[12, 0], nariz=.98)
    elif t < TS: u = lin(TE, TS, t); f = mix(P1, [0, .24, .12 + zs], u * u * (3 - 2 * u)); f[1] += .42 * math.sin(pi * u); sj = PH("sj", f, "k_rabia", F(300, -160 * math.sin(pi * u)), F(300, -160 * math.sin(pi * u)), legIK=dict(hip=[0, 0], L=[-110, -120 * math.sin(pi * u)], R=[110, -120 * math.sin(pi * u)], kneeOut=.5) if u < .75 else SEN, rot=0, lean=round(-12 * math.sin(pi * u), 1), nariz=.98)
    else:
        g = golpe(t, TS, 5, 18); a = ss(TA - .15, TA + .15, t); q = 14 * math.sin(t * 6) * a; f = [0, .24 + .08 * math.exp(-(t - TS) * 6) * abs(math.sin((t - TS) * 14)), .12 + zs]
        sj = PH("sj", f, "k_rabia", F(190 + 60 * a + q, 60 - 330 * a, front=1), F(190 + 60 * a - q, 60 - 330 * a, front=1), legIK=SEN, head=[0, 14 * g, 4 * g + 5 * math.sin(t * 3) * a], squash=round(.09 * math.exp(-(t - TS) * 8), 3), babero=1, talk=habla(t, TA, ult(16)), nariz=.98 if t < TA else round(max(0, .98 - 2.2 * (t - TA)), 2) or None)
    sj.update(zBias=.35, rampa=.03)
    # el barbero sale despedido y cae de pie al lado, con la navaja lista
    if t < TE + .30: bb = [c for c in s["chars"] if c["who"] == "bb"][0]
    else:
        u = lin(TE + .30, TE + .85, t); f = mix([0, .24, .12 + zs], [.86, 0, .30 + zs], u); f[1] += .52 * math.sin(pi * u); w = t - TE - .85; g = golpe(t, TE + .85, 6, 18); air = u < 1
        zz = ss(TZ - .22, TZ - .06, t) * 1.0 - .9 * eo((t - TZ + .02) / .10, 3) * (t > TZ - .02) - .1 * ss(TZ + .1, TZ + .5, t); a = ss(TA - .2, TA + .2, t); bb = PH("bb", f, "k_sorpresa" if t < TE + 1.0 else "k_contento", NAV(300, -300) if air else NAV(230 - 60 * a + 26 * a * math.sin(t * 14) + 170 * zz, -150 + 60 * a - 330 * zz), F(330, -330) if air else F(120, 120, front=1), legIK=dict(hip=[0, 0], L=[-120, -130 * math.sin(pi * u)], R=[120, -130 * math.sin(pi * u)], kneeOut=.5) if air else None, rot=round(360 * ss(0, 1, u), 1) if False else 0, head=[-6, 8 * g, -6 + 5 * math.sin(t * 4)], look=[-12, 0], squash=round(.09 * math.exp(-w * 8), 3) if w > 0 else 0, zBias=.35, blink=1 if TP + .55 < t < TP + .75 else None)
        if 0 <= w < .5: bg.append(dict(t="masa", b=polvareda([.86, .05, .3 + zs], w, 16, .11, 400), col="#d8c39a", som="#b89c70", ink=.6, ic="#7a6240"))
    # los guasones y el del palo asoman por detrás
    up = ss(TS + .15, TS + .5, t); ja = abs(math.sin(t * 8)); ch = [sj, bb]
    if up > 0:
        ch += [PH("buC", [round(-.98 - 1.9 * (1 - up), 3), .05 + .04 * ja + .12 * math.sin(math.pi * up), -.55], "k_contento", F(200, -60 + 50 * ja), F(150, 60 - 40 * ja, front=1), look=[12, 0], head=[4, 8 * ja, 5 * math.sin(t * 6)], id="bu"), PH("e2", [round(.52 + 2.4 * (1 - up), 3), -.03 + .03 * ja + .12 * math.sin(math.pi * up), -.95], "k_contento", F(200, -100 - 60 * ja), F(200, -100 - 60 * ja), look=[-10, 0], head=[0, 8 * ja, 4 * math.sin(t * 7)])]
    y = t - TE - .28
    if 0 <= y < .35: fx += [dict(t="conc", p=[0, 1.4, zs], r0=580, sd=i // 2, a=round(.9 - 2.5 * y, 2)), dict(t="sacude", dx=round(34 * math.exp(-y * 9) * math.sin(i * 2.6), 1), dy=round(20 * math.exp(-y * 9) * math.sin(i * 3.7), 1)), dict(t="aro", p=[.1, 1.2, zs + .3], r=round(.25 + 2.6 * y, 2), w=round(20 * (1 - y / .35), 1), a=round(1 - y / .35, 2))]
    y = t - TS
    if 0 <= y < .5: fx.append(dict(t="sacude", dx=0, dy=round(40 * math.exp(-y * 9) * math.sin(i * 2.9), 1))); bg.append(dict(t="onda3", p=[0, .03, zs], r=round(.4 + 3 * eo(y / .5, 2), 2), w=round(.5 * (1 - y), 2), a=round(max(0, .9 - 1.8 * y), 2)))
    if t > TA: y = (t - TA) * 1.1; fx.append(dict(t="flare", p=[.30, 1.50, .45 + zs], r=round(55 * max(0, math.sin(y * 3)) ** 2, 1), rot=round(T, 2), l=6))
    y = t - TZ
    if y >= 0:
        ZP = [.40, 1.86, zs + .45]
        if y < .75: fx.append(dict(t="masa", b=[[round(ZP[0] + (H(j, 420) - .45) * 2.2 * y, 3), round(ZP[1] + (H(j, 421) - .25) * 2.0 * y - 2.2 * y * y, 3), round(ZP[2] + .2 * H(j, 422), 3), round((.018 + .03 * H(j, 423)) * (1 - y / .8), 4)] for j in range(22)], col="#c0662a", som="#7e3c14"))
        if y < .16: fx += [dict(t="flare", p=ZP, r=round(210 * (1 - y / .16), 1), rot=.4, l=8), dict(t="conc", p=ZP, r0=560, sd=i // 2, a=round(.9 - 4 * y, 2))]
        if y < .3: fx += [dict(t="aro", p=ZP, r=round(.06 + 2.2 * y, 2), w=round(16 * (1 - y / .3), 1), a=round(1 - y / .3, 2)), dict(t="sacude", dx=round(18 * math.exp(-y * 9) * math.sin(i * 2.6), 1), dy=round(12 * math.exp(-y * 9) * math.sin(i * 3.7), 1))]
    y = t - TP - .1
    if y > 0: fx.append(dict(t="masa", b=[[round((H(j, 410) - .5) * 1.9, 3), round(max(.02, 2.75 - ((H(j, 411) + y * .33) % 1) * 2.8), 3), round(zs - .8 + 1.6 * H(j, 412), 3), round((.014 + .022 * H(j, 413)) * ss(0, .3, y), 4)] for j in range(30)]))      # nieva espuma
    if t < TE + .30: fx = [q for q in s["fx"] if q["t"] == "soga"] + fx   # la cuerda sigue atada hasta el culetazo
    s["chars"] = ch; s["fx"] = fx; s["bgfx"] = [q for q in s["bgfx"] if q["t"] == "brasas"] + bg; s["pos"].update(sillon=[0, 0, round(zs, 4)], sillon_base=[0, 0, round(zs, 4)], fusilE=[0, 0, round(zs, 4)]); k = golpe(t, TS, 5, 17) + .7 * golpe(t, TE + .28, 5, 17)
    s["rot"]["sillon"] = [round(.07 * k, 4), 0, 0]; s["rot"]["fusilE"] = [0, 0, 0]
    if t > TE + .3: s["hide"] = ["gatillo", "espejo", "fusilE", "frascoG", "poste"]
    else: s["hide"] = list(s["hide"]) + ["frascoG", "poste"]
    return s

if __name__ == "__main__":
    m = sys.argv[1]
    if m == "frames": print(json.dumps([frame(i) for i in range(round(TOT * FPS))]))
    elif m == "words": print(json.dumps(WORDS, ensure_ascii=False))
    elif m == "plan": print("TOT", TOT, "clip", C0, C1); [print(l + 1, round(a, 2)) for l, a in enumerate(T0)]; print({k: (round(v, 2) if not isinstance(v, list) else [round(x, 2) for x in v]) for k, v in globals().items() if k.startswith("T_") or k == "RAS"})
    elif m == "tiempos":      # para mejoras91.js
        TE = tw(16, "quita") - .10; TA = tw(16, "«A"); TP = tw(16, "patillas.»")
        print(json.dumps(dict({k: v for k, v in globals().items() if (k.startswith("T_") or k in ("T0", "C0", "C1", "TOT", "RAS")) and isinstance(v, (int, float, list))}, FIN=[ult(l) for l in range(len(T0))], TE=TE, TS=TE + .55, TA=TA, TP=TP, TZ=TP + .42, V={k: round(unwarp(v), 4) for k, v in vars(V).items() if (k.startswith("T_") or k in ("SL0", "SL1")) and isinstance(v, (int, float))})))
    elif m == "key": print(json.dumps([dict(frame(round(float(x) * FPS)), name=f"t{float(x):05.2f}") for x in sys.argv[2].split(",")]))
