# Planos de los bocetos del 89 · EL PATO (la escopeta aplastada). Genera planos89.json para boc89.js. Escenario: selva89.js + scene89.js. Reparto NUEVO: chars89_2d.js.
# Claro de la selva: centro (0,0,1). Tocón-yunque en (0,1.0). Telón de hojas z -7,5..-6,2. Los cinco en fila en z=-8,4. Jardín en x=200.
# pt = el pato · sg = el sargento (pelo de cepillo, palillo) · tp = el topo (redondo, casco con hojas y naipe) · lg = el largo (rizos y cinta)
# v1 jefe (gorra alta, bigotito) · v2 arbusto · v3 pequeño (casco cubo) · v4 parche y corona de hojas · v5 pelirrojo con mosquitera · b1–b5 los mismos en bañador · pj el pato con peto
import json, math
from encuadre89 import encuadre_pies as EP, proyecta
HH = dict(pt=1.74, pj=1.74, sg=1.96, tp=1.60, lg=2.02, v1=1.86, v2=1.90, v3=1.46, v4=1.84, v5=1.92); HH.update({'b%d' % i: HH['v%d' % i] for i in range(1, 6)})
P = []; EZ, JX = -8.4, 200
QU = {"L": {"d": [-10, 470]}, "R": {"d": [-10, 470]}}
def pose(L, R, hl="fist", hr="fist", fl=1, fr=1, **k):
    return {"L": dict(d=list(L), hand=hl, front=fl), "R": dict(d=list(R), hand=hr, front=fr, **k)}
GRITA = pose((300, -330), (330, -300), "open", "open", 0, 0); PUNOS = pose((240, 60), (240, 60), fl=0, fr=0); SENALA = pose((-10, 470), (520, -120), hr="point", fl=0, fr=0)
RISA = pose((-200, 290), (470, -160), "open", "point", 1, 0); TRIPA = pose((-190, 300), (-190, 300), "open", "open"); PICO = pose((-130, -300), (-130, -300), "open", "open")
MUERDE = pose((-200, -150), (-200, -150)); SUSTO = pose((330, -420), (330, -420), "open", "open", 0, 0); OREJA = pose((-10, 470), (20, -420), hr="open", fl=0, fr=1)
FUSIL = pose((40, 60), (-150, 190), prop="fusil89", ps=1.05, pr=140)
AGACHA = {"hip": [0, 90], "L": [-70, 0], "R": [70, 0], "kneeOut": .7}; PASO = {"hip": [0, 20], "L": [-90, 0], "R": [80, -30], "knee": "R"}; ABRE = {"hip": [0, 60], "L": [-120, 0], "R": [120, 0], "kneeOut": .5}
def ch(who, x, z, face="k_chulo", ps=QU, **k): return dict(dict(who=who, foot=[x, z] if len(np := [x, z]) == 2 else np, face=face, pose=ps, look=[0, 0]), **k)
def S(name, p, l, fov=40, chars=(), **k): P.append(dict(dict(name=name, p=list(p), l=list(l), fov=fov, t=1.0, chars=list(chars)), **k))
def gun(p, d, m, up=(0, 1, 0), s=1.0): return dict(k="escopeta3", p=list(p), d=list(d), m=m, up=list(up), s=s)
def on(p, d, u, dy=0.): n = math.sqrt(sum(v * v for v in d)); return [round(p[i] + d[i] / n * u + (dy if i == 1 else 0), 3) for i in range(3)]
def coge(p, d): return dict(R=on(p, d, -.03, -.05), L=on(p, d, .42, -.05))          # mano derecha en la empuñadura, izquierda en la corredera
def cogeI(p, d): return dict(L=on(p, d, -.03, -.05), R=on(p, d, .42, -.05))          # al revés (la boca hacia la derecha de la pantalla)
FILA = [("v1", -1.28), ("v2", -.64), ("v3", .02), ("v4", .60), ("v5", 1.20)]     # hombro con hombro de verdad
def cinco(faces, ps=FUSIL, z=EZ, **k): return [ch(w, x, z, f, ps if not isinstance(ps, list) else ps[i], **k) for i, ((w, x), f) in enumerate(zip(FILA, faces))]
K = ["k_chulo"] * 5

def A(name, chars, yaw=0, elev=5, fov=44, extra=(), medio=1000, pies=1760, m=1.05, lados=(30, 1050), top=170, solo=None, **k):
    """encuadre automático: todos los personajes ENTEROS (o los de «solo») + puntos extra; m = aire por encima del gorro"""
    cs = [c for c in chars if not c.get('hatOf') and (solo is None or c['who'] in solo)]
    e = EP([(c['foot'][0], 0 if len(c['foot']) == 2 else c['foot'][1], c['foot'][-1], HH[c['who']] * m) for c in cs], yaw=yaw, elev=elev, fov=fov, pies=pies, extra=list(extra), lados=lados, top=top)
    # sube o baja la cámara para que el grupo quede centrado en y = medio (los pies abajo dejaban media pantalla de árboles)
    for _ in range(12):
        ys = [proyecta(e['p'], e['l'], fov, (c['foot'][0], y, c['foot'][-1]))[1] for c in cs for y in (0, HH[c['who']] * 1.12)]
        dy = (medio - (min(ys) + max(ys)) / 2) / 1920 * 2 * math.tan(math.radians(fov / 2)) * math.dist(e['p'], (cs[0]['foot'][0], 1, cs[0]['foot'][-1]))
        if e['p'][1] + dy < .45: dy = .45 - e['p'][1]
        e['p'][1] += dy; e['l'][1] += dy
    q = [round(v, 3) for v in e['p']]
    if q[0] < 100 and math.hypot(q[0] * .82, q[2] - 1.2) > 7.6: print('  OJO cámara dentro de la selva:', name, q)
    S(name, q, e['l'], fov, chars, **k)
# ================= ESCENARIO, REPARTO Y EL INVENTO =================
S("00a_selva", (4.0, 4.6, 8.8), (-.45, .75, -.4), 52, [ch("pt", -.1, .35), ch("sg", 1.2, .2, "k_rabia", PUNOS, look=[-12, 6]), ch("tp", -1.3, 2.2, "k_contento"), ch("lg", -2.3, 1.2, "k_contento")])
A("00b_los_nuestros", [ch("pt", -1.45, 0), ch("sg", -.45, 0, "k_rabia"), ch("tp", .6, 0, "k_contento"), ch("lg", 1.5, 0, "k_contento")], fov=50, extra=[(-1.9, 1, 0), (1.95, 1, 0)])
A("00c_los_cinco", [ch(w, x * 1.35, -.4, f) for (w, x), f in zip(FILA, ["k_chulo", "k_rabia", "k_contento", "k_chulo", "k_sorpresa"])], fov=52, extra=[(-2.2, 1, -.4), (2.1, 1, -.4)])
G0 = (-.72, .60, 1.0); D0 = (1, 0, 0)
S("00d_boca_normal", (.75, 1.45, 2.5), (-.1, .58, 1.0), 40, [], obj3=[gun(G0, D0, 0)])
S("00e_pico_de_pato", (.75, 1.45, 2.5), (-.1, .58, 1.0), 40, [], obj3=[gun(G0, D0, 1)])
# ================= 1 GANCHO =================
def maza(gr, d): return dict(k="maza3", p=list(gr), d=list(d))
gu = (.60, 1.18, .82); du = (.12, .95, -.12)                     # maza en alto
gi = (.55, .80, .86); di = (-.95, -.12, .3)                      # golpe
chis = lambda n, s: [dict(k="chispa3", p=[.12 + (.14 + .02 * i) * math.cos(i * 1.3), .68 + .16 * abs(math.sin(i * 2.1)), 1.1 + .06 * math.sin(i)], s=s) for i in range(n)]
c1 = [ch("pt", -.05, .35, "k_esfuerzo", pose((60, 200), (200, -200)), look=[4, 14], lean=-6, reach=dict(R=list(gu), L=on(G0, D0, .15, .02)), legIK=ABRE)]
S("01a_gancho_maza", (-.12, 1.75, 6.5), (-.24, 1.12, .2), 42, c1 + [ch("tp", -1.22, -1.5, "k_sorpresa", SUSTO, noHat=1, legIK=AGACHA, look=[8, 0]), dict(who="tp", hatOf="tp", foot=[-1.42, 2.42, -1.5], rot=-28, id="casc", face="k_chulo")],
  obj3=[gun(G0, D0, .15), maza(gu, du), dict(k="hojita3", p=[-1.0, 1.9, -5.2], r=[.4, .3, .8], s=1.3)], fx=[dict(t="disparo", p=[-1.12, 2.28, -6.3], p2=[-1.6, 2.1, -1.5], r=46), dict(t="traz", a3=[-1.40, 2.25, -1.6], b3=[-1.13, 2.26, -5.9], w=6), dict(t="chispa", p=[-1.34, 2.2, -1.3], r=20)])
S("01b_gancho_golpe", (.55, 1.6, 5.0), (.02, .92, .5), 44, [ch("pt", -.05, .35, "k_esfuerzo", pose((60, 200), (200, 0)), look=[6, 20], lean=5, head=[0, 20, 6], reach=dict(R=list(gi), L=on(G0, D0, .15, .02)), legIK=ABRE)],
  obj3=[gun(G0, D0, .5), maza(gi, di)] + chis(6, .05), fx=[dict(t="chispa", p=[.12, .66, 1.14], r=52)], flash=.9, flashP=[.15, 1.0, 1.7])
# 2 SARGENTO le agarra el brazo
A("02_sargento_agarra", [ch("pt", -.28, .35, "k_chulo", pose((60, 200), (200, -200)), look=[-4, 14], reach=dict(R=[.42, 1.22, .75], L=on(G0, D0, .1, .02))),
   ch("sg", 1.02, .25, "k_rabia", PUNOS, look=[-14, 6], lean=-9, head=[-14, 10, -6], reach=dict(L=[.47, 1.12, .8]))], fov=42, extra=[(-.75, .6, 1.0), (1.45, 1, .3)], elev=8, obj3=[gun(G0, D0, .5), maza((.42, 1.22, .82), (-.1, .95, -.1))], fx=[dict(t="vapor", p=[1.02, 2.2, .25], r=34)])
# 3 «Todavía no está bien rota»
A("03a_todavia_no", [ch("pt", -.05, .35, "k_chulo", pose((60, 200), (200, 100)), look=[8, 22], head=[0, 14, 5], talk=1, reach=dict(R=[.42, .78, .8], L=on(G0, D0, .15, .02))),
   ch("sg", .98, -.7, "k_sorpresa", GRITA, look=[-14, 8])], fov=40, extra=[(-.6, .6, 1.0), (.6, .1, 1.3)], elev=8, obj3=[gun(G0, D0, .55), maza((.42, .78, .9), (.35, .75, .1))])
S("03b_otro_golpe", (.7, 1.75, 4.6), (.02, .85, .6), 44, [ch("pt", -.05, .35, "k_esfuerzo", pose((60, 200), (200, 0)), look=[6, 20], lean=5, head=[0, 20, 6], reach=dict(R=list(gi), L=on(G0, D0, .15, .02)), legIK=ABRE)],
  obj3=[gun(G0, D0, .95), maza(gi, di)] + chis(9, .06), fx=[dict(t="chispa", p=[.12, .66, 1.14], r=74)], flash=1.1, flashP=[.15, 1.0, 1.7])
# 4 la punta queda plana, como un pico de pato (la cara ancha del pico mirando a la cámara)
gp, dp, UP = (-.34, .72, .78), (.72, .30, .28), (-.1, .45, .9)
A("04_pico_de_pato", [ch("pt", -.1, .3, "k_contento", look=[6, 6], reach=cogeI(gp, dp))], fov=38, extra=[(-.62, .7, .8), (.5, 1.0, 1.0)], elev=8, medio=930, obj3=[gun(gp, dp, 1, up=UP)], fx=[dict(t="brillo", p=on(gp, dp, .88, .03), r=20)])
# 5 «Oye, pato, ¿eso dispara… o hace cuac?»
g5, d5 = (-.26, .74, .62), (.75, .22, .22)
A("05_hace_cuac", [ch("tp", -.92, .5, "k_contento", PICO, look=[12, 0], talk=1, lean=4), ch("lg", .92, .1, "k_contento", TRIPA, look=[-10, 10], lean=-6, head=[0, 20, -8]), ch("pt", .02, .1, "k_chulo", look=[-8, 2], reach=cogeI(g5, d5))],
  fov=46, extra=[(-1.3, 1, .5), (1.3, 1, .1)], obj3=[gun(g5, d5, 1, up=UP)])
# 6 se planta delante de la selva y cierra los ojos (cámara desde la selva)
g6, d6 = (.24, .66, -2.62), (-.72, -.24, -.2); U6 = (.1, .5, -.9)
A("06a_se_planta", [ch("pt", 0, -2.35, "k_chulo", look=[0, 0], reach=coge(g6, d6)), ch("sg", -1.5, 1.2, "k_sorpresa", GRITA, look=[8, 0]), ch("lg", 1.35, 1.5, "k_sorpresa", QU)],
  yaw=180, elev=8, fov=50, solo=["pt"], pies=1700, m=1.25, extra=[(-1.0, 1, -2.4), (1.0, 1, -2.4)], abre=1, obj3=[gun(g6, d6, 1, up=U6)])
A("06b_cierra_los_ojos", [ch("pt", 0, -2.35, "k_contento", look=[0, 0], head=[0, -6, -4], reach=coge(g6, d6)), ch("sg", -1.05, 1.0, "k_sorpresa", MUERDE, look=[8, 0])], yaw=180, elev=5, fov=40, solo=["pt"], m=1.18, extra=[(.7, 1, -2.5), (-.7, 1, -2.5)], abre=1, obj3=[gun(g6, d6, 1, up=U6)])
# 7 de ellos solo se ve verde → las hojas se apartan → los cinco
S("07a_solo_verde", (.3, 1.9, .4), (.0, 1.25, -7.4), 46, cinco(["k_chulo"] * 5, QU, look=[0, 4]), abre=.14, brisa=1)
A("07b_los_cinco_lo_ven_todo", cinco(["k_chulo", "k_contento", "k_contento", "k_chulo", "k_chulo"], look=[0, 4]), elev=9, fov=46, pies=1680, extra=[(-1.55, 1, EZ), (1.5, 1, EZ)], abre=1)
# 8 si disparas y fallas… contestan los cinco
A("08a_dispara_y_falla", [ch("lg", .75, -.2, "k_rabia", pose((330, -60), (90, 30)), look=[-8, 0], lean=-3, reach=dict(R=[.62, 1.12, -.02], L=[.15, 1.2, -.2]))], yaw=22, elev=6, fov=48, m=1.2, medio=930, extra=[(-1.0, 1.2, -5.5), (1.3, 1, -.2)],
  obj3=[dict(k="fusil3", p=[.62, 1.17, 0], d=[-.75, .05, -.35])] + [dict(k="hojita3", p=[-1.6 + .4 * math.cos(i * 2), 1.4 + .35 * math.sin(i * 1.7), -5.6 + .1 * i], r=[i, i * 2, i * .7], s=1.2) for i in range(6)], fx=[dict(t="disparo", p=[-.36, 1.235, -.46], p2=[-1.5, 1.35, -5], r=60)])
S("08b_contestan_los_cinco", (0, 1.9, 5.6), (0, 1.12, -5), 50, [ch("lg", -.98, -.9, "k_sorpresa", SUSTO, legIK=AGACHA, rot=-5), ch("tp", 1.0, -.5, "k_sorpresa", SUSTO, legIK=AGACHA, rot=6)],
  fx=[f for i, (_, x) in enumerate(FILA) for f in (dict(t="traz", a3=[x * .45, 1.0 + .25 * (i % 2), .6], b3=[x * .95, 1.45, -5.2], w=5), dict(t="disparo", p=[x, 1.45 + .12 * (i % 2), -6.0], p2=[x * .5, 1.2, .5], r=40, occ=1, occT=2))], flash=2.5, flashP=[0, 1.6, -5.2])
# 9 estar tan juntos es su error (hombro con hombro)
A("09_tan_juntos", cinco(["k_chulo", "k_contento", "k_rabia", "k_chulo", "k_contento"], look=[4, 4]), yaw=-24, elev=10, fov=44, pies=1680, extra=[(-1.55, 1, EZ), (1.5, 1, EZ)], abre=1)
# ================= 10–11 VERÁS: la manguera del jardín =================
J = lambda x: JX + x
hose = lambda hx, hy, hz: dict(k="manguera3", pts=[[JX - 5.4, .82, 1.35], [JX - 5.2, .3, 1.8], [JX - 4.6, .05, 2.4], [JX - 3.4, .05, 3.0], [JX - 2.6, .05, 2.3], [JX - 3.3, .05, 1.7], [JX - 2.0, .05, 2.2], [hx - .5, .1, hz + .75], [hx - .3, .45, hz + .5], [hx - .1, hy - .1, hz + .2], [hx, hy, hz]])
XB = .5; BZ = -3.4                                                # centro y fondo de la fila en bañador
def band(faces, ps, **k): return [ch("b" + w[1], JX + XB + x, BZ, f, ps[i] if isinstance(ps, list) else ps, id="b" + w[1], **k) for i, ((w, x), f) in enumerate(zip(FILA, faces))]
HX, HY, HZ = JX - .42, .98, 2.75
def pj(face="k_contento", **k): return ch("pj", JX - .82, 2.5, face, look=[12, 0], reach=dict(L=[HX - .16, HY - .1, HZ + .16], R=[HX - .02, HY, HZ + .04]), **k)
CJ = dict(p=(J(.15), 3.35, 7.9), l=(J(.12), .82, -1.0), fov=48)
S("10_manguera_jardin", chars=[pj()] + band(["k_chulo", "k_contento", "k_contento", "k_chulo", "k_contento"], QU), mood="jardin", obj3=[hose(HX, HY, HZ)], **CJ)
S("11a_moja_a_uno", chars=[pj()] + band(["k_contento", "k_contento", "k_sorpresa", "k_contento", "k_contento"], [RISA, TRIPA, SUSTO, TRIPA, QU]), mood="jardin",
  obj3=[dict(k="chorro3", p=[HX, HY, HZ - .05], to=[J(XB), .85, BZ + .3], h=.5, w=.055, u=.3), dict(k="charco3", p=[J(XB), .012, BZ + .3], w=.5, l=.25), hose(HX, HY, HZ)], **CJ)
S("11b_los_moja_a_todos", chars=[pj("k_chulo")] + band(["k_sorpresa"] * 5, SUSTO), mood="jardin",
  obj3=[dict(k="agua3", p=[HX, HY, HZ - .05], a0=[J(XB - 1.6), 1.2, BZ + .3], a1=[J(XB + 1.55), 1.2, BZ + .3], h=.35, u=.4), dict(k="charco3", p=[J(XB), .012, BZ + .4], w=1.8, l=.35), hose(HX, HY, HZ)], **CJ)
# 12 los perdigones salen igual: a lo ancho (cámara lenta, hacia nosotros)
g12, d12 = (.16, .74, -2.75), (-.2, -.03, -1)
A("12_a_lo_ancho", [ch("pt", .0, -2.35, "k_chulo", look=[-4, 6], reach=coge(g12, d12))], yaw=180, elev=24, fov=46, m=1.1, pies=1500, extra=[(-1.0, .7, -4.6), (.95, .7, -4.6)], medio=880, abre=1,
  obj3=[gun(g12, d12, 1), dict(k="perdigones3", p=on(g12, d12, .88, .02), d=list(d12), r=1.15, a=.62, tr=.85, ps=.85, hot=.15)])
# 13 silencio… cruje una rama
A("13a_sargento_ni_respira", [ch("sg", .55, 1.0, "k_sorpresa", MUERDE, look=[-6, 0], head=[0, 6, 0]), ch("tp", -.5, .6, "k_sorpresa", MUERDE, look=[6, 0])], fov=40, extra=[(1.0, 1, 1), (-.95, 1, .6)])
A("13b_escucha", [ch("pt", 0, -2.35, "k_contento", OREJA, head=[0, 0, 7], reach=dict(L=[.30, .66, -2.6]))], yaw=180, elev=5, fov=36, m=1.15, extra=[(.62, 1, -2.5), (-.62, 1, -2.5)], abre=1, obj3=[gun((.30, .70, -2.65), (.18, -.85, -.1), 1, up=(0, .1, -1)), dict(k="hojita3", p=[-.5, 1.75, -2.9], r=[.6, .4, .8], s=1.0)])
S("13c_cruje_una_rama", (.35, .95, -4.3), (.05, .74, -7.6), 42, [ch("v3", .02, -7.6, "k_sorpresa", QU, legIK=PASO)], hide=["tallos", "telon"], obj3=[dict(k="rama3", p=[.14, .06, -7.35], r=[0, .2, 0], k2=1, s=1.3)], fx=[dict(t="polvo", p=[.14, .1, -7.3], r=16)])
S("13d_tiembla_la_hoja", (.6, 1.6, -2.6), (.45, 1.3, -7), 44, [], tiembla=dict(x=.4, a=.22), obj3=[dict(k="hojita3", p=[.45 + .35 * math.cos(i * 2.2), 1.9 - .28 * i, -5.6 + .1 * i], r=[i * .9, i * 1.7, i], s=1.2) for i in range(5)])
# ================= 14 MOMENTO ESPECIAL =================
g14, d14 = (.30, .82, -2.65), (-.62, .02, -.62)
A("14a_aviso_abre_los_ojos", [ch("pt", 0, -2.35, "k_rabia", look=[-4, 0], reach=coge(g14, d14))], yaw=196, elev=7, fov=36, m=1.15, extra=[(-.55, .8, -3.3), (.6, 1, -2.4)], abre=1, obj3=[gun(g14, d14, 1), dict(k="hojita3", p=[-.62, 1.3, -3.2], r=[1.1, .3, .5], s=.8)], brisa=0)
gb, db = (.05, .85, -2.4), (-.25, .02, -1); bm = on(gb, db, .9, .02)
S("14b_bum_abanico", (3.5, 3.5, 1.4), (-.45, .95, -2.75), 52, [ch("pt", .2, -1.95, "k_esfuerzo", look=[-10, 0], lean=-12, rot=-9, legIK=ABRE, reach=coge(gb, db))],
  obj3=[gun(gb, db, 1), dict(k="abanico3", p=bm, d=[-.1, 0, -1], r=2.7, a=.85), dict(k="ondaP3", p=bm, d=[-.1, 0, -1], r=2.8)] + [dict(k="humo3", p=[bm[0] + .4 * math.cos(i * 2), bm[1] + .1 * i, bm[2] - .1], s=.5 + .1 * i, o=.4) for i in range(5)], flash=4, flashP=[bm[0], bm[1] + .8, bm[2] - .5], brisa=0)
pc = [0, 1.0, -3.2]
S("14c_perdigones_cortan", (-2.6, 4.2, .4), (.1, .75, -6.0), 54, [], telon=.13, obj3=[dict(k="perdigones3", p=pc, d=[0, 0, -1], r=3.0, a=.78, tr=1.8, hot=.35, ps=1.25), dict(k="ondaP3", p=pc, d=[0, 0, -1], r=3.3)] + [dict(k="hojita3", p=[-2.6 + i * .37, 1.45 + .5 * math.sin(i * 2.3), -6.0 + .3 * math.cos(i * 3)], r=[i * .9, i * 1.7, i], s=1.2) for i in range(15)], brisa=0)
A("14d_cae_el_telon", cinco(["k_sorpresa"] * 5, [SUSTO, QU, SUSTO, QU, SUSTO]), elev=8, fov=48, pies=1680, extra=[(-1.55, 1, EZ), (1.5, 1, EZ)], telon=.40, obj3=[dict(k="hojita3", p=[-2.0 + i * .3, 2.3 - .8 * abs(math.sin(i * 1.3)), -5.6 + .5 * math.cos(i * 3)], r=[i * .9, i * 1.7, i], s=1.2) for i in range(14)])
A("14e_los_cinco_helados", cinco(["k_sorpresa"] * 5, [QU, QU, SUSTO, QU, FUSIL]), elev=8, fov=46, pies=1680, extra=[(-1.55, 1, EZ), (1.5, 1, EZ)], telon=2.0, obj3=[dict(k="hojita3", p=[-.2, 1.9, -7.4], r=[1, .5, .7], s=1.2)])
CA = [(-.55, -78), (-.5, -56), (0, -36), (.55, -18), (1.15, -5)]        # dominó de derecha a izquierda
def cae(L, **k): return [dict(ch(w, x, EZ + .02 * i, "k_sorpresa", SUSTO), rot=r) for i, ((w, _), (x, r)) in enumerate(zip(FILA, L))]
S("14f_caen_en_domino", (-.8, 2.4, 1.6), (-.85, .85, EZ), 48, cae(CA), telon=2.0, obj3=[dict(k="casco3", p=[.75, .42, -6.6], r=[.15, 0, -.5], s=1.3), dict(k="hojita3", p=[1.2, 1.9, -7.2], r=[1, .5, .7], s=1.2)], fx=[dict(t="polvo", p=[-2.1, .15, EZ + .3], r=26)])
CT = [(-.6, -88), (-.1, -84), (.5, -90), (1.0, -82), (1.6, -87)]
S("14g_escala", (2.6, 5.6, 6.2), (-.25, .3, -3.6), 50, [ch("pt", .0, -1.2, "k_sorpresa", look=[-4, 0], legIK=dict(hip=[0, 470], L=[-190, 0], R=[190, 0], kneeOut=.4), reach=coge((.15, .55, -.95), (-.75, .25, -.3))), ch("sg", 1.35, .9, "k_sorpresa", GRITA), ch("tp", -.35, 1.6, "k_sorpresa", SUSTO), ch("lg", -1.0, -.2, "k_sorpresa", GRITA)]
  + cae(CT), telon=2.4, obj3=[gun((.15, .55, -.95), (-.75, .25, -.3), 1)] + [dict(k="humo3", p=[.1 * i - .3, .9 + .16 * i, -2.0 - .5 * i], s=.6 + .14 * i, o=.3) for i in range(6)])
# ================= 15 REMATE =================
GS = (-.5, .60, 1.0)
gz = (.62, .86, .86)
A("15a_sargento_aplasta_la_suya", [ch("sg", .2, .3, "k_esfuerzo", pose((60, 200), (200, 0)), look=[4, 18], lean=5, reach=dict(R=list(gz), L=on(GS, D0, .1, .02)), legIK=ABRE), ch("pt", -.98, -.2, "k_sorpresa", look=[10, 4], reach=coge((-.78, .74, .1), (-.75, .1, .3)))], fov=42, elev=8, extra=[(.95, 1, .3), (-1.2, 1, .1), (.0, .1, 1.4)],
  obj3=[gun(GS, D0, .7), maza(gz, (-.8, -.36, .3)), gun((-.78, .74, .1), (-.75, .1, .3), 1, up=(.1, .5, .9))] + [dict(k="chispa3", p=[.36 + .14 * math.cos(i * 1.3), .7 + .1 * abs(math.sin(i * 2)), 1.12], s=.06) for i in range(6)], fx=[dict(t="chispa", p=[.34, .66, 1.14], r=52)], flash=.8, flashP=[.3, 1.0, 1.7])
gs, ds = (.34, .82, .72), (.72, .24, .25); gq, dq = (-.66, .74, .42), (-.72, .24, .25)
A("15b_cuac", [ch("sg", .6, .3, "k_chulo", look=[0, 0], talk=1, reach=cogeI(gs, ds)), ch("pt", -.82, .1, "k_contento", look=[8, 0], reach=coge(gq, dq))], fov=42, elev=5, extra=[(1.12, 1, .8), (-1.25, 1, .5)], obj3=[gun(gs, ds, 1, up=UP), gun(gq, dq, 1, up=(.1, .45, .9))])
json.dump(P, open('planos89.json', 'w'), ensure_ascii=False, indent=0); print(len(P), 'planos')
