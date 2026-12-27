# boc102.py — BOCETOS del 102 (La frontera): python3 boc102.py > stb.json; se pintan con boc.sh TALLER [nombres]. g1–g5 = gancho; 01–18 = un plano por frase.
import json, math, random
pi = math.pi; rad = math.radians
def H_(i, s=0): return random.Random(i * 7919 + s * 104729).random()
#      alto H, h del cuerpo, pierna  (chars102_2d.js)
MD = dict(hm=(1.38, 850, 770), br=(1.38, 830, 760), gd=(1.40, 830, 680), gf=(1.36, 790, 850), ge=(1.42, 880, 680), pz=(1.38, 810, 720), al=(1.40, 880, 720), pa=(1.36, 780, 700), ma=(1.34, 800, 680), ni=(1.00, 580, 430))
# 27-12-2026 · el usuario: «noto como que los personajes son pequeñitos». KP agranda a TODOS dentro del mundo (puertas y muebles igual). MD0 = medida vieja, solo para las manos dadas en metros con M(); mano() y sent() usan la nueva.
KP = 1.12; MD0 = dict(MD); MD = {k: (round(v[0] * KP, 3), v[1], v[2]) for k, v in MD0.items()}
SUELO = {}   # alturas: las pone la página (HGT); aquí solo las que hacen falta para apuntar las manos
def suelo(x, z):
    if 26.5 < x < 33.5 and -5.2 < z < 0: return .36
    if -64.4 < x < -55.6 and -5.4 < z < 0: return .30
    if 301 < x < 306.2 and -7 < z < -2.1: return .04
    return 0.
def cam_(p, l, fov, roll=0):   # ejes de la cámara como en three.js
    f = [l[i] - p[i] for i in range(3)]; n = math.sqrt(sum(v * v for v in f)); f = [v / n for v in f]
    r = [-f[2], 0, f[0]]; n = math.hypot(r[0], r[2]); r = [v / n for v in r]; u = [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0]]
    c, s = math.cos(rad(roll)), math.sin(rad(roll)); return p, f, [r[i] * c + u[i] * s for i in range(3)], [u[i] * c - r[i] * s for i in range(3)], 960 / math.tan(rad(fov) / 2)
def pr(C, q):
    p, f, r, u, k = cam_(*C); d = [q[i] - p[i] for i in range(3)]; z = sum(d[i] * f[i] for i in range(3)); return 540 + k * sum(d[i] * r[i] for i in range(3)) / z, 960 - k * sum(d[i] * u[i] for i in range(3)) / z, z
F = lambda x, y, **k: dict(d=[round(x, 1), round(y, 1)], hand="fist", **k)
def P3(foot): return foot if len(foot) == 3 else [foot[0], suelo(*foot), foot[1]]
def mano(C, who, foot, q, lado, lean=0, hip=(0, 0), rot=0, flip=False, **k):   # la mano cae EXACTAMENTE en el punto q del mundo (se deshace perspectiva, inclinación, giro y lean)
    H, h, pi_ = MD[who]; ft = P3(foot); a = pr(C, ft); b = pr(C, [ft[0], ft[1] + 1, ft[2]]); S = math.hypot(b[0] - a[0], b[1] - a[1]) * H / 1700; t = pr(C, q); _, _, r, u, _ = cam_(*C); g = math.degrees(math.atan2(r[1], u[1])) + rot
    dx, dy = t[0] - a[0], t[1] - a[1]; c, s = math.cos(-rad(g)), math.sin(-rad(g)); X, Y = (dx * c - dy * s) / S, (dx * s + dy * c) / S
    if flip: X = -X
    X += 595; Y += 2100; X -= hip[0]; Y -= hip[1]; py = 2220 - pi_; c, s = math.cos(-rad(lean)), math.sin(-rad(lean)); x, y = X - 595, Y - py; X, Y = 595 + x * c - y * s, py + x * s + y * c
    a_, b_ = 2294 - h - pi_, 2304 - h - pi_; return F(305 - X, Y - a_, **k) if lado == "L" else F(X - 888, Y - b_, **k)
def M(who, dx, dy, lado, **k):   # mano a dx metros a la derecha y dy de alto respecto a los pies
    H, h, pi_ = MD0[who]; s = 1700 / H; X = 595 + dx * s; Y = 2100 - dy * s; return F(305 - X, Y - (2294 - h - pi_), **k) if lado == "L" else F(X - 888, Y - (2304 - h - pi_), **k)
def PH(who, foot, face, L, R, **k):
    d = dict(who=who, id=k.pop("id", who), foot=foot, face=face, pose=dict(L=L, R=R)); d.update(k); d.setdefault("zBias", .30)
    if who in MD: d.setdefault("H", MD[who][0])
    return d
def sent(who, y=.50, sep=0, **k):   # sentado con el asiento a y metros: caderas bajas y pies en el suelo
    H, h, pi_ = MD[who]; s = 1700 / H; return dict(hip=[0, round(pi_ - y * s)], L=[-30 - sep, 0], R=[30 + sep, 0], rotL=-8, rotR=8, kneeOut=.55, **k)
def terr(p, n, r, sd, k="terron", s=1., up=1.):   # terrones volando desde el agujero
    o = []
    for i in range(n):
        a = H_(i, sd) * 2 * pi; q = .25 + .75 * H_(i, sd + 1); o.append(dict(k="terronC" if i % 3 == 1 else k, p=[round(p[0] + math.cos(a) * r * q, 3), round(p[1] + up * (.15 + .95 * H_(i, sd + 2)) * r, 3), round(p[2] + abs(math.sin(a)) * r * q, 3)], s=round(s * (.55 + .9 * H_(i, sd + 3)), 2), r=[H_(i, sd + 4) * 6, H_(i, sd + 5) * 6, 0]))
    return o
S = []
def E(name, C, hora, sub, chars, **k):
    if k.pop('dentro', 0): [c.setdefault('dentro', 1) for c in chars]
    p, l, fov = C[:3]; S.append(dict(name=name, p=p, l=l, fov=fov, roll=C[3] if len(C) > 3 else 0, hora=hora, sub=sub, chars=chars, t=k.pop("t", 2.0), **k))
SG = [1.62, 0, -.75, -.14]; GD = [1.60, -.52]      # la silla y el guardia dormido (gf con dormido=1)
def dormido(C, g=GD, **k):
    ik = sent("gf"); return PH("gf", g, "k_chulo", M("gf", -.14, .66, "L", front=1), M("gf", .14, .66, "R", front=1), legIK=ik, dormido=1, head=[0, 12, 7], **dict(dict(id="gfd"), **k))
# ---------------- GANCHO ----------------
C = ([.24, .10, 4.55], [.28, 2.16, 0], 65, 5); f = [-.52, 1.42, -.16]; sp = [-.08, 1.16, 0]; rz = .13
at = lambda d: [sp[0] - math.sin(rz) * d, sp[1] + math.cos(rz) * d, .12]
E("g1_F0", C, 23.5, "UN HOMBRE", [dormido(C, contra=.35), PH("hm", f, "k_esfuerzo", mano(C, "hm", f, at(1.00), "L", -12, front=1), mano(C, "hm", f, at(1.46), "R", -12, front=1), lean=-12, air=1.42, contra=.68, legIK=dict(hip=[0, 0], L=[-150, -60], R=[190, -230], rotL=-30, rotR=30, kneeOut=.8), zBias=0, libre=[at(1.00) + [.13], at(1.46) + [.13]])],
  raya=0, ini=0, suelto=dict(p=sp, r=[0, 0, rz]), agujeros=[[0, 0, 1.0]], silla=SG, hemiI=.62, solI=1.5, farol=dict(p=[.92, 0, .85], i=.55), luna=[-.10, .56, -1, 2.9],
  obj3=terr([-.05, .45, .1], 14, 1.0, 3, s=.8, up=1.2) + [dict(k="terron", p=[-.52, .95, 2.75], s=2.1, r=[1, 2, 0]), dict(k="terronC", p=[1.0, 1.72, 2.6], s=1.9, r=[2, 1, 0]), dict(k="terron", p=[-.40, .30, 3.25], s=1.5, r=[0, 2, 1]), dict(k="terronC", p=[-.18, .42, 3.2], s=1.3, r=[2, 2, 1]), dict(k="terron", p=[.20, 1.02, 1.6], s=1.7, r=[3, 1, 1]), dict(k="terron", p=[-.95, 1.55, 1.3], s=1.9, r=[1, 1, 2]), dict(k="terronC", p=[.72, 2.05, 1.7], s=1.5, r=[1, 3, 2])] + [dict(k="polvo", p=[-.05 + .3 * i, .18, .2], s=.9, o=.35) for i in range(-1, 3)])
C = ([.62, .16, 3.7], [.66, 1.34, 0], 64, -5); f = [.55, .10]; an = 1.12; d = [math.sin(an), math.cos(an)]; so = [.66, 1.24]; tip = [so[0] - d[0] * 1.75, so[1] - d[1] * 1.75, .02]; q = lambda k: [tip[0] + d[0] * k, tip[1] + d[1] * k, .15]
E("g2_poste_al_hombro", C, 23.5, "MUEVE LA FRONTERA", [dormido(C), PH("hm", f, "k_chulo", mano(C, "hm", f, q(1.25), "L", 5, front=1), mano(C, "hm", f, q(2.30), "R", 5, front=1), lean=5, legIK=dict(hip=[0, 10], L=[-130, 0], R=[150, -110], rotL=0, rotR=-16, kneeOut=.5), zBias=0, libre=[q(1.25) + [.12], q(2.30) + [.12]])],
  raya=1, desde=0, ola=0, ini=0, suelto=dict(p=tip, r=[0, 0, -an]), agujeros=[[0, 0, 1.0]], silla=SG, farol=dict(p=[-.45, 0, .8]), luna=[-.30, .56, -1, 1.7], obj3=terr([-.5, .3, .1], 6, .5, 9, s=.8))
C = ([-.9, .75, 4.4], [.62, 2.15, -5], 62, 4); f = [.42, .10]
E("g3_ola", C, 23.5, "MUEVE LA FRONTERA", [dormido(C), PH("hm", f, "k_chulo", M("hm", -.42, .70, "L"), mano(C, "hm", f, [1.0, 1.52, .12], "R", 4, front=1), lean=4, look=[.5, .2])],
  raya=1, desde=0, ini=0, ola=.33, olaH=1.7, olaW=.30, olaR=48, agujeros=[[0, 0, 1.0], [0, -3, 1], [0, -6, 1], [0, -9, 1]], silla=SG, farol=dict(p=[-.35, 0, .9]), luna=[.0, .34, -1, 1.9], obj3=terr([1, .1, 0], 5, .5, 5, s=.8) + terr([.3, .3, -6], 8, .9, 6) + terr([.4, .4, -9], 6, .9, 7))
C = ([-30, 62, 54], [5, 0, -52], 58, -6)
E("g4_desde_el_cielo", C, 23.5, "DE SU PAÍS", [], raya=10, desde=-6, ola=.60, olaH=8, olaW=.30, olaR=210, gorda=5.5, gordaP=3.6, brilloR=.62, marca=1, niebla=3, solI=1.5, somR=140, luna=[.3, .5, -1, 1], agujeros=[])
C = ([.40, .86, 2.75], [.52, .30, 0], 60, 3); f = [.34, -.55]; ik = dict(hip=[0, 400], L=[-150, 0], R=[150, 0], rotL=-10, rotR=10, kneeOut=.9)
E("g5_un_metro", C, 23.5, "UN METRO", [PH("hm", f, "k_chulo", mano(C, "hm", f, [.02, .15, .05], "L", 6, (0, 400), front=1), mano(C, "hm", f, [.66, .10, .26], "R", 6, (0, 400), front=1), lean=6, legIK=ik, look=[-.2, .5], zBias=0, libre=[[.02, .15, .05, .10], [.66, .10, .26, .10]]), dormido(C, g=[1.72, -.95], id="gfd")],
  raya=1, ini=0, agujeros=[[0, 0, .72]], regla=dict(p=[.0, .035, .30], rx=-1.25, abre=1), silla=[1.74, 0, -1.18, -.2], farol=dict(p=[1.30, 0, .45]), luna=[-.3, .36, -1, 1.7], obj3=[dict(k="tepe", p=[0, .04, .02], s=.95, r=[0, .5, 0])] + terr([0, -.05, .1], 6, .42, 12, s=.5, up=.25))
# ---------------- FRASES ----------------
# 2 · amanece: va a colgar la taza en el poste… que ya no está
C = ([-.10, .95, 4.6], [.12, 1.42, 0], 51, -3); f = [-.50, .05]
E("02_quien_mide_un_pais", C, 6.3, "¿QUIÉN MIDE UN PAÍS?", [PH("gf", f, "k_sorpresa", M("gf", -.42, .78, "L"), mano(C, "gf", f, [.02, 1.38, .1], "R", 3, front=1), lean=3, look=[.6, .3])], raya=1, ini=0, agujeros=[[0, 0, .9]], silla=SG, farol=dict(p=[1.25, 0, .9], i=0), obj3=[dict(k="taza", p=[.16, .84, .55], s=1.55, r=[.3, 0, -.7])], fx=[dict(t="agua", b=[[.28, 1.0, .55, .034, 1, 1], [.36, .86, .55, .026, 1, 0], [.22, .66, .55, .026, 0, -1], [.38, .68, .55, .018, 1, -1]], col="#7a4a2a")])
# 3 · la vaca
C = ([7.72, 1.05, 7.0], [7.72, 1.14, 0], 52, 3); f = [8.72, .75]
E("03_vaca_pasaporte", C, 10.5, "UNA VACA", [dict(who="gf", svgx=dict(k="vaca102", cara="guapa"), id="vaca", foot=[6.62, -.05], H=1.86, zBias=.3, noCast=0), PH("gf", f, "k_chulo", M("gf", -.52, .78, "L", front=1), M("gf", .26, .98, "R", front=1), oL=dict(k="pasaporte102", s=2.5, sello=1), oR=dict(k="sello102", s=1.0), look=[-.5, .1])], raya=7, tumbada=1, ini=0, farol=dict(ver=0), luzD=[-.35, .7, .6], pos=dict(ventanilla=[9.15, 0, -2.0]))
# 4 · la raya entra en la casa y parte la tarta
C = ([29.75, .80, 4.6], [29.62, 1.32, -2.4], 58, -4)
E("04_parte_una_casa", C, 18.2, "PARTE UNA CASA", [PH("pa", [28.32, -3.72], "k_sorpresa", M("pa", -.40, .95, "L"), M("pa", .36, .95, "R")), PH("ma", [29.60, -3.80], "k_sorpresa", M("ma", -.34, 1.05, "L", front=1), M("ma", .34, 1.05, "R", front=1)), PH("ni", [27.72, -3.70], "k_contento", M("ni", -.30, .98, "L"), M("ni", .30, .98, "R"), air=.36)], raya=29.9, ini=0, corte=0, lat=.03, latZ=-1, latF=1, farol=dict(ver=0), pos=dict(hojaC=[30.55, .36, .10]))
# 5 · cenan a un lado; el baño, al otro, con barrera
C = ([30.95, 1.50, 6.3], [30.98, 1.74, -2.6], 56, 3)
E("05_el_banio_en_el_otro", C, 20.6, "EL BAÑO EN EL OTRO", [PH("pa", [29.40, -1.62], "k_preocupado", M("pa", -.12, .72, "L", front=1), M("pa", .12, .72, "R", front=1), look=[.6, 0], legIK=dict(hip=[0, 40], L=[50, 0], R=[-50, 0], kneeOut=-.5)), PH("ma", [28.62, -3.72], "k_chulo", M("ma", -.16, 1.0, "L", front=1), M("ma", .16, 1.0, "R", front=1), oR=dict(k="sopera102", s=.95, dx=0)), PH("ni", [27.92, -3.70], "k_contento", M("ni", -.30, .92, "L"), M("ni", .30, .92, "R"), air=.36), PH("gd", [32.98, -1.60], "k_orgullo", M("gd", .10, 1.02, "L", front=1), M("gd", -.10, .94, "R", front=1), cruz=1)], raya=29.9, dentro=1, ini=0, wc=100, farol=dict(ver=0))
# 6 · «¡que me hago pis!»
C = ([31.68, 1.42, 2.35], [31.70, 1.40, -2], 53, -3)
E("06_que_me_hago_pis", C, 20.6, "¡QUE ME HAGO PIS!", [PH("pa", [31.02, -.95], "k_miedo", M("pa", -.10, .70, "L", front=1), M("pa", .10, .66, "R", front=1), lean=5, look=[.5, -.1], legIK=dict(hip=[10, 60], L=[70, 0], R=[-60, -40], rotL=14, rotR=-14, kneeOut=-.7)), PH("gd", [32.30, -1.45], "k_chulo", M("gd", -.50, 1.12, "L", front=1), M("gd", .30, .86, "R", front=1), oL=dict(k="sello102", s=1.15), look=[-.4, .2])], raya=29.9, dentro=1, ini=0, wc=64, farol=dict(ver=0), hide=['escalon'])
# 7 · el general se parte de risa
C = ([44.85, 1.95, 2.0], [44.95, 1.30, -1.8], 56, 4)
E("07_el_pais_camina", C, 17.5, "¿QUE EL PAÍS CAMINA?", [PH("ge", [45.45, -2.55], "k_carcajada", M("ge", -.46, 1.02, "L", front=1), M("ge", .50, .95, "R", front=1), lean=-5), PH("gf", [44.12, -2.15], "k_preocupado", M("gf", -.30, .92, "L"), M("gf", .30, 1.12, "R", front=1), oR=dict(k="libreta102", s=1.05), look=[.5, 0])], raya=39, ini=0, mapaRaya=.34, farol=dict(ver=0))
# 8 · focos, perros y alambradas
C = ([60.0, .95, 5.0], [60.55, 1.12, -1.5], 60, 4); f = [59.72, .10]; an = 1.10; d = [math.sin(an), math.cos(an)]; so = [59.86, 1.24]; tip = [so[0] - d[0] * 1.55, so[1] - d[1] * 1.55, .02]; q = lambda k: [tip[0] + d[0] * k, tip[1] + d[1] * k, .15]
PE = lambda x, z, c, **k: dict(who="gf", svgx=dict(k="perro102", col=c), id="perro%d" % c, foot=[x, z], H=1.15, zBias=.3, **k)
E("08_da_igual", C, 23.5, "DA IGUAL", [PH("hm", f, "k_chulo", mano(C, "hm", f, q(1.05), "L", 4, front=1), mano(C, "hm", f, q(2.10), "R", 4, front=1), lean=4, legIK=dict(hip=[0, 10], L=[-110, 0], R=[130, -120], rotL=0, rotR=-16, kneeOut=.5), zBias=0, libre=[q(1.05) + [.12], q(2.10) + [.12]]), PE(61.15, .75, 0), PE(61.6, -1.6, 1), PH("gf", [60.95, -4.2], "k_chulo", M("gf", -.3, .8, "L"), M("gf", .3, .8, "R"), nuca=1)], raya=61, desde=60, ola=0, ini=0, suelto=dict(p=tip, r=[0, 0, -an]), agujeros=[[60, 0, .9]], focos=[1, 1, 1], focosEn=[58.4, 13, -17], farol=dict(ver=0, i=0), luces=[dict(p=[60.2, 2.2, 1.3], i=8, d=7, c="#ffd394")], luna=[-.25, .5, -1, 1.3])
# 9 · el mejor guardia, sentado encima
C = ([99.75, .52, 4.1], [99.95, 1.30, 0], 54, -4); f = [100.0, .12]; ik = sent("gd", .50, 40)
E("09_se_sienta_encima", C, 23.2, "ENCIMA DE LA RAYA", [PH("gd", f, "k_rabia", M("gd", .16, .82, "L", front=1), M("gd", -.16, .74, "R", front=1), legIK=ik, cruz=1, look=[0, .1]), PH("hm", [99.12, -.95], "k_chulo", M("hm", -.35, .85, "L"), M("hm", .34, .62, "R"), look=[.6, .3])], raya=100, tumbada=1, ini=0, silla2=[100.0, 0, -.05, 0], focos=[.7, 0, 0], focosEn=[100, 0, 0], farol=dict(p=[100.95, 0, .75]), luna=[.32, .50, -1, 2.0])
# 10 · amanece en el extranjero, con silla y todo
C = ([99.98, .80, 4.9], [100.0, 1.34, 0], 55, 3); f = [100.0, .12]
E("10_en_el_extranjero", C, 7.2, "EN EL EXTRANJERO", [PH("gd", f, "k_orgullo", M("gd", .16, .82, "L", front=1), M("gd", -.16, .74, "R", front=1), legIK=ik, cruz=1), PH("pz", [99.12, -.28], "k_rabia", M("pz", -.34, 1.0, "L", front=1), M("pz", .40, .98, "R", front=1), oL=dict(k="esposas102", s=1.1), look=[.6, .1])], raya=101.05, ini=0, silla2=[100.0, 0, -.05, 0], farol=dict(ver=0))
# 11 · nadie entiende nada; la regla olvidada en primer plano
C = ([101.0, .82, 4.1], [101.02, .82, -.5], 60, -3)
E("11_robar_un_metro", C, 16.5, "ROBAR UN METRO", [PH("gf", [100.12, -.55], "k_preocupado", M("gf", -.20, 1.42, "L", front=1), M("gf", .32, .80, "R"), look=[.5, .6]), PH("ge", [101.02, -1.15], "k_preocupado", M("ge", -.56, .92, "L", front=1), M("ge", .56, .92, "R", front=1), look=[.2, .6]), PH("gd", [102.05, -.70], "k_sorpresa", M("gd", -.52, .84, "L"), M("gd", .30, 1.30, "R", front=1), look=[-.6, .6])], raya=101.55, ini=1, regla=dict(p=[100.28, .05, .75], rx=-.9, ry=.06, abre=.90, s=1.25), farol=dict(ver=0), luzD=[-.45, .6, .6])
# 12 · resulta que: trescientos metros entre el trigo
C = ([288.6, 1.62, 1.3], [301, 2.95, -3.9], 46, 4); BV = [301.95, .30, -4.52]; LB = [dict(p=[302.0, 2.75, -3.9], i=8, d=6, c='#ffcf8a'), dict(p=[300.0, 2.3, -4.25], i=1.6, d=4, c='#ffcf8a')]
E("12_trescientos_metros", C, 21.9, "A TRESCIENTOS METROS", [PH("br", BV, "k_triste", mano(C, "br", BV, [301.0, 1.80, -4.68], "L", front=1), mano(C, "br", BV, [301.0, 1.80, -3.82], "R", front=1), zBias=0, sombraN=0, libre=[[301.0, 1.80, -4.68, .10], [301.0, 1.80, -3.82, .10]])], raya=100, farol=dict(ver=0), luna=[.95, .62, .02, 1.6], somR=40, luces=LB, obj3=[dict(k='brillo', p=[300.2, 2.1, -4.25], s=4.6, o=.35)])
C = ([297.9, 2.15, -5.0], [301.0, 2.10, -4.35], 50, -3); f = [301.95, .30, -4.22]
E("12b_su_hermano", C, 21.9, "SU HERMANO", [PH("br", f, "k_triste", mano(C, "br", f, [301.0, 1.80, -4.68], "L", front=1), mano(C, "br", f, [301.0, 1.80, -3.82], "R", front=1), zBias=0, sombraN=0, libre=[[301.0, 1.80, -4.68, .10], [301.0, 1.80, -3.82, .10]])], raya=100, farol=dict(ver=0), luces=LB)
# 13 · se despierta en otro país
C = ([303.3, 1.30, .3], [303.2, 1.42, -4.6], 56, 3); f = [302.55, .04, -5.02]
E("13_en_otro_pais", C, 6.6, "EN OTRO PAÍS", [PH("br", f, "k_sorpresa", M("br", -.36, .62, "L", front=1), M("br", .36, .62, "R", front=1), legIK=sent("br", .62), look=[.6, .5])], raya=304.35, celda=1, celdaL=0, farol=dict(ver=0), luces=[dict(p=[302.4, 2.6, -3.2], i=5, d=7, c="#ffdca0")], agujeros=[])
# 14 · y allí no ha hecho nada
C = ([303.5, 1.25, -.7], [303.55, 1.30, -5], 50, -3); f = [303.15, .04, -4.0]
E("14_no_ha_hecho_nada", C, 6.9, "NO HA HECHO NADA", [PH("br", f, "k_chulo", M("br", -.12, .70, "L", front=1), M("br", .42, 1.12, "R", front=1), lean=3, look=[.6, .4])], raya=304.05, celda=1, celdaL=0, farol=dict(ver=0), luces=[dict(p=[302.6, 2.6, -2.6], i=5, d=7, c="#ffdca0")])
# 15 · le abren la puerta y le devuelven el cinturón
C = ([292.6, 1.25, -13.0], [300.6, 2.15, -14.45], 55, 3)
E("15_le_piden_perdon", C, 10.5, "LE PIDEN PERDÓN", [PH("br", [299.6, -14.15], "k_contento", M("br", -.12, .70, "L", front=1), M("br", .44, 1.30, "R", front=1)), PH("al", [298.7, -15.12], "k_preocupado", M("al", -.14, .98, "L", front=1), M("al", .30, 1.0, "R", front=1), oR=dict(k="cojin102", s=1.25), sinhat=1, lean=6, look=[.5, .3]), PH("gf", [298.7, -13.25], "k_chulo", M("gf", -.16, .98, "L", front=1), M("gf", -.02, .72, "R", front=1), oL=dict(k="escoba102", s=1.0, r=14), look=[-.4, .5])], raya=304.35, puertaC=128, farol=dict(ver=0), luzD=[-.6, .62, .35])
# 16 · el abrazo
C = ([-60.2, 1.35, .7], [-60.5, 1.42, -4.2], 52, 0); a, z = [-60.98, -3.95], [-60.24, -4.05]
E("16_juntos_en_casa", C, 18.4, "LOS DOS HERMANOS", [PH("br", z, "k_contento", M("br", -.62, 1.12, "L", front=1), M("br", .14, .72, "R", front=1), lean=-7, id="br"), PH("hm", a, "k_contento", M("hm", .22, 1.02, "L", front=1), M("hm", .60, 1.18, "R", front=1), lean=7)], raya=304.35, puertaH=78, farol=dict(ver=0))
# 17 · ni un plato
C = ([-60.35, 1.50, 2.6], [-60.22, 1.62, -3.5], 62, 3); f = [-61.50, .30, -2.72]
E("17_ni_un_plato", C, 20.2, "NI UN PLATO", [PH("br", f, "k_contento", M("br", -.34, 1.30, "L"), M("br", .34, 1.30, "R"), legIK=dict(hip=[0, 250], L=[-10, -330], R=[70, -360], rotL=-20, rotR=20, kneeOut=.5), lean=-4, dentro=1, libre=[[-61.50, .8, -1.75, .32]]), PH("hm", [-58.72, -3.62], "k_rabia", M("hm", -.26, 1.12, "L", front=1), M("hm", .26, 1.10, "R", front=1), oL=dict(k="plato102", s=1.3), oR=dict(k="estropajo102", s=1.0), look=[-.8, 0], dentro=1)], raya=304.35, puertaH=0, farol=dict(ver=0))
# 18 · hacia el otro lado: el cuerpo y el poste, volcados a la IZQUIERDA
C = ([.04, .22, 4.95], [.05, 1.76, 0], 64, 4); f = [-.62, .02, -.10]; sp = [.05, -.34, 0]; rz = .30; at = lambda d: [sp[0] - math.sin(rz) * d, sp[1] + math.cos(rz) * d, .12]
E("18_hacia_el_otro_lado", C, 23.5, "HACIA EL OTRO LADO", [dormido(C), PH("hm", f, "k_esfuerzo", mano(C, "hm", f, at(1.45), "L", -24, front=1), mano(C, "hm", f, at(1.85), "R", -24, front=1), lean=-24, contra=.35, legIK=dict(hip=[-60, 60], L=[-250, 0], R=[190, 0], rotL=0, rotR=0, kneeOut=.3), zBias=0, libre=[at(1.45) + [.12], at(1.85) + [.12]])],
  raya=0, ini=0, suelto=dict(p=sp, r=[0, 0, rz]), agujeros=[[0, 0, 1.0]], silla=SG, farol=dict(p=[.75, 0, .9]), luna=[.06, .42, -1, 2.4], obj3=terr([.1, .05, .1], 9, .6, 3, s=.8))

# ================= PLANOS NUEVOS DEL GUION v2 (27-12-2026): frases 10, 11, 13 y 14. Van tal cual: `mejora` no los toca (sus prefijos no están en las tablas) =================
# 10 · «Pero… ¿para qué?»: por la senda del trigo (z=2.2), con el poste al hombro; al fondo, delante de la luna, la cárcel
def al_hombro(f, an=.86, sube=1.40, atras=.06):   # poste al hombro mirando a +x: punta de abajo a la izquierda; q(k) = punto a k metros de la punta
    d = [math.sin(an), math.cos(an)]; tip = [f[0] + atras, sube - d[1] * 1.55, f[1] + .10 - d[0] * 1.55]; return dict(p=tip, r=[an, 0, 0], ata=0), (lambda k: [tip[0] - .14, tip[1] + d[1] * k, tip[2] + d[0] * k])
C = ([206.2, 1.18, 1.95], [210.0, 1.42, 1.66], 50, -3); f = [210.15, 2.06]; pt_, q = al_hombro(f); LN = [1, .16, -.135, 2.3]
E("10b_para_que", C, 23.5, "¿PARA QUÉ?", [PH("hm", f, "k_pillo", M("hm", -.40, .74, "L"), mano(C, "hm", f, q(2.0), "R", 4, front=1), lean=4, look=[-.3, .1], n=dict(bend=30, tilt=-8), legIK=dict(hip=[0, 10], L=[-90, 0], R=[100, 0], rotL=0, rotR=0, kneeOut=.4), zBias=0, libre=[q(2.0) + [.13]])],
  raya=199, suelto=pt_, agujeros=[], farol=dict(ver=0, i=0), luna=LN, somR=34, luces=[dict(p=[207.9, 2.3, 3.4], i=4, d=6, c="#a8ccff")])
C2 = ([206.2, 1.18, 1.95], [210.0, 1.44, 1.66], 50, 2); f = [211.7, 2.16]; pt_, q = al_hombro(f, atras=-.30)
E("10c_se_aleja", C2, 23.5, "PERO…", [PH("hm", f, "k_chulo", M("hm", -.40, .74, "L"), mano(C2, "hm", f, q(2.0), "R", 3, front=1), nuca=1, lean=3, legIK=dict(hip=[0, 10], L=[-60, -14], R=[80, 0], rotL=0, rotR=0, kneeOut=.4), zBias=0, libre=[q(2.0) + [.13]])],
  raya=199, suelto=pt_, agujeros=[], farol=dict(ver=0, i=0), luna=LN, somR=34)
# 11 · la raya se traga la cárcel (MOMENTO ESPECIAL 2): misma cámara de principio a fin, solo cambia `traga`
C11 = ([266, 33, 58], [316.3, 6.5, -16], 57, 0)
for n_, tr, sb_ in (("11b0", 0, "LA RAYA"), ("11b3", .3, "SE TRAGA"), ("11b6", .6, "SE TRAGA UNA CÁRCEL"), ("11b8", .945, "UNA CÁRCEL"), ("11b9", 1, "UNA CÁRCEL")):
    E(n_ + "_traga_%03d" % round(tr * 100), C11, 23.0, sb_, [], raya=286, traga=tr, gorda=2.6, gordaP=1.5, brilloR=.45, somR=75, niebla=2.4, farol=dict(ver=0, i=0), luna=[.66, .03, -1, 1.8], rastro=[200, 298], hemiI=1.25, luzD=[-.75, .62, .45],
      luces=[dict(p=[295.5, 3.4, -14.3], i=14, d=16, c="#ffc070"), dict(p=[318, 3, 2.5], i=12, d=16, c="#ffc070")], obj3=[dict(k="polvo", p=[300 + 34 * H_(i, 5), 1.9 + .8 * H_(i, 7), 1.6 + 1.6 * H_(i, 6)] if i % 2 else [297.6 - H_(i, 5), 1.9 + .8 * H_(i, 7), -30 + 31 * H_(i, 6)], s=3.6 + 1.8 * H_(i, 7), o=.42, c="#a9a0cc") for i in range(44)] if tr == .945 else [])
# 13 · fuera, delante de la puerta grande, el hermano lo espera apoyado en el poste; lo ve; se abrazan
C = ([291.75, 1.25, -14.30], [299.0, 1.70, -14.86], 50, 2); PC = [297.0, -.42, -15.83]; f = [296.75, -15.16]; g = [297.35, -13.98]
E("13b_lo_espera", C, 16.6, "ES SU HERMANO", [PH("br", g, "k_sorpresa", M("br", -.40, 1.24, "L"), M("br", .20, .98, "R", front=1), lean=-5, look=[-.7, .1], n=dict(bend=-40)), PH("hm", f, "k_contento", mano(C, "hm", f, [PC[0] - .14, 1.50, PC[2] + .03], "L", -9, front=1), M("hm", .22, .78, "R", front=1), lean=-9, look=[.5, 0], n=dict(bend=-10, tilt=5), libre=[[PC[0] - .14, 1.50, PC[2] + .03, .13]])],
  raya=337, puertaC=128, suelto=dict(p=PC, r=[-.03, 0, 0], ata=0), farol=dict(ver=0), agujeros=[])
C = ([292.0, 1.32, -14.44], [299.0, 1.88, -15.0], 47, -2); f = [297.02, -14.98]; g = [297.10, -14.14]
E("13c_abrazo", C, 16.8, "SU HERMANO", [PH("br", g, "k_llanto", M("br", -.95, 1.16, "L", front=1), M("br", -.06, .86, "R", front=1), lean=-7, n=dict(bend=-20, tilt=-8)), PH("hm", f, "k_contento", M("hm", .60, .84, "L", front=1), M("hm", .95, 1.06, "R", front=1), lean=7, n=dict(bend=20, tilt=8))],
  raya=337, puertaC=128, suelto=dict(p=PC, r=[-.03, 0, 0], ata=0), farol=dict(ver=0), agujeros=[])
# 14 · la cárcel entera, ya al otro lado
C14 = ([293, 18.5, 75], [320.0, 1.0, -14], 55, 0); G14 = 1.4   # los hermanos, un 40 % más grandes aquí: a esa distancia no hay con qué compararlos
E("14b_saco_la_carcel", C14, 17.6, "SACÓ LA CÁRCEL DEL PAÍS", [PH("br", [305.0, 42.6], "k_contento", M("br", -.30, .80, "L"), M("br", .44, 1.45, "R"), H=MD["br"][0] * G14), PH("hm", [303.8, 42.7], "k_contento", M("hm", -.42, 1.40, "L"), M("hm", .72, 1.08, "R", front=1), H=MD["hm"][0] * G14)], raya=337, gorda=2.0, gordaP=1.25, somR=75, niebla=2, farol=dict(ver=0), rastro=[60, 299])

# posturas para los personajes nuevos (PJN=1): (escena, quién) → cambios; n = {bend, tilt, yaw…}
PO = {
 ("02_quien_mide_un_pais", "gf"): dict(lean=-6, face="k_susto", n=dict(bend=-30)), ("03_vaca_pasaporte", "gf"): dict(lean=-7, n=dict(bend=-60, tilt=-10)),
 ("05_el_banio_en_el_otro", "gd"): dict(lean=-5), ("06_que_me_hago_pis", "pa"): dict(lean=9, n=dict(bend=60)), ("06_que_me_hago_pis", "gd"): dict(lean=-5, n=dict(bend=-50, tilt=-8)),
 ("07_el_pais_camina", "ge"): dict(lean=9, n=dict(tilt=14)), ("07_el_pais_camina", "gf"): dict(pose=dict(L=M("gf", -.30, .92, "L"), R=M("gf", .50, 1.10, "R", front=1)), n=dict(bend=50, tilt=8)),
 ("08_da_igual", "hm"): dict(n=dict(bend=40, tilt=-8)), ("09_se_sienta_encima", "hm"): dict(foot=[98.98, -.80], lean=5, n=dict(bend=10, tilt=8)), ("09_se_sienta_encima", "gd"): dict(lean=4, look=[.1, .1]),
 ("10_en_el_extranjero", "pz"): dict(foot=[98.98, -.20], lean=4, n=dict(bend=30, tilt=6)), ("10_en_el_extranjero", "gd"): dict(lean=3, look=[.5, .4], n=dict(tilt=6)),
 ("11_robar_un_metro", "gf"): dict(foot=[100.02, -.55], lean=-3, n=dict(bend=30, tilt=9)), ("11_robar_un_metro", "ge"): dict(face="k_duda", lean=-3, look=[-.6, .3]), ("11_robar_un_metro", "gd"): dict(foot=[102.16, -.70], lean=0, n=dict(tilt=-7)),
 ("12b_su_hermano", "br"): dict(n=dict(tilt=-9, bend=-30)), ("14_no_ha_hecho_nada", "br"): dict(lean=-4, n=dict(bend=-50, tilt=9)), ("13_en_otro_pais", "br"): dict(lean=6, face="k_susto"),
 ("15_le_piden_perdon", "al"): dict(lean=12, n=dict(bend=90, tilt=6)), ("15_le_piden_perdon", "gf"): dict(foot=[298.7, -13.05], look=[-.7, .3], pose=dict(L=M("gf", .30, .95, "L", front=1), R=M("gf", .34, .70, "R", front=1)), oL=dict(k="escoba102", s=.95, r=0, y=60)), ("16_juntos_en_casa", "hm"): dict(foot=[-61.06, -3.95], lean=5, n=dict(bend=10, tilt=9)), ("16_juntos_en_casa", "br"): dict(foot=[-60.12, -4.05], lean=-6, n=dict(bend=-10, tilt=-9)),
 ("17_ni_un_plato", "hm"): dict(lean=-7, n=dict(bend=-70)), ("17_ni_un_plato", "br"): dict(face="k_carcajada"),
 ("g2_poste_al_hombro", "hm"): dict(n=dict(bend=40, tilt=-10)), ("g3_ola", "hm"): dict(n=dict(bend=-40, tilt=-10)), ("g5_un_metro", "hm"): dict(n=dict(tilt=-12)) }
# 26-12-2026 · mega revisión: más cerca (fov × k), caras nuevas, luz de ventana y sombras (solo con PJN=1)
CERCA = {"02": .93, "03": .94, "04": .94, "05": .92, "06": .99, "07": .92, "08": .88, "09": .96, "10": .96, "11": .92, "13": .86, "15": .80, "16": .84, "17": .88, "g2": .92, "g3": .90, "g5": 1.0}
MIRA = {"02": [.02, 1.40, 0], "04": [28.98, 1.42, -3.0], "05": [31.32, 1.62, -2.6], "07": [44.95, 1.36, -1.8], "09": [99.86, 1.32, 0], "10": [99.86, 1.34, 0], "17": [-60.42, 1.50, -3.5], "15": [300.6, 2.20, -14.35]}
SITIO = {"04": [29.25, 1.15, 1.9], "05": [31.30, 1.35, 4.9]}   # cámara más metida (solo escenas sin manos agarradas a algo)
PIES = {("04", "ni"): [27.66, -3.62], ("04", "pa"): [28.54, -3.72], ("02", "gf"): [-.30, .05], ("03", "gf"): [8.42, .62], ("05", "pa"): [30.92, -1.40], ("05", "gd"): [32.86, -1.60], ("07", "ge"): [45.30, -2.55], ("07", "gf"): [44.22, -2.15], ("10", "pz"): [99.10, -.24], ("11", "gf"): [100.16, -.62], ("11", "gd"): [101.94, -.86], ("14", "br"): [303.42, .04, -4.0], ("15", "al"): [298.8, -14.92], ("15", "gf"): [298.8, -13.22], ("17", "hm"): [-59.72, -3.30]}
CARA = {("03", "gf"): "k_pillo", ("04", "pa"): "k_susto", ("04", "ma"): "k_sorpresa", ("06", "pa"): "k_panico", ("06", "gd"): "k_aburrido", ("07", "gf"): "k_panico", ("08", "hm"): "k_pillo", ("09", "hm"): "k_sospecha", ("10", "gd"): "k_orgullo", ("10", "pz"): "k_rabia", ("11", "gd"): "k_ido",
        ("12", "br"): "k_llanto", ("12b", "br"): "k_pucheros", ("13", "br"): "k_susto", ("14", "br"): "k_pillo", ("15", "al"): "k_pucheros", ("15", "br"): "k_contento", ("15", "gf"): "k_guinio", ("16", "br"): "k_llanto", ("17", "hm"): "k_hierve", ("g2", "hm"): "k_pillo", ("g3", "hm"): "k_guinio", ("g5", "hm"): "k_chulo", ("05", "gd"): "k_orgullo", ("05", "pa"): "k_miedo"}
V_CEL = dict(t="ventana", q=[[301.36, 2.75, -4.95], [301.36, 2.75, -3.55], [301.36, 1.45, -3.55], [301.36, 1.45, -4.95]], n=4, d=[1, -.80, .10], y=.09)
V_CASA = dict(t="ventana", q=[[27.35, 2.86, -5.0], [28.65, 2.86, -5.0], [28.65, 1.72, -5.0], [27.35, 1.72, -5.0]], n=2, m=2, d=[.42, -.62, 1], y=.37, col="#ffd890")
V_HER = dict(t="ventana", q=[[-58.3, 2.75, -5.0], [-56.7, 2.75, -5.0], [-56.7, 1.55, -5.0], [-58.3, 1.55, -5.0]], n=2, m=2, d=[-.62, -.62, 1], y=.31, col="#ffd890")
LUZ = {"13": [V_CEL], "14": [V_CEL], "04": [V_CASA], "16": [V_HER], "17": [dict(V_HER, col="#ffb0d0", a2=.5)]}
PARED = {("14", "br"): [150, -20, 1.08, .34], ("13", "br"): [120, -10, 1.10, .34], ("16", "br"): [90, -10, 1.06, .28], ("16", "hm"): [90, -10, 1.06, .28], ("17", "hm"): [60, -6, 1.05, .30], ("06", "gd"): [70, -8, 1.05, .30], ("06", "pa"): [70, -8, 1.05, .30], ("07", "ge"): [90, -30, 1.10, .34], ("07", "gf"): [-90, -30, 1.10, .34]}
MEDIA = {("09", "hm"): [-.02, -20, 1]}
# v6 · interiores en esquina: cámara girada 20–30° (solo escenas sin manos agarradas a algo): sitio, mirada, campo
ESQUINA = {"04": ([31.95, 1.32, 1.65], [28.98, 1.42, -3.35], 54), "05": ([33.05, 1.45, 4.6], [31.36, 1.60, -2.4], 54), "06": ([33.0, 1.42, 2.25], [31.66, 1.42, -1.3], 53),
  "07": ([46.2, 1.98, 1.85], [45.0, 1.42, -2.1], 55), "13": ([305.2, 1.42, .25], [302.55, 1.44, -4.75], 50), "14": ([305.3, 1.30, -.35], [303.45, 1.36, -5.1], 51),
  "15": ([292.3, 1.30, -11.95], [299.9, 2.25, -14.12], 49), "16": ([-58.5, 1.40, .55], [-60.72, 1.42, -4.4], 44), "17": ([-57.85, 1.50, 3.1], [-60.48, 1.42, -3.4], 49)}
ACERCA = {"04": (.18, .90), "05": (.12, .97), "13": (.10, .95), "15": (.08, .93), "17": (.08, .95)}
MIRA_X = {"03": -.06, "05": .34, "17": -.42}   # la mirada, a un lado, para que entren todos
import os
def mejora(s_):
    n = s_["name"].split("_")[0]; s_["fov"] = round(s_["fov"] * CERCA.get(n, 1), 2); s_["l"] = MIRA.get(n, s_["l"]); s_["p"] = SITIO.get(n, s_["p"])
    if n in ESQUINA: s_["p"], s_["l"], s_["fov"] = ESQUINA[n]
    if n in MIRA_X: s_["l"] = [round(s_["l"][0] + MIRA_X[n], 3)] + list(s_["l"][1:])
    if n in ACERCA: t, f_ = ACERCA[n]; s_["p"] = [round(a + (b - a) * t, 3) for a, b in zip(s_["p"], s_["l"])]; s_["fov"] = round(s_["fov"] * f_, 2)
    for c in s_["chars"]:
        if "svgx" in c or c.get("dormido"): continue
        c.update(PO.get((s_["name"], c["who"]), {})); k = (n, c["who"]); c["face"] = CARA.get(k, c["face"])
        if k in PIES: c["foot"] = PIES[k]
        if k in PARED: c["pared"] = PARED[k]
        if k in MEDIA: c["media"] = MEDIA[k]
    if n in ("13", "14"): s_["luces"] = [dict(p=[303.2, 2.5, -2.4], i=13, d=9, c="#fff0c8")]; s_["hemiI"] = 1.35; s_["luzD"] = [-.75, .50, .30]
    if n == "04": s_["hide"] = ["puertaC", "hojaC"]
    if n in LUZ: s_["bgfx"] = LUZ[n]; s_["fx"] = (s_.get("fx") or []) + [dict(f, solo="haz", a1=.055) for f in LUZ[n]]
if os.environ.get("PJN"): [mejora(s_) for s_ in S]
if __name__ == "__main__": print(json.dumps(S))
