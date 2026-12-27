#!/usr/bin/env python3
"""encaja.py VOZ.mp3 palabras.json DURACION_VIDEO CARPETA → coloca la voz de ElevenLabs sobre un vídeo YA hecho, sin tocar las imágenes (los subtítulos van grabados en ellas).
palabras.json = salida de «videoNN.py words». Cada frase va a su sitio y se estira o encoge un poco (MINT..MAXT) para seguir los subtítulos. Sale CARPETA/voz.wav y wVoz.json.
Pide: pip install sherpa-onnx + modelo en /tmp/asr87m (ver 87_bombas_rebote/audio/reconocer87.py). Con SOLO=1 solo dice qué se oye y el parecido."""
import difflib, glob, json, os, re, subprocess, sys, unicodedata, wave
import numpy as np, sherpa_onnx
MP3, WJ, TOT, TW = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
MAXT = float(os.environ.get("MAXT", 1.07)); MINT = float(os.environ.get("MINT", .95)); PA, PB, G1, G2 = [float(x) for x in os.environ.get("AIRE", ".03,.05,.10,.05").split(",")]; SR = 48000      # AIRE = margen antes y después de cada trozo y hueco mínimo entre frases y dentro de la frase
def lee(sr, *f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", MP3, *f, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
a = lee(SR); b = lee(16000); D = len(a) / SR; WO = json.load(open(WJ))
h = SR // 100; m = len(a) // h; e = np.sqrt((a[:m * h].reshape(m, h) ** 2).mean(1)); s = e < e.max() * .014; SIL = []; i = 0
while i < m:
    if s[i]:
        j = i
        while j < m and s[j]: j += 1
        if j - i >= 7: SIL.append((i / 100, j / 100))
        i = j
    else: i += 1
d = glob.glob("/tmp/asr87m/sherpa*/")[0]; R = sherpa_onnx.OfflineRecognizer.from_nemo_ctc(model=glob.glob(d + "*.onnx")[0], tokens=d + "tokens.txt", num_threads=2)
cut = [0]
for x, y in SIL:
    if y - x >= .2 and (x + y) / 2 - cut[-1] > 6: cut.append((x + y) / 2)
cut.append(D); O = []; txt = ""
sp = lambda w: re.sub(r"[^a-zñ]", "", unicodedata.normalize("NFD", w.lower().replace("ñ", "~")).encode("ascii", "ignore").decode().replace("~", "ñ"))
for c0, c1 in zip(cut, cut[1:]):
    st = R.create_stream(); st.accept_waveform(16000, b[int(c0 * 16000):int(c1 * 16000)]); R.decode_stream(st); r = st.result; txt += r.text + " "
    for t, k in zip(r.timestamps, r.tokens): O += [(c, c0 + t) for c in sp(k)]
PAL = [(w[2], w[3], w[0], w[1]) for w in WO]; big = "".join(sp(p[0]) for p in PAL); sm = difflib.SequenceMatcher(None, big, "".join(o[0] for o in O), autojunk=False)
print("parecido con el guion:", round(sm.ratio(), 3))
if os.environ.get("SOLO"): print("oido:", txt); sys.exit()
print("oido:", txt); assert sm.ratio() > .85, "la voz no dice este guion"
M = {x + q: O[y + q][1] for x, y, L in sm.get_matching_blocks() for q in range(L)}; ch = np.interp(range(len(big)), sorted(M), [M[k] for k in sorted(M)])
INI = []; n = 0
for p in PAL: INI.append(float(ch[n])); n += len(sp(p[0]))
CORTE = {}
for x, y in SIL:
    if x < .03 or y > D - .03: continue
    k = min(range(1, len(PAL)), key=lambda k: abs(INI[k] - y) + (0 if re.search(r"[….,:»?!]$", PAL[k - 1][0]) else .25))
    if abs(INI[k] - y) < .5 and (k not in CORTE or y - x > CORTE[k][1] - CORTE[k][0]): CORTE[k] = (x, y)
z0 = SIL[0][1] if SIL and SIL[0][0] < .03 else 0; z1 = SIL[-1][0] if SIL and SIL[-1][1] > D - .03 else D
for k, (x, y) in CORTE.items(): INI[k] = y
INI[0] = z0; FIN = [min(INI[k + 1], CORTE[k + 1][0]) if k + 1 in CORTE else INI[k + 1] for k in range(len(PAL) - 1)] + [z1]
G = [0] + sorted(k for k in CORTE if re.search(r"[….,:»?!]$", PAL[k - 1][0]) and (PAL[k][1] != PAL[k - 1][1] or CORTE[k][1] - CORTE[k][0] > .07)) + [len(PAL)]
o = np.zeros(int((TOT + 4) * SR)); W = []; fin = 0; vel = []; N = len(G) - 1
DUR = [FIN[G[i + 1] - 1] + PB - max(0, INI[G[i]] - PA) for i in range(N)]; OBJ = [PAL[G[i]][2] - PA for i in range(N)]; GAP = [.0] + [G1 if PAL[G[i]][1] != PAL[G[i] - 1][1] else G2 for i in range(1, N)]
# reparto: busca los inicios que menos se separan de los subtítulos sin pisar frases (programación dinámica en pasos de 10 ms, adelanto máx. ADEL)
ADEL = float(os.environ.get("ADEL", .30)); T = np.arange(0, int(TOT * 100)); INF = 1e9; C = np.full((N, len(T)), INF); B = np.zeros((N, len(T)), int); dmin = [x / MAXT for x in DUR]
for i in range(N):
    q = T / 100 - OBJ[i]; c = np.where(q < 0, 6 * q ** 2 + 1.2 * -q, 4 * q ** 2 + .8 * q) + np.where(q < -ADEL, INF, 0); c = np.where(T / 100 + dmin[i] > TOT - .15, INF, c)
    if i == 0: C[0] = c; continue
    ac = np.minimum.accumulate(C[i - 1]); ar = np.maximum.accumulate(np.where(C[i - 1] <= ac, T, 0)); sh = int(np.ceil((dmin[i - 1] + GAP[i]) * 100))
    p = T - sh; C[i] = np.where(p >= 0, ac[np.maximum(p, 0)], INF) + c; B[i] = np.where(p >= 0, ar[np.maximum(p, 0)], 0)
k = int(np.argmin(C[-1])); assert C[-1][k] < INF, "la voz no cabe ni acelerada"; TS = [0] * N
for i in range(N - 1, -1, -1): TS[i] = k / 100; k = B[i][k]
for i in range(N):
    g0, g1 = G[i], G[i + 1]; s0 = max(0, INI[g0] - PA); s1 = FIN[g1 - 1] + PB; t = TS[i]; tope = (TS[i + 1] - GAP[i + 1] if i + 1 < N else TOT - .12) - t
    quiere = PAL[g1 - 1][3] - PAL[g0][2] + PA + PB; v = min(MAXT, max(DUR[i] / tope, max(MINT, DUR[i] / max(.2, quiere)) if DUR[i] < quiere else min(1.0 if DUR[i] <= tope else MAXT, 9), MINT))
    if DUR[i] > quiere: v = min(MAXT, max(v, DUR[i] / max(.2, quiere)))
    x = lee(SR, "-af", f"atrim={s0:.3f}:{s1:.3f},asetpts=PTS-STARTPTS" + (f",rubberband=tempo={v:.4f}:pitchq=quality" if abs(v - 1) > .004 else "")).astype(float).copy(); x = x[:int((DUR[i] / v + .04) * SR)]; f = int(.008 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
    i0 = int(t * SR); o[i0:i0 + len(x)] += x; vel.append(v)
    W += [[round(t + (INI[k] - s0) / v, 3), round(t + (FIN[k] - s0) / v, 3), PAL[k][0], PAL[k][1]] for k in range(g0, g1)]
    print(f"{PAL[g0][1] + 1:2d} {t:6.2f} ({t - OBJ[i]:+.2f}) x{v:.2f}  " + " ".join(p[0] for p in PAL[g0:g1]))
for k in range(len(W) - 1): W[k][1] = min(W[k][1], W[k + 1][0])
json.dump(W, open(TW + "/wVoz.json", "w"), ensure_ascii=False); o *= .9 / np.abs(o).max(); o = o[:int(TOT * SR)]
with wave.open(TW + "/voz.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o * 32767).astype(np.int16).tobytes())
q = np.array([W[k][0] - PAL[k][2] for k in range(len(W))]); mal = [(round(float(x), 2), PAL[k][0], round(PAL[k][2], 1)) for k, x in enumerate(q) if abs(x) > .35]
print(f"voz original {D:.2f} s · vídeo {TOT} s · acaba {W[-1][1]:.2f} · desfase con el subtítulo: medio {np.abs(q).mean():.2f}, peor {q[np.abs(q).argmax()]:+.2f} s · velocidad {min(vel):.2f}–{max(vel):.2f} · palabras a más de 0,35 s: {len(mal)}", mal[:25])
