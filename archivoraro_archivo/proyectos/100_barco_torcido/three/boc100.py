# boc100.py — BOCETOS del 100: python3 boc100.py > stb.json ; luego boc.sh TALLER [números]. Una foto por plano de la ficha (3 del momento especial).
import json, math, random
pi = math.pi; rad = math.radians
def H_(i, s=0): return random.Random(i * 7919 + s * 104729).random()
HH = dict(ft=1.32, cq=1.38, mg=1.34, mk=1.36, cc=1.32, ee=1.38, kw=1.36, np=.98, vz=1.32)
LX = dict(ft=118, cq=58, mg=122, mk=62, cc=108, ee=118, kw=56, np=76, vz=100)
SHY = dict(ft=(844, 854), cq=(694, 704), mg=(874, 884), mk=(694, 704), cc=(854, 864), ee=(844, 854), kw=(704, 714), np=(1274, 1284), vz=(854, 864))   # medir.js
X2 = 1000; FB, FS, FC = -1.45, 1.50, 3.95      # suelos del barco: bodega, sala, cubierta
F = lambda x, y, **k: dict(d=[round(x, 1), round(y, 1)], hand="fist", **k)
def M(who, dx, dy, lado, **k):   # mano en un punto: dx metros a la derecha de los pies, dy metros de altura (sin contar el lean)
    s = 1700 / HH[who]; X = 595 + dx * s; Y = 2100 - dy * s; a, b = SHY[who]
    return F(305 - X, Y - a, **k) if lado == "L" else F(X - 888, Y - b, **k)
def B(x, y, z, e, h=0):   # DEL BARCO AL MUNDO. Se usa para TODO: pies, manos, objetos, focos
    c, s = math.cos(rad(e)), math.sin(rad(e)); return [round(x * c - y * s, 3), round(x * s + y * c - h, 3), z]
def N(x, y, z):           # del acorazado enemigo al mundo
    c, s = math.cos(.30), math.sin(.30); return [round(50 + x * c + z * s, 3), y, round(-138 - x * s + z * c, 3)]
def PH(who, foot, face, L, R, **k):
    d = dict(who=who, id=k.pop("id", who), foot=foot, face=face, pose=dict(L=L, R=R)); d.update(k); d.setdefault("zBias", .30); return d
def PB(who, x, y, z, e, face, L, R, sl=0, sr=0, **k):   # personaje de pie EN EL BARCO inclinado e grados: cada pie se apoya en la cubierta. sl/sr = pasos extra a cada lado (m)
    t = math.tan(rad(e)); u = 1700 / HH[who]; lx = LX[who]
    ik = k.pop("legIK", None) or dict(hip=k.pop("hip", [0, 0]), L=[-sl * u, (lx + sl * u) * t], R=[sr * u, -(lx + sr * u) * t], rotL=-e, rotR=-e, kneeOut=k.pop("rod", .15))
    return PH(who, B(x, y, z, e), face, L, R, legIK=ik, esc=e, noShadow=1, **k)
def mano(who, x0, e, x1, y1, z0, z1, cam, lado, lean=0, **k):   # mano sobre un punto DEL BARCO (x1,y1,z1) para un personaje con los pies en x0 (x,y,z): corrige la perspectiva y el lean
    a = B(*x0, e); b = B(x1, y1, z1, e); d0 = dist(cam, a); d1 = dist(cam, b); p = cam[0]
    q = [p[i] + (b[i] - p[i]) * d0 / d1 for i in range(3)]; dx, dy = q[0] - a[0], q[1] - a[1]; l = rad(lean); return M(who, dx * math.cos(l) - dy * math.sin(l), dy * math.cos(l) + dx * math.sin(l), lado, **k)
def dist(cam, p):
    a, l = cam[0], cam[1]; f = [l[i] - a[i] for i in range(3)]; n = math.sqrt(sum(v * v for v in f)); return sum((p[i] - a[i]) * f[i] / n for i in range(3))
humo = lambda p, n, r, sd, o=.8, s=1., k="polvo3": [dict(k=k, p=[round(p[i] + (H_(j, sd + i) - .5) * 2 * r[i], 3) for i in range(3)], s=round(s * (.6 + H_(j, sd + 5)), 2), o=o) for j in range(n)]
S = []
def E(name, p, l, fov, mood, chars, **k): S.append(dict(name=name, p=p, l=l, fov=fov, t=k.pop("t", 2.0), mood=mood, chars=chars, hide=k.pop("hide", []), **k))
T = "tarde100"
# 1 · FOTOGRAMA 0: la rueda con todo el cuerpo, el chorro a la cámara y el fogonazo por el boquete
MES = dict(mesa=[-60, 0, 0]); PIA = dict(piano=[-60, 0, 0], **MES)
c = ([-1.80, .10, 2.9], [-1.06, -.14, -2.6], 47); f0 = [-1.60, -.62, -2.05]
E("01_gancho", *c, T, [PH("ft", f0, "k_esfuerzo", mano("ft", f0, 0, -2.10, -.42, 0, -1.67, c, "L", 14, front=1), mano("ft", f0, 0, -1.06, -.36, 0, -1.67, c, "R", 14, front=1), lean=14, noShadow=1, noCast=1, zBias=.1, libre=[[-2.10, -.42, -1.67, .15], [-1.06, -.36, -1.67, .19]])], escora=0, agua=-1.12, rueda=.5,
  bgfx=[dict(t="boca", p=N(-14, 9.0, 0), r=6.2, u=.3, ang=pi)], fx=[dict(t="chorro", pts=[[-.70, -.72, -2.38], [-.54, -.60, -1.5], [-.64, -.56, -.5], [-.94, -.56, .7], [-1.30, -.60, 1.75]], r0=.15, r1=.20, s=.3, got=40, raiz=1)])
# 2 · el capitán, con el agua por las rodillas
c = ([-1.50, -.12, 5.0], [-1.45, -.16, -3], 45); w = -1.00
E("02_capitan", *c, T, [PB("cq", -2.42, FB, -.85, 0, "k_rabia", F(120, -250, front=1), M("cq", .52, 1.02, "R", front=1), lean=8, agua=w, look=[.6, .1], talk=.9, sinhat=1), PB("ft", -.72, FB, -1.0, 0, "k_chulo", M("ft", -.50, .84, "L", front=1), F(40, 60), lean=5, agua=w, look=[-.6, .1])], escora=0, agua=w, rueda=1.1, pos=dict(gorra_f=[-1.55, w + .035, -.42]), rot=dict(gorra_f=[.05, .3, .10]), sc=dict(gorra_f=[1.15, 1.15, 1.15]))
# 3 · el brochazo
c = ([-.22, 2.66, 4.5], [-.18, 2.60, -3], 43)
E("03_raya", *c, T, [PB("ft", -1.20, FS, -2.30, 0, "k_contento", F(60, 120), mano("ft", [-1.20, FS, -2.30], 0, -.70, 2.62, 0, -3.1, c, "R", 6, front=1), lean=6, oR=dict(k="brocha100", s=.95, r=40), look=[.4, .2], talk=.7), PB("cq", .78, FS, -1.9, 0, "k_preocupado", F(60, 150), F(150, -160, front=1), lean=-6, look=[-.6, 0])], escora=0, agua=-1.0, raya=.62, pos=MES)
# 4 · la chimenea sale volando / el cañonazo que no llega
c = ([-1.75, 5.0, 12.2], [-1.65, 5.45, -3], 43)
E("04_chimenea", *c, T, [PB("cq", .35, FC, -.35, 0, "k_sorpresa", F(200, -420), F(200, -430), sl=.12, sr=.12, lean=-12), PB("mg", -1.15, FC, -.35, 0, "k_miedo", F(150, -300), F(160, -340), lean=9, sl=.1, sr=.1)], escora=2, agua=-.95, pos=dict(chimenea=[-2.45, 5.95, -1.6]), rot=dict(chimenea=[.15, 0, .55]), fp=[-2.6, 5.4, -1.0], flash=9, flashD=6, obj3=[dict(k="chispa8", p=[-2.45, 5.0, -1.4], s=2.3, o=1)] + humo([-2.4, 4.7, -2.1], 9, [.6, .5, .3], 4, .75, 1.5, "humo3"))
c = ([-2.6, 7.3, 11.6], [13, .6, -40], 44)
E("04b_plof", *c, T, [PB("cq", 1.05, FC, 1.3, 0, "k_sorpresa", F(60, 100), F(160, -330), nuca=1, lean=6), PB("mk", -.35, FC, 1.6, 0, "k_sorpresa", F(160, -300), F(60, 100), nuca=1, lean=-5)], escora=0, agua=-.95, chim=0, entero=1, bgfx=[dict(t="salpica", p=[23.5, 0, -72], r=3.9, u=.42, alto=2.2, n=16)] , obj3=humo(B(5.6, 5.6, -1.9, 0), 7, [.8, .4, .3], 8, .7, 1.4, "humo3"))
# 5 · todos a la misma barandilla, y el cocinero con la olla
e = 3; c = ([-1.72, 5.15, 8.6], [-1.56, 4.80, -3], 44)
E("05_barandilla", *c, T, [PB("mk", -3.20, FC, -2.3, e, "k_sorpresa", mano("mk", [-3.20, FC, -2.3], e, -3.62, 4.83, 0, -2.2, c, "L", 6, front=1), F(150, -260), lean=6, look=[.4, .2]), PB("mg", -2.20, FC, -.9, e, "k_preocupado", mano("mg", [-2.20, FC, -.9], e, -2.9, 4.60, 0, -1.1, c, "L", -9, front=1), F(60, 60), lean=-9, look=[-.4, .1]),
  PB("cc", -.80, FC, -.55, e, "k_esfuerzo", M("cc", -.32, .52, "L", front=1), M("cc", .40, .50, "R", front=1), lean=-12, sl=.22, sr=.14, look=[-.5, 0])], escora=e, agua=-.90, chim=0, pos=dict(olla=[-.86, 4.14, -.24]), rot=dict(olla=[0, 0, .14]), sc=dict(olla=[.82, .82, .82]))
# 6 · la burla, por la escotilla
e = 6; c = ([-1.36, .06, 5.3], [-1.38, .06, -3], 45); w = -.92
E("06_burla", *c, T, [PH("mk", B(-2.30, 2.20, -2.1, e), "k_carcajada", F(120, -210), F(190, -330), rot=172, noShadow=1, noCast=1, zBias=.12), PB("ft", -1.72, FB, -.85, e, "k_chulo", F(40, 60), F(60, 120), lean=3, agua=w, look=[.3, 0]), PB("mg", -.62, FB, -1.0, e, "k_carcajada", M("mg", -.50, .86, "L", front=1), F(80, 30), lean=8, agua=w, oL=dict(k="cubo100", s=.95, agua=1), look=[-.5, .1])], escora=e, agua=w, rueda=2.2, chim=0)
# 7 · se va el piano
e = 13; c = ([-1.05, 2.75, 6.6], [-.85, 2.50, -3], 43)
E("07_piano", *c, T, [PB("cq", -1.45, FS, -.9, e, "k_miedo", F(190, -330), F(190, -360), lean=-14, sl=.30, sr=.20, look=[.5, 0])], escora=e, agua=-.75, chim=0, raya=1, pos=dict(piano=[1.10, FS, -1.9], silla1=[-2.75, 1.66, -.7], taza1=[-.35, 2.0, -.7], **MES), rot=dict(piano=[0, 0, .10], silla1=[0, .4, 1.2], taza1=[.4, 0, .9]))
E("07b_pared", [-3.8, 3.1, 10.4], [-3.55, 2.5, -3], 42, T, [PB("cq", -1.50, FS, -.8, e, "k_sorpresa", F(200, -420), F(200, -430), lean=-10, look=[-.6, .1])], escora=e, agua=-.75, chim=0, pared=1, pos=dict(piano=[-4.7, 1.55, -1.3], **MES), rot=dict(piano=[.1, .2, .75]), obj3=[dict(k="astilla3", p=B(-3.9 - .5 * H_(i, 1), 2.4 + (H_(i, 2) - .5) * 2.0, -1.2 + (H_(i, 3) - .5) * 1.6, e), r=[H_(i, 4) * 6, H_(i, 5) * 6, H_(i, 6) * 6], s=.9 + H_(i, 7)) for i in range(16)])
# 8 · el capitán enemigo guarda los prismáticos y pide la merienda
c = (N(5.40, 6.6, 10.6), N(5.50, 6.12, 0), 40)
E("08_merienda", *c, T, [PH("ee", N(4.42, 5, 3.0), "k_carcajada", M("ee", -.34, .62, "L", front=1), M("ee", .56, 1.02, "R", front=1), oL=dict(k="prism100", s=.72, r=170), lean=-5, look=[.4, 0], talk=.6), PH("kw", N(6.55, 5, 2.7), "k_chulo", F(20, 60), M("kw", .34, 1.16, "R", front=1), oR=dict(k="bandeja100", s=1.05), look=[-.5, .1], lean=-4)], escora=13, agua=-.75, chim=0)
# 9 · «Verás»
c = ([X2 + .02, 1.25, 8.8], [X2 + .04, 1.10, -1], 38)
E("09_recto", *c, "jardin100", [PH("np", [X2 - 1.30, 0, .55], "k_preocupado", F(60, 80), M("np", .40, .62, "R", front=1), oR=dict(k="pistola100", s=1.15, r=4), lean=5, look=[.6, .1])], fx=[dict(t="chorro", pts=[[X2 - .68, .68, .56], [X2 - .48, .64, .56], [X2 - .28, .42, .56], [X2 - .17, .06, .56]], r0=.030, r1=.055, s=.2, got=10, w=5, esp=1)])
E("09b_alto", *c, "jardin100", [PH("np", [X2 - 1.30, 0, .55], "k_contento", F(60, 80), M("np", .36, .80, "R", front=1), oR=dict(k="pistola100", s=1.15, r=-44), lean=-9, look=[.5, .3]), PH("vz", [X2 + 1.22, 0, -.1], "k_sorpresa", F(150, -200), F(150, -260), lean=7, look=[-.3, .2])], fx=[dict(t="chorro", pts=[[X2 - .965, 1.07, .56], [X2 - .42, 1.88, .5], [X2 + .25, 2.32, .3], [X2 + .85, 2.18, .1], [X2 + 1.20, 1.80, .1]], r0=.030, r1=.085, s=.2, got=16, w=5, esp=1)])
# 10 · los cañones no suben más: sube el barco
e = 18; c = ([-1.8, 5.6, 9.8], [2.9, 5.3, -10], 48)
E("10_canon", *c, ["tarde100", "ocaso100", .5], [PB("ft", .15, FC, -.55, e, "k_chulo", F(40, 60), mano("ft", [.15, FC, -.55], e, 1.30, 4.70, 0, -.9, c, "R", 6, front=1), lean=6, sl=.10, look=[.4, .3])], escora=e, agua=-.60, chim=0, canon=13, pared=1, pos=PIA)
# 11 · un dedo
e = 20; q = B(-.36, 2.35, -2.9, e); c = ([q[0] + .50, q[1] + .30, 2.1], [q[0] + .44, q[1] + .22, -3], 42)
E("11_undedo", *c, "ocaso100", [PB("cq", .30, FS, -1.75, e, "k_miedo", F(40, 60), F(40, 60), look=[-.7, .1], lean=-7)], escora=e, agua=-.55, chim=0, luces=[2.0, 1.1, .8], pos=PIA, pared=1)
# 12 · MOMENTO ESPECIAL
e = 21; m = B(1.95 + 3.05, 3.95 + .76 + .75, -1.45 - .62, e); c = ([-2.6, 2.8, 15.0], [1.6, 4.3, -4], 44)
E("12a_ME_bum", *c, "ocaso100", [PB("cq", .55, FS, -.7, e, "k_sorpresa", F(180, -300), F(180, -330), lean=8), PB("ft", -.95, FS, -.7, e, "k_chulo", F(40, 60), F(60, 90), lean=4, look=[.5, .1])], escora=e, agua=-.52, chim=0, retro=.5, pared=1, pos=PIA, fp=[m[0] + .6, m[1] + .6, m[2] + 1.2], flash=26, flashD=15, fx=[dict(t="boca", p=[m[0] + .3, m[1] + .2, m[2]], r=1.6, ang=-rad(34))], obj3=humo([m[0] + 1.4, m[1] + 1.0, m[2] - .4], 9, [1.1, .8, .4], 6, .8, 2.0, "humo3"))
P0 = [-8, 60, 70]; D0 = [.186, -.300, -.935]
E("12b_ME_montada", P0, [P0[i] + D0[i] * 10 for i in range(3)], 62, "cielo100", [], escora=21, agua=-.52, chim=0, entero=1, curv=.0006, pos=dict(proyectil=[P0[0] + .42, P0[1] - .42, P0[2] - 3.7]), rot=dict(proyectil=[-1.78, 0, -.50]), fx=[dict(t="vapor92", b=[[P0[0] + x, P0[1] + y, P0[2] - 9, r, .75] for x, y, r in ((-2.6, .2, .9), (-1.7, .55, .8), (-2.9, 1.0, 1.0), (4.3, .9, .9), (5.0, .3, 1.1), (4.9, 1.5, .8))])])
c = (N(3.6, 11.4, 8.6), N(5.25, 5.75, 2.4), 47)
E("12c_ME_picado", *c, "ocaso100", [PH("ee", N(4.42, 5, 3.0), "k_sorpresa", F(120, -160), F(150, -260), look=[.3, -.6], tint="rgba(24,20,50,.38)")], escora=21, chim=0, pos=dict(proyectil=N(5.22, 9.25, 4.9)), rot=dict(proyectil=[pi - .55, .30, .12]))
# 13 · le cae en la merienda / el que se hunde es él
c = (N(5.48, 7.2, 10.6), N(5.48, 5.95, 0), 39)
E("13_agujero", *c, "ocaso100", [PH("ee", N(4.42, 5, 3.0), "k_sorpresa", F(70, 40), M("ee", .46, .86, "R", front=1), oR=dict(k="tazaE100", s=1.0), lean=9, look=[.5, -.6]), PH("kw", N(6.65, 5, 2.6), "k_miedo", F(170, -260), F(170, -290), lean=7, look=[-.5, -.4])], escora=21, chim=0, mesa=1, agujero=1)
c = ([40, 1.75, -92], [55.2, 4.6, -139], 50)
E("13b_sehunde", *c, "ocaso100", [PH("ee", [41.35, -.98, -98.0], "k_triste", M("ee", -.16, 1.04, "L", front=1), M("ee", .34, 1.12, "R", front=1), oR=dict(k="sombrilla100", s=1.55), agua=.08, noShadow=1, hondo=.22, look=[.2, .3], aguaCol="60,132,142")], escora=21, chim=0, partido=24, hundeE=2.2, agujero=1, mesa=1, hide=["sombrilla", "mesa_rota"])
# 14 · «Ahora… ponlo recto»
e = 21; c = ([-.45, 2.95, 6.4], [-.25, 2.75, -3], 41); h = B(1.20, 3.33, -2.36, e)
E("14_remate", *c, "ocaso100", [PB("ft", -.92, FS, -.9, e, "k_chulo", F(40, 90), M("ft", .52, .74, "R", front=1), lean=4, sl=.08, sr=.05, oR=dict(k="volante100", s=1.5, r=12), look=[0, 0]), PH("cq", [h[0] - .30, round(h[1] - 1.82, 3), -2.20], "k_miedo", M("cq", .26, 1.22, "L", front=1), M("cq", .36, 1.58, "R", front=1), lean=-6, look=[-.5, -.2], noShadow=1, noCast=1, libre=[[h[0], h[1] - .2, -2.3, .5]], legIK=dict(hip=[0, 0], L=[-150, -40], R=[-40, -110], rotL=30, rotR=45, kneeOut=.3))], escora=e, agua=-.52, chim=0, pared=1, puerta=70, pos=PIA)
print(json.dumps(S))
