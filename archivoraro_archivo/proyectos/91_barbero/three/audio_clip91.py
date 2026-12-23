# audio_clip91.py — sonido del CLIP ANIME del 91 (sin voz). python3 audio_clip91.py salida.wav
import os, sys, wave, json
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = '/home/user/claudejob/'
sys.path[:0] = [H, R + '.claude/skills/archivoraro/scripts', R + 'archivoraro_archivo/proyectos/82_cabezas_carton/video']
import anim91 as V
from audio_core import Mix, SR
import musopts as MO
OUT = sys.argv[1]; WK = os.path.join(os.path.dirname(os.path.abspath(OUT)), 'aud91'); os.makedirs(WK, exist_ok=True)
TOT = V.TOT; json.dump({'total': TOT, 'cut': TOT - .03, 'ev': [], 'beats': []}, open(WK + '/events.json', 'w'))
m = Mix(WK, seed=91); rng = np.random.default_rng(91); tt = lambda d: np.arange(int(d * SR)) / SR
A = m.add
def grave(w, f=48, d=1.2, g=.5): x = tt(d); A(np.sin(2 * np.pi * (f * x + 26 * (1 - np.exp(-x * 9)) / 9)) * np.exp(-x * 3.2 / d), w, g)
def tambor(w, g=.35): x = tt(.7); A(np.sin(2 * np.pi * (62 * x + 60 * (1 - np.exp(-x * 22)) / 22)) * np.exp(-x * 6) + .25 * m.noise(.7, 90, 900, .001, .12)[:len(x)], w, g)
def choque(w, g=.25, d=1.5): A(m.noise(d, 2500, 13000, .002, d * .35), w, g)
def disparo(w, g=.6): A(m.layer(m.hit(85, 28, .7, .4), m.noise(.6, 250, 7000, .0008, .22), m.noise(.08, 2000, 14000, .0004, .05)), w, g); A(m.echo(m.noise(.5, 180, 1800, .002, .35)), w + .12, g * .28)
def latido(w, g=.4): A(m.hit(62, 40, .16, .12), w, g); A(m.hit(56, 38, .14, .1), w + .16, g * .7)
def fiu(w, d, f0, f1, g=.1): A(m.layer(m.sweep(f0, f1, d, d * .7) * .5, m.noise(d, 1200, 7000, d * .4, d * .4) * .8), w, g)
def cuerdas(w, d, notas, g=.05, sube=True):   # colchón tipo orquesta (sierra suave)
    x = tt(d); s = sum(sum(np.sin(2 * np.pi * f * k * x * (1 + .0012 * np.sin(2 * np.pi * 5.3 * x + f))) / k for k in range(1, 7)) for f in notas); e = (x / d) ** 1.6 if sube else np.exp(-x * 1.4) * np.clip(x / .02, 0, 1); A(s * e * np.clip((d - x) / .03, 0, 1), w, g)
def tick(w, g=.06): A(m.noise(.03, 3000, 9000, .0005, .02), w, g)
def cristal(w, g=.05, f=2637): A(m.layer(m.tone(f, 1.0, .001, .6, harm=(1, 2.76)), m.tone(f * 1.5, .7, .001, .4)), w, g)
def plof(w, g=.2): A(m.layer(m.hit(210, 70, .16, .09), m.noise(.18, 200, 1600, .004, .09)), w, g)
# música: 150 pulsos por minuto, tambores y cuerdas; se corta en la cámara lenta y vuelve en la sonrisa
b = .4
m.amb(m.bed_noise(120, 900, .4, .2), 0, TOT, .010)
k = 0.0
while k < V.T_SW - .1: tick(k, .05); tick(k + b / 2, .025); k += b
for w in (.9, 1.55, 2.15): latido(w)
cuerdas(1.0, 1.5, (146.8, 155.6, 220), .035)
A(m.noise(.12, 1500, 6000, .02, .09), .25, .04); A(m.noise(.12, 1500, 6000, .02, .09), .75, .04)   # la navaja rasca
cristal(.75, .035); cristal(V.T_GLINT + .1, .05, 3136)
for z, g in ((V.T_SW, .45), (V.Z1, .5), (V.Z2, .6)): tambor(z, g); fiu(z - .12, .16, 500, 1600, .12); choque(z, .05, .3)
fiu(V.T_SW - .2, .24, 300, 1500, .16)
disparo(V.T_F, .8); grave(V.T_F, 42, 1.4, .5); choque(V.T_F, .16)
fiu(V.T_OUT + .1, .5, 900, 420, .10); fiu(3.70, .72, 700, 2900, .30); A(m.noise(.6, 500, 5000, .3, .2), 3.75, .22)
for q in np.arange(3.72, 4.45, b / 2): tambor(q, .32)
A(m.layer(m.noise(.08, 1500, 8000, .001, .05), m.sweep(1900, 700, .1, .06)), 4.02, .14)            # parte la hoja
# cámara lenta: todo se hunde, latidos y la bala zumbando grave
A(m.sweep(420, 46, .7, .6), V.SL0 - .05, .35); grave(V.SL0, 38, 1.9, .30)
x = tt(V.SL1 - V.SL0); zum = np.sin(2 * np.pi * (74 * x + 5 * np.sin(2 * np.pi * 1.1 * x))) * (.6 + .4 * np.sin(2 * np.pi * 13 * x)) * np.sin(np.pi * np.clip(x / x[-1], 0, 1)) ** .8; A(zum, V.SL0, .20)
for w in (4.75, 5.35, 5.95): latido(w, .5)
nz = m.noise(1.0, 700, 5200, .3, .5); A(nz * (.6 + .4 * np.sin(np.arange(len(nz)) / SR * 2 * np.pi * 21)), 5.42, .20)   # la espuma se levanta (rasss)
cristal(5.6, .03, 2093)
fiu(V.SL1, .24, 400, 3400, .34)
# corta el poste: golpe y medio segundo de silencio
A(m.layer(m.hit(900, 300, .12, .06), m.metal(640, .5, .16), m.noise(.1, 1500, 9000, .0005, .05)), V.T_POLE, .5)
A(m.noise(.4, 500, 2600, .15, .2), V.T_POLE + .06, .05); fiu(V.T_BACK, .2, 600, 1800, .14)
plof(7.18, .22); plof(7.30, .12); A(m.layer(m.hit(300, 140, .1, .07), m.noise(.06, 700, 3000, .001, .04)), 7.42, .16); A(m.layer(m.hit(260, 130, .1, .07), m.noise(.06, 700, 3000, .001, .04)), 7.64, .10)
cristal(7.55, .07)
# sonrisa: sube la tensión
cuerdas(8.45, 2.0, (110, 164.8, 220, 261.6, 329.6), .060); m.riser(8.9, V.T_B, .20)
for q in np.arange(8.45, V.T_PULL, b): tambor(q, .22 + .12 * (q - 8.45))
for q in np.arange(V.T_PULL, V.T_B - .06, b / 4): tambor(q, .22 + .3 * (q - V.T_PULL))
nz = m.noise(.55, 250, 1500, .4, .2); A(nz * np.linspace(.3, 1, len(nz)), V.T_PULL - .05, .10); A(m.creak(.5), V.T_PULL, .10)
A(m.tone(196, .5, .002, .35, harm=(1, 2, 3, 5)), V.T_B - .03, .14)
# ¡BUUM!
disparo(V.T_B, 1.0); grave(V.T_B, 34, 2.4, .85); choque(V.T_B, .30, 2.2); A(m.noise(1.5, 90, 1300, .01, .6), V.T_B + .02, .42); A(m.echo(m.noise(.7, 120, 900, .01, .5)), V.T_B + .2, .16)
cuerdas(V.T_B, 1.4, (110, 220, 277.2, 329.6, 440), .075, False)
for j in range(12):
    q = V.T_B + .1 + 2.55 * (j / 12) ** 1.35
    if not V.T_GO < q < V.T_RET - .1: fiu(q, .15, 500, 900, .06)
fiu(V.T_GO, V.T_HIT - V.T_GO, 500, 3800, .32); A(m.noise(.4, 400, 6000, .3, .1), V.T_GO - .02, .22)
A(m.layer(m.metal(420, 1.0, .3), m.hit(150, 50, .4, .25), m.noise(.12, 1500, 9000, .0005, .06)), V.T_HIT, .62); choque(V.T_HIT, .12); tambor(V.T_HIT, .6)
q, per = V.T_HOOK, .20
while q < V.T_RET: A(m.layer(m.noise(.13, 250, 2200, .05, .06), m.hit(120, 70, .08, .05) * .4), q, .20, .5 * np.sin(q * 9)); q += per; per = max(.07, per * .86)
A(m.layer(m.sweep(420, 980, .5, .4) * (1 + .35 * np.sin(tt(.5) * 2 * np.pi * 14))), V.T_HOOK + .05, .05)
for q in np.arange(V.T_HIT + b, V.T_RET, b): tambor(q, .32)
fiu(V.T_RET - .14, .28, 1800, 500, .22)
A(m.layer(m.metal(300, .5, .12), m.hit(240, 90, .15, .1), m.noise(.05, 1500, 7000, .0005, .03)), V.T_CLAC, .5); cuerdas(V.T_CLAC, 1.2, (146.8, 220, 293.7, 370), .045, False)
cristal(13.85, .07); plof(13.45, .10); A(m.sweep(1300, 420, .16, .1), 14.05, .05)
bed = m.bed / (np.sqrt(np.mean(m.bed ** 2)) + 1e-9) * .02; mix = bed + m.fx; mix = np.tanh(mix / (np.percentile(np.abs(mix), 99.7) + 1e-9) * 1.05); n = int(TOT * SR); mix = mix[:n]
f = int(.12 * SR); mix[-f:] *= np.linspace(1, 0, f)[:, None]; mix *= .92 / np.abs(mix).max()
with wave.open(OUT, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
rm = lambda a, b: round(20 * np.log10(np.sqrt(np.mean(mix[int(a * SR):int(b * SR)] ** 2)) + 1e-9), 1)
print('dB:', {k: rm(*v) for k, v in dict(espejo=(0, 2.4), disparo=(3.16, 3.5), lenta=(4.6, 6.3), silencio=(6.75, 7.0), sonrisa=(9, 10.4), bum=(10.45, 11), molino=(11.5, 12.7), final=(13.4, 14.2)).items()})
