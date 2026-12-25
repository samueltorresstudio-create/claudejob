# boc98.py — BOCETOS del 98: python3 boc98.py > stb.json ; luego stills.js (o boc.sh). Una foto por momento del guion (3 del momento especial).
import json, math, random
pi = math.pi
def H_(i, s=0): return random.Random(i * 7919 + s * 104729).random()
HH = dict(al=1.28, sg=1.40, bu=1.34, bv=1.10, cn=1.24, nc=.98)
SHY = dict(al=(1054, 1064), sg=(814, 824), bu=(1074, 1084), bv=(1294, 1304), cn=(1074, 1084), nc=(1294, 1304))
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
NOCHE = dict(tanque=[0, 0, -10.8])             # donde se queda parado el tanque
SF = lambda *a: [f"sf{i}" for i in a]; PF = lambda *a: [f"pf{i}" for i in a]; TODO = ["pf", "sf"]
ATR = ["atr_"]
def cuelga(s, th, zl=-3.95): return dict(pos=dict(tanque=[0, round(s * math.sin(th), 3), round(zl - s * math.cos(th), 3)]), rot=dict(tanque=[th, 0, 0]))   # el tanque apoyado en el borde: s = metros de cadena que ya asoman al vacío (desde su centro)
# 1 · gancho
c = ([-.75, .35, 6.3], [.12, .22, -4], 32); E("01_gancho", *c, "ocaso98", [PH("al", W(*c, 290, 5.9, D0), "k_chulo", M("al", .12, .60, "L", front=1), M("al", .44, .90, "R", front=1), lean=8, oR=dict(k="pala98", s=1.15, r=56), look=[.5, .1])], zanja=0, corte=1, visor=0, hide=ATR + SF(1, 2, 3, 4, 5) + PF(3), pos=dict(NOCHE, pf4=[.52, -1.30, .05]), rot=dict(pf4=[.72, .1, -.16]), obj3=[tabla([1.05, .35, .3], (.5, .3, -.75)), tabla([-.35, -1.28, .75], (1.5, 0, .9)), tabla([.75, -1.28, 1.35], (1.5, 0, 1.9))] + sueltas([.55, -.3, .4], 5, 7, [.35, .3, .2], "terron8", (.4, .8)) + humo([.7, -1.0, -.1], 6, [.4, .2, .2], 3, .5, .7))
# 2 · el sargento lo agarra del cuello
c = ([1.35, .35, 5.2], [.05, .02, -4], 38); E("02_sargento", *c, "ocaso98", [PH("sg", W(*c, 805, 4.9, D0), "k_rabia", M("sg", -.70, .98, "L", front=1), F(150, -330), talk=.9, lean=-9, look=[-.7, .1]), PH("al", W(*c, 285, 5.0, D0), "k_chulo", F(30, 160), M("al", .20, .60, "R", front=1), lean=-8, look=[.4, .2], zBias=.1, oL=dict(k="pala98", s=1.0, r=-14))], zanja=0, corte=1, visor=0, hide=ATR + SF(1, 2, 3, 4, 5) + PF(3, 4), pos=NOCHE, obj3=[tabla([.3, -1.30, .65], (1.52, 0, 1.2)), tabla([.75, -1.29, .3], (1.52, 0, .7))])
# 3 · «así no cabe»
c = ([-.2, .05, 3.9], [.25, -.08, -4], 42); E("03_nocabe", *c, "ocaso98", [PH("al", W(*c, 430, 3.6, D0), "k_contento", M("al", -.52, 1.04, "L", front=1), M("al", .46, .74, "R", front=1), talk=.7, oR=dict(k="pala98", s=1.1, r=6), look=[.2, 0])], zanja=0, corte=1, visor=0, hide=ATR + SF(1, 2, 3, 4) + PF(3, 4), pos=NOCHE, obj3=[tabla([-.8, -1.30, .35], (1.52, 0, 1.2))])
# 4 · todo le rebota y cruza la trinchera como quien pisa una raya
c = ([21, 1.5, -15.6], [0, .35, -16.7], 32); E("04_rebota", *c, "ocasoB98", [PH("bu", W(*c, 150, 9.4, 0), "k_sorpresa", F(150, -200), F(150, -260), nuca=1), PH("bv", W(*c, 930, 9.0, 0), "k_sorpresa", F(150, -200), F(150, -230), nuca=1)], zanja=0, visor=0, pos=dict(tanque=[0, .02, -16.6]), rueda=.9, obj3=[dict(k="chispa3", p=[1.0, 2.75, -15.6], s=1.3, o=1), dict(k="chispa3", p=[1.6, 1.85, -14.7], s=1.0, o=1), dict(k="chispa3", p=[1.4, 1.95, -17.9], s=.9, o=1)] + [dict(k="obus", p=p, r=r, s=1.5) for p, r in (([1.3, 3.35, -14.9], [.9, 0, 0]), ([1.3, 3.75, -15.8], [1.5, 0, 0]), ([1.7, 2.35, -13.9], [.3, 0, 0]), ([1.5, 2.7, -18.3], [-.8, 0, 0]))] + humo([1.4, .30, -19.6], 12, [.4, .2, .7], 5, .55, 1.1))
# 5 · solo lo ha parado la noche
c = ([1.9, 2.7, 5.4], [-.25, -.55, -4.6], 50); E("05_noche", *c, "luna98", [PH("al", [.25, D0, -.05], "k_chulo", F(40, 200), M("al", .40, .80, "R", front=1), oR=dict(k="pala98", s=.95, r=6), look=[-.3, -.2])], zanja=0, corte=1, visor=0, hide=ATR + SF(1, 2, 3, 4, 5) + PF(3, 4), pos=dict(NOCHE, farol2=[1.05, -1.20, .15]), vela=[1.15, -.9, .75], velaI=1.0)
# 6 · cava toda la noche: la de atrás, reforzada con las tablas
c = ([-.75, -.75, -3.0], [.25, -.98, .5], 64); E("06_cava", *c, "luna98", [PH("al", W(*c, 470, 2.5, -2.05), "k_esfuerzo", M("al", .05, .55, "L", front=1), M("al", .42, .98, "R", front=1), lean=8, oR=dict(k="pala98", s=1.1, r=40, t=1), look=[.4, .2])], zanja=.93, visor=0, hide=TODO, pos=dict(NOCHE, carret=[-1.62, -2.05, -.40], farol2=[1.25, -2.05, -.45]), rot=dict(carret=[0, 2.5, 0]), vela=[1.0, -1.5, -.6], velaI=1.6, obj3=sueltas([-.95, -1.95, -1.3], 7, 31, [.45, .05, .3], "terron8", (.8, 1.7)))
# 7 · la burla
c = ([-.1, .10, 4.4], [.1, -.10, -4], 44); E("07_burla", *c, ["luna98", "alba98", .3], [PH("bu", W(*c, 845, 4.4, -1.5), "k_carcajada", F(60, 60), M("bu", .60, .95, "R"), lean=5, look=[-.5, .1]), PH("bv", W(*c, 545, 3.9, -1.5), "k_carcajada", F(80, 40), M("bv", .32, .60, "R", front=1), lean=-6, look=[-.5, 0]), PH("al", W(*c, 210, 4.6, -1.5), "k_chulo", F(40, 120), M("al", .30, .66, "R", front=1), oL=dict(k="pala98", s=1.05, r=-8), look=[.3, 0])], zanja=.55, corte=1, visor=0, hide=ATR + TODO, pos=NOCHE)
# 8 · ancha como una calle
c = ([3.1, 5.2, 5.4], [-.15, -1.0, -5.0], 50); E("08_calle", *c, "alba98", [PH("al", [.35, -2.2, -2.5], "k_orgullo", F(40, 200), M("al", .40, .80, "R", front=1), oR=dict(k="pala98", s=.95, r=4))], zanja=1, visor=0, hide=TODO, pos=dict(NOCHE, monton1=[-2.9, 0, 2.0], monton2=[5.3, 0, -2.0]))
# 9 · el del tanque se parte de risa
c = ([.70, 1.50, -5.6], [.03, 1.80, -9.3], 35); E("09_conductor", *c, "alba98", [PH("cn", [.02, .74, -9.80], "k_carcajada", F(40, 190), F(40, 190), look=[.1, .1], zBias=.02)], zanja=1, visor=1.66, hide=TODO, pos=NOCHE)
# 10 · ni frena
c = ([2.1, .50, -2.7], [.25, 1.25, -8.5], 52); E("10_nifrena", *c, "alba98", [], zanja=1, visor=0, rueda=3.3, hide=TODO, pos=dict(tanque=[0, .02, -8.6]), obj3=humo([-1.3, .25, -10.6], 9, [.3, .25, .9], 3, .7, 1.3) + humo([1.4, .25, -10.8], 9, [.3, .25, .9], 23, .7, 1.3) + sueltas([1.7, .12, -6.6], 5, 9, [.35, .1, .5], "terron8", (.4, .9)))
# 11-12 · «Verás»
c = ([X2 - 1.45, 1.15, 4.3], [X2 - 1.45, .62, -1], 40); E("11_charco", *c, "lluvia98", [PH("nc", [X2 - 1.50, .20, .55], "k_contento", F(170, -160), F(170, -200), lean=9, look=[.4, 0], air=.20)], zanja=0)
c = ([X2 + 1.35, 1.15, 4.3], [X2 + 1.35, .62, -1], 40); E("12_doble", *c, "lluvia98", [PH("nc", [X2 + 1.34, -.16, .50], "k_sorpresa", F(205, -390), F(205, -420), lean=-9, look=[0, .2], zBias=.02, noCast=1, noShadow=1)], zanja=0, pos=dict(salpica=[X2 + 1.35, .02, .55]))
# 13 · tiembla; todos corren y él quita una palada más
c = ([.1, -.35, 4.0], [.1, -.30, -4], 48); E("13_tiembla", *c, "alba98", [PH("al", W(*c, 575, 5.6, -2.2), "k_chulo", M("al", .05, .55, "L", front=1), M("al", .40, .95, "R", front=1), lean=7, oR=dict(k="pala98", s=1.1, r=44, t=1), look=[.3, 0]), PH("bv", W(*c, 850, 5.0, -2.2), "k_miedo", F(190, -200), F(190, -230), lean=16, look=[.5, 0]), PH("sg", W(*c, 285, 5.4, -2.2), "k_sorpresa", F(190, -200), F(190, -230), lean=-14, look=[-.5, -.1])], zanja=1, corte=1, visor=0, hide=ATR + TODO, pos=dict(tanque=[0, .02, -7.6]), rueda=4.3, obj3=sueltas([.9, -.5, -3.7], 8, 41, [1.5, .3, .1], "terron8", (.5, 1.1)) + humo([0, .2, -6.0], 9, [2.0, .2, .5], 13, .6, 1.2))
# 14 · asoma media panza
c = ([12.6, 5.4, 2.4], [0, .25, -4.25], 46); E("14_asoma", *c, "alba98", [], zanja=1, visor=0, hide=TODO, rueda=7.2, **cuelga(.40, .0), obj3=sueltas([.6, -.6, -3.7], 9, 51, [1.1, .6, .15], "terron8", (.5, 1.1)))
# 15-17 · MOMENTO ESPECIAL desde el fondo del foso
E("15_ME_asoma", [.35, -1.95, .05], [.05, .25, -3.2], 70, "alba98", [], zanja=1, visor=0, hide=TODO + ["atr_ref", "atr_farol"], rueda=5.9, **cuelga(1.45, .0), obj3=sueltas([0, -.5, -3.4], 8, 61, [1.6, .5, .2]))
E("16_ME_equilibrio", [.35, -1.95, .05], [.05, .45, -2.6], 70, "alba98", [], zanja=1, visor=0, hide=TODO + ["atr_ref", "atr_farol"], rueda=7.6, **cuelga(-.02, .08), obj3=sueltas([0, -.6, -3.2], 6, 71, [1.5, .5, .2]))
E("17_ME_cae", [.35, -1.95, .05], [.05, -.30, -2.6], 74, "alba98", [], zanja=1, visor=0, hide=TODO + ["atr_ref", "atr_farol"], rueda=8.0, **cuelga(-.35, .50), obj3=sueltas([0, -.5, -2.2], 16, 81, [1.5, .9, .5], "terron8", (.8, 2)))
FIN = dict(tanque=[0, -.6, -3.97]); FR = dict(tanque=[.84, 0, 0])
# 18 · ¡CRAAAC! el culo en alto
c = ([11.2, 4.7, .9], [0.0, 0.2, -2.5], 54); E("18_clavado", *c, "alba98", [], zanja=1, visor=0, hide=TODO, pos=dict(FIN, cascotes=[0, -2.2, -.7]), rot=FR, obj3=humo([.2, -1.6, -1.1], 10, [1.5, .3, .5], 91, .6, 1.2) + sueltas([.6, .2, -.6], 14, 93, [1.6, .8, .8], "terron8", (.6, 1.6)))
# 19 · llama a la trampilla
c = ([-2.1, 1.95, 4.4], [.05, .95, -2.0], 45); E("19_remate", *c, "alba98", [PH("sg", [.74, .84, -1.20], "k_chulo", M("sg", -.62, 1.02, "L", front=1), F(60, 160), look=[-.5, .1]), PH("al", [-1.40, .02, .98], "k_orgullo", F(40, 200), M("al", .40, .8, "R", front=1), oR=dict(k="pala98", s=.95, r=5))], zanja=1, visor=0, hide=TODO + ["atr_sacos"], pos=dict(FIN, cascotes=[0, -2.2, -.9], puente=[.60, .46, -.32]), rot=dict(FR, puente=[.36, 0, 0]))
print(json.dumps(S))
