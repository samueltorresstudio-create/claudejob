# audio93.py — sonido del 93 (sin voz): un efecto por acción + música. python3 audio93.py salida.wav
import os, sys, wave, json
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = '/home/user/claudejob/'
sys.path[:0] = [H, R + '.claude/skills/archivoraro/scripts', R + 'archivoraro_archivo/proyectos/82_cabezas_carton/video']
import video93 as V
from video93 import tw, ult, T0
from audio_core import Mix, SR
import musopts as MO
OUT = sys.argv[1]; WK = os.path.join(os.path.dirname(os.path.abspath(OUT)), 'audV'); os.makedirs(WK, exist_ok=True)
TOT = V.TOT; json.dump({'total': TOT, 'cut': TOT - .03, 'ev': [], 'beats': []}, open(WK + '/events.json', 'w'))
m = Mix(WK, seed=93); rng = np.random.default_rng(93); tt = lambda d: np.arange(int(d * SR)) / SR; A = m.add
def tambor(w, g=.35): x = tt(.7); A(np.sin(2 * np.pi * (62 * x + 60 * (1 - np.exp(-x * 22)) / 22)) * np.exp(-x * 6), w, g)
def fiu(w, d, f0, f1, g=.1): A(m.layer(m.sweep(f0, f1, d, d * .7) * .5, m.noise(d, 1200, 7000, d * .4, d * .4) * .8), w, g)
def cristal(w, g=.05, f=2637): A(m.layer(m.tone(f, 1.0, .001, .6, harm=(1, 2.76)), m.tone(f * 1.5, .7, .001, .4)), w, g)
def plof(w, g=.2): A(m.layer(m.hit(210, 70, .16, .09), m.noise(.18, 200, 1600, .004, .09)), w, g)
def paso(w, g=.07): A(m.layer(m.hit(140, 60, .1, .07), m.noise(.06, 300, 2500, .002, .05) * .7), w, g)
def pasos(a, b, e=.24, g=.07):
    while a < b: paso(a, g); a += e
def boing(w, g=.14, f0=220, f1=760, d=.36): x = tt(d); A(m.sweep(f0, f1, d, d * .8) * (1 + .4 * np.sin(2 * np.pi * 21 * x)), w, g)
def clic(w, g=.18): A(m.layer(m.tone(2100, .04, .0005, .025), m.noise(.025, 1800, 7000, .0005, .018), m.hit(420, 240, .05, .03) * .6), w, g)
def risa(w, f=392, g=.06):
    for k in range(5): A(MO.pluck(MO.NT(7 + 2 * k, f)), w + k * .11, g)
def tac(w, g=.4): A(m.layer(m.hit(520, 170, .12, .06), m.noise(.05, 900, 7000, .0005, .035), m.tone(190, .35, .001, .18, harm=(1, 2.1, 3.3)) * .4), w, g)      # flecha en madera: vibra
def cuerda(w, g=.3): A(m.layer(m.tone(98, .35, .001, .16, harm=(1, 2, 3, 4)), m.noise(.10, 700, 5000, .0008, .05)), w, g)      # suelta el arco
def tela(w, g=.25, d=.35): A(m.layer(m.noise(d, 250, 2600, .008, d * .4), m.hit(150, 70, .16, .09) * .6), w, g)      # golpe sordo en la sábana
def ondea(w, d=.5, g=.12): A(m.noise(d, 300, 2200, d * .35, d * .4), w, g)
def agua(w, g=.3):
    A(m.layer(m.noise(.55, 500, 6500, .02, .22), m.noise(.3, 200, 1500, .01, .14)), w, g)
    for k in range(9): f = rng.uniform(500, 1500); A(m.sweep(f, f * 1.9, .07, .05), w + .12 + rng.uniform(0, .5), g * .16)
def psss(w, g=.2): A(m.noise(.8, 2600, 11000, .004, .34), w, g)
def fuego(w, d, g=.12): x = tt(d); n = m.noise(d, 90, 900, d * .3, d * .3); A(n[:len(x)] * (.7 + .3 * np.sin(2 * np.pi * 9 * x[:len(n)])), w, g)
def pelota(w, g=.4): A(m.layer(m.hit(230, 95, .20, .11), m.noise(.06, 500, 3500, .0008, .04) * .7, m.tone(310, .12, .001, .06) * .4), w, g)
def enjambre(w, d, g=.2): x = tt(d); n = m.noise(d, 900, 5200, d * .6, d * .3); A(n[:len(x)] * (.75 + .25 * np.sin(2 * np.pi * 23 * x[:len(n)])), w, g)
def pala(w, g=.22): A(m.layer(m.noise(.13, 1200, 6500, .004, .06), m.hit(300, 130, .10, .05) * .6), w, g)      # la pala muerde la tierra
def tierra(w, g=.2): A(m.layer(m.noise(.32, 180, 2400, .01, .13), m.hit(120, 60, .14, .08) * .6), w, g)      # cae la palada
def canon(w, g=.55): A(m.layer(m.hit(120, 34, .55, .26), m.noise(.5, 60, 1600, .001, .16), m.noise(.05, 1500, 8000, .0005, .03) * .7), w, g)
def madera(w, g=.35): A(m.layer(m.hit(260, 110, .16, .08), m.tone(150, .25, .001, .11, harm=(1, 2.3, 3.9)) * .5, m.noise(.05, 600, 4000, .0008, .03)), w, g)
def trompeta(w, f, d, g=.12):
    x = tt(d); v = 1 + .006 * np.sin(2 * np.pi * 6 * x) * np.minimum(1, x * 6); ph = 2 * np.pi * f * np.cumsum(v) / SR; e = np.minimum(1, x / .025) * np.minimum(1, (d - x) / .05); A(sum(np.sin(k * ph) / k ** (1.0 + .5 * (1 - np.minimum(1, x / .06))) for k in range(1, 9)) * e, w, g)
def temblor(w, d, g=.3): x = tt(d); A((np.sin(2 * np.pi * 36 * x) + .5 * np.sin(2 * np.pi * 53 * x + 1)) * (x / d) ** 1.3 * (.8 + .2 * np.sin(2 * np.pi * 7 * x)), w, g)
C = V.CIC
def cavar(a, b, fase, g=.2):
    k = np.floor((a + fase * C) / C) - 1
    while k * C < b + C:
        z = (k - 0) * C - fase * C
        if a <= z + .28 * C < b: pala(z + .28 * C, g)
        if a <= z + .85 * C < b: tierra(z + .85 * C, g * .8)
        k += 1
# ---- música ----
MO.optA(m, 0, V.T_OB, .85); MO.optA(m, V.T_OB + .6, V.T_AQ - .1, .75); MO.optA(m, V.T_AQ, V.T_TOC, .5, mel=False); MO.optA(m, V.T_GLU, V.T_MU - .1, .9)
MO.optA(m, V.T_BU, V.T_OYE, .8); MO.optA(m, V.T_OYE, V.T_PAF, .45, mel=False); MO.optA(m, V.T_CU, V.T_MAN, .9); MO.optA(m, V.T_MAN, V.T_AM, .5, mel=False)
MO.optA(m, V.T_AM + .3, V.T_ERR - .4, .9); MO.optA(m, V.C1 + .05, V.C2 - .1, .85); MO.optA(m, V.C2, V.T_POL, .9); MO.optA(m, V.T_POL, V.T_TIE, .5, mel=False); MO.optA(m, V.T_TUM - .1, V.T_NOM - .1, .4, mel=False); MO.optA(m, V.T_MANO + .4, TOT - .05, .9)
m.amb(m.bed_noise(150, 1000, .5, .2), 0, TOT, .014)
# ---- 1–3: el hoyo ----
cavar(0, V.T_ES - .3, .66, .24)
for k, a in enumerate((V.T_OB, V.T_OB + .30, V.T_OB + .62)): canon(a, .42 - .08 * k)
fiu(V.T_OB + .05, .55, 2300, 420, .2); canon(V.T_OB + .60, .6); tierra(V.T_OB + .75, .3); tierra(V.T_OB + 1.0, .2)
for k in range(3): boing(V.T_NAD + .16 * k, .10, 260 + 60 * k, 700, .26)
risa(V.T_NAD + .5, 440, .05); pasos(V.T_CA, V.T_CA + .7, .11, .16); fiu(V.T_CA + .6, .2, 500, 1300, .1); clic(V.T_CA + .95, .14)
for k in range(5): madera(V.T_AQ + k * .35, .24); paso(V.T_AQ + .1 + k * .35, .2)
fiu(V.T_TOC - .2, .18, 400, 1300, .15); A(m.metal(620, .5, .16), V.T_TOC, .22); madera(V.T_TOC, .3); boing(V.T_TOC + .1, .09, 480, 240, .3); A(m.sweep(260, 130, .16, .1), V.T_GLU, .26)
# ---- 4 ----
fiu(V.T_COL, .75, 300, 1500, .2)
for a, b, _, _ in V.OB: fiu(a, b - a, 1900, 420, .24)
for a in (V.T_TI[2], V.T_TI[3]): plof(a, .6); tambor(a, .6); tierra(a + .1, .5); tierra(a + .45, .35)
pasos(V.T_RA + .05, V.T_RA + .65, .11, .16)
for a in V.T_TI: canon(a, .62); cristal(a + .08, .04, 2093); fiu(a + .1, .35, 1800, 500, .10)
# ---- 5 ----
fiu(V.T_RA, .7, 1500, 350, .18); pasos(V.T_RA + .3, V.T_PARA, .19, .13)
for a in np.arange(V.T_RA + .5, V.T_PARA, .55): A(m.creak(.25), a, .08)
A(m.creak(.35), V.T_RARO, .14); madera(V.T_MU, .5); boing(V.T_MU, .16, 200, 900, .4); fiu(V.T_MU + .05, .4, 600, 1700, .14); madera(V.T_MU + 1.25, .25)
q = V.T_TROM
for d, f in ((0, 392), (.13, 523), (.26, 659), (.39, 784)): trompeta(q + d, f, .12 if f < 784 else .42, .13)
# ---- 6 ----
fiu(V.T_BU, .25, 1200, 300, .14); madera(V.T_BU + .27, .5); tambor(V.T_BU + .27, .35); cavar(V.T_BU + .4, V.T_PAF - .7, .30, .2)
risa(V.T_MOT, 330, .06); risa(V.T_MOT + .75, 440, .05); clic(V.T_FLO, .14); cristal(V.T_FLO, .04, 3136)
pala(V.T_PAF - .5, .3); fiu(V.T_PAF - .18, .16, 500, 1400, .16); tierra(V.T_PAF, .55); plof(V.T_PAF, .42); risa(V.T_PAF + .3, 294, .05)
# ---- 7 y 8 ----
fiu(V.T_CU, .75, 350, 1700, .2)
for a in V.T_N: tambor(a, .4)
for k, a in enumerate(V.NAC[5:18]): plof(a, .24); cristal(a + .02, .03, 1568 * 2 ** (k / 12))
fiu(V.T_RI, .6, 1500, 600, .18); risa(V.T_RI + .5, 262, .09); risa(V.T_RI + 1.05, 262, .08)
for a in (V.T_MAN, V.T_MAN + .25):
    for k in range(5): A(m.creak(.12), a + k * .10, .09)
for k in range(4): plof(V.T_DOR + .07 * k, .22)
cristal(V.T_DOR + .3, .05, 2093); A(m.noise(.7, 120, 700, .35, .25), V.T_DOR + .25, .16)      # ronquido de los cañones
# ---- 9 ----
fiu(V.T_UL, .5, 1300, 400, .15); cavar(V.T_UL + .3, V.T_SUY - .1, .1, .22); clic(V.T_SUY, .2); fiu(V.T_SUY + .4, .25, 500, 1300, .1); boing(V.T_MET, .12, 300, 800, .3); plof(V.T_MET + .42, .45)
for k in range(7): a = V.T_TAP - .05 + k * (V.T_APA - V.T_TAP + .05) / 7; pala(a - .06, .18); tierra(a + .28, .34)
psss(V.T_AM - .15, .2); cristal(V.T_AM, .04, 1046)
# ---- 10 y 11 ----
for k in range(5): A(m.sweep(3300 + 260 * (k % 2), 2600, .09, .06), V.T_AM + .5 + k * .19, .03)
fiu(V.T_BR, .7, 350, 1600, .18); cristal(V.T_COP, .12, 2637); cristal(V.T_COP + .06, .08, 3520); risa(V.T_GAN + .1, 330, .06); boing(V.T_GAN - .2, .08, 260, 700, .25)
for k in range(8): plof(V.T_GAN + k * .11, .07)
fiu(V.T_ERR - .4, .35, 500, 1500, .14); tambor(V.T_ERR, .55); cristal(V.T_ERR, .10, 2093)
# ---- playa ----
fiu(V.C1 - .10, .22, 600, 2300, .2); A(m.noise(2.6, 300, 2600, 1.2, 1.2), V.C1, .07); A(m.noise(3.0, 300, 2600, 1.4, 1.4), V.C1 + 3.2, .07)
for a in V.PT: pala(a - .14, .2); fiu(a, .22, 500, 1300, .07); plof(a + .37, .3); tierra(a + .38, .22)      # cada palada: clava, vuela y cae en el montón
pasos(V.T_MON + .1, V.T_DELA - .04, .13, .2); tambor(V.T_DELA, .3); boing(V.T_DELA, .1, 420, 220, .3); plof(V.T_DELA + .05, .2)
fiu(V.T_SOSP + .22, .36, 400, 1300, .16); plof(V.T_SOSP + .62, .35); fiu(V.T_SOSP + .82, .5, 700, 1500, .09); pasos(V.T_CZ - .72, V.T_CZ - .32, .09, .16); tierra(V.T_CZ + .32, .3)
cristal(V.T_SOSP + .25, .06, 3136); fiu(V.T_CZ - .30, .26, 500, 1600, .16); madera(V.T_CZ, .6); tambor(V.T_CZ, .35); tela(V.T_ENC, .2)
# ---- 14 y 15: el túnel ----
fiu(V.C2 - .10, .22, 2100, 500, .2); fiu(V.C2 + .30, .25, 400, 1200, .14)
for k in range(5): madera(V.C2 + .56 + k * (V.T_SL - V.C2 - .56) / 5, .3)      # peldaños
A(m.noise(V.T_LL - V.T_SL, 1800, 7000, .05, .1), V.T_SL, .22); fiu(V.T_SL, V.T_LL - V.T_SL, 1700, 420, .2)      # resbala por los largueros
plof(V.T_LL, .5); tambor(V.T_LL, .35); madera(V.T_TUN + .03, .6); boing(V.T_TUN + .03, .1, 260, 180, .3); A(m.noise(V.T_ST - V.T_TUN, 90, 1300, .3, .15), V.T_TUN + .05, .28)
for a in np.arange(V.T_TUN + .1, V.T_ST, .075): A(m.metal(900, .06, .02), a, .08); paso(a, .10)
for a in np.arange(V.T_TUN + .35, V.T_ST, .165): fiu(a, .12, 900, 500, .07)      # vigas que pasan
for k, a in enumerate((V.T_TUN + .5, V.T_TUN + .95, V.T_TUN + 1.35)): risa(a, 330 + 60 * k, .05)
tambor(V.T_ST, .5); madera(V.T_ST, .6); fiu(V.T_ST, .35, 500, 1400, .16)
A(m.metal(1900, .5, .2), V.T_CAM + .1, .14); plof(V.T_CAM + .56, .4); tierra(V.T_CAM + .58, .2)
for k, a in enumerate(V.T_TAPAS): madera(a, .55); tambor(a, .25); cristal(a + .04, .05, 2093 * 2 ** (k * 2 / 12))
psss(V.T_POL - .05, .3); fuego(V.T_POL, V.T_TZ - V.T_POL + .7, .24); A(m.noise(V.T_TZ + .5 - V.T_POL, 3500, 12000, .1, .3), V.T_POL, .16); A(m.noise(V.T_BOOM - .16 - V.T_MEC, 3500, 12000, .15, .02), V.T_MEC, .2); fiu(V.T_MEC, .35, 1500, 400, .14); pasos(V.T_POL + .15, V.T_POL + 1.1, .08, .12); fiu(V.T_TZ - .1, .7, 350, 1500, .16)
# ---- 16: la taza tiembla ----
temblor(V.T_TIE - .5, V.T_BOOM - V.T_TIE + .32, .40)
for a in np.arange(V.T_TIE - .4, V.T_MEC + .1, .052): cristal(a, .012 + .05 * (a - V.T_TIE) / (V.T_BOOM - V.T_TIE), rng.choice([2637, 2794, 2960]))
# ---- 17: ¡boom! ----
b = V.T_BOOM; x = tt(3.0); A(np.sin(2 * np.pi * (30 * x + 70 * (1 - np.exp(-x * 9)) / 9)) * np.exp(-x * 1.4), b, .95); A(m.noise(2.6, 40, 900, .004, .9), b, .8); A(m.noise(.35, 700, 8000, .001, .12), b, .8); canon(b + .16, .6); canon(b + .42, .6)
for k in range(26): tierra(b + .5 + rng.uniform(0, 1.7), .12)
fiu(V.T_AI - .1, .7, 380, 1300, .16)
for k, s in enumerate((0, 4, 7, 11, 14, 11, 7, 4)): A(MO.pluck(MO.NT(s, 523)), V.T_AI + .35 + k * .125, .13)      # flotando: cajita de música
fiu(V.T_CAE, V.T_LAND - V.T_CAE - .02, 1900, 260, .32)
# ---- 18 y 19 ----
tambor(V.T_LAND, .8); madera(V.T_LAND, .7); plof(V.T_LAND, .5); boing(V.T_LAND + .06, .10, 200, 420, .35)
for k in range(12): tierra(V.T_LAND + .1 + rng.uniform(0, 1.4), .11)
A(m.layer(m.metal(1700, .3, .08), m.hit(700, 400, .06, .03)), V.T_LAND + .88, .2); clic(V.T_LAND + 1.12, .14)
tambor(V.T_NOM, .5); cristal(V.T_NOM, .09, 1568); cristal(V.T_NOM + .02, .07, 1661)
tierra(V.T_MANO - .05, .4); boing(V.T_MANO, .16, 200, 760, .34); A(m.metal(700, .5, .18), V.T_MANO + .12, .16); clic(V.T_DA, .12)
tierra(V.T_ESTA - .2, .35); boing(V.T_ESTA - .2, .13, 180, 560, .35); clic(V.T_UST, .3); madera(V.T_UST, .25); risa(ult(18) + .08, 392, .07); tambor(ult(18) + .75, .35)
# ---- detalles del fondo (24-12): avionetas, pelota de los bañistas, artilleros, nana de grillos ----
def avioneta(w, d, g=.05): x = tt(d); f = 92 * (1 + .10 * np.tanh((d / 2 - x) * 1.6)); p = 2 * np.pi * np.cumsum(f) / SR; A((np.sin(p) + .6 * np.sin(2 * p) + .4 * np.sin(3 * p)) * (.6 + .4 * np.sin(2 * np.pi * 17 * x)) * np.sin(np.pi * x / d) ** 2, w, g)
avioneta(V.T_RI, 3.8)
for k in range(int(V.C1 / .9) + 1, int(V.C2 / .9) + 1):
    if V.C1 < k * .9 < V.C2: pelota(k * .9, .10)
for a in V.T_TI: A(m.metal(520, .25, .07), a - .30, .07)
madera(V.T_MAN + .15, .18); madera(V.T_MAN + .45, .14)
for a, b in ((0, V.T_COL - .2), (V.T_UL + .5, V.T_APA - .3)):
    for w_ in np.arange(a + .3, b, .85):
        for q_ in range(3): A(m.tone(4300, .05, .004, .03), w_ + q_ * .07, .010)
# ---- mezcla ----
rms = lambda x: np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-6] ** 2)); n = int(TOT * SR)
mix = m.bed / rms(m.bed) * .055 + m.fx / (np.percentile(np.abs(m.fx), 99.9) + 1e-9) * .55; mix = np.tanh(mix[:n] * 1.25)
q = int(.35 * SR); mix[-q:] *= np.linspace(1, 0, q)[:, None]; mix *= .92 / np.abs(mix).max()
with wave.open(OUT, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
L = [20 * np.log10(np.sqrt(np.mean(mix[int(k * SR):int((k + 1) * SR)] ** 2)) + 1e-9) for k in range(int(TOT))]; print('dB por segundo:', ' '.join(f'{v:.0f}' for v in L))
