"""87 · BOMBAS DE REBOTE — v3, desde cero en la nube (guion v4). Todo cuelga de las palabras de la voz (tw): si existe ../audio/words87.json se usa;
si no, tiempos provisionales a ritmo de «Stickmans». 2 CORTES: «Verás» (lago) y vuelta (cubierta). Personajes en pantalla casi siempre.
  python3 video87.py frames|key N|lista t,t|rango A B|words|plan"""
import json, math, os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__)); FPS = 30
GUION = ["Este piloto vuela hacia el barco más grande del enemigo tan bajo que las hélices levantan espuma.",
 "El copiloto grita: «¡Sube, que nos matamos!»", "Pero él apunta al agua. Y la bomba de debajo empieza a girar hacia atrás.",
 "El copiloto se lleva las manos a la cabeza: «¿Vas a bombardear a los peces?»", "Él solo contesta: «Una piedra plana no se hunde.»",
 "Y suelta la bomba a cien metros.", "Toca el agua… y en vez de hundirse, sale disparada.",
 "Verás: es como tirar una piedra plana al río. Rasante y girando hacia atrás, al tocar el agua se levanta.",
 "Mientras, el capitán enemigo desayuna tranquilo.", "Tiene redes de acero bajo el agua: los torpedos se quedan enredados como sardinas.",
 "Y las bombas desde arriba caen al mar.", "Ve la bomba saltando y se ríe: «Se hundirá antes de llegar.»",
 "Pero rebota una, dos, tres veces… por encima de las redes. El capitán se pone tan nervioso que hasta se le cae la taza.",
 "Choca contra el costado, el giro la pega al casco… y explota bajo el agua, donde no hay blindaje.",
 "El capitán acaba en el agua, buscando su taza.", "Y el copiloto, muy serio: «Bueno… los peces están a salvo.»"]
def provisional(total=63.6):
    out = []; t = .15
    for li, l in enumerate(GUION):
        for w in l.split():
            n = len(''.join(c for c in w if c.isalpha())); d = .10 + .052 * n; out.append([t, t + d, w, li]); t += d + .035
            t += .42 if '…' in w else .22 if w[-1] in ',:' else .34 if w.strip('»').endswith(('.', '!', '?')) else 0
        t += .10
    k = (total - .15) / (out[-1][1] - .15); return [[round(.15 + (a - .15) * k, 3), round(.15 + (b - .15) * k, 3), w, li] for a, b, w, li in out]
WF = os.path.join(HERE, '../audio/words87.json'); WORDS = json.load(open(WF)) if os.path.exists(WF) else provisional()
def tw(li, w, n=0, fin=False): x = [x for x in WORDS if x[3] == li and w.lower() in x[2].lower()][n]; return x[1] if fin else x[0]
def t0(li): return min(x[0] for x in WORDS if x[3] == li)
def t1(li): return max(x[1] for x in WORDS if x[3] == li)
def cl(x, a=0., b=1.): return max(a, min(b, x))
def ss(a, b, x): t = cl((x - a) / (b - a)); return t * t * (3 - 2 * t)
def lin(a, b, x): return cl((x - a) / (b - a))
def mix(a, b, k): return [x + (y - x) * k for x, y in zip(a, b)] if isinstance(a, (list, tuple)) else a + (b - a) * k
def add(a, b, k=1.): return [x + y * k for x, y in zip(a, b)]
def N(t, sd=0.): return .5 * math.sin(t * 1.7 + sd) + .3 * math.sin(t * 2.9 + sd * 1.3) + .2 * math.sin(t * 4.3 + sd * 2.1)
def bump(a, b, x): return math.sin(math.pi * lin(a, b, x))
END = WORDS[-1][1]; TOT = round(END + 1.7, 2)
CUT1 = round((t0(7) - .08) * FPS) / FPS; CUT2 = round((t0(8) - .08) * FPS) / FPS; CORTES = [CUT1, CUT2]
def pose(t, ks):   # [(t, L, R)] poses con transición viva (anticipación + pasada)
    a = ks[0]; b = None
    for k in ks:
        if t >= k[0]: b = a; a = k
    if b is None: b = a
    u = lin(a[0], a[0] + .28, t); s = 1.70158; e = 1 + (s + 1) * (u - 1) ** 3 + s * (u - 1) ** 2
    o = {}
    for q, A, B in (("L", b[1], a[1]), ("R", b[2], a[2])): o[q] = dict(B, d=[round(x, 1) for x in mix(A['d'], B['d'], e)])
    return o
def H(x, y, **k): return dict(d=[x, y], hand="fist", **k)
def F1(x, y, **k): return H(x, y, front=1, **k)
def cara(t, ks):
    f0 = prev = ks[0][1]; tc = -9
    for k, f in ks:
        if t >= k: prev, f0, tc = f0, f, k
    return dict(face=f0, faceFrom=prev, faceU=round((t - tc) / .22, 3)) if t - tc < .22 and prev != f0 else dict(face=f0)
def habla(t, li, w0, w1=None):
    a = tw(li, w0); b = t1(li) if w1 is None else tw(li, w1, fin=True)
    if not a - .03 <= t <= b + .05: return {}
    on = any(x[0] - .03 <= t <= x[1] + .02 for x in WORDS); return dict(talk=round(.35 + .6 * abs(math.sin(t * 14.5)), 2)) if on else {}
def risa(c, t, k=1.):   # risa de verdad: golpes de «ja-ja-ja» con pausas, se echa atrás
    u = t % 1.35; g = math.exp(-((u - .45) / .33) ** 2); j = abs(math.sin(t * 15)) * g * k
    c['head'] = [0, round(-26 * j, 1), round(-7 * k - 5 * j, 1)]; c['lean'] = round(c.get('lean', 0) - 5 * k + 4 * j, 2); c['talk'] = round(.45 + .5 * j, 2); return c
def vida(c, t):
    sd = (sum(map(ord, c['id'])) % 17) * .7
    c['lean'] = round(c.get('lean', 0) + 1.6 * N(t * .8, sd), 2); hd = list(c.get('head') or [0, 0, 0]); hd[2] = round(hd[2] + 3 * N(t * .7, sd + 3), 2); c['head'] = hd
    sac = math.floor((t + sd) / 1.3); lk = c.get('look', [0, 0]); c['look'] = [round(lk[0] + 3 * math.sin(sac * 12.99 + sd), 1), round(lk[1] + 2 * math.sin(sac * 78.2 + sd), 1)]
    b = (t + sd) % 2.9
    if b < .12 and 'blink' not in c: c['blink'] = 1
    return c

# ================= TIEMPOS =================
T_ARR = tw(2, "bomba") - .55; T_GIRO = tw(2, "empieza")
T_PEZ = tw(3, "Vas") - .35
T_SUE = tw(5, "suelta") + .12; T_TOC = tw(6, "Toca") + .15; T_SAL = tw(6, "hundirse") - .1
T_TIRA = tw(7, "tirar") + .35
Q1, Q2 = T_TIRA + .62, tw(7, "Rasante") + .1; Q3 = tw(7, "tocar") + .15; Q4 = CUT2 - .55; QF = CUT2 + .3
T_DUP = tw(9, "Tiene"); T_SUB = tw(9, "acero"); T_ENR = tw(9, "enredados")
T_BMB = [tw(10, "bombas") + .0, tw(10, "bombas") + .45, tw(10, "arriba") + .1, tw(10, "caen") + .1, tw(10, "mar") + .1]
R1, R2, R3 = tw(12, "una"), tw(12, "dos"), tw(12, "tres"); R0 = tw(11, "saltando"); R00 = R0 - .9; R01 = tw(11, "hundirá") + .1; R02 = t1(11) - .1
T_TAZ = tw(12, "cae") - .15; T_ROMP = T_TAZ + .5
T_CHO = tw(13, "Choca") + .12; T_PEG = tw(13, "giro"); T_BOOM = tw(13, "explota") + .18
T_CAI = t0(14) + .15; T_TAZ2 = tw(14, "taza") - .25
T_COP = t0(15)

# ================= AVIÓN =================
VEL = 18.; ZC = 10.; XS = -150.
def av_pos(t):
    x = XS + VEL * (t - T_SUE)
    y = 3.0 + .10 * math.sin(t * 2.3) + .06 * math.sin(t * 5.1)
    y += .55 * bump(t0(1) - .1, t0(1) + .9, t)                                   # susto: un bote
    y += 2.3 * ss(T_SUE - .9, T_SUE + .7, t) + .5 * ss(T_SUE + .7, T_SUE + 3, t)
    return [x, y, ZC]
def av_rot(t):
    p = .02 * math.sin(t * 1.9) + .10 * bump(t0(1) - .2, t0(1) + .8, t) - .04 * ss(tw(2, "apunta"), tw(2, "agua"), t) * (1 - ss(T_SUE - 1.2, T_SUE - .8, t)) + .13 * bump(T_SUE - 1.0, T_SUE + 1.3, t)
    return [.045 * math.sin(t * 1.3) + .05 * math.sin(t * 3.7) * bump(t0(1), t1(1) + .4, t), 0, p]
def L2W(P, R, v):
    a, b, c = R; x, y, z = v
    y, z = y * math.cos(a) - z * math.sin(a), y * math.sin(a) + z * math.cos(a)
    x, y = x * math.cos(c) - y * math.sin(c), x * math.sin(c) + y * math.cos(c)
    x, z = x * math.cos(b) + z * math.sin(b), -x * math.sin(b) + z * math.cos(b)
    return [round(P[0] + x, 4), round(P[1] + y, 4), round(P[2] + z, 4)]
FP = [-.02, -.16, .53]; FC = [-.40, -.02, -.55]
BL = [.15, -1.95, 0.]
def giro(t):   # ángulo de la bomba (hacia atrás)
    if t < T_GIRO: return .12 * math.sin(t * 3)
    u = t - T_GIRO; return min(u, 1.6) ** 2 * 3.4 + max(0, u - 1.6) * 10.9
def bomba(t):
    if t < T_SUE:
        P, R = av_pos(t), av_rot(t); k = ss(T_GIRO, T_GIRO + .8, t)
        p = L2W(P, R, BL); p[1] += .025 * k * math.sin(t * 57); p[2] += .02 * k * math.sin(t * 49); return dict(p=p, a=giro(t))
    p0 = L2W(av_pos(T_SUE), av_rot(T_SUE), BL); x = p0[0] + VEL * (t - T_SUE) + 3.3 * ss(T_SUE, T_TOC, t)
    if t < T_TOC: u = lin(T_SUE, T_TOC, t); y = p0[1] + (.45 - p0[1]) * u * u
    elif t < T_SAL: u = lin(T_TOC, T_SAL, t); y = .45 - .75 * math.sin(math.pi * u) ; x += 0
    else: v = t - T_SAL; y = .45 + 12.6 * v - 7.0 * v * v; x += .35 * v
    return dict(p=[round(x, 3), round(y, 3), ZC], a=giro(t))

def piloto(t, P, R):
    c = dict(who="pi", id="pi", foot=L2W(P, R, FP), rot=round(-math.degrees(R[2]) * .6, 2), noCast=True, sinP=1, look=[-4, 2])
    ks = [(0, "k_chulo"), (tw(0, "enemigo"), "k_contento"), (tw(0, "hélices"), "k_chulo"), (tw(2, "apunta"), "k_esfuerzo"), (tw(2, "bomba") + .5, "k_chulo"), (tw(3, "peces"), "k_contento"),
          (t0(4), "k_chulo"), (tw(4, "hunde"), "k_contento"), (T_SUE - .5, "k_esfuerzo"), (T_SUE + .35, "k_chulo"), (T_SAL, "k_contento")]
    c.update(cara(t, ks)); c.update(habla(t, 4, "Una"))
    V = F1(70, 20); V2 = F1(80, 60)      # manos al volante
    c['pose'] = pose(t, [(0, V, V2), (.35, F1(330, -230), V2), (tw(0, "enemigo") + .2, V, V2), (tw(0, "hélices"), V, H(260, -120)), (tw(0, "espuma") + .3, V, V2),
        (tw(2, "apunta") - .2, F1(250, 240), F1(110, 90)), (tw(2, "agua") + .5, V, V2), (tw(3, "Vas") + .2, V, F1(200, -380)), (tw(3, "peces") + .5, V, V2),
        (t0(4) + .1, F1(230, -120), V2), (tw(4, "piedra"), F1(300, -60), V2), (tw(4, "plana") + .1, F1(330, 20), F1(300, 20)), (tw(4, "hunde") - .1, F1(120, -300), V2),
        (T_SUE - .75, V, F1(210, -190, prop="palanca", ps=.8)), (T_SUE - .12, V, F1(190, 150, prop="palanca", ps=.8)), (T_SUE + .7, V, V2), (T_SAL + .15, F1(280, -420), F1(280, -420))])
    if t < tw(0, "enemigo") + .3: c['look'] = [4, 0] if t < .5 or tw(0, "barco") < t < tw(0, "más") else [10, -9]
    if tw(2, "apunta") < t < tw(2, "agua") + .4: c['look'] = [-10, 14]; c['lean'] = -7
    if t0(4) - .3 < t < t1(4): c['look'] = [12, 0]; c['lean'] = 3
    if T_TOC - .3 < t < T_SAL + .5: c['look'] = [2, 12]
    return c
def copiloto(t, P, R):
    c = dict(who="cp", id="cp", foot=L2W(P, R, FC), rot=round(-math.degrees(R[2]) * .6, 2), noCast=True, sinP=1, look=[4, 4])
    gr0, gr1 = t0(1), t1(1)
    ks = [(0, "k_sorpresa"), (tw(0, "enemigo"), "k_rabia"), (tw(0, "hélices") - .1, "k_sorpresa"), (gr0 + .25, "k_rabia"), (gr1 + .1, "k_sorpresa"), (tw(2, "agua") + .4, "k_rabia"), (t0(3), "k_sorpresa"),
          (tw(3, "Vas") - .1, "k_rabia"), (t1(3) + .15, "k_esfuerzo"), (t1(4), "k_sorpresa"), (T_SUE + .2, "k_rabia"), (T_TOC - .1, "k_sorpresa")]
    c.update(cara(t, ks)); c.update(habla(t, 1, "Sube")); c.update(habla(t, 3, "Vas"))
    B = F1(150, -60); CB = F1(35, -650); AR = H(250, -470); AB = H(330, 60)
    k = [(0, F1(190, -180), F1(190, -180)), (tw(0, "enemigo"), AR, AB), (tw(0, "hélices") - .1, F1(120, -300), F1(120, -300)), (gr0 + .15, AR, AR)]
    w = gr0 + .5
    while w < gr1 + .2: k += [(w, H(330, -200), AR), (w + .3, AR, H(330, -200))]; w += .6
    k += [(gr1 + .3, B, B), (tw(2, "agua") + .3, H(300, 40), H(300, 40)), (tw(3, "lleva") - .05, CB, CB), (tw(3, "Vas"), F1(330, -120), CB), (tw(3, "bombardear"), F1(300, 40), F1(300, 40)), (tw(3, "peces") - .1, H(330, -260), H(330, -260)),
          (t1(3) + .25, F1(60, 120), F1(60, 120)), (T_SUE + .1, F1(150, -260), F1(150, -260)), (T_TOC, H(300, -300), H(300, -300)), (T_SAL + .1, CB, CB)]
    c['pose'] = pose(t, k)
    if gr0 < t < gr1 + .2: c['head'] = [0, -12 * abs(math.sin(t * 9)), 7 * math.sin(t * 7)]; c['lean'] = 6 * math.sin(t * 5)
    if t > t0(3) - .1 and t < t1(3) + .3: c['look'] = [-12, 2]; c['lean'] = -5
    if T_TOC - .3 < t < T_SAL + .3: c['look'] = [0, 14]
    if t > T_SAL + .3: c['look'] = [4, -10]
    return c
def pez(t):
    P, R = av_pos(t), av_rot(t); a = T_PEZ - .75
    if t < a or t > CUT1: return []
    top = L2W(P, R, [FC[0] + .32, FC[1] + 1.88, FC[2] + .02]); reg = L2W(P, R, [FC[0] + .75, FC[1] + .62, FC[2] - .05])
    if t < T_PEZ:
        u = lin(a, T_PEZ, t); s = L2W(P, R, [2.5, -3.0, -3.1]); p = mix(s, top, u); p[1] += 2.6 * math.sin(math.pi * u); return [dict(k="pez", p=p, r=[0, .6, 1.4 - 9 * u], s=1.25)]
    t2 = tw(3, "peces") + .15
    if t < t2: b = abs(math.sin((t - T_PEZ) * 9)) * .13 * math.exp(-(t - T_PEZ) * .6); return [dict(k="pez", p=add(top, [0, b, 0]), r=[.5 * math.sin(t * 16), .25 * math.sin(t * 9), .35 * math.sin(t * 21)], s=1.25)]
    u = lin(t2, t2 + .4, t); p = mix(top, reg, u); p[0] += .35 * math.sin(math.pi * u); return [dict(k="pez", p=p, r=[0, .3, .3 * math.sin(t * 17) + 6.28 * u], s=1.25)]

# ================= CÁMARA =================
def catmull(K, t):
    if t <= K[0][0]: return K[0][1:]
    if t >= K[-1][0]: return K[-1][1:]
    i = max(j for j in range(len(K)) if K[j][0] <= t); f = [list(k[1]) + list(k[2]) + [k[3]] for k in K]
    a, b = f[i], f[i + 1]; ta, tb = K[i][0], K[i + 1][0]; h = tb - ta
    def tan(j):
        if j <= 0 or j >= len(K) - 1: return [0.] * 7
        h0, h1 = K[j][0] - K[j - 1][0], K[j + 1][0] - K[j][0]
        o = []
        for q in range(7):
            d0, d1 = (f[j][q] - f[j - 1][q]) / h0, (f[j + 1][q] - f[j][q]) / h1
            o.append(0. if d0 * d1 <= 0 else (h0 + h1) * 3 / ((2 * h1 + h0) / d0 + (h1 + 2 * h0) / d1))   # monótona: sin rebasar ni tirones
        return o
    m0, m1 = tan(i), tan(i + 1); u = (t - ta) / h; u2, u3 = u * u, u ** 3
    r = [(2 * u3 - 3 * u2 + 1) * a[q] + (u3 - 2 * u2 + u) * h * m0[q] + (-2 * u3 + 3 * u2) * b[q] + (u3 - u2) * h * m1[q] for q in range(7)]
    return r[:3], r[3:6], r[6]
# tramo A en coordenadas del avión
KA = [(0, (-5.5, 3.0, .05), (6, 1.05, -.05), 44), (tw(0, "enemigo") - .1, (-4.7, 2.75, .75), (6, 1.25, -.05), 41), (tw(0, "tan"), (-1.6, 2.6, 5.6), (.35, .85, .1), 46), (tw(0, "hélices") - .1, (3.2, .9, 7.4), (.5, .3, .3), 50),
      (tw(0, "espuma") + .1, (6.9, -.1, 4.6), (.4, .1, .8), 52), (t0(1) + .5, (4.9, 1.85, -.5), (-.2, 1.38, -.04), 43), (t1(1), (4.5, 1.8, -.2), (-.2, 1.4, -.04), 43),
      (tw(2, "apunta"), (4.5, 1.9, 1.2), (0, 1.3, .1), 43), (tw(2, "agua") + .1, (4.9, 1.5, 1.6), (0, .95, .12), 45), (T_GIRO - .15, (5.6, -1.7, 1.9), (.1, -1.25, 0), 48), (T_GIRO + .8, (4.7, -1.75, 1.8), (.1, -1.5, 0), 45),
      (T_GIRO + 1.5, (7.2, .3, 1.5), (.2, .1, 0), 47), (tw(3, "lleva") + .1, (5.0, 1.8, -.3), (-.2, 1.3, -.03), 43), (tw(3, "bombardear"), (4.6, 1.85, -.5), (-.2, 1.42, -.04), 43), (t1(3), (4.6, 1.85, .1), (-.1, 1.36, -.02), 43),
      (tw(4, "piedra"), (4.4, 1.8, .9), (0, 1.25, .06), 43), (t1(4), (4.5, 1.85, 1.0), (0, 1.25, .05), 43), (T_SUE - .1, (5.6, 2.0, 1.5), (0, .1, .1), 50), (T_TOC - .25, (7.9, 2.9, 1.5), (1.3, -2.1, 0), 62), (T_SAL, (8.3, 2.9, 1.5), (1.3, -1.8, 0), 62),
      (CUT1 + .2, (7.6, 2.6, 1.5), (.3, .4, 0), 56)]
def cam_A(t):
    p, l, f = catmull(KA, t); P = av_pos(t); P2 = [P[0], P[1] - .5 * (.10 * math.sin(t * 2.3)), P[2]]
    return add(P2, p), add(P2, l), f
# tramo B: lago
def mano_piedra(t):   # la lleva en la mano: la enseña, la echa atrás y la suelta en T_TIRA
    w = T_TIRA; K = [(w - 1.3, -.36, 1.39), (w - .74, -.35, 1.41), (w - .56, -.34, 1.39), (w - .46, -.68, 1.78), (w - .26, -.82, 1.65), (w - .16, -.83, 1.61), (w, -.70, 1.62)]
    if t <= K[0][0]: return [-.36, 1.39, .46]
    for (a, x0, y0), (b, x1, y1) in zip(K, K[1:]):
        if t <= b: u = (t - a) / (b - a); return [round(x0 + (x1 - x0) * u, 3), round(y0 + (y1 - y0) * u, 3), .46]
    return [-.70, 1.62, .46]
def piedra_p(t):
    PT = [(T_TIRA, [-.70, 1.62, .46]), (Q1, [-.12, .05, -3.4]), (Q2, [-.02, .05, -6.4]), (Q3, [.03, .05, -9.2]), (Q4, [.32, .05, -12.0]), (QF, [.5, .05, -14.6])]
    HG = [0, .62, .85, 1.05, .5]
    for i in range(5):
        (a, A), (b, B) = PT[i], PT[i + 1]
        if a <= t < b: u = (t - a) / (b - a); p = mix(A, B, u); p[1] += 4 * HG[i] * u * (1 - u); return p, i, u
    return (PT[0][1], 0, 0.) if t < T_TIRA else (PT[-1][1], 5, 1.)
KB = [(CUT1, (.55, 1.25, -4.5), (.05, 1.22, .5), 42), (T_TIRA, (.5, 1.15, -4.7), (.0, 1.15, .5), 42), (Q1, (.45, .8, -6.4), (-.1, .85, -1.), 42), (Q2, (.5, .55, -9.4), (-.05, .72, -3.), 38), (Q3 - .1, (.45, .42, -11.6), (.0, .62, -6.), 34), (Q3 + .7, (.6, .5, -12.6), (.0, .85, -6.), 33),
      (CUT2 + .1, (.9, .75, -15.2), (.05, 1.0, -7.), 32)]
YM = .36
def montanero(t):
    c = dict(who="mo", id="mo", foot=[0, YM, .55], look=[2, 4], shOp=.35); w = T_TIRA
    c.update(cara(t, [(0, "k_chulo"), (w - .35, "k_esfuerzo"), (w + .25, "k_sorpresa"), (Q1 + .15, "k_contento"), (Q3 - .2, "k_sorpresa"), (Q3 + .3, "k_contento")]))
    c['pose'] = pose(t, [(0, F1(200, -200), H(60, 330)), (w - .55, H(330, 60), H(330, -80)), (w - .12, F1(60, 40), H(330, 40)), (w + .25, H(260, 160), H(300, 60)), (Q1 + .1, F1(170, -260), F1(170, -260)), (Q2, H(260, -430), H(220, 40)), (Q3 + .15, H(280, -470), H(280, -470)), (Q4, H(200, -480), H(330, -260)), (Q4 + .3, H(330, -260), H(200, -480))])
    if w - .55 < t < w + .2: u = ss(w - .55, w - .15, t) - 1.8 * ss(w - .12, w + .1, t); c['lean'] = round(15 * u, 1); c['legIK'] = {"hip": [round(-34 * u, 1), 40], "kneeOut": .7}
    elif t > Q1: j = abs(math.sin((t - Q1) * 6.2)); k = ss(Q1, Q1 + .3, t); c['foot'] = [0, round(YM + .16 * j * k, 3), .55]; c['air'] = round(.16 * j * k, 3); c['look'] = [2, 8]
    return vida(c, t)
# tramo C
RX = -23.
def cb(t):   # la bomba en el tramo C (x negativo = lejos)
    K = [(R00 - 1.2, -260), (R00, -205), (R0, -165), (R01, -128), (R02, -96), (R1, -72), (R2, -48), (R3, -30.5), (T_CHO, -10.3)]; HT = [5, 5, 5.5, 6, 6.5, 7, 7.5, 8.6]
    if t >= T_CHO:
        u = t - T_CHO; y = 3.4 - 1.25 * u - .55 * max(0, u - .8) ** 2; return [-10.27 - .06 * abs(math.sin(u * 13)), max(-3.2, y), ZC + .9 * 0], 8, u
    for i in range(8):
        (a, A), (b, B) = K[i], K[i + 1]
        if a <= t < b:
            u = (t - a) / (b - a); yb = 3.4 if i == 7 else .4; y = .4 + (yb - .4) * u + 4 * HT[i] * u * (1 - u); return [A + (B - A) * u, y, ZC], i, u
    return [-300, .4, ZC], -1, 0
GI = -9.4
KC = [(CUT2, (-9.0, 7.75, 10.9), (-5.2, 7.18, 12.05), 48), (tw(8, "desayuna"), (-9.05, 7.7, 11.6), (-5.1, 7.2, 12.05), 45), (T_DUP + .05, (-10.8, 8.6, 11.4), (-5.2, 6.7, 11.8), 47), (T_SUB + .35, (-30.6, 2.0, 10.9), (-20.4, .9, 10.5), 50), (T_SUB + .95, (-30.6, .07, 10.6), (-20.4, -1.0, 10.4), 56),
      (T_ENR + .2, (-29.6, .05, 10.3), (-20.4, -1.05, 10.3), 56), (t1(9) - .1, (-29.2, .07, 10.1), (-20.4, -.9, 10.3), 56), (T_BMB[1] + .1, (-20.8, 7.0, 12.2), (-8.5, 6.6, 12.2), 40), (T_BMB[3], (-17.4, 8.0, 13.8), (-8., 6.6, 12.3), 40), (T_BMB[4] - .15, (-15.0, 8.3, 16.2), (-7.9, 6.9, 12.5), 42),
      (t0(11) + .3, (-8.2, 8.3, 18.2), (-8.1, 7.0, 12.2), 44), (tw(11, "saltando") + .5, (-3.8, 8.0, 14.0), (-11, 6.7, 11.9), 47), (tw(11, "hundirá"), (-3.6, 7.75, 12.7), (-12., 6.7, 12.0), 48), (t1(11), (-3.5, 7.75, 12.45), (-12., 6.7, 12.1), 48), (R3, (-3.6, 7.75, 12.3), (-12., 6.8, 12.2), 49),
      (tw(12, "nervioso"), (-4.0, 7.95, 12.9), (-9.5, 6.9, 12.2), 48), (T_ROMP + .15, (-4.9, 8.1, 13.4), (-9.0, 6.4, 12.15), 52), (T_CHO + .06, (-11.6, 9.0, 18.0), (-9.7, 5.0, 11.2), 54), (T_CHO + .8, (-14.8, 6.2, 15.6), (-9.8, 3.2, 10.8), 52), (T_PEG + .35, (-15.8, 3.2, 12.9), (-9.8, 2.0, 10.4), 52), (T_BOOM - 1.0, (-16.6, -1.0, 12.0), (-9.6, -1.5, 11.0), 48), (T_BOOM + .02, (-15.6, -1.5, 12.0), (-9.6, -1.75, 11.15), 45)]
EX = [-8., 0., 10.]
CAG = [-103., 0., 47.]     # donde cae el capitán
KD = [(T_BOOM + .03, (-104, 5.5, 60), (-10, 26, 12), 66), (T_BOOM + 1.3, (-111, 6.5, 60), (-10, 50, 12), 70), (T_CAI - .25, (-113, 6., 58), (-60, 30, 28), 66), (T_CAI + .45, (-109.5, 2.2, 51.5), (-101, 1.1, 46.2), 50), (T_TAZ2, (-107.6, 1.75, 49.4), (-102.4, .85, 46.7), 42), (t1(14) - .05, (-107.2, 1.8, 49.2), (-102.4, 1.0, 46.7), 42),
      (T_COP + .55, (-109.6, 4.4, 43.6), (-102.5, 5.2, 41.5), 46)]
def av2(t):   # vuelta del avión: hacia -x, pasa por encima del capitán
    x = -99.5 - 20. * (t - T_COP - .55) if t > T_COP + .55 else -99.5 + 34. * (T_COP + .55 - t)
    k = ss(T_COP + .55, T_COP + 1.2, t)
    return [x, 4.6 + 6 * (1 - ss(T_COP - 1.0, T_COP + .6, t)) + .12 * math.sin(t * 2.1), 41.5], [-.35 * (1 - ss(T_COP - .6, T_COP + .8, t)) + .04 * math.sin(t * 1.4), math.pi, .03 * math.sin(t * 1.8)]
KE = [(T_COP + .55, (10.1, -.2, -2.1), (3., .6, 0), 46), (tw(15, "serio"), (5.3, 1.85, -.3), (-.1, 1.0, .0), 43), (tw(15, "peces"), (4.7, 1.8, -.6), (-.2, 1.05, -.06), 41), (END + .3, (5.0, 1.85, -.3), (-.1, 1.05, 0), 42), (TOT, (6.6, 2.4, -.1), (-.4, 1.15, 0), 47)]
SHK = [(T_TOC, .05), (R3 + .05, .03), (T_CHO, .10), (T_BOOM, .9), (T_BOOM + .5, .5), (T_ROMP, .03), (T_CAI + .1, .06)] + [(x + .5, .035) for x in T_BMB]
def camara(t):
    dome = 0.
    if t < CUT1: p, l, f = cam_A(t); hh = .035
    elif t < CUT2: p, l, f = catmull(KB, t); hh = .012
    elif t < T_BOOM + .03: p, l, f = catmull(KC, t); hh = .02
    elif t < T_COP + .55: p, l, f = catmull(KD, t); hh = .05 if t < T_CAI else .02
    else:
        P, R = av2(t); lp, ll, f = catmull(KE, t); Y = [0, math.pi, 0]; p = L2W([P[0], P[1], P[2]], Y, lp); l = L2W([P[0], P[1], P[2]], Y, ll); hh = .03
    p = add(p, [N(t * .8, 1), N(t * .7, 2), N(t * .75, 3)], hh); l = add(l, [N(t * .6, 4), N(t * .65, 5), N(t * .6, 6)], hh * .5)
    a = sum(m * math.exp(-(t - q) * 5.5) for q, m in SHK if 0 <= t - q < .9)
    if a: d = [0, a * math.cos(t * 53), a * math.sin(t * 41)]; p = add(p, d); l = add(l, d, .4)
    if p[1] < 1.3 and CUT2 < t: dome = 1.3 if t < T_BOOM + .03 else 0
    return [round(x, 4) for x in p], [round(x, 4) for x in l], round(f, 3), dome

def capitan(t):
    c = dict(who="ca7", id="ca7", look=[0, 2], shOp=.4); TZ = lambda x, y: F1(x, y, prop="taza", ps=1.0)
    c.update(cara(t, [(0, "k_chulo"), (tw(8, "tranquilo"), "k_contento"), (T_DUP, "k_chulo"), (T_BMB[0], "k_contento"), (T_BMB[2], "k_chulo"), (t0(11), "k_sorpresa"), (tw(11, "ríe") - .2, "k_contento"), (tw(11, "llegar") + .2, "k_chulo"),
        (R1 + .15, "k_sorpresa"), (R2 + .1, "k_esfuerzo"), (R3 + .1, "k_sorpresa"), (tw(12, "nervioso"), "k_esfuerzo"), (T_TAZ - .1, "k_sorpresa"), (T_ROMP + .1, "k_rabia"), (T_CHO - .3, "k_sorpresa")]))
    w0, w1 = T_SUB + 1.0, T_ENR + .9   # se levanta y rodea la mesa hasta la sombrilla (nada de saltos)
    if w0 <= t < w1:
        u = ss(w0, w1, t); PT = [(-4.75, 12.05), (-5.3, 13.5), (-7.0, 13.6), (-7.75, 12.55)]; q = [sum(k * p[i] for k, p in zip(((1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3), PT)) for i in (0, 1)]
        c['foot'] = [round(q[0], 3), round(6 + .06 * abs(math.sin(t * 9)), 3), round(q[1], 3)]; c['lean'] = round(3 * math.sin(t * 9), 2); c['pose'] = {"L": F1(150, 60 * math.sin(t * 9)), "R": TZ(230, -60)}; return vida(c, t)
    if t < w0:   # desayuna detrás de la mesa
        c['foot'] = [-4.75, 6, 12.05]; b = tw(8, "desayuna"); c['pose'] = pose(t, [(0, H(60, 300), TZ(230, -60)), (CUT2 + .45, F1(120, 40), TZ(60, -245)), (b + .55, F1(230, -240), TZ(230, -60)), (T_DUP, H(200, 60), TZ(240, -120))])
        if CUT2 + .5 < t < b + .55: c['head'] = [0, -8, -7]
        return vida(c, t)
    x, z = -7.75, 12.55; c['foot'] = [x, 6, z]
    if t < t0(11) - .1:   # bajo el paraguas mientras llueven bombas
        c['pose'] = {"L": F1(150, -330), "R": TZ(230, -60)}; c['look'] = [0, -8]; j = max([0] + [math.exp(-(t - q - .5) * 6) for q in T_BMB if t > q + .5]); c['foot'][1] = round(6 + .10 * j, 3); return vida(c, t)
    mano = TZ(230, -60)
    if t < tw(12, "Pero") if False else t < R1:
        c['pose'] = pose(t, [(0, F1(150, -330), mano), (t0(11) + .1, F1(170, -330), mano), (tw(11, "ríe") - .15, F1(120, 200), mano), (tw(11, "Se"), F1(330, -120), mano), (tw(11, "antes"), F1(330, 60), mano), (t1(11) + .1, F1(100, 180), TZ(70, -240))]); c['look'] = [-14, 2]
        if t > tw(11, "ríe") - .15 and t < t1(11) + .1: risa(c, t); c['look'] = [-9, 2]; c.update(habla(t, 11, "Se"))
        return vida(c, t)
    n = ss(R1, tw(12, "nervioso"), t); sh = n * (3 + 5 * ss(R3, T_TAZ, t))
    c['look'] = [-14 + 14 * ss(R3 + .4, tw(12, "capitán") + .3, t), 2]
    tb = lambda x, y: TZ(x + sh * 2.2 * math.sin(t * 47), y + sh * 2.6 * math.cos(t * 39))
    if t < T_TAZ:
        c['pose'] = pose(t, [(0, F1(100, 180), TZ(70, -240)), (R1 + .1, F1(200, -260), TZ(230, -60)), (R2 + .1, F1(150, -400), TZ(230, -30)), (R3 + .1, F1(300, -200), TZ(230, -60)), (tw(12, "nervioso") - .2, F1(150, -60), TZ(200, -110))]); c['pose']['R'] = tb(*c['pose']['R']['d'])
    else: c['pose'] = pose(t, [(0, F1(150, -60), H(200, -110)), (T_TAZ + .12, H(300, -140), H(330, -40)), (T_ROMP + .1, F1(130, -430), F1(130, -430)), (T_CHO - .3, H(300, -330), H(300, -330))])
    c['head'] = [round(sh * 1.2 * math.sin(t * 43), 1), 0, round(sh * .5 * math.sin(t * 37), 1)]
    for q in (R1, R2, R3): c['foot'][1] += .16 * bump(q, q + .28, t)
    c['foot'][1] = round(c['foot'][1], 3); c['air'] = round(c['foot'][1] - 6, 3)
    return vida(c, t)
MANO = [-7.6, 7.05, 11.85]
def _bxz(k):   # dónde cae cada bomba: cruza el plano a un lado del capitán, entre la cámara y el costado del barco
    p, l, f = catmull(KC, T_BMB[k] + .22); d = [l[0] - p[0], l[2] - p[2]]; n = math.hypot(*d); d = [d[0] / n, d[1] / n]; r = [-d[1], d[0]]
    a = [-.62, .66, -.66, .70, -.70][k] * math.tan(math.radians(f / 2)) * 1080 / 1920; X = [-12.2, -11.6, -11.3, -10.9, -10.7][k]; D = (X - p[0]) / (d[0] + r[0] * a); return round(X, 2), round(p[2] + D * (d[1] + r[1] * a), 2)
BXZ = [_bxz(k) for k in range(5)]
def camarero(t):
    if t > T_BOOM: return None
    c = dict(who="cw", id="cw", look=[-8, 6], shOp=.4)
    c.update(cara(t, [(0, "k_contento"), (T_BMB[0], "k_sorpresa"), (t0(11), "k_chulo"), (tw(11, "ríe"), "k_contento"), (R2, "k_sorpresa")]))
    c['pose'] = pose(t, [(0, H(40, 380), F1(200, 0)), (tw(8, "desayuna") + .3, H(40, 380), F1(220, -160)), (T_DUP, H(60, 380), F1(180, -40)), (R2, H(260, -420), H(260, -420))]); c['foot'] = [-3.4, 6, 10.55]
    return vida(c, t)
def marinero(t):
    if T_DUP < t < T_BMB[3]:   # en la balsa, orgulloso de su red
        c = dict(who="mr", id="mr", foot=[-20.5, round(.38 + .06 * math.sin(t * 1.7), 3), 10.35], look=[-4, 6]); c.update(cara(t, [(0, "k_chulo"), (T_ENR - .1, "k_contento"), (T_BMB[0], "k_sorpresa")]))
        c['pose'] = pose(t, [(0, H(180, 120), H(180, 120)), (T_SUB + .5, F1(300, 200), H(170, 130)), (T_ENR, F1(300, 230), F1(210, -330)), (t1(9), H(170, 130), H(170, 130)), (T_BMB[0], F1(120, -480), F1(120, -480))])
        if T_ENR < t < T_BMB[0]: risa(c, t, .7)
        return vida(c, t)
    if T_CHO < t < T_BOOM + .03:   # asomado al ojo de buey, bajo el agua
        d = T_BOOM - 1.0; c = dict(who="mr", id="mr2", noShadow=1, foot=[-8.95, -3.30, 12.0], look=[8, 0], noCast=True, sinP=1, zBias=.12, H=1.75); c.update(cara(t, [(0, "k_chulo"), (d + .1, "k_sorpresa")]))
        c['pose'] = pose(t, [(0, H(60, 300), H(60, 300)), (d + .15, F1(190, -230), F1(190, -230))]); c['foot'][1] = round(-3.30 + .10 * bump(d, d + .3, t), 3); return vida(c, t)
    return None
def capi_vuela(t):   # sale despedido y cae al agua; luego busca la taza
    a, b = T_BOOM + .55, T_CAI; c = dict(who="ca7", id="ca7", noCast=True)
    if t < a: return None
    if t < b:
        u = lin(a, b, t); p = mix([-14, -20, 14], CAG, u); p[1] += 4 * 30 * u * (1 - u) + 1.2 * (1 - u); c.update(face="k_sorpresa", foot=[round(x, 3) for x in p], rot=round(-760 * (1 - u) ** 1.2 + 20 * 0, 1), look=[0, 0], talk=round(.6 + .4 * abs(math.sin(t * 16)), 2), H=round(1.88 + 11 * (1 - u) ** .8, 3))
        w = 60 * math.sin(t * 22); c['pose'] = {"L": H(330, -200 + w), "R": H(330, -200 - w)}; c['legIK'] = {"L": [-120, -60 + w * .6], "R": [120, -60 - w * .6], "hip": [0, 0], "kneeOut": .5}; return c
    k = t - b; y = -1.12 - 1.1 * math.exp(-k * 4.5) * math.cos(k * 7) * (1 if k > .05 else 1) + .07 * math.sin(t * 2.1)
    c['foot'] = [CAG[0], round(y, 3), CAG[2]]; c['rot'] = round(4 * math.sin(t * 1.9), 2); d = tw(14, "buscando"); c.update(cara(t, [(0, "k_sorpresa"), (d - .3, "k_esfuerzo"), (T_TAZ2 + .1, "k_sorpresa"), (T_TAZ2 + .55, "k_rabia")]))
    c['pose'] = pose(t, [(0, H(330, -260), H(330, -260)), (d - .5, F1(120, -430), H(330, -60)), (d - .1, H(320, 20), F1(120, -430)), (d + .3, F1(250, -20), F1(250, -20)), (T_TAZ2 + .15, H(300, -330), H(300, -330)), (T_TAZ2 + .6, F1(130, -470), F1(130, -470))]); c['look'] = [round(15 * math.sin((t - d) * 3.4), 1) if t < T_TAZ2 else 0, 6 if t < T_TAZ2 else -14]
    return vida(c, t)
def pareja_fin(t):
    P, R = av2(t); out = []
    c = dict(who="pi", id="pi", foot=L2W(P, R, FP), noCast=True, sinP=1, look=[10, 0]); c.update(cara(t, [(0, "k_contento"), (T_COP + .6, "k_chulo"), (t1(15), "k_contento")]))
    c['pose'] = pose(t, [(0, H(280, -420), F1(80, 60)), (tw(15, "serio"), F1(70, 20), F1(80, 60)), (tw(15, "Bueno") + .3, F1(70, 20), F1(150, -330)), (tw(15, "peces"), F1(70, 20), F1(80, 60)), (END + .25, F1(140, -440), F1(80, 60))])
    if t > END + .2: risa(c, t, .8)
    out.append(vida(c, t))
    c = dict(who="cp", id="cp", foot=L2W(P, R, FC), noCast=True, sinP=1, look=[-3, 4]); c.update(cara(t, [(0, "k_sorpresa"), (tw(15, "copiloto"), "k_chulo"), (END + .55, "k_contento")])); c.update(habla(t, 15, "Bueno"))
    c['pose'] = {"L": F1(-20, 40), "R": F1(-20, 40)}; c['head'] = [0, 0, round(5 * bump(tw(15, "Bueno"), tw(15, "peces"), t), 2)]; out.append(vida(c, t)); return out
def pez_fin(t):
    P, R = av2(t); q = L2W(P, R, [FC[0] + 1.0, FC[1] + .92, FC[2]]); s = 1.25; b = .05 * abs(math.sin(t * 8))
    return [dict(k="pez", p=add(q, [-.12, .12 + b, .05]), r=[.15 * math.sin(t * 11), math.pi + .55, .16 * math.sin(t * 13)], s=s)]

def state(t):
    p, l, f, dome = camara(t); s = dict(p=p, l=l, fov=f, t=round(t, 4), dome=dome, w="fiordo"); ch = []; o3 = []; fx = []; spl = []; got = []
    if t < CUT1:
        P, R = av_pos(t), av_rot(t); s['av'] = dict(p=[round(x, 4) for x in P], r=R, wash=round(cl(1 - (P[1] - 3.4) / 2.2), 3)); s['bo'] = bomba(t); s['foco'] = P; s['somb'] = 11; s['noShipFoam'] = 1
        if t < 5.: s['sh'] = dict(p=[-215, 0, 0], sinRed=1)
        ch = [vida(piloto(t, P, R), t), vida(copiloto(t, P, R), t)]; o3 = pez(t); q = bomba(T_TOC)['p']; spl = [dict(p=[bomba(T_TOC + .12)['p'][0], 0, ZC], u=t - T_TOC, s=1.35, T=1.7, dx=1.2)]
        q = bomba(T_SAL)['p']; spl.append(dict(p=[q[0], 0, ZC], u=t - T_SAL, s=1.7, T=1.9, dx=1.0, col=.5))
        if t > T_SAL: B = s['bo']['p']; got = [dict(p=add(B, [-.5 - .5 * k - .3 * math.sin(k * 5), -.25 * k + .5 * math.sin(k * 7 + t * 9), .7 * math.sin(k * 3.3)]), v=[8, 3, 0], s=.09 + .05 * (k % 3)) for k in range(16)]
        if T_PEZ - .05 < t < T_PEZ + .45: u = t - T_PEZ; q = L2W(P, R, [FC[0] + .4, FC[1] + 1.95, FC[2]]); got += [dict(p=add(q, [.1, 2.6 * u - 6 * u * u + .1, (k - 5) * .32 * u * 2]), v=[0, 2.6 - 12 * u, (k - 5) * .5], s=.035) for k in range(11) if u > 0]
        if t1(1) + .3 > t > t0(1): got += [dict(p=L2W(P, R, [FC[0] + .5 + ((t * 1.7 + k * .37) % 1) * 1.2, FC[1] + .95 + .3 * math.sin(k * 5) - ((t * 1.7 + k * .37) % 1) ** 2 * .5, FC[2] + .5 * math.sin(k * 3.1) * ((t * 1.7 + k * .37) % 1)]), v=[2, .5, 0], s=.018) for k in range(9) if habla(t, 1, "Sube")]
    elif t < CUT2:
        s['w'] = "lago"; ch = [montanero(t)]; pp, i, u = piedra_p(t); s['foco'] = [0, .5, -1]; s['somb'] = 13
        if t < T_TIRA: ch[0]['reach'] = None; del ch[0]['reach']; 
        o3 = [dict(k="piedra", p=pp, r=[round(.28 * math.cos(math.pi * u) - .1, 3), round(t * 21, 3), 0], s=round(.85 - .42 * ss(T_TIRA, Q3, t), 3))] if t >= T_TIRA else [dict(k="piedra", p=mano_piedra(t), r=[-.5, .3, .1], s=.85)]
        s['piedra_mano'] = t < T_TIRA
        for q in (Q1, Q2, Q3, Q4): z = piedra_p(q)[0]; spl.append(dict(p=[z[0], 0, z[2] + .1], u=(t - q) * (.8 if q != Q3 else .55), s=.17 if q != Q3 else .23, T=.95, F=2.6, col=.55))
        if i and t < QF: got = [dict(p=add(pp, [.12 * math.sin(k * 4), -.10 - .07 * k + .05 * math.sin(k + t * 8), .18 + .14 * k]), v=[0, 1, -3], s=.016 + .008 * (k % 3)) for k in range(7)]
    elif t < T_BOOM + .03:
        s['foco'] = [-8, 6, 12] if (t < T_DUP + .5 or t > t0(11) - 1.5) else [-15, 3, 11]; s['somb'] = 15 if t < T_DUP + .5 else 20
        ch = [c for c in (capitan(t), camarero(t), marinero(t)) if c]
        if t > T_CHO + .3: ch = [c for c in ch if c['id'] != 'cw']
        for k in range(9): a = t * 1.1 + k * .7; o3.append(dict(k="sardina", p=[-25.2 + .9 * math.sin(a * .7 + k), -1.6 - .32 * (k % 5) + .15 * math.sin(a * 2), 6.0 + (a * 1.6) % 9], r=[0, -math.pi / 2 + .3 * math.sin(a * 3), 0], s=1.15)) if T_DUP < t < T_BMB[2] else None
        # bombas desde arriba
        for k, q in enumerate(T_BMB):
            X, Z = BXZ[k]; u = t - q
            if -.45 < u < .5: o3.append(dict(k="bombita", p=[X, .3 + 22 * (.5 - u), Z], r=[0, 0, .06 * math.sin(t * 20 + k)], s=1.5))
            spl.append(dict(p=[X, 0, Z], u=u - .5, s=1.05, T=1.1, col=.95))
        if T_BMB[0] - .5 < t < t0(11) + .15: v = ss(t0(11) - .15, t0(11) + .15, t); o3.append(dict(k="paraguas", p=[-8.0 - 5 * v, 8.35 + 2.5 * v, 12.15 + 2 * v], r=[.08 * math.sin(t * 5), t * 1.2, .06 + v], s=1.05))
        # la bomba viene botando
        if t > R00 - 1.: q, i, u = cb(t); s['bo'] = dict(p=[round(x, 3) for x in q], a=round(giro(t) if t < T_CHO else giro(T_CHO) + 13 * (t - T_CHO), 3))
        for q in (R00, R0, R01, R02, R1, R2, R3): spl.append(dict(p=[cb(q + .001)[0][0], 0, ZC], u=t - q, s=2.7 if q < R1 else 3.0, T=1.5, dx=1.4))
        # avión que pasa por encima
        a = tw(11, "antes") - .1
        if a - 2.5 < t < R1 + 1.2: x = -30 + 58 * (t - R1 + .2); s['av'] = dict(p=[round(x, 2), 17 + .0 * t, 7.], r=[.12, 0, .06], sinH=0, wash=0)
        if T_TAZ < t < T_ROMP: u = t - T_TAZ; o3.append(dict(k="taza", p=[MANO[0] + .15 * u, MANO[1] + .5 * u - 5.0 * u * u * .72 + .0, MANO[2] - .1 * u], r=[u * 7, 0, u * 9], s=1.0))
        if T_ROMP <= t < T_ROMP + .8:
            u = t - T_ROMP; got += [dict(p=[MANO[0] + .1 + 1.5 * u * math.cos(k * .9), max(6.03, 6.05 + (2.2 + k % 3) * u - 7 * u * u), MANO[2] - .06 + 1.5 * u * math.sin(k * .9)], v=[math.cos(k), 1, math.sin(k * 2)], s=.045 + .02 * (k % 3), c=['#ffffff', '#3a8cf0', '#ffffff', '#6a3410'][k % 4]) for k in range(16)]
        if t > T_CHO:
            q, i, u = cb(t); spl.append(dict(p=[-10.6, 0, ZC], u=t - T_CHO - 1.95, s=1.7, T=1.4, dx=-1.))
            if u < .5: fx.append(dict(t="estrella", p=[-10.6, 3.6, ZC], r=round(210 * math.sin(math.pi * lin(-.05, .5, u)) + 20, 1), a=round(1 - ss(.32, .5, u), 3)))
            if q[1] > -.2: got += [dict(p=add(q, [-.15 - .6 * w, .8 + 2.6 * w * math.sin(k * 1.3) + 1.2 * w - 3 * w * w, (k % 7 - 3) * .5 * w]), v=[-1, 3 - 6 * w, (k % 7 - 3)], s=.05, c=['#ffd23a', '#fff6c0', '#ff8a1e'][k % 3]) for k in range(36) for w in [(t * 2.3 + k * .377) % 1]]
            else: got += [dict(p=add(q, [-.4 - .5 * w + .3 * math.sin(k * 2.), .5 + 2.6 * w, .9 * math.sin(k * 1.7) + .15 * math.sin(t * 9 + k)]), v=[0, .1, 0], s=.04 + .05 * (k % 3) / 2, c='#c8f8ff') for k in range(46) for w in [(t * 1.1 + k * .377) % 1]]
        if t > T_BOOM - .28: u = ss(T_BOOM - .28, T_BOOM + .02, t); fx.append(dict(t="flash", a=round(u, 3)))
    else:
        u = t - T_BOOM; s['ho'] = dict(u=round(u * .95 + .12, 3), p=[-6, 0, 10], s=1.0); s['foco'] = [-104, 2, 47]; s['somb'] = 9; s['warm'] = round(.55 * math.exp(-u * 1.1), 3); s['noShipFoam'] = 1
        k = ss(.1, 3.2, u); s['sh'] = dict(p=[4 * k, round(16 * bump(0, 1.6, u) - 7 * ss(1.4, 4.5, u) - 9 * ss(4.5, 11, u), 3), -14 * k], r=[round(-.30 * bump(0, 1.4, u) - .62 * ss(1.0, 4.0, u), 4), 0, round(-.35 * bump(0, 1.8, u) + .16 * k, 4)], sinDes=1, sinRed=1 if u > .2 else 0)
        spl = [dict(p=[-10, 0, 10], u=u, s=17, T=3.4, F=6, col=.4)]; s['foam'] = [[-8, 10, round(34 * u + 8, 2), round(cl(1 - u / 4.5), 3)], [-8, 10, round(22 * u + 4, 2), round(cl(1 - u / 5), 3)]]
        c = capi_vuela(t); ch = [c] if c and t < T_COP + 1.6 else []
        spl.append(dict(p=[CAG[0], 0, CAG[2]], u=t - T_CAI, s=.95, T=1.4))
        if t > T_CAI + .4: w = .07 * math.sin(t * 2.1); s['foam'].append([CAG[0], CAG[2], round(.75 + .1 * math.sin(t * 3), 3), .9]); o3.append(dict(k="mesita", p=[CAG[0] - 6.5, .12 + w, CAG[2] - 5.0], r=[.08 * math.sin(t * 1.6), t * .3, .1 * math.sin(t * 1.9)], s=1))
        if t > T_CAI + .3 and t < T_COP + 1.6:   # la taza cae del cielo y se le queda en la gorra
            top = [CAG[0] - .25, c['foot'][1] + 2.50, CAG[2] + .22] if c else [0, 0, 0]
            if t < T_TAZ2: v = T_TAZ2 - t; o3.append(dict(k="taza", p=[top[0], top[1] + 9 * v + 3 * v * v, top[2]], r=[v * 9, 0, v * 7], s=1.5)) if v < 1.1 else None
            else: v = t - T_TAZ2; o3.append(dict(k="taza", p=add(top, [0, .22 * abs(math.sin(v * 9)) * math.exp(-v * 4), 0]), r=[0, .4, .12 * math.sin(t * 3)], s=1.5)); fx += [dict(t="chispa", p=top, r=round(46 * (1 - v / .25), 1))] if v < .25 else []
        if u < .42: fx.append(dict(t="flash", a=round(1 - ss(.10, .42, u), 3)))
        if t > T_COP - 1.6:
            P, R = av2(t); s['av'] = dict(p=[round(x, 4) for x in P], r=R, wash=0, sinH=0)
            if t > T_COP - .3: ch += pareja_fin(t); o3 += pez_fin(t)
            if t > T_COP + .5: s['foco'] = P; s['somb'] = 11
    s.pop('piedra_mano', None); s.update(chars=ch, o3=[o for o in o3 if o], fx=fx, spl=[e for e in spl if e['u'] >= 0 and e['u'] < 4], gotas=got); s['idx'] = round(t * FPS)
    for e in s['spl']: e['u'] = round(e['u'], 4)
    return s

if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else 'plan'
    if m == 'plan':
        print('TOT', TOT, 'cortes', CORTES, 'palabras', len(WORDS))
        for i in range(16): print(i, round(t0(i), 2), round(t1(i), 2), GUION[i][:60])
        print({k: round(v, 2) for k, v in globals().items() if k[:2] in ('T_', 'R0', 'R1', 'R2', 'R3', 'Q1', 'Q2', 'Q3', 'Q4') and isinstance(v, float)})
    elif m == 'words': json.dump(WORDS, sys.stdout, ensure_ascii=False)
    else:
        if m == 'frames': ts = [k / FPS for k in range(int(TOT * FPS))]
        elif m == 'key': d = 1 / float(sys.argv[2]); ts = [round(k * d * FPS) / FPS for k in range(int(TOT / d))]
        elif m == 'lista': ts = [round(float(x) * FPS) / FPS for x in sys.argv[2].split(',')]
        else: a, b = float(sys.argv[2]), float(sys.argv[3]); st = int(sys.argv[4]) if len(sys.argv) > 4 else 1; ts = [k / FPS for k in range(round(a * FPS), round(b * FPS), st)]
        json.dump([state(t) for t in ts], sys.stdout, separators=(',', ':'))
