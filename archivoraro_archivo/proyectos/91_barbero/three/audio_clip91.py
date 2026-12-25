# audio_clip91.py — sonido del CLIP ANIME del 91 (sin voz). python3 audio_clip91.py salida.wav
import os, sys, wave, json
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = '/home/user/claudejob/'
sys.path[:0] = [H, R + '.claude/skills/archivoraro/scripts', R + 'archivoraro_archivo/proyectos/82_cabezas_carton/video']
import anim91 as V, video91 as VV      # con la voz, cada sonido se coloca donde cae ahora su momento (VV.unwarp)
from audio_core import Mix, SR
import musopts as MO
OUT = sys.argv[1]; WK = os.path.join(os.path.dirname(os.path.abspath(OUT)), 'aud91'); os.makedirs(WK, exist_ok=True)
U = VV.unwarp; TOT = round(U(V.TOT), 3); json.dump({'total': TOT, 'cut': TOT - .03, 'ev': [], 'beats': []}, open(WK + '/events.json', 'w'))
m = Mix(WK, seed=91); rng = np.random.default_rng(91); tt = lambda d: np.arange(int(d * SR)) / SR
A = lambda x, w, g=1.0, pan=0.0: m.add(x, U(w), g, pan)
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
x = tt(U(V.SL1) - U(V.SL0)); zum = np.sin(2 * np.pi * (74 * x + 5 * np.sin(2 * np.pi * 1.1 * x))) * (.6 + .4 * np.sin(2 * np.pi * 13 * x)) * np.sin(np.pi * np.clip(x / x[-1], 0, 1)) ** .8; A(zum, V.SL0, .20)
for w in (4.8, 5.3, 5.8): latido(w, .5)
nz = m.noise(1.0, 700, 5200, .3, .5); A(nz * (.6 + .4 * np.sin(np.arange(len(nz)) / SR * 2 * np.pi * 21)), 5.72, .20)   # la espuma se levanta (rasss)
cristal(5.6, .03, 2093)
fiu(V.SL1, .24, 400, 3400, .34)
# la bala nos pasa por encima: silbido y silencio
A(m.noise(.35, 700, 6000, .02, .14), V.T_POLE - .03, .30); plof(6.86, .20); plof(6.98, .11)
cristal(7.18, .07)
# sonrisa: sube la tensión
cuerdas(8.05, U(10.4) - U(8.05), (110, 164.8, 220, 261.6, 329.6), .060); m.riser(U(9.0), U(V.T_B), .20)
for q in np.arange(V.T_ENR, V.T_PULL - .12, .15): A(m.noise(.12, 500, 2600, .04, .06), q, .11); A(m.creak(.12), q + .03, .04)      # la cuerda se enrolla en el puño
A(m.layer(m.hit(420, 150, .16, .08), m.tone(147, .7, .001, .3, harm=(1, 2, 3, 5, 7)), m.noise(.07, 900, 7000, .0005, .04)), V.T_PULL, .52)      # ¡TAC! se tensa
fiu(V.T_GAT - .04, .22, 700, 3000, .26)
A(m.layer(m.hit(1500, 700, .05, .03), m.metal(1900, .25, .07), m.noise(.03, 3000, 12000, .0003, .015)), V.T_CLIC, .55)      # clic del gatillo
for q in np.arange(8.05, V.T_PULL, b): tambor(q, .20 + .12 * (q - 8.05))
for q in np.arange(V.T_PULL + .2, V.T_GAT, b / 4): tambor(q, .22 + .3 * (q - V.T_PULL))
nz = m.noise(.75, 250, 1500, .4, .2); A(nz * np.linspace(.3, 1, len(nz)), V.T_PULL + .1, .12); A(m.creak(.7), V.T_PULL + .12, .20)
A(m.tone(196, .5, .002, .35, harm=(1, 2, 3, 5)), V.T_B - .03, .14)
# ¡BUUM!
disparo(V.T_B, 1.0); grave(V.T_B, 34, 2.4, .85); choque(V.T_B, .30, 2.2); A(m.noise(1.5, 90, 1300, .01, .6), V.T_B + .02, .42); A(m.echo(m.noise(.7, 120, 900, .01, .5)), V.T_B + .2, .16)
cuerdas(V.T_B, 1.4, (110, 220, 277.2, 329.6, 440), .075, False)
for q, d, g in ((V.T_B + .1, .5, .22), (V.T_RET - .1, .5, .24)): A(m.layer(m.noise(d, 900, 4200, .03, d * .5), m.sweep(1500, 820, d, d * .6) * .35), q, g)      # el sillón patina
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
print('dB:', {k: rm(U(v[0]), U(v[1])) for k, v in dict(espejo=(0, 2.4), disparo=(3.16, 3.5), lenta=(4.6, 6.3), silencio=(6.75, 7.0), sonrisa=(9, 10.4), bum=(10.45, 11), molino=(11.5, 12.7), final=(13.4, 14.2)).items()})
