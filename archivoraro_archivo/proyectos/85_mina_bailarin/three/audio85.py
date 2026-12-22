# audio85.py — sonido del 85 «el bailarín»: música A del 82 (la de travesura), viento del desierto, un efecto por acción y la voz.
# Uso (desde three/, con las mismas DURS/BOOM1/BOOM2 que el render): python3 audio85.py voz85.wav words85.json frames85.json audio85.wav
import os, sys, json, re, unicodedata, wave
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, '/home/user/claudejob/.claude/skills/archivoraro/scripts')
sys.path.insert(0, '/home/user/claudejob/archivoraro_archivo/proyectos/82_cabezas_carton/video')
sys.argv_ = sys.argv; VOZF, WF, FRF, OUTF = sys.argv[1:5]; sys.argv = [sys.argv[0], 'plan']
import importlib.util
spec = importlib.util.spec_from_file_location('v85', os.path.join(HERE, 'video85.py')); V = importlib.util.module_from_spec(spec)
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(V)
from audio_core import Mix, SR
import musopts as MO
TOTAL = V.TOT; CUT = TOTAL - .05
WK = os.path.join(os.path.dirname(os.path.abspath(OUTF)), 'aud85'); os.makedirs(WK, exist_ok=True)
json.dump({'total': TOTAL, 'cut': CUT, 'ev': [], 'beats': []}, open(WK + '/events.json', 'w'))
m = Mix(WK, seed=85); rng = np.random.default_rng(85); t = lambda n: np.arange(int(n * SR)) / SR
VOZ = json.load(open(WF)); FR = json.load(open(FRF)); FR = FR if isinstance(FR, list) else FR['frames']
norm = lambda w: re.sub(r'[^a-zñ]', '', unicodedata.normalize('NFD', w.lower()).encode('ascii', 'ignore').decode())
def tw(line, s, n=0, d=None):
    c = 0
    for w in VOZ:
        if w[3] == line and norm(w[2]) == norm(s):
            if c == n: return w[0]
            c += 1
    if d is not None: return d
    raise ValueError(f'{line} {s}')
T0 = V.T0; D = V.D
# ---------- efectos ----------
def boom(w, g=.5): m.add(m.layer(m.hit(65, 28, 1.6, 1.1), m.noise(1.4, 30, 500, .004, 1.1) * .7, m.noise(.25, 800, 6000, .001, .2) * .3), w, g)
def debris(w, g=.06):
    for k in range(9): m.add(m.noise(.05, 1500, 7000, .001, .04), w + .25 + k * .09 + rng.uniform(0, .05), g * rng.uniform(.4, 1), rng.uniform(-.4, .4))
def thud(w, g=.2): m.add(m.layer(m.hit(110, 40, .35, .14), m.noise(.1, 150, 1500, .001, .06) * .6), w, g)
def hop(w, g=.07): m.add(m.layer(m.hit(150, 60, .12, .08), m.noise(.07, 300, 2500, .002, .05) * .7), w, g, rng.uniform(-.2, .2))
def clank(w, g=.12): m.add(m.layer(m.hit(700, 300, .1, .06), m.noise(.05, 1500, 6000, .001, .04)), w, g)
def click(w, g=.1): m.add(m.layer(m.tone(3200, .03, .0005, .02), m.noise(.02, 3000, 9000, .0005, .015)), w, g)
def slap(w, g=.35): m.add(m.layer(m.noise(.04, 900, 9000, .0005, .03), m.hit(380, 160, .08, .05) * .8), w, g, .1)
def laugh(w, g=.045, f=392):
    for k in range(5): m.add(MO.pluck(MO.NT(7 + 2 * k, f)), w + k * .11, g)
def cough(w, g=.08):
    for k in range(3): m.add(m.layer(m.noise(.16, 200, 2500, .005, .12), m.hit(180, 90, .1, .08) * .4), w + k * .3, g * (1 - k * .2))
def boing(w, g=.1):
    x = t(.7); s = np.sin(2 * np.pi * (150 + 90 * np.sin(x * 38) * np.exp(-x * 5)) * x) * np.exp(-x * 4.5); m.add(s, w, g)
def ratchet(w, n=8, g=.04):
    for k in range(n): m.add(m.noise(.02, 2500, 8000, .0005, .015), w + k * .07, g)
def glass(w, g=.08):
    for k, f in enumerate((3100, 4200, 5300, 2700)): m.add(m.tone(f, .5, .0005, .4), w + k * .02, g * .5)
    m.add(m.noise(.3, 3000, 10000, .001, .25), w, g)
def _lento(n, hz, seed):   # modulación aleatoria SUAVE (sin ritmo fijo): ruido filtrado muy por debajo de 1 Hz…hz
    r = np.random.default_rng(seed).standard_normal(n // 400 + 4); x = np.interp(np.arange(n) / 400, np.arange(len(r)), r)
    k = max(1, int(SR / hz / 400)) * 400; x = np.convolve(x, np.ones(k) / k, 'same'); return x / (np.abs(x).max() + 1e-9)
def engine(a, b, g=.05, f=38):
    # v12 (el usuario: «el sonido de cuando avanzan los tanques es como tuctuctuc, molesta»): fuera la onda cuadrada a 19 Hz y el
    # trémolo a 7 Hz que hacían el «tuc-tuc». Ahora: retumbo grave continuo (ruido 35–220 Hz + fundamental suave) que respira despacio.
    n = int((b - a) * SR); x = np.arange(n) / SR; md = _lento(n, 1.5, int(a * 100))
    s = m.band(rng.standard_normal(n), 35, 220) * 3.0 + .5 * np.sin(2 * np.pi * f * x + .8 * np.sin(2 * np.pi * .4 * x)) + .2 * np.sin(2 * np.pi * f * 2 * x)
    s = s * (1 + .15 * md) * np.clip(x / .8, 0, 1) * np.clip((b - a - x) / .5, 0, 1); m.add(s, a, g)
def tracks(a, b, every=.18, g=.03):
    # v12: sin golpecitos periódicos. Las cadenas son un traqueteo metálico continuo, bajo y apagado (300–1100 Hz), con
    # variaciones lentas al azar; el ritmo regular de clics era lo que molestaba.
    n = int((b - a) * SR); x = np.arange(n) / SR; md = .6 + .4 * _lento(n, 3, int(b * 100))
    s = m.band(rng.standard_normal(n), 300, 1100) * md * np.clip(x / .6, 0, 1) * np.clip((b - a - x) / .4, 0, 1); m.add(s, a, g * .5)
# ---------- música y ambiente ----------
E0, E1 = T0[6], T0[10]                                  # el enemigo: música sin melodía, más tensa
B0, B1 = T0[11], T0[13]                                 # baño
MO.optA(m, 0, E0, .9); MO.optA(m, E0, E1, .65, mel=False); MO.optA(m, E1, V.T_BOOM - .95, .8, mel=False)
MO.optA(m, V.T_BOOM + V.T_ASOMA + 1.2, CUT, .9)
m.amb(m.bed_noise(120, 1300, .5, .2), 0, B0, .014); m.amb(m.bed_noise(120, 1300, .5, .2), B1, CUT, .014)   # viento del desierto
m.amb(m.bed_noise(200, 900, .2, .1), B0, B1, .006)                                                            # el baño (silencio de casa)
# saltos: cada vez que alguien aterriza (air > .05 → 0) en los fotogramas del render
prev = {}
for f in FR:
    tt = int(f['name'][2:]) / 30
    for c in f.get('chars', []):
        k = c.get('id', c.get('who')); a = c.get('air', 0) or 0
        if prev.get(k, 0) > .05 and a <= .02 and not (B0 <= tt < B1): hop(tt, .07 if k in ('bl', 'sx') else .04)
        prev[k] = a
# v16 gancho: cae del cielo encima de la mina y las demás brotan de la arena una tras otra
m.whoosh(max(.02, V.T_CAIDA - .36), .12, .36); boom(V.T_CAIDA, .30); thud(V.T_CAIDA, .30); clank(V.T_CAIDA + .02, .12); debris(V.T_CAIDA, .05)
# v17: segundo salto, más fuerte, con la cámara pegada a la mina: silbido, CLONC metálico hueco y tuercas que caen
def clonc(w, g=.3): m.add(m.layer(m.tone(212, .9, .0008, .32), m.tone(347, .7, .0008, .22) * .6, m.tone(561, .4, .0008, .12) * .4, m.noise(.05, 900, 6000, .0005, .03) * .8), w, g)
clonc(V.T_CAIDA, .20); m.whoosh(V.SEQ0[0][0] + .04, .10, .30); m.whoosh(V.T_CLIC - .34, .13, .34); boom(V.T_CLIC, .34); thud(V.T_CLIC, .34); clonc(V.T_CLIC, .34); click(V.T_CLIC + .16, .10); debris(V.T_CLIC, .05)
for _k in range(9): hop(V.R0 + .98 + _k * .19, .05); hop(V.R0 + 1.18 + _k * .2, .045)   # los compañeros salen corriendo
for _k, _t in V.POP: hop(V.T_CAIDA + _t, .11); clank(V.T_CAIDA + _t + .03, .045)
# el letrero brota de la arena y el comandante cae en su escotilla; las cajas del final caen con ellos
m.whoosh(V.T_LET - .05, .07, .35); thud(V.T_LET + .30, .22); boing(V.T_LET + .32, .06)
_s = T0[9] + V.T_SUBE; m.whoosh(_s - .5, .10, .5); thud(_s, .28); clank(_s + .02, .16); boing(_s + .05, .07)
_q = T0[16] + .42; m.whoosh(_q - .42, .12, .42); thud(_q, .32); clank(_q + .03, .08); hop(_q + .24, .10)
# frase 2: el sargento le pega un grito (y la gorra sale volando)
slap(tw(1, 'pega', d=T0[1] + .6), .3); m.whoosh(tw(1, 'pega', d=T0[1] + .6) + .2, .05, .35)
# frase 5: «¡Eh, bailarín!» — vítores y risas del campamento
laugh(T0[4] + .2); laugh(T0[4] + .9, .04, 440)
# frase 7: prismáticos y carcajada del comandante
click(T0[6] + .3, .08); laugh(tw(6, 'risa', d=T0[6] + 4.5), .05, 330); laugh(tw(6, 'risa', d=T0[6] + 4.5) + .7, .04, 294)
# frase 9: pisan una… nada; pisan otra… nada
for w_ in ('una', 'otra'):
    x = tw(8, w_, d=None if False else T0[8] + 1.5); click(x, .1); thud(x + .03, .08)
for n_ in (0, 1):
    x = tw(8, 'nada', n_, d=T0[8] + 2.2 + n_); m.ding(x + .05, .025, 1568 if n_ == 0 else 1760)
# frase 10: el tanque arranca y avanza
engine(T0[9] - .3, T0[11], .05); m.add(m.noise(.6, 60, 900, .05, .4), V.T_GO - .7, .08); tracks(V.T_GO, T0[11]); tracks(T0[13], V.T_BOOM - .05)
# frase 11: «Verás:»
m.sting(T0[10] + .05, .05)
# frases 12–13: el baño — la pluma cae, el mini tanque de cuerda, la aguja y el cristal
m.whoosh(B0 + .02, .05, .5); m.add(m.noise(1.2, 2000, 7000, .3, .8), B0 + .5, .012)
ratchet(T0[12] + V.BT - .3, 10, .035)
TQ = T0[12] + 1.2 + V.BT;   # v17: pegado al golpe que se ve
 thud(TQ + .1, .2); clank(TQ + .12, .1); boing(TQ + .18, .07); glass(TQ + .3, .06)
# frases 14–15 · v16: EFECTO ESPECIAL por capas (todo pegado a los instantes de video85.py)
B_ = V.T_BOOM
def crece(a, b, lo, hi, g, k=2.2): n = int((b - a) * SR); x = np.arange(n) / n; m.add(m.band(rng.standard_normal(n), lo, hi) * x ** k * np.clip((1 - x) * 60, 0, 1), a, g)
def baja(w, f0, f1, d, dec, g): x = t(d); f = f1 + (f0 - f1) * np.exp(-x * 6); m.add(np.tanh(1.6 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-x / dec), w, g)
engine(T0[13], B_, .045); crece(B_ - 1.3, B_ - .05, 30, 140, .30); crece(B_ - .65, B_ - .04, 900, 5200, .05, 3)       # el suelo tiembla y la tierra se raja
for k in range(14): m.add(m.noise(.03, 1800, 6500, .0005, .02), B_ - 1.15 + 1.0 * (k / 14) ** .8, .015 + .002 * k, rng.uniform(-.5, .5))   # piedrecitas que saltan
click(B_ - .12, .16); m.add(m.tone(2637, .22, .001, .2), B_ - .30, .03)                                                        # clic de la mina
baja(B_, 95, 24, 2.6, 1.0, .75); boom(B_, .75); m.add(m.noise(2.6, 25, 260, .002, 1.5), B_ + .02, .40); m.add(m.echo(m.noise(.7, 120, 2200, .001, .45)), B_ + .03, .22); m.add(m.noise(.12, 1500, 9000, .0005, .08), B_, .28)
for k in range(26): m.add(m.layer(m.hit(rng.uniform(280, 900), 200, .09, .05), m.noise(.05, 1200, 6500, .001, .04)), B_ + .5 + 2.0 * (k / 26) ** 1.2 + rng.uniform(0, .05), .028 * (1 - k / 34), rng.uniform(-.7, .7))   # chapas que caen
m.whoosh(B_ + .62, .16, .5); m.whoosh(B_ + 1.35, .06, .5)                                                                      # el soldado pasa pegado a la cámara; el comandante cae
thud(B_ + V.T_AIRE, .60); boom(B_ + V.T_AIRE, .30); clank(B_ + V.T_AIRE + .03, .22); clank(B_ + V.T_AIRE + .14, .12); clank(B_ + 1.32, .14)   # el tanque cae a plomo
thud(B_ + V.T_CAE, .20); boing(B_ + V.T_CAE + .03, .10); clank(B_ + V.T_CAE + .10, .10)                                        # cae dentro de la escotilla
cough(B_ + V.T_ASOMA + .60, .13); cough(B_ + V.T_ASOMA + 1.35, .13); hop(B_ + V.T_ASOMA + .95, .16); boing(B_ + V.T_ASOMA + .96, .05)
m.add(m.noise(1.3, 2500, 8000, .15, .8), B_ + V.T_ASOMA + 1.0, .020)                                                            # siseo de la gorra
# frase 17: los tanques revientan uno a uno; los nuestros se ríen
engine(T0[16], T0[16] + 4.0, .02, 34)
for z, x0, tb, v in V.XT:
    w_ = V.R16 + tb
    if w_ < CUT - .3: boom(w_, .50); baja(w_, 90, 26, 1.8, .7, .32); debris(w_, .06); thud(w_ + .85, .22); clank(w_ + .87, .08); laugh(w_ + .35, .035, 392 + 30 * rng.random())
# ---------- mezcla con la voz ----------
a, sr = sf.read(VOZF); a = a if a.ndim == 1 else a.mean(1)
if sr != SR: a = np.interp(np.arange(int(len(a) * SR / sr)) / SR, np.arange(len(a)) / sr, a)
nar = np.zeros(m.N); nar[:min(m.N, len(a))] = a[:m.N]
kk = int(.2 * SR); env = np.convolve(np.abs(nar), np.ones(kk) / kk, 'same'); env = np.clip(env / (np.percentile(env[env > 1e-4], 90) + 1e-9), 0, 1)
vr = np.sqrt(np.mean(nar[env > .3] ** 2))
rms = lambda x: np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-6] ** 2))
bed = m.bed / rms(m.bed) * vr * .25; bed *= (1 - .3 * env)[:, None]
fx = m.fx / (np.abs(m.fx).max() + 1e-9) * .6
mix = bed + fx; mix[:, 0] += nar * .95; mix[:, 1] += nar * .95
fo = int(.25 * SR); ci = int(CUT * SR); mix[ci - fo:ci] *= np.linspace(1, 0, fo)[:, None]; mix[ci:] = 0; mix = mix[:int(TOTAL * SR)]; g = .92 / np.abs(mix).max(); mix *= g
if os.environ.get('SINVOZ'):  # mismo nivel de música y efectos, sin voz ni agachado (para poner luego la voz de ElevenLabs)
    mix = (m.bed / rms(m.bed) * vr * .25 + fx)[:int(TOTAL * SR)] * g; mix[ci - fo:ci] *= np.linspace(1, 0, fo)[:, None]; mix[ci:] = 0
with wave.open(OUTF, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('audio', round(TOTAL, 2), 's')
