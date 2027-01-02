#!/usr/bin/env python3
"""banco111.py → banco de efectos y música del 111 «Las botellas». Todo sintetizado con numpy, sin descargar nada y SIN voz.
  python3 banco111.py              genera banco/*.wav, demo111.mp3 y BANCO.md
  python3 banco111.py bum farol_1  rehace solo esos (y luego demo y BANCO.md)
Cada sonido tiene su propia semilla (sale de su nombre): rehacer uno no cambia los demás.
Desde audio111.py:  import banco111 as B; x = B.lee('clinc_piedra_1')   (48 kHz, estéreo, −1…1)."""
import math, os, subprocess, sys, wave, zlib
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/banco'; SR = 48000; pi = math.pi
rng = np.random.default_rng(111); R = lambda *a: rng.uniform(*a)
# ================= herramientas =================
tt = lambda d: np.arange(max(1, int(round(d * SR)))) / SR
nor = lambda x: x / (np.abs(x).max() + 1e-12)
ap = lambda x, ms=4: x * np.minimum(1, np.minimum(np.arange(len(x)), np.arange(len(x))[::-1]) / (ms * SR / 1000)).reshape((-1,) + (1,) * (x.ndim - 1))      # entra y sale de cero: sin chasquidos
def rapido(n):      # largo cómodo para la FFT
    m = 1
    while m < n: m *= 2
    return min(m, *(k * m // 4 for k in (3,) if k * m // 4 >= n), m)
def filt(x, lo=None, hi=None, o=1, circ=False):      # paso banda Butterworth (2.º orden × o), causal; circ = para bucles
    n = len(x); m = n if circ else rapido(n + 6000); f = np.fft.rfftfreq(m, 1 / SR); G = np.ones(len(f), complex)
    for _ in range(o):
        if lo: s = 1j * f / lo; G *= s * s / (s * s + 1.41421 * s + 1)
        if hi: s = 1j * f / hi; G *= 1 / (s * s + 1.41421 * s + 1)
    return np.fft.irfft(np.fft.rfft(x, m, axis=0) * (G if x.ndim == 1 else G[:, None]), m, axis=0)[:n]
bl = lambda n: rng.standard_normal(n)
def lento(n, hz, circ=True):      # curva al azar y lenta, −1…1 (nada de trémolos regulares)
    f = np.fft.rfftfreq(n, 1 / SR); k = (f > 0) & (f <= hz); X = np.zeros(len(f), complex); X[k] = rng.standard_normal(k.sum()) + 1j * rng.standard_normal(k.sum()); return nor(np.fft.irfft(X, n))
def env(d, a, c): x = tt(d); return np.minimum(1, x / max(a, 1e-4)) * np.exp(-np.maximum(0, x - a) / c)
def cap(*L):
    o = np.zeros(max(len(x) for x in L))
    for x in L: o[:len(x)] += x
    return o
tarde = lambda x, d: np.concatenate([np.zeros(int(d * SR)), x])
def rui(d, lo, hi, a=.002, c=.08): return nor(filt(bl(len(tt(d))), lo, hi)) * env(d, a, c)
def bar(f0, f1, d, c, k=6): x = tt(d); return np.sin(2 * pi * np.cumsum(f1 + (f0 - f1) * np.exp(-x * k / d)) / SR) * env(d, .001, c)
def mod(f, R_, d, c, br=.6, a=.0006): x = tt(d); return nor(sum(br ** i * np.sin(2 * pi * f * r * x + R(0, .6)) * np.exp(-x / (c / (1 + .55 * i))) for i, r in enumerate(R_) if f * r < 17000)) * np.minimum(1, x / a)
MADERA, HIERRO = (1, 1.61, 2.43, 3.3, 4.7), (1, 2.32, 3.71, 5.1, 6.4)
def conv(x, h): n = len(x) + len(h) - 1; m = rapido(n); return np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(h, m), m)[:n]
def sala(x, rt=.5, lo=150, hi=4000, mez=.25, pre=.012, est=False):      # eco de sitio
    def ir(): t = tt(rt * 1.3); return tarde(filt(bl(len(t)), lo, hi) * np.exp(-t * 6.9 / rt), pre)
    def una(): h = ir(); return conv(x, h / np.sqrt((h ** 2).sum()))
    s = lambda: cap(x, una() * mez)
    return np.stack([s(), s()], 1) if est else s()
class Pista:      # varias capas colocadas en el tiempo; circ = lo que se sale por el final entra por el principio (bucle)
    def __init__(s, d, circ=False): s.n = int(round(d * SR)); s.y = np.zeros((s.n, 2)); s.circ = circ
    def pon(s, x, t, g=1., pan=0.):
        i = int(round(t * SR)); x = x if x.ndim == 2 else np.stack([x * math.sqrt((1 - pan) / 2), x * math.sqrt((1 + pan) / 2)], 1) * 1.414
        if s.circ: np.add.at(s.y, (np.arange(i, i + len(x)) % s.n), x * g)
        else:
            if i < 0: x = x[-i:]; i = 0
            x = x[:max(0, s.n - i)]; s.y[i:i + len(x)] += x * g
        return s
def chirrido(d, ritmo, res, seco=.25, irr=.18):      # se engancha y resbala (cuerda, goma, bisagra): golpecitos muy juntos y desiguales sobre un cuerpo que suena
    n = len(tt(d)); y = np.zeros(n); t = 0.; r = np.interp
    while t < d - .002:
        u = t / d; y[int(t * SR)] += R(.5, 1) * math.sin(pi * min(1, max(0, u))) ** .6; t += (1 / r(u, np.linspace(0, 1, len(ritmo)), ritmo)) * (1 + R(-irr, irr))
    return nor(conv(y, cap(*(mod(f, (1,), .09, c) * g for f, c, g in res)))[:n] + seco * filt(y, 1500, 6000) * 3)
# ================= LOS DOS SILBIDOS: la misma curva y el mismo temblor para los dos =================
BAJA = 2 ** (-2 / 12)      # la bomba silba 2 semitonos por debajo: «casi idéntica, un poco más grave»
def silbido(d, f0, f1, bomba, semilla, p=1.55, lejos=.16):
    global rng; rng = np.random.default_rng(semilla); n = len(tt(d)); u = np.arange(n) / n      # semilla compartida: mismo temblor
    f = f0 * (f1 / f0) ** (u ** p) * (1 + .010 * lento(n, 7) + .004 * np.sin(2 * pi * 5.3 * tt(d) + 3 * u)); f *= BAJA if bomba else 1
    ph = 2 * pi * np.cumsum(f) / SR; aire = filt(bl(n), None, 55, 1); aire = aire / aire.std(); gira = 1 + .16 * lento(n, 5)
    sube = (lejos + (1 - lejos) * u ** 1.25) * gira; soplo = np.sin(ph + .5) * aire * .22
    y = (np.sin(ph) + .10 * np.sin(2 * ph)) * .8 + soplo; seseo = nor(filt(bl(n), 1400, 7000)) * .10 * (.5 + u)
    if bomba: y = y + .34 * np.sin(ph / 2 + .3) + .22 * np.sin(2 * ph) + .13 * np.sin(3 * ph) + .05 * np.sin(4 * ph); seseo = seseo * 1.3 + nor(filt(bl(n), 160, 700)) * .30 * u ** 1.6      # más llena: octava de abajo, armónicos y aire grave
    return ap((y + seseo) * sube, 9)
SIL = {1: (2.4, 1950, 640, 1101, 1.55), 2: (1.7, 2100, 760, 1102, 1.35), 3: (3.4, 1850, 600, 1103, 1.75)}
# ================= botellas =================
VIDRIO = (1, 1.58, 2.24, 2.93, 4.1, 5.3)
def vidrio(f, c, d=.9, br=.72):      # botella gruesa: cada modo es doble (casi iguales), por eso vibra un poco
    x = tt(d); return nor(sum(br ** i * (np.sin(2 * pi * f * r * x) + .7 * np.sin(2 * pi * f * r * 1.0045 * x + 1)) * np.exp(-x / (c / (1 + .8 * i))) for i, r in enumerate(VIDRIO) if f * r < 16500)) * np.minimum(1, x / .0004)
def clinc_piedra(f, botes):      # vidrio contra piedra: brillante, limpio y con rebotes cada vez más juntos
    y = [cap(vidrio(f, .20), rui(.03, 2500, 11000, .0003, .004) * .55, bar(700, 320, .03, .008) * .3)]
    for t, g in botes: y.append(tarde(cap(vidrio(f * R(.97, 1.06), .12, .6), rui(.02, 3000, 11000, .0003, .003) * .4) * g, t))
    return sala(cap(*y), .35, 400, 7000, .10)
def clinc_palmera(f, tronco, cae):      # primero el tronco hueco, luego el vidrio, y la botella que cae en la arena
    return sala(cap(mod(tronco, MADERA, .22, .05, .5) * .9, rui(.05, 400, 2600, .0005, .012) * .5, vidrio(f, .13, .7) * .75, rui(.35, 1800, 7000, .05, .09) * .10, tarde(cap(bar(170, 80, .1, .03), rui(.08, 300, 2200, .002, .02) * .6, vidrio(f * .96, .05, .3) * .22) * .45, cae)), .25, 300, 5000, .07)
def soplo(f, d, cola=.16):      # soplar una botella: casi un tono puro, con su aire y su «fu» al empezar
    n = len(tt(d)); f = np.broadcast_to(f, n); x = tt(d); ph = 2 * pi * np.cumsum(f) / SR; a = filt(bl(n), None, 30); a = a / a.std(); s = (1 - np.exp(-x / .045)) * np.clip((d - x) / cola, 0, 1) ** 1.4
    y = np.sin(ph) * (1 + .07 * a) + .30 * np.sin(2 * ph + .4) + .16 * np.sin(3 * ph + 1) + .05 * np.sin(5 * ph); return ap(y * s + nor(filt(bl(n), 500, 4200)) * (.10 * s + .22 * np.exp(-x / .05) * np.minimum(1, x / .006)), 5)
def soplo_desafina():      # media nota baja, se tuerce, gorgotea y acaba en gallo
    d = 1.5; n = len(tt(d)); u = np.arange(n) / n; f = 293.66 * 2 ** (np.interp(u, [0, .12, .45, .7, .82, 1], [-2.2, -.75, -.6, -1.5, -.2, -2.6]) / 12) * (1 + .012 * lento(n, 9))
    y = soplo(f, d); g = soplo(f * 1.062, d) * np.interp(u, [0, .2, .4, 1], [0, .15, .6, .45]); gallo = soplo(f * 2.95, d) * np.interp(u, [0, .70, .76, .88, .93, 1], [0, 0, .5, .4, 0, 0]); return ap(nor(y * .8 + g + gallo), 6)
def chorro():      # la caja se vuelca y salen todas: madera, cascada de vidrio desigual y el aire que se las lleva
    d = 3.0; P = Pista(d); P.pon(chirrido(.35, (40, 75), ((420, .02, 1), (900, .012, .6))), 0, .35); P.pon(cap(mod(150, MADERA, .2, .05), rui(.08, 300, 3000, .001, .02)), .28, .7)
    V = [cap(vidrio(R(1250, 3000), R(.03, .09), .35, .66), rui(.015, 2000, 9000, .0003, .003) * .4, bar(420, 260, .03, .008) * .4) for _ in range(26)]; t = .30
    while t < 2.45: u = (t - .3) / 2.15; P.pon(V[rng.integers(26)], t, R(.25, 1) * .62 * math.sin(pi * (u * .86 + .07)) ** .7 * (1 - .45 * u), R(-.75, .75)); t += rng.exponential(.021 + .05 * u * u) + .004
    for t in (.5, .95, 1.5): P.pon(mod(R(120, 190), MADERA, .15, .035), t + R(0, .1), .35, R(-.4, .4))
    n = len(tt(2.4)); w = nor(filt(bl(n), 350, 2400)) * np.sin(pi * np.arange(n) / n) ** 1.5; P.pon(w, .55, .22); return ap(P.y, 5)
# ================= avión =================
def motores(d, fs, arm, cae, lo, hi, rug):      # retumbo CONTINUO: cuatro motores casi iguales que derivan despacio y al azar; nada de pulsos
    n = int(d * SR); x = np.arange(n) / SR; P = Pista(d, True)
    for k, f in enumerate(fs):
        f = round(f * d) / d; der = .007 * lento(n, .9); ph = 2 * pi * (f * x + np.cumsum(f * der - (f * der).mean()) / SR); y = sum(h ** -cae * (1 + .5 * lento(n, 1.3)) * np.sin(h * ph + R(0, 6.28)) for h in range(1, arm)); P.pon(nor(y), 0, 1, (-.6, -.2, .25, .6)[k])
    for p in (-.7, .7): P.pon(nor(filt(bl(n), lo, hi, 1, True)) * (1 + .25 * lento(n, .8)), 0, rug, p)
    return np.tanh(nor(P.y) * 1.5)
def motor_fuera(): return motores(8., (88, 89.1, 90.6, 86.9), 17, .55, 160, 2200, 1.3)
def motor_dentro():      # tapado por el fuselaje, con chapas y cajas que tiemblan bajito
    y = filt(motores(8., (88, 89.1, 90.6, 86.9), 10, .75, 90, 500, 1.1), 45, 620, 1, True); n = len(y); t = np.stack([nor(filt(bl(n), 1500, 4200, 1, True)) * np.clip(lento(n, 2.2), 0, 1) ** 2 for _ in range(2)], 1); return nor(y) + .05 * t
def viento(d=7.):      # ráfagas; sin nada que silbe, para no estropear el chiste
    n = int(d * SR); q = lento(n, .5); return np.stack([nor(filt(bl(n), 130, 600, 1, True)) * (.75 + .35 * lento(n, .6)) + nor(filt(bl(n), 500, 1900, 1, True)) * (.42 + .40 * q) + nor(filt(bl(n), 2000, 6000, 1, True)) * (.10 + .10 * q) for _ in range(2)], 1)
# ================= selva =================
def grillo(f, n=3): return cap(*(tarde(np.sin(2 * pi * f * (1 + R(-.004, .004)) * tt(.017)) * np.sin(pi * np.arange(len(tt(.017))) / len(tt(.017))) ** 1.2 * (.6 + .4 * k / n), k * .027 + R(0, .003)) for k in range(n)))
def selva(d=9.):
    P = Pista(d, True); n = P.n
    for f, g, p, c in ((4150, .50, -.5, .74), (4620, .34, .6, .93), (5050, .20, .1, .62), (3820, .17, -.85, 1.15), (4380, .15, .9, .81)):
        t = R(0, c)
        while t < d - .2: P.pon(grillo(f, int(rng.integers(2, 5))), t, g * R(.6, 1), p); t += c * R(.72, 1.4) + (R(.5, 1.3) if R(0, 1) < .12 else 0)
    def rana(f, k): return cap(*(tarde(nor(filt(cap(*(tarde(bar(f * 2, f, .012, .004), j / R(88, 96)) for j in range(9))), f * .7, f * 2.4)), i * R(.17, .22)) for i in range(k)))
    for t, f, k, p in ((1.35, 620, 2, .55), (4.5, 560, 3, -.6), (7.1, 650, 1, .5)): P.pon(rana(f, k), t, .40, p)
    def buho(f): x = tt(.34); return np.sin(2 * pi * f * x * (1 + .01 * np.sin(2 * pi * 3 * x))) * np.sin(pi * x / .34) ** 1.3
    for t, f in ((2.75, 392), (3.17, 388), (6.0, 392)): P.pon(sala(buho(f), .9, 200, 1500, .5), t, .26, .35)
    for p in (-.7, .7): P.pon(nor(filt(bl(n), 900, 5200, 1, True)) * (.55 + .45 * lento(n, .45)), 0, .085, p)
    return P.y
def hamaca(sube): r = (26, 52, 74, 60) if sube else (70, 48, 36, 22); return ap(cap(chirrido(.95, r, ((340, .022, 1), (760, .016, .8), (1350, .010, .5), (2300, .005, .25)), .12, .22), rui(.9, 500, 2600, .3, .22) * .10), 8)
# ================= los trescientos =================
def paso(chancla):
    y = cap(bar(R(130, 190), R(60, 80), .09, .022), rui(.08, 350, 2600, .002, .018) * .75)
    return cap(y, tarde(rui(.03, 900, 4200, .0005, .006) * .7, R(.035, .06))) if chancla else y
def corren(d=4.):      # bucle: 42 corredores cada uno a su ritmo; en conjunto, un tropel sin compás, con chanclas y ramas
    P = Pista(d, True); S = [paso(k % 3 == 0) for k in range(30)]
    for _ in range(42):
        p, g, c, t = R(-.9, .9), R(.15, 1) ** 1.6, R(.27, .40), R(0, .4)
        while t < d: P.pon(S[rng.integers(30)], t, g * R(.6, 1), p); t += c * R(.78, 1.25)
    for p in (-.6, .6): P.pon(nor(filt(bl(P.n), 1200, 5500, 1, True)) * (.5 + .5 * np.clip(lento(P.n, 3), 0, 1)), 0, .30, p); P.pon(nor(filt(bl(P.n), 60, 260, 1, True)) * (.8 + .2 * lento(P.n, 2)), 0, .9, p)
    return P.y
def golpe_palmera(f, hojas=1., muelle=0., coco=0.):      # cómico y seco: tronco hueco, tortazo y hojas que tiemblan
    y = cap(mod(f, MADERA, .2, .046, .78), bar(260, 95, .12, .035) * .9, rui(.04, 600, 3800, .0005, .009) * .7, tarde(rui(.35, 1700, 6500, .03, .10) * .16 * hojas, .04))
    if muelle: x = tt(.34); y = cap(y, tarde(np.sin(2 * pi * np.cumsum(f * 1.5 * (1 + .09 * np.sin(2 * pi * 17 * x) * np.exp(-x / .12))) / SR) * env(.34, .004, .09) * muelle, .02))
    if coco: y = cap(y, tarde(cap(mod(430, (1, 1.47, 2.2), .12, .022), bar(300, 140, .06, .018) * .6) * .8, coco), tarde(mod(455, (1, 1.47, 2.2), .1, .016) * .35, coco + .13))
    return sala(y, .2, 300, 3500, .05)
def apretujon():      # trescientos en un hueco: ropa, goma que chirría, empujones y el último que entra con un «plop»
    d = 2.1; P = Pista(d); n = P.n; u = np.arange(n) / n
    for p in (-.5, .5): P.pon(nor(filt(bl(n), 280, 2400)) * np.clip(.35 + .65 * lento(n, 5), 0, 1) * np.sin(pi * np.clip(u * 1.15, 0, 1)) ** .6, 0, .42, p)
    for t, a, b, l, p in ((.08, 150, 330, .42, -.4), (.55, 210, 420, .34, .35), (.95, 170, 520, .62, 0)): P.pon(chirrido(l, (a, (a + b) / 2, b), ((640, .007, 1), (1180, .005, .8), (1900, .003, .4)), .05, .05), t, .42, p)
    for t in (.03, .30, .47, .82, 1.08, 1.30): P.pon(cap(bar(R(150, 210), 65, .13, .04), rui(.08, 250, 1600, .002, .02) * .5), t, R(.5, .8), R(-.5, .5))
    x = tt(.09); P.pon(np.sin(2 * pi * np.cumsum(240 * (4.2 ** (x / .09))) / SR) * np.sin(pi * x / .09) ** .7, 1.68, .95); P.pon(cap(bar(190, 80, .12, .035), rui(.06, 300, 2000, .001, .015) * .5), 1.77, .6); return ap(P.y, 6)
def hierro(f, d, c): return cap(mod(f, HIERRO, d, c, .74), mod(f * 1.37, HIERRO, d, c * .7, .7) * .5, rui(.04, 1200, 7000, .0005, .008) * .5, bar(170, 62, .2, .07) * 1.1)
def puerta_hierro(): return ap(sala(cap(chirrido(.85, (58, 90, 150, 118), ((410, .03, 1), (930, .022, .8), (1640, .016, .55), (2750, .009, .3)), .10, .10) * .5, tarde(hierro(138, 1.3, .34) * 1., .86), tarde(chirrido(.16, (120, 190), ((1500, .006, 1), (2600, .004, .6)), .3) * .28, 1.22), tarde(cap(mod(620, HIERRO, .3, .05, .7), rui(.02, 1500, 8000, .0003, .004) * .6, bar(300, 120, .07, .02) * .7) * .62, 1.39)), .7, 120, 3500, .22), 5)
# ================= faroles =================
def farol(nota, brillo=.5):      # clic, «fuf» de la llama y una nota cálida y blanda (sin golpe de vidrio: no se puede confundir con el clinc)
    x = tt(.8); cam = (np.sin(2 * pi * nota * x) + .35 * np.sin(2 * pi * nota * 2 * x) + .12 * np.sin(2 * pi * nota * 3.01 * x)) * np.minimum(1, x / .018) * np.exp(-x / .20)
    return ap(cap(rui(.012, 1800, 7000, .0003, .003) * .35, tarde(cap(rui(.34, 220, 1700, .022, .075), bar(190, 95, .12, .04) * .6), .03), tarde(cam * brillo, .05)), 3)
RE = [146.83 * 2 ** (k / 12) for k in (0, 3, 5, 7, 10, 12, 15, 17, 19, 22, 24, 27, 29, 31, 34, 36)]      # re menor pentatónica, la tonalidad de la música
def cascada():      # MOMENTO ESPECIAL: uno… otro… y de golpe trescientos; empiezan repartidos a los lados y acaban todos en el centro
    d = 4.6; P = Pista(d); G = [farol(f, .75) for f in RE]; P.pon(G[5], .0, 1., -.55); P.pon(G[7], .72, .9, .6); P.pon(G[6], 1.16, .75, -.2); N = 297; u = (np.arange(N) + .5) / N; T = 1.42 + 2.45 * u ** .50 + R(-.02, .02, N)
    for k, t in enumerate(T): a = float(np.clip((t - 1.42) / 2.45, 0, 1)); P.pon(G[int(np.clip(3 + a * 10 + R(-3, 3), 0, 15))], t, R(.10, .30) * (1 - .25 * a), R(-.95, .95) * (1 - a) ** .8)
    n = int(3.2 * SR); x = np.arange(n) / SR; v = x / x[-1]
    for f, p, g in ((146.83, -.3, 1.), (220, .3, .8), (293.66, 0, .8), (349.23, -.6, .5), (440, .6, .45), (587.33, 0, .35)): P.pon(np.sin(2 * pi * f * x + .6 * np.sin(2 * pi * f * 1.003 * x)) * v ** 2 * np.clip((1 - v) / .10, 0, 1) * (1 + .15 * lento(n, 3)), 1.25, .17 * g, p)
    for p in (-.8, .8): P.pon(nor(filt(bl(n), 3000, 9000)) * v ** 2.2 * np.clip((1 - v) / .08, 0, 1), 1.25, .07, p)
    return ap(P.y, 6)
# ================= EL BUM =================
def silencio_tenso():      # casi nada: un hilo de aire y un solo grillo que se calla
    d = 1.2; P = Pista(d); n = P.n
    for p in (-.6, .6): P.pon(nor(filt(bl(n), 250, 1400)), 0, .10, p)
    P.pon(grillo(4150, 3), .30, .8, -.3); P.pon(grillo(4150, 2), .68, .5, -.3); return ap(P.y, 30)
def terron(): return cap(bar(R(140, 240), R(55, 85), .12, R(.02, .045)), rui(.1, R(200, 500), R(1500, 3200), .001, .022) * .8)
def tierra(d=4.2, coco=True):      # llueve tierra: terrones, arena entre las hojas y, al final, un coco despistado
    P = Pista(d); n = P.n; x = np.arange(n) / SR; S = [terron() for _ in range(22)]; ch = [rui(.03, 1300, 6500, .0005, .006) for _ in range(12)]; w = lambda t: min(1, t / .5) * math.exp(-max(0, t - .7) / .85)
    for _ in range(150): t = .05 + 3.3 * R(0, 1) ** 1.7; P.pon(S[rng.integers(22)], t, R(.1, 1) ** 1.8 * (.25 + w(t)) * .8, R(-.9, .9))
    for _ in range(420): t = .05 + 3.6 * R(0, 1) ** 1.5; P.pon(ch[rng.integers(12)], t, R(.04, .26) * (.3 + w(t)), R(-.95, .95))
    for p in (-.7, .7): P.pon(nor(filt(bl(n), 700, 5000)) * np.minimum(1, x / .4) * np.exp(-np.maximum(0, x - .7) / .8), 0, .34, p)
    if coco: c = cap(mod(430, (1, 1.47, 2.2), .12, .024), bar(300, 130, .07, .02) * .7); P.pon(c, 3.45, .55, .2); P.pon(c, 3.62, .22, .25)
    return ap(P.y, 8)
def bum():      # por capas: chasquido, golpe en el pecho, cuerpo que se apaga de agudo a grave, eco de la selva y lluvia de tierra
    d = 5.2; P = Pista(d); n = P.n; x = np.arange(n) / SR
    for p in (-.5, .5):
        c = sum(nor(filt(bl(n), lo, hi)) * np.exp(-x / c) * g for lo, hi, c, g in ((30, 130, .85, 1.), (110, 420, .55, 1.), (380, 1500, .27, .75), (1300, 5200, .12, .9), (4000, 14000, .04, .8))) * np.minimum(1, x / .0015)
        P.pon(np.tanh(1.5 * c), 0, .80, p); r = nor(filt(bl(n), 45, 330)) * (1 + .5 * lento(n, 4)) * np.minimum(1, x / .25) * np.exp(-x / 1.25); P.pon(r, 0, .45, p)
        for t, g, hi in ((.34, .28, 900), (.71, .17, 600), (1.25, .10, 420)): P.pon(filt(np.tanh(1.9 * c)[:int(1.6 * SR)], 60, hi), t + (.03 if p > 0 else 0), g, p * 1.6)
    P.pon(cap(rui(.12, 300, 3200, .0004, .020) * 1.3, rui(.06, 2500, 12000, .0003, .008) * .8), 0, 1.5); P.pon(bar(125, 31, 1.6, .5, 8), 0, .95); P.pon(bar(260, 62, .35, .10, 7), 0, .7); P.pon(tierra(4.2, False), .55, .55); return ap(1.6 * np.tanh(P.y / 1.6), 1)
def puerta_tapada():      # la tierra se vence contra el hierro, la arena se asienta… y el picaporte que ya no abre
    P = Pista(3.3); gr = filt(hierro(96, 1., .25), 50, 950)
    for t, g, p in ((0, 1., 0), (.27, .6, -.3), (.62, .72, .25)): P.pon(nor(cap(gr, terron() * .9, rui(.35, 180, 1500, .01, .09) * .6)), t, g, p)
    n = int(1.9 * SR); x = np.arange(n) / SR
    for p in (-.5, .5): P.pon(nor(filt(bl(n), 600, 3800)) * np.minimum(1, x / .08) * np.exp(-x / .5), .15, .26, p)
    for t, g in ((2.05, .5), (2.17, .36), (2.48, .55)): P.pon(sala(cap(mod(R(500, 560), HIERRO, .2, .03, .65), bar(240, 120, .06, .018) * .7, rui(.02, 900, 4500, .0004, .005) * .5), .5, 120, 2200, .35), t, g, .1)
    return ap(P.y, 5)
def eco_bunker():      # dentro, a oscuras: aire cerrado, gotas con eco largo, ropa que roza y tres golpes en la puerta que nadie oye
    P = Pista(6.); n = P.n
    for p in (-.5, .5): P.pon(nor(filt(bl(n), 70, 360)) * (.85 + .15 * lento(n, .7)), 0, .15, p)
    def gota(f): x = tt(.07); return sala(np.sin(2 * pi * np.cumsum(f * (1 + .9 * (x / .07) ** 2)) / SR) * np.sin(pi * x / .07) ** .8, 1.9, 300, 4500, .55, .02, True)
    for t, f, g in ((.45, 820, .5), (2.15, 930, .38), (5.0, 780, .45)): P.pon(gota(f), t, g)
    for t, p in ((1.3, -.5), (4.4, .45)): P.pon(rui(.4, 300, 2200, .12, .1), t, .13, p)
    for t, g in ((2.95, .8), (3.27, .7), (3.66, .9)): P.pon(sala(filt(hierro(118, .8, .16), 60, 1500), 1.7, 90, 1800, .6, .02, True), t, g * .62)
    return ap(P.y, 25)
# ================= MÚSICA: suspense con guasa, en re menor. Contrabajo a pellizcos, guitarra corta, fagot y… botellas sopladas. Sin vidrio ni silbidos que bajen =================
NEG = 60 / 112; SW = .62      # negra; las corcheas van con swing
def pizz(m, g=1.): f = 440 * 2 ** ((m - 69) / 12); x = tt(.42); return sum(h ** -.75 * np.sin(2 * pi * f * h * x * (1 + .0002 * h * h)) * np.exp(-x / (.17 / (1 + .35 * h))) for h in range(1, 11)) * np.minimum(1, x / .002) * np.clip((.42 - x) / .05, 0, 1) * g + cap(rui(.02, 500, 2500, .0005, .004) * .25, np.zeros(len(x)))[:len(x)]
def guit(ms): x = tt(.16); return sum(sum(h ** -1. * np.sin(2 * pi * 440 * 2 ** ((m - 69) / 12) * h * x + R(0, 1)) * np.exp(-x / (.05 / (1 + .2 * h))) for h in range(1, 9)) * np.minimum(1, x / .0015) for m in ms) * np.clip((.16 - x) / .03, 0, 1)
def fagot(m, d): f = 440 * 2 ** ((m - 69) / 12); x = tt(d); ph = 2 * pi * f * x + .03 * np.sin(2 * pi * 5 * x) * np.minimum(1, x / .2); y = sum(h ** -.6 * np.sin(h * ph + h) for h in range(1, 16)); return nor(filt(y, 180, 1100) + .9 * filt(y, 420, 620)) * np.minimum(1, x / .018) * np.clip((d - x) / .035, 0, 1)
def botella(m, d): return nor(soplo(440 * 2 ** ((m - 69) / 12), d, .05))
def escob(d): return rui(d, 1800, 7500, d * .35, d * .25)
ACOR = {'Dm': (62, 65, 69), 'Gm': (62, 67, 70), 'A7': (61, 64, 67), 'Bb': (62, 65, 70), 'E0': (61, 64, 70)}
# cada compás: (acorde, bajo[(tiempo, nota)], melodía[(instrumento, tiempo, nota, negras)])
BASE = [('Dm', [(0, 38), (1, 41), (2, 43), (2.5, 44), (3, 45)], [('b', .5, 74, .4), ('b', 1, 77, .4), ('b', 2.5, 76, .4)]),
        ('Dm', [(0, 38), (1.5, 50), (2, 49), (3, 48)], [('f', 1, 57, .35), ('f', 1.5, 56, .35), ('f', 2, 57, .9)]),
        ('Gm', [(0, 43), (1, 46), (2, 48), (2.5, 49), (3, 50)], [('b', .5, 74, .4), ('b', 1, 79, .4), ('b', 2.5, 77, .4), ('b', 3.5, 74, .3)]),
        ('A7', [(0, 45), (1.5, 45), (2, 43), (3, 40)], [('f', 1, 55, .35), ('f', 1.5, 54, .35), ('f', 2, 52, .9)]),
        ('Dm', [(0, 38), (1, 41), (2, 43), (2.5, 44), (3, 45)], [('b', .5, 74, .4), ('b', 1, 77, .4), ('b', 1.5, 81, .4), ('b', 2.5, 80, .8)]),
        ('Bb', [(0, 46), (1.5, 46), (2, 45), (3, 41)], [('f', 1, 58, .35), ('f', 1.5, 57, .35), ('f', 2, 53, .9)]),
        ('E0', [(0, 40), (1, 43), (2, 46), (3, 43)], [('b', .5, 76, .4), ('b', 1, 74, .4), ('b', 1.5, 73, .4), ('b', 2.5, 70, .8)]),
        ('A7', [(0, 45), (1, 44), (2, 43), (2.5, 42), (3, 41), (3.5, 40)], [('x', 1, 73, .9), ('f', 2.5, 45, .35), ('f', 3, 49, .6)])]      # x = botella desafinada: el guiño de «esta desafina»
def en(q): e = math.floor(q); return (e + (SW if q - e > .4 else 0)) * NEG
def toca(P, comp, k0=0, gm=1.):
    for k, (ac, bajo, mel) in enumerate(comp):
        b = (k0 + k) * 4 * NEG
        for q, m in bajo: P.pon(pizz(m), b + en(q) + R(-.004, .004), R(.50, .60), -.08)
        for q in ((1, 3) if k % 2 == 0 else (1, 2.5, 3)): P.pon(guit(ACOR[ac]), b + en(q) + R(0, .006), R(.11, .15), .38)
        for q, l, g in ((1, .16, .10), (1.5, .09, .05), (3, .18, .11)) if k % 2 == 0 else ((.5, .1, .05), (1, .15, .10), (3, .22, .11)): P.pon(escob(l), b + en(q) - .02, g * R(.8, 1.1), -.35)
        for i, q, m, l in mel:
            if i == 'b': P.pon(botella(m, l * NEG + .05), b + en(q), .30 * gm, .22)
            elif i == 'x': P.pon(nor(soplo(440 * 2 ** ((m - 69 - .55) / 12), l * NEG + .05, .05)), b + en(q), .28 * gm, .22)
            else: P.pon(fagot(m, l * NEG), b + en(q), .34 * gm, -.28)
def musica_base(): P = Pista(8 * 4 * NEG, True); toca(P, BASE); return P.y
def musica_corte():      # dos compases que suben de puntillas y se paran EN SECO en la última nota, sin cola: detrás van el silencio tenso y el ¡BUM!
    P = Pista(8 * NEG + .11)
    for k in range(13): q = k * .5; P.pon(pizz(38 + k), en(q), .46 + .018 * k, -.08); (P.pon(fagot(50 + k, .30 * NEG), en(q), .16 + .016 * k, -.25) if k % 2 == 0 else P.pon(botella(62 + k, .34 * NEG), en(q), .14 + .016 * k, .25))
    n = int(7 * NEG * SR); v = np.arange(n) / n
    for m, p in ((62, -.6), (65, .6), (69, -.3), (74, .3)): f = 440 * 2 ** ((m - 69) / 12) * 2 ** (v ** 1.5 * 1 / 12); ph = 2 * pi * np.cumsum(f) / SR; P.pon(sum(np.sin(h * ph + h) / h for h in range(1, 9)) * (.6 + .4 * lento(n, 11)) * v ** 1.6, 0, .07, p)      # cuerdas temblando, al azar
    for m, i in ((38, 'p'), (50, 'p'), (57, 'f'), (61, 'f'), (69, 'b')): P.pon({'p': lambda: pizz(m)[:int(.11 * SR)], 'f': lambda: fagot(m, .11), 'b': lambda: botella(m, .11)}[i](), 7 * NEG, .46, 0)
    return ap(P.y[:int((7 * NEG + .11) * SR)], 3)
# ================= LISTA: nombre → (función, bucle, frase, dB que le tocan en la mezcla, qué es) =================
S = {}
def s(n, f, fr, db, que, bucle=False, obj=-20.): S[n] = (f, bucle, fr, db, que, obj)
for k, (d, a, b, sem, p) in SIL.items(): s(f'silbido_botella_{k}', lambda d=d, a=a, b=b, sem=sem, p=p: silbido(d, a, b, False, sem, p), {1: '10 («silba una botella»): la gemela de silbido_bomba', 2: '7 («silba otra») y 1 (F1, de paso)', 3: '5 («oye silbar una bomba»)'}[k], -5, {1: 'silbido normal', 2: 'corto y más agudo', 3: 'largo, desde muy alto'}[k])
s('silbido_bomba', lambda: silbido(*SIL[1][:3], True, *SIL[1][3:]), 'entre la 10 y la 11 (M3)', -4, 'misma curva que silbido_botella_1, 2 semitonos más grave y más llena')
for k, (f, b) in enumerate((((2050, ((.17, .42), (.27, .22), (.33, .11)))), (2380, ((.13, .5), (.20, .2))), (1790, ((.22, .36), (.35, .24), (.43, .13), (.48, .07)))), 1): s(f'clinc_piedra_{k}', lambda f=f, b=b: clinc_piedra(f, b), {1: '5 («y clinc»)', 2: '7', 3: '10 (la botella, antes de la bomba)'}[k], 0, 'clinc contra piedra, con rebotes')
for k, (f, t, c) in enumerate(((1900, 210, .34), (2250, 250, .28), (1680, 180, .41)), 1): s(f'clinc_palmera_{k}', lambda f=f, t=t, c=c: clinc_palmera(f, t, c), '7 y botellas sueltas por la selva', -3, 'toc de tronco, clinc y cae a la arena')
s('soplo_afinado', lambda: soplo(293.66, 1.3), '3 («sopla otra y escucha»)', -5, 'nota limpia, re'); s('soplo_desafina', soplo_desafina, '3, justo antes de «Esta desafina»', -4, 'medio tono baja, se tuerce y suelta un gallo')
s('chorro_botellas', chorro, '1 (F0, arranca con la imagen)', -2, 'la caja se vuelca y salen todas')
s('motor_fuera', motor_fuera, '1, 10 y 12 (planos desde el aire)', -13, 'bombardero por fuera, retumbo continuo', True); s('motor_dentro', motor_dentro, '2, 3 y 8', -14, 'bombardero por dentro, tapado', True); s('viento', viento, '1, 2, 3 y 8 (compuertas abiertas)', -16, 'aire de la bodega; no silba a propósito', True)
s('selva_noche', selva, '4, 5, 6, 7, 9 y 13', -17, 'cinco grillos, rana, búho y hojas', True); s('hamaca_1', lambda: hamaca(True), '4', -11, 'cruje al ir'); s('hamaca_2', lambda: hamaca(False), '4', -11, 'cruje al volver')
s('corren_300', corren, '5, 7, 9 y 10', -6, 'tropel con chanclas y ramas', True)
for k, a in enumerate(((225, 1., 0, 0), (180, 1.3, .30, 0), (265, .8, 0, .42), (200, 1., .18, 0)), 1): s(f'golpe_palmera_{k}', lambda a=a: golpe_palmera(*a), '9 («se estampan»)', -3, {1: 'seco', 2: 'el tronco se queda temblando', 3: 'y le cae un coco', 4: 'seco, más grave'}[k])
s('apretujon', apretujon, '5', -5, 'ropa, goma y «plop» del último'); s('puerta_hierro', puerta_hierro, '5 y 7', -5, 'chirría, portazo (a 0,86 s) y cerrojo (a 1,39 s)')
for k, f in enumerate((293.66, 349.23, 440), 1): s(f'farol_{k}', lambda f=f: farol(f), '9 (reparto) y 10 → 11 (M1)', -7, 'clic, llama y nota cálida')
s('faroles_cascada', cascada, '10 → 11 (M1 y M2, MOMENTO ESPECIAL); 12 más bajo', -2, 'uno, otro (0,72 s), otro y 297 más; de los lados al centro, lleno a 3,9 s')
s('silencio_tenso', silencio_tenso, 'entre el silbido y el ¡BUM!', -6, 'hilo de aire y un grillo que se calla', obj=-34.)
s('bum', bum, '11', -3, 'explosión con eco y tierra que cae', obj=-12.); s('tierra_cae', tierra, '11, si el plano se alarga', -6, 'terrones, arena y un coco al final (3,45 s)'); s('puerta_tapada', puerta_tapada, '11 (M4) y 14', -4, 'la tierra contra el hierro y el picaporte que no abre (2,05 s)')
s('eco_bunker', eco_bunker, '14 y 15', -9, 'aire cerrado, gotas y tres golpes en la puerta (2,95 s)')
s('musica_base', musica_base, 'todo, desde el fotograma 0', -13, f'8 compases a 112, re menor; se corta donde haga falta', True); s('musica_corte', musica_corte, 'final de la 10, hasta el ¡BUM!', -9, f'sube de puntillas y se para en seco a {7 * NEG + .11:.2f} s')
# ================= medir, igualar y escribir =================
def K(y):      # ponderación K (BS.1770), en frecuencia
    f = np.fft.rfftfreq(len(y) + 4800, 1 / SR); z = np.exp(-2j * pi * f / SR); g = lambda b, a: (b[0] + b[1] * z + b[2] * z * z) / (1 + a[0] * z + a[1] * z * z)
    G = g((1.53512485958697, -2.69169618940638, 1.19839281085285), (-1.69065929318241, .73248077421585)) * g((1, -2, 1), (-1.99004745483398, .99007225036621)); return np.fft.irfft(np.fft.rfft(y, len(y) + 4800, axis=0) * G[:, None], len(y) + 4800, axis=0)
def mmax(y):      # volumen del momento más fuerte (ventana de 0,4 s), en LUFS
    q = np.concatenate([np.zeros((1, 2)), np.cumsum(K(y) ** 2, 0)]); w = int(.4 * SR); i = np.arange(0, max(1, len(q) - w), 480); return -.691 + 10 * math.log10(((q[np.minimum(i + w, len(q) - 1)] - q[i]) / w).sum(1).max() + 1e-14)
def tope(y, te=.84): return np.where(np.abs(y) < .6, y, np.sign(y) * (.6 + (te - .6) * np.tanh((np.abs(y) - .6) / (te - .6))))      # redondea los picos: nunca pasa de −1,5 dB
def lee(n):
    with wave.open(f'{D}/{n}.wav') as w: c = w.getnchannels(); x = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, c) / 32768
    return x if c == 2 else np.repeat(x, 2, 1)
def escribe(n):
    global rng; f, bucle, *_, obj = S[n]; rng = np.random.default_rng(zlib.crc32(n.encode())); x = f(); assert np.isfinite(x).all(), n
    st = x if x.ndim == 2 else np.repeat(x[:, None], 2, 1); st = st - st.mean(0) if bucle else st
    for _ in range(4): st = tope(st * 10 ** ((obj - mmax(st)) / 20)) if _ else st * 10 ** ((obj - mmax(st)) / 20)
    o = st if x.ndim == 2 else st[:, :1]
    with wave.open(f'{D}/{n}.wav', 'wb') as w: w.setnchannels(o.shape[1]); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.round(o * 32767).astype('<i2').tobytes())
def demo():      # la historia entera en menos de un minuto, sin voz
    T = 58.; P = Pista(T); g = lambda db: 10 ** (db / 20); ev = []
    def p(n, t, ex=0, hasta=None, desde=0, fe=.02, pan=0):
        y = lee(n); db = S[n][3] + ex
        if hasta: L = int((hasta - t) * SR); y = np.tile(y, (math.ceil((desde * SR + L) / len(y)) + 1, 1)) if S[n][1] else y; y = ap(y[int(desde * SR):][:L], fe * 1000)
        if pan: y = y * np.array([math.sqrt((1 - pan) / 2), math.sqrt((1 + pan) / 2)]) * 1.414
        P.pon(y, t, g(db)); ev.append((t, n))
    return P, ev, p
def hazdemo():
    P, ev, p = demo(); X = 18 * 4 * NEG + 7 * NEG + .11      # X = se para todo: fin del silbido de la bomba y de la música
    # 1–3 el avión
    p('chorro_botellas', 0); p('motor_fuera', 0, 2, 5.6, fe=.25); p('viento', 0, 2, 12.3, fe=.3); p('musica_base', 0, 1, 18 * 4 * NEG, fe=.01); p('silbido_botella_2', 2.9, -3); p('clinc_palmera_1', 4.6, -2, pan=-.3)
    p('motor_dentro', 5.3, 3, 12.4, fe=.35); p('soplo_afinado', 6.3, 0); p('soplo_desafina', 8.0, 0)
    # 4–6 la base
    p('selva_noche', 10.2, 3, 34.6, fe=.5); p('hamaca_1', 10.9, 1); p('hamaca_2', 12.1, 1); p('silbido_botella_3', 13.3); p('corren_300', 13.8, 0, 16.0, fe=.35); p('apretujon', 14.3); p('puerta_hierro', 14.95); p('clinc_piedra_1', 16.7)
    # 7 otra, y otra, y otra
    p('silbido_botella_2', 18.6); p('corren_300', 19.0, -2, 20.6, 1., .3); p('clinc_piedra_2', 20.3); p('silbido_botella_2', 21.0, -2); p('clinc_palmera_2', 22.7, pan=.3); p('clinc_palmera_3', 23.4, -1, pan=-.35)
    # 9 a oscuras y los faroles
    p('corren_300', 23.9, 0, 27.8, 2., .35); p('golpe_palmera_1', 24.7, pan=-.4); p('golpe_palmera_2', 25.45, pan=.35); p('golpe_palmera_4', 26.05, pan=-.1); p('golpe_palmera_3', 26.8, pan=.2); p('farol_1', 28.3, pan=-.4); p('farol_2', 28.95); p('farol_3', 29.55, pan=.4)
    # 10 la botella de siempre… y los trescientos faroles
    p('silbido_botella_1', 30.5); p('corren_300', 31.0, -2, 34.4, 0, .4); p('clinc_piedra_3', 32.9); p('motor_fuera', 34.2, 0, X, fe=.012); p('faroles_cascada', 35.1)
    # M3 la bomba, todo se para, el silencio y el ¡BUM!
    p('musica_corte', 18 * 4 * NEG); p('silbido_bomba', X - 2.4); p('silencio_tenso', X, 0, X + .7, fe=.03); p('bum', X + .7); p('tierra_cae', X + 2.6, -3); p('puerta_tapada', 46.9)
    # 14–15 dentro
    p('eco_bunker', 49.6); p('musica_base', 53.0, 1, 57.2, 24 * NEG, .03)
    y = P.y * 10 ** (7 / 20); y = ap(tope(y[:int(57.6 * SR)], .80), 5); w = np.round(y * 32767).astype('<i2').tobytes()
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', '-b:a', '192k', H + '/demo111.mp3'], input=w, check=True); return sorted(ev, key=lambda e: e[0]), y
def recorrido(y, paso=.05):      # tono del silbido cada 50 ms: el pico del espectro cerca de la línea principal
    m = y.mean(1); n = 4096; o = []; v = np.hanning(n); f = np.fft.rfftfreq(n * 4, 1 / SR); ant = None
    for i in range(int(.1 * SR), len(m) - n, int(paso * SR)):
        M = np.abs(np.fft.rfft(m[i:i + n] * v, n * 4)); k = (f > 450) & (f < 2600) if ant is None else (f > ant * .88) & (f < ant * 1.10); ant = f[k][M[k].argmax()]; o.append(ant)
    return np.array(o)
if __name__ == '__main__':
    os.makedirs(D, exist_ok=True); q = [a for a in sys.argv[1:] if a in S] or list(S)
    for n in q: escribe(n)
    ev, y = hazdemo(); faltan = [n for n in S if n not in {e[1] for e in ev}]; print('sonidos', len(S), '· demo', f'{len(y) / SR:.1f} s · fuera de la demo: {faltan}')
