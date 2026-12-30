# mk82.py check            → Whisper de cada b{i}_{k}.wav contra su texto (palabras mal)
# mk82.py join 0,0,1,0,0   → une las tomas elegidas (pausa .3 s) → voz82.wav, Whisper con palabras → words82.json + voice82.js
import sys, json, re, unicodedata, subprocess, difflib, os
import numpy as np, soundfile as sf
VZ = '/home/user/claudejob/archivoraro_archivo/proyectos/82_cabezas_carton/voz'
HERE = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(VZ + '/bloques.json')); LINES = json.load(open(HERE + '/lines82.json'))
norm = lambda w: re.sub(r'[^a-zñ]', '', unicodedata.normalize('NFD', w.lower()).encode('ascii', 'ignore').decode().replace('ñ', 'ñ'))
from faster_whisper import WhisperModel
WM = WhisperModel('small', device='cpu', compute_type='int8')
def load16(p):
    a = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'], capture_output=True).stdout
    return np.frombuffer(a, np.float32)
def words(p, prompt=None):
    seg, _ = WM.transcribe(load16(p), language='es', word_timestamps=True, initial_prompt=prompt, beam_size=5)
    return [(w.start, w.end, w.word.strip()) for s in seg for w in s.words]
if sys.argv[1] == 'check':
    for f in sorted(os.listdir(VZ)):
        mm = re.match(r'b(\d)_(\d)\.wav$', f)
        if not mm: continue
        i = int(mm.group(1)); W = words(VZ + '/' + f); a = [norm(x) for x in B[i].split()]; b = [norm(x[2]) for x in W]
        a = [x for x in a if x]; b = [x for x in b if x]
        bad = [(op, a[i1:i2], b[j1:j2]) for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b).get_opcodes() if op != 'equal']
        d = sf.info(VZ + '/' + f).duration
        print(f, round(d, 2), 's', 'MAL:' if bad else 'OK', bad if bad else '', '| empieza', round(W[0][0], 2) if W else '-', '| acaba', round(W[-1][1], 2) if W else '-')
    sys.exit()
# join
pick = [int(x) for x in sys.argv[2].split(',')]; GAP = float(os.environ.get('GAP', .32)); TEMPO = os.environ.get('TEMPO'); out = []; sr = 24000; offs = []; t = 0.0
for i, k in enumerate(pick):
    src = f'{VZ}/b{i}_{k}.wav'
    if TEMPO:
        tmp = HERE + f'/_t{i}.wav'; subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-af', f'atempo={TEMPO}', tmp], check=True); src = tmp
    a, sr = sf.read(src); a = a if a.ndim == 1 else a.mean(1)
    # recorta silencio de los bordes (umbral suave) dejando 60 ms
    e = np.abs(a) > .01; i0 = max(0, np.argmax(e) - int(.06 * sr)); i1 = min(len(a), len(a) - np.argmax(e[::-1]) + int(.12 * sr)); a = a[i0:i1]
    if i: out.append(np.zeros(int(GAP * sr))); t += GAP
    offs.append(t); out.append(a); t += len(a) / sr
lead = np.zeros(int(.15 * sr)); voz = np.concatenate([lead] + out); sf.write(HERE + '/voz82.wav', voz, sr)
W = words(HERE + '/voz82.wav', prompt=' '.join(LINES))
# alinear palabras del guion con las de Whisper
S = [(li, w) for li, L in enumerate(LINES) for w in L.split()]
a = [norm(w) for _, w in S]; b = [norm(x[2]) for x in W]
T = [None] * len(S)
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if op == 'equal':
        for q in range(i2 - i1): T[i1 + q] = (W[j1 + q][0], W[j1 + q][1])
    elif op == 'replace' and i2 - i1 == j2 - j1:
        for q in range(i2 - i1): T[i1 + q] = (W[j1 + q][0], W[j1 + q][1])
    elif op == 'replace' and j2 > j1:   # reparte el tramo de Whisper entre las palabras del guion
        s0, s1 = W[j1][0], W[j2 - 1][1]
        for q in range(i2 - i1): T[i1 + q] = (s0 + (s1 - s0) * q / (i2 - i1), s0 + (s1 - s0) * (q + 1) / (i2 - i1))
miss = [i for i, x in enumerate(T) if x is None]
for i in miss:   # interpola las que faltan
    p = next((T[j][1] for j in range(i - 1, -1, -1) if T[j]), 0); n = next((T[j][0] for j in range(i + 1, len(T)) if T[j]), p + .3)
    T[i] = (p + .02, max(p + .1, n - .02))
print('palabras sin casar:', len(miss), [S[i][1] for i in miss])
out = []
for li, L in enumerate(LINES):
    ws = [[round(T[i][0], 3), round(T[i][1], 3), S[i][1]] for i in range(len(S)) if S[i][0] == li]
    out.append({'t0': ws[0][0], 't1': ws[-1][1], 'w': ws})
dur = len(voz) / sr
json.dump(out, open(HERE + '/words82.json', 'w'), ensure_ascii=False)
open(HERE + '/voice82.js', 'w').write('window.LINES=' + json.dumps(out, ensure_ascii=False) + ';window.TOTAL=' + str(round(out[-1]['t1'] + 1.2, 2)) + ';\n')
print('voz', round(dur, 2), 's; total vídeo', round(out[-1]['t1'] + 1.2, 2))
for li, L in enumerate(out): print(li, L['t0'], L['t1'], LINES[li][:50])
