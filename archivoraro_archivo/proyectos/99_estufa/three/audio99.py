# audio99.py — sonido del 99 (sin voz): un efecto por acción + música + ambiente por sitio. python3 audio99.py salida.wav
import os, sys, wave, json
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(H, '../../../..')) + '/'
sys.path[:0] = [H, R + '.claude/skills/archivoraro/scripts', R + 'archivoraro_archivo/proyectos/82_cabezas_carton/video']
import video99 as V
from audio_core import Mix, SR
import musopts as MO
OUT = sys.argv[1]; WK = os.path.join(os.path.dirname(os.path.abspath(OUT)), 'audV'); os.makedirs(WK, exist_ok=True)
TOT = V.TOT; json.dump({'total': TOT, 'cut': TOT - .03, 'ev': [], 'beats': []}, open(WK + '/events.json', 'w'))
m = Mix(WK, seed=99); rng = np.random.default_rng(99); tt = lambda d: np.arange(int(d * SR)) / SR; A = m.add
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
def tiro(w, g=.5, lejos=0):   # disparo por capas: chasquido, cuerpo y eco en la selva
    A(m.layer(m.noise(.05, 1500, 9000, .0004, .02), m.hit(190, 46, .30, .13) * 1.1, m.noise(.28, 120, 1800, .001, .09) * .9), w, g)
    for k, (d, q) in enumerate(((.17, .26), (.36, .15), (.60, .08))): A(m.noise(.35, 100, 1100 - 200 * k, .02, .16), w + d, g * q)
def zumb(w, g=.16): A(m.sweep(3600, 900, .09, .07) + m.noise(.09, 2500, 9000, .01, .04)[:int(.09 * SR)] * .5, w, g)      # la bala que pasa
def chapa(w, g=.3, f=900): A(m.layer(m.metal(f, .55, .16), m.noise(.04, 1500, 8000, .0005, .02) * .6), w, g)
def cuchara(w, g=.16): A(m.layer(m.tone(3100, .7, .0008, .28, harm=(1, 2.71)), m.tone(4400, .4, .0008, .15)), w, g)
def temblor(w, d, g=.3): x = tt(d); A((np.sin(2 * np.pi * 36 * x) + .5 * np.sin(2 * np.pi * 53 * x + 1)) * (x / d) ** 1.3 * (.8 + .2 * np.sin(2 * np.pi * 7 * x)), w, g)
def fuego(w, d, g=.12): n = m.noise(d, 90, 1400, .03, d * .5); x = tt(d)[:len(n)]; A(n * (.7 + .3 * np.sin(2 * np.pi * 9 * x)), w, g)
def latido(w, g=.4): A(m.hit(74, 40, .24, .11), w, g); A(m.hit(62, 36, .24, .11), w + .17, g * .7)
def nieve(w, g=.10): A(m.layer(m.noise(.13, 900, 5200, .015, .06), m.noise(.10, 250, 900, .01, .05) * .6), w, g)      # pisada que cruje en la nieve
def golpenieve(w, g=.3): A(m.layer(m.hit(130, 55, .22, .10), m.noise(.40, 300, 3200, .004, .16) * .8), w, g)
def hielo(w, g=.2, n=7):      # carámbano que se parte
    A(m.layer(m.noise(.05, 3000, 11000, .0004, .02), m.tone(3300, .25, .0008, .09, harm=(1, 1.7, 2.9))), w, g)
    for k in range(n): A(m.tone(rng.uniform(2600, 5600), .3, .0008, .10, harm=(1, 2.4)), w + rng.uniform(.03, .42), g * rng.uniform(.15, .4))
def dientes(a, b, g=.10):      # castañeteo a rachas desiguales
    w = a
    while w < b:
        for k in range(int(rng.integers(3, 7))):
            if w < b: A(m.layer(m.tone(rng.uniform(1500, 1900), .03, .0005, .012), m.hit(620, 380, .025, .012) * .6), w, g * rng.uniform(.6, 1))
            w += rng.uniform(.045, .075)
        w += rng.uniform(.18, .45)
def viento(a, b, g=.10): d = b - a; x = tt(d); n = m.noise(d, 260, 1100, d * .4, d * .4); x = x[:len(n)]; A(n * (.7 + .3 * np.sin(2 * np.pi * .7 * x)), a, g)
def soplo(w, g=.05): A(m.noise(.42, 900, 4200, .12, .2), w, g)      # el aliento
def pof(w, g=.6, f=1.0):      # el tubo escupe: aire comprimido y tapón
    A(m.layer(m.sweep(420 * f, 90 * f, .22, .10), m.hit(150 * f, 48, .30, .13) * 1.1, m.noise(.16, 200, 3000, .001, .06) * .9), w, g); tambor(w, g * .45); A(m.noise(.7, 500, 3500, .03, .35), w + .04, g * .14)
def alambre(w, g=.12): f = rng.uniform(900, 1500); A(m.layer(m.sweep(f, f * 1.5, .16, .10) * .4, m.noise(.16, 3000, 9000, .03, .06), m.metal(f * 1.6, .16, .05) * .5), w, g)
def mecha(a, b, g=.10):
    d = b - a; n = m.noise(d, 3500, 11000, .06, d); x = tt(d)[:len(n)]; A(n * (.65 + .35 * np.sign(np.sin(2 * np.pi * 23 * x + 3 * np.sin(x * 9)))), a, g)
    w = a + .1
    while w < b - .1: A(m.noise(.02, 5000, 12000, .0004, .008), w, g * 1.1); w += rng.uniform(.05, .2)
def rebote(w, g=.4, f=1.0):      # la bala contra el acero: campanazo y silbido que se va
    chapa(w, g, 980 * f); A(m.metal(420 * f, .5, .16), w, g * .5); A(m.sweep(2900 * f, 1100 * f, .42, .22), w + .03, g * .26)
def lata(w, g=.2): A(m.layer(m.metal(1350, .22, .06), m.hit(520, 260, .06, .03)), w, g)
# ---- música: se calla para la lata y vuelve en el remate ----
MO.optA(m, .02, V.T_ZO, .8); MO.optA(m, V.T_ZO, V.T_SA, .5, mel=False); MO.optA(m, V.T_SA, V.T_IN, .8); MO.optA(m, V.T_IN, V.T_NO, .65, mel=False); MO.optA(m, V.T_NO, V.T_PL - .1, .85); MO.optA(m, V.T_PL + .5, V.T_MO, .6, mel=False)
MO.optA(m, V.T_MO, V.T_NI, .85); MO.optA(m, V.T_NI, V.T_LA, .9); MO.optA(m, V.T_LA, V.T_P1 - .1, .75); MO.optA(m, V.T_P1 + .5, V.T_P2 - .1, .6, mel=False); MO.optA(m, V.T_LAR + .2, V.C1 - .05, .85)
MO.optA(m, V.C1 + .05, V.T_B2 - .1, .85); MO.optA(m, V.T_B2, V.C2 - .05, .7); MO.optA(m, V.C2, V.T_ME, .6, mel=False); MO.optA(m, V.T_ME + .2, V.T_ENCI + .2, .5, mel=False)
MO.optA(m, V.T_COG, V.T_NOP - .05, .55, mel=False); MO.optA(m, V.T_HOG + .2, V.T_CRU, .9); MO.optA(m, V.T_CRU, V.T_FI, .85); MO.optA(m, V.T_FI, V.T_LAT - .05, .6, mel=False); MO.optA(m, V.T_LAT + .30, TOT - .05, .95)
# ---- ambiente por sitio ----
def sitio(a, b, lo, hi, g, f=.25): m.amb(m.bed_noise(lo, hi, .25, .17), a, b, g, f)
for a, b in ((0, V.T_ZO), (V.T_VU, V.T_NI), (V.T_LA + .3, V.T_P1 + .2), (V.T_ME + .4, V.T_L)):      # la trinchera: viento arriba y tablas
    sitio(a, b, 180, 700, .040); sitio(a, b, 2500, 5200, .010)
for a, b in ((V.T_ZO, V.T_VU), (V.T_NI, V.T_LA + .3), (V.T_P1 + .2, V.C1), (V.C2, V.T_ME + .4), (V.T_MAN, V.T_BUM)): sitio(a, b, 300, 1300, .050); sitio(a, b, 3500, 7000, .014)      # el campo abierto
sitio(V.C1, V.C2, 120, 500, .025); sitio(V.T_BUM + .3, TOT, 200, 900, .04)
for a, b in ((.4, 2.6), (6.4, 9.0), (12.6, 15.2), (17.2, 19.6), (23.2, 26.0), (29.6, 31.8), (45.6, 48.0), (52.9, 55.0), (58.8, 61.5)): viento(a, b, .075)
def brasa(a, b, g):      # la estufa cruje mientras le queda leña
    w = a
    while w < b: A(m.noise(.03, 1200, 8000, .0004, .012), w, g * rng.uniform(.4, 1)); w += rng.uniform(.10, .42)
brasa(.1, V.T_ZO, .12); brasa(V.T_VU, V.T_NO, .08); brasa(V.T_NO, V.T_NI, .05); brasa(V.T_LA + .4, V.T_P1, .05)
# ---- 1: arranca el tubo ----
for k, q in enumerate((.02, .11, .33, .43)): A(m.creak(.11), q, .19 + .04 * k)      # dos tirones: cruje, afloja, cruje más
x = tt(.34); A(np.tanh(2 * np.sin(2 * np.pi * np.cumsum(230 + 420 * (x / .34) ** 2) / SR)) * np.sin(np.pi * x / .34), V.T_YA - .22, .10)      # chapa que cede
chapa(V.T_YA, .62, 430); tambor(V.T_YA, .4); A(m.noise(.5, 200, 2600, .01, .2), V.T_YA, .30); fuego(V.T_YA, .55, .42)
fiu(V.T_YA + .10, .5, 380, 1100, .16); boing(V.T_YA + .10, .06, 320, 640, .28); chapa(V.T_PO, .55, 300); madera(V.T_PO, .6, 110); tambor(V.T_PO, .35)
for k in range(5): tierra(V.T_YA + .25 + rng.uniform(0, .55), .06)
A(m.hit(180, 70, .30, .12), V.T_TOS, .34); A(m.noise(.35, 250, 1800, .01, .15), V.T_TOS, .32); fuego(V.T_TOS + .04, .7, .45); A(m.hit(150, 60, .24, .1), V.T_TOS + .22, .22)
dientes(.5, 2.8, .07)
# la ametralladora
fiu(V.T_ZO - .02, .36, 260, 2100, .28); clic(V.T_ZO + .30, .30); A(m.metal(700, .2, .06), V.T_ZO + .31, .22)
a = V.T_FUE; k = 0
while a <= V.T_RB: g = .52 if a < V.T_VU else .36; A(m.layer(m.noise(.04, 1500, 9000, .0004, .015), m.hit(210, 60, .12, .05) * 1.1, m.noise(.10, 140, 1700, .001, .04) * .8), a, g * rng.uniform(.85, 1.1)); a += .085 + rng.uniform(-.008, .010); k += 1
fiu(V.T_VU, .30, 2100, 260, .24)
for k in range(13):
    a = V.T_RA + (V.T_RB - V.T_RA) * k / 12; golpenieve(a, .26)
    if k % 2: zumb(a - .04, .12)
    if k % 3 == 0: madera(a + .02, .20, 170)
A(m.noise(1.2, 90, 700, .02, .5), V.T_RB, .24); hielo(V.T_RA + .36, .14, 5)
for k in range(8): nieve(V.T_RB - .3 + rng.uniform(0, .9), .07)
# ---- 2 y 3: el sargento ----
for q in (0, .20, .40, .60): paso(V.T_SA + q, .20)
dientes(V.T_SA + .7, V.T_HIE - .1, .16); A(m.creak(.14), V.T_HIE - .50, .10); fiu(V.T_HIE - .34, .32, 1900, 700, .10)
chapa(V.T_HIE, .50, 820); hielo(V.T_HIE + .01, .42, 14); boing(V.T_HIE + .04, .09, 420, 240, .3)
for k in range(5): A(m.tone(rng.uniform(2400, 4200), .16, .0008, .05), V.T_HIE + .75 + rng.uniform(0, .5), .05)
soplo(V.T_NOS - .2, .10); tela(V.T_GR, .34)
for k in range(7): tela(V.T_GR + .14 + k * .143, .20, .16)      # lo zarandea
hielo(V.T_ROM, .40, 12)
for q in (0, .13, .26): paso(V.T_SU + q, .18)
fiu(V.T_CG, .40, 380, 900, .14); chapa(V.T_CG, .16, 420)
for k in (0, 1): chapa(V.T_PON + .02 + .28 * k, .46, 330 + 50 * k); clic(V.T_PON + .02 + .28 * k, .16)      # no encaja: clonc, clonc
A(m.creak(.20), V.T_BON - .28, .16); chapa(V.T_BON, .55, 760); boing(V.T_BON + .03, .10, 420, 220, .28)
A(m.noise(.32, 200, 1500, .22, .1), V.T_ALU - .30, .20); golpenieve(V.T_ALU, .75); tambor(V.T_ALU, .4); golpenieve(V.T_ALU + .07, .5); A(m.noise(.8, 300, 3000, .01, .35), V.T_ALU + .05, .18)
for k in range(8): nieve(V.T_ALU + .2 + rng.uniform(0, .6), .09)
fiu(V.T_IN, .5, 900, 420, .08); soplo(V.T_EL - .22, .09); fiu(V.T_LUE, .42, 420, 1150, .14); zumb(V.T_LUE + .16, .16); chapa(V.T_LUE + .40, .24, 340); cristal(V.T_LUE + .55, .05, 1568); dientes(V.T_IN + .6, V.T_NO - .1, .10)
# ---- 4: el alambre ----
fiu(V.T_NO, .55, 1200, 480, .13)
for q in (.12, .34, .56): paso(V.T_NO + q, .18)
chapa(V.T_NO + .66, .26, 330); madera(V.T_NO + .66, .26, 130); clic(V.T_NO + .62, .14); A(m.metal(1500, .2, .06), V.T_NO + .64, .10)
w = V.T_AL0; n = 0
while w < V.T_TI - .05: alambre(w, .20); A(MO.pluck(MO.NT(int(2 + n * .9), 523)), w + .04, .06); w += .36 - .012 * n + rng.uniform(-.03, .03); n += 1      # cada vuelta, un tono más arriba
for k in range(13): paso(V.T_AL0 + .16 + k * .165, .13)      # corre alrededor
golpenieve(V.T_AL0 + .14, .20); A(m.creak(.34), V.T_TI + .10, .20); x = tt(V.T_SN - V.T_TI); A(np.sin(2 * np.pi * np.cumsum(700 + 900 * (x / x[-1]) ** 2) / SR) * (x / x[-1]), V.T_TI, .10); clic(V.T_SN, .34); boing(V.T_SN, .13, 900, 380, .35); cristal(V.T_SN + .02, .09, 2093)      # estira y ¡tang!
fiu(V.T_PL - .42, .30, 380, 980, .16)
chapa(V.T_PL, .50, 260); madera(V.T_PL, .75, 95); tambor(V.T_PL, .65); golpenieve(V.T_PL + .01, .45)
for k, d in enumerate((.36, .40, .43, .47, .52, .56)): madera(V.T_PL + d, .30 - .03 * k, 120 + 25 * k)      # las tablas vuelven a caer
for a in (V.T_PL + .40, V.T_PL + .45): paso(a, .22)
for k in range(7): nieve(V.T_PL + .25 + rng.uniform(0, .6), .08)
fiu(V.T_CIE, .75, 420, 1300, .11); cristal(V.T_CIE + .55, .06, 2637)
# ---- 5: el deshollinador ----
for a in (V.T_MO, V.T_MO + .19, V.T_MO + .37, V.T_MO + .56, V.T_MO + .74): paso(a, .15); paso(a + .08, .10)
for a, f in ((V.T_DES + .1, 440), (V.T_NOE + .20, 392), (V.T_NOE + .30, 523)): risa(a, f, .055, 5)
A(m.creak(.12), V.T_SUB, .12); chapa(V.T_SUB + .18, .18, 380); x = tt(.36); A(np.tanh(2 * np.sin(2 * np.pi * np.cumsum(90 + 160 * x / .36) / SR)) * (x / .36), V.T_PUF - .38, .10)      # se asoma y el tubo se atraganta
A(m.hit(170, 60, .30, .12), V.T_PUF, .50); A(m.noise(.45, 200, 2200, .005, .18), V.T_PUF, .42); tambor(V.T_PUF, .35); boing(V.T_PUF + .06, .09, 300, 620, .26); paso(V.T_PUF + .34, .24)
tela(V.T_CAL - .02, .22); boing(V.T_CAL + .02, .05, 500, 760, .2)
for k in range(6): A(m.tone(2794 if k % 2 else 3136, .28, .001, .12, harm=(1, 2.1)), V.T_NOE - .28 + k * .11, .045)      # cascabeles de Papá Noel
A(m.hit(150, 55, .28, .12), V.T_PLO, .36); A(m.noise(.35, 220, 2000, .005, .15), V.T_PLO, .30); boing(V.T_PLO + .05, .09, 420, 700, .25)      # el tubo eructa
# ---- 6: el día más fácil ----
fiu(V.T_NI, .9, 300, 1700, .24); A(m.creak(.28), V.T_NI + .70, .12); soplo(V.T_NI + 1.0, .12); A(m.noise(.30, 1400, 5200, .1, .1), V.T_SOR + 1.35, .10); cuchara(V.T_SOR + 1.95, .06)
tela(V.T_MAN0 + .1, .34, .4); tela(V.T_MAN0 + .5, .22, .3); fiu(V.T_PLA, .7, 1200, 500, .14); chapa(V.T_PLA + .75, .14, 460)
for k, a in enumerate(V.T_BAL): tiro(a - .10, .20); rebote(a, .62, (1.0, 1.22, .88, 1.35, 1.1)[k]); A(m.tone(2350 * (1.0, 1.22, .88, 1.35, 1.1)[k], .5, .0006, .16, harm=(1, 2.76, 5.4)), a, .20)      # «clin»
hielo(V.T_BAL[2] + V.D_AZ, .24, 5); cuchara(V.T_BAL[3] + .35, .10); risa(V.T_BAL[2] + .3, 330, .06, 7)
# ---- 7: dos latas ----
fiu(V.T_LA, .9, 1700, 280, .23); lata(V.T_LA + .62, .14); dientes(V.T_LA + 1.0, V.T_DRO - .5, .08)
for d in (V.T_DRO, V.T_DR2): lata(d, .26); A(m.sweep(520, 1500, .26, .3), d + .02, .10); chapa(d + .27, .24, 380)
for a, f, b in ((V.T_P1, 1.0, V.T_COR), (V.T_P2, .84, V.T_LAR)):
    tela(a - .24, .16); pof(a, .95, f); A(m.noise(.6, 150, 1200, .01, .25), a + .03, .22)
    for k in range(6): nieve(a + .2 + rng.uniform(0, .6), .07)
    A(m.sweep(700 * f, 1500 * f, (b - a) * .45, .5), a + .08, .10); A(m.sweep(1500 * f, 420 * f, (b - a) * .5, .5), a + (b - a) * .5, .13)
    golpenieve(b, .75); lata(b, .42); chapa(b + .01, .26, 1100); lata(b + .30, .24); lata(b + .48, .14)
    for k in range(9): tierra(b + .06 + rng.uniform(0, .7), .11)
boing(V.T_COR + .55, .09, 420, 200, .4); lata(V.T_L2 + .2, .12); fiu(V.T_P2 + .04, .85, 420, 1500, .16)
for k in range(4): chapa(V.T_LAR + .28 + k * .09 + rng.uniform(0, .04), .09, 1300)
# ---- 8: saluda ----
fiu(V.T_SAL - .05, .55, 520, 1100, .14); tela(V.T_SAL, .14); risa(V.T_SAL + .1, 330, .075, 7); risa(V.T_SAL + .28, 494, .06, 6); risa(V.T_YA8 + 1.25, 330, .06, 6); cuchara(V.T_SAL + .5, .06)
# ---- 9: la papelera ----
fiu(V.C1 - .08, .22, 600, 2300, .20)
for k in range(9): A(m.noise(.04, 1500, 8000, .001, .015), V.C1 + .15 + rng.uniform(0, 1.0), .10)      # papel arrugado
fiu(V.T_TAP, .25, 500, 900, .08); tela(V.T_TAP + .02, .14); fiu(V.T_B1 - .26, .26, 420, 1200, .12); fiu(V.T_B1, .24, 1200, 900, .11); A(m.noise(.10, 900, 6000, .001, .035), V.T_CAR1, .34); plof(V.T_CAR1, .34); boing(V.T_CAR1 + .03, .10, 520, 280, .25)
plof(V.T_CAR1 + .48, .12); plof(V.T_CAR1 + .76, .07); risa(V.T_CAR1 + .45, 440, .05, 4)
fiu(V.T_B2 - .30, .28, 420, 1300, .13); x = tt(V.T_ENC - V.T_B2); d_ = V.T_ENC - V.T_B2; A(np.sin(2 * np.pi * np.cumsum(620 + 800 * np.sin(np.pi * x / d_)) / SR) * np.sin(np.pi * x / d_) ** .6, V.T_B2, .12)      # sube y baja con la bola
for k in range(7): A(MO.pluck(MO.NT(int(9 + 5 * np.sin(np.pi * k / 6)), 523)), V.T_B2 + .10 + k * .115, .06)
A(m.noise(.12, 700, 5000, .002, .05), V.T_ENC, .32); chapa(V.T_ENC, .24, 1500); plof(V.T_ENC + .10, .2); cristal(V.T_ENC + .12, .11, 2093); cristal(V.T_ENC + .20, .09, 2637); boing(V.T_ENC + .32, .08, 360, 200, .25)
# ---- 10: por arriba no hay nada ----
fiu(V.C2 - .08, .22, 2100, 500, .20); tiro(V.C2 + .32, .20); rebote(V.C2 + .42, .55, 1.1); tiro(V.T_BP - .10, .20); rebote(V.T_BP, .62, .92)
fiu(V.T_ARR, .85, 320, 1500, .20); viento(V.T_ARR + .5, V.T_ME + .2, .14); cristal(V.T_ME - .05, .05, 1568); fiu(V.T_ME, .9, 1500, 260, .22)
# la cerilla, en silencio
lata(V.T_ME + .75, .10); A(m.noise(.20, 1800, 9000, .02, .08), V.T_ENCI - .10, .36); A(m.noise(.35, 800, 6000, .01, .2), V.T_ENCI, .26); mecha(V.T_ENCI + .05, V.T_L, .13); lata(V.T_DR3, .28); A(m.sweep(520, 1500, .26, .3), V.T_DR3 + .02, .10); chapa(V.T_DR3 + .27, .24, 380); tela(V.T_L - .28, .18)
# ---- 11: la tercera, por capas ----
a = V.T_L; pof(a, 1.0, .72); x = tt(.9); A(np.sin(2 * np.pi * (44 * x + 70 * (1 - np.exp(-x * 12)) / 12)) * np.exp(-x * 4.5), a, .75); A(m.noise(.9, 120, 1000, .005, .3), a, .34); chapa(a + .02, .22, 300)
d_ = V.T_AP0 - a; A(m.layer(m.sweep(260, 1900, d_, d_ * .7) * .45, m.noise(d_, 700, 6500, d_ * .25, d_ * .5)), a + .05, .34)      # el aire que corta, y que se va apagando
# arriba: solo la mecha, un hilo de viento y un latido muy lejano
mecha(V.T_AP0 - .3, V.T_AP1 + .1, .035); viento(V.T_AP0 - .1, V.T_AP1 + .1, .05); latido(V.T_AP0 + .35, .16); cristal(V.T_AP0 + .75, .030, 3136)
d_ = V.T_MAN - V.T_AP1; A(m.layer(m.sweep(2100, 300, d_, d_ * .9) * .6, m.noise(d_, 500, 5500, d_ * .8, d_ * .2)) * np.linspace(.15, 1, int(d_ * SR)), V.T_AP1, .42); mecha(V.T_AP1, V.T_MAN, .10)
a = V.T_MAN; plof(a, .62); tela(a, .55, .4); lata(a + .02, .30); boing(a + .04, .10, 240, 420, .25); lata(a + .22, .14)
# ---- 12 y 13 ----
mecha(V.T_MAN + .05, V.T_BUM - .03, .13); lata(V.T_COG, .20); fiu(V.T_COG, .35, 420, 760, .07); boing(V.T_LEE - .05, .06, 300, 420, .2)
tambor(V.T_NOP, .55); A(m.tone(98, 1.1, .02, .5, harm=(1, 2, 3)), V.T_NOP, .20); tambor(V.T_POL, .7); A(m.tone(92.5, .8, .02, .5, harm=(1, 2, 3)), V.T_POL, .24); boing(V.T_POL + .03, .10, 300, 900, .22)
A(m.sweep(300, 1700, .5, .6) * np.linspace(.1, 1, int(.5 * SR)), V.T_BUM - .52, .16)
# ---- 14: ¡BUM! por capas ----
b = V.T_BUM; x = tt(3.0); A(np.sin(2 * np.pi * (30 * x + 75 * (1 - np.exp(-x * 9)) / 9)) * np.exp(-x * 1.7), b, .95); A(m.noise(2.4, 40, 900, .004, .75), b, .75); A(m.noise(.4, 700, 9000, .001, .12), b, .85); A(m.metal(260, 1.6, .55), b + .02, .40); fuego(b + .05, 1.6, .5)
for k, d in enumerate((.32, .66, 1.02)): A(m.noise(.7, 60, 700 - 120 * k, .04, .3), b + d, .30 - .08 * k)
for k in range(12): madera(b + .45 + rng.uniform(0, 1.1), .10, rng.uniform(120, 260))
for k in range(10): nieve(b + .4 + rng.uniform(0, 1.2), .10)
fiu(b + .10, .62, 500, 1500, .18); fiu(b + .28, .55, 1600, 500, .16)
for a in (V.T_ATE, V.T_ATE + .14): golpenieve(a, .70); tambor(a, .45); plof(a, .4)
golpenieve(V.T_HOG, .60); madera(V.T_HOG, .55, 100); A(m.noise(.5, 500, 5000, .01, .25), V.T_HOG, .22); fuego(V.T_HOG, .8, .35)
sitio(V.T_BUM + .5, TOT, 90, 900, .055); brasa(V.T_BUM + .8, TOT - .1, .20)      # el fuego se queda ardiendo hasta el final
for who, d in (('a', 0), ('y', .30)):
    for k in range(13): a = V.T_COR2 + d + .06 + k * .165; nieve(a, max(.03, .20 - .012 * k))
for k in range(5): f = 900 + 90 * (k % 2); A(m.sweep(f, f * .7, .16, .12), V.T_COR2 + .05 + k * .24, .085 - .010 * k); A(m.sweep(f * 1.3, f * .95, .14, .10), V.T_COR2 + .17 + k * .24, .07 - .008 * k)      # «¡ay, ay!»
for k in range(3): A(m.noise(.35, 1500, 6000, .05, .18), V.T_COR2 + .1 + .5 * k, .10)      # los pantalones, que humean
# ---- 15: cruzan ----
fiu(V.T_CRU, .80, 1500, 420, .20)
for w, (P, Q, a, d) in V.SITIO.items():
    s = .155 + .012 * len(w) + .004 * (ord(w[0]) % 5); k = V.T_CRU + a
    while k < V.T_CRU + a + d: nieve(k, .17); k += s
    tela(V.T_CRU + a + d + .02, .12, .2); fiu(V.T_CRU + a + d, .2, 500, 1000, .05)
for q in (.10, .42, .95): soplo(V.T_MANOS + q, .11)
fuego(V.T_MANOS, 1.0, .20)
# ---- 16: otra latita ----
fiu(V.T_FI, .70, 480, 900, .09)
for j in range(5): A(m.sweep(1500 + 130 * j, 900, .05, .04), V.T_FI + .80 + .42 * j, .10); cristal(V.T_FI + .81 + .42 * j, .03, 3136)      # se le deshace el bigote, gota a gota
tela(V.T_LAT - .45, .10); lata(V.T_LAT, .22); fiu(V.T_LAT - .08, .30, 500, 1300, .11); cristal(V.T_LAT + .32, .13, 2637); cristal(V.T_LAT + .40, .09, 3520)
risa(V.T_FIN + .10, 294, .07, 5); tambor(V.T_FIN + .55, .45); cristal(V.T_FIN + .55, .07, 2093)
# ---- mezcla ----
rms = lambda x: np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-6] ** 2)); n = int(TOT * SR)
mix = m.bed / rms(m.bed) * .055 + m.fx / (np.percentile(np.abs(m.fx), 99.9) + 1e-9) * .55; mix = np.tanh(mix[:n] * 1.25)
q = int(.30 * SR); mix[-q:] *= np.linspace(1, 0, q)[:, None]; mix *= .92 / np.abs(mix).max()
with wave.open(OUT, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
L = [20 * np.log10(np.sqrt(np.mean(mix[int(k * SR):int((k + 1) * SR)] ** 2)) + 1e-9) for k in range(int(TOT))]; print('dB por segundo:', ' '.join(f'{v:.0f}' for v in L))
