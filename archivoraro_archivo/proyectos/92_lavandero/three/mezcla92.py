#!/usr/bin/env python3
"""mezcla92.py TALLER → junta TALLER/voz.wav con TALLER/V.wav (música y efectos) en TALLER/VOZ.wav. Los efectos se apartan de la voz y vuelven en los huecos."""
import subprocess, sys, wave, numpy as np
W = sys.argv[1]
def lee(p, c): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", str(c), "-ar", "48000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, c).astype(float)
SR = 48000; v = lee(W + "/voz.wav", 1); f = lee(W + "/V.wav", 2); n = len(f); v = np.pad(v[:n, 0], (0, max(0, n - len(v)))); h = 480; m = n // h
e = np.sqrt((v[:m * h].reshape(m, h) ** 2).mean(1)); on = (e > e.max() * .03).astype(float)
for k in range(1, 9): on[:-k] = np.maximum(on[:-k], (e[k:] > e.max() * .03))      # baja 80 ms antes de que hable
g = np.zeros(m); x = 0
for k in range(m): x += (on[k] - x) * (.22 if on[k] > x else .07); g[k] = x
G = np.interp(np.arange(n), np.arange(m) * h, 1 - .64 * g)                         # −9 dB bajo la voz
rv = np.sqrt((v[np.abs(v) > .01] ** 2).mean()); v = np.tanh(v / rv * .17 * 1.05) / 1.05
o = f * .62 * G[:, None] + v[:, None]; pk = np.abs(o).max(); o = np.tanh(o * 1.02) if pk > .98 else o
with wave.open(W + "/VOZ.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(o, -1, 1) * 32767).astype(np.int16).tobytes())
q = lambda s, i: 20 * np.log10(np.sqrt((s[i * SR:(i + 1) * SR] ** 2).mean()) + 1e-9); F = (f * .62 * G[:, None]).mean(1)
print("voz − efectos por segundo:", " ".join(f"{q(v, i) - q(F, i):+.0f}" for i in range(n // SR)))
