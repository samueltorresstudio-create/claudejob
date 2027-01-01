#!/usr/bin/env python3
"""audio110.py — sonido del 110 «El PIN en la fachada». python3 audio110.py SALIDA.wav [lista]
TODOS los golpes van atados a la palabra o a las variables de escenas110_a/_b/_c.py (M.T_PUM_a, M.FU_b…): si un animador mueve algo, el sonido se recoloca solo. Si una variable desaparece, se usa su palabra (RES) y se avisa.
Voz: ../audio/voz110_original.mp3 SIN TOCAR (ni corte ni pausa); la música y los efectos bajan cuando habla. SINVOZ=1 la deja fuera.
Sale SALIDA.wav (48 kHz, ya con su volumen final: al montar NO se le pasa loudnorm) y SALIDA.json (lista de sonidos). PISTAS=1 guarda además las pistas sueltas para medir.
El sonido va en 4 FASES (hasta «cero», hasta el corte 1, hasta el corte 2, final): al acabar cada una se corta de golpe todo lo suyo, ecos incluidos. Así el silencio de «cero» es silencio de verdad.
Sin viento en los movimientos de cámara (queja del 82), sin golpecitos regulares (queja del 85) y sin voces inventadas: solo habla su MP3."""
import json, math, os, subprocess, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly, lfilter
from scipy.ndimage import maximum_filter1d, minimum_filter1d, uniform_filter1d
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import video110 as V
OUT = sys.argv[1]; SR = 48000; TOT = V.TOT; COLA = 3.0; N = int(round(TOT * SR)); NB = N + int(COLA * SR); pi = math.pi
rng = np.random.default_rng(110); R = rng.uniform; Q = lambda t: math.ceil(t * 30 - 1e-6) / 30      # Q = primer fotograma en el que se ve
tw, ini, ult = V.tw, V.ini, V.ult; C1, C2, T_BC, T_AB = V.T_C1, V.T_C2, V.T_BC, V.T_AB
RES = dict(T_TIR_a=lambda: tw(1, 'tarjeta'), T_CIE_a=lambda: tw(1, 'en'), T_LAN_a=lambda: tw(1, 'colgó') + .06, T_CLA_a=lambda: tw(1, 'tarjeta', 1) + .26, T_COG_a=lambda: tw(1, 'lado') + .42, T_LLE_a=lambda: tw(2, 'por') + .17, T_MET_a=lambda: tw(2, 'por') + .28, T_PUM_a=lambda: tw(2, 'escupe') + .02, T_BOF_a=lambda: tw(2, 'escupe') + .13, T_DES_a=lambda: tw(2, 'escupe') + .68, T_SUB_a=lambda: ult(2) + .02,
    T_PIS_b=lambda: tw(6, 'piscina') - .02, T_CH1_b=lambda: tw(6, 'piscina') + .26, T_CH2_b=lambda: tw(6, 'piscina') + .44, T_BARB_b=lambda: tw(6, 'barbacoa') + .10, T_SAL_b=lambda: tw(6, 'hasta') + .06, T_TRAY_b=lambda: tw(8, 'pide') - .06, T_POP_b=lambda: tw(8, 'langosta') + .02, T_LID_b=lambda: tw(8, 'langosta') + .64, T_LAZ_b=lambda: tw(8, 'todos') + .14, T_CAT_b=lambda: tw(8, 'todos') + .76, T_FRE_b=lambda: tw(9, 'camión') + .24, T_TAP_b=lambda: tw(9, 'champán') + .04, T_IDO_b=lambda: ult(9) + .10, T_SUST_b=lambda: tw(9, 'champán') + .30,
    T_APA_c=lambda: tw(12, 'cero') + .05, T_ENC_c=lambda: tw(13, 'paga') - .04, T_VUE_c=lambda: tw(14, 'es') - .22, T_COP_c=lambda: tw(11, 'PIN') + .22, T_SLT_c=lambda: tw(12, 'vibra') + .06, T_CAZ_c=lambda: tw(12, 'móvil') + .10, T_ABF_c=lambda: tw(15, 'cobró') + .16, T_TOM_c=lambda: tw(16, 'tarjetas') - .10, T_LAN_c=lambda: tw(17, 'invitar') + .12, T_CAE_c=lambda: tw(18, 'baja') + .22, T_POL_c=lambda: tw(18, 'vacía') - .02, AL2_c=lambda: tw(18, 'abre', 1) + .10, T_TAC_c=lambda: tw(18, 'abre', 1) + .76, MO2_c=lambda: tw(18, 'otro') - .06, T_SUB_c=lambda: tw(18, 'bote') - .02, T_PIN_c=lambda: tw(18, 'bote') + .30)
FALTAN = []
class _M:      # los tiempos de la animación; si falta uno, su palabra
    def __getattr__(s, n):
        if hasattr(V, n): v = getattr(V, n)
        elif n in RES: v = RES[n](); FALTAN.append(n)
        else: sys.exit(f'FALTA {n} en escenas110_*.py: ha cambiado de nombre')
        setattr(s, n, v); return v
M = _M()
APA, ENC = M.T_APA_c, M.T_ENC_c; SIL = ini(13) + .10      # de APA a SIL no suena NADA, solo su voz
PH = [APA, C1, C2, NB / SR]; FUN = [.010, .05, .05, .01]; fase = lambda w: next(i for i, p in enumerate(PH) if w < p - 1e-4)
FX, VALLE, MUS = [np.zeros((4, NB, 2), np.float32) for _ in range(3)]; AMB = np.zeros((NB, 2)); EV = []
# ================= herramientas (las del 102-109) =================
def A(x, w, g, pan=0, rv=.12, n=None):      # g = pico real; rv = cuánto va al eco de la calle; n = nombre para la lista
    if w >= TOT - .004 or len(x) < 2: return
    if APA - .005 <= w < SIL: sys.exit(f'SONIDO DENTRO DEL SILENCIO en {w:.2f}: {n}')
    if not np.isfinite(x).all(): sys.exit(f'SONIDO ROTO en {w:.2f}: {n}')
    f = fase(max(0, w)); x = nor(x); pon(FX[f], x, w, g, pan)
    if rv: pon(VALLE[f], x, w, g * rv, pan * .5)
    if n: EV.append((round(w, 3), n, round(float(g), 2)))
def ponv(x, w, g, pan, rv=0, n=None):      # sonido largo que se mueve de lado: pan = lista de posiciones a lo largo de su duración
    f = fase(w); x = nor(x) * g; i = int(round(w * SR)); x = x[:NB - i]; p = np.clip(np.interp(np.arange(len(x)), np.linspace(0, len(x), len(pan)), pan), -.9, .9)
    y = np.stack([x * np.sqrt((1 - p) / 2), x * np.sqrt((1 + p) / 2)], 1) * 1.414; FX[f][i:i + len(x)] += y
    if rv: VALLE[f][i:i + len(x)] += y * rv
    if n: EV.append((round(w, 3), n, round(float(g), 2)))
tt = lambda d: np.arange(max(1, int(d * SR))) / SR
nor = lambda x: x / (np.abs(x).max() + 1e-12)
def env(d, a, c): x = tt(d); return np.minimum(1, x / max(a, 1e-4)) * np.exp(-np.maximum(0, x - a) / c)
def cap(*L):      # suma capas de distinta duración
    o = np.zeros(max(len(x) for x in L))
    for x in L: o[:len(x)] += x
    return o
def tarde(x, d): return np.concatenate([np.zeros(int(d * SR)), x])
def banda(x, lo, hi, o=2): return sosfilt(butter(o, [max(min(20, hi * .35), lo), min(hi, SR * .47)], 'band', fs=SR, output='sos'), x)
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
def grava(d): return azar_(d, .022, lambda: rui(R(.012, .04), R(700, 1600), R(3500, 7500), .0008, R(.004, .012)))
def derrape(d): x = tt(d); y = nor(banda(rng.standard_normal(len(x)), 180, 1300)) + .7 * nor(banda(rng.standard_normal(len(x)), 1300, 5200)) * (.5 + .5 * np.abs(nor(banda(rng.standard_normal(len(x)), 14, 60)))); g = grava(d)[:len(x)]; g = np.pad(g, (0, len(x) - len(g))); return nor((nor(y) + .7 * g) * np.interp(x / d, [0, .12, .6, .85, 1], [0, .7, 1, .75, 0]))      # ruedas clavadas sobre la tierra
def brillo(L, paso=.045): return cacho([(paso * k * R(.85, 1.2), cap(campana(f, 1.4, .38), campana(f * 2.01, .7, .14) * .35), .6 + .4 * k / len(L)) for k, f in enumerate(L)], paso * len(L) + 1.5)
NT = lambda s, b=220.0: b * 2 ** (s / 12)      # 0 = la
def chapa(f=95, d=1.1, c=.22): return cap(bum(d, 106, 33, c), nor(sum(mod(f * r * R(.95, 1.05), HIERRO, d, c * R(.5, 1.1), .75) for r in (1, 1.37, 2.2, 3.05))) * .75, rui(.10, 900, 8000, .0005, .022) * .7)      # golpe de coche entero
def tierra(d=.35, c=.10): return rui(d, 130, R(1500, 2600), .003, c)
# ----- propios del 110 -----
pos = lambda x, k=30.: max(-.65, min(.65, x / k))
def grano(d, lo, hi, v0=14, v1=60, s=.45): return nor(banda(rng.standard_normal(len(tt(d))), lo, hi)) * (1 - s + s * np.abs(nor(banda(rng.standard_normal(len(tt(d))), v0, v1))))      # roce áspero que nunca va a compás
def brochazo(d, a=.02, fin=.10):      # brocha ancha y cargada: cerdas mojadas arrastrando pintura
    x = tt(d); e = np.clip(x / a, 0, 1) * np.clip((d - x) / fin, 0, 1) * (.75 + .25 * np.sin(pi * x / d)); return cap(nor(grano(d, 350, 2600) + .55 * grano(d, 2200, 6500, 20, 90) + .75 * grano(d, 110, 420, 8, 26)) * e, cap(rui(.07, 150, 1500, .001, .018), bar(210, 95, .09, .025) * .6) * .8)
def chof(): return cap(bar(R(260, 330), R(110, 140), .10, .028), rui(.10, 300, 2600, .002, .025) * .7, tarde(bar(480, 820, .06, .018) * .35, .05))      # pintura o agua blanda
def gota(): return bar(R(520, 760), R(1000, 1500), .06, .014, -3) * .8
def pop(f=360): x = tt(.09); return np.sin(2 * pi * np.cumsum(np.linspace(f, f * 2.3, len(x))) / SR) * env(.09, .002, .022)      # algo que brota
def chapuzon(g=1): return cap(bum(.7, 120, 45, .12) * .7, rui(1.1, 350, 5200, .012, .24), tarde(azar_(.7, .028, lambda: gota(), -.7) * .35, .16))
def pitido(f, d=.075): x = tt(d); return (np.sin(2 * pi * f * x) + .35 * np.sin(6 * pi * f * x)) * np.minimum(1, x / .003) * np.clip((d - x) / .012, 0, 1)
def caja(): return cap(clic(900), tarde(cap(campana(2093, .9, .22), campana(2637, .9, .22) * .8, campana(3951, .5, .10) * .4), .06), rui(.05, 900, 6000, .0008, .012) * .5)      # caja registradora
def papel(d=.16): return azar_(d, .012, lambda: rui(R(.008, .03), R(1200, 2600), R(6500, 11000), .0008, R(.003, .010)))
def billetes(d=.5): return cap(papel(d) * .8, rui(d, 1500, 8000, d * .15, d * .28) * .35)
def cristal(f=2300, c=.20): return cap(mod(f * R(.96, 1.04), (1, 2.32, 4.25, 6.4), .7, c, .45), rui(.01, 3000, 9000, .0003, .002) * .4)
def corcho(): return cap(bar(1100, 260, .10, .022) * 1.1, bum(.25, 210, 90, .04) * .9, rui(.05, 700, 7000, .0004, .010) * .8, tarde(rui(.4, 2500, 9500, .02, .10) * .35, .03))
def espuma(d): x = tt(d); return nor(grano(d, 1500, 9500, 6, 40, .35) + .5 * grano(d, 400, 1700, 6, 30)) * np.clip(x / .03, 0, 1) * np.exp(-x * 2.2) + .25 * azar_(d, .02, gota)[:len(x)]
def fuego(d=.6): return rui(d, 90, 1400, .05, d * .33)
def chisp(d, cada=.014): return azar_(d, cada, lambda: rui(R(.006, .018), R(1800, 3600), R(7000, 12000), .0002, R(.0012, .0045)), -.85)      # chisporroteo de cohete, al azar
def estallido(k=.5, tipo='bola'):      # k = 0…1 lo grande que es: golpe hondo + chasquido + chisporroteo que se apaga
    y = cap(bum(.9 + .9 * k, R(88, 118) - 22 * k, R(28, 36), .10 + .22 * k) * 1.1, rui(.06, 700, 8000, .0003, .010 + .006 * k) * .9, rui(1.0 + .7 * k, 60, 900, .002, .14 + .18 * k) * .8)
    return cap(nor(y), tarde(chisp(dict(palma=.55, bola=.75, aro=.45, sauce=1.5).get(tipo, .7), dict(sauce=.009).get(tipo, .016)) * (.20 + .12 * k), R(.07, .13)))
def cohete(d): x = tt(d); f = curva([420, 760, 1250, 1500], d) * (1 + .02 * nor(banda(rng.standard_normal(len(x)), 12, 40))); return nor((np.sin(2 * pi * np.cumsum(f) / SR) * .6 + nor(banda(rng.standard_normal(len(x)), 900, 6000)) * .55) * np.clip(x / .05, 0, 1) * np.clip((d - x) / .05, 0, 1) * (.35 + .65 * x / d))      # el cohete que sube (una cosa que vuela)
def zumbido(d): x = tt(d); f = 158 + 5 * np.sin(2 * pi * 3.1 * x); p = 2 * pi * np.cumsum(f) / SR; return nor(np.tanh(2.2 * sum(np.sin(h * p + h) / h ** .7 for h in range(1, 9))) + .8 * grano(d, 1200, 5200, 60, 160, .6)) * np.clip(x / .012, 0, 1) * np.clip((d - x) / .02, 0, 1)      # móvil que vibra: un zumbido seguido
def silbato(d, f0, f1): x = tt(d); p = 2 * pi * np.cumsum(np.linspace(f0, f1, len(x)) * (1 + .012 * np.sin(2 * pi * 6.2 * x))) / SR; return (np.sin(p) + .15 * np.sin(2 * p)) * np.clip(x / .03, 0, 1) * np.clip((d - x) / .04, 0, 1)      # flauta de émbolo
def cerdas_bote(): return cap(chof(), tarde(brochazo(.22, .02, .08) * .5, .04))
def polilla(d):      # aleteo seco, desigual
    return cacho([(q, cap(rui(.03, 500, 3800, .004, .008), bar(170, 110, .03, .01) * .4), R(.3, 1)) for q in np.cumsum(R(.045, .125, int(d / .07))) if q < d - .05], d)
def cohetes(L, g0=.30, tope=9e9, lanza=.035):      # [(estalla, sube, x en pantalla −1…1, tamaño 0…1, tipo, n)]
    for tb, su, x, k, tipo, n in L:
        if tb > tope: continue
        a = max(tb - su, 0); fa = fase(tb)
        if fase(a) == fa and a > 0: A(cohete(tb - a), a, lanza, x, .2, n='sube un cohete' if n else None)
        A(estallido(k, tipo), Q(tb), g0 * (.45 + .75 * k), x, .30, n=n)

# ================= A · EL BROCHAZO, LA TARJETA Y LOS VECINOS (frase 1) =================
TIR, CIE, LAN_, CLA, COG, LLE, MET, PUM, BOF, DES, SUB = M.T_TIR_a, M.T_CIE_a, M.T_LAN_a, M.T_CLA_a, M.T_COG_a, M.T_LLE_a, M.T_MET_a, M.T_PUM_a, M.T_BOF_a, M.T_DES_a, M.T_SUB_a
A(cap(brochazo(.46, .001, .07), bum(.4, 130, 60, .06) * .35), 0, .40, -.15, .10, n='BROCHAZO gigante en el fotograma 0'); fuerte(0, .40, .45)
A(brochazo(.30, .02, .08), .46, .26, .1, .10, n='brochazo'); A(brochazo(.27, .02, .07), .75, .24, .2, .10, n='brochazo'); A(brochazo(CIE - 1.0, .015, .09), 1.0, .32, .05, .14, n='brochazo que cierra el 0'); fuerte(1.0, .4, .6)
for q in (.21, .58, .9, 1.17, 1.49, 1.66, 1.98, 2.31): A(gota(), q + R(-.03, .03), R(.02, .045), R(-.4, .5), .10, n='gotas de pintura' if q < .3 else None)
A(cap(chof(), bum(.35, 150, 70, .05) * .6), CIE - .01, .28, .1, .15, n='¡chof!: el 0 queda cerrado'); fuerte(CIE, .08, .6)
x = tt(.55); A(np.sin(2 * pi * np.cumsum(150 + 90 * np.exp(-x * 7) + 14 * np.sin(2 * pi * 15 * x)) / SR) * env(.55, .003, .13) + .25 * mod(420, MADERA, .55, .05)[:len(x)], TIR + .02, .16, .15, .12, n='la cuerda da el tirón (nada de viento)')
A(cap(bum(.8, 78, 34, .17), clic(420) * .2), Q(CIE + .22), .26, 0, .12, n='se lee la casa entera: golpe grave y blando')
A(gozne(.62, 210, 270), CIE + .28, .045, .3, .15, n='la cuerda cruje al columpiarse'); A(gozne(.45, 250, 200), CIE + 1.35, .028, .3, .15)
A(fiu(CLA - LAN_, 700, 1300), LAN_, .055, .2, .10, n='la tarjeta vuela girando'); [A(tela(.05, 1500, 7000), LAN_ + q, R(.025, .045), .2 - .2 * q, .05) for q in (.05, .15, .23, .34, .42, .52, .60)]
A(cap(clic(1500), tarde(clic(2100) * .7, .045), boing(260, 210, .32, 14) * .35), Q(CLA), .22, 0, .12, n='clic: la tarjeta, colgada del cordel'); fuerte(CLA, .06, .55)
for k, i in enumerate((1, 9, 4, 14, 6, 11, 2, 16, 8, 12)): A(pop(R(260, 520)), CLA - .50 + .046 * k + R(-.016, .016), R(.05, .10), R(-.6, .6), .10, n='los vecinos brotan' if k == 0 else None)
A(cap(tela(.13, 500, 4200), mod(660, MADERA, .1, .016) * .7), tw(1, 'lado') + .03, .10, -.1, .10, n='giran la cabeza a la vez')
A(cap(clic(1200), papel(.06), boing(300, 420, .24, 16) * .5), COG - .02, .20, 0, .10, n='el abuelo arranca la tarjeta'); fuerte(COG, .06, .6)
# ================= A · EL CAJERO (frase 2) =================
for q, p, n in ((M.Z1_a, -.1, 'zancada gigante'), (M.Z2_a, -.2, None), (LLE, -.1, 'llega al cajero')): A(cap(paso(), bum(.3, 130, 60, .05) * .5), Q(q), .15, p, .12, n=n)
for q in (COG + .07, M.Z1_a + .02, M.Z2_a + .02): A(boing(190, 330, .24, 17), q, .045, 0, .08)
A(chirrido(.14, 900, 700), LLE + .02, .05, -.1, .08, n='frena en seco')
A(cap(clic(1300), tarde(rui(.16, 500, 2600, .03, .06) * .5, .03), tarde(clic(800) * .7, .17)), MET, .15, -.1, .05, n='mete la tarjeta')
for j, q in enumerate(M.PUL_a): A(cap(pitido((1230, 1480, 1230, 1660)[j]) * .6, clic(1700) * .3), q, .075, -.2, .05, n='teclea 2-5-8-0' if j == 0 else None)
a = tw(2, 'y'); d = PUM - a - .02; x = tt(d); A((nor(grano(d, 60, 260, 5, 14, .3)) + .5 * azar_(d, .03, lambda: hierro(R(260, 620), .12, .02), .8)[:len(x)]) * (.12 + .88 * (x / d) ** 2), a, .20, -.15, .12, n='el cajero tiembla, retumba y se hincha'); A(gozne(d * .8, 170, 420), a + d * .2, .055, -.15, .1)
w = Q(PUM); A(cap(bum(.9, 120, 40, .16), hierro(330, .8, .14) * .6, rui(.05, 600, 9000, .0004, .012) * .7), w, .58, -.15, .20, n='¡PUM!: escupe el billete'); fuerte(w, .16, .30)
w = Q(BOF); A(cap(rui(.05, 500, 6500, .0005, .011), bar(300, 140, .07, .02) * .7, papel(.12) * .4), w, .42, 0, .10, n='¡plaf!: 50 € en la cara'); fuerte(w, .08, .40); A(boing(420, 180, .45, 18), w + .05, .08, 0, .10, n='el billete tiembla en la cara')
A(caja(), w + .32, .10, -.3, .25, n='caja registradora'); A(papel(.14), DES - .02, .10, 0, .08, n='se lo despega'); A(papel(.22), tw(2, 'cincuenta') + .50, .05, .1, .08, n='lo mira a contraluz'); A(brillo([NT(c, 880) for c in (3, 7, 10)], .05), tw(2, 'euros') + .04, .06, .1, .3, n='es de verdad: brillo'); [A(paso(), tw(2, 'euros') + q, .08, .1, .08, n='da saltitos' if q < .4 else None) for q in (.30, .61)]
# ================= A · LA COLA Y LOS DÍAS (frases 3-4) =================
esc = [0, 3, 5, 7, 10, 12, 15, 17, 19, 22, 24, 27]
for k, j in enumerate((3, 4, 6, 7, 9, 10, 12, 14, 15, 18, 20, 22)): A(cap(pop(NT(esc[k], 262)), mod(NT(esc[k], 524), MADERA, .12, .022) * .6), M.BRO_a(j) + R(-.018, .018), R(.07, .12), -.4 + .07 * k, .16, n='brotan en fila, cada uno más agudo' if k == 0 else None)
for k, q in enumerate(M.SAC_a):
    A(cap(bar(190, 95, .14, .04), hierro(R(300, 420), .25, .05) * .5, tarde(billetes(.55) * .8, .03)), Q(q), (.17, .24, .18, .15, .23, .25)[k], -.35, .14, n=f'el cajero escupe billetes ({k + 1})'); fuerte(q, .07, .65)
    if k in (1, 5): A(caja(), q + .10, .075, -.3, .25, n='caja registradora')
    for j in range(5): A(paso('suave'), q + .33 + .035 * j + R(0, .025), R(.02, .05), R(-.5, .4), .06, n='la cola avanza de un saltito' if j == k == 0 else None)
    andar(q + .20, min(q + 1.0, ini(5)), .17, .045, -.3, .3, 'suave')
# ================= A · EL RICO EN SU TRONO (frase 5) =================
BRI, TRO, PAG5, TON5 = tw(5, 'brinda'), tw(5, 'trono'), tw(5, 'paga'), tw(5, 'tonto')
A(cap(cristal(2150, .30), cristal(3220, .2) * .4), BRI, .10, -.1, .30, n='la copa de oro'); A(chof(), BRI + .06, .05, -.1, .1); A(brillo([NT(c, 440) for c in (3, 7, 10, 15, 19)], .045), TRO, .07, .1, .4, n='el trono: brillo de oro')
A(cap(cristal(2150, .25), tarde(chof(), .03) * .8), PAG5 + .04, .11, -.2, .25, n='brinda y se le derrama'); [A(gota(), PAG5 + q, R(.02, .05), -.4, .1) for q in (.22, .31, .37, .49)]; A(cap(chof(), rui(.18, 600, 4500, .01, .05) * .5), TON5 + .10, .11, -.2, .12, n='segundo chorretón')
for q in (ult(5) + .02, ult(5) + .16): A(cap(tela(.1), bar(160, 90, .07, .02)), q, .035, .1, .08)
# ================= B · LA FIESTA (frase 6) =================
PIS, CH1, CH2, BARB, SAL6, BAN = M.T_PIS_b, M.T_CH1_b, M.T_CH2_b, M.T_BARB_b, M.T_SAL_b, tw(6, 'banda')
A(cap(clic(2400), tarde(brillo([NT(c, 880) for c in (0, 4, 7)], .06) * .6, .05)), tw(6, 'jardín') + .05, .065, -.3, .25, n='se encienden las bombillas')
x = tt(.42); A((nor(banda(rng.standard_normal(len(x)), 300, 3200)) * .6 + np.sin(2 * pi * np.cumsum(np.linspace(90, 340, len(x))) / SR)) * np.clip(x / .03, 0, 1) * np.clip((.42 - x) / .05, 0, 1), PIS, .15, -.25, .12, n='la piscina se hincha de golpe'); A(boing(150, 260, .4, 13), PIS + .38, .12, -.25, .12, n='goma tensa')
for q, p, g, n in ((CH1, -.35, .28, '¡chapuzón!'), (CH2, -.15, .24, 'el segundo chapuzón')): A(chapuzon(), Q(q), g, p, .16, n=n); fuerte(q, .10, .6)
A(baja_silbando(.42, 1900, 700), BARB - .43, .06, .25, .12, n='la barbacoa cae del cielo'); w = Q(BARB); A(cap(chapa(110, .8, .13), hierro(300, .8, .15) * .6, bum(.5, 110, 45, .1)), w, .42, .25, .15, n='¡CLONC!: la barbacoa aterriza'); fuerte(w, .12, .45)
A(hierro(340, .4, .07), BARB + .37, .11, .25, .12, n='rebota'); A(hierro(380, .3, .05), BARB + .56, .05, .25, .12); A(fuego(.6), BARB + .02, .15, .25, .10, n='sale la llamarada')
sis = M.T_SUST_b - BARB - .2; x = tt(sis); ponv((nor(banda(rng.standard_normal(len(x)), 3500, 9500)) * .5 + azar_(sis, .045, lambda: rui(.012, 2500, 9000, .0003, .003))[:len(x)]) * np.clip(x / .3, 0, 1) * np.clip((sis - x) / .3, 0, 1), BARB + .2, .028, [.3, .15, .3, .3], .05, n='la carne chisporrotea')
for w_, x0, d_, n in (('bombo', 0, -.04, '¡POM!: cae el del bombo'), ('trompeta', -.3, .02, 'cae el de la trompeta'), ('guitarra', .3, .10, 'cae el de la guitarra')): A(boing(180, 380, .28, 15), SAL6 + d_ + .02, .05, x0, .08); A(cap(paso(), bum(.5, 105, 52, .12) * (1.2 if w_ == 'bombo' else .3)), Q(SAL6 + d_ + .46), .24 if w_ == 'bombo' else .11, x0, .12, n=n)
fuerte(SAL6 + .42, .14, .6)
# ================= B · «¿Y A TI NO TE IMPORTA?» (frase 7) =================
mo, esc_, sip = ini(7) - .30, tw(7, 'importa') + .12, tw(7, 'nada', 0, True) - .52
A(bocado(), mo, .14, .1, .05, n='muerde la brocheta'); A(crac(3, .08, 520) * .6, mo + .16, .06, .1, .04); A(cap(rui(.08, 900, 6000, .003, .018), bar(500, 250, .04, .012) * .4), esc_, .10, .1, .06, n='se le escapa un trocito'); A(chof() * .6, esc_ + .46, .03, 0, .05)
x = tt(.24); A(nor(banda(rng.standard_normal(len(x)), 900, 3800)) * np.sin(pi * x / .24) * (.6 + .4 * x / .24), sip + .02, .05, -.2, .05, n='el pintor da un sorbo, tan tranquilo'); A(cap(mod(520, MADERA, .1, .02), clic(900) * .4), tw(7, 'tonto') + .03, .07, -.2, .15, n='mira de reojo a la mansión: toc')
for q in (tw(6, 'barbacoa') + .62, ini(7) + .5, tw(7, 'importa') + .5): A(cap(fiu(.18, 400, 700) * .5, tarde(rui(.25, 2500, 9000, .004, .08), .5)), q, .045, .35, .06, n='voltea la hamburguesa' if q < ini(7) else None)
# ================= B · LA TARJETA Y LA LANGOSTA (frase 8) =================
COG8, TAR8, TRAY, POP, LID, LAZ, CAT = tw(8, 'coge'), tw(8, 'tarjeta'), M.T_TRAY_b, M.T_POP_b, M.T_LID_b, M.T_LAZ_b, M.T_CAT_b
andar(ini(8) - .10, COG8 + .4, .20, .11, .6, .05, 'fino', 'el rico desfila con sus zapatos de oro')
A(cap(clic(1500), papel(.05) * .6, boing(280, 400, .26, 15) * .5), COG8 + .01, .19, 0, .10, n='coge la tarjeta del cordel'); fuerte(COG8, .06, .6); A(brillo([NT(c, 880) for c in (3, 10, 15)], .05), TAR8 + .02, .065, 0, .3, n='la tarjeta brilla')
andar(tw(8, 'pide') - .80, TRAY, .17, .05, .6, .3, 'fino'); A(hierro(900, .3, .06), TRAY, .07, .2, .15, n='agarra la bandeja')
w = Q(POP); A(cap(campana(620, 1.4, .38), hierro(760, .5, .1) * .4, bum(.4, 150, 60, .07) * .7), w, .34, .1, .25, n='¡TIN!: salta la campana'); A(boing(160, 420, .42, 16), w + .01, .16, .1, .12, n='sale la langosta'); fuerte(w, .12, .45)
for q, g in ((.33, .12), (.55, .15), (.62, .09), (.80, .12)): A(cap(mod(R(900, 1200), MADERA, .06, .010), clic(R(1300, 1900)) * .6), POP + q, g, .1, .10, n='clac de las pinzas' if q < .4 else None)
w = Q(LID); A(cap(campana(520, 1.3, .34), mod(240, MADERA, .15, .03) * .6), w, .27, .3, .25, n='¡clonc!: la campana, de sombrero en el mayordomo'); fuerte(w, .10, .55)
A(fiu(CAT - LAZ, 900, 500), LAZ, .07, 0, .12, n='la langosta vuela a los vecinos'); A(cap(tela(.2), mod(420, MADERA, .1, .02) * .5, bar(180, 90, .1, .03)), CAT, .15, .1, .12, n='la cazan')
# ================= B · EL CAMIÓN DE CHAMPÁN (frase 9) =================
CAM, FRE, TAP, IDO = tw(9, 'camión'), M.T_FRE_b, M.T_TAP_b, M.T_IDO_b
ponv(motor(1.15, [62, 60, 44, 30, 27], [.2, 1, .9, .35, .2], .8), CAM - .55, .20, [.9, .5, 0, 0], .1, n='el camión entra lanzado (motor continuo)')
a = CAM - .16; A(cap(derrape(FRE - a + .06), chirrido(FRE - a, 980, 640) * .75), a, .34, .15, .18, n='FRENAZO: derrapa'); fuerte(a, FRE - a, .72)
w = Q(FRE); A(cap(bum(.6, 88, 38, .13), lamento(.3, 180, 130) * .4, azar_(.35, .035, lambda: cristal(R(1900, 3300), .08), -.6) * .45), w, .32, 0, .16, n='se clava: cabecea y tintinean las botellas'); fuerte(w, .09, .5); A(aire(.35), FRE + .05, .07, .1, .12)
w = Q(TAP); A(corcho(), w, .56, .2, .28, n='¡POP!: el tapón'); fuerte(w, .10, .28); A(espuma(1.0), TAP + .03, .17, .15, .12, n='sale el chorro de espuma'); A(baja_silbando(.5, 900, 1500) * .7, TAP + .06, .035, .3, .2); A(cap(chof(), cristal(2000, .15) * .5), TAP + .42, .08, 0, .1, n='se le llena la copa')
ponv(motor(1.5, [30, 40, 52, 48], [.3, 1, .7, 0], .7), IDO, .12, [0, -.3, -.8, -.9], .1, n='el camión se va')
# ================= B · LOS FUEGOS (frase 10) =================
cohetes([(q[0], q[1], pos(q[2][0], 26), min(1, max(0, (q[3] - 9) / 8)), q[6], ('EL PRIMER ESTALLIDO: revienta el cielo' if i == 0 else 'estallido')) for i, q in enumerate(M.FU_b) if q[0] < T_BC], .34); w = Q(M.FU_b[0][0]); A(bum(1.6, 74, 26, .4), w, .40, 0, .3); fuerte(w, .16, .38); fuerte(tw(10, 'tonto'), .10, .6)
A(cap(cristal(2150, .28), tarde(chof(), .04) * .4), tw(10, 'paga') + .02, .09, .1, .3, n='el rico brinda')
# ================= C · TECLEA SIN MIRAR (frase 11) =================
PIN, MIR, MIS = tw(11, 'PIN'), tw(11, 'mira'), tw(11, 'mismo'); COP = M.T_COP_c
cohetes([(q[0], .40, pos(q[1], 20), (q[3] - 8) / 11, q[5], 'estallido lejano') for q in M.FU_c if q[0] < tw(12, 'plena') - .01] + [(q[0], q[1], pos(q[2][0], 26), .4, q[6], None) for q in M.FU_b if q[0] >= T_BC], .13, lanza=.015)
andar(T_BC - .05, T_BC + .60, .15, .06, .6, .3, 'bota', 'llega el del datáfono'); A(fiu(.5, 900, 600), COP + .02, .05, .2, .1, n='tira la copa por encima del hombro'); w = COP + .86; A(cap(cristal(1900, .16), clic(1500) * .5), w, .10, .4, .25, n='la copa rebota en la calzada'); A(cristal(2100, .10), w + .28, .05, .45, .25); A(cristal(2250, .07), w + .45, .025, .45, .25)
for j, q in enumerate(M.TEC_c): A(cap(pitido((988, 1175, 988, 1319)[j], .085) * .7, clic(1700) * .4), q, .10, .25, .05, n='teclea 2-5-8-0 sin mirar' if j == 0 else None)
A(cap(pitido(1319, .10), tarde(pitido(1760, .16), .11)), MIR + .22, .075, .25, .12, n='bip-bip: pago aceptado'); A(cap(tela(.18), boing(240, 330, .3, 13) * .5), MIS, .075, 0, .08, n='se encoge de hombros')
# ================= C · MOMENTO ESPECIAL: LA TRACA, «CERO», EL SILENCIO Y LA VUELTA (frases 12-14) =================
PLE, VIB, SLT, CAZ, SALD = tw(12, 'plena'), tw(12, 'vibra'), M.T_SLT_c, M.T_CAZ_c, tw(12, 'saldo')
TR = [q for q in M.FU_c if PLE - .01 <= q[0] < APA - .06]; FZ = [.95, .30, .55, .18, .75, .35, .62, .22, .88, .30, .16, .70, .45, .92, .28, .66, 1.0]      # unos gordos y otros pequeños: una traca de verdad no lleva compás
for j, q in enumerate(TR): k = FZ[j % 17]; A(estallido(k, q[5]), Q(q[0]) + (R(-.012, .03) if k < .6 else 0), .13 + .34 * k * (.8 + .2 * j / len(TR)), pos(q[1], 40), .30, n='TRACA: estallido' if j in (0, len(TR) - 1) else None); k > .8 and fuerte(q[0], .09, .55)
d = APA - PLE; x = tt(d); ponv((azar_(d, .010, lambda: rui(R(.006, .03), R(900, 2600), R(6000, 11000), .0002, R(.002, .008)), .55)[:len(x)] + .55 * nor(grano(d, 50, 320, 3, 9, .5))) * np.clip(x / .15, 0, 1) * (.45 + .55 * x / d), PLE, .24, [-.4, .3, -.2, .3, 0], .25, n='TRACA: petardeo y retumbo sin parar')
for q in range(9): a_ = PLE + d * q / 9 + R(0, .15); a_ + .3 < APA and A(cohete(.28), a_, R(.02, .04), R(-.6, .6), .2)
A(zumbido(SLT - VIB + .12), VIB - .10, .19, .1, .05, n='bzzz: vibra el móvil'); fuerte(VIB - .10, SLT - VIB + .1, .55); A(boing(330, 640, .3, 17), SLT, .10, .15, .08, n='le salta de la mano'); A(cap(rui(.05, 400, 3500, .0006, .012), bar(210, 110, .06, .02)), CAZ, .17, .1, .06, n='lo caza'); A(zumbido(.28), CAZ + .03, .13, .1, .05, n='sigue vibrando'); fuerte(CAZ, .3, .6)
A(cap(campana(1318, .9, .2), tarde(campana(1760, 1., .24), .09)), SALD - .03, .12, .1, .2, n='mensaje del banco'); fuerte(SALD - .03, .2, .6); EV.append((round(APA, 3), f'SILENCIO TOTAL hasta {SIL:.2f}: se cortan traca, música, ecos y ambiente; solo queda su voz', 0))
# los vasos suben en ola, de atrás adelante, muy flojito
for k, c in enumerate(sorted(M.CAL_c, key=lambda q: q[3])):
    if k % 2 == 0 and c[3] > SIL: A(cristal(NT((15, 19, 22, 27, 31, 34, 39, 43)[(k // 2) % 8], 440) if k else 1300, .30), c[3] + R(0, .02), .030 + .004 * k, pos(c[1], 6), .35, n='los vasos se levantan en ola' if k == 0 else None)
w = Q(ENC); fuerte(w - .01, .26, .02); fuerte(w + .25, .35, .45)
A(cap(bum(2.4, 82, 25, .75) * 1.2, rui(.10, 500, 9500, .0003, .022), rui(2.0, 45, 1100, .002, .5) * .8, hierro(150, 1.6, .4) * .30), w, 1.15, 0, .40, n='LA VUELTA: el golpe más fuerte del vídeo'); [A(estallido(1, 'sauce'), w + q, .62, p, .35, n=None) for q, p in ((.0, 0), (.03, -.5), (.045, .5))]
A(rui(1.5, 3500, 12000, .001, .35), w, .22, 0, .3, n='platillazo'); A(nor(sum(np.sin(2 * pi * f * tt(.05)) for f in (90, 180))) * env(.05, .001, .02), w, .2)
cohetes([(q[0], .38, pos(q[1], 22), (q[3] - 8) / 11, q[5], 'estallido de la fiesta') for q in M.FU2_c if q[0] > ENC + .08 and q[0] < C1 - .05], .27, lanza=.02)
TON13 = tw(13, 'tonto'); A(cap(bum(.9, 96, 38, .22), nor(cap(*[tarde(paso(), R(0, .06)) for _ in range(6)])) * .5), Q(TON13 + .02), .34, 0, .2, n='la calle entera salta'); fuerte(TON13, .10, .5)
for q in np.cumsum(R(.015, .06, 60)): ENC + .5 + q < C1 - .1 and A(rui(.025, R(900, 1500), R(3500, 6500), .0005, .007), ENC + .5 + q, R(.02, .055) * (1 if ENC + .5 + q < ult(13) + .2 else .5), R(-.6, .6), .12, n='aplausos' if q < .06 else None)
VUE, SUA = M.T_VUE_c, tw(14, 'suya'); A(cap(fiu(.24, 500, 1100) * .7, tarde(clic(1300), .22)), VUE, .13, 0, .1, n='le da la vuelta a la tarjeta'); fuerte(VUE + .2, .06, .6)
A(cap(bum(.45, 90, 40, .12), mod(196, MADERA, .3, .05) * .5), Q(SUA + .05), .30, 0, .15, n='«SR. RICO»: golpe seco'); fuerte(SUA + .05, .07, .55); w = VUE + .22 + .42; w < C1 - .08 and A(cap(clic(800), mod(330, MADERA, .15, .03)), w, .10, .2, .1, n='se le cae el móvil')
# ================= C · EL PASADO: LA MANSIÓN PINTADA Y SIN COBRAR (frase 15) =================
for a, b, g in ((M.P1_c, M.P1f_c, .26), (M.P2_c, M.P2f_c, .30)): A(brochazo(b - a + .10, .02, .10), a, g, -.1, .14, n='brochazo a la mansión'); fuerte(a, .12, .7); A(chof(), b, g * .4, .1, .1)
A(brillo([NT(c, 440) for c in (3, 7, 10, 12, 15, 19)], .05), M.P2f_c + .06, .06, .1, .35, n='la mansión, morada entera'); andar(tw(15, 'pintado') - .10, tw(15, 'mansión') + .14, .19, .07, .7, .3, 'fino', 'llega el rico'); A(papel(.35), tw(15, 'mansión') + .10, .075, .3, .06, n='abanica el fajo'); A(tela(.16), tw(15, 'mansión') + .32, .05, -.2, .06, n='él pone la mano')
[A(cap(mod(R(560, 640), MADERA, .08, .012), clic(900) * .3), tw(15, 'y') + q, .055, .25, .10, n='que no, que no: el dedo' if q < .05 else None) for q in (.03, .13, .29)]
COB = tw(15, 'cobró'); A(cap(tela(.10, 300, 2200), tarde(cap(bar(170, 90, .08, .025), clic(700) * .5), .04), tarde(llaves(4, .15) * .25, .05)), COB + .01, .15, .25, .08, n='se guarda el fajo'); A(cap(paso(), bum(.2, 150, 70, .04) * .5), COB + .20, .11, -.2, .1, n='pisotón del pintor'); andar(COB + .14, M.T_ABF_c + .5, .17, .055, .3, .7, 'fino')
ABF = M.T_ABF_c; A(cap(gozne(.72, 95, 150), lamento(.7, 120, 90) * .5, nor(grano(.75, 50, 240, 4, 12, .4)) * .5), ABF, .20, 0, .22, n='la mansión se abre como una casa de muñecas'); A(cap(bum(.5, 95, 45, .10), mod(140, MADERA, .4, .08) * .7), ABF + .76, .24, 0, .18, n='tope: toc'); fuerte(ABF + .76, .07, .65)
# ================= C · LA NEVERA (frase 16) =================
NEV, TOM, NIL, ECH = tw(16, 'nevera'), M.T_TOM_c, tw(16, 'ni'), tw(16, 'echó'); A(cap(tela(.12), brillo([NT(c, 880) for c in (0, 7)], .06) * .5), NEV + .02, .06, .1, .2, n='ahí está el PIN')
A(cap(clic(1500), tarde(clic(2100) * .6, .03), papel(.04) * .4), Q(TOM), .22, .15, .08, n='clac: quita la tarjeta azul'); fuerte(TOM, .05, .55); [A(clic(R(1700, 2600)), TOM + q, g, .2, .05, n='las demás se balancean' if q < .15 else None) for q, g in ((.12, .05), (.21, .035), (.37, .03), (.49, .018))]
A(cap(fiu(.12, 500, 900) * .6, tela(.12)), NIL - .20, .07, -.1, .06, n='la esconde'); andar(NIL - .35, ECH, .18, .07, .7, .25, 'fino', 'pasa el rico'); [A(cap(bocado(), tarde(crac(3, .06, 640) * .5, .10)), ECH + q, g, .25, .05, n='come y ni mira' if q < 0 else None) for q, g in ((-.14, .10), (.28, .07))]
A(cristal(NT(27, 440), .22), ECH + .47, .055, -.1, .3, n='le guiña un ojo'); andar(ECH + .46, C2, .18, .04, .3, .7, 'fino')
# ================= C · EL MANTEO (frase 17) =================
cohetes([(q[0], .40, pos(q[1], 20), (q[3] - 8) / 11, q[5], 'estallido de la fiesta') for q in M.FU3_c if q[0] >= C2 and q[0] < M.T_CLA_c - .2], .24, lanza=.018)
s1, s2 = M.SAL3_c; LAN17, CAE = M.T_LAN_c, M.T_CAE_c
A(cap(boing(150, 330, .4, 12), tela(.2)), C2 + .01, .15, 0, .1, n='lo mantean: ¡arriba!'); A(cap(tela(.22, 200, 2400), bum(.4, 100, 52, .08)), s1[1], .17, 0, .1, n='cae en los brazos'); A(cap(boing(160, 380, .42, 12), tela(.2)), s2[0], .17, 0, .1, n='¡arriba otra vez!'); A(cap(tela(.22, 200, 2400), bum(.4, 95, 50, .08)), s2[1], .18, 0, .1)
w = Q(LAN17); A(cap(boing(140, 460, .55, 11), bum(.4, 120, 55, .08) * .7, tela(.2) * .6), w, .30, 0, .15, n='¡y a volar!: el lanzamiento largo'); fuerte(w, .10, .6); m_ = (LAN17 + CAE) / 2; A(silbato(m_ - LAN17 - .05, 420, 1500), LAN17 + .05, .060, 0, .25, n='sube (flauta de émbolo)'); A(silbato(CAE - m_ - .06, 1500, 330), m_ + .04, .070, .1, .25, n='y cae')
w = Q(CAE); A(cap(bum(.8, 100, 36, .17), rui(.25, 200, 2600, .001, .05) * .6, tierra(.35, .10) * .5), w, .48, .05, .18, n='¡PLOF!: aterriza en el jardín'); fuerte(w, .12, .42); A(boing(260, 140, .4, 14), w + .10, .07, .05, .1); A(cap(chof(), cristal(1500, .05) * .3), CAE + .08, .07, .3, .08, n='salta el café')
# ================= C · CARTERA VACÍA Y OTRO BOTE (frase 18) =================
ABR, CAR, POL, AL2, TAC, MO2, SUBC, PINC = tw(18, 'abre'), tw(18, 'cartera'), M.T_POL_c, M.AL2_c, M.T_TAC_c, M.MO2_c, M.T_SUB_c, M.T_PIN_c
andar(tw(18, 'pagarle') + .02, tw(18, 'pagarle') + .5, .19, .07, -.1, .1, 'fino', 'se acerca a pagar'); A(cap(tela(.14), clic(700) * .3), ABR + .08, .07, 0, .06, n='saca la cartera'); A(cap(gozne(.20, 330, 420) * .6, tarde(clic(1000) * .6, .02), tela(.15) * .5), CAR - .06, .12, 0, .08, n='la abre: cuero que cruje')
ponv(polilla(1.6), POL, .095, [-.05, .1, .35, .3, .1], .12, n='sale una polilla'); fuerte(POL, .5, .6); [A(cap(tela(.06, 300, 2000), mod(300, MADERA, .06, .01) * .4), POL + q, g, 0, .05, n='la sacude: nada' if q < .4 else None) for q, g in ((.36, .07), (.47, .05), (.63, .06))]
w = Q(AL2); A(cap(corcho() * .5, hierro(520, .5, .09), chof() * .6), w, .32, .1, .14, n='¡plop!: abre otro bote'); fuerte(w, .08, .5); A(fiu(TAC - AL2 - .05, 600, 900), AL2 + .04, .04, .05, .1, n='la tapa vuela'); A(cerdas_bote(), MO2 + .02, .16, .15, .1, n='moja la brocha')
A(cap(boing(170, 360, .3, 13), gozne(.2, 240, 340) * .5), SUBC, .13, .2, .1, n='la cuerda tira de él'); w = Q(TAC); A(cap(hierro(430, .8, .18), mod(230, MADERA, .15, .03) * .5), w, .25, 0, .15, n='¡clonc!: la tapa, en la cabeza del rico'); fuerte(w, .08, .55)
if TOT - PINC > .08: A(brochazo(TOT - PINC + .02, .015, .05), PINC, .36, -.1, .12, n='BROCHAZO nuevo: empalma con el del fotograma 0'); fuerte(PINC, .2, .6)
# ================= AMBIENTE: barrio de día, grillos de noche =================
X = np.arange(NB) / SR; _h = lambda f, t: f(t) % 24
def hora(t): return M.hora_a(t) % 24 if t < T_AB else M.hora_b(t) % 24 if t < T_BC else 22 if t < C1 else 12 if t < C2 else 22 if t < M.T_CLA_c else 8
_t = np.arange(0, NB / SR, .05); _d = np.array([1. if 6.5 < hora(min(t, TOT - .01)) < 20.5 else 0. for t in _t]); DIA = np.interp(X, _t, uniform_filter1d(_d, 5)); COC = np.interp(X, [ini(16) + .3, ini(16) + .7, C2 - .05, C2], [0, 1, 1, 0])
def suma(x, e_, lv, desf=211): AMB[:, 0] += x * e_ * lv; AMB[:, 1] += np.roll(x, desf) * e_ * lv
ru = lambda lo, hi: nor(banda(rng.standard_normal(NB), lo, hi)); lento = lambda s, f=.7: .62 + .38 * np.sin(X * f + 2 * np.sin(X * .31 + s))
suma(ru(110, 700) * lento(0), 1 - .5 * COC, .011, 2300)      # la calle, lejos
gr = sum(np.sin(2 * pi * f * X + 3 * np.sin(X * .9 + f)) * np.clip(nor(banda(rng.standard_normal(NB), 5, 17)) * 2.4 - .25, 0, 1) * g for f, g in ((4150, 1), (4520, .8), (3870, .6))); suma(nor(gr) * lento(3), (1 - DIA) * 1., .0075, 3100)      # grillos, sin compás fijo
suma(nor(sum(np.sin(2 * pi * f * X + f) / k for k, f in enumerate((100, 200, 301), 1)) + .8 * ru(150, 900)), COC, .010)      # la nevera
x_ = np.clip(np.interp(X, [ini(5) - .2, ini(5) + .6, T_AB, T_AB + .6], [0, 1, 1, 0]), 0, 1); suma(ru(700, 5200) * (.7 + .3 * nor(ru(6, 25))), x_, .010, 1500)      # la fuente del rico
q = .3
while q < TOT:      # pájaros lejanos, sueltos, solo de día
    if DIA[int(q * SR)] > .9 and COC[int(q * SR)] < .1:
        f = R(2600, 4300); p = R(-.8, .8); g = .0060 * R(.4, 1)
        for k in range(rng.integers(2, 5)): y = np.sin(2 * pi * np.cumsum(np.linspace(f, f * R(1.05, 1.35), len(tt(.07)))) / SR) * np.sin(pi * tt(.07) / .07); pon(AMB, y, q + .10 * k + R(0, .03), g, p); f *= R(.9, 1.1)
    q += R(.7, 2.0)
EV.append((0., 'ambiente: calle con pájaros de día, grillos de noche, la fuente del rico y el zumbido de la nevera (muy flojo)', .01))
# ================= MÚSICA PROPIA: una cumbia de fiesta de barrio (acordeón, guitarra, bajo, güira y tambora) que se va convirtiendo en la banda =================
BRILLO = .22; _PK = {}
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
def acordeon(f, d):      # dos lengüetas un poco desafinadas, como los de verdad
    x = tt(d); o = 0
    for c, g in ((1.0032, 1), (.9968, .9), (2.0, .25)):
        p = 2 * pi * f * c * x; o = o + g * sum(np.sin(h * p + h * h) / h ** (.75 if h % 2 else .95) for h in range(1, 13) if h * f * c < 9000)
    return nor(o) * np.clip(x / .018, 0, 1) * np.clip((d - x) / .035, 0, 1) * (.85 + .15 * np.exp(-x * 9))
def trompeta(f, d, br=1.):
    x = tt(d); v = 1 + .006 * np.sin(2 * pi * 5.4 * x) * np.clip((x - .18) / .2, 0, 1) - .02 * np.exp(-x * 45); p = 2 * pi * f * np.cumsum(v) / SR; b = br * (np.clip(x / .035, 0, 1) * (.75 + .5 * np.exp(-x * 14))); o = sum(np.sin(h * p) * np.exp(-((h * f - 1250) / 1150) ** 2 * .5) * b ** (h * .18) for h in range(1, 14) if h * f < 10000)
    return nor(o + .5 * np.sin(p)) * np.clip(x / .014, 0, 1) * np.clip((d - x) / .045, 0, 1)
def guira(d): return rui(d, 3800, 10500, d * .35, d * .30) * (.6 + .4 * np.abs(nor(banda(rng.standard_normal(len(tt(d))), 40, 160))))
def tambor(f, c=.05): return cap(bar(f * 1.35, f, .28, c, 12), rui(.02, 900, 5000, .0005, .004) * .35)
ACO = dict(Am=(-12, -5, 0, 3, 7), F=(-16, -9, -4, 0, 3), E7=(-17, -7, -1, 2, 5), Dm=(-7, 0, 5, 8), C=(-9, -5, -2, 3, 7), G7=(-14, -7, -2, 2, 8), G=(-14, -7, -2, 2, 5)); ESC_ = (0, 2, 3, 5, 7, 8, 10)      # la escala: do mayor
def tercera(nt): L = [o * 12 + e for o in range(-2, 5) for e in ESC_]; i = L.index(nt); return L[i - 2]
RUEDA = dict(fiesta=['C', 'G7', 'G7', 'C', 'F', 'C', 'G7', 'C'], pompa=['C', 'F', 'G7', 'C'], sigilo=['Am', 'Dm', 'E7', 'Am'], calma=['C', 'G7', 'F', 'C']); _ = None
MEL = dict(fiesta=[7, _, 7, 10, _, 7, 10, _, 8, _, 8, 7, _, 5, 8, _, 5, _, 8, 12, _, 10, 8, 5, 7, _, 3, _, 7, 5, 3, _, 12, _, 12, 15, _, 12, 15, _, 10, _, 10, 7, _, 3, 7, _, 8, 7, 5, 2, _, 5, 2, _, 3, _, _, 3, _, -2, 0, 2],
    pompa=[3, _, 3, 5, 7, _, 10, _, 12, _, 10, 8, _, _, 5, _, 8, _, 8, 7, 5, _, 2, _, 3, _, 7, _, 3, _, _, _], sigilo=[0, _, 3, _, 2, _, _, -2, 5, _, 8, _, 7, _, _, 5, 2, _, 5, _, 2, _, -2, _, 0, _, 3, _, 0, _, _, _], calma=[7, _, _, 10, _, _, 7, _, 8, _, _, 5, _, _, 2, _, 5, _, _, 8, _, _, 12, _, 7, _, _, 5, 3, _, _, _])
def musica(a, b, est, g=1., ori=None, bar0=0, n=None, B=.625, banda_=0, lead=1, perc=1.):      # est: fiesta · pompa (el rico) · sigilo · calma. banda_ = 1: trompetas y bombo. ori = de dónde cuelga el compás
    if b - a < .15: return
    O = np.zeros((NB, 2)); ori = a if ori is None else ori; br = math.floor((a - ori) / (4 * B) + 1e-6); Ru, Me = RUEDA[est], MEL[est]
    def P(x, w, v, p=0):
        if a - .012 <= w < b - .04: pon(O, x, w + (R(0, .009) if w > .01 else 0), v * R(.82, 1.08), p)
    while ori + br * 4 * B < b:
        t_ = ori + br * 4 * B; k8 = (br + bar0) % len(Ru); ac = Ru[k8]; ch = ACO[ac]; W = lambda k: t_ + k * B; m1 = Me[k8 * 8:k8 * 8 + 8]
        if est == 'fiesta':
            for k, j, v in ((0, 0, .14), (2, 1, .105), (3, 0 if br % 2 else 2, .10)): P(guit(NT(ch[j] if j else ch[0]), .75), W(k), v, -.05); banda_ and P(fagot(NT(ch[j] - (12 if ch[j] > -6 else 0)), .30), W(k), v * .8, .1)
            for k, v in ((.5, .050), (1.5, .062), (2.5, .046), (3.5, .058)): [P(guit(NT(c), .22, .99), W(k) + .009 * j, v, .3) for j, c in enumerate(ch[-3:])]
            for k in range(4):
                P(guira(.13), W(k), .020 * perc, -.35)
                if R() < .85: P(guira(.055), W(k + .5), .013 * perc, -.35); P(guira(.05), W(k + .75), .015 * perc, -.3)
            for k, f_, v in ((.5, 205, .045), (1.5, 200, .06), (2.75, 215, .035), (3.5, 165, .07)) if br % 2 else ((.5, 205, .05), (1.5, 165, .06), (3.25, 215, .035), (3.5, 200, .06)): P(tambor(f_ * R(.98, 1.02)), W(k), v * perc, .2)
            if banda_:
                for k, v in ((0, .17), (2, .13)) + (((3.5, .10),) if br % 2 else ()): P(cap(tambor(74, .11), tambor(150, .04) * .5), W(k), v, 0)
                br % 4 == 0 and P(rui(.8, 3500, 11000, .001, .22), W(0), .035, .2)
        elif est == 'pompa':
            for k, j in ((0, 0), (1, 2), (1.5, 3), (2, 1), (3, 2), (3.5, 3)): P(guit(NT(ch[j]), .7), W(k), .10 if j < 2 else .055, .2 if j > 1 else -.1)
            P(tambor(82, .09), W(0), .08); P(cristal(NT(ch[2] + 24), .12), W(2), .012, .3)
        elif est == 'sigilo':
            for k in ((1, 2.5) if br % 2 else (1, 3)): [P(guit(NT(c), .16, .97), W(k) + .010 * j, .055, .25) for j, c in enumerate(ch[1:4])]
            P(guit(NT(ch[0]), .5), W(0), .12, -.1); P(guit(NT(ch[1]), .4), W(2), .08, -.1); P(tapa(), W(3.5 if br % 2 else 1.5), .05, .1)
        else:
            for k, j in ((0, 0), (.5, 2), (1, 3), (1.5, 1), (2, 1), (2.5, 3), (3, 2), (3.5, 3)): P(guit(NT(ch[j]), .9), W(k), .11 if k in (0, 2) else .055, .25 if j > 1 else -.1)
        P(arco(NT(ch[0] + 12), min(4 * B, b - t_), .12), t_, .008, 0); [P(arco(NT(c + 12), min(4 * B, b - t_), .12), t_, .006, p) for c, p in zip(ch[-3:], (-.4, 0, .4))]      # colchón, para que no queden agujeros
        for k, nt in enumerate(m1):
            if nt is None or not lead: continue
            L_ = next((j for j in range(1, 8 - k) if m1[k + j] is not None), 8 - k); d = min(1.1, L_ * B / 2 * .88); w = W(k / 2)
            if est == 'fiesta' and banda_: P(trompeta(NT(nt + 12), d), w, .10, -.2); P(trompeta(NT(tercera(nt) + 12), d, .8), w, .055, .2); P(acordeon(NT(nt), d), w, .030, .3)
            elif est == 'fiesta': P(acordeon(NT(nt + 12), d), w, .080, -.15); P(acordeon(NT(tercera(nt) + 12), d), w, .040, .15)
            elif est == 'pompa': P(fagot(NT(nt - 12), d), w, .12, -.1); P(guit(NT(nt + 12), .7), w, .06, .2)
            elif est == 'sigilo': P(guit(NT(nt + 12), .30, .985), w, .10, -.15); k % 4 == 0 and P(fagot(NT(nt - 12), .18), w, .06, .1)
            else: P(acordeon(NT(nt), d * .95), w, .045, -.1); P(guit(NT(nt + 12), .9), w, .06, .2)
        br += 1
    i, j = int(a * SR), int(min(b, NB / SR) * SR); k = int(.09 * SR)
    if b < TOT - .01: O[j:j + k] *= np.linspace(1, 0, k)[:len(O[j:j + k]), None]; O[j + k:] = 0      # lo del final no se corta: su cola entra por el principio
    r = math.sqrt((O[i:j] ** 2).mean()) + 1e-9; MUS[fase(a)] += (O * (g / r)).astype(np.float32); EV.append((round(a, 2), f'MÚSICA «{est}{" con la banda" if banda_ else ""}» hasta {b:.2f}' + (f': {n}' if n else ''), g))
def tenso(a, b, L, g, n, crece=1.5):      # cuerdas que crecen (temblor irregular)
    if b - a < .15: return
    d = b - a; x = tt(d); EV.append((round(a, 2), f'MÚSICA cuerdas hasta {b:.2f}: {n}', g))
    for i, c in enumerate(L): pon(MUS[fase(a)], arco(NT(c), d, .10) * (.18 + .82 * (x / d) ** crece) * (.8 + .2 * np.sin(2 * pi * np.cumsum(2.2 + 2.5 * np.sin(4.3 * x + i)) / SR)), a, g, -.5 + i / max(1, len(L) - 1))
def acorde(w, L, d, g, n=None, met=1): [pon(MUS[fase(w)], trompeta(NT(c), d) if met else guit(NT(c), d), w + .004 * i, g, -.4 + .8 * i / max(1, len(L) - 1)) for i, c in enumerate(L)]; n and EV.append((round(w, 2), 'MÚSICA ' + n, g))
BO = SAL6 + .51; B1 = BO / 36; B2 = .67      # B1: 9 compases justos hasta que cae la banda; B2: el pulso con el que se mueven los músicos (PUL_b × 2)
musica(0, MET, 'fiesta', 1., ori=0, B=B1, n='arranca con la imagen: acordeón y guitarra'); musica(MET + .02, PUM - .02, 'sigilo', .8, B=B1, n='¿y si es verdad?'); musica(PUM + .01, ini(5) - .05, 'fiesta', 1.12, ori=0, B=B1, n='¡funciona!: la cola y los días')
musica(ini(5) - .05, T_AB, 'pompa', .95, ori=ini(5) - .05, B=.50, n='el rico, muy digno, con fagot'); musica(T_AB, BO - .03, 'fiesta', .95, ori=0, B=B1, n='al jardín', lead=0)
musica(BO, ini(7) - .15, 'fiesta', 1.18, ori=BO, B=B2, banda_=1, n='la banda, al compás con el que se mueven los músicos'); musica(ini(7) - .15, ini(8) - .08, 'fiesta', .62, ori=BO, B=B2, n='la banda, de fondo, para que se oiga la pregunta', lead=0, perc=.8); musica(ini(8) - .08, POP - .03, 'pompa', 1., B=.50, n='el rico desfila')
musica(POP, CAM - .20, 'fiesta', 1.12, ori=POP, bar0=4, B=.625, banda_=1, n='¡langosta para todos!'); acorde(POP, (3, 7, 10, 15), .26, .55, '¡tachán!'); musica(TAP + .02, FF := M.FU_b[0][0], 'fiesta', 1.05, ori=TAP + .02, B=.62, banda_=1, bar0=1, n='salta el tapón y vuelve la fiesta')
musica(FF, T_BC, 'fiesta', 1.22, ori=FF, bar0=4, B=.625, banda_=1, n='fuegos: la banda a tope'); musica(T_BC, PLE - .02, 'sigilo', .9, B=.55, n='teclea sin mirar')
def traca_mus(a, b):      # sol séptima que sube y no resuelve: la corta el silencio
    q = a; k = 0
    while q < b - .05:
        for j, c in enumerate(ACO['G7'][1:]): pon(MUS[0], guit(NT(c + (12 if k > 7 else 0)), .5), q + .008 * j, .55 + .05 * k, .25)
        pon(MUS[0], tambor(80 + 5 * k, .08), q, 1.1); nt = (2, 5, 8, 10, 14, 17, 20, 22, 26)[min(8, k)]; pon(MUS[0], trompeta(NT(nt), .22), q, .95, -.2); pon(MUS[0], trompeta(NT(nt - 3 if nt - 3 > -5 else nt), .2), q, .5, .2); q += max(.17, .46 - .028 * k) * R(.94, 1.06); k += 1
    EV.append((round(a, 2), f'MÚSICA la traca: la banda sube y se corta en «cero» ({b:.2f})', 1.))
traca_mus(PLE, APA); tenso(PLE, APA, (-14, -2, 5, 8), .75, 'subida de la traca', .8)
tenso(SIL + .02, ENC - .03, (-14, -7, -2, 2, 8), .30, 'casi nada: una cuerda muy floja que crece hasta el golpe', 2.2)
acorde(ENC, (-9, 3, 7, 10, 15, 19), .85, 1.05, 'LA VUELTA: la banda entera en do'); musica(ENC + .02, VUE, 'fiesta', 1.40, ori=ENC, B=.58, banda_=1, n='«¡Paga el tonto!»'); tenso(VUE, C1, (-12, -9, -3), .55, 'se le hiela la sangre', .5)
for c, q, d in ((-2, SUA + .06, .13), (-3, SUA + .19, .30)): pon(MUS[1], fagot(NT(c - 12), d), q, 1.5, .1)
musica(C1, COB + .02, 'calma', .85, B=.46, n='meses antes: acordeón y guitarra, con nostalgia'); musica(COB + .22, ini(16) - .04, 'sigilo', .7, B=.5, n='sin cobrar'); musica(ini(16) - .04, C2 - .02, 'sigilo', .95, B=.52, n='la nevera')
musica(C2, LAN17 + .02, 'fiesta', 1.18, ori=C2, B=.60, banda_=1, n='toda la calle invitada'); tenso(LAN17 + .05, CAE - .02, (3, 7, 10, 14), .55, 'vuela', .6); musica(CAE + .24, POL - .02, 'pompa', .8, B=.46, n='el rico se recompone y va a pagar')
for c, q, d in ((3, POL + .12, .16), (2, POL + .30, .16), (0, POL + .48, .40)): pon(MUS[3], fagot(NT(c - 12), d), q, 1.6, .1)
EV.append((round(POL, 2), 'MÚSICA tres notas tristes de fagot: vacía', 1.)); a = tw(18, 'y') - .04; nb = math.ceil((TOT - a) / (4 * B1)); musica(a, TOT, 'fiesta', 1.02, ori=TOT - nb * 4 * B1, bar0=(8 - nb) % 8, B=B1, n='otro bote: a compás con el fotograma 0')
# ================= ECO DE LA CALLE Y CORTES DE FASE =================
def moja(bus, ir): return np.stack([fftconvolve(bus[:, c], ir[:, c])[:NB] for c in (0, 1)], 1)
def eco(d, lo, hi, pre):
    n = int(d * SR); o = np.zeros((n, 2))
    for c in (0, 1): y = banda(rng.standard_normal(n), lo, hi) * np.exp(-tt(d)[:n] * 6.2 / d); y[:int(pre * SR)] = 0; o[:, c] = y / math.sqrt((y ** 2).sum())
    return o
I1, I2 = eco(1.2, 180, 4200, .026), eco(.5, 250, 4500, .010)
FXs, MU = np.zeros((NB, 2)), np.zeros((NB, 2))
for f in range(4):
    e, n = int(PH[f] * SR), int(FUN[f] * SR); y, m = FX[f] + moja(VALLE[f], I1) * 1.4, MUS[f] + moja(MUS[f], I2) * .16
    for z in (y, m): z[e - n:e] *= np.linspace(1, 0, n)[:, None]; z[e:] = 0
    FXs += y; MU += m
FX, MUS = FXs, MU; del FXs, MU, VALLE
# ================= MEZCLA =================
def calla(X_, a, b, f=.012, k=0.): i, j, n = int(a * SR), int(b * SR), int(f * SR); X_[i:j] *= k; X_[i - n:i] *= np.linspace(1, k, n)[:, None]
MUS *= .046; r_ = math.sqrt((MUS ** 2).mean()); MUS += BRILLO * np.stack([banda(MUS[:, c], 650, 3800, 1) for c in (0, 1)], 1); MUS *= .95 * r_ / math.sqrt((MUS ** 2).mean())
act = np.abs(FX).max(1); e = uniform_filter1d(maximum_filter1d(act, int(.03 * SR)), int(.04 * SR)); MUS *= (1 - .45 * np.clip((e - .10) / .45, 0, 1))[:, None]      # la música se aparta de los golpes
def vuelta(X_): o = X_[:N].copy(); c = X_[N:]; o[:len(c)] += c * np.linspace(1, 0, len(c))[:, None] ** 2; return o      # lo que sigue sonando al acabar entra por el principio: el bucle no se corta
FX, MUS, AMB = vuelta(FX), vuelta(MUS), AMB[:N]; voz = None
if not os.environ.get('SINVOZ'):
    voz = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(H, '../audio/voz110_original.mp3'), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float); assert len(voz) <= N, 'la voz no cabe en el vídeo'
    voz = np.pad(voz, (0, N - len(voz))); h = SR // 100; m = N // h; en_ = np.sqrt((voz[:m * h].reshape(m, h) ** 2).mean(1)); on = (en_ > en_.max() * .03).astype(float); on = maximum_filter1d(on, 21); hab = np.zeros(m); z = 0
    for k in range(m): z += (on[min(m - 1, k + 8)] - z) * (.24 if on[min(m - 1, k + 8)] > z else .08); hab[k] = z      # baja 80 ms antes de que hable y vuelve despacio
    HA = np.interp(np.arange(N), np.arange(m) * h, hab); rv = math.sqrt((voz[np.abs(voz) > .01] ** 2).mean()); voz = np.tanh(voz / rv * .20); HF = HA.copy()
    for q, d_, k_ in FUERTE: i, j, n_ = int(q * SR), int((q + d_) * SR), int(.02 * SR); r_ = np.ones(N); r_[max(0, i):j] = k_; HF *= uniform_filter1d(r_, n_)      # lo que tiene que oírse sí o sí se agacha menos
    MUS -= (.35 * HA)[:, None] * np.stack([banda(MUS[:, c], 1000, 3300, 1) for c in (0, 1)], 1)
    MUS *= (1 - .55 * HA)[:, None]; FX *= (1 - .66 * HF)[:, None]; AMB *= (1 - .3 * HA)[:, None]
def tono(x): x = sosfilt(butter(2, 28, 'high', fs=SR, output='sos'), x, axis=0); return x - .38 * sosfilt(butter(1, 95, 'low', fs=SR, output='sos'), x, axis=0) + .55 * sosfilt(butter(1, 2200, 'high', fs=SR, output='sos'), x, axis=0)      # pensado para el altavoz del móvil: menos bombo y más chasquido (comparado con el 82)
FX, MUS, AMB = tono(FX * (.62 if voz is None else .92)), tono(MUS * (1 if voz is None else 1.2)), tono(AMB * (2 if voz is None else 4.2)); G_ = np.ones(N); i, j, n = int(APA * SR), int(SIL * SR), int(.010 * SR); G_[i:j] = 0; G_[i - n:i] = np.linspace(1, 0, n); AMB[j:j + 24000] *= np.linspace(0, 1, 24000)[:, None]      # el silencio, a cero de verdad
for z in (FX, MUS, AMB): z *= G_[:, None]
FON = FX + MUS + AMB; VOZ = tono(np.repeat(voz[:, None], 2, 1)) if voz is not None else 0; MZ = FON + VOZ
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
