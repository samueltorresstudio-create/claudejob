# Sonido del 84 «El heladero»: música A del 82 («travesura de espías», la elegida), viento de nieve, un efecto por acción y la voz recortada.
# Uso: python3 audio84.py → audio84.wav. Tiempos: segs84.json (tramos del vídeo, de clip84v_def.js) + words84_recortada.json (voz).
import os, sys, json, re, unicodedata, wave
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, '/home/user/claudejob/.claude/skills/archivoraro/scripts')
sys.path.insert(0, '/home/user/claudejob/archivoraro_archivo/proyectos/82_cabezas_carton/video')
from audio_core import Mix, SR
VOZ = json.load(open(HERE + '/words84_recortada.json')); SG = json.load(open(HERE + '/segs84.json'))
TOTAL = SG['T']; CUT = TOTAL - .05
json.dump({'total': TOTAL, 'cut': CUT, 'ev': [], 'beats': []}, open(HERE + '/events.json', 'w'))
m = Mix(HERE, seed=84); rng = np.random.default_rng(84)
t = lambda n: np.arange(int(n * SR)) / SR
norm = lambda w: re.sub(r'[^a-zñ]', '', unicodedata.normalize('NFD', w.lower()).encode('ascii', 'ignore').decode())
S0 = {s[0][0]: s[1] for s in SG['SEG']}; ST = {s[0][0]: s[2] for s in SG['SEG']}
def tw(line, s, n=0):
    c = 0
    for w in VOZ:
        if w[3] == line and norm(w[2]) == norm(s):
            if c == n: return w[0]
            c += 1
    raise ValueError(s)
sys.dont_write_bytecode = True
import musopts as MO

# ---------- efectos ----------
def crack(w, g=.35, pan=0): m.add(m.layer(m.noise(.02, 2000, 12000, .0005, .015), m.hit(900, 120, .12, .08) * .7, m.noise(.25, 200, 2500, .002, .2) * .35), w, g, pan)
def boom(w, g=.3): m.add(m.layer(m.hit(70, 30, 1.2, .8), m.noise(1.0, 40, 400, .005, .8) * .6), w, g)
def thud(w, g=.2): m.add(m.layer(m.hit(110, 40, .35, .14), m.noise(.1, 150, 1500, .001, .06) * .6), w, g)
def clank(w, g=.12): m.add(m.layer(m.hit(700, 300, .1, .06), m.noise(.05, 1500, 6000, .001, .04)), w, g)
def click(w, g=.12): m.add(m.layer(m.tone(3200, .03, .0005, .02), m.noise(.02, 3000, 9000, .0005, .015)), w, g)
def crunch(w, g=.12):          # mordisco de nieve: varios crujidos cortos
    for k in range(5): m.add(m.noise(.05, 1200, 7000, .001, .035), w + k * .045 + rng.uniform(0, .015), g * rng.uniform(.5, 1), .05)
def scoop(w, g=.06): m.add(m.noise(.35, 800, 5000, .03, .25), w, g, -.1)       # coge un puñado
def gulp(w, g=.1): m.add(m.sweep(320, 140, .14, .08), w, g)
def slap(w, g=.4): m.add(m.layer(m.noise(.04, 900, 9000, .0005, .03), m.hit(380, 160, .08, .05) * .8), w, g, .1)
def sparkle(w, g=.05):
    for k, f in enumerate((2637, 3136, 3951, 5274)): m.ding(w + k * .05, g * (1 - k * .15), f)
def boing(w, g=.12):
    x = t(.7); s = np.sin(2 * np.pi * (150 + 90 * np.sin(x * 38) * np.exp(-x * 5)) * x) * np.exp(-x * 4.5); m.add(s, w, g)
def whistle_fall(w, d, g=.06): m.add(m.sweep(2400, 700, d, .05), w, g)
def breath(w, g=.05, d=.9): m.add(m.noise(d, 300, 2200, d * .4, d * .5), w, g, -.15)
def sniff(w, g=.06):
    for k in range(3): m.add(m.noise(.12, 1500, 6000, .02, .07), w + k * .17, g)
def laugh(w, g=.05):
    for k in range(5): m.add(MO.pluck(MO.NT(7 + 2 * k, 392)), w + k * .11, g)

def flap(w, n=6, g=.04):           # aleteo del pájaro
    for k in range(n): m.add(m.noise(.06, 400, 3000, .005, .05), w + k * .07, g * (1 - k / (n + 2)), .2)
def peck(w, g=.05): m.add(m.layer(m.hit(1400, 900, .04, .03), m.noise(.02, 2500, 8000, .0005, .015)), w, g, .1)
def tick(t0, t1, every=.12, g=.035):
    k, i = t0, 0
    while k < t1: m.add(m.tone(2600 if i % 2 else 2000, .02, .0005, .015), k, g, .15); k += every; i += 1
def snore(t0, t1, g=.04):
    k = t0
    while k < t1 - .5: m.add(m.layer(m.noise(.7, 80, 600, .3, .35), m.sweep(90, 70, .7, .35) * .5), k, g, -.2); m.add(m.sweep(900, 1500, .3, .2), k + .85, g * .4, -.2); k += 1.4
def hop(w, g=.05): m.add(m.layer(m.hit(160, 70, .1, .07), m.noise(.06, 300, 2500, .002, .05) * .6), w, g, .1)
def buzz(w, g=.05): m.add(m.tone(140, .4, .01, .1, harm=(1, .6, .4, .3, .2)), w, g)
def poof(w, g=.12): m.add(m.layer(m.noise(.5, 200, 3000, .005, .4), m.hit(120, 50, .3, .2) * .5), w, g)
def blow(w, d, g=.06): m.add(m.noise(d, 800, 6000, .08, d * .4), w, g, .1)
def squeak(w, d, g=.025): m.add(m.sweep(1800, 2600, d, .05), w, g)

# ---------- música (A del 82) y ambiente ----------
F0, G0, H0 = S0['F'], S0['G'], S0['H']
MO.optA(m, 0, F0, 1.0)
MO.optA(m, F0, H0, .7, mel=False)           # el enemigo: sin melodía, más tensa
MO.optA(m, H0, S0['K'] + 2.9, 1.0)
MO.optA(m, S0['K'] + 2.9, CUT, .8, mel=False)
m.amb(m.bed_noise(150, 1400, .5, .25), 0, CUT, .016)        # viento de nieve en todo el vídeo
m.amb(m.bed_noise(2500, 7000, .3, .4), F0, H0, .006)         # silbido fino del viento en la colina del enemigo

# A · gancho (clip84c a la frase: bocados en .7 y 2.2 del clip de 6 s)
kA = ST['A'] / 6.0
scoop(.3 * kA, .05); crunch(.7 * kA, .14); scoop(1.85 * kA, .05); crunch(2.2 * kA, .14); gulp(3.0 * kA, .07)
# B · la colleja y el grito
slap(S0['B'] + tw(1, 'colleja') - S0['B'] + .05, .45); whoosh = m.whoosh
whoosh(S0['B'] + tw(1, 'colleja') - S0['B'] - .2, .05, .25)
# C · come otro puñado (clip84b: bocado en 1.35 de 5 s)
kC = ST['C'] / 5.0
scoop(S0['C'] + .7 * kC, .05); crunch(S0['C'] + 1.35 * kC, .14); gulp(tw(2, 'traga') + .1, .08)
# D · bola de nieve al casco, pájaro que picotea, reloj, el compañero se duerme
D0 = S0['D']; HOR = tw(3, 'horas'); MIR = tw(3, 'mirando')
m.amb(m.bed_noise(300, 2500, .6, .3), D0, S0['E'], .01)
whoosh(D0 + .55, .05, .35); m.add(m.noise(.12, 600, 6000, .001, .09), D0 + 1.0, .12); thud(D0 + 1.0, .08)
TL0 = HOR - .45; TL1 = MIR - .12                                  # (v3) cámara rápida: día → noche → día
m.add(m.sweep(300, 1400, TL1 - TL0, .3), TL0, .05); tick(TL0, TL1, .06, .03); whoosh(TL0, .05, .4); whoosh(TL1 - .1, .06, .35)
for k in range(int((TL1 - TL0) / .11)): m.add(m.noise(.05, 900, 4000, .005, .03), TL0 + k * .11, .025, .2 * ((k % 2) * 2 - 1))   # el compañero a toda velocidad
# E · el apodo: cartel, risas, cucurucho, el pájaro se va
HEL = tw(4, 'heladero'); OYE = tw(5, 'oye'); SAB = tw(5, 'sabor')
thud(HEL - .2, .1); clank(HEL + .3, .05); sparkle(HEL + .4, .03)
laugh(HEL + .1, .05); laugh(tw(5, 'heladero') + .15, .05); laugh(SAB + .3, .045)
m.ding(OYE + .1, .04, 1568)
# F · CORTE 1 al enemigo: el conejo salta hasta él, olfatea y se le sube a la espalda; la mira se cierra
m.sting(F0 + .05, .08); m.heartbeat(F0 + 1.5, G0 + 2.5, 70, .05)
BLA = tw(6, 'blanco'); NAD = tw(6, 'nadie'); VE = tw(6, 'lo') - .16
whoosh(F0 + .05, .07, 1.6); whoosh(F0 + 2.0, .04, .8)              # vuelo rasante largo por la tierra de nadie
m.add(m.noise(.6, 500, 5000, .05, .4), BLA - .2, .05)                # le cae nieve encima
m.ding(NAD + .15, .03, 2093)                                         # guiño
whoosh(VE, .05, .6); clank(F0 + 7.75, .08)
# G · por la mira: asoma el casco de cebo; fuera, vaho y ¡ERROR!
ASO = tw(7, 'asome'); RES = tw(7, 'respirar'); ERR = tw(8, 'error')
m.add(m.noise(.25, 400, 3000, .02, .15), ASO - .65, .04); click(ASO - .2, .06)
whoosh(RES - .25, .05, .4)
for k in range(3): breath(RES + k * 1.0, .06)
squeak(ERR - 1.2, .6); thud(ERR - .12, .2); slap(ERR - .1, .2); m.sting(ERR, .07)
# H · «Verás»: el vaho sube y la cámara vuela al bosque
RS = tw(9, 'respiras'); HU = tw(9, 'humo'); CHM = tw(9, 'chimenea')
for w_, g_ in ((RS, .05), (HU, .06), (CHM, .08)): m.add(m.noise(.35, 300, 2000, .15, .15), w_ - .45, .03); breath(w_, g_, 1.0)
m.sting(S0['I'] + .02, .05)                                          # CORTE a la cabaña (otro escenario)
# I · el cazador olfatea y el humo de la chimenea crepita
sniff(S0['I'] + .45 * ST['I'] / 7.0, .06)
k = S0['I'] + 2.5
while k < S0['J'] - .3: m.add(m.noise(.02, 1000, 6000, .001, .01), k, .02 + .015 * rng.random()); k += .2 + .3 * rng.random()
# J · bocado; ✗ al compañero; el heladero sopla copos ✓; el compañero aguanta… y le explota la nube
J0 = S0['J']; ALI = tw(11, 'aliento'); SAL = tw(11, 'sale'); NO = tw(11, 'no')
m.whoosh(J0 - .15, .04, .5); crunch(J0 + .95, .13); gulp(J0 + 1.4, .06)
breath(ALI - .1, .07, .7); buzz(ALI + .3, .05)
blow(SAL - .05, NO + .35 - SAL, .06); sparkle(SAL + .1, .05)
m.add(m.sweep(300, 600, .6, .2), NO, .03); poof(NO + .8, .12); laugh(NO + .9, .04)
# K · espera… espera… y la MEGA FLECHA cae del cielo (drop .55 s), rebota y se encienden las bombillas
DROP = tw(12, 'sube'); K0 = S0['K']
tick(K0 + .6, tw(12, 'espera', 1) + .6); snore(K0 + .6, K0 + 2.9)
m.ding(tw(12, 'espera', 0), .03, 1175); m.ding(tw(12, 'espera', 1), .03, 1047)
whistle_fall(DROP, .55, .07); thud(DROP + .55, .3); boing(DROP + .58, .13); sparkle(DROP + .95, .05)
# L · CORTE 2: le quita el fusil, se mete nieve y DISPARA (+ la bala hasta la roca)
L0 = S0['L']; FIRE = tw(13, 'dispara') + .12
m.sting(L0 + .02, .05); whoosh(L0 + .5, .07, .3); clank(L0 + .85, .08)
scoop(tw(13, 'mete') - .1, .05); crunch(tw(13, 'boca') - .1, .13); clank(FIRE - .55, .06); click(FIRE - .35, .07)
crack(FIRE, .6); boom(FIRE, .15); m.add(m.echo(m.noise(.5, 200, 2000, .002, .45)), FIRE + .05, .14)
whoosh(FIRE + .1, .09, .9)
HITA = FIRE + 1.3; slap(HITA, .35); thud(HITA, .2); boing(HITA + .1, .12)   # (v3) ¡PLAF! el enemigo recibe el balazo
for k in range(6): m.ding(HITA + .5 + k * .16, .025, (2637, 3136, 3520)[k % 3])   # estrellitas de mareo

# ---------- mezcla con la voz ----------
a, sr = sf.read(HERE + '/voz84_recortada.wav'); a = a if a.ndim == 1 else a.mean(1)
if sr != SR: a = np.interp(np.arange(int(len(a) * SR / sr)) / SR, np.arange(len(a)) / sr, a)
nar = np.zeros(m.N); nar[:min(m.N, len(a))] = a[:m.N]
kk = int(.2 * SR); env = np.convolve(np.abs(nar), np.ones(kk) / kk, 'same'); env = np.clip(env / (np.percentile(env[env > 1e-4], 90) + 1e-9), 0, 1)
vr = np.sqrt(np.mean(nar[env > .3] ** 2))
rms = lambda x: np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-6] ** 2))
bed = m.bed / rms(m.bed) * vr * .25; bed *= (1 - .3 * env)[:, None]
fx = m.fx / (np.abs(m.fx).max() + 1e-9) * .6
mix = bed + fx; mix[:, 0] += nar * .95; mix[:, 1] += nar * .95
fo = int(.25 * SR); ci = int(CUT * SR); mix[ci - fo:ci] *= np.linspace(1, 0, fo)[:, None]; mix[ci:] = 0; mix = mix[:int(TOTAL * SR)]; mix /= np.abs(mix).max() / .92
with wave.open(HERE + '/audio84.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('audio', round(TOTAL, 2), 's')
