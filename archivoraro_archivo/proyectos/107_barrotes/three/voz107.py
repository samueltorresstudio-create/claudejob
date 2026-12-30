#!/usr/bin/env python3
"""voz107.py [voz.mp3] [videoNNN.py] [carpeta] → tiempos reales de cada palabra, sin descargar modelos. espeak-ng dice el mismo guion con la hora de cada palabra y se alinea con la voz de ElevenLabs (DTW de MFCC).
Novedad frente a voz106.py: ENCUENTRA SOLO qué palabra abre cada trozo (antes, tabla CORTES a mano). Probado con el MP3 del 106.
Sin argumentos: ../audio/voz107_original.mp3 → ../audio/voz107.wav (48 kHz) y voz107.json [[ini, fin, palabra, línea]…]. SOLO=1: enseña los cortes y no escribe nada. Necesita: apt espeak-ng · pip librosa."""
import ctypes as C, json, os, re, subprocess, sys, wave
import numpy as np, librosa
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000; INI = .08; A_ = sys.argv[1:]
MP3 = A_[0] if A_ else H + "/../audio/voz107_original.mp3"; GUI = A_[1] if len(A_) > 1 else H + "/video107.py"; SAL = A_[2] if len(A_) > 2 else None
src = open(GUI).read(); LINES = eval(src[src.index("LINES = [") + 8:src.index("def reparte")].split("RITMO")[0]); PAL = [(w, l) for l, x in enumerate(LINES) for w in x[0].split()]
PAUSA = {(0, "y"): .34, (1, "Un"): .38, (1, "y"): .40, (2, "«¿Cuántos"): .28, (3, "Al"): .32, (3, "que"): .34, (4, "El"): .28, (5, "Él"): .34, (6, "«Ratones»,"): .50, (7, "Hasta"): .30, (7, "y"): .38, (9, "Y"): .46, (9, "y"): .48, (10, "Porque"): .66, (11, "Como"): .36, (11, "se"): .34, (12, "Corre"): .36, (12, "y"): .46, (13, "Es"): .40, (14, "Aquel"): .32, (15, "Le"): .36, (16, "«El"): .38, (17, "Por"): .46, (17, "y"): .44, (18, "Y"): .36}
RISA = {(2, "«¿Cuántos"): 9.98}      # ahí el trozo empieza con una carcajada (9,24-9,87): la palabra no entra hasta este segundo del original; el audio se deja entero
# (línea, palabra que abre el trozo): segundos. Lo que no esté aquí sale de pausa(); se rellena al oír la voz: .4-.7 solo en acción o remate
def pausa(i, nat):   # medidas aprobadas en el 105: .24 entre frases, .15 en comas; tras «…», un poco más; sin signo, la suya pero corta
    w, l = PAL[i]; q = PAL[i - 1][0]
    if (l, w) in PAUSA: return PAUSA[(l, w)]
    if l != PAL[i - 1][1]: return .34 if q.endswith(":") else .24
    return .32 if q.endswith("…") else .15 if q[-1] in ",;:»" else .24 if q[-1] in ".?!" else min(nat, .12)
NIVEL = .5      # cuánto se iguala el volumen de cada trozo
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", MP3, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(np.float64)
h = SR // 100; m = len(a) // h; db = 20 * np.log10(np.sqrt((a[:m * h].reshape(m, h) ** 2).mean(1)) + 1e-9); sil = db < db.max() - 36; S = []; i = 0
while i < m:
    j = i
    while j < m and sil[j]: j += 1
    if j - i >= 9: S.append((i / 100, j / 100))
    i = max(j, i + 1)
t_ini = S.pop(0)[1] if S and S[0][0] <= .05 else 0.; fin = S.pop()[0] if S and S[-1][1] > m / 100 - .05 else m / 100
# espeak con la hora de cada palabra
E = C.CDLL("libespeak-ng.so.1"); ES = E.espeak_Initialize(2, 200, None, 0)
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
# qué palabra abre cada trozo: guion entero de espeak contra la voz sin silencios, y reparto con el menor coste (un silencio puede ser un huequecito sin palabra)
x, ev, lim = dice([p[0] for p in PAL]); assert len(ev) == len(PAL), ("espeak no da la hora de todas las palabras", len(ev), len(PAL))
n0 = np.flatnonzero(np.abs(x) > .01); e0 = n0[0] / ES; tr = list(zip([t_ini] + [s[1] for s in S], [s[0] for s in S] + [fin])); junto = np.concatenate([a[int(p * SR):int(q * SR)] for p, q in tr]); cor = np.cumsum([q - p for p, q in tr])[:-1]
D, wp = librosa.sequence.dtw(mf(x[n0[0]:n0[-1]], ES), mf(junto, SR), metric="cosine", step_sizes_sigma=np.array([[1, 1], [1, 2], [2, 1]]), weights_mul=np.array([1., 1.5, 1.5])); wp = wp[::-1]
bw = np.array([float(np.interp((e - e0) * 100, wp[:, 0], wp[:, 1])) / 100 for e in ev]); n, k = len(PAL), len(S); INF = 1e9
sig = [0 if i == 0 else .0 if PAL[i][1] != PAL[i - 1][1] or PAL[i - 1][0][-1] in "….,:;?!»" else .22 for i in range(n)]; G = np.full((k + 1, n), INF); B_ = {}; G[0, :] = 0
for q in range(1, k + 1):      # G[q][i] = mejor reparto de q silencios con el último corte en una palabra <= i
    dur = S[q - 1][1] - S[q - 1][0]; salta = .30 + 2.5 * max(0, dur - .12)
    for i in range(n):
        op = [(G[q - 1, i] + salta, None)]
        if i: op.append((G[q - 1, i - 1] + abs(bw[i] - cor[q - 1]) + sig[i], i)); op.append((G[q, i - 1], "igual"))
        G[q, i], B_[q, i] = min(op, key=lambda z: z[0])
q, i, cut = k, n - 1, {}
while q:
    z = B_[q, i]
    if z == "igual": i -= 1
    elif z is None: q -= 1
    else: cut[q - 1] = z; q -= 1; i = z - 1
print("silencios", k, "· sin palabra:", [round(S[q][0], 2) for q in range(k) if q not in cut]); falta = [f"{PAL[i - 1][0]} | {PAL[i][0]}" for i in range(1, n) if PAL[i][1] != PAL[i - 1][1] and i not in cut.values()]
if falta: print("OJO, cambio de frase sin silencio:", falta)
S = [S[q] for q in sorted(cut)]; idx = [0] + [cut[q] for q in sorted(cut)] + [n]; TR = list(zip([t_ini] + [s[1] for s in S], [s[0] for s in S] + [fin])); print("CORTES", [(PAL[i][1], PAL[i][0]) for i in idx[1:-1]])
R = []; mal = []
for q, (t0, t1) in enumerate(TR):
    t0 = RISA.get((PAL[idx[q]][1], PAL[idx[q]][0]), t0); P = PAL[idx[q]:idx[q + 1]]; x, ev, lim = dice([p[0] for p in P]); n0 = np.flatnonzero(np.abs(x) > .01); A0, A1 = n0[0], n0[-1]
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
for q in range(1, n_): s_[q] = s_[q - 1] + d_[q - 1] + pausa(idx[q], TR[q][0] - TR[q - 1][1])
print("pausas:", " ".join(f"{PAL[idx[q]][0]}:{TR[q][0] - TR[q - 1][1]:.2f}>{s_[q] - s_[q - 1] - d_[q - 1]:.2f}" for q in range(1, n_)))
v = np.zeros(int((INI + s_[-1] + d_[-1] + .30) * SR) + 9)
for q, (t0, t1) in enumerate(TR):
    A = min(.05, (t0 - TR[q - 1][1]) / 2) if q else 0; B = .06 if q + 1 < n_ else .15; x = a[int((t0 - A) * SR):int(min(len(a) / SR, t1 + B) * SR)].copy() * 10 ** (NIVEL * (M_ - L_[q]) / 20); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); i = int((INI + s_[q] - A) * SR); v[i:i + len(x)] += x[:len(v) - i]; des.append(s_[q] - t0)
v *= .9 / np.abs(v).max()
J = [[round(r[0] + des[r[4]] + INI, 3), round(r[1] + des[r[4]] + INI, 3), r[2], r[3]] for r in R]
J = [[round(float(x[0]), 3), round(float(x[1]), 3), x[2], x[3]] for x in J]
for x, y in zip(J, J[1:]): x[1] = min(x[1], y[0])
assert all(x[0] < y[0] for x, y in zip(J, J[1:])) and len(J) == len(PAL)
if os.environ.get("SOLO"): print("voz", round(len(v) / SR, 2), "s (no se escribe nada)"); sys.exit()
OJ, OW = (SAL + "/voz.json", SAL + "/voz.wav") if SAL else (H + "/voz107.json", H + "/../audio/voz107.wav"); json.dump(J, open(OJ, "w"), ensure_ascii=False)
with wave.open(OW, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((v * 32767).astype(np.int16).tobytes())
print("voz", round(len(v) / SR, 2), "s · última palabra", J[-1])
