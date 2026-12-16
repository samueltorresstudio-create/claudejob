# recortar86.py: acorta las pausas de la voz de ElevenLabs (el usuario: «hay un montón de pausas, ajústalo bien») y la
# coloca sobre el vídeo: → audio/voz86_recortada.wav + audio/words86.json (tiempos finales, los que usa video86.py).
# v19: pausas casi nulas (frase .08, puntuación .05, coma 0, suspense .14), corte +.04.
# (antes) Pausas: dentro de frase tras coma .10 s, tras «…/:/./?/!» .15, entre frases .20; suspense «brilla… brilla…» y «negra…» .26. Voz al 104 %.
# Huecos que pide la imagen (v18c, el usuario: «muchísimas pausas»): frase 2 a 0,75 s del final de la 1 (¡pum! + ¡ping!); +0,10 s antes de los cortes; «¡Zas!» 1,30 s tras «vuelve» (vuelo de la gorra).
# (tras el ¡ping!, como el clip medido); antes de los cortes (frases 10 y 12) un respiro; «¡Zas!» 1,55 s después de «vuelve» (el vuelo de la gorra).
import json, os, re, numpy as np, soundfile as sf
H = os.path.dirname(os.path.abspath(__file__)) + '/../audio/'
TEMPO = 1.04                                   # un 4 % más ágil (no se nota) para quedar en 61–71 s
import subprocess; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', H + 'voz86.wav', '-af', f'atempo={TEMPO}', H + 'voz86_tempo.wav'], check=True)
a, sr = sf.read(H + 'voz86_tempo.wav'); R = [[w[0] / TEMPO, w[1] / TEMPO, w[2], w[3]] for w in json.load(open(H + 'words86_voz.json'))]
# tramos de voz = palabras seguidas sin pausa (> .1 s) entre ellas
ch = [[R[0]]]
for w in R[1:]:
    if w[0] - ch[-1][-1][1] > .1: ch.append([w])
    else: ch[-1].append(w)
def gap_after(c, nxt):
    w = c[-1][2]
    if c[-1][3] != nxt[0][3]: return .08          # v19 (el usuario: «mini pausas entre las palabras, no es fluido»): todo pegado
    if w in ('negra…', 'brilla…'): return .14
    if re.search(r'[…:.?!»]$', w): return .05
    return .0
PAD = .05                                       # aire que se conserva a cada lado de la voz
out_t = 0.0; place = []                         # (t_original_inicio, t_original_fin, t_salida_inicio)
for k, c in enumerate(ch):
    s0, s1 = c[0][0] - PAD, c[-1][1] + PAD
    if k: out_t = place[-1][2] + (place[-1][1] - place[-1][0]) - 2 * PAD + gap_after(ch[k - 1], c)
    li, w0 = c[0][3], c[0][2]
    if li == 1 and c[0] is [x for x in R if x[3] == 1][0]: out_t = max(out_t, place[-1][2] + place[-1][1] - place[-1][0] - PAD + .75 - PAD)   # v18c: tras el ¡pum! y el ¡ping! (0,75 s), no 2,5 s
    if li in (9, 11) and c[0] is [x for x in R if x[3] == li][0]: out_t += .04
    if li == 14 and w0 == '¡Zas!':
        vu = next(x for x in R if x[3] == 13 and x[2] == 'vuelve')
        pv = next(p for p in place if p[0] <= vu[0] <= p[1]); out_t = max(out_t, pv[2] + vu[0] - pv[0] + 1.30)
    place.append((s0, s1, out_t))
N = int((place[-1][2] + place[-1][1] - place[-1][0] + .3) * sr); v = np.zeros(N); fade = int(.012 * sr)
for s0, s1, t in place:
    seg = a[max(0, int(s0 * sr)):int(s1 * sr)].copy(); seg[:fade] *= np.linspace(0, 1, fade); seg[-fade:] *= np.linspace(1, 0, fade)
    i = int(t * sr); v[i:i + len(seg)] += seg[:len(v) - i]
W = []
for c, (s0, s1, t) in zip(ch, place):
    for w in c: W.append([w[0] - s0 + t, w[1] - s0 + t, w[2], w[3]])
# v19: silencios reales dentro de los tramos (la alineación los mete en las palabras, p. ej. «lucecita, despiértame»):
# todo silencio medido > MAXS se recorta a MAXS (tras «negra…/brilla…» a .14); los huecos de acción (> .5 s) se respetan.
MAXS = .08; hp = int(.01 * sr)
e = np.array([np.sqrt((v[i:i + hp] ** 2).mean()) for i in range(0, len(v) - hp, hp)]); sil = e < e.max() * .02
cuts = []; i = 0
while i < len(sil):
    if not sil[i]: i += 1; continue
    j = i
    while j < len(sil) and sil[j]: j += 1
    t0, t1 = i / 100, j / 100; d = t1 - t0
    prev = [w for w in W if w[1] <= t0 + .12]
    lim = .14 if prev and prev[-1][2] in ('negra…', 'brilla…') else MAXS
    if lim < d < .5 and i > 0 and j < len(sil): cuts.append((t0 + lim / 2, t1 - lim / 2))   # quita el centro del silencio
    i = j
keep = []; last = 0
for c0, c1 in cuts: keep.append((last, c0)); last = c1
keep.append((last, len(v) / sr))
xf = int(.004 * sr); parts = []
for k0, k1 in keep:
    seg = v[int(k0 * sr):int(k1 * sr)].copy()
    if len(seg) > 2 * xf: seg[:xf] *= np.linspace(0, 1, xf); seg[-xf:] *= np.linspace(1, 0, xf)
    parts.append(seg)
v = np.concatenate(parts)
def remap(t):
    q = t
    for c0, c1 in cuts:
        if t >= c1: q -= c1 - c0
        elif t > c0: q -= t - c0
    return q
W = [[round(remap(a0), 3), round(remap(a1), 3), w, li] for a0, a1, w, li in W]
print('silencios recortados', len(cuts), round(sum(c1 - c0 for c0, c1 in cuts), 2), 's')
# v20 (el usuario: «entre "este soldado" y "ata su fusil" hay una mini pausa»): la cola floja de «soldado» (≈.6–.84 s) se quita
# y el principio se retrasa lo mismo, así desde «ata» todo queda en el mismo sitio (no hace falta volver a renderizar el resto).
_so = next(w for w in W if w[2] == 'soldado'); _at = next(w for w in W if w[2] == 'ata')
_c1 = _at[0] + .02; _c0 = _c1 - .24; _d = _c1 - _c0
_x = int(.004 * sr); _h = v[:int(_c0 * sr)].copy(); _h[-_x:] *= np.linspace(1, 0, _x)
_t = v[int(_c1 * sr):].copy(); _t[:_x] *= np.linspace(0, 1, _x)
v = np.concatenate([np.zeros(len(v) - len(_h) - len(_t)), _h, _t])
W = [[round(a0 + _d, 3), round(min(a1 + _d, _at[0]), 3), w, li] if a1 <= _at[0] + 1e-6 and li == 0 else [a0, a1, w, li] for a0, a1, w, li in W]
sf.write(H + 'voz86_recortada.wav', v, sr)
json.dump(W, open(H + 'words86.json', 'w'), ensure_ascii=False)
print('voz recortada', round(len(v) / sr, 2), 's · última palabra', W[-1][1])
