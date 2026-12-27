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
    d = dict(who=who, id=k.pop("id", who), foot=foot, face=face, pose=dict(L=L, R=R)); d.update(k); d.setdefault("zBias", .30); d.setdefault("H", MD[who][0]); d.setdefault("mTono", .22); return d
def en(C, X, D):   # pies en el suelo: a D metros de la cámara (en horizontal) y con la cabeza hacia el píxel X
    p, f, r, u, k = cam_(*C); n = math.hypot(f[0], f[2]); q = (X - 540) / k * D; return [round(p[0] + f[0] / n * D + r[0] * q, 3), round(p[2] + f[2] / n * D + r[2] * q, 3)]
def rayaX(x): return (12.59 + 3.76 - x) / 23.8   # avance de la raya para que la punta esté en esa x (lado de la cámara)
def girar(v, r):   # Euler XYZ de three.js
    x, y, z = v; a, b, c = r; x, y = x * math.cos(c) - y * math.sin(c), x * math.sin(c) + y * math.cos(c); x, z = x * math.cos(b) + z * math.sin(b), -x * math.sin(b) + z * math.cos(b); return [x, y * math.cos(a) - z * math.sin(a), y * math.sin(a) + z * math.cos(a)]
MAN = dict(luzD=[.80, .80, .30], hemiI=.66, solI=1.3, niebla=2.2)   # sol alto de la mañana: el furgón y la acera del banco quedan al sol
SOLF = dict(luzD=[.62, .62, .62], hemiI=.64, solI=1.35, niebla=2.2, hide=['casasS'])   # sol de frente a la fachada y al costado del furgón: les da en la cara y echa su sombra en la chapa. casasS se quita porque taparía el sol y en esos planos queda detrás de la cámara
SOLD = dict(luzD=[-.55, .62, .60], hemiI=.66, solI=1.3, niebla=2.0)   # depósito, por fuera: sol por detrás de la cámara y desde la izquierda
OFI = dict(luzD=[-.9, .165, .06], hemiI=.95, solI=1.7, vin=.34, haz=.07, hide=['banco', 'casas', 'letrasB', 'relojB', 'vent', 'acera0'])
def gorro(p, rot, H=1.56): return dict(hatOf='pi', id='gorro', foot=p, rot=rot, H=H, zBias=.4)   # el gorro de papel volando
def quieto(who, a=.34, y=.76): return M(who, -a, y, "L"), M(who, a, y, "R")
def cabeza(C, c):   # centro y ancho de la cabeza en pantalla (tanto por ciento del cuadro)
    w = c["who"]; H = c["H"]; ft = P3(c["foot"]); lg, tor, sx = LEG[w]; hy = c.get("legIK", {}).get("hip", [0, 0])[1]; lg = lg if hy < 20 else MD[w][2] + (LEG[w][0] - MD[w][2]) * (1 - min(1, hy / 250)) - hy
    y = (lg + tor + 280) / 1700 * H; le = rad(c.get("lean", 0)); _, _, r, u, k = cam_(*C); q = [ft[i] + r[i] * math.sin(le) * (tor + 280) / 1700 * H + (y if i == 1 else 0) for i in range(3)]; X, Y, z = pr(C, q); return X, Y, 750 * sx / 1700 * H * k / z / 1080 * 100
AGA = dict(hip=[0, 330], L=[-150, 0], R=[150, 0], rotL=-10, rotR=10, kneeOut=.9)
S = []
def E(name, C, hora, sub, chars, **k):
    p, l, fov = C[:3]
    if "pisa" not in k: k["pisa"] = [[c["foot"][0], P3(c["foot"])[1], P3(c["foot"])[2], .34] for c in chars if "who" in c and not c.get("sinpisa")]
    S.append(dict(name=name, p=p, l=l, fov=fov, roll=C[3] if len(C) > 3 else 0, hora=hora, sub=sub, chars=chars, t=k.pop("t", 2.0), **k))
    print(name, '  '.join('%s %.0f%% (%d,%d)' % (c["who"], *(lambda a: (a[2], a[0], a[1]))(cabeza(C, c))) for c in chars if "who" in c), file=sys.stderr)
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
def ryC(C): r = cam_(*C)[2]; return round(-math.atan2(r[2], r[0]), 3)   # giro para que algo del suelo quede de cara a la cámara
def enZ(C, X, z):   # punto del suelo que cae en la columna X de la pantalla y a esa z
    p, f, r, u, k = cam_(*C); q = (X - 540) / k; d = [f[0] + r[0] * q, f[2] + r[2] * q]; t = (z - p[2]) / d[1]; return [round(p[0] + d[0] * t, 3), round(z, 3)]
def ob(k, foot, H, rot=0, pivot=(0, 0), **o):   # objeto dibujado suelto en el mundo (ob2 en comp105.html); H = metros de 1700 unidades
    ex = {q: o.pop(q) for q in ("zBias", "noCast", "shOp", "libre", "id") if q in o}; return dict(ob2=dict(k=k + "105", **o), foot=P3(foot), H=H, rot=rot, pivot=list(pivot), somP=0, **dict(dict(id="o_%s_%d" % (k, random.randrange(10**6)), zBias=.5, noCast=True), **ex))
def gancho():
    return ([5.45, .52, 6.40], [1.35, .74, 0], 64, 2)
def agachado(C, who, cara, tip, alto=1.30, rot=9, X=690, D=2.95, H=1.56, **k):   # en cuclillas detrás de la raya, con el puño rodeando el cuello de la brocha gigante. La brocha es el mismo dibujo que las demás
    D = max(D, pr(C, [tip[0], 0, tip[1]])[2] + .22); f = en(C, X, D); E_ = alto / 666; _, _, r, u, _ = cam_(*C); s, c = math.sin(rad(rot)) * 404 * E_, math.cos(rad(rot)) * 404 * E_; q = [tip[0] + r[0] * s, .0 + c, tip[1] + r[2] * s]; p = C[0]; v = [p[i] - q[i] for i in range(3)]; n = math.sqrt(sum(a * a for a in v)); g = [q[i] + v[i] / n * .22 for i in range(3)]
    return [PH(who, f, cara, mano(C, who, f, q, "L", -5, (0, 330), front=1), k.pop("R", M(who, .34, .62, "R", front=1)), lean=-5, look=[-.5, -.5], legIK=AGA, libre=[q + [.10]], **k), ob("brocha", tip, alto / 666 * 1700, rot, (0, 404), apoyo=1, zBias=1.1), dict(ob("puno", g, H * .97, rot, zBias=.6, dir=-1))]
P_ = lambda k, x, z, ry=0, s=1, y=None: dict(k=k, p=[round(x, 3), round(suelo(x, z) + .004 if y is None else y, 3), round(z, 3)], ry=ry, s=s)
CU = lambda C, X, D, H=2.1, z=None: ob("cubo", en(C, X, D) if z is None else enZ(C, X, z), H, 0, (0, 470), suelo=1, zBias=.3)   # el cubo de tinta, apoyado
CH = lambda C, X, D, H=1.0: ob("charco", en(C, X, D), H)
def primera(C, who, cara, sub, name, extra, hora=9.5, ag={}, **k):   # ag = claves del que pinta (R, oR…)
    tip = enZ(C, 285, 4.12); T3 = enZ(C, 925, 3.55)
    ch = agachado(C, who, cara, tip, **ag) + [ob("cubo", T3, 2.35, 0, (0, 470), suelo=1, zBias=.3), ob("charco", en(C, 760, 1.30), 1.1)] + extra
    f = P3(ch[0]["foot"]); E(name, C, hora, sub, ch, raya=rayaX(tip[0] + .05), gobo=[dict(k="rama", q=[f[0] - .15, .75, f[2]], s=.8, d=7, g=35), dict(k="rama", q=[f[0] + .7, 0, f[2] + 1.7], s=.9, d=8, g=-30)],
      props=[P_("tapa", *en(C, 230, 1.42), .3, .62), P_("hoja", *en(C, 400, 1.18), 1, .9), P_("hoja", *en(C, 960, 1.62), 2.4, .9), P_("colilla", *en(C, 760, 1.55), .6, .9), P_("tique", *en(C, 560, 1.48), ryC(C) + .3, .9), P_("papel", *en(C, 930, 1.15), ryC(C) + .5, .9)], **MAN, **k)
C = gancho()
primera(C, "pi", "k_chulo", "PINTÓ UNA RAYA", "01_F0", [PH("se", en(C, 985, 8.3), "k_sospecha", M("se", -.1, .95, "L", front=1), M("se", .3, .72, "R"), oL=O("bolso", .72), look=[-.8, -.2])])
C = ([-8.2, 7.2, 8.9], [-.1, -.62, 1.35], 58, 0)
E("02_raya_cerrada", C, 9.6, "ALREDEDOR DE UN FURGÓN BLINDADO", [PH("pi", [-4.45, 3.75], "k_chulo", M("pi", -.44, .62, "L"), M("pi", .3, .78, "R"), oL=O("brocha", 1.25, 8, goteo=1)), PH("se", [-6.1, -1.2], "k_sospecha", M("se", -.1, .95, "L", front=1), M("se", .3, .72, "R"), oL=O("bolso", .72), look=[.6, -.3]), PH("no", [6.4, -1.0], "k_preocupado", M("no", -.3, .8, "L"), M("no", .15, .98, "R", front=1), oR=O("ramo", .7)), PH("gg", [-.75, -4.7], "k_contento", *quieto("gg")), PH("gl", [.85, -4.75], "k_deadpan", *quieto("gl"), zBias=.05), PH("mo", en(C, 930, 8.4), "k_sorpresa", *quieto("mo"), look=[-.7, -.6]), ob("cubo", [-5.0, 4.75], 1.9, 0, (0, 470), suelo=1, zBias=.3)], raya=1, pedestal=1, props=[P_("cono", -5.9, 5.4, .3), P_("hoja", -4.6, 6.0, .4, 1.6), P_("hoja", -2.6, 5.6, 2, 1.5), P_("diario", -3.4, 6.3, .6, 1.2), P_("tapa", -1.6, 5.9, 0, 1), dict(k="ramaV", p=[-7.55, 6.55, 6.35], ry=.5, s=.9)], **MAN)
C = ([-5.15, 1.30, 6.45], [-1.55, 1.52, 1.5], 58, 1); f = en(C, 545, 3.05)
E("03_llama", C, 9.8, "Y LLAMÓ A LA GRÚA", [PH("pi", f, "k_chulo", M("pi", -.50, .98, "L", front=1), M("pi", .43, 1.56, "R", front=1), look=[.4, .2], head=[0, 0, 5], lean=-3, oL=O("brocha", 1.15, 8, goteo=1), oR=O("tel", 1.05, 6)), CU(C, 905, 2.55, 2.2), CH(C, 250, 2.55, .9)], raya=1, props=[P_("cono", *en(C, 95, 2.35), .3, 1.05), P_("hoja", *en(C, 640, 2.1), 1, 1.1), P_("tique", *en(C, 420, 2.05), ryC(C) + .4, 1)], gobo=[dict(k="rama", q=[f[0] + .9, .1, f[1] + .9], s=1.0, d=8, g=-20)], **SOLF)
# ---------------- BANCO ----------------
C = ([.45, 2.05, .30], [.08, 2.12, -5], 58, 0); fg, fl = en(C, 250, 4.35), en(C, 835, 4.45); fg[1] = max(fg[1], -4.95); fl[1] = max(fl[1], -4.95)
E("04_dos_minutos", C, 9.9, "SON DOS MINUTOS", [PH("gg", fg, "k_contento", M("gg", -.30, .72, "L", front=1), M("gg", .56, 1.22, "R", front=1), look=[.3, .1], oR=O("dos", 1.25, 0)), PH("gl", fl, "k_deadpan", mano(C, "gl", fl, [.46, 2.02, -4.35], "L", 0), M("gl", .30, .86, "R"), look=[-.4, -.5])], pedestal=[.10, .80, -4.55], props=[P_("cinta", 1.25, -3.0, 0, 1.0), P_("papel", .75, -2.2, .6, 1), P_("hoja", -.7, -1.9, .6, 1.2)], **dict(SOLF, luzD=[.52, .42, .74]))
# ---------------- EL MUNICIPAL ----------------
C = ([-1.25, .66, 6.75], [1.45, .69, 2.4], 60, -3); f = [.62, 4.22]
E("05_pisa", C, 10.1, "SI HAY RAYA, HAY MULTA", [PH("mu", f, "k_sospecha", M("mu", -.44, .86, "L", front=1), M("mu", .52, 1.02, "R", front=1), lean=-44, look=[-.4, -1], head=[-30, 60, -8], legIK=dict(hip=[60, 90], L=[-120, 0], R=[130, 0]), botas=["#ffc800", "#ffc800"], oL=O("taco", .95, 0, l=-1), oR=O("boli", .9))], raya=1, huellas=[[1.45, 4.75, 1.0], [1.05, 5.05, .9], [.65, 5.0, .9], [.30, 5.35, .9], [-.10, 5.25, .9], [-.42, 5.62, .9]], props=[P_("cono", *en(C, 985, 2.35), .3, 1.1), P_("tapa", *en(C, 200, 1.75), 0, .7), P_("hoja", *en(C, 700, 1.7), 0, .9)], obj3=gotas([.62, .0, 4.45], 13, .7, 8, s=.55, up=.8), gobo=[dict(k="rama", q=[1.9, 0, 5.1], s=1.0, d=8, g=-20)], **SOLF)
C = ([-2.55, 1.02, 7.35], [.95, 1.42, 2.2], 65, 0); f = en(C, 235, 3.0); fm = en(C, 722, 3.5)
E("06_levanta_la_mano", C, 10.2, "LEVANTA LA MANO", [PH("pi", f, "k_deadpan", M("pi", -.26, .72, "L"), M("pi", .47, 1.92, "R", front=1), look=[.6, 0], oR=O("brocha", 1.1, 180, arriba=1)), PH("mu", fm, "k_sorpresa", M("mu", -.36, 1.04, "L", front=1), M("mu", .42, .82, "R"), look=[-.8, .1], oL=O("multa", .85, -6, l=-1)),
  PH("mo", en(C, 985, 4.6), "k_deadpan", *quieto("mo"), look=[-.5, -1], head=[-6, 24, -10]), PH("se", en(C, 484, 4.5), "k_deadpan", M("se", -.1, .95, "L", front=1), M("se", .3, .72, "R"), look=[-.7, -1], head=[-6, 24, -10], oL=O("bolso", .72)), CU(C, 560, 2.15, 2.1), CH(C, 300, 2.1, .9)], raya=1, props=[P_("cono", *en(C, 1010, 2.3), .3, 1.0), P_("hoja", *en(C, 120, 2.2), 1, 1.1), P_("colilla", *en(C, 800, 2.1), .6, 1)], **SOLF)
C = ([1.75, 1.50, 7.25], [-1.75, 1.42, 2.1], 58, 0); f = en(C, 690, 2.85); fs = en(C, 235, 3.85)
E("07_guarda_multa", C, 10.3, "LEVANTA LA MANO", [PH("pi", f, "k_orgullo", M("pi", -.40, .80, "L"), M("pi", .10, 1.06, "R", front=1), look=[.2, -.5], oR=O("multaD", .8)), PH("se", fs, "k_sospecha", M("se", -.16, .98, "L", front=1), M("se", .3, .72, "R"), look=[.7, 0], oL=O("bolso", .85)), CU(C, 965, 2.45, 2.2), CH(C, 420, 2.25, 1.0)], raya=1, props=[P_("senal", *en(C, 60, 2.75), -.60, 1), P_("hoja", *en(C, 560, 1.95), 1, 1.1), P_("tapa", *en(C, 200, 2.0), .3, .7)], gobo=[dict(k="rama", q=[f[0] + .6, .1, f[1] + .8], s=1.0, d=8, g=30)], **SOLF)
# ---------------- EL TIRÓN ----------------
C = ([12.1, .95, 7.7], [6.0, 2.05, 1.5], 62, 4); fg = dict(p=[.6, 0, 1.75], morro=21, porton=.75, giroR=.12); gr = dict(p=[7.55, 0, 1.75], pata=27, brazo=50, engancha=1, giro=1.0); ca = [7.72, 3.02, 2.60]
E("08_tiron", C, 10.6, "LA GRÚA SE LO LLEVA", [PH("gr", [ca[0], ca[1] - 1.80 * .92, ca[2]], "k_susto", M("gr", -.62, 1.52, "L", front=1), M("gr", .62, 1.60, "R", front=1), H=1.47, zBias=0, sinpalillo=1, sinpisa=1, noCast=1, lean=8, look=[-.5, -.3], libre=[ca + [.36], [ca[0], ca[1] + .28, ca[2], .34]])], raya=1, furgon=fg, grua=gr, hide=['casasS'], props=[P_("cono", *en(C, 190, 2.3), .3), P_("tapa", *en(C, 760, 2.6)), P_("diario", *en(C, 560, 1.9), .6, .8)],
  obj3=polvo([[5.9, .3, 3.2, 1.5], [4.9, .3, 3.2, 1.2]]) + gotas([6.0, .1, 3.0], 24, 1.3, 4, "chispa", 1.6, 1.0) + gotas([1.0, 3.4, 2.6], 16, 1.7, 12, "billete", 1.4, 1.0), **MAN)
# ---------------- EL RECTÁNGULO ----------------
C = ([-5.3, 2.75, 6.6], [-1.15, .42, 1.72], 62, 0); fg, fl = en(C, 300, 3.95), en(C, 780, 4.15)
E("09_rectangulo", C, 10.8, "UN RECTÁNGULO AMARILLO", [PH("gg", fg, "k_susto", M("gg", -.46, 1.22, "L", front=1), M("gg", .46, 1.18, "R", front=1), look=[.5, -.6]), PH("gl", fl, "k_sorpresa", M("gl", -.34, .92, "L", front=1), M("gl", .32, .92, "R", front=1), look=[-.5, -.8], gafas=96)], raya=1, furgon=dict(ver=0), huellas=[[-3.4, 4.7, -1.2], [-4.0, 5.1, -1.2]], gobo=[dict(k="farola", q=[P3(fl)[0] - .12, 1.1, P3(fl)[2]], d=6, g=0), dict(k="rama", q=[fg[0] - .5, .45, fg[1]], s=.9, d=6, g=25), dict(k="rama", q=[fg[0] - .9, 0, fg[1] + 1.3], s=1.2, d=7)],
  props=[P_("diario", *en(C, 880, 2.45), 1.0, .95), P_("bolardo", *en(C, 1010, 3.1), 0, 1.0), P_("hoja", *en(C, 160, 2.6), 1, 1.3), P_("hoja", *en(C, 640, 2.3), 2.6, 1.2), P_("colilla", *en(C, 480, 2.35), .7, 1.3), P_("papel", *en(C, 250, 2.9), .5, .9)], **MAN)
C = ([2.55, 1.70, 7.3], [-1.10, 1.30, 2.3], 58, 0); fi, fg = en(C, 750, 3.0), en(C, 250, 3.75)
E("10_aqui_no", C, 11.0, "AQUÍ NO SE PUEDE APARCAR", [PH("in", fi, "k_deadpan", M("in", -.36, 1.08, "L", front=1), M("in", .10, 1.10, "R", front=1), look=[-.6, -.9], oL=O("libreta", .95, 0, l=-1), oR=O("lapiz", .9)), PH("gg", fg, "k_miedo", M("gg", -.40, .80, "L"), M("gg", .55, .48, "R", front=1), look=[.6, .1], legIK=dict(hip=[0, 40], L=[40, 0], R=[-40, 0], kneeOut=-.4))], raya=1, furgon=dict(ver=0), huellas=[[-.9, 4.95, -1.3], [-1.4, 4.6, -1.3], [-.4, 5.3, -1.2], [.1, 5.0, -1.2]], props=[P_("senal", *en(C, 1040, 2.30), -.60, 1), P_("cono", *en(C, 85, 2.7), .3, 1.0), P_("hoja", *en(C, 380, 2.4), 1, 1.1)], gobo=[dict(k="rama", q=[fg[0] + .5, 0, fg[1] + 1.0], s=1.0, d=8, g=10)], **SOLF)
# ---------------- CIELO Y DEPÓSITO ----------------
E("11_helicopteros", ([26.6, 9.4, 12.6], [25.2, 8.4, -9], 66, 0), 20.0, "TRES HELICÓPTEROS", [], furgon=FD, helis=[dict(p=[21.6, 15.4, -8], ry=-.6, foco=[17.5, 8.6, -27], rad=2.0, s=1.15), dict(p=[28.6, 17.8, -13], ry=.35, foco=[35.5, 9.5, -27], rad=2.0, s=1.15), dict(p=[25.2, 12.6, -11], ry=2.7, foco=[21.4, .2, -14.6], rad=2.3)])
C = ([25.75, 1.62, 3.4], [25.9, 1.72, -6], 60, 0); f = en(C, 300, 3.4)
E("12_su_deposito", C, 17.0, "EN SU PROPIO DEPÓSITO", [PH("po", f, "k_deadpan", M("po", -.38, 1.72, "L", front=1), M("po", .38, 1.72, "R", front=1), prism=1, look=[-.2, .2])], furgon=FD, props=[P_("bolardo", *en(C, 985, 2.25), 0, 1.05), P_("cono", *en(C, 60, 2.35), .4, .95), P_("hoja", *en(C, 640, 2.2), 1, 1.1), P_("tique", *en(C, 480, 2.1), ryC(C) + .3, 1)], gobo=[dict(k="rama", q=[f[0] + 1.0, .15, f[1] - .3], s=1.0, d=8, g=20)], **SOLD)
# ---------------- LA OFICINA ----------------
FU = [36.3, .99, -9.80]
def cola(C, cp="k_deadpan", cs="k_sospecha", **k):
    a = lambda X, D: en(C, X, D); return [PH("pi", a(870, 3.25), cp, M("pi", -.36, .76, "L"), M("pi", .16, 1.02, "R", front=1), oR=O("multa", .60, 6), **k), PH("se", a(560, 3.85), cs, M("se", -.16, .98, "L", front=1), M("se", .3, .72, "R"), look=[.7, 0], oL=O("bolso", .72)), PH("no", a(300, 4.6), "k_triste", M("no", -.3, .8, "L"), M("no", .15, .98, "R", front=1), oR=O("ramo", .7)), PH("ba", a(95, 5.1), "k_deadpan", *quieto("ba", .30))]
C = ([39.45, 1.80, -4.50], [36.1, 1.45, -7.6], 66, 0)
E("13_cola", C, 17.2, "TRES HORAS DE COLA", cola(C, "k_aburrido"), furgon=FD, relojO=[5, 40], props=[P_("fregona", *en(C, 1010, 2.15), -.9, .85), P_("silla", *en(C, 95, 2.55), 2.6, 1), P_("tique", *en(C, 300, 2.2), .4, 1.2), P_("tique", *en(C, 760, 2.0), 2, 1.2), P_("papel", *en(C, 480, 2.0), .8, 1), P_("papel", *en(C, 120, 2.8), 2.2, 1), P_("vaso", *en(C, 640, 2.15), 0, .8)], **OFI)
C = ([37.55, 1.72, -5.35], [36.15, 1.72, -9.2], 58, 0); f = en(C, 235, 2.75)
E("14_fotocopia", C, 17.3, "LE FALTA UNA FOTOCOPIA", [PH("fu", FU, "k_aburrido", M("fu", -.30, .46, "L", front=1), M("fu", .36, .98, "R", front=1), look=[.5, .3], oL=O("boli", .9), zBias=.05), PH("pi", f, "k_preocupado", M("pi", -.36, .76, "L"), mano(C, "pi", f, [36.50, 1.36, -8.50], "R"), look=[.7, .1], oR=O("multa", .85, 6))], furgon=FD, props=[P_("cinta", *en(C, 860, 1.95), ryC(C), 1.0), P_("papel", *en(C, 520, 2.1), .8, 1)], **OFI)
C = ([36.75, 1.72, -4.35], [36.35, 1.60, -8], 58, 0); fp, fo = en(C, 262, 2.95), en(C, 742, 2.95)
E("15_lo_mira", C, 17.4, "LO MIRA FIJAMENTE", [PH("pi", fp, "k_ido", M("pi", -.36, .76, "L"), M("pi", -.10, .96, "R", front=1), lean=-7, look=[.9, 0], gotaA=1, n=dict(ex=dict(g=1, o='oo')), oR=O("multa", .85, -4)), PH("po", fo, "k_sospecha", M("po", -.10, .74, "L"), M("po", .40, .76, "R"), lean=-9, look=[-.95, 0]), PH("se", en(C, 60, 3.85), "k_sorpresa", M("se", -.16, .98, "L", front=1), M("se", .3, .72, "R"), look=[.7, 0], oL=O("bolso", .72)), PH("no", en(C, 1015, 3.8), "k_sorpresa", M("no", -.3, .8, "L"), M("no", .15, .98, "R", front=1), look=[-.7, 0], oR=O("ramo", .7))], furgon=FD, props=[P_("cinta", *en(C, 560, 1.95), ryC(C) + .1, 1.0), P_("tique", *en(C, 300, 2.3), .4, 1.2)], **OFI)
# ---------------- SE BUSCA ----------------
C = ([21.95, 1.95, -12.30], [24.7, 1.66, -10.05], 60, 0); f = en(C, 865, 2.75)
E("16_se_busca", C, 17.5, "EN EL FURGÓN", [PH("po", f, "k_orgullo", mano(C, "po", f, [24.56, 1.40, -10.16], "L", -4), M("po", .36, .78, "R"), lean=-4, look=[-.7, .1])], furgon=dict(FD, cartel=1), props=[P_("cono", *en(C, 950, 2.0), .3, .9), P_("diario", *en(C, 640, 2.0), 1.1, .9), P_("hoja", *en(C, 480, 1.9), 1, 1)], luzD=[-.72, .62, -.30], hemiI=.66, solI=1.3, niebla=2.0)
# ---------------- EL SELLAZO ----------------
C = ([36.75, 1.52, -6.35], [36.28, 1.98, -9.2], 58, 0); st = [36.3, 2.42, -9.35]; ha, hb = [36.03, 2.36, -9.05], [36.57, 2.36, -9.05]
E("17_sello_aviso", C, 17.6, "LE PONEN UN SELLO", [PH("fu", FU, "k_esfuerzo", mano(C, "fu", FU, ha, "L"), mano(C, "fu", FU, hb, "R"), zBias=.05, libre=[ha + [.09], hb + [.09]])], furgon=FD, sello=dict(p=st, r=[.12, 0, -.05], s=.95), multaM=dict(p=[36.3, 1.26, -8.72]), sombra=dict(p=[36.3, 1.285, -8.72], s=.55), props=[P_("cinta", *en(C, 900, 1.75), ryC(C), 1.0)], **dict(OFI, haz=.03))
C = ([24.3, 2.55, -4.2], [32.0, 2.08, -7.3], 68, -3); f = en(C, 205, 3.05); fz = [33.42, 1.30, -7.62]
E("18_sello_golpe", C, 16.6, "UN SELLO", [PH("no", [30.60, 1.22, -5.25], "k_sorpresa", M("no", -.62, 1.62, "L", front=1), M("no", .44, 2.02, "R", front=1), lean=14, look=[-.6, -.4], zBias=.12, libre=[[30.60, 2.67, -5.25, .42]], sinpisa=1, sinSil=1, noContacto=1, oR=O("ramo", .8)), PH("fu", fz, "k_malvado", mano(C, "fu", fz, [33.0, 2.40, -6.46], "L"), mano(C, "fu", fz, [33.0, 2.36, -6.24], "R"), H=1.5, zBias=.05, sinpisa=1), PH("pi", f, "k_sorpresa", M("pi", -.50, 1.30, "L", front=1), M("pi", .46, 1.42, "R", front=1), lean=-9, look=[.9, 0], sinhat=1), gorro([f[0] + .3, 3.72, f[1] + .1], -34, 1.35)], furgon=dict(p=[20, .02, -15], ry=-pi / 2), onda=dict(s=1), sello=dict(p=[32.98, 1.16, -6.35], r=[0, -pi / 2, 0], s=1.2), vuelo=[[31.6, 5.5, -10.7, .3, -2.2, .45], [36.5, 8.3, -6.2, -.4, .5, -.35], 0, 0, [30.65, 1.95, -8.30, .14, -2.45, -.26], [33.4, 7.6, -9.2, .35, 2.9, .25]], barreraP=[28.4, 3.9, -3.6, -.6, .5, .4], obj3=gotas([30.0, 4.0, -7.8], 11, 2.8, 37, "hoja", 1.4, .8), **SOLD)
def dentro(Fv, C, cara, **k):   # él al volante: la cabeza a la altura del parabrisas, las manos en el volante
    f = Fv([1.42, 0, 2.23]); f[1] = .40; a, b = Fv([2.05, 1.76, 2.50]), Fv([2.05, 1.76, 1.96]); z = k.pop("zB", .0); k.setdefault("libre", [a + [.075], b + [.075]]); k.setdefault("sinpisa", 1); return PH("pi", f, cara, mano(C, "pi", f, a, "L"), mano(C, "pi", f, b, "R"), zBias=z, **k)
Fv = marco([26, .02, -7.2], -pi / 2); C = ([26.35, 1.70, 2.5], [26.05, 1.56, -6], 61, 0); fm, fo = en(C, 885, 3.75), en(C, 190, 3.85)
E("19_arrancan", C, 18.2, "SE LO ARRANCAN ELLOS", [dentro(Fv, C, "k_chulo", look=[.2, 0]), PH("me", fm, "k_contento", M("me", -.52, .86, "L", front=1), M("me", .30, 1.05, "R", front=1), lean=-24, look=[-.5, -.2], oR=O("llave", 1.0, 20)), PH("po", fo, "k_orgullo", M("po", -.36, .76, "L"), M("po", .40, 1.80, "R", front=1), look=[.4, 0])], furgon=dict(p=[26, .02, -7.2], ry=-pi / 2, faros=.18, cartel=1), cabina=1, barrera=78, props=[P_("cono", *en(C, 530, 2.45), .3, .85), P_("bolardo", *en(C, 1020, 2.3), 0, 1.0), P_("hoja", *en(C, 250, 2.3), 1, 1)], obj3=polvo([[24.6, .3, -4.6, 1.3], [27.6, .3, -4.6, 1.3], [23.4, .5, -7, 1.8], [28.6, .5, -7, 1.8]], "#e6d6d6", .4), **SOLD)
# ---------------- EL RECUERDO ----------------
C = ([37.9, 1.72, -5.1], [35.85, 1.70, -8.9], 58, 0); f = en(C, 290, 2.75)
E("20b_recuerdo", C, 11.0, "", [PH("fu", FU, "k_aburrido", M("fu", -.34, .52, "L", front=1), M("fu", .62, .70, "R", front=1), look=[.4, .2], zBias=.05), PH("pi", f, "k_contento", M("pi", -.62, 1.30, "L", front=1), mano(C, "pi", f, [36.55, 1.45, -8.50], "R"), look=[.6, .1], oR=O("billetes", .95))], furgon=dict(ver=0), props=[P_("cinta", *en(C, 860, 1.95), ryC(C), 1.0)], **OFI)
MIR = {k: v for k, v in S[-1].items() if k != "name"}
C = ([26.5, 2.30, 8.0], [26.36, 2.28, -2], 50, 0)
E("20_retrovisor", C, 18.5, "SOLO QUIÉN PAGABA", [], furgon=dict(ver=0), espejo=dict(p=[26.42, 2.52, 4.02], r=[0, .03, .035], s=.86), mir=MIR, mirC=[540, 805, 1080], **SOLD)
Fv = marco([30, 0, 3.4], 0); C = (Fv([3.62, 2.20, 2.42]), Fv([1.4, 2.06, 1.94]), 53, 0)
E("21_pago_la_multa", C, 18.7, "PAGÓ LA MULTA", [dentro(Fv, C, "k_chulo", look=[.3, 0], zB=.16), ob("volante", Fv([2.12, 1.70, 2.23]), 1.55, -8, zBias=.3)] + [ob("puno", Fv([2.16, 1.72, z]), 1.5, 0, zBias=.4, dir=d) for z, d in ((2.50, -1), (1.96, 1))], furgon=dict(p=[30, 0, 3.4], multa=1, multaS=1.0, vol=0), cabina=1, luzD=[.80, .50, .34], hemiI=.70, solI=1.3)
# ---------------- EL CAFÉ Y LA SEÑORA ----------------
PF, RY = [23.4, 0, 3.7], .13; T = marco(PF, RY)
C = ([28.9, 1.60, 9.7], [24.2, 1.36, 6.6], 58, 0); f = en(C, 430, 2.9); fb = en(C, 195, 2.75)
E("22_cafe", C, 19.0, "SON DOS MINUTOS", [PH("pi", f, "k_contento", mano(C, "pi", f, [fb[0], suelo(*fb) + 1.0, fb[1]], "L"), M("pi", .40, 1.42, "R", front=1), look=[.2, .1], oR=O("dos", 1.25, 0))], furgon=dict(p=PF, ry=RY, multa=1, cartel=1, cartelA=-38), props=[P_("bolardo", *fb, 0, 1.10), P_("cono", *en(C, 985, 2.4), .3, 1.0), P_("hoja", *en(C, 620, 2.2), 1, 1.1), P_("colilla", *en(C, 720, 2.0), .5, 1)], gobo=[dict(k="rama", q=[f[0] - .8, .1, f[1] - .6], s=1.0, d=8, g=20)], luzD=[.80, .46, .38], hemiI=.68, solI=1.35, hide=["bar", "letBar", "casasS"])
C = gancho(); lg_ = en(C, 965, 8.6)   # lg_ = las luces de la grúa asoman por detrás del morro · el MISMO encuadre, luz y trastos que 01: el bucle cierra solo
primera(C, "se", "k_pillo", "MOJA UNA BROCHA", "23_senora_brocha", [], grua=dict(p=[lg_[0] - .95, 0, lg_[1]], ry=0, giro=.9), ag=dict(R=M("se", .40, 1.30, "R", front=1), oR=O("bolso", .85)))
json.dump(S, sys.stdout)
