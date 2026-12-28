#!/usr/bin/env python3
"""alinear_voz.py VOZ.mp3 PALABRAS.json SALIDA.json → hora real de cada palabra de una voz de ElevenLabs, SIN descargar modelos (espeak-ng + DTW, en local, <1 min). (102 y 105, 28-12-2026)
PALABRAS.json = [[ini, fin, palabra, línea]…] del vídeo (`python3 videoNNN.py words`); solo se usan las palabras y la línea. Necesita: apt espeak-ng · pip librosa.
Sale {"dur", "trozos": [{"t0","t1","i0","i1"}], "pal": [[ini, fin, palabra, línea]…]}: un trozo = lo que se dice entre dos silencios de verdad. Mirar siempre los costes: un trozo muy por encima de los demás = no dice eso o el corte está mal."""
import ctypes as C, json, re, subprocess, sys
import numpy as np, librosa
SR = 48000
def lee(p): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(np.float64)
def silencios(a, minimo=.09, baja=36):
    h = SR // 100; m = len(a) // h; db = 20 * np.log10(np.sqrt((a[:m * h].reshape(m, h) ** 2).mean(1)) + 1e-9); sil = db < db.max() - baja; S = []; i = 0
    while i < m:
        j = i
        while j < m and sil[j]: j += 1
        if j - i >= minimo * 100: S.append((i / 100, j / 100))
        i = max(j, i + 1)
    return S
E_ = C.CDLL("libespeak-ng.so.1"); ES = E_.espeak_Initialize(2, 200, None, 0)
class U(C.Union): _fields_ = [("number", C.c_int), ("name", C.c_char_p), ("string", C.c_char * 8)]
class EV(C.Structure): _fields_ = [("type", C.c_int), ("uid", C.c_uint), ("text_position", C.c_int), ("length", C.c_int), ("audio_position", C.c_int), ("sample", C.c_int), ("user", C.c_void_p), ("id", U)]
buf, evs = [], []; CB = C.CFUNCTYPE(C.c_int, C.POINTER(C.c_short), C.c_int, C.POINTER(EV))
def cb(w, n, e):
    if w and n: buf.append(np.ctypeslib.as_array(w, (n,)).copy())
    k = 0
    while e[k].type:
        if e[k].type == 1: evs.append((e[k].text_position, e[k].audio_position / 1000))
        k += 1
    return 0
cb_ = CB(cb); E_.espeak_SetSynthCallback(cb_); E_.espeak_SetVoiceByName(b"es"); E_.espeak_SetParameter(1, 165, 0)
def dice(ws):
    buf.clear(); evs.clear(); lim = [re.sub(r"[^\w]", "", w) for w in ws]; t = " ".join(lim).encode(); E_.espeak_Synth(t, len(t) + 1, 0, 1, 0, 1, None, None); E_.espeak_Synchronize(); x = np.concatenate(buf) / 32768.
    p0 = [len(" ".join(lim[:i])) + (i > 0) + 1 for i in range(len(lim))]; H = [[e[1] for e in evs if a <= e[0] < b] for a, b in zip(p0, p0[1:] + [10 ** 6])]; n0 = np.flatnonzero(np.abs(x) > .01); A = n0[0] / ES
    v = [h[0] if h else None for h in H]; k = [i for i, q in enumerate(v) if q is not None]; return x[n0[0]:n0[-1]], [max(0, float(np.interp(i, k, [v[j] for j in k])) - A) for i in range(len(ws))]
def mf(x, sr): x = librosa.resample(x.astype(np.float32), orig_sr=sr, target_sr=16000); M = librosa.feature.mfcc(y=x, sr=16000, n_mfcc=14, n_fft=512, hop_length=160)[1:]; M = np.vstack([M, librosa.feature.delta(M, width=5) * 2]); return (M - M.mean(1, keepdims=True)) / (M.std(1, keepdims=True) + 1e-6)
def alinea(x, ev, y, t0):
    D, wp = librosa.sequence.dtw(mf(x, ES), mf(y, SR), metric="cosine", step_sizes_sigma=np.array([[1, 1], [1, 2], [2, 1]]), weights_mul=np.array([1., 1.5, 1.5])); wp = wp[::-1]
    return [t0 + float(np.interp(s * 100, wp[:, 0], wp[:, 1])) / 100 for s in ev], D[-1, -1] / len(wp)
def coste(a, ws, t0, t1):
    x, ev = dice(ws); y = a[int(t0 * SR):int(t1 * SR)]; r = len(y) / SR / (len(x) / ES)
    if not .5 < r < 1.9: return None, 9 * abs(np.log(r))
    st, c = alinea(x, ev, y, t0); return st, c + .6 * abs(np.log(r / 1.02))
if __name__ == "__main__":
    a = lee(sys.argv[1]); P = json.load(open(sys.argv[2])); ws = [p[2] for p in P]; n = len(ws); S = silencios(a); D = len(a) / SR; z0 = S.pop(0)[1] if S[0][0] < .03 else 0.; z1 = S.pop()[0] if S[-1][1] > D - .03 else D
    # programación dinámica: qué palabras caen entre silencio y silencio (los huecos cortos pueden no ser un corte)
    B = [(z0, z0)] + S + [(z1, z1)]; ritmo = n / (z1 - z0 - sum(y - x for x, y in S)); fin = lambda k: bool(re.search(r"[….,:;»?!]$", ws[k - 1])); hablado = np.cumsum([0] + [B[i + 1][0] - B[i][1] for i in range(len(B) - 1)]); largo = np.cumsum([0] + [len(re.sub(r"\W", "", w)) + 1.5 for w in ws]); memo = {}
    MJ = {(0, 0): (0., None)}
    for j in range(1, len(B)):
        obj = hablado[j] / hablado[-1] * largo[-1]; K = [n] if j == len(B) - 1 else [k for k in range(1, n) if abs(largo[k] - obj) < 32]
        for k in K:
            best = None
            for i in range(max(0, j - 4), j):
                if any(B[q][1] - B[q][0] > .24 for q in range(i + 1, j)): continue      # un silencio largo siempre es corte
                for k0 in range(max(0, k - 16), k):
                    if (i, k0) not in MJ: continue
                    d = B[j][0] - B[i][1]; e = (largo[k] - largo[k0]) / largo[-1] * hablado[-1]
                    if not .45 < d / e < 2.1: continue
                    q = (i, j, k0, k)
                    if q not in memo: memo[q] = 1.4 * abs(np.log(d / e)) * min(1, d)
                    c = MJ[i, k0][0] + memo[q] + (0 if j == len(B) - 1 else (0 if fin(k) else .9) - (.35 if fin(k) else 0)) + .12 * (j - i - 1) + .25 * sum(fin(z) for z in range(k0 + 1, k))
                    if best is None or c < best[0]: best = (c, (i, k0))
            if best: MJ[j, k] = best
    r = []; q = (len(B) - 1, n)
    while q != (0, 0): p = MJ[q][1]; r.append((p, q)); q = p
    r = r[::-1]
    # retoque: cada corte puede correrse un par de palabras si así se parece más a la voz
    K = [p[1] for p, q in r] + [n]; T = [(B[p[0]][1], B[q[0]][0]) for p, q in r]; C_ = {}
    def co(i, k0, k1):
        if (i, k0, k1) not in C_: C_[i, k0, k1] = coste(a, ws[k0:k1], *T[i])[1] * (T[i][1] - T[i][0]) if k1 > k0 else 99
        return C_[i, k0, k1]
    for vuelta in range(2):
        for i in range(1, len(T)):
            K[i] = min([k for k in range(K[i] - 2, K[i] + 3) if K[i - 1] < k < K[i + 1]], key=lambda k: co(i - 1, K[i - 1], k) + co(i, k, K[i + 1]) + (0 if fin(k) else .22))
    out = []; tr = []
    for i, (t0, t1) in enumerate(T):
        st, c = coste(a, ws[K[i]:K[i + 1]], t0, t1); st = st or list(np.linspace(t0, t1, K[i + 1] - K[i], endpoint=False)); st[0] = t0; st = [max(s, t0 + .05 * q) for q, s in enumerate(st)]; tr.append(dict(t0=t0, t1=t1, i0=K[i], i1=K[i + 1])); print(f"{i:2d} {t0:6.2f}-{t1:6.2f} coste {c:.2f}", " ".join(f"{s:.2f}·{w}" for s, w in zip(st, ws[K[i]:K[i + 1]])))
        for q, s in enumerate(st): k = K[i] + q; out.append([round(s, 3), round(st[q + 1] if q + 1 < len(st) else t1, 3), ws[k], P[k][3]])
    json.dump(dict(dur=D, trozos=tr, pal=out), open(sys.argv[3], "w"), ensure_ascii=False)
