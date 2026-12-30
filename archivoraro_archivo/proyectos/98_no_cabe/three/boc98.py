# boc98.py — BOCETOS del 98: python3 boc98.py > stb.json ; luego stills.js (o boc.sh). Una foto por momento del guion (3 del momento especial).
import json, math, random
pi = math.pi
def H_(i, s=0): return random.Random(i * 7919 + s * 104729).random()
HH = dict(al=1.28, sg=1.40, bu=1.34, bv=1.26, cn=1.30, nc=.98)
SHY = dict(al=(824, 834), sg=(754, 764), bu=(884, 894), bv=(789, 799), cn=(854, 864), nc=(1294, 1304))
X2 = 300
F = lambda x, y, **k: dict(d=[round(x, 1), round(y, 1)], hand="fist", **k)
def M(who, dx, dy, lado, **k):   # mano en un punto: dx metros a la derecha DE LA CÁMARA desde los pies, dy metros de altura
    s = 1700 / HH[who]; X = 595 + dx * s; Y = 2100 - dy * s; a, b = SHY[who]
    return F(305 - X, Y - a, **k) if lado == "L" else F(X - 888, Y - b, **k)
def W(p, l, fov, sx, z, y):   # punto del mundo en la columna sx de la pantalla (0-1080), a z metros de la cámara y a la altura y
    f = [l[i] - p[i] for i in range(3)]; n = math.sqrt(sum(a * a for a in f)); f = [a / n for a in f]; m = math.hypot(f[0], f[2]); r = [-f[2] / m, 0, f[0] / m]
    u = [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0]]; k = 960 / math.tan(math.radians(fov / 2)); t = (y - p[1] - f[1] * z) / u[1]
    return [round(p[i] + f[i] * z + r[i] * (sx - 540) * z / k + u[i] * t, 3) for i in range(3)]
def PH(who, foot, face, L, R, **k):
    d = dict(who=who, id=k.pop("id", who), foot=foot, face=face, pose=dict(L=L, R=R)); d.update(k); d.setdefault("zBias", .30); return d
humo = lambda p, n, r, sd, o=.8, s=1., k="polvo3": [dict(k=k, p=[round(p[i] + (H_(j, sd + i) - .5) * 2 * r[i], 3) for i in range(3)], s=round(s * (.6 + H_(j, sd + 5)), 2), o=o) for j in range(n)]
sueltas = lambda c, n, sd, v, k="terron8", s=(.7, 1.6): [dict(k=k, p=[round(c[i] + (H_(j, sd + i) - .5) * 2 * v[i], 3) for i in range(3)], r=[H_(j, 5) * 6, H_(j, 6) * 6, H_(j, 7) * 6], s=round(s[0] + (s[1] - s[0]) * H_(j, sd + 4), 2)) for j in range(n)]
tabla = lambda p, r, s=1: dict(k="tabla3", p=p, r=list(r), s=s)
S = []
def E(name, p, l, fov, mood, chars, **k): S.append(dict(name=name, p=p, l=l, fov=fov, t=k.pop("t", 2.0), mood=mood, chars=chars, hide=k.pop("hide", []), **k))
D0 = -1.35                                     # fondo de la zanja estrecha
NOCHE = dict(tanque=[0, 0, -9.0])             # donde se queda parado el tanque
SF = lambda *a: [f"sf{i}" for i in a]; PF = lambda *a: [f"pf{i}" for i in a]; TODO = ["pf", "sf"]
ATR = ["atr_"]
def cuelga(s, th, zl=-3.95): return dict(pos=dict(tanque=[0, round(s * math.sin(th), 3), round(zl - s * math.cos(th), 3)]), rot=dict(tanque=[th, 0, 0]))   # el tanque apoyado en el borde: s = metros de cadena que ya asoman al vacío (desde su centro)
# 1 · gancho
c = ([-.25, .30, 5.3], [.02, .16, -4], 43); E("01_gancho", *c, "ocaso98", [PH("al", W(*c, 285, 3.95, D0 + .10), "k_chulo", M("al", .12, .60, "L", front=1), M("al", .44, .90, "R", front=1), lean=8, oR=dict(k="pala98", s=1.15, r=56), look=[.5, .1])], zanja=0, corte=1, visor=0, escala=1, hide=ATR + SF(3), pos=dict(tanque=[.35, 0, -9.0], pf3=[.42, -1.22, .10], escala=[1.12, -1.35, -.28]), rot=dict(pf3=[.80, .08, -.20]), obj3=[tabla([.55, .30, .35], (.5, .3, -.75)), tabla([-.35, -1.24, .95], (1.5, 0, .9)), dict(k="saco3d", p=[.30, .10, -.15], r=[.4, .5, .5], s=1), dict(k="saco3d", p=[.75, -1.15, 1.0], r=[.1, .5, 0], s=1)] + sueltas([.35, .0, .2], 7, 7, [.45, .4, .2], "terron8", (.6, 1.2)))
# 2 · el sargento lo agarra del cuello
c = ([1.35, .35, 5.2], [.05, .02, -4], 38); E("02_sargento", *c, "ocaso98", [PH("sg", W(*c, 805, 4.9, D0), "k_rabia", M("sg", -.70, .98, "L", front=1), F(150, -330), talk=.9, lean=-9, look=[-.7, .1]), PH("al", W(*c, 285, 5.0, D0), "k_chulo", F(30, 160), M("al", .20, .60, "R", front=1), lean=-8, look=[.4, .2], zBias=.1, oL=dict(k="pala98", s=1.0, r=-14))], zanja=0, corte=1, visor=0, hide=ATR + SF(1, 2, 3, 4, 5) + PF(3, 4), pos=NOCHE, obj3=[tabla([.3, -1.30, .65], (1.52, 0, 1.2)), tabla([.75, -1.29, .3], (1.52, 0, .7))])
# 3 · «así no cabe»
c = ([-.2, .05, 3.9], [.25, -.08, -4], 42); E("03_nocabe", *c, "ocaso98", [PH("al", W(*c, 430, 3.6, D0), "k_contento", M("al", -.52, 1.04, "L", front=1), M("al", .46, .74, "R", front=1), talk=.7, oR=dict(k="pala98", s=1.1, r=6), look=[.2, 0])], zanja=0, corte=1, visor=0, hide=ATR + SF(1, 2, 3, 4) + PF(3, 4), pos=NOCHE, obj3=[tabla([-.8, -1.30, .35], (1.52, 0, 1.2))])
# 4 · todo le rebota y cruza la trinchera como quien pisa una raya
c = ([19.2, 2.75, -13.4], [0, .02, -16.75], 38); E("04_rebota", *c, "ocasoB98", [PH("bu", W(*c, 215, 6.2, .02), "k_sorpresa", F(150, -200), F(150, -260), nuca=1), PH("bv", W(*c, 885, 6.1, .02), "k_sorpresa", F(150, -200), F(150, -230), nuca=1)], zanja=0, puesto=1, visor=0, pos=dict(tanque=[0, .02, -16.6]), rueda=.9, obj3=[dict(k="chispa8", p=[1.15, 2.85, -15.6], s=.95, o=1), dict(k="chispa8", p=[1.65, 1.75, -14.7], s=.7, o=1), dict(k="chispa8", p=[1.65, 1.25, -17.9], s=.8, o=1)] + [dict(k="obus", p=p, r=r, s=1.5) for p, r in (([1.6, 3.55, -14.9], [.9, 0, 0]), ([2.2, 2.5, -13.9], [.3, 0, 0]), ([2.0, 1.9, -18.9], [-.8, 0, 0]))] + humo([1.4, .30, -19.6], 12, [.4, .2, .7], 5, .55, 1.1))
# 5 · solo lo ha parado la noche
c = ([.3, 1.0, 5.6], [.0, .10, -4.6], 45); E("05_noche", *c, "luna98", [PH("al", [-.35, D0 + .1, 1.6], "k_chulo", F(40, 200), M("al", .40, .80, "R", front=1), oR=dict(k="pala98", s=.95, r=6), look=[.3, .4])], zanja=0, corte=1, visor=0, hide=ATR + SF(3) + PF(3), pos=dict(tanque=[.35, 0, -9.0], farol2=[.72, -1.12, .75]), vela=[.72, -1.0, 1.0], velaI=.8)
# 6 · cava toda la noche: la de atrás, reforzada con las tablas
c = ([-4.1, 1.85, -.25], [.3, -1.55, -1.25], 52); E("06_cava", *c, "luna98", [PH("al", W(*c, 610, 4.3, -1.85), "k_esfuerzo", M("al", -.42, .98, "L", front=1), M("al", -.05, .55, "R", front=1), lean=-9, oL=dict(k="pala98", s=1.1, r=-50, t=1), look=[-.5, .2])], zanja=.55, ref=3, visor=0, hide=TODO, pos=dict(NOCHE, farol2=[-.9, -1.55, .15]), vela=[-.9, -1.45, -.05], velaI=1.0, obj3=sueltas([-.6, -.9, -2.0], 12, 31, [.5, .6, .3], "terron8", (.8, 2.0)))
# 7 · la burla
c = ([-.1, .10, 4.4], [.1, -.10, -4], 44); E("07_burla", *c, ["luna98", "alba98", .3], [PH("bu", W(*c, 845, 4.4, -1.5), "k_carcajada", F(60, 60), M("bu", .60, .95, "R"), lean=5, look=[-.5, .1]), PH("bv", W(*c, 545, 3.9, -1.5), "k_carcajada", F(80, 40), M("bv", .32, .60, "R", front=1), lean=-6, look=[-.5, 0]), PH("al", W(*c, 210, 4.6, -1.5), "k_chulo", F(40, 120), M("al", .30, .66, "R", front=1), oL=dict(k="pala98", s=1.05, r=-8), look=[.3, 0])], zanja=.55, corte=1, visor=0, hide=ATR + TODO, pos=NOCHE)
# 8 · ancha como una calle
c = ([7.2, 5.3, -4.3], [-.3, -1.15, -1.75], 56); E("08_calle", *c, "alba98", [PH("al", [.9, -2.2, -1.7], "k_orgullo", F(40, 200), M("al", .40, .80, "R", front=1), oR=dict(k="pala98", s=.95, r=4))], zanja=1, visor=0, hide=TODO, pos=dict(NOCHE))
# 9 · el del tanque se parte de risa
c = ([.70, 1.50, -5.6], [.03, 1.80, -9.3], 35); E("09_conductor", *c, "alba98", [PH("cn", [.02, .74, -9.80], "k_carcajada", F(40, 190), F(40, 190), look=[.1, .1], zBias=.02)], zanja=1, visor=1.66, hide=TODO, pos=NOCHE)
# 10 · ni frena
c = ([2.1, .50, -2.7], [.25, 1.25, -8.5], 52); E("10_nifrena", *c, "alba98", [], zanja=1, visor=0, rueda=3.3, hide=TODO, pos=dict(tanque=[0, .02, -8.6]), obj3=humo([-1.3, .25, -10.6], 9, [.3, .25, .9], 3, .7, 1.3) + humo([1.4, .25, -10.8], 9, [.3, .25, .9], 23, .7, 1.3) + sueltas([1.7, .12, -6.6], 5, 9, [.35, .1, .5], "terron8", (.4, .9)))
# 11-12 · «Verás»
c = ([X2 - 1.45, 1.15, 4.3], [X2 - 1.45, .62, -1], 40); E("11_charco", *c, "lluvia98", [PH("nc", [X2 - 1.50, .20, .55], "k_contento", F(170, -160), F(170, -200), lean=9, look=[.4, 0], air=.20)], zanja=0)
c = ([X2 + 1.35, 1.15, 4.3], [X2 + 1.35, .62, -1], 40); E("12_doble", *c, "lluvia98", [PH("nc", [X2 + 1.34, -.16, .50], "k_sorpresa", F(205, -390), F(205, -420), lean=-9, look=[0, .2], zBias=.02, noCast=1, noShadow=1)], zanja=0, pos=dict(salpica=[X2 + 1.35, .02, .55]))
# 13 · tiembla; todos corren y él quita una palada más
c = ([-.6, -.45, 4.0], [.5, -.42, -4], 50); E("13_tiembla", *c, "alba98", [PH("al", W(*c, 330, 4.1, -2.2), "k_chulo", M("al", -.42, .95, "L", front=1), M("al", -.05, .55, "R", front=1), lean=-6, oL=dict(k="pala98", s=1.1, r=-40, t=1), look=[-.3, 0]), PH("bu", W(*c, 560, 6.6, -2.2), "k_miedo", F(230, 40), F(230, -200), lean=20, look=[.5, 0], legIK=dict(hip=[0, 0], L=[-190, -90], R=[190, -10], rotL=30, rotR=-10, kneeOut=.3)), PH("bv", W(*c, 985, 6.1, -2.2), "k_miedo", F(190, -200), F(190, 40), lean=20, look=[.5, 0], legIK=dict(hip=[0, 0], L=[190, -20], R=[-190, -90], rotL=-10, rotR=30, kneeOut=.3)), PH("sg", W(*c, 775, 6.4, -2.2), "k_sorpresa", F(190, -200), F(190, 40), lean=20, look=[.5, -.1], legIK=dict(hip=[0, 0], L=[-190, -100], R=[190, -10], rotL=30, rotR=-10, kneeOut=.3))], zanja=1, corte=1, visor=0, hide=ATR + TODO, pos=dict(tanque=[0, .02, -7.4]), rueda=4.3, obj3=sueltas([.3, -.5, -3.7], 8, 41, [1.5, .3, .1], "terron8", (.5, 1.1)) + humo([0, .2, -6.0], 9, [2.0, .2, .5], 13, .6, 1.2))
# 14 · asoma media panza
c = ([9.0, 7.0, -3.0], [0, -.75, -3.25], 60); E("14_asoma", *c, "alba98", [], zanja=1, visor=0, hide=TODO, rueda=7.2, **cuelga(.75, .0), obj3=sueltas([.6, -.6, -3.7], 9, 51, [1.1, .6, .15], "terron8", (.5, 1.1)))
# 15-17 · MOMENTO ESPECIAL desde el fondo del foso
E("15_ME_asoma", [.35, -1.95, .05], [.05, .25, -3.2], 70, "alba98", [], zanja=1, visor=0, hide=TODO + ["atr_ref", "atr_farol"], rueda=5.9, **cuelga(1.45, .0), obj3=sueltas([0, -.5, -3.4], 8, 61, [1.6, .5, .2]))
E("16_ME_equilibrio", [.35, -1.95, .05], [.05, .45, -2.6], 70, "alba98", [], zanja=1, visor=0, hide=TODO + ["atr_ref", "atr_farol"], rueda=7.6, **cuelga(-.02, .08), obj3=sueltas([0, -.6, -3.2], 6, 71, [1.5, .5, .2]))
E("17_ME_cae", [.35, -1.95, .05], [.05, -.30, -2.6], 74, "alba98", [], zanja=1, visor=0, hide=TODO + ["atr_ref", "atr_farol"], rueda=8.0, **cuelga(-.35, .50), obj3=sueltas([0, -.5, -2.2], 16, 81, [1.5, .9, .5], "terron8", (.8, 2)))
FIN = dict(tanque=[0, -.6, -3.97]); FR = dict(tanque=[.84, 0, 0])
# 18 · ¡CRAAAC! el culo en alto
FIN = dict(tanque=[0, -.67, -3.55]); FR = dict(tanque=[.95, 0, 0])
c = ([8.4, 6.3, -1.7], [0, -.80, -2.2], 56); E("18_clavado", *c, "alba98", [], zanja=1, visor=0, hide=TODO, canon=.35, pos=dict(FIN, salpM=[0, -2.16, -.28]), rot=FR, obj3=humo([.2, -1.6, -2.6], 6, [1.2, .3, .8], 91, .5, 1.1) + sueltas([.3, -.6, -.4], 16, 93, [1.5, 1.0, .5], "barro3", (.7, 1.9)))
# 19 · llama a la trampilla
c = ([-2.1, 1.95, 4.4], [.05, .95, -2.0], 45); E("19_remate", *c, "alba98", [PH("sg", [.74, .84, -1.20], "k_chulo", M("sg", -.62, 1.02, "L", front=1), F(60, 160), look=[-.5, .1]), PH("al", [-1.40, .02, .98], "k_orgullo", F(40, 200), M("al", .40, .8, "R", front=1), oR=dict(k="pala98", s=.95, r=5))], zanja=1, visor=0, hide=TODO + ["atr_sacos"], pos=dict(FIN, cascotes=[0, -2.2, -.9], puente=[.60, .46, -.32]), rot=dict(FR, puente=[.36, 0, 0]))
for s in S:
    if 'luna98' == s['mood']:
        for c in s['chars']: c['tint'] = 'rgba(24,52,150,.34)'
print(json.dumps(S))
