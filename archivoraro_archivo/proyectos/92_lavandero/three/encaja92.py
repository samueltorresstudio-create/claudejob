#!/usr/bin/env python3
"""encaja92.py VOZ.mp3 TALLER → coloca la voz de ElevenLabs sobre los tiempos con los que YA esta pintado el video (no hay que repintar).
Reconoce la voz (sherpa-onnx, modelo en /tmp/asr87m, ver 87_bombas_rebote/audio/reconocer87.py), la parte por frases en sus silencios y lleva cada frase a su sitio;
si no cabe, la acelera como mucho un 7 %. Sale: TALLER/voz.wav y TALLER/wVoz.json (palabras para los subtitulos). Luego: bash final92.sh TALLER."""
import difflib, glob, json, os, re, subprocess, sys, unicodedata, wave
import numpy as np, sherpa_onnx
MP3, TW = sys.argv[1:3]
import video92 as V
MAXT = float(os.environ.get("MAXT", 1.07)); SR = 48000
def lee(sr, *f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", MP3, *f, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
a = lee(SR); b = lee(16000); D = len(a) / SR
h = SR // 100; m = len(a) // h; e = np.sqrt((a[:m * h].reshape(m, h) ** 2).mean(1)); s = e < e.max() * .014; SIL = []; i = 0
while i < m:
    if s[i]:
        j = i
        while j < m and s[j]: j += 1
        if j - i >= 9: SIL.append((i / 100, j / 100))
        i = j
    else: i += 1
d = glob.glob("/tmp/asr87m/sherpa*/")[0]; R = sherpa_onnx.OfflineRecognizer.from_nemo_ctc(model=glob.glob(d + "*.onnx")[0], tokens=d + "tokens.txt", num_threads=2)
cut = [0]
for x, y in SIL:
    if y - x >= .2 and (x + y) / 2 - cut[-1] > 6: cut.append((x + y) / 2)
cut.append(D); O = []
sp = lambda w: re.sub(r"[^a-zñ]", "", unicodedata.normalize("NFD", w.lower().replace("ñ", "~")).encode("ascii", "ignore").decode().replace("~", "ñ"))
txt = ""
for c0, c1 in zip(cut, cut[1:]):
    st = R.create_stream(); st.accept_waveform(16000, b[int(c0 * 16000):int(c1 * 16000)]); R.decode_stream(st); r = st.result; txt += r.text + " "
    for t, k in zip(r.timestamps, r.tokens): O += [(c, c0 + t) for c in sp(k)]
PAL = [(w[2], w[3], w[0], w[1]) for w in V.WORDS]; big = "".join(sp(p[0]) for p in PAL); sm = difflib.SequenceMatcher(None, big, "".join(o[0] for o in O), autojunk=False)
print("oido:", txt); print("parecido con el guion:", round(sm.ratio(), 3)); assert sm.ratio() > .85, "la voz no dice este guion"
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
G = [0] + sorted(k for k in CORTE if re.search(r"[….,:»?!]$", PAL[k - 1][0]) and (PAL[k][1] != PAL[k - 1][1] or CORTE[k][1] - CORTE[k][0] > .12)) + [len(PAL)]
print("frases que empiezan sin silencio delante:", [l + 1 for l in range(1, len(V.LINES)) if next(k for k, p in enumerate(PAL) if p[1] == l) not in G])
o = np.zeros(int((V.TOT + 4) * SR)); W = []; fin = 0; err = []; vel = []
for g0, g1 in zip(G, G[1:]):
    s0, s1 = max(0, INI[g0] - .03), FIN[g1 - 1] + .05; dur = s1 - s0; nueva = g0 == 0 or PAL[g0][1] != PAL[g0 - 1][1]
    obj = PAL[g0][2] - .03; t = max(0, obj, fin + (.10 if nueva else .04)); t = t if nueva else min(t, fin + .42)
    lim = (PAL[g1][2] - .06) if g1 < len(PAL) else V.TOT - .4; v = min(MAXT, max(1, dur / max(.2, lim - t)))
    x = lee(SR, "-af", f"atrim={s0:.3f}:{s1:.3f},asetpts=PTS-STARTPTS" + (f",atempo={v:.4f}" if v > 1.004 else "")).astype(float).copy(); f = int(.008 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
    i0 = int(t * SR); o[i0:i0 + len(x)] += x; err.append((round(t - obj, 2), PAL[g0][0])); vel.append(v)
    W += [[round(t + (INI[k] - s0) / v, 3), round(t + (FIN[k] - s0) / v, 3), PAL[k][0], PAL[k][1]] for k in range(g0, g1)]; fin = t + dur / v
    print(f"{PAL[g0][1] + 1:2d} {t:6.2f} ({t - obj:+.2f}) x{v:.2f}  " + " ".join(p[0] for p in PAL[g0:g1]))
for k in range(len(W) - 1): W[k][1] = min(W[k][1], W[k + 1][0])
json.dump(W, open(TW + "/wVoz.json", "w"), ensure_ascii=False); o *= .9 / np.abs(o).max(); o = o[:int(V.TOT * SR)]
with wave.open(TW + "/voz.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o * 32767).astype(np.int16).tobytes())
print("voz original", round(D, 2), "video", V.TOT, "acaba", round(fin, 2), "peor desfase", max(err, key=lambda q: abs(q[0])), "aceleradas", sum(v > 1.004 for v in vel), "de", len(vel), "silencios totales", round(sum(y - x for x, y in SIL), 1))
