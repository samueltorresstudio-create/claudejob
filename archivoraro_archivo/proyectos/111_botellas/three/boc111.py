# boc111.py — BOCETOS DEL 111: python3 boc111.py salida.json [nombre,nombre]; lo lanza r.sh. El avión está en AV (metros) y sus planos se escriben en SUS medidas (morro −z, cola +z); av() las pasa al mundo.
# Manos: ('w', punto) = la mano toca ese punto · ('l', dx, dy) = libre, en metros desde los pies. plano=1 en un personaje: mira a la cámara sin achatarse (planos muy picados o contrapicados)
import json, math, random, sys
rad = math.radians; pi = math.pi
MD = dict(bo=(1.46, 800, 820), ca=(1.46, 850, 940), ge=(1.52, 790, 720), ay=(1.47, 790, 830))      # alto, h del cuerpo, pierna: igual que chars111_2d.js
_C = dict(alto=(1.44, 840, 880), fino=(1.45, 800, 860), ancho=(1.5, 800, 680), mayor=(1.49, 770, 700), fuerte=(1.46, 810, 800), largo=(1.42, 860, 930), redondo=(1.49, 790, 700))
MD.update({v: _C[c] for c, L in dict(largo='s01 s08', fuerte='s02 s11', redondo='s03 s10', mayor='s04 s09', alto='s05', ancho='s06', fino='s07 s12').items() for v in L.split()})
def ejes(c):
    p, l = c[:3], c[3:6]; f = [l[i] - p[i] for i in range(3)]; n = math.sqrt(sum(v * v for v in f)); f = [v / n for v in f]; U = c[8] if len(c) > 8 else (0, 1, 0)
    cr = lambda a, b: [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; r = cr(f, U); n = math.sqrt(sum(v * v for v in r)); r = [v / n for v in r]; u = cr(r, f); q = rad(c[7] if len(c) > 7 else 0)
    r, u = [r[i] * math.cos(q) + u[i] * math.sin(q) for i in range(3)], [u[i] * math.cos(q) - r[i] * math.sin(q) for i in range(3)]; return p, f, r, u, 960 / math.tan(rad(c[6]) / 2)
def pr(c, q): p, f, r, u, k = ejes(c); d = [q[i] - p[i] for i in range(3)]; z = max(.05, sum(d[i] * f[i] for i in range(3))); return 540 + k * sum(d[i] * r[i] for i in range(3)) / z, 960 - k * sum(d[i] * u[i] for i in range(3)) / z, z, k / z
def mano(C, who, foot, q, lado, lean=0, hip=(0, 0), rot=0, pl=0):
    H_, h, pi_ = MD[who]; a = pr(C, foot); b = pr(C, [foot[0], foot[1] + 1, foot[2]]); S = (a[3] if pl else math.hypot(b[0] - a[0], b[1] - a[1])) * H_ / 1700; t = pr(C, q); _, _, r, u, _ = ejes(C); g = math.degrees(math.atan2(r[1], u[1])) + rot
    dx, dy = t[0] - a[0], t[1] - a[1]; c, s = math.cos(-rad(g)), math.sin(-rad(g)); X, Y = (dx * c - dy * s) / S, (dx * s + dy * c) / S; X += 595; Y += 2100; X -= hip[0]; Y -= hip[1]; py = 2220 - pi_; c, s = math.cos(-rad(lean)), math.sin(-rad(lean)); x, y = X - 595, Y - py; X, Y = 595 + x * c - y * s, py + x * s + y * c
    return [305 - X, Y - (2294 - h - pi_)] if lado == "L" else [X - 888, Y - (2304 - h - pi_)]
def libre(who, dx, dy, lado): H_, h, pi_ = MD[who]; s = 1700 / H_; X = 595 + dx * s; Y = 2100 - dy * s; return [305 - X, Y - (2294 - h - pi_)] if lado == "L" else [X - 888, Y - (2304 - h - pi_)]
O = lambda k, s=1, r=0, **x: dict(k=k + "111", s=s, r=r, **x)
def per(C, who, f, L, R, face, look=(0, 0), **k):
    o = {}; lean = k.get('lean', 0); hip = (k.get('legIK') or {}).get('hip', (0, 0)); rot = k.get('rot', 0)
    for a, q in (('L', L), ('R', R)):
        d = mano(C, who, f, q[1], a, lean, hip, rot, k.get('plano', 0)) if q[0] == 'w' else libre(who, q[1], q[2], a); o[a] = dict(d=[round(v, 1) for v in d], hand='fist', **({} if q[-1] == 'det' else {'front': 1}))
    c = dict(who=who, id=k.pop('id', who), H=MD[who][0], foot=[round(v, 4) for v in f], pose=o, face=face, look=list(look), legIK=dict(hip=[0, 10], L=[0, 0], R=[0, 0], kneeOut=.2), zBias=.3); c.update(k)
    p = pr(C, f); print('  %-4s pies %4d,%4d a %.2f m · alto %d px' % (who, p[0], p[1], p[2], p[3] * 2.05), file=sys.stderr); return c
def vec(w, x, z, look=(0, 0), y=0, **k): return dict(who=w, id=w, foot=[x, y, z], look=list(look), zBias=.3, **k)
ST = []
def plano(nombre, p, l, fov, f, **k):
    if len(sys.argv) > 2 and nombre not in sys.argv[2].split(','): return
    print(nombre, file=sys.stderr); C = list(p) + list(l) + [fov, k.get('roll', 0), k.get('up', (0, 1, 0))]; ST.append(dict(dict(name=nombre, t=1.3, hora=22, p=list(p), l=list(l), fov=fov, chars=f(C)), **k))
rn = random.Random(5)
# ---- el avión y sus medidas
AV = [0, 320, 0]
def giro(q, r):
    x, y, z = q; a, b, c = r   # igual que Euler XYZ de three: primero z, luego y, luego x
    x, y = x * math.cos(c) - y * math.sin(c), x * math.sin(c) + y * math.cos(c); x, z = x * math.cos(b) + z * math.sin(b), -x * math.sin(b) + z * math.cos(b); y, z = y * math.cos(a) - z * math.sin(a), y * math.sin(a) + z * math.cos(a); return [x, y, z]
def av(x, y, z, r=(0, 0, 0)): q = giro((x, y, z), r); return [AV[i] + q[i] for i in range(3)]
AIRE = dict(niebla=6, far=5000)
# ---- AVION · solo para verlo entero
plano('AVION', av(-15, -3, -17), av(0, .2, -1), 50, lambda C: [], avion=dict(p=AV), luna=[.5, .3, .75, 2.6], **AIRE)
plano('AVION2', av(5, -5.5, -8), av(0, -.6, 0), 52, lambda C: [], avion=dict(p=AV), luna=[-.5, .5, .75, 2.6], bomba=dict(p=[0, -2.3, 0], r=[0, .6, 0], cuelga=1.3), **AIRE)
plano('DENTRO', av(.1, .2, 1.6), av(0, .0, -5), 66, lambda C: [], avion=dict(p=AV), luna=[-.3, .2, -.75, 2.6], cajas=[dict(p=[-.8, -1.1, -3.1], r=[0, .3, 0]), dict(p=[.8, -1.1, -3.4], r=[0, -.2, 0]), dict(p=[.75, -.73, -3.4], r=[0, .2, 0])], **AIRE)
# ---- ayudas de pantalla: un(C, x, y, z) = el punto del mundo que se ve en el píxel x,y a z metros · giroB = giro de una botella: ang 0 boca arriba, 90 boca a la derecha, 180 boca abajo; inc>0 la boca viene a la cámara
def un(C, x, y, z): p, f, r, u, k = ejes(C); return [p[i] + f[i] * z + r[i] * (x - 540) * z / k - u[i] * (y - 960) * z / k for i in range(3)]
def giroB(C, ang, inc=0):
    _, f, r, u, _ = ejes(C); a, b = rad(ang), rad(inc); d = [math.cos(b) * (r[i] * math.sin(a) + u[i] * math.cos(a)) - f[i] * math.sin(b) for i in range(3)]; return [math.atan2(d[2], d[1]), 0, -math.asin(max(-1, min(1, d[0])))]
def bot(C, x, y, z, ang, inc=0, s=1): return [round(v, 4) for v in un(C, x, y, z) + giroB(C, ang, inc)] + [s]
def cam(p, l, fov, roll=0, up=(0, 1, 0)): return list(p) + list(l) + [fov, roll, up]
MONTA = dict(hip=[0, 0], L=[-150, -60], R=[150, -60], rotL=24, rotR=-24, kneeOut=.9)
# ---- F0 · 0 s: a caballo en la bomba, vuelca la caja y las botellas se vienen encima
def lunaEn(C, x, y, tam): q = un(C, x, y, 1); d = [q[i] - C[i] for i in range(3)]; n = math.sqrt(sum(v * v for v in d)); return [round(v / n, 4) for v in d] + [tam]
P0, L0 = av(.55, -6.15, -2.0), av(.02, -4.15, .25); R0 = -7; C0 = cam(P0, L0, 74, R0)
B0 = [0, -4.62, 0]
S0 = av(0, -5.06, .05)
def f0(C):
    b = un(C, 905, 800, 2.6); a = un(C, 625, 905, 2.6)
    return [per(C, 'bo', S0, ('w', a), ('w', b), 'k_burla', (.5, .7), plano=1, legIK=MONTA, n=dict(tilt=-9), noContacto=1, oL=dict(k='nada'), oR=O('caja', 1.12, 160, n=5))]
CH0 = [bot(C0, *q) for q in [(700, 1000, 2.5, 200, 0), (800, 965, 2.45, 160, 10), (890, 1010, 2.4, 232, -10), (655, 1085, 2.2, 120, 10), (765, 1100, 2.1, 190, 20), (880, 1135, 2.0, 100, 0), (985, 1090, 2.2, 60, 0), (700, 1240, 1.7, 235, 10), (845, 1290, 1.55, 160, 25), (1000, 1270, 1.6, 205, 0), (640, 1420, 1.35, 100, 10), (800, 1480, 1.15, 198, 30), (985, 1500, 1.1, 130, 10), (610, 1730, .85, 168, 35), (930, 1780, .75, 228, 25)]]
plano('F0', P0, L0, 74, f0, roll=R0, avion=dict(p=AV), luna=lunaEn(C0, 1010, 590, 1.35), luzD=[.55, .42, -.72], hemiI=1.35, entI=.8, bomba=dict(p=B0, r=[.08, pi + .85, 0], cuelga=1.3), botellas=CH0, botella=dict(p=un(C0, 250, 1620, .74), r=giroB(C0, 207, 38)), **AIRE)
# ---- F1 · 1 s: la cámara cae con ellas: el bombardero entero, la luna enorme y las botellas en hileras, como bombas
P1, L1 = av(-15.5, -23, -21), av(-1.2, -7.2, .5); R1 = 24; C1 = cam(P1, L1, 58, R1)
S1 = av(0, -5.06, .05)
def f1(C): return [per(C, 'bo', S1, ('l', -.62, 1.25), ('l', .62, 1.25), 'k_burla', (0, .5), plano=1, legIK=MONTA, noContacto=1, oL=dict(k='nada'), oR=dict(k='nada'))]
r1 = random.Random(3); CH1 = []
for c in range(7):
    fin = un(C1, 120 + c * 150, 2250, 2.1 + .5 * abs(c - 3))
    ini = av((c - 3) * .28, -2.0, -.6 + .5 * (c % 2)); mid = [ini[0] + (c - 3) * .9, ini[1] - 7.5, ini[2] + 2.5]
    for i in range(46):
        u = ((i + .5 * (c % 2)) / 46) ** 1.0; w = [(1 - u) ** 2 * ini[k] + 2 * u * (1 - u) * mid[k] + u * u * fin[k] for k in range(3)]
        CH1.append([round(v, 3) for v in w] + [round(v, 3) for v in giroB(C1, 186 - R1 * 0 + r1.uniform(-9, 9), r1.uniform(8, 26))] + [round(2.3 - 1.3 * u ** .7, 2)])
plano('F1', P1, L1, 58, f1, roll=R1, avion=dict(p=AV, r=[0, 0, .10]), luna=lunaEn(C1, 640, 470, 3.6), luzD=[-.35, .30, -.80], hemiI=1.3, entI=.9, bomba=dict(p=[0, -4.62, 0], r=[.08, pi + .85, 0], cuelga=1.3), botellas=CH1, dof=0, **AIRE)
# ---- F2 · 2 s: pegados a una sola botella boca abajo; se le escapa la última gota; muy abajo, la selva y la playa
P2, L2 = (6, 118, -62), (3, 30, -128); C2 = cam(P2, L2, 56, 9)
B2 = un(C2, 560, 800, 1.02)
CH2 = [bot(C2, *q) for q in [(930, 330, 3.6, 205, 0, 1), (170, 1240, 4.2, 160, 0, 1), (890, 1330, 5.5, 215, -10, 1), (240, 300, 6.5, 190, 0, 1), (730, 1560, 8, 170, 0, 1), (980, 900, 9, 200, 0, 1), (100, 760, 10, 185, 0, 1), (420, 1480, 12, 195, 0, 1), (650, 210, 11, 180, 0, 1)]]
plano('F2', P2, L2, 56, lambda C: [], roll=9, selva=1, base=0, luna=[-.25, .34, -.9, 1.6], luzD=[-.45, .62, -.35], somR=120, botella=dict(p=B2, r=giroB(C2, 192, 14)), botellas=CH2, gotas=[un(C2, 482, 1375, 1.0) + [.030, giroB(C2, 8)]], foco=[6, 60, 3.2], niebla=3.2, far=5000, hemiI=1.15)
json.dump(ST, open(sys.argv[1], 'w'))
