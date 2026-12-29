# boc108.py — BOCETOS CON PERSONAJES del 108 (bocetos/c_*): python3 boc108.py salida.json [nombre,nombre]; luego PJN=1 TRAZO=1 node stills.js salida.json carpeta
# Un plano por escena de «LO QUE SE VE» del guion. Cámara, sitios y manos salen de motor108.py: ('w', punto) = la mano toca ese punto del mundo · ('l', dx, dy) = libre, en metros desde los pies.
import json, math, os, re, sys; AQUI = os.path.dirname(os.path.abspath(__file__))
pi = math.pi; rad = math.radians; FPS = 30
src = open(AQUI + '/motor108.py').read()
def lin(a, b, t): return max(0, min(1, (t - a) / (b - a)))
def ss(a, b, t): u = lin(a, b, t); return u * u * (3 - 2 * u)
def r3(v): return [round(x, 4) for x in v]
exec(src[:src.index("# ---------- un personaje")])
CAB = dict(la=(1.74, .57), je=(1.56, .71), vi=(1.66, .66), af=(1.70, .54), ab=(1.55, .62), pa=(1.62, .61), tr=(1.76, .59))      # centro y ancho de la cabeza en metros (CLAVES_REPARTO.md)
O = lambda k, s=1, r=0, **x: dict(k=k + "108", s=s, r=r, **x)
NADA = dict(k='nada')
def per(C, who, foot, L, R, face, look=(0, 0), **k):
    f = P3(foot); o = {}; lean = k.get('lean', 0); hip = (k.get('legIK') or {}).get('hip', (0, 0))
    for a, q in (('L', L), ('R', R)):
        d = mano(C, who, f, q[1], a, lean, hip) if q[0] == 'w' else libre(who, q[1], q[2], a); o[a] = dict(d=[round(v, 1) for v in d], hand='fist', **({} if q[-1] == 'det' else {'front': 1}))
    c = dict(who=who, id=k.pop('id', who), H=MD[who][0], foot=r3(f), pose=o, face=face, look=list(look), legIK=dict(hip=[0, 10], L=[0, 0], R=[0, 0], kneeOut=.2), zBias=.3, mTono=.22); c.update(k)
    if who in CAB:
        x = pr(C, [f[0], f[1] + CAB[who][0], f[2]]); p = pr(C, f); w = CAB[who][1] * x[3]; print('  %-6s cabeza x %4d y %4d ancho %3d (%d%%) pies y %d%s' % (c['id'], x[0], x[1], w, w / 10.8, p[1], '  <<< FUERA' if x[0] - w / 2 < 0 or x[0] + w / 2 > 1080 else ''), file=sys.stderr)
    return c
def suelto(id, k, foot, H, rot=0, pivot=(0, 0), zb=.3, **o): return dict(ob2=dict(k=k + '108', **o), id='o_' + id, foot=r3(P3(foot)), H=H, rot=rot, pivot=list(pivot), somP=0, zBias=zb, noCast=1)
def paso(who, u, A=150, B=110, s=1): lg = anda(who, u * 2 * A * MD[who][0] / 1700 / .55, 1.2, s * 1.2, A, B)[0]; return lg      # u = momento del paso (0..1)
def carro(p, ry, inc):      # carretilla 3D: dónde quedan los dos puños (local ±.27, 1,565, −.79, girando sobre el eje)
    a = rad(inc); y = .20 + 1.365 * math.cos(a) - .29 * math.sin(a); z = -.50 - 1.365 * math.sin(a) - .29 * math.cos(a); return [[p[0] + s * .27 * math.cos(ry) + z * math.sin(ry), p[1] + y, p[2] - s * .27 * math.sin(ry) + z * math.cos(ry)] for s in (1, -1)]
ST = []
def plano(nombre, p, l, fov, f, **k):
    if len(sys.argv) > 2 and not any(q in nombre for q in sys.argv[2].split(',')): return
    print(nombre, file=sys.stderr); C = list(p) + list(l) + [fov, 0]; ST.append(dict(dict(name=nombre, t=0, hora=17.5, p=list(p), l=list(l), fov=fov, chars=f(C)), **k))
TIRON = dict(rz=-.42, cuajo=.8)

# 1 · F0: por la acera de enfrente, con el camión y el estadio detrás (la cámara la coge de tres cuartos: ella más cerca que el cajero)
def f01(C):
    P = [-2.55, 0, 10.9]; a, b = carro(P, -pi / 2, 22); lg = dict(hip=[0, 6], L=[-135, 0], R=[125, -75], rotL=0, rotR=32, kneeOut=.22)
    return [per(C, 'la', [-.86, 0, 11.0], ('w', a), ('w', b), 'k_contento', (-.5, 0), lean=-7, legIK=lg, oL=NADA, oR=NADA, cad=-18, n=dict(tilt=-3))]
plano('c_01_F0_carretilla', (.35, 1.45, 15.6), (-1.80, 1.6, 10.6), 52, f01, solE=0, hide=['cajeroRojo'], carretilla=dict(p=[-2.55, 0, 10.9], ry=-pi / 2, incl=22, rueda=.7), cajero=dict(en='carretilla', ry=1.57), camion=dict(p=[-2.02, -.14, 7.2], ry=0, tapa=1), palotes=0)

# 2 · de vuelta en su sitio: él abre y están todos los fajos. ELLA NO SE ENTERA NI ÉL LA VE: se va de espaldas por la acera con la carretilla vacía, detrás de él
def f02(C):
    P = [-9.70, 0, 1.05]; ry = -pi / 2 - .098; a, b = carro(P, ry, 44); lg = dict(hip=[0, 6], L=[-40, 0], R=[45, -70], rotL=0, rotR=20, kneeOut=.2)
    return [per(C, 'la', [-7.85, 0, 1.23], ('w', a, 'det'), ('w', b, 'det'), 'k_contento', nuca=1, oL=NADA, oR=NADA, legIK=lg, cad=10, n=dict(tilt=3)),
        per(C, 'je', [-1.02, 0, 1.22], ('l', -.50, .98), ('l', .50, 1.06), 'k_susto', (1, -.55), lean=6, n=dict(tilt=7))]
plano('c_02_todo_en_orden', (3.05, 1.5, 2.3), (-.9, 1.30, .92), 60, f02, cajero=dict(puerta=.8, ry=.28), carretilla=dict(p=[-9.70, 0, 1.05], ry=-pi / 2 - .098, incl=44, rueda=.7), palotes=17)

# 3 · «¿Dónde está el robo?»
def f03(C): return [per(C, 'je', [-1.02, 0, .95], ('w', [-.42, 1.22, .9]), ('w', [-.36, .92, 1.0]), 'k_rabia', (.9, -.1), lean=5, n=dict(tilt=5)),
    per(C, 'vi', [1.02, 0, 1.45], ('l', -.45, 1.42), ('l', .36, 1.42), 'k_deadpan', (-.4, 0), oR=O('bocadillo', .8, 8), n=dict(tilt=-12))]
plano('c_03_donde_esta_el_robo', (.32, 1.35, 6.35), (.07, 1.58, .9), 57, f03, cajero={}, palotes=17)

# 4 · el tirón, en dos momentos del mismo viaje de cámara: a) la cadena se lleva el CAJERO y la FAROLA a la vez y el vigilante para el tráfico con la mano de goma · b) por delante, ella agarrada al volante
def giraC(P, ry, rz, q):      # punto local del cajero → mundo
    x, y, z = q; a, b = x * math.cos(rz) - y * math.sin(rz), x * math.sin(rz) + y * math.cos(rz); return r3([P[0] + a * math.cos(ry) + z * math.sin(ry), P[1] + b, P[2] - a * math.sin(ry) + z * math.cos(ry)])
CJ4 = ([4.15, .10, 4.75], .30, -.26); AN = lambda y, k=1: [giraC(*CJ4, (x * k, y, z)) for x, z in ((-.50, .46), (.50, .46), (.50, -.36), (-.50, -.36))]
def vuelta(y): a = AN(y); return [[a[i], a[(i + 1) % 4], .02] for i in range(4)]
K4 = dict(palotes=17, farola=dict(p=[2.75, 0, 3.75], rz=-.42, cuajo=.8), cajero=dict(p=CJ4[0], ry=CJ4[1], rz=CJ4[2]), camion=dict(p=[7.95, -.14, 6.1], ry=0, cola=12, tapa=1),
    cadena=dict(caj=0, far=1, candado=0, tramos=vuelta(.72) + vuelta(.58) + [['farola', AN(.65)[0], .10], [AN(.65)[1], 'camion', .01]]))
def f04a(C): return [per(C, 'vi', [3.22, -.14, 8.9], ('l', -.50, 1.42), ('l', .36, 1.02), 'k_deadpan', (-.7, 0), oL=O('manaza', 1.0, -6, v=1), oR=O('bocadillo', .8, 8), lean=-2, n=dict(tilt=-4))]
plano('c_04a_la_cadena', (3.75, 1.25, 13.2), (3.72, 1.95, 5), 58, f04a, hide=['cajeroRojo'], solE=0, **K4)
K4b = dict(K4, farola=TIRON, camion=dict(p=[6.0, -.14, 6.7], ry=0, cola=12, tapa=1), cajero=dict(p=[2.0, .1, 5.4], ry=.3, rz=-.2), cadena=dict(caj=0, far=1, candado=0, tramos=[['farola', 'camion', .01]]))
def f04b(C): return [per(C, 'la', [7.12, 0, 7.0], ('w', [7.80, 1.36, 6.86]), ('w', [7.80, 1.42, 7.18]), 'k_chulo', (.4, 0), sinP=1, zBias=0, somP=0, oL=NADA, oR=NADA),
    per(C, 'vi', [6.60, -.14, 8.50], ('l', -.30, .96), ('l', .50, 1.62), 'k_contento', (.6, 0), oL=O('bocadillo', .8, -6), n=dict(tilt=5))]
plano('c_04b_ella_al_volante', (9.35, 1.5, 11.1), (5.0, 1.75, 5.2), 59, f04b, **K4b)

# 5 · garaje: el localizador en su balda, enchufado; la persiana a medio bajar · 5b: el cajero ya de vuelta, con el localizador de regalo
def f05(C):
    f = [26.65, 0, 16.78]; return [per(C, 'la', f, ('l', -.15, .84), ('l', .15, .84), 'k_chulo', (.2, -.7), oL=dict(k='punto108', s=1.15, x=150, y=-40, l=260), oR=NADA, legIK=sent('la', .52, 14), cad=6),
        suelto('loc', 'localizador', [27.70, 1.11, 19.3], 2.7, 0, (0, 118), c=1, luz=1)]
plano('c_05_garaje', (27.1, 1.35, 11.9), (27.45, 1.24, 18), 48, f05, puertaG=.60, garLuz=1, cargador=1, cajero=dict(en='garaje'))
def f05b(C): return [per(C, 'je', [1.06, 0, 1.30], ('l', -.30, .62), ('l', .50, 1.22), 'k_panico', (-1, .5), lean=-9, legIK=dict(hip=[10, 26], L=[-40, 0], R=[60, 0], kneeOut=.5), oR=O('movil', .95, 6, on=1), n=dict(tilt=-8)),
    suelto('loc', 'localizador', [-.02, 1.86, .52], 3.8, 0, (0, 118), c=1, lazo=1, bat=1, luz=0)]
plano('c_05b_de_vuelta_cargado', (.55, 1.5, 5.6), (.52, 1.52, .8), 53, f05b, cajero={}, palotes=19)

# 6 · el baile
def f06(C): return [per(C, 'je', [1.36, 0, 1.75], ('l', -.62, 1.62), ('l', .66, 1.48), 'k_carcajada', (0, 0), lean=-6, legIK=dict(hip=[-14, 0], L=[-30, -150], R=[10, 0], rotL=-22, rotR=0, kneeOut=.35), oR=O('movil', .85, 6, on=1), n=dict(tilt=8))]
plano('c_06_baila', (1.05, 1.35, 6.3), (.80, 1.35, .8), 52, f06, ladrillos=1, palotes=19, final=1)

# 7 · llueven baños
def f7a(C): return [per(C, 'je', [-5.35, 0, 2.35], ('l', -.60, 1.62), ('l', .62, 1.42), 'k_carcajada', (.3, 0), lean=6, legIK=dict(hip=[14, 0], L=[-10, 0], R=[30, -150], rotL=0, rotR=22, kneeOut=.35), oL=O('movil', .85, -6, on=1), n=dict(tilt=-7))]
plano('c_07a_la_sombra', (-3.9, 1.6, 6.9), (-6.0, 1.42, 1.9), 56, f7a, ladrillos=1, palotes=19, final=1, lluvia=.42)
def f7b(C): return [per(C, 'je', [-.62, 0, 3.45], ('l', -.58, 1.20), ('l', .60, 1.42), 'k_susto', (-.5, 1), lean=5, legIK=dict(hip=[10, 20], L=[-40, 0], R=[60, 0], kneeOut=.3), oL=O('movil', .85, -6, on=1), n=dict(tilt=-9))]
plano('c_07b_caen_en_fila', (1.9, 1.0, 7.6), (-2.75, 2.25, 1.6), 66, f7b, ladrillos=1, palotes=19, final=1, lluvia=4.70)
def f7c(C): return [per(C, 'je', [1.30, 0, 2.65], ('l', -.47, 1.52), ('l', .47, 1.52), 'k_susto', (-1, 0), lean=5, n=dict(tilt=6))]
plano('c_07c_el_octavo', (1.6, 1.25, 7.55), (.36, 1.8, 1.6), 58, f7c, ladrillos=1, palotes=19, final=1, lluvia=8.52)

# 8 · ocupado
def f08(C): return [per(C, 'vi', [-.03, .10, 1.72], ('l', -.25, .86), ('l', .23, .80), 'k_contento', (.1, 0), oL=O('bocadillo', .8, -6), oR=O('periodico', .75), legIK=sent('vi', .50, 10), zBias=.1, somP=0, noContacto=1),
    per(C, 'je', [1.30, 0, 2.2], ('l', -.40, .74), ('l', .40, .74), 'k_deadpan', (-1, 0), lean=3)]
plano('c_08_ocupado', (.15, 1.4, 7.1), (.60, 1.30, 1.6), 50, f08, ladrillos=1, banos=8, puertaB=1, palotes=19, final=1)

# ---------- la multitud (multitud108.js): grupos de 4; el foot, en el centro de los suyos ----------
COLA = re.findall(r"'(\w+)'", re.search(r'const ORD = \[(.*?)\];', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'multitud108.js')).read()).group(1))      # el mismo orden que COLA108(i) de multitud108.js
for w, m in dict(h09=(1.44, 840, 880), h28=(1.43, 820, 880)).items(): MD[w] = MD0[w] = m      # medidas de los hinchas que hacen un gesto propio (CUERPO de multitud108.js)
NC = len(COLA)
def azar(i, s=0): v = math.sin(i * 12.9898 + s * 78.233) * 43758.5453; return v - math.floor(v)
def sy(z): return 0 if z < 4 or z > 10 else -.14
def grupos(C, L, n=4, **k):      # L = [(quién, x, z, {claves}), …] en orden → grupos de n seguidos como mucho y con menos de .9 m de fondo hacia la cámara (con más, el lienzo del grupo corta las botas del primero)
    r = ejes(C)[2]; q = math.hypot(r[0], r[2]); fo = lambda a: pr(C, [a[1], 0, a[2]])[2]; o = []; G = [[]]
    for a in L:
        g = G[-1]; f = [fo(b) for b in g + [a]]
        if g and (len(g) == n or max(f) - min(f) > k.get('fondo', .9) or fo(g[0]) < k.get('suelto', 0)): G.append([a])
        else: g.append(a)
    for j, g in enumerate(G):
        fx = sum(a[1] for a in g) / len(g); fz = sum(a[2] for a in g) / len(g); fy = sy(fz)
        o.append(dict(who='grupo', id=k.get('id', 'g') + str(j), foot=r3([fx, fy, fz]), modo=k.get('modo'), t=k.get('t', 1.3), eje=r3([r[0] / q, r[2] / q]), zBias=.3, mTono=.22, gente=[dict(dict(who=a[0], p=r3([a[1] - fx, sy(a[2]) - fy, a[2] - fz]), **(dict(oR=0) if a[0] == 'h01' else {})), **a[3]) for a in g]))
    px = [CAB.get(a[0], (1.7, .6))[1] * ejes(C)[4] / pr(C, [a[1], 1.65, a[2]])[2] for a in L]; print('  %d personas, cabezas de %d a %d px' % (len(L), min(px), max(px)), file=sys.stderr); return o

# 9 · llegan a la fila de baños, no hay paso, y se giran hacia el cajero rojo: los de delante aún miran los baños, dos señalan, el letrero rojo asoma por detrás en primer término
def f09(C):
    L = []; i = 0; S = {(6, 2): 'h09', (6, 4): 'h28'}; G9 = [w for w in COLA if w not in S.values()]; ESP = {(0, 0), (0, 1), (0, 2), (0, 3), (0, 5), (0, 6), (1, 1), (1, 4), (1, 6), (2, 3)}
    for f in range(7):
        n = 8 if f % 2 == 0 else 7
        for j in range(n):
            if (f, j) == (6, 3) or i >= len(G9) and (f, j) not in S: continue
            x, z = -4.9 + (j + (0 if n == 8 else .5)) * .98 + .16 * (azar(i, 1) - .5), 3.05 + f * .98 + .22 * (azar(i, 2) - .5)
            if (f, j) == (6, 4): x -= .30
            if (f, j) in S: w = S[f, j]; d = dict(pose=dict(L=dict(d=[round(v, 1) for v in libre(w, -.34, .80, 'L')], hand='fist', front=1), R=dict(d=[round(v, 1) for v in libre(w, .70, 1.48, 'R')], hand='fist', front=1)), face='k_sorpresa', look=[.9, 0], lean=5)
            else: w = G9[i]; i += 1; d = dict(nuca=1) if (f, j) in ESP else dict(look=[round(.5 * (azar(i, 3) - .5) + .2, 2), -.1])
            L.append((w, x, z, d))
    return grupos(C, L, 4)
plano('c_09_se_giran_todos', (-.75, 6.9, 15.9), (-1.75, .85, 5.2), 44, f09, ladrillos=1, banos=8, palotes=19, final=1, solE=0, somR=26, enf=0)

# 10a · diez euros o no hay bocadillo: el del afro, con la tarjeta en la mano, y todos los demás detrás
def cola(C, x0, n, z=11.75, sep=.62, i0=0, esq=17.6, **k):      # sale del cajero rojo hacia +x y dobla la esquina de la bocacalle
    L = []; i = i0; x = x0; zz = z
    for j in range(n):
        while COLA[i % NC] in k.get('sin', ()): i += 1
        L.append((COLA[i % NC], x + .10 * (azar(j, 4) - .5), zz + k.get('gira', 0) * min(1, j / 6) - k.get('curva', 0) * math.sin(pi * min(1, x / esq)) + .28 * (1 if j % 2 else -1) * (.6 + .4 * azar(j, 5)) * (1 if x < esq else .4), {})); i += 1
        if x < esq: x += sep
        else: zz += sep
    return grupos(C, L, 4, modo='cola', id=k.get('id', 'q'), suelto=k.get('suelto', 0))
def f10a(C): return [per(C, 'af', [.66, 0, 11.40], ('l', -.34, 1.02), ('l', .50, 1.16), 'k_susto', (.7, .1), oR=O('tarjeta', .95, 8), lean=-3, buf=-.3, n=dict(tilt=5))] + cola(C, 1.50, 28, z=11.5, gira=.85, suelto=6.4, sin=('af',))
plano('c_10a_diez_euros', (-3.5, 2.9, 8.7), (.34, 2.05, 11.6), 62, f10a, cuenta=10, solE=1)
def f10b(C):      # uno ya está pagando, de espaldas a la calle, y siguen llegando: cuatro cruzan
    v = [dict(who=w, id='v%d' % i, foot=[x, -.14, z], modo='anda', t=t, nuca=1, zBias=.3, mTono=.22) for i, (w, x, z, t) in enumerate((('h14', -2.35, 8.25, .4), ('h32', -.95, 7.35, 1.1), ('h13', -.15, 8.55, 1.75), ('h05', 1.3, 8.0, 2.3)))]
    return [dict(who='h40', id='paga', foot=[.10, 0, 11.98], nuca=1, zBias=.3, mTono=.22)] + cola(C, 1.05, 51, curva=.7, suelto=14, esq=20.4, sin=('af', 'h40', 'h14', 'h32', 'h13', 'h05')) + v
plano('c_10b_la_cola', (-7.0, 5.0, 5.6), (3.12, 1.85, 11.9), 60, f10b, cuenta=1480, solE=1, somR=30)

# 11 · llega el camión de siempre, con el «10 €» ya limpio, y baja la dueña con la llave: detrás, el cajero rojo con los 3.000 €
CAM = dict(p=[4.18, -.14, 8.6], ry=pi, tapa=0)
def f11(C): return [per(C, 'la', [2.10, -.14, 7.12], ('w', [2.78, 1.25, 7.55]), ('l', .46, 1.18), 'k_contento', (-.3, 0), oL=NADA, oR=O('llave', .95), lean=-2, n=dict(tilt=4), cad=14)]
plano('c_11_la_duena', (2.32, 1.5, 3.75), (2.22, 1.72, 9), 64, f11, solE=1, cuenta=3000, camion=CAM)

# 12 · «La señora que siempre nos lo devuelve»: los tres junto al camión; ella devuelve el saludo, el jefe mira el «10 €» de la puerta
def f12(C): return [per(C, 'vi', [1.42, 0, 10.35], ('l', -.50, 1.64), ('l', .20, .92), 'k_contento', (.8, 0), oR=O('bocadillo', .8, 6), n=dict(tilt=5)),
    per(C, 'je', [2.26, 0, 10.45], ('l', -.36, .70), ('l', .36, .70), 'k_triste', (1, -.6), lean=3, n=dict(tilt=6)),
    per(C, 'la', [3.62, 0, 11.2], ('l', -.38, 1.68), ('l', .20, .80), 'k_contento', (-.8, 0), lean=-3, n=dict(tilt=-5), cad=-12)]
plano('c_12_el_saludo', (2.58, 1.5, 15.4), (2.58, 1.95, 10), 66, f12, solE=0, ladrillos=1, banos=8, palotes=19, final=1, camion=CAM, hide=['cajeroRojo'])
json.dump(ST, open(sys.argv[1] if len(sys.argv) > 1 else 'c.json', 'w'))
