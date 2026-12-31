# boc110.py — BOCETOS DEL 110: python3 boc110.py salida.json [nombre,nombre]; luego PJN=1 TRAZO=1 node stills.js salida.json carpeta
# Manos: ('w', punto) = la mano toca ese punto del mundo · ('l', dx, dy) = libre, en metros desde los pies (dx a la derecha de la pantalla)
import json, math, random, sys
rad = math.radians; pi = math.pi
MD = dict(pi=(1.46, 800, 820), ri=(1.5, 790, 700), rp=(1.5, 790, 700))      # alto, h del cuerpo, pierna: igual que chars110_2d.js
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
    if len(sys.argv) > 2 and not any(q in nombre for q in sys.argv[2].split(',')): return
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
CS = ['k_sorpresa', 'k_pasmo', 'k_sorpresa', 'k_pillo', 'k_pasmo', 'k_sorpresa', 'k_admira']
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
# ---- E5 · el jardín lleno, de noche
def f5(C): return [vec('v13', -3.2, 6.9, y=-.36, agua=.50), vec('v02', -2.2, 7.1, y=-.34, agua=.50), vec('v01', 2.35, 6.7), vec('v15', 3.45, 6.6), vec('v21', -3.7, 2.2), vec('v22', -2.75, 2.0), vec('v23', -1.75, 2.2), vec('v18', -.75, 5.6, modo='anima', t=.3), vec('v04', .15, 5.2, modo='anima', t=.55), vec('v08', 1.05, 5.7, modo='anima', t=.1), vec('v12', 1.9, 5.0, modo='anima', t=.8), vec('v06', 2.6, 3.4), vec('v11', 3.6, 3.7), vec('v07', 3.75, 5.0), vec('v24', -3.9, 4.6), vec('v20', -1.9, 4.6), vec('v17', .45, 8.5, modo='anima', t=.4), vec('v14', 1.45, 8.7), vec('v16', -.7, 8.4), vec('v10', 3.1, 2.1), vec('v03', -2.9, 4.0), vec('v09', .4, 2.1), vec('v19', 1.4, 2.0)]
plano('E5', (.1, 7.0, 18.6), (.1, 3.0, 2), 54, f5, hora=22, fiesta=1, tarjeta=None, sinCordel=1)
# ---- E6 · el giro: de noche, en el cajero, le vibra el móvil: saldo, cero
R6 = [-15.72, 0, 8.3]
def f6(C): return [per(C, 'rp', R6, ('l', -.40, 1.10), ('l', .40, 1.70), 'k_panico', (-.7, .6), oL=O('movilV', 1.0, -8), oR=dict(k='nada'), lean=3, n=dict(tilt=6))]
plano('E6', (-16.15, 1.75, 12.95), (-16.32, 1.62, 7), 50, f6, hora=22, tarjeta=None, sinCordel=1, cajeroTxt=[['SALDO', 90], ['0,00 €', 170, '#ffd23c']])
json.dump(ST, open(sys.argv[1], 'w'))
