# alinear85.py — une los bloques de voz, saca con Whisper el tiempo de cada palabra del guion y los tiempos del vídeo.
# Uso (venv con faster-whisper): python alinear85.py guion.txt grupos.json "b0.wav,b1.wav,..." salida_dir
#   → salida_dir/voz85.wav (24 kHz), words85.json [[t0,t1,palabra,línea]], durs.txt (17 duraciones), boom.txt «BOOM1 BOOM2»
# Regla de los tiempos (la misma que la versión anterior): T0[línea] = inicio de su primera palabra − 0,15 s (la línea 0 empieza en 0);
# la última línea dura hasta 1,4 s después de su última palabra. BOOM1/BOOM2 = inicio de «bum» en las líneas 13 y 16.
import sys, os, json, re, unicodedata, difflib, subprocess
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel
GF, GRF, BL, OUT = sys.argv[1:5]; os.makedirs(OUT, exist_ok=True)
L = [l for l in open(GF).read().split('\n')[3:] if l.strip()]; assert len(L) == 17
G = json.load(open(GRF)); files = BL.split(',')
SR = 24000; GAP = .32
def trim(a, th=.01):
    i = np.where(np.abs(a) > th)[0]; return a[max(0, i[0] - int(.03 * SR)): i[-1] + int(.12 * SR)] if len(i) else a
parts = []
for k, f in enumerate(files):
    a, sr = sf.read(f); assert sr == SR; a = trim(a.astype(np.float32))
    parts.append(a);
    if k < len(files) - 1: parts.append(np.zeros(int(GAP * SR), np.float32))
voz = np.concatenate(parts); sf.write(os.path.join(OUT, 'voz85.wav'), voz, SR)
print('voz', round(len(voz) / SR, 2), 's')
# Whisper sobre el audio entero (array a 16 kHz)
a16 = np.interp(np.arange(int(len(voz) * 16000 / SR)) / 16000, np.arange(len(voz)) / SR, voz).astype(np.float32)
m = WhisperModel('small', device='cpu', compute_type='int8')
seg, _ = m.transcribe(a16, language='es', word_timestamps=True, beam_size=5)
WW = [(w.start, w.end, w.word.strip()) for s in seg for w in s.words]
nrm = lambda s: re.sub(r'[^a-z0-9ñ]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
GW = [(w, li) for li, l in enumerate(L) for w in l.split()]
A = [nrm(w) for w, _ in GW]; B = [nrm(w[2]) for w in WW]
sm = difflib.SequenceMatcher(None, A, B, autojunk=False); T = [None] * len(GW)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        for k in range(i2 - i1): T[i1 + k] = WW[j1 + k][:2]
    elif tag == 'replace' and j2 > j1:   # reparte el tramo de Whisper entre las palabras del guion
        t0, t1 = WW[j1][0], WW[j2 - 1][1]; n = i2 - i1
        for k in range(n): T[i1 + k] = (t0 + (t1 - t0) * k / n, t0 + (t1 - t0) * (k + 1) / n)
mal = [GW[i][0] for i in range(len(GW)) if T[i] is None]
for i in range(len(T)):   # huecos: interpolar entre vecinos
    if T[i] is None:
        p = T[i - 1][1] if i else 0; q = next((T[j][0] for j in range(i + 1, len(T)) if T[j]), p + .3); T[i] = (p, p + (q - p) * .5)
diff = [(tag, A[i1:i2], B[j1:j2]) for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != 'equal']
W = [[round(T[i][0], 2), round(T[i][1], 2), GW[i][0], GW[i][1]] for i in range(len(GW))]
json.dump(W, open(os.path.join(OUT, 'words85.json'), 'w'), ensure_ascii=False)
st = [0.0] + [min(w[0] for w in W if w[3] == l) - .15 for l in range(1, 17)]
end = max(w[1] for w in W) + 1.4
D = [round(st[i + 1] - st[i], 2) for i in range(16)] + [round(end - st[16], 2)]
open(os.path.join(OUT, 'durs.txt'), 'w').write(','.join(map(str, D)))
bum = [w[0] for w in W if nrm(w[2]) == 'bum']
open(os.path.join(OUT, 'boom.txt'), 'w').write(f'{bum[0]:.2f} {bum[1]:.2f}')
print('DURS', ','.join(map(str, D)), 'TOTAL', round(sum(D), 2), 'BOOM', bum)
print('diferencias guion/Whisper:', diff if diff else 'ninguna')
