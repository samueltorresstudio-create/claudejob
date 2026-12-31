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
