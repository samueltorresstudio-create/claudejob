# audio98.py — sonido del 98 (sin voz): un efecto por acción en su fotograma, música debajo, ambiente por sitio y capas en el momento especial. python3 audio98.py salida.wav
import os, sys, wave, json
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = '/home/user/claudejob/'
sys.path[:0] = [H, R + '.claude/skills/archivoraro/scripts', R + 'archivoraro_archivo/proyectos/82_cabezas_carton/video']
import video98 as V
from video98 import tw, ult, T0
from audio_core import Mix, SR
import musopts as MO
OUT = sys.argv[1]; WK = os.path.join(os.path.dirname(os.path.abspath(OUT)), 'audV'); os.makedirs(WK, exist_ok=True)
TOT = V.TOT; json.dump({'total': TOT, 'cut': TOT - .03, 'ev': [], 'beats': []}, open(WK + '/events.json', 'w'))
m = Mix(WK, seed=98); rng = np.random.default_rng(98); tt = lambda d: np.arange(int(d * SR)) / SR
def A(x, w, g):
    if w < TOT - .05: m.add(x, max(0, w), g)
def tambor(w, g=.35): x = tt(.7); A(np.sin(2 * np.pi * (62 * x + 60 * (1 - np.exp(-x * 22)) / 22)) * np.exp(-x * 6), w, g)
def fiu(w, d, f0, f1, g=.1): A(m.layer(m.sweep(f0, f1, d, d * .7) * .5, m.noise(d, 1200, 7000, d * .4, d * .4) * .8), w, g)
def cristal(w, g=.05, f=2637): A(m.layer(m.tone(f, 1.0, .001, .6, harm=(1, 2.76)), m.tone(f * 1.5, .7, .001, .4)), w, g)
def plof(w, g=.2): A(m.layer(m.hit(210, 70, .16, .09), m.noise(.18, 200, 1600, .004, .09)), w, g)
def paso(w, g=.07): A(m.layer(m.hit(140, 60, .1, .07), m.noise(.06, 300, 2500, .002, .05) * .7), w, g * rng.uniform(.75, 1.15))
def pasos(a, b, e=.24, g=.07):
    while a < b: paso(a, g); a += e * rng.uniform(.88, 1.14)      # nunca clavados: nada de «tuctuctuc»
def boing(w, g=.14, f0=220, f1=760, d=.36): x = tt(d); A(m.sweep(f0, f1, d, d * .8) * (1 + .4 * np.sin(2 * np.pi * 21 * x)), w, g)
def clic(w, g=.18): A(m.layer(m.tone(2100, .04, .0005, .025), m.noise(.025, 1800, 7000, .0005, .018), m.hit(420, 240, .05, .03) * .6), w, g)
def risa(w, f=392, g=.06):
    for k in range(5): A(MO.pluck(MO.NT(7 + 2 * k, f)), w + k * .11, g)
def tela(w, g=.25, d=.35): A(m.layer(m.noise(d, 250, 2600, .008, d * .4), m.hit(150, 70, .16, .09) * .6), w, g)
def psss(w, g=.2, d=.8): A(m.noise(d, 2600, 11000, .004, d * .42), w, g)
def tierra(w, g=.2): A(m.layer(m.noise(.32, 180, 2400, .01, .13), m.hit(120, 60, .14, .08) * .6), w, g)
def polvora(w, d, g=.1): x = tt(d); n = m.noise(d, 1800, 7500, d * .15, d * .3); A(n[:len(x)] * (.6 + .4 * np.sin(2 * np.pi * (5.3 * x + .5 * np.sin(9 * x)))), w, g)      # chorro de pólvora
def canon(w, g=.55): A(m.layer(m.hit(120, 34, .55, .26), m.noise(.5, 60, 1600, .001, .16), m.noise(.05, 1500, 8000, .0005, .03) * .7), w, g)
def madera(w, g=.35): A(m.layer(m.hit(260, 110, .16, .08), m.tone(150, .25, .001, .11, harm=(1, 2.3, 3.9)) * .5, m.noise(.05, 600, 4000, .0008, .03)), w, g)
def hierro(w, g=.3, f=430): A(m.layer(m.metal(f, .7, .20), m.hit(210, 80, .16, .09) * .9), w, g)      # bala contra algo duro
def rueda(w, d, g=.12):   # rodar sobre tablas, sin golpes regulares
    x = tt(d); n = m.noise(d, 90, 700, .1, d * .5); A(n[:len(x)] * (.7 + .3 * np.sin(2 * np.pi * np.cumsum(7 + 3 * np.sin(x * 2.1)) / SR)), w, g)
def ronca(w, d=.9, g=.10): x = tt(d); A(m.layer(m.noise(d, 110, 620, d * .45, d * .35)[:len(x)] * (.6 + .4 * np.sin(2 * np.pi * 27 * x))), w, g)
def crac(w, g=.35):
    for k in range(6): A(m.layer(m.noise(.05, 700, 6000, .0005, .025), m.hit(rng.uniform(300, 620), 150, .07, .04)), w + rng.uniform(0, .10), g * rng.uniform(.4, 1))
def gallo(w, g=.09):
    for a, d, f0, f1 in ((0, .14, 620, 820), (.17, .14, 760, 900), (.34, .50, 900, 610)): x = tt(d); A(m.sweep(f0, f1, d, d * .7) * (1 + .5 * np.sin(2 * np.pi * 47 * x)), w + a, g)
def gallina(w, g=.10):
    for k in range(4): A(m.sweep(700 + 90 * k, 1050 + 60 * k, .07, .05), w + k * .12 + rng.uniform(0, .03), g)
def grillos(a, b, g=.010):
    while a < b:
        for q in range(3): A(m.tone(4300, .05, .004, .03), a + q * .07, g)
        a += rng.uniform(.7, 1.2)
def cadenas(a, b, g=.2, v=None):   # tanque andando: motor ronco + eslabones que chirrían y caen a destiempo; v(t) = lo cerca que está
    v = v or (lambda t: 1); d = b - a; x = tt(d); f0 = 38 + 5 * np.sin(2 * np.pi * .7 * x) + 2 * np.sin(2 * np.pi * 2.3 * x); ph = 2 * np.pi * np.cumsum(f0) / SR
    e = np.array([v(a + q) for q in np.linspace(0, d, 60)]); e = np.interp(x, np.linspace(0, d, 60), e) * np.minimum(1, np.minimum(x / .12, (d - x) / .15)).clip(0, 1)
    mo = np.sin(ph) + .7 * np.sin(2 * ph + .4) + .5 * np.sin(3 * ph) + .35 * np.sin(5 * ph + 1); n = m.noise(d, 70, 700, .02, d * 3)[:len(x)]; n = np.pad(n, (0, len(x) - len(n))); A(np.tanh(mo * .9) * e * .55 + n * e * (.6 + .4 * np.sin(ph / 4)) * .8, a, g)
    q = a + .05
    while q < b - .08:
        k = v(q); A(m.layer(m.metal(rng.uniform(210, 390), .16, .045), m.hit(150, 70, .07, .04) * .8), q, g * .50 * k * rng.uniform(.5, 1)); q += rng.uniform(.085, .15)
        if rng.random() < .10: A(m.sweep(rng.uniform(900, 1300), rng.uniform(700, 1000), .22, .12), q, g * .10 * k)
def ralenti(a, b, g=.05): x = tt(b - a); ph = 2 * np.pi * np.cumsum(27 + 1.5 * np.sin(2 * np.pi * .9 * x)) / SR; A(np.tanh(np.sin(ph) + .8 * np.sin(2 * ph) + .5 * np.sin(4 * ph)) * np.minimum(1, np.minimum(x / .3, (b - a - x) / .3)).clip(0, 1), a, g)
def tiembla(a, b, g=.12): x = tt(b - a); n = m.noise(b - a, 28, 130, .1, (b - a) * 3)[:len(x)]; n = np.pad(n, (0, len(x) - len(n))); A(n * np.minimum(1, np.minimum(x / .2, (b - a - x) / .1)).clip(0, 1), a, g)
def bala(a, g=.3): fiu(a - .20, .20, 2300, 900, .16); hierro(a, g, 620 + rng.uniform(-60, 90)); cristal(a + .01, .06, 2637); fiu(a + .04, .55, 1500, 500, .10)      # llega, ¡clonc!, y se va dando vueltas
def pala(w, g=.3): A(m.layer(m.metal(760, .22, .06) * .5, m.noise(.10, 700, 5000, .001, .05)), w, g); tierra(w + .02, g * .9)
def crujido(w, d, g): A(m.layer(m.creak(d, 22, 9), m.sweep(190, 120, d, d * .7) * .25), w, g)
def terrones(a, n, d, g=.06):
    for k in range(n): q = a + rng.uniform(0, d); A(m.layer(m.hit(rng.uniform(170, 300), 90, .06, .035), m.noise(.05, 300, 2200, .001, .03) * .7), q, g * rng.uniform(.4, 1))
# ---- música: siempre algo debajo, menos en el segundo de equilibrio ----
MO.optA(m, 0, V.T_SG, .85); MO.optA(m, V.T_SG, V.T_P, .65); MO.optA(m, V.T_P, V.T_N, .75, mel=False); MO.optA(m, V.T_N, V.T_PARA, .5, mel=False); MO.optA(m, V.T_PARA + .35, V.T_CAL, .7); MO.optA(m, V.T_CAL + .1, V.T_VT, .9); MO.optA(m, V.T_VT, V.T_CIE - .02, .8)
MO.optA(m, V.T_CIE + .1, V.C1 - .08, .5, mel=False); MO.optA(m, V.C1 + .05, V.C2 - .08, .85); MO.optA(m, V.C2, V.T_L, .5, mel=False); MO.optA(m, V.T_L, V.T_EQ - .05, .35, mel=False); MO.optA(m, V.T_CLA + .5, V.T_CUL + .9, .55, mel=False); MO.optA(m, V.T_PUE + .1, TOT - .05, .9)
m.amb(m.bed_noise(150, 1000, .5, .2), 0, V.T_EQ, .012); m.amb(m.bed_noise(150, 1000, .5, .2), V.T_CRA, TOT, .012)
# ---- 1: derriba la pared de su propia trinchera ----
crac(0, .45); madera(.0, .55); hierro(.0, .22, 700); madera(.24, .60); tambor(.24, .45); tierra(.26, .30); plof(.42, .30); plof(.55, .24); madera(.48, .40); pasos(.42, .95, .22, .10); ralenti(.8, V.T_SG + 1, .035)
for a in (V.T_PAR, V.T_TRI): fiu(a - .16, .16, 400, 1300, .16); hierro(a, .26, 720); crac(a, .45)
madera(V.T_PAR + .51, .60); tambor(V.T_PAR + .51, .45); tierra(V.T_PAR + .53, .28); madera(V.T_PAR + .60, .25)
for j in range(6): plof(V.T_TRI + .52 + .06 * j, .30 - .02 * j)
tierra(V.T_TRI + .55, .24); clic(V.T_TRI + .52, .10); pasos(V.T_TRI + .55, V.TJ[0] - .1, .16, .10); clic(V.TJ[0] - .06, .16)
for a in V.TJ: A(m.creak(.20), a - .02, .34); madera(a + .02, .22)
crac(V.TL, .55); fiu(V.TL + .05, .40, 700, 260, .12); madera(V.TL + .46, .62); tambor(V.TL + .46, .45); tierra(V.TL + .48, .30)
for j in range(4): plof(V.TL + .56 + .07 * j, .24)
hierro(V.TB, .42, 560); plof(V.TB + .01, .34); boing(V.TB + .02, .08, 420, 250, .3); plof(V.TB + .50, .30)
clic(V.TH - .34, .12); madera(V.TH - .33, .16); fiu(V.TH - .05, .55, 420, 1500, .20); madera(V.TH + .62, .36); boing(V.TH + .10, .06, 500, 320, .25)
# ---- 2: el sargento ----
pasos(V.T_SG, V.T_AG - .05, .14, .17); tela(V.T_AG, .45, .25); boing(V.T_AG + .05, .13, 200, 620, .35); tambor(V.T_AG + .02, .3)
for a, q in V.ZAR: tela(a + .10, .15 + .08 * abs(q), .16); clic(a + .13, .07)
paso(V.T_SU + .13, .4); plof(V.T_SU + .12, .3); hierro(V.T_SU + .16, .12, 700); pasos(V.T_SU + .16, V.T_SU + .55, .13, .10)
for b in V.BG: fiu(b - .12, .12, 500, 1100, .08); pala(b, .26); terrones(b + .1, 4, .3, .08)      # sigue dándole a la pala en el aire
# ---- 3: así no cabe ----
tela(T0[2] + .45, .14, .25); clic(T0[2] + .75, .12)
for a in (.05, .45): hierro(V.T_ASI + a + .05, .07, 640)
boing(V.T_NOCA + .02, .05, 440, 330, .3); boing(V.T_NOCA + .3, .05, 420, 310, .3); fiu(V.T_CABE - .15, .2, 500, 1100, .08)
# ---- 4: todo le rebota y pisa la trinchera de delante ----
fiu(V.T_P, 1.05, 380, 1500, .20); cadenas(V.T_P + .4, V.T_PARA, .20, lambda t: .35 + .35 * V.ss(V.T_P1 - .2, V.T_P1 + .3, t) + .40 * V.ss(V.T_N + .2, V.T_PARA - .3, t)); tiembla(V.T_P1, V.T_PARA, .10)
for a in V.HB: bala(a, .34)
canon(V.T_PISA + .10, .30); terrones(V.T_PISA + .1, 8, .6, .12); canon(V.T_RAY - .05, .34); crac(V.T_RAY - .05, .22); terrones(V.T_RAY, 7, .6, .12); boing(V.T_RAY, .08, 420, 900, .28)
# ---- 5: lo para la noche ----
fiu(V.T_N, .9, 1500, 320, .20); A(m.sweep(1500, 620, .42, .3), V.T_PARA - .36, .07); A(m.creak(.4), V.T_PARA - .25, .22); hierro(V.T_PARA, .34, 180); tambor(V.T_PARA, .45); psss(V.T_PARA + .12, .12, .9); A(m.sweep(120, 40, .8, .5), V.T_PARA + .05, .16); grillos(V.T_PARA + .5, V.T_CAL - .1, .014); boing(V.T_PARA + .2, .05, 300, 450, .3)
# ---- 6: cava hasta el amanecer ----
fiu(V.T_R, .9, 1100, 320, .17); A(m.sweep(700, 1300, .10, .06), V.T_FAR - .05, .07); psss(V.T_FAR, .10, .3); cristal(V.T_FAR + .02, .05, 1568); hierro(V.T_FAR + .02, .08, 900); pasos(V.T_FAR + .25, V.T_CAVA - .28, .2, .10)
for j, b in enumerate(V.BL):
    pala(b, .42 + .012 * j); terrones(b + .45, 5, .4, .10)
    if j: A(MO.pluck(MO.NT((0, 2, 4, 5, 7, 9, 11, 12, 14)[j], 262)), b, .07); madera(b + .24, .20)
fiu(V.T_AMA - .35, 1.4, 300, 1700, .19); gallo(V.T_AMA + .50, .10); cristal(V.T_AMA + .55, .05, 1568); boing(V.T_CAL - .5, .06, 420, 760, .28); hierro(V.T_CAL + .46, .14, 740); tambor(V.T_CAL + .02, .3)
# ---- 7: «el albañil» ----
fiu(V.T_B, .75, 1200, 420, .15); pasos(V.T_B + .1, V.T_B + 1.1, .16, .14); pasos(V.T_B + .25, V.T_B + 1.35, .15, .10); risa(V.T_ALB + .1, 294, .08); risa(V.T_ALB + .7, 440, .06); fiu(V.T_2 - .16, .2, 400, 900, .10); madera(V.TV0, .50); tambor(V.TV0, .25); tierra(V.TV0 + .02, .16); A(m.creak(.22), V.TV1, .22); clic(V.TV1 + .24, .14); A(m.creak(.12), V.TV2, .14); madera(V.TV2 + .13, .36); clic(V.TV2 + .14, .14)
for a in V.NUD: madera(a, .34); clic(a, .12)
A(m.creak(.16), V.TV3, .20); clic(V.TV3 + .18, .12); pala(V.TV2 + .02, .24); fiu(V.TEC - .12, .4, 380, 1100, .16); tierra(V.TLL, .46); tierra(V.TLL + .04, .34); terrones(V.TLL, 12, .5, .16); boing(V.TLL + .08, .07, 460, 260, .3)
# ---- 8: el del tanque se parte ----
fiu(V.T_VT, 1.0, 420, 1500, .18); A(m.creak(.25), V.T_MIRA, .26); hierro(V.T_MIRA + .24, .26, 420); A(m.sweep(700, 420, .3, .2), V.T_MIRA + .45, .05)
for a, f in ((V.T_RIS + .05, 262), (V.T_RIS + .55, 294), (V.T_PASO + .75, 262)): risa(a, f, .08)
for k in range(4): hierro(V.T_RIS + .12 + .17 * k, .07, 330)      # golpea la chapa de la risa
hierro(V.T_CIE + .11, .50, 300); tambor(V.T_CIE + .11, .3)
# ---- 9: ni frena ----
A(np.sin(2 * np.pi * np.cumsum(np.linspace(28, 74, int(.7 * SR))) / SR) * np.linspace(.3, 1, int(.7 * SR)), V.T_ARR - .45, .22); canon(V.T_ARR, .38); psss(V.T_ARR, .14, .5); cadenas(V.T_ARR, V.C1, .30, lambda t: .75 + .3 * V.ss(V.T_ARR, V.C1, t)); tiembla(V.T_ARR, V.C1, .12)
# ---- 10: el charco ----
fiu(V.C1 - .10, .22, 600, 2300, .2); boing(V.C1 + .35, .06, 420, 620, .3); pasos(V.T_ZA0 - .8, V.T_ZA0 - .1, .17, .10); boing(V.T_ZA0, .12, 300, 900, .38); paso(V.T_ZA, .34); clic(V.T_ZA + .02, .08); cristal(V.T_ZA + .2, .06, 2093); pasos(V.T_PERO + .05, V.T_PERO + .75, .17, .10); boing(V.T_PERO + .85, .06, 500, 380, .4); pasos(V.T_SAL - .42, V.T_SAL - .05, .11, .12); boing(V.T_SAL, .13, 280, 820, .42); A(m.sweep(900, 420, .3, .2), V.T_ACA - .32, .05)
A(m.layer(m.noise(.9, 250, 5200, .003, .28), m.hit(190, 55, .3, .14)), V.T_ACA, .75); plof(V.T_ACA, .45); A(m.noise(1.0, 1500, 8000, .05, .35), V.T_ACA + .12, .16); plof(V.T_ACA + .34, .16); A(m.layer(m.noise(.5, 300, 3000, .12, .2)), V.T_ACA + .58, .22); pasos(V.T_ACA + .75, V.T_ACA + 1.1, .16, .10)
for k in range(7): A(m.sweep(rng.uniform(700, 1100), rng.uniform(1200, 1700), .06, .04), V.T_ACA + .35 + k * .11 + rng.uniform(0, .05), .05)
# ---- 11: tiembla todo; todos corren; él, una palada más ----
fiu(V.C2 - .10, .22, 2100, 500, .2); cadenas(V.C2, V.T_EQ, .26, lambda t: .55 + .5 * V.ss(V.C2, V.T_MED, t) - .75 * V.ss(V.T_DEB, V.T_EQ, t)); tiembla(V.C2, V.T_EQ, .15); pala(V.C2 + .30, .26); tierra(V.C2 + .72, .16); terrones(V.T_TIE, 22, 3.2, .09)
for a in (V.T_TIE + .05, V.T_TIE + .45, V.T_TIE + .9): canon(a, .20); hierro(a + .02, .06, 700)
boing(V.T_TIE + .06, .08, 420, 900, .3); pasos(V.T_COR - .05, V.T_COR + 1.0, .075, .17); pasos(V.T_COR, V.T_COR + 1.1, .09, .14); fiu(V.T_COR, .6, 500, 1300, .10); pala(V.T_PAL, .48); terrones(V.T_PAL + .3, 6, .4, .12); pasos(V.SAL + .05, V.SAL + 1.4, .24, .10)
fiu(V.T_L, .85, 1500, 420, .17); terrones(V.T_MOR - .1, 12, 1.0, .12); fiu(V.T_MED, .9, 900, 260, .20); terrones(V.T_DEB - .1, 14, 1.4, .13); crujido(V.T_DEB + .2, .5, .18); A(np.sin(2 * np.pi * np.cumsum(np.linspace(30, 52, int((V.T_EQ - V.T_MED) * SR))) / SR) * np.linspace(0, 1, int((V.T_EQ - V.T_MED) * SR)) ** 2, V.T_MED, .20)
# ---- MOMENTO ESPECIAL: 1 s sin nada, un crujido… y todo de golpe ----
D = V.T_CAE - V.T_EQ; terrones(V.T_EQ + .12, 3, .4, .035); crujido(V.T_EQ + .50 * D, .46 * D, .30)
fiu(V.T_CAE - .02, V.T_CRA - V.T_CAE + .02, 900, 140, .34); A(m.sweep(110, 36, V.T_CRA - V.T_CAE, .4), V.T_CAE, .30)
c = V.T_CRA; canon(c, 1.0); A(m.hit(70, 24, 1.6, .7), c, .80); hierro(c + .01, .60, 120); hierro(c + .03, .45, 205); tambor(c, .7); crac(c, .60); A(m.noise(1.8, 50, 1400, .003, .55), c, .55); canon(c + .16, .45); hierro(c + .22, .30, 260)
for k in range(14): madera(c + .12 + rng.uniform(0, .9), .12 * rng.uniform(.5, 1.2)); hierro(c + .25 + rng.uniform(0, 1.0), .06, rng.uniform(300, 700))
terrones(c + .3, 26, 1.4, .16); A(m.noise(1.6, 500, 3500, .2, .6), c + .3, .10); crujido(c + .95, .6, .22)
c = V.TP; A(m.layer(m.noise(.4, 60, 900, .004, .18), m.hit(95, 30, .6, .25)), c, .60); hierro(c + .01, .30, 150); tierra(c + .05, .25); tambor(c + .59, .30); tierra(c + .60, .16)   # el tanque se asienta de golpe y botan todos; el gordo cae el último
c = V.T_CLA + .12; crujido(V.T_CLA - .12, .22, .20); A(m.layer(m.noise(.35, 90, 900, .004, .15), m.hit(130, 38, .5, .22)), c, .85); plof(c, .60); hierro(c + .01, .40, 170); tierra(c + .06, .40); terrones(c + .15, 14, .8, .14)
for k in range(7): A(m.metal(150, .22, .07), c + .10 + .11 * k * (1 + .05 * k), .17 * .76 ** k)          # se queda cabeceando
fiu(V.T_CLA + .85, .9, 420, 1000, .10); boing(V.T_CUL, .10, 240, 560, .4); clic(V.T_CUL + .05, .06)
for k in range(6): hierro(V.T_CUL + .10 + .24 * k * (1 + .12 * k), .10 * .82 ** k, 330)      # las cadenas giran en el aire y se van parando
psss(V.T_CUL + .3, .06, .8)
for k in range(3): A(m.creak(.22), V.T_RE - .05 + .36 * k, .055 * .8 ** k)      # en el silencio solo chirría la rueda, cada vez más despacio
for (_, a, *_r) in V.AS: paso(a + .15, .07); paso(a + .42, .08)
# ---- 13: remate, toc toc toc ----
fiu(V.T_PUE - .12, 1.0, 420, 1300, .16); pasos(V.T_PUE - .1, V.TS[0], .15, .13); tela(V.TS[0] + .1, .18, .3); tierra(V.TS[1] - .1, .18); fiu(V.TS[2] - .02, .18, 900, 380, .14); plof(V.TS[2] + .10, .32); terrones(V.TS[2], 8, .5, .14); tela(V.TS[3], .22, .35)
paso(V.TS[4], .22); madera(V.TS[5] + .06, .34); A(m.creak(.25), V.TS[5] + .1, .12); tela(V.TS[5] + .28, .16, .2); clic(V.TS[5] + .55, .08)
for j, a in enumerate(V.TOC): hierro(a, .62, 520); A(m.tone(260, .16, .001, .06, harm=(1, 2.7)), a, .22)
tela(V.T_PUES - .15, .10, .2); A(m.creak(.32), V.T_FIN + .12, .22); hierro(V.T_FIN + .50, .10, 460); cristal(V.T_FIN + .14, .08, 2637); risa(V.T_FIN + .35, 392, .06); tambor(V.T_FIN + .95, .35)
# ---- mezcla ----
rms = lambda x: np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-6] ** 2)); n = int(TOT * SR)
mix = m.bed / rms(m.bed) * .055 + m.fx / (np.percentile(np.abs(m.fx), 99.9) + 1e-9) * .55; mix = np.tanh(mix[:n] * 1.25)
q = int(.35 * SR); mix[-q:] *= np.linspace(1, 0, q)[:, None]; mix *= .92 / np.abs(mix).max()
with wave.open(OUT, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
L = [20 * np.log10(np.sqrt(np.mean(mix[int(k * SR):int((k + 1) * SR)] ** 2)) + 1e-9) for k in range(int(TOT))]; print('dB por segundo:', ' '.join(f'{v:.0f}' for v in L))
