# escenas110_a.py — (lo carga escenas110.py con exec) PARTE A, frases 1-5, de 0 s a T_AB, UNA sola toma: brochazo → casa entera → tarjeta y vecinos → cajero → cola → el rico en su trono. Rellena FA y PLA. Todo nombre propio acaba en _a.
# ================= MOMENTOS =================
Y1_a, COL_a, TAR_a, LAD_a, F1_a = tw(1, "y"), tw(1, "colgó"), tw(1, "tarjeta", 1), tw(1, "lado"), ult(1)
V2_a, PRU_a, POR_a, ACA_a, Y2_a, CAJ_a, ESC_a, CIN_a, EUR_a, F2_a = ini(2), tw(2, "prueba"), tw(2, "por"), tw(2, "acaso"), tw(2, "y"), tw(2, "cajero"), tw(2, "escupe"), tw(2, "cincuenta"), tw(2, "euros"), ult(2)
V3_a, MIN_a, COLA_a, VUE_a, MAN_a, F3_a = ini(3), tw(3, "minutos"), tw(3, "cola"), tw(3, "vuelta"), tw(3, "manzana"), ult(3)
V4_a, SEI_a, DIA_a, ASI_a, VUL_a, TOD_a, DIS_a, F4_a = ini(4), tw(4, "seiscientos"), tw(4, "día"), tw(4, "así"), tw(4, "vuelven"), tw(4, "todos"), tw(4, "días"), ult(4)
V5_a, RIC_a, BRI_a, TRO_a, PAG_a, TON_a, F5_a = ini(5), tw(5, "rico"), tw(5, "brinda"), tw(5, "trono"), tw(5, "paga"), tw(5, "tonto"), ult(5); RI0_a, RI1_a = RISAS[0]
T_TIR_a = .92      # la cámara sale disparada hacia atrás
T_CIE_a = 1.40     # se cierra el 0
T_LAN_a = COL_a + .06      # lanza la tarjeta
T_CLA_a = TAR_a + .26      # la tarjeta se engancha en el cordel
T_COG_a = LAD_a + .42       # el abuelo la arranca
T_LLE_a = 5.10             # llega al cajero
T_MET_a = POR_a + .22      # la mete en la ranura
T_PUM_a = ESC_a + .02      # el cajero escupe
T_BOF_a = T_PUM_a + .11    # el billete le da en la cara
T_DES_a = T_PUM_a + .66    # se lo despega
T_SUB_a = F2_a + .02       # la cámara sube como un cohete
def Pm_a(f, dx, dy): _, _, R, U, _, _ = ejes(CAM); return [f[j] + dx * R[j] + dy * U[j] for j in range(3)]      # sitio a dx metros a la derecha y dy de alto de los pies, en el plano del dibujo
MANOS_a = dict(v01=((-.50, .84), (.52, .84)), v02=((-.30, .80), (.32, .80)), v03=((-.36, .76), (.36, .76)), v04=((-.36, .80), (.36, .80)), v05=((-.56, .90), (.56, .90)), v06=((-.32, .80), (.32, .80)), v07=((-.44, .86), (.44, .86)), v08=((-.34, .80), (.34, .80)), v09=((-.36, .76), (.36, .76)), v10=((-.30, .78), (.30, .80)), v11=((-.50, .84), (.50, .84)), v12=((-.34, .80), (.34, .80)), v13=((-.60, .90), (.60, .90)), v14=((-.34, .82), (.34, .82)), v15=((-.36, .76), (.36, .76)), v16=((-.44, .86), (.44, .86)), v17=((-.30, .78), (.30, .78)), v18=((-.50, .84), (.50, .84)), v19=((-.34, .80), (.34, .80)), v20=((-.36, .76), (.36, .76)), v21=((-.56, .90), (.56, .90)), v22=((-.44, .86), (.44, .86)), v23=((-.32, .82), (.32, .82)), v24=((-.36, .76), (.36, .76)))
def salto_a(t, t0, d, h):      # salto con anticipación: se agacha .08 s, vuela y al caer encoge
    u = (t - t0) / d; return h * 4 * u * (1 - u) if 0 < u < 1 else 0
def piernas_a(h, k=1): u = min(1, h / .22); return dict(hip=[0, round(-10 * u, 1)], L=[round(-46 * u * k, 1), round(-80 * u, 1)], R=[round(44 * u * k, 1), round(-110 * u, 1)], rotL=round(12 * u, 1), rotR=round(20 * u, 1), kneeOut=.4)
def sube_a(t, t0):      # brota del suelo: sale disparado, se pasa y cae → (alto, empuje)
    u = t - t0
    if u < 0: return None
    if u < .20: return -1.95 + 1.95 * u / .20
    return salto_a(t, t0 + .20, .30, .40)
# ================= FRASE 1: EL PINTOR, SU BROCHAZO Y LA TARJETA =================
LB_a = 770      # de la mano a la punta de las cerdas, en unidades del dibujo
OV_a = [(3.52 + .92 * math.cos(pi * (.42 + 2.03 * i / 89)), 2.57 + 1.60 * math.sin(pi * (.42 + 2.03 * i / 89))) for i in range(90)]
AC_a = [0]
for _p, _q in zip(OV_a, OV_a[1:]): AC_a.append(AC_a[-1] + math.dist(_p, _q))
def cero_a(t): return kl(t, [(-.30, .16), (0, .27), (.46, .54), (.74, .60), (.98, .70), (T_CIE_a, 1.0), (9, 1.0)])
def punta_a(u):      # por dónde va la brocha sobre la pared
    q = max(0, min(1, u)) * AC_a[-1]; i = next((j for j in range(1, 90) if AC_a[j] >= q), 89); k = (q - AC_a[i - 1]) / (AC_a[i] - AC_a[i - 1]); return [OV_a[i - 1][0] + (OV_a[i][0] - OV_a[i - 1][0]) * k, OV_a[i - 1][1] + (OV_a[i][1] - OV_a[i - 1][1]) * k, .05]
RB_a = [(-.3, 108), (0, 100), (.46, 34), (.74, 18), (1.0, -58), (1.22, -112), (T_CIE_a, -142), (1.9, -196), (2.6, -172), (4, -186)]      # giro de la brocha
OFF_a = [(0, (.40, -1.14)), (.46, (.46, -1.12)), (.74, (.34, -1.16)), (1.0, (-.14, -1.24)), (T_CIE_a, (-.10, -1.22))]      # los pies respecto a la mano
SB_a = 1.28
def manoB_a(t): r = kl(t, RB_a); q = punta_a(cero_a(t)); z = .85; _, _, R_, U_, _, _ = ejes(CAM); l = LB_a * SB_a * MD["pi"][0] / 1700 * pr(CAM, q)[2] / pr(CAM, [q[0], 1.2, z])[2]; a = rad(r); h = [q[j] - l * (-math.sin(a) * R_[j] - math.cos(a) * U_[j]) for j in range(3)]; h[2] = z; return h
def volando_a(t):      # ya suelto de la pared: sale lanzado hacia arriba y se queda columpiándose en la cuerda
    y = t - T_CIE_a; w = math.exp(-y * .55); return [4.02 + .55 * math.sin(y * 2.3 - .5) * w, kl(y, [(0, 3.05), (.55, 4.42), (.95, 4.20), (1.4, 4.28), (2.4, 4.20)]), .85 + .35 * math.sin(min(1, y / .9) * pi) * w]
def pie_a(t):
    if t < T_CIE_a: h = manoB_a(t); o = kl(t, OFF_a); a = [h[0] + o[0], h[1] + o[1], .85]
    if t < T_CIE_a - .16: return a
    b = volando_a(max(t, T_CIE_a));
    if t >= T_CIE_a: return mix(PI0_a(), b, ss(T_CIE_a, T_CIE_a + .30, t))
    return a
def PI0_a():
    global CAM; c = CAM; CAM = cam_t(T_CIE_a); h = manoB_a(T_CIE_a); CAM = c; o = OFF_a[-1][1]; return [h[0] + o[0], h[1] + o[1], .85]
def pintor_a(t, s):
    if t > 4.5: return
    f = pie_a(t); f = r3(f); r = kl(t, RB_a); pin = t < T_CIE_a + .04
    H1 = anca(manoB_a(t)) if pin else None; m = kl(t, [(0, -.30), (.5, -.28), (1.0, .24), (T_CIE_a, .24)]); a = rad(r)
    H2 = anca([H1["q"][0] - math.sin(a) * m, H1["q"][1] - math.cos(a) * m, H1["q"][2]]) if pin else None
    k = math.sin(t * 7.5); q = lambda a, b: a + b * k
    ki = kl(t, [(0, 1), (.5, -1), (.74, .6), (1.0, -1), (1.35, 1), (1.7, -.8), (2.1, .8), (2.6, -.6), (3.1, .6), (3.6, -.5), (4.4, .4)])
    L_ = [(0, H1 or (-.5, 1.9))] if pin else [(0, (-.52, 1.90)), (Y1_a, (-.62, 1.60)), (LAD_a, (-.50, 1.86))]
    R_ = [(0, H2 or (.4, 1.5))] if pin else [(0, (.66, 1.72)), (1.72, (.30, .84)), (2.02, (.62, 1.66)), (T_LAN_a - .14, (.72, 1.96)), (T_LAN_a - .02, (.50, 1.12)), (T_LAN_a + .40, (.56, 1.90)), (LAD_a, (.66, 1.20)), (LAD_a + .25, (.60, 1.80))]
    pj(s, "pi", "pi", f, dict(rap=1.25, c=[(0, "k_burla"), (.70, "k_esfuerzo"), (T_CIE_a - .02, "k_carcajada"), (2.05, "k_pillo"), (T_LAN_a + .3, "k_carcajada")],
        L=L_, R=R_, le=[(0, -12), (.40, -4), (.66, 9), (.92, -14), (T_CIE_a, 8), (1.9, -7), (T_LAN_a - .1, 9), (T_LAN_a + .05, -9), (LAD_a, 5)],
        lk=[(0, (-.8, .1)), (.40, (-.4, .7)), (.95, (.8, .1)), (1.2, (.4, -.7)), (T_CIE_a + .1, (0, 0)), (2.0, (.6, .2)), (T_LAN_a, (-.4, .8)), (LAD_a, (-.2, .7))],
        ti=[(0, -9), (.40, 6), (.66, -7), (.95, 9), (T_CIE_a, -8), (1.8, 8), (T_LAN_a, -8), (LAD_a, 6)], be=[(0, -16), (.46, 14), (.74, -10), (1.0, 20), (T_CIE_a + .1, -18), (2.0, 10), (T_LAN_a, -10)], imp=[(.10, .05), (.74, -.05), (1.02, .08), (T_CIE_a, .07), (T_LAN_a, .05)]),
        legs=dict(hip=[0, 0], L=[round(-90 - 50 * ki), round(-120 - 100 * ki)], R=[round(95 - 40 * ki), round(-120 + 90 * ki)], rotL=round(12 + 20 * ki), rotR=round(-14 + 16 * ki), kneeOut=.5), air=max(0, f[1]), rot=round(kl(t, [(0, 0), (.6, -4), (1.0, 12), (1.6, -12), (2.3, 7), (3.2, -5), (4.4, 3)]), 2), oL=O("brocha", SB_a if pin else round(lerp(SB_a, 1.1, ss(T_CIE_a, 2, t)), 3), round(r, 1), cha=0 if t < T_CIE_a + .3 else 1), oR=O("tarjeta", .62, -10) if visto(t, 1.86, T_LAN_a) else dict(k="nada"))
    c = [3.72, 9.5, 1.12]; d = math.dist(c[:2], f[:2]); s.bg.append(dict(t="cuerda94", pts=[c, r3([f[0] + .02, f[1] + 1.02, f[2]])], w=.055, sag=[0.]))
    # gotas que salen de la brocha y caen, pegadas a la pared (nada cerca del objetivo)
    b = []
    for j in range(46):
        t0 = -.35 + 1.80 * j / 46; y = t - t0; u = cero_a(t0)
        if 0 < y < .85:
            p, p2 = punta_a(u), punta_a(min(1, cero_a(t0 + .04))); v = [(p2[0] - p[0]) / .04 * .55 + (H(j, 1) - .5) * 1.8, (p2[1] - p[1]) / .04 * .5 + .8 + (H(j, 2) - .3) * 1.8]; x, yy = p[0] + v[0] * y, p[1] + v[1] * y - 4.9 * y * y
            if yy > .1: b.append(r3([x, yy, .12 + (.5 + .7 * H(j, 3)) * y]) + [round((.012 + .030 * H(j, 4)) * min(1, (.85 - y) / .2), 4), j + 1, round(math.degrees(math.atan2(-(v[1] - 9.8 * y), v[0])), 1), round(1 + .7 * H(j, 5), 2)])
    if b: s.fx.append(dict(t="vuela110", b=b))
    if visto(t, T_TIR_a + .02, T_TIR_a + .62): s.fx.append(dict(t="tiron110", a=round(.9 * hop((t - T_TIR_a - .02) / .60), 2), c=[620, 900]))
CA0_a, CA1_a = [4.85, 5.75, 1.3], [.5, 1.50, 13.47]
def tarj_a(t):      # la tarjeta en 3D: del dedo del pintor al cordel, y de la mano del abuelo a la ranura
    if visto(t, T_LAN_a, T_CLA_a): u = lin(T_LAN_a, T_CLA_a, t); w = u ** 1.15; p = [lerp(CA0_a[0], CA1_a[0], w), lerp(CA0_a[1], CA1_a[1], w) + 2.3 * 4 * w * (1 - w), lerp(CA0_a[2], CA1_a[2], w)]; return dict(p=r3(p), r=[round(-4 * pi * (1 - u) - .15, 3), round(6 * pi * (1 - u), 3), round(1.4 * (1 - u), 3)], s=round(lerp(.7, 1.25, u), 3), vuela=1)
    if visto(t, T_CLA_a, T_COG_a): y = t - T_CLA_a; g = golpe(t, T_CLA_a, 2.6, 13); return dict(p=[CA1_a[0], round(CA1_a[1] + .07 * golpe(t, T_CLA_a, 7, 26), 4), CA1_a[2]], r=[round(-.12 + .62 * g, 3), round(-.10 + .30 * golpe(t, T_CLA_a, 2.2, 9), 3), round(.05 + .20 * golpe(t, T_CLA_a, 3, 11), 3)], s=1.25)
    if visto(t, T_MET_a, T_MET_a + .24): u = ss(T_MET_a, T_MET_a + .20, t); return dict(p=[-16.2, 2.0, round(7.78 - .42 * u, 4)], r=[-1.571, 0, 1.571], s=.42, vuela=1)
    if t > V5_a - .4: return dict(r=[round(-.10 + .10 * math.sin(t * 5), 3), round(.12 * math.sin(t * 3.3), 3), .04], s=1.0)
    return None
# ---------- los vecinos que brotan
FIL_a = [(12.80, [("v09", -.46), ("v06", 1.86)]), (11.85, [("v05", -1.32), ("v12", -.12), ("v20", 1.02), ("v11", 2.30)]), (10.95, [("v16", -1.75), ("v02", -.72), ("v03", .42), ("v18", 1.55), ("v10", 2.80)]), (9.05, [("v01", -2.35), ("v19", -1.25), ("v08", -.20), ("v13", .95), ("v14", 1.95), ("v17", 2.90), ("v07", 3.80)])]
VEC_a = [(w, x, z) for z, F_ in FIL_a for w, x in F_]
if "n01" in MD: VEC_a.insert(1, ("n01", 1.42, 13.10))      # los niños, delante y más bajos, con su helado
if "n02" in MD: VEC_a.insert(2, ("n02", -1.00, 13.12))
MANOS_a.update(n01=((-.30, .52), (.30, .62)), n02=((-.30, .52), (.30, .62)))
CS_a = ["k_sorpresa", "k_pasmo", "k_sorpresa", "k_pillo", "k_pasmo", "k_contento", "k_sorpresa"]
def haz_a(f, q):      # hacia dónde mira quien está en f si mira al punto q, en pantalla
    a = pr(CAM, q); b = pr(CAM, [f[0], f[1] + 1.6, f[2]]); d = (a[0] - b[0], a[1] - b[1]); n = math.hypot(*d) or 1; return (round(.95 * d[0] / n, 2), round(.8 * d[1] / n, 2))
def vecinos_a(t, s):
    if not T_LAN_a < t < 5.3: return
    for i, (w, x, z) in enumerate(VEC_a):
        if w == "v09": continue
        t0 = T_CLA_a - .52 + .030 * ((i * 5) % 17); y = sube_a(t, t0)
        if y is None: continue
        f0 = [x, 0, z]; hk = .66 if w[0] == 'n' else 1; tj = haz_a(f0, CA1_a) if t < T_COG_a + .05 else (-.95, .05); A, B = MANOS_a[w]; sd = i * .37; lj = LAD_a + .04 * (i % 2); j2 = T_COG_a + .10 + .022 * i; y = max(y, salto_a(t, lj + .02, .24, .13)) if t > t0 + .50 else y; y = max(y, salto_a(t, j2, .30, .22)) if t > j2 else y
        otro = (-.6 if (i * 7) % 3 else .6, -.35)
        pj(s, w, w, [x, y, z], dict(rap=1.25, c=[(0, "k_contento" if i % 2 else "k_chulo"), (lj, CS_a[i % 7]), (j2, ["k_sorpresa", "k_contento", "k_pasmo"][i % 3])],
            L=[(0, (A[0] - .16, A[1] + .75 * hk)), (t0 + .28, A), (lj, (A[0] - .10, A[1] + .28 + .2 * (i % 3))), (lj + .26, A), (j2, (A[0] - .12, (1.55 + .1 * (i % 3)) * hk)), (j2 + .34, (A[0] - .05, 1.10 * hk))], R=[(0, (B[0] + .16, B[1] + .75 * hk)), (t0 + .28, B), (lj, (B[0] + .10, B[1] + .28 + .2 * ((i + 1) % 3))), (lj + .26, B), (j2, (B[0] + .10, (1.55 + .1 * ((i + 1) % 3)) * hk)), (j2 + .34, (B[0], 1.05 * hk))],
            lk=[(0, (0, -.5)), (t0 + .26, otro), (lj, tj), (j2, (-.95, .05))], ti=[(0, 6 - 12 * (i % 2)), (t0 + .26, 5 * (1 if otro[0] < 0 else -1)), (lj, -9 * tj[0]), (j2, 9)], le=[(0, 0), (t0 + .26, 3 - 6 * (i % 2)), (lj, 8 * tj[0]), (j2, -8)], be=[(0, 0), (lj, 10 * tj[0]), (j2, -14)],
            imp=[(t0 + .02, .16), (t0 + .50, -.13), (lj, .05), (j2 + .30, -.08)]), legs=piernas_a(max(0, y)) if y > .02 else None, air=max(0, y), oL=dict(k="nada"), oR=O("vasoP", 1.1, 6) if w == "n01" else O("helado", 1.1, 8) if w == "n02" else dict(k="nada"))
        polvo(s, t0 + .02, [x, 0, z + .1], .30, 4, i, .5, "#cfd8b0" if z < 10.4 else "#e6dfd2", .5)
# ================= FRASE 2: EL ABUELO DE LA BOINA PRUEBA =================
XV_a = [(0, -.46, 12.8, 0), (T_COG_a - .30, -.46, 12.8, 0), (T_COG_a - .05, -.02, 12.82, 0)]
Z1_a, Z2_a = 4.23, 4.72; BOT_a = [(T_COG_a + .10, -.02, 12.82), (Z1_a, -5.3, 12.75), (Z2_a, -10.4, 11.9), (T_LLE_a, -14.25, 9.35)]      # tres zancadas gigantes hasta el cajero
VG_a = [-15.62, 0, 8.90]      # su sitio en el cajero
def abu_a(t):      # → sitio de los pies, vuelo (0..1), zancada
    if t < T_CLA_a - .5: return None
    if t < T_COG_a + .10: u = ss(T_COG_a - .28, T_COG_a - .04, t); y = sube_a(t, T_CLA_a - .46) or 0; return [lerp(-.46, -.02, u), max(y, .10 * hop(u)), 12.8] if t >= T_CLA_a - .46 else None, 0, 0
    for n, (a, b) in enumerate(zip(BOT_a, BOT_a[1:])):
        if t < b[0]: u = (t - a[0]) / (b[0] - a[0]); v = .5 - .5 * math.cos(pi * u); w = .06 * v + .94 * u; return [lerp(a[1], b[1], w), (.95, .80, .55)[n] * 4 * u * (1 - u), lerp(a[2], b[2], w)], hop(u), n
    x = kl(t, [(T_LLE_a, -14.25), (T_LLE_a + .22, VG_a[0]), (T_BOF_a - .02, VG_a[0]), (T_BOF_a + .20, -14.78), (T_DES_a, -14.72), (CIN_a + .72, -14.86), (F2_a + .1, -14.86)]); z = kl(t, [(T_LLE_a, 9.35), (T_LLE_a + .2, VG_a[2]), (T_BOF_a, VG_a[2]), (T_BOF_a + .22, 9.75), (F2_a, 9.75)]); y = salto_a(t, T_BOF_a - .01, .24, .34) + salto_a(t, EUR_a + .02, .28, .30) + salto_a(t, EUR_a + .34, .26, .24)
    if t > T_SUB_a: q = va("v09", t, [(T_SUB_a + .06, -14.86, 9.75), (T_SUB_a + 1.5, -6.2, 12.4), (T_SUB_a + 2.4, 1, 12.6)], 235, 150); return [q[0][0], salto_a(t, T_SUB_a + .06, .3, .3), q[0][1]], 0, q
    return [x, y, z], 0, 0
RAN_a = [-16.2, 2.0, 7.80]; TEC_a = [[-17.12, 1.32, 7.62], [-16.96, 1.32, 7.62], [-17.10, 1.26, 7.70], [-16.98, 1.36, 7.56]]
PUL_a = [T_MET_a + .36 + .125 * j for j in range(4)]      # las cuatro teclas
def bill_a(t):      # el billete: escupido, pegado a la cara, despegado y a contraluz → [x,y,z,rx,ry,rz,escala] y sus dos esquinas
    if t < T_PUM_a: return None
    q = abu_a(t); f = q[0]
    cara = [f[0] + .02, f[1] + 1.46, f[2] + .46]
    if t < T_BOF_a: u = (t - T_PUM_a) / (T_BOF_a - T_PUM_a); a = [-17.0, .80, 7.75]; p = [lerp(a[j], cara[j], u) for j in range(3)]; p[1] += .30 * hop(u); return p + [-.5 + .5 * u, .8 * (1 - u), 2.6 * (1 - u) + .12, lerp(1.0, 1.75, u)]
    if t < T_DES_a: y = golpe(t, T_BOF_a, 5, 24); return cara + [.10 * y, .25 * y, .12 + .22 * y + .05 * math.sin(t * 19), 1.75 + .25 * y]
    k = kl(t, [(T_DES_a, 0), (T_DES_a + .16, .55), (CIN_a + .56, 1), (99, 1)]); d = Pm_a(f, .02 + .52 * k, 1.46 + .66 * k); bail = .10 * math.sin((t - EUR_a) * 15) * ss(EUR_a, EUR_a + .1, t)
    return [d[0], d[1] + bail, d[2] + .46, -.10 * k, .10 * math.sin(t * 9) * (1 - k), .12 + .10 * k + bail * 1.6, 1.75 - .30 * k]
def abuelo_a(t, s):
    q = abu_a(t)
    if not q or q[0] is None or t > 11.2: return
    f, vu, n = q; air = max(0, f[1]); rem = ss(Y2_a, T_PUM_a - .06, t) * (t < T_PUM_a); tj = haz_a([f[0], 0, f[2]], CA1_a)
    if isinstance(n, tuple): lg = n[1]
    elif vu: lg = dict(hip=[0, round(-24 * vu, 1)], L=[round((-250 if n != 1 else 90) * vu, 1), round((-60 if n != 1 else -210) * vu, 1)], R=[round((190 if n != 1 else -220) * vu, 1), round((-210 if n != 1 else -50) * vu, 1)], rotL=round((26 if n != 1 else -20) * vu, 1), rotR=round((-26 if n != 1 else 24) * vu, 1), kneeOut=.4); lg["L"], lg["R"] = (lg["L"], lg["R"]) if n != 1 else ([lg["R"][0], lg["R"][1]], [lg["L"][0], lg["L"][1]])
    elif t < T_LLE_a + .30 and t > T_LLE_a: u = 1 - ss(T_LLE_a, T_LLE_a + .28, t); lg = dict(hip=[round(40 * u, 1), round(70 * u + 8, 1)], L=[round(-150 * u, 1), 0], R=[round(60 * u, 1), 0], rotL=round(-22 * u, 1), rotR=0, kneeOut=.5)
    elif air > .02: lg = piernas_a(air)
    elif visto(t, T_BOF_a + .22, T_DES_a + .10): k = math.sin((t - T_BOF_a) * 17); lg = dict(hip=[round(18 * k, 1), 14], L=[-46, round(-60 * max(0, k), 1)], R=[50, round(-60 * max(0, -k), 1)], rotL=0, rotR=0, kneeOut=.4)
    else: lg = None
    B = bill_a(t); H1 = H2 = None
    if B and t > T_DES_a - .02: w_ = .30 * B[6] / 1.75; H1, H2 = anca([B[0] - w_ * .80, B[1] - .02, B[2]]), anca([B[0] + w_ * .80, B[1] + .02, B[2]])
    Lq = anca(kl(t, [(T_LLE_a, RAN_a), (T_MET_a + .20, RAN_a)] + [q for j, a in enumerate(PUL_a) for q in ((a - .045, [TEC_a[j][0], TEC_a[j][1] + .15, TEC_a[j][2]]), (a + .01, TEC_a[j]))] + [(PUL_a[3] + .10, [TEC_a[3][0], TEC_a[3][1] + .10, TEC_a[3][2]]), (PUL_a[3] + .34, Pm_a(f, -.44, 1.18))]))
    L_ = [(0, (-.36, .76)), (LAD_a, (-.50, 1.10)), (T_COG_a - .16, (-.34, .80)), (T_COG_a + .06, (-.70, 1.45)), (Z1_a, (-.55, 1.0)), (Z2_a, (-.72, 1.5)), (T_LLE_a, (-.80, 1.30)), (T_LLE_a + .08, Lq), (PUL_a[3] + .34, (-.40, 1.20)), (Y2_a + .30, (-.30, 1.34)), (T_PUM_a, (-.62, 1.36)), (T_BOF_a + .06, (-.92, 1.66)), (T_BOF_a + .26, (-.84, 1.28)), (T_BOF_a + .42, (-.86, 1.56)), (T_DES_a - .10, (-.30, 1.42))]
    R_ = [(0, (.36, .76)), (LAD_a, (.52, 1.12)), (T_COG_a - .22, anca([.62, 1.32, 13.45])), (T_COG_a + .05, (.34, 1.66)), (Z1_a, (.60, 1.30)), (Z2_a, (.36, 1.7)), (T_LLE_a, (.66, 1.10)), (T_MET_a + .10, (.09, 1.54)), (PUL_a[3] + .22, (.46, 1.20)), (Y2_a + .10, (.32, 1.34)), (T_PUM_a, (.62, 1.5)), (T_BOF_a + .06, (.94, 1.70)), (T_BOF_a + .26, (.84, 1.32)), (T_BOF_a + .44, (.86, 1.58)), (T_DES_a - .10, (.34, 1.42))]
    if H1: L_.append((T_DES_a - .02, H1 if t < CIN_a + .24 else anca(mix(H1['q'], Pm_a(f, -.50, 1.16), ss(CIN_a + .24, CIN_a + .50, t))))); R_.append((T_DES_a - .02, H2))
    if H1: L_ += [(CIN_a + .50, (-.52, 1.10)), (EUR_a, (-.60, 1.62)), (EUR_a + .28, (-.50, 1.26)), (EUR_a + .42, (-.62, 1.66))]
    en = visto(t, T_COG_a, T_MET_a); tr = 2.2 * math.sin(t * 47) * rem
    c = pj(s, "v09", "v09", f, dict(rap=1.3, c=[(0, "k_contento"), (LAD_a, "k_pillo"), (T_COG_a, "k_carcajada"), (T_LLE_a - .05, "k_contento"), (T_MET_a + .10, "k_miedo"), (Y2_a + .12, "k_sorpresa"), (T_PUM_a, "k_susto"), (T_BOF_a + .02, "k_dolor"), (T_DES_a + .06, "k_sospecha"), (CIN_a + .42, "k_pasmo"), (EUR_a, "k_carcajada")],
        L=L_, R=R_, le=[(0, 0), (LAD_a, 7), (T_COG_a - .22, -6), (T_COG_a - .13, 13), (T_COG_a + .06, -20), (Z1_a, -12), (Z2_a, -20), (T_LLE_a, 15), (T_LLE_a + .22, -5), (T_MET_a + .14, 5), (PUL_a[0], 4), (PUL_a[3] + .1, 11), (Y2_a + .2, -11), (CAJ_a + .2, -14), (T_PUM_a, 4), (T_BOF_a, 22), (T_BOF_a + .30, -4), (T_BOF_a + .48, 6), (T_DES_a, -2), (CIN_a + .36, -8), (EUR_a, 7), (EUR_a + .32, -7)],
        lk=[(0, (.4, -.3)), (LAD_a, tj), (T_COG_a - .30, (-.8, 0)), (T_COG_a - .12, (.7, .5)), (T_COG_a + .05, (-.95, 0)), (T_LLE_a, (-.8, -.2)), (T_MET_a + .1, (-.8, .3)), (PUL_a[3] + .1, (-.7, -.2)), (CAJ_a, (-.9, .1)), (T_BOF_a, (.6, -.6)), (T_DES_a, (0, 0)), (T_DES_a + .16, (.5, -.3)), (CIN_a + .5, (.6, -.6)), (EUR_a, (.3, -.3)), (EUR_a + .3, (0, 0))],
        ti=[(0, 5), (LAD_a, -9), (T_COG_a - .14, 8), (T_COG_a + .06, -10), (Z1_a, 8), (Z2_a, -9), (T_LLE_a, 11), (T_LLE_a + .25, -6), (T_MET_a + .14, 9), (PUL_a[1], -5), (PUL_a[3], 7), (Y2_a + .2, -8), (CAJ_a + .2, -11), (T_BOF_a, 15), (T_BOF_a + .28, -8), (T_BOF_a + .46, 5), (T_DES_a + .1, -4), (CIN_a + .4, 9), (EUR_a, -9), (EUR_a + .3, 9)],
        be=[(0, 0), (T_COG_a - .2, 20), (T_COG_a + .05, -24), (T_LLE_a, 26), (T_LLE_a + .25, -10), (T_MET_a + .1, 14), (Y2_a + .2, -16), (T_BOF_a, 34), (T_BOF_a + .3, -14), (CIN_a + .3, -16), (EUR_a, 10)], imp=[(T_CLA_a, -.12), (T_COG_a - .10, -.07), (T_COG_a + .06, .12), (Z1_a, -.14), (Z2_a, -.14), (T_LLE_a, -.15), (T_BOF_a, -.12), (T_BOF_a + .22, -.10), (EUR_a + .30, -.09), (EUR_a + .60, -.08)]),
        legs=lg, air=air, oL=dict(k="nada"), oR=dict(k="nada"), ok=["MANO"])
    # la tarjeta que se lleva: en la derecha hasta que cambia de mano en el último salto
    if en: d = "oR" if t < Z2_a else "oL"; c[d] = O("tarjeta", round(kl(t, [(T_COG_a, 1.35), (Z1_a + .1, .95), (T_LLE_a, .62), (9, .62)]), 3), round(12 * math.sin(t * 11), 1) if t < T_LLE_a else 0)
    for a, b in ((T_COG_a + .10, BOT_a[0]), (Z1_a, BOT_a[1]), (Z2_a, BOT_a[2]), (T_LLE_a, BOT_a[3]), (T_LLE_a + .10, (0, -14.8, 9.2))): polvo(s, a, [b[1], 0, b[2] + .1], .48, 7, int(a * 9), .55, "#e2dccf", .6)
    if tr: c["_"]["le"] += tr
    if visto(t, Y2_a, T_SUB_a + 1.4): encima(s, c, 'LR', .60, .02)      # las manos, por delante del billete
def cajero_a(t, s):
    # mueble: tiembla, se hincha y escupe; después, un empujón por cada saque
    q = ss(Y2_a, T_PUM_a - .05, t) * (t < T_PUM_a); g = golpe(t, T_PUM_a, 6, 20); rx = 0; sy, sx = 1 + .085 * q + .05 * q * math.sin(t * 31), 1 + .10 * q - .03 * q * math.sin(t * 31); sz = 1 + .55 * q
    if t >= T_PUM_a: sy, sx, sz = 1 - .13 * g, 1 + .07 * g, 1 - .25 * g; rx = .03 * g
    for a in SAC_a: h = golpe(t, a, 8, 21); sy -= .09 * h; sx += .05 * h
    if t > Y2_a: s.ex["sc"] = dict(cajeroM=[round(sx, 4), round(sy, 4), round(max(.7, sz), 4)]); s.ex["rot"] = dict(cajeroM=[round(rx, 4), 0, round(.022 * q * math.sin(t * 53), 4)])
    n = sum(t >= a for a in PUL_a)
    if t < T_MET_a + .22: tx = [["METE LA", 120], ["TARJETA", 120]]
    elif t < Y2_a: tx = [["PIN", 130], [" ".join("•" * n + "_" * (4 - n)), 130, "#ffd23c"]]
    elif t < T_PUM_a: tx = [["PENSANDO" + "." * (1 + int(t * 8) % 3), 110]]
    else: tx = [["50 €", 190, "#ffd23c"]]
    s.ex["cajeroTxt"] = tx; s.ex["saca"] = 1 if t > T_SUB_a else 0
    if visto(t, T_PUM_a, T_PUM_a + .22): p = bill_a(min(t, T_BOF_a)); u = (t - T_PUM_a) / .22; s.fx.append(dict(t="escupe110", a=[-17.0, .78, 7.46], b=[round(p[0] - .25, 3), round(p[1] - .15, 3), round(p[2], 3)], arc=.10, u=round(1 - u * u, 3)))
    sacude(s, T_PUM_a, 9, 13, .40); sacude(s, T_BOF_a, 14, 0, .3); polvo(s, T_PUM_a, [-17.0, .75, 7.7], .55, 9, 4, .5, "#ffffff", .5)
# ================= FRASES 3 Y 4: LA COLA QUE DA LA VUELTA A LA MANZANA =================
COLAN_a = "v08 v04 v16 v12 v02 v11 v06 v20 v05 v14 v18 v15 v19 v03 v22 v10 v13 v24 v07 v17 v01 v21 v23".split()
RUT_a = [[-16.6, 8.6], [-12.0, 8.6], [-12.0, -4.6], [-20, -4.6]]; PAS_a = .98
def ruta_a(d):
    if d <= 0: return RUT_a[0][:]
    for a, b in zip(RUT_a, RUT_a[1:]):
        l = math.dist(a, b)
        if d <= l: return [a[0] + (b[0] - a[0]) * d / l, a[1] + (b[1] - a[1]) * d / l]
        d -= l
    return RUT_a[-1][:]
SAC_a = [V4_a + .26, DIA_a - .22, DIA_a + .18, VUL_a, TOD_a - .02, DIS_a]      # cada saque: billetes, uno que se va y toda la cola que avanza
BRO_a = lambda j: 8.42 + .05 * j if j < 3 else V3_a + .10 + .100 * (j - 3)
def cola_a(t, s):
    if not 8.3 < t < 16.4: return
    for j, w in enumerate(COLAN_a):
        t0 = BRO_a(j); y = sube_a(t, t0); A, B = MANOS_a[w]
        if y is None: continue
        hu = (H(j, 3) - .5) * .20; hz = (H(j, 4) - .5) * .20
        if j < len(SAC_a) and t >= SAC_a[j] + .10:      # se va corriendo por la acera con sus billetes
            a = SAC_a[j] + .10; f, lg, wv, k = va(w, t, [(a, -16.6 + hu, 8.6 + hz), (a + .65, -14.6, 11.0 + .3 * (j % 2)), (a + 1.9, -7.6, 12.5 - .5 * (j % 3)), (a + 3.9, 4.5, 12.6 - .5 * (j % 3)), (a + 5.6, 14, 12.6)], 235, 150)
            if f[0] > 9: continue
            al = salto_a(t, a, .30, .30); L, R = bra(wv, .40, .92)
            pj(s, w, w, [f[0], al, f[1]], dict(rap=1.2, c=[(0, "k_carcajada" if j % 2 else "k_contento")], L=L, R=[(a, (.56, 1.62)), (a + .3, (.46, 1.40)), (a + .6, (.58, 1.70)), (a + .9, (.46, 1.38)), (a + 1.2, (.58, 1.66)), (a + 1.5, (.46, 1.40))], le=[(a, 9), (a + .5, 6), (a + 1.0, 10)], lk=[(a, (.6, -.4)), (a + .4, (.9, 0)), (a + .8, (0, 0)), (a + 1.2, (.8, 0))], ti=[(a, -8), (a + .35, 7), (a + .7, -6), (a + 1.1, 7)], imp=[(a, .1)]), legs=piernas_a(al) if al > .02 else lg, air=al, oR=O("billetes", .95, 6), oL=dict(k="nada"))
            if w == "v12": nina_a(s, s.ch[-1], [f[0], al, f[1]], t, t0, j, 0, lg)
            continue
        d = j * PAS_a; hy = 0; ult_ = -9
        for a in SAC_a:
            a2 = a + .12 + .020 * j; d -= PAS_a * ss(a2, a2 + .22, t); hy = max(hy, salto_a(t, a2, .24, .22)); ult_ = a2 if t >= a2 else ult_
        x, z = ruta_a(d); f = [x + hu, max(y, hy), z + hz]; lado = -.6 if z > 8 else .15; B2 = [(a + .12 + .02 * j, (B[0] + .10, B[1] + (.75 if (j + i) % 3 == 0 else .22))) for i, a in enumerate(SAC_a)]; B3 = [(a + .12 + .02 * j + .24, B) for a in SAC_a]; A2 = [(a + .12 + .02 * j, (A[0] - .10, A[1] + (.75 if (j + i) % 4 == 1 else .22))) for i, a in enumerate(SAC_a)]; A3 = [(a + .12 + .02 * j + .24, A) for a in SAC_a]
        ca = ["k_pillo", "k_contento", "k_sorpresa", "k_chulo", "k_contento"][j % 5]
        pj(s, w, w, f, dict(rap=1.1, c=[(0, "k_sorpresa"), (t0 + .5, ca), (SAC_a[1], "k_contento" if j % 2 else "k_pasmo"), (SAC_a[3], ca), (SAC_a[4], "k_carcajada" if j % 3 == 0 else "k_contento")], L=[(0, (A[0] - .14, A[1] + .75)), (t0 + .28, A)] + sorted(A2 + A3, key=lambda q: q[0]), R=[(0, (B[0] + .14, B[1] + .75)), (t0 + .28, B)] + sorted(B2 + B3, key=lambda q: q[0]),
            lk=[(0, (0, -.4)), (t0 + .3, (lado, .1))] + [(t0 + .9 + .8 * i + .3 * H(j, i), [(.7, .1), (lado, -.1), (0, 0), (lado, .2)][(i + j) % 4]) for i in range(5)], ti=[(0, 0)] + [(t0 + .4 + .55 * i + .2 * H(j, i + 9), (-6, 7, -3, 5)[(i + j) % 4]) for i in range(8)], le=[(0, 0)] + [(t0 + .5 + .6 * i + .2 * H(j, i + 5), (-3, 4, -5, 3)[(i + j) % 4]) for i in range(8)], imp=[(t0 + .02, .16), (t0 + .50, -.13)] + [(a + .36 + .02 * j, -.09) for a in SAC_a]),
            legs=piernas_a(f[1]) if f[1] > .02 else None, air=max(0, f[1]), oL=dict(k="nada"), oR=dict(k="nada"))
        if w == "v12": nina_a(s, s.ch[-1], f, t, t0, j)
        polvo(s, t0 + .02, [x, 0, z + .1], .34, 4, j, .5, "#d5dcb8" if z < 7 else "#e6dfd2", .5)
def nina_a(s, c, f, t, a0, j, corre=0, lg=None, w=0):      # n02 va de la mano de v12: salta y corre cuando ella
    if "n02" not in MD: return
    g = [f[0] + (.52 if not corre else -.56), f[1], f[2] + .30]; m = [f[0] + (.30 if not corre else -.32), f[1] + .92 + .05 * math.sin(t * 6), f[2] + .16]
    if f[1] > -.5: c["_"]["R" if not corre else "L"] = anca(m)
    pj(s, "n02", "n02", g, dict(rap=1.2, c=[(0, "k_sorpresa"), (a0 + .6, "k_contento"), (SAC_a[1], "k_pasmo"), (SAC_a[2], "k_carcajada")], **{"L" if not corre else "R": anca(m), "R" if not corre else "L": [(0, (.34 if not corre else -.34, 1.1))] + [(a0 + .5 + .42 * i, ((.34 if not corre else -.34), (.95, .70, 1.15)[i % 3])) for i in range(16)]},
        lk=[(0, (-.4, -.4)), (a0 + .7, (-.7, -.5)), (SAC_a[0], (.2, -.6)), (SAC_a[1], (-.7, -.3)), (SAC_a[2], (.5, -.6))], ti=[(a0 + .4 * i, (-7, 6)[i % 2]) for i in range(18)], le=[(a0 + .5 * i, (-3, 4)[i % 2]) for i in range(14)]), legs=piernas_a(f[1]) if f[1] > .02 else lg, air=max(0, f[1]), oR=O("helado", .8, 6) if not corre and HELA_a else dict(k="nada"), oL=O("helado", .8, -6) if corre and HELA_a else dict(k="nada"))
HELA_a = "n02" in MD
def billetes_a(t):      # los que salen volando: suben, planean y se quedan en el suelo
    o = []; B = bill_a(t)
    if B and t < T_SUB_a + 1.2: o.append([round(v, 4) for v in B])
    if t > T_SUB_a:
        for k, a in enumerate(SAC_a):
            for j in range(7 if k in (1, 4, 5) else 4):
                y = t - a - .015 * j
                if y < 0 or t > 15.6: continue
                v = [(H(j, k * 5 + 1) - .35) * 5.0, 5.2 + 2.6 * H(j, k * 5 + 2), 2.2 + 3.2 * H(j, k * 5 + 3)]; p = [-17 + v[0] * (1 - math.exp(-1.5 * y)) / 1.5, 0, 7.6 + v[2] * (1 - math.exp(-1.5 * y)) / 1.5]; h = .8 + v[1] * (1 - math.exp(-2.6 * y)) / 2.6 - 1.15 * max(0, y - .15); en = h > .03; h = max(.03, h); yy = y if en else 1.7 + .3 * H(j, k)
                o.append([round(p[0] + (.18 * math.sin(yy * 6 + j) if en else .18 * math.sin(yy * 6 + j)), 3), round(h, 3), round(p[2], 3), round(-1.45 + (.9 * math.sin(yy * 7 + j) if en else 0), 3), round((.8 * math.sin(yy * 5 + 2 * j) if en else 0), 3), round(yy * 3 + j, 3), 1.35])
    return o
def hora_a(t): return kl(t, [(V4_a - .10, 12.5), (V4_a + .25, 15.5), (DIA_a - .42, 23.5), (DIA_a + .02, 36.0), (ASI_a + .28, 47.5), (VUL_a + .42, 60.2), (TOD_a + .28, 71.8), (DIS_a + .30, 84.5), (99, 84.5)])
# ================= FRASE 5: EL RICO BRINDA DESDE SU TRONO =================
PR_a = [13.55, .20, 8.55]
def rico_a(t, s):
    if t < V5_a - .3: return
    e = RI0_a; ja = [(e + .125 * j, j) for j in range(6)]; ja2 = [(F5_a - .02 + .12 * j, j) for j in range(3)]; rr = ss(e - .05, e + .08, t) * (1 - ss(RI1_a, RI1_a + .12, t)); w = math.sin((t - e) * 2 * pi / .25)
    kn = hop((t - TON_a - .02) / .22)
    lg = dict(hip=[round(6 * rr * w, 1), round(210 - 16 * rr * abs(w) + 10 * golpe(t, TRO_a, 6, 18), 1)], L=[-190, round(-30 - 70 * rr * max(0, w) - 60 * kn, 1)], R=[190, round(-40 - 70 * rr * max(0, -w), 1)], rotL=round(-26 + 14 * rr * w, 1), rotR=round(26 + 14 * rr * w, 1), kneeOut=.8)
    pj(s, "ri", "ri", PR_a, dict(rap=1.0, c=[(0, "k_orgullo"), (BRI_a - .05, "k_chulo"), (TRO_a, "k_guapo"), (RI0_a - .04, "k_carcajada"), (PAG_a - .02, "k_malvado"), (F5_a - .02, "k_carcajada")],
        L=[(0, (-.52, 1.16)), (BRI_a - .22, (-.42, 1.02)), (BRI_a, (-.66, 1.84)), (TRO_a - .10, (-.74, 1.70)), (TRO_a + .10, (-.72, 1.90))] + [(a, (-.70 - .06 * (j % 2), 1.66 + .12 * (j % 2))) for a, j in ja] + [(PAG_a - .12, (-.54, 1.52)), (PAG_a + .04, (-.92, 1.96)), (PAG_a + .36, (-.80, 1.84)), (TON_a - .04, (-.66, 1.78)), (TON_a + .10, (-.86, 2.00)), (F5_a - .05, (-.74, 1.92))],
        R=[(0, (.74, .92)), (BRI_a - .1, (.80, 1.04)), (TRO_a - .14, (.76, 1.36)), (TRO_a + .02, (.86, .92)), (RI0_a - .05, (.42, 1.02)), (RI0_a + .26, (.50, 1.14)), (RI0_a + .50, (.42, .98)), (PAG_a - .1, (.60, 1.10)), (PAG_a + .06, (.84, 1.30)), (TON_a - .08, (.70, 1.30)), (TON_a + .04, (.52, .74)), (TON_a + .22, (.66, 1.04)), (F5_a - .04, (.82, .98))],
        le=[(0, 7), (BRI_a - .2, 9), (BRI_a, -8), (TRO_a, -2), (RI0_a, -11), (RI0_a + .25, 5), (RI0_a + .5, -10), (PAG_a - .12, 5), (PAG_a + .05, -13), (TON_a - .06, -4), (TON_a + .06, -12), (F5_a, -7)],
        lk=[(0, (.7, .1)), (BRI_a - .16, (-.5, .1)), (BRI_a + .12, (-.6, -.5)), (TRO_a, (0, 0)), (RI0_a, (-.4, -.2)), (PAG_a - .1, (0, 0)), (PAG_a + .05, (-.9, 0)), (TON_a, (0, 0)), (F5_a - .05, (-.6, .3))],
        ti=[(0, 8), (BRI_a - .2, 6), (BRI_a, -9), (TRO_a, 5)] + [(a, -10 + 13 * (j % 2)) for a, j in ja] + [(PAG_a - .1, 6), (PAG_a + .05, -9), (TON_a, 7), (F5_a - .05, -10)], be=[(0, 10), (BRI_a, -14), (TRO_a, 6), (RI0_a, -14), (PAG_a + .04, -18), (F5_a, 0)],
        imp=[(BRI_a, .06), (TRO_a + .02, -.05)] + [(a, -.035) for a, j in ja] + [(PAG_a + .04, .06), (TON_a + .04, -.05)] + [(a, -.03) for a, j in ja2], b=[(PAG_a, F5_a - .04)]),
        legs=lg, oL=O("copa", 1.25, round(kl(t, [(0, 8), (BRI_a - .2, 14), (BRI_a + .05, -10), (TRO_a, -6), (RI0_a, -12), (PAG_a - .12, 6), (PAG_a + .05, -34), (PAG_a + .30, -20), (TON_a, -10), (TON_a + .12, -30), (F5_a + .05, -14), (99, -14)]) + 7 * rr * w, 1)), oR=dict(k="nada"))
    for a, dx, dy, n, sd in ((BRI_a + .02, -.70, 2.28, 6, 3), (PAG_a + .05, -1.10, 2.32, 16, 5), (TON_a + .12, -1.02, 2.38, 12, 8)):      # el champán que se le derrama hacia la casa
        if visto(t, a, a + .7): P = Pm_a(PR_a, dx, dy); R_ = ejes(CAM)[2]; gotas(s, a, P, [-1.6 * R_[0], 1.7, -1.6 * R_[2]], n, sd, "#ffd75a", .034, .62, 9.8, 1.3, "#8a5206")
def fondo_a(t, s):      # al pasar volando por delante de la casa: el pintor, apoyado en su brocha, saluda
    if not 14.4 < t < 16.3: return
    k = [(14.4 + .24 * j, ((.62, 1.72) if j % 2 else (.44, 1.86))) for j in range(8)]
    pj(s, "pi", "pi", [-.80, 0, 8.95], dict(c=[(0, "k_contento")], L=(-.52, .80), R=k, le=[(0, -5), (15.0, 4), (15.5, -5)], lk=[(0, (.2, -.2)), (15.2, (.8, 0))], ti=[(14.4 + .24 * j, 5 - 10 * (j % 2)) for j in range(8)]), oL=O("brocha", .98, 2, cha=0), oR=dict(k="nada"))
# ================= EL MUNDO =================
def mundo_a(t, s):
    s.ex["cero"] = round(cero_a(t), 4) if t < T_CIE_a else 1; s.ex["tarjeta"] = tarj_a(t); s.ex["viento"] = .6
    s.ex["hide"] = ["farolas"] if t < T_LLE_a else ["farolas", "porche", "reja"]; s.ex["trono"] = dict(p=[13.2, 0, 8.0], ry=.60)
    s.ex["hora"] = round(hora_a(t), 3) if t > V4_a - .1 else 12.5
    if t > T_PUM_a: s.ex["vuelan"] = billetes_a(t)
FA += [mundo_a, cajero_a, vecinos_a, pintor_a, abuelo_a, cola_a, rico_a, fondo_a]
# ================= CÁMARA: una sola lista de llaves (sitio, giro, inclinación, lente) =================
def kY_a(t, p, l, fov): d = [l[i] - p[i] for i in range(3)]; return t, list(p) + [math.degrees(math.atan2(d[0], -d[2])), math.degrees(math.atan2(d[1], math.hypot(d[0], d[2]))), fov]
_v = VISTA_AB
KC_a = [kY_a(-.3, (3.42, 1.95, 4.50), (3.38, 2.44, 0), 52), kY_a(0, (3.38, 1.95, 4.60), (3.36, 2.34, 0), 52), kY_a(.46, (3.95, 1.86, 5.15), (3.98, 2.02, 0), 52), kY_a(T_TIR_a - .08, (3.98, 1.90, 5.75), (3.94, 2.15, 0), 52), kY_a(1.24, (2.7, 2.3, 12.0), (2.45, 3.9, 0), 61), kY_a(1.62, (1.95, 2.4, 17.6), (1.75, 4.85, 0), 66), kY_a(2.20, (1.80, 2.5, 18.5), (1.60, 4.95, 0), 66),
    kY_a(TAR_a + .02, (.90, 2.65, 18.6), (.78, 2.6, 8), 62), kY_a(LAD_a + .06, (.62, 2.68, 18.45), (.60, 1.70, 13.3), 60), kY_a(T_COG_a - .02, (.45, 2.55, 18.0), (.42, 1.66, 13.2), 60), kY_a(3.94, (-1.6, 2.5, 18.0), (-2.0, 1.8, 12.4), 60), kY_a(4.25, (-5.0, 2.4, 18.2), (-5.4, 1.85, 12.0), 60), kY_a(4.72, (-10.4, 2.2, 17.4), (-10.9, 1.8, 10.0), 58), kY_a(T_LLE_a + .02, (-14.1, 2.0, 15.4), (-14.9, 1.80, 7.6), 55), kY_a(T_MET_a + .06, (-15.7, 1.92, 14.5), (-16.1, 1.80, 7.4), 54),
    kY_a(PUL_a[1], (-15.98, 1.82, 13.9), (-16.12, 1.72, 7.4), 53), kY_a(CAJ_a + .10, (-16.12, 1.70, 13.35), (-16.20, 1.66, 7.4), 53), kY_a(T_PUM_a - .04, (-16.14, 1.68, 13.25), (-16.18, 1.64, 7.4), 53), kY_a(T_BOF_a + .16, (-15.55, 1.68, 14.0), (-15.40, 1.62, 8.0), 53), kY_a(CIN_a + .40, (-14.95, 1.74, 13.2), (-14.88, 1.76, 9.2), 52), kY_a(EUR_a + .20, (-14.55, 1.95, 12.9), (-14.80, 1.80, 9.2), 52),
    kY_a(T_SUB_a + .12, (-14.0, 2.4, 13.6), (-14.9, 1.8, 8.6), 54), kY_a(MIN_a + .10, (-8.8, 6.6, 16.4), (-14.6, 1.6, 6.6), 56), kY_a(COLA_a + .25, (-5.2, 8.7, 16.8), (-14.6, 1.7, 4.4), 56), kY_a(F3_a - .10, (-3.4, 9.6, 14.6), (-14.4, 1.4, 2.6), 55), kY_a(SEI_a + .20, (-5.0, 8.2, 16.2), (-14.8, 1.4, 5.0), 54), kY_a(ASI_a + .1, (-9.4, 5.2, 17.4), (-14.9, 1.5, 7.6), 54), kY_a(TOD_a, (-11.8, 3.6, 16.8), (-15.0, 1.6, 8.6), 54), kY_a(DIS_a, (-11.2, 3.5, 17.2), (-14.2, 1.7, 9.0), 55),
    kY_a(14.62, (-7.6, 4.0, 18.8), (-9.4, 2.4, 8.0), 57), kY_a(15.00, (.2, 5.0, 21.0), (.6, 3.4, 4.0), 57), kY_a(15.38, (8.6, 4.4, 20.0), (9.6, 2.6, 7.0), 54), kY_a(15.80, (14.4, 2.7, 16.0), (12.5, 2.0, 7.8), 50), kY_a(16.30, (16.0, 1.45, 12.7), (12.0, 2.0, 7.5), 46.5), kY_a(RI0_a, (16.12, 1.24, 12.05), (11.62, 2.08, 7.4), 45.6), kY_a(T_AB - .06, _v[:3], _v[3:6], _v[6]), kY_a(T_AB + 1, _v[:3], _v[3:6], _v[6])]
def vista_a(t):
    G = [math.exp(-(j / 3.2) ** 2) for j in range(-7, 8)]; dt = .034; Q = [kl(t + dt * j, KC_a) for j in range(-7, 8)]; k = [sum(g * q[i] for g, q in zip(G, Q)) / sum(G) for i in range(6)]; y, q = rad(k[3]), rad(k[4]); p = k[:3]
    return p + [p[0] + math.sin(y) * math.cos(q) * 5, p[1] + math.sin(q) * 5, p[2] - math.cos(y) * math.cos(q) * 5] + [k[5], 0]
PLA += [(0, 0, vista_a, {})]
