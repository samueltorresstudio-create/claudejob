# Sonido del clip de prueba del 89 (sin voz): python3 audio_prueba89.py A|B salida.wav
import os, sys, json, wave, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '../../../..'); OUT = os.path.abspath(sys.argv[2])
sys.path[:0] = [HERE, os.path.join(R, '.claude/skills/archivoraro/scripts'), os.path.join(R, 'archivoraro_archivo/proyectos/82_cabezas_carton/video')]
import prueba89 as V
from audio_core import Mix, SR
import musopts as MO
P = sys.argv[1]; T = V.TA if P == 'A' else V.TB; WK = OUT + '_wk'; os.makedirs(WK, exist_ok=True)
json.dump({'total': T, 'cut': T - .05, 'ev': [], 'beats': []}, open(WK + '/events.json', 'w')); m = Mix(WK, seed=89); rng = np.random.default_rng(89)
def clang(w, g=.3, f=620): m.add(m.layer(m.tone(f, .9, .001, .55, harm=(1, 2.76, 5.4)) * .7, m.hit(260, 90, .14, .08), m.noise(.05, 1500, 8000, .0005, .03)), w, g)   # hierro contra hierro
def cimbreo(w, g=.05): x = np.arange(int(.7 * SR)) / SR; m.add(np.sin(2 * np.pi * 330 * x) * (.5 + .5 * np.sin(2 * np.pi * 21 * x)) * np.exp(-x * 6), w, g)
def tiro(w, g=.2, pan=0): m.add(m.layer(m.hit(100, 34, .3, .18), m.noise(.25, 400, 6000, .001, .16)), w, g, pan); m.add(m.echo(m.noise(.3, 200, 1800, .002, .22)), w + .1, g * .25, pan)
def silba(w, g=.05, pan=0): m.add(m.sweep(2600, 1100, .22, .16), w, g, pan)
def thud(w, g=.2): m.add(m.layer(m.hit(110, 40, .3, .14), m.noise(.1, 150, 1500, .001, .06) * .6), w, g)
def hojas(w, d=.5, g=.05): m.add(m.noise(d, 1800, 8000, d * .2, d * .5), w, g, rng.uniform(-.4, .4))
def clac(w, g=.16, f=900): m.add(m.layer(m.hit(f, f * .5, .05, .03), m.noise(.04, 1800, 8000, .0005, .025), m.hit(220, 120, .06, .04) * .6), w, g)
m.amb(m.bed_noise(1800, 6500, .5, .3), 0, T - .05, .006); m.birds(0, 3.0 if P == 'A' else 1.4, 5, .012)
if P == 'A':
    MO.optA(m, 0, T - .05, .8)
    for i, h in enumerate(V.HIT): m.whoosh(h - .2, .05, .22); clang(h, .30, 560 + 40 * i); cimbreo(h + .05); clac(h + .2, .05, 500); hojas(h + .1, .4, .02)
    for h, pan in ((V.T_TIRO, -.4), (4.02, .4), (V.T_DING, .3), (5.3, -.6), (7.18, .1), (8.2, -.6)): tiro(h - .1, .16, pan); silba(h - .08, .04, pan); hojas(h - .05, .5, .03)
    m.add(m.sweep(500, 1400, .5, .3), V.T_TIRO + .02, .06, -.5); clang(V.T_DING, .12, 1500); m.whoosh(3.0, .04, .35); m.add(m.noise(.3, 700, 4000, .06, .18), 3.7, .06)
    for k in range(7): m.add(m.layer(m.hit(140, 60, .08, .05), m.noise(.05, 300, 2500, .002, .04)), 5.2 + k * .13, .06, -.5)
    m.whoosh(V.T_CAE - .5, .07, .5); thud(V.T_CAE, .34); clac(V.T_CAE + .03, .08, 500); m.add(m.noise(.12, 600, 3000, .002, .07), V.T_AG, .16); thud(V.T_AG, .1)
    for z in (7.62, 8.02, 8.42, 9.15, 9.6): thud(z + .05, .08); clac(z + .06, .04, 700)
    for z in (V.HIT[3] + .52, V.T_SUELO): thud(z, .13); clac(z + .02, .05, 420)                # la maza se posa en el suelo
    for z in (9.38, 9.82): clang(z, .09, 900); cimbreo(z, .03)
else:
    MO.optA(m, 0, V.T_RAMA - .1, .55, mel=False)                                           # se calla del todo con el crujido
    m.add(m.layer(m.hit(900, 300, .06, .04), m.noise(.05, 1200, 7000, .0005, .03)), V.T_RAMA, .24, .5); m.add(m.noise(.05, 1500, 8000, .0005, .03), V.T_RAMA + .07, .12, .5)
    m.whoosh(V.T_ALZA, .07, .3); clac(V.T_ALZA + .22, .12, 700)
    for k in (2.62, 2.95, 3.18): m.add(m.hit(58, 40, .13, .1), k, .16); m.add(m.hit(52, 36, .1, .08), k + .13, .1)
    B = V.T_BUM; m.boom(B, .7, 2.2); m.add(m.layer(m.hit(85, 26, .7, .45), m.noise(.6, 200, 7000, .001, .4)), B, .55); m.add(m.echo(m.noise(.7, 150, 1500, .01, .5)), B + .18, .16)
    x = np.arange(int(.9 * SR)) / SR; m.add(m.noise(.9, 1500, 9000, .1, .6) * (.5 + .5 * np.sin(2 * np.pi * 14 * x + 6 * x * x))[:int(.9 * SR)], B + .15, .07)            # la línea de perdigones pasa silbando
    thud(B + .58, .3); m.add(m.sweep(2800, 900, .26, .18), V.T_LLEGA, .09); m.add(m.noise(.22, 2500, 9000, .01, .12), V.T_LLEGA, .15)            # el corte cruza de lado a lado… y silencio
    for k in range(9): x_ = -1.8 + k * .45; w_ = V.T_OLA + (x_ - V.XOLA) * V.VOLA; m.add(m.noise(.45, 900, 8000, .06, .25), max(V.T_OLA, w_), .085, x_ / 2.4); m.add(m.hit(90, 45, .2, .12), max(V.T_OLA, w_) + .36, .07, x_ / 2.4)      # la ola de hojas, de izquierda a derecha
    for i, w_ in enumerate(V.REAC): m.add(m.sweep(420 + 70 * i, 820 + 90 * i, .12, .08), w_ + .02, .045, (i - 2) * .3)            # cada susto, su respingo
    MO.optA(m, V.T_BARRIGA - .25, V.T_DOM, .5, mel=False)
    for i in range(5): thud(V.T_DOM + .13 * i + .46, .20 - .015 * i); m.whoosh(V.T_DOM + .13 * i + .1, .03, .3)
    for i in range(3): clac(V.T_DOM + 1.0 + .16 * i, .06, 420)
    clac(V.T_CLAC, .28, 800); clac(V.T_CLAC + .3, .30, 560); m.add(m.sweep(900, 1700, .4, .3), V.T_CLAC + .08, .02); clac(V.T_CLAC + .98, .06, 1500); clac(V.T_CLAC + 1.08, .035, 1700)
    MO.optA(m, V.T_CLAC + .45, T - .05, .9)
rms = lambda x: np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-6] ** 2)); bed = m.bed / rms(m.bed) * .045; fx = m.fx / (np.abs(m.fx).max() + 1e-9) * .85
mix = np.tanh((bed + fx)[:int(T * SR)] * 1.5); fo = int(.25 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]; mix *= .84 / np.abs(mix).max()
with wave.open(OUT, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('audio', P, round(len(mix) / SR, 2), 's')
