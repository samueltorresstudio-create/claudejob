# audio100.py — sonido del 100 (sin voz): un efecto por acción en su fotograma, música debajo, agua y crujidos que crecen con la inclinación, y silencios de verdad. python3 audio100.py salida.wav
import os, sys, wave, json
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = '/home/user/claudejob/'
sys.path[:0] = [H, R + '.claude/skills/archivoraro/scripts', R + 'archivoraro_archivo/proyectos/82_cabezas_carton/video']
import video100 as V
from video100 import tw, ult, T0
from audio_core import Mix, SR
import musopts as MO
OUT = sys.argv[1]; WK = os.path.join(os.path.dirname(os.path.abspath(OUT)), 'audV'); os.makedirs(WK, exist_ok=True)
TOT = V.TOT; json.dump({'total': TOT, 'cut': TOT - .03, 'ev': [], 'beats': []}, open(WK + '/events.json', 'w'))
m = Mix(WK, seed=100); rng = np.random.default_rng(100); tt = lambda d: np.arange(int(d * SR)) / SR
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
def canon(w, g=.55): A(m.layer(m.hit(120, 34, .55, .26), m.noise(.5, 60, 1600, .001, .16), m.noise(.05, 1500, 8000, .0005, .03) * .7), w, g)
def madera(w, g=.35): A(m.layer(m.hit(260, 110, .16, .08), m.tone(150, .25, .001, .11, harm=(1, 2.3, 3.9)) * .5, m.noise(.05, 600, 4000, .0008, .03)), w, g)
def hierro(w, g=.3, f=430): A(m.layer(m.metal(f, .7, .20), m.hit(210, 80, .16, .09) * .9), w, g)      # bala contra algo duro
def rueda(w, d, g=.12):   # rodar sobre tablas, sin golpes regulares
    x = tt(d); n = m.noise(d, 90, 700, .1, d * .5); A(n[:len(x)] * (.7 + .3 * np.sin(2 * np.pi * np.cumsum(7 + 3 * np.sin(x * 2.1)) / SR)), w, g)
def crac(w, g=.35):
    for k in range(6): A(m.layer(m.noise(.05, 700, 6000, .0005, .025), m.hit(rng.uniform(300, 620), 150, .07, .04)), w + rng.uniform(0, .10), g * rng.uniform(.4, 1))
def tiembla(a, b, g=.12): x = tt(b - a); n = m.noise(b - a, 28, 130, .1, (b - a) * 3)[:len(x)]; n = np.pad(n, (0, len(x) - len(n))); A(n * np.minimum(1, np.minimum(x / .2, (b - a - x) / .1)).clip(0, 1), a, g)
def crujido(w, d, g): A(m.layer(m.creak(d, 22, 9), m.sweep(190, 120, d, d * .7) * .25), w, g)
def terrones(a, n, d, g=.06):
    for k in range(n): q = a + rng.uniform(0, d); A(m.layer(m.hit(rng.uniform(170, 300), 90, .06, .035), m.noise(.05, 300, 2200, .001, .03) * .7), q, g * rng.uniform(.4, 1))
def agua_(a, b, g=.10, lo=260, hi=2200):   # agua que cae: ruido con borboteo irregular
    x = tt(b - a); n = m.noise(b - a, lo, hi, .1, (b - a) * 4)[:len(x)]; n = np.pad(n, (0, len(x) - len(n))); A(n * (.7 + .3 * np.sin(2 * np.pi * np.cumsum(5 + 3 * np.sin(x * 1.7) + 2 * np.sin(x * 4.3)) / SR)) * np.minimum(1, np.minimum(x / .12, (b - a - x) / .2)).clip(0, 1), a, g)
def glub(w, g=.10): A(m.sweep(rng.uniform(240, 340), rng.uniform(480, 700), .09, .05), w, g)
def splash(w, g=.4, d=.8): A(m.layer(m.noise(d, 250, 5200, .003, d * .32), m.hit(170, 50, .3, .13)), w, g); A(m.noise(d, 1800, 8000, .05, d * .35), w + .10, g * .25)
def casco(w, k=1.0):   # el barco cede: madera y hierro, más largo y grave cuanto más torcido
    e = V.esc(w + .3) / 21; d = .45 + .55 * e; A(m.layer(m.creak(d, 24 - 8 * e, 11 - 4 * e), m.sweep(210 - 80 * e, 110 - 45 * e, d, d * .8) * .35), w - .05, (.16 + .26 * e) * k); hierro(w + d * .55, (.10 + .22 * e) * k, 210 - 60 * e); A(m.hit(80, 34, .5, .22), w + .24, (.16 + .22 * e) * k)
def chirria(a, b, g=.03): A(m.creak(b - a, 15, 11), a, g)
def tecla(w, n, g=.13): f = MO.NT(n, 262); A(m.layer(m.tone(f, .9, .002, .32, harm=(1, 2, 3.01, 4.02)), m.hit(300, 150, .03, .02) * .4), w, g)
def taza(w, g=.10): cristal(w, g, 2349); A(m.metal(1700, .12, .03), w, g * .8)
def viento(a, b, f, g):   # f(t) = altura del soplido, g(t) = fuerza
    x = tt(b - a); N_ = np.linspace(a, b, 80); n = m.noise(b - a, 300, 5000, .02, (b - a) * 5)[:len(x)]; n = np.pad(n, (0, len(x) - len(n))); fr = np.interp(x + a, N_, [f(q) for q in N_]); e = np.interp(x + a, N_, [g(q) for q in N_]); s_ = np.sin(2 * np.pi * np.cumsum(fr) / SR); A((n * .8 + s_ * .30 + .12 * np.sin(4 * np.pi * np.cumsum(fr) / SR)) * e, a, 1)
E1, E2, E3, E4, E5, E6, E7, E8 = (V.E1, V.E2, V.E3, V.E4, V.E5, V.E6, V.E7, V.E8); ss, lin = V.ss, V.lin; SIL = V.T_TOCA + .32
# ---- música: siempre algo debajo; silencio de verdad al tocar la raya, arriba del todo y mirando el agujero ----
MO.optA(m, 0, T0[1] - .25, .85, mel=False); MO.optA(m, T0[1], T0[3] - .1, .75); MO.optA(m, T0[3], T0[4] - .3, .6, mel=False); MO.optA(m, T0[4] - .2, E1, .8); MO.optA(m, E1 + .3, T0[6] - .3, .8); MO.optA(m, T0[6], V.T_PIA - .1, .6, mel=False)
MO.optA(m, V.T_LAM2, T0[7] - .3, .35, mel=False); MO.optA(m, T0[7] - .1, V.C1 - .08, .9); MO.optA(m, V.C1 + .05, V.T_MOJ - .05, .85); MO.optA(m, V.C2, T0[10] - .2, .6, mel=False); MO.optA(m, V.T_HUND - .1, V.T_V - .05, .6); MO.optA(m, V.T_V + .5, V.T_AHORA - .1, .8); MO.optA(m, V.T_FIN + .25, TOT - .05, .9)
m.amb(m.bed_noise(120, 900, .5, .2), 0, SIL, .012); m.amb(m.bed_noise(120, 900, .5, .2), V.T_BUM2, TOT, .012)
# ---- 1: la rueda, el chorro y el cañonazo ----
canon(0, .34); canon(.10, .26); agua_(0, T0[1] + .2, .22); agua_(T0[1] + .2, T0[2] - .2, .13)
for a in [q for q in V.TIR if 0 < q < T0[2]]: A(m.creak(.20, 30, 18), a, .20); A(m.metal(520, .18, .05), a + .05, .07); agua_(a + .10, a + .5, .10, 500, 4200)
viento(.42, V.T_EXP, lambda t: 2100 - 1250 * lin(.42, V.T_EXP, t), lambda t: .04 + .24 * lin(.42, V.T_EXP, t) ** 2)
splash(V.T_EXP, .95, 1.1); canon(V.T_EXP, .60); tambor(V.T_EXP, .5); casco(V.T_EXP + .08, 1.6); splash(V.T_EXP + .10, .4, .7)
for k in range(7): plof(V.T_EXP + .40 + .09 * k + rng.uniform(0, .05), .09)
canon(V.T_F2, .22); canon(V.T_F2 + .10, .16); canon(5.9, .12)
for k in range(9): glub(1.8 + .27 * k + rng.uniform(0, .12), .06)
# ---- 2: el capitán ----
fiu(V.T_CAE1 - .28, .28, 1200, 380, .20); splash(V.T_CAE1, .60, .8); boing(V.T_CAE1 + .06, .09, 420, 240, .3); plof(V.T_CAE1 + .42, .16)
for a in (V.T_NOS, V.T_NOS + .3): paso(a, .10); glub(a + .1, .07)
clic(V.T_TU, .10); A(m.creak(.35, 26, 16), V.T_TU, .26); A(m.creak(.25, 30, 20), V.T_AHO, .28); boing(V.T_AHO + .1, .08, 500, 330, .28); splash(V.T_BAL - .26, .22, .5); fiu(V.T_BAL - .16, .32, 500, 1100, .09); splash(V.T_BAL + .22, .20, .45)      # pesca la gorra, por fuera, y se la pone llena de agua
madera(V.T_SAL + .20, .16); pasos(V.T_SAL + .22, V.T_ARRI, .09, .15)      # el fontanero suelta la rueda, salta a la escala y sube
# ---- 3: la raya y la lámpara ----
fiu(T0[2] - .5, .7, 420, 1300, .15); A(m.noise(.95, 700, 4200, .05, .5), V.T_PIN + .14, .17); A(m.sweep(520, 300, .9, .7), V.T_PIN + .14, .05)
for k in range(4): plof(V.T_PIN + 1.0 + .16 * k, .06)
pasos(V.T_PARE - .7, V.T_PARE, .19, .10); clic(V.T_LAM1, .12); chirria(V.T_LAM1, V.T_TOQ + .8, .07); fiu(V.T_TOQ - .02, .22, 700, 380, .07)      # se balancea y NO llega a tocar la raya
pasos(V.T_CAN + .04, V.T_CAN + .90, .10, .12)      # los dos salen corriendo
# ---- 4: la chimenea y el ¡plof! ----
canon(V.T_CAN, .30); viento(V.T_CAN + .05, V.T_ARR, lambda t: 1900 - 1200 * lin(V.T_CAN, V.T_ARR, t), lambda t: .05 + .25 * lin(V.T_CAN, V.T_ARR, t) ** 2)
hierro(V.T_ARR, .75, 160); canon(V.T_ARR, .55); crac(V.T_ARR, .5); tambor(V.T_ARR, .45); hierro(V.T_ARR + .12, .3, 260); casco(V.T_ARR + .1, 1.3); fiu(V.T_ARR + .1, .8, 500, 1100, .12); splash(V.T_ARR + 1.15, .4)
fiu(V.T_NUE - .1, .5, 500, 1400, .12); canon(V.T_RESP, .85); tambor(V.T_RESP, .5); A(m.hit(60, 26, 1.0, .4), V.T_RESP, .4); viento(V.T_RESP + .1, V.T_PLOF - .02, lambda t: 1500 - 900 * lin(V.T_RESP, V.T_PLOF, t), lambda t: .13 * (1 - .6 * lin(V.T_RESP, V.T_PLOF, t)))
plof(V.T_PLOF, .55); glub(V.T_PLOF + .03, .30); splash(V.T_PLOF + .05, .18, .4); glub(V.T_PLOF + .3, .14)
for k, n in enumerate((4, 3, 2)): A(MO.pluck(MO.NT(n, 262)), V.T_NOLL + .17 * k, .10)
# ---- 5: todos a la barandilla ----
for a, b in ((V.T_SUYO - .02, V.T_SUYO + .50),): x = tt(b - a); A(np.sin(2 * np.pi * np.cumsum(np.interp(x, [0, .15, .32, .52], [1500, 2300, 1700, 2500])) / SR) * np.minimum(1, np.minimum(x / .02, (b - a - x) / .06)).clip(0, 1), a, .11)
pasos(V.T_SUYO - .5, V.T_SUYO, .16, .10); pasos(V.T_MAN + .1, E1, .13, .15); pasos(V.T_MAN + .42, E2, .15, .20); pasos(V.T_COC - .35, E3, .17, .22)
for k, e in enumerate((E1, E2, E3)): tela(e, .3 + .08 * k, .25); casco(e, 1.15 + .15 * k); splash(e + .22, .16 + .12 * k, .6)
for k in range(5): hierro(V.T_COC - .2 + .2 * k, .07, 520)
hierro(E3 + .04, .26, 380); fiu(E3 + .06, .30, 400, 1000, .14); plof(E3 + .70, .42); boing(E3 + .72, .06, 300, 420, .25)
# ---- 6: «el fontanero» ----
fiu(T0[5] - .5, .7, 1100, 320, .15); agua_(T0[5] - .1, T0[6] - .1, .13)
for a, f in ((T0[5] + .02, 392), (T0[5] + .62, 440), (V.T_FON2 + .3, 330), (V.T_ENT + .55, 440)): risa(a, f, .07)
hierro(T0[5] + .3, .06, 640); fiu(V.T_ENT - .2, .2, 500, 1000, .12); splash(V.T_ENT + .16, .85, .9); plof(V.T_ENT + .2, .3); casco(E4, 1.3); boing(E4 + .1, .08, 520, 260, .4); splash(E4 + .36, .5, .7)
for k in range(5): glub(E4 + .5 + .12 * k, .13)
# ---- 7: se va todo ----
fiu(T0[6] - .5, .6, 400, 1100, .12); casco(E5, 1.4); A(m.noise(.45, 900, 5000, .1, .3), E5 + .12, .10); taza(E5 + .10, .10); taza(E5 + .95, .22); crac(E5 + .95, .16); pasos(E5 + .2, E6 + .3, .11, .12)
for a, d in ((E5 + .12, .72), (E5 + .30, .80)): rueda(a, d, .16); madera(a + d, .45)
hierro(E5 + .66, .16, 300); rueda(E5 + .62, .85, .14); hierro(E5 + 1.47, .40, 260); casco(E6, 1.5); rueda(E6 + .06, .72, .24); tela(E6 + .58, .30, .3); boing(E6 + .60, .14, 240, 520, .35); rueda(E6 + .02, .75, .05); taza(E6 + .80, .10); hierro(E6 + .78, .42, 200); boing(E6 + .80, .08, 420, 250, .3)
rueda(V.T_PIA - .62, .75, .30)
for k, n in enumerate((0, 5, 2, 8, 4, 11, 7, 1)): tecla(V.T_PIA - .55 + .085 * k, n, .15)
c = V.T_PIA + .16; crac(c, .85); madera(c, .75); canon(c, .40); tambor(c, .5)
for n in (-12, -9, -6, -5, 1, 3, 6): tecla(c + rng.uniform(0, .02), n, .22)
fiu(c + .1, .65, 1100, 320, .16); splash(c + .80, .9, 1.0)
for k, n in enumerate((3, 0, -4)): tecla(c + 1.0 + .22 * k, n, .10 * .8 ** k)
taza(c + .25, .08); rueda(c + .06, .45, .10); chirria(V.T_LAM2, V.T_LAM2 + .8, .07); casco(V.T_ACE - .1, .6); chirria(V.T_ACE + .2, V.T_ACE + .9, .06)
for q in (V.T_LAM2 + .22, V.T_ACE + .02, V.T_ACE + .66): A(m.creak(.16, 26, 14), q, .16); terrones(q + .05, 6, .35, .10)
for q in (V.T_LAM2 + 1.0, V.T_ACE + .97): plof(q, .10)      # la gota de pintura
# ---- 8: el enemigo ----
viento(T0[7] - .60, T0[7] + .75, lambda t: 500 + 700 * V.hop((t - T0[7] + .6) / 1.35), lambda t: .16 * V.hop((t - T0[7] + .6) / 1.35)); m.amb(m.bed_noise(40, 190, .3, .5), T0[7], V.T_MOT, .035)
tela(V.T_GUA, .16, .25); clic(V.T_GUA + .3, .16); risa(V.T_HUN + .1, 262, .08); risa(V.T_SOL + .2, 294, .06); tela(V.T_PARM, .12, .2); A(m.sweep(95, 26, 1.0, .7), V.T_MOT, .30); psss(V.T_MOT + .1, .14, .7)
clic(V.T_PID + .05, .20); fiu(V.T_MER - .35, .34, 1400, 400, .18); madera(V.T_MER, .50); tambor(V.T_MER, .3)
for k in range(6): taza(V.T_MER + .02 + .07 * k + rng.uniform(0, .03), .13 * .85 ** k)
pasos(V.T_MER + .05, V.T_MER + .5, .13, .10)
# ---- 9: la pistola de agua ----
fiu(V.C1 - .10, .22, 600, 2300, .2)
for a in (V.C1 + 2.3, V.C1 + 3.3): A(m.sweep(2300, 3000, .09, .05), a, .05); A(m.sweep(2600, 3200, .08, .05), a + .13, .045)
agua_(V.C1 + .02, V.J_C, .12, 1200, 7000); agua_(V.J_C - .1, V.T_COR, .13, 1000, 6000); agua_(V.T_COR - .15, V.T_LEV - .05, .08, 500, 3200); agua_(V.T_LEV - .12, V.T_MOJ + .45, .15, 1300, 7500)      # el chorro, desde el primer fotograma
plof(V.C1 + .10, .10); splash(V.J_B + .30, .22, .4); splash(V.J_C, .42, .5); boing(V.J_C + .02, .10, 520, 300, .3); plof(V.J_C + .36, .12); plof(V.J_C + .58, .10); splash(V.T_REC + .34, .28, .5); splash(V.T_COR + .06, .36, .5); boing(V.T_COR + .08, .10, 420, 240, .4)
for k in range(4): plof(V.T_COR + .16 + .13 * k, .08)
for a, f in ((V.T_LEV - .06, 420), (V.T_LEV + .20, 560), (V.J2, 720)): fiu(a, .16, f, f * 1.5, .12); clic(a + .10, .08)
splash(V.T_LEV + .08, .22, .35); splash(V.T_MOJ, .70, .8); plof(V.T_MOJ + .03, .25); tela(V.T_MOJ + .10, .18, .3)
for k in range(6): plof(V.T_MOJ + .4 + .12 * k, .06)
boing(V.T_VEC + .1, .07, 330, 230, .35)
# ---- 10: el cañón no sube más; el taconazo ----
fiu(V.C2 - .10, .22, 2100, 500, .2); A(m.creak(.6, 26, 34), V.C2 + .05, .24); hierro(V.T_TOP1 + .10, .62, 190); boing(V.T_TOP1 + .12, .08, 380, 230, .3); A(m.creak(.4, 26, 34), V.T_TOP2 - .4, .22); hierro(V.T_TOP2 + .03, .92, 160); tambor(V.T_TOP2 + .03, .45); hierro(V.T_TOP2 + .16, .16, 240)
for a in (V.T_TOP2 + .74, V.T_TOP2 + 1.0): clic(a, .12)
fiu(E7 - .3, .3, 400, 900, .10); madera(E7, .75); tambor(E7, .55); casco(E7 + .04, 1.9); pasos(E7 + .12, E7 + .75, .08, .14); splash(E7 + .85, .5); hierro(E7 + .5, .25, 120)
# ---- 11: un dedo… medio dedo… toca. Y NADA ----
fiu(T0[10] - .5, .6, 1200, 420, .13); chirria(T0[10], E8, .05); clic(V.T_UN, .08)
for q in (V.T_UN - .02, V.T_UN + .42, V.T_UN + .78): A(m.creak(.14, 28, 14), q, .12); terrones(q + .05, 6, .35, .09)
plof(V.T_UN + 1.22, .07)      # la gota de sudor
for k in range(5): A(m.hit(62, 44, .2, .08), T0[10] + .15 + .62 * k, .22 + .05 * k)      # el corazón
casco(E8, 1.4); plof(E8 + .24, .22); boing(E8 + .26, .10, 700, 1150, .3); chirria(V.T_YLA - .4, V.T_TOCA - .05, .07); A(m.creak(.5, 20, 12), V.T_YLA, .22)
cristal(V.T_TOCA, .22, 2093); A(m.tone(1046, 1.1, .001, .5), V.T_TOCA, .05)      # tin… y silencio hasta el ¡BUM!
# ---- 12: ¡BUM!, montados en la bala ----
c = V.T_BUM; canon(c, 1.0); A(m.hit(70, 24, 1.8, .8), c, .95); tambor(c, .8); hierro(c + .01, .4, 110); A(m.noise(1.6, 50, 1500, .002, .45), c, .55); canon(c + .12, .5); A(m.noise(1.0, 400, 3800, .15, .4), c + .15, .16); casco(c + .1, 1.6)
VI = lambda t: ss(c + .3, c + .6, t) * (1 - ss(V.T_AP - .55, V.T_AP - .12, t)); viento(c + .30, V.T_AP, lambda t: 1250 - 620 * lin(c + .3, V.T_AP, t), lambda t: .34 * VI(t)); A(m.noise(.5, 900, 7000, .12, .2), c + .55, .16)
viento(V.T_AP + .42, V.T_DEJA - .06, lambda t: 760 + 1050 * lin(V.T_AP + .4, V.T_DEJA, t) ** 1.6, lambda t: .03 + .38 * lin(V.T_AP + .4, V.T_DEJA, t) ** 2)
# ---- 13: la cara, la merienda, el agujero ----
for k in range(3): A(m.layer(m.noise(.06, 500, 2600, .004, .03), m.hit(210, 120, .05, .03)), V.T_DEJA - .06 + .13 * k * (k < 2), .12)
fiu(V.T_DEJA - .52, .34, 1100, 240, .26); plof(V.T_DEJA + .70, .06); [(taza(V.T_DEJA + q, .05 + .02 * k), plof(V.T_DEJA + q + .22, .06)) for k, q in enumerate((.62, .86, 1.06))]; viento(V.T_DEJA + .25, V.T_CAE, lambda t: 2300 - 1500 * lin(V.T_DEJA, V.T_CAE, t), lambda t: .02 + .36 * lin(V.T_DEJA + .25, V.T_CAE, t) ** 2.2)
c = V.T_CAE; canon(c, .75); crac(c, .8); madera(c, .7); tambor(c, .6); splash(c + .02, .2, .4)
for k in range(12): taza(c + .03 + .055 * k + rng.uniform(0, .05), .20 * .90 ** k)
for k in range(5): madera(c + .5 + .1 * k + rng.uniform(0, .06), .16 * .8 ** k); 
for k, q in enumerate((.42, .60, .74)): hierro(c + q, .14 * .7 ** k, 300 - 60 * k)      # la bala, bajando por los pisos de dentro
rueda(V.T_MERI - .50, .62, .10); taza(V.T_MERI - .48, .06); taza(V.T_MERI + .50, .16)      # la taza rueda, se cuela… y «clin» allá abajo
A(m.creak(.25, 22, 14), V.T_MERI + .30, .05)
c = V.T_BUM2; canon(c, 1.0); A(m.hit(64, 22, 2.0, .9), c, 1.0); tambor(c, .8); hierro(c + .02, .55, 95); crac(c + .02, .7); A(m.noise(1.9, 50, 1300, .003, .6), c, .6); canon(c + .22, .5); hierro(c + .3, .35, 140)
for k in range(10): madera(c + .3 + rng.uniform(0, 1.1), .10)
A(m.layer(m.creak(1.6, 18, 7), m.sweep(120, 48, 1.6, 1.2) * .5), c + .35, .34); fiu(c + .04, .42, 420, 1500, .16); fiu(c + .48, .46, 1500, 420, .15); tela(c + .28, .18, .3); splash(c + .94, .65, .9); splash(c + 1.21, .40, .7); agua_(c + 1.2, V.T_V + .3, .10, 150, 1200)
for k in range(8): glub(c + 1.5 + .16 * k + rng.uniform(0, .08), .10)
risa(V.T_EL + .1, 220, .05)
# ---- 14: agarrado a la puerta ----
viento(V.T_V, V.T_V + 1.4, lambda t: 480 + 760 * V.hop((t - V.T_V) / 1.4), lambda t: .17 * V.hop((t - V.T_V) / 1.4)); chirria(T0[13], T0[13] + 1.2, .08); casco(T0[13] + .4, .6); A(m.creak(.4, 24, 14), V.T_PUE + .02, .30); hierro(V.T_PUE + .08, .16, 420)
for k in range(5): paso(T0[13] + .25 + .42 * k, .05)      # las piernas al aire dan contra la puerta
chirria(V.T_MUY + .2, V.T_MUY + 1.0, .06); fiu(V.T_AHORA - .1, .25, 400, 900, .08); clic(V.T_AHORA + .1, .14); boing(V.T_PON + .1, .08, 520, 300, .35); hierro(V.T_PON + .14, .18, 640)
for k in range(3): A(m.metal(700, .2, .06), V.T_PON + .3 + .13 * k, .09 * .7 ** k)
rueda(T0[13] + .96, .85, .13); crac(T0[13] + 1.86, .14); rueda(V.T_MUY + .25, .80, .05); taza(V.T_MUY + 1.15, .12)      # la silla y la taza que aún resbalan
tela(V.T_AHORA - .16, .14, .2); hierro(V.T_AHORA + .06, .20, 760)      # saca la rueda
q = V.T_PON + .67; hierro(q, .30, 820); A(m.metal(980, .25, .07), q + .26, .12); chirria(q + .30, q + .9, .05)      # el trozo que se cae, bota y resbala
casco(V.T_FIN + .52, 1.7); tambor(V.T_FIN + .56, .55); crac(V.T_FIN + .58, .45); chirria(V.T_FIN + .62, V.T_FIN + 1.2, .11); pasos(V.T_FIN + .62, V.T_FIN + 1.15, .08, .16); fiu(V.T_FIN + .62, .45, 900, 380, .10)
hierro(V.T_FIN + .68, .22, 700); rueda(V.T_FIN + .85, .5, .22); hierro(V.T_FIN + 1.06, .20, 520); hierro(V.T_FIN + 1.27, .13, 520)
# ---- mezcla ----
def calla(x, a, b, f=.06):   # silencio de verdad
    i, j, k = int(a * SR), int(b * SR), int(f * SR); x[i:j] *= 0; x[max(0, i - k):i] *= np.linspace(1, 0, k)[:i - max(0, i - k), None]
calla(m.fx, SIL + .55, V.T_BUM - .002, .30); calla(m.bed, V.T_TOCA + .02, V.T_BUM - .002, .10); calla(m.fx, V.T_AP - .05, V.T_AP + .42, .08); calla(m.fx, V.T_MERI + .62, V.T_BUM2 - .002, .12)
rms = lambda x: np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-6] ** 2)); n = int(TOT * SR)
mix = m.bed / rms(m.bed) * .055 + m.fx / (np.percentile(np.abs(m.fx), 99.9) + 1e-9) * .55; mix = np.tanh(mix[:n] * 1.25)
q = int(.35 * SR); mix[-q:] *= np.linspace(1, 0, q)[:, None]; mix *= .92 / np.abs(mix).max()
with wave.open(OUT, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
L = [20 * np.log10(np.sqrt(np.mean(mix[int(k * SR / 2):int((k + 1) * SR / 2)] ** 2)) + 1e-9) for k in range(int(TOT * 2))]; print('dB por medio segundo:', ' '.join(f'{v:.0f}' for v in L))
