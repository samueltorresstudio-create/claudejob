#!/usr/bin/env python3
"""audio102.py — sonido del 102 «La frontera». python3 audio102.py SALIDA.wav [lista]
Todos los tiempos salen de video102.py/escenas102.py: con voz102.json (de voz102.py) se recoloca solo. Los pasos y las caídas se leen de la propia animación.
Voz: si existen ../audio/voz102.wav y voz102.json, entra la voz del usuario; la música y los efectos bajan cuando habla. SINVOZ=1 la deja fuera.
Sale SALIDA.wav (48 kHz, ya con su volumen final: al montar NO se le pasa loudnorm, que subiría el silencio de «¿para qué?») y SALIDA.json (lista de sonidos).
Sin soplidos en los movimientos de cámara (queja del 82) y sin golpecitos regulares (queja del 85)."""
import json, math, os, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
from scipy.ndimage import maximum_filter1d, minimum_filter1d, uniform_filter1d
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import video102 as V
OUT = sys.argv[1]; SR = 48000; TOT = V.TOT; COLA = 3.0; N = int(round(TOT * SR)); NB = N + int(COLA * SR); pi = math.pi
rng = np.random.default_rng(102); R = rng.uniform; Q = lambda t: math.ceil(t * 30 - 1e-6) / 30      # Q = primer fotograma en el que se ve
ss, lin, hop = V.ss, V.lin, V.hop
FX, SALA, VALLE, MUS, AMB = [np.zeros((NB, 2)) for _ in range(5)]; EV = []
# ================= herramientas =================
tt = lambda d: np.arange(max(1, int(d * SR))) / SR
nor = lambda x: x / (np.abs(x).max() + 1e-12)
def env(d, a, c): x = tt(d); return np.minimum(1, x / max(a, 1e-4)) * np.exp(-np.maximum(0, x - a) / c)
def cap(*L):      # suma capas de distinta duración
    o = np.zeros(max(len(x) for x in L))
    for x in L: o[:len(x)] += x
    return o
def tarde(x, d): return np.concatenate([np.zeros(int(d * SR)), x])
def banda(x, lo, hi, o=2): return sosfilt(butter(o, [max(20, lo), min(hi, SR * .47)], 'band', fs=SR, output='sos'), x)
def rui(d, lo, hi, a=.002, c=.08): return nor(banda(rng.standard_normal(len(tt(d))), lo, hi)) * env(d, a, c)
def bar(f0, f1, d, c, k=6): x = tt(d); f = f1 + (f0 - f1) * np.exp(-x * k / d); return np.sin(2 * pi * np.cumsum(f) / SR) * env(d, .001, c)      # golpe que cae de tono
def mod(f, R_, d, c, br=.6): x = tt(d); return nor(sum(br ** i * np.sin(2 * pi * f * r * x + R(0, .6)) * np.exp(-x / (c / (1 + .55 * i))) for i, r in enumerate(R_))) * np.minimum(1, x / .0006)      # cuerpo que suena al golpearlo
MADERA, HIERRO, LOZA = (1, 1.61, 2.43, 3.3, 4.7), (1, 2.32, 3.71, 5.1, 6.4), (1, 1.83, 2.71, 4.13, 5.6)
def curva(f, d): x = tt(d); return np.interp(x, np.linspace(0, d, len(f)), f)
def pon(bus, x, w, g, pan=0):
    i = int(round(w * SR))
    if i < 0: x = x[-i:]; i = 0
    x = x[:NB - i]; p = max(-.9, min(.9, pan)); bus[i:i + len(x), 0] += x * g * math.sqrt((1 - p) / 2) * 1.414; bus[i:i + len(x), 1] += x * g * math.sqrt((1 + p) / 2) * 1.414
DENTRO = [(V.T_V4 + .75, V.T_V7 + .25), (V.T_V7 + .75, V.T_SW), (V.T_V13 + .55, V.T_SW2), (V.T_V15 + .8, V.T_V18 + .35)]; dentro = lambda t: any(a <= t < b for a, b in DENTRO)
def A(x, w, g, pan=0, rv=.16, bus=None, n=None):      # g = pico real; rv = cuánto va a la sala (dentro) o al valle (fuera); n = nombre para la lista
    if w >= TOT - .004 or len(x) < 2: return
    x = nor(x); pon(FX, x, w, g, pan)
    if rv: pon(bus if bus is not None else SALA if dentro(w) else VALLE, x, w, g * rv, pan * .5)
    if n: EV.append((round(w, 3), n, round(float(g), 2)))
def donde(t, P, k=.65):      # de qué lado de la pantalla viene
    try: q = V.pr(V.cam_t(t), P); return max(-k, min(k, (q[0] - 540) / 540 * k)) if q[2] > .1 else 0
    except Exception: return 0
# ================= golpes (cada uno sale distinto: tono, dureza y tierra al azar) =================
def toc(f=190, tierra=.6, duro=.5): f *= R(.94, 1.07); return cap(mod(f, MADERA, .30, R(.05, .085)), bar(R(105, 135), R(42, 54), .22, .07) * tierra * 1.3, rui(.05, 900, R(4500, 7500), .0005, .012) * duro, rui(.16, 200, 1700, .002, .05) * tierra * .5)      # un poste que cae en su agujero
def clava(f=128): return cap(bar(R(135, 160), 36, .60, .17) * 1.3, mod(f * R(.95, 1.05), MADERA, .5, .13), rui(.07, 1200, 7500, .0005, .016) * .8, rui(.42, 160, R(1500, 2300), .003, .13) * .6, tarde(mod(R(560, 680), HIERRO, .4, .09) * .12, .03))      # hincado a dos manos: tierra, palo y la anilla
def arranca(): return cap(bar(70, 330, .11, .06, 2) * .9, tarde(rui(.34, 250, 3400, .004, .11), .03), tarde(bar(120, 52, .26, .09), .02) * .8, tarde(mod(R(150, 180), MADERA, .25, .07) * .4, .04))      # ¡plop!, sale de la tierra
def terrones(w, n, g, a=.25, b=.75, pan=0):
    for _ in range(n): q = w + R(a, b); A(cap(bar(R(150, 300), R(60, 90), .08, .03), rui(.07, 250, R(1500, 3200), .001, .022) * .8), q, g * R(.35, 1), pan + R(-.5, .5), .08)
def soga(d, g0=14, g1=60, f=430, f1=None):      # cuerda gorda que se tensa: tirones sueltos, nunca a compás
    x = np.zeros(len(tt(d))); q = 0; f1 = f1 or f * 1.8
    while q < d - .02:
        u = q / d; y = mod((f + (f1 - f) * u) * R(.8, 1.25), (1, 1.87, 2.9), .05, .011); i = int(q * SR); y = y[:len(x) - i]; x[i:i + len(y)] += y * R(.3, 1) * (.35 + .65 * u); q += rng.exponential(1 / (g0 + (g1 - g0) * u)) + .004
    return nor(x)
def fibra(d, f0, f1): x = tt(d); f = curva([f0, f0 * 1.05, (f0 + f1) / 2, f1], d) * (1 + .012 * np.sin(2 * pi * 6.3 * x)); p = 2 * pi * np.cumsum(f) / SR; return nor(sum(np.sin(h * p + h) / h ** 1.1 for h in range(1, 9))) * np.clip(x / (.25 * d), 0, 1)      # nota de cuerda que sube
def twang(f=98, d=.7, vib=9): x = tt(d); p = 2 * pi * np.cumsum(f * (1 + .10 * np.exp(-x * 7) * np.sin(2 * pi * vib * x))) / SR; return nor(sum(np.sin(h * p) / h ** 1.2 * np.exp(-x * (3 + 1.6 * h)) for h in range(1, 9))) * np.minimum(1, x / .002)      # la cuerda da un tirón y vibra
def zas(d=.22, f0=700, f1=5200): x = tt(d); y = rng.standard_normal(len(x)); lo = banda(y, f0, f0 * 2.4); hi = banda(y, f1 * .5, f1 * 1.6); u = x / d; return nor((lo * (1 - u) + hi * u) * u ** 2.2)      # latigazo: sube…
def chas(): return cap(rui(.05, 2200, 14000, .0003, .008), rui(.16, 700, 5000, .0005, .035) * .5, bar(900, 160, .06, .02) * .5)      # …y restalla
def fiu(d, f0, f1): x = tt(d); y = banda(rng.standard_normal(len(x)), min(f0, f1) * .7, max(f0, f1) * 1.7); return nor(nor(y) * .5 + np.sin(2 * pi * np.cumsum(np.linspace(f0, f1, len(x))) / SR) * .4) * np.sin(pi * np.clip(x / d, 0, 1)) ** .8      # una COSA que vuela (nunca la cámara)
def tela(d=.25, lo=300, hi=3200): x = rui(d, lo, hi, d * .25, d * .3); return cap(x, bar(150, 80, .12, .05) * .35)
def paso(sue): return dict(hierba=lambda: cap(rui(R(.07, .11), 350, R(2200, 4200), .008, .030), bar(R(95, 125), 55, .09, .03) * .7), tarima=lambda: cap(mod(R(150, 215), MADERA, .14, .032), rui(.03, 700, 4200, .0006, .010) * .6, bar(120, 60, .08, .03) * .5), piedra=lambda: cap(rui(.035, 900, 5200, .0005, .012), bar(R(170, 230), 90, .07, .022) * .8, rui(.10, 1500, 6000, .006, .03) * .25))[sue]()
def crac(n=7, d=.14, f=360):
    x = np.zeros(len(tt(d + .2)))
    for k in range(n): y = cap(rui(.05, 700, R(5000, 9000), .0004, .015), mod(f * R(.6, 1.7), MADERA, .09, .022)) * R(.4, 1); i = int(d * (k / n) ** 1.4 * R(.7, 1.2) * SR); y = y[:len(x) - i]; x[i:i + len(y)] += y
    return nor(x)
def hierro(f=430, d=.6, c=.14): return cap(mod(f * R(.95, 1.05), HIERRO, d, c, .7), rui(.03, 1500, 8000, .0005, .008) * .6, bar(210, 90, .12, .05) * .6)
def loza(f=1750, d=.35): return cap(mod(f * R(.9, 1.12), LOZA, d, R(.05, .09), .75), rui(.012, 3000, 12000, .0003, .003) * .5)
def cascote(n, d, f=1500): x = np.zeros(len(tt(d + .3))); return nor(sum((lambda y, i: np.pad(y, (i, len(x) - i - len(y))))(loza(f * R(.6, 1.9), .2) * R(.2, 1), int(R(0, d) * SR)) for _ in range(n)))
def clic(f=1900): return cap(mod(f * R(.92, 1.08), (1, 1.7, 2.6), .05, .008), rui(.012, 2500, 9000, .0003, .003) * .7, bar(400, 220, .03, .01) * .5)
def boing(f0, f1, d=.38, v=19): x = tt(d); return np.sin(2 * pi * np.cumsum(np.linspace(f0, f1, len(x)) * (1 + .05 * np.sin(2 * pi * v * x))) / SR) * env(d, .003, d * .35)
def glub(f=300): return bar(f, f * 2.1, .09, .045, 2)
def plof(): return cap(rui(.22, 180, 1700, .002, .06), bar(260, 70, .16, .06), tarde(glub(210) * .4, .03))
def gota(f=1150): return cap(bar(f, f * 1.55, .06, .018, 2), tarde(rui(.02, 3000, 9000, .0005, .004) * .1, .002))
def bum(d=1.8, f0=95, f1=25, c=.55): return cap(bar(f0, f1, d, c, 9) * 1.2, rui(d * .7, 35, 900, .002, c * .5) * .8, rui(.05, 1500, 9000, .0004, .014) * .5)
def retumbo(d, lo=28, hi=140, sube=1.6): x = tt(d); return nor(banda(rng.standard_normal(len(x)), lo, hi)) * (x / d) ** sube
def cerrojo(): return cap(hierro(300, .35, .07), tarde(hierro(210, .45, .09), R(.075, .095)))
def esposas(): return nor(sum((lambda y, i: np.pad(y, (i, int(.55 * SR) - i - len(y))))(cap(mod(R(2300, 3100), HIERRO, .06, .010), rui(.012, 3000, 11000, .0003, .004)) * a, int(q * SR)) for q, a in ((0, .5), (.021, .45), (.039, .6), (.055, .5), (.082, 1), (.20, .55), (.222, .5), (.238, .6), (.262, 1), (.33, .35))))      # crrric-clac, dos veces
def llaves(n=6, d=.35): return nor(sum((lambda y, i: np.pad(y, (i, int((d + .3) * SR) - i - len(y))))(mod(R(2600, 5200), HIERRO, .18, .035) * R(.3, 1), int(R(0, d) * SR)) for _ in range(n)))
def ronca(d=.85, f=31):      # ronquido: aire con vibración irregular
    x = tt(d); p = np.cumsum(f * (1 + .12 * np.sin(2 * pi * 1.7 * x) + .05 * banda(rng.standard_normal(len(x)), 20, 60))) / SR; r = np.exp(-(p % 1) * 5); y = banda(rng.standard_normal(len(x)), 140, 900) * r; return nor(y) * np.sin(pi * x / d) ** 1.3
def boca(f, vocal, d, a=.015, aire=.12):      # instrumento de viento con sordina que «habla» sin palabras: risas, sustos y pucheros
    x = tt(d); ph = 2 * pi * np.cumsum(f if np.ndim(f) else np.full(len(x), f)) / SR; ph = ph[:len(x)]; y = sum(np.sin(h * ph) / h ** .8 for h in range(1, 22)); o = sum(banda(y, c * .82, c * 1.2) * g for c, g in vocal); return nor(nor(o) + aire * nor(banda(rng.standard_normal(len(x)), 500, 3000))) * np.minimum(1, x / a) * np.clip((d - x) / (.45 * d), 0, 1)
O_, A_, U_ = ((430, 1), (820, .6), (2300, .1)), ((740, 1), (1180, .6), (2500, .18)), ((330, 1), (690, .4), (2200, .05))
def mu(d=.95, k=1): return boca(curva([105 * k, 150 * k, 158 * k, 140 * k, 98 * k], d), ((300, 1), (640, .7), (1500, .15)), d, .09, .05)
def gallo(k=1): x = [];  [x.append(boca(curva([f0 * k, f1 * k, f2 * k], d), ((1050, 1), (1900, .8), (3100, .3)), d, .012, .08) * g) for f0, f1, f2, d, g in ((470, 640, 610, .13, .7), (620, 700, 660, .10, .7), (690, 900, 860, .15, .9), (860, 980, 640, .42, 1))]; return np.concatenate(x)
def coc(f=560): return boca(curva([f, f * 1.25, f * .8], .09), ((900, 1), (1700, .6)), .09, .006, .2)
def fuera_de_plano(P, t): q = V.pr(V.cam_t(t), P); return q[2] < .3 or not (-250 < q[0] < 1330 and -400 < q[1] < 2500)
# ================= 0 · lo que ya sabe la animación: pasos y caídas =================
LOG, AIRE, _a = {}, {}, [None, 0]; _anda, _pj = V.anda, V.pj
def anda2(who, d, v, vx, A=150, B=120): _a[0] = (who, d * .55 / (2 * A * V.MD[who][0] / 1700), v); return _anda(who, d, v, vx, A, B)
def pj2(s, who, id, foot, K, legs=None, air=0, **ex):
    c = _pj(s, who, id, foot, K, legs=legs, air=air, **ex)
    if _a[0] and _a[0][0] == who and legs is not None: LOG.setdefault(id, []).append((s.t, _a[0][1], _a[0][2], V.P3(c['foot'])))
    AIRE.setdefault(id, []).append((s.t, air, V.P3(c['foot']))); _a[0] = None; return c
V.anda, V.pj = anda2, pj2; [V.frame(i) for i in range(V.NF)]; V.anda, V.pj = _anda, _pj
def suelo_de(P): x, z = P[0], P[-1]; return 'tarima' if (26.5 < x < 33.5 and z < .8) or x < -55 else 'piedra' if (x > 295 and z < 10) else 'hierba'
PESO = dict(gd=1.5, ge=1.6, hm=1.0, gf=.8, pz=1.15, al=.9, pa=1.05, br=.9); npas = 0; ULT = {}
for id, L in LOG.items():
    for (t0, p0, v0, _), (t1, p1, v1, P) in zip(L, L[1:]):
        if t1 - t0 > .05 or abs(p1 - p0) > .6: continue
        for k in (0, .5):
            if math.floor(p1 + k) != math.floor(p0 + k) and max(v0, v1) > .5:
                q = V.pr(V.cam_t(t1), P)
                if fuera_de_plano(P, t1): continue
                g = .085 * PESO.get(id.rstrip('0123456789dF'), 1) * min(1.5, max(.3, 4.2 / q[2])) * min(1.35, .75 + .12 * max(v0, v1)); g *= .33 if id == 'hm10' else .55 if id == 'hm' and V.T_IDA < t1 < V.T_V3 else 1      # de puntillas; y en «¿para qué?», casi nada
                _p = paso(suelo_de(P)); _g = g * R(.75, 1.2)
                if t1 - ULT.get(id, -9) < .13: continue      # nadie da más de 7 pasos por segundo: si no, suena a repiqueteo
                ULT[id] = t1; A(_p, Q(t1), _g, donde(t1, P), .10, n='paso ' + id); npas += 1
for id, L in AIRE.items():      # cada vez que alguien vuelve al suelo
    alto_ = 0
    for (t0, a0, _), (t1, a1, P) in zip(L, L[1:]):
        if t1 - t0 > .05: alto_ = 0; continue
        alto_ = max(alto_, a0)
        if a0 > .03 and a1 <= .012 and alto_ > .06 and id not in ('gd9', 'br16', 'hm', 'hmF', 'ni', 'br', 'br15', 'hm13', 'hm14', 'br14'):
            le = V.pr(V.cam_t(t1), P)[2]; A(cap(paso(suelo_de(P)), bar(130, 52, .16, .05)), Q(t1), min(.24, .10 + .5 * alto_) * min(1, 6 / le) * PESO.get(id.rstrip('0123456789'), 1), donde(t1, P), .12, n='cae ' + id); alto_ = 0
def dias(a, d, n, g=.30, f=175, sube=14, P=None, nombre='la raya avanza', cre=0):      # la raya entera da n saltos: despega con un «pop» y cae con varios postes casi a la vez
    for k in range(n):
        s, w = a + d * k / n, Q(a + d * (k + 1) / n); gk = g * (1 + cre * k / max(1, n - 1)); A(bar(110, 240, .07, .03, 2), Q(s) + .012, gk * .30, 0, .05)
        for j, (e, q, p) in enumerate(((0, 1, 0), (R(.016, .03), .5, -.45), (R(.036, .06), .4, .45))): A(toc((f + sube * k) * (1, .88, 1.17)[j], .8 - .2 * j), w + e, gk * q, p + (donde(w, P) if P else 0), .20, n=nombre if j == 0 else None)
T = V
# ================= 1 · GANCHO: el tirón, el clavado y la OLA =================
A(cap(arranca(), rui(.5, 160, 3800, .001, .14) * .9, bar(150, 40, .5, .15)), 0, .80, 0, .25, n='tirón del poste: sale de la tierra'); A(twang(82, .8, 8), .01, .30, .2, .2, n='la cuerda pega un tirón'); A(crac(5, .10, 300), .02, .22, -.1); terrones(0, 16, .16, .22, .80)
A(soga(.30, 20, 40, 380), .10, .10); A(ronca(.85), .24, .055, .35, n='ronca el guardia')
w = Q(T.T_CAE); A(cap(bar(120, 42, .35, .11), paso('hierba'), tarde(paso('hierba'), .035), mod(120, MADERA, .3, .08) * .5), w, .42, 0, .15, n='cae de pie con el poste')
for q, g in ((.17, .10), (.36, .07)): A(mod(R(190, 240), MADERA, .16, .04), w + q, g, .1)      # el palo le cabecea en el hombro
A(tela(.22), T.T_TOC - .46, .12); A(fiu(.24, 260, 620), T.T_TOC - .27, .12); T0 = Q(T.T_TOC)
A(clava(118), T0, .78, 0, .35, n='¡TOC!, clava el poste'); A(bum(1.0, 110, 34, .26), T0, .42, 0, .1); A(twang(110, .5, 11), T0 + .015, .20, 0, .2); terrones(T0, 9, .12, .25, .7, .1)
OLA = []      # cuándo despega y cuándo cae cada poste: la misma cuenta que _raya() y fase()
def llega(D): return math.log(1 + D / 2.2) / 3.9 if D < 2.2 * (math.exp(3.705) - 1) else .95 + (D - 2.2 * (math.exp(3.705) - 1)) / 330
FIN_OLA = Q(T.T_DIV + .1); ESC = [0, 3, 5, 7, 10, 12, 15, 17, 19, 22, 24]      # el xilófono de postes: sube por la escala
for j in range(1, 147):
    z = 3 * j; d, c = T.T_TOC + llega(z), T.T_TOC + llega((z + 5) / .66)
    if d < FIN_OLA and j <= 9: A(cap(bar(90 + 8 * j, 260 + 18 * j, .07, .03, 2), rui(.05, 300, 2500, .001, .015) * .5), Q(d) if j < 5 else d, .26 * .93 ** j, .25 * (-1) ** j, .1, n='ola: despega el poste %d' % j if j < 5 else None)
    if c >= FIN_OLA: break
    OLA.append(c); f = 150 * 2 ** (ESC[min(len(ESC) - 1, j - 1)] / 12) * (1 if j < 12 else R(.9, 1.4)); g = .62 * .93 ** (j - 1) if j < 9 else .62 * .93 ** 8 * (9 / j) ** .42
    A(cap(toc(f, max(.15, 1 - .09 * j), .6), mod(f, (1, 3.98, 9.2), .35, .09, .35) * .8), Q(c) if j < 4 else c, g, .5 * math.sin(j * 1.9) * min(1, j / 5), .22 + .02 * min(j, 12), n='ola: cae el poste %d' % j if j < 9 else 'ola: redoble hasta el horizonte' if j == 9 else None)
d = FIN_OLA - T0; A(retumbo(d, 32, 190, 1.3), T0, .46, 0, .1, n='ola: retumbo que crece'); x = tt(d); y = banda(rng.standard_normal(len(x)), 500, 5200) * (x / d) ** 2.2; A(y, T0, .17, 0, .2); A(fibra(d, 98, 392) * (tt(d) / d) ** 1.5, T0, .10, -.2, .2)
A(cap(tarde(zas(.16), 0)), FIN_OLA - .16, .20); A(chas(), FIN_OLA, .52, .15, .6, n='la raya cae como un látigo'); A(cap(bum(1.7, 90, 27, .45), clava(96)), FIN_OLA, .95, 0, .55, n='¡BUM!, el país entero encaja')
for k in range(9): A(toc(R(120, 300)), FIN_OLA + R(.03, .30), .16 * R(.4, 1), R(-.8, .8), .4)
w = Q(T.T_TAC)
for k in range(4): A(cap(clic(1250 + 160 * k), mod(620 + 95 * k, MADERA, .08, .018)), w + (-.155, -.10, -.05, 0)[k], (.13, .15, .17, .34)[k], .1 * k, .1, n='la regla se abre: tac' if k == 3 else None)
for a, g, f in ((T.T_PAL, .30, 150), (T.T_PAL + .24, .22, 185)): A(cap(rui(.12, 250, 2200, .002, .035), bar(f, 60, .13, .04)), Q(a), g, -.05, .06, n='palmadita al tepe')
# ================= 2 · AMANECE =================
for k in range(3): A(clic(1500 - 190 * k), T.T_IDA + .10 + (0, .07, .125)[k], .08, 0, .05, n='pliega la regla' if k == 0 else None)
A(gallo(1.0), T.T_DES - .05, .085, -.6, .9, VALLE, n='gallo'); A(crac(3, .10, 520), T.T_DES + .06, .07, .2); A(boca(curva([190, 330, 210], .42), A_, .42, .10, .4), T.T_DES + .12, .05, .2, .1, n='bostezo'); A(loza(1900), T.T_DES + .34, .09, .3, .1, n='la taza'); A(rui(.20, 1800, 6500, .03, .07), T.T_VE2 + .02, .035, .2, .05)
A(cap(mod(265, MADERA, .22, .055), rui(.05, 400, 3000, .001, .015) * .7), Q(T.T_PA1), .26, .1, .1, n='palmada al poste'); A(twang(131, .35, 7), T.T_PA1 + .02, .06); A(cap(mod(222, MADERA, .26, .07), rui(.06, 300, 2200, .001, .018) * .8), Q(T.T_PA2), .34, .1, .1, n='palmada al poste, más fuerte'); A(twang(117, .45, 7), T.T_PA2 + .02, .09)
w = Q(T.T_NAR); A(cap(twang(147, .6, 13), rui(.05, 700, 4000, .0006, .012) * .6), w, .40, 0, .15, n='la cuerda le da en la nariz'); A(boing(430, 250, .34, 17), w + .03, .13, 0, .1); A(cap(plof(), tarde(gota(900), .10), tarde(gota(1300), .17)), w + .06, .11, .2, .08, n='salta el café'); A(tela(.2), T.T_NAR + .28, .06); A(twang(104, .7, 5), Q(T.T_NAR + .72), .15, -.1, .2, n='la cuerda vuelve a su sitio')
# ================= 3 · LA VACA =================
dias(T.T_V3 + .02, .84, 3, .28, 170, 18); A(tela(.16, 200, 1800), T.T_V3 + .46, .08); A(mu(.98), Q(T.T_V3 + .56), .17, -.35, .25, n='¡muuu!')
cen = lambda g, w, f=640: A(cap(mod(f * R(.97, 1.03), (1, 1.52, 2.31, 3.6), .45, .10), rui(.01, 2000, 6000, .0005, .003) * .3), w, g, -.35, .15)
for q in (.30, .62, 1.05): cen(.055 * R(.7, 1.1), T.T_V3 + .5 + q)      # el cencerro, mientras mastica
w = Q(T.T_FOT); A(cap(clic(1500), tarde(rui(.35, 900, 9000, .001, .09), .012), tarde(bar(240, 90, .10, .03), .01)), w, .34, .35, .15, n='foto: clic y fogonazo'); A(np.sin(2 * pi * np.cumsum(np.linspace(3100, 5200, len(tt(.55)))) / SR) * env(.55, .08, .3), w + .10, .012, .35, .1)
w = Q(T.T_SEL); A(tela(.14), T.T_SEL - .42, .05); A(fiu(.12, 500, 260), w - .12, .06); A(cap(bar(170, 58, .28, .08), mod(205, MADERA, .22, .05) * .8, rui(.06, 500, 5200, .0006, .016) * .9), w, .52, .2, .15, n='¡PUM!, el sello en el pasaporte'); A(mu(.36, 1.7), w + .07, .13, -.35, .15, n='la vaca da un respingo'); cen(.12, w + .02); cen(.09, w + .24, 600)
for q, g in ((.21, .16), (.42, .08)): A(cap(paso('hierba'), bar(110, 50, .14, .05)), Q(T.T_SEL + q), g, -.3, .08)      # pezuñas
A(rui(.10, 1500, 8000, .01, .03), T.T_SEL + .24, .05, .3, .05)
# ================= 4 · LA CASA PARTIDA =================
dias(T.T_V4 + .05, .67, 4, .26, 165, 16)
for q in (.80, 1.02): A(loza(2300, .2), T.T_V4 + q + R(0, .04), .05, R(-.4, .4), .12, n='cucharas' if q < .9 else None)
a, b = T.T_RAY - .02, T.T_PAR; d = b - a; x = tt(d); A(nor(banda(rng.standard_normal(len(x)), 350, 2600)) * (.25 + .75 * (x / d) ** 1.5) * (.75 + .25 * np.sin(2 * pi * np.cumsum(curva([5, 9, 6, 13], d)) / SR)), a, .08, -.4, .1, n='la cuerda se arrastra por la mesa'); A(soga(d, 9, 46, 330), a, .11, -.2, .1)
A(cap(loza(1500), tarde(cascote(5, .12), .03)), Q(T.T_RAY + .20), .24, -.4, .2, n='salta el primer plato'); A(cap(loza(1850), mod(300, MADERA, .1, .03)), Q(T.T_RAY + .36), .20, 0, .2, n='salta el segundo plato'); A(cascote(8, .16, 1900), T.T_RAY + .70, .13, -.3, .2)
w = Q(T.T_PAR); A(cap(crac(11, .15, 260), mod(135, MADERA, .4, .10), bar(150, 44, .40, .11) * 1.1), w, .66, 0, .25, n='¡CRAC!, la mesa partida'); A(cap(plof(), rui(.3, 300, 2600, .003, .08) * .6), w + .055, .30, .3, .15, n='la tarta en la cara'); A(cascote(13, .30, 1700), w + .02, .20, .1, .25); A(cap(loza(1300), cascote(7, .15, 1500)), w + .47, .15, .3, .2)
for k in range(3): A(glub(R(180, 260)), w + .42 + .17 * k + R(0, .05), .05, .3, .05)      # la nata resbala
w = T.T_URG; A(cap(boca(curva([95, 70, 120, 62], .42), U_, .42, .04, .3), tarde(glub(170), .12), tarde(glub(230), .27)), w, .16, -.1, .1, n='le entran ganas: la tripa'); A(boing(330, 620, .22, 24), T.T_COR - .04, .10, .1, .08, n='sale corriendo'); A(crac(3, .06, 600), T.T_COR, .07)
w = Q(T.T_BAR); A(cap(hierro(330, .5, .10), mod(170, MADERA, .3, .07), bar(140, 55, .22, .07)), w + .066, .46, .3, .25, n='¡CLAC!, baja la barrera'); A(boing(170, 150, .5, 13), w + .08, .08, .3, .15); A(rui(.12, 1500, 5500, .02, .03), w - .06, .05)
# ================= 5 · ¿MOTIVO DEL VIAJE? =================
bai = max(T.T_BAR - .08, T.T_COR + .80); k = 0
while bai + k / 3.8 < T.T_CUE - .05:      # baila con las rodillas juntas: el pie cae cuando cae en la imagen, pero cada taconazo es distinto y casi todos muy flojos
    q = bai + k / 3.8; g = .055 * (1 if k % 5 in (0, 3) else R(.2, .5)); A(paso('tarima'), Q(q), g, R(-.25, .05), .1, n='baila de un pie a otro' if k == 1 else None); k += 1
for q, f in ((T.T_BAR + .55, 210), (T.T_MOT + .30, 250), (T.T_MOT + 1.10, 190), (T.T_PIS + .62, 270)): A(cap(glub(f), tarde(glub(f * 1.3), .11)), q, .09, -.15, .08, n='gluglú de la vejiga')
A(tela(.2), T.T_V6 + .30, .06, .3); A(clic(900), T.T_MOT + .02, .08, .3, .1, n='prepara el sello'); A(boca(curva([150, 135], .30), U_, .30, .03, .1), T.T_MOT + .82, .05, .3, .1, n='«mmm»: niega con la cabeza')
w = Q(T.T_PIS); A(boca(curva([360, 640, 560], .30), A_, .30, .008, .06), w - .03, .13, -.1, .12, n='trompetilla de apuro'); A(boing(500, 820, .24, 26), w + .10, .06)
w = Q(T.T_CUE); A(fiu(.24, 400, 900), w + .06, .11, .2, .05, n='se cuela'); A(cap(mod(118, MADERA, .45, .11), bar(130, 42, .40, .12), rui(.07, 700, 5200, .0006, .02) * .8), Q(T.T_CUE + .46), .52, .3, .35, n='¡PLAM!, la puerta del baño'); A(cerrojo(), T.T_CUE + .60, .09, .3, .15); x = tt(.95); A(nor(banda(rng.standard_normal(len(x)), 900, 5200)) * (.7 + .3 * np.sin(2 * pi * np.cumsum(6 + 3 * np.sin(x * 9)) / SR)) * np.minimum(1, x / .08) * np.clip((.95 - x) / .5, 0, 1), T.T_CUE + .70, .05, .35, .35, SALA, n='el chorrito, qué alivio')
# ================= 6 · EL GENERAL =================
dias(T.T_V7 + .05, .7, 2, .22, 160, 20); A(tela(.3, 150, 1500), T.T_V7 + .72, .07, -.3, .1, n='la lona de la tienda')
for q in (.80, 1.08, 1.36): A(rui(.09, 1700, 8500, .008, .025), T.T_V7 + q, .045 * R(.7, 1.2), -.4, .08, n='la libreta del flaco' if q < 1 else None)
A(cap(tela(.25), tarde(llaves(4, .15) * .3, .06)), T.T_MIR - .02, .09, .3, .1, n='el general se inclina: medallas')
for q, g in ((T.T_MIR + .26, .13), (T.T_MIR + .52, .13), (T.T_MIR + .78, .13), (T.T_QUE + .40, .12), (T.T_CAM + .10, .16), (T.T_CAM + .27, .17), (T.T_CAM + .46, .20)): A(cap(rui(.075, 1300, 6200, .045, .012), tarde(cap(clic(2300), mod(880 * R(.95, 1.2), MADERA, .06, .014)), .066)), Q(q) - .066, g, -.05, .08, n='la rayita del mapa da un paso')
k = 0
def ja(w, g, f, d=.17): A(cap(boca(curva([f * 1.12, f, f * .84], d), O_, d, .012, .22), bar(f * .9, f * .5, .10, .04) * .4), w, g, .30, .14, SALA)
while (k + .5) / 4.6 < T.T_QUE - .26 - T.T_RIS: q = T.T_RIS + (k + .5) / 4.6 - .055; ja(q, (.30, .34, .27, .32, .24, .30, .20)[k % 7], (118, 126, 112, 131, 106, 122, 96)[k % 7] * R(.97, 1.03), R(.13, .18)); EV.append((round(q, 3), 'risa del general (tuba, sin palabras)', .3)); k += 1
for j, f in ((0, 105), (1, 128), (2, 92)):
    q = T.T_RIS + .22 + .435 * j
    if q < T.T_QUE - .2: A(cap(mod(f * 1.3, MADERA, .3, .07), bar(140, 48, .24, .07), rui(.04, 500, 3500, .0006, .012) * .6, tarde(cascote(4, .1, 2600) * .22, .02)), Q(q), (.34, .24, .30)[j], .15, .2, n='puñetazo en la mesa')
A(nor(banda(rng.standard_normal(len(tt(.65))), 1800, 7000)) * (.5 + .5 * np.sin(2 * pi * np.cumsum(14 + 4 * rng.standard_normal(len(tt(.65))).cumsum() / 400) / SR)) * np.clip((.65 - tt(.65)) / .3, 0, 1), T.T_RIS + .06, .035, -.45, .08, n='al flaco le tiembla la libreta')
A(boca(curva([260, 210, 235, 180], .24), U_, .24, .02, .3), T.T_QUE - .24, .05, .3, .1)
for k in range(3): q = T.T_CAM + .14 + (k + .1) / 4.6; ja(q, (.30, .26, .20)[k], (128, 115, 104)[k], .16)
EV.append((round(T.T_CAM + .16, 3), 'segunda carcajada', .3)); A(cap(rui(.16, 1200, 8000, .06, .04), tarde(bar(500, 900, .08, .03, 2) * .3, .1)), T.T_SW - .10, .11, 0, .15, n='entramos en el papel del mapa')
# ================= 7 · FOCOS, PERROS Y ALAMBRADAS =================
for j, q in enumerate((T.T_FOC - .06, T.T_FOC + .16, T.T_FOC + .38)):
    w = Q(q); p = (-.5, 0, .5)[j]; A(cap(hierro((190, 235, 160)[j], .8, .16), bar(120, 45, .3, .09), rui(.04, 2000, 10000, .0004, .01) * .7), w, (.40, .36, .46)[j], p, .45, n='¡CLONC!, foco %d' % (j + 1)); x = tt(1.3 - .2 * j); A((np.sin(2 * pi * 100 * x) + .6 * np.sin(2 * pi * 200 * x) + .4 * np.sin(2 * pi * 300 * x) + .25 * nor(banda(rng.standard_normal(len(x)), 3000, 7000))) * np.exp(-x * 2.6), w + .03, .05, p, 0)
for j, q in enumerate((T.T_PER - .10, T.T_PER + .14)): w = Q(q); A(np.sin(2 * pi * np.cumsum(np.linspace(1500 - 250 * j, 620, len(tt(.25)))) / SR) * tt(.25) / .25, w - .25, .055, .3 - .5 * j, .1); A(cap(bar(120 - 15 * j, 44, .28, .09), rui(.16, 200, 1500, .003, .05) * .8), w, .34 + .04 * j, .3 - .5 * j, .15, n='cae un perro dormido'); A(ronca(.62, 40 + 9 * j), w + .30 + .1 * j, .05, .3 - .5 * j, .1, n='ronca el perro')
w = Q(T.T_ALA + .14); A(cap(nor(sum(mod(R(500, 2400), (1, 1.41, 2.13), .7, R(.08, .2)) * R(.3, 1) for _ in range(9))), rui(.2, 1500, 9000, .001, .05) * .6, bar(130, 50, .22, .07) * .8), w, .38, .15, .3, n='sube la alambrada'); A(boing(900, 640, .55, 31), w + .02, .045, .3, .3); A(twang(196, .7, 21), w + .05, .06, -.3, .3)
w = Q(T.T_DA + .06); A(soga(.16, 30, 60, 300), w - .15, .08); A(arranca(), w, .40, -.15, .15, n='saca el poste detrás del guardia'); terrones(w, 6, .08, .2, .5, -.1)
w = Q(T.T_TO8); A(clava(134), w, .56, .1, .3, n='¡TOC!, lo clava un metro más allá'); terrones(w, 7, .08, .25, .6, .1)
for q, f, g, nm in ((T.T_TO8 + .34, 182, .28, 'la raya le sigue'), (T.T_M2 + .27, 206, .42, 'mañana 2: otro metro'), (T.T_M3 + .14, 232, .50, 'mañana 3: otro metro')):
    w = Q(q); [A(toc(f * m_, .8), w + e, g * h_, p, .25, n=nm if e == 0 else None) for e, h_, m_, p in ((0, 1, 1, 0), (.022, .5, .85, -.4), (.048, .4, 1.2, .45))]
A(boing(300, 560, .25, 22), T.T_TO8 + .62, .08, .2, .1, n='el guardia se gira: susto'); dias(T.T_V9, .84, 5, .24, 150, 13)
# ================= 8 · EL MEJOR GUARDIA =================
w = Q(T.T_SIE); A(cap(bar(150, 40, .42, .12), mod(148, MADERA, .35, .08), tarde(mod(171, MADERA, .3, .07), .028), rui(.12, 250, 2400, .001, .04) * .7), w, .58, 0, .25, n='planta la silla encima de la cuerda'); A(twang(87, .7, 7), w + .02, .16, 0, .2); terrones(w, 5, .07, .2, .5)
w = Q(T.T_ENC + .24); A(cap(crac(4, .09, 380), bar(100, 36, .38, .12), rui(.22, 200, 1400, .004, .07) * .5), w, .46, 0, .15, n='se sienta'); A(llaves(3, .10), w + .03, .05, .1, .1, n='la medalla'); A(tela(.22), T.T_ENC + .44, .09, 0, .05, n='cruza los brazos')
A(ronca(.72, 27), T.T_NOC + .56, .15, 0, .12, n='el mejor guardia se duerme')
w = Q(T.T_TUG); A(cap(tarde(rui(.18, 500, 5200, .05, .05), 0)), w - .07, .22, -.2, .1); A(cap(zas(.12, 500, 3800) * .7, tarde(chas(), .115), tarde(twang(120, .5, 12) * .8, .11)), w - .02, .36, -.1, .3, n='tira de la cuerda como de un mantel'); A(cap(mod(165, MADERA, .22, .05), tarde(mod(196, MADERA, .2, .05), .032), bar(120, 50, .2, .06)), Q(T.T_TUG + .26), .30, 0, .12, n='la silla cae en el mismo sitio')
w = Q(T.T_TO9); A(clava(146), w, .50, .4, .3, n='clava el poste al otro lado'); terrones(w, 5, .07, .25, .5, .4)
A(gallo(1.12), T.T_AMA + .02, .11, .5, .8, VALLE, n='gallo'); A(tela(.3), T.T_AMA + .10, .07); A(crac(2, .07, 500), T.T_AMA + .22, .06)
w = Q(T.T_EXT + .28); A(boca(curva([210, 170, 260], .26), U_, .26, .01, .1), w, .12, 0, .12, n='mira el poste: «¿eh?» (trompa)'); A(crac(3, .12, 430), Q(T.T_SIL - .06), .13, 0, .1, n='mira la silla: cruje')
# ================= 9 · DETENIDO =================
w = Q(T.T_DET); A(cap(rui(.07, 400, 2600, .001, .02), bar(140, 60, .14, .05)), w - .01, .22, -.2, .1); A(esposas(), w, .40, -.15, .18, n='esposas: crrric-clac')
k = 0
while T.T_ARR + .62 * k < T.T_V10 + .25:      # se lo lleva a tirones, con silla y todo
    a = T.T_ARR + .62 * k; d = .36; x = tt(d); g = (1, .82, .5, .3)[min(k, 3)]; A(nor(banda(rng.standard_normal(len(x)), 260 + 60 * k, 2100 + 300 * k)) * np.sin(pi * x / d) ** .6 * (.6 + .4 * np.sin(2 * pi * np.cumsum(17 + 7 * np.sin(x * 23)) / SR)), a, .22 * g, -.25 - .15 * k, .1, n='tirón %d: arrastra la silla' % (k + 1)); A(cap(mod(150 + 22 * k, MADERA, .2, .05), bar(110, 48, .18, .06)), Q(a + .40), .26 * g, -.25 - .15 * k, .12); A(soga(.3, 18, 30, 620 + 90 * k), a + .02, .06 * g); A(llaves(3, .1), a + .05, .06 * g, -.3)
    if k < 2: A(boca(curva([(330, 300)[k], 390, 270, 240], .42), A_, .42, .05, .08), a + .10, .065 * g, -.2, .15, n='puchero del guardia (sordina)')
    k += 1
# ================= 10 · ¿PARA QUÉ? — casi silencio =================
A(tela(.18), T.T_PQ - .16, .030, 0, 0, n='se gira (apenas)'); A(cap(mod(1568, (1, 3.9), .5, .10)), Q(T.T_PQ + .72), .022, 0, .4, n='guiño: una nota de celesta')
# ================= 11 · LOS DÍAS PASAN Y LA RAYA SE TRAGA LA CÁRCEL (momento especial 2) =================
dias(T.T_LAP + .06, T.T_TR0 - T.T_LAP - .06, 5, .15, 140, 22, cre=1.7, nombre='noche a noche, la raya se acerca')
def tr(q):      # cuándo vale q la boca
    a, b = T.T_TR0, T.T_TR1
    for _ in range(40): c = (a + b) / 2; a, b = (c, b) if T.TRAGA(c) < q else (a, c)
    return b
t0, tC, tM, tS, tP = T.T_TR0, tr(.54), Q(tr(.895)), Q(tr(.945)), Q(tr(.975)); L_ = tM - t0
for k in range(1, 17):      # los postes llegan andando hasta el muro
    xo = k * .75; q = next((i / 200 for i in range(200) if 12.3 * ss(0, .26, i / 200) >= xo), None)
    if q: A(toc(R(130, 240), .7), tr(q), .10 * R(.6, 1.1), (-.5, .5)[k % 2] * R(.4, 1), .3)
A(retumbo(L_, 25, 120, 1.1), t0, .50, 0, .1, n='tiembla la tierra'); A(cap(soga(L_ * .80, 7, 70, 210, 640)), t0 + .10, .30, -.2, .25, n='la cuerda se tensa'); A(soga(L_ * .75, 5, 40, 120, 330), t0 + .22, .24, .3, .25); y = fibra(L_, 55, 262); A(y * (tt(L_)[:len(y)] / L_) ** 1.2, t0, .20, .1, .2, n='la cuerda sube de tono'); A(fibra(L_ * .7, 82, 415) * (tt(L_ * .7) / (L_ * .7)) ** 2, t0 + L_ * .3, .11, -.4, .2)
for j in range(7): q = tr(.13 + .14 * (j + .5) / 7); A(cap(arranca(), mod(210 - 14 * j, MADERA, .3, .07) * .7), q, (.17, .21, .19, .24, .22, .27, .30)[j], -.6 + .2 * j, .3, n='asoma un diente de abajo' if j in (0, 6) else None)
d = tM - tC; x = tt(L_ * .55); A(nor(banda(rng.standard_normal(len(x)), 180, 1500)) * np.sin(pi * np.clip(x / (L_ * .55), 0, 1)) ** 2, t0 + L_ * .18, .15, 0, .2, n='la boca se abre y coge aire'); A(cap(crac(6, .5, 120), mod(70, MADERA, .7, .22) * .6), tr(.36), .30, .1, .4, n='crujido: los muros ceden'); A(crac(8, .42, 170), tC + .02, .26, -.2, .4, n='segundo crujido')
A(np.sin(2 * pi * np.cumsum(np.linspace(900, 190, len(tt(d)))) / SR) * (tt(d) / d) ** 2, tC, .09, 0, .3); x = tt(d); A(banda(rng.standard_normal(len(x)), 250, 3200) * (x / d) ** 3, tC, .26, 0, .1, n='la mandíbula cae')
CORTE_ = (tM - .070, tM)      # 70 ms de nada justo antes del mordisco: así pega más
A(cap(bum(2.6, 105, 23, .75) * 1.2, clava(82) * .9), tM, 1.25, 0, .55, n='¡ÑAM!, el mordisco')
A(cap(crac(16, .20, 190), tarde(crac(10, .16, 420) * .7, .05)), tM, .78, 0, .35, n='crujen las piedras'); A(cap(toc(105, .4, 1), tarde(toc(148, .3, 1), .017), tarde(toc(92, .4, 1), .036)), tM, .70, -.1, .4, n='los dientes chocan'); A(nor(sum(hierro(R(150, 520), .9, R(.1, .25)) for _ in range(5))), tM + .02, .24, .2, .4, n='tiemblan los barrotes')
A(boing(120, 330, max(.12, tP - tS + .06), 11), tM + .07, .22, 0, .1, n='la cárcel rebota'); A(cap(bum(1.5, 78, 26, .40), crac(9, .22, 230) * .8, mod(96, MADERA, .4, .1) * .5), tP, .82, .05, .45, n='la cárcel cae de nuevo: segundo golpe'); A(hierro(262, 2.2, .75), tP + .03, .13, -.3, .8, VALLE, n='la campana de la torre'); A(hierro(247, 1.6, .5), tP + .47, .05, -.3, .8, VALLE)
for k in range(24): q = tP + .04 + 1.0 * R(0, 1) ** 1.6; A(cap(rui(.04, 500, 4500, .0005, .012), bar(R(180, 420), 90, .06, .02)), q, .13 * R(.2, 1) * (1 - .6 * (q - tP)), R(-.8, .8), .25)
A(cap(rui(1.5, 250, 2600, .03, .5)), tM + .04, .16, 0, .2, n='la polvareda'); w = Q(T.T_TR1) + .10; A(cap(boca(curva([150, 190, 95, 62], .30), U_, .30, .02, .1), tarde(glub(130), .16), tarde(glub(95), .25) * .8), w, .30, 0, .3, n='¡glup!, se la ha tragado')
# ---- la celda ----
for q in (T.T_CEL - .05, T.T_OJO + .30, T.T_V14 - .05): A(gota(R(950, 1300)), q, .05, .5, .9, SALA, n='gotera')
A(ronca(.60, 34), T.T_CEL - .28, .07, 0, .2, n='ronca el preso'); w = T.T_CEL + .26; A(cap(tela(.22), tarde(crac(2, .05, 620), .05)), w, .10, 0, .15, n='la cuerda le toca el pie')
a, d = T.T_OJO - .06, T.T_V14 + 1.0 - T.T_OJO + .06; x = tt(d); vr = np.abs(np.gradient(np.array([(T._raya(a + q)['raya'] if T._raya(a + q)['raya'] < 306 else 305.95) for q in np.linspace(0, d, 90)]))); A(nor(banda(rng.standard_normal(len(x)), 500, 3600)) * np.interp(x, np.linspace(0, d, 90), .12 + .88 * np.minimum(1, vr / (np.percentile(vr, 85) + 1e-9))), a, .10, .3, .25, n='la cuerda se desliza por el suelo de la celda'); A(soga(d * .8, 6, 16, 360), a + .1, .05, .2, .2)
w = Q(T.T_OTR + .12); A(cap(paso('piedra'), bar(140, 48, .24, .08), crac(3, .06, 420) * .4), w, .30, 0, .3, n='salta de la litera'); A(boing(260, 470, .22, 20), T.T_OTR - .10, .06)
A(cap(clic(1700), mod(820, MADERA, .1, .02)), T.T_V14 + .62, .06, .2, .2); w = Q(T.T_GAL); A(cap(clic(1200), mod(300, MADERA, .15, .04)), w, .20, .3, .25, n='el cartel se descuelga'); A(cap(crac(2, .03, 900), tarde(crac(2, .03, 780), .20)), w + .08, .05, .3, .2); [A(coc(f), w + q, .10, .3, .2, n='cacareo de la gallina' if q < .1 else None) for q, f in ((.06, 540), (.17, 500), (.31, 760))]
A(cerrojo(), T.T_NEG + .08, .26, 0, .4, n='cerrojo de la celda')
# ================= 12 · LA PUERTA GRANDE =================
w = Q(T.T_SW2 + .04); A(cap(hierro(140, .7, .16), bar(120, 44, .3, .1)), w, .34, 0, .45, n='se descorre la tranca'); d = .62; x = tt(d); f = curva([240, 310, 270, 420, 330], d) * (1 + .03 * banda(rng.standard_normal(len(x)), 20, 45)); A(nor(sum(np.sin(2 * pi * h * np.cumsum(f) / SR) / h for h in (1, 2, 3, 5))) * np.sin(pi * x / d) ** .5 * (.55 + .45 * (np.sin(2 * pi * np.cumsum(curva([24, 41, 30, 52], d)) / SR) > -.2)), T.T_ABR - .02, .10, .1, .4, n='chirrían los goznes'); A(cap(bum(.9, 100, 33, .25), mod(88, MADERA, .5, .13), hierro(200, .5, .1) * .4), Q(T.T_ABR + .50), .50, .1, .45, n='el portón hace tope')
q = math.ceil((T.T_ABR - .1) * 8.5 / pi) * pi / 8.5; k = 0
while q < T.T_CIN + .05: A(rui((.20, .27, .23)[k % 3], (900, 1300)[k % 2], (4800, 6800)[k % 2], .06, .07), q - .05, .055 * R(.75, 1.15), .35, .1, n='le barren el paso' if k == 0 else None); q += pi / 8.5; k += 1
A(tela(.18), T.T_ABR + .28, .06, .1, .1, n='el alcaide se quita el sombrero'); A(cap(tela(.3), tarde(llaves(7, .28) * .6, .05)), T.T_PDN + .02, .10, .15, .15, n='reverencia: el llavero'); A(boca(curva([330, 290, 340, 230], .5), A_, .5, .07, .1), T.T_PDN + .68, .05, .15, .15, n='sollozo del alcaide (sordina)')
en = T.T_CIN + .42; A(cap(llaves(3, .06), rui(.10, 600, 3000, .01, .03) * .6), Q(en), .17, 0, .15, n='coge el cinturón: la hebilla'); w = Q(en + .24); A(fiu(.62, 380, 1500), w, .11, 0, .2, n='lo lanza al aire'); [A(cap(rui(.06, 900, 5000, .015, .015), mod(3300, HIERRO, .08, .02) * .3), w + q, .07 * (1 - .8 * q), .1, .2) for q in (.10, .235, .36, .495)]
# ================= 13 · SU HERMANO =================
A(tela(.15), T.T_V13H + .50, .04, -.3); A(tela(.2), T.T_V13H + 1.05, .05, .2); w = Q(T.T_ABH); A(cap(rui(.26, 180, 1700, .004, .08), bar(125, 46, .32, .10) * 1.1, tarde(tela(.25), .03)), w, .46, 0, .2, n='el abrazo'); A(mod(175, MADERA, .3, .08), w + .05, .08, -.4, .15)
for k, q in enumerate((.52, .87, 1.22, 1.57)):
    if w + q < T.T_SU2 - .12: A(cap(rui(.08, 250, 1700, .002, .025), bar(R(130, 175), 62, .12, .04)), Q(T.T_ABH + q), (.19, .13, .16, .10)[k] * R(.9, 1.1), .1, .1, n='palmadas en la espalda' if k == 0 else None)
for q, f, d in ((.30, 392, .55), (1.05, 440, .62)): A(boca(curva([f, f * 1.12, f * .94, f * .84], d) * (1 + .02 * np.sin(2 * pi * 6 * tt(d))), U_, d, .08, .1), T.T_ABH + q, .045, .15, .2, n='lagrimita (violín con sordina)' if q < .5 else None)
# ================= 14 · SACÓ LA CÁRCEL DEL PAÍS =================
A(hierro(262, 2.4, .8), T.T_SU2 + .30, .07, .3, .9, VALLE, n='la campana, a lo lejos'); p = V.tw(14, 'del')
for k_ in (0, .6):
    for j in range(1, 6):
        q = p + (j * pi - k_) / 8
        if q < T.T_V15 + .1: A(cap(paso('hierba'), bar(150, 70, .10, .03)), Q(q), .055 * R(.6, 1.1), -.2 + .5 * k_, .3, n='saltan de alegría' if j == 1 else None)
# ================= 15 · NI UN PLATO =================
so = T.T_SW3 - .2; q = so + .1; k = 0
while q < T.T_PLT - .1: f = R(900, 1500); d = R(.09, .15); A(cap(np.sin(2 * pi * np.cumsum(np.linspace(f, f * R(1.15, 1.4), len(tt(d)))) / SR) * env(d, .02, .04) * .5, rui(d, 1500, 7000, .02, .04)), q, .045 * R(.4, 1.1), .3, .1, n='friega: el estropajo' if k == 0 else None); q += pi / 15 * rng.choice([1, 2, 2, 3]); k += 1
w = Q(T.T_SW3 + .60); A(cap(boing(150, 95, .5, 9), bar(110, 42, .32, .10), rui(.25, 200, 1500, .004, .07) * .7), w, .36, -.35, .15, n='el hermano se tira al sofá'); A(twang(140, .5, 15), w + .06, .06, -.3)
def jiji(w, n, f, g, p=-.35):
    for k in range(n): A(boca(curva([f * 1.1, f * .92], .10), A_, .10, .008, .15), w + .155 * k + R(-.012, .012), g * R(.7, 1.1) * .93 ** k, p, .1)
jiji(T.T_SW3 + .70, 4, 235, .07); EV.append((round(T.T_SW3 + .7, 3), 'se ríe el hermano (clarinete)', .07)); A(boca(curva([170, 150, 120], .3), U_, .3, .03, .15), V.tw(15, 'fregado'), .07, .3, .1, n='gruñido del hombre')
d = T.T_PLO - T.T_PLT; x = tt(d); A(np.sin(2 * pi * np.cumsum(np.linspace(900, 1500, len(x)) * (1 + .06 * np.sin(2 * pi * 11 * x))) / SR) * np.sin(pi * x / d) * .5 + nor(banda(rng.standard_normal(len(x)), 1500, 6000)) * np.sin(pi * x / d) * .3 * (.6 + .4 * np.sin(2 * pi * 11 * x)), T.T_PLT, .09, 0, .1, n='otro plato, por el aire')
w = Q(T.T_PLO); A(cap(loza(1250, .5), tarde(loza(1650, .4), .03), bar(200, 90, .10, .03) * .7), w, .44, .35, .25, n='¡clac!, a la torre')
for k in range(15): q = w + .10 + .95 * (k / 15) + R(0, .05); A(loza(R(1300, 3100), .16), q, .13 * R(.3, 1) * (1 - .75 * k / 15), .35 + R(-.1, .1), .2, n='la torre tiembla' if k == 0 else None)
jiji(T.T_PLO + .20, 3, 260, .055); x = tt(.55); A(nor(banda(rng.standard_normal(len(x)), 2500, 9000)) * (x / .55) ** 1.5 * .7 + np.sin(2 * pi * np.cumsum(np.linspace(1300, 2350, len(x))) / SR) * (x / .55) ** 2 * .4, T.T_PLO + .22, .045, .3, .1, n='al hombre le hierve la cabeza')
# ================= 16 · HACIA EL OTRO LADO =================
for q in (-.27, -.15, -.06): A(cap(clic(R(2300, 3000)), rui(.05, 2500, 9000, .001, .015)), T.T_LUZ + q, .07, .1, .15, n='la bombilla parpadea' if q < -.2 else None)
w = Q(T.T_LUZ); A(cap(clic(700), bar(120, 40, .45, .14), hierro(180, .5, .1) * .3), w, .40, 0, .3, n='se apaga la luz: media cara a oscuras'); w = Q(T.T_DEC); A(cap(mod(1180, (1, 1.5, 2.02, 2.76, 4.1), 1.1, .30, .8), rui(.25, 4000, 13000, .05, .06) * .3), w, .10, 0, .4, n='los ojos: lo ha decidido'); A(bar(64, 34, .8, .3), w, .34, 0, .1)
A(cap(paso('hierba'), mod(205, MADERA, .2, .05), rui(.06, 400, 2500, .001, .02) * .5), Q(T.T_AGA), .24, 0, .12, n='agarra el poste'); A(ronca(.8, 30), T.T_V18 + .62, .05, .35, .1, n='el guardia sigue roncando')
for q, f, g in ((T.T_TI1, 104, .40), (T.T_TI2, 122, .52)): w = Q(q); A(cap(bar(140, 48, .28, .09), rui(.26, 180, 2400, .003, .09) * .8, mod(f, MADERA, .3, .09) * .6), w, g, 0, .15, n='tirón al poste'); A(soga(.36, 34, 12, 300 + f), w + .02, g * .35, .1, .1); A(twang(f * .8, .4, 10), w + .02, g * .28, .1, .1); terrones(w, 5, .08, .2, .45)
w = Q(T.T_POP); A(cap(arranca(), soga(.2, 50, 80, 420) * .4), w, .52, 0, .15, n='se arranca… y enlaza con el fotograma 0'); A(retumbo(TOT - w, 40, 160, 1), w, .20, 0, 0)
# ================= AMBIENTE: noche = grillos, día = pájaros, dentro = habitación =================
nf = V.NF + 1; tf = np.arange(nf) / 30; noc = np.array([V.noche(min(t, TOT - .001)) for t in tf]); den = np.array([1. if dentro(t) else 0. for t in tf]); alt = np.array([min(1, max(.35, 4 / max(4, V.cam_t(min(t, TOT - .001))[1]))) for t in tf]); den = uniform_filter1d(den, 9); X = np.arange(NB) / SR; sua = lambda v: np.interp(X, tf, uniform_filter1d(np.asarray(v, float), 7))
def suma(x, lv, desf=211): AMB[:, 0] += x * lv; AMB[:, 1] += np.roll(x, desf) * lv
g = np.zeros(NB); q = .05
while q < TOT:      # grillos: cada uno a su aire
    f = rng.choice([4150, 4420, 4780, 5050]) * R(.99, 1.01); n_ = rng.integers(2, 5)
    for k in range(n_): y = np.sin(2 * pi * f * tt(.030)) * np.sin(pi * tt(.030) / .030); i = int((q + .042 * k) * SR); y = y[:NB - i]; g[i:i + len(y)] += y * R(.5, 1)
    q += R(.10, .42)
suma(g, sua(noc * (1 - den) * alt) * .016, 900); vi = nor(banda(rng.standard_normal(NB), 180, 900)); suma(vi, sua((1 - den) * (.6 + .4 * np.sin(tf * .9))) * .013, 3000); suma(nor(banda(rng.standard_normal(NB), 70, 420)), sua(den) * .013, 1500)
q = 0
while q < TOT:
    i = min(nf - 1, int(q * 30))
    if noc[i] < .35 and den[i] < .3:
        f = R(2600, 4300); p = R(-.8, .8)
        for k in range(rng.integers(2, 5)): y = np.sin(2 * pi * np.cumsum(np.linspace(f, f * R(1.1, 1.4), len(tt(.06)))) / SR) * np.sin(pi * tt(.06) / .06); pon(AMB, y, q + .085 * k + R(0, .02), .017 * alt[i] * R(.5, 1), p); f *= R(.92, 1.1)
    q += R(.22, .8)
# ================= MÚSICA: la travesura (pizzicato, clarinete, marimba y celesta), con un arreglo por sitio =================
B = .5; NT = lambda s, b=196.: b * 2 ** (s / 12); _PK = {}
def pizz(f, d=.42):
    k = (round(f, 1), d)
    if k not in _PK:
        p = max(2, int(SR / f)); n = int(d * SR); buf = np.random.default_rng(int(f * 10)).uniform(-1, 1, p); buf = np.convolve(buf, [.25, .5, .25], 'same'); o = np.zeros(n + p); o[:p] = buf; dm = .994
        for i in range(p, n, p): prev = o[i - p:i]; o[i:i + p] = dm * .5 * (prev + np.roll(prev, 1))
        _PK[k] = nor(o[:n]) * np.clip((d - tt(d)[:n]) / .05, 0, 1) * np.minimum(1, tt(d)[:n] / .002)
    return _PK[k]
def bajo(f, d=.36): x = tt(d); return (np.sin(2 * pi * f * x) + .55 * np.sin(4 * pi * f * x) + .25 * np.sin(6 * pi * f * x)) * np.exp(-x * 8) * np.minimum(1, x / .005)
def marimba(f, d=.4): x = tt(d); return (np.sin(2 * pi * f * x) * np.exp(-x * 9) + .30 * np.sin(2 * pi * 3.98 * f * x) * np.exp(-x * 26)) * np.minimum(1, x / .001)
def celesta(f, d=1.0): x = tt(d); return (np.sin(2 * pi * f * x) + .28 * np.sin(4 * pi * f * x) + .14 * np.sin(2 * pi * 5.4 * f * x) * np.exp(-x * 18)) * np.exp(-x * 4.5) * np.minimum(1, x / .001)
def clar(f, d): x = tt(d); p = 2 * pi * np.cumsum(f * (1 + .004 * np.sin(2 * pi * 5.2 * x) * np.clip(x / .2, 0, 1))) / SR; return sum(np.sin(h * p) / h ** 1.25 for h in (1, 3, 5, 7)) * np.minimum(1, x / .018) * np.clip((d - x) / .04, 0, 1)
def arco(f, d, a=.10): x = tt(d); p = 2 * pi * np.cumsum(f * (1 + .005 * np.sin(2 * pi * 5.6 * x) * np.clip(x / .3, 0, 1))) / SR; return sum(np.sin(h * p + h * h) / h ** 1.4 for h in range(1, 8)) * np.clip(x / a, 0, 1) * np.clip((d - x) / min(.12, d / 3), 0, 1)
def bronce(f, d): x = tt(d); p = 2 * pi * f * x; return sum(np.sin(h * p) / h ** .9 * np.minimum(1, x / (.012 + .008 * h)) for h in range(1, 9)) * np.clip((d - x) / .06, 0, 1)
def piano(f, d=1.6): x = tt(d); return sum(a * np.sin(2 * pi * f * h * (1 + .0003 * h * h) * x) * np.exp(-x * (1.9 + .9 * h)) for h, a in ((1, 1), (2, .5), (3, .25), (4, .12))) * np.minimum(1, x / .002)
def timbal(f=98, d=.6): x = tt(d); return (np.sin(2 * pi * f * x) + .5 * np.sin(2 * pi * f * 1.5 * x) * np.exp(-x * 5) + .3 * np.sin(2 * pi * f * 2 * x) * np.exp(-x * 8)) * np.exp(-x * 5) * np.minimum(1, x / .002)
MEN = dict(w=[[0, 3, 5, 6], [7, 6, 5, 3], [-4, -2, 0, 3], [2, 5, 7, 2]], r=[(0, 3, 7), (0, 3, 7), (-4, 0, 3), (2, 5, 8)], m=[7, None, 10, 7, 6, None, 5, 3, 2, None, 3, 5, 7, None, None, None, 8, None, 7, 5, 3, None, 5, 3, 2, None, -1, 2, 5, None, 3, 2])
MAY = dict(w=[[0, 4, 7, 9], [7, 5, 4, 2], [5, 9, 12, 9], [7, 5, 4, 2]], r=[(0, 4, 7), (0, 4, 7), (5, 9, 12), (7, 11, 14)], m=[7, None, 12, 11, 9, None, 7, 4, 5, None, 4, 2, 4, None, None, None, 9, None, 12, 9, 7, None, 5, 4, 2, None, 4, 5, 7, None, 11, None])
def musica(a, b, est, g=1., may=False, tr_=0, ori=None, bar0=0, n=None):      # ori = de dónde cuelga el compás (para enlazar el final con el principio)
    if b - a < .15: return
    M = MAY if may else MEN; O = np.zeros((NB, 2)); ori = a if ori is None else ori; br = math.floor((a - ori) / (4 * B) + 1e-6)
    def P(x, w, v, p=0):
        if a - .01 <= w < b - .04: pon(O, x, w, v, p)
    while ori + br * 4 * B < b:
        t_ = ori + br * 4 * B; k4 = (br + bar0) % 4; ch = M['r'][k4]; m1 = M['m'][k4 * 8:k4 * 8 + 8]
        for k in range(4):
            w = t_ + k * B; sw = w + B * .62
            if est in ('noche', 'dia', 'grande'): P(bajo(NT(M['w'][k4][k] - 12 + tr_, 98)), w, .26); P(pizz(NT(M['w'][k4][k] - 12 + tr_)), w, .16, -.15); P(rui(.03, 4500, 12000, .0005, .010), sw, .030, .35); P(rui(.03, 5000, 12000, .0005, .007), w, .015, -.35)
            if est in ('noche', 'dia', 'grande') and k in (1, 3): [P(pizz(NT(c + 12 + tr_), .3), w + .010 * j, .085, .3) for j, c in enumerate(ch)]
            if est == 'dia': [P(pizz(NT(c + 12 + tr_), .22), sw, .055, .35) for c in ch[1:]]
            if est == 'puntillas' and k in (0, 2): P(pizz(NT(M['w'][k4][k] + tr_ - 12)), w, .22, -.2)
            if est == 'puntillas' and k in (1, 3): P(pizz(NT(ch[1] + 12 + tr_), .2), sw, .09, .3)
            if est == 'nana' and k % 2 == 0: P(celesta(NT((ch[0], None, ch[1], None)[k] + 12 + tr_), 1.6), w, .16, -.2); P(celesta(NT(ch[2] + 24 + tr_), 1.4), w + B, .12, .25)
            if est == 'pompa': P(timbal(NT(ch[0] - 12 + tr_, 98) * (1 if k % 2 == 0 else .75)), w, .26 if k % 2 == 0 else .15); [P(bronce(NT(c + tr_), .17), w + (0 if k != 3 else 0), .035, .25) for c in ch if k in (0, 2)]; [P(bronce(NT(c + 12 + tr_), .09), sw, .022, -.25) for c in ch if k in (1, 3)]
            if est == 'tierna': [P(piano(NT(c + 12 * o + tr_)), w + .25 * j, .10, -.15 + .1 * j) for j, (c, o) in enumerate(((ch[k % 3], 1), (ch[(k + 1) % 3], 2)))]
            if est == 'casa': P(bajo(NT(ch[0] - 12 + tr_, 98)), w, .18 if k in (0, 2) else 0); [P(marimba(NT(c + 12 + tr_), .3), sw if k in (1, 3) else w, .08, .3) for c in ch[1:]] if k != 2 else None
        if est == 'tierna': [P(arco(NT(c + tr_), min(4 * B, b - t_), .35), t_, .040, p) for c, p in zip(ch, (-.4, 0, .4))]
        if est == 'grande': [P(arco(NT(c + 12 + tr_), min(4 * B, b - t_), .12), t_, .030, p) for c, p in zip(ch, (-.4, 0, .4))]
        if est != 'puntillas' or k4 % 2 == 0:
            for k, nt in enumerate(m1):
                if nt is None: continue
                w = t_ + k * B / 2 + (B * .12 if k % 2 else 0); f = NT(nt + tr_ + 12)
                if est == 'noche': P(clar(f, B * .42), w, .050, .12); P(celesta(f * 2, .7), w, .035, .25)
                elif est == 'dia': P(marimba(f * 2), w, .13, .15); P(celesta(f * 2, .7), w, .045, -.2)
                elif est == 'grande': P(arco(f * 2, B * .5, .03), w, .045, .1); P(marimba(f * 2), w, .09, -.15); P(celesta(f * 4, .7), w, .03, .25)
                elif est == 'puntillas' and k % 2 == 0: P(pizz(f * 2, .25), w, .10, .1)
                elif est == 'pompa' and k % 2 == 0: P(bronce(f, B * .7), w, .050, 0)
                elif est == 'tierna' and k % 2 == 0: P(arco(f * 2, B * .95, .08), w, .050, .1)
                elif est == 'casa' and k % 2 == 0: P(clar(f, B * .3), w, .045, -.15)
        br += 1
    i, j = int(a * SR), int(b * SR); k = int(.09 * SR); O[j:j + k] *= np.linspace(1, 0, k)[:len(O[j:j + k]), None]
    if b < TOT - .01: O[j + k:] = 0
    r = math.sqrt((O[i:j] ** 2).mean()) + 1e-9; MUS[:] += O * (g / r); EV.append((round(a, 2), f'MÚSICA «{est}»{" mayor" if may else ""} hasta {b:.2f}' + (f': {n}' if n else ''), g))
def nota(f, w, g, d=1.2, ins=celesta, p=0): pon(MUS, ins(f, d), w, g, p)
def acorde(w, L, d, g, ins=arco, a=.05): [pon(MUS, ins(NT(c), d) if ins is not arco else arco(NT(c), d, a), w, g, -.5 + i / max(1, len(L) - 1)) for i, c in enumerate(L)]
T_ = T.T_TOC
musica(0, T_ - .05, 'noche', 1.0, n='arranca con la imagen')
for k, c in enumerate((0, 3, 7, 10, 12, 15)): q = T_ + (FIN_OLA - T_) * k / 6; pon(MUS, arco(NT(c), FIN_OLA - q, .05) * (.3 + .7 * tt(FIN_OLA - q) / (FIN_OLA - q)), q, .035 + .006 * k, (-1) ** k * .4); pon(MUS, timbal(98 * 2 ** (c / 24)), q, .10 + .03 * k)
EV.append((round(T_, 2), 'MÚSICA la ola: cuerdas y timbales que suben hasta el ¡BUM!', 1)); acorde(FIN_OLA, (-24, -12, 0, 7, 12, 19), .42, .07, bronce)
musica(T.T_TAC + .02, T.T_DES - .02, 'puntillas', .8); musica(T.T_DES + .02, T.T_NAR - .03, 'dia', 1.0, True, n='amanece'); musica(T.T_NAR + .74, T.T_V3 - .02, 'puntillas', .85, True); musica(T.T_V3, T.T_SEL - .04, 'dia', 1.0, True, 5, n='la vaca'); musica(T.T_SEL + .46, T.T_PAR - .05, 'noche', 1.0, n='la raya entra en la casa')
musica(T.T_PAR + .50, T.T_BAR - .02, 'casa', .9); musica(T.T_BAR + .42, T.T_PIS - .10, 'puntillas', .85, False, 2, n='baila'); musica(T.T_PIS + .34, T.T_CUE + .42, 'puntillas', .9, False, 3); musica(T.T_V7 + .05, T.T_MIR - .02, 'casa', .95, False, -2, n='el general'); musica(T.T_MIR + .02, T.T_RIS - .22, 'nana', .75, False, -2); musica(T.T_RIS, T.T_QUE - .24, 'pompa', .85, True, -2, n='se parte de risa'); musica(T.T_QUE + .02, T.T_CAM - .02, 'puntillas', .75, False, -2)
for k, c in enumerate((0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24)): nota(NT(c + 12), T.T_MAP + .05 + .048 * k, .045 + .003 * k, .9, celesta, -.4 + .08 * k)
musica(T.T_SW + .02, T.T_DA - .05, 'noche', 1.0, n='focos, perros y alambradas'); musica(T.T_DA + .24, T.T_TO8 - .05, 'puntillas', .85); musica(T.T_TO8 + .36, T.T_SIE - .04, 'dia', 1.0, False, 0); musica(T.T_ENC + .50, T.T_TUG - .12, 'nana', .85, True, 0, n='nana: se duerme'); musica(T.T_AMA, T.T_EXT + .24, 'dia', .95, True, 2, n='amanece en el extranjero')
[pon(MUS, pizz(NT(c), .5), T.T_EXT + .30 + .16 * k, .13, .1) for k, c in enumerate((7, 6, 5))]; musica(T.T_SIL + .10, T.T_DET - .04, 'puntillas', .85); musica(T.T_DET + .50, T.T_V10 - .02, 'noche', 1.0, n='lo detienen')
# «Pero… ¿para qué?»: sin música
musica(T.T_LAP + .06, T.T_TR0 - .02, 'grande', .9, n='pasan los días'); d = tM - .08 - T.T_TR0
for c, p in ((-24, 0), (-12, -.3), (-11, .3), (-5, 0), (-6, .4)): x = tt(d); pon(MUS, arco(NT(c), d, .5) * (.25 + .75 * x / d) * (.75 + .25 * np.sin(2 * pi * np.cumsum(curva([6, 9, 13], d)) / SR)), T.T_TR0, .060, p)
EV.append((round(T.T_TR0, 2), 'MÚSICA cuerdas graves que aprietan hasta el mordisco', .8)); acorde(tM, (-24, -12, -11, -6, 0), .5, .07, bronce)
musica(T.T_V13 + .52, T.T_OJO + .30, 'nana', .75, False, 0, n='la celda'); musica(T.T_OJO + .34, T.T_OTR - .12, 'puntillas', .8); musica(T.T_OTR + .20, T.T_GAL - .03, 'casa', .9, True); musica(T.T_ABR + .52, T.T_CIN + .64, 'pompa', .85, True, 5, n='le piden perdón'); musica(T.T_CIN + .68, T.T_V13H + .05, 'grande', .9, True, 5)
A(boing(170, 260, .28, 9), T.T_DES + .12, .11, .2, .12, n='el guardia flaco salta de la silla'); A(cap(paso('hierba'), bar(140, 60, .12, .04)), T.T_DES + .46, .16, .2, .15, n='y cae detrás')
musica(T.T_V13H + .10, T.T_SU2 - .06, 'tierna', .95, True, 0, n='es su hermano'); musica(T.T_SU2 + .02, T.T_V15 + .02, 'grande', 1.05, True, 0, n='sacó la cárcel del país'); musica(T.T_V15 + .08, T.T_PLT - .02, 'casa', .95, True, 2, n='ni un plato'); [pon(MUS, pizz(NT(c + 12), .4), T.T_PLT + .05 + .13 * k, .10, .2) for k, c in enumerate((0, 4, 7, 11))]; musica(T.T_PLO + .30, T.T_LUZ - .32, 'puntillas', .8)
d = T.T_V18 - T.T_LUZ
for c, p in ((-24, 0), (-17, .3), (-12, -.3), (1, .2)): x = tt(d); pon(MUS, arco(NT(c), d, .06) * (.6 + .4 * np.sin(2 * pi * np.cumsum(9 + 2 * np.sin(5 * x)) / SR)), T.T_LUZ + .03, .040 if c < 0 else .012, p)
EV.append((round(T.T_LUZ, 2), 'MÚSICA temblor grave: lo decide', .8)); nb = math.ceil((TOT - T.T_V18) / (4 * B)); musica(T.T_V18 + .02, TOT, 'noche', 1.0, ori=TOT - nb * 4 * B, bar0=-nb % 4, n='vuelve el tema del principio, a compás con el fotograma 0')
# ================= SALAS =================
def eco(d, lo, hi, pre):
    n = int(d * SR); o = np.zeros((n, 2))
    for c in (0, 1): y = banda(rng.standard_normal(n), lo, hi) * np.exp(-tt(d)[:n] * 6.2 / d); y[:int(pre * SR)] = 0; o[:, c] = y / math.sqrt((y ** 2).sum())
    return o
def moja(bus, ir): return np.stack([fftconvolve(bus[:, c], ir[:, c])[:NB] for c in (0, 1)], 1)
FX += moja(SALA, eco(.42, 250, 6000, .006)) * 1.5 + moja(VALLE, eco(1.7, 160, 3600, .045)) * 1.6
# ================= MEZCLA =================
def calla(X_, a, b, f=.012, k=0.): i, j, n = int(a * SR), int(b * SR), int(f * SR); X_[i:j] *= k; X_[i - n:i] *= np.linspace(1, k, n)[:, None]
for X_ in (FX, MUS): calla(X_, *CORTE_)      # el vacío antes del mordisco
for X_, q in ((MUS, .10), (FX, .30)): calla(X_, T.T_V10 + .55, T.T_LAP + (.04 if X_ is MUS else .0), q, 0. if X_ is MUS else .55)      # «¿para qué?»
MUS *= .046; act = np.abs(FX).max(1); e = uniform_filter1d(maximum_filter1d(act, int(.03 * SR)), int(.04 * SR)); MUS *= (1 - .55 * np.clip((e - .10) / .45, 0, 1))[:, None]      # la música se aparta de los golpes
def vuelta(X_): o = X_[:N].copy(); c = X_[N:]; o[:len(c)] += c * np.linspace(1, 0, len(c))[:, None] ** 2; return o      # lo que sigue sonando al acabar entra por el principio: el bucle no se corta
FX, MUS, AMB = vuelta(FX), vuelta(MUS), AMB[:N]
VZ, VJ = os.path.join(H, '../audio/voz102.wav'), next((q for q in (os.path.join(H, 'voz102_subs.json'), os.path.join(H, 'voz102.json')) if os.path.exists(q)), os.path.join(H, 'voz102.json')); voz = None
if os.path.exists(VZ) != os.path.exists(VJ): sys.exit('FALTA una de las dos cosas de la voz: ../audio/voz102.wav y voz102.json salen juntas de voz102.py')
if os.path.exists(VZ) and not os.environ.get('SINVOZ'):
    with wave.open(VZ) as w_: s_, c_ = w_.getframerate(), w_.getnchannels(); voz = np.frombuffer(w_.readframes(w_.getnframes()), np.int16).reshape(-1, c_).mean(1) / 32768
    if s_ != SR: voz = resample_poly(voz, SR, s_)
    voz = np.pad(voz[:N], (0, max(0, N - len(voz)))); h = SR // 100; m = N // h; en_ = np.sqrt((voz[:m * h].reshape(m, h) ** 2).mean(1)); on = (en_ > en_.max() * .03).astype(float); on = maximum_filter1d(on, 21); hab = np.zeros(m); z = 0
    for k in range(m): z += (on[min(m - 1, k + 8)] - z) * (.24 if on[min(m - 1, k + 8)] > z else .05); hab[k] = z      # baja 80 ms antes de que hable y vuelve despacio
    HA = np.interp(np.arange(N), np.arange(m) * h, hab); rv = math.sqrt((voz[np.abs(voz) > .01] ** 2).mean()); voz = np.tanh(voz / rv * .20)
    MUS *= (1 - .45 * HA)[:, None]; FX *= (1 - .60 * HA)[:, None]; AMB *= (1 - .3 * HA)[:, None]      # música −5 dB, efectos −8 dB bajo la voz
MZ = FX * (.62 if voz is None else .55) + MUS * (1 if voz is None else .85) + AMB + (0 if voz is None else voz[:, None]); MZ = sosfilt(butter(2, 28, 'high', fs=SR, output='sos'), MZ, axis=0)
MZ = MZ - .38 * sosfilt(butter(1, 95, 'low', fs=SR, output='sos'), MZ, axis=0) + .55 * sosfilt(butter(1, 2200, 'high', fs=SR, output='sos'), MZ, axis=0)      # pensado para el altavoz del móvil: menos bombo y más chasquido (comparado con el 82)
def lufs(x):      # BS.1770 con puertas
    def bi(b, a, y): from scipy.signal import lfilter; return lfilter(b, a, y, axis=0)
    y = bi([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, .73248077421585], x); y = bi([1, -2, 1], [1, -1.99004745483398, .99007225036621], y); n, s = int(.4 * SR), int(.1 * SR); c = np.cumsum(np.vstack([np.zeros(2), y ** 2]), 0); z = ((c[n::s] - c[:-n:s][:len(c[n::s])]) / n).sum(1); l = -.691 + 10 * np.log10(z + 1e-12); z1 = z[l > -70]; u = -.691 + 10 * np.log10(z1.mean()) - 10; return -.691 + 10 * np.log10(z[(l > u) & (l > -70)].mean())
def limita(x, te=.78):      # limitador con vista por delante: ni satura ni se nota
    p = np.abs(resample_poly(x, 4, 1, axis=0)).max(1).reshape(-1, 4).max(1); g = np.minimum(1, te / (p + 1e-9)); n = int(.004 * SR); g = minimum_filter1d(g, 2 * n + 1); g = -uniform_filter1d(-g, 2 * n + 1); r = np.empty_like(g); z = 1.; k = 1 - math.exp(-1 / (.09 * SR)); gl = g.tolist(); o = []
    for v in gl: z = v if v < z else z + (v - z) * k; o.append(z)
    return x * np.array(o)[:, None], min(o)
OBJ = -15. if voz is not None else -16.; gan = 10 ** ((OBJ - lufs(MZ)) / 20)
blando = lambda x, k=.45, m=.95: np.where(np.abs(x) < k, x, np.sign(x) * (k + (m - k) * np.tanh((np.abs(x) - k) / (m - k))))      # los golpes se redondean un poco antes del limitador: más cuerpo y menos bombeo
for _ in range(4): Y, gr = limita(blando(MZ * gan)); gan *= 10 ** ((OBJ - lufs(Y)) / 20)
Y, gr = limita(blando(MZ * gan)); f = int(.004 * SR); Y[-f:] *= np.linspace(1, 0, f)[:, None]
with wave.open(OUT, 'wb') as w_: w_.setnchannels(2); w_.setsampwidth(2); w_.setframerate(SR); w_.writeframes((np.clip(Y, -1, 1) * 32767).astype(np.int16).tobytes())
json.dump(sorted(EV), open(os.path.splitext(OUT)[0] + '.json', 'w'), ensure_ascii=False, indent=0)
if os.environ.get('PISTAS'): np.savez_compressed(os.path.splitext(OUT)[0] + '_pistas.npz', fx=(FX * gan * .62).astype(np.float32), mus=(MUS * gan).astype(np.float32), amb=(AMB * gan).astype(np.float32))      # para medir
dB = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); print(f'{"CON" if voz is not None else "SIN"} VOZ · {N / SR:.2f} s · {lufs(Y):.1f} LUFS · pico {20 * math.log10(np.abs(Y).max()):.1f} dB · el limitador quita como mucho {-20 * math.log10(gr):.1f} dB · {npas} pasos · {len(EV)} sonidos')
print('dB por medio segundo:', ' '.join(f'{dB(Y[int(k * SR / 2):int((k + 1) * SR / 2)]):.0f}' for k in range(int(TOT * 2))))
if voz is not None: print('voz − fondo, por frase:', ' '.join(f'{l + 1}:{dB(voz[int(a * SR):int(b * SR)]) - dB(((MZ - voz[:, None]))[int(a * SR):int(b * SR)]):+.0f}' for l in range(len(V.LINES)) for a, b in [(V.T0[l], V.ult(l + 1))]))
if 'lista' in sys.argv: [print(f'{a:6.2f}  {n}') for a, n, g in sorted(EV) if not n.startswith('paso ')]
