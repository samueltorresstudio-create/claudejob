#!/usr/bin/env python3
"""audio111.py — sonido del 111 «Las botellas». python3 audio111.py SALIDA.wav [lista]
Todo va atado a las palabras de la voz (voz111.json) y a video111.py (T_BUM, T_C1, T_C2, TOT): si algo se mueve, el sonido se recoloca solo.
Voz: ../audio/voz111.wav, tal cual. Efectos y música: ../audio/banco (banco111.py). Solo numpy (aquí no hay scipy). SINVOZ=1 la deja fuera; PISTAS=1 guarda las pistas sueltas para medir."""
import json, math, os, sys, wave
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, '../audio')]
import banco111 as B, video111 as V
from banco111 import SR, filt, rui, bar, mod, cap, tarde, nor, ap, tt, env, hierro, vidrio, MADERA, HIERRO
pi = math.pi; OUT = sys.argv[1] if len(sys.argv) > 1 else 'V.wav'; TOT = V.TOT; N = round(TOT * SR); NB = N + 8 * SR
g_ = lambda d: 10 ** (d / 20); R = lambda a, b: B.rng.uniform(a, b); B.rng = np.random.default_rng(1111)
w, ini, ult = V.tw, V.ini, V.ult; f_ = lambda l, p, k=0: V.tw(l, p, k, True)      # w = empieza la palabra · f_ = acaba
AVISO = []
def v(n, d):      # momento de un animador (escenas111_a/_b/_c.py): si lo mueve, el sonido va detrás; si desaparece, se usa su palabra y se avisa
    if not hasattr(V, n): AVISO.append(n)
    return getattr(V, n, d)
T2, T3, T4, C1, C2, BUM = V.T_2, V.T_3, V.T_4, V.T_C1, V.T_C2, V.T_BUM
PAR = w(10, 'clinc')      # aquí se para TODO: la bomba, los motores y la música; la voz dice «clinc» sola
FX, AMB, MUS, BOM, PUN, SOP = [np.zeros((NB, 2)) for _ in range(6)]; BUS = dict(FX=FX, AMB=AMB, MUS=MUS, BOM=BOM, PUN=PUN, SOP=SOP); EV = []; USADOS = set()      # PUN = golpes cortos · SOP = soplidos de botella (tono puro)
def pon(x, t, db=0., pan=0., bus='FX', n=''):
    x = x if x.ndim == 2 else np.repeat(x[:, None], 2, 1); i = int(round(t * SR)); x = x[max(0, -i):]; i = max(0, i); x = x[:NB - i]
    BUS[bus][i:i + len(x)] += x * g_(db) * np.array([math.sqrt((1 - pan) / 2), math.sqrt((1 + pan) / 2)]) * 1.414
    if n: EV.append((round(t, 3), n, round(db, 1)))
def p(n, t, ex=0, hasta=None, desde=0, fe=.004, fs=.03, pan=0, bus='FX', lo=None, hi=None, vel=1., cur=None, nota=''):      # un sonido del banco, con el volumen que le toca (+ex dB)
    USADOS.add(n); y = B.lee(n); bucle = B.S[n][1]
    if vel != 1: q = np.arange(0, len(y) - 1, vel); y = np.stack([np.interp(q, np.arange(len(y)), y[:, c]) for c in (0, 1)], 1)
    if hasta is not None: L = int((hasta - t) * SR); y = np.tile(y, (math.ceil((desde * SR + L) / len(y)) + 1, 1)) if bucle else y; y = y[int(desde * SR):][:L]
    elif desde: y = y[int(desde * SR):]
    if lo or hi: y = filt(y, lo, hi)
    y = y.copy(); a, b = min(len(y), int(fe * SR)), min(len(y), int(fs * SR))
    if cur: y *= g_(np.interp(t + np.arange(len(y)) / SR, [k[0] for k in cur], [k[1] for k in cur]))[:, None]      # volumen que sube y baja (dB)
    y[:a] *= np.linspace(0, 1, a)[:, None]; y[-b:] *= np.linspace(1, 0, b)[:, None]
    pon(y, t, B.S[n][3] + ex, pan, bus, n + (f' — {nota}' if nota else ''))
# ================= lo poco que no estaba en el banco (mismas herramientas) =================
def barrido(d, lo=250, hi=3200, pico=.6): x = tt(d); u = x / d; return nor(filt(B.bl(len(x)), lo, hi)) * np.where(u < pico, (u / pico) ** 2, ((1 - u) / (1 - pico)) ** 1.5)      # aire que pasa
def hojas(d=.45): return nor(rui(d, 1500, 9000, d * .2, d * .3) * (.5 + .5 * np.abs(B.lento(len(tt(d)), 45))))
def coco(f=420): return cap(mod(f, MADERA, .22, .035), bar(f * .6, f * .35, .12, .03) * .6)
def caja(): return cap(mod(R(190, 260), MADERA, .25, .05), rui(.16, 300, 2600, .003, .05) * .5, tarde(vidrio(R(1500, 2100), .12, .4) * .35, .03))
def palanca(): return cap(hierro(340, .35, .05) * .8, tarde(hierro(260, .5, .08), .07))
def boca(f, d, ab):      # instrumento de viento con sordina (como en el 110): NO es una voz
    x = tt(d); fr = f * (1 - .12 * x / d); ph = 2 * pi * np.cumsum(fr) / SR; y = sum(np.sin(h * ph + h) / h ** .8 for h in range(1, 20)); o = filt(y, 740 * ab * .8, 740 * ab * 1.2) + .6 * filt(y, 1180 * ab * .85, 1180 * ab * 1.15) + .18 * filt(y, 2200, 2900)
    return nor(nor(o) + .22 * nor(filt(B.bl(len(x)), 500, 3200))) * np.minimum(1, x / .012) * np.clip((d - x) / (.5 * d), 0, 1)
def risas(d, n=7, desgana=False):      # unos cuantos, cada uno a su ritmo
    y = np.zeros((int((d + .5) * SR), 2))
    for k in range(n):
        f, ab, q, pa = R(120, 265), R(.88, 1.15), R(0, .12 * n * .35), R(-.8, .8); paso = R(.15, .21) * (1.35 if desgana else 1); j = 0
        while q < d: z = boca(f * (1 - .035 * j), paso * .68, ab) * R(.6, 1) * .9 ** j; i = int(q * SR); z = z[:len(y) - i]; y[i:i + len(z)] += z[:, None] * [math.sqrt((1 - pa) / 2), math.sqrt((1 + pa) / 2)]; q += paso * R(.88, 1.14); j += 1
    return nor(filt(y, 180, 4200)) * .30
def soplido(): return cap(rui(.18, 300, 4500, .03, .05), tarde(rui(.25, 200, 1500, .01, .07) * .4, .06))      # apagar un farol
def gota(f=1300): x = tt(.09); return np.sin(2 * pi * np.cumsum(f * (1 + 1.2 * x / .09)) / SR) * env(.09, .002, .02)
golpazo = lambda f=150: cap(bar(f, f * .4, .22, .05), rui(.12, 200, 2200, .001, .03) * .6)
def clinc(k, t, T, db, pan=0, f=2050, nota='', hi=None):      # el clinc_piedra del banco, con los botes que se ven (T = lo que tarda cada bote)
    USADOS.add(f'clinc_piedra_{k}'); q = np.cumsum(T); y = B.clinc_piedra(f, [(a, x) for a, x in zip(q, (.80, .66, .42, .2))]); y = np.repeat(y[:, None], 2, 1); y = B.tope(y * g_(-20 - B.mmax(y))); y = filt(y, None, hi) if hi else y; pon(ap(y, .2), t, db, pan, 'PUN', f'clinc_piedra_{k} — {nota}')
toc = lambda *a, **k: pon(*a, bus='PUN', **k)      # golpe corto: asoma un instante sobre la cama, sin tapar la palabra
# ---------- ayudas de la RONDA 1: sonidos que se calculan con el camino de verdad de cada botella ----------
mc = lambda a, b, u: a + (b - a) * u
def en(K, t): return np.interp(t, [k[0] for k in K], [k[1] for k in K])      # curva por llaves
def abre(y, c):      # ruido que se va abriendo: c = 0 grave y lejano, 1 brillante y encima
    c = np.clip(c, 0, 1); return nor(filt(y, 170, 620)) * (1 - .35 * c) + nor(filt(y, 620, 1900)) * .85 * c + nor(filt(y, 1900, 7000)) * .75 * c ** 2
def pasa(K, db=-6, f0=None, n='', fin=.10):      # fiu de una botella enorme: volumen, brillo, tono y lado salen de su distancia a la cámara. K = (t, x, y, z…) del animador
    a, b = K[0][0], K[-1][0]; q = np.arange(a, b + .004, .004); P = np.array([V.kl(t, [(k[0], [(k[1] - 540) * k[3], (k[2] - 960) * k[3], k[3]]) for k in K]) for t in q]); z = P[:, 2]; r = np.sqrt((P[:, 0] / 1500) ** 2 + (P[:, 1] / 1500) ** 2 + z ** 2)
    m = int(fin / .004); q = np.append(q, q[-1] + .004 * np.arange(1, m + 1)); r = np.append(r, r[-1] + np.arange(1, m + 1) * .004 * 7); pa = np.clip((P[:, 0] / z) / 620, -.85, .85); pa = np.append(pa, np.full(m, pa[-1])); vr = np.convolve(np.gradient(r, .004), np.ones(9) / 9, 'same')
    T = a + np.arange(int((q[-1] - a) * SR)) / SR; I = lambda y: np.interp(T, q, y); ce = np.clip(I(r.min() / r), 0, 1) ** 1.6; f0 = f0 or R(150, 250); hueco = max([k[5] for k in K if len(k) > 5] + [0]) > 55
    f = f0 * 2 ** -np.clip(I(vr) / 7, -.55, .55); ph = 2 * pi * np.cumsum(f) / SR; ai = filt(B.bl(len(T)), None, 45); ai = ai / ai.std(); hum = (np.sin(ph) + .5 * np.sin(2 * ph + .4) + .25 * np.sin(3 * ph)) * (.55 + .35 * np.clip(ai, -1.5, 1.5) if not hueco else 1 + .1 * ai)
    y = abre(B.bl(len(T)), ce) * ce + hum * ce * (.8 if hueco else .45); pa = filt(I(pa) - pa[0], None, 12) + pa[0]; y = ap(nor(y), 8); pon(np.stack([y * np.sqrt((1 - pa) / 2), y * np.sqrt((1 + pa) / 2)], 1) * 1.414, a, db, bus='PUN', n=n and f'{n} (encima en {q[r.argmin()]:.2f})')
def burbuja(f, sube=2.8, d=.12, c=.045): x = tt(d); return np.sin(2 * pi * np.cumsum(f * sube ** np.minimum(1, x / (d * .6))) / SR) * env(d, .003, c)      # glu
def chof(d=.16): return rui(d, 700, 5200, .006, .035)
def plop():      # el goterón contra el cristal de la cámara: gordo, blando y con gracia
    x = tt(.16); g = np.sin(2 * pi * np.cumsum(165 * 3.4 ** np.minimum(1, x / .085)) / SR); g = np.tanh(1.6 * g) * env(.16, .004, .055); return cap(g, bar(210, 75, .22, .06) * .8, tarde(burbuja(300, 2.2, .10, .03) * .45, .125), tarde(chof(.20) * .30, .012))
def cohete(d):      # la cámara sale disparada hacia arriba: rugido que se abre y un tono que sube
    x = tt(d); u = x / d; f = 170 * 5.2 ** (u ** 1.2); ph = 2 * pi * np.cumsum(f) / SR; ai = filt(B.bl(len(x)), None, 60); ai /= ai.std(); return nor(abre(B.bl(len(x)), .25 + .75 * u) * (.35 + .65 * u) + (np.sin(ph) + .4 * np.sin(2 * ph)) * (.28 + .10 * ai) * np.sin(pi * np.minimum(1, u * 1.05)) ** .5) * np.minimum(1, x / .10) * np.clip((d - x) / .05, 0, 1)
def zambullida(d, pico=.55): x = tt(d); u = x / d; c = np.where(u < pico, u / pico, (1 - u) / (1 - pico)); return nor(abre(B.bl(len(x)), c * .8) * c ** 1.5 + nor(filt(B.bl(len(x)), 60, 240)) * c ** 1.2 * .8)
def cristalitos(L, db, n='', f=(1350, 3300)):      # muchos vidrios pequeños: L = [(hora, fuerza, lado)…], cada uno con su nota
    C = [cap(vidrio(R(*f), R(.025, .07), .28, .62), rui(.012, 2500, 9000, .0003, .003) * .35) for _ in range(20)]; t0 = min(t for t, _, _ in L); y = np.zeros((int((max(t for t, _, _ in L) - t0 + .4) * SR), 2))
    for t, g, pa in L: c = C[int(R(0, 20))]; i = int((t - t0) * SR); y[i:i + len(c)] += c[:, None] * g * np.array([math.sqrt((1 - pa) / 2), math.sqrt((1 + pa) / 2)]) * 1.414
    pon(y / (np.abs(y).max() + 1e-9), t0, db, n=n)
def tanda(t, x, n, db, d=None): cristalitos([(t + .045 * j + R(0, .035), R(.25, 1) * (1 - .6 * j / n), mc(x, x * .2, j / n)) for j in range(n)], db)      # botellas que se salen por un lado del hueco
def arrastra(d): x = tt(d); return nor(filt(B.bl(len(x)), 180, 1100) * (.55 + .45 * np.abs(B.lento(len(x), 30)))) * np.sin(pi * np.clip(x / d, 0, 1)) ** .7 + B.chirrido(d, (55, 90), ((380, .02, 1), (820, .012, .5)), .12, .3)[:len(x)] * .25
def bota(f=105): return cap(bar(f * 1.5, f * .6, .16, .035), rui(.07, 250, 2200, .001, .016) * .55, mod(f * 2.1, MADERA, .14, .025) * .4)      # dos botas contra la tabla
def bong(f=196, c=.16): return cap(mod(f, (1, 1.52, 2.43, 3.6, 5.2), .6, c, .62) * .9, rui(.03, 700, 3800, .0004, .007) * .7, bar(150, 90, .08, .025) * .5)      # palmada en la panza hueca de la bomba
def cadena(n=5): return cap(*[tarde(mod(R(1500, 2900), HIERRO, .06, .012, .6) * R(.3, 1), R(0, .13)) for _ in range(n)])
def bache(t, db=-9, pan=.05, n=''): pon(cadena(), t, db - 9, pan); toc(cap(hierro(R(150, 190), .4, .07) * .6, golpazo(120) * .7), t + .24, db, pan, n=n)      # la bomba salta (cadena) y cae (golpe)
def abanico(): return rui(.24, 250, 1700, .09, .05)
def frota(d=.18): return rui(d, 500, 2600, d * .4, d * .25)
def chirr(d, a, b, res=((720, .012, 1), (1500, .008, .6))): z = B.chirrido(d, (a, b), res, .15, .2); return ap(z * np.sin(pi * np.linspace(0, 1, len(z))) ** .5, 4)
def frup(d, lo=140, hi=2400):      # llama (o muchas) que prende: aire que se abre, a los dos lados
    x = tt(d); return np.stack([nor(filt(B.bl(len(x)), lo, hi)) * np.minimum(1, x / (.18 * d)) * np.exp(-np.maximum(0, x - .2 * d) / (.3 * d)) for _ in (0, 1)], 1)
def pasos(a, b, n, db, pan=0., irr=.06):
    for k in range(n): u = (k + .5) / n + R(-irr, irr); toc(bota(98 + 13 * (k % 2)) * R(.7, 1), mc(a, b, u), db, pan)
def pof(): return cap(bar(170, 80, .10, .03), filt(rui(.10, 200, 1500, .004, .025), None, 1500) * .7)      # algo blando que cae
# ================= A · EL AVIÓN (frases 1-3) =================
SUEa, NOSa, HUNa, BARa, TUa, TIRa, BASa, F2a = v('SUE_a', w(2, 'suelta')), v('NOS_a', w(2, 'nos')), v('HUN_a', w(2, 'hunden')), v('BAR_a', w(2, 'barcos')), v('TUU_a', w(2, 'tú')), v('TIR_a', w(2, 'tirando')), v('BAS_a', w(2, 'basura')), ult(2)
VACa, CERa, T1Ba, T1Ca, T2Ba, TSUa = v('VAC_a', w(1, 'vacías')), v('CER_a', w(1, 'cerveza')), v('T1B_a', 1.10), v('T1C_a', w(1, 'botellas') + .17), v('T2B_a', w(1, 'vacías') + .72), v('TSU_a', w(2, 'capitán')); GIRa, SA1, SA2, GOTa = v('GIR_a', VACa - .03), v('SA1_a', VACa + .20), v('SA2_a', VACa + .33), v('GOT_a', VACa + .40)
DENT = v('BD0_a', T2Ba + .29)      # aquí cruza la compuerta: se corta el viento y empieza el motor por dentro
SEN, BOMa, SOPa, OTRa, LAN, CAE = v('SEN_a', w(3, 'sentado')), v('BOM_a', w(3, 'bomba')), v('SOP_a', w(3, 'sopla')), v('OTR_a', w(3, 'otra')), v('LAN_a', w(3, 'desafina') + .02), v('CAE_a', w(3, 'desafina') + .16)
# --- camas: los motores se acercan y se alejan con la cámara; el viento manda en la caída, se calla para la última gota y ruge en la subida
# el viaje al barco (mar_a y KBA_a de escenas111_a.py): todo en fotogramas contados desde BA0_a y BA1_a, como la cámara
BA0, BA1, HIT = v('BA0_a', 196) / 30, v('BA1_a', 236) / 30, v('HIT_a', BARa + .02); CAI, MARa, LLEG, SUBE, ENTRA = BA0 + 4 / 30, BA0 + 7 / 30, BA0 + 17 / 30, BA1 - 10 / 30, BA1 - 3 / 30      # se tira · ya es mar abierto · llega abajo · latigazo · cruza las compuertas
p('motor_fuera', 0, 2, DENT + .03, bus='AMB', fe=.001, fs=.03, cur=[(0, 0), (.5, 1), (T1Ba - .1, 4), (T1Ba + .4, 0), (T1Ca, -7), (CERa + .2, -12), (T2Ba, -14), (T2Ba + .25, 0), (DENT, 4)])
p('viento', 0, 2, T2 + .02, bus='AMB', fe=.001, fs=.20, cur=[(0, 2), (.45, 3), (.9, 8), (T1Ca, 7), (CERa + .1, 3), (GIRa, 1), (SA2, -2), (GOTa - .04, -14), (T2Ba - .03, -14), (T2Ba + .04, 9), (DENT - .03, 11), (DENT + .03, -4), (CAI - .05, -4), (CAI + .08, 11), (LLEG - .08, 10), (LLEG + .03, 0), (SUBE - .02, 0), (SUBE + .07, 11), (ENTRA - .03, 11), (ENTRA + .03, -4), (CAE, -3), (CAE + .12, 8), (T2 - .15, 9), (T2, 0)])
p('motor_dentro', DENT - .02, 3, CAE + .20, bus='AMB', fe=.03, fs=.12, cur=[(DENT, 0), (CAI, 0), (MARa, -40), (ENTRA - .06, -40), (ENTRA + .02, 0)])
# --- 0 → 2,4: el chorro. Empieza ya en marcha: el vidrio suena en el fotograma 0
p('chorro_botellas', 0, 7, vel=1.4, desde=.27, fe=.001, cur=[(.35, 0), (1.2, -4), (2.2, -9)], nota='la caja volcada, desde el fotograma 0'); tuc = cap(mod(165, MADERA, .22, .05), rui(.05, 300, 3000, .001, .012)); toc(tuc, .004, -3, .25, n='la caja se vuelca')
for k, (q, g) in enumerate(((.327, -7), (.589, -10))): toc(cap(mod((205, 178)[k], MADERA, .2, .04), rui(.05, 300, 3000, .001, .012) * .7), q, g, .3, n=f'sacudida de la caja {k + 2}')      # mismas crestas que sac = sen(24·t) en basurero1_a
cristalitos([(L['t'], R(.15, 1) * L['s'], max(-.9, min(.9, 1.1 * L['a']))) for L in v('LL_a', [dict(t=.5, s=1, a=0)])], -5, n='seiscientas: un vidrio por botella de la lluvia', f=(2300, 5600))
pon(zambullida(.95, .6), .30, -13, n='zambullida: la cámara cae con ellas')
for k, K in enumerate(v('ROZ_a', [])): pasa(K, 1 if k < 8 else -7 if k < 11 else -3, (140, 185, 165, 210, 150, 200, 170, 130, 230, 210, 240, 190, 220)[k % 13], n=f'botella enorme {k + 1}')
pon(zambullida(.62, .42), T1Ca - .10, -12, -.1, n='se vuelca hacia abajo y cruza las nubes')
# --- 2,7 → 4,9: la botella, las últimas gotas y el goterón
BOCA = CERa + .03      # la boca de LA botella llena la pantalla (mínimo de PK_a)
if hasattr(V, 'PK_a'): BOCA = min(V.PK_a, key=lambda k: k[3] + 9 * (k[0] > CERa + .05))[0]
d_ = BOCA - T1Ca; x_ = tt(d_); u_ = x_ / d_; z = B.soplo(150 * 1.9 ** (u_ ** 1.5) * (1 + .012 * np.sin(2 * pi * 6 * x_)), d_, .001) + nor(filt(B.bl(len(x_)), 250, 1300)) * .35; pon(ap(nor(z) * u_ ** 1.6, 3), T1Ca, 2, bus='SOP', n='UUUP: viene de frente, vacía, y se corta en seco'); toc(cap(bar(190, 120, .09, .02), mod(310, (1, 2.9), .06, .012) * .4), BOCA, -7, n='pom: la boca contra el cristal')
if hasattr(V, 'PK_a'): pasa([(k[0], *k[1:]) for k in V.PK_a if BOCA + .05 < k[0] < BOCA + .6], -12, 170, n='rebota y enseña la etiqueta')
p('silbido_botella_2', T1Ca, -4, CERa + .62, .30, fe=.15, fs=.40, pan=-.1, nota='cae con nosotros')
x_ = tt(.40); pon((np.sin(2 * pi * np.cumsum(235 * (1 + .10 * np.sin(pi * x_ / .40))) / SR) * .5 + nor(filt(B.bl(len(x_)), 400, 2600)) * .6) * np.sin(pi * x_ / .40) ** 1.3, CERa + .47, -11, n='media vuelta sobre sí misma: cristal y aire')
pon(barrido(.20, 350, 4200, .7), GIRa - .01, -7, n='se da la vuelta de golpe')
for k, t in enumerate((SA1, SA2)): toc(cap(vidrio((880, 1010)[k], .05, .2, .6) * .7, bar(420, 300, .04, .012), tarde(chof(.06) * .25, .02)), t + .055, (-8, -6)[k], .08, n=f'sacudida {k + 1}')
toc(cap(gota(1500), burbuja(900, 1.5, .05, .015) * .5), GOTa, -7, .05, n='se desprende la ÚLTIMA gota')
d_ = T2Ba - GOTa - .06; x_ = tt(d_); u_ = x_ / d_; ph_ = 2 * pi * np.cumsum(950 * .40 ** u_) / SR; pon(ap((np.sin(ph_) + .25 * np.sin(2 * ph_)) * np.sin(pi * u_) ** .8, 5), GOTa + .06, -14, n='la gota cae: silbidito que baja')
toc(plop(), T2Ba, 3, n='¡PLOP!, la gota, fuera de plano')
pon(cohete(DENT - T2Ba + .04), T2Ba + .02, -1, n='la cámara sale disparada hacia arriba'); toc(cap(golpazo(140), hierro(210, .4, .07) * .5), DENT, -6, n='cruza la compuerta')
# --- 4,9 → 9,1: el capitán
BD1, GOL, FUB = v('BD1_a', DENT + .21), v('REB_a', TSUa + .05), v('FUB_a', w(3, 'única') + .12); pon(risas(.16, 3), DENT + .06, -2, n='el basurero se ríe'); cristalitos([(DENT + .05 + R(0, .20), R(.3, 1), R(-.4, .4)) for _ in range(8)], -8, n='y la caja tintinea'); pon(barrido(.24, 250, 2600), BD1 - .03, -8, n='la cámara sigue hasta la cabina')
toc(cap(vidrio(1380, .09, .45) * .8, mod(520, (1, 2.76, 5.4), .14, .03) * .9, bar(300, 150, .05, .015) * .5, tarde(burbuja(520, 1.9, .12, .04) * .4, .05)), GOL, -2, .05, n='TOC: le rebota en la gorra'); pon(barrido(.18, 500, 3800, .3), GOL + .05, -12, .15, bus='PUN', n='y sale despedida hacia arriba'); toc(palanca(), SUEa, -4, n='suelta el volante'); d_ = .85; pon(B.chirrido(d_, (105, 80, 55), ((720, .02, 1), (1500, .012, .5)), .1, .15) * np.linspace(1, 0, int(d_ * SR))[:len(tt(d_))] ** .8, SUEa + .10, -15, n='el volante gira solo')
toc(bota(), SUEa + .22, -7, n='cae con los dos pies')
for k, u in enumerate((.10, .36, .66, .96)): toc(bota(95 + 14 * (k % 2)) * (1, .7, .9, .75)[k], mc(SUEa + .46, NOSa - .10, u), -13, -.1 + .1 * k, n='' if k else 'cuatro pasos, haciendo equilibrio')
pon(arrastra(.42), SUEa + .14, -10, .1, n='las cajas resbalan'); toc(cap(caja(), tarde(caja() * .7, .05)), SUEa + .55, -4, .35, n='y chocan')
for (t, x, n_), e in zip(((SUEa + .40, -.6, 12), (TUa - .05, -.6, 7), (TIRa + .12, .6, 20)), (-9, -12, -7)): tanda(t, x, n_, e)      # las cuatro tandas de bots1_a
toc(cap(hierro(420, .25, .04), golpazo(170) * .5), NOSa - .14, -10, -.5, n='mano a la cuaderna'); pon(barrido(.16, 300, 2600), NOSa, -12, .2, n='baja el puño hacia el hueco')
# --- 6,6 → 7,8: «¡nos hunden los barcos!»: la cámara se tira detrás de la botella hasta el barco que se hunde, y vuelve
pon(zambullida(LLEG - CAI + .10, .45), CAI - .04, 0, n='LA CÁMARA SE TIRA por las compuertas'); d_ = HIT - MARa; x_ = tt(d_); u_ = x_ / d_; ph_ = 2 * pi * np.cumsum(1750 * .42 ** u_ * (1 + .012 * np.sin(2 * pi * 11 * x_))) / SR; pon(ap((np.sin(ph_) + .2 * np.sin(2 * ph_)) * np.minimum(1, u_ * 6) * np.clip((1 - u_) * 12, 0, 1), 5), MARa, -5, bus='SOP', n='la botella cae al mar: silbido que baja')
d_ = ENTRA - MARa - .06; x_ = tt(d_); q_ = MARa + .03 + x_; vol = en([(MARa, 0), (LLEG - .10, .35), (LLEG, 1), (SUBE, 1), (SUBE + .10, .35), (ENTRA - .04, 0)], q_) * en([(HIT - .06, 1), (HIT - .015, .30), (HIT + .13, .30), (HIT + .24, 1)], q_)      # el botellazo se oye solo: el fuego se aparta
chis = np.zeros(len(x_))
for _ in range(34): i_ = int(R(0, len(x_) - 900)); e_ = rui(R(.006, .016), 900, 6500, .0004, .004)[:900]; chis[i_:i_ + len(e_)] += e_ * R(.3, 1)
pon(ap(nor(nor(filt(B.bl(len(x_)), 110, 900)) * (.65 + .5 * np.abs(B.lento(len(x_), 13))) + chis * 1.6) * vol, 12), MARa + .03, -2, n='el fuego: llamas y chisporroteo')
d_ = SUBE - LLEG + .28; x_ = tt(d_); pon(ap(chirr(d_, 52, 23, ((175, .030, 1), (430, .020, .8), (910, .012, .5))) * en([(LLEG, .5), (HIT - .05, .8), (HIT, .3), (HIT + .14, .4), (HIT + .24, 1), (SUBE + .2, 0)], LLEG - .08 + x_), 20), LLEG - .08, -3, -.1, n='la chapa del barco se queja: crujido largo y grave')
for k in range(15): a = mc(LLEG, SUBE + .05, (k + R(.1, .9)) / 15); abs(a - HIT - .05) > .09 and pon(burbuja(R(130, 330), R(1.7, 2.6), R(.06, .11), .03), a, -9 + R(-4, 2), R(-.6, .6), n='' if k else 'gorgoteo: se hunde')
for d_, e in ((-.18, -12), (.18, -10), (.31, -8)): toc(cap(chof(.14), burbuja(260, 1.8, .07, .025) * .5), HIT + d_, e, .2, n='' if d_ < .3 else 'y el agua del cubo cae al mar')      # el cubo de mr1: carga en los múltiplos impares de 0,18 s, tira en los pares
toc(cap(vidrio(1180, .11, .5), coco(330) * .8, bar(330, 140, .07, .018) * .7, tarde(burbuja(460, 2.1, .14, .05) * .5, .05)), HIT, 4, 0, n='¡TOC!, botellazo en el gorro del marinero'); pon(barrido(.16, 600, 4200, .3), HIT + .05, -13, -.2, bus='PUN', n='y sale rebotada')
pon(cohete(ENTRA - SUBE + .02), SUBE - .01, 1, n='LATIGAZO hacia arriba'); pon(barrido(ENTRA - SUBE + .04, 350, 5200, .8), SUBE, -3, n='barrido que sube'); toc(cap(golpazo(150), hierro(230, .3, .05) * .5), ENTRA, -8, n='cruza las compuertas: se corta el viento')
pon(barrido(.18, 400, 3000), TIRa - .02, -14, .2); toc(cap(caja(), tarde(arrastra(.25) * .5, .02)), TIRa + .06, -6, .5, n='la caja de la derecha vuelca')
toc(cap(bota(120), golpazo(150) * .6), BASa + .16, -6, n='pisotón'); toc(cap(bota(108), golpazo(135) * .6), BASa + .39, -8, n='y otro')
for k, K in enumerate(v('ROZ2_a', [])): pasa(K, (-7, -6, -5, -6, -3, -6)[k % 6], (210, 180, 150, 205, 160, 230)[k % 6], n=f'botella enorme por la bodega {k + 1}')
pon(zambullida(.50, .45), F2a - .02, -4, n='latigazo de cámara'); toc(cap(caja(), tarde(caja() * .8, .035)), F2a + .24 + .14, -11, -.4, n='botan las cajas'); cristalitos([(F2a + .12 + R(0, .42), R(.2, 1), R(-.8, .8)) for _ in range(14)], -8, n='botellas por el aire, dentro')
# --- 9,5 → 14: el basurero
for k, t in enumerate(v('BAC_a', [9.58, 10.02, 10.87, 11.42, 12.36, 12.91])): bache(t, (-6, -8, -2, -12, -11, -9)[k % 6], n='' if k else 'la bomba bota en cada bache')
for k, (t, f) in enumerate(((SEN + .07, 205), (BOMa + .05, 190), (BOMa + .31, 214))): toc(bong(f), t, (-7, -3, -4)[k], .1, n=f'palmada en la bomba {k + 1}')
pon(cadena(9), FUB + .02, -12, n='BACHE FUERTE')
for k, (d_, e) in enumerate(((.44, -12), (.84, -17), (1.27, -22))): pon(chirr(.30, 44, 28, ((430, .018, 1), (980, .011, .5))), FUB + d_, e, (.3, -.3, .2)[k], n='' if k else 'y se queda balanceándose: cruje y se apaga')
p('soplo_afinado', SOPa + .03, 5, OTRa - .07, fs=.07, bus='SOP', nota='nota limpia'); p('soplo_desafina', OTRa + .04, 6, OTRa + .52, .86, fe=.02, fs=.09, bus='SOP', nota='se tuerce'); d_ = .25; u_ = tt(d_) / d_; pon(B.soplo(293.66 * 2 ** (np.interp(u_, [0, .12, .45, .75, 1], [7, 19.5, 17.5, 20, 9]) / 12) * (1 + .02 * np.sin(2 * pi * 13 * tt(d_))), d_, .04), OTRa + .29, -2, bus='SOP', n='¡el GALLO!'); pon(frota(.10), OTRa + .01, -18); toc(vidrio(2300, .09, .35), OTRa + .50, -15, -.2, n='a la oreja: tin')
pon(barrido(.30, 400, 5200, .55), LAN - .10, -5, .25, n='la tira por encima del hombro')
d_ = T2 - CAE; pon(zambullida(d_ + .05, .62), CAE - .02, -2, n='la cámara se tira detrás: caída larga'); pon(barrido(.22, 250, 1500, .5), CAE + .05, -10, n='nubes'); pon(frup(.80, 150, 2000), T2 - .20, -5, n='se encienden las antorchas, poco a poco: fup largo'); p('silbido_botella_2', T2 + .08 - .88, 5, T2 + .08, .80, fe=.12, fs=.05, nota='la que se lleva la cámara abajo')
# ================= B · LA BASE (frases 4-7): atado a las variables de escenas111_b.py (si alguna desaparece, a su palabra) =================
NADb, SILb, BOMb, SALb, PILb, CLIb = v('NAD_b', w(4, 'nadie')), v('SIL_b', w(5, 'silba')), v('BOM_b', w(5, 'bomba')), v('SAL_b', w(5, 'bomba') + .1), v('PIL_b', w(5, 'búnker') + .22), v('CLI_b', w(5, 'clinc')); T0b, TROb, CA4, MECb, ENEb, SELb = v('T0_b', w(5, 'trescientos') - .06), v('TRO_b', w(5, 'trescientos') + .92), v('CAE4_b', w(4, 'encuentra') + .44), v('MEC_b', w(4, 'mece')), v('ENE_b', w(4, 'enemigo')), v('SEL_b', w(4, 'selva'))
pon(cap(hojas(.55), tarde(hojas(.3) * .7, .12)), T2 - .22, -4, n='ramalazo entre las palmeras'); p('selva_noche', T2 - .35, 3, T3 + .15, bus='AMB', fe=.35, fs=.3)
k = 0
while (t := T2 + 2.15 * ((pi / 2 - .5) / (2 * pi) + k / 2)) < SALb - .3: p(f'hamaca_{k % 2 + 1}', t - .45 + R(-.03, .03), en([(T2, 0), (SELb, 1), (MECb, 0), (MECb + .5, 5), (w(4, 'aquí'), 3), (ult(4), 0), (SILb, -4)], t), pan=-.15, nota='' if k else 'cruje en cada punta del vaivén'); k += 1
pon(ap(rui(.22, 700, 3800, .05, .06) * (.5 + .5 * np.abs(B.lento(int(round(.22 * SR)), 40)))), SELb - .10, -12, -.3, n='sorbo de coco')
for k, d_ in enumerate((0, .36, .68, 1.10, 1.40, 1.86, 2.22)): pon(abanico(), v('AB0_b', w(4, 'general') - .3) + .95 + d_ - .07, -19 - 2 * (k % 2), -.45, n='' if k else 'abanicazos')
for k, d_ in enumerate((.11, .37)): toc(cap(bar(190, 110, .1, .03), rui(.03, 500, 2600, .0005, .006) * .5), ENEb + d_, -11 - 2 * k, n='' if k else 'palmadas en la barriga')
p('hamaca_1', MECb - .10, 7, nota='el empujón'); [toc(gota(R(700, 1200)), MECb + .30 + .08 * k + R(0, .03), -15, -.4) for k in range(3)]
CC0, CC1, CC2 = v('CC0_b', w(4, 'hamaca') - .34), v('CC1_b', w(4, 'hamaca') + .02), v('CC2_b', w(4, 'aquí') - .10); toc(coco(470), BOMb + .77, -12, .4, n='se le cae también el otro coco'); pon(cap(chirr(.20, 70, 48, ((560, .012, 1), (1150, .008, .5))) * .5, hojas(.26) * .7), CC0 - .06, -15, .5, n='un coco se suelta de la palmera'); toc(cap(coco(455), bar(260, 150, .07, .018) * .5, tarde(coco(610) * .25, .07)), CC1, -1, .5, n='TOC: el coco, en la visera del ayudante'); toc(cap(golpazo(230) * .7, rui(.03, 700, 4200, .0005, .008) * .8), CC2, -5, .4, n='¡zas!, el general lo caza al vuelo')
pasa([(CA4 - .50, -300, 60, 9.), (CA4 - .25, 250, 160, 7.6), (CA4, 690, 350, 7.3)], -13, 150, n='una botella grande cruza el cielo por detrás', fin=.05); pon(hojas(.55), CA4 - .03, -7, .5, n='pega en la copa de una palmera'); p('clinc_palmera_1', CA4, -5, pan=.5, nota='lejos, entre las hojas')
toc(coco(520), NADb + .06, -8, -.3, n='brinda con el coco'); [toc(gota(R(700, 1200)), NADb + .28 + .07 * k + R(0, .03), -14, -.3) for k in range(3)]
q = CLIb - .03 - (SILb + .04); p('silbido_botella_3', SILb + .04, 3, CLIb - .03, fs=.05, vel=3.4 / q, bus='SOP', nota='¿una bomba?: baja hasta el clinc'); pon(chof(.22), SILb + .07, -8, -.1, n='escupe el sorbo')
toc(coco(330), BOMb + .46, -5, -.3, n='se le cae el coco'); toc(coco(365), BOMb + .80, -12, -.25); pon(cap(frota(.10), tarde(golpazo(260) * .3, .05)), BOMb + .58, -15, -.5, n='y al otro el abanico'); p('hamaca_1', SALb - .05, 6, nota='salta de la hamaca'); pon(barrido(.5, 250, 2000), SALb + .02, -11, n='la hamaca da la vuelta'); toc(cap(bota(), golpazo()), v('ATE_b', SALb + .46), -6, n='cae detrás')
for k, (_, _, K, *_x) in enumerate(v('MATA_b', [])): pon(hojas(.40), K[0][0] - .02, -8, max(-.8, min(.8, K[0][1] / 2.4)), n='' if k else 'brotan de las matas'); toc(bota(110 + 9 * k), K[1][0], -13, max(-.8, min(.8, K[1][1] / 2.4)))
if hasattr(V, 'BID_b'): K = V.BID_b[2]; toc(cap(mod(118, HIERRO, .5, .10, .7), rui(.05, 300, 2500, .001, .012) * .6), K[0][0] + .06, -5, -.3, n='uno sale de un bidón'); toc(mod(104, HIERRO, .6, .12, .7), K[0][0] + .36, -10, -.5, n='que vuelca')
T00 = min([q[2][0][0] for q in v('AVA_b', [])] + [T0b]); p('corren_300', T00, 3, PILb - .02, fe=.30, fs=.06, cur=[(T00, -6), (T0b + .8, 0), (PILb - .3, 3)], nota='trescientos'); toc(cap(hierro(150, .6, .10), golpazo(110) * .6), T0b + .62 + .13, -7, .1, n='las puertas del búnker se abren de golpe')
toc(golpazo(135), TROb + .05, -5, .3, n='uno tropieza'); toc(golpazo(120), TROb + .37, -8, .1, n='y entra rodando')
toc(cap(golpazo(105), tarde(golpazo(140) * .7, .05), tarde(frota(.3) * .5, .01)), PILb - .05, 0, n='amontonados: golpe blando'); p('apretujon', PILb + .02, 4, PILb + .44, .98, fe=.02, fs=.06, nota='como sardinas; después, silencio')
T1B = v('T1B_b', (.34, .20, .13)); clinc(1, CLIb, T1B, 7, .1, nota='¡y era una botella!')
sb = CLIb + sum(T1B); n_ = int(.55 * SR); rueda = nor(filt(B.bl(n_), 1700, 5200, 2)) * (.45 + .55 * np.abs(B.lento(n_, 16))) * np.linspace(1, 0, n_) ** 1.2; pon(rueda, sb, -21, .05, n='y rueda'); toc(vidrio(1500, .05, .2), sb + .52, -15, .1, n='hasta la bota del general'); pon(rui(.45, 300, 2200, .12, .15), v('SU_b', CLIb + .66), -20, n='suspiran (solo aire)'); pon(frota(.35), v('SU_b', CLIb + .66) + .12, -24)
for k, u in enumerate((.05, .5, .95)): toc(B.paso(True), mc(v('GEN_b', w(6, 'general')), w(6, 'ríe') - .12, u), -11, .1, n='' if k else 'pasos del general')
COGb, RI0, RI1, TIR6, AQ6, NA6 = v('COGE_b', w(6, 'ríe') + .1), *V.RISAS[0], w(6, 'tiran'), v('AQ6_b', w(6, 'aquí')), w(6, 'nadie'); toc(vidrio(1900, .10, .4), COGb, -11, .2, n='coge la botella'); pon(risas(RI1 - RI0 + .2, 7), RI0 + .15, -1, n='risas de fondo con la del general')
q = AQ6 - .07 - (TIR6 + .42); z = risas(q, 6, True)[:int(q * SR)].copy(); z[-int(.012 * SR):] *= np.linspace(1, 0, int(.012 * SR))[:, None]; pon(z, TIR6 + .42, 1, n='los de atrás se ríen sin ganas… y PARAN de golpe'); toc(vidrio(1750, .07, .3), w(6, 'ciegas') + .10, -16, .2, n='mira por la botella'); toc(bota(112), AQ6 + .28, -15, .15, n='pisotón: ¡aquí!'); pon(barrido(.22, 400, 2600), NA6 - .10, -16, .1); toc(vidrio(1620, .07, .3), NA6 + .06, -13, .1, n='brinda con la botella')
VUE, CAEb = v('VUE_b', []), v('CAE_b', []); S_ = [v('S1_b', w(7, 'silba')), v('S2_b', w(7, 'saben') + .24), v('S3_b', w(7, 'bomba'))]
for k, ((a, b, c, d), (c_, P_, _, T_)) in enumerate(zip(VUE, CAEb)):      # tres vueltas y media: silbido, carrera, golpe (1 y 4: montón; 2 y 3: portazo), clinc; cada vez más deprisa
    if k < 3: L = min(1.66, c_ - S_[k]); p('silbido_botella_2', c_ - L, 4, c_ + .005, 1.69 - L, fe=.03, fs=.02, bus='SOP', nota=f'vuelta {k + 1}')
    p('corren_300', a - .02, 1, b + .02, .7 + .8 * k, fe=.05, fs=.05)
    if k in (1, 2): p('puerta_hierro', b + .05, 3, b + .40, .86, fe=.001, fs=.15, bus='PUN', nota=f'portazo {k + 1}'); toc(cap(hierro(165 + 20 * k, .35, .06), frota(.12) * .4), c + .07, -10, n='y se abre de golpe')
    else: toc(cap(golpazo(110 + 15 * (k > 0)), tarde(golpazo(150) * .6, .04), frota(.2) * .4), b, -2 - 2 * (k > 0), n='amontonados')
    if k < 2: p('corren_300', c + .02, -6, min(d, S_[k + 1]), 2. + .5 * k, fe=.05, fs=.08)
    clinc((2, 3, 2, 3)[k], c_, T_, (5, 4, 4, 6)[k], max(-.6, min(.6, P_[0])), (2380, 2150, 2520, 1900)[k], nota=f'vuelta {k + 1}')
toc(cap(vidrio(1500, .07, .4), bar(300, 200, .05, .015) * .4), S_[0] + .20 + .883, -9, .3, n='la que suelta el general, al suelo')
if hasattr(V, 'MAS_b'): cristalitos([(a + R(-.006, .012), (.9 if k < 6 else R(.25, .75)), max(-.8, min(.8, P_[0]))) for k, (a, P_, _) in enumerate(V.MAS_b)], -7, n='y otras, al montón')
x_ = tt(.34); ron = filt(np.sign(np.sin(2 * pi * 62 * x_ * (1 + .08 * np.sin(2 * pi * 3 * x_)))) * .5 + B.bl(len(x_)) * .35, 220, 1100); pon(nor(ron) * np.sin(pi * x_ / .34) ** 1.2, ult(7) - .06, -13, -.3, n='uno ronca de pie')
# ================= C · OTRA VEZ EL AVIÓN (frase 8) · escenas111_a2.py =================
LL8, DEJ, DOR, TAM, SOP2 = v('LL8_a', T3 + .56), v('DEJ_a', w(8, 'dejar')), v('DOR_a', w(8, 'dormir')), v('TAM_a', w(8, 'también')), v('SOP_a2', ult(8) + .22)
pon(cohete(LL8 - T3), T3 - .03, -3, n='la cámara sale disparada hacia arriba'); TEL = v('TEL_b', T3 - .21); pon(ap(filt(hojas(.42), None, 5200), 30), TEL + .08, -10, n='las hojas tapan el cuadro: roce suave'); pon(hojas(.26), T3 + .06, -10, n='y se apartan')
for d_, pa, e in ((.17, -.6, -9), (.29, .6, -8), (.40, -.4, -5)): toc(barrido(.17, 220, 3600, .55), T3 + d_ - .02, e, pa, n='' if d_ > .2 else 'botellas que caen y rozan')
cristalitos([(T3 + .15 + R(0, .36), R(.2, .9), R(-.8, .8)) for _ in range(16)], -9); p('viento', T3 - .02, 3, T4 + .05, 1.5, bus='AMB', fe=.05, fs=.1, cur=[(T3, 6), (LL8 - .03, 8), (LL8 + .02, -6)])
p('motor_fuera', T3 + .22, 3, LL8 + .03, 2., bus='AMB', fe=.15, fs=.03, cur=[(T3 + .22, -8), (LL8, 5)]); p('motor_dentro', LL8 - .02, 3, T4 + .03, 2., bus='AMB', fe=.03, fs=.05, cur=[(TAM - .02, 0), (TAM + .12, -9), (SOP2 - .05, -9), (SOP2 + .05, 0)])
for k, t in enumerate(v('BA3_a', [])): bache(t, (-8, -14, -11)[k % 3], n='' if k else 'bache al entrar')
p('soplo_afinado', LL8 + .01, 4, DOR - .01, .10, fs=.03, vel=.84, bus='SOP', nota='soplando, grave'); toc(burbuja(430, 2.2, .06, .02), DOR, -9, -.1, n='pop: se la quita de la boca'); pasos(LL8 + .02, DEJ + .40, 4, -15, .4)
p('soplo_afinado', SOP2 + .02, 6, T4 + .04, .03, fs=.03, vel=.84, bus='SOP', nota='y vuelve a soplar, hasta el cambio de plano')
TP = (math.ceil(T4 * 30 - 1e-6) + 1) / 30; K = [(TP + f / 30, x, y, z) for f, x, y, z in ((-4, 610, -2400, .62), (-2, 560, -560, .36), (0, 540, 1130, .30), (1, 540, 1330, .55), (2, 545, 1190, 1.1), (3, 548, 1050, 2.0), (5, 550, 980, 5.2))]; pasa(K, -5, 265, n='FIUUU: la botella pegada a la cámara')      # tapon3_c
d_ = .26; x_ = tt(d_); ph_ = 2 * pi * np.cumsum(en([(0, 1500), (.12, 1420), (d_, 860)], x_)) / SR; pon(ap((np.sin(ph_) + .35 * np.sin(2.76 * ph_)) * np.sin(pi * np.clip(x_ / d_, 0, 1)) ** 1.5 * (.7 + .3 * np.abs(B.lento(len(x_), 30))), 8), TP - .12, -15, bus='SOP', n='el cristal canta al pasar')
# ================= D · A OSCURAS (frase 9) · escenas111_c.py =================
G = [v('G1_c', w(9, 'estampan') + .13), v('G2_c', w(9, 'contra') + .1), v('G3_c', w(9, 'palmeras') + .1)]; E6, GENc, SILc = v('T_E6_c', w(9, 'así') - .1), v('GEN_c', w(9, 'general')), v('SIL_c', w(10, 'silba')); PAR = v('T_CON_c', PAR); SUB = v('T_SUB_c', w(10, 'corren') + .24)
pon(zambullida(.50, .55), T4 - .02, -4, n='picado a oscuras'); pon(hojas(.4), T4 + .24, -7, n='entre las hojas'); p('selva_noche', T4 + .1, 2, SUB + .5, 4., bus='AMB', fe=.3, fs=.35)
p('corren_300', T4 + .13, -1, G[2] + .05, 2., fe=.15, fs=.2, nota='corren a ciegas')
for k, (n, t, pa, x) in enumerate((('golpe_palmera_1', G[0], .25, 5), ('golpe_palmera_2', G[1], 0, 5), ('golpe_palmera_4', G[2], -.2, 8))):
    p(n, t, x, pan=pa, bus='PUN', nota='¡PLAF!'); toc(cap(*[tarde(cap(mod(R(260, 620), MADERA, .09, .022), rui(.03, 900, 6000, .0004, .008) * .6) * R(.4, 1), q) for q in (0, .06, .15)]), t + .09, -13, pa); pon(hojas(.5), t + .10, -13, pa)
    TO = v('TOC_c', [g + .4 for g in G])[k]; toc(cap(coco((430, 480, 395)[k]), hierro((620, 700, 560)[k], .16, .025) * .35), TO, -6, pa, n='coco en el casco: tonc'); k < 2 and toc(coco(300 + 25 * k), t + .84, -16, pa)
pon(cap(chirr(.60, 60, 34, ((420, .014, 1), (880, .009, .5))) * .6, frota(.6) * .5), G[2] + .24, -14, -.2, n='resbala tronco abajo')
pon(barrido(.35, 250, 2200), E6 - .05, -12, n='la cámara pasa entre las palmeras'); d_ = GENc + .10 - (E6 - .22); x_ = tt(d_); pon(ap(nor(filt(B.bl(len(x_)), 90, 620) * (.6 + .4 * np.abs(B.lento(len(x_), 14)))) * np.linspace(.25, 1, len(x_)), 30), E6 - .22, -12, -.3, n='ruedas del carro'); toc(cap(mod(240, MADERA, .22, .04), golpazo(150) * .5), GENc + .08, -7, -.3, n='el carro frena'); cristalitos([(GENc + .09 + R(0, .28), R(.2, .8), R(-.6, .1)) for _ in range(9)], -13)
pon(frup(GENc + .30 - E6, 160, 1800), E6 + .05, -14)
for k, n_ in enumerate((1, 5, 11, 20)): p(f'farol_{k % 3 + 1}', E6 - .02 + ((n_ - .5) / 22) ** (1 / 1.2) * (GENc + .32 - E6), -1 - k, pan=-.45 + .1 * k, nota='' if k else 'los faroles del carro se van encendiendo')
if hasattr(V, 'sale_c'):
    NF = V.NF_c
    for k in range(NF): toc(cap(mod((1180, 1320, 1050)[k % 3], HIERRO, .10, .018, .5) * .6, golpazo(230) * .25), V.sale_c(k), -15 - 2 * (k % 2), -.3, n='' if k else 'sale un farol cada vez')
    for j in range(NF): t = V.tuyo_c(j); toc(vidrio(R(1500, 2300), .05, .2), t, -15, -.3 + 1.0 * j / NF, n='' if j < NF - 1 else 'cada uno coge el suyo'); pon(frup(.22, 200, 2000), t, -17)
    pon(rui(.34, 300, 1900, .08, .12), V.T_ROB_c + .30, -15, .6, n='al último no le llega: suspiro'); t = V.sale_c(NF - 1) + .22; toc(vidrio(1750, .08, .3), t, -10, -.2, n='el general saca el suyo'); p('farol_1', t + .03, 2, pan=-.2); pon(risas(.35, 4, True), V.T_CAR_c + .04, -3, n='risitas')
# ================= D · LA BOTELLA, LA ESTAMPIDA Y EL MOMENTO ESPECIAL (frases 10-11) =================
CLA, ECH, PORT, ABJ, ATEc, ULT = v('T_CLA_c', w(10, 'botella') + .36), v('T_ECH_c', w(10, 'corren') - .24), v('T_POR_c', BUM - .28), v('T_ABJ_c', PAR + .13), v('T_ATE_c', PAR + .54), v('T_ULT_c', BUM - .44); L1, L2, TW, BOMc = v('T_L1_c', w(10, 'todos') + .3), v('T_L2_c', w(10, 'todos') + .46), v('T_W_c', w(10, 'y') - .14), v('T_BOM_c', w(10, 'cae'))
q = CLA - SILc; p('silbido_botella_1', SILc, 5, CLA + .005, 2.39 - q, fe=.06, fs=.02, bus='SOP', nota='la de siempre'); pon(cap(frota(.14), tarde(frota(.12), .05)), SILc + .11, -14, n='respingo'); clinc(3, CLA, (.24, .16, .10), 4, -.1, 1790, nota='pequeño y ridículo')
p('corren_300', ECH, 3, SUB + .55, fe=.05, fs=.40, cur=[(ECH, 0), (SUB, 3), (SUB + .5, -12)], nota='estampida'); cristalitos([(ECH + .03 + R(0, .62), R(.15, .8), R(-.8, .8)) for _ in range(22)], -12, n='faroles que tintinean')
pon(cohete(.60), SUB - .05, -8, n='la cámara sube detrás de la chispa'); p('viento', SUB + .1, -1, PAR, 2., bus='AMB', fe=.4, fs=.012); p('motor_fuera', SUB + .3, -1, PAR, bus='AMB', fe=.5, fs=.012)
seve = lambda x: (math.floor(x * 30 + 1e-6) + 1) / 30      # primer fotograma en que se ve algo que nace en x (en x mismo aún vale 0)
p('farol_1', seve(L1) - .03, 7, pan=-.5, bus='PUN', nota='la PRIMERA lucecita'); p('farol_2', seve(L2) - .03, 6, pan=.5, bus='PUN', nota='la segunda')
GENTE = V.gente_c(V.c2_c(TW + .1), lambda q: TW + .40 * (.88 * q['u'] + .12 * q['e']), (TW + .75, PAR - .05), 6) if hasattr(V, 'gente_c') else []      # los mismos trescientos que corren en la pantalla (escenas111_c.py)
ladoC = lambda x, z, k: float(np.clip(V.pr(V.c2_c(k), (x, 0, z))[0] / 540 - 1, -1, 1)) * .85
OLA = [(q['t0'], R(.2, 1), ladoC(q['x'], q['z'], TW)) for q in GENTE] or [(TW, 1, 0)]
TQ = np.linspace(TW + .1, PAR, 24); CAR = [sum(1 / (1 + 2.5 * (1 - V.lin(q['sale'], q['ll'], x))) for q in GENTE if q['sale'] < x < q['ll'] + .12) for x in TQ] if GENTE else [1] * 24; CARRERA = [(float(x), max(-16., 10 * math.log10(c / max(CAR) + 1e-3))) for x, c in zip(TQ, CAR)]      # cuántos van corriendo y lo juntos que van
cristalitos(OLA, -8, n='la OLA: trescientos faroles, uno por uno', f=(1000, 2900)); pon(frup(.75), TW, 0, bus='PUN', n='frrrup')
p('faroles_cascada', TW + .30, 2, PAR, 3.95 - (PAR - TW - .30), fe=.25, fs=.012, nota='los ríos de luz se juntan'); p('corren_300', TW + .25, -3, PAR, 1., fe=.25, fs=.012, hi=2600, cur=CARRERA, nota='la carrera: pasitos a cientos'); cristalitos([(q['ll'] - R(0, .25), R(.1, .6), R(-.3, .3)) for q in GENTE if q['ll'] < PAR - .03][::3], -13, n='los farolillos se juntan en la puerta')
p('silbido_bomba', PAR - 2.395, 4, PAR, bus='SOP', fe=.9, fs=.012, nota='la misma curva, dos semitonos más grave')
K = [(BOMc + a, x, y, z) for a, x, y, z in ((0, 1420, -1300, 1.25), (.08, 1080, -160, 1.5), (.18, 860, 420, 2.1), (.32, 740, 430, 3.2))]; pasa(K, 0, 92, n='LA BOMBA entra rozando'); toc(mod(138, HIERRO, .5, .12), BOMc + .07, -9, .5)
# --- «clinc»: se para todo, de verdad. Lo poco que suena hasta el ¡BUM! va por su pista (BOM)
p('silencio_tenso', PAR + .10, -4, PORT - .02, bus='BOM', fe=.08, fs=.05); pon(barrido(.20, 250, 1800, .6), ABJ, -19, bus='BOM', n='latigazo hasta la puerta')
for k, (d_, e) in enumerate(((-.20, -25), (-.03, -24), (.10, -22))): pon(golpazo((150, 165, 125)[k]), ULT + d_, e, .2, bus='BOM', n='' if k else 'entra el último, a empujones')
pon(filt(pof(), None, 900), v('T_SUE_c', ULT - .08) + .22, -21, .1, bus='BOM', n='pof: el osito se queda en el umbral'); z = B.lee('puerta_hierro')[int(.855 * SR):int((.855 + BUM - .13 - PORT) * SR)].copy(); m_ = int(.09 * SR); z[-m_:] *= np.linspace(1, 0, m_)[:, None] ** 1.5; pon(ap(z, 1), PORT, -5, bus='BOM', n='PORTAZO… y nada')
pon(cap(rui(.06, 120, 5500, .0005, .022), golpazo(85) * 1.3), BUM, 2, bus='BOM', n='el chasquido del ¡BUM!'); p('bum', BUM, 9, C1 + .05, bus='BOM', fe=.001, fs=.10, cur=[(BUM + .40, 0), (BUM + .60, -6), (BUM + 1.6, -10)])
for d_, x, f0, n in ((.48, .6, 240, 'botella'), (.60, .5, 130, 'coco'), (.74, .6, 170, 'osito'), (.86, -.3, 300, 'despertador'), (.95, .3, 420, 'cepillo')):      # lo que nos tira la explosión
    a = BUM + .03 + d_; pasa([(a - .26, 540 + 300 * x, 900, 4.5), (a - .10, 540 + 600 * x, 850, 1.6), (a, 540 + 900 * x, 800, .5), (a + .05, 540 + 1600 * x, 700, .45)], -5, f0, n=n + ' volando', fin=.05)
toc(cap(*[tarde(mod(2350, (1, 1.5, 2.7), .05, .012) * .8, .034 * k) for k in range(4)]), BUM + .03 + .78, -11, -.3, n='¡ring!, el despertador')
p('tierra_cae', BUM + .45, 2, C1 + .03, fe=.05, fs=.05, cur=[(BUM + 1., 0), (BUM + 1.7, -7)], nota='llueve tierra'); JUS, PUE = v('JUS_c', w(11, 'Justo')), v('PUE_c', w(11, 'puerta'))
toc(cap(vidrio(900, .06, .3) * .5, hierro(380, .2, .03) * .5, pof()), BUM + 1.24, -7, -.2, n='el farol se clava en el montón')
for t, f0, pa, e in ((JUS + .36, 105, -.2, -3), (JUS + .62, 130, .3, -3), (JUS + .84, 160, .35, -9)): toc(cap(golpazo(f0), rui(.25, 200, 2200, .004, .07) * .4), t, e, pa, n='piedra contra la puerta' if e > -9 else '')
for k, (t, a) in enumerate(((JUS + .28, 120), (PUE - .02, 150), (PUE + .16, 105), (PUE + .34, 135))): pon(chirr(.17, a, a * 1.4, ((1150, .008, 1), (2100, .005, .5))), t, -13, -.1, n='' if k else 'el volante se menea y no abre')
toc(pof(), PUE + .32, -5, .3, n='y el osito, sentado'); USADOS |= {'puerta_tapada', 'golpe_palmera_3', 'puerta_hierro'}
# ================= E · EL PORQUÉ (frases 12-13) · escenas111_a2.py =================
V12, ARR, TOD, NEG, HAS, TRE, FAR, MIS, JUN = v('V12_a', ini(12)), v('ARR_a', w(12, 'arriba')), v('TOD_a', w(12, 'todo')), v('NEG_a', w(12, 'negro')), v('HAS_a', w(12, 'hasta')), v('TRE_a', w(12, 'trescientos')), v('FAR_a', w(12, 'faroles')), v('MIS_a', w(12, 'mismo')), v('JUN_a2', w(12, 'sitio') + .16)
SU0, SU1, ENC, BAJ, PAT, AES, BU2 = v('SUB0_a2', ult(12) - .06), v('SUB1_a2', ini(13) + .34), v('ENC_a', w(13, 'encontraba')), v('BAJ_a', w(13, 'escondite') + .16), v('PAT_a', w(13, 'mandó') + .10), v('AES_a', w(13, 'esconderse')), v('BUM_a2', C2 - .28); DE5 = SU0 + .17
p('motor_fuera', C1, 2, DE5 + .03, 3., bus='AMB', fe=.01, fs=.05, cur=[(C1, 0), (NEG, 0), (NEG + .3, -7), (HAS + .2, -6), (TRE + .3, 0)]); p('viento', C1, 2, C2, 3., bus='AMB', fe=.01, fs=.02, cur=[(C1, 4), (NEG, 3), (NEG + .3, -7), (HAS, -7), (TRE + .3, 2), (DE5, 4), (DE5 + .05, -5)]); p('motor_dentro', DE5, 3, C2, 1., bus='AMB', fe=.04, fs=.02)
for k, t in enumerate((V12 + .42, ARR + .10, TOD + .22)): pon(cap(chirr(.26, 46, 30, ((520, .016, 1), (1240, .010, .5))), tarde(cadena(4) * .5, .03)), t - .06, -12, (-.4, .4, -.3)[k], n='' if k else 'se asoma: cruje la cadena')
pon(rui(.40, 300, 2000, .06, .13), NEG + .08, -12, n='resoplido'); toc(cap(mod(1650, HIERRO, .07, .012, .5), rui(.015, 2000, 9000, .0003, .003) * .5), HAS + .03, -7, .1, n='clic: UNA lucecita'); p('farol_3', HAS + .03, -2, pan=.1); toc(cap(cadena(4) * .4, golpazo(130) * .6), HAS + .32, -12, -.1, n='respingo')
cristalitos([(TRE - .12 + .62 * (.25 * q['e'] + .75 * q['u']), R(.2, 1), .8 * math.cos(q['a']) * q['u']) for q in v('CAM_a2', [])] or [(TRE, 1, 0)], -11, n='se encienden trescientas', f=(1000, 2700)); pon(frup(.8, 160, 1500), TRE - .10, -12)
p('corren_300', FAR - .02, -3, JUN, fe=.15, fs=.012, hi=1700, cur=[(FAR, -11), (MIS, -2), (JUN, 3)], nota='tropel lejano que se junta'); q = JUN - FAR; cristalitos([(FAR + q * R(0, 1) ** .6, R(.15, .7), R(-.5, .5) * .6) for _ in range(46)], -14)
toc(cap(golpazo(125), tarde(golpazo(155) * .7, .09)), JUN, -7, n='apretujón: pum-pum'); pon(barrido(.16, 400, 3000), MIS + .03, -15, -.5, n='señala')
d_ = SU1 - SU0; x_ = tt(d_); pon(ap(nor(filt(np.sign(np.sin(2 * pi * np.cumsum(96 * (1 + .25 * np.sin(pi * x_ / d_))) / SR)), 150, 900)) * .5 + nor(filt(B.bl(len(x_)), 300, 1500)) * .25, 40), SU0, -12, n='el torno sube la bomba')
for _ in range(11): pon(cadena(3), SU0 + R(0, d_ - .15), -17 + R(-3, 2), R(-.3, .3))
pasos(DE5 + .02, ENC + .22, 4, -14, .4); toc(cap(hierro(200, .4, .06), golpazo(130) * .5), SU1, -5, n='clonc: arriba'); pon(frota(.2), ENC - .02, -14, -.2, n='se encoge de hombros')
pon(cadena(6), BAJ, -12, n='salta de la bomba'); toc(bota(108), BAJ + .34, -6, -.2, n='cae con los dos pies'); pon(barrido(.16, 300, 2400), PAT - .14, -12); toc(cap(hierro(300, .5, .09), golpazo(130) * .7, tarde(hierro(520, .15, .02) * .5, .035), tarde(hierro(450, .15, .02) * .45, .10)), PAT, -1, n='PATADITA: y se sueltan los enganches')
pon(cap(barrido(.22, 600, 5200, .4), tarde(cadena(7) * .7, .02)), PAT + .03, -10, n='los cables se recogen'); p('silbido_bomba', PAT + .05, 6, PAT + .68, .75, fe=.03, fs=.20, bus='SOP', cur=[(PAT + .05, 0), (PAT + .68, -16)], nota='se aleja')
toc(vidrio(1850, .07, .35), AES + .10, -11, .3, n='le quita la botella'); p('soplo_afinado', AES + .28, 5, C2 + .003, .02, fs=.01, vel=1.19, bus='SOP', pan=.3, nota='y la sopla él, tan tranquilo')
z = filt(B.lee('bum')[:int((C2 + .05 - BU2) * SR)], 60, 520); z[-int(.05 * SR):] *= np.linspace(1, 0, int(.05 * SR))[:, None]; pon(ap(nor(z), 2), BU2, 0, bus='PUN', n='FOGONAZO lejano: bum sordo'); pon(zambullida(.30, .4), BU2 + .05, -14); cristalitos([(BU2 + .06 + R(0, .15), R(.3, 1), R(-.6, .6)) for _ in range(8)], -14); toc(caja(), BU2 + .06, -13, .3, n='botecito del avión')
# ================= F · DENTRO (frases 14-15) · escenas111_c.py =================
LU = [v(f'LU{k}_c', x) for k, x in ((1, C2 + .22), (2, C2 + .64), (3, C2 + 1.0))]; APA = v('T_APA_c', ult(15) + .2); PRE, VEN, SAC, MI, AQ, NADc = v('PRE_c', w(14, 'pregunta')), v('VEN_c', w(14, 'vendrán')), v('SAC_c', w(14, 'sacarlos')), v('MI_c', ini(15)), v('AQ_c', w(15, 'aquí')), v('NAD_c', w(15, 'nadie')); TEM = v('TEM_c', [w(14, 'cuándo') + .05, NADc - .07])
for a, b, d_ in ((C2, C2 + 2.75, 0), (C2 + 2.6, C2 + 4.9, 3.65), (C2 + 4.75, TOT + .2, .25)): p('eco_bunker', a, 3, b, d_, fe=.02 if a == C2 else .15, fs=.15, bus='AMB')
for d_, e in ((.02, -13), (.10, -16)): pon(ap(rui(.30, 350, 1700, .12, .10), 8), C2 + d_, e, (-.4, .5)[d_ > .05], n='' if d_ > .05 else 'respiran, apretados')
for k, (t, pa) in enumerate(zip(LU, (-.35, .1, .4))): p(f'farol_{k + 1}', t, 4, pan=pa, nota='fup')
p('apretujon', LU[2] - .05, -9, LU[2] + .55, .1, fe=.1, fs=.2, hi=1800, nota='como sardinas')
for k in (0, 1): toc(cap(golpazo(190), bar(320, 200, .05, .012) * .5), PRE + .155 + .15 * k, -7 - k, -.3, n='' if k else 'nudillos en el techo: toc, toc')
for k, t in enumerate((VEN, SAC - .04, SAC + .30)): toc(filt(golpazo(140), None, 900), t, -11, -.3, n='' if k else 'el puño contra el techo')
toc(filt(golpazo(95), None, 600), TEM[0], -7, n='tiembla el techo'); p('tierra_cae', TEM[0] + .02, -2, TEM[0] + 1.0, .5, fe=.05, fs=.4, hi=3200, nota='polvo y piedrecitas')
d_ = NADc - .05 - MI; x_ = tt(d_); z = nor(filt(B.bl(len(x_)), 2200, 6500)) * np.clip(.15 + B.lento(len(x_), 9), 0, 1)
for a, b in ((.24, .46), (.72, AQ - .1 - MI), (v('ENC_c', AQ + .5) - MI, v('ENC_c', AQ + .5) + .28 - MI)): z[int(a * SR):int(b * SR)] *= .05
pon(ap(z, 10), MI, -20, .3, n='el lápiz en la libreta'); pasos(MI + .12, AQ - .05, 3, -18, .3); pasos(AQ + .1, NADc, 3, -18, .2)
pon(rui(.36, 1500, 6500, .10, .16), TEM[1] + .12, -9, -.2, n='chorrito de tierra: fssss'); toc(cap(pof(), coco(240) * .3), TEM[1] + .46, -3, -.2, n='plof, en el salacot')
pon(ap(filt(np.sign(np.sin(2 * pi * 120 * tt(.07))), 400, 2600) * .5, 3), APA - .14, -17, -.3, n='bzz'); pon(soplido(), APA - .01, -11, -.2, n='puf: se apaga'); clinc(2, APA + .15, (.12, .08), -2, -.3, 2050, 'lejano', hi=4200)
# ================= MÚSICA =================
COR = PAR - 3.855; B.rng = np.random.default_rng(5); y = B.lee('musica_base'); USADOS |= {'musica_base', 'musica_corte'}; BAR = len(y) / 8
def base(a, b, desde, nb, db, fe=.01, fs=.03, hi=None):      # nb compases justos entre a y b, empezando en el compás «desde» (como mucho un 3 % más lento o más rápido)
    k = nb * BAR / ((b - a) * SR); assert .96 < k < 1.04, k; q = (desde * BAR + np.arange(int((b - a + fs) * SR)) * k) % len(y); i = q.astype(int); u = (q - i)[:, None]; z = y[i] * (1 - u) + y[(i + 1) % len(y)] * u
    z = filt(z, None, hi) if hi else z; z[:int(fe * SR)] *= np.linspace(0, 1, int(fe * SR))[:, None]; z[-int(fs * SR):] *= np.linspace(1, 0, int(fs * SR))[:, None]; return z * g_(db)
nb = round(COR * SR / BAR); pon(base(0, COR, (4 - nb) % 4, nb, 0), 0, B.S['musica_base'][3] + 10, bus='MUS', n=f'MÚSICA musica_base, {nb} compases, desde el fotograma 0'); pon(B.lee('musica_corte'), COR, B.S['musica_corte'][3] + 6, bus='MUS', n='MÚSICA musica_corte, se para en seco en «clinc»')
FIN = f_(15, 'nadie') + .02; z = base(C1, FIN, 1, 7, 0, fs=.35); j = int((C2 - C1) * SR); sorda = filt(z, None, 900) * 1.5; x = np.clip((np.arange(len(z)) - j) / (.02 * SR), 0, 1)[:, None]; pon(z * (1 - x) + sorda * x, C1, B.S['musica_base'][3] + 7, bus='MUS', n='MÚSICA musica_base baja (y sorda dentro del búnker); acaba con «nadie»')
faltan = [n for n in B.S if n not in USADOS]
# ================= MEZCLA =================
def calla(X, a, b, f=.012): i, j, n = int(a * SR), int(b * SR), int(f * SR); X[i:j] = 0; X[i - n:i] *= np.linspace(1, 0, n)[:, None]
for X in (FX, MUS, AMB, PUN, SOP): calla(X, PAR, BUM)      # el silencio, de verdad
for b in BUS: BUS[b] = BUS[b][:N]
FX, AMB, MUS, BOM, PUN, SOP = [BUS[b] * g_(6) for b in ('FX', 'AMB', 'MUS', 'BOM', 'PUN', 'SOP')]
def tono(x):      # pensado para el altavoz del móvil, como en el 110: menos bombo y más chasquido
    m = B.rapido(len(x) + 6000); s = 1j * np.fft.rfftfreq(m, 1 / SR); h2 = lambda c: (s / c) ** 2 / ((s / c) ** 2 + 1.41421 * s / c + 1); G = h2(28) * (1 - .38 / (1 + s / 95) + .55 * (s / 2200) / (1 + s / 2200)); return np.fft.irfft(np.fft.rfft(x, m, axis=0) * G[:, None], m, axis=0)[:len(x)]
CRUDO = PUN + SOP
FX, AMB, MUS, BOM, PUN, SOP = map(tono, (FX, AMB, MUS, BOM, PUN, SOP)); HO = SR // 200; M = N // HO + 1; tq = np.arange(M) * HO / SR      # curvas cada 5 ms
def rms(x, v=.06): c = np.concatenate([[0], np.cumsum((x ** 2).mean(1) if x.ndim == 2 else x ** 2)]); i = np.arange(M) * HO; k = int(v * SR / 2); a, b = np.clip(i - k, 0, N), np.clip(i + k, 0, N); return np.sqrt((c[b] - c[a]) / np.maximum(1, b - a) + 1e-14)
def ven(x, a, b, fn): L = [np.roll(x, k) for k in range(-a, b + 1)]; return fn(np.stack(L), axis=0)      # ventana: a pasos hacia delante, b hacia atrás
def suave(x, sube, baja):      # baja deprisa, vuelve más despacio (s)
    o = []; z = x[0]; ka, kb = 1 - math.exp(-.005 / baja), 1 - math.exp(-.005 / sube)
    for v in x.tolist(): z += (v - z) * (ka if v < z else kb); o.append(z)
    return np.array(o)
al = lambda c: np.interp(np.arange(N), np.arange(M) * HO, c)[:, None]; voz = None
if not os.environ.get('SINVOZ'):
    import wave as W_; W = W_.open(os.path.join(H, '../audio/voz111.wav')); assert W.getframerate() == SR and W.getnchannels() == 1; voz = np.frombuffer(W.readframes(W.getnframes()), '<i2') / 32768; assert len(voz) <= N, 'la voz no cabe'
    voz = np.pad(voz, (0, N - len(voz))); rv = math.sqrt((voz[np.abs(voz) > .01] ** 2).mean()); VOZ = np.repeat((voz / rv * .20)[:, None], 2, 1)      # su voz TAL CUAL: solo volumen, sin ecualizar ni redondear picos (norma del usuario)
    ev = rms(VOZ, .03); hab = (ev > ev.max() * .03).astype(float); hab = ven(hab, 10, 8, np.max); hs = 1 - suave(1 - hab, .07, .012)      # se aparta 50 ms antes y vuelve en cuanto calla
    FX *= al(1 - .45 * hs); MUS *= al(1 - .35 * hs); AMB *= al(1 - .40 * hs)
    vb = lambda X: filt(X, 300, 4000); VB = vb(VOZ); rm = lambda X, a, b: math.sqrt((X[int(a * SR):int(b * SR)] ** 2).mean() + 1e-14)
    def techo_(X):      # nivel de CADA palabra (o de su frase −5 dB, si la palabra es un susurro); la risa de la voz también cuenta
        te = np.full(M, 9.)
        for a, b, _, l in V.WORDS: k = (tq >= a - .05) & (tq <= b + .03); te[k] = np.minimum(te[k], max(rm(X, a, b), rm(X, V.T0[l], ult(l + 1)) * g_(-5)))
        te = np.where(hab > 0, te, 9.); k = (ev > ev.max() * .03) & (te > 8); te[k] = rm(X, .04, 64) * g_(-2); return te
    TE, TB = techo_(VOZ), techo_(VB)
    nivel = math.sqrt((VOZ[np.repeat(hab, HO)[:N] > 0] ** 2).mean()) if len(np.repeat(hab, HO)) >= N else rm(VOZ, 0, TOT)
    def aparta(X, db, v=.06, libre=None, tapa=None):      # db por debajo de la palabra, entero y en la banda de la voz (300–4000 Hz)
        g = np.minimum(1, np.minimum(TE * g_(-db) / rms(X, v), TB * g_(-db + 1) / rms(vb(X), v))); g = np.where(TE > 8, 1 if tapa is None else np.minimum(1, nivel * g_(tapa) / rms(X, .12)), g); g = g if libre is None else np.where(libre, 1, g); return al(np.clip(suave(ven(g, 8, 4, np.min), .06, .008), 0, 1))
    tras = tq > f_(11, 'BUM') + .2; L = filt(BOM, None, 150); D = BOM - L; BOM = L * al(1 - .55 * hs) + D * aparta(D, 12, libre=(tq > BUM - .01) & (tq < BUM + .050))      # la explosión: el chasquido entra 60 ms antes que la voz; mientras dice «¡BUM!» se apartan los medios y queda el golpe grave
    BOM *= aparta(BOM, 15.5, libre=~tras)      # en «Justo en la puerta» se aparta entera
    dF = np.where(tq < T1Ca, 20., 15.); VIA = (tq > CAI - .05) & (tq < ENTRA + .04); dF[VIA] = 11.5      # el viaje al barco, lo más vistoso del gancho: más cerca de la voz
    FX = FX * aparta(FX, dF, .25, tapa=1); dP = np.full(M, 14.)      # lo que se aparta cada golpe corto: los clincs son el chiste y su tono agudo no tapa la voz
    for c_, T_ in [(q[0], q[3]) for q in CAEb]: dP[(tq > c_ - .05) & (tq < c_ + sum(T_))] = 10
    dP[(tq > CLIb - .05) & (tq < CLIb + sum(T1B) + .15)] = 6
    dP[tq < T1Ca] = 9.8; dP[(tq > w(1, 'al') - .05) & (tq < f_(1, 'al') + .03)] = 12.8; dP[(tq > L1 - .05) & (tq < TW)] = 7; dP[(tq > CLA - .05) & (tq < CLA + .16)] = 5; dP[(tq > BOMc - .15) & (tq < BOMc + .4)] = 16; dP[(tq > SA1) & (tq < T2Ba + .3)] = 10; dP[(tq > BU2 - .02) & (tq < C2)] = 10; dP[(tq > HAS) & (tq < HAS + .2)] = 13      # los fius del gancho, la gota, el fogonazo y la primera luz
    dP[(tq > HIT - .04) & (tq < HIT + .14)] = 7; dP[(tq > CC1 - .04) & (tq < CC1 + .12)] = 8; PUN = PUN * aparta(PUN, dP, .36, tapa=np.where(abs(tq - TP) < .25, -3., 3.)); dS = np.full(M, 12.); dS[(tq > T1Ca) & (tq < BOCA + .02)] = 10; dS[(tq > OTRa + .28) & (tq < OTRa + .60)] = 3; SOP = SOP * aparta(SOP, dS, .12, tapa=-1)      # el gallo asoma en cuanto se apaga «otra»      # los golpes cortos se miden con ventana larga: asoman un instante sin tapar la palabra
    CAMA = MUS + AMB; c_ = aparta(CAMA, np.where(VIA, 18., 15.), .50); MUS, AMB = MUS * c_, AMB * c_
    for _ in range(3):      # último repaso: toda palabra queda al menos 9 dB por encima de lo demás, bajando SOLO lo demás (menos el «¡BUM!» y el «clinc», que son el golpe)
        gq = np.zeros(M); S_ = FX + PUN + SOP + MUS + AMB + BOM
        for a, b, s_, l in V.WORDS:
            if 'BUM' in s_ or (s_.startswith('clinc') and abs(a - CLIb) < .3): continue
            r_ = 20 * math.log10(rm(VOZ, a, b) / rm(S_, a, b)) - 9.4; k = (tq >= a - .01) & (tq <= b + .005); gq[k] = np.minimum(gq[k], r_)
        c_ = al(suave(ven(g_(gq), 3, 1, np.min), .03, .006)); FX, PUN, SOP, MUS, AMB, BOM = [X * c_ for X in (FX, PUN, SOP, MUS, AMB, BOM)]
else: VOZ = np.zeros((N, 2))
FX = FX + PUN + SOP; FON = FX + MUS + AMB + BOM; MZ = FON + VOZ
def lufs(x):      # BS.1770 con puertas
    q = np.concatenate([np.zeros((1, 2)), np.cumsum(B.K(x) ** 2, 0)]); n, s = int(.4 * SR), int(.1 * SR); i = np.arange(0, len(x) - n, s); z = ((q[i + n] - q[i]) / n).sum(1); l = -.691 + 10 * np.log10(z + 1e-12); u = -.691 + 10 * np.log10(z[l > -70].mean()) - 10; return -.691 + 10 * np.log10(z[(l > u) & (l > -70)].mean())
def pico4(x):      # pico real (4 muestras por cada una), por tramos de 32 muestras
    o = []
    for a in range(0, len(x), 1 << 17):
        y_ = x[max(0, a - 256):a + (1 << 17) + 256]; F = np.fft.rfft(y_, axis=0); z = np.abs(np.fft.irfft(F, len(y_) * 4, axis=0) * 4).max(1); i = min(a, 256) * 4; o.append(z[i:i + min(1 << 17, len(x) - a) * 4])
    o = np.concatenate(o); return np.pad(o, (0, -len(o) % 128)).reshape(-1, 128).max(1)
def limita(x, te=.80):      # limitador con vista por delante
    g = np.minimum(1, te / (pico4(x) + 1e-9)); g = ven(g, 7, 7, np.min); o = []; z = 1.
    for v in g.tolist(): z = v if v < z else z + (v - z) * .0074; o.append(z)
    o = np.array(o); o = np.minimum(o, ven(o, 3, 3, np.mean)); return x * np.interp(np.arange(len(x)), np.arange(len(o)) * 32 + 16, o)[:, None], o.min()
OBJ = -15. if voz is not None else -16.; gan = g_(OBJ - lufs(MZ)); blando = lambda x, k=.45, m=.95: np.where(np.abs(x) < k, x, np.sign(x) * (k + (m - k) * np.tanh((np.abs(x) - k) / (m - k))))
for _ in range(3): Y, lim = limita(blando(MZ * gan)); gan *= g_(OBJ - lufs(Y))
Y, lim = limita(blando(MZ * gan)); f = int(.004 * SR); Y[-f:] *= np.linspace(1, 0, f)[:, None]; Y[:96] *= np.linspace(0, 1, 96)[:, None]
with wave.open(OUT, 'wb') as o: o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(Y, -1, 1) * 32767).astype('<i2').tobytes())
EV.sort(); json.dump(EV, open(os.path.splitext(OUT)[0] + '.json', 'w'), ensure_ascii=False, indent=0)
dB = lambda x: 10 * math.log10((x ** 2).mean() + 1e-12); tr = lambda X, a, b: X[int(a * SR):int(b * SR)]
print(f'{"CON" if voz is not None else "SIN"} VOZ · {len(Y) / SR:.3f} s (TOT {TOT:.3f}) · {lufs(Y):.1f} LUFS · pico real {20 * math.log10(pico4(Y).max()):.1f} dB · el limitador quita como mucho {-20 * math.log10(lim):.1f} dB · {len(EV)} sonidos · del banco faltan {faltan}' + (f' · OJO, momentos que ya no existen: {AVISO}' if AVISO else ''))
if voz is not None:
    fr = lambda X, l: dB(np.concatenate([tr(X, a, b) for a, b, _, k in V.WORDS if k == l])); print('voz − fondo por frase, mientras habla:', ' '.join(f'{l + 1}:{fr(VOZ, l) - fr(FON, l):+.0f}' for l in range(15)))
    K_ = [(dB(tr(VOZ, a, b)) - dB(tr(FON, a, b)), s_, a) for a, b, s_, l in V.WORDS]; print('palabras por debajo de 10 dB:', [(f'{d:.1f}', s_, round(a, 2)) for d, s_, a in sorted(K_) if d < 10])
    FB = vb(FON); print('solo en la banda de la voz (300–4000 Hz), por frase:', ' '.join(f'{l + 1}:{fr(VB, l) - fr(FB, l):+.0f}' for l in range(15)), '· palabras por debajo de 10:', [(f'{d:.1f}', s_, a) for d, s_, a in sorted((dB(tr(VB, a, b)) - dB(tr(FB, a, b)), s_, round(a, 2)) for a, b, s_, l in V.WORDS) if d < 10], '· «¡BUM!»', f'{dB(tr(VB, BUM + .06, BUM + .5)) - dB(tr(FB, BUM + .06, BUM + .5)):+.0f}')
print(f'silencio {f_(10, "clinc") + .15:.2f}–{min(BUM, PORT) - .02:.2f}: {dB(tr(Y, f_(10, "clinc") + .15, min(BUM, PORT) - .02)):.0f} dB · el golpe {BUM:.2f}–{BUM + .1:.2f}: {dB(tr(Y, BUM, BUM + .1)):.0f} dB')
print('dB por medio segundo:', ' '.join(f'{dB(tr(Y, k / 2, k / 2 + .5)):.0f}' for k in range(int(TOT * 2))))
if os.environ.get('PISTAS'): np.savez(os.path.splitext(OUT)[0] + '_pistas.npz', **{k: (v * gan).astype(np.float32) for k, v in dict(fx=FX, mus=MUS, amb=AMB, bom=BOM, voz=VOZ, golpes=CRUDO).items()})
if 'lista' in sys.argv: [print(f'{a:6.2f}  {n}  {g}') for a, n, g in EV]
