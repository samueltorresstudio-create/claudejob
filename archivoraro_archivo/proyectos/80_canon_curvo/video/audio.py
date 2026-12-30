# Música + efectos de «El cañón curvo» (80). Mezcla la voz del usuario (voz80.mp3 → narration.wav) → audio.wav.
# Música: marcha cómica suave en Re menor a 100 bpm (pizzicato, bajo, caja de redoble muy baja), como un dibujo de guerra.
# Un efecto por cada acción que se ve: fusil que cae y se dobla, agarrón, ráfagas en el muro, ladrillos, cascos, caídas,
# café, palo y casco, manguera, bala por el tubo, clic del espejo, disparo y choque final.
import os, sys, json, re, unicodedata, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', '..', '.claude', 'skills', 'archivoraro', 'scripts'))
from audio_core import Mix, SR

m = Mix(HERE, seed=80)
CUT = m.CUT
rng = np.random.default_rng(80)
t = lambda n: np.arange(int(n * SR)) / SR
src = open(os.path.join(HERE, 'voice80.js'), encoding='utf8').read()
SCRIPT = json.loads(re.search(r'window\.SCRIPT=(\[.*?\]);', src, re.S).group(1))
norm = lambda w: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', w).encode('ascii', 'ignore').decode().lower())
def W(sc, word, nth=0):
    c = 0
    for l, b in zip(SCRIPT, m.beats):
        if l['sc'] != sc: continue
        for w, tt in zip(l['cap'].split(' '), b['words']):
            if norm(w) == word:
                if c == nth: return tt
                c += 1
    return None
S = {b['sc']: b['start'] for b in reversed(m.beats)}
E = {b['sc']: b['start'] + b['d'] for b in m.beats}

# v3 (05-12): la voz va acortada (acortar80.py). Los planos conservan su tiempo «largo» (tabla TMAP), así que cada efecto
# escrito en tiempo largo del plano se pasa al tiempo nuevo con la tabla inversa: A('p04', .86) = segundo real del vídeo
TMAP = json.loads(re.search(r'window\.TMAP=(\{.*\});?', open(os.path.join(HERE, 'tmap80.js'), encoding='utf8').read(), re.S).group(1))
def A(sc, x):
    M = TMAP.get(sc)
    if not M: return S[sc] + x
    v = np.array(M['v']); return S[sc] + float(np.interp(x, v, np.arange(len(v)) * M['dt']))

# ---------------- música ----------------
def pluck(f, d=.35):
    n = int(d * SR); p = max(2, int(SR / f)); buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]; buf[i % p] = .5 * (buf[i % p] + buf[(i + 1) % p]) * .99
    return out * np.clip(np.arange(n) / (.003 * SR), 0, 1)
def bass(f, d=.4): x = t(d); return (np.sin(2 * np.pi * f * x) + .25 * np.sin(4 * np.pi * f * x)) * np.exp(-x * 5) * np.clip(x / .01, 0, 1)
def snare(): return m.layer(m.noise(.09, 1500, 7000, .001, .07), m.hit(260, 180, .06, .04) * .5)
def pad(freqs, d, a=.4, r=.6):
    x = t(d); env = np.clip(x / a, 0, 1) * np.clip((d - x) / r, 0, 1)
    return sum(np.sin(2 * np.pi * f * x) + .2 * np.sin(2 * np.pi * f * 2.004 * x) for f in freqs) / len(freqs) * env
NT = lambda s: 293.66 * 2 ** (s / 12)   # Re4 = 0
BEAT = 60 / 100
PROG = [(0, [0, 3, 7]), (-2, [-2, 2, 5]), (-4, [-4, 0, 3]), (-5, [-5, -1, 2])]   # Dm – C – Bb – A
MEL = [7, 5, 3, 2, 3, 5, 7, 10]
PK = {}
def pk(s):
    if s not in PK: PK[s] = pluck(NT(s))
    return PK[s]
def music(a, b, g=1.0, mel=True, drum=True):
    if a is None or b is None or b <= a: return
    tt, bar = a, 0
    while tt < b - .1:
        root, ch = PROG[bar % 4]
        m.add(pad([NT(c - 12) for c in ch], min(4 * BEAT, b - tt) + .3), tt, .035 * g, bed=True)
        for k in range(4):
            if tt + k * BEAT < b: m.add(bass(NT(root - 24 + (7 if k % 2 else 0))), tt + k * BEAT, .1 * g, bed=True)
        if mel:
            for k in range(8):
                if tt + k * BEAT / 2 < b and (k % 4 != 3): m.add(pk(MEL[(k + bar * 3) % 8] + (root if bar % 2 else 0)), tt + k * BEAT / 2, .05 * g, pan=.2 * (1 if k % 2 else -1), bed=True)
        if drum:
            for k in range(8):
                if tt + k * BEAT / 2 < b: m.add(snare(), tt + k * BEAT / 2, (.03 if k in (2, 6) else .01) * g, .15, bed=True)
        tt += 4 * BEAT; bar += 1

# ---------------- efectos ----------------
def crack(when, g=.35, pan=0):   # disparo de fusil / bala que pega
    m.add(m.layer(m.noise(.02, 2000, 12000, .0005, .015), m.hit(900, 120, .12, .08) * .7, m.noise(.25, 200, 2500, .002, .2) * .35), when, g, pan)
def mgshot(when, g=.16, pan=0): m.add(m.layer(m.noise(.05, 600, 6000, .0005, .04), m.hit(180, 60, .1, .07) * .8), when, g, pan)
def burst(a, b, g=.16, rate=11, pan=0):
    tt = a
    while tt < b: mgshot(tt, g * rng.uniform(.75, 1), pan); tt += 1 / rate
def brick(when, g=.18):   # impacto en el ladrillo + trozos cayendo
    m.add(m.layer(m.noise(.12, 300, 4000, .001, .1), m.hit(220, 80, .15, .1) * .6), when, g)
    for k in range(4): m.add(m.layer(m.hit(500 + 300 * rng.random(), 200, .05, .03), m.noise(.03, 1000, 5000, .001, .02)), when + .35 + k * .09 + rng.uniform(0, .05), g * .35, rng.uniform(-.4, .4))
def ping(when, g=.14): m.add(m.layer(m.tone(2350, .5, .001, .35), m.tone(3700, .3, .001, .2) * .5), when, g)
def thud(when, g=.22): m.add(m.layer(m.hit(110, 40, .35, .14), m.noise(.1, 150, 1500, .001, .06) * .6), when, g)
def clank(when, g=.12): m.add(m.layer(m.hit(700, 300, .1, .06), m.noise(.05, 1500, 6000, .001, .04)), when, g)
def creak(a, d, g=.08): m.add(m.band(m.creak(d, 40, 22), 150, 3000), a, g)
def whoosh(when, g=.08, d=.4): m.whoosh(when, g, d)
def click(when, g=.12): m.add(m.layer(m.tone(3200, .03, .0005, .02), m.noise(.02, 3000, 9000, .0005, .015)), when, g)
def scrape(a, b, g=.04):
    tt = a
    while tt < b: m.add(m.noise(.12, 400, 3000, .02, .08), tt, g * rng.uniform(.6, 1), .1); tt += .1
def steps(a, b, every, g=.05): m.steps(a, b, every, g)
def slurp(when, g=.05):
    x = t(.45); s = m.band(rng.uniform(-1, 1, len(x)), 600, 3000) * (.5 + .5 * np.sin(2 * np.pi * 14 * x)) * np.clip(x / .05, 0, 1) * np.clip((.45 - x) / .1, 0, 1)
    m.add(s, when, g)
def water(a, b, g=.05): m.amb(m.bed_noise(1500, 8000, .4, 3), a, b, g, .1)
def hiss(a, b, g=.012): m.amb(m.bed_noise(2000, 9000, .2, .5), a, b, g, .2)
def ding(when, g=.06, f=2637): m.ding(when, g, f)

# música por tramos
music(0, S['p04'], 1.0)
music(S['p04'], S['p09'], .7, mel=False)           # tensión: solo bajo y caja
music(S['p09'], S['p16'], .6, mel=False)
music(S['p16'], S['p20'], 1.0)                      # el ametrallador tan tranquilo: vuelve la melodía
music(S['p20'], S['p25'], .65, mel=False)
music(S['p25'], S['p29'], 1.0, drum=False)          # la explicación de la manguera: ligera
music(S['p29'], S['p33'], .55, mel=False)
music(A('p34', .6), CUT, .9)

# ambiente: viento de ciudad en ruinas y tiros lejanos
for a, b in [(0, S['p25']), (S['p29'], CUT)]:
    m.amb(m.bed_noise(150, 1200, .4, .2), a, b, .012)
for k in range(10):
    tt = 1 + k * 2.4 + rng.uniform(0, 1)
    if tt < S['p25']: crack(tt, .03, rng.uniform(-.6, .6))

H = lambda name: [float(x) for x in re.findall(r'\[([\d.]+),', re.search(r'const ' + name + r' = \[(.*?)\];', open(os.path.join(HERE, 'sc80.js'), encoding='utf8').read()).group(1))]
# p01: lo lanza al aire, lo coge, sube la rodilla y lo dobla a empujones (cara de esfuerzo)
whoosh(A('p01', .2), .07, .5); clank(A('p01', .76), .15)
for a, b in [[1.22, 1.56], [1.68, 1.98], [2.06, 2.34]]:
    m.add(m.hit(150, 85, .14, .1), A('p01', a), .07); creak(A('p01', a + .03), A('p01', b) - A('p01', a), .1)   # gruñido y crujido del metal
creak(A('p02', .1), .4, .04)
# p03: entra el sargento y lo agarra del cuello
steps(S['p03'], A('p03', .6), .2, .05); m.add(m.noise(.15, 300, 3000, .005, .1), A('p03', .72), .1); whoosh(A('p03', .6), .04, .2)
# p04: ráfagas en el muro
for th in H('H04'): crack(A('p04', th - .02), .12); brick(A('p04', th), .16)
burst(A('p04', .84), A('p04', 2.2), .06, 10)
for b in (1.5, 1.72, 1.95): crack(A('p04', b), .16); brick(A('p04', b + .02), .2)
# p07: el espejo encaja con un clic
whoosh(A('p07', .2), .03, .3); click(A('p07', .7), .14)
# p09: los que se asoman: tiro, casco que salta, caída
for th in (.85, 2.15):
    crack(A('p09', th), .3, .3); ping(A('p09', th + .01), .08); clank(A('p09', th + .35), .07); thud(A('p09', th + .42), .2)
steps(S['p09'], A('p09', .8), .22, .035)
# p10: siguen mordiendo el muro
for th in H('H10'): crack(A('p10', th - .02), .1); brick(A('p10', th), .13)
# p12–p13: la pared se deshace ladrillo a ladrillo
for th in H('H12'): crack(A('p12', th - .02), .12); brick(A('p12', th), .16)
for th in H('H13'): crack(A('p13', th - .02), .12); brick(A('p13', th), .18)
crack(A('p13', 2.36), .28); thud(A('p13', 2.36 + .42), .22)
# p14–p15: van agachados pegados al muro
steps(A('p14', .5), E['p15'], .18, .03); scrape(A('p14', .5), E['p15'], .012)
# p16: la cámara vuela calle abajo
whoosh(S['p16'] - .05, .09, .7)
# p17: ráfagas sin soltar el café
burst(A('p17', .15), A('p17', .95), .1, 11, .3); burst(A('p17', 2.6), A('p17', 3.3), .1, 11, .3); slurp(A('p17', 1.1), .05)
# p19: asoma un casco en un palo
whoosh(A('p19', TMAP['p19']['Do'] - .75), .03, .3)
# p20: el sargento sube el casco en el palo
scrape(A('p20', .2), A('p20', 1.8), .015)
# p21: le dan al casco
tP = A('p21', .76); crack(tP - .01, .3); ping(tP, .16); clank(tP + .05, .08)
# p22: el casco humea por los dos agujeros
hiss(S['p22'], E['p22'], .01); ding(A('p22', .15), .03, 1760)
# p23–p24: se desliza por la pared
scrape(A('p23', .1), E['p23'] - .1, .03); steps(S['p23'], E['p23'] - .2, .25, .025)
# p25: el papel / el tubo
whoosh(S['p25'] - .05, .06, .5)
# p26–p27: la manguera
water(A('p26', .1), E['p27'], .03)
# p28: la bala recorre la curva y sale por la punta
d28 = A('p28', 2.25) - A('p28', .35); x = t(d28); sw = np.sin(2 * np.pi * np.cumsum(500 + 900 * x / d28) / SR) * np.clip(x / .05, 0, 1) * np.clip((d28 - x) / .1, 0, 1)
m.add(m.band(sw + .3 * rng.uniform(-1, 1, len(x)), 300, 4000), A('p28', .35), .035); whoosh(A('p28', 2.25), .07, .35)
# p29–p30: la punta asoma por la esquina
scrape(A('p29', .3), A('p29', 1.6), .015)
# p31–p32: el reflejo en el espejito
ding(A('p31', .2), .04, 3136); ding(A('p32', .2), .025, 2637)
# p33: aprieta el gatillo
tG = A('p33', 1.21); click(tG - .12, .1); crack(tG, .5); m.add(m.echo(m.noise(.4, 200, 2000, .002, .35)), tG + .05, .1)
# p34: impacto en la cabeza y el sillón vuelca
ping(A('p34', .3), .14); thud(A('p34', 1.05), .26); clank(A('p34', 1.1), .08); m.add(m.noise(.5, 150, 1500, .01, .4), A('p34', 1.08), .08)

# ---------------- mezcla con la voz ----------------
import soundfile as sf, wave
nw = os.path.join(HERE, 'narration.wav')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(HERE, 'voz80_corta.wav'), '-ac', '1', '-ar', str(SR), nw], check=True)
nar, nsr = sf.read(nw); assert nsr == SR
nar = nar[:m.N] if len(nar) >= m.N else np.pad(nar, (0, m.N - len(nar)))
k = int(.2 * SR); env = np.convolve(np.abs(nar), np.ones(k) / k, 'same'); env = np.clip(env / (np.percentile(env[env > 1e-4], 90) + 1e-9), 0, 1)
vr = np.sqrt(np.mean(nar[env > .3] ** 2))
rms = lambda x: np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-6] ** 2)) if np.any(np.abs(x).sum(1) > 1e-6) else 1
bed = m.bed / rms(m.bed) * vr * .16
bed *= (1 - .6 * env)[:, None]
fx = m.fx / (np.abs(m.fx).max() + 1e-9) * .6
mix = bed + fx; mix[:, 0] += nar * .95; mix[:, 1] += nar * .95
mix[int(CUT * SR):] = 0; mix = mix[:int(m.T * SR)]; mix /= np.abs(mix).max() / .92
with wave.open(os.path.join(HERE, 'audio.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('audio', round(m.T, 2), 's | corte', round(CUT, 2))
