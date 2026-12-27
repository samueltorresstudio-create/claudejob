# boc105.py — BOCETOS del 105 (La raya amarilla): python3 boc105.py > stb.json; se pintan con boc.sh TALLER [nombres]. Los números son los del plano a plano (01–23); 20b es el recuerdo que va dentro del espejo de 20 (lo pega pega20.py).
import json, math, random, sys
pi = math.pi; rad = math.radians
def H_(i, s=0): return random.Random(i * 7919 + s * 104729).random()
#      alto H, h del cuerpo, pierna  (igual que CAST82 en chars105_2d.js) + leg, alto del torso y ancho de cabeza de pjn.js (para saber dónde cae la cabeza)
MD = dict(pi=(1.56, 850, 760), mu=(1.56, 850, 680), gg=(1.60, 860, 720), gl=(1.58, 860, 900), gr=(1.60, 850, 720), po=(1.58, 850, 750), fu=(1.16, 520, 420), se=(1.60, 850, 670), no=(1.62, 850, 760), mo=(1.60, 850, 730), me=(1.60, 850, 740), ba=(1.60, 850, 700)); MD['in'] = (1.56, 880, 740)
LEG = dict(pi=(850, 850, .96), mu=(720, 850, 1.03), gg=(780, 860, .98), gl=(1000, 860, .88), gr=(790, 850, 1.02), po=(830, 850, .97), fu=(420, 470, 1.04), se=(720, 850, .98), no=(840, 850, .93), mo=(800, 850, .96), me=(810, 850, 1.0), ba=(770, 850, .95)); LEG['in'] = (820, 880, .92)
def suelo(x, z):
    if 33.2 < x < 39.9 and -10.9 < z < -4.1: return .05
    if 17 < x < 33.2 and z < -3.5: return .02
    if 0 <= z <= 7.55: return 0.
    if abs(x) < 7.6 and z < -3.05: return .80 if z < -4.35 else .64 if z < -3.9 else .48 if z < -3.5 else .32
    return .16
def cam_(p, l, fov, roll=0):
    f = [l[i] - p[i] for i in range(3)]; n = math.sqrt(sum(v * v for v in f)); f = [v / n for v in f]
    r = [-f[2], 0, f[0]]; n = math.hypot(r[0], r[2]); r = [v / n for v in r]; u = [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0]]
    c, s = math.cos(rad(roll)), math.sin(rad(roll)); return p, f, [r[i] * c + u[i] * s for i in range(3)], [u[i] * c - r[i] * s for i in range(3)], 960 / math.tan(rad(fov) / 2)
def pr(C, q):
    p, f, r, u, k = cam_(*C); d = [q[i] - p[i] for i in range(3)]; z = sum(d[i] * f[i] for i in range(3)); return 540 + k * sum(d[i] * r[i] for i in range(3)) / z, 960 - k * sum(d[i] * u[i] for i in range(3)) / z, z
F = lambda x, y, **k: dict(d=[round(x, 1), round(y, 1)], hand="fist", **k)
def P3(foot): return foot if len(foot) == 3 else [foot[0], suelo(*foot), foot[1]]
def mano(C, who, foot, q, lado, lean=0, hip=(0, 0), **k):   # la mano cae EXACTAMENTE en el punto q del mundo
    H, h, pi_ = MD[who]; ft = P3(foot); a = pr(C, ft); b = pr(C, [ft[0], ft[1] + 1, ft[2]]); S = math.hypot(b[0] - a[0], b[1] - a[1]) * H / 1700; t = pr(C, q); _, _, r, u, _ = cam_(*C); g = math.degrees(math.atan2(r[1], u[1]))
    dx, dy = t[0] - a[0], t[1] - a[1]; c, s = math.cos(-rad(g)), math.sin(-rad(g)); X, Y = (dx * c - dy * s) / S, (dx * s + dy * c) / S
    X += 595 - hip[0]; Y += 2100 - hip[1]; py = 2220 - pi_; c, s = math.cos(-rad(lean)), math.sin(-rad(lean)); x, y = X - 595, Y - py; X, Y = 595 + x * c - y * s, py + x * s + y * c
    a_, b_ = 2294 - h - pi_, 2304 - h - pi_; k.setdefault("front", 1); return F(305 - X, Y - a_, **k) if lado == "L" else F(X - 888, Y - b_, **k)
def M(who, dx, dy, lado, **k):   # mano a dx metros a la derecha y dy de alto respecto a los pies
    H, h, pi_ = MD[who]; s = 1700 / H; X = 595 + dx * s; Y = 2100 - dy * s; return F(305 - X, Y - (2294 - h - pi_), **k) if lado == "L" else F(X - 888, Y - (2304 - h - pi_), **k)
def PH(who, foot, face, L, R, **k):
    d = dict(who=who, id=k.pop("id", who), foot=foot, face=face, pose=dict(L=L, R=R)); d.update(k); d.setdefault("zBias", .30); d.setdefault("H", MD[who][0]); return d
def en(C, X, D):   # pies en el suelo: a D metros de la cámara (en horizontal) y con la cabeza hacia el píxel X
    p, f, r, u, k = cam_(*C); n = math.hypot(f[0], f[2]); q = (X - 540) / k * D; return [round(p[0] + f[0] / n * D + r[0] * q, 3), round(p[2] + f[2] / n * D + r[2] * q, 3)]
def rayaX(x): return (12.59 + 3.76 - x) / 23.8   # avance de la raya para que la punta esté en esa x (lado de la cámara)
def girar(v, r):   # Euler XYZ de three.js
    x, y, z = v; a, b, c = r; x, y = x * math.cos(c) - y * math.sin(c), x * math.sin(c) + y * math.cos(c); x, z = x * math.cos(b) + z * math.sin(b), -x * math.sin(b) + z * math.cos(b); return [x, y * math.cos(a) - z * math.sin(a), y * math.sin(a) + z * math.cos(a)]
MAN = dict(luzD=[.42, .88, .36])   # sol alto de la mañana: el furgón y la acera del banco quedan al sol
OFI = dict(hemiI=1.35, vin=.55)
def quieto(who, a=.34, y=.76): return M(who, -a, y, "L"), M(who, a, y, "R")
def cabeza(C, c):   # centro y ancho de la cabeza en pantalla (tanto por ciento del cuadro)
    w = c["who"]; H = c["H"]; ft = P3(c["foot"]); lg, tor, sx = LEG[w]; hy = c.get("legIK", {}).get("hip", [0, 0])[1]; lg = lg if hy < 20 else MD[w][2] + (LEG[w][0] - MD[w][2]) * (1 - min(1, hy / 250)) - hy
    y = (lg + tor + 280) / 1700 * H; le = rad(c.get("lean", 0)); _, _, r, u, k = cam_(*C); q = [ft[i] + r[i] * math.sin(le) * (tor + 280) / 1700 * H + (y if i == 1 else 0) for i in range(3)]; X, Y, z = pr(C, q); return X, Y, 750 * sx / 1700 * H * k / z / 1080 * 100
AGA = dict(hip=[0, 330], L=[-150, 0], R=[150, 0], rotL=-10, rotR=10, kneeOut=.9)
S = []
def E(name, C, hora, sub, chars, **k):
    p, l, fov = C[:3]; S.append(dict(name=name, p=p, l=l, fov=fov, roll=C[3] if len(C) > 3 else 0, hora=hora, sub=sub, chars=chars, t=k.pop("t", 2.0), **k))
    print(name, '  '.join('%s %.0f%% (%d,%d)' % (c["who"], *(lambda a: (a[2], a[0], a[1]))(cabeza(C, c))) for c in chars if "svgx" not in c), file=sys.stderr)
O = lambda k, s=1, r=0, **x: dict(k=k + "105", s=s, r=r, **x)
def gotas(p, n, r, sd, k="gotaY", s=1., up=1.):
    o = []
    for i in range(n):
        a = H_(i, sd) * 2 * pi; q = .3 + .7 * H_(i, sd + 1); o.append(dict(k=k, p=[round(p[0] + math.cos(a) * r * q, 3), round(max(.05, p[1] + up * (.1 + .9 * H_(i, sd + 2)) * r), 3), round(p[2] + math.sin(a) * r * q, 3)], s=round(s * (.5 + .9 * H_(i, sd + 3)), 2), r=[H_(i, sd + 4) * 6, H_(i, sd + 5) * 6, H_(i, sd + 6) * 3]))
    return o
polvo = lambda L, c="#cfc6d4", o=.6: [dict(k="polvo", p=q[:3], s=q[3], o=o, c=c) for q in L]
FD = dict(p=[26, .02, -9.6], ry=-pi / 2)
# marco del furgón: lleva un punto pensado para el furgón aparcado en el banco ([0,0,1.75], ry 0) al sitio donde esté
def marco(P, ry):
    c, s = math.cos(ry), math.sin(ry); return lambda q: [round(P[0] + q[0] * c + (q[-1] - 1.75) * s, 3)] + ([q[1]] if len(q) == 3 else []) + [round(P[2] - q[0] * s + (q[-1] - 1.75) * c, 3)]
# ---------------- 01 y 23: el mismo encuadre ----------------
def gancho(T):
    return (T([-1.05, .42, 5.95]), T([-.55, .62, 3.2]), 72, 3)
BR = [.30, .0, .42]
def agachado(C, who, cara, tip, ry=0, S_=1.75, X=705, D=2.62, **k):   # en cuclillas detrás de la raya, con la brocha gigante de verdad (3D) entre él y la lente
    f = en(C, X, D); r = [BR[0], ry, BR[2]]; m = girar([0, .52 * S_, 0], r); q = [tip[i] + m[i] for i in range(3)]
    return PH(who, f, cara, k.pop("L", mano(C, who, f, q, "L", -5, (0, 330), front=1)), k.pop("R", M(who, .34, .62, "R", front=1)), lean=-5, look=[-.5, -.5], legIK=AGA, **k), dict(p=tip, r=r, s=S_)
C = gancho(lambda q: q); ch, b = agachado(C, "pi", "k_chulo", [-.92, .02, 4.22])
E("01_F0", C, 9.5, "PINTÓ UNA RAYA", [ch], raya=rayaX(-.92), brocha=b, cubo=dict(p=[-1.55, 0, 4.72], s=.95, ry=.4), obj3=gotas([-1.1, .0, 4.6], 6, .30, 3, s=.36, up=.5), **MAN)
C = ([-8.6, 7.6, 9.6], [-.2, .9, 1.3], 56, 0)
E("02_raya_cerrada", C, 9.6, "ALREDEDOR DE UN FURGÓN BLINDADO", [PH("pi", [-4.9, 4.6], "k_chulo", M("pi", -.44, .62, "L"), M("pi", .3, .78, "R"), oL=O("brocha", 1.0, 8, goteo=1)), PH("se", [-6.2, -1.3], "k_sospecha", M("se", -.1, .95, "L", front=1), M("se", .3, .72, "R"), oL=O("bolso", .72)), PH("no", [5.2, -2.0], "k_preocupado", M("no", -.3, .8, "L"), M("no", .15, .98, "R", front=1), oR=O("ramo", .7)), PH("mo", [6.7, 3.0], "k_aburrido", *quieto("mo")), PH("gg", [-.75, -4.7], "k_contento", *quieto("gg")), PH("gl", [.85, -4.75], "k_deadpan", *quieto("gl"))], raya=1, cubo=dict(p=[-5.6, 0, 4.0]), pedestal=1)
C = ([-3.75, 1.45, 7.0], [-2.1, 1.62, 3.0], 52, 2); f = [-2.95, 4.75]
E("03_llama", C, 9.8, "Y LLAMÓ A LA GRÚA", [PH("pi", f, "k_chulo", M("pi", -.42, 1.12, "L", front=1), M("pi", .34, .74, "R"), tel=1, look=[.4, .2], head=[0, 0, 7], oL=O("brocha", .95, 10, goteo=1))], raya=1, cubo=dict(p=[-2.1, 0, 4.7]))
# ---------------- BANCO ----------------
C = ([.35, 1.95, -.85], [.10, 2.42, -5], 54, 0); fg, fl = [-.80, -4.75], [1.0, -4.85]
E("04_dos_minutos", C, 9.9, "SON DOS MINUTOS", [PH("gg", fg, "k_contento", M("gg", -.40, .82, "L"), M("gg", .02, 1.50, "R", front=1), look=[.3, .1], oR=O("dos", 1.05, 0)), PH("gl", fl, "k_deadpan", mano(C, "gl", fl, [.42, 2.16, -4.45], "L", 0), M("gl", .30, .86, "R"), oL=O("boli", .9), look=[-.4, -.5])], pedestal=[.08, .80, -4.62])
# ---------------- EL MUNICIPAL ----------------
C = ([.05, .50, 7.0], [.30, 1.30, 3.0], 60, -3); f = [.05, 4.22]
E("05_pisa", C, 10.1, "SI HAY RAYA, HAY MULTA", [PH("mu", f, "k_sospecha", M("mu", -.60, 1.02, "L", front=1), M("mu", .46, .92, "R", front=1), lean=26, look=[.5, -1], legIK=dict(hip=[-90, 70], L=[-100, 0], R=[120, 0]), botas=["#ffc800", "#ffc800"], oL=O("taco", .72), oR=O("boli", .8))], raya=1, huellas=[[-.75, 4.95, -1.35], [-1.35, 4.60, -1.35], [-1.95, 5.02, -1.3], [-2.55, 4.68, -1.35], [-3.2, 5.1, -1.3]], obj3=gotas([-.1, .0, 4.45], 11, .75, 8, s=.5, up=.5), **MAN)
C = ([-.35, 1.62, 7.45], [.10, 1.66, 3], 58, 0); f = en(C, 285, 2.75); fm = en(C, 815, 3.15)
E("06_levanta_la_mano", C, 10.2, "LEVANTA LA MANO", [PH("pi", f, "k_deadpan", M("pi", -.30, .72, "L"), M("pi", .47, 1.92, "R", front=1), look=[.6, 0], oR=O("brocha", 1.0, 180, arriba=1)), PH("mu", fm, "k_sorpresa", M("mu", -.30, 1.05, "L", front=1), M("mu", .42, .82, "R"), look=[-.8, .1], oL=O("multa", .66, -6)), PH("se", [-1.62, -1.6], "k_orgullo", M("se", -.1, .95, "L", front=1), M("se", .3, .72, "R"), oL=O("bolso", .72)), PH("no", [1.95, -1.9], "k_orgullo", M("no", -.3, .8, "L"), M("no", .15, .98, "R", front=1), oR=O("ramo", .7))], raya=1, furgon=dict(p=[0, 0, 1.75]), **MAN)
C = ([-.9, 1.62, 7.3], [-1.0, 1.60, 3], 50, 0); f = [-.75, 5.2]; fs = [-1.80, 4.35]
E("07_guarda_multa", C, 10.3, "LEVANTA LA MANO", [PH("pi", f, "k_orgullo", M("pi", -.40, .80, "L"), M("pi", .14, 1.12, "R", front=1), look=[.2, -.5], oR=O("multaD", .66)), PH("se", fs, "k_sospecha", M("se", -.16, .98, "L", front=1), M("se", .3, .72, "R"), look=[.7, 0], oL=O("bolso", .72))], raya=1, cubo=dict(p=[.45, 0, 5.0]), brocha=dict(p=[.40, .30, 5.02], r=[0, .2, .35]))
# ---------------- EL TIRÓN ----------------
C = ([-6.9, 1.15, 8.0], [1.85, 1.95, 1.5], 68, -3); fg = dict(p=[.6, 0, 1.75], morro=21, porton=.75, giroR=.12); gr = dict(p=[7.55, 0, 1.75], pata=25, brazo=49, engancha=1, giro=1.0)
E("08_tiron", C, 10.6, "LA GRÚA SE LO LLEVA", [], raya=1, furgon=fg, grua=gr, hide=['casasS'],
  obj3=polvo([[5.9, .3, 3.2, 1.7], [6.8, .3, 3.0, 1.4], [-2.2, .3, 3.3, 1.3], [-3.0, .3, 3.0, 1.5]]) + gotas([6.1, .1, 3.0], 22, 1.3, 4, "chispa", 1.6, 1.0) + gotas([-3.9, 1.0, 2.9], 24, 1.7, 12, "billete", 1.4, 1.3), **MAN)
# ---------------- EL RECTÁNGULO ----------------
C = ([-5.6, 3.1, 6.9], [-1.0, .72, 1.1], 62, 0); fg, fl = en(C, 320, 4.25), en(C, 760, 4.55)
E("09_rectangulo", C, 10.8, "UN RECTÁNGULO AMARILLO", [PH("gg", fg, "k_susto", M("gg", -.52, 1.22, "L", front=1), M("gg", .50, 1.18, "R", front=1), look=[.5, -.6]), PH("gl", fl, "k_sorpresa", M("gl", -.36, .92, "L", front=1), M("gl", .36, .92, "R", front=1), look=[-.5, -.8], gafas=96)], raya=1, furgon=dict(ver=0), huellas=[[-3.4, 4.7, -1.2], [-4.0, 5.1, -1.2]], **MAN)
C = ([.4, 1.72, 6.6], [.15, 1.50, 2], 54, 0); fi, fg = [.85, 4.6], [-1.0, 3.1]
E("10_aqui_no", C, 11.0, "AQUÍ NO SE PUEDE APARCAR", [PH("in", fi, "k_deadpan", M("in", -.18, 1.10, "L", front=1), M("in", .24, 1.12, "R", front=1), look=[-.6, -.9], oL=O("libreta", .70), oR=O("lapiz", .7)), PH("gg", fg, "k_miedo", M("gg", -.40, .80, "L"), M("gg", .42, .70, "R", front=1), look=[.6, .1], legIK=dict(hip=[0, 40], L=[40, 0], R=[-40, 0], kneeOut=-.4))], raya=1, furgon=dict(ver=0))
# ---------------- CIELO Y DEPÓSITO ----------------
E("11_helicopteros", ([26.6, 9.4, 12.6], [25.2, 8.4, -9], 66, 0), 20.0, "TRES HELICÓPTEROS", [], furgon=FD, helis=[dict(p=[21.6, 15.4, -8], ry=-.6, foco=[17.5, 8.6, -27], rad=2.0, s=1.15), dict(p=[28.6, 17.8, -13], ry=.35, foco=[35.5, 9.5, -27], rad=2.0, s=1.15), dict(p=[25.2, 12.6, -11], ry=2.7, foco=[21.4, .2, -14.6], rad=2.3)])
C = ([25.75, 1.62, 3.4], [25.9, 1.85, -6], 60, 0); f = [24.62, -.75]
E("12_su_deposito", C, 17.0, "EN SU PROPIO DEPÓSITO", [PH("po", f, "k_deadpan", M("po", -.38, 1.72, "L", front=1), M("po", .38, 1.72, "R", front=1), prism=1, look=[-.2, .2])], furgon=FD)
# ---------------- LA OFICINA ----------------
FU = [36.3, .99, -9.80]
def cola(C, cp="k_deadpan", cs="k_sospecha", **k):
    a = lambda X, D: en(C, X, D); return [PH("pi", a(850, 3.45), cp, M("pi", -.36, .76, "L"), M("pi", .16, 1.02, "R", front=1), oR=O("multa", .60, 6), **k), PH("se", a(570, 3.75), cs, M("se", -.16, .98, "L", front=1), M("se", .3, .72, "R"), look=[.7, 0], oL=O("bolso", .72)), PH("no", a(318, 4.35), "k_triste", M("no", -.3, .8, "L"), M("no", .15, .98, "R", front=1), oR=O("ramo", .7)), PH("ba", a(110, 4.75), "k_deadpan", *quieto("ba", .30))]
C = ([39.45, 1.80, -4.50], [36.1, 1.45, -7.6], 66, 0)
E("13_cola", C, 17.2, "TRES HORAS DE COLA", cola(C, "k_aburrido"), furgon=FD, relojO=[5, 40], **OFI)
C = ([37.55, 1.72, -5.35], [36.15, 1.78, -9.2], 50, 0); f = [35.45, -7.75]
E("14_fotocopia", C, 17.3, "LE FALTA UNA FOTOCOPIA", [PH("fu", FU, "k_aburrido", M("fu", -.30, .46, "L", front=1), M("fu", .36, .98, "R", front=1), look=[.5, .3], oL=O("boli", .7), zBias=.05), PH("pi", f, "k_preocupado", M("pi", -.36, .76, "L"), M("pi", .30, 1.10, "R", front=1), look=[.7, .1], oR=O("multa", .60, 6))], furgon=FD)
C = ([36.75, 1.72, -4.35], [36.35, 1.74, -8], 52, 0); fp, fo = [35.98, -6.95], [36.86, -6.95]
E("15_lo_mira", C, 17.4, "LO MIRA FIJAMENTE", [PH("pi", fp, "k_ido", M("pi", -.36, .76, "L"), M("pi", -.10, .96, "R", front=1), lean=-7, look=[.9, 0], gotaA=1, n=dict(ex=dict(g=1, o='oo')), oR=O("multa", .55, -4)), PH("po", fo, "k_sospecha", M("po", -.10, .74, "L"), M("po", .40, .76, "R"), lean=-9, look=[-.95, 0]), PH("se", [34.75, -8.05], "k_sorpresa", M("se", -.16, .98, "L", front=1), M("se", .3, .72, "R"), look=[.7, 0], oL=O("bolso", .72)), PH("no", [37.95, -8.10], "k_sorpresa", M("no", -.3, .8, "L"), M("no", .15, .98, "R", front=1), look=[-.7, 0], oR=O("ramo", .7))], furgon=FD)
# ---------------- SE BUSCA ----------------
C = ([21.75, 2.30, -9.0], [24.7, 1.78, -10.08], 62, 0); f = en(C, 850, 2.55)
E("16_se_busca", C, 17.5, "EN EL FURGÓN", [PH("po", f, "k_orgullo", mano(C, "po", f, [24.58, 1.40, -10.16], "L", -4), M("po", .36, .78, "R"), lean=-4, look=[-.7, .1])], furgon=dict(FD, cartel=1))
# ---------------- EL SELLAZO ----------------
C = ([36.75, 1.52, -6.35], [36.28, 1.98, -9.2], 58, 0); st = [36.3, 2.42, -9.35]
E("17_sello_aviso", C, 17.6, "LE PONEN UN SELLO", [PH("fu", FU, "k_esfuerzo", mano(C, "fu", FU, [36.03, 2.50, -9.35], "L"), mano(C, "fu", FU, [36.57, 2.50, -9.35], "R"), zBias=.05)], furgon=FD, sello=dict(p=st, r=[.12, 0, -.05], s=.95), multaM=dict(p=[36.3, 1.26, -8.72]), sombra=dict(p=[36.3, 1.285, -8.72], s=.55))
C = ([24.0, 1.25, -4.1], [31, 2.35, -8.3], 76, -4)
E("18_sello_golpe", C, 17.7, "UN SELLO", [], furgon=dict(p=[26, .7, -9.6], ry=-pi / 2, rz=.12, morro=10), onda=dict(p=[32.6, .03, -7.0], r=3.9, h=9.5), salto=[1.9, .9, .6, .6, 1.3, 1.5], barreraP=[30.2, 4.3, -5.6, .9, .3, .5], obj3=polvo([[33.0, 2.3, -7, 2.0], [32.6, 3.4, -6.4, 1.7], [32.4, 3.6, -8, 1.6]], "#f0b8b8", .7) + gotas([31.6, 1.8, -6.6], 34, 2.6, 21, "gotaR", 2.2, 1.2) + gotas([30.6, 2.2, -6.4], 12, 2.4, 31, "hoja", 1.6, 1.0))
def dentro(Fv, C, cara, **k):   # él al volante: la cabeza a la altura del parabrisas, las manos en el volante
    f = Fv([1.42, 0, 2.23]); f[1] = .40; a, b = Fv([2.02, 1.98, 2.50]), Fv([2.02, 1.98, 1.965]); z = k.pop("zB", .0); return PH("pi", f, cara, mano(C, "pi", f, a, "L"), mano(C, "pi", f, b, "R"), zBias=z, **k)
Fv = marco([26, .02, -7.2], -pi / 2)
C = ([26.55, 1.35, -.55], [25.85, 1.85, -6], 60, 0); fm, fo = [28.0, -3.0], [24.75, -3.3]
E("19_arrancan", C, 18.2, "SE LO ARRANCAN ELLOS", [dentro(Fv, C, "k_chulo", look=[.2, 0]), PH("me", fm, "k_contento", M("me", -.52, .86, "L", front=1), M("me", .22, 1.05, "R", front=1), lean=-20, look=[-.5, -.2], oR=O("llave", .6, 20)), PH("po", fo, "k_orgullo", M("po", -.36, .76, "L"), M("po", .36, 1.94, "R", front=1), look=[.4, 0])], furgon=dict(p=[26, .02, -7.2], ry=-pi / 2, faros=1, cartel=1), cabina=1, barrera=78, obj3=polvo([[24.6, .4, -5.0, 1.6], [27.6, .4, -5.2, 1.6], [26, .3, -4.4, 1.5], [23.8, .5, -7, 2], [28.2, .5, -7, 2]], "#e6d6d6", .55) + gotas([26, 1.2, -5], 6, 1.6, 41, "hoja", 1.1))
# ---------------- EL RECUERDO ----------------
C = ([26.5, 2.45, 6.6], [26.2, 2.42, -2], 50, 0)
E("20_retrovisor", C, 18.5, "SOLO QUIÉN PAGABA", [], furgon=dict(ver=0), espejo=dict(p=[26.42, 2.42, 4.02], r=[0, .03, .035], s=.98))
C = ([37.9, 1.72, -5.1], [35.85, 1.70, -8.9], 58, 0); f = [35.75, -7.35]
E("20b_recuerdo", C, 11.0, "", [PH("fu", FU, "k_aburrido", M("fu", -.34, .52, "L", front=1), M("fu", .46, .60, "R", front=1), look=[.4, .2], zBias=.05), PH("pi", f, "k_contento", M("pi", -.62, 1.30, "L", front=1), M("pi", .30, .78, "R"), look=[.6, .1])], furgon=dict(ver=0))
Fv = marco([30, 0, 3.4], 0); C = (Fv([3.62, 2.34, 2.42]), Fv([1.4, 2.22, 1.92]), 58, 0)
E("21_pago_la_multa", C, 18.7, "PAGÓ LA MULTA", [dentro(Fv, C, "k_chulo", look=[.3, 0], zB=.16)], furgon=dict(p=[30, 0, 3.4], multa=1, multaS=1.12), cabina=1)
# ---------------- EL CAFÉ Y LA SEÑORA ----------------
PF, RY = [23.4, 0, 3.7], .13; T = marco(PF, RY)
C = ([28.9, 1.60, 9.7], [24.2, 1.62, 6.6], 58, 0); f = [26.55, 8.35]
E("22_cafe", C, 19.0, "SON DOS MINUTOS", [PH("pi", f, "k_contento", M("pi", -.34, .76, "L"), M("pi", .40, 1.42, "R", front=1), look=[.2, .1], oR=O("dos", 1.05, 0))], furgon=dict(p=PF, ry=RY, multa=1, cartel=1, cartelA=-38))
C = gancho(T); t3 = T([-1.02, .36, 4.15]); BR = [.05, .0, .12]; ch, b = agachado(C, "se", "k_pillo", t3, RY, 1.6, tel=1, R=M("se", .30, .80, "R", front=1), oR=O("bolso", .72))
E("23_senora_brocha", C, 18.4, "MOJA UNA BROCHA", [ch], raya=0, brocha=b, cubo=dict(p=[t3[0], 0, t3[2]], s=1.25, ry=-1.2), furgon=dict(p=PF, ry=RY), grua=dict(p=[33.5, 0, 1.6], ry=pi, giro=.6), obj3=gotas([t3[0] - .2, .0, t3[2] + .3], 5, .35, 3, s=.36, up=.4), hemiI=1.5, vin=.5)
json.dump(S, sys.stdout)
