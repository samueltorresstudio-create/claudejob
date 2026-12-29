#!/usr/bin/env python3
"""audio107.py — sonido del 107 «Los barrotes». python3 audio107.py SALIDA.wav [lista]
Todos los tiempos salen de video107.py/escenas107*.py: con voz107.json se recoloca solo. Los pasos y la brocha se leen de la propia animación.
Voz: si existen ../audio/voz107.wav y voz107.json, entra la voz del usuario; la música y los efectos bajan cuando habla. SINVOZ=1 la deja fuera; VOZ_WAV=otro.wav solo para pruebas de mezcla.
Sale SALIDA.wav (48 kHz, ya con su volumen final: al montar NO se le pasa loudnorm, que aplastaría el crac y el clonc) y SALIDA.json (lista de sonidos). PISTAS=1 guarda además las pistas sueltas para medir.
Sin soplidos en los movimientos de cámara (queja del 82) y sin golpecitos regulares (queja del 85)."""
import json, math, os, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
from scipy.ndimage import maximum_filter1d, minimum_filter1d, uniform_filter1d
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import video107 as V
T = V; OUT = sys.argv[1]; SR = 48000; TOT = V.TOT; COLA = 3.0; N = int(round(TOT * SR)); NB = N + int(COLA * SR); pi = math.pi
rng = np.random.default_rng(107); R = rng.uniform; Q = lambda t: math.ceil(t * 30 - 1e-6) / 30      # Q = primer fotograma en el que se ve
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
    if not np.isfinite(x).all(): sys.exit(f'SONIDO ROTO en {w:.2f}: {n}')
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
def dentro(t): return True      # todo es pasillo o sala; lo de la calle se pide aparte con VALLE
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
# ----- propios del 107 -----
def cacho(L, d):      # reparte sonidos sueltos [(segundo, señal, fuerza)] en una pista de d segundos
    o = np.zeros(len(tt(d)) + 1)
    for q, y, g in L: i = int(max(0, q) * SR); y = y[:max(0, len(o) - i)]; o[i:i + len(y)] += y * g
    return nor(o)
def hueco(f=430, c=.030): return cap(mod(f * R(.97, 1.03), (1, 1.52, 2.05, 2.9), .22, c, .7), rui(.05, 350, 1500, .0006, .013) * .55, rui(.012, 1500, 5000, .0003, .003) * .35)      # tubo de cáscara: «toc» corto, de caja vacía y sin nada de campana
def cascara(f=900, botes=3):      # trozo hueco que cae: da botecitos cada vez más juntos y se queda quieto
    L = []; q = 0; h = R(.09, .13)
    for k in range(botes): L.append((q, cap(hueco(f * R(.85, 1.25), R(.014, .022)), rui(.05, 1600, 7500, .0004, .009) * .5), .55 ** k * R(.8, 1))); q += h; h *= R(.52, .72)
    return cacho(L, q + .25)
def grieta(d, sube=1.3):      # crujido fino que va creciendo: chasquidos sueltos, cada vez más y más gordos
    L = []; q = 0
    while q < d - .02: u = q / d; L.append((q, cap(rui(.03, 1400 - 500 * u, R(5000, 10000), .0003, .004 + .006 * u), mod(R(900, 2300) * (1 - .35 * u), MADERA, .05, .007) * .5), R(.25, 1) * (.15 + .85 * u ** sube))); q += rng.exponential(1 / (14 + 60 * u)) + .003
    return cacho(L, d + .05)
def galleta(gordo=1.): return cap(rui(.035, 900, 11000, .0002, .008) * 1.1, tarde(rui(.05, 700, 7000, .0003, .012), .016) * .75, tarde(crac(6, .09, 520), .010) * .7, mod(300, (1, 1.52, 2.05), .16, .028) * .7, bar(330, 95, .12, .035) * .7 * gordo)      # ¡crac! seco: dos chasquidos pegados y el tubo que se abre
MEDIO = 1.0
def macizo(d=2.2):      # hierro DE VERDAD: grande y grave, con un golpe metálico medio (parciales sin armonía, cola larga) para que en el móvil también se note
    gra = cap(bar(120, 47, .55, .16) * 1.1, nor(sum(mod(f, (1, 1.47, 2.09, 2.56, 3.9, 5.3), d, c, .78) * g for f, c, g in ((98, .75, 1), (151, .55, .9), (233, .50, 1.)))) * 1.15, bum(.7, 90, 36, .18) * .5); x = tt(d)
    med = nor(sum(g * np.sin(2 * pi * f * x + .3) * np.exp(-x / c) for f, c, g in ((317, .85, 1.), (463, .72, .9), (618, .60, .62), (839, .46, .42), (1127, .34, .28), (1466, .24, .18)))) * np.minimum(1, x / .0006)
    return cap(gra, med * MEDIO, rui(.05, 700, 6000, .0004, .014) * .8)
def reja_vibra(d=.7): return nor(sum(mod(f * R(.98, 1.02), HIERRO, d, .16, .6) for f in (196, 247, 311)))
def coc(f=520, d=.075, sube=.86): return cap(boca(curva([f * .9, f * 1.12, f * sube], d), ((980, 1), (1750, .8), (3100, .35)), d, .004, .35), rui(.03, 1200, 5000, .001, .008) * .25)
def cacareo(n=3, f=500, remate=1):      # co-co-coc… ¡coooc!: la misma gallina siempre, cada vez dicho distinto
    L = []; q = 0
    for _ in range(n): L.append((q, coc(f * R(.92, 1.08), R(.055, .080)), R(.5, .8))); q += R(.085, .15)
    if remate: L.append((q, coc(f * 1.38, .19, .74), 1.))
    return cacho(L, q + .24)
def plumas(d=.35, n=6): return cacho([(R(0, d), rui(R(.05, .09), 350, 3600, .018, .02), R(.4, 1)) for _ in range(n)], d + .12)
def frie(d, am):      # huevo en la sartén: chisporroteo continuo con estallidos sueltos
    x = tt(d); n = len(x); y = nor(banda(rng.standard_normal(n), 2600, 11000)) * (.55 + .45 * np.abs(nor(banda(rng.standard_normal(n), 8, 60)))); L = []; q = 0
    while q < d - .03: L.append((q, rui(.014, 2500, R(7000, 13000), .0003, .003), R(.2, 1))); q += rng.exponential(.022)
    return nor((y * .55 + cacho(L, d)[:n]) * np.interp(x, np.linspace(0, d, len(am)), am))
def lata(f=760): return cap(mod(f * R(.93, 1.07), (1, 1.41, 2.18, 3.06, 4.4), .34, .055, .75), rui(.03, 1200, 8000, .0004, .007) * .55, bar(260, 130, .06, .02) * .4)      # bote vacío
def asa(n=4, d=.4): return cacho([(R(0, d), mod(R(1500, 2900), HIERRO, .12, .020), R(.25, .9)) for _ in range(n)], d + .15)
def rasca(d, f=1150):      # cuchara que rasca hierro: engancha y suelta, con el barrote sonando debajo
    x = tt(d); y = nor(banda(rng.standard_normal(len(x)), 900, 6500)); g = np.abs(banda(rng.standard_normal(len(x)), 40, 190)); y = y * (.25 + g / g.max()); r = sum(nor(banda(y, f * k * .975, f * k * 1.025)) * a for k, a in ((1, 1), (1.83, .7), (2.71, .5))); return nor((nor(y) * .8 + nor(r) * .8) * np.sin(pi * np.clip(x / d, 0, 1)) ** .45)
def mazo(): return cap(mod(340 * R(.97, 1.03), MADERA, .3, .05, .6) * .8, mod(210 * R(.97, 1.03), MADERA, .4, .07, .65), bar(170, 62, .20, .05) * .9, rui(.03, 900, 6000, .0003, .007) * .7, tarde(mod(118, MADERA, .4, .10) * .35, .004))
def goma(d): return cap(chirrido(d, 190, 460) * .55, cacho([(d * R(.05, 1) ** .7, cap(rui(.03, 500, 3200, .003, .008), gota(R(300, 520)) * .4), R(.3, 1)) for _ in range(16)], d))      # pintura que tira: se estira y va soltando hilos
def pisa_trozos(): return cap(crac(5, .10, R(500, 800)), rui(.09, 900, 6000, .004, .025) * .4)
def bisagra(d): return cap(lamento(d, 118, 176) * .8, retumbo(d, 45, 170, .3) * .45, tarde(chirrido(d * .5, 390, 520) * .22, d * .15))
def paso(sue):
    if sue == 'pies': return cap(rui(.05, 260, 2300, .001, .015), bar(R(170, 210), 85, .06, .020) * .7)      # descalzo
    if sue == 'fino': return cap(rui(.02, 1500, 7000, .0004, .006), mod(R(700, 860), (1, 1.7, 2.9), .06, .012) * .45, bar(R(190, 230), 100, .06, .018) * .6)      # zapato del alcaide
    if sue == 'acera': return cap(rui(.06, 500, 3800, .002, .018), bar(R(140, 180), 75, .07, .022) * .6)
    return cap(rui(.04, 700, 4200, .0008, .012), mod(R(300, 390), (1, 1.7, 2.9), .07, .016) * .35, bar(R(150, 195), 72, .09, .028))      # bota
FUERTE = []      # (segundo, cuánto dura, k): ahí el efecto se agacha menos ante la voz
def fuerte(w, d, k): FUERTE.append((w, d, k))
def en(t, x, y=1.2, z=0.): return donde(t, [x, y, z])
# ================= 0 · lo que ya sabe la animación: pasos =================
LOG, _a = {}, [None, 0]; _anda, _pj = V.anda, V.pj
def anda2(who, d, v, vx, A=150, B=120, cru=1): _a[0] = (who, d * .55 / (2 * A * V.MD[who][0] / 1700), v); return _anda(who, d, v, vx, A, B, cru)
def pj2(s, who, id, foot, K, legs=None, air=0, **ex):
    c = _pj(s, who, id, foot, K, legs=legs, air=air, **ex)
    if _a[0] and _a[0][0] == who and legs is not None: LOG.setdefault(id, []).append((s.t, _a[0][1], _a[0][2], V.P3(c['foot'])))
    _a[0] = None; return c
V.anda, V.pj = anda2, pj2; FR = [V.estado(i) for i in range(V.NF)]; V.anda, V.pj = _anda, _pj
PESO = dict(pr=.62, g1=1.35, g2=.85, gv=.95, al=1.1); SUE = dict(pr='pies', al='fino'); npas = 0; ULT = {}; GLOB = []
CALLA_PASOS = [(T.T_RAC[0] - .06, T.T_V7), (T.T_BA8 + .1, T.T_PAR), (T.T_BA10, T.T_CRAC + .5)]      # donde manda otra cosa, ni una pisada
for id, L in LOG.items():
    for (t0, p0, v0, _), (t1, p1, v1, P) in zip(L, L[1:]):
        if t1 - t0 > .05 or abs(p1 - p0) > .6 or any(a < t1 < b for a, b in CALLA_PASOS): continue
        for k in (0, .5):
            if math.floor(p1 + k) != math.floor(p0 + k) and max(v0, v1) > .4:
                if fuera_de_plano(P, t1): continue
                q = V.pr(V.cam_t(t1), P); ca = P[0] < -14.05; g = .10 * PESO.get(id[:2], .8) * min(1.5, max(.3, 4.2 / q[2])) * min(1.4, .75 + .12 * max(v0, v1)) * R(.62, 1.2)
                if t1 - ULT.get(id, -9) < .13 or any(abs(t1 - u) < .045 for u in GLOB): continue
                ULT[id] = t1; GLOB.append(t1); A(paso('acera' if ca else SUE.get(id[:2], 'bota')), Q(t1) + R(0, .012), g, donde(t1, P), .10 if ca else .22, VALLE if ca else SALA, n='paso ' + id); npas += 1
def brocha(a, b, g, vel, pan, nom): d = b - a; ponv(arrastre(vel, d, 420, 3600), a, g, pan, .10, nom)      # espesa: más grave que la del 106
def vel(f, a, b): return np.abs(np.gradient(muestras(f, a, b))) + 1e-6
# ================= 1 · PINTA EL BARROTE =================
fin = T.T_MAN + .62; p0 = en(.5, T.BX[0]); v = vel(T.trazo1, 0, fin); v = .35 + .65 * v / v.max(); brocha(0, fin, .27, v, [p0, p0], 'brocha espesa que baja por el barrote'); A(chof(.30, .3), .02, .07, p0, .12, n='la pintura chorrea')
A(cap(pega(), chof(.16, .15) * .4), Q(fin + .02), .13, p0, .15, n='despega la brocha')
for q, g in ((.92, .07), (2.06, .06), (2.98, .085), (3.62, .055), (4.36, .06), (5.06, .075)): A(gota(R(620, 1150)), q + R(-.05, .05), g, p0 + R(-.1, .1), .35, n='gotea' if q < 1 else None)
REP = [(3.20, 1.50), (3.50, 1.44), (4.10, 1.16), (4.60, .98), (4.92, .90)]      # el repaso: la misma curva que «yr» en f1_preso (allí va escrita a mano; si cambia, cambiar aquí)
v = vel(lambda t: T.kl(t, REP), 3.20, 4.94); v = .35 + .65 * v / v.max(); brocha(3.20, 4.94, .24, v, [p0, p0], 'repasa el barrote: otro roce largo y tranquilo')
# ================= 2 · EL GUARDIA SE PEGA =================
w = Q(T.T_APO); p = en(w, -.42); A(cap(chof(.26, .7), tela(.12) * .5, bar(130, 58, .14, .05) * .8), w, .34, p, .2, n='apoya la espalda: ¡chof!'); A(reja_vibra(), w + .02, .10, p, .3, n='la reja vibra'); fuerte(w, .12, .8)
brocha(T.T_V2 + .85, T.T_POP - .40, .07, [.5, .9, .7, 1, .6], [en(w, T.BX[4])] * 2, 'él sigue pintando al lado')
a, b = T.T_APO + .34, T.T_POP - .58; x = tt(b - a); y = arrastre(muestras(lambda t: .25 + abs(math.cos(t * 15)), a, b), b - a, 240, 2300) * np.sin(pi * np.clip(x / (b - a), 0, 1)) ** .4; A(cap(y, tarde(pega() * .35, .13), tarde(pega() * .5, .31)), a, .24, p, .15, n='se frota la espalda: roce pegajoso')
a = T.T_REJ + .06; w = Q(T.T_POP); A(goma(w - a), a, .32, p, .12, n='tira y no se despega: goma que se estira'); A(cap(pega(), bar(210, 760, .07, .025, 2), tarde(chof(.30, .5), .02) * .8), w, .46, p, .22, n='¡pop!, se despega'); fuerte(a, w - a + .16, .55)
for d_ in (.12, .19, .30, .37): A(pega(), w + d_ + R(-.015, .015), .08 * R(.7, 1.2), p, .1, n='se rompen los hilos de pintura' if d_ == .12 else None)
A(ruido_gotas(6, .26, 500, 1300), w + .46, .12, p, .25, n='gotas al suelo')
# ================= 3 · LA RISA (ya va en la voz) =================
w = Q(T.T_RIS + .43); A(cap(rui(.05, 500, 3800, .0005, .013), bar(170, 80, .07, .025) * .8), w, .22, .25, .18, n='palmada en el muslo'); A(tela(.16), T.T_V3 + .02, .05, .2, .1, n='le señala la espalda')
for q in (T.T_V3 + .34, T.T_ANO + .34): A(tela(.22, 250, 2200), q, .06, -.1, .1, n='se retuerce para verse la espalda' if q < T.T_ANO else None)
# ================= 4 · EL JUICIO =================
A(cap(chirrido(.30, 260, 340) * .5, tarde(clic(520) * .5, .02), retumbo(.30, 90, 400, .5) * .3), T.T_F3 + .02, .11, -.2, .25, n='puerta de madera del juicio')
w = Q(T.T_VEI - .05); p = en(w, -2.8, 1.45, -3.6); A(mazo(), w, .75, p, .35, n='¡mazazo!: veinte'); fuerte(w, .09, .75); A(mazo(), Q(T.T_VEI + .25), .13, p, .3, n='segundo golpecito del mazo')
A(cacareo(1, 520, 1), T.tw(4, 'gallina', 0, True) + .02, .32, -.15, .2, n='la gallina protesta'); A(plumas(.30, 5), T.T_ERA - .06, .09, -.15, .12, n='se le agarra con las alas')
w = Q(T.T_SUY + .20); A(mazo(), w, .42, p, .35, n='¡mazazo! final'); fuerte(w, .08, .6)
# ================= 5 · EL DESPACHO =================
A(cacareo(1, 500, 0), T.T_QUE - .02, .07, .3, .15, n='la gallina, bajito'); A(cap(clic(1500) * .5, tela(.08)), T.T_PRU, .05, .3, .1, n='toca el cartelito'); A(tela(.20, 500, 4000), T.T_DES - .06, .05, -.3, .1, n='se frota las manos')
A(cacareo(1, 470, 0), T.tw(5, 'prueba', 0, True) + .02, .30, .3, .18, n='aprieta: «coc»')
pone = T.T_HUE - .22; cae = pone + .16; p = .3; A(cap(bar(300, 720, .07, .022, 2), rui(.03, 500, 2500, .001, .008) * .4), Q(pone), .20, p, .15, n='¡ploc!, pone el huevo'); w = Q(cae + .30)
A(cap(crac(3, .035, 1500), rui(.06, 300, 1500, .002, .02) * .6), w, .32, p, .12, n='el huevo se abre en la sartén'); fuerte(pone, .10, .6); fuerte(w, .10, .7); ponv(frie(T.T_V6 + .75 - w, [.5, 1, .9, .75, .8, .55, .25, 0]), w + .01, .26, [p, p, .1, -.4], .08, 'se fríe')
# ================= 6 · SIGUE PINTANDO, BOTES, RAC RAC RAC =================
for a, b, j in ((T.T_V6 - .20, T.T_PIN + .10, 1), (T.T_PIN + .50, T.T_NOC, 2)): brocha(a, b, .15, muestras(lambda t: .55 + .45 * math.sin(3.1 * t + 2 * math.sin(1.7 * t)), a, b), [en(b, T.BX[j])] * 2, 'pinta otro barrote')
for (a, j), f in zip(T.VUE, (610, 880, 720)):
    w = Q(a + .42); P = T.PIL[2 + j]; p = en(w, *P); A(fiu(.26, 420, 640), a + .06, .035, p, .05, n='vuela un bote vacío' if j == 0 else None); A(cap(lata(f), tarde(lata(f * 1.32) * R(.25, .5), R(.06, .11)), tarde(asa(3, .10) * .25, .05)), w, .24 * R(.85, 1.1), p, .25, n=f'bote {j + 1} a la pila')
for j, (q, d, f, g) in enumerate(zip(T.T_RAC, (.120, .085, .105), (1120, 1330, 990), (1., .78, .95))): A(cap(rasca(d, f), mod(f * .5, HIERRO, .16, .035) * .35), Q(q) + (0, .018, -.004)[j], .33 * g, en(q, .3, 1., -.8), .42, n=('RAC (cuchara en hierro)', 'rac', 'RAC')[j])
fuerte(T.T_RAC[0] - .04, T.T_RAC[2] - T.T_RAC[0] + .20, .12)
# ================= 7 · «RATONES» =================
for q, d_, f0, f1, g in ((.04, .26, 820, 1010, .13), (.41, .31, 960, 790, .11)): A(cap(chirrido(d_, f0, f1) * .5, asa(2, d_) * .3), T.T_V7 + q, g, -.2, .25, n='se balancea el farol y chirría' if q < .1 else None)      # va y viene con la mano, cada vez distinto
A(cap(tela(.20, 220, 2400), rui(.10, 900, 4500, .03, .03) * .3), T.T_DIC, .13, -.15, .12, n='se encoge de hombros: roce de capa')
A(cap(chirrido(.18, 900, 1080) * .5, asa(2, .12) * .5), T.T_DIC - .13, .11, -.2, .25, n='chirría el farol'); w = Q(T.T_V8 + .20); A(cap(hierro(540, .3, .06), clic(700) * .5, bar(170, 90, .06, .02) * .6), w, .17, 0, .22, n='deja el farol en el suelo')
# ================= 8 · A UN MILÍMETRO =================
A(tela(.16), T.T_EST - .06, .06, -.3, .1, n='estira el dedo'); w = Q(T.T_PAR); A(cap(rui(.045, 700, 5200, .0004, .011), rui(.09, 260, 1300, .001, .025) * .7, bar(200, 85, .09, .03) * .9), w, .52, -.1, .25, n='¡zas!, le agarra la muñeca'); fuerte(w, .09, .6)
A(tela(.30, 260, 2400), Q(T.T_PAR) + .07, .09, -.25, .1, n='susto: tira de la manga'); A(tela(.22, 500, 3800), T.T_TRA + .12, .06, -.3, .1, n='se mira el traje'); A(tela(.14, 700, 5000), T.T_BLA + .16, .06, -.3, .1, n='se sacude la solapa')
# ================= 10 · MOMENTO ESPECIAL: EL BARROTE DE GALLETA =================
p = en(T.T_AGA, T.BX[2], 1.3)
for q, f, g in ((T.T_AGA, 405, .50), (T.T_AGA + .44, 372, .56)): w = Q(q); A(cap(hueco(f, .036), hueco(f * 1.5, .02) * .3), w, g, p, .34, n='«toc»: suena a HUECO'); fuerte(w - .01, .13, .45)
A(cap(tela(.07), hueco(330, .02) * .6), Q(T.T_BA10 - .02), .20, p, .15, n='lo agarra'); C = Q(T.T_CRAC); a = T.tw(10, 'barrote', 0, True) + .01
A(grieta(C - .07 - a), a, .52, p, .2, n='la grieta sube'); fuerte(a, C - a - .05, .55); A(retumbo(C - .07 - a, 60, 260, 1.8), a, .10, p, .05)
A(cap(galleta(), tarde(grieta(.22, .2)[::-1] * .35, .03)), C, .95, p, .20, n='¡CRAC!, se parte'); fuerte(C - .02, .13, .25)
for j, (d_, f, x) in enumerate(((.58, 620, -.34), (.72, 480, 0), (.95, 760, .34))):      # tres barrotes al suelo: cáscara, nada de campana
    w = C + d_ - .03; q = en(w, T.BX[2] + x, .1, .8); A(cap(cascara(f, 4), bar(190, 90, .07, .02) * .3), w, (.46, .42, .40)[j], q, .28, n=f'cae el barrote {j + 1}: cáscara hueca'); fuerte(w, .10, .55)
    A(cascara(f * R(1.7, 2.3), 3), w + R(.05, .12), .16, -q, .25); A(cascara(f * R(2.2, 3.), 2), w + R(.16, .26), .09, q * .5, .25)
A(rui(1.1, 500, 4200, .12, .40), C + .10, .055, 0, .25, n='polvo'); w = Q(T.T_GLL + .26); A(cap(rui(.030, 1300, 10000, .0002, .006), tarde(rui(.05, 1100, 8000, .0003, .010), .022) * .7, tarde(crac(4, .07, 900), .012) * .6, bar(420, 190, .05, .015) * .35), w, .50, .15, .12, n='¡ñac!, muerde el trozo'); fuerte(w, .08, .6); A(cacho([(R(0, .34), rui(.02, 2200, 9000, .0003, .004), R(.3, 1)) for _ in range(9)], .4), w + .05, .10, .2, .2, n='migas')
A(cascara(1250, 3), T.T_F10 + .05, .15, -.35, .3, n='el último trocito')
# ================= 11 · POR QUÉ: LA CUCHARA Y LA BROCHA =================
p = en(T.T_RAS, T.BX[2])
for k, (a, d_) in enumerate(T.RSC): q = T.T_RS0 + a; u = .13 + .25 * d_; A(cap(rasca(u, R(980, 1240)), tarde(rasca(.12, R(1250, 1450)) * .22, u + .02)), q, .06 + 1.15 * d_, p, .30, n='rasca el hierro con la cuchara (siete pasadas desiguales)' if k == 0 else None)      # baja con fuerza y vuelve floja, a la prisa que lleva la mano en la animación
A(ruido_gotas(11, T.RSC[-1][0], 3400, 6000), T.T_RS0 + .2, .045, p, .2, n='limaduras')
A(tela(.22), T.T_CAD - .38, .07, p, .1, n='se agacha'); A(cap(clic(1500), mod(1500, HIERRO, .15, .03) * .5), T.T_CAD - .24, .08, p, .2, n='deja la cuchara'); A(cap(chof(.18, .25), lata(900) * .22), T.T_CAD - .16, .15, p, .15, n='moja la brocha'); a, b = T.T_TP0, T.T_TP1; v = vel(T.tapa, a, b); v = .3 + .7 * v / v.max(); brocha(a, b, .22, v, [p, p], 'lo tapa con pintura')
for q in (.75, 1.33, 2.10): A(gota(R(600, 1050)), a + q, .06, p + R(-.1, .1), .3, n='gotea' if q < 1 else None)
A(cap(lata(820) * .6, tela(.06)), T.T_V12 + .06, .08, p, .15, n='deja la brocha en el bote')
# ================= 12 · SE HIZO UNA DE PINTURA =================
A(cap(rui(.04, 500, 3000, .0006, .01), hierro(300, .3, .06) * .5), Q(T.T_V12 + .42), .16, 0, .2, n='agarra la reja con las dos manos')
for q, g in ((T.T_ABR, .20), (T.T_ABR + .38, .15)): A(cap(hierro(150, .8, .16), reja_vibra(.6) * .5, bar(130, 60, .10, .03) * .5), Q(q) + .01, g, 0, .3, n='tira: hierro que no cede' if q == T.T_ABR else None)
w = Q(T.T_ROT); A(hueco(420, .03), w - .12, .20, 0, .25, n='un toque'); A(cap(galleta(.7), tarde(crac(6, .16, 700) * .4, .05)), w, .55, 0, .22, n='crac: la de pintura cae'); fuerte(w - .02, .10, .5)
for d_, f, g in ((.58, 700, .26), (.74, 520, .24), (.93, 850, .20)): A(cascara(f, 3), w + d_ * .8, g, R(-.4, .4), .28, n='trozos huecos al suelo' if d_ == .58 else None)
for q in (.74, 1.12): A(pisa_trozos(), w + q, .13, 0, .15, n='pisa los trozos' if q < 1 else None)
# ================= 13 · CLONC =================
G = Q(T.T_GOL); A(tela(.25), T.T_F12 + .02, .06, 0, .1, n='sale corriendo'); y = macizo(); h1 = T.tw(13, 'hierro', 0, True) - G; agu = sosfilt(butter(2, 250, 'high', fs=SR, output='sos'), y); y = y - agu + agu * np.interp(tt(2.2)[:len(y)], [0, .06, .12, h1, h1 + .10], [1, 1, .42, .42, 1]); A(y, G, .80, -.15, .50, n='¡CLONC!, hierro de verdad'); A(cap(bar(150, 60, .16, .05), rui(.09, 200, 1500, .002, .03)), G, .40, -.1, .1); fuerte(G - .01, .16, .15); fuerte(G + .12, .50, 1.)      # el golpe entra entero y la cola se agacha del todo (lo agudo, más) para dejar libre «hierro»; luego vuelve
w = Q(T.T_GOL + .46); p = en(w, -12.97, .1, 1.1); A(cap(paso('pies'), tarde(paso('pies') * .85, .034), bar(120, 62, .08, .025) * .5), w, .30, p, .25, n='rebota y aterriza descalzo'); A(boing(250, 170, .30, 13), w + .13, .030, 0, .12, n='mareado'); A(boing(205, 150, .34, 9), w + .56, .024, .1, .12); a = T.T_SUE
for q, n_, d_, g in ((a, 4, .16, .20), (a + .31, 6, .26, .17), (a + .74, 3, .12, .14), (T.T_F13 + .03, 9, .28, .30)): A(cap(llaves(n_, d_), asa(3, d_) * .3), q, g, .35, .45, n='suenan unas llaves' if q == a else 'las llaves, más cerca' if n_ == 9 else None)
fuerte(a, .20, .4); fuerte(a + .31, .20, .6)
# ================= 14–15 · EL VIEJO Y AQUEL DÍA =================
w = T.T_V14 + .20; A(cap(llaves(7, .22), asa(3, .2) * .3), w, .20, .3, .25, n='el viejo enseña las llaves'); A(cap(llaves(3, .10)), T.T_LL0 + .07, .16, .25, .25, n='se las cuelga del cinto')

for k, (a, b) in enumerate(((T.T_C1 + .22, T.T_C1 + .58), (T.T_C1 + .72, T.T_P15 + .18))): x = tt(b - a); y = nor(banda(rng.standard_normal(len(x)), 1500, 6200)) * (.5 + .5 * np.abs(nor(banda(rng.standard_normal(len(x)), 12, 50)))); A((y + chirrido(b - a, 1250, 1500)[:len(y)] * .25) * np.clip(np.sin(pi * x / x[-1]), 0, 1) ** .5, a, .16, -.1, .12, n='el dedo pasa por la pintura: seca' if k == 0 else None)
A(rui(.10, 1800, 6000, .03, .02), T.T_SEC - .18, .06, -.1, .1, n='se frota el dedo: limpio')
# ================= 16–17 · LE ABRE =================
A(llaves(3, .10), T.T_LL2, .10, -.2, .2, n='se cuelga las llaves'); A(cap(clic(700), llaves(2, .06) * .5, hierro(380, .2, .04) * .6), Q(T.T_LL1), .20, -.3, .3, n='coge las llaves'); A(cap(clic(1250), hierro(620, .15, .03) * .6), Q(T.T_LL1 + .10), .22, -.3, .28, n='la llave encaja'); A(cacho([(q, clic(R(900, 1300)), g) for q, g in ((0, .5), (.031, .7), (.052, .45), (.083, .9))], .14), T.T_LL1 + .22, .15, -.3, .25, n='gira'); w = Q(T.T_LL1 + .32); A(cap(hierro(120, .7, .16), hierro(260, .3, .06) * .6, clic(480) * .8, bar(140, 52, .16, .05), tarde(clic(620) * .5, .07)), w, .55, -.3, .45, n='¡clac!, cerrojo'); fuerte(w, .09, .6)
a = T.T_AB16 + .16; ponv(bisagra(.95), a, .30, [-.35, -.15], .35, 'la puerta pesada se abre'); A(cap(bar(95, 45, .3, .1), hierro(105, .6, .14) * .4), Q(a + .92), .22, -.3, .4, n='la hoja llega al tope')
A(tela(.24, 200, 2600), T.T_DEV - .04, .08, .25, .1, n='abre la capa'); A(cacareo(1, 480, 0), T.T_G16 - .30, .12, .25, .12, n='la gallina cacarea al salir de la capa'); e = T.T_DEV + .95; A(plumas(.30, 6), e - .22, .10, .05, .1, n='plumas'); A(cacareo(2, 520, 1), T.T_F16 + .03, .36, 0, .2, n='la gallina, contenta: «co-co-cooc»')
A(tela(.18), e + .04, .06, 0, .1, n='la abraza'); A(cacareo(1, 450, 1), T.T_F17 + .05, .20, -.4, .18, VALLE, n='cacareo seco, ya desde la calle')
# ================= 18 · EL ALCAIDE SE QUEDA CON LA REJA EN LA MANO =================
A(cap(hierro(410, .3, .07), clic(900) * .4), T.T_V18 + .20, .06, -.3, .2, n='la sartén en la mano'); w = Q(T.T_AG18 + .06); A(cap(hueco(350, .03), tela(.08) * .5), w, .30, .1, .22, n='agarra la reja: suena hueca'); fuerte(w, .10, .7)
a = T.tw(18, 'reja', 0, True) + .02; D = Q(T.T_DER);
for a, b, g, f, nm in ((T.T_RE18 + .10, T.T_RE18 + .43, .26, 300, 'primer tirón: la reja cruje'), (T.T_RE18 + .56, D - .02, .55, 250, 'segundo tirón, más fuerte: el crujido crece')): A(cap(grieta(b - a, 1.1), chirrido(b - a, f, f * 1.35) * .30, rui(b - a, 200, 900, (b - a) * .6, .1) * .25), a, g, .05, .2, n=nm)
A(tela(.14), T.T_RE18 + .08, .07, .05, .1); A(tela(.18), T.T_RE18 + .54, .09, .05, .1)
A(cap(galleta(), tarde(crac(9, .30, 480) * .5, .06)), D, .72, .1, .22, n='¡crac!, la reja se deshace'); fuerte(D - .02, .12, .4)
for j in range(9): q = D + .30 + 1.02 * (j / 8) ** .85 + R(-.03, .03); A(cap(cascara(R(430, 1050), rng.integers(2, 5)), rui(.08, 500, 4000, .002, .025) * .25), q, .34 * R(.6, 1), .55 * (-1) ** j * R(.3, 1), .28, n='cáscaras huecas por el suelo' if j == 0 else None)
A(rui(1.3, 450, 3800, .15, .45), D + .15, .06, 0, .25, n='polvo'); A(cascara(1050, 5), T.T_F18 + .05, .22, .4, .35, n='el último cacho da botes en el silencio'); A(cap(bar(170, 90, .06, .02), hueco(300, .02) * .4), T.T_MA18 + .02, .07, .1, .1, n='mira el trozo')
# ================= 19 · TODA LA CÁRCEL PIDE PINTURA =================
for j, ((x, c_, d_, op, y0), f) in enumerate(zip(T.CEL, (690, 930, 780, 1040))):
    w = Q(T.T_V19 + .16 + d_); p = max(-.6, min(.6, en(w, x + .4, 1.1, .3) or (.35, -.35, .2, .45)[j])); A(cap(lata(f), tarde(asa(5, .22) * .45, .03), tarde(lata(f * 1.2) * .3, R(.09, .15))), w, .36 * R(.85, 1.1), p, .28, n=f'sale el bote vacío {j + 1}')
for q in (T.T_CAR + .52, T.T_P19 + .16, T.T_FIN + .06, T.T_FIN + .33): A(cap(lata(R(620, 1050)), asa(4, .15) * .5), q + R(-.02, .02), .13 * R(.7, 1.1), R(-.5, .5), .28, n='sacuden los botes' if q < T.T_P19 else None)
risa(T.T_FIN - .08, TOT - .02, 128, .20, -.35, O_, .19, 'se ríen todos (tuba y clarinete)'); risa(T.T_FIN + .02, TOT - .02, 226, .16, .35, A_, .17)
# ================= AMBIENTE: pasillo de día y de noche, sala del juicio y la calle por la puerta abierta =================
nf = V.NF + 1; tf = np.arange(nf) / 30; ult_ = lambda i: FR[min(i, V.NF - 1)]; hor = np.array([ult_(i)['hora'] % 24 for i in range(nf)]); noc = np.array([1. if h > 20 or h < 5.2 else 0. for h in hor]); cal = np.array([float(ult_(i).get('calle') or 0) for i in range(nf)]) * np.interp(tf, [T.T_F17, T.T_V18 + .5], [1, 0]); jui = np.interp(tf, [T.T_F3, T.T_V4 + .1, T.T_F4, T.T_V5 + .3], [0, 1, 1, 0]); X = np.arange(NB) / SR; sua = lambda v: np.interp(X, tf, uniform_filter1d(np.asarray(v, float), 5))
baja = 1 - .6 * np.interp(tf, [T.T_BA8 - .2, T.T_BA8 + .2, T.T_PAR, T.T_PAR + .3], [0, 1, 1, 0])      # el dedo a un milímetro: baja hasta el aire del pasillo
def suma(x, lv, desf=211): AMB[:, 0] += x * lv; AMB[:, 1] += np.roll(x, desf) * lv
suma(nor(banda(rng.standard_normal(NB), 70, 420)), sua((.75 + .25 * np.sin(tf * .8)) * baja) * .016, 3000); suma(nor(banda(rng.standard_normal(NB), 90, 520)), sua(cal) * .012, 1700); suma(nor(banda(rng.standard_normal(NB), 500, 2200)), sua(cal * (.6 + .4 * np.sin(tf * 1.3 + 1))) * .004, 1700)
for f0, f1 in ((210, 420), (380, 760), (640, 1150)): suma(nor(banda(rng.standard_normal(NB), f0, f1)) * (.3 + .7 * np.interp(X, np.arange(0, TOT + COLA + .3, .21), R(0, 1, int((TOT + COLA + .3) / .21) + 2)[:len(np.arange(0, TOT + COLA + .3, .21))])), sua(jui) * .013, 2600)      # murmullo del público, sin palabras
q = .1
while q < TOT:
    i = min(nf - 1, int(q * 30)); al_ = max(cal[i] * 1.6, .28 if T.T_V18 < q or q < T.T_F3 else .16)
    if noc[i] < .5 or cal[i] > .3:
        f = R(2600, 4300); p = R(-.8, .8) if cal[i] < .3 else R(-.8, 0)
        for k in range(rng.integers(2, 5)): y = np.sin(2 * pi * np.cumsum(np.linspace(f, f * R(1.1, 1.4), len(tt(.06)))) / SR) * np.sin(pi * tt(.06) / .06); pon(AMB, y, q + .085 * k + R(0, .02), .016 * al_ * R(.5, 1), p); f *= R(.92, 1.1)
    else: y = np.sin(2 * pi * R(4200, 4900) * tt(.03)) * np.sin(pi * tt(.03) / .03); [pon(AMB, y, q + .043 * k + R(0, .012), .010 * R(.6, 1), R(-.7, .7)) for k in range(3)]
    q += R(.5, 1.6) * (.45 if cal[i] > .3 else 1)
EV += [(round(T.T_F3 + .05, 2), 'murmullo de la sala (ambiente)', .01), (round(T.T_NOC + .4, 2), 'grillos (ambiente)', .01), (round(T.T_AB16 + .3, 2), 'pájaros del amanecer (ambiente)', .03)]
# ================= MÚSICA: «habanera de la lata» (guitarra, contrabajo, marimba, acordeón y fagot), en sol menor y con un arreglo por sitio =================
BRILLO = .28; B = .56; NT = lambda s, b=196.0: b * 2 ** (s / 12); _PK = {}
def pizz(f, d=.42):
    k = (round(f, 1), d)
    if k not in _PK:
        p = max(2, int(SR / f)); n = int(d * SR); buf = np.random.default_rng(int(f * 10)).uniform(-1, 1, p); buf = np.convolve(buf, [.25, .5, .25], 'same'); o = np.zeros(n + p); o[:p] = buf; dm = .994
        for i in range(p, n, p): prev = o[i - p:i]; o[i:i + p] = (dm * .5 * (prev + np.roll(prev, 1)))[:len(o[i:i + p])]
        _PK[k] = nor(o[:n]) * np.clip((d - tt(d)[:n]) / .05, 0, 1) * np.minimum(1, tt(d)[:n] / .002)
    return _PK[k]
def contra(f, d=.46): x = tt(d); return (np.sin(2 * pi * f * x) + .75 * np.sin(4 * pi * f * x) * np.exp(-x * 3) + .5 * np.sin(6 * pi * f * x) * np.exp(-x * 5) + .3 * np.sin(8 * pi * f * x) * np.exp(-x * 9)) * np.exp(-x * 5) * np.minimum(1, x / .004) * np.clip((d - x) / .04, 0, 1) + .12 * rui(d, 700, 2600, .0005, .008)
def marimba(f, d=.6): x = tt(d); return (np.sin(2 * pi * f * x) * np.exp(-x * 7) + .30 * np.sin(2 * pi * 3.93 * f * x) * np.exp(-x * 26) + .10 * np.sin(2 * pi * 9.2 * f * x) * np.exp(-x * 60)) * np.minimum(1, x / .0015)
def celesta(f, d=1.0): x = tt(d); return (np.sin(2 * pi * f * x) + .28 * np.sin(4 * pi * f * x) + .14 * np.sin(2 * pi * 5.4 * f * x) * np.exp(-x * 18)) * np.exp(-x * 4.5) * np.minimum(1, x / .001)
def acordeon(f, d): x = tt(d); return sum(sum(np.sin(2 * pi * f * de * h * x + h * k) / h ** 1.15 for h in range(1, 9)) for k, de in enumerate((1, 1.006, .995))) / 3 * (1 + .10 * np.sin(2 * pi * 5.8 * x)) * np.minimum(1, x / .022) * np.clip((d - x) / .05, 0, 1)      # tres lengüetas un pelo desafinadas
def fagot(f, d): x = tt(d); return sum(math.exp(-((h * f - 480) / 330) ** 2) * np.sin(h * 2 * pi * f * x + h) + .22 / h * np.sin(h * 2 * pi * f * x) for h in range(1, 13)) * np.minimum(1, x / .016) * np.clip((d - x) / .05, 0, 1) * (1 - .25 * np.clip(x / .3, 0, 1))
def clar(f, d): x = tt(d); p = 2 * pi * np.cumsum(f * (1 + .004 * np.sin(2 * pi * 5.2 * x) * np.clip(x / .2, 0, 1))) / SR; return sum(np.sin(h * p) / h ** 1.25 for h in (1, 3, 5, 7)) * np.minimum(1, x / .018) * np.clip((d - x) / .04, 0, 1)
def arco(f, d, a=.10): x = tt(d); p = 2 * pi * np.cumsum(f * (1 + .005 * np.sin(2 * pi * 5.6 * x) * np.clip(x / .3, 0, 1))) / SR; return sum(np.sin(h * p + h * h) / h ** 1.4 for h in range(1, 8)) * np.clip(x / a, 0, 1) * np.clip((d - x) / min(.12, d / 3), 0, 1)
def bronce(f, d): x = tt(d); p = 2 * pi * f * x; return sum(np.sin(h * p) / h ** .9 * np.minimum(1, x / (.012 + .008 * h)) for h in range(1, 9)) * np.clip((d - x) / .06, 0, 1)
def timbal(f=98, d=.6): x = tt(d); return (np.sin(2 * pi * f * x) + .5 * np.sin(2 * pi * f * 1.5 * x) * np.exp(-x * 5) + .3 * np.sin(2 * pi * f * 2 * x) * np.exp(-x * 8)) * np.exp(-x * 5) * np.minimum(1, x / .002)
maraca = lambda: rui(.07, 4200, 11000, .018, .018); caja = lambda: cap(rui(.10, 1700, 8500, .001, .024), bar(230, 170, .07, .02) * .35)
# ocho compases: sol m · re7 · re7 · sol m · do m · sol m · re7 · sol m (0 = sol). Bajo de habanera: 1, 2 y medio, 3, 4
ACO = [(0, 3, 7), (2, 5, 11), (2, 5, 11), (0, 3, 7), (0, 5, 8), (0, 3, 7), (2, 5, 11), (0, 3, 7)]; BAJ = [(0, 7), (7, 2), (7, 2), (0, 7), (5, 0), (0, 7), (7, 2), (0, 7)]
MEL = [7, None, 8, 7, 3, None, 0, None, 2, None, 3, 2, -1, None, None, None, 5, None, 7, 5, 2, None, -1, None, 0, None, 2, 3, 7, None, None, None, 12, None, 10, 8, 5, None, 8, None, 10, None, 8, 7, 3, None, None, None, 8, None, 7, 5, 2, None, 5, -1, 0, None, None, 7, 0, None, None, None]
def musica(a, b, est, g=1., may=False, tr_=0, ori=None, bar0=0, n=None, B=B):      # ori = de dónde cuelga el compás (para enlazar el final con el principio)
    if b - a < .15: return
    may_ = lambda s: s + tr_ + (1 if may and s % 12 in (3, 8, 10) else 0); O = np.zeros((NB, 2)); ori = a if ori is None else ori; br = math.floor((a - ori) / (4 * B) + 1e-6)
    def P(x, w, v, p=0):
        if a - .01 <= w < b - .04: pon(O, x, w + (R(0, .009) if w > .01 else 0), v * R(.88, 1.08), p)
    while ori + br * 4 * B < b:
        t_ = ori + br * 4 * B; k8 = (br + bar0) % 8; ch = [may_(c) for c in ACO[k8]]; ra, qu = [may_(c) - 12 for c in BAJ[k8]]; m1 = MEL[k8 * 8:k8 * 8 + 8]; W = lambda k: t_ + k * B; dur = min(4 * B, b - t_)
        if est in ('taller', 'final', 'burla'):
            for k, s in ((0, ra), (1.5, qu), (2, ra + 12), (3, qu)): P(contra(NT(s), .5), W(k), .15 if k in (0, 2) else .11, -.05)
            for k in (.5, 1.5, 2.5, 3.5): [P(pizz(NT(c + 12), .30), W(k) + .012 * j, .045, .35 - .1 * j) for j, c in enumerate(ch)]
            for k in (0, .75, 1.5, 2.5, 3, 3.5): P(maraca(), W(k), .020 if k % 1 else .012, .3)
        if est == 'final': [P(bronce(NT(c), .16), W(k), .028, -.3) for c in ch for k in (0, 1.5)]; P(caja(), W(2), .035, .2); P(caja(), W(3.5), .022, .2)
        if est == 'juicio': [P(bronce(NT(s - (0 if k else 0)), .5), W(k), .085, -.1) for k, s in ((0, ra), (2, qu))]; P(timbal(NT(ra)), W(0), .12); P(timbal(NT(qu)), W(3), .07); [P(arco(NT(c), dur, .15), t_, .030, p) for c, p in zip(ch, (-.4, 0, .4))]
        if est == 'desayuno': [P(pizz(NT(s), .5), W(k), .15, -.2) for k, s in ((0, ra), (1.5, qu), (3, qu))]; [P(clar(NT(c + 12), .10), W(k), .025, .3) for k in (1, 2.5) for c in ch]
        if est == 'noche': P(contra(NT(ra), .7), W(0), .13); P(contra(NT(qu), .6), W(2.5), .07); [P(pizz(NT(c + 12), .6), W(1.5) + .05 * j, .055, .3 - .2 * j) for j, c in enumerate(ch)]
        if est in ('explica', 'amanecer'): P(contra(NT(ra), .7), W(0), .10); [P(pizz(NT(ch[j] + 12), .7), W(k / 2), .085 if k % 4 == 0 else .060, -.3 + .08 * k) for k, j in enumerate((0, 1, 2, 1, 2, 1, 2, 1))]; [P(arco(NT(c + (12 if est == 'amanecer' else 0)), dur, .25), t_, .034, p) for c, p in zip(ch, (-.4, 0, .4))]
        if est == 'recuerdo': [P(celesta(NT(ch[j] + 24), 1.2), W(k), .10, -.3 + .15 * k) for k, j in ((0, 0), (1, 1), (1.5, 2), (2.5, 1), (3, 2))]; [P(arco(NT(c + 12), dur, .15), t_, .022, p) for c, p in zip(ch, (-.4, 0, .4))]
        if est == 'corre':
            for k in range(8): P(contra(NT(ra if k % 4 < 2 else qu), .24), W(k / 2), .13 if k % 2 == 0 else .08, -.05); [P(pizz(NT(c + 12), .16), W(k / 2), .04, .35) for c in ch] if k % 2 else None
            P(caja(), W(1), .045, .2); P(caja(), W(2.75), .030, .2); P(caja(), W(3), .045, .2)
        if est == 'pompa': [P(bronce(NT(s), .20), W(k), .085, -.15) for k, s in ((0, ra), (2, qu))]; [P(clar(NT(c + 12), .09), W(k), .030, .3) for k in (1, 3, 3.5) for c in ch]; P(caja(), W(1), .025, .2); P(caja(), W(3), .025, .2)
        if est in ('taller', 'final', 'burla', 'desayuno', 'noche', 'pompa', 'corre'): [P(arco(NT(c + 12), dur, .12), t_, .012, p) for c, p in zip(ch, (-.4, 0, .4))]      # colchón: que no queden agujeros entre notas
        for k, nt in enumerate(m1):
            if nt is None: continue
            f = NT(may_(nt)); L_ = next((j for j in range(1, 8 - k) if m1[k + j] is not None), 8 - k); d = min(1.1, L_ * B / 2 * .88); w = W(k / 2)
            if est in ('taller', 'final'): P(acordeon(f * 2, d), w, .095, .12); P(marimba(f * 2), w, .085, -.2); est == 'final' and P(clar(f * 4, d), w, .035, .25)
            elif est == 'burla': P(fagot(f, min(d, .26)), w, .120, -.12); P(marimba(f * 4, .4), w, .060, .25)
            elif est == 'juicio': P(fagot(f, d), w, .110, .1)
            elif est == 'desayuno': P(marimba(f * 2), w, .130, -.1); P(clar(f * 2, min(d, .22)), w, .050, .15)
            elif est == 'noche' and k % 2 == 0: P(marimba(f * 2, .8), w, .110, .1); P(fagot(f, min(d, .3)), w, .035, -.1)
            elif est == 'explica' and k % 2 == 0: P(acordeon(f * 2, min(1.1, d * 1.1)), w, .075, .1); P(marimba(f * 2, .8), w, .040, -.2)
            elif est == 'amanecer' and k % 2 == 0: P(clar(f * 2, d), w, .070, .1); P(celesta(f * 4, 1.), w, .035, -.2)
            elif est == 'recuerdo' and k % 4 == 0: P(clar(f * 2, d), w, .035, .1)
            elif est == 'corre': P(acordeon(f * 2, d * .7), w, .095, .1); P(marimba(f * 4, .3), w, .055, -.2)
            elif est == 'pompa': P(fagot(f, min(d, .24)), w, .120, .1); P(bronce(f * 2, min(d, .18)), w, .035, -.1)
        br += 1
    i, j = int(a * SR), int(b * SR); k = int(.09 * SR); O[j:j + k] *= np.linspace(1, 0, k)[:len(O[j:j + k]), None]
    if b < TOT - .01: O[j + k:] = 0
    r = math.sqrt((O[i:j] ** 2).mean()) + 1e-9; MUS[:] += O * (g / r); EV.append((round(a, 2), f'MÚSICA «{est}»{" mayor" if may else ""} hasta {b:.2f}' + (f': {n}' if n else ''), g))
def nota(f, w, g, d=1.0, ins=marimba, p=0): pon(MUS, ins(f, d), w, g, p)
def acorde(w, L, d, g, ins=arco, a=.05): [pon(MUS, ins(NT(c), d) if ins is not arco else arco(NT(c), d, a), w, g, -.5 + i / max(1, len(L) - 1)) for i, c in enumerate(L)]
def tenso(a, b, L, g, n, crece=1.5, tre=2.2):      # cuerdas que aprietan (temblor irregular)
    d = b - a; x = tt(d); EV.append((round(a, 2), f'MÚSICA cuerdas tensas hasta {b:.2f}: {n}', g))
    for i, c in enumerate(L): pon(MUS, arco(NT(c), d, .08) * (.25 + .75 * (x / d) ** crece) * (.7 + .3 * np.sin(2 * pi * np.cumsum(tre + 2.5 * np.sin(4.3 * x + i)) / SR)), a, g, -.5 + i / max(1, len(L) - 1))
musica(0, T.T_REJ + .02, 'taller', 1.0, ori=0, n='arranca con la imagen: tema de la brocha'); tenso(T.T_REJ + .04, Q(T.T_POP) - .03, (0, 1), .45, 'se ha quedado pegado', 1.2); musica(Q(T.T_POP) + .22, T.T_F3 + .03, 'burla', .85, True, bar0=4, n='las rayas en la espalda'); musica(T.T_F3 + .10, T.T_F4 + .10, 'juicio', .85, n='el juicio'); musica(T.T_V5 - .16, T.T_F5 + .10, 'desayuno', .9, True, n='desayuna sus huevos')
musica(T.T_V6 - .20, T.T_NOC + .05, 'taller', .9, bar0=4, n='sigue pintando'); musica(T.T_NOC + .12, T.T_RAC[0] - .10, 'noche', .65, n='anochece'); nota(NT(12), T.T_V7 + .02, .7, .8, pizz); musica(T.T_DIC - .16, T.T_EST + .05, 'noche', .98, bar0=3, n='«Ratones»')
tenso(T.T_EST + .06, T.T_BA8 + .06, (-5, 0, 6), .55, 'estira la mano', 1.2); tenso(T.T_BA8 + .10, Q(T.T_PAR) - .02, (23, 24), .70, 'a un milímetro: solo un hilo agudo', .8); nota(NT(-12), Q(T.T_PAR) + .01, 1.3, .6, contra); musica(T.T_PAR + .36, T.T_F9 + .06, 'noche', .7, bar0=2, n='el traje es blanco'); [nota(NT(c), T.T_F9 + .08 + q, 1.5, .5, pizz) for q, c in ((0, 12), (.13, 11), (.30, 7))]
musica(T.T_V10 - .04, T.T_AGA - .10, 'taller', .7, bar0=0, n='al año'); tenso(T.T_AGA - .06, C - .09, (-12, -5, 1), .85, 'la carga: aprieta hasta el crac', 1.6)
acorde(C + .10, (-12, 0, 4, 7), 1.35, .32, arco, .10); [nota(NT(c + 12), C + .16 + q, .62, .7, marimba, -.4 + .1 * k) for k, (q, c) in enumerate(((0, 19), (.10, 16), (.23, 12), (.34, 11), (.49, 7), (.61, 4), (.78, 0)))]; EV.append((round(C + .10, 2), 'MÚSICA acorde abierto y marimba que baja con los barrotes', .6)); [nota(NT(c), T.T_GLL + .28 + q, .8, .5, pizz) for q, c in ((0, 7), (.17, 12))]
musica(T.T_REB1 - .10, T.T_V12 - .04, 'explica', .85, n='la explicación: cuchara y brocha'); musica(T.T_V12, T.T_ROT - .14, 'explica', .95, bar0=4); musica(T.T_ROT + .10, T.T_F12 + .02, 'final', .8, True, bar0=0, n='se hizo una de pintura')
musica(T.T_F12 + .06, G - .03, 'corre', 1.0, n='corre', B=.36); tenso(G + .45, T.T_SUE - .02, (-12, -11), .75, 'esa sí es de hierro', .7); tenso(T.T_SUE, T.T_V14 - .02, (-12, -5, 1), .60, 'las llaves', 1.3)
acorde(T.T_V14 + .02, (-12, 0, 3, 7), T.T_C1 - T.T_V14 - .06, .85, arco, .10); nota(NT(12), T.T_VI14, .8, .8, pizz); nota(NT(7), T.T_VI14 + .22, .7, .8, pizz); EV.append((round(T.T_V14 + .02, 2), 'MÚSICA acorde: es el viejo', .5)); musica(T.T_C1 + .02, T.T_C2 - .02, 'recuerdo', .92, n='aquel día')
musica(T.T_C2 + .02, T.T_F17 + .06, 'amanecer', .9, True, bar0=0, n='le abre'); musica(T.T_F17 + .14, T.T_RE18 + .06, 'pompa', .85, True, bar0=0, n='el alcaide, tan contento'); tenso(T.T_RE18 + .10, D - .06, (11, 12), .70, 'cruje', 1.2)
[nota(NT(c + 12), D + .12 + q, .60, .7, marimba, .4 - .1 * k) for k, (q, c) in enumerate(((0, 15), (.11, 12), (.20, 8), (.36, 7), (.50, 3), (.64, 0)))]; acorde(D + .10, (-12, 0, 3), T.T_V19 - D - .16, .30, arco, .10); [pon(MUS, fagot(NT(c), d), w, .95, 0) for w, c, d in ((T.T_ELL + .02, 6, .22), (T.T_MA18 - .10, 5, .22), (T.T_MA18 + .18, 2, .55))]; EV.append((round(T.T_ELL, 2), 'MÚSICA fagot: tres notas que se caen', .9))
nb = math.ceil((TOT - T.T_V19 + .1) / (4 * B)); musica(T.T_V19 - .08, TOT, 'final', 1.0, True, ori=TOT - nb * 4 * B, bar0=-nb % 8, n='toda la cárcel; a compás con el fotograma 0')
# ================= SALAS =================
def moja(bus, ir): return np.stack([fftconvolve(bus[:, c], ir[:, c])[:NB] for c in (0, 1)], 1)
def eco(d, lo, hi, pre):
    n = int(d * SR); o = np.zeros((n, 2))
    for c in (0, 1): y = banda(rng.standard_normal(n), lo, hi) * np.exp(-tt(d)[:n] * 6.2 / d); y[:int(pre * SR)] = 0; o[:, c] = y / math.sqrt((y ** 2).sum())
    return o
i, n = int(C * SR), int(1.44 * SR); y = FX[i - 480:i + n].copy()[::-1]; n = int((T.T_REB1 - T.T_REB) * SR); xx = np.linspace(0, len(y) - 1, n); y = np.stack([np.interp(xx, np.arange(len(y)), y[:, c]) for c in (0, 1)], 1) * np.linspace(.6, 1, n)[:, None] * .85; j = int(Q(T.T_REB) * SR); FX[j:j + n] += y; SALA[j:j + n] += y * .2; x = tt(T.T_REB1 - T.T_REB); A(chirrido(T.T_REB1 - T.T_REB, 380, 1250) * .4 + nor(banda(rng.standard_normal(len(x)), 900, 5000)) * (x / x[-1]) * .3, Q(T.T_REB), .16, 0, .1); EV.append((round(Q(T.T_REB), 2), 'todo vuelve atrás: el crac y las cáscaras, al revés', .5))
FX += moja(SALA, eco(1.0, 220, 5200, .012)) * 1.25 + moja(VALLE, eco(1.3, 180, 4200, .030)) * 1.4
# ================= MEZCLA =================
def calla(X_, a, b, f=.012, k=0.): i, j, n = int(a * SR), int(b * SR), int(f * SR); X_[i:j] *= k; X_[i - n:i] *= np.linspace(1, k, n)[:, None]
for X_ in (FX, MUS, AMB): calla(X_, C - .045, C - .002)      # el vacío justo antes del crac
for X_ in (MUS,): calla(X_, T.T_RAC[0] - .02, T.T_RAC[2] + .11)      # rac, rac, rac: a solas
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
    for k in range(m): z += (on[min(m - 1, k + 8)] - z) * (.24 if on[min(m - 1, k + 8)] > z else .08); hab[k] = z      # baja 80 ms antes de que hable y vuelve despacio
    HA = np.interp(np.arange(N), np.arange(m) * h, hab); rv = math.sqrt((voz[np.abs(voz) > .01] ** 2).mean()); voz = np.tanh(voz / rv * .20)
    HF = HA.copy()
    for q, d_, k_ in FUERTE: i, j, n_ = int(q * SR), int((q + d_) * SR), int(.02 * SR); r_ = np.ones(N); r_[max(0, i):j] = k_; HF *= uniform_filter1d(r_, n_)      # lo que tiene que oírse sí o sí se agacha menos
    MUS -= (.35 * HA)[:, None] * np.stack([banda(MUS[:, c], 1000, 3300, 1) for c in (0, 1)], 1)
    MUS *= (1 - .55 * HA)[:, None]; FX *= (1 - .66 * HF)[:, None]; AMB *= (1 - .3 * HA)[:, None]      # música −7 dB, efectos −9 dB bajo la voz
def tono(x): x = sosfilt(butter(2, 28, 'high', fs=SR, output='sos'), x, axis=0); return x - .38 * sosfilt(butter(1, 95, 'low', fs=SR, output='sos'), x, axis=0) + .55 * sosfilt(butter(1, 2200, 'high', fs=SR, output='sos'), x, axis=0)      # pensado para el altavoz del móvil: menos bombo y más chasquido (comparado con el 82)
FX, MUS, AMB = tono(FX * (.62 if voz is None else .92)), tono(MUS * (1 if voz is None else 1.2)), tono(AMB * (1 if voz is None else 2.0)); FON = FX + MUS + AMB; VOZ = tono(np.repeat(voz[:, None], 2, 1)) if voz is not None else 0; MZ = FON + VOZ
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
if os.environ.get('PISTAS'): np.savez_compressed(os.path.splitext(OUT)[0] + '_pistas.npz', fx=(FX * gan).astype(np.float32), mus=(MUS * gan).astype(np.float32), amb=(AMB * gan).astype(np.float32), voz=(VOZ * gan * np.ones((N, 2))).astype(np.float32))      # para medir
dB = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); print(f'{"CON" if voz is not None else "SIN"} VOZ · {N / SR:.2f} s · {lufs(Y):.1f} LUFS · pico {20 * math.log10(np.abs(Y).max()):.1f} dB · el limitador quita como mucho {-20 * math.log10(gr):.1f} dB · {npas} pasos · {len(EV)} sonidos')
print('dB por medio segundo:', ' '.join(f'{dB(Y[int(k * SR / 2):int((k + 1) * SR / 2)]):.0f}' for k in range(int(TOT * 2))))
if voz is not None: print('voz − fondo, por frase (las dos ya con su tono; en el 106 esta cuenta incluía la propia voz y salía mal):', ' '.join(f'{l + 1}:{dB(VOZ[int(a * SR):int(b * SR)]) - dB(FON[int(a * SR):int(b * SR)]):+.0f}' for l in range(len(V.LINES)) for a, b in [(V.T0[l], V.ult(l + 1))]))
if 'lista' in sys.argv: [print(f'{a:6.2f}  {n}') for a, n, g in sorted(EV) if not n.startswith('paso ')]
