# boc111_b.py — BOCETOS DEL 111, 2.ª TANDA: E3 E4 E5 E6 E7 M1 M3. Lo lanza r_b.sh. Usa las ayudas de boc111.py (per, vec, un, bot, giroB, av…) y los decorados de extra111_b.js.
import runpy, sys, json, math, os
_a = sys.argv; sys.argv = [_a[0], '/dev/null', 'NINGUNO']; N = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'boc111.py')); sys.argv = _a
per, vec, un, bot, giroB, av, giro, pr, O, MONTA, lunaEn, AIRE, MD = (N[k] for k in 'per vec un bot giroB av giro pr O MONTA lunaEn AIRE MD'.split()); pi, rad = math.pi, math.radians
ST = []; AV = N['AV']; suelo, suelto, cam = N['suelo'], N['suelto'], N['cam']
def plano(nombre, p, l, fov, f, **k):
    if len(sys.argv) > 2 and nombre not in sys.argv[2].split(','): return
    print(nombre, file=sys.stderr); C = list(p) + list(l) + [fov, k.get('roll', 0), k.get('up', (0, 1, 0))]; ST.append(dict(dict(name=nombre, t=1.3, hora=22, p=list(p), l=list(l), fov=fov, chars=f(C)), **k))
NADA = dict(k='nada')
FA = lambda s=.95, **k: O('farolL', s, 0, **k)
def w(C, x, y, z): return ('w', un(C, x, y, z))
def pie(C, x, z, y=0): return [un(C, x, 960, z)[0], y, un(C, x, 960, z)[2]]   # pies a la altura y, en la columna x de la pantalla y a z metros de la cámara
def manoP(C, foot, dx, dy, z=.06): _, f, r, u, _ = N['ejes'](C); return [foot[i] + r[i] * dx + u[i] * dy - f[i] * z for i in range(3)]   # dónde cae una mano libre ('l', dx, dy)
def farol(C, q, s=1.1): return suelto(C, 'farolL', q, 0, s, plano=1, zBias=.5, sinLuz=1)   # farol de mano ENCENDIDO: va suelto sobre la mano para que la noche no lo apague
def brillo(C, q, s=1, a=.85): c = suelto(C, 'brillo', q, 0, s, plano=1, zBias=9, sinLuz=1); c['ob2']['a'] = a; return c
def velo(C, z, a): c = suelto(C, 'velo', un(C, 540, 960, z), 0, 1, plano=1, zBias=99, sinLuz=1); c['ob2']['a'] = a; return c
OJ = dict(w=1)   # cara con ojeras
# ---- E3 · frase 6: el general recoge la botella muerto de risa; sus soldados, con ojeras, asoman por la puerta
P, L = (-.10, 1.40, .55), (-.02, 1.30, -6)
def e3(C):
    g = pie(C, 752, 3.95)
    A = [('s03', 150, 5.15, 0, 'k_aburrido', (.4, 0)), ('s08', 400, 6.15, 0, 'k_triste', (.5, 0)), ('s01', 292, 6.9, .40, 'k_preocupado', (.5, -.1)), ('s07', 520, 7.2, .56, 'k_aburrido', (.4, -.2))]
    return [per(C, 'ge', g, w(C, 478, 985, 3.8), ('l', .42, .92), 'k_carcajada', (-.5, .1), lean=5, oL=O('botella', 1.2, 10, ag='cuello'), oR=NADA, n=dict(tilt=8), legIK=dict(hip=[0, 14], L=[-20, 0], R=[24, 0], kneeOut=.35))] + [
        dict(who=q, id=q, foot=pie(C, x, z, y), look=list(lk), zBias=.3, face=c, n=dict(tilt=[-7, 6, -5, 8, -6, 5][i], ex=OJ), oL=NADA if q != 's03' else None, oR=NADA if q != 's08' else None) for i, (q, x, z, y, c, lk) in enumerate(A)]
CE = cam(P, L, 50)
plano('E3', P, L, 50, e3, puerta=1.75, luna=[-.5, .5, -.8, 1.3], luzD=[-.55, .60, .50], botellas=[[*suelo(CE, 250, 1640, .07), 1.57, 0, 1.1, 1.1], [*suelo(CE, 120, 1560, .07), 1.57, .5, 2.2, 1.1], [*suelo(CE, 985, 1560, .07), 1.57, 0, -.8, 1.1]], matas=[[-1.35, 0, -1.9, .55, 0, .4, 0, 1]])
# ---- E4 · frase 8: dentro del avión. El capitán pregunta; él, a caballo en la bomba, sopla otra. Los cables quedan a los lados de su cabeza
P, L = av(.10, .34, 1.85), av(.05, .10, -2.6); YB = -.70; ZB = -1.28
def e4(C):
    b = av(-.27, YB - .44, ZB + .02); c = av(.73, -1.10, -2.40)
    return [per(C, 'bo', b, ('l', .01, 1.235), ('l', .42, .93), 'k_beso', (0, 0), oL=O('botella', 1.0, 0), oR=NADA, legIK=MONTA, noContacto=1, zBias=.75, n=dict(tilt=3)),
            per(C, 'ca', c, ('l', -.38, 1.12), ('w', av(1.12, .42, -2.3)), 'k_duda', (-.7, -.1), oL=NADA, oR=NADA, buf=.5, lean=-6, n=dict(tilt=-7), libre=[[*av(1.12, .42, -2.3), .22]]),
            suelto(C, 'notas', un(C, 52, 1010, 3.0), -14, .85, plano=1, zBias=3)]
plano('E4', P, L, 54, e4, avion=dict(p=AV), selva=1, base=0, luna=[-.3, .25, -.9, 1.2], luzD=[-.35, .5, -.6], hemiI=1.1, entI=.8, bomba=dict(p=[-.27, YB, ZB], r=[.06, .98, 0], cuelga=1.3),
      cajas=[dict(p=[-.78, -1.10, -3.0], r=[0, .25, 0]), dict(p=[-.74, -.73, -3.05], r=[0, .05, 0], v=1), dict(p=[-.05, -1.10, -3.6], r=[0, -.15, 0])], niebla=6, far=5000)
# ---- E5 · frase 9: a oscuras se estampan contra las palmeras: el instante del golpe
P, L = (.05, 1.45, 3.9), (.05, 1.62, -6); CE5 = cam(P, L, 52); TA = pie(CE5, 262, 4.05); TB = pie(CE5, 1035, 5.9)
def e5(C):
    a, b, m = un(C, 92, 900, 3.8), un(C, 150, 1120, 3.8), un(C, 250, 1090, 3.8); f1 = un(C, 612, 1470, 4.12); f2 = un(C, 1000, 1330, 5.7)
    return [per(C, 's02', f1, ('w', a), ('w', b), 'k_esfuerzo', (-1, 0), id='s02sinA', rot=-19, lean=-4, n=dict(tilt=-6, yaw=-.42), oL=NADA, oR=NADA, noContacto=1, zBias=.12, libre=[[*a, .17], [*un(C, 190, 950, 3.8), .16], [*b, .20], [*m, .15]], legIK=dict(hip=[10, 0], L=[170, -250], R=[420, -150], rotL=-40, rotR=-64, kneeOut=.5)),
            per(C, 's07', f2, ('l', -.62, 1.62), ('l', .66, 1.36), 'k_mareado', (.3, 0), rot=-27, n=dict(tilt=-10), oL=NADA, oR=NADA, noContacto=1, legIK=dict(hip=[0, 0], L=[60, -210], R=[250, -120], rotL=-30, rotR=-36, kneeOut=.6)),
            suelto(C, 'golpe', un(C, 205, 700, 4.2), 10, 1.05, plano=1, zBias=3), suelto(C, 'golpe', un(C, 1005, 900, 5.95), 30, .80, plano=1, zBias=3),
            suelto(C, 'antifaz', un(C, 560, 455, 3.9), 24, .95, plano=1, zBias=3)] + [
            suelto(C, 'estrella', un(C, x, y, 3.9), r, q, plano=1, zBias=3) for x, y, r, q in [(300, 455, -16, .66), (420, 520, 12, .46), (60, 540, -30, .52), (665, 640, 26, .42), (775, 575, -10, .46), (890, 600, 14, .50), (965, 690, 30, .38)]]
plano('E5', P, L, 52, e5, antorchas=0, lampP=.15, hide=['interior', 'hamaca'], luna=[.35, .42, -.85, 1.5], luzD=[.42, .62, .40], hemiI=1.7, solI=2.1, entI=.9, focos=[[[-.2, 2.6, 2.4], '#6f9dff', 15, 8], [[1.6, 2.2, .2], '#6f9dff', 13, 7], [[-.4, .9, 3.0], '#6f9dff', 9, 7]],
      palB=[[TA[0], TA[2], 2, 1.0, .95, .03, .60, .42], [TB[0], TB[2], 0, 2.9, .95, -.02, .56, -.25]], cocos=[[*un(CE5, 500, 200, 4.3), .8], [*un(CE5, 800, 330, 4.8), .8], [*un(CE5, 90, 440, 4.4), .8], [*suelo(CE5, 830, 1660, .13), .9], [*suelo(CE5, 330, 1730, .13), .9]],
      matas=[[*un(CE5, x, y, z), q, a, b, c, 2] for x, y, z, q, a, b, c in [(760, 480, 4.6, .42, .6, .4, .8), (300, 210, 4.4, .40, 1.2, 2.0, .3), (930, 330, 5.4, .42, .2, 1.1, 2.1), (560, 170, 4.9, .40, 2.0, .2, .9)]])
# ---- E6 · frase 9: el general reparte faroles de un carro; la cola, cada uno con el suyo encendido
P, L = (.10, 2.30, 4.9), (.05, .78, -5.1); CE6 = cam(P, L, 50)
def e6(C):
    Q = [('s07', 838, 6.7, 0, 'k_contento'), ('s03', 992, 7.7, 0, 'k_sorpresa'), ('s12', 560, 9.3, .92, 'k_contento'), ('s09', 742, 9.4, .94, 'k_contento'), ('s01', 912, 9.5, .92, 'k_sorpresa')]; H = un(C, 440, 985, 5.0); out = []
    for q, x, z, y, f in Q:
        ft = pie(C, x, z, y); m = (.36, 2.12) if y else (.40, 1.12)
        out += [dict(who=q, id=q, foot=ft, look=[-.5, 0], zBias=.3, face=f, n=dict(ex=OJ), pose=dict(L=dict(d=N['libre'](q, -.36, .86, 'L'), hand='fist', front=1), R=dict(d=N['libre'](q, *m, 'R'), hand='fist', front=1)), oL=NADA, oR=NADA, **(dict(noContacto=1) if y else {})), farol(C, manoP(C, ft, *m), 1.15 if y else 1.2)]
    return [per(C, 'ge', pie(C, 236, 5.7), ('l', -.50, 1.0), ('w', H), 'k_orgullo', (.6, 0), oL=NADA, oR=NADA, n=dict(tilt=5), libre=[[*H, .26]]), farol(C, un(C, 440, 985, 4.9), 1.55),
            per(C, 's05', pie(C, 668, 5.35), w(C, 512, 1130, 5.1), ('l', .34, .90), 'k_contento', (-.6, .1), oL=NADA, oR=NADA, n=dict(tilt=-5))] + out
CA = pie(CE6, 226, 5.05)
plano('E6', P, L, 50, e6, antorchas=1, hide=['hamaca', 'palH'], luna=[-.45, .48, -.8, 1.4], luzD=[-.5, .6, .45], carro=dict(p=CA, ry=.10, s=.80, luz=.55), faroles3=[dict(p=suelo(CE6, 900, 1690), r=[0, .5, 0], s=1.15)], matas=[[*suelo(CE6, 90, 1800), .5, 0, .4, 0, 1]])
# ---- E7 · frases 13 y 14: dentro, a oscuras, con la puerta tapada y apretados hasta el fondo
P, L = (.05, 2.50, 3.9), (.05, 1.50, -3); CE7 = cam(P, L, 54)
def e7(C):
    F = [('s03', 560, 4.6, 0, 'k_triste'), ('s06', 92, 5.4, .55, 'k_preocupado'), ('s09', 338, 5.45, .58, 'k_aburrido'), ('s12', 556, 5.4, .55, 'k_miedo'), ('s02', 772, 5.45, .58, 'k_aburrido'), ('s07', 990, 5.4, .55, 'k_triste'),
         ('s01', 215, 6.1, 1.02, 'k_aburrido'), ('s08', 440, 6.15, 1.05, 'k_triste'), ('s05', 660, 6.1, 1.02, 'k_preocupado'), ('s11', 880, 6.15, 1.05, 'k_aburrido'), ('s10', 548, 6.6, 1.50, 'k_miedo')]
    H = un(C, 520, 1400, 3.55)
    return [per(C, 'ge', pie(C, 245, 3.75), ('l', -.46, .95), ('w', H), 'k_duda', (.6, .1), oL=NADA, oR=NADA, n=dict(tilt=-5)), farol(C, un(C, 520, 1400, 3.5), 1.25), brillo(C, un(C, 520, 1510, 3.45), .9, .5), per(C, 'ay', pie(C, 838, 3.7), ('l', -.28, .98), ('l', .36, .92), 'k_deadpan', (0, 0), oL=O('libreta', .9, -6), oR=NADA)] + [
        dict(who=q, id=q, foot=pie(C, x, z, y), look=[round((540 - x) / 900, 2), 0], zBias=1.6, face=f, n=dict(ex=OJ), oL=NADA, oR=NADA, noContacto=1) for q, x, z, y, f in F] + [velo(C, z, a) for z, a in ((6.35, .22), (5.8, .26), (5.0, .20), (4.3, .10))] + [brillo(C, un(C, *q), .95, .8) for q in ((143, 372, 3.4), (922, 408, 3.4))]
plano('E7', P, L, 54, e7, bunker=1, selva=0, base=0, hemiI=.95, solI=.0, entI=.30, lampB=1.0, focos=[[un(CE7, 520, 1480, 3.4), '#ffc27a', 5, 5]], niebla=6, dof=0)
# ---- M1: desde el avión, todo negro, y una sola lucecita
A1 = [13, 150, 232]; a1 = lambda x, y, z: [A1[0] + x, A1[1] + y, A1[2] + z]
P, L = a1(-.80, -2.35, 3.7), a1(-.28, -4.95, -3); CM1 = cam(P, L, 58)
def m1(C): return [per(C, 'bo', a1(.22, -5.06, .0), ('l', -.76, 1.34), ('l', .46, .98), 'k_sorpresa', (-.3, 0), nuca=1, legIK=MONTA, noContacto=1, zBias=.95, oL=O('botella', 1.0, 8, ag='cuello'), oR=NADA), brillo(C, [LU[0], 2, LU[2]], 22, .95)]
LU = [-1, 0, 4]; print('  luz en', pr(CM1, LU)[:2], file=sys.stderr)
plano('M1', P, L, 58, m1, avion=dict(p=A1), selva=1, base=0, antorchas=0, bomba=dict(p=[.22, -4.62, 0], r=[.04, pi + .98, 0], cuelga=1.3), faroles=[[LU[0], LU[2], 1.5, 17], [LU[0], LU[2], 1.2, 9]], luna=[-.18, .16, -.95, 1.5], luzD=[-.3, .5, -.7], hemiI=.13, solI=.10, entI=.34, marI=.24, niebla=6, far=5000, dof=0, cielo=dict(top='#03061a', mid='#071236', hor='#12295f'), focos=[[a1(.2, -2.2, .8), '#ffb468', 12, 7], [a1(-1.4, -3.6, 1.6), '#7fb0ff', 7, 6]])
# ---- M3: la bomba baja justo al centro de la diana de faroles
T = (0, 0, -5); HB = 66
P = (.22, HB + 4.0, T[2] + 1.9); L = (.10, HB + 4.0 - math.cos(rad(15)) * 10, T[2] + 1.9 - math.sin(rad(15)) * 10); CM3 = cam(P, L, 70, 0, (0, 0, -1))
def diana():
    import random; r = random.Random(8); F = []; a, b = pr(CM3, [0, HB + 1.5, T[2]]), pr(CM3, [0, HB - 1.5, T[2]])
    def pon(x, z, f, R):
        q = pr(CM3, [x, 1, z]); u = max(0, min(1, ((q[0] - a[0]) * (b[0] - a[0]) + (q[1] - a[1]) * (b[1] - a[1])) / ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2))); d = math.hypot(q[0] - a[0] - u * (b[0] - a[0]), q[1] - a[1] - u * (b[1] - a[1]))
        if d > (.50 * a[3] * (1 - u) + .34 * b[3] * u): F.append([round(x, 2), round(z, 2), f, R])   # nada de luces pintadas encima de la bomba
    for R, n in ((6.5, 26), (13, 50), (20, 78), (27.5, 104)):
        for i in range(n): k = i / n * 2 * pi; q = R + r.uniform(-.25, .25); pon(T[0] + q * math.cos(k), T[2] + q * math.sin(k), .62, 4.2)
    for k in range(8):
        a0 = k / 8 * 2 * pi + .2
        for i in range(12): q = 31 + i * 3.0; c = a0 + .16 * math.sin(i * .55 + k); pon(T[0] + q * math.cos(c), T[2] + q * math.sin(c), .5, 4.6)
    return F
plano('M3', P, L, 70, lambda C: [], up=(0, 0, -1), base=1, antorchas=0, lampP=0, hide=['interior', 'palH', 'hamaca'], faroles=diana(), bomba=dict(p=[0, HB, T[2]], r=[pi / 2, 0, .5], mundo=1), luna=[-.4, .7, -.6, 1], luzD=[-.55, .62, -.35], somR=90, hemiI=.30, solI=.42, entI=.6, niebla=4, far=3000, dof=0, focos=[[[.9, HB + 2.2, T[2] + 1.6], '#9cc4ff', 12, 6], [[-.5, HB - 2.3, T[2] + 1.0], '#ffb050', 16, 6]])
json.dump(ST, open(sys.argv[1], 'w'))
