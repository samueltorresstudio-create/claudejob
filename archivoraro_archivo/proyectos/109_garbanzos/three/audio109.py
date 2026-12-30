#!/usr/bin/env python3
"""audio109.py — sonido del 109 «El camión de patatas». python3 audio109.py SALIDA.wav [lista]
TODOS los tiempos son variables de escenas109_a/_b/_c.py (V.T_PLA_a, V.GOL_b, V.H_c…): al cambiar la voz (voz109.json + ../audio/voz109.wav) el sonido se recoloca solo. Los únicos segundos fijos son los del arranque (0 a 1,45 s), que también lo son en la animación.
Voz: la música y los efectos bajan cuando habla. SINVOZ=1 la deja fuera; VOZ_WAV=otro.wav solo para pruebas de mezcla.
Sale SALIDA.wav (48 kHz, ya con su volumen final, −15 LUFS: al montar NO se le pasa loudnorm, que aplastaría los golpes) y SALIDA.json (lista de sonidos). PISTAS=1 guarda además las pistas sueltas para medir.
Sin soplidos en los movimientos de cámara (queja del 82) y sin golpecitos regulares (queja del 85): el motor es un retumbo continuo y cada bache está hecho de piezas distintas."""
import json, math, os, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly, lfilter
from scipy.ndimage import maximum_filter1d, minimum_filter1d, uniform_filter1d
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import video109 as V
OUT = sys.argv[1]; SR = 48000; TOT = V.TOT; COLA = 3.0; N = int(round(TOT * SR)); NB = N + int(COLA * SR); pi = math.pi
rng = np.random.default_rng(109); R = rng.uniform; Q = lambda t: math.ceil(t * 30 - 1e-6) / 30      # Q = primer fotograma en el que se ve
FX, VALLE, MUS, AMB, ESP = [np.zeros((NB, 2)) for _ in range(5)]; EV = []      # ESP = la nota de la maleta que sube (se agacha menos que la música)
# ================= herramientas (las del 102-108) =================
def A(x, w, g, pan=0, rv=.12, bus=None, n=None):      # g = pico real; rv = cuánto va al eco del valle; n = nombre para la lista
    if w >= TOT - .004 or len(x) < 2: return
    if not np.isfinite(x).all(): sys.exit(f'SONIDO ROTO en {w:.2f}: {n}')
    x = nor(x); pon(FX, x, w, g, pan)
    if rv: pon(VALLE, x, w, g * rv, pan * .5)
    if n: EV.append((round(w, 3), n, round(float(g), 2)))
def ponv(x, w, g, pan, rv=0, n=None, bus=None):      # sonido largo que se mueve de lado: pan = lista de posiciones a lo largo de su duración
    x = nor(x) * g; i = int(round(w * SR)); x = x[:NB - i]; p = np.clip(np.interp(np.arange(len(x)), np.linspace(0, len(x), len(pan)), pan), -.9, .9)
    y = np.stack([x * np.sqrt((1 - p) / 2), x * np.sqrt((1 + p) / 2)], 1) * 1.414; (FX if bus is None else bus)[i:i + len(x)] += y
    if rv: VALLE[i:i + len(x)] += y * rv
    if n: EV.append((round(w, 3), n, round(float(g), 2)))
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
def fiu(d, f0, f1): x = tt(d); y = banda(rng.standard_normal(len(x)), min(f0, f1) * .7, max(f0, f1) * 1.7); return nor(nor(y) * .5 + np.sin(2 * pi * np.cumsum(np.linspace(f0, f1, len(x))) / SR) * .4) * np.sin(pi * np.clip(x / d, 0, 1)) ** .8      # una COSA que vuela (nunca la cámara)
def tela(d=.25, lo=300, hi=3200): x = rui(d, lo, hi, d * .25, d * .3); return cap(x, bar(150, 80, .12, .05) * .35)
def crac(n=7, d=.14, f=360):
    x = np.zeros(len(tt(d + .2)))
    for k in range(n): y = cap(rui(.05, 700, R(5000, 9000), .0004, .015), mod(f * R(.6, 1.7), MADERA, .09, .022)) * R(.4, 1); i = int(d * (k / n) ** 1.4 * R(.7, 1.2) * SR); y = y[:len(x) - i]; x[i:i + len(y)] += y
    return nor(x)
def hierro(f=430, d=.6, c=.14): return cap(mod(f * R(.95, 1.05), HIERRO, d, c, .7), rui(.03, 1500, 8000, .0005, .008) * .6, bar(210, 90, .12, .05) * .6)
def clic(f=1900): return cap(mod(f * R(.92, 1.08), (1, 1.7, 2.6), .05, .008), rui(.012, 2500, 9000, .0003, .003) * .7, bar(400, 220, .03, .01) * .5)
def boing(f0, f1, d=.38, v=19): x = tt(d); return np.sin(2 * pi * np.cumsum(np.linspace(f0, f1, len(x)) * (1 + .05 * np.sin(2 * pi * v * x))) / SR) * env(d, .003, d * .35)
def bum(d=1.8, f0=95, f1=25, c=.55): return cap(bar(f0, f1, d, c, 9) * 1.2, rui(d * .7, 35, 900, .002, c * .5) * .8, rui(.05, 1500, 9000, .0004, .014) * .5)
def llaves(n=6, d=.35): return nor(sum((lambda y, i: np.pad(y, (i, int((d + .3) * SR) - i - len(y))))(mod(R(2600, 5200), HIERRO, .18, .035) * R(.3, 1), int(R(0, d) * SR)) for _ in range(n)))
def boca(f, vocal, d, a=.015, aire=.12):      # instrumento de viento con sordina que «habla» sin palabras: risas, sustos y pucheros
    x = tt(d); ph = 2 * pi * np.cumsum(f if np.ndim(f) else np.full(len(x), f)) / SR; ph = ph[:len(x)]; y = sum(np.sin(h * ph) / h ** .8 for h in range(1, 22)); o = sum(banda(y, c * .82, c * 1.2) * g for c, g in vocal); return nor(nor(o) + aire * nor(banda(rng.standard_normal(len(x)), 500, 3000))) * np.minimum(1, x / a) * np.clip((d - x) / (.45 * d), 0, 1)
O_, A_, U_ = ((430, 1), (820, .6), (2300, .1)), ((740, 1), (1180, .6), (2500, .18)), ((330, 1), (690, .4), (2200, .05))
def motor(d, f, am, asp=.55):      # diésel: retumbo CONTINUO que cambia de vueltas, sin pulsos
    x = tt(d); n = len(x); F = np.interp(x, np.linspace(0, d, len(f)), f); w = np.cumsum(rng.standard_normal(n // 480 + 2)); w = w - uniform_filter1d(w, 60); w = np.interp(np.arange(n), np.arange(len(w)) * 480, w) / (np.abs(w).max() + 1e-9); ph = 2 * pi * np.cumsum(F * (1 + .025 * w)) / SR
    y = sum(np.sin(h * ph + h * h * .7) / h ** .75 for h in range(1, 15)); r = nor(banda(rng.standard_normal(n), 70, 420)) * 1.3 + nor(banda(rng.standard_normal(n), 400, 2200)) * asp; return nor((np.tanh(nor(y) * 1.8) * .6 + r * .8) * np.interp(x, np.linspace(0, d, len(am)), am))
def aire(d=.4): return rui(d, 1600, 9500, .004, d * .28)      # frenos de aire
def chirrido(d, f0, f1): x = tt(d); f = curva([f0, f0 * 1.06, f1], d) * (1 + .012 * nor(banda(rng.standard_normal(len(x)), 20, 60))); p = 2 * pi * np.cumsum(f) / SR; return nor((np.sin(p) + .5 * np.sin(2.02 * p) + .35 * np.sin(3.1 * p) + .35 * nor(banda(rng.standard_normal(len(x)), 1200, 5200))) * np.sin(pi * np.clip(x / d, 0, 1)) ** .5)      # goma o hierro que se queja
def lamento(d, f0, f1): x = tt(d); f = curva([f0, f0 * .97, (f0 + f1) / 2 * 1.05, f1], d) * (1 + .02 * nor(banda(rng.standard_normal(len(x)), 20, 45))); p = 2 * pi * np.cumsum(f) / SR; return nor(sum(np.sin(r * p + r) / r ** .7 * np.sin(pi * np.clip(x / d, 0, 1)) ** .7 for r in (1, 1.51, 2.32, 3.71, 5.1)) + .5 * nor(banda(rng.standard_normal(len(x)), 300, 1800)) * np.sin(pi * x / d))      # chapa grande que se dobla
def chapa(f=95, d=1.1, c=.22): return cap(bum(d, 106, 33, c), nor(sum(mod(f * r * R(.95, 1.05), HIERRO, d, c * R(.5, 1.1), .75) for r in (1, 1.37, 2.2, 3.05))) * .75, rui(.10, 900, 8000, .0005, .022) * .7)      # golpe de coche entero
def campana(f, d=1.6, c=.5): return mod(f, (1, 2.0, 2.76, 4.07, 5.4), d, c, .62)
def risa(w, hasta, f, g, pan=0, voc=O_, ritmo=.19, n=None, bus=None):      # carcajada de tuba o clarinete con sordina (sin palabras y sin compás fijo)
    q = w; k = 0
    while q < hasta - .10: d = R(.11, .17); A(cap(boca(curva([f * 1.14 * R(.95, 1.06), f, f * .82], d), voc, d, .010, .20), bar(f * .9, f * .5, .10, .04) * .35), q, g * R(.65, 1) * (1 if k % 4 else 1.1) * max(.55, 1 - .06 * k), pan, .14, bus, n if k == 0 else None); k += 1; q += ritmo * R(.82, 1.25) * (1.6 if k % 5 == 0 else 1)
FUERTE = []      # (segundo, cuánto dura, k): ahí el efecto se agacha menos ante la voz
def fuerte(w, d, k): FUERTE.append((w, d, k))
def cacho(L, d):      # reparte sonidos sueltos [(segundo, señal, fuerza)] en una pista de d segundos
    o = np.zeros(len(tt(d)) + 1)
    for q, y, g in L: i = int(max(0, q) * SR); y = y[:max(0, len(o) - i)]; o[i:i + len(y)] += y * g
    return nor(o)
def azar_(d, cada, f, sube=0., q=0.):      # sucesos al azar (de media uno cada «cada» s), nunca a compás
    L = []
    while q < d: L.append((q, f(), R(.25, 1) * (1 - sube + sube * q / d))); q += rng.exponential(cada) + .012
    return cacho(L or [(0, f(), .01)], d + .15)
def paso(sue='bota'):
    if sue == 'fino': return cap(rui(.02, 1500, 7000, .0004, .006), mod(R(700, 860), (1, 1.7, 2.9), .06, .012) * .45, bar(R(190, 230), 100, .06, .018) * .6)      # tacón
    if sue == 'suave': return cap(rui(.06, 500, 3800, .002, .018), bar(R(140, 180), 75, .07, .022) * .6)      # zapatilla
    return cap(rui(.04, 700, 4200, .0008, .012), mod(R(300, 390), (1, 1.7, 2.9), .07, .016) * .35, bar(R(150, 195), 72, .09, .028))
npas = 0
def andar(a, b, cada, g, p0=0, p1=0, sue='bota', n=None, rv=.10):      # pasos desiguales de a hasta b, moviéndose de p0 a p1
    global npas; q = a + R(.02, .10); k = 0
    while q < b: A(paso(sue), q, g * R(.6, 1.15) * (1 if k % 2 else .85), p0 + (p1 - p0) * (q - a) / (b - a), rv, n=n if k == 0 else None); npas += 1; k += 1; q += cada * R(.84, 1.18)
def gozne(d, f0, f1):      # puerta que chirría: engancha y suelta, a tirones desiguales
    x = tt(d); f = curva([f0, f0 * 1.12, (f0 + f1) / 2, f1 * 1.08, f1], d) * (1 + .020 * nor(banda(rng.standard_normal(len(x)), 15, 70))); p = 2 * pi * np.cumsum(f) / SR; g = np.clip(.35 + 1.3 * np.abs(nor(banda(rng.standard_normal(len(x)), 9, 38))), 0, 1); return nor(sum(np.sin(h * p + h) / h ** .75 for h in range(1, 8)) * g * np.sin(pi * np.clip(x / d, 0, 1)) ** .35)
def bocado(): return cap(crac(4, .07, 700) * .5, rui(.12, 500, 3500, .004, .03) * .7)
def cadena(d, sube=0.): return azar_(d, .032, lambda: mod(R(1300, 3400), HIERRO, .09, .014), sube)
def piedra(f=620): return cap(mod(f * R(.7, 1.5), (1, 1.47, 2.2, 3.1), .10, .013), rui(.03, 900, 6500, .0003, .006) * .6, bar(230, 110, .05, .014) * .5)
def baja_silbando(d, f0=2100, f1=620): x = tt(d); f = curva([f0, f0 * .93, (f0 + f1) / 2, f1], d) * (1 + .006 * np.sin(2 * pi * 6.5 * x)); p = 2 * pi * np.cumsum(f) / SR; return nor(np.sin(p) + .18 * np.sin(2 * p) + .10 * nor(banda(rng.standard_normal(len(x)), 800, 4000))) * np.clip(x / .05, 0, 1) * (.25 + .75 * (x / d) ** 1.5) * np.clip((d - x) / .015, 0, 1)
# ----- propios del 109 -----
def patata(): return cap(bar(R(190, 290), R(85, 115), .10, R(.016, .028)), rui(.04, 250, R(1200, 2200), .0008, .010) * .55, mod(R(300, 520), (1, 1.5, 2.2), .06, .011) * .35)      # blanda y maciza: «tof»
def patatas(n, d): return cacho([(R(0, 1) ** 1.2 * d, patata(), R(.25, 1)) for _ in range(n)], d + .2)      # un puñado que bota dentro de la caja, sin compás
def tierra(d=.35, c=.10): return rui(d, 130, R(1500, 2600), .003, c)
def grava(d): return azar_(d, .022, lambda: rui(R(.012, .04), R(700, 1600), R(3500, 7500), .0008, R(.004, .012)))
PIEZAS = [lambda: mod(R(215, 270), MADERA, .35, .070),                                        # tablón del costado
          lambda: nor(sum(mod(R(140, 170) * r, HIERRO, .5, .10, .7) for r in (1, 1.41, 2.3))),  # guardabarros
          lambda: chirrido(.20, R(560, 640), R(380, 430)) * .55,                                # ballesta que se queja
          lambda: cap(mod(R(300, 360), MADERA, .2, .04), tarde(mod(R(240, 290), MADERA, .25, .05), .07)),      # dos tablas, una tras otra
          lambda: cadena(.20) * .55,                                                            # la cadena del portón
          lambda: mod(R(105, 125), (1, 1.52, 2.37, 3.4), .7, .16, .7),                          # bidón hueco
          lambda: lamento(.30, R(190, 230), R(130, 160)) * .55,                                 # el bastidor, que se dobla
          lambda: tarde(cap(hierro(R(620, 760), .3, .05) * .6, clic(1200) * .3), .04),          # la herramienta en su cajón
          lambda: crac(4, .10, R(240, 330)) * .7,                                               # madera que cruje
          lambda: cap(clic(R(700, 900)), tarde(clic(R(900, 1200)), .05), mod(R(420, 520), HIERRO, .15, .03)) * .7]      # el cerrojo de la puerta
ORDEN = [0, 5, 3, 1, 8, 2, 0, 7, 5, 4, 3, 6]; npz = 0
def bache(tras, u=.5):      # un golpe seco y grave por bache. tras = rueda de atrás (más hondo, y con la carga); u = 0…1 lo gordo que es
    global npz; k = ORDEN[npz % 12]; k2 = (k + 1 + npz // 12 * 3 + npz % 3) % 10; npz += 1
    y = cap(bum(R(.55, .95), R(72, 92) if tras else R(98, 128), R(30, 38), (.15 if tras else .09) * (.8 + .7 * u)) * 1.15, rui(.05, 500, R(2600, 5200), .0005, R(.007, .014)) * .6, tierra(.25, .05) * .35, PIEZAS[k]() * R(.40, .62), tarde(PIEZAS[k2]() * R(.16, .32), R(.03, .12)))
    return cap(nor(y), tarde(patatas(int(5 + 7 * u), R(.16, .30)) * .42, R(.17, .27))) if tras else y
def claxon(d, baja=0):      # bocina vieja de dos trompetas, un poco desafinadas, que arranca con un «gallo»
    x = tt(d); s = 0
    for f, g in ((349, 1), (440 * 1.008, .85)): F = f * (1 - .10 * np.exp(-x * 38) + .006 * np.sin(2 * pi * 6.1 * x)) * (1 - baja * np.clip((x - d + .12) / .12, 0, 1)); p = 2 * pi * np.cumsum(F) / SR; s = s + g * sum(np.sin(h * p + h) / h ** .55 for h in range(1, 14))
    s = np.tanh(nor(s) * 2.2); return nor(banda(s, 420, 3000) + .5 * banda(s, 900, 1500)) * np.minimum(1, x / .012) * np.clip((d - x) / .035, 0, 1)
def lame(d=.26): x = tt(d); w_ = banda(rng.standard_normal(len(x)), 700, 2100) * (1 - x / d) + banda(rng.standard_normal(len(x)), 1700, 4800) * (x / d); return cap(nor(w_) * np.sin(pi * x / d) ** .8 * .7, tarde(cap(bar(420, 900, .05, .012) * .6, rui(.02, 1500, 5000, .0005, .004) * .4), d - .03))      # lengua por el helado y chasquido
def cucurucho(d): return cacho([(q, crac(3, .05, R(900, 1500)) * .8, R(.4, 1)) for q in np.cumsum(R(.09, .24, 12)) if q < d] + [(0, bocado(), 1)], d + .2)      # galleta
def timbre():      # timbre de bicicleta: el martillito da vueltas (repique desigual) dentro de la campanilla
    return cacho([(q, mod(R(2280, 2330), (1, 1.51, 2.62, 3.9), .7, .16, .6), g) for q, g in ((0, .8), (.055, .6), (.098, .9), (.150, .55), (.27, 1), (.318, .6), (.372, .85), (.415, .5))], 1.1)
def beso(): return cap(bar(520, 1500, .06, .02) * .7, rui(.05, 1200, 5200, .012, .010), tarde(clic(1700) * .5, .045))
def oveja(d=.62): x = tt(d); f = curva([330, 372, 360, 320], d) * (1 + .045 * np.sin(2 * pi * (8.2 * x + .25 * np.sin(9 * x)))); return boca(f, ((620, 1), (1500, .6), (2600, .2)), d, .05, .15) * (.72 + .28 * np.sin(2 * pi * 8.2 * x + 1))
def derrape(d): x = tt(d); y = nor(banda(rng.standard_normal(len(x)), 180, 1300)) + .7 * nor(banda(rng.standard_normal(len(x)), 1300, 5200)) * (.5 + .5 * np.abs(nor(banda(rng.standard_normal(len(x)), 14, 60)))); g = grava(d)[:len(x)]; g = np.pad(g, (0, len(x) - len(g))); return nor((nor(y) + .7 * g) * np.interp(x / d, [0, .12, .6, .85, 1], [0, .7, 1, .75, 0]))      # ruedas clavadas sobre la tierra
def brillo(L, paso=.045): return cacho([(paso * k * R(.85, 1.2), cap(campana(f, 1.4, .38), campana(f * 2.01, .7, .14) * .35), .6 + .4 * k / len(L)) for k, f in enumerate(L)], paso * len(L) + 1.5)
NT = lambda s, b=220.0: b * 2 ** (s / 12)      # 0 = la
sitio = lambda t, q: max(-.6, min(.6, (V.pr(V.cam_t(t), q)[0] - 540) / 900))      # dónde se ve ese punto → de qué lado suena
# ================= EL CAMIÓN: motor continuo con marchas, ruedas y traqueteo, sacados de lo que corre de verdad en la animación =================
C1, C2 = V.T_C1, V.T_C2; xcam = lambda t: V.kl(t, V.X_a) if t < C1 else V.X_b(t) if t < C2 else V.xc_c(t)
HZ = 50; TM = np.arange(0, TOT, 1 / HZ); XC = np.array([xcam(t) for t in TM]); VEL = np.gradient(XC) * HZ
for c in (C1, C2): i = int(c * HZ); VEL[max(0, i - 2):i + 3] = np.interp(np.arange(max(0, i - 2), i + 3), [i - 3, i + 3], [VEL[i - 3], VEL[i + 3]])
R0, R1, PARA, STOP, H_c = V.T_R0_c, V.T_R1_c, V.T_PARA_c, V.T_STOP_b, V.H_c; VEL[(TM > R0 - .05) & (TM < R1 + .05)] = 0; VEL = np.maximum(0, uniform_filter1d(VEL, 9))
MAR = [(0, 1.7), (1.4, 3.2), (2.7, 5.4), (4.6, 8.2), (7.0, 12.), (10.2, 40.)]; fr, am = np.zeros(len(TM)), np.zeros(len(TM)); m = 0; dip = 0.; CAMB = []      # cada marcha: de qué velocidad a cuál
for i, v in enumerate(VEL):
    if m < 5 and v > MAR[m][1]: m += 1; nue = not CAMB or TM[i] - CAMB[-1] > .75; dip = 1. if nue else dip; nue and CAMB.append(TM[i])      # dos cambios muy seguidos suenan como uno
    elif m and v < MAR[m][0] * .8: m -= 1; dip = max(dip, .35)
    a, b = MAR[m]; ac = (VEL[min(len(VEL) - 1, i + 4)] - v) * HZ / 4; fr[i] = 35 + 23 * np.clip((v - a * .8) / (min(b, 17) - a * .8), 0, 1) + 3 * dip if v > .15 else 34; am[i] = (.40 + .16 * min(1, v / 6) + .30 * np.clip(ac / 5, -.4, 1)) * (1 - .55 * dip); dip *= .84
u = np.clip((TM - V.ini(20)) / max(.3, PARA - .62 - V.ini(20)), 0, 1); k_ = TM > V.ini(20) - .02; fr[k_] = np.maximum(fr[k_], 44) * (1 - u[k_]) + 82 * u[k_]; am[k_] = am[k_] + .30 * u[k_]      # frase 20: sube de vueltas sin cambiar, hasta el frenazo
def puerta_(K): return np.interp(TM, [k[0] for k in K], [k[1] for k in K])
am *= puerta_([(0, .75), (.35, 1.15), (1.0, 1), (V.HEL_a, .8), (V.F4_a + .3, .55), (V.T_SAL_a - .25, .55), (V.T_SAL_a, 1.35), (V.T_SAL_a + .7, 1.1), (STOP - .9, 1), (STOP - .5, .55), (STOP + .2, .6), (V.T_SAR_b, .45), (V.T_V14_b, 0), (R1 + .06, 0), (R1 + .16, 1.2), (PARA - .62, 1.1), (PARA - .50, .5), (PARA + .35, .35), (PARA + .8, 0), (TOT, 0)]); fr[(TM > STOP - .6) & (TM < C2)] = np.interp(TM[(TM > STOP - .6) & (TM < C2)], [STOP - .6, STOP, V.T_SAR_b, V.T_V14_b], [40, 33, 32, 24]); fr[TM > PARA - .5] = np.interp(TM[TM > PARA - .5], [PARA - .5, PARA, PARA + .8], [44, 34, 25]); fr = uniform_filter1d(fr, 5); am = np.maximum(0, uniform_filter1d(am, 5))
pan_ = [sitio(t, [xcam(t), 1.5, 15.5 if t > C1 else V.c_a.camion(xcam(t))['p'][2]]) for t in np.arange(0, TOT, .25)]
ponv(motor(TOT, fr, am, .42), 0, .27, pan_, .05); EV.append((0., 'motor viejo: ralentí, marchas y vueltas según corre el camión (continuo)', .27)); [EV.append((round(q, 2), 'cambio de marcha', .1)) for q in CAMB]
for q in CAMB: A(cap(hierro(R(260, 330), .16, .03) * .6, clic(640) * .5), q + .03, .055, 0, .06)      # la palanca
TI = np.interp(TM, [V.T_SAL_a + .3, V.T_SAL_a + .9], [.35, 1])      # del asfalto a la tierra
ru_ = np.interp(np.arange(N) / SR, TM, np.clip(VEL / 10, 0, 1) ** .7 * TI); x_ = np.arange(N) / SR; ponv((nor(banda(rng.standard_normal(N), 110, 700)) + .55 * nor(banda(rng.standard_normal(N), 900, 4200))) * ru_ * (.75 + .25 * np.sin(x_ * 5.1 + 2.3 * np.sin(x_ * 1.7))), 0, .13, pan_, .05); EV.append((0., 'ruedas sobre asfalto y luego tierra (continuo)', .13))
q = .4; L = []
while q < PARA:      # traqueteo de la caja: tablas, clavos y cerrojos sueltos, sin compás, más cuanto más corre
    v = np.interp(q, TM, VEL)
    if v > .5: L.append((q, R(.25, 1) * min(1, .30 + v / 12)))
    q += rng.exponential(.42 / (1 + v / 3.2)) + .035
for q, g in L: A([lambda: mod(R(230, 480), MADERA, .12, R(.014, .030)), lambda: cap(mod(R(330, 420), MADERA, .1, .02), tarde(mod(R(280, 360), MADERA, .1, .02), R(.02, .05)) * .7), lambda: clic(R(700, 1500)) * .7, lambda: patata(), lambda: cadena(.05)][rng.choice(5, p=[.42, .2, .13, .17, .08])](), q, .062 * g, R(-.25, .25) + .5 * sitio(q, [xcam(q), 1.5, 15.5]) * (q > C1), .06)
EV.append((.4, f'traqueteo de madera, {len(L)} golpecitos sueltos y desiguales', .06))
# ================= A · EL CONTROL (frases 1-8) =================
A(cap(tarde(rui(.10, 90, 700, .01, .03), .02), tarde(rui(.12, 90, 900, .01, .035), .14) * .8, tarde(bum(.4, 90, 45, .08), .24) * .7), .0, .20, .1, .05, n='tose y arranca el motor'); A(patatas(6, .30), .12, .10, .1, .06, n='botan las patatas'); A(gozne(1.35, 260, 430), .04, .085, -.35, .15, n='chirría la barrera al subir'); A(cap(clic(760), rui(.06, 400, 2500, .002, .015)), V.SU_a, .08, -.35, .1, n='suelta el contrapeso')
A(cap(hierro(300, .6, .12), mod(170, MADERA, .3, .07) * .7), 1.45, .30, -.35, .2, n='clonc: barrera arriba'); fuerte(1.45, .08, .6); [A(hierro(f, .3, .06), q, g, -.35, .15) for q, g, f in ((1.68, .11, 330), (1.83, .05, 350))]
A(lame(.26), V.SAB_a + .16, .12, -.3, .05, n='lametón al helado'); A(brillo([NT(c, 880) for c in (0, 3, 7, 12, 15)], .075), V.T_CRI_a, .075, 0, .3, n='el costado se hace cristal')
for q, c in ((V.JOY_a - .08, 24), (V.BAJ_a + .30, 27), (V.DIE_a + .35, 31)): A(cap(campana(NT(c), 1., .28), tarde(campana(NT(c + 7), .8, .2), .05) * .5), q, .055, R(-.2, .2), .3, n='destello de la maleta')
w = Q(V.T_MAD_a + .42); A(cap(mod(190, MADERA, .3, .06), mod(265, MADERA, .2, .04) * .6, rui(.03, 700, 4000, .0005, .008) * .4), w, .24, 0, .12, n='toc: el cristal vuelve a ser madera'); fuerte(w, .07, .6)
azar0 = rng.bit_generator.state      # lo que se añade aquí no cambia el azar de lo demás: el resto suena igual que antes
# picado: SIN viento (queja del 82: nada de soplidos al mover la cámara); solo la llegada
A(cap(bum(.8, 74, 34, .17), tierra(.5, .14) * .22), V.D_PIC, .26, 0, .10, n='llega abajo: golpe grave y blando')
a = V.T_CRI_a + .12; d = V.T_MAD_a + .25 - a; A(cap(*[tarde(campana(NT(c), 1.3, .34) * g, .065 * k) for k, (c, g) in enumerate(((31, .7), (36, .85), (43, 1)))]), a, .13, 0, .30, n='la maleta se enciende: tres campanillas'); fuerte(a, .22, .75)
if d > .3: x = tt(d); y = sum(np.sin(2 * pi * NT(c) * q * x + c) * (.6 + .4 * np.sin(x * w_ + 1.7 * np.sin(x * .9 + c))) * g for c, q, w_, g in ((31, 1, 3.1, .8), (36, 1, 4.3, 1), (36, 1.0025, 2.3, .6), (43, 1, 5.2, .35))); A(y * np.clip(x / .38, 0, 1) * np.clip((d - x) / .35, 0, 1), a, .030, 0, .35, n='la maleta brilla entre las patatas (sostenido, muy flojo)')
rng.bit_generator.state = azar0
andar(V.T_I_a, V.PAL_a - .02, .165, .13, -.6, -.1, 'bota', 'el compañero llega corriendo'); A(llaves(4, .3), V.T_I_a + .3, .035, -.4, .05, n='hebilla')
w = Q(V.T_PLA_a); A(cap(bum(.6, 118, 42, .12), hierro(560, .7, .16) * .75, tierra(.4, .10) * .7, crac(3, .05, 500) * .25), w, .52, -.1, .16, n='¡CLONC!: clava la pala en la tierra'); fuerte(w, .11, .45)
for q, f in ((V.V3_a + .30, 520), (V.V3_a + .70, 600), (V.VA3_a + .28, 470)): A(cap(paso(), hierro(f, .25, .05) * .5, tierra(.2, .04) * .4), q, R(.13, .19), -.1, .1, n='cae de un saltito y la pala da en el suelo')
A(cap(bar(330, 130, .09, .03), tarde(bar(210, 120, .06, .02), .07) * .6), V.V4_a + .40, .07, -.1, .05, n='traga saliva')
a = V.HEL_a - .25; A(cap(chirrido(.34, 900, 640) * .8, rui(.3, 300, 2500, .05, .1) * .3), a, .16, .4, .15, n='el camión frena ante los conos'); A(aire(.30), a + .33, .09, .4, .15, n='bufido de frenos'); A(patatas(9, .32), a + .14, .15, .4, .1, n='botan las patatas')
w = V.HEL_a + .02; A(cap(bocado(), tarde(crac(4, .06, 1100) * .7, .02), tarde(lame(.18) * .4, .16)), w, .23, -.25, .05, n='MORDISCO de verdad al helado'); fuerte(w, .15, .5)
A(baja_silbando(.28, 1500, 600), V.T_CAE_a, .085, -.1, .1, n='la pala se vence'); w = Q(V.T_CAE_a + .30); A(cap(hierro(410, 1.1, .26), hierro(655, .8, .18) * .6, tierra(.3, .06) * .5, mod(180, MADERA, .2, .04) * .4), w, .48, -.25, .22, n='¡CLANG!: la pala al suelo'); fuerte(w, .16, .40); [A(hierro(f, .5, .10), V.T_CAE_a + q, g, -.25, .18) for q, g, f in ((.47, .20, 445), (.57, .10, 470))]
A(cap(rui(.26, 1300, 6500, .08, .07), mod(520, HIERRO, .3, .05) * .25), V.T_COG_a - .02, .08, -.2, .1, n='la recoge: roce de metal'); andar(V.T_COG_a + .22, V.SCR_a - .02, .20, .085, -.2, .1, 'bota', 'pasos hasta la caja')
azar1 = rng.bit_generator.state      # bote del camión y patata en la calva (4-6 s)
w = Q(V.T_BOT_a); A(cap(bum(.5, 82, 38, .12), patatas(14, .34) * .8, mod(150, MADERA, .3, .05) * .5), w, .40, -.15, .10, n='el camión pega un bote: diez mil kilos'); fuerte(w, .10, .6)
x = tt(.42); bo = np.sin(2 * pi * np.cumsum(300 + 190 * (1 - np.exp(-x * 9)) + 26 * np.sin(2 * pi * 17 * x)) / SR) * np.exp(-x * 8.5)
A(cap(patata(), mod(520, MADERA, .09, .012) * .9, bo * .34), V.T_POC_a, .34, .10, .08, n='¡poc! patata en la calva'); A(patata(), V.T_POC_a + 1.06, .13, -.2, .08, n='la patata cae a la hierba')
rng.bit_generator.state = azar1
w = Q(V.T_PAL_a); A(cap(crac(6, .11, 420) * .7, patatas(12, .26), rui(.14, 400, 3800, .001, .035) * .6, bar(150, 70, .14, .04) * .6), w, .40, .05, .12, n='la pala entra en las patatas'); fuerte(w, .10, .55); A(lame(.22), V.SCR_a + .06, .055, -.4, .05, n='otro lametón')
for q, g in ((.36, .24), (.52, .19), (.68, .26)): A(cap(patata(), mod(R(300, 420), MADERA, .07, .013) * .5), V.T_PAL_a + q, g, .05, .08, n='toc: patata en la gorra'); A(patata(), V.T_PAL_a + q + .90, g * .38, R(-.1, .25), .08, n='y al suelo')
andar(V.EL5_a + .06, V.AUT_a - .15, .46, .050, -.5, .2, 'suave', 'el sargento pasea'); w = Q(V.T_CON_a); A(cap(chirrido(.18, 300, 380) * .5, rui(.26, 300, 2200, .10, .06)), V.T_CON_a - .30, .085, .1, .08, n='el cono se arrastra: goma'); A(cap(mod(170, (1, 1.6, 2.3), .2, .045), rui(.04, 300, 2200, .0008, .010) * .6), w, .27, .1, .12, n='toc: último cono en su sitio'); fuerte(w, .07, .6)
A(cap(derrape(.42) * .7, patatas(9, .35)), V.T_SAL_a + .02, .18, .3, .12, n='acelerón: arranca, patina y botan las patatas'); A(tela(.20), V.GES_a - .08, .05, -.1, .08, n='señala el camino viejo: manga')
for k, q in enumerate((V.V8_a, V.CLA_a, V.LLO_a - .1, V.LLO_a + .5, V.F8_a - .1)): A(cap(bache(k % 2, .15), patatas(6, .3) * .4), q + .06, R(.15, .22), R(-.2, .2), .1, n='rodera del camino viejo')
for q, d, g, b in ((V.TOC_a - .02, .21, .25, 0), (V.CLA_a + .02, .19, .27, 0), (V.CLA_a + .30, .62, .30, .14)): A(claxon(d, b), q, g, .05, .28, n='CLAXON'); fuerte(q, d, .72); A(clic(520), q - .02, .04, .05, 0)
risa(V.CLA_a + .98, C1 + .25, 228, .21, .05, A_, .175, 'carcajada del ladrón (tuba con sordina)'); fuerte(V.LLO_a - .05, .67, .66); a = V.FCL_a + .40
for j, g in ((0, .22), (1, .12), (3, .25), (4, .14), (6, .20)):      # palmadas en la chapa: solo algunas, para que no sea un tam-tam
    if a + .30 * j < C1: A(cap(mod(R(190, 250), HIERRO, .25, .05), rui(.04, 500, 3500, .0006, .010) * .7), a + .30 * j + R(0, .02), g, .1, .12, n='palmadas en la puerta' if j == 0 else None)
# ================= B · EL CAMINO DE BACHES (frases 9-12) =================
for k, (g_, a, b) in enumerate(V.GOL_b):
    for t_, tr in ((a, 0), (b, 1)):
        if not C1 - .01 <= t_ < STOP: continue
        w = Q(t_); g = (.36 if tr else .27) * R(.86, 1.12) * (1.12 if k in (0, 1, 4, 11) else 1); A(bache(tr, R(.35, .9)), w, g, .6 * sitio(t_, [xcam(t_), 1.5, 15.5]) + (-.12 if tr else .12), .13, n=f'BACHE {k + 1}, rueda de {"atrás" if tr else "delante"}'); fuerte(w, .09, .62 if tr else .75)
        if tr: [A(patata(), t_ + R(.95, 1.30), R(.03, .07), R(-.4, 0), .06, n='patatas que se quedan en el camino' if j == 0 and k < 2 else None) for j in range(int(R(2, 5)))]
risa(C1 + .30, V.ini(9) + .95, 236, .07, .1, A_, .19); a = V.T_ACE_b; ponv(motor(2.0, [70, 78, 74, 66], [.02, .5, 1, .6, .15, 0], .8), a - .55, .065, [-.7, -.1, .8], .1, 'la patrulla pasa por la autovía lisa')
A(oveja(), V.T_PAS_b + .42, .050, .55, .5, n='una oveja, lejos (solo una vez)'); A(cap(campana(720, .6, .10), tarde(campana(690, .6, .10), .17) * .6), V.T_SEP_b + .30, .028, .5, .4, n='cencerro'); A(tela(.20, 300, 2600), V.T_SEP_b - .10, .060, .4, .08, n='el pastor señala'); A(tela(.26, 260, 2800), V.T_SAL_b - .30, .055, 0, .08, n='él saluda')
up = V.T_SEA_b - .10; A(cap(gozne(.16, 420, 560) * .5, mod(260, MADERA, .15, .03)), up, .13, .4, .1, n='el abuelo salta de la silla'); A(cap(mod(620, MADERA, .12, .022), rui(.03, 1200, 6000, .0004, .006) * .5, bar(190, 100, .06, .016) * .4), up + .30, .17, .4, .12, n='bastón contra el suelo'); A(fiu(.20, 380, 760), up + .05, .045, .4, .06)
for q in (V.T_CAM_b + .34, V.T_CAM_b + .78, V.T_BES_b + .28): A(cap(paso('suave'), tierra(.12, .03) * .5), q, .06, .3, .06, n='brinquitos del abuelo' if q < V.T_CAM_b + .4 else None)
A(beso(), V.T_BES_b, .15, 0, .10, n='beso'); fuerte(V.T_BES_b, .06, .7); A(cap(tela(.5, 180, 1900), tarde(tela(.4, 250, 2600), .28) * .7), V.T_TIR_b + .16, .075, .35, .12, n='la sábana sale volando')
w = V.T_BIC_b; A(timbre(), w, .15, .4, .15, n='timbre de la bicicleta'); fuerte(w, .45, .75); A(cap(clic(1500), tarde(clic(1900) * .6, .05)), V.T_CUR_b + .55, .07, 0, .05, n='se pone las gafas de sol'); A(cap(tela(.13, 700, 4200), tarde(tela(.12, 800, 4600), .17), tarde(tela(.16, 600, 4200), .33)), V.T_LAD_b + .28, .050, 0, .06, n='firma en el aire'); A(tela(.32, 240, 2600), V.T_FAM_b + .04, .065, 0, .08, n='reverencia')
A(cap(chirrido(.24, 1500, 1150) * .5, tarde(tierra(.3, .08), .10)), V.T_FAM_b + .22, .075, .4, .12, n='la bici casi se va al suelo')
# ================= B · FRENAZO Y PUESTO (frases 13-17) =================
a = STOP - .92; A(derrape(1.02), a, .36, .1, .16, n='FRENAZO: derrape en la tierra'); fuerte(a, 1.0, .88); A(chirrido(.80, 760, 520), a + .08, .10, .15, .15); w = Q(STOP); A(cap(bum(.6, 86, 36, .13), lamento(.35, 170, 120) * .4, patatas(14, .45) * .8), w, .30, 0, .15, n='se clava: cabecea y botan las patatas'); fuerte(w, .10, .6); A(rui(1.5, 350, 3000, .15, .5), STOP + .02, .060, 0, .15, n='el polvo se posa'); A(aire(.45), STOP + .20, .10, .1, .18, n='suspiro de frenos')
A(cap(bum(.35, 80, 45, .06), rui(.18, 80, 600, .01, .05)), V.T_V14_b - .06, .10, .1, .06, n='el motor se ahoga'); A(cap(lamento(.18, 260, 300) * .4, tarde(cap(mod(150, HIERRO, .25, .05), clic(700) * .5), .17)), V.T_SAR_b + .08, .10, .5, .12, n='puerta del coche patrulla')
A(cap(bar(900, 420, .05, .014), rui(.02, 2000, 6000, .0005, .004) * .3), V.T_HEL_b - .02, .05, .25, .1, n='gota de helado'); A(lame(.24), V.T_HEL_b + .10, .15, .25, .05, n='lametón: la recoge a tiempo'); fuerte(V.T_HEL_b + .10, .22, .75); A(cap(gozne(.20, 380, 300) * .5, tela(.2) * .5), V.T_V14_b + .15, .075, .3, .1, n='se levanta de la silla')
andar(V.T_V14_b + .62, V.T_SG2_b + .10, .47, .055, .3, -.3, 'suave', 'el sargento va andando'); A(cap(mod(230, HIERRO, .25, .05), tela(.25) * .5), V.T_RET_b + .06, .13, -.05, .1, n='él abre los brazos y da en la puerta'); A(tela(.28, 220, 2400), V.T_ENT_b - .06, .05, 0, .08); A(tela(.18, 300, 2800), V.T_LEV_b - .08, .055, -.3, .08, n='sube la mano')
w = V.T_MAL_b; A(brillo([NT(c) for c in (12, 16, 19, 24, 28, 31, 36)], .050), w, .17, -.1, .45, n='LA MALETA: acorde y brillo corto'); fuerte(w, .55, .7); A(brillo([NT(c) for c in (31, 36, 40)], .09), V.T_ARR_b + .12, .075, -.1, .4, n='brilla al sol')
A(cap(clic(1300), clic(2100) * .6, tarde(clic(1700) * .5, .07)), V.T_ARR_b + .5 + .80, .10, .1, .08, n='las gafas dan en el suelo'); A(cucurucho(.45), V.T_V17_b + .02, .075, -.35, .05, n='el sargento muerde el helado')
# ================= AMBIENTE: campo de verano =================
X = np.arange(NB) / SR
def suma(x, K, lv, desf=211): e_ = np.interp(X, [k[0] for k in K], [k[1] for k in K]) * lv; AMB[:, 0] += x * e_; AMB[:, 1] += np.roll(x, desf) * e_
ru = lambda lo, hi: nor(banda(rng.standard_normal(NB), lo, hi)); lento = lambda s, f=.7: .62 + .38 * np.sin(X * f + 2 * np.sin(X * .31 + s)); F0 = NB / SR; QUIETO = [(0, .8), (STOP, .8), (V.T_SAR_b, 1.1), (V.T_DED_b, 1.1), (V.T_DED_b + .2, 1.5), (V.T_ARR_b, 1.3), (C2, 1), (R0, .5), (PARA, .6), (PARA + .5, 1), (F0, .8)]      # en los silencios se oye el campo
suma(ru(90, 520) * lento(0), QUIETO, .012, 2300); suma(ru(500, 2400) * lento(2), QUIETO, .0060, 1700)      # brisa
for s_, lo, hi, g in ((1, 4300, 6100, .0062), (4, 5200, 7600, .0046)): suma(ru(lo, hi) * lento(s_, .55) * (.70 + .30 * np.clip(uniform_filter1d(rng.standard_normal(NB), 500) * 22, -1, 1)), QUIETO, g, 3100 * s_)      # chicharras: un siseo áspero que va y viene, sin pulsos
q = .3
while q < TOT:      # pájaros lejanos, sueltos; callan mientras se rebobina y se repite el viaje
    if not R0 - .2 < q < PARA:
        f = R(2500, 4200); p = R(-.8, .8); g = .0055 * R(.4, 1)
        for k in range(rng.integers(2, 5)): y = np.sin(2 * pi * np.cumsum(np.linspace(f, f * R(1.05, 1.35), len(tt(.07)))) / SR) * np.sin(pi * tt(.07) / .07); pon(AMB, y, q + .10 * k + R(0, .03), g, p); f *= R(.9, 1.1)
    q += R(1.0, 2.8)
EV.append((0., 'campo de verano: brisa, chicharras y pájaros lejanos (ambiente)', .02))
# ================= MÚSICA: guitarra, palmas y un fagot socarrón; cadencia andaluza en la menor =================
BRILLO = .22; B = .50; _PK = {}
def guit(f, d=.9, sec=.996, dur=0):      # cuerda pulsada, afinada de verdad (dur = apagada con la mano)
    k = (round(f, 1), round(d, 2), sec)
    if k not in _PK:
        p = max(2, int(SR / f)); n = int(d * SR * 1.03) + p; r_ = np.random.default_rng(int(f * 10)); buf = r_.uniform(-1, 1, p); buf = np.convolve(buf, [.2, .6, .2], 'same'); buf -= .55 * np.roll(buf, max(1, int(p * .18))); buf -= buf.mean(); o = np.zeros(n + p); o[:p] = buf
        for i in range(p, n, p): pr_ = o[i - p:i]; o[i:i + p] = (sec * .5 * (pr_ + np.roll(pr_, 1)))[:len(o[i:i + p])]
        x = tt(d); o = np.interp(np.arange(len(x)) * f * (p + .5) / SR, np.arange(len(o)), o); o = nor(o) + .35 * nor(banda(o, 90, 260)); _PK[k] = nor(o) * np.clip((d - x) / .06, 0, 1) * np.minimum(1, x / .0015)
    return _PK[k]
def fagot(f, d): x = tt(d); return sum(math.exp(-((h * f - 480) / 330) ** 2) * np.sin(h * 2 * pi * f * x + h) + .22 / h * np.sin(h * 2 * pi * f * x) for h in range(1, 13)) * np.minimum(1, x / .016) * np.clip((d - x) / .05, 0, 1) * (1 - .25 * np.clip(x / .3, 0, 1))
def arco(f, d, a=.10): x = tt(d); p = 2 * pi * np.cumsum(f * (1 + .005 * np.sin(2 * pi * 5.6 * x) * np.clip(x / .3, 0, 1))) / SR; return sum(np.sin(h * p + h * h) / h ** 1.4 for h in range(1, 8)) * np.clip(x / a, 0, 1) * np.clip((d - x) / min(.12, d / 3), 0, 1)
def palma(sorda=0):      # dos o tres personas que no dan a la vez
    y = np.zeros(int(.13 * SR))
    for _ in range(3): c = cap(rui(.05, *((350, 1500) if sorda else (900, 5200)), .0006, R(.006, .013)), mod(R(380, 520) if sorda else R(950, 1350), (1, 1.6, 2.5), .05, .008) * .5); i = int(R(0, .013) * SR); y[i:i + len(c)] += c * R(.5, 1)
    return nor(y)
def tapa(): return cap(bar(R(150, 175), 85, .09, .022), rui(.03, 500, 3200, .0006, .006) * .4)      # golpe en la tapa de la guitarra
ACO = dict(Am=(-12, -5, 0, 3, 7), G=(-14, -7, -2, 2, 5), F=(-16, -9, -4, 0, 3), E=(-17, -10, -5, -1, 2), Dm=(-7, 0, 5, 8), E7=(-17, -7, -1, 2, 5), C=(-9, -5, -2, 3, 7), A=(-12, -5, 0, 4, 7, 12))
def rasgueo(w, ac, g, d=.5, sube=0, sec=.996, bus=None, p=.22):
    L = [c for c in ACO[ac]]; L = L[::-1][:4] if sube else L
    for j, c in enumerate(L): pon(MUS if bus is None else bus, guit(NT(c), d, sec), w + j * R(.007, .013), g * R(.8, 1.05), p)
RUEDA = ['Am', 'G', 'F', 'E', 'Dm', 'Am', 'E7', 'Am']; CALMA = ['C', 'F', 'G', 'C', 'F', 'C', 'G', 'C']
MEL = [7, None, 8, 7, None, 3, 5, 7, 5, None, 7, 5, None, 2, None, None, 3, None, 5, 3, None, 0, 2, 3, 2, None, -1, None, -5, None, None, None, 5, None, 8, None, 12, None, 10, 8, 7, None, None, 8, 7, None, 3, None, 2, 5, None, 2, -1, None, 2, -1, 0, None, None, None, 12, None, None, None]
MELC = [3, None, None, 7, None, None, 10, None, 8, None, None, 12, None, None, None, None, 10, None, None, 5, None, 7, None, 5, 3, None, None, None, -2, None, None, None, 8, None, None, 5, None, 8, None, 7, 7, None, None, 3, None, None, None, None, 5, None, 2, None, -1, None, 2, None, 3, None, None, None, 15, None, None, None]
def musica(a, b, est, g=1., ori=None, bar0=0, n=None, B=B):      # est: paseo · calma (el sargento) · sigilo · camino. ori = de dónde cuelga el compás
    if b - a < .15: return
    O = np.zeros((NB, 2)); ori = a if ori is None else ori; br = math.floor((a - ori) / (4 * B) + 1e-6); may = est == 'calma'
    def P(x, w, v, p=0):
        if a - .01 <= w < b - .04: pon(O, x, w + (R(0, .009) if w > .01 else 0), v * R(.82, 1.08), p)
    while ori + br * 4 * B < b:
        t_ = ori + br * 4 * B; k8 = (br + bar0) % 8; ac = (CALMA if may else RUEDA)[k8]; ch = ACO[ac]; W = lambda k: t_ + k * B; m1 = (MELC if may else MEL)[k8 * 8:k8 * 8 + 8]
        P(guit(NT(ch[0]), 1.0), W(0), .13, -.1); P(guit(NT(ch[1]), .7), W(2), .095, -.1)
        if est == 'calma':
            for k, j in ((.5, 2), (1, 3), (1.5, 1), (2.5, 3), (3, 2), (3.5, 1)): P(guit(NT(ch[min(j, len(ch) - 1)]), .8), W(k), .055, .25)
        elif est == 'sigilo':
            for k in (1, 2.5) if br % 2 else (1, 3): [P(guit(NT(c), .16, .97), W(k) + .010 * j, .055, .25) for j, c in enumerate(ch[1:4])]
            P(tapa(), W(3.5 if br % 2 else 1.5), .05, .1)
        else:      # rumba: rasgueo en 3-3-2, notas apagadas entre medias
            for k, v, s in ((0, .050, 0), (1.5, .058, 0), (2.5, .040, 1), (3, .060, 0)): [P(guit(NT(c), .42 if v > .045 else .2), W(k) + .010 * j, v, .3) for j, c in enumerate(ch[::-1][:3] if s else ch[1:])]
            for k in (.5, 2, 3.5): P(tapa(), W(k), .045 * R(.5, 1), .2)
            for k, v, s in ((1, .060, 0), (2.5, .040, 1), (3, .065, 0)) if br % 2 == 0 else ((1, .060, 0), (1.75, .032, 1), (3, .055, 0), (3.5, .040, 1)): P(palma(s), W(k), v * (1.25 if est == 'camino' else .8), -.35 if s else -.2)
        P(arco(NT(ch[0] + 12), min(4 * B, b - t_), .15), t_, .010, 0); [P(arco(NT(c + 12), min(4 * B, b - t_), .15), t_, .007, p) for c, p in zip(ch[-3:], (-.4, 0, .4))]      # colchón, para que no queden agujeros
        for k, nt in enumerate(m1):
            if nt is None: continue
            L_ = next((j for j in range(1, 8 - k) if m1[k + j] is not None), 8 - k); d = min(1.1, L_ * B / 2 * .95); w = W(k / 2)
            if est == 'calma': P(fagot(NT(nt - 12), d), w, .10, -.1); k % 8 == 0 and P(guit(NT(nt + 12), .8), w, .05, .2)
            elif est == 'sigilo': k % 2 == 0 and P(guit(NT(nt), .30, .985), w, .10, -.15)
            else: P(guit(NT(nt + 12), max(.35, d)), w, .125, -.15); est == 'camino' and nt > 6 and P(guit(NT(nt + 12 - (4 if ac in ('G', 'C') else 3)), .3), w, .04, 0)
        br += 1
    i, j = int(a * SR), int(min(b, F0) * SR); k = int(.09 * SR)
    if b < TOT - .01: O[j:j + k] *= np.linspace(1, 0, k)[:len(O[j:j + k]), None]; O[j + k:] = 0      # lo del final no se corta: su cola entra por el principio
    r = math.sqrt((O[i:j] ** 2).mean()) + 1e-9; MUS[:] += O * (g / r); EV.append((round(a, 2), f'MÚSICA «{est}» hasta {b:.2f}' + (f': {n}' if n else ''), g))
def tenso(a, b, L, g, n, crece=1.5):      # cuerdas que aprietan (temblor irregular)
    if b - a < .15: return
    d = b - a; x = tt(d); EV.append((round(a, 2), f'MÚSICA cuerdas hasta {b:.2f}: {n}', g))
    for i, c in enumerate(L): pon(MUS, arco(NT(c), d, .08) * (.25 + .75 * (x / d) ** crece) * (.75 + .25 * np.sin(2 * pi * np.cumsum(2.2 + 2.5 * np.sin(4.3 * x + i)) / SR)), a, g, -.5 + i / max(1, len(L) - 1))
T_CLG = V.T_CAE_a + .27; S0 = V.T_DED_b + .08      # S0 = el silencio del descubrimiento
musica(0, V.ini(4) - .05, 'paseo', 1., ori=0, n='arranca con la imagen: guitarra y palmas'); musica(V.ini(4), T_CLG, 'calma', .85, n='el sargento, tan tranquilo'); musica(V.ini(6) + .42, V.T_SAL_a - .02, 'sigilo', 1., n='el plan'); musica(V.T_SAL_a, C1 - .02, 'paseo', 1.05, bar0=2, n='se va por el camino viejo')
musica(C1, STOP - .90, 'camino', 1.15, bar0=0, B=.46, n='baches: guitarra y palmas a tope'); musica(V.T_SAR_b - .30, S0, 'calma', .85, bar0=0, n='y ahí está el sargento'); tenso(V.T_ARR_b, C2 - .02, (-12, -1, 5), 1.0, '«¡si la puse abajo!»', .8)
# momento especial: la guitarra no lleva compás propio, va CON los baches; entre golpe y golpe, palmas y bajo cada vez más juntos
CH = ['Dm', 'Am', 'F', 'E', 'Am', 'E7', 'F', 'G', 'C', 'Dm', 'E7', 'A']; ESC = [5, 7, 8, 11, 12, 14, 15, 17, 19, 20, 23, 24]; HH = list(H_c) + [H_c[-1] + .6]; T3 = np.zeros((NB, 2))
for k in range(12):
    w, D = HH[k], HH[k + 1] - HH[k]; ult_ = k == 11; [rasgueo(w + .004, CH[k], .075 + .006 * k, 1.5 if ult_ else max(.35, min(1.1, D)), 0, .997, T3)]; pon(T3, tapa(), w, .09, .1)
    if ult_: [pon(T3, palma(), w + q, .16, p) for q, p in ((.0, -.3), (.012, .3))]; [pon(T3, guit(NT(c), 1.1), w + .10 + .055 * j, .10, -.3 + .1 * j) for j, c in enumerate((12, 16, 19, 24, 28, 31))]; continue
    m_ = max(1, int(round(D / (.26 - .006 * k))))
    for j in range(1, m_): q = w + D * j / m_ + R(-.012, .012); pon(T3, palma(j % 2 == 0), q, (.050 + .005 * k) * R(.7, 1.1), -.3 if j % 2 else -.15); pon(T3, guit(NT(ACO[CH[k]][j % 3]), .25, .985), q, .055, .2)
i, j = int(H_c[0] * SR), int((H_c[-1] + .4) * SR); MUS += T3 * (1.0 / (math.sqrt((T3[i:j] ** 2).mean()) + 1e-9)); EV.append((round(H_c[0], 2), f'MÚSICA momento especial hasta {H_c[-1]:.2f}: rasgueo en cada bache y remate en la mayor', 1.15))
a = PARA + .30; nb = math.ceil((TOT - a) / (4 * B)); musica(a, TOT, 'paseo', .95, ori=TOT - nb * 4 * B, bar0=(3 - (nb - 1)) % 8, n='mis mejores agentes; a compás con el fotograma 0')
# ================= C · EL VIAJE OTRA VEZ, POR DENTRO (frases 18-22) =================
A(brillo([NT(c, 880) for c in (12, 7, 3, 0, 3, 7)], .045), V.T_CRI_c, .085, 0, .35, n='el costado se vuelve cristal')
d = R1 - R0; i = int(V.T_ACE_b * SR); tr = nor((FX + MUS * .05)[i:i + int(d * 4.2 * SR)].mean(1)); y = tr[::-1]; x = tt(d); s = np.cumsum(np.interp(x / d, [0, .2, .8, 1], [1.5, 5., 5., 1.2])); y = np.interp(s / s[-1] * (len(y) - 1), np.arange(len(y)), uniform_filter1d(y, 3)); y = nor(banda(y, 250, 5200)); sw = np.sin(2 * pi * np.cumsum(curva([700, 1500, 1350, 900, 420], d)) / SR)
A((y + .16 * sw + .25 * nor(banda(rng.standard_normal(len(x)), 1500, 5000))) * np.interp(x / d, [0, .08, .85, 1], [0, 1, .9, 0]), R0, .26, 0, .12, n='REBOBINADO: el ruido del viaje al revés y deprisa'); fuerte(R0, d, .62); A(cap(clic(620), mod(150, MADERA, .15, .03) * .6), R1, .15, 0, .1, n='para en seco'); A(cap(rui(.10, 90, 800, .01, .03), tarde(bum(.35, 92, 45, .07), .12)), R1 + .05, .14, 0, .06, n='arranca otra vez')
for k, h in enumerate(H_c):
    w = Q(h); u = k / 11; D = min(.92, HH[k + 1] - h) if k < 11 else .52; gr = k < 2
    A(bache(1, .95 if gr or k == 11 else .45 + .4 * u), w, (.44 if gr else .32 + .04 * u) * (1 if k < 8 else .86) * R(.95, 1.06), -.1, .12, n=f'BACHE {k + 1} de 12 por dentro'); fuerte(w, .11, .58 if gr else .95 if k > 8 else .68); A(patatas(int(7 + (5 if gr else 0)), D * .75), h + .10, .16 if gr else .11, -.05, .06, n='las patatas ruedan debajo de la maleta' if k in (0, 1) else None)
# la maleta que sube: una nota que resbala hasta el escalón siguiente en cada bache, justo mientras la maleta sube, y se queda ahí
t0, t1 = H_c[0], H_c[-1] + .52; x = tt(t1 - t0 + .5); st = np.zeros(len(x)) + ESC[0] - 3.; am_ = np.zeros(len(x))
for k, h in enumerate(H_c): D = min(.34, .75 * (min(.92, HH[k + 1] - h) if k < 11 else .52)); i = int((h - t0) * SR); u_ = np.clip((x[i:] - (h - t0)) / D, 0, 1); an = ESC[k - 1] if k else ESC[0] - 3; st[i:] = an + (ESC[k] - an) * u_ * u_ * (3 - 2 * u_); am_[i:] = (.55 + .45 * k / 11) * (.42 + .58 * np.exp(-(x[i:] - (h - t0)) / .30)); EV.append((round(h, 3), f'la maleta sube al escalón {k + 1}: nota {["la", "la#", "si", "do", "do#", "re", "re#", "mi", "fa", "fa#", "sol", "sol#"][ESC[k] % 12]}', .1))
f = NT(st + 12) * (1 + .004 * np.sin(2 * pi * 5.5 * x)); p = 2 * pi * np.cumsum(f) / SR; y = (np.sin(p) + .32 * np.sin(2 * p) + .14 * np.sin(3 * p)) * uniform_filter1d(am_, 300) * np.clip((t1 - t0 + .45 - x) / .40, 0, 1) * np.minimum(1, x / .02); pon(ESP, y, t0, .052, 0)
for k, h in enumerate(H_c): D = min(.34, .75 * (min(.92, HH[k + 1] - h) if k < 11 else .52)); pon(ESP, cap(campana(NT(ESC[k] + 12), 1.1, .26), guit(NT(ESC[k] + 12), .8) * .6), h + D * .85, .075 + .002 * k, .1)
w = max(H_c[-1] + .44, V.T_F20_c + .02); A(brillo([NT(c) for c in (24, 28, 31, 36, 40, 43)], .040), w, .20, 0, .45, n='REMATE: la maleta asoma, brillo en la mayor'); fuerte(w, .5, .8)
risa(H_c[6] - .1, PARA - .45, 236, .10, .3, A_, .18, 'el ladrón, a carcajadas en la ventanilla'); a = PARA - .62; A(derrape(.95), a, .27, .1, .14, n='FRENAZO en el puesto'); fuerte(V.T_F20_c, .3, .7); A(boca(curva([420, 640, 560, 330], .42), A_, .42, .02, .2), V.T_SAL_c + .02, .13, .25, .15, n='sale volando por la ventanilla (clarinete con sordina)'); A(cap(mod(200, MADERA, .3, .05), rui(.03, 700, 4000, .0005, .008) * .4), V.T_CIE_c + .40, .13, 0, .1, n='el costado vuelve a ser madera'); A(aire(.36), PARA + .02, .08, .1, .15, n='suspiro de frenos')
w = Q(V.T_SEN_c); A(cap(bum(.5, 120, 48, .10), mod(210, HIERRO, .3, .05) * .5, rui(.10, 300, 2200, .001, .025) * .5), w, .36, .3, .14, n='culazo en el escalón'); fuerte(w, .09, .55)
for j in range(10): A(cap(patata(), tierra(.08, .02) * .3), PARA - .34 + .035 * j + .74 + .05 * (j % 3), .15 * R(.5, 1.1), R(-.4, .4), .08, n='diez patatas caen y ruedan' if j == 0 else None)
A(cap(clic(1300), tarde(clic(1800) * .6, .06)), V.T_SAL_c + .72, .085, .3, .08, n='las gafas dan en el suelo'); a = V.T_BA2_c + .06; A(cucurucho(max(.3, V.T_F21_c - a - .15)), a, .11, -.3, .05, n='el sargento se come el cucurucho'); fuerte(a, .10, .7)
w = Q(V.T_GOL_c); A(cap(patata(), mod(520, MADERA, .12, .025) * .8), w, .30, .3, .12, n='TOC: una patata en la cabeza'); fuerte(w, .08, .5); A(patata(), V.T_GOL_c + .75, .11, .4, .08, n='y bota en el suelo')
a = V.ini(22); ponv(motor(TOT - a, [38, 42, 45, 40, 36], [.03, .15, .35, .65, 1], .35), a, .12, [-.8, -.6, -.35], .30, 'otro camión se acerca'); andar(V.T_MEJ_c - .05, V.T_F22_c + .12, .27, .085, -.3, -.5, 'bota', 'el sargento vuelve a la barrera'); A(cap(chirrido(.30, 820, 660), rui(.3, 300, 2400, .06, .1) * .3), V.T_F22_c - .16, .050, -.6, .35, n='frenada, lejos: vuelta a empezar')
# ================= ECO DEL VALLE =================
def moja(bus, ir): return np.stack([fftconvolve(bus[:, c], ir[:, c])[:NB] for c in (0, 1)], 1)
def eco(d, lo, hi, pre):
    n = int(d * SR); o = np.zeros((n, 2))
    for c in (0, 1): y = banda(rng.standard_normal(n), lo, hi) * np.exp(-tt(d)[:n] * 6.2 / d); y[:int(pre * SR)] = 0; o[:, c] = y / math.sqrt((y ** 2).sum())
    return o
FX += moja(VALLE, eco(1.3, 180, 4200, .030)) * 1.4; MUS += moja(MUS, eco(.5, 250, 4500, .010)) * .16; ESP += moja(ESP, eco(1.1, 300, 6000, .015)) * .35
# ================= MEZCLA =================
def calla(X_, a, b, f=.012, k=0.): i, j, n = int(a * SR), int(b * SR), int(f * SR); X_[i:j] *= k; X_[i - n:i] *= np.linspace(1, k, n)[:, None]
calla(MUS, T_CLG, V.ini(6) + .40, .012, .10); calla(MUS, STOP - .88, V.T_SAR_b - .32, .06, .12); calla(MUS, S0, V.T_ARR_b - .01, .05); calla(FX, S0 + .15, V.T_MAL_b - .01, .08, .15); calla(FX, R1 - .012, R1 - .002, .004)      # la música se corta con el ¡CLANG!, con el frenazo y en el descubrimiento
MUS *= .046; r_ = math.sqrt((MUS ** 2).mean()); MUS += BRILLO * np.stack([banda(MUS[:, c], 650, 3800, 1) for c in (0, 1)], 1); MUS *= .95 * r_ / math.sqrt((MUS ** 2).mean())      # que mande la guitarra también en el altavoz de un móvil
act = np.abs(FX).max(1); e = uniform_filter1d(maximum_filter1d(act, int(.03 * SR)), int(.04 * SR)); MUS *= (1 - .45 * np.clip((e - .10) / .45, 0, 1))[:, None]      # la música se aparta de los golpes
def vuelta(X_): o = X_[:N].copy(); c = X_[N:]; o[:len(c)] += c * np.linspace(1, 0, len(c))[:, None] ** 2; return o      # lo que sigue sonando al acabar entra por el principio: el bucle no se corta
FX, MUS, AMB, ESP = vuelta(FX), vuelta(MUS), AMB[:N], ESP[:N]
VP = os.environ.get('VOZ_WAV'); VZ, VJ = VP or os.path.join(H, '../audio/voz109.wav'), os.path.join(H, 'voz109.json'); voz = None
if not VP and os.path.exists(VZ) != os.path.exists(VJ): sys.exit('FALTA una de las dos cosas de la voz: ../audio/voz109.wav y voz109.json salen juntas de voz109.py')
if os.path.exists(VZ) and not os.environ.get('SINVOZ'):
    with wave.open(VZ) as w_: s_, c_ = w_.getframerate(), w_.getnchannels(); voz = np.frombuffer(w_.readframes(w_.getnframes()), np.int16).reshape(-1, c_).mean(1) / 32768
    if s_ != SR: voz = resample_poly(voz, SR, s_)
    voz = np.pad(voz[:N], (0, max(0, N - len(voz)))); h = SR // 100; m = N // h; en_ = np.sqrt((voz[:m * h].reshape(m, h) ** 2).mean(1)); on = (en_ > en_.max() * .03).astype(float); on = maximum_filter1d(on, 21); hab = np.zeros(m); z = 0
    for k in range(m): z += (on[min(m - 1, k + 8)] - z) * (.24 if on[min(m - 1, k + 8)] > z else .08); hab[k] = z      # baja 80 ms antes de que hable y vuelve despacio
    HA = np.interp(np.arange(N), np.arange(m) * h, hab); rv = math.sqrt((voz[np.abs(voz) > .01] ** 2).mean()); voz = np.tanh(voz / rv * .20)
    HF = HA.copy()
    for q, d_, k_ in FUERTE: i, j, n_ = int(q * SR), int((q + d_) * SR), int(.02 * SR); r_ = np.ones(N); r_[max(0, i):j] = k_; HF *= uniform_filter1d(r_, n_)      # lo que tiene que oírse sí o sí se agacha menos
    MUS -= (.35 * HA)[:, None] * np.stack([banda(MUS[:, c], 1000, 3300, 1) for c in (0, 1)], 1)
    MUS *= (1 - .55 * HA)[:, None]; FX *= (1 - .66 * HF)[:, None]; AMB *= (1 - .3 * HA)[:, None]; ESP *= (1 - .42 * HA)[:, None]      # música −7 dB, efectos −9 dB bajo la voz; la nota de la maleta, solo −5
MUS += ESP
def tono(x): x = sosfilt(butter(2, 28, 'high', fs=SR, output='sos'), x, axis=0); return x - .38 * sosfilt(butter(1, 95, 'low', fs=SR, output='sos'), x, axis=0) + .55 * sosfilt(butter(1, 2200, 'high', fs=SR, output='sos'), x, axis=0)      # pensado para el altavoz del móvil: menos bombo y más chasquido (comparado con el 82)
FX, MUS, AMB = tono(FX * (.62 if voz is None else .92)), tono(MUS * (1 if voz is None else 1.2)), tono(AMB * (2 if voz is None else 4.2)); FON = FX + MUS + AMB; VOZ = tono(np.repeat(voz[:, None], 2, 1)) if voz is not None else 0; MZ = FON + VOZ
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
if voz is not None: print('voz − fondo, por frase (las dos ya con su tono):', ' '.join(f'{l + 1}:{dB(VOZ[int(a * SR):int(b * SR)]) - dB(FON[int(a * SR):int(b * SR)]):+.0f}' for l in range(len(V.LINES)) for a, b in [(V.T0[l], V.ult(l + 1))]))
if 'lista' in sys.argv: [print(f'{a:6.2f}  {n}') for a, n, g in sorted(EV) if not n.startswith('paso ')]
