# audio86c.py — sonido del CLIP de prueba del 86 (sin voz): música A del 82 (travesura), viento, un efecto por acción.
# Uso (desde three/): python3 audio86c.py salida.wav
import os, sys, wave, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, '/home/user/claudejob/.claude/skills/archivoraro/scripts')
sys.path.insert(0, '/home/user/claudejob/archivoraro_archivo/proyectos/82_cabezas_carton/video')
import clip86 as V
from audio_core import Mix, SR
import musopts as MO
OUTF = sys.argv[1]; TOTAL = V.TOT; CUT = TOTAL - .05
import json
WK = os.path.join(os.path.dirname(os.path.abspath(OUTF)), 'aud86c'); os.makedirs(WK, exist_ok=True)
json.dump({'total': TOTAL, 'cut': CUT, 'ev': [], 'beats': []}, open(WK + '/events.json', 'w'))
m = Mix(WK, seed=86); rng = np.random.default_rng(86)
def thud(w, g=.2): m.add(m.layer(m.hit(110, 40, .35, .14), m.noise(.1, 150, 1500, .001, .06) * .6), w, g)
def step(w, g=.05): m.add(m.layer(m.hit(140, 60, .1, .07), m.noise(.06, 300, 2500, .002, .05) * .7), w, g, rng.uniform(-.2, .2))
def rope(w, g=.06): m.add(m.noise(.18, 1200, 5000, .01, .15), w, g)          # cuerda que se tensa
def ping(w, g=.18):                                                            # bala que rebota en el saco
    m.add(m.layer(m.tone(2600, .35, .0005, .3) * .5, m.tone(3900, .25, .0005, .2) * .3, m.noise(.05, 2000, 9000, .0005, .04)), w, g)
    m.add(m.noise(.25, 200, 1800, .002, .2), w + .01, g * .6)                 # arena
def shot(w, g=.35): m.add(m.layer(m.hit(90, 30, .5, .35), m.noise(.5, 300, 6000, .001, .4)), w, g); m.add(m.echo(m.noise(.4, 200, 2000, .002, .3)), w + .15, g * .25)
def kick(w, g=.3): m.add(m.layer(m.noise(.05, 800, 7000, .0005, .04), m.hit(200, 70, .15, .1)), w, g, .1)
# música y ambiente
MO.optA(m, 0, V.T_ASOMA - .6, .9); MO.optA(m, V.T_ASOMA - .6, V.T_PING, .6, mel=False); MO.optA(m, V.T_PING + .2, CUT, .9)
m.amb(m.bed_noise(150, 1100, .5, .2), 0, CUT, .012)
# efectos
for k in range(V.NV): m.whoosh(V.T_ATA0 + k * V.VUELTA + .05, .022, .18); rope(V.T_ATA0 + k * V.VUELTA + .12, .03)   # cada vuelta de cuerda
for tt in V.T_TIRON: rope(tt - .08, .09); thud(tt + .01, .14); m.add(m.layer(m.hit(320, 120, .08, .05), m.noise(.04, 1500, 6000, .0005, .03)), tt, .12)   # ¡tirón! el nudo se aprieta
m.whoosh(V.T_BAJA + .05, .03, .3)
for k in range(5): step(V.T_BAJA + .15 + k * .16)
thud(V.T_SIENTA, .12)
m.whoosh(3.75, .05, .4)                                   # la cámara se va a la línea del fusil
m.sting(4.5, .04)
shot(V.T_DISP, .3)
m.whoosh(5.8, .05, .45)                                   # barrido de vuelta
ping(V.T_PING, .2)
k = V.T_SG0
while k < V.T_SG1: step(k, .07); k += .25
m.whoosh(V.T_GOLPE - .12, .04, .2); kick(V.T_GOLPE, .32); thud(V.T_GOLPE + .02, .1)
# mezcla
rms = lambda x: np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-6] ** 2))
bed = m.bed / rms(m.bed) * .06; fx = m.fx / (np.abs(m.fx).max() + 1e-9) * .6
mix = (bed + fx)[:int(TOTAL * SR)]; fo = int(.25 * SR); ci = int(CUT * SR); mix[ci - fo:ci] *= np.linspace(1, 0, fo)[:, None]; mix[ci:] = 0
mix *= .9 / np.abs(mix).max()
with wave.open(OUTF, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('audio', round(TOTAL, 2), 's')
