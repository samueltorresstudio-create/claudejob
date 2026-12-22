# audio87.py — sonido del 87 v3: música A del 82 + un efecto por acción (tiempos de video87) + voz si existe ../audio/voz87.mp3.  python3 audio87.py salida.wav
import os, sys, wave, subprocess, json
import numpy as np
HERE = os.path.dirname(os.path.realpath(__file__)); R = os.path.abspath(HERE + '/../../../..'); sys.path[:0] = [HERE, R + '/.claude/skills/archivoraro/scripts', R + '/archivoraro_archivo/proyectos/82_cabezas_carton/video']
import video87 as V
from audio_core import Mix, SR
import musopts as MO
OUTF = os.path.abspath(sys.argv[1]); TOTAL = V.TOT; CUT = TOTAL - .05; WK = os.path.join(os.path.dirname(OUTF), 'aud87'); os.makedirs(WK, exist_ok=True)
json.dump({'total': TOTAL, 'cut': CUT, 'ev': [], 'beats': []}, open(WK + '/events.json', 'w')); m = Mix(WK, seed=87); rng = np.random.default_rng(87); tw, t0, t1 = V.tw, V.t0, V.t1
L = m.layer
def splash(w, g=.25, k=1., pan=0): m.add(L(m.noise(.10 * k, 900, 7000, .001, .06), m.hit(150 / k, 50 / k, .3 * k, .14) * .8), w, g, pan); m.add(L(m.noise(.9 * k, 500, 5200, .03, .5 * k), m.noise(1.1 * k, 200, 1400, .05, .6 * k) * .7), w + .03, g * .6, pan)
def boing(w, g=.14, f=190): m.add(L(m.sweep(f, f * 2.6, .28, .2), m.sweep(f * 1.5, f * 3.6, .22, .14) * .4), w, g)
def thud(w, g=.2): m.add(L(m.hit(110, 40, .35, .14), m.noise(.1, 150, 1500, .001, .06) * .6), w, g)
def clang(w, g=.3): m.add(L(m.tone(196, 1.8, .001, 1.3, harm=(1, 2.76, 5.4, 8.9)), m.tone(311, 1.3, .001, .9, harm=(1, 2.2, 4.1)) * .6, m.hit(120, 45, .4, .2), m.noise(.08, 1500, 8000, .0005, .05)), w, g)
def plic(w, g=.06): m.add(L(m.hit(900, 1400, .06, .04), m.noise(.05, 2000, 8000, .001, .03)), w, g, rng.uniform(-.4, .4))
def laugh(w, g=.04, f=330):
    for k in range(5): m.add(MO.pluck(MO.NT(7 + 2 * k, f)), w + k * .11, g)
def scream(w, d, f0, f1, g=.06): m.add(m.sweep(f0, f1, d, d * .8), w, g)
# música
MO.optA(m, 0, V.T_SUE - .1, .85); MO.optA(m, V.T_SAL, V.CUT1, .7, mel=False); MO.optA(m, V.CUT1, V.CUT2, .6); MO.optA(m, V.CUT2, V.R1 - .1, .8); MO.optA(m, V.R1, V.T_CHO - .1, .75, mel=False); MO.optA(m, V.T_CAI + .5, CUT, .85)
# motor del avión: zumbido grave con hélices; agua y gaviotas-viento
def motor(a, b, g):
    n = int((b - a) * SR); t = np.arange(n) / SR; x = sum(np.sin(2 * np.pi * f * t + 1.3 * np.sin(2 * np.pi * 3.1 * t)) / k for k, f in ((1, 74), (1.6, 148.6), (2.2, 111), (3, 223))); x *= .72 + .28 * np.sin(2 * np.pi * 23 * t); e = np.minimum(1, np.minimum(t / .25, (b - a - t) / .25)); m.add(x * e * .5, a, g)
motor(0, V.CUT1, .10); motor(V.T_COP - 1.6, CUT, .08); m.amb(m.bed_noise(300, 2600, .5, .3), 0, V.CUT1, .03); m.amb(m.bed_noise(200, 1400, .4, .4), V.CUT1, V.T_BOOM, .015); m.amb(m.bed_noise(60, 700, .3, .4), V.T_BOOM, CUT, .035)
for w in np.arange(.4, 5, .55): m.whoosh(w, .015, .4)
splash(tw(0, "espuma") - .1, .16, 1.1); boing(t0(1), .05, 150)
for k in range(12): m.add(L(m.hit(500, 350, .05, .03), m.noise(.03, 1500, 6000, .0005, .02)), V.T_GIRO + .9 * (k / 12) ** .6, .05)
m.add(m.sweep(120, 620, 1.5, 1.2) * .6, V.T_GIRO, .05); motor(V.T_GIRO + .8, V.T_SUE + 1.5, .035)
m.whoosh(V.T_PEZ - .7, .05, .5); splash(V.T_PEZ - .75, .10, .6); m.add(L(m.hit(330, 120, .12, .07), m.noise(.08, 400, 3500, .001, .05)), V.T_PEZ, .22)       # el pez le cae encima
for k in range(7): m.add(m.noise(.05, 500, 2600, .002, .04), V.T_PEZ + .25 + k * .22, .06)
m.add(L(m.hit(420, 140, .14, .08), m.tone(660, .3, .001, .2, harm=(1, 2.3)) * .3), V.T_SUE - .02, .2); m.add(m.sweep(1500, 420, V.T_TOC - V.T_SUE - .05, 1.4), V.T_SUE + .05, .045)
splash(V.T_TOC, .38, 1.3); m.add(m.noise(1.1, 300, 1800, .1, .8), V.T_TOC + .3, .06); boing(V.T_SAL, .22, 130); splash(V.T_SAL, .26, 1.1)
# lago
m.whoosh(V.T_TIRA - .1, .08, .3)
for k, q in enumerate((V.Q1, V.Q2, V.Q3, V.Q4)): plic(q, .16); splash(q, .09 if k != 2 else .14, .5); boing(q + .02, .05, 300 + 40 * k)
for k in range(9): m.add(m.tone(2300 + 300 * (k % 3), .09, .005, .06), V.CUT1 + .3 + k * .62, .012, .5)
laugh(V.Q3 + .4)
# cubierta
m.ding(V.CUT2 + .5, .03, 1760); m.add(m.noise(.35, 1800, 6000, .08, .2), tw(8, "desayuna") + .1, .05); splash(V.T_SUB + .85, .14, .8); m.amb(m.bed_noise(80, 420, .4, .5), V.T_SUB + .9, t1(9), .07)
for k in range(14): plic(V.T_SUB + 1. + k * .17, .03)
laugh(V.T_ENR + .1, .04, 392)
for k, q in enumerate(V.T_BMB): m.add(m.sweep(1900, 700, .5, .45), q, .03, -.4 + .2 * k); splash(q + .5, .22, .9, -.4 + .2 * k)
for q in (V.R00, V.R0, V.R01, V.R02): splash(q, .07, .9, -.3); boing(q + .02, .04, 170)
laugh(tw(11, "ríe"), .05, 262); laugh(t1(11) - .5, .045, 294); a = tw(11, "antes") - .1; motor(a - .8, V.R1 + 1., .09)
for k, q in enumerate((V.R1, V.R2, V.R3)): splash(q, .26 + .05 * k, 1.1); boing(q + .02, .13 + .02 * k, 140 + 25 * k)
m.whoosh(V.R3 + .2, .05, 1.2); k = tw(12, "capitán")
while k < V.T_TAZ: m.add(L(m.hit(2100, 1900, .02, .012), m.tone(3100, .03, .0005, .02)), k, .045, .2); k += .085                     # la taza tiembla en el plato
m.add(m.sweep(1300, 500, .55, .5), V.T_TAZ, .05); m.add(L(m.noise(.25, 3000, 11000, .0005, .10), m.tone(2700, .35, .0005, .2, harm=(1, 1.5, 2.3)), m.tone(3900, .3, .0005, .15) * .6), V.T_ROMP, .24)
clang(V.T_CHO, .5); thud(V.T_CHO, .35)
for k in range(28): m.add(m.noise(.05, 2500, 9000, .001, .03), V.T_CHO + .15 + k * .065, .05)
splash(V.T_CHO + 1.95, .2, 1.); m.amb(m.bed_noise(60, 380, .4, .5), V.T_CHO + 2.3, V.T_BOOM - .3, .09); m.add(m.sweep(90, 420, 1.3, 1.2), V.T_BOOM - 1.55, .09)
# EFECTO: explosión (silencio de 0,25 s antes, golpe, onda y retumbe largo)
B = V.T_BOOM; m.add(L(m.hit(85, 18, 3.4, 2.4), m.noise(.5, 200, 7000, .001, .35), m.noise(3.2, 40, 500, .01, 2.4) * 1.3), B, .95); m.add(L(m.hit(60, 22, 2.5, 1.8), m.noise(2.2, 60, 900, .05, 1.6)), B + .28, .5); m.add(m.echo(m.noise(1.4, 120, 1600, .02, 1.1)), B + .7, .3); splash(B + .1, .4, 2.4)
scream(B + .6, V.T_CAI - B - .65, 1250, 380, .07); splash(V.T_CAI, .4, 1.1); boing(V.T_CAI + .5, .05, 200)
for k in range(4): m.add(m.noise(.3, 500, 2500, .05, .2), V.T_CAI + .6 + k * .42, .05)
m.add(m.sweep(1700, 800, .5, .45), V.T_TAZ2 - .5, .035); m.add(L(m.tone(1950, .5, .0005, .35, harm=(1, 2.4)), m.hit(600, 300, .05, .03)), V.T_TAZ2, .14); m.whoosh(V.T_COP - .6, .08, .9)
for k in range(5): m.add(m.noise(.05, 500, 2600, .002, .04), tw(15, "peces") + k * .2, .05)
laugh(t1(15) + .3, .06, 392); laugh(t1(15) + .75, .05, 330)
GOLPES = getattr(V, 'GOLPES', [(B, .55)])
# mezcla
rms = lambda x: np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-6] ** 2)); vf = HERE + '/../audio/voz87.mp3'; nar = np.zeros(m.N)
if os.path.exists(vf):
    vw = WK + '/voz.wav'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', vf, '-ac', '1', '-ar', str(SR), vw], check=True); wv = wave.open(vw); va = np.frombuffer(wv.readframes(wv.getnframes()), np.int16).astype(np.float32) / 32768; nar[:min(m.N, len(va))] = va[:m.N]
    kk = int(.2 * SR); env = np.convolve(np.abs(nar), np.ones(kk) / kk, 'same'); env = np.clip(env / (np.percentile(env[env > 1e-4], 90) + 1e-9), 0, 1); vr = np.sqrt(np.mean(nar[env > .3] ** 2)); bl, fl = .22, .6
else: env = np.zeros(m.N); vr = .16; bl, fl = .55, .85
bed = m.bed / rms(m.bed) * vr * bl; gap = np.ones(m.N); i0, i1 = int((B - .30) * SR), int(B * SR); gap[i0:i1] = .08; bed *= ((1 - .35 * env) * gap)[:, None]; fx = np.tanh(m.fx / (np.percentile(np.abs(m.fx), 99.9) + 1e-9) * .8) * fl; fx[i0:i1] *= .25
if vr != .16 and env.any():      # con voz: los efectos se apartan de cada palabra (quedan a ~-5 dB de la voz); el golpe de la explosión sigue fuerte
    kw = int(.06 * SR); fe = np.sqrt(np.convolve((fx ** 2).mean(1), np.ones(kw) / kw, 'same')); act = np.clip(np.convolve((np.abs(nar) > .02).astype(float), np.ones(int(.12 * SR)) / int(.12 * SR), 'same') * 3, 0, 1)
    g = np.minimum(1, (vr * .52 / (fe + 1e-9)) ** .9); tt = np.arange(m.N) / SR; hit = np.zeros(m.N)
    for t0_, d_ in GOLPES: hit = np.maximum(hit, np.clip((tt - t0_ + .04) / .03, 0, 1) * np.clip((t0_ + d_ - tt) / .25, 0, 1))
    g = 1 - (1 - g) * act * (1 - .6 * hit); ks = int(.05 * SR); g = np.convolve(g, np.ones(ks) / ks, 'same'); fx *= g[:, None]
mix = bed + fx; mix[:, 0] += nar * .95; mix[:, 1] += nar * .95; mix = mix[:int(TOTAL * SR)]; fo = int(.4 * SR); ci = int(CUT * SR); mix[ci - fo:ci] *= np.linspace(1, 0, fo)[:, None]; mix[ci:] = 0; mix *= .9 / np.abs(mix).max()
with wave.open(OUTF, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('audio', TOTAL)
