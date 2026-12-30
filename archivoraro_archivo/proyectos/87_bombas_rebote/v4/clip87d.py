"""87 v4 · TRAMO 2 (9,9–24,8 s): la cámara baja por el suelo del avión → la bomba gira hacia atrás → sube al morro («¿a los peces?») →
suelta la bomba → toca el agua y se hunde → sale disparada por delante de ellos hacia el barco. SIN CORTES. Todo en tiempo del vídeo (T).
  python3 clip87d.py salida.json [T,T,…]      (sin lista: el tramo entero, idx = fotograma del vídeo)"""
import sys, json, math, os, random
_A = sys.argv[1:]; sys.argv = [sys.argv[0]]; sys.path.insert(0, os.path.dirname(os.path.realpath(__file__))); import clip87c as C
sys.argv = [sys.argv[0]] + _A
V = C.V; ss, lin, cl, N, tw, SZ, VOL = C.ss, C.lin, C.cl, C.N, C.tw, C.SZ, C.VOL; imp = C.imp
I0 = int(round(C.A0 * 30)) + C.NF; T0 = I0 / 30; T1 = V.CUT1; I1 = int(round(T1 * 30))
TSW = tw(2, "de") + .12; ISW = int(round(TSW * 30)); TGI = tw(2, "empieza"); TPZ = tw(3, "Vas") - .30; TPF = V.t1(3) + .10
TPAL = tw(5, "suelta") - .10; TREL = tw(5, "bomba") - .10; TTOC = tw(6, "Toca") + .13; TSAL = tw(6, "hundirse", fin=True) - .30
# ---- tiempo del mundo (cámara lenta al tocar el agua) ----
def rate(T): return 1 - .55 * ss(TREL - .1, TREL + .3, T) * (1 - ss(TSAL + .05, TSAL + .35, T)) - .13 * ss(TTOC - .1, TTOC + .1, T) * (1 - ss(TSAL - .1, TSAL + .2, T))
_W = [0.]
for _i in range(1, 60 * 240): _W.append(_W[-1] + rate(_i / 240) / 240)
def tau(T): x = T * 240; i = int(x); return _W[i] + (_W[i + 1] - _W[i]) * (x - i)
W0 = tau(T0)
def mar(T): return 26. * tau(T)      # lo que ha corrido el agua hacia atrás
# ---- vaivén del avión ----
def eroll(T): w = tau(T); return .075 * math.sin(w * 1.55 + .5) + .018 * N(w * 3) + .05 * imp(T, TPZ, 4, 13) - .07 * imp(T, TREL, 2.5, 6)
def epitch(T): w = tau(T); return .026 * math.sin(w * 2.0 + 1) + .010 * N(w * 4) + .07 * ss(TREL, TREL + .5, T) * (1 - ss(TREL + .9, TREL + 2.2, T))
def esea(T): w = tau(T); return -5.6 - .10 * math.sin(w * 2.0) + .03 * N(w * 5) - .55 * ss(TREL, TREL + .7, T)
def heave(T): return -.5 * (esea(T) + 5.6)
def egiro(T): return .16 * math.sin(T * 1.45) + .10 * N(T * 2.2)
# ---- actuación ----
P2, B2 = tw(4, "piedra"), tw(4, "plana"); HU = tw(4, "hunde"); MAN = tw(3, "lleva") + .05; ABA = TTOC + .55
KP = [(0, dict(lean=-3, h=[0, 0, -4], L=VOL, R=VOL, lk=[-4, 2], f='k_chulo')), (12.6, dict(lean=3, h=[6, -4, 5], lk=[12, 0])), (13.5, dict(lean=-2, h=[-4, 6, -5], f='k_contento')), (TPZ - .02, dict(lean=-9, h=[-20, -10, -10], f='k_sorpresa', lk=[8, 6])), (TPZ + .55, dict(lean=-2, h=[0, 4, -4], lk=[11, 6])),
      (tw(3, "bombardear"), dict(lean=2, h=[4, 0, 5], lk=[13, 0], f='k_chulo')), (tw(3, "peces"), dict(lean=-4, h=[-6, -8, -7], f='k_contento')), (TPF, dict(h=[4, -14, 4], lk=[4, -8])), (tw(4, "solo"), dict(lean=2, h=[6, 8, 6], lk=[12, 1], f='k_chulo')),
      (tw(4, "Una") - .14, dict(lean=-2, h=[0, -8, -4], outL='down', L=[.46, .98, SZ + .20])), (P2 - .06, dict(L=[.46, 1.06, SZ + .04], h=[-4, 4, -8])), (B2 - .06, dict(L=[.46, .90, SZ - .10], lean=-4)), (B2 + .16, dict(L=[.46, 1.06, SZ - .24], h=[-6, -4, -10])), (tw(4, "no"), dict(L=[.46, .90, SZ - .38], h=[4, 6, 6], lk=[12, 2])), (HU - .02, dict(L=[.44, 1.30, SZ - .50], lean=3, h=[8, -8, 9], f='k_contento')),
      (HU + .42, dict(outL='out', L=VOL, lean=-2, h=[0, 4, -3])), (TPAL - .30, dict(R=[.50, .80, .10], lk=[2, 12], h=[6, 22, 6], f='k_esfuerzo', lean=4)), (TPAL + .05, dict(R=[.22, .70, .16], lean=-7, h=[-8, -12, -8])), (TREL + .35, dict(R=VOL, lean=0, h=[0, 0, 0], f='k_chulo')),
      (ABA, dict(lean=0, h=[-4, 20, -6], lk=[-6, 14], L=VOL)), (ABA + .55, dict(lean=-2, h=[0, -6, -4], lk=[12, 0], f='k_chulo')), (TSAL + .02, dict(lean=-6, h=[-10, -16, -8], lk=[4, -8], f='k_contento', L=[.05, 1.80, SZ + .46]))]
KC = [(0, dict(lean=4, h=[8, 0, 6], L=VOL, R=VOL, lk=[12, 10], f='k_sorpresa')), (12.3, dict(lean=-4, h=[-8, 14, -7], lk=[4, 14])), (12.85, dict(lean=5, h=[8, -4, 8], lk=[-12, 2])), (MAN, dict(lean=-4, h=[0, 10, -4], L=[.16, 1.60, -SZ + .31], R=[.16, 1.60, -SZ - .31], lk=[0, 4])), (MAN + .45, dict(h=[0, -6, -6], lean=-3)), (MAN + .85, dict(h=[0, 6, 6], lean=2)),
      (TPZ - .02, dict(lean=9, h=[22, -12, 12], lk=[-10, 6])), (TPZ + .30, dict(f='k_rabia', lean=-3, h=[-4, 0, -5], lk=[-13, 0], R=[.30, 1.16, -SZ - .50])), (tw(3, "bombardear"), dict(L=[.34, 1.02, -SZ + .40], R=[.34, 1.02, -SZ - .46], lean=4, h=[6, 12, 6])), (tw(3, "bombardear") + .32, dict(R=[.34, 1.26, -SZ - .50], h=[8, -8, -5], lean=1)), (tw(3, "peces") - .06, dict(L=[.34, 1.16, -SZ + .34], R=[.34, .98, -SZ - .48], lk=[-9, 10], h=[0, 14, 5], lean=1)),
      (TPF + .02, dict(f='k_sorpresa', h=[0, -18, -6], lk=[-6, -10], L=VOL)), (tw(4, "contesta"), dict(lk=[-13, 0], lean=-4, h=[-8, 4, -8], R=[.34, .98, -SZ - .44])), (P2, dict(f='k_rabia', h=[4, -4, 6], lean=2)), (HU + .05, dict(f='k_sorpresa', lean=6, h=[10, -10, 10])), (TPAL - .25, dict(lk=[-10, 12], h=[-4, 14, -4], lean=-3)), (TPAL + .1, dict(L=[.16, 1.60, -SZ + .31], R=[.16, 1.60, -SZ - .31], h=[4, -10, 8], lean=5)),
      (ABA - .15, dict(lean=-6, h=[-8, 24, -10], lk=[6, 14], L=VOL, R=[.30, 1.02, -SZ - .46])), (ABA + .35, dict(f='k_contento', lean=4, h=[8, -8, 8], lk=[-13, 0], R=[.30, 1.34, -SZ - .50])), (TSAL - .02, dict(f='k_sorpresa', lean=9, h=[20, -16, 12], lk=[-4, 2], L=[.16, 1.60, -SZ + .32], R=[.16, 1.60, -SZ - .32]))]
def sim(ks, z, sd):
    G = C.simula.__globals__; s0 = {k: G[k] for k in ('roll', 'heave', 'pitch', 'giro', 'NF', 'push')}; k2 = [(max(0, a - TSW), d) for a, d in ks]
    G.update(roll=lambda t: eroll(t + TSW), heave=lambda t: heave(t + TSW), pitch=lambda t: epitch(t + TSW), giro=lambda t: egiro(t + TSW), push=lambda t: 0., NF=I1 - ISW + 2)
    try: return C.simula(k2, z, sd)
    finally: G.update(s0)
SP, SC = sim(KP, SZ, 1.), sim(KC, -SZ, 4.)
def actor(who, z, s, ks, T):
    fc = [(a, d['f']) for a, d in ks if 'f' in d]; k = s['k']; R = {n: s[n] for n in 'LR'}
    c = dict(who=who, id=who, foot=[-.02, round((-.28 if who == 'pi' else -.24) + .5 * heave(T), 4), z], sinP=1, noShadow=1, noCast=True, zBias=.16, lean=s['lean'], head=s['head'], squash=s['sq'], look=k['lk'], wt=round(T, 3), reach=R, autoRot=1,
             pose={n: dict(d=[60, -560] if R[n][1] > 1.45 else [120, -120 if R[n][1] > .95 else 160], hand='fist', front=1, **(dict(out=k['out' + n]) if 'out' + n in k else {})) for n in 'LR'}, armLen={n: round(285 + 125 * ss(1.25, 1.55, R[n][1])) for n in 'LR'})
    c.update(V.cara(T, fc)); b = (T + (0 if who == 'pi' else 1.1)) % 2.3
    if b < .11 and c['face'] in ('k_chulo', 'k_rabia'): c['blink'] = 1
    c.update(V.habla(T, 4, "Una") if who == 'pi' else V.habla(T, 3, "Vas")); return c
# ---- bomba ----
B0 = [-.75, -1.24, 0.]
def ang(T):
    if T < TGI: return .1 * math.sin(T * 3)
    u = T - TGI; a = min(u, 1.3) ** 2 * 5.4 + max(0, u - 1.3) * 14.0
    if T > TREL: a -= (T - TREL) * 14 - (tau(T) - tau(TREL)) * 20
    return a
def agua_y(T): return esea(T)
def bomba(T):
    if T < TREL: k = ss(TGI + .5, TGI + 1.4, T); return [B0[0], B0[1] + .018 * k * math.sin(T * 61), B0[2] + .014 * k * math.sin(T * 47)]
    if T < TTOC: u = lin(TREL, TTOC, T); return [B0[0] + 1.0 * u, B0[1] + (agua_y(T) + .25 - B0[1]) * u ** 1.8, 0.]
    if T < TSAL: u = lin(TTOC, TSAL, T); return [.25 + 4.45 * u ** 1.3, agua_y(T) + .25 - 1.55 * math.sin(math.pi * min(1, u * 1.02)) ** .55, 1.0 * u]
    v = T - TSAL; vv = min(v, TAP)
    x = 4.7 + .5 * v + 30 * max(0, v - .24) ** 2; y = agua_y(T) + .25 + (HAP * (1 - (1 - v / VP) ** 2 if v < VP else 1 - ((v - VP) / (TAP - VP)) ** 2) if v < TAP else 2.6 * 4 * min(1, (v - TAP) / .8) * (1 - min(1, (v - TAP) / .8)))
    return [x, y, 1.0 - .6 * v]
TAP = 1.14; HAP = 7.3; VP = .40; TR2 = TSAL + TAP
GP = [1.24, .80, .0]; PZ0 = TPZ - .46; PZF = TPF + .62; PEC = tw(3, "peces"); WPZ = .80
def pez(T):       # dibujado (pez87.js): salta del agua → plaf contra el cristal → escucha, mira al piloto con el ceño fruncido → se lo lleva el viento
    if not PZ0 <= T < PZF: return None
    f = dict(t='pez', w=WPZ, al=round(T * 15, 3)); u = T - TPZ
    if u < 0:
        k = lin(PZ0, TPZ, T); p = V.mix([2.75, -1.25, -.95], GP, k); p[1] += .95 * math.sin(math.pi * k) * (1 - .3 * k)
        f.update(ang=round(1.15 - .80 * k, 4), b=round(.55 * math.sin(T * 34), 4), c=round(.6 * math.sin(T * 34 - 1), 4), m=.7, lk=[-.7, .1], **{'as': 1}, sx=1.08, sy=.93)
    elif T < TPF:
        q = math.exp(-u * 7.5) * math.cos(u * 30); d = .05 * ss(.5, 1.9, u); col = max(math.exp(-u * 3), math.exp(-((T - tw(3, "bombardear") - .15) / .16) ** 2), .22) ; ce = ss(PEC - .34, PEC - .16, T); al = [-.75, -.55] if T > PEC - .34 else V.mix([-.1, .35], [.75, -.75], ss(TPZ + .34, TPZ + .46, T)) if T > TPZ + .30 else [-.1, .1]
        p = [GP[0] + .3 * d, GP[1] - d + .010 * math.sin(T * 13), GP[2]]; bl = max([1 - abs(T - z) / .075 for z in (TPZ + .36, PEC - .30, TPF - .16)] + [0]); g = .5 + .5 * math.sin(u * 13.)
        f.update(ang=round(.35 + .16 * q + .045 * math.sin(T * 5.1), 4), b=round(.75 * col * math.sin(T * 25) + .12, 4), c=round((.35 + .6 * col) * math.sin(T * 25 - 1.1), 4), m=round(.9 * math.exp(-u * 5) + .55 * g * (1 - ce) * ss(.2, .5, u) + .12 * ce, 3), lk=[round(x, 3) for x in al], ce=round(ce, 3), pa=round(bl, 3), sx=round(1 - .20 * q, 4), sy=round(1 + .26 * q, 4), som=round(ss(-.02, .06, u), 2), **{'as': round(1 - ss(.30, .45, u), 3)})
    else:
        w = T - TPF; e = ss(0, .14, w); k = max(0, w - .12) / .5; p = [GP[0] + .02 - .6 * k - 11 * k ** 3, GP[1] - .05 - .04 * e + 1.35 * k + 1.55 * k * k, GP[2] - .45 * k * k]
        f.update(ang=round(.35 + .10 * e + 1.2 * k + 5.2 * k * k, 4), b=round((.35 + .5 * min(1, k * 3)) * math.sin(T * 38), 4), c=round(.8 * math.sin(T * 38 - 1), 4), m=round(.2 + .8 * e, 3), lk=[-.3, .2], sx=round(1 + .12 * e, 3), sy=round(1 - .10 * e, 3), som=round(1 - ss(0, .16, w), 2), **{'as': round(e, 3)})
    f['p'] = [round(x, 4) for x in p]; return f
def gotas_pez(T):
    P = []; r = random.Random(5)
    for i in range(46):
        t0 = TPZ + r.uniform(0, .07) if i < 30 else r.uniform(PZ0, TPZ); a, v, q = r.uniform(0, 6.28), r.uniform(.7, 2.3), r.uniform(.010, .024); u = T - t0; e = r.uniform(.75, 1.35); b = GP if i < 30 else (pez(t0) or dict(p=GP))['p']; L = .55 if i < 30 else .35
        if 0 <= u < L: vz, vy = math.cos(a) * v * (1 if i < 30 else .3), math.sin(a) * v * (1 if i < 30 else .3) + .8; P.append([round(x, 3) for x in (b[0] + .10 + .5 * u, b[1] + math.sin(a) * .15 * e + vy * u - 4.2 * u * u, b[2] + math.cos(a) * .32 * e + vz * u, q * min(1, u * 14 + .1) * (1 - u / L) ** .6, .5, vy - 8.4 * u, vz)])
    return P
# ---- cámara (coordenadas del avión) ----
K = [(T0 + .10, [4.6, -.6, 2.0], [-.4, -.5, 0], 52), (TSW + .02, [4.2, -1.5, 2.1], [-.55, -1.15, 0], 48), (TGI - .05, [2.7, -2.15, 2.5], [-.65, -1.15, 0], 44), (TGI + .75, [1.7, -2.4, 2.6], [-.70, -1.14, 0], 42), (TGI + 1.25, [2.8, -2.1, 3.4], [-.4, -.85, 0], 47), (V.t0(3) + .09, [6.0, .4, 3.7], [.1, .5, 0], 50), (MAN - .05, [5.0, 1.75, .9], [.2, 1.20, 0], 46), (MAN + .7, [4.35, 1.72, .10], [.2, 1.24, -.01], 45), (TPZ + .1, [4.30, 1.66, -.22], [.2, 1.20, 0], 46), (tw(3, "peces"), [4.15, 1.72, -.24], [.2, 1.22, -.05], 45.5),
     (tw(4, "contesta"), [4.15, 1.74, .15], [.2, 1.25, .02], 45), (P2, [3.95, 1.62, .55], [.2, 1.20, .13], 45), (HU + .15, [4.0, 1.64, .60], [.2, 1.20, .12], 45), (TPAL - .05, [4.2, 1.60, .8], [.2, 1.0, .05], 46), (TREL - .02, [6.2, .1, 3.0], [-.2, -.7, 0], 52), (TREL + .65, [7.4, -1.7, 3.5], [-.2, -1.8, 0], 54), (TTOC, [6.9, -3.6, 3.0], [.2, -3.9, 0], 55), (TTOC + .42, [6.7, -3.3, 2.7], [.2, -3.7, 0], 55),
     (ABA + .40, [6.6, 1.45, 1.75], [.2, 1.05, .0], 41), (TSAL - .10, [8.4, 1.6, 2.5], [.2, .75, -.05], 40), (TSAL + .30, [9.2, 1.7, 2.8], [.3, .85, -.05], 41), (T1 + .3, [9.6, 2.1, 2.9], [.3, .95, -.05], 43)]
def her(K, t, g):
    i = min(max([j for j in range(len(K)) if K[j][0] <= t] or [0]), len(K) - 2); a, b = K[i], K[i + 1]; p0, p3 = K[max(0, i - 1)], K[min(len(K) - 1, i + 2)]; h = b[0] - a[0]; u = cl((t - a[0]) / h); v = [g(q) for q in (p0, a, b, p3)]
    m1 = (v[2] - v[0]) / (b[0] - p0[0]) * h if i else 0; m2 = (v[3] - v[1]) / (p3[0] - a[0]) * h
    lim = 3 * abs(v[2] - v[1]); m1 = 0 if m1 * (v[2] - v[1]) < 0 else math.copysign(min(abs(m1), lim), m1); m2 = 0 if m2 * (v[2] - v[1]) < 0 else math.copysign(min(abs(m2), lim), m2)
    return (2 * u ** 3 - 3 * u * u + 1) * v[1] + (u ** 3 - 2 * u * u + u) * m1 + (3 * u * u - 2 * u ** 3) * v[2] + (u ** 3 - u * u) * m2
def cam(T):
    p = [her(K, T, lambda q: q[1][n]) for n in range(3)]; l = [her(K, T, lambda q: q[2][n]) for n in range(3)]; f = her(K, T, lambda q: q[3])
    a = TSAL + .42
    if T > TSAL - .05:     # sigue a la bomba: giro hacia el barco
        k = ss(TSAL + .26, TSAL + .64, T); b = bomba(T); g = [b[0], max(b[1], esea(T) + 1.2) + .8 * ss(a, a + .4, T), b[2]]; far = [60, -2.5, -1.5]; 
        d0 = [l[n] - p[n] for n in range(3)]; d1 = [g[n] - p[n] for n in range(3)]; d2 = [far[n] - p[n] for n in range(3)]; q1, q2 = math.hypot(*d1), math.hypot(*d2); d1 = V.mix([x / q1 for x in d1], [x / q2 for x in d2], .72 * ss(a + .16, a + .80, T)); n0, n1 = math.hypot(*d0), math.hypot(*d1); y0, y1 = math.atan2(d0[2], d0[0]), math.atan2(d1[2], d1[0]); dy = (y1 - y0) % (2 * math.pi)
        if dy > math.pi: dy -= 2 * math.pi
        y = y0 + dy * k; e = math.asin(d0[1] / n0) * (1 - k) + math.asin(d1[1] / n1) * k; l = [p[0] + 5 * math.cos(e) * math.cos(y), p[1] + 5 * math.sin(e), p[2] + 5 * math.cos(e) * math.sin(y)]; f = f - 8 * ss(a, a + .8, T)
    sh = .012 + .05 * imp(T, TPZ, 5, 1) + .10 * math.exp(-max(0, T - TTOC) * 4) * (T > TTOC) + .14 * math.exp(-max(0, T - TSAL) * 4) * (T > TSAL)
    p = [p[n] + sh * N(T * 7 + n, n) for n in range(3)]; l = [l[n] + sh * .8 * N(T * 6 + n, n + 4) for n in range(3)]; return p, l, f
def gotas_giro(T):
    P = []; r = random.Random(9)
    for i in range(150):
        t0 = TGI + .25 + r.random() * (TREL - TGI); a, z, sp, rr = r.random() * 6.28, r.uniform(-.55, .55), r.uniform(3, 5.5), r.uniform(.012, .030); u = T - t0
        if 0 <= u < .45 and (T < TGI + 2.2 or T > TPAL - .2): k = ss(TGI + .2, TGI + 1.2, t0); vx, vy = -math.sin(a) * sp * k - 1.5, math.cos(a) * sp * k; q = rr * (1 - u / .45) ** .6; P.append([round(x, 3) for x in (B0[0] + math.cos(a) * .44 + vx * u - 6 * u * u, B0[1] + math.sin(a) * .44 + vy * u - 4.9 * u * u, z + z * u * 2, q, vx - 12 * u, vy - 9.8 * u, z)])
    return P
def gotas_spl(T, ev):
    P = []
    for e in ev:
        w = tau(T) - tau(e['T']); r = random.Random(e['sd'])
        if not .16 < w < 1.5: continue
        for i in range(e['n']):
            a = r.random() * 6.28; v = r.uniform(1.2, 3.6) * e['s']; vy = r.uniform(3.5, 8.8) * e['s'] ** .6; q = r.uniform(.025, .065) * e['s'] * max(0, 1 - w / 1.5) ** .6; y = .9 * e['s'] + vy * w - 4.9 * w * w
            if y > 0 and q > .004: P.append([round(x, 3) for x in (e['x'] - (mar(T) - mar(e['T'])) * e['c'] + math.cos(a) * (.95 * e['s'] + v * w), esea(T) + y, e['z'] + math.sin(a) * (.95 * e['s'] + v * w), q, math.cos(a) * v, vy - 9.8 * w, math.sin(a) * v)])
    return P
# c = cuánto se queda atrás con el agua; s tamaño; T tiempo
EV = [dict(T=TTOC, x=.25, z=0., s=1.25, h=2.5, T0=.80, back=.40, c=.45, n=34, sd=3, r0=.42, r1=1.2, fl=1.), dict(T=TSAL - .05, x=4.7, z=1.0, s=1.35, h=3.6, T0=.95, back=.15, c=.10, n=46, sd=8, r0=.45, r1=.95, fl=.8),
      dict(T=TR2, x=bomba(TR2)[0], z=bomba(TR2)[2], s=2.2, h=2.3, T0=1.0, back=.3, c=.12, n=26, sd=13, r0=.4, r1=1.2, fl=1.)]
def estado(i):
    T = i / 30
    if i < ISW:       # sigue la cabina: la cámara baja y el suelo pasa por delante
        j = i - I0; s = C.estado(C.NF - 1); s['t'] = round(s['t'] + (j + 1) / 30, 4); u = (T - T0); d = 1.9 * ss(0, TSW - T0 + .1, T - T0) ** 1.6; s['p'][1] = round(s['p'][1] - d * .55, 4); s['l'][1] = round(s['l'][1] - d, 4); s['idx'] = i
    else:
        k = int(round(i)) - ISW; p, l, f = cam(T); sea = esea(T); y = sea + 5.6; b = bomba(T); un = p[1] < -2.7 or T > TSAL + .85
        s = dict(idx=i, t=round(tau(T), 4), ext=1, p=[round(p[0], 4), round(p[1] - y, 4), round(p[2], 4)], l=[round(l[0], 4), round(l[1] - y, 4), round(l[2], 4)], fov=round(f, 3), tilt=[round(epitch(T), 4), round(eroll(T), 4)], sea=round(sea, 3), ship=round(330 - 20.8 * (T - TSAL), 2), shipz=14,
                 yk=[[round(egiro(T), 4), 0]] * 2, bomb=round(ang(T), 4), bo=[round(x, 4) for x in b], arc=round(ss(TGI + .45, TGI + 1.1, T) * (1 if T < TREL else .9), 3), est=round(1 - ss(TREL, TREL + .9, T), 3), sh=round(1 - .5 * ss(TREL, TREL + .9, T), 3), chars=[], fx=[])
        if not un: s['chars'] = [actor('pi', SZ, SP[k], KP, T), actor('cp', -SZ, SC[k], KC, T)]
        z = pez(T)
        if z: s['fx'].append(z)
        spl, foam = [], []
        for e in EV:
            w = tau(T) - tau(e['T']); xx = round(e['x'] - (mar(T) - mar(e['T'])) * e['c'], 3)
            spl.append(dict(x=xx, z=e['z'], u=round(w, 4), T=e['T0'], s=e['s'], h=e['h'], back=e['back'], sd=e['sd'], r0=e['r0'], r1=e['r1'], fl=e['fl']))
            if 0 < w < 2.2: foam.append([xx, e['z'], round(e['s'] * (1.0 + 2.6 * min(1, w) ** .6), 3), round((1 - w / 2.2) ** .7, 3)])
        if TTOC + .2 < T < TSAL: foam.append([round(b[0], 3), round(b[2], 3), round(.9 + .5 * lin(TTOC, TSAL, T), 3), round(.55 + .45 * lin(TSAL - .6, TSAL, T), 3)])
        s['spl'] = spl; s['foam'] = foam; G = gotas_giro(T) if T < TREL + .4 else gotas_spl(T, EV)
        if abs(T - TPZ) < 1: G = G + gotas_pez(T)
        fw = [l[n] - p[n] for n in range(3)]; fn = math.hypot(*fw); G = [g for g in G if sum((g[n] - p[n]) * fw[n] for n in range(3)) / fn > (2.4 if abs(T - TPZ) > 1 else 1.6)]
        if G: s['fx'].append(dict(t='agua', pts=G))
    H = 2700; u = lin(TSW - .20, TSW + .20, T)
    if 0 < u < 1: s['fx'] = s['fx'] + [dict(t='suelo', y=round(1920 - (1920 + H) * u, 1), h=H)]
    return s
if __name__ == '__main__':
    fr = [int(round(float(x) * 30)) for x in _A[1].split(',')] if len(_A) > 1 else range(I0, I1); json.dump([estado(i) for i in fr], open(_A[0], 'w'))
    if len(_A) == 1:      # latigazo de cámara: 13 sub-fotogramas para el desenfoque de movimiento
        b0, b1 = int((TSAL + .30) * 30), int((TSAL + .86) * 30) + 1; json.dump([dict(estado(i + (j - 6) / 13 * .6), idx=i * 100 + j) for i in range(b0, b1) for j in range(13)], open('blur.json', 'w'))
    json.dump([x for x in V.WORDS if x[1] <= T1 + .1], open('words_2.json', 'w'))
    print('tramo %.2f–%.2f · %d fotogramas' % (T0, T1, I1 - I0), {k: round(v, 2) for k, v in dict(TSW=TSW, TGI=TGI, MAN=MAN, TPZ=TPZ, TPF=TPF, TPAL=TPAL, TREL=TREL, TTOC=TTOC, ABA=ABA, TSAL=TSAL, TR2=TR2).items()})
