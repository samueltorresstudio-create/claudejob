# boc99.py — BOCETOS del 99: python3 boc99.py > stb.json ; luego stills.js. Una foto por momento del guion (13, 14 y 15 = momento especial).
import json, math, random
def H_(i, s=0): return random.Random(i * 7919 + s * 104729).random()
HH = dict(dz=1.44, gt=1.18, tb=1.02, ta=1.28, ag=1.46, yd=1.12, aq=1.46, yq=1.12, oz=1.36, cz=1.40)
SHY = dict(dz=(634, 644), gt=(1194, 1204), tb=(1294, 1304), ta=(854, 864), ag=(954, 964), yd=(1074, 1084), aq=(954, 964), yq=(1074, 1084), oz=(754, 764), cz=(954, 964))
F = lambda x, y, **k: dict(d=[round(x, 1), round(y, 1)], hand="fist", **k)
def M(who, foot, P, lado, dx=None, **k):
    """mano en el punto del mundo P (x,y); lado L = izquierda de la pantalla"""
    s = 1700 / HH[who]; X = 595 + (P[0] - foot[0] if dx is None else dx) * s; Y = 2100 - (P[1] - foot[1]) * s; a, b = SHY[who]
    return F(305 - X, Y - a, **k) if lado == "L" else F(X - 888, Y - b, **k)
AZUL = "rgba(96,140,210,.10)"; NARA = "rgba(255,150,60,.16)"
def PH(who, foot, face, L=None, R=None, **k):
    d = dict(who=who, id=k.pop("id", who), foot=foot, face=face)
    if L: d["pose"] = dict(L=L, R=R)
    if who == "ag": d["corte"] = LY + .58   # sentado: las piernas van bajo la manta
    d.update(k); d.setdefault("zBias", .30); d.setdefault("tint", AZUL); return d
S = []
def E(name, p, l, fov, mood, chars, **k): S.append(dict(name=name, p=p, l=l, fov=fov, t=k.pop("t", 2.0), mood=mood, chars=chars, **k))
FY, LY, NX, NZ, TL, X1 = -2.35, 1.55, 1.15, -12.4, 1.27, 200
SX, SZ = NX - .52, NZ - .50            # sillón del ametrallador

AG = [SX, LY + .15, SZ - .06]; YD = [NX + .62, LY + .02, NZ - .98]
def tubo(x, y, z, r=0, ry=0): return dict(pos=dict(tubo=[x, y, z]), rot=dict(tubo=[0, ry, r]))
def boca(x, y, r): return [x - math.sin(r) * TL, y + math.cos(r) * TL]
def nube(k, c, n, ex, s0, s1, sd=0, **q): return [dict(k=k if H_(i, sd + 9) < .6 else k + "C" if k == "holl" else k, p=[c[0] + (H_(i, sd + 1) - .5) * ex[0], c[1] + (H_(i, sd + 2) - .5) * ex[1], c[2] + (H_(i, sd + 3) - .5) * ex[2]], r=[i, i * 2, 0], s=round(s0 + (s1 - s0) * H_(i, sd + 4), 3)) for i in range(n)]
PT = [.18, FY + .05, .10]; PLANT = dict(tubo=PT, base=[PT[0], FY, PT[2]]); BOCA = [PT[0], PT[1] + TL, PT[2]]
LUZ = dict(vela=[.66, -1.45, .75], velaI=.55)
E1 = (.66, -.30)
LEJOS = [PH("ag", AG, "k_malvado", F(20, 180), F(20, 180)), PH("yd", YD, "k_contento", F(60, 150), F(60, 150))]   # el nido visto desde la trinchera
# 1 gancho: arranca el tubo de la estufa
D1 = [-.33, FY, .42]; T1 = tubo(.20, .35, .30, math.pi + .44); B1 = boca(.10, .22, math.pi + .52)
E("01_gancho", [.42, -.42, 4.45], [.10, -.56, 0], 49, "nieve", LEJOS + [PH("dz", D1, "k_chulo", M("dz", D1, [.45, -.22], "L"), M("dz", D1, [.60, -.52], "R", front=1), lean=-6, look=[.5, .1])], **T1, **LUZ, obj3=nube("holl", [E1[0] + .02, -.80, E1[1]], 8, [.30, .20, .3], .08, .13) + nube("holl", [E1[0] + .20, -.46, E1[1] - .1], 10, [.46, .40, .3], .10, .19, 20))
# 2 el sargento, helado
D2 = [.02, FY, .30]; G2 = [-.68, FY, .62]
E("02_sargento", [-.05, -.52, 4.3], [-.05, -.80, 0], 48, "nieve", LEJOS + [PH("dz", D2, "k_chulo", F(20, 330), M("dz", D2, [.34, -.96], "R", front=1), look=[-.5, .1]), PH("gt", G2, "k_rabia", F(60, 0), M("gt", G2, [-.18, -1.02], "R", front=1), talk=.9, lean=4, look=[.7, .3])], **tubo(.38, .02, .42, math.pi + .05, math.pi), **LUZ, obj3=nube("holl", [E1[0] + .10, -.66, E1[1]], 6, [.3, .3, .2], .06, .11, 5))
# 3 «El calor viene luego»
D3 = [-.14, FY, .60]
E("03_calor", [.02, -.52, 3.8], [.05, -.68, 0], 43, "nieve", LEJOS + [PH("dz", D3, "k_orgullo", F(30, 330), M("dz", D3, [.24, -.94], "R", front=1), talk=.6, look=[-.2, 0])], **tubo(.30, .04, .74, math.pi + .08, math.pi), **LUZ)
# 4 forra el tubo con alambre
D4 = [-.42, FY, .28]; U4 = .66
E("04_alambre", [.0, -.55, 4.0], [-.02, -.84, 0], 46, "nieve", LEJOS + [PH("dz", D4, "k_chulo", M("dz", D4, [-.22, -1.16], "L", front=1), M("dz", D4, [.06, -.82], "R", front=1), oL=dict(k="rolloA", s=1.35), lean=5, look=[.6, .4])], pos=PLANT, alam=U4, fx=[dict(t="alambre99", u=U4, tubo=PT, who="dz", near=[-.22, -1.16, .3])], **LUZ)
# 5 el mote
D5 = [.60, FY, .22]; A5 = [-.88, FY, -.05]; B5 = [-.42, FY, .55]
E("05_mote", [-.06, -.42, 4.75], [-.06, -.66, 0], 49, "nieve", LEJOS + [PH("ta", A5, "k_carcajada", F(-90, 260, front=1), F(-110, 280, front=1), look=[.4, 0]), PH("tb", B5, "k_malvado", F(-150, 60, front=1), F(-150, 70, front=1), talk=.8, look=[.7, .2]), PH("dz", D5, "k_serio", F(20, 330), F(20, 330), look=[-.6, .1])], pos=PLANT, alam=1, fx=[dict(t="temblor", p=[-.88, -.72, 0], r=118), dict(t="temblor", p=[-.42, -1.10, .55], r=112)], **LUZ)
# 6 el nido: el día más fácil de su guerra
E("06_nido", [.90, 4.05, -8.30], [1.02, 2.36, -12.6], 45, "nieve", [PH("ag", AG, "k_contento", F(20, 180), M("ag", AG, [SX + .33, LY + 1.02], "R", front=1), oR=dict(k="tazaM", s=1.0), look=[.1, 0]), PH("yd", YD, "k_orgullo", F(60, 150), F(60, 150))])
# 7 mete la lata; un compañero mira con el espejito
D7 = [-.36, FY, .16]; B7 = [.62, FY, .40]
E("07_lata", [.12, -.34, 4.3], [.12, -.68, 0], 47, "nieve", LEJOS + [PH("dz", D7, "k_chulo", F(20, 320), M("dz", D7, [BOCA[0] - .01, BOCA[1] + .20], "R", front=1), oR=dict(k="lataM", s=.86, r=0), look=[.6, .3]), PH("tb", B7, "k_sorpresa", F(60, 60), M("tb", B7, [.84, -.86], "R", front=1), oR=dict(k="espejoP", s=1.55, r=0, l=500), look=[.4, -.6])], pos=PLANT, alam=1, **LUZ)
# 8 una corta y otra larga: solo llevan tierra
def tierra(c, n, sd, k=1): return [dict(k="tierraT", p=[c[0] + (H_(i, sd) - .5) * 1.5 * k, c[1] + .05 + .8 * k * H_(i, sd + 1), c[2] + (H_(i, sd + 2) - .5) * .9 * k], r=[i, i, 0], s=(.7 + 1.1 * H_(i, sd + 3)) * k) for i in range(n)] + [dict(k="nieveT", p=[c[0] + (H_(i, sd + 4) - .5) * 1.7 * k, c[1] + .05 + .7 * k * H_(i, sd + 5), c[2] + (H_(i, sd + 6) - .5) * .9 * k], r=[i, i, 0], s=(.7 + 1.3 * H_(i, sd + 7)) * k) for i in range(n)]
E("08_corta_larga", [-.35, 3.9, -3.0], [.30, 1.10, -11.5], 43, "nieve", [PH("ag", AG, "k_sorpresa", F(20, 180), F(20, 180), look=[-.5, .5]), PH("yd", YD, "k_sorpresa", F(60, 150), F(60, 150), look=[-.6, .5])], obj3=[dict(k="lataA", p=[-.05, .55, -7.5], r=[-.55, .35, .30], s=2.2)] + tierra([-.05, .25, -7.5], 10, 3, 1.1) + [dict(k="lataA", p=[-1.75, 1.15, -16.6], r=[-.3, .35, -.4], s=3.4)] + tierra([-1.75, .7, -16.6], 11, 23, 1.9))
# 9 el ametrallador saluda con la mano
E("09_saluda", [.92, 3.60, -8.6], [1.04, 2.55, -12.7], 45, "nieve", [PH("ag", AG, "k_carcajada", F(20, 180), F(250, -330, front=1), look=[.2, .1]), PH("yd", [YD[0] + .10, YD[1], YD[2]], "k_carcajada", F(60, 150), F(60, 150))])
# 10 «Verás»: la papelera tapada
O10 = [X1 - .84, 0, .20]; C10 = [X1 + .10, 0, .05]; HO = [X1 - .46, 1.18]
arco = [[HO[0] + 1.42 * u, HO[1] + 4.0 * u * (1 - u) * .90 - .66 * u * u, .30 - .2 * u] for u in [i / 16 for i in range(17)]]
VT = "rgba(170,140,80,.05)"
E("10_veras", [X1 + .0, 1.22, 4.75], [X1 + .0, 1.10, 0], 52, "casa", [PH("oz", O10, "k_guino", F(20, 330), M("oz", O10, HO, "R", front=1), look=[.6, .3], tint=VT), PH("cz", C10, "k_malvado", F(-150, 60, front=1), M("cz", C10, [X1 + .02, .66], "R", front=1), oR=dict(k="carpeta", s=1.05), look=[-.6, 0], tint=VT)], copos=0, obj3=[dict(k="papelB", p=arco[9], r=[1, 2, 0], s=1.5)], fx=[dict(t="puntos99", pts=arco[2:8])], pos=dict(papelera=[X1 + .80, 0, .10]))
# 11 por arriba no hay nada
E("11_porarriba", [2.9, 6.7, -8.5], [.98, 2.0, -12.5], 41, "nieve", [PH("ag", AG, "k_contento", F(20, 180), F(-30, 170), zBias=1.3), PH("yd", YD, "k_orgullo", F(60, 150), F(60, 150))])
# 12 le pone la mecha a la tercera
D12 = [-.34, FY, .55]
E("12_mecha", [-.04, -.55, 3.7], [-.02, -.76, 0], 44, "nieve", LEJOS + [PH("dz", D12, "k_malvado", M("dz", D12, [-.20, -1.16], "L", front=1), M("dz", D12, [-.04, -.72], "R", front=1), oL=dict(k="lataM", s=.95, m=1, r=-4), oR=dict(k="cerillaM", s=.80, r=-30), look=[.3, .5])], pos=PLANT, alam=1, **LUZ)
# 13 momento especial A: sale del tubo, la cámara sube pegada a la lata
def lata3(p, r, s): return [dict(k="lataM", p=p, r=r, s=s)], dict(t="mecha99", p=p, r=r, s=s)
L13, F13 = lata3([.16, 1.50, .60], [-.75, .25, -.22], 1.15)
E("13_ME_sube", [.10, 2.75, 1.35], [.26, -1.2, -.35], 50, "nieve", [PH("dz", [-.46, FY, .30], "k_contento", F(20, 330), F(40, 320), look=[.4, -.9]), PH("tb", [.96, FY, .72], "k_sorpresa", F(60, 60), F(60, 60), look=[-.4, -.9])], pos=PLANT, alam=1, obj3=L13 + nube("nube", [PT[0], -.25, PT[2]], 9, [.40, .42, .4], .07, .15, 40), fx=[F13], **LUZ)
# 14 momento especial B: arriba, parada entre los copos, con el campo entero debajo
L14, F14 = lata3([-.50, 8.75, .02], [-.80, .30, -.26], 2.3)
E("14_ME_arriba", [-.75, 11.2, 1.75], [.42, 0, -6.2], 62, "nieve", [dict(q, zBias=1.5, noCast=True) if q["who"] == "ag" else q for q in LEJOS] + [PH("dz", [-.36, FY, .30], "k_contento", F(20, 330), F(40, 320), look=[.2, -.9]), PH("tb", [.72, FY, .40], "k_sorpresa", F(60, 60), F(60, 60), look=[-.2, -.9])], pos=PLANT, alam=1, obj3=L14, fx=[F14], **LUZ)
# 15 momento especial C: cae con ella hasta la manta
L15, F15 = lata3([.62, 3.32, -11.75], [-.70, .25, -.40], 1.25)
E("15_ME_cae", [.44, 5.20, -10.3], [.76, 1.9, -12.75], 52, "nieve", [PH("ag", AG, "k_contento", F(20, 180), F(-30, 170), look=[.2, 0], zBias=1.3, noCast=True), PH("yd", YD, "k_orgullo", F(60, 150), F(60, 150))], obj3=L15, fx=[F15])
# 16 «¿Sardinas?»
E("16_sardinas", [.84, 3.35, -9.0], [1.02, 2.56, -12.8], 43, "nieve", [PH("ag", AG, "k_preocupado", M("ag", AG, [SX - .16, LY + .80], "L", front=1), M("ag", AG, [SX + .16, LY + .80], "R", front=1), oL=dict(k="lataM", s=1.12, m=1, r=0, gx=166, gy=0), talk=.8, look=[.0, .9]), PH("yd", YD, "k_preocupado", F(60, 150), F(60, 150), look=[-.7, .2])], fx=[dict(t="chispa99", who="ag", k="lataM", r=17)])
# 17 ¡BUM!
def fuegos(n, sp=1.0, h0=1.5, h1=2.6, sd=0): return [dict(p=[NX + sp * math.cos(i * 2.4 + sd) * (.25 + .75 * H_(i, 31)), LY, NZ + .75 * math.sin(i * 2.4 + sd)], w=1.05 + .5 * H_(i, 32), h=h0 + (h1 - h0) * H_(i, 33), sd=round(i * 3.1 + sd, 2)) for i in range(n)]
E("17_bum", [1.0, 2.75, -3.9], [1.18, 3.05, -12.4], 58, "nieve", [PH("aq", [NX - 1.22, LY + 1.05, NZ + 1.95], "k_miedo", F(190, -480), F(190, -480), noCast=True, rot=-14), PH("yq", [NX + 1.36, LY + 1.35, NZ + 1.95], "k_miedo", F(170, -480), F(170, -480), noCast=True, rot=16)], quemado=1, fuego=fuegos(7, .9, 2.0, 3.0), rojo=dict(p=[NX, 3.6, NZ + 2.2], i=4.5, d=12), obj3=nube("fuegoR", [NX, 4.5, NZ - .3], 10, [2.4, 1.5, .8], .30, .56, 50) + nube("fuegoB", [NX, 4.2, NZ + .1], 7, [1.6, 1.1, .5], .24, .42, 60) + nube("holl", [NX, 5.6, NZ - .6], 9, [2.8, 1.0, .8], .34, .58, 70))
def humoP(x, z, y, n, sd): return [dict(k="hollC" if i % 2 else "holl", p=[x + (.10 if i % 2 else -.06) + .10 * (H_(i, sd) - .5) + .05 * i, y + .19 * i + .06 * H_(i, sd + 1), z - .16 - .12 * i], r=[i, i * 2, 0], s=round(.08 + .026 * i + .02 * H_(i, sd + 2), 3)) for i in range(n)]
# 18 huyen con los pantalones echando humo
AQ = [.46, -6.6]; YQ = [-.62, -7.4]
E("18_huyen", [.10, 1.45, -2.4], [.16, 1.45, -9], 49, "nieveF", [PH("aq", AQ, "k_miedo", F(170, -420), F(170, -440), lean=-9, walk=dict(ph=1.2, amp=1.3)), PH("yq", YQ, "k_dolor", F(170, -420), F(170, -440), lean=-9, walk=dict(ph=2.8, amp=1.3))], quemado=1, fuego=fuegos(6), rojo=dict(p=[NX, 3.2, NZ + 2.0], i=3.5, d=11), obj3=humoP(.46 + .40, -6.6, .30, 7, 80) + humoP(.46 - .42, -6.6, .28, 3, 84) + humoP(-.62 + .20, -7.4, .26, 6, 90) + humoP(-.62 - .24, -7.4, .24, 3, 94))
# 19 toda la trinchera cruza a calentarse
G19 = [.42, -7.2]; Z19 = [1.70, -8.6]; T19 = [-.36, -9.8]; B19 = [2.66, -9.8]
E("19_final", [1.08, 1.35, -3.2], [1.14, 1.62, -11], 53, "nieveF", [PH("ta", T19, "k_contento", F(60, 250), F(230, -100, front=1), look=[.7, 0]), PH("tb", B19, "k_contento", F(230, -60, front=1), F(60, 100), look=[-.7, 0]), PH("dz", Z19, "k_orgullo", F(80, 120), F(70, 140), look=[-.4, 0]), PH("gt", G19, "k_contento", F(90, -40), F(150, -160, front=1), talk=.7, deshielo=.6, look=[.6, .1])], quemado=1, fuego=fuegos(7, .95, 1.5, 2.4), rojo=dict(p=[NX, 3.0, NZ + 2.2], i=4, d=12))
print(json.dumps(S))
