# tomas85.py — elige la mejor toma de cada bloque de voz: Whisper sobre cada toma, cuenta las palabras que no coinciden con el texto
# (y avisa si sobra algo al principio/final, p. ej. restos de la referencia). Gana la de menos fallos; si empatan, la más corta.
# Uso (venv con faster-whisper, dentro de la carpeta de la voz): python tomas85.py  → imprime la lista «b0_tX.wav,b1_tY.wav,…»
import json, re, unicodedata, difflib, glob
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel
B = json.load(open('bloques.json')); m = WhisperModel('small', device='cpu', compute_type='int8')
nrm = lambda s: re.sub(r'[^a-z0-9ñ]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
best = []
for b, txt in enumerate(B):
    A = [nrm(w) for w in txt.split() if nrm(w)]; res = []
    for f in sorted(glob.glob(f'b{b}_t*.wav')):
        a, sr = sf.read(f); a16 = np.interp(np.arange(int(len(a) * 16000 / sr)) / 16000, np.arange(len(a)) / sr, a).astype(np.float32)
        seg, _ = m.transcribe(a16, language='es', beam_size=5); H = [nrm(w) for s in seg for w in s.text.split() if nrm(w)]
        sm = difflib.SequenceMatcher(None, A, H, autojunk=False); err = sum(max(i2 - i1, j2 - j1) for t, i1, i2, j1, j2 in sm.get_opcodes() if t != 'equal')
        res.append((err, len(a) / sr, f)); print(b, f, 'fallos', err, f'{len(a) / sr:.1f}s', [(t, A[i1:i2], H[j1:j2]) for t, i1, i2, j1, j2 in sm.get_opcodes() if t != 'equal'], flush=True)
    best.append(min(res)[2])
print(','.join(best))
