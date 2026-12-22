"""87 v4 · TRAMO 6 (57,6–65,3 s) FINAL: el capitán sale a flote y busca su taza → el pez la lleva de casco → el avión pasa rozando el agua y su espuma
nos mete en la cabina → el copiloto, muy serio: «Bueno… los peces están a salvo» → ¡plaf!, el pez (con la taza) contra el cristal. SIN CORTES.
  python3 clip87o.py salida.json [T,T,…]"""
import sys, json, math, os, random
_A = sys.argv[1:]; sys.argv = [sys.argv[0]]; sys.path.insert(0, os.path.dirname(os.path.realpath(__file__))); import clip87n as K5, clip87d as E
M, V, Q = K5.M, K5.V, K5.Q; ss, lin, cl, N, tw, mix, imp = K5.ss, K5.lin, K5.cl, K5.N, K5.tw, V.mix, E.imp; SZ, VOL = E.SZ, E.VOL
I0 = K5.I1; T0 = I0 / 30; T1 = V.TOT; I1 = int(round(T1 * 30))
SUB = tw(14, "acaba") + .10; GOR = tw(14, "agua") + .06; BUS = tw(14, "buscando"); PEZ = tw(14, "taza") - .22; AV = V.t0(15) + .30; OL = AV + .05; PLF = V.t1(15) + .22
CP = [-12.4, 0., 6.4]; FP = [-12.02, 0., 7.36]
def ola(T):
    u = (T - (OL - .22)) / .50
    return dict(t='ola', a=round(-420 + 4400 * u, 1), b=round(-420 + 4400 * u - 2250, 1), k=round(T * 9, 2)) if 0 <= u <= 1 else None
# ================= EN EL AGUA =================
_c0, _c1 = K5.cam(T0 - .1), K5.cam(T0)
KC = [(T0 - .1, *_c0), (T0, *_c1), (SUB + .02, [-16.6, 1.75, 10.1], [-12.1, .95, 6.1], 54), (GOR, [-15.8, 1.15, 9.45], [-12.35, .86, 6.35], 49), (PEZ - .05, [-15.55, 1.02, 9.55], [-12.25, .74, 6.65], 48), (PEZ + .44, [-15.40, 1.0, 9.75], [-12.05, .74, 6.75], 47), (AV - .44, [-14.5, 1.05, 11.4], [-13.25, 1.75, 4.6], 58), (AV + .3, [-14.1, 1.15, 12.2], [-13.6, 2.7, 4.0], 62)]
def cam(T): return [K5.her(KC, T, lambda q: q[1][n]) for n in range(3)], [K5.her(KC, T, lambda q: q[2][n]) for n in range(3)], K5.her(KC, T, lambda q: q[3])
W = 1.30       # altura del cuerpo a la que queda el agua
KA = [(T0, dict(lean=0, h=[0, -10, 0], L=[-.55, 2.5, .2], R=[.55, 2.5, .2], lk=[0, -8], f='k_sorpresa')), (SUB + .16, dict(lean=-4, h=[-4, -16, -6], L=[-.78, 1.55, .25], R=[.80, 1.60, .25], lk=[0, 2])), (SUB + .42, dict(lean=3, h=[4, 4, 5], L=[-.74, 1.36, .30], R=[.76, 1.42, .30], lk=[8, 0])), (GOR, dict(lean=0, h=[0, 22, 0], lk=[0, -12])), (GOR + .20, dict(h=[0, -4, -4], lk=[0, 6], f='k_chulo')),
      (BUS - .06, dict(lean=-9, h=[-20, 14, -12], L=[-.88, 1.40, .30], R=[.50, 1.44, .40], lk=[-15, 8], f='k_rabia')), (BUS + .24, dict(lean=8, h=[18, 12, 11], L=[-.50, 1.42, .40], R=[.86, 1.38, .34], lk=[13, 10])), (PEZ + .14, dict(lean=-5, h=[4, -20, -7], L=[-.72, 1.75, .25], R=[.62, 1.70, .25], lk=[15, 4], f='k_sorpresa')), (PEZ + .42, dict(lean=6, h=[16, 4, 8], L=[-.66, 1.42, .3], R=[.55, 1.46, .35], lk=[15, 5])), (AV - .42, dict(lean=-4, h=[-12, -16, -9], lk=[-14, -10], L=[-.74, 1.9, .2], R=[.66, 1.8, .2]))]
SA = Q.quieto(KA, 0., 3., T1 - T0, T0)
def capi(T, p):
    s = SA[min(len(SA) - 1, int(round((T - T0) * 30)))]; k = s['k']; u = T - SUB
    y = K5.vuelo(T)[1] if T < SUB - .12 else -W + mix(-3.0, 0, ss(-.12, .14, u)) + (.34 * math.exp(-max(0, u) * 4.2) * math.sin(max(0, u - .02) * 11.) if u > 0 else 0) + .045 * math.sin(T * 3.1) - .10 * imp(T, GOR, 9, 16)
    ft = [CP[0], y, CP[2]]; F = M.base(p, ft); L, Rr = list(s['L']), list(s['R'])
    if BUS - .05 < T < PEZ: L[0] += .10 * math.sin(T * 19); Rr[0] += .10 * math.sin(T * 19 + 2)       # palpa el agua
    if T > GOR + .02: hat = {}
    else: hat = dict(noHat=True)
    c = dict(who='ca7', id='ca7', foot=[round(x, 4) for x in ft], noCast=True, vol=1, zBias=.10, lean=round(s['lean'], 2), head=[round(x, 1) for x in s['head']], squash=round(s['sq'] + .10 * imp(T, GOR, 11, 24), 4), look=k['lk'], wt=round(T, 3), autoRot=1, reach=dict(L=[round(x, 4) for x in F(L)], R=[round(x, 4) for x in F(Rr)]),
             armLen={n: round(300 + 130 * ss(1.75, 2.2, h[1])) for n, h in (('L', L), ('R', Rr))}, pose={n: dict(d=[60, -560] if h[1] > 1.75 else [150, -120], hand='fist', front=1) for n, h in (('L', L), ('R', Rr))}, **hat)
    c.update(V.cara(T, [(a, d['f']) for a, d in KA if 'f' in d]))
    if SUB < T < SUB + .45: c['talk'] = .8
    return c
def gorra(T):       # la gorra baja del cielo y se le encaja
    if not GOR - .62 < T <= GOR + .02: return None
    v = GOR - T; y = 1.06 + 7.5 * v + 4.5 * v * v
    return dict(hatOf='ca7', who='ca7', id='gorra', foot=[CP[0] + .5 * v, round(y, 4), CP[2] + .2 * v], pivot=[590, 420], rot=round(-520 * v, 1), zBias=6, noCast=True)
def pezagua(T):
    if T < PEZ - .02 or T > OL + .06: return []
    u = T - PEZ; y = mix(-.75, .10, ss(0, .16, u)) + .20 * math.exp(-u * 5) * math.sin(u * 15) + .03 * math.sin(T * 3.4 + 1); g = .5 + .5 * math.sin(T * 13); bl = max(0, 1 - abs(u - .52) / .07)
    f = dict(t='pez', w=.86, p=[FP[0], round(y, 4), FP[2]], ras=.0, al=round(T * 12, 3), ang=round(.62 + .05 * math.sin(T * 4), 4), b=round(.18 * math.sin(T * 9), 4), c=0., m=round(.15 + .55 * g * ss(.2, .4, u), 3), lk=[-.75, -.35] if T < AV - .36 else [-.5, -.8], pa=round(bl, 3), taza=1, tz=round(-26 * math.exp(-u * 6) * abs(math.sin(u * 14)), 2), tr=round(.10 * math.exp(-u * 3) * math.sin(u * 16), 3), sx=1, sy=1, **{'as': round(ss(AV - .36, AV - .2, T), 3)})
    return [f, dict(t='collar', p=[FP[0], 0, FP[2]], r=round(165 * ss(.0, .25, u)) + 1, dy=8, a=round(T * 5 + 2, 3), k=round(ss(0, .2, u), 3))]
# avión: viene rozando el agua, paralelo al barco, y nos pasa por encima
def avion(T):
    if T < AV - .75: return None
    v = T - AV; return dict(p=[round(-13.6 + 1.2 * v, 3), round(6.6 + .3 * math.sin(T * 5) + 5 * max(0, -v - .25) ** 2, 3), round(1.5 + 118 * v, 3)], r=[round(.10 * math.sin(T * 3), 4), round(-math.pi / 2, 4), 0.])
def chorro(T):      # agua que levantan las hélices y gotas que escurren del capitán
    P = []; r = random.Random(4)
    for i in range(90):
        t0 = SUB + r.uniform(-.02, .10); u = T - t0; a = r.random() * 6.28; v = r.uniform(.6, 2.2); vy = r.uniform(2.5, 5.6); y = .1 + vy * u - 5 * u * u
        if 0 < u < .72 and y > 0: P.append([round(x, 3) for x in (CP[0] + math.cos(a) * (.4 + v * u), y, CP[2] + math.sin(a) * (.4 + v * u), r.uniform(.02, .055), math.cos(a) * v, vy - 10 * u, math.sin(a) * v)])
    for i in range(20):
        t0 = PEZ + r.uniform(-.02, .05); u = T - t0; a = r.random() * 6.28; v = r.uniform(.3, 1.2); vy = r.uniform(1.8, 3.6); y = .05 + vy * u - 5 * u * u
        if 0 < u < .5 and y > 0: P.append([round(x, 3) for x in (FP[0] + math.cos(a) * (.25 + v * u), y, FP[2] + math.sin(a) * (.25 + v * u), r.uniform(.012, .034), math.cos(a) * v, vy - 10 * u, math.sin(a) * v)])
    a = avion(T)
    if a and T > AV - .55:
        for i in range(230):
            w = r.random() * .5; t0 = AV - .55 + r.random() * .62; u = T - t0; b = avion(t0)['p']; sd = r.choice((-1, 1)) * r.uniform(1.5, 6.5); vx, vy = r.uniform(-4, 4), r.uniform(4, 10); y = .1 + vy * u - 7 * u * u
            if 0 < u and y > 0: P.append([round(x, 3) for x in (b[0] + sd + vx * u, y, b[2] - 2 + 26 * u, r.uniform(.07, .22), vx, vy - 14 * u, 26)])
    return P
def humo(T):        # columna del boquete, seguida
    o = []; r = random.Random(12); n = 60
    for i in range(n):
        t0 = K5.BO + .75 + i * .075 + r.random() * .05; w = T - t0; a, b = r.uniform(-.8, .8), r.uniform(.8, 1.2)
        if 0 < w < 2.2 and t0 > K5.BO + 1.2: h = K5.enbarco([K5.xs(-1.2) - .15, -.9, K5.Z + a], T - min(w, .3)); o.append([round(x, 3) for x in (h[0] - .3 - .45 * w, h[1] + 3.6 * w, h[2] + a * .7 * w - .9 * w, (.22 + .60 * w) * b * (1 - ss(1.5, 2.2, w)) + .02)] + [5, 0])
    return o
def estadoA(i):
    T = i / 30; s = K5.estado(i); p, l, f = cam(T); sh = .010 + .05 * math.exp(-max(0, T - T0) * 6) + .10 * ss(AV - .35, AV, T); p = [p[k] + sh * N(T * 17 + k, k) for k in range(3)]; l = [l[k] + sh * N(T * 15 + k, k + 4) for k in range(3)]; p[1] = max(.35, p[1])
    s.update(p=[round(x, 4) for x in p], l=[round(x, 4) for x in l], fov=round(f, 3), chars=[c for c in (K5.figura('cw', T, p), capi(T, p), gorra(T)) if c], somb=17)
    s['nub'] = [e for e in s.get('nub', []) if e[4] != 5 or e[1] > 13] + humo(T); s['nubw'] = .075
    fx = [e for e in s['fx'] if e['t'] not in ('ola',)]
    fx = [dict(e, pts=[g for g in e['pts'] if math.dist(g[:3], p) > 7]) if e['t'] == 'agua' else e for e in fx]; s['fx'] = fx
    if T > SUB + .42: fx.append(dict(t='collar', p=[CP[0], 0, CP[2]], r=round(190 * ss(.36, .62, T - SUB)), dy=36, a=round(T * 5, 3), k=round(ss(0, .3, T - SUB), 3))); s['foam'] = s['foam'][:5] + [[CP[0], CP[2], 1.25, round(.55 * ss(0, .4, T - SUB), 3)]]
    fx += pezagua(T); G = chorro(T); fw = [l[n] - p[n] for n in range(3)]; fn = math.hypot(*fw); G = [g for g in G if sum((g[n] - p[n]) * fw[n] for n in range(3)) / fn > 1.6]
    cara = [CP[0], .75, CP[2]]; dc = math.dist(cara, p); lim = .75 * ss(.12, .3, T - SUB)
    lej = lambda g: math.dist([p[k] + (g[k] - p[k]) * dc / max(.1, math.dist(g[:3], p)) for k in range(3)], cara) > lim
    G = [g for g in G if lej(g)]
    for e in fx:
        if e['t'] == 'agua': e['pts'] = [g for g in e['pts'] if lej(g)]
    if G: fx.append(dict(t='agua', pts=G))
    for e in s['spl']:
        if e['s'] == 1.9: e['u'] = round(e['u'] + 1.1 * max(0, T - T0) ** 1.2, 4)       # la salpicadura de la caída se aparta antes
    s['spl'] = [e for e in s['spl'] if e['u'] < e['T']]
    for tt, x, S, h, TT in ((SUB, CP, .95, .95, .62), (PEZ, FP, .55, 1.2, .55)):
        w = T - tt
        if 0 < w < TT and len(s['spl']) < 8: s['spl'].append(dict(x=x[0], z=x[2], u=round(w, 4), T=TT, s=S, h=h, back=.3, sd=int(tt * 3) % 9, r0=.35, r1=.8, fl=.8))
    a = avion(T)
    if a:
        s['avion'] = a; q = a['p']
        for w, z, fc in (('pi', SZ, 'k_contento'), ('cp', -SZ, 'k_chulo')): s['chars'].append(dict(who=w, id=w, foot=[round(q[0] - z, 4), round(q[1] - .28, 4), round(q[2] - .02, 4)], sinP=1, noShadow=1, noCast=True, zBias=.16, face=fc, pose={n: dict(d=[90, 120], hand='fist', front=1) for n in 'LR'}))
    o = ola(T)
    if o: fx.append(o)
    return s
# ================= CABINA (motor del tramo 2 con el reloj corrido) =================
TK = OL; IK = int(round(TK * 30)); PZ0 = PLF - .40; GP = [1.24, .86, -.02]
E.tau = lambda T: T - 40; E.TSW, E.ISW, E.I1 = TK, IK, I1; _ep = E.epitch
E.heave = lambda T: .05 * math.sin((T - 40) * 2.0) - .015 * N((T - 40) * 5) - .05 * imp(T, PLF, 5, 15)
E.epitch = lambda T: _ep(T) + .05 * imp(T, PLF, 4, 13); E.eroll = lambda T: .075 * math.sin((T - 40) * 1.55 + .5) + .018 * N((T - 40) * 3) + .05 * imp(T, PLF, 4, 13)
SER, BUE, LOS, PCS, SAL = tw(15, "serio"), tw(15, "Bueno"), tw(15, "los"), tw(15, "peces"), tw(15, "salvo")
KP = [(0, dict(lean=-3, h=[0, 0, -4], L=[.10, 1.80, SZ + .34], R=VOL, lk=[4, 0], f='k_contento')), (TK + .30, dict(L=[.10, 1.96, SZ + .42], h=[4, -12, 6], lean=3)), (TK + .56, dict(L=[.10, 1.80, SZ + .34], h=[-4, 4, -6], lean=-3)), (TK + .82, dict(L=VOL, h=[4, -4, 5], lean=2)), (SER - .10, dict(lk=[13, 0], h=[8, 0, 7])), (BUE - .1, dict(f='k_chulo', lean=3, h=[8, 4, 8], lk=[13, 0])), (LOS - .1, dict(h=[4, -4, 4], lean=0)), (PCS + .1, dict(h=[-4, 8, -5], lk=[10, 4])), (SAL + .06, dict(f='k_contento', lean=-4, h=[-6, -10, -8], lk=[12, 0])),
      (PLF - .02, dict(lean=-8, h=[-18, -12, -10], f='k_sorpresa', lk=[8, 8])), (PLF + .42, dict(lean=0, h=[4, 6, 4], lk=[9, 9])), (PLF + .80, dict(f='k_contento', lean=4, h=[8, -8, 8], lk=[13, 0]))]
KC2 = [(0, dict(lean=0, h=[0, 4, 0], L=VOL, R=VOL, lk=[0, 0], f='k_chulo')), (SER - .05, dict(h=[0, 8, 0], lean=1)), (SER + .16, dict(h=[0, -4, 0])), (BUE - .16, dict(lean=-3, h=[-6, 10, -6], lk=[-12, 2])), (BUE + .26, dict(h=[-6, 0, -5])), (LOS - .10, dict(lean=2, h=[2, 0, 3], lk=[0, 0], R=[.32, 1.15, -SZ - .46])), (PCS - .05, dict(R=[.32, 1.42, -SZ - .48], h=[0, -8, 4])), (PCS + .26, dict(R=[.32, 1.18, -SZ - .46], h=[0, 6, -3])), (SAL - .03, dict(R=VOL, h=[0, 14, 0], lean=0)), (SAL + .2, dict(h=[0, 0, 0])),
       (PLF - .02, dict(lean=5, h=[10, -20, 8], lk=[-9, 9], f='k_sorpresa', L=[.16, 1.62, -SZ + .31], R=[.16, 1.62, -SZ - .31])), (PLF + .48, dict(lean=2, h=[0, 10, 3], lk=[-9, 10], L=[.34, 1.08, -SZ + .30], R=VOL)), (PLF + .92, dict(f='k_chulo', lean=-2, h=[0, 4, -3], lk=[0, 0], L=VOL))]
SP, SC = E.sim(KP, SZ, 1.), E.sim(KC2, -SZ, 4.)
def actor(who, z, s, ks, T):
    c = E.actor(who, z, s, ks, T); c.pop('talk', 0)
    if who == 'cp': c.update(V.habla(T, 15, "Bueno"))
    return c
E.TPZ, E.PZ0, E.GP, E.TPF, E.PZF, E.PEC, E.WPZ = PLF, PZ0, GP, 99., 99.5, PLF + .72, .80
def pez(T):
    f = E.pez(T)
    if not f: return None
    u = T - PLF; f['taza'] = 1; f['tz'] = round(-34 * math.exp(-max(0, u) * 5) * abs(math.sin(max(0, u) * 13)), 2); f['tr'] = round(.05 * math.sin(T * 11) + .16 * math.exp(-max(0, u) * 4) * math.sin(u * 20), 3)
    if u > .62: f['lk'] = [.55, -.72]
    return f
KK = [(TK - .1, [7.6, 1.9, 2.6], [.3, 1.05, .1], 48), (TK + .35, [5.6, 1.75, 1.0], [.2, 1.18, .03], 46), (SER - .05, [4.1, 1.66, -.25], [.2, 1.24, -.16], 44), (BUE, [3.55, 1.60, -.72], [.2, 1.25, -.30], 42), (LOS, [3.45, 1.60, -.78], [.2, 1.26, -.31], 41), (SAL + .1, [3.55, 1.62, -.62], [.2, 1.24, -.27], 42), (PLF + .12, [4.35, 1.64, -.24], [.2, 1.16, -.02], 45), (PLF + .8, [4.25, 1.66, -.20], [.2, 1.17, -.02], 45), (T1 + .1, [4.05, 1.66, -.16], [.2, 1.18, -.02], 45)]
def estadoB(i):
    T = i / 30; k = i - IK; p = [E.her(KK, T, lambda q: q[1][n]) for n in range(3)]; l = [E.her(KK, T, lambda q: q[2][n]) for n in range(3)]; f = E.her(KK, T, lambda q: q[3]); sh = .010 + .05 * imp(T, PLF, 5, 1); p = [p[n] + sh * N(T * 7 + n, n) for n in range(3)]; l = [l[n] + sh * .8 * N(T * 6 + n, n + 4) for n in range(3)]
    sea = -5.6 - .10 * math.sin((T - 40) * 2.0) + .03 * N((T - 40) * 5); y = sea + 5.6
    s = dict(idx=i, t=round(T - 40, 4), ext=1, p=[round(p[0], 4), round(p[1] - y, 4), round(p[2], 4)], l=[round(l[0], 4), round(l[1] - y, 4), round(l[2], 4)], fov=round(f, 3), tilt=[round(E.epitch(T), 4), round(E.eroll(T), 4)], sea=round(sea, 3), ship=round(-150 - 42 * (T - TK), 2), shipz=46, yk=[[round(E.egiro(T), 4), 0]] * 2, bo=0, est=1, sh=1, chars=[actor('pi', SZ, SP[k], KP, T), actor('cp', -SZ, SC[k], KC2, T)], fx=[])
    z = pez(T)
    if z:
        s['fx'].append(z); G = E.gotas_pez(T); fw = [l[n] - p[n] for n in range(3)]; fn = math.hypot(*fw); G = [g for g in G if sum((g[n] - p[n]) * fw[n] for n in range(3)) / fn > 1.6]
        if G: s['fx'].append(dict(t='agua', pts=G))
    o = ola(T)
    if o: s['fx'].append(o)
    return s
def estado(i): return estadoA(i) if i < IK else estadoB(i)
if __name__ == '__main__':
    fr = [int(round(float(x) * 30)) for x in _A[1].split(',')] if len(_A) > 1 else range(I0, I1); json.dump([estado(i) for i in fr], open(_A[0], 'w')); print('tramo %.2f–%.2f · %d' % (T0, T1, I1 - I0), {k: round(v, 2) for k, v in dict(SUB=SUB, GOR=GOR, BUS=BUS, PEZ=PEZ, AV=AV, SER=SER, BUE=BUE, PLF=PLF).items()})
