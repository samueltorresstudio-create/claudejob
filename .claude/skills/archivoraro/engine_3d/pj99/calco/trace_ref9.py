# Calco de caras del vídeo de referencia «árbol falso 1.ª GM» (ref9). Uso: python3 trace_ref9.py <carpeta_frames>
# Cada cara: fotograma (s), centro y radio de la cabeza en px nativos 384x832, límites verticales (en radios).
import sys, json, cv2, numpy as np
D = sys.argv[1]
F = {  # nombre: (t, cx, cy, r, lo, hi)
 'k_risa':       ('11.5', 53.3, 327.1, 49, -.6, .6),
 'k_picaro':     ('13.5', 137.7, 311.5, 76, -.5, .6),
 'k_gen_serio':  ('21.75', 151.8, 284.5, 82, -.38, .56),
 'k_gen_rabia':  ('36.5', 187.8, 357.5, 49, -.55, .6),
 'k_sudor':      ('32.5', 238.2, 259.5, 75, -.6, .6),
 'k_hastio':     ('33.0', 287.9, 229.2, 84, -.5, .6),
 'k_satisfecho': ('33.75', 265.9, 335.8, 107, -.6, .6),
 'k_preocupado': ('27.25', 125.4, 558.0, 61, -.35, .6),
 'k_ojosO':      ('26.25', 168.6, 490.4, 49, -.38, .5),
 'k_sonrisaD':   ('9.0', 334.2, 308.0, 49, -.55, .45),
 'k_tenso':      ('9.0', 55.1, 467.6, 38, -.55, .5),
 'k_asombro':    ('15.5', 60.6, 308.4, 42, -.5, .5),
 'k_pasmado':    ('21.75', 343.4, 247.8, 52, -.55, .6),
 'k_contento_habla': ('11.25', 79.0, 355.0, 32, -.6, .6),
}
TH = 60; S = 8; out = {}; dbg = []
OPT = {'k_gen_serio': {'clip': .95, 'rmax': 1.0, 'lo': -.3, 'solid': 1}, 'k_gen_rabia': {'clip': .95, 'rmax': 1.0, 'lo': -.45, 'solid': 1}, 'k_picaro': {'th': 25, 'vmax': 175}, 'k_satisfecho': {'clip': .8}, 'k_preocupado': {'lo': -.22}, 'k_sonrisaD': {'th': 20, 'vmax': 175}, 'k_pasmado': {'xhi': .72}, 'k_contento_habla': {'th': 25, 'lo': -.7, 'vmax': 175}}
for n, (t, cx, cy, r, lo, hi) in F.items():
    o = OPT.get(n, {}); lo = o.get('lo', lo); th = o.get('th', TH); clip = o.get('clip', .86); rmax = o.get('rmax', .84); xhi = o.get('xhi', 9); vmax = o.get('vmax', 150)
    im = cv2.imread(f'{D}/f_{t}.png')
    x0, y0 = int(cx - 1.3 * r), int(cy - 1.3 * r); w = int(2.6 * r)
    pad = cv2.copyMakeBorder(im, 400, 400, 400, 400, cv2.BORDER_REPLICATE)
    cr = pad[y0 + 400:y0 + 400 + w, x0 + 400:x0 + 400 + w]
    big = cv2.resize(cr, (w * S, w * S), interpolation=cv2.INTER_CUBIC)
    v = cv2.GaussianBlur(cv2.cvtColor(big, cv2.COLOR_BGR2HSV)[..., 2], (0, 0), S * .6)
    bh = cv2.morphologyEx(v, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(S * r * .35) | 1,) * 2))
    m = ((bh > th) & (v < vmax)).astype(np.uint8) * 255
    xx, yy = np.mgrid[0:w * S, 0:w * S][::-1] / S - 1.3 * r
    m[~((xx ** 2 + yy ** 2 < (clip * r) ** 2) & (yy > lo * r) & (yy < hi * r) & (xx < xhi * r))] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((S * 2,) * 2, np.uint8))
    cs, hier = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); paths = []
    P = lambda c: 'M' + 'L'.join(f'{590 + (x / S - 1.3 * r) / r * 375:.1f},{775 + (y / S - 1.3 * r) / r * 375:.1f}' for x, y in cv2.approxPolyDP(c, S * .3, True).reshape(-1, 2).astype(float)) + 'Z'
    for i, c in enumerate(cs):
        if hier[0][i][3] != -1: continue
        X = c[:, 0, 0] / S - 1.3 * r; Y = c[:, 0, 1] / S - 1.3 * r
        if (X ** 2 + Y ** 2).max() > (rmax * r) ** 2 or abs(X.mean()) > .6 * r: continue
        if cv2.contourArea(c) < (S * r * .05) ** 2: continue
        paths.append(P(c)); j = hier[0][i][2]
        while j != -1 and not o.get('solid'):
            if cv2.contourArea(cs[j]) > (S * r * .012) ** 2: paths.append(P(cs[j]))
            j = hier[0][j][0]
    out[n] = ' '.join(paths)
    t2 = cv2.resize(cv2.cvtColor(m, cv2.COLOR_GRAY2BGR) // 2 + big // 2, (240, 240)); cv2.putText(t2, n, (4, 16), 0, .5, (0, 0, 255), 1); dbg.append(t2)
json.dump(out, open('caras_ref9.json', 'w'))
dbg += [np.zeros_like(dbg[0])] * (21 - len(dbg))
cv2.imwrite(f'{D}/dbg9.jpg', np.vstack([np.hstack(dbg[i * 7:i * 7 + 7]) for i in range(3)]))
print({k: v.count('M') for k, v in out.items()})
