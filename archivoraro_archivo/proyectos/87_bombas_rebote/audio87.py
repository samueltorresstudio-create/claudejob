# audio87.py — sonido del 87 (sin voz hasta que llegue la de ElevenLabs): música A del 82, motores del bimotor, un efecto por acción,
# «tiempo congelado» en el Verás, CLANG en el casco y el BUM bajo el agua (efecto especial). Misma mezcla que audio86.py.
# Uso: python audio87.py salida.wav        (con audio/voz87_recortada.wav la mezcla agacha la música cuando habla)
import os, sys, wave, json
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
sys.path.insert(0, os.path.join(REPO, '.claude', 'skills', 'archivoraro', 'scripts'))
sys.path.insert(0, os.path.join(REPO, 'archivoraro_archivo', 'proyectos', '82_cabezas_carton', 'video'))
sys.path.insert(0, AQUI)
from audio_core import Mix, SR
import musopts as MO
import timeline87 as TL
OUTF = sys.argv[1]; TOTAL = TL.TOTAL; CUT = TOTAL - .05; T = TL.T; L = TL.LINEAS
li = lambda i, k=0.0: L[i][0] + (L[i][1] - L[i][0]) * k
WK = os.path.join(os.path.dirname(os.path.abspath(OUTF)), 'aud87'); os.makedirs(WK, exist_ok=True)
json.dump({'total': TOTAL, 'cut': CUT, 'ev': [], 'beats': []}, open(WK + '/events.json', 'w'))
m = Mix(WK, seed=87); rng = np.random.default_rng(87)
def splash(w, g=.22, big=1.0):
    m.add(m.layer(m.noise(.45 * big, 300, 5000, .002, .35 * big), m.hit(120, 50, .25, .15) * .6), w, g)
    m.add(m.noise(.6 * big, 1500, 7000, .05, .4 * big), w + .08, g * .35)          # lluvia de gotas
def boing(w, g=.1, f0=180):
    n = int(.35 * SR); m.add(m.sweep(f0, f0 * 3.2, .35, .3) * (1 + .4 * np.sin(np.arange(n) / SR * 2 * np.pi * 20))[:len(m.sweep(f0, f0 * 3.2, .35, .3))], w, g)
def laugh(w, g=.045, f=392):
    for k in range(5): m.add(MO.pluck(MO.NT(7 + 2 * k, f)), w + k * .11, g)
def click(w, g=.08): m.add(m.layer(m.tone(3200, .03, .0005, .02), m.noise(.02, 3000, 9000, .0005, .015)), w, g)
def porcelana(w, g=.06): m.add(m.layer(m.tone(3100, .25, .0005, .2, harm=(1, 2.4)) * .6, m.noise(.02, 4000, 9000, .0005, .015)), w, g)
def sorbo(w, g=.05): m.add(m.noise(.35, 600, 3500, .05, .2), w, g)
def silbido_caida(w, dur=.6, g=.06): m.add(m.layer(m.sweep(1600, 600, dur, .1) * .5, m.noise(dur, 900, 3000, .2, .1) * .3), w, g)
def clang(w, g=.32):
    m.add(m.layer(m.tone(1800, .9, .0005, .8, harm=(1, 2.76, 5.4)) * .6, m.noise(.08, 2000, 9000, .0005, .06), m.hit(160, 60, .3, .2) * .6), w, g)
    m.add(m.tone(2093, .9, .002, .8) * .5, w + .25, .05)
# ---------- música (nunca silencio muerto) ----------
MO.optA(m, 0, 25.0, .85)
MO.optA(m, 25.0, 31.0, .6)                             # Verás: el lago (la música sigue, más suave)
MO.optA(m, 31.0, 41.0, .8)
MO.optA(m, 41.0, T['clank'], .95)                      # tensión de los rebotes
MO.optA(m, T['clank'], T['explota'] - .1, .35, mel=False)
MO.optA(m, T['explota'] + 2.5, CUT, .85)               # tras el bum vuelve la música para el final
# ---------- ambiente ----------
VUELO = [(0, 21.4), (60.4, CUT)]                       # dentro / junto al avión: los dos motores
for a, b in VUELO:
    m.amb(m.bed_noise(70, 420, .25, 4.0), a, b, .05); m.amb(m.bed_noise(900, 3500, .2, .3), a, b, .012)   # zumbido de motores + espuma
m.amb(m.bed_noise(150, 1100, .3, .15), 21.4, CUT, .014)  # mar y viento
# ---------- acciones ----------
m.whoosh(.2, .05, .6)                                  # el avión pasa rasante
m.add(m.noise(1.2, 1500, 6000, .2, .6), .5, .03)       # espuma de las hélices
m.whoosh(li(1) + .1, .04, .3); boing(li(1) + .5, .05, 260)   # el copiloto salta y grita
click(li(2) + .3, .06)                                  # señala al agua
m.add(m.sweep(120, 900, 2.2, .4) * .5, li(3) + .1, .06)  # la bomba empieza a girar (zumbido que sube)
for k in range(10): click(li(3) + .3 + k * .22, .02)
boing(li(4) + .4, .07, 200)                             # manos a la cabeza
m.ding(li(5) + .2, .025, 1568)                          # «una piedra plana no se hunde»
click(T['suelta'] - .25, .1); m.add(m.hit(220, 90, .15, .1), T['suelta'], .18)   # palanca y suelta
silbido_caida(T['suelta'] + .05, .9, .05)
splash(T['toque1'], .24); boing(T['toque1'] + .05, .1, 160)   # toca el agua… y sale disparada
m.whoosh(T['toque1'] + .3, .05, .5)
# Verás: corte seco al lago de montaña; el montañero tira la piedra plana y rebota seis veces
m.birds(25.0, 31.0, 6, .03); m.amb(m.bed_noise(400, 2500, .2, .1), 25.0, 31.0, .01)   # pájaros y brisa del lago
m.whoosh(25.6, .03, .3); m.whoosh(26.2, .07, .35)                                       # coge impulso y lanza
for k, d in enumerate((26.75, 27.3, 27.75, 28.12, 28.42, 28.66)):
    m.add(m.layer(m.tone(1300 + k * 160, .08, .001, .06), m.noise(.05, 2000, 7000, .001, .04)), d, .07 - k * .006)   # plic, plic, plic…
m.add(m.layer(m.tone(520, .25, .002, .2), m.noise(.2, 300, 2000, .01, .15)), 28.85, .05)   # plop: se hunde
laugh(28.9, .045, 392)                                                                  # el montañero lo celebra
# capitán desayunando
porcelana(31.2); sorbo(31.95); porcelana(33.1, .05)
# redes y marinero
for k in range(4): m.add(m.noise(.3, 300, 1500, .02, .25), 34.0 + k * 1.1, .03)   # el cable de la red cruje y chapotea
laugh(li(10, .5), .05, 330); laugh(li(10, .5) + .6, .045, 392); laugh(li(10, .5) + 1.3, .04, 294)
# bombas desde arriba
for t in (38.85, 39.45, 40.1): silbido_caida(t - .66, .62, .045); splash(t, .16)
porcelana(39.65, .04); sorbo(39.7, .04)
laugh(li(12) + .15, .05, 392); laugh(li(12) + .7, .045, 440)   # el capitán se ríe
# los tres rebotes y el salto de la red
for k, t in enumerate((T['rebote1'], T['rebote2'], T['rebote3'])): splash(t, .16 + .03 * k); boing(t + .03, .08, 170 + 40 * k)
m.whoosh(48.0, .05, .6)
m.sting(T['rebote3'] + .1, .03)
m.add(m.sweep(500, 1400, .25, .2) * .5, T['taza'], .06); m.whoosh(T['taza'] + .05, .04, .4)   # ¡la taza sale volando!
splash(T['taza'] + 1.05, .05, .5)                       # y cae al mar (plop)
splash(49.9, .1, .7)
clang(T['clank'])                                       # ¡CLANG! contra el casco
m.add(m.noise(1.0, 200, 1200, .1, .8), T['clank'] + .2, .04)   # se hunde pegada al casco
# EFECTO ESPECIAL: el BUM bajo el agua
m.add(m.sweep(80, 300, .6, .5) * .4, T['explota'] - .6, .06)   # silencio que aspira
m.boom(T['explota'], .55, 3.0)
m.add(m.layer(m.hit(60, 22, 2.2, 1.8), m.noise(2.5, 60, 700, .02, 2.2) * .8), T['explota'], .45)
m.add(m.echo(m.noise(1.2, 120, 1500, .05, 1.0)), T['explota'] + .4, .12)
m.add(m.noise(2.0, 2000, 8000, .3, 1.5), T['explota'] + .8, .05)   # lluvia de agua y trozos
# el capitán en el agua
splash(57.25, .14); m.add(m.noise(.8, 200, 900, .05, .6), 57.6, .03)   # chapuzón y burbujas
boing(58.4, .04, 240); boing(59.4, .04, 210)            # busca la taza a un lado y a otro
m.ding(60.0, .03, 2093)                                 # ¡la taza en la gorra!
# final: el copiloto serio y el piloto se ríe
m.ding(li(16, .9), .025, 1568)
laugh(li(16) + .3, .05, 392); laugh(li(16) + .8, .045, 494); laugh(li(16) + 1.3, .04, 330)
# ---------- mezcla ----------
rms = lambda x: np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-6] ** 2))
VOZF = os.path.join(AQUI, 'audio', 'voz87_recortada.wav')
if os.path.exists(VOZF) and not os.environ.get('SINVOZ'):
    import soundfile as sf
    va, vsr = sf.read(VOZF); va = va if va.ndim == 1 else va.mean(1)
    if vsr != SR: va = np.interp(np.arange(int(len(va) * SR / vsr)) / SR, np.arange(len(va)) / vsr, va)
    nar = np.zeros(m.N); nar[:min(m.N, len(va))] = va[:m.N]
    kk = int(.2 * SR); env = np.convolve(np.abs(nar), np.ones(kk) / kk, 'same'); env = np.clip(env / (np.percentile(env[env > 1e-4], 90) + 1e-9), 0, 1)
    vr = np.sqrt(np.mean(nar[env > .3] ** 2))
    bed = m.bed / rms(m.bed) * vr * .25; bed *= (1 - .3 * env)[:, None]; fx = m.fx / (np.abs(m.fx).max() + 1e-9) * .6
    mix = bed + fx; mix[:, 0] += nar * .95; mix[:, 1] += nar * .95; mix = mix[:int(TOTAL * SR)]
else:
    bed = m.bed / rms(m.bed) * .06; fx = m.fx / (np.abs(m.fx).max() + 1e-9) * .6; mix = (bed + fx)[:int(TOTAL * SR)]
fo = int(.4 * SR); ci = int(CUT * SR); mix[ci - fo:ci] *= np.linspace(1, 0, fo)[:, None]; mix[ci:] = 0
mix *= .9 / np.abs(mix).max()
with wave.open(OUTF, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('audio', round(TOTAL, 2), 's')
