# boc111_b.py — BOCETOS DEL 111, 2.ª TANDA: E3 E4 E5 E6 E7 M1 M3. Lo lanza r_b.sh. Usa las ayudas de boc111.py (per, vec, un, bot, giroB, av…) y los decorados de extra111_b.js.
import runpy, sys, json, math, os
_a = sys.argv; sys.argv = [_a[0], '/dev/null', 'NINGUNO']; N = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'boc111.py')); sys.argv = _a
per, vec, un, bot, giroB, av, giro, pr, O, MONTA, lunaEn, AIRE, MD = (N[k] for k in 'per vec un bot giroB av giro pr O MONTA lunaEn AIRE MD'.split()); pi, rad = math.pi, math.radians
ST = []; AV = N['AV']
def plano(nombre, p, l, fov, f, **k):
    if len(sys.argv) > 2 and nombre not in sys.argv[2].split(','): return
    print(nombre, file=sys.stderr); C = list(p) + list(l) + [fov, k.get('roll', 0), k.get('up', (0, 1, 0))]; ST.append(dict(dict(name=nombre, t=1.3, hora=22, p=list(p), l=list(l), fov=fov, chars=f(C)), **k))
NADA = dict(k='nada')
# ---- E3 · frase 6: el general recoge la botella muerto de risa; sus soldados, con ojeras, asoman por la puerta
P, L = (-.10, 1.40, .55), (-.02, 1.30, -6)
def e3(C):
    g = [.52, 0, -2.75]
    A = [('s03', -.98, -5.62, 0, 'k_aburrido'), ('s08', -.28, -5.70, 0, 'k_hundido'), ('s01', -.66, -6.35, .36, 'k_triste'), ('s07', .12, -6.40, .34, 'k_aburrido'), ('s05', .92, -5.9, .10, 'k_hundido'), ('s02', -1.02, -6.9, .62, 'k_mareado'), ('s12', -.22, -7.0, .66, 'k_triste')]
    return [per(C, 'ge', g, ('l', -.60, 1.44), ('l', .40, .92), 'k_carcajada', (-.5, .1), lean=7, oL=O('botella', .95, 14), oR=NADA, n=dict(tilt=9), legIK=dict(hip=[0, 14], L=[-20, 0], R=[24, 0], kneeOut=.35))] + [
        vec(w, x, z, (.35, -.1), y=y, face=c, n=dict(tilt=[-7, 6, -5, 8, -6, 5, -8][i])) for i, (w, x, z, y, c) in enumerate(A)]
plano('E3', P, L, 50, e3, puerta=1.75, luna=[-.5, .5, -.8, 1.3], luzD=[-.55, .60, .50], botellas=[[-.95, .13, -2.5, .25, .4, .30, 1], [-.42, .06, -1.55, 1.57, .5, .9, 1], [1.35, .12, -3.6, -.2, 0, -.35, 1]])
# ---- E4 · frase 8: dentro del avión. El capitán pregunta; él, a caballo en la bomba, sopla otra
P, L = av(.10, .34, 2.95), av(.05, .10, -1.5); YB = -.66
def e4(C):
    b = av(-.30, YB - .44, -.30); c = av(.60, -1.10, -2.42)
    return [per(C, 'bo', b, ('l', -.10, 1.10), ('l', .36, .98), 'k_beso', (.15, 0), oL=O('botella', 1.0, 0), oR=NADA, legIK=MONTA, noContacto=1, n=dict(tilt=4)),
            per(C, 'ca', c, ('l', -.38, 1.10), ('w', av(1.12, .42, -2.3)), 'k_duda', (-.6, -.2), oL=NADA, oR=NADA, buf=.5, lean=-6, n=dict(tilt=-7), libre=[[*av(1.12, .42, -2.3), .22]])]
plano('E4', P, L, 54, e4, avion=dict(p=AV), selva=1, base=0, luna=[-.3, .25, -.9, 1.2], luzD=[-.35, .5, -.6], hemiI=1.1, entI=.8, bomba=dict(p=[-.30, YB, -.10], r=[.10, .10, 0], cuelga=1.3),
      cajas=[dict(p=[-.78, -1.10, -3.0], r=[0, .25, 0]), dict(p=[-.74, -.73, -3.05], r=[0, .05, 0], v=1), dict(p=[-.10, -1.10, -3.9], r=[0, -.15, 0])], niebla=6, far=5000)
# ---- E5 · frase 9: a oscuras se estampan contra las palmeras
P, L = (.05, 1.45, 3.9), (.05, 1.62, -6)
def e5(C):
    return [per(C, 's02', [.02, 0, -.15], ('l', -.50, 1.62), ('l', .62, 1.30), 'k_dolor', (-1, 0), lean=9, n=dict(tilt=12), oL=NADA, oR=NADA, legIK=dict(hip=[20, 10], L=[-40, -150], R=[70, 0], kneeOut=.4)),
            per(C, 's07', [1.10, 0, -1.55], ('w', [.98, 1.15, -1.1]), ('w', [1.12, .86, -1.1]), 'k_mareado', (.3, 0), n=dict(tilt=14), oL=NADA, oR=NADA, libre=[[.98, 1.15, -1.1, .2], [1.12, .86, -1.1, .2]], legIK=dict(hip=[0, 30], L=[-60, 0], R=[60, 0], kneeOut=.6)),
            per(C, 's10', [-1.45, 0, -2.6], ('l', -.50, 1.35), ('l', .62, 1.45), 'k_panico', (.5, 0), lean=8, oL=NADA, oR=NADA, legIK=dict(hip=[20, 0], L=[-60, -130], R=[70, 0], kneeOut=.3)),
            per(C, 's01', [.15, 0, -4.2], ('l', -.50, 1.30), ('l', .55, 1.40), 'k_susto', (-.5, 0), lean=-6, oL=NADA, oR=NADA)]
plano('E5', P, L, 52, e5, antorchas=0, lampP=0, hide=['interior', 'hamaca'], luna=[.35, .42, -.85, 1.5], luzD=[.55, .55, -.35], palB=[[-.78, -.25, 2, 1.0, 1.0, 0], [1.28, -1.25, 0, 2.4, .95, 0], [-2.1, -3.0, 1, .5, 1.0, 0], [-.6, -4.6, 2, 3.5, 1.1, 0]], cocos=[[-.15, 2.72, .1], [.30, 3.25, .0], [-.75, .15, .75], [.75, .15, .5]])
# ---- E6 · frase 9: el general reparte faroles de un carro; cola con los suyos encendidos
P, L = (.10, 1.25, 4.75), (.05, 1.30, -4)
FA = lambda s=.95, **k: O('farolL', s, 0, **k)
def e6(C):
    Q = [(1.42, -1.05), (1.62, -2.05), (1.38, -3.05), (.82, -3.85), (.10, -4.35), (-.70, -4.55), (-1.5, -4.3), (-2.2, -3.7)]; W = 's03 s07 s01 s12 s09 s08 s11 s02'.split(); out = []
    for i, ((x, z), w) in enumerate(zip(Q, W)): out.append(vec(w, x, z, (-.5, 0), face=['k_contento', 'k_sorpresa', 'k_contento', 'k_orgullo'][i % 4], _m=([-.40, .84], [.44, 1.28]), oL=NADA, oR=FA()))
    return [per(C, 'ge', [-.52, 0, .35], ('l', -.52, 1.02), ('l', .58, 1.30), 'k_orgullo', (.6, 0), oL=NADA, oR=FA(1.05), n=dict(tilt=5)),
            per(C, 's05', [.92, 0, .05], ('l', -.52, 1.12), ('l', .36, .90), 'k_contento', (-.6, .1), oL=NADA, oR=NADA, n=dict(tilt=-5))] + out
plano('E6', P, L, 50, e6, antorchas=1, hide=['hamaca', 'palH'], luna=[-.45, .48, -.8, 1.4], luzD=[-.5, .6, .45], carro=dict(p=[-1.55, 0, -.75], ry=.30))
# ---- E7 · frases 13 y 14: dentro, a oscuras, con la puerta tapada
P, L = (.05, 1.95, 3.35), (.05, 1.86, -3)
def e7(C):
    F = [('s06', -1.62, -.55, .0, 'k_hundido'), ('s03', .05, -.75, .0, 'k_triste'), ('s09', 1.66, -.55, .0, 'k_rabia'), ('s02', -1.02, -1.1, .10, 'k_preocupado'), ('s08', .72, -1.15, .10, 'k_aburrido'), ('s01', -1.85, -1.5, .18, 'k_aburrido'), ('s12', -.42, -1.55, .15, 'k_miedo'), ('s07', 1.42, -1.55, .15, 'k_hundido'), ('s05', 2.05, -1.9, .2, 'k_triste')]
    fl = {'s09': 1, 's02': 1, 's07': 1, 's01': 1}
    return [per(C, 'ge', [-.58, 0, .15], ('l', -.50, 1.32), ('l', .50, .95), 'k_duda', (.6, .1), oL=FA(1.0), oR=NADA, n=dict(tilt=-5)), per(C, 'ay', [.66, 0, .25], ('l', -.30, .98), ('l', .36, .92), 'k_deadpan', (0, 0), oL=O('libreta', .9, -6), oR=NADA)] + [
        vec(w, x, z, (.1 - .3 * x, .1), y=y, face=c, **(dict(_m=([-.34, .84], [.40, 1.5]), oR=FA(.9), oL=NADA) if w in fl else {})) for w, x, z, y, c in F]
plano('E7', P, L, 54, e7, bunker=1, selva=0, base=0, hemiI=.55, solI=.0, entI=.35, focos=[[[-1.0, 1.5, .9], '#ffb04e', 7, 6], [[.9, 2.0, -1.2], '#ffb04e', 8, 6], [[0, 3.2, -1.6], '#ffb765', 7, 5]], niebla=6, dof=0)
# ---- M1: desde el avión, todo negro, y una sola lucecita
A1 = [0, 150, 175]; a1 = lambda x, y, z: [A1[0] + x, A1[1] + y, A1[2] + z]
P, L = a1(-.95, -2.55, 3.9), a1(-.35, -4.75, -3)
def m1(C): return [per(C, 'bo', a1(.30, -5.06, .0), ('l', -.52, 1.28), ('l', .46, 1.0), 'k_sorpresa', (-.3, 0), nuca=1, legIK=MONTA, noContacto=1, oL=O('botella', .9, 8, ag='cuello'), oR=NADA)]
C1 = list(P) + list(L) + [58, 0, (0, 1, 0)]
plano('M1', P, L, 58, m1, avion=dict(p=A1), selva=1, base=0, antorchas=0, bomba=dict(p=[.30, -4.62, 0], r=[.04, pi + .12, 0], cuelga=1.3), faroles=[[-32, 18, 1.0, 13]], luna=[-.18, .16, -.95, 1.5], luzD=[-.3, .5, -.7], hemiI=.34, solI=.30, entI=.5, marI=.7, niebla=6, far=5000, dof=0, focos=[[a1(.2, -2.2, .8), '#ffb468', 14, 7]])
# ---- M3: la bomba baja justo al centro de la diana de faroles
T = (0, 0, -5); HB = 66
def diana():
    import random; r = random.Random(8); F = []
    for R, n in ((6.5, 22), (13, 40), (20.5, 58), (29, 76)):
        for i in range(n): a = i / n * 2 * pi + r.uniform(-.03, .03); q = R + r.uniform(-.45, .45); F.append([round(T[0] + q * math.cos(a), 2), round(T[2] + q * math.sin(a), 2), .50, 4.6])
    for k in range(9):
        a0 = k / 9 * 2 * pi + .2
        for i in range(11): q = 33 + i * 3.1; a = a0 + .18 * math.sin(i * .55 + k); F.append([round(T[0] + q * math.cos(a), 2), round(T[2] + q * math.sin(a), 2), .48, 4.6])
    return F
P = (.95, HB + 2.9, T[2] + 2.1); L = (.0, HB + 2.9 - math.cos(rad(17)) * 10, T[2] + 2.1 - math.sin(rad(17)) * 10)
plano('M3', P, L, 70, lambda C: [], up=(0, 0, -1), base=1, antorchas=0, lampP=0, hide=['interior'], faroles=diana(), bomba=dict(p=[0, HB, T[2]], r=[pi / 2, 0, .5], mundo=1), luna=[-.4, .7, -.6, 1], luzD=[-.55, .62, -.35], somR=90, hemiI=.30, solI=.42, entI=.6, niebla=4, far=3000, dof=0, focos=[[[.6, HB + 1.0, T[2] + 1.6], '#9cc4ff', 10, 6], [[-.6, HB - 2.2, T[2] + .8], '#ffb050', 16, 6]])
json.dump(ST, open(sys.argv[1], 'w'))
