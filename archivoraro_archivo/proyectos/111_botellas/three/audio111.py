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
FX, AMB, MUS, BOM, PUN = [np.zeros((NB, 2)) for _ in range(5)]; BUS = dict(FX=FX, AMB=AMB, MUS=MUS, BOM=BOM, PUN=PUN); EV = []; USADOS = set()
def pon(x, t, db=0., pan=0., bus='FX', n=''):
    x = x if x.ndim == 2 else np.repeat(x[:, None], 2, 1); i = int(round(t * SR)); x = x[max(0, -i):]; i = max(0, i); x = x[:NB - i]
    BUS[bus][i:i + len(x)] += x * g_(db) * np.array([math.sqrt((1 - pan) / 2), math.sqrt((1 + pan) / 2)]) * 1.414
    if n: EV.append((round(t, 3), n, round(db, 1)))
def p(n, t, ex=0, hasta=None, desde=0, fe=.004, fs=.03, pan=0, bus='FX', lo=None, hi=None, vel=1., nota=''):      # un sonido del banco, con el volumen que le toca (+ex dB)
    USADOS.add(n); y = B.lee(n); bucle = B.S[n][1]
    if vel != 1: q = np.arange(0, len(y) - 1, vel); y = np.stack([np.interp(q, np.arange(len(y)), y[:, c]) for c in (0, 1)], 1)
    if hasta is not None: L = int((hasta - t) * SR); y = np.tile(y, (math.ceil((desde * SR + L) / len(y)) + 1, 1)) if bucle else y; y = y[int(desde * SR):][:L]
    elif desde: y = y[int(desde * SR):]
    if lo or hi: y = filt(y, lo, hi)
    y = y.copy(); a, b = int(fe * SR), min(len(y), int(fs * SR)); y[:a] *= np.linspace(0, 1, a)[:, None]; y[-b:] *= np.linspace(1, 0, b)[:, None]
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
# ================= A · EL AVIÓN (frases 1-3) =================
p('chorro_botellas', 0, 5, nota='las seiscientas, con la imagen'); p('motor_fuera', 0, 2, v('TSU_a', 5.24) + .1, bus='AMB', fs=.5); p('viento', 0, 2, T2, bus='AMB', fs=.35)
pon(barrido(.9), .36, -12, n='la cámara cae con ellas'); p('silbido_botella_2', w(1, 'cerveza') - .1, 0, pan=-.2, nota='la botella que gira'); pon(gota(), w(1, 'vacías') + .02, -12, .1, n='última gota'); pon(gota(1050), f_(1, 'vacías') + .04, -10, .1)
pon(barrido(.95, pico=.45), v('T2B_a', ini(2) - .42), -9, n='la cámara sube disparada'); p('motor_dentro', v('TSU_a', 5.24) - .35, 3, v('CAE_a', 13.25) + .35, bus='AMB', fe=.4, fs=.4)
pon(palanca(), w(2, 'suelta') + .10, -6, -.25, n='suelta los mandos'); pon(tarde(caja(), .0), w(2, 'suelta') + .55, -9, .3, n='se ladea y resbalan las cajas')
for t, pa in ((f_(2, 'mandos') + .02, .4), (f_(2, 'mandos') + .14, -.3), (f_(2, 'barcos') + .02, .2), (w(2, 'basura') + .24, -.35), (f_(2, 'basura') + .06, .3)): pon(caja(), t, -9, pa)
for k, t in enumerate(v('BAC_a', [9.70, 10.02, 10.87, 11.42, 12.36, 12.91])): pon(cap(hierro(R(150, 190), .4, .07) * .6, golpazo(120) * .7), t + .24, -9, .05, n='' if k else 'la bomba bota en cada bache')
p('soplo_afinado', w(3, 'sopla') + .05, 3, w(3, 'otra') + .0, fs=.08, nota='nota limpia'); p('soplo_desafina', w(3, 'otra') + .07, 3, w(3, 'otra') + .64, .90, fe=.02, fs=.10, nota='el gallo')
LAN = v('LAN_a', w(3, 'desafina') + .02); pon(barrido(.28, 500, 5000), LAN - .06, -9, .3, n='la tira por encima del hombro'); p('silbido_botella_2', T2 + .10 - .90, 4, T2 + .10, .78, fe=.10, fs=.04, nota='la que se lleva la cámara abajo')
# ================= B · LA BASE (frases 4-7): atado a las variables de escenas111_b.py (si alguna desaparece, a su palabra) =================
pon(hojas(.6), T2 - .12, -8, n='atraviesa las hojas'); p('clinc_palmera_1', T2 + .12, -3, pan=.45, nota='lejos'); p('selva_noche', 13.6, 3, T3 + .15, bus='AMB', fe=.35, fs=.3)
for k in range(6): p(f'hamaca_{k % 2 + 1}', T2 + .43 + 1.15 * k - .45, 1 + (k > 1), pan=-.15)      # cruje en cada punta del vaivén (2,3 s)
NADb, BOMb, SALb, PILb, CLIb = v('NAD_b', w(4, 'nadie')), v('BOM_b', w(5, 'bomba')), v('SAL_b', w(5, 'bomba') + .1), v('PIL_b', w(5, 'búnker') + .22), v('CLI_b', w(5, 'clinc')); TREb = w(5, 'trescientos')
pon(ap(rui(.22, 700, 3800, .05, .06) * (.5 + .5 * np.abs(B.lento(int(round(.22 * SR)), 40)))), 15.15 - 14.03 + T2, -14, -.3, n='sorbo de coco'); pon(coco(520), NADb + .05, -9, -.3, n='brinda con el coco'); [pon(gota(R(700, 1200)), NADb + .25 + .07 * k, -15, -.3) for k in range(3)]
p('silbido_botella_3', CLIb - .04 - 3.4 / .93, 2, CLIb - .04, fs=.05, vel=.93, nota='¿una bomba?: baja hasta el clinc'); p('hamaca_1', SALb - .05, 4, nota='salta de la hamaca'); pon(golpazo(), v('ATE_b', SALb + .46), -8, n='cae detrás'); pon(coco(330), BOMb + .46, -6, -.3, n='se le cae el coco'); pon(coco(360), BOMb + .80, -12, -.3)
for k, d_ in enumerate((.02, .16, .34, .48, .72)): pon(hojas(.35), TREb + d_, -12, (-.5, .5, -.2, .3, .7)[k], n='' if k else 'brotan de las matas')
p('corren_300', SALb + .10, 2, PILb, fe=.25, fs=.12, nota='trescientos'); p('puerta_hierro', PILb - .46 - .40, 3, PILb - .05, .46, fe=.05, fs=.10, nota='la puerta, de golpe'); pon(golpazo(), PILb - .09, -4, n='todos contra la puerta'); p('apretujon', PILb + .28 - 1.95 + 1.1, 4, PILb + .46, 1.1, fe=.05, fs=.06, nota='como sardinas')
clinc(1, CLIb, (.27, .19, .13), 7, .1, nota='¡y era una botella!')
n_ = int(.55 * SR); rueda = nor(filt(B.bl(n_), 1700, 5200, 2)) * (.45 + .55 * np.abs(B.lento(n_, 16))) * np.linspace(1, 0, n_) ** 1.4; pon(rueda, CLIb + .60, -14, .05, n='y rueda hasta la puerta'); pon(rui(.42, 300, 2200, .10, .14), CLIb + .66, -17, n='suspiran (solo aire)')
for k in range(3): pon(B.paso(True), v('GEN_b', w(6, 'general')) + .2 * k, -12, .1, n='' if k else 'pasos del general')
COGb, RI0, RI1, CIEb, NA6 = v('COGE_b', w(6, 'ríe') + .1), *V.RISAS[0], w(6, 'ciegas'), w(6, 'nadie'); pon(vidrio(1900, .10, .4), COGb, -12, .2, n='coge la botella'); pon(risas(RI1 - RI0 + .2, 7), RI0 + .15, -1, n='risas de fondo con la del general'); pon(vidrio(1750, .08, .3), f_(6, 'ciegas') + .03, -14, .2); pon(risas(.55, 5, True), NA6 + .22, 0, n='los de atrás, sin ganas')
VUE, C_ = v('VUE_b', [(30.375, 30.875, 31.316, 31.676), (31.80, 32.13, 32.385, 32.605), (32.725, 32.995, 33.17, 33.35), (33.38, 33.69, 99, 100)]), [v(f'C{k}_b', x) for k, x in ((1, 31.16), (2, 32.30), (3, 33.12), (4, 34.14))]; S_ = [v('S1_b', 30.14) - .05, v('S2_b', 31.75), v('S3_b', 32.67), VUE[3][1] - .02]
for k, ((a, b, c, d), q, c_) in enumerate(zip(VUE, S_, C_)):      # tres vueltas y media: silbido, carrera, portazo, clinc; cada vez más deprisa
    L = min(1.66, c_ - q); p('silbido_botella_2', c_ - L, 3, c_ + .01, 1.69 - L, fe=.03, fs=.02, nota=f'vuelta {k + 1}'); p('corren_300', a - .05, 1, b + .03, .7 + .8 * k, fe=.05, fs=.06); p('puerta_hierro', b - .03, 3, b + .36, .83, fe=.01, fs=.15, bus='PUN', nota=f'portazo {k + 1}')
    if k < 3: p('corren_300', c, -4, d, 2. + .5 * k, fe=.05, fs=.08)
    clinc((2, 3, 2, 3)[k], c_, ((.14, .10, .08), (.13, .09, .07), (.12, .09, .07), (.16, .11, .08))[k], (4, 4, 5, 5)[k], (-.25, .25, 0, -.4)[k], (2380, 2150, 2520, 1900)[k], nota=f'vuelta {k + 1}')
p('clinc_palmera_2', C_[0] + .09, -2, pan=.5, nota='la que suelta el general'); p('clinc_palmera_3', VUE[2][3] + .02, 0, pan=.55, nota='otra, lejos')
# ================= C · OTRA VEZ EL AVIÓN (frase 8) =================
LL8 = v('LL8_a', T3 + .66); pon(hojas(.5), T3 - .05, -6, n='sube entre las hojas'); pon(barrido(.7), T3 - .02, -9); p('motor_dentro', LL8 - .35, 3, T4 + .15, 2., bus='AMB', fe=.35, fs=.25); p('viento', T3, 3, T4 + .25, 1.5, bus='AMB', fe=.2, fs=.3)
for t in v('BA3_a', []): pon(cap(hierro(R(150, 190), .4, .07) * .6, golpazo(120) * .7), t + .24, -11, .05)
p('soplo_afinado', f_(8, 'dormir') - .02, -3, f_(8, 'dormir') + .36, fs=.08, nota='sigue soplando'); p('soplo_afinado', f_(8, 'también') - .02, 2, T4 + .18, fs=.10, vel=1.0595, nota='y dale')
# ================= D · A OSCURAS (frase 9) =================
G = [v('G1_c', w(9, 'estampan') + .13), v('G2_c', w(9, 'contra') + .1), v('G3_c', w(9, 'palmeras') + .1)]
pon(barrido(.62, pico=.7), T4 - .02, -8, n='picado'); pon(hojas(.4), T4 + .32, -8); p('selva_noche', T4, 2, PAR, 4., bus='AMB', fe=.3, fs=.012)
p('corren_300', T4 + .15, 1, G[2] + .1, 2., fe=.15, fs=.3, nota='a oscuras')
for n, t, pa, x in (('golpe_palmera_3', G[0], -.35, 5), ('golpe_palmera_2', G[1], .35, 5), ('golpe_palmera_4', G[2], .1, 5)): p(n, t, x, pan=pa, bus='PUN', nota='¡PLAF!')
pon(cap(*[tarde(cap(mod(R(260, 620), MADERA, .09, .022), rui(.04, 900, 7000, .0004, .010)), q) for q in (0, .05, .11, .20, .27)]), G[2] + .12, -7, .2, n='la palmera cruje'); p('golpe_palmera_1', G[2] + .52, 2, pan=.4, bus='PUN', nota='y cae entera'); pon(hojas(.5), G[2] + .50, -7, .4)
LZ = v('LZ_c', [w(9, 'reparte') + .04 + .17 * i for i in range(5)]); VU = v('VU_c', .26)
for k, t in enumerate(LZ + [LZ[-1] + .34 - VU]): p(f'farol_{k % 3 + 1}', t + VU, 4, pan=(-.5, .3, -.2, .5, 0, -.3)[k], nota='' if k else 'se encienden en cadena'); pon(barrido(VU, 400, 2600), t, -16, .1)
# ================= D · LA BOTELLA, LOS FAROLES, LA BOMBA Y EL ¡BUM! (frases 10-11, MOMENTO ESPECIAL) =================
CLA, ECH, SUB, PORT = v('T_CLA_c', w(10, 'botella') + .4), v('T_ECH_c', w(10, 'corren') + .02), v('T_SUB_c', w(10, 'corren') - .04), v('T_POR_c', BUM - .15)
q = min(2.38, CLA - f_(9, 'faroles') - .02); p('silbido_botella_1', CLA - q, 4, CLA + .01, 2.39 - q, fe=.06, fs=.02, nota='la de siempre'); clinc(3, CLA, (.24, .16, .10), 7, .05, 1790, nota='la botella')
p('corren_300', ECH - .05, 3, ECH + 1.5, fe=.10, fs=.9, nota='estampida de luces'); pon(barrido(.8), SUB, -10, n='la cámara sube al cielo')
p('faroles_cascada', SUB, 2, PAR, SUB - (PAR - 3.95), fe=.04, fs=.012, nota='trescientos faroles que se juntan (MOMENTO ESPECIAL)'); p('motor_fuera', f_(10, 'todos') - .2, 2, PAR, bus='AMB', fe=.5, fs=.012); p('silbido_bomba', PAR - 2.40, 4, PAR, fs=.012, nota='la misma curva, dos semitonos más grave')
p('silencio_tenso', PAR + .05, -2, BUM - .03, bus='BOM', fe=.05, fs=.05); USADOS.add('puerta_hierro'); z = filt(B.lee('puerta_hierro')[int(.855 * SR):int(1.01 * SR)], None, 700); pon(ap(z, 2), PORT, -19, bus='BOM', n='portazo lejano, muy bajo'); p('bum', BUM, 9, C1 + .25, bus='BOM', fe=.001, fs=.30)
p('tierra_cae', BUM + .45, 3, C1 + .10, fe=.05, fs=.15, nota='llueve tierra'); p('puerta_tapada', f_(11, 'puerta') + .03 - 2.05, 4, C1 + .12, fe=.02, fs=.06, nota='el picaporte que no abre, tras «puerta»')
for t, pa in ((w(11, 'Justo') + .38, -.25), (w(11, 'puerta') + .16, .3)): pon(cap(golpazo(120), rui(.3, 200, 2600, .004, .09) * .5), t, -3, pa, n='la última piedra, contra la puerta')
# ================= E · EL PORQUÉ (frases 12-13) =================
p('motor_fuera', C1 - .01, 2, v('V13_a', ini(13)) + .2, 3., bus='AMB', fe=.02, fs=.4); p('motor_dentro', v('V13_a', ini(13)) - .1, 3, C2, 1., bus='AMB', fe=.35, fs=.05); p('viento', C1 - .01, 1, C2, 3., bus='AMB', fe=.02, fs=.05)
BAJ, PAT = v('BAJ_a', w(13, 'escondite') - .02), v('PAT_a', w(13, 'mandó') + .10)
p('faroles_cascada', w(12, 'hasta'), -1, f_(12, 'sitio') + .15, fs=.35, nota='lo mismo, visto desde arriba'); pon(golpazo(140), BAJ + .33, -8, n='se baja de la bomba'); pon(cap(hierro(300, .5, .09), golpazo(130) * .6), PAT, -5, n='patadita: suelta la bomba'); p('silbido_bomba', PAT + .08, 3, C2, .50, fe=.05, fs=.02)
# ================= F · DENTRO (frases 14-15) =================
LU = [v(f'LU{k}_c', x) for k, x in ((1, C2 + .22), (2, C2 + .64), (3, C2 + 1.0))]; APA = v('T_APA_c', ult(15) + .22)
p('eco_bunker', f_(14, 'sacarlos') - .03 - 2.95, 6, TOT + .3, fe=.10, nota='los tres golpes, tras «sacarlos»'); p('tierra_cae', C2, -4, C2 + 1.2, 1.2, fe=.01, fs=.5, hi=2500)
for k, (t, pa) in enumerate(zip(LU, (-.35, .1, .4))): p(f'farol_{k + 1}', t, 4, pan=pa)
for k, t in enumerate(v('TEM_c', [w(14, 'cuándo') + .05, ult(15) - .28])): pon(filt(golpazo(90), None, 500), t, -4, n='tiembla el techo'); p('tierra_cae', t + .03, -2, t + 1.0, .5, fe=.05, fs=.4, hi=3000, nota='cae polvo')
pon(soplido(), APA - .02, -15, .1, n='se apaga el farol'); clinc(2, APA + .07, (.13, .09), 0, -.3, 2050, 'lejano', hi=4200)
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
for X in (FX, MUS, AMB, PUN): calla(X, PAR, BUM)      # el silencio, de verdad
for b in BUS: BUS[b] = BUS[b][:N]
FX, AMB, MUS, BOM, PUN = [BUS[b] * g_(6) for b in ('FX', 'AMB', 'MUS', 'BOM', 'PUN')]
def tono(x):      # pensado para el altavoz del móvil, como en el 110: menos bombo y más chasquido
    m = B.rapido(len(x) + 6000); s = 1j * np.fft.rfftfreq(m, 1 / SR); h2 = lambda c: (s / c) ** 2 / ((s / c) ** 2 + 1.41421 * s / c + 1); G = h2(28) * (1 - .38 / (1 + s / 95) + .55 * (s / 2200) / (1 + s / 2200)); return np.fft.irfft(np.fft.rfft(x, m, axis=0) * G[:, None], m, axis=0)[:len(x)]
FX, AMB, MUS, BOM, PUN = map(tono, (FX, AMB, MUS, BOM, PUN)); HO = SR // 200; M = N // HO + 1; tq = np.arange(M) * HO / SR      # curvas cada 5 ms
def rms(x, v=.06): c = np.concatenate([[0], np.cumsum((x ** 2).mean(1) if x.ndim == 2 else x ** 2)]); i = np.arange(M) * HO; k = int(v * SR / 2); a, b = np.clip(i - k, 0, N), np.clip(i + k, 0, N); return np.sqrt((c[b] - c[a]) / np.maximum(1, b - a) + 1e-14)
def ven(x, a, b, fn): L = [np.roll(x, k) for k in range(-a, b + 1)]; return fn(np.stack(L), axis=0)      # ventana: a pasos hacia delante, b hacia atrás
def suave(x, sube, baja):      # baja deprisa, vuelve más despacio (s)
    o = []; z = x[0]; ka, kb = 1 - math.exp(-.005 / baja), 1 - math.exp(-.005 / sube)
    for v in x.tolist(): z += (v - z) * (ka if v < z else kb); o.append(z)
    return np.array(o)
al = lambda c: np.interp(np.arange(N), np.arange(M) * HO, c)[:, None]; voz = None
if not os.environ.get('SINVOZ'):
    import wave as W_; W = W_.open(os.path.join(H, '../audio/voz111.wav')); assert W.getframerate() == SR and W.getnchannels() == 1; voz = np.frombuffer(W.readframes(W.getnframes()), '<i2') / 32768; assert len(voz) <= N, 'la voz no cabe'
    voz = np.pad(voz, (0, N - len(voz))); rv = math.sqrt((voz[np.abs(voz) > .01] ** 2).mean()); VOZ = tono(np.repeat(np.tanh(voz / rv * .20)[:, None], 2, 1))
    ev = rms(VOZ, .03); hab = (ev > ev.max() * .03).astype(float); hab = ven(hab, 10, 8, np.max); hs = 1 - suave(1 - hab, .07, .012)      # se aparta 50 ms antes y vuelve en cuanto calla
    FX *= al(1 - .45 * hs); MUS *= al(1 - .35 * hs); AMB *= al(1 - .40 * hs)
    vb = lambda X: filt(X, 300, 4000); VB = vb(VOZ); rm = lambda X, a, b: math.sqrt((X[int(a * SR):int(b * SR)] ** 2).mean() + 1e-14)
    def techo_(X):      # nivel de CADA palabra (o de su frase −5 dB, si la palabra es un susurro); la risa de la voz también cuenta
        te = np.full(M, 9.)
        for a, b, _, l in V.WORDS: k = (tq >= a - .05) & (tq <= b + .03); te[k] = np.minimum(te[k], max(rm(X, a, b), rm(X, V.T0[l], ult(l + 1)) * g_(-5)))
        te = np.where(hab > 0, te, 9.); k = (ev > ev.max() * .03) & (te > 8); te[k] = rm(X, .04, 64) * g_(-2); return te
    TE, TB = techo_(VOZ), techo_(VB)
    def aparta(X, db, v=.06, libre=None):      # db por debajo de la palabra, entero y en la banda de la voz (300–4000 Hz)
        g = np.minimum(1, np.minimum(TE * g_(-db) / rms(X, v), TB * g_(-db + 1) / rms(vb(X), v))); g = np.where(TE > 8, 1, g); g = g if libre is None else np.where(libre, 1, g); return al(np.clip(suave(ven(g, 8, 4, np.min), .06, .008), 0, 1))
    tras = tq > f_(11, 'BUM') + .2; L = filt(BOM, None, 150); D = BOM - L; BOM = L * al(1 - .55 * hs) + D * aparta(D, 12, libre=(tq > BUM - .01) & (tq < BUM + .050))      # la explosión: el chasquido entra 60 ms antes que la voz; mientras dice «¡BUM!» se apartan los medios y queda el golpe grave
    BOM *= aparta(BOM, 15.5, libre=~tras)      # en «Justo en la puerta» se aparta entera
    FX = FX * aparta(FX, 15, .12); PUN = PUN * aparta(PUN, 13, .36)      # los golpes cortos se miden con ventana larga: asoman un instante sin tapar la palabra
    CAMA = MUS + AMB; c_ = aparta(CAMA, 15, .50); MUS, AMB = MUS * c_, AMB * c_
else: VOZ = np.zeros((N, 2))
FX = FX + PUN; FON = FX + MUS + AMB + BOM; MZ = FON + VOZ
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
if os.environ.get('PISTAS'): np.savez(os.path.splitext(OUT)[0] + '_pistas.npz', **{k: (v * gan).astype(np.float32) for k, v in dict(fx=FX, mus=MUS, amb=AMB, bom=BOM, voz=VOZ).items()})
if 'lista' in sys.argv: [print(f'{a:6.2f}  {n}  {g}') for a, n, g in EV]
