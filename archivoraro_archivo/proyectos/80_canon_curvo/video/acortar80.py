# 80 v3 (05-12, «dura 1:24 y dije entre 60 y 70 s»): acorta la voz del usuario sin cortar ninguna frase.
# 1) encoge los silencios (dentro de una frase a .14 s, entre planos a .20 s); 2) acelera la voz con rubberband (mismo tono).
# Escribe voz80_corta.wav, voz80_words.json (palabras en el tiempo nuevo) y tmap80.js: para cada plano, tabla tiempo nuevo → tiempo
# viejo (las escenas siguen programadas en el tiempo largo; así cada acción cae en su palabra).
import json, subprocess, os, numpy as np, soundfile as sf
from scipy.interpolate import PchipInterpolator
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
SR = 44100; TARGET = float(os.environ.get('TARGET', 67.0)); KEEP_IN, KEEP_CUT = .14, .20
W = json.load(open('voz80_words_largo.json'))
CUTS = [0, 7, 12, 21, 30, 41, 47, 56, 60, 73, 82, 94, 103, 112, 121, 125, 131, 142, 151, 158, 170, 176, 182, 189, 196, 206, 209, 215, 225, 236, 241, 249, 253, 259]
OLD_TOTAL = 84.0
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'voz80.mp3', '-ac', '1', '-ar', str(SR), '/tmp/_v80.wav'], check=True)
x, _ = sf.read('/tmp/_v80.wav'); n = len(x)
fr = int(.01 * SR); rms = np.sqrt(np.convolve(x ** 2, np.ones(fr) / fr, 'same'))
sil = rms < rms.max() * 10 ** (-36 / 20)
# tramos de silencio de al menos .2 s (en muestras)
runs = []; i = 0
while i < n:
    if sil[i]:
        j = i
        while j < n and sil[j]: j += 1
        if j - i >= .2 * SR: runs.append((i, j))
        i = j
    else: i += 1
cut_t = [W[c][0] for c in CUTS[1:]]
keep = []; prev = 0
for a, b in runs:
    if a == 0 or b >= n: continue
    boundary = any(a / SR - .05 <= c <= b / SR + .05 for c in cut_t)
    k = int((KEEP_CUT if boundary else KEEP_IN) * SR)
    if b - a <= k: continue
    keep.append((prev, a + k // 2)); prev = b - k // 2
keep.append((prev, n))
# mapa viejo → tras quitar silencios
ko = [0.0]; kn = [0.0]; acc = 0
for a, b in keep:
    ko += [a / SR, b / SR]; kn += [acc / SR, (acc + b - a) / SR]; acc += b - a
ko, kn = np.array(ko[1:]), np.array(kn[1:])
A = lambda t: np.interp(t, ko, kn)
xf = int(.008 * SR); parts = []
for a, b in keep:
    s = x[a:b].copy(); s[:xf] *= np.linspace(0, 1, xf); s[-xf:] *= np.linspace(1, 0, xf); parts.append(s)
y = np.concatenate(parts); sf.write('/tmp/_v80c.wav', y, SR)
last_end = A(W[-1][1]); SP = round(float(last_end / (TARGET - 1.0 - .02)), 4)   # el vídeo acaba 1 s después de la última palabra
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '/tmp/_v80c.wav', '-af', f'rubberband=tempo={SP}:transients=mixed:formant=preserved', '-ar', str(SR), 'voz80_corta.wav'], check=True)
M = lambda t: A(t) / SP
print('silencios quitados', round(n / SR - len(y) / SR, 2), 's | velocidad', SP, '| nueva', round(sf.info('voz80_corta.wav').duration, 2), 's')
W2 = [[round(float(M(a)), 3), round(float(M(b)), 3), w] for a, b, w in W]
json.dump(W2, open('voz80_words.json', 'w'), ensure_ascii=False)
NEW_TOTAL = round(float(M(W[-1][1])) + 1.0, 2)
# tablas por plano: tiempo nuevo (relativo al plano) → viejo; nudos en el inicio, en cada palabra y al final
ostart = [0.0] + [round(W[i][0] - .08, 2) for i in CUTS[1:]]; oend = ostart[1:] + [OLD_TOTAL]
nstart = [0.0] + [round(W2[i][0] - .08, 2) for i in CUTS[1:]]; nend = nstart[1:] + [NEW_TOTAL]
TM = {}
for k, i0 in enumerate(CUTS):
    i1 = CUTS[k + 1] if k + 1 < len(CUTS) else len(W)
    Do, Dn = oend[k] - ostart[k], nend[k] - nstart[k]
    pts = [(0.0, 0.0)] + [(W2[i][0] - nstart[k], W[i][0] - ostart[k]) for i in range(i0, i1)] + [(W2[i1 - 1][1] - nstart[k], W[i1 - 1][1] - ostart[k]), (Dn, Do)]
    pts = sorted(set((round(a, 3), round(b, 3)) for a, b in pts if 0 <= a <= Dn + 1e-6))
    xs, ys = [], []
    for a, b in pts:
        if xs and (a <= xs[-1] + .02 or b <= ys[-1]): continue
        xs.append(a); ys.append(min(b, Do))
    if xs[-1] < Dn - 1e-6: xs.append(Dn); ys.append(Do)
    f = PchipInterpolator(xs, ys); g = np.arange(0, Dn + 1 / 60, 1 / 60)
    TM['p%02d' % (k + 1)] = {'o0': ostart[k], 'Do': round(Do, 3), 'dt': 1 / 60, 'v': [round(float(v), 4) for v in np.clip(f(np.minimum(g, Dn)), 0, Do - .001)]}
open('tmap80.js', 'w').write('window.TMAP=' + json.dumps(TM) + ';\n')
json.dump({'old': list(zip(ostart, oend)), 'new': list(zip(nstart, nend)), 'total': NEW_TOTAL, 'sp': SP}, open('tmap80.json', 'w'))
print('total nuevo', NEW_TOTAL)
