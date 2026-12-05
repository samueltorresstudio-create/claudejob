# Crea voice80.js (SCRIPT + VOICE) a partir de las palabras de Whisper de la voz del usuario (voz80_words.json).
# Cada plano empieza en una palabra (índice) y se corta .08 s antes de ella.
import json
W = json.load(open('voz80_words.json'))
CUTS = [0, 7, 12, 21, 30, 41, 47, 56, 60, 73, 82, 94, 103, 112, 121, 125, 131, 142, 151, 158, 170, 176, 182, 189, 196, 206, 209, 215, 225, 236, 241, 249, 253, 259]
TOTAL, TAIL = json.load(open('tmap80.json'))['total'] if __import__('os').path.exists('tmap80.json') else 84.0, .55
starts = [0.0] + [round(W[i][0] - .08, 2) for i in CUTS[1:]]
S, B = [], []
for k, i0 in enumerate(CUTS):
    i1 = CUTS[k + 1] if k + 1 < len(CUTS) else len(W)
    ws = W[i0:i1]; st = starts[k]; en = starts[k + 1] if k + 1 < len(CUTS) else TOTAL
    txt = ' '.join(w[2].strip() for w in ws)
    S.append({'sc': 'p%02d' % (k + 1), 'say': txt, 'cap': txt.upper(), 'pause': .1})
    B.append({'start': st, 'd': round(en - st, 3), 'lead': round(ws[0][0] - st, 3), 'vdur': round(ws[-1][1] - ws[0][0], 3), 'words': [round(w[0] - st, 3) for w in ws]})
open('voice80.js', 'w').write('window.SCRIPT=' + json.dumps(S, ensure_ascii=False) + ';\nwindow.VOICE=' + json.dumps({'beats': B, 'total': TOTAL, 'tail': TAIL}) + ';\n')
for s, b in zip(S, B): print(s['sc'], b['start'], b['d'], s['say'])
