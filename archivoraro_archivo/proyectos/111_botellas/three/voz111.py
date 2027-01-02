#!/usr/bin/env python3
"""voz111.py → tiempos de cada frase y de cada palabra de la voz del 111 (audio/voz111_original.mp3, SIN tocar). Sale audio/tiempos111.json, audio/tiempos111.txt y three/voz111.json.
Los trozos se cortan en los silencios reales; dentro de cada trozo, espeak-ng dice lo mismo y se alinea (DTW de MFCC). Necesita: apt espeak-ng · pip librosa. Es el método de voz105.py, sin mover pausas ni volumen."""
import ctypes as C, json, os, re, subprocess
import numpy as np, librosa
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000
L = [x for x in open(H + "/../../../textos/guion_111_botellas.txt").read().split("PARA ELEVENLABS (")[1].split("=====")[0].split("\n")[1:] if x.strip()]; assert len(L) == 15
# frase → [(empieza, acaba, primera palabra del trozo)…], de los silencios medidos (umbral −38 dB, 0,06 s o más). Las risas («RISA») no son palabras
T = [[(.04, 3.29, "Bombardeó"), (3.64, 4.40, "vacías.")], [(4.68, 6.33, "Su"), (6.52, 7.69, "«¡Nos"), (7.77, 9.14, "y")], [(9.48, 12.44, "Pero"), (12.77, 13.69, "«Esta")], [(14.16, 17.96, "Abajo,"), (18.22, 19.89, "«¡Aquí")],
     [(20.13, 21.46, "Hasta"), (21.72, 23.84, "Trescientos"), (24.14, 24.24, "y"), (24.31, 24.74, "clinc.")], [(24.98, 25.97, "El"), (26.15, 26.70, "RISA"), (26.80, 27.81, "«¡Tiran"), (27.97, 29.53, "¡Aquí")], [(29.80, 32.89, "Pero"), (33.17, 34.04, "corren")],
     [(34.37, 35.54, "«¿Los"), (35.85, 36.54, "«Eso")], [(37.00, 39.22, "A"), (39.30, 41.14, "así")], [(41.38, 42.98, "Esa"), (43.20, 44.13, "corren"), (44.35, 46.04, "y"), (46.09, 46.46, "clinc.")], [(46.71, 47.26, "¡BUM!"), (47.44, 48.46, "Justo")],
     [(48.76, 50.98, "Resulta"), (51.28, 54.25, "hasta")], [(54.52, 55.94, "Como"), (56.19, 57.31, "los")], [(57.62, 60.64, "Dentro,")], [(60.94, 61.63, "«Mi"), (62.02, 63.40, "aquí")]]
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", H + "/../audio/voz111_original.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(np.float64)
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
json.dump(dict(dur=round(len(a) / SR, 2), frases=F, palabras=W), open(H + "/../audio/tiempos111.json", "w"), ensure_ascii=False, indent=0)
json.dump(W, open(H + "/voz111.json", "w"), ensure_ascii=False)   # lo que lee el vídeo: [empieza, acaba, palabra, frase desde 0]
open(H + "/../audio/tiempos111.txt", "w").write("".join(f"{f['n']:2d}  {f['ini']:6.2f} – {f['fin']:6.2f}  {f['texto']}\n" for f in F) + "\nRISA\n" + "".join(f"{r[0]:6.2f} – {r[1]:6.2f}  (frase {f['n']})\n" for f in F for r in f["risa"]) + "\nPALABRAS\n" + "".join(f"{w[0]:6.2f} – {w[1]:6.2f}  {w[3] + 1:2d}  {w[2]}\n" for w in W))
print(open(H + "/../audio/tiempos111.txt").read(), len(W), "palabras; sin hora de espeak:", sin); print(" ".join(f"{w[0]:.2f}·{w[2]}" for w in W))
