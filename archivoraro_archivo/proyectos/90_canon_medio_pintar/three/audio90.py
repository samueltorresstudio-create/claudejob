# Sonido del 90 (sin voz): python3 audio90.py salida.wav   · todos los golpes salen de los tiempos de video90.py, así que al meter la voz se recolocan solos
import os, sys, json, wave
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '../../../..'); OUT = os.path.abspath(sys.argv[1])
sys.path[:0] = [HERE, os.path.join(R, '.claude/skills/archivoraro/scripts'), os.path.join(R, 'archivoraro_archivo/proyectos/82_cabezas_carton/video')]
import video90 as W
from audio_core import Mix, SR
import musopts as MO
T = W.TOT; A, Z, pal = W.A, W.Z, W.pal; WK = OUT + '_wk'; os.makedirs(WK, exist_ok=True)
json.dump({'total': T, 'cut': T - .05, 'ev': [], 'beats': []}, open(WK + '/events.json', 'w')); m = Mix(WK, seed=90); rng = np.random.default_rng(90)
def clang(w, g=.3, f=620): m.add(m.layer(m.tone(f, .9, .001, .55, harm=(1, 2.76, 5.4)) * .7, m.hit(260, 90, .14, .08), m.noise(.05, 1500, 8000, .0005, .03)), w, g)
def thud(w, g=.2, pan=0): m.add(m.layer(m.hit(110, 40, .3, .14), m.noise(.1, 150, 1500, .001, .06) * .6), w, g, pan)
def clac(w, g=.16, f=900, pan=0): m.add(m.layer(m.hit(f, f * .5, .05, .03), m.noise(.04, 1800, 8000, .0005, .025), m.hit(220, 120, .06, .04) * .6), w, g, pan)
def brocha(w, d=.24, g=.05, pan=0): m.add(m.noise(d, 900, 5200, d * .35, d * .4), w, g, pan)                      # pasada de brocha mojada
def plof(w, g=.1, pan=0): m.add(m.layer(m.sweep(520, 190, .09, .05), m.noise(.08, 500, 3500, .001, .05) * .7), w, g, pan)   # goterón de pintura
def pasos(a, b, n, g=.05, pan=0):
    for k in range(n): w = a + (b - a) * (k + .5) / n + rng.uniform(-.02, .02); m.add(m.layer(m.hit(130 + 20 * rng.random(), 60, .08, .05), m.noise(.05, 300, 2500, .002, .04)), w, g * rng.uniform(.8, 1.15), pan)
def jaja(T_, f, g=.035, pan=0):
    for i, w in enumerate(T_):
        x = np.arange(int(.13 * SR)) / SR; f0 = f * (1.12 - .05 * (i % 4)) * (1 - .9 * x); ph = 2 * np.pi * np.cumsum(f0) / SR; y = (np.sin(ph) + .55 * np.sin(2 * ph) + .4 * np.sin(4 * ph) + .25 * np.sin(6 * ph)) * np.sin(np.pi * np.clip(x / .13, 0, 1)) ** .7; m.add(y, w, g, pan)
def susto(w, f=420, g=.045, pan=0): m.add(m.sweep(f, f * 1.9, .12, .08), w, g, pan)
def motor(a, b, g, pan=0):                                                          # retumbo grave CONTINUO, sin pulsos (queja del 85)
    n = b - a; y = m.noise(n, 38, 150, .3, 60); k = int(n * SR); x = np.linspace(0, n, k); y = y[:k] * (1 + .15 * np.sin(2 * np.pi * .37 * x + 1)) * np.clip(x / .35, 0, 1) * np.clip((n - x) / .4, 0, 1); m.add(y, a, g, pan)
def gira(a, b, g=.03): n = b - a; k = int(n * SR); x = np.arange(k) / SR; f = 120 + 55 * np.sin(np.pi * x / n); y = np.sin(2 * np.pi * np.cumsum(f) / SR); y = (y + .4 * np.sin(2 * np.pi * np.cumsum(f * 2.01) / SR)) * np.clip(x / .2, 0, 1) * np.clip((n - x) / .15, 0, 1); m.add(y, a, g); m.add(m.noise(n, 300, 1400, .2, 60)[:k] * np.clip((n - x) / .15, 0, 1), a, g * .5)
def brochazo(b): 
    for i in range(4): w = b[0] + (b[1] - b[0]) * i / 4; m.add(m.noise(.16, 700, 6500, .03, .1), w, .22, (-.5, .5)[i % 2])
    m.add(m.noise(.55, 250, 1800, .05, .3), b[1], .10); [plof(b[1] + .12 + .09 * i, .05, rng.uniform(-.5, .5)) for i in range(4)]
def canonazo(w, g=1.):
    m.boom(w, .7 * g, 2.2); m.add(m.layer(m.hit(85, 26, .7, .45), m.noise(.6, 200, 7000, .001, .4)), w, .55 * g); m.add(m.echo(m.noise(.7, 150, 1500, .01, .5)), w + .18, .16 * g)
SW, C1, C2, TB, TX = W.SW, W.CUT1, W.CUT2, W.TB, W.TX
# ---------- ambiente y música: se aparta en lo importante y se calla del todo antes del disparo
m.amb(m.bed_noise(1800, 6500, .5, .3), 0, SW[0], .005); m.birds(0, SW[0], 6, .012); m.birds(SW[1], A['e5'], 10, .010); m.birds(A['f1'], A['f2'] + .6, 6, .016); m.birds(SW[2], T, 6, .012)
for w in np.arange(A['e5'] + .3, A['f1'] - .2, .47): w += rng.uniform(-.06, .06); m.add(m.tone(4300, .16, .02, .06) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 31 * np.arange(int(.16 * SR)) / SR))), w, .008, rng.uniform(-.6, .6))   # grillos
MO.optA(m, 0, W.BR[0][0], .85); MO.optA(m, SW[0] + .2, W.TT - .25, .6, mel=False); MO.optA(m, W.TT + 1.7, W.BR[1][0], .6, mel=False); MO.optA(m, SW[1] + .1, A['f2'] - .1, .85); MO.optA(m, A['f2'] + .7, C1 - .05, .55, mel=False)
MO.optA(m, C1 + .1, C2 - .1, .95); MO.optA(m, C2 + .1, A['j1'], .5, mel=False); MO.optA(m, A['j1'] + .2, A['j3'], .8); MO.optA(m, SW[2] + .1, T - .35, .95)
# ---------- 1 · pintando
def pinta(a, b, f, g=.05):
    k = a
    while k < b: brocha(k, .6 / f * .75, g * rng.uniform(.75, 1.15), .3 * (-1) ** int(k * f * 2)); k += .5 / f * rng.uniform(.9, 1.12)
pinta(.02, A['a2'] + 2.0, 1.9, .06); [plof(h, .10 if i == 0 else .05, rng.uniform(-.4, .4)) for i, h in enumerate((.10, .30, .62, 1.12, 1.7, 2.25, 2.9, 3.5))]; m.add(m.noise(.2, 500, 5000, .002, .12), .08, .18)
m.whoosh(pal('a2', 8) - .5, .05, .3); m.whoosh(W.BR[0][0] - .2, .06, .25)
for b in W.BR: brochazo(b)
# ---------- 2 · el cazador
motor(SW[0], W.BR[1][0], .10); motor(SW[0], W.TI, .06, .4); gira(SW[0] + .15, SW[0] + .7, .02); gira(W.TT - .95, W.TT - .45, .02); m.whoosh(W.TT - .55, .04, .4)
canonazo(W.TT, .5); m.add(m.sweep(2600, 1100, .16, .12), W.TT + .02, .07); canonazo(W.TI, .5); [clac(W.TI + .7 + .17 * i, .05, 500 + 70 * (i % 3), rng.uniform(-.5, .5)) for i in range(6)]; thud(W.TI + 1.55, .2, .2); clang(W.TI + 1.55, .10, 420)
jaja((A['b2'] + .9, A['b2'] + 1.08, A['b2'] + 1.25), 150, .035); tc = pal('b3', 3); m.whoosh(tc - .3, .05, .25); clang(tc, .26, 540); [clac(tc + .16 + .13 * i, .05, 700 + 60 * (i % 3)) for i in range(5)]
# ---------- 3 · el vecino se parte
jaja([SW[1] + .3 + .18 * i for i in range(5)], 260, .034, -.2); jaja([SW[1] + .36 + .17 * i for i in range(5)], 340, .022, -.5); pinta(SW[1] + .2, A['d2'] - .1, 1.8, .025)
m.whoosh(A['c2'] - .05, .04, .25); [clac(A['c2'] + .55 + .13 * i, .04, 1100 + 80 * (i % 2), .2) for i in range(8)]; plof(Z['c2'] - .15, .09, .2); jaja([Z['c2'] + .15 + .17 * i for i in range(6)], 260, .036, -.3); clac(Z['c2'] + .65, .10, 620, -.2)
m.whoosh(A['d2'] - .15, .05, .25); pinta(Z['d2'] + .2, A['e1'], 2, .03)
# ---------- 4 · la lata, los cien pasos, el ojo, la noche
m.whoosh(W.TL - .6, .06, .4); clang(W.TL, .30, 460); thud(W.TL, .16); clac(W.TL + .12, .06, 700)
n = Z['e2'] - W.TL - .15; k = int(n * SR); y = m.noise(n, 1500, 9000, .05, 60)[:k]; y *= .35 + .65 * np.abs(np.interp(np.arange(k), np.linspace(0, k, 60), rng.uniform(-1, 1, 60))); m.add(y, W.TL + .2, .075, -.2); [m.add(m.noise(.06, 2500, 9000, .001, .03), W.TL + .24 + .16 * i, .09, -.2) for i in range(5)]
t1 = A['e3'] - .05; m.add(m.sweep(320, 720, .18, .12), t1, .045); thud(t1 + .3, .12); pasos(t1 + .32, Z['e3'] - .05, 11, .06); t3 = Z['e4'] + .12; t4 = t3 + .85
m.whoosh(A['e4'] - .2, .03, .25); m.add(m.tone(1568, .35, .002, .2), A['e4'] + .08, .035); pasos(t3, t4, 10, .06); m.add(m.sweep(320, 820, .2, .14), t4, .05); thud(t4 + .35, .14); pinta(t4 + .4, A['f1'] - .3, 2.6, .05)
m.add(m.sweep(700, 330, .8, .6), A['e5'] - .05, .022); clac(A['e5'] + .3, .04, 1300)
for w in (A['e6'] - .3, A['e6'] + .9): m.add(m.noise(.55, 90, 420, .3, .2), w, .10, -.3); m.add(m.noise(.4, 600, 1800, .1, .2), w + .55, .025, -.3)        # el vecino ronca
# ---------- 5 · amanece
for i, f in enumerate((784, 988, 1175)): m.add(m.tone(f, .8, .02, .45), A['f1'] + .05 + .10 * i, .03)
m.whoosh(A['f2'] + .15, .07, .8); motor(A['f2'] - .1, W.TV1, .14); thud(A['f2'] + 1.15, .22); [clac(A['f2'] + 1.2 + .14 * i, .04, 700 + 50 * (i % 3)) for i in range(5)]; m.add(m.sweep(220, 420, .2, .14), A['f2'] + .95, .05); m.whoosh(pal('f3', 2) - .2, .05, .3); clac(pal('f3', 2) + .1, .08, 1000)
m.whoosh(A['f3'] + .9, .05, .5); clac(W.TV1, .06, 1300); m.add(m.sweep(500, 800, .3, .25), W.TV1 + .1, .018); m.whoosh(W.TG + .1, .08, .7)
jaja((A['g1'] + .35, A['g1'] + .52), 260, .034, .2); susto(W.TG + .78, 380, .06, .2); ts = A['g2'] + .22; pasos(W.TG + 1.0, ts, 8, .06, .2); thud(ts, .16); m.add(m.noise(.5, 180, 700, .1, .3), ts + .02, .06); clang(ts + .02, .06, 330)
gira(pal('g3', 2) - .05, pal('g3', 2) + .45, .035); gira(pal('g3', 4) - .05, pal('g3', 4) + .3, .035); susto(pal('g3', 2) + .1, 460, .05, .2); y0 = max(.04, W.gF(2.8, W.elD(W.TSU))[1] - 1.93); td = W.TSU + (y0 / 4.9) ** .5; thud(td, .22, .2); m.add(m.sweep(700, 300, .3, .2), W.TSU, .035)
# ---------- 6 · el vaso de leche
m.whoosh(C1 - .1, .05, .25); clac(C1 + .30, .14, 1500); m.add(m.tone(2093, .5, .002, .3, harm=(1, 2.4)), C1 + .30, .04); m.add(m.noise(.32, 600, 3000, .05, .2), pal('h2', 1) - .1, .05); m.add(m.noise(.6, 600, 3200, .1, .35), pal('h2', 5) - .1, .07); m.add(m.tone(2093, .5, .002, .3, harm=(1, 2.4)), pal('h2', 5) + .52, .045); plof(pal('h2', 5) + .55, .05)
for i, f in enumerate((1568, 1318, 1046, 784)): m.add(m.tone(f, .5, .01, .3), A['h3'] + .1 + .13 * i, .025)                                                     # se borra
[thud(A['h3'] - .4 + .21 * i, .05, .3) for i in range(5)]; susto(pal('h3', 2) + .1, 420, .05, .4)
# ---------- 7 · prismáticos: el cañón se acorta (la música casi callada)
clac(C2 + .02, .10, 1100); m.add(m.sweep(400, 700, .35, .3), C2 + .1, .02); m.add(m.sweep(700, 900, .2, .15), A['i1'] + .55, .015); a = pal('i1', 4) - .05; m.add(m.sweep(1900, 260, max(.8, Z['i1'] - a - .1), 1.2), a, .035); m.add(m.noise(max(.8, Z['i1'] - a), 2500, 8000, .3, .6), a, .04)
m.ding(pal('i2', 1), .07, 1175); clac(pal('i2', 1), .06, 700); m.add(m.layer(m.hit(200, 80, .2, .12), m.tone(392, .5, .002, .3)), pal('i3', 5) if len(W.W0['i3']) > 5 else Z['i3'], .09)
# ---------- 8 · el cazador se ríe y apunta
m.whoosh(W.TW, .10, .4); jaja([W.TWf + .05 + .16 * i for i in range(6)], 150, .045); jaja([W.TWf + .12 + .17 * i for i in range(5)], 330, .022, -.4); jaja([Z['j2'] - .25 + .16 * i for i in range(3)], 150, .04)
gira(A['j3'], A['j3'] + .9, .04); motor(A['j3'], Z['j3'] + .3, .10); m.whoosh(A['j3'] + .45, .07, .5); susto(A['j3'] + .85, 420, .055, -.2); susto(A['j3'] + .95, 540, .05, .2); [thud(A['j3'] + .9 + .17 * i, .05) for i in range(4)]
# ---------- 9 · gira despacio… silencio… BUM
gira(A['k1'] + .55, Z['k1'] + .25, .055); motor(A['k1'], Z['k1'] + .3, .08); clac(Z['k1'] + .27, .16, 420); m.add(m.hit(56, 38, .14, .1), Z['k1'] + .42, .13); m.add(m.hit(50, 34, .1, .08), Z['k1'] + .57, .09)
canonazo(TB, 1.25); m.add(m.noise(.9, 1200, 7000, .02, .5), TB + .05, .12); [plof(TB + .15 + .07 * i, .05, rng.uniform(-.6, .6)) for i in range(7)]; clang(TB + .02, .14, 300)
k = int((TX - W.TJ) * SR); x = np.arange(k) / SR; n = TX - W.TJ; m.add(m.noise(n, 250, 1500, .35, 60)[:k] * (.6 + .4 * x / n), W.TJ, .10); m.add(np.sin(2 * np.pi * np.cumsum(520 - 260 * x / n + 14 * np.sin(2 * np.pi * 5 * x)) / SR) * np.clip(x / .3, 0, 1) * np.clip((n - x) / .05, 0, 1), W.TJ, .035)   # el proyectil en cámara lenta
susto(W.TJ + .85, 300, .06)
canonazo(TX, 1.35); m.add(m.noise(1.6, 80, 900, .01, .9), TX + .05, .25); m.add(m.sweep(420, 1100, .9, .7), TX + .06, .04); [clac(TX + .8 + .15 * i, .06, 480 + 60 * (i % 4), rng.uniform(-.7, .7)) for i in range(8)]
m.amb(m.bed_noise(300, 1800, .8, 3), TX + .8, W.BR[2][0] + .2, .024)                                                                              # el fuego
for i in range(4): m.whoosh(A['l1'] + .25 + .62 * i, .022, .5)
thud(W.TGO, .13); m.add(m.tone(523, .6, .004, .35, harm=(1, 2)), W.TGO + .05, .05)
# ---------- 10 · «¿me dejas el bote?»
te = Z['m2'] + .12; pasos(SW[2] + .1, Z['m1'], 13, .075, -.2); m.add(m.noise(.25, 400, 2500, .01, .15), Z['m1'], .08, -.1); pinta(SW[2] + .1, te - .2, 1.9, .028); m.whoosh(te - .08, .07, .45); clang(te + .50, .10, 980); clac(te + .50, .12, 600); jaja((te + .62, te + .78, te + .94), 290, .035); [thud(te + .5 + .35 * (i + 1), .07) for i in range(2)]
rms = lambda x: np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-6] ** 2)); bed = m.bed / rms(m.bed) * .045; fx = np.tanh(m.fx * 1.6) / 1.0
mix = np.tanh((bed + fx)[:int(T * SR)] * 1.35); fo = int(.15 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]; mix *= .84 / np.abs(mix).max()
with wave.open(OUT, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('audio', round(len(mix) / SR, 2), 's · nivel cada 2 s:', [round(float(20 * np.log10(np.sqrt(np.mean(mix[int(a * SR):int((a + 2) * SR)] ** 2)) + 1e-9)), 1) for a in range(0, int(T), 2)])
