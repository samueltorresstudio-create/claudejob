#!/usr/bin/env python3
"""voz102.py → voz con las pausas a medida y el volumen igualado; el vídeo se recoloca solo (voz102.json). El tono y la velocidad de la voz no se tocan.
Antes: python3 video102.py words > W.json; alinear_voz.py ../audio/voz102_original.mp3 W.json ../audio/voz102_alineada.json. (Para ponerla encima sin mover la animación: voz102_encima.py; al usuario le sonaron mal esas pausas.)"""
import json, os, re, subprocess, wave
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000; INI = .10
A = json.load(open(H + "/../audio/voz102_alineada.json")); T = A["trozos"]; P = A["pal"]; n = len(T)
PAUSA = {("país…", "un"): .40, ("metro.", "La"): .32, ("camina?»", "Así"): .32, ("otro.", "«¿Motivo"): .32, ("risa:", "«¿Que"): .26, ("país…", "camina?»"): .14, ("noche…", "y"): .46, ("papeles.", "Pero…"): .34, ("Pero…", "¿para"): .30, ("qué?", "Trescientas"): .40, ("cárcel,", "y"): .80, ("país…", "donde"): .32, ("nada.", "Lo"): .48, ("cárcel…", "sacó"): .38, ("plato.", "Y"): .30, ("salir…", "hacia"): .36}      # largas solo donde hay acción o remate; «cárcel, | y» = el mordisco se ve en silencio
FRASE, PUNTOS, COMA = .24, .18, .13
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", H + "/../audio/voz102_original.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(np.float64)
h = SR // 100
def niv(x): e = (x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1); return 10 * np.log10(e[e > e.max() * .01].mean())
L = np.array([niv(a[int(t["t0"] * SR):int(t["t1"] * SR)]) for t in T]); g = np.clip(.65 * (np.median(L) - L), -4, 4); fd = int(.008 * SR); J = []; X = []; s = INI; txt = []
for q, t in enumerate(T):
    r = t["t0"] - T[q - 1]["t1"] if q else 0
    if q:
        k = (P[t["i0"] - 1][2], P[t["i0"]][2]); p = PAUSA.get(k) or (FRASE if P[t["i0"]][3] != P[t["i0"] - 1][3] else PUNTOS if re.search(r"[….:?!»]$", k[0]) else min(COMA, r)); s += p; txt.append(f"{k[0]}|{k[1]} {r:.2f}→{p:.2f}")
    pre = min(.05, r / 2, p / 2) if q else 0; pos = min(.06, (T[q + 1]["t0"] - t["t1"]) / 2) if q + 1 < n else .12; x = a[int((t["t0"] - pre) * SR):int((t["t1"] + pos) * SR)].copy() * 10 ** (g[q] / 20); x[:fd] *= np.linspace(0, 1, fd); x[-fd:] *= np.linspace(1, 0, fd); X.append((s - pre, x))
    J += [[round(b - t["t0"] + s, 3), round(c - t["t0"] + s, 3), w, l] for b, c, w, l in P[t["i0"]:t["i1"]]]; s += t["t1"] - t["t0"]
v = np.zeros(int((s + .4) * SR))
for t0, x in X: i = int(t0 * SR); v[i:i + len(x)] += x
v *= .9 / np.abs(v).max(); json.dump(J, open(H + "/voz102.json", "w"), ensure_ascii=False)
with wave.open(H + "/../audio/voz102.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((v * 32767).astype(np.int16).tobytes())
print(" · ".join(txt)); print("de", round(A["dur"], 1), "a", round(J[-1][1], 2), "s · volumen de", round(L.max() - L.min(), 1), "a", round((L + g).max() - (L + g).min(), 1), "dB")
