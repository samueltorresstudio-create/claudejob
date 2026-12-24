# boc94.py — BOCETOS del 94: python3 boc94.py > stb.json ; luego stills.js (o boc.sh). Una foto por momento del guion (3 del momento especial).
import json, math, random
pi = math.pi
def H_(i, s=0): return random.Random(i * 7919 + s * 104729).random()
HH = dict(fl=1.34, sa=1.36, mo=1.56, gl=1.06, gv=1.72, e1=1.34, e2=1.26, e3=1.08, e4=1.42, e5=1.30, bo=1.42, ab=1.10)
SHY = dict(fl=(754, 764), sa=(974, 984), mo=(434, 444), gl=(1334, 1344), gv=(954, 964), e1=(854, 864), e2=(1074, 1084), e3=(1294, 1304), e4=(594, 604), e5=(994, 1004), bo=(854, 864), ab=(1214, 1224))
AY = 5.635; KX, KZ, KY = 20, -24.7, 6.1; X2 = 300; GX = [5.4, 2.7, 0, -2.7, -5.4]
F = lambda x, y, **k: dict(d=[round(x, 1), round(y, 1)], hand="fist", **k)
# M: mano en un punto del mundo; dx = metros a la derecha DE LA CÁMARA desde los pies, dy = metros de altura desde los pies
def M(who, dx, dy, lado, **k):
    s = 1700 / HH[who]; X = 595 + dx * s; Y = 2100 - dy * s; a, b = SHY[who]
    return F(305 - X, Y - a, **k) if lado == "L" else F(X - 888, Y - b, **k)
def W(p, l, fov, sx, z, y):   # punto del mundo que cae en la columna sx de la pantalla (0-1080), a z metros de la cámara y a la altura y
    f = [l[i] - p[i] for i in range(3)]; n = math.sqrt(sum(a * a for a in f)); f = [a / n for a in f]; m = math.hypot(f[0], f[2]); r = [-f[2] / m, 0, f[0] / m]
    u = [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0]]; k = 960 / math.tan(math.radians(fov / 2)); t = (y - p[1] - f[1] * z) / u[1]
    return [round(p[i] + f[i] * z + r[i] * (sx - 540) * z / k + u[i] * t, 3) for i in range(3)]
def PH(who, foot, face, L, R, **k):
    d = dict(who=who, id=k.pop("id", who), foot=foot, face=face, pose=dict(L=L, R=R)); d.update(k); d.setdefault("zBias", .30); return d
CL = lambda a, b=14: [f"clav{i:02d}" for i in range(a, b)]
bola = lambda p, r=(0, 0, 0), s=1: dict(k="bola94", p=p, r=list(r), s=s)
humo = lambda p, n, r, sd, o=.8, s=1.: [dict(k="humo3", p=[round(p[i] + (H_(j, sd + i) - .5) * 2 * r[i], 3) for i in range(3)], s=round(s * (.6 + H_(j, sd + 5)), 2), o=o) for j in range(n)]
S = []
def E(name, p, l, fov, mood, chars, **k): S.append(dict(name=name, p=p, l=l, fov=fov, t=k.pop("t", 2.0), mood=mood, chars=chars, hide=k.pop("hide", []), **k))
def fogon(i, r=1.0):   # fogonazo de un cañón enemigo (visto de frente)
    x = GX[i]; return [dict(k="chispa3", p=[x, 6.75, -21.4], s=2.6 * r, o=1), dict(k="chispa3", p=[x, 6.75, -21.2], s=1.4 * r, o=1)] + humo([x, 7.0, -21.0], 9, [.7, .5, .3], 7 * i + 3, .85, 1.5 * r)
CANF = lambda p, ry, rx=0, rz=0: (dict(canonF=p), dict(canonF=[rx, ry, rz]))
# 1 · gancho: vuelca el barril de pólvora; los cinco cañones le disparan
P0, R0 = CANF([1.02, 0, -.35], pi + .10)
c = ([.05, 1.38, 5.5], [.18, 1.42, -4], 46); E("01_gancho", *c, "oro94", [PH("fl", W(*c, 262, 4.3, .001), "k_chulo", M("fl", .30, .66, "L", front=1), M("fl", .47, .86, "R", front=1), lean=5, oR=dict(k="barrilP", s=1.0, ang=112, l=470), look=[.3, .4])], pos=dict(P0, canonF=[1.12, 0, -.45], polvF=[.22, .02, .98]), rot=R0, sc=dict(polvF=[1.25, 1.25, 1.25]), hide=["polvK", "farolF"] + CL(4), obj3=fogon(0) + fogon(1) + fogon(3) + [bola([-1.75, 3.95, -7.5], s=1.3), bola([1.25, 4.0, -8.5], s=1.3), bola([2.6, 5.5, -15])])
# 2 · el sargento lo agarra del cuello
c = ([.15, 1.35, 4.9], [.15, 1.12, -3], 46); E("02_sargento", *c, "oro94", [PH("sa", W(*c, 775, 4.05, .001), "k_rabia", M("sa", -.79, 1.20, "L", front=1), F(150, -260), talk=.9, lean=-9, look=[-.7, .1]), PH("fl", W(*c, 325, 4.2, .001), "k_chulo", F(20, 200), F(20, 200), lean=-8, look=[.4, .2], zBias=.1)], pos=dict(canonF=[2.3, 0, -.9], polvF=[-1.0, .02, .2]), rot=dict(canonF=[0, pi + .10, 0]), hide=["polvK", "farolF"] + CL(5), obj3=fogon(2) + fogon(4))
# 3 · «llega con demasiadas ganas»: mide un puñado sin levantar la vista
c = ([.1, 1.45, 4.9], [.1, 1.02, -1.6], 46); E("03_ganas", *c, "oro94", [PH("sa", W(*c, 812, 4.9, .001), "k_sorpresa", F(20, 220), F(130, -160), look=[-.6, .3]), PH("fl", W(*c, 295, 4.0, .001), "k_chulo", F(40, 200), M("fl", .40, .74, "R", front=1), lean=5, talk=.7, look=[.4, .8], oR=dict(k="punado", s=.8, l=690))], pos=dict(canonF=[2.5, 0, -1.4], polvF=[.10, .02, 1.45]), rot=dict(canonF=[0, pi - .15, 0]), sc=dict(polvF=[.95, 1.0, .95]), hide=["polvK", "farolF"] + CL(6), obj3=fogon(3, .8))
# 4 · el general desayuna; las balas, clavadas debajo
E("04_general", [-8.75, 6.4, -17.0], [-9.2, 5.45, -23], 48, "oro94", [PH("gv", [-9.05, AY, -23.45], "k_contento", F(70, 60), M("gv", .50, .92, "R", front=1), oR=dict(k="pata", s=1.05, r=8), zBias=.1)], hide=["polvF", "polvK", "bandera", "farolF"], pos=dict(mesaG=[-10.6, AY + .02, -24.0]), obj3=[bola([-9.45, 4.55, -21.2])] + [dict(k="piedra94", p=[-9.4 + .9 * H_(i, 1), 4.4 + .8 * H_(i, 2), -21.6 + .4 * H_(i, 4)], s=.5 + .7 * H_(i, 3), r=[i, i, 0]) for i in range(8)] + humo([-9.0, 4.5, -21.6], 5, [.25, .25, .1], 60, .7, .5))
# 5 · de noche arrastra el cañón cuesta arriba
g5 = [16.4, 0, -9.2]
E("05_arrastra", [11.0, 3.1, .9], [16.0, 1.75, -10.0], 46, "azul94", [PH("fl", [13.55, -5.6], "k_esfuerzo", F(150, 40, front=1), M("fl", .50, .84, "R", front=1), lean=16, look=[.5, 0])], hide=["polvF", "polvK"], suelo=dict(canonF=[15.6, -7.4, 2.45]), vela=[14.3, 2.6, -4.2], velaI=6, t=3)
# 6 · la esquina, sola y pelada: él delante, los demás se ríen
c = ([21.5, 7.75, -17.6], [20.15, 7.05, -25.4], 50); E("06_esquina", *c, "azul94", [PH("fl", W(*c, 235, 5.3, KY), "k_chulo", F(20, 220), F(60, 160), look=[.2, 0])], hide=["polvF", "polvK"], pos=dict(canonF=[20.15, KY + .02, -24.4]), rot=dict(canonF=[0, -pi / 2 - .25, 0]), vela=[20.1, 7.6, -21.8], velaI=4)
# 7 · la burla: «¿la tiramos con la mano?»
c = ([21.3, 7.55, -17.6], [20.35, 7.0, -24.5], 50); E("07_burla", *c, "azul94", [PH("mo", W(*c, 800, 5.3, KY), "k_carcajada", F(30, 240), F(110, -120), lean=5, look=[-.5, .2]), PH("gl", W(*c, 505, 4.4, KY), "k_carcajada", F(80, 60), M("gl", .33, .78, "R", front=1), lean=-6), PH("fl", W(*c, 205, 5.6, KY), "k_chulo", F(40, 200), F(30, 200), look=[-.4, 0])], hide=["polvF", "polvK"], pos=dict(canonF=[19.0, KY + .02, -26.2]), rot=dict(canonF=[0, -pi / 2 - .1, 0]), obj3=[bola([W(*c, 505, 4.4, KY)[0] + .37, KY + .98, W(*c, 505, 4.4, KY)[2] + .12])], vela=[20.6, 7.9, -20.6], velaI=4)
# 8 · amanece: desde detrás del flojo, el pasillo entero de punta a punta; el cañón 1 gira hacia él
CK, RK = CANF([19.6, KY + .02, -25.75], -pi / 2)
gun = [PH("e1", [5.6, AY, -26.1], "k_malvado", F(130, -60), F(60, 60)), PH("e2", [1.35, AY, -25.9], "k_contento", F(80, 60), F(60, 60)), PH("e3", [-1.4, AY, -25.8], "k_contento", F(80, 60), F(60, 60)), PH("gv", [-9.3, AY, -24.9], "k_contento", F(80, 60), F(120, -120))]
E("08_pasillo", [27.2, 9.75, -25.15], [9.0, 6.55, -24.95], 40, "rosa94", [PH("fl", [20.7, KY, -24.15], "k_chulo", F(40, 200), F(90, 120), nuca=1)] + gun, hide=["polvF", "polvK", "farolF"], pos=CK, rot=dict(RK, ce1=[0, 1.32, 0]))
# 9 · el cañón 1 le apunta: visto desde el pasillo
c = ([1.3, 7.7, -24.55], [12.5, 6.75, -24.6], 50); E("09_apunta", *c, "rosa94", [PH("e1", W(*c, 270, 4.6, AY), "k_malvado", F(110, -20), M("e1", .40, .92, "R", front=1), oR=dict(k="botafuego", s=.6, r=14), look=[-.4, 0]), PH("fl", W(*c, 560, 16, KY), "k_sorpresa", F(90, 60), F(90, 60))], hide=["polvF", "polvK", "farolF"], pos=dict(CK, canonF=[17.6, KY + .02, -25.9]), rot=dict(RK, ce1=[0, pi / 2 - .02, 0]))
# 10 · ¡pof!
c = ([16.7, 7.55, -18.9], [17.75, 7.0, -25.2], 48); E("10_pof", *c, "rosa94", [PH("fl", W(*c, 870, 5.2, KY), "k_preocupado", M("fl", -.34, .90, "L", front=1), F(60, 140), oL=dict(k="botafuego", s=.62, r=-58), lean=6, look=[-.6, .1])], hide=["polvF", "polvK", "farolF"], pos=dict(CK, canonF=[18.9, KY + .02, -25.4]), rot=RK, obj3=[bola(W(*c, 130, 6.0, 7.36), (.4, 0, 0))] + humo([17.2, 7.25, -25.4], 8, [.22, .16, .2], 12, .9, .55) + humo([19.2, 7.75, -25.4], 4, [.1, .2, .1], 15, .8, .35))
# 11 · la bala pasa tan despacio que el general saluda con el sombrero
c = ([-4.3, 7.0, -26.0], [-9.4, 6.55, -24.75], 50); E("11_saluda", *c, "rosa94", [PH("gv", W(*c, 570, 4.9, AY), "k_contento", F(90, 160), M("gv", .80, 1.78, "R", front=1), sinhat=1, oR=dict(k="tricornio", s=.95, r=-16), look=[-.4, -.3], lean=-4)], hide=["polvF", "polvK"], obj3=[bola(W(*c, 190, 3.2, 7.25))])
# 12 · «Verás» A: con demasiadas ganas sale volando
c = ([X2 + .1, 1.75, 4.6], [X2 + .1, 1.55, -5], 52); E("12_bolera_fuerte", *c, "bolera94", [PH("bo", W(*c, 265, 4.9, .06), "k_esfuerzo", F(120, 60), M("bo", .72, 1.28, "R", front=1), lean=12, look=[.6, -.4]), PH("ab", W(*c, 890, 5.7, .02), "k_sorpresa", F(60, -40), F(70, -60), look=[-.5, -.4])], obj3=[dict(k="boloM", p=[X2 + .62, 2.45, -3.0])], rot=dict(lampB=[.25, 0, -.35]))
# 13 · «Verás» B: flojita, rueda hasta los bolos (mismo encuadre que el pasillo)
c = ([X2 + .1, 1.55, 4.2], [X2 + .06, .85, -6], 50); E("13_bolera_floja", *c, "bolera94", [PH("ab", W(*c, 225, 4.3, .06), "k_contento", F(60, 100), M("ab", .50, .30, "R", front=1), lean=12, look=[.5, .5]), PH("bo", W(*c, 885, 6.2, .02), "k_sorpresa", F(60, 60), F(80, -120), look=[-.6, .3])], obj3=[dict(k="boloM", p=[X2 - .02, .25, -2.6])])
# 14-16 · MOMENTO ESPECIAL: la cámara va pegada a la bala, a ras de suelo
def sueltas(c, n, sd, v, k="astilla3", s=(1, 2)): return [dict(k=k, p=[round(c[i] + (H_(j, sd + i) - .5) * 2 * v[i], 3) for i in range(3)], r=[H_(j, 5) * 6, H_(j, 6) * 6, H_(j, 7) * 6], s=round(s[0] + (s[1] - s[0]) * H_(j, sd + 4), 2)) for j in range(n)]
E("14_ME_entra", [10.75, AY + .85, -25.30], [2.4, AY + .55, -24.95], 58, "rosa94", [PH("e1", [5.2, AY, -26.35], "k_sorpresa", F(120, -300), F(150, -360), air=.25), PH("e2", [2.2, AY, -25.85], "k_miedo", F(100, 20), F(120, -100)), PH("e3", [-1.4, AY, -25.5], "k_sorpresa", F(80, 60), F(60, 60)), PH("gv", [-9.2, AY, -24.95], "k_contento", F(80, 60), F(120, -120))], hide=["polvF", "polvK", "bandera"], obj3=[bola([8.15, AY + .62, -24.92], (0, 0, .8))] + humo([8.7, AY + .08, -24.95], 6, [.3, .05, .15], 21, .7, .4) + sueltas([8.7, AY + .3, -24.95], 8, 30, [.3, .25, .3], "astilla3", (.4, .8)))
def roto(n, x, ruI, rI, ruD, rD, tubo, rt, cur, rc):
    c = f"ce{n}"; return {c + "_ruI": ruI, c + "_ruD": ruD, c + "_tubo": tubo, c + "_cur": cur}, {c + "_ruI": rI, c + "_ruD": rD, c + "_tubo": rt, c + "_cur": rc}
p1, r1 = roto(1, 5.4, [-.55, .10, .1], [0, 0, 1.45], [.6, .09, .7], [0, .5, 1.6], [.15, .42, .1], [.22, .2, 0], [.1, .40, 0], [0, .1, -.25])
p2, r2 = roto(2, 2.7, [-.55, .68, 0], [0, 0, .15], [.35, 1.75, -.25], [.5, .5, .5], [.12, .92, .1], [-.55, .1, .3], [.12, .55, 0], [.05, .1, -.42])
E("15_ME_ruedas", [5.75, AY + .62, -25.35], [-1.0, AY + .72, -24.85], 60, "rosa94", [PH("e2", [.75, AY + .75, -25.85], "k_sorpresa", F(170, -420), F(180, -460), air=.75, lean=-10), PH("e3", [-1.2, AY, -25.6], "k_miedo", F(140, -200), F(160, -260)), PH("gv", [-9.2, AY, -25.5], "k_sorpresa", F(80, 60), F(120, -120))], hide=["polvF", "polvK", "bandera"], pos=dict(p1, **p2), rot=dict(r1, **r2), obj3=[bola([3.55, AY + .20, -25.12], (0, 0, 2.2))] + sueltas([3.3, AY + .8, -24.9], 9, 53, [.6, .45, .4], "astilla3", (.6, 1.3)) + sueltas([3.0, AY + 1.25, -24.55], 3, 70, [.5, .35, .35], "radio3", (.6, .8)) + [dict(k="llanta3", p=[2.4, AY + 1.5, -25.0], r=[.4, 1.2, .6], s=.7)] + humo([2.4, AY + .5, -24.4], 8, [.5, .2, .3], 80, .7, .8))
p3, r3 = roto(3, 0, [-.5, .09, -.3], [0, 0, 1.5], [.55, .09, .5], [0, .3, 1.6], [0, .30, .1], [.30, .5, 0], [0, .12, 0], [0, .3, 0])
p4, r4 = roto(4, -2.7, [-.9, .68, .4], [0, .5, .1], [.6, .4, -.2], [0, 0, .8], [.2, 1.05, 0], [-1.05, .2, 0], [.1, .60, 0], [-.35, .1, -.3])
p5, r5 = roto(5, -5.4, [-.55, .68, 0], [0, 0, 0], [-.1, 1.55, .15], [.4, .5, .6], [.1, .72, .1], [.1, -.35, .5], [.1, .45, 0], [0, 0, -.45])
allp = {}; allr = {}
for a in (p1, p2, p3, p4, p5): allp.update(a)
for a in (r1, r2, r3, r4, r5): allr.update(a)
E("16_ME_cinco", [-2.75, AY + .62, -25.40], [-9.2, AY + .80, -24.95], 60, "rosa94", [PH("e5", [-7.2, AY + .7, -26.05], "k_sorpresa", F(170, -420), F(190, -470), air=.7, lean=9), PH("gv", [-9.6, AY, -25.35], "k_sorpresa", F(100, -100), F(130, -200), sinhat=0)], hide=["polvF", "polvK", "bandera"], pos=allp, rot=allr, obj3=[bola([-4.95, AY + .20, -25.05], (0, 0, 3.2))] + sueltas([-5.0, AY + .75, -24.55], 11, 90, [.7, .6, .5], "astilla3", (.6, 1.2)) + sueltas([-5.2, AY + 1.25, -24.45], 3, 95, [.5, .35, .3], "radio3", (.6, .8)) + [dict(k="gallina3", p=[-5.0, AY + 1.55, -26.3], r=[0, .6, .3], s=1.0)] + humo([-6.2, AY + .5, -24.4], 7, [.5, .2, .3], 99, .7, .7))
# 17 · la bala llega a las botas del general (detrás de él no hay nada en pie)
c = ([-4.95, AY + 1.15, -25.7], [-9.7, AY + .82, -24.9], 50); E("17_botas", *c, "rosa94", [PH("gv", W(*c, 560, 4.4, AY), "k_sorpresa", M("gv", -.55, .75, "L", front=1), M("gv", .55, .75, "R", front=1), lean=4, look=[-.2, 1])], hide=["polvF", "polvK", "bandera"], pos=allp, rot=allr, obj3=[bola(W(*c, 330, 3.9, AY + .19), (0, 0, 1.2))])
# 18 · remate: el sargento tira otro puñado
c = ([22.6, 7.75, -18.9], [19.5, 7.0, -25.5], 47); E("18_remate", *c, "rosa94", [PH("sa", W(*c, 755, 4.3, KY), "k_guino", M("sa", -.42, .92, "L", front=1), F(80, 100), oL=dict(k="punado", s=.9, l=930), look=[-.5, .3]), PH("fl", W(*c, 270, 4.7, KY), "k_orgullo", F(40, 200), F(60, 140), look=[.4, 0])], hide=["polvF", "farolF"], pos=dict(allp, canonF=[18.6, KY + .02, -25.9], polvK=W(*c, 545, 4.0, KY + .02)), rot=dict(allr, canonF=[0, -pi / 2, 0]), sc=dict(polvK=[.8, .8, .8]))
for s in S:   # pies a la altura del suelo cuando foot[1]=0
    for c in s["chars"]:
        if c["foot"][1] == 0: c["foot"] = [c["foot"][0], c["foot"][2]]
print(json.dumps(S))
