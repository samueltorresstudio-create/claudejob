"""87 v4 · TRAMO 5 (51,4–57,5 s) EFECTO ESPECIAL: choca contra el costado, el giro la pega al casco, baja rodando y EXPLOTA bajo el agua, donde no hay blindaje.
El barco pega un salto, se ve el boquete y el capitán sale volando sin gorra. SIN CORTES (la espuma tapa la entrada y la salida del agua).
  python3 clip87n.py salida.json [T,T,…]"""
import sys, json, math, os, random
_A = sys.argv[1:]; sys.argv = [sys.argv[0]]; sys.path.insert(0, os.path.dirname(os.path.realpath(__file__))); import clip87m as M
V, Q, D = M.V, M.Q, M.D; ss, lin, cl, N, tw = M.ss, M.lin, M.cl, M.N, M.tw; mix = V.mix
T0 = M.I1 / 30; T1 = V.T_CAI + .10; I0, I1 = M.I1, int(round(T1 * 30))
H1 = tw(13, "contra") + .02; H2 = tw(13, "costado") + .06; PEG = tw(13, "giro"); AGU = tw(13, "casco") + .12; ING = AGU + .10; B = V.T_BOOM; SAL = B + .50; BO = B + .44; Z = -2.72
XS = [(5.32, -1.35), (4.7, -1.33), (3, -1.25), (1.2, -1.17), (.42, -1.13), (-2, -.85), (-5, .25), (-7, 3.65)]
def xs(y):
    for a, b in zip(XS, XS[1:]):
        if y >= b[0] or b is XS[-1]: return a[1] + (b[1] - a[1]) * (a[0] - y) / (a[0] - b[0])
def piel(y): return xs(y) - .24 * (ss(.62, .30, y) if y >= .30 else ss(-1.12, -.80, y))
def her(K, t, g): Q.K = K; return Q.her(t, g)
# ---- bomba: golpe, rebote, vuelve por el giro y baja rodando ----
BY = [(H1, 3.35), ((H1 + H2) / 2, 3.80), (H2, 3.52), (PEG, 3.30), (PEG + .45, 2.35), (AGU, .0), (AGU + .30, -.95), (B - .22, -1.92), (B + 1, -2.0)]
def bomba(T):
    if T < H1: a = M.bomba(T0 - .02); u = lin(T0 - .02, H1, T); return [mix(a[0], xs(3.35) - .44, u), mix(a[1], 3.35, u ** 1.15), mix(a[2], Z, u)]
    if T >= B: return None
    y = her(BY, T, lambda q: q[1]); x = piel(y) - .43
    if T < H2: x -= .95 * 4 * lin(H1, H2, T) * (1 - lin(H1, H2, T))
    elif T < H2 + .26: u = lin(H2, H2 + .26, T); x -= .16 * 4 * u * (1 - u)
    if T > PEG: x -= .015 * abs(math.sin(T * 34)) * (T < AGU)
    return [x, y, Z + .04 * math.sin(T * 5) * (T > H1)]
_W = [0.]
for _i in range(1, 7 * 240): _t = T0 + _i / 240; _W.append(_W[-1] + (3.5 + 17 * ss(H1, H1 + .3, _t) - 13 * ss(AGU, B, _t)) / 240)
def giro(T): return M.tau(T0) * 15 + _W[min(len(_W) - 1, max(0, int((T - T0) * 240)))]
# ---- barco: tiembla con los golpes, salta con la explosión y queda escorado enseñando la panza ----
def nave(T):
    dy = rz = rx = 0.
    for h, a in ((H1, 1.), (H2, .55)):
        if T > h: u = T - h; e = math.exp(-u * 5.5); dy += .10 * a * e * math.sin(u * 24); rz += .014 * a * e * math.sin(u * 21)
    if T > BO:
        u = T - BO; g = ss(.0, .50, u); dy += 5.2 * g * (1 - ss(.55, 1.35, u)) + 2.35 * ss(.55, 1.35, u) + .22 * math.sin(u * 4.2) * ss(1.2, 2, u); rz -= .17 * g + .05 * math.sin(u * 3.4) * ss(.6, 1.4, u); rx += .05 * math.sin(u * 2.8) * g; dy += .12 * math.exp(-u * 4) * math.sin(u * 50)
    return [dy, rz, rx]
def enbarco(p, T):
    dy, rz, rx = nave(T); x, y, z = p[0] - 4, p[1], p[2]; x, y = x * math.cos(rz) - y * math.sin(rz), x * math.sin(rz) + y * math.cos(rz); y, z = y * math.cos(rx) - z * math.sin(rx), y * math.sin(rx) + z * math.cos(rx); return [x + 4, y + dy, z]
# ---- cámara ----
_p, _l, _f = M.cam(T0); _p0, _l0, _ = M.cam(T0 - .1); _p, _l = list(_p), list(_l)
K = [(T0 - .1, _p0, _l0, _f), (T0, _p, _l, _f), (T0 + .17, [1.1, D + 1.72, 3.7], [-1.35, D + .75, -1.35], 55), (H1 - .03, [-5.6, D + .95, 3.6], [-1.3, 4.85, -1.70], 57), (H1 + .25, [-7.2, D + .55, 2.2], [-1.3, 4.80, -2.05], 57), (H2, [-7.7, 5.45, 1.2], [-1.3, 4.70, -2.30], 56), (PEG, [-7.6, 5.0, .7], [-1.3, 4.70, -2.40], 54), (PEG + .45, [-7.6, 3.9, .4], [-1.3, 4.20, -2.45], 56), (AGU - .10, [-7.5, 1.35, .2], [-1.4, 3.35, -2.50], 62), (ING, [-7.0, -.02, .2], [-1.5, -.4, -2.5], 56), (ING + .26, [-6.0, -1.35, .10], [-1.45, -1.35, -2.55], 51), (B - .05, [-5.0, -1.80, -.55], [-1.3, -1.85, -2.70], 46), (B + .08, [-6.2, -1.95, -.10], [-1.3, -1.75, -2.70], 58), (B + .32, [-7.6, -1.75, .9], [-1.9, -1.2, -2.70], 64), (SAL - .02, [-9.0, -.05, 2.2], [-2.6, 1.6, -2.6], 64), (SAL + .02, [-9.5, .55, 2.6], [-2.9, 2.0, -2.5], 64),
     (BO + .30, [-12.4, 1.5, 5.6], [-3.6, 4.6, -1.8], 64), (BO + .62, [-15.2, 2.2, 8.4], [-4.4, 7.6, -.9], 66), (BO + 1.05, [-16.2, 2.5, 9.6], [-5.2, 7.6, -.2], 64), (BO + 1.5, [-16.3, 2.6, 9.7], [-6.0, 5.0, .4], 60), (BO + 1.95, [-16.0, 2.5, 9.5], [-6.6, 2.9, .9], 58), (T1 + .3, [-15.8, 2.4, 9.3], [-6.9, 2.2, 1.2], 57)]
def cam(T): return [her(K, T, lambda q: q[1][n]) for n in range(3)], [her(K, T, lambda q: q[2][n]) for n in range(3)], her(K, T, lambda q: q[3])
def ola(T):
    for c, d in ((ING, .46), (SAL, .30)):
        u = (T - (c - d * .43)) / d
        if 0 <= u <= 1: return dict(t='ola', a=round(-420 + 4400 * u, 1), b=round(-420 + 4400 * u - (2250 if d > .4 else 1750), 1), k=round(T * 9, 2), **({} if d > .4 else {'vert': 1}))
# ---- personajes ----
sk, sw = M.SK[-1], M.SR['cw'][-1]; BAR = lambda a, z=.30: [a, 1.16, z]
KA = [(T0, dict(lean=sk['lean'], h=list(sk['head']), L=list(sk['L']), R=list(sk['R']), lk=[-15, 2], f='k_sorpresa')), (H1 + .04, dict(lean=-9, h=[-10, -26, -12], L=[-.70, 2.05, .2], R=[.72, 2.10, .2], lk=[0, 10])), (H1 + .34, dict(lean=5, h=[4, 6, 6], L=BAR(-.42), R=BAR(.44), lk=[6, 14])), (H2 + .04, dict(lean=-5, h=[-6, -20, -8], L=[-.60, 1.75, .2], R=BAR(.44))), (H2 + .26, dict(lean=7, h=[10, 16, 9], L=BAR(-.40), R=BAR(.46), lk=[8, 15])),
      (PEG, dict(lean=4, h=[6, 22, 6], lk=[6, 15])), (PEG + .30, dict(lean=9, h=[14, 24, 11], lk=[8, 15])), (AGU - .34, dict(lean=-3, h=[-2, -14, -4], L=[-.30, 1.95, .28], R=BAR(.44), lk=[0, 4], f='k_contento'))]
KW = [(T0, dict(lean=sw['lean'], h=list(sw['head']), L=list(sw['L']), R=list(sw['R']), lk=[-14, 8], f='k_esfuerzo')), (H1 + .06, dict(lean=8, h=[8, -22, 11], L=[-.42, 2.25, .3], R=[.60, 1.95, .2], lk=[0, 10], f='k_sorpresa')), (H1 + .40, dict(lean=-5, h=[-6, 4, -6], L=[-.52, 1.95, .3], R=BAR(.40), lk=[-6, 14])), (H2 + .06, dict(lean=6, h=[6, -18, 8], L=[-.46, 2.30, .3])), (H2 + .30, dict(lean=-6, h=[-10, 14, -8], L=[-.55, 1.90, .3], lk=[-8, 15])), (PEG + .25, dict(lean=-9, h=[-14, 20, -10])), (AGU - .26, dict(lean=2, h=[2, -10, 4], lk=[4, 4], f='k_contento'))]
SA, SW = Q.quieto(KA, 0., 3., T1 - T0, T0), Q.quieto(KW, 0., 5., T1 - T0, T0)
def salto(T, s=0.): return sum(a * max(0, math.sin(math.pi * lin(h + .03 + s, h + .33 + s, T))) for h, a in ((H1, .30), (H2, .13)))
VU = [(BO + .04, [-.95, D + 1.0, -1.3]), (BO + .32, [-3.2, 9.6, .8]), (BO + .62, [-7.2, 11.4, 3.7]), (BO + .95, [-10.6, 9.0, 5.9]), (BO + 1.25, [-12.2, 6.2, 6.7]), (BO + 1.60, [-12.5, 4.1, 6.7]), (V.T_CAI, [-12.4, .1, 6.4]), (V.T_CAI + .4, [-12.4, -6.5, 6.4])]
def vuelo(T): return [her(VU, T, lambda q: q[1][n]) for n in range(3)]
def figura(who, T, p):
    A = who == 'ca7'; ks, S = (KA, SA) if A else (KW, SW); s = S[min(len(S) - 1, int(round((T - T0) * 30)))]; k = s['k']; fc = [(a, d['f']) for a, d in ks if 'f' in d]
    f0 = [-.55, D, 0.] if A else [-.30, D, -2.05]; f1 = [-.80, D, -1.62] if A else [-.80, D, -3.35]; w = ss(T0 + .12, H2 - .05, T); j = salto(T, 0 if A else .04); ft = enbarco([mix(f0[0], f1[0], w), D, mix(f0[2], f1[2], w)], T); hd = list(s['head']); ln = s['lean']; o = dict(who=who, id=who, squash=s['sq'], look=k['lk'], wt=round(T + (0 if A else 5), 3), zBias=.12)
    tb = .5 * ss(PEG, PEG + .2, T) * (1 - ss(AGU - .3, AGU - .1, T)); hd = [hd[0] + 6 * tb * math.sin(T * 61), hd[1] + 4 * tb * math.sin(T * 47), hd[2]]
    if A and T > BO + .04:      # sale volando, dando vueltas, sin gorra
        u = T - BO; a = 40 + 420 * u - 150 * ss(.8, 1.5, u) * (u - .8 if u > .8 else 0); fl = math.sin(T * 17); o.update(foot=[round(x, 4) for x in vuelo(T)], pivot=[595, 1300], rot=round(-a, 2), noCast=True, noHat=True, lean=0, head=[0, -8, round(8 * fl, 1)], look=[round(8 * math.sin(T * 7), 1), 4], zBias=6, vol=1, legIK=dict(L=[-150 - 60 * fl, -60 - 60 * fl], R=[170 - 60 * fl, -40 + 70 * fl], hip=[0, 20], kneeOut=.5),
            pose={n: dict(d=[150 + 70 * e * fl, -430 - 90 * fl * e], hand='fist', front=1) for n, e in (('L', 1), ('R', -1))}, talk=round(.75 + .25 * abs(math.sin(T * 19)), 2), face='k_sorpresa'); return o
    if not A and T > BO: ln = 9 * math.sin((T - BO) * 9); hd = [0, -14, round(10 * math.sin(T * 13), 1)]; fc = [(T0, 'k_sorpresa')]
    ft[1] += j; F = M.base(p, ft); L, R = list(s['L']), list(s['R'])
    if not A and T > BO: L, R = [-.40 + .1 * math.sin(T * 9), 2.35, .3], [.62, 2.0 + .25 * math.sin(T * 15), .2]
    o.update(foot=[round(x, 4) for x in ft], air=round(j, 4), lean=round(ln, 2), head=[round(x, 1) for x in hd], autoRot=1, reach=dict(L=[round(x, 4) for x in F(L)], R=[round(x, 4) for x in F(R)]), armLen={n: round(300 + 130 * ss(1.75, 2.2, h[1]) + 60 * ss(2.3, 2.7, h[1])) for n, h in (('L', L), ('R', R))}, pose={n: dict(d=[60, -560] if h[1] > 1.75 else [140, -120 if h[1] > 1.1 else 160], hand='fist', front=1) for n, h in (('L', L), ('R', R))}); o.update(V.cara(T, fc))
    if not A: o['pose']['L'].update(prop='bandeja', ps=1.25)
    return o
def gorra(T):
    if T <= BO + .04: return None
    u = T - BO; p = [-.95 - 4.6 * u + .35 * u * u, D + 2.0 + 14.0 * u - 5.6 * u * u, .1 - .6 * u]; return dict(hatOf='ca7', who='ca7', id='gorra', foot=[round(x, 4) for x in p], rot=round(330 * u, 1), zBias=6, noCast=True)
# ---- chispas del roce y agua ----
def chispas(T):
    P = []; r = random.Random(11)
    for i in range(520):
        if i < 90: t0 = H1; n = 2.2
        elif i < 150: t0 = H2; n = 1.4
        else: t0 = H2 + .2 + r.random() ** .8 * (AGU - H2 - .2); n = 1.
        u = T - t0; L = r.uniform(.25, .62); a, v, w = r.uniform(-1, 1), r.uniform(.8, 3.6) * n, r.uniform(-.4, 1.6) * n; q = r.uniform(.016, .036) * (1.25 if i < 150 else 1)
        if 0 <= u < L:
            b = bomba(t0); y = b[1] + .15 + w * 1.6 * u - 4.9 * u * u
            if y > 0: P.append([round(x, 3) for x in (xs(b[1]) - .10 - v * u, y, b[2] + a * (.55 + 1.6 * n * u), q * (1 - u / L) ** .5, -v, w * 1.6 - 9.8 * u, a * 1.6 * n)])
    return P
def burbujas(T):
    P = []; r = random.Random(5)
    for i in range(170):
        t0 = ING - .35 + r.random() * (B - ING + .30); u = T - t0 if T < B else -1; L = r.uniform(.4, .9); b = bomba(min(t0, B - .01))
        if 0 < u < L: P.append([round(v, 3) for v in (b[0] - .25 + r.uniform(-.35, .2) - .3 * u, b[1] + r.uniform(-.3, .4) + 1.3 * u, b[2] + r.uniform(-.75, .75) + .10 * math.sin(u * 8 + i), r.uniform(.02, .075) * min(1, u * 7) * min(1, (L - u) * 6))])
    return [q for q in P if q[1] < -.12]
def grietas(T):
    if not B - .34 < T < B + .07: return None
    r = random.Random(3); L = []
    for i in range(11):
        a = i / 11 * 6.283 + r.uniform(-.2, .2); y, z = -2.0, Z; pts = [[y, z]]
        for k in range(7): a += r.uniform(-.55, .55); d = r.uniform(.18, .34); y += math.sin(a) * d; z += math.cos(a) * d; pts.append([min(-.85, y), z])
        L.append([[round(xs(q[0]) - .03, 3), round(q[0], 3), round(q[1], 3)] for q in pts])
    return dict(t='raja', L=L, u=round(ss(B - .34, B + .02, T), 3), w=30)
# ---- nubes de tinta en 3D [x,y,z,radio,color,giro]: 0 espuma 1 espuma en sombra 2 amarillo 3 naranja 4 rojo 5 humo 6 agua 7 gris ----
CB = [-1.6, -2.05, Z]; CC = [-3.7, 0., Z + .1]
# chorros: [altura, dz, retraso, escala, radio, vuelo, semilla]
CH = [(25., 0., .06, 1.5, .8, .42, 2), (17., -1.9, .12, 1.25, .75, .5, 5), (14.5, 2.0, .15, 1.25, .75, .5, 7), (10.5, .2, .12, 2.5, 1.5, .6, 1), (5.6, .1, .16, 3.8, 2.4, .8, 8), (2.7, .1, .20, 5.4, 3.6, 1., 4)]
def alto(c, u): u -= c[2]; f = .58 if c[0] > 12 else .45; return 0 if u <= 0 else c[0] * (1 - (1 - min(1, u / .36)) ** 2.4) * max(0, 1 - (max(0, u - f) / .70) ** 1.9)
def rocio(T):      # gotas dibujadas que salen de los chorros y llueven
    u = T - BO; P = []; r = random.Random(33)
    for i in range(190):
        t0 = .12 + .75 * r.random(); w = u - t0; a = r.random() * 6.283; v = r.uniform(3, 23) * (1 - .4 * t0); k = r.uniform(2.2, 6.0); q = r.uniform(.05, .17) * (1 - ss(1.4, 2.4, w)); y = .5 + v * w - 7.4 * w * w
        if w > .16 and y > 0 and q > .01: P.append([round(x, 3) for x in (CC[0] + math.cos(a) * (1.6 + k * w), y, CC[2] + math.sin(a) * (1.6 + k * w), q, math.cos(a) * k, v - 14.8 * w, math.sin(a) * k)])
    return P
def nubes(T):
    o = []; u = T - B
    for h, n in ((H1, 16), (H2, 9)):       # polvo de pintura del golpe
        w = T - h
        if 0 < w < .24:
            r = random.Random(int(h * 100)); k = 1 - math.exp(-w * 9)
            for i in range(n * 2): a = i * 2.39996; d = (.45 + .55 * k) * r.uniform(.7, 1.15); o.append([xs(3.4) - .18 - .5 * k * r.random(), 3.42 + math.sin(a) * d, Z + math.cos(a) * d, (.34 if n > 10 else .27) * (1 - w / .24) ** .55 * r.uniform(.5, 1.2), 7 if i % 3 else 0, 0])
    if 0 < u and T < SAL + .02:       # bola de fuego bajo el agua: núcleo claro, naranja, borde rojo y humo; la espuma solo la persigue por arriba
        r = random.Random(8); R = .5 + 3.5 * (1 - math.exp(-u * 5.2)); fr = ss(.16, .5, u)
        for i in range(330):
            z = 1 - 2 * (i + .5) / 330; a = i * 2.39996; q = math.sqrt(1 - z * z); d = [-abs(q * math.cos(a)) * 1.05 + .12, z * .95, q * math.sin(a)]; g = r.random(); f = r.uniform(.80, 1.08); bol = .5 + .5 * math.sin(a * 3 + z * 7 + u * 9)
            c = 2 if g < .34 - .16 * fr else 3 if g < .74 - .14 * fr else 4 if g < .95 - .1 * fr else 5; s = R * r.uniform(.11, .22) * (.8 + .4 * bol) * (1.15 if c == 2 else 1)
            o.append([CB[0] + d[0] * R * f, CB[1] + d[1] * R * f, CB[2] + d[2] * R * f, max(.05, s), c, 0])
        for i in range(130): w = u - .10 - .22 * r.random(); a = r.uniform(-1.5, 1.5); d = R * r.uniform(.9, 1.15); w > 0 and o.append([CB[0] - math.cos(a) * d, CB[1] + R * .75 + 7.5 * w * r.uniform(.5, 1.1), CB[2] + math.sin(a) * d, r.uniform(.12, .38) * min(1, w * 8), 0 if i % 3 else 1, .2])
    u = T - BO
    if u > 0 and T > SAL - .05:      # fuera: el mar se hincha, revienta y sale el fuego con el humo
        r = random.Random(21)
        for i in range(120):           # espuma pequeña pegada a los chorros
            c = CH[(0, 1, 2, 3)[i % 4]]; f = r.random() ** .8; Hh = alto(c, u - r.uniform(0, .10)); a = r.random() * 6.283; d = c[4] * (.55 + .5 * (1 - f)) + 1.1 * u * r.random(); s = (.50 - .22 * f) * r.uniform(.4, 1.1) * ss(.05, .3, u) * (1 - ss(.6, 1.2, u + .3 * f))
            if s > .06 and Hh > .4: o.append([CC[0] + math.cos(a) * d, f * .86 * Hh, CC[2] + c[1] + math.sin(a) * d, s, 1 if i % 4 == 0 else 0, .5 * f])
        for i in range(260):           # hongo: bolas de fuego que suben rodando y se vuelven humo
            t0 = .10 + .34 * r.random() ** 1.4; w = u - t0
            if w <= 0: continue
            k = 1 - math.exp(-w * 3.1); top = r.random(); a = r.random() * 6.283; ro = r.random() ** .5; y = .5 + (15.5 * (.35 + .65 * top)) * k + 1.6 * w + 8.5 * max(0, w - .75) ** 1.5; d = ro * (1.0 + 3.6 * k * (.35 + .65 * math.sin(math.pi * min(1, .25 + .75 * top)))); s = (.55 + 1.35 * k) * r.uniform(.55, 1.1) * (1 - .8 * ss(1.7, 2.3, w))
            age = w + .28 * r.random() + .22 * ro; c = 2 if age < .36 else 3 if age < .74 else 4 if age < 1.0 else 5
            if s > .06: o.append([CC[0] + .8 + math.cos(a) * d + .3 * w, y, CC[2] + math.sin(a) * d - 1.6 * w, s, c, 0])
        for i in range(420):           # falda de espuma que corre por el mar
            a = i * 2.39996; k = r.uniform(.62, 1.10); d = (1.8 + 9.0 * (1 - math.exp(-max(0, u - .08) * 2.0))) * k; s = (.46 * ss(.06, .3, u) * (1 - ss(.7, 1.7, u) * .9)) * r.uniform(.45, 1.25); x = CC[0] + math.cos(a) * d
            if x < 1.2 - .15 * d and s > .05: o.append([x, .05 + s * .35 + 1.6 * r.random() ** 2 * ss(.06, .3, u) * (1 - ss(.45, 1.1, u)), CC[2] + math.sin(a) * d, s, 1 if i % 4 == 0 else 0, 0])
        for i in range(70):            # el agua que entra y chorrea del boquete
            t0 = .65 + 1.6 * r.random(); w = u - t0; a = r.uniform(-1, 1)
            if 0 < w < .7:
                h = enbarco([xs(-3.0) - .1, -3.0, Z + a * 1.1], T - w); y = h[1] + .3 * w - 6 * w * w
                if y > -.2: o.append([h[0] - .4 - 2.2 * w, y, h[2] + a * .4 * w, .26 * (1 + w) * r.uniform(.6, 1.1), 0 if i % 3 else 1, 0])
        for i in range(34):            # humo que sale del boquete
            t0 = .75 + 1.5 * i / 34; w = u - t0
            if 0 < w < 1.1: h = enbarco([xs(-1.2) - .15, -.9, Z + r.uniform(-.8, .8)], T - w); o.append([h[0] - .3 - .7 * w, h[1] + 4.2 * w, h[2] + r.uniform(-.8, .8) * w + 1.2 * w, (.20 + .62 * w) * (1 - ss(.6, 1.1, w)) + .02, 5, 0])
    return [[round(x, 3) for x in e[:4]] + [e[4], e[5]] for e in o]
def trozos(T):
    u = T - B
    if u < 0: return []
    o = []; r = random.Random(14); uo = T - BO
    for i in range(44):
        a = r.uniform(-1.4, 1.4); v = r.uniform(5, 14); vy = r.uniform(9, 23); w1, w2, w3 = r.uniform(-9, 9), r.uniform(-9, 9), r.uniform(-9, 9); s = r.uniform(.7, 1.5)
        if T < SAL: d = r.uniform(3, 8) * (1 - math.exp(-u * 5)); b = r.uniform(-1.1, 1.1); p = [-1.6 - d * math.cos(a), -2 + d * math.sin(b) * .7, Z + d * math.sin(a)]; s *= .6
        else: p = [-2.2 - v * .70 * math.cos(a) * uo, -.5 + vy * uo - 7.75 * uo * uo, Z + v * .7 * math.sin(a) * uo + 1.2 * uo]
        o.append([round(x, 3) for x in (*p, w1 * u + i, w2 * u, w3 * u, s)] if p[1] > -1.2 or T < SAL else None)
    return o
def vuela(T):
    u = T - BO - .03
    if u <= 0: return None
    return dict(mesa=dict(p=[round(x, 3) for x in (.12 - 3.4 * u, D + .45 + 15.5 * u - 7.2 * u * u, -.92 - 3.3 * u)], r=[round(2.6 * u, 3), round(1.2 * u, 3), round(4.1 * u, 3)]), somb=dict(p=[round(x, 3) for x in (-.8 - 1.2 * u, D + 1.5 + 17.5 * u * (1 - .16 * u) - 2.6 * u * u, 1.42 + 4.2 * u)], r=[round(.9 * math.sin(u * 3), 3), round(5 * u, 3), round(.7 * math.sin(u * 2.3 + 1) * min(1, u * 3), 3)]))
def estado(i):
    T = i / 30; p, l, f = cam(T); sub = p[1] < 0; u = T - B; b = bomba(T); n = nave(T)
    sh = .008 + .16 * sum(a * math.exp(-(T - h) * 9) for h, a in ((H1, 1), (H2, .5)) if T > h) + .012 * ss(PEG, PEG + .2, T) * (T < AGU) + .035 * ss(B - .35, B, T) * (T < B) + (.26 * math.exp(-u * 5) + (.42 * math.exp(-(T - BO) * 3.0) if T > BO else 0) if u > 0 else 0)
    p = [p[k] + sh * N(T * 21 + k, k) for k in range(3)]; l = [l[k] + sh * N(T * 19 + k, k + 4) for k in range(3)]
    if sub: p[1] = min(p[1], -.02)
    o = dict(idx=i, t=round(M.tau(T0) + T - T0, 4), w='barco', p=[round(x, 4) for x in p], l=[round(x, 4) for x in l], fov=round(f, 3), mar=dict(amp=.62, esc=1., vel=1.3), foco=[-.8, 3.5, -1.5] if not sub and u < 0 else [-1.5, -2, -2.5] if sub else [-4, 4, 0], somb=8 if u < 0 or sub else 17, chars=[], fx=[], spl=[], foam=[], nave=[round(x, 5) for x in n])
    if b: o['bb'] = [round(x, 4) for x in b]; o['bomb'] = round(giro(T), 3)
    if T > H1: o['dent'] = round(min(1, (T - H1) / .05) * (1 + .12 * math.exp(-(T - H1) * 8) * math.sin((T - H1) * 40)) + .15 * (T > H2), 3)
    if T > H2 + .1 and b or u >= 0: y = b[1] if b else 0; o['surc'] = [3.62, round(max(.30, y), 3)]
    if u > 0:
        o['hoyo'] = round(min(1, .25 + u * 6), 3); o['vuela'] = vuela(T); o['cha'] = trozos(T); q = T - BO; par = .9 + .1 * math.sin(T * 70)
        if sub: o['luz'] = round(.75 * par * (1 - .4 * ss(.2, .5, u)), 3); o['luzp'] = [-4.2, -1.8, -1.2]; X0 = dict(t='resp', p=CB, r=round(900 + 1500 * min(1, u * 3)), k=round(.46 - .30 * ss(.05, .35, u), 3))
        else: L0 = par * math.exp(-max(0, q - .18) * 2.6); o['luz'] = round(2.4 * L0, 3); o['luzp'] = [-7.5, 5., .5]; o['glow'] = [CC[0], CC[2], round(3.5 + 13 * min(1, q * 2.4), 3), round(min(1, L0 * 1.15), 3)]; o['ring'] = [CC[0], CC[2], round(2 + 24 * max(0, q - .05) ** .8, 3), round(max(0, 1 - q / 1.0) ** .5, 3)]; X0 = dict(t='resp', p=[CC[0], 3 + 7 * min(1, q * 1.6), CC[2]], r=1500, k=round(.72 * L0, 3)) if L0 > .04 else None
        if X0: o['fx'].append(X0)
    if u < 0: z = M.taza(T); o['taza'] = z
    if not sub: o['chars'] = [c for c in (figura('ca7', T, p), figura('cw', T, p), gorra(T)) if c]
    K0 = nubes(T)
    if K0: o['nub'] = K0; o['nubw'] = .045 if T < SAL else .085
    X = o['fx']; c = chispas(T) if not sub else []
    if c: X.append(dict(t='agua', pts=c, col=['#e08a2c', '#fff0b8']))
    for h, r0 in ((H1, 300), (H2, 210)):
        w = T - h
        if 0 <= w < .10 and T > H1 + (.0): X.append(dict(t='estrella', p=[round(xs(3.4) - .5, 3), 3.42, Z], r=round(r0 * (.75 + 3 * w)), n=11, c1='#e39a4a', c2='#fff2cc'))
    if sub:
        P = burbujas(T)
        if P: X.append(dict(t='burb', pts=P))
        g = grietas(T)
        if g: X.append(g)
        if B - .42 < T < B: q = .5 + .5 * math.sin((T - B) * 44); X.append(dict(t='brillo', p=[round(b[0] - .2, 3), round(b[1], 3), round(Z + .7, 3)], r=round((26 + 50 * q) * (1 + 1.5 * ss(B - .42, B, T)))))
        if 0 <= u < .045: X.append(dict(t='estrella', p=[-1.9, -2.0, Z], r=430, n=13, c1='#e8843a', c2='#fff0c8'))
        elif u < .30 and u > 0: X.append(dict(t='aroX', p=[-2.2, -2.0, Z], r=round(240 + 3400 * u), w=round(30 * (1 - u / .32)) + 4))
    for tt, x, z, s, h, TT in ((AGU, -1.95, Z, 1.5, 2.2, .8),  (V.T_CAI, vuelo(V.T_CAI)[0], vuelo(V.T_CAI)[2], 1.9, 2.4, 1.0)):
        w = T - tt
        if 0 < w < TT and not sub: o['spl'].append(dict(x=round(x, 3), z=round(z, 3), u=round(w, 4), T=TT, s=s, h=h, back=.3, sd=int(tt) % 9, r0=.35, r1=.9, fl=.9))
        if 0 < w < 3.2: o['foam'].append([round(x, 3), round(z, 3), round(s * (1 + 1.9 * min(1, w) ** .6), 3), round((1 - w / 3.2) ** .6, 3)])
    if u > .1 and not sub:
        u = T - BO
        for c in CH:
            h = alto(c, u)
            if h > .3: w = u - c[2]; o['spl'].append(dict(x=CC[0], z=round(CC[2] + c[1], 3), u=round(min(.99, .30 + .4 * w), 4), T=1, ke=round(.12 + .26 * lin(0, .9, w) + .55 * ss(.7, 1.5, w), 4), s=c[3], H=round(h, 3), back=.1, sd=c[6], r0=.35, r1=.45, fl=c[5]))
        cp = vuelo(T); dc = math.dist(cp, p); G = [g for g in rocio(T) if math.dist(g[:3], p) > 9.5 and math.dist([p[k] + (g[k] - p[k]) * dc / math.dist(g[:3], p) for k in range(3)], cp) > 1.25]
        if G: X.append(dict(t='agua', pts=G))
        w = u; o['foam'].append([CC[0], round(CC[2], 3), round(3 + 9 * (1 - math.exp(-w * 1.6)), 3), round(max(0, 1 - w / 5), 3)])
    o['ojo'] = 2 if b and b[1] < 2.3 and T > PEG or u >= 0 else 1 if T > H1 else 0; o['sinred'] = 1 if T > SAL - .1 else 0
    a = ola(T)
    if a: X.append(a)
    return o
if __name__ == '__main__':
    fr = [int(round(float(x) * 30)) for x in _A[1].split(',')] if len(_A) > 1 else range(I0, I1); json.dump([estado(i) for i in fr], open(_A[0], 'w')); print('tramo %.2f–%.2f · %d' % (T0, T1, I1 - I0), {k: round(v, 2) for k, v in dict(H1=H1, H2=H2, PEG=PEG, AGU=AGU, ING=ING, B=B, SAL=SAL).items()})
