# audio96.py — sonido del 96 (sin voz): un efecto por acción + música + ambiente por sitio. python3 audio96.py salida.wav
import os, sys, wave, json
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(H, '../../../..')) + '/'
sys.path[:0] = [H, R + '.claude/skills/archivoraro/scripts', R + 'archivoraro_archivo/proyectos/82_cabezas_carton/video']
import video96 as V
from audio_core import Mix, SR
import musopts as MO
OUT = sys.argv[1]; WK = os.path.join(os.path.dirname(os.path.abspath(OUT)), 'audV'); os.makedirs(WK, exist_ok=True)
TOT = V.TOT; json.dump({'total': TOT, 'cut': TOT - .03, 'ev': [], 'beats': []}, open(WK + '/events.json', 'w'))
m = Mix(WK, seed=96); rng = np.random.default_rng(96); tt = lambda d: np.arange(int(d * SR)) / SR; A = m.add
# ---- instrumentos ----
def tambor(w, g=.35): x = tt(.7); A(np.sin(2 * np.pi * (62 * x + 60 * (1 - np.exp(-x * 22)) / 22)) * np.exp(-x * 6), w, g)
def fiu(w, d, f0, f1, g=.1): A(m.layer(m.sweep(f0, f1, d, d * .7) * .5, m.noise(d, 1200, 7000, d * .4, d * .4) * .8), w, g)
def cristal(w, g=.05, f=2637): A(m.layer(m.tone(f, 1.0, .001, .6, harm=(1, 2.76)), m.tone(f * 1.5, .7, .001, .4)), w, g)
def plof(w, g=.2): A(m.layer(m.hit(210, 70, .16, .09), m.noise(.18, 200, 1600, .004, .09)), w, g)
def paso(w, g=.07): A(m.layer(m.hit(140, 60, .1, .07), m.noise(.06, 300, 2500, .002, .05) * .7), w, g)
def boing(w, g=.14, f0=220, f1=760, d=.36): x = tt(d); A(m.sweep(f0, f1, d, d * .8) * (1 + .4 * np.sin(2 * np.pi * 21 * x)), w, g)
def clic(w, g=.18): A(m.layer(m.tone(2100, .04, .0005, .025), m.noise(.025, 1800, 7000, .0005, .018), m.hit(420, 240, .05, .03) * .6), w, g)
def risa(w, f=392, g=.06, n=5):
    for k in range(n): A(MO.pluck(MO.NT(7 + 2 * (k % 5), f)), w + k * .11 + rng.uniform(-.012, .012), g)
def tela(w, g=.25, d=.35): A(m.layer(m.noise(d, 250, 2600, .008, d * .4), m.hit(150, 70, .16, .09) * .6), w, g)
def madera(w, g=.35, f=150): A(m.layer(m.hit(f * 1.73, f * .73, .16, .08), m.tone(f, .25, .001, .11, harm=(1, 2.3, 3.9)) * .5, m.noise(.05, 600, 4000, .0008, .03)), w, g)
def tierra(w, g=.2): A(m.layer(m.noise(.32, 180, 2400, .01, .13), m.hit(120, 60, .14, .08) * .6), w, g)
def hojas(w, d=.5, g=.12): A(m.noise(d, 1800, 9000, d * .25, d * .35), w, g)
def tiro(w, g=.5, lejos=0):   # disparo por capas: chasquido, cuerpo y eco en la selva
    A(m.layer(m.noise(.05, 1500, 9000, .0004, .02), m.hit(190, 46, .30, .13) * 1.1, m.noise(.28, 120, 1800, .001, .09) * .9), w, g)
    for k, (d, q) in enumerate(((.17, .26), (.36, .15), (.60, .08))): A(m.noise(.35, 100, 1100 - 200 * k, .02, .16), w + d, g * q)
def zumb(w, g=.16): A(m.sweep(3600, 900, .09, .07) + m.noise(.09, 2500, 9000, .01, .04)[:int(.09 * SR)] * .5, w, g)      # la bala que pasa
def cerrojo(w, g=.2): clic(w, g); A(m.metal(1500, .12, .03), w + .05, g * .6); clic(w + .17, g * 1.1)
def chapa(w, g=.3, f=900): A(m.layer(m.metal(f, .55, .16), m.noise(.04, 1500, 8000, .0005, .02) * .6), w, g)
def cuchara(w, g=.16): A(m.layer(m.tone(3100, .7, .0008, .28, harm=(1, 2.71)), m.tone(4400, .4, .0008, .15)), w, g)
def loro(w, g=.12, f=1300): x = tt(.24); A(np.tanh(3 * np.sin(2 * np.pi * np.cumsum(f * (1 + .35 * np.sin(np.pi * x / .24)) + 160 * np.sin(2 * np.pi * 70 * x)) / SR)) * np.sin(np.pi * x / .24) ** .6, w, g)
def temblor(w, d, g=.3): x = tt(d); A((np.sin(2 * np.pi * 36 * x) + .5 * np.sin(2 * np.pi * 53 * x + 1)) * (x / d) ** 1.3 * (.8 + .2 * np.sin(2 * np.pi * 7 * x)), w, g)
def fuego(w, d, g=.12): n = m.noise(d, 90, 1400, .03, d * .5); x = tt(d)[:len(n)]; A(n * (.7 + .3 * np.sin(2 * np.pi * 9 * x)), w, g)
def latido(w, g=.4): A(m.hit(74, 40, .24, .11), w, g); A(m.hit(62, 36, .24, .11), w + .17, g * .7)
def pajaro(w, g=.03):
    f = rng.uniform(2200, 3900); q = 0
    for k in range(int(rng.integers(2, 5))): A(m.sweep(f * rng.uniform(.9, 1.1), f * rng.uniform(1.1, 1.5), .08, .06), w + q, g); q += rng.uniform(.09, .2)
def grillo(w, g=.012):
    for k in range(int(rng.integers(2, 5))): A(m.tone(4300, .05, .004, .03), w + k * .065, g)
def tira(w, k, g=.42):   # metal que se rasga y se dobla: cada tira, un tono más alto
    d = .24; x = tt(d); f = 210 * 2 ** (k * 2.4 / 12); A(np.tanh(2.5 * np.sin(2 * np.pi * np.cumsum(f * (1 + 1.5 * (x / d) ** 1.6)) / SR)) * (.6 + .4 * np.sin(2 * np.pi * 47 * x)) * np.sin(np.pi * np.minimum(1, x / d)) ** .5, w, g * .62)
    A(m.noise(d, 900, 6500, .05, .11), w, g * .7); A(m.layer(m.metal(620 * 2 ** (k * 2.4 / 12), .6, .22), m.hit(300, 130, .1, .05)), w + d - .02, g * .75)
# ---- música: se calla para la tensión y vuelve en el remate ----
MO.optA(m, .02, V.T_ZO, .85); MO.optA(m, V.T_ZO, V.T_VU, .5, mel=False); MO.optA(m, V.T_VU, V.T_IN, .8); MO.optA(m, V.T_IN, V.T_NO, .6, mel=False); MO.optA(m, V.T_NO, V.T_MO, .85); MO.optA(m, V.T_MO, V.T_AR, .9)
MO.optA(m, V.T_AR, V.T_CRE - .1, .6, mel=False); MO.optA(m, V.T_CRE, V.T_CA, .95); MO.optA(m, V.T_CA, V.T_SO, .7, mel=False); MO.optA(m, V.T_SO, V.C1 - .05, .85); MO.optA(m, V.C1 + .05, V.T_HAS, .85); MO.optA(m, V.T_HAS, V.C2 - .05, .6, mel=False)
MO.optA(m, V.C2, V.T_MI, .55, mel=False); MO.optA(m, V.T_CLO + .3, V.T_FIN - .15, .5, mel=False); MO.optA(m, V.T_FIN + .12, TOT - .05, .9)
# ---- ambiente por sitio ----
def sitio(a, b, lo, hi, g, f=.25): m.amb(m.bed_noise(lo, hi, .25, .17), a, b, g, f)
for a, b in ((0, V.T_NO + .3), (V.T_DEJ + .3, V.C1), (V.T_AP + .4, V.T_CON), (V.T_BUM + .5, TOT)):
    sitio(a, b, 250, 1400, .042); sitio(a, b, 4200, 7500, .016); w = a + rng.uniform(.3, 1)
    while w < b - .4: pajaro(w, .020); w += rng.uniform(.9, 2.6)
for a, b in ((V.T_NO + .2, V.T_DEJ + .5), (V.C2, V.T_AP + .5)):
    sitio(a, b, 150, 900, .034); w = a + .2
    while w < b - .3: grillo(w); w += rng.uniform(.35, .8)
sitio(V.C1, V.C2, 120, 500, .025); sitio(V.T_CON, V.T_TUB, 60, 260, .035); sitio(V.T_TUB, V.T_BUM, 40, 180, .05, .1)
# ---- 1: la caja, y las balas que le pasan por encima ----
fiu(0, .30, 900, 380, .10); madera(.30, .55); A(m.metal(1200, .5, .12), .31, .14); tierra(.32, .22)
tiro(V.T_P1, .55); zumb(V.T_P1 + .01, .22); hojas(V.T_P1 + .05, .45, .20); clic(V.T_P1 + .05, .14); loro(V.T_P1 + .22, .09)
A(m.creak(.24), V.T_AB, .16); madera(V.T_AB + .22, .25, 210); cristal(V.T_AB + .20, .10, 2093); cristal(V.T_AB + .28, .08, 2637); clic(V.T_AB + .75, .10); clic(V.T_AB + .98, .08)
fiu(V.T_ZO, .34, 260, 1900, .30); cerrojo(V.T_P2 - .35, .22); tiro(V.T_P2, .75); fiu(V.T_VU, .30, 1900, 260, .28); zumb(V.T_P3, .3); tiro(V.T_P3, .35); hojas(V.T_P3 + .12, .4, .22); clic(V.T_P3 + .12, .16)
# ---- 2 y 3: el sargento ----
boing(V.T_SA, .16, 180, 620, .32); fiu(V.T_SA + .1, .35, 400, 1200, .12); plof(V.T_SA + .55, .42); tambor(V.T_SA + .55, .25); tela(V.T_AGA, .34)
for k in range(5): tela(V.T_AGA + .28 + k * .285 + rng.uniform(-.02, .02), .13, .18)
tiro(V.T_UNO, .5); zumb(V.T_UNO + .02, .2); tierra(V.T_UNO + .07, .34); boing(V.T_UNO + .06, .08, 420, 200, .25); fiu(V.T_TU - .2, .24, 600, 1200, .10); clic(V.T_MUN, .10)
tela(V.T_IN - .05, .16); tela(V.T_GOR, .12, .2); fiu(V.T_ES, .3, 500, 900, .06); boing(V.T_ES + .8, .06, 300, 520, .2)
tiro(V.T_POC, .55); zumb(V.T_POC + .01, .22); clic(V.T_POC + .04, .26); A(m.noise(.5, 2500, 8000, .02, .25) * (1 + np.sign(np.sin(2 * np.pi * 26 * tt(.5)))) * .5, V.T_POC + .06, .13); boing(V.T_POC + .08, .09, 260, 640, .3); loro(V.T_POC + .3, .08, 1500)
# ---- 4: la noche y el camino ----
fiu(V.T_NO, .7, 1500, 420, .18)
w = V.T_NO + .5
while w < V.T_BRI - .1: A(m.sweep(1500, 2300, .13, .09) * .5 + m.noise(.13, 2500, 8000, .04, .05)[:int(.13 * SR)], w, .11); w += rng.uniform(.17, .25)      # el trapo que chirría
fiu(V.T_BRI - .02, .22, 700, 1700, .09); cristal(V.T_BRI + .16, .15, 2637); cristal(V.T_BRI + .22, .10, 3520); A(m.sweep(900, 1900, .07, .05), V.T_BRI + .48, .16)      # el beso
fiu(V.T_DEJ, .7, 420, 1300, .16); A(m.creak(.25), V.T_DEJ + .06, .12)
for a in (V.T_DEJ + .20, V.T_DEJ + .43, V.T_DEJ + .66, V.T_DEJ + .90): paso(a, .16)
madera(V.T_SOL + .26, .6); tambor(V.T_SOL + .26, .28); tierra(V.T_SOL + .28, .3)
for k in range(6): cuchara(V.T_SOL + .42 + k * .07 + rng.uniform(0, .03), .07)
plof(V.T_SOL + 1.05, .22); A(m.creak(.12), V.T_SOL + 1.05, .10)
for k, f in enumerate((5, 7, 9, 12, 9)): A(MO.pluck(MO.NT(f, 440)), V.T_SOL + 1.45 + k * .13, .09)      # silba disimulando
for a in np.arange(V.T_SOL + 1.55, V.T_MO + .3, .19): paso(a, .13)
# ---- 5: «el Rey Mago» ----
fiu(V.T_MO, .65, 1300, 380, .20); tela(V.T_REY + .05, .20)
for k, f in enumerate((392, 523, 659)): A(m.tone(f, .30, .02, .16, harm=(1, 2, 3, 4)), V.T_REY + .06 + k * .11, .09)      # fanfarria de broma
for a, f in ((V.T_REY + .45, 392), (V.T_REY + 1.1, 494), (V.T_REY + 1.75, 440), (V.T_PAL + .1, 494)): risa(a, f, .055, 6)
for k in range(3): plof(V.T_YAM + .15 + k * (V.T_PAL - .15 - V.T_YAM) / 3, .26); tela(V.T_YAM + .14 + k * (V.T_PAL - .15 - V.T_YAM) / 3, .10, .15)
for a in (V.T_PAL + .05, V.T_PAL + .25): chapa(a, .13, 520)
# ---- 6: la cuerda y las cien balas ----
fiu(V.T_AR, .85, 260, 1700, .24)
for k, a in enumerate(V.TIR): A(m.creak(.26), a, .20); tela(a, .16, .22); fiu(a, .26, 280 + 40 * k, 520 + 60 * k, .08); plof(a + .05, .10)
madera(V.T_CRE - .02, .34); fiu(V.T_CRE, .28, 500, 1300, .14); boing(V.T_CRE + .02, .10, 300, 900, .3)
for k, f in enumerate((1047, 1319, 1568, 2093)): cristal(V.T_CRE + .28 + k * .07, .08, f)
cristal(V.T_CIEN + .05, .08, 2637); cristal(V.T_CIEN + .35, .08, 3136)
for a in (V.T_CIEN + .34, V.T_CIEN + .76, V.T_GRA + .44): plof(a, .26); A(m.creak(.10), a, .08)
risa(V.T_CIEN + .35, 330, .07, 8); fiu(V.T_GRA - .1, .3, 500, 1500, .14)
for k in range(16): cuchara(V.T_GRA + .25 + rng.uniform(0, .65), .05)
loro(V.T_CIEN + .5, .09, 1200); loro(V.T_GRA + .1, .09, 1450)
# ---- 7 y 8: la trinchera ----
fiu(V.T_CA, .8, 1700, 260, .24); boing(V.T_ASO, .12, 240, 700, .3)
for q in (.42, .80, 1.18, 1.46): plof(V.T_ASO + q, .09); A(MO.pluck(MO.NT(int(5 + q * 5), 392)), V.T_ASO + q, .06)
tiro(V.T_PAM, .78); zumb(V.T_PAM + .01, .2); chapa(V.T_PAM + .05, .55, 760); cuchara(V.T_PAM + .10, .30); fiu(V.T_PAM + .12, .6, 1200, 2600, .06); boing(V.T_PAM + .12, .07, 240, 480, .3); cuchara(V.T_PAM + 1.15, .08)
fiu(V.T_ESA - .3, .25, 900, 450, .08); fiu(V.T_CAF, .18, 800, 350, .10); boing(V.T_CAF + .04, .12, 280, 760, .3)
for q in (.45, .80, 1.08): plof(V.T_CAF + q, .08); A(MO.pluck(MO.NT(int(7 + q * 5), 392)), V.T_CAF + q, .06)
tiro(V.T_PA2, .78); zumb(V.T_PA2 + .01, .2); chapa(V.T_PA2 + .05, .60, 1180); clic(V.T_PA2 + .10, .24); hojas(V.T_PA2 + .12, .5, .14); boing(V.T_PA2 + .12, .07, 260, 520, .3)
A(m.noise(1.4, 400, 3200, .15, .7), V.T_PA2 + .15, .09)
for k in range(16): f = rng.uniform(500, 1300); A(m.sweep(f, f * 1.8, .06, .04), V.T_PA2 + .25 + rng.uniform(0, 1.0), .05)      # chorritos de café
# ---- 9: sonríe y recarga ----
fiu(V.T_SO, .75, 300, 1800, .22); cristal(V.T_LAN - .55, .06, 2349); clic(V.T_LAN, .16); d_ = V.T_REC - .12 - V.T_LAN; x = tt(d_); A(np.sin(2 * np.pi * np.cumsum(1500 + 900 * np.sin(np.pi * x / d_)) / SR) * (.5 + .5 * np.sin(2 * np.pi * 12 * x)) * np.sin(np.pi * x / d_), V.T_LAN, .10)
cristal(V.T_LAN + .24, .13, 2637); clic(V.T_REC - .12, .22); clic(V.T_REC + .22, .34); A(m.metal(900, .2, .06), V.T_REC + .24, .22); clic(V.T_REC + .42, .42); A(m.metal(620, .25, .08), V.T_REC + .43, .28); cristal(V.T_REC + .56, .10, 3136)
# ---- 10: los bombones ----
fiu(V.C1 - .08, .22, 600, 2300, .20)
for a in (V.C1 + .12, V.C1 + .55, V.C1 + 1.0, V.C1 + 1.5, V.T_TOD, V.T_TOD + .30, V.T_TOD + .60): plof(a, .10); A(MO.pluck(MO.NT(int(rng.integers(5, 14)), 523)), a, .07)
fiu(V.T_HAS - .5, .5, 400, 900, .07); A(m.noise(.10, 1500, 7000, .005, .05), V.T_HAS - .03, .16); fiu(V.T_HAS, .35, 500, 1000, .07); A(m.noise(.14, 700, 5000, .002, .05), V.T_MU, .34)
for a in np.arange(V.T_MU + .2, V.T_PIC - .1, .21): A(m.noise(.08, 300, 2200, .01, .04), a, .13)
A(m.sweep(500, 1500, .25, .3), V.T_PIC - .22, .10); fuego(V.T_PIC, V.C2 - V.T_PIC - .02, .62); A(m.noise(.4, 700, 7000, .01, .2), V.T_PIC, .30); tambor(V.T_PIC, .4); risa(V.T_PIC + .15, 523, .07, 5)
# ---- 11: la bala por dentro ----
fiu(V.C2 - .08, .22, 2100, 500, .20)
for a in (V.C2 + .72, V.C2 + 1.0): chapa(a, .16, 1900)
A(m.creak(.30), V.T_CAMB - .35, .15); fiu(V.T_CAMB, .28, 500, 1500, .16); chapa(V.T_CAMB + .05, .22, 1320); A(m.noise(1.6, 2500, 9000, .3, .8), V.T_CAMB + .15, .05)
for k, f in enumerate((98, 104, 110)): A(m.tone(f, .5, .02, .24, harm=(1, 2, 3)), V.T_EXP + .38 * k, .20); tambor(V.T_EXP + .38 * k, .3)
risa(V.T_CAMB + .4, 262, .05, 4); fiu(V.T_AP, .9, 260, 1500, .22)
# ---- 12: aguanta la respiración ----
cerrojo(V.T_AP + .85, .16); fiu(V.T_MI, .22, 1900, 700, .22); clic(V.T_MI + .22, .12); w = V.T_MI + .25
for a in (.28, .47, .66): paso(V.T_MI + a, .10)
fiu(V.T_CON, .24, 700, 1900, .22); A(m.noise(.65, 500, 3800, .4, .15), V.T_CON + .10, .16)      # coge aire… y se hace el silencio
w = V.T_CON + .95; e = .74
while w < V.T_TUB - .1: latido(w, .34 + .14 * (w - V.T_CON) / 3); w += e; e *= .93
A(m.creak(.35), V.T_BO - .35, .07); clic(V.T_BO, .30); A(m.layer(m.sweep(700, 110, .34, .3), m.noise(.34, 200, 2500, .28, .08)), V.T_BO + .02, .26)
# dentro del cañón: el percutor, la bala que late y el hervor que crece
A(m.metal(180, 1.2, .5), V.T_TUB, .16); temblor(V.T_TUB, V.T_BUM - V.T_TUB, .48)
for a, g in ((V.T_BUM - .95, .50), (V.T_BUM - .55, .62), (V.T_BUM - .25, .72)): latido(a, g)
A(m.noise(V.T_BUM - V.T_TUB - .1, 2200, 9500, 1.2, .2), V.T_TUB + .06, .12); A(m.sweep(240, 1500, .5, .6) * np.linspace(.1, 1, int(.5 * SR)), V.T_BUM - .52, .16); clic(V.T_BUM - .05, .5)
# ---- 13: ¡BUM! por capas ----
b = V.T_BUM; x = tt(3.0); A(np.sin(2 * np.pi * (30 * x + 75 * (1 - np.exp(-x * 9)) / 9)) * np.exp(-x * 1.7), b, .95); A(m.noise(2.4, 40, 900, .004, .75), b, .75); A(m.noise(.4, 700, 9000, .001, .12), b, .85); A(m.metal(340, 1.4, .5), b + .02, .35)
for k, d in enumerate((.30, .62, .98)): A(m.noise(.7, 60, 700 - 120 * k, .04, .3), b + d, .30 - .08 * k)
A(m.noise(2.6, 1800, 9500, .45, 1.1), b + .1, .26)      # la nube de hojas
for k in range(14): cuchara(b + .35 + rng.uniform(0, 1.0), .035)
for k in range(4): loro(b + .25 + k * .17, .10 - .015 * k, 1500 + 90 * k)
for k, a in enumerate(V.T_TIRA): tira(a, k)
boing(V.T_TIRA[4] + .26, .10, 500, 260, .4); A(m.noise(.8, 1500, 5000, .05, .4), V.T_TIRA[4] + .3, .05); clic(V.T_TIRA[4] + .55, .10)
# ---- 14: cuatro ramas, cuatro golpes ----
fiu(V.T_BAJ, V.T_R[0] - V.T_BAJ, 1500, 520, .30); A(m.metal(500, .4, .1), V.T_BAJ + .1, .10)
a = V.T_R[0]; plof(a, .75); tambor(a, .5); madera(a, .45, 120); A(m.sweep(330, 150, .20, .12), a + .02, .24)      # barriga: «uf»
fiu(a + .16, .22, 1300, 600, .16)
a = V.T_R[1]; tela(a, .8, .3); madera(a, .60, 190); tambor(a, .4); boing(a + .04, .12, 420, 190, .25)      # de espaldas
fiu(a + .14, .22, 1200, 560, .16)
a = V.T_R[2]; boing(a, .34, 150, 1050, .42); A(m.creak(.3), a + .05, .24); x = tt(.36); A(m.sweep(260, 700, .36, .3) * (.6 + .4 * np.sin(2 * np.pi * 14 * x)), a + .03, .16)      # el tirante, goma
A(m.layer(m.noise(.05, 1200, 9000, .0005, .02), m.hit(700, 180, .08, .04)), V.T_SUEL, .55); fiu(V.T_SUEL + .02, .28, 1400, 500, .18)      # ¡zas! se suelta
a = V.T_R[3]; madera(a, .85, 340); A(MO.pluck(MO.NT(19, 392)), a, .22); cuchara(a + .02, .14); A(m.noise(.35, 500, 5000, .002, .12), a + .10, .42); A(m.creak(.4), a + .16, .22)      # de cabeza: coco y rama partida
for a in V.T_R: hojas(a, .4, .16)
fiu(V.T_R[3] + .16, V.T_ATE - V.T_R[3] - .16, 1700, 240, .34)
a = V.T_ATE; tambor(a, .95); x = tt(1.2); A(np.sin(2 * np.pi * (38 * x + 55 * (1 - np.exp(-x * 12)) / 12)) * np.exp(-x * 4), a, .7); tierra(a, .8); plof(a, .6)
for k in range(14): tierra(a + .15 + rng.uniform(0, 1.0), .13)
a = V.T_CLO; fiu(a - .5, .48, 1700, 700, .16); chapa(a, .62, 640); cuchara(a, .12); boing(a + .03, .08, 240, 420, .2); plof(a + .62, .3); chapa(a + .62, .20, 520); chapa(a + .86, .12, 560)
A(m.noise(1.6, 2500, 7000, .1, .9), V.T_CAR - .1, .05); cristal(V.T_CAR + .15, .05, 1047)      # chisporroteo de la cara tiznada
# ---- 15: el remate ----
paso(V.T_MIR + .05, .16); paso(V.T_MIR + .30, .16); fiu(V.T_MIR, .5, 420, 800, .08); clic(V.T_MIR + .62, .10); tambor(V.T_FIN + .10, .60); cristal(V.T_FIN + .10, .07, 1568)
for a in (V.T_FIN + .20, V.T_FIN + .46): A(m.layer(m.tone(1250, .05, .001, .02), m.hit(500, 300, .04, .02)), a, .16)      # parpadea
# ---- mezcla ----
rms = lambda x: np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-6] ** 2)); n = int(TOT * SR)
mix = m.bed / rms(m.bed) * .055 + m.fx / (np.percentile(np.abs(m.fx), 99.9) + 1e-9) * .55; mix = np.tanh(mix[:n] * 1.25)
q = int(.30 * SR); mix[-q:] *= np.linspace(1, 0, q)[:, None]; mix *= .92 / np.abs(mix).max()
with wave.open(OUT, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
L = [20 * np.log10(np.sqrt(np.mean(mix[int(k * SR):int((k + 1) * SR)] ** 2)) + 1e-9) for k in range(int(TOT))]; print('dB por segundo:', ' '.join(f'{v:.0f}' for v in L))
