# boc93.py — BOCETOS del 93: python3 boc93.py > stb.json ; luego stills.js. Una foto por momento del guion (3 del momento especial).
import json, math, random
pi = math.pi
def H_(i, s=0): return random.Random(i * 7919 + s * 104729).random()
HH = dict(en=1.30, ca=1.12, tr=1.24, b3=1.22, b4=1.30, s5=1.25, s6=1.18, ge=1.58, a1=1.25, a2=1.16, n3=1.0, so=1.32)
SHY = dict(en=(704, 714), ca=(1154, 1164), tr=(814, 824), b3=(994, 1004), b4=(614, 624), s5=(854, 864), s6=(974, 984), ge=(894, 904), a1=(854, 864), a2=(1014, 1024), n3=(1274, 1284), so=(774, 784))
F = lambda x, y, **k: dict(d=[round(x, 1), round(y, 1)], hand="fist", **k)
def M(who, foot, P, lado, sg=1, **k):
    s = 1700 / HH[who]; X = 595 + sg * (P[0] - foot[0]) * s; Y = 2100 - (P[1] - foot[1]) * s; a, b = SHY[who]
    return F(305 - X, Y - a, **k) if lado == "L" else F(X - 888, Y - b, **k)
def PH(who, foot, face, L, R, **k):
    d = dict(who=who, id=k.pop("id", who), foot=foot, face=face, pose=dict(L=L, R=R)); d.update(k); d.setdefault("zBias", .30); return d
def tierra(c, n, sd, v=(1, 1), k="terronA"): return [dict(k=k, p=[round(c[0] + (H_(i, sd) - .5) * v[0], 3), round(c[1] + (H_(i, sd + 1) - .5) * v[1], 3), round(c[2] + (H_(i, sd + 2) - .5) * .5, 3)], r=[H_(i, 5) * 6, H_(i, 6) * 6, 0], s=round(1.0 + 2.2 * H_(i, sd + 3) ** 2, 2)) for i in range(n)]
TU = lambda a, b=19: [f"tumba{i:02d}" for i in range(a, b)]
LEJOS = ["cruzG"]; CZ = -25; CH = 7.2; X0 = 400; X1 = 200
S = []
def E(name, p, l, fov, mood, chars, **k): S.append(dict(name=name, p=p, l=l, fov=fov, t=k.pop("t", 2.0), mood=mood, chars=chars, hide=k.pop("hide", []) + LEJOS, **k))
FO = [.0, -.64, -.05]; REL = ["relleno", "gorroC"]
# 1 gancho: metido en el hoyo hasta la cintura, de noche, lanzando tierra; al fondo la colina del enemigo
E("01_gancho", [-.55, 1.02, 4.5], [.42, .86, -1.0], 41, "noche93", [PH("en", FO, "k_chulo", M("en", FO, [.34, .52, .3], "L", front=1), M("en", FO, [.66, 1.02, .3], "R", front=1), lean=6, oR=dict(k="pala", s=.62, r=38, tierra=1), look=[.3, 0], vt=12)], hide=TU(0) + REL, obj3=tierra([1.05, 1.75, -.05], 22, 3, (.9, .9)), vela=[0, 1.9, .5])
# 2 el capitán lee la cruz
C = [2.05, 0, -.50]
E("02_capitan", [.85, 1.25, 5.0], [1.0, .95, -1.0], 49, "noche93", [PH("ca", C, "k_rabia", M("ca", C, [1.60, .93, -.4], "L", front=1), F(170, -220), talk=.9, lean=-7, look=[-.8, .1]), PH("en", FO, "k_chulo", F(60, 220), M("en", FO, [.50, .45, .3], "R", front=1), oR=dict(k="pala", s=.6, r=14), look=[.7, 0])], hide=TU(0) + REL, vela=[0, 1.9, .5])
# 3 el general los machaca
G = [0, CH, CZ + 3.55]
E("03_general", [-.9, CH + 1.35, CZ + 8.2], [.25, CH + 1.10, CZ + 2.6], 48, "manana", [PH("ge", G, "k_contento", F(130, -60), F(210, -420), lean=-4, oR=dict(k="copa", s=.8), oL=dict(k="prism", s=.9))], hide=["cama"] + REL, fx=[dict(t="conc", a=.25)], obj3=[dict(k="humo3", p=[-3.6 + i * .16, CH + 2.0 + .2 * H_(i), CZ + 5.6 + .2 * i], s=1.0 + H_(i, 2), o=.75) for i in range(7)] + [dict(k="humo3", p=[2.6 + i * .12, CH + 2.0 + .2 * H_(i, 4), CZ + 5.4 + .2 * i], s=1.0 + H_(i, 3), o=.75) for i in range(7)])
# 4 el entierro con el muerto tocando la trompeta
A = [-1.30, 0, .85]; B = [1.38, 0, .75]; Y = .72; T = [.0, .60, .42]
E("04_entierro", [-.75, 1.75, 6.9], [.05, 1.18, 0], 50, "manana", [PH("tr", T, "k_contento", F(60, 60), M("tr", T, [.17, 1.72, .5], "R", front=1), oR=dict(k="trompeta", s=1.1, r=-14), zBias=-.02), PH("b3", A, "k_contento", M("b3", A, [-.72, Y + .10, .95], "R", front=1), M("b3", A, [-.66, Y + .02, .95], "R", front=1), lean=5), PH("b4", B, "k_sorpresa", M("b4", B, [.90, Y + .06, .95], "L", front=1), F(60, 120), lean=-5)], hide=TU(5) + ["monton", "cruzM", "farol", "ataudF_tapa"] + REL, offs=dict(ataudF=[0, 50 + Y, .55]))
# 5 el cementerio crece; el general cuenta (desde detrás de él)
G2 = [.42, CH, CZ + 2.7]
E("05_cuenta", [1.3, CH + 3.6, CZ - 1.4], [.0, 3.9, CZ + 11], 46, "manana", [PH("ge", G2, "k_contento", F(-30, -420), F(-40, -430), nuca=1)], hide=["cruzM", "sillonG", "sombrillaG", "mesaG", "taza", "banderaG", "cama", "canon2", "canon3", "canon1"] + REL)
# 6 cañones a dormir: con su gorro y su manta
g6 = [-.95, CH, CZ + 3.5]
E("06_dormir", [-.35, CH + 1.7, CZ + 10.0], [.0, CH + 1.12, CZ + 2.0], 47, "noche93", [PH("ge", g6, "k_contento", F(150, -330), M("ge", g6, [.05, CH + 1.35, CZ + 3.8], "R", front=1), lean=6, look=[.6, 0])], hide=["sillonG", "sombrillaG", "mesaG", "taza", "cama", "sacosC", "relleno", "canon2", "canon3", "banderaG"], offs=dict(canon0=[4.5, 0, .5], canon1=[1.55, 0, -3.6]), vela=[.0, CH + 2.4, CZ + 5.6], velaI=6)
# 7 se mete en la suya y se tapa
FT = [.02, -1.20, .10]
E("07_setapa", [-.55, 1.75, 3.1], [.10, .32, -.35], 42, "noche93", [PH("en", FT, "k_chulo", F(120, -230), F(140, -330), vt=-8, oR=dict(k="pala", s=.6, r=150))], hide=["cruzM", "monton", "gorroC", "tumba18"], offs=dict(), obj3=tierra([.05, 1.15, .2], 18, 14, (1.5, 1.2)), vela=[0, 1.3, .7])
# 8 el general brinda, no queda nadie
E("08_brinda", [.9, CH + 1.15, CZ + 8.0], [.12, CH + 1.15, CZ + 2.4], 46, "alba", [PH("ge", [.0, CH, CZ + 3.5], "k_contento", F(150, -300), F(200, -640), oR=dict(k="copa", s=.95, rr=12), lean=6, talk=.8)], hide=["cama"] + REL)
# 9 la playa
N = [X1 - .72, 0, .10]; SO = [X1 + 1.95, 0, .10]
E("09_playa", [X1 + .55, 2.3, 7.4], [X1 + .60, .72, -.4], 42, "playa", [PH("n3", N, "k_sorpresa", F(60, 200), M("n3", N, [X1 - .15, .55, .2], "R", front=1), oR=dict(k="palita", s=1.2, r=20), look=[.6, 0]), PH("so", SO, "k_rabia", M("so", SO, [X1 + 1.5, .62, .3], "L", front=1), F(120, -300), talk=.9, lean=-8, look=[-.7, .3])], hide=["cruzP"] + REL, sc=dict(montonP=[.66, .8, .7]), offs=dict(montonP=[-.12, 0, 0]))
# 10 el truco: la tierra en corte (la cruz arriba, el pozo y el túnel debajo)
q = [X0 + 3.55, -4.84, -.40]; en = [X0 + 2.0, -2.9, -.35]; TUN = [5]
E("10_tunel", [X0 + 3.15, -1.55, 7.3], [X0 + 3.15, -1.75, -1], 54, "manana", [PH("b3", q, "k_contento", M("b3", q, [X0 + 4.12, -3.95, -.3], "R", front=1), M("b3", q, [X0 + 4.16, -4.05, -.3], "R", front=1), lean=6), PH("en", en, "k_chulo", F(110, -200), F(120, -330), oR=dict(k="pala", s=.5, r=20, tierra=1))], tun=TUN, hide=REL, offs=dict(ataudT0=[-20.15, .55, .35], ataudT0_tapa=[-20.15, .55, .35]))
# 11 momento especial A: la mecha corre bajo la colina llena de barriles
E("11_ME_mecha", [X0 + 27.4, 1.6, 12.6], [X0 + 27.4, 1.25, -1], 54, "alba", [PH("ge", [X0 + 27.9, 4.62, -.75], "k_contento", F(140, -200), F(190, -560), oR=dict(k="copa", s=1.0, rr=8))], tun=TUN, hide=["ataudT0_tapa", "ataudT1_tapa", "ataudT2_tapa", "ataudT3_tapa"] + REL, obj3=[dict(k="chispa3", p=[X0 + 25.2 - i * .10, -4.55 + .12 * H_(i), -.05], s=round((1.5 - i * .07), 2), o=.95) for i in range(16)])
# 12 momento especial B: la colina entera se levanta
def boom(n, sd, r0, r1, y0, y1): return [(math.cos(i / n * 2 * pi + H_(i, sd)) * (r0 + (r1 - r0) * H_(i, sd + 1)), y0 + (y1 - y0) * H_(i, sd + 2), math.sin(i / n * 2 * pi + H_(i, sd)) * (r0 + (r1 - r0) * H_(i, sd + 1))) for i in range(n)]
UP = 6.5
E("12_ME_salta", [-1.6, 1.0, 4.2], [.2, 7.6, -22], 62, "alba", [PH("ge", [1.5, 11.6, -10], "k_sorpresa", F(230, -560), F(240, -520), lean=-14, air=1)], hide=TU(10) + ["monton", "cruzM", "sillonG", "taza", "farol"] + REL, offs=dict(colina93=[0, UP, 0]), rot=dict(colina93=[.05, 0, -.07]),
  obj3=[dict(k="chispa3", p=[x, y, CZ + 11 + z * .3], s=round(3.5 + 4 * H_(i, 9), 2), o=.95) for i, (x, y, z) in enumerate(boom(60, 1, 0, 9, .3, 5.2))] + [dict(k="humo3", p=[x, y, CZ + z], s=round(4 + 4 * H_(i, 8), 2), o=.85) for i, (x, y, z) in enumerate(boom(46, 5, 9, 15, 0, 3.0))] + [dict(k="terronA", p=[x, y, CZ + z + 3], s=round(6 + 16 * H_(i, 7), 1), r=[H_(i) * 6, H_(i, 2) * 6, 0]) for i, (x, y, z) in enumerate(boom(80, 3, 5, 14, 2, 19))], fx=[dict(t="conc", a=.5)])
# 13 momento especial C: el general, sentado en el aire, con la taza volando
Gc = [.10, 30.0, 0]
E("13_ME_vuela", [-1.1, 30.2, 5.2], [.05, 31.05, 0], 50, "alba", [PH("ge", Gc, "k_sorpresa", F(260, -420), F(240, -380), lean=8)], hide=["cama"] + REL, offs=dict(sillonG=[.12, 30 - CH - .02, -CZ - 2.75], taza=[-2.0, 32.55 - CH - .78, -CZ - 2.2], mesaG=[.35, 29.75 - CH, -CZ - 3.2]), rot=dict(sillonG=[0, 0, .22], taza=[.5, 0, -.8], mesaG=[.5, 0, -.8]), obj3=tierra([0, 31, -1.0], 60, 40, (6, 6)) + [dict(k="humo3", p=[-3 + 6 * H_(i, 1), 28.0 + 1.6 * H_(i, 2), -2.5], s=2.6, o=.8) for i in range(14)], fx=[dict(t="conc", a=.55)])
# 14 final: su propia cruz y la mano con la pala
GF = [-1.10, -.30, .15]; EF = [.20, -1.62, .10]
E("14_final", [-.30, 1.35, 4.7], [-.40, .84, -.6], 51, "alba", [PH("ge", GF, "k_sorpresa", F(60, 200), F(80, 220), look=[.8, .1], lean=-3), PH("en", EF, "k_chulo", F(60, 100), F(60, 100))], hide=TU(8) + ["cruzM", "farol", "gorroC"], offs=dict(cruzG=[.34, 50, -1.22], manoF=[-.44, 50, .35]))
for s in S: s["hide"] = [h for h in s["hide"] if not (h == "cruzG" and "cruzG" in (s.get("offs") or {}))]
print(json.dumps(S))
