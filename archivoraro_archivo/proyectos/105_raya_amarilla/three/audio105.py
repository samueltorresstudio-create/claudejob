#!/usr/bin/env python3
"""audio105.py — sonido del 105 «La raya amarilla». python3 audio105.py SALIDA.wav [lista]
Todos los tiempos salen de video105.py/escenas105*.py: con voz105.json se recoloca solo. Los pasos, los motores y la brocha se leen de la propia animación.
Voz: si existen ../audio/voz105.wav y voz105.json, entra la voz del usuario; la música y los efectos bajan cuando habla. SINVOZ=1 la deja fuera; VOZ_WAV=otro.wav solo para pruebas de mezcla.
Sale SALIDA.wav (48 kHz, ya con su volumen final: al montar NO se le pasa loudnorm, que subiría el silencio del sellazo) y SALIDA.json (lista de sonidos). PISTAS=1 guarda además las pistas sueltas para medir.
Sin soplidos en los movimientos de cámara (queja del 82) y sin golpecitos regulares (queja del 85): motores y helicópteros son un retumbo continuo y las alarmas, notas que resbalan.
Dos notas que se repiten: «los dos minutos» del guardia (frase 2) y las suyas (frase 13) suenan igual."""
import json, math, os, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
from scipy.ndimage import maximum_filter1d, minimum_filter1d, uniform_filter1d
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import video105 as V
T = V; OUT = sys.argv[1]; SR = 48000; TOT = V.TOT; COLA = 3.0; N = int(round(TOT * SR)); NB = N + int(COLA * SR); pi = math.pi
rng = np.random.default_rng(105); R = rng.uniform; Q = lambda t: math.ceil(t * 30 - 1e-6) / 30      # Q = primer fotograma en el que se ve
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
def dentro(t):      # ¿la cámara está en la oficina del depósito (o en el recuerdo)?
    if T.T_MEM <= t < T.T_V12: return True
    c = V.cam_t(min(max(t, 0), TOT - .01)); return 33.2 < c[0] < 39.95 and -10.9 < c[2] < -4.1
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
# ----- propios del 105 -----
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
def chapa(f=95, d=1.1, c=.22): return cap(bum(d, 105, 33, c), nor(sum(mod(f * r * R(.95, 1.05), HIERRO, d, c * R(.5, 1.1), .75) for r in (1, 1.37, 2.2, 3.05))) * .75, rui(.10, 900, 8000, .0005, .022) * .7)      # golpe de coche entero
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
LOG, AIRE, _a = {}, {}, [None, 0]; _anda, _pj = V.anda, V.pj
def anda2(who, d, v, vx, A=150, B=120, cru=1): _a[0] = (who, d * .55 / (2 * A * V.MD[who][0] / 1700), v); return _anda(who, d, v, vx, A, B, cru)
def pj2(s, who, id, foot, K, legs=None, air=0, **ex):
    c = _pj(s, who, id, foot, K, legs=legs, air=air, **ex)
    if _a[0] and _a[0][0] == who and legs is not None: LOG.setdefault(id, []).append((s.t, _a[0][1], _a[0][2], V.P3(c['foot'])))
    AIRE.setdefault(id, []).append((s.t, air, V.P3(c['foot']))); _a[0] = None; return c
V.anda, V.pj = anda2, pj2; [V.frame(i) for i in range(V.NF)]; V.anda, V.pj = _anda, _pj
def suelo_de(P): x, z = P[0], P[-1]; return 'baldosa' if 33.2 < x < 39.95 and -10.9 < z < -4.1 else 'grava' if x > 17 and z < -3.4 else 'acera'
PESO = dict(gg=1.5, gl=1.0, mu=1.25, po=1.35, se=.65, no=.7, me=1.0, **{'in': 1.05}); npas = 0; ULT = {}; GLOB = []
for id, L in LOG.items():
    for (t0, p0, v0, _), (t1, p1, v1, P) in zip(L, L[1:]):
        if t1 - t0 > .05 or abs(p1 - p0) > .6: continue
        for k in (0, .5):
            if math.floor(p1 + k) != math.floor(p0 + k) and max(v0, v1) > .5:
                if fuera_de_plano(P, t1): continue
                q = V.pr(V.cam_t(t1), P); g = .085 * PESO.get(id[:2], 1) * min(1.5, max(.3, 4.2 / q[2])) * min(1.35, .75 + .12 * max(v0, v1)); g *= .6 if T.T_MAN - 1.2 < t1 < T.T_DOB else 1; _p = paso(suelo_de(P)); _g = g * R(.7, 1.2)
                if t1 - ULT.get(id, -9) < .13 or any(abs(t1 - u) < .045 for u in GLOB): continue      # nadie da más de 7 pasos por segundo ni pisan dos a la vez: si no, repiquetea
                ULT[id] = t1; GLOB.append(t1); A(_p, Q(t1), _g, donde(t1, P), .10, n='paso ' + id); npas += 1
                if id == 'mu' and T.T_PIS < t1 < T.T_V5 + .6: A(pega(), Q(t1) + .05, _g * .75, donde(t1, P), .05)      # las botas del municipal, pegajosas de pintura
for id, L in AIRE.items():
    for (t0, a0, _), (t1, a1, P) in zip(L, L[1:]):
        if a0 > .03 and a1 <= .012 and t1 - t0 < .05: A(cap(paso(suelo_de(P)), bar(130, 52, .16, .05)), Q(t1), .17 * PESO.get(id[:2], 1), donde(t1, P), .12, n='cae ' + id)
# ================= 1 · PINTÓ UNA RAYA =================
raya_p = lambda t: (lambda p: [p[0], .1, p[1]])(V.rayaEn(V.RAYA(min(t, T.T_CIE)))[0]); d = T.T_CIE + .04; ve = muestras(lambda t: max(.05, (V.RAYA(t + .02) - V.RAYA(t - .02)) * 23.8 / .04), 0, d)
r1 = T.T_RUN - .12; ponv(arrastre(ve[:int(r1 * 60)], r1, 260, 2600), 0, .30, muestras(lambda t: donde(t, raya_p(t)), 0, r1, 12), .08, 'la brocha gigante restriega el suelo'); ponv(arrastre(ve[int(r1 * 60):], d - r1, 420, 4200), r1, .34, muestras(lambda t: donde(t, raya_p(t)), r1, d, 12), .12, 'la raya sale disparada: cerdas a la carrera')
ag = lambda t: t * T.T_RUN / 1.18 if t < 1.18 else T.T_RUN + (t - 1.18) * (T.T_CIE - T.T_RUN) / 1.64 if t < 2.82 else T.T_CIE + t - 2.82      # horas del gancho nuevo (SUCESOS105.md), pensadas con T_RUN 1,18 y T_CIE 2,82
for t_, g_, d_, n_ in ((.22, .46, .26, 'brochazo fuerte: chof y arrastre'), (.57, .20, .12, 'brochazo corto'), (.84, .50, .24, 'tercer brochazo, el más fuerte')):
    A(cap(chof(.30, .7), bar(130, 55, .14, .05) * .8, rui(d_, 380, 3200, .02, d_ * .5) * .9), ag(t_), g_, -.08, .08, n=n_); A(cap(tela(.10), muelles_() * .25), ag(t_) + d_ + .02, .07, -.08, .06); A(ruido_gotas(5, .25), ag(t_) + d_, .10, -.1)
A(tela(.14, 300, 2400), ag(.07), .08, 0, .06, n='levanta la brocha'); A(tela(.14, 300, 2400), ag(.72), .08, 0, .06); A(cap(fiu(.26, 260, 900), ruido_gotas(5, .25)), ag(2.42), .16, 0, .1, n='la levanta por encima de la cabeza'); A(cap(chof(.4, .8), bar(120, 45, .20, .07)), ag(2.69), .44, 0, .15, n='brochazo final a dos manos')
A(chirrido(.20, 1100, 760), ag(1.86), .13, -.1, .15, n='derrapa en la esquina'); A(cap(bar(260, 150, .08, .03), rui(.04, 900, 4500, .001, .012)), ag(3.11), .20, -.2, .1, n='planta el cono'); A(cap(hierro(300, .25, .05), gota(700) * .3), ag(3.17), .20, .25, .1, n='planta el cubo')
A(cap(boing(210, 520, .24, 23) * .6, tela(.18), paso('acera')), Q(T.T_RUN), .30, 0, .1, n='sale corriendo')
for j in range(7): q = T.T_RUN + .1 + (T.T_CIE - T.T_RUN - .4) * (j + R(-.35, .35)) / 7 + .06; A(ruido_gotas(3, .09), q, .06 * R(.5, 1), donde(q, raya_p(q)), .05)
A(boca(curva([290, 470, 430], .22), A_, .22, .012, .2), T.T_RUN + .15, .06, .3, .12, n='susto de los que miran'); risa(T.T_RUN + .62, T.T_CIE - .20, 205, .075, .35, A_, .17, 'se parte el motorista (clarinete)')
w = Q(T.T_CIE); A(chirrido(.30, 1250, 820), w - .30, .17, 0, .15, n='derrapa'); A(cap(chof(.45), bar(150, 46, .30, .10) * .9, rui(.05, 1500, 9000, .0005, .012) * .6), w, .50, 0, .22, n='¡chas!, cierra el rectángulo'); A(cap(lamento(.35, 150, 110) * .5, tarde(muelles_(), .05)), w + .03, .15, .1, .15, n='el furgón se mece')
w = Q(T.T_LLA - .06); A(cap(clic(1500), tela(.12) * .5), w, .16, -.1, .06, n='teléfono a la oreja')
x = tt(.40); A((np.sin(2 * pi * 440 * x) + np.sin(2 * pi * 480 * x)) * np.clip(x / .02, 0, 1) * np.clip((.4 - x) / .03, 0, 1), T.T_LLA + .10, .045, -.2, .02, n='tono de llamada'); A(banda(boca(curva([165, 190, 150], .22), A_, .22), 700, 3000), T.T_GRU + .02, .06, -.2, .02, n='contesta la grúa (trompa por teléfono)')
A(campana(1568, .9, .25), Q(T.T_LLA + .42), .07, .1, .3, n='guiño: una nota')
for q in (.26, .71, 1.02): A(cap(gota(R(800, 1200)), rui(.03, 500, 3000, .001, .008) * .3), T.T_LLA + q, .055, .15, .1, n='gotea la brocha' if q < .3 else None)
# ================= 2 · LOS GUARDIAS EN EL BANCO =================
fi = T.T_V2 + .75; A(garabato(T.T_LLV - .05 - fi, 1.5), fi, .13, -.35, .12, n='el largo firma como loco')
for j in range(4): q = fi + .1 + .30 * j + R(-.03, .05); A(cap(papel(4, .22), tela(.15, 600, 5000) * .4), q, .13 * R(.7, 1.1), .1 + .15 * j, .12, n='vuelan las hojas' if j == 0 else None)
A(cap(mod(170, MADERA, .2, .05), rui(.04, 500, 3000, .0006, .012) * .5), fi + .93, .10, -.2, .15)
w = Q(T.T_LLV - .13); A(cap(llaves(1, .002), llaves(8, .30)), w, .26, .3, .14, n='las llaves del furgón'); A(llaves(4, .14), T.T_LLV + .35, .10, .3, .14)
b = T.T_BOL - .10; A(cap(rui(.12, 220, 1900, .002, .034), bar(165, 58, .14, .045), llaves(5, .08) * .45), Q(b), .38, .3, .08, n='palmetazo al bolsillo'); A(cap(rui(.11, 260, 2100, .002, .030), bar(185, 64, .13, .04), llaves(3, .06) * .3), Q(b + .30), .24, .3, .08, n='y otro')
A(cap(clic(1300), tela(.10) * .7), Q(T.T_DOS), .13, .3, .08, n='dos dedos'); risa(T.T_DOS + .62, T.T_V3 + .30, 122, .20, .25, O_, .20, 'carcajada del guardia gordo (tuba)')
# ================= 3 · EL MUNICIPAL =================
w = Q(T.T_PIS); A(cap(chof(.62, 1.3), tarde(chof(.4) * .4, .05), bar(120, 40, .30, .10)), w, .74, .05, .22, n='¡CHOF!, la bota en la pintura'); A(ruido_gotas(14, .7), w + .10, .13, 0, .15); A(cap(chof(.35, .7), pega()), Q(T.T_PIS + .34), .30, -.1, .12, n='la otra bota')
for k, (a, h) in enumerate(V.HU): A(cap(rui(.12, 240, 1800, .003, .03), pega() * .7), Q(a), .12 * R(.7, 1.15) * (1 - .07 * k), donde(a, [h[0], 0, h[1]]), .06, n='huellas amarillas' if k == 0 else None)
o = T.T_NAR + .22
for q, g in ((.12, .11), (.36, .14)): A(rui(.13, 900, 5200, .07, .025), o + q, g, -.1, .06, n='huele la raya' if q < .2 else None)
A(boca(curva([170, 230, 120], .24), U_, .24, .03, .25), o + .56, .085, -.1, .08, n='¡puaj! (trompa)')
a = T.T_HAY - .25; A(garabato(T.T_MUL - .14 - a, 1.1), a, .14, .1, .06, n='escribe la multa'); w = Q(T.T_MUL); A(rasga(.24), w - .13, .30, .15, .10, n='arranca la multa: ¡ras!'); A(cap(papel(2, .05), clic(900) * .5, tela(.10)), w + .10, .16, .2, .08); A(papel(5, .4), T.T_MUL + .2, .05, .2)
# ================= 4 · LEVANTA LA MANO (sin música: espera incómoda) =================
x = tt(2.2); A(nor(banda(rng.standard_normal(len(x)), 160, 1100)) * np.exp(-((x - 1.05) / .45) ** 2), T.T_V4 - .1, .055, .4, .1, n='pasa un coche a lo lejos'); A(cap(tela(.2), papel(2, .1) * .4), T.T_V4 + .28, .07, .1); A(boca(curva([145, 190], .20), O_, .20, .02, .15), T.T_PRE - .06, .05, .1, .1, n='«¿ejem?» (trompa)')
for q, p in ((.40, -.4), (.63, -.6)): A(rui(.13, 500, 3200, .04, .03), T.T_PRE + q, .05, p, .06, n='los vecinos miran al suelo: arrastran un pie' if q < .5 else None)
gr_ = V.tw(4, 'paga', fin=True) + .06
for j, q in enumerate((0, .43)):      # un grillo en pleno día: nadie dice nada
    for k in range(3): x = tt(.03); A(np.sin(2 * pi * 4500 * x) * np.sin(pi * x / .03), gr_ + q + .043 * k, .045 * (1 - .2 * j), -.5, .25, n='un grillo' if j == k == 0 else None)
A(tela(.28, 250, 2600), T.T_BRO - .06, .07, -.3, .06, n='asoma una brocha en alto'); w = Q(T.T_BRO + .42); A(cap(mod(1080, (1, 1.62, 2.4, 3.9), .40, .10), gota(700) * .7, rui(.05, 900, 5000, .0008, .012) * .5), w, .27, .15, .2, n='¡plinc!, goterón en el casco'); A(ruido_gotas(4, .2, 900, 1500), w + .05, .05, .15)
A(cap(paso('acera'), tela(.12) * .5), Q(T.T_MAN), .14, -.2, .08, n='brazo arriba: es él'); A(gota(860), T.T_MAN + .47, .07, -.2, .15)
A(cap(papel(3, .06), tela(.10)), T.T_DOB - .20, .16, 0, .06, n='coge la multa'); w = Q(T.T_DOB + .16); A(cap(hierro(260, .4, .08), chof(.25, .5) * .7), w, .30, -.35, .15, n='la brocha, al cubo'); A(cap(papel(4, .16, 1800), clic(700) * .2), T.T_DOB + .22, .15, .05, .05, n='la dobla'); pa = T.T_DOB + .77
for q, f in ((0, 160), (.28, 190)): A(cap(rui(.11, 260, 2300, .002, .032), bar(f, 62, .12, .04)), Q(pa + q), .24 - .06 * (q > 0), 0, .06, n='palmadita al bolsillo')
# ================= 5 · LA GRÚA (segundo golpe) =================
G = lambda t: donde(t, [V.gx(t) - 1, .8, 1.75], .8); a0 = T.T_V5 - .2; te = T.T_TIR - .42; TI = Q(T.T_TIR); d = te + .42 - a0
sp = muestras(lambda t: abs(V.gx(t + .02) - V.gx(t - .02)) / .04, a0, T.T_TIR); ponv(motor(d, 46 + 5.5 * np.minimum(sp, 9) + 30 * np.clip(np.linspace(a0, T.T_TIR, len(sp)) - te, 0, 1) / .42, np.interp(np.linspace(a0, T.T_TIR, len(sp)), [a0, a0 + .15, te, T.T_TIR], [.0, .75, .6, 1])), a0, .28, muestras(G, a0, T.T_TIR, 12), .10, 'la grúa entra marcha atrás')
A(chirrido(.24, 900, 620), T.T_V5 + .42, .11, .3, .12); A(cap(aire(.38)), T.T_V5 + .64, .14, .3, .15, n='frenos de aire'); w = Q(T.T_V5 + .68); A(cap(hierro(210, .6, .13), tarde(hierro(330, .4, .08) * .6, .07), bar(130, 46, .22, .07)), w, .40, .15, .22, n='¡clanc!, se engancha')
A(lamento(.40, 78, 150), te, .26, .1, .2, n='el cable se tensa'); A(soga(.38, 12, 60, 240, 620), te + .02, .13, .1, .15); x = tt(.42); A(np.sin(2 * pi * np.cumsum(np.linspace(300, 760, len(x))) / SR) * (x / .42) ** 1.6 + .4 * nor(banda(rng.standard_normal(len(x)), 600, 2600)) * (x / .42) ** 2, te, .10, .2, .1, n='el hidráulico sube de tono')
CORTE1 = (TI - .055, TI)
A(cap(bum(1.9, 112, 27, .50) * 1.2, chapa(82, 1.4, .30), clava(92) * .6), TI, 1.02, 0, .45, n='¡TIRÓN!, la grúa a dos ruedas'); A(lamento(.75, 210, 92), TI + .03, .30, .1, .3, n='el furgón se queja'); A(cap(hierro(155, 1.1, .28), tarde(hierro(236, .7, .14) * .7, .05)), TI + .01, .34, .15, .35); A(rui(.30, 380, 5200, .0006, .075), TI, .62, .05, .3, n='estalla la chapa'); A(rui(.70, 2400, 12000, .004, .20), TI + .01, .26, .25, .15, n='chispas')
w = Q(T.T_TIR + .10); A(cap(hierro(182, .8, .17), chapa(130, .6, .12) * .7), w, .42, -.35, .3, n='el portón se abre de golpe'); A(chirrido(.30, 640, 900), w + .16, .07, -.35, .15)
A(papel(26, 1.35, 1100, 8000), T.T_TIR + .14, .20, -.1, .15, n='billetes al viento'); A(boing(180, 420, .40, 14), T.T_TIR + .06, .15, .35, .12, n='el gruista rebota'); A(boca(curva([260, 420, 300], .30), A_, .30, .01, .1), T.T_TIR + .05, .09, .35, .12)
w = Q(T.T_TIR + .72); A(cap(chapa(98, .9, .18), aire(.2) * .3), w, .52, .3, .3, n='la grúa cae sobre las ruedas'); A(muelles_(), w + .10, .10, .3, .1)
b_ = T.T_TIR + 2.9; tr_ = np.linspace(T.T_TIR, b_, 90); ponv(motor(b_ - T.T_TIR, np.interp(tr_ - T.T_TIR, [0, .3, .8, 1.5, 2.9], [88, 74, 96, 84, 62]), np.interp(tr_ - T.T_TIR, [0, .1, .9, 1.5, 2.1, 2.9], [.4, 1, .95, .7, .28, 0]), .7), T.T_TIR, .34, muestras(G, T.T_TIR, b_, 12), .12, 'se lo lleva: el motor se aleja')
for q in (1.02, 1.31, 1.74): A(cap(hierro(R(180, 300), .4, .08), papel(2, .1) * .4), T.T_TIR + q, .11 * (1.9 - q), .4, .2, n='el portón va dando golpes' if q < 1.1 else None)
a = T.T_GUA - .28; risa(a, T.T_REC - .24, 124, .17, -.25, O_, .20, 'salen riéndose (tuba)'); risa(a + .09, T.T_REC - .3, 236, .08, .25, A_, .165)
w = Q(T.T_REC - .20); A(cap(chirrido(.16, 700, 420) * .6, paso('acera'), bar(120, 50, .14, .05)), w, .28, -.1, .12, n='frenazo dentro del rectángulo'); A(cap(paso('acera'), tela(.1)), Q(T.T_REC - .12), .16, .2, .1)
A(boca(curva([330, 520, 505], .30), A_, .30, .008, .3), Q(T.T_REC + .12), .11, -.15, .15, n='se quedan helados'); A(cap(boing(620, 330, .22, 24) * .7, tarde(cap(clic(2300), loza(2500, .15) * .4), .02)), Q(T.T_REC + .33), .13, .3, .12, n='se le caen las gafas')
for q, f in ((.72, 520), (1.04, 610)): A(cap(rui(.12, 400, 2600, .04, .03), boing(f, f * 1.3, .10, 30) * .25), T.T_REC + q, .075, -.2, .1, n='palpa el aire' if q < .8 else None)
A(papel(4, .8, 1500, 7000), T.T_GUA + .2, .035, -.2, .1)
# ================= 6 · «AQUÍ» =================
A(cap(tela(.12), papel(2, .06) * .7), T.T_V6 + .45, .09, .2, .06, n='la libreta del inspector'); w = Q(T.T_AQU); A(cap(tela(.10), rui(.05, 600, 3000, .001, .015)), w, .12, -.3, .06, n='señala la raya'); x = tt(.62); A(nor(sum(np.sin(2 * pi * h * 392 * x) / h for h in (1, 2, 3, 4))) * (.55 + .45 * np.sin(2 * pi * np.cumsum(9 + 3 * np.sin(5 * x)) / SR)) * np.sin(pi * x / .62), T.T_AQU + .02, .045, -.3, .12, n='le tiembla el dedo (violín)')
for q, f in ((.02, 392), (.20, 330)): A(boca(np.full(len(tt(.12)), f), U_, .12, .01, .06), T.T_NOP + q, .075, .2, .1, n='que no con el dedo (clarinete)' if q < .1 else None)
A(garabato(.62, 1.2), T.T_NOP + .42, .10, .2, .06, n='lo apunta'); A(boca(curva([330, 390, 270, 240], .45), A_, .45, .05, .08), T.T_NOP + .52, .07, -.3, .15, n='puchero del guardia (sordina)')
# ================= 7 · TRES HELICÓPTEROS =================
for j in range(3):
    a = T.T_HEL - .62 + .19 * j; b = T.T_V8 + .55; u = np.linspace(a, b, 60); g = np.interp(u, [a, a + .55, T.T_NAD, T.T_NAD + 1.0, b - .5, b], [0, 1, .85, .42, .30, 0]); hx = lambda t, j=j: (lambda h: donde(t, h[j]['p'], .8) if h else 0)(HELI(t))
    HELI = lambda t: (lambda s: (V.cielo(t, s), s.ex.get('helis'))[1])(type('S', (), dict(ex={}, ch=[], fx=[], ob=[]))()); ponv(rotor(b - a, g), a, (.22, .20, .20)[j], muestras(hx, a, b, 10), .06, 'helicóptero %d' % (j + 1))
    A(cap(clic(900), hierro((240, 300, 200)[j], .4, .08) * .5), Q(T.T_HEL - .16 + .19 * j), .13, (-.4, .4, 0)[j], .3, n='se enciende un foco')
A(cap(campana(1975, 1.0, .3) * .7, campana(2637, .8, .25) * .5), Q(T.T_NAD + .20), .085, .1, .4, n='el foco pasa por encima del furgón… y sigue'); A(boca(curva([210, 180, 270], .22), U_, .22, .02, .1), T.T_NAD + .62, .05, 0, .15)
A(cap(clic(1100), tela(.10) * .5), Q(T.T_PRO + .10), .08, 0, .08, n='gira con los prismáticos'); A(cap(clic(620), mod(410, MADERA, .1, .025) * .6), Q(T.T_MAL + .22), .14, 0, .08, n='baja los prismáticos'); A(boca(curva([150, 120], .3), U_, .3, .04, .4), T.T_MAL + .55, .05, 0, .1, n='suspira')
# ================= 8 · LA COLA =================
A(cap(rui(.10, 300, 1700, .004, .03), boca(curva([190, 150], .10), O_, .10, .005, .5) * .6), T.T_V8 + .86, .085, -.4, .3, SALA, n='alguien tose'); A(cap(clic(1200), papel(2, .06)), T.T_V8 + 1.35, .05, .3, .2, SALA)
a, d = T.T_TRE - .15, 1.2; x = tt(d); u = V.ss; f = curva([90, 190, 420, 610, 520, 210, 90], d); y = (np.cumsum(f) / SR % 1); A(banda((np.exp(-y * 7) - .15) + .4 * nor(banda(rng.standard_normal(len(x)), 1800, 6500)), 200, 6500) * np.sin(pi * x / d) ** .4, a, .10, .25, .2, SALA, n='el reloj se vuelve loco: carraca'); A(fiu(d, 420, 980), a, .055, .25, .15, SALA)
def hora_en(m): L = np.linspace(a, a + 3, 1800); return next((q for q in L if (lambda h: h[0] * 60 + h[1])(V.reloj(q)) >= m), None)
for k, m in enumerate((180, 240, 300)):
    q = hora_en(m)
    if q: A(campana((523, 587, 659)[k], 1.3, .38), Q(q), (.14, .15, .19)[k], .25, .4, SALA, n='campanada %d de tres' % (k + 1))
h_ = T.T_TRE - .12
for j in (0, 2, 3, 5): A(cap(tela(.10, 350, 3000), paso('baldosa') * .7), Q(h_ + .22 * j) + R(0, .03), .085 * R(.7, 1.1), (-.4, 0, .1, .5, -.2, .2)[j], .15, n='la cola cambia de postura' if j == 0 else None)
A(boca(curva([392, 440, 370, 330], .5) * (1 + .02 * np.sin(2 * pi * 6 * tt(.5))), U_, .5, .06, .1), h_ + .72, .06, -.35, .25, SALA, n='llora el novio (violín con sordina)'); A(papel(3, .3, 800, 4000), h_ + .9, .035, -.35)
A(cap(campana(1318, .9, .22), campana(1047, .9, .25) * .3), Q(T.T_FAL - .10), .16, .3, .25, SALA, n='¡tin!, le toca'); a = T.T_FAL + .30
for q, f in ((.03, 370), (.26, 349), (.53, 370)):
    if a + q < T.T_FOT - .05: A(boca(np.full(len(tt(.13)), f), U_, .13, .01, .06), a + q, .065, .4, .15, SALA, n='«a-a»: el funcionario dice que no (clarinete)' if q < .1 else None)
x = tt(.62); A(nor(banda(rng.standard_normal(len(x)), 500, 2600)) * .5 * np.interp(x, [0, .04, .62], [0, 1, 0]) + np.sin(2 * pi * np.cumsum(curva([520, 400, 210, 120], .62) * (1 + .05 * np.sin(2 * pi * 13 * x))) / SR) * np.interp(x, [0, .04, .62], [0, 1, 0]), Q(T.T_FOT), .15, 0, .15, SALA, n='se desinfla')
# ================= 9 · EL POLICÍA =================
for k, q in enumerate((.62, 1.66, 2.30)):
    if T.T_ENT + q < T.T_PEG - .3: A(cap(mod((1150, 930)[k % 2], MADERA, .12, .02), clic(2100) * .4), T.T_ENT + q, .075, .35, .3, SALA, n='solo se oye el reloj' if k == 0 else None)
A(cap(campana(880, .5, .16) * .6, campana(1108, .5, .14) * .5), T.T_FOT + .72, .030, -.6, .5, SALA, n='un teléfono, en otra sala')
for q in (.55, .80, .93): A(clic(R(1300, 1900)), T.T_FOT + q, .035, .5, .3, SALA)
w = Q(T.T_ENT); A(cap(hierro(240, .4, .09) * .5, mod(150, MADERA, .4, .10), bar(130, 48, .24, .08)), w, .34, .5, .35, SALA, n='se abre la puerta: un policía'); A(boca(curva([340, 500, 490], .24), A_, .24, .008, .4), Q(T.T_ENT + .28), .085, -.3, .2, SALA, n='la cola se queda helada'); A(cap(papel(2, .06), tela(.1)), T.T_ENT + .30, .05, -.4)
w = Q(T.T_FIJ + .06); x = tt(.55); A(cap(sum(np.sin(2 * pi * h * f * x + h) / h for f in (147, 156, 233) for h in range(1, 7)) * np.exp(-x * 7) * np.minimum(1, x / .003) * .3, bar(74, 50, .40, .12), rui(.05, 900, 5200, .0008, .012) * .4), w, .30, .1, .15, n='cara con cara'); A(chirrido(.34, 260, 330) * .8, T.T_FIJ + .42, .055, .3, .12, SALA, n='cruje el cinturón'); A(cap(gota(720), tarde(gota(1050) * .4, .09)), Q(T.T_FIJ + .62), .13, -.1, .3, SALA, n='gota de sudor'); A(cap(glub(140), tarde(glub(105) * .8, .10)), T.T_FIJ + .86, .15, -.1, .12, SALA, n='traga saliva')
w = Q(T.T_PEG + .06); A(cap(papel(2, .08), tela(.14)), w - .30, .09, -.1, .06, n='saca el cartel'); A(cap(chapa(150, .9, .16), rui(.09, 600, 5200, .0008, .022), tarde(papel(2, .05), .02) * .4), w, .58, -.1, .25, n='¡PLAM!, el cartel en el furgón')
q = w + .24
while q < T.T_BUS + .05: d = R(.16, .27); A(rui(d, 700, R(3800, 5600), d * .45, d * .3), q, .085 * R(.7, 1.1), -.1 + R(-.1, .1), .08, n='lo alisa con la mano' if q < w + .3 else None); q += d + R(.05, .16)
w = Q(T.T_ENF); A(cap(tela(.10), rui(.03, 900, 5000, .0006, .008), bar(170, 80, .08, .03)), w, .19, -.1, .1, n='saludo militar'); A(cap(paso('grava'), clic(700)), w + .05, .13, -.1, .12)
# ================= 10 · EL SELLAZO (momento especial) =================
A(papel(4, .30), T.T_V10 + .05, .10, -.3, .08, n='vuelve con la fotocopia en alto'); w = Q(T.T_FCP); A(cap(rui(.07, 700, 5200, .0008, .014), mod(230, MADERA, .18, .045), bar(150, 66, .12, .04), papel(2, .04) * .5), w, .40, .1, .2, n='¡zas!, la fotocopia en el mostrador')
su, GP = T.T_SEL - .02, Q(T.T_PUM); CORTE2 = (GP - .10, GP); L_ = GP - su
A(cap(clic(520), bar(90, 40, .30, .10) * .8), Q(T.T_SEL), .16, 0, .3, SALA, n='se va la luz'); x = tt(L_); A(nor(banda(rng.standard_normal(len(x)), 350, 1700)) * np.sin(pi * np.clip(x / L_, 0, 1) * .62) ** 2, su, .060, 0, .3, SALA, n='toda la cola coge aire'); A(np.sin(2 * pi * np.cumsum(np.linspace(41, 58, len(x))) / SR) * (x / L_) ** 1.2 + .45 * np.sin(2 * pi * np.cumsum(np.linspace(123, 174, len(x))) / SR) * (x / L_) ** 1.6, su, .085, 0, 0, n='presión grave: la sombra crece')
for q, f, g in ((.13, 150, .075), (.34, 118, .065), (.50, 138, .05)):
    if q < L_ - .16: A(cap(crac(2, .05, f * 1.6), mod(f, MADERA, .25, .06) * .7), su + q, g, .1, .3, SALA, n='el sello gigante cruje en el aire' if q < .2 else None)
A(cap(bum(3.0, 118, 21, .95) * 1.35, clava(70) * 1.1, chapa(58, 1.8, .40) * .8, mod(64, MADERA, 1.0, .30) * .9, rui(.35, 60, 700, .001, .16)), GP, 1.65, 0, .55, n='¡¡PUM!!, el sellazo')      # el golpe
A(cap(rui(.16, 450, 9500, .0004, .055) * 1.2, tarde(crac(14, .22, 210), .01) * .7, tarde(chof(.8, 1.4), .03) * .9), GP, 1.15, 0, .4, n='revienta el mostrador y salta la tinta'); w = GP + .13; A(cap(cascote(20, .35, 1900), tarde(cascote(14, .8, 2600) * .5, .25)), w, .30, -.2, .3, n='revienta la ventana'); w = Q(T.T_PUM + .22); A(cap(bum(1.9, 84, 24, .60) * 1.2, chof(.9, 1.4) * .9, rui(.5, 120, 1500, .004, .20)), w, 1.02, -.1, .45, n='la onda sale al patio: segundo golpe')
d = T.T_LLA2 - .05 - GP - .15; x = tt(d); y = rng.standard_normal(len(x)); OL = np.interp(x, [0, .16, .55, 1.0, d], [0, 1, .60, .26, 0]); A((nor(banda(y, 90, 620)) + .8 * nor(banda(y, 500, 2600)) * np.interp(x, [0, .3, 1, d], [.5, 1, .5, .2]) + .4 * nor(banda(y, 2600, 9000)) * np.interp(x, [0, .25, .7, d], [.3, 1, .3, 0])) * OL, GP + .15, .60, -.1, .25, n='ola de tinta')
A(ruido_gotas(60, 1.5, 260, 900), GP + .30, .24, -.1, .2, n='burbujas y goterones de tinta'); A(papel(24, 1.3, 1100, 8000), GP + .30, .12, .1, .2, n='papeles por los aires')
CA = [j for j, v in enumerate(V.V18) if v]; cae = {j: T.T_LLA2 - .22 + .13 * j + .30 for j in CA}; pj_ = {j: (-.45, .5, 0, 0, .3, -.15)[j % 6] for j in CA}
for i_, j in enumerate(CA): q = T.T_PUM + .40 + .085 * j; A(cap(lamento(.55, 120 + 26 * i_, 230 + 40 * i_), hierro(170 + 40 * i_, .5, .10) * .5), q, .26, pj_[j], .3, n='despega un coche' if i_ == 0 else None)
w = T.T_PUM + .24; A(boca(curva([300, 620, 700, 610, 660, 520], .85), U_, .85, .05, .06), w + .10, .10, -.4, .3, VALLE, n='¡uuuh!, el novio surfea (sordina)'); A(fiu(.42, 900, 320), T.T_PUM + .20, .10, .3, .2, n='él sale despedido por la ventana'); w = Q(T.T_PUM + .66); A(cap(paso('grava'), bar(140, 46, .26, .08) * 1.2, rui(.18, 300, 2200, .003, .05) * .6), w, .46, .05, .2, n='cae de pie')
A(cap(chof(.8, 1.3) * .9, rui(.35, 200, 1800, .004, .12) * .6), Q(T.T_PUM + .85), .42, .05, .2, n='la cresta de tinta le cae encima'); A(fiu(.30, 520, 260), T.T_PUM + 1.05, .10, .05, .2, n='patina')
for i_, j in enumerate(CA):      # cada coche se despierta con su alarma: resbalan de tono al volar y se callan al caer; solo una aguanta hasta que arranca el furgón
    q = T.T_PUM + .62 + .085 * j + .10 * i_; b = cae[j] if i_ else T.T_ARR - .20; d = b - q
    if d > .2: x = tt(d); y = alarma(d, i_ % 3) * np.interp(x, [0, .15, d * .5, d], [.3, 1, .7, .85]); ponv(y, q, (.105, .085, .070, .065)[i_ % 4], [pj_[j], pj_[j] * .3, pj_[j] * .8], .35, 'alarma de coche %d' % (i_ + 1))
hs = T.T_LLA2 - .05; A(fiu(.45, 1500, 520), hs - .47, .07, 0, .1, n='el gorro planea'); A(cap(boing(480, 760, .16, 26) * .7, papel(1, .02) * .5, mod(1320, (1, 3.9), .25, .06) * .5), Q(hs), .30, 0, .15, n='¡plop!, el gorro le cae en la cabeza')
for i_, j in enumerate(CA): w = Q(cae[j]); A(cap(chapa((88, 118, 71, 142)[i_ % 4], 1.0, (.18, .12, .26, .10)[i_ % 4]), cascote((4, 9, 3, 7)[i_ % 4], .16, (2400, 1700, 3100, 1300)[i_ % 4]) * (.22, .4, .2, .45)[i_ % 4]), w, (.62, .52, .60, .46)[i_ % 4], pj_[j], .32, n='un coche cae aparcado'); A(muelles_(), w + .13, .10, pj_[j], .12)
w = Q(T.T_LLA2 + .30); A(cap(paso('grava'), bar(150, 60, .14, .05)), w, .16, -.5, .15, n='el novio aterriza con el ramo'); w = Q(T.T_ARR - .25); A(cap(hierro(300, .5, .10), mod(180, MADERA, .3, .07), bar(140, 55, .2, .06)), w, .24, .4, .25, n='la barrera vuelve a su sitio')
# ---- se lo arrancan ellos ----
a = T.T_ARR - .20; x = tt(.24); A(nor(sum(np.sin(2 * pi * h * np.cumsum(82 * (1 + .25 * np.sin(2 * pi * 11 * x))) / SR) / h ** .5 for h in range(1, 12))) + .5 * nor(banda(rng.standard_normal(len(x)), 900, 4200)), a, .20, 0, .1, n='el motor de arranque')
fz = lambda t: V.furgon_dep(t)['p']; vel = lambda t: math.dist(fz(t + .02), fz(t - .02)) / .04; w = Q(T.T_ARR); A(cap(bum(.9, 90, 38, .24), rui(.35, 140, 1500, .004, .12)), w, .62, 0, .25, n='¡BRRUM!, arranca el furgón')
b = T.T_MEM + .10; u = np.linspace(T.T_ARR, b, 100); vv = np.array([min(9, vel(t)) for t in u]); ponv(motor(b - T.T_ARR, 50 + 5 * vv + 34 * np.exp(-(u - T.T_ARR) / .14), np.interp(u, [T.T_ARR, T.T_ARR + .06, T.T_ARR + .8, T.T_V11 + .3, b], [.5, 1, .75, .6, 0]) * (.55 + .05 * vv)), T.T_ARR, .30, [0, .05, 0], .10, 'el furgón sale entre el polvo')
A(chirrido(.30, 980, 640), T.T_ARR + .56, .13, 0, .15, n='frenazo'); w = Q(T.T_ARR + .82); A(cap(bar(105, 42, .24, .08), muelles_() * .5), w, .20, 0, .1); A(cap(aire(.25) * .5, llaves(3, .1)), T.T_ARR + .62, .09, .35, .12, n='el mecánico hace una reverencia'); A(cap(clic(800), rui(.04, 700, 4500, .0006, .010), bar(170, 80, .08, .03)), Q(T.T_ARR + .62 - .05), .17, -.4, .12, n='el policía se cuadra: taconazo')
A(cap(tela(.14), paso('grava') * .5), T.T_V11 + .03, .09, 0, .1, n='se apartan de un salto')
# ================= 11 · EL RECUERDO =================
A(cap(campana(1760, 1.6, .5) * .6, campana(2217, 1.5, .45) * .4, tarde(campana(2960, 1.2, .4) * .3, .08)), T.T_V11 + .42, .06, 0, .6, VALLE, n='nos metemos en el retrovisor: brillo de cristal')
se = T.T_COC - .10; A(tela(.14), se - .04, .08, -.2, .15, n='señala su coche'); A(papel(3, .4, 1500, 6000), T.T_MEM + .3, .05, .3, .2, n='el funcionario pasa hojas'); risa(se + .52, T.T_NPR + .30, 176, .055, -.2, O_, .19, 'se ríe de su coche viejo (trompa)'); A(garabato(.75, 1.0), T.T_NPR + .12, .085, .3, .2, n='escribe sin mirar'); A(garabato(.4, 1.2), T.T_NPR + 1.15, .06, .3, .2)
A(cap(clic(1000), tela(.08) * .5), T.T_SOL - .12, .08, .3, .15, n='pone la mano'); A(papel(6, .22, 1300, 7000), T.T_SOL + .10, .11, -.1, .15, n='saca los billetes'); w = Q(T.T_PAG - .05); A(cap(rui(.06, 600, 4600, .0008, .014), mod(210, MADERA, .2, .05), bar(150, 64, .12, .04), papel(2, .04) * .4), w, .36, .2, .25, n='billetes al mostrador'); A(cap(hierro(900, .12, .03) * .6, tarde(cap(campana(2093, 1.0, .28), campana(2637, .9, .25) * .7), .07), tarde(llaves(4, .10) * .3, .12)), w + .09, .17, .3, .35, n='¡cling!, la caja')
# ================= 12 · PAGÓ LA MULTA =================
PK = T.T_APA + .12; a = T.T_V12 - .05; u = np.linspace(a, PK + .45, 120); vv = np.array([min(10, vel(t)) for t in u]); ponv(motor(PK + .45 - a, 52 + 4 * vv, np.interp(u, [a, a + .3, T.T_V13, PK - .1, PK + .15, PK + .45], [0, .62, .7, 1, .5, 0]), .4), a, .21, [0, .05, .15, .2], .05, 'conduce: motor desde dentro')
A(cap(tela(.10), papel(1, .02)), T.T_PM - .28, .06, 0, .05, n='guiño'); w = Q(T.T_MU2 - .05); A(papel(3, .16, 1300, 7500), T.T_PM + .20, .15, .15, .08, n='la multa se da la vuelta'); A(cap(papel(2, .05), clic(1700) * .5), w, .13, .15, .06); A(cap(mod(118, MADERA, .30, .07), bar(120, 46, .24, .07), rui(.05, 500, 3500, .0006, .012) * .5), Q(T.T_MU2 - .02), .26, .15, .3, n='PAGADO: eco pequeño del sellazo'); A(cap(campana(2093, 1.0, .28), campana(2637, .9, .25) * .7), T.T_MU2 + .08, .11, .2, .3)
# ================= 13 · UN CAFÉ =================
A(chirrido(.42, 1050, 640), PK - .42, .20, .1, .15, n='aparca de un frenazo'); w = Q(PK); A(cap(chapa(120, .6, .11), muelles_() * .5), w, .46, .1, .2, n='se queda torcido'); A(cap(hierro(520, .3, .06) * .5, papel(2, .1)), Q(PK + .16), .14, -.2, .12, n='el cartel se descuelga'); A(chirrido(.22, 700, 1000), PK + .30, .035, -.2, .1)
A(cap(clic(420), hierro(240, .25, .05) * .6), Q(T.T_BAJ), .15, .1, .1, n='la puerta'); w = Q(T.T_BAJ + .34); A(cap(paso('acera'), bar(135, 50, .18, .06)), w, .28, .1, .1, n='salta de la cabina'); A(cap(chapa(170, .4, .06), clic(500)), Q(T.T_BAJ + .52), .24, .05, .15, n='portazo'); A(cap(clic(1300), tela(.10) * .7), Q(T.T_DO2), .13, .1, .08, n='los mismos dos dedos'); va = T.T_DO2 + .62; A(campana(1568, .9, .25), Q(va), .06, .1, .3, n='guiño: la misma nota')
if va + .42 < T.T_V14 + .5: A(cap(campana(2349, .7, .16), tarde(campana(2093, .7, .16) * .7, .09)), va + .42, .05, .6, .3, n='la campanilla del bar')
# ================= 14 · LA SEÑORA =================
S_ = T.T_SEN; w = Q(S_ + .22); A(cap(hierro(230, .5, .10), hierro(610, .3, .06) * .3, chof(.25, .4) * .6), w, .34, -.2, .15, n='deja el cubo'); A(boca(curva([330, 350, 300], .22), U_, .22, .03, .05), S_ + .02, .04, -.1, .1, n='mira a los lados (clarinete)')
sac = S_ + .62; A(cap(clic(2100), tarde(clic(1700), .04)), sac - .13, .13, -.1, .08, n='abre el bolsito'); A(cap(fiu(.26, 300, 1150), tela(.25) * .5), sac - .02, .20, -.1, .1, n='saca la brocha gigante: no se acaba nunca'); A(cap(boing(260, 640, .30, 17), mod(330, MADERA, .15, .035) * .7), Q(sac + .26), .30, -.1, .15, n='¡bloing!')
m = T.T_MOJ; w = Q(m + .10); A(cap(chof(.42, .9), tarde(glub(180), .10), tarde(glub(240), .19)), w, .42, -.2, .12, n='moja la brocha: chof'); A(cap(chof(.30, .5), hierro(420, .2, .04) * .2), Q(m + .30), .24, -.2, .1); A(ruido_gotas(6, .45), T.T_BRC + .12, .10, -.1, .1, n='escurre')
ap = TOT - .40; A(cap(chof(.36, .9), bar(130, 52, .16, .05) * .8), Q(ap), .44, -.1, .1, n='la planta en el suelo… y enlaza con el fotograma 0'); d = TOT - ap + .10; A(arrastre(np.interp(np.linspace(0, d, 30), [0, .1, d - .1, d], [.2, .7, 1, 0]), d, 260, 2600), ap, .26, -.15, .08, n='empieza a pintar')
a = S_ + .3; b = TOT + .9; u = np.linspace(a, b, 60); ponv(motor(b - a, np.interp(u, [a, TOT, b], [47, 60, 50]), np.interp(u, [a, a + 1.2, TOT - .1, b], [0, .5, 1, 0])), a, .10, [-.6, -.2, 0], .2, 'al fondo, la grúa que ya viene')
# ================= AMBIENTE: calle de día, tarde en el depósito, oficina =================
nf = V.NF + 1; tf = np.arange(nf) / 30; den = np.array([1. if dentro(t) else 0. for t in tf]); hor = np.array([V.ambiente(min(t, TOT - .001))[0]['hora'] % 24 for t in tf]); noc = np.clip((hor - 18.6) / 1.2, 0, 1); alt = np.array([min(1, max(.35, 4 / max(4, V.cam_t(min(t, TOT - .001))[1]))) for t in tf]); den = uniform_filter1d(den, 9); X = np.arange(NB) / SR; sua = lambda v: np.interp(X, tf, uniform_filter1d(np.asarray(v, float), 7))
def suma(x, lv, desf=211): AMB[:, 0] += x * lv; AMB[:, 1] += np.roll(x, desf) * lv
suma(nor(banda(rng.standard_normal(NB), 90, 520)), sua((1 - den) * (.75 + .25 * np.sin(tf * .8))) * .016, 3000); suma(nor(banda(rng.standard_normal(NB), 500, 2200)), sua((1 - den) * (.6 + .4 * np.sin(tf * 1.3 + 1))) * .004, 1700); suma(nor(banda(rng.standard_normal(NB), 80, 700)), sua(den) * .013, 1500)
def murmullo():      # gente lejos: vocales borrosas que suben y bajan, sin palabras ni compás
    y = sum(nor(banda(rng.standard_normal(NB), f, f * 1.5)) * g * np.clip(.5 + .8 * np.interp(X, np.arange(600) * .19, rng.standard_normal(600)), 0, 2) for f, g in ((230, 1), (480, .9), (900, .55), (1700, .25))); return nor(y)
def tramo(a, b, k, s=.35): return np.interp(tf, [a - s, a + s, b - s, b + s], [0, k, k, 0])      # más ambiente en un tramo
finp = V.tw(4, 'paga', fin=True); calle_ = tramo(T.T_V4 - .2, finp + .1, 1) + tramo(finp - .5, T.T_DOB + .5, .5); suma(nor(banda(rng.standard_normal(NB), 180, 1500)), sua(calle_ * (.8 + .2 * np.sin(tf * 1.7))) * .055, 2300); suma(murmullo(), sua(calle_) * .065, 1900)      # la calle: tráfico y gente
sala_ = tramo(T.T_V8 + .5, T.T_TRE - .1, .7) + tramo(T.T_FOT + .3, T.T_ENT + .30, 1.2, .08); suma(murmullo(), sua(sala_) * .070, 1300); suma(nor(banda(rng.standard_normal(NB), 150, 1300)), sua(tramo(T.T_FOT + .3, T.T_PEG - .35, 1)) * .042, 900)      # la sala de espera: murmullo que se corta en seco al ver al policía, y el ventilador
suma(np.sin(2 * pi * 100 * X) + .7 * np.sin(2 * pi * 200 * X) + .35 * np.sin(2 * pi * 400 * X), sua(den) * .0022, 0)      # el fluorescente de la oficina
q = .1
while q < TOT:
    i = min(nf - 1, int(q * 30))
    if noc[i] < .4 and den[i] < .3 and not (T.T_TIR < q < T.T_TIR + 2 or T.T_PUM < q < T.T_ARR + .5):      # gorriones, que salen volando con los dos golpes
        f = R(2600, 4300); p = R(-.8, .8)
        for k in range(rng.integers(2, 5)): y = np.sin(2 * pi * np.cumsum(np.linspace(f, f * R(1.1, 1.4), len(tt(.06)))) / SR) * np.sin(pi * tt(.06) / .06); pon(AMB, y, q + .085 * k + R(0, .02), .015 * alt[i] * R(.5, 1), p); f *= R(.92, 1.1)
    elif noc[i] >= .4 and den[i] < .3: y = np.sin(2 * pi * R(4200, 4900) * tt(.03)) * np.sin(pi * tt(.03) / .03); [pon(AMB, y, q + .043 * k, .010 * alt[i], R(-.7, .7)) for k in range(3)]
    q += R(.35, 1.2)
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
def tenso(a, b, L, g, n, crece=1.5, tre=9):      # cuerdas que aprietan (temblor irregular)
    d = b - a; x = tt(d); EV.append((round(a, 2), f'MÚSICA cuerdas tensas hasta {b:.2f}: {n}', g))
    for i, c in enumerate(L): pon(MUS, arco(NT(c), d, .08) * (.25 + .75 * (x / d) ** crece) * (.7 + .3 * np.sin(2 * pi * np.cumsum(tre + 2.5 * np.sin(4.3 * x + i)) / SR)), a, g, -.5 + i / max(1, len(L) - 1))
def dos_min(w1, w2, n): nota(NT(19), w1, 3.0, 1.0); nota(NT(31), w1, .8, .8, celesta); nota(NT(14), w2, 3.0, 1.3); nota(NT(26), w2, .8, .9, celesta); EV.append((round(w1, 2), 'MÚSICA dos notas, «dos minutos»: ' + n, 1))
musica(0, T.T_CIE - .05, 'golpe', 1.05, ori=0, n='arranca con la imagen'); acorde(Q(T.T_CIE), (-12, 0, 3, 9), .22, 1.0, bronce); musica(T.T_LLA + .04, T.T_V2 + .02, 'sigilo', .85, n='llama a la grúa')
musica(T.T_V2 + .06, T.T_DOS - .10, 'banco', .9, True, n='el banco'); dos_min(Q(T.T_DOS), T.tw(2, 'minutos'), 'los guardias'); musica(T.T_V3 + .02, T.T_PIS - .04, 'marcha', .85, True, n='el municipal'); musica(T.T_PIS + .50, T.T_MUL - .16, 'marcha', .75, True, bar0=1); musica(T.T_MUL + .14, gr_ - .10, 'sigilo', .8, n='¿quién la paga?')
# «el de la brocha levanta la mano»: sin música hasta que se ve quién es
nota(NT(12), Q(T.T_MAN + .06), 2.2, 1.0, pizz); musica(T.T_DOB + .04, te - .02, 'golpe', .85, True, n='la multa, al bolsillo'); tenso(te, CORTE1[0], (-24, -12, -11, -5, 0), 1.0, 'antes del tirón'); acorde(TI, (-24, -12, 0, 3, 9), .5, 1.6, bronce); musica(T.T_TIR + .30, T.T_REC - .24, 'fuga', 1.0, n='se lo lleva la grúa')
nota(NT(-6), T.T_REC + .42, .75, .34, bronce); nota(NT(-7), T.T_REC + .80, .75, .80, bronce); tenso(T.T_REC + .15, T.T_V6 - .02, (-12, -5), .35, 'el rectángulo vacío', .6); musica(T.T_V6 + .02, T.T_NOP - .04, 'sigilo', .75, bar0=2, n='el inspector'); musica(T.T_NOP + .46, T.T_V7 + .16, 'sigilo', .7); musica(T.T_V7 + .20, T.T_NAD + .02, 'fuga', .95, bar0=2, n='tres helicópteros'); musica(T.T_NAD + .60, T.T_V8 + .30, 'sigilo', .85, bar0=2, n='su propio depósito')
musica(T.T_V8 + .40, T.T_TRE - .16, 'espera', .85, True, n='música de sala de espera')
for k, c in enumerate(range(0, 25, 2)): nota(NT(c + 12), T.T_TRE - .12 + 1.12 * (k / 13) ** .85, .45 + .03 * k, .5, celesta, -.4 + .07 * k)
musica(T.T_TRE + 1.12, T.T_FOT - .04, 'espera', .8, True, bar0=2); musica(T.T_FOT + .50, T.T_ENT - .03, 'espera', .7); tenso(T.T_ENT + .16, T.T_PEG - .10, (-12, -6, 0, 1, 12, 13), 1.15, 'el policía lo mira', .7); musica(T.T_PEG + .30, T.T_V10 - .06, 'marcha', .85, True, bar0=2, n='un cartel muy bien puesto'); musica(T.T_V10 - .02, T.T_SEL - .06, 'golpe', .85, n='la fotocopia')
# el sellazo: sin música desde T_SEL hasta el golpe
acorde(GP, (-24, -17, -12, 0, 6), .9, 2.2, bronce); fl = T.T_PUM + .80; musica(fl, T.T_LLA2 - .10, 'vals', .8, True, n='coches flotando: un vals'); musica(T.T_ARR + .06, T.T_V11 + .40, 'triunfo', 1.0, True, n='se lo arrancan ellos')
musica(T.T_V11 + .46, T.T_PAG - .12, 'recuerdo', .66, n='el recuerdo'); [nota(NT(c + 12), T.T_PAG + .24 + .055 * k, .6 + .06 * k, .9, celesta, -.3 + .12 * k) for k, c in enumerate((0, 4, 7, 9, 12, 16))]; EV.append((round(T.T_PAG + .24, 2), 'MÚSICA se le ocurre: celesta que sube', 1))
musica(T.T_V12 + .10, PK - .06, 'triunfo', .85, True, n='al volante'); musica(T.T_BAJ + .36, T.T_DO2 - .08, 'golpe', .85, True, bar0=1, n='un café'); dos_min(Q(T.T_DO2), T.tw(13, 'minutos'), 'ahora las dice él')
nb = math.ceil((TOT - T.T_V14) / (4 * B)); musica(T.T_V14 + .04, TOT, 'golpe', .95, ori=TOT - nb * 4 * B, bar0=-nb % 4, n='vuelve el tema del principio, a compás con el fotograma 0')
# ================= SALAS =================
def eco(d, lo, hi, pre):
    n = int(d * SR); o = np.zeros((n, 2))
    for c in (0, 1): y = banda(rng.standard_normal(n), lo, hi) * np.exp(-tt(d)[:n] * 6.2 / d); y[:int(pre * SR)] = 0; o[:, c] = y / math.sqrt((y ** 2).sum())
    return o
def moja(bus, ir): return np.stack([fftconvolve(bus[:, c], ir[:, c])[:NB] for c in (0, 1)], 1)
FX += moja(SALA, eco(.40, 250, 6000, .006)) * 1.5 + moja(VALLE, eco(1.3, 180, 4200, .030)) * 1.4
me_ = np.interp(X, [T.T_MEM - .15, T.T_MEM + .10, T.T_V12 - .02, T.T_V12 + .12], [0, 1, 1, 0])[:, None]      # dentro del retrovisor todo suena a recuerdo: sin graves ni brillo, y con sala grande
for X_, m_ in ((FX, 1.5), (MUS, 1.15)): s_ = np.stack([banda(X_[:, c], 380, 2900) for c in (0, 1)], 1); s_ = s_ + .30 * moja(s_ * me_, eco(1.1, 300, 2600, .02)); X_ += (s_ * m_ - X_) * me_
# ================= MEZCLA =================
def calla(X_, a, b, f=.012, k=0.): i, j, n = int(a * SR), int(b * SR), int(f * SR); X_[i:j] *= k; X_[i - n:i] *= np.linspace(1, k, n)[:, None]
for X_ in (FX, MUS, AMB): calla(X_, *CORTE1); calla(X_, *CORTE2)      # el vacío justo antes de los dos golpes
calla(MUS, T.T_SEL - .02, GP, .05); calla(AMB, T.T_SEL + .05, CORTE2[0], .25, .35)      # el aire contenido
MUS *= .046; r_ = math.sqrt((MUS ** 2).mean()); MUS += BRILLO * np.stack([banda(MUS[:, c], 650, 3800, 1) for c in (0, 1)], 1); MUS *= .95 * r_ / math.sqrt((MUS ** 2).mean())      # que mande la melodía también en el altavoz de un móvil (el hueco para la voz se abre solo cuando habla: más abajo)
act = np.abs(FX).max(1); e = uniform_filter1d(maximum_filter1d(act, int(.03 * SR)), int(.04 * SR)); MUS *= (1 - .55 * np.clip((e - .10) / .45, 0, 1))[:, None]      # la música se aparta de los golpes
def vuelta(X_): o = X_[:N].copy(); c = X_[N:]; o[:len(c)] += c * np.linspace(1, 0, len(c))[:, None] ** 2; return o      # lo que sigue sonando al acabar entra por el principio: el bucle no se corta
FX, MUS, AMB = vuelta(FX), vuelta(MUS), AMB[:N]
VP = os.environ.get('VOZ_WAV'); VZ, VJ = VP or os.path.join(H, '../audio/voz105.wav'), os.path.join(H, 'voz105.json'); voz = None
if not VP and os.path.exists(VZ) != os.path.exists(VJ): sys.exit('FALTA una de las dos cosas de la voz: ../audio/voz105.wav y voz105.json salen juntas de voz105.py')
if os.path.exists(VZ) and not os.environ.get('SINVOZ'):
    with wave.open(VZ) as w_: s_, c_ = w_.getframerate(), w_.getnchannels(); voz = np.frombuffer(w_.readframes(w_.getnframes()), np.int16).reshape(-1, c_).mean(1) / 32768
    if s_ != SR: voz = resample_poly(voz, SR, s_)
    voz = np.pad(voz[:N], (0, max(0, N - len(voz)))); h = SR // 100; m = N // h; en_ = np.sqrt((voz[:m * h].reshape(m, h) ** 2).mean(1)); on = (en_ > en_.max() * .03).astype(float); on = maximum_filter1d(on, 21); hab = np.zeros(m); z = 0
    for k in range(m): z += (on[min(m - 1, k + 8)] - z) * (.24 if on[min(m - 1, k + 8)] > z else .05); hab[k] = z      # baja 80 ms antes de que hable y vuelve despacio
    HA = np.interp(np.arange(N), np.arange(m) * h, hab); rv = math.sqrt((voz[np.abs(voz) > .01] ** 2).mean()); voz = np.tanh(voz / rv * .20)
    HF = HA.copy()
    for q, d_, k_ in ((GP, 1.1, 0.), (TI, .45, .45)): i, j = int((q - .02) * SR), int((q + d_) * SR); HF[i:j] *= k_      # los dos golpes grandes no se agachan: el sellazo cae en la pausa de «sello…»
    MUS -= (.35 * HA)[:, None] * np.stack([banda(MUS[:, c], 1000, 3300, 1) for c in (0, 1)], 1)
    MUS *= (1 - .55 * HA)[:, None]; FX *= (1 - .66 * HF)[:, None]; AMB *= (1 - .3 * HA)[:, None]      # música −7 dB, efectos −9 dB bajo la voz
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
Y, gr = limita(blando(MZ * gan)); f = int(.004 * SR); Y[-f:] *= np.linspace(1, 0, f)[:, None]; Y[:f // 2] *= np.linspace(0, 1, f // 2)[:, None]
with wave.open(OUT, 'wb') as w_: w_.setnchannels(2); w_.setsampwidth(2); w_.setframerate(SR); w_.writeframes((np.clip(Y, -1, 1) * 32767).astype(np.int16).tobytes())
json.dump(sorted(EV), open(os.path.splitext(OUT)[0] + '.json', 'w'), ensure_ascii=False, indent=0)
if os.environ.get('PISTAS'): np.savez_compressed(os.path.splitext(OUT)[0] + '_pistas.npz', fx=(FX * gan * .62).astype(np.float32), mus=(MUS * gan).astype(np.float32), amb=(AMB * gan).astype(np.float32))      # para medir
dB = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); print(f'{"CON" if voz is not None else "SIN"} VOZ · {N / SR:.2f} s · {lufs(Y):.1f} LUFS · pico {20 * math.log10(np.abs(Y).max()):.1f} dB · el limitador quita como mucho {-20 * math.log10(gr):.1f} dB · {npas} pasos · {len(EV)} sonidos')
print('dB por medio segundo:', ' '.join(f'{dB(Y[int(k * SR / 2):int((k + 1) * SR / 2)]):.0f}' for k in range(int(TOT * 2))))
if voz is not None: print('voz − fondo, por frase:', ' '.join(f'{l + 1}:{dB(voz[int(a * SR):int(b * SR)]) - dB(((MZ - voz[:, None]))[int(a * SR):int(b * SR)]):+.0f}' for l in range(len(V.LINES)) for a, b in [(V.T0[l], V.ult(l + 1))]))
if 'lista' in sys.argv: [print(f'{a:6.2f}  {n}') for a, n, g in sorted(EV) if not n.startswith('paso ')]
