# Sonido del vídeo completo del 89 (sin voz): python3 audio89.py salida.wav   (mismos sonidos que los clips aprobados, más lo nuevo)
import os, sys, json, wave
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '../../../..'); OUT = os.path.abspath(sys.argv[1])
sys.path[:0] = [HERE, os.path.join(R, '.claude/skills/archivoraro/scripts'), os.path.join(R, 'archivoraro_archivo/proyectos/82_cabezas_carton/video')]
import video89 as W
V = W.V
from audio_core import Mix, SR
import musopts as MO
T = W.TOT; WK = OUT + '_wk'; os.makedirs(WK, exist_ok=True)
json.dump({'total': T, 'cut': T - .05, 'ev': [], 'beats': []}, open(WK + '/events.json', 'w')); m = Mix(WK, seed=89); rng = np.random.default_rng(89)
def clang(w, g=.3, f=620): m.add(m.layer(m.tone(f, .9, .001, .55, harm=(1, 2.76, 5.4)) * .7, m.hit(260, 90, .14, .08), m.noise(.05, 1500, 8000, .0005, .03)), w, g)
def cimbreo(w, g=.05): x = np.arange(int(.7 * SR)) / SR; m.add(np.sin(2 * np.pi * 330 * x) * (.5 + .5 * np.sin(2 * np.pi * 21 * x)) * np.exp(-x * 6), w, g)
def tiro(w, g=.2, pan=0): m.add(m.layer(m.hit(100, 34, .3, .18), m.noise(.25, 400, 6000, .001, .16)), w, g, pan); m.add(m.echo(m.noise(.3, 200, 1800, .002, .22)), w + .1, g * .25, pan)
def silba(w, g=.05, pan=0): m.add(m.sweep(2600, 1100, .22, .16), w, g, pan)
def thud(w, g=.2): m.add(m.layer(m.hit(110, 40, .3, .14), m.noise(.1, 150, 1500, .001, .06) * .6), w, g)
def hojas(w, d=.5, g=.05): m.add(m.noise(d, 1800, 8000, d * .2, d * .5), w, g, rng.uniform(-.4, .4))
def clac(w, g=.16, f=900): m.add(m.layer(m.hit(f, f * .5, .05, .03), m.noise(.04, 1800, 8000, .0005, .025), m.hit(220, 120, .06, .04) * .6), w, g)
def pasos(a, b, n, g=.05, pan=0):                                                             # pasos en tierra, repartidos sin compás exacto
    for k in range(n): w = a + (b - a) * (k + .5) / n + rng.uniform(-.025, .025); m.add(m.layer(m.hit(130 + 20 * rng.random(), 60, .08, .05), m.noise(.05, 300, 2500, .002, .04)), w, g * rng.uniform(.8, 1.15), pan)
def jaja(T_, f, g=.035, pan=0):                                                                # risas: golpes de voz cortos, sin palabras
    for i, w in enumerate(T_):
        x = np.arange(int(.13 * SR)) / SR; f0 = f * (1.12 - .05 * (i % 4)) * (1 - .9 * x); ph = 2 * np.pi * np.cumsum(f0) / SR; y = (np.sin(ph) + .55 * np.sin(2 * ph) + .4 * np.sin(4 * ph) + .25 * np.sin(6 * ph)) * np.sin(np.pi * np.clip(x / .13, 0, 1)) ** .7; m.add(y, w, g, pan)
def susto(w, f=420, g=.045, pan=0): m.add(m.sweep(f, f * 1.9, .12, .08), w, g, pan)
def agua(a, b, g, lo=500, hi=6500): n = b - a; m.add(m.noise(n, lo, hi, .08, max(.1, n * .9)) * (.8 + .2 * np.sin(np.arange(int(n * SR)) / SR * 2 * np.pi * 7.3))[:int(n * SR)], a, g)
C1, C2, B = W.CUT1, W.CUT2, W.B0
m.amb(m.bed_noise(1800, 6500, .5, .3), 0, C1, .006); m.amb(m.bed_noise(1800, 6500, .5, .3), C2, T - .05, .006); m.birds(0, 3.0, 5, .012); m.birds(20.5, 26, 6, .010); m.birds(C1, C2, 16, .016)
# ---------- música: se aparta para oír lo importante y se calla del todo con el crujido
MO.optA(m, 0, 26.2, .8); MO.optA(m, 26.4, C1 - .05, .6, mel=False); MO.optA(m, C1 + .1, C2 - .1, .95); MO.optA(m, C2 + .1, 49.2, .7, mel=False)
# ---------- 1 · clip A aprobado
for i, h in enumerate(V.HIT[:5]): m.whoosh(h - .2, .05, .22); clang(h, .30, 560 + 40 * i); cimbreo(h + .05); clac(h + .2, .05, 500); hojas(h + .1, .4, .02)
for h, pan in ((V.T_TIRO, -.4), (4.02, .4), (V.T_DING, .3), (5.3, -.6), (7.18, .1), (8.2, -.6)): tiro(h - .1, .16, pan); silba(h - .08, .04, pan); hojas(h - .05, .5, .03)
m.add(m.sweep(500, 1400, .5, .3), V.T_TIRO + .02, .06, -.5); clang(V.T_DING, .12, 1500); m.whoosh(3.0, .04, .35); m.add(m.noise(.3, 700, 4000, .06, .18), 3.7, .06); pasos(5.2, 6.1, 7, .06, -.5)
m.whoosh(V.T_CAE - .5, .07, .5); thud(V.T_CAE, .34); clac(V.T_CAE + .03, .08, 500); m.add(m.noise(.12, 600, 3000, .002, .07), V.T_AG, .16); thud(V.T_AG, .1)
for z in (7.62, 8.02, 8.42, 9.15, 9.6): thud(z + .05, .08); clac(z + .06, .04, 700)
for z in (V.HIT[3] + .52, V.T_SUELO, W.H6 + .55): thud(z, .13); clac(z + .02, .05, 420)
for z in (9.38, 9.82): clang(z, .09, 900); cimbreo(z, .03)
# ---------- «Todavía no está bien rota» · otro martillazo · la punta · la espada
susto(10.98, 360, .04, .4); pasos(11.25, 11.95, 3, .05, .4); m.add(m.noise(.12, 600, 3000, .01, .08), 12.3, .06, .4)
m.whoosh(13.35, .04, .45); m.whoosh(W.H6 - .22, .08, .26); clang(W.H6, .40, 520); thud(W.H6, .30); cimbreo(W.H6 + .05, .07); clac(W.H6 + .22, .06, 480); hojas(W.H6 + .1, .6, .03)
m.whoosh(15.08, .05, .3); pasos(15.2, 16.5, 4, .035); m.add(m.tone(2350, .8, .002, .5, harm=(1, 2.01)), 16.45, .035, .2); m.add(m.tone(3120, .6, .002, .4), 16.56, .02, .2)
pasos(16.98, 17.75, 6, .05, .5); pasos(17.1, 17.9, 5, .045, .4)
m.add(m.noise(.25, 1500, 7000, .02, .16), 18.42, .07, -.4); m.add(m.tone(1500, .4, .002, .3, harm=(1, 2.4)), 18.55, .03, -.4); m.whoosh(18.92, .10, .18); m.whoosh(19.52, .10, .16); m.whoosh(20.15, .05, .5); clac(20.98, .05, 620)
jaja((18.75, 18.93, 19.1, 19.62, 19.8, 19.97), 330, .030, .5); jaja((18.72, 18.9, 19.12, 19.6, 19.76, 19.95), 235, .028, .2); jaja((19.95, 20.13), 170, .035, -.4)
susto(20.46, 480, .04, .5); susto(20.52, 340, .035, .1); pasos(20.6, 21.2, 7, .045, .1); pasos(20.6, 22.3, 6, .06); thud(W.T_SOL, .16); m.whoosh(20.4, .04, .3); m.whoosh(22.25, .05, .3); pasos(22.25, 23.2, 5, .025, -.3)
x = np.arange(int(.9 * SR)) / SR                                                               # silba tan tranquilo, sin apuntar a nada
for w, f in ((22.95, 1320), (23.25, 1480), (23.52, 1180)): y = np.arange(int(.24 * SR)) / SR; m.add(np.sin(2 * np.pi * (f + 14 * np.sin(2 * np.pi * 6 * y)) * y) * np.sin(np.pi * y / .24) ** .6, w, .020)
m.add(m.tone(880, .7, .02, .5), 24.32, .018)
# ---------- los cinco
m.whoosh(25.75, .06, .6); hojas(26.45, .7, .10); hojas(26.55, .6, .08)
for i in range(5): m.add(m.sweep(300 + 45 * i, 520 + 60 * i, .09, .06), 26.74 + .09 * i, .030, (i - 2) * .3)
for z in (27.15, 27.75, 28.4): m.add(m.sweep(420, 760, .12, .09), z, .028); thud(z + .36, .05)
jaja((27.6, 27.78, 27.95, 28.4, 28.56), 290, .022, -.2); m.add(m.hit(180, 80, .08, .05), 27.62, .06, .3)
hojas(29.05, .6, .11); hojas(29.12, .5, .08); hojas(29.8, .9, .04)
m.whoosh(30.75, .05, .5); pasos(30.6, 31.05, 5, .07, .5); pasos(31.0, 31.5, 5, .05, -.5); clac(30.98, .10, 760)
for h in W.LT: tiro(h, .24, .3); silba(h + .03, .05, -.1); hojas(h + .08, .6, .07)
jaja((31.4, 31.58), 330, .025, -.5)
for i, h in enumerate(W.T_CAN): clac(h, .13, 620 + 50 * i); hojas(h, .25, .05)
susto(32.36, 400, .05, .3); susto(32.42, 520, .04, -.4)
for n, h in enumerate(W.T_FUEGO): tiro(h, .20, (n % 5 - 2) * .3); silba(h + .04, .035, (n % 5 - 2) * .25)
m.whoosh(33.6, .07, .45); m.whoosh(33.74, .06, .4); thud(34.15, .16); thud(34.25, .13); m.whoosh(33.70, .04, .2); m.whoosh(34.1, .04, .2); clac(34.42, .08, 500)
m.whoosh(34.75, .05, .5); hojas(34.85, .7, .10)
for i in range(5): m.add(m.layer(m.hit(150, 70, .08, .05), m.noise(.05, 400, 2500, .002, .04)), 35.62 + .10 * i, .08, (2 - i) * .3)
m.add(m.sweep(380, 980, .16, .12), 36.12, .05); jaja((36.4, 36.58, 36.74), 300, .022, -.1)
# ---------- 2 · el jardín
m.whoosh(C1 - .12, .07, .3)
for i in range(5): m.add(m.sweep(500 + 40 * i, 700 + 40 * i, .08, .05), 37.76 + .12 * i, .014, (i - 2) * .25)
m.add(m.noise(.45, 200, 1200, .1, .3), W.T_AGUA - .42, .07, -.3); agua(W.T_AGUA, W.T_DEDO, .055); m.add(m.noise(.2, 800, 6000, .005, .15), W.T_AGUA, .10, -.3)
m.add(m.noise(.5, 700, 6000, .01, .35), W.T_UNO + .28, .13); susto(W.T_UNO + .32, 560, .05); agua(W.T_UNO + .3, W.T_DEDO, .035, 1500, 8000)
jaja((40.6, 40.78, 40.96, 41.4, 41.56), 260, .028, -.3); jaja((40.66, 40.85, 41.03, 41.45), 340, .024, .3)
m.whoosh(41.75, .05, .5); m.add(m.sweep(500, 220, .16, .1), W.T_DEDO, .06); agua(W.T_DEDO, W.T_ABAN, .035, 2500, 9000); m.add(m.sweep(300, 1500, .75, .7), W.T_DEDO + .1, .035)
m.add(m.noise(.35, 500, 7000, .004, .25), W.T_ABAN, .20); agua(W.T_ABAN, C2, .11, 700, 8500); m.add(m.hit(90, 45, .25, .15), W.T_ABAN, .20)
for i in range(5): w_ = W.T_ABAN + .30 + .06 * i; m.add(m.noise(.3, 900, 7000, .004, .2), w_, .10, (i - 2) * .3); susto(w_ + .05, 400 + 60 * i, .045, (i - 2) * .3)
# ---------- 3 · a lo ancho (cámara lenta y vuelta atrás) · silencio
m.whoosh(C2 - .08, .06, .3); S0, S1 = W.bS + B, W.bR + B; m.add(m.layer(m.hit(70, 30, .7, .45), m.noise(.7, 120, 1800, .004, .5)), S0, .26); x = np.arange(int(2.3 * SR)) / SR
m.add(m.noise(2.3, 700, 4200, .3, 1.6) * (.6 + .4 * np.sin(2 * np.pi * 5.5 * x))[:int(2.3 * SR)], S0 + .1, .045); r = m.layer(m.hit(70, 30, .5, .35), m.noise(.5, 200, 5000, .002, .35)); m.add(r[::-1], S1 - .12, .22); m.add(m.sweep(500, 2200, .36, .34), S1, .045); clac(S1 + .38, .12, 700)
for z in (50.45, 50.85, 51.3): m.add(m.hit(56, 38, .14, .1), z, .13); m.add(m.hit(50, 34, .1, .08), z + .15, .08)                                    # el corazón del sargento
# ---------- clip B aprobado
m.add(m.layer(m.hit(900, 300, .06, .04), m.noise(.05, 1200, 7000, .0005, .03)), B + V.T_RAMA, .24, .5); m.add(m.noise(.05, 1500, 8000, .0005, .03), B + V.T_RAMA + .07, .12, .5)
m.whoosh(B + V.T_ALZA, .07, .3); clac(B + V.T_ALZA + .22, .12, 700)
for k in (2.62, 2.95, 3.18): m.add(m.hit(58, 40, .13, .1), B + k, .16); m.add(m.hit(52, 36, .1, .08), B + k + .13, .1)
U = B + V.T_BUM; m.boom(U, .7, 2.2); m.add(m.layer(m.hit(85, 26, .7, .45), m.noise(.6, 200, 7000, .001, .4)), U, .55); m.add(m.echo(m.noise(.7, 150, 1500, .01, .5)), U + .18, .16)
x = np.arange(int(.9 * SR)) / SR; m.add(m.noise(.9, 1500, 9000, .1, .6) * (.5 + .5 * np.sin(2 * np.pi * 14 * x + 6 * x * x))[:int(.9 * SR)], U + .15, .07)
thud(U + .58, .3); m.add(m.sweep(2800, 900, .26, .18), B + V.T_LLEGA, .09); m.add(m.noise(.22, 2500, 9000, .01, .12), B + V.T_LLEGA, .15)
for k in range(9): x_ = -1.8 + k * .45; w_ = max(V.T_OLA, V.T_OLA + (x_ - V.XOLA) * V.VOLA) + B; m.add(m.noise(.45, 900, 8000, .06, .25), w_, .085, x_ / 2.4); m.add(m.hit(90, 45, .2, .12), w_ + .36, .07, x_ / 2.4)
for i, w_ in enumerate(V.REAC): susto(B + w_ + .02, 420 + 70 * i, .045, (i - 2) * .3)
MO.optA(m, B + V.T_BARRIGA - .25, B + V.T_DOM, .5, mel=False)
for i in range(5): thud(B + V.T_DOM + .13 * i + .46, .20 - .015 * i); m.whoosh(B + V.T_DOM + .13 * i + .1, .03, .3)
for i in range(3): clac(B + V.T_DOM + 1.0 + .16 * i, .06, 420)
pasos(B + 8.98, B + 9.8, 6, .05, -.4); pasos(B + 9.1, B + 9.9, 6, .045, .4)
K = B + V.T_CLAC; clac(K, .28, 800); clac(K + .3, .30, 560); m.add(m.sweep(900, 1700, .4, .3), K + .08, .02); clac(K + .98, .06, 1500); clac(K + 1.08, .035, 1700)
# ---------- remate
MO.optA(m, K + .45, T - .55, .9)
m.whoosh(B + 10.58, .08, .4); clac(B + 11.0, .10, 640); pasos(B + W.S0, B + W.S1, 5, .07, -.3); thud(B + W.T_PON, .34); clang(B + W.T_PON, .16, 760); clac(B + W.T_PON + .2, .05, 480); hojas(B + W.T_PON + .05, .4, .02)
m.whoosh(B + 12.02, .07, .4); clac(B + 12.44, .11, 700); susto(B + 12.46, 420, .03, .4); pasos(B + 12.1, B + 13.25, 5, .05); pasos(B + 12.75, B + 13.75, 5, .04, .4); pasos(B + 13.12, B + 14.05, 6, .045, .6)
m.whoosh(B + 14.12, .02, .3); thud(B + 15.02, .07); thud(B + 15.34, .07); jaja((B + 15.2, B + 15.38, B + 15.56), 330, .024, .4)
m.whoosh(67.3, .05, .45); m.whoosh(W.H7 - .22, .09, .26); clang(W.H7, .42, 540); thud(W.H7, .34); cimbreo(W.H7 + .04, .07)
# ---------- v2 · los sonidos de la actuación nueva (vida89.py)
def boing(w, g=.04, f=260, pan=0): m.add(m.sweep(f, f * 2.3, .20, .14), w, g, pan)
def cae(w, g=.09, pan=0): m.add(m.layer(m.hit(120, 48, .18, .1), m.noise(.07, 200, 1800, .001, .05) * .6), w, g, pan)
import vida89 as VI
for h, a in VI.SUSTO: susto(h + .02, 460, .030, -.5); boing(h + .08, .022, 420, -.5); cae(h + .37, .07, -.5); clac(h + .58, .04, 1100)
for h, p_ in ((.78, .4), (1.52, -.5), (2.28, .3)): tiro(h - .08, .10, p_); silba(h - .02, .04, p_)
pasos(7.35, 8.9, 13, .035, -.2); pasos(9.15, 10.7, 13, .035, -.2)
for h in (7.78, 8.10, 8.42, 9.52, 9.82, 10.12): tiro(h - .06, .07, -.3); m.add(m.noise(.12, 300, 3000, .002, .08), h, .06, -.3)
for z in (7.64, 8.04, 8.44, 9.17, 9.62): cae(z + .22, .07, .4)
for k in range(8): m.add(m.noise(.11, 1800, 6500, .03, .05), 10.72 + .285 * k, .030)                                  # frota la punta
boing(12.28, .035, 300, .4); cae(12.75, .24, .4); boing(W.H6 + .05, .06, 240, .4); susto(W.H6 + .07, 520, .04, .4); cae(W.H6 + .63, .20, .4)
m.whoosh(16.3, .05, .3); m.add(m.layer(m.hit(420, 190, .12, .07), m.hit(210, 120, .16, .1)), 16.62, .30, -.4); boing(16.66, .03, 500, -.4); cae(17.47, .09, -.4); cae(17.69, .04, -.4)
for z in (18.93, 19.53): cae(z + .22, .07, -.4)
m.whoosh(19.95, .07, .5); m.add(m.layer(m.hit(300, 120, .1, .06), m.noise(.06, 600, 4000, .001, .04)), 20.49, .24, .4); cimbreo(20.5, .05); cae(20.9, .08, .5); cae(20.94, .07, .2)
for h, p_ in ((23.12, -.4), (23.72, .5), (24.42, .3), (25.05, 0)): tiro(h - .08, .12, p_); silba(h - .02, .06, p_)
for w in (23.46, 23.52, 23.58, 24.75, 24.8, 24.86): cae(w, .08, .2)
for w in (23.18, 24.47): susto(w, 500, .035, .3); susto(w + .05, 360, .030, -.4)
boing(25.07, .035, 420); clac(25.54, .05, 480)
for k in range(5): m.add(m.hit(160, 90, .05, .03), 24.44 + .383 * k, .05)                                             # el pie, llevando el ritmo
for z in (27.4, 28.1, 28.65): cae(z + .2, .05, -.2); cae(z + .28, .05, .2)
hojas(29.8, .8, .07); boing(29.82, .03, 380, -.2); m.whoosh(30.45, .04, .2)
for k in range(17): m.add(m.hit(190 + 25 * (k % 3), 90, .045, .03), 32.82 + .052 * k, .060, -.5 if k % 2 else .5)     # corren en el sitio
m.whoosh(32.8, .05, .8); boing(33.98, .035, 420); clac(34.43, .05, 480)
for k in range(6): cae(35.4 + .33 * k, .045, (-1) ** k * .3)
for i in range(5):
    for a in (37.36, 38.18): boing(a + .11 * i, .018, 300 + 50 * i, (i - 2) * .25); cae(a + .11 * i + .34, .045, (i - 2) * .25)
for k in range(5): m.add(m.noise(.10, 250, 1600, .02, .06), 37.55 + .185 * k, .07, -.3)                                # sacude la manguera
cae(W.T_AGUA + .28, .09, -.3)
for i in (0, 1, 3, 4): cae(39.98 + .05 * abs(i - 2), .05, (i - 2) * .25)
boing(W.T_UNO + .29, .04, 420); x = np.arange(int(.8 * SR)) / SR; m.add(np.sin(2 * np.pi * np.cumsum(180 + 420 * (x / .8) ** 2) / SR) * (.5 + .5 * np.sin(2 * np.pi * 22 * x)) * (x / .8), W.T_DEDO + .06, .045)
for z in (45.10, 45.52, 45.94, 46.36): boing(z, .016, 420, -.4); cae(z + .36, .055, -.4)
clac(W.PUMP[0], .24, 800); clac(W.PUMP[1], .26, 560)
susto(S0 + .06, 420, .035, -.4); m.add(m.sweep(220, 90, 2.2, 2.0), S0 + .15, .035); cae(S1 + .37, .20, -.3); cae(S1 + .41, .22, .3)
m.add(m.sweep(140, 330, 1.9, 1.8), 49.8, .030, .1); m.add(m.noise(.5, 900, 4000, .2, .3), 49.75, .035)                  # coge aire y se hincha
for i, r_ in enumerate(V.REAC): boing(B + r_ + .03, .026, 300 + 45 * i, (i - 2) * .3); cae(B + r_ + .42, .07, (i - 2) * .3); clac(B + r_ + .57, .03, 900 + 90 * i)
for k in range(int((V.T_DOM + .2 - V.REAC[2] - .5) / .057)): m.add(m.hit(210, 100, .04, .03), B + V.REAC[2] + .5 + .057 * k, .038)
for z in (61.86, 62.20, 62.56, 62.92): boing(z, .018, 380, .4); cae(z + .32, .055, .4)
for z in (61.92, 62.24): cae(z + .32, .08, -.4)
for z, p_ in ((65.35, .4), (65.75, .2), (66.35, .4), (66.75, .2)): m.add(m.noise(.09, 300, 2200, .004, .06), z, .09, p_); cae(z + .27, .05, p_)
for k in range(3): m.whoosh(W.M0[1] + .02 + .16 * k, .07, .14)
clac(W.M0[2], .14, 420); thud(W.M0[3], .10); susto(W.H7 + .04, 520, .035, .4)
for i in range(3): cae(W.H7 + .42 + .03 * i, .14, (i - 1) * .4)
rms = lambda x: np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-6] ** 2)); bed = m.bed / rms(m.bed) * .045; fx = m.fx / (np.abs(m.fx).max() + 1e-9) * .85
mix = np.tanh((bed + fx)[:int(T * SR)] * 1.5); fo = int(.12 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]; mix *= .84 / np.abs(mix).max()
with wave.open(OUT, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
e = [round(float(20 * np.log10(np.sqrt(np.mean(mix[int(a * SR):int((a + 2) * SR)] ** 2)) + 1e-9)), 1) for a in range(0, int(T), 2)]; print('audio', round(len(mix) / SR, 2), 's · nivel cada 2 s:', e)
