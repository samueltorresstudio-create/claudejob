# recortar84.py: acorta las pausas de la voz (fluida, <70 s) y rehace los tiempos de las palabras.
# pausa dentro de frase → máx .20 s; entre frases → máx .30 s; «espera… espera…» → .42 s (suspense)
import json, numpy as np, soundfile as sf
H = '/home/user/claudejob/archivoraro_archivo/proyectos/84_helado/audio/'
a, sr = sf.read(H + 'voz84.wav'); W = json.load(open(H + 'words84.json'))
gaps = []
for i in range(len(W) - 1):
    g0, g1 = W[i][1], W[i + 1][0]
    if g1 - g0 > .12:
        mx = (.27 if W[i][2][-1] in '.?…»!:' else .20) if W[i][3] == W[i + 1][3] else .32
        if W[i][2] == 'espera…' and W[i+1][2] == 'espera…': mx = .42
        if W[i+1][2] == 'Verás:' or W[i][2] == 'Verás:': mx = .30
        gaps.append((g0, g1, min(g1 - g0, mx)))
lead = .12
segs = []; tmap = []; pos = max(0, W[0][0] - lead); out_t = 0
pieces = []
for g0, g1, keep in gaps:
    cut0 = g0 + keep / 2; cut1 = g1 - keep / 2
    pieces.append((pos, cut0)); pos = cut1
pieces.append((pos, min(len(a) / sr, W[-1][1] + .35)))
fade = int(.012 * sr); out = []; off = []
t = 0
for p0, p1 in pieces:
    s = a[int(p0 * sr):int(p1 * sr)].copy()
    s[:fade] *= np.linspace(0, 1, fade); s[-fade:] *= np.linspace(1, 0, fade)
    off.append((p0, p1, t)); out.append(s); t += len(s) / sr
v = np.concatenate(out); sf.write(H + 'voz84_recortada.wav', v, sr)
def mp(x):
    for p0, p1, t0 in off:
        if p0 - 1e-6 <= x <= p1 + 1e-6: return t0 + x - p0
    for p0, p1, t0 in off:     # dentro de un hueco recortado
        if x < p0: return t0
    return t
for w in W: w[0], w[1] = round(mp(w[0]), 3), round(mp(w[1]), 3)
json.dump(W, open(H + 'words84_recortada.json', 'w'), ensure_ascii=False)
print('voz', round(len(a)/sr, 2), '→', round(t, 2), 's')
for li in range(W[-1][3] + 1):
    ws = [w for w in W if w[3] == li]; print(li, ws[0][0], ws[-1][1], ' '.join(w[2] for w in ws)[:60])
