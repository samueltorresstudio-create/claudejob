# boc108.py — BOCETOS CON PERSONAJES del 108 (bocetos/c_*): python3 boc108.py salida.json [nombre,nombre]; luego PJN=1 TRAZO=1 node stills.js salida.json carpeta
# Un plano por escena de «LO QUE SE VE» del guion. Cámara, sitios y manos salen de motor108.py: ('w', punto) = la mano toca ese punto del mundo · ('l', dx, dy) = libre, en metros desde los pies.
import json, math, sys, os; AQUI = os.path.dirname(os.path.abspath(__file__))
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
plano('c_01_F0_carretilla', (.35, 1.45, 15.6), (-1.80, 1.6, 10.6), 52, f01, solE=0, hide=['cajeroRojo'], carretilla=dict(p=[-2.55, 0, 10.9], ry=-pi / 2, incl=22, rueda=.7), cajero=dict(en='carretilla', ry=1.57), camion=dict(p=[-2.02, -.14, 7.2], ry=0, tapa=.55), palotes=0)

# 2 · de vuelta en su sitio: él abre y los fajos están en orden; ella le saca brillo
def f02(C): return [per(C, 'la', [-.84, 0, .48], ('l', -.27, .74), ('w', [-.34, 1.50, .86]), 'k_contento', (.6, .1), oR=O('panuelo', 1.15, m=.5), lean=4, n=dict(tilt=5), cad=-10),
    per(C, 'je', [.98, 0, .95], ('w', [.36, .84, .85]), ('l', .52, 1.22), 'k_susto', (-.8, .6), lean=-3, n=dict(tilt=-5))]
plano('c_02_todo_en_orden', (.35, 1.45, 6.2), (.14, 1.25, .5), 49, f02, cajero=dict(puerta=.8), palotes=17)

# 3 · «¿Dónde está el robo?»
def f03(C): return [per(C, 'je', [-1.12, 0, .95], ('w', [-.42, 1.22, .9]), ('w', [-.36, .92, 1.0]), 'k_rabia', (.9, -.1), lean=5, n=dict(tilt=5)),
    per(C, 'vi', [1.10, 0, 1.75], ('l', -.50, 1.16), ('l', .44, 1.12), 'k_deadpan', (-.3, 0), oR=O('bocadillo', .8, 8), n=dict(tilt=-7))]
plano('c_03_donde_esta_el_robo', (1.75, 1.5, 6.6), (.08, 1.25, .9), 50, f03, cajero={}, palotes=17)

# 4 · el tirón, en dos momentos del mismo viaje de cámara: a) desde atrás, la cadena arranca la farola · b) por delante, ella al volante tan tranquila
CP4 = [6.0, -.14, 6.7]; K4 = dict(palotes=17, farola=TIRON, camion=dict(p=CP4, ry=0, cola=12, tapa=.55), cadena=dict(caj=1, far=1, tramos=[['cajeroD', 'farola', .3], ['farola', 'camion', .01]]))
def f04a(C): return [per(C, 'vi', [3.30, -.14, 8.25], ('l', -.50, 1.70), ('l', .36, 1.02), 'k_contento', (-.5, 0), oR=O('bocadillo', .8, 8), lean=-3, n=dict(tilt=-5))]
plano('c_04a_la_cadena', (.9, 1.1, 12.0), (3.55, 1.95, 5.2), 58, f04a, **K4)
def f04b(C): return [per(C, 'la', [7.15, 0, 7.0], ('w', [7.66, 1.36, 7.2]), ('w', [7.66, 1.30, 7.32]), 'k_chulo', (.4, 0), sinP=1, zBias=0, somP=0, oL=NADA, oR=NADA),
    per(C, 'vi', [6.60, -.14, 8.50], ('l', -.30, .96), ('l', .50, 1.62), 'k_contento', (.6, 0), oL=O('bocadillo', .8, -6), n=dict(tilt=5))]
plano('c_04b_ella_al_volante', (9.35, 1.5, 11.1), (5.0, 1.75, 5.2), 59, f04b, **K4)

# 5 · garaje
def f05(C):
    f = [26.65, 0, 16.78]; return [per(C, 'la', f, ('l', -.15, .84), ('l', .15, .84), 'k_chulo', (.2, -.7), oL=dict(k='punto108', s=1.15, x=150, y=-40, l=260), oR=NADA, legIK=sent('la', .52, 14), cad=6),
        suelto('loc', 'localizador', [27.615, .93, 19.3], 1.5, 0, (0, 118), c=1, cable=1, luz=1)]
plano('c_05_garaje', (27.1, 1.4, 12.1), (27.42, 1.12, 18), 49, f05, puertaG=1, cajero=dict(en='garaje'))

# 6 · el baile
def f06(C): return [per(C, 'je', [1.36, 0, 1.75], ('l', -.62, 1.62), ('l', .66, 1.48), 'k_carcajada', (0, 0), lean=-6, legIK=dict(hip=[-14, 0], L=[-30, -150], R=[10, 0], rotL=-22, rotR=0, kneeOut=.35), oR=O('movil', .85, 6, on=1), n=dict(tilt=8))]
plano('c_06_baila', (1.05, 1.35, 6.3), (.80, 1.35, .8), 52, f06, ladrillos=1, palotes=19, final=1)

# 7 · llueven baños
def f7a(C): return [per(C, 'je', [-5.35, 0, 2.35], ('l', -.60, 1.62), ('l', .62, 1.42), 'k_carcajada', (.3, 0), lean=6, legIK=dict(hip=[14, 0], L=[-10, 0], R=[30, -150], rotL=0, rotR=22, kneeOut=.35), oL=O('movil', .85, -6, on=1), n=dict(tilt=-7))]
plano('c_07a_la_sombra', (-3.9, 1.6, 6.9), (-6.0, 1.42, 1.9), 56, f7a, ladrillos=1, palotes=19, final=1, lluvia=.42)
def f7b(C): return [per(C, 'je', [-.62, 0, 3.45], ('l', -.58, 1.20), ('l', .60, 1.42), 'k_susto', (-.5, 1), lean=5, legIK=dict(hip=[10, 20], L=[-40, 0], R=[60, 0], kneeOut=.3), oL=O('movil', .85, -6, on=1), n=dict(tilt=-9))]
plano('c_07b_caen_en_fila', (1.9, 1.0, 7.6), (-2.75, 2.25, 1.6), 66, f7b, ladrillos=1, palotes=19, final=1, lluvia=4.70)
def f7c(C): return [per(C, 'je', [1.30, 0, 2.65], ('l', -.47, 1.52), ('l', .47, 1.52), 'k_susto', (-1, 0), lean=5, n=dict(tilt=6))]
plano('c_07c_el_octavo', (1.6, 1.25, 7.55), (.36, 1.8, 1.6), 58, f7c, ladrillos=1, palotes=19, final=1, lluvia=8.16)

# 8 · ocupado
def f08(C): return [per(C, 'vi', [-.03, .10, 1.72], ('l', -.26, .98), ('l', .22, .94), 'k_contento', (.1, 0), oL=O('bocadillo', .8, -6), oR=O('periodico', .8), legIK=sent('vi', .50, 10), zBias=.1, somP=0, noContacto=1),
    per(C, 'je', [1.30, 0, 2.2], ('l', -.40, .74), ('l', .40, .74), 'k_deadpan', (-1, 0), lean=3)]
plano('c_08_ocupado', (.15, 1.4, 7.1), (.60, 1.30, 1.6), 50, f08, ladrillos=1, banos=8, puertaB=1, palotes=19, final=1)

# 11 · la dueña
def f11(C, cp=(1.0, -.14, 8.5)): return [per(C, 'la', [cp[0] + 1.92, .24, 9.95], ('w', [cp[0] + 1.62, 1.26, 9.50]), ('l', .43, 1.24), 'k_contento', (.4, 0), oL=NADA, oR=O('llave', .95), lean=3, legIK=dict(hip=[0, 10], L=[-10, -40], R=[70, 215], rotL=0, rotR=6, kneeOut=.3), n=dict(tilt=4), cad=14)]
plano('c_11_la_duena', (2.05, 1.45, 14.4), (2.55, 1.5, 9.4), 48, f11, solE=0, banos=8, ladrillos=1, final=1, camion=dict(p=[1.0, -.14, 8.5], ry=0, tapa=0))

# 12 · «La señora que siempre nos lo devuelve»
def f12(C): return [per(C, 'vi', [-1.55, 0, 3.55], ('l', -.36, .92), ('l', .60, 1.74), 'k_contento', (.4, 0), oL=O('bocadillo', .8, -6), n=dict(tilt=6)),
    per(C, 'je', [-.15, 0, 3.6], ('l', -.34, .70), ('l', .34, .70), 'k_triste', (.2, -.4), lean=2, n=dict(tilt=4))]
plano('c_12_el_saludo', (-.7, 1.4, 8.4), (-.78, 1.42, 3.4), 50, f12, ladrillos=1, banos=8, palotes=19, final=1)
# 9 y 10 (la multitud) van en su sitio cuando estén los 24 hinchas de multitud108.js
json.dump(ST, open(sys.argv[1] if len(sys.argv) > 1 else 'c.json', 'w'))
