#!/usr/bin/env python3
"""voz110.py → tiempos de cada frase y de cada palabra de la voz del 110 (audio/voz110_original.mp3, SIN tocar). Sale audio/tiempos110.json y audio/tiempos110.txt.
Los trozos se cortan en los silencios reales; dentro de cada trozo, espeak-ng dice lo mismo y se alinea (DTW de MFCC). Necesita: apt espeak-ng · pip librosa. Es el método de voz105.py, sin mover pausas ni volumen."""
import ctypes as C, json, os, re, subprocess
import numpy as np, librosa
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000
L = [x for x in open(H + "/../../../textos/guion_110_pin.txt").read().split("ELEVENLABS (voz")[1].split("=== FIN")[0].split("\n")[1:] if x.strip()]; assert len(L) == 18
# frase → [(empieza, acaba, primera palabra del trozo)…], de los silencios medidos (umbral −36 dB, 0,07 s o más). Las risas («RISA») no son palabras
T = [[(.08, 1.98, "Pintó"), (2.23, 3.63, "y")], [(4.01, 4.90, "Un"), (5.03, 5.65, "por"), (5.97, 8.39, "y")], [(8.71, 11.25, "En")], [(11.50, 14.56, "Da")], [(14.86, 16.85, "El"), (17.03, 17.77, "RISA"), (17.91, 18.89, "«¡Paga")],
     [(19.13, 22.90, "En")], [(23.15, 24.19, "«¿Y"), (24.44, 25.02, "«Para"), (25.31, 26.01, "Paga")], [(26.32, 29.62, "Así")], [(29.84, 32.04, "Al")], [(32.29, 35.01, "Al"), (35.15, 35.84, "RISA"), (35.96, 36.90, "«¡Paga")],
     [(37.13, 38.17, "El"), (38.43, 40.42, "qué")], [(40.63, 42.40, "Y"), (42.72, 43.32, "Saldo:"), (43.46, 44.00, "cero.")], [(44.33, 46.22, "Toda"), (46.47, 47.44, "«¡Paga")], [(47.67, 48.75, "La")], [(49.02, 51.61, "Resulta"), (51.89, 52.51, "y")],
     [(52.80, 56.28, "El")], [(56.55, 57.68, "Como"), (57.83, 59.42, "le hizo")], [(59.72, 61.09, "El"), (61.35, 62.22, "abre"), (62.54, 63.06, "vacía."), (63.36, 64.67, "Y")]]
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", H + "/../audio/voz110_original.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(np.float64)
E = C.CDLL("libespeak-ng.so.1"); ES = E.espeak_Initialize(2, 200, None, 0)
class U(C.Union): _fields_ = [("number", C.c_int), ("name", C.c_char_p), ("string", C.c_char * 8)]
class EV(C.Structure): _fields_ = [("type", C.c_int), ("uid", C.c_uint), ("text_position", C.c_int), ("length", C.c_int), ("audio_position", C.c_int), ("sample", C.c_int), ("user", C.c_void_p), ("id", U)]
buf, evs = [], []
def cb(w, n, e):
    if w and n: buf.append(np.ctypeslib.as_array(w, (n,)).copy())
    k = 0
    while e[k].type:
        if e[k].type == 1: evs.append((e[k].text_position, e[k].audio_position / 1000))
        k += 1
    return 0
cb_ = C.CFUNCTYPE(C.c_int, C.POINTER(C.c_short), C.c_int, C.POINTER(EV))(cb); E.espeak_SetSynthCallback(cb_); E.espeak_SetVoiceByName(b"es"); E.espeak_SetParameter(1, 165, 0)
def dice(ws):
    buf.clear(); evs.clear(); l = [re.sub(r"[^\wáéíóúñü]", "", w) for w in ws]; t = " ".join(l).encode(); E.espeak_Synth(t, len(t) + 1, 0, 1, 0, 1, None, None); E.espeak_Synchronize()
    i0 = [len(" ".join(l[:i]) + " " * (i > 0)) + 1 for i in range(len(l))]; return np.concatenate(buf) / 32768., [next((h for p, h in evs if x <= p < y), None) for x, y in zip(i0, i0[1:] + [10 ** 6])]
def mf(x, sr): x = librosa.resample(x.astype(np.float32), orig_sr=sr, target_sr=16000); M = librosa.feature.mfcc(y=x, sr=16000, n_mfcc=14, n_fft=512, hop_length=160)[1:]; M = np.vstack([M, librosa.feature.delta(M, width=5) * 2]); return (M - M.mean(1, keepdims=True)) / (M.std(1, keepdims=True) + 1e-6)
W, F, sin = [], [], []
for n, (li, tr) in enumerate(zip(L, T)):
    ws = re.sub(r"\[.*?\]", " ", li).split(); hab = [t for t in tr if t[2] != "RISA"]; ab = []; k = 0
    for t in hab:
        while " ".join(ws[k:k + len(t[2].split())]) != t[2]: k += 1; assert k < len(ws), (n, t)
        ab.append(k); k += 1
    assert ab[0] == 0; F.append(dict(n=n + 1, ini=tr[0][0], fin=tr[-1][1], texto=re.sub(r"\[.*?\] ?", "", li), risa=[t[:2] for t in tr if t[2] == "RISA"]))
    for (t0, t1, _), i, j in zip(hab, ab, ab[1:] + [len(ws)]):
        x, ev = dice(ws[i:j]); z = np.flatnonzero(np.abs(x) > .01); A0, A1 = z[0], z[-1]
        if j - i > 1:      # espeak se estira antes al largo de la voz: si no, con más del doble de diferencia el DTW no encuentra camino
            Me, Mv = mf(x[A0:A1], ES), mf(a[int(t0 * SR):int(t1 * SR)], SR); r = Me.shape[1] / Mv.shape[1]; Me = Me[:, np.minimum((np.arange(Mv.shape[1]) * r).round().astype(int), Me.shape[1] - 1)]
            _, wp = librosa.sequence.dtw(Me, Mv, metric="cosine", step_sizes_sigma=np.array([[1, 1], [1, 2], [2, 1]]), weights_mul=np.array([1., 1.5, 1.5]))
        st = [t0]
        for q in range(1, j - i):
            if ev[q] is None: sin.append(ws[i + q])
            st.append(max(st[-1] + .05, t0 + float(np.interp((ev[q] - A0 / ES) * 100 / r, wp[::-1][:, 0], wp[::-1][:, 1])) / 100) if ev[q] is not None else st[-1] + .10)
        W += [[round(s, 3), round(e, 3), w, n] for s, e, w in zip(st, st[1:] + [t1], ws[i:j])]
assert all(x[0] < x[1] for x in W) and all(x[1] <= y[0] + 1e-6 for x, y in zip(W, W[1:]))
json.dump(dict(dur=round(len(a) / SR, 2), frases=F, palabras=W), open(H + "/../audio/tiempos110.json", "w"), ensure_ascii=False, indent=0)
open(H + "/../audio/tiempos110.txt", "w").write("".join(f"{f['n']:2d}  {f['ini']:6.2f} – {f['fin']:6.2f}  {f['texto']}\n" for f in F))
print(open(H + "/../audio/tiempos110.txt").read(), len(W), "palabras; sin hora de espeak:", sin); print(" ".join(f"{w[0]:.2f}·{w[2]}" for w in W))
