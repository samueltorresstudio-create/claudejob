# boc111.py — BOCETOS DEL 111: python3 boc111.py salida.json [nombre,nombre]; lo lanza r.sh. El avión está en AV (metros) y sus planos se escriben en SUS medidas (morro −z, cola +z); av() las pasa al mundo.
# Manos: ('w', punto) = la mano toca ese punto · ('l', dx, dy) = libre, en metros desde los pies. plano=1 en un personaje: mira a la cámara sin achatarse (planos muy picados o contrapicados)
import json, math, random, sys
rad = math.radians; pi = math.pi
MD = dict(bo=(1.46, 800, 820), ca=(1.46, 850, 940), ge=(1.52, 790, 720), ay=(1.47, 790, 830))      # alto, h del cuerpo, pierna: igual que chars111_2d.js
_C = dict(alto=(1.44, 840, 880), fino=(1.45, 800, 860), ancho=(1.5, 800, 680), mayor=(1.49, 770, 700), fuerte=(1.46, 810, 800), largo=(1.42, 860, 930), redondo=(1.49, 790, 700))
MD.update({v: _C[c] for c, L in dict(largo='s01 s08 s18', fuerte='s02 s11 s14', redondo='s03 s10 s17', mayor='s04 s09 s13', alto='s05 s15', ancho='s06', fino='s07 s12 s16').items() for v in L.split()})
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
    a = un(C, 612, 905, 2.6); b = un(C, 612 + 276, 905 - 100, 2.6)
    return [per(C, 'bo', S0, ('w', a), ('w', b), 'k_burla', (.5, .7), plano=1, legIK=MONTA, n=dict(tilt=-9), noContacto=1, oL=O('caja', 1.12, -20, n=5, inv=1), oR=dict(k='nada'))]
NU0 = [un(C0, x, y, z) + [w, o, k, c] for x, y, z, w, o, k, c in [(250, 1600, 230, 200, .9, 0, '#4f74c4'), (880, 1690, 210, 210, .9, 1, '#5a80cc'), (560, 1850, 170, 210, .95, 2, '#7296de'), (60, 1880, 140, 130, .95, 3, '#84a8ea'), (1040, 1890, 130, 120, .95, 0, '#84a8ea')]]
CH0 = [bot(C0, *q) for q in [(720, 1010, 2.5, 200, 0), (815, 985, 2.45, 160, 10), (900, 1030, 2.4, 232, -10), (680, 1100, 2.25, 130, 10), (785, 1110, 2.1, 190, 20), (985, 1110, 2.2, 60, 0), (725, 1270, 1.7, 235, 10), (880, 1290, 1.55, 160, 25), (1020, 1330, 1.7, 205, 0), (640, 1480, 1.35, 105, 10), (815, 1530, 1.15, 198, 30), (1000, 1560, 1.15, 130, 10), (590, 1790, .85, 168, 35), (925, 1830, .78, 222, 25)]]
plano('F0', P0, L0, 74, f0, roll=R0, avion=dict(p=AV), luna=lunaEn(C0, 1010, 590, 1.35), luzD=[.55, .42, -.72], hemiI=1.35, entI=.8, azul=.12, lamp=1.9, nubesP=NU0, bomba=dict(p=B0, r=[.08, pi + .85, 0], cuelga=1.3), botellas=CH0, botella=dict(p=un(C0, 250, 1620, .74), r=giroB(C0, 207, 38)), **AIRE)
# ---- F1 · 1 s: la cámara cae con ellas: el bombardero entero, la luna enorme y las botellas en hileras, como bombas
P1, L1 = av(-16.5, -24.5, -22.5), av(-3.5, -7.4, 1.6); R1 = 24; C1 = cam(P1, L1, 60, R1)
S1 = av(0, -5.06, .05)
def f1(C): return [per(C, 'bo', S1, ('l', -.62, 1.25), ('l', .62, 1.25), 'k_burla', (0, .5), plano=1, legIK=MONTA, noContacto=1, oL=dict(k='nada'), oR=dict(k='nada'))]
r1 = random.Random(3); CH1 = []
for c in range(7):
    fin = un(C1, 540 + (c - 3) * 235, 2050, 2.3 + .25 * abs(c - 3)); ini = av((c - 3) * .26, -1.9, -1.2 + .7 * (c % 2)); m1 = un(C1, 540 + (c - 3) * 62, 1010, 25); m2 = un(C1, 540 + (c - 3) * 150, 1420, 11)
    for i in range(30):
        u = ((i + .5 * (c % 2) + .2) / 30) ** .92; w = [(1 - u) ** 3 * ini[k] + 3 * u * (1 - u) ** 2 * m1[k] + 3 * u * u * (1 - u) * m2[k] + u ** 3 * fin[k] for k in range(3)]
        x, y, _, _ = pr(C1, w); q = pr(C1, av(0, -4.0, 0))
        if abs(x - q[0]) < 62 and -90 < y - q[1] < 75: continue
        CH1.append([round(v, 3) for v in w] + [round(v, 3) for v in giroB(C1, 184 - (c - 3) * 3 * u + r1.uniform(-7, 7), r1.uniform(5, 22))] + [round(2.5 - 1.5 * u ** .8, 2)])
plano('F1', P1, L1, 60, f1, roll=R1, avion=dict(p=AV, r=[0, 0, .10]), luna=lunaEn(C1, 640, 470, 3.6), luzD=[-.35, .30, -.80], hemiI=1.3, entI=.9, bomba=dict(p=[0, -4.62, 0], r=[.08, pi + .85, 0], cuelga=1.3), botellas=CH1, dof=0, **AIRE)
# ---- F2 · 2 s: pegados a una sola botella boca abajo; se le escapa la última gota; muy abajo, la selva y la playa
P2, L2 = (6, 118, -62), (3, 30, -113); C2 = cam(P2, L2, 56, 9)
B2 = un(C2, 560, 770, .74)
CH2 = [bot(C2, *q) for q in [(930, 330, 3.6, 205, 0, 1), (170, 1240, 4.2, 160, 0, 1), (890, 1330, 5.5, 215, -10, 1), (240, 300, 6.5, 190, 0, 1), (730, 1560, 8, 170, 0, 1), (980, 900, 9, 200, 0, 1), (100, 760, 10, 185, 0, 1), (560, 1640, 12, 195, 0, 1), (650, 210, 11, 180, 0, 1)]]
plano('F2', P2, L2, 56, lambda C: [], roll=9, selva=1, base=0, luna=[-.72, .34, -.70, 1.6], luzD=[-.45, .62, -.35], somR=120, botella=dict(p=B2, r=giroB(C2, 192, 14)), botellas=CH2, gotas=[un(C2, 400, 1400, .70) + [.046, giroB(C2, 8)], un(C2, 412, 1318, .70) + [.014, giroB(C2, 8)]], foco=[6, 60, 1.8], niebla=3.2, far=5000, hemiI=.42, solI=.62, marI=.95)
# ---- F3 · 3 s: la cámara sube y entra por la compuerta: el capitán ha soltado los mandos
P3, L3 = av(-.15, -.62, .55), av(.10, -.38, -4); R3 = 12; C3 = cam(P3, L3, 62, R3)
S3 = av(.16, -1.10, -2.62)
M3a = un(C3, 92, 500, 2.9)   # donde agarra la cuaderna: la mano, entera dentro del cuadro
def f3(C): return [per(C, 'ca', S3, ('w', M3a), ('l', .70, 1.30), 'k_histerico', (0, .1), lean=-5, buf=1, n=dict(tilt=-7), libre=[[*M3a, .25]], oL=dict(k='nada'), oR=dict(k='nada'), legIK=dict(hip=[0, 10], L=[-60, 0], R=[90, 0], kneeOut=.3))]
CJ3 = [dict(p=[.84, -1.10, -3.55], r=[0, -.25, 0]), dict(p=[.80, -.73, -3.60], r=[0, .15, 0]), dict(p=[-.86, -1.10, -3.9], r=[0, .2, 0]), dict(p=[-.62, -.90, -2.35], r=[.35, .5, .42]), dict(p=[.66, -1.02, -2.20], r=[-.45, -.35, -.30])]
CH3 = [bot(C3, *q) for q in [(300, 1500, 1.9, 110, 10), (180, 1290, 2.2, 60, 0), (760, 1560, 1.7, 205, 10), (880, 1380, 2.1, 150, 0), (520, 1700, 1.3, 195, 20), (960, 1700, 1.25, 240, 10), (130, 1690, 1.15, 160, 20), (380, 1830, 1.0, 215, 15)]]
plano('F3', P3, L3, 62, f3, roll=R3, avion=dict(p=AV), luna=lunaEn(C3, 600, 660, 1.5), cajas=CJ3, botellas=CH3, nubesP=[un(C3, x, y, 90) + [90, .9, i, '#6f93dc'] for i, (x, y) in enumerate([(200, 1750), (620, 1850), (1000, 1760)])], luzD=[-.35, .35, -.85], azul=.75, hemiI=1.1, **AIRE)
def suelo(C, x, y, h=0): q = un(C, x, y, 1); t = (h - C[1]) / (q[1] - C[1]); return [C[i] + (q[i] - C[i]) * t for i in range(3)]   # el punto del suelo (a altura h) que se ve en ese píxel
def suelto(C, k, p, rot=0, s=1, o={}, **x): return dict(dict(who='ob', id='%s%d' % (k, rn.randint(0, 9999)), ob2=dict(k=k + '111', **o), foot=p, H=1.46 * s, rot=rot, zBias=.3, noContacto=1, sinSil=1), **x)
# ---- E1 · frase 4: el general, tan a gusto en su hamaca; detrás, la base
PE1, LE1 = (.12, 1.50, 7.7), (.05, 1.86, 0); CE1 = cam(PE1, LE1, 47)
SE1 = [.12, .30, 2.92]; TUMBA = dict(hip=[0, 0], L=[590, -900], R=[420, -810], rotL=70, rotR=78, kneeOut=.15)
def e1(C): return [per(C, 'ge', SE1, ('l', -.72, 1.20), ('l', .66, 1.36), 'k_carcajada', (.2, 0), lean=-24, n=dict(tilt=14), legIK=TUMBA, noContacto=1, oL=O('coco', 1.05, -4), oR=dict(k='nada')),
    per(C, 'ay', [1.02, 0, 1.75], ('l', -.20, 1.16), ('l', .26, 1.02), 'k_deadpan', (-.6, .1), oL=O('libreta', .95, -6), oR=dict(k='nada')),
    suelto(C, 'coco', suelo(C, 330, 1555), 0, .85, o=dict(so=1, gi=-78)), suelto(C, 'coco', suelo(C, 150, 1700), 0, .9, o=dict(so=1))]
MA1 = [[-1.9, 0, 3.6, .9, 0, .3, 0, 1], [1.95, 0, 3.4, .9, 0, 1.2, 0, 1]]
plano('E1', PE1, LE1, 47, e1, luna=[-.30, .62, -1, .9], luzD=[-.55, .62, .50], matas=MA1, gramo=[.66, 0, 4.25, .72])
# ---- E2 · frase 5: los trescientos, apretujados en la puerta… y «clinc»
PE2, LE2 = (.03, .95, 1.35), (0, 1.66, -6); CE2 = cam(PE2, LE2, 54)
NA = dict(k='nada')
def e2(C):   # fila, x, altura, z, cara: delante 3 enteros y 2 medio paso atrás; detrás, montados unos encima de otros hasta el techo; lo que queda lo llena el fondo pintado
    F = [('s03', -.66, 0, -4.50, 'k_miedo'), ('ge', .01, 0, -4.44, 'k_susto'), ('s06', .69, 0, -4.50, 'k_panico'), ('s08', -1.36, 0, -4.90, 'k_susto'), ('s04', 1.40, 0, -4.90, 'k_susto'),
         ('s02', -1.02, .62, -5.02, 'k_panico'), ('ay', -.35, .68, -5.04, 'k_deadpan'), ('s07', .35, .62, -5.02, 'k_miedo'), ('s12', 1.04, .66, -5.02, 'k_panico'),
         ('s01', -1.22, 1.12, -5.17, 'k_miedo'), ('s18', -.66, 1.16, -5.19, 'k_susto'), ('s11', .0, 1.14, -5.17, 'k_miedo'), ('s15', .64, 1.12, -5.19, 'k_panico'), ('s13', 1.17, 1.12, -5.17, 'k_miedo'),
         ('s14', -.94, 1.58, -5.25, 'k_susto'), ('s09', -.33, 1.60, -5.25, 'k_rabia'), ('s17', .33, 1.60, -5.25, 'k_miedo'), ('s05', .94, 1.56, -5.25, 'k_sorpresa')]
    out = []
    for i, (w, x, y, z, f) in enumerate(F):
        k = dict(n=dict(tilt=round(-5 * x + (3 if i % 2 else -3), 1)))
        if y: k.update(noContacto=1, corteP=[[-1, y + .42, z], [1, y + .42, z]])
        if w != 's03': k.update(oL=NA, oR=NA)
        look = (round(-.35 * x, 2), .75)
        out.append(per(C, w, [x, y, z], ('l', -.22, .74), ('l', .22, .74), f, look, **k) if y or w in ('s08', 's04') else vec(w, x, z, look, face=f, **k))
    return out
GB2 = suelo(CE2, 540, 1690); B2b = [GB2[0], .14, GB2[2]]
plano('E2', PE2, LE2, 54, e2, luna=[.55, .8, -1, .9], luzD=[-.45, .62, .62], puerta=1.95, botella=dict(p=B2b, r=giroB(CE2, 112, 12), s=1.55), hide=['hamaca', 'palH', 'gramo'], foco=[9, 60, 3], fx=[dict(t='clinc111', r=1.25, c=[round(v) for v in pr(CE2, [B2b[0], .12, B2b[2]])[:2]])], matas=[[-1.8, 0, -2.2, .8, 0, .4, 0, 1], [1.6, 0, -2.0, .8, 0, 2, 0, 1]])
# ---- M2 · trescientos faroles que corren al mismo punto
PM2, LM2 = (6, 130, 190), (0, 47, 0); CM2 = cam(PM2, LM2, 60)
def faroles(n, u0=0, seed=4):   # n faroles en 11 caminos que se curvan y se juntan en la puerta; u0 0 = lejos, 1 = todos en la puerta
    r = random.Random(seed); L = []; K = 11
    for i in range(n):
        k = i % K; a = k / K * 2 * pi + .25 * math.sin(k * 2.3); u = ((i // K) + r.random() * .8) / (n / K); R = 3 + (1 - u0) * (104 if math.sin(a) > -.2 else 88) * u ** 1.25; b = a + .75 * math.sin(k * 1.7 + 1) * (R / 100) + .16 * math.sin(R * .13 + k)
        L.append([round(R * math.cos(b) + r.uniform(-.7, .7), 2), round(-3 + R * math.sin(b) * 1.0 + r.uniform(-.7, .7), 2), round(.62 + .25 * r.random(), 2), 8])
    return L
plano('M2', PM2, LM2, 60, lambda C: [], faroles=faroles(299) + [[0, -3, 1.7, 24]], antorchas=0, lampP=0, luna=lunaEn(CM2, 330, 118, .62), luzD=[-.3, .5, -.8], hemiI=.36, solI=.45, marI=.5, entI=.3, somR=130, far=5000, niebla=2.4, dof=0)
# ---- M4 · ¡BUM! en la puerta
PM4, LM4 = (.1, 1.20, 7.2), (0, 3.15, -6); CM4 = cam(PM4, LM4, 58)
r4 = random.Random(11)
def vuela(C):
    Q = [('almohada', 190, 640, 6.4, -35, 1.5), ('oso', 880, 800, 6.2, 24, 1.5), ('reloj', 790, 330, 7, -25, 1.5), ('botella', 300, 260, 7, 130, 1.5)]
    return [suelto(C, k, un(C, x, y, z), a, s, plano=1, zBias=3) for k, x, y, z, a, s in Q]
TE4 = [dict(k=r4.choice(['terron', 'terronC']), p=un(CM4, 540 + 560 * math.cos(a) * m, 1190 - 1000 * abs(math.sin(a)) * m, r4.uniform(5, 10)), s=r4.uniform(.7, 2.1), r=[r4.random() * 6, r4.random() * 6, 0]) for a, m in [(r4.random() * 6.28, r4.uniform(.40, 1.05)) for _ in range(150)]]
MA4 = [un(CM4, 540 + 520 * math.cos(a) * m, 1100 - 950 * abs(math.sin(a)) * m, r4.uniform(5, 9)) + [r4.uniform(.45, .85), r4.random() * 6, r4.random() * 6, r4.random() * 6, r4.choice([2, 2, 3])] for a, m in [(r4.random() * 6.28, r4.uniform(.55, 1.05)) for _ in range(20)]]
SU4 = [dict(k=['terron', 'terronC'][i % 3 > 0], p=[q[0], .02, q[2]], s=z, r=[i * .7, i * 1.9, i * .4]) for i, (x, y, z) in enumerate([(70, 1560, 2.2), (190, 1505, 1.3), (330, 1530, 1.0), (455, 1490, 1.6), (600, 1560, 1.1), (700, 1500, 1.9), (985, 1500, 1.5), (1010, 1660, 2.4), (560, 1700, 1.3), (720, 1760, 2.0), (420, 1800, 1.5), (120, 1800, 1.1), (930, 1830, 1.4), (640, 1625, .7), (390, 1640, .8), (800, 1650, .8), (250, 1590, .9), (520, 1610, .6)]) for q in [suelo(CM4, x, y)]]
HO4 = [[*suelo(CM4, 560, 1790, .03), .62, 1.45, .3, 1.2, 2], [*suelo(CM4, 930, 1745, .03), .5, -1.5, .2, -.6, 3]]
F4a, F4b = suelo(CM4, 265, 1700), suelo(CM4, 860, 1560)
plano('M4', PM4, LM4, 58, vuela, boom=dict(p=[0, .1, -3.2], u=.55, luz=.42), tapada=1, puerta=0, obj3=TE4 + SU4, matas=MA4 + HO4, antorchas=0, faroles3=[dict(p=[F4a[0], .09, F4a[2]], r=[0, .5, 1.45], s=1.2), dict(p=[F4b[0], 0, F4b[2]], r=[0, .2, .05], s=1.2)], luna=[.5, .7, -1, .9], luzD=[-.5, .6, .55], hide=['hamaca', 'palH', 'gramo'], foco=[14, 70, 3])
json.dump(ST, open(sys.argv[1], 'w'))
