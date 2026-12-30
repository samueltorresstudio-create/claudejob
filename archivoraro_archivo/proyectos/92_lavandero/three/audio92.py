# audio92.py — sonido del 92 (sin voz): un efecto por acción + música. python3 audio92.py salida.wav
import os, sys, wave, json
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = '/home/user/claudejob/'
sys.path[:0] = [H, R + '.claude/skills/archivoraro/scripts', R + 'archivoraro_archivo/proyectos/82_cabezas_carton/video']
import video92 as V
from video92 import tw, ult, T0
from audio_core import Mix, SR
import musopts as MO
OUT = sys.argv[1]; WK = os.path.join(os.path.dirname(os.path.abspath(OUT)), 'audV'); os.makedirs(WK, exist_ok=True)
TOT = V.TOT; json.dump({'total': TOT, 'cut': TOT - .03, 'ev': [], 'beats': []}, open(WK + '/events.json', 'w'))
m = Mix(WK, seed=92); rng = np.random.default_rng(92); tt = lambda d: np.arange(int(d * SR)) / SR; A = m.add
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
# ---- música ----
MO.optA(m, 0, V.T_F1 - .05, .9); MO.optA(m, V.T_FR, V.T_PIDE - .3, .8); MO.optA(m, V.T_PIDE - .3, V.T_SALTO, .5, mel=False); MO.optA(m, V.T_SALTO, V.T_SALE, .95)
MO.optA(m, V.T_SALE, V.T_GIRA, .5, mel=False); MO.optA(m, V.T_GIRA, V.T_TODO, .8); MO.optA(m, V.C1 + .05, V.C2 - .1, .85)
MO.optA(m, V.T_IMP, V.T_TELE, .8); MO.optA(m, V.T_TELE + .2, V.T_VAC, .45, mel=False); MO.optA(m, V.T_REC + .1, V.T_DEV, .9); MO.optA(m, V.T_SUE + .05, TOT - .05, .95)
m.amb(m.bed_noise(150, 1000, .5, .2), 0, TOT, .014)
# ---- 1 ----
ondea(0.0, .4, .16); clic(.05, .3)
for a in (.45, 1.0): clic(a, .20)
ondea(1.35, .5, .14); fiu(V.T_ZO - .05, .35, 500, 1900, .20); tambor(V.T_ZO + .50, .38); tambor(V.T_ZO + .82, .30)
for k in range(7): A(m.creak(.12), V.T_ZO + .40 + k * .10, .07)      # quinientos arcos tensándose
cristal(tw(0, "apuntándole.") + .2, .05, 2093); fiu(V.T_ZB - .25, .28, 1900, 600, .18)
fiu(V.T_F1 - .26, .26, 3600, 1300, .24); tac(V.T_F1, .5)
# ---- 2 y 3 ----
pasos(V.T_CP, V.T_FR, .15, .15); A(m.noise(.25, 500, 3500, .03, .12), V.T_FR - .05, .14)
for a in (V.T_TRES - .15, V.T_TRES + .15): clic(a, .12)
fiu(V.T_TU - .02, .2, 500, 1300, .12); fiu(V.T_F2 - .24, .24, 3800, 1200, .24); tac(V.T_F2, .5); boing(V.T_F2 + .06, .08, 500, 260, .25)
plof(V.T_PIDE - .28, .10); cristal(ult(2) + .02, .05, 3136); clic(tw(2, "pinzas.»") + .15, .16)
# ---- 4 ----
boing(V.T_SALTO, .13, 240, 820, .4); plof(V.T_SALTO + .45, .34)
for a in V.T_S: fiu(a - .30, .24, 400, 1100, .13); agua(a + .10, .42); tela(a + .13, .20)
for k in range(9): f = rng.uniform(900, 1700); A(m.sweep(f, f * 1.7, .05, .035), V.T_S[2] + .7 + k * .29, .035)
# ---- 5 ----
pasos(V.T_E + .1, T0[5] - .2, .19, .10)
for _, a in V.DES: clic(a - .02, .28); ondea(a + .02, .4, .22); tela(a + .36, .14)
# ---- 6 ----
fiu(V.T_TIR - .30, .25, 300, 700, .10); A(m.noise(.30, 900, 6000, .01, .16), V.T_TIR, .34)
for k in range(5): plof(V.T_TIR + .08 + k * .11, .20); A(m.noise(.10, 700, 3200, .01, .05), V.T_TIR + .13 + k * .11, .10)
boing(V.T_NU - .02, .15, 200, 860, .45); A(m.layer(m.hit(170, 90, .22, .12), m.noise(.1, 200, 1400, .002, .05)), V.T_NU + .02, .36); clic(V.T_CALZ, .34); cristal(V.T_CALZ + .03, .07, 3136)
# ---- 7 ----
pasos(V.T_BU, V.T_BU + .9, .17, .10); risa(V.T_BU + .7, 330, .06); risa(V.T_BU + 1.35, 440, .05)
for a in np.arange(V.T_OYE, V.T_PLOF - .5, .42): A(m.noise(.18, 1800, 6500, .05, .09), a, .06)
fiu(V.T_PLOF - .20, .18, 500, 1500, .2); agua(V.T_PLOF, .34); plof(V.T_PLOF, .42)
# ---- 8 ----
ondea(V.T_SALE + .02, .45, .34); fiu(V.T_FU - .35, .45, 400, 2000, .24); tambor(V.T_FU + .1, .4); cristal(V.T_FU + .5, .04, 1568)
fiu(V.T_FU + 1.0, .8, 1800, 350, .18); tambor(V.T_GN, .5); A(m.metal(300, .5, .14), V.T_GN + .02, .12)
for a in np.arange(V.T_GN + .5, V.T_GIRA - .15, .5): tambor(a, .22)
fiu(V.T_GIRA, .22, 500, 1500, .18); plof(V.T_GIRA + .2, .24)
for k in range(3): risa(V.T_GIRA + .3 + k * .42, 262 * (1 + .1 * k), .07)
# ---- 9 y 10 ----
A(m.layer(m.metal(2600, .5, .16), m.noise(.1, 2500, 9000, .001, .06)), V.T_DISP - .08, .24); fiu(V.T_TODO - .06, .2, 700, 2300, .24); tambor(V.T_TODO + .03, .55)
for k in range(7): cuerda(V.T_TODO + .30 + k * .035, .16)
enjambre(V.T_TODO + .35, 1.0, .20); cristal(V.T_ERR, .10, 2093); tambor(V.T_ERR + .02, .55)
# ---- patio ----
fiu(V.C1 - .10, .22, 600, 2300, .2)
for k in range(4): A(m.sweep(3400 + 300 * (k % 2), 2700, .09, .06), V.C1 + .25 + k * .17, .035)      # pájaros
[pelota(q, .32) for q in V.T_J]; pelota(V.T_J[-1] + .72, .2); boing(V.T_SEN, .06, 400, 700, .18); pelota(V.T_PEG, .5); fiu(V.T_PEG + .03, .25, 500, 1500, .14)
pelota(V.T_PAR, .55); A(m.hit(110, 50, .2, .1), V.T_PAR, .3); fiu(V.T_PAR + .08, .3, 1300, 600, .10); pelota(V.T_CAB, .5); boing(V.T_CAB + .02, .16, 300, 620, .3); pelota(V.T_K2, .5); fiu(V.T_K2 + .04, V.T_SAB - V.T_K2, 500, 1500, .11)
tela(V.T_SAB, .50, .55); A(m.sweep(420, 120, .55, .4), V.T_SAB + .02, .14); tela(V.T_SUELTA - .1, .18, .4); q = V.T_CAE; pelota(q, .30); pelota(q + .31, .12); cristal(V.T_CAE + .2, .06, 3136); risa(V.T_CAE + .3, 494, .04)
# ---- 13: la nube ----
fiu(V.C2 - .1, .25, 2300, 500, .2); enjambre(V.C2 + .05, V.T_IMP - V.C2 + .1, .42)
x = tt(V.T_IMP - V.C2); A(np.sin(2 * np.pi * (48 * x + 9 * x * x)) * (x / x[-1]) ** 1.5, V.C2, .24)
for k in range(6): cuerda(V.C2 + .02 + k * .05, .12)
# ---- 14: las sábanas se las tragan ----
tambor(V.T_IMP, .6); tela(V.T_IMP, .5)
for i, c in enumerate(V.IMP):
    if len(c) > 6: tela(c[3], .40, .4)
    elif i % 6 == 0: tela(c[3], .14, .25)
enjambre(V.T_IMP + .05, 1.6, .13)
for a in (V.T_IMP + 1.4, V.T_IMP + 2.3): clic(a, .15)
# ---- 15: fuego ----
fuego(V.T_FUE - .1, V.T_FI - V.T_FUE + .9, .40)
for c in V.FUE: tela(c[3], .24, .3); psss(c[3] + .03, .20)
psss(V.T_FIN_F, .16); cristal(V.T_FIN_F + .12, .06, 2637)
# ---- 16 ----
fiu(V.T_TELE, .40, 400, 2600, .26); tambor(V.T_TELE + .38, .35)
for a in np.arange(V.T_MANO, V.T_VAC - .3, .17): A(m.noise(.10, 500, 2600, .02, .05), a, .16)
plof(V.T_VAC - .28, .16); A(m.sweep(520, 170, .6, .45), V.T_VAC, .16); cristal(V.T_VAC + .02, .05, 1568)
# ---- 17 ----
fiu(V.T_REC, .40, 2400, 500, .22); clic(V.T_COGE - .02, .25); ondea(V.T_COGE + .02, .4, .24); fiu(V.T_COGE + .38, .32, 500, 1500, .16)
for k in range(8): A(m.hit(rng.uniform(380, 620), 240, .06, .035), V.T_COGE + .5 + k * .05, .13)
for k in range(16): A(m.hit(rng.uniform(320, 640), 210, .06, .035), V.T_YA + .1 + k * (V.T_MIL - V.T_YA - .1) / 16, .10 + .008 * k)
tambor(V.T_MIL, .6)
for k in range(26): A(m.hit(rng.uniform(280, 700), 190, .07, .04), V.T_MIL + rng.uniform(0, .4), .16)
cristal(V.T_MIL + .05, .08, 3136)
# ---- 18 ----
for k in range(4): A(m.creak(.4), V.T_DEV + .12 + k * .09, .13)
for k in range(10): cuerda(V.T_SUE + k * .025, .26)
tambor(V.T_SUE, .6); fiu(V.T_SUE + .02, .5, 900, 3000, .28); enjambre(V.T_SUE + .05, .9, .36)
for k in range(18): tac(V.T_LLEGA + rng.uniform(-.05, .75), .10)
pasos(V.T_LLEGA + .1, V.T_VU + .2, .07, .10); fiu(V.T_VU - .15, .4, 2200, 500, .2)
# ---- 19 ----
fiu(V.T_LEV - .2, .3, 500, 1400, .12); ondea(V.T_LEV, .35, .2)
for k, s in enumerate((0, 4, 7, 12, 16)): cristal(V.T_LEV + .2 + k * .11, .045, 2093 * 2 ** (s / 12))
for a in (V.T_Y + .45, V.T_Y + 1.17): clic(a, .34); cristal(a + .02, .04, 3136)
risa(ult(18) + .08, 392, .07); tambor(ult(18) + .75, .35)
# ---- mezcla ----
rms = lambda x: np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-6] ** 2)); n = int(TOT * SR)
mix = m.bed / rms(m.bed) * .055 + m.fx / (np.percentile(np.abs(m.fx), 99.9) + 1e-9) * .55; mix = np.tanh(mix[:n] * 1.25)
q = int(.35 * SR); mix[-q:] *= np.linspace(1, 0, q)[:, None]; mix *= .92 / np.abs(mix).max()
with wave.open(OUT, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
L = [20 * np.log10(np.sqrt(np.mean(mix[int(k * SR):int((k + 1) * SR)] ** 2)) + 1e-9) for k in range(int(TOT))]; print('dB por segundo:', ' '.join(f'{v:.0f}' for v in L))
