"""87 v4 · TRAMO 4 (31,0–51,5 s) EL BARCO: el capitán desayuna → la cámara salta por la borda y baja a la red (torpedos «como sardinas») → bombas desde arriba →
ve la bomba botando y se ríe → una, dos, tres… la bomba pasa la red a cámara lenta y se le cae la taza. SIN CORTES (la espuma tapa al entrar y salir del agua).
  python3 clip87m.py salida.json [T,T,…]"""
import sys, json, math, os, random
_A = sys.argv[1:]; sys.argv = [sys.argv[0]]; sys.path.insert(0, os.path.dirname(os.path.realpath(__file__))); import clip87l as Q
V, ss, lin, cl, N, tw, imp = Q.V, Q.ss, Q.lin, Q.cl, Q.N, Q.tw, Q.imp
D = 5.2; T0 = V.CUT2; T1 = V.t0(13) - .08; I0, I1 = int(round(T0 * 30)), int(round(T1 * 30))
T9 = tw(9, "Tiene"); IN = tw(9, "acero") + .10; ENR = tw(9, "quedan") + .10; SAR = tw(9, "sardinas"); OUT = tw(10, "Y") + .02; BM = V.T_BMB; VE = tw(11, "Ve"); RIE = tw(11, "ríe"); SEH = tw(11, "Se"); LLE = tw(11, "llegar"); R1, R2, R3 = V.R1, V.R2, V.R3; NER = tw(12, "nervioso"); TAZ = V.T_TAZ; ROM = V.T_ROMP; CHO = V.T_CHO
MOU = [.17, 1.601, .30]; RP = [.66, 1.02, .2]; PAN = [-.16, .66, .25]
# manos en coordenadas de cámara: [derecha, altura, hacia la cámara]
KA = [(T0, dict(lean=-3, h=[2, -16, 3], L=PAN, R=MOU, lk=[0, 6], f='k_chulo')), (T0 + .75, dict(R=RP, lean=2, h=[0, 6, -5], f='k_contento')), (T0 + 1.05, dict(L=[-.24, .70, .25])), (T0 + 1.30, dict(L=PAN, h=[0, 2, 4])), (T0 + 1.55, dict(L=[-.24, .70, .25], h=[0, 2, -5])), (tw(8, "tranquilo") - .1, dict(R=MOU, L=PAN, lean=-4, h=[4, -18, 5], f='k_chulo')),
      (T9 - .12, dict(R=RP, lean=4, h=[-10, 0, -8], lk=[-13, 0], L=[-.62, 1.30, .1])), (T9 + .15, dict(L=[-.95, 1.42, -.1], lean=-5)),
      (OUT - .3, dict(lean=-2, h=[0, -12, 3], L=PAN, R=MOU, lk=[0, 4], f='k_chulo')), (BM[0] + .08, dict(R=[.52, 1.06, .25], lean=3, h=[8, -4, 6], lk=[12, -4])), (BM[1] + .05, dict(lean=-4, h=[-8, -4, -6], lk=[-12, -4], L=[.42, 1.42, .32], R=[.44, 1.02, .30])), (BM[3], dict(lean=2, h=[2, 6, 4], lk=[2, 4], f='k_contento')), (BM[4] + .1, dict(L=PAN, R=MOU, h=[2, -14, 4], f='k_chulo')),
      (VE + .05, dict(R=RP, lean=-7, h=[-16, -6, -8], lk=[-14, -2], f='k_sorpresa')), (VE + .55, dict(L=[-.64, 1.58, .2], h=[-20, 4, -10], lean=-9)), (RIE - .12, dict(f='k_contento', L=PAN, lean=4, h=[4, -14, 6], lk=[-4, 0])), (SEH, dict(lean=-2, h=[0, 0, -4])), (tw(11, "antes"), dict(L=[-.95, 1.22, .1], lean=-5, h=[-10, 2, -8], lk=[-12, 2])), (tw(11, "llegar"), dict(L=[-.80, 1.36, .2], h=[-4, -10, 5], lean=2)), (LLE + .45, dict(L=PAN, R=MOU, lean=-2, h=[3, -12, 4], f='k_chulo', lk=[0, 4])),
      (R1 + .06, dict(h=[-6, -6, -3], lk=[-15, 0], R=[.40, 1.12, .3])), (R2 + .04, dict(lean=5, h=[-2, -14, 7], f='k_sorpresa', R=RP)), (R3 + .04, dict(lean=9, h=[6, -24, 12], L=[-.60, 1.10, .3])), (tw(12, "encima"), dict(lean=5, h=[-12, -22, -4], lk=[-14, -8])), (tw(12, "capitán"), dict(f='k_esfuerzo', lean=7, h=[0, 4, 8], lk=[-14, -4], L=[-.10, 1.02, .35], R=[.50, 1.08, .3])), (NER - .2, dict(lean=3, h=[-4, 10, 4])), (TAZ - .30, dict(f='k_sorpresa', lean=8, h=[8, -16, 10], L=[-.62, 1.58, .2])),
      (TAZ, dict(R=[.72, 1.46, .2], L=[-.70, 1.60, .2])), (ROM - .15, dict(h=[8, 26, 6], lk=[4, 15], lean=3)), (ROM + .22, dict(h=[-8, -14, -8], lk=[-15, 2], lean=7, L=[-.52, 1.72, .25], R=[.52, 1.72, .25]))]
def espejo(d):
    o = {k: v for k, v in d.items() if k not in 'LR'}
    for A, B in (('L', 'R'), ('R', 'L')):
        if A in d: o[B] = [-d[A][0], d[A][1], d[A][2]]
    if 'lean' in o: o['lean'] = -o['lean']
    if 'h' in o: o['h'] = [-o['h'][0], o['h'][1], -o['h'][2]]
    if 'lk' in o: o['lk'] = [-o['lk'][0], o['lk'][1]]
    return o
ALZ = lambda ks, k=1.28: [(t, {n: ([v[0], round(v[1] * k, 3), v[2]] if n in 'LR' and v[1] > .9 and v[1] not in (1.601, 1.671) else v) for n, v in d.items()}) for t, d in ks]     # los cuerpos dibujados son más altos que H
KA = ALZ([(t, espejo(d)) for t, d in KA])
SK = Q.quieto(KA, 0., 3., T1 - T0, T0)
def tiem(T): return ss(tw(12, "capitán"), NER, T) * (1 - ss(ROM, ROM + .3, T)) * (.6 + .4 * ss(NER, TAZ, T))
# ---- bomba ----
def zb(x): return 3.1 - 1.0 * (4.0 - x)
KB = [(R1 - 4.33, -150), (R1 - 3.43, -124), (R1 - 2.02, -98), (R1 - 1.05, -80), (R1, -60), (R2, -45), (R3, -32)]
KF = [(R3, -32, .45), (R3 + .75, -18, 4.8), (R3 + 1.45, -11.5, 6.7), (R3 + 2.6, -7.6, 7.2), (NER, -6.0, 7.05), (TAZ, -4.7, 6.75), (ROM + .1, -3.8, 6.2), (CHO - .22, -2.6, 4.6), (CHO, -1.82, 3.3)]
def lag(KK, t, c):
    i = min(max([j for j in range(len(KK)) if KK[j][0] <= t] or [0]), len(KK) - 2); a, b = KK[i], KK[i + 1]; p0, p3 = KK[max(0, i - 1)], KK[min(len(KK) - 1, i + 2)]; h = b[0] - a[0]; u = cl((t - a[0]) / h); m1 = (b[c] - p0[c]) / (b[0] - p0[0]) * h; m2 = (p3[c] - a[c]) / (p3[0] - a[0]) * h
    return (2 * u ** 3 - 3 * u * u + 1) * a[c] + (u ** 3 - 2 * u * u + u) * m1 + (3 * u * u - 2 * u ** 3) * b[c] + (u ** 3 - u * u) * m2
def bomba(T):
    if T >= R3: x = lag(KF, T, 1); return [x, lag(KF, T, 2), zb(x)]
    if T < KB[0][0]: return None
    for (a, A), (b, B) in zip(KB, KB[1:]):
        if a <= T < b: u = (T - a) / (b - a); x = A + (B - A) * u; return [x, .45 + 4 * (4.6 + 1.0 * (b - a)) * u * (1 - u), zb(x)]
def rate(T): return 1 - .82 * ss(R3 + .7, R3 + 1.5, T) * (1 - ss(ROM + .2, CHO, T))
_W = [0.]
for _i in range(1, int(24 * 240)): _W.append(_W[-1] + rate(T0 + _i / 240) / 240)
def tau(T): x = max(0, (T - T0) * 240); i = int(x); return _W[i] + (_W[i + 1] - _W[i]) * (x - i)
# ---- cámara: dos listas (antes y después de salir del agua: la espuma tapa el cambio) ----
K1 = [(T0, [4.25, D + 1.72, 3.30], [-.75, D + 1.05, -1.62], 55), (T0 + 1.6, [4.05, D + 1.68, 3.15], [-.75, D + 1.08, -1.58], 55), (T9 - .22, [3.9, D + 1.66, 2.95], [-.80, D + 1.10, -1.60], 55), (T9 + .24, [1.6, D + 1.95, .55], [-5.2, D + .55, -5.6], 54), (IN - .32, [-3.4, D - 1.2, -3.3], [-10.0, .6, -7.2], 55), (IN, [-6.0, -.02, -3.7], [-11.2, -1.4, -7.9], 55), (IN + .45, [-6.9, -1.75, -4.0], [-11.0, -2.15, -8.5], 53), (ENR, [-7.0, -2.0, -4.3], [-10.9, -2.4, -8.4], 51), (SAR - .1, [-7.0, -2.15, -5.0], [-10.35, -2.45, -8.68], 48), (OUT - .22, [-7.3, -1.9, -5.2], [-10.45, -2.25, -8.6], 49), (OUT + .02, [-7.5, .1, -5.4], [-10.8, -.6, -8.3], 51)]
K2 = [(OUT, [-10.6, .6, -1.5], [-.8, 4.3, -1.3], 60), (OUT + .55, [-9.6, D + 1.0, -1.7], [-.6, D + .35, -1.45], 55), (BM[2], [-9.4, D + 1.3, -1.6], [-.6, D + .45, -1.40], 53), (BM[4], [-9.1, D + 1.4, -1.2], [-.6, D + .60, -1.2], 52), (VE - .02, [-5.4, D + 1.75, 4.2], [-.7, D + 1.05, -.8], 53), (VE + .36, [.6, D + 1.72, 4.8], [-.95, D + 1.08, -1.1], 53), (VE + .90, [4.05, D + 1.70, 3.15], [-.80, D + 1.10, -1.55], 55), (RIE + .3, [3.7, D + 1.66, 2.90], [-.75, D + 1.15, -1.35], 54), (LLE, [3.3, D + 1.62, 2.55], [-.74, D + 1.18, -1.10], 53), (R1 - .15, [3.8, D + 1.68, 3.0], [-.80, D + 1.14, -1.50], 55), (R3, [3.95, D + 1.70, 3.10], [-.80, D + 1.14, -1.55], 55), (R3 + 1.5, [3.8, D + 1.64, 2.95], [-.80, D + 1.20, -1.42], 54), (NER, [2.9, D + 1.55, 2.25], [-.75, D + 1.22, -.80], 52), (TAZ - .1, [2.7, D + 1.55, 2.10], [-.72, D + 1.14, -.62], 52), (ROM, [2.8, D + 1.66, 2.2], [-.50, D + .75, -.35], 53), (ROM + .38, [2.6, D + 1.72, 2.5], [-.95, D + .95, -1.0], 54), (T1 + .1, [2.55, D + 1.76, 2.35], [-1.0, D + .98, -1.12], 54)]
def baja(K): return [(t, [p[0], p[1] - .26, p[2]], [l[0], l[1] + .10, l[2]], f) if p[1] > D + 1.4 and p[0] > 1.8 and abs(t - ROM) > .05 else (t, p, l, f) for t, p, l, f in K]
K1, K2 = baja(K1), baja(K2)
def cam(T): K = K1 if T < OUT else K2; Q.K = K; return [Q.her(T, lambda q: q[1][n]) for n in range(3)], [Q.her(T, lambda q: q[2][n]) for n in range(3)], Q.her(T, lambda q: q[3])
def ola(T):
    for c in (IN, OUT):
        u = (T - (c - .20)) / .46
        if 0 <= u <= 1: return dict(t='ola', a=round(-420 + 4400 * u, 1), b=round(-420 + 4400 * u - 2250, 1), k=round(T * 9, 2))
# ---- torpedos y pez ----
SL = [(-1.30, -8.55, -9, .3), (-2.10, -8.20, -9, 1.7), (-2.92, -8.60, ENR - .95, 3.1), (-3.72, -8.15, ENR, 4.4)]
def torp(T):
    o = []
    for y, z, ta, s in SL:
        u = T - ta; b = .92 + .05 * math.sin(T * 2.1 + s)
        if u < 0: x = -11.45 + 11. * u; bb = 0
        else: k = (1 - math.exp(-u * 9) * math.cos(u * 16)); b *= k; x = -11.45 + b; bb = b + .06
        q = .10 * math.exp(-max(0, u) * 3) * math.sin(u * 17) if u > 0 else 0
        o.append(dict(p=[round(x, 4), round(y + .03 * math.sin(T * 1.7 + s), 4), z], r=[round(.12 * math.sin(T * 3 + s), 4), round(.04 * math.sin(T * 1.9 + s) + q, 4), round(.03 * math.sin(T * 2.3 + s) - q, 4)], h=round(T * (26 if u < 0 else 9 + 9 * abs(math.sin(T * 5 + s))), 3), b=round(max(0, bb), 4)))
    return o
def pez(T):
    a = SAR - .62
    if not a < T < OUT + .1: return None
    u = lin(a, SAR - .12, T); k = 1 - (1 - u) ** 3; w = T - SAR; ce = ss(SAR + .22, SAR + .38, T); p = V.mix([-8.4, -3.1, -9.6], [-9.80, -2.45, -8.72], k); p[1] += .03 * math.sin(T * 4)
    return dict(t='pez', w=.98, p=[round(x, 4) for x in p], ang=round(.25 * (1 - k) - .06 + .04 * math.sin(T * 3), 4), b=round((.6 * (1 - k) + .16) * math.sin(T * 17), 4), c=round((.6 * (1 - k) + .35) * math.sin(T * 17 - 1), 4), al=round(T * 12, 3), m=round(.25 + .5 * (.5 + .5 * math.sin(T * 9)) * (1 - ce) + .5 * ss(SAR - .15, SAR, T) * (1 - ce), 3), lk=[-.75, .0] if w < .22 else [.35, .1] , ce=round(ce * .9, 3), pa=round(max(0, 1 - abs(w - .24) / .07), 3), **{'as': round(ss(SAR - .2, SAR - .05, T) * (1 - ss(SAR + .16, SAR + .24, T)), 3)})
def burbujas(T, p):
    P = []; r = random.Random(4)
    for i in range(70):
        y, z, ta, s = SL[i % 4]; t0 = IN - 1.5 + r.random() * 5.2; u = T - t0; q = r.uniform(.018, .055); dz, L = r.uniform(-.3, .3), r.uniform(.7, 1.5)
        if 0 < u < L: x = (-15.4 if t0 > ta else -15.4 + 11 * (t0 - ta)) + r.uniform(-.2, .3); P.append([round(v, 3) for v in (x - .2 * u, y + .9 * u + .3 * u * u, z + dz + .10 * math.sin(u * 7 + i), q * min(1, u * 6) * min(1, (L - u) * 6))])
    return [b for b in P if b[1] < -.1]
# ---- salpicaduras ----
BZ = [(-2.9, .75), (-2.8, -3.6), (-3.6, -1.35), (-2.9, .95), (-2.8, -3.0)]
EV = [dict(T=t, x=x, z=z, s=1.35, h=[4.7, 4.9, 2.9, 4.5, 4.8][i], T0=1.05, back=.1, v=1, n=26, sd=3 + i, r0=.35, r1=.75, fl=.7) for i, (t, (x, z)) in enumerate(zip(BM, BZ))] + [dict(T=t, x=x, z=zb(x), s=2.6 if i < 4 else 2.3, h=2.7, T0=.95, back=.35, v=1, n=0, sd=20 + i, r0=.4, r1=1.1, fl=1.) for i, (t, x) in enumerate(KB)]
def gotas(T, e):
    P = []; r = random.Random(e['sd']); w = T - e['T']
    if not .10 < w < 1.5: return P
    for i in range(e['n']):
        a = r.random() * 6.28; v = r.uniform(.6, 2.2); vy = r.uniform(5., 10.5); q = r.uniform(.03, .07) * max(0, 1 - w / 1.5) ** .6; y = .8 + vy * w - 4.9 * w * w
        if y > 0 and q > .004: P.append([round(x, 3) for x in (e['x'] + math.cos(a) * (.8 + v * w), y, e['z'] + math.sin(a) * (.8 + v * w), q, math.cos(a) * v, vy - 9.8 * w, math.sin(a) * v)])
    return P
def taza(T):      # se le escapa de la mano y se rompe en la cubierta
    if T < TAZ: return None
    s, F = SK[int(round((TAZ - T0) * 30))], base(cam(TAZ)[0]); h = F(s['L']); u = lin(TAZ, ROM, T); g = F([.10, 0, .85])
    if T < ROM: return dict(p=[round(x, 4) for x in (h[0] + (g[0] - h[0]) * u, h[1] + .22 * u - (h[1] + .22 - D - .05) * u * u, h[2] + (g[2] - h[2]) * u)], r=[round(5 * u, 3), 0, round(-3.6 * u, 3)])
    return dict(p=[round(g[0], 4), D, round(g[2], 4)], u=round(T - ROM, 4))
FT = [-.55, D, 0.]
def base(p, FT=FT): d = [p[0] - FT[0], p[2] - FT[2]]; n = math.hypot(*d); f = [d[0] / n, d[1] / n]; r = [f[1], -f[0]]; return lambda h: [FT[0] + r[0] * h[0] + f[0] * h[2], FT[1] + h[1], FT[2] + r[1] * h[0] + f[1] * h[2]]
def cafe(T):      # gotas de café que saltan al temblar
    P = []; r = random.Random(7)
    for i in range(34):
        t0 = NER - .7 + r.random() * (TAZ - NER + .9); u = T - t0; a, v = r.uniform(-1, 1), r.uniform(.5, 1.2); L = .5
        if 0 <= u < L and t0 < TAZ + .1: s = SK[int(round((t0 - T0) * 30))]; h = base(cam(t0)[0])([s['L'][0] - .06 + a * .25 * u, s['L'][1] + .12 + v * 1.4 * u - 4.9 * u * u, s['L'][2] + .05]); P.append([round(x, 4) for x in h] + [round(.012 * (1 - u / L) ** .5, 4), round(a * .3, 2), round(v * 1.4 - 9.8 * u, 2), 0])
    return P
def capitan(T, p):
    s = SK[min(len(SK) - 1, int(round((T - T0) * 30)))]; k = s['k']; F = base(p); tb = tiem(T); hd = list(s['head']); ln = s['lean']; L, R = list(s['L']), list(s['R'])
    if tb: j = lambda w, a: a * tb * math.sin(T * w); hd = [round(hd[0] + j(61, 7), 1), round(hd[1] + j(47, 5), 1), round(hd[2] + j(53, 2.2), 1)]; ln = round(ln + j(57, 1.6), 2); L[0] += j(71, .035); L[1] += j(59, .030); R[1] += j(63, .02)
    fc = [(a, d['f']) for a, d in KA if 'f' in d]; ri = ss(RIE - .1, RIE + .1, T) * (1 - ss(SEH - .12, SEH, T)) + ss(LLE + .30, LLE + .4, T) * (1 - ss(R1 - .15, R1, T)) * .8
    c = dict(who='ca7', id='ca7', foot=FT, lean=ln, head=hd, squash=s['sq'], look=k['lk'], wt=round(T, 3), zBias=.12, autoRot=1, reach=dict(L=[round(x, 4) for x in F(L)], R=[round(x, 4) for x in F(R)]), armLen={n: round(300 + 130 * ss(1.75, 2.2, s[n][1])) for n in 'LR'},
             pose={n: dict(d=[60, -560] if h[1] > 1.75 else [140, -120 if h[1] > 1.2 else 160], hand='fist', front=1) for n, h in (('L', L), ('R', R))}); c.update(V.cara(T, fc))
    if T < TAZ: c['pose']['L'].update(prop='taza', ps=1.0)
    if (T + .7) % 2.4 < .11 and c['face'] in ('k_chulo', 'k_rabia'): c['blink'] = 1
    c.update(V.habla(T, 11, "Se"))
    if ri > .05: j = abs(math.sin(T * 15.5)) * ri; c['head'] = [hd[0], round(hd[1] - 20 * j, 1), round(hd[2] - 5 * j, 1)]; c['lean'] = round(ln + 3.2 * j, 2); c['talk'] = round(.4 + .55 * j, 2)
    return c
# ---------- TRIPULACIÓN: camarero, marinero que friega y vigía ----------
HV = R1 - .42; HU = R3 + 1.15     # el marinero y el vigía salen corriendo
KW = [(T0, dict(lean=3, h=[-6, 6, -4], L=[-.62, .98, .3], R=[.22, .70, .2], lk=[-12, 2], f='k_contento')), (T0 + 1.0, dict(lean=-2, h=[4, 0, 4], lk=[4, 4])), (T0 + 1.9, dict(lean=8, h=[-8, 16, -6], lk=[-12, 6])), (T0 + 2.5, dict(lean=0, h=[0, 0, 3], lk=[-10, 0], f='k_chulo')),
      (OUT, dict(lean=0, h=[0, 0, 0], f='k_chulo', lk=[8, 0])), (BM[0] + .06, dict(f='k_sorpresa', lean=8, h=[8, -16, 10], L=[-.10, 2.12, .3], R=[.60, 1.62, .2], lk=[-10, -6])), (BM[2], dict(lean=-7, h=[-8, 6, -10], lk=[10, -6])), (BM[4] + .05, dict(lean=5, h=[6, -6, 8])),
      (VE + .10, dict(lean=-4, h=[8, -4, 6], L=[-.62, 1.0, .3], R=[.22, .74, .2], lk=[12, 0])), (RIE + .05, dict(f='k_contento', lean=4, h=[-6, -8, -5], lk=[-10, 0])), (R1 - .1, dict(f='k_chulo', h=[0, 0, 0], lean=0)), (R2 + .1, dict(lk=[-14, 0], h=[-10, -4, -4])), (R3 + .10, dict(f='k_sorpresa', lean=8, h=[8, -20, 11], R=[.66, 1.42, .2])), (R3 + 1.5, dict(f='k_esfuerzo', lean=11, h=[10, 8, 10], L=[-.16, 1.40, .45], R=[.18, 1.12, .4], lk=[-12, 0])), (TAZ, dict(f='k_sorpresa', h=[-4, -8, 6], lk=[-14, 8])), (ROM + .2, dict(f='k_esfuerzo', lean=13, h=[12, 10, 12]))]
KM = [(T0, dict(lean=4, h=[0, 16, 4], L=[-.24, 1.02, .3], R=[.10, .78, .35], lk=[-2, 12], f='k_chulo')), (T0 + 1.3, dict(h=[-8, 4, -5], lk=[-12, 0], f='k_contento')), (T0 + 2.2, dict(h=[0, 16, 4], lk=[0, 12], f='k_chulo')),
      (BM[1] + .05, dict(f='k_sorpresa', lean=-8, h=[-10, -16, -10], lk=[8, -8])), (BM[3], dict(lean=7, h=[8, 12, 9], f='k_esfuerzo')), (VE + .16, dict(f='k_sorpresa', lean=-3, h=[-4, -8, -4], lk=[-14, -2])), (RIE + .15, dict(f='k_contento', lean=3, h=[-4, -8, 4], lk=[-10, 0])), (R1 - .1, dict(f='k_chulo', lk=[0, 12], h=[0, 14, 3])), (R2 + .06, dict(f='k_sorpresa', lean=9, h=[10, -20, 12], lk=[-14, 0])), (R3 + .2, dict(L=[-.56, 1.72, .2], R=[.56, 1.72, .2])), (HU, dict(lean=12, h=[14, -6, 10], lk=[12, 0]))]
PR = [.03, 1.671, .30]
KG = [(T0, dict(lean=-3, h=[-12, 0, -4], L=PR, R=[.17, 1.671, .3], lk=[0, 0], f='k_chulo')), (T0 + 1.2, dict(lean=4, h=[14, 0, 5])), (T0 + 2.3, dict(lean=-4, h=[-14, -2, -5])), (BM[0] + .2, dict(lean=6, h=[10, -14, 8])), (BM[2] + .1, dict(lean=-6, h=[-10, -6, -8])), (BM[4], dict(lean=2, h=[-8, 0, -3])),
      (VE - .25, dict(lean=-7, h=[-18, -4, -8])), (VE + .05, dict(f='k_sorpresa', L=[-.86, 1.34, .1], R=[.36, 1.05, .3], h=[-10, -14, -8], lk=[-14, 0])), (RIE + .3, dict(f='k_chulo', L=PR, R=[.17, 1.671, .3], lean=-2, h=[-10, 0, -4])), (R1 - .75, dict(f='k_sorpresa', L=[-.56, 1.72, .2], R=[.56, 1.72, .2], lean=-6, h=[-6, -18, -8], lk=[0, 0])), (HV, dict(lean=12, h=[14, -6, 10], lk=[12, 0]))]
CR = dict(cw=(KW, [-.30, D, -2.05], 5.), mr=(KM, [-.62, D, -3.35], 7.), vg=(KG, [-.98, D, -1.18], 9.)); CR = {w: (ALZ(k), f, sd) for w, (k, f, sd) in CR.items()}; SR = {w: Q.quieto(k, 0., sd, T1 - T0, T0) for w, (k, f, sd) in CR.items()}
def tripulante(who, T, p):
    ks, FT0, sd = CR[who]; s = SR[who][min(len(SR[who]) - 1, int(round((T - T0) * 30)))]; k = s['k']; ft = list(FT0); hd = list(s['head']); ln = s['lean']; L, R = list(s['L']), list(s['R']); o = {}
    hu = {'mr': HU, 'vg': HV}.get(who, 99)
    if T > hu:       # sale corriendo hacia popa y se mete por la puerta
        u = T - hu; d = 4.4 * u * min(1, u / .35 + .2); ft = [ft[0] + (.55 * d if who == 'mr' else .30 * min(d, 1.6) + .55 * max(0, d - 3.4)), D, ft[2] - .80 * d]; w = u * 15 + sd; st = lambda q: [round(.42 * math.cos(q), 3), round(max(0, .26 * math.sin(q)), 3)]; o['air'] = round(.05 * abs(math.sin(w)), 3); ft[1] = D + o['air']; o['runW'] = dict(d=[.55, -.80], L=st(w), R=st(w + math.pi)); L[1] += .10 * math.sin(w * 2)
        if d > 7: return None
    if who == 'mr' and T < BM[1] or who == 'mr' and VE + .6 < T < R2: m = math.sin(T * 5.6); L[0] += .10 * m; R[0] += .16 * m; ln += 3 * m; o['freg'] = round(9 * m, 2)
    if who == 'cw' and R3 + 1.4 < T: j = math.sin(T * 63); hd[0] += 5 * j; ln += 1.4 * j; L[0] += .02 * math.sin(T * 71)
    ri = ss(RIE + .05, RIE + .2, T) * (1 - ss(LLE + .3, LLE + .7, T)) if who != 'vg' else 0
    F = base(p, ft); fc = [(a, d['f']) for a, d in ks if 'f' in d]
    c = dict(who=who, id=who, foot=[round(x, 4) for x in ft], lean=round(ln, 2), head=[round(x, 1) for x in hd], squash=s['sq'], look=k['lk'], wt=round(T + sd, 3), zBias=.12, autoRot=1, reach=dict(L=[round(x, 4) for x in F(L)], R=[round(x, 4) for x in F(R)]), armLen={n: round(290 + 130 * ss(1.75, 2.2, h[1]) + 60 * ss(2.3, 2.7, h[1])) for n, h in (('L', L), ('R', R))},
             pose={n: dict(d=[60, -560] if h[1] > 1.75 else [140, -120 if h[1] > 1.2 else 160], hand='fist', front=1) for n, h in (('L', L), ('R', R))}, **o); c.update(V.cara(T, fc))
    if who == 'cw': c['pose']['L'].update(prop='bandeja', ps=1.25)
    if who == 'mr' and T < BM[1] + .05 or who == 'mr' and VE + .6 < T < R2 + .1: c['pose']['L'].update(prop='fregona', ps=.92)
    if who == 'vg' and s['L'][0] > -.30 and T < R1 - .7: c['pose']['L'].update(prop='prism', ps=2.05)
    if (T + sd) % 2.6 < .11 and c['face'] in ('k_chulo', 'k_rabia'): c['blink'] = 1
    if ri > .05: j = abs(math.sin(T * 14 + sd)) * ri; c['head'][1] = round(c['head'][1] - 16 * j, 1); c['talk'] = round(.35 + .5 * j, 2)
    return c
def estado(i):
    T = i / 30; w = tau(T); p, l, f = cam(T); sub = p[1] < 0; b = bomba(T)
    sh = .008 + sum(.05 * math.exp(-(T - t) * 6) for t in BM if T > t) + .06 * (math.exp(-(T - ENR) * 7) if T > ENR else 0) + .03 * (math.exp(-(T - ROM) * 8) if T > ROM else 0)
    p = [p[n] + sh * N(T * 6 + n, n) for n in range(3)]; l = [l[n] + sh * N(T * 5.4 + n, n + 4) for n in range(3)]
    s = dict(idx=i, t=round(w, 4), w='barco', p=[round(x, 4) for x in p], l=[round(x, 4) for x in l], fov=round(f, 3), mar=dict(amp=.62, esc=1., vel=1.3), foco=[-.2, D, 0] if not sub else [-10.5, -2, -1.4], somb=8 if not sub else 6, chars=[], fx=[], spl=[], foam=[], torp=torp(T) if IN - .4 < T < OUT + .3 else [])
    if not sub and not (l[0] - p[0]) * (FT[0] - p[0]) + (l[2] - p[2]) * (FT[2] - p[2]) < 0: s['chars'] = [capitan(T, p)] + [c for c in (tripulante(w, T, p) for w in CR) if c]
    if sub:
        P = burbujas(T, p)
        if P: s['fx'].append(dict(t='burb', pts=P))
        z = pez(T)
        if z: s['fx'].append(z)
    if b: s['bb'] = [round(x, 4) for x in b]; s['bomb'] = round(w * 15, 3)
    a = [[x, round(.0 + 24 * (t - T), 3), z, round(.10 * math.sin(T * 5 + z), 3), round(.12 * math.sin(T * 4 + z), 3)] for t, (x, z) in zip(BM, BZ) if -.05 < t - T < .75 and T > OUT]
    if a: s['aero'] = a
    G = []; E = [e for e in EV if 0 < T - e['T'] < e['T0'] and T > OUT and T < R3 + 1.2]
    for e in E[-4:]: s['spl'].append(dict(x=e['x'], z=round(e['z'], 3), u=round(T - e['T'], 4), T=e['T0'], s=e['s'], h=e['h'], back=e['back'], sd=e['sd'], r0=e['r0'], r1=e['r1'], fl=e['fl']))
    for e in [e for e in EV if 0 < T - e['T'] < 2.4 and T > OUT][-6:]: u = T - e['T']; s['foam'].append([e['x'], round(e['z'], 3), round(e['s'] * (1 + 2. * min(1, u) ** .6), 3), round((1 - u / 2.4) ** .7, 3)]); G += gotas(T, e)
    fw = [l[n] - p[n] for n in range(3)]; fn = math.hypot(*fw); G = [g for g in G if sum((g[n] - p[n]) * fw[n] for n in range(3)) / fn > 2.2]
    if G and not sub: s['fx'].append(dict(t='agua', pts=G))
    K = cafe(T) if NER - .8 < T < TAZ + .6 else []
    if K: s['fx'].append(dict(t='agua', pts=K, col=['#6b4526', '#a9794c']))
    z = taza(T)
    if z: s['taza'] = z
    o = ola(T)
    if o: s['fx'].append(o)
    return s
if __name__ == '__main__':
    fr = [int(round(float(x) * 30)) for x in _A[1].split(',')] if len(_A) > 1 else range(I0, I1); json.dump([estado(i) for i in fr], open(_A[0], 'w')); print('tramo %.2f–%.2f · %d' % (T0, T1, I1 - I0), {k: round(v, 2) for k, v in dict(T9=T9, IN=IN, ENR=ENR, SAR=SAR, OUT=OUT, VE=VE, RIE=RIE, R1=R1, R3=R3, NER=NER, TAZ=TAZ, ROM=ROM, CHO=CHO).items()})
