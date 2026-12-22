"""87 v4 · CLIP DE PRUEBA (interior del bombardero): «tan bajo que las hélices levantan espuma… ¡Sube, que nos matamos!… Pero él apunta al agua.»
La animación sale de MUELLES: cada gesto es un objetivo y cuerpo, cabeza y manos llegan con distinto retraso y se pasan un poco. El avión empuja a todos.
  python3 clip87c.py salida.json [t,t,…]"""
import sys, json, math, os
sys.argv, ARG = [sys.argv[0]], sys.argv[1:]
sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), '../v3')); import video87 as V
tw, ss, lin, cl, N = V.tw, V.ss, V.lin, V.cl, V.N
A0 = tw(0, "tan") - .25; A1 = min(tw(2, "agua", fin=True) + .75, tw(2, "de") - .13); A0 = round(A0 * 30) / 30; D = A1 - A0; NF = int(D * 30)
q = lambda li, w, **k: tw(li, w, **k) - A0
ESP = q(0, "espuma"); SUB = q(1, "Sube"); MAT = q(1, "matamos"); FIN1 = V.t1(1) - A0; PERO = q(2, "Pero"); APU = q(2, "apunta"); AGU = q(2, "agua"); GRI = q(1, "grita")
def imp(t, a, k, w): return 0 if t < a else math.exp(-(t - a) * k) * math.sin((t - a) * w)      # golpe que se apaga
def tira(t): return ss(SUB - .12, SUB + .12, t) * (1 - ss(FIN1 + .02, FIN1 + .3, t))             # el copiloto tira de los mandos
def push(t):   # mandos (los dos volantes van unidos): − hacia ellos, + hacia el morro
    k = tira(t); return -.13 * k * (1 + .35 * math.sin(t * 17)) + .055 * k * math.sin(t * 6.1) + .15 * ss(APU - .1, APU + .22, t) + .012 * N(t * 2)
def pitch(t): return .018 * math.sin(t * 2.1) + .05 * imp(t, ESP, 3, 9) + .12 * k_up(t) - .20 * ss(APU, APU + .55, t) * (1 - .45 * ss(AGU + .2, AGU + .9, t))
def k_up(t): return ss(SUB, SUB + .5, t) * (1 - ss(PERO, PERO + .5, t)) * (1 + .25 * math.sin(t * 6.1))
def roll(t): return .05 * math.sin(t * 1.45 + .4) + .07 * imp(t, ESP, 2.6, 8) + .05 * tira(t) * math.sin(t * 5.2) - .05 * ss(APU, APU + .5, t)
def giro(t): return .16 * math.sin(t * 1.45) + .30 * imp(t, ESP, 3, 11) + .22 * tira(t) * math.sin(t * 6.1) - .1 * ss(APU, APU + .4, t)
def heave(t): return .05 * imp(t, ESP, 4, 16) + .012 * N(t * 3.3)
SZ = .47
def grip(side, z, t):   # agarre del volante en el mundo, girando con él
    a, zz = giro(t), .185 * side; y0 = .10; return [.44 + push(t), .70 + y0 * math.cos(a) - zz * math.sin(a), z + y0 * math.sin(a) + zz * math.cos(a)]
class Sp:   # muelle amortiguado
    def __init__(s, x, w, z): s.x = list(x); s.v = [0] * len(x); s.w, s.z = w, z
    def go(s, tg, dt, f=None):
        for i in range(len(s.x)):
            a = s.w ** 2 * (tg[i] - s.x[i]) - 2 * s.z * s.w * s.v[i] + (f[i] if f else 0); s.v[i] += a * dt; s.x[i] += s.v[i] * dt
def key(ks, t):
    o = {}
    for a, d in ks:
        if t >= a: o.update(d)
    return o
VOL = 'vol'
KP = [(0, dict(lean=-3, h=[0, 0, -4], L=VOL, R=VOL, lk=[-6, 2], f='k_chulo')), (.35, dict(lean=3, h=[8, -6, 5], lk=[12, 0], L=[.3, 1.56, SZ + .20])), (.95, dict(L=[.3, 1.62, SZ + .13], h=[4, 8, 9])), (1.25, dict(L=VOL, lean=-2, h=[0, 0, -3], lk=[-6, 2], f='k_contento')),
      (ESP - .05, dict(lean=-6, h=[-14, -10, -8])), (ESP + .35, dict(lean=1, h=[4, 0, 6], lk=[14, 2])), (GRI + .2, dict(lean=-4, h=[-10, 6, -10], lk=[13, -3], f='k_chulo')),
      (SUB + .1, dict(lean=5, h=[6, -4, 4], lk=[14, 0])), (SUB + .75, dict(lean=-5, h=[-6, 6, -6], R=[.34, .98, SZ - .42])), (MAT + .2, dict(R=VOL, lk=[-2, 4])),
      (PERO, dict(lean=-7, h=[-8, -14, -6], lk=[0, 4])), (PERO + .3, dict(L=[.3, 1.25, SZ + .20], R=VOL)), (APU - .28, dict(L=VOL, lean=-2, h=[0, -30, 0])), (APU - .04, dict(lean=2, h=[0, 46, 2], lk=[2, 12], f='k_esfuerzo')), (AGU + .25, dict(h=[0, 26, -5], lean=-4, lk=[10, 6], f='k_contento'))]
KC = [(0, dict(lean=4, h=[10, 0, 8], L=VOL, R=[.1, 1.13, -SZ - .50], lk=[14, 6], f='k_sorpresa')), (.7, dict(lean=-4, h=[-10, 6, -7], lk=[-13, 0])), (1.35, dict(lean=6, h=[14, -6, 10], lk=[14, 8])),
      (ESP + .02, dict(lean=-13, h=[-34, 10, -17], f='k_esfuerzo', R=[.36, 1.10, -SZ - .30], outL='down', outR='down', L=[.36, .82, -SZ + .20])), (ESP + .5, dict(lean=-3, h=[0, 12, 6], R=[.42, 1.22, -SZ - .22])), (ESP + .72, dict(R=[.42, 1.30, -SZ - .36], h=[-10, 10, -10])), (ESP + .94, dict(R=[.42, 1.10, -SZ - .40], h=[8, 0, 9])),
      (GRI + .1, dict(lean=-9, h=[-20, -16, -10], lk=[-14, 0], f='k_rabia', R=VOL, L=[.35, 1.10, -SZ + .60])), (SUB - .22, dict(lean=3, h=[8, -24, 6])), (SUB, dict(L=VOL, lean=-4, h=[-6, -10, -6])), (SUB + .42, dict(lean=5, h=[10, -10, 9])), (SUB + .75, dict(lean=-5, h=[-8, -4, -9])), (MAT, dict(lean=6, h=[8, -18, 8])), (MAT + .3, dict(lean=-4, h=[-8, -4, -8])),
      (PERO + .1, dict(lean=2, h=[0, 0, 5], lk=[-14, 2], f='k_sorpresa')), (APU + .02, dict(lean=6, h=[6, 60, 9], lk=[0, 14], outL='out', outR='out', L=[.2, 1.36, -SZ + .46], R=[.2, 1.36, -SZ - .46])), (AGU, dict(lean=1, h=[0, -20, -5], L=[.2, 1.52, -SZ + .43], R=[.2, 1.52, -SZ - .43]))]
def simula(ks, z, sd):
    b, h, hl, hr, sq = Sp([0], 11, .42), Sp([0, 0, 0], 14, .38), None, None, Sp([0], 20, .35); out = []; S = 8; dt = 1 / 30 / S
    for i in range(-20 * S, NF * S):
        t = i * dt; k = key(ks, max(0, t)); e = .01
        ra = (roll(t + e) - 2 * roll(t) + roll(t - e)) / e / e; ha = (heave(t + e) - 2 * heave(t) + heave(t - e)) / e / e; pa = (pitch(t + e) - 2 * pitch(t) + pitch(t - e)) / e / e
        b.go([k['lean'] + 1.4 * N(t * .9, sd)], dt, [ra * 14]); h.go([k['h'][0] + b.x[0] * .8, k['h'][1] + 5 * math.sin(t * 2.6 + sd), k['h'][2] + 2.2 * N(t * 1.1, sd + 3) + b.x[0] * .35], dt, [0, ha * 190 - pa * 60, ra * 10]); sq.go([0], dt, [ha * .25])
        tg = [grip(s, z, t) if k[n] == VOL else k[n] for n, s in (('L', 1), ('R', -1))]
        if hl is None: hl, hr = Sp(tg[0], 21, .62), Sp(tg[1], 21, .62)
        for m, g, n in ((hl, tg[0], 'L'), (hr, tg[1], 'R')): m.w = 34 if k[n] == VOL else 19; m.go(g, dt)
        if i >= 0 and i % S == 0: out.append(dict(lean=round(b.x[0], 2), head=[round(x, 1) for x in h.x], sq=round(cl(sq.x[0], -.06, .06), 4), L=[round(x, 4) for x in hl.x], R=[round(x, 4) for x in hr.x], k=dict(k)))
    return out
SP, SC = simula(KP, SZ, 1.), simula(KC, -SZ, 4.)
def actor(who, z, s, ks, t, i):
    fc = [(a, d['f']) for a, d in ks if 'f' in d]; k = s['k']; fy = -.42 if who == 'pi' else -.40
    c = dict(who=who, id=who, foot=[-.02, round(fy + .5 * heave(t), 4), z], sinP=1, noShadow=1, noCast=True, zBias=.16, lean=s['lean'], head=s['head'], squash=s['sq'], look=k['lk'], wt=round(t, 3), reach=dict(L=s['L'], R=s['R']),
             pose=dict(L=dict(d=[60, -560] if s['L'][1] > 1.3 else [120, -120 if s['L'][1] > .95 else 160], hand='fist', front=1, **({'out': k['outL']} if 'outL' in k else {})), R=dict(d=[60, -560] if s['R'][1] > 1.3 else [120, -120 if s['R'][1] > .95 else 160], hand='fist', front=1, **({'out': k['outR']} if 'outR' in k else {}))))
    c.update(V.cara(t, fc)); b = (t + (0 if who == 'pi' else 1.1)) % 2.3
    if b < .11 and c['face'] in ('k_chulo', 'k_rabia'): c['blink'] = 1
    if who == 'cp': c.update(V.habla(t + A0, 1, "Sube"))
    return c
def cam(t):
    K = [(0, [3.75, 1.02, -.55], [0, .93, -.03], 53), (ESP - .1, [3.50, 1.05, -.25], [0, .93, -.06], 53), (GRI + .1, [3.30, 1.10, .35], [0, .92, -.05], 49), (SUB + .3, [3.15, .96, .60], [0, .91, -.05], 49), (FIN1 + .1, [3.3, 1.0, .30], [0, .91, -.02], 51), (PERO + .45, [3.35, 1.06, -.25], [0, .92, -.03], 52), (APU + .1, [3.35, 1.18, -.30], [0, .90, -.02], 51), (AGU + .3, [3.8, 1.55, -.05], [0, .88, .0], 49), (D + 1, [3.6, 1.50, .1], [0, .88, 0], 49)]
    i = max(j for j in range(len(K)) if K[j][0] <= t); i = min(i, len(K) - 2); a, b = K[i], K[i + 1]; p0, p3 = K[max(0, i - 1)], K[min(len(K) - 1, i + 2)]; u = (t - a[0]) / (b[0] - a[0])
    def her(x0, x1, x2, x3, T0, T1, T2, T3): m1 = (x2 - x0) / max(.01, T2 - T0) * (T2 - T1) * .7; m2 = (x3 - x1) / max(.01, T3 - T1) * (T2 - T1) * .7; return (2 * u ** 3 - 3 * u * u + 1) * x1 + (u ** 3 - 2 * u * u + u) * m1 + (3 * u * u - 2 * u ** 3) * x2 + (u ** 3 - u * u) * m2
    T = (p0[0] if i else a[0] - .5, a[0], b[0], p3[0]); g = lambda j, n: her(p0[j][n], a[j][n], b[j][n], p3[j][n], *T); j = .010 + .022 * math.exp(-max(0, t - ESP) * 3) * (t > ESP) + .012 * tira(t)
    p = [g(1, n) for n in range(3)]; l = [g(2, n) for n in range(3)]; f = her(p0[3], a[3], b[3], p3[3], *T)
    l = [l[0], l[1] + .30 + j * N(t * 5.1, 1) - .5 * heave(t), l[2] + j * N(t * 4.3, 7)]; return p, l, f
def gotas(t):   # la ola entra por la ventanilla del copiloto, le da en la cara y se rompe en gotas
    import random; r = random.Random(5); P = []; B = []
    for i in range(170):
        w = r.random(); t0 = ESP - .13 + w * .34; g = i % 3 == 0; u = t - t0; p = [r.uniform(.12, .34), r.uniform(.98, 1.13) , -1.34]; v = [r.uniform(-.1, .5), r.uniform(.3, 1.5) if g else r.uniform(.5, 1.0), r.uniform(1.2, 5.) if g else r.uniform(3.0, 4.2)]; q = r.uniform(.007, .017) if g else r.uniform(.020, .044)
        if u < 0: continue
        hit = .17 + .05 * (i % 4)      # choca con la cara: frena, se abre en abanico y se parte
        if u > hit and not g: x = [p[k] + v[k] * hit for k in range(3)]; a = i * 2.4; w2 = [.5, .9 + 1.5 * math.sin(a), .4 + 1.9 * math.cos(a)]; h = u - hit; vy = v[1] - 9.8 * hit; y = x[1] + (vy + w2[1]) * h - 4.9 * h * h; pt = [x[0] + w2[0] * h, y, x[2] + w2[2] * h]; vv = [w2[0], vy + w2[1] - 9.8 * h, w2[2]]; q *= max(0, 1 - h / .42) ** .8
        else: pt = [p[0] + v[0] * u, p[1] + v[1] * u - 4.9 * u * u, p[2] + v[2] * u]; vv = [v[0], v[1] - 9.8 * u, v[2]]; q *= min(1, .45 + u * 6) * max(0, 1 - u / .8) ** .3
        if pt[1] > .45 and q > .003: P.append([round(z, 3) for z in pt] + [round(q, 4)] + [round(z, 2) for z in vv])
    for i in range(8):
        u = (t - (ESP - .08 + i * .018)) / .5
        if 0 < u < 1: B.append([.0, 1.02 + .10 * math.sin(i * 2.4) - .25 * u * u, -1.34 + (.2 + .05 * (i % 5)) * u ** .5, .14 + .32 * u ** .6, .8 * (1 - u) ** .8])
    return P, B
def estado(i):
    t = i / 30; p, l, f = cam(t); G, B = gotas(t); ch = [actor('pi', SZ, SP[i], KP, t, i), actor('cp', -SZ, SC[i], KC, t, i)]; P = push(t); a = giro(t); rl = roll(t); pt = pitch(t); e = .02
    fx = []
    for n in range(5):   # chorretes por la cara del copiloto
        u = (t - ESP - .3 - n * .22) / .8
        if 0 < u < 1: fx.append(dict(t='gota', p=[.1, .98 - .28 * u * u, -SZ + [-.2, .17, -.1, .22, -.24][n] + SC[i]['head'][0] * -.0006], r=round(15 * math.sin(math.pi * min(1, u * 1.4 + .15)) + 3, 1)))
    s = dict(idx=i, t=round(t, 4), p=[round(x, 4) for x in p], l=[round(x, 4) for x in l], fov=round(f, 3), roll=round(-rl * .45, 4), tilt=[round(pt, 4), round(rl, 4)], sea=round(-3.3 + .25 * k_up(t) + .12 * ss(APU, D, t) - heave(t), 3), yk=[[round(a, 4), round(P, 4)]] * 2,
             sw=[round(-1.6 * (pitch(t - .12)) - .4 * imp(t, ESP, 1.6, 6), 4), round(-1.5 * roll(t - .15), 4)], chars=ch, fx=fx)
    if G: s['fx'].insert(0, dict(t='agua', pts=G))
    if B: s['burst'] = [[round(x, 3) for x in b] for b in B]
    return s
# ================= PLANO EXTERIOR: el avión al ras del agua (frase 1), la espuma tapa la cámara y entramos en la cabina =================
E1 = A0 + ESP - .06; NE = int(round(E1 * 30))        # fotograma (tiempo del vídeo) en que la espuma tapa todo
def eroll(t): return .085 * math.sin(t * 1.55 + .5) + .02 * N(t * 3)
def epitch(t): return .030 * math.sin(t * 2.0 + 1) + .012 * N(t * 4)
def esea(t): return -5.6 - .10 * math.sin(t * 2.0) + .03 * N(t * 5)
KPE = [(0, dict(lean=-3, h=[0, 0, -4], L=VOL, R=VOL, lk=[-6, 2], f='k_chulo')), (1.7, dict(lean=4, h=[8, 0, 6], lk=[12, 0])), (2.3, dict(L=[.05, 1.80, SZ + .30], h=[-4, -6, -7], lk=[4, 2], f='k_contento')), (2.75, dict(L=[.08, 1.92, SZ + .40])), (3.1, dict(L=[.05, 1.80, SZ + .30])), (3.4, dict(L=VOL, lean=0, h=[0, 0, -3], f='k_chulo'))]
KCE = [(0, dict(lean=4, h=[10, 0, 8], L=VOL, R=VOL, lk=[14, 10], f='k_sorpresa')), (1.5, dict(lean=-5, h=[-10, 6, -8], lk=[-13, 0])), (2.2, dict(lean=5, h=[12, 18, 12], lk=[10, 14], R=VOL)), (2.9, dict(lean=-6, h=[-14, -6, -10], lk=[-14, 2])), (3.5, dict(lean=5, h=[8, 12, 9], lk=[10, 12], L=VOL, R=VOL))]
def simulaE(ks, z, sd):
    global roll, heave, pitch, NF; s0 = roll, heave, pitch, NF; roll, heave, pitch, NF = eroll, lambda t: -.5 * (esea(t) + 5.6), epitch, NE + 8
    try: return simula(ks, z, sd)
    finally: roll, heave, pitch, NF = s0
KE = [(0, [-31, 5.4, 11.5], [-3.4, 1.0, .6], 58), (.9, [-23, 3.6, 19], [-4.6, .7, 0], 57), (1.9, [1.5, 1.5, 18.5], [-2.6, .5, .2], 56), (2.75, [11.5, 1.6, 6.8], [.2, .55, .1], 53), (3.6, [7.4, 1.75, 1.7], [.3, 1.05, .05], 46), (E1 + .4, [4.5, 1.6, .55], [.2, 1.22, .0], 46)]
def camE(t):
    i = min(max([j for j in range(len(KE)) if KE[j][0] <= t]), len(KE) - 2); K = KE; a, b = K[i], K[i + 1]; p0, p3 = K[max(0, i - 1)], K[min(len(K) - 1, i + 2)]; h = b[0] - a[0]; u = (t - a[0]) / h
    def f(g):
        v = [g(q) for q in (p0, a, b, p3)]; m1 = (v[2] - v[0]) / (b[0] - (p0[0] if i else a[0])) * h; m2 = (v[3] - v[1]) / (p3[0] - a[0]) * h; return (2 * u ** 3 - 3 * u * u + 1) * v[1] + (u ** 3 - 2 * u * u + u) * m1 + (3 * u * u - 2 * u ** 3) * v[2] + (u ** 3 - u * u) * m2
    return [f(lambda q: q[1][n]) + .03 * N(t * 4 + n, n) for n in range(3)], [f(lambda q: q[2][n]) + .03 * N(t * 3.4 + n, n + 4) for n in range(3)], f(lambda q: q[3])
def ola(T):   # T = tiempo del vídeo; tapa todo alrededor de E1
    u = (T - (E1 - .22)) / .50
    return dict(t='ola', a=round(-420 + 4400 * u, 1), b=round(-420 + 4400 * u - 2250, 1), k=round(T * 9, 2)) if 0 <= u <= 1 else None
def estadoE(i, SPE, SCE):
    t = i / 30; p, l, f = camE(t); ch = [actor('pi', SZ, SPE[i], KPE, t, i), actor('cp', -SZ, SCE[i], KCE, t, i)]
    for c in ch: c['autoRot'] = 1; c['foot'][1] = -.28 if c['who'] == 'pi' else -.24; c.pop('talk', 0)
    o = ola(t); return dict(idx=i, t=round(t, 4), ext=1, p=[round(x, 4) for x in p], l=[round(x, 4) for x in l], fov=round(f, 3), tilt=[round(epitch(t), 4), round(eroll(t), 4)], sea=round(esea(t), 3), ship=round(250 - 26 * t * .8, 2), shipz=-62, yk=[[round(giro(t), 4), 0]] * 2, bomb=.1 * math.sin(t * 3), chars=ch, fx=[o] if o else [])
def todo():   # vídeo de prueba: exterior + cabina
    SPE, SCE = simulaE(KPE, SZ, 1.), simulaE(KCE, -SZ, 4.); k0 = int(round(A0 * 30)); out = [estadoE(i, SPE, SCE) for i in range(NE)]
    for i in range(NE, k0 + NF):
        s = estado(i - k0); s['idx'] = i; o = ola(i / 30)
        if o: s['fx'] = s['fx'] + [o]
        out.append(s)
    return out
if __name__ == '__main__' and ARG[0] == 'todo':
    L = todo(); fr = [int(float(x) * 30) for x in ARG[2].split(',')] if len(ARG) > 2 else range(len(L)); json.dump([L[i] for i in fr], open(ARG[1], 'w')); json.dump([x for x in V.WORDS if x[1] <= A1 - .5], open('words_todo.json', 'w')); print('E1 %.2f · %d fotogramas exterior · %d total' % (E1, NE, len(L)))
elif __name__ == '__main__':
    fr = [int(float(x) * 30) for x in ARG[1].split(',')] if len(ARG) > 1 else range(NF); json.dump([estado(i) for i in fr], open(ARG[0], 'w'))
    json.dump([[round(a - A0, 3), round(b - A0, 3), w, l] for a, b, w, l in V.WORDS if a >= A0 and b <= A1 - .5], open('words_clip.json', 'w')); print('dura %.2f s, %d fotogramas' % (D, NF), {k: round(v, 2) for k, v in dict(ESP=ESP, GRI=GRI, SUB=SUB, MAT=MAT, FIN1=FIN1, PERO=PERO, APU=APU, AGU=AGU).items()})
