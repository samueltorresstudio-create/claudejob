#!/usr/bin/env python3
"""voz107.py → tiempos reales de cada palabra SIN descargar modelos: espeak-ng dice el mismo guion (con la hora de cada palabra) y se alinea trozo a trozo (DTW de MFCC) con la voz de ElevenLabs.
Entra: ../audio/voz107_original.mp3. Sale: ../audio/voz107.wav (48 kHz) y voz107.json [[ini, fin, palabra, línea]…]. Necesita: apt espeak-ng · pip librosa."""
import ctypes as C, json, os, re, subprocess, wave
import numpy as np, librosa
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000; INI = .08
src = open(H + "/video107.py").read(); LINES = eval(src[src.index("LINES = [") + 8:src.index("def reparte")].split("RITMO")[0]); PAL = [(w, l) for l, x in enumerate(LINES) for w in x[0].split()]
# dónde calla la voz: (línea, palabra que ABRE cada trozo); comprobado contra los silencios reales
CORTES = [(0, "y"), (1, "El"), (1, "porque"), (1, "y"), (2, "Pero"), (2, "y+"), (2, "hasta"), (3, "Al"), (3, "y"), (4, "«Para"), (5, "Hasta"), (5, "el"), (5, "y"), (6, "Entran"), (7, "«No"), (8, "Los"), (8, "el+"), (8, "y"), (9, "«Salud.»"), (10, "Así"), (10, "que+"), (11, "«Está"), (11, "Son"), (12, "Entonces…"), (12, "¿por"), (13, "Por"), (14, "Resulta"), (14, "la"), (14, "y"), (14, "igualita"), (14, "con"), (15, "Como"), (15, "pintó"), (15, "y"), (16, "Y"), (16, "él"), (16, "llevándole"), (17, "Pero"), (18, "Así")]
PAUSA = {(0, "y"): .32, (2, "Pero"): .40, (4, "«Para"): .42, (5, "Hasta"): .62, (5, "y"): .46, (7, "«No"): .44, (8, "y"): .38, (9, "«Salud.»"): .52, (10, "Así"): .46, (11, "«Está"): .62, (11, "Son"): .36, (12, "Entonces…"): .50, (12, "¿por"): .30, (13, "Por"): .46, (14, "Resulta"): .50, (14, "la"): .26, (14, "y"): .32, (14, "con"): .34, (15, "Como"): .42, (15, "pintó"): .30, (16, "él"): .20, (16, "llevándole"): .34, (17, "Pero"): .40, (18, "Así"): .42}      # pausas a medida (s): largas solo donde hay acción o chiste; las demás, como las dijo
NIVEL = .5      # cuánto se iguala el volumen de cada trozo
SEGUIDO = (48.83,)      # huequecito dentro de un trozo (no se corta)
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", H + "/../audio/voz107_original.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(np.float64)
h = SR // 100; m = len(a) // h; db = 20 * np.log10(np.sqrt((a[:m * h].reshape(m, h) ** 2).mean(1)) + 1e-9); sil = db < db.max() - 36; S = []; i = 0
while i < m:
    j = i
    while j < m and sil[j]: j += 1
    if j - i >= 9: S.append((i / 100, j / 100))
    i = max(j, i + 1)
S = [s for s in S if s[0] > .05]; fin = S.pop()[0] if S[-1][1] > m / 100 - .05 else m / 100; S = [s for s in S if not any(abs(s[0] - z) < .06 for z in SEGUIDO)]; assert len(S) == len(CORTES), (len(S), len(CORTES))
idx = [0]
for l, w in CORTES:
    c = [k for k, (x, q) in enumerate(PAL) if q == l and x == w.rstrip("+")]; idx.append(c[1 if w.endswith("+") and len(c) > 1 else 0])
idx.append(len(PAL)); TR = list(zip([0.] + [s[1] for s in S], [s[0] for s in S] + [fin]))
# espeak con la hora de cada palabra
E = C.CDLL("libespeak-ng.so.1"); ES = E.espeak_Initialize(1 | 2, 0, None, 0) if False else E.espeak_Initialize(2, 200, None, 0)
class U(C.Union): _fields_ = [("number", C.c_int), ("name", C.c_char_p), ("string", C.c_char * 8)]
class EV(C.Structure): _fields_ = [("type", C.c_int), ("uid", C.c_uint), ("text_position", C.c_int), ("length", C.c_int), ("audio_position", C.c_int), ("sample", C.c_int), ("user", C.c_void_p), ("id", U)]
buf, evs = [], []; CB = C.CFUNCTYPE(C.c_int, C.POINTER(C.c_short), C.c_int, C.POINTER(EV))
def cb(w, n, e):
    if w and n: buf.append(np.ctypeslib.as_array(w, (n,)).copy())
    k = 0
    while e[k].type: evs.append((e[k].type, e[k].text_position, e[k].audio_position / 1000)) if e[k].type == 1 else 0; k += 1
    return 0
cb_ = CB(cb); E.espeak_SetSynthCallback(cb_); E.espeak_SetVoiceByName(b"es"); E.espeak_SetParameter(1, 165, 0)
def dice(ws):
    buf.clear(); evs.clear(); lim = [re.sub(r"[^\wáéíóúñü]", "", w) for w in ws]; t = " ".join(lim).encode(); E.espeak_Synth(t, len(t) + 1, 0, 1, 0, 1, None, None); E.espeak_Synchronize(); ini_ = [len(' '.join(lim[:i]) + ' ' * (i > 0)) + 1 for i in range(len(lim))]; h_ = [[e[2] for e in evs if a_ <= e[1] < b_] for a_, b_ in zip(ini_, ini_[1:] + [10 ** 6])]; return np.concatenate(buf) / 32768., [x[0] for x in h_ if x], lim
def mf(x, sr): x = librosa.resample(x.astype(np.float32), orig_sr=sr, target_sr=16000); M = librosa.feature.mfcc(y=x, sr=16000, n_mfcc=14, n_fft=512, hop_length=160)[1:]; M = np.vstack([M, librosa.feature.delta(M, width=5) * 2]); return (M - M.mean(1, keepdims=True)) / (M.std(1, keepdims=True) + 1e-6)
R = []; mal = []
for q, (t0, t1) in enumerate(TR):
    P = PAL[idx[q]:idx[q + 1]]; x, ev, lim = dice([p[0] for p in P]); n0 = np.flatnonzero(np.abs(x) > .01); A0, A1 = n0[0], n0[-1]
    if len(ev) != len(P): mal.append((q, len(ev), len(P), lim))
    Me = mf(x[A0:A1], ES); Mv = mf(a[int(t0 * SR):int(t1 * SR)], SR); D, wp = librosa.sequence.dtw(Me, Mv, metric="cosine", step_sizes_sigma=np.array([[1, 1], [1, 2], [2, 1]]), weights_mul=np.array([1., 1.5, 1.5])); wp = wp[::-1]; f = lambda s: t0 + float(np.interp((s - A0 / ES) * 100, wp[:, 0], wp[:, 1])) / 100
    st = [t0] + [f(e) for e in ev[1:len(P)]]; st = [max(s, t0 + .05 * i) for i, s in enumerate(st)]
    print(f"{q:2d} {t0:6.2f}-{t1:6.2f} voz {t1 - t0:.2f} espeak {(A1 - A0) / ES:.2f} coste {D[-1, -1] / len(wp):.2f}", " ".join(f"{s:.2f}·{p[0]}" for s, p in zip(st, P)))
    for i, p in enumerate(P): R.append([st[i], st[i + 1] if i + 1 < len(P) else t1, p[0], p[1], q])
print("DESCUADRES", mal); 
# volumen igualado y pausas a medida: se corta en el silencio, con fundidos de 8 ms
def niv(x): e = (x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1); return 10 * np.log10(e[e > e.max() * .01].mean())
L_ = [niv(a[int(t0 * SR):int(t1 * SR)]) for t0, t1 in TR]; M_ = float(np.median(L_)); des = []; out = [np.zeros(int(INI * SR))]; t = 0.; f = int(.008 * SR); print("volumen por trozo: de", round(max(L_) - min(L_), 1), "dB de diferencia a", round((max(L_) - min(L_)) * (1 - NIVEL), 1))
n_ = len(TR); d_ = np.array([t1 - t0 for t0, t1 in TR]); s_ = np.zeros(n_)
for q in range(1, n_): s_[q] = s_[q - 1] + d_[q - 1] + PAUSA.get((PAL[idx[q]][1], PAL[idx[q]][0]), TR[q][0] - TR[q - 1][1])
print("pausas:", " ".join(f"{PAL[idx[q]][0]}:{TR[q][0] - TR[q - 1][1]:.2f}>{s_[q] - s_[q - 1] - d_[q - 1]:.2f}" for q in range(1, n_)))
v = np.zeros(int((INI + s_[-1] + d_[-1] + .30) * SR) + 9)
for q, (t0, t1) in enumerate(TR):
    A = min(.05, (t0 - TR[q - 1][1]) / 2) if q else 0; B = .06 if q + 1 < n_ else .15; x = a[int((t0 - A) * SR):int(min(len(a) / SR, t1 + B) * SR)].copy() * 10 ** (NIVEL * (M_ - L_[q]) / 20); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); i = int((INI + s_[q] - A) * SR); v[i:i + len(x)] += x[:len(v) - i]; des.append(s_[q] - t0)
v *= .9 / np.abs(v).max()
J = [[round(r[0] + des[r[4]] + INI, 3), round(r[1] + des[r[4]] + INI, 3), r[2], r[3]] for r in R]
J = [[round(float(x[0]), 3), round(float(x[1]), 3), x[2], x[3]] for x in J]
for x, y in zip(J, J[1:]): x[1] = min(x[1], y[0])
assert all(x[0] < y[0] for x, y in zip(J, J[1:])) and len(J) == len(PAL); json.dump(J, open(H + "/voz107.json", "w"), ensure_ascii=False)
with wave.open(H + "/../audio/voz107.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((v * 32767).astype(np.int16).tobytes())
print("voz", round(len(v) / SR, 2), "s · última palabra", J[-1])
