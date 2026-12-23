# audio91.py — sonido del VÍDEO ENTERO del 91 (sin voz). En las frases 13–16 va el sonido aprobado del clip. python3 audio91.py salida.wav clip.wav
import os, sys, wave, json
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = '/home/user/claudejob/'
sys.path[:0] = [H, R + '.claude/skills/archivoraro/scripts', R + 'archivoraro_archivo/proyectos/82_cabezas_carton/video']
import video91 as V
from video91 import tw, ult, T0
from audio_core import Mix, SR
import musopts as MO
OUT, CLIP = sys.argv[1], sys.argv[2]; WK = os.path.join(os.path.dirname(os.path.abspath(OUT)), 'audV'); os.makedirs(WK, exist_ok=True)
TOT = V.TOT; json.dump({'total': TOT, 'cut': TOT - .03, 'ev': [], 'beats': []}, open(WK + '/events.json', 'w'))
m = Mix(WK, seed=91); rng = np.random.default_rng(91); tt = lambda d: np.arange(int(d * SR)) / SR; A = m.add
def tambor(w, g=.35): x = tt(.7); A(np.sin(2 * np.pi * (62 * x + 60 * (1 - np.exp(-x * 22)) / 22)) * np.exp(-x * 6), w, g)
def disparo(w, g=.5): A(m.layer(m.hit(85, 28, .6, .35), m.noise(.5, 250, 7000, .0008, .2), m.noise(.08, 2000, 14000, .0004, .05)), w, g); A(m.echo(m.noise(.5, 180, 1800, .002, .35)), w + .12, g * .25)
def latido(w, g=.35): A(m.hit(62, 40, .16, .12), w, g); A(m.hit(56, 38, .14, .1), w + .16, g * .7)
def fiu(w, d, f0, f1, g=.1): A(m.layer(m.sweep(f0, f1, d, d * .7) * .5, m.noise(d, 1200, 7000, d * .4, d * .4) * .8), w, g)
def cristal(w, g=.05, f=2637): A(m.layer(m.tone(f, 1.0, .001, .6, harm=(1, 2.76)), m.tone(f * 1.5, .7, .001, .4)), w, g)
def plof(w, g=.2): A(m.layer(m.hit(210, 70, .16, .09), m.noise(.18, 200, 1600, .004, .09)), w, g)
def paso(w, g=.07): A(m.layer(m.hit(140, 60, .1, .07), m.noise(.06, 300, 2500, .002, .05) * .7), w, g)
def pasos(a, b, e=.24, g=.07):
    while a < b: paso(a, g); a += e
def ping(w, g=.3): A(m.layer(m.metal(2300, .6, .2), m.noise(.06, 2000, 9000, .0005, .04)), w, g)
def boing(w, g=.14, f0=220, f1=760, d=.36): x = tt(d); A(m.sweep(f0, f1, d, d * .8) * (1 + .4 * np.sin(2 * np.pi * 21 * x)), w, g)
def clic(w, g=.18): A(m.layer(m.tone(3200, .03, .0005, .02), m.noise(.02, 3000, 9000, .0005, .015)), w, g)
def risa(w, f=392, g=.06):
    for k in range(5): A(MO.pluck(MO.NT(7 + 2 * k, f)), w + k * .11, g)
def ras(w, d=.3, g=.16): x = m.noise(d, 1500, 6500, .03, d * .4); A(x * (.6 + .4 * np.sin(np.arange(len(x)) / SR * 2 * np.pi * 34)), w, g)
# ---- música ----
VU = V.T_VUELO
MO.optA(m, 0, V.T_D1 - .1, .9); MO.optA(m, V.T_D1 + .5, V.T_ESPEJO, .9); MO.optA(m, V.T_ESPEJO, V.T_V4, .5, mel=False); MO.optA(m, V.T_V4, VU, .95)
MO.optA(m, VU, V.T_NUCA, .5, mel=False); MO.optA(m, V.T_COCHE + .1, V.T_VUELTA, .8); MO.optA(m, V.C1 + .1, TOT - .05, .95)
m.amb(m.bed_noise(150, 1000, .5, .2), 0, TOT, .012)
# ---- 1 ----
for x0 in V.T_LAZO: fiu(max(0, x0), .22, 500, 1900, .20)
for q, x0 in enumerate(V.T_TIRON): f = q == len(V.T_TIRON) - 1; A(m.creak(.3), x0 - .06, .26); A(m.layer(m.hit(300, 120, .1, .06), m.noise(.06, 900, 6000, .0005, .04)), x0, .34 if f else .26)
tambor(V.T_NUDO0, .5); A(m.layer(m.hit(190, 60, .25, .14), m.noise(.18, 300, 3200, .001, .1)), V.T_NUDO0, .38)
fiu(.0, .28, 3200, 1100, .20); fiu(V.T_B0 - .12, .16, 3400, 1500, .22); A(m.noise(.3, 2500, 12000, .0005, .15), V.T_B0, .24)
for k in range(6): A(m.tone(rng.uniform(2200, 5200), .5, .0005, .25, harm=(1, 2.4)), V.T_B0 + .02 * k, .045)
fiu(V.T_CAN - .1, .30, 500, 2200, .24); latido(V.T_CAN + .5, .4); cristal(V.T_CAN + .6, .06, 3136); fiu(V.T_CAN2 - .06, .26, 2200, 500, .22)
for x0 in np.arange(V.T_ESP0 + .05, V.T_ESP1, .19): A(m.noise(.16, 700, 4200, .05, .07), x0, .12)
plof(V.T_ESP1 - .1, .16); A(m.layer(m.metal(3100, .4, .12), m.noise(.08, 3000, 12000, .0005, .05)), V.T_NAVA, .30); cristal(V.T_NAVA + .06, .06, 3520)
x0 = V.T_NAVA + .40
while x0 < V.T_LANZA - .2: ras(x0, .34, .17); plof(x0 + .4, .07); x0 += 1.208
disparo(V.T_D1, .42); fiu(V.T_D1 + .03, .16, 3400, 1500, .22)
for k in range(9): A(m.tone(rng.uniform(2200, 5200), .5, .0005, .25, harm=(1, 2.4)), V.T_PIF + .015 * k + rng.uniform(0, .12) * (k > 3), .055)
A(m.noise(.35, 2500, 12000, .0005, .18), V.T_PIF, .30)
# ---- 2 ----
pasos(T0[1] - .4, V.T_LANZA - .4, .2, .11); fiu(V.T_LANZA - .50, .30, 300, 800, .13); fiu(V.T_LANZA - .05, V.T_PLAF - V.T_LANZA, 420, 1100, .18)
A(m.layer(m.hit(190, 60, .25, .14), m.noise(.18, 300, 3200, .001, .1)), V.T_PLAF, .55); tambor(V.T_PLAF, .3)
for k in range(3): A(m.noise(.5, 1800, 7000, .06, .3), V.T_GRITA + .25 + k * .75, .09)      # el vapor de las orejas
disparo(V.T_CAZ - .11, .30); ping(V.T_CAZ, .34); disparo(V.T_TU + .19, .28); plof(V.T_TU + .30, .24)
# ---- 3 ----
fiu(V.T_DEDO + .3, .4, 900, 320, .12); plof(V.T_DEDO + .85, .10); cristal(V.T_BOCA + .35, .04, 3136); disparo(V.T_DESV - .12, .28); ping(V.T_DESV, .55); fiu(V.T_DESV + .02, .45, 3800, 900, .20); tambor(V.T_DESV, .35)
# ---- 4 ----
A(m.layer(m.noise(.5, 900, 4200, .1, .2), m.sweep(700, 1500, .5, .3) * .3), V.T_SILLA - .3, .22); boing(V.T_SILLA, .14); plof(V.T_CAE, .4); tambor(V.T_CAE, .45); A(m.metal(300, .5, .12), V.T_CAE + .02, .16)
for a in np.arange(V.T_CAE + .9, V.T_ESPEJO - .2, .55): latido(a, .3)
A(m.noise(.5, 700, 3600, .08, .2), V.T_ESPEJO - .3, .16); fiu(V.T_HOMBRO - .14, .28, 500, 1900, .20)
for a in V.T_MM[1:]: clic(a, .30); A(m.metal(1500, .15, .05), a, .08)
cristal(V.T_MM[3] + .15, .08); tambor(V.T_MM[3] + .15, .3); fiu(V.T_V4 - .14, .28, 1900, 500, .20)
# ---- 5 ----
A(m.layer(m.hit(420, 150, .14, .07), m.metal(1500, .2, .06)), tw(4, "gatillo") + .05, .34); fiu(V.T_GATI - .12, .24, 600, 2400, .20)
for a in np.arange(V.T_GATI + .05, V.T_NUDO2 - .25, .19): A(m.noise(.12, 500, 2600, .04, .06), a, .12); A(m.creak(.1), a + .03, .04)
A(m.layer(m.hit(420, 150, .16, .08), m.tone(147, .5, .001, .25, harm=(1, 2, 3, 5)), m.noise(.07, 900, 7000, .0005, .04)), V.T_NUDO2, .38)
for a in V.RAS: ras(a, .32, .20); cristal(a + .28, .03, 3520); plof(a + .62, .08)
# ---- 6 ----
for a, f in ((V.T_BU, 330), (V.T_BU + .08, 440)): boing(a - .05, .09, f * .7, f * 2, .25); risa(a + .4, f); risa(a + 1.15, f * 1.12)
disparo(V.T_BORLA - .13, .34); plof(V.T_BORLA, .34); fiu(V.T_BORLA + .02, .5, 700, 1700, .12); fiu(V.T_BALA3 + .02, .24, 3400, 1300, .24)
boing(V.T_OYE - .1, .16, 180, 900, .45)
for a in np.arange(V.T_OYE + .3, V.T_CORTA - .4, .35): A(m.noise(.2, 2000, 7000, .04, .1), a, .06)
fiu(V.T_CORTA - .14, .16, 900, 4200, .26); A(m.layer(m.metal(3100, .35, .1), m.noise(.08, 3000, 12000, .0005, .05)), V.T_CORTA, .34)
# ---- 7 ----
fiu(VU - .1, V.T_MOL - VU, 300, 1700, .30); A(m.noise(1.1, 300, 2400, .3, .4), VU, .14)
for a in (V.T_MOL + .06, V.T_G[1] - .12, V.T_G[2] - .12): plof(a, .24); fiu(a - .2, .16, 1500, 700, .12)
for a in V.T_G[:2]: boing(a + .02, .08, 300, 620, .2)
for a in np.arange(V.T_G[2] + .7, V.T_NUCA, .5): latido(a, .32)
A(m.riser(V.T_NUCA - 1.0, V.T_NUCA, .10) if False else m.noise(.02, 200, 400, .001, .01), V.T_NUCA, .0) if False else None
# ---- 8 y 9 ----
clic(V.T_NUCA, .35); tambor(V.T_NUCA, .4); a, e = V.T_NUCA + .35, .72
while a < V.T_ERR - .25: latido(a, .42); a += e; e = max(.42, e * .92)
fiu(V.T_NUCA + 1.3, .5, 400, 2200, .24); cristal(V.T_ERR, .10, 2093); tambor(V.T_ERR + .02, .55); x = tt(.9); A(np.sin(2 * np.pi * 46 * x) * np.exp(-x * 2.4), V.T_ERR, .3)
# ---- coche ----
fiu(V.T_COCHE - .1, .3, 600, 2200, .2); d = V.T_VUELTA - V.T_COCHE; x = tt(d); mo = (np.sin(2 * np.pi * 58 * x) + .6 * np.sin(2 * np.pi * 87 * x) + .4 * np.sin(2 * np.pi * 29 * x)) * (.7 + .3 * np.sin(2 * np.pi * 14.5 * x)); A(mo * np.clip(x / .2, 0, 1), V.T_COCHE, .07)
A(m.noise(d, 200, 1400, .3, .2), V.T_COCHE, .05)
def bocina(w, d, g): x = tt(d); A(sum(np.sin(2 * np.pi * f * k * x) / k for f in (233, 294, 349) for k in (1, 2, 3)) * np.clip(x / .02, 0, 1) * np.clip((d - x) / .05, 0, 1), w, g)
bocina(V.T_ZR + .15, .22, .035); bocina(V.T_ZR + .50, .9, .06); x = tt(1.7); A(m.noise(1.7, 60, 700, 1.4, .1)[:len(x)] * (x / 1.7) ** 2, V.T_VUELTA - 1.7, .30)
fiu(V.T_VUELTA - .15, .35, 2600, 500, .28); cristal(V.T_VUELTA + .1, .08); 
for a in np.arange(V.T_VUELTA + .5, V.C0 - .2, .8): clic(a, .08); clic(a + .4, .05)
cristal(tw(11, "Mira", 1) + .02, .06, 3136); tambor(tw(11, "Mira", 1), .3); A(m.creak(.3), tw(11, "Mira", 1) - .05, .10)
# ---- 17 ----
TE = tw(16, "quita") - .10; TS = TE + .55; TA = tw(16, "«A"); TP = tw(16, "patillas.»")
pasos(V.C1 + .05, TE, .26, .12); boing(TE + .28, .18, 200, 820, .5); plof(TE + .28, .45); tambor(TE + .28, .4); plof(TS, .42); A(m.metal(300, .5, .12), TS, .16); plof(TE + .86, .22)
A(m.noise(.25, 500, 3500, .03, .12), TS + .15, .12); risa(TS + .5, 392, .05); risa(TP + .15, 330, .06); risa(TP + .45, 494, .05)
for a in (TA + .1, TA + .5, TA + .9): cristal(a, .025, 3520); ras(a, .12, .06)
cristal(TP + .1, .06, 2637)
fiu(TP + .28, .14, 900, 4200, .24); A(m.layer(m.metal(3100, .4, .12), m.noise(.08, 3000, 12000, .0005, .05)), TP + .42, .36); tambor(TP + .42, .35)
# ---- mezcla ----
rms = lambda x: np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-6] ** 2)); n = int(TOT * SR)
mix = m.bed / rms(m.bed) * .055 + m.fx / (np.percentile(np.abs(m.fx), 99.9) + 1e-9) * .55; mix = np.tanh(mix[:n] * 1.25)
with wave.open(CLIP) as w: c = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2) / 32767; assert w.getframerate() == SR
a = int(V.C0 * SR); b = min(n, a + len(c)); c = c[:b - a] * .92; f = int(.12 * SR); g = np.zeros(n); g[a:b] = 1; g[a:a + f] = np.linspace(0, 1, f); g[b - f:b] = np.linspace(1, 0, f)
z = np.zeros((n, 2)); z[a:b] = c; mix = mix * (1 - .5 * g)[:, None] + z * np.maximum(g, (g > 0) * .0 + g)[:, None]
q = int(.35 * SR); mix[-q:] *= np.linspace(1, 0, q)[:, None]; mix *= .92 / np.abs(mix).max()
with wave.open(OUT, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
L = [20 * np.log10(np.sqrt(np.mean(mix[int(k * SR):int((k + 1) * SR)] ** 2)) + 1e-9) for k in range(int(TOT))]; print('dB por segundo:', ' '.join(f'{v:.0f}' for v in L))
