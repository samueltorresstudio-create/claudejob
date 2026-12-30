# alinear84.py: sin Whisper (huggingface bloqueado en la nube). Alinea el guion con la voz usando las pausas:
# detecta silencios, los casa (DP monótona) con huecos entre palabras (mejor si hay puntuación) y reparte cada
# tramo hablado entre sus palabras por sílabas. → audio/words84.json [[t0,t1,palabra,linea],...]
import re, json, sys, numpy as np, soundfile as sf
HERE = '/home/user/claudejob/archivoraro_archivo/proyectos/84_helado'
G = open('/home/user/claudejob/archivoraro_archivo/textos/guion_84_helado.txt').read()
L = G.split('PARA ELEVENLABS (v2):')[1].split('RESUMEN')[0].strip().split('\n')
L = [re.sub(r'\[[a-z ]+\]\s*', '', l).strip() for l in L if l.strip()]
WS = [(li, w) for li, l in enumerate(L) for w in l.split()]
def syl(w):
    w = re.sub(r'[^a-záéíóúüñ]', '', w.lower())
    return max(1, len(re.findall(r'[aeiouáéíóúü]+', w))) + .15 * len(w) / 4
S = np.array([syl(w) for _, w in WS]); C = np.concatenate([[0], np.cumsum(S)])
def strength(i):           # hueco tras la palabra i
    w = WS[i][1]
    if WS[i][0] != WS[i + 1][0] if i + 1 < len(WS) else True: return 0.0
    if re.search(r'(…|\.|\?|!|»|:)$', w): return .2
    if w.endswith(','): return .5
    return 3.0
a, sr = sf.read(HERE + '/audio/voz84.wav'); h = int(.01 * sr); n = len(a) // h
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
speech = (tend - t0) - sum(b - a_ for a_, b in P)
# tiempo hablado acumulado al inicio de cada pausa
ST = []; acc = 0; last = t0
for a_, b in P: acc += a_ - last; ST.append(acc); last = b
rate = C[-1] / speech; K = len(P)
# DP por tramos: el tramo k lleva las palabras wi[k]..wi[k+1]-1; coste = ritmo raro (log) + hueco sin puntuación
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
# tramos: [inicio, fin] de voz entre pausas → palabras
out = []
for si, (s0, s1) in enumerate(spans):
    ws = list(range(wi[si], wi[si + 1])); tot = sum(S[j] for j in ws); t = s0
    for j in ws:
        d = (s1 - s0) * S[j] / tot; out.append([round(t, 3), round(t + d, 3), WS[j][1], WS[j][0]]); t += d
json.dump(out, open(HERE + '/audio/words84.json', 'w'), ensure_ascii=False)
for si, (s0, s1) in enumerate(spans):
    print(f'{s0:6.2f}-{s1:6.2f}', ' '.join(WS[j][1] for j in range(wi[si], wi[si + 1])))
print('lineas:'); [print(li, next(w[0] for w in out if w[3] == li), [w[1] for w in out if w[3] == li][-1], l[:40]) for li, l in enumerate(L)]
