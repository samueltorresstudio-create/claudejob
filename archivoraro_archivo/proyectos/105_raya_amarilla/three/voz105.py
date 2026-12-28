#!/usr/bin/env python3
"""voz105.py → tiempos reales de cada palabra SIN descargar modelos: espeak-ng dice el mismo guion (con la hora de cada palabra) y se alinea trozo a trozo (DTW de MFCC) con la voz de ElevenLabs.
Entra: ../audio/voz105_original.mp3. Sale: ../audio/voz105.wav (48 kHz) y voz105.json [[ini, fin, palabra, línea]…]. Necesita: apt espeak-ng · pip librosa."""
import ctypes as C, json, os, re, subprocess, wave
import numpy as np, librosa
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000; INI = .08
src = open(H + "/video105.py").read(); LINES = eval(src[src.index("LINES = [") + 8:src.index("def reparte")].split("RITMO")[0]); PAL = [(w, l) for l, x in enumerate(LINES) for w in x[0].split()]
# dónde calla la voz: (línea, palabra que ABRE cada trozo); comprobado contra los silencios reales
CORTES = [(0, "y"), (1, "Los"), (1, "con"), (1, "«Son"), (2, "El"), (2, "si"), (2, "hay+"), (3, "Pero"), (3, "el"), (4, "La"), (4, "y"), (5, "«¿Dónde"), (5, "«Aquí.»"), (5, "«Pues"), (6, "La"), (6, "pero"), (7, "Allí,"), (7, "tres"), (7, "y"), (8, "Entra"), (8, "lo"), (8, "y"), (8, "en"), (9, "Él"), (9, "le"), (9, "y,"), (10, "Resulta"), (10, "nadie"), (10, "solo"), (11, "Como"), (11, "pagó"), (12, "Para"), (12, "«Son"), (13, "Fuera,"), (13, "moja")]
PAUSA = {(0, "y"): .28, (2, "hay+"): .16, (3, "el"): .42, (4, "La"): .72, (5, "«Aquí.»"): .36, (5, "«Pues"): .36, (7, "y"): .32, (8, "y"): .50, (8, "en"): .34, (9, "y,"): .72, (10, "solo"): .32, (11, "pagó"): .40, (1, "«Son"): .26, (12, "«Son"): .28, (13, "moja"): .52}      # pausas a medida (s): largas solo donde hay acción o chiste
FRASE, COMA, NIVEL = .24, .15, .65      # entre frases · dentro de la frase (nunca se alarga una coma) · cuánto se iguala el volumen de cada trozo
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", H + "/../audio/voz105_original.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(np.float64)
h = SR // 100; m = len(a) // h; db = 20 * np.log10(np.sqrt((a[:m * h].reshape(m, h) ** 2).mean(1)) + 1e-9); sil = db < db.max() - 36; S = []; i = 0
while i < m:
    j = i
    while j < m and sil[j]: j += 1
    if j - i >= 12: S.append((i / 100, j / 100))
    i = max(j, i + 1)
S = [s for s in S if s[0] > .05]; fin = S.pop()[0] if S[-1][1] > m / 100 - .05 else m / 100; assert len(S) == len(CORTES), (len(S), len(CORTES))
idx = [0]
for l, w in CORTES:
    c = [k for k, (x, q) in enumerate(PAL) if q == l and x == w.rstrip("+") and k > idx[-1]]; idx.append(c[1] if w.endswith("+") and len(c) > 1 and c[0] < idx[-1] + 2 else c[0])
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
for q, (t0, t1) in enumerate(TR):
    r = TR[q][0] - TR[q - 1][1] if q else 0; k = (PAL[idx[q]][1], PAL[idx[q]][0]); k = (k[0], k[1] + "+") if (k[0], k[1] + "+") in PAUSA and q == 7 else k
    p = 0 if not q else PAUSA.get(k) or (FRASE if PAL[idx[q]][1] != PAL[idx[q] - 1][1] else min(COMA, r)); A = min(.05, p / 2, r / 2) if q else 0; B = .30 if q + 1 == len(TR) else min(.06, (TR[q + 1][0] - t1) / 2)
    x = a[int((t0 - A) * SR):int(min(len(a) / SR, t1 + B) * SR)].copy() * 10 ** (NIVEL * (M_ - L_[q]) / 20); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
    if q: g = t + p - A - (sum(map(len, out)) / SR - INI); out.append(np.zeros(max(0, round(g * SR)))); assert g > -.02, (q, g)
    des.append((sum(map(len, out)) / SR - INI) + A - t0); out.append(x); t = des[-1] + t1
v = np.concatenate(out); v *= .9 / np.abs(v).max()
J = [[round(r[0] + des[r[4]] + INI, 3), round(r[1] + des[r[4]] + INI, 3), r[2], r[3]] for r in R]; assert all(x[0] < y[0] for x, y in zip(J, J[1:])) and len(J) == len(PAL); json.dump(J, open(H + "/voz105.json", "w"), ensure_ascii=False)
with wave.open(H + "/../audio/voz105.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((v * 32767).astype(np.int16).tobytes())
print("voz", round(len(v) / SR, 2), "s · última palabra", J[-1])
