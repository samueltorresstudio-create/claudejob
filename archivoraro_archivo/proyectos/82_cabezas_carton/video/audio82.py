# Sonido del 82 «Las cabezas de cartón»: música de guerra cómica muy suave, ambiente de trinchera (noche/día/tarde) y un efecto por acción.
# Uso: python3 audio82.py [voz.wav] → audio82.wav (voz + música + efectos, corte a negro al final)
import os, sys, json, re, unicodedata
import numpy as np, soundfile as sf, wave
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, '/home/user/claudejob/.claude/skills/archivoraro/scripts')
from audio_core import Mix, SR
LINES = json.load(open(os.path.join(HERE, 'words82.json')))
TOTAL = LINES[-1]['t1'] + 1.2
CUT = LINES[-1]['t1'] + .9
json.dump({'total': TOTAL, 'cut': CUT, 'ev': [], 'beats': []}, open(os.path.join(HERE, 'events.json'), 'w'))
m = Mix(HERE, seed=82); rng = np.random.default_rng(82)
t = lambda n: np.arange(int(n * SR)) / SR
norm = lambda w: re.sub(r'[^a-zñ]', '', unicodedata.normalize('NFD', w.lower()).encode('ascii', 'ignore').decode())
def tw(i, s, n=0):
    c = 0
    for w in LINES[i]['w']:
        if norm(w[2]).startswith(norm(s)):
            if c == n: return w[0]
            c += 1
    raise ValueError(s)
L0 = lambda i: LINES[i]['t0']; L1 = lambda i: LINES[i]['t1']

# ---------- música: marcha cómica en Re menor, 96 bpm (pizzicato + bajo + caja muy baja) ----------
def pluck(f, d=.35):
    n = int(d * SR); p = max(2, int(SR / f)); buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n): out[i] = buf[i % p]; buf[i % p] = .5 * (buf[i % p] + buf[(i + 1) % p]) * .99
    return out * np.clip(np.arange(n) / (.003 * SR), 0, 1)
def bass(f, d=.4): x = t(d); return (np.sin(2 * np.pi * f * x) + .25 * np.sin(4 * np.pi * f * x)) * np.exp(-x * 5) * np.clip(x / .01, 0, 1)
def snare(): return m.layer(m.noise(.09, 1500, 7000, .001, .07), m.hit(260, 180, .06, .04) * .5)
def pad(freqs, d, a=.4, r=.6):
    x = t(d); env = np.clip(x / a, 0, 1) * np.clip((d - x) / r, 0, 1)
    return sum(np.sin(2 * np.pi * f * x) + .2 * np.sin(2 * np.pi * f * 2.004 * x) for f in freqs) / len(freqs) * env
NT = lambda s: 293.66 * 2 ** (s / 12)
BEAT = 60 / 96
PROG = [(0, [0, 3, 7]), (-2, [-2, 2, 5]), (-4, [-4, 0, 3]), (-5, [-5, -1, 2])]
MEL = [7, 5, 3, 2, 3, 5, 7, 10]
PK = {}
def pk(s):
    if s not in PK: PK[s] = pluck(NT(s))
    return PK[s]
def music(a, b, g=1.0, mel=True, drum=True):
    tt, bar = a, 0
    while tt < b - .1:
        root, ch = PROG[bar % 4]
        m.add(pad([NT(c - 12) for c in ch], min(4 * BEAT, b - tt) + .3), tt, .035 * g, bed=True)
        for k in range(4):
            if tt + k * BEAT < b: m.add(bass(NT(root - 24 + (7 if k % 2 else 0))), tt + k * BEAT, .1 * g, bed=True)
        if mel:
            for k in range(8):
                if tt + k * BEAT / 2 < b and k % 4 != 3: m.add(pk(MEL[(k + bar * 3) % 8] + (root if bar % 2 else 0)), tt + k * BEAT / 2, .05 * g, pan=.2 * (1 if k % 2 else -1), bed=True)
        if drum:
            for k in range(8):
                if tt + k * BEAT / 2 < b: m.add(snare(), tt + k * BEAT / 2, (.03 if k in (2, 6) else .01) * g, .15, bed=True)
        tt += 4 * BEAT; bar += 1
def drone(a, b, g=.05, f=73.4):
    x = t(b - a); env = np.clip(x / .8, 0, 1) * np.clip((b - a - x) / .6, 0, 1)
    s = (np.sin(2 * np.pi * f * x) + .5 * np.sin(2 * np.pi * f * 1.5 * x + .3 * np.sin(x * 1.3)) + .2 * np.sin(2 * np.pi * f * 2.01 * x)) * env
    m.add(s, a, g, bed=True)

# ---------- efectos ----------
def crack(w, g=.35, pan=0): m.add(m.layer(m.noise(.02, 2000, 12000, .0005, .015), m.hit(900, 120, .12, .08) * .7, m.noise(.25, 200, 2500, .002, .2) * .35), w, g, pan)
def boom(w, g=.3): m.add(m.layer(m.hit(70, 30, 1.2, .8), m.noise(1.0, 40, 400, .005, .8) * .6), w, g)
def thud(w, g=.2): m.add(m.layer(m.hit(110, 40, .35, .14), m.noise(.1, 150, 1500, .001, .06) * .6), w, g)
def click(w, g=.12): m.add(m.layer(m.tone(3200, .03, .0005, .02), m.noise(.02, 3000, 9000, .0005, .015)), w, g)
def clank(w, g=.12): m.add(m.layer(m.hit(700, 300, .1, .06), m.noise(.05, 1500, 6000, .001, .04)), w, g)
def whoosh(w, g=.08, d=.4): m.whoosh(w, g, d)
def scrape(a, b, g=.04, lo=400, hi=3000):
    tt = a
    while tt < b: m.add(m.noise(.12, lo, hi, .02, .08), tt, g * rng.uniform(.6, 1), .1); tt += .1
def brush(a, b, g=.03):
    tt = a
    while tt < b: m.add(m.noise(.22, 1500, 7000, .06, .12), tt, g * rng.uniform(.6, 1), -.2); tt += .31
def ding(w, g=.06, f=2637): m.ding(w, g, f)
def sparkle(w, g=.05):
    for k, f in enumerate((2637, 3136, 3951, 5274)): m.ding(w + k * .05, g * (1 - k * .15), f)
def twang(w, g=.08, f=110):
    x = t(1.2); s = np.sin(2 * np.pi * f * x * (1 + .02 * np.exp(-x * 6) * np.sin(x * 40))) * np.exp(-x * 2.5) + .3 * np.sin(2 * np.pi * f * 2 * x) * np.exp(-x * 4)
    m.add(s, w, g)
def match(w, g=.12): m.add(m.layer(m.noise(.12, 2000, 9000, .002, .1), m.noise(.6, 300, 2500, .05, .4) * .4), w, g)
def bolt(w, g=.14): clank(w, g); click(w + .12, g * .8); clank(w + .3, g); click(w + .42, g * .7)
def steps(a, b, every, g=.05): m.steps(a, b, every, g)
def crickets(a, b, g=.012):
    x = t(b - a); s = np.sin(2 * np.pi * 4300 * x) * (np.sin(2 * np.pi * 28 * x) > .3) * (np.sin(2 * np.pi * .7 * x) > -.2)
    m.add(m.band(s + .2 * rng.uniform(-1, 1, len(x)), 3000, 6000) * np.clip(x / .5, 0, 1) * np.clip((b - a - x) / .5, 0, 1), a, g, .3, bed=True)
def birds(a, b, n, g=.02): m.birds(a, b, n, g)

# tiempos de los planos (los mismos que sc82.js)
S = {'pinta': 0, 'arbolN': tw(0, 'francotirador'), 'sargento': L0(1) - .1, 'vista': L0(2) - .1, 'gorra': L0(3) - .1, 'palo': L0(4) - .1,
     'titiritero': L0(5) - .1, 'nombre': L0(6) - .1, 'sniper': L0(7) - .1, 'mira': tw(7, 'mirar'), 'levanta': L0(8) - .1, 'mira2': tw(8, 'humo'),
     'pam': L0(9) - .05, 'sonrie': L0(10) - .1, 'agujeros': L0(11) - .1, 'recta': L0(12) - .1, 'varilla': L0(13) - .1, 'pov': L0(14) - .1,
     'fusil': L0(15) - .1, 'final': tw(15, 'francotirador')}

# música por tramos (estilo referencias: celesta + marimba agudas, casi sin graves, sin caja, nivel constante)
def cel(f, d=1.4): x = t(d); return (np.sin(2 * np.pi * f * x) + .3 * np.sin(4 * np.pi * f * x) + .1 * np.sin(2 * np.pi * 2.76 * f * x) * np.exp(-x * 6) + .12 * np.sin(2 * np.pi * 5.4 * f * x) * np.exp(-x * 10)) * np.exp(-x * 3) * np.clip(x / .004, 0, 1)
def mar(f, d=.45): x = t(d); return (np.sin(2 * np.pi * f * x) + .2 * np.sin(8 * np.pi * f * x) * np.exp(-x * 20)) * np.exp(-x * 9) * np.clip(x / .003, 0, 1)
PROG2 = [(0, [0, 3, 7]), (-4, [-4, 0, 3]), (3, [3, 7, 10]), (-2, [-2, 2, 5])]
MEL2 = [7, 10, 12, 10, 7, 5, 3, 5]
B2 = 60 / 100
def music2(a, b, g=1.0, mel=True):
    tt, bar = a, 0
    while tt < b - .1:
        root, ch = PROG2[bar % 4]
        m.add(pad([NT(c) for c in ch], min(4 * B2, b - tt) + .3), tt, .02 * g, bed=True)
        m.add(cel(NT(root - 12), .8) * .6, tt, .03 * g, bed=True)
        arp = [ch[0], ch[1], ch[2], ch[1] + 12 if False else ch[0] + 12, ch[2], ch[1], ch[0] + 12, ch[2]]
        for k in range(8):
            w = tt + k * B2 / 2
            if w < b: m.add(mar(NT(arp[k] + 12)) + .3 * mar(NT(arp[k] + 24)), w, .045 * g, pan=.25 * (1 if k % 2 else -1), bed=True)
        if mel:
            for k in range(4):
                w = tt + k * B2
                if w < b and not (bar % 2 and k == 3): m.add(cel(NT(MEL2[(k + bar * 2) % 8] + 24)), w, .04 * g, pan=-.15, bed=True)
        tt += 4 * B2; bar += 1
import musopts as MO   # música A «espías traviesos» (elegida tras comparar con las referencias: ~120 bpm, graves y golpes)
MO.optA(m, 0, S['sniper'], 1.0)
MO.optA(m, S['sniper'], S['pam'], .85, mel=False)
MO.optA(m, S['pam'] + 1.2, S['recta'], .85, mel=False)
MO.optA(m, S['recta'], CUT, 1.0)

# ambiente: noche (grillos y viento), día (pájaros), tarde (viento) + cañonazos lejanos
m.amb(m.bed_noise(150, 1200, .4, .2), 0, CUT, .012)
crickets(0, S['titiritero'], .01); birds(S['titiritero'], S['sniper'], 4, .015)
for k in range(9):
    tt = 2 + k * 7.5 + rng.uniform(0, 2)
    if tt < S['pam'] - 1: boom(tt, .035)

# 1 · pinta: pinceladas y vela
brush(.1, 2.5, .03)
# 2 · el árbol: brillo de la mira
sparkle(S['arbolN'] + .25, .03)
# 3 · sargento: pasos de frente y tirón
ta = tw(1, 'arranca'); steps(S['sargento'], ta - .1, .21, .06); whoosh(ta - .05, .08, .3); m.add(m.noise(.15, 300, 3000, .005, .1), ta + .05, .12)
# 4 · recupera la cabeza sin mirar
whoosh(S['vista'] + .6, .04, .3)
# 5 · gorra, ojeras (pincel) y cigarro
thud(tw(3, 'gorra') + .1, .08); whoosh(tw(3, 'gorra') - .15, .04, .3); brush(tw(3, 'ojeras') - .45, tw(3, 'ojeras') + .2, .04); click(tw(3, 'cigarro') + .05, .08); whoosh(tw(3, 'cigarro') - .2, .03, .25)
# 6 · palo y varilla
thud(tw(4, 'palo') + .05, .14); clank(tw(4, 'palo') + .07, .05); whoosh(tw(4, 'varilla') - .2, .04, .3); sparkle(tw(4, 'recta') - .1, .03); scrape(tw(4, 'varilla') + .5, tw(4, 'varilla') + 1.0, .015)
# 7–8 · día: risas (pluck alegres) y el «nombre»
for k in range(5): m.add(pk(7 + k * 2), S['titiritero'] + .3 + k * .12, .04)
# 9 · francotirador: viento y un zumbido de tensión

# 10 · por la mira: zoom

# 11 · cerilla y el palo que sube rozando la madera
match(tw(8, 'enciende') - .15, .12); scrape(tw(8, 'levanta'), S['mira2'] + .5, .012, 200, 1500)
# 12 · por la mira: la cabeza asoma

# 13 · ¡PAM!: tiro, cartón que revienta, cae al suelo
PAM, HIT, FIRE, SHIT = 42.16, 42.66, 67.555, 68.194   # = SC82.T pasados a la voz nueva (warp82)
tp = PAM; crack(tp, .5, .3); m.add(m.echo(m.noise(.4, 200, 2000, .002, .35)), tp + .05, .08)
whoosh(tp + .05, .09, .45)   # bala-cámara hacia la cabeza
crack(HIT, .45); boom(HIT, .14); m.add(m.noise(.25, 500, 6000, .001, .2), HIT + .02, .2); thud(HIT + 1.0, .12); thud(HIT + 1.25, .06)
# 14 · sonríe y recarga
bolt(tw(10, 'recarga'), .14)
# 15 · los agujeros
ding(tw(11, 'frente'), .05, 1760); ding(tw(11, 'nuca'), .05, 1568); whoosh(tw(11, 'nuca') - .45, .03, .3)
# 16 · la bala recta y el hilo tenso
whoosh(tw(12, 'bala'), .07, .7); twang(tw(12, 'hilo'), .1)
# 17 · la varilla entra por los agujeros
scrape(tw(13, 'mete'), tw(13, 'mete') + .8, .03, 600, 4000); click(tw(13, 'mete') + .8, .06); whoosh(tw(13, 'apunta'), .05, .8)
# 18 · el zoom por la línea y el brillo
sparkle(tw(14, 'brilla'), .07)
# 19 · el sargento coge el fusil, cerrojo y disparo
clank(tw(15, 'fusil') + .1, .1); bolt(tw(15, 'fusil') + .35, .1)
crack(FIRE, .6); boom(FIRE, .15); m.add(m.echo(m.noise(.5, 200, 2000, .002, .45)), FIRE + .05, .14); clank(FIRE + .45, .04)
whoosh(FIRE + .05, .1, .55)   # bala-cámara hasta el árbol
thud(SHIT, .16); clank(SHIT + .35, .07); thud(SHIT + .7, .1); clank(SHIT + .9, .05)   # impacto, casco y fusil que caen
# vuelos de cámara (sin cortes): un soplo de aire en cada uno
# (sin sonidos en los movimientos de cámara: el usuario los oía como engranajes)
# 20 · final: un golpe seco de cierre
m.sting(L1(15) - .1, .12) if hasattr(m, 'sting') else None

# ---------- mezcla con la voz ----------
vw = sys.argv[1] if len(sys.argv) > 1 else None
nar = np.zeros(m.N)
if vw:
    a, sr = sf.read(vw); a = a if a.ndim == 1 else a.mean(1)
    if sr != SR: a = np.interp(np.arange(int(len(a) * SR / sr)) / SR, np.arange(len(a)) / sr, a)
    nar[:min(m.N, len(a))] = a[:m.N]
k = int(.2 * SR); env = np.convolve(np.abs(nar), np.ones(k) / k, 'same'); env = np.clip(env / (np.percentile(env[env > 1e-4], 90) + 1e-9), 0, 1) if vw else env
vr = np.sqrt(np.mean(nar[env > .3] ** 2)) if vw else .1
rms = lambda x: np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-6] ** 2))
bed = m.bed / rms(m.bed) * vr * .25; bed *= (1 - .3 * env)[:, None]
fx = m.fx / (np.abs(m.fx).max() + 1e-9) * .6
mix = bed + fx; mix[:, 0] += nar * .95; mix[:, 1] += nar * .95
mix[int(CUT * SR):] = 0; mix = mix[:int(TOTAL * SR)]; mix /= np.abs(mix).max() / .92
with wave.open(os.path.join(HERE, 'audio82.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('audio', round(TOTAL, 2), 's | corte', round(CUT, 2))
