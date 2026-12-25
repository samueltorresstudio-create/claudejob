# audio95.py — sonido del 95 «La anilla» (sin voz): un efecto por acción en su fotograma + música debajo + ambiente por sitio. python3 audio95.py salida.wav
import os, sys, wave, json
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = '/home/user/claudejob/'
sys.path[:0] = [H, R + '.claude/skills/archivoraro/scripts', R + 'archivoraro_archivo/proyectos/82_cabezas_carton/video']
import video95 as V
from video95 import tw, ult, T0
from audio_core import Mix, SR
import musopts as MO
OUT = sys.argv[1]; WK = os.path.join(os.path.dirname(os.path.abspath(OUT)), 'audV95'); os.makedirs(WK, exist_ok=True)
TOT = V.TOT; json.dump({'total': TOT, 'cut': TOT - .03, 'ev': [], 'beats': []}, open(WK + '/events.json', 'w'))
m = Mix(WK, seed=95); rng = np.random.default_rng(95); tt = lambda d: np.arange(int(d * SR)) / SR; A = m.add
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
# ---- música: debajo de todo; se calla en el clic y en el segundo de silencio ----
MO.optA(m, 0, V.T_PEL - .1, .85); MO.optA(m, V.T_PEL, V.T_PZ - .05, .6, mel=False); MO.optA(m, V.T_PZ + .1, V.T_TUM - .05, .85); MO.optA(m, V.T_HIL - .3, V.T_ENF - .1, .8); MO.optA(m, V.T_ENF + .1, V.T_LLE - .1, .95)
MO.optA(m, V.T_EST, V.T_CAZ - .1, .45, mel=False); MO.optA(m, V.T_CAZ + .1, V.T_TIY - .1, .85); MO.optA(m, V.T_TIY + .1, V.T_TAP, .75, mel=False); MO.optA(m, V.T_CIE + .1, V.C1 - .05, .55, mel=False)
MO.optA(m, V.C1 + .1, V.C2 - .1, .85); MO.optA(m, V.C2 + .05, V.T_PE2, .6); MO.optA(m, V.T_AB2 - .5, V.T_UNA - .05, .75, mel=False); MO.optA(m, V.T_VUE + .1, V.T_DEDO - .05, .85); MO.optA(m, V.T_QUI, V.T_AFO - .10, 1.25)
# ---- ambiente por sitio ----
guerra = m.bed_noise(60, 420, .6, .15); campo = m.bed_noise(180, 1100, .5, .2); noche = m.bed_noise(300, 1500, .4, .12)
for a, b in ((0, V.C1), (V.C2, V.T_HAL + .05), (V.T_BUM, TOT)): m.amb(guerra, a, b, .016); m.amb(campo, a, b, .010)
m.amb(noche, V.C1, V.C2, .009); m.amb(campo, V.T_HAL, V.T_BUM, .0025)
for a in (1.1, 3.0, 5.9, 8.4, 11.3, 14.6, 17.2, 21.5, 26.9, 30.8, 34.9, 38.4, 48.9): canon(a + .12, .07, rng.uniform(-.6, .6))      # artillería a lo lejos, la que se ve al fondo
for w in np.arange(V.C1 + .2, V.T_FUE - .1, .62):
    for q in range(3): A(m.tone(4300, .05, .004, .03), w + q * .07, .012)      # grillos
# ametralladora: las mismas ráfagas que se ven
g_ = []; R_ = V.tiros(0)
for a in R_:
    if g_ and a - g_[-1][1] < .16: g_[-1][1] = a
    else: g_.append([a, a])
for a, b in g_:
    cerca = .24 if V.T_AME - .2 < a < V.T_SG else .15 if a < V.T_LAN + .3 else .075; rafaga(a, b + .09, cerca)
    if rng.random() < (.8 if a < V.T_SG else .35): rebote(b + .08, .07 if a < V.T_SG else .035)
    if a < V.T_LAN or a > V.T_SG: tierra(b + .12, .06)
# ---- 1: la lanza con la anilla ----
chapa(.42, .16, 1500, .4); boing(V.T_LAN - .60, .08, 420, 200, .3); aire(V.T_LAN - .22, .34, .3); fiu(V.T_LAN, .7, 420, 1500, .2); gemido(V.T_LAN - .18, .26, 230, 330, .07)
carcajada(V.T_AME + .1, 6, 150, .13); aire(V.T_SIN - .15, 1.1, .10, 200, 1200); anillo(V.T_ANI0, .16, 3100, 1.6); fiu(V.T_SG, V.T_TIN - V.T_SG, 1500, 520, .03)
# ---- 2: el sargento ----
aire(V.T_SG, .6, .12); pasos(V.T_SG + .02, V.T_SG + .62, .11, .17); boing(V.T_SG + .62, .07, 500, 260, .2)
tela(V.T_PEL, .30, .22); A(m.noise(.16, 1200, 7000, .002, .06), V.T_PEL, .22); gemido(V.T_PEL + .02, .5, 420, 610, .13); plof(V.T_PEL + .16, .3)
for k in range(5): gemido(V.T_ERA + .05 + k * .17, .13, 300 + 40 * (k % 2), 260, .045)
aire(V.T_KIC - .14, .2, .2); madera(V.T_KIC, .6); tac(V.T_KIC, .25); fiu(V.T_KIC + .04, .5, 500, 1500, .12); madera(V.T_KIC + .85, .22); cristal(V.T_TIN, .08, 3136); gemido(V.T_KIC + .3, .4, 380, 520, .05)
# ---- 3 y 4: ni parpadea · se tumba ----
aire(V.T_PZ, .5, .07); clic(V.T_REG, .10); clic(V.T_REG + .24, .08)
for k in range(2): plof(V.T_PRE + .16 + k * .2, .16)
cristal(V.T_PRE + .30, .07, 2349); pasos(V.T_RAR + .04, V.T_RAR + .74, .15, .13); fiu(V.T_RAR + .78, .3, 500, 900, .05)
fiu(V.T_TUM, .40, 900, 240, .22); plof(V.T_PLO, .75); tambor(V.T_PLO, .45); tierra(V.T_PLO + .03, .45); agua(V.T_PLO + .02, .14); boing(V.T_PLO + .12, .06, 180, 320, .25)
for k in range(6): tierra(V.T_PLO + .3 + rng.uniform(0, .6), .05)
for k in range(4): a = V.T_HIL + .15 + k * (V.T_DED - V.T_HIL) / 4.2; aire(a - .10, .2, .09, 900, 5000); cuerda(a, 294 * 2 ** (k * 3 / 12), .20)      # una nota por vuelta de hilo
fiu(V.T_DED, .65, 900, 3200, .07); cristal(V.T_DED + .1, .06, 2794)
# ---- 5: los burlones ----
pasos(V.T_BUR, V.T_BUR + .62, .12, .11); pasos(V.T_BUR + .08, V.T_BUR + .74, .13, .10); carcajada(V.T_BUR + .85, 6, 200, .09); aire(V.T_ELP - .02, .3, .22); fiu(V.T_ELP + .1, .35, 1500, 700, .10)
for k in range(6): clic(V.T_ELP + .36 + k * .055 * (1 + .1 * (k % 2)), .06)
carcajada(V.T_ELP + .3, 5, 215, .07); carcajada(V.T_PIC + .14, 3, 205, .09, .11)
chapa(V.T_TIG, .42, 1250, .9); cristal(V.T_TIG, .10, 2637); fiu(V.T_TIG - .08, .1, 3000, 1500, .2); boing(V.T_TIG + .06, .10, 700, 260, .3); plof(V.T_TIG + .16, .2)
# ---- 6: el portero ----
aire(V.T_ENF, .85, .26); aire(V.T_ENF + .75, .3, .05, 900, 5000); A(m.noise(.35, 1500, 6000, .15, .12), V.T_ENF + 1.15, .06); A(m.sweep(300, 420, .12, .1), V.T_ENF + 1.5, .07); gemido(V.T_FAC + .1, .7, 210, 150, .06)
for a, fl in ((V.T_P1, 1), (V.T_P2, 1.12)): fiu(a - .44, .42, 1500 * fl, 600, .16); guante(a, .62); tambor(a, .22)
fiu(V.T_P3 - .44, .42, 1700, 650, .16); chapa(V.T_P3, .5, 880, .8); boing(V.T_P3 + .02, .16, 300, 820, .36); guante(V.T_P3 + .40, .5)
for a in (V.T_P1 + .33, V.T_P2 + .31, V.T_DEV): aire(a - .06, .24, .24); fiu(a, .42, 600, 1500, .16)
for a in (V.T_P1 + .85, V.T_P2 + .83): canon(a, .32, .3); tierra(a + .1, .12)
for a in (V.T_P1 + .08, V.T_P3 + .08): carcajada(a, 3, 185, .06, .12)
carcajada(V.T_DEV + .08, 4, 150, .10); fiu(V.T_DEV + .05, .5, 1500, 380, .14); guante(V.T_LLE, .4); gemido(V.T_LLE + .08, .26, 300, 460, .10)
b = V.T_SZB; canon(b, .95); tambor(b, .5); A(m.noise(1.2, 60, 1200, .002, .4), b, .45)
for k in range(8): tierra(b + .15 + rng.uniform(0, .7), .11)
gemido(b + .74, .16, 260, 200, .07); A(m.noise(.12, 700, 4000, .004, .05), b + .74, .14); chapa(b + .06, .14, 1300, .3)
# ---- 7: la rebozada ----
aire(V.T_EST, .6, .24); fiu(V.T_PLF - .5, .5, 1900, 420, .2); agua(V.T_PLF, .55); plof(V.T_PLF, .5); tambor(V.T_PLF, .25)
a = V.T_PLF + .12
while a < V.T_CAZ - .32: tierra(a, .16 * rng.uniform(.7, 1.2)); a += rng.uniform(.07, .14)
fiu(V.T_CAZ - .3, .28, 500, 1200, .13); guante(V.T_CAZ, .6); plof(V.T_CAZ, .3); boing(V.T_CAZ + .3, .09, 300, 720, .3); clic(V.T_ANI, .16); anillo(V.T_ANI, .24, 3100, 1.8)
# ---- 8: se parte de risa ----
carcajada(V.T_RIS + .06, 9, 172, .20, .125, 1.012); carcajada(V.T_RIS + .5, 6, 330, .06, .13)
for k in range(3): plof(V.T_NI + .10 + k * .165, .26); 
carcajada(V.T_NI + .02, 4, 140, .15, .16); carcajada(V.T_NI + .6, 6, 310, .06, .12); aire(V.T_NI + .30, .3, .10); plof(V.T_SAB + .12, .45); gemido(V.T_SAB + .13, .2, 420, 300, .06); carcajada(V.T_SAB + .26, 4, 178, .14, .12)
tela(V.T_ESTA + .16, .16, .3); aire(V.T_ABR - .12, .3, .16); A(m.creak(.28), V.T_ABR, .16); madera(V.T_ABR + .24, .5); chapa(V.T_ABR + .25, .10, 700, .3); aire(V.T_ABR + .3, .3, .10); chapa(V.T_MET + .12, .30, 1050, .5); madera(V.T_MET + .13, .3)
for k in range(5): anillo(V.T_MET + .16 + k * .06, .03, 2600 + 260 * k, .4)
for k in range(4): plof(V.T_MET + .36 + k * .13, .06)
# ---- 9: ¡tira ya! ----
aire(V.T_TIY - .02, .8, .24); w = V.T_TIY + .5
gemido(tw(8, "«¡Tira"), .22, 380, 440, .08); gemido(tw(8, "ya!»,"), .34, 470, 640, .11); plof(tw(8, "ya!»,") + .14, .3); plof(V.T_SUP + .22, .3); gemido(V.T_SUP + .3, .5, 400, 300, .06)
for k in range(9): A(MO.pluck(196 * 2 ** (k * 1 / 12), .3), V.T_SUP + .15 + k * .19 - .006 * k * k, .07 + .010 * k)      # la espera sube de tono
gemido(V.T_TOD + .34, .55, 460, 300, .08); clic(V.T_TOD, .08)
# ---- 10: la tapa ----
aire(V.T_TAP - .02, .75, .22); A(m.creak(.2), V.T_CIE - .24, .14); madera(V.T_CIE, .95); tambor(V.T_CIE, .55); chapa(V.T_CIE + .02, .20, 520, .5)
for k in range(6): plof(V.T_CIE + .30 + k * .105 + .02 * (k % 2), .13)
cuerda(V.T_ERR - .55, 98, .4); fiu(V.T_ERR - .5, .5, 700, 2600, .05); cristal(V.T_ERR, .05, 1568)
# ---- «Verás» ----
fiu(V.C1 - .10, .22, 600, 2300, .2); fuego(V.C1, V.T_FUE - V.C1, .05)
for a in np.arange(V.C1 + .05, V.T_FUE, .11): A(m.noise(.02, 3500, 12000, .0005, .008), a + rng.uniform(0, .07), .05)      # la bengala chisporrotea
fiu(V.T_CHI, .40, 1100, 500, .08); cristal(V.T_CHI + .42, .05, 3520, .3); cristal(V.T_CHI + .74, .04, 3951, .3); psss(V.T_NAD - .05, .16, .9); A(m.sweep(420, 300, .16, .1), V.T_NAD + .1, .10); A(m.sweep(330, 220, .22, .14), V.T_NAD + .28, .10)
fiu(V.T_CAJ - .42, .42, 1300, 600, .08); clic(V.T_CAJ, .18); psss(V.T_CAJ, .2, .8); temblor(V.T_CAJ + .05, V.T_FUE - V.T_CAJ - .05, .34)
canon(V.T_FUE, .7); tambor(V.T_FUE, .45); fuego(V.T_FUE, V.C2 - V.T_FUE, .22)
for j, d in enumerate((0, .10, .22, .40, .58, .80, 1.0, 1.2)):
    a = V.T_FUE + d
    if a < V.C2 - .1: fiu(a, .5, 700 + 60 * j, 2700 + 130 * j, .13)
    if a + .62 < V.C2 - .02:
        canon(a + .62, .30, rng.uniform(-.5, .5))
        for k in range(5): cristal(a + .68 + rng.uniform(0, .35), .016, rng.choice([2093, 2637, 3136, 3951]), .5)
# ---- 12: cien granadas ----
fiu(V.C2 - .10, .22, 2100, 500, .2); A(m.creak(.4), V.C2 + .1, .10); carcajada(V.T_CIEN + .1, 4, 150, .12)
for k in range(12): anillo(V.C2 + .25 + k * .06, .022, 2300 * 2 ** (k * 2 / 12) / (1 + (k > 7)), .5)
madera(V.T_CI2, .85); tambor(V.T_CI2, .4)
# ---- 13: tira… clic ----
aire(V.T_PE2, .8, .22); cuerda(V.T_PE2 + .5, 82, .3); A(m.creak(.35), V.T_TIR - .34, .10); cuerda(V.T_TIR, 330, .55); cuerda(V.T_TIR + .01, 331.5, .4); fiu(V.T_TIR, .42, 700, 3400, .24)
A(m.layer(m.tone(2100, .05, .0004, .03), m.noise(.03, 1500, 8000, .0004, .016), m.hit(520, 240, .06, .035)), V.T_CLI, .62); anillo(V.T_CLI + .015, .30, 3100, 2.0, 1.0)      # sin batido: sonaba «tuctuctuc»
psss(V.T_CLI + .25, .05, 1.0)
gemido(V.T_CLI + .22, .22, 190, 260, .05)
for a in (V.T_CLI + .82,): anillo(a, .10, 2900, .7); plof(a, .10)
# ---- 14: ¿cuál? ----
aire(V.T0[13] - .05, .3, .14); A(m.creak(.16), V.T_AB2, .16); madera(V.T_AB2 + .18, .7); tambor(V.T_AB2 + .18, .3); gemido(V.T_AB2 + .25, .4, 200, 300, .06)
q = V.T_CG; j = 0
while q < V.T_UNA - .1:
    chapa(q + .11, .15, 900 + 120 * (j % 3), .25); fiu(q + .20, .25, 600, 1300, .11); q += .25; j += 1
    if j > 2: madera(q + .1, .16); chapa(q + .12, .10, 1300, .3)
for k in range(6): A(m.layer(m.noise(.07, 200, 1100, .02, .03), m.sweep(260 + 20 * k, 330 + 20 * k, .06, .05) * .7), V.T_UNA + .20 + k * .21, .12)      # el ayudante, de puntillas
clic(V.T_UNA + .02, .2); clic(V.T_UNA + .68, .2); fiu(V.T_CUA - .1, .3, 600, 1300, .14); temblor(V.T_CG, V.T_HAL - V.T_CG - .02, .22)
for k in range(4): chapa(V.T_CUA + .02 + k * .075, .16, 850 + 90 * k, .2)
# el segundo de silencio: solo la mecha y una gota de sudor
psss(V.T_HAL + .05, .045, 1.3); clic(V.T_HAL + .66, .05)
# ---- 15: ¡BUM! por capas: chasquido, golpe hondo, cuerpo, aire que vuelve, escombros, cámara lenta ----
b = V.T_BUM; x = tt(3.4)
A(m.noise(.07, 1800, 14000, .0003, .02), b, 1.0); A(np.sin(2 * np.pi * (28 * x + 78 * (1 - np.exp(-x * 10)) / 10)) * np.exp(-x * 1.25), b, 1.15); A(m.noise(2.8, 40, 850, .003, .95), b, .95); A(m.noise(.5, 500, 6500, .001, .16), b, .85); canon(b + .14, .7); canon(b + .38, .6, -.3); canon(b + .66, .45, .3)
for k in range(34): tierra(b + .45 + rng.uniform(0, 2.3) ** 1.0, .13)
for k in range(9): chapa(b + .4 + rng.uniform(0, 2.0), .10, rng.uniform(500, 1500), .4)
gemido(b + .22, 1.1, 300, 640, .12); gemido(b + .34, 1.0, 460, 820, .08); aire(V.T_SAL, 1.2, .16, 150, 900)
for k, s in enumerate((0, 4, 7, 11, 14, 11, 7, 4)): A(MO.pluck(MO.NT(s, 523)), V.T_SAL + .15 + k * .19, .10)      # flotando
fiu(V.T_SAL + 1.1, V.T_VUE - V.T_SAL - .85, 1500, 330, .22); gemido(V.T_VUE - .75, .55, 620, 380, .10); aire(V.T_VUE - .5, .7, .16)
# ---- 16: vuelve la anilla, cada bote con su sonido ----
VB = V.VB; fiu(VB[0][0], .8, 2400, 900, .06)
tierra(VB[1][0], .34); anillo(VB[1][0], .22, 2794, 1.0); tac(VB[2][0], .4); anillo(VB[2][0], .24, 3136, 1.0); chapa(VB[3][0], .55, 950, .9); anillo(VB[3][0], .24, 3520, 1.2)
fiu(V.T_AG - .32, .3, 900, 260, .2); agua(V.T_AG, .7); plof(V.T_AG, .7); tambor(V.T_AG, .5); gemido(VB[3][0] + .02, .2, 330, 240, .08)
tierra(VB[4][0], .22); anillo(VB[4][0], .16, 2637, .6); a = VB[4][0] + .06
while a < VB[5][0]: A(m.noise(.03, 1800, 7000, .001, .012), a, .10); a += rng.uniform(.035, .055)      # rueda de canto
boing(VB[5][0], .14, 420, 980, .3); anillo(VB[5][0], .12, 3136, .6); chapa(VB[6][0], .5, 1400, .8); anillo(VB[6][0], .20, 3729, 1.0); fiu(VB[6][0] + .02, V.T_DEDO - VB[6][0] - .04, 900, 2200, .08)
clic(V.T_DEDO, .22); a = V.T_DEDO + .05; k = 0
while a < V.T_ENC - .05: anillo(a, .10 + .02 * k, 2637 * 2 ** (k * 2 / 12), .35, 1.0); a += (.13 - .012 * k) * rng.uniform(.75, 1.25); k += 1      # da vueltas en el dedo, cada vez más pequeña
clic(V.T_ENC, .40); plof(V.T_ENC, .24); anillo(V.T_ENC, .34, 4186, 2.0, 1.0)
for k, s in enumerate((0, 4, 7, 12)): A(MO.pluck(MO.NT(s, 784)), V.T_ENC + .05 + k * .06, .14)
A(m.sweep(420, 150, V.HU1 - V.HU0, .3), V.HU0 + .05, .09); agua(V.HU0 + .12, .10)      # se hunde: glub
# ---- 17: final en serio ----
pasos(T0[16] - .06, T0[16] + .5, .13, .15); aire(T0[16] + .08, .5, .09); tela(V.T_QUI + .16, .22, .25); boing(V.T_QUI + .18, .06, 300, 480, .2); aire(V.T_CAS + .05, .35, .10); plof(V.T_CAS + .40, .22)
for k, s in enumerate((0, 4, 7, 5)): A(MO.pluck(MO.NT(s - 12, 392), .8), V.T_ENH + k * .32, .42); cuerda(V.T_ENH + k * .32, 98 * (1, 1.26, 1.5, 1.335)[k], .16)      # cuatro notas de boda, muy serias
gemido(V.T_CAS + .3, .3, 180, 150, .03); cristal(V.T_AFO + .1, .14, 3136); cuerda(V.T_AFO - .02, 147, .40); A(MO.pluck(588, .8), V.T_AFO - .02, .34)
z = ult(16); tambor(z + .12, .8); cuerda(z + .12, 98, .65); cristal(z + .34, .12, 3136, .9); anillo(z + .34, .16, 4186, .9); carcajada(z + .30, 4, 230, .05, .12)
# ---- mezcla ----
rms = lambda x: np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-6] ** 2)); n = int(TOT * SR)
mix = m.bed / rms(m.bed) * .05 + m.fx / (np.percentile(np.abs(m.fx), 99.9) + 1e-9) * .62
i0, i1 = int((V.T_HAL + .04) * SR), int((V.T_BUM - .01) * SR); mix[i0:i1] = mix[i0:i1] * np.minimum(1, .42 + .58 * np.exp(-np.arange(i1 - i0) / SR * 5))[:, None]      # el segundo de silencio
mix = np.tanh(mix[:n] * 1.25)
q = int(.35 * SR); mix[-q:] *= np.linspace(1, 0, q)[:, None]; mix *= .92 / np.abs(mix).max()
with wave.open(OUT, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
L = [20 * np.log10(np.sqrt(np.mean(mix[int(k * SR):int((k + 1) * SR)] ** 2)) + 1e-9) for k in range(int(TOT))]; print('dB por segundo:', ' '.join(f'{k}:{v:.0f}' for k, v in enumerate(L)))
