# 6 caras (5 nuevas + sorpresa mejorada) dibujadas en vector con trazo de pincel como las aprobadas.
# Coordenadas directas de cabeza (centro 590,775; r 375). Disposición de las aprobadas: ojos x≈520/705, y≈815; cejas y≈700; boca y≈965.
import math, json
def poly(P): return 'M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in P) + 'Z'
def cr(pts, n=14, closed=False):
    P = pts + pts[:3] if closed else [pts[0]] + pts + [pts[-1]]; out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n; out.append(tuple(.5 * (2 * p1[j] + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
    if not closed: out.append(pts[-1])
    return out
def E(x, y, rx, ry, rot=0):
    a = math.radians(rot); return poly([(x + rx * math.cos(q) * math.cos(a) - ry * math.sin(q) * math.sin(a), y + rx * math.cos(q) * math.sin(a) + ry * math.sin(q) * math.cos(a)) for q in [i / 48 * 2 * math.pi for i in range(48)]])
def B(pts): return poly(cr(pts, 14, True))
def S(pts, w, taper=.62):
    w *= 1.25
    # pincel: grueso en el centro, punta fina y redondeada en los extremos
    P = cr(pts, 16) if len(pts) > 2 else [(pts[0][0] + (pts[1][0] - pts[0][0]) * k / 24, pts[0][1] + (pts[1][1] - pts[0][1]) * k / 24) for k in range(25)]
    n = len(P); Lf, Rt, H = [], [], []
    for i, (x, y) in enumerate(P):
        a, b = P[max(i - 1, 0)], P[min(i + 1, n - 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1
        h = w / 2 * (1 - taper + taper * math.sin(math.pi * i / (n - 1)) ** .7); H.append((dx / d, dy / d, h))
        Lf.append((x - dy / d * h, y + dx / d * h)); Rt.append((x + dy / d * h, y - dx / d * h))
    def cap(c, tx, ty, h):
        b0 = math.atan2(ty, tx); return [(c[0] + h * math.cos(b0 + math.pi / 2 - math.pi * k / 8), c[1] + h * math.sin(b0 + math.pi / 2 - math.pi * k / 8)) for k in range(1, 8)]
    tx, ty, h = H[-1]; end = cap(P[-1], tx, ty, h); tx, ty, h = H[0]; st = cap(P[0], -tx, -ty, h)
    return poly(Lf + end + Rt[::-1] + st)
def RR(x0, y0, x1, y1, r):
    P = []
    for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        P += [(cx + r * math.cos(math.radians(a0 + k * 15)), cy + r * math.sin(math.radians(a0 + k * 15))) for k in range(7)]
    return poly(P)
def M(pts): return [(1180 - x, y) for x, y in pts]          # espejo respecto al centro de la cara (x=590)
def ojo(x, y, rx=24, ry=34, brillo=True):                  # ojo negro ovalado con brillo blanco (hueco)
    o = [E(x, y, rx, ry)]
    if brillo: o.append(E(x - rx * .32, y - ry * .38, rx * .3, ry * .24))
    return o
F = {}
# SORPRESA (mejorada): cejas muy arriba y arqueadas, ojos grandes con brillo, boca «O» abierta
F['k_sorpresa'] = [S([(462, 688), (515, 650), (572, 676)], 26), S(M([(462, 688), (515, 650), (572, 676)]), 26),
                   *ojo(520, 808, 27, 42), *ojo(660, 808, 27, 42), E(590, 968, 33, 45), E(590, 958, 18, 26)]
F['k_sorpresa'][-1] = E(590, 980, 20, 18)   # lengua/hueco abajo: la «O» se lee abierta
# PREOCUPADO: cejas con la punta interior subida, ojos pequeños, boca ondulada
F['k_preocupado'] = [S([(462, 735), (515, 720), (568, 688)], 24), S(M([(462, 735), (515, 720), (568, 688)]), 24),
                     *ojo(522, 815, 20, 29), *ojo(658, 815, 20, 29),
                     S([(536, 982), (562, 962), (590, 976), (618, 962), (644, 982)], 18, .4)]
# GUIÑO: ojo izquierdo cerrado ^, derecho abierto; una ceja baja y la otra arriba; sonrisa ladeada
F['k_guino'] = [S([(470, 742), (518, 746), (566, 758)], 24), S([(614, 708), (666, 684), (716, 704)], 24),
                S([(480, 826), (520, 796), (560, 824)], 21, .45), *ojo(662, 812, 24, 35),
                B([(548, 946), (600, 958), (650, 938), (664, 932), (640, 978), (596, 992), (560, 975)])]
# MIEDO: cejas de pena muy marcadas, ojos blancos con pupila pequeña, mueca de dientes
F['k_miedo'] = [S([(455, 712), (510, 700), (566, 656)], 26), S(M([(455, 712), (510, 700), (566, 656)]), 26),
                E(520, 812, 36, 42), E(520, 812, 25, 31), E(522, 816, 10, 11),
                E(660, 812, 36, 42), E(660, 812, 25, 31), E(658, 816, 10, 11),
                RR(530, 940, 650, 996, 20)] + [RR(541 + i * 27.5, 950 + j * 22, 541 + i * 27.5 + 22, 950 + j * 22 + 16, 5) for i in range(4) for j in range(2)]
# DUDOSO: ceja izquierda baja y recta, la derecha muy subida; ojo izq. con párpado caído; boca torcida a un lado
F['k_dudoso'] = [S([(462, 748), (515, 752), (570, 760)], 24), S([(612, 700), (664, 664), (716, 690)], 25),
                 S([(488, 806), (556, 802)], 15, .35), E(522, 824, 21, 19), *ojo(662, 812, 22, 32),
                 S([(540, 984), (596, 978), (648, 954)], 20, .5)]
# CARCAJADA: ojos ^ ^ apretados, cejas arriba, boca muy abierta en D con dientes de arriba
F['k_carcajada'] = [S([(468, 712), (518, 690), (566, 706)], 23), S(M([(468, 712), (518, 690), (566, 706)]), 23),
                    S([(476, 832), (520, 794), (562, 830)], 22, .45), S(M([(476, 832), (520, 794), (562, 830)]), 22, .45),
                    B([(520, 928), (590, 936), (660, 928), (650, 978), (620, 1012), (590, 1020), (560, 1012), (530, 978)]),
                    RR(544, 937, 636, 956, 6)]
out = {k: ' '.join(v) for k, v in F.items()}
open('../caras_nuevas.js', 'w').write('// caras_nuevas.js (07-12-2026): k_sorpresa (mejorada), k_preocupado, k_guino, k_miedo, k_dudoso, k_carcajada.\n'
    '// Dibujadas en vector con trazo de pincel como las aprobadas (calco/caras_nuevas2.py). Cargar DESPUÉS de caras_calco.js (k_sorpresa sustituye a la antigua).\n'
    'Object.assign(CARAS_CALCO, ' + json.dumps(out) + ');\n')
print(list(out))
