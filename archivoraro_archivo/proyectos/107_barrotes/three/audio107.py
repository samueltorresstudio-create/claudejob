#!/usr/bin/env python3
"""audio107.py — sonido del 106 «La puerta pintada». python3 audio107.py SALIDA.wav [lista]
Todos los tiempos salen de video107.py/escenas107*.py: con voz107.json se recoloca solo. Los pasos, los motores y la brocha se leen de la propia animación.
Voz: si existen ../audio/voz107.wav y voz107.json, entra la voz del usuario; la música y los efectos bajan cuando habla. SINVOZ=1 la deja fuera; VOZ_WAV=otro.wav solo para pruebas de mezcla.
Sale SALIDA.wav (48 kHz, ya con su volumen final: al montar NO se le pasa loudnorm, que subiría el silencio del sellazo) y SALIDA.json (lista de sonidos). PISTAS=1 guarda además las pistas sueltas para medir.
Sin soplidos en los movimientos de cámara (queja del 82) y sin golpecitos regulares (queja del 85)."""
import json, math, os, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
from scipy.ndimage import maximum_filter1d, minimum_filter1d, uniform_filter1d
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import video107 as V
T = V; OUT = sys.argv[1]; SR = 48000; TOT = V.TOT; COLA = 3.0; N = int(round(TOT * SR)); NB = N + int(COLA * SR); pi = math.pi
rng = np.random.default_rng(106); R = rng.uniform; Q = lambda t: math.ceil(t * 30 - 1e-6) / 30      # Q = primer fotograma en el que se ve
FX, SALA, VALLE, MUS, AMB = [np.zeros((NB, 2)) for _ in range(5)]; EV = []
# ================= herramientas (las del 102) =================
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
def A(x, w, g, pan=0, rv=.16, bus=None, n=None):      # g = pico real; rv = cuánto va a la sala (dentro) o al valle (fuera); n = nombre para la lista
    if w >= TOT - .004 or len(x) < 2: return
    x = nor(x); pon(FX, x, w, g, pan)
    if rv: pon(bus if bus is not None else SALA if dentro(w) else VALLE, x, w, g * rv, pan * .5)
    if n: EV.append((round(w, 3), n, round(float(g), 2)))
def donde(t, P, k=.65):      # de qué lado de la pantalla viene
    try: q = V.pr(V.cam_t(t), P); return max(-k, min(k, (q[0] - 540) / 540 * k)) if q[2] > .1 else 0
    except Exception: return 0
def ponv(x, w, g, pan, rv=0, n=None):      # sonido largo que se mueve de lado: pan = lista de posiciones a lo largo de su duración
    x = nor(x) * g; i = int(round(w * SR)); x = x[:NB - i]; p = np.clip(np.interp(np.arange(len(x)), np.linspace(0, len(x), len(pan)), pan), -.9, .9)
    y = np.stack([x * np.sqrt((1 - p) / 2), x * np.sqrt((1 + p) / 2)], 1) * 1.414; FX[i:i + len(x)] += y
    if rv: (SALA if dentro(w) else VALLE)[i:i + len(x)] += y * rv
    if n: EV.append((round(w, 3), n, round(float(g), 2)))
def dentro(t): return t < T.T_V18      # la celda; después, la calle de su casa
muestras = lambda f, a, b, k=60: np.array([f(a + (b - a) * i / max(1, int((b - a) * k) - 1)) for i in range(max(2, int((b - a) * k)))])
# ================= golpes (cada uno sale distinto: tono y dureza al azar) =================
def zas(d=.22, f0=700, f1=5200): x = tt(d); y = rng.standard_normal(len(x)); lo = banda(y, f0, f0 * 2.4); hi = banda(y, f1 * .5, f1 * 1.6); u = x / d; return nor((lo * (1 - u) + hi * u) * u ** 2.2)      # latigazo: sube…
def chas(): return cap(rui(.05, 2200, 14000, .0003, .008), rui(.16, 700, 5000, .0005, .035) * .5, bar(900, 160, .06, .02) * .5)      # …y restalla
def fiu(d, f0, f1): x = tt(d); y = banda(rng.standard_normal(len(x)), min(f0, f1) * .7, max(f0, f1) * 1.7); return nor(nor(y) * .5 + np.sin(2 * pi * np.cumsum(np.linspace(f0, f1, len(x))) / SR) * .4) * np.sin(pi * np.clip(x / d, 0, 1)) ** .8      # una COSA que vuela (nunca la cámara)
def tela(d=.25, lo=300, hi=3200): x = rui(d, lo, hi, d * .25, d * .3); return cap(x, bar(150, 80, .12, .05) * .35)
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
def llaves(n=6, d=.35): return nor(sum((lambda y, i: np.pad(y, (i, int((d + .3) * SR) - i - len(y))))(mod(R(2600, 5200), HIERRO, .18, .035) * R(.3, 1), int(R(0, d) * SR)) for _ in range(n)))
def boca(f, vocal, d, a=.015, aire=.12):      # instrumento de viento con sordina que «habla» sin palabras: risas, sustos y pucheros
    x = tt(d); ph = 2 * pi * np.cumsum(f if np.ndim(f) else np.full(len(x), f)) / SR; ph = ph[:len(x)]; y = sum(np.sin(h * ph) / h ** .8 for h in range(1, 22)); o = sum(banda(y, c * .82, c * 1.2) * g for c, g in vocal); return nor(nor(o) + aire * nor(banda(rng.standard_normal(len(x)), 500, 3000))) * np.minimum(1, x / a) * np.clip((d - x) / (.45 * d), 0, 1)
O_, A_, U_ = ((430, 1), (820, .6), (2300, .1)), ((740, 1), (1180, .6), (2500, .18)), ((330, 1), (690, .4), (2200, .05))
def fuera_de_plano(P, t): q = V.pr(V.cam_t(t), P); return q[2] < .3 or not (-250 < q[0] < 1330 and -400 < q[1] < 2500)
def clava(f=128): return cap(bar(R(135, 160), 36, .60, .17) * 1.3, mod(f * R(.95, 1.05), MADERA, .5, .13), rui(.07, 1200, 7500, .0005, .016) * .8, rui(.42, 160, R(1500, 2300), .003, .13) * .6, tarde(mod(R(560, 680), HIERRO, .4, .09) * .12, .03))      # hincado a dos manos: tierra, palo y la anilla
def soga(d, g0=14, g1=60, f=430, f1=None):      # cuerda gorda que se tensa: tirones sueltos, nunca a compás
    x = np.zeros(len(tt(d))); q = 0; f1 = f1 or f * 1.8
    while q < d - .02:
        u = q / d; y = mod((f + (f1 - f) * u) * R(.8, 1.25), (1, 1.87, 2.9), .05, .011); i = int(q * SR); y = y[:len(x) - i]; x[i:i + len(y)] += y * R(.3, 1) * (.35 + .65 * u); q += rng.exponential(1 / (g0 + (g1 - g0) * u)) + .004
    return nor(x)
def fibra(d, f0, f1): x = tt(d); f = curva([f0, f0 * 1.05, (f0 + f1) / 2, f1], d) * (1 + .012 * np.sin(2 * pi * 6.3 * x)); p = 2 * pi * np.cumsum(f) / SR; return nor(sum(np.sin(h * p + h) / h ** 1.1 for h in range(1, 9))) * np.clip(x / (.25 * d), 0, 1)      # nota de cuerda que sube
def twang(f=98, d=.7, vib=9): x = tt(d); p = 2 * pi * np.cumsum(f * (1 + .10 * np.exp(-x * 7) * np.sin(2 * pi * vib * x))) / SR; return nor(sum(np.sin(h * p) / h ** 1.2 * np.exp(-x * (3 + 1.6 * h)) for h in range(1, 9))) * np.minimum(1, x / .002)      # la cuerda da un tirón y vibra
# ----- propios del 106 -----
def chof(d=.5, hondo=1.): return cap(rui(d, 160, 2100, .003, .085), bar(230, 58, .22, .07) * .9 * hondo, tarde(rui(d * .8, 900, 6500, .004, .10), .012) * .55, *[tarde(glub(R(150, 330)) * R(.15, .4), R(.05, d * .8)) for _ in range(4)])      # pintura espesa: pisotón, salpicadura y burbujas
def ruido_gotas(n, d, lo=700, hi=1700): x = np.zeros(len(tt(d + .1))); [(lambda y, i: x.__setitem__(slice(i, i + len(y)), x[i:i + len(y)] + y))(gota(R(lo, hi)) * R(.2, 1), int(R(0, 1) ** 1.4 * d * SR)) for _ in range(n)]; return nor(x)
def pega(): return cap(rui(.05, 500, 2600, .006, .015) * .5, tarde(bar(R(240, 330), R(620, 820), .05, .02, 2) * .7, .02))      # suela pegajosa que se despega
def papel(n=5, d=.3, lo=1400, hi=9000):      # hojas: aleteos sueltos, nunca a compás
    x = np.zeros(len(tt(d + .12)))
    for _ in range(n): y = rui(R(.03, .09), lo * R(.7, 1.4), hi, R(.004, .02), R(.01, .03)) * R(.3, 1); i = int(R(0, d) * SR); x[i:i + len(y)] += y
    return nor(x)
def rasga(d=.30): x = tt(d); y = banda(rng.standard_normal(len(x)), 1200, 9500); g = np.abs(banda(rng.standard_normal(len(x)), 25, 140)); return nor(y * (.35 + g / g.max()) * np.interp(x / d, [0, .06, .75, .9, 1], [0, .7, 1, 1.3, 0]))      # ¡ras!, el papel se arranca
def garabato(d, viveza=1.):      # bolígrafo: trazos de duración desigual
    o = np.zeros(len(tt(d))); q = 0
    while q < d - .06:
        L = min(R(.04, .15) / viveza, d - q - .01); x = tt(L); y = banda(rng.standard_normal(len(x)), R(1400, 2400), R(4500, 8000)) * np.sin(pi * x / L) ** .6; i = int(q * SR); o[i:i + len(y)] += y * R(.35, 1); q += L + R(.01, .09) / viveza
    return nor(o)
def arrastre(vel, d, lo=320, hi=3000):      # cerdas mojadas contra el suelo: suena según lo rápido que va la brocha
    n = len(tt(d)); v = np.interp(np.arange(n), np.linspace(0, n, len(vel)), uniform_filter1d(np.asarray(vel, float), 5)); v = np.clip(v / (np.percentile(v, 95) + 1e-9), 0, 1.15); y = rng.standard_normal(n); g = 1 + .5 * nor(banda(rng.standard_normal(n), 20, 60)); return nor((nor(banda(y, lo, hi)) * v ** .6 + nor(banda(y, 2600, 7500)) * .45 * v ** 1.3 + nor(banda(y, 110, 420)) * .6 * v ** .8) * g)
def motor(d, f, am, asp=.55):      # diésel: retumbo CONTINUO que cambia de vueltas, sin pulsos
    x = tt(d); n = len(x); F = np.interp(x, np.linspace(0, d, len(f)), f); w = np.cumsum(rng.standard_normal(n // 480 + 2)); w = w - uniform_filter1d(w, 60); w = np.interp(np.arange(n), np.arange(len(w)) * 480, w) / (np.abs(w).max() + 1e-9); ph = 2 * pi * np.cumsum(F * (1 + .025 * w)) / SR
    y = sum(np.sin(h * ph + h * h * .7) / h ** .75 for h in range(1, 15)); r = nor(banda(rng.standard_normal(n), 70, 420)) * 1.3 + nor(banda(rng.standard_normal(n), 400, 2200)) * asp; return nor((np.tanh(nor(y) * 1.8) * .6 + r * .8) * np.interp(x, np.linspace(0, d, len(am)), am))
def aire(d=.4): return rui(d, 1600, 9500, .004, d * .28)      # frenos de aire
def chirrido(d, f0, f1): x = tt(d); f = curva([f0, f0 * 1.06, f1], d) * (1 + .012 * nor(banda(rng.standard_normal(len(x)), 20, 60))); p = 2 * pi * np.cumsum(f) / SR; return nor((np.sin(p) + .5 * np.sin(2.02 * p) + .35 * np.sin(3.1 * p) + .35 * nor(banda(rng.standard_normal(len(x)), 1200, 5200))) * np.sin(pi * np.clip(x / d, 0, 1)) ** .5)      # goma o hierro que se queja
def lamento(d, f0, f1): x = tt(d); f = curva([f0, f0 * .97, (f0 + f1) / 2 * 1.05, f1], d) * (1 + .02 * nor(banda(rng.standard_normal(len(x)), 20, 45))); p = 2 * pi * np.cumsum(f) / SR; return nor(sum(np.sin(r * p + r) / r ** .7 * np.sin(pi * np.clip(x / d, 0, 1)) ** .7 for r in (1, 1.51, 2.32, 3.71, 5.1)) + .5 * nor(banda(rng.standard_normal(len(x)), 300, 1800)) * np.sin(pi * x / d))      # chapa grande que se dobla
def chapa(f=95, d=1.1, c=.22): return cap(bum(d, 106, 33, c), nor(sum(mod(f * r * R(.95, 1.05), HIERRO, d, c * R(.5, 1.1), .75) for r in (1, 1.37, 2.2, 3.05))) * .75, rui(.10, 900, 8000, .0005, .022) * .7)      # golpe de coche entero
def muelles_(f=11): return cap(chirrido(.16, R(520, 640), R(760, 900)) * .5, tarde(chirrido(.18, R(700, 820), R(460, 560)) * .35, R(.13, .17)))
def alarma(d, tipo):      # de coche: una nota que resbala arriba y abajo, cada una con su prisa; nada de pitidos sueltos
    x = tt(d); vag = 1 + .18 * np.interp(x, np.linspace(0, d, 9), rng.standard_normal(9))
    if tipo == 0: f = 930 + 300 * np.sin(2 * pi * np.cumsum(1.9 * vag) / SR)
    elif tipo == 1: f = 720 + 720 * (np.cumsum(1.45 * vag) / SR % 1) ** .8
    else: f = 415 * (1 + .03 * np.sin(2 * pi * .8 * x))
    p = 2 * pi * np.cumsum(f) / SR; y = sum(np.sin(h * p) / h ** .8 for h in (1, 2, 3, 4)) + (.9 * sum(np.sin(h * 1.26 * p) / h ** .8 for h in (1, 2, 3)) if tipo == 2 else 0); return nor(banda(y, 500, 3600)) * np.clip(x / .02, 0, 1) * np.clip((d - x) / .05, 0, 1)
def rotor(d, am):      # helicóptero: rugido continuo que barre (dos copias desfasadas) y turbina; sin «tuc-tuc»
    x = tt(d); n = len(x); y = nor(banda(rng.standard_normal(n), 70, 950)) + .35 * nor(banda(rng.standard_normal(n), 900, 3200)); dl = (.0035 + .0025 * np.sin(2 * pi * .45 * x + R(0, 6))) * SR; y = y + .85 * np.interp(np.arange(n) - dl, np.arange(n), y); p = 2 * pi * np.cumsum(1450 * (1 + .02 * np.sin(2 * pi * .6 * x))) / SR; return nor((nor(y) + .05 * np.sin(p) + .03 * np.sin(1.51 * p)) * np.interp(x, np.linspace(0, d, len(am)), am))
def campana(f, d=1.6, c=.5): return mod(f, (1, 2.0, 2.76, 4.07, 5.4), d, c, .62)
def risa(w, hasta, f, g, pan=0, voc=O_, ritmo=.19, n=None, bus=None):      # carcajada de tuba o clarinete con sordina (sin palabras y sin compás fijo)
    q = w; k = 0
    while q < hasta - .10: d = R(.11, .17); A(cap(boca(curva([f * 1.14 * R(.95, 1.06), f, f * .82], d), voc, d, .010, .20), bar(f * .9, f * .5, .10, .04) * .35), q, g * R(.65, 1) * (1 if k % 4 else 1.1) * max(.55, 1 - .06 * k), pan, .14, bus, n if k == 0 else None); k += 1; q += ritmo * R(.82, 1.25) * (1.6 if k % 5 == 0 else 1)
def paso(sue): return dict(acera=lambda: cap(rui(.05, 700, 4200, .0008, .014), bar(R(150, 200), 78, .08, .025) * .9, rui(.10, 1200, 5000, .006, .03) * .22), baldosa=lambda: cap(rui(.03, 1200, 6500, .0005, .009), mod(R(420, 520), (1, 1.7, 2.9), .07, .016) * .35, bar(R(180, 230), 95, .07, .022) * .8), grava=lambda: cap(rui(R(.08, .12), 700, R(4200, 6500), .010, .032), rui(.05, 1800, 8000, .001, .012) * .5, bar(R(110, 140), 60, .09, .03) * .6))[sue]()
# ================= 0 · lo que ya sabe la animación: pasos =================
LOG, _a = {}, [None, 0]; _anda, _pj = V.anda, V.pj
def anda2(who, d, v, vx, A=150, B=120, cru=1): _a[0] = (who, d * .55 / (2 * A * V.MD[who][0] / 1700), v); return _anda(who, d, v, vx, A, B, cru)
def pj2(s, who, id, foot, K, legs=None, air=0, **ex):
    c = _pj(s, who, id, foot, K, legs=legs, air=air, **ex)
    if _a[0] and _a[0][0] == who and legs is not None: LOG.setdefault(id, []).append((s.t, _a[0][1], _a[0][2], V.P3(c['foot'])))
    _a[0] = None; return c
V.anda, V.pj = anda2, pj2; FR = [V.estado(i) for i in range(V.NF)]; V.anda, V.pj = _anda, _pj
PESO = dict(pr=.75, gu=1.35, g2=1.0, al=.8, ce=1.05); npas = 0; ULT = {}; GLOB = []
for id, L in LOG.items():
    for (t0, p0, v0, _), (t1, p1, v1, P) in zip(L, L[1:]):
        if t1 - t0 > .05 or abs(p1 - p0) > .6: continue
        for k in (0, .5):
            if math.floor(p1 + k) != math.floor(p0 + k) and max(v0, v1) > .4:
                if fuera_de_plano(P, t1): continue
                q = V.pr(V.cam_t(t1), P); g = .085 * PESO.get(id[:2], 1) * min(1.5, max(.3, 4.2 / q[2])) * min(1.35, .75 + .12 * max(v0, v1)); g *= .45 if id == 'pr' and t1 > T.T_V15 else 1; _p = paso('baldosa' if dentro(t1) else 'acera'); _g = g * R(.7, 1.2)
                if t1 - ULT.get(id, -9) < .13 or any(abs(t1 - u) < .045 for u in GLOB): continue
                ULT[id] = t1; GLOB.append(t1); A(_p, Q(t1), _g, donde(t1, P), .14, n='paso ' + id); npas += 1
ZP = T.ZB
def nudillos(w, n=3, g=.30, d=.12, pan=-.1, f=150, nom=None):      # nudillos en PIEDRA pintada: seco y sin eco de madera
    for k in range(n): A(cap(mod(f * 3.1 * R(.97, 1.03), (1, 1.9, 3.1), .06, .010), rui(.03, 900, 4200, .0005, .008) * .6, bar(190, 90, .05, .015) * .6), w + d * k, g * (1 - .12 * (k == 1)), pan, .22, n=nom if k == 0 else None)
def brocha(a, b, g, vel, pan, nom): d = b - a; ponv(arrastre(vel, d, 700, 4800), a, g, pan, .10, nom)
# ================= 1 · PINTA LA PUERTA =================
fin = T.T_CEL + .05; brocha(0, fin, .22, muestras(lambda t: .55 + .45 * math.sin(pi * min(1, t / fin)), 0, fin), [-.15, -.15], 'el pincel baja por la pared'); A(ruido_gotas(3, .8), .5, .05, -.1); A(cap(chof(.18, .2), clic(900) * .3), Q(fin), .12, -.1, .1, n='remata la raya')
A(cap(clic(1300), tela(.10) * .7), Q(T.T_PID + .08), .11, .2, .08, n='levanta un dedo'); nudillos(Q(T.T_LLM - .06), 2, .30, .30, nom='toc, toc, en la pared')
# ================= 2 · DOS METROS DE PIEDRA =================
risa(T.T_RIE, T.T_DET - .15, 122, .20, -.3, O_, .20, 'carcajada del guardia (tuba)'); nudillos(Q(T.T_DET - .1), 2, .30, .40, nom='vuelve a llamar: piedra maciza'); risa(T.T_DOS + .1, T.T_CUA - .1, 122, .13, -.35, O_, .21)
w = Q(T.T_DOS + .30); A(cap(mod(92, (1, 1.6, 2.7), .5, .09), bar(110, 42, .3, .10), rui(.10, 200, 1400, .002, .03) * .5), w, .34, .1, .3, n='dos metros de piedra: golpe sordo'); A(cascote(5, .4, 700), w + .12, .05, .2, .2, n='caen chinitas')
A(boing(240, 330, .22, 16), T.T_DOS + .75, .05, 0, .1, n='el gusano saluda')
# ================= 3 · POMO, MIRILLA, FELPUDO, TIMBRE =================
brocha(T.T_CUA + .68, T.T_POM - .12, .20, muestras(lambda t: .15 + abs(math.sin((t - T.T_CUA - .72) * 2 * pi + .6)), T.T_CUA + .68, T.T_POM - .12), [-.1, .05, -.1], 'rellena de verde, de lado a lado')
for q, f, nm in ((T.T_POM, 1175, 'pomo'), (T.T_MIR, 1319, 'mirilla'), (T.T_TIM, 1568, 'timbre')): A(cap(gota(f * .8), rui(.05, 800, 5000, .001, .012) * .4), Q(q + .02), .20, 0, .15, n='¡plop!, ' + nm); A(campana(f, .9, .22), Q(q + .06), .09, 0, .3)
brocha(T.T_FEL - .10, T.T_FEL + .42, .18, muestras(lambda t: .4 + abs(math.sin((t - T.T_FEL) * 13)), T.T_FEL - .1, T.T_FEL + .42), [-.1, .1], 'pinta el felpudo')
q = T.T_CON
while q < T.T_TIM: A(cap(rui(.05, 1800, 7500, .006, .014), mod(900, (1, 1.8), .04, .008) * .3), q, .045 * R(.7, 1.1), -.5, .1, n='palotes en la pared: pasan los días' if q == T.T_CON else None); q += R(.17, .34)
# ================= 4 · EL ALCAIDE Y EL CARRO =================
a = T.T_V4; b = T.T_GRA - .1; ponv(cap(retumbo(b - a, 90, 700, .01) * .8, nor(banda(rng.standard_normal(len(tt(b - a))), 900, 3000)) * .18), a, .13, [-.6, -.2], .15, 'ruedas del carro'); A(chirrido(.22, 1150, 1500), a + .35, .035, -.4, .15, n='una rueda chirría')
for q in (.12, .47, .83, 1.2): A(cap(hierro(R(480, 760), .25, .05), loza(1300, .15) * .3), a + q, .07 * R(.7, 1.2), -.4, .2, n='los botes tintinean' if q < .2 else None)
A(cap(hierro(300, .3, .06), clic(700)), Q(b), .16, -.2, .15, n='frena el carro'); risa(T.T_GRA - .2, T.T_REG - .1, 205, .13, -.3, A_, .18, 'el alcaide se parte (clarinete)')
A(cap(hierro(620, .4, .09), tela(.08) * .3), Q(T.T_REG + .02), .15, -.2, .2, n='palmada en los botes: para ti'); A(cap(clic(1300), tela(.10) * .7), Q(T.T_SOL - .02), .10, .3, .08, n='levanta un dedo')
A(fiu(.24, 380, 620), T.T_OTR, .05, 0, .05, n='vuela la sábana doblada'); A(cap(tela(.22, 200, 2400), bar(140, 70, .10, .03) * .6), Q(T.T_SAB - .08), .22, .2, .1, n='¡paf!, la abraza')
# ================= 5–6 · NOCHE, MAÑANA, LA VENTANILLA =================
A(campana(1568, .9, .25), Q(T.T_F5 + .04), .06, .2, .3, n='guiño: una nota'); A(chirrido(.36, 420, 300), T.T_F5 + .22, .08, -.3, .3, n='se cierra la puerta de hierro'); w = Q(T.T_F5 + .62); A(cap(hierro(128, .9, .20), bar(110, 40, .3, .10), clic(500) * .5), w, .46, -.3, .4, n='¡clonc!, puerta de hierro'); A(cap(clic(620), hierro(420, .2, .04)), w + .20, .14, -.3, .25, n='echa la llave')
w = Q(T.T_MAN + .22); A(cap(chirrido(.20, 640, 820) * .6, tarde(cap(hierro(520, .25, .05), clic(900)), .20)), w, .26, 0, .3, n='se abre la ventanilla')
for q, f in ((T.T_ASO, 300), (T.T_ASO + .34, 340)): A(boca(np.full(len(tt(.10)), f), U_, .10, .02, .08), q, .045, 0, .15, n='mira a un lado y a otro' if f == 300 else None)
A(boca(curva([330, 560, 540], .30), A_, .30, .008, .3), Q(T.T_Y6 - .25), .15, 0, .2, n='se queda blanco (trompeta)'); A(cap(hierro(480, .25, .05), clic(800), bar(150, 70, .08, .03)), Q(T.T_Y6 + .10), .26, 0, .3, n='cierra de golpe')
A(gota(1250), T.T_VAC - .30, .05, -.3, .6, n='celda vacía: una gota del grifo'); A(gota(1180), T.T_VAC + .42, .04, -.3, .6)
# ================= 7–8 · EL TIMBRE PINTADO =================
e = T.T_V7 - .34; A(cap(clic(620), hierro(420, .2, .04)), e - .06, .16, -.4, .25, n='la llave'); w = Q(e + .20); A(cap(hierro(140, .9, .18), chapa(150, .5, .10) * .5, bar(120, 44, .25, .08)), w, .52, -.4, .35, n='¡BLAM!, entran todos'); A(llaves(6, .5), w + .15, .08, -.3, .15)
A(cap(rui(.12, 700, 3800, .01, .04), paso('baldosa')), Q(T.T_COR + .25), .13, -.2, .15, n='frenazo'); A(tela(.10), T.T_UNO + .10, .06, .3, .08)
for q in (T.T_TI7 - .04, T.T_TI7 + .26): A(cap(rui(.05, 500, 2600, .002, .015), gota(520) * .5), Q(q), .20, .3, .12, n='pulsa el timbre: no suena, solo pintura' if q < T.T_TI7 else None); A(pega(), q + .13, .08, .3, .08)
A(boca(curva([260, 250], .16), U_, .16, .02, .2), T.T_TI7 + .66, .05, .3, .12, n='se mira el dedo rojo')
# ================= 9–10 · PERROS, MIRILLA Y ESTORNUDO =================
for a, p, f in ((T.T_HUE - .10, -.4, 1.), (T.T_HUE + .14, .2, 1.25)):
    q = a
    while q < T.T_EST - .25: A(rui(R(.05, .09), 900 * f, 4600 * f, .02, .02), q, .085 * R(.6, 1.1), p, .06, n='los perros olisquean' if q == a and p < 0 else None); q += R(.13, .19) * (2.6 if R(0, 1) < .22 else 1)
w = Q(T.T_V9 - .12); A(cap(hierro(520, .2, .04), rui(.10, 300, 1800, .01, .04)), w, .14, 0, .15, n='acerca un bote'); A(cap(hierro(360, .25, .05), bar(150, 80, .06, .02)), Q(T.T_V9 + .26), .15, 0, .15, n='el alcaide se sube'); A(boca(curva([210, 250, 205], .26), U_, .26, .05, .1), T.T_MI9 + .1, .05, 0, .12, n='«hmm»')
A(cap(boca(curva([300, 380, 470], .42), A_, .42, .10, .6)), T.T_EST - .50, .10, .5, .2, n='a… a…'); TI = Q(T.T_EST); CORTE1 = (TI - .05, TI)
A(cap(rui(.26, 900, 7500, .002, .06), boca(curva([620, 330, 210], .24), A_, .24, .004, .5) * .8, bar(170, 70, .12, .04) * .5), TI, .66, .5, .3, n='¡CHÍS!, detrás de la pared'); A(tela(.40, 160, 1800), TI + .05, .20, .5, .1, n='la «pared» ondea')
# ================= 11–12 · EL CERRAJERO =================
w = Q(T.T_CER + .20); A(cap(hierro(230, .5, .10), llaves(4, .12) * .5, bar(120, 48, .16, .05)), w, .36, -.4, .2, n='deja la caja de herramientas'); a = T.T_MI11 - .05; A(cap(tela(.10), clic(1700) * .4), a + .05, .10, -.1, .1, n='saca la lupa')
for q, f in ((a + .42, 392), (a + .80, 370), (a + 1.10, 440)):
    if q < T.T_RAT: A(boca(np.full(len(tt(.14)), f / 2), U_, .14, .03, .06), q, .055, -.2, .15, n='«mmm…» (clarinete)' if f == 392 else None)
A(cap(rui(.05, 500, 2600, .002, .015), gota(560) * .5), Q(T.T_RAT + .02), .18, -.1, .12, n='toca el pomo: pintura'); A(rasga(.22), Q(T.T_SON - .16), .22, 0, .1, n='¡ras!, la factura'); A(cap(hierro(1500, .5, .12), campana(2093, .9, .25) * .8), Q(T.T_SON + .14), .13, 0, .25, n='¡clin!, noventa euros')
A(boca(curva([240, 420, 380], .30), A_, .30, .01, .2), Q(T.T_SON + .42), .10, .3, .15, n='susto del alcaide')
# ================= 13–14 · SILENCIO =================
A(gota(1200), T.T_V13 - .16, .05, -.3, .6, n='gotea el grifo'); x_ = tt(.03)
for j, q in enumerate((T.T_F14 + .06, )): [A(np.sin(2 * pi * 4500 * x_) * np.sin(pi * x_ / .03), q + .043 * k, .04, -.5, .25, n='un grillo' if k == 0 else None) for k in range(3)]
A(cap(tela(.10), rui(.10, 1500, 5000, .02, .03) * .4), T.T_V13 + .16, .06, -.3, .1, n='se rasca la cabeza')
for q in (-.16, -.04, .06, .16): A(cap(tela(.09), paso('baldosa') * .6), T.T_PU15 + q, .075, .4 * q / .16, .12, n='se giran todos a mirar la puerta' if q == -.16 else None)
# ================= 15 · LA PARED SE CAE =================
A(tela(.5, 180, 1600), T.T_SA15 - .10, .10, .3, .12, n='la pared se mueve: es tela'); A(boing(300, 420, .20, 14), T.T_IGU + .05, .06, -.1, .1, n='asoma la cabeza')
a = T.T_CAE; d = 1.25; x = tt(d); A(nor(banda(rng.standard_normal(len(x)), 180, 2600)) * (x / d) ** .8 * np.clip((d - x) / .15, 0, 1), a, .24, .2, .15, n='la sábana cae despacio'); w = Q(a + 1.08); A(cap(tela(.45, 90, 1500), bar(105, 42, .30, .10)), w, .42, .2, .2, n='¡fluf!, al suelo'); A(rui(.9, 700, 5000, .10, .30), w + .08, .05, .2, .2, n='polvo')
# ================= 16–17 · SALE CON LAS HERRAMIENTAS =================
A(chirrido(.30, 300, 380), T.T_ABR + .4, .035, -.6, .3, n='la puerta de verdad, abierta, se mueve sola'); A(boing(260, 390, .18, 18), Q(T.T_VER + .28), .06, -.2, .1, n='la ve abierta'); A(campana(1568, .9, .25), Q(T.T_ABI + .02), .07, -.2, .3, n='guiño: una nota')
for q, f in ((T.T_V17 + .1, 200), (T.T_V17 + .55, 150), (T.T_FAC + .05, 220), (T.T_FAC + .50, 140), (T.T_SAL + .15, 210), (T.T_SAL + .62, 160), (T.T_HER + .2, 215)): A(boca(curva([f, f * 1.35, f * .9], .22), A_ if f > 180 else O_, .22, .01, .15), q, .065, .45, .15, n='discuten (trompa y clarinete)' if f == 200 else None)
A(cap(tela(.12), clic(1500) * .3), Q(T.T_GOR), .12, .1, .08, n='le quita la gorra'); A(boing(420, 640, .16, 20), Q(T.T_GOR + .10), .05, .1, .1); A(cap(hierro(300, .3, .06), llaves(3, .10) * .5), Q(T.T_COG), .22, -.1, .12, n='coge la caja')
for q in (.42, .80, 1.1):
    if T.T_COG + q < T.T_V18: A(llaves(2, .08), T.T_COG + q, .05, -.3, .1)
# ================= 18–19 · EN CASA =================
for k, q in enumerate((T.T_NOE - .75, T.T_NOE - .38, T.T_NOE + .22)): A(cap(rui(.10, 240, 1900, .002, .03), bar(165, 62, .10, .035)), Q(q), .15 * R(.8, 1.1), .2, .06, n='se palpa los bolsillos' if k == 0 else None)
A(boca(curva([250, 210, 150], .34), U_, .34, .04, .4), Q(T.T_LLA + .04), .09, .2, .12, n='suspira: no hay llaves'); mu = T.T_SAC - .05; A(cap(fiu(.20, 420, 900), tela(.10) * .4), mu, .09, .1, .06, n='saca el pincel'); A(campana(1319, .9, .25), Q(mu + .16), .07, .1, .3)
b = TOT; a = mu + .42
if b - a > .15: brocha(a, b, .20, [.6, .8, .7], [-.1, -.1], 'empieza otra puerta: el mismo sonido del principio')
# ================= AMBIENTE: celda de día y de noche; la calle =================
nf = V.NF + 1; tf = np.arange(nf) / 30; den = np.array([1. if dentro(t) else 0. for t in tf]); hor = np.array([FR[min(i, V.NF - 1)]['hora'] for i in range(nf)]); noc = np.array([1. if h > 20 or h < 5 else 0. for h in hor]); X = np.arange(NB) / SR; sua = lambda v: np.interp(X, tf, uniform_filter1d(np.asarray(v, float), 5))
def suma(x, lv, desf=211): AMB[:, 0] += x * lv; AMB[:, 1] += np.roll(x, desf) * lv
suma(nor(banda(rng.standard_normal(NB), 70, 420)), sua(den * (.75 + .25 * np.sin(tf * .8))) * .016, 3000); suma(nor(banda(rng.standard_normal(NB), 90, 520)), sua(1 - den) * .016, 1700); suma(nor(banda(rng.standard_normal(NB), 500, 2200)), sua((1 - den) * (.6 + .4 * np.sin(tf * 1.3 + 1))) * .004, 1700)
q = .1
while q < TOT:
    i = min(nf - 1, int(q * 30)); al_ = 1. if den[i] < .5 else .28
    if noc[i] < .5:
        f = R(2600, 4300); p = R(-.8, .8)
        for k in range(rng.integers(2, 5)): y = np.sin(2 * pi * np.cumsum(np.linspace(f, f * R(1.1, 1.4), len(tt(.06)))) / SR) * np.sin(pi * tt(.06) / .06); pon(AMB, y, q + .085 * k + R(0, .02), .016 * al_ * R(.5, 1), p); f *= R(.92, 1.1)
    else: y = np.sin(2 * pi * R(4200, 4900) * tt(.03)) * np.sin(pi * tt(.03) / .03); [pon(AMB, y, q + .043 * k, .010, R(-.7, .7)) for k in range(3)]
    q += R(.5, 1.6)
# ================= MÚSICA: «golpe de guante blanco» (contrabajo que camina, escobillas, vibráfono y trompeta con sordina), con un arreglo por sitio =================
BRILLO = .28; B = .5; NT = lambda s, b=146.83: b * 2 ** (s / 12); _PK = {}
def pizz(f, d=.42):
    k = (round(f, 1), d)
    if k not in _PK:
        p = max(2, int(SR / f)); n = int(d * SR); buf = np.random.default_rng(int(f * 10)).uniform(-1, 1, p); buf = np.convolve(buf, [.25, .5, .25], 'same'); o = np.zeros(n + p); o[:p] = buf; dm = .994
        for i in range(p, n, p): prev = o[i - p:i]; o[i:i + p] = dm * .5 * (prev + np.roll(prev, 1))
        _PK[k] = nor(o[:n]) * np.clip((d - tt(d)[:n]) / .05, 0, 1) * np.minimum(1, tt(d)[:n] / .002)
    return _PK[k]
def contra(f, d=.46): x = tt(d); return (np.sin(2 * pi * f * x) + .75 * np.sin(4 * pi * f * x) * np.exp(-x * 3) + .5 * np.sin(6 * pi * f * x) * np.exp(-x * 5) + .3 * np.sin(8 * pi * f * x) * np.exp(-x * 9)) * np.exp(-x * 5) * np.minimum(1, x / .004) * np.clip((d - x) / .04, 0, 1) + .12 * rui(d, 700, 2600, .0005, .008)
def vibra(f, d=1.1): x = tt(d); return (np.sin(2 * pi * f * x) + .22 * np.sin(2 * pi * 3.98 * f * x) * np.exp(-x * 14)) * np.exp(-x * 3.2) * (1 - .18 * (.5 + .5 * np.sin(2 * pi * 5.1 * x))) * np.minimum(1, x / .0015)
def celesta(f, d=1.0): x = tt(d); return (np.sin(2 * pi * f * x) + .28 * np.sin(4 * pi * f * x) + .14 * np.sin(2 * pi * 5.4 * f * x) * np.exp(-x * 18)) * np.exp(-x * 4.5) * np.minimum(1, x / .001)
def sordina(f, d): x = tt(d); p = 2 * pi * np.cumsum(f * (1 - .03 * np.exp(-x * 40) + .006 * np.sin(2 * pi * 5.4 * x) * np.clip((x - .1) / .2, 0, 1))) / SR; w = [1 / h ** .9 * (.35 + math.exp(-((h * f - 1500) / 700) ** 2)) for h in range(1, 14)]; return sum(a * np.sin(h * p) for h, a in zip(range(1, 14), w)) * np.minimum(1, x / .014) * np.clip((d - x) / .05, 0, 1)
def clar(f, d): x = tt(d); p = 2 * pi * np.cumsum(f * (1 + .004 * np.sin(2 * pi * 5.2 * x) * np.clip(x / .2, 0, 1))) / SR; return sum(np.sin(h * p) / h ** 1.25 for h in (1, 3, 5, 7)) * np.minimum(1, x / .018) * np.clip((d - x) / .04, 0, 1)
def arco(f, d, a=.10): x = tt(d); p = 2 * pi * np.cumsum(f * (1 + .005 * np.sin(2 * pi * 5.6 * x) * np.clip(x / .3, 0, 1))) / SR; return sum(np.sin(h * p + h * h) / h ** 1.4 for h in range(1, 8)) * np.clip(x / a, 0, 1) * np.clip((d - x) / min(.12, d / 3), 0, 1)
def bronce(f, d): x = tt(d); p = 2 * pi * f * x; return sum(np.sin(h * p) / h ** .9 * np.minimum(1, x / (.012 + .008 * h)) for h in range(1, 9)) * np.clip((d - x) / .06, 0, 1)
def electrico(f, d=1.2): x = tt(d); return np.sin(2 * pi * f * x + 1.1 * np.exp(-x * 5) * np.sin(2 * pi * 2 * f * x)) * np.exp(-x * 2.6) * np.minimum(1, x / .004)
def timbal(f=98, d=.6): x = tt(d); return (np.sin(2 * pi * f * x) + .5 * np.sin(2 * pi * f * 1.5 * x) * np.exp(-x * 5) + .3 * np.sin(2 * pi * f * 2 * x) * np.exp(-x * 8)) * np.exp(-x * 5) * np.minimum(1, x / .002)
esco = lambda: rui(.30, 2200, 9000, .09, .07); caja = lambda: cap(rui(.12, 1700, 8500, .001, .028), bar(230, 170, .07, .02) * .35); chasq = lambda: cap(rui(.05, 1300, 4200, .0004, .010), tarde(rui(.03, 2200, 6500, .0004, .006) * .4, .006))
MEN = dict(w=[[0, 3, 5, 6], [7, 9, 10, 8], [5, 8, 10, 8], [7, 4, 2, 1]], r=[(3, 9, 12), (3, 7, 12), (5, 8, 14), (4, 10, 13)], m=[0, None, 3, 5, None, 6, 5, 3, 7, None, None, 5, None, 3, None, None, 5, None, 8, 10, None, 8, 7, 5, 7, None, 4, None, 1, None, -1, None])
MAY = dict(w=[[0, 4, 7, 9], [10, 9, 7, 4], [5, 7, 9, 6], [7, 5, 4, 2]], r=[(4, 9, 12), (4, 7, 9), (5, 9, 14), (5, 11, 14)], m=[7, None, 9, 12, None, 9, 7, 4, 5, None, None, 4, None, 2, None, None, 2, None, 5, 9, None, 7, 5, 2, 4, None, 2, None, -1, None, 0, None])
def musica(a, b, est, g=1., may=False, tr_=0, ori=None, bar0=0, n=None):      # ori = de dónde cuelga el compás (para enlazar el final con el principio)
    if b - a < .15: return
    M = MAY if may else MEN; O = np.zeros((NB, 2)); ori = a if ori is None else ori; br = math.floor((a - ori) / (4 * B) + 1e-6)
    def P(x, w, v, p=0):
        if a - .01 <= w < b - .04: pon(O, x, w, v, p)
    while ori + br * 4 * B < b:
        t_ = ori + br * 4 * B; k4 = (br + bar0) % 4; ch = M['r'][k4]; m1 = M['m'][k4 * 8:k4 * 8 + 8]
        for k in range(4):
            w = t_ + k * B; sw = w + B * .64; ba = M['w'][k4][k] + tr_
            if est in ('golpe', 'fuga', 'triunfo'): P(contra(NT(ba - 12, 146.83)), w, .13, -.05); P(esco(), w, .035, .3); k in (1, 3) and P(caja(), w, .040, .2)
            if est in ('golpe', 'triunfo') and k in (1, 3): [P(vibra(NT(c + 12 + tr_), .7), sw if k == 3 else w, .065, .35) for c in ch]
            if est in ('fuga', 'triunfo'): P(caja(), sw, .022, .2); [P(bronce(NT(c + tr_), .13), sw, .026, -.3) for c in ch if k in (0, 2)]
            if est == 'fuga': P(timbal(NT(ba - 12, 146.83)), w, .16 if k % 2 == 0 else .10)
            if est == 'sigilo': P(contra(NT(ba - 12, 146.83)), w, .13 if k in (0, 2) else .07, -.05); k in (1, 3) and P(chasq(), w, .070, .3); k == 3 and P(vibra(NT(ch[1] + 12 + tr_), .6), sw, .07, .3)
            if est == 'banco': P(pizz(NT(ba - 12)), w, .15, -.2); [P(pizz(NT(c + 12 + tr_), .25), sw, .060, .3) for c in ch[1:]] if k in (0, 2) else None
            if est == 'marcha': P(bronce(NT((ch[0] if k == 0 else ch[1]) - 12 + tr_), .20), w, .065 if k in (0, 2) else 0, -.1); P(caja(), w, .030 if k in (1, 3) else .015, .2); k == 3 and P(caja(), sw, .022, .2); [P(bronce(NT(c + tr_), .10), w, .030, .25) for c in ch if k in (1, 3)]
            if est == 'espera': k in (0, 2) and P(contra(NT(M['w'][k4][0 if k == 0 else 2] - 12 + tr_)), w, .12); [P(electrico(NT(c + 12 + tr_), .9), w if k == 0 else sw, .055, -.25 + .25 * j) for j, c in enumerate(ch)] if k in (0, 2) else None; P(rui(.05, 5000, 12000, .012, .014), sw if k % 2 else w, .016, .35)
            if est == 'recuerdo' and k < 4: P(celesta(NT((ch[0], ch[1], ch[2], ch[1])[k] + 12 + tr_), 1.3), w, .13, -.2 + .13 * k)
            if est == 'vals' and k % 2 == 0: P(celesta(NT((ch[0], None, ch[2], None)[k] + 24 + tr_), 1.2), w, .10, -.3 + .3 * k); P(celesta(NT(ch[1] + 24 + tr_), 1.0), w + B, .07, .3)
        if est in ('recuerdo', 'vals', 'triunfo', 'fuga'): [P(arco(NT(c + (12 if est != 'fuga' else 0) + tr_), min(4 * B, b - t_), .20), t_, .030, p) for c, p in zip(ch, (-.4, 0, .4))]
        if est in ('marcha', 'banco', 'golpe'): [P(arco(NT(c + 12 + tr_), min(4 * B, b - t_), .10), t_, .012, p) for c, p in zip(ch, (-.4, 0, .4))]      # colchón: que no queden agujeros entre notas
        if est not in ('sigilo', 'espera') or k4 % 2 == 0:
            for k, nt in enumerate(m1):
                if nt is None: continue
                w = t_ + (k // 2) * B + (B * .64 if k % 2 else 0); f = NT(nt + tr_ + 12)
                if est == 'golpe': P(sordina(f, B * .46), w, .100, .10); P(vibra(f * 2, .6), w, .070, -.2)
                elif est == 'triunfo': P(sordina(f, B * .46), w, .100, .10); P(bronce(f, B * .40), w, .045, -.15); P(vibra(f * 2, .6), w, .075, .2)
                elif est == 'fuga': P(bronce(f, B * .34), w, .085, .1); P(arco(f * 2, B * .4, .02), w, .065, -.2)
                elif est == 'banco': P(clar(f * 2, B * .36), w, .085, .1); P(celesta(f * 2, .6), w, .080, -.2)
                elif est == 'marcha' and k % 2 == 0: P(clar(f * 2, B * .45), w, .095, .1); P(clar(f, B * .45), w, .045, -.1)
                elif est == 'sigilo': P(vibra(f * 2, .8), w, .120, .1); P(sordina(f, B * .4), w, .045, -.1)
                elif est == 'espera': P(vibra(f * 2, 1.0), w, .100, .2); P(clar(f, B * .4), w, .035, 0)
                elif est == 'recuerdo' and k % 2 == 0: P(clar(f * 2, B * .9), w, .060, .1)
        br += 1
    i, j = int(a * SR), int(b * SR); k = int(.09 * SR); O[j:j + k] *= np.linspace(1, 0, k)[:len(O[j:j + k]), None]
    if b < TOT - .01: O[j + k:] = 0
    r = math.sqrt((O[i:j] ** 2).mean()) + 1e-9; MUS[:] += O * (g / r); EV.append((round(a, 2), f'MÚSICA «{est}»{" mayor" if may else ""} hasta {b:.2f}' + (f': {n}' if n else ''), g))
def nota(f, w, g, d=1.2, ins=vibra, p=0): pon(MUS, ins(f, d), w, g, p)
def acorde(w, L, d, g, ins=arco, a=.05): [pon(MUS, ins(NT(c), d) if ins is not arco else arco(NT(c), d, a), w, g, -.5 + i / max(1, len(L) - 1)) for i, c in enumerate(L)]
def tenso(a, b, L, g, n, crece=1.5, tre=2.2):      # cuerdas que aprietan (temblor irregular)
    d = b - a; x = tt(d); EV.append((round(a, 2), f'MÚSICA cuerdas tensas hasta {b:.2f}: {n}', g))
    for i, c in enumerate(L): pon(MUS, arco(NT(c), d, .08) * (.25 + .75 * (x / d) ** crece) * (.7 + .3 * np.sin(2 * pi * np.cumsum(tre + 2.5 * np.sin(4.3 * x + i)) / SR)), a, g, -.5 + i / max(1, len(L) - 1))
def dos_min(w1, w2, n): nota(NT(19), w1, 3.0, 1.0); nota(NT(31), w1, .8, .8, celesta); nota(NT(14), w2, 3.0, 1.3); nota(NT(26), w2, .8, .9, celesta); EV.append((round(w1, 2), 'MÚSICA dos notas, «dos minutos»: ' + n, 1))
musica(0, T.T_LLM - .12, 'golpe', 1.0, ori=0, n='arranca con la imagen'); musica(T.T_RIE - .02, T.T_DOS + .22, 'banco', .85, True, n='el guardia se ríe'); acorde(Q(T.T_DOS + .30), (-24, -12, 0, 3), .7, 1.0, bronce); musica(T.T_CUA + .02, T.T_V4 - .06, 'marcha', .9, True, n='pasan los días')
musica(T.T_V4, T.T_SOL - .08, 'banco', .9, True, bar0=2, n='el alcaide'); nota(NT(12), Q(T.T_SOL), .9, .9, pizz); nota(NT(16), T.T_OTR, .8, .9, pizz); nota(NT(19), T.T_SAB, .9, .9, pizz); [nota(NT(c + 12), T.T_F5 + .10 + .09 * k, .55, .9, celesta, -.3 + .2 * k) for k, c in enumerate((0, 4, 7, 12))]
musica(T.T_NOC + .35, T.T_Y6 - .28, 'sigilo', .75, n='noche y mañana'); tenso(T.T_Y6 + .20, T.T_V7 - .38, (-12, -6, 0), .6, 'la celda vacía', .8); musica(T.T_V7 - .10, T.T_TI7 - .10, 'fuga', 1.0, n='entran corriendo'); nota(NT(-5), T.T_F8 + .02, .7, .5, bronce); nota(NT(-6), T.T_F8 + .22, .7, .8, bronce)
musica(T.T_V9, T.T_EST - .54, 'sigilo', .85, bar0=2, n='investigan'); nota(NT(12), T.T_F10 + .06, .8, .9, pizz); musica(T.T_V11, T.T_RAT - .02, 'espera', .85, True, n='el cerrajero'); acorde(Q(T.T_SON + .14), (0, 4, 7, 12), .6, .8, celesta)
tenso(T.T_V13, T.T_V14 - .05, (-12, -5, 0), .40, '¿por dónde ha salido?', .7); nota(NT(0), T.T_V14 + .05, .8, .8, pizz); nota(NT(-5), T.T_NIN + .25, .8, .9, pizz)
musica(T.T_V15 + .02, T.T_SA15 - .10, 'recuerdo', .7, n='la explicación'); musica(T.T_SA15 - .04, T.T_CAE - .02, 'recuerdo', .85, bar0=2); [nota(NT(c + 12), T.T_CAE + .02 + .13 * k, .5 + .05 * k, .9, celesta, -.4 + .1 * k) for k, c in enumerate((19, 16, 12, 9, 7, 4, 0))]
musica(T.T_V16 - .06, T.T_V17 - .10, 'triunfo', .9, True, n='se la abrieron ellos'); musica(T.T_V17, T.T_V18 - .04, 'sigilo', .95, n='sale de puntillas'); nb = math.ceil((TOT - T.T_V18) / (4 * B)); musica(T.T_V18 + .02, TOT, 'golpe', .9, ori=TOT - nb * 4 * B, bar0=-nb % 4, n='vuelve el tema del principio, a compás con el fotograma 0')
# ================= SALAS =================
def eco(d, lo, hi, pre):
    n = int(d * SR); o = np.zeros((n, 2))
    for c in (0, 1): y = banda(rng.standard_normal(n), lo, hi) * np.exp(-tt(d)[:n] * 6.2 / d); y[:int(pre * SR)] = 0; o[:, c] = y / math.sqrt((y ** 2).sum())
    return o
def moja(bus, ir): return np.stack([fftconvolve(bus[:, c], ir[:, c])[:NB] for c in (0, 1)], 1)
FX += moja(SALA, eco(.40, 250, 6000, .006)) * 1.5 + moja(VALLE, eco(1.3, 180, 4200, .030)) * 1.4
# ================= MEZCLA =================
def calla(X_, a, b, f=.012, k=0.): i, j, n = int(a * SR), int(b * SR), int(f * SR); X_[i:j] *= k; X_[i - n:i] *= np.linspace(1, k, n)[:, None]
for X_ in (FX, MUS, AMB): calla(X_, *CORTE1)      # el vacío justo antes del tirón
MUS *= .046; r_ = math.sqrt((MUS ** 2).mean()); MUS += BRILLO * np.stack([banda(MUS[:, c], 650, 3800, 1) for c in (0, 1)], 1); MUS *= .95 * r_ / math.sqrt((MUS ** 2).mean())      # que mande la melodía también en el altavoz de un móvil (el hueco para la voz se abre solo cuando habla: más abajo)
act = np.abs(FX).max(1); e = uniform_filter1d(maximum_filter1d(act, int(.03 * SR)), int(.04 * SR)); MUS *= (1 - .55 * np.clip((e - .10) / .45, 0, 1))[:, None]      # la música se aparta de los golpes
def vuelta(X_): o = X_[:N].copy(); c = X_[N:]; o[:len(c)] += c * np.linspace(1, 0, len(c))[:, None] ** 2; return o      # lo que sigue sonando al acabar entra por el principio: el bucle no se corta
FX, MUS, AMB = vuelta(FX), vuelta(MUS), AMB[:N]
VP = os.environ.get('VOZ_WAV'); VZ, VJ = VP or os.path.join(H, '../audio/voz107.wav'), os.path.join(H, 'voz107.json'); voz = None
if not VP and os.path.exists(VZ) != os.path.exists(VJ): sys.exit('FALTA una de las dos cosas de la voz: ../audio/voz107.wav y voz107.json salen juntas de voz107.py')
if os.path.exists(VZ) and not os.environ.get('SINVOZ'):
    with wave.open(VZ) as w_: s_, c_ = w_.getframerate(), w_.getnchannels(); voz = np.frombuffer(w_.readframes(w_.getnframes()), np.int16).reshape(-1, c_).mean(1) / 32768
    if s_ != SR: voz = resample_poly(voz, SR, s_)
    voz = np.pad(voz[:N], (0, max(0, N - len(voz)))); h = SR // 100; m = N // h; en_ = np.sqrt((voz[:m * h].reshape(m, h) ** 2).mean(1)); on = (en_ > en_.max() * .03).astype(float); on = maximum_filter1d(on, 21); hab = np.zeros(m); z = 0
    for k in range(m): z += (on[min(m - 1, k + 8)] - z) * (.24 if on[min(m - 1, k + 8)] > z else .05); hab[k] = z      # baja 80 ms antes de que hable y vuelve despacio
    HA = np.interp(np.arange(N), np.arange(m) * h, hab); rv = math.sqrt((voz[np.abs(voz) > .01] ** 2).mean()); voz = np.tanh(voz / rv * .20)
    HF = HA.copy()
    for q, d_, k_ in ((TI, .22, .70),): i, j = int((q - .02) * SR), int((q + d_) * SR); HF[i:j] *= k_      # los dos golpes grandes no se agachan: el sellazo cae en la pausa de «sello…»
    MUS -= (.35 * HA)[:, None] * np.stack([banda(MUS[:, c], 1000, 3300, 1) for c in (0, 1)], 1)
    MUS *= (1 - .55 * HA)[:, None]; FX *= (1 - .66 * HF)[:, None]; AMB *= (1 - .3 * HA)[:, None]      # música −7 dB, efectos −9 dB bajo la voz
MZ = FX * (.62 if voz is None else .55) + MUS * (1 if voz is None else .85) + AMB * (1 if voz is None else 1.7) + (0 if voz is None else voz[:, None]); MZ = sosfilt(butter(2, 28, 'high', fs=SR, output='sos'), MZ, axis=0)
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
Y, gr = limita(blando(MZ * gan)); f = int(.004 * SR); Y[-f:] *= np.linspace(1, 0, f)[:, None]; Y[:f // 2] *= np.linspace(0, 1, f // 2)[:, None]
with wave.open(OUT, 'wb') as w_: w_.setnchannels(2); w_.setsampwidth(2); w_.setframerate(SR); w_.writeframes((np.clip(Y, -1, 1) * 32767).astype(np.int16).tobytes())
json.dump(sorted(EV), open(os.path.splitext(OUT)[0] + '.json', 'w'), ensure_ascii=False, indent=0)
if os.environ.get('PISTAS'): np.savez_compressed(os.path.splitext(OUT)[0] + '_pistas.npz', fx=(FX * gan * .62).astype(np.float32), mus=(MUS * gan).astype(np.float32), amb=(AMB * gan).astype(np.float32))      # para medir
dB = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); print(f'{"CON" if voz is not None else "SIN"} VOZ · {N / SR:.2f} s · {lufs(Y):.1f} LUFS · pico {20 * math.log10(np.abs(Y).max()):.1f} dB · el limitador quita como mucho {-20 * math.log10(gr):.1f} dB · {npas} pasos · {len(EV)} sonidos')
print('dB por medio segundo:', ' '.join(f'{dB(Y[int(k * SR / 2):int((k + 1) * SR / 2)]):.0f}' for k in range(int(TOT * 2))))
if voz is not None: print('voz − fondo, por frase:', ' '.join(f'{l + 1}:{dB(voz[int(a * SR):int(b * SR)]) - dB(((MZ - voz[:, None]))[int(a * SR):int(b * SR)]):+.0f}' for l in range(len(V.LINES)) for a, b in [(V.T0[l], V.ult(l + 1))]))
if 'lista' in sys.argv: [print(f'{a:6.2f}  {n}') for a, n, g in sorted(EV) if not n.startswith('paso ')]
