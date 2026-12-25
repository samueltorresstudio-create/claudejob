#!/usr/bin/env python3
"""voz91.py TALLER → recorta las pausas de la voz de ElevenLabs y saca los tiempos reales de cada palabra.
Entra: ../audio/voz91_original.mp3 y ../audio/palabras_whisper.json (faster-whisper «small», palabra a palabra). Sale: TALLER/voz.wav (48 kHz) y voz91.json ([[ini, fin, palabra, línea]…]), que lee video91.py."""
import json, os, re, subprocess, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); W = sys.argv[1]; SR = 48000
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", H + "/../audio/voz91_original.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout; a = np.frombuffer(raw, np.float32).astype(float)
G = open(H + "/../../../textos/guion_91_barbero.txt").read().split("PARA ELEVENLABS (v1):")[1].split("=====")[0].strip().split("\n")
G = [re.sub(r"\[[a-z ]+\]\s*", "", l).strip() for l in G if l.strip()]; PAL = [(w, l) for l, x in enumerate(G) for w in x.split()]
Q = json.load(open(H + "/../audio/palabras_whisper.json")); n = lambda s: re.sub(r"[^a-záéíóúñ]", "", s.lower())
assert len(Q) == len(PAL), (len(Q), len(PAL)); dif = [(p[0], q[2]) for p, q in zip(PAL, Q) if n(p[0]) != n(q[2])]; print("distintas:", dif)
# silencios de verdad (energía), no los de whisper
h = int(.01 * SR); m = len(a) // h; db = 20 * np.log10(np.sqrt((a[:m * h].reshape(m, h) ** 2).mean(1)) + 1e-9); sil = db < db.max() - 36; P = []; i = 0
while i < m:
    if sil[i]:
        j = i
        while j < m and sil[j]: j += 1
        if j - i >= 17: P.append([i / 100, j / 100])
        i = j
    else: i += 1
# a qué palabra le toca cada silencio (la que empieza justo al acabarlo)
ini = [q[0] for q in Q]; cor = []; COLA = .05; mas = {}; BUUM = 2.80
for s0, s1 in P:
    if s0 <= .02: cor.append((0, max(0, s1 - .02), 0, None)); continue
    k = min(range(1, len(Q)), key=lambda k: abs(ini[k] - s1) + .6 * abs(Q[k - 1][1] - s0) - .45 * bool(re.search(r'[….,:»?!]$', PAL[k - 1][0]))) if s1 < m / 100 - .05 else None
    if k is None: cor.append((s0 + .12, len(a) / SR, 0, None)); continue
    pw, pl = PAL[k - 1]; w, l = PAL[k]; fin = l != pl
    obj = .27 if fin else .20 if re.search(r"(…|\.|»|:|!»?)$", pw) else .15
    if w in ("Verás:",): obj = .42
    if w in ("¡Fogonazo!",): obj = .34
    if w in ("«A",) or (w == "las" and l == 16): obj = .34
    if (w, l) == ("y", 15): obj = .56      # aquí se ve el gatillo: hueco para que la cuerda tire antes del ¡BUUM!
    if (w, l) == ("El", 16): obj = BUUM    # la explosión y el molino, sin voz encima (el clip aprobado)
    if s1 - s0 > obj: cor.append((s0 + COLA, s1 - (obj - COLA), obj, k))
    elif obj > .5: cor.append(((s0 + s1) / 2, (s0 + s1) / 2, obj, k)); mas[len(cor) - 1] = obj - (s1 - s0)
mapa = []; out = []; t = 0; pos = 0; f = int(.006 * SR)
for ci, (c0, c1, *_) in enumerate(cor + [(len(a) / SR, len(a) / SR, 0, None)]):
    x = a[int(pos * SR):int(c0 * SR)].copy()
    if len(x) > 2 * f: x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
    if len(x): mapa.append((pos, c0, t)); out.append(x); t += len(x) / SR
    if ci in mas: out.append(np.zeros(int(mas[ci] * SR))); t += len(out[-1]) / SR
    pos = c1
def T(x):
    for p0, p1, t0 in mapa:
        if x < p0: return t0
        if x <= p1: return t0 + x - p0
    return t
INI = .06; R = []; tras = {c[3]: 1 for c in cor}
fs = [s1 for s0, s1 in P]; is_ = [s0 for s0, s1 in P]
for k, (q, (w, l)) in enumerate(zip(Q, PAL)):
    x0 = min(fs, key=lambda v: abs(v - q[0])); x0 = x0 if abs(x0 - q[0]) < .50 and k in tras else q[0]; x1 = min(is_, key=lambda v: abs(v - q[1])); x1 = x1 if abs(x1 - q[1]) < .50 and k + 1 in tras else q[1]
    R.append([round(T(x0) + INI, 3), round(max(T(x1), T(x0) + .08) + INI, 3), w, l])
for k in range(len(R) - 1): R[k][1] = min(R[k][1], R[k + 1][0]); assert R[k + 1][0] > R[k][0], (k, R[k], R[k + 1])
json.dump(R, open(H + "/voz91.json", "w"), ensure_ascii=False)
v = np.concatenate([np.zeros(int(INI * SR))] + out); v *= .9 / np.abs(v).max()
import wave
with wave.open(W + "/voz.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((v * 32767).astype(np.int16).tobytes())
print("de", round(len(a) / SR, 2), "a", round(len(v) / SR, 2), "s"); L = -1
for x in R:
    if x[3] != L: L = x[3]; print(f"\n{L+1:2d} ", end="")
    print(f"{x[0]:.2f}·{x[2]}", end=" ")
