# pausas85.py IN.wav OUT.wav — acorta a .27 s los silencios de más de .30 s (no toca los de antes de «¡BUM!»), con fundido corto. Sin tocar palabras.
import sys, numpy as np, soundfile as sf
a, sr = sf.read(sys.argv[1]); fr = int(.01 * sr); n = len(a) // fr; e = np.sqrt((a[:n * fr].reshape(n, fr) ** 2).mean(1)); q = e < 10 ** (-38 / 20)
NO = [54.03, 53.7, 67.57]; out = []; i0 = 0; k = 0; tot = 0; f = int(.008 * sr)
while k < n:
    if q[k]:
        j = k
        while j < n and q[j]: j += 1
        d = (j - k) * .01
        if d > .30 and k > 0 and j < n and not any(abs(j * .01 - x) < .12 for x in NO):
            c0 = int((k * .01 + .15) * sr); c1 = int((j * .01 - .12) * sr); s = a[i0:c0].copy(); s[-f:] = s[-f:] * np.linspace(1, 0, f) + a[c1 - f:c1] * np.linspace(0, 1, f); out.append(s); i0 = c1; tot += (c1 - c0) / sr
        k = j
    else: k += 1
out.append(a[i0:]); sf.write(sys.argv[2], np.concatenate(out), sr); print('recortado', round(tot, 2), 's; queda', round(sum(map(len, out)) / sr, 2))
