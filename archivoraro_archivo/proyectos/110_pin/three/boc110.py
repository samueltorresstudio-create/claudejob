# boc110.py — BOCETOS DEL 110: python3 boc110.py salida.json [nombre,nombre]; luego PJN=1 TRAZO=1 node stills.js salida.json carpeta
# Manos: ('w', punto) = la mano toca ese punto del mundo · ('l', dx, dy) = libre, en metros desde los pies (dx a la derecha de la pantalla)
import json, math, random, sys
rad = math.radians; pi = math.pi
MD = dict(pi=(1.46, 800, 820), ri=(1.5, 790, 700), rp=(1.5, 790, 700))      # alto, h del cuerpo, pierna: igual que chars110_2d.js
_C = dict(alto=(1.44, 840, 880), fino=(1.45, 800, 860), ancho=(1.5, 800, 680), mayor=(1.49, 770, 700), fuerte=(1.46, 810, 800), largo=(1.42, 860, 930), redondo=(1.49, 790, 700), alta=(1.43, 820, 880), fina=(1.45, 790, 860), ancha=(1.49, 790, 700), mayora=(1.49, 770, 700), nino=(1.07, 650, 580))   # cuerpos de multitud110.js: alto, h, pierna
MD.update({v: _C[c] for c, L in dict(alta='v04 v12', fina='v06', ancha='v18', mayora='v20', nino='n01 n02', alto='v08 v19', fino='v02 v10 v17', ancho='v01 v11', mayor='v03 v09 v15 v24', fuerte='v07 v16 v22', largo='v14 v23 v25', redondo='v05 v13 v21').items() for v in L.split()})
def ejes(c):
    p, l = c[:3], c[3:6]; f = [l[i] - p[i] for i in range(3)]; n = math.sqrt(sum(v * v for v in f)); f = [v / n for v in f]; r = [-f[2], 0, f[0]]; n = math.hypot(r[0], r[2]); r = [v / n for v in r]
    return p, f, r, [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0]], 960 / math.tan(rad(c[6]) / 2)
def pr(c, q): p, f, r, u, k = ejes(c); d = [q[i] - p[i] for i in range(3)]; z = max(.05, sum(d[i] * f[i] for i in range(3))); return 540 + k * sum(d[i] * r[i] for i in range(3)) / z, 960 - k * sum(d[i] * u[i] for i in range(3)) / z, z, k / z
def mano(C, who, foot, q, lado, lean=0, hip=(0, 0), rot=0):
    H_, h, pi_ = MD[who]; a = pr(C, foot); b = pr(C, [foot[0], foot[1] + 1, foot[2]]); S = math.hypot(b[0] - a[0], b[1] - a[1]) * H_ / 1700; t = pr(C, q); _, _, r, u, _ = ejes(C); g = math.degrees(math.atan2(r[1], u[1])) + rot
    dx, dy = t[0] - a[0], t[1] - a[1]; c, s = math.cos(-rad(g)), math.sin(-rad(g)); X, Y = (dx * c - dy * s) / S, (dx * s + dy * c) / S; X += 595; Y += 2100; X -= hip[0]; Y -= hip[1]; py = 2220 - pi_; c, s = math.cos(-rad(lean)), math.sin(-rad(lean)); x, y = X - 595, Y - py; X, Y = 595 + x * c - y * s, py + x * s + y * c
    return [305 - X, Y - (2294 - h - pi_)] if lado == "L" else [X - 888, Y - (2304 - h - pi_)]
def libre(who, dx, dy, lado): H_, h, pi_ = MD[who]; s = 1700 / H_; X = 595 + dx * s; Y = 2100 - dy * s; return [305 - X, Y - (2294 - h - pi_)] if lado == "L" else [X - 888, Y - (2304 - h - pi_)]
O = lambda k, s=1, r=0, **x: dict(k=k + "110", s=s, r=r, **x)
def per(C, who, f, L, R, face, look=(0, 0), **k):
    o = {}; lean = k.get('lean', 0); hip = (k.get('legIK') or {}).get('hip', (0, 0)); rot = k.get('rot', 0)
    for a, q in (('L', L), ('R', R)):
        d = mano(C, who, f, q[1], a, lean, hip, rot) if q[0] == 'w' else libre(who, q[1], q[2], a); o[a] = dict(d=[round(v, 1) for v in d], hand='fist', **({} if q[-1] == 'det' else {'front': 1}))
    c = dict(who=who, id=k.pop('id', who), H=MD[who][0], foot=[round(v, 4) for v in f], pose=o, face=face, look=list(look), legIK=dict(hip=[0, 10], L=[0, 0], R=[0, 0], kneeOut=.2), zBias=.3); c.update(k)
    p = pr(C, f); h = pr(C, [f[0], f[1] + 2.05, f[2]]); print('  %-4s pies %4d,%4d  cabeza arriba %4d,%4d  alto %d%%' % (who, p[0], p[1], h[0], h[1], (p[1] - h[1]) / 19.2), file=sys.stderr); return c
def vec(w, x, z, look=(0, 0), y=0, **k): return dict(who=w, id=w, foot=[x, y, z], look=list(look), zBias=.3, **k)
ST = []
def plano(nombre, p, l, fov, f, **k):
    if len(sys.argv) > 2 and nombre not in sys.argv[2].split(','): return
    print(nombre, file=sys.stderr); C = list(p) + list(l) + [fov]; ST.append(dict(dict(name=nombre, t=1.3, hora=12.5, p=list(p), l=list(l), fov=fov, chars=f(C)), **k))
def cuerda(f, dx=0): return dict(t='cuerda94', pts=[[3.72, 9.5, 1.12], [f[0] + dx, f[1] + 1.05, f[2]]], w=.055, sag=[.0])
rn = random.Random(5)
def gotas(c, n, r, a, b, s=(.015, .05)):
    return [[c[0] + rn.uniform(-r, r) + a[0], c[1] + rn.uniform(-r, r) + a[1], c[2] + rn.uniform(0, b), rn.uniform(*s), rn.randint(1, 900), rn.uniform(0, 360), rn.uniform(1, 1.9)] for _ in range(n)]

# ---- F0 · 0,0 s: el brochazo. Pintor grande, colgado, con la brocha gigante
A0 = [3.98, 1.30, .85]
def f0(C): return [per(C, 'pi', A0, ('w', [3.60, 2.44, .9]), ('w', [3.92, 2.32, 1.0]), 'k_burla', (-.8, -.1), lean=-10, air=1.3, oL=O('brocha', 1.28, 101, cha=0), oR=dict(k='nada'), n=dict(tilt=-8),
    legIK=dict(hip=[0, 0], L=[-130, -230], R=[80, -50], rotL=34, rotR=-14, kneeOut=.5))]
plano('F0', (3.36, 1.95, 4.65), (3.36, 2.34, 0), 52, f0, cero=.285, tarjeta=None, bgfx=[cuerda(A0, -.08)],
    fx=[dict(t='vuela110', b=gotas([2.7, 2.5, .5], 30, .8, (0, .1), 1.7, (.012, .036)))])
# ---- F1 · 1 s: la cámara sale disparada hacia atrás; él vuela colgado de la cuerda y cierra el 0
A1 = [3.55, 2.35, 3.4]
def f1(C): return [per(C, 'pi', A1, ('l', -.50, 1.86), ('l', .62, 1.62), 'k_carcajada', (-.5, 0), rot=14, air=2.35, oL=O('brocha', 1.15, 150, cha=0), oR=dict(k='nada'), legIK=dict(hip=[0, 0], L=[-150, -120], R=[150, -190], rotL=26, rotR=-30, kneeOut=.4))]
plano('F1', (2.2, 2.6, 12.6), (1.75, 4.3, 0), 60, f1, cero=.82, tarjeta=None, bgfx=[cuerda(A1, .22)], fx=[dict(t='vuela110', b=gotas([2.9, 3.9, 3.6], 26, 1.0, (0, 0), 3, (.02, .06))), dict(t='tiron110', a=.9, c=[620, 900])])
# ---- F2 · 2 s: se lee la fachada entera; él, diminuto, colgado
A2 = [4.42, 4.35, .7]
def f2(C): return [per(C, 'pi', A2, ('l', -.42, 1.15), ('l', .55, 1.85), 'k_carcajada', (0, 0), rot=-5, air=4.35, oL=O('brocha', 1.0, 14), oR=dict(k='nada'), legIK=dict(hip=[0, 0], L=[-50, -60], R=[70, -120], rotL=14, rotR=-16, kneeOut=.4))]
plano('F2', (1.9, 2.4, 25.6), (1.62, 5.05, 0), 50, f2, bgfx=[cuerda(A2)], tarjeta=None)
# ---- F3 · 3 s: la tarjeta se queda colgada del cordel y toda la calle gira la cabeza
CAR = [.5, 1.35, 13.47]
def mira(C, x, y, z): a = pr(C, CAR); b = pr(C, [x, y + 1.6, z]); d = (a[0] - b[0], a[1] - b[1]); n = math.hypot(*d); return [round(.95 * d[0] / n, 2), round(.8 * d[1] / n, 2)]
FILAS = [(12.80, [('v02', -.46), ('v09', 1.50)]), (11.85, [('v05', -1.12), ('v10', -.02), ('v14', .86), ('v11', 2.14)]), (10.95, [('v16', -1.55), ('v12', -.62), ('v03', .42), ('v06', 1.36), ('v20', 2.02), ('v15', 2.92)]), (9.25, [('v01', -2.05), ('v19', -1.05), ('v08', -.10), ('v13', .92), ('v18', 1.80), ('v17', 2.60), ('v07', 3.45), ('v04', -1.6)])]
CS = ['k_sorpresa', 'k_pasmo', 'k_sorpresa', 'k_pillo', 'k_pasmo', 'k_sorpresa', 'k_contento']
def f3(C): return [vec(w, x, z, mira(C, x, 0, z), face=CS[(int(w[1:]) * 3) % 7], n=dict(tilt=round(-7 * mira(C, x, 0, z)[0], 1)), **(dict(oR=dict(k='nada')) if w in ('v07', 'v17', 'v04') else {})) for z, F in FILAS for w, x in F]
plano('F3', (.60, 4.25, 18.8), (.60, 3.30, 10), 61, f3, tarjeta=dict(r=[-.12, -.14, .06], s=1.25))
# ---- E4 · el rico, en su jardín y en su trono de oro, se parte de risa del vecino (la casa pintada, detrás)
T4 = [13.2, 0, 8.0]; SEN = dict(hip=[0, 130], L=[-120, -40], R=[120, -60], rotL=-22, rotR=24, kneeOut=.75)
def f4(C):
    a = math.atan2(C[0] - T4[0], C[2] - T4[2]); f = [T4[0] + .62 * math.sin(a), .20, T4[2] + .62 * math.cos(a)]
    return [per(C, 'ri', f, ('l', -.86, 1.42), ('l', .66, 1.30), 'k_carcajada', (-.5, -.1), lean=8, legIK=SEN, oL=O('dedo', 1, -62), oR=O('copa', .9, 16), n=dict(tilt=9)),
        per(C, 'pi', A2, ('l', -.42, 1.15), ('l', .55, 1.85), 'k_carcajada', (0, 0), rot=-5, air=4.35, id='pi2', oL=O('brocha', 1.0, 14), oR=dict(k='nada'))]
plano('E4', (16.9, 2.35, 12.6), (10.55, 2.42, 6.2), 56, f4, tarjeta=None, sinCordel=1, hide=['porche', 'reja'], trono=dict(p=T4, ry=.55), bgfx=[cuerda(A2)])
# ---- E4b · el mismo momento, de frente: mansión, coche de oro, fuente con su estatua y mayordomo
def f4b(C): return [per(C, 'ri', [13.2, .20, 8.66], ('l', -.80, 1.52), ('l', .62, 1.32), 'k_carcajada', (-.6, -.1), lean=-7, legIK=SEN, oL=O('dedo', 1, -70), oR=O('copa', .9, 14), n=dict(tilt=-9)), vec('v25', 14.95, 8.6, (-.5, .1))]
plano('E4b', (13.3, 2.3, 16.5), (13.32, 2.62, 5), 58, f4b, tarjeta=None, sinCordel=1, hide=['reja'])
# ---- COCHE · solo para verlo de cerca
plano('COCHE', (15.6, 1.55, 9.7), (11.05, .85, 4.2), 46, lambda C: [], tarjeta=None, sinCordel=1, hide=['reja', 'trono', 'casa', 'porche', 'pinta', 'ventL', 'viga'])
# ---- ESTATUA · solo para verla de cerca
plano('ESTATUA', (15.35, 2.55, 8.05), (16.38, 2.62, 4.0), 44, lambda C: [], tarjeta=None, sinCordel=1, hide=['reja', 'trono', 'coche'])
# ---- TRONO · solo para verlo de cerca
plano('TRONO', (15.05, 1.95, 11.9), (13.2, 1.62, 8.0), 50, lambda C: [], tarjeta=None, sinCordel=1, hide=['reja'], trono=dict(p=T4, ry=0))
# ---- E5 · el jardín lleno, de noche
def f5(C): return [vec('v13', -3.2, 6.9, y=-.36, agua=.50), vec('v02', -2.2, 7.1, y=-.34, agua=.50), vec('v01', 2.35, 6.7), vec('v15', 3.45, 6.6), vec('v21', -3.7, 2.2), vec('v22', -2.75, 2.0), vec('v23', -1.75, 2.2), vec('v18', -.75, 5.6, modo='anima', t=.3), vec('v04', .15, 5.2, modo='anima', t=.55), vec('v08', 1.05, 5.7, modo='anima', t=.1), vec('v12', 1.9, 5.0, modo='anima', t=.8), vec('v06', 2.6, 3.4), vec('v11', 3.6, 3.7), vec('v07', 3.75, 5.0), vec('v24', -3.9, 4.6), vec('v20', -1.9, 4.6), vec('v17', .45, 8.5, modo='anima', t=.4), vec('v14', 1.45, 8.7), vec('v16', -.7, 8.4), vec('v10', 3.1, 2.1), vec('v03', -2.9, 4.0), vec('v09', .4, 2.1), vec('v19', 1.4, 2.0)]
plano('E5', (.1, 7.0, 18.6), (.1, 3.0, 2), 54, f5, hora=22, fiesta=1, tarjeta=None, sinCordel=1)
# ---- E6 · el giro: de noche, en el cajero, le vibra el móvil: saldo, cero
R6 = [-15.72, 0, 10.0]
def f6(C): return [per(C, 'rp', R6, ('l', -.40, 1.10), ('l', .40, 1.70), 'k_panico', (-.7, .6), oL=O('movilV', 1.0, -8), oR=dict(k='nada'), lean=3, n=dict(tilt=6))]
plano('E6', (-16.38, 1.85, 14.3), (-16.38, 1.98, 7), 56, f6, hora=22, tarjeta=None, sinCordel=1, cajeroTxt=[['SALDO', 90], ['0,00 €', 170, '#ffd23c']])
# ================= SEGUNDA TANDA (31-12-2026): lo que falta de la historia =================
# ---- E7 · toda la calle hace cola en el cajero; los primeros ya salen con el dinero
def f7(C):
    Q = [('v08', -16.05, 8.0), ('v03', -15.5, 8.7), ('v11', -15.0, 9.9), ('v16', -14.3, 8.7)]
    return [vec(w, x, z, (-.8, .1), face=['k_pillo', 'k_contento', 'k_pillo', 'k_contento', 'k_sorpresa'][i]) for i, (w, x, z) in enumerate(Q)] + [vec('v07', -18.12, 9.8, (.4, 0), face='k_carcajada', oR=O('billetes', 1.25, 6), oL=O('bolsa', 1.15, 0)), vec('v17', -17.0, 12.6, (.2, .1), face='k_carcajada', oR=O('billetes', 1.3, 6))]
plano('E7', (-16.5, 3.1, 19.0), (-16.5, 2.3, 8), 50, f7, tarjeta=None, sinCordel=1, saca=1, vuelan=[[-18.25, 2.75, 9.8, .4, .4, .4], [-15.2, 2.75, 9.6, .5, .3, -.3], [-15.6, .05, 11.8, -1.5, 0, -.7]], cajeroTxt=[['50 €', 190, '#ffd23c']])
# ---- CAJ · solo para ver el cajero de cerca
plano('CAJ', (-16.6, 1.95, 12.6), (-16.98, 1.62, 7), 46, lambda C: [], tarjeta=None, sinCordel=1, saca=1, cajeroTxt=[['50 €', 190, '#ffd23c']])
# ---- E8 · de noche, el rico baja a escondidas, en pijama y de puntillas, y coge la tarjeta
R8 = [1.62, 0, 13.85]
def f8(C): return [per(C, 'rp', R8, ('w', [.80, 1.22, 13.7]), ('l', .62, 1.28), 'k_pillo', (-.7, .3), lean=-9, oL=dict(k='nada'), oR=O('dedo', 1, 8), n=dict(tilt=-8), legIK=dict(hip=[0, 60], L=[-60, 0], R=[110, -130], rotL=-8, rotR=30, kneeOut=.6))]
plano('E8', (.85, 1.75, 19.3), (.75, 2.75, 8), 56, f8, hora=22, fiesta=1, tarjeta=dict(p=[.30, 1.56, 13.47], r=[-.05, .10, .10], s=1.1))
# ---- E9 · el pasado: el pintor acaba la mansión y pone la mano; el rico no le paga
def f9(C): return [per(C, 'pi', [12.35, 0, 8.6], ('l', -.52, .95), ('l', .60, 1.06), 'k_rabia', (.7, -.1), oL=O('brocha', .72, 12), oR=O('palma', 1, 0, m=1)), per(C, 'ri', [14.0, 0, 8.5], ('l', -.60, 1.30), ('l', .72, 1.72), 'k_chulo', (-.7, .1), oL=O('dedo', 1, 0), oR=O('fajo', 1.35, 6), n=dict(tilt=6))]
plano('E9', (13.42, 1.9, 15.8), (13.42, 2.55, 5), 56, f9, tarjeta=None, sinCordel=1, obra=1, hide=['reja', 'trono', 'coche'])
# ---- E10 · la nevera de oro: el PIN apuntado, cuatro tarjetas más y el hueco de la que se lleva el pintor
def f10(C): return [per(C, 'pi', [58.98, .06, .75], ('l', -.52, 1.02), ('l', .72, 1.12), 'k_pillo', (.7, -.3), oL=O('brocha', .72, 14), oR=O('tarjeta', 1.25, 9), n=dict(tilt=7))]
plano('E10', (59.82, 1.75, 6.9), (59.82, 1.95, 0), 51, f10, cocina=1, tarjetas=1, tarjeta=None, sinCordel=1)
# ---- E11 · MOMENTO ESPECIAL: vuelve a la fiesta, el pintor le devuelve SU tarjeta y toda la calle brinda por él
def f11(C):
    B = [('v08', .1, 1.9), ('v12', -1.35, 4.7), ('v04', -.35, 6.7), ('v11', .75, 6.0), ('v18', 1.9, 6.6), ('v15', 2.75, 5.4), ('v14', -2.2, 4.0), ('v01', -.62, 5.3), ('v06', .25, 4.7), ('v19', 1.35, 4.3), ('v16', 2.35, 4.0)]
    return [vec(w, x, z, (0, .2), face='k_carcajada', m=[[-.40, .84], [.42, 1.62]], oR=O(['vasoP', 'taza', 'brocheta'][i % 3], .95, 4)) for i, (w, x, z) in enumerate(B)] + [
        vec('v02', -2.15, 7.0, (.5, .2), y=-.34, agua=.50, face='k_carcajada'), per(C, 'pi', [-.55, 0, 8.9], ('l', -.58, 1.75), ('l', .56, 1.12), 'k_guinio', (.7, 0), oL=O('brocha', .72, 166, cha=0), oR=dict(k='nada')), per(C, 'rp', [1.25, 0, 8.9], ('l', -.30, 1.42), ('l', .42, 1.62), 'k_espanto', (-.8, .3), oL=dict(k='nada'), oR=dict(k='nada'), n=dict(tilt=5))]
plano('E11', (.25, 2.45, 16.2), (.15, 2.85, 4), 55, f11, hora=22, fiesta=1, sinCordel=1, hide=['valla'], tarjeta=dict(p=[.22, 1.40, 9.15], r=[0, 0, .12], s=.92, vuela=1))
# ---- E12 · final y bucle: el rico viene a pagar con la cartera vacía; él ya ha abierto otro bote y da el primer brochazo
def f12(C): return [per(C, 'ri', [.62, 0, 8.5], ('l', -.52, .66), ('l', .58, .92), 'k_llanto', (-.4, .1), oL=O('cartera', 1.15, -8), oR=dict(k='nada'), n=dict(tilt=6)), per(C, 'pi', [-1.15, 0, 8.5], ('l', -.60, 1.66), ('l', .46, .86), 'k_pillo', (.6, 0), oL=O('brocha', .85, 160, cha=0), oR=O('cubo', .85, 0))]
plano('E12', (-.38, 1.85, 14.9), (-.42, 2.75, 3), 57, f12, pintado=.085, tarjeta=None, sinCordel=1, hide=['valla'])
# ================= LO QUE FALTABA DEL GUION FINAL (31-12-2026) =================
SAL = [-17.0, .78, 7.46]                      # por dónde salen los billetes
BRI = lambda w, x, z, L, R, look=(0, 0), face='k_carcajada', oR='vasoP', y=0, **k: vec(w, x, z, look, y=y, face=face, _m=(L, R), oR=O(oR, 1.0, k.pop('rR', 6)) if oR else dict(k='nada'), **k)
def manos(l):      # las manos de los vecinos van en su pose, no en m (multitud110.js solo lee el m de su lista)
    for c in l:
        if '_m' in c: L, R = c.pop('_m'); c['pose'] = dict(L=dict(d=[round(v, 1) for v in libre(c['who'], *L, 'L')], hand='fist', front=1), R=dict(d=[round(v, 1) for v in libre(c['who'], *R, 'R')], hand='fist', front=1))
    return l
# ---- G1 · un vecino prueba y el cajero le escupe 50 €
VG = [-15.55, 1.62, 9.05]
def g1(C): return [per(C, 'v09', [-15.58, 0, 9.35], ('l', -.62, 1.36), ('l', .60, 1.52), 'k_susto', (-.8, .1), lean=11, oL=dict(k='nada'), oR=dict(k='nada'), n=dict(tilt=7), legIK=dict(hip=[30, 20], L=[-110, -150], R=[60, 0], rotL=-24, rotR=8, kneeOut=.5))]
plano('G1', (-16.05, 1.7, 14.7), (-16.22, 1.95, 7), 53, g1, tarjeta=None, sinCordel=1, vuelan=[[-16.45, 1.50, 8.95, .35, -.25, .42, 1.6]], bgfx=[dict(t='escupe110', a=SAL, b=[-16.52, 1.40, 8.88], arc=.12)], cajeroTxt=[['50 €', 190, '#ffd23c']])
# ---- G2 · la cola sale del cajero, recorre la fachada y dobla la esquina
def g2(C):
    N = 'v08 v03 v16 v12 v02 v11 v10 v20 v05 v14 v01 v15 v19 v22 v23 v06 v13 v24 v07 v17 v09'.split()
    R = [[-16.9, 8.5], [-12.1, 8.5], [-12.1, -4.6], [-20, -4.6]]; out = []; d = 0.0; i = 0; sg = [(R[k], R[k + 1], math.dist(R[k], R[k + 1])) for k in range(3)]
    while i < len(N):
        q = d
        for a, b, l in sg:
            if q <= l: break
            q -= l
        else: break
        u = q / l; x, z = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u; out.append(vec(N[i], x + rn.uniform(-.10, .10), z + rn.uniform(-.10, .10), (-.6 if a[1] == b[1] else .1, .1), modo='cola', t=i * 1.7, **(dict(oR=dict(k='nada'), face='k_pillo') if N[i] in ('v07', 'v17') else {}))); d += .98; i += 1
    return out
plano('G2', (-4.0, 8.8, 17.6), (-14.75, 1.9, 4.1), 55, g2, hide=['farolas'], tarjeta=None, sinCordel=1, saca=1, cajeroTxt=[['50 €', 190, '#ffd23c']])
# ---- G3 · el rico brinda desde el trono, de cerca y desde abajo; la casa pintada, detrás
def g3(C): return [per(C, 'ri', [13.55, .20, 8.55], ('l', -.74, 1.92), ('l', .82, .98), 'k_carcajada', (-.6, .3), lean=-7, legIK=dict(hip=[0, 210], L=[-190, -30], R=[190, -40], rotL=-26, rotR=26, kneeOut=.8), oL=O('copa', 1.25, -14), oR=dict(k='nada'), n=dict(tilt=-10))]
plano('G3', (16.0, 1.15, 11.6), (11.45, 2.10, 7.2), 45, g3, tarjeta=None, sinCordel=1, hide=['porche', 'reja'], trono=dict(p=T4, ry=.60))
# ---- G4 · «¿Y a ti no te importa?»: el vecino, con la boca llena; el pintor, apoyado en la brocha, tan tranquilo
def g4(C): return manos([BRI('v08', -.02, 5.4, (-.46, 1.6), (.46, 1.6)), BRI('v12', -2.25, 5.4, (-.4, .84), (.44, 1.55), oR='taza'), BRI('v14', 2.38, 5.6, (-.46, 1.5), (.46, 1.5), oR=None)]) + [
    per(C, 'pi', [-.80, 0, 8.95], ('l', -.52, .80), ('l', .34, 1.16), 'k_deadpan', (.35, 0), lean=-5, legIK=dict(hip=[-26, 16], L=[-40, 0], R=[50, 0], rotL=-6, rotR=10, kneeOut=.3), oL=O('brocha', .98, 2, cha=0), oR=O('vasoP', 1.05, 8), n=dict(tilt=-3)),
    per(C, 'v05', [.86, 0, 8.75], ('l', -.66, 1.22), ('l', .62, 1.10), 'k_lleno', (-.7, .1), lean=-5, oL=O('brocheta', 1.15, -16), oR=dict(k='nada'))]
plano('G4', (-.05, 1.95, 15.3), (-.05, 2.35, 4), 49, g4, fiesta=1, tarjeta=None, sinCordel=1, hide=['valla'])
# ---- G5 · el rico coge la tarjeta del cordel y pide langosta para todos
def g5(C): return manos([BRI('v16', -2.28, 9.0, (-.5, 1.5), (.5, 1.5), (.4, .3), oR=None), BRI('v06', -1.25, 8.4, (-.4, .8), (.44, 1.35), (.4, .4), 'k_pasmo', 'taza'), BRI('v15', 2.42, 7.85, (-.36, .8), (.44, .95), (-.4, .4), 'k_carcajada', 'vasoP')]) + [
    per(C, 'ri', [.40, 0, 13.75], ('l', -.74, 1.02), ('l', .80, 1.92), 'k_orgullo', (.2, .1), oL=O('tarjeta', 1.15, -8), oR=O('langosta', 1.42, 4), n=dict(tilt=4))]
plano('G5', (.45, 1.95, 19.9), (.45, 2.75, 8), 52, g5, fiesta=1, tarjeta=None)
# ---- G6 · el camión de champán delante de las casas
def g6(C): return manos([BRI('v17', 1.88, 22.6, (-.46, 1.42), (.34, .80), (-.4, .1), oR=None, oL=O('botella', 1.15, -12))]) + [per(C, 'ri', [.72, 0, 23.2], ('l', -.70, 1.0), ('l', .56, .95), 'k_chulo', (-.5, .1), oL=O('tarjeta', 1.0, -8), oR=dict(k='nada'))]
plano('G6', (-.2, 2.3, 30.6), (-.1, 4.65, 14), 57, g6, hideS=1, tarjeta=None, sinCordel=1, hide=['enf'], camion=dict(p=[-.10, -.13, 17.2], ry=math.pi + .86))
# ---- G7 · de noche, el castillo de fuegos sobre la casa del PIN
FG = [dict(p=[-13.5, 39, -42], r=13.5, u=.52, c='#ff3f7f', c2='#ffe0f0', k='bola', s=3), dict(p=[15, 34, -42], r=12.5, u=.50, c='#ffb020', c2='#fff6c8', k='palma', s=5), dict(p=[1.5, 48, -46], r=12, u=.46, c='#38c8ff', c2='#e8fbff', k='bola', s=8), dict(p=[-19, 22, -40], r=6.5, u=.60, c='#5dff8a', c2='#f0ffe0', k='aro', s=2)]
def g7(C): return manos([BRI('v12', -1.80, 19.8, (-.40, .8), (.46, 1.6), y=-.13, nuca=1, oR='vasoP'), BRI('v11', 1.95, 19.6, (-.5, 1.5), (.52, 1.5), y=-.13, nuca=1, oR=None), BRI('v16', -.80, 18.6, (-.46, 1.5), (.46, 1.5), y=-.13, nuca=1, oR=None), BRI('v06', 2.75, 18.4, (-.4, .8), (.42, 1.5), y=-.13, nuca=1, oR='taza')]) + [per(C, 'ri', [.50, 0, 21.15], ('l', -.70, 1.62), ('l', .74, 1.80), 'k_carcajada', (.1, .4), oL=O('tarjeta', .95, -10), oR=O('copa', 1.1, 8), lean=4, n=dict(tilt=6))]
plano('G7', (.2, 2.75, 27.6), (.2, 5.45, 6), 63, g7, hora=22, dof=0, nubes=.4, luna=[.9, .4, .9, 1], fiesta=1, tarjeta=None, sinCordel=1, fuegos=FG, hide=['enf'])
# ---- G8 · MOMENTO ESPECIAL: toda la calle levanta el vaso hacia el rico; la tarjeta que lleva en la mano es la suya
C8 = (9.2, 2.9, 24.0); L8 = (3.2, 3.15, 6.0)
def en8(d, l):                                # sitio a d metros de la cámara y l a la derecha del centro
    fx, fz = L8[0] - C8[0], L8[2] - C8[2]; n = math.hypot(fx, fz); fx /= n; fz /= n; x, z = C8[0] + d * fx - l * fz, C8[2] + d * fz + l * fx; return x, z, (-.13 if 14 < z < 21 else 0)
def ci8(az, el, D=70): x, z, _ = en8(D * math.cos(rad(el)), D * math.cos(rad(el)) * math.tan(rad(az))); return [x, C8[1] + D * math.sin(rad(el)), z]   # punto del cielo a tantos grados
F8 = [dict(p=ci8(-10.5, 26.5), r=14.5, u=.50, c='#ff3f7f', c2='#ffe0f0', k='bola', s=4), dict(p=ci8(12, 23.5), r=14, u=.47, c='#ffb020', c2='#fff6c8', k='palma', s=6), dict(p=ci8(1.5, 32.5), r=11.5, u=.44, c='#38c8ff', c2='#e8fbff', k='bola', s=9)]
def g8(C):
    B = [('v16', 7.2, -2.25, 0), ('v10', 7.2, 1.58, 0), ('v08', 7.4, 2.50, 0), ('v19', 9.4, -.53, 0), ('v15', 9.4, .74, 0), ('v11', 9.4, -2.80, .62), ('v14', 9.4, 2.35, .62),
         ('v09', 12, -1.90, .55), ('v20', 12, -.66, .62), ('v03', 12, .90, .62), ('v12', 12, 1.98, .55), ('v05', 12, 3.70, .60)]; out = []   # tres filas; los del fondo saltan (aire)
    for i, (w, d, l, sa) in enumerate(B):
        x, z, y = en8(d, l); s = -1 if l > 0 else 1; va = O('vasoP', 1.45, 8 * s); A, B_ = (-.46, .84), (.54, 1.92 if d < 8 else 2.12)
        out.append(BRI(w, x, z, *((A, B_) if s > 0 else ((-B_[0], B_[1]), (.46, .84))), look=(.45 * s, .05), oR=None, y=y + sa, **(dict(air=sa, legIK=dict(hip=[0, 0], L=[-60, -120], R=[60, -60], rotL=20, rotR=-14, kneeOut=.4)) if sa else {}), **(dict() if s > 0 else dict(oL=va)))); out[-1]['oR'] = va if s > 0 else dict(k='nada')
    out = manos(out); x, z, y = en8(6.4, -1.27); out.append(per(C, 'pi', [x, y, z], ('l', -.50, .92), ('l', .54, 1.92), 'k_guinio', (.7, 0), oL=O('brocha', .72, 12), oR=O('vasoP', 1.45, 10)))
    x, z, y = en8(4.95, .16); out.append(per(C, 'ri', [x, y, z], ('l', -.46, .96), ('l', .62, 1.02), 'k_hundido', (-.35, -.6), oL=O('tarjeta', 1.30, -7), oR=dict(k='nada'), n=dict(tilt=5)))
    for w, d, l, k in (('n02', 5.7, 1.18, 'k_carcajada'), ('n01', 5.15, -1.02, 'k_contento')):   # los niños, delante, con su zumo
        x, z, y = en8(d, l); s = 1 if l < 0 else -1; va = O('vasoP', 1.35, 8 * s); out.append(per(C, w, [x, y, z], ('l', -.30, .55) if s > 0 else ('l', -.34, 1.26), ('l', .34, 1.26) if s > 0 else ('l', .30, .55), k, (.4 * s, -.2), oL=dict(k='nada') if s > 0 else va, oR=va if s > 0 else dict(k='nada')))
    return out
x8, z8, _ = en8(3.6, .5)
plano('G8', C8, L8, 68, g8, hora=22, dof=0, nubes=.4, luna=[.9, .4, .9, 1], fiesta=1, sinCordel=1, tarjeta=None, fuegos=F8, hide=['farolas'], luces=[dict(p=[x8, 2.6, z8], c='#ffe2b0', i=9, d=6)])
# ---- M · la mansión se abre como una casa de muñecas: de E9 (delante) a E10 (la nevera) sin corte. Cocina en el sitio nuevo = E10 + (-44.5, +.26, -9.75)
EN = lambda p: [round(p[0] - 44.5, 3), round(p[1] + .26, 3), round(p[2] - 9.75, 3)]
plano('M1', (14.15, 3.1, 17.6), (14.5, 3.75, -3.2), 60, f9, tarjeta=None, sinCordel=1, obra=1, munecas=.5, tarjetas=1, hide=['reja', 'trono', 'coche', 'porche'])
plano('M1b', (15.2, 3.3, 9.0), (15.45, 4.0, -3.2), 66, lambda C: [], tarjeta=None, sinCordel=1, obra=1, munecas=.95, tarjetas=1, hide=['reja', 'trono', 'coche', 'porche'])
def m2(C): return [per(C, 'pi', EN([58.98, .06, .75]), ('l', -.52, 1.02), ('l', .72, 1.12), 'k_pillo', (.7, -.3), oL=O('brocha', .72, 14), oR=O('tarjeta', 1.25, 9), n=dict(tilt=7))]
plano('M2', EN((59.82, 1.75, 6.9)), EN((59.82, 1.95, 0)), 51, m2, munecas=1, tarjetas=1, tarjeta=None, sinCordel=1)
plano('M3', (14.75, 2.7, 6.6), (15.05, 2.6, -6), 56, lambda C: [], munecas=.85, tarjetas=1, tarjeta=None, sinCordel=1, obra=1, hide=['reja', 'trono', 'coche', 'porche'])
plano('M4', (15.1, 2.3, .8), (15.28, 2.3, -9.75), 53, m2, munecas=1, tarjetas=1, tarjeta=None, sinCordel=1, hide=['reja', 'trono', 'coche', 'porche'])
for u in (2, 4, 7, 10): plano('A%d' % u, (12.6, 5.6, 15.5), (13.6, 2.2, -1), 62, lambda C: [], munecas=u / 10, tarjetas=1, tarjeta=None, sinCordel=1, obra=1, hide=['reja', 'trono', 'coche', 'porche'])   # la mansión abriéndose, desde arriba
# ---- VEC · las cinco vecinas y los dos niños, uno al lado de otro en la acera; DAT · datáfono y reverso de la tarjeta
for nom, L in (('VEC1', (('v04', -1.30), ('v06', 0), ('v12', 1.30))), ('VEC2', (('v18', -1.38), ('v20', -.18), ('n01', .72), ('n02', 1.55)))):
    plano(nom, (0, 1.7, 20.6), (0, 1.35, 10), 50, lambda C, L=L: [vec(w, x, 13.4) for w, x in L], tarjeta=None, sinCordel=1)
def dat(C): return [per(C, 'ri', [-.75, 0, 13.2], ('l', -.50, 1.05), ('l', .56, 1.20), 'k_carcajada', (-.7, -.1), oL=dict(k='nada'), oR=O('datafono', 1.15, 4)), per(C, 'ri', [1.0, 0, 13.2], ('l', -.62, 1.10), ('l', .50, .95), 'k_orgullo', (0, 0), id='ri2', oL=O('tarjeta', 1.35, -5, rev=1), oR=dict(k='nada'))]
plano('DAT', (0, 1.7, 18.6), (0, 1.35, 10), 42, dat, tarjeta=None, sinCordel=1)
plano('TS', (0, 2.2, 14), (0, 3.2, -3), 60, lambda C: [], tarjeta=dict(p=[0, 4, 3], s=.004), sinCordel=1)
plano('M0', (13.42, 1.9, 15.8), (13.42, 2.55, 5), 56, f9, tarjeta=None, sinCordel=1, obra=1, munecas=0, hide=['reja', 'trono', 'coche'])
# ---- P · la fiesta por piezas (solo para comprobar)
plano('P1', (.1, 3.6, 18.6), (.1, 3.0, 2), 54, lambda C: [], hora=22, fiesta=dict(pisc=.45, barb=.5, sofa=.7, luces=.5), tarjeta=None, sinCordel=1)
plano('P2', (.1, 3.6, 18.6), (.1, 3.0, 2), 54, lambda C: [], hora=12.5, fiesta=dict(pisc=.75, barb=.80, sofa=.35, luces=.2), tarjeta=None, sinCordel=1)
json.dump(ST, open(sys.argv[1], 'w'))
