"""alinear87.py — voz del 87: asr87.json (reconocedor sherpa-onnx, ver reconocer87.py) → words87_voz.json (tiempos de la voz original, pegados a los silencios reales)
y recorte de pausas → voz87.mp3/voz87.wav + words87.json (los que usa v3/video87.py). GAP = pausa que se deja; HU = huecos que pide la imagen {línea: segundos antes de esa línea}."""
import json, os, re, sys, subprocess, unicodedata, numpy as np, soundfile as sf
H = os.path.dirname(os.path.abspath(__file__)) + '/'; src = open(H + '../v3/video87.py').read(); ns = {}; i = src.index('GUION = ['); exec(src[i:src.index('def provisional')], ns); G = ns['GUION']
WS = [(li, w) for li, l in enumerate(G) for w in l.split()]; A = json.load(open(H + 'asr87.json'))
sp = lambda w: re.sub(r'[^a-zñ]', '', unicodedata.normalize('NFD', w.lower().replace('ñ', '~')).encode('ascii', 'ignore').decode().replace('~', 'ñ'))
T = []; k = 0; big = ''.join(sp(w) for _, w in WS); ch = []      # casa letra a letra (el reconocedor junta o parte alguna palabra)
for t, w, e in A:
    q = sp(w); q = q[len(q) // 2:] if len(q) > 1 and q[:len(q) // 2] == q[len(q) // 2:] else q
    ch += [(t + (max(e, t) - t) * j / max(1, len(q) - 1) if len(q) > 1 else t) for j in range(len(q))]
import difflib; oid = ''; 
for t, w, e in A: q = sp(w); oid += q[len(q) // 2:] if len(q) > 1 and q[:len(q) // 2] == q[len(q) // 2:] else q
assert len(oid) == len(ch); sm = difflib.SequenceMatcher(None, big, oid, autojunk=False); print('parecido con el guion', round(sm.ratio(), 4)); m = {}
for x, y, L in sm.get_matching_blocks():
    for r in range(L): m[x + r] = ch[y + r]
ch = list(np.interp(range(len(big)), sorted(m), [m[r] for r in sorted(m)]))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', H + 'voz87_original.mp3', '-ac', '1', '-ar', '44100', '/tmp/voz87_o.wav'], check=True); a, sr = sf.read('/tmp/voz87_o.wav'); h = int(.005 * sr)
e = np.array([np.sqrt((a[i:i + h] ** 2).mean()) for i in range(0, len(a) - h, h)]); s = e < e.max() * .012; P = []; i = 0
while i < len(s):
    if s[i]:
        j = i
        while j < len(s) and s[j]: j += 1
        if j - i >= 18: P.append((i * .005, j * .005))
        i = j
    else: i += 1
n = 0; ST = []
for li, w in WS: ST.append(ch[n]); n += len(sp(w))
for q0, q1 in P:       # cada silencio es de la palabra cuyo comienzo está más cerca de su final
    if q0 < .05 or q1 > len(a) / sr - .1: continue
    b = min(range(1, len(ST)), key=lambda j: abs(ST[j] - q1 + .05) + (0 if re.search(r'[.,:…?!»]$', WS[j - 1][1]) else .25))
    if abs(ST[b] - q1) < .45: ST[b] = q1
ST[0] = P[0][1] if P[0][0] < .05 else ST[0]
for j in range(1, len(ST)):
    if ST[j] < ST[j - 1] + .05: print('orden', WS[j - 1][1], round(ST[j - 1], 2), WS[j][1], round(ST[j], 2)); ST[j] = ST[j - 1] + .06
W = []
for j, (li, w) in enumerate(WS):
    fin = ST[j + 1] if j + 1 < len(ST) else 66.33
    for q0, q1 in P:
        if ST[j] + .04 < q0 < fin and q1 >= fin - .02: fin = q0
    W.append([ST[j], fin, w, li])
json.dump([[round(x, 3), round(y, 3), w, l] for x, y, w, l in W], open(H + 'words87_voz.json', 'w'), ensure_ascii=False)
HU = json.loads(sys.argv[1]) if len(sys.argv) > 1 else {}
def gap(j):
    w, li = W[j][2], W[j][3]
    if W[j + 1][3] != li: return HU.get(str(W[j + 1][3]), .20)
    return .24 if '…' in w else .17 if w.strip('»')[-1] in '.?!' else .13
cuts = []      # (desde, hasta, pausa nueva)
for j in range(len(W) - 1):
    d = W[j + 1][0] - W[j][1]
    if d > .09: cuts.append((W[j][1], W[j + 1][0], min(d, gap(j)) if W[j + 1][3] == W[j][3] else gap(j)))
out = []; W2 = []; pos = .10; f = int(.006 * sr); seg0 = max(0, W[0][0] - .02); out.append(np.zeros(int(pos * sr))); lim = [seg0] + [x for c in cuts for x in c[:2]] + [W[-1][1] + .15]; sh = []
for k in range(len(cuts) + 1):
    x0, x1 = lim[2 * k], lim[2 * k + 1]; g = cuts[k][2] if k < len(cuts) else 0; tail = min(g / 2, .08); head = .03 if k else 0; q = a[int((x0 - head) * sr):int((x1 + tail) * sr)].copy(); q[:f] *= np.linspace(0, 1, f); q[-f:] *= np.linspace(1, 0, f)
    sh.append((x0, x1, pos)); out.append(q); L = (x1 - x0) + g; rest = L - (len(q) / sr - head); nx = .03 if k < len(cuts) else 0; out.append(np.zeros(max(0, int(round((rest - nx) * sr))))); pos += L
for x, y, w, l in W: x0, x1, p = next(z for z in sh if z[0] - 1e-6 <= x < z[1] + 1e-6); W2.append([round(p + x - x0, 3), round(p + min(y, x1) - x0, 3), w, l])
v = np.concatenate(out); sf.write(H + 'voz87.wav', v, sr); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', H + 'voz87.wav', '-b:a', '192k', H + 'voz87.mp3'], check=True); json.dump(W2, open(H + 'words87.json', 'w'), ensure_ascii=False)
print('pausas recortadas', len(cuts), '· antes', round(W[-1][1], 2), '· ahora', W2[-1][1], '· audio', round(len(v) / sr, 2))
