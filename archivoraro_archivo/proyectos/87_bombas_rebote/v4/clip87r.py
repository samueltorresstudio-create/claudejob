"""87 v4 · TRAMO 3 v2 (24,8–31,0 s) «Verás»: LA PIEDRA. El excursionista la lanza al aire, coge impulso y la tira de lado, paralela a la orilla: tres botes con
ondas, él corre detrás; a cámara lenta va rasante y girando; toca el agua y se levanta. La cámara va pegada a la piedra a ras de agua. SIN CORTES dentro.
  python3 clip87r.py salida.json [T,T,…]      (sustituye a clip87l.py, que se queda por sus funciones)"""
import sys, json, math, os, random
_A = sys.argv[1:]; sys.argv = [sys.argv[0]]; sys.path.insert(0, os.path.dirname(os.path.realpath(__file__))); import clip87l as Q
C, V = Q.C, Q.V; ss, lin, cl, N, tw, imp, mix = C.ss, C.lin, C.cl, C.N, C.tw, C.imp, V.mix
T0, T1 = V.CUT1, V.CUT2; I0, I1 = int(round(T0 * 30)), int(round(T1 * 30))
TOS = T0 + .16; TIR = max(tw(7, "tirar") + .40, TOS + 1.13); B1 = TIR + .34; B2 = max(tw(7, "plana") + .24, B1 + .32); B3 = max(tw(7, "río") + .16, B2 + .32); RAS = tw(7, "Rasante"); GIR = tw(7, "girando"); TOC = tw(7, "tocar") + .30; LEV = tw(7, "levanta")
# ---- terreno (igual que en mundo87.js) ----
n2 = lambda x, z: .5 * math.sin(x * 1.3 + z * .7) + .3 * math.sin(x * 2.9 - z * 1.9 + 1) + .2 * math.sin(x * 5.1 + z * 4.3 + 2)
shore = lambda z: .55 + .34 * math.sin(z * .8 + .6) + .16 * math.sin(z * 2.3) + .05 * z * z * .10
def alt(x, z):
    d = shore(z) - x
    return max(-.9, d * .42) if d < 0 else .24 * (1 - math.exp(-d * 1.7)) + max(0, d - 2.6) * .05 + .035 * n2(x * 1.4, z * 1.4) * min(1, d * 1.5)
# ---- tiempo del mundo: normal → cámara lenta en «rasante y girando» → se recupera al levantarse ----
def rate(T): return 1 - .74 * ss(B3 + .04, B3 + .42, T) * (1 - .55 * ss(LEV + .02, LEV + .35, T))
_W = [0.]
for _i in range(1, 240 * 9): _W.append(_W[-1] + rate(T0 + _i / 240) / 240)
def W(T): x = cl((T - T0) * 240, 0, len(_W) - 2); i = int(x); return _W[i] + (_W[i + 1] - _W[i]) * (x - i)
Z0 = .55; XP = 2.35
def hz0(T): return Z0
# ---- actuación (manos relativas a los pies: [hacia cámara, altura, izquierda de la pantalla]) ----
KM = [(T0, dict(lean=-2, h=[-2, 0, -4], L=[.30, 1.20, .62], R=[.05, .92, -.42], lk=[-10, 6], f='k_chulo')), (TOS + .02, dict(L=[.30, 1.50, .60], h=[-6, -14, -7], lk=[-12, -10])), (TOS + .16, dict(L=[.30, 1.26, .60], lk=[-12, -12])), (TOS + .40, dict(L=[.30, 1.08, .60], h=[-2, 12, -3], lk=[-11, 8])), (TOS + .54, dict(L=[.30, 1.24, .60], h=[4, 0, 5], lk=[10, 2], f='k_contento', lean=3)),
      (TIR - .52, dict(lean=-17, h=[-22, 12, -15], L=[-.05, 1.00, 1.22], R=[.30, 1.50, -.85], lk=[14, 5], f='k_esfuerzo')), (TIR - .10, dict(lean=15, h=[20, 8, 13], L=[.48, .72, -.42], R=[-.10, 1.20, -.55], lk=[14, 9])), (TIR + .04, dict(L=[.55, .80, -.95])), (TIR + .30, dict(lean=9, h=[14, 0, 8], L=[.15, 1.30, .42], R=[.25, 1.05, -.80], lk=[14, 10], f='k_contento')),
      (B3, dict(lean=11, h=[18, 8, 10], f='k_sorpresa', lk=[13, 12])), (GIR - .05, dict(lean=8, h=[14, 14, 8], R=[.45, .98, -.90])), (TOC - .15, dict(lean=6, h=[10, 22, 6], L=[.15, 1.55, .55], R=[.25, 1.40, -.85], lk=[10, 14])), (TOC + .18, dict(lean=-7, h=[-8, -20, -8], lk=[6, 2])), (LEV + .06, dict(L=[.05, 2.75, .62], R=[.05, 2.75, -.62], f='k_contento', lean=0, h=[0, -22, 0], lk=[4, -8]))]
SM = Q.quieto(KM, 0., 2., T1 - T0, T0)
def sm(T): return SM[min(len(SM) - 1, max(0, int(round((T - T0) * 30))))]
H0X = -.55
def mano(T): h = sm(T)['L']; y = alt(H0X, Z0); return [H0X + h[0] + .06, y + h[1] + .07, Z0 + h[2]]
# ---- piedra ----
VS = 4.4
_h = mano(TIR); PB = [(TIR, _h[2]), (B1, _h[2] - VS * .34 - .12)]
for _b in (B2, B3): PB.append((_b, PB[-1][1] - VS * (_b - PB[-1][0]) * .92))
ZT = PB[-1][1] - VS * .92 * (W(TOC) - W(B3))
def xz(T): return mix(_h[0], XP, ss(TIR, B1 + .05, T) ** .85)
def piedra(T):      # posición, cabeceo tx, vuelco tz (enseña la cara de arriba a la cámara)
    if T < TIR:
        h = mano(T); u = T - TOS
        if 0 < u < .42: k = u / .42; return [h[0], max(h[1], mix(mano(TOS)[1], mano(TOS + .42)[1], k) + .62 * 4 * k * (1 - k)), h[2]], 2 * math.pi * 1.0 * ss(0, 1, k), -.30
        return h, 0, -.12 - .25 * ss(TIR - .5, TIR - .2, T)
    x = xz(T)
    for (a, za), (b, zb) in zip(PB, PB[1:]):
        if T < b:
            u = lin(a, b, T); y0 = _h[1] if a == TIR else .05; hh = .10 if a == TIR else .34 if a == B1 else .26
            return [x, mix(y0, .05, u ** (1.5 if a == TIR else 1)) + hh * 4 * u * (1 - u), mix(za, zb, u)], .16 - .20 * u, -.42 * ss(TIR, TIR + .2, T)
    w = W(T) - W(B3); D = W(TOC) - W(B3); z = PB[-1][1] - VS * .92 * w
    if T < TOC: u = w / D; return [x, .055 + .155 * 4 * (u ** .75) * (1 - u ** .75) + .006 * math.sin(T * 9), z], .10, -.42 - .20 * ss(GIR - .1, GIR + .4, T) * (1 - ss(TOC - .4, TOC, T))
    v = T - TOC; k = ss(.10, .9, v); return [x + .30 * v + .75 * max(0, v - .45) ** 2, .05 + .16 * ss(0, .3, v) + .98 * max(0, v - .22) + .55 * max(0, v - .7) ** 2, ZT - .70 * v + .22 * v * v], .12 + .30 * k, -.40 - .62 * k
def giro(T): return 0. if T < TIR else -(W(T) - W(TIR)) * 25.
# ---- el excursionista: corre detrás por la orilla ----
def zp(T): return piedra(T)[0][2]
FIN = ZT + .62
def zr(T):
    a = max(FIN - .25, zp(T) + mix(.80, .46, ss(B1, B3, T)) - .10 * ss(B3, TOC, T)); return mix(Z0, min(Z0, a), ss(TIR + .10, B2 + .12, T))
def corre(T): return ss(TIR + .12, TIR + .34, T) * (1 - ss(TOC - .05, TOC + .22, T))
_D = [0.]
for _i in range(1, 240 * 9): _D.append(_D[-1] + abs(zr(T0 + _i / 240) - zr(T0 + (_i - 1) / 240)))
def fase(T): return _D[int(cl((T - T0) * 240, 0, len(_D) - 1))] / 1.75 * 2 * math.pi
def salto(T): u = T - LEV - .10; return .42 * abs(math.sin(u * 6.6)) * ss(0, .06, u) if u > 0 else 0
def chico(T):
    s = sm(T); k = s['k']; c0 = corre(T); f = fase(T); z = zr(T); x = mix(H0X, shore(z) - 1.02, ss(TIR + .1, B2, T)); y = alt(x, z); lento = ss(B3, B3 + .4, T)
    j = salto(T) + c0 * (.10 + .16 * lento) * abs(math.sin(f)) ** 1.0; L, R = list(s['L']), list(s['R']); a = c0 * (1 - .35 * lento)
    L = [L[0] + .10 * a * math.sin(f), L[1] + .20 * a * math.sin(f), L[2] - .22 * a * math.cos(f)]; R = [R[0] - .10 * a * math.sin(f), R[1] - .20 * a * math.sin(f), R[2] - .22 * a * math.cos(f) * (1 - .6 * lento)]
    F = lambda h: [round(x + h[0], 4), round(y + j + h[1], 4), round(z + h[2], 4)]
    up = lambda q: q[1] > 1.95
    c = dict(who='mo', id='mo', foot=[round(x, 4), round(y + j, 4), round(z, 4)], air=round(j, 4), lean=round(s['lean'], 2), head=[round(q, 1) for q in s['head']], squash=round(s['sq'] - .02 * c0 * math.cos(2 * f), 4), look=k['lk'], wt=round(T, 3), zBias=.1, reach=dict(L=F(L), R=F(R)), autoRot=1, armLen={n: round(310 + 60 * ss(.85, 1.2, abs(q[2])) + 130 * ss(2.0, 2.6, q[1])) for n, q in (('L', L), ('R', R))},
             pose={n: dict(d=[60, -560] if up(q) else [170, -150 if q[1] > 1.2 else 120], hand='fist', front=1) for n, q in (('L', L), ('R', R))})
    g = ss(TIR - .50, TIR - .25, T) * (1 - ss(TIR + .15, TIR + .4, T))       # piernas abiertas para lanzar; luego, zancada
    if c0 > .02: st = .52 * c0; h = lambda q: [round(st * math.cos(q), 4), round(.06 + c0 * .34 * max(0, math.sin(q)) - .0, 4)]; c['runW'] = dict(d=[0, -1], L=h(f), R=h(f + math.pi)); c['legIK'] = dict(hip=[0, 20], kneeOut=.55)
    elif g > .02: b = ss(TIR - .14, TIR + .04, T); c['runW'] = dict(d=[0, -1], L=[round(-.46 * g, 4), 0], R=[round(.44 * g, 4), round(.16 * g * (1 - b), 4)]); c['legIK'] = dict(hip=[round(mix(-34, 40, b) * g, 1), round(46 * g, 1)], kneeOut=.6)
    c.update(V.cara(T, [(a_, d['f']) for a_, d in KM if 'f' in d]))
    if (T + .1) % 2.1 < .11 and c['face'] in ('k_chulo', 'k_rabia'): c['blink'] = 1
    if LEV < T and c['face'] == 'k_contento': c['talk'] = round(.4 + .4 * abs(math.sin(T * 15)), 2)
    return c
# ---- cámara: [x, altura, desfase z respecto a la piedra] ----
def zc(T): return mix(Z0, zp(T), ss(TIR - .16, TIR + .42, T)) if T > TIR - .16 else Z0
K = [(T0, [2.55, 1.62, .32], [-.5, 1.86, .16], 46), (TIR - .60, [2.50, 1.58, .30], [-.5, 1.82, .18], 47), (TIR - .24, [3.30, .95, .16], [-.5, 1.42, .28], 56), (TIR + .10, [4.2, .62, .05], [.0, 1.10, .34], 57), (B1 + .02, [4.45, .46, .30], [.6, .88, .46], 57), (B2, [4.25, .38, .30], [.6, .88, .36], 57), (B3, [3.85, .34, .22], [.6, .98, .16], 57), (RAS + .12, [3.55, .30, .14], [.6, 1.09, .06], 58),
     (GIR + .25, [3.42, .36, -.02], [.6, 1.03, .10], 58), (TOC - .20, [3.50, .28, -.04], [.6, 1.03, .06], 58), (LEV, [3.80, .26, -.04], [.6, 1.08, .20], 57), (T1 + .1, [4.20, .34, .06], [.6, 1.48, .24], 58)]
def hk(T, g): Q.K = K; return Q.her(T, g)
AN = [(B1, XP, .30, 1.), (B2, XP, .30, 1.), (B3, XP, .28, 1.), (TOC, XP, .42, 1.)]
EV = [dict(T=B1, s=.17, h=1.9, T0=.46, sd=3, n=14), dict(T=B2, s=.19, h=1.9, T0=.48, sd=5, n=14), dict(T=B3, s=.21, h=1.8, T0=.50, sd=8, n=16), dict(T=TOC, s=.34, h=1.75, T0=.62, sd=6, n=22)]
def estado(i):
    T = i / 30; p = [hk(T, lambda q: q[1][n]) for n in range(3)]; l = [hk(T, lambda q: q[2][n]) for n in range(3)]; f = hk(T, lambda q: q[3]); z0 = zc(T); p[2] += z0; l[2] += z0
    sh = .006 + sum(.035 * math.exp(-(T - e['T']) * 9) for e in EV if T > e['T']); p = [p[n] + sh * N(T * 7 + n, n) for n in range(3)]; l = [l[n] + sh * N(T * 6 + n, n + 4) for n in range(3)]
    pi, tx, tz = piedra(T); vol = ss(TIR, TIR + .1, T); o = dict(idx=i, t=round(W(T) + T0, 4), w='lago', p=[round(x, 4) for x in p], l=[round(x, 4) for x in l], fov=round(f, 3), mar=dict(amp=.045, esc=2.6, vel=.8), foco=[.2, 0, round(z0, 2)], somb=9, chars=[chico(T)], fx=[], spl=[], foam=[], ani=[],
             pi=dict(p=[round(x, 4) for x in pi], g=round(giro(T), 3), tx=round(tx, 3), tz=round(tz, 3), ord='ZXY', arc=round(vol * (.45 + .55 * ss(RAS, GIR, T)), 3), s=1.22))
    if T > TIR and pi[0] > 1.2: a = max(0, 1 - pi[1] / 1.1); o['spi'] = [round(pi[0] - .02, 4), round(pi[2], 4), round(.13 + .05 * pi[1], 4), round(.62 * a, 3)]
    G = []
    for e in EV:
        w = W(T) - W(e['T'])
        if w <= 0: continue
        z = piedra(e['T'])[0][2]; x = xz(e['T']); big = e['s'] > .3
        o['spl'].append(dict(x=round(x - (.10 if big else .0), 3), z=round(z + .05, 3), u=round(w, 4), T=e['T0'], s=e['s'], h=e['h'], back=.35, sd=e['sd'], r0=.35, r1=1.1, fl=1.))
        if w < 1.3: o['foam'].append([round(x, 3), round(z, 3), round(e['s'] * (1. + 2.4 * min(1, w) ** .6), 3), round((1 - w / 1.3) ** .8, 3)])
        for q in range(4):
            v = w - q * .10
            if 0 < v < 1.15 and len(o['ani']) < 16: o['ani'].append([round(x, 3), round(z, 3), round(.10 + 1.25 * v ** .75 * (1.25 if big else 1), 3), round(.85 * (1 - v / 1.15) ** 1.2 * (1 - .15 * q), 3)])
        r = random.Random(e['sd'])
        for _ in range(e['n']):
            a = r.random() * 6.28; v = r.uniform(.3, 1.1) * e['s'] * 3.4; vy = r.uniform(1.2, 3.0) * (1.25 if big else 1); y = .05 + vy * w - 4.9 * w * w; q = r.uniform(.010, .024) * (1.2 if big else 1) * max(0, 1 - w / .8) ** .5 * min(1, .15 + w * 6)
            if y > 0 and q > .002: G.append([round(k, 4) for k in (x + math.cos(a) * (.6 * e['s'] + v * w), y, z + math.sin(a) * (.6 * e['s'] + v * w) - .8 * w, q, math.cos(a) * v, vy - 9.8 * w, math.sin(a) * v)])
    if T > B1:       # gotitas que la piedra escupe hacia atrás al girar
        r = random.Random(17)
        for _ in range(130):
            t0 = B1 + r.random() * (T1 - B1); w = W(T) - W(t0); a = r.uniform(-1, 1); vz, vy = r.uniform(.4, 2.2), r.uniform(.3, 1.6)
            if 0 < w < .34: b = piedra(t0)[0]; y = b[1] + .02 + vy * w - 4.9 * w * w; y > 0 and G.append([round(k, 4) for k in (b[0] + .10 * a + .5 * a * w, y, b[2] + .11 - 2.2 * w + vz * w, r.uniform(.005, .013) * (1 - w / .34) ** .5, .5 * a, vy - 9.8 * w, vz - 2.2)])
    G = [g for g in G if math.dist(g[:3], p) > .55]
    if G: o['fx'].append(dict(t='agua', pts=G))
    return o
if __name__ == '__main__':
    fr = [int(round(float(x) * 30)) for x in _A[1].split(',')] if len(_A) > 1 else range(I0, I1); json.dump([estado(i) for i in fr], open(_A[0], 'w')); print('tramo %.2f–%.2f' % (T0, T1), {k: round(v, 2) for k, v in dict(TIR=TIR, B1=B1, B2=B2, B3=B3, RAS=RAS, GIR=GIR, TOC=TOC, LEV=LEV, ZT=ZT).items()})
