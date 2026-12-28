#!/usr/bin/env python3
"""voz102_encima.py → coloca la voz de ElevenLabs sobre el vídeo YA pintado, sin tocar la animación (el usuario: «no edites nada visualmente»). Pausas a medida y volumen igualado.
Antes: python3 video102.py words > W.json; alinear_voz.py ../audio/voz102_original.mp3 W.json ../audio/voz102_alineada.json
Sale: ../audio/voz102.wav y voz102_subs.json (palabras para los subtítulos y la mezcla). OJO: no se llama voz102.json a propósito, porque ese recolocaría toda la animación."""
import json, os, re, subprocess, sys, wave
import numpy as np
from scipy.optimize import minimize
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000; TOT = 2069 / 30
W = json.loads(subprocess.run([sys.executable, H + "/video102.py", "words"], capture_output=True, check=True, text=True, env=dict(os.environ, SINSUBS="1")).stdout); A = json.load(open(H + "/../audio/voz102_alineada.json")); T = A["trozos"]; P = A["pal"]; n = len(T); assert [w[2] for w in W] == [p[2] for p in P]
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", H + "/../audio/voz102_original.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(np.float64)
d = np.array([t["t1"] - t["t0"] for t in T]); o = np.array([np.median([W[k][0] - (P[k][0] - t["t0"]) for k in range(t["i0"], t["i1"])]) * .5 + W[t["i0"]][0] * .5 for t in T])
# hueco mínimo y hueco ideal antes de cada trozo: coma, puntos suspensivos, frase nueva
HU = [(0, 0)]
for q in range(1, n):
    w = W[T[q]["i0"] - 1]; nueva = W[T[q]["i0"]][3] != w[3]; HU.append((.17, .26) if nueva else (.15, .24) if re.search(r"[….:?!»]$", w[2]) else (.09, .13))
HU = np.array(HU); LIBRE = np.array([W[T[q]['i0'] - 1][2] in ('papeles.', 'Pero…', 'qué?', 'cárcel,') for q in range(1, n)])      # aquí el silencio es del dibujo (¿para qué?, el mordisco): puede ser largo
G = lambda s: np.diff(s) - d[:-1]; f = lambda s: ((s - o) ** 2 + 6 * (s - o) ** 4).sum() + .5 * ((G(s) - HU[1:, 1]).clip(max=0) ** 2).sum() + .8 * (((G(s) - .42).clip(min=0) * ~LIBRE) ** 2).sum()
R = minimize(f, np.maximum.accumulate(o), method="SLSQP", constraints=[dict(type="ineq", fun=lambda s: np.diff(s) - d[:-1] - HU[1:, 0]), dict(type="ineq", fun=lambda s: s[0] - .06), dict(type="ineq", fun=lambda s: TOT - .30 - s[-1] - d[-1])], options=dict(maxiter=400)); s = R.x; assert R.success
h = SR // 100
def niv(x): e = (x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1); return 10 * np.log10(e[e > e.max() * .01].mean())
L = np.array([niv(a[int(t["t0"] * SR):int(t["t1"] * SR)]) for t in T]); M = np.median(L); g = np.clip(.65 * (M - L), -4, 4); v = np.zeros(int(TOT * SR)); fd = int(.008 * SR); J = []
for q, t in enumerate(T):
    pre = min(.05, (t["t0"] - T[q - 1]["t1"]) / 2) if q else 0; pos = min(.06, (T[q + 1]["t0"] - t["t1"]) / 2) if q + 1 < n else .12; x = a[int((t["t0"] - pre) * SR):int((t["t1"] + pos) * SR)].copy() * 10 ** (g[q] / 20); x[:fd] *= np.linspace(0, 1, fd); x[-fd:] *= np.linspace(1, 0, fd); i = max(0, int((s[q] - pre) * SR)); v[i:i + len(x)] += x[:len(v) - i]
    J += [[round(float(p[0] - t["t0"] + s[q]), 3), round(float(p[1] - t["t0"] + s[q]), 3), p[2], p[3]] for p in P[t["i0"]:t["i1"]]]
v *= .9 / np.abs(v).max(); json.dump(J, open(H + "/voz102_subs.json", "w"), ensure_ascii=False)
with wave.open(H + "/../audio/voz102.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((v * 32767).astype(np.int16).tobytes())
D = np.array([x[0] - y[0] for x, y in zip(J, W)]); print("volumen: de", round(L.max() - L.min(), 1), "a", round((L + g).max() - (L + g).min(), 1), "dB · palabra respecto al dibujo: media", round(np.abs(D).mean(), 2), "peor", round(np.abs(D).max(), 2), J[int(np.abs(D).argmax())][2])
print("pausas:", " ".join(f"{W[T[q]['i0'] - 1][2]}|{W[T[q]['i0']][2]} {s[q] - s[q - 1] - d[q - 1]:.2f}" for q in range(1, n))); print("mueve:", " ".join(f"{q}:{D[t['i0']]:+.2f}" for q, t in enumerate(T))); print("acaba", J[-1])
