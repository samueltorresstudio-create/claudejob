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
# REPARTO (27-12-2026, el usuario: «Ajusta las pausas»): cada pausa busca parecerse a la que hizo él en su audio; la voz puede ir hasta HOLG s separada del subtítulo sin coste.
# Los golpes (¡BUM!, ¡Pam!, clic…) van clavados a la imagen y el silencio de antes de un ¡BUM! es a propósito. Se elige a la vez inicio y velocidad de cada trozo.
o = np.zeros(int((TOT + 4) * SR)); W = []; N = len(G) - 1; P_ = .02; HOLG = float(os.environ.get("HOLG", .16)); LIM = float(os.environ.get("LIM", .45)); PASO = .02; T = np.arange(0, TOT, PASO); INF = 1e9
A0 = [INI[G[i]] for i in range(N)]; A1 = [FIN[G[i + 1] - 1] for i in range(N)]; OBJ = np.array([PAL[G[i]][2] for i in range(N)]); FOB = np.array([PAL[G[i + 1] - 1][3] for i in range(N)]); VS = np.round(np.arange(MINT, MAXT + .001, .01), 3)
golpe = [bool(re.match(r"^¡(BUM|Pam|plof)", PAL[G[i]][0]) or PAL[G[i]][0].startswith("clic")) for i in range(N)]; bum = [PAL[G[i]][0].startswith("¡BUM") for i in range(N)]
nat = [0] + [float(np.clip(A0[i] - A1[i - 1], .10 if PAL[G[i]][1] != PAL[G[i] - 1][1] else .06, .38)) for i in range(1, N)]
des = lambda q, h: 14 * np.maximum(0, np.abs(q) - h) ** 2 + .15 * np.abs(q) + np.where(np.abs(q) > LIM, 60 * (np.abs(q) - LIM), 0)
C = np.full((N, len(T)), INF); BT = np.zeros((N, len(T)), int); BV = np.zeros((N, len(T)), int); nv = len(VS)      # C[i][t] = mejor coste con el trozo i EMPEZANDO en t
C[0] = des(T - OBJ[0], .05) + np.where(T < .05, 5, 0); GA = np.arange(int(round(.04 / PASO)), int(2.4 / PASO)); gs = GA * PASO
for i in range(1, N):
    gc = np.where(gs < nat[i], 9 * (nat[i] - gs) ** 2 / nat[i] ** 2 * .35, 5 * (gs - nat[i]) ** 2 + 1.2 * np.maximum(0, gs - nat[i] - .12))
    if PAL[G[i]][1] == 0: gc = gc * 2.2      # la pausa del gancho no se aprieta
    if bum[i]: gc = np.where(gs < .5, 3 * (.5 - gs), 0)
    base = des(T - OBJ[i], .04 if golpe[i] else HOLG) * (3 if golpe[i] else 1)
    for a, v in enumerate(VS):
        L = (A1[i - 1] - A0[i - 1]) / v; nl = int(round(L / PASO)); fin_ = T + nl * PASO; cc = C[i - 1] + .22 * ((v - 1) / .06) ** 2 + .5 * des(fin_ - FOB[i - 1], HOLG + .08)
        for x, g in enumerate(GA):
            sh = nl + g; c = cc[:len(T) - sh] + gc[x] + base[sh:]; m = c < C[i][sh:]; C[i][sh:][m] = c[m]; BT[i][sh:][m] = np.arange(len(T) - sh)[m]; BV[i][sh:][m] = a
best = min(((C[-1][k] + .22 * ((v - 1) / .06) ** 2, k, a) for a, v in enumerate(VS) for k in range(len(T)) if T[k] + (A1[-1] - A0[-1]) / v < TOT - .15)); assert best[0] < INF, "la voz no cabe"
TS = [0] * N; VE = [0] * N; k = best[1]; VE[-1] = VS[best[2]]
for i in range(N - 1, 0, -1): TS[i] = T[k]; VE[i - 1] = VS[BV[i][k]]; k = BT[i][k]
TS[0] = T[k]; vel = VE; pau = []
for i in range(N):
    g0, g1 = G[i], G[i + 1]; v, t = VE[i], TS[i]; s0 = max(0, A0[i] - P_); s1 = min(D, A1[i] + P_ + .02)
    x = lee(SR, "-af", f"atrim={s0:.3f}:{s1:.3f},asetpts=PTS-STARTPTS" + (f",rubberband=tempo={v:.4f}:pitchq=quality" if abs(v - 1) > .004 else "")).astype(float).copy(); x = x[:int(((s1 - s0) / v + .02) * SR)]; f = int(.008 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
    i0 = max(0, int((t - (A0[i] - s0) / v) * SR)); o[i0:i0 + len(x)] += x
    W += [[round(t + (INI[k] - A0[i]) / v, 3), round(t + (FIN[k] - A0[i]) / v, 3), PAL[k][0], PAL[k][1]] for k in range(g0, g1)]
    fa = TS[i - 1] + (A1[i - 1] - A0[i - 1]) / VE[i - 1] if i else 0; pau.append(t - fa)
    print(f"{PAL[g0][1] + 1:2d} {t:6.2f} ({t - OBJ[i]:+.2f}) x{v:.2f} pausa {t - fa:.2f} (la suya {A0[i] - A1[i - 1] if i else 0:.2f})  " + " ".join(p[0] for p in PAL[g0:g1]))
for k in range(len(W) - 1): W[k][1] = min(W[k][1], W[k + 1][0])
json.dump(W, open(TW + "/wVoz.json", "w"), ensure_ascii=False); o *= .9 / np.abs(o).max(); o = o[:int(TOT * SR)]
with wave.open(TW + "/voz.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o * 32767).astype(np.int16).tobytes())
q = np.array([W[k][0] - PAL[k][2] for k in range(len(W))]); mal = [(round(float(x), 2), PAL[k][0], round(PAL[k][2], 1)) for k, x in enumerate(q) if abs(x) > .35]
print("pausas: menores de 0,08 s:", sum(x < .08 for x in pau[1:]), "· mayores de 0,5 s:", [(round(float(TS[i]), 1), round(float(pau[i]), 2)) for i in range(1, N) if pau[i] > .5])
print(f"voz original {D:.2f} s · vídeo {TOT} s · acaba {W[-1][1]:.2f} · desfase con el subtítulo: medio {np.abs(q).mean():.2f}, peor {q[np.abs(q).argmax()]:+.2f} s · velocidad {min(vel):.2f}–{max(vel):.2f} · palabras a más de 0,35 s: {len(mal)}", mal[:25])
