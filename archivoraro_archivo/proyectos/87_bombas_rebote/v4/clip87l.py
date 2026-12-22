"""87 v4 · TRAMO 3 (24,8–31,0 s) «Verás»: el excursionista tira la piedra plana al río; la cámara va por delante a ras del agua, con él siempre detrás.
  python3 clip87l.py salida.json [T,T,…]"""
import sys, json, math, os, random
_A = sys.argv[1:]; sys.argv = [sys.argv[0]]; sys.path.insert(0, os.path.dirname(os.path.realpath(__file__))); import clip87c as C
V = C.V; ss, lin, cl, N, tw, imp = C.ss, C.lin, C.cl, C.N, C.tw, C.imp
T0, T1 = V.CUT1, V.CUT2; I0, I1 = int(round(T0 * 30)), int(round(T1 * 30))
TIR = tw(7, "tirar") + .42; TB1 = TIR + .42; RAS = tw(7, "Rasante"); GIR = tw(7, "girando"); TOC = tw(7, "tocar") + .30; LEV = tw(7, "levanta")
def quieto(ks, z, sd, dur, t0):       # muelles sin avión: el cuerpo solo se mueve por sus objetivos
    G = C.simula.__globals__; s0 = {k: G[k] for k in ('roll', 'heave', 'pitch', 'giro', 'NF', 'push')}; f0 = lambda t: 0.
    G.update(roll=f0, heave=f0, pitch=f0, giro=f0, push=f0, NF=int(dur * 30) + 3)
    try: return C.simula([(max(0, a - t0), d) for a, d in ks], z, sd)
    finally: G.update(s0)
X0, Y0 = -.45, .235
KM = [(T0, dict(lean=-2, h=[0, 0, -4], L=[.0, 1.12, .52], R=[-.40, .86, -.40], lk=[-8, 8], f='k_chulo')), (T0 + .30, dict(L=[.10, 1.42, .50], h=[-4, -8, -8], lk=[-13, -2])), (T0 + .62, dict(L=[.05, 1.22, .50], h=[4, 4, 5], lk=[10, 4], f='k_contento')),
      (TIR - .52, dict(lean=-13, h=[-14, 6, -12], L=[-.95, 1.10, 1.00], R=[.05, 1.15, -.50], lk=[12, 6], f='k_esfuerzo')), (TIR - .06, dict(lean=15, h=[20, 14, 14], L=[.35, .74, -.10], R=[-.55, 1.05, -.62], lk=[10, 10])), (TIR + .10, dict(L=[.10, .80, -.62])), (TIR + .55, dict(lean=5, h=[6, 10, 4], L=[-.1, .82, .34], R=[-.2, .80, -.36], f='k_chulo', lk=[2, 8])),
      (RAS, dict(lean=7, h=[8, 14, 7], L=[-.05, .70, .26], R=[-.05, .70, -.26], lk=[-4, 10])), (GIR + .2, dict(lean=-5, h=[-6, 8, -6], lk=[4, 10], f='k_sorpresa')), (TOC - .25, dict(lean=6, h=[4, 22, 5], L=[.0, .95, .20], R=[.0, .95, -.20])), (TOC + .30, dict(lean=-5, h=[-6, -16, -6], L=[-.35, 2.45, .62], R=[-.35, 2.45, -.62], f='k_contento', lk=[0, 0]))]
SM = quieto(KM, 0., 2., T1 - T0, T0)
def salto(T): u = T - TOC - .38; return .30 * abs(math.sin(u * 7.4)) if u > 0 else 0
def mano(T): return SM[min(len(SM) - 1, max(0, int(round((T - T0) * 30))))]['L']
def giro(T): return T * 4 if T < TIR else TIR * 4 + (T - TIR) * 15.5
H0 = 1.95      # altura de la mano al soltar se toma del muelle
def piedra(T):
    if T < TIR: h = mano(T); return [h[0] + .06, h[1] + .055, h[2]], 0, 0
    h = mano(TIR); h = [h[0] + .06, h[1] + .055, h[2]]; x1, x2, x3 = 3.3, 7.6, 9.6
    if T < TB1: u = lin(TIR, TB1, T); return [h[0] + (x1 - h[0]) * u, h[1] + (.03 - h[1]) * u ** 1.7, h[2] * (1 - u)], 0, .10 * u
    if T < TOC:   # se frena a cámara lenta, rasante
        u = lin(TB1, TOC, T); x = x1 + (x2 - x1) * (1 - (1 - u) ** 2.1) + .5 * u; k = u ** .62; y = .035 + .36 * 4 * k * (1 - k) * (1 - .35 * k); return [x, y, .05 * math.sin(math.pi * u)], 0, .14
    v = T - TOC; x = x2 + .5 + .62 * v + 3.4 * max(0, v - .55) ** 2; y = .035 + 1.12 * v - .12 * v * v + 1.2 * max(0, v - .5) ** 2; return [x, y, 0], 0, .14 + .30 * ss(0, .4, v)
K = [(T0, [2.95, 1.42, .30], [-.45, 1.36, .07], 48), (T0 + .7, [2.78, 1.40, .34], [-.45, 1.37, .10], 47), (TIR - .25, [3.05, 1.30, .15], [-.45, 1.22, .10], 49), (TIR + .06, [3.8, 1.0, -.05], [-.2, 1.02, .02], 48), (TB1, [5.3, .58, -.40], [1.8, .72, .0], 46), (RAS + .15, [7.65, .46, -.34], [6.2, .58, -.24], 47), (GIR + .3, [8.75, .43, -.30], [7.3, .52, -.17], 44), (TOC - .05, [9.42, .41, -.22], [7.9, .50, -.06], 42), (LEV, [9.95, .44, -.10], [8.3, .80, -.03], 44), (T1 + .1, [10.25, .50, -.05], [8.5, 1.10, -.02], 48)]
def her(t, g):
    i = min(max([j for j in range(len(K)) if K[j][0] <= t] or [0]), len(K) - 2); a, b = K[i], K[i + 1]; p0, p3 = K[max(0, i - 1)], K[min(len(K) - 1, i + 2)]; h = b[0] - a[0]; u = cl((t - a[0]) / h); v = [g(q) for q in (p0, a, b, p3)]
    m1 = (v[2] - v[0]) / (b[0] - p0[0]) * h if i else 0; m2 = (v[3] - v[1]) / (p3[0] - a[0]) * h; lim = 3 * abs(v[2] - v[1]); m1 = 0 if m1 * (v[2] - v[1]) < 0 else math.copysign(min(abs(m1), lim), m1); m2 = 0 if m2 * (v[2] - v[1]) < 0 else math.copysign(min(abs(m2), lim), m2)
    return (2 * u ** 3 - 3 * u * u + 1) * v[1] + (u ** 3 - 2 * u * u + u) * m1 + (3 * u * u - 2 * u ** 3) * v[2] + (u ** 3 - u * u) * m2
def gotas(T, e):
    P = []; r = random.Random(e['sd']); w = (T - e['T']) * e['v']
    if not .05 < w < 1.0: return P
    for i in range(e['n']):
        a = r.random() * 6.28; v = r.uniform(.25, .95) * e['s'] * 2.4; vy = r.uniform(1.4, 3.4) * e['s'] ** .5; q = r.uniform(.010, .026) * e['s'] * 1.7 * max(0, 1 - w) ** .6; y = .06 + vy * w - 4.9 * w * w
        if y > 0 and q > .002: P.append([round(x, 4) for x in (e['x'] + math.cos(a) * (.5 * e['s'] + v * w), y, math.sin(a) * (.5 * e['s'] + v * w), q, math.cos(a) * v, vy - 9.8 * w, math.sin(a) * v)])
    return P
EV = [dict(T=TB1, x=3.3, s=.30, h=1.7, T0=.62, v=1.0, back=.35, n=16, sd=3, r0=.4, r1=1.1, fl=1.), dict(T=TOC, x=8.12, s=.34, h=1.9, T0=.80, v=.50, back=.45, n=26, sd=8, r0=.35, r1=1.05, fl=1.)]
def estado(i):
    T = i / 30; s = SM[min(len(SM) - 1, max(0, int(round(T * 30 - T0 * 30))))]; k = s['k']; p = [her(T, lambda q: q[1][n]) for n in range(3)]; l = [her(T, lambda q: q[2][n]) for n in range(3)]; f = her(T, lambda q: q[3]); sh = .006 + .05 * math.exp(-max(0, T - TOC) * 5) * (T > TOC)
    p = [p[n] + sh * N(T * 5 + n, n) for n in range(3)]; l = [l[n] + sh * N(T * 4.4 + n, n + 4) for n in range(3)]; j = salto(T); fc = [(a, d['f']) for a, d in KM if 'f' in d]; pi, tx, tz = piedra(T); up = lambda q: q[1] > 1.45
    c = dict(who='mo', id='mo', foot=[X0, round(Y0 + j, 4), 0], air=round(j, 4), lean=s['lean'], head=s['head'], squash=s['sq'], look=k['lk'], wt=round(T, 3), zBias=.1, reach=dict(L=[s['L'][0], s['L'][1] + j, s['L'][2]], R=[s['R'][0], s['R'][1] + j, s['R'][2]]), autoRot=1, armLen={n: round(285 + 150 * ss(1.6, 2.3, s[n][1])) for n in 'LR'},
             pose={n: dict(d=[60, -560] if up(s[n]) else [140, -120 if s[n][1] > .95 else 200], hand='fist', front=1) for n in 'LR'}); c.update(V.cara(T, fc))
    if (T + .4) % 2.1 < .11 and c['face'] in ('k_chulo', 'k_rabia'): c['blink'] = 1
    o = dict(idx=i, t=round(T, 4), w='lago', p=[round(x, 4) for x in p], l=[round(x, 4) for x in l], fov=round(f, 3), mar=dict(amp=.055, esc=2.6, vel=.55), foco=[1.0, 0, 0] if T < TIR + .3 else [round(p[0] - 5, 2), 0, 0], somb=9, chars=[c], fx=[],
             pi=dict(p=[round(x, 4) for x in pi], g=round(giro(T), 3), tz=round(tz, 3), arc=round(ss(TIR, TIR + .1, T) * (.55 + .45 * ss(RAS, RAS + .3, T)), 3), s=1.), spl=[], foam=[])
    G = []
    for e in EV:
        w = (T - e['T']) * e['v']; o['spl'].append(dict(x=e['x'], z=0, u=round(w, 4), T=e['T0'], s=e['s'], h=e['h'], back=e['back'], sd=e['sd'], r0=e['r0'], r1=e['r1'], fl=e['fl'])); G += gotas(T, e)
        if 0 < w < 1.4: o['foam'].append([e['x'], 0, round(e['s'] * (.9 + 2.2 * min(1, w) ** .6), 3), round((1 - w / 1.4) ** .7, 3)])
    if G: o['fx'].append(dict(t='agua', pts=G))
    return o
if __name__ == '__main__':
    fr = [int(round(float(x) * 30)) for x in _A[1].split(',')] if len(_A) > 1 else range(I0, I1); json.dump([estado(i) for i in fr], open(_A[0], 'w')); print('tramo %.2f–%.2f' % (T0, T1), {k: round(v, 2) for k, v in dict(TIR=TIR, TB1=TB1, RAS=RAS, GIR=GIR, TOC=TOC, LEV=LEV).items()})
