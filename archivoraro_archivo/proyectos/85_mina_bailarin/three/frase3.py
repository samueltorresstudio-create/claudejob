# frase3.py [FRASE_NUEVA.wav] — v18: cambia «Yo no peso lo suficiente» por «Tranquilo, sargento… a mí no me hace nada» (sin destripar la respuesta).
# Sin argumento deja el hueco en silencio con palabras estimadas; con el WAV (SOLO la frase entre comillas, ya recortada) la mete en el hueco.
# Todo lo que va detrás se retrasa HUECO segundos. Parte siempre de los archivos *_v17.
import sys, json, numpy as np, soundfile as sf
A = '../audio/'; HUECO = 1.0; Q0, Y0 = 9.94, 11.46            # inicio de la frase vieja y de «y salta» en la v17
a, sr = sf.read(A + 'voz85_v17.wav'); a = a if a.ndim == 1 else a.mean(1)
def valle(t0, t1):   # el punto más callado
    n = int(.02 * sr); k = [np.sqrt((a[i:i + n] ** 2).mean()) for i in range(int(t0 * sr), int(t1 * sr), n // 2)]; j = int(np.argmin(k)); print('corte', round(t0 + j * .01, 2), round(20 * np.log10(k[j] + 1e-9), 1), 'dB'); return int(t0 * sr) + j * n // 2
c0, c1 = valle(9.55, 9.9), valle(11.05, 11.42); f = int(.012 * sr); pre, post = a[:c0].copy(), a[c1:].copy(); pre[-f:] *= np.linspace(1, 0, f); post[:f] *= np.linspace(0, 1, f)
hueco = np.zeros(int(round((c1 - c0) + HUECO * sr)))
NW = [('«Tranquilo,', .0, .52), ('sargento…', .56, 1.04), ('a', 1.26, 1.34), ('mí', 1.34, 1.50), ('no', 1.50, 1.62), ('me', 1.62, 1.74), ('hace', 1.74, 1.88), ('nada»…', 1.88, 2.10)]
if len(sys.argv) > 1:
    q, s2 = sf.read(sys.argv[1]); q = q if q.ndim == 1 else q.mean(1)
    if s2 != sr: q = np.interp(np.arange(int(len(q) * sr / s2)) / sr, np.arange(len(q)) / s2, q)
    i0 = int(Q0 * sr) - c0; assert i0 + len(q) < len(hueco) - .12 * sr, f'no cabe: {len(q) / sr:.2f} s'
    r = lambda x: np.sqrt((x[np.abs(x) > .02] ** 2).mean()); q = q * r(a[int(7.6 * sr):int(9.5 * sr)]) / r(q); hueco[i0:i0 + len(q)] += q; k = len(q) / sr / 2.10; NW = [(w, x * k, y * k) for w, x, y in NW]
sf.write(A + 'voz85.wav', np.concatenate([pre, hueco, post]), sr)
W = json.load(open(A + 'words85_v17.json')); O = []
for w in W:
    if Q0 - .05 < w[0] < Y0 - .05:
        if w[2] == '«Yo': O += [[round(Q0 + x, 2), round(Q0 + y, 2), t, 2] for t, x, y in NW]
        continue
    d = HUECO if w[0] > Y0 - .05 else 0; O.append([round(w[0] + d, 2), round(w[1] + d, 2), w[2], w[3]])
json.dump(O, open(A + 'words85.json', 'w'), ensure_ascii=False)
D = [float(x) for x in open(A + 'durs_v17.txt').read().split(',')]; D[2] = round(D[2] + HUECO, 2); open(A + 'durs.txt', 'w').write(','.join(map(str, D)))
open(A + 'boom.txt', 'w').write(' '.join(f'{float(x) + HUECO:.2f}' for x in open(A + 'boom_v17.txt').read().split()))
print('total', round(sum(D), 2), [w for w in O if w[3] == 2])
