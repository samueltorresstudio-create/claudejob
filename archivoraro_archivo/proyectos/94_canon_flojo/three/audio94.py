# audio94.py — sonido del 94 (sin voz): un efecto por acción en su fotograma, música debajo, ambiente por sitio y capas en el momento especial. python3 audio94.py salida.wav
import os, sys, wave, json
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = '/home/user/claudejob/'
sys.path[:0] = [H, R + '.claude/skills/archivoraro/scripts', R + 'archivoraro_archivo/proyectos/82_cabezas_carton/video']
import video94 as V
from video94 import tw, ult, T0
from audio_core import Mix, SR
import musopts as MO
OUT = sys.argv[1]; WK = os.path.join(os.path.dirname(os.path.abspath(OUT)), 'audV'); os.makedirs(WK, exist_ok=True)
TOT = V.TOT; json.dump({'total': TOT, 'cut': TOT - .03, 'ev': [], 'beats': []}, open(WK + '/events.json', 'w'))
m = Mix(WK, seed=94); rng = np.random.default_rng(94); tt = lambda d: np.arange(int(d * SR)) / SR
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
# ---- música: siempre algo debajo, menos en los dos silencios que son el chiste (antes del ¡pof! y cuando la bala toca la bota) ----
MO.optA(m, 0, V.T_SA, .85); MO.optA(m, V.T_SA, V.T_SUE, .60); MO.optA(m, V.T_SUE + .1, V.T_TI - .1, .6, mel=False); MO.optA(m, V.T_TI + .5, V.T_NOC - .05, .9)
MO.optA(m, V.T_NOC, V.T_ESQ, .55, mel=False); MO.optA(m, V.T_ESQ, V.T_CLO - .05, .7); MO.optA(m, V.T_AM, V.T_SOL, .8); MO.optA(m, V.T_SOL, V.T_ME, .5, mel=False)
MO.optA(m, V.T_SIG + .1, V.C1 - .08, .85); MO.optA(m, V.C1 + .05, V.C2 - .08, .85); MO.optA(m, V.C2, V.T_D, .85); MO.optA(m, V.T_D, V.T_UNO - .2, .5, mel=False); MO.optA(m, V.T_UNO, V.T_RO, .9); MO.optA(m, V.T_RO, V.T_BOTA - .10, .4, mel=False); MO.optA(m, V.T_VU + .2, TOT - .05, .9)
m.amb(m.bed_noise(150, 1000, .5, .2), 0, TOT, .012)
# ---- 1: el flojo tira la pólvora ----
canon(0, .45); fiu(.14, V.T_B1 - .14, 1900, 380, .20); canon(V.T_B1, .55); tierra(V.T_B1 + .12, .34); tierra(V.T_B1 + .42, .18); tierra(V.T_B1 + .60, .12); canon(V.T_B1 + .55, .26)
polvora(0, V.T_UN, .10); polvora(V.T_UN + .75, V.T_SA - V.T_UN, .09)
for a in (.30, 1.55, 2.15): madera(a + .12, .22)
clic(V.T_UN + .12, .12); boing(V.T_UN + .1, .06, 300, 520, .25)
for k, a in enumerate(V.T_FUE): canon(a, .40 + .04 * k)
fiu(V.T_FUE[1] + .1, .95, 2100, 300, .22); fiu(V.T_CIN - .08, .6, 400, 1300, .10); tierra(V.T_FUE[0] + .85, .30); canon(V.T_FUE[0] + .85, .25)
# ---- 2: el sargento ----
pasos(V.T_SA - .1, V.T_AG - .05, .13, .17); tela(V.T_AG, .45, .25); boing(V.T_AG + .05, .13, 200, 620, .35); tambor(V.T_AG + .02, .3)
for a, q in V.ZAR: tela(a + .10, .15 + .08 * abs(q), .16)
polvora(V.T_AG + .3, V.T_SUE - V.T_AG - .4, .045); canon(V.T_NO + .35, .2); fiu(V.T_MU - .5, .6, 1700, 420, .14); canon(V.T_MU + .12, .42); tierra(V.T_MU + .3, .22); clic(V.T_MU + .2, .08); paso(V.T_SUE + .13, .4); plof(V.T_SUE + .12, .3); madera(V.T_SUE + .62, .3); madera(V.T_SUE + .88, .18); rueda(V.T_SUE + .9, .5, .08)
# ---- 3: demasiadas ganas ----
polvora(V.T_ES - .1, 1.6, .06); canon(V.T_ES + .15, .2); canon(V.T_DEM + .25, .2); fiu(V.T_DEM + .32, .6, 1900, 420, .12)
for k in (.18, .50): paso(V.T_DEM + k + .1, .10)
tela(V.T_DEM + .02, .16, .12); psss(V.T_DEM + .84, .10, .4); psss(V.T_TI - .32, .16, .32); clic(V.T_TI - .10, .15)
canon(V.T_TI, .95); A(m.noise(1.4, 50, 900, .003, .45), V.T_TI, .45); hierro(V.T_TI + .1, .12, 300); fiu(V.T_TI + .06, V.T_H1 - V.T_TI - .08, 700, 1900, .26)
# ---- 4: el general ----
for a, g in ((V.T_H1, .62), (V.T_H2, .62)):
    canon(a, g * .6); hierro(a, .30, 260); tierra(a + .1, .20); cristal(a + .05, .06, 2093); cristal(a + .11, .04, 2489)
    for k in range(4): tierra(a + .25 + rng.uniform(0, .5), .06)
fiu(V.T_H2 - .42, .40, 1900, 500, .20); boing(V.T_H1 + .03, .09, 420, 900, .3); boing(V.T_H2 + .03, .09, 420, 900, .3)
for a in (V.T_TI + 1.0, T0[3] + 1.5): A(m.noise(.12, 500, 3500, .01, .05), a, .14)                         # mordisco
cristal(V.T_AHI + .35, .10, 2637); A(m.sweep(420, 700, .22, .15), V.T_AHI + .75, .07)
# ---- 5: noche, cuesta arriba ----
fiu(V.T_NOC, .95, 1500, 320, .20); grillos(V.T_NOC + .5, V.T_AM - .1)
for a in np.cumsum(rng.uniform(.30, .46, 9)) + V.T_LLE - .25:
    if a < V.T_ESQ and not V.T_LLE + .8 < a < V.T_LLE + 1.4: A(m.creak(.28), a, .15); paso(a + .06, .11)
fiu(V.T_LLE + .42, .28, 700, 260, .16); tierra(V.T_LLE + .48, .28); A(m.metal(1250, .4, .12), V.T_LLE + .52, .10); A(m.metal(1180, .35, .10), V.T_LLE + .82, .05); A(m.creak(.4), V.T_LLE + .60, .20)
ronca(V.T_LLE - .3, .8, .20); ronca(V.T_LLE + .72, .30, .26); ronca(V.T_LLE + 1.42, .95, .22)
fiu(V.T_ESQ, .70, 380, 1300, .16); rueda(V.T_ESQ + .3, .8, .14); madera(V.T_ESQ + 1.0, .34); A(m.creak(.3), V.T_ESQ + .85, .14); tela(V.T_ESQ + 1.35, .14, .25); A(m.noise(.35, 500, 2600, .1, .15), V.T_ESQ + 1.2, .08); boing(V.T_NADA + .0, .05, 330, 440, .3); boing(V.T_NADA + .5, .05, 440, 330, .3); clic(V.T_NADA + .95, .10)
# ---- 6: la burla ----
fiu(V.T_BU, .5, 1200, 400, .12); pasos(V.T_BU + .05, V.T_BU + .6, .17, .14); pasos(V.T_BU + .12, V.T_BU + .62, .12, .08); risa(V.T_BU + .55, 294, .08); risa(V.T_BU + .95, 440, .06); boing(V.T_FLOJ, .09, 420, 200, .4); boing(V.T_FLOJ + .42, .07, 380, 190, .4); risa(V.T_FLOJ + .5, 330, .06)
A(m.sweep(180, 420, .4, .3), V.T_MANO - .2, .12); A(m.creak(.2), V.T_MANO + .25, .07); fiu(V.T_CLO - .28, .26, 1300, 400, .12)
hierro(V.T_CLO, .55, 520); tambor(V.T_CLO, .4); boing(V.T_CLO + .06, .14, 500, 1100, .3); paso(V.T_CLO + .26, .12)
for a in (.33, .62, .93): paso(V.T_CLO + a, .18)
A(m.sweep(700, 420, .4, .25), V.T_CLO + .10, .08); risa(V.T_CLO + .55, 523, .04)
# ---- 7: amanece ----
fiu(V.T_AM, 1.0, 300, 1700, .20); gallo(V.T_AM + .35, .10); cristal(V.T_AM + .5, .05, 1568)
for a, d in ((V.T_GI - .05, .34), (V.T_GI + .42, .32), (V.T_GI + .84, V.T_HAC + .25 - V.T_GI - .84)): A(m.creak(max(.2, d)), a, .26); rueda(a, max(.25, d), .20)
hierro(V.T_HAC + .25, .22, 240); madera(V.T_HAC + .27, .3); tambor(V.T_HAC + .28, .5); cristal(V.T_HAC + .3, .07, 1245); pasos(V.T_HAC + .1, V.T_HAC + .8, .10, .06)
fiu(V.T_SOL, .75, 350, 1500, .17); cristal(V.T_SOL + .48, .07, 2093); clic(V.T_SOL + .90, .10); A(m.sweep(900, 1300, .08, .05), V.T_SOL + .92, .08); hierro(V.T_UNT, .28, 480); rueda(V.T_UNT + .02, .45, .13); madera(V.T_UNT + .42, .18); pasos(V.T_UNT + .15, V.T_EN + .4, .14, .12)
# ---- 8: la mecha… silencio… ¡pof! ----
x = tt(max(.4, V.T_POF - V.T_ME + .15)); n = m.noise(len(x) / SR, 3200, 11000, .05, .12)[:len(x)]; x = x[:len(n)]; A(n * (.75 + .25 * np.sin(2 * np.pi * (13 * x + 1.5 * np.sin(5 * x)))) * (1 - .75 * V.lin(0, 1, 0)), V.T_ME - .30, .13); fiu(V.T_POF - .52, .35, 900, 500, .05)
A(m.layer(m.noise(.16, 180, 1300, .006, .06), m.sweep(210, 85, .15, .09) * 1.1), V.T_POF, .30); A(m.tone(170, .10, .004, .05), V.T_POF + .01, .16)      # ¡pof! pequeño, sin graves
psss(V.T_POF + .10, .035, .9); A(m.sweep(520, 380, .9, .5), V.T_POF + .28, .035); pasos(V.T_POF + .50, V.T_POF + 1.0, .15, .07); boing(V.T_POF + 1.02, .05, 300, 420, .3)
# ---- 9: la bala de paseo y el saludo ----
fiu(V.T_SIG, 1.15, 420, 640, .09); x = tt(3.6); A(m.noise(3.6, 200, 900, 1.2, 1.3)[:len(x)] * (.6 + .4 * np.sin(2 * np.pi * .9 * x)), V.T_SIG + .6, .07)
for k, s in enumerate((0, 4, 7, 4, 9, 7)): A(MO.pluck(MO.NT(s, 523)), V.T_GEN - .1 + k * .30 + (.04 if k % 2 else 0), .06)
boing(V.T_GEN - .15, .07, 380, 560, .25); tela(V.T_SAL, .22, .18); fiu(V.T_SAL + .02, .22, 500, 1200, .10); cristal(V.T_SAL + .25, .06, 2093); clic(V.T_SAL + .85, .06)
# ---- 10: la bolera ----
fiu(V.C1 - .10, .22, 600, 2300, .2); A(m.noise(7.4, 180, 900, .5, .5), V.C1, .035); sol = V.T_LAN + .34
for a in (.25, .70, 1.20, 1.68): A(m.noise(.30, 260, 1300, .12, .12), V.C1 + a, .07)
fiu(sol - .22, .26, 300, 1200, .22); fiu(sol, V.T_VOL - sol, 800, 1700, .20); hierro(V.T_VOL, .40, 880); A(m.metal(1320, .8, .3), V.T_VOL + .03, .16); crac(V.T_VOL, .20); tambor(V.T_VOL, .3)
for a in (.45, .95, 1.5): A(m.creak(.25), V.T_VOL + a, .06)
madera(V.T_VOL + .83, .5); rueda(V.T_VOL + 1.25, .5, .08); madera(V.T_VOL + 1.25, .22); boing(V.T_VOL + .06, .10, 500, 1000, .25); pasos(V.T_VOL + .3, V.T_ROD - .35, .15, .10); plof(V.T_ROD, .20); rueda(V.T_ROD, V.T_BOL - V.T_ROD + .1, .26)
for i in range(5): madera(V.T_BOL + .11 * i, .50 - .03 * i); A(m.tone(620 + 70 * ((i * 2) % 5), .22, .001, .08, harm=(1, 2.4)), V.T_BOL + .11 * i, .16); madera(V.T_BOL + .45 + .13 * i + rng.uniform(0, .06), .14)
risa(V.T_BOL + .55, 392, .05)
# ---- 11: el pasillo se cuenta ----
fiu(V.C2 - .10, .22, 2100, 500, .2); pasos(V.C2 + .15, V.T_FI + .7, .19, .06); fiu(V.T_PAS, 1.5, 320, 1500, .20)
for j in range(5): hierro(V.T_FI + .16 * j + .26, .20, 240 + 28 * j); madera(V.T_FI + .16 * j + .27, .22); A(MO.pluck(MO.NT((0, 4, 7, 9, 12)[j], 392)), V.T_FI + .16 * j, .10)
# ---- MOMENTO ESPECIAL: por capas (rodar + botes + madera que revienta + metal + golpe grave + lo que cae después) ----
fiu(V.T_D, .95, 1700, 420, .18); rueda(V.T_CAE, V.HIT[4] - V.T_CAE + .9, .20); x = tt(V.T_UNO - V.T_CAE); A(np.sin(2 * np.pi * (46 + 14 * x / x[-1]) * x) * (x / x[-1]) ** 1.5, V.T_CAE, .16); psss(V.T_UNO - .9, .07, .85)
for a, g in zip([b[0] for b in V.BOTES[1:4]], (.62, .46, .40)): tambor(a, g * .8); madera(a, g); hierro(a, g * .35, 210)
crac(V.T_CAE, .25)
for i, h in enumerate(V.HIT):
    canon(h, .52 + .05 * i); crac(h, .50); hierro(h + .01, .34, 300 + 40 * i); tambor(h, .55); boing(h + .05, .08, 300 + 60 * i, 900 + 80 * i, .3); fiu(h + .06, .45, 500, 1300 + 100 * i, .10)
    for k in range(5): madera(h + .55 + rng.uniform(0, .7), .10)
h = V.HIT; hierro(h[0] + .30, .42, 170); madera(h[0] + .32, .4); hierro(h[1] + 1.25, .32, 190); tambor(h[1] + 1.25, .3); A(m.creak(.5), h[1] + 1.42, .10); plof(h[2] + .42, .45); hierro(h[2] + .42, .30, 150)
fiu(h[3] + .05, .85, 420, 900, .14); fiu(h[3] + .95, .55, 1100, 240, .16); fiu(h[4] + .05, 1.0, 400, 1900, .18); gallina(h[2] + .15); gallina(h[4] + .2, .12)
c = h[4] + 1.12; hierro(c, .70, 205); madera(c, .6); tambor(c, .7)
for k in range(6): A(m.metal(300, .16, .05), c + .10 + .085 * k * (1 + .06 * k), .12 * .78 ** k)          # el tubo se queda temblando de pie
A(m.creak(.35), h[4] + 1.35, .12); madera(h[4] + 1.55, .22)
# ---- 12: la bala llega cada vez más despacio… y toca la bota (silencio) ----
d = V.T_BOTA - V.HIT[4] - .5; x = tt(d); n = m.noise(d, 90, 620, .1, .15)[:len(x)]; x = x[:len(n)]; A(n * np.interp(x / d, (0, .5, 1), (1, .6, .18)), V.HIT[4] + .5, .26); A(m.layer(m.hit(330, 190, .06, .035), m.noise(.04, 500, 2600, .001, .02)), V.T_BOTA, .16)
A(m.sweep(190, 95, .16, .10), V.T_MIRA - .10, .10); plof(V.T_MUS + .40, .16); paso(V.T_MUS + .60, .07); tela(V.T_MUS + .46, .10, .22)      # traga, se le cae el muslo y se rinde
# ---- 13: remate ----
fiu(V.T_VU, 1.1, 380, 1600, .20); polvora(V.T_PU + .05, V.T_MAS - V.T_PU + .3, .07); tela(V.T_PU - .20, .14, .2); tierra(V.T_PU + .30, .30); plof(V.T_PU + .32, .22); clic(V.T_YSI + .5, .06); clic(V.T_MAS - .22, .20); cristal(V.T_MAS - .20, .08, 2637); risa(V.T_MAS + .10, 392, .06); tambor(V.T_MAS + .72, .35); madera(V.T_MAS + .72, .25)
# ---- mezcla ----
rms = lambda x: np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-6] ** 2)); n = int(TOT * SR)
mix = m.bed / rms(m.bed) * .055 + m.fx / (np.percentile(np.abs(m.fx), 99.9) + 1e-9) * .55; mix = np.tanh(mix[:n] * 1.25)
q = int(.35 * SR); mix[-q:] *= np.linspace(1, 0, q)[:, None]; mix *= .92 / np.abs(mix).max()
with wave.open(OUT, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
L = [20 * np.log10(np.sqrt(np.mean(mix[int(k * SR):int((k + 1) * SR)] ** 2)) + 1e-9) for k in range(int(TOT))]; print('dB por segundo:', ' '.join(f'{v:.0f}' for v in L))
