# Música + efectos de «Las vacas con gafas de realidad virtual» (79). Con --voice mezcla narration.wav → audio.wav.
# Música NUEVA (el usuario, 30-11-2026: «la musiquilla de siempre cámbiala a una más agradable y bájale el volumen»):
# pop acústico suave en Fa mayor a 92 bpm — colchón cálido, arpegio punteado tipo guitarra/kalimba, bajo redondo y un shaker muy bajo.
# Sin marimba ni cajita de música. Volumen de la música −40 % respecto al 77, y se aparta más cuando habla la voz.
import os, sys, json, re, unicodedata
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', '..', '.claude', 'skills', 'archivoraro', 'scripts'))
import audio_core
from audio_core import Mix, SR

m = Mix(HERE, seed=79)
CUT = m.CUT
rng = np.random.default_rng(79)
t = lambda n: np.arange(int(n * SR)) / SR
SCRIPT = json.load(open(os.path.join(HERE, 'script.json')))
norm = lambda w: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', w).encode('ascii', 'ignore').decode().lower())
def W(sc, word, nth=0):
    c = 0
    for l, b in zip(SCRIPT, m.beats):
        if l['sc'] != sc: continue
        for w, tt in zip(l['cap'].split(' '), b['words']):
            if norm(w.split('|')[0]) == word:
                if c == nth: return tt
                c += 1
    return None
S = {b['sc']: b['start'] for b in reversed(m.beats)}
E = {b['sc']: b['start'] + b['d'] for b in m.beats}

# ---------------- instrumentos suaves ----------------
def pad(freqs, d, a=.35, r=.6):
    x = t(d); env = np.clip(x / a, 0, 1) * np.clip((d - x) / r, 0, 1)
    s = sum(np.sin(2 * np.pi * f * x + .3 * np.sin(2 * np.pi * .5 * x)) + .25 * np.sin(2 * np.pi * f * 2.003 * x) for f in freqs)
    return s / len(freqs) * env
def pluck(f, d=.55):  # cuerda punteada cálida (Karplus-Strong sencillo)
    n = int(d * SR); p = max(2, int(SR / f)); buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]; buf[i % p] = .5 * (buf[i % p] + buf[(i + 1) % p]) * .996
    return out * np.clip(np.arange(n) / (.004 * SR), 0, 1)
def bass(f, d=.6): x = t(d); return (np.sin(2 * np.pi * f * x) + .2 * np.sin(4 * np.pi * f * x)) * np.exp(-x * 2.5) * np.clip(x / .01, 0, 1)
def shaker(): return m.noise(.06, 5000, 11000, .004, .045)
def bell(f, d=1.2): x = t(d); return (np.sin(2 * np.pi * f * x) + .4 * np.sin(2 * np.pi * f * 2.76 * x) * np.exp(-x * 6)) * np.exp(-x * 3)
NT = lambda s: 349.23 * 2 ** (s / 12)  # Fa4 = 0
BEAT = 60 / 92
PROG = [(0, [0, 4, 7]), (-5, [-5, -1, 2]), (2, [2, 5, 9]), (-2, [-2, 2, 5])]   # F – C – Dm – Bb
ARP = [0, 1, 2, 1, 2, 1, 0, 2]
PLK = {}
def plk(s):
    if s not in PLK: PLK[s] = pluck(NT(s))
    return PLK[s]
def music(a, b, g=1.0, arp=True, drums=True):
    if a is None or b is None or b <= a: return
    tt, bar = a, 0
    while tt < b - .1:
        root, ch = PROG[bar % 4]; L = min(4 * BEAT, b - tt)
        m.add(pad([NT(c - 12) for c in ch], L + .3), tt, .05 * g, bed=True)
        m.add(bass(NT(root - 24), 1.2), tt, .09 * g, bed=True); m.add(bass(NT(root - 24), .8), tt + 2.5 * BEAT, .06 * g, bed=True)
        if arp:
            for k in range(8):
                if tt + k * BEAT / 2 < b: m.add(plk(ch[ARP[k]] + (12 if k == 4 else 0)), tt + k * BEAT / 2, .045 * g, pan=.25 * (1 if k % 2 else -1), bed=True)
        if drums:
            for k in range(8):
                if tt + k * BEAT / 2 < b: m.add(shaker(), tt + k * BEAT / 2, (.012 if k % 2 else .007) * g, .3, bed=True)
        tt += 4 * BEAT; bar += 1

# ---------------- efectos ----------------
def moo(when, g=.12, f0=150, f1=105, d=1.0, pan=0):
    x = t(d); f = f0 + (f1 - f0) * (x / d); ph = 2 * np.pi * np.cumsum(f) / SR
    s = sum(np.sin(k * ph) / k for k in range(1, 9)) * np.clip(x / .12, 0, 1) * np.clip((d - x) / .25, 0, 1)
    m.add(m.norm(m.band(s, 200, 1400)), when, g, pan)
def drip(when, g=.05): x = t(.12); m.add(np.sin(2 * np.pi * np.cumsum(900 + 1200 * np.exp(-x * 40)) / SR) * np.exp(-x * 30), when, g)
def whoosh(when, g=.08, d=.4): m.whoosh(when, g, d)
def chalk(a, b, g=.035):
    tt = a
    while tt < b: m.add(m.noise(.07, 2500, 7000, .005, .05), tt, g * rng.uniform(.6, 1), .2); tt += rng.uniform(.08, .16)
def tap(when, g=.12): m.add(m.layer(m.hit(400, 180, .06, .03), m.noise(.03, 1500, 5000, .001, .02)), when, g)
def thud(when, g=.25): m.add(m.layer(m.hit(120, 45, .35, .12), m.noise(.08, 150, 1500, .001, .05) * .6), when, g)
def pop(when, g=.06, f0=350, f1=900): x = t(.14); m.add(np.sin(2 * np.pi * np.cumsum(f0 + (f1 - f0) * (1 - np.exp(-x * 30))) / SR) * np.exp(-x * 25), when, g)
def sparkle(when, g=.04): [m.add(bell(f, .6), when + i * .06, g, .2) for i, f in enumerate((1760, 2217, 2637, 3520))]
def ding(when, g=.08, f=1319): m.add(bell(f), when, g)
def pour(a, b, g=.05):  # gránulos de pienso cayendo
    tt = a
    while tt < b: m.add(m.layer(m.tone(rng.uniform(2500, 4500), .02, .0005, .015), m.noise(.015, 2000, 8000, .0005, .01)), tt, g * rng.uniform(.4, 1), rng.uniform(-.3, .3)); tt += rng.uniform(.008, .025)
def rattle(a, b, g=.05):
    tt = a
    while tt < b: m.add(m.noise(.03, 1500, 6000, .001, .02), tt, g * rng.uniform(.5, 1), .1); tt += .07
def crackle(a, b, g=.03):
    tt = a
    while tt < b: m.add(m.noise(.01, 800, 6000, .0005, .006), tt, g * rng.uniform(.3, 1), rng.uniform(-.4, .4)); tt += rng.exponential(.06)
def flip(when, g=.08): m.add(m.layer(m.noise(.09, 800, 5000, .002, .06), m.hit(300, 200, .05, .03) * .4), when, g)
def bird(when, g=.03): m.bird(when, g, rng.uniform(-.5, .5))
def liquid(a, b, g=.05):
    tt = a
    while tt < b: m.add(m.tone(rng.uniform(500, 1400), .05, .002, .04), tt, g * rng.uniform(.4, 1)); tt += rng.uniform(.02, .05)
def slide(when, g=.06, f0=900, f1=300, d=.5): x = t(d); m.add(np.sin(2 * np.pi * np.cumsum(f0 + (f1 - f0) * (x / d)) / SR) * np.clip((d - x) / .1, 0, 1), when, g)
def chime(when, g=.06): [m.add(bell(f, 1.0), when + i * .12, g) for i, f in enumerate((1568, 1319, 1047))]
def kaching(when, g=.12): m.add(m.layer(m.tone(2093, .5, .002, .3), m.tone(2637, .6, .002, .4), m.noise(.1, 3000, 9000, .001, .04) * .5), when, g)
def munch(a, b, g=.04):
    tt = a
    while tt < b: m.add(m.noise(.06, 300, 2500, .005, .05), tt, g * rng.uniform(.6, 1)); tt += .3

# ---------------- música por tramos ----------------
music(0, S['p11'], 1.0)
music(S['p11'], S['p14'], .85, drums=False)          # dentro del visor: más ligera, entra la «música clásica»
music(S['p14'], S['p19'], 1.0)
music(S['p19'], S['p21'], .55, arp=False, drums=False)  # «¿por qué?» / vaca estresada: solo colchón
music(S['p21'], CUT, 1.0)
# «música clásica» (p13): frase de minué en campanita, por encima de la música
tMu = W('p13', 'musica')
if tMu:
    tt = tMu - .1
    for s, d in [(12, 1), (7, .5), (9, .5), (12, 1), (7, 1), (9, .5), (11, .5), (12, 1)]:
        m.add(bell(NT(s)), tt, .045, .15); tt += d * BEAT * .8

# ---------------- ambientes ----------------
for a, b in [(S['p01'], E['p01']), (S['p05'], E['p07']), (S['p10'], E['p11']), (S['p14'], E['p17']), (S['p19'], E['p25']), (S['p27'] + 1.0, CUT)]:
    m.amb(m.bed_noise(120, 900, .3, .15), a, b, .010)       # establo: rumor grave
for a, b in [(S['p03'], E['p04']), (S['p08'], E['p08'])]:
    m.amb(m.bed_noise(400, 3000, .6, .25), a, b, .016)      # viento de nieve
m.amb(m.bed_noise(500, 2500, .2, .3), S['p02'], E['p02'], .008); m.amb(m.bed_noise(500, 2500, .2, .3), S['p26'], S['p27'] + 1.0, .008)  # tienda
for a, b in [(S['p11'], E['p13']), (S['p22'], E['p22'])]:
    m.birds(a, b, 6, .022)

# ---------------- efectos por plano (cada acción que se ve) ----------------
whoosh(.05, .06); sparkle(W('p01', 'gafas') or .9, .035); moo(1.8, .06, 140, 110, .9, -.3)
thud(W('p02', 'pienso') or S['p02'] + 1.5, .18); kaching((W('p02', 'caro') or S['p02'] + 2) + .1, .06)
pop(W('p03', 'telediario') or S['p03'] + 1.2, .06); slide((W('p03', 'telediario') or S['p03'] + 1.2) + .4, .04, 600, 900, .3)
whoosh(S['p04'] - .15, .07, .5)
moo(S['p05'] + .9, .09, 135, 100, 1.3, .2)
for k in range(4): drip(S['p06'] + .8 + k * .55, .04)
chalk(S['p07'] + .05, (W('p07', 'ni') or S['p07'] + 1.5) - .3); tap(W('p07', 'ni') or S['p07'] + 1.5, .12)
whoosh(S['p08'] - .15, .06); [pop(S['p08'] + .5 + k * .35, .03, 600, 1200) for k in range(4)]
tP, tV, tE = W('p09', 'pienso'), W('p09', 'vitaminas'), W('p09', 'estufa')
if tP and tV: pour(tP + .05, tV - .2, .045)
if tV and tE: rattle(tV, tE - .2, .06)
if tE: whoosh(tE - .05, .08, .35); crackle(tE + .1, E['p09'], .03)
whoosh(S['p10'] - .1, .05); thud((W('p10', 'gafas') or S['p10'] + 1) + .05, .1)
whoosh(S['p11'] - .1, .09, .5); sparkle(S['p11'] + .15, .04)
for k, wd in enumerate(['hierba', 'flores', 'sol']):
    tw = W('p12', wd)
    if tw: pop(tw, .04, 500 + k * 150, 1100 + k * 150)
flip(S['p14'] + .25, .08); moo(S['p14'] + 1.4, .05, 120, 105, .8, -.2)
slide(S['p15'] + .3, .05, 400, 900, .35); [pop(S['p15'] + .7 + k * .22, .03, 700, 1000) for k in range(5)]
flip(S['p16'] + .2, .08); chalk(S['p16'] + 1.0, S['p16'] + 2.0)
flip(S['p17'] + .2, .08); t27 = W('p17', 'veintisiete') or S['p17'] + 1
chalk(t27 - .5, t27); ding(t27 + .05, .08); sparkle(t27 + .15, .05)
tVi, t22 = W('p18', 'vitaminas'), W('p18', 'veintidos')
if tVi: thud(tVi + .7, .12); rattle(tVi + .4, tVi + .9, .04)
if t22: slide(t22, .05, 500, 260, .9)
pop(S['p19'] + .15, .06, 300, 700)
for k in range(6): m.add(m.tone(80, .12, .005, .08), S['p20'] + .3 + k * .28, .05)   # latido tenso
drip(S['p20'] + 1.4, .04)
tSu = W('p21', 'suelta') or S['p21'] + 1
liquid(tSu - .3, tSu + 1.2, .035); [pop(tSu + .1 + k * .3, .025, 800, 1300) for k in range(3)]
munch(S['p22'] + .3, E['p22'], .035); [pop(S['p22'] + 1.2 + k * .5, .02, 900, 1300) for k in range(3)]
tMi = W('p23', 'miente')
if tMi: tap(tMi - .1, .1); ding(tMi + .05, .06, 1047)
for k in range(4): thud(S['p24'] + .5 + k * .3, .08)
whoosh(S['p25'] - .15, .08, .6); moo(S['p25'] + .6, .05, 150, 120, 1.2, -.4); moo(S['p25'] + .9, .04, 130, 100, 1.0, .4)
chime(S['p26'] + .2, .05)
tGa = W('p27', 'gafas')
if tGa: kaching(tGa + .05, .09)
whoosh(E['p27'] - .9, .05)
# ---------------- mezcla final (propia): música baja y apartada bajo la voz, efectos claros ----------------
import soundfile as sf, wave
nar, nsr = sf.read(os.path.join(HERE, 'narration.wav')); assert nsr == SR
nar = nar[:m.N] if len(nar) >= m.N else np.pad(nar, (0, m.N - len(nar)))
k = int(.2 * SR); env = np.convolve(np.abs(nar), np.ones(k) / k, 'same'); env = np.clip(env / (np.percentile(env[env > 1e-4], 90) + 1e-9), 0, 1)
vr = np.sqrt(np.mean(nar[env > .3] ** 2))
rms = lambda x: np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-6] ** 2)) if np.any(np.abs(x).sum(1) > 1e-6) else 1
bed = m.bed / rms(m.bed) * vr * .16          # música ≈ −16 dB bajo la voz (más baja que en los anteriores)
bed *= (1 - .6 * env)[:, None]                # y aún más baja mientras habla
fx = m.fx / (np.abs(m.fx).max() + 1e-9) * .55
mix = bed + fx; mix[:, 0] += nar * .95; mix[:, 1] += nar * .95
mix[int(CUT * SR):] = 0; mix = mix[:int(m.T * SR)]; mix /= np.abs(mix).max() / .92
with wave.open(os.path.join(HERE, 'audio.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('audio', round(m.T, 2), 's | corte', round(CUT, 2))
