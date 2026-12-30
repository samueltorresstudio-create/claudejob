# boc96.py — BOCETOS del 96: python3 boc96.py > stb.json ; luego stills.js. Una foto por momento del guion (12, 13 y 14 = momento especial).
import json, math, random
def H_(i, s=0): return random.Random(i * 7919 + s * 104729).random()
# altura (H del reparto) y punto de reposo de cada mano, medidos con medir.js
HH = dict(rm=1.28, sa=1.24, bu=1.06, la=1.44, fk=1.68, fq=1.68, ni=1.18, hn=1.04)
SHY = dict(rm=(874, 884), sa=(1134, 1144), bu=(1174, 1184), la=(634, 644), fk=(434, 444), fq=(434, 444), ni=(1074, 1084), hn=(1174, 1184))
F = lambda x, y, **k: dict(d=[round(x, 1), round(y, 1)], hand="fist", **k)
def M(who, foot, P, lado, dx=None, **k):
    """mano en el punto del mundo P (x,y); lado L = izquierda de la pantalla. dx: metros a la derecha DE LA CÁMARA si no mira de frente"""
    s = 1700 / HH[who]; X = 595 + (P[0] - foot[0] if dx is None else dx) * s; Y = 2100 - (P[1] - foot[1]) * s; a, b = SHY[who]
    return F(305 - X, Y - a, **k) if lado == "L" else F(X - 888, Y - b, **k)
def PH(who, foot, face, L=None, R=None, **k):
    d = dict(who=who, id=k.pop("id", who), foot=foot, face=face); 
    if L: d["pose"] = dict(L=L, R=R)
    d.update(k); d.setdefault("zBias", .30); return d
S = []
def E(name, p, l, fov, mood, chars, **k): S.append(dict(name=name, p=p, l=l, fov=fov, t=k.pop("t", 2.0), mood=mood, chars=chars, **k))
PY = 10.0; X1, X2 = 200, 600; NOCAJA = [0, -80, 0]
TODAS = ["hojasF", "hojasP", "hojasR1", "hojasR2", "hojasR3", "hojasR4"]
def fusil(g, r, f=230, s=1.0, pl=0, **k): return dict(arma=dict(g=g, r=r, f=f), oL=dict(k="fusilF", s=s, r=r, pl=pl), **k)
# 1 gancho: el Rey Mago deja la caja en el camino, muy serio; arriba, en su árbol, el francotirador
R1 = [-.34, 0, .80]; C1 = [.44, 0, .72]
fk1 = PH("fk", [.75, PY, -14.0], "k_malvado", id="fk", **fusil([470, 1560], 24, 215))
E("01_gancho", [.12, 1.00, 4.45], [.42, 3.30, -16], 53, "selva", [fk1, PH("rm", R1, "k_chulo", M("rm", R1, [.02, .27], "L", front=1), M("rm", R1, [.30, .40], "R", front=1), lean=14, look=[.3, .2])], pos=dict(cajaB=C1))
# 2 el sargento lo agarra del sombrero
RS = [.42, 0, .55]; SS = [-.50, 0, .75]
E("02_sargento", [.02, 1.35, 4.35], [.12, 1.42, -3], 46, "selva", [PH("rm", RS, "k_chulo", F(40, 330), F(60, 240), lean=-6, head=[-14, 0, -9], look=[-.5, 0]), PH("sa", SS, "k_rabia", F(150, -330), M("sa", SS, [-.12, 1.485], "R", front=1), talk=.9, lean=6, look=[.8, .1]), fk1], pos=dict(cajaB=[1.1, 0, -2.1]))
# 3 de noche, sacándoles brillo
RN = [2.50, 0, 1.45]
E("03_brillo", [2.55, 1.55, 4.55], [2.55, 1.18, 1.2], 45, "noche96", [PH("rm", RN, "k_orgullo", M("rm", RN, [2.36, 1.00], "L", front=1), M("rm", RN, [2.74, 1.06], "R", front=1), oL=dict(k="trapo", s=.75), oR=dict(k="balaM", s=.95, br=1, r=14), lean=2)], pos=dict(cajaB=[3.10, .74, 2.0]), sc=dict(cajaB=[.72, .72, .72]), hide=["cajaT"], vela=[2.3, 1.6, 2.9], velaI=1.1)
# 4 el mote: «¿Y a mí qué me has traído?»
SM = [-1.00, 0, 5.08]; RM_ = [-.44, 0, 4.12]
E("04_mote", [2.6, 1.40, 6.0], [-2.4, 1.18, 3.9], 52, "albaS", [PH("la", [-2.31, 0, 3.70], "k_carcajada", F(60, 200), F(-150, 330, front=1), lean=-6), PH("bu", [-1.72, 0, 4.12], "k_carcajada", F(-120, 200, front=1), F(-140, 210, front=1), lean=5), PH("rm", RM_, "k_orgullo", F(40, 330), F(70, 250), look=[-.4, 0]), PH("sa", SM, "k_malvado", F(60, -10), F(150, -130, front=1), talk=.9, lean=5, look=[.6, 0], cas=3)], pos=dict(cajaB=NOCAJA))
# 5 sube la caja con una cuerda
FC = [1.05, PY, -14.0]; CJ = [.98, 8.72, -13.25]
E("05_cuerda", [.35, 11.0, -8.0], [.92, 10.45, -14], 47, "selva", [PH("fk", FC, "k_contento", M("fk", FC, [.62, 10.92], "L", front=1), M("fk", FC, [1.42, 11.55], "R", front=1), lean=7, look=[0, .6])], pos=dict(cajaB=CJ), fx=[dict(t="cuerda", w=9, col="#d8c394", pts=[dict(hand="fk", near=[1.42, 11.55, -13.9]), dict(hand="fk", near=[.62, 10.92, -13.9]), [CJ[0], CJ[1] + .95, CJ[2]]]), dict(t="cuerda", w=8, col="#d8c394", pts=[[CJ[0] - .46, CJ[1] + .24, CJ[2]], [CJ[0], CJ[1] + .95, CJ[2]], [CJ[0] + .46, CJ[1] + .24, CJ[2]]])])
# 6 asoma un casco con un palo: ¡pam! «Esa no era»
HP = -.70; R6 = [-2.20, HP, 1.80]; S6 = [-1.50, HP, 1.85]; K6 = [-2.70, .80]
E("06_casco", [-2.0, .85, 5.2], [-1.86, 1.42, -2], 56, "selva", [PH("rm", R6, "k_chulo", M("rm", R6, K6, "L", front=1), F(30, 330), oL=dict(k="cascoP", s=.95, h=1, rc=-13), look=[.5, 0]), PH("sa", S6, "k_miedo", F(120, 60), F(110, 40), cas=2, look=[-.6, -.4]), fk1], pos=dict(cajaB=NOCAJA), fx=[dict(t="traza96", p0=[1.2, 11.3, -13.6], p1=[-2.66, 1.35, 1.7], w=15, a=.85), dict(t="chispa", p=[-2.66, 1.35, 1.85], r=52)], obj3=[dict(k="chapa", p=[-2.66 + (H_(i, 1) - .5) * .8, 1.35 + H_(i, 2) * .5, 1.9], r=[i, i * 2, 0], s=.8) for i in range(9)])
# 7 asoma la cafetera: ¡pam! «Esa tampoco»
R7 = [-2.62, HP, 1.80]; S7 = [-3.30, HP, 1.85]; K7 = [-2.02, 1.12]
E("07_cafetera", [-3.35, .85, 5.1], [-1.98, 1.38, -2], 55, "selva", [PH("rm", R7, "k_guino", F(30, 330), M("rm", R7, K7, "R", front=1), oR=dict(k="cafetera", s=.92, h=1, r=-6), look=[-.3, 0]), PH("sa", S7, "k_sorpresa", F(130, -140), F(120, -150), cas=1, look=[.8, -.2])], pos=dict(cajaB=NOCAJA), fx=[dict(t="chispa", p=[-2.16, 1.22, 1.9], r=50)], obj3=[dict(k="chapa", p=[-2.1 + (H_(i, 1) - .5) * .7, 1.35 + H_(i, 2) * .5, 1.9], r=[i, i * 2, 0], s=.8) for i in range(8)])
# 8 el francotirador sonríe y recarga
F8 = [.95, PY, -14.3]
E("08_recarga", [.35, 11.75, -10.1], [1.0, 11.45, -14.6], 41, "selva", [PH("fk", F8, "k_malvado", M("fk", F8, [.72, 11.05], "L", front=1), M("fk", F8, [1.45, 11.55], "R", front=1), oL=dict(k="fusilF", s=.95, r=-16), oR=dict(k="balaM", s=.85, br=1, r=10), look=[.4, .3])], pos=dict(cajaB=[1.95, PY, -14.15]))
# 9 «Verás»: el bombón que pica
N9 = [X1 + .30, .32, -.40]; H9 = [X1 + .92, .34, -.55]
E("09_veras", [X1 + .27, 1.74, 3.8], [X1 + .27, 1.27, -.5], 45, "casa", [PH("hn", H9, "k_carcajada", F(-60, 120, front=1), F(60, 100), lean=6), PH("ni", N9, "k_sorpresa", F(120, -230), M("ni", N9, [X1 + .60, 1.18], "R", front=1), oR=dict(k="bombonM", s=1.0), lean=-4)], hide=["bombonX"], fx=[dict(t="llama96", who="ni", dx=-34, dy=-66, ang=math.pi + .10, L=400, w=140, u=.4)])
# 10 la bala que ha cambiado, abierta: por dentro, rojo
R10 = [2.22, 0, 1.45]; B10 = [2.84, .74, 2.10]
E("10_bala", [2.52, 1.78, 4.3], [2.54, 1.20, 1.4], 41, "noche96", [PH("rm", R10, "k_malvado", M("rm", R10, [2.02, .98], "L", front=1), M("rm", R10, [2.74, 1.58], "R", front=1), lean=4, look=[.7, .1])], pos=dict(cajaB=NOCAJA, balaG=B10, balaGp=[-.06, .68, 0]), rot=dict(balaGp=[0, 0, .22]), sc=dict(balaG=[1.05, 1.05, 1.05]), hide=["balasBanco", "quinque"], rojo=dict(p=[2.84, 1.45, 2.40], i=2.2), vela=[2.2, 1.6, 2.9], velaI=.9, fx=[dict(t="ascua96", p=[2.84, 1.25, 2.1], r=.34, a=.7)])
# 11 apunta y contiene la respiración
F11 = [.45, PY, -14.1]
E("11_apunta", [.80, 11.80, -10.1], [.78, 11.45, -14.4], 42, "selva", [PH("fk", F11, "k_malvado", look=[.7, .3], lean=5, **fusil([520, 1300], 15, 250, 1.2))], pos=dict(cajaB=[2.0, PY, -14.9]))
E("11b_mira", [.6, 11.7, -13.6], [-.05, .92, .5], 8.6, "selva", [PH("sa", [-.05, 0, .55], "k_preocupado", F(130, -60), F(120, -40), cas=1, look=[0, -.6])], pos=dict(cajaB=NOCAJA), fx=[dict(t="mira", cy=860, r=490)], hide=["rama4", "rama3", "rama2"])
# 12 momento especial A: dentro del cañón, la bala se enciende
E("12_ME_dentro", [X2 + 2.3, 3.1, -3.6], [X2 + .05, -.05, -9.3], 48, "tubo", [], rojo=dict(p=[X2, 1.0, -9.4], i=3.5), fx=[dict(t="ascua96", p=[X2, .5, -9.6], r=1.15, a=.75)])
# 13 momento especial B: el cañón se abre como un plátano y la onda arranca las hojas
F13 = [.62, PY, -14.4]
E("13_ME_platano", [1.0, 11.55, -9.4], [1.0, 11.35, -14.4], 50, "selva", [PH("fk", F13, "k_sorpresa", M("fk", F13, [.30, 10.86], "L", front=1), M("fk", F13, [.90, 10.74], "R", front=1), lean=-9)], hide=TODAS, soplo=dict(t=.42), pos=dict(cajaB=[2.6, PY, -14.9]), fusil=dict(p=[.92, 11.02, -13.5], r=[0, -.80, .02], s=1.35, u=.60), fx=[dict(t="conc", a=.35)], obj3=[dict(k="chispa3", p=[1.55 + (H_(i, 1) - .5) * .35, 11.05 + (H_(i, 2) - .5) * .35, -13.1], s=round(.16 + .22 * H_(i, 3), 2), o=.7) for i in range(7)] + [dict(k="humo3", p=[1.6 + (H_(i, 4) - .5) * 1.8, 11.2 + (H_(i, 5) - .3) * 1.4, -14.6], s=round(.7 + .7 * H_(i, 6), 2), o=.4) for i in range(8)] + [dict(k="hoja3", p=[-.8 + 3.8 * H_(i, 21), 10.2 + 3.4 * H_(i, 22), -14.6 + 2.4 * H_(i, 23)], r=[H_(i, 24) * 6, H_(i, 25) * 6, H_(i, 26) * 6], s=round(.20 + .16 * H_(i, 27), 2)) for i in range(60) if not (-.1 < -.8 + 3.8 * H_(i, 21) < 1.15 and 11.0 < 10.2 + 3.4 * H_(i, 22) < 12.1)])
# 14 momento especial C: cae rama a rama, la cámara baja con él
F14 = [1.55, 6.75, -8.9]
E("14_ME_cae", [.55, 6.3, -3.2], [.45, 5.75, -10], 52, "selva", [PH("fq", F14, "k_dolor", F(250, -420), F(260, -380), rot=-116, noCast=True, legIK=None)], hide=TODAS + ["rayosL"], rot=dict(rama2=[0, 0, -.10], rama3=[0, 0, .03]), pos=dict(cajaB=NOCAJA), obj3=[dict(k="hoja3", p=[-1.6 + 4.2 * H_(i, 1), 4.0 + 4.2 * H_(i, 2), -9.6 + 2.6 * H_(i, 3)], r=[H_(i, 4) * 6, H_(i, 5) * 6, H_(i, 6) * 6], s=round(.22 + .16 * H_(i, 7), 2)) for i in range(34)] + [dict(k="astilla", p=[1.9 + (H_(i, 11) - .5) * .9, 6.5 + H_(i, 12) * .6, -9.6], r=[i, i, i], s=1.2) for i in range(9)] + [dict(k="humo3", p=[1.4 + .12 * i, 7.0 + .28 * i, -9.4], s=.55 + .1 * i, o=.45) for i in range(7)])
# 15 final: a los pies del sargento, con la cara negra
Q15 = [.30, -1.12, 1.00]; S15 = [-.62, 0, .55]
E("15_final", [.10, 1.50, 5.0], [.12, 1.45, -4], 47, "selva", [PH("rm", [1.16, 0, -.65], "k_orgullo", F(40, 330), F(60, 300), look=[-.4, 0]), PH("sa", S15, "k_chulo", F(-20, 200), F(60, 150), cas=1, look=[.7, .3]), PH("fq", Q15, "k_sorpresa", F(60, 330), F(60, 330), corte=.10, look=[-.5, -.3], noCast=True)], hide=TODAS, pos=dict(cajaB=NOCAJA, crater96=[.30, .0, .72]), obj3=[dict(k="humo3", p=[.30 + .1 * math.sin(i), 1.85 + .20 * i, .55], s=.34 + .07 * i, o=.5) for i in range(8)] + [dict(k="hoja3", p=[-1 + 2.6 * H_(i, 1), .3 + 2.6 * H_(i, 2), -1.6 + 2.6 * H_(i, 3)], r=[H_(i, 4) * 6, H_(i, 5) * 6, H_(i, 6) * 6], s=.17) for i in range(16) if abs(-1 + 2.6 * H_(i, 1)) < .4 or abs(.3 + 2.6 * H_(i, 2) - 1.15) > .55])
print(json.dumps(S))
