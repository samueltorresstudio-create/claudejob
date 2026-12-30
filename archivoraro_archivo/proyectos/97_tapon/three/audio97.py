# audio97.py — sonido del 97 «El tapón» (sin voz): un efecto por acción en su fotograma + música debajo + ambiente por sitio. python3 audio97.py salida.wav
import os, sys, wave, json
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = '/home/user/claudejob/'
sys.path[:0] = [H, R + '.claude/skills/archivoraro/scripts', R + 'archivoraro_archivo/proyectos/82_cabezas_carton/video']
import video97 as V
from video97 import tw, ult, T0
from audio_core import Mix, SR
import musopts as MO
OUT = sys.argv[1]; WK = os.path.join(os.path.dirname(os.path.abspath(OUT)), 'audV97'); os.makedirs(WK, exist_ok=True)
TOT = V.TOT; json.dump({'total': TOT, 'cut': TOT - .03, 'ev': [], 'beats': []}, open(WK + '/events.json', 'w'))
m = Mix(WK, seed=97); rng = np.random.default_rng(97); tt = lambda d: np.arange(int(d * SR)) / SR; A = m.add
def tambor(w, g=.35): x = tt(.7); A(np.sin(2 * np.pi * (62 * x + 60 * (1 - np.exp(-x * 22)) / 22)) * np.exp(-x * 6), w, g)
def fiu(w, d, f0, f1, g=.1, p=0): A(m.layer(m.sweep(f0, f1, d, d * .7) * .5, m.noise(d, 1200, 7000, d * .4, d * .4) * .8), w, g, p)
def aire(w, d, g=.14, lo=300, hi=3200): n = int(d * SR); x = m.band(rng.standard_normal(n), lo, hi) * np.sin(np.linspace(0, np.pi, n)) ** 2; A(m.norm(x), w, g)
def cristal(w, g=.05, f=2637, d=1.0): A(m.layer(m.tone(f, d, .001, .6 * d, harm=(1, 2.76)), m.tone(f * 1.5, .7 * d, .001, .4 * d)), w, g)
def anillo(w, g=.12, f=3100, d=1.4, det=1.006): A(m.layer(m.tone(f, d, .0008, .5 * d, harm=(1, 1.47, 2.09)), m.tone(f * det, d, .0008, .45 * d), m.noise(.02, 3000, 11000, .0004, .008) * .6), w, g)      # el tintineo de la anilla: el sonido propio del vídeo
def plof(w, g=.2): A(m.layer(m.hit(210, 70, .16, .09), m.noise(.18, 200, 1600, .004, .09)), w, g)
def paso(w, g=.07): A(m.layer(m.hit(140, 60, .1, .07), m.noise(.06, 300, 2500, .002, .05) * .7), w, g)
def pasos(a, b, e=.24, g=.07):
    while a < b: paso(a, g * rng.uniform(.75, 1.15)); a += e * rng.uniform(.92, 1.08)
def boing(w, g=.14, f0=220, f1=760, d=.36): x = tt(d); A(m.sweep(f0, f1, d, d * .8) * (1 + .4 * np.sin(2 * np.pi * 21 * x)), w, g)
def clic(w, g=.18): A(m.layer(m.tone(2100, .04, .0005, .025), m.noise(.025, 1800, 7000, .0005, .018), m.hit(420, 240, .05, .03) * .6), w, g)
def ja(w, f, g=.1, d=.13):      # carcajada de dibujos: sílabas con cuerpo de voz (dos formantes) que suben y bajan
    x = tt(d); p = 2 * np.pi * np.cumsum(np.linspace(f * 1.12, f * .86, len(x))) / SR; s = sum(np.sin(k * p) * (np.exp(-((k * f - 760) / 260) ** 2) + .7 * np.exp(-((k * f - 1250) / 300) ** 2) + .18 / k) for k in range(1, 14)); A((m.norm(s) + m.noise(d, 900, 5000, .005, .03) * .12) * np.sin(np.pi * np.clip(x / d, 0, 1)) ** .7, w, g)
def carcajada(w, n, f, g=.1, e=.15, cae=.965):
    for k in range(n): ja(w + k * e * (1 + .07 * np.sin(k * 2.1)), f * cae ** k * (1 + .06 * (k % 2)), g * (1 - .3 * k / n), .125)
def gemido(w, d, f0, f1, g=.08): x = tt(d); p = 2 * np.pi * np.cumsum(np.linspace(f0, f1, len(x)) * (1 + .03 * np.sin(2 * np.pi * 6.5 * x))) / SR; s = sum(np.sin(k * p) * (np.exp(-((k * f0 - 620) / 240) ** 2) + .2 / k) for k in range(1, 12)); A(m.norm(s) * np.sin(np.pi * x / d) ** .6, w, g)      # queja/grito de dibujos
def tac(w, g=.4): A(m.layer(m.hit(520, 170, .12, .06), m.noise(.05, 900, 7000, .0005, .035), m.tone(190, .35, .001, .18, harm=(1, 2.1, 3.3)) * .4), w, g)
def tela(w, g=.25, d=.35): A(m.layer(m.noise(d, 250, 2600, .008, d * .4), m.hit(150, 70, .16, .09) * .6), w, g)
def agua(w, g=.3):
    A(m.layer(m.noise(.55, 500, 6500, .02, .22), m.noise(.3, 200, 1500, .01, .14)), w, g)
    for k in range(9): f = rng.uniform(500, 1500); A(m.sweep(f, f * 1.9, .07, .05), w + .12 + rng.uniform(0, .5), g * .16)
def psss(w, g=.2, d=.8): A(m.noise(d, 2600, 11000, .004, .42 * d), w, g)
def fuego(w, d, g=.12): n = m.noise(d, 90, 1100, d * .3, d * .5); k = np.repeat(rng.uniform(.5, 1, int(d * 14) + 2), int(SR / 14) + 1)[:len(n)]; A(n * k, w, g)
def tierra(w, g=.2): A(m.layer(m.noise(.32, 180, 2400, .01, .13), m.hit(120, 60, .14, .08) * .6), w, g)
def canon(w, g=.55, p=0): A(m.layer(m.hit(120, 34, .55, .26), m.noise(.5, 60, 1600, .001, .16), m.noise(.05, 1500, 8000, .0005, .03) * .7), w, g, p)
def madera(w, g=.35): A(m.layer(m.hit(260, 110, .16, .08), m.tone(150, .25, .001, .11, harm=(1, 2.3, 3.9)) * .5, m.noise(.05, 600, 4000, .0008, .03)), w, g)
def guante(w, g=.4): A(m.layer(m.hit(190, 80, .14, .07), m.noise(.07, 500, 4500, .0006, .035)), w, g); A(m.metal(980, .22, .05), w, g * .25)      # la granada se clava en el guante
def chapa(w, g=.3, f=620, d=.5): A(m.metal(f, d, .3 * d), w, g)
def cuerda(w, f=196, g=.25): A(MO.pluck(f, .6), w, g)
def rafaga(a, b, g=.2):      # la ametralladora: un ronquido seco y desigual, sin martilleo regular
    d = b - a
    if d < .08: return
    n = m.noise(d, 70, 1500, .004, 9); q = np.interp(np.arange(len(n)) / SR, np.cumsum(np.r_[0, rng.uniform(.028, .075, int(d / .03) + 3)]), rng.uniform(.25, 1, int(d / .03) + 4)); A(n * q * np.minimum(1, (d - np.arange(len(n)) / SR) / .05), a, g)
def rebote(w, g=.07): fiu(w, .32, rng.uniform(2600, 3600), rng.uniform(900, 1500), g, rng.uniform(-.5, .5))
def temblor(w, d, g=.3): x = tt(d); A((np.sin(2 * np.pi * 36 * x) + .5 * np.sin(2 * np.pi * 53 * x + 1)) * (x / d) ** 1.3 * (.8 + .2 * np.sin(2 * np.pi * 7 * x)), w, g)
def gota(w, g=.05): f = rng.uniform(700, 1700); A(m.sweep(f, f * 1.8, .06, .045), w, g, rng.uniform(-.5, .5))
def disparo(w, g=.8):      # tiro de fusil lejano: chasquido, golpe y cola que rebota
    A(m.layer(m.noise(.05, 1800, 13000, .0003, .015), m.hit(300, 60, .2, .07), m.noise(.35, 90, 1800, .001, .10) * .8), w, g); A(m.noise(1.1, 120, 900, .01, .35), w + .06, g * .22); rebote(w + .05, g * .16)
def glugl(a, b, g=.10, f0=150, f1=420):      # gorgoteo de desagüe: burbujas que se aceleran
    while a < b: f = rng.uniform(f0, f1); A(m.sweep(f, f * 1.7, .10, .07), a, g * rng.uniform(.6, 1.2), rng.uniform(-.4, .4)); a += rng.uniform(.05, .11)
def torrente(a, b, g=.4, lo=120, hi=5200, at=.08, rel=.4):      # agua en tromba, sin bucle: ruido que respira
    d = b - a; n = int(d * SR); x = m.band(rng.standard_normal(n), lo, hi) + .9 * m.band(rng.standard_normal(n), 40, 260); e = np.interp(np.arange(n) / SR, np.linspace(0, d, int(d * 5) + 2), rng.uniform(.7, 1, int(d * 5) + 2)); q = np.arange(n) / SR; A(m.norm(x) * e * np.minimum(1, q / at) * np.minimum(1, (d - q) / rel), a, g)
# ---- música ----
MO.optA(m, 0, V.T_ALZ - .05, .85); MO.optA(m, V.T_ALZ, V.T_PAM - .05, .5, mel=False); MO.optA(m, V.T_MIR + .1, V.T_CLO - .05, .8); MO.optA(m, V.T_CLO + .5, V.T_HON - .05, .85); MO.optA(m, T0[2], T0[3] - .2, .65)
MO.optA(m, T0[3] - .1, V.T_CLA - .05, .8); MO.optA(m, V.T_CL2 + .2, V.T_ESC1 - .05, .6, mel=False); MO.optA(m, T0[4], V.T_PA2 - .1, .9); MO.optA(m, V.T_ENF + .4, V.T_BOS - .05, .6); MO.optA(m, V.T_HOY, V.T_SUB - .1, .6)
MO.optA(m, V.T_SUB + .4, V.T_HUN - .05, .8); MO.optA(m, V.T_SEC - .2, V.T_TOC - .12, .75); MO.optA(m, V.T_VER, V.T_TUN - .05, .5, mel=False); MO.optA(m, V.T_TUN + .1, V.C1 - .05, .9); MO.optA(m, V.C1 + .1, V.C2 - .1, .85)
MO.optA(m, V.C2 + .05, V.T_ROM[0] - .1, .7, mel=False); MO.optA(m, V.T_ROM[0], V.T_BRL, .95); MO.optA(m, V.T_BRL + .1, V.T_TIR + .3, .5, mel=False); MO.optA(m, V.T_POP + .5, V.T_ESC - .1, 1.0); MO.optA(m, V.T_AHR, V.T_LLO - .75, .7)
MO.optA(m, V.T_LLO, V.T_QUI - .1, .75); MO.optA(m, V.T_PLA + .1, V.T_ESO - .1, .45, mel=False)
# ---- ambiente por sitio: lluvia, agua de la trinchera, el salón del capitán, el túnel, el baño ----
guerra = m.bed_noise(60, 420, .6, .15); lluvia = m.bed_noise(1500, 9000, .8, .1); hondo = m.bed_noise(50, 260, .5, .2); campo = m.bed_noise(180, 1100, .5, .2)
for a, b in ((0, V.C1), (V.C2, V.T_CAM), (V.T_LLO - .5, TOT)): m.amb(guerra, a, b, .013)
for a, b, g in ((0, V.T_ENF, .020), (V.T_ENF, V.T_SUB + .2, .009), (V.T_SUB + .2, V.T_VER + .3, .020), (V.T_VER + .3, V.C1, .005), (V.T_ARR - .8, V.T_POP + .6, .017), (V.T_LLO - .1, TOT, .016)): m.amb(lluvia, a, b, g)
m.amb(hondo, V.T_DEB, V.C1, .030); m.amb(hondo, V.C2, V.T_ARR, .030); m.amb(hondo, V.T_CAM, V.T_BOC, .04); m.amb(campo, V.T_ESC, V.T_LLO, .012)
a = .3
while a < V.C1:
    if not (V.T_ENF < a < V.T_SUB or a > V.T_VER): gota(a, .035)
    a += rng.uniform(.18, .55)
for a in (1.0, 3.6, 7.4, 11.0, 15.2, 25.5, 29.0, V.T_LLO + 1.0, V.T_LLO + 3.4): canon(a + .10, .10, rng.uniform(-.6, .6))      # la artillería que se ve al fondo
# ---- 1: cava en el agua, la pala asoma, ¡pam! ----
for a in V.DIG:
    if a > -.1: agua(a + .16, .30)
    if a + .30 > 0: tierra(a + .30, .20); gemido(a + .30, .22, 210, 270, .05)
    if a + .52 > 0: fiu(a + .50, .22, 500, 1100, .10); agua(a + .80, .22); plof(a + .80, .16)
fiu(V.T_ALZ - .02, .60, 380, 1500, .10); chapa(V.T_ALZ + .1, .06, 1500, .3)
for k in range(3): cristal(V.T_ALZ + .08 + k * .31, .022 + .01 * k, 3520, .3)      # el destello de la mira
clic(V.T_PAM - .30, .13); disparo(V.T_PAM, 1.0); chapa(V.T_PAM + .012, .55, 1150, 1.2); cristal(V.T_PAM + .02, .12, 2637, 1.0); plof(V.T_PAM + .06, .2); gemido(V.T_PAM + .10, .22, 420, 560, .08); boing(V.T_MIR, .07, 320, 620, .28)
# ---- 2: el cubo ----
aire(V.T_TC - .05, .35, .16); A(m.creak(.16), V.T_TC, .10); fiu(V.T_CLO - .24, .22, 1500, 700, .14); chapa(V.T_CLO, .75, 640, .9); tac(V.T_CLO, .35); boing(V.T_CLO + .05, .12, 640, 230, .34); agua(V.T_CLO + .52, .36); chapa(V.T_CLO + .52, .12, 480, .4)
for k in range(4): gemido(V.T_AHO + .02 + k * .16, .13, 300 + 30 * (k % 2), 250, .05); agua(V.T_AHO + .05 + k * .3, .07) if k < 2 else None
fiu(V.T_HON - .26, .25, 500, 1100, .11); plof(V.T_HON, .65); tierra(V.T_HON, .42); gemido(V.T_HON + .10, .3, 300, 190, .07)
for k in range(4): plof(V.T_HON + .55 + k * .21, .06)      # el barro que le resbala
# ---- 3: ni levanta la vista ----
tierra(T0[2] + .45, .14); clic(V.T_NO, .10); fiu(V.T_AGU, .25, 500, 800, .05); aire(V.T_MAL - .1, .4, .08); cristal(V.T_MAL + .1, .05, 2349)
# ---- 4: el palo ----
agua(V.T_SUE + .12, .34); fiu(V.T_SUE + .15, .3, 420, 950, .10); fiu(V.T_CLA - .18, .16, 900, 400, .12); madera(V.T_CLA + .05, .45); tierra(V.T_CLA + .05, .30); agua(V.T_CLA + .05, .14); madera(V.T_CL2, .75); tac(V.T_CL2, .25); tierra(V.T_CL2 + .02, .30)
clic(V.T_MUE, .30); madera(V.T_MUE, .18); A(m.creak(.18), V.T_MUE + .06, .12)
temblor(V.T_ESC1, 1.15, .16)
for k in range(4): cuerda(V.T_ESC1 + .10 + k * .26, 196 * 2 ** (k * 3 / 12), .13); A(m.tone(98 * 2 ** (k * 3 / 12), .3, .02, .12), V.T_ESC1 + .10 + k * .26, .12)      # la madera que suena en los dientes
# ---- 5: risas y paraguas ----
carcajada(V.T_LLA - .4, 6, 205, .12); carcajada(V.T_LLA - .1, 5, 168, .09); aire(V.T_LLA + .22, .25, .12); tela(V.T_LLA + .38, .28, .25); carcajada(V.T_PO2 - .15, 4, 180, .07); carcajada(V.T_SAB + .15, 3, 180, .08)
# el del paraguas huele el palo (dos sorbidas), pierde el equilibrio y chapotea; el del flotador gira riéndose
for w_ in (.28, .54): aire(V.T_PO2 + w_, .17, .12, 1400, 5200)
fiu(V.T_SAB - .14, .22, 420, 900, .08, -.3); agua(V.T_SAB - .02, .26); gemido(V.T_SAB + .02, .28, 300, 440, .08); agua(V.T_SAB + .20, .20)
aire(V.T_PO2 - .1, .7, .07, 200, 1400); aire(V.T_PO2 + .62, .7, .07, 200, 1400)
clic(V.T_PA2 - .22, .11); disparo(V.T_PA2, .95); tela(V.T_PA2 + .015, .45, .25); boing(V.T_PA2 + .05, .12, 700, 240, .3); gemido(V.T_PA2 + .06, .2, 480, 640, .09); agua(V.T_PA2 + .20, .34)
# ---- 6: el capitán ----
aire(V.T_ENF - .25, .9, .30); cristal(V.T_ENF + .62, .06, 2093, .5); A(m.sweep(700, 420, .30, .2), V.T_ENF + .85, .06)      # sorbo de té
fiu(V.T_REL - .3, .25, 700, 1300, .07); anillo(V.T_REL - .05, .08, 2637, .6)
for k in range(9):
    a = V.T_REL + .05 + k * .30
    if a < V.T_SUB - .2: clic(a, .10 if k % 2 else .13)
gemido(V.T_BOS, .60, 230, 150, .13); aire(V.T_BOS + .05, .6, .08, 500, 2500); plof(V.T_BAL + .15, .12); tela(V.T_BAL + .12, .12)
# ---- 7: el barril ----
aire(V.T_SUB - .25, .9, .30); torrente(V.T_SUB + .5, V.T_BAR + .1, .10, 200, 2500, .4, .5); glugl(V.T_SUB + .7, V.T_BAR - .1, .05)
agua(V.T_BAR - .42, .45); agua(V.T_BAR + .02, .20); fiu(V.T_BAR - .5, .5, 300, 800, .10); A(m.creak(.3), V.T_BAR + .10, .14); madera(V.T_BAR + .30, .30); boing(V.T_BAR + .55, .07, 300, 560, .25); fiu(V.T_BAR + 1.0, .3, 500, 1000, .08)
fiu(V.T_HUN - .22, .24, 1400, 400, .16); agua(V.T_HUN + .13, .75); plof(V.T_HUN + .15, .7); tambor(V.T_HUN + .15, .55); madera(V.T_HUN + .20, .5); glugl(V.T_HUN + .2, V.T_HUN + .6, .10)
fiu(V.T_DEN + .02, .3, 500, 1100, .10); madera(V.T_DEN + .36, .4); plof(V.T_DEN + .36, .35)
for a in V.CAV: tierra(a + .16, .30); A(m.metal(1300, .2, .05), a + .14, .05); fiu(a + .42, .2, 600, 1200, .08); plof(a + .76, .22); agua(a + .80, .08)
# ---- 8: toc ----
madera(V.T_TOC, .95); tac(V.T_TOC, .6); A(m.tone(150, .7, .001, .3, harm=(1, 2.0, 3.1)), V.T_TOC, .45)
for a, g in ((V.T_TOC + .30, .6), (V.T_TOC + .52, .55), (V.T_MAD - .06, .75), (V.T_MAD + .20, .55)): madera(a, g); A(m.tone(150, .5, .001, .2, harm=(1, 2.0)), a, g * .4)
gemido(V.T_MAD + .35, .3, 260, 380, .05); cristal(V.T_MAD + .35, .05, 2349)
# ---- 9: «Verás»: el túnel ----
fiu(V.T_VER - .05, .75, 1300, 280, .24); aire(V.T_VER - .05, .8, .22, 120, 1500); tambor(V.T_TUN - .05, .7); A(m.tone(65, 1.4, .02, .6, harm=(1, 2, 3)), V.T_TUN - .05, .3); carcajada(V.T_TUN + .25, 4, 120, .10, .16)
a = (int(V.T_ENE * 1.35) + .60) / 1.35
while a < V.T_CAV + .5: tac(a, .30, ); tierra(a + .03, .22); a += 1 / 1.35      # el pico, en su golpe
aire(V.T_ENE - .1, .9, .14); a = V.T_ENE
while a < V.T_VOL + .7: madera(a, .06 + .06 * (a > V.T_CAV)); a += rng.uniform(.10, .17)      # el barril que rueda
aire(V.T_CAV + .25, .8, .14); carcajada(V.T_VOL + .1, 7, 132, .17, .15); carcajada(V.T_VOL + .5, 5, 190, .08, .13); fiu(V.T_VOL + .04, .3, 300, 900, .08); fiu(V.T_AIR, .35, 300, 1200, .12); tambor(V.T_AIR + .12, .35)
# ---- 10: la bañera ----
fiu(V.C1 - .08, .2, 600, 2300, .18); torrente(V.C1, V.T_TAP, .05, 400, 3000, .1, .1); gota(V.C1 + .4, .10); gota(V.C1 + .75, .10); carcajada(V.C1 + .35, 3, 260, .05)
A(m.layer(m.sweep(180, 900, .09, .06), m.hit(420, 200, .08, .05)), V.T_TAP + .02, .70); agua(V.T_TAP + .18, .36); glugl(V.T_TAP + .15, V.C2 - .1, .20, 130, 380); torrente(V.T_TAP + .1, V.C2 - .02, .16, 300, 3500, .1, .1)
# ---- 11: la mecha, las tablas, el salto, el abrazo ----
fiu(V.C2 - .08, .2, 2100, 500, .18); A(m.noise(.18, 1500, 8000, .002, .07), V.C2 + .12, .22); carcajada(V.C2 + .25, 4, 130, .09); psss(V.T_MEC, .30, .6)
def mecha_(a, b, g):
    while a < b: A(m.noise(.03, 3000, 12000, .0005, .010), a, g * rng.uniform(.6, 1.2)); a += rng.uniform(.03, .08)
mecha_(V.T_MEC, V.T_ARR - .6, .10); mecha_(V.T_ARR - .6, V.T_CAMB, .045); mecha_(V.T_CAM, V.T_APA, .11)
gemido(V.T_ECH - .1, .3, 300, 480, .08); pasos(V.T_ECH, V.T_ECH + .7, .09, .16)
for j, a in enumerate(V.T_ROM): madera(a, .80 + .05 * j); tac(a, .4); A(m.layer(m.noise(.14, 700, 6000, .0006, .05), m.hit(420, 130, .12, .05)), a, .45); [madera(a + .22 + rng.uniform(0, .25), .10) for _ in range(3)]; fuego(a, .5, .05 + .03 * j)
gemido(V.T_ROM[3] + .06, .18, 380, 560, .08); boing(V.T_SAL, .16, 260, 760, .34); fiu(V.T_SAL, .42, 500, 1300, .10); agua(V.T_FUE, .60); plof(V.T_FUE, .45); gemido(V.T_FUE + .2, .3, 300, 420, .05)
plof(V.T_ABZ + .05, .3); madera(V.T_ABZ + .06, .28); aire(V.T_BRL - .2, .5, .14); A(m.creak(.35), V.T_TIR - .05, .18); A(m.creak(.45), V.T_TIR + .40, .26); gemido(V.T_TIR, .45, 200, 330, .10); gemido(V.T_TIR + .5, .5, 240, 470, .13); temblor(V.T_TIR, V.T_POP - V.T_TIR, .36)
# ---- 12: ¡FUUUM! por capas: descorche, golpe hondo, tromba, remolino que gira, desagüe ----
b = V.T_POP; x = tt(2.2)
A(m.layer(m.sweep(120, 1100, .10, .07), m.hit(500, 90, .14, .07)), b, 1.0); A(np.sin(2 * np.pi * (34 * x + 70 * (1 - np.exp(-x * 12)) / 12)) * np.exp(-x * 1.7), b + .01, 1.0); A(m.noise(.4, 400, 7000, .001, .13), b, .6); torrente(b + .02, V.T_DIV + .3, .55, 90, 4500, .05, .5)
x = tt(2.0); A(m.band(rng.standard_normal(len(x)), 250, 1500) * (.5 + .5 * np.sin(2 * np.pi * (1.6 * x + .9 * x ** 2))) * np.minimum(1, x / .3) * np.minimum(1, (2 - x) / .3), b + .1, .16)      # el agua que da vueltas, cada vez más deprisa
glugl(b + .15, V.T_DIV + .2, .17, 110, 340); agua(b + .60, .5); plof(b + .60, .45); madera(b + .62, .55); gemido(b + .12, .5, 330, 560, .10); gemido(b + .9, .7, 520, 360, .09)
for a in (b + .8, b + 1.15, b + 1.5, b + 1.85): fiu(a, .3, 500, 1200, .07); madera(a + .1, .12)
carcajada(b + 1.45, 5, 165, .10); plof(b + V.SECA - .1, .45); tierra(b + V.SECA - .08, .30)
fiu(V.T_DIV, .60, 1700, 160, .30); aire(V.T_DIV, .7, .30, 80, 1200)
a = V.T_APA; canon(a - .08, .55); torrente(a - .1, V.T_ALC + .1, .55, 80, 5000, .05, .5); A(m.noise(.9, 3500, 13000, .003, .30), a, .55); psss(a + .1, .22, .9)      # la mecha, apagada: ¡pssss!
torrente(V.T_ALC - .5, V.T_BOC + .3, .55, 50, 2200, .5, .3); temblor(V.T_ALC - .4, V.T_BOC - V.T_ALC + .4, .34); pasos(V.T_ALC, V.T_PIL, .085, .20); pasos(V.T_ALC + .04, V.T_PIL + .2, .095, .15)
for j, (d, f) in enumerate(((0, 420), (.17, 260), (.34, 360))): gemido(V.T_PIL + d, .42, f, f * 1.45, .11); agua(V.T_PIL + d + .05, .28)
gemido(V.T_ALC + .1, .5, 360, 420, .06); gemido(V.T_ALC + .55, .5, 250, 300, .06)
b = V.T_ESC; A(m.layer(m.sweep(110, 700, .12, .09), m.hit(300, 60, .25, .12)), b - .10, .85); torrente(b - .08, V.T_TRI + .2, .42, 120, 5000, .04, .7); canon(b, .45); chapa(b + .34, .22, 900, .4); plof(b + .34, .45); gemido(b + .36, .25, 300, 200, .09)
for d, g in ((.36, .5), (.52, .55), (.76, .45)): agua(b + d, g); plof(b + d, g * .7)
for a in (b + .20, b + .34, b + .5): fiu(a, .3, 700, 1500, .06)
gemido(b + .1, .5, 420, 700, .08); glugl(b + .9, V.T_AHR + .6, .05); madera(V.T_AHR - .15, .2)
# ---- 13: los empapados ----
for k in range(6): gota(V.T_AHR + .2 + k * .27, .09)
A(m.sweep(900, 380, .55, .35), V.T_EMP + .16, .07); glugl(V.T_EMP + .15, V.T_EMP + .65, .05, 500, 1100); cristal(V.T_EMP + .85, .06, 2349, .4); gemido(tw(12, "son"), .4, 190, 150, .08)
# ---- 14: vuelve a llover ----
aire(V.T_LLO - .72, .9, .30); torrente(V.T_LLO + .3, V.TOT - .5, .018, 900, 5000, .6, .8); a = V.T_LLO + .2
while a < TOT - .3: gota(a, .045); a += rng.uniform(.14, .4)
gemido(V.T_LLO + .2, .35, 260, 200, .04); fiu(V.T_TAR - .1, .35, 450, 800, .07); tierra(V.T_TAR + .1, .16); boing(V.T_TAR + .3, .05, 300, 420, .2)
pasos(V.T_QUI - .72, V.T_QUI - .06, .15, .16); fiu(V.T_QUI - .02, .20, 700, 2200, .24); plof(V.T_QUI, .40); chapa(V.T_QUI + .02, .24, 1200, .5); gemido(V.T_QUI + .06, .22, 420, 600, .09)
for k in range(5): tierra(V.T_QUI + .15 + k * .09, .10)
chapa(V.T_PLA + .13, .34, 760, .7); tierra(V.T_PLA + .13, .30); tambor(V.T_PLA + .13, .3)
# ---- 15: «Eso… ni tocarlo» ----
cuerda(V.T_ESO - .02, 147, .4); cuerda(V.T_NI, 110, .4); z = ult(14); tambor(z + .10, .8); cuerda(z + .10, 73.4, .7); chapa(z + .12, .16, 1150, 1.0); gota(z + .55, .12)
# ---- mezcla ----
rms = lambda x: np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-6] ** 2)); n = int(TOT * SR)
mix = m.bed / rms(m.bed) * .05 + m.fx / (np.percentile(np.abs(m.fx), 99.9) + 1e-9) * .62
mix = np.tanh(mix[:n] * 1.25)
q = int(.35 * SR); mix[-q:] *= np.linspace(1, 0, q)[:, None]; mix *= .92 / np.abs(mix).max()
with wave.open(OUT, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
L = [20 * np.log10(np.sqrt(np.mean(mix[int(k * SR):int((k + 1) * SR)] ** 2)) + 1e-9) for k in range(int(TOT))]; print('dB por segundo:', ' '.join(f'{k}:{v:.0f}' for k, v in enumerate(L)))
