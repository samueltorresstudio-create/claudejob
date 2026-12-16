# alinear86.py: (sin Whisper: huggingface bloqueado en la nube; copia de alinear84.py) alinea el guion con la voz de ElevenLabs
# por las pausas: detecta silencios, los casa (DP) con huecos entre palabras (mejor con puntuación) y reparte cada tramo por sílabas.
#   python3 alinear86.py → audio/words86_voz.json [[t0,t1,palabra,linea],...] (tiempos de la voz ORIGINAL)
import re, json, sys, os, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.dirname(os.path.abspath(__file__)) + '/..'
import video86 as V
L = list(V.FR)
WS = [(li, w) for li, l in enumerate(L) for w in l.split()]
def syl(w):
    w = re.sub(r'[^a-záéíóúüñ]', '', w.lower())
    return max(1, len(re.findall(r'[aeiouáéíóúü]+', w))) + .15 * len(w) / 4
S = np.array([syl(w) for _, w in WS]); C = np.concatenate([[0], np.cumsum(S)])
def strength(i):           # coste de una pausa tras la palabra i (0 = fin de frase, ideal)
    w = WS[i][1]
    if i + 1 >= len(WS) or WS[i][0] != WS[i + 1][0]: return 0.0
    if re.search(r'(…|\.|\?|!|»|:)$', w): return .2
    if w.endswith(','): return .5
    return 8.0
a, sr = sf.read(HERE + '/audio/voz86.wav'); h = int(.01 * sr); n = len(a) // h
db = 20 * np.log10(np.array([np.sqrt(np.mean(a[i*h:(i+1)*h]**2)) for i in range(n)]) + 1e-9); sil = db < db.max() - 38
P = []; i = 0
while i < n:
    if sil[i]:
        j = i
        while j < n and sil[j]: j += 1
        if j - i >= 15: P.append((i / 100, j / 100))
        i = j
    else: i += 1
t0 = P[0][1] if P[0][0] == 0 else 0; tend = P[-1][0] if P[-1][1] >= n / 100 - .02 else n / 100
P = [p for p in P if p[0] > t0 and p[1] < tend]
speech = (tend - t0) - sum(b - a_ for a_, b in P); rate = C[-1] / speech; K = len(P)
bounds = [t0] + [x for p in P for x in p] + [tend]
spans = [(bounds[2 * i], bounds[2 * i + 1]) for i in range(K + 1)]
NW = len(WS); INF = 1e18; NS = len(spans)
D = np.full((NS + 1, NW + 1), INF); B = np.zeros((NS + 1, NW + 1), int); D[0, 0] = 0
for k in range(NS):
    dur = spans[k][1] - spans[k][0]
    for i in range(NW):
        if D[k, i] >= INF: continue
        for j in range(i + 1, min(NW, i + 25) + 1):
            r = (C[j] - C[i]) / dur / rate
            c = 3 * np.log(r) ** 2 + (strength(j - 1) if j < NW else 0) * (1 if k < NS - 1 else 0)
            if D[k, i] + c < D[k + 1, j]: D[k + 1, j] = D[k, i] + c; B[k + 1, j] = i
wi = [NW]
for k in range(NS, 0, -1): wi.append(B[k, wi[-1]])
wi = wi[::-1]
out = []
for si, (s0, s1) in enumerate(spans):
    ws = list(range(wi[si], wi[si + 1])); tot = sum(S[j] for j in ws); t = s0
    for j in ws:
        d = (s1 - s0) * S[j] / tot; out.append([round(t, 3), round(t + d, 3), WS[j][1], WS[j][0]]); t += d
json.dump(out, open(HERE + '/audio/words86_voz.json', 'w'), ensure_ascii=False)
for si, (s0, s1) in enumerate(spans):
    print(f'{s0:6.2f}-{s1:6.2f}', ' '.join(WS[j][1] for j in range(wi[si], wi[si + 1])))
