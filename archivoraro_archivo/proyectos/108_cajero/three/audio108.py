#!/usr/bin/env python3
"""audio108.py — sonido del 108 «El mismo cajero». python3 audio108.py SALIDA.wav [lista]
Tiempos: la tabla S de aquí abajo (mitad A = SUCESOS108_A.md, mitad B = SUCESOS108_B.md). Si la animación se mueve, se cambia la tabla; al arrancar se compara con los tiempos de escenas108_*.py y avisa (por stderr) si algo no cuadra.
Voz: si existen ../audio/voz108.wav y voz108.json, entra la voz del usuario; la música y los efectos bajan cuando habla. SINVOZ=1 la deja fuera; VOZ_WAV=otro.wav solo para pruebas de mezcla.
Sale SALIDA.wav (48 kHz, ya con su volumen final: al montar NO se le pasa loudnorm, que aplastaría los golpes) y SALIDA.json (lista de sonidos). PISTAS=1 guarda además las pistas sueltas para medir.
Sin soplidos en los movimientos de cámara (queja del 82) y sin golpecitos regulares (queja del 85): lo que en la animación late a compás (localizador, contador, pasos) aquí va suelto y desigual."""
import json, math, os, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
from scipy.ndimage import maximum_filter1d, minimum_filter1d, uniform_filter1d
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import video108 as V
# ================= TABLA DE TIEMPOS (segundos del vídeo) =================
S = dict(
    # --- mitad A ---
    clonc=3.77, billete=6.20, risa=6.85, pasa=8.40, sellevan=8.95, hueco=9.45, rugido=10.30, atras=10.50, vuelve=11.08, abre1=11.95, fajos=12.30, portazo=13.98, pelo=14.40, patada=15.24, bocado1=16.34, abre2=17.42, cierra2=18.46,
    palmas=(18.65, 18.93, 19.25), bocado2=19.50, hombros=(20.00, 20.60), cadena=21.06, vuelta=21.72, candado=22.32, tiron=22.36, camion=22.90, tensa=23.82, crac=24.05, cae0=25.41, encaja=25.83, chispas=(26.24, 26.36), luz=26.44,
    tiza18=26.03, abre3=27.62, dentro=28.20, cierra3=28.48, corre=28.50, garaje=29.70, persiana=30.36, sube=30.98, vacio=31.30, pasa2=31.25, llega=32.50, tiza19=33.09, lazo=33.35, ding=33.98, hombros9=34.10,
    # --- mitad B ---
    ladr0=34.65, ladr1=36.30, polvo=(34.78, 35.11, 35.44, 35.77, 36.10), palmada=36.30, losa=36.33, lona=36.68, lona1=37.16, movil=37.17, toc=(38.33, 38.60, 38.87), pasos_je=(36.87, 37.27, 37.43, 37.60, 37.77, 37.97, 38.17),
    baile=(39.23, 39.59, 39.95, 40.31, 40.67, 41.03, 41.39), tacon=(40.07, 40.23, 40.40, 40.53, 40.67, 40.80, 40.93, 41.10, 41.33), giro=40.29, para=41.47,
    silba=40.60, bano=(41.75, 42.55, 43.21, 43.77, 44.24, 44.62, 44.94, 45.50), silba8=45.06, huye=(42.23, 42.53, 42.80, 43.03, 43.23, 43.47, 43.70, 43.87, 44.07, 44.23, 44.40, 44.60, 44.77, 45.10), rebota=(42.13, 42.90, 43.51, 44.02, 44.44, 44.78, 45.21, 45.79), corta=46.08, puerta=46.45, puerta2=46.71, abierta=47.07, papel=47.17, saluda=47.57, cierra=48.05, plas=48.37,
    puestos=48.11, tarjeta=49.79, gente=50.20, giran=52.10, rojo=53.60, precio=53.85, mete=54.53, diez=54.63, teclea=55.12, conta=55.10, hitos=(55.50, 56.00, 56.27, 56.57, 56.87, 57.13), ola=56.28, tresmil=57.43,
    vacia=57.96, motor=58.20, freno=58.40, parado=58.84, baja=58.96, llave=59.32, rodea=(59.53, 59.70, 59.87, 60.20, 60.37, 60.57, 60.80), mano=61.20, palmas2=(61.57, 61.90), corte2=62.57, abanico=63.42, cabeza=64.85, entra=(62.73, 62.97, 63.27, 63.50), vigi=(65.37, 65.80), saludo=65.83, saludo2=66.50, globo=67.55, abanico2=68.18, seva=69.95)
for k_, n_ in dict(clonc='T_CLK_a', sellevan='T_P1_a', vuelve='T_P2_a', crac='T_TIR_a', encaja='T_CAE_a', luz='T_LUZ_a', dentro='T_MET_a', persiana='T_PER_a', sube='T_SUB_a', losa='T_PAR_b', baile='BT_b', bano='G_b', puerta='T_PUE_b', parado='T_PARA_b', vacia='T_QB_b', corte2='T_C2').items():
    if hasattr(V, n_) and np.abs(np.subtract(S[k_], getattr(V, n_))).max() > .04: print(f'AVISO: «{k_}» suena en {S[k_]} y la animación lo tiene en {getattr(V, n_)}', file=sys.stderr)
OUT = sys.argv[1]; SR = 48000; TOT = V.TOT; COLA = 3.0; N = int(round(TOT * SR)); NB = N + int(COLA * SR); pi = math.pi
rng = np.random.default_rng(108); R = rng.uniform; Q = lambda t: math.ceil(t * 30 - 1e-6) / 30      # Q = primer fotograma en el que se ve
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
def ponv(x, w, g, pan, rv=0, n=None):      # sonido largo que se mueve de lado: pan = lista de posiciones a lo largo de su duración
    x = nor(x) * g; i = int(round(w * SR)); x = x[:NB - i]; p = np.clip(np.interp(np.arange(len(x)), np.linspace(0, len(x), len(pan)), pan), -.9, .9)
    y = np.stack([x * np.sqrt((1 - p) / 2), x * np.sqrt((1 + p) / 2)], 1) * 1.414; FX[i:i + len(x)] += y
    if rv: (SALA if dentro(w) else VALLE)[i:i + len(x)] += y * rv
    if n: EV.append((round(w, 3), n, round(float(g), 2)))
def dentro(t): return S['garaje'] - .05 < t < S['sube'] + .25      # solo el garaje es sala; lo demás es calle
# ================= golpes (cada uno sale distinto: tono y dureza al azar) =================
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
def clava(f=128): return cap(bar(R(135, 160), 36, .60, .17) * 1.3, mod(f * R(.95, 1.05), MADERA, .5, .13), rui(.07, 1200, 7500, .0005, .016) * .8, rui(.42, 160, R(1500, 2300), .003, .13) * .6, tarde(mod(R(560, 680), HIERRO, .4, .09) * .12, .03))      # hincado a dos manos: tierra, palo y la anilla
# ----- propios del 106 -----
def papel(n=5, d=.3, lo=1400, hi=9000):      # hojas: aleteos sueltos, nunca a compás
    x = np.zeros(len(tt(d + .12)))
    for _ in range(n): y = rui(R(.03, .09), lo * R(.7, 1.4), hi, R(.004, .02), R(.01, .03)) * R(.3, 1); i = int(R(0, d) * SR); x[i:i + len(y)] += y
    return nor(x)
def rasga(d=.30): x = tt(d); y = banda(rng.standard_normal(len(x)), 1200, 9500); g = np.abs(banda(rng.standard_normal(len(x)), 25, 140)); return nor(y * (.35 + g / g.max()) * np.interp(x / d, [0, .06, .75, .9, 1], [0, .7, 1, 1.3, 0]))      # ¡ras!, el papel se arranca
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
# ----- propios del 108 -----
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
def pisa(Q_, g, p0=0, p1=0, sue='bota', n=None, rv=.10):      # pisadas de la lista de la animación, cada una con su fuerza
    global npas
    for k, q in enumerate(Q_): A(paso(sue), q, g * R(.6, 1.15), p0 + (p1 - p0) * k / max(1, len(Q_) - 1), rv, n=n if k == 0 else None); npas += 1
def ruedas(d, am, peso=1.):      # carretilla: goma que rueda sobre baldosas (continuo) y juntas y tornillos sueltos
    x = tt(d); y = nor(banda(rng.standard_normal(len(x)), 90, 420)) * peso + nor(banda(rng.standard_normal(len(x)), 500, 2600)) * .30; j = azar_(d, .26, lambda: cap(bar(R(150, 210), 80, .07, .02), rui(.03, 800, 4000, .0006, .007) * .5, mod(R(900, 1500), HIERRO, .10, .018) * .18), 0, R(0, .2))[:len(x)]
    return nor((nor(y) * .75 + j * .6) * np.interp(x, np.linspace(0, d, len(am)), am))
def caj(f=165, d=.45, c=.09): return cap(nor(sum(mod(f * r * R(.96, 1.04), HIERRO, d, c * q, .7) for r, q in ((1, 1), (1.42, .8), (2.1, .6)))) * .8, bar(130, 55, .22, .07), rui(.05, 700, 6000, .0004, .012) * .6)      # caja de chapa que se posa: hueca, sin campana
def ppuerta(d=.30): return cap(chirrido(d, R(420, 520), R(560, 680)) * .5, clic(900) * .4)
def cierra(): return cap(caj(210, .30, .05), tarde(clic(760) * .6, .03))
def tecla(f=1): return cap(np.sin(2 * pi * 1320 * f * tt(.07)) * env(.07, .003, .03) * .6, clic(1500) * .3)
def tiza(d=.09): x = tt(d); return cap(nor(banda(rng.standard_normal(len(x)), 1500, 7000) * (.5 + .5 * np.abs(nor(banda(rng.standard_normal(len(x)), 40, 200)))) * np.sin(pi * x / d) ** .5), rui(.02, 1200, 5000, .0004, .005) * .5)
def bocado(): return cap(crac(4, .07, 700) * .5, rui(.12, 500, 3500, .004, .03) * .7)
def mastica(d): return azar_(d, .17, lambda: rui(.07, 300, 2200, .015, .02))
def cadena(d, sube=0.): return azar_(d, .032, lambda: mod(R(1300, 3400), HIERRO, .09, .014), sube)
def tirante(): return cap(cadena(.10), mod(240, HIERRO, .5, .10), bar(200, 70, .14, .05), rui(.04, 1500, 8000, .0004, .008) * .6)      # la cadena se pone tiesa
def piedra(f=620): return cap(mod(f * R(.7, 1.5), (1, 1.47, 2.2, 3.1), .10, .013), rui(.03, 900, 6500, .0003, .006) * .6, bar(230, 110, .05, .014) * .5)
def adoquines(n, d): return cacho([(R(0, 1) ** 1.3 * d, piedra(), R(.25, 1)) for _ in range(n)], d + .2)
def baja_silbando(d, f0=2100, f1=620): x = tt(d); f = curva([f0, f0 * .93, (f0 + f1) / 2, f1], d) * (1 + .006 * np.sin(2 * pi * 6.5 * x)); p = 2 * pi * np.cumsum(f) / SR; return nor(np.sin(p) + .18 * np.sin(2 * p) + .10 * nor(banda(rng.standard_normal(len(x)), 800, 4000))) * np.clip(x / .05, 0, 1) * (.25 + .75 * (x / d) ** 1.5) * np.clip((d - x) / .015, 0, 1)
def bip(f=1850, d=.06): x = tt(d); return (np.sin(2 * pi * f * x) + .25 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .004) * np.clip((d - x) / .02, 0, 1)
def chispa(): return cap(rui(.05, 2500, 13000, .0003, .010), tarde(rui(.03, 3000, 12000, .0003, .006), .025) * .6)
def lamas(d): n = len(tt(d)); return nor(nor(nor(banda(rng.standard_normal(n), 250, 3200)) * np.sin(pi * np.clip(tt(d) / d, 0, 1)) ** .4) * .5 + azar_(d, .018, lambda: mod(R(380, 1100), HIERRO, .06, .010))[:n] * .9)      # persiana metálica
def ladrillo(u): return cap(mod(R(480, 640) * (1 + .45 * u), (1, 1.6, 2.5), .07, .011), rui(.04, 700, 4500, .0005, .009) * .7, bar(210, 95, .05, .016) * .7)
def bano(k):      # baño portátil: golpe hondo, cajón de plástico hueco y puerta que traquetea. Cada uno, un poco más gordo; el 8.º lleva además la chapa del cajero y el suelo entero
    f = 150 - 5 * k; y = cap(bum(.9 + .05 * k, 118 - 3 * k, 36, .20 + .015 * k), nor(sum(mod(f * r * R(.95, 1.05), (1, 1.34, 1.9, 2.7, 3.6), .5, .085 * q, .75) for r, q in ((1, 1), (1.7, .8), (2.9, .55)))) * .95, rui(.16, 260, 2600, .0008, .040) * .75, tarde(cap(mod(R(390, 470), MADERA, .12, .022), rui(.03, 1200, 6000, .0004, .006) * .6), .055) * .45)
    return y if k < 7 else cap(bum(2.2, 112, 27, .60) * 1.25, y * .9, chapa(118, 1.2, .24) * .75, tarde(crac(9, .20, 330), .02) * .45, tarde(adoquines(16, .7), .06) * .5)
def gozne(d, f0, f1):      # puerta que chirría: engancha y suelta, a tirones desiguales
    x = tt(d); f = curva([f0, f0 * 1.12, (f0 + f1) / 2, f1 * 1.08, f1], d) * (1 + .020 * nor(banda(rng.standard_normal(len(x)), 15, 70))); p = 2 * pi * np.cumsum(f) / SR; g = np.clip(.35 + 1.3 * np.abs(nor(banda(rng.standard_normal(len(x)), 9, 38))), 0, 1); return nor(sum(np.sin(h * p + h) / h ** .75 for h in range(1, 8)) * g * np.sin(pi * np.clip(x / d, 0, 1)) ** .35)
def gentio(d, am, alto=1.):      # murmullo de mucha gente: ruido con formantes que va y viene, sin palabras
    x = tt(d); n = len(x); y = np.zeros(n)
    for f0, f1, g in ((190, 420, 1.), (420, 820, .9), (800, 1500, .55), (1500, 2900, .28)):
        for _ in range(3): xs = np.arange(0, d + .3, .13); y += nor(banda(rng.standard_normal(n), f0 * alto, f1 * alto)) * np.interp(x, xs, R(0, 1, len(xs)) ** 1.6) * g
    return nor(y * np.interp(x, np.linspace(0, d, len(am)), am))
def estadio(d, am): x = tt(d); n = len(x); return nor((nor(banda(rng.standard_normal(n), 260, 1100)) + .55 * nor(banda(rng.standard_normal(n), 900, 2600))) * np.interp(x, np.linspace(0, d, len(am)), am))
def moneda(f=2300): return cap(mod(f * R(.85, 1.2), (1, 1.52, 2.41, 3.3), .28, .05, .7), clic(2400) * .3)
def clin(f=1568, c=.30): return cap(campana(f, 1.0, c), tarde(campana(f * 1.335, 1.1, c * 1.2), .055), cap(clic(1100), rui(.05, 900, 5000, .0006, .012)) * .35)
def globo(d): x = tt(d); f = curva([520, 470, 500, 330, 190], d) * (1 + .05 * nor(banda(rng.standard_normal(len(x)), 12, 45))); p = 2 * pi * np.cumsum(f) / SR; return nor(nor(sum(np.sin(h * p) / h ** .7 for h in range(1, 9)) * (.6 + .4 * np.abs(nor(banda(rng.standard_normal(len(x)), 15, 60))))) + .5 * nor(banda(rng.standard_normal(len(x)), 1500, 6000))) * np.clip(x / .04, 0, 1) * (1 - x / d) ** .6
def camion(a, b, f, am, g, pan, n): ponv(motor(b - a, f, am), a, g, pan, .10, n)
# ================= A1 · EL PASEO CON LA CARRETILLA (0 a 5 s) =================
ponv(ruedas(2.85, [.9, 1, .9, 1, .85, .35, 0]), 0, .20, [-.05, .05], .08, 'ruedas de la carretilla sobre las baldosas'); andar(.05, 2.75, .34, .105, -.15, 0, 'suave', 'pasos tranquilos de ella'); A(cap(lamento(.30, 210, 260) * .5, crac(3, .15, 600) * .25), 2.79, .10, 0, .12, n='el cajero se endereza: cruje la chapa')
w = Q(S['clonc']); A(cap(caj(150, .6, .12), adoquines(3, .12) * .25), w, .56, 0, .22, n='CLONC: el cajero en su marca'); fuerte(w, .11, .5); A(rui(.5, 500, 3800, .06, .16), w + .03, .05, 0, .2, n='polvo'); A(cap(rasga(.40) * .3, mod(420, HIERRO, .3, .05) * .5), w + .10, .11, .1, .12, n='la pala sale de debajo')
ponv(ruedas(.80, [.4, 1, .9, .5, 0], .5), 4.28, .10, [.1, .55], .08, 'se va con la carretilla vacía'); andar(4.30, 5.0, .33, .06, .15, .5, 'suave')
# ================= A2 · LA PUERTA DEL ESTADIO (4,4 a 9,9 s) =================
ponv(gentio(3.9, [0, .7, 1, .8, .7, .6, .35]), 4.45, .085, [-.1, .15], .15, 'murmullo de los que entran'); andar(4.55, 6.3, .23, .05, -.4, .3, 'suave', 'pasos de los hinchas')
a = S['billete']; A(tecla(), a, .10, .05, .1, n='tecla del cajero'); A(tecla(1.12), a + .17, .08, .05, .1); A(cap(rui(.22, 900, 4200, .05, .06), papel(3, .15) * .6), a + .28, .13, .05, .1, n='sale el billete'); risa(S['risa'], S['risa'] + .62, 215, .10, .1, A_, .17, 'se ríe con el billete en alto (clarinete)')
a = S['pasa']; camion(a - .35, a + 1.60, [38, 46, 52, 47, 40], [.05, .35, 1, .75, .25, 0], .34, [-.7, -.35, 0, .5, .8], 'el camión pasa rozando'); w = Q(S['sellevan']); A(cap(fiu(.16, 320, 900), tarde(caj(230, .25, .04) * .5, .10)), w - .02, .20, .1, .12, n='¡fup!, se lleva el cajero'); fuerte(w - .02, .16, .7)
for q in (.10, .27, .38): A(tela(.10, 500, 3500), S['hueco'] + q, .045, R(-.2, .2), .1, n='buscan el cajero con la mano' if q == .10 else None)
# ================= A3 · DE NOCHE Y VUELVE (9,9 a 15,8 s) =================
ponv(estadio(2.1, [0, .35, 1, .7, .4, .15, 0]), S['rugido'] - .62, .17, [-.3, .2], .30, 'rugido del estadio')
for k in range(17): u = k / 16; A(tiza(R(.05, .08)), 9.95 + 1.98 * u ** .82 + (R(-.018, .018) if k else 0), .085 * R(.7, 1.15), -.3 + .5 * u, .12, n='diecisiete palotes de tiza, cada vez más seguidos' if k == 0 else None)
camion(S['atras'] - .1, S['atras'] + 1.5, [34, 38, 36, 30], [0, .9, 1, .5, 0], .20, [.6, .1, -.4], 'el camión vuelve marcha atrás')
for q, g in ((.06, .055), (.47, .06), (.84, .045)): A(bip(1180, .17), S['atras'] + q, g, .5 - q, .2, n='pitido de marcha atrás (tres)' if q == .06 else None)
A(cap(caj(135, .4, .07), rui(.05, 200, 900, .001, .02)), S['vuelve'], .26, 0, .2, n='clonc apagado: ya está en su pared'); A(ppuerta(.32), S['abre1'], .16, .05, .15, n='el jefe abre el cajero: chirría'); A(cap(boca(curva([300, 420, 390], .22), A_, .22), papel(3, .15) * .5), S['fajos'], .11, .1, .12, n='susto al ver los fajos')
ponv(ruedas(2.7, [.6, .8, .5, .35, .15, 0], .5), 11.8, .035, [-.2, -.5], .15, 'ella se aleja con la carretilla, muy lejos'); w = Q(S['portazo']); A(cierra(), w, .46, .05, .2, n='portazo del cajero'); fuerte(w, .09, .6)
a = S['pelo']; A(tela(.18), a, .08, 0, .1, n='se tira de los pelos'); [A(boca(curva([f, f * 1.05, f * .8], d_), U_, d_, .02, .15), a + q, .10, 0, .12, n='puchero del jefe (fagot con sordina)' if q < .2 else None) for q, f, d_ in ((.10, 340, .20), (.37, 300, .26))]
w = Q(S['patada']); A(cap(paso(), bar(120, 55, .14, .05)), w, .32, 0, .15, n='patada al suelo'); fuerte(w, .08, .7); andar(14.92, 15.85, .27, .08, .6, .25, 'bota', 'pasos del vigilante')
# ================= A4 · «NO FALTA DINERO» (16,3 a 20,8 s) =================
A(bocado(), S['bocado1'], .16, .2, .08, n='mordisco al bocadillo'); A(mastica(.62), S['bocado1'] + .20, .045, .2, .06, n='mastica'); A(ppuerta(.30), S['abre2'], .13, .1, .15, n='el vigilante abre el cajero'); w = Q(S['cierra2']); A(cierra(), w, .32, .1, .2, n='lo cierra')
for q, g, f in zip(S['palmas'], (.24, .19, .27), (232, 247, 221)): A(cap(caj(f, .28, .05), rui(.04, 500, 3500, .0005, .010) * .7), Q(q), g, .1, .18, n='palmadas en el techo de chapa' if q == S['palmas'][0] else None)
A(bocado(), S['bocado2'], .13, .2, .08, n='segundo mordisco'); [A(tela(.20, 220, 2400), q - .04, .07, .15, .1, n='se encoge de hombros' if g else None) for q, g in zip(S['hombros'], (1, 0))]
# ================= A5 · LA FAROLA Y EL CAMIÓN (20,5 a 25,3 s) =================
andar(20.52, 21.62, .19, .085, -.1, .3, 'fino', 'el jefe corre hacia la farola'); ponv(cadena(.62, .3), S['cadena'], .15, [0, .3], .15, 'arrastra la cadena'); A(cap(cadena(.26), mod(310, HIERRO, .3, .06) * .4), S['vuelta'], .22, .3, .2, n='la cadena da la vuelta a la farola')
w = Q(S['candado']); A(cap(clic(1300), hierro(560, .25, .05) * .8, tarde(clic(820), .035) * .7), w, .42, .25, .2, n='CLIC del candado'); fuerte(w, .08, .5); A(cap(cadena(.24), mod(260, HIERRO, .3, .06) * .5), S['tiron'] + .03, .17, .25, .18, n='tirón de prueba'); [A(rui(.05, 700, 4200, .001, .012), 22.67 + q, .07, .2, .1, n='se sacude las manos' if q == 0 else None) for q in (0, .11)]
a = S['camion']; camion(a - .25, S['tensa'], [30, 40, 52, 60], [.05, .4, .8, 1], .30, [-.6, -.2, .25], 'llega el camión, motor a tope'); w = Q(S['tensa']); A(cap(tirante(), chapa(110, .7, .14) * .6), w, .52, .2, .2, n='la cadena se tensa: el camión se clava'); fuerte(w, .10, .5)
A(motor(.55, [60, 44, 58, 40], [1, .7, 1, .5]), w + .02, .20, .3, .1, n='motor ahogado'); A(chirrido(.36, 720, 980), w + .03, .13, .3, .15, n='ruedas que patinan')
w = Q(S['crac']); A(cap(crac(10, .15, 300), bum(.9, 105, 38, .22) * .9, tarde(lamento(.35, 190, 130), .02) * .5, tarde(adoquines(12, .45), .04) * .6), w, .74, .25, .22, n='CRAC: la farola sale de cuajo'); fuerte(w, .16, .35)
for q, g, f in ((.13, .34, 190), (.27, .28, 240), (.41, .22, 170), (.66, .15, 215)): A(cap(caj(f, .3, .06), cadena(.14) * .5), w + q, g, .3 + q * .7, .2, n='el cajero va dando golpes por el asfalto' if q == .13 else None)
y = cadena(1.0); ponv(y * np.linspace(1, .1, len(y)), w + .15, .15, [.3, .8], .15, 'arrastra las cadenas'); camion(w + .42, w + 1.75, [50, 56, 50, 44], [.8, 1, .5, .2, 0], .24, [.4, .7, .85], 'el camión se aleja con las dos cosas')
# ================= A6 · LA FAROLA VUELVE (25,4 a 27,2 s) =================
a = S['cae0']; w = Q(S['encaja']); A(baja_silbando(w - a - .01, 1900, 700), a, .11, .1, .12, n='silbido: la farola cae del cielo'); A(cap(bum(1.0, 100, 36, .25), hierro(170, .8, .14) * .6, tarde(adoquines(9, .4), .05) * .5), w, .66, .1, .22, n='PUM: la farola encaja en su hoyo'); fuerte(w, .13, .4); A(rui(.7, 450, 3600, .06, .22), w + .04, .05, .1, .2, n='polvo')
[A(chispa(), q, g, .1, .12, n='chispazos de la bombilla' if g > .11 else None) for q, g in zip(S['chispas'], (.12, .10))]; w = Q(S['luz']); A(cap(campana(2093, 1.5, .42), campana(3136, 1.2, .3) * .5, clic(1600) * .4), w, .22, .1, .3, n='«tin»: se enciende, el doble de brillante'); fuerte(w, .10, .6)
A(tiza(.17), S['tiza18'], .10, -.3, .12, n='tiza: palote 18')
# ================= A7 · EL LOCALIZADOR Y EL GARAJE (27,4 a 32,7 s) =================
for q, g in ((27.43, .060), (27.84, .065), (28.08, .050), (28.46, .035), (29.05, .020)): A(bip(1950), q, g, -.05, .12, n='pitido del localizador (sueltos, no a compás)' if q < 27.5 else None)
A(ppuerta(.24), S['abre3'], .13, .05, .15, n='abre el cajero'); w = Q(S['dentro']); A(cap(clic(1100), caj(260, .2, .03) * .5), w, .22, .05, .15, n='lo deja dentro'); w = Q(S['cierra3']); A(cierra(), w, .32, .05, .2, n='cierra la puerta')
camion(S['corre'] - .1, S['garaje'] + .1, [36, 44, 50, 48], [.2, .8, 1, .9, .3], .20, [.1, .5, .2], 'el camión, calle abajo'); andar(S['corre'], 29.35, .18, .075, .1, .35, 'fino', 'el jefe corre detrás')
for q in (.03, .15, .23, .40, .49): A(cap(mod(R(2100, 2900), (1, 1.6, 2.7), .05, .009), clic(2600) * .3), S['garaje'] + q, .085 * R(.7, 1.1), R(-.15, .15), .35, n='agujas de punto' if q == .03 else None)
A(bip(1950, .05), S['garaje'] + .33, .028, .2, .35, n='pitido flojo del localizador'); w = Q(S['persiana']); A(cap(lamas(.16), tarde(cap(chapa(130, .8, .15), lamas(.18) * .5), .10)), w - .10, .48, 0, .35, n='la persiana cae de golpe'); fuerte(w, .14, .5)
andar(30.52, 30.92, .17, .10, .5, .1, 'fino', 'el jefe llega corriendo', .3); a = S['sube']; A(cap(lamas(.27), tarde(hierro(260, .3, .05), .24) * .5), a, .30, 0, .35, n='levanta la persiana'); A(boca(curva([360, 300, 250], .26), O_, .26), S['vacio'] + .02, .09, .1, .3, n='garaje vacío: chasco')
camion(S['pasa2'] - .20, S['pasa2'] + 1.25, [44, 54, 50, 42], [.1, .9, 1, .4, .1, 0], .24, [.8, 0, -.7], 'el camión pasa al revés por delante')
andar(S['llega'] - .1, 32.98, .19, .09, .5, .1, 'fino', 'llega el jefe corriendo'); [A(rui(d_, 600, 3200, d_ * .4, d_ * .3), q, g, .1, .06, n='jadea' if q < 32.9 else None) for q, d_, g in ((32.78, .15, .06), (33.00, .19, .06))]
# ================= A8 · CARGADO (33,1 a 34,6 s) =================
A(tiza(.18), S['tiza19'], .11, -.3, .12, n='tiza: palote 19'); A(boca(curva([290, 430, 410], .22), A_, .22), S['lazo'], .10, .1, .12, n='susto al ver el lazo'); w = Q(S['ding']); A(cap(campana(1760, 1.1, .32), tarde(campana(2637, 1.2, .36), .09)), w, .23, -.05, .2, n='«ding»: batería al 100 %'); fuerte(w, .16, .55); A(tela(.22), S['hombros9'], .06, .1, .1, n='se le caen los hombros')
# ================= B1 · LADRILLOS Y DÍA DE LA FINAL (34,6 a 39 s) =================
q = S['ladr0'] + .02; k = 0; L_ = S['ladr1'] - S['ladr0']
while q < S['ladr1'] - .04: u = (q - S['ladr0']) / L_; A(cap(ladrillo(u), ladrillo(u * 1.2) * R(0, .5)), q, .19 * R(.55, 1.1), R(-.4, .4), .15, n='los ladrillos se apilan, cada vez más agudos' if k == 0 else None); k += 1; q += rng.exponential(.045) + .028
for q in S['polvo']: A(rui(.22, 450, 3400, .02, .07), q, .045, R(-.3, .3), .12, n='polvo' if q == S['polvo'][0] else None)
w = Q(S['losa']); A(cap(bum(.6, 120, 48, .14), piedra(330), piedra(420) * .7, rui(.09, 300, 2400, .0008, .025) * .6), w, .52, 0, .2, n='palmada y losa de remate: golpe seco de piedra'); fuerte(w, .10, .5)
A(cap(tela(.46, 220, 2600), tarde(tela(.14, 400, 4500), .40) * 1.2), S['lona'], .17, 0, .15, n='se desenrolla la lona GRAN FINAL'); pisa(S['pasos_je'], .080, .3, -.1, 'fino', 'pasos del jefe'); A(tela(.10), S['movil'] - .05, .05, -.1, .08, n='saca el móvil')
for q, g in ((37.25, .045), (37.83, .040), (38.71, .036), (39.06, .034)): A(bip(1950, .05), q, g, -.15, .1, n='pitido suave: el punto no se mueve' if q < 37.5 else None)
for q, g in zip(S['toc'], (.20, .16, .24)): A(cap(ladrillo(.1), bar(180, 90, .05, .016) * .5), Q(q), g, .05, .15, n='toc, toc, toc en los ladrillos' if q == S['toc'][0] else None)
# ================= B2 · EL BAILE (39,2 a 41,5 s) =================
for k, q in enumerate(S['baile']): A(cap(paso('fino'), bar(140, 65, .10, .03) * (.9 if k < 2 else .5)), Q(q), (.20 if k < 2 else .13) * R(.85, 1.1), .1 - .06 * k, .14, n='patada de baile' if k == 0 else None)
for q in S['tacon']: A(paso('fino'), q + R(-.006, .006), .12 * R(.7, 1.15), .05 - .3 * (q - 40), .14, n='tacones en la acera' if q == S['tacon'][0] else None); npas += 1
A(tela(.22, 260, 3000), S['giro'] - .03, .10, -.05, .1, n='vuelta entera: vuela el abrigo'); A(boca(curva([330, 300, 460], .24), O_, .24), S['para'] + .02, .10, -.2, .12, n='se para y mira arriba')
# ================= B3 · MOMENTO ESPECIAL: LLUEVEN BAÑOS (40,6 a 46 s) =================
G_ = S["bano"]      # las fuerzas de los golpes (en el bucle) ya cuentan con que la voz agacha unos más que otros
A(baja_silbando(G_[0] - S['silba'] - .01, 2300, 560), S['silba'], .17, -.35, .15, n='silbido que baja: la sombra crece'); fuerte(S['silba'], G_[0] - S['silba'], .75)
for k, q in enumerate(G_):
    w = Q(q); p = -.40 + .075 * k; ul = k == 7
    if k: d_ = q - S['silba8'] - .035 if ul else min(.42, (q - G_[k - 1]) * .85); A(baja_silbando(d_, 2300 - 60 * k, 700 - 30 * k), w - d_ - (.035 if ul else .005), .17 if ul else .085, p, .12, n='silbido corto: falta el octavo' if ul else None)
    A(bano(k), w, (.46, .33, .47, .50, .50, .42, .55, .80)[k], 0 if ul else p, .26 if ul else .18, n=f'¡PUM!, baño {k + 1}' + (' SOBRE EL CAJERO: el más gordo' if ul else '')); fuerte(w - .02, .08 if ul else .12, .12 if ul else .38)
    A(adoquines(14 if ul else 4, .8 if ul else .35), w + .06, .09 if ul else .10, p * -.6, .22, n='saltan adoquines' if k in (0, 7) else None)
    A(cap(mod(170 - 5 * k, (1, 1.34, 1.9, 2.7), .3, .05), bar(120, 60, .10, .03), rui(.06, 300, 2600, .001, .015) * .6), S['rebota'][k], .14 if ul else .15, p, .16, n='rebota y se asienta' if k in (0, 7) else None)
for k in range(5): A(tela(.20, 350, 4200), G_[7] + .16 + .13 * k + R(-.03, .03), .028, R(-.5, .5), .15, n='vuelan cinco bufandas' if k == 0 else None)
A(boing(260, 380, .22, 15), G_[0] + .06, .05, -.2, .1, n='el jefe da un bote'); pisa(S['huye'], .095, -.3, .2, 'fino', 'el jefe corre delante de los baños'); A(boca(curva([420, 520, 480], .30), A_, .30), 45.04, .09, 0, .12, n='el jefe quiere proteger el cajero'); A(rui(.8, 400, 3000, .10, .28), G_[7] + .30, .035, 0, .25, n='se posa el polvo')
# ================= B4 · LA PUERTA (46,4 a 48,4 s) =================
a, b, c = S['puerta'], S['puerta2'], S['abierta']; A(cap(gozne(b - a - .02, 410, 520), tarde(clic(620) * .6, .20)), a, .22, .05, .22, n='la puerta cede y se atasca: chirrido corto'); A(cap(gozne(c - b + .05, 480, 860), tarde(mod(210, (1, 1.5, 2.2), .2, .04) * .5, c - b)), b, .34, .05, .25, n='chirrido largo: se abre'); fuerte(a, c - a, .62)
A(papel(4, .20), S['papel'], .11, .05, .12, n='baja el periódico'); A(cap(tela(.14), papel(2, .08) * .4), S['saluda'], .06, .15, .1, n='saluda con el bocadillo'); A(gozne(.28, 700, 460), S['cierra'], .14, .05, .2, n='tira de la puerta'); w = Q(S['plas']); A(cap(mod(185, (1, 1.34, 1.9, 2.7, 3.6), .35, .06), bar(150, 60, .14, .04), rui(.07, 400, 3500, .0006, .016) * .7, tarde(clic(700), .05) * .5), w, .40, .05, .2, n='portazo de plástico'); fuerte(w, .10, .6)
# ================= B5 · PUESTOS, MULTITUD Y CAJERO ROJO (48,1 a 54,9 s) =================
A(cap(clic(900) * .5, mod(520, MADERA, .15, .03)), S['tarjeta'] - .55, .15, .1, .15, n='letrero «SOLO EFECTIVO»: toque de madera'); A(cap(boca(curva([300, 260], .20), O_, .20), clic(2000) * .2), S['tarjeta'], .08, .1, .1, n='se queda con la tarjeta en la mano')
a = S['gente']; ponv(gentio(S['vacia'] - a + .12, [0, .35, .75, .8, .75, .95, .7, .65, .75, .8, .9, 1, .85, .25]), a, .20, [-.2, .2, 0, .1], .15, 'murmullo de la multitud'); q = 50.3
while q < 51.55: A(paso(('suave', 'bota')[int(R(0, 2))]), q, .055 * R(.5, 1.1), R(-.7, .7), .15, n='pisadas de mucha gente' if q == 50.3 else None); npas += 1; q += rng.exponential(.045) + .012
a = S['giran']; ponv(gentio(.95, [0, .5, 1, .7, 0], 1.18), a, .15, [-.5, .5], .2, 'se giran todos: el murmullo sube'); A(tela(.40, 300, 3200), a + .06, .08, .1, .12, n='ropa de todos al girarse'); w = Q(S['precio']); A(cap(boca(curva([330, 560, 500], .24), A_, .24), bar(170, 80, .07, .02) * .4), w, .13, -.1, .12, n='susto al ver el precio'); A(cap(rui(.09, 900, 4500, .02, .03), tarde(clic(1300), .08)), S['mete'], .17, .1, .1, n='mete la tarjeta'); w = Q(S['diez']); A(clin(1568, .22), w, .26, .1, .18, n='primer «clin»: 10 €')
# ================= B6 · DE 10 A 3.000 (55,1 a 57,9 s) =================
[A(tecla(R(.92, 1.15)), q, .055, .1, .08, n='teclea' if q < 55.7 else None) for q in (55.62, 55.79, 56.11, 56.42, 56.71, 57.06, 57.21)]; a, b = S['conta'], S['tresmil']; d_ = b - a; x = tt(d_); f = 420 * (1900 / 420) ** ((x / d_) ** 1.15); p_ = 2 * pi * np.cumsum(f * (1 + .008 * np.sin(2 * pi * 7.3 * x))) / SR
A((np.sin(p_) + .45 * np.sin(1.5 * p_) + .15 * np.sin(2 * p_)) * (.25 + .75 * x / d_) * np.clip((d_ - x) / .02, 0, 1), a, .085, 0, .12, n='el contador sube: una nota que trepa sin parar'); q = a + .05
while q < b - .03: u = (q - a) / d_; A(moneda(1700 + 1100 * u), q, (.05 + .06 * u) * R(.6, 1.1), R(-.5, .5), .12, n='lluvia de monedas' if q == a + .05 else None); q += rng.exponential(.12 - .075 * u) + .015
for k, q in enumerate(S['hitos']): A(clin(1175 * 2 ** ((0, 2, 4, 5, 7, 9)[k] / 12), .12), Q(q), .085 + .012 * k, -.2 + .08 * k, .12, n='clin en 100, 500, 1.000, 1.500, 2.000 y 2.500' if k == 0 else None)
ponv(gentio(.95, [0, .6, 1, .8, 0], 1.12), S['ola'], .10, [-.5, .5], .15, 'ola de saltos por la cola'); w = Q(b); A(cap(clin(1568, .55), tarde(clin(2093, .6), .06) * .8, cacho([(R(0, .5), moneda(2400), R(.3, 1)) for _ in range(14)], .8) * .5, caj(230, .3, .05) * .5), w, .50, 0, .25, n='¡3.000 €!, campanada de caja'); fuerte(w, .16, .4)
# ================= B7 · LA DUEÑA (58 a 62,5 s) =================
for q, g in ((58.05, .06), (58.75, .035), (60.25, .035), (61.95, .04)): A(papel(5, .45, 1000, 6000), q, g, R(-.6, .6), .15, n='papeles que se lleva el viento' if q < 58.1 else None)
camion(S['motor'] - .25, S['parado'] + .55, [50, 46, 34, 27, 25], [.2, .9, 1, .7, .45, 0], .30, [-.7, -.2, .05], 'llega el camión de siempre'); a = S['freno']; A(cap(chirrido(S['parado'] - a, 1250, 860), rui(S['parado'] - a, 1200, 5000, .1, .2) * .25), a, .20, 0, .18, n='frenazo'); fuerte(a, .45, .6); w = Q(S['parado']); A(cap(aire(.42), tarde(lamento(.30, 150, 120) * .4, .06), bar(90, 45, .2, .07) * .6), w, .20, 0, .15, n='parado: suelta el aire y cabecea')
A(cap(ppuerta(.20), tarde(cierra(), .27)), S['baja'], .24, .35, .15, n='baja: puerta del camión'); pisa(S['rodea'], .115, .4, 0, 'suave', 'pasos tranquilos rodeando el camión')
for q, m_, g in ((.02, 6, .30), (.58, 3, .19), (1.05, 4, .22)): A(llaves(m_, .22), S['llave'] + q, g, .3 - .2 * q, .15, n='tintinea la llave' if q < .1 else None)
for q, g in zip((S['mano'],) + S['palmas2'], (.36, .30, .34)): A(cap(caj(190, .25, .045), rui(.04, 400, 3000, .001, .012) * .6), Q(q), g, .05, .15, n='palmada suave en la puerta del camión' if q == S['mano'] else None)
# ================= B8 · ROBABA LA COLA (62,6 a 70,67 s) =================
pisa(S['entra'], .105, .55, .25, 'suave', 'entra ella'); A(papel(7, .22, 1800, 9500), S['abanico'], .19, .25, .12, n='abre el abanico de billetes'); w = Q(S['cabeza']); A(cap(rui(.05, 500, 3500, .0006, .012), tela(.10) * .5), w, .17, 0, .12, n='el jefe se lleva las manos a la cabeza'); pisa(S['vigi'], .095, -.5, -.3, 'bota', 'entra el vigilante')
A(tela(.24, 260, 3000), S['saludo'], .07, -.3, .1, n='el vigilante saluda'); A(tela(.20, 300, 3400), S['saludo2'], .06, .3, .1, n='ella devuelve el saludo'); A(globo(1.18), S['globo'], .17, 0, .1, n='el jefe se desinfla como un globo'); A(papel(6, .20, 1800, 9500), S['abanico2'], .13, .3, .12, n='abre otra vez los billetes'); andar(S['seva'], TOT - .05, .34, .11, .35, .6, 'suave', 'ella se va, tan tranquila')
# ================= AMBIENTE: calle de día, garaje, día de la final, multitud (va en efectos) y calle vacía con viento =================
X = np.arange(NB) / SR
def suma(x, K, lv, desf=211): e_ = np.interp(X, [k[0] for k in K], [k[1] for k in K]) * lv; AMB[:, 0] += x * e_; AMB[:, 1] += np.roll(x, desf) * e_
GA0, GA1 = S['garaje'], S['sube'] + .3; ru = lambda lo, hi: nor(banda(rng.standard_normal(NB), lo, hi)); lento = lambda s: .65 + .35 * np.sin(X * .7 + 2 * np.sin(X * .31 + s))
suma(ru(80, 480) * lento(0), [(0, 1), (GA0 - .1, 1), (GA0 + .05, .25), (GA1, .25), (GA1 + .3, 1), (57.9, .9), (58.1, .6), (NB / SR, .9)], .016, 2300); suma(ru(500, 2200) * lento(2), [(0, 1), (GA0 - .1, 1), (GA0 + .05, 0), (GA1, 0), (GA1 + .3, 1), (NB / SR, 1)], .0045, 1700)
suma(ru(60, 260), [(GA0 - .1, 0), (GA0 + .05, 1), (GA1, 1), (GA1 + .3, 0)], .016, 900); suma(np.sin(2 * pi * 100 * X) + .5 * np.sin(2 * pi * 200 * X + 1), [(GA0 - .1, 0), (GA0 + .05, 1), (GA1, 1), (GA1 + .2, 0)], .004, 0)
suma(nor(ru(280, 1000) + .5 * ru(900, 2400)) * lento(4), [(4.3, 0), (5, .5), (8.5, .4), (9.9, .5), (12, .2), (13, 0), (36.7, 0), (37.4, 1), (39, .8), (41.5, .9), (46.2, .8), (50, 1), (57.9, 1), (58.05, .12), (62, 0)], .013, 3100); suma(ru(180, 900) * (.45 + .55 * np.abs(np.sin(X * .9 + 1.6 * np.sin(X * .43)))), [(57.85, 0), (58.1, 1), (62.4, .8), (66, .4), (TOT, .3), (NB / SR, 0)], .016, 2600)
q = .2
while q < TOT:      # pájaros sueltos; callan de noche, en el garaje, con la multitud y mientras caen los baños
    if not (9.8 < q < 11.6 or 23 < q < 27.3 or GA0 - .2 < q < GA1 + .1 or 40.4 < q < 58):
        f = R(2600, 4300); p = R(-.8, .8)
        for k in range(rng.integers(2, 5)): y = np.sin(2 * pi * np.cumsum(np.linspace(f, f * R(1.1, 1.4), len(tt(.06)))) / SR) * np.sin(pi * tt(.06) / .06); pon(AMB, y, q + .085 * k + R(0, .02), .0045 * R(.5, 1), p); f *= R(.92, 1.1)
    q += R(.7, 2.0)
EV += [(0., 'calle de día y pájaros (ambiente)', .02), (GA0, 'garaje cerrado (ambiente)', .02), (36.9, 'estadio lleno a lo lejos (ambiente)', .01), (57.96, 'viento en la calle vacía (ambiente)', .02)]
# ================= MÚSICA: «el paseo de la carretilla» (silbido, contrabajo de puntillas, pizzicato, marimba, clarinete y fagot), en la menor y con un arreglo por sitio =================
BRILLO = .28; B = .52; NT = lambda s, b=220.0: b * 2 ** (s / 12); _PK = {}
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
maraca = lambda: rui(.07, 4200, 11000, .018, .018); caja = lambda: cap(rui(.10, 1700, 8500, .001, .024), bar(230, 170, .07, .02) * .35)
def silbo(f, d): x = tt(d); p = 2 * pi * np.cumsum(f * (1 - .035 * np.exp(-x * 38)) * (1 + .007 * np.sin(2 * pi * 5.3 * x) * np.clip((x - .12) / .15, 0, 1))) / SR; return (np.sin(p) + .06 * np.sin(2 * p) + .05 * nor(banda(rng.standard_normal(len(x)), f * .8, f * 1.3))) * np.minimum(1, x / .030) * np.clip((d - x) / .07, 0, 1)      # alguien que silba paseando
escobilla = lambda: rui(.16, 2600, 9500, .050, .05)
# ocho compases en la menor: la m · re7 · la m · mi7 · fa · do · si7 · mi7/la m (0 = la). El bajo va «de puntillas»: nota, silencio y dos notas a contratiempo
ACO = [(0, 3, 7), (0, 5, 9), (0, 3, 7), (2, 7, 11), (0, 3, 8), (-2, 3, 7), (2, 6, 9), (0, 3, 7)]; BAJ = [(0, 7), (5, 0), (0, 7), (7, 2), (8, 3), (3, 7), (2, 7), (0, 7)]
MEL = [7, None, None, 9, 10, None, 9, None, 9, None, 7, 5, 0, None, None, None, 3, None, None, 5, 7, None, 5, 3, 2, None, None, -1, 2, None, None, None, 0, None, 3, None, 8, None, None, 7, 7, None, None, 3, 10, None, 7, None, 6, None, 9, None, 11, None, 9, 6, 7, None, 12, None, 0, None, None, None]
SW = lambda k: k / 2 if k % 2 == 0 else k / 2 + .11      # corcheas con balanceo
def musica(a, b, est, g=1., may=False, tr_=0, ori=None, bar0=0, n=None, B=B):      # ori = de dónde cuelga el compás (para enlazar el final con el principio)
    if b - a < .15: return
    may_ = lambda s: s + tr_ + (1 if may and s % 12 in (3, 8, 10) else 0); O = np.zeros((NB, 2)); ori = a if ori is None else ori; br = math.floor((a - ori) / (4 * B) + 1e-6)
    def P(x, w, v, p=0):
        if a - .01 <= w < b - .04: pon(O, x, w + (R(0, .010) if w > .01 else 0), v * R(.86, 1.08), p)
    while ori + br * 4 * B < b:
        t_ = ori + br * 4 * B; k8 = (br + bar0) % 8; ch = [may_(c) for c in ACO[k8]]; ra, qu = [may_(c) - 12 for c in BAJ[k8]]; m1 = MEL[k8 * 8:k8 * 8 + 8]; W = lambda k: t_ + k * B; dur = min(4 * B, b - t_); alt = br % 2
        if est in ('paseo', 'final', 'sigilo', 'mercado'):
            for k, s in (((0, ra), (1.61, qu), (2.61, ra)) if not alt else ((0, ra), (2, qu), (3.61, qu + 1))): P(contra(NT(s), .5), W(k), .15 if k == 0 else .11, -.05)
            for k in ((1, 2.61) if not alt else (.61, 1, 3)): [P(pizz(NT(c + 12), .28), W(k) + .011 * j, .050, .35 - .1 * j) for j, c in enumerate(ch)]
            for k in (1, 3): P(escobilla(), W(k) - .03, .022, .3)
        if est == 'final': [P(bronce(NT(c), .14), W(k), .024, -.3) for c in ch for k in (1.61, 2)]; P(caja(), W(3), .030, .2)
        if est == 'mercado': [P(acordeon(NT(c + 12), .16), W(k), .022, -.3) for c in ch for k in (1, 2.61)]
        if est == 'apuro': [P(bronce(NT(s), .24), W(k), .080, -.15) for k, s in ((0, ra), (2.61, qu))]; [P(clar(NT(c + 12), .09), W(k), .026, .3) for k in (1, 1.61, 3) for c in ch]
        if est == 'pachorra': [P(bronce(NT(s), .32), W(k), .085, -.1) for k, s in ((0, ra), (2, qu))]; [P(pizz(NT(c + 12), .3), W(k), .045, .3) for k in (1, 3) for c in ch]
        if est == 'corre':
            for k, s in ((0, ra), (.61, ra), (1.5, qu), (2, ra), (3, qu), (3.61, qu + 1)): P(contra(NT(s), .26), W(k), .14 if k in (0, 2) else .09, -.05)
            [P(pizz(NT(c + 12), .16), W(k), .045, .35) for c in ch for k in (.5, 1.5, 2.61, 3.5)]; P(caja(), W(1), .040, .2); P(caja(), W(2.75), .025, .2); P(caja(), W(3), .040, .2)
        if est == 'baile':
            for k, s in ((0, ra), (1, qu), (2, ra), (3, qu)): P(contra(NT(s), .30), W(k), .16 if k % 2 == 0 else .11, -.05)
            [P(bronce(NT(c + 12), .12), W(k), .032, .3) for c in ch for k in (.5, 1.5, 2.5, 3, 3.5)]; [P(maraca(), W(k), .030, .3) for k in (.5, 1.25, 2.5, 3.25)]; P(caja(), W(1), .05, .2); P(caja(), W(3), .05, .2)
        if est in ('calma', 'vuelta'): P(contra(NT(ra), .8), W(0), .11); [P(pizz(NT(ch[j] + 12), .7), W(k), .080 if k == 0 else .055, -.3 + .15 * k) for k, j in ((0, 0), (1, 1), (1.61, 2), (3, 1))]; [P(arco(NT(c + (12 if est == 'vuelta' else 0)), dur, .25), t_, .032, p) for c, p in zip(ch, (-.4, 0, .4))]
        du = dur + (.25 if b > TOT - .01 else 0); P(arco(NT(ra + 12), du, .12), t_, .015, 0); [P(arco(NT(c + 12), du, .12), t_, .013, p) for c, p in zip(ch, (-.4, 0, .4))]      # colchón: que no queden agujeros entre notas
        for k, nt in enumerate(m1):
            if nt is None: continue
            f = NT(may_(nt)); L_ = next((j for j in range(1, 8 - k) if m1[k + j] is not None), 8 - k); d = min(1.1, L_ * B / 2 * .92); w = W(SW(k))
            if est in ('paseo', 'final'): P(silbo(f * 4, d), w, .085, .12); P(marimba(f * 2), w, .085, -.2); est == 'final' and P(clar(f * 2, d), w, .040, .25)
            elif est == 'sigilo': P(clar(f, min(d, .30)), w, .085, .1); P(marimba(f * 2, .5), w, .085, -.2)
            elif est == 'mercado': P(acordeon(f * 2, d), w, .085, .12); P(marimba(f * 4, .4), w, .045, -.2)
            elif est == 'apuro': P(fagot(f, min(d, .26)), w, .120, -.12); P(marimba(f * 4, .4), w, .050, .25)
            elif est == 'pachorra': P(fagot(f, d), w, .110, .1); k % 4 == 0 and P(marimba(f * 2), w, .060, -.2)
            elif est == 'corre': P(clar(f * 2, d * .6), w, .080, .1); P(marimba(f * 4, .3), w, .060, -.2)
            elif est == 'baile': P(bronce(f * 2, min(d, .20)), w, .070, .1); P(clar(f * 4, d * .8), w, .055, -.2); P(marimba(f * 4, .3), w, .060, -.3)
            elif est == 'calma' and k % 2 == 0: P(celesta(f * 4, 1.1), w, .070, -.2); P(clar(f * 2, d), w, .030, .1)
            elif est == 'vuelta': P(silbo(f * 4, d), w, .060, .1); k % 2 == 0 and P(celesta(f * 4, 1.), w, .045, -.2)
        br += 1
    i, j = int(a * SR), int(b * SR); k = int(.09 * SR)
    if b < TOT - .01: O[j:j + k] *= np.linspace(1, 0, k)[:len(O[j:j + k]), None]; O[j + k:] = 0      # lo del final no se corta: su cola entra por el principio
    r = math.sqrt((O[i:j] ** 2).mean()) + 1e-9; MUS[:] += O * (g / r); EV.append((round(a, 2), f'MÚSICA «{est}»{" mayor" if may else ""} hasta {b:.2f}' + (f': {n}' if n else ''), g))
def nota(f, w, g, d=1.0, ins=marimba, p=0): pon(MUS, ins(f, d), w, g, p)
def acorde(w, L, d, g, ins=arco, a=.05): [pon(MUS, ins(NT(c), d) if ins is not arco else arco(NT(c), d, a), w, g, -.5 + i / max(1, len(L) - 1)) for i, c in enumerate(L)]
def tenso(a, b, L, g, n, crece=1.5, tre=2.2):      # cuerdas que aprietan (temblor irregular)
    d = b - a; x = tt(d); EV.append((round(a, 2), f'MÚSICA cuerdas tensas hasta {b:.2f}: {n}', g))
    for i, c in enumerate(L): pon(MUS, arco(NT(c), d, .08) * (.25 + .75 * (x / d) ** crece) * (.7 + .3 * np.sin(2 * pi * np.cumsum(tre + 2.5 * np.sin(4.3 * x + i)) / SR)), a, g, -.5 + i / max(1, len(L) - 1))
musica(0, S['pasa'] - .02, 'paseo', 1.0, ori=0, n='arranca con la imagen: tema silbado de ella'); musica(S['pasa'], S['hueco'] + .02, 'corre', .9, bar0=4, n='se lo lleva el camión'); tenso(S['hueco'] + .02, 9.96, (0, 1), .85, 'hueco vacío: dos notas que no casan', .4); musica(9.96, S['portazo'] - .10, 'paseo', .95, bar0=2, n='y vuelve')
musica(S['portazo'] - .06, 17.30, 'apuro', .9, n='el jefe, desesperado'); musica(17.32, 20.95, 'pachorra', .85, True, bar0=0, n='el vigilante, tan tranquilo'); musica(20.97, S['camion'] - .02, 'sigilo', .95, bar0=2, n='la cadena'); musica(S['camion'], S['tensa'] - .01, 'corre', 1.0, bar0=3, n='viene el camión'); tenso(S['tensa'], S['crac'] - .01, (-12, -6, 1), 1.4, 'la cadena aguanta', 1.0); musica(S['crac'] + .08, S['cae0'], 'corre', .95, bar0=4, n='se lleva las dos cosas')
tenso(S['cae0'] + .02, S['encaja'] - .02, (-1, 5), 1.1, 'algo cae', 1.2); tenso(S['encaja'] + .10, S['luz'] - .02, (-5, 2), 1.1, '¿se enciende?', .8); musica(S['luz'], 27.38, 'calma', .9, True, n='bombilla nueva'); musica(27.40, S['garaje'] - .02, 'sigilo', 1.0, bar0=0, n='el localizador'); musica(S['garaje'], S['persiana'] - .04, 'calma', .75, True, bar0=4, n='ella hace punto')
musica(S['persiana'] + .06, S['vacio'], 'corre', .85, bar0=6, n='llega el jefe'); musica(S['vacio'] + .02, S['lazo'] - .03, 'sigilo', .95, bar0=2, n='ya ha vuelto'); acorde(S['lazo'], (-12, 0, 3, 7), S['ladr0'] - S['lazo'], .55, arco, .08); [nota(NT(c), S['hombros9'] - .10 + q, 1.0, d, fagot) for q, c, d in ((0, 7, .15), (.17, 6, .15), (.34, 5, .26))]; EV.append((round(S['lazo'], 2), 'MÚSICA acorde y fagot que se cae: palote 19', .6))
musica(S['ladr0'] - .02, S['lona'], 'corre', .95, bar0=0, n='los ladrillos'); musica(S['lona'] + .02, S['baile'][0] - .02, 'mercado', .9, True, bar0=4, n='día de la final'); musica(S['baile'][0], S['para'], 'baile', 1.15, True, bar0=0, B=.36, n='¡el jefe baila!, a compás con sus pies')
# el momento especial: aprieta desde que aparece la sombra, sube medio tono con cada baño y se corta antes de la puerta
tenso(S['silba'], S['bano'][0] - .02, (11, 12), 1.2, 'aparece la sombra, por debajo del baile', 1.6)
for k, (a, b) in enumerate(zip(S['bano'][:7], S['bano'][1:])): tenso(a + .03, b - (.045 if k == 6 else .005), (-12 + k, -6 + k, 1 + k, 7 + k), 1.7 + .32 * k, f'sube medio tono con el baño {k + 1}', .5, 2.2 + .5 * k)
tenso(S['bano'][7] + .12, S['corta'], (-12, -5, 1, 8, 12), 3.6, 'último acorde: se corta en seco antes de la puerta', .35, 5)
musica(S['abierta'] + .02, S['puestos'] - .02, 'pachorra', .9, True, bar0=0, n='¡el vigilante, sentado!'); musica(S['puestos'], S['giran'] - .02, 'mercado', .95, bar0=0, n='los puestos'); tenso(S['giran'], S['precio'] - .06, (-5, 2, 6), 1.5, 'se giran hacia el cajero rojo', 1.1); [nota(NT(c), S['precio'] - .04 + q, 1.3, .22, fagot) for q, c in ((0, 6), (.20, 5))]; musica(S['precio'] + .36, S['conta'] - .02, 'apuro', .85, bar0=7, n='diez euros')
musica(S['conta'], S['tresmil'] - .03, 'corre', 1.05, True, bar0=4, B=.42, n='sube el contador'); acorde(S['tresmil'], (-12, 0, 4, 7, 12), S['vacia'] - S['tresmil'] + .25, .55, arco, .02); [nota(NT(c + 12), S['tresmil'] + q, .9, .7, marimba, -.3 + .2 * k) for k, (q, c) in enumerate(((0, 0), (.07, 4), (.15, 7), (.26, 12)))]; EV.append((round(S['tresmil'], 2), 'MÚSICA acorde de caja llena', .6))
musica(S['motor'] - .02, S['corte2'] - .02, 'sigilo', .85, bar0=0, n='la dueña, en el camión de siempre'); tenso(S['corte2'], 64.18, (-5, 0, 7), 1.2, 'no robaba el dinero…', .9); musica(64.20, 65.54, 'vuelta', .95, True, bar0=0, n='robaba la cola: vuelve el silbido de ella')
nb = math.ceil((TOT - 65.56) / (4 * B)); musica(65.56, TOT, 'final', 1.0, True, ori=TOT - nb * 4 * B, bar0=-nb % 8, n='se despide; a compás con el fotograma 0')
# ================= SALAS =================
def moja(bus, ir): return np.stack([fftconvolve(bus[:, c], ir[:, c])[:NB] for c in (0, 1)], 1)
def eco(d, lo, hi, pre):
    n = int(d * SR); o = np.zeros((n, 2))
    for c in (0, 1): y = banda(rng.standard_normal(n), lo, hi) * np.exp(-tt(d)[:n] * 6.2 / d); y[:int(pre * SR)] = 0; o[:, c] = y / math.sqrt((y ** 2).sum())
    return o
FX += moja(SALA, eco(1.0, 220, 5200, .012)) * 1.25 + moja(VALLE, eco(1.3, 180, 4200, .030)) * 1.4
# ================= MEZCLA =================
def calla(X_, a, b, f=.012, k=0.): i, j, n = int(a * SR), int(b * SR), int(f * SR); X_[i:j] *= k; X_[i - n:i] *= np.linspace(1, k, n)[:, None]
for X_ in (FX, MUS, AMB): calla(X_, S['bano'][7] - .038, Q(S['bano'][7]) - .002)      # el vacío justo antes del baño más gordo
calla(MUS, S['corta'], S['abierta'] - .02, .03)      # y sin música hasta que se abre la puerta
MUS *= .046; r_ = math.sqrt((MUS ** 2).mean()); MUS += BRILLO * np.stack([banda(MUS[:, c], 650, 3800, 1) for c in (0, 1)], 1); MUS *= .95 * r_ / math.sqrt((MUS ** 2).mean())      # que mande la melodía también en el altavoz de un móvil (el hueco para la voz se abre solo cuando habla: más abajo)
act = np.abs(FX).max(1); e = uniform_filter1d(maximum_filter1d(act, int(.03 * SR)), int(.04 * SR)); MUS *= (1 - .55 * np.clip((e - .10) / .45, 0, 1))[:, None]      # la música se aparta de los golpes
def vuelta(X_): o = X_[:N].copy(); c = X_[N:]; o[:len(c)] += c * np.linspace(1, 0, len(c))[:, None] ** 2; return o      # lo que sigue sonando al acabar entra por el principio: el bucle no se corta
FX, MUS, AMB = vuelta(FX), vuelta(MUS), AMB[:N]
VP = os.environ.get('VOZ_WAV'); VZ, VJ = VP or os.path.join(H, '../audio/voz108.wav'), os.path.join(H, 'voz108.json'); voz = None
if not VP and os.path.exists(VZ) != os.path.exists(VJ): sys.exit('FALTA una de las dos cosas de la voz: ../audio/voz108.wav y voz108.json salen juntas de voz108.py')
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
