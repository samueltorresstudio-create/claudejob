# frase3.py — v18: sustituye «Yo no peso lo suficiente… y salta a la siguiente» por la toma nueva de ElevenLabs
# («Tranquilo, sargento… a mí no me hace nada… y salta a la siguiente»), con las pausas ajustadas. Parte siempre de los archivos *_v17.
import json, subprocess, numpy as np, soundfile as sf
A = '../audio/'; HUECO = 1.4                                  # lo que crece la frase (42 fotogramas)
a, sr = sf.read(A + 'voz85_v17.wav'); a = a if a.ndim == 1 else a.mean(1)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', A + 'frase3_elevenlabs_v18.mp3', '-ac', '1', '-ar', str(sr), '/tmp/claude-0/s/076612206983/scratchpad/f3/q.wav'], check=True); q, _ = sf.read('/tmp/claude-0/s/076612206983/scratchpad/f3/q.wav')
# trozos de la toma nueva (inicio, fin) y dónde van: pausas «dice» .28 · «sargento…» .30 · «nada…» .34 · «siguiente.» .31
TR = [(.07, 1.50, 9.93), (1.85, 2.92, 11.59), (3.34, 4.55, 12.93)]
f = int(.015 * sr); out = np.zeros(len(a) + int(HUECO * sr)); c0 = int(9.80 * sr); c1 = int(12.75 * sr); g = 10 ** (.4 / 20)
fin = lambda s: s * np.concatenate([np.linspace(0, 1, f), np.ones(len(s) - 2 * f), np.linspace(1, 0, f)])
pre = a[:c0].copy(); pre[-f:] *= np.linspace(1, 0, f); out[:c0] = pre
post = a[c1:].copy(); post[:f] *= np.linspace(0, 1, f); k = c1 + int(HUECO * sr); out[k:k + len(post)] = post
for x, y, t in TR: s = fin(q[int(x * sr):int(y * sr)]) * g; i = int(t * sr); out[i:i + len(s)] += s
sf.write(A + 'voz85.wav', out, sr)
NW = [('«Tranquilo,', .09, .56, 0), ('sargento…', .80, 1.46, 0), ('a', 1.88, 1.98, 1), ('mí', 1.98, 2.12, 1), ('no', 2.12, 2.26, 1), ('me', 2.26, 2.36, 1), ('hace', 2.36, 2.50, 1), ('nada»…', 2.50, 2.88, 1),
      ('y', 3.37, 3.46, 2), ('salta', 3.46, 3.82, 2), ('a', 3.82, 3.94, 2), ('la', 3.94, 3.98, 2), ('siguiente.', 3.98, 4.49, 2)]
W = json.load(open(A + 'words85_v17.json')); O = [w for w in W if w[0] < 9.9]
O += [[round(x - TR[k][0] + TR[k][2], 2), round(y - TR[k][0] + TR[k][2], 2), t, 2] for t, x, y, k in NW]
O += [[round(w[0] + HUECO, 2), round(w[1] + HUECO, 2), w[2], w[3]] for w in W if w[3] > 2]
json.dump(O, open(A + 'words85.json', 'w'), ensure_ascii=False)
D = [float(x) for x in open(A + 'durs_v17.txt').read().split(',')]; D[2] = round(D[2] + HUECO, 2); open(A + 'durs.txt', 'w').write(','.join(map(str, D)))
open(A + 'boom.txt', 'w').write(' '.join(f'{float(x) + HUECO:.2f}' for x in open(A + 'boom_v17.txt').read().split()))
print('total', round(sum(D), 2), len(W), len(O), [w for w in O if w[3] == 2])
