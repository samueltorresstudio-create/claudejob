# audio88.py — sonido del VÍDEO COMPLETO del 88: voz recortada + música A del 82 (se agacha cuando habla) + un efecto por acción.
# El estruendo de los 25 tiros suena como un GLISSANDO DE ARPA + disparos (guion: nada de «tuctuctuc» regular). Silencio seco en «Gira».
# Uso (desde three/): python3 audio88.py salida.wav
import os, sys, wave, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, '/home/user/claudejob/.claude/skills/archivoraro/scripts')
sys.path.insert(0, '/home/user/claudejob/archivoraro_archivo/proyectos/82_cabezas_carton/video')
import video88 as V
from audio_core import Mix, SR
import musopts as MO
OUTF = os.path.abspath(sys.argv[1]); TOTAL = V.TOT; CUT = TOTAL - .05
WK = os.path.join(os.path.dirname(OUTF), 'aud88'); os.makedirs(WK, exist_ok=True)
import json; json.dump({'total': TOTAL, 'cut': CUT, 'ev': [], 'beats': []}, open(WK + '/events.json', 'w'))
m = Mix(WK, seed=88); rng = np.random.default_rng(88); tw = V.tw
def thud(w, g=.2): m.add(m.layer(m.hit(110, 40, .35, .14), m.noise(.1, 150, 1500, .001, .06) * .6), w, g)
def clac(w, g=.14): m.add(m.layer(m.hit(420, 160, .1, .06), m.noise(.04, 1500, 7000, .0005, .03), m.tone(880, .25, .001, .2, harm=(1, 2.3)) * .3), w, g, rng.uniform(-.3, .3))
def clong(w, g=.16): m.add(m.layer(m.tone(520, .9, .001, .7, harm=(1, 2.76, 5.4)) * .7, m.hit(300, 120, .1, .06)), w, g, rng.uniform(-.2, .2))
def shot(w, g=.3, pan=0): m.add(m.layer(m.hit(90, 30, .45, .3), m.noise(.4, 300, 6000, .001, .3)), w, g, pan); m.add(m.echo(m.noise(.3, 200, 2000, .002, .25)), w + .12, g * .2, pan)
def step(w, g=.05): m.add(m.layer(m.hit(140, 60, .1, .07), m.noise(.06, 300, 2500, .002, .05) * .7), w, g, rng.uniform(-.4, .4))
def laugh(w, g=.045, f=392):
    for k in range(5): m.add(MO.pluck(MO.NT(7 + 2 * k, f)), w + k * .11, g)
def harp(w, f, g=.05, pan=0): m.add(MO.pluck(f, 1.2, .998), w, g, pan)
SEGT = {n: t for n, t, v in V.SEG}
# ---------- música ----------
T_ENE = SEGT['06a_capitan_cafe']; T_VER = SEGT['08a_peine']; T_GIRA = V.T_GIRA; T_G0, T_G1 = V.T_G0, V.T_G1
MO.optA(m, 0, T_ENE, .9); MO.optA(m, T_ENE, SEGT['08a_peine'] - .1, .6, mel=False); MO.optA(m, T_VER, SEGT['07_disparan'], .8)
MO.optA(m, SEGT['07_disparan'], T_GIRA - .05, .75, mel=False)               # tensión (sin melodía) mientras corren
MO.optA(m, SEGT['13a_silencio_campo'] + .6, CUT, .8)
m.amb(m.bed_noise(150, 1100, .5, .2), 0, CUT, .012)
# ---------- acciones ----------
for k in range(4): m.whoosh(.12 + .32 * k, .05, .35); clac(.5 + .32 * k, .16); harp(.5 + .32 * k, 392 * 2 ** (k * 4 / 12), .04)   # los cañones vuelan y se clavan: suenan como un arpa
for k in range(int((SEGT['01c_gancho_manivela'] - SEGT['01b_gancho_clavados']) / .42)): clac(SEGT['01b_gancho_clavados'] + k * .42, .12)
for k in range(3): m.add(m.layer(m.hit(500, 300, .06, .04), m.noise(.05, 2000, 7000, .001, .04)), SEGT['01c_gancho_manivela'] + .1 + k * .18, .1)   # la manivela se atornilla (tres vueltas)
m.whoosh(tw(1, "golpea") - .12, .05, .25); thud(tw(1, "golpea") + .05, .3); clong(tw(1, "golpea") + .06, .08)
laugh(SEGT['05_mote'] + .2); laugh(tw(4, "Oye") - .1, .04, 440); laugh(tw(4, "algo"), .045, 330)
for k in range(int((SEGT['05_mote'] - SEGT['04b_tuerce_clong']) / .5)): clong(SEGT['04b_tuerce_clong'] + k * .5, .12)   # cada cañón torcido: ¡clong!
m.whoosh(T_ENE + .1, .05, 1.0); m.ding(tw(5, "café"), .02, 1568)          # vuela a la colina
m.add(m.layer(m.tone(2400, .03, .0005, .025), m.noise(.02, 2500, 8000, .0005, .015)), SEGT['06b_capitan_prismaticos'] + .5, .06)
for k in range(5): m.add(m.layer(m.hit(600, 400, .05, .03), m.noise(.03, 2000, 7000, .0005, .02)), SEGT['07_recargan'] + .2 + k * .3, .07)   # cerrojos
m.whoosh(SEGT['09d_espera_colina'] + .1, .05, .9); m.sting(tw(8, "error"), .05)
for k in range(25): harp(tw(9, "pasar") + (tw(9, "dientes", fin=True) - tw(9, "pasar")) * k / 25, 262 * 2 ** ((k % 15) / 12 * 2), .035, -.5 + k / 25)   # el peine: un diente, una nota
m.add(m.layer(m.hit(500, 250, .2, .1), m.noise(.3, 600, 3000, .05, .2) * .5), tw(10, "giro"), .1)
for k, tt in enumerate([tw(11, "fusiles") + .05, tw(11, "disparan") + .1, tw(11, "disparan") + .3]): shot(tt, .2, -.3 + .3 * k)
for k in range(30): step(SEGT['09a_ataque_campo'] + k * .1, .04)                                # mil botas
m.add(m.hit(45, 30, 1.6, 1.4) * .8, tw(11, "tiembla") - .2, .3)                                 # el suelo tiembla
m.add(m.noise(1.2, 40, 300, .3, .6), tw(11, "tiembla") - .2, .12)
k = SEGT['10a_espera']
while k < T_GIRA - .1: m.add(m.hit(60, 40, .12, .1), k, .14); m.add(m.hit(55, 38, .1, .08), k + .17, .1); k += .55   # latido
for k in range(24): step(SEGT['10b_blanco_ojos'] + k * .13, .05)
# ---------- EFECTO ESPECIAL ----------
m.add(m.layer(m.hit(300, 200, .08, .05), m.noise(.05, 1000, 5000, .001, .04)), T_GIRA, .14)        # agarra la manivela (el sonido se corta en seco)
m.add(m.tone(1300, .9, .1, .6, harm=(1, 1.5)) * .4, T_GIRA + .1, .05)                               # los cañones vibran (zumbido)
m.whoosh(V.T_RUGE - .3, .06, .3)
for k in range(25):                                                                                 # ¡GLISSANDO DE ARPA + 25 disparos!
    w = T_G0 + (T_G1 - T_G0) * k / 27 + rng.uniform(-.008, .008); pan = -.8 + 1.6 * k / 24
    shot(w, .22, pan); harp(w, 196 * 2 ** (k / 12 * 1.3), .06, pan)
m.add(m.layer(m.hit(70, 22, 1.4, 1.1), m.noise(1.2, 80, 900, .01, 1.0) * .8), T_G0, .3)            # el estruendo grave debajo
m.add(m.echo(m.noise(.8, 150, 1200, .01, .7)), T_G1, .15)
m.whoosh(T_G1, .06, .4); thud(T_G1 + .3, .2)                                                         # el sargento sale despedido
for k in range(36): thud(V.T_CAE + .05 + 2.2 * (k / 36) ** 1.1, .07)                                 # dominó: cada uno cae
for k in range(8): m.add(m.layer(m.sweep(900, 500, .25, .2) * .3, m.noise(.15, 800, 3000, .02, .1) * .3), V.T_CAE + .3 + k * .25, .03)   # kepis silbando
m.ding(SEGT['13a_silencio_campo'] + .2, .015, 1760)
laugh(V.t1(15) + .05, .04, 392)
# ---------- mezcla con la voz ----------
rms = lambda x: np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-6] ** 2))
vw = os.path.join(WK, 'voz.wav'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(HERE, '../audio/voz88_recortada.mp3'), '-ac', '1', '-ar', str(SR), vw], check=True)
wv = wave.open(vw); va = np.frombuffer(wv.readframes(wv.getnframes()), np.int16).astype(np.float32) / 32768
nar = np.zeros(m.N); nar[:min(m.N, len(va))] = va[:m.N]
kk = int(.2 * SR); env = np.convolve(np.abs(nar), np.ones(kk) / kk, 'same'); env = np.clip(env / (np.percentile(env[env > 1e-4], 90) + 1e-9), 0, 1)
vr = np.sqrt(np.mean(nar[env > .3] ** 2))
bed = m.bed / rms(m.bed) * vr * .22; bed *= (1 - .35 * env)[:, None]; fx = m.fx / (np.abs(m.fx).max() + 1e-9) * .6
mix = bed + fx; mix[:, 0] += nar * .95; mix[:, 1] += nar * .95; mix = mix[:int(TOTAL * SR)]
fo = int(.4 * SR); ci = int(CUT * SR); mix[ci - fo:ci] *= np.linspace(1, 0, fo)[:, None]; mix[ci:] = 0
mix *= .9 / np.abs(mix).max()
with wave.open(OUTF, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('audio', round(TOTAL, 2), 's')
