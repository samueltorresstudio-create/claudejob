# boc97.py — BOCETOS del 97 (El tapón): python3 boc97.py > stb.json ; luego stills.js. Una foto por momento del guion y tres del momento especial.
import json, math, random, sys
pi = math.pi
def H_(i, s=0): return random.Random(i * 7919 + s * 104729).random()
HH = dict(po=1.18, sg=1.44, f1=1.32, f2=1.34, ca=1.42, m1=1.10, m2=1.10, m3=1.02, fr=1.30)
_PH = dict(po=(300, 800), sg=(820, 940), f1=(460, 800), f2=(760, 800), ca=(330, 840), m1=(420, 700), m2=(700, 740), m3=(420, 520), fr=(420, 780))
SHY = {k: (2100 - p - h + 194, 2100 - p - h + 204) for k, (p, h) in _PH.items()}
F = lambda x, y, **k: dict(d=[round(x, 1), round(y, 1)], hand="fist", **k)
def M(who, foot, P, lado, rot=0, **k):      # mano a un punto del mundo [x, y] (en el plano del personaje, cámara de frente)
    s = 1700 / HH[who]; a = -rot * pi / 180; x = (P[0] - foot[0]) * s; y = -(P[1] - foot[1]) * s
    X = 595 + x * math.cos(a) - y * math.sin(a); Y = 2100 + x * math.sin(a) + y * math.cos(a); l, r = SHY[who]; k.setdefault("front", 1)
    return F(305 - X, Y - l, **k) if lado == "L" else F(X - 888, Y - r, **k)
def PH(who, foot, face, L, R, **k):
    d = dict(who=who, id=k.pop("id", who), foot=foot, face=face, pose=dict(L=L, R=R)); d.update(k); d.setdefault("zBias", .30); return d
W0, W1 = -.15, .12                                             # agua: cintura y pecho
PIE = dict(po=-.51, sg=-1.01, f1=-.66, f2=-.95)                # pies bajo el agua (el pocero va subido a un cajon)
def AG(who, x, z, face, L, R, dy=0, **k): f = [x, PIE[who] + dy, z]; return PH(who, f, face, L if isinstance(L, dict) else M(who, f, L, "L"), R if isinstance(R, dict) else M(who, f, R, "R"), agua="A", **k)
BAR = [0, .75]
S = []; TBR = ["tabR0", "tabR1", "tabR2", "tabR3"]
def E(name, p, l, fov, chars, mood="lluvia97", **k): S.append(dict(name=name, p=p, l=l, fov=fov, t=k.pop("t", 2.0), mood=mood, chars=chars, **k))
LL = lambda c, n=150, **k: dict(t="lluvia", c=c, n=n, s=.37, **k)
CORRE = dict(L=[-150, -10], R=[170, -130], rotL=0, rotR=24); CORRE2 = dict(L=[190, -8], R=[-140, -110], rotL=0, rotR=20); FRENTE = dict(L=[-10, 0], R=[24, -170]); FRENTE2 = dict(L=[-24, -160], R=[10, 0])
A0 = dict(A=dict(y=W0)); A1 = dict(A=dict(y=W1)); RB = .65; BARY = -.42
def flot(x, z, y, r=0): return dict(k="flotador", p=[x, y + .035, z], r=[.05, r, .04])
def terr(L, s=1.0): return [dict(k="terrG" if i % 3 == 0 else "terr", p=p, s=round(s * (.8 + .5 * H_(i, 5)), 2), r=[i, i * 2, 0]) for i, p in enumerate(L)]
if len(sys.argv) > 1 and sys.argv[1] == "prueba":
    E("t1_cintura", [-.5, 1.05, 4.0], [.12, .25, 0], 44, [AG("sg", .52, -.35, "k_rabia", [.10, .45], [.95, .5], talk=.8), AG("po", -.42, .55, "k_orgullo", [-.70, .15], [-.12, .15]), AG("f1", -.75, -1.6, "k_carcajada", F(60, 200), F(60, 200))], agua=dict(A=dict(y=W0)))
    PB=[0,-.62,.62]
    E("t2_barril", [-.05, 2.55, 3.1], [.05, -.05, .30], 44, [AG("sg", .82, -.62, "k_sorpresa", [.45, .55], F(60, 250), moj=1), PH("po", PB, "k_orgullo", F(120, 200), F(120, 200), zBias=.2, oR=dict(k="pala", s=.8, rr=-20))], agua=dict(A=dict(y=W1)), bar=[0, .75, .65], pos=dict(barril=[0, -.42, .75], fondoB=[0, -.50, .75]))
    E("t3_corte", [.1, -.9, 7.0], [.1, -1.15, 0], 46, [PH("po", [0, -.93, .72], "k_orgullo", M("po", [0, -.93, .72], [-.3, -.1], "L"), M("po", [0, -.93, .72], [.25, -.3], "R"), zBias=.12), AG("sg", .85, -.2, "k_preocupado", F(60, 200), F(60, 200))], agua=dict(A=dict(y=W1)), bar=[0, .75, .65], corte=1, maqueta=1, pos=dict(barril=[0, -.36, .75]))
    E("t4_salon", [6.9, -2.95, 4.1], [6.9, -3.1, -1], 46, [PH("ca", [6.95, -4.0, -.35], "k_orgullo", F(60, 200), F(60, 200))], agua=dict(A=dict(y=W1)))
    E("t5_vista", [6, 3.5, 14], [2.6, -1.6, 0], 50, [], agua=dict(A=dict(y=W1)), maqueta=1)
    E("t6_bano", [200, 1.2, 4.2], [200, .7, 0], 44, [], "casa97", agua=dict(T=dict(y=.72, llu=0)))

def tun(x): return -3.10 if x < 1.15 else -3.10 - .80 * (lambda t: t * t * (3 - 2 * t))(max(0, min(1, (x - 1.15) / 4.65)))
if len(sys.argv) < 2 or sys.argv[1] != 'prueba':
    # 1 gancho: cava en el agua; detras, en el arbol, el francotirador apunta
    PO = -.20; ZP = .50
    FR0 = [3.22, 1.36, -4.68]; FR1 = [3.22, 1.62, -4.68]
    E("01_gancho", [-.92, .84, 3.20], [.66, .58, -1.2], 47, [AG("po", PO, ZP, "k_chulo", [PO - .34, .10], [PO + .27, .24], oR=dict(k="pala", s=1.55, rr=66, tierra=1), look=[-.3, .2]), PH("fr", FR1, "k_malvado", M("fr", FR1, [2.88, 2.32], "L"), M("fr", FR1, [3.26, 2.32], "R"), oR=dict(k="fusil97", s=1.2, rr=-10), look=[-.8, .4])], agua=A0, fx=[dict(t="salpica", p=[PO - .80, W0, ZP + .1], r=.18, u=.45)], obj3=terr([[PO - .62, .56, ZP], [PO - .80, .38, ZP + .1]], .7), rain=1)
    # 1b el francotirador, bien instalado
    E("01b_francotirador", [1.60, 2.55, -.50], [3.14, 2.18, -4.9], 38, [PH("fr", FR0, "k_malvado", M("fr", FR0, [2.86, 2.05], "L"), M("fr", FR0, [3.28, 2.04], "R"), oR=dict(k="fusil97", s=1.6, rr=-3), look=[-.8, .3])], agua=A0, rain=1)
    # 2 el sargento le tira el cubo
    E("02_cubo", [-.10, 1.05, 4.15], [.02, .48, -.6], 46, [AG("sg", .52, -.35, "k_rabia", [.08, .66], [.96, .70], talk=.9, moj=.8, lean=-5), AG("po", -.38, .50, "k_orgullo", [-.66, .10], [-.12, .16], oR=dict(k="pala", s=1.35, rr=16), head=[0, 14, -3])], agua=A0, flota=dict(cuboF=[-.30, .62, .3, 2.45, 1.32], botaF=0), fx=[dict(t="salpica", p=[-.38, .80, .55], r=.20, u=.55, n=16)], rain=1)
    # 3 «No sobra agua. Esta mal colocada»
    E("03_mal_colocada", [.16, .82, 3.70], [.08, .38, -.4], 44, [AG("sg", .55, -.75, "k_preocupado", F(70, 230), F(60, 260), moj=1.6, lean=3, look=[-.6, .4]), AG("po", -.22, .55, "k_orgullo", [-.40, .26], [.0, .10], talk=.9, oR=dict(k="pala", s=1.4, rr=14), head=[0, 16, -4])], agua=A0, flota=dict(cuboF=[.95, .2, .2, .5]), rain=1)
    # 4 muerde el palo y escucha con los dientes
    E("04_muerde", [.26, .74, 3.10], [.05, .30, 0], 40, [AG("po", .02, .45, "k_malvado", [-.13, .06], [.42, .36], muerde=900, look=[.8, -.2], head=[0, 0, 3])], flota=dict(cuboF=[-.85, -1.3, .2, .5], botaF=0), agua=dict(A=dict(y=W0, b=[[.02, .62, .06, .06]])), fx=[dict(t="temblor", p=[.03, .10, .62], r=62)], rain=1)
    # 5 los burlones
    E("05_burlones", [.02, 1.22, 4.95], [.02, .44, -.6], 48, [AG("f2", .10, -.75, "k_carcajada", F(70, 150), [.50, .70], oR=dict(k="paraguas", s=1.35, rr=8), lean=-3), AG("f1", .74, -.05, "k_carcajada", [.36, .30], [1.06, .28], rx=.35, sinOnda=1, lean=4, look=[-.7, .3]), AG("po", -.62, .70, "k_malvado", [-.77, .06], [-.23, .36], muerde=900, look=[.7, -.3])], flota=dict(cuboF=[-.95, -1.9, .2, .5]), agua=dict(A=dict(y=W0, b=[[.74, -.05, .60, .60]])), obj3=[flot(.74, -.05, W0)], rain=1)
    # 6 el capitan bosteza mirando el reloj
    CA = [6.95, -3.74, -.80]
    E("06_capitan", [6.70, -2.60, 3.15], [6.84, -3.02, -1.0], 48, [PH("ca", CA, "k_orgullo", M("ca", CA, [6.48, -3.02], "L"), M("ca", CA, [7.44, -2.92], "R"), bosteza=1, oL=dict(k="tazaC", s=1.05), oR=dict(k="reloj", s=1.35, rr=8), zBias=.25, look=[.5, .3])], agua=A1, rain=3)
    # 7 el agua al pecho; barril sin fondo y sigue cavando, en seco
    PB = [0, -.66, .62]
    E("07_barril", [-.04, 2.62, 3.35], [.04, .10, .10], 46, [AG("sg", .84, -.62, "k_sorpresa", [.50, .52], F(60, 250), moj=1.8, look=[-.5, .6]), AG("f1", -.70, -1.25, "k_sorpresa", F(120, 60), F(120, 60), dy=.25, sinOnda=1, rx=.35, look=[.5, .6]), PH("po", PB, "k_chulo", M("po", PB, [-.22, .0], "L"), M("po", PB, [.30, .12], "R"), zBias=.2, oR=dict(k="pala", s=1.35, rr=58, tierra=1))], agua=dict(A=dict(y=W1, b=[[-.70, -1.25, .60, .60]])), bar=[0, .75, RB], pos=dict(barril=[0, BARY, .75], fondoB=[0, -.54, .75]), flota=dict(botaF=0, cuboF=[.35, -1.75, .2, .5]), obj3=[flot(-.70, -1.25, W1)] + terr([[-.36, .58, .7], [-.50, .72, .75], [-.62, .50, .8]], .6))
    # 8 toc: madera
    PT = [-.10, -.70, .52]
    E("08_toc", [.02, 2.12, 2.35], [.05, -.36, .46], 36, [PH("po", PT, "k_sorpresa", M("po", PT, [-.26, -.20], "L"), M("po", PT, [.17, -.22], "R"), zBias=.2, oR=dict(k="pala", s=1.0, rr=-10), look=[.5, .8])], agua=A1, bar=[0, .75, RB], hide=["fondoB"], offs={k: [0, 1.10, 0] for k in TBR}, pos=dict(barril=[0, BARY, .75]), flota=dict(botaF=0, cuboF=0), fx=[dict(t="temblor", p=[.20, -.60, .54], r=74), dict(t="polvo", p=[.22, -.62, .54], r=24, col="222,190,140")])
    # 9 «Veras»: la maqueta cortada, trinchera arriba y camara de polvora abajo
    HO = [0, -1.66, .70]
    COR = dict(bar=[0, .75, RB], corte=1, maqueta=1, hoyo=1); COR0 = dict(COR, corte=0)
    def min_(who, x, face, L, R, dy=0, z=1.22, **k): f = [x, None, z]; f[1] = round(tun(x) + .05 + dy, 3); return PH(who, f, face, L if isinstance(L, dict) else M(who, f, L, "L"), R if isinstance(R, dict) else M(who, f, R, "R"), **k)
    E("09_veras_camara", [.42, -1.02, 7.55], [.42, -1.10, 0], 45, [PH("po", HO, "k_sorpresa", F(90, 200), M("po", HO, [.30, -.98], "R"), zBias=.12, oR=dict(k="pala", s=.8, rr=-8), look=[0, .9]), AG("sg", .98, 1.70, "k_preocupado", F(60, 200), F(60, 200), moj=1.8), min_("m1", .18, "k_malvado", [-.06, -2.62], [.42, -2.62], lean=-4, H=1.02), min_("m3", 1.45, "k_contento", [1.24, -2.62], [1.67, -2.62], legIK=CORRE, H=.94)], agua=A1, pos=dict(barril=[0, BARY, .75]), obj3=[dict(k="polv3", p=[.74, -2.80, .95], r=[0, .3, 0], s=1.1)], rain=2, **COR)
    # 10 el tunel baja hasta la trinchera enemiga
    E("10_veras_tunel", [4.45, -1.65, 13.6], [4.45, -2.05, 0], 47, [min_("m2", 2.55, "k_malvado", F(80, 60), F(160, 100), legIK=CORRE, H=.96), min_("m1", 3.7, "k_malvado", [3.45, -3.08], [3.95, -3.08], H=1.0), min_("m3", 4.85, "k_contento", F(120, 60), F(80, 200), legIK=CORRE2, H=.94), PH("ca", CA, "k_orgullo", M("ca", CA, [6.40, -3.05], "L"), F(60, 200), oL=dict(k="tazaC", s=1.05), zBias=.25), PH("fr", FR0, "k_malvado", M("fr", FR0, [2.86, 2.16], "L"), M("fr", FR0, [3.22, 2.10], "R"), oR=dict(k="fusil97", s=1.2, rr=-10), look=[-.8, .4])], agua=A1, pos=dict(barril=[0, BARY, .75]), obj3=[], rain=2, **COR)
    # 11 el tapon de la banera
    TB = [199.60, -.06, -.16]
    E("11_banera", [200.02, 1.42, 4.05], [200.02, .74, -.1], 44, [PH("po", TB, "k_contento", M("po", TB, [199.28, .90], "L"), M("po", TB, [200.02, 1.02], "R"), agua="T", rz=.12, rx=.22, zBias=.3, refl=0, look=[.6, .6])], "casa97", agua=dict(T=dict(y=.70, llu=0, amp=.4, rem=[200.05, -.12, .16, .12])), offs=dict(tapon=[.0, .20, .0]), pos=dict(barquito=[200.52, .74, -.16]), hilo=[dict(pts=[[200.02, 1.0, -.10], [200.0, .56, -.02]], sag=0, n=20, suave=0, px=7, col="#dfe4e8", ink="#33383e")])
    # 12 encienden la mecha y corren; arriba se abraza al barril
    PA = [-.46, -.36, 1.45]
    E("12_mecha", [.50, -.95, 8.9], [.50, -1.08, 0], 45, [PH("po", [-.90, -.36, 1.50], "k_malvado", M("po", [-.90, -.36, 1.50], [-.58, .20], "L"), M("po", [-.90, -.36, 1.50], [-.40, .40], "R"), agua="A", lean=8, zBias=.3), AG("sg", .86, 1.60, "k_miedo", F(120, 60), F(120, 60), moj=2), min_("m2", 1.90, "k_miedo", F(230, -160), F(230, -120), legIK=CORRE, lean=7, H=.82), min_("m3", 1.12, "k_miedo", F(230, -100), F(230, -160), legIK=CORRE2, lean=7, H=.94)], agua=A1, pos=dict(barril=[0, -.30, .75]), hide=TBR, fx=[dict(t="chispa", p=[.20, tun(.20) + .10, .95], r=34)], obj3=[dict(k="chispa3", p=[.20, tun(.20) + .12, 1.0], s=.7, o=.9), dict(k="humo3", p=[.12, tun(.2) + .35, .9], s=.3, o=.6), dict(k="humo3", p=[.02, tun(.2) + .58, .9], s=.42, o=.45)], rain=2, **COR)
    # 13 momento especial A: tira. Silencio y remolino
    P13 = [-.36, -.46, .30]
    E("13_ME_tira", [.0, 2.05, 4.1], [.0, .34, .10], 48, [PH("po", P13, "k_esfuerzo", M("po", P13, [.0, .14], "L"), M("po", P13, [.18, .40], "R"), agua="A", lean=-10, zBias=.3), AG("sg", -.70, -2.3, "k_sorpresa", F(200, -260), F(160, -300), moj=2, look=[.4, .8])], agua=dict(A=dict(y=W1 - .03, rem=[.05, 1.12, .36, .75])), hoyo=1, hide=TBR, pos=dict(barril=[.52, .78, -.10]), rot=dict(barril=[.05, .4, -.38]), flota=dict(botaF=0, cuboF=[-.72, 1.25, .2, .7], mesaF=[.6, -3.0, .5, 0]), fx=[dict(t="salpica", p=[.50, W1, .62], r=.2, u=.5)], rain=1)
    # 14 momento especial B: por el tunel, delante de la ola
    FR = 1.25; yT = lambda x: tun(x)
    E("14_ME_tunel", [4.45, yT(4.4) + .62, .66], [1.6, yT(1.6) + .60, .65], 60, [PH("m2", [1.72, yT(1.72) + .05, .64], "k_miedo", F(190, -300), F(190, -340), legIK=FRENTE2, H=.84), PH("m1", [2.15, yT(2.15) + .05, 1.06], "k_miedo", F(170, -330), F(170, -300), legIK=FRENTE, moj=1, H=.84), PH("m3", [2.45, yT(2.45) + .05, .28], "k_sorpresa", F(230, -200), F(230, -240), legIK=FRENTE, H=.80)], "tunel97", chorro=[dict(pts=[[-1.0, yT(0) + .55, .65], [0, yT(0) + .6, .65], [FR - .45, yT(FR) + .66, .65], [FR - .05, yT(FR) + .62, .65], [FR + .22, yT(FR) + .55, .65]], r=[.8, .85, .80, .62, .06], lar=1.2)], esp=[[FR + .10 * H_(i, 1), yT(FR) + .62 + (.60 + .08 * H_(i, 2)) * math.sin(6.2832 * i / 34), .65 + .66 * math.cos(6.2832 * i / 34), round(.09 + .08 * H_(i, 4), 3)] for i in range(34)], hide=["mechaT", "polvora", "cristal", "marcosT"], bgfx=[dict(t="salpica", p=[FR + .4, yT(FR) + .78, .22], r=.34, u=.45, n=18, leng=7), dict(t="salpica", p=[FR + .4, yT(FR) + .78, 1.08], r=.34, u=.5, n=18, leng=7, sem=4)])
    # 15 momento especial C: los escupe en su propia trinchera
    CB = [7.45, -3.86, -.15]
    E("15_ME_chorro", [6.92, -2.55, 4.70], [6.86, -2.98, -.6], 50, [PH("ca", CB, "k_sorpresa", F(260, -260), M("ca", CB, [7.98, -2.70], "R"), lean=10, look=[-.8, 0], moj=1), PH("m3", [6.95, -2.74, .52], "k_miedo", F(230, -260), F(230, -300), rot=-40, noCast=1, moj=1.5, zBias=1.2), PH("m1", [7.00, -2.22, .60], "k_dolor", F(230, -260), F(230, -240), rot=24, noCast=1, moj=1.5, zBias=1.2)], chorro=[dict(pts=[[5.2, -3.32, .66], [5.75, -3.26, .66], [6.35, -3.06, .60], [6.92, -3.14, .50], [7.30, -3.62, .40], [7.42, -4.0, .36]], r=[.40, .40, .36, .33, .35, .46])], esp=[[7.30 + .85 * (H_(i, 1) - .5), -3.92 + .22 * H_(i, 2), .55 + .6 * (H_(i, 3) - .4), round(.04 + .07 * H_(i, 4), 3)] for i in range(0)], agua=dict(A=dict(y=-.6), B=dict(y=-3.88, b=[[7.4, .35, .5, .35]])), hide=["cortB"], fx=[dict(t="salpica", p=[7.40, -3.80, .80], r=.42, u=.55, n=30, leng=8), dict(t="salpica", p=[6.42, -2.80, .8], r=.18, u=.6, n=12)], rain=3)
    # 16 ahora los empapados son ellos
    CE = [6.98, -3.98, -.35]
    E("16_empapados", [6.90, -2.50, 4.75], [6.90, -3.10, -.6], 47, [PH("ca", CE, "k_triste", M("ca", CE, [6.42, -3.20], "L"), F(60, 230), agua="B", moj=2.5, oL=dict(k="tazaC", s=1.1), rx=.36), PH("m2", [7.76, -3.72, -.95], "k_preocupado", F(60, 200), F(60, 200), agua="B", moj=2), PH("m3", [6.18, -4.10, .62], "k_dolor", F(60, 100), F(60, 100), agua="B", moj=2), PH("m1", [7.52, -4.16, .72], "k_triste", F(60, 100), F(60, 100), agua="B", moj=2)], agua=dict(A=dict(y=-.9), B=dict(y=-3.80)), hide=["cortB"], flota=dict(botaF=0, cuboF=[6.02, -.35, .2, .5, 0, -3.74], mesaF=0), obj3=[dict(k="polv3", p=[6.76, -3.76, .95], r=[.5, .4, 1.15], s=1.05)], fx=[dict(t="gota", p=[6.44, -3.30, -.2], r=16)], rain=3)
    # 17 vuelve a llover; el sargento le quita la pala
    SG7 = [.56, -.93, -.10]; PO7 = [-.60, -.93, .02]
    E("17_ni_tocarlo", [.02, 1.72, 4.25], [.02, -.05, .05], 47, [PH("sg", SG7, "k_malvado", M("sg", SG7, [.20, -.16], "L"), M("sg", SG7, [.98, .06], "R"), talk=.7, moj=1.2, look=[-.7, .5], zBias=.2, oR=dict(k="pala", s=1.35, rr=-6)), PH("po", PO7, "k_sorpresa", M("po", PO7, [-.88, -.30], "L"), M("po", PO7, [-.22, -.30], "R"), look=[.7, .1], zBias=.2), PH("f1", [-.62, -.93, -2.6], "k_contento", F(60, 200), F(60, 200), zBias=.2)], "claro97", hoyo=1, hide=TBR, pos=dict(barril=[.60, -.21, -3.9]), flota=dict(botaF=0, cuboF=0, mesaF=0), obj3=[dict(k="brocal", p=[0, -.945, .75], s=1.0)] + [dict(k="charco", p=[x, -.945, z], s=s, r=[0, a, 0]) for x, z, s, a in [[-1.12, 1.15, .6, .3], [.95, 1.0, .7, 2], [-.1, -.95, .95, 1], [.75, -1.9, .8, 0], [-.35, 1.85, .6, 2.4], [-.7, -3.4, .9, .6]]] + terr([[-.72, -.88, .45], [.70, -.88, .42], [-.45, -.88, 1.35], [.52, -.88, 1.32]], .8), rain=1)
    # 18 el hueco del final, sin tocar
    for s in S:
        s.setdefault("flota", {}).setdefault("botaF", 0)            # la bota flotando se lee como un tubo: fuera
        r = s.pop("rain", 0); r, solo = (1, 1) if r == 3 else (r, 0)
        if r: c = [s["l"][0], s["l"][1] + 1.6, -6.5] if solo else s["l"] if r == 1 else [s["l"][0], 1.6, 0]; zc = 2.15 if r == 2 else None; g = dict(zc=zc) if zc else {}; ya = s.get("agua", {}).get("A", {}).get("y", .1); g["w"] = 6 if r == 1 else 11; g["bgfx"] = 1; q = {k: v for k, v in g.items() if k != "bgfx"}; s["bgfx"] = s.get("bgfx", []) + [LL(c, 190, ya=ya, **q)]; s["fx"] = s.get("fx", []) + ([LL([s["l"][0], s["l"][1], 1.6], 46, ya=ya, sem=3, d=3, a=.5, w=3)] if r == 1 and not solo else [])
if __name__ == "__main__": print(json.dumps(S))
