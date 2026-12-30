# Caras del vídeo de referencia del árbol falso REDIBUJADAS a mano con formas vectoriales limpias
# (el calco por píxeles salía tembloroso y confundía el bigote con la boca).
# Unidades L = décimas de radio de cabeza; ojos en y=0. Salida: ../caras_ref9.js
import math, json
K = 1.45   # en nuestra cabeza los rasgos van más grandes que en el fotograma (proporción de la referencia)
def X(x): return 590 + 37.5 * K * x
def Y(y): return 775 + 37.5 * K * (y + .3)
def poly(P): return 'M' + 'L'.join(f'{X(x):.1f},{Y(y):.1f}' for x, y in P) + 'Z'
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
def R(x, y, rx, ry, w): return E(x, y, rx + w / 2, ry + w / 2) + ' ' + E(x, y, rx - w / 2, ry - w / 2)   # aro (evenodd)
def B(pts): return poly(cr(pts, 14, True))                                                              # forma cerrada suave
def S(pts, w, taper=.3):
    # trazo de grosor casi uniforme, puntas redondeadas y algo afinadas (como rotulador)
    P = cr(pts, 16) if len(pts) > 2 else [(pts[0][0] + (pts[1][0] - pts[0][0]) * k / 20, pts[0][1] + (pts[1][1] - pts[0][1]) * k / 20) for k in range(21)]
    n = len(P); Lf, Rt, H = [], [], []
    for i, (x, y) in enumerate(P):
        a, b = P[max(i - 1, 0)], P[min(i + 1, n - 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1
        h = w / 2 * (1 - taper + taper * math.sin(math.pi * i / (n - 1))); H.append((dx / d, dy / d, h))
        Lf.append((x - dy / d * h, y + dx / d * h)); Rt.append((x + dy / d * h, y - dx / d * h))
    def cap(c, tx, ty, h, sgn):
        base = math.atan2(ty, tx); return [(c[0] + h * math.cos(base + sgn * (math.pi / 2 - math.pi * k / 8)), c[1] + h * math.sin(base + sgn * (math.pi / 2 - math.pi * k / 8))) for k in range(1, 8)]
    tx, ty, h = H[-1]; end = cap(P[-1], tx, ty, h, 1)
    tx, ty, h = H[0]; st = cap(P[0], -tx, -ty, h, 1)
    return poly(Lf + end + Rt[::-1] + st)
def RR(x0, y0, x1, y1, r):
    P = []
    for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        P += [(cx + r * math.cos(math.radians(a0 + k * 15)), cy + r * math.sin(math.radians(a0 + k * 15))) for k in range(7)]
    return poly(P)
def dientes(cx, cy, w, h, cols=3, rows=2, g=.16):
    # boca de caja redondeada con dientes blancos en rejilla (huecos)
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2; o = [RR(x0, y0, x1, y1, min(w, h) * .32)]
    tw, th = (w - g * (cols + 1)) / cols, (h - g * (rows + 1)) / rows
    for i in range(cols):
        for j in range(rows):
            a, b = x0 + g + i * (tw + g), y0 + g + j * (th + g); o.append(RR(a, b, a + tw, b + th, min(tw, th) * .3))
    return o
def sonrisa(top, bot, dientes_n=0, dy=.28):
    # boca abierta en media luna: borde de arriba (top) y de abajo (bot), de izquierda a derecha; dientes = huecos bajo el labio de arriba
    o = [poly(cr(top, 14) + cr(bot[::-1], 14)[1:-1])]
    if dientes_n:
        t = cr(top, 40); m = len(t); w = (t[-1][0] - t[0][0]) * .78 / dientes_n
        for k in range(dientes_n):
            i = int(m * (.13 + .74 * (k + .5) / dientes_n)); x, y = t[i]
            o.append(RR(x - w * .4, y + .1, x + w * .4, y + .1 + dy, .08))
    return o
def mirror(pts): return [(-x, y) for x, y in pts[::-1]]
# bigotes (pieza aparte, NO boca)
BIG_PTS = [(-5.3, 6.3), (-4.7, 4.5), (-3.1, 3.15), (-1.3, 2.6), (0, 2.95), (1.3, 2.6), (3.1, 3.15), (4.7, 4.5), (5.3, 6.3), (4.3, 5.35), (3.0, 4.45), (1.4, 4.05), (0, 4.2), (-1.4, 4.05), (-3.0, 4.45), (-4.3, 5.35)]
def shrink(P, k=.78, cy=None):
    cx = sum(p[0] for p in P) / len(P); cy = sum(p[1] for p in P) / len(P) if cy is None else cy
    return [(cx + (x - cx) * (1 - (1 - k) * .35), cy + (y - cy) * k) for x, y in P]
BIG_PTS = [(x * .88, y - 1.15) for x, y in BIG_PTS]
BIG_GENERAL = poly(cr(BIG_PTS, 10, True))
BIG_IN = [(-4.25, 4.55), (-3.85, 3.45), (-2.6, 2.38), (-1.1, 1.85), (0, 2.2), (1.1, 1.85), (2.6, 2.38), (3.85, 3.45), (4.25, 4.55),
          (3.6, 3.9), (2.5, 3.0), (1.2, 2.6), (0, 2.72), (-1.2, 2.6), (-2.5, 3.0), (-3.6, 3.9)]   # relleno gris dentro del borde negro
BIG_IN = [(x * .95, y + (.13 if i < 9 else -.13)) for i, (x, y) in enumerate(BIG_IN)]
BIG_GENERAL_GRIS = poly(cr(BIG_IN, 10, True))
GOTA = lambda x, y, s=1: [(x + s * a, y + s * b) for a, b in [(0, -1.5), (.55, -.4), (.8, .35), (.5, .95), (0, 1.12), (-.5, .95), (-.8, .35), (-.55, -.4)]]
BIG_RIZO = S([(x * .78, 3.2 + (y - 3.2) * .85) for x, y in [(-2.7, 3.6), (-2.2, 4.15), (-1.2, 4.05), (0, 3.25), (1.2, 4.05), (2.2, 4.15), (2.7, 3.6)]], .48, .35)
CARAS = {
 'k_risa': [S([(-4.0, .45), (-2.9, -.45), (-1.7, .4)], .5), S([(1.7, .4), (2.9, -.45), (4.0, .45)], .5),
            S([(-4.1, -2.6), (-3.0, -2.95), (-1.9, -2.7)], .42), S([(1.9, -2.7), (3.0, -2.95), (4.1, -2.6)], .42)]
           + sonrisa([(-3.4, 2.1), (0, 2.75), (3.4, 2.1)], [(-3.4, 2.1), (-1.8, 3.9), (0, 4.4), (1.8, 3.9), (3.4, 2.1)], 6),
 'k_picaro': [S([(-4.0, -3.5), (-2.9, -4.05), (-1.6, -3.45)], .55), S([(1.6, -2.45), (2.8, -2.65), (4.0, -2.4)], .5),
              S([(-4.1, -.95), (-2.8, -1.15), (-1.6, -.85)], .4), E(-2.85, -.3, .55, .68), S([(1.6, -.95), (2.9, -1.05), (4.1, -.85)], .4), E(2.65, -.35, .52, .64),
              B([(-.1, 2.6), (.9, 2.95), (1.75, 3.15), (.85, 3.75)])],
 'k_sudor': [S([(-4.2, -2.45), (-1.8, -2.85)], .75), S([(1.3, -3.05), (4.0, -3.35)], .8), S([(-4.0, -.15), (-1.8, -.5)], .6),
             S([(1.3, -.95), (3.9, -1.25)], .6), S([(2.0, -.3), (3.3, -.45)], .5), B([(-2.5, 3.7), (-.6, 2.85), (2.5, 2.0), (1.2, 3.0), (-.4, 3.75)])],
 'k_hastio': [S([(-4.0, -2.55), (-2.6, -2.9), (-1.4, -2.7)], .65), S([(1.2, -2.95), (2.6, -3.25), (3.9, -2.6)], .65),
              S([(-4.0, -.8), (-1.6, -.7)], .4), E(-2.3, -.25, .55, .55), S([(1.4, -.65), (3.9, -.4)], .4), E(3.15, -.05, .55, .55),
              B([(-.9, 3.15), (.1, 3.35), (.85, 3.9), (-.1, 3.7)])],
 'k_satisfecho': [S([(-4.0, -3.0), (-2.0, -3.15)], .8), S([(1.0, -2.7), (3.6, -3.45)], .8), S([(-4.0, -.25), (-2.0, -.6)], .6),
                  S([(1.0, -.7), (3.8, -1.25)], .6), S([(.5, 3.7), (1.35, 3.3), (1.9, 2.6)], .55)],
 'k_sonrisaD': [S([(-4.0, -2.5), (-3.0, -3.05), (-1.8, -2.65)], .4), S([(1.8, -2.65), (3.0, -3.05), (4.0, -2.5)], .4),
                E(-2.8, -.35, .42, .7), E(2.8, -.35, .42, .7)]
               + sonrisa([(-3.5, 2.0), (0, 2.85), (3.6, 1.8)], [(-3.5, 2.0), (-1.6, 3.6), (.2, 3.95), (2.0, 3.4), (3.6, 1.8)], 7, .24),
 'k_tenso': [S([(-4.0, -.55), (-1.8, -.55)], .5), S([(1.4, -1.05), (4.0, -1.15)], .5)] + dientes(.1, 3.2, 4.0, 2.3, 3, 2, .2),
 'k_asombro': [R(-2.6, 0, 1.5, 1.5, .42), R(2.6, 0, 1.5, 1.5, .42), E(-2.5, 0, .5, .5), E(2.5, 0, .5, .5),
               S([(-3.9, -2.3), (-2.6, -2.8), (-1.4, -2.1)], .45), S([(-.9, 3.85), (0, 3.45), (.95, 3.75)], .45)],
 'k_pasmado': [R(-2.6, 0, 1.5, 1.6, .42), R(2.6, 0, 1.5, 1.6, .42), E(-2.7, -.1, .36, .42), E(2.45, 0, .36, .42), E(0, 3.4, .55, .3)],
 'k_contento_habla': [S([(-4.0, .35), (-2.8, -.4), (-1.6, .25)], .5), S([(1.6, .25), (2.8, -.4), (4.0, .35)], .5),
                      S([(-3.8, -2.55), (-1.9, -2.8)], .45), S([(1.9, -2.8), (3.8, -2.55)], .45)] + dientes(0, 3.3, 3.2, 2.0, 3, 2, .2),
 # con bigote (como en la referencia) y variante _sb sin bigote, con boca pequeña
 'k_preocupado': [E(-2.4, 0, .6, .75), S([(1.3, -.95), (3.6, -.95)], .45), E(2.45, .1, .55, .65), BIG_RIZO],
 'k_ojosO': [R(-2.6, 0, 1.5, 1.5, .42), R(2.6, 0, 1.5, 1.5, .42), E(-2.8, -.1, .36, .36), E(2.45, .1, .36, .36), BIG_RIZO],
 'k_gen_serio': [E(-2.2, 0, .68, .92), E(2.2, 0, .68, .92), BIG_GENERAL],
 'k_gen_rabia': [S([(-4.0, -2.9), (-3.3, -2.35), (-2.4, -2.05), (-1.1, -1.25)], 1.0, .45), S([(1.1, -1.25), (2.4, -2.05), (3.3, -2.35), (4.0, -2.9)], 1.0, .45),
                 E(-2.2, .05, .58, .82), E(2.2, .05, .58, .82), BIG_GENERAL, B([(-1.4, 3.35), (0, 3.2), (1.4, 3.35), (.85, 4.25), (0, 4.45), (-.85, 4.25)])],
}
CARAS['k_preocupado_sb'] = CARAS['k_preocupado'][:-1] + [S([(-.8, 3.8), (0, 3.6), (.8, 3.85)], .45)]
CARAS['k_ojosO_sb'] = CARAS['k_ojosO'][:-1] + [S([(-.8, 3.8), (0, 3.55), (.8, 3.8)], .45)]
out = {k: ' '.join(v) for k, v in CARAS.items()}
# capas de color encima del negro: relleno gris del bigote y gota de sudor azul (con borde negro)
CAPAS = {'k_gen_serio': [['#a4a4aa', BIG_GENERAL_GRIS]], 'k_gen_rabia': [['#a4a4aa', BIG_GENERAL_GRIS]],
         'k_sudor': [['#bfe9ff', poly(cr(GOTA(-5.3, -1.2, .82), 8, True))]], 'k_hastio': [['#bfe9ff', poly(cr(GOTA(-5.0, -3.2, .82), 8, True))]]}
for k, x, y in (('k_sudor', -5.3, -1.2), ('k_hastio', -5.0, -3.2)): out[k] += ' ' + poly(cr(GOTA(x, y, 1.05), 8, True))
HOOK = r'''(function () { const prev = faceT; faceT = function (f, o, id) {
  const s = prev(f, o, id), C = CARAS_REF9_CAPAS[f]; if (!C) return s;
  const fx = v => v.toFixed(1), lk = o.look || [0, 0], dy = o.calcoDy ?? 0, K = o.calcoK ?? 1, sh = Math.max(-40, Math.min(40, lk[0] * 1.2));
  let g = `<g transform="translate(${fx(sh)},${fx(dy)}) translate(590,775) scale(${K}) translate(-590,-775)">` + C.map(([c, p]) => `<path d="${p}" fill="${c}" fill-rule="evenodd"/>`).join('') + '</g>';
  if (o.bigEyes) { const fdx = Math.max(-60, Math.min(60, lk[0] * 2.4)); g = `<g transform="translate(595,900) scale(${(1 / 1.16).toFixed(4)}) translate(-595,-900) translate(${fx(-fdx)},-18)">${g}</g>`; }
  return s + g; }; })();
'''
desc = '\n'.join(f'// {k}' for k in out)
js = ("// caras_ref9.js (07-12-2026): caras del vídeo de referencia del árbol falso (references/ref_arbol_ww1.md),\n"
      "// REDIBUJADAS a mano con formas vectoriales limpias (calco/dibujo_ref9.py). Cargar DESPUÉS de caras_calco.js.\n"
      "// Bigote = pieza aparte, nunca boca: k_gen_* llevan bigote de general; k_preocupado y k_ojosO llevan bigote rizado y su versión _sb va sin bigote.\n"
      + desc + "\nObject.assign(CARAS_CALCO, " + json.dumps(out) + ");\nconst CARAS_REF9_CAPAS = " + json.dumps(CAPAS) + ";\n" + HOOK)
open('../caras_ref9.js', 'w').write(js); json.dump(out, open('caras_ref9.json', 'w')); print(len(out), 'caras')
