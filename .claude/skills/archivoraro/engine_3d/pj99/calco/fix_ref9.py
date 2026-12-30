# Retoques a mano de las caras del ref9 donde el calco automático falla (baja resolución): se ejecuta después de trace_ref9.py
import json, re, math
C = json.load(open('caras_ref9.json'))
U = lambda x, y: (590 + (x - 230) * 1.875, 775 + (y - 230) * 1.875)   # px de la hoja big4 (460 px = 2,3 r) -> unidades de cabeza
def poly(p): return 'M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in p) + 'Z'
def ell(cx, cy, rx, ry, a=0): return poly([(cx + rx * math.cos(q) * math.cos(a) - ry * math.sin(q) * math.sin(a), cy + rx * math.cos(q) * math.sin(a) + ry * math.sin(q) * math.cos(a)) for q in [i / 28 * 2 * math.pi for i in range(28)]])
def stroke(pts, w):
    # polilínea suavizada (Catmull-Rom) con grosor w y puntas redondeadas
    P = []
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
        for k in range(8):
            t = k / 8; P.append(tuple(.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
    P.append(pts[-1]); L, R = [], []
    for i, (x, y) in enumerate(P):
        a, b = P[max(i - 1, 0)], P[min(i + 1, len(P) - 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1
        h = w / 2 * (0.55 + 0.45 * math.sin(math.pi * i / (len(P) - 1)))   # más fino en las puntas
        L.append((x - dy / n * h, y + dx / n * h)); R.append((x + dy / n * h, y - dx / n * h))
    return poly(L + R[::-1])
def sub(path): return re.findall(r'M[^Z]*Z', path)
def ys(sp): return [float(b) for a, b in re.findall(r'([\d.]+),([\d.]+)', sp)]
def xs(sp): return [float(a) for a, b in re.findall(r'([\d.]+),([\d.]+)', sp)]
def shift(sp, dx): return re.sub(r'([\d.]+),([\d.]+)', lambda m: f'{float(m.group(1)) + dx:.1f},{m.group(2)}', sp)
# general serio: solo el bigote calcado + ojos a mano (el ala del casco se colaba)
must = [s for s in sub(C['k_gen_serio']) if min(ys(s)) > 790]
C['k_gen_serio'] = ' '.join(must + [ell(*U(200, 210), 30, 38), ell(*U(318, 215), 30, 38)])
# pícaro: falta la ceja izquierda
V = lambda x, y: (590 + (x - 143) * 3.027, 775 + (y - 143) * 3.027)   # px de la hoja cmp antigua (285 px = 2,3 r)
C['k_picaro'] = ' '.join([s for s in sub(C['k_picaro']) if min(ys(s)) > 640] + [stroke([V(124, 76), V(143, 70), V(162, 82)], 26), stroke([V(168, 72), V(193, 66), V(220, 72)], 24)])
# sonrisa con dientes: boca calcada (sin la raya de la barbilla) + ojos y cejas a mano
mouth = [s for s in sub(C['k_sonrisaD']) if min(ys(s)) > 775 and (max(xs(s)) - min(xs(s))) > 60]
C['k_sonrisaD'] = ' '.join(mouth + [ell(*U(237, 190), 22, 33), ell(*U(355, 195), 22, 33),
    stroke([U(205, 137), U(245, 122), U(285, 132)], 15), stroke([U(335, 140), U(360, 128), U(385, 140)], 15)])
# ojos cerrados contento hablando: boca calcada + ojos cerrados a mano; todo 0,33 r a la izquierda (cabeza girada)
dx = -122; mouth = [shift(s, dx) for s in sub(C['k_contento_habla']) if min(ys(s)) > 690]
C['k_contento_habla'] = ' '.join(mouth + [stroke([(x + dx, y) for x, y in (U(180, 116), U(232, 108), U(285, 128))], 20),
                                   stroke([(x + dx, y) for x, y in (U(330, 120), U(378, 110), U(425, 130))], 20)])
# boca de dientes de k_contento_habla: caja redondeada con rejilla (el calco pierde los dientes por tamaño)
b = [s for s in sub(C['k_contento_habla']) if min(ys(s)) > 690]
X = [x for s in b for x in xs(s)]; Y = [y for s in b for y in ys(s)]; x0, x1, y0, y1 = min(X), max(X), min(Y), max(Y)
def rrect(x0, y0, x1, y1, rr):
    P = []
    for cx, cy, a0 in ((x1 - rr, y0 + rr, -90), (x1 - rr, y1 - rr, 0), (x0 + rr, y1 - rr, 90), (x0 + rr, y0 + rr, 180)):
        P += [(cx + rr * math.cos(math.radians(a0 + k * 15)), cy + rr * math.sin(math.radians(a0 + k * 15))) for k in range(7)]
    return poly(P)
w, h = x1 - x0, y1 - y0; teeth = []
for i in range(3):
    for j in range(2):
        tx0 = x0 + w * (.14 + i * .25); ty0 = y0 + h * (.2 + j * .32)
        teeth.append(rrect(tx0, ty0, tx0 + w * .2, ty0 + h * .26, 6))
C['k_contento_habla'] = ' '.join([s for s in sub(C['k_contento_habla']) if min(ys(s)) <= 690] + [rrect(x0, y0, x1, y1, min(w, h) * .3)] + teeth)
json.dump(C, open('caras_ref9.json', 'w')); print(sorted(C))
