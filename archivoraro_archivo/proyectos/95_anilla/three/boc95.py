# boc95.py — BOCETOS del 95 (La anilla): python3 boc95.py > stb.json ; luego stills.js. Una foto por momento del guion y tres del momento especial.
# Ayudas que sirven para animar: M() (mano a un punto del mundo, también tumbado con rot), pesc() (pescador tumbado), CAJA/BOCA/ANI (sitios de la caja), NIDO (lista para esconder el nido).
import json, math, random
pi = math.pi
def H_(i, s=0): return random.Random(i * 7919 + s * 104729).random()
HH = dict(pz=1.20, sz=1.42, u1=1.34, u2=1.32, am=1.55, yu=1.30, ve=1.18)
SHY = dict(pz=(1174, 1184), sz=(534, 544), u1=(1034, 1044), u2=(894, 904), am=(1074, 1084), yu=(734, 744), ve=(1094, 1104))
F = lambda x, y, **k: dict(d=[round(x, 1), round(y, 1)], hand="fist", **k)
def M(who, foot, P, lado, rot=0, **k):
    s = 1700 / HH[who]; a = -rot * pi / 180; x = (P[0] - foot[0]) * s; y = -(P[1] - foot[1]) * s
    X = 595 + x * math.cos(a) - y * math.sin(a); Y = 2100 + x * math.sin(a) + y * math.cos(a); l, r = SHY[who]; k.setdefault("front", 1)
    return F(305 - X, Y - l, **k) if lado == "L" else F(X - 888, Y - r, **k)
def PH(who, foot, face, L, R, **k):
    d = dict(who=who, id=k.pop("id", who), foot=foot, face=face, pose=dict(L=L, R=R)); d.update(k); d.setdefault("zBias", .30); return d
# ---- sitios ----
N = [1.2, .80, -9.4]; n = lambda x, y, z: [round(N[0] + x, 3), round(N[1] + y, 3), round(N[2] + z, 3)]
PISO = .12                                   # suelo del nido (encima de las tablas)
BOCA = n(1.02, .72, .97); ANI = n(1.02, .60, .99)   # rendija de la caja y fondo de la anilla que cuelga
PZ = [-.12, -.10, .25]                       # pescador de pie en la banqueta
AMT = n(-.72, PISO, -.12); AMC = n(-.14, PISO, .45); AMB = n(.46, PISO + .22, -.32); AYU = n(-1.05, PISO, -.42)   # ametrallador: en el arma / junto a la caja abierta / detras de la caja cerrada (subido a un cajon); ayudante
NIDO = ["sN_", "ametN", "tapaN", "cajaN", "chapaN", "postN", "redN", "pizN", "colgN", "boteN", "montonN", "dentro", "sueloN"]
ROT = -80
def pesc(face, pm, L=None, **k):   # tumbado boca arriba con la cabeza en el saco (izquierda); pm = [x,y] del mundo de la mano del hilo. Cabeza en foot.x-.86
    f = k.pop("foot", [.58, .13, .22]); k.setdefault("mano", dict(R=dict(hilo=1)))
    return PH("pz", f, face, L or M("pz", f, [f[0] - .42, .20], "L", ROT), M("pz", f, pm, "R", ROT), rot=ROT, tumba=round(math.sin(ROT * pi / 180), 3), suelo=-.10, head=k.pop("head", [0, 0, 60]), **k)
def hilo(a, b=ANI, bri=None, px=4.5, **k):   # del dedo al barro, por el hueco de los sacos, hasta la caja
    return dict(pts=[a, [.36, None, -2.0], [.62, None, -4.4], [1.05, None, -6.3], [1.75, None, -8.1], b], px=px, **({} if bri is None else dict(bri=bri)), **k)
def rafaga(m, t, j=0): return [dict(t="disparo", p=m, p2=t, r=70), dict(t="bala", p0=[m[0] + (t[0] - m[0]) * .35, m[1] + (t[1] - m[1]) * .35, m[2] + (t[2] - m[2]) * .35], p1=[m[0] + (t[0] - m[0]) * .6, m[1] + (t[1] - m[1]) * .6, m[2] + (t[2] - m[2]) * .6], w=9, s=.35)]
S = []
def E(name, p, l, fov, chars, mood="tarde95", **k):
    hide = list(k.pop("hide", [])); offs = k.pop("offs", {})
    if not any(c.get("rot") == ROT for c in chars): hide.append("camaP")          # el saco-almohada solo sale cuando esta tumbado
    if "tapaN" not in k.get("rot", {}): offs = dict(offs, montonN=[0, -.09, 0])     # con la tapa cerrada el monton baja un poco
    S.append(dict(name=name, p=p, l=l, fov=fov, t=k.pop("t", 2.0), mood=mood, chars=chars, hide=hide, offs=offs, **k))
ABRE = dict(tapaN=[-1.72, 0, 0]); SINH = ["dentro"]
MUZ = n(-.64, .94, 1.55)
# 1 gancho: el pescador con la ultima granada en alto, CON la anilla; detras, el nido disparando
P1 = [-.34, -.10, .25]
E("01_gancho", [-.02, .75, 3.95], [.0, 1.13, -1], 42, [PH("pz", P1, "k_chulo", F(70, 230), M("pz", P1, [.10, 1.40], "R"), oR=dict(k="granada", s=1.35, rr=10, gy=-140), lean=-4, look=[.2, 0]), PH("am", AMT, "k_carcajada", M("am", AMT, n(-1.0, 1.0, .1), "L"), M("am", AMT, n(-.72, 1.0, .1), "R"))], hide=SINH, fx=rafaga(MUZ, [1.3, 1.3, 3]))
# 2 el sargento se tira de los pelos; la granada ya va por el aire
C = [-.62, -.10, .05]; P2 = [.30, -.10, .35]
E("02_sargento", [-.10, 1.34, 4.6], [-.10, 1.05, -1], 46, [PH("sz", C, "k_rabia", M("sz", C, [-1.02, 1.62], "L"), M("sz", C, [-.18, 1.66], "R"), oL=dict(k="mechon", s=1), oR=dict(k="mechon", s=1), talk=.9, lean=3), PH("pz", P2, "k_chulo", F(60, 250), M("pz", P2, [.78, .98], "R"), lean=5, look=[.6, -.4])], hide=SINH, obj3=[dict(k="granL", p=[.72, 2.95, -4.2], r=[.4, .3, -.8], s=2.1)], fx=[dict(t="rastro", pts=[[.80, 1.05, .1], [.82, 1.8, -1.2], [.78, 2.5, -2.8], [.72, 2.9, -4.1]], w=9, a=.8)])
# 3 «Prestada»: guino, y el hilo que brilla desde su mano hasta la granada
P3 = [-.20, -.10, .25]
E("03_prestada", [.10, 1.14, 3.45], [.08, 1.0, -1], 42, [PH("pz", P3, "k_guino", F(60, 240), M("pz", P3, [.42, .62], "R"), oR=dict(k="carrete", s=1.1), lean=3)], hide=SINH, obj3=[dict(k="granB", p=[.52, 2.62, -4.0], r=[.5, .2, -.9], s=2.0)], hilo=[dict(pts=[[.42, .68, .28], [.52, 1.55, -1.9], [.46, 2.62, -3.9]], sag=-.05, px=5, bri=.4, brw=.12)])
# 4 se tumba en el barro y se enrolla el hilo
E("04_se_tumba", [-.02, 1.05, 3.55], [.0, .55, -.8], 42, [pesc("k_chulo", [.30, .78])], hide=SINH, hilo=[hilo([.30, .78, .2], n(1.02, .72, 1.0), bri=.12)])
# 4b primer plano de la mano: hilo enrollado, con el dueno al lado
E("04b_mano_hilo", [-.06, .72, 2.72], [-.06, .42, -.6], 34, [pesc("k_orgullo", [.20, .66], mano=dict(R=dict(hilo=1, k=1.9)))], hide=SINH, hilo=[hilo([.20, .66, .1], n(1.02, .72, 1.0), bri=.06, px=7)])
# 5 los burlones, de pie detras de el
U1 = [.92, -.10, -.34]; U2 = [.28, -.10, -.42]
E("05_burlones", [.20, 1.25, 4.95], [.20, .82, -.8], 46, [PH("u2", U2, "k_contento", M("u2", U2, [-.12, .95], "L"), M("u2", U2, [.60, .86], "R"), talk=.9, lean=-6, look=[-.7, .4], oL=dict(k="taza", s=1)), PH("u1", U1, "k_carcajada", M("u1", U1, [.62, .60], "L"), M("u1", U1, [1.24, .60], "R"), lean=5), pesc("k_orgullo", [-.02, .74], foot=[.36, .13, .42])], hide=SINH + ["cajaVacia"], hilo=[hilo([-.02, .74, .4], n(1.02, .72, 1.0))])
# 6 el ametrallador las caza al vuelo y las devuelve
A6 = n(-.06, PISO, .10)
E("06_caza_al_vuelo", [N[0] - .10, 2.75, -3.7], [N[0] - .10, 2.12, -9.4], 46, [PH("yu", AYU, "k_contento", M("yu", AYU, n(-1.40, 1.15, 0), "L"), M("yu", AYU, n(-.72, 1.18, 0), "R")), PH("am", A6, "k_carcajada", M("am", A6, n(-.70, 1.62, 0), "L"), M("am", A6, n(.62, 1.52, 0), "R"), lean=5, look=[.6, -.6], oR=dict(k="granada", s=1.0, anilla=0, rr=-12, gy=-190))], hide=SINH, obj3=[dict(k="granS", p=[N[0] - .62, 3.55, -7.2], r=[1, .2, 2], s=1.5)] + [dict(k="humo3", p=n(.66 + .03 * i, 2.08 + .10 * i, .2), s=.20 + .05 * i, o=.8 - .12 * i, col="#f4ece6") for i in range(5)], fx=[dict(t="rastro", pts=[n(-.70, 1.75, .2), [N[0] - .74, 2.95, -8.4], [N[0] - .64, 3.45, -7.4]], w=9, a=.8)])
# 7 llega rebozada y con la anilla puesta
A7 = n(-.16, PISO, .10)
E("07_con_anilla", [N[0] + .14, 2.20, -5.0], [N[0] + .14, 1.92, -9.4], 40, [PH("am", A7, "k_sorpresa", F(120, 260), M("am", A7, n(.60, 1.12, 0), "R"), oR=dict(k="granada", s=1.35, barro=1, rr=8, gy=-190), look=[.8, .1])], hide=SINH)
# 8 se parte de risa y la guarda
E("08_la_guarda", [N[0] + .34, 2.80, -4.35], [N[0] + .34, 1.80, -9.2], 44, [PH("yu", AYU, "k_carcajada", F(40, 300), F(60, 200)), PH("am", AMC, "k_carcajada", M("am", AMC, n(-.62, .85, 0), "L"), M("am", AMC, n(.80, 1.12, .1), "R"), oR=dict(k="granada", s=1.15, barro=1, rr=20, gy=-190), lean=6)], hide=SINH, rot=ABRE)
# 9 «¡Tira ya!» · «Todavia no»
S9 = [.74, -.10, -.22]
E("09_tira_ya", [.02, 1.30, 4.5], [.02, .95, -.8], 46, [PH("sz", S9, "k_preocupado", M("sz", S9, [.30, 1.08], "L"), M("sz", S9, [.40, 1.04], "R"), talk=.9, lean=-13, look=[-.8, .5]), pesc("k_orgullo", [-.02, .74], foot=[.40, .13, .42])], hide=SINH, hilo=[hilo([-.02, .74, .4], n(1.02, .72, 1.0))])
# 10 la tapa se cierra: el hilo pillado
E("10_tapa_cerrada", [N[0] + .78, 2.25, -5.35], [N[0] + .78, 1.78, -9.2], 41, [PH("am", AMB, "k_malvado", M("am", AMB, n(.02, 1.0, 0), "L"), M("am", AMB, n(1.42, 1.0, 0), "R"), lean=4)], hilo=[dict(pts=[ANI, n(.92, .10, 1.5), [1.75, None, -7.7], [1.3, None, -6.6]], px=6, bri=.12, brw=.10)])
# 11-12 «Veras»: la chispa sola y la chispa en la caja
VE = [199.62, 0, -.25]
E("11_chispa_sola", [199.98, 1.30, 4.05], [200.0, .92, -1.2], 45, [PH("ve", VE, "k_contento", F(70, 230), M("ve", VE, [200.24, .92], "R"), oR=dict(k="bengala", s=1.0, r=16), look=[.6, .3])], "noche95", hide=["cajaF"], obj3=[dict(k="chispa3", p=[200.28, .12, .55], s=.34, o=1), dict(k="chispa3", p=[200.28, .12, .55], s=.13, o=1, col="#ffffff")] + [dict(k="humo3", p=[200.29 + .015 * i, .22 + .08 * i, .5], s=.08 + .03 * i, o=.55 - .08 * i, col="#d8d4ee") for i in range(5)], vela=[200.2, 1.45, .3], velaI=3)
E("12_caja_fuegos", [200.0, 1.45, 4.9], [200.1, 1.80, -1.6], 54, [PH("ve", [199.36, 0, -.1], "k_sorpresa", M("ve", [199.36, 0, -.1], [198.98, 1.12], "L"), M("ve", [199.36, 0, -.1], [199.76, 1.12], "R"), lean=-9, look=[.8, -.2])], "noche95", obj3=[dict(k="cohete3", p=[200.62 + x, y, -.35 + z], d=[x * .6, 1, z], s=1.3) for x, y, z in [(-.42, 1.7, .1), (.10, 2.3, 0), (.42, 1.45, .1), (-.05, 1.15, .2)]] + [dict(k="chispa3", p=[200.62 + (H_(i) - .5) * 1.0, .55 + .7 * H_(i, 1) ** 2, -.2 + .4 * H_(i, 2)], s=.22 + .4 * H_(i, 3), o=.55, col=["#ffb040", "#ff7a40", "#ffd070"][i % 3]) for i in range(14)] + [dict(k="humo3", p=[200.62 + (H_(i, 5) - .5) * 1.6, .5 + .7 * H_(i, 6), -.9], s=.6 + .5 * H_(i, 7), o=.4, col="#b8a8e0") for i in range(9)],
  fx=[dict(t="palmera", p=[199.0, 4.55, -5], r=1.25, u=.55, col="255,110,120"), dict(t="palmera", p=[201.6, 4.55, -6], r=1.45, u=.6, col="90,200,255"), dict(t="palmera", p=[200.3, 3.55, -5], r=.85, u=.5, col="255,205,70"), dict(t="palmera", p=[200.62, .75, -.2], r=.55, u=.35, col="255,200,90")], vela=[200.6, 1.2, .5], velaI=4)
# 13 el tiron: los dos en el mismo plano, con el hilo entero
E("13_tira", [-.02, 1.38, 3.85], [.24, .90, -1.6], 43, [pesc("k_malvado", [.16, .80], foot=[.56, .13, .34], mano=dict(R=dict(hilo=1, k=1.4))), PH("am", n(.45, PISO + .22, -.35), "k_contento", F(60, 200), F(60, 200)), PH("yu", AYU, "k_contento", F(40, 300), F(60, 200))], hilo=[dict(pts=[[.16, .80, .3], ANI], sag=.10, n=50, suave=0, bri=.45, brw=.16, px=5)])
# 14 momento especial A: clic. La anilla sale por la rendija
E("14_ME_clic", [N[0] + .74, 2.05, -5.5], [N[0] + .74, 1.66, -9.1], 40, [PH("am", AMB, "k_sorpresa", M("am", AMB, n(.02, 1.0, 0), "L"), M("am", AMB, n(1.42, 1.0, 0), "R"), look=[.5, .9], lean=4)], hide=["dentroA"], obj3=[dict(k="anilla", p=n(1.0, .82, 1.45), r=[.15, .35, .45], s=2.0)], hilo=[dict(pts=[n(1.0, .74, 1.45), n(.72, .40, 2.1), n(.3, .20, 3.0)], px=6, bri=.2, brw=.2)], fx=[dict(t="brillo", p=n(1.13, .84, 1.47), r=50), dict(t="chispa", p=n(1.02, .74, 1.0), r=26)])
# 15 momento especial B: ¿cual?
Y15 = n(-1.12, PISO, -.30)
E("15_ME_busca", [N[0] + .24, 2.95, -4.1], [N[0] + .24, 1.88, -9.4], 45, [PH("yu", Y15, "k_miedo", M("yu", Y15, n(-1.36, 1.42, 0), "L"), M("yu", Y15, n(-.66, 1.42, 0), "R")), PH("am", AMC, "k_miedo", M("am", AMC, n(-.66, 1.10, 0), "L"), M("am", AMC, n(.72, 1.05, 0), "R"), oL=dict(k="granada", s=1.0, rr=-14, gy=-190), oR=dict(k="granada", s=1.0, rr=14, gy=-190), lean=9, look=[.8, .6])], hide=SINH, rot=ABRE, obj3=[dict(k="granL", p=n(x, y, z), r=[a, a * 1.7, a * .6], s=1.2) for x, y, z, a in [(.58, 1.92, .5, .5), (1.12, 2.02, .4, 1.9), (1.52, 1.55, .5, 3.1)]], fx=[dict(t="conc", a=.3)])
# 16 momento especial C: el nido salta entero, por piezas
def bola(nn, sd, r0, r1, y0, y1): return [(math.cos(i / nn * 2 * pi + H_(i, sd)) * (r0 + (r1 - r0) * H_(i, sd + 1)), y0 + (y1 - y0) * H_(i, sd + 2), math.sin(i / nn * 2 * pi + H_(i, sd)) * (r0 + (r1 - r0) * H_(i, sd + 1))) for i in range(nn)]
offs = dict(ametN=[.95, 4.2, 1.2], chapaN=[-1.0, 3.4, -.2], postN_i=[-1.1, 1.5, .2], postN_d=[1.5, 2.2, .2], pizN=[-1.0, 1.7, .6], colgN=[.3, 1.6, .2], boteN0=[-.7, 2.9, .8], boteN1=[.4, 2.5, .8], tapaN=[.7, 2.5, .6], cajaN=[.35, .75, .3]); rot = dict(ametN=[.5, .9, .9], chapaN=[.5, .2, .45], postN_i=[0, 0, .7], postN_d=[.2, 0, -.9], pizN=[.3, .3, .6], boteN0=[.5, 0, 1], boteN1=[.4, .5, -.9], tapaN=[-.7, .4, -.6], cajaN=[.2, .1, -.25])
for i in range(47):
    a = H_(i, 31) * 2 * pi; k = f"sN_{i:02d}"; offs[k] = [round(math.cos(a) * (.6 + 1.9 * H_(i, 32)), 2), round(.3 + 4.4 * H_(i, 33) ** 1.3, 2), round(math.sin(a) * .9 + .3, 2)]; rot[k] = [H_(i, 34) * 3, H_(i, 35) * 3, H_(i, 36) * 3]
P16 = [-.12, -.10, .35]
E("16_ME_bum", [.10, 1.40, 4.5], [.42, 1.74, -3], 48, [PH("am", n(-.15, 3.35, .9), "k_sorpresa", F(230, -520), F(240, -500), rot=14, air=3, noCast=1, zBias=1.2), PH("yu", n(-1.55, 2.3, .5), "k_dolor", F(200, -420), F(240, -430), rot=-24, air=2, noCast=1, zBias=1.2), PH("pz", P16, "k_orgullo", F(60, 220), M("pz", P16, [.42, .60], "R"), mano=dict(R=dict(hilo=1, k=1.5)))], hide=["montonN", "dentro", "redN", "sueloN", "postN_a"], offs=offs, rot=rot,
  obj3=[dict(k="chispa3", p=n(x, y, z * .6 + .2), s=round(1.3 + 1.6 * H_(i, 9), 2), o=.27, nd=1, col=["#ffa63a", "#ff7a2a", "#ffd070"][i % 3]) for i, (x, y, z) in enumerate(bola(44, 1, 0, 1.6, .3, 2.4))] + [dict(k="humo3", p=n(x, y, z - 1.2), s=round(1.4 + 1.3 * H_(i, 8), 2), o=.85, nd=1, col=["#f0b890", "#b8909c", "#7c6276"][i % 3]) for i, (x, y, z) in enumerate(bola(30, 5, .9, 2.4, .7, 3.2))] + [dict(k="terronG", p=n(x, y, z), s=round(.6 + 1.0 * H_(i, 7), 2), r=[H_(i) * 6, H_(i, 2) * 6, 0]) for i, (x, y, z) in enumerate(bola(30, 23, 1.0, 3.2, .4, 5.0))] + [dict(k="granL", p=n(x, y, z), s=1.2, r=[H_(i) * 6, H_(i, 2) * 6, 0]) for i, (x, y, z) in enumerate(bola(9, 13, .8, 2.6, 1.0, 4.6))] + [dict(k="tabla3", p=n(x, y, z), s=1, r=[H_(i) * 6, H_(i, 2) * 6, H_(i, 4) * 6]) for i, (x, y, z) in enumerate(bola(8, 17, .8, 2.8, .8, 4.4))], fx=[dict(t="conc", a=.35)])
# 17 la anilla vuelve a saltitos por el hilo
HUMO = [dict(k="humo3", p=n(-1.2 + 2.6 * H_(i, 1), .3 + 3.6 * i / 26, -.4), s=1.2 + 1.8 * i / 26, o=.75, col=["#a88a98", "#8a6e80", "#c8a8b0"][i % 3]) for i in range(26)] + [dict(k="chispa3", p=n(-1.2 + 2.4 * H_(i, 3), .15 + .5 * H_(i, 4), .4), s=.4 + .5 * H_(i, 5), o=.9, col="#ff9a40") for i in range(14)]
SAL = [[.52, .02, -2.6], [.50, .55, -2.0], [.50, .0, -1.45], [.47, .60, -.95], [.46, .10, -.62], [.42, .66, -.30]]
E("17_vuelve", [-.02, 1.06, 3.5], [.0, .60, -.8], 42, [pesc("k_contento", [.14, .70], mano=dict(R=dict(hilo=1, k=1.5)), look=[.7, 0])], hide=NIDO, offs=dict(craterN=[0, 60, 0]), mood="humo95", obj3=[dict(k="anilla", p=[.44, .74, -.30], r=[.1, .4, .45], s=1.75)] + [dict(k="terronP", p=[.50 + (H_(i) - .5) * .4, .04 + .26 * H_(i, 1), -.95 + (H_(i, 2) - .5) * .4], s=.7 + .6 * H_(i, 3), r=[i, i, 0]) for i in range(10)] + HUMO, hilo=[dict(pts=[[.14, .70, .28], [.28, .70, .0], [.43, .72, -.30]], sag=.03, px=5, bri=.5, brw=.2)], fx=[dict(t="rastro", pts=SAL, w=8, a=.75), dict(t="brillo", p=[.53, .74, -.28], r=36)])
# 18 final: anilla en el dedo y el sargento con el quepis en el pecho
S18 = [.56, -.10, -.02]; P18 = [-.42, -.10, .28]
E("18_final", [.04, 1.34, 4.35], [.04, 1.02, -1], 46, [PH("sz", S18, "k_preocupado", M("sz", S18, [.20, .92], "L"), M("sz", S18, [.70, .78], "R"), singorra=1, oR=dict(k="quepis", s=1.1, r=10), look=[-.8, .4], lean=-5, talk=.5), PH("pz", P18, "k_orgullo", F(50, 230), M("pz", P18, [.04, .80], "R"), mano=dict(R=dict(anilla=1, hilo=2, k=2.0)), lean=3)], hide=NIDO, offs=dict(craterN=[0, 60, 0]), mood="humo95", obj3=HUMO, fx=[dict(t="brillo", p=[.12, .92, .3], r=34)])
E("18b_mano_anilla", [-.25, 1.0, 3.5], [-.25, .76, -.6], 34, [PH("pz", P18, "k_guino", F(50, 230), M("pz", P18, [.05, .80], "R"), mano=dict(R=dict(anilla=1, hilo=2, k=2.3)), lean=3)], hide=NIDO, offs=dict(craterN=[0, 60, 0]), mood="humo95", obj3=HUMO, fx=[dict(t="brillo", p=[.12, .93, .5], r=48)])
if __name__ == "__main__": print(json.dumps(S))
