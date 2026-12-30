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
t0, t1 = V.t0, V.t1
# ---------- música (v2: tiempos del guion, no planos) ----------
T_CAP = V.CUT1; T_VER = V.CUT2; T_GIRA = V.T_GIRA; T_G0, T_G1 = V.T_G0, V.T_G1
MO.optA(m, 0, T_CAP, .9); MO.optA(m, T_CAP, T_VER - .1, .6, mel=False); MO.optA(m, T_VER, tw(11, "Los"), .8)
MO.optA(m, tw(11, "Los"), T_GIRA - .05, .75, mel=False)                   # tensión (sin melodía) mientras corren
MO.optA(m, t0(15) + .1, CUT, .8)
m.amb(m.bed_noise(150, 1100, .5, .2), 0, CUT, .012)
# ---------- clavado: cada cañón sale de la caja (whoosh), entra (clac) y el martillo lo clava (golpe + nota de arpa) ----------
for i, (tl, th) in enumerate(zip(V.TL, V.TH)):
    m.whoosh(tl - .32, .03, .3); clac(tl, .09)
    m.add(m.layer(m.hit(260, 90, .12, .08), m.noise(.05, 900, 6000, .0005, .04)), th, .16, rng.uniform(-.3, .3))
    harp(th + .01, 196 * 2 ** ((i * 2) % 24 / 12), .035)
for k in range(6): m.add(m.layer(m.hit(500, 300, .06, .04), m.noise(.05, 2000, 7000, .001, .04)), V.T_MAN0 + .1 + k * (V.T_MAN1 - V.T_MAN0 - .2) / 6, .08)   # la manivela se atornilla
m.whoosh(V.T_GOLPE - .25, .05, .25); thud(V.T_GOLPE, .3); clong(V.T_GOLPE + .01, .08)
m.add(m.layer(m.hit(140, 60, .2, .1), m.noise(.1, 300, 2000, .002, .08)), V.T_PALM, .14)                 # palmada en la caja
for w in V.TB: m.add(m.layer(m.hit(900, 600, .03, .02), m.noise(.02, 3000, 9000, .0005, .015)), w + .34, .05, rng.uniform(-.4, .4))   # balas entrando
for w in V.TT: clong(w, .1)                                                                               # cada cañón torcido: ¡clong!
laugh(t0(4) - .2); laugh(t0(4) + .5, .04, 330); laugh(tw(4, "Oye") - .1, .04, 440); laugh(tw(4, "algo"), .05, 330)
# ---------- capitán ----------
m.ding(tw(5, "café"), .02, 1568)
m.add(m.layer(m.tone(2400, .03, .0005, .025), m.noise(.02, 2500, 8000, .0005, .015)), tw(5, "calculado") - .3, .06)
for w in V.tfire_rif(V.CUT1 + .01): shot(w, .14, .3)
for k in range(5): m.add(m.layer(m.hit(600, 400, .05, .03), m.noise(.03, 2000, 7000, .0005, .02)), tw(6, "recargar") + k * .3, .06)   # cerrojos
m.sting(tw(8, "error"), .05)
for k in range(25): harp(tw(9, "pasar") + (tw(9, "dientes", fin=True) - tw(9, "pasar")) * k / 25, 262 * 2 ** ((k % 15) / 12 * 2), .035, -.5 + k / 25)   # el peine
m.add(m.layer(m.hit(500, 250, .2, .1), m.noise(.3, 600, 3000, .05, .2) * .5), tw(10, "giro"), .1)
for k, w in enumerate(V.tfire_rif(V.CUT2 + .01)): shot(w, .2, -.3 + .3 * k)
for k in range(int((T_GIRA - V.T_RUN) / .11)): step(V.T_RUN + k * .11, .03 + .03 * k / 60)            # mil botas, cada vez más cerca
m.add(m.hit(45, 30, 1.6, 1.4) * .8, V.T_TIEMB, .3); m.add(m.noise(1.2, 40, 300, .3, .6), V.T_TIEMB, .12)
k = t0(12)
while k < T_GIRA - .1: m.add(m.hit(60, 40, .12, .1), k, .14); m.add(m.hit(55, 38, .1, .08), k + .17, .1); k += .55   # latido
# ---------- EFECTO ESPECIAL: la manivela gira y la tabla ruge ----------
m.add(m.layer(m.hit(300, 200, .08, .05), m.noise(.05, 1000, 5000, .001, .04)), T_GIRA, .14)
m.add(m.tone(1300, .9, .1, .6, harm=(1, 1.5)) * .4, V.TA0, .05)
for k in range(4): m.add(m.layer(m.hit(800, 500, .04, .03), m.noise(.03, 2000, 6000, .0005, .02)), V.TA0 + (V.TA1 - V.TA0) * (k / 4) ** .3, .06)   # trinquete del cuarto de vuelta
for k, w in enumerate(V.TF):                                                                          # 25 disparos exactos al girar + glissando de arpa
    pan = -.8 + 1.6 * k / 24; shot(w, .22, pan); harp(w, 196 * 2 ** (k / 12 * 1.3), .06, pan)
m.add(m.layer(m.hit(70, 22, 1.4, 1.1), m.noise(1.2, 80, 900, .01, 1.0) * .8), T_G0, .3)
m.add(m.echo(m.noise(.8, 150, 1200, .01, .7)), T_G1, .15)
m.whoosh(T_G0, .06, .4); thud(T_G0 + .7, .2)                                                          # el sargento sale despedido
for e in V.FRONT: thud(e['th'] + .25, .05)                                                            # cada enemigo cae al llegarle su bala
for s in V.SECOND: thud(s['tf'] + .3, .07)                                                            # dominó
for k in range(8): m.add(m.layer(m.sweep(900, 500, .25, .2) * .3, m.noise(.15, 800, 3000, .02, .1) * .3), V.T_CAE + .3 + k * .25, .03)   # kepis
for k in range(3): m.add(m.noise(.25, 200, 1500, .02, .2), tw(15, "humo") + k * .35, .05)              # tos del sargento
laugh(t1(15) + .05, .04, 392)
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
